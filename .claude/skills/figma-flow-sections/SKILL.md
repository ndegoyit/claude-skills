---
name: "figma-flow-sections"
description: "Use when the user asks to tidy, organise or section a Figma page whose screens belong to one or more flows, when new screens must be added to an existing flow section, or when a file is being prepared for developer handoff."
---

# Figma flow sections

Use when the user asks to tidy, organise or section a Figma page whose screens belong to one or more flows, when new screens must be added to an existing flow section, or when a file is being prepared for developer handoff.

## Goal: a developer reads it without a walkthrough
A developer opening the page should be able to answer these from the layout alone, with no guidance from the designer:
- What features exist? (one numbered section each, left to right)
- What journeys does a feature have? (one column each, titled by a Flow Title)
- Where does a journey start? (the screen directly under its Flow Title, top of the column)
- Where does it end? (the last screen at the bottom of the column, an outcome such as Success, Processing or Completed)
- What is a step, and what is a side overlay? (steps are the main column; modals, dropdowns and PIN sheets sit beside their parent screen)
- Is it ready? (Flow Title status plus matching section border colour)

Every rule below serves one of those six answers. Never place anything freehand: if a screen has no grid cell, the layout is wrong.

## The rules that matter most
1. **One section per feature, not per journey.** Sub-flows of the same feature (for example Bank, Bulk, Redbiller and Wallet transfer inside Send Money, or Sign in, Forgot password and Sign up inside Authentication) live inside the feature's section as separate journeys. Never create a new section for a sub-flow. If a section for the feature already exists, add the new screens to it.
2. **Journeys are columns, steps are rows.** Inside a section, each user journey is one vertical column. Going down a column is going forward in time. Going across is going to an alternative journey. Never lay a journey out as a left to right strip that wraps.
3. **The start is always top, the end is always bottom.** The first screen of a journey sits directly under its Flow Title. The last screen of the column is the outcome. Nothing of that journey sits above the start or below the end.
4. **Overlays sit beside their trigger, never in the step column.** A modal, dropdown, toast or PIN sheet is placed in the same row as the screen that opens it, one grid column to the right of that screen. It never takes a row of its own in the step column, so the column still reads as the pure happy path.
5. **Same structure on every page.** Desktop, Tablet and Mobile pages use the same section numbers, order, names and journey numbers (3.1, 3.2 ...). A developer can jump between breakpoints and find the same flow in the same place.

## Page level
- Sections are laid out in rows of **10 sections per row**, sorted by number (01–10 in row 1, 11–20 in row 2, 21–30 in row 3, and so on; a components/shared section 0 sits at the start of row 1). One long row runs past the area Figma can show, so never put more than 10 sections in a row.
- Inside a row, sections are top-aligned with 1000 px between them. Every row starts at the same x (left-aligned); centre the first row on the canvas origin (x = −row 1 width / 2) so all rows stay well inside the visible canvas.
- Each row starts 2000 px below the bottom of the tallest section in the row above.
- Section width follows the number of journeys it holds, so a small feature (Dashboard, Status) is narrow and a large one (Send Money, Transactions) is wide.
- Name each section `NN - FEATURE NAME` in uppercase (the reference file uses `3 SEND MONEY SECTION`; keep whichever pattern the file already uses, but never mix patterns).
- If a page holds a components or shared-assets section, put it first (number 0) so the feature sections that follow contain only flows.

## Layout order inside a section (the journey grid)
Learned from the user's own Authentication section (3 columns x 3 rows):

| | Sign in | Forgot password | Sign up |
|---|---|---|---|
| Row 1, entry form | Sign In | Forgot your password? | Create your Account |
| Row 2, code check | Enter Login Code | Enter Reset Code | Verify Your Email |
| Row 3, outcome | (empty) | Create a new password | Account Created |

Confirmed on the Redbiller v2.0 Send Money section (5 journeys, 12 to 14 rows): journey columns sit at a constant pitch, every journey's first screen is on the same row, and each next step is exactly one row pitch lower.

- **Columns = journeys.** One column per path. The first column is the hub or main path (the screen most users arrive on). Branch columns follow to the right in the same order as the exits on the hub screen (if the hub shows "Forgot Password?" before "Create Account", Forgot password is column 2 and Sign up is column 3). Number them `section.journey` (3.1, 3.2, 3.3 ...).
- **Rows = steps.** Row 1 holds every journey's entry screen side by side, then each next row holds the next step. Read a column top to bottom to read the journey.
- **Rows align by job across columns.** Put screens with the same job on the same row (form, then code check, then result). If a journey has no screen for a row, leave that cell empty. Never shift a column up to close the gap.
- **Variants of one step stack down the same column.** Typing, typed, error, selected and filled states of one step are consecutive rows of the same column, in the order a user meets them. Do not start a new column for a state.
- **Overlays, dropdowns, errors and toasts** sit in the row of the screen that triggers them, one grid column to the right (rule 4). If a screen has several overlays, stack them downward from that row in the order they appear. Keep each one visibly next to its parent screen. Do not push them to the end of a long strip.
- **Outcome screens end the column.** Success, Processing, Completed and Failed screens are always the last cell of their column. A reader who scrolls to the bottom of a column has found the end of the flow.
- **A tall page (for example a dashboard) is the exception.** Put it alone in row 1 as the main page (with its empty or loading state beside it), then start the journey grid in the next row. Row height is always the tallest screen in that row.
- **Never wrap a single journey into several columns or rows.** If a journey is very long (10 or more steps), keep it as one long column and let the section be tall.

