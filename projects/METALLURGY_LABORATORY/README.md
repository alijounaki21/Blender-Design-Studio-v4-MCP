# METALLURGY LABORATORY — Blender 5.3 Research Lab

A complete, fully modelled metallurgy / materials-science research laboratory built
procedurally with Blender's embedded Python (`bpy`), delivered as an editable `.blend`
project with a Cycles CPU hero render and independent validation reports.

---

## 1. Project location

This example is located in `projects/METALLURGY_LABORATORY/` relative to the repository root.

## 2. Execution route

**Route B — Rust CLI controller + Blender embedded Python (`bpy`).**

- Controller: `rust-controller\target\release\blender-controller.exe`
- Blender: `<path-to-blender-executable>` (5.3.0)
- The Rust controller orchestrates headless Blender processes; all geometry, materials,
  lighting and cameras are authored with `bpy`/`bmesh`.
- The sample build uses the CLI + `bpy` route. The typed MCP tools were not used to build this scene; no MCP code-execution endpoint was used.

## 3. File manifest

| File | Purpose |
|---|---|
| `METALLURGY_LABORATORY.blend` | Editable project (saved with final 1920×1080 / 64-sample Cycles settings) |
| `preview.png` | 960×540 / 24-sample preview render |
| `final_render.png` | 1920×1080 / 64-sample hero render |
| `build_scene.py` | Build orchestrator (factory reset → materials → collections → zones → render settings → save → preview) |
| `lab_lib.py` | Shared bmesh geometry, material, text, light and camera helpers |
| `lab_materials.py` | 64-material Principled library (60 retained in saved file) |
| `lab_architecture.py` | Shell, walls with real window openings, double door, ceiling services, wall décor |
| `lab_casting.py` | Zone A — induction melting furnace + casting station |
| `lab_rolling.py` | Zone B — two-high laboratory rolling mill |
| `lab_microscope.py` | Zone C — reflected-light metallurgical microscope + workstation |
| `lab_prep.py` | Zone D — cutting / mounting / grinding / polishing prep line |
| `lab_characterization.py` | Zone E — hardness, balance, metrology, muffle furnace |
| `lab_furniture.py` | Zone F — workbenches, cabinets, sink, trolley, computer desk |
| `lab_infrastructure.py` | Safety, extraction, electrical distribution, cable trays, signage |
| `lab_lighting.py` | World, 17 lights, 6 cameras |
| `validate_scene.py` | Independent read-only validator (emits JSON + Markdown) |
| `render_final.py` | Loads the saved blend and renders `final_render.png` |
| `render_details.py` | Renders the 5 detail cameras for visual QA |
| `quality_report.json` / `quality_report.md` | Validation output |
| `build_timings.json` | Phase timings + counts + final render time |
| `details\*.png` | Per-zone QA renders (casting, rolling mill, microscope, right aisle, overview) |

## 4. Reproduce

```powershell
# Build + preview render (new scene, factory startup)
.\rust-controller\target\release\blender-controller.exe run `
  --script "projects\METALLURGY_LABORATORY\build_scene.py" `
  --output-dir "projects\METALLURGY_LABORATORY" `
  --expect "METALLURGY_LABORATORY.blend" --expect "preview.png" --expect "build_timings.json"

# Independent validation (read-only, loads the saved blend)
.\rust-controller\target\release\blender-controller.exe inspect `
  --script "projects\METALLURGY_LABORATORY\validate_scene.py" `
  --blend "projects\METALLURGY_LABORATORY\METALLURGY_LABORATORY.blend" `
  --output-dir "projects\METALLURGY_LABORATORY"

# Final hero render
.\rust-controller\target\release\blender-controller.exe inspect `
  --script "projects\METALLURGY_LABORATORY\render_final.py" `
  --blend "projects\METALLURGY_LABORATORY\METALLURGY_LABORATORY.blend" `
  --output-dir "projects\METALLURGY_LABORATORY" --expect "final_render.png"
