# Sprite Quality Plan — From Photo-Filter to NES/SNES-Grade Pixel Art

**Date:** 2026-04-26
**Trigger:** User feedback — *"the pixelated images look like shit and there's a bunch of 'emblems' that are just photographs of manuscript pages with text only. I was thinking of pixel images that look like NES or SNES games and actually do a good job of rendering alchemical animals, human figures, monsters, or lab furniture."*

The user is right. The current pipeline produces **stylized photographs**, not pixel art. This document is the plan to fix it.

---

## 1. Why the current output is bad

Five concrete problems:

1. **Whole-page input.** A 1200×1434 manuscript scan that's 70% paper + text + page number, with the figure occupying maybe 30% of the canvas. After downsampling to 480×576 the figure is ~25% of the sprite. Most of every sprite is noise.
2. **Text pages slipped through.** ~40% of the corpus (esp. Libavius, Symbola Aureae Mensae, Geber) are pure text pages or title pages with no figure. The IA scraper sampled by page number, not by content.
3. **Floyd-Steinberg dither on engravings.** Engravings are already cross-hatched; the dither adds another noise layer on top. Result: salt-and-pepper across uniform regions that should read as flat color.
4. **Single 32-color palette across all content.** A peacock and a parchment page should not share a quantization scheme. The palette is biased toward warm earth tones, so any subject that isn't beige looks weird.
5. **No silhouette, no design.** Real pixel art has *intentional* outlines, *deliberate* shading. Auto-quantize a JPEG and you get blurred halftone pattern — never the bold readable silhouette that makes a NES sprite legible at 32×32.

In short: the current pipeline can't produce pixel art because **it has no concept of what's foreground vs. background**, and **no human or model is making design decisions**.

---

## 2. What "good" looks like

NES/SNES sprite anatomy:

| Property | NES (1985) | SNES (1990) | Atalanta 480×576 (current) |
|---|---|---|---|
| Sprite size | 8×8 to 64×64 | 16×16 to 64×64 | 480×576 (way too big) |
| Colors per sprite | 3 + 1 transparent | 15 + 1 | 32 |
| Outline | Always present, 1px | Often present | Lost in dithering |
| Silhouette readable? | Yes — primary design constraint | Yes | No |
| Hand-pixeled? | 100% | 100% | 0% |
| Source | Original art | Original art | Photographic scan |

The fundamental difference: NES sprites are *designed*. Each pixel is placed by a human deciding what reads at that scale. Auto-pixelating a photograph produces output that looks like a heavily-compressed JPEG, not pixel art.

---

## 3. Three quality tiers, three pipelines

Most sprites in a beat-em-up don't need hero treatment. A taxonomy of effort:

### Tier A — Background tiles (cheap, automatable)
- Use case: arena floor textures, distant walls, parchment-y level dividers
- Source: tile-able crops of background regions in manuscript pages
- Pipeline: current automated path, but with `dither=NONE` and per-asset palette
- Volume: 50–100 tiles
- Cost: hours

### Tier B — Set dressing (medium effort, AI-assisted)
- Use case: minor lab furniture (jars, books, small tools), decorative elements, secondary monsters
- Source: cropped + isolated subject from manuscript scan
- Pipeline: subject isolation → AI-assisted redraw at target resolution → manual cleanup pass
- Volume: 100–200 sprites
- Cost: 1–2 weeks

### Tier C — Hero assets (high effort, hand-pixeled)
- Use case: player character, the 10 Phase-1 furniture items (athanor, alembic, crucible, etc.), the 7 bestiary monsters, key NPCs (Khunrath, Paracelsus, Atalanta)
- Source: historical reference image (curated, isolated) PLUS designer's hand
- Pipeline: trace silhouette → fill base colors → shade → animate
- Volume: ~30 sprites + ~150 animation frames
- Cost: 2–4 weeks for someone competent in Aseprite

**The 80/20 rule:** Tier C is 5% of the sprite count and 95% of the perceived quality. Concentrate effort there.

---

## 4. Phase 1 — Curate the corpus (do this first, cheap)

Before any new pixelation, **filter the 324 images down to images that contain a depictable subject**. This alone fixes the "emblems are just text pages" problem.

### Steps

