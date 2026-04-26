# Report 02 — Lab Furniture Taxonomy

**Goal:** A catalog of historical alchemical lab furniture — the *interactive obstacles* of the beat-em-up — drawn from period sources. Each entry includes its historical referent, primary visual sources, sprite-spec target, and the role it plays as a destructible/cascading object in combat.

This is the asset list. Reports 04 (materials/damage) and 05 (accidents) attach physics and behavior to this catalog.

---

## 1. The taxonomy at a glance

Fourteen primary categories, ~50 furniture types. Each row maps a *historical thing* to a *game asset class*.

### A. Heat sources (fuel-burning, structural backbone)

| Slug | Historical name | Period | Material | Primary source images |
|---|---|---|---|---|
| `athanor` | Athanor (philosopher's furnace) | 13th c.+ | Brick + iron grate | Khunrath foldout; Libavius pls. 5–7 |
| `reverberatory_furnace` | Reverberatory / wind furnace | 15th c.+ | Brick | Libavius; Biringuccio *De la Pirotechnia* (1540) |
| `wind_furnace` | Open-mouth wind furnace | Antique–17th c. | Clay/brick | Geber pseudo-MSS |
| `descensory_furnace` | Descensory (downward distillation) | 14th c.+ | Iron+clay | Bonus Ferrarensis |
| `forge` | Smith's forge (artisanal crossover) | All | Stone/brick | Mutus Liber pl. 4 |
| `lamp_furnace` | Oil-lamp furnace (athanor variant) | 17th c. | Glass+iron | Glauber illustrations |

### B. Distillation vessels (most numerous, most prone to disaster)

| Slug | Historical name | Material | Primary source |
|---|---|---|---|
| `alembic` | Alembic (Arabic *al-anbīq*) | Glass / copper | Atalanta plates; Mutus Liber |
| `cucurbit` | Cucurbita (the gourd-shaped lower flask) | Glass | Libavius |
| `retort` | Retort (long-necked) | Glass | Splendor Solis pl. 6; Libavius |
| `pelican` | Pelican (self-circulating, for cohobation) | Glass | Khunrath; Mutus Liber |
| `aludel` | Aludel (sublimation pots, stacked) | Ceramic | Geber pseudo-MSS |
| `still_head` | Still-head + worm condenser | Copper/glass | Biringuccio; Libavius |

### C. Fire-resistant containers

| Slug | Historical name | Material | Notes |
|---|---|---|---|
| `crucible` | Crucible (most iconic accident vessel) | Hessian clay / graphite | The "molten lead" sprayer in the user's design lineage |
| `scorifier` | Scorifier (assay cup) | Bone ash | Small, cup-form |
| `cupel` | Cupel (lead-absorbing cup for cupellation) | Bone ash | Used in metals refining |
| `roasting_dish` | Roasting dish | Iron/ceramic | For ore preparation |

### D. Mixing / measuring

| Slug | Historical name | Material |
|---|---|---|
| `mortar_pestle` | Mortar and pestle | Stone, bronze, glass |
| `balance` | Beam balance with weights | Iron + brass weights |
| `funnel` | Funnel | Glass / horn |
| `bellows` | Bellows (heat control) | Wood + leather |

### E. Containment / preparation

| Slug | Historical name | Material |
|---|---|---|
| `water_bath` | Balneum mariae (Mary's bath) | Copper basin |
| `sand_bath` | Balneum arenae (sand bath) | Iron pan + sand |
| `ash_bath` | Cinerem | Iron pan + ash |
| `dung_bed` | Fimus equinus (horse dung incubation) | Wood crate + dung |

### F. Storage

| Slug | Historical name |
|---|---|
| `phial_rack` | Phial / matras rack with stoppered glass |
| `jar_shelves` | Apothecary jars on shelves (slipware ceramic) |
| `mineral_cabinet` | Cabinet of curiosities / minerals |
| `book_pile` | Stack of folios (the symbolic "library corner") |
| `parchment_scroll` | Hanging scrolls / Ripley scroll on wall |

### G. Workspaces

| Slug | Historical name |
|---|---|
| `workbench` | Slate / oak workbench |
| `lectern` | Lectern with open book |
| `astrolabe_stand` | Astrolabe / armillary on stand |
| `forge_anvil` | Anvil + smith's tools |

### H. Atmosphere / scenery

| Slug | Notes |
|---|---|
| `chimney_hood` | Hood over athanor for venting (proto fume hood) |
| `window_grate` | Latticed window |
| `crucifix` | Crucifix / sacra (Khunrath uses these heavily) |
| `peacock_pelt` | Hanging peacock — alchemical iconography |
| `dragon_skin` | Mounted/hung dragon (lambskin painted) |

### I. Animal/monster props (bestiary boundary — see Report 06)

| Slug | Origin |
|---|---|
| `green_lion` | Aurora Consurgens; Crowning of Nature |
| `red_dragon` | Lambsprinck pl. 4 |
| `black_crow` | Splendor Solis pl. 4 |
| `white_swan` | Splendor Solis pl. 5 |
| `peacock` | Splendor Solis pl. 7 (cauda pavonis) |
| `ouroboros` | Chrysopoeia of Cleopatra (3rd c.) — appears as decoration on furniture |

These are simultaneously **scenery** (painted on cabinet doors, vessels, walls) and **enemies** (combat encounters in process levels). The duality is the point.

---

## 2. Per-asset spec template

For each furniture slug, the database stores:

```json
{
  "slug": "crucible",
  "display_name": "Crucible",
  "category": "FIRE_CONTAINER",
  "historical_period": "13th–18th c.",
  "primary_material": "fired_clay_hessian",
  "secondary_materials": ["graphite_lined_variant"],
  "typical_contents": ["molten_lead", "molten_antimony", "molten_silver", "ore_prill"],
  "destructibility": {
    "hp": 60,
    "shatter_threshold_mpa": 12,
    "thermal_shock_celsius_per_sec": 200,
    "primary_failure_mode": "RADIAL_CRACK_THEN_SHATTER",
    "secondary_failure_mode": "BOTTOM_BLOWOUT"
  },
  "on_break": {
    "spawns": ["molten_lead_pool", "ceramic_shard_burst", "ash_cloud"],
    "ignites_nearby": ["dry_cloth", "parchment", "hair", "dung_bed"],
    "damage_type": "BURN+IMPACT",
    "cascade_chain_id": "C-01"
  },
  "image_refs": [
    {"image_id": 142, "manuscript": "Splendor Solis", "folio": "pl. 11"},
    {"image_id": 287, "manuscript": "Khunrath Amphitheatrum"}
  ],
  "sprite_spec": {
    "size": "32x48",
    "frames_idle": 1,
    "frames_destruction": 4,
    "palette": "EARTH_FIRE_8"
  }
}
```

This is one row, machine-readable, that:
- The image database (Report 01) populates `image_refs`
- The pixelation pipeline (Report 03) consumes `sprite_spec` and produces the actual PNG
- The damage model (Report 04) populates `destructibility`
- The cascade engine (Report 05) consumes `on_break.cascade_chain_id`
- The bodily-effects model (Report 06) consumes `damage_type`

**The furniture taxonomy is the join key for the entire system.**

---

## 3. Phase-1 furniture set (10 items, MVP)

Don't try to ship all 50 in v1. Pick a **canonical lab scene** with these ten:

1. `athanor` (centerpiece heat source)
2. `crucible` (the iconic accident)
3. `alembic` (paired with cucurbit on the athanor)
4. `cucurbit`
5. `retort` (foreground, fragile)
6. `mortar_pestle` (handheld weapon candidate)
7. `bellows` (interactive — pump for heat surge mechanic)
8. `phial_rack` (8 phials destructible individually → small spills)
9. `book_pile` (flammable, not destructible structurally)
10. `workbench` (the floor of the brawl, where ingredients sit)

Plus one decorative-but-destructible: `peacock_pelt` or `dragon_skin`.

**Why this ten:** Each is *visually distinct*, *historically attested in single-image scenes* (so one source-image gives multiple sprites), and *occupies a different cascade role* (heat source vs. fragile vessel vs. ignition fuel vs. weapon vs. ground).

---

## 4. Multi-source consolidation

A core challenge: the **same physical thing** is drawn differently across manuscripts. The `images` table will have many rows for "an alembic" — but the furniture taxonomy needs one entry.

Solution: keep the canonical taxonomy minimal (~50 slugs). Each slug has a *primary reference image* (chosen by the curator) plus N supporting images. The pixelation pipeline (Report 03) draws from the primary; supporting images are training references for AI-assisted variants.

The `image_tags` join lets the curator query: *"show me every alembic image we have"* → and pick the best for the sprite source. The taxonomy is curated, the image set is broad.

---

## 5. Bestiary boundary (Phase-2 question)

Reports 02 and 06 both branch here. The taxonomy treats `green_lion`, `red_dragon`, `peacock`, etc. as **furniture-adjacent** (they appear painted on walls, cabinets, scrolls). But in a beat-em-up they could also be **enemies** — first-class combat actors.

Two valid models:

- **Model A (decorative):** Beasts are scenery and process metaphors. Enemies are humans (rival alchemists, soldiers, plague doctors). Cascading lab disasters are the threat layer.
- **Model B (bestiary):** Beasts are mid-bosses. Each color stage (nigredo→albedo→citrinitas→rubedo) summons a beast (crow, swan, peacock, lion). The lab itself becomes the boss arena.

Model B is more game-y, more recognizable, more dependent on monster-sprite asset work. Model A is more historically grounded, more amenable to the cascading-disaster pleasure that has anchored the design for 17 years.

**Decide before Report 06 generates monster body-effect tables.** No wrong answer; the asset-pipeline cost differs by ~3×.

---

## 6. Tools that already exist (reuse)

The user's `digby-game` already models reagents and recipes (`/c/Dev/digby-game/src/data/schema.ts`, `Reagent`, `Recipe`, `Encounter`). The furniture taxonomy is the *spatial counterpart* to that ingredient model — what reagents act *on*, what they cascade *through*. Reuse:

- The provenance pattern (`source_method`, `review_status`)
- The JSON manifest format (each furniture slug → manifest entry)
- The Maker-Suite UI pattern from `digby-game/src/components/editor/` if a furniture editor is needed

`digby-game` does NOT need to be the engine. But its schema/pattern conventions should be inherited.

---

## 7. What this report does NOT decide

- Sprite resolution (32×32 vs. 32×48 vs. 64×64) — see Report 03
- Animation frame counts for destructible objects — see Report 03
- Monster vs. decorative-only treatment of beasts — see Report 06 boundary discussion
- Whether furniture slugs map 1:1 to combat objects or include sub-variants (e.g., `alembic_small` vs. `alembic_great`) — emergence from playtest, don't over-design

The taxonomy gives names. The next reports give them physics, accidents, and effects.
