---
name: "figma-prototype"
description: "Build and wire Figma prototypes via the Plugin API: page links, component variants, overlays, animations, video, scroll, flow starting points, and verification."
---

# Figma prototype

Use when asked to prototype a Figma design: link screens, wire buttons, make components interactive, add transitions or animation, handle video, or fix prototype behaviour. Always follow the `figma-use` rules for `use_figma` calls (create a session first, load fonts, one failing call rolls everything back). Pair with `figma-flow-sections` when the page is organised into flows.

## 1. Plan before wiring
- List the screens per flow and which element goes where (nav, logo, CTAs, cards, footer links, list rows, breadcrumbs, search).
- Decide what is NOT linkable and say so: buttons needing a backend (Track my order), real contact details (call, email, WhatsApp), real store links, anchors with no target. Do not invent destinations.
- If registration/sign-up happens in a mobile app, point those CTAs to a Get-the-app screen, not a web form.
- Mirror an existing wired page when building another size (desktop -> tablet -> mobile) instead of re-deriving rules.

## 2. Core API
- Always `await node.setReactionsAsync([...])` (sync setter is not allowed). It replaces all reactions on that node, so send the full list.
- Shape: `{trigger:{type:'ON_CLICK'}, actions:[{type:'NODE', destinationId, navigation:'NAVIGATE', transition:null, resetVideoPosition:false, resetScrollPosition:true}]}`.
- Triggers: ON_CLICK, ON_HOVER, ON_PRESS, ON_DRAG, MOUSE_ENTER, MOUSE_LEAVE, MOUSE_UP, MOUSE_DOWN, ON_KEY_DOWN, AFTER_TIMEOUT (needs `timeout` in seconds), ON_MEDIA_HIT, ON_MEDIA_END. Check the current typings if a trigger is rejected.
- Action types: `NODE` (navigation NAVIGATE | OVERLAY | SWAP | SCROLL_TO | CHANGE_TO), `BACK`, `CLOSE`, `URL` (`url`, `openInNewTab`), `UPDATE_MEDIA_RUNTIME` (video), `SET_VARIABLE`, `SET_VARIABLE_MODE`, `CONDITIONAL`.
- Self-navigation (a frame linking to the frame that contains the element) is rejected; skip it (e.g. the active nav item on its own page).
- Cross-page nodes: call `figma.setCurrentPageAsync(page)` before reading or editing nodes on another page, and read reactions into plain JSON (`JSON.parse(JSON.stringify(node.reactions))`) before switching pages.
- Reactions can live on frames, instances, text, vectors. Prefer putting them on the whole button frame/instance, not an inner text, so the full hit area works.

## 3. Page-to-page linking
- Always set `resetScrollPosition:true` on NAVIGATE actions so every page opens from the top.
- Scrolling pages: `frame.overflowDirection = 'VERTICAL'` (not 'VERTICAL_SCROLLING'); keep sticky headers / browser chrome fixed with `frame.numberOfFixedChildren = N` where the fixed layers are the LAST N children (move them to the end of the children list).
- Flow starting points: `page.flowStartingPoints = [{nodeId, name}]` (replaces all existing ones, so pass every flow). One per flow section, named like the section, pointing to the first screen.
- Wire by rules, not by hand: match on node name and first text (e.g. `Button|Get the app`), then apply the same destination. Handle duplicate keys by order of occurrence.
- Typical map: logo -> Home; nav items -> their pages; header/CTA 'Get the app' / 'Download' / 'Become a ...' -> Get-the-app; 'Contact Support' -> Help; 'Track ...' -> Track screen; category cards -> category pages; question rows -> Article; search button -> results; breadcrumbs -> parent; footer links by text.

## 4. Cloned or resized screens (desktop -> tablet -> mobile)
- Clones copy reactions that still point at the ORIGINAL frames. Build a map `oldFrameId -> newFrameId` and retarget every NODE action; drop actions whose destination is an old frame with no mapping.
- Rebuild wiring by a dictionary: for each original frame, key `nodeName|firstText` -> reactions; apply to the matching nodes in the clone with the destinations remapped.
- Destinations that are component variants (accordions, toggles) are valid and must be left alone.
- Replaced headers/footers (cloned from another page) have no reactions: wire them explicitly.

## 5. Component and variant prototypes
- Interactive states live on the component set: create variants (Default / Hover / Pressed / Open / Closed / On / Off) with the same layer names, then add reactions on the variant components with `navigation:'CHANGE_TO'` and `destinationId` = the target variant component id. Instances inherit these reactions.
- Accordions: Closed -> ON_CLICK CHANGE_TO Open; Open -> ON_CLICK CHANGE_TO Closed. Toggles, tabs, checkboxes, dropdown open/close, button hover/press work the same way.
- Hover: ON_HOVER (or MOUSE_ENTER/MOUSE_LEAVE) on a variant to CHANGE_TO the hover variant, and back on leave.
- When cloning instances, their component-level reactions come with them; do not rewrite them unless destinations changed.
- Create instances with `component.createInstance()` and edit text via `setProperties` or after loading fonts.

