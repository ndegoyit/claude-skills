#!/usr/bin/env bash
# Copy every skill in this repo into the user-level skills folder (flattened, no categories).
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)/skills"
mkdir -p "$HOME/.claude/skills"
n=0
for d in "$root"/*/*/; do cp -r "${d%/}" "$HOME/.claude/skills/"; n=$((n+1)); done
echo "Installed $n skills into ~/.claude/skills"