1. **Add a `subject_kind` column to `images`** with vocabulary:
   `FIGURE_HUMAN`, `FIGURE_MONSTER`, `FIGURE_ANIMAL`, `FURNITURE`, `LAB_SCENE`, `DIAGRAM`, `DECORATIVE`, `TEXT_ONLY`, `TITLE_PAGE`.

2. **Run a vision-LLM classification pass.** Send each image with prompt:
   > *"Does this scan from a 16th–17th century alchemical book contain a depicted figure (human, monster, animal, or piece of lab equipment)? If yes, name what's in it. If no, label it as TEXT_ONLY or DECORATIVE."*

   Use Claude Sonnet 4.6's vision (not Opus — it's cheaper and accurate enough for binary classification). Estimate: $0.50–$2 to classify all 324 images.

3. **For each kept image, also extract a bounding box** of where the subject is. Vision-LLM can return `{x: 0.15, y: 0.20, w: 0.55, h: 0.65}` (normalized). Store in a new `subject_bbox` JSON column.

4. **Filter out** anything tagged `TEXT_ONLY`, `TITLE_PAGE`, or `DECORATIVE`. Estimate: 100–150 images survive.

### What this fixes

- The viewer no longer shows blurry text pages as "sprites."
- The pixelation pipeline only runs on real subjects.
- Cropping to subject bbox makes the figure occupy 80–90% of the sprite, not 25%.

### Implementation

`scripts/08_classify_subjects.py` — reads images table, calls vision-LLM, writes `subject_kind` and `subject_bbox`. Idempotent (skip rows already classified).

`scripts/09_crop_to_subject.py` — reads bbox, crops master image, saves to `staging/cropped_images/<work>/<image_id>.jpg`. The pixelation pipeline reads from these cropped images instead of master.

---

## 5. Phase 2 — Per-tier pipelines

After curation, route each image to the right pipeline based on `subject_kind`.

### Tier A pipeline (backgrounds)

```
cropped image
  ↓ ImageOps.posterize(2) — reduce to 4 levels per channel (no dither)
  ↓ resize LANCZOS to target (32×32 or 64×64 for tiles)
  ↓ quantize to a SHARED 8-color background palette (earth/parchment ramp)
  ↓ output PNG indexed
```

Notably: **no dithering**, **smaller palette** (8 not 32), **smaller target size** (32×32 tiles).

### Tier B pipeline (set dressing, AI-assisted)

This is the new core idea. Instead of trying to make the photograph BE a pixel sprite, use the photograph as a *reference* and generate fresh pixel art conditioned on it:

```
cropped image
  ↓ extract subject silhouette (rembg or SAM)  → subject_silhouette.png
  ↓ extract line art (controlnet-aux Lineart)  → subject_lines.png
  ↓ vision-LLM describes subject in 2–3 sentences  → subject_caption.txt
  ↓ Stable Diffusion XL + Pixel-Art LoRA, conditioned on lines + caption
       prompt: "16-bit SNES sprite of <subject_caption>,
                centered on transparent background, 64x64 pixel art,
                limited palette of 16 colors, crisp pixel edges"
  ↓ output 256×256 PNG (will downsample to target)
  ↓ resize to target (32×32 / 64×64 / 32×48)
  ↓ quantize to game palette
  ↓ MANUAL pass in Aseprite for cleanup (~5 min/sprite)
  → ready for use
```

Tooling:
- `controlnet-aux` for line extraction (already in many SD installs)
- SDXL or SD3 with Pixel-Art LoRA (e.g., "PixelArtRedmond" on Hugging Face)
- ComfyUI workflow makes this batchable

Cost: GPU time + ~5 min/sprite of human cleanup. ~$0 if user has a local GPU; otherwise $20–50 of cloud GPU for the batch.

### Tier C pipeline (hand-pixeled hero)

```
cropped image
  ↓ open in Aseprite as reference layer (alpha 30%)
  ↓ create new layer at target size (e.g., 32×48)
  ↓ paint silhouette in pure_white over reference
  ↓ fill base colors (3-color body, 1-color outline)
  ↓ add shading (1 highlight layer, 1 shadow layer)
  ↓ test silhouette: invert colors, can you tell what it is? if no, redo
  ↓ if animated: duplicate frame, modify limbs
```

This is the slow, irreplaceable step. It's also the step that makes the difference between "looks like a NES game" and "looks like a degraded photo."

