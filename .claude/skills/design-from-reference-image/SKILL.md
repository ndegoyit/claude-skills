---
name: "design-from-reference-image"
description: "Use when the user gives a reference picture or screenshot to design from. Recreate it exactly, nothing added or removed; only the text content and brand tokens change."
---

# Design from a reference image

When the user supplies a reference picture (screenshot, mockup, dashboard, card, screen) and asks for a design "like this", "exactly like this" or "based on this", the reference is the spec. Reproduce it faithfully.

## The rule
Nothing more, nothing less. Only two things may differ from the reference:
1. **Text content**: swap the reference's copy, labels, numbers and names for the content of the thing being designed.
2. **Brand tokens**: use the project's own design system (colours, text styles, spacing, radius, components) in place of the reference's colours and fonts, unless the user says to keep them.

## Before building
1. Look at the reference closely and list every element in order: sections, rows, cards, headers, controls, icons, chips, charts, dividers, captions, empty space.
2. Note the structure of each: how many items, how they are arranged, what sits left/right/top/bottom, which parts are bordered or filled, relative proportions.
3. Map each reference element to the design's content, one to one. Count must match (4 stat cards stay 4, 3 panels stay 3, the same chart types stay the same chart types).
4. Map reference colours to the nearest tokens in the project's design system (tints for tiles and chart fills, strong tokens for lines and caps). Bind variables and text styles; reuse existing components (chips, buttons, rows, inputs) instead of drawing lookalikes.

## While building
- Keep the reference's layout, order, hierarchy, density and spacing rhythm.
- Do NOT add elements the reference doesn't have: no extra banners, legends, tooltips, helper text, buttons, tabs or decorative items.
- Do NOT remove elements the reference has. If an element has no real data, keep the element and give it empty or placeholder content for that state rather than deleting it.
- Do NOT restyle, reorder or "improve" the composition.
- Keep sample data internally consistent (totals add up, percentages match).
- Follow the project's standing rules (variables, components, fonts) for how things are built, but never to change what the picture shows.

## If something must deviate
Only deviate when the reference literally cannot work with the content (e.g. 4 bars needed but data has 3 categories). Make the smallest change, keep the look, and say so in one line.

## After building
1. Take a screenshot and compare it side by side with the reference: same sections, same count of items, same arrangement.
2. Fix any drift (anything added, missing, reordered or restyled).
3. Report briefly: how the reference elements were mapped to the content, any element that had to be adapted, and any removed existing element, so the user can object.

## Ask only if needed
If the reference is ambiguous about what content goes where, ask one short question. Otherwise just build it.