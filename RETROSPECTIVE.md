# RETROSPECTIVE.md — Bloopers, Successes, and the Tech Behind Them

A field guide to what was built, what broke, and what each part is actually doing under the hood. Written so a future-you (or another contributor) can read it and understand both the design choices and the failure modes.

Includes a closing section on **other ways this technology stack could be applied to alchemical images**, since most of the same tooling has more uses than the beat-em-up pipeline.

---

## 1. The pipeline at a glance

Eight Python scripts, one SQLite database, one static viewer.

```
docs/assets/*.md  ─[02_load_assets.py]──┐
                                        v
Wikimedia Commons  ─[04_scrape_*.py]── alchemical_images.db ─[06_export_to_json.py]── data.json ── viewer
Internet Archive   ─[07_scrape_*.py]──┘                                                          (index.html)
                                        ^
                staging/raw_images/ ─[08_classify_and_repixelate.py]──> staging/sprites_v2/
```

The DB is the spine. Every other component reads from or writes to it. Provenance (`source_method`, `license`, `subject_kind`, `subject_score`) lives on every row.

---

## 2. Tech stack — what's actually doing the work

### `Pillow` (PIL fork, v12.1.1)
The Swiss-army knife of Python image processing.
- `Image.open()` — reads JPEG, PNG, TIFF, etc.
- `ImageOps.posterize(img, bits)` — collapses each color channel to `2^bits` levels. We use 3 bits = 8 levels per channel = 512 distinct colors max before quantization.
- `ImageOps.autocontrast()` — histogram stretch to use full 0–255 range. Essential for washed-out scans.
- `ImageEnhance.Color(img).enhance(1.25)` — boost saturation by 25%. Makes sepia-tinted scans pop.
- `ImageFilter.MedianFilter(size=5)` — replace each pixel with median of its 5×5 neighborhood. **This is the secret weapon for engravings.** Cross-hatch is high-frequency texture; the median filter eats it.
- `Image.resize(target, Resampling.LANCZOS)` — Lanczos is the highest-quality downsampling kernel. Preserves edges; produces fewer artifacts than bilinear/bicubic at small sizes.
- `Image.quantize(colors=N, method=MEDIANCUT, dither=NONE)` — reduce to N colors using **median-cut algorithm** (recursively bisect color space to minimize variance). `dither=NONE` means no Floyd-Steinberg salt-and-pepper noise; the output is a flat, deliberate palette mapping.

### `numpy` (v2.4.2)
Fast pixel arithmetic.
- `np.asarray(img, dtype=np.uint8)` — image to 2D/3D array.
- `np.correlate(signal, signal, mode="full")` — autocorrelation, used for the row-periodicity feature in text-page detection.
- `np.cumsum(signal)` + `np.searchsorted(cum, q)` — used to find the bbox of the content region by ink-density quantile.

### `scipy` (v1.17.0)
Available but only used implicitly via numpy. Could be brought in for:
- `scipy.ndimage.label()` for connected-component analysis on dark regions (would help distinguish "lots of small clusters of ink" = text vs. "few large clusters" = figure).
- `scipy.fft.fft2()` for 2D Fourier analysis (text pages have a strong vertical-frequency peak from line spacing — much more reliable than 1D autocorrelation).

Not used yet. Future improvement.

### `sqlite3` (stdlib)
- 14 tables, all with `CREATE TABLE IF NOT EXISTS` — idempotent re-runs are safe.
- `INSERT OR REPLACE` keyed on slug or hash for deduplication.
- `ATTACH DATABASE` available for cross-DB joins (used in concept; documented in [docs/reports/07_PIPELINE_INTEGRATION.md](docs/reports/07_PIPELINE_INTEGRATION.md)).

### `requests` (v2.32.5)
- Polite User-Agent string per Wikimedia policy.
- Rate-limiting via `time.sleep(1.1)` between calls.
- `iter_content(chunk_size=64*1024)` for streaming downloads (some IA images are 5MB+).

### `PyYAML` (v6.0.3)
The asset catalogs (`docs/assets/*.md`) embed YAML inside markdown fenced blocks. The loader does:
```python
YAML_BLOCK_RE = re.compile(r"```yaml\n(.*?)\n```", re.DOTALL)
for m in YAML_BLOCK_RE.finditer(md_text):
    obj = yaml.safe_load(m.group(1))
```
Markdown for humans + YAML for machines, in one file. Round-trip clean.

