# Asset 09 — Bestiary (Alchemical Monsters)

**Purpose:** Seven canonical monsters drawn from period iconography. Each is an *alchemical operation made flesh* — the fight teaches the operation. Sprite sources, damage profiles, opposition rules, and drops.

---

## green_lion (Green Lion Devouring the Sun)

- **iconographic_source:** Aurora Consurgens; Crowning of Nature; Trinity College Cambridge MS R.14.45
- **canonical_image_refs:** `aurora_consurgens : f. 36v`, `crowning_of_nature : pl. 14`
- **alchemical_meaning:** Vitriol / philosophical mercury dissolving sol (gold). The dissolution stage personified.
- **stat_block:**
  - hp: 200
  - attack_damage: 12 per strike
  - movement_speed: 6 tiles/s
  - size: 64×96 sprite
- **damage_profile:**
  - resists: [BURN] (× 0.3 damage)
  - normal: [IMPACT] (× 1.0)
  - weak_to: [TOXIC mercury / vitriol] (× 2.0); [aqua_regia projectile] (× 3.0)
- **states:** [stalking, feeding, wounded, dissolved]
- **special_attack:** "Devour Sun" — if any `transmuted_gold` body part is in radius 64, lion lunges and consumes it (reverses gold transmutation, lion heals 50 HP)
- **drops_on_death:** [philosophical_sulphur (rare), golden_residue (uncommon), green_lion_pelt (rare cosmetic)]
- **palette:** body uses verdigris (16) + sulphur_mid (22); eyes glass_pale (11)
- **sprite_spec:**
  - frames_idle: 4
  - frames_walk: 6
  - frames_attack: 5
  - frames_feeding: 8
  - frames_death: 6 (dissolution animation — body fades through verdigris → vitriol_pale → vanishes)

## red_dragon

- **iconographic_source:** Lambsprinck pl. 4 (the "Lion vs. Dragon"); Splendor Solis pl. 8
- **canonical_image_refs:** `lambsprinck : pl. 4`, `splendor_solis : pl. 8`
- **alchemical_meaning:** Sulphur principle — the active, fiery, masculine element. The fight is the conjunction's antagonist.
- **stat_block:**
  - hp: 320
  - attack_damage: 16
  - movement_speed: 5
  - size: 96×96 sprite
- **damage_profile:**
  - resists: [BURN] (× 0.2), [TOXIC] (× 0.5)
  - normal: [IMPACT]
  - weak_to: [water-based — water_dousing weapon, ice projectiles] (× 2.5)
- **states:** [coiled, flying, enraged, wounded, slain]
- **special_attack:** "Breath of Sulphur" — exhales fire_orange cone, radius 96, deals 8 BURN + status `burned` to all in cone
- **enraged_trigger:** hp < 50%; movement_speed → 7, attack_damage → 24
- **drops_on_death:** [dragon_blood (rare ingredient — used in transmutation cures), philosophical_sulphur (always)]
- **palette:** body fire_dark (18) + fire_orange (19); wings copper_dark (12) + iron_blackest (4)
- **sprite_spec:**
  - frames_idle: 4
  - frames_fly: 6
  - frames_breath: 8
  - frames_enraged_aura: 4 (looping)
  - frames_death: 8

## black_crow (Raven of Nigredo)

- **iconographic_source:** Splendor Solis pl. 4 (raven on a head); Atalanta Fugiens emblem 5; Aurora Consurgens
- **canonical_image_refs:** `splendor_solis : pl. 4`, `atalanta_fugiens : pl. 5`
- **alchemical_meaning:** Nigredo — the blackness, the death, the putrefaction stage. Multiple instances spawn as a flock.
- **stat_block:**
  - hp_per_instance: 30
  - flock_size: 5–8
  - attack_damage: 4 per peck
  - movement_speed: 8
  - size: 24×24 sprite
- **damage_profile:**
  - resists: none
  - weak_to: [BURN, IMPACT] — fragile
  - special: [each crow killed buffs nearby crows with +25% attack speed for 60f] — kill them fast or face stronger remainder
- **states:** [perched, flocking, scattered, consumed]
- **special_attack:** "Carrion Cloud" — when 50% of flock killed, remaining crows merge into a large dark mass (radius 32) that emits TOXIC for 240f
- **drops_on_death:** [crow_feather (per kill), nigredo_essence (1 per flock-completion)]
- **palette:** body ink_black (31); eyes fire_orange (19)
- **sprite_spec:**
  - frames_idle: 2
  - frames_fly: 4
  - frames_attack: 3
  - frames_death: 4 (puff of smoke)

## white_swan (Swan of Albedo)

- **iconographic_source:** Splendor Solis pl. 5; Aurora Consurgens; Mylius
- **canonical_image_refs:** `splendor_solis : pl. 5`, `aurora_consurgens : f. 11r`
- **alchemical_meaning:** Albedo — the whitening, purification, lunar aspect. Always near water.
- **stat_block:**
  - hp: 180
  - attack_damage: 8
  - movement_speed: 5 (in water 8)
  - size: 48×64 sprite
