# Asset 02 — Source Works (Image Database Ingest Targets)

**Purpose:** Catalog of historical alchemical manuscripts and printed books to ingest into `alchemical_images.db`. Each entry has the metadata, the URL pattern, the image-target count, and the licensing status.

**Phase-1 corpus target:** 314 images across 12 works.
**Total long-tail target:** ~600 images across 15+ works.

---

## Catalog

### 1. Atalanta Fugiens — Michael Maier (1618)

- **slug:** `atalanta_fugiens`
- **author:** Michael Maier
- **date_printed:** 1618
- **language:** Latin (with German fugues)
- **region:** Oppenheim
- **work_type:** EMBLEM_BOOK
- **license:** PD-old
- **target image count:** 51 (50 emblems + frontispiece)
- **status:** ALREADY SOURCED — see `Claudiens/site/images/emblems/`
- **primary_url:** `commons.wikimedia.org/wiki/Category:Atalanta_Fugiens`
- **xref:** atalanta.db.emblems (all 51)
- **notes:** This is THE anchor work. Already pixelated / displayable at scale via existing Claudiens infrastructure.

### 2. Splendor Solis — attr. Salomon Trismosin (c. 1532–1582)

- **slug:** `splendor_solis`
- **author:** Salomon Trismosin (attr.)
- **date_composed:** c. 1532
- **date_printed:** 1582 (printed editions; many illuminated MS copies)
- **language:** German
- **region:** Augsburg
- **work_type:** MANUSCRIPT (multiple illuminated copies; BL Harley 3469 is canonical)
- **license:** PD-old
- **target image count:** 22 (full-page allegorical plates)
- **primary_url:** `bl.uk/manuscripts/Viewer.aspx?ref=harley_ms_3469`
- **secondary_url:** `commons.wikimedia.org/wiki/Splendor_Solis`
- **notes:** Full-color illuminations; the visual peak of the alchemical tradition. Plates 1–22 cover frontispiece, alchemist portraits, and the seven flasks (one per process stage). Plate 4 (black crow), plate 5 (white swan), plate 7 (peacock) seed the bestiary directly.

### 3. Mutus Liber — Altus / Jacob Saulat (1677)

- **slug:** `mutus_liber`
- **author:** "Altus" (likely Jacob Saulat)
- **date_printed:** 1677
- **language:** none (silent — image-only)
- **region:** La Rochelle
- **work_type:** PRINTED_BOOK
- **license:** PD-old
- **target image count:** 15 (all plates)
- **primary_url:** `commons.wikimedia.org/wiki/Category:Mutus_Liber`
- **notes:** EVERY plate shows lab process with full equipment. Optimal sprite-source for Phase-1 furniture. Pl. 4 has bellows + furnace; pl. 6 has alembic + retort + crucible; pl. 11 has full lab interior.

### 4. Rosarium Philosophorum (1550, in *De Alchimia Opuscula*)

- **slug:** `rosarium_philosophorum`
- **author:** anonymous (compiled by Cyriacus Jacobus, Frankfurt 1550)
- **date_printed:** 1550
- **language:** Latin
- **region:** Frankfurt
- **work_type:** PRINTED_BOOK
- **license:** PD-old
- **target image count:** 20 (process woodcuts: king/queen, conjunction, bath, etc.)
- **primary_url:** `commons.wikimedia.org/wiki/Category:Rosarium_philosophorum`
- **xref:** atalanta.db.source_authorities ('Rosarium Philosophorum')
- **notes:** The canonical process sequence. Each woodcut maps to a stage. Foundational for the bath / conjunction / hermaphrodite imagery used by every later alchemist.

### 5. Aurora Consurgens (15th c., MS Zürich Rhenovacensis 172)

- **slug:** `aurora_consurgens`
- **author:** anonymous (attr. pseudo-Aquinas)
- **date_composed:** mid-15th c.
- **language:** Latin
- **region:** Germany
- **work_type:** MANUSCRIPT
- **license:** PD-old (Zentralbibliothek Zürich digitization)
- **target image count:** 38 (folio paintings — bodies, beasts, alembic scenes)
- **primary_url:** `e-codices.unifr.ch/en/list/one/zbz/Rh0172`
- **notes:** Body-state and bestiary heavy. Green lion, dragon, hermaphrodite. Strongly stylized — pixelates well. MS folio nature means each image needs careful subject isolation (Pipeline 03 stage 02).