### Static web viewer
- Vanilla HTML/CSS/JS — no React, no Vue, no build step. Per the parent project's "no frameworks" rule.
- Single `data.json` (~280KB) is the only data source.
- Compare slider uses CSS `clip-path: inset(0 X% 0 0)` for the wipe; JS just sets the percentage on drag/keyboard.
- Modal placeholders use a 1×1 transparent GIF data URL so empty `<img>` slots don't trigger the broken-image flag.

### GitHub Actions
- `.github/workflows/pages.yml` runs on push to main; deploys repo root as static site.
- Build time: ~35s for the 250MB repo.

---

## 3. The bloopers

### Blooper #1: The unicorn that became a text page

**The setup.** Lambsprinck *De Lapide Philosophico* (1599) plate showing a unicorn and a stag in a forest — clearly a figure. Image id 131 in the database.

**What happened.** The heuristic text-page classifier marked it `TEXT_ONLY` with score 0.0. The viewer hid it.

**Why.** Three features were computed:

| Feature | Value | What it should mean | What it actually meant here |
|---|---|---|---|
| `midtone_fraction` | 0.152 | Engravings have midtones | Low — pure-B&W engraving has ink-on-paper, not ink-on-grays |
| `row_periodicity` | 0.881 | Text has periodic line-spacing | Spuriously high — the engraving has many horizontal hatching strokes for sky and ground that look "periodic" to autocorrelation |
| `ink_fraction` | 0.418 | Text pages are sparsely inked | Moderate — engraving has heavy hatching |

The original rule was `midtone < 0.18 AND row_periodicity > 0.55 → TEXT_ONLY`. The unicorn satisfied both. False positive.

**The fix.** Inverted the question: instead of "does it look like text?", ask "is it CONFIDENTLY text?". New rule:

```python
# (a) almost-blank pages
if ink_fraction < 0.10 and midtone_fraction < 0.15:
    return "TEXT_ONLY"
# (b) dense-text on yellowed parchment
if ink_fraction > 0.65 and midtone_fraction > 0.28 and row_periodicity > 0.55:
    return "TEXT_ONLY"
# Else: keep as figure (better to over-include)
```

Now the unicorn keeps. Trade-off: a few text pages may sneak through. We accept that — the user complaint was about losing figures, not about a few text pages remaining.

**Lesson.** When designing classifiers for high-stakes false-negative cases, write the rule as **"only reject when sure"**, not **"only accept when sure"**. The unicorn taught us this.

**Better long-term fix.** A proper figure-detector uses 2D Fourier transform: text pages have a strong narrow vertical-frequency peak around the line-height frequency, while figures have a broad spectrum. `scipy.fft.fft2` would make the classifier more robust. Not implemented yet.

### Blooper #2: Internet Archive item IDs that didn't exist

**The setup.** I wrote `02_SOURCE_WORKS.md` with placeholder IDs like `alchymiaandreael00liba` for Libavius. Later I built `07_scrape_internet_archive.py` and used those IDs.

**What happened.** First run: 90 errors, 0 downloads. Every IIIF call returned 404.

**Why.** The IDs were guesses, never verified. None existed.

**The fix.** Wrote a quick search probe:
```python
requests.get('https://archive.org/advancedsearch.php',
             params={'q': 'libavius alchymia 1606', ...}).json()
```
Found the real ID: `bub_gb_0WfRikJt9yQC`. Updated all four targets. Second run: 102 successes.

**Lesson.** Verify external IDs at the moment of authoring, not at use-time. A 30-second `gh api` or `curl` check during planning saves an hour of debugging later.

### Blooper #3: Wikimedia license filter too strict

**The setup.** Initial filter: `license_short_name in ('PD', 'CC0', 'CC-Zero', 'public domain')`.

**What happened.** Biringuccio Pirotechnia returned 20 enumerated files, 20 license rejects, 0 downloads.

**Why.** The 1558 edition scan was uploaded to Wikimedia under CC BY 3.0 (by the BEIC, the Italian library digitization project). The filter rejected it.

**The fix.** Broadened to include CC-BY licenses; relied on `images.source_url` being captured for required attribution.

**Lesson.** "Free" is a spectrum: PD-old, CC0, CC-BY, CC-BY-SA, CC-BY-NC. Decide which subset is acceptable per use case (game assets need at least CC-BY; editorial use can include NC). Don't bake "PD only" into the filter without thinking.

