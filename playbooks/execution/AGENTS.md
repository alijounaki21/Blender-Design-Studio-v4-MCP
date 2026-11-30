# Blender execution, reproducibility and verification

## Workspace and executable

- Work only in the current workspace or a user-approved folder. New scenes get new project folders. Preserve existing files; for edits, inspect the source `.blend` first and save a versioned copy. Never overwrite the source or open unknown blends with auto-run enabled.
- Find Blender and verify its version. Use `BLENDER_EXE`, PATH and platform-standard locations. For WSL, verify executable/path mapping. If Blender is unavailable, provide the script and exact local run steps; state that no project was generated. Do not install or reconfigure anything without permission.
- Use Blender's bundled Python (`bpy`) for all scene authoring. Write a reproducible project-local `build_scene.py`: organized collections, intentional geometry, materials, camera/render settings and a new `.blend`; use real geometry/modifiers/procedural shading, fixed random seeds and version-aware APIs. Do not present primitive blockouts as finished work.

## Run and repair

- Run Blender with Python exception exit codes; check every return code. Fix concrete failures and retry, normally up to three focused repairs. Generate the `.blend` and a low-cost PNG preview; for animation inspect representative start/middle/end frames. Never start a long final animation render without approval unless the user explicitly requested it.
- Prefer direct data APIs; operators can fail in background mode if context is wrong. For fresh builds, `bpy.ops.wm.read_factory_settings(use_empty=True)` provides an empty scene; never reset a loaded scene during an edit.
- Save with `bpy.ops.wm.save_as_mainfile(filepath=str(path))`. Save final render settings, not reduced preview settings. Render previews after saving or in a separate process. Preserve previous revisions.

## Reproducible project scripts

- Use `pathlib.Path`; parse Blender script arguments from `sys.argv[sys.argv.index('--')+1:]` when `--` exists. Require `--output-dir` and document other options. Write only inside the approved project folder.
- Name collections, objects, materials and cameras intentionally. Set frame range/fps, output dimensions, color management, engine and relative render path. Document dependency versions/paths; avoid unnecessary addons.
- Check Blender version and runtime properties/sockets: Eevee engine IDs and Principled sockets vary by release. Avoid removed APIs; report unsupported essential features.

## Performance

- Default final still: 1920×1080 or requested ratio. Previews: 25–50% resolution, moderate samples, denoising and small representative animation samples. Match hardware; do not force unavailable GPU backends (CPU fallback may be slow).
- Use Cycles for realism/complex indirect lighting where practical; Eevee for fast stylized/interactive work. Set final samples from preview noise, geometry and lighting—not arbitrary extremes. Control subdivisions, textures, instancing and volumes to avoid OOM.
- For long animation renders, save PNG/EXR sequences separately, not directly to MP4. Encode with an already-installed encoder only when requested; document fps/color space.
- Use draft/review/final profiles. `blender_toolkit/rendering.py` can temporarily lower preview settings and restore them; save final settings separately.

## Inspect and verify

- Before editing, inspect scene objects, hierarchy, cameras, lights, materials, animation, modifiers, dimensions and external paths via `bpy`. Preserve collections, animation and linked data unless replacement is requested; warn before destructive changes to dependencies, simulations or rigs.
- Generate/run a project-local read-only inspection script against the saved `.blend`. Check object/mesh counts in context, active camera, dimensions, frame range, logs, missing assets and invalid settings. Zero lights can be valid with world/emissive lighting; a valid scene need not contain meshes. Avoid simplistic thresholds.
- Verify preview existence, plausible size/dimensions and pixels where possible. Programmatic checks cannot prove visual quality. If image inspection is unavailable, say so. OpenCode and Blender must run in an environment where the agent can execute Blender; this skill cannot control an already-open UI in real time.
- Deliver paths to `.blend`, reproducible Python, previews, reports and README. Explain artistic choices/limitations briefly; do not dump the whole script unless asked. README records render settings, dependencies and rerender steps.

## Modular instruction loading

OpenCode discovers nested `AGENTS.md` files as it explores the workspace; reading a file or listing a directory loads applicable nested instructions. Keep root guidance concise and load only relevant modules. Do not put every playbook in `opencode.json`'s always-loaded `instructions` array. Start a fresh session after editing nested instruction files so updated guidance is active.

References: Blender CLI https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html · Blender Python API https://docs.blender.org/api/current/ · OpenCode instructions https://opencode.ai/docs/instructions/
