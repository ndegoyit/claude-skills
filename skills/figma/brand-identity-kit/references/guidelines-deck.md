# Brand guidelines deck

**Format.** 33 slides at 1920×1080. Build them in one Section on the Brand guidelines page, in a four-column grid: x = 80 + col×2040, y = 80 + row×1200. Name each frame `NN — Title`.

**Chrome on every slide except the cover, the chapter openers and the thank-you slide:**
- **Header at y≈70–80:**
  - Horizontal logo, 40 px high, at x=96.
  - "Brand Guidelines" at x=760.
  - The section name at x=1160.
  - The page number, right-aligned to x=1824.
- **Hairlines at y=140 and y=980:** 1728 px wide, at 14% opacity.
- **Footer at y=1006:** "Brand · Visual Identity", "Version 1.0 · Month Year", the website, and "© Year Brand Ltd".

**Themes.** Rotate four, so the deck has rhythm:

| Theme | Background | Text | Logo |
|---|---|---|---|
| light | Secondary 50 | Black | Primary |
| primary | Primary 500 | White | White |
| dark | Primary 900 | White | White |
| tint | Primary 50 | Black | Primary |

Chapter openers use the primary or dark theme with a large pattern.

## Slide list

| No. | Slide | What it shows |
|---|---|---|
| 01 | Cover | Large logo, pattern field, title and version |
| 02 | Contents | The seven chapters, with page numbers |
| 03 | Ch 01 opener | Brand foundations |
| 04 | About | Who they are and what they do, with a hero photo |
| 05 | Purpose, promise, values | Three or four values, each with a line of explanation |
| 06 | Personality | Four traits as "This, not that" pairs |
| 07 | Tone of voice | Principles, plus "We say" and "We don't say" examples |
| 08 | Ch 02 opener | Logo |
| 09 | Primary logo | Large, on the light ground |
| 10 | Construction | The mark's geometry, grid and proportions, with annotations |
| 11 | Clear space and minimum size | Clear space as a fraction of the mark; minimum sizes in px and mm, drawn at 2× with dimension lines |
| 12 | Variations | Horizontal, Stacked, Wordmark and Mark, with when to use each |
| 13 | Logo on colour | Every approved logo-and-background pairing. Use solid tiles only: the user rejected a photo tile with the logo over people |
| 14 | The mark | The mark alone: its meaning and how it may be used |
| 15 | Logo on photography | Two or three good placements on calm areas, each with the rule |
| 16 | Misuse | Eight "don'ts": stretch, recolour, rotate, outline, shadow, busy background, rearrange, crowd |
| 17 | Ch 03 opener | Colour |
| 18 | Palette | The primary colours, with HEX, RGB and CMYK |
| 19 | Tints and shades | The full 50–950 ramps, with the HEX on each swatch |
| 20 | Proportion and contrast | A usage-ratio bar plus WCAG contrast cards (keep them inside their columns) |
| 21 | Ch 04 opener | Typography |
| 22 | Typeface | The specimen: weights and characters |
| 23 | Type hierarchy | Display, H1, H2, Body and Caption, with size and line height (watch the row spacing) |
| 24 | Ch 05 opener | Graphic elements |
| 25 | Pattern origin | How the motif comes out of the mark, step by step |
| 26 | Pattern set | All four patterns, named |
| 27 | Pattern usage | Where each one goes, plus the rules |
| 28 | Photography | Style principles, with a curated grid of real-looking photos |
| 29 | Ch 07 opener | Applications |
| 30 | Stationery | The real stationery mockups |
| 31 | Uniform and merch | Product cutouts from the board, with their logos showing |
| 32 | Social | Real posts, stories and covers |
| 33 | Thank you | Logo, contact details, pattern |

Chapter 06 is Photography, which is slide 28 with no opener of its own. Keep that numbering, or add an opener if you'd rather.

## Build notes

- **Shared code.** Keep a shared preamble of helpers (`slide()`, `H()`, `Tx()`, `logo()`, `pattern()`, `bands()`, `Img()`) in a local JS file, and inline it into every `use_figma` call. See `references/figma-techniques.md`.
- **Images.** Reuse the real images from earlier pages. Export them with `exportAsync` and recreate them with `figma.createImage` **in the same call** that applies them. Image hashes created in an earlier call can come back blank.
- **Product cutouts on slide 31.** If the tiles carry Chip and Watermark layers, hide those, export, and then restore them.
- **Review before calling the deck done.** Screenshot all 33 slides and fix overlaps, overflow and weak layouts.

## Export

1. Render each slide at 2× (3840×2160) through a temporary clone scaled with `rescale(2)` and named `TMP-NN`. Run `get_screenshot` on the clone, then delete it.
2. Name the files `Brand_Guidelines_NN_<Title-With-Hyphens>.png`.
3. Run `scripts/build_pdfs.py`, then upload to `NN-Brand-Guidelines` (see `drive-export.md`).
