# Asset 07 — Cascade Chains (Lab Accidents)

**Purpose:** The full set of 18 cascade chains. Each is a multi-step recipe of failure events that the cascade engine walks. Steps can ignite further chains.

---

## C-01 — Crucible Bottom-Blowout

- **historical_basis:** Biringuccio *De la Pirotechnia* (1540) Bk. 7; Agricola *De Re Metallica* Bk. 9
- **trigger:** Crucible heated past thermal_fatigue threshold OR struck while hot
- **rarity:** common (Phase-1)
- **steps:**
  - Step 0 (delay 0f): `crucible : RADIAL_CRACK` — visual warning
  - Step 1 (delay 30f): `crucible : BOTTOM_BLOWOUT` — radius 96px, may ignite [wood_oak, parchment_paper, cloth_linen, alembic:THERMAL_SHATTER, ceramic_slipware:THERMAL_CRACK]
  - Step 2 (delay 60f): `molten_lead_pool : ONGOING_BURN_TOXIC` — duration 600f, persists, may ignite adjacent

## C-02 — Alembic Thermal Shatter

- **historical_basis:** Libavius *Alchymia* (1606) — explicit warning re. cold drafts on hot stills
- **trigger:** Hot alembic struck by cold draft / cold liquid / sudden cooling
- **rarity:** common
- **steps:**
  - Step 0 (delay 0f): `alembic : THERMAL_SHATTER` — radius 64, may ignite [cloth_linen, parchment_paper]
  - Step 1 (delay 0f): `vessel_contents_release` — splash hot liquid in radius 48
  - Step 2 (delay 15f): `floor : OIL_FIRE` (only if alembic contained oil)

## C-03 — Retort Overflow

- **historical_basis:** Pseudo-Geber on distillation; Khunrath
- **trigger:** Retort heated too rapidly / over-filled
- **rarity:** common
- **steps:**
  - Step 0 (delay 0f): `retort : OVERPRESSURE_BURST` — radius 80
  - Step 1 (delay 6f): `still_head : OVERFLOW` — copper bath leaks distillate
  - Step 2 (delay 12f): adjacent `wood_oak : IGNITION` (if floor wood)

## C-04 — Oil-Bath Ignition

- **historical_basis:** Glauber treatises on oil baths
- **trigger:** Oil bath temperature passes flash point (280°C)
- **rarity:** common
- **steps:**
  - Step 0 (delay 0f): `water_bath : OIL_FIRE` — radius 64, persistent
  - Step 1 (delay 30f): adjacent `cloth_linen : IGNITION` (high probability)
  - Step 2 (delay 60f): adjacent `wood_oak : IGNITION`
  - Step 3 (delay 120f): if untreated — chains to room-fire

## C-05 — Furnace Collapse

- **historical_basis:** Agricola accident records
- **trigger:** Athanor structural HP < 20%
- **rarity:** rare (Phase-2)
- **steps:**
  - Step 0 (delay 0f): `athanor : FURNACE_COLLAPSE` — radius 96, CRUSH+BURN
  - Step 1 (delay 0f): contents fall into adjacent — `crucible : RADIAL_CRACK` if present
  - Step 2 (delay 12f): `coal_ember_scatter` ignites within radius

## C-06 — Pelican Overpressure

- **historical_basis:** Khunrath warning re. sealed cohobation
- **trigger:** Pelican left heating unattended without vent for 60s+
- **rarity:** uncommon
- **steps:**
  - Step 0 (delay 0f): `pelican : THERMAL_SHATTER` — radius 80
  - Step 1 (delay 6f): contents (hot liquid) splash 48px
  - Step 2 (delay 12f): may ignite adjacent if contents oily

## C-07 — Aqua Fortis Runaway

- **historical_basis:** Glauber *De Salis Origine* — nitre + vitriol exotherms
- **trigger:** Aqua fortis (nitric) preparation overheats
- **rarity:** uncommon
- **steps:**
  - Step 0 (delay 0f): `nitre_vitriol_mix : RUNAWAY` (custom event — generates rapid heat)
  - Step 1 (delay 18f): `containing_glass : OVERPRESSURE_BURST`
  - Step 2 (delay 24f): `aqua_fortis_splash` — radius 64, CHEMICAL_BURN
  - Step 3 (delay 30f): yellow vapor cloud (NOx) — radius 96, TOXIC

