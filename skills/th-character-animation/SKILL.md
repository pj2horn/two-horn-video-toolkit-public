---
name: "th-character-animation"
description: "Produce Two Horn character-animated explainer or exercise episodes (kids' health, onboarding, how-to) in Blender, After Effects and Premiere, from rigs and shot templates to sign-off."
---

# Two Horn character animation (Blender → After Effects → Premiere)

Use this skill for any series of short character-animated episodes where a mascot
cast teaches or coaches a viewer: kids' therapy exercises, patient education, product
how-tos, app onboarding. It covers character build, shot setup, rendering, compositing
handoff, finishing and sign-off. Pricing lives in the two-horn-quote skill; final edit
and grade standards live in th-video-editor.

Helper scripts (`th_common.py`, `th_scene_setup.py`, `th_cutaway_rig.py`, `th_render.py`)
and reference docs (naming, AE handoff, sign-off checklist, Mac setup, shot-list template)
were first written for the MyoWay project. Copy them into the project's `scripts/` and
`reference/` folders, or rebuild them from the descriptions below if missing.

## 0. Before anything: inputs you must have

1. **Client brief** (BRIEF.md in the project folder): cast table with hex colors, world,
   tone, episode list, clinical or legal guardrails. If it doesn't exist, write it first
   and get PJ to approve it. Every agent and every script reads from it.
2. **Protocol / content source** signed off by the subject-matter expert (for health
   clients: the clinician). Reps, holds and wording come from them, never from us.
3. **Deliverable spec**: aspects (16x9, 9x16, 1x1), episode length, whether app loops
   are needed, voice (human talent vs. AI scratch), music source.

## 1. Folder and naming conventions

Project root: `<CLIENT>_<PROJECT>/` with these folders:

```
00_brief/  01_scripts/  02_boards/  03_characters/  04_shots/  05_renders/
06_ae/  07_audio/  08_edit/  09_deliver/  skill_notes.md
```

Shot files: `PRJ_E09_S030_doalong_v001.blend` (project code, episode, shot ×10,
beat, version). Renders mirror the name plus aspect: `..._16x9/..._16x9_0001.png`.
Never overwrite a version that has been shown to the client; bump `v###`.

## 2. Characters: library and rig conventions

- One `.blend` per character in `03_characters/`, appended (not linked) into shots
  only after the character is approved; linked once the series is in production.
- Object prefixes: `CHR_` meshes, `RIG_` armatures, `CTRL_` animator controls,
  `SET_` environment, `PROPS_`, `FX_`. Collections: CHR, SET, PROPS, FX.
- **Animators only key `CTRL_` objects and their custom properties.** Bones are driven.
  This keeps every episode consistent and lets Claude animate by setting a few numbers.
- Materials: flat toon (Diffuse → Shader to RGB → constant ColorRamp → Emission).
  Colors are authored in sRGB hex from the brief; color management is "Standard" so
  hexes render exactly.
- Every character gets a turnaround (front, 3/4, side, back) and an expression sheet
  (neutral, happy, surprised, worried, proud, sleepy) before animation starts.
- **Ownership:** final characters are human-made (modeled and refined in Blender by
  Two Horn). AI image generation is for mood boards only; purely AI-generated art
  can't be copyrighted, and the client must own their cast. Run a trademark search
  on character names before final art.

## 3. The mouth-cutaway rig (oral / anatomy explainers)

`th_cutaway_rig.py` builds a side-view cutaway: palate ("roof"), floor, upper
teeth, lips, a home-spot glow, and a 3-bone tongue on one control, `CTRL_mouth`:

| Property (0..1) | Meaning |
|---|---|
| `tongue_lift` | Tongue body rises to the palate (rest posture at 1.0) |
| `tip_up` | Tip rises to the spot behind the upper front teeth; spot glows |
| `lips_closed` | Lip seal (1.0 closed) |
| `jaw_open` | Jaw drops, tongue drops with it |

Drivers use simple expressions (no Python auto-run). The driver gains are starting
values for a blockout or animatic; at full lift the tongue body still stops short of the
palate. Tune them per character in the Drivers editor, and for final art replace the
bone bend with shape keys sculpted to the clinician's reference. **The clinician signs
off on the cutaway poses before any episode is animated**: a wrong tongue position
teaches a wrong habit.

## 4. Four-beat shot template

