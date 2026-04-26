# Report 06 — Bodily Effects Model (Human / Monster / Animal)

**Goal:** A structured model of how cascade-engine outputs (Report 05) affect bodies. Three body classes — human, monster, animal — each with their own susceptibility profile, status states, and visual representation.

This report bridges the *historical chemistry* (real burns, real poisonings) with the *alchemical metaphor* (the body as alembic, transmutation as injury) that defines the genre.

---

## 1. Two registers of bodily effect

The user's design lineage consistently treats bodily effects in **two registers simultaneously**:

- **Chemical register** — actual injury: burns, poisoning, asphyxiation. Realistic, citable, lethal.
- **Alchemical register** — symbolic transformation: dismembered king (nigredo), bathed queen (albedo), partial transmutation, color change. Metaphorical, scholarly, recoverable.

The four-register dictionary in `atalanta.db` already contains this duality (`registers.medical` ≠ `registers.spiritual`). The bodily-effects model inherits the same split:

```
status_effect.medical_effect    -- the real chemistry / physiology
status_effect.alchemical_effect -- the iconographic / symbolic state
```

A character hit by molten lead is *both* "burned" (medical) *and* "rubedo-marked" (alchemical). A character who inhales mercury vapor is *both* "mercury-mad" (medical) *and* "argent-touched" (alchemical). The two registers travel together.

---

## 2. The three body classes

### A. Human bodies (the default)

Human bodies are the player, NPC alchemists, apprentices, soldiers, plague doctors. Standard humoral model with eight base states.

**Status states:**

