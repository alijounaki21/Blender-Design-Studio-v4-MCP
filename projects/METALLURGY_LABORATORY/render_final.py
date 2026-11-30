"""Render the final hero image from the saved project at full quality."""

import bpy
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
scene = bpy.context.scene

scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 64
scene.cycles.use_denoising = True
try:
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.image_settings.color_depth = "8"
scene.render.film_transparent = False

hero = bpy.data.objects.get("CAM_Hero")
if hero is not None:
    scene.camera = hero

out = HERE / "final_render.png"
scene.render.filepath = str(out)

t0 = time.perf_counter()
bpy.ops.render.render(write_still=True)
elapsed = round(time.perf_counter() - t0, 3)

# record the final render timing alongside the build timings
timings_path = HERE / "build_timings.json"
try:
    with open(timings_path, "r", encoding="utf-8") as f:
        timings = json.load(f)
except Exception:
    timings = {"phases": {}}
timings.setdefault("phases", {})["final_render"] = elapsed
timings["final_render_seconds"] = elapsed
timings["final_render"] = str(out)
with open(timings_path, "w", encoding="utf-8") as f:
    json.dump(timings, f, indent=2)

print("FINAL_RENDER_DONE " + json.dumps({
    "path": str(out),
    "seconds": elapsed,
    "samples": scene.cycles.samples,
    "resolution": [scene.render.resolution_x, scene.render.resolution_y],
    "camera": scene.camera.name if scene.camera else None,
}))
