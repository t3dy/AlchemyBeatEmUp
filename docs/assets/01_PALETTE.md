# Asset 01 — Color Palette: "Smoke and Vitriol"

**Purpose:** The locked 32-color palette for all sprites in the beat-em-up. Every pixel in every sprite must come from this list. Status-effect overlays and time-of-day shifts are achieved by *palette replacement*, not new colors.

**Why locked:** Visual coherence; smaller memory; fast palette-swap mechanics for status states (Asset 08); period-appropriate restraint.

**Format:** 5-bit indexed (32 colors), like NES + a bit. Distinctively pre-modern.

---

## Full palette

| # | Slug | Hex | RGB | Group | Used for |
|---|---|---|---|---|---|
| 0 | `transparent` | — | — | TRANSPARENT | Sprite background |
| 1 | `earth_dark` | `#4A2E1B` | 74,46,27 | EARTH | Crucible bottom shadows, brick athanor |
| 2 | `earth_mid` | `#7A4A2C` | 122,74,44 | EARTH | Brick mid, terracotta |
| 3 | `earth_pale` | `#D4A373` | 212,163,115 | EARTH | Pale ochre, raw clay |
| 4 | `iron_blackest` | `#1C1A1A` | 28,26,26 | METAL | Iron grates in shadow |
| 5 | `iron_dark` | `#353030` | 53,48,48 | METAL | Cast iron mid |
| 6 | `iron_mid` | `#5A4F4D` | 90,79,77 | METAL | Worn iron, dust on iron |
| 7 | `iron_warm` | `#80726E` | 128,114,110 | METAL | Iron highlights |
| 8 | `iron_glowing` | `#C44A1A` | 196,74,26 | METAL | Hot iron, glowing forge |
| 9 | `glass_deep` | `#1F4E5F` | 31,78,95 | GLASS | Deep glass bottle, dark vitriol |
| 10 | `glass_mid` | `#4A7B8A` | 74,123,138 | GLASS | Glass mid-tone |
| 11 | `glass_pale` | `#98C5D6` | 152,197,214 | GLASS | Glass highlight, frost |
| 12 | `copper_dark` | `#5A2E1A` | 90,46,26 | COPPER | Oxidized copper shadow |
| 13 | `copper_mid` | `#8A4F2C` | 138,79,44 | COPPER | Raw copper |
| 14 | `copper_polished` | `#C2853F` | 194,133,63 | COPPER | Polished copper still |
| 15 | `brass` | `#E0B86A` | 224,184,106 | COPPER | Brass weights, balance |
| 16 | `verdigris` | `#4D7A5C` | 77,122,92 | COPPER | Verdigris on copper, oxidation |
| 17 | `fire_coal` | `#4A0E0A` | 74,14,10 | FIRE | Cooled coal, deep ember |
| 18 | `fire_dark` | `#9A1F0A` | 154,31,10 | FIRE | Hot ember, dark flame |
| 19 | `fire_orange` | `#D44A1A` | 212,74,26 | FIRE | Flame body |
| 20 | `fire_yellow` | `#F5C24A` | 245,194,74 | FIRE | Flame tip, hot crucible glow |
| 21 | `sulphur_dark` | `#B89A2A` | 184,154,42 | SULPHUR | Aged sulphur |
| 22 | `sulphur_mid` | `#E0C84A` | 224,200,74 | SULPHUR | Fresh sulphur powder |
| 23 | `sulphur_pale` | `#F5E89A` | 245,232,154 | SULPHUR | Sulphur fume tint |
| 24 | `vitriol_dark` | `#1A4D4A` | 26,77,74 | VITRIOL | Deep vitriol, dark vapor |
| 25 | `vitriol_mid` | `#3A8580` | 58,133,128 | VITRIOL | Aqua fortis tint, fume cloud |
| 26 | `vitriol_pale` | `#7AC8C0` | 122,200,192 | VITRIOL | Vitriol crystal, fume_sick body overlay |
| 27 | `blood_dried` | `#3A1A0E` | 58,26,14 | BIO | Dried blood, dark wound |
| 28 | `blood_fresh` | `#8A2A1F` | 138,42,31 | BIO | Fresh wound, raw flesh |
| 29 | `parchment_mid` | `#C49A6A` | 196,154,106 | BIO | Parchment, vellum |
| 30 | `parchment_pale` | `#F0E0C2` | 240,224,194 | BIO | Pale parchment, exposed bone |
| 31 | `ink_black` | `#0A0A0A` | 10,10,10 | LINE | Outlines, deep shadow |
| 32 | `pure_white` | `#FFFFFF` | 255,255,255 | LINE | Highlights, white-hot, full transmuted-silver |

