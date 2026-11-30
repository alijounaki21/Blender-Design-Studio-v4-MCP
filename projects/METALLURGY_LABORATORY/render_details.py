"""Render each detail camera at low resolution for visual QA of every zone."""

import bpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "details"
OUT.mkdir(parents=True, exist_ok=True)

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 16
scene.cycles.use_denoising = True
scene.render.resolution_x = 720
scene.render.resolution_y = 405
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"

cams = ["CAM_Casting", "CAM_RollingMill", "CAM_Microscope",
        "CAM_RightAisle", "CAM_Overview"]

for name in cams:
    cam = bpy.data.objects.get(name)
    if cam is None:
        print("MISSING_CAMERA", name)
        continue
    scene.camera = cam
    scene.render.filepath = str(OUT / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, scene.render.filepath)

print("DETAIL_RENDER_DONE")
