---
name: blender-stylized-materials
description: Set up, reuse, research, create, or repair original stylized materials in Blender, including controllable textures, outlines, material libraries, and showcase scenes. Use for a material workflow, scene edit, or installation and extension of the bundled material addon. For photoreal materials serving a scene specification use blender-lookdev, and for generated PBR texture maps use blender-pbr. Do not activate for a dedicated verification-only audit, general modeling, character rigging, or standalone image generation.
---

# Blender Stylized Materials

## Scope and inputs

Turn visual requirements into reusable materials with clear controls and verified Blender output. Determine the requested stage first. Research-only work needs the intended Blender version and engine when they affect the recommendation; it does not require an installed application, open scene, or target objects.

Before native implementation, establish the available Blender version, render engine, current file, target objects, and viewing conditions from context. Inspect the live scene before changing it. Ask only for missing information that affects the result; treat names, paths, references, and requested preset counts as runtime inputs. If Blender or a working execution interface is unavailable, complete useful research or static inspection within the requested scope, identify the missing dependency, and mark native results unverified.

## Ready-to-use addon

For onboarding, installation handoff, or material implementation, load [Ready-to-use bundle](references/ready-to-use-bundle.md) first. Provide the bundled Blender addon as an accessible file with concise installation instructions before starting custom development. Installing this skill does not install a Blender addon or automatically send a message; perform the handoff when the skill is first invoked for actionable work or its installation is being completed.

Reuse the supplied addon, material assets, and previews by default. Do not recreate an equivalent addon, shader library, or skill from scratch. Check the installed version before offering an update, preserve newer compatible user versions, and implement only a requested capability missing from the existing package. Keep research-only requests in their existing branch.

## Originality

Describe styles through visible properties and rendering techniques. When extending the bundled implementation, develop original shader graphs, controls, previews, and naming. Do not copy proprietary addon implementations, extract restricted assets, or treat renaming as removal of ownership. Keep personal names, unrelated addon identities, fictional properties, and named creative references out of reusable content. Retain exact technical names needed to install and operate the bundled addon. When external assets are permitted, verify their license for the intended use and preserve required attribution separately; otherwise create original assets. A supplied file does not establish redistribution rights.

## Workflow and routing

For requested research, compare current approaches using primary documentation and creator disclosures. Separate verified features, inferred behavior, compatibility, source availability, and asset licensing. Present the requested number of alternatives with evidence and a practical recommendation. Respect a research-only boundary or a requested approval checkpoint; an already chosen direction can proceed directly to implementation.

When creating or repairing materials, load [Material engineering](references/material-engineering.md). Default to validating the chosen style on a cube before expanding it, unless the user has already approved it or requests a change to an existing scene.

When building or updating a reusable addon, load [Visual library](references/visual-library.md). When applying materials to a scene, building a showcase, or controlling a live Blender session, load [Scene delivery](references/scene-delivery.md). Load only the references needed for the active branch.

## Completion

Preserve the user's selected style and authored colors when adding secondary effects. Confirm that actual assigned materials and geometry produce the claimed result. Deliver the requested editable files, a visible result, and concise controls in the user's language. Distinguish work completed in Blender from concept imagery, static validation from native testing, and supported behavior from unresolved limitations.
