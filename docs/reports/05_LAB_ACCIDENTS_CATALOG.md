# Report 05 — Lab Accidents Catalog & Cascade Engine

**Goal:** A historically grounded catalog of alchemical lab accidents, expressed as cascade chains the engine can fire. This is the gameplay layer that sits on top of the materials physics (Report 04) and produces the bodily effects (Report 06).

---

## 1. The cascade is the fundamental unit

A *lab accident* in this design is not a single event — it is a **chain of interacting failures** propagating through the lab. The user's design lineage (megabase, 2009→2026) consistently emphasizes this:

> *"a crack in a crucible sprays molten lead everywhere, cracking the alembic which boils over"* — 2025-01-03
> *"Cascading lab disasters which leaks steam or molten metals causing cascading disasters in the larger lab"* — 2024-10-25
> *"crack in a crucible cracking the alembic which boils over"* — recurring across 5+ conversations

The cascade is not a flourish; it's the central mechanic. Therefore the data model must represent **chains**, not just events.

---

## 2. Cascade chain schema

```sql
CREATE TABLE cascade_chains (
  chain_id          TEXT PRIMARY KEY,
  display_name      TEXT,
  historical_basis  TEXT,        -- citation
  trigger           TEXT,        -- e.g. 'crucible:BOTTOM_BLOWOUT'
  steps_json        TEXT NOT NULL  -- JSON array, see below
);

-- Each step references a failure_mode (Report 04) plus targeting/timing
-- {
--   "step": 0,
--   "delay_frames": 0,
--   "subject": "crucible",
--   "failure_mode": "BOTTOM_BLOWOUT",
--   "spawn_radius_px": 96,
--   "may_trigger_in_radius": ["alembic:THERMAL_SHATTER","wood_oak:IGNITION"]
-- }
```

The cascade engine, on each frame, walks the active chains: when a step's `delay_frames` has elapsed, fire the failure mode; check radius for objects matching `may_trigger_in_radius`; for each match, push a new chain step onto the stack.

This is exactly the **event-bus pattern** the user already designed in DOGSGAME (`/c/Dev/DOGSGAME/CEAUDIT.md` — pure kernel + event bus + pluggable renderers). The cascade engine is that pattern with a typed event taxonomy.

---

## 3. The 18 canonical accidents

Every alchemy lab accident in the historical record reduces to one of these archetypes. They are the seed `cascade_chains` table.

### A. Thermal accidents

| Chain ID | Name | Historical basis |
|---|---|---|
| `C-01-CRUCIBLE-MELT-BREAKTHROUGH` | Crucible bottom-blowout | Biringuccio *De la Pirotechnia* (1540), Bk. 7; Agricola *De Re Metallica* (1556) Bk. 9. Common in cupellation. |
| `C-02-ALEMBIC-THERMAL-SHATTER` | Alembic thermal shatter | Libavius *Alchymia* (1606) — explicitly warns against cold drafts on hot stills. |
| `C-03-RETORT-OVERFLOW` | Retort overflow during distillation | Pseudo-Geber on distillation; Khunrath. |
| `C-04-OIL-FIRE` | Oil-bath ignition | Standard pre-modern hazard; documented in Glauber. |
| `C-05-FURNACE-COLLAPSE` | Furnace structural collapse | Multiple accident records in Saxon mining archives (Agricola). |

### B. Pressure accidents

| Chain ID | Name | Historical basis |
|---|---|---|
| `C-06-PELICAN-OVERPRESSURE` | Sealed pelican overpressure | Khunrath warns against sealed cohobation without vent. |
| `C-07-AQUAFORTIS-RUNAWAY` | Aqua fortis (nitric) runaway reaction | Glauber *De Salis Origine* documents nitre+vitriol exotherms. |
| `C-08-FERMENTATION-BURST` | Fermentation vessel burst | Common; cellars described in Paracelsus. |

### C. Chemical accidents

