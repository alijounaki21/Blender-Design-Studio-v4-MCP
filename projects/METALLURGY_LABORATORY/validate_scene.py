"""Independent scene validation for METALLURGY_LABORATORY.

Read-only: loads nothing, assumes the project .blend is already open (run via the
controller `inspect` mode). Emits quality_report.json and quality_report.md next
to this script.
"""

import bpy
import json
import math
import time
from pathlib import Path
from mathutils import Vector
import numpy as np
from bpy_extras.object_utils import world_to_camera_view

HERE = Path(__file__).resolve().parent
PROJECT = "METALLURGY_LABORATORY"
T0 = time.perf_counter()

scene = bpy.context.scene
bpy.context.view_layer.update()

checks = []          # list of dicts: name, status, severity, detail
warnings = []
metrics = {}


def add(name, status, detail, severity="error"):
    checks.append({"check": name, "status": status, "severity": severity, "detail": detail})
    if status == "FAIL":
        pass
    elif status == "WARN":
        warnings.append(f"{name}: {detail}")


def world_aabb(obj):
    mw = obj.matrix_world
    corners = [mw @ Vector(c) for c in obj.bound_box]
    xs = [c.x for c in corners]
    ys = [c.y for c in corners]
    zs = [c.z for c in corners]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


# ----------------------------------------------------------------- scene basics
add("blend_saved", "PASS" if bpy.data.filepath.lower().endswith(PROJECT.lower() + ".blend")
    else "FAIL", bpy.data.filepath)

add("engine", "PASS" if scene.render.engine == "CYCLES" else "FAIL",
    f"render engine = {scene.render.engine}")
device = getattr(scene.cycles, "device", "?")
add("cycles_device", "PASS" if device == "CPU" else "FAIL", f"cycles.device = {device}")
add("samples", "PASS" if scene.cycles.samples >= 32 else "WARN",
    f"cycles.samples = {scene.cycles.samples}", severity="warning")
add("denoise", "PASS" if getattr(scene.cycles, "use_denoising", False) else "WARN",
    f"use_denoising = {getattr(scene.cycles, 'use_denoising', None)}", severity="warning")

rx, ry = scene.render.resolution_x, scene.render.resolution_y
add("resolution", "PASS" if (rx, ry) == (1920, 1080) else "WARN",
    f"{rx}x{ry} @ {scene.render.resolution_percentage}%", severity="warning")
add("view_transform", "PASS" if scene.view_settings.view_transform in ("AgX", "Filmic", "Standard")
    else "WARN", scene.view_settings.view_transform, severity="warning")
add("units_metric", "PASS" if scene.unit_settings.system == "METRIC" else "FAIL",
    f"unit system = {scene.unit_settings.system}")

# ------------------------------------------------------------------ collections
root = bpy.data.collections.get(PROJECT)
expected_children = [
    "01_ARCHITECTURE", "02_CASTING_STATION", "03_ROLLING_MILL",
    "04_METALLOGRAPHIC_MICROSCOPE", "05_SPECIMEN_PREPARATION",
    "06_MATERIAL_CHARACTERIZATION", "07_LABORATORY_FURNITURE",
    "08_SAFETY_AND_INFRASTRUCTURE", "09_ELECTRICAL_AND_UTILITIES",
    "10_LABELS_AND_SIGNAGE", "11_LIGHTING_AND_CAMERAS",
]
if root is None:
    add("hierarchy_root", "FAIL", f"collection {PROJECT} missing")
else:
    child_names = {c.name for c in root.children}
    missing = [n for n in expected_children if n not in child_names]
    add("hierarchy_root", "PASS" if not missing else "FAIL",
        f"{len(child_names)} children; missing={missing}")

col_counts = {}
for col in bpy.data.collections:
    n = len(col.objects)
    if n:
        col_counts[col.name] = n
metrics["collection_object_counts"] = col_counts

# --------------------------------------------------------------- object counts
by_type = {}
mesh_objs = []
for obj in scene.objects:
    by_type[obj.type] = by_type.get(obj.type, 0) + 1
    if obj.type == "MESH":
        mesh_objs.append(obj)
metrics["objects_by_type"] = by_type
metrics["total_objects"] = len(scene.objects)
metrics["mesh_objects"] = len(mesh_objs)