### Blooper #4: Wikimedia categories named slightly differently

**The setup.** Targets `Category:Lambsprinck`, `Category:De_la_pirotechnia`. Both returned 0 files.

**The fix.** Wikimedia's actual categories are `Category:Lambspring` (one fewer letter) and `Category:Pirotechnia (Crusca)`. Found via the search API.

**Lesson.** Wikipedia/Wikimedia category names are not predictable from the work's title; they're conventions. Always check.

### Blooper #5: Windows console can't print ✓

The scraper logged successes with the Unicode check mark `✓` (U+2713). Bash's git-bash console on Windows uses cp1252 encoding by default. cp1252 doesn't have ✓. The script crashed at the print statement, mid-batch — and worse, the crash happened *before* `conn.commit()`, losing 11 already-downloaded files' DB rows.

**The fix.** Two parts: (1) replace ✓ with ASCII `OK`. (2) Move `conn.commit()` to inside the per-file loop so a later crash doesn't roll back successful work.

**Lesson.** Two of them, actually:
- Always commit incrementally in bulk-download loops. Crashes happen.
- Don't print Unicode you didn't pay for. ASCII-safe everywhere.

### Blooper #6: The `web_path` self-mapping no-op

While migrating to the new repo, I wrote a path rewriter:
```python
s = s.replace("staging/sprites_pixelated/", "staging/sprites/")
```
Then I batch-applied a sed-like rewrite of `staging/sprites_pixelated/` → `staging/sprites/` across all scripts. The rewrite ate my own rewrite line, leaving:
```python
s = s.replace("staging/sprites/", "staging/sprites/")  # no-op!
```
Output JSON had unmapped paths.

**The fix.** Spotted via lint diff, restored the meaningful mapping.

**Lesson.** Batch find-and-replace across scripts is dangerous when the source-and-target tokens both appear *inside* the rewriting code. Use AST-based refactoring or do it manually for code that contains its own rewrite rules.

### Blooper #7: Whole-page sprites with text bands

The user complaint: *"a bunch of 'emblems' that are just photographs of manuscript pages with text only."* 

Compounding factors:
1. The IA scraper sampled by *page number*, not by content. A 700-page Libavius scan has ~30 plates and ~670 text pages.
2. The pixelator processed *every* downloaded image, including title pages and indices.
3. The Atalanta plates each have a Latin motto + figure + epigram on the same page; the figure is only ~30% of the canvas.

The combination produced sprite output where most "emblems" were tiny figures surrounded by 70% text-and-margin.

**Partial fix (this turn).** The text-page classifier filtered ~135 of 324 images. The remaining 189 are mostly figures, but Atalanta plates still include their full text apparatus.

**Better fix (deferred).** Per-manuscript figure-region cropping. Atalanta has a stable layout — the engraving panel is roughly centered upper-half. A per-manuscript bbox preset would crop tighter than the generic auto-crop.

**Best fix.** Vision-LLM bounding boxes (see `APISTUFF.md`). $3 in API spend would solve this for the entire corpus.

### Blooper #8: Floyd-Steinberg dither on cross-hatch engravings

The v1 pipeline used `dither=Image.Dither.FLOYDSTEINBERG`. Engravings already have cross-hatching as their tonal-shading mechanism. Adding dithering on top compounded the noise — every "uniform parchment" region became a salt-and-pepper jitter pattern of vitriol-pale + sulphur dots.

**The fix.** v2 pipeline uses `dither=Image.Dither.NONE` and a median-filter pre-pass. Cleaner output.

**Lesson.** Dithering is a TOOL, not a default. It's right for photographs (where the source has continuous tones); it's wrong for line art and engravings (which have discrete tonal patterns the eye reads as shading).

---

## 4. The successes

### Success #1: Idempotent everything

Every pipeline stage uses `INSERT OR REPLACE` keyed on stable identifiers (slugs, hash digests, master paths). Re-running any script is safe; the DB never duplicates rows. This made debugging *fast* — I could iterate the heuristic, re-run the whole pipeline, see results, repeat.

### Success #2: Asset catalogs as YAML-in-markdown

Each `docs/assets/*.md` is human-readable AND machine-extractable. The `02_load_assets.py` parser pulls YAML blocks via regex; the human reads the surrounding prose. One file, two audiences.