| Chain ID | Name | Historical basis |
|---|---|---|
| `C-09-VITRIOL-SPLASH` | Vitriol (sulfuric acid) splash | Heinrich Khunrath's brother (the user's prompt mentioned this!) — vitriol trade hazards. **Megabase 2026-02-19**. |
| `C-10-AQUA-REGIA-DISSOLVE` | Aqua regia accidental contact | Geber → Razi → Western corpus. |
| `C-11-ANTIMONY-VOMIT-CASCADE` | Antimony emetic cascade | Basil Valentine *Triumphal Chariot of Antimony* (1604) — accidental ingestion / inhalation. |
| `C-12-LEAD-POISONING-SLOW` | Cumulative lead exposure | Documented in Renaissance painter/alchemist mortality records. |

### D. Vapor / inhalation accidents

| Chain ID | Name | Historical basis |
|---|---|---|
| `C-13-MERCURY-VAPOR-LEAK` | Mercury vapor accumulation | Almadén mine records; "mad as a hatter" precedent. |
| `C-14-SULPHUR-FUMES` | Sulphur dioxide cloud | Roasting sulfide ores — documented in Agricola. |
| `C-15-ARSENIC-FUMES` | Arsenic / orpiment fumes | Standard pre-modern chemistry hazard. |

### E. Magical / transmutation accidents (genre-specific)

| Chain ID | Name | Source |
|---|---|---|
| `C-16-PARTIAL-TRANSMUTATION` | Subject partially transmuted (limb→gold, hair→silver, etc.) | Trope from Splendor Solis, Atalanta plates 33–43, Mutus Liber. |
| `C-17-HOMUNCULUS-ESCAPE` | Homunculus / Rebis breaks containment | Paracelsus *De Natura Rerum*; Mary Shelley descendant. |
| `C-18-DEMONIC-MANIFESTATION` | Goetic / spirit summoning side-effect | Khunrath; Della Porta; Faust legend. |

**Total: 18 chains.** Phase-1 ships maybe 6–8 of these (the most visually striking and least technically demanding). Full set is the long-tail content roadmap.

---

## 4. Walked example: `C-01-CRUCIBLE-MELT-BREAKTHROUGH`

```json
{
  "chain_id": "C-01-CRUCIBLE-MELT-BREAKTHROUGH",
  "display_name": "Crucible Bottom-Blowout",
  "historical_basis": "Biringuccio De la Pirotechnia (1540) Bk. 7; Agricola De Re Metallica Bk. 9",
  "trigger": "crucible heated past thermal_fatigue threshold OR struck while hot",
  "steps": [
    {
      "step": 0, "delay_frames": 0,
      "subject": "crucible", "failure_mode": "RADIAL_CRACK",
      "spawn_radius_px": 0,
      "may_trigger_in_radius": []
    },
    {
      "step": 1, "delay_frames": 30,
      "subject": "crucible", "failure_mode": "BOTTOM_BLOWOUT",
      "spawn_radius_px": 96,
      "may_trigger_in_radius": [
        "wood_oak:IGNITION",
        "parchment_paper:IGNITION",
        "cloth_linen:IGNITION",
        "alembic:THERMAL_SHATTER (if temp delta > 80)",
        "ceramic_slipware:THERMAL_CRACK"
      ],
      "spawns_effect": "molten_lead_pool"
    },
    {
      "step": 2, "delay_frames": 60,
      "subject": "molten_lead_pool", "failure_mode": "ONGOING_BURN_TOXIC",
      "duration_frames": 600,
      "may_trigger_in_radius": [
        "alembic:THERMAL_SHATTER (within radius)",
        "wood_oak:IGNITION (within radius)"
      ]
    }
  ]
}
```

Three steps, one trigger, runs over ~10 seconds, can ignite four secondary chains. **This is the experience the user has been describing for 17 years.**

---

## 5. Trigger sources

How does a chain start? Five categories of trigger:

1. **Player action** — kicking opponent into furniture (`KICK→IMPACT`), throwing reagent (`THROW→CHEMICAL`), missed strike (`AOE_MISS`)
2. **Enemy action** — same four, applied to player or environment
3. **Time** — chrono-based, especially during alchemical "rituals" the player initiates (e.g., "complete the Albedo phase by holding ground for 30s; mercury vapor accumulates throughout")
4. **Chained trigger** — earlier chain step ignites this one (the cascade in cascade)
5. **Player choice** — at scripted moments, "do you light the bellows?" → if yes, may trigger `C-04`

The cascade engine's main loop is just "tick each active chain, check its `may_trigger_in_radius` against current world state, push new chains."

