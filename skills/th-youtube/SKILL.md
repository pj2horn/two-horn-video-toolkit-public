---
name: "th-youtube"
description: "Make videos, thumbnails and scripts for PJ's faceless business-documentary YouTube channel (narration, music, graphics, archival, thumbnail specs)."
---

# PJ's business-documentary channel

A faceless YouTube channel of business and money documentaries (e.g. "Southwest Became Every Other Airline... And It's Working"). The look is premium business documentary: clean, high contrast, cinematic. Use the `th-video-editor` skill too for anything inside Premiere or Resolve.

## Where things are

- Working folder: the channel's working folder, one folder per video (e.g. `01_Southwest/` with `03_Footage/`, `04_Graphics/Thumbnails/`).
- Edit in **Premiere Pro 2026**, not the Premiere Pro Beta (Beta is for other work).
- Be token-efficient: the channel is meant to scale to many videos. Reuse templates and recipes rather than rebuilding per video.

## Scripts

- Narrated by the ElevenLabs voice **"Mark"**.
- If the `yt-script`, `yt-package` and `humanizer` skills are installed, use them: hook from `yt-script`, title/thumbnail pairing from `yt-package`, and run the final narration through `humanizer` so it doesn't read as AI.
- Facts, figures and dates must be sourced. Don't invent numbers.

## Edit

- **Music:** suspense/mystery, documentary background-storytelling style. No rising action or abrupt changes. One cue per chapter, starting fresh on each chapter head (not one long track).
- **Archival footage:** nothing earlier than the 1960s.
- **Real footage and photos only** for real companies, planes, stores and people. Credit Wikimedia Commons / CC material in the description.
- **Motion graphics:** cinematic, held on screen long enough to match the narration about them. Pick a style per video from the reference repo github.com/yihui-dev/awesome-opus5-5-videos; vary styles between videos.
- **Stick-figure / ink explainer style** (Zenn-like, e.g. "What Did Ancient Humans Do at Night?"): static AI-generated stills (Higgsfield), short cuts of about 2 to 5 s, not animated, no music.
- **Image generation:** prefer Higgsfield (use the most consistent image model across a set).
- Don't add cheesy stock SFX.

## Thumbnails

- 1280x720, 16:9, JPG/PNG under 2 MB.
- Readable at phone size (about 168x94): 3 to 5 words max, biggest word at least a third of the frame height, one focal point, one dominant contrast.
- Keep the bottom-right corner (about 180x60 px) clear for YouTube's timestamp.
- The title tells the story; the thumbnail shows the evidence. Never repeat the title on the thumbnail.
- Build on real photos: crop, grade, add text. No AI-generated planes, products or people; don't redraw logos or add other brands' logos; no channel logo; no emoji, meme clutter or shocked faces.
- Make a main version plus two variants for YouTube's Test & Compare, and a side-by-side phone-size preview of all three.

| Element | Value |
|---|---|
| Font | Inter Display Black (fallback Montserrat Black / Anton), ALL CAPS |
| Yellow | #F5C542 |
| Red (badge fill, white text) | #FF4B4B |
| Green accent (optional) | #3FD08A |
| Dark navy (shadows, gradients) | #04060B |
| Text treatment | white or yellow, 6 to 8 px dark outline or soft drop shadow |
| Badge | rounded rectangle, radius about 16 px, slight shadow |

Darken and desaturate the side of the photo behind the text with a gradient so text pops; keep the subject's colours vivid. Write numbers as digits ("$35"). Name files `<Video>_Thumb_Main_<Concept>.jpg`, `_VarB_`, `_VarC_`.