### Geometry
All values are relative to the section (a section's children use section coordinates).
- Margin: 500 px between the section edge and the content on all four sides.
- Flow Title at (500, 500), then 300 px gap under it to the first row.
- 300 px between screens horizontally and 300 px between rows vertically.
- Screens are top-aligned in their cell. Do not rescale or edit screens, and moving them keeps their prototype links.
- Flow Title width = width of the whole grid (sum of column widths + 300 per gap). For narrow mobile grids use at least about 1180 so the title stays readable.
- Section size: width = grid width + 1000, height = last row bottom + 500. Set with `resizeWithoutConstraints`.
- **If the file already has a working grid, keep its pitch.** The Redbiller file uses 200 px gaps (row pitch 1224 for 1024 tall desktop screens, journey column pitch 2996, overlay offset 1640 to the right of a 1440 wide screen, Flow Title at y 218 and first screen at y 762). When a file already follows a consistent pitch, measure it first and keep it so new screens match; use the 300/500 values above only for pages with no existing grid.

```js
// journeys = [{ name, steps: [nodeId | null, ...] }]  (index in steps = row)
const GAP = 300, M = 500;
const nodes = {};  // load every node by id first
const colW = journeys.map(j => Math.max(...j.steps.filter(Boolean).map(id => nodes[id].width)));
const rows = Math.max(...journeys.map(j => j.steps.length));
const rowH = Array.from({length: rows}, (_, r) => Math.max(0, ...journeys.map(j => j.steps[r] ? nodes[j.steps[r]].height : 0)));
const gridW = colW.reduce((a, b) => a + b, 0) + GAP * (journeys.length - 1);
let y = M + title.height + GAP;               // top of row 0
for (let r = 0; r < rows; r++) {
  let x = M;
  journeys.forEach((j, c) => {
    const id = j.steps[r];
    if (id) { section.appendChild(nodes[id]); nodes[id].x = x; nodes[id].y = y; }
    x += colW[c] + GAP;
  });
  y += rowH[r] + GAP;
}
const bottom = y - GAP;                       // lowest screen bottom
title.resize(gridW, title.height);
section.resizeWithoutConstraints(gridW + 2 * M, bottom + M);
```

## Steps
1. Find the file's `Flow Title` component (usually on the Components page). Use `figma.setCurrentPageAsync` per page when searching. If a Flow Title instance already exists on the page, reuse it and clone it for other flows; otherwise create one with `component.createInstance()` and append it to the page before moving it into a section.
2. Decide the features and the journeys. A feature (Authentication, Send Money, Collaborate, Community Home) gets one section. List its journeys (entry screen to outcome) and the order of their steps, and mark which frames are overlays so they go beside their trigger. Number the sections 01, 02, ... in logical order and the journeys NN.1, NN.2, ... Check first whether a section for the feature already exists and add to it instead of creating a new one.
3. For each feature, create one section (`figma.createSection()`), named `NN - FEATURE NAME` in uppercase. Put the feature's Flow Title instances (one per journey) and all its screens inside it.
4. Flow Title instance: set its component properties (find exact keys via `instance.componentProperties`; typically S/N, Main Title, Name Flow) with `setProperties`, load the fonts of its text nodes first (use `getRangeAllFontNames` per text node), and name the instance like the section. Use the journey number as S/N (3.1) and the journey name as the title (SEND MONEY / BANK TRANSFER). For a section with several journeys, give each journey its own Flow Title above its own column; for a section with one journey, resize the single title to the grid width, height unchanged.
5. Flow status: the Flow Title contains a nested `Flow Status` instance with a `Status` variant: `in progress`, `pending approval`, `approved`, `dev ready`. New flows start as **pending approval** unless the user says otherwise. Set it with `flowStatusInstance.setProperties({Status: 'pending approval'})` (find the nested instance with `findOne(n => n.type === 'INSTANCE' && n.name === 'Flow Status')`).
6. Place the screens with the journey grid above. When the page is a plain page family with no journeys (a main page plus its states board and sub-pages, no steps), use the legacy strip instead: Flow Title at the top, 152 px gap, screens left to right with 300 px between them, rows wrapped with 200 px between rows, main page first.
7. Section styling: no fill (`fills = []`), solid stroke 40px, `strokeAlign` INSIDE, `cornerRadius` 80. The border colour matches the status of the section's Flow Title (read the status from the nested Flow Status instance, never hardcode it):
   - in progress: blue #007AFF (variable `VariableID:10011:1191` in the Sendo file)
   - pending approval: yellow #FFCC00 (variable `10011:1179`)
   - approved: green #34C759 (variable `10011:1173`)
   - dev ready: purple #AF52DE (plain colour; the Flow Status `dev ready` chip is purple too)
   Bind the stroke to the status colour variable where one exists (`figma.variables.setBoundVariableForPaint({type:'SOLID',color:{r:1,g:0,b:1}}, 'color', variable)` for the strokes array); otherwise use the plain colour. If another file uses different status colours, read them from the Flow Status variants on the Components page. When a section holds several journeys with different statuses, use the least advanced status (a section is only dev ready when every journey in it is).
8. Whenever a Flow Title status changes, re-sync that section's border colour in the same step.
9. When screen heights change later (for example a fixed browser chrome is added) or screens are added, recompute row heights, row positions and the section height (lowest child bottom + 500).
10. Arrange sections in rows of 10 (see Page level), sorted by number: row index = floor((section number − 1) / 10). Within a row, x = previous x + previous width + 1000, starting from the shared row start x; row y = previous row y + tallest section in the previous row + 2000. New sections go at the end of the last row, or start a new row once it holds 10. Re-run the whole arrangement whenever a section is added, grows or shrinks, and check the page for overlaps.

```js
const secs = page.children.filter(c => c.type === 'SECTION' && /^\d\d /.test(c.name))
  .sort((a, b) => parseInt(a.name) - parseInt(b.name));
const rows = [];
for (const s of secs) { const r = Math.floor((parseInt(s.name) - 1) / 10); (rows[r] = rows[r] || []).push(s); }
const w0 = rows[0].reduce((a, s) => a + s.width, 0) + 1000 * (rows[0].length - 1);
const X0 = Math.round(-w0 / 2);
let y = 0;
for (const row of rows) {
  let x = X0;
  for (const s of row) { s.x = x; s.y = y; x += s.width + 1000; }
  y += Math.max(...row.map(s => s.height)) + 2000;
}
```
11. Prototype starting points: on every page that has flow sections, make the first screen of the section (the top-left screen, i.e. the main page of the feature, not the Flow Title) a flow starting point named exactly like its section (e.g. `01 - AUTHENTICATION`). For every other journey in the same section, add one more starting point on that journey's entry screen (row 1 of its column) named `NN - FEATURE (JOURNEY)` (e.g. `12 - COLLABORATE (START A PROJECT)`), placed right after the section's own entry. Set `page.flowStartingPoints = [{nodeId, name}, ...]` in section order. This replaces any earlier starting points on that page, so read the existing list first and keep every entry. Do this for each page (e.g. Desktop, Tablet and Mobile). These starting points let a developer open Present mode and play each journey from its true beginning.

## Frame naming
Name screens like a path, parent first: `NN - feature / journey / step` (for example `01 - authentication / sign in / 2FA verification`, `3.1 - Send Money / Bank Transfer / Transfer Summary`). Every frame name must be unique inside the section (two frames both called "sign up" is a mistake: the second one is `sign up / verify email`). Keep the names when moving screens.
- The first screen of a journey carries the journey name with no step suffix, so the name alone marks the beginning.
- The last screen ends with its outcome word (`/ Success`, `/ Processing`, `/ Completed`), so the name alone marks the end.
- Overlays are named `Modal:Name`, `Dropdown:Name` or `Toast:Name` so they are never mistaken for steps.
- Do not invent labels or markers the design does not contain (no extra START or END stickers); position, naming, the Flow Title and the starting points carry that information.

## Prototype links inside the grid
Check these after layout (use the figma-prototype skill to fix them):
- The primary button of each screen goes to the screen directly below it in its column. The last screen of a journey goes to its outcome or back to the hub.
- Back links and "Already have an account? Sign in" style links go to the hub screen or to the previous row.
- Exit links on the hub screen go to the entry screens of the other columns.
- Triggers open the overlay beside them (a button opens the modal one grid column to its right), and closing it returns to the parent screen.
- Report every button that has no link and every link whose destination is outside the section, instead of guessing a destination. Flag links that look copy-pasted (a button that goes to a screen of another journey).

## Notes
- `devStatus` (Ready for dev) is not available in the plugin API; use the Flow Title status instead and tell the user if they also want the native Dev Mode status set manually.
- Do not apply it to flow names unknown to you without saying the names were your guess.
- After the call, verify by measuring margins (min/max of children), listing each row's sections with their x positions and the gaps between sections and rows, checking that no two screens overlap and that every column's x and every row's y match the grid, listing the flow starting points, and listing each section's Flow Title status next to its border colour. Also run the developer check: for each journey, name its first and last screen and confirm the first is directly under its Flow Title, the last is an outcome at the bottom of the column, and every overlay sits beside its parent screen. Screenshots of very large sections may be too small to judge; take them anyway for the overall shape.
- A failed call rolls back entirely, so remove unsupported API reads rather than wrapping them.
- Section moves with `appendChild` re-parent the node: always set `x` and `y` again afterwards, relative to the section.
- Delete an emptied section (only its cloned Flow Title left) when its screens were merged into another section.