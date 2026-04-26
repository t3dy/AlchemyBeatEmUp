# Asset 03 — Iconographic Tag Vocabulary

**Purpose:** Controlled vocabulary for tagging images during the LLM-vision classification pass. Every tag in `images.image_tags` must come from this list. New tags require an explicit `INSERT` and review.

**Total: 121 tags across 11 categories.**

---

## FURNITURE (32 tags)

| Slug | Display | Notes |
|---|---|---|
| `athanor` | Athanor | Philosopher's furnace, brick + iron grate |
| `reverberatory_furnace` | Reverberatory furnace | Hot upper chamber, side fuel |
| `wind_furnace` | Wind furnace | Open-mouth |
| `descensory_furnace` | Descensory furnace | For downward distillation |
| `forge` | Smith's forge | Crossover with metallurgy |
| `lamp_furnace` | Lamp furnace | Oil-fueled |
| `alembic` | Alembic | Distillation cap (the iconic dome+spout) |
| `cucurbit` | Cucurbit | Lower flask, gourd-shaped |
| `retort` | Retort | Long-necked bulb |
| `pelican` | Pelican | Self-circulating cohobation vessel |
| `aludel` | Aludel | Stacked sublimation pots |
| `still_head` | Still-head + worm | Copper condenser coil |
| `crucible` | Crucible | Hessian, iconic accident vessel |
| `scorifier` | Scorifier | Bone-ash assay cup |
| `cupel` | Cupel | Bone-ash for cupellation |
| `roasting_dish` | Roasting dish | Iron/ceramic shallow dish |
| `mortar_pestle` | Mortar and pestle | Stone/bronze/glass |
| `balance` | Balance | Beam balance + weights |
| `funnel` | Funnel | Glass or horn |
| `bellows` | Bellows | Wood + leather |
| `water_bath` | Water bath | Balneum mariae, copper |
| `sand_bath` | Sand bath | Iron pan + sand |
| `ash_bath` | Ash bath | Iron pan + ash |
| `dung_bed` | Dung bed | Fimus equinus, wood crate |
| `phial_rack` | Phial rack | Stoppered glass vials |
| `jar_shelves` | Apothecary shelves | Slipware ceramic |
| `mineral_cabinet` | Mineral cabinet | Cabinet of curiosities |
| `book_pile` | Book pile | Folio stack, library corner |
| `parchment_scroll` | Parchment scroll | Hanging or rolled |
| `workbench` | Workbench | Slate / oak |
| `lectern` | Lectern | With open book |
| `chimney_hood` | Chimney hood | Vent over athanor |

## PROCESS (12 tags)

| Slug | Display | Notes |
|---|---|---|
| `nigredo` | Nigredo | Blackness — putrefaction stage |
| `albedo` | Albedo | Whitening |
| `citrinitas` | Citrinitas | Yellowing |
| `rubedo` | Rubedo | Reddening — final |
| `calcination` | Calcination | Heat to dust |
| `dissolution` | Dissolution | Solid into liquid |
| `separation` | Separation | Splitting components |
| `conjunction` | Conjunction | Sulphur + Mercury union |
| `putrefaction` | Putrefaction | Decay stage |
| `fermentation` | Fermentation | Active transformation |
| `distillation` | Distillation | Vapor + condense |
| `coagulation` | Coagulation | Liquid into solid |

## SUBSTANCE (17 tags — mirrors atalanta.dictionary_terms.SUBSTANCE)

| Slug | Display |
|---|---|
| `mercurius` | Mercurius (philosophical mercury) |
| `mercury_metal` | Quicksilver (metal) |
| `sulphur` | Sulphur |
| `philosophical_sulphur` | Philosophical Sulphur |
| `sal` | Sal (salt) |
| `prima_materia` | Prima Materia |
| `aqua_vitae` | Aqua Vitae |
| `aqua_fortis` | Aqua Fortis (nitric acid) |
| `aqua_regia` | Aqua Regia |
| `vitriol` | Vitriol (sulfate) |
| `oil_of_vitriol` | Oil of Vitriol (sulfuric acid) |
| `antimony` | Antimony |
| `lead_metal` | Lead |
| `tin` | Tin |
| `gold` | Gold |
| `silver` | Silver |
| `white_lead` | White Lead (cerussa) |

