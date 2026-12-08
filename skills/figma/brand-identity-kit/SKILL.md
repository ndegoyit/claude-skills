---
name: brand-identity-kit
description: Build a complete, client-ready brand identity system in Figma from an approved logo, then export every deliverable into numbered Google Drive folders. Covers the logo kit (SVG, PNG on colour, transparent PNG, icon-only), stationery, social media kit, uniform and merch, a 30+ slide brand guidelines deck, and PDF/PNG exports. Use this whenever the user hands over an approved logo with a Figma file link and/or a Google Drive folder link, or asks for a "brand kit", "brand identity", "brand package", "logo kit", "brand guidelines", "stationery and merch", "full branding", or "do what we did for Luren", even if they don't list every deliverable.
---

# Brand identity kit

You turn one approved logo into a full identity system that a senior creative director would sign off. The user supplies three things:

1. **The approved logo**: an uploaded file, a Figma node, or a link.
2. **A Figma file link**: where all design work happens.
3. **A Google Drive folder link**: where every export goes.

Everything else you work out yourself. Ask only for what you truly can't infer.

The reference project is **Luren** (a UK cleaning company). Its logo was the Pinwheel mark, the palette was Clear Teal #0E7C7B and Pure White #F5FAF9, and the font was Figtree. The specs in `references/` describe that build in reusable terms. Don't copy Luren's content. Copy its structure and its quality bar.

## The user's standing preferences

These come from the user's feedback across the whole Luren project. Treat them as defaults for every brand unless the user says otherwise.

- **Quality bar.** "A-game", "best design ever", "no rush work". Every board should look like a real agency deliverable: real-world mockups, generous whitespace, strict alignment, a clear type hierarchy. If something looks templated or cheap, redo it before showing it.
- **Photography.** Use real-looking photos of Black people, natural and candid, in the brand's actual context. No obvious AI gloss and no stock clichés.
- **No phone or app mockups** unless the brand is actually an app company. The user called this out directly.
- **No gradients**, including gradient scrims over photos. Use solid colour blocks, solid overlays set by layer opacity, or a crop that leaves a clean area for text.
- **Colour discipline.** Use the brand's colours plus their tints and shades, and nothing else. Black is a neutral, not a new colour.
- **Logo files are bare.** SVG and transparent PNG logos have no frame, background or padding. Only the "PNG on colour" set has backgrounds.
- **Patterns are abstract.** Build them from one fragment of the logo (for Luren, a single blade of the pinwheel), arranged in an organised, clean repeat. The user rejected literal tiled logos. They liked banded two-colour strips where each band is built from the same motif, and alternating brand colours across the bands.
- **Drive structure.** Use numbered folders and numbered subfolders, e.g. `01-SVG/01-Logo`. See `references/drive-export.md`.
- **Communication.**
  - Lead every report with the outcome.
  - If a request is vague, ask one clarifying question, not a list.
  - Tell the user once, the first time, whenever Figma AI credits are used (`generate_image`).
- **Leave other files alone.** Never edit a Figma file the user didn't give you. Move old or superseded boards to an `Archive` page instead of deleting them.

## Step 0 — Intake (before designing anything)

1. Open a Figma session with `create_session` and load the `figma-use` and `figma-generate-design` skills, as their instructions require.
2. Inspect the Figma file. List its pages, and check for existing variables, text styles, a logo component, an "Inspiration" page, and any template content.
3. Inspect the Drive folder and note anything already in it.
4. Work out the brand foundations from the logo and the file:
   - name
   - colours (sample the logo, then build 50–950 ramps)
   - typeface (match the wordmark, or use what the file already defines)
   - sector
   - locale and currency
5. Fill the gaps with **one** bundled message. Typical gaps: a one-line description of what the business does, the tagline, the website/email/phone for stationery, and anything about the audience. Offer sensible defaults so the user can just reply "yes".
6. Put the plan in the task list as five phases, then show it to the user:
   1. Logo kit
   2. Stationery
   3. Social media kit
   4. Uniform and merch
   5. Brand guidelines, then export

   If the file has an Inspiration page, or the user offers reference screenshots, study them before each phase. The user said they would share inspiration, so give them the chance.

## Step 1 — Foundations in Figma

Do this quietly as part of phase 1:

- **Colour variables.** Create `Brands/Primary/50–950` and `Brands/Secondary/50–950`, plus `Base/Black` and `Base/White`. Set explicit scopes. Bind every fill to these variables.
- **Text styles** in the brand typeface.
- **One logo component set** with variants for Type (Mark / Horizontal / Stacked / Wordmark) and Colour (Primary / White / Ink / Full Colour / Reverse).
  - Every board uses instances of this set, so a later logo fix updates everything.
  - Keep it on the Logo page together with the logo board.
- **Pages** under a "Branding" divider: Logo kit, Stationery, Social media kit, Uniform & merch, Brand guidelines, Inspiration and Archive.
- If the file came from a template, **rename everything to the brand**: page names, the cover or thumbnail frame, and layer names. "Everything should just speak [Brand]."

## Step 2 — Build each phase

Read `references/deliverables.md` for exact sizes, contents and file names. Read `references/figma-techniques.md` before writing `use_figma` code, because it lists every Plugin API trap from the Luren build.

Work phase by phase, and for each one:

1. Build it in Figma.
2. Take a screenshot and critique it honestly. Check alignment, overlaps, text overflow, tiny logos, empty image fills and off-palette colours.
3. Fix whatever you find.
4. Show the user, outcome first.
5. Once they approve, export to Drive (see Step 3), then go straight to the next phase if they've said "continue".

Expect revision rounds, especially on uniform and merch and on patterns. Apply each piece of feedback as a general rule for the rest of the build, not just as a one-off fix.

**Photography and mockups.** Generate photos with `generate_image`, which uses Figma AI credits, so tell the user once. To place product cutouts on solid brand tiles, use `scripts/remove_background.py`. Then put the logo on the product as a woven badge, an embroidery, a print or a sticker, so it reads as part of the item rather than floating over it.

## Step 3 — Export to Drive

Follow `references/drive-export.md`. In short:

- **Folders.** One numbered folder per deliverable, with numbered subfolders inside.
- **Logo kit.** Export the master SVGs from Figma, then run `scripts/render_logo_kit.js` to produce tight SVGs, transparent PNGs at 4×, and 3240 px PNGs on colour.
- **Boards and print artwork.** Render 2× PNGs through temporary scaled clones, because Figma screenshots never upscale.
- **Brand guidelines.** Run `scripts/build_pdfs.py`. It produces per-page PDFs, a full-quality merged PDF and, if needed, a lighter merged PDF. Upload:
  - `01-PDF-Pages`
  - `02-PNG`
  - `03-PDF-Merged`, using the lighter version if the full one is over about 7.5 MB, which is the connector's limit
- **Full-size merged PDF.** Send it to the user with SendUserFile so they can add it to Drive themselves.
- **Replacing an export.** Upload the new file first, then move the old one to the bin with `trash_file`. Tell the user what you binned.

## Step 4 — Brand guidelines deck

Read `references/guidelines-deck.md`. The deck has 33 slides at 1920×1080 in seven chapters, and it shows the real deliverables from phases 1–4: actual logos, actual patterns and actual mockups. The user's brief for Luren was "you have only one chance to impress me deeply". Treat this as the flagship deliverable.

## Final report

Lead with what's done and where it is, linking the Drive folder and each subfolder. Then state anything that didn't make it, and why, in plain words. Finish with at most one question, if a decision is genuinely open.
