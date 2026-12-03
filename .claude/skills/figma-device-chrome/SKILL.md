---
name: "figma-device-chrome"
description: "Add the fixed device/browser chrome UI-kit header (status bar + URL bar) from the Components page above each page's main site header on desktop, tablet and mobile screens."
---

# Figma device chrome (fixed UI-kit header)

Use when screens should show the device or browser chrome (status bar, browser URL bar) at the very top, fixed in the prototype and sitting above the site's own header.

## 1. Pick the component
Look on the file's Components page (`figma.root.children.find(p => p.name.includes('Components'))`, then `setCurrentPageAsync`) for component sets whose names start with the device, e.g.:
- Desktop: `IOS Desktop / Chrome Browser & URL` (also Windows and Safari versions). Variant `Theme=Light, Multiple Tabs=False, Favourite=False` is 1440x80.
- Tablet: `IOS iPad / Browser Chrome` (or `Browser Safari`). Variant `Theme=Light, Size=True` is 1024x74 (24px status bar + 50px bar).
- Mobile: `IOS iPhone / Browser Chrome` (or `Browser Safari`). Variant `Theme=Light, Size=True` is 375x104 (54px status bar with notch + 50px bar).
Others exist (Android, Dark theme, Size=False shorter bar, status bars, keyboards, home indicators, tab bars). Default to Chrome + Light + the tall variant matching what the desktop pages already use; if the user names another (Safari, dark), use that. Match what the desktop pages use first: read an existing chrome instance's main component with `getMainComponentAsync()`.

## 2. Add it to each screen
For every page frame that has a `Site header (sticky)` child (skip states boards, overlays and frames without a header):
1. Remove any existing `Browser chrome (fixed)` child.
2. `const inst = variantComponent.createInstance(); inst.name = 'Browser chrome (fixed)'; frame.appendChild(inst);`
3. `inst.layoutPositioning = 'ABSOLUTE'; inst.x = 0; inst.y = 0; inst.resize(frame.width, chromeHeight);` (stretch width to the screen, keep the component's height: desktop 80, tablet 74, mobile 104).
4. Set the URL text property (find the key with `/url/i` in `inst.componentProperties`, type TEXT) to the real domain, e.g. `sendo.express`; tab-name property if present.
5. Make room: `frame.paddingTop += chromeHeight` and move the site header down: `header.y += chromeHeight`.

## 3. Fixed and on top
- Layer order: the chrome must be the LAST child of the frame, with the site header second-to-last, so the chrome sits above the header. Append the chrome after the header.
- `frame.numberOfFixedChildren = 2` (header + chrome) and `frame.overflowDirection = 'VERTICAL'` so both stay put while the page scrolls in the prototype. If a page has no site header, use 1.

## 4. Afterwards
- The pages got taller: resize any flow sections to lowest child bottom + 500 (see `figma-flow-sections`).
- Keep the chrome as a component instance (never detach) so the UI kit can update it.
- Verify: count frames given a chrome, confirm the chrome is the last child, width equals the frame width, `numberOfFixedChildren` is 2, and list pages skipped and why.
- Screens inside overlays (e.g. a mobile menu overlay) do not get a chrome.