# Higgsfield skills catalog

Everything Higgsfield publishes that Claude can use for Two Horn work, in one list. Descriptions are ours. Checked 2026-12-03 against `fnf-after-effects-mcp` 0.1.8, `fnf-blender-mcp` 0.2.2, the `@higgsfield_org` Premiere, Photoshop, Illustrator and DaVinci packages, and the Higgsfield MCP preset catalog.

**What's stored and what's fetched:** the Blender and DaVinci skills are MIT-licensed, so they're copied in full under `higgsfield/skills/` (provenance in `higgsfield/README.md`). The After Effects package's `UPSTREAM.md` says its skills are not covered by its MIT license, and the Premiere, Photoshop and Illustrator packages carry no license, so for those this repo holds the list, an installer that pulls the real files from npm (`scripts/install-higgsfield-ae-skills.sh`), and our own distilled rules (`skills/th-ae-motion-rules`).

## 1. After Effects skills (local, `fnf-after-effects-mcp`)

They run on the Mac against AE through Higgsfield's local MCP server. Install with `scripts/install-higgsfield-ae-skills.sh`; they land in `~/.claude/skills/higgsfield-*`.

| Skill | Rating | What it does |
|---|---|---|
| `ae-clean-rig` | ★★★ entry point | The router for every AE job: inspect, back up, map the reference, build native and editable, verify the rendered frames. 18 reference modules (construction, reference motion, typography, gradients/effects, media, editable rigs, sliders, characters, validation, scripting, localization, visual foundation, handoff) plus groups for boards, collage, rigging and illustrated characters. Load this first. |
| `ae-animation-principles` | ★★★ | Timing, easing, staging, anticipation, follow-through, loops. Write the motion spec before keying; verify start, peak, settle and loop seam. |
| `ae-transition-kit` | ★★★ | Reusable A/B transitions with independent placeholders and one progress control; tested at 0%, midpoint and 100%. |
| `ae-depth-space` | ★★★ | Real 3D or layered 2D depth, consistent depth planes, parallax with a control whose zero is the exact baseline, camera and DOF. |
| `ae-design-first` | ★★★ | Design the still before animating: grid, spacing and type scales, hierarchy, then motion. |
| `ae-build-orchestration` | ★★ | Big builds in small verified batches, stable layer references, checkpoints, one representative component first. |
| `ae-mcp-realities` | ★★ | What the bridge can and can't do, batches aren't transactions, timeouts, inspecting before retrying. |
| `ae-ui-mastery` | ★★ | Editable UI/screen layouts: type, spacing, states, token-like controls. |
| `ae-liquid-glass` | ★ | Editable glass surfaces: refraction, edge light, restrained highlights. |
| `ae-cleanup` | ★★ | Localized VFX paint-out on supplied footage (objects, wires, blemishes, signage), tracked sign-text replacement, before/after review. |
| `ae-matte-painting` | ★★ | Chroma/pre-keyed footage into an editable composite: environment layers, wire/rig removal, depth, light and optics matching, temporal QA. |
| `ae-figma-transfer` | ★ | Figma frames into native, editable AE layers (needs real Figma node data, not screenshots). |
| `use-after-effects` | setup | Installs and registers the local `higgsfield-use-after-effects` MCP server. |

The companion modules say they're loaded by `ae-clean-rig`, not picked directly. Two Horn uses its own AE bridge (`ae-mcp-bridge`, `execute-script`), so the rules carry over but the tool names (`ae_do`, `ae_catalog`, `ae_render_frame`) don't.

## 1b. Other local-app skills (Blender, DaVinci, Premiere, Photoshop, Illustrator)

Same idea as the AE set: each drives a desktop app on the Mac through a local Higgsfield MCP. Link them all with `scripts/install-higgsfield-app-skills.sh` (they land as `higgsfield-*`).

| Skill | App | Stored | Rating | What it does |
|---|---|---|---|---|
| `davinci-film-colorist` | Resolve Studio | in repo | ★★★ | Full Color-page grading: pipelines, shot matching, frame analysis, verification. Ships film-emulation LUTs (FilmInspired, GreenShape 250D/500T) and the HF Astra look-mixer DCTL with Portra, Ektachrome and Vision3 data. Directly useful for TH_ grades and DCTL products. |
| `premiere-editing-director` | Premiere | fetched | ★★★ | Raw material to finishing handoff: bins by shoot day, dual-system sync, selects, assembly, turnover files. |
| `premiere-radio-edit` | Premiere | fetched | ★★★ | Picks complete spoken thoughts and plans natural cuts for talking heads, interviews and podcasts. |
| `premiere-vertical-content` | Premiere | fetched | ★★★ | Reels/Shorts/TikTok edits: hook, intact speech, readable text, framing checks. |
| `premiere-assembly` | Premiere | fetched | ★★ | Native operations: import, bins, sequences, clip placement and source ranges. |
| `premiere-editing-reference` | Premiere | fetched | ★ | Maps editing requests to what the Premiere MCP can actually do. |
| `ps-retouch` | Photoshop | fetched | ★★ | Six retouching profiles (people, clothing, events, products) and their prompts. |
| `ps-deslop` | Photoshop | fetched | ★★ | Repairs AI-generated locations into coherent photographic scenes with editable layers and masks. |
| `illustrator-vector-art` | Illustrator | fetched | ★ | Plans or builds an editable illustration from a raster. |
| `blender-camera-led-assembly` | Blender | in repo | ★★★ | Product breakdown, build-up and assembly animations with staged, overlapping motion. |
| `blender-lighting-camera` | Blender | in repo | ★★★ | Camera first, then motivated lighting one role at a time; product and night setups. |
| `blender-animation` | Blender | in repo | ★★★ | Motion plans, rigs, interpolation, contact and visibility keying. |
| `blender-camera-blocking` | Blender | in repo | ★★ | Actor and camera blocking with the bundled Blockstage add-on. |
| `blender-lookdev`, `blender-pbr`, `blender-stylized-materials`, `blender-hdri` | Blender | in repo | ★★ | Materials, UVs, generated PBR maps, toon/stylized shaders (add-on included), HDRI environments. |
| `blender-scene-spec`, `blender-scene`, `blender-greybox`, `blender-modeling`, `blender-audit-finalize` | Blender | in repo | ★★ | Scene contract, native build, greybox, camera-aware modeling, audit and repair before delivery. |
| `blender-destruction` | Blender | in repo | ★ | Building collapse with simulated bricks, steel and glass. |
| `blender-generation`, `blender-volatile`, `use-blender` | Blender | in repo | setup | Generated-asset credit workflow, live API traps, MCP setup. |

