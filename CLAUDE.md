# Claude skills library

This repo is the durable home of my Claude Code skills. Each skill lives in `.claude/skills/<name>/SKILL.md`.

## Rule for Claude
Whenever a new skill is installed or created in any session where this repo is attached:
1. Copy the skill folder into `.claude/skills/<name>/` in this repo (don't overwrite an existing one without asking).
2. Commit with a message like `Add <name> skill` and push to `main`.

## Using the skills
- Sessions that include this repo load these skills automatically.
- To use them while working in another repo, run `./install.sh` (copies them into `~/.claude/skills/`).
