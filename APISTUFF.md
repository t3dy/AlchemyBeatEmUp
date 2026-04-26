# What the Claude API Could Do For This Project

A list of concrete things API access (Claude with vision + tool-use) would unlock for AlchemyBeatEmUp, with cost estimates and implementation sketches. None of these are needed for the current local pipeline — but several would significantly improve quality.

The user has explicitly asked the local-only path be pursued for now. This file is reference for **if/when** API budget is available.

---

## TL;DR

For ~$10–30 in API spend, you'd get the entire 324-image corpus classified, captioned, iconographically tagged, and cropped to subject bounding boxes — replacing the heuristic-only approach with a curator-grade catalog. That's the highest-ROI use.

---

## 1. Vision-based subject classification (HIGHEST ROI)

**Replaces:** the heuristic in `08_classify_and_repixelate.py` (which uses midtone fraction + row-periodicity).

**What it does:** For each image, returns:
```json
{
  "subject_kind": "FIGURE_HUMAN" | "FIGURE_MONSTER" | "FIGURE_ANIMAL" | "FURNITURE" |
                  "LAB_SCENE" | "DIAGRAM" | "DECORATIVE" | "TEXT_ONLY" | "TITLE_PAGE",
  "subjects": ["alchemist", "athanor", "apprentice"],
  "subject_bbox": {"x": 0.15, "y": 0.10, "w": 0.65, "h": 0.55},
  "confidence": "HIGH" | "MEDIUM" | "LOW",
  "scene_summary": "Bearded alchemist tending an athanor; an apprentice pumps bellows..."
}
```

**Why it's better than heuristics:**
- Distinguishes "lab scene with figures" from "text page with a small ornamental capital"
- Returns the bounding box of the *figure*, not the whole inked region
- Captures what's IN the figure (lion, dragon, alchemist, etc.) for downstream tagging

**Implementation:** Claude Sonnet 4.6 vision, tool-use to enforce schema, batch mode for 50% discount.

**Cost estimate:** ~324 images × ~3000 input tokens (image + prompt) × ~150 output tokens. With Sonnet 4.6 batch pricing: ~$3 total. With prompt caching (cache the schema/instructions block): ~$1.

---

## 2. Iconographic tagging against the controlled vocabulary

**Replaces:** currently zero images have icon_tag rows in the DB.

**What it does:** For each kept FIGURE image, returns the tags from `docs/assets/03_ICON_TAGS.md` that apply:
```json
{
  "tags": [
    {"slug": "alchemist", "category": "FIGURE", "confidence": "HIGH"},
    {"slug": "athanor", "category": "FURNITURE", "confidence": "HIGH"},
    {"slug": "bellows", "category": "FURNITURE", "confidence": "MEDIUM"},
    {"slug": "calcination", "category": "PROCESS", "confidence": "MEDIUM"}
  ]
}
```

**Why it matters:** The viewer can filter images by what's in them. The cascade engine can pull "all images containing a crucible" as sprite references. Currently there's no way to do this query.

**Cost:** combined with #1 in a single API call: marginal extra ~50 tokens output per image. Total still ~$3.

---

## 3. Subject bounding boxes for precise crops

**Replaces:** the `auto_crop_content` heuristic in `08_classify_and_repixelate.py` (which uses ink-density quantiles).

**What it does:** Returns the exact pixel rectangle containing the figure, so the pixelation pipeline can crop tight before downsampling. The figure ends up occupying 80–90% of the sprite instead of 25–50%.

**Why it matters:** This is THE quality fix for the user's complaint. A tight crop pre-pixelation produces a recognizable sprite; a loose crop produces noise.

**Cost:** included in #1.

---

## 4. AI-generated pixel art (Tier B from `SPRITE_QUALITY_PLAN.md`)

**Note:** Claude doesn't generate images. But Claude can **drive** an image-generation pipeline:

- Input: the source manuscript image + Claude's caption
- Claude → writes a high-quality Stable Diffusion prompt: *"16-bit SNES sprite of a green lion devouring the sun, centered on transparent background, 64x64 pixel art, limited 16-color palette, crisp pixel edges, no anti-aliasing, in the style of Final Fantasy IV bestiary art"*
- SDXL + Pixel-Art LoRA → outputs candidate pixel art
- Claude vision → scores the candidate against the source for fidelity, picks best of N

**Cost:** ~5 generations per asset at $0.10 each (cloud GPU) + Claude evaluation at $0.01 each. ~$50 for 100 assets.

---

## 5. Caption / metadata enrichment

**Replaces:** current captions are just filenames like `bub_gb_0WfRikJt9yQC__p0025.jpg`.

**What it does:** Generate human-readable captions that the viewer modal displays:
- `caption_translation`: "Calcination chamber with three vessels"
- `scene_summary`: "An alchemist holding tongs places a crucible into a glowing brick athanor while smoke rises from a chimney hood."
- `historical_period`: refined from the image's apparent style

