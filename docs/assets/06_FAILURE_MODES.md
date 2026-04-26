# Asset 06 — Typed Failure Modes

**Purpose:** Atomic events that the cascade engine fires. Each `cascade_chain` step references one or more `failure_mode` rows. This is the typed event taxonomy.

**14 failure modes.** All Phase-1 ready.

---

## THERMAL_SHATTER — Thermal shatter

- **trigger_type:** THERMAL
- **trigger_threshold:** ΔT 80°C against material's `threshold_thermal`
- **applies_to_materials:** glass_soda_lime, glass_lead_crystal
- **spawns:** glass_shard_burst (16 particles), content_spill (volume from container)
- **duration_frames:** 12 (the shatter event itself)
- **damage_radius_px:** 64
- **damage_type:** IMPACT + BURN (if container was hot)
- **damage_amount:** 4
- **status_inflicted:** wounded (via shards)
- **visual:** Glass-pale (#98C5D6) shards exploding outward in 8 directions; brief glass_pale flash
- **audio_hint:** sharp shatter
- **cite:** Standard glass thermal-shock failure

## IMPACT_SHATTER — Impact shatter

- **trigger_type:** IMPACT
- **trigger_threshold:** material's `threshold_impact`
- **applies_to_materials:** glass_soda_lime, glass_lead_crystal, ceramic_slipware, ceramic_hessian (rare)
- **spawns:** glass_shard_burst (12 particles) OR ceramic_shard_burst (8 particles)
- **duration_frames:** 12
- **damage_radius_px:** 48
- **damage_type:** IMPACT
- **damage_amount:** 3
- **status_inflicted:** wounded
- **visual:** Material-color shards in radial pattern

## RADIAL_CRACK — Radial crack (slow precursor)

- **trigger_type:** THERMAL or IMPACT (cumulative)
- **trigger_threshold:** ceramic_hessian.threshold_thermal × 0.9 (sustained)
- **applies_to_materials:** ceramic_hessian, ceramic_slipware
- **spawns:** content_leak (slow drip)
- **duration_frames:** 30 (the crack appears; leak persists)
- **damage_radius_px:** 0 (crack itself doesn't damage; the leak does)
- **damage_type:** NONE
- **damage_amount:** 0
- **status_inflicted:** none
- **visual:** Animated crack lines spreading on surface; small drip below
- **note:** This is the *warning* event — the player has a few seconds to react before BOTTOM_BLOWOUT

## BOTTOM_BLOWOUT — Crucible bottom-blowout

- **trigger_type:** PRESSURE (after RADIAL_CRACK or sustained heat)
- **trigger_threshold:** ceramic_hessian.threshold_pressure
- **applies_to_materials:** ceramic_hessian
- **spawns:** molten_lead_pool (radius 96px), ceramic_shard_burst (24 particles), ash_cloud
- **duration_frames:** 24
- **damage_radius_px:** 96
- **damage_type:** BURN + IMPACT + TOXIC
- **damage_amount:** 12
- **status_inflicted:** lead_poisoned + burned (high probability)
- **visual:** Crucible bottom punches outward, molten contents fountain then pool
- **cite:** Biringuccio Bk. 7; Agricola Bk. 9

## OVERPRESSURE_BURST — Sealed-vessel overpressure burst

- **trigger_type:** PRESSURE
- **trigger_threshold:** material's `threshold_pressure`
- **applies_to_materials:** glass_soda_lime, glass_lead_crystal, copper_brass (rare), ceramic_slipware
- **spawns:** glass_shard_burst (24 particles), content_explosion (vapor + liquid)
- **duration_frames:** 18
- **damage_radius_px:** 80
- **damage_type:** IMPACT + (chemical, if vessel held vitriol/aqua_regia)
- **damage_amount:** 8
- **status_inflicted:** wounded; chemical_burned if applicable
- **visual:** Spherical burst; glass_pale rim; content-typed splash
- **cite:** Khunrath warning re. sealed pelican without vent

## IGNITION — Ignition

- **trigger_type:** THERMAL
- **trigger_threshold:** material's `threshold_thermal` (ignition value)
- **applies_to_materials:** wood_oak, parchment_paper, cloth_linen
- **spawns:** flame_growing (DOT), smoke_column (visual)
- **duration_frames:** 999 (until extinguished)
- **damage_radius_px:** 32 (grows over time)
- **damage_type:** BURN
- **damage_amount:** 2 (per tick @ 30fps; 60 dps)
- **status_inflicted:** burned
- **visual:** Fire ramp animation (fire_coal → fire_dark → fire_orange → fire_yellow); smoke_column rising
- **note:** PROPAGATES — checks adjacent burnable objects each second

## MERCURY_VAPOR_LEAK — Mercury vapor leak

- **trigger_type:** THERMAL
- **trigger_threshold:** 357°C (mercury boiling point)
- **applies_to_materials:** mercury_metal in containers heated past threshold
- **spawns:** mercury_vapor_cloud (radius 128px, lingering)
- **duration_frames:** 600 (10 seconds of active vapor)
- **damage_radius_px:** 128
- **damage_type:** TOXIC
- **damage_amount:** 1 (per tick @ 30fps; 30 dps)
- **status_inflicted:** mercury_mad (high probability with extended exposure)
- **visual:** Vitriol_pale (#7AC8C0) + glass_pale (#98C5D6) drifting cloud, semi-transparent
- **cite:** Almadén mine records; "mad as a hatter" precedent

## SULPHUR_FUMES — Sulphur dioxide cloud

- **trigger_type:** THERMAL
- **trigger_threshold:** 200°C on sulphur or sulphide ores
- **applies_to_materials:** sulphur in container during roasting
- **spawns:** sulphur_fume_cloud (radius 96px)
- **duration_frames:** 480
- **damage_radius_px:** 96
- **damage_type:** TOXIC + ASPHYXIANT
- **damage_amount:** 1 per tick
- **status_inflicted:** fume_sick
- **visual:** Sulphur ramp (sulphur_dark → sulphur_pale) cloud, dense
- **cite:** Agricola — sulfide ore roasting hazards

## VITRIOL_SPLASH — Vitriol (sulfuric acid) splash

- **trigger_type:** IMPACT (vessel knocked, struck) or PRESSURE (overflow)
- **trigger_threshold:** depends on container
- **applies_to_materials:** oil_of_vitriol in glass containers
- **spawns:** vitriol_pool (96px radius), caustic_droplets (12 particles)
- **duration_frames:** 480 (acid pool persists)
- **damage_radius_px:** 64
- **damage_type:** CHEMICAL_BURN
- **damage_amount:** 6
- **status_inflicted:** chemical_burned (high probability); corroded if armor/cloth
- **visual:** Vitriol ramp puddle, smoking edges; caustic droplets glow vitriol_pale
- **cite:** Khunrath's brother in vitriol trade; Glauber on aqua fortis

## AQUA_REGIA_DISSOLVE — Aqua regia contact

- **trigger_type:** IMPACT (contact)
- **trigger_threshold:** any
- **applies_to_materials:** aqua_regia in glass containers
- **spawns:** dissolution_smoke (radius 32px)
- **duration_frames:** 240
- **damage_radius_px:** 32
- **damage_type:** CHEMICAL_BURN + DISSOLVE_GOLD (special: dissolves gold-transmuted body parts!)
- **damage_amount:** 8
- **status_inflicted:** chemical_burned + reverses transmuted_gold to flesh
- **visual:** Smoking yellow-orange splash (sulphur_mid + fire_orange)
- **cite:** Geber → al-Razi → Western corpus

## ANTIMONY_VOMIT — Antimony emetic cascade

- **trigger_type:** CHEMICAL (ingestion or inhalation)
- **trigger_threshold:** any antimony exposure
- **applies_to_materials:** antimony in solution or vapor
- **spawns:** vomit_pool (small)
- **duration_frames:** 360
- **damage_radius_px:** 16 (the affected character)
- **damage_type:** TOXIC
- **damage_amount:** 4 over duration
- **status_inflicted:** weakened (custom — limit movement_modifier to 0.5)
- **visual:** Character-localized; sulphur_dark tint
- **cite:** Basil Valentine *Triumphal Chariot of Antimony* (1604)

## FURNACE_COLLAPSE — Furnace structural collapse

- **trigger_type:** IMPACT (cumulative damage to furnace structure)
- **trigger_threshold:** athanor or reverberatory_furnace HP < 0.2 × max
- **applies_to_materials:** earth_brick + iron_cast grate
- **spawns:** crush_zone (96px radius), ember_burst, smoke_column
- **duration_frames:** 60
- **damage_radius_px:** 96
- **damage_type:** CRUSH + BURN
- **damage_amount:** 20
- **status_inflicted:** wounded + burned (high)
- **visual:** Brick-by-brick fall animation; embers; large smoke
- **cite:** Agricola De Re Metallica accident records
- **note:** **Phase-2+** — too dramatic for early game; reserves for boss arenas.

## OIL_FIRE — Oil-bath ignition

- **trigger_type:** THERMAL (oil bath overheats)
- **trigger_threshold:** ~280°C (oil flash point)
- **applies_to_materials:** oil-bath contents in heated bath
- **spawns:** flame_growing (radius 64px), smoke_column
- **duration_frames:** 999 (until extinguished — water makes it WORSE; sand bath needed)
- **damage_radius_px:** 64
- **damage_type:** BURN
- **damage_amount:** 4 per tick
- **status_inflicted:** burned
- **visual:** Fire ramp animation, hotter than wood-fire (more orange-yellow)
- **cite:** Glauber treatises

## TRANSMUTATION_PARTIAL — Partial transmutation event

- **trigger_type:** CHEMICAL_REACTION (ritual, accident, boss attack)
- **trigger_threshold:** specific recipe outcomes; boss spell hits
- **applies_to_materials:** body parts (HUMAN/MONSTER)
- **spawns:** sparkle_burst (8 particles), aurora_glow (radius 32px)
- **duration_frames:** 120
- **damage_radius_px:** 24 (very localized)
- **damage_type:** TRANSMUTATION
- **damage_amount:** 0 (statuses, not HP)
- **status_inflicted:** transmuted_silver / transmuted_gold / transmuted_red (one of three based on input)
- **visual:** Pure_white (32) sparkle, fading to brass (15) or pure_white or fire_orange (19) on the affected region
- **note:** Phase-3 mechanic. Region selection: random body region from {HEAD, L_ARM, R_ARM, L_LEG, R_LEG, HAIR, EYES, TORSO}.

---

## Machine-extractable

```yaml
failure_modes:
  - slug: THERMAL_SHATTER
    trigger_type: THERMAL
    trigger_threshold: 80
    applies_to: [glass_soda_lime, glass_lead_crystal]
    spawns: [glass_shard_burst, content_spill]
    duration_frames: 12
    radius_px: 64
    damage_type: "IMPACT+BURN"
    damage: 4
    status_inflicted: wounded
  - slug: IMPACT_SHATTER
    trigger_type: IMPACT
    applies_to: [glass_soda_lime, glass_lead_crystal, ceramic_slipware, ceramic_hessian]
    spawns: [glass_shard_burst]
    duration_frames: 12
    radius_px: 48
    damage_type: IMPACT
    damage: 3
    status_inflicted: wounded
  - slug: RADIAL_CRACK
    trigger_type: THERMAL
    trigger_threshold: 0.9
    applies_to: [ceramic_hessian, ceramic_slipware]
    spawns: [content_leak]
    duration_frames: 30
    radius_px: 0
    damage_type: NONE
    damage: 0
  - slug: BOTTOM_BLOWOUT
    trigger_type: PRESSURE
    applies_to: [ceramic_hessian]
    spawns: [molten_lead_pool, ceramic_shard_burst, ash_cloud]
    duration_frames: 24
    radius_px: 96
    damage_type: "BURN+IMPACT+TOXIC"
    damage: 12
    status_inflicted: "lead_poisoned+burned"
    cite: "Biringuccio Bk.7; Agricola Bk.9"
  - slug: OVERPRESSURE_BURST
    trigger_type: PRESSURE
    applies_to: [glass_soda_lime, glass_lead_crystal, copper_brass, ceramic_slipware]
    spawns: [glass_shard_burst, content_explosion]
    duration_frames: 18
    radius_px: 80
    damage_type: IMPACT
    damage: 8
    status_inflicted: wounded
  - slug: IGNITION
    trigger_type: THERMAL
    applies_to: [wood_oak, parchment_paper, cloth_linen]
    spawns: [flame_growing, smoke_column]
    duration_frames: 999
    radius_px: 32
    damage_type: BURN
    damage: 2
    status_inflicted: burned
    propagates: true
  - slug: MERCURY_VAPOR_LEAK
    trigger_type: THERMAL
    trigger_threshold: 357
    applies_to: [mercury_metal]
    spawns: [mercury_vapor_cloud]
    duration_frames: 600
    radius_px: 128
    damage_type: TOXIC
    damage: 1
    status_inflicted: mercury_mad
  - slug: SULPHUR_FUMES
    trigger_type: THERMAL
    trigger_threshold: 200
    applies_to: [sulphur]
    spawns: [sulphur_fume_cloud]
    duration_frames: 480
    radius_px: 96
    damage_type: "TOXIC+ASPHYXIANT"
    damage: 1
    status_inflicted: fume_sick
  - slug: VITRIOL_SPLASH
    trigger_type: IMPACT
    applies_to: [oil_of_vitriol]
    spawns: [vitriol_pool, caustic_droplets]
    duration_frames: 480
    radius_px: 64
    damage_type: CHEMICAL_BURN
    damage: 6
    status_inflicted: chemical_burned
    cite: "Khunrath; vitriol trade"
  - slug: AQUA_REGIA_DISSOLVE
    trigger_type: IMPACT
    applies_to: [aqua_regia]
    spawns: [dissolution_smoke]
    duration_frames: 240
    radius_px: 32
    damage_type: "CHEMICAL_BURN+DISSOLVE_GOLD"
    damage: 8
    status_inflicted: chemical_burned
  - slug: ANTIMONY_VOMIT
    trigger_type: CHEMICAL
    applies_to: [antimony]
    spawns: [vomit_pool]
    duration_frames: 360
    radius_px: 16
    damage_type: TOXIC
    damage: 4
    status_inflicted: weakened
    cite: "Basil Valentine 1604"
  - slug: FURNACE_COLLAPSE
    trigger_type: IMPACT
    applies_to: [athanor, reverberatory_furnace]
    spawns: [crush_zone, ember_burst, smoke_column]
    duration_frames: 60
    radius_px: 96
    damage_type: "CRUSH+BURN"
    damage: 20
    status_inflicted: "wounded+burned"
    cite: "Agricola"
    phase: 2
  - slug: OIL_FIRE
    trigger_type: THERMAL
    trigger_threshold: 280
    applies_to: [oil_bath_content]
    spawns: [flame_growing, smoke_column]
    duration_frames: 999
    radius_px: 64
    damage_type: BURN
    damage: 4
    status_inflicted: burned
    note: "Water extinguish FAILS — needs sand bath"
  - slug: TRANSMUTATION_PARTIAL
    trigger_type: CHEMICAL_REACTION
    applies_to: [body_part]
    spawns: [sparkle_burst, aurora_glow]
    duration_frames: 120
    radius_px: 24
    damage_type: TRANSMUTATION
    damage: 0
    status_inflicted: "transmuted_silver|transmuted_gold|transmuted_red"
    phase: 3
```