## C-08 — Fermentation Vessel Burst

- **historical_basis:** Cellar accidents in Paracelsus / period brewing
- **trigger:** Sealed fermentation jar pressure builds over time
- **rarity:** uncommon
- **steps:**
  - Step 0 (delay 0f): `jar : OVERPRESSURE_BURST` — radius 64
  - Step 1 (delay 0f): yeast + alcohol splash (mild burn if hot, slip hazard if cold)
  - Step 2 (delay 30f): CO2 ASPHYXIANT cloud in low ground — radius 96

## C-09 — Vitriol Splash

- **historical_basis:** Khunrath's brother in vitriol trade; period accident records (the user's own megabase 2026-02-19 prompt)
- **trigger:** Vitriol jar struck OR knocked off shelf
- **rarity:** common (signature accident for the genre)
- **steps:**
  - Step 0 (delay 0f): `vitriol_jar : VITRIOL_SPLASH` — radius 64, CHEMICAL_BURN
  - Step 1 (delay 0f): `vitriol_pool` persists 480f, ongoing damage to anything entering radius
  - Step 2 (delay 60f): if pool touches metal — `metal_corrode` (slow dissolution)
  - Step 3 (delay 0f): caustic_droplets fly 24px, hit anything in arc, status `chemical_burned`

## C-10 — Aqua Regia Accident

- **historical_basis:** Geber → al-Razi → Western corpus
- **trigger:** Aqua regia container struck or transported carelessly
- **rarity:** uncommon
- **steps:**
  - Step 0 (delay 0f): `aqua_regia_jar : AQUA_REGIA_DISSOLVE` — radius 32
  - Step 1 (delay 0f): yellow-orange vapor — TOXIC small cloud
  - Step 2 (delay 30f): if pool touches gold-transmuted body — DISSOLVE_GOLD reverses transmutation (lore-significant! gold lost to liquid)

## C-11 — Antimony Vomit Cascade

- **historical_basis:** Basil Valentine *Triumphal Chariot of Antimony* (1604)
- **trigger:** Antimony preparation accident OR ingestion (player drinks unidentified flask)
- **rarity:** uncommon
- **steps:**
  - Step 0 (delay 0f): affected character `ANTIMONY_VOMIT`
  - Step 1 (delay 30f): vomit_pool persists 240f
  - Step 2 (delay 0f): character status `weakened` for 360f
  - Step 3 (delay 0f): movement_modifier = 0.5 during weakened

## C-12 — Lead Poisoning Cumulative

- **historical_basis:** Renaissance painter/alchemist mortality records
- **trigger:** Cumulative lead exposure across multiple game sessions
- **rarity:** ambient (background mechanic)
- **steps:**
  - Step 0 (per exposure): increment `lead_load` counter on character
  - Step 1 (when lead_load > threshold): status `lead_poisoned` applies
  - Step 2 (untreated): movement_modifier = 0.7, attack_modifier = 0.85
  - Step 3 (extreme load): permanent stat penalty unless cured by full panacea cycle
- **note:** Not visually dramatic — long-game survival tax. Encourages cure crafting.

## C-13 — Mercury Vapor Leak

- **historical_basis:** Almadén mine records; standard pre-modern hazard
- **trigger:** Mercury container heated past 357°C
- **rarity:** common in mercury-heavy levels
- **steps:**
  - Step 0 (delay 0f): `mercury_container : MERCURY_VAPOR_LEAK` — radius 128
  - Step 1 (delay 60f): vapor_cloud persists 600f
  - Step 2 (each tick character in cloud): chance of `mercury_mad` accumulation
  - Step 3 (mercury_mad applies): tremor animation, scrambled palette, attack_modifier randomized 0.5–1.5 each frame

## C-14 — Sulphur Fume Cloud

- **historical_basis:** Agricola — sulfide ore roasting
- **trigger:** Sulphur or sulphide ore on roasting_dish past 200°C
- **rarity:** common in metallurgy levels
- **steps:**
  - Step 0 (delay 0f): `roasting_dish : SULPHUR_FUMES` — radius 96
  - Step 1 (delay 0f): cloud persists 480f
  - Step 2 (each tick in cloud): status `fume_sick` applies

## C-15 — Arsenic / Orpiment Fumes

