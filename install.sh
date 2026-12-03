#!/usr/bin/env bash
# Copy every skill in this repo into the user-level skills folder.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)/.claude/skills"
mkdir -p "$HOME/.claude/skills"
cp -r "$src"/. "$HOME/.claude/skills/"
echo "Installed $(ls "$src" | wc -l) skills into ~/.claude/skills"
