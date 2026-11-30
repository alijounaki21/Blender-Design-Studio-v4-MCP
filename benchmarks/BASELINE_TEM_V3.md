# Historical baseline — TEM Microscope / BDS v3.0

Source: user-provided Blender Design Studio v3.0 verification and project completion reports dated 2026-11-28. These values are transcribed from those reports; this package did not independently rerun the v3 project.

## Environment

- Blender: 5.3.0
- Embedded Python: 3.13.13
- Task: static analytical 200 kV TEM microscope
- Controller: `blender-controller` v3.0.0, release build
- Render: Cycles CPU, 48 adaptive samples, OIDN, 6 max bounces, 1280×720 PNG RGB 8-bit, AgX Medium High Contrast

## Reported project scope

- 847 renderable objects: 824 mesh, 9 curve, 14 font
- 5 lights, 1 camera, 14 collections
- 19 Principled BSDF materials
- Main assemblies: electron gun, condenser system, specimen system, objective lens, imaging system, vacuum system, external structure, cutaway/labels, electron path and studio
- One hero angle visually inspected according to the supplied report

## Reported timings

| Measurement | Value |
|---|---:|
| Controller build wall time | 44.500 s |
| Script total | 42.67 s |
| Construction | 34.63 s |
| Save | 0.06 s |
| Preview render | 7.97 s |
| Validation | 1.897 s |
| Validation checks | 27/27 PASS |

The build phases sum to approximately 42.66 s due to rounding. The controller wall time includes overhead beyond the script's own reported total.

## Reported quality status

- BUILD: PASS
- GEOMETRY: PASS
- CAMERA: PASS
- MATERIAL: PASS
- ANIMATION: NOT TESTED (static task)
- VISUAL REVIEW: PASS (single hero frame, according to the supplied report)
- QUALITY GATE: 27/27 checks PASS
- Interchange exports: none

## Missing baseline measurements

The reports did not provide model input/output tokens, complete prompt-to-delivery time, reasoning time, retries, MCP tool-call counts, MCP call latency or a numeric 100-point quality score. These values are `NOT MEASURED`, not zero.

## Use in v4 comparisons

Do not compare unlike workloads. A valid v3/v4 benchmark must hold the brief, Blender version, renderer, output settings, machine, model/provider and quality criteria constant. If a baseline cannot be rerun under the same conditions, label the comparison historical/indicative rather than controlled.