- **historical_basis:** Standard pre-modern chemistry hazard
- **trigger:** Orpiment (yellow arsenic sulfide) heated
- **rarity:** uncommon (specific levels)
- **steps:**
  - Step 0 (delay 0f): `arsenic_fume_cloud` — radius 64, dense
  - Step 1 (delay 0f): cloud persists 600f, settles low (asphyxiation hazard)
  - Step 2 (each tick): status `fume_sick`, with chance of `lead_poisoned` analog `arsenic_poisoned`

## C-16 — Partial Transmutation

- **historical_basis:** Splendor Solis pl. 11 (dismembered king); Mutus Liber; Atalanta plates 33–43
- **trigger:** Boss spell hits OR player completes ritual successfully OR critical-failure chance during cure crafting
- **rarity:** rare (Phase-3+)
- **steps:**
  - Step 0 (delay 0f): random body region selected from {HEAD, L_ARM, R_ARM, L_LEG, R_LEG, HAIR, EYES, TORSO}
  - Step 1 (delay 0f): material selected based on trigger context (silver=albedo, gold=rubedo, etc.)
  - Step 2 (delay 0f): `body_region : TRANSMUTATION_PARTIAL` — visual sparkle + palette swap on region
  - Step 3 (persistent): stat changes apply (gold arm = +30% attack, -15% movement; mercury hair = +15% movement, +50% mercury_mad susceptibility)
  - Step 4 (cure path): `aqua_regia` reverses gold; `nigredo_bath` reverses silver; etc.

## C-17 — Homunculus Escape

- **historical_basis:** Paracelsus *De Natura Rerum* on homunculus generation
- **trigger:** Pelican-sealed dung_bed cycle completes successfully (or partial-failure)
- **rarity:** rare (Phase-3+, signature setpiece)
- **steps:**
  - Step 0 (delay 0f): `dung_bed : VESSEL_BURST` — minor
  - Step 1 (delay 0f): `homunculus` actor spawns in radius 32
  - Step 2 (combat): homunculus is independent NPC, hostile to all
  - Step 3 (homunculus killed): drops `panacea_residue` (rare ingredient)
- **note:** Setpiece event. Memorable. Not a common cascade.

## C-18 — Demonic Manifestation

- **historical_basis:** Khunrath; Della Porta; Faust legend
- **trigger:** Goetic ritual accidents OR specific level boss
- **rarity:** rare (boss tier)
- **steps:**
  - Step 0 (delay 0f): `salt_circle : BREACH` (visual)
  - Step 1 (delay 30f): `demon` actor spawns
  - Step 2 (combat): demon resistant to BURN, IMPACT; weak to specific cures (theriac, panacea)
- **note:** Genre-edge. Optional. Some users will love this; others will want it gated behind explicit difficulty setting.

---

## Phase rollout

- **Phase 1 (MVP):** C-01, C-02, C-03, C-09, C-13, C-14 (six chains)
- **Phase 2:** Add C-04, C-05, C-06, C-07, C-08, C-10, C-11, C-15
- **Phase 3:** Add C-12, C-16, C-17
- **Phase 4 (boss content):** Add C-18

---

## Machine-extractable