| Beat | Default | Purpose | Shot notes |
|---|---|---|---|
| hook | 10 s | A character has a problem | Wide, outside world, big expression |
| show | 15–20 s | Cutaway shows what the muscle does | Cutaway rig, slow, one idea |
| doalong | 30–45 s | Viewer copies the hero with on-screen counter | Locked camera, hero centered, counter safe area right/top; LOOP_IN/LOOP_OUT markers |
| celebrate | 5–10 s | Cheer, reward, sign-off line | Confetti FX, sticker reveal |

```
blender -b -P scripts/th_scene_setup.py -- --project MWQ --ep 9 --shot 30 \
  --beat doalong --seconds 40 --loop-seconds 10 --aspect 16x9 --bg "#EDE6FF" --out 04_shots
```

Ortho camera = flat 2D look; add `--persp` for the soft-3D look. For do-along beats
the script places LOOP_IN/LOOP_OUT markers on the last `--loop-seconds`. **Animate so
the pose at LOOP_OUT matches LOOP_IN** so the app can repeat it seamlessly.

Vertical (9x16) versions: re-frame, don't crop. Duplicate the camera as `CAM_9x16`,
keep the hero and counter inside the center 1080×1350 so 4x5 also works.

## 5. Rendering

```
# preview (half res, fast)
blender -b <shot>.blend -P scripts/th_render.py -- --aspect 16x9 --percent 50 --quality draft --out 05_renders
# final PNG sequence with alpha for AE
blender -b <shot>.blend -P scripts/th_render.py -- --aspect 16x9 --format png --out 05_renders
# app loop only
blender -b <shot>.blend -P scripts/th_render.py -- --loop --aspect 9x16 --out 05_renders
# style frame still
blender -b <shot>.blend -P scripts/th_render.py -- --still 120 --out 02_boards/stills
```

- Engine: Eevee (default). Draft = 16 samples, final = 64. Workbench for instant
  blocking checks. Cycles only for hero stills.
- Output: PNG 8-bit RGBA with transparent film, or EXR (16-bit half, ZIP) when heavy
  grading is planned. 24 fps throughout.
- Always look at a preview still before a full-sequence render.

## 6. Running Blender on PJ's Mac (MacBook Air M4, 24 GB)

- Install Blender 4.2 LTS or newer. Binary:
  `/Applications/Blender.app/Contents/MacOS/Blender`; alias it as `blender`.
- **Headless via the Mac shell** (preferred): Claude runs the commands above through
  the connected device shell inside the project folder, then reads PNG stills back to
  check them. Render one shot at a time; the Air throttles on long Eevee batches.
- **Blender MCP add-on** (optional): lets Claude inspect and edit a live open scene.
  Use it for layout and posing; still render through the headless commands.
- In the cloud workspace, `pip install bpy` gives the same API for testing scripts.
- Finals for 20+ episodes: estimate render time from the pilot. If over ~8 h, rent a
  cloud GPU for batches.

## 7. After Effects handoff

Per episode, one AE project in `06_ae/`:
1. Import each beat's PNG/EXR sequence at 24 fps (After Effects MCP bridge
   `import-footage`, interpret as 24 fps, alpha premultiplied).
2. Build the master comp from template comps: `TPL_counter` (rep counter and
   hold timer driven by one slider), `TPL_title`, `TPL_sticker`.
3. Counter values come from the script's reps and holds, flagged `[CONFIRM]` until the
   clinician signs off.
4. Render ProRes 422 HQ per aspect to `08_edit/`, plus the do-along loop as its own file.

## 8. Audio and finishing

- Scratch VO for animatics: ElevenLabs. Finals: human voice talent unless the client
  approves AI voice in writing. Kids' content: warm, slower pace, clear counting.
- Music: one licensed theme across the series plus short stingers per beat.
- Edit, mix, captions and export via the **th-video-editor** skill. Loudness −16 LUFS
  for web/social, −14 for app playback; burned-in captions on social cutdowns.
- App loops: H.264 MP4, no audio track or a separate count-along audio file, max 10 s,
  first and last frames identical.

## 9. Sign-off gates (never skip)

Three client gates, each a written OK:
1. **Script** (content and wording accurate, reps and holds confirmed).
2. **Animatic** (timing, cutaway poses, counter values).
3. **Final** (one review round included; extra rounds billed per the quote).
Nothing is animated before gate 2. Nothing is sent to a client without PJ's approval.

## 10. Working pattern for Claude

1. Read the brief and the shot list; confirm the gate status.
2. Build or open shots with the scripts; animate by keying `CTRL_` properties and
   object transforms in Python, saving a new version each pass.
3. Render a draft still per beat, look at it, fix, then render the sequence.
4. Hand off to AE through the MCP bridge, then to th-video-editor for finishing.
5. Log hours per episode in `skill_notes.md` (they feed the next quote).