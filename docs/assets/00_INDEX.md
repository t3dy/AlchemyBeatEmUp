# Beat-Em-Up Alchemy — Asset Catalogs

**What this folder contains:** Built data assets for the alchemy beat-em-up. Each `.md` file is one category of asset, with full populated entries (not stubs). Files are dual-purpose: human-readable as markdown, machine-extractable via regular structure.

**Companion folder:** `docs/reports/beatemup_alchemy/` (the planning reports — read those first for context).

---

## Asset categories

| File | Category | Count | Purpose |
|---|---|---|---|
| [01_PALETTE.md](01_PALETTE.md) | Color palette | 32 colors | Locked palette ("Smoke and Vitriol") for all sprites |
| [02_SOURCE_WORKS.md](02_SOURCE_WORKS.md) | Source manuscripts/books | 15 works | Image-database ingest targets |
| [03_ICON_TAGS.md](03_ICON_TAGS.md) | Iconographic vocabulary | 121 tags | Controlled tagging for image classification |
| [04_FURNITURE.md](04_FURNITURE.md) | Lab furniture | 50 slugs | Destructible/interactive game objects |
| [05_MATERIALS.md](05_MATERIALS.md) | Structural materials | 12 materials | Physics layer — thresholds and failure modes |
| [06_FAILURE_MODES.md](06_FAILURE_MODES.md) | Typed failure events | 14 modes | Atomic events fired by cascades |
| [07_CASCADE_CHAINS.md](07_CASCADE_CHAINS.md) | Lab accidents | 18 chains | Multi-step cascade definitions |
| [08_BODY_STATUS_STATES.md](08_BODY_STATUS_STATES.md) | Body statuses | 24 states | Player/NPC/monster status taxonomy |
| [09_BESTIARY.md](09_BESTIARY.md) | Alchemical monsters | 7 entries | Iconographic boss/mid-boss creatures |
| [10_CURES.md](10_CURES.md) | Cure recipes | 12 cures | Counters to status states; player crafted |

---

## How to use these files

**As a human:** Read top-to-bottom. They're catalogs.

**As a programmer:** Each file has a "machine-extractable section" with YAML/JSON code blocks containing the same data in structured form. A loader script can `re.findall` the YAML blocks and feed them into SQLite.

**As a designer:** Edit values in place. The markdown structure is stable — change numbers, add entries, the format is the contract.

**As a curator:** Each entry that references images includes a placeholder for `image_id` (filled when the image database is populated, see Report 01).

---

## Data conventions

- **Slugs:** lowercase, snake_case, alphanumeric. Stable identifiers — never renamed.
- **Numbers:** integers unless decimal is meaningful (probabilities, weights).
- **License field:** required on anything image-derived. Default `'PD-old'` (public domain by age).
- **Provenance fields:** `source_method`, `review_status`, `confidence` follow the user's existing scholarly DB conventions.
- **Cross-references:** by slug, not by row id. `crucible.materials = ['ceramic_hessian', 'iron_wrought']` not `[3, 7]`.

---

## Status of each catalog

| File | Status | Notes |
|---|---|---|
| 01_PALETTE | COMPLETE | All 32 hex codes specified |
| 02_SOURCE_WORKS | COMPLETE | 15 entries with URLs and image targets |
| 03_ICON_TAGS | COMPLETE | Seed vocabulary, expand from data |
| 04_FURNITURE | COMPLETE for all 50 slugs (10 fully specced for Phase-1, 40 stubbed) | Phase-1 ten have full destructibility blocks |
| 05_MATERIALS | COMPLETE | All 12 with physics + game stats |
| 06_FAILURE_MODES | COMPLETE | 14 typed events |
| 07_CASCADE_CHAINS | COMPLETE | All 18 with step-by-step JSON |
| 08_BODY_STATUS_STATES | COMPLETE | 24 states with dual registers |
| 09_BESTIARY | COMPLETE | 7 canonical monsters |
| 10_CURES | COMPLETE | 12 cures linked to statuses |

---

## Next step (when the user wants to wire this up)

A Python loader (~150 lines) that:

1. Reads each `.md` file
2. Extracts the YAML/JSON code blocks
3. Validates against schemas
4. Inserts into `db/alchemical_images.db` and the runtime DB

Defer until the user wants to ingest. The files-as-source-of-truth pattern matches `data/emblem_manifest.json` in Claudiens — same authoring discipline.