**Recommendation:** start with the **Phase-1 ten furniture** from `docs/assets/04_FURNITURE.md` (athanor, crucible, alembic, cucurbit, retort, mortar+pestle, bellows, phial rack, book pile, workbench) plus the **7 canonical bestiary monsters** from `docs/assets/09_BESTIARY.md`. Total: 17 hand-pixeled hero assets. Aim for 1–2 per day = 2 weeks of focused work.

---

## 6. Phase 3 — Better palette discipline

The "Smoke and Vitriol" 32-color palette is too broad and tonally confused. Recommendation: split it into role-based sub-palettes.

| Sub-palette | Colors | Used for |
|---|---|---|
| `bg_parchment` | 4 (earth ramp) | Background tiles |
| `bg_stone` | 4 (metal ramp) | Wall/floor tiles |
| `figure_skin` | 4 (bio ramp) | Human/monster bodies |
| `figure_metal` | 4 (copper ramp) | Armor, tools, weapons |
| `figure_glass` | 4 (glass ramp) | Vessels, alembics |
| `effect_fire` | 4 (fire ramp) | Flames, embers |
| `effect_vapor` | 4 (vitriol/sulphur) | Smoke, fume clouds |
| `accent_special` | 4 | Status overlays, magic |

Each sprite uses 1–2 sub-palettes. NES-style. Forces the artist to make decisions; eliminates "every color is available so I'll use them all" noise.

---

## 7. Honest cost estimate

| Tier | Sprite count | Per-sprite time | Total |
|---|---|---|---|
| A (backgrounds, automated) | 50 | 30 sec compute | 30 min |
| B (AI-assisted set dressing) | 150 | 10 min total (5 gen + 5 cleanup) | 25 hr |
| C (hand-pixeled hero) | 17 | 4–8 hr | 100 hr |

Realistic vertical-slice schedule:
- **Week 1**: Phase 1 curation. Filter to ~150 usable images. ~10 hr work.
- **Week 2**: Tier A backgrounds + first Tier C hero (player character). ~20 hr.
- **Week 3–4**: Continue Tier C heroes (7 monsters + 10 furniture). ~50 hr.
- **Week 5–6**: Tier B set dressing batch via SD pipeline. ~30 hr.

**8 weeks of focused work** for a Phase-1 sprite library that actually looks like a game. Not days; not "auto-generate from a script."

---

## 8. What to do first (highest-leverage)

If you do exactly one thing from this plan:

**Filter the corpus.** Run vision-LLM classification, mark TEXT_ONLY pages, hide them from the viewer. This costs $1 in API calls and one afternoon of script-writing, and immediately fixes the "emblems are just photos of text pages" problem.

**Then** decide whether you want to invest the 100 hours in hand-pixeling, or whether AI-assisted (Tier B) is good enough for your aesthetic.

If you do exactly two things, add: **manual hand-pixel of ONE hero asset** (the crucible is the iconic accident vessel from your 17-year design lineage — start there). 4–8 hours. The result will tell you whether this game's visual identity should be hand-pixeled or AI-assisted-with-cleanup. You can't make that call from the current automated output, because the current output has no design intent.

---

## 9. Tooling acquisitions

If pursuing Tier C:
- **Aseprite** — $20 one-time, the industry standard for pixel art
- **Pixel-art tutorials** — Pedro Medeiros' free "make pixel art" series; Mort's "How to make pixel art" course

If pursuing Tier B:
- **ComfyUI or Automatic1111** — local Stable Diffusion UI
- **Pixel-art LoRA** — `pixelartXL` or `PixelArtRedmond` (free, Hugging Face)
- **GPU access** — local NVIDIA card (8GB+ VRAM) or RunPod / Modal at ~$0.50/hour

If staying on Tier A only:
- Nothing new needed; existing pipeline + dither=NONE patch + per-tile palettes

---

## 10. Honest framing

The current `staging/sprites/` directory has 648 PNG files. **Most of them are not usable as game sprites.** They're a *reference catalog* of what the historical engravings look like when quantized. That's still useful — for visualizing the corpus, for showing the curator what's in the archive — but it's not a sprite library.

A real sprite library is what comes out of Phases 1–3 above. The pipeline that built `staging/sprites/` is **stage zero of an asset workflow**, not its output. Treating its outputs as final assets was the mistake.

The good news: the catalog of source images is now built, the database is structured, the viewer exists. The next steps are *additive*, not *redo-everything*.