### 6. Crowning of Nature (16th c., several MS copies)

- **slug:** `crowning_of_nature`
- **author:** anonymous
- **date_composed:** c. 1550
- **language:** Latin / vernacular
- **region:** England / Continental
- **work_type:** MANUSCRIPT
- **license:** PD-old
- **target image count:** 67 (one of the most complete process-stage sequences in any alchemical work)
- **primary_url:** `getty.edu/art/collection` (Getty has a copy) — also Yale Mellon collection
- **notes:** Long sequence makes it ideal for cascade-chain visualization. Pl. 1–67 walk the entire opus from prima materia to philosophical stone.

### 7. Khunrath, Amphitheatrum Sapientiae Aeternae (1595, expanded 1609)

- **slug:** `khunrath_amphitheatrum`
- **author:** Heinrich Khunrath
- **date_printed:** 1595 (1st), 1609 (2nd, expanded)
- **language:** Latin / German
- **region:** Hanau
- **work_type:** PRINTED_BOOK
- **license:** PD-old
- **target image count:** 4 (the 4 large engraved foldout plates — esp. the lab interior)
- **primary_url:** `commons.wikimedia.org/wiki/Category:Heinrich_Khunrath`
- **notes:** **THE** lab interior plate. If you only had one image of an early-modern alchemy lab, this is it. Centerpiece of the visual reference set for the workspace background. **Khunrath's brother was in the vitriol trade — directly relevant to cascade C-09 vitriol_splash.**

### 8. Maier, Symbola Aureae Mensae (1617)

- **slug:** `symbola_aureae_mensae`
- **author:** Michael Maier (same as Atalanta)
- **date_printed:** 1617
- **language:** Latin
- **region:** Frankfurt
- **work_type:** PRINTED_BOOK (with engraved portraits)
- **license:** PD-old
- **target image count:** 12 (twelve nations of philosophers — engraved portraits)
- **primary_url:** `archive.org/details/symbolaaureaemen00maie`
- **notes:** 12 engraved portraits of historical alchemists from twelve nations. Direct seeds for rival NPC sprites (boss-class enemies), each with their own historical-iconographic visual identity.

### 9. Lambsprinck, De Lapide Philosophico (1599, in Musaeum Hermeticum 1625)

- **slug:** `lambsprinck`
- **author:** Lambsprinck (likely pseudonym)
- **date_printed:** 1599 (orig.); 1625 (Musaeum Hermeticum reprint with iconic plates)
- **language:** Latin / German
- **region:** Frankfurt
- **work_type:** PRINTED_BOOK
- **license:** PD-old
- **target image count:** 15 (figurae — beasts in alchemical operations)
- **primary_url:** `commons.wikimedia.org/wiki/Category:Lambsprinck`
- **notes:** Bestiary heavy. Pl. 4 has the red dragon + crow + lion in single frame. Direct seed for monster sprites.

### 10. Pseudo-Geber, Summa Perfectionis (printed editions 1525+)

- **slug:** `geber_summa`
- **author:** Pseudo-Geber (Latin author writing under name of Jabir ibn Hayyan)
- **date_printed:** 1525 (first printing in *De alchemia* compilation)
- **language:** Latin (orig. likely 13th c. Latin author)
- **region:** Latin West (claimed Arabic origin)
- **work_type:** PRINTED_BOOK
- **license:** PD-old
- **target image count:** 10 (equipment diagrams — descensory, sublimation pots, alembics)
- **primary_url:** Various; archive.org has multiple printed editions
- **notes:** Proto-engineering equipment diagrams. Less art, more schematic. Excellent for *clean* equipment sprites.

### 11. Libavius, Alchymia (1606)

