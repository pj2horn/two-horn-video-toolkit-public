#!/usr/bin/env bash
# Link Higgsfield's local-app skills (Blender, DaVinci, Premiere, Photoshop, Illustrator)
# into Claude Code's skills folder as higgsfield-<name>.
#   - Blender and DaVinci skills are MIT-licensed and live in this repo (higgsfield/skills/).
#   - Premiere, Photoshop and Illustrator packages ship no license, so their skill text is
#     not stored here; this script downloads the pinned npm tarballs into
#     ~/.cache/higgsfield-skills and links from there.
# After Effects has its own installer: scripts/install-higgsfield-ae-skills.sh
#
#   scripts/install-higgsfield-app-skills.sh           # install / update + link
#   scripts/install-higgsfield-app-skills.sh --list    # show what is linked
set -euo pipefail
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
CACHE="${HIGGSFIELD_SKILLS_CACHE:-$HOME/.cache/higgsfield-skills}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
# package@version  (bump deliberately)
PKGS=("@higgsfield_org/premiere-mcp@0.1.3" "@higgsfield_org/photoshop-mcp@0.1.3" "@higgsfield_org/illustrator-mcp@0.1.2")

if [[ "${1:-}" == "--list" ]]; then
  for l in "$DEST"/higgsfield-*; do [[ -L "$l" ]] && echo "linked  $(basename "$l") -> $(readlink "$l")"; done
  exit 0
fi

mkdir -p "$DEST" "$CACHE"
link() { ln -sfn "$1" "$DEST/higgsfield-$(basename "$1")"; echo "linked  higgsfield-$(basename "$1")"; }

for d in "$REPO"/higgsfield/skills/blender/*/ "$REPO"/higgsfield/skills/davinci/*/; do link "${d%/}"; done

for spec in "${PKGS[@]}"; do
  name="${spec%@*}"; ver="${spec##*@}"; short="${name##*/}"
  out="$CACHE/$short-$ver"
  if [[ ! -d "$out" ]]; then
    mkdir -p "$out"
    curl -fsSL "https://registry.npmjs.org/$name/-/$short-$ver.tgz" | tar xz -C "$out"
  fi
  for d in "$out"/package/dist/skills/*/*/; do link "${d%/}"; done
done
echo "Done. Start a new Claude Code session to load them."
