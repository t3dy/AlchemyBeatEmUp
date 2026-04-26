"""
08_classify_and_repixelate.py — better quality, no API.

Three local-only improvements over 03/05_pixelate:
  (1) Heuristic text-page detector. Drops scans whose pixels are
      bimodal black/white with regular horizontal banding (the
      signature of printed-text pages). The user complaint about
      "emblems are just photos of text pages" is fixed here.
  (2) Auto-crop to the content region using row/column ink-density
      so the figure occupies most of the sprite.
  (3) Per-image 16-color palette via MEDIANCUT + no dither + median-
      filter pre-pass to kill engraving cross-hatch noise.

Outputs go to staging/sprites_v2/<work_slug>_<size>/<image_id>.png.
Three sizes are emitted per kept image: 64x64 (hero), 96x96 (furniture),
256x256 (background). The viewer can pick per use case.

DB columns used:
  images.subject_kind   = 'FIGURE' | 'TEXT_ONLY' | 'MIXED' | 'UNKNOWN'
  images.pixel_path_v2  = relative path to the 96x96 sprite (canonical v2)
  images.review_status = updated to 'REVIEWED' on success
"""
from __future__ import annotations

import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "alchemical_images.db"
OUT_DIR = ROOT / "staging" / "sprites_v2"

# Output sizes
SIZES = {
    "hero":      (64, 64),
    "furniture": (96, 96),
    "bg":        (256, 256),
}

# Heuristic thresholds — REVISED: only mark TEXT_ONLY when CONFIDENT.
# False positives (figure tagged as text) are worse than false negatives.
TEXT_PAGE_THRESHOLDS = {
    "blank_ink_max":   0.10,   # near-blank or very sparse pages
    "blank_mid_max":   0.15,
    "dense_ink_min":   0.65,   # dense-text on yellowed parchment (libavius scan)
    "dense_mid_min":   0.28,
    "dense_period_min": 0.55,
}

POSTERIZE_BITS = 3       # 3 bits/channel = 8 levels — sharper than 2-bit
PALETTE_COLORS = 16      # per-image palette
MEDIAN_FILTER = 5        # blur kernel size to kill cross-hatch
CENTRAL_CROP = (0.04, 0.04, 0.96, 0.96)  # drop ~4% margin (page edges, scanner artifacts)


def add_columns_if_missing(conn: sqlite3.Connection) -> None:
    cols = {row[1] for row in conn.execute("PRAGMA table_info(images)").fetchall()}
    if "subject_kind" not in cols:
        conn.execute("ALTER TABLE images ADD COLUMN subject_kind TEXT")
    if "pixel_path_v2" not in cols:
        conn.execute("ALTER TABLE images ADD COLUMN pixel_path_v2 TEXT")
    if "thumb_path_v2" not in cols:
        conn.execute("ALTER TABLE images ADD COLUMN thumb_path_v2 TEXT")
    if "bg_path_v2" not in cols:
        conn.execute("ALTER TABLE images ADD COLUMN bg_path_v2 TEXT")
    if "subject_score" not in cols:
        conn.execute("ALTER TABLE images ADD COLUMN subject_score REAL")
    conn.commit()