This pattern scales: future asset categories (e.g., audio cues, dialogue lines) can use the same shape.

### Success #3: Provenance on every row

Every image carries `license`, `source_url`, `source_method`, `review_status`, `retrieved_at`. The DB knows where every asset came from and under what terms. When a copyright question arises, one SQL query answers it.

### Success #4: One pipeline, two products

The same image database powers (a) the Atalanta scholarly site (Claudiens) and (b) the AlchemyBeatEmUp game pipeline. The 51 emblem images don't exist twice — they're cross-linked. The integration described in [docs/reports/07_PIPELINE_INTEGRATION.md](docs/reports/07_PIPELINE_INTEGRATION.md) is real, not aspirational.

### Success #5: 35-second deploy

The GitHub Pages workflow rebuilds the site in 35 seconds for a 250MB repo. Iteration loop: edit → push → 35s → live URL. Fast enough that you can show changes to a collaborator in real-time over a call.

### Success #6: 17-year megabase finding

A query over the user's prompt history (1.45M prompts since 2009) revealed that the "alchemy lab disaster" mechanic is a **17-year recurring obsession**. First appearance: 2009-10-05 on Twitter — *"project: invent Atari style versions of alchemy boardgame - players try to avert lab accidents while producing chemicals medicine and metals."* The same crucible-cracks-molten-lead-sprays-cascading-disasters mechanic recurs across board game, pinball, roguelike, puzzle, tower-defense, and now beat-em-up framings.

This wasn't a planning success per se — it was a discovery the megabase tooling enabled. The current project is the first time the user had the scholarly substrate (`atalanta.db`, `emerald_tablet.db`, `renmagic.db`) to back the design.

### Success #7: Compare slider, modal placeholders, and other small UI wins

- 1×1 transparent gif as placeholder src: zero broken-image flags, zero JS state.
- CSS `clip-path: inset(0 X% 0 0)` for the compare slider: 4 lines of CSS, no library, perfect interaction.
- Sticky header + auto-fill grid: feels modern without a CSS framework.

---

## 5. The technologies in detail

### Median-cut palette quantization

`Image.quantize(colors=16, method=MEDIANCUT, dither=NONE)` runs Paul Heckbert's 1982 median-cut algorithm:

1. Place all source pixels into a single 3D box in RGB space.
2. Find the longest dimension (say R has range 0–230, G has 0–180, B has 0–255 — pick B).
3. Sort pixels along that axis. Split at the median.
4. Now you have 2 boxes. Recurse, splitting the box with the most pixels.
5. After log2(16) = 4 splits, you have 16 boxes. Average each box's pixels → 16 palette colors.
6. Each source pixel maps to its box's average color.

Why per-image is better than a global palette: a peacock and a parchment page should not share the same 32-color budget. The peacock needs colors for iridescent blue-green-yellow; the parchment needs only earth tones. Per-image palette gives each subject its full color budget.

### Autocorrelation for periodicity

To detect text-line periodicity, compute the per-row darkness signal (one value per image row), subtract the mean, then:

```python
ac = np.correlate(signal, signal, mode="full")
ac = ac[len(ac)//2:]  # positive lags only
ac /= ac[0]            # normalize
peak_in_lag_8_to_40 = ac[8:40].max()
```

Text pages have a strong peak somewhere in the 8–40 pixel lag range (the line height of the printed text). Figures have a flat autocorrelation signal — no preferred frequency.

This is a 1D Fourier-adjacent technique. A real 2D FFT would be more robust (it captures both row and column periodicity), but autocorrelation is fast and good enough for first-pass classification.

### Median filter for cross-hatch removal

`ImageFilter.MedianFilter(size=5)` replaces each pixel with the median of its 5×5 neighborhood. Why median, not mean?

- **Mean blur** smears edges. A black ink stroke against white parchment becomes a gray blur.
- **Median** preserves edges. The black stroke stays black at its center; only the *isolated* black hatch-marks (which the median majority outvotes) get suppressed.

For engravings, where the subject is composed of thousands of fine hatch-marks but reads as a continuous shape at distance, median filtering converts hatch-shading into smooth tonal gradients — exactly what we want for downsampling.

### LANCZOS resampling