- **slug:** `libavius_alchymia`
- **author:** Andreas Libavius
- **date_printed:** 1606
- **language:** Latin
- **region:** Frankfurt
- **work_type:** PRINTED_BOOK (with extensive engraved equipment plates)
- **license:** PD-old
- **target image count:** 30 (the canonical instrument plates of early-modern chymistry)
- **primary_url:** `archive.org/details/alchymiaandreael00liba`
- **notes:** **THE** instrument reference. If a furniture sprite needs a clean schematic source rather than an allegorical scene, find it in Libavius. Includes furnaces, balance-stands, distillation trains, glassware sets.

### 12. Biringuccio, De la Pirotechnia (1540)

- **slug:** `biringuccio_pirotechnia`
- **author:** Vannoccio Biringuccio
- **date_printed:** 1540
- **language:** Italian
- **region:** Venice
- **work_type:** PRINTED_BOOK (woodcut diagrams)
- **license:** PD-old
- **target image count:** 18 (furnaces, casting, smelting)
- **primary_url:** `archive.org/details/delapirotechnia00biri`
- **notes:** Cited in cascade `C-01` (crucible bottom-blowout). The metallurgical-side-of-alchemy reference. Bk. 7 covers crucibles specifically.

### 13. Agricola, De Re Metallica (1556)

- **slug:** `agricola_de_re_metallica`
- **author:** Georgius Agricola
- **date_printed:** 1556 (Latin); 1557 (German)
- **language:** Latin (also German)
- **region:** Basel
- **work_type:** PRINTED_BOOK (extensive woodcut plates)
- **license:** PD-old
- **target image count:** 30 (mining, smelting, assaying — many lab-adjacent)
- **primary_url:** `commons.wikimedia.org/wiki/Category:De_re_metallica`
- **notes:** Saxon mining manual but documents accident archetypes (`C-05` furnace collapse cited from here). Many figures show the workshop floor — backgrounds for combat arenas.

### 14. Glauber, Furni Novi Philosophici (1648)

- **slug:** `glauber_furni_novi`
- **author:** Johann Rudolf Glauber
- **date_printed:** 1648–1650 (5 parts)
- **language:** German / Latin
- **region:** Amsterdam
- **work_type:** PRINTED_BOOK (engraved diagrams)
- **license:** PD-old
- **target image count:** 12 (specialized furnaces — "new philosophical furnaces")
- **primary_url:** `archive.org/details/furninovi00glau`
- **notes:** Late-period; technically post-medieval. Use sparingly — palette-fits but represents the moment alchemy became chemistry. Keep for advanced/late-game furniture variants.

### 15. Ripley Scrolls (15th c., several MS copies)

- **slug:** `ripley_scrolls`
- **author:** attr. George Ripley
- **date_composed:** c. 1470 (originals)
- **language:** Middle English
- **region:** England
- **work_type:** SCROLL (long vertical-format painted MSS)
- **license:** PD-old
- **target image count:** 30 (across 5 surviving scrolls)
- **primary_url:** `bl.uk/manuscripts` (search "Ripley scroll"); also Yale Beinecke
- **notes:** Long-format narrative cascade. Each scroll *is* a vertical sequence — usable directly as combat-arena backgrounds where the alchemy "stages up" as the player progresses through a level.

---

## Aggregate

- **Total target images:** 314 (Phase-1) + ~290 (long-tail) = ~600
- **All licensed:** PD-old (works pre-1700 with copyright expired), CC0 (Wellcome digitizations)
- **All sourced from:** Wikimedia Commons, Internet Archive, e-codices, Getty/Yale digital, BL/BnF
- **Excluded:** Furnace & Fugue (CC BY-NC-ND, reference only)

---

## Machine-extractable

