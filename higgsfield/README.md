# Higgsfield skills stored in this repo

Copied verbatim from Higgsfield's npm packages on 2026-12-03. Each folder keeps its upstream `LICENSE`.

| Folder | Source | License | Skills |
|---|---|---|---|
| `skills/blender/` | npm `fnf-blender-mcp@0.2.2` (`package/skills/`), see its `UPSTREAM.md` | MIT, © 2026 Higgsfield | 17 |
| `skills/davinci/` | npm `@higgsfield_org/davinci-resolve-mcp@0.1.1` (`package/skills/`) | MIT, © 2026 kumo.productions | 1 (`davinci-film-colorist`, with its LUTs, DCTLs and looks) |

Not stored here, fetched by script instead, because their packages grant no redistribution rights:

- After Effects (13 skills, `fnf-after-effects-mcp`): `UPSTREAM.md` says the skills aren't covered by the MIT runtime license. Use `scripts/install-higgsfield-ae-skills.sh`.
- Premiere (5), Photoshop (2), Illustrator (1) (`@higgsfield_org/*-mcp`): no license in the package. Use `scripts/install-higgsfield-app-skills.sh`, which also links the two folders above.
- Higgsedit video editor (`@higgsfield/video-editor-mcp`): proprietary, all rights reserved. It's served live through the Higgsfield connector as `/video-editing`.

To update: download the newer tarball, replace the folder, keep the `LICENSE`, update the version in this table and in the installer.
