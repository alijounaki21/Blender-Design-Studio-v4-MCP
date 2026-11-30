# METALLURGY_LABORATORY — Validation Report

- **Blender**: 5.3.0
- **Timestamp**: 2026-11-29T19:11:53
- **Overall**: **PASS**
- **Checks**: 42 PASS · 0 FAIL · 0 WARN · 0 NOT TESTED

## Check results

| Check | Status | Detail |
|---|---|---|
| blend_saved | **PASS** | \\?\<path-to-workspace>\Blender-Design-Studio-v4-MCP\projects/METALLURGY_LABORATORY/METALLURGY_LABORATORY.blend |
| engine | **PASS** | render engine = CYCLES |
| cycles_device | **PASS** | cycles.device = CPU |
| samples | **PASS** | cycles.samples = 64 |
| denoise | **PASS** | use_denoising = True |
| resolution | **PASS** | 1920x1080 @ 100% |
| view_transform | **PASS** | AgX |
| units_metric | **PASS** | unit system = METRIC |
| hierarchy_root | **PASS** | 11 children; missing=[] |
| object_count | **PASS** | 1512 mesh objects, 1644 total |
| equipment_casting_station | **PASS** | 6/6 present; missing=[] |
| equipment_rolling_mill | **PASS** | 7/7 present; missing=[] |
| equipment_metallographic_microscope | **PASS** | 3/3 present; missing=[] |
| equipment_specimen_preparation | **PASS** | 4/4 present; missing=[] |
| equipment_characterization | **PASS** | 4/4 present; missing=[] |
| equipment_furniture | **PASS** | 5/5 present; missing=[] |
| equipment_safety | **PASS** | 2/2 present; missing=[] |
| equipment_electrical | **PASS** | 1/1 present; missing=[] |
| zone_population_A | **PASS** | 191 objects with prefix A_ (min 40) |
| zone_population_B | **PASS** | 320 objects with prefix B_ (min 40) |
| zone_population_C | **PASS** | 199 objects with prefix C_ (min 40) |
| zone_population_D | **PASS** | 147 objects with prefix D_ (min 40) |
| zone_population_E | **PASS** | 305 objects with prefix E_ (min 60) |
| zone_population_F | **PASS** | 166 objects with prefix F_ (min 40) |
| zone_population_S | **PASS** | 62 objects with prefix S_ (min 15) |
| zone_population_L | **PASS** | 22 objects with prefix L_ (min 8) |
| material_count | **PASS** | 60 materials |
| materials_assigned | **PASS** | 0 mesh objects without material; e.g. [] |
| mesh_non_empty | **PASS** | 0 empty meshes; e.g. [] |
| mesh_dimensions | **PASS** | 0 degenerate meshes; e.g. [] |
| mesh_finite_coords | **PASS** | 0 meshes with NaN/inf verts |
| objects_inside_room | **PASS** | 0 object centres outside room envelope; e.g. [] |
| floating_parts | **PASS** | 0 unsupported objects (heuristic); e.g. [] |
| major_intersections | **PASS** | 0 large AABB overlaps between different assemblies |
| lights_present | **PASS** | 17 lights |
| cameras_present | **PASS** | 6 cameras |
| hero_camera_active | **PASS** | scene.camera = CAM_Hero |
| hero_frames_key_equipment | **PASS** | casting/rolling/microscope in frame = True |
| file_blend | **PASS** | METALLURGY_LABORATORY.blend 729603 bytes |
| file_build_timings | **PASS** | build_timings.json |
| preview_render | **PASS** | 960x540 mean=0.4753 std=0.2571 dark=0.0011 |
| final_render | **PASS** | 1920x1080 mean=0.4717 std=0.2593 dark=0.0017 |

## Scene metrics

- Objects by type: `{"MESH": 1512, "FONT": 75, "EMPTY": 34, "LIGHT": 17, "CAMERA": 6}`
- Materials: 60
- Zone prefix counts: `{"A_": 191, "B_": 320, "C_": 199, "D_": 147, "E_": 305, "F_": 166, "S_": 62, "L_": 22}`

### Hero framing (NDC)

| Anchor | NDC x | NDC y | depth | in frame |
|---|---|---|---|---|
| casting_station | 0.161 | 0.495 | 12.416 | True |
| rolling_mill | 0.541 | 0.535 | 15.033 | True |
| metallographic_microscope | 0.22 | 0.423 | 9.062 | True |
| specimen_preparation | 0.781 | 0.523 | 14.318 | True |
| characterization | 0.87 | 0.438 | 11.168 | True |

### Preview image
`{"width": 960, "height": 540, "mean": 0.4753, "std": 0.2571, "dark_fraction": 0.0011, "bytes": 645815}`

### Final image
`{"width": 1920, "height": 1080, "mean": 0.4717, "std": 0.2593, "dark_fraction": 0.0017, "bytes": 2271102}`

_Validation elapsed: 0.252 s_
