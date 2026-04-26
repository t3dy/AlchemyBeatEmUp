# Report 01 — Alchemical Image Database Plan

**Goal:** Build a queryable SQLite database of historical alchemical illustrations (ancient → early modern) curated for game-asset extraction. Each image carries provenance, iconographic tags, material/equipment tags, and links to the user's existing scholarship (atalanta.db, emerald_tablet.db, renmagic.db, hp.db).

---

## 1. Sources (in priority order)

### Tier 1 — Public-domain digitizations (use freely)

| Source | What's there | URL pattern | License |
|---|---|---|---|
| **Wikimedia Commons** | Atalanta Fugiens (51 plates, all 51 already in Claudiens), Splendor Solis (22 plates), Mutus Liber (15 plates), Rosarium Philosophorum (~20 woodcuts), Khunrath Amphitheatrum (4 main plates), Pretiosissimum Donum Dei | `commons.wikimedia.org/wiki/Category:Alchemy_in_art` | PD-old / CC0 |
| **Internet Archive** | Bonus Ferrarensis, Theatrum Chemicum vols., Musaeum Hermeticum, Khunrath, Maier *Symbola Aureae Mensae*, Libavius *Alchymia* (1606) — plates + page scans | `archive.org/details/<id>` | PD |
| **BnF Gallica** | French manuscripts including Flamel attributions, MS Français 14765 (Aurora Consurgens), de Limbourg illuminations | `gallica.bnf.fr/ark:/12148/...` | PD France |
| **BSB Digitale Sammlungen** | German alchemical MSS, Khunrath, Splendor Solis copies | `daten.digitale-sammlungen.de` | PD |
| **Wellcome Collection** | ~3,000 alchemy/chemistry images, woodcuts, allegorical engravings, lab interior scenes | `wellcomecollection.org/collections` | CC0 (most) |
| **British Library Public Domain** | Ripley scrolls (rolls), Crowning of Nature MSS, Sloane MS series | `bl.uk/manuscripts` | PD |
| **Glasgow Ferguson Collection (digital)** | Strong holdings on early modern alchemical books | `digital.library.gla.ac.uk` | PD (most) |

### Tier 2 — Reference only (do NOT ship in game assets)

| Source | Why not | Use for |
|---|---|---|
| **Furnace & Fugue** (UVA Press) | CC BY-NC-ND | Iconographic research, identification, scholarly comparanda |
| **Getty / Met museum images** | Mostly PD imagery, but check rights per item | Side-by-side comparison, citation |

### Tier 3 — Generate (AI-assisted, marked)

For asset gaps not covered by historical sources — especially status-ailment portraits, monster bodies, and combat poses — AI-generated images conditioned on historical references. Always tagged `source_method='AI_GEN'` with the reference-image hash in metadata.

---

## 2. Database schema

Sister DB to `atalanta.db`. Lives at `db/alchemical_images.db` (proposed).

