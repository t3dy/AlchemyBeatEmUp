# Report 03 — Pixelation Pipeline

**Goal:** A reproducible pipeline that takes medieval / early-modern alchemical images (from the Image Database, Report 01) and produces game-ready pixel sprites for the beat-em-up's furniture, characters, and effects.

**Direct response to:** *"give me a plan for creating a pipeline to take medieval images of alchemy lab furniture and pixelate them."*

---

## 1. Why this is harder than `image.resize()` with `Image.NEAREST`

A naive downscale of a 16th-century engraving produces unreadable noise. Period sources have:

- **Fine cross-hatching** (engravings, etchings) that aliases catastrophically below ~64px
- **Low contrast in shadows** — collapses to black at small sizes
- **Outline weights inconsistent across artists** — Splendor Solis is bold; Mutus Liber is fine; Atalanta Fugiens is medium
- **Backgrounds full of detail** that competes with the foreground subject
- **Color absent or false** (most are monochrome; hand-colored copies have inconsistent palettes)

A working pipeline must isolate the subject, normalize contrast, simplify lines, and quantize to a deliberate palette. Five stages.

---

## 2. The pipeline (5 stages)

```
[01_RAW]   Source image @ ~2000-4000px
    |
    v   (alpha matte: subject vs. background)
[02_ISOLATED]   Subject on transparent BG @ original res
    |
    v   (normalize: contrast, line weight, palette quantize)
[03_NORMALIZED]   Cleaned high-res, on a controlled palette
    |
    v   (downsample with edge-aware kernel)
[04_DOWNSAMPLED]   Target pixel grid (e.g. 32x48), still RGB
    |
    v   (palette lock + manual cleanup)
[05_FINAL]   Game-ready PNG, indexed palette, snapped to grid
```

Each stage writes a new file. **Original is never overwritten.** Provenance chain (raw → final) is recorded in `images.derivation_chain`.

---

## 3. Stage details

### Stage 01 → 02: Subject isolation

**Tools:** `rembg` (U²-Net based) for first-pass alpha; Photoshop / GIMP / Krita for manual clean-up.

**Why manual matters:** Engravings have hatched backgrounds that automated tools mistake for subject. Expect ~30% of images to need 2–10 minutes of manual mask repair.

**Output:** RGBA PNG, original resolution, transparent background.

**Script:**
```python
# scripts/pipeline/02_isolate_subject.py
from rembg import remove
import io
from PIL import Image

def isolate(in_path: str, out_path: str) -> None:
    with open(in_path, 'rb') as f:
        result = remove(f.read())
    Image.open(io.BytesIO(result)).save(out_path, 'PNG')
```

Batch it. Flag low-confidence results (subject area < 5% or > 95% of frame) for manual review.

---

### Stage 02 → 03: Normalization

This is the stage that makes pixel art look intentional rather than blurry.

**Three sub-steps:**

**(a) Line weight regularization.** Engravings have variable line weight. Use morphological operations (skeletonize → dilate to uniform width) to flatten line weight. Optional but improves sprite legibility dramatically.

**(b) Contrast / value remapping.** Engravings are dense in midtones. Map the histogram to a 4-value posterization (highlight / midtone / shadow / outline) using `numpy` percentile-based thresholds. This is what makes the subject "read" as a sprite.

**(c) Palette quantization.** Convert from grayscale or 24-bit RGB to a controlled palette (typically 8–16 colors). Two palette strategies:

| Strategy | Use when |
|---|---|
| **Per-asset palette** | Each sprite gets its own 8-color palette derived from its image | Decorative props, hero portraits |
| **Shared palette** (8-bit / 16-bit constraint) | All sprites share a 16- or 64-color global palette | Beat-em-up tilemap art, NES/SNES feel |

Pick **shared palette** for the game's combat assets — visual coherence, smaller memory, easier color-swap variants for status ailments (Report 06). Pick **per-asset** for portraits and UI illustrations.

**Concrete shared palette suggestion** for an early-modern alchemy beat-em-up: a 32-color "Smoke and Vitriol" palette grouped:

- Earth/clay: 4 ochres
- Iron/cast metal: 4 dark grays + 1 hot orange
- Glass/water: 3 cyans + 1 white
- Copper/brass: 4 warm browns + 1 verdigris green
- Fire: 4 hot ramps (dark red → yellow → white)
- Sulphur: 3 yellows
- Vitriol: 3 blue-greens
- Blood/parchment: 4 ivory/red ramps
- Pure black + pure white: outlines/highlights