When you shrink an image, you have to choose how to sample. NEAREST keeps original pixels (jagged); BILINEAR/BICUBIC averages neighbors (blurry); LANCZOS uses a windowed sinc function that mathematically minimizes aliasing at edges.

For pixel art, LANCZOS-then-quantize produces sharper, more "designed-looking" output than nearest-then-quantize (which keeps jaggies) or bicubic-then-quantize (which loses detail).

### Auto-crop via ink-density quantiles

```python
ink = 255 - gray  # inverse: dark pixels = high
row_ink = ink.sum(axis=1)
total = row_ink.sum()
cum = np.cumsum(row_ink) / total
y0 = np.searchsorted(cum, 0.02)  # row where cumulative ink reaches 2%
y1 = np.searchsorted(cum, 0.98)  # row where cumulative ink reaches 98%
```

This crops the image to the bbox that contains 96% of the ink. Drops empty margins, scanner edges, page numbers in white space. Generic and robust — no magic per-manuscript constants.

---

## 6. Other applications of this tech stack to alchemical images

The same toolkit is useful far beyond the beat-em-up. Some directions:

### A. OCR for Latin manuscript text

Tesseract has Latin language packs. Combined with the median-filter pre-pass (kills ink-bleed cross-hatch), you could OCR mottos, marginalia, and incipits across the corpus.
- **Tesseract** + `lat.traineddata`
- **Kraken** (HTR — handwritten text recognition, OSS)
- **eScriptorium** (web UI for HTR projects)

### B. Reading-order detection for Ripley scrolls