**Cost:** ~$1 for all 324 images, batched.

---

## 6. Latin OCR of marginal text

The Atalanta emblems and many other manuscripts have legible Latin mottos and epigrams in the source images. Claude vision is competent at early-modern Latin transcription.

**What it does:** Extract `motto_latin`, `epigram_latin`, `caption_latin` for each image where text is present.

**Why it matters:** Cross-link to `atalanta.db.emblems.motto_latin` for verification; surface the original text in the viewer; provide flavor text for the game.

**Cost:** ~$2 for the subset of images with visible text (~100 images).

---

## 7. Cascade chain authoring from primary sources

**What it does:** For each cascade chain in `docs/assets/07_CASCADE_CHAINS.md`, find the cited primary source (e.g., Biringuccio Bk. 7), feed the relevant pages to Claude, and have it generate a structured JSON cascade definition that's grounded in actual quotes from the source.

**Why it matters:** Currently the cascade chains are designed by me from general knowledge. Grounding them in cited primary text makes the game's mechanics scholarship-citable.

**Cost:** ~$5 across all 18 chains with their cited sources.

---

## 8. Hero asset variants

For Tier C hero assets (the 17 hand-pixeled sprites the user would create in Aseprite), Claude could:
- Compare the hand-pixeled sprite to the historical reference and score iconographic fidelity
- Generate variant ideas: "what would a 'wounded' frame of this dragon look like?" → text description for the artist
- Produce hex-code palette suggestions per character

**Cost:** ~$0.50 per hero asset for analysis + variants. ~$10 for 20 heroes.

---

## 9. Cross-DB linking to existing scholarship

**What it does:** Automatically link images to existing entries in `atalanta.db`, `emerald_tablet.db`, `renmagic.db`:
- "This image of an alchemist holding a Monas Hieroglyphica → link to emerald_tablet.persons John Dee"
- "This Splendor Solis plate 5 → link to atalanta.db.emblems.id where alchemical_stage = ALBEDO"

**Why it matters:** The constellation of scholarly DBs (Report 07) becomes navigable from the image side. The user can click an image → see all scholarship that touches it.

**Cost:** ~$5 across the corpus.

---

## 10. Deduplication / variant detection

Multiple scans of the same plate exist (e.g., two copies of Splendor Solis pl. 5 from different MSS). Currently they're treated as independent images.

**What it does:** Cluster images by visual similarity using Claude vision: "These three images all depict the green-lion-devours-sun scene; mark as variants of the same iconographic source."

**Cost:** ~$2 in pairwise comparison rounds.

---

## 11. Generative Latin-tradition flavor text

For in-game use:
- NPC alchemist dialogue grounded in Khunrath, Paracelsus, Glauber writing styles
- Item descriptions in mock-medieval Latin or vernacular English
- Boss intro speeches written in the style of a specific historical alchemist

**Cost:** ~$5–20 depending on volume.

---

## Workflow types

| Type | Example | Cost shape |
|---|---|---|
| **One-shot batch** | Classify all 324 images | Bounded, predictable |
| **Per-asset enrichment** | Caption, tags, bbox per image | Linear in N |
| **Human-in-loop curation** | "Show me all dragon images, let me pick" | Bounded per session |
| **Continuous monitoring** | Compare new sprites to references over time | Linear over time, optional |

---

## Anthropic features worth using if/when API is on the table

| Feature | Saving |
|---|---|
| **Prompt caching** | 90% off cached input tokens — reuse the schema/instructions block across all 324 calls |
| **Batch API** | 50% off — fine for offline classification of the whole corpus |
| **Tool use with strict JSON schema** | No regex parsing, structured outputs |
| **Files API** (newer) | Upload images once, reference repeatedly |
| **Sonnet 4.6 vs. Opus 4.7** | Sonnet is sufficient for classification/caption work; Opus for harder analysis |

---

## Recommended order if/when budget appears

1. **Run #1 + #2 + #3 in a single batch call** ($3–5). Replaces the heuristic, gets bounding boxes, populates icon_tags. Single highest impact.
2. **Run #5** ($1). Fixes captions in the viewer.
3. **Run #6** ($2). Cross-checks Atalanta motto_latin transcriptions.
4. **Run #4** ($50–100, optional). Generates Tier B set-dressing sprites.
5. **Run #9** ($5). Wires images into the scholarly constellation.

Total budget for steps 1–3 + 5: **~$15.** That's what I'd recommend if/when the user wants to flip the switch.

---

## What this file does NOT enable

The API doesn't replace the human-pixeling step for hero assets (Tier C in `SPRITE_QUALITY_PLAN.md`). For sprites the player will see most often — the player character, the iconic furniture, the bestiary monsters — the only path to NES/SNES quality is hand-pixel work in Aseprite. The API helps with the surrounding ~95% of the corpus, not the 5% that are hero assets.