## FIGURE (25 tags)

| Slug | Display | Notes |
|---|---|---|
| `alchemist` | Alchemist | Robed, often bearded |
| `apprentice` | Apprentice | Younger, working at bellows or mortar |
| `hermes_trismegistus` | Hermes Trismegistus | Often crowned, holding tablet |
| `paracelsus` | Paracelsus | Specific portrait iconography |
| `khunrath` | Khunrath | Specific lab interior |
| `sol` | Sol (the Sun-King) | Crowned male figure, gold |
| `luna` | Luna (the Moon-Queen) | Crowned female figure, silver |
| `king` | King generic | |
| `queen` | Queen generic | |
| `hermaphrodite` | Hermaphrodite / Rebis | Two-headed figure |
| `child` | Child / homunculus | |
| `philosopher` | Philosopher (generic robed scholar) | |
| `patron` | Patron (noble commissioner) | |
| `priest` | Priest | Religious-alchemy crossover |
| `corpse` | Corpse | Dead alchemist or subject |
| `dragon` | Dragon | (Crosses to MONSTER) |
| `lion` | Lion | (Crosses to MONSTER) |
| `eagle` | Eagle | |
| `peacock` | Peacock | |
| `raven_crow` | Raven / Crow | |
| `swan` | Swan | |
| `salamander` | Salamander | Fire-spirit |
| `green_lion_devouring_sun` | Green Lion Devouring the Sun | Specific scene |
| `solar_disk` | Solar disk / Sun face | |
| `lunar_crescent` | Lunar crescent / Moon face | |

## ACCIDENT (12 tags)

| Slug | Display |
|---|---|
| `explosion` | Explosion |
| `fire` | Open fire |
| `vapor_cloud` | Vapor cloud |
| `spill` | Liquid spill |
| `shatter` | Glass shatter |
| `overflow` | Vessel overflow |
| `vessel_burst` | Vessel burst |
| `furnace_collapse` | Furnace collapse |
| `smoke_column` | Rising smoke column |
| `caustic_droplets` | Caustic droplets in flight |
| `molten_pool` | Pool of molten metal |
| `flame_growing` | Growing/spreading flame |

## BODY_STATE (10 tags)

| Slug | Display |
|---|---|
| `healthy` | Healthy / unmarked |
| `wounded` | Wounded |
| `burned` | Burned |
| `chemical_burned` | Chemical burn |
| `fume_sick` | Fume-sick |
| `lead_poisoned` | Lead-poisoned (saturnine) |
| `mercury_mad` | Mercury-mad |
| `transmuted` | Partially transmuted |
| `dismembered` | Dismembered (Splendor Solis pl. 11 type) |
| `dead` | Dead / corpse |

## MONSTER (8 tags)

| Slug | Display | Source |
|---|---|---|
| `green_lion` | Green Lion | Aurora Consurgens; Crowning of Nature |
| `red_dragon` | Red Dragon | Lambsprinck; Splendor Solis |
| `black_crow` | Black Crow / Raven | Splendor Solis pl. 4 |
| `white_swan` | White Swan | Splendor Solis pl. 5 |
| `cauda_pavonis` | Peacock's Tail | Splendor Solis pl. 7 |
| `ouroboros` | Ouroboros | Chrysopoeia of Cleopatra |
| `basilisk` | Basilisk | Various |
| `rebis_hermaphrodite` | Rebis (hermaphrodite) | Rosarium pl. 10 |

## SCENERY (8 tags)

| Slug | Display |
|---|---|
| `lab_interior` | Lab interior (general) |
| `outdoor_garden` | Outdoor / garden |
| `cave_grotto` | Cave / grotto |
| `library_corner` | Library corner |
| `oratory` | Oratory (prayer chamber — Khunrath split) |
| `mountain_landscape` | Mountain landscape |
| `castle_tower` | Castle tower / patron's residence |
| `marketplace` | Marketplace (vitriol trade etc.) |