```

## 5. Scene specification

- **Interior envelope:** 12.0 m (X) × 9.0 m (Y) × 4.2 m (Z), metric, 1 unit = 1 m.
- **Convention:** +X right, +Y back, +Z up. The front (−Y) wall is removed as a
  presentation cutaway; the left wall keeps only a rear return so the hero camera can
  see into the room.
- **Real openings:** rear window (x 1.0–4.0, z 1.4–3.4), right window (y −3.5–−1.5,
  z 1.4–3.4), double door with vision panels and EXIT sign on the rear wall.
- **Ceiling services:** structural beams, HVAC main duct + diffusers, sprinkler line,
  6 recessed LED fixtures.

### Collection hierarchy

```
METALLURGY_LABORATORY
├── 01_ARCHITECTURE
├── 02_CASTING_STATION
├── 03_ROLLING_MILL
├── 04_METALLOGRAPHIC_MICROSCOPE
├── 05_SPECIMEN_PREPARATION
├── 06_MATERIAL_CHARACTERIZATION
├── 07_LABORATORY_FURNITURE
├── 08_SAFETY_AND_INFRASTRUCTURE
├── 09_ELECTRICAL_AND_UTILITIES
├── 10_LABELS_AND_SIGNAGE
└── 11_LIGHTING_AND_CAMERAS
    └── CAMERAS
