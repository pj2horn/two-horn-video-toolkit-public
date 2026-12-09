# Reference breakdown: "20 video effects in 20 seconds, built by Claude"

A 26 s, 720×720, 30 fps Instagram reel PJ sent on 2026-12-03 as a target to replicate. One locked-off talking-head shot (presenter at a desk, dark green study, lamp left, framed print behind). Every effect is a 0.6–1.2 s overlay on that one shot, cut to the voiceover naming it. These notes are our own frame-by-frame description; the reel itself isn't stored here.

## The frame that never changes (the "chrome")

- **Title pills, top left (0–2 s):** two white rounded pills, black bold sans: "20 video effects in 20 seconds" / "built by **Claude**" (Claude in brand orange).
- **Checklist panel, right edge, whole video:** dark green (#1F3A2C-ish) rounded card with a thin gold border. Mono caps header "IN THIS VIDEO" and a counter "07 / 20". Numbered list of the 20 effect names in white sans. The current item gets a white pill highlight; past items stay, future items dim. Bottom: gold pill button "+ 40 more effects".
- **Pace:** a new effect every ~1.1 s. Each starts on the word, lands its peak in 6–10 frames, holds 10–15 frames, and exits in 4–6 frames. No effect is longer than 1.3 s except the comment CTA.
- **Ingredients used over and over:** a subject matte (person cut out), a clean plate (the empty room, chair visible), and the ability to put graphics **between** background and subject.

## The effects, in order

| # | Time | Name | What you see | How we build it |
|---|---|---|---|---|
| 0 | 0.0–1.2 | Live cursor | A labelled "Claude" cursor drags a selection box around the subject. Corner handles and a live W×H readout ("291 × 452") count as it resizes. | DOM box + 8 handles, GSAP width/height tween, counter text bound to the tween. Cursor SVG with a pill label follows the bottom-right handle. |
| 1 | 1.2–2.3 | Clone row | Copies of the subject appear one after another, receding behind him left and right, smaller and darker with distance, like a chorus line. | Subject cutout video × 6, each scaled 0.85^n, offset x, brightness down, staggered 2 frames in. Placed above the plate, below the real subject. |
| 2 | 2.3–3.5 | Day dial | A cream clock-face dial (numbers, "day"/"dial" in serif italic) rotates in from the right like a sweeping clock hand, fills the background behind him, and sweeps back out. | Big SVG dial behind the subject matte; reveal with a conic clip-path (0→360°) and rotate the dial −30°→0°. Exit is a reverse conic wipe. |
| 3 | 3.5–4.4 | Predict keys | An iOS keyboard slides up from the bottom. The text field types "Predict k…", the predictive bar offers "k / keys / keep", and a key pops up as it's pressed. | Static keyboard SVG/HTML, y slide in 6 f. Typewriter on the field; predictive chips swap per letter; key-press popup scale 1→1.15. |
| 4 | 4.4–5.4 | Orbit ring | Serif capitals "ORBIT RING" circle his head in 3D, passing behind the head on the far side and in front on the near side. | Letters on a CSS 3D ring (rotateY per letter, translateZ radius) around the head; the matte sits between the back half and front half (two copies of the ring with opposite backface clipping). |
| 5 | 5.4–6.4 | Code body | His body turns into colored monospace code text on black; the room goes dark. The text keeps his shape and color (red/white). | Matte → sample the video into a grid of characters each frame (canvas: per-cell luminance/color, draw glyph), background faded to near black. |
| 6 | 6.4–7.6 | Post wall | A wall of tiny post thumbnails fills behind him, row by row, with a counter "823 posts → 1,711 posts" and "DAY 327 → 564". | Grid of 300+ small tiles (shades of green/grey/white), staggered opacity in reading order, behind the matte. Counters tween with tabular numerals. |
| 7 | 7.6–8.4 | Letter dive | Full cream frame with a giant serif "dive". The video plays inside the letters. Camera pushes into the "i" dot and through, back to the shot. | Text-as-mask (background-clip: text over the video, or SVG mask). Scale the type 1→25 centered on the dot, crossfade to the footage at the end. |
| 8 | 8.4–12.6 | Comment drop | The word "EDIT" drops from above into an Instagram comment field, Post is tapped, and the comment stacks into a thread at the top. White pills build the CTA line by line: "Comment EDIT" / "to get access to these" / "+ 40 more effects". | IG comment UI built in HTML; the word drops with overshoot. Comment cards slide down and stack. CTA pills pop in one per phrase on the VO. This is the reel's call to action and the only long beat. |
| 9 | 12.6–14.0 | Layer explode | The whole frame (room, subject, checklist, title, a waveform) separates into stacked glass layers that rotate into 3D, with labels across the top "ROOM / TYPE / ME / LIST / SOUND", then fly back together. | Each layer its own plane in a `perspective` stage; rotateY −35°, translateZ spread 0→120 px per layer; thin white borders. Collapse back with the same ease. |
| 10 | 14.0–14.9 | Sketch words | Cream paper replaces the room behind him; "sketch" is handwritten in pencil and "words" is drawn as an outline, then hatched in red, with a gold underline. | Plate swapped for paper texture behind the matte. SVG stroke-dashoffset draw-on, then a hatch-pattern fill clip reveal. |
| 11 | 14.9–15.9 | Blade slice | A thin white line flashes diagonally across the frame. The picture splits along it; the top half slides a few pixels and snaps back. | Two copies of the frame clipped by a diagonal polygon, offset ±12 px along the cut for 4 frames, white 2 px line flash. |
| 12 | 15.9–17.1 | Head stack | Little label tags with effect names ("Live cursor", "Banknote", "Orbit ring"...) pile up on his head like a stack of cards, wobble, then fly off with motion blur. | Tags drop with stagger + bounce onto the cap; exit with x/y velocity, rotation and a directional blur. |
| 13 | 17.1–18.2 | Rack focus | Focus pulls off him to the lamp behind (he goes soft, room sharp), then back. | Blurred-subject / sharp-plate composite vs. normal. Animate blur on the matte layer only, with a slight focus-breathing scale (1→1.02). |
| 14 | 18.2–19.2 | Banknote | Full-frame engraved currency note: green guilloche border, his face as an engraved oval portrait, the number counting "1 → 174,953", "AI VIDEO EDITING MASTERCLASS", "THIS NOTE IS NOT MONEY". | Still from the shot → line-engraving filter (threshold + horizontal line screen, green ink). Note frame as SVG. Counter tween. Slight push-in. |
| 15 | 19.2–20.2 | Voice note | An iMessage-style voice note bubble slides in top right: play button, waveform, "0:00", avatar, then "Delivered ✓" and a "Voice note" tag. | HTML bubble; waveform bars from the real VO amplitude; progress fill across the bars while he talks. |
| 16 | 20.2–21.0 | Impact frame | Manga impact frame: he becomes black-and-white ink on cream, radial speed lines burst around him, "IMPACT" slams in at the bottom in heavy black type. | Matte → threshold/posterize to 2 tones. Radial speed lines SVG (random-length spokes, seeded). Type scale 1.4→1 in 3 f with a 2-frame white flash and screen shake. |
| 17 | 21.0–22.5 | Dolly zoom | Vertigo: he stays the same size while the room behind him stretches and pulls away. | Plate scale 1.0→1.25 while the subject layer holds (or the reverse). Needs the clean plate so no halo is left where he was. |
| 18 | 22.5–24.0 | Press front | A newspaper front page, "The Daily Reel", headline "20 VIDEO EFFECTS / in 20 seconds, built by Claude", columns of body text listing the effects, and the live video as a halftone photo. | HTML broadsheet layout (serif masthead, rules, columns). Video through a halftone dot shader (or ffmpeg treatment) placed as the photo. |
| 19 | 24.0–24.5 | Paper tear | The newspaper rips down the middle with a jagged edge; both halves fall away left and right to reveal the shot. | Two copies of the page clipped by a jagged polygon; each rotates ±8° and translates out; a paper-fiber white edge stroke along the tear. |
| 20 | 24.5–26.1 | Blow away | He disintegrates into particles that blow off to the left, leaving the empty chair. | Clean plate under the shot. Matte cut into ~4k particles that sample his pixels and drift left with noise, staggered from right to left. |

## What makes it work (rules worth keeping)

1. **One shot, many worlds.** A locked-off camera, a clean subject matte and a clean plate are all you need for 20 looks. Shoot or generate the empty plate every time.
2. **Graphics live between plate and subject.** Most effects (dial, clones, post wall, orbit back half, sketch paper) sit behind him. That reads as designed, not pasted on.
3. **A persistent progress device.** The checklist panel with a moving highlight tells the viewer how far through they are, which keeps them watching to "20 / 20".
4. **Name the effect as it happens.** The VO says the name, the list highlights it, the effect plays. Three channels say the same thing.
5. **Mix three registers.** Phone UI (keyboard, comments, voice note), print (banknote, newspaper, sketch paper, manga) and 3D (orbit, layer explode, dolly). The contrast is the hook.
6. **Short and sharp.** Peaks land in 6–10 frames; exits are 4–6 frames. Never hold a gimmick past ~1.2 s.
7. **The CTA is native UI.** "Comment EDIT" is shown as an actual comment, not just a caption.

## Build notes for our pipeline

- A working builder is in `recipes/20-effects/`. Its 2026-12-03 test reel on a test reel shots has 19 of these 20 effects; blow away and dolly zoom need a clean plate.

- HyperFrames (Higgsfield sandbox, `~/poster_build.py` style) covers all of it. The subject matte comes from `video_background_remover` plus a difference matte, as in `caption-style-pipeline`. The clean plate comes from an image bg-removal fill, or a Higgsfield still of the empty set.
- In After Effects, use a Roto Brush/AI matte, put each effect in its own precomp, and drive the checklist highlight from one slider (`ae-clean-rig` and `th-ae-motion-rules` apply).
- Effects that need per-frame pixel work (code body, blow away, halftone, engraving) are easiest pre-rendered with ffmpeg/Python into a video layer, then composited.
