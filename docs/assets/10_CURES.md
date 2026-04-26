# Asset 10 — Cure Recipes

**Purpose:** Twelve cure recipes that counter status states from Asset 08. Each links to the multi-register dictionary in `atalanta.db` where applicable. The cure economy balances the cascade economy.

**Composition pattern:** ingredients (from substance taxonomy) + process (from process taxonomy) + duration → status removed. Same shape as `digby-game.Recipe`.

---

## bandage

- **type:** SIMPLE_FIELD_KIT
- **cures:** [wounded] (partial — heals 50% of remaining duration)
- **ingredients:** [linen_strip × 1]
- **process:** apply
- **duration_to_apply:** 60f (1 second)
- **side_effect:** none
- **availability:** abundant; found in lab as resource pickup
- **scholarly_register_link:** none (purely practical)

## aloe_salve

- **type:** SIMPLE_REMEDY
- **cures:** [burned] (partial — 60%)
- **ingredients:** [aloe_leaf × 1, beeswax × 1]
- **process:** mix_simple
- **duration_to_apply:** 90f
- **side_effect:** none
- **availability:** common in lab
- **scholarly_register_link:** Galenic — cooling humour

## water_dousing

- **type:** ENVIRONMENTAL
- **cures:** [burned] (full); EXTINGUISHES adjacent fire (full)
- **ingredients:** [water_bucket × 1]
- **process:** throw
- **duration_to_apply:** 12f
- **side_effect:** if oil_fire — INCREASES fire damage and spread; check fire type before use
- **availability:** abundant
- **scholarly_register_link:** elemental opposition (water vs. fire)

## sand_dousing

- **type:** ENVIRONMENTAL
- **cures:** EXTINGUISHES oil_fire (full)
- **ingredients:** [sand_bucket × 1]
- **process:** throw
- **duration_to_apply:** 12f
- **side_effect:** spreads small dust cloud
- **availability:** common
- **scholarly_register_link:** Glauber on oil-bath safety

## alkalai_neutralizer (potash solution)

- **type:** CHEMICAL_REMEDY
- **cures:** [chemical_burned] (partial — 70%)
- **ingredients:** [potash × 1, water × 1]
- **process:** dissolve
- **duration_to_apply:** 120f
- **side_effect:** mild burn from heat of reaction (1 BURN dmg)
- **availability:** craftable
- **scholarly_register_link:** acid-base neutralization (period chemistry)

## milk_drink

- **type:** SIMPLE_REMEDY
- **cures:** [fume_sick] (partial — 50%); reduces [chemical_burned] severity in stomach
- **ingredients:** [milk × 1]
- **process:** drink
- **duration_to_apply:** 60f
- **side_effect:** drowsy 30s
- **availability:** common (when in lab with cellar)
- **scholarly_register_link:** Galenic — milk as universal remedy for "sharp humours"

## fresh_air

- **type:** ENVIRONMENTAL
- **cures:** [fume_sick] (slow — 0.05/tick over 60s)
- **ingredients:** [proximity_to_open_window × 60f]
- **process:** stand_in
- **duration_to_apply:** 60f
- **side_effect:** vulnerability while standing still
- **availability:** depends on level architecture
- **scholarly_register_link:** Hippocratic airs

## theriac

- **type:** COMPOUND_GALENICAL
- **cures:** [fume_sick] (full), [lead_poisoned] (partial — 40%), [mercury_mad] (partial — 30%); [wounded] (full slow)
- **ingredients:** [opium × 1, viper_flesh × 1, cinnamon × 1, saffron × 1, honey × 2, vinegar × 1] (the historical theriac — ~64 ingredients in classical recipes; we use 6 as game-tractable)
- **process:** macerate, ferment_60d, decant
- **duration_to_apply:** 240f (long preparation)
- **side_effect:** drowsy 60s
- **availability:** craftable; ingredients rare
- **scholarly_register_link:** Mithridates → Galen → medieval pharmacopoeia
- **note:** The historically attested universal antidote. The user's prior design notes consistently emphasize this — the lab makes the medicine.

