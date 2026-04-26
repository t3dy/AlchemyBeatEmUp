# Report 07 — Pipeline Integration with Existing Scholarship

**Goal:** Show concretely how the proposed image database and game-asset pipeline (Reports 01–06) ties into the user's existing constellation of scholarly databases and game projects. The point: do not rebuild what is already built.

---

## 1. The constellation as it exists today

| Project | Path | DB | Status | Role in the new pipeline |
|---|---|---|---|---|
| **Claudiens** (Atalanta Fugiens) | `C:\Dev\Claudiens\` | `db/atalanta.db` (13 tables, 51 emblems, 128 dictionary terms × 4 registers, 138 source citations) | Live, deployed | **Source of: emblem images, dictionary registers, source-authority graph, scholarly_refs** |
| **EmeraldTablet** | `C:\Dev\EmeraldTablet\` | `db/emerald_tablet.db` (14 tables, 13 texts, 41 persons, 11 concepts, 15 translations, 19 timeline events) | Live | **Source of: hermetic concept network, person roster, transmission lineage** |
| **Renaissance Magic** | `C:\Dev\renaissance magic\` | `db/renmagic.db` (337 docs, 29 figures, 186 dictionary terms across 11 domains) | Phase A complete | **Source of: terminology taxonomy, figure influence graph, primary text metadata** |
| **Hypnerotomachia Poliphili** | `C:\Dev\hypnerotomachia polyphili\` | `db/hp.db` (674 images, 282 annotations, 11 annotator hands, 65 scholars) | Live | **Source of: 13 alchemical folio annotations, signature/folio map, alchemist annotator analysis** |
| **digby-game** (Knowledge-Driven Sim Compiler) | `C:\Dev\digby-game\` | `data/` JSON manifests | Implemented | **Source of: reagent/recipe schema, Maker-Suite UI, Electron+React+Zustand runtime, alchemy lab UI** |
| **DOGSGAME** | `C:\Dev\DOGSGAME\` | `data/dogsim.db` | Frozen at v1 spec | **Source of: event-bus kernel pattern, behavior-precondition system, deterministic replay** |
| **Laboratories of Europe** | `C:\Dev\roguelike\` | `reference/roguelike_reference.db` | Playable prototype | **Source of: scholarly DB → game JSON pipeline (`build_scholarly_assets.py`), 12-process tree, 22 trade goods** |
| **alchemy_scryfall** | `C:\Dev\alchemy_scryfall\` | JSON cache | Active | **Source of: 120-keyword alchemy taxonomy + 20-role taxonomy** |
| **megabase** | `C:\Dev\megabase\` | `megabase.db` (1.45M prompts, 5,271 conversations) | Live | **Source of: 17 years of design intent for cross-checking** |

---

## 2. The integration map

```
                                   ┌──────────────────────────┐
                                   │   alchemical_images.db   │ ← Report 01
                                   │   (proposed, new)        │
                                   └──────┬───────────────────┘
                                          │
              ┌───────────────────────────┼───────────────────────────────┐
              │                           │                               │
              ▼                           ▼                               ▼
    ┌──────────────────┐         ┌──────────────────┐           ┌──────────────────┐
    │  atalanta.db     │         │ emerald_tablet.db│           │   renmagic.db    │
    │  (Claudiens)     │ ←joins→ │  (EmeraldTablet) │ ←joins→   │ (renaissance     │
    │  51 emblems      │         │  41 persons      │           │  magic)          │
    │  128 terms × 4r  │         │  11 concepts     │           │  186 terms × 11d │
    └──────────────────┘         └──────────────────┘           └──────────────────┘
              │                           │                               │
              └───────────────┬───────────┴───────────────┬───────────────┘
                              │                           │
                              ▼                           ▼
                   ┌──────────────────────┐    ┌──────────────────────┐
                   │  furniture_taxonomy  │    │  cascade_chains      │
                   │  (Report 02)         │    │  (Report 05)         │
                   │  ~50 furniture slugs │    │  18 chains           │
                   └──────────┬───────────┘    └──────────┬───────────┘
                              │                           │
                              ▼                           ▼
                   ┌──────────────────────┐    ┌──────────────────────┐
                   │  materials.db        │    │  body_status_states  │
                   │  (Report 04)         │    │  (Report 06)         │
                   │  12 materials,       │    │  3 body classes,     │
                   │  failure modes       │    │  ~25 statuses        │
                   └──────────┬───────────┘    └──────────┬───────────┘
                              │                           │
                              └───────────┬───────────────┘
                                          ▼
                              ┌──────────────────────┐
                              │  Cascade Engine      │
                              │  (game runtime)      │
                              │  Reuses: digby-game  │
                              │  Reuses: DOGSGAME    │
                              │   event-bus pattern  │
                              └──────────────────────┘
                                          │
                                          ▼
                              ┌──────────────────────┐
                              │  Sprite Output       │
                              │  (Report 03 pipeline)│
                              │  Pixelated assets    │
                              └──────────────────────┘
