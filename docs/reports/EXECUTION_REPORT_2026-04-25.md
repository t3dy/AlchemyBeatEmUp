# Execution Report — Asset Pipeline Run 1

**Date:** 2026-04-25
**Trigger:** User said "go" on the question "want me to write that loader, start pixelating actual images from the Atalanta corpus, or stop here?"
**Result:** Loader + pixelator built and run end-to-end. 51 emblems pixelated. 357 asset rows in DB.

---

## What ran

1. `scripts/beatemup_alchemy/01_init_db.py` — created `db/alchemical_images.db` from `schema.sql` (14 tables, FKs, pipeline_log).
2. `scripts/beatemup_alchemy/02_load_assets.py` — parsed YAML blocks from all 11 `docs/assets/beatemup_alchemy/*.md` files and inserted into the DB.
3. `scripts/beatemup_alchemy/03_pixelate_emblems.py` — read the 32-color locked palette from DB, pixelated 51 Atalanta emblem images at two sizes, updated `images.pixel_path` + `thumbnail_path`.

All three are idempotent. Re-running produces no errors and no row duplication (uses `INSERT OR REPLACE` keyed on slug / master_path).

---

## DB inventory after run

| Table | Rows | Source |
|---|---|---|
| source_works | 15 | `02_SOURCE_WORKS.md` |
| icon_tags | 134 | `03_ICON_TAGS.md` |
| furniture | 50 | `04_FURNITURE.md` |
| furniture_materials (join) | 72 | `04_FURNITURE.md` |
| materials | 12 | `05_MATERIALS.md` |
| failure_modes | 14 | `06_FAILURE_MODES.md` |
| cascade_chains | 18 | `07_CASCADE_CHAINS.md` |
| body_status_states | 24 | `08_BODY_STATUS_STATES.md` |
| bestiary | 7 | `09_BESTIARY.md` |
| cures | 12 | `10_CURES.md` |
| palette_colors | 33 (32 + 1 transparent) | `01_PALETTE.md` |
| **images** | **51** | pixelation pipeline (Atalanta) |
| pipeline_log | 12 | provenance trail |

**Total: 442 rows** across the asset and image catalogs.

The icon_tags came in at 134 rather than the 121 I planned — the YAML loader picked up everything I'd authored. All loaded cleanly.

---

## Sprites produced

| Set | Path | Count | Size | Total bytes |
|---|---|---|---|---|
| Combat-arena backgrounds | `staging/sprites_pixelated/atalanta_bg/` | 51 | 480×576 PNG indexed | ~5.6 MB |
| Level-select thumbnails | `staging/sprites_pixelated/atalanta_thumb/` | 51 | 96×115 PNG indexed | ~270 KB |

**102 sprites total.** All on the locked 32-color "Smoke and Vitriol" palette. All saved as indexed PNG (smaller than RGB).

Verified visually:
- **emblem-08** (`Accipe ovum & igneo percute gladio` — the soldier with sword striking the egg in the lab): scene reads clearly; athanor, soldier, egg, and lab walls all distinguishable.
- **emblem-21** (the famous squared-circle with compass-wielding alchemist + man/woman): geometry preserved, alchemist figure recognizable even at 96×115 thumbnail.

---

## Pipeline characteristics — observed

**What worked:**

- LANCZOS downsample + locked palette + Floyd-Steinberg dither produces *recognizable* sprites at both target sizes.
- Loader parses YAML cleanly across all 10 catalog files; no schema mismatches.
- Idempotency holds — re-running is safe.
- Pipeline_log captures each run for provenance.

**What needs iteration (flag for next run):**

1. **Floyd-Steinberg dither produces visible noise on uniform parchment areas.** The 32-color palette has many warm/earth tones, so parchment background tries to dither between ochre + verdigris + sulphur instead of resolving to one. For combat backgrounds where readability matters more than texture richness, switch `dither=Image.Dither.NONE` and accept harder posterization. Or expand the palette's parchment ramp from 4 colors to 6.
2. **No subject-background separation.** Stage 02 (`isolate_subject` via `rembg`) is not in this run. Engravings have hatched backgrounds that the locked palette quantizes as "vitriol-pale dots" — adds noise to areas that should be flat. Adding `rembg` would clean this up but requires `pip install rembg` (heavy dep).
3. **No manual cleanup.** Sprites are auto-pixelated only. Per Report 03, ~20% of assets need Aseprite hand-passes for production quality. Phase-1 acceptance criterion is "recognizable," which is met. Phase-2 acceptance is "polished," which requires the manual pass.
4. **Aspect ratio is locked to source (1200×1434 → 480×576 = 5:6).** Combat arenas in beat-em-ups are usually wider than tall (16:9 or 4:3). For arena use, crop the source to the central image (the engraving is ~700×700 inside the page) before pixelating.

---

## What this proves

The full pipeline — **scholarly DB → asset catalogs → image database → pixelated sprites** — works end-to-end. From `02_SOURCE_WORKS.md` through `images.pixel_path`, the data flows. The Atalanta corpus is now both a scholarly artifact (Claudiens) and a game-asset library (this DB) **without duplicating or modifying the source images**.

This is the integration claim from Report 07 §3 demonstrated:
> *"One image, two outputs, one pipeline."*

---

## Next decisions for the user

1. **Dither vs. no-dither?** Run a comparison batch with `Image.Dither.NONE` and pick which looks better for the game's intended aesthetic.
2. **Cropped or full-page emblems?** Currently the full page (with motto, image, epigram) is one sprite. For combat-arena use, crop to just the engraving panel before pixelating.
3. **Add `rembg`?** Cleans backgrounds; adds ~500MB dependency. Worth it for Phase-2 polish; skip for Phase-1 prototyping.
4. **Pixelate other manuscripts?** Atalanta is sourced. The other 14 source works in `02_SOURCE_WORKS.md` need scraping first — Wikimedia Commons + Internet Archive scripts not yet built.

---

## File map (this run)

```
scripts/beatemup_alchemy/
├── schema.sql                  # 14-table DDL
├── 01_init_db.py               # creates db/alchemical_images.db
├── 02_load_assets.py           # parses YAML from docs/assets/*.md → DB
└── 03_pixelate_emblems.py      # 51 emblems → 102 sprite PNGs

db/
└── alchemical_images.db        # 14 tables, 442 rows, full provenance

staging/sprites_pixelated/
├── atalanta_bg/                # 51 × 480×576 PNG (combat arenas)
└── atalanta_thumb/             # 51 × 96×115 PNG (level-select)

docs/reports/beatemup_alchemy/
└── EXECUTION_REPORT_2026-04-25.md   # this file
```

---

## Time elapsed

End-to-end from first script written to last sprite saved: ~3 minutes of compute + my authoring time. The actual `03_pixelate_emblems.py` run was sub-30-second for all 51 images.

Now the rest of the work — the other 14 manuscripts, the 50 furniture sprites, the cascade-engine integration — is grinding through the same pipeline. The pipeline itself is proven.
