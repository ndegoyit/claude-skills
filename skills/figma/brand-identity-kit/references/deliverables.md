# Deliverables spec

The sizes, contents and names below come from the Luren build. Swap in the brand name wherever you see `Brand`.

## Contents
1. Logo kit
2. Stationery
3. Social media kit
4. Uniform and merch
5. Patterns
6. Boards: presentation rules

---

## 1. Logo kit

The logo kit is the set of files the client receives to use their logo. It is a set of files, not a guideline board; the guidance itself belongs in the deck.

**Lockups:**

| Code | Lockup |
|---|---|
| H | Horizontal: mark plus wordmark side by side |
| V | Stacked: mark above the wordmark |
| W | Wordmark only |
| I | Icon (mark only) |

**Colourways:**

| Lockup | Colourways |
|---|---|
| H and V | 01 FullColour (primary mark, black text) · 02 Primary · 03 Black · 04 White · 05 Reverse (light-tint mark, white text, for dark grounds) |
| W | 01 Primary · 02 Black · 03 White |
| I | 01 Primary · 02 Black · 03 White · 04 Tint (300 step) |

**File names:**
- `Brand_Logo-H-01_FullColour`
- `Brand_Logo-V-05_Reverse`
- `Brand_Logo-W-02_Black`
- `Brand_Icon-04_Tint`
- On-colour files add the background name: `Brand_Logo-H-02_White-on-Primary`

**Figma setup.** Build a "Logo kit" page with three sections.
- **01-SVG** and **03-PNG-Transparent** hold bare instances named `01-SVG/Logo/<file>`. A "/" in a layer name creates a folder on export.
  - Export settings: SVG with outlined text for 01-SVG, and PNG at 4× for 03-PNG-Transparent.
  - Give the section a mid-grey fill so you can see the white versions in Figma. The files themselves stay transparent.
- **02-PNG** holds 540 px square frames on brand colours, exported as PNG at 6× (3240 px).
  - Logo backgrounds: PureWhite, Primary, Deep (900), Tint (100), Black.
  - Icon backgrounds: White-on-Primary, Primary-on-PureWhite, Tint-on-Deep, White-on-Black, Primary-on-Tint.

**Export method.**
1. Export the master SVGs with `exportAsync({format:'SVG_STRING', svgOutlineText:true})`.
2. Recolour them by string replacement.
3. Run `scripts/render_logo_kit.js`.

**Fonts.** Also deliver the font files, zipped, in their own folder. Google Fonts typefaces are free to redistribute; check the licence of anything else.

## 2. Stationery

Draw the print artwork at actual size in points (1 mm = 2.8346 pt) with a 3 mm bleed, and name each piece with its size and bleed:

| Piece | Size |
|---|---|
| Business card, front and back | 85×55 mm |
| Letterhead | A4 |
| DL envelope, front and back | 220×110 mm |
| Compliment slip | 210×99 mm |
| Email signature | 600×200 px, also as a 2× PNG |

**Design rules:**
- Card backs and envelope flaps carry the brand pattern or a bold colour block.
- Fronts stay calm: the logo, a clear hierarchy, plenty of white space.

**Mockups.** Make two or three photographic scenes: a flat-lay of the full set, and a hand holding the card. Place the real artwork on them, not a lookalike.

**Exports, in `NN-Stationery`:**
- `01-Print-PDF`: 300 dpi
- `02-Print-PNG`
- `03-Email-Signature`
- `04-Mockups`

## 3. Social media kit

| Item | Size |
|---|---|
| Profile avatars | 1080×1080, about 3 colourways, mark only, safe inside a circle |
| LinkedIn cover | 1584×396 |
| Facebook cover | 1640×624 |
| Feed posts | 6 at 1080×1350 |
| Stories | 3 at 1080×1920 |
| Highlight covers | 5 at 1080×1920, mark or icon centred, one per topic (e.g. Services, Reviews, Team, Tips, Book) |

**Feed posts.** Mix the types: a photo with a headline, a quote or testimonial, an offer or price, a tip, a before-and-after, and a pattern-led brand post.

**Text on photos.** Use solid colour panels, never gradient scrims. The user rejected gradients.

**Exports, in `NN-Social-Media-Kit`:**
- `01-Profile-and-Covers`
- `02-Feed-Posts`
- `03-Stories`
- `04-Highlight-Covers`

## 4. Uniform and merch

**The board.** One tall board, about 2400 px wide, laid out as a grid of tiles.
- **Header:** the logo, the title "UNIFORM & MERCHANDISE" and two large watermark marks at 10%.
- **Every tile:** one product on a solid brand-colour ground, a small auto-layout "Chip" label, and a large watermark mark at 12–14% opacity.

**Luren's tiles, adapted to a cleaning company.** Pick items that fit the sector.

| # | Tile |
|---|---|
| 01 | Hero team member in a polo |
| 02 | Pair of polos |
| 03 | Cap, front view, with the mark embroidered |
| 04 | ID card: front with a photo and name, plus the back |
| 05 | Tote |
| 06 | Floor sign |
| 07 | Work tunic |
| 08 | Spray bottle label |
| 09 | Caddy |
| 10 | Keychains (these replaced a van mockup the user didn't like) |
| 11 | Pattern swatch |
| 12 | "On the job" photo, two rows tall |

**Feedback that shaped it.** Apply these from the start:
- Polo logos are small and sit on the left chest as **woven badges**, not floating vector logos.
- The cap must read as a real cap photo.
- The ID card photo must be a real face, cropped well.
- Add the large background mark at 10–20%, and more graphics generally.
- Patterns alternate the primary colour, a deep shade and white.

**Exports, in `NN-Uniform-and-Merch`:** one high-resolution board (JPG or PNG). When you redo it, bin the old file.

## 5. Patterns

**The motif.** Isolate one fragment of the mark, such as a blade or a petal, as a vector path, then build repeats from it. The Luren set had four patterns, and the user kept all of them:

| Pattern | Construction |
|---|---|
| Rotate | Mirrored blade pairs in a 2×2 rotation (0°, 90°, 270°, 180°) |
| Wave | Mirrored pairs; odd rows turned 180° |
| Sails | Single blades in pairs; columns alternate 0°/180°; pitch ≈ 1.25× the blade size, row step ≈ 1.14× |
| Bands | Horizontal two-colour strips. Each band is one row of blades alternating upright and inverted, and each row is offset by half a step |

**Bands colour pairs:**

| Background | Motif |
|---|---|
| Primary | White |
| Deep | Primary |
| White | Primary |
| 700 | 300 |

**Building them.** Build each pattern as a single vector inside a clipped frame. Compute the path coordinates, then set `vector.x/y` to the minimum point. The helpers `bladeP`, `pattern` and `bands` in `references/figma-techniques.md` show how.

## 6. Boards: presentation rules

- Every deliverable page gets a presentation board as well as the export artwork.
- Brand pages are A4 landscape (1684×1191 px) unless the content needs a different shape. The guideline deck is 1920×1080.
- Before showing a board, check it for:
  - text that overflows or clips
  - overlapping layers
  - logos that look tiny inside their frames (a specific complaint the user made)
  - empty image fills
  - stray nodes at (0,0)
