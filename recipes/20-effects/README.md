# 20-effects builder (HyperFrames)

Rebuilds the effects from `docs/reference-20-effects.md` on any talking-head footage. First used on 2026-12-03 for a 25 s test reel on a test reel shots: 19 effects with the checklist panel, the "Comment EDIT" CTA and SFX.

## Inputs (in `assets/`)
- `plate.mp4`: the edited shot sequence, 1080×1920, with the voice track.
- `cutout.webm`: the same timeline as a subject cutout with alpha (VP9). In the Higgsfield sandbox this comes from `video_background_remover` plus a difference matte; see `caption-style-pipeline`.
- `plate_blur.mp4`: the plate blurred (ffmpeg `gblur=sigma=18`), for the rack focus.
- `music.mp3`, `sfx/*.mp3` (CC0, from Higgsfield's reel-effects pack), `gsap.min.js`, `fonts/InstrumentSerif-400-italic.woff2`.

## Steps
1. `python3 track_head.py assets/cutout.webm` writes `head.json`, used by the head-anchored effects (orbit ring, head stack).
2. `python3 prerender.py` writes the per-pixel effects: banknote engraving, manga impact, halftone and code body. Set the source times at the top.
3. Edit the `FX` table in `gen.py` (name, start, end, full-screen) to match the voiceover, then run `python3 gen.py`. That writes `index.html` from `style.css` and `anim.js`.
4. `npx hyperframes lint .` should report 0 errors. Then snapshot the beats, review them, and render with `npx hyperframes render . -o renders/out.mp4`.

## Gotchas we hit
- A `<video>` inside a timed wrapper (`class="clip"` with `data-start`) renders the wrong frames. Keep the wrappers untimed and show or hide them from GSAP.
- When effects run back to back, the side panel's per-effect show/hide fights itself. Hide it once for the whole run.
- A head width taken from the matte comes out too small on close-ups, so give ring radii a floor (`max(260, w*1.45)`).
- On 9:16 close-ups the side panel covers the face unless it's narrow (~250 px).
- Blow away and dolly zoom need a clean plate (the room without the subject). Generate or shoot one if you want them.
