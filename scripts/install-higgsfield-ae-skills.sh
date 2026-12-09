#!/usr/bin/env bash
# Install Higgsfield's After Effects skills (from the public npm package
# fnf-after-effects-mcp) and link them into Claude Code's skills folder.
# The skill text is Higgsfield's and is not redistributed in this repo;
# this script fetches the current version straight from npm.
#
#   scripts/install-higgsfield-ae-skills.sh            # install / update + link
#   scripts/install-higgsfield-ae-skills.sh --list     # show what is linked
set -euo pipefail

DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"

if [[ "${1:-}" != "--list" ]]; then
  command -v npm >/dev/null || { echo "npm not found (brew install node)"; exit 1; }
  npm install -g --ignore-scripts fnf-after-effects-mcp@latest
fi

ROOT="$(npm root -g)/fnf-after-effects-mcp"
SRC="$ROOT/skills/after-effects"
[[ -d "$SRC" ]] || { echo "Package skills not found at $SRC"; exit 1; }
VER="$(node -p "require('$ROOT/package.json').version")"

mkdir -p "$DEST"
for d in "$SRC"/*/; do
  name="$(basename "$d")"
  link="$DEST/higgsfield-$name"
  if [[ "${1:-}" == "--list" ]]; then
    [[ -L "$link" ]] && echo "linked  higgsfield-$name -> $(readlink "$link")"
    continue
  fi
  ln -sfn "$d" "$link"
  echo "linked  higgsfield-$name"
done
echo "fnf-after-effects-mcp $VER -> $DEST"
echo "Start with higgsfield-ae-clean-rig; it loads the companion modules itself."