Total 31 + 1 transparency = 32 colors. Fits in 5-bit color (32 colors, like NES). Distinctively period.

---

### Stage 03 → 04: Downsampling

Two viable methods, pick per asset:

**Method A: Edge-aware downsample (default).**
Use `pixilate` algorithm (open-source) or `Pillow.Image.resize(..., Resampling.LANCZOS)` followed by re-quantization to the locked palette. Lanczos preserves edges; nearest-neighbor produces noise; bilinear blurs. Lanczos + palette-quantize is the right combo.

**Method B: Manual repaint (premium assets).**
For hero sprites and signature furniture (athanor, crucible, alembic), use the historical image as **reference only** and repaint at target resolution. This is slow but produces dramatically better results. Estimated: 30 min – 2 hr per sprite.

**Hybrid recommendation:**

- 80% of assets: Method A (automated, batch, ~seconds each)
- 20% signature assets: Method B (manual, weeks of pixel art work)

**Target resolutions** (pick one based on game engine and screen size):

| Use | Resolution | Notes |
|---|---|---|
| HUD icons | 16×16 | Status ailment chips, ingredient slots |
| Small props | 24×24 | Phials, books, tools |
| Standard furniture | 32×48 | Crucible, retort, mortar |
| Large furniture | 48×64 | Athanor, reverberatory furnace |
| Character sprites (player) | 48×64 | With 6–8 frame walk + 4 frame attack |
| Boss / monster | 64×96 | Multi-segment, layered |
| Background tiles | 32×32 | Floor / wall, repeating |

**Don't mix scales arbitrarily.** Pick a base unit (32px) and scale assets in multiples. Mixed-pixel-density art looks wrong even when individual sprites are good.

---

### Stage 04 → 05: Manual cleanup + grid snap

Final step: load the auto-downsampled sprite into Aseprite (or PyxelEdit / Pro Motion / GraphicsGale) and:

1. **Snap to grid** — every pixel must align to the integer grid; floating sub-pixels = jaggies in motion.
2. **Hand-fix outlines** — areas where automated quantization broke continuous lines.
3. **Add destruction frames** — the auto pipeline gives one frame; cracks / shatters / smoke need 3–4 hand-drawn frames per furniture asset.
4. **Animation-aware silhouetting** — for animated objects, ensure silhouette reads at all frames.

Aseprite is the standard tool. CLI export: `aseprite -b input.aseprite --save-as output_{frame}.png`. This integrates into automated builds.

---

## 4. Tooling stack

| Stage | Tool | Why |
|---|---|---|
| Background removal | `rembg` (Python) | Fast, decent, scriptable |
| Image manipulation | `Pillow` + `numpy` | Standard, scriptable |
| Posterization / palette quant | `Pillow.Image.quantize` + custom LUT | Reproducible |
| Downsampling | `Pillow.Image.resize(LANCZOS)` + re-quantize | Good edge preservation |
| Pixel cleanup | **Aseprite** | The industry pixel-art editor |
| Batch orchestration | Python script in `scripts/pipeline/` | Same pattern as atalanta.db scripts |
| Optional: AI assist | `controlnet-aux` (line extraction); Stable Diffusion with line-art ControlNet at low res for variants | Use cautiously, mark provenance |

Total cost: free (rembg, Pillow), $20 once (Aseprite), optional GPU for AI variants.

---

## 5. The script

