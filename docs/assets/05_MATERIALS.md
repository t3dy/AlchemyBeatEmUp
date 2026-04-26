# Asset 05 — Structural Materials

**Purpose:** Physics layer. Each material has thresholds (thermal, impact, pressure) and characteristic failure modes that drive the cascade engine. Numbers are real-world physics scaled to game ranges (Report 04 §3).

**12 materials. All Phase-1 ready.**

---

## glass_soda_lime

- **display:** Soda-lime / forest glass
- **periods:** All
- **found_in:** alembic, cucurbit, retort, phial_rack, funnel, jar_shelves
- **thermal_limit:** 700°C softens; thermal-shock fails at ΔT 80°C
- **compressive_strength:** 9 MPa (low — glass is brittle in tension)
- **impact_toughness:** 0.5 J/cm²
- **density:** 2.5 g/cm³
- **color_hint:** glass_deep / glass_mid / glass_pale
- **failure_modes:** THERMAL_SHATTER, IMPACT_SHATTER, OVERPRESSURE_BURST
- **game_stats:** { hp: 4, threshold_thermal: 80, threshold_impact: 5, threshold_pressure: 5 }
- **cite:** M.K. Choudhary, *Mathematical Modeling in the Glass Industry* (2002)

## glass_lead_crystal

- **display:** Lead crystal glass
- **periods:** post-1674 (George Ravenscroft's invention)
- **found_in:** high-status alchemical glassware, special-purpose retorts
- **thermal_limit:** 600°C softens; thermal-shock fails at ΔT 60°C
- **compressive_strength:** 8 MPa
- **impact_toughness:** 0.4 J/cm² (more brittle than soda-lime!)
- **density:** 4.0 g/cm³ (lead content)
- **color_hint:** glass_deep / glass_mid / glass_pale
- **failure_modes:** THERMAL_SHATTER, IMPACT_SHATTER
- **game_stats:** { hp: 4, threshold_thermal: 60, threshold_impact: 4, threshold_pressure: 4 }
- **note:** Used for late-game / boss-tier glassware. Pre-1674 levels should not feature it.

## ceramic_hessian

- **display:** Hessian crucible clay (refractory)
- **periods:** 14th c.+
- **found_in:** crucible, scorifier, cupel
- **thermal_limit:** ~1700°C (designed for it; this is what makes hessian crucibles canonical)
- **compressive_strength:** 80 MPa
- **impact_toughness:** 1 J/cm² (brittle but tough vs. heat)
- **density:** 2.4 g/cm³
- **color_hint:** earth_dark / earth_mid / earth_pale
- **failure_modes:** RADIAL_CRACK, BOTTOM_BLOWOUT, THERMAL_FATIGUE
- **game_stats:** { hp: 21, threshold_thermal: 1700, threshold_impact: 10, threshold_pressure: 40 }
- **cite:** Martinón-Torres & Rehren, *Archaeometallurgy in Global Perspective* (2014)
- **note:** Cracks from REPEATED thermal cycles, not single events. Track `thermal_fatigue_counter` per crucible instance.

## ceramic_slipware

- **display:** Lead-glazed earthenware
- **periods:** All
- **found_in:** jar_shelves, apothecary jars, pots, roasting_dish
- **thermal_limit:** 1200°C softens
- **compressive_strength:** 25 MPa
- **impact_toughness:** 0.8 J/cm²
- **density:** 2.0 g/cm³
- **color_hint:** earth_mid / earth_pale; glaze adds verdigris (16) or fire_dark (18)
- **failure_modes:** IMPACT_SHATTER, THERMAL_CRACK, GLAZE_FLAKE
- **game_stats:** { hp: 9, threshold_thermal: 1200, threshold_impact: 8, threshold_pressure: 13 }
- **note:** Lead glaze is itself toxic when ground/abraded — counts as `lead_metal` exposure on shatter.

## iron_cast

- **display:** Cast iron
- **periods:** 15th c.+ (mass adoption)
- **found_in:** furnace grates, mortar_pestle (mortar variant), brackets, anvils
- **thermal_limit:** 1538°C (melts)
- **compressive_strength:** 200 MPa (strong in compression)
- **impact_toughness:** 1 J/cm² (LOW — cast iron is brittle in tension!)
- **density:** 7.2 g/cm³
- **color_hint:** iron_blackest / iron_dark / iron_mid
- **failure_modes:** IMPACT_FRACTURE, THERMAL_WARP
- **game_stats:** { hp: 45, threshold_thermal: 1538, threshold_impact: 10, threshold_pressure: 100 }
- **note:** A heavy strike CAN fracture cast iron, breaking grates → furnace contents fall through.

## iron_wrought

- **display:** Wrought iron
- **periods:** All (the dominant pre-modern iron)
- **found_in:** tongs, poker, hammer, knife, banding, hinges, bellows-arm
- **thermal_limit:** 1538°C (melts)
- **compressive_strength:** 350 MPa
- **impact_toughness:** 8 J/cm² (very tough — it BENDS rather than breaks)
- **density:** 7.7 g/cm³
- **color_hint:** iron_dark / iron_mid / iron_warm
- **failure_modes:** THERMAL_WARP, BEND, RARELY_BREAKS
- **game_stats:** { hp: 110, threshold_thermal: 1538, threshold_impact: 80, threshold_pressure: 175 }
- **note:** Wrought iron items are great as **player weapons** — they don't break from use. They might bend.

## copper_brass

- **display:** Copper / brass
- **periods:** All (one of the oldest metallurgies)
- **found_in:** still_head, water_bath, ladle, basin, bellows fittings
- **thermal_limit:** 1085°C copper / 900°C brass softening
- **compressive_strength:** 220 MPa
- **impact_toughness:** 35 J/cm² (very tough, ductile)
- **density:** 8.9 g/cm³
- **color_hint:** copper_dark / copper_mid / copper_polished / brass; verdigris (16) on aged surfaces
- **failure_modes:** THERMAL_WARP, DENT, MELT_THROUGH
- **game_stats:** { hp: 219, threshold_thermal: 1085, threshold_impact: 350, threshold_pressure: 110 }
- **note:** Copper basins essentially never break from impact. They DENT and DEFORM. Visual: dent overlay rather than shatter.

## lead

- **display:** Lead (metal)
- **periods:** All
- **found_in:** pipes, weights (balance), seals, glass-content, pewter alloys; **also frequent crucible content (molten lead)**
- **thermal_limit:** 327°C (MELTS — below athanor temp)
- **compressive_strength:** 17 MPa
- **impact_toughness:** varies (very deformable)
- **density:** 11.3 g/cm³ (very heavy)
- **color_hint:** iron_blackest / iron_dark / iron_mid (cool); fire_orange / fire_yellow (hot/molten)
- **failure_modes:** MELT, DEFORM, SOFTEN_AT_LOW_TEMP
- **game_stats:** { hp: 12 (cold), threshold_thermal: 327, threshold_impact: 50, threshold_pressure: 9 }
- **note:** **THE** core dramatic material. Lead's melting point is below athanor temperature, which is why "molten lead spray" is real physics. Lead poisoning (`lead_poisoned` status) accumulates from any contact, not just impact.

## wood_oak

- **display:** Oak / pine wood
- **periods:** All
- **found_in:** workbench, stool, scaffolding, bellows-body, dung_bed crate, lectern
- **thermal_limit:** ~300°C (autoignition); 233°C for paper-thin
- **compressive_strength:** 50 MPa (with grain)
- **impact_toughness:** 25 J/cm² (tough)
- **density:** 0.7 g/cm³
- **color_hint:** earth_dark / earth_mid; charred → fire_coal (17)
- **failure_modes:** IGNITION, CHAR, COLLAPSE_WHEN_BURNED
- **game_stats:** { hp: 135, threshold_thermal: 300, threshold_impact: 250, threshold_pressure: 25 }
- **note:** Wood is the **fuel of the cascade**. A workbench burns slowly (DOT), spreads fire to adjacent items, and collapses if 50% burned, dropping its contents.

## parchment_paper

- **display:** Parchment, paper, papyrus
- **periods:** All
- **found_in:** book_pile, parchment_scroll, charts on lectern
- **thermal_limit:** 233°C (autoignition — Bradbury's number is approximately right)
- **compressive_strength:** n/a
- **impact_toughness:** ~0 (tears trivially)
- **density:** 0.5 g/cm³
- **color_hint:** parchment_mid / parchment_pale
- **failure_modes:** IGNITION, ASH, TEAR
- **game_stats:** { hp: 1, threshold_thermal: 233, threshold_impact: 1, threshold_pressure: 0 }
- **note:** Books burn instantly when ignited. ALSO — burning books is **lore-rich**. Track which books burned (random selection from manuscript catalog) for codex-loss mechanic.

## cloth_linen

- **display:** Linen / wool / cloth
- **periods:** All
- **found_in:** alchemist's robe, filter cloths, banner, hangings, peacock_pelt mounting
- **thermal_limit:** 210°C (autoignition); ~120°C for fast smolder
- **compressive_strength:** n/a
- **impact_toughness:** n/a
- **density:** 0.3 g/cm³
- **color_hint:** parchment_mid / parchment_pale (linen); blood_dried / blood_fresh (wool/dyed)
- **failure_modes:** IGNITION, SMOLDER, FAST_FLAME_SPREAD
- **game_stats:** { hp: 1, threshold_thermal: 210, threshold_impact: 1, threshold_pressure: 0 }
- **note:** Cloth is the **propagator** — flame spreads via robes/banners faster than it does via wood. The burning alchemist trope (player's robe igniting) lives here.

## bone_horn

- **display:** Bone ash, horn (dried)
- **periods:** All
- **found_in:** scorifier, cupel, funnel (horn), small fittings
- **thermal_limit:** 600°C (calcines)
- **compressive_strength:** 30 MPa
- **impact_toughness:** 1 J/cm² (brittle)
- **density:** 1.5 g/cm³
- **color_hint:** parchment_pale / pure_white
- **failure_modes:** CRACK, CALCINE, ABSORB_LEAD
- **game_stats:** { hp: 9, threshold_thermal: 600, threshold_impact: 8, threshold_pressure: 15 }
- **note:** Cupels ABSORB lead — that's how cupellation works historically (lead oxide soaked into the porous bone, leaving silver/gold behind). Game-mechanic: cupels turn `lead_poisoned` content into `silver` after enough cycles. Slow process; high-tier player ability.

---

## Machine-extractable

```yaml
materials:
  - slug: glass_soda_lime
    display: "Soda-lime / forest glass"
    periods: ALL
    found_in: [alembic, cucurbit, retort, phial_rack, funnel, jar_shelves]
    physics:
      thermal_limit_c: 700
      thermal_shock_delta_c: 80
      compressive_mpa: 9
      impact_toughness_jcm2: 0.5
      density_gcc: 2.5
    failure_modes: [THERMAL_SHATTER, IMPACT_SHATTER, OVERPRESSURE_BURST]
    game_stats: { hp: 4, threshold_thermal: 80, threshold_impact: 5, threshold_pressure: 5 }
    color_hint: [glass_deep, glass_mid, glass_pale]
    cite: "Choudhary 2002"
  - slug: glass_lead_crystal
    display: "Lead crystal glass"
    periods: "post-1674"
    found_in: [retort_premium, phial_rack_premium]
    physics:
      thermal_limit_c: 600
      thermal_shock_delta_c: 60
      compressive_mpa: 8
      impact_toughness_jcm2: 0.4
      density_gcc: 4.0
    failure_modes: [THERMAL_SHATTER, IMPACT_SHATTER]
    game_stats: { hp: 4, threshold_thermal: 60, threshold_impact: 4, threshold_pressure: 4 }
    color_hint: [glass_deep, glass_mid, glass_pale]
  - slug: ceramic_hessian
    display: "Hessian crucible clay (refractory)"
    periods: "14th c.+"
    found_in: [crucible, scorifier, cupel]
    physics:
      thermal_limit_c: 1700
      compressive_mpa: 80
      impact_toughness_jcm2: 1
      density_gcc: 2.4
    failure_modes: [RADIAL_CRACK, BOTTOM_BLOWOUT, THERMAL_FATIGUE]
    game_stats: { hp: 21, threshold_thermal: 1700, threshold_impact: 10, threshold_pressure: 40 }
    color_hint: [earth_dark, earth_mid, earth_pale]
    cite: "Martinón-Torres & Rehren 2014"
  - slug: ceramic_slipware
    display: "Lead-glazed earthenware"
    periods: ALL
    found_in: [jar_shelves, roasting_dish]
    physics:
      thermal_limit_c: 1200
      compressive_mpa: 25
      impact_toughness_jcm2: 0.8
      density_gcc: 2.0
    failure_modes: [IMPACT_SHATTER, THERMAL_CRACK, GLAZE_FLAKE]
    game_stats: { hp: 9, threshold_thermal: 1200, threshold_impact: 8, threshold_pressure: 13 }
    note: "Lead glaze releases lead_metal on shatter."
  - slug: iron_cast
    display: "Cast iron"
    periods: "15th c.+"
    found_in: [furnace_grate, mortar_iron, anvil, bracket]
    physics:
      thermal_limit_c: 1538
      compressive_mpa: 200
      impact_toughness_jcm2: 1
      density_gcc: 7.2
    failure_modes: [IMPACT_FRACTURE, THERMAL_WARP]
    game_stats: { hp: 45, threshold_thermal: 1538, threshold_impact: 10, threshold_pressure: 100 }
  - slug: iron_wrought
    display: "Wrought iron"
    periods: ALL
    found_in: [tongs, poker, hammer, knife, banding]
    physics:
      thermal_limit_c: 1538
      compressive_mpa: 350
      impact_toughness_jcm2: 8
      density_gcc: 7.7
    failure_modes: [THERMAL_WARP, BEND, RARELY_BREAKS]
    game_stats: { hp: 110, threshold_thermal: 1538, threshold_impact: 80, threshold_pressure: 175 }
  - slug: copper_brass
    display: "Copper / brass"
    periods: ALL
    found_in: [still_head, water_bath, ladle, basin]
    physics:
      thermal_limit_c: 1085
      compressive_mpa: 220
      impact_toughness_jcm2: 35
      density_gcc: 8.9
    failure_modes: [THERMAL_WARP, DENT, MELT_THROUGH]
    game_stats: { hp: 219, threshold_thermal: 1085, threshold_impact: 350, threshold_pressure: 110 }
  - slug: lead
    display: "Lead"
    periods: ALL
    found_in: [pipes, weights, seals, glass_content, molten_content]
    physics:
      thermal_limit_c: 327
      compressive_mpa: 17
      density_gcc: 11.3
    failure_modes: [MELT, DEFORM, SOFTEN_AT_LOW_TEMP]
    game_stats: { hp: 12, threshold_thermal: 327, threshold_impact: 50, threshold_pressure: 9 }
    note: "Below athanor temperature. Source of molten_lead_pool effect."
  - slug: wood_oak
    display: "Oak / pine wood"
    periods: ALL
    found_in: [workbench, stool, scaffolding, bellows_body, dung_bed_crate]
    physics:
      thermal_limit_c: 300
      compressive_mpa: 50
      impact_toughness_jcm2: 25
      density_gcc: 0.7
    failure_modes: [IGNITION, CHAR, COLLAPSE_WHEN_BURNED]
    game_stats: { hp: 135, threshold_thermal: 300, threshold_impact: 250, threshold_pressure: 25 }
  - slug: parchment_paper
    display: "Parchment / paper / papyrus"
    periods: ALL
    found_in: [book_pile, parchment_scroll, chart]
    physics:
      thermal_limit_c: 233
      density_gcc: 0.5
    failure_modes: [IGNITION, ASH, TEAR]
    game_stats: { hp: 1, threshold_thermal: 233, threshold_impact: 1, threshold_pressure: 0 }
  - slug: cloth_linen
    display: "Linen / wool / cloth"
    periods: ALL
    found_in: [alchemist_robe, filter_cloth, banner, hanging]
    physics:
      thermal_limit_c: 210
      density_gcc: 0.3
    failure_modes: [IGNITION, SMOLDER, FAST_FLAME_SPREAD]
    game_stats: { hp: 1, threshold_thermal: 210, threshold_impact: 1, threshold_pressure: 0 }
  - slug: bone_horn
    display: "Bone ash / horn"
    periods: ALL
    found_in: [scorifier, cupel, funnel_horn]
    physics:
      thermal_limit_c: 600
      compressive_mpa: 30
      impact_toughness_jcm2: 1
      density_gcc: 1.5
    failure_modes: [CRACK, CALCINE, ABSORB_LEAD]
    game_stats: { hp: 9, threshold_thermal: 600, threshold_impact: 8, threshold_pressure: 15 }
    note: "Cupels absorb lead during cupellation — slow conversion of lead_poisoned content to silver."
```
