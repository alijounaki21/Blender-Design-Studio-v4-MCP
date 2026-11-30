# Materials, shaders and textures

- Use actual Principled BSDF socket names discovered in the installed Blender version (`Base Color` RGBA, `Metallic`, `Roughness`, newer `Transmission Weight`). Never silently skip missing names such as `Base_Color` or legacy `Transmission`. Raise an actionable error for a missing required input; select a version fallback explicitly. Inspect effective values and links after assignment. A linked socket's default value does not control its shader.
- Texture-driven roughness must have a controlled range and connect to the correct socket. Do not use one universal noise shader for every material. Use smooth normals and suitable bevels on metals; give metals, paint, plastic, wood, glass and ceramic distinct, physically credible color/roughness responses.
- Use Principled BSDF with controlled base color, metallic and roughness. Real metals usually use metallic=1; paint/plastic/wood usually metallic=0. Avoid pure black/white diffuse unless justified.
- Layer subtle scale-aware roughness, bump and normals. Use realistic UVs or object-space coordinates; avoid stretched textures and obvious repetition. For glass, use plausible transmission/IOR and a renderer that supports refraction; test against visible lights/background.
- Keep shaders named, reusable and editable. Never invent missing texture files. If a brief requires a specific texture and it is absent, disclose any procedural substitute. Verify materials in rendered studies/hero shots.

Use `blender_toolkit/materials.py` to locate Principled nodes, set required sockets with explicit aliases and inspect values/links. Missing sockets or linked inputs must produce actionable diagnostics; always review actual appearance.
