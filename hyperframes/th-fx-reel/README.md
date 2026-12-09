# th-fx-reel: 21 motion effects, one per beat

A HyperFrames build of the "20 effects in 20 seconds" reel format, done in Two Horn's look on a test reel footage. Each effect is its own scene file in `compositions/`, so any one can be lifted into another project. A HUD (`compositions/hud.html`) numbers them on screen as they play.

**Look:** lime `#dbff00`, ink `#0b0b0b`, bone `#f1eee6`, hot `#ff4a1c`. Fonts: Archivo Black, Oswald, Inter, Space Mono, EB Garamond (all bundled).

## Run it

```bash
scripts/prep-assets.sh /path/footage.mp4 /path/matte_luma.mp4 /path/music.mp3   # builds assets/ (not in git)
node <SKILLS>/hyperframes/scripts/plugin-cli.mjs preview      # Studio preview
node <SKILLS>/hyperframes/scripts/plugin-cli.mjs render . --fps 24 --quality delivery -o renders/th-fx-reel.mp4
```

`prep-assets.sh` makes `cutout.webm` (subject with alpha from the matte), `bg_blur.mp4` (a pre-blurred plate) and `track.json`/`track.js` (per-frame head and body box from the matte, via `scripts/headtrack.py`). Any matte works: Resolve Magic Mask, AE Roto Brush, Runway, or the Higgsfield/HeyGen cutout tools.

## The effects

| # | File | Effect | Beat in the demo |
|---|---|---|---|
| 01 | `fx-01-live-cursor` | Named AI cursor drags a selection box onto the subject; box tracks them with a live W×H readout | 0.00 |
| 02 | `fx-02-clone-row` | Cut-out clones slide out to both sides, each a few frames late | 1.40 |
| 03 | `fx-03-day-dial` | Clock dial swings in behind the subject, hand sweeps | 2.40 |
| 04 | `fx-04-predict-keys` | Phone keyboard types the spoken line and taps the predicted word | 3.95 |
| 05 | `fx-05-orbit-ring` | Ring of letters orbits the head, passing behind and in front | 5.95 |
| 06 | `fx-06-code-body` | Background to scrolling terminal, subject as live ASCII | 7.20 |
| 07 | `fx-07-post-wall` | 10×10 waffle fills while a stat counts up | 8.30 |
| 08 | `fx-08-letter-dive` | Paper sheet with a word cut out; camera dives through a letter into the next shot | 9.55 |
| 09 | `fx-09-comment-drop` | Comment box types, posts, posted comment drops and racks up likes | 10.95 |
| 10 | `fx-10-layer-explode` | Frame swings into 3D and splits into its real layers, then snaps flat | 12.30 |
| 11 | `fx-11-head-stack` | Word tags drop and pile on the tracked head, then get flicked off | 13.35 |
| 12 | `fx-12-blade-slice` | Blade streak cuts the frame diagonally; halves part to show the stat | 14.43 |
| 13 | `fx-13-sketch-words` | Ruled paper behind the subject; a word drawn in pencil strokes, then hatched | 15.96 |
| 14 | `fx-14-rack-focus` | Type sharp over a soft shot, focus pulls to the subject, type goes soft | 17.10 |
| 15 | `fx-15-banknote` | Engraved banknote with the subject as the line-screen portrait, stat as the denomination | 18.24 |
| 16 | `fx-16-voice-note` | Voice-note bubble plays (waveform, timer), then Delivered | 19.28 |
| 17 | `fx-17-impact-frame` | Manga freeze: flash, halftone subject, speed lines, slammed word, shake | 20.20 |
| 18 | `fx-18-dolly-zoom` | Vertigo move: background rushes in while the subject shrinks | 21.94 |
| 19 | `fx-19-press-front` | Newspaper front page with the subject as a halftone photo… | 22.84 |
| 20 | (same file) | …which tears in half to reveal the shot | 23.90 |
| 21 | `fx-21-blow-away` | End card wipes in; subject disintegrates into drifting particles | 24.40 |

## Reusing one effect

1. Copy the scene file (and `assets/track.js` if it follows the subject: 01, 05, 11) into the other project's `compositions/`.
2. Mount it in `index.html` with a host: `<div class="clip" data-composition-id="<id>" data-composition-src="compositions/<file>.html" data-start="S" data-duration="D" data-track-kind="graphics" style="z-index:…">`. The `<id>` is the file's `data-composition-id`.
3. In the scene, set `SCENE_START = S` and every `<video>`'s `data-media-start` to `S` (or the matching time in the source) so footage, cut-out and track stay in sync.
4. Change the copy: text in the markup, or the scene's `data-composition-variables` (cursor name, comment handle and text, etc.).
5. Pixel looks on footage (ASCII, halftone, line screen) are media treatments in `data-color-grading`; change them with `hyperframes media-treatment --selector "#id" --grading '{…}' --apply`, not CSS filters.
6. `hyperframes check`, then snapshot the start, peak and end of the effect before rendering.

**Layer order that sells most of these:** footage → graphics → cut-out → front type. Behind-the-subject effects (03, 05, 07, 13, 18) need the cut-out on top; full-frame ones (06, 08, 15, 19) replace the footage for their beat.

## Rules that came out of the build

- Time a `<video>`, never its wrapper; put transforms on an untimed wrapper div, not on a treated video.
- Clones of the same video need staggered `data-media-start` values or the renderer dedupes them.
- Halftone circles keep a face readable; line screens and engraving lose it below ~400 px. Raise contrast before raising dot size.
- Land each effect on the spoken word (word times from `transcribe.py`), and land the cut-crossing ones (08, 18) on the cut frame.
