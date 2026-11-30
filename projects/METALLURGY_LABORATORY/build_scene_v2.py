"""METALLURGY_LABORATORY v2 — deterministic Blender 5.3 scene build.

Route B: Rust controller + Blender embedded Python (bpy).
Run:
    blender --background --factory-startup --disable-autoexec --python-exit-code 1 \
        --python build_scene_v2.py -- --output-dir <project-dir>
"""

import bpy
import json
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import lab_lib as L
import lab2_materials as LM2
import lab2_architecture as ARCH2
import lab2_vim as VIM2
import lab2_rolling as ROLL2
import lab2_char as CHAR2
import lab2_prep as PREP2
import lab2_lounge as LOUNGE2
import lab2_furniture as FURN2
import lab2_infrastructure as INFRA2
import lab2_lighting as LIGHT2


def parse_args():
    argv = sys.argv
    args = argv[argv.index("--") + 1:] if "--" in argv else []
    output_dir = HERE
    for i, arg in enumerate(args):
        if arg == "--output-dir" and i + 1 < len(args):
            output_dir = Path(args[i + 1])
    return output_dir.resolve()


def set_units(scene):
    us = scene.unit_settings
    us.system = "METRIC"
    us.scale_length = 1.0
    try:
        us.length_unit = "METERS"
    except Exception:
        pass
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = 1


def configure_render(scene, out_dir):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 64
    scene.cycles.use_denoising = True
    try:
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 4
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.volume_bounces = 0
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False

    r = scene.render
    r.resolution_x = 1920
    r.resolution_y = 1080
    r.resolution_percentage = 100
    r.film_transparent = False
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.color_depth = "8"
    r.filepath = str(out_dir / "final_render_v2.png")

    vs = scene.view_settings
    try:
        vs.view_transform = "AgX"
        vs.look = "AgX - Punchy"
    except Exception:
        try:
            vs.view_transform = "AgX"
            vs.look = "AgX - Medium High Contrast"
        except Exception:
            try:
                vs.view_transform = "Filmic"
            except Exception:
                pass
    vs.exposure = 0.0
    vs.gamma = 1.0


def build_collections(scene):
    root = L.ensure_collection("METALLURGY_LABORATORY_V2")
    names = [
        ("arch", "01_ARCHITECTURE"),
        ("vim", "02_VACUUM_MELTING"),
        ("rolling", "03_HOT_ROLLING_MILL"),
        ("char", "04_CHARACTERIZATION"),
        ("prep", "05_SPECIMEN_PREPARATION"),
        ("furniture", "06_ANALYSIS_AND_WORKBENCH"),
        ("lounge", "07_REST_AND_THINK_ROOM"),
        ("safety", "08_SAFETY_AND_INFRASTRUCTURE"),
        ("electrical", "09_ELECTRICAL_AND_UTILITIES"),
        ("labels", "10_SIGNAGE"),
        ("lighting", "11_LIGHTING"),
    ]
    C = {"root": root}
    for key, name in names:
        C[key] = L.ensure_collection(name, root)
    C["cameras"] = L.ensure_collection("CAMERAS", C["lighting"])
    return C


def count_scene(scene):
    counts = {"MESH": 0, "FONT": 0, "CURVE": 0, "LIGHT": 0, "CAMERA": 0, "EMPTY": 0}
    for obj in scene.objects:
        counts[obj.type] = counts.get(obj.type, 0) + 1
    counts["TOTAL_OBJECTS"] = len(scene.objects)
    counts["COLLECTIONS"] = len(bpy.data.collections)
    counts["MATERIALS"] = len(bpy.data.materials)
    counts["LIGHTS"] = counts.get("LIGHT", 0)
    return counts


def main():
    out_dir = parse_args()
    out_dir.mkdir(parents=True, exist_ok=True)

    timings = {"phases": {}}
    t_all = time.perf_counter()

    def phase(name, fn):
        t0 = time.perf_counter()
        fn()
        timings["phases"][name] = round(time.perf_counter() - t0, 3)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "METALLURGY_LABORATORY_V2"
    set_units(scene)

    M = LM2.build_materials()
    C = build_collections(scene)

    phase("architecture", lambda: ARCH2.build_architecture(M, C["arch"]))
    phase("vacuum_melting", lambda: VIM2.build_vim(M, C["vim"]))
    phase("hot_rolling", lambda: ROLL2.build_rolling(M, C["rolling"]))
    phase("characterization", lambda: CHAR2.build_characterization(M, C["char"]))
    phase("specimen_preparation", lambda: PREP2.build_prep(M, C["prep"]))
    phase("analysis_furniture", lambda: FURN2.build_furniture(M, C["furniture"]))
    phase("rest_room", lambda: LOUNGE2.build_lounge(M, C["lounge"]))
    phase("infrastructure",
          lambda: INFRA2.build_infrastructure(M, C["safety"], C["electrical"], C["labels"]))
    phase("lighting_cameras", lambda: LIGHT2.build_lighting(M, C["lighting"], C["cameras"]))

    configure_render(scene, out_dir)
    bpy.context.view_layer.update()

    counts = count_scene(scene)
    timings["counts"] = counts
    timings["blender_version"] = bpy.app.version_string

    t0 = time.perf_counter()
    blend_path = out_dir / "METALLURGY_LABORATORY_v2.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    timings["phases"]["save_blend"] = round(time.perf_counter() - t0, 3)

    preview_path = out_dir / "preview_v2.png"
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540
    scene.render.resolution_percentage = 100
    scene.cycles.samples = 24
    scene.render.filepath = str(preview_path)
    t0 = time.perf_counter()
    bpy.ops.render.render(write_still=True)
    timings["phases"]["preview_render"] = round(time.perf_counter() - t0, 3)

    timings["total_seconds"] = round(time.perf_counter() - t_all, 3)
    timings["preview"] = str(preview_path)
    timings["blend"] = str(blend_path)

    with open(out_dir / "build_timings_v2.json", "w", encoding="utf-8") as f:
        json.dump(timings, f, indent=2)

    print("BUILD_SUMMARY " + json.dumps({
        "blend": str(blend_path),
        "preview": str(preview_path),
        "counts": counts,
        "timings": timings["phases"],
        "total_seconds": timings["total_seconds"],
    }))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
