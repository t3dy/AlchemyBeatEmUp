# ARTASSETS.md — Tools & Hacks for Making Game Art From Historical Images

A working list of free (or one-time-purchase) tools for building NES/SNES-style game art from the alchemical image database. Organized by what you're trying to do, not by tool. Every link below points to something that runs locally or is free to use; when paid alternatives are listed, they're flagged.

For the high-level strategy, see [SPRITE_QUALITY_PLAN.md](docs/reports/SPRITE_QUALITY_PLAN.md). This file is the toolbox.

---

## 1. Pixel art editors

The thing you actually paint sprites in. Aseprite is the standard; the others have niche uses.

| Tool | Cost | Notes |
|---|---|---|
| **Aseprite** | $20 one-time on Steam/itch | Industry standard. Onion skinning, animation timeline, Lua scripting, palette mgmt. **Or compile [the source](https://github.com/aseprite/aseprite) yourself for free.** |
| **LibreSprite** | Free | Fork of pre-paid Aseprite. 95% feature parity. https://libresprite.github.io/ |
| **Piskel** | Free, browser | Quick sketches. https://www.piskelapp.com/ |
| **GraphicsGale** | Free | Mid-2000s era, Windows. Still good for tile work. https://graphicsgale.com/us/ |
| **Pixelorama** | Free, OSS | Godot-based; multi-platform. https://orama-interactive.itch.io/pixelorama |
| **Krita** | Free, OSS | Not pixel-specific but has pixel-art mode + great brush engine. https://krita.org/ |
| **GIMP** | Free, OSS | Heavy but everything. With Pencil tool + 1px grid + indexed mode. |
| **PyxelEdit** | $9 | Designed for tilemap creation. https://pyxeledit.com/ |

**Tilemap and level design:**
- **Tiled** (free, OSS) — the standard for 2D level/tilemap editing. https://www.mapeditor.org/
- **LDtk** (free) — modern tile editor with auto-tiling and entities. https://ldtk.io/

---

## 2. Free AI image generation (local, pixel-art-aware)

These run on your own GPU. Local = no API cost, no rate limits, no data leaving your machine.

### Stable Diffusion stack

- **ComfyUI** — node-based UI, the most flexible. https://github.com/comfyanonymous/ComfyUI
- **Automatic1111 / Forge** — webUI, beginner-friendlier. https://github.com/AUTOMATIC1111/stable-diffusion-webui
- **InvokeAI** — polished, has a "studio" UI. https://github.com/invoke-ai/InvokeAI

### Pixel-art-specific LoRAs (stack on top of SD/SDXL)

All free on Hugging Face / Civitai. Search by name:

- **PixelArtRedmond** (SDXL) — the most reliable pixel art LoRA. https://huggingface.co/artificialguybr/PixelArtRedmond
- **All-In-One-Pixel-Model** — base SD 1.5 retrained on pixel art
- **pixel-art-xl** — alternate SDXL Lora
- **16-bit-snes-style** — Civitai community Lora targeting Super Nintendo era
- **NES-Punk-Style** — for grimier 8-bit aesthetic

### Image-to-image with strict control

The killer feature for this project: feed the historical engraving as a **control image**, generate pixel art that matches its silhouette and composition.

- **ControlNet Lineart** — extracts line art from your engraving, then SD redraws inside those lines. Use the `lineart_anime` or `lineart_realistic` preprocessor. https://huggingface.co/lllyasviel/sd-controlnet-canny
- **ControlNet Canny** — like above but uses Canny edge detection. Faster, cruder.
- **ControlNet Depth** — gives sprites a 2.5D feel from a 2D source.
- **IP-Adapter** — pass an image as a "style prompt" alongside text. https://github.com/tencent-ailab/IP-Adapter

**Recipe for converting an engraving to a pixel sprite:**
1. Load source engraving in ComfyUI
2. Apply ControlNet Lineart preprocessor → get clean line art
3. Run SDXL + PixelArtRedmond LoRA, conditioned on the lineart
4. Prompt: *"16-bit SNES sprite of a green lion devouring the sun, transparent background, 64x64 pixel art, limited 16-color palette, crisp pixel edges, in the style of Final Fantasy V monsters"*
5. Generate 4–8 variants
6. Pick the best, hand-fix in Aseprite (~5 min)

### Newer alternatives

- **FLUX.1 [schnell]** — open-weights, free; quantized models run on 8GB VRAM. https://huggingface.co/black-forest-labs/FLUX.1-schnell
- **SD 3 Medium** — Stability AI's 2024 release. Free for non-commercial; commercial license cheap.

### Web-based pixel-art tools (no local GPU needed)

- **Pixela.io** — free tier, generates pixel art from text. https://pixela.io/ (paid for high-volume)
- **PixelLab.ai** — free trial, character-focused. https://www.pixellab.ai/
- **Retrodiffusion.ai** — free tier. https://www.retrodiffusion.ai/
- **DALL-E 3 via Bing Image Creator** — free, no install. Less precise than SD+ControlNet for specific source matching.

---

## 3. Subject isolation and segmentation

Stripping the background off so only the figure remains.

- **rembg** (Python OSS) — `pip install rembg`, U²-Net underneath. Best zero-config tool. https://github.com/danielgatis/rembg
- **SAM (Segment Anything Model)** — Meta's foundation model. Click on subject, get mask. https://github.com/facebookresearch/segment-anything
- **SAM2** — newer, supports video/temporal. https://github.com/facebookresearch/sam2
- **BackgroundMattingV2** — better for portraits with hair. https://github.com/PeterL1n/BackgroundMattingV2
- **GIMP's foreground-select tool** — manual interactive, quick for one-offs.
- **Krita's smart fill** — interactive masking.

**Hack:** for engravings where rembg confuses cross-hatched background with subject, run a **median filter pre-pass** (blurs cross-hatch into smooth gradients) before rembg.

---

## 4. Line art extraction & vectorization

Useful for cleaning up engravings before pixelation, or for going "engraving → SVG → re-rasterize at target size."

- **Inkscape** (free, OSS) — has "Trace Bitmap" for image → SVG. https://inkscape.org/
- **VTracer** (free CLI) — fast, clean SVG output. `cargo install vtracer`. https://github.com/visioncortex/vtracer
- **Potrace** (free, classic) — black-and-white tracer. https://potrace.sourceforge.net/
- **Adobe Illustrator** — paid, gold standard.
- **Vectornator** — free on iPad/Mac.

**ControlNet's `lineart` preprocessor** also exports clean line drawings standalone — useful even if you're not using SD afterward.

**Hack:** vectorize an engraving, simplify paths heavily in Inkscape (Path > Simplify, Ctrl-L several times), re-rasterize at 64×64 — gives you a clean low-res "interpretation" without dithering.

---

## 5. Palette tools

Forcing your art onto a tight palette is how it stops looking like a JPEG and starts looking like a NES sprite.

- **Lospec.com** — huge community library of game palettes. The "Smoke and Vitriol" palette in this repo is hand-rolled, but Lospec has dozens of comparable ones (NES (54), SNES (256), GameBoy (4), PICO-8 (16), AAP-64, Endesga 32, Resurrect 64, SLSO8, etc.). https://lospec.com/palette-list
- **Coolors.co** — palette generator from a base color. https://coolors.co/
- **Adobe Color** — color theory tools. https://color.adobe.com/
- **Aseprite palette tools** — built-in remap, rotate, fill, generate-from-image
- **ImageMagick palette remap** (CLI):
  ```bash
  magick input.png +dither -remap palette.png output.png
  ```
  Forces an image onto an arbitrary palette without dithering.

---

## 6. Background and tile generation

For arena floors, walls, distant scenery — things you tile or repeat.

### Procedural / deterministic

- **WaveFunctionCollapse (WFC)** — constraint-based pattern generation from a small input tile. Genuinely magical. https://github.com/mxgmn/WaveFunctionCollapse
- **G'MIC** — 1000+ filters for GIMP/Krita including pattern generators, mosaics, oil-paint, etc. https://gmic.eu/
- **Substance Designer** — paid, AAA. **Free alt: Material Maker** (Godot-based, OSS). https://www.materialmaker.org/
- **Texture Generator** — itch.io has many small free tools.

### Tessellation hacks with ImageMagick

- Make a tileable texture from any image:
  ```bash
  magick input.png -roll +50%+50% -channel A -evaluate set 100% input_rolled.png
  # then blend the seam manually or use -seamless mode
  ```
- Generate fractal noise (Perlin):
  ```bash
  magick -size 256x256 plasma:fractal -blur 0x2 -level 30%,70% noise.png
  ```

### From your existing image database

- **Crop manuscript margins** (page edges, rule lines, engraving borders) → tileable parchment / brick / stone textures
- **Crop a single hatched region** from an engraving → tileable wall texture for the brick athanor
- **Khunrath foldouts** are visually rich enough to crop ~10 different textures from one image

---

## 7. Upscalers (paradoxically useful)

For when your historical scan is too small for ControlNet to give clean lines: upscale FIRST, then process.

- **Real-ESRGAN** (free, OSS) — best general upscaler. https://github.com/xinntao/Real-ESRGAN
- **waifu2x** (free, OSS) — anime/illustration-tuned. https://github.com/nagadomi/waifu2x
- **chaiNNer** (free, OSS) — node-based image processing including upscalers. https://github.com/chaiNNer-org/chaiNNer
- **Upscayl** (free desktop app) — friendly UI for ESRGAN models. https://github.com/upscayl/upscayl

**Use case:** a 600px scan from an Internet Archive plate is too small for ControlNet to produce clean line art. Upscale to 2400px with Real-ESRGAN first, then run the SD pipeline.

---

## 8. Sprite sheets, animation, packing

- **Aseprite** — built-in animation timeline + sprite sheet export
- **TexturePacker** — paid, the standard for sheet packing. **Free alt: Aseprite's CLI export, or `texpac` CLI.**
- **DragonBones** (free) — skeletal/bone animation for 2D. https://docs.egret.com/dragonbones/en
- **Spine** — paid, AAA. Can animate sprite-mesh deformation.
- **OpenToonz** (free, OSS) — what Studio Ghibli uses. https://opentoonz.github.io/e/

**For your use case** — the cascading-disaster mechanic needs a lot of "destruction frame" animations (crucible cracking, alembic shattering). Aseprite's onion skinning is the right tool. Plan: 4 destruction frames per Phase-1 furniture asset = 40 frames hand-pixeled. ~1 day of focused work per asset.

---

## 9. Specifically for "engraving → NES sprite" workflows

These are pipelines combining the above tools, ordered by quality (and effort):

### Workflow A: 100% deterministic (no AI)

```
historical scan
  → median filter (kill cross-hatch)
  → contrast stretch
  → posterize (3-bit per channel)
  → resize LANCZOS to 64×64
  → quantize to 16-color palette, no dither
  → manual hand-fix in Aseprite (cleanup outline, fix silhouette)
```

This is what `08_classify_and_repixelate.py` already does. Output: usable but not pretty.

### Workflow B: Vectorize-then-re-render

```
historical scan
  → rembg (isolate subject)
  → VTracer (SVG line art)
  → Inkscape (manual cleanup, simplify paths)
  → re-rasterize at 64×64
  → quantize to game palette
  → manual cleanup in Aseprite
```

Cleaner output for figures with strong silhouettes (animals, single human poses). 30 min/asset.

### Workflow C: AI-assisted redraw

```
historical scan
  → rembg (isolate)
  → upscale to 2048px (Real-ESRGAN)
  → ControlNet Lineart (extract clean line drawing)
  → SDXL + PixelArtRedmond LoRA, conditioned on lineart
  → prompt: "16-bit SNES sprite of <claude-vision-caption>, ..."
  → generate 6–10 variants at 1024px
  → pick best
  → downsample to target size, quantize
  → manual cleanup in Aseprite
```

Best output. ~10 min/asset (mostly GPU time + 5 min cleanup). Requires GPU.

### Workflow D: Hand-pixel using engraving as reference

```
open scan in Aseprite as reference layer (alpha 30%)
new layer at target size (64×64)
trace silhouette in pure black
fill base colors (3 per material)
shade (1 highlight + 1 shadow)
test silhouette: invert colors, can you tell what it is? if no, redo
animate if needed
```

Highest quality. 4–8 hr/asset. The only path to "real NES game" feel.

---

## 10. Style hacks (creative chaos)

Things you can try that are weird and might be great.

### Posterize-via-paint-effect

```bash
magick input.jpg -paint 5 -posterize 4 output.png
```
Gives an "oil-paint" feel before quantize. Reduces engraving texture to broad color blobs.

### Mosaic / cluster

```bash
magick input.jpg -scale 5% -scale 2000% mosaic.png
```
Aggressive blocky look. Then quantize to 8 colors → blocky abstract.

### Dithering as a creative choice

For "haunted alchemy" aesthetic: USE the dither, but make it a checkerboard pattern (Bayer 4x4) instead of Floyd-Steinberg. Aseprite has built-in dither patterns; ImageMagick:
```bash
magick input.jpg -ordered-dither o4x4 -monochrome output.png
```
Pure 1-bit Bayer dither. Looks great for ghosts, shadows, vapor effects.

### Chromatic aberration

For "esoteric tome" UI: split RGB channels and offset by 1px each.
```bash
magick input.png \( +clone -channel R -evaluate set 0% +channel \) \
              \( +clone -channel G -evaluate set 0% +channel -roll +1+0 \) \
              \( +clone -channel B -evaluate set 0% +channel -roll +2+0 \) \
              -compose Plus -composite chromatic.png
```

### Glitch / corruption (for boss attacks)

- **glitchy** (Python) — https://github.com/Kareeeeem/jpglitch
- Or just `cat sprite.png garbage.bin > corrupted.png` — true random byte corruption, looks "Glitch Art" if you crop right

### Tarot / esoteric framing

- Use **G'MIC's "Heraldic Shield" filter** to put any sprite inside a coat of arms / cartouche frame
- Use **GIMP's "Old Photo" filter** (bundled) for sepia frame around character portraits

---

## 11. Free game-asset libraries (drop-in or reference)

For furniture you don't want to make from scratch:

- **OpenGameArt.org** — CC-licensed sprites by category. Search "alchemy", "medieval", "potion". https://opengameart.org/
- **Itch.io free assets** — https://itch.io/game-assets/free
- **Kenney.nl** — massive free CC0 asset library. Pixel and 3D. https://kenney.nl/assets
- **Pixilart community** — https://www.pixilart.com/
- **Sprite Resource** — ripped sprites from existing games (legal gray; reference only). https://www.spriters-resource.com/
- **CraftPix.net** — paid + free pixel-art. https://craftpix.net/freebies/
- **Free Pixel Art Kit** by 0x72 — solid generic medieval pixel pack. https://0x72.itch.io/

For a Phase-1 prototype, you can drop in Kenney furniture sprites for things you don't have hand-pixeled yet, then replace as you produce hand-art. No legal/license issues — Kenney is CC0.

---

## 12. Sound + atmosphere (parallel idea, not strictly art)

Since the user's design draws on Atalanta's fugues:

- **MilkyTracker** (free) — chiptune tracker. Atalanta fugues → MIDI → MilkyTracker → 8-bit music for the game. https://milkytracker.org/
- **Bosca Ceoil** (free) — friendly chiptune composer. https://boscaceoil.net/
- **LMMS** (free, OSS) — full DAW. https://lmms.io/
- **Famitracker** (free) — NES-authentic chiptune tracker. http://famitracker.com/
- **sfxr / bfxr / jsfxr** — generate retro sound effects. https://sfxr.me/

The cascade-engine sound design is its own asset workflow — not in scope here, but parallel.

---

## 13. Recommended starter setup (for someone with 0 setup)

If the user wants to pick this up tomorrow with zero existing tools:

| Step | Time | Tool | Cost |
|---|---|---|---|
| 1 | 10 min | Install Aseprite (or LibreSprite) | $20 / free |
| 2 | 15 min | Install Inkscape | free |
| 3 | 10 min | Install ImageMagick | free |
| 4 | 30 min | Install Krita + G'MIC plugin | free |
| 5 | 5 min | `pip install rembg pillow numpy scipy` | free |
| 6 | (skip if no GPU) | Install ComfyUI + SDXL + PixelArtRedmond | free, GPU helps |

Total: 1 hour, $20 max, and you have everything needed for Workflows A, B, and C.

---

## 14. Specific to this project's existing assets

You already have:

- **324 historical scans** in `staging/raw_images/` (filtered to ~189 figures)
- **The Smoke and Vitriol palette** in `docs/assets/01_PALETTE.md` (importable to Aseprite as `.gpl`)
- **`08_classify_and_repixelate.py`** running Workflow A on autopilot

The next-day moves with the highest leverage:

1. **Open one image in Aseprite** with the locked palette loaded. Trace silhouette over it. See if you like the result. (1 hour test of Workflow D.)
2. **Try ComfyUI + ControlNet on a Lambsprinck figure** (the unicorn/stag, or the dragon-vs-lion). Compare the AI-generated pixel art to your hand trace. Decide which is your aesthetic.
3. **Crop a single brick texture** from the Khunrath Amphitheatrum foldout, save as 32×32, tile it. Now you have an athanor wall background.

Three small wins that reveal the right path before committing to a 100-asset workflow.

---

## 15. The short list

If you read nothing else above, install these three tools tonight:

1. **Aseprite** — paint pixels
2. **rembg + Pillow** — already half-installed, just `pip install rembg`
3. **ComfyUI + PixelArtRedmond LoRA** — local AI redraw, no API key needed

Three tools, free except $20 for Aseprite, covers 90% of the asset workflow.