add("object_count", "PASS" if len(mesh_objs) >= 800 else "WARN",
    f"{len(mesh_objs)} mesh objects, {len(scene.objects)} total", severity="warning")

# ------------------------------------------------------------- equipment presence
required = {
    "casting_station": ["A_Furnace_Body", "A_Molten_Pool", "A_Pour_Spout",
                        "A_Mold_Drag", "A_Pouring_Basin", "A_Extraction_Hood"],
    "rolling_mill": ["B_Roll_Upper_Body", "B_Housing_L_Base", "B_Motor_Body",
                     "B_Gearbox_Body", "B_MetalStrip", "B_Thickness_Display",
                     "B_Console_EStop"],
    "metallographic_microscope": ["C_Scope_Base", "C_Scope_Turret", "C_Monitor_Screen"],
    "specimen_preparation": ["D_Cut_Base", "D_Polish_Base", "D_Mount_Base",
                             "D_Ultrasonic_Tank"],
    "characterization": ["E_Hardness_Base", "E_Balance_Body", "E_Furnace_Body",
                         "E_Metrology_GranitePlate"],
    "furniture": ["F_BenchA_Top", "F_BenchB_Top", "F_Sink_BaseCabinet",
                  "F_Trolley_Body", "F_Desk_Top"],
    "safety": ["S_FireExt_Body", "S_PPE_Cabinet"],
    "electrical": ["E_MainPanel_Body"],
}
equipment_report = {}
for zone, names in required.items():
    missing = [n for n in names if bpy.data.objects.get(n) is None]
    equipment_report[zone] = {"required": len(names), "missing": missing}
    add(f"equipment_{zone}", "PASS" if not missing else "FAIL",
        f"{len(names) - len(missing)}/{len(names)} present; missing={missing}")
metrics["equipment"] = equipment_report

# zone population by prefix
prefix_counts = {}
for p in ("A_", "B_", "C_", "D_", "E_", "F_", "S_", "L_"):
    prefix_counts[p] = sum(1 for o in scene.objects if o.name.startswith(p))
metrics["zone_prefix_counts"] = prefix_counts
for p, minimum in (("A_", 40), ("B_", 40), ("C_", 40), ("D_", 40),
                   ("E_", 60), ("F_", 40), ("S_", 15), ("L_", 8)):
    add(f"zone_population_{p.strip('_')}",
        "PASS" if prefix_counts[p] >= minimum else "WARN",
        f"{prefix_counts[p]} objects with prefix {p} (min {minimum})", severity="warning")

# ------------------------------------------------------------------- materials
mat_names = [m.name for m in bpy.data.materials]
metrics["material_count"] = len(mat_names)
add("material_count", "PASS" if len(mat_names) >= 40 else "WARN",
    f"{len(mat_names)} materials", severity="warning")

no_mat = []
for obj in mesh_objs:
    slots = obj.material_slots
    if len(slots) == 0 or all(s.material is None for s in slots):
        no_mat.append(obj.name)
add("materials_assigned", "PASS" if not no_mat else "FAIL",
    f"{len(no_mat)} mesh objects without material; e.g. {no_mat[:8]}")

# --------------------------------------------------------------- mesh validity
zero_vert, bad_dim, nan_verts = [], [], []
for obj in mesh_objs:
    me = obj.data
    if me is None or len(me.vertices) == 0:
        zero_vert.append(obj.name)
        continue
    d = obj.dimensions
    if any(math.isnan(v) or v <= 1e-6 for v in d):
        bad_dim.append((obj.name, tuple(round(v, 4) for v in d)))
    arr = np.empty(len(me.vertices) * 3, dtype=np.float32)
    me.vertices.foreach_get("co", arr)
    if not np.isfinite(arr).all():
        nan_verts.append(obj.name)

add("mesh_non_empty", "PASS" if not zero_vert else "FAIL",
    f"{len(zero_vert)} empty meshes; e.g. {zero_vert[:8]}")
add("mesh_dimensions", "PASS" if not bad_dim else "WARN",
    f"{len(bad_dim)} degenerate meshes; e.g. {bad_dim[:6]}", severity="warning")
add("mesh_finite_coords", "PASS" if not nan_verts else "FAIL",
    f"{len(nan_verts)} meshes with NaN/inf verts")

