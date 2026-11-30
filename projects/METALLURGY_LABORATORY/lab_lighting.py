"""Lighting rig and presentation cameras."""

import math
import bpy
from lab_lib import ensure_collection, add_area_light, add_spot, aim_camera


def build_lighting(M, lighting, cameras):
    # ------------------------------------------------------------- world
    scene = bpy.context.scene
    world = bpy.data.worlds.get("METALLURGY_World")
    if world is None:
        world = bpy.data.worlds.new("METALLURGY_World")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    for node in list(nt.nodes):
        nt.nodes.remove(node)
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.location = (0, 0)
    bg.inputs["Color"].default_value = (0.035, 0.045, 0.060, 1.0)
    bg.inputs["Strength"].default_value = 0.30
    out = nt.nodes.new("ShaderNodeOutputWorld")
    out.location = (220, 0)
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # --------------------------------------------------- ceiling fixtures
    for i, x in enumerate((-3.0, 3.0)):
        for j, y in enumerate((-2.5, 0.0, 2.5)):
            add_area_light(f"LIGHT_Ceiling_{i+1}{j+1}", (x, y, 4.00), (x, y, 0.0),
                           120.0, 1.35, (1.0, 0.955, 0.895), lighting, size_y=0.12)
    # dominant front-left key (reads as the main daylight direction)
    add_area_light("LIGHT_Front_Fill", (-4.2, -7.2, 3.6), (0.0, 0.6, 1.20),
                   430.0, 4.0, (1.0, 0.95, 0.88), lighting, size_y=3.0)
    add_area_light("LIGHT_Right_Fill", (7.4, -2.0, 3.0), (2.6, 0.2, 1.10),
                   120.0, 3.0, (0.90, 0.94, 1.0), lighting, size_y=2.0)
    # daylight through the two window openings
    add_area_light("LIGHT_Window_Rear", (2.5, 5.55, 2.45), (2.5, 0.0, 1.30),
                   300.0, 2.5, (0.80, 0.88, 1.0), lighting, size_y=2.0)
    add_area_light("LIGHT_Window_Right", (7.35, -2.5, 2.45), (3.0, -2.5, 1.20),
                   200.0, 2.2, (0.82, 0.89, 1.0), lighting, size_y=1.8)
    # rear rim
    add_area_light("LIGHT_Rear_Rim", (0.0, 3.9, 3.7), (0.0, 0.0, 1.15),
                   130.0, 3.0, (0.95, 0.97, 1.0), lighting, size_y=1.0)

    # ------------------------------------------------------- task lighting
    add_spot("LIGHT_Task_Casting", (-3.8, 1.1, 3.35), (-3.8, 2.6, 1.10),
             240.0, 42.0, (1.0, 0.93, 0.84), lighting, blend=0.45)
    add_spot("LIGHT_Task_Rolling", (2.0, 1.0, 3.35), (2.0, 2.6, 1.05),
             230.0, 44.0, (1.0, 0.95, 0.88), lighting, blend=0.45)
    add_spot("LIGHT_Task_Microscope", (-3.9, -2.6, 3.10), (-3.9, -1.3, 1.15),
             150.0, 36.0, (1.0, 0.97, 0.92), lighting, blend=0.5)
    add_spot("LIGHT_Task_Prep", (5.3, -0.2, 3.20), (5.5, 0.2, 1.10),
             150.0, 40.0, (1.0, 0.96, 0.90), lighting, blend=0.5)
    add_spot("LIGHT_Task_Characterization", (4.3, -3.4, 3.15), (4.3, -2.8, 1.05),
             150.0, 40.0, (1.0, 0.96, 0.90), lighting, blend=0.5)
    add_area_light("LIGHT_Bench_A", (0.35, 3.55, 2.02), (0.35, 4.0, 0.90),
                   55.0, 0.9, (1.0, 0.97, 0.92), lighting, size_y=0.08)

    # ------------------------------------------------------------- cameras
    def make_camera(name, location, target, lens, clip_start=0.1, clip_end=100.0, sensor=36.0):
        data = bpy.data.cameras.new(name)
        data.lens = lens
        data.sensor_width = sensor
        data.clip_start = clip_start
        data.clip_end = clip_end
        obj = bpy.data.objects.new(name, data)
        obj.location = location
        cameras.objects.link(obj)
        aim_camera(obj, target)
        return obj

    hero = make_camera("CAM_Hero", (-4.80, -10.60, 3.60), (0.25, 0.60, 1.22), 29.0)
    make_camera("CAM_Overview", (0.0, -11.0, 6.4), (0.0, 0.6, 1.05), 34.0)
    make_camera("CAM_Casting", (-2.30, -1.10, 2.30), (-3.85, 2.55, 1.10), 50.0)
    make_camera("CAM_RollingMill", (2.00, -2.20, 2.05), (2.05, 2.55, 1.05), 55.0)
    make_camera("CAM_Microscope", (-2.85, -3.30, 1.72), (-3.95, -1.25, 1.25), 65.0)
    make_camera("CAM_RightAisle", (6.40, -8.20, 3.10), (1.20, 0.20, 1.15), 32.0)

    bpy.context.scene.camera = hero
    return hero