```yaml
source_works:
  - slug: atalanta_fugiens
    full_title: "Atalanta Fugiens"
    author: "Michael Maier"
    date: 1618
    language: la
    region: Oppenheim
    work_type: EMBLEM_BOOK
    license: PD-old
    image_target: 51
    primary_url: "https://commons.wikimedia.org/wiki/Category:Atalanta_Fugiens"
    xref_db: atalanta
    status: SOURCED
  - slug: splendor_solis
    full_title: "Splendor Solis"
    author: "Salomon Trismosin (attr.)"
    date: 1532
    language: de
    region: Augsburg
    work_type: MANUSCRIPT
    license: PD-old
    image_target: 22
    primary_url: "https://www.bl.uk/manuscripts/Viewer.aspx?ref=harley_ms_3469"
    status: PENDING
  - slug: mutus_liber
    full_title: "Mutus Liber"
    author: "Altus (Jacob Saulat?)"
    date: 1677
    language: none
    region: La Rochelle
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 15
    primary_url: "https://commons.wikimedia.org/wiki/Category:Mutus_Liber"
    status: PENDING
  - slug: rosarium_philosophorum
    full_title: "Rosarium Philosophorum (in De Alchimia Opuscula)"
    author: "anonymous"
    date: 1550
    language: la
    region: Frankfurt
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 20
    primary_url: "https://commons.wikimedia.org/wiki/Category:Rosarium_philosophorum"
    xref_db: atalanta
    status: PENDING
  - slug: aurora_consurgens
    full_title: "Aurora Consurgens"
    author: "anonymous (pseudo-Aquinas)"
    date: 1450
    language: la
    region: Germany
    work_type: MANUSCRIPT
    license: PD-old
    image_target: 38
    primary_url: "https://www.e-codices.unifr.ch/en/list/one/zbz/Rh0172"
    status: PENDING
  - slug: crowning_of_nature
    full_title: "Crowning of Nature"
    author: "anonymous"
    date: 1550
    language: la
    region: England
    work_type: MANUSCRIPT
    license: PD-old
    image_target: 67
    primary_url: "https://www.getty.edu/art/collection"
    status: PENDING
  - slug: khunrath_amphitheatrum
    full_title: "Amphitheatrum Sapientiae Aeternae"
    author: "Heinrich Khunrath"
    date: 1595
    language: la
    region: Hanau
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 4
    primary_url: "https://commons.wikimedia.org/wiki/Category:Heinrich_Khunrath"
    status: PENDING
  - slug: symbola_aureae_mensae
    full_title: "Symbola Aureae Mensae Duodecim Nationum"
    author: "Michael Maier"
    date: 1617
    language: la
    region: Frankfurt
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 12
    primary_url: "https://archive.org/details/symbolaaureaemen00maie"
    status: PENDING
  - slug: lambsprinck
    full_title: "De Lapide Philosophico"
    author: "Lambsprinck"
    date: 1599
    language: la
    region: Frankfurt
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 15
    primary_url: "https://commons.wikimedia.org/wiki/Category:Lambsprinck"
    status: PENDING
  - slug: geber_summa
    full_title: "Summa Perfectionis Magisterii"
    author: "Pseudo-Geber"
    date: 1525
    language: la
    region: Latin West
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 10
    primary_url: "https://archive.org"
    status: PENDING
  - slug: libavius_alchymia
    full_title: "Alchymia"
    author: "Andreas Libavius"
    date: 1606
    language: la
    region: Frankfurt
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 30
    primary_url: "https://archive.org/details/alchymiaandreael00liba"
    status: PENDING
  - slug: biringuccio_pirotechnia
    full_title: "De la Pirotechnia"
    author: "Vannoccio Biringuccio"
    date: 1540
    language: it
    region: Venice
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 18
    primary_url: "https://archive.org/details/delapirotechnia00biri"
    status: PENDING
  - slug: agricola_de_re_metallica
    full_title: "De Re Metallica"
    author: "Georgius Agricola"
    date: 1556
    language: la
    region: Basel
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 30
    primary_url: "https://commons.wikimedia.org/wiki/Category:De_re_metallica"
    status: PENDING
  - slug: glauber_furni_novi
    full_title: "Furni Novi Philosophici"
    author: "Johann Rudolf Glauber"
    date: 1648
    language: de
    region: Amsterdam
    work_type: PRINTED_BOOK
    license: PD-old
    image_target: 12
    primary_url: "https://archive.org/details/furninovi00glau"
    status: PENDING
  - slug: ripley_scrolls
    full_title: "Ripley Scrolls"
    author: "attr. George Ripley"
    date: 1470
    language: enm
    region: England
    work_type: SCROLL
    license: PD-old
    image_target: 30
    primary_url: "https://www.bl.uk/manuscripts"
    status: PENDING
```