## 6. Overlays
- `navigation:'OVERLAY'` opens a frame above the current screen (menus, modals, toasts, dropdowns, tooltips). Settings on the action: `overlayRelativePosition` or position type (center, top-left..., manual), `overlayBackground` (scrim colour/opacity), `overlayBackgroundInteraction` (CLOSE_ON_CLICK_OUTSIDE or NONE).
- Close with a `CLOSE` action on the button, or let the scrim close it. Use `SWAP` to replace one overlay with another.
- Mobile menu: header icon -> OVERLAY of a menu frame; close icon -> CLOSE; menu links -> NAVIGATE (navigating from an overlay closes it).
- Toasts: add an `AFTER_TIMEOUT` reaction on the overlay frame with a `CLOSE` action.

## 7. Animation and transitions
- Transition object on a NODE action: `{type:'SMART_ANIMATE'|'DISSOLVE'|'MOVE_IN'|'MOVE_OUT'|'PUSH'|'SLIDE_IN'|'SLIDE_OUT', easing:{type:'EASE_IN_AND_OUT'|'EASE_IN'|'EASE_OUT'|'LINEAR'|'GENTLE'|'QUICK'|'BOUNCY'|'SLOW'|'CUSTOM_CUBIC_BEZIER'|'CUSTOM_SPRING'}, duration: seconds, direction:'LEFT'|'RIGHT'|'TOP'|'BOTTOM'}`. Use `transition:null` for an instant cut. Typical: pages = null or DISSOLVE 0.2-0.3s; overlays = MOVE_IN / SLIDE_IN 0.25-0.35s EASE_OUT; hover = SMART_ANIMATE 0.15-0.2s.
- Smart animate matches layers by NAME and type between the two frames/variants: keep names identical, change only position, size, opacity, rotation, fill. Unmatched layers dissolve.
- Looping / sequenced motion: `AFTER_TIMEOUT` reactions chained frame A -> B -> A with SMART_ANIMATE and the same timeout (use for hero loops, onboarding steps, marquees you cannot animate natively). Marquees: a wide track frame moved between two keyframe frames.
- Scroll-linked effects are not available; approximate with sticky/fixed children and SCROLL_TO.
- Anchor links: `navigation:'SCROLL_TO'` with `destinationId` = a node inside the same scrolling frame (only when the target is a real layer on the page).
- Only claim an animation works after confirming the layers share names across the two states.

## 8. Video and media
- Video playback in prototypes uses a video fill on a layer (`fill.type === 'VIDEO'`). Control it with `UPDATE_MEDIA_RUNTIME` actions: `mediaAction` PLAY | PAUSE | TOGGLE_PLAY_PAUSE | MUTE | UNMUTE | TOGGLE_MUTE_UNMUTE | SKIP_FORWARD | SKIP_BACKWARD | SKIP_TO (with `amountToSkip` / `newTimestamp`) and `destinationId` = the video layer. Triggers ON_MEDIA_HIT (timestamp) and ON_MEDIA_END can start the next step.
- `resetVideoPosition:true` on NODE actions restarts videos on the destination.
- Reserve a clearly named slot (e.g. `GIF slot — drop hero gif here (1180x860)`) when the asset does not exist yet; do not fake a video.
- To export a prototype/animation as a video or GIF use the Figma MCP export tool (`export_video`; load its schema with ToolSearch first and follow it exactly). Generated or exported assets expire (check the returned URL lifetime) and the network proxy may block downloading them: tell the user to save the files.

## 9. Variables and logic (advanced)
- `SET_VARIABLE` / `SET_VARIABLE_MODE` actions and `CONDITIONAL` (if/else on variable values) drive stateful prototypes (tabs, cart counters, light/dark mode, form steps). Create the variables first, bind them to the layers they change, then reference the variable ids in the actions. Read the typings for exact value shapes before writing them.

## 10. Device, background and viewing setup
- Frame size = device (desktop 1512, tablet 1180, mobile 402). Prototype background and device presets are set in the Prototype panel, not via API; tell the user if they need a device frame.
- Fixed headers: the header is absolute-positioned and the last child; set `numberOfFixedChildren`.

## 11. Verify
- Count reactions per screen and list NODE destinations; every destination must exist in the intended set (variant destinations on the Components page are fine).
- List buttons without reactions and explain each (intentional or missed).
- Confirm starting points and scroll-reset are present. Screenshots do not show interactions: tell the user to play the prototype and report any broken link.
- Report what is not linked and why (backend, contacts, store links, anchors).

## Pitfalls checklist
- Sync `reactions =` fails: use `setReactionsAsync`.
- Self-links and links to deleted nodes throw; one failure rolls back the whole call, so catch per node and report.
- Old destinations survive cloning; always remap.
- Rebuilding a node (remove/recreate) deletes its reactions and breaks links pointing at it; re-wire.
- Reading `findOne` on non-container nodes throws: guard with `'findOne' in node`.
- Rate/size: wire in batches per page inside `try/catch` and return counts.