---

## Group ramps (for shading)

| Ramp | Indices | Use |
|---|---|---|
| Earth ramp | 1 → 2 → 3 | Brick, clay, ochre — 3-step shading |
| Metal ramp | 4 → 5 → 6 → 7 | Cold iron — 4-step shading |
| Glass ramp | 9 → 10 → 11 | Translucent surfaces — 3-step |
| Copper ramp | 12 → 13 → 14 → 15 | Polished copper — 4-step |
| Fire ramp | 17 → 18 → 19 → 20 → 32 | Flame gradient — 5-step including white-hot |
| Sulphur ramp | 21 → 22 → 23 | Yellow gradient — 3-step |
| Vitriol ramp | 24 → 25 → 26 | Blue-green gradient — 3-step |
| Bio ramp | 27 → 28 → 29 → 30 | Wound to parchment — 4-step |

---

## Status-state palette swaps

For body status overlays (Asset 08), swap target indices on the *bio ramp* + add a tint:

| Status | Bio ramp swap | Tint overlay |
|---|---|---|
| `healthy` | parchment normal | none |
| `burned` | bio ramp shifted → fire ramp | fire_orange (19) |
| `chemical_burned` | bio darkened, edges blackened | ink_black (31) on edges |
| `fume_sick` | bio ramp + verdigris (16) | verdigris (16) tint |
| `lead_poisoned` | bio ramp desaturated | iron_warm (7) tint |
| `mercury_mad` | bio ramp scrambled (random within indices) | glass_pale (11) sparkle |
| `transmuted_silver` | bio ramp → glass ramp + white | pure_white (32) on transmuted region |
| `transmuted_gold` | bio ramp → sulphur ramp + brass (15) | brass (15) on transmuted region |
| `transmuted_red` | bio ramp → fire ramp full | fire_orange (19) on transmuted region |
| `dead` | full desaturation, parchment_pale (30) where flesh was | ink_black (31) on shadows |

---

## Machine-extractable

