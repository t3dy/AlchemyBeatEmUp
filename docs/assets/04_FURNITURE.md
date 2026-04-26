# Asset 04 — Lab Furniture (Destructible Game Objects)

**Purpose:** All 50 lab-furniture entries. The Phase-1 ten have full destructibility specs; the remaining 40 have minimal stubs ready for expansion.

**Pattern:** Each entry is a row in the furniture taxonomy that joins to materials (Asset 05), failure modes (Asset 06), cascade chains (Asset 07), and image references (image database, populated when ingest completes).

---

## Phase-1 ten (full specs)

### crucible

- **display:** Crucible
- **category:** FIRE_CONTAINER
- **period:** "13th–18th c."
- **materials:** [{slug: ceramic_hessian, weight: 0.9, role: PRIMARY}, {slug: iron_wrought, weight: 0.1, role: BANDING}]
- **typical_contents:** [molten_lead, molten_antimony, molten_silver, ore_prill]
- **destructibility:**
  - hp: 30
  - shatter_threshold_mpa: 12
  - thermal_shock_celsius_per_sec: 200
  - primary_failure_mode: RADIAL_CRACK_THEN_SHATTER
  - secondary_failure_mode: BOTTOM_BLOWOUT
- **on_break:**
  - cascade_chain: C-01-CRUCIBLE-MELT-BREAKTHROUGH
  - spawns: [molten_lead_pool, ceramic_shard_burst, ash_cloud]
  - ignites_nearby: [wood_oak, parchment_paper, cloth_linen, dung_bed]
  - damage_type: "BURN+IMPACT+TOXIC"
  - status_inflicted: "lead_poisoned+burned"
- **image_refs:** [splendor_solis pl. 11, khunrath_amphitheatrum, libavius pl. 5, atalanta_fugiens pl. 8, mutus_liber pl. 6]
- **sprite_spec:**
  - size: 32×48
  - frames_idle: 1
  - frames_destruction: 4
  - palette_groups: [EARTH, METAL, FIRE]
- **scholar_cite:** Biringuccio Bk. 7; Agricola Bk. 9; Martinón-Torres & Rehren 2014

### athanor