```yaml
cascade_chains:
  - id: C-01-CRUCIBLE-MELT-BREAKTHROUGH
    name: "Crucible Bottom-Blowout"
    cite: "Biringuccio Bk.7; Agricola Bk.9"
    rarity: common
    phase: 1
    trigger: "crucible thermal_fatigue OR impact while hot"
    steps:
      - { step: 0, delay: 0,  subject: crucible, mode: RADIAL_CRACK,    radius: 0 }
      - { step: 1, delay: 30, subject: crucible, mode: BOTTOM_BLOWOUT,  radius: 96, may_trigger: ["wood_oak:IGNITION","parchment_paper:IGNITION","cloth_linen:IGNITION","alembic:THERMAL_SHATTER","ceramic_slipware:THERMAL_CRACK"] }
      - { step: 2, delay: 60, subject: molten_lead_pool, mode: ONGOING_BURN_TOXIC, radius: 96, duration: 600 }
  - id: C-02-ALEMBIC-THERMAL-SHATTER
    name: "Alembic Thermal Shatter"
    cite: "Libavius 1606"
    rarity: common
    phase: 1
    trigger: "hot alembic + cold draft"
    steps:
      - { step: 0, delay: 0, subject: alembic, mode: THERMAL_SHATTER, radius: 64, may_trigger: ["cloth_linen:IGNITION","parchment_paper:IGNITION"] }
      - { step: 1, delay: 0, subject: alembic, effect: vessel_contents_release, radius: 48 }
      - { step: 2, delay: 15, subject: floor, mode: OIL_FIRE, condition: "alembic contained oil" }
  - id: C-03-RETORT-OVERFLOW
    name: "Retort Overflow"
    cite: "Pseudo-Geber; Khunrath"
    rarity: common
    phase: 1
    trigger: "retort heated rapidly OR overfilled"
    steps:
      - { step: 0, delay: 0,  subject: retort,    mode: OVERPRESSURE_BURST, radius: 80 }
      - { step: 1, delay: 6,  subject: still_head, effect: OVERFLOW }
      - { step: 2, delay: 12, subject: floor_wood, mode: IGNITION, condition: "wood floor" }
  - id: C-04-OIL-BATH-IGNITION
    name: "Oil-Bath Ignition"
    cite: "Glauber"
    rarity: common
    phase: 2
    trigger: "oil bath > 280C"
    steps:
      - { step: 0, delay: 0,  subject: water_bath, mode: OIL_FIRE, radius: 64 }
      - { step: 1, delay: 30, subject: cloth,      mode: IGNITION }
      - { step: 2, delay: 60, subject: wood,       mode: IGNITION }
      - { step: 3, delay: 120, effect: room_fire }
  - id: C-05-FURNACE-COLLAPSE
    name: "Furnace Collapse"
    cite: "Agricola"
    rarity: rare
    phase: 2
    trigger: "athanor HP < 20%"
    steps:
      - { step: 0, delay: 0, subject: athanor, mode: FURNACE_COLLAPSE, radius: 96 }
      - { step: 1, delay: 0, subject: crucible, mode: RADIAL_CRACK, condition: "if adjacent" }
      - { step: 2, delay: 12, effect: coal_ember_scatter, radius: 96 }
  - id: C-06-PELICAN-OVERPRESSURE
    name: "Pelican Overpressure"
    cite: "Khunrath"
    rarity: uncommon
    phase: 2
    trigger: "pelican unvented heating > 60s"
    steps:
      - { step: 0, delay: 0, subject: pelican, mode: THERMAL_SHATTER, radius: 80 }
      - { step: 1, delay: 6, effect: hot_liquid_splash, radius: 48 }
  - id: C-07-AQUA-FORTIS-RUNAWAY
    name: "Aqua Fortis Runaway"
    cite: "Glauber De Salis Origine"
    rarity: uncommon
    phase: 2
    trigger: "nitric acid prep overheats"
    steps:
      - { step: 0, delay: 0,  effect: nitre_vitriol_runaway }
      - { step: 1, delay: 18, subject: containing_glass, mode: OVERPRESSURE_BURST }
      - { step: 2, delay: 24, effect: aqua_fortis_splash, radius: 64 }
      - { step: 3, delay: 30, effect: nox_cloud, radius: 96 }
  - id: C-08-FERMENTATION-BURST
    name: "Fermentation Vessel Burst"
    cite: "Paracelsus; period cellar accidents"
    rarity: uncommon
    phase: 2
    trigger: "sealed jar fermentation > pressure threshold"
    steps:
      - { step: 0, delay: 0,  subject: jar, mode: OVERPRESSURE_BURST, radius: 64 }
      - { step: 1, delay: 0,  effect: yeast_alcohol_splash }
      - { step: 2, delay: 30, effect: co2_asphyxiant_cloud, radius: 96 }
  - id: C-09-VITRIOL-SPLASH
    name: "Vitriol Splash"
    cite: "Khunrath; vitriol trade history"
    rarity: common
    phase: 1
    trigger: "vitriol jar struck or knocked"
    steps:
      - { step: 0, delay: 0, subject: vitriol_jar, mode: VITRIOL_SPLASH, radius: 64 }
      - { step: 1, delay: 0, effect: vitriol_pool_persistent, duration: 480 }
      - { step: 2, delay: 60, effect: metal_corrode, condition: "pool touches metal" }
      - { step: 3, delay: 0, effect: caustic_droplets, distance: 24 }
  - id: C-10-AQUA-REGIA-DISSOLVE
    name: "Aqua Regia Accident"
    cite: "Geber; al-Razi"
    rarity: uncommon
    phase: 2
    trigger: "aqua_regia container struck"
    steps:
      - { step: 0, delay: 0, subject: aqua_regia_jar, mode: AQUA_REGIA_DISSOLVE, radius: 32 }
      - { step: 1, delay: 0, effect: nox_small_cloud }
      - { step: 2, delay: 30, effect: dissolve_gold_transmutation, condition: "touches gold-transmuted body" }
  - id: C-11-ANTIMONY-VOMIT
    name: "Antimony Vomit Cascade"
    cite: "Basil Valentine 1604"
    rarity: uncommon
    phase: 2
    trigger: "antimony exposure or ingestion"
    steps:
      - { step: 0, delay: 0,  subject: character, mode: ANTIMONY_VOMIT }
      - { step: 1, delay: 30, effect: vomit_pool, duration: 240 }
      - { step: 2, delay: 0,  status_apply: weakened, duration: 360 }
  - id: C-12-LEAD-POISONING-SLOW
    name: "Lead Poisoning Cumulative"
    cite: "Renaissance painter mortality records"
    rarity: ambient
    phase: 3
    trigger: "cumulative lead exposure"
    steps:
      - { step: 0, effect: lead_load_increment }
      - { step: 1, condition: "lead_load > threshold", status_apply: lead_poisoned }
      - { step: 2, effect: stat_penalty }
  - id: C-13-MERCURY-VAPOR-LEAK
    name: "Mercury Vapor Leak"
    cite: "Almadén mine records"
    rarity: common
    phase: 1
    trigger: "mercury > 357C"
    steps:
      - { step: 0, delay: 0,  subject: mercury_container, mode: MERCURY_VAPOR_LEAK, radius: 128 }
      - { step: 1, delay: 60, effect: vapor_cloud_persistent, duration: 600 }
      - { step: 2, status_apply: mercury_mad }
  - id: C-14-SULPHUR-FUMES
    name: "Sulphur Fume Cloud"
    cite: "Agricola"
    rarity: common
    phase: 1
    trigger: "sulphur > 200C"
    steps:
      - { step: 0, delay: 0, subject: roasting_dish, mode: SULPHUR_FUMES, radius: 96 }
      - { step: 1, delay: 0, effect: cloud_persistent, duration: 480 }
      - { step: 2, status_apply: fume_sick }
  - id: C-15-ARSENIC-FUMES
    name: "Arsenic / Orpiment Fumes"
    cite: "Standard pre-modern hazard"
    rarity: uncommon
    phase: 2
    trigger: "orpiment heated"
    steps:
      - { step: 0, delay: 0, effect: arsenic_fume_cloud, radius: 64 }
      - { step: 1, delay: 0, effect: cloud_persistent, duration: 600 }
      - { step: 2, status_apply: fume_sick }
  - id: C-16-PARTIAL-TRANSMUTATION
    name: "Partial Transmutation"
    cite: "Splendor Solis pl.11; Mutus Liber"
    rarity: rare
    phase: 3
    trigger: "ritual success / boss spell / critical-fail cure"
    steps:
      - { step: 0, effect: select_random_body_region }
      - { step: 1, effect: select_material_by_context }
      - { step: 2, mode: TRANSMUTATION_PARTIAL }
      - { step: 3, effect: persistent_stat_change }
      - { step: 4, cure_options: ["aqua_regia (gold)","nigredo_bath (silver)"] }
  - id: C-17-HOMUNCULUS-ESCAPE
    name: "Homunculus Escape"
    cite: "Paracelsus De Natura Rerum"
    rarity: rare
    phase: 3
    trigger: "dung_bed cycle complete (success or partial-fail)"
    steps:
      - { step: 0, delay: 0, subject: dung_bed, mode: VESSEL_BURST }
      - { step: 1, delay: 0, effect: spawn_homunculus_npc }
      - { step: 2, behavior: hostile_independent }
      - { step: 3, on_kill: drop_panacea_residue }
  - id: C-18-DEMONIC-MANIFESTATION
    name: "Demonic Manifestation"
    cite: "Khunrath; Della Porta; Faust legend"
    rarity: boss
    phase: 4
    trigger: "goetic ritual / boss event"
    steps:
      - { step: 0, delay: 0, effect: salt_circle_breach }
      - { step: 1, delay: 30, effect: spawn_demon }
      - { step: 2, behavior: "boss; resists BURN+IMPACT; weak vs theriac+panacea" }
```
