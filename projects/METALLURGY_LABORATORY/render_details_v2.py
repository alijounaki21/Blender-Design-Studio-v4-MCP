"""Render the v2 detail cameras (plus a top-down diagnostic) for visual QA."""

import bpy
import math
from pathlib import Path
from mathutils import Vector

HERE = Path(__file__).resolve().parent
OUT = HERE / "details_v2"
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

# temporary top-down camera for layout diagnosis
cam_data = bpy.data.cameras.new("CAM_TopDiag")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 19.5
cam_data.clip_start = 0.1
cam_data.clip_end = 100.0
cam_obj = bpy.data.objects.new("CAM_TopDiag", cam_data)
scene.collection.objects.link(cam_obj)
cam_obj.location = (0.0, 0.0, 16.0)
cam_obj.rotation_euler = (0.0, 0.0, 0.0)

cams = ["CAM_VIM", "CAM_RollingMill", "CAM_TEM", "CAM_XRD",
        "CAM_Prep", "CAM_Lounge", "CAM_Microscope"]

for name in cams:
    cam = bpy.data.objects.get(name)
    if cam is None:
        print("MISSING_CAMERA", name)
        continue
    scene.camera = cam
    scene.render.filepath = str(OUT / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, scene.render.filepath)

# overhead views with the ceiling and services stripped away
hidden = []
for obj in scene.objects:
    n = obj.name
    if n.startswith(("Ceiling_", "HVAC_", "Sprinkler_", "LIGHT_Fixture", "E_Tray", "E_Sign",
                     "E_Drop", "E_Air", "E_Hose")):
        if not obj.hide_render:
            hidden.append(obj)
            obj.hide_render = True

cam = bpy.data.objects.get("CAM_Overview")
if cam is not None:
    scene.camera = cam
    scene.render.filepath = str(OUT / "CAM_Overview.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED CAM_Overview", scene.render.filepath)

cam_obj.location = (0.0, 0.0, 4.50)
scene.camera = cam_obj
scene.render.filepath = str(OUT / "CAM_TopDiag.png")
bpy.ops.render.render(write_still=True)
print("RENDERED CAM_TopDiag", scene.render.filepath)
for obj in hidden:
    obj.hide_render = False

print("DETAIL_RENDER_DONE")
