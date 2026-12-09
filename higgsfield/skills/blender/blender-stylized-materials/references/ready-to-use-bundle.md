# Ready-to-Use Bundle

## Locate and hand off

Locate assets within this skill directory and resolve each documentation link relative to the file containing it. The installable addon is [stylized-materials-addon.zip](../assets/stylized-materials-addon.zip). Its version, compatibility, contents, and licensing are described in [Bundle contents](../assets/BUNDLE.md). Check those files before promising a download or installation.

At the first implementation or onboarding handoff, expose the actual addon archive as a clickable file. If the delivery interface cannot attach files from the installed skill directory, copy the archive unchanged into the current task's permitted output directory and link that copy. Include the installation route and available sample file in the user's language. Do not provide a guessed web download or require the user to rebuild the addon.

The portable kit also includes an editable cube, base material library, and rendered style previews. Use the supplied material catalog to apply the completed styles. The base library contains shared templates; it is not a substitute for the addon's full preset application and outline setup.

## Install and reuse

Check the actual manifest and Blender version before installation. This bundle requires Blender 5.2 or later and its materials target EEVEE. Native behavior was previously checked in Blender 5.2; do not claim every later version is verified. In Blender, use Edit, Preferences, Add-ons, then Install from Disk to select the addon ZIP without unpacking it. Enable Anime Shader Studio and verify the installed version. This exact addon name identifies the bundled integration, not an external creative reference.

Save the current Blender file before updating an existing installation. Use a supported available installation interface when the user has authorized installation; otherwise hand off the ready archive. Do not overwrite a newer compatible release or duplicate an already enabled installation. Distinguish delivering the ZIP, installing it, enabling it, and verifying that it works.

Select a mesh in Object Mode, open the Anime Studio sidebar, and choose a rendered thumbnail. Apply the style to the active object or selected objects using the library's scope control, then adjust its compact panel. Preserve existing colors by default. Use the complete style action for material and outline assignment; copying only the material does not copy the object's outline setup.

## Missing or incompatible package

If an asset is missing, identify its exact package-relative path and seek the supplied kit or an already available matching installation. Do not silently replace a missing addon with a newly generated approximation. Complete independent research or preparation while the dependency is unavailable. If the user explicitly requests a replacement or an unsupported capability, retain the existing implementation and extend only the necessary part.

When sharing the skill, include its assets directory and references so the next installation can hand off the same addon. Preserve the license notices embedded in the archive. Keep optional examples separate from the installable addon ZIP, and do not suggest installing the outer kit archive as a Blender extension.