## chelation_recipe (cupellation cure)

- **type:** ALCHEMICAL_PROCESS
- **cures:** [lead_poisoned] (full)
- **ingredients:** [bone_ash_cupel × 1, sulphur × 1, fire_source × 1]
- **process:** cupellation_120f
- **duration_to_apply:** 360f (long)
- **side_effect:** ritual must be performed in lab; player vulnerable during process
- **availability:** craftable
- **scholarly_register_link:** Cupellation — the historical lead/silver separation method
- **note:** The cure IS the alchemical operation. Knowing cupellation chemistry is healing chemistry.

## isolation_60s

- **type:** ENVIRONMENTAL_TIME
- **cures:** [mercury_mad] (slow — 0.02/tick if player not engaged in combat)
- **ingredients:** [no_fighting × 60s]
- **process:** rest
- **duration_to_apply:** 3600f (60 seconds)
- **side_effect:** narrative time pressure (other things may happen during rest)
- **availability:** always available
- **scholarly_register_link:** Galenic regimen — "rest" as therapy

## panacea

- **type:** PHILOSOPHICAL_MEDICINE
- **cures:** ALL human status states (full); reverses transmuted_silver and transmuted_gold
- **ingredients:** [philosophical_sulphur × 1, mercury_metal × 1, sal × 1, prima_materia × 1, completed_work_residue × 1]
- **process:** full_alchemical_opus_5_stages
- **duration_to_apply:** 9600f (160s — entire ritual)
- **side_effect:** consumes high-tier ingredients; failure rate 30% (which can cause partial transmutation!)
- **availability:** late-game only; one or two doses per campaign
- **scholarly_register_link:** Atalanta Fugiens entire arc; Paracelsus *Archidoxis*; the philosophical medicine
- **note:** The endgame cure. Crafting it is the entire game's narrative arc. Save for emergencies.

## resurrection_ritual

- **type:** RECOVERY_RITUAL
- **cures:** [dead] → [wounded]
- **ingredients:** [panacea_residue × 1, mortified_body, sigil_circle, time × 600f, second_alchemist (NPC)]
- **process:** ritual_full
- **duration_to_apply:** 3600f
- **side_effect:** caster takes 50% max hp damage; chance of demonic_manifestation (cascade C-18) on failure
- **availability:** Phase-3+ unlock
- **scholarly_register_link:** Mortification awaiting resurrection — the alchemical death/rebirth arc; aligned with Christian resurrection imagery in Atalanta and Splendor Solis (the dismembered king reborn)

---

## Cure availability ramp

| Phase | Cures available |
|---|---|
| 1 (Tutorial / lab building) | bandage, water_dousing, fresh_air |
| 2 (Mid-game) | + aloe_salve, sand_dousing, alkalai_neutralizer, milk_drink |
| 3 (Mastery) | + theriac, chelation_recipe, isolation_60s |
| 4 (Endgame) | + panacea, resurrection_ritual |

The progression in cure complexity matches the progression in status severity. Early lab accidents can be patched with linen and water; mastery accidents need full alchemical ritual. **The cure economy is the difficulty curve.**

---

## Connection to existing recipe DBs

If the implementation reuses `digby-game.Recipe`, each cure becomes a `Recipe` row with:
- `result_reagent_id` = the cure-output reagent (e.g., `theriac_compound`)
- `ingredients` = the listed ingredients above
- `knowledge_gain` = scaled to cure complexity
- `stigma_gain` = 0 for legitimate cures; > 0 for resurrection_ritual / aqua_regia_treatment (necromantic / heretical)

The cure schema is a *use-case* of the existing Recipe schema — not a new type. **Reuse, don't rebuild.**

---

## Machine-extractable

