"""Debug render aimed at the pale dome seen in the overview."""

import bpy
from mathutils import Vector

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 12
scene.cycles.use_denoising = True
scene.render.resolution_x = 800
scene.render.resolution_y = 450
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"

cam_data = bpy.data.cameras.new("CAM_Debug")
cam_data.lens = 40.0
cam_obj = bpy.data.objects.new("CAM_Debug", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj


def aim(obj, target):
    loc = Vector(obj.location)
    d = Vector(target) - loc
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


cam_obj.location = (-3.60, -1.20, 3.30)
aim(cam_obj, (-6.00, -1.20, 2.90))
scene.render.filepath = str(bpy.path.abspath("//details_v2/DEBUG_dome.png"))
bpy.ops.render.render(write_still=True)
print("RENDERED DEBUG_dome", scene.render.filepath)