# ----------------------------------------------------------------- out of room
room_min = Vector((-6.30, -4.80, -0.30))
room_max = Vector((6.30, 4.80, 4.45))
exclude_sub = ("Sky", "LIGHT_", "Camera", "Light")
outside = []
for obj in mesh_objs:
    if any(s in obj.name for s in exclude_sub):
        continue
    mn, mx = world_aabb(obj)
    c = Vector(((mn[0] + mx[0]) / 2, (mn[1] + mx[1]) / 2, (mn[2] + mx[2]) / 2))
    if not (room_min.x <= c.x <= room_max.x and room_min.y <= c.y <= room_max.y
            and room_min.z <= c.z <= room_max.z):
        outside.append((obj.name, tuple(round(v, 2) for v in c)))
add("objects_inside_room", "PASS" if not outside else "WARN",
    f"{len(outside)} object centres outside room envelope; e.g. {outside[:8]}",
    severity="warning")
metrics["outside_room"] = outside[:40]

# ------------------------------------------------------- floating-parts (heuristic)
floating_skip = ("Sign", "Rod", "Text", "Label", "Sky", "Light", "Floor_", "Wall_",
                 "Ceiling", "Door", "Window", "Notice", "Whiteboard", "Clock",
                 "Sprinkler", "HVAC", "Column", "Tray", "Conduit", "Outlet",
                 "Breaker", "Hanging", "Trim", "Shelf", "Pegboard", "Plate",
                 # thin details that are attached to a host by design
                 "Drawer", "EndRing", "Chamfer", "Rim", "Cap", "Knob", "Handle",
                 "Bolt", "Screw", "Caster", "Roller", "Hinge", "Lever", "Paddle",
                 "Guard", "Flange", "Bracket", "Band", "Eyepiece", "Knurl",
                 "Cable", "Pipe", "Hose", "Coil", "Rail", "Duct", "Run", "Line")
cand = []
for obj in mesh_objs:
    if any(s in obj.name for s in floating_skip):
        continue
    mn, mx = world_aabb(obj)
    if not (0.25 <= mn[2] <= 2.70):
        continue
    # near a wall -> assume wall mounted
    if abs((mn[0] + mx[0]) / 2) > 5.65 or abs((mn[1] + mx[1]) / 2) > 4.15:
        continue
    vol = (mx[0] - mn[0]) * (mx[1] - mn[1]) * (mx[2] - mn[2])
    if vol < 0.0008:
        continue
    cand.append((obj.name, mn, mx, vol))

mins = np.array([c[1] for c in cand], dtype=np.float64) if cand else np.zeros((0, 3))
maxs = np.array([c[2] for c in cand], dtype=np.float64) if cand else np.zeros((0, 3))
floating = []
if len(cand):
    # all mesh AABBs as supporters
    all_min = np.array([world_aabb(o)[0] for o in mesh_objs], dtype=np.float64)
    all_max = np.array([world_aabb(o)[1] for o in mesh_objs], dtype=np.float64)
    tol = 0.02
    for i, (name, mn, mx, vol) in enumerate(cand):
        overlap_xy = ((all_min[:, 0] < mx[0] - tol) & (all_max[:, 0] > mn[0] + tol) &
                      (all_min[:, 1] < mx[1] - tol) & (all_max[:, 1] > mn[1] + tol))
        # a supporter is anything whose vertical span straddles the object's base
        supports = ((all_max[:, 2] >= mn[2] - 0.35) & (all_min[:, 2] <= mn[2] + 0.05))
        mask = overlap_xy & supports
        mask[i] = False  # never count the object itself
        if not np.any(mask):
            floating.append((name, tuple(round(v, 2) for v in mn)))
add("floating_parts", "PASS" if not floating else "WARN",
    f"{len(floating)} unsupported objects (heuristic); e.g. {floating[:10]}",
    severity="warning")
metrics["floating_candidates"] = floating[:40]

# --------------------------------------------------------- major intersections
large = []
for obj in mesh_objs:
    mn, mx = world_aabb(obj)
    vol = (mx[0] - mn[0]) * (mx[1] - mn[1]) * (mx[2] - mn[2])
    if vol > 0.05:
        large.append((obj.name, mn, mx, vol, obj.parent.name if obj.parent else None))

