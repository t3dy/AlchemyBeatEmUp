"""
06_export_to_json.py — generate data.json for the AlchemyBeatEmUp viewer.

Writes paths RELATIVE to the repo root (no leading slash) so the viewer works
on GitHub Pages at https://t3dy.github.io/AlchemyBeatEmUp/. The sprites
directory is `staging/sprites/` in this repo (renamed from `sprites_pixelated`
in the upstream worktree); we rewrite during export.
"""
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "alchemical_images.db"
OUT_PATH = ROOT / "data.json"


def web_path(p: str | None) -> str | None:
    if not p:
        return None
    s = p.replace("\\", "/").lstrip("/")
    s = s.replace("staging/sprites/", "staging/sprites/")
    return s


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    works_rows = conn.execute(
        "SELECT slug, full_title, author, date_text, language, region, "
        "       work_type, license, image_target, primary_url, status "
        "FROM source_works ORDER BY slug"
    ).fetchall()
    works = []
    for w in works_rows:
        d = dict(w)
        d["image_count"] = conn.execute(
            "SELECT COUNT(*) FROM images WHERE work_slug = ?", (w["slug"],)
        ).fetchone()[0]
        works.append(d)

    images_rows = conn.execute(
        "SELECT image_id, work_slug, folio, caption, scene_summary, "
        "       master_path, pixel_path, thumbnail_path, width_px, height_px, "
        "       license, source_url, source_method, review_status "
        "FROM images ORDER BY work_slug, image_id"
    ).fetchall()
    images = []
    for r in images_rows:
        d = dict(r)
        if d["work_slug"] == "atalanta_fugiens":
            n = d["image_id"] - 1
            d["raw_url"] = f"site/images/emblems/emblem-{n:02d}.jpg"
        else:
            d["raw_url"] = web_path(d["master_path"])
        d["pixel_url"] = web_path(d["pixel_path"])
        d["thumb_url"] = web_path(d["thumbnail_path"])
        images.append(d)

    palette_rows = conn.execute(
        "SELECT idx, slug, hex, color_group FROM palette_colors "
        "WHERE hex IS NOT NULL ORDER BY idx"
    ).fetchall()
    palette = [dict(r) for r in palette_rows]

    stats = {
        "total_images": len(images),
        "pixelated": sum(1 for i in images if i["pixel_url"]),
        "by_work": {w["slug"]: w["image_count"] for w in works},
        "by_license": {},
    }
    for i in images:
        lic = (i["license"] or "Unknown")[:60]
        stats["by_license"][lic] = stats["by_license"].get(lic, 0) + 1

    payload = {
        "version": 1,
        "generated_at": conn.execute("SELECT datetime('now')").fetchone()[0],
        "stats": stats,
        "works": works,
        "images": images,
        "palette": palette,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    conn.close()

    print(f"OK: wrote {OUT_PATH}")
    print(f"  works:    {len(works)}")
    print(f"  images:   {len(images)} (pixelated: {stats['pixelated']})")
    print(f"  palette:  {len(palette)} colors")


if __name__ == "__main__":
    main()
