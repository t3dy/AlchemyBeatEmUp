# Asset 08 — Body Status States

**Purpose:** All body status states across HUMAN, MONSTER, and ANIMAL body classes. Each carries a dual register (medical + alchemical), modifiers, palette swap, and curable/durational metadata.

**24 status states.**

---

## Human bodies (10 states)

### healthy

- **body_class:** HUMAN
- **medical:** Baseline
- **alchemical:** Healthy / unfixed
- **duration_frames:** 0 (default)
- **damage_per_tick:** 0
- **movement_modifier:** 1.0
- **attack_modifier:** 1.0
- **palette_swap:** none
- **animation:** none
- **cures:** N/A

### wounded

- **body_class:** HUMAN
- **medical:** Physical injury, bleeding
- **alchemical:** "Marked by the work"
- **duration_frames:** 600 (until healed)
- **damage_per_tick:** 0.05 (slow bleed)
- **movement_modifier:** 0.85
- **attack_modifier:** 0.9
- **palette_swap:** add blood_fresh (28) on injury site
- **animation:** wince
- **cures:** [bandage, theriac, time_self_heal_120s]

### burned

- **body_class:** HUMAN
- **medical:** 1st–2nd degree burns
- **alchemical:** "Touched by fire"
- **duration_frames:** 480
- **damage_per_tick:** 0.05 (DOT)
- **movement_modifier:** 0.85
- **attack_modifier:** 0.85
- **palette_swap:** bio ramp shifted toward fire ramp; fire_orange (19) on affected region
- **animation:** twitch_low
- **cures:** [aloe_salve, water_dousing, theriac]

### chemical_burned

- **body_class:** HUMAN
- **medical:** Vitriol/aqua regia eating tissue
- **alchemical:** "Solved" / undergoing dissolution
- **duration_frames:** 720
- **damage_per_tick:** 0.1 (heavy DOT)
- **movement_modifier:** 0.7
- **attack_modifier:** 0.75
- **palette_swap:** edges blackened (ink_black 31); flesh exposed (blood_fresh 28)
- **animation:** drip + smolder
- **cures:** [alkalai_neutralizer, milk_drink, panacea]

### fume_sick

- **body_class:** HUMAN
- **medical:** Inhalation of SO₂ / As₂O₃ / Hg vapor
- **alchemical:** "Touched by aery spirits"
- **duration_frames:** 900
- **damage_per_tick:** 0.05
- **movement_modifier:** 0.7
- **attack_modifier:** 0.85
- **palette_swap:** verdigris (16) tint over whole sprite
- **animation:** cough_animation
- **cures:** [theriac, fresh_air_60s, milk_drink, panacea]

### lead_poisoned

- **body_class:** HUMAN
- **medical:** Saturnine — heavy metal accumulation
- **alchemical:** "Saturnine humour ascendant"
- **duration_frames:** 0 (cumulative; persists until cured)
- **damage_per_tick:** 0.02
- **movement_modifier:** 0.7
- **attack_modifier:** 0.85
- **palette_swap:** desaturate; iron_warm (7) tint
- **animation:** stagger
- **cures:** [chelation_recipe, panacea]
- **note:** Cumulative across runs in roguelike mode unless cured.

### mercury_mad

- **body_class:** HUMAN
- **medical:** Acute mercury vapor poisoning
- **alchemical:** "Mercurial fugue"
- **duration_frames:** 1200
- **damage_per_tick:** 0.03
- **movement_modifier:** randomized 0.5–1.5 each frame
- **attack_modifier:** randomized 0.5–1.5 each frame
- **palette_swap:** scrambled — random within indices each frame; sparkle glass_pale (11)
- **animation:** tremor
- **cures:** [panacea, isolation_60s, rest_extended]

### transmuted_silver (regional)

- **body_class:** HUMAN
- **medical:** Localized silver transmutation
- **alchemical:** Albedo touch
- **duration_frames:** 0 (permanent until reversed)
- **damage_per_tick:** 0
- **movement_modifier:** 0.95 (heavier)
- **attack_modifier:** 1.1
- **palette_swap:** affected region → glass ramp + pure_white (32)
- **animation:** sparkle on movement
- **cures:** [nigredo_bath, panacea_full_cycle]

### transmuted_gold (regional)

- **body_class:** HUMAN
- **medical:** Localized gold transmutation
- **alchemical:** Rubedo / Citrinitas touch
- **duration_frames:** 0 (permanent until reversed)
- **damage_per_tick:** 0
- **movement_modifier:** 0.85 (much heavier)
- **attack_modifier:** 1.3
- **palette_swap:** affected region → sulphur ramp + brass (15)
- **animation:** subtle gleam
- **cures:** [aqua_regia_treatment_risky, panacea_full_cycle]

### dead

- **body_class:** HUMAN
- **medical:** Terminal
- **alchemical:** "Mortified — awaits resurrection" (recoverable in story modes)
- **duration_frames:** 0 (permanent until resurrected)
- **damage_per_tick:** 0
- **movement_modifier:** 0
- **attack_modifier:** 0
- **palette_swap:** desaturate fully; parchment_pale (30) where flesh was; ink_black (31) shadows
- **animation:** none
- **cures:** [resurrection_ritual, panacea_full_cycle (boss-tier only)]