routed_tokens = ("Pipe", "Cable", "Duct", "Conduit", "Hose", "Coil", "Rail",
                 "Tray_Drop", "Sprinkler", "_Run", "Line_", "Wire")
intersections = []
for i in range(len(large)):
    ni, mni, mxi, vi, pi = large[i]
    for j in range(i + 1, len(large)):
        nj, mnj, mxj, vj, pj = large[j]
        if pi is not None and pi == pj:
            continue  # parts of the same assembly nest legitimately
        if ni.startswith("Ceiling_") and nj.startswith("Ceiling_"):
            continue  # welded structural beam joints
        # long routed pipes/cables have meaningless AABBs; skip them here
        if any(t in ni for t in routed_tokens) or any(t in nj for t in routed_tokens):
            continue
        ox = min(mxi[0], mxj[0]) - max(mni[0], mnj[0])
        oy = min(mxi[1], mxj[1]) - max(mni[1], mnj[1])
        oz = min(mxi[2], mxj[2]) - max(mni[2], mnj[2])
        if ox > 0 and oy > 0 and oz > 0:
            iv = ox * oy * oz
            if iv > 0.02 and iv > 0.30 * min(vi, vj):
                intersections.append((ni, nj, round(iv, 3)))
add("major_intersections", "PASS" if len(intersections) < 12 else "WARN",
    f"{len(intersections)} large AABB overlaps between different assemblies",
    severity="warning")
metrics["intersections"] = intersections[:25]

# ---------------------------------------------------------------- camera & lights
lights = [o for o in scene.objects if o.type == "LIGHT"]
cameras = [o for o in scene.objects if o.type == "CAMERA"]
metrics["lights"] = len(lights)
metrics["cameras"] = len(cameras)
add("lights_present", "PASS" if len(lights) >= 8 else "FAIL",
    f"{len(lights)} lights")
add("cameras_present", "PASS" if len(cameras) >= 3 else "FAIL",
    f"{len(cameras)} cameras")

hero = bpy.data.objects.get("CAM_Hero")
add("hero_camera_active", "PASS" if hero is not None and scene.camera == hero else "FAIL",
    f"scene.camera = {scene.camera.name if scene.camera else None}")

framing = {}
if hero is not None:
    anchors = {
        "casting_station": (-4.55, 2.65, 1.20),
        "rolling_mill": (2.00, 2.60, 1.10),
        "metallographic_microscope": (-4.05, -1.28, 1.40),
        "specimen_preparation": (5.55, 0.20, 1.10),
        "characterization": (4.35, -2.80, 1.00),
    }
    for label, p in anchors.items():
        co = world_to_camera_view(scene, hero, Vector(p))
        inframe = (0.0 <= co.x <= 1.0 and 0.0 <= co.y <= 1.0 and co.z > 0)
        framing[label] = {"ndc": [round(co.x, 3), round(co.y, 3)],
                          "depth": round(co.z, 3), "in_frame": bool(inframe)}
    metrics["hero_framing"] = framing
    key_ok = all(framing[k]["in_frame"] for k in
                 ("casting_station", "rolling_mill", "metallographic_microscope"))
    add("hero_frames_key_equipment", "PASS" if key_ok else "FAIL",
        f"casting/rolling/microscope in frame = {key_ok}")

# ------------------------------------------------------------------ output files
def image_stats(path):
    if not path.exists():
        return None
    img = bpy.data.images.load(str(path), check_existing=False)
    try:
        w, h = img.size
        arr = np.empty(w * h * 4, dtype=np.float32)
        img.pixels.foreach_get(arr)
        arr = arr.reshape(h, w, 4)[:, :, :3]
        return {
            "width": int(w), "height": int(h),
            "mean": round(float(arr.mean()), 4),
            "std": round(float(arr.std()), 4),
            "dark_fraction": round(float((arr.max(axis=2) < 0.02).mean()), 4),
            "bytes": path.stat().st_size,
        }
    finally:
        bpy.data.images.remove(img)


blend_path = HERE / f"{PROJECT}.blend"
preview_path = HERE / "preview.png"
final_path = HERE / "final_render.png"
timings_path = HERE / "build_timings.json"