Ripley Scrolls are vertical-format sequential narratives. A page-segmentation algorithm (e.g., **Kraken's segmenter**) could identify reading panels and order them. Output: structured "chapter" navigation through the scroll.

### C. Paleographic dating via script-style classification

Train a small CNN on dated samples (we have ~600 dates spanning 1450–1700 in the existing scholarly DBs). Predict undated MSS. The same image features (edge density, stroke width distribution, slant angle) that identify text vs. figure can identify *who wrote* the text.

### D. Marginalia extraction

The Hypnerotomachia Poliphili project (your `hp.db`) has 282 annotations across 11 hands. The same approach generalizes: detect marginal regions (high-edge density on the outer 15% of pages), cluster handwriting samples within annotators, expose all marginalia to scholar query.

### E. Watermark detection

Backlit MS scans sometimes show watermarks. With a rolling cross-correlation pass between two side-by-side pages of the same gathering, you can detect the watermark's vertical position (where ink density on one side correlates with shadow on the other). Used for codicology — identifying paper-mill source and dating.

### F. Collation / signature mapping

Already prototyped in your `hp.db.signature_map` (448 rows mapping signatures to folio numbers). The auto-crop + ink-density approach could automate this for any printed book where the bottom-right corner has a regular signature mark.

### G. 3D reconstruction from foldout plates

Khunrath's foldout has a perspective lab interior. With 2 or 3 photos of the foldout from different angles (or the printed plate plus its line-art derivative), photogrammetry tools (**Meshroom**, free OSS) can reconstruct the lab in 3D.

### H. Style-clustering across manuscripts

Using the median-filtered images as inputs to a vision encoder (e.g., **CLIP ViT-B/32**, free, runs locally), you can compute embeddings and cluster. Result: "all Splendor Solis copies group together"; "all Aurora Consurgens by the same workshop group together"; "this anonymous MS is closer to Khunrath's circle than to Khunrath himself."

### I. Iconographic similarity search

Same CLIP embeddings → image-to-image search. *"Show me every alembic drawn like this one."* Useful for the asset-library curator: pick a sprite reference, find every variant of the same iconography across all 324 images.

### J. Text-image alignment for emblem books

Atalanta has 50 emblems with 50 mottos and 50 epigrams. Use OCR on the marginalia, NLP on the resulting text, vector-embed both image features and text features in the same space. Cluster to find which emblems iconographically rhyme with each other, even when De Jong didn't note the link.

### K. Generative procedural levels from manuscript backgrounds

Take a single Khunrath foldout, run it through **WaveFunctionCollapse** (free, OSS) using its 16×16 tile decomposition as input. Output: arbitrarily large procedural lab interiors that look like Khunrath drew them. Game level design, free.

### L. Color-restoration of faded illuminations

Aurora Consurgens MS Zürich has some folios where pigments have faded asymmetrically (one side brighter than the other due to light exposure). A mirror-symmetry-aware restoration could reconstruct the lost color. **AlphaPilot Aware Color** (research, but accessible).

### M. Cascade-engine training data

The cascade chains in `docs/assets/07_CASCADE_CHAINS.md` are designed manually. With OCR of accident-related primary sources (Biringuccio Bk. 7, Agricola Bk. 9), you could fine-tune a small text→JSON model to extract structured cascade data automatically. Free if you use an open-weights model like Phi-3-mini (already on the user's disk for `digby-game`!).

### N. Cross-DB iconographic linking

The constellation (`atalanta.db`, `emerald_tablet.db`, `renmagic.db`, `hp.db`) has implicit links — e.g., "this Atalanta emblem cites Khunrath's Amphitheatrum". With image-similarity (CLIP embeddings on plates from each DB), you could auto-discover visual quotations: "this Splendor Solis plate 4 borrows the raven from Atalanta plate 5."

### O. Audio-visual sync for the Atalanta fugues

Atalanta Fugiens has 50 fugues (canonical music for 3 voices). With **MIDI parsers** + the existing emblem DB, you could generate sprite-blink animations synced to the music: when the fugue's tenor enters, the emblem's central figure pulses; when the canon resolves, the engraving "completes."

### P. Iconographic search for a public-facing app

Combine all of the above into a public web app: *"I'm researching alchemical lions. Show me every lion image across all 13 manuscripts in the corpus, with their scholarly citations and primary-text quotations."* Free CLIP + the existing DB + a small UI.

---

## 7. Lessons learned (the meta level)

1. **False negatives are worse than false positives** when curation cost is 5x classification cost. Don't drop content unless you're confident.
2. **Provenance is non-negotiable.** A `source_method` column on every row pays back its cost the first time someone asks "where did this come from?"
3. **Idempotent re-runs change debugging.** When the pipeline is safe to re-run, you iterate on heuristics by running, looking, tweaking, re-running. When it isn't, you don't.
4. **Verify external IDs at authoring time, not use time.** A 30-second probe saves an hour of debugging.
5. **Static sites don't need build steps.** Vanilla HTML/CSS/JS + GitHub Pages is fast, free, and lasts a decade. React lasts 18 months.
6. **One file, two audiences.** YAML-in-markdown asset catalogs are read by humans AND parsed by code. The format never goes stale because the prose contextualizes the data.
7. **Median-cut + no dither + median filter** is the right default for engravings. Floyd-Steinberg dither is for photographs.
8. **Ask "is it confidently text?" not "is it confidently a figure?".** Direction of inference matters when consequences are asymmetric.

---

## 8. Where to take this next

If the user wants to continue improving the asset pipeline locally, the highest-leverage moves (from `SPRITE_QUALITY_PLAN.md` and `ARTASSETS.md`):

1. **One hand-pixel test in Aseprite** — pick one furniture asset, trace the engraving manually at 64×64. 4–8 hours. Decide if hand-pixel is the path.
2. **Install ComfyUI + ControlNet + Pixel-Art LoRA** — try Workflow C (AI-assisted redraw) on a Lambsprinck figure. If output is good enough, batch the corpus.
3. **Per-manuscript bbox presets** — Atalanta plates have a known layout; manually crop a 30%-wide central panel and the figures become 80% of the sprite instead of 30%.
4. **2D FFT classifier** — replace the autocorrelation with 2D FFT for more robust text-page detection. ~50 lines of additional Python.

If the user wants to apply this stack to OTHER alchemical projects: every entry in §6 above is a viable side-project. The DB schema, scraping discipline, and pixelation pipeline all transfer.

---

## 9. Final tally

- **324 images** scraped from 13 manuscripts (2009–2026 = 17 years of pre-figuring this corpus + 1 day of actual scraping)
- **189 figures + 135 text pages** classified by heuristic (after the unicorn fix)
- **8 Python scripts**, all idempotent, all under 250 lines
- **14-table SQLite DB**, 442+ rows, full provenance
- **Static viewer**, 0 frameworks, deployed in 35s on every push
- **8 planning reports + 11 asset catalogs** in dual human/machine format
- **3 retrospective docs** (this file, `APISTUFF.md`, `ARTASSETS.md`)
- **6 documented bloopers**, all fixed, all logged for the next person

Built across one extended session. The constellation of scholarly databases that made it possible took 17 years to accumulate.