## 2. Higgsfield cloud workflows and commands (Higgsfield MCP)

These run on Higgsfield's servers through the Higgsfield connector and spend credits. Load one with `get_preset_instructions { preset: "/<name>" }`.

| Command | Use it for |
|---|---|
| `/kinetic-typography` | Word-synced kinetic type over footage (used for a test reel) |
| `/motion-bundle` | Brand motion package: counters, chips, stamps, wipes, end lockup (used for a test reel) |
| `/video-editing` | Native Higgsedit projects and motion-graphics authoring |
| `/video-montage` | Cuts, clip assembly, soundtrack swaps, burned speech captions |
| `/katana` | Edit or remix source footage to a brief or a reference edit |
| `/ad-multiplier` | Many versions of one 4–30 s ad (cast, product, language, market) |
| `/ads-studio` | Meta/Instagram ad creatives from a brand site, product or prompt |
| `/ugc-video` | Creator-style product videos: review, unboxing, try-on, tutorial |
| `/faceless-video` | AI-narrated explainers and story videos |
| `/thumbnail-generation` | YouTube/Instagram thumbnails and covers |
| `/product-photoshoot` | Packshots, lifestyle, hero banners, carousels, try-on |
| `/brand-asset-creation` | Logo recolor/export, brand kits, branded decks, social graphics |
| `/character-sheet` | Consistent character turnarounds and expression sheets |
| `/photo-to-3d-model` | Textured GLB from a product/prop photo |
| `/3d-jutsu` | 3D scenes and new camera angles of a location |
| `/genjutsu` | Motion transfer and object replacement on video |
| `/creator-dub` | Lip-synced dubs into other languages with captions |
| `/video-redub` | New voices in the same language over the same picture |
| `/video-sound-design` | SFX, foley, whooshes and impacts placed on frames, mastered to platform loudness |
| `/higgsfield-enhance-video` | 1:1 upscale/enhance to 1080p keeping every cut and line |
| `/website-builder-flow` | Sites, landing pages, browser games |
| `/use-after-effects`, `/use-blender` | Local setup for AE / Blender |

Galleries (browse with `get_presets`): `/effects` (Viral), `/product` and `/motion` (Marketing Studio), `/genjutsu` styles, Soul image styles, Katana community presets.

## 3. Higgsfield one-shot recipes (cloud)

Each takes a product or a portrait and makes one image or short video.

**Product video moves (most useful for Two Horn):** `push-in`, `pull-back`, `crane-reveal`, `whip-pan`, `topdown-dive`, `half-turn`, `product-spin`, `floating-roll`, `macro-glide`, `texture-track`, `label-trace`, `detail-scan`, `light-sweep`, `sunrise-pass`, `shadow-motion`, `impact`, `liquid-wrap`, `paint-wave`.

**Product stills:** `hero-shot`, `pedestal-shot`, `power-angle`, `luxury`, `minimalist-white`, `symmetry`, `product-angles`, `in-hand`, `on-desk`, `kitchen-scene`, `flatlay`, `shelf-ready`, `retail-stack`, `bundle`, `unboxing`, `inside-pack`, `whats-inside`, `color-pop`, `fabric-wave`, `ice-capsule`, `powder-cloud`, `water-splash`, `moodboard`, `signature-frame`, `gym-bag`, `travel-pack`, `weekend-carry`.

**Social/info cards:** `vertical-hook`, `reel-cover`, `swipe-opener`, `share-card`, `saveable-tip`, `quick-steps`, `three-reasons`, `myth-fact`, `before-after`, `benefits`, `main-benefit`, `feature-zoom`, `how-it-works`, `specs`, `usage-guide`, `care-guide`, `product-match`, `new-drop`.

**Seasonal portrait effects (Halloween):** `abandoned-carnival`, `alien-reveal`, `blue-flame-skeleton`, `living-skeleton`, `demon-awakening`, `full-moon-werewolf`, `haunted-house-awakens`, `haunted-mansion-ghost`, `midnight-spell`, `witch-familiar`, `pumpkin-monarch`, `rise-from-the-grave`, `zombie-awakening`, `spider-throne`, `the-wrong-reflection`, `vampire-castle`, `vampire-bat-swarm`.

## What actually makes them better

Not secret effects. The AE skills are a discipline: design the still first, write the motion spec before keying, keep everything native and editable with controls on nulls, few keys with real curves, depth planes that stay consistent, transitions built as A/B rigs with one progress control, and checking rendered frames (start, peak, settle, seams) instead of trusting a script's return. `skills/th-ae-motion-rules` is that discipline in our words, tuned to Two Horn.
