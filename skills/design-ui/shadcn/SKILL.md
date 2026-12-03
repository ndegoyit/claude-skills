---
name: "shadcn"
description: "Official shadcn skill: add, search, fix, debug, style and compose shadcn/ui components and projects, including chat interfaces, registries, presets and any project with a components.json file."
---

# shadcn (loader)

The official skill from the shadcn/ui repo (https://github.com/shadcn-ui/ui).

1. If not already cloned in this session: `git clone --depth 1 --filter=blob:none --sparse https://github.com/shadcn-ui/ui` into a fresh empty directory, then `git sparse-checkout set skills/shadcn` inside it (the full repo is large).
2. Read `skills/shadcn/SKILL.md` in that clone in full and follow it exactly; its rules and references are relative to that folder.
3. Run shadcn CLI commands only inside the user's project.