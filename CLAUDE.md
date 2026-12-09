# Two Horn video toolkit: instructions for Claude

This repo is PJ's (Two Horn) video editing setup. For any video work in a project or session that has this repo:

1. Load the matching skill from `skills/` before starting:
   - `th-video-editor`: edits, grades, effects, presets, DCTLs (Premiere / Resolve)
   - `th-motion-graphics`: After Effects supers, lower thirds, cards, end cards, conforms
   - `th-character-animation`: Blender / AE / Premiere character episodes
   - `th-youtube`: the faceless business-documentary channel (scripts, VO, thumbnails)
   - `th-ae-motion-rules`: the craft rules for any After Effects motion build (kinetic type, motion bundles, transitions, depth)
   - Higgsfield's own skills: see `docs/higgsfield-skills-catalog.md`. Blender and DaVinci ones are in `higgsfield/skills/`; the rest install with `scripts/install-higgsfield-ae-skills.sh` and `scripts/install-higgsfield-app-skills.sh`.
2. Never say an edit is done until `scripts/verify.sh <render>` has run, you have looked at the contact sheet and cut frames it writes, and you have fixed what it flagged (up to 3 rounds). Then report what passed, what you fixed, and what is left to PJ's taste.
3. Short replies, a recommended choice, one setup step at a time. Never email anyone without PJ's approval.

Effect references to replicate are in `docs/reference-*.md` (e.g. `reference-20-effects.md`).