add("file_blend", "PASS" if blend_path.exists() and blend_path.stat().st_size > 10000 else "FAIL",
    f"{blend_path.name} {blend_path.stat().st_size if blend_path.exists() else 0} bytes")
add("file_build_timings", "PASS" if timings_path.exists() else "WARN",
    timings_path.name, severity="warning")

preview_stats = image_stats(preview_path)
if preview_stats:
    ok = preview_stats["mean"] > 0.03 and preview_stats["std"] > 0.02
    add("preview_render", "PASS" if ok else "FAIL",
        f"{preview_stats['width']}x{preview_stats['height']} mean={preview_stats['mean']} "
        f"std={preview_stats['std']} dark={preview_stats['dark_fraction']}")
    metrics["preview"] = preview_stats
else:
    add("preview_render", "FAIL", "preview.png missing")

final_stats = image_stats(final_path)
if final_stats:
    ok = final_stats["mean"] > 0.03 and final_stats["std"] > 0.02
    add("final_render", "PASS" if ok else "FAIL",
        f"{final_stats['width']}x{final_stats['height']} mean={final_stats['mean']} "
        f"std={final_stats['std']} dark={final_stats['dark_fraction']}")
    metrics["final"] = final_stats
else:
    add("final_render", "NOT_TESTED", "final_render.png not produced yet", severity="info")

# ----------------------------------------------------------------------- summary
n_pass = sum(1 for c in checks if c["status"] == "PASS")
n_fail = sum(1 for c in checks if c["status"] == "FAIL")
n_warn = sum(1 for c in checks if c["status"] == "WARN")
n_nt = sum(1 for c in checks if c["status"] == "NOT_TESTED")
overall = "FAIL" if n_fail else ("PASS_WITH_WARNINGS" if n_warn else "PASS")

report = {
    "project": PROJECT,
    "blender_version": bpy.app.version_string,
    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    "overall_status": overall,
    "summary": {"PASS": n_pass, "FAIL": n_fail, "WARN": n_warn, "NOT_TESTED": n_nt},
    "checks": checks,
    "metrics": metrics,
    "warnings": warnings,
    "elapsed_seconds": round(time.perf_counter() - T0, 3),
}

with open(HERE / "quality_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)

# ------------------------------------------------------------------- markdown
lines = []
lines.append(f"# {PROJECT} — Validation Report\n")
lines.append(f"- **Blender**: {report['blender_version']}")
lines.append(f"- **Timestamp**: {report['timestamp']}")
lines.append(f"- **Overall**: **{overall}**")
s = report["summary"]
lines.append(f"- **Checks**: {s['PASS']} PASS · {s['FAIL']} FAIL · "
             f"{s['WARN']} WARN · {s['NOT_TESTED']} NOT TESTED\n")

lines.append("## Check results\n")
lines.append("| Check | Status | Detail |")
lines.append("|---|---|---|")
for c in checks:
    detail = str(c["detail"]).replace("|", "/")
    lines.append(f"| {c['check']} | **{c['status']}** | {detail} |")

lines.append("\n## Scene metrics\n")
lines.append(f"- Objects by type: `{json.dumps(by_type)}`")
lines.append(f"- Materials: {len(mat_names)}")
lines.append(f"- Zone prefix counts: `{json.dumps(prefix_counts)}`")
if "hero_framing" in metrics:
    lines.append("\n### Hero framing (NDC)\n")
    lines.append("| Anchor | NDC x | NDC y | depth | in frame |")
    lines.append("|---|---|---|---|---|")
    for k, v in metrics["hero_framing"].items():
        lines.append(f"| {k} | {v['ndc'][0]} | {v['ndc'][1]} | {v['depth']} | {v['in_frame']} |")
if preview_stats:
    lines.append(f"\n### Preview image\n`{json.dumps(preview_stats)}`")
if final_stats:
    lines.append(f"\n### Final image\n`{json.dumps(final_stats)}`")

if warnings:
    lines.append("\n## Warnings\n")
    for w in warnings:
        lines.append(f"- {w}")

lines.append(f"\n_Validation elapsed: {report['elapsed_seconds']} s_\n")

with open(HERE / "quality_report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("VALIDATION_SUMMARY " + json.dumps({
    "overall": overall, "summary": report["summary"],
    "elapsed": report["elapsed_seconds"],
}))
