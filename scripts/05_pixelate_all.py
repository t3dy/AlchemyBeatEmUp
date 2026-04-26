"""
05_pixelate_all.py — pixelate every image in the DB that lacks a pixel_path.

Generalizes 03_pixelate_emblems.py beyond Atalanta. Skips images that already
have pixel_path set. Same locked palette, same sizes, same provenance.
Outputs go to staging/sprites/<work_slug>_bg|thumb/.
"""
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "staging" / "sprites_pixelated"
DB_PATH = ROOT / "db" / "alchemical_images.db"

BG_SIZE = (480, 576)
THUMB_SIZE = (96, 115)
POSTERIZE_BITS = 2


def load_palette_image():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT idx, r, g, b FROM palette_colors WHERE r IS NOT NULL ORDER BY idx"
    ).fetchall()
    conn.close()
    flat: list[int] = []
    for _idx, r, g, b in rows:
        flat.extend([r, g, b])
    while len(flat) < 768:
        flat.extend([0, 0, 0])
    pal = Image.new("P", (1, 1))
    pal.putpalette(flat[:768])
    return pal, len(rows)


def pixelate(img: Image.Image, size: tuple[int, int], pal_img: Image.Image) -> Image.Image:
    work = img.convert("RGB")
    work = ImageOps.posterize(work, POSTERIZE_BITS)
    work = work.resize(size, Image.Resampling.LANCZOS)
    return work.quantize(palette=pal_img, dither=Image.Dither.FLOYDSTEINBERG)


def main():
    pal_img, palette_size = load_palette_image()
    print(f"Loaded {palette_size}-color palette.")

    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT image_id, work_slug, master_path FROM images "
        "WHERE pixel_path IS NULL AND master_path IS NOT NULL"
    ).fetchall()
    print(f"To pixelate: {len(rows)}")

    n_ok = 0
    n_err = 0
    for image_id, work_slug, master_rel in rows:
        master_path = ROOT / master_rel
        if not master_path.exists():
            n_err += 1
            print(f"  ! {image_id}: master missing {master_rel}")
            continue
        bg_dir = OUT_DIR / f"{work_slug}_bg"
        thumb_dir = OUT_DIR / f"{work_slug}_thumb"
        bg_dir.mkdir(parents=True, exist_ok=True)
        thumb_dir.mkdir(parents=True, exist_ok=True)
        bg_out = bg_dir / f"{image_id:04d}_bg.png"
        thumb_out = thumb_dir / f"{image_id:04d}_thumb.png"
        try:
            with Image.open(master_path) as raw:
                bg = pixelate(raw, BG_SIZE, pal_img)
                thumb = pixelate(raw, THUMB_SIZE, pal_img)
            bg.save(bg_out, "PNG", optimize=True)
            thumb.save(thumb_out, "PNG", optimize=True)
            now = datetime.now(timezone.utc).isoformat()
            conn.execute(
                "UPDATE images SET pixel_path=?, thumbnail_path=?, "
                "review_status='REVIEWED', retrieved_at=COALESCE(retrieved_at, ?) "
                "WHERE image_id=?",
                (str(bg_out.relative_to(ROOT)), str(thumb_out.relative_to(ROOT)), now, image_id),
            )
            n_ok += 1
            if n_ok % 10 == 0:
                conn.commit()
                print(f"  ... {n_ok} done")
        except Exception as e:
            n_err += 1
            print(f"  ! {image_id} ({master_rel}): {e}")

    conn.execute(
        "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
        "VALUES (?, ?, ?, ?, ?)",
        ("05_pixelate_all.py", "PIXELATE_BATCH", "images", n_ok,
         f"ok={n_ok} err={n_err} palette={palette_size}"),
    )
    conn.commit()
    conn.close()
    print(f"\nDone: {n_ok} pixelated, {n_err} errors")


if __name__ == "__main__":
    main()
