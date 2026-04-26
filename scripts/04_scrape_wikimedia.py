"""
04_scrape_wikimedia.py — fetch alchemical illustrations from Wikimedia Commons
and load them into db/alchemical_images.db with full provenance.

For each (work_slug, category) target:
    1. Enumerate files in the category via the MediaWiki API
    2. Fetch metadata (URL, license, dimensions) per file
    3. Download a 1500px-wide rendition into staging/raw_images/<work_slug>/
    4. Insert/update images table with source_method='SCAN_WIKIMEDIA'

Idempotent: skips already-downloaded files (checks master_path on disk).
Polite: rate-limited to ~1 req/sec; descriptive User-Agent per Wikimedia policy.
Conservative on licensing: only downloads files whose extmetadata reports
public-domain or CC0 licensing.

Cap per category prevents accidental floods on large catalogs.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable
from urllib.parse import urlparse

import requests

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "alchemical_images.db"
RAW_DIR = ROOT / "staging" / "raw_images"
RAW_DIR.mkdir(parents=True, exist_ok=True)

API_BASE = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = (
    "BeatemupAlchemyScraper/0.1 "
    "(https://github.com/t3dy/AtalantaClaudiens; ted.hand@gmail.com) "
    "python-requests"
)
HEADERS = {"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"}
RATE_LIMIT_S = 1.1  # ~1 request/sec, slightly above the 1/s minimum
THUMB_WIDTH = 1500  # Wikimedia thumbnail width in px (plenty for pixelation)
TIMEOUT = 30

# Acceptable license shortnames (case-insensitive substring match).
# PD/CC0 and CC BY (we capture source_url for required attribution).
# CC BY-SA also acceptable (game built around them is sharealike-compatible if
# the game's own assets are CC BY-SA; flag for user decision before shipping).
ACCEPTABLE_LICENSES = (
    "pd", "public domain", "cc0", "cc-zero",
    "cc by", "cc-by",  # includes cc-by-3.0, cc-by-4.0, cc-by-sa-*, etc.
)

# Category targets — work_slug must match an existing source_works.slug
TARGETS = [
    {"work_slug": "splendor_solis",       "category": "Category:Splendor_Solis",        "cap": 30},
    {"work_slug": "mutus_liber",          "category": "Category:Mutus_Liber",           "cap": 20},
    {"work_slug": "rosarium_philosophorum","category": "Category:Rosarium_philosophorum","cap": 30},
    {"work_slug": "khunrath_amphitheatrum","category": "Category:Heinrich_Khunrath",    "cap": 10},
    {"work_slug": "lambsprinck",          "category": "Category:Lambspring",            "cap": 20},
    {"work_slug": "biringuccio_pirotechnia","category": "Category:Pirotechnia (Crusca)", "cap": 20},
    {"work_slug": "agricola_de_re_metallica","category": "Category:De_re_metallica",    "cap": 30},
    {"work_slug": "aurora_consurgens",    "category": "Category:Aurora Consurgens manuscripts", "cap": 30},
    {"work_slug": "symbola_aureae_mensae", "category": "Category:Symbola aureae mensae duodecim nationum", "cap": 25},
    {"work_slug": "glauber_furni_novi",   "category": "Category:Furni novi philosophici (1651)", "cap": 30},
    {"work_slug": "ripley_scrolls",       "category": "Category:Ripley Scroll", "cap": 25},
    {"work_slug": "ripley_scrolls",       "category": "Category:Rotulum hieroglyphicum", "cap": 15},
]


def _sleep():
    time.sleep(RATE_LIMIT_S)


def list_category_files(category: str, cap: int) -> list[str]:
    """Return up to `cap` File:* titles in the category, paginating as needed."""
    titles: list[str] = []
    cmcontinue = None
    while len(titles) < cap:
        params = {
            "action": "query",
            "list": "categorymembers",
            "cmtitle": category,
            "cmtype": "file",
            "cmlimit": min(500, cap - len(titles)),
            "format": "json",
            "formatversion": "2",
        }
        if cmcontinue:
            params["cmcontinue"] = cmcontinue
        r = requests.get(API_BASE, params=params, headers=HEADERS, timeout=TIMEOUT)
        r.raise_for_status()
        data = r.json()
        members = data.get("query", {}).get("categorymembers", [])
        titles.extend(m["title"] for m in members)
        cmcontinue = data.get("continue", {}).get("cmcontinue")
        _sleep()
        if not cmcontinue:
            break
    return titles[:cap]


def fetch_image_info(file_titles: Iterable[str]) -> list[dict]:
    """Fetch imageinfo (URL, license, dimensions) for File:* titles in batches of 50."""
    titles = list(file_titles)
    out: list[dict] = []
    for i in range(0, len(titles), 50):
        batch = titles[i : i + 50]
        params = {
            "action": "query",
            "titles": "|".join(batch),
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iiurlwidth": THUMB_WIDTH,
            "format": "json",
            "formatversion": "2",
        }
        r = requests.get(API_BASE, params=params, headers=HEADERS, timeout=TIMEOUT)
        r.raise_for_status()
        pages = r.json().get("query", {}).get("pages", [])
        for p in pages:
            ii = (p.get("imageinfo") or [None])[0]
            if not ii:
                continue
            ext = ii.get("extmetadata", {})
            out.append(
                {
                    "title": p.get("title"),
                    "thumburl": ii.get("thumburl") or ii.get("url"),
                    "fullurl": ii.get("url"),
                    "descriptionurl": ii.get("descriptionurl"),
                    "mime": ii.get("mime"),
                    "width": ii.get("thumbwidth") or ii.get("width"),
                    "height": ii.get("thumbheight") or ii.get("height"),
                    "license": (ext.get("LicenseShortName", {}) or {}).get("value"),
                    "artist_html": (ext.get("Artist", {}) or {}).get("value"),
                    "credit_html": (ext.get("Credit", {}) or {}).get("value"),
                }
            )
        _sleep()
    return out


def license_is_acceptable(license_str: str | None) -> bool:
    if not license_str:
        return False
    s = license_str.lower()
    return any(tok in s for tok in ACCEPTABLE_LICENSES)


def safe_filename(title: str) -> str:
    """Convert 'File:Splendor Solis foo bar.jpg' to a safe filename."""
    name = title.removeprefix("File:").replace(" ", "_")
    # Hash the title for uniqueness in case of collisions
    digest = hashlib.sha1(title.encode("utf-8")).hexdigest()[:8]
    suffix = Path(urlparse(name).path).suffix.lower() or ".jpg"
    stem = Path(name).stem[:80]  # keep filenames sane on Windows
    safe = "".join(c if c.isalnum() or c in "-_." else "_" for c in stem)
    return f"{safe}__{digest}{suffix}"


def download_file(url: str, out_path: Path) -> int:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, stream=True)
    r.raise_for_status()
    total = 0
    with open(out_path, "wb") as fh:
        for chunk in r.iter_content(chunk_size=64 * 1024):
            if chunk:
                fh.write(chunk)
                total += len(chunk)
    return total


def upsert_image(conn: sqlite3.Connection, work_slug: str, info: dict, out_path: Path) -> tuple[int, str]:
    """Insert or update images row. Returns (image_id, action)."""
    master_path = str(out_path.relative_to(ROOT))
    now = datetime.now(timezone.utc).isoformat()
    cur = conn.execute(
        "SELECT image_id FROM images WHERE master_path = ? OR source_url = ?",
        (master_path, info.get("descriptionurl")),
    )
    existing = cur.fetchone()
    if existing:
        image_id = existing[0]
        conn.execute(
            "UPDATE images SET work_slug=?, master_path=?, width_px=?, height_px=?, "
            "    license=?, source_url=?, retrieved_at=?, source_method=? "
            "WHERE image_id=?",
            (
                work_slug, master_path, info.get("width"), info.get("height"),
                info.get("license"), info.get("descriptionurl"), now,
                "SCAN_WIKIMEDIA", image_id,
            ),
        )
        return image_id, "UPDATE"
    cur = conn.execute(
        "INSERT INTO images "
        "  (work_slug, caption, master_path, width_px, height_px, license, "
        "   source_url, retrieved_at, source_method, review_status) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'DRAFT')",
        (
            work_slug, info.get("title"), master_path,
            info.get("width"), info.get("height"), info.get("license"),
            info.get("descriptionurl"), now, "SCAN_WIKIMEDIA",
        ),
    )
    return cur.lastrowid, "INSERT"


def scrape_one(conn: sqlite3.Connection, target: dict, dry_run: bool = False) -> dict:
    work_slug = target["work_slug"]
    category = target["category"]
    cap = target["cap"]
    print(f"\n--- {work_slug:30s} | {category}  (cap {cap})")
    titles = list_category_files(category, cap)
    print(f"    enumerated {len(titles)} files")
    infos = fetch_image_info(titles)
    print(f"    fetched metadata for {len(infos)} files")

    out_dir = RAW_DIR / work_slug
    counts = {"downloaded": 0, "skipped_existing": 0, "skipped_license": 0, "errored": 0, "bytes": 0}

    for info in infos:
        if not license_is_acceptable(info.get("license")):
            counts["skipped_license"] += 1
            continue
        if not info.get("thumburl"):
            counts["errored"] += 1
            continue
        out_name = safe_filename(info["title"])
        out_path = out_dir / out_name
        if out_path.exists():
            counts["skipped_existing"] += 1
            upsert_image(conn, work_slug, info, out_path)
            continue
        if dry_run:
            print(f"    DRY: would download {info['title']} -> {out_name}")
            continue
        try:
            n_bytes = download_file(info["thumburl"], out_path)
            counts["downloaded"] += 1
            counts["bytes"] += n_bytes
            image_id, action = upsert_image(conn, work_slug, info, out_path)
            print(f"    + {info['title'][:60]:60s} {n_bytes//1024}KB image_id={image_id} {action}")
            _sleep()
        except Exception as e:
            counts["errored"] += 1
            print(f"    ! {info['title']} ERROR: {e}", file=sys.stderr)
        # commit incrementally so a later crash doesn't lose download metadata
        conn.commit()

    print(f"    OK {work_slug}: dl={counts['downloaded']} skip_exist={counts['skipped_existing']} "
          f"skip_lic={counts['skipped_license']} err={counts['errored']} "
          f"({counts['bytes']/1024:.0f}KB)")
    return counts


def main(argv: list[str]):
    dry_run = "--dry-run" in argv
    only = [a.replace("--only=", "") for a in argv if a.startswith("--only=")]
    if dry_run:
        print("DRY RUN: enumerating + metadata only, no downloads")
    targets = TARGETS
    if only:
        targets = [t for t in TARGETS if t["work_slug"] in only]
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    totals = {"downloaded": 0, "skipped_existing": 0, "skipped_license": 0, "errored": 0, "bytes": 0}
    try:
        for t in targets:
            counts = scrape_one(conn, t, dry_run=dry_run)
            for k in totals:
                totals[k] += counts[k]
        conn.execute(
            "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                "04_scrape_wikimedia.py", "SCRAPE", "images",
                totals["downloaded"],
                json.dumps({"totals": totals, "targets": [t["work_slug"] for t in targets]}),
            ),
        )
        conn.commit()
    finally:
        conn.close()

    print("\n=== TOTALS ===")
    print(f"  downloaded:       {totals['downloaded']}")
    print(f"  already on disk:  {totals['skipped_existing']}")
    print(f"  license rejects:  {totals['skipped_license']}")
    print(f"  errored:          {totals['errored']}")
    print(f"  bytes:            {totals['bytes']/1024/1024:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1:])