```

Every machine group also has an `ASM_*` assembly-root empty for easy selection/moving.

### Zone A — Casting station

Induction melting furnace with a continuous copper induction coil, graphite crucible
with lid, molten-metal pool, pour spout, two-part mould flask with clamps, pouring basin
and sprue, ingot moulds with hot ingots, control cabinet, cooling/chiller unit, fume
extraction hood + vertical/horizontal duct + fan, yellow safety rail with HOT SURFACE
sign, and hand tools.

### Zone B — Laboratory rolling mill

Two-high mill: heavy housings with screwdown gearboxes, upper/lower work rolls
(Ø280 mm) with chocks and end rings, aluminium strip, feed and exit roller tables,
motor and gearbox with oil sight glass and coupling, 4 screwdown handwheels, roll-gap
guard frame with interlock, operator console with thickness (2.54 mm) and speed
(12.5 m/min) displays plus e-stop, thickness gauge stand, and machine nameplate.

### Zone C — Metallographic microscope

Reflected-light microscope: base, dovetail column, arm and optical head, binocular
eyepieces with rubber eyecups and diopter rings, 4-position nosepiece with 5×/10×/20×/50×
objectives (colour-coded, non-emissive bands), mechanical stage with specimen mount and
XY knobs, coarse/fine focus knobs, reflected-light illuminator, camera port; plus an
inspection bench with drawer cabinets, a monitor showing a procedural micrograph
(Voronoi + noise emission), keyboard, mouse, articulated task light, specimen tray,
immersion oil, notebook, stool and power strip.

### Zone D — Specimen preparation

Abrasive cut-off machine with cutting wheel, vice, coolant nozzle and control panel;
twin-disc grinder/polisher with splash guards, water tap and speed display; mounting
press with lever and temperature display; ultrasonic cleaner; grinding/polishing disc
and pad stacks; etchant bottles; specimen trays; overhead shelf with archive boxes and
solvents; under-bench cabinets and waste bin.

### Zone E — Material characterization

Vickers hardness tester with indenter, anvil, specimen, elevation handwheel and HV
display; analytical balance on a marble base with draft shield and calibration weight;
granite metrology plate with digital caliper, micrometer set, height gauge and sample
trays; muffle furnace on a stand with controller, vent hood and duct; specimen archive
cabinet; measurement workstation with monitor, keyboard, PC and task chair.

### Zone F — General furniture & infrastructure

Two workbenches (pegboard with hand tools, overhead cabinets, task lights, parts bins,
multimeter), tall storage cabinets, sink unit with faucet and eye-wash station, tool
trolley, computer workstation with lab-status monitor, waste bins and a sample cart.

### Safety / electrical / signage

Fire extinguisher with sign and keep-clear floor mark, first-aid box, PPE cabinet
(gloves, goggles, coats), articulated fume-extraction snorkel with duct and fan, main
electrical panel with breakers and warning label, casting sub-panel, cable trays with
cable runs, conduit drops, wall outlets, hanging zone signs, room title, safety signs
(eye protection, no food/drink, high voltage, crush hazard, hearing protection).

## 6. Materials

64 Principled materials were created (60 remain in the saved file after unused-datablock
purge). Coverage includes: brushed/polished/painted/galvanised/dark steel, machined and
anodised aluminium, chrome, copper, brass, painted steel in blue/grey/cream/green, white/
black/red/blue plastics, rubber, clear/frosted/green borosilicate glass, refractory
ceramic, graphite, white ceramic, marble, epoxy floor, concrete, laminate, wood, safety
yellow/red, PPE yellow, emissive LEDs, display screens, signage, window sky, ceiling
light, molten metal, hot steel, and a procedural micrograph display material. Distinct
roughness/metallic values are used per family rather than a single shared material.

## 7. Camera & lighting

- **Hero camera:** `CAM_Hero` at (−4.80, −10.60, 3.60), 29 mm lens, aimed at
  (0.25, 0.60, 1.22) — a wide three-quarter cutaway view that keeps casting, rolling
  mill, microscope and the surrounding lab in frame with minimal distortion.
- Additional cameras: `CAM_Overview`, `CAM_Casting`, `CAM_RollingMill`,
  `CAM_Microscope`, `CAM_RightAisle`.
- **Lighting (17):** 6 ceiling area lights matching the LED fixtures, front-left key
  fill, right fill, daylight through both windows, rear rim, 5 task spot lights over
  the machines, and a bench-A task light. World: dark blue-grey background
  (0.035, 0.045, 0.060) at 0.30 strength.

## 8. Render settings

| Setting | Value |
|---|---|
| Engine | Cycles |
| Device | CPU |
| Samples | 64 (adaptive, threshold 0.02) |
| Denoiser | OpenImageDenoise |
| Max bounces | 6 (diffuse 3, glossy 3, transmission 4) |
| Resolution | 1920 × 1080 @ 100% |
| Format | PNG, RGB, 8-bit, film opaque |
| View transform | AgX — Medium High Contrast |

The preview (`preview.png`) is rendered at 960×540 / 24 samples *after* the final-quality
file is saved, so the saved `.blend` keeps the 1920×1080 / 64-sample settings.

## 9. Preflight (executed before production)

A separate preflight directory proved the full pipeline end-to-end:

- Minimal `bpy` scene built and rendered with **Cycles CPU**.
- Resolution 640×360, 8 samples.
- Render time **1.267 s**; PNG **186,962 bytes**; JSON result `success: true`.
- Confirmed the Blender 5.3 world-node difference (`ShaderNodeOutputWorld`) and the
  Principled socket names before authoring the full build.
- Artifacts: `preflight\test_cycles_render.py`, `preflight\preflight_results.json`,
  `preflight\test_render.png`.

## 10. Timings (measured, this workstation)

| Phase | Seconds |
|---|---|
| Architecture | 0.014 |
| Casting station | 0.035 |
| Rolling mill | 0.055 |
| Microscope | 0.038 |
| Specimen preparation | 0.025 |
| Characterization | 0.029 |
| Furniture | 0.028 |
| Infrastructure | 0.033 |
| Lighting / cameras | 0.001 |
| Save `.blend` | 0.063 |
| Preview render (960×540, 24 spp) | 5.468 |
| **Build total** | **5.991** |
| **Final render (1920×1080, 64 spp)** | **48.424** |

## 11. Validation

Independent `validate_scene.py` (run via `inspect`, read-only) produced
`quality_report.json` + `quality_report.md`.

**Result: 42 PASS · 0 FAIL · 0 WARN · 0 NOT TESTED → overall PASS.**

Checks include: saved-file status, Cycles/CPU, samples/denoise, resolution, AgX, metric
units, collection hierarchy, object counts, per-zone equipment presence, per-zone
population, material count and assignment, non-empty meshes, degenerate meshes, finite
vertex coordinates, out-of-room objects, unsupported/floating parts, major AABB
intersections, light/camera presence, active hero camera, hero framing of key equipment,
output-file existence, and pixel statistics of both renders.

- Saved blend: 1512 meshes, 75 text objects, 17 lights, 6 cameras, 34 empties, 1644
  objects, 56 collections, 60 materials.
- Zone prefix counts: A 191 · B 320 · C 199 · D 147 · E 305 · F 166 · S 62 · L 22.
- Hero framing (NDC): casting (0.161, 0.495) · rolling mill (0.541, 0.535) ·
  microscope (0.220, 0.423) · prep (0.781, 0.523) · characterization (0.870, 0.438) —
  all in frame.
- Preview image: 960×540, mean 0.4753, std 0.2571, dark fraction 0.0011.
- Final image: 1920×1080, mean 0.4717, std 0.2593, dark fraction 0.0017, 2,271,102 bytes.

## 12. Visual review

Visual review **was performed** by opening and inspecting the rendered PNGs
(`preview.png`, `final_render.png`, and the five `details\*.png` QA renders).

Observed and confirmed:

- Casting furnace reads clearly (copper coil, crucible, hood, duct, safety rail,
  HOT SURFACE sign) and is lit distinctly.
- Rolling mill is legible (housings, screwdowns, guarded roll gap, thickness/speed
  displays, e-stop, blue motor) and sits correctly on its foundation.
- Metallurgical microscope is fully recognizable (binocular head, colour-coded
  objectives, stage, focus knobs) and its monitor shows a micrograph.
- Specimen-prep and characterization benches are populated and separated by aisles;
  zone floor markings and hanging signs are readable.
- Materials show variety (stainless, copper, blue/cream paint, red trolley, yellow
  safety) with believable roughness; the floor carries a soft epoxy sheen.
- Lighting has a clear front-left key with readable shadows; windows and ceiling
  fixtures read as light sources.

Minor, accepted presentation notes: the cutaway leaves a dark border above the rear
wall and at the open corners (intentional framing of the cut model); a few text labels
are small at 1920×1080. These are aesthetic, not defects.

## 13. Limitations & assumptions

- Built for a presentation cutaway, so the front wall and most of the left wall are
  intentionally absent; the model is not a sealed exterior.
- The Rust controller orchestrates Blender but does not author geometry; all modelling
  is `bpy`/`bmesh`. No arbitrary-code MCP endpoint exists or was used.
- Validation's floating/intersection tests are AABB heuristics; long routed
  pipes/cables and thin attached details are excluded by name because their bounding
  boxes are not meaningful. Real geometric meshing was verified by render inspection.
- No external assets were downloaded; everything is procedural. No interchange formats
  (FBX/OBJ/STL/glTF/USD) were exported, per policy.
- Timing figures are for this workstation only; upstream MCP performance claims were
  not used as guarantees.

## 14. Delivery status

| Gate | Status | Evidence |
|---|---|---|
| BUILD | **PASS** | `.blend` saved, 1644 objects, build 5.99 s |
| GEOMETRY | **PASS** | 1512 meshes, no empty/degenerate/NaN meshes, 0 out-of-room |
| CAMERA | **PASS** | `CAM_Hero` active; casting/rolling/microscope all in frame (NDC verified) |
| MATERIAL | **PASS** | 60 materials in file, 0 unassigned meshes |
| ANIMATION | **NOT TESTED** | Static presentation scene (single frame by design) |
| PREVIEW RENDER | **PASS** | `preview.png` 960×540, 24 spp, non-blank |
| FINAL RENDER | **PASS** | `final_render.png` 1920×1080, 64 spp, 48.4 s, non-blank |
| VALIDATION | **PASS** | 42/42 checks, 0 FAIL, 0 WARN |
| VISUAL REVIEW | **PASS (self-inspected)** | Preview, final and 5 detail renders inspected |
