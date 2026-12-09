# Assembly and Connections

## Independent bodies and preserved sources

Give every brick and glass shard claimed as independently simulated its own object and native rigid body. Shared mesh datablocks may reduce memory without coupling motion. Decorative subdivisions, parented children, and concealed animated carriers do not provide independent physics. Report physical counts separately from visible detail.

Retain original panels, glazing, and structural components in hidden, identifiable collections. Rebuild only affected geometry and identify manual adjustments that would be lost. Transform shared mesh geometry once per datablock, or make it unique before object-specific edits.

## Collision preparation

Use closed fragments with finite coordinates, positive volume, and physically meaningful thickness. Form glazing from irregular planar cells extruded into closed solids. Derive mass from density and actual volume. Model visible steel sections explicitly while recognizing that convex hull collision envelopes may fill their voids.

Check initial clearance around beams, masonry headers, glazing, and frame bars before increasing solver quality. Relate margins and gaps to the smallest physical thickness. Overlapping bounding boxes are broad-phase candidates, not proof of collision interference; refine them against the actual collision shapes. Batched environment meshes and irregular glass can have misleading bounds.

Batch rigid-body registration when supported and confirm that every body and constraint belongs to the intended world. Copied constraints need independent settings and correct endpoints without duplicate registration. Cache topology checks per unique mesh and restrict contact searches spatially.

## Load paths and connection roles

Construct explicit load paths through foundations, columns, girders, slabs, masonry anchors, and glazing mounts. Treat mortar, facade ties, frame brackets, frame corners, glass seams, and structural steel as distinct connection groups. A stable core does not establish stable windows. Connect neighboring shards and frame corners where needed to retain intact glazing until failure.

For unstable masonry with verified clearance, inspect missing support and local solver convergence. Additional breakable ties may connect masonry to actual same-level steel or slab surfaces. Their placement and strength must follow the current assembly; added stability can also create unintended support across a planned demolition cut.

Blender breaking thresholds are constraint impulse limits, not calibrated material strengths in pressure units. Segmented steel with angular springs approximates flexing and separation, not continuum plastic deformation. Keep collision exclusions deliberate and local; broad suppression can conceal assembly defects.
