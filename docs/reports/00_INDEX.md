# Beat-Em-Up Alchemy: Image Database & Asset Pipeline — Report Index

**Project:** Cascading-disaster alchemy beat-em-up (working title: *Alchemy Beatdown* / *Heldscalla Brawler* / TBD)
**Date:** 2026-04-25
**Scope:** Plan for an image database of historical alchemical illustrations + pipeline to pixelated game assets, with damage physics and bodily-effect models, drawing on the user's existing scholarly DBs (Claudiens, EmeraldTablet, renaissance magic, hypnerotomachia, digby-game).

---

## Why these reports exist

A megabase query (`reports/2026-04-25_13_alchemy_game_obsessions.md`, 156 rows) shows this concept is **not new** — it is a 17-year recurring obsession (first surfaced 2009-10-05 on Twitter: *"project: invent Atari style versions of alchemy boardgame - players try to avert lab accidents while producing chemicals medicine and metals"*).

Across that span the design has accumulated stable elements:

- **Lab equipment as interactive obstacles** (alembic, crucible, athanor, retort, fume hood)
- **Cascading disasters** as the central pleasure (a crucible cracks → molten lead spray → ignites alembic → vapor cloud → next chain)
- **Status-ailment system** for affected alchemists (fume-green, burn-red, transmuted-gold), portable across worker-placement tokens, RPG sprites, or beat-em-up character damage states
- **Scholarly grounding**: the historical chemistry, vitriol trade, artisanal workshop, alchemical iconography are inputs, not flavor

The current ask — beat-em-up + medieval images → pixel sprites + damage/bodily effects — is the **fighting-game expression** of a design lineage that has previously taken board-game, roguelike, pinball, puzzle, and tower-defense forms.

The scholarly substrate to support it (`atalanta.db`, `emerald_tablet.db`, `renmagic.db`, `hp.db`) is now built. That is what changed.

---

## Report inventory

| # | Report | Aspect |
|---|---|---|
| 01 | [Image Database Plan](01_IMAGE_DATABASE_PLAN.md) | Sources, schema, curation pipeline, copyright |
| 02 | [Lab Furniture Taxonomy](02_LAB_FURNITURE_TAXONOMY.md) | Asset catalog: athanor, alembic, retort, etc. with sprite specs |
| 03 | [Pixelation Pipeline](03_PIXELATION_PIPELINE.md) | Medieval images → pixel sprites: workflow, tools, parameters |
| 04 | [Materials & Damage Model](04_MATERIALS_DAMAGE_MODEL.md) | Glass, copper, iron, ceramic, lead — thresholds and breakage modes |
| 05 | [Lab Accidents Catalog](05_LAB_ACCIDENTS_CATALOG.md) | Historical accident archetypes → cascade chain mechanics |
| 06 | [Bodily Effects Model](06_BODILY_EFFECTS.md) | Effects on human / monster / animal bodies (humoral + chemical) |
| 07 | [Pipeline Integration](07_PIPELINE_INTEGRATION.md) | How this connects to atalanta.db, emerald_tablet.db, digby-game |

---

## Reading order

- **Designing the DB first?** Read 01 → 02 → 04 → 07.
- **Producing sprites this week?** Read 03 → 02 → 01.
- **Designing combat mechanics?** Read 05 → 06 → 04.
- **Connecting to existing scholarship?** Read 07 first, then 01.

---

## Three constraints these reports respect

1. **No re-doing solved problems.** The user already has 51 emblem images sourced (Atalanta), a multi-register dictionary (128 terms × 4 registers), 41 historical alchemists modeled (EmeraldTablet), and a working reagent-synthesis engine (digby-game). The image DB extends this constellation; it does not replace any of it.
2. **Public domain only for assets.** Wikimedia Commons, Internet Archive, BnF Gallica, BSB, Wellcome Collection (CC0), British Library Public Domain. **Furnace & Fugue is reference-only** (CC BY-NC-ND — cannot ship).
3. **Provenance on every asset.** Every sprite carries `source_manuscript`, `source_folio`, `license`, `derivation_chain` (raw → pixelated → game-ready). Same provenance discipline as the scholarly DBs. AI-generated assets are explicitly tagged `source_method='AI_GEN'` and reviewed.

---

## What this is NOT

- **Not a game design document.** The reports stop at the asset/data layer. Combat balance, controls, scene flow, narrative — out of scope for this set.
- **Not a product spec.** No timelines, no platform decisions, no engine choice. Tooling is described but not selected.
- **Not exhaustive.** Each report is 600–1500 words and assumes the user will iterate. Where I had to choose between "complete" and "actionable," I chose actionable.

---

## Next decisions the user should make

After reading these:

1. **Engine** — does the beat-em-up go in the existing digby-game React/Electron stack (reuse synthesis engine), or a fresh Godot/Phaser project? Affects sprite format choices in Report 03.
2. **Era anchor** — does this game pull all eras (antique → 17th c.) or commit to a window (e.g., late-medieval Latin West, c.1300–1500)? Affects which manuscripts seed Report 01.
3. **Bestiary or no bestiary?** Reports 02 and 06 both branch on whether monsters/animals are first-class enemies or only narrative props.

These are not questions I will resolve. They are flagged so the user can decide before committing engineering time.