```python
# scripts/pipeline/run_pixelation.py
"""
Batch pixelate medieval lab furniture images.
Reads from db/alchemical_images.db (Report 01).
Writes pixelated outputs and updates images.pixel_path.
"""
import sqlite3
from pathlib import Path
from PIL import Image
from rembg import remove

PALETTE = load_palette('palettes/smoke_and_vitriol_32.gpl')  # GIMP palette format
TARGET_SIZES = {
    'FURNITURE': (32, 48),
    'LARGE_FURNITURE': (48, 64),
    'ICON': (16, 16),
    'BACKGROUND': (32, 32),
}

def pixelate_one(image_id: int, master_path: str, target_size: tuple[int, int]) -> str:
    raw = Image.open(master_path).convert('RGBA')

    # 02 → isolate
    isolated = isolate_subject(raw)
    save_stage(image_id, '02_isolated', isolated)

    # 03 → normalize
    normalized = posterize(isolated, levels=4)
    normalized = quantize_to_palette(normalized, PALETTE)
    save_stage(image_id, '03_normalized', normalized)

    # 04 → downsample
    downsampled = normalized.resize(target_size, Image.Resampling.LANCZOS)
    downsampled = quantize_to_palette(downsampled, PALETTE)
    out_path = Path(f'staging/pixelated/{image_id}.png')
    downsampled.save(out_path, 'PNG')

    return str(out_path)

def main():
    conn = sqlite3.connect('db/alchemical_images.db')
    rows = conn.execute("""
        SELECT image_id, master_path, t.category
        FROM images i
        JOIN image_tags it ON it.image_id = i.image_id
        JOIN icon_tags t ON t.tag_id = it.tag_id
        WHERE t.category = 'FURNITURE' AND i.pixel_path IS NULL
    """).fetchall()
    for image_id, master, category in rows:
        size = TARGET_SIZES.get(category, (32, 48))
        out = pixelate_one(image_id, master, size)
        conn.execute("UPDATE images SET pixel_path=? WHERE image_id=?", (out, image_id))
    conn.commit()
```

Idempotent (only processes rows where `pixel_path IS NULL`). Re-running picks up newly added images.

---

## 6. Quality gates

Don't ship a sprite that fails any of:

1. **Silhouette test** — fill the sprite black on a white background. If you can't tell what it is, the silhouette is broken.
2. **Animation test** — view the destruction frame sequence at 12fps. If jitter > 1 pixel between frames on stable parts, snap-to-grid failed.
3. **Palette test** — sprite uses ONLY colors from the locked palette (verify with `Pillow.getcolors()`).
4. **Provenance test** — `images.derivation_chain` populated; raw image still in `staging/01_raw/`; license in `images.license` ≠ `'UNKNOWN'`.

Add a `validate_sprites.py` script that runs these against the DB.

---

## 7. AI-generated variants (optional, marked)

For asset gaps (e.g., need 5 burning-state variants of a crucible but only have one historical reference), use ControlNet-Lineart with the historical engraving as control image:

1. Extract line art from historical image (`controlnet-aux`).
2. Run Stable Diffusion at low res (256–512px) with the locked palette as a Lora or post-quantization step.
3. Hand-fix in Aseprite.
4. Tag in DB: `source_method='AI_GEN'`, `derivation_chain` includes the reference image hash.

**Hard rule:** every AI-generated sprite has a human-curator pass before it enters the game. Same provenance discipline as the scholarly DBs.

---

## 8. What this pipeline does NOT do

- **Animation between sprite frames** — that's hand work in Aseprite. The pipeline produces single frames + destruction sequences, not walk cycles.
- **Sprite sheet packing** — separate concern; tools like `TexturePacker` or Aseprite's built-in export handle this.
- **Color-swap status variants** — handled at runtime via palette substitution (see Report 06).
- **3D / parallax assets** — out of scope; this is for 2D pixel-art beat-em-up.

---

## 9. Realistic timeline

| Milestone | Time |
|---|---|
| Tooling setup (rembg, Aseprite, palette file) | 2–4 hours |
| Pipeline scripts (stages 01→04 working end-to-end) | 1–2 days |
| First 10 furniture sprites (Phase-1 set, Report 02) | 1 week (auto + manual) |
| Full Phase-1 lab scene playable | 2–3 weeks |
| Full 50-furniture taxonomy as sprites | 2–3 months at 5 sprites/week |

Front-load the **Phase-1 set of 10** (Report 02 §3). If those work in the engine and feel right, the rest is grinding through the same pipeline.

---

## 10. The recursive trick

Once you have a working pixelation pipeline and a database of historical images, run the pipeline on **the user's existing 51 Atalanta Fugiens emblem images** (already in Claudiens). That gives you 51 ready-made *level backgrounds* — each emblem becomes a stage in the beat-em-up, with the cascading lab disasters playing out against the woodcut as backdrop.

Cost: hours, not weeks. Value: the entire Atalanta Fugiens corpus becomes the game's level select screen, every emblem becomes a beat-em-up arena, and the scholarly project and the game project become the same artifact viewed at different resolutions.

That is the synthesis the user has been circling for 17 years.