---

## Monster bodies (8 states across 5 species)

### green_lion : feeding

- **body_class:** MONSTER
- **monster:** green_lion
- **medical:** "Drinking the sun"
- **alchemical:** Active dissolution
- **duration_frames:** 480
- **damage_per_tick:** -0.1 (HEALS itself)
- **movement_modifier:** 0.5 (stationary while feeding)
- **palette_swap:** verdigris (16) glow + sulphur_mid (22)
- **interrupt:** strike with vitriol weapon; mercury_metal projectile

### green_lion : dissolved

- **body_class:** MONSTER
- **monster:** green_lion
- **medical:** Defeated
- **alchemical:** "Lion devoured by mercurial waters"
- **duration_frames:** 0
- **drops:** [philosophical_sulphur, golden_residue]

### red_dragon : enraged

- **body_class:** MONSTER
- **monster:** red_dragon
- **medical:** Aggressive state
- **alchemical:** Rubedo aspect ascendant
- **duration_frames:** 360
- **damage_per_tick:** 0
- **movement_modifier:** 1.3 (faster)
- **attack_modifier:** 1.5
- **palette_swap:** fire_orange (19) overlay
- **trigger:** at < 50% HP

### black_crow : flocking

- **body_class:** MONSTER
- **monster:** black_crow
- **medical:** Multi-instance state
- **alchemical:** Nigredo dispersion
- **duration_frames:** 0 (state machine)
- **note:** Instead of one monster, several spawned. Each individually weak.

### white_swan : bathing

- **body_class:** MONSTER
- **monster:** white_swan
- **medical:** Heals via water_bath proximity
- **alchemical:** Albedo state
- **duration_frames:** 0 (continuous as long as in water)
- **damage_per_tick:** -0.05 (heals)
- **counter:** force fight on dry ground

### cauda_pavonis : displayed

