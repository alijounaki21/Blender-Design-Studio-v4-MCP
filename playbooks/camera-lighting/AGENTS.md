# Camera, framing, composition and lighting

## Numerical camera gate

- Derive composition from evaluated world-space subject bounds after geometry exists, not guessed Euler angles. Aim cameras and area lights at target vectors; Blender cameras look along local -Z with local Y up. Use `target - camera.location` with `to_track_quat('-Z', 'Y')`. Animated cameras must maintain aim at each sampled frame using a target/constraint or computed orientation.
- For full-machine shots, bound only relevant visible renderable geometry; exclude floor, backdrop, lights, helpers and intentionally off-shot parts. After dependency-graph/view-layer update, project bounds or representative points with `bpy_extras.object_utils.world_to_camera_view(scene, camera, world_point)`. Check positive depth, normalized x/y, near/far clipping and margins (normally 5–10% per side for wide heroes; close-ups are exceptions). Iterate distance/lens/orthographic scale. For animation, repeat at shot boundaries and intermediate poses after `scene.frame_set(frame)`; record camera name and frame for every preview.
- Use a floor/cyclorama where appropriate, controlled reflections and edge separation. Aim large area lights at the assembly. Keep DOF off until framing/material/clarity pass; focus on the subject if later enabled. Do not fix bad framing by increasing exposure.

## Lighting and lens direction

- Product: broad key softbox, restrained fill, strip rim and controlled floor reflection; shape highlights. 50–100 mm is a starting point, not a rule.
- Interiors: motivate daylight/practicals and depth through falloff; preserve architecture with suitable focal lengths unless wide perspective is intentional.
- Cinematic environments: motivated sources, layered depth, readable silhouettes and economical volumes. Motion graphics: clear hierarchy, rhythm, framing and consistent color; PBR is optional.
- Set target, distance, lens, clipping and aspect ratio; check the intended crop. DOF must not obscure requested details; avoid extreme product-shot distortion.
- Bloom, flare, chromatic aberration and fog must not conceal weak design. Use compositor effects only when justified.

Use `blender_toolkit/camera.py` for evaluated bounds, camera aiming and projection reports where useful. Apply shot-specific exclusions and inspect actual previews. A camera named Exterior does not prove it sees the exterior.
