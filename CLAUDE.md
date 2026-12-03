# Claude skills library

This repo is the durable home of my Claude Code skills, grouped by category.

## Layout
- `skills/<category>/<name>/SKILL.md`: the real skill folders.
- `.claude/skills/<name>`: a symlink to `../../skills/<category>/<name>`, so sessions with this repo attached load every skill.
- `README.md`: the categorized index.

Categories: design-ui, figma, 3d-threejs, animation-video, vercel, vercel-plugin-dev, dev-workflow, code-quality-testing, browser-testing, research-content, writing-copy, thinking-planning, documents-office, personal-meta.

## Rule for Claude
Whenever a new skill is installed or created in any session where this repo is attached:
1. Pick the best-fitting category (add a new one only if none fits) and copy the skill folder into `skills/<category>/<name>/`. Don't overwrite an existing skill without asking.
2. Add the symlink: `ln -s ../../skills/<category>/<name> .claude/skills/<name>`.
3. Add a row for it in the matching README.md table and update the counts.
4. Commit with a message like `Add <name> skill` and push to `main`.

## Using the skills elsewhere
Run `./install.sh` to copy them all (flattened) into `~/.claude/skills/`.