- **display:** Athanor (philosopher's furnace)
- **category:** HEAT_SOURCE
- **period:** "13th c.+"
- **materials:** [{slug: earth_brick, weight: 0.7, role: PRIMARY}, {slug: iron_cast, weight: 0.3, role: GRATE}]
  - (earth_brick uses earth + ceramic_hessian properties combined; treat as composite)
- **typical_contents:** [active_fire, hot_coal_bed, sand_bath_top]
- **destructibility:**
  - hp: 320
  - shatter_threshold: not applicable (structural)
  - thermal_shock: very high resistance
  - primary_failure_mode: GRATE_FRACTURE (cast iron grate breaks under heavy impact)
  - secondary_failure_mode: STRUCTURAL_COLLAPSE (Phase-2 — see C-05)
- **on_break:**
  - cascade_chain: C-05-FURNACE-COLLAPSE (when total HP < 20%)
  - spawns: [coal_ember_burst, smoke_column, structural_debris]
  - damage_type: "CRUSH+BURN"
- **interactive_uses:**
  - HEAT_SOURCE: items placed inside accumulate temperature
  - PUMP_BELLOWS: player can pump bellows here for sudden heat surge
- **image_refs:** [khunrath_amphitheatrum (the foldout), libavius pl. 5–7, mutus_liber pl. 4]
- **sprite_spec:**
  - size: 48×64
  - frames_idle: 1
  - frames_active: 4 (flickering interior)
  - frames_destruction: 6
  - palette_groups: [EARTH, METAL, FIRE]
- **scholar_cite:** Khunrath; Libavius; Newman & Principe corpus

### alembic

- **display:** Alembic (distillation cap)
- **category:** DISTILLATION_VESSEL
- **period:** "All (Arabic origin: al-anbīq)"
- **materials:** [{slug: glass_soda_lime, weight: 1.0, role: PRIMARY}]
  - (copper variant: alembic_copper, separate entry, would use copper_brass)
- **typical_contents:** [hot_distillate_vapor, condensing_liquid]
- **destructibility:**
  - hp: 4
  - shatter_threshold_mpa: 9
  - thermal_shock_celsius: 80 (cold draft destroys it)
  - primary_failure_mode: THERMAL_SHATTER
  - secondary_failure_mode: IMPACT_SHATTER
- **on_break:**
  - cascade_chain: C-02-ALEMBIC-THERMAL-SHATTER
  - spawns: [glass_shard_burst, hot_liquid_splash]
  - ignites_nearby: [cloth_linen, parchment_paper] if contents oily
  - damage_type: "IMPACT+BURN"
- **image_refs:** [atalanta_fugiens pl. 1+, mutus_liber pl. 6, libavius extensive, khunrath]
- **sprite_spec:**
  - size: 32×48
  - frames_idle: 1
  - frames_active: 3 (vapor wisps from spout)
  - frames_destruction: 4
  - palette_groups: [GLASS]
- **scholar_cite:** Libavius 1606 (cold draft warning); Khunrath

### cucurbit

- **display:** Cucurbit (the gourd-shaped lower flask)
- **category:** DISTILLATION_VESSEL
- **period:** All
- **materials:** [{slug: glass_soda_lime, weight: 1.0, role: PRIMARY}]
- **typical_contents:** [hot_liquid_being_distilled]
- **destructibility:**
  - hp: 4
  - thermal_shock_celsius: 80
  - primary_failure_mode: THERMAL_SHATTER
- **on_break:**
  - cascade_chain: C-03-RETORT-OVERFLOW (variant for cucurbit)
  - spawns: [glass_shard_burst, hot_liquid_pool]
- **image_refs:** [libavius pl. 8, mutus_liber pl. 11]
- **sprite_spec:**
  - size: 32×48
  - frames_idle: 1
  - frames_destruction: 4
- **note:** Always paired with an alembic on top + sand_bath under. The trio is one functional unit.

### retort

- **display:** Retort (long-necked bulb)
- **category:** DISTILLATION_VESSEL
- **period:** All
- **materials:** [{slug: glass_soda_lime, weight: 1.0, role: PRIMARY}]
- **typical_contents:** [acid, distillate, hot_reagent]
- **destructibility:**
  - hp: 4
  - thermal_shock_celsius: 80
  - primary_failure_mode: OVERPRESSURE_BURST
  - secondary_failure_mode: NECK_SNAP (long neck is fragile)
- **on_break:**
  - cascade_chain: C-03-RETORT-OVERFLOW (mainline) OR C-09-VITRIOL-SPLASH (if held vitriol)
  - spawns: [glass_shard_burst, content_splash]
  - damage_type: "IMPACT+CHEMICAL_BURN" (depending on contents)
- **image_refs:** [splendor_solis pl. 6, libavius extensive, geber_summa]
- **sprite_spec:**
  - size: 32×48
  - frames_idle: 1
  - frames_destruction: 4

### mortar_pestle

- **display:** Mortar and pestle
- **category:** TOOL_INTERACTIVE
- **period:** All
- **materials:** [{slug: ceramic_slipware, weight: 0.7, role: PRIMARY}, {slug: bone_horn, weight: 0.3, role: PESTLE}]
  - Or stone variant: stone_basalt material (not in Asset 05; treat as ceramic_slipware HP × 2)
- **typical_contents:** [powdered_substance]
- **destructibility:**
  - hp: 18
  - primary_failure_mode: IMPACT_SHATTER
- **on_break:**
  - spawns: [ceramic_shard_burst, powder_cloud]
  - powder cloud: depends on what was being ground (sulphur powder = SULPHUR_FUMES if in fire; arsenic = arsenic_cloud)
- **interactive_uses:**
  - WEAPON: pestle can be used as blunt weapon (player melee attack uses pestle slot)
  - GRIND: drop substance in mortar, hold action to grind
- **image_refs:** [mutus_liber pl. 3, libavius]
- **sprite_spec:**
  - size: 24×32
  - frames_idle: 1
  - frames_grind: 4
  - frames_destruction: 3

### bellows

- **display:** Bellows (heat control)
- **category:** TOOL_INTERACTIVE
- **period:** All
- **materials:** [{slug: wood_oak, weight: 0.5, role: HANDLE}, {slug: cloth_linen, weight: 0.3, role: BELLOWS_BAG}, {slug: iron_wrought, weight: 0.2, role: NOZZLE}]
- **destructibility:**
  - hp: 50
  - primary_failure_mode: IGNITION (cloth bag can catch fire)
  - secondary_failure_mode: IMPACT_BREAK (wood handle snaps)
- **interactive_uses:**
  - PUMP: player pumps to surge heat in adjacent furnace by +200°C for 60f
  - STRATEGIC: pump to OVER-HEAT a furnace and trigger C-04 oil-fire OR C-05 furnace-collapse intentionally
- **image_refs:** [mutus_liber pl. 4, biringuccio, agricola]
- **sprite_spec:**
  - size: 32×24
  - frames_idle: 1
  - frames_pump: 4
  - frames_destruction: 3

### phial_rack

- **display:** Phial rack (8 phials destructible individually)
- **category:** STORAGE
- **period:** All
- **materials:** [{slug: wood_oak, weight: 0.4, role: RACK}, {slug: glass_soda_lime, weight: 0.6, role: PHIALS_8}]
- **destructibility:**
  - rack_hp: 60
  - per_phial_hp: 4
  - typical_phial_contents: [vitriol, mercury_metal, aqua_vitae, oil, sulphur_powder, distillate, ink, water]
- **on_break:**
  - per phial: cascade chain depends on phial content (e.g., vitriol phial → C-09)
  - rack collapse: all remaining phials shatter simultaneously
- **interactive_uses:**
  - GRAB: player picks up a phial as throwable weapon (becomes projectile)
  - SHATTER_THROW: thrown phial inflicts content-typed damage on impact
- **image_refs:** [khunrath_amphitheatrum, mutus_liber pl. 11]
- **sprite_spec:**
  - size: 48×48 (rack)
  - per_phial: 8×16
  - frames_destruction: 6 (cascading shatter)

### book_pile

- **display:** Book pile (stack of folios)
- **category:** SCENERY_FLAMMABLE
- **period:** All
- **materials:** [{slug: parchment_paper, weight: 0.9, role: PAGES}, {slug: cloth_linen, weight: 0.1, role: BINDING_THREAD}]
- **destructibility:**
  - hp: 8 (very flammable)
  - primary_failure_mode: IGNITION
- **on_break:**
  - spawns: [flame_growing, smoke_column, page_ash_drift]
  - propagates: HIGH (catches very fast)
- **lore_hook:** when burned, randomly select N books from manuscript catalog (Asset 02) — they become "lost knowledge" for the rest of the run (no longer cite-able for new recipes)
- **image_refs:** [khunrath_amphitheatrum (library corner), atalanta_fugiens]
- **sprite_spec:**
  - size: 32×24
  - frames_destruction: 6 (slow burn animation)

### workbench

- **display:** Workbench (slate or oak)
- **category:** GROUND_SURFACE
- **period:** All
- **materials:** [{slug: wood_oak, weight: 1.0, role: PRIMARY}]
- **destructibility:**
  - hp: 200
  - primary_failure_mode: IGNITION (slow); IMPACT_BREAK (large impact)
- **on_break:**
  - if collapsed (50% burn or major impact): contents fall to ground; ingredients/tools spill
- **interactive_uses:**
  - SURFACE: most lab tasks require workbench as substrate
  - INGREDIENT_SLOTS: 6 visible ingredient slots on bench at any time
- **image_refs:** [khunrath_amphitheatrum, mutus_liber, libavius]
- **sprite_spec:**
  - size: 96×32 (long bench, foreground)
  - frames_destruction: 6

---

## Phase-2+ stubs (40 entries — minimal specs, expand as needed)

### Heat sources (5)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `reverberatory_furnace` | earth_brick + iron_cast | 280 | Side-fueled; less prone to FURNACE_COLLAPSE |
| `wind_furnace` | earth_brick | 200 | Open-mouth; vents heat, less heat-buildup |
| `descensory_furnace` | iron_wrought + clay | 240 | For downward distillation |
| `forge` | iron_wrought + earth_brick | 350 | Crossover with smith; supports knife/poker forging |
| `lamp_furnace` | glass_soda_lime + iron_wrought | 60 | Oil-fueled; vulnerable to OIL_FIRE |

### Distillation vessels (3 more)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `pelican` | glass_soda_lime | 4 | Sealed-vessel; prone to C-06 OVERPRESSURE |
| `aludel` | ceramic_slipware (stacked × 4) | 40 | Sublimation pots, 4-segment stack |
| `still_head` | copper_brass | 219 | Worm condenser; very durable |

### Fire-resistant containers (3)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `scorifier` | bone_horn | 9 | Small assay cup |
| `cupel` | bone_horn | 9 | Lead-absorbing — see chelation_cure linkage |
| `roasting_dish` | iron_wrought OR ceramic_slipware | 60 | For SULPHUR_FUMES C-14 |

### Mixing / measuring (3)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `balance` | iron_wrought + brass weights | 80 | Beam balance; pickup-able weights as projectiles |
| `funnel` | glass_soda_lime OR bone_horn | 4–9 | Variant on material |
| `apothecary_scales` | iron_wrought + brass | 80 | Smaller balance variant |

### Containment / preparation (3)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `water_bath` | copper_brass | 219 | Balneum mariae |
| `sand_bath` | iron_cast + sand | 80 | Iron pan + sand fill |
| `ash_bath` | iron_cast + ash | 60 | Cinerem; smaller |
| `dung_bed` | wood_oak + organic | 30 | Fimus equinus; flammable; site of C-17 HOMUNCULUS |

### Storage (4 more)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `jar_shelves` | ceramic_slipware (jars) + wood_oak (shelf) | 90 (shelf) + 9 per jar (8–12 jars) | Mass shatter potential |
| `mineral_cabinet` | wood_oak + glass | 120 | Glass-doored; mineral specimens |
| `parchment_scroll` | parchment_paper | 1 | Hanging scroll on wall |
| `ledger_book` | parchment_paper + leather | 6 | Single book on lectern |

### Workspaces (3 more)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `lectern` | wood_oak | 80 | With open book |
| `astrolabe_stand` | iron_wrought + brass | 100 | Astrolabe on stand |
| `forge_anvil` | iron_cast | 600 | Heavy; basically indestructible |

### Atmosphere / scenery (5)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `chimney_hood` | iron_wrought + earth_brick | 120 | Vent over athanor |
| `window_grate` | iron_wrought | 80 | Latticed window |
| `crucifix` | wood_oak + brass | 30 | Khunrath uses these heavily |
| `peacock_pelt` | cloth_linen + decoration | 1 | Hanging; flammable; aesthetic |
| `dragon_skin` | cloth_linen + decoration | 1 | Mounted hide |

### Tools (handheld — short list, see Asset 03 TOOL category for full)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `tongs` | iron_wrought | 110 | Pickup-able weapon |
| `poker` | iron_wrought | 110 | Pickup-able; can be heated for BURN bonus |
| `ladle` | copper_brass | 219 | Can SCOOP molten contents (player ability) |
| `hammer` | iron_wrought + wood_oak | 100 | Heavy melee weapon |
| `knife` | iron_wrought | 60 | Quick weapon; cuts cloth_linen, parchment |

### Animal/monster props (5 — also in Asset 09 bestiary)

| Slug | Materials | HP | Notes |
|---|---|---|---|
| `caged_bird` | wood_oak (cage) + bird | cage 30, bird 5 | Sensor for fume_threshold (Asset 08) |
| `lab_dog` | live | varies | Companion (Asset 08 animal class) |
| `serpent_jar` | glass_soda_lime + serpent | 4 | Jar of preserved serpent |
| `mounted_crow` | dried + cloth_linen | 4 | Decorative |
| `mounted_lion_head` | dried + decoration | 8 | Decorative; hint for green_lion encounter |

---

## Total: 50 furniture entries

Phase-1 ten = full specs above. Remaining 40 = stubs ready for fleshing out as game scope expands.

---

## Machine-extractable

```yaml
furniture:
  # PHASE-1 TEN
  - slug: crucible
    display: "Crucible"
    category: FIRE_CONTAINER
    period: "13th-18th c."
    materials:
      - { slug: ceramic_hessian, weight: 0.9, role: PRIMARY }
      - { slug: iron_wrought,    weight: 0.1, role: BANDING }
    typical_contents: [molten_lead, molten_antimony, molten_silver, ore_prill]
    hp: 30
    primary_failure: BOTTOM_BLOWOUT
    on_break:
      cascade: C-01-CRUCIBLE-MELT-BREAKTHROUGH
      spawns: [molten_lead_pool, ceramic_shard_burst, ash_cloud]
      ignites: [wood_oak, parchment_paper, cloth_linen, dung_bed]
    sprite: { size: [32, 48], frames_idle: 1, frames_destruction: 4 }
    image_refs: [splendor_solis_pl11, khunrath_amphitheatrum, libavius_pl5]
    cite: "Biringuccio Bk.7; Agricola Bk.9"
  - slug: athanor
    display: "Athanor"
    category: HEAT_SOURCE
    period: "13th c.+"
    materials:
      - { slug: earth_brick, weight: 0.7, role: PRIMARY }
      - { slug: iron_cast,   weight: 0.3, role: GRATE }
    typical_contents: [active_fire, hot_coal_bed]
    hp: 320
    primary_failure: GRATE_FRACTURE
    secondary_failure: STRUCTURAL_COLLAPSE
    on_break:
      cascade: C-05-FURNACE-COLLAPSE
      spawns: [coal_ember_burst, smoke_column, structural_debris]
    sprite: { size: [48, 64], frames_idle: 1, frames_active: 4, frames_destruction: 6 }
    image_refs: [khunrath_amphitheatrum, libavius_pl5_to_7, mutus_liber_pl4]
  - slug: alembic
    display: "Alembic"
    category: DISTILLATION_VESSEL
    period: ALL
    materials: [{ slug: glass_soda_lime, weight: 1.0, role: PRIMARY }]
    typical_contents: [hot_distillate_vapor, condensing_liquid]
    hp: 4
    primary_failure: THERMAL_SHATTER
    secondary_failure: IMPACT_SHATTER
    on_break:
      cascade: C-02-ALEMBIC-THERMAL-SHATTER
      spawns: [glass_shard_burst, hot_liquid_splash]
    sprite: { size: [32, 48], frames_idle: 1, frames_active: 3, frames_destruction: 4 }
    image_refs: [atalanta_fugiens, mutus_liber_pl6, libavius]
    cite: "Libavius 1606"
  - slug: cucurbit
    display: "Cucurbit"
    category: DISTILLATION_VESSEL
    period: ALL
    materials: [{ slug: glass_soda_lime, weight: 1.0, role: PRIMARY }]
    hp: 4
    primary_failure: THERMAL_SHATTER
    on_break: { cascade: C-03-RETORT-OVERFLOW, spawns: [glass_shard_burst, hot_liquid_pool] }
    sprite: { size: [32, 48], frames_idle: 1, frames_destruction: 4 }
    image_refs: [libavius_pl8, mutus_liber_pl11]
  - slug: retort
    display: "Retort"
    category: DISTILLATION_VESSEL
    period: ALL
    materials: [{ slug: glass_soda_lime, weight: 1.0, role: PRIMARY }]
    hp: 4
    primary_failure: OVERPRESSURE_BURST
    secondary_failure: NECK_SNAP
    on_break: { cascade_default: C-03-RETORT-OVERFLOW, cascade_if_vitriol: C-09-VITRIOL-SPLASH }
    sprite: { size: [32, 48], frames_idle: 1, frames_destruction: 4 }
    image_refs: [splendor_solis_pl6, libavius, geber_summa]
  - slug: mortar_pestle
    display: "Mortar and pestle"
    category: TOOL_INTERACTIVE
    period: ALL
    materials:
      - { slug: ceramic_slipware, weight: 0.7, role: PRIMARY }
      - { slug: bone_horn,        weight: 0.3, role: PESTLE }
    hp: 18
    primary_failure: IMPACT_SHATTER
    interactive: [WEAPON_PESTLE, GRIND]
    sprite: { size: [24, 32], frames_idle: 1, frames_grind: 4, frames_destruction: 3 }
    image_refs: [mutus_liber_pl3, libavius]
  - slug: bellows
    display: "Bellows"
    category: TOOL_INTERACTIVE
    period: ALL
    materials:
      - { slug: wood_oak,    weight: 0.5, role: HANDLE }
      - { slug: cloth_linen, weight: 0.3, role: BAG }
      - { slug: iron_wrought, weight: 0.2, role: NOZZLE }
    hp: 50
    primary_failure: IGNITION
    secondary_failure: IMPACT_BREAK
    interactive: [PUMP_HEAT_SURGE]
    sprite: { size: [32, 24], frames_idle: 1, frames_pump: 4, frames_destruction: 3 }
    image_refs: [mutus_liber_pl4, biringuccio, agricola]
  - slug: phial_rack
    display: "Phial rack (8 phials)"
    category: STORAGE
    period: ALL
    materials:
      - { slug: wood_oak,         weight: 0.4, role: RACK }
      - { slug: glass_soda_lime,  weight: 0.6, role: PHIALS_8 }
    rack_hp: 60
    per_phial_hp: 4
    interactive: [GRAB_PHIAL_AS_PROJECTILE, SHATTER_THROW]
    sprite: { size: [48, 48], per_phial: [8, 16], frames_destruction: 6 }
    image_refs: [khunrath_amphitheatrum, mutus_liber_pl11]
  - slug: book_pile
    display: "Book pile"
    category: SCENERY_FLAMMABLE
    period: ALL
    materials:
      - { slug: parchment_paper, weight: 0.9, role: PAGES }
      - { slug: cloth_linen,     weight: 0.1, role: BINDING }
    hp: 8
    primary_failure: IGNITION
    propagates: HIGH
    lore_hook: "burned books are removed from manuscript catalog for run"
    sprite: { size: [32, 24], frames_destruction: 6 }
    image_refs: [khunrath_amphitheatrum, atalanta_fugiens]
  - slug: workbench
    display: "Workbench"
    category: GROUND_SURFACE
    period: ALL
    materials: [{ slug: wood_oak, weight: 1.0, role: PRIMARY }]
    hp: 200
    primary_failure: IGNITION
    interactive: [SURFACE, INGREDIENT_SLOTS_6]
    sprite: { size: [96, 32], frames_destruction: 6 }
    image_refs: [khunrath_amphitheatrum, mutus_liber, libavius]
  # PHASE-2 STUBS — minimal entries
  - { slug: reverberatory_furnace, category: HEAT_SOURCE, hp: 280, materials: [earth_brick, iron_cast] }
  - { slug: wind_furnace,          category: HEAT_SOURCE, hp: 200, materials: [earth_brick] }
  - { slug: descensory_furnace,    category: HEAT_SOURCE, hp: 240, materials: [iron_wrought, clay] }
  - { slug: forge,                 category: HEAT_SOURCE, hp: 350, materials: [iron_wrought, earth_brick] }
  - { slug: lamp_furnace,          category: HEAT_SOURCE, hp: 60,  materials: [glass_soda_lime, iron_wrought] }
  - { slug: pelican,               category: DISTILLATION_VESSEL, hp: 4,  materials: [glass_soda_lime], cascade_risk: C-06 }
  - { slug: aludel,                category: DISTILLATION_VESSEL, hp: 40, materials: [ceramic_slipware], note: "stacked x4" }
  - { slug: still_head,            category: DISTILLATION_VESSEL, hp: 219, materials: [copper_brass] }
  - { slug: scorifier,             category: FIRE_CONTAINER, hp: 9,  materials: [bone_horn] }
  - { slug: cupel,                 category: FIRE_CONTAINER, hp: 9,  materials: [bone_horn], note: "absorbs lead" }
  - { slug: roasting_dish,         category: FIRE_CONTAINER, hp: 60, materials: [iron_wrought], cascade_risk: C-14 }
  - { slug: balance,               category: TOOL_INTERACTIVE, hp: 80, materials: [iron_wrought, brass] }
  - { slug: funnel,                category: TOOL_INTERACTIVE, hp: 4,  materials: [glass_soda_lime] }
  - { slug: apothecary_scales,     category: TOOL_INTERACTIVE, hp: 80, materials: [iron_wrought, brass] }
  - { slug: water_bath,            category: HEAT_SOURCE, hp: 219, materials: [copper_brass] }
  - { slug: sand_bath,             category: HEAT_SOURCE, hp: 80,  materials: [iron_cast, sand] }
  - { slug: ash_bath,              category: HEAT_SOURCE, hp: 60,  materials: [iron_cast, ash] }
  - { slug: dung_bed,              category: CONTAINMENT, hp: 30,  materials: [wood_oak, organic], cascade_risk: C-17 }
  - { slug: jar_shelves,           category: STORAGE, hp: 90, materials: [ceramic_slipware, wood_oak], note: "8-12 jars per shelf" }
  - { slug: mineral_cabinet,       category: STORAGE, hp: 120, materials: [wood_oak, glass_soda_lime] }
  - { slug: parchment_scroll,      category: SCENERY_FLAMMABLE, hp: 1, materials: [parchment_paper] }
  - { slug: ledger_book,           category: SCENERY_FLAMMABLE, hp: 6, materials: [parchment_paper, leather] }
  - { slug: lectern,               category: GROUND_SURFACE, hp: 80, materials: [wood_oak] }
  - { slug: astrolabe_stand,       category: TOOL_INTERACTIVE, hp: 100, materials: [iron_wrought, brass] }
  - { slug: forge_anvil,           category: GROUND_SURFACE, hp: 600, materials: [iron_cast] }
  - { slug: chimney_hood,          category: STRUCTURAL, hp: 120, materials: [iron_wrought, earth_brick] }
  - { slug: window_grate,          category: STRUCTURAL, hp: 80, materials: [iron_wrought] }
  - { slug: crucifix,              category: SCENERY_FLAMMABLE, hp: 30, materials: [wood_oak, brass] }
  - { slug: peacock_pelt,          category: SCENERY_FLAMMABLE, hp: 1, materials: [cloth_linen] }
  - { slug: dragon_skin,           category: SCENERY_FLAMMABLE, hp: 1, materials: [cloth_linen] }
  - { slug: tongs,                 category: TOOL_HANDHELD, hp: 110, materials: [iron_wrought], pickup: WEAPON }
  - { slug: poker,                 category: TOOL_HANDHELD, hp: 110, materials: [iron_wrought], pickup: WEAPON_HEATABLE }
  - { slug: ladle,                 category: TOOL_HANDHELD, hp: 219, materials: [copper_brass], pickup: SCOOP_MOLTEN }
  - { slug: hammer,                category: TOOL_HANDHELD, hp: 100, materials: [iron_wrought, wood_oak], pickup: WEAPON_HEAVY }
  - { slug: knife,                 category: TOOL_HANDHELD, hp: 60,  materials: [iron_wrought], pickup: WEAPON_QUICK }
  - { slug: caged_bird,            category: ANIMAL, cage_hp: 30, bird_hp: 5, note: "fume sensor" }
  - { slug: lab_dog,               category: ANIMAL, note: "Asset 08 bodies" }
  - { slug: serpent_jar,           category: STORAGE, hp: 4, materials: [glass_soda_lime] }
  - { slug: mounted_crow,          category: SCENERY_FLAMMABLE, hp: 4, materials: [cloth_linen] }
  - { slug: mounted_lion_head,     category: SCENERY_FLAMMABLE, hp: 8, materials: [cloth_linen, decoration] }
```
