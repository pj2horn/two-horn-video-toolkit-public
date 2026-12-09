---
name: "th-ae-motion-rules"
description: "Build rules for kinetic typography, brand motion packages, transitions and 3D depth in After Effects, distilled from Higgsfield's AE skills and a test reel build. Use with th-motion-graphics for any AE motion build through the MCP bridge."
---

# Two Horn AE motion rules

The working rules behind Higgsfield-quality motion, written for PJ's setup: AE 2026, the `ae-mcp-bridge` (`execute-script`), `comp.saveFrameToPng` for checking frames and `aerender` for finals. Use alongside **th-motion-graphics** (house look, naming, handoff). If Higgsfield's own skills are installed (`scripts/install-higgsfield-ae-skills.sh`), they're the deeper reference; these are the parts that matter most for our work.

## 1. Plan before building

1. **Look at the reference first.** Pull real frames with timestamps. Note what moves and what holds, the cuts, direction changes and key poses. Don't invent motion the reference doesn't have.
2. **Design the still.** Lay out one hero frame: grid, safe zones (9:16: keep type out of the top 250 px and bottom 400 px), type scale (3–4 sizes, no more), colour roles (background / ink / accent / alert). Get the still right before any keys.
3. **Write the motion spec.** For each element: in-frame, out-frame, easing, overshoot, what it hands off to. In frames, at the comp's frame rate.
4. **Build one component end to end** (one caption phrase, one counter, one transition), check it rendered, then repeat the pattern.

## 2. Construction

- **Everything native and editable:** live text, shape layers, native effects. No flattened PNG type, no traced fragments.
- **One precomp per reusable thing** (`MB_STAMP`, `MB_COUNTER_…`, `MB_END_LOCKUP`), named for what it is.
- **Controls on a null:** sliders/colours for brand colours, progress, intensity, parallax. A control's zero or default must return exactly to the baseline.
- **Counters:** a slider keyed 0→N, Source Text expression `Math.round(effect("Value")(1))`, plus a suffix. Edit the number by changing one key.
- **Per-word / per-character reveals:** Range Selector with sparse keys on Start (or Offset), never a Source Text expression that hard-codes the string.
- **Bars behind text** size themselves from `sourceRectAtTime()` plus padding.
- **Hidden state first:** set an explicit hidden value (opacity 0, scale 0, Start 100) at the frame before every reveal. AE extends the first key backwards, so a missing zero key shows the element early.
- **Hold colours:** colour flips (Fill effect) use HOLD keys, not linear.

## 3. Motion

- **Few keys, real curves.** 2–4 keys per move with eased influence (60–85%) beat ten linear keys. Snap-ins: 4–6 frames with a 1–2 frame overshoot and settle.
- **Kinetic type:** words land on their spoken frame (take times from the word-timing JSON, minus 1–2 frames so the type leads the voice slightly). Hold each phrase long enough to read: about 0.25 s per word, minimum 0.6 s.
- **Vary emphasis.** Hero words get scale/weight/colour; supporting words stay calm. Don't give every word the same bounce.
- **Continuous motion has a destination.** Slow drifts (camera push, 2–4% scale over a shot) keep the frame alive; every move should reveal or connect something.
- **Loops:** positive modulo (`((t % d) + d) % d`) and check the seam frame.

## 4. Depth and camera

- Fixed depth planes: background footage far, hero type mid (behind the subject), subject cutout, front captions near. Keep z values consistent per plane.
- **Behind-the-subject type:** footage → hero type → matted subject (`setTrackMatte(matte, TrackMatteType.LUMA)`) → front type.
- Camera on a null rig; DOF with focus distance driven by the target, e.g. `Math.abs(toWorld([0,0,0])[2]) + 60`. Use the Classic 3D renderer (`"ADBE Advanced 3d"`) when you need aperture/DOF keys through script.
- Text animator 3D properties need the layer set to 3D first.

## 5. Transitions

- Build each as an A/B rig with one 0–100 progress control; outgoing and incoming slots are independent.
- Check three frames: 0%, 50% and 100%. At 0% and 100% the frame must equal the plain shot exactly.
- Land the transition peak on the cut frame. Punch/rotate the footage rig at cuts, but scale enough that edges never show (check the first and last frame of every punch).
- Not full screen the whole time. Graphics should cover the subject only briefly.

## 6. Brand motion bundle checklist

Stat counter, label chip ("STAT 01 / 03"), stamp, wipe transition, frame UI, end lockup with tagline/disclaimer. Every one is a precomp with brand colours on controls, so a new episode is a text edit plus a colour pick.

## 7. Scripting realities

- After `addProperty`, re-get properties by name. Old references go invalid.
- Some properties are read-only (e.g. `allCaps`) or hidden under the current renderer. Read the error and change approach; don't loop.
- A bridge batch isn't a transaction. After an error, inspect what was created before retrying.
- `saveFrameToPng` is asynchronous: wait until the file exists before reading it.
- Save a backup `.aep` before structural changes; keep the previous version intact.

## 8. Verify before calling it done

- Render real frames: first frame, each reveal's start / peak / settle, a frame either side of every cut, transition midpoints, the end lockup hold. Make a contact sheet (`scripts/contact_sheet.sh`) and look at it.
- Check: type inside the safe zone and not over faces; no clipped stamps or captions (scale phrases to fit the width); no footage edges at punches; fonts resolved; no expression errors.
- Render the final with `aerender`, then run `scripts/verify.sh` (spec, loudness at -14 LUFS, black/frozen frames). A queued render or a script that returned OK isn't proof. Look at the file.
- Report what was verified and what's still different from the reference. Don't claim 1:1 without evidence.