```yaml
palette:
  name: "Smoke and Vitriol"
  size: 32
  bit_depth: 5
  colors:
    - { idx: 0,  slug: transparent,        hex: null,     rgb: null,        group: TRANSPARENT }
    - { idx: 1,  slug: earth_dark,         hex: "#4A2E1B", rgb: [74,46,27],  group: EARTH }
    - { idx: 2,  slug: earth_mid,          hex: "#7A4A2C", rgb: [122,74,44], group: EARTH }
    - { idx: 3,  slug: earth_pale,         hex: "#D4A373", rgb: [212,163,115], group: EARTH }
    - { idx: 4,  slug: iron_blackest,      hex: "#1C1A1A", rgb: [28,26,26],  group: METAL }
    - { idx: 5,  slug: iron_dark,          hex: "#353030", rgb: [53,48,48],  group: METAL }
    - { idx: 6,  slug: iron_mid,           hex: "#5A4F4D", rgb: [90,79,77],  group: METAL }
    - { idx: 7,  slug: iron_warm,          hex: "#80726E", rgb: [128,114,110], group: METAL }
    - { idx: 8,  slug: iron_glowing,       hex: "#C44A1A", rgb: [196,74,26], group: METAL }
    - { idx: 9,  slug: glass_deep,         hex: "#1F4E5F", rgb: [31,78,95],  group: GLASS }
    - { idx: 10, slug: glass_mid,          hex: "#4A7B8A", rgb: [74,123,138], group: GLASS }
    - { idx: 11, slug: glass_pale,         hex: "#98C5D6", rgb: [152,197,214], group: GLASS }
    - { idx: 12, slug: copper_dark,        hex: "#5A2E1A", rgb: [90,46,26],  group: COPPER }
    - { idx: 13, slug: copper_mid,         hex: "#8A4F2C", rgb: [138,79,44], group: COPPER }
    - { idx: 14, slug: copper_polished,    hex: "#C2853F", rgb: [194,133,63], group: COPPER }
    - { idx: 15, slug: brass,              hex: "#E0B86A", rgb: [224,184,106], group: COPPER }
    - { idx: 16, slug: verdigris,          hex: "#4D7A5C", rgb: [77,122,92], group: COPPER }
    - { idx: 17, slug: fire_coal,          hex: "#4A0E0A", rgb: [74,14,10],  group: FIRE }
    - { idx: 18, slug: fire_dark,          hex: "#9A1F0A", rgb: [154,31,10], group: FIRE }
    - { idx: 19, slug: fire_orange,        hex: "#D44A1A", rgb: [212,74,26], group: FIRE }
    - { idx: 20, slug: fire_yellow,        hex: "#F5C24A", rgb: [245,194,74], group: FIRE }
    - { idx: 21, slug: sulphur_dark,       hex: "#B89A2A", rgb: [184,154,42], group: SULPHUR }
    - { idx: 22, slug: sulphur_mid,        hex: "#E0C84A", rgb: [224,200,74], group: SULPHUR }
    - { idx: 23, slug: sulphur_pale,       hex: "#F5E89A", rgb: [245,232,154], group: SULPHUR }
    - { idx: 24, slug: vitriol_dark,       hex: "#1A4D4A", rgb: [26,77,74],  group: VITRIOL }
    - { idx: 25, slug: vitriol_mid,        hex: "#3A8580", rgb: [58,133,128], group: VITRIOL }
    - { idx: 26, slug: vitriol_pale,       hex: "#7AC8C0", rgb: [122,200,192], group: VITRIOL }
    - { idx: 27, slug: blood_dried,        hex: "#3A1A0E", rgb: [58,26,14],  group: BIO }
    - { idx: 28, slug: blood_fresh,        hex: "#8A2A1F", rgb: [138,42,31], group: BIO }
    - { idx: 29, slug: parchment_mid,      hex: "#C49A6A", rgb: [196,154,106], group: BIO }
    - { idx: 30, slug: parchment_pale,     hex: "#F0E0C2", rgb: [240,224,194], group: BIO }
    - { idx: 31, slug: ink_black,          hex: "#0A0A0A", rgb: [10,10,10],  group: LINE }
    - { idx: 32, slug: pure_white,         hex: "#FFFFFF", rgb: [255,255,255], group: LINE }
```

---

## GIMP `.gpl` palette file (paste into a file, save as `smoke_and_vitriol_32.gpl`)

```
GIMP Palette
Name: Smoke and Vitriol
Columns: 8
#
 74  46  27	earth_dark
122  74  44	earth_mid
212 163 115	earth_pale
 28  26  26	iron_blackest
 53  48  48	iron_dark
 90  79  77	iron_mid
128 114 110	iron_warm
196  74  26	iron_glowing
 31  78  95	glass_deep
 74 123 138	glass_mid
152 197 214	glass_pale
 90  46  26	copper_dark
138  79  44	copper_mid
194 133  63	copper_polished
224 184 106	brass
 77 122  92	verdigris
 74  14  10	fire_coal
154  31  10	fire_dark
212  74  26	fire_orange
245 194  74	fire_yellow
184 154  42	sulphur_dark
224 200  74	sulphur_mid
245 232 154	sulphur_pale
 26  77  74	vitriol_dark
 58 133 128	vitriol_mid
122 200 192	vitriol_pale
 58  26  14	blood_dried
138  42  31	blood_fresh
196 154 106	parchment_mid
240 224 194	parchment_pale
 10  10  10	ink_black
255 255 255	pure_white
```

Drop this into Aseprite (`File > Import Palette > .gpl`) and you have the locked palette ready to paint with.
