"""
03_pixelate_emblems.py — pixelate the 51 Atalanta Fugiens emblem images
into beat-em-up game-ready sprites using the locked Smoke and Vitriol palette.

Stage flow per image:
    01_RAW       (1200x1434 RGB) source emblem
        |
        v        normalize: posterize, contrast remap
    03_NORMALIZED
        |
        v        downsample LANCZOS + palette quantize
    04_DOWNSAMPLED
        |
        v        save indexed PNG
    05_FINAL_BACKGROUND   (480x576) — combat arena background
    05_FINAL_THUMBNAIL    (96x115)  — level select icon

Outputs go to staging/sprites/.
The DB images table is updated with pixel_path and thumbnail_path.
"""
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = Path(r"C:\Dev\Claudiens\site\images\emblems")
OUT_DIR = ROOT / "staging" / "sprites_pixelated"
OUT_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = ROOT / "db" / "alchemical_images.db"

# Background size — large for combat arena backdrop
BG_SIZE = (480, 576)
# Thumbnail size — for level select / codex
THUMB_SIZE = (96, 115)

# Posterize level: collapse to 4 brightness levels per channel before quantize
POSTERIZE_BITS = 2  # 2 bits/channel = 4 levels


def load_palette_from_db():
    """Read the 32-color Smoke and Vitriol palette from DB and return as a flat list
    suitable for Image.putpalette()."""
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT idx, r, g, b FROM palette_colors "
        "WHERE r IS NOT NULL ORDER BY idx"
    ).fetchall()
    conn.close()
    flat = []
    for _idx, r, g, b in rows:
        flat.extend([r, g, b])
    # Pillow palette must be 256 entries (768 bytes); pad with black
    while len(flat) < 768:
        flat.extend([0, 0, 0])
    return flat[:768], len(rows)


def make_palette_image(palette_flat: list[int]) -> Image.Image:
    """Create a 1x1 'P' mode image holding the locked palette, used as quantize target."""
    pal_img = Image.new("P", (1, 1))
    pal_img.putpalette(palette_flat)
    return pal_img


def pixelate(img: Image.Image, target_size: tuple[int, int], pal_img: Image.Image) -> Image.Image:
    """Posterize, downsample (LANCZOS), then quantize to locked palette."""
    work = img.convert("RGB")
    # 1. Posterize for legibility at small sizes
    from PIL import ImageOps
    work = ImageOps.posterize(work, POSTERIZE_BITS)
    # 2. Downsample with LANCZOS (good edge preservation)
    work = work.resize(target_size, Image.Resampling.LANCZOS)
    # 3. Quantize to locked palette
    quantized = work.quantize(palette=pal_img, dither=Image.Dither.FLOYDSTEINBERG)
    return quantized


def upsert_image_row(conn, work_slug: str, folio: str, master_path: str,
                     pixel_path: str, thumb_path: str,
                     w: int, h: int, license_str: str) -> int:
    """Insert (or update by source_url) and return image_id."""
    cur = conn.execute(
        "SELECT image_id FROM images WHERE master_path = ?",
        (master_path,),
    )
    row = cur.fetchone()
    now = datetime.now(timezone.utc).isoformat()
    if row:
        image_id = row[0]
        conn.execute(
            "UPDATE images SET pixel_path=?, thumbnail_path=?, width_px=?, height_px=?, "
            "    license=?, source_method=?, retrieved_at=?, review_status='REVIEWED' "
            "WHERE image_id=?",
            (pixel_path, thumb_path, w, h, license_str, "PIXELATE_PIPELINE", now, image_id),
        )
        return image_id
    cur = conn.execute(
        "INSERT INTO images (work_slug, folio, master_path, pixel_path, thumbnail_path, "
        " width_px, height_px, license, source_method, retrieved_at, review_status) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'REVIEWED')",
        (
            work_slug, folio, master_path, pixel_path, thumb_path,
            w, h, license_str, "PIXELATE_PIPELINE", now,
        ),
    )
    return cur.lastrowid


def main():
    palette_flat, palette_size = load_palette_from_db()
    if palette_size == 0:
        raise SystemExit("Palette not loaded into DB. Run 02_load_assets.py first.")
    pal_img = make_palette_image(palette_flat)
    print(f"Loaded {palette_size}-color locked palette from DB.")

    sources = sorted(SOURCE_DIR.glob("emblem-*.jpg"))
    if not sources:
        raise SystemExit(f"No emblems at {SOURCE_DIR}")

    bg_dir = OUT_DIR / "atalanta_bg"
    thumb_dir = OUT_DIR / "atalanta_thumb"
    bg_dir.mkdir(exist_ok=True)
    thumb_dir.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    try:
        for src in sources:
            n = src.stem.split("-")[1]  # 'emblem-12' -> '12'
            folio = f"plate {int(n):02d}"
            with Image.open(src) as raw:
                bg = pixelate(raw, BG_SIZE, pal_img)
                thumb = pixelate(raw, THUMB_SIZE, pal_img)

            bg_path = bg_dir / f"emblem-{n}_bg_480x576.png"
            thumb_path = thumb_dir / f"emblem-{n}_thumb_96x115.png"
            bg.save(bg_path, "PNG", optimize=True)
            thumb.save(thumb_path, "PNG", optimize=True)

            image_id = upsert_image_row(
                conn,
                work_slug="atalanta_fugiens",
                folio=folio,
                master_path=str(src),
                pixel_path=str(bg_path.relative_to(ROOT)),
                thumb_path=str(thumb_path.relative_to(ROOT)),
                w=BG_SIZE[0], h=BG_SIZE[1],
                license_str="PD-old",
            )
            print(f"  emblem-{n} -> image_id {image_id}: bg + thumb saved")

        # log
        conn.execute(
            "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                "03_pixelate_emblems.py", "PIXELATE", "images",
                len(sources),
                f"Atalanta corpus -> {bg_dir.name}/ + {thumb_dir.name}/, "
                f"palette={palette_size} colors, bg={BG_SIZE}, thumb={THUMB_SIZE}",
            ),
        )
        conn.commit()
    finally:
        conn.close()

    print(f"\nOK: pixelated {len(sources)} emblems")
    print(f"  Backgrounds:  {bg_dir}")
    print(f"  Thumbnails:   {thumb_dir}")


if __name__ == "__main__":
    main()