```sql
-- Source manuscripts / printed books
CREATE TABLE source_works (
  work_id           INTEGER PRIMARY KEY,
  short_title       TEXT NOT NULL,    -- e.g. 'Splendor Solis'
  full_title        TEXT,
  author            TEXT,             -- 'Salomon Trismosin (attr.)'
  date_composed     TEXT,             -- '1532-1535' (ISO range OK)
  date_printed      TEXT,
  language          TEXT,             -- 'Latin', 'German', 'Arabic'
  region            TEXT,             -- 'Augsburg', 'Lyon', 'Cairo'
  work_type         TEXT CHECK(work_type IN ('MANUSCRIPT','PRINTED_BOOK','BROADSIDE','SCROLL','PAINTING','EMBLEM_BOOK')),
  external_id       TEXT,             -- Atalanta_Fugiens / Splendor_Solis / Rosarium_1550
  af_emblem_book    INTEGER DEFAULT 0 -- 1 if emblem book (lots of these)
);

-- Individual images
CREATE TABLE images (
  image_id          INTEGER PRIMARY KEY,
  work_id           INTEGER REFERENCES source_works(work_id),
  folio             TEXT,             -- '12r', 'Plate VII', 'p. 234'
  caption_original  TEXT,             -- as printed/written
  caption_translation TEXT,
  scene_summary     TEXT,             -- 1-3 sentence visual description
  master_path       TEXT NOT NULL,    -- path to high-res original
  web_path          TEXT,             -- path to web-display version
  pixel_path        TEXT,             -- path to pixelated game version (filled by Pipeline 03)
  width_px          INTEGER,
  height_px         INTEGER,
  license           TEXT NOT NULL,    -- 'PD-old','CC0','CC-BY-4.0','AI_GEN'
  source_url        TEXT,
  retrieved_at      TEXT,
  source_method     TEXT CHECK(source_method IN ('SCAN_WIKIMEDIA','SCAN_ARCHIVE','SCAN_GALLICA','SCAN_BSB','SCAN_WELLCOME','SCAN_BL','AI_GEN','COMPOSITE')),
  review_status     TEXT CHECK(review_status IN ('DRAFT','REVIEWED','VERIFIED'))
);

-- Iconographic tags (controlled vocabulary)
CREATE TABLE icon_tags (
  tag_id            INTEGER PRIMARY KEY,
  tag_slug          TEXT UNIQUE,
  category          TEXT CHECK(category IN ('FURNITURE','PROCESS','SUBSTANCE','FIGURE','ACCIDENT','BODY_STATE','SCENERY','TOOL','VESSEL','HEAT_SOURCE','MONSTER')),
  display_label     TEXT,
  description       TEXT
);

CREATE TABLE image_tags (
  image_id          INTEGER REFERENCES images(image_id),
  tag_id            INTEGER REFERENCES icon_tags(tag_id),
  confidence        TEXT CHECK(confidence IN ('HIGH','MEDIUM','LOW')),
  PRIMARY KEY (image_id, tag_id)
);

-- Cross-links to other DBs (so we can join against existing scholarship)
CREATE TABLE image_emblem_xrefs (
  image_id          INTEGER REFERENCES images(image_id),
  external_db       TEXT CHECK(external_db IN ('atalanta','emerald_tablet','renmagic','hp')),
  external_id       TEXT,             -- e.g. atalanta.emblems.id
  relation          TEXT CHECK(relation IN ('SAME_IMAGE','VARIANT','SOURCE','PARODY','REUSE'))
);

-- Damage / mechanic annotations (filled by Reports 04-05)
CREATE TABLE image_mechanics (
  image_id          INTEGER REFERENCES images(image_id),
  mechanic_id       TEXT,             -- references mechanics taxonomy from Report 05
  role              TEXT CHECK(role IN ('PRIMARY_OBJECT','BACKGROUND','ACCIDENT_SCENE','BODY_STATE_REF'))
);
```

---

## 3. Curation pipeline

```
                     +----------------------+
SCRAPE (deterministic) -> [staging/raw_images/<source>/]
                     +----------------------+
                                 |
                         classify_source.py     <-- detect manuscript by EXIF, URL pattern, OCR header
                                 |
                                 v
                     +----------------------+
                     [staging/classified/]
                     +----------------------+
                                 |
                         tag_iconography.py     <-- LLM-vision pass over each image,
                                 |                  controlled vocab from icon_tags
                                 v
                     +----------------------+
                     [staging/tagged/]
                     +----------------------+
                                 |
                         load_to_db.py          <-- inserts to source_works, images,
                                 |                  image_tags with provenance
                                 v
                          db/alchemical_images.db
                                 |
                         link_to_scholarship.py <-- joins against atalanta.db etc.
                                 |
                                 v
                     image_emblem_xrefs populated
                                 |
                         (Report 03: pixelation)
                                 v
                     image.pixel_path populated
```

Concrete script names (mirror the Claudiens/EmeraldTablet pipeline conventions):

```
scripts/
├── 01_scrape_wikimedia.py
├── 02_scrape_internet_archive.py
├── 03_scrape_gallica.py
├── 04_classify_source.py
├── 05_tag_iconography_vision.py
├── 06_load_to_db.py
├── 07_link_to_atalanta.py
├── 08_link_to_emerald_tablet.py
├── 09_pixelate_batch.py        # see Report 03
└── 10_validate.py
```

All idempotent (`INSERT OR IGNORE`, hash-keyed). Every script writes to `staging/` and only `06_load_to_db.py` mutates the DB.

---

## 4. Initial corpus targets (week-1 ingest)

Modest goal: **300–500 images across 12 source works.** Enough to build the asset library for Phase-1 furniture (Report 02) and validate the pipeline.

