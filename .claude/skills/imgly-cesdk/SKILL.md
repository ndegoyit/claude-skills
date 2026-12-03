---
name: "imgly-cesdk"
description: "Build a custom photo, video or design editor with the IMG.LY CreativeEditor SDK (CE.SDK): Canva-like editors, templates, print and merch customisers, social posts, crop, filters, background removal and server-side creative automation on Web (React, Next.js, Vue, Svelte, Angular, vanilla JS, Node), iOS, Android, Flutter or React Native; also CE.SDK docs lookups and how-it-works explanations."
---

# IMG.LY CE.SDK (loader)

IMG.LY's official skills (https://github.com/imgly/agent-skills). CE.SDK is a commercial SDK: free to evaluate, but a production app needs an IMG.LY licence key, which the user supplies; never ask for or print it.

1. If not already cloned in this session: `git clone --depth 1 https://github.com/imgly/agent-skills` into a fresh empty directory.
2. Pick the skill in `plugins/cesdk/skills/` and read its SKILL.md in full, then follow it exactly; each skill's `references/` folder (one subfolder per platform and framework) is relative to it:
   - `build`: implement features or scaffold a complete CE.SDK project.
   - `docs`: look up guides, API signatures, config and setup for an existing integration.
   - `explain`: how CE.SDK works (scenes, blocks, fills, effects, timeline, export, plugins).
3. Not for one-off image or video processing scripts (ffmpeg, sharp, Pillow); handle those directly.