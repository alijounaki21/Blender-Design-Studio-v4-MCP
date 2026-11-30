"""Lighting rig and presentation cameras for the v2 laboratory."""

import math
import bpy
from lab_lib import ensure_collection, box, add_area_light, add_spot, aim_camera


def _add_rear_fixtures(M, lighting):
    """Second and third rows of ceiling fixtures over the rear half of the hall."""
    for i, x in enumerate((-6.2, -2.2, 1.8)):
        for j, y in enumerate((2.30, 4.60)):
            box(f"LIGHT_Fixture_{i+1}{j+1}_Housing", 1.80, 0.22, 0.08, x, y, 4.30,
                M["steel_galv"], lighting, bevel=0.004)
            box(f"LIGHT_Fixture_{i+1}{j+1}_Diffuser", 1.68, 0.14, 0.012, x, y, 4.255,
                M["ceiling_light"], lighting)


def _point(name, location, energy, color, col, radius=0.10):
    data = bpy.data.lights.new(name, type="POINT")
    data.energy = energy
    data.color = color
    data.shadow_soft_size = radius
    obj = bpy.data.objects.new(name, data)
    obj.location = location
    col.objects.link(obj)
    return obj


def build_lighting(M, lighting, cameras):
    # ------------------------------------------------------------------ world
    scene = bpy.context.scene
    world = bpy.data.worlds.get("METALLURGY_World_V2")
    if world is None:
        world = bpy.data.worlds.new("METALLURGY_World_V2")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    for node in list(nt.nodes):
        nt.nodes.remove(node)
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.location = (0, 0)
    bg.inputs["Color"].default_value = (0.030, 0.040, 0.055, 1.0)
    bg.inputs["Strength"].default_value = 0.30
    out = nt.nodes.new("ShaderNodeOutputWorld")
    out.location = (220, 0)
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # ------------------------------------------------ ceiling fixtures (rear)
    _add_rear_fixtures(M, lighting)

    # ------------------------------------------------------- ambient fixtures
    for i, x in enumerate((-6.2, -2.2, 1.8, 5.8)):
        for j, y in enumerate((-3.6, -0.9)):
            add_area_light(f"LIGHT_Ceiling_{i+1}{j+1}", (x, y, 4.22), (x, y, 0.0),
                           92.0, 1.55, (1.0, 0.955, 0.895), lighting, size_y=0.12)
    for i, x in enumerate((-6.2, -2.2, 1.8)):
        for j, y in enumerate((2.30, 4.60)):
            add_area_light(f"LIGHT_Ceiling_R{i+1}{j+1}", (x, y, 4.22), (x, y, 0.0),
                           86.0, 1.55, (1.0, 0.955, 0.895), lighting, size_y=0.12)
    for i, x in enumerate((5.6, 7.6)):
        for j, y in enumerate((3.6, 4.9)):
            add_area_light(f"LIGHT_Ceiling_Warm_{i+1}{j+1}", (x, y, 4.22), (x, y, 0.0),
                           56.0, 0.95, (1.0, 0.84, 0.66), lighting, size_y=0.11)

    # --------------------------------------------------------- broad key/fill
    add_area_light("LIGHT_Front_Key", (-5.2, -9.8, 4.30), (0.2, 1.0, 1.20),
                   430.0, 6.0, (1.0, 0.95, 0.88), lighting, size_y=4.0)
    add_area_light("LIGHT_Fill_Left", (-8.40, -4.60, 2.20), (-6.60, -0.40, 1.10),
                   90.0, 2.20, (0.90, 0.94, 1.0), lighting, size_y=2.0)
    add_area_light("LIGHT_Right_Fill", (8.20, -6.20, 3.40), (2.40, 0.20, 1.10),
                   125.0, 3.0, (0.88, 0.93, 1.0), lighting, size_y=2.2)
    add_area_light("LIGHT_Rear_Rim", (0.0, 4.40, 4.10), (0.0, 0.0, 1.15),
                   145.0, 4.0, (0.95, 0.97, 1.0), lighting, size_y=1.0)

    # ------------------------------------------------------ daylight openings
    add_area_light("LIGHT_Window_Rear_Center", (1.25, 5.30, 2.45), (1.25, 0.0, 1.30),
                   175.0, 2.60, (0.80, 0.88, 1.0), lighting, size_y=1.60)
    add_area_light("LIGHT_Window_Rear_Lounge", (6.25, 5.30, 2.25), (6.25, 1.20, 1.10),
                   78.0, 2.40, (0.88, 0.91, 1.0), lighting, size_y=1.50)
    add_area_light("LIGHT_Window_Right", (8.50, -2.40, 2.45), (3.20, -2.40, 1.20),
                   155.0, 2.20, (0.82, 0.89, 1.0), lighting, size_y=1.80)

    # --------------------------------------------------------- task lighting
    add_spot("LIGHT_Task_VIM", (-6.85, 2.30, 3.35), (-6.85, 3.62, 1.35),
             205.0, 46.0, (1.0, 0.94, 0.86), lighting, blend=0.45)
    add_spot("LIGHT_Task_Rolling", (-5.05, -2.35, 3.35), (-5.05, -3.45, 0.95),
             225.0, 48.0, (1.0, 0.95, 0.88), lighting, blend=0.45)
    add_spot("LIGHT_Task_TEM", (-1.70, 2.95, 3.25), (-1.70, 4.30, 1.40),
             135.0, 40.0, (1.0, 0.96, 0.91), lighting, blend=0.5)
    add_spot("LIGHT_Task_XRD", (1.48, 1.55, 3.25), (1.48, 2.90, 1.50),
             135.0, 40.0, (1.0, 0.96, 0.91), lighting, blend=0.5)
    add_spot("LIGHT_Task_Prep", (2.35, -3.35, 3.25), (2.35, -2.90, 0.95),
             165.0, 46.0, (1.0, 0.96, 0.90), lighting, blend=0.5)
    add_spot("LIGHT_Task_Micro", (6.15, 0.05, 3.05), (6.15, 1.15, 1.00),
             105.0, 38.0, (1.0, 0.97, 0.92), lighting, blend=0.5)
    add_spot("LIGHT_Task_Analysis", (7.55, -3.05, 3.10), (8.30, -3.05, 0.95),
             115.0, 40.0, (1.0, 0.96, 0.91), lighting, blend=0.5)
    add_area_light("LIGHT_Task_Island", (6.35, -2.55, 2.35), (6.35, -2.85, 0.95),
                   40.0, 1.0, (1.0, 0.97, 0.92), lighting, size_y=0.08)
    # small lamp inside the XRD cabinet so the goniometer reads through the glass
    add_area_light("LIGHT_XRD_Interior", (1.48, 2.98, 2.02), (1.48, 2.98, 1.15),
                   26.0, 0.55, (1.0, 0.96, 0.90), lighting, size_y=0.10)
    # corner fill so the rolling bay's left wall does not fall to black
    _point("LIGHT_Corner_Fill", (-8.30, -4.60, 3.55), 110.0, (1.0, 0.96, 0.90), lighting,
           radius=0.45)

    # --------------------------------------------------------- lounge warmth
    for i, dx in enumerate((-0.42, 0.0, 0.42)):
        add_area_light(f"LIGHT_Lounge_Pendant_{i+1}", (6.58 + dx, 4.62, 2.70),
                       (6.58 + dx, 4.62, 0.40), 46.0, 0.16, (1.0, 0.72, 0.44),
                       lighting, size_y=0.16)
    add_area_light("LIGHT_Lounge_FloorLamp", (8.40, 3.30, 1.44), (8.40, 3.30, 0.0),
                   34.0, 0.30, (1.0, 0.70, 0.42), lighting, size_y=0.30)
    add_spot("LIGHT_Lounge_Desk", (5.02, 4.60, 2.60), (5.02, 4.92, 0.80),
             55.0, 34.0, (1.0, 0.82, 0.62), lighting, blend=0.6)

    # ------------------------------------------------------------ process glow
    _point("LIGHT_Glow_VIM_Melt", (-6.85, 3.02, 1.32), 30.0, (1.0, 0.36, 0.08), lighting,
           radius=0.12)
    _point("LIGHT_Glow_VIM_Pour", (-6.85, 3.90, 0.80), 12.0, (1.0, 0.34, 0.06), lighting,
           radius=0.10)
    _point("LIGHT_Glow_Furnace", (-7.30, -3.45, 0.95), 35.0, (1.0, 0.38, 0.07), lighting,
           radius=0.22)
    _point("LIGHT_Glow_Strip", (-3.60, -3.45, 0.95), 14.0, (1.0, 0.42, 0.10), lighting,
           radius=0.30)

    # ------------------------------------------------------------- cameras
    def make_camera(name, location, target, lens, clip_start=0.1, clip_end=200.0, sensor=36.0):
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

    hero = make_camera("CAM_Hero", (-3.60, -18.40, 4.35), (0.30, 1.00, 1.25), 26.0)
    make_camera("CAM_Overview", (0.0, -17.60, 8.40), (0.0, 1.00, 0.90), 30.0)
    make_camera("CAM_VIM", (-4.90, -1.20, 2.60), (-6.85, 3.62, 1.38), 50.0)
    make_camera("CAM_RollingMill", (2.20, -4.40, 2.20), (-5.05, -3.25, 1.00), 38.0)
    make_camera("CAM_TEM", (0.85, 1.15, 2.20), (-1.70, 4.32, 1.55), 50.0)
    make_camera("CAM_XRD", (3.95, -1.55, 2.25), (1.48, 2.88, 1.55), 46.0)
    make_camera("CAM_Prep", (2.35, -5.35, 2.25), (2.35, -2.95, 1.05), 30.0)
    make_camera("CAM_Lounge", (5.15, 2.70, 1.72), (6.55, 4.45, 0.98), 20.0)
    make_camera("CAM_Microscope", (4.55, -0.55, 1.70), (5.95, 1.10, 1.30), 52.0)

    bpy.context.scene.camera = hero
    return hero