| Work | # images target | Why |
|---|---|---|
| Atalanta Fugiens (1618) | 51 | Already sourced — re-use from Claudiens |
| Splendor Solis | 22 | Iconic full-page allegories, color, lab scenes |
| Rosarium Philosophorum (1550) | 20 | Process iconography (king/queen, bath, conjunction) |
| Mutus Liber (1677) | 15 | All visual, all lab process — best teaching set |
| Khunrath Amphitheatrum (1595) | 4 | Lab interior centerpiece (the foldout) |
| Aurora Consurgens (15th c.) | 38 | Folio paintings, body states, monsters |
| Crowning of Nature (~1550) | 67 | One of the most complete process sequences |
| Ripley Scrolls | 30 | Long-format, narrative cascade (good for combat backgrounds) |
| Maier *Symbola Aureae Mensae* (1617) | 12 | Twelve nations / authorities (good for rival NPCs) |
| Lambsprinck *De Lapide Philosophico* (1599) | 15 | Beasts (lion, eagle, dragon) — bestiary seeds |
| Geber pseudo-MSS | 10 | Equipment diagrams (proto-engineering drawings) |
| Libavius *Alchymia* (1606) | 30 | Equipment diagrams in detail (the canonical instrument plates) |

**Total: ~314 images, achievable in 1–2 weeks of pipeline work.**

---

## 5. Iconographic tag vocabulary (seed)

Bootstrap `icon_tags` with these categories. Expand as classification reveals gaps.

- **FURNITURE** (~30 tags): athanor, alembic, retort, crucible, cucurbit, pelican, aludel, mortar_pestle, balance, bellows, descensory, water_bath, reverberatory_furnace, fume_hood, workbench, shelves, books_pile, stool, chimney, etc.
- **PROCESS** (~12 tags): nigredo, albedo, citrinitas, rubedo, calcination, dissolution, separation, conjunction, putrefaction, fermentation, distillation, coagulation
- **SUBSTANCE** (~17 tags): mercurius, sulphur, sal, prima_materia, aqua_vitae, vitriol, antimony, lead, mercury_metal, philosophical_sulphur, etc. (mirror atalanta.dictionary_terms.SUBSTANCE)
- **FIGURE** (~25 tags): alchemist, apprentice, Hermes, sol, luna, king, queen, hermaphrodite, dragon, lion, eagle, peacock, raven, child, etc.
- **ACCIDENT** (~12 tags): explosion, fire, vapor_cloud, spill, shatter, overflow, vessel_burst, etc. (links to Report 05)
- **BODY_STATE** (~10 tags): healthy, fume_sick, burned, transmuted, dead, dismembered, etc. (links to Report 06)
- **MONSTER** (~15 tags): green_lion, red_dragon, black_crow, white_swan, ouroboros, basilisk, salamander, hermaphrodite_rebis, etc.

---

## 6. Provenance discipline (non-negotiable)

Every row in `images` MUST have:
- `license` populated and verified
- `source_url` to the original digitization
- `source_method` distinguishing scan vs. AI-gen vs. composite
- `review_status` starting at DRAFT, raised to REVIEWED after vision-tagging review, VERIFIED only after human curation

Same model as `atalanta.db` and `emerald_tablet.db`. The user has a hard rule (memory: `feedback_dictionary_registers.md`, `project_atalanta_state.md`) that AI-generated content is explicitly marked.

---

## 7. Risks and mitigations

| Risk | Mitigation |
|---|---|
| OCR / metadata wrong — wrong manuscript attributed | Always store `source_url`; validate against existing scholarship in atalanta.db / emerald_tablet.db when linking |
| Duplicate images across sources (same plate, different scans) | Perceptual hash (`pHash`) on every image; deduplicate but keep all source URLs |
| Tag drift (LLM vision adds non-canonical tags) | Strict CHECK constraint on `category`; new `tag_slug` requires explicit insert |
| Copyright accidents (assuming PD when it isn't) | License field is required; default `'UNKNOWN'`; never ship `'UNKNOWN'` to game build |

---

## 8. What this report does NOT decide

- **Storage format** for high-res master images (PNG vs. WebP vs. TIFF) — defer to Pipeline Report 03
- **Tag taxonomy expansion** beyond the seed list — emerges from data, don't pre-design
- **Whether to host master images in git or external storage** — depends on size budget; ~500 images at ~2MB each = 1GB, marginal for git but worth considering LFS

Resolve these in implementation, not in planning.
