"""
07_scrape_internet_archive.py — fetch alchemical illustration plates from
Internet Archive items (Libavius, Pseudo-Geber, etc.) using the IIIF API.

For each (work_slug, item_id, pages) target:
    https://iiif.archive.org/iiif/3/<itemid>$<page>/full/1500,/0/default.jpg

Pages are 0-indexed and refer to the scanned page sequence (not folio numbers).
We sample evenly across a manually-chosen page range that covers the
illustrated portion of each book.

Idempotent on disk; same provenance discipline as 04_scrape_wikimedia.py.
"""
from __future__ import annotations

import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "alchemical_images.db"
RAW_DIR = ROOT / "staging" / "raw_images"
RAW_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = (
    "BeatemupAlchemyScraper/0.1 "
    "(https://github.com/t3dy/AtalantaClaudiens; ted.hand@gmail.com) "
    "python-requests"
)
HEADERS = {"User-Agent": USER_AGENT}
RATE_LIMIT_S = 0.6
WIDTH = 1500
TIMEOUT = 60

PAGE_URL = "https://archive.org/download/{item}/page/n{page}_w{w}.jpg"
DETAILS_URL = "https://archive.org/details/{item}"

# Manually selected targets:
# - item: archive.org item ID (verified to exist)
# - pages: explicit list of scanned-page indices (0-based)
TARGETS = [
    {
        "work_slug": "libavius_alchymia",
        "item": "bub_gb_0WfRikJt9yQC",
        # Libavius Alchymia 1606 (Bavarian State Library scan) — sample broadly
        "pages": list(range(0, 600, 25)),
    },
    {
        "work_slug": "geber_summa",
        "item": "geberisphilosoph00gebe",
        "pages": list(range(0, 250, 10)),
    },
    {
        "work_slug": "symbola_aureae_mensae",
        "item": "bub_gb_t_8U09S5AJ8C",
        "pages": list(range(0, 700, 25)),
    },
    {
        "work_slug": "glauber_furni_novi",
        "item": "BIUSante_pharma_res011275x01",
        "pages": list(range(0, 200, 8)),
    },
]


def _sleep():
    time.sleep(RATE_LIMIT_S)


def url_alive(url: str) -> bool:
    try:
        r = requests.head(url, headers=HEADERS, timeout=15, allow_redirects=True)
        return r.status_code == 200
    except Exception:
        return False


def download(url: str, out_path: Path) -> int:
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


def upsert(conn, work_slug, item_id, page, out_path):
    master = str(out_path.relative_to(ROOT))
    src = DETAILS_URL.format(item=item_id)
    now = datetime.now(timezone.utc).isoformat()
    cur = conn.execute("SELECT image_id FROM images WHERE master_path=?", (master,))
    row = cur.fetchone()
    info = {
        "caption": f"{item_id} page {page}",
        "license": "PD-old",
        "src": src,
    }
    if row:
        conn.execute(
            "UPDATE images SET work_slug=?, master_path=?, license=?, "
            " source_url=?, retrieved_at=?, source_method=?, caption=? "
            "WHERE image_id=?",
            (work_slug, master, info["license"], info["src"], now,
             "SCAN_INTERNET_ARCHIVE", info["caption"], row[0]),
        )
        return row[0], "UPDATE"
    cur = conn.execute(
        "INSERT INTO images (work_slug, caption, master_path, license, source_url, "
        "    retrieved_at, source_method, review_status) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, 'DRAFT')",
        (work_slug, info["caption"], master, info["license"], info["src"], now,
         "SCAN_INTERNET_ARCHIVE"),
    )
    return cur.lastrowid, "INSERT"


def scrape_target(conn, t):
    work_slug = t["work_slug"]
    item = t["item"]
    pages = t["pages"]
    if not pages:
        print(f"--- {work_slug} ({item}): no pages configured, skipping")
        return {"dl": 0, "skip": 0, "err": 0, "bytes": 0}
    print(f"\n--- {work_slug:30s} | IA item: {item}  ({len(pages)} pages target)")

    out_dir = RAW_DIR / work_slug
    counts = {"dl": 0, "skip": 0, "err": 0, "bytes": 0}

    for page in pages:
        out_path = out_dir / f"{item}__p{page:04d}.jpg"
        if out_path.exists() and out_path.stat().st_size > 1024:
            counts["skip"] += 1
            upsert(conn, work_slug, item, page, out_path)
            continue
        url = PAGE_URL.format(item=item, page=page, w=WIDTH)
        try:
            n_bytes = download(url, out_path)
            if n_bytes < 1024:
                # Likely a tiny error response, not a real image
                out_path.unlink(missing_ok=True)
                counts["err"] += 1
                continue
            counts["dl"] += 1
            counts["bytes"] += n_bytes
            image_id, _action = upsert(conn, work_slug, item, page, out_path)
            print(f"    + p{page:04d} {n_bytes//1024}KB image_id={image_id}")
            _sleep()
        except Exception as e:
            counts["err"] += 1
            print(f"    ! p{page} {e}", file=sys.stderr)
        conn.commit()

    print(f"    OK {work_slug}: dl={counts['dl']} skip={counts['skip']} err={counts['err']} ({counts['bytes']/1024:.0f}KB)")
    return counts


def main(argv):
    only = [a.replace("--only=", "") for a in argv if a.startswith("--only=")]
    targets = TARGETS if not only else [t for t in TARGETS if t["work_slug"] in only]
    conn = sqlite3.connect(DB_PATH)
    totals = {"dl": 0, "skip": 0, "err": 0, "bytes": 0}
    try:
        for t in targets:
            c = scrape_target(conn, t)
            for k in totals:
                totals[k] += c[k]
        conn.execute(
            "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
            "VALUES (?, ?, ?, ?, ?)",
            ("07_scrape_internet_archive.py", "SCRAPE", "images", totals["dl"],
             f"items={[t['item'] for t in targets]} totals={totals}"),
        )
        conn.commit()
    finally:
        conn.close()
    print("\n=== TOTALS ===")
    for k, v in totals.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main(sys.argv[1:])
