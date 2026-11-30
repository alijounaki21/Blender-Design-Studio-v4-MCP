"""Architectural shell: floor, walls with real window openings, doors, ceiling services."""

import math
from lab_lib import (
    ensure_collection, box, cyl, torus, text, bolt_row, pipe_run, cable_run,
    grille, orient,
)

ROOM_X = 12.0
ROOM_Y = 9.0
ROOM_Z = 4.2


def build_architecture(M, arch):
    floor = ensure_collection("ARCH_Floor", arch)
    walls = ensure_collection("ARCH_Walls", arch)
    ceil = ensure_collection("ARCH_Ceiling", arch)
    win = ensure_collection("ARCH_Windows_Doors", arch)
    deco = ensure_collection("ARCH_Wall_Details", arch)

    # ---------------------------------------------------------------- floor
    box("Floor_Structural_Slab", 12.4, 9.4, 0.20, 0.0, 0.0, -0.10, M["floor_concrete"], floor)
    box("Floor_Epoxy_Finish", 12.0, 9.0, 0.012, 0.0, 0.0, 0.006, M["floor_epoxy"], floor)
    for i, x in enumerate((-3.0, 0.0, 3.0)):
        box(f"Floor_Expansion_Joint_X{i+1}", 0.018, 9.0, 0.004, x, 0.0, 0.013, M["floor_joint"], floor)
    for i, y in enumerate((-1.5, 1.5)):
        box(f"Floor_Expansion_Joint_Y{i+1}", 12.0, 0.018, 0.004, 0.0, y, 0.013, M["floor_joint"], floor)

    # painted safety walkways around the two heavy machines
    def zone_line(prefix, cx, cy, sx, sy, z=0.016):
        w = 0.06
        box(f"{prefix}_Line_Front", sx, w, 0.004, cx, cy - sy / 2, z, M["safety_yellow"], floor)
        box(f"{prefix}_Line_Back", sx, w, 0.004, cx, cy + sy / 2, z, M["safety_yellow"], floor)
        box(f"{prefix}_Line_Left", w, sy, 0.004, cx - sx / 2, cy, z, M["safety_yellow"], floor)
        box(f"{prefix}_Line_Right", w, sy, 0.004, cx + sx / 2, cy, z, M["safety_yellow"], floor)

    zone_line("Floor_ZoneA", -3.8, 2.6, 3.9, 3.3)
    zone_line("Floor_ZoneB", 2.0, 2.6, 3.7, 3.1)

    # floor zone captions
    floor_labels = [
        ("ZONE A  ·  CASTING", -3.8, 0.85, 0.13),
        ("ZONE B  ·  ROLLING MILL", 2.0, 0.85, 0.13),
        ("ZONE C  ·  MICROSCOPY", -3.6, -2.55, 0.12),
        ("ZONE D  ·  SPECIMEN PREP", 4.15, 0.95, 0.11),
        ("ZONE E  ·  CHARACTERIZATION", 3.2, -4.15, 0.11),
    ]
    for i, (body, x, y, size) in enumerate(floor_labels):
        text(f"Floor_Label_{i+1}", body, size, x, y, 0.022, M["label_black"], floor,
             normal=(0, 0, 1), up=(0, 1, 0))

    # ---------------------------------------------------------------- walls
    # rear wall (y = 4.6) with a window opening x 1.0..4.0, z 1.4..3.4
    box("Wall_Rear_Left", 7.1, 0.20, 4.2, -2.55, 4.60, 2.1, M["wall"], walls)
    box("Wall_Rear_Right", 2.1, 0.20, 4.2, 5.05, 4.60, 2.1, M["wall"], walls)
    box("Wall_Rear_Below_Window", 3.0, 0.20, 1.4, 2.50, 4.60, 0.70, M["wall"], walls)
    box("Wall_Rear_Above_Window", 3.0, 0.20, 0.8, 2.50, 4.60, 3.80, M["wall"], walls)

    # right wall (x = 6.1) with a window opening y -3.5..-1.5, z 1.4..3.4
    box("Wall_Right_Front", 0.20, 1.1, 4.2, 6.10, -4.05, 2.1, M["wall"], walls)
    box("Wall_Right_Back", 0.20, 6.1, 4.2, 6.10, 1.55, 2.1, M["wall"], walls)
    box("Wall_Right_Below_Window", 0.20, 2.0, 1.4, 6.10, -2.50, 0.70, M["wall"], walls)
    box("Wall_Right_Above_Window", 0.20, 2.0, 0.8, 6.10, -2.50, 3.80, M["wall"], walls)

    # left wall only rear return, deliberate cutaway at the front
    box("Wall_Left_Rear_Return", 0.20, 1.9, 4.2, -6.10, 3.65, 2.1, M["wall"], walls)
    box("Column_Left_Cutaway", 0.30, 0.30, 4.2, -5.85, 2.70, 2.1, M["steel_painted"], walls)
    box("Column_Left_Base", 0.42, 0.42, 0.04, -5.85, 2.70, 0.02, M["steel_dark"], walls)

    # baseboards
    box("Baseboard_Rear", 12.0, 0.03, 0.16, 0.0, 4.485, 0.08, M["trim"], walls)
    box("Baseboard_Right", 0.03, 9.0, 0.16, 5.985, 0.0, 0.08, M["trim"], walls)
    box("Baseboard_Left_Return", 0.03, 1.8, 0.16, -5.985, 3.65, 0.08, M["trim"], walls)

    # accent stripe
    box("Accent_Rear", 12.0, 0.018, 0.12, 0.0, 4.492, 1.16, M["wall_accent"], walls)
    box("Accent_Right", 0.018, 9.0, 0.12, 5.992, 0.0, 1.16, M["wall_accent"], walls)
    box("Accent_Left_Return", 0.018, 1.8, 0.12, -5.992, 3.65, 1.16, M["wall_accent"], walls)

    # panel seams
    for i, x in enumerate((-5.4, -3.9, -2.4, -0.9, 0.6, 4.6, 5.4)):
        box(f"Wall_Rear_Seam_{i+1}", 0.012, 0.006, 3.6, x, 4.492, 2.05, M["trim"], walls)
    for i, y in enumerate((-4.25, -1.0, 0.5, 2.0, 3.4)):
        box(f"Wall_Right_Seam_{i+1}", 0.006, 0.012, 3.6, 5.992, y, 2.05, M["trim"], walls)

    # ---------------------------------------------------------- windows
    # rear window frame
    box("Window_Rear_Sill", 3.20, 0.16, 0.09, 2.50, 4.48, 1.42, M["aluminum_dark"], win, bevel=0.005)
    box("Window_Rear_Head", 3.20, 0.16, 0.09, 2.50, 4.48, 3.38, M["aluminum_dark"], win, bevel=0.005)
    box("Window_Rear_Jamb_L", 0.09, 0.16, 2.0, 1.045, 4.48, 2.40, M["aluminum_dark"], win)
    box("Window_Rear_Jamb_R", 0.09, 0.16, 2.0, 3.955, 4.48, 2.40, M["aluminum_dark"], win)
    box("Window_Rear_Mullion", 0.06, 0.13, 1.96, 2.50, 4.49, 2.40, M["aluminum_dark"], win)
    box("Window_Rear_Transom", 2.96, 0.10, 0.06, 2.50, 4.49, 2.40, M["aluminum_dark"], win)
    for i, (x0, x1) in enumerate(((1.09, 2.47), (2.53, 3.91))):
        for j, (z0, z1) in enumerate(((1.465, 2.37), (2.43, 3.335))):
            box(f"Window_Rear_Glass_{i+1}{j+1}", x1 - x0, 0.012, z1 - z0,
                (x0 + x1) / 2, 4.565, (z0 + z1) / 2, M["glass"], win)
    box("Window_Rear_Sky", 10.0, 0.02, 5.0, 2.50, 6.40, 2.40, M["window_sky"], win)

    # right window frame
    box("Window_Right_Sill", 0.16, 2.20, 0.09, 5.98, -2.50, 1.42, M["aluminum_dark"], win, bevel=0.005)
    box("Window_Right_Head", 0.16, 2.20, 0.09, 5.98, -2.50, 3.38, M["aluminum_dark"], win, bevel=0.005)
    box("Window_Right_Jamb_F", 0.16, 0.09, 2.0, 5.98, -3.455, 2.40, M["aluminum_dark"], win)
    box("Window_Right_Jamb_B", 0.16, 0.09, 2.0, 5.98, -1.545, 2.40, M["aluminum_dark"], win)
    box("Window_Right_Mullion", 0.13, 0.06, 1.96, 5.99, -2.50, 2.40, M["aluminum_dark"], win)
    box("Window_Right_Transom", 0.10, 2.96, 0.06, 5.99, -2.50, 2.40, M["aluminum_dark"], win)
    for i, (y0, y1) in enumerate(((-3.44, -2.53), (-2.47, -1.56))):
        for j, (z0, z1) in enumerate(((1.465, 2.37), (2.43, 3.335))):
            box(f"Window_Right_Glass_{i+1}{j+1}", 0.012, y1 - y0, z1 - z0,
                6.055, (y0 + y1) / 2, (z0 + z1) / 2, M["glass"], win)
    box("Window_Right_Sky", 0.02, 6.0, 5.0, 8.20, -2.50, 2.40, M["window_sky"], win)

    # ------------------------------------------------------------- door
    dx, dy = -3.90, 4.475
    box("Door_Frame_Head", 1.96, 0.09, 0.09, dx, dy, 2.245, M["aluminum_dark"], win)
    box("Door_Frame_Jamb_L", 0.09, 0.09, 2.24, dx - 0.935, dy, 1.12, M["aluminum_dark"], win)
    box("Door_Frame_Jamb_R", 0.09, 0.09, 2.24, dx + 0.935, dy, 1.12, M["aluminum_dark"], win)
    for side, lx in (("L", -0.455), ("R", 0.455)):
        box(f"Door_Leaf_{side}", 0.86, 0.055, 2.12, dx + lx, dy - 0.02, 1.08,
            M["paint_blue"], win, bevel=0.006)
        box(f"Door_Vision_{side}", 0.46, 0.012, 0.86, dx + lx, dy - 0.052, 1.62,
            M["glass"], win)
        box(f"Door_Vision_Frame_{side}", 0.52, 0.02, 0.92, dx + lx, dy - 0.046, 1.62,
            M["aluminum_dark"], win)
        box(f"Door_Kick_{side}", 0.80, 0.012, 0.22, dx + lx, dy - 0.052, 0.16,
            M["aluminum"], win)
        # push bar
        cyl(f"Door_PushBar_{side}", 0.018, 0.58, dx + lx, dy - 0.075, 1.06,
            M["chrome"], win, rot=(0, math.pi / 2, 0), seg=12)
        cyl(f"Door_PushBar_Post_{side}", 0.016, 0.07, dx + lx, dy - 0.075, 1.06,
            M["chrome"], win, rot=(math.pi / 2, 0, 0), seg=10)
        for h, hz in enumerate((0.45, 1.08, 1.72)):
            box(f"Door_Hinge_{side}_{h+1}", 0.035, 0.05, 0.11,
                dx + lx + (0.42 if side == "L" else -0.42), dy - 0.045, hz,
                M["steel_galv"], win)
    box("Door_Closer", 0.34, 0.10, 0.09, dx - 0.30, dy - 0.06, 2.10, M["aluminum"], win)
    box("Door_ExitSign_Back", 0.52, 0.055, 0.20, dx, dy - 0.08, 2.52, M["sign_green"], win)
    text("Door_ExitSign_Text", "EXIT", 0.115, dx, dy - 0.112, 2.52, M["sign_white"], win)
    box("Door_RoomPlate", 0.34, 0.02, 0.12, dx + 1.02, dy - 0.06, 1.45,
        M["label_white"], win)
    text("Door_RoomPlate_Text", "M-204", 0.055, dx + 1.02, dy - 0.073, 1.45,
         M["label_black"], win)

    # ------------------------------------------------------------- ceiling
    box("Ceiling_Slab", 12.4, 9.4, 0.20, 0.0, 0.0, 4.30, M["ceiling"], ceil)
    for i, y in enumerate((-3.0, -1.0, 1.0, 3.0)):
        box(f"Ceiling_Beam_{i+1}_Web", 12.0, 0.10, 0.22, 0.0, y, 4.06, M["steel_painted"], ceil)
        box(f"Ceiling_Beam_{i+1}_TopFlange", 12.0, 0.24, 0.03, 0.0, y, 4.155, M["steel_painted"], ceil)
        box(f"Ceiling_Beam_{i+1}_BotFlange", 12.0, 0.24, 0.03, 0.0, y, 3.965, M["steel_painted"], ceil)
    for i, x in enumerate((-3.0, 0.0, 3.0)):
        box(f"Ceiling_CrossBeam_{i+1}", 0.10, 8.8, 0.16, x, 0.0, 4.11, M["steel_painted"], ceil)

    # HVAC duct and hangers
    box("HVAC_Main_Duct", 7.0, 0.50, 0.35, -0.50, 3.90, 3.56, M["steel_galv"], ceil, bevel=0.006)
    for i, x in enumerate((-3.4, -1.0, 1.4, 3.2)):
        cyl(f"HVAC_Hanger_{i+1}", 0.012, 0.46, x, 3.90, 3.97, M["steel_galv"], ceil, seg=8)
    for i, x in enumerate((-3.0, 0.4)):
        box(f"HVAC_Diffuser_{i+1}", 0.55, 0.55, 0.05, x, 3.90, 3.36, M["steel_galv"], ceil)
        grille(f"HVAC_Diffuser_{i+1}_Grille", 0.48, 0.48, 0.012, x, 3.90, 3.335,
               M["trim"], ceil, count=5, axis="Y")

    # sprinkler line
    pipe_run("Sprinkler_Main", [(-5.5, 3.0, 4.04), (5.5, 3.0, 4.04)], 0.025, M["safety_red"], ceil)
    for i, x in enumerate((-4.0, -1.5, 1.0, 3.5)):
        cyl(f"Sprinkler_Drop_{i+1}", 0.014, 0.14, x, 3.0, 3.96, M["safety_red"], ceil, seg=8)
        cyl(f"Sprinkler_Head_{i+1}", 0.035, 0.03, x, 3.0, 3.88, M["brass"], ceil, seg=10)

    # ceiling light fixtures (emissive panel + housing)
    for i, x in enumerate((-3.0, 3.0)):
        for j, y in enumerate((-2.5, 0.0, 2.5)):
            box(f"Ceiling_Light_{i+1}{j+1}_Housing", 1.60, 0.20, 0.08,
                x, y, 4.10, M["steel_galv"], ceil, bevel=0.004)
            box(f"Ceiling_Light_{i+1}{j+1}_Diffuser", 1.50, 0.13, 0.012,
                x, y, 4.055, M["ceiling_light"], ceil)

    # structural columns along the right wall
    for i, y in enumerate((-4.30, 4.30)):
        box(f"Column_Right_{i+1}", 0.26, 0.26, 4.2, 5.84, y, 2.1, M["steel_painted"], ceil)
        box(f"Column_Right_{i+1}_Base", 0.42, 0.42, 0.04, 5.84, y, 0.02, M["steel_dark"], ceil)
        box(f"Column_Right_{i+1}_Cap", 0.36, 0.36, 0.05, 5.84, y, 4.17, M["steel_dark"], ceil)

    # --------------------------------------------------- wall decoration
    # whiteboard on the rear wall
    box("Whiteboard_Frame", 2.05, 0.045, 1.10, -1.35, 4.47, 1.95, M["aluminum"], deco)
    box("Whiteboard_Panel", 1.95, 0.020, 1.00, -1.35, 4.445, 1.95, M["label_white"], deco)
    text("Whiteboard_Title", "MATERIALS RESEARCH LAB", 0.085, -1.35, 4.432, 2.30,
         M["label_black"], deco)
    for i, body in enumerate(("1.  Casting trial  ·  Al-7075", "2.  Rolling schedule  ·  6 passes",
                              "3.  Polishing  ·  1 µm diamond", "4.  Hardness map  ·  24 indents")):
        text(f"Whiteboard_Line_{i+1}", body, 0.048, -2.10, 4.432, 2.13 - i * 0.14,
             M["label_black"], deco, align="LEFT")
    box("Whiteboard_MarkerTray", 1.90, 0.06, 0.03, -1.35, 4.43, 1.40, M["aluminum"], deco)

    # wall clock
    cyl("Clock_Body", 0.19, 0.05, -5.20, 4.46, 2.85, M["steel_dark"], deco,
        rot=(math.pi / 2, 0, 0), seg=32)
    cyl("Clock_Face", 0.17, 0.012, -5.20, 4.43, 2.85, M["label_white"], deco,
        rot=(math.pi / 2, 0, 0), seg=32)
    box("Clock_Hand_H", 0.012, 0.008, 0.10, -5.20, 4.418, 2.90, M["label_black"], deco)
    box("Clock_Hand_M", 0.008, 0.008, 0.14, -5.20, 4.418, 2.85, M["label_black"], deco)

    # notice board on right wall
    box("NoticeBoard_Frame", 0.05, 1.50, 1.00, 5.97, 1.30, 1.95, M["aluminum"], deco)
    box("NoticeBoard_Cork", 0.02, 1.40, 0.90, 5.945, 1.30, 1.95, M["wood"], deco)
    for i, (dy2, dz, w, h, mat) in enumerate((
        (-0.40, 0.16, 0.30, 0.22, M["label_white"]),
        (0.05, 0.10, 0.34, 0.26, M["label_white"]),
        (0.44, 0.18, 0.26, 0.20, M["safety_yellow"]),
        (-0.18, -0.20, 0.42, 0.24, M["label_white"]),
    )):
        box(f"NoticeBoard_Paper_{i+1}", 0.012, w, h, 5.932, 1.30 + dy2, 1.95 + dz, mat, deco)