```yaml
cures:
  - slug: bandage
    type: SIMPLE_FIELD_KIT
    cures: [wounded]
    cure_strength: 0.5
    ingredients: [linen_strip]
    process: apply
    duration_apply_frames: 60
    side_effects: []
    availability: abundant
  - slug: aloe_salve
    type: SIMPLE_REMEDY
    cures: [burned]
    cure_strength: 0.6
    ingredients: [aloe_leaf, beeswax]
    process: mix_simple
    duration_apply_frames: 90
    availability: common
  - slug: water_dousing
    type: ENVIRONMENTAL
    cures: [burned]
    cure_strength: 1.0
    extinguishes: [fire_normal]
    bad_against: [oil_fire]
    ingredients: [water_bucket]
    process: throw
    duration_apply_frames: 12
    availability: abundant
  - slug: sand_dousing
    type: ENVIRONMENTAL
    extinguishes: [oil_fire]
    ingredients: [sand_bucket]
    process: throw
    duration_apply_frames: 12
    availability: common
  - slug: alkalai_neutralizer
    type: CHEMICAL_REMEDY
    cures: [chemical_burned]
    cure_strength: 0.7
    ingredients: [potash, water]
    process: dissolve
    duration_apply_frames: 120
    side_effects: [minor_burn_1]
    availability: craftable
  - slug: milk_drink
    type: SIMPLE_REMEDY
    cures: [fume_sick]
    cure_strength: 0.5
    reduces: [chemical_burned]
    ingredients: [milk]
    process: drink
    duration_apply_frames: 60
    side_effects: [drowsy_30s]
    availability: common
  - slug: fresh_air
    type: ENVIRONMENTAL
    cures: [fume_sick]
    cure_rate_per_tick: 0.05
    ingredients: [open_window_proximity]
    process: stand_in
    duration_apply_frames: 3600
    availability: depends_on_level
  - slug: theriac
    type: COMPOUND_GALENICAL
    cures: [fume_sick, lead_poisoned, mercury_mad, wounded]
    cure_strengths: { fume_sick: 1.0, lead_poisoned: 0.4, mercury_mad: 0.3, wounded: 1.0 }
    ingredients: [opium, viper_flesh, cinnamon, saffron, honey, vinegar]
    process: macerate_ferment_decant
    duration_apply_frames: 240
    side_effects: [drowsy_60s]
    availability: craftable_rare
    scholarly_link: "Mithridates → Galen → medieval pharmacopoeia"
  - slug: chelation_cupellation
    type: ALCHEMICAL_PROCESS
    cures: [lead_poisoned]
    cure_strength: 1.0
    ingredients: [bone_ash_cupel, sulphur, fire_source]
    process: cupellation_120f
    duration_apply_frames: 360
    side_effects: [vulnerable_during_process]
    availability: craftable
    scholarly_link: "Historical cupellation = lead/silver separation"
  - slug: isolation_60s
    type: ENVIRONMENTAL_TIME
    cures: [mercury_mad]
    cure_rate_per_tick: 0.02
    requires: [no_combat]
    duration_apply_frames: 3600
    availability: always
  - slug: panacea
    type: PHILOSOPHICAL_MEDICINE
    cures: [ALL_HUMAN_STATUSES]
    reverses: [transmuted_silver, transmuted_gold]
    ingredients: [philosophical_sulphur, mercury_metal, sal, prima_materia, completed_work_residue]
    process: full_opus_5_stages
    duration_apply_frames: 9600
    side_effects: [consumes_rare_ingredients, fail_chance_30pct]
    fail_consequence: partial_transmutation
    availability: endgame_only
    scholarly_link: "Atalanta Fugiens; Paracelsus Archidoxis"
  - slug: resurrection_ritual
    type: RECOVERY_RITUAL
    cures: { dead: wounded }
    ingredients: [panacea_residue, mortified_body, sigil_circle, second_alchemist_npc]
    process: ritual_full
    duration_apply_frames: 3600
    side_effects: [caster_50pct_hp_damage, fail_chance_demonic_C18]
    availability: phase_3_unlock
    scholarly_link: "Mortification → Resurrection arc; Atalanta dismembered king"
```