```

---

## 3. Concrete cross-DB joins

### Join 1: Furniture sprites ← Atalanta emblem images

`atalanta.db.emblems` already has 51 confirmed emblem images (Wikimedia-sourced). Many emblem plates depict lab equipment incidentally (e.g., Atalanta emblem 8's "egg in athanor", emblem 17's "vessel breaking"). Cross-link:

```sql
-- New table in alchemical_images.db
CREATE TABLE images_atalanta_xref (
  image_id              INTEGER REFERENCES images(image_id),
  atalanta_emblem_id    INTEGER,    -- foreign key into atalanta.db.emblems.id
  relation              TEXT CHECK(relation IN ('SAME_IMAGE','VARIANT','SOURCE','BACKGROUND_ONLY'))
);
```

Connect via `ATTACH DATABASE` for joins. Now every Atalanta emblem image is *also* a candidate furniture-sprite source. The pixelation pipeline (Report 03) consumes the same image once and outputs both an emblem display version (for the scholarly site) and a pixel sprite version (for the game).

**One image, two outputs, one pipeline.** This is the recursive trick mentioned at the end of Report 03.

---

### Join 2: Cascade chain authorities ← Bibliography

`atalanta.db.bibliography` and `emerald_tablet.db.bibliography` together hold ~57 scholarly citations including primary sources (Khunrath, Maier, Glauber, Biringuccio, Agricola, Libavius, Paracelsus, etc.). Each `cascade_chain.historical_basis` references one of these. Cross-link:

```sql
CREATE TABLE cascade_chain_evidence (
  chain_id         TEXT REFERENCES cascade_chains(chain_id),
  source_db        TEXT CHECK(source_db IN ('atalanta','emerald_tablet','renmagic')),
  bibliography_id  INTEGER,
  page_ref         TEXT
);
```

Now every cascade chain in the game is **citable**. The "crucible bottom-blowout" cascade points to Biringuccio Bk. 7 + Agricola Bk. 9. This makes the game *teach* the scholarship — the user's stated goal in megabase 2024-09-13:
> *"a learning game surrounding safety in materials"*

---

### Join 3: Status states ← Multi-register dictionary

`atalanta.db.dictionary_terms.registers` (JSON) has 4-register definitions: `material`, `medical`, `spiritual`, `cosmological`. The bodily-effects model (Report 06) explicitly inherits this two-register pattern (`medical_effect`, `alchemical_effect`).

For dictionary terms that are body states (e.g., `Putrefaction`, `Mortification`, `Coagulation`), the registers populate the status-state rows directly:

```sql
INSERT INTO body_status_states (
  status_slug, medical_effect, alchemical_effect, ...
)
SELECT
  slug,
  json_extract(registers, '$.medical'),
  json_extract(registers, '$.spiritual'),
  ...
