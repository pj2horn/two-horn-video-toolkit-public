---
name: blender-destruction
description: Create or revise editable building collapse in Blender when masonry must separate into independently simulated bricks, with segmented steel framing and physical glass shards. Use for assembly, failure tuning, native simulation, or delivery of that workflow. For geometry modelled without a collapse use blender-modeling, and for keyframed rather than simulated motion use blender-animation. Exclude isolated mesh fracture, vehicle crashes, bridge failure, and video editing alone.
---

# Blender destruction

Produce an editable collapse whose claimed bricks, steel segments, and glass shards remain independent native rigid bodies. Preserve the requested building, failure mechanism, damage scope, and output format. This package supplies workflow guidance, not a generator, asset library, or physics engine.

## Establish scope and capability

Recover scale, protected regions, trigger, fragment budget, material assumptions, seed, timing, and output location from the scene and conversation. Choose ordinary presentation defaults autonomously. Clarify missing information only when it materially changes the subject, failure mechanism, or deliverable. Previous project dimensions, fragment counts, release frames, acceptance tolerances, and solver values are case evidence, not defaults.

Read [blender-scene](../blender-scene/SKILL.md) for the local session contract, or load it with `bl_get_skill(name: "blender-scene")`. Check `bl_health` and `bl_get_scene_summary` before edits. Verify the actual Blender executable and version rather than relying on an application name; this workflow was exercised in Blender 5.2.0 with native Bullet. No typed tool covers rigid-body setup, baking or constraints, so the simulation runs through Blender Python; use the typed tools for everything they do reach. Native Blender is sufficient. When an optional fracture runtime is installed, locate its package and read the relevant operation contracts first — its generic fracture operations do not assemble a complete building. Report unavailable capabilities and proceed only through verified alternatives.

This server drives a dedicated background Blender process and cannot see an open desktop window. When the user refers to a building they just opened on screen, that file is not the session's file: ask for its path and open it with `bl_open_project`. Save .blend files before disconnecting; unsaved state is lost on reconnect.

Save a separate working version and preserve source geometry and manual edits. Keep physical fragments, structural connections, decorative geometry, and effects identifiable. Do not reset an unrelated scene or discard another unsaved project. For compatible revisions, reuse existing fragments and preserve object and mesh identities; retain names, ownership, and settings outside the requested change.

## Route and execute

For creating or changing geometry and connections, read [assembly and connections](references/assembly.md). For changing the trigger, tuning physics, recalculating, or diagnosing motion, read [simulation and acceptance](references/simulation.md). For saving calculations, adding effects, composing cameras, rendering, or delivering results, read [presentation and delivery](references/delivery.md). Load only the references required by the selected work.

Establish intact stability before accepting collapse. Accept physical motion before deriving effects, and verify saved playback before delivery. Completion requires the requested failure scope, preserved inputs, usable calculation data, the requested preview, and an accurate account of prescribed motion and unresolved checks. Structural collapse, supported rubble, and complete rest are separate claims.
