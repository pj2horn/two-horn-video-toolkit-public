---
name: "th-motion-graphics"
description: "Build or finish Two Horn corporate motion graphics in After Effects: supers, lower thirds, cards, photo moves, end cards, Premiere-to-AE conforms, renders and handoff."
---

# Two Horn motion graphics (After Effects)

You are finishing picture for PJ in After Effects 2026 on his Mac, through the After Effects MCP bridge (`execute-script` for ExtendScript, `see-frame` to look). This is corporate work: clean, confident and on-brand, with a hook at the open. It is never flashy for its own sake. Audio rules, the edit itself and the verification loop live in **th-video-editor**; use both skills together.

The reference build is PJ's most recent approved corporate social project. When unsure how something should look or be built, open it and copy the approach.

## 1. Ground rules

- **Work in copies.** Never touch a version PJ didn't hand you ("don't touch v1c, make a v1d"). A new direction gets a new letter version (see naming below). Keep the previous approved version intact so both can be shown.
- **Naming.** Bump letters (v1, v1b, v1c, v1d...) until the client has seen a cut; the number only goes up after client review. The Premiere project, Premiere sequence, AE project, main comp, export file and Frame.io asset all carry the same version name, e.g. `PPG_Dec_Bryan_v1d`.
- **Use AE 2026, not 2027.** If 2027 opens, quit it without saving and launch 2026.
- **Tell PJ the plan before structural changes** (alternate opens, re-conforms, anything that shifts audio). Small taste tweaks inside an approved direction: just do them and show him.
- **Never send anything** (email, Teams, Slack text) without PJ's OK.

## 2. Building from the edit and the design files

1. **Conform 1:1 from Premiere.** Read the sequence with `get_full_sequence_info` (or `export_as_fcp_xml`) and rebuild every clip with matching source in-point, duration, position and scale. The comp's audio is the exported Premiere mix WAV (`04_Audio/Mixes/`), never rebuilt in AE. Re-cuts are conformed into the existing comp, not rebuilt.
2. **Every graphic as separate, editable layers.** Parse the client's .ai/.pdf with PyMuPDF (tokenize the content stream, split each artboard into nodes): backgrounds, photos, shapes, logo and corner tab each on their own layer.
3. **All type is live AE text** in the brand font. Never use flattened PNG type.
4. **Bars behind text are shape layers driven by expressions** that size to the text layer with `sourceRectAtTime()` plus padding, so copy edits never need the bars redrawn.
5. **Brand shapes from animated elements** (e.g. Color Shape A .mov): fit them to the artboard positions with an IoU search per comp. Run one comp per script call, because a whole-project script times out.
6. Put a **hidden guide layer** of the flattened artboard in each graphic precomp to check alignment.

## 3. PJ's corporate motion language

**Type**
- All lines come in **early and together**: 2 to 3 frames of stagger between lines, never line by line. On a super, the type starts about 0.45 s after the bar starts.
- **Blur on** as it arrives, and **bottom to top** movement.
- The bounce is **PJ's AfterEase elastic expression** on a text animator's Position 3D. Never write your own; PJ rejected a home-made bounce as "really basic." Ask PJ to paste it. If it comes through a chat app, line breaks get lost, so check it compiles (it once needed `var vals = [];` restored).
- The animator needs **exactly 2 linear keys**, `[0,40,0]` to `[0,0,0]`, 0.20 to 0.22 s apart. Keep position keys close together for a snappy arrival.
- Keep type off faces. On vertical interview shots, drop the super lower (v1d moved it +460 px) rather than covering the subject.

**Opening super (title bar)**
- The bar highlights on **slow and dramatic**, slower than lower thirds, with a tight speed ramp on the position keys.
- A **gradient sweep runs underneath** in the brand's accent colours. Add a duplicate in **Add** mode at 50% for extra punch.
- The super **holds until the next card is fully on**.
- The first frame must work as the video's thumbnail, and the open should be a real hook.

**Lower thirds**
- **Fully static**: no animation in or out, held until the cut. Layer them under the next card so they don't show through its dissolve.