| Status slug | Medical | Alchemical | Visual cue |
|---|---|---|---|
| `healthy` | Baseline | Healthy / unfixed | Normal palette |
| `burned` | 1st-2nd degree burns | "Touched by fire" | Red overlay, blistered skin |
| `chemical_burned` | Vitriol/aqua regia eating flesh | "Solved" | Blackened, smoking edges |
| `fume_sick` | SO₂/As₂O₃/Hg vapor exposure | "Touched by spirits" | Green tint (the user's design lineage explicitly calls for this — green meeples!) |
| `lead_poisoned` | Saturnine — heavy metal accumulation | "Saturnine humour ascendant" | Pallid, dark eye-rings |
| `mercury_mad` | Acute mercury vapor poisoning | "Mercurial fugue" | Tremor animation, scrambled palette |
| `transmuted_partial` | Localized chemical change to body | Albedo / Citrinitas / Rubedo touch | Limb / hair color-swap to silver/gold/red |
| `dead` | Terminal | "Mortified — awaits resurrection" | Sprite as corpse; possibly recoverable |

**The user's existing design notes** (megabase, 2024–2025) specify the color-coding system explicitly:
> *"alchemist tokens will be different colors to reflect different status ailments... inhaling fumes turns them green, being injured by a burn or explosion..."* — 2024-10-12

That's the same model. Carries from board game to beat-em-up unchanged.

---

### B. Monster bodies (alchemical bestiary)

Monsters in this game are **iconographic**, not generic. Each is a stage in the work or a symbolic operation. Their bodily effects are different from humans because monsters *are* the metaphor.

**Five canonical monsters** (all from the historical iconography indexed in `atalanta.db` and the `image_database`):

| Slug | Source iconography | Damage profile | Status states |
|---|---|---|---|
| `green_lion` | Aurora Consurgens; Crowning of Nature | Tanky vs. burn, weak to mercury | `wounded`, `feeding`, `dissolved` (drinks the sun) |
| `red_dragon` | Lambsprinck; Splendor Solis | Resistant to fire, weak to water | `wounded`, `enraged`, `slain` |
| `black_crow` | Splendor Solis pl. 4 | Weak to all damage; flock spawning | `flocking`, `scattered`, `consumed` |
| `white_swan` | Splendor Solis pl. 5; Aurora | Heals with bath; weak to dryness | `bathing`, `wounded`, `flown` |
| `peacock` | Splendor Solis pl. 7 (cauda pavonis) | Status-mirror: reflects player's last status onto attackers | `displayed`, `furled`, `slain` |

Each monster gets its own status taxonomy because they *are* alchemical operations made flesh:

- The green lion *eats the sun* — its bodily damage states are about feeding/dissolution, not burns.
- The white swan *bathes in mercury* — its damage states are wet/dry, not burned/healthy.
- The peacock *displays* — combat with it reflects status effects back at the attacker.

This is the bestiary at its most game-design-rich: the monster's biology IS the mechanic. The fight is a tutorial in the alchemical operation that monster signifies.

---

### C. Animal bodies (auxiliaries, victims, mounts)

Three categories:

| Slug | Role | Damage model |
|---|---|---|
| `lab_dog` / `cat` | Companion / familiar | Like human but smaller HP, immune to status that requires literacy (`mercury_mad` partial — animals don't go "mad" the same way) |
| `caged_bird` (canary) | Sensor | Dies first to fume_sick — early-warning for the player. Historically attested in 18th c. mining; metaphorically apt earlier. |
| `serpent` / `salamander` / `frog` | Reagent-source | Sometimes butchered for ingredients (a mechanic, not a moral comment); status states: `alive`, `harvested`, `regenerating` (salamander) |

Animals are intentionally simpler than humans or monsters. They're scenery / resource / casualty.

---

## 3. Status state schema

```sql
CREATE TABLE body_status_states (
  status_slug         TEXT PRIMARY KEY,
  display_name        TEXT,
  body_class          TEXT CHECK(body_class IN ('HUMAN','MONSTER','ANIMAL','ALL')),
  monster_slug        TEXT,  -- if body_class=MONSTER, restricts to species
  medical_effect      TEXT,  -- chemistry/physiology description
  alchemical_effect   TEXT,  -- symbolic register description
  duration_frames     INTEGER,  -- 0 = permanent until cured
  damage_per_tick     REAL,
  movement_modifier   REAL,    -- 1.0 = normal; 0.5 = half-speed
  attack_modifier     REAL,
  visual_palette_swap TEXT,    -- e.g. 'palette_green_overlay_a'
  visual_animation    TEXT,    -- e.g. 'shake_low_freq', 'tremor', 'sparkle'
  cure_methods        TEXT     -- JSON array, e.g. ["theriac","time_60s","alkahest"]
);
```

Sample row:

```sql
INSERT INTO body_status_states VALUES (
  'fume_sick',
  'Fume-sick',
  'HUMAN',
  NULL,
  'Inhalation of SO2 / As2O3 / Hg vapor; pulmonary irritation, nausea, dizziness',
  'Touched by aery spirits — the patient inhales the soul of the substance',
  900,           -- 15s @ 60fps
  0.05,          -- DOT
  0.7,           -- slowed
  0.85,          -- weaker attacks
  'palette_green_overlay_a',
  'cough_animation',
  '["theriac","fresh_air_60s","milk_drink","panacea"]'
);
```

Note `cure_methods` — every status is *recoverable*, which matters because the user's design lineage emphasizes:
> *"medicines you produce in the lab. Give me 50 prompts for designing this..."* — 2024-10-12

The lab makes the cures. That's the second economy of the game (cures balance hazards). Each cure recipe (in `digby-game`'s `Recipe` schema) targets one or more `body_status_states` slugs.

---

## 4. Damage-type → status mapping

The cascade engine (Report 05) emits damage events with `damage_type` and `status_inflicted`. The body model tells the engine which statuses are *applicable* per body class.

```sql
CREATE TABLE damage_status_map (
  damage_type     TEXT,
  body_class      TEXT,
  monster_slug    TEXT,    -- nullable
  status_inflict  TEXT REFERENCES body_status_states(status_slug),
  probability     REAL DEFAULT 1.0,
  resist_factor   REAL DEFAULT 1.0   -- e.g. red_dragon resists BURN at 0.2
);
```

So `BURN` damage on a `HUMAN` → 100% `burned`; `BURN` on `red_dragon` → 100% `wounded` but with `resist_factor = 0.2` (takes 20% damage); `BURN` on `green_lion` → also reduced; `MERCURY_VAPOR` on `green_lion` → high damage (the lion is a *solar* creature, mercury is *lunar*, they oppose).

The opposition rules are *the alchemy*. They are not arbitrary game balance — they are the operations of the work made into a damage matrix.

---

## 5. The transmutation status (the genre's signature)

`transmuted_partial` deserves its own treatment because it is the bodily effect that makes this game **alchemical** rather than just chemical.

When a body is hit by a transmutation event (rare — typically only from boss attacks, special player rituals, or `C-16` cascade chain), one body region becomes a different material:

```sql
CREATE TABLE transmutation_states (
  body_slug          TEXT,    -- player or NPC
  region             TEXT CHECK(region IN ('HEAD','TORSO','L_ARM','R_ARM','L_LEG','R_LEG','HAIR','EYES')),
  material           TEXT,    -- 'silver', 'gold', 'lead', 'mercury_liquid', 'sulphur_yellow'
  alchemical_stage   TEXT CHECK(alchemical_stage IN ('NIGREDO','ALBEDO','CITRINITAS','RUBEDO')),
  effect_on_combat   TEXT     -- JSON: stat changes, ability unlocks
);
```

A character with a *gold arm* (rubedo, right arm transmuted to gold) has:
- `attack_modifier`: 1.3 (heavy strikes)
- `movement_modifier`: 0.85 (heavier)
- visual: gold palette swap on right arm
- narrative: this character is partway to the work

A character with *mercury hair* (still flowing, never quite there): mobility bonus, but vulnerable to the vapor.

This is a long-tail mechanic — Phase-3 content. But it justifies the entire *alchemical* framing. Without it, this game is just a chemistry-themed beat-em-up.

---

## 6. Sprite implementation

For each character or enemy sprite, the body class + status drives:

1. **Palette swap** — base sprite + `visual_palette_swap` lookup (palettes already defined in Report 03 §3)
2. **Animation overlay** — the `visual_animation` field maps to a separate sprite-animation track (cough, tremor, sparkle, drip)
3. **Particle layer** — for ongoing effects (smoke from burned, drip from chemical_burned, sparkle from transmuted)

This means you don't need 8 burned variants of every sprite. You need ONE sprite + ONE shared "burned" palette swap + ONE shared "burned cough" overlay. The combinatorics collapse.

For transmutation, each `region × material` is its own overlay sprite layer (~8 regions × 5 materials = 40 overlay sprites, but only ~10 are common). Manageable.

---

## 7. Cure economy

If statuses are damage, cures are damage's inverse. The cure economy is what makes this game an *alchemy* game and not just a fighting game with hazards.

```sql
CREATE TABLE cures (
  cure_slug          TEXT PRIMARY KEY,
  display_name       TEXT,
  recipe_id          INTEGER,  -- references digby-game / atalanta recipes
  cures_status       TEXT,     -- can cure this status
  partial_or_full    TEXT CHECK(partial_or_full IN ('PARTIAL','FULL')),
  duration_to_apply  INTEGER,  -- frames to administer
  side_effects       TEXT      -- JSON list of new statuses inflicted
);
```

Sample:
- `theriac` (the universal antidote, real Galenic recipe) → cures `fume_sick`, `lead_poisoned`, `mercury_mad`. Side effect: `drowsy` for 30s.
- `aqua_vitae_drink` → cures `wounded`, partial. Side effect: `intoxicated`.
- `panacea` (Paracelsian) → cures everything. Rare; recipe gated behind plot progression.

Cures connect the bodily-effects model to the user's existing recipe data in `digby-game/src/data/manifest.json`. **Reuse, don't reinvent.**

---

## 8. Difficulty curve via body fragility

A roguelike-style difficulty curve emerges naturally from this model:

- Phase 1 (apprentice levels): only `burned`, `fume_sick` are inflicted. Cures: water, fresh air. Player rarely dies.
- Phase 2 (journeyman): `chemical_burned`, `lead_poisoned` enter rotation. Cures need ingredients found in the level.
- Phase 3 (master): `mercury_mad`, `transmuted_partial`. Cures only via crafted recipes.
- Phase 4 (boss): permanent transmutation states. The fight is to undo what the boss has already done to your body.

The progression in difficulty is also a progression in **ontological seriousness**: from *I have hurt myself* to *I have begun the work upon myself*. This is the alchemical journey, played as a beat-em-up.

---

## 9. What this report does NOT decide

- **Specific cure recipes** — defer to the user's existing recipe schema in `digby-game` and the multi-register dictionary in `atalanta.db`.
- **Whether monsters reuse human status states or get their own** — defaulted to "their own" above, but could collapse for simplicity. Decide before committing sprite work.
- **Permadeath vs. resurrection** — `dead` status is ambiguous in alchemy ("mortification awaits resurrection"). Can be a resurrection mechanic or a hard fail. Roguelike convention: hard fail on first run, resurrection mechanics unlock with progression.
- **Character creation / customization** — out of scope for this asset-pipeline report.

---

## 10. The compressed version

Three body classes (human, monster, animal). Two registers per status (medical + alchemical). Statuses are recoverable through cures the player crafts. Transmutation is the rare, signature, region-specific mechanic that makes this game *alchemical* rather than chemical. The bestiary monsters are operations made flesh — the green lion *is* the dissolution stage.

The user's design has been carrying this dual register since 2024 (and the color-coded meeple system since 2014). This report formalizes it.
