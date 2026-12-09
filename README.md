# Two Horn video toolkit

Two Horn's Claude skills, verification scripts and motion-effect recipes for video editing, so any Claude project or Claude Code session edits the same way.

This is the public edition. The full studio playbook stays private.

## What's in it

| Path | What it is |
|---|---|
| `CLAUDE.md` | Instructions Claude Code reads automatically when it opens this repo |
| `skills/` | PJ's Claude skills: `th-video-editor`, `th-motion-graphics`, `th-character-animation`, `th-youtube`, `th-ae-motion-rules` (kinetic type, brand motion bundles, transitions, 3D depth in AE) |
| `scripts/` | Runnable checks and analysis tools (below) |
| `higgsfield/skills/` | Higgsfield's MIT-licensed Blender (17) and DaVinci colorist skills, verbatim with their licenses; provenance in `higgsfield/README.md` |
| `recipes/20-effects/` | Working HyperFrames builder for those effects (head tracking, pixel pre-renders, page generator) |
| `docs/reference-20-effects.md` | Frame-by-frame breakdown and build recipe for the "20 effects in 20 seconds" reel |
| `hyperframes/th-fx-reel/` | 21 reusable motion effects (live cursor, orbit ring, ASCII body, letter dive, layer explode, blade slice, banknote, impact frame, dolly zoom, paper tear, particle blow-away…) as HyperFrames scenes, with a demo reel and a reuse guide |
| `docs/higgsfield-skills-catalog.md` | Every Higgsfield skill, workflow and recipe Claude can use, rated, with what each is for |

## Scripts

Need `ffmpeg` (Mac: `brew install ffmpeg`) and, for the Python ones, `pip install -r requirements.txt`.

| Script | Does |
|---|---|
| `verify.sh out.mp4 [lufs]` | The full check: spec, loudness vs -14 LUFS, black/frozen frames, dead air, cut list, cuts under 3 frames, frames either side of every cut, contact sheet. Writes `verify_<name>/` |
| `cuts.sh in.mp4` | Scene-change times |
| `contact_sheet.sh in.mp4 [out.png]` | 30-frame contact sheet of the whole video |
| `review_render.sh in.mp4 [start] [len]` | Small fast review copy |
| `beats.py song.mp3 --downbeats 4` | BPM, beat times and bar starts for cutting on the beat |
| `transcribe.py in.mp4 --srt out.srt` | Word-timed transcript (faster-whisper) for selects, paper edits, captions |
| `script_diff.py script.txt transcript.txt` | Clipped, dropped or doubled words |
| `install-higgsfield-ae-skills.sh [--list]` | Installs/updates Higgsfield's 13 After Effects skills from npm and links them into `~/.claude/skills` as `higgsfield-*` |
| `install-higgsfield-app-skills.sh [--list]` | Links Higgsfield's Blender, DaVinci, Premiere, Photoshop and Illustrator skills into `~/.claude/skills` as `higgsfield-*` |
| `captions_vs_face.py out.mp4 caps.srt X Y W H` | Captions sitting on faces or outside the 9:16 safe zone |

## Using it

- **Claude Code (Mac or cloud):** clone the repo, or add it to the session. `CLAUDE.md` loads by itself.
- **A claude.ai project:** connect the repo to the project (GitHub in project files), then add this line to the project instructions: *Follow the skills in the Two Horn video toolkit for all video work.*
- **Skills on your account:** upload any folder in `skills/` as a Claude skill.
