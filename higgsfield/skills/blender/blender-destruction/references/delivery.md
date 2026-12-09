# Presentation and Delivery

## Native calculation and evidence

Keep prepared geometry and calculated presentation as separate versions. Blender has one active rigid-body world cache per scene. Use a distinct run destination and record the actual version and build, frame range and rate, solver settings, trigger schedule, body inventory, and cache representation.

If an optional fracture runtime is driving the simulation, confirm that its world ownership and fragment inventory cover the entire intended assembly before choosing its bake operation. Do not fabricate ownership tags or discard a foreign world to bypass compatibility checks. For other native assemblies, preserve their world and use verified Blender controls to save its cache and record evaluated transforms for every relevant body.

In the tested Blender 5.2 workflow, a complete sequential native calculation was frozen through bpy.ops.ptcache.bake_from_cache without a second simulation. Verify operator availability, supply the intended scene and point-cache context, and confirm complete cache coverage and baked state before adopting this path elsewhere. Avoid redundant writes to PointCache.use_disk_cache after saving: the inspected runtime records a crash from assigning an already-false value in its tested 5.2 build. Change cache mode only when needed, before calculation, and verify the running version's behavior.

Stream evaluated transforms during large calculations, identify incomplete archives distinctly, and mark them complete only after the entire range succeeds. Keep only needed samples in memory for diagnosis. A transforms archive supports evidence and effects; it is not the solver cache. Do not claim external rigid-body cache files merely because a cache path was assigned.

For an already baked scene without an archive, recover baseline poses from its existing native cache before editing and label the record as recovered evidence. Do not recalculate solely to fit a helper. Record enough file identity and settings to associate later checks with the actual accepted calculation.

## Presentation without physical changes

Add dust after accepting the motion. Derive its timing and location from measured masonry or concrete movement and deceleration, excluding glass and steel as dust emitters. These estimates are not native contact events. Distinguish authored cloud growth and drift from gas simulation, and replace owned effects without duplication.

Frame the actual breakup, exposed steel, flying shards, and landing area. Inspect intact, onset, collapse, and aftermath renders before committing to the full sequence. Keep dust from masking unresolved support or failed collapse. Compare physical settings, geometry identities, evaluated poses, and baked state before and after presentation edits.

Inspect glass in the selected renderer. Check material-level refraction and scene tracing capabilities instead of assuming a transmission value is sufficient. The tested Eevee configuration retained speckling even with more samples. A denoised Cycles render resolved it; disclosed alpha-blended glass without physical refraction was also usable for a fast preview. Treat that as a conditional rendering fallback, preserve the saved transmission material, and leave physics unchanged. Measure representative render times before committing to a renderer or parallel jobs.

## Saved and encoded verification

Reopen the exact final project in a separate Blender process with automatic script execution disabled. Compare evaluated poses for all physical bodies against the matching archive after nonsequential frame visits. Confirm baked state, source preservation, body inventory, and absence of unintended transform animation or parenting. Associate reports with file hashes; historical checks from another revision do not validate the delivered file. Repeat affected verification after later changes.

When an animated preview is requested, render the complete range, encode it, and decode the finished movie fully. Check frame count, rate, dimensions, and duration, then inspect decoded images around onset, impact, and the ending. Encoding success alone is insufficient. Parallel jobs require disjoint frame ranges and separate progress records. Resume only frames known to belong to the same accepted project and render settings.

Deliver usable links to the editable project, requested preview, and actual cache or an embedded-cache explanation. State what was simulated, prescribed, or approximated, which checks passed, and material limitations such as continuing settling or simplified preview glass. Preserve provenance and license notices when distributing reused runtime source. Open the project without discarding another unsaved scene.