## TOOL (10 tags)

| Slug | Display |
|---|---|
| `tongs` | Tongs |
| `poker` | Iron poker |
| `spatula` | Spatula |
| `ladle` | Ladle |
| `hammer` | Hammer |
| `knife` | Knife |
| `quill_pen` | Quill pen (writing) |
| `astrolabe` | Astrolabe |
| `armillary` | Armillary sphere |
| `dividers_compass` | Dividers / compass |

## VESSEL (covered under FURNITURE)

(See FURNITURE: alembic, cucurbit, retort, pelican, aludel, crucible, etc.)

## HEAT_SOURCE (covered under FURNITURE)

(See FURNITURE: athanor, reverberatory_furnace, etc.)

---

## Machine-extractable

```yaml
icon_tags:
  - { category: FURNITURE, slug: athanor }
  - { category: FURNITURE, slug: reverberatory_furnace }
  - { category: FURNITURE, slug: wind_furnace }
  - { category: FURNITURE, slug: descensory_furnace }
  - { category: FURNITURE, slug: forge }
  - { category: FURNITURE, slug: lamp_furnace }
  - { category: FURNITURE, slug: alembic }
  - { category: FURNITURE, slug: cucurbit }
  - { category: FURNITURE, slug: retort }
  - { category: FURNITURE, slug: pelican }
  - { category: FURNITURE, slug: aludel }
  - { category: FURNITURE, slug: still_head }
  - { category: FURNITURE, slug: crucible }
  - { category: FURNITURE, slug: scorifier }
  - { category: FURNITURE, slug: cupel }
  - { category: FURNITURE, slug: roasting_dish }
  - { category: FURNITURE, slug: mortar_pestle }
  - { category: FURNITURE, slug: balance }
  - { category: FURNITURE, slug: funnel }
  - { category: FURNITURE, slug: bellows }
  - { category: FURNITURE, slug: water_bath }
  - { category: FURNITURE, slug: sand_bath }
  - { category: FURNITURE, slug: ash_bath }
  - { category: FURNITURE, slug: dung_bed }
  - { category: FURNITURE, slug: phial_rack }
  - { category: FURNITURE, slug: jar_shelves }
  - { category: FURNITURE, slug: mineral_cabinet }
  - { category: FURNITURE, slug: book_pile }
  - { category: FURNITURE, slug: parchment_scroll }
  - { category: FURNITURE, slug: workbench }
  - { category: FURNITURE, slug: lectern }
  - { category: FURNITURE, slug: chimney_hood }
  - { category: PROCESS, slug: nigredo }
  - { category: PROCESS, slug: albedo }
  - { category: PROCESS, slug: citrinitas }
  - { category: PROCESS, slug: rubedo }
  - { category: PROCESS, slug: calcination }
  - { category: PROCESS, slug: dissolution }
  - { category: PROCESS, slug: separation }
  - { category: PROCESS, slug: conjunction }
  - { category: PROCESS, slug: putrefaction }
  - { category: PROCESS, slug: fermentation }
  - { category: PROCESS, slug: distillation }
  - { category: PROCESS, slug: coagulation }
  - { category: SUBSTANCE, slug: mercurius }
  - { category: SUBSTANCE, slug: mercury_metal }
  - { category: SUBSTANCE, slug: sulphur }
  - { category: SUBSTANCE, slug: philosophical_sulphur }
  - { category: SUBSTANCE, slug: sal }
  - { category: SUBSTANCE, slug: prima_materia }
  - { category: SUBSTANCE, slug: aqua_vitae }
  - { category: SUBSTANCE, slug: aqua_fortis }
  - { category: SUBSTANCE, slug: aqua_regia }
  - { category: SUBSTANCE, slug: vitriol }
  - { category: SUBSTANCE, slug: oil_of_vitriol }
  - { category: SUBSTANCE, slug: antimony }
  - { category: SUBSTANCE, slug: lead_metal }
  - { category: SUBSTANCE, slug: tin }
  - { category: SUBSTANCE, slug: gold }
  - { category: SUBSTANCE, slug: silver }
  - { category: SUBSTANCE, slug: white_lead }
  - { category: FIGURE, slug: alchemist }
  - { category: FIGURE, slug: apprentice }
  - { category: FIGURE, slug: hermes_trismegistus }
  - { category: FIGURE, slug: paracelsus }
  - { category: FIGURE, slug: khunrath }
  - { category: FIGURE, slug: sol }
  - { category: FIGURE, slug: luna }
  - { category: FIGURE, slug: king }
  - { category: FIGURE, slug: queen }
  - { category: FIGURE, slug: hermaphrodite }
  - { category: FIGURE, slug: child }
  - { category: FIGURE, slug: philosopher }
  - { category: FIGURE, slug: patron }
  - { category: FIGURE, slug: priest }
  - { category: FIGURE, slug: corpse }
  - { category: FIGURE, slug: dragon }
  - { category: FIGURE, slug: lion }
  - { category: FIGURE, slug: eagle }
  - { category: FIGURE, slug: peacock }
  - { category: FIGURE, slug: raven_crow }
  - { category: FIGURE, slug: swan }
  - { category: FIGURE, slug: salamander }
  - { category: FIGURE, slug: green_lion_devouring_sun }
  - { category: FIGURE, slug: solar_disk }
  - { category: FIGURE, slug: lunar_crescent }
  - { category: ACCIDENT, slug: explosion }
  - { category: ACCIDENT, slug: fire }
  - { category: ACCIDENT, slug: vapor_cloud }
  - { category: ACCIDENT, slug: spill }
  - { category: ACCIDENT, slug: shatter }
  - { category: ACCIDENT, slug: overflow }
  - { category: ACCIDENT, slug: vessel_burst }
  - { category: ACCIDENT, slug: furnace_collapse }
  - { category: ACCIDENT, slug: smoke_column }
  - { category: ACCIDENT, slug: caustic_droplets }
  - { category: ACCIDENT, slug: molten_pool }
  - { category: ACCIDENT, slug: flame_growing }
  - { category: BODY_STATE, slug: healthy }
  - { category: BODY_STATE, slug: wounded }
  - { category: BODY_STATE, slug: burned }
  - { category: BODY_STATE, slug: chemical_burned }
  - { category: BODY_STATE, slug: fume_sick }
  - { category: BODY_STATE, slug: lead_poisoned }
  - { category: BODY_STATE, slug: mercury_mad }
  - { category: BODY_STATE, slug: transmuted }
  - { category: BODY_STATE, slug: dismembered }
  - { category: BODY_STATE, slug: dead }
  - { category: MONSTER, slug: green_lion }
  - { category: MONSTER, slug: red_dragon }
  - { category: MONSTER, slug: black_crow }
  - { category: MONSTER, slug: white_swan }
  - { category: MONSTER, slug: cauda_pavonis }
  - { category: MONSTER, slug: ouroboros }
  - { category: MONSTER, slug: basilisk }
  - { category: MONSTER, slug: rebis_hermaphrodite }
  - { category: SCENERY, slug: lab_interior }
  - { category: SCENERY, slug: outdoor_garden }
  - { category: SCENERY, slug: cave_grotto }
  - { category: SCENERY, slug: library_corner }
  - { category: SCENERY, slug: oratory }
  - { category: SCENERY, slug: mountain_landscape }
  - { category: SCENERY, slug: castle_tower }
  - { category: SCENERY, slug: marketplace }
  - { category: TOOL, slug: tongs }
  - { category: TOOL, slug: poker }
  - { category: TOOL, slug: spatula }
  - { category: TOOL, slug: ladle }
  - { category: TOOL, slug: hammer }
  - { category: TOOL, slug: knife }
  - { category: TOOL, slug: quill_pen }
  - { category: TOOL, slug: astrolabe }
  - { category: TOOL, slug: armillary }
  - { category: TOOL, slug: dividers_compass }
```