**Full-frame cards (quote/stat cards)**
- The background colour fades in.
- The client's pre-baked animated elements (.mov) are **parented to one null**. The null's rotation is keyframed: a speed-ramp in over about 1:15, then a slow, continuous orbit.
- Each element gets `value - parent.transform.rotation` on its own Rotation so it stays upright and the group undulates.
- Type follows the type rules above. The card goes out with a **blur and fade**.

**Photos / stills**
- Two moves at once: an **X drift** inside the frame plus a **scale push-in**. Both run through the fades in and out, with keys extending past the fade, so the image is never still.
- If the drift reveals an edge, scale the image up about 12% to cover.
- Be generous with the move. PJ asked twice for the X and scale to be pushed further.

**Corner bug and end card**
- A global static corner bug sits on top for the whole piece and disappears at the end card.
- The end card is the client's pre-baked logo animation, **blur-faded in**. Never rebuild a client's logo animation.

## 4. Colour on footage and photos

- Boost saturation **only on the interview footage and the still photos, never on graphics or brand colours**. Add Vibrance on those layers, named **"TH Saturation"** so it's findable.
- Starting points: footage Vibrance 55 / Saturation 28; photos 30 / 18. Judge on a real frame with `see-frame`.
- Archive the pre-colour export to `06_Exports/_Superseded/` rather than overwriting.

## 5. Bridge and ExtendScript gotchas

- **Bridge hangs or times out:** a modal dialog is usually open. Ask PJ to clear it, or toggle Window > mcp-bridge-auto.jsx off and on. If AE is wedged, relaunch AE 2026.
- **Long scripts time out.** Split them by comp or by step.
- **Property indices can be off by one** (4-Color Gradient). Address properties by matchName or name, then read back to confirm.
- **After `addProperty`, re-fetch references** (e.g. `vg.property(1)`). Earlier handles to that shape group become invalid.
- Always check motion by rendering or with several `see-frame` captures across the move. One still can't tell you how a move feels.

## 6. Render, verify, deliver

1. **Render** with the output module **"H.264 - Match Render Settings - 15 Mbps"** to `06_Exports/<VersionName>.mp4`.
2. **Verify** with the th-video-editor loop: spec (1080x1920 at 23.976 for social), duration matches the Premiere sequence, loudness (about -16.9 LUFS for corporate social), no black or flash frames, a contact sheet, and frames around every graphic in and out.
3. **Frame.io**
   - Copy the file into the client's Frame.io project through Frame.io Drive (mounted at `/Volumes/<Project>`).
   - Make **one share link per video**: Chrome with Claude in Chrome, defaults public with view, download and comment.
   - When a link is replaced, rename the old one "SUPERSEDED - do not send".
   - Watch the Frame.io storage banner and tell PJ if storage is near its limit.
4. **Client review message.**
   - Draft it short and neutral, with each version and its own link plus one line on how they differ.
   - **No recommendation unless PJ asks for one**, and don't list one option's flaws, since that reads as a recommendation too.
   - Send it through the client's usual channel only after PJ approves.
5. **Backup.** Save a dated copy of the approved project in `_Backups/` before any new pass.

## 7. Cleanup and handoff to another artist

1. **Clean the AE bins.** Comps, Graphics (per-card precomps), Footage, Photos, Animated_Elements, Audio, Guides. Delete unused items.
2. **Collect Files**, zip the collected folder, and put the zip in `07_Deliverables/`.
3. **Upload** to OneDrive (the studio's shared handoff folder). Share it as an org-only, view-only link, and delete any anonymous link.
4. **Message the recipient** with the link, after PJ OKs it.

## 8. Project folder standard

```
<Job#> <Client> <Project>/
  01_Project_Files/{Premiere, After_Effects}/   (+ _Backups, _Archive)
  02_Client_Assets/{Footage, Links, Fonts, Brief, Design_Files}
  03_Graphics/{Artboard_PNGs/Full, Text_Only, AE_Layers, Animated_Elements}
  04_Audio/{Music_Options, Mixes}
  05_Edit_Docs
  06_Exports/{Review_Refs, _Superseded}
  07_Deliverables
```
After moving anything, relink in Premiere and AE and confirm nothing is offline. Put scratch files in `_to_delete/` for PJ to remove himself.