def heuristic_classify(img: Image.Image) -> tuple[str, float, dict]:
    """Return (subject_kind, score_0_to_1, debug_features).

    Distinguishes TEXT_ONLY from FIGURE pages using three features:
      midtone_fraction:  fraction of pixels in [80, 175] brightness
      row_periodicity:   stripe-pattern strength of darkness-per-row
      ink_fraction:      total ink density
    """
    gray = np.asarray(img.convert("L"), dtype=np.uint8)

    # 1. Midtone fraction (engravings have lots; text pages don't)
    mid_mask = (gray >= 80) & (gray <= 175)
    midtone_fraction = float(mid_mask.mean())

    # 2. Row periodicity: text pages have alternating dark/light rows
    # at line-height spacing. Compute autocorrelation of (255 - row mean).
    row_dark = 255.0 - gray.mean(axis=1)        # one value per row
    row_dark = row_dark - row_dark.mean()
    if row_dark.std() < 1e-6:
        row_periodicity = 0.0
    else:
        # Look at autocorrelation peak in lag range 8..40 (likely line-height pixel range)
        ac = np.correlate(row_dark, row_dark, mode="full")
        ac = ac[len(ac) // 2:]                  # positive lags only
        ac = ac / ac[0]                         # normalize
        peak_range = ac[8:40]
        row_periodicity = float(peak_range.max()) if len(peak_range) else 0.0

    # 3. Ink fraction (how much of the image is "dark"?)
    ink_fraction = float((gray < 100).mean())

    features = {
        "midtone_fraction": midtone_fraction,
        "row_periodicity": row_periodicity,
        "ink_fraction": ink_fraction,
    }

    t = TEXT_PAGE_THRESHOLDS

    # Confidence rules — only mark as TEXT_ONLY when sure:
    # (a) almost-blank pages (sparse ink, no midtones)
    if ink_fraction < t["blank_ink_max"] and midtone_fraction < t["blank_mid_max"]:
        return "TEXT_ONLY", 0.0, features
    # (b) dense-text on yellow parchment: high ink AND high midtone (parchment scan)
    #     AND strong row periodicity (regular text-line spacing)
    if (ink_fraction > t["dense_ink_min"]
            and midtone_fraction > t["dense_mid_min"]
            and row_periodicity > t["dense_period_min"]):
        return "TEXT_ONLY", 0.0, features

    # Else default to FIGURE — high-contrast engravings, illuminated MSS,
    # and Atalanta-style figure-with-text plates all stay in.
    score = min(1.0, max(midtone_fraction, ink_fraction * 0.5))
    return "FIGURE", score, features


def auto_crop_content(img: Image.Image, margin_quantile: float = 0.02) -> Image.Image:
    """Auto-crop to the row/column range containing >= margin_quantile of total ink."""
    gray = np.asarray(img.convert("L"), dtype=np.uint8)
    ink = 255 - gray  # higher = darker

    row_ink = ink.sum(axis=1)
    col_ink = ink.sum(axis=0)

    def find_range(signal):
        total = signal.sum()
        if total <= 0:
            return 0, len(signal)
        cum = np.cumsum(signal) / total
        lo = int(np.searchsorted(cum, margin_quantile))
        hi = int(np.searchsorted(cum, 1.0 - margin_quantile))
        return lo, max(hi, lo + 1)

    y0, y1 = find_range(row_ink)
    x0, x1 = find_range(col_ink)
    return img.crop((x0, y0, x1, y1))


def pixelate_v2(src_path: Path, target_size: tuple[int, int]) -> Image.Image:
    img = Image.open(src_path).convert("RGB")
    w, h = img.size
    # Step 1: gentle central crop to drop scanner edges
    img = img.crop((
        int(w * CENTRAL_CROP[0]),
        int(h * CENTRAL_CROP[1]),
        int(w * CENTRAL_CROP[2]),
        int(h * CENTRAL_CROP[3]),
    ))
    # Step 2: auto-crop to content
    img = auto_crop_content(img)
    # Step 3: contrast stretch (engravings are often washed out)
    img = ImageOps.autocontrast(img, cutoff=2)
    # Step 4: saturation boost to lift any color
    img = ImageEnhance.Color(img).enhance(1.25)
    # Step 5: median-filter pre-pass to suppress cross-hatch
    img = img.filter(ImageFilter.MedianFilter(size=MEDIAN_FILTER))
    # Step 6: posterize
    img = ImageOps.posterize(img, POSTERIZE_BITS)
    # Step 7: downsample with LANCZOS
    img = img.resize(target_size, Image.Resampling.LANCZOS)
    # Step 8: per-image 16-color palette, no dither
    img = img.quantize(
        colors=PALETTE_COLORS,
        method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE,
    )
    return img


def process_one(conn: sqlite3.Connection, image_id: int, work_slug: str, master_rel: str) -> dict:
    master = ROOT / master_rel
    if not master.exists():
        return {"action": "ERR_MISSING", "id": image_id}

    src = Image.open(master).convert("RGB")
    kind, score, feats = heuristic_classify(src)
    src.close()

    if kind == "TEXT_ONLY":
        conn.execute(
            "UPDATE images SET subject_kind=?, subject_score=? WHERE image_id=?",
            (kind, score, image_id),
        )
        return {"action": "SKIP_TEXT", "id": image_id, "kind": kind, "score": score, **feats}

    out_paths: dict[str, str] = {}
    for size_name, size in SIZES.items():
        out_dir = OUT_DIR / f"{work_slug}_{size_name}"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"{image_id:04d}.png"
        sprite = pixelate_v2(master, size)
        sprite.save(out_path, "PNG", optimize=True)
        out_paths[size_name] = str(out_path.relative_to(ROOT))

    now = datetime.now(timezone.utc).isoformat()
    conn.execute(
        "UPDATE images SET subject_kind=?, subject_score=?, "
        " thumb_path_v2=?, pixel_path_v2=?, bg_path_v2=?, retrieved_at=COALESCE(retrieved_at, ?) "
        "WHERE image_id=?",
        (
            kind, score,
            out_paths["hero"], out_paths["furniture"], out_paths["bg"], now, image_id,
        ),
    )
    return {"action": "PIXELATE", "id": image_id, "kind": kind, "score": score, **feats}


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    add_columns_if_missing(conn)

    # For Atalanta we use site/images/emblems/ paths (not master_path) — handle them too
    rows = conn.execute(
        "SELECT image_id, work_slug, master_path FROM images "
        "WHERE master_path IS NOT NULL OR work_slug = 'atalanta_fugiens' "
        "ORDER BY image_id"
    ).fetchall()
    print(f"Processing {len(rows)} images...")

    summary = {"PIXELATE": 0, "SKIP_TEXT": 0, "ERR_MISSING": 0}
    for image_id, work_slug, master_rel in rows:
        if work_slug == "atalanta_fugiens":
            n = image_id - 1
            master_rel = f"site/images/emblems/emblem-{n:02d}.jpg"
        result = process_one(conn, image_id, work_slug, master_rel)
        summary[result["action"]] = summary.get(result["action"], 0) + 1
        if summary["PIXELATE"] + summary["SKIP_TEXT"] in (10, 50, 100, 200, 300, 400):
            print(f"  ... done {sum(summary.values())} (kept {summary['PIXELATE']}, skipped {summary['SKIP_TEXT']})")
        conn.commit()

    conn.execute(
        "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
        "VALUES (?, ?, ?, ?, ?)",
        ("08_classify_and_repixelate.py", "REPIXELATE_V2", "images",
         summary["PIXELATE"], str(summary)),
    )
    conn.commit()
    conn.close()

    print("\n=== TOTALS ===")
    for k, v in summary.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