---

## 6. The "fail fast" connection (megabase 2025-04-20)

> *"Back on my game design bs and thinking about the Alchemy lab disaster board game concept as a roguelike after watching pirate software talk about the 'fail fast' concept when asked about Belatro"*
> — SMS to Brian Ruff

The cascade catalog is the **fail-fast engine** in disguise. Each run, accidents trigger fast and visibly — players learn the cascade structure by watching it play out. Death (or injury) is informative, not punishing. This aligns with both the roguelike framing the user circled in 2025 and the beat-em-up framing in the current conversation.

A run of the beat-em-up looks like:

1. Player enters lab arena (background drawn from a real alchemical illustration — see Report 03 §10)
2. Enemies spawn; combat begins
3. Player's strikes interact with furniture (Reports 02 + 04)
4. Cascade chains fire (this report)
5. Bodily effects accumulate (Report 06)
6. Player either:
   - Routes hazards onto enemies, *weaponizing* the lab → win
   - Gets cooked, vitriol-burned, or fume-poisoned by their own carelessness → loss

That last bullet is the entire 17-year design statement. The lab is not a level. The lab is the boss.

---

## 7. Authorship pattern: extracting cascades from primary sources

Phase-2 work — adding new cascade chains over time — needs a repeatable extraction pattern:

1. Pick a primary source from `bibliography` (atalanta.db / emerald_tablet.db) — e.g., Khunrath, Glauber, Biringuccio.
2. Grep / read for accident descriptions (the user's existing skill, applied to the corpus already digitized).
3. Identify the trigger, the failure modes, the secondary effects.
4. Author one `cascade_chains` row.
5. Cite the page in `historical_basis`.

This is exactly the corpus-reading pattern documented in `CLAUDE.md` for Claudiens. The cascade authoring is the same workflow as emblem analysis — different output schema, same discipline.

---

## 8. Difficulty / rarity ramping

Not every chain fires every run. Roguelike-style:

```sql
ALTER TABLE cascade_chains ADD COLUMN level_min INTEGER DEFAULT 1;
ALTER TABLE cascade_chains ADD COLUMN level_max INTEGER DEFAULT 99;
ALTER TABLE cascade_chains ADD COLUMN rarity REAL DEFAULT 1.0;
```

Phase-1 floor: only `C-01`, `C-02`, `C-03`, `C-13` (the basic four). Phase-3 floor: introduces `C-09 Vitriol Splash` and `C-16 Partial Transmutation` for boss fights. Phase-5 (final): all 18 in rotation.

---

## 9. Connection to the multi-register dictionary

The user's `atalanta.db.dictionary_terms` has 4-register definitions for terms like `Coniunctio Oppositorum`, `Nigredo`, `Putrefaction`. These aren't only flavor text — they map to **cascade chain themes**:

| Dictionary term | Cascade chain natural fit |
|---|---|
| Nigredo / Putrefaction | `C-13 Mercury Vapor` (rotting / blackness) |
| Albedo | `C-16 Partial Transmutation → silver` |
| Citrinitas | `C-04 Oil Fire` (yellow flame) |
| Rubedo | `C-01 Crucible Lead Spray` (red-hot) |
| Coniunctio | `C-17 Homunculus Escape` (union → independent being) |
| Calcination | Furnace runaway sub-chain |

**Each level of the beat-em-up can be themed to one alchemical stage**, and the cascade chains active in that level are filtered by stage. This binds gameplay to the scholarship without being didactic.

---

## 10. What this report does NOT decide

- Specific HP / damage numbers — Report 04 baseline; tune by playtest.
- Visual effects (shader / particle counts) — that's an engine concern.
- Story / narrative justification for cascades — handled by the player's character (medieval apprentice? Court alchemist? Disgraced Paracelsian?) which is genre-design out of scope.
- Number of cascade chains active concurrently — engine performance bound; usually 3–5 chains is plenty for visual chaos.

---

## 11. The shortest version

Eighteen historically attested accidents. Each is a typed chain. Chains can ignite chains. Lab is the boss. Player wins by understanding the cascade structure, not by flat damage scaling. This is what the user has wanted since 2009 and now has the scholarly substrate to build.