- **body_class:** MONSTER
- **monster:** cauda_pavonis (peacock's tail)
- **medical:** Reflective state
- **alchemical:** "Displaying the iridescence"
- **duration_frames:** 240
- **special:** REFLECTS player's last status effect onto incoming damage

### homunculus : independent

- **body_class:** MONSTER
- **monster:** homunculus
- **medical:** Spawned-from-vessel
- **alchemical:** Successful conjunction made flesh
- **duration_frames:** 0 (until killed)
- **note:** Hostile to all (player, enemies, neutral NPCs)

### demon : manifested

- **body_class:** MONSTER
- **monster:** demon
- **medical:** Boss-tier
- **alchemical:** Goetic breach
- **duration_frames:** 0
- **resists:** [BURN, IMPACT]
- **weak_to:** [theriac, panacea, sigil_ritual]

---

## Animal bodies (6 states)

### lab_dog : healthy

- **body_class:** ANIMAL
- **species:** lab_dog
- **medical:** Normal
- **duration_frames:** 0
- **note:** Companion / familiar; smaller HP than human but immune to mercury_mad (animals don't go "mad" the same way).

### lab_dog : panicked

- **body_class:** ANIMAL
- **species:** lab_dog
- **trigger:** loud cascade event in radius
- **duration_frames:** 240
- **movement_modifier:** 1.5 (flees)

### caged_bird : alive

- **body_class:** ANIMAL
- **species:** canary
- **medical:** Normal
- **duration_frames:** 0
- **note:** Sensor for fume_sick — dies first when fume_sick threshold reached. Player learns to watch the bird.

### caged_bird : dying

- **body_class:** ANIMAL
- **species:** canary
- **trigger:** fume threshold passed
- **duration_frames:** 60 (then dies)
- **palette_swap:** verdigris (16) tint
- **note:** Visual warning to player.

### serpent : harvested

- **body_class:** ANIMAL
- **species:** serpent
- **trigger:** killed by player
- **note:** Drops `serpent_oil` ingredient (used in some cures).

### salamander : regenerating

- **body_class:** ANIMAL
- **species:** salamander
- **trigger:** killed but in fire
- **duration_frames:** 600
- **note:** Will revive after 600f if body remains in fire (fire_orange tile or active flame).

---

## Machine-extractable

```yaml
body_status_states:
  - slug: healthy
    body_class: HUMAN
    medical: "Baseline"
    alchemical: "Healthy / unfixed"
    duration_frames: 0
    damage_per_tick: 0
    movement_modifier: 1.0
    attack_modifier: 1.0
    palette_swap: null
    cures: []
  - slug: wounded
    body_class: HUMAN
    medical: "Physical injury, bleeding"
    alchemical: "Marked by the work"
    duration_frames: 600
    damage_per_tick: 0.05
    movement_modifier: 0.85
    attack_modifier: 0.9
    palette_swap: blood_fresh
    animation: wince
    cures: [bandage, theriac, time_self_heal]
  - slug: burned
    body_class: HUMAN
    medical: "1st-2nd degree burns"
    alchemical: "Touched by fire"
    duration_frames: 480
    damage_per_tick: 0.05
    movement_modifier: 0.85
    attack_modifier: 0.85
    palette_swap: fire_orange
    cures: [aloe_salve, water_dousing, theriac]
  - slug: chemical_burned
    body_class: HUMAN
    medical: "Vitriol / aqua regia tissue damage"
    alchemical: "Solved (undergoing dissolution)"
    duration_frames: 720
    damage_per_tick: 0.1
    movement_modifier: 0.7
    attack_modifier: 0.75
    palette_swap: ink_black_edges
    cures: [alkalai_neutralizer, milk_drink, panacea]
  - slug: fume_sick
    body_class: HUMAN
    medical: "Toxic vapor inhalation"
    alchemical: "Touched by aery spirits"
    duration_frames: 900
    damage_per_tick: 0.05
    movement_modifier: 0.7
    attack_modifier: 0.85
    palette_swap: verdigris
    animation: cough
    cures: [theriac, fresh_air_60s, milk_drink, panacea]
  - slug: lead_poisoned
    body_class: HUMAN
    medical: "Saturnine accumulation"
    alchemical: "Saturnine humour ascendant"
    duration_frames: 0
    damage_per_tick: 0.02
    movement_modifier: 0.7
    attack_modifier: 0.85
    palette_swap: iron_warm_desaturated
    cures: [chelation_recipe, panacea]
    cumulative: true
  - slug: mercury_mad
    body_class: HUMAN
    medical: "Acute mercury poisoning"
    alchemical: "Mercurial fugue"
    duration_frames: 1200
    damage_per_tick: 0.03
    movement_modifier: random_0.5_1.5
    attack_modifier: random_0.5_1.5
    palette_swap: scrambled
    animation: tremor
    cures: [panacea, isolation_60s, rest_extended]
  - slug: transmuted_silver
    body_class: HUMAN
    medical: "Localized silver transmutation"
    alchemical: "Albedo touch"
    duration_frames: 0
    damage_per_tick: 0
    movement_modifier: 0.95
    attack_modifier: 1.1
    palette_swap: glass_ramp_white
    regional: true
    cures: [nigredo_bath, panacea_full_cycle]
  - slug: transmuted_gold
    body_class: HUMAN
    medical: "Localized gold transmutation"
    alchemical: "Rubedo / Citrinitas touch"
    duration_frames: 0
    damage_per_tick: 0
    movement_modifier: 0.85
    attack_modifier: 1.3
    palette_swap: sulphur_brass
    regional: true
    cures: [aqua_regia_treatment, panacea_full_cycle]
  - slug: dead
    body_class: HUMAN
    medical: "Terminal"
    alchemical: "Mortified — awaits resurrection"
    duration_frames: 0
    movement_modifier: 0
    attack_modifier: 0
    palette_swap: desaturated_pale
    cures: [resurrection_ritual]
  - slug: green_lion__feeding
    body_class: MONSTER
    monster: green_lion
    duration_frames: 480
    damage_per_tick: -0.1
    movement_modifier: 0.5
    interrupt: [vitriol_strike, mercury_projectile]
  - slug: green_lion__dissolved
    body_class: MONSTER
    monster: green_lion
    drops: [philosophical_sulphur, golden_residue]
  - slug: red_dragon__enraged
    body_class: MONSTER
    monster: red_dragon
    duration_frames: 360
    movement_modifier: 1.3
    attack_modifier: 1.5
    palette_swap: fire_orange
    trigger: hp_below_50
  - slug: black_crow__flocking
    body_class: MONSTER
    monster: black_crow
    note: spawns_multiple_weak_instances
  - slug: white_swan__bathing
    body_class: MONSTER
    monster: white_swan
    damage_per_tick: -0.05
    requires: water_bath_proximity
    counter: force_fight_dry
  - slug: cauda_pavonis__displayed
    body_class: MONSTER
    monster: cauda_pavonis
    duration_frames: 240
    special: reflects_status_to_attacker
  - slug: homunculus__independent
    body_class: MONSTER
    monster: homunculus
    behavior: hostile_to_all
  - slug: demon__manifested
    body_class: MONSTER
    monster: demon
    resists: [BURN, IMPACT]
    weak_to: [theriac, panacea, sigil_ritual]
  - slug: lab_dog__healthy
    body_class: ANIMAL
    species: lab_dog
    immune: [mercury_mad]
  - slug: lab_dog__panicked
    body_class: ANIMAL
    species: lab_dog
    duration_frames: 240
    movement_modifier: 1.5
    trigger: loud_cascade_in_radius
  - slug: caged_bird__alive
    body_class: ANIMAL
    species: canary
    note: sensor_for_fume_threshold
  - slug: caged_bird__dying
    body_class: ANIMAL
    species: canary
    duration_frames: 60
    palette_swap: verdigris
    note: visual_warning_to_player
  - slug: serpent__harvested
    body_class: ANIMAL
    species: serpent
    drops: [serpent_oil]
  - slug: salamander__regenerating
    body_class: ANIMAL
    species: salamander
    duration_frames: 600
    requires: in_fire_to_revive
```