- **damage_profile:**
  - resists: [TOXIC]
  - normal: [BURN, IMPACT]
  - weak_to: [DRY ground — if forced to dry tile, hp regen disabled and × 1.5 damage taken]
- **states:** [swimming, bathing, attacking, dry, wounded, flown]
- **special_ability:** "Bath" — while in water_bath proximity, regen +0.05 hp/tick. The fight is to drag/force the swan onto dry ground.
- **special_attack:** "Wing Buffet" — area damage radius 48
- **flee_condition:** if hp < 25%, swan flies away (unrecoverable)
- **drops_on_death:** [swan_down (rare — used in albedo recipes), philosophical_silver (uncommon)]
- **palette:** body parchment_pale (30) + pure_white (32); beak fire_yellow (20)
- **sprite_spec:**
  - frames_idle: 2
  - frames_swim: 6
  - frames_attack: 4
  - frames_fly_away: 6

## cauda_pavonis (Peacock's Tail)

- **iconographic_source:** Splendor Solis pl. 7 (the iridescent tail); Mutus Liber pl. 12
- **canonical_image_refs:** `splendor_solis : pl. 7`, `mutus_liber : pl. 12`
- **alchemical_meaning:** Cauda Pavonis — the iridescent stage between albedo and rubedo. All colors visible. Reflective by nature.
- **stat_block:**
  - hp: 240
  - attack_damage: 10
  - movement_speed: 4
  - size: 64×80 sprite
- **damage_profile:**
  - resists: ALL (× 0.5) when "displayed"
  - normal: ALL (× 1.0) when "furled"
  - special: REFLECTS the last status effect inflicted on the player back at the player when displayed — strategy: don't engage while wearing statuses
- **states:** [furled, displaying, furled_attack, slain]
- **special_attack:** "Iridescent Display" — opens tail; every player attack while displayed has 30% chance to reflect the player's status onto themselves at 50% strength
- **drops_on_death:** [peacock_feather (rare, x4), cauda_pavonis_powder (very rare, used in late-game recipes)]
- **palette:** tail uses verdigris (16) + glass_mid (10) + sulphur_mid (22) + fire_orange (19) + brass (15) + parchment_mid (29) — every color of the palette except pure black/white
- **sprite_spec:**
  - frames_idle: 4 (furled)
  - frames_display: 8 (slow tail-fan)
  - frames_attack: 5
  - frames_death: 6 (tail collapses, colors fade to ink_black)

## ouroboros (Boundary Beast)

- **iconographic_source:** Chrysopoeia of Cleopatra (3rd c. CE); Codex Marcianus
- **canonical_image_refs:** `chrysopoeia : f. 188v`
- **alchemical_meaning:** The eternal cycle — the work as self-consuming process.
- **stat_block:**
  - hp: 999 (effectively undefeatable in normal combat)
  - attack_damage: 0 (does not attack directly)
  - movement_speed: 0 (encircles the arena)
  - size: arena-perimeter (NOT a sprite — a level-edge entity)
- **role:** ENCIRCLES the level. Visual frame around combat arena. Cannot be killed; can only be invoked via specific ritual to *complete the cycle* and end a level.
- **special:** Player progresses around the arena; reaching the ouroboros's "head/tail meeting point" is the level-end objective.
- **palette:** body iron_dark (5) → copper_dark (12) → fire_dark (18) — gradient over length
- **note:** This is a **frame device**, not a fightable creature. Some levels are bounded by an ouroboros; others are not.

## rebis_hermaphrodite (Conjoined Twin / Final Form)

- **iconographic_source:** Rosarium Philosophorum pl. 10; Splendor Solis pl. 21
- **canonical_image_refs:** `rosarium : pl. 10`, `splendor_solis : pl. 21`
- **alchemical_meaning:** Rebis — the conjoined Sol+Luna, hermaphrodite, the conjunction completed. Final boss material.
- **stat_block:**
  - hp: 600
  - attack_damage: 18
  - movement_speed: 4
  - size: 80×96 sprite
- **damage_profile:**
  - resists: [BURN, TOXIC, CHEMICAL_BURN] (× 0.5) on Sol side; [IMPACT, CRUSH] (× 0.5) on Luna side
  - normal: opposite damage types on each side (must alternate sides!)
  - weak_to: [aqua_regia (dissolves gold side), nigredo_bath (dissolves silver side)] — but doing both kills the rebis (which is both player victory and lore tragedy)
- **states:** [bound, freed, attacking_sol, attacking_luna, mortified, glorified]
- **special_attack:** "Two Wills" — alternates between two attack patterns on a 60f cycle; player must adapt
- **drops_on_death:** [rebis_essence (the rarest ingredient — single drop, used to complete the philosophical stone recipe)]
- **palette:** half body sulphur ramp + brass; half body glass ramp + pure_white; outline ink_black
- **sprite_spec:**
  - frames_idle: 4
  - frames_attack_sol: 6
  - frames_attack_luna: 6
  - frames_phase_change: 4
  - frames_death: 12 (long, lore-rich)
