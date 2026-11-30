"""v2 architectural shell: 18 x 12 x 4.6 m laboratory hall with a glazed think-room.

World axes: +X right, +Y back, +Z up. Room X[-9,9], Y[-6,6], Z[0,4.6].
The front (-Y) wall is a presentation cutaway.
"""

import math
from lab_lib import (
    ensure_collection, box, cyl, torus, text, bolt_row, pipe_run, cable_run,
    grille, orient,
)

ROOM_X = 18.0
ROOM_Y = 12.0
ROOM_Z = 4.6

# lounge footprint (also used by lab2_lounge)
LOUNGE_X0, LOUNGE_X1 = 4.60, 8.90
LOUNGE_Y0, LOUNGE_Y1 = 2.40, 5.90


def _sky(name, w, h, x, y, z, mat, col, axis="Y"):
    if axis == "Y":
        box(name, w, 0.02, h, x, y, z, mat, col)
    else:
        box(name, 0.02, w, h, x, y, z, mat, col)


def _window_rear(prefix, x0, x1, z0, z1, M, col):
    """Rear-wall window: frame, mullions, glass and an exterior sky plane."""
    cx, cz = (x0 + x1) / 2.0, (z0 + z1) / 2.0
    w, h = x1 - x0, z1 - z0
    yf = 5.92
    box(f"{prefix}_Sill", w + 0.18, 0.18, 0.08, cx, yf, z0 - 0.02, M["aluminum_dark"], col, bevel=0.004)
    box(f"{prefix}_Head", w + 0.18, 0.18, 0.08, cx, yf, z1 + 0.02, M["aluminum_dark"], col, bevel=0.004)
    box(f"{prefix}_Jamb_L", 0.08, 0.18, h, x0 - 0.01, yf, cz, M["aluminum_dark"], col)
    box(f"{prefix}_Jamb_R", 0.08, 0.18, h, x1 + 0.01, yf, cz, M["aluminum_dark"], col)
    box(f"{prefix}_Mullion", 0.055, 0.14, h - 0.06, cx, yf + 0.01, cz, M["aluminum_dark"], col)
    box(f"{prefix}_Transom", w - 0.06, 0.11, 0.05, cx, yf + 0.01, cz, M["aluminum_dark"], col)
    for i, (ax0, ax1) in enumerate(((x0 + 0.03, cx - 0.03), (cx + 0.03, x1 - 0.03))):
        for j, (az0, az1) in enumerate(((z0 + 0.03, cz - 0.03), (cz + 0.03, z1 - 0.03))):
            box(f"{prefix}_Glass_{i+1}{j+1}", ax1 - ax0, 0.012, az1 - az0,
                (ax0 + ax1) / 2, 5.99, (az0 + az1) / 2, M["glass"], col)
    _sky(f"{prefix}_Sky", w + 2.6, h + 2.4, cx, 7.30, cz, M["window_sky"], col)
    # interior sill board
    box(f"{prefix}_SillBoard", w + 0.10, 0.22, 0.03, cx, 5.78, z0 - 0.03, M["worktop"], col)


def _window_right(prefix, y0, y1, z0, z1, M, col):
    cy, cz = (y0 + y1) / 2.0, (z0 + z1) / 2.0
    w, h = y1 - y0, z1 - z0
    xf = 8.92
    box(f"{prefix}_Sill", 0.18, w + 0.18, 0.08, xf, cy, z0 - 0.02, M["aluminum_dark"], col, bevel=0.004)
    box(f"{prefix}_Head", 0.18, w + 0.18, 0.08, xf, cy, z1 + 0.02, M["aluminum_dark"], col, bevel=0.004)
    box(f"{prefix}_Jamb_F", 0.18, 0.08, h, xf, y0 - 0.01, cz, M["aluminum_dark"], col)
    box(f"{prefix}_Jamb_B", 0.18, 0.08, h, xf, y1 + 0.01, cz, M["aluminum_dark"], col)
    box(f"{prefix}_Mullion", 0.14, 0.055, h - 0.06, xf - 0.01, cy, cz, M["aluminum_dark"], col)
    box(f"{prefix}_Transom", 0.11, w - 0.06, 0.05, xf - 0.01, cy, cz, M["aluminum_dark"], col)
    for i, (ay0, ay1) in enumerate(((y0 + 0.03, cy - 0.03), (cy + 0.03, y1 - 0.03))):
        for j, (az0, az1) in enumerate(((z0 + 0.03, cz - 0.03), (cz + 0.03, z1 - 0.03))):
            box(f"{prefix}_Glass_{i+1}{j+1}", 0.012, ay1 - ay0, az1 - az0,
                8.99, (ay0 + ay1) / 2, (az0 + az1) / 2, M["glass"], col)
    _sky(f"{prefix}_Sky", w + 2.6, h + 2.4, 10.30, cy, cz, M["window_sky"], col, axis="X")


