# Visual Library

Use the bundled library as the baseline. Modify or extend it only when the requested behavior is absent; existing thumbnails, controls, material ownership, and compatibility are part of the reusable implementation.

## Applying a style

Build the library around rendered thumbnails of the actual materials under consistent viewing conditions. Selecting a thumbnail applies the complete effect to the active object or selected objects according to an explicit scope control. Open a compact adjustment panel afterward by default. Keep the full controls available in both the viewport sidebar and Shader Editor.

Preserve existing base colors by default when switching styles. Provide an explicit way to retain shared materials or make settings independent. The selected preset identity, assigned shader behavior, displayed name, and preview must agree. A label change alone is not a style change.

## Ownership and upgrades

Track the materials, modifiers, node groups, and helpers created by the addon. Reapplying a style must update its owned components without multiplying outlines or overwriting unrelated user content. Keep object-specific geometry settings independent where needed and make shared shader settings understandable.

Separate display labels from persistent identifiers so that renaming a style does not break existing files. Retire a visible preset without deleting data needed to open older scenes. Register and unregister handlers cleanly, and bound automatic updates and generated geometry so that a large selection remains usable. Verify behavior in the required object mode and report incompatible targets accurately.

## Gallery and delivery

When a comparison file is requested, provide an overview scene and an individually inspectable cube for each included style. Use consistent geometry, camera, and lighting, with readable neutral labels. Keep preview artwork distinct from an interactive material picker.

Package only assets with established redistribution permission. Include necessary notices without importing creative identities into preset names. Validate the archive, then check installation or update in the available Blender environment. Report packaging, installation, and native behavior as separate results; a built archive does not prove that the installed addon has been updated.
