# Scene Delivery

## Current scene and scope

Identify the active file, scene, mode, selection, and assigned materials before acting. Preserve unsaved work with a recoverable checkpoint. Do not reopen an older deliverable as a shortcut that discards the current scene. If the user changes files during a mutation, stop at the next safe boundary, inspect the new state, and resume against the intended target.

When asked to change all objects, inventory the renderable source objects and cover every supported material slot, including curves. Distinguish source objects from contour helpers, cameras, and lights. Preserve existing colors, linked gradients, masks, and independent settings unless the requested style requires a change. Do not introduce silent exceptions for background surfaces or small details; make any necessary exception explicit and consistent with the user's scope.

## Scene design

Translate references into composition, large color shapes, silhouettes, depth, lighting, and texture scale. Build the principal forms before adding fine detail. Use the requested materials on actual scene geometry and verify the assignments. A rendered concept is a design proposal, not proof of a Blender scene.

Determine whether the result needs one camera view or unrestricted camera movement. Describe a layered, camera-oriented set as such; do not present it as a fully modeled environment. Use the showcase to demonstrate relevant controls coherently instead of applying every available effect. Offer a concept for approval when requested, and continue from an already approved reference without repeating that checkpoint.

## Live operation and final checks

Prefer an available Blender integration or native scripting interface over fragile UI sequences. When UI interaction is required, verify window and editor focus before entering commands. Do not replace the active editor while its command is executing; defer layout changes until execution has returned. After an operation reports completion, verify its observable result rather than relying on console output alone.

If command entry or execution times out, inspect the current input and resulting scene before retrying. A failed transport response does not prove that the operation was not applied. Avoid executing a partially entered command or repeating a mutation whose result is already present.

If background rendering fails during initialization before the job runs, use a supported GUI execution path instead of repeatedly launching the same failing process. Preserve the target file and diagnostic evidence while recovering.

After loading a file, reacquire scene data and UI context before continuing. Run context-dependent operations only when the intended window and editors are available. Do not assume deferred callbacks survive file loading; re-establish required continuation and verify that it executed before reporting completion.

Save the result with permitted dependencies packed, reopen that exact file, and check material identities, texture appearance, contour controls, and representative evaluated values. Render from the reopened file and inspect the image. Leave Blender displaying the intended scene and accessible controls. Deliver the editable scene and preview, identify any viewing or compatibility limits, and state what was actually verified.

Inspect the final render at delivery resolution for unintended grain, contour artifacts, and unstable shading boundaries. Correct distracting artifacts within the requested viewing conditions and distinguish deliberate pigment texture from unresolved rendering noise. A visible change in pixels proves that a control has an effect, not that the effect is artistically acceptable or spatially correct.