def build_architecture(M, arch):
    floor = ensure_collection("ARCH_Floor", arch)
    walls = ensure_collection("ARCH_Walls", arch)
    ceil = ensure_collection("ARCH_Ceiling", arch)
    win = ensure_collection("ARCH_Windows_Doors", arch)
    deco = ensure_collection("ARCH_Wall_Details", arch)
    partition = ensure_collection("ARCH_ThinkRoom_Partition", arch)

    # ------------------------------------------------------------------ floor
    box("Floor_Structural_Slab", 18.4, 12.4, 0.22, 0.0, 0.0, -0.11, M["floor_concrete"], floor)
    box("Floor_Epoxy_Finish", 18.0, 12.0, 0.012, 0.0, 0.0, 0.006, M["floor_epoxy"], floor)
    # walkable circulation bands in a slightly lighter epoxy (split so they never z-fight)
    box("Floor_Walkway_Main", 17.4, 0.95, 0.006, 0.0, 0.05, 0.014, M["floor_walk"], floor)
    box("Floor_Walkway_Cross_F", 0.95, 5.05, 0.006, -3.05, -3.00, 0.0152, M["floor_walk"], floor)
    box("Floor_Walkway_Cross_B", 0.95, 4.85, 0.006, -3.05, 3.05, 0.0152, M["floor_walk"], floor)
    for i, x in enumerate((-6.0, -3.0, 0.0, 3.0, 6.0)):
        box(f"Floor_Expansion_Joint_X{i+1}", 0.020, 12.0, 0.004, x, 0.0, 0.013, M["floor_joint"], floor)
    for i, y in enumerate((-4.0, -2.0, 0.0, 2.0, 4.0)):
        box(f"Floor_Expansion_Joint_Y{i+1}", 18.0, 0.020, 0.004, 0.0, y, 0.013, M["floor_joint"], floor)

    def zone_line(prefix, cx, cy, sx, sy, mat=None, w=0.055, z=0.017):
        mat = mat or M["safety_yellow"]
        box(f"{prefix}_Line_Front", sx, w, 0.004, cx, cy - sy / 2, z, mat, floor)
        box(f"{prefix}_Line_Back", sx, w, 0.004, cx, cy + sy / 2, z, mat, floor)
        box(f"{prefix}_Line_Left", w, sy, 0.004, cx - sx / 2, cy, z, mat, floor)
        box(f"{prefix}_Line_Right", w, sy, 0.004, cx + sx / 2, cy, z, mat, floor)

    zone_line("Floor_Zone1_VIM", -6.85, 3.65, 3.75, 4.15)
    zone_line("Floor_Zone2_Rolling", -4.75, -3.45, 8.00, 4.05)
    zone_line("Floor_Zone3_Char", -0.20, 3.95, 6.55, 3.55)
    zone_line("Floor_Zone4_Prep", 2.35, -3.45, 4.55, 3.75)
    zone_line("Floor_Zone5_Analysis", 6.95, -2.75, 3.45, 3.55)

    floor_labels = [
        ("ZONE 1  ·  VACUUM  MELTING", -6.85, 1.30, 0.135),
        ("ZONE 2  ·  HOT  ROLLING", -4.75, -1.05, 0.135),
        ("ZONE 3  ·  CHARACTERIZATION", -0.20, 1.95, 0.125),
        ("ZONE 4  ·  SPECIMEN  PREPARATION", 2.35, -1.15, 0.115),
        ("ZONE 5  ·  ANALYSIS", 6.95, -0.70, 0.115),
        ("ZONE 6  ·  REST  &  THINK", 6.75, 2.62, 0.110),
    ]
    for i, (body, x, y, size) in enumerate(floor_labels):
        text(f"Floor_Label_{i+1}", body, size, x, y, 0.024, M["label_black"], floor,
             normal=(0, 0, 1), up=(0, 1, 0))

    # ------------------------------------------------------------------ walls
    # rear wall y = 6.0 (inner face 5.9) with door + two window bands
    box("Wall_Rear_Seg1", 4.45, 0.20, 4.6, -6.775, 6.0, 2.3, M["wall"], walls)
    box("Wall_Rear_Seg2_AboveDoor", 1.80, 0.20, 2.45, -3.650, 6.0, 3.375, M["wall"], walls)
    box("Wall_Rear_Seg3", 2.15, 0.20, 4.6, -1.675, 6.0, 2.3, M["wall"], walls)
    box("Wall_Rear_Seg4_BelowWinA", 3.70, 0.20, 1.55, 1.250, 6.0, 0.775, M["wall"], walls)
    box("Wall_Rear_Seg5_AboveWinA", 3.70, 0.20, 1.25, 1.250, 6.0, 3.975, M["wall"], walls)
    box("Wall_Rear_Seg6", 1.50, 0.20, 4.6, 3.850, 6.0, 2.3, M["wall"], walls)
    box("Wall_Rear_Seg7_BelowWinB", 3.30, 0.20, 1.35, 6.250, 6.0, 0.675, M["wall"], walls)
    box("Wall_Rear_Seg8_AboveWinB", 3.30, 0.20, 1.45, 6.250, 6.0, 3.875, M["wall"], walls)
    box("Wall_Rear_Seg9", 1.10, 0.20, 4.6, 8.450, 6.0, 2.3, M["wall"], walls)

    # right wall x = 9.0 (inner face 8.9)
    box("Wall_Right_Front", 0.20, 2.40, 4.6, 9.0, -4.80, 2.3, M["wall"], walls)
    box("Wall_Right_BelowWin", 0.20, 2.40, 1.50, 9.0, -2.40, 0.75, M["wall"], walls)
    box("Wall_Right_AboveWin", 0.20, 2.40, 1.20, 9.0, -2.40, 4.0, M["wall"], walls)
    box("Wall_Right_Back", 0.20, 7.20, 4.6, 9.0, 2.40, 2.3, M["wall"], walls)

    # left wall: rear return only, front is a deliberate cutaway
    box("Wall_Left_Rear_Return", 0.20, 4.40, 4.6, -9.0, 3.80, 2.3, M["wall"], walls)
    box("Wall_Left_Front_Stub", 0.20, 1.20, 4.6, -9.0, -5.40, 2.3, M["wall"], walls)
    box("Column_Left_Cutaway", 0.34, 0.34, 4.6, -8.72, 1.60, 2.3, M["steel_painted"], walls)
    box("Column_Left_Cutaway_Base", 0.46, 0.46, 0.05, -8.72, 1.60, 0.025, M["steel_dark"], walls)
    box("Column_Left_Front", 0.34, 0.34, 4.6, -8.72, -6.0 + 0.17, 2.3, M["steel_painted"], walls)

    # baseboards + accent stripe on the rear wall
    box("Baseboard_Rear_A", 4.45, 0.03, 0.16, -6.775, 5.885, 0.08, M["trim"], walls)
    box("Baseboard_Rear_B", 2.15, 0.03, 0.16, -1.675, 5.885, 0.08, M["trim"], walls)
    box("Baseboard_Rear_C", 1.50, 0.03, 0.16, 3.850, 5.885, 0.08, M["trim"], walls)
    box("Baseboard_Rear_D", 1.10, 0.03, 0.16, 8.450, 5.885, 0.08, M["trim"], walls)
    box("Baseboard_Right", 0.03, 12.0, 0.16, 8.885, 0.0, 0.08, M["trim"], walls)
    box("Baseboard_Left_Return", 0.03, 4.3, 0.16, -8.885, 3.85, 0.08, M["trim"], walls)
    for name, sx, sy, x, y in (("Rear_A", 4.45, 0.02, -6.775, 5.885),
                               ("Rear_B", 2.15, 0.02, -1.675, 5.885),
                               ("Rear_C", 1.50, 0.02, 3.850, 5.885),
                               ("Rear_D", 1.10, 0.02, 8.450, 5.885)):
        box(f"Accent_{name}", sx, sy, 0.20, x, y, 1.06, M["wall_accent"], walls)
    box("Accent_Right", 0.02, 12.0, 0.20, 8.885, 0.0, 1.06, M["wall_accent"], walls)
    box("Accent_Left_Return", 0.02, 4.3, 0.20, -8.885, 3.85, 1.06, M["wall_accent"], walls)

    # panel seams
    for i, x in enumerate((-8.2, -7.0, -5.8, -2.4, -1.1, 4.0, 5.3, 7.4, 8.2)):
        box(f"Wall_Rear_Seam_{i+1}", 0.012, 0.006, 3.2, x, 5.892, 2.10, M["trim"], walls)
    for i, y in enumerate((-5.4, -4.2, -3.0, -0.6, 0.6, 1.8, 3.2, 4.6)):
        box(f"Wall_Right_Seam_{i+1}", 0.006, 0.012, 3.2, 8.892, y, 2.10, M["trim"], walls)

    # ---------------------------------------------------------------- windows
    _window_rear("Window_Rear_Center", -0.60, 3.10, 1.55, 3.35, M, win)
    _window_rear("Window_Rear_Lounge", 4.60, 7.90, 1.35, 3.15, M, win)
    _window_right("Window_Right", -3.60, -1.20, 1.50, 3.40, M, win)

    # ------------------------------------------------------------------- door
    dx, dy = -3.65, 5.885
    box("Door_Frame_Head", 1.94, 0.10, 0.09, dx, dy, 2.245, M["aluminum_dark"], win)
    box("Door_Frame_Jamb_L", 0.09, 0.10, 2.24, dx - 0.925, dy, 1.12, M["aluminum_dark"], win)
    box("Door_Frame_Jamb_R", 0.09, 0.10, 2.24, dx + 0.925, dy, 1.12, M["aluminum_dark"], win)
    for side, lx in (("L", -0.45), ("R", 0.45)):
        box(f"Door_Leaf_{side}", 0.86, 0.055, 2.12, dx + lx, dy - 0.02, 1.08,
            M["paint_blue"], win, bevel=0.006)
        box(f"Door_Vision_Frame_{side}", 0.52, 0.02, 0.92, dx + lx, dy - 0.046, 1.62,
            M["aluminum_dark"], win)
        box(f"Door_Vision_{side}", 0.46, 0.012, 0.86, dx + lx, dy - 0.056, 1.62,
            M["glass"], win)
        box(f"Door_Kick_{side}", 0.80, 0.012, 0.22, dx + lx, dy - 0.056, 0.16,
            M["aluminum"], win)
        cyl(f"Door_PushBar_{side}", 0.018, 0.58, dx + lx, dy - 0.080, 1.06,
            M["chrome"], win, rot=(0, math.pi / 2, 0), seg=12)
        cyl(f"Door_PushBar_Post_{side}", 0.016, 0.07, dx + lx, dy - 0.080, 1.06,
            M["chrome"], win, rot=(math.pi / 2, 0, 0), seg=10)
        for h, hz in enumerate((0.45, 1.08, 1.72)):
            box(f"Door_Hinge_{side}_{h+1}", 0.035, 0.05, 0.11,
                dx + lx + (0.42 if side == "L" else -0.42), dy - 0.045, hz,
                M["steel_galv"], win)
    box("Door_Closer", 0.34, 0.10, 0.09, dx - 0.30, dy - 0.06, 2.10, M["aluminum"], win)
    box("Door_ExitSign_Back", 0.54, 0.055, 0.20, dx, dy - 0.08, 2.52, M["sign_green"], win)
    text("Door_ExitSign_Text", "EXIT", 0.115, dx, dy - 0.112, 2.52, M["sign_white"], win)
    box("Door_RoomPlate", 0.36, 0.02, 0.12, dx + 1.02, dy - 0.06, 1.45, M["label_white"], win)
    text("Door_RoomPlate_Text", "M-204", 0.058, dx + 1.02, dy - 0.073, 1.45,
         M["label_black"], win)
    # room title over the door
    text("Room_Title", "MATERIALS  RESEARCH  LABORATORY", 0.135, dx, dy - 0.06, 2.78,
         M["label_black"], deco)
    text("Room_Subtitle", "VACUUM  MELTING   ·   HOT  ROLLING   ·   ELECTRON  MICROSCOPY",
         0.052, dx, dy - 0.06, 2.62, M["label_black"], deco)

    # ---------------------------------------------------------------- ceiling
    box("Ceiling_Slab", 18.4, 12.4, 0.20, 0.0, 0.0, 4.70, M["ceiling"], ceil)
    for i, y in enumerate((-4.50, -2.25, 0.0, 2.25, 4.50)):
        box(f"Ceiling_Beam_{i+1}_Web", 18.0, 0.10, 0.24, 0.0, y, 4.44, M["steel_painted"], ceil)
        box(f"Ceiling_Beam_{i+1}_TopFlange", 18.0, 0.26, 0.03, 0.0, y, 4.555, M["steel_painted"], ceil)
        box(f"Ceiling_Beam_{i+1}_BotFlange", 18.0, 0.26, 0.03, 0.0, y, 4.325, M["steel_painted"], ceil)
    for i, x in enumerate((-6.0, -3.0, 0.0, 3.0, 6.0)):
        box(f"Ceiling_CrossBeam_{i+1}", 0.10, 11.8, 0.16, x, 0.0, 4.49, M["steel_painted"], ceil)

    # HVAC main duct + branches
    box("HVAC_Main_Duct", 15.2, 0.50, 0.34, -0.40, 3.30, 3.95, M["steel_galv"], ceil, bevel=0.006)
    for i, x in enumerate((-7.2, -4.6, -2.0, 0.6, 3.2, 5.8)):
        cyl(f"HVAC_Hanger_{i+1}", 0.012, 0.40, x, 3.30, 4.30, M["steel_galv"], ceil, seg=8)
    for i, x in enumerate((-6.4, -2.4, 1.6, 5.6)):
        box(f"HVAC_Diffuser_{i+1}", 0.60, 0.60, 0.05, x, 3.30, 3.755, M["steel_galv"], ceil)
        grille(f"HVAC_Diffuser_{i+1}_Grille", 0.52, 0.52, 0.012, x, 3.30, 3.73,
               M["trim"], ceil, count=5, axis="Y")
    # branch to the prep fume hood
    pipe_run("HVAC_Branch_Prep",
             [(-0.40, 3.30, 3.95), (-0.40, 3.30, 4.20), (2.90, 3.30, 4.20), (2.90, -3.05, 4.20)],
             0.13, M["steel_galv"], ceil, seg=12)

    # sprinkler line
    pipe_run("Sprinkler_Main", [(-8.6, -0.60, 4.44), (8.6, -0.60, 4.44)], 0.026, M["safety_red"], ceil)
    for i, x in enumerate((-7.2, -4.4, -1.6, 1.2, 4.0, 6.8)):
        cyl(f"Sprinkler_Drop_{i+1}", 0.014, 0.16, x, -0.60, 4.35, M["safety_red"], ceil, seg=8)
        cyl(f"Sprinkler_Head_{i+1}", 0.035, 0.03, x, -0.60, 4.26, M["brass"], ceil, seg=10)

    # ceiling LED fixtures (main hall) + warm fixtures over the think-room
    for i, x in enumerate((-6.2, -2.2, 1.8, 5.8)):
        for j, y in enumerate((-3.6, -0.9)):
            box(f"Ceiling_Light_{i+1}{j+1}_Housing", 1.80, 0.22, 0.08,
                x, y, 4.30, M["steel_galv"], ceil, bevel=0.004)
            box(f"Ceiling_Light_{i+1}{j+1}_Diffuser", 1.68, 0.14, 0.012,
                x, y, 4.255, M["ceiling_light"], ceil)
    for i, x in enumerate((5.6, 7.6)):
        for j, y in enumerate((3.6, 4.9)):
            box(f"Ceiling_Light_Warm_{i+1}{j+1}_Housing", 1.10, 0.20, 0.07,
                x, y, 4.30, M["steel_dark"], ceil, bevel=0.004)
            box(f"Ceiling_Light_Warm_{i+1}{j+1}_Diffuser", 1.00, 0.12, 0.012,
                x, y, 4.262, M["ceiling_light_warm"], ceil)

    # structural columns
    for i, (x, y) in enumerate(((-8.75, 5.72), (3.35, 5.72), (8.75, 5.72),
                                (8.75, -5.60), (8.75, 1.20))):
        box(f"Column_{i+1}", 0.30, 0.30, 4.6, x, y, 2.3, M["steel_painted"], ceil, bevel=0.004)
        box(f"Column_{i+1}_Base", 0.46, 0.46, 0.05, x, y, 0.025, M["steel_dark"], ceil)
        box(f"Column_{i+1}_Cap", 0.40, 0.40, 0.05, x, y, 4.56, M["steel_dark"], ceil)
        for k in range(4):
            box(f"Column_{i+1}_Rib_{k+1}", 0.055, 0.055, 4.4,
                x + (-0.15 if k < 2 else 0.15), y + (-0.15 if k % 2 == 0 else 0.15),
                2.3, M["steel_painted"], ceil)

    # ------------------------------------------------ think-room glass wall
    # partition along x = 4.60 (doorway y 2.60..3.70)
    px = LOUNGE_X0
    box("Partition_X_Knee", 0.10, 3.30, 0.70, px, 4.25, 0.35, M["wall_warm"], partition)
    box("Partition_X_Header", 0.10, 3.30, 0.16, px, 4.25, 3.58, M["aluminum_dark"], partition)
    for i, y in enumerate((2.66, 3.74, 4.82, 5.86)):
        box(f"Partition_X_Post_{i+1}", 0.11, 0.08, 3.34, px, y, 2.05, M["aluminum_dark"], partition)
    for i, (y0, y1) in enumerate(((3.78, 4.80), (4.84, 5.84))):
        box(f"Partition_X_Glass_{i+1}", 0.014, y1 - y0, 2.76, px, (y0 + y1) / 2, 2.12,
            M["glass"], partition)
        box(f"Partition_X_GlassRail_{i+1}", 0.05, y1 - y0, 0.035, px, (y0 + y1) / 2, 3.50,
            M["aluminum_dark"], partition)
    # doorway frame
    box("Partition_Door_Jamb_A", 0.12, 0.09, 3.34, px, 2.58, 2.05, M["aluminum_dark"], partition)
    box("Partition_Door_Jamb_B", 0.12, 0.09, 3.34, px, 3.72, 2.05, M["aluminum_dark"], partition)
    box("Partition_Door_Head", 0.12, 1.22, 0.10, px, 3.15, 3.52, M["aluminum_dark"], partition)
    # sliding glass door leaf, parked open
    box("Partition_Door_Leaf", 0.02, 1.00, 2.70, px + 0.09, 3.18, 1.45, M["glass"], partition)
    box("Partition_Door_Leaf_Frame_T", 0.04, 1.00, 0.05, px + 0.09, 3.18, 2.82,
        M["aluminum_dark"], partition)
    box("Partition_Door_Leaf_Frame_B", 0.04, 1.00, 0.05, px + 0.09, 3.18, 0.10,
        M["aluminum_dark"], partition)
    box("Partition_Door_Handle", 0.03, 0.03, 0.42, px + 0.12, 2.72, 1.05,
        M["chrome"], partition)

    # partition along y = 2.40
    py = LOUNGE_Y0
    box("Partition_Y_Knee", 4.30, 0.10, 0.70, 6.75, py, 0.35, M["wall_warm"], partition)
    box("Partition_Y_Header", 4.30, 0.10, 0.16, 6.75, py, 3.58, M["aluminum_dark"], partition)
    for i, x in enumerate((4.64, 5.72, 6.80, 7.88, 8.86)):
        box(f"Partition_Y_Post_{i+1}", 0.08, 0.11, 3.34, x, py, 2.05, M["aluminum_dark"], partition)
    for i, (x0, x1) in enumerate(((4.68, 5.68), (5.76, 6.76), (6.84, 7.84), (7.92, 8.82))):
        box(f"Partition_Y_Glass_{i+1}", x1 - x0, 0.014, 2.76, (x0 + x1) / 2, py, 2.12,
            M["glass"], partition)
        box(f"Partition_Y_GlassRail_{i+1}", x1 - x0, 0.05, 0.035, (x0 + x1) / 2, py, 3.50,
            M["aluminum_dark"], partition)

    # --------------------------------------------------- wall decoration
    # whiteboard on the right wall (analysis zone)
    box("Whiteboard_Frame", 0.045, 2.40, 1.20, 8.86, -0.30, 1.95, M["aluminum"], deco)
    box("Whiteboard_Panel", 0.020, 2.30, 1.10, 8.845, -0.30, 1.95, M["label_white"], deco)
    text("Whiteboard_Title", "PROCESS  WINDOW  ·  Ti-6Al-4V", 0.075, 8.83, -0.30, 2.36,
         M["label_black"], deco, normal=(-1, 0, 0))
    for i, body in enumerate(("VIM  ·  1650 °C  ·  10^-4 mbar",
                              "HOT ROLL  ·  1120 °C  ·  4 passes",
                              "SOLUTION  ·  950 °C / 1 h  +  WQ",
                              "AGE  ·  540 °C / 6 h  ·  HV 380",
                              "TEM foil  ·  twin-jet  ·  25 V")):
        text(f"Whiteboard_Line_{i+1}", body, 0.045, 8.83, 0.62, 2.16 - i * 0.115,
             M["label_black"], deco, normal=(-1, 0, 0), align="LEFT")
    box("Whiteboard_MarkerTray", 0.05, 2.20, 0.03, 8.84, -0.30, 1.33, M["aluminum"], deco)

    # clock on the rear wall
    cyl("Clock_Body", 0.19, 0.05, -2.30, 5.86, 3.95, M["steel_dark"], deco,
        rot=(math.pi / 2, 0, 0), seg=32)
    cyl("Clock_Face", 0.17, 0.012, -2.30, 5.83, 3.95, M["label_white"], deco,
        rot=(math.pi / 2, 0, 0), seg=32)
    box("Clock_Hand_H", 0.012, 0.008, 0.10, -2.30, 5.818, 4.00, M["label_black"], deco)
    box("Clock_Hand_M", 0.008, 0.008, 0.14, -2.30, 5.818, 3.95, M["label_black"], deco)

    # safety notice + evacuation plan on the rear wall near the door
    box("Notice_Frame", 0.62, 0.03, 0.80, -5.10, 5.87, 1.72, M["aluminum"], deco)
    box("Notice_Paper", 0.56, 0.012, 0.74, -5.10, 5.855, 1.72, M["label_white"], deco)
    text("Notice_Title", "SAFETY  FIRST", 0.055, -5.10, 5.845, 2.00, M["label_black"], deco)
    for i, body in enumerate(("Eye protection", "Lab coat", "No food or drink", "Report spills")):
        text(f"Notice_Line_{i+1}", "•  " + body, 0.028, -5.33, 5.845, 1.88 - i * 0.075,
             M["label_black"], deco, align="LEFT")

    # acoustic panels on the right wall behind the lounge
    for i, y in enumerate((3.0, 3.9, 4.8, 5.7)):
        box(f"Acoustic_Panel_{i+1}", 0.04, 0.72, 1.10, 8.86, y, 2.15, M["acoustic_panel"], deco)
