# Material Engineering

## Shading and controls

Verify node and engine support in the installed Blender version before choosing the implementation. Prefer a readable base color with controlled light and shadow regions. Expose shadow thresholds, softness, tint, and strength independently from surface detail. Keep lighting-driven shading distinct from an authored shadow mask; preserve an existing linked mask when changing presets.

Organize the Shader Editor into clearly labeled sections for color, shading, texture, and outline. A material should look intentional after assignment and a base-color change. Keep common controls immediately accessible and advanced parameters available without crowding the primary interface.

## Texture masks

Separate pencil marks restricted to shadow regions from a paint layer covering the surface. Expose texture size, rotation, pigment color, and opacity. Treat zero opacity as a complete bypass. Offer image luminance or alpha as a mask independently from an option to retain the image's original colors. Use non-color interpretation for scalar masks and appropriate color management for visible color textures.

Choose UV, object, or camera-relative mapping for the intended geometry and motion. Check scale behavior on a second object with different dimensions and transforms. For brush atlases, isolate individual cells before sampling; use stable variation in placement and rotation to prevent tiled stamp patterns and animation flicker. Judge brush size and contrast at the delivery resolution. Distinguish a surface texture from generated brush geometry; do not silently substitute one for the other.

Choose whether texture size and contour width follow object transforms or remain consistent in world space. Test the intended behavior on nonuniformly scaled geometry. Compensate when world-space consistency is required; otherwise disclose transform-dependent behavior. Do not apply transforms merely to hide a scaling defect when doing so would change authored geometry, animation, or rig behavior.

## External contours

Material assignment alone does not transfer object modifiers or helper geometry. When the requested effect includes an external outline, arrange for the application action to create or update the complete effect. Keep outline width and color available in a dedicated Shader Editor control section and synchronize them with its geometry or rendering implementation.

Default to silhouettes without mesh-edge or crease lines. Check normals, object scale, camera distance, and overlapping forms before tuning thickness. Separate objects can still produce lines inside a larger shape; handle these cases deliberately instead of claiming that disabling crease detection removes every internal line. Curves need a compatible contour implementation that follows the source transform and thickness. Preserve source geometry and remove only helpers owned by the workflow.

For inverted-hull contours, inspect the hull's shadow behavior while changing width. Use controls supported by the chosen engine to prevent unintended darkening of the source surface, then verify that the contour preserves the intended shading. Do not assume a backface setting for camera visibility also controls shadow visibility.

## Persistence and verification

Driver references must survive serialization. For controls owned by a material, target the owning Material ID instead of treating its embedded node tree as an independent ID. A socket's path_from_id can be relative to that node tree. Resolve the complete path through the Material's node_tree with path_resolve before assigning it to the driver; do not assume the socket-relative path is already relative to the Material.

Rebind driver ownership when making material copies. After saving and reopening, reacquire the material and driven object, resolve the saved target, change the control, update evaluation, and compare the evaluated modifier or shader value with the expected value. Check that the independent copy remains independent. An apparently valid driver or a successful save is insufficient.

Check the material on the cube and a different mesh, including copying, shared versus independent settings, visible texture-size changes, texture bypass, and outline-width changes. Use these checks to verify behavior, then stop repeating them unless an edit or failure creates a new concern.