FROM atalanta_db.dictionary_terms
WHERE category = 'PROCESS' AND json_extract(registers, '$.medical') IS NOT NULL;
```

That single query bootstraps `body_status_states` from existing scholarship. **No new authoring required for the first ~12 statuses.**

---

### Join 4: Bestiary monsters ← Emblem iconography + scholar interpretation

`atalanta.db.emblems` × `atalanta.db.scholarly_refs` (interpretation_type = 'ICONOGRAPHIC') gives the iconographic interpretations of every emblem from the scholar literature. Many of these are bestiary scenes — green lion devouring sun, eagle/lion conjunction, etc.

For each `green_lion` / `red_dragon` / `peacock` / etc. monster (Report 06), the join produces:
- the source emblem image (sprite reference)
- the scholarly interpretation (mechanic justification)
- the cited scholar (citation in-game tooltip / codex)

This is the **codex layer** that the user's existing scholarship gives the game *for free*.

---

## 4. Reuse vs. rebuild — the decision matrix

| Component | Reuse from… | Rebuild? |
|---|---|---|
| Reagent / recipe schema | `digby-game/src/data/schema.ts` | No — extend |
| Maker-Suite editors | `digby-game/src/components/editor/` | Maybe — depends on engine |
| Event-bus kernel | DOGSGAME architectural spec | No — adopt pattern |
| Scholarly DB → JSON export | `roguelike/build_scholarly_assets.py` | No — clone & adapt |
| Multi-register dictionary | `atalanta.db.dictionary_terms` | No — read-through join |
| 51 emblem images | `Claudiens/site/images/emblems/` | No — pixelate in place |
| Hermetic person roster | `emerald_tablet.db.persons` | No — query for NPC names |
| Renaissance terminology (186 terms) | `renmagic.db.dictionary_terms` | No — query for spell names |
| 120-keyword alchemy taxonomy | `alchemy_scryfall/keywords_alchemy.json` | No — read directly |
| Cascade engine | (new) | **Yes — Report 05** |
| Image pixelation pipeline | (new) | **Yes — Report 03** |
| Materials physics layer | (new) | **Yes — Report 04** |
| Body status state model | (new, but bootstrapped from existing) | **Yes, but partial — Report 06** |
| Furniture taxonomy | (new) | **Yes — Report 02** |
| Image database | (new) | **Yes — Report 01** |

**~70% of the work is reuse / cross-DB join.** The new builds are Reports 01–06. That's manageable scope.

---

## 5. The unified data layer

Six SQLite databases, one workflow:

```
db/
├── atalanta.db              (Claudiens)            ← read-only from game
├── emerald_tablet.db        (EmeraldTablet)        ← read-only from game
├── renmagic.db              (renaissance magic)    ← read-only from game
├── hp.db                    (hypnerotomachia)      ← read-only from game
├── alchemical_images.db     (NEW, Report 01)       ← read-write during pipeline
└── beatemup_runtime.db      (NEW, gameplay state)  ← write during play
```

Each scholarly DB is read-only from the game's perspective. The image DB is the *bridge*. The runtime DB is *transient* gameplay state (saves, runs, statuses).

**The scholarship never gets corrupted by the game.** This is the discipline that has held across all the user's projects (provenance, source_method, review_status).

---

## 6. Phase plan

A realistic phasing that respects the existing constellation:

### Phase 0 (now) — Architecture confirmed (these reports)

Output: 8 reports in `docs/reports/beatemup_alchemy/`. **Done.**

### Phase 1 (week 1–2) — Image DB seeded

- Build `alchemical_images.db` schema (Report 01)
- Ingest the existing 51 Atalanta emblem images via cross-link
- Scrape 200 additional images from Wikimedia (Splendor Solis, Mutus Liber, Rosarium)
- Bootstrap `icon_tags` with seed vocabulary
- LLM-vision pass to tag images
- **Acceptance:** 250+ images in DB with category tags, all licensed PD/CC0.

### Phase 2 (week 3) — Pixelation pipeline working

- Implement Report 03 stages 01–04 as scripts
- Build the locked palette
- Pixelate Phase-1 furniture set (10 sprites, Report 02 §3)
- Hand-finish in Aseprite
- **Acceptance:** 10 furniture sprites at 32×48, on locked palette, with destruction frames.

### Phase 3 (week 4–5) — Materials + cascade engine

- Implement materials schema (Report 04)
- Implement cascade engine (Report 05)
- Author 6 cascade chains (C-01–C-04, C-09, C-13)
- **Acceptance:** test scene where kicking the crucible triggers the full cascade including secondary ignitions.

### Phase 4 (week 6–7) — Body states & bestiary

- Implement body_status_states (Report 06) bootstrapped from atalanta dictionary
- Build cure economy connecting to digby-game recipes
- Author 5 monster bodies (one per canonical bestiary slug)
- **Acceptance:** test fight where status effects propagate, cures work, monster opposition rules apply.

### Phase 5 (week 8+) — Engine + content scaling

- Pick engine (Godot recommended for 2D pixel-art beat-em-up; or extend digby-game's React/Electron stack)
- Port runtime to engine
- Scale content: more cascade chains, more sprites, more bestiary
- **Acceptance:** vertical slice of one playable level.

**Total to first vertical slice: ~8 weeks** with the existing scholarship. Without it, this would be a 1–2 year project.

---

## 7. Risks specific to integration

| Risk | Mitigation |
|---|---|
| Cross-DB joins break when scholarly DBs migrate schemas | Use `ATTACH DATABASE`-based joins, document expected columns, add validation script that runs against all 6 DBs |
| Image rights drift (a Wikimedia image gets removed / re-licensed) | Hash + cache locally on first ingest; never depend on remote URL at runtime |
| LLM-vision tagging produces non-canonical tags | CHECK constraint on `category`; tags require explicit insert |
| Game balance changes break narrative fit | Separate `materials.balance_overrides` table — never overwrite physics-derived values, only add scaling factors |
| Engine choice forces sprite re-pixelation | Output PNG + Aseprite source files; PNG is portable |

---

## 8. The composability claim

If this all works, the user has a **modular constellation**:

- Same scholarly DB powers the digital humanities site (Claudiens) AND the beat-em-up.
- Same recipe engine powers the digby-game simulation AND the cure economy.
- Same pixelation pipeline produces emblem display images AND game sprites.
- Same provenance discipline applies across all.

That is the long arc of the user's work. The reports here are the rigging that lets these projects **share data without coupling code**.

---

## 9. What this report does NOT decide

- **Engine selection** (Godot vs. extend-digby-game vs. Phaser vs. Unity) — depends on user's tolerance for re-platforming. Document tradeoffs separately when the decision is being made.
- **Branding / title** of the resulting game.
- **Distribution model** (open source? itch.io? Steam?) — out of scope.
- **Scope reductions if 8 weeks is too long** — easy answer is "ship Phase 2 only as an asset jam," but that's a separate strategic conversation.

---

## 10. The shortest version

The image DB is the bridge. Six existing scholarly DBs feed it. Three existing game projects donate engine patterns. The cascade engine, materials physics, and bodily effects are the new builds. ~70% reuse. ~8 weeks to vertical slice. The scholarship is the moat.