- **note:** Final boss. Defeat = end of campaign / unlock new game+. Lore-significant kill.

---

## Bestiary opposition matrix

A summary table of monster vs. damage type:

| Monster | BURN | IMPACT | TOXIC | CHEMICAL_BURN | TRANSMUTATION |
|---|---|---|---|---|---|
| green_lion | 0.3 | 1.0 | 2.0 | 1.5 | 1.0 |
| red_dragon | 0.2 | 1.0 | 0.5 | 1.0 | 1.0 |
| black_crow | 1.0 | 1.5 | 1.0 | 1.0 | 1.0 |
| white_swan | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| cauda_pavonis | 0.5* | 0.5* | 0.5* | 0.5* | 0.5* |
| rebis | 0.5/1.0** | 1.0/0.5** | 0.5/1.0** | 0.5/1.0** | 1.0 |

\* = when displayed; 1.0 when furled
\** = first value Sol-side, second Luna-side

The opposition rules are *the alchemy*. A green lion is *weak to mercury* because it represents the dissolution of gold by mercury. A red dragon is *weak to water* because the watery feminine principle complements the fiery masculine principle. The combat math IS the scholarly content. This is what no other beat-em-up has.

---

## Machine-extractable

```yaml
bestiary:
  - slug: green_lion
    iconography: ["aurora_consurgens", "crowning_of_nature", "trinity_R1445"]
    alchemical_meaning: "Vitriol/mercury dissolving sol (gold)"
    hp: 200
    attack: 12
    speed: 6
    size: [64, 96]
    resists: { BURN: 0.3 }
    weak_to: { TOXIC: 2.0, AQUA_REGIA: 3.0 }
    states: [stalking, feeding, wounded, dissolved]
    special: "Devour Sun (consumes gold-transmuted body parts)"
    drops: [philosophical_sulphur, golden_residue, green_lion_pelt]
    palette: { body: verdigris+sulphur_mid, eyes: glass_pale }
  - slug: red_dragon
    iconography: ["lambsprinck_pl4", "splendor_solis_pl8"]
    alchemical_meaning: "Sulphur principle — active fiery masculine"
    hp: 320
    attack: 16
    speed: 5
    size: [96, 96]
    resists: { BURN: 0.2, TOXIC: 0.5 }
    weak_to: { WATER: 2.5 }
    states: [coiled, flying, enraged, wounded, slain]
    special: "Breath of Sulphur (cone burn)"
    enrage_at_hp_pct: 50
    drops: [dragon_blood, philosophical_sulphur]
  - slug: black_crow
    iconography: ["splendor_solis_pl4", "atalanta_pl5", "aurora_consurgens"]
    alchemical_meaning: "Nigredo — death/putrefaction"
    hp_per_instance: 30
    flock_size_range: [5, 8]
    attack: 4
    speed: 8
    size: [24, 24]
    weak_to: { BURN: 1.0, IMPACT: 1.0 }
    states: [perched, flocking, scattered, consumed]
    special: "Carrion Cloud (when 50% killed)"
    drops: [crow_feather, nigredo_essence]
  - slug: white_swan
    iconography: ["splendor_solis_pl5", "aurora_consurgens_f11r", "mylius"]
    alchemical_meaning: "Albedo — purification, lunar"
    hp: 180
    attack: 8
    speed_water: 8
    speed_dry: 5
    size: [48, 64]
    resists: { TOXIC: 0.0 }
    weak_to: { DRY_GROUND: 1.5 }
    states: [swimming, bathing, attacking, dry, wounded, flown]
    special: "Bath regen on water_bath proximity"
    flee_at_hp_pct: 25
    drops: [swan_down, philosophical_silver]
  - slug: cauda_pavonis
    iconography: ["splendor_solis_pl7", "mutus_liber_pl12"]
    alchemical_meaning: "Iridescent stage between albedo and rubedo"
    hp: 240
    attack: 10
    speed: 4
    size: [64, 80]
    resists_when_displayed: { ALL: 0.5 }
    special: "Iridescent Display reflects player status at 50% strength"
    drops: [peacock_feather, cauda_pavonis_powder]
  - slug: ouroboros
    iconography: ["chrysopoeia_f188v", "codex_marcianus"]
    alchemical_meaning: "Eternal cycle"
    role: arena_perimeter_frame
    hp: 999
    note: "Not fightable — completes via ritual at meeting-point"
  - slug: rebis_hermaphrodite
    iconography: ["rosarium_pl10", "splendor_solis_pl21"]
    alchemical_meaning: "Conjunction completed — Sol+Luna union"
    hp: 600
    attack: 18
    speed: 4
    size: [80, 96]
    resists_sol_side: { BURN: 0.5, TOXIC: 0.5, CHEMICAL_BURN: 0.5 }
    resists_luna_side: { IMPACT: 0.5, CRUSH: 0.5 }
    weak_to: { AQUA_REGIA_then_NIGREDO_BATH: kill }
    states: [bound, freed, attacking_sol, attacking_luna, mortified, glorified]
    drops: [rebis_essence]
    role: final_boss
```
