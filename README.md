# AlchemyBeatEmUp

A scholarly digital-humanities pipeline that turns historical alchemical illustrations into pixel-art assets for a beat-em-up game where the **lab itself is the boss** — cascading disasters, real-physics damage models, and bodies that suffer both medical and alchemical consequences.

This repository contains:

- **324 pixelated sprites** drawn from 13 historical manuscripts (1499–1677)
- A **pixelation pipeline** (Python + Pillow) that converts engravings into game-ready sprites on a locked 32-color palette
- **8 planning reports** describing the image database, lab furniture taxonomy, materials physics, lab-accident cascade chains, bodily-effect models, and integration with existing scholarly databases
- **11 asset catalogs** (palette, source works, icon tags, furniture, materials, failure modes, cascade chains, body status states, bestiary, cures) — each both human-readable and machine-extractable as YAML
- A **SQLite database** (`db/alchemical_images.db`) hosting all of it, with provenance on every row
- A **static web viewer** that displays all sources side-by-side with their pixelated counterparts

---

## Live gallery

> **🎨 [Browse the gallery](https://t3dy.github.io/AlchemyBeatEmUp/)** *(GitHub Pages)*

Click any card to open a comparison modal. Toggle "Compare slider" for an interactive wipe between the historical engraving and the pixelated sprite.

---

## What's in here

```
AlchemyBeatEmUp/
├── README.md                 # this file
├── index.html, style.css,    # static web viewer (deployed to GitHub Pages)
│   script.js, data.json
├── db/alchemical_images.db   # SQLite source of truth, 14 tables, 442+ rows
├── docs/
│   ├── reports/              # 8 planning reports (architecture, design)
│   └── assets/               # 11 asset catalogs (palette, furniture, etc.)
├── scripts/                  # 7 Python scripts (pipeline)
│   ├── schema.sql
│   ├── 01_init_db.py
│   ├── 02_load_assets.py
│   ├── 03_pixelate_emblems.py
│   ├── 04_scrape_wikimedia.py
│   ├── 05_pixelate_all.py
│   ├── 06_export_to_json.py
│   └── 07_scrape_internet_archive.py
├── staging/
│   ├── raw_images/           # 324 historical scans by source manuscript
│   └── sprites/              # 648 pixelated PNGs (background + thumbnail per image)
└── site/images/emblems/      # 51 Atalanta Fugiens emblem images (curated source)
```

---

## The corpus

| Source | Date | Images | License |
|---|---|---|---|
| Atalanta Fugiens (Maier) | 1618 | 51 | PD-old |
| Aurora Consurgens | c. 1450 | 30 | PD-old |
| Rosarium Philosophorum | 1550 | 25 | PD-old |
| De la Pirotechnia (Biringuccio) | 1540 | 20 | CC BY 3.0 |
| De Lapide Philosophico (Lambsprinck) | 1599 | 20 | PD-old |
| Splendor Solis | c. 1582 | 17 | PD-old |
| De Re Metallica (Agricola) | 1556 | 16 | PD-old |
| Mutus Liber | 1677 | 11 | PD-old |
| Amphitheatrum Sapientiae (Khunrath) | 1595 | 9 | PD-old |
| Symbola Aureae Mensae (Maier) | 1617 | 28 | PD-old (IA scan) |
| Furni Novi Philosophici (Glauber) | 1648 | 25 | PD-old (IA scan) |
| Geberis Philosophi Summa | 1525 | 25 | PD-old (IA scan) |
| Ripley Scrolls | 15th c. | 16 | PD-old |
| Libavius Alchymia | 1606 | 24 | PD-old (IA scan) |
| (Long-tail targets specified, not yet ingested) | — | — | — |

Provenance recorded for every image: source manuscript, license, original URL, retrieval date, source method (`SCAN_WIKIMEDIA`, `SCAN_INTERNET_ARCHIVE`, `PIXELATE_PIPELINE`).

---

## The palette: "Smoke and Vitriol"

A locked 32-color palette grouped into eight ramps: earth (clay/brick), metal (iron), glass, copper/brass (with verdigris), fire, sulphur, vitriol, and bio (parchment + blood). All sprites use this palette and only this palette. Status-effect overlays are achieved by palette swap, not new colors.

A GIMP-format palette file is in [docs/assets/01_PALETTE.md](docs/assets/01_PALETTE.md).

---

## The pipeline

```
                               +---------------------------------+
                               |  docs/assets/*.md               |
                               |  (11 YAML catalogs, hand-edited)|
                               +-----------------+---------------+
                                                 |
                                          02_load_assets.py
                                                 v
+----------------+  04_scrape  +---------+  +---------------------+
|  Wikimedia     +-----------> |  raw    |  | alchemical_images   |
|  Commons API   |             | images  |  |        .db          |
+----------------+  rate-      | on disk +-->+   (442+ rows)       |
                    limited    +----+----+  |                     |
+----------------+  07_scrape       |       |  source_works (15)  |
| Internet       +------------------+       |  images       (324) |
| Archive        |                          |  furniture    (50)  |
+----------------+                          |  materials    (12)  |
                                            |  cascades     (18)  |
                          05_pixelate_all   |  ... (10 tables)    |
                                |           +----------+----------+
                                v                      |
                         +----------------+      06_export_to_json
                         | sprites/       |            v
                         | (480x576 PNG + |     +-------------+
                         |  96x115 thumb) |     | data.json   |
                         +-------+--------+     +------+------+
                                 |                     |
                                 +---------+-----------+
                                           v
                                    +-------------+
                                    | web viewer  |
                                    | (index.html)|
                                    +-------------+
                                           |
                                           v
                                  GitHub Pages live site
```

All scripts are idempotent (`INSERT OR REPLACE` keyed on slug or hash; pixelator skips images that already have `pixel_path`).

---

## Quick start

Requires Python 3.11+, Pillow, requests, PyYAML.

```bash
pip install pillow requests pyyaml

# (1) Initialize the DB
python scripts/01_init_db.py

# (2) Load asset catalogs from the docs/assets/*.md YAML blocks
python scripts/02_load_assets.py

# (3) Scrape (skip if you only want to use the included assets)
python scripts/04_scrape_wikimedia.py
python scripts/07_scrape_internet_archive.py

# (4) Pixelate everything that isn't pixelated yet
python scripts/05_pixelate_all.py

# (5) Export the JSON the viewer reads
python scripts/06_export_to_json.py

# (6) Serve the viewer locally
python -m http.server 8082
# → open http://localhost:8082/
```

---

## The reports

Read [docs/reports/00_INDEX.md](docs/reports/00_INDEX.md) for the route through the design.

| # | Report | Aspect |
|---|---|---|
| 01 | Image Database Plan | sources, schema, curation |
| 02 | Lab Furniture Taxonomy | ~50 furniture slugs |
| 03 | Pixelation Pipeline | 5-stage workflow + tooling |
| 04 | Materials & Damage Model | 12 materials with real physics |
| 05 | Lab Accidents Catalog | 18 cascade chains with citations |
| 06 | Bodily Effects Model | dual-register status states |
| 07 | Pipeline Integration | cross-DB join scheme |
| EXEC | Execution Report | what's been built so far |

---

## Why this exists

A megabase query over the author's prompt history surfaced this as a **17-year recurring obsession** (first appearance: 2009-10-05 on Twitter — *"project: invent Atari style versions of alchemy boardgame - players try to avert lab accidents while producing chemicals medicine and metals"*). The exact "crucible cracks → molten lead spray → cascading disaster" mechanic recurs across board-game, pinball, roguelike, puzzle, tower-defense, and beat-em-up framings spanning 2009–2026.

What changed in 2026 is that the scholarly substrate to support it — the [Atalanta Fugiens](https://github.com/t3dy/AtalantaClaudiens) digital humanities database, the EmeraldTablet hermetic corpus, the renaissance-magic terminology DB — became built. This repository is that substrate, retargeted as a game-asset pipeline.

---

## Constraints respected

1. **Public domain only for assets** (with limited CC BY 3.0 for Biringuccio scans). Furnace & Fugue (CC BY-NC-ND) is reference-only.
2. **Provenance on every datum** — `source_method`, `review_status`, `license`, `source_url` are required fields; AI-generated content is explicitly tagged.
3. **No frameworks in the viewer** — vanilla HTML/CSS/JS, in keeping with the parent project's discipline.
4. **Idempotent scripts** — all pipeline stages can be re-run safely.
5. **SQLite as the single source of truth** — the `.md` asset catalogs are also authoritative (their YAML round-trips into the DB), but live state lives in the DB.

---

## Status

This is a **planning + asset-pipeline artifact**, not a playable game. The reports describe a beat-em-up with cascading lab accidents and a dual-register bodily effects model; the assets are the data layer that game would consume.

To go from this to a game would require an engine choice (Godot 4 recommended for 2D pixel-art beat-em-up) and implementation of the cascade engine described in [docs/reports/05_LAB_ACCIDENTS_CATALOG.md](docs/reports/05_LAB_ACCIDENTS_CATALOG.md).

---

## License

- **Code (scripts, viewer):** MIT
- **Reports and asset catalogs (docs/):** CC BY 4.0
- **Pixelated sprites (staging/sprites/):** Derived works inherit the source license. Most are PD; some (Biringuccio) are CC BY 3.0 — required attribution preserved in `images.source_url` per row.
- **Source images (staging/raw_images/, site/images/emblems/):** as documented per file in the database (`license` column).

---

## Acknowledgments

Built as a side-pipeline to the [AtalantaClaudiens](https://github.com/t3dy/AtalantaClaudiens) digital-humanities project. Image sources: Wikimedia Commons, Internet Archive, e-codices Zürich, Wellcome Collection, British Library digitised manuscripts.

The scholarship anchor is H.M.E. De Jong's *Michael Maier's Atalanta Fugiens: Sources of an Alchemical Book of Emblems* (1969).
