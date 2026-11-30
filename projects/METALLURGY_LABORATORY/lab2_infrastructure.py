"""Safety equipment, electrical distribution, cable trays, outlets and signage."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt,
    cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

WALL_REAR = 5.885
WALL_RIGHT = 8.885
WALL_LEFT = -8.885

tor = torus


def _extinguisher(M, col, x, y, name, stand=False):
    """CO2 extinguisher on a wall bracket (wall behind at +Y) or a floor stand."""
    box(f"{name}_Bracket", 0.10, 0.16, 0.10, x, y + 0.13, 1.02, M["steel_galv"], col,
        bevel=0.003)
    if stand:
        box(f"{name}_StandBase", 0.30, 0.30, 0.030, x, y + 0.10, 0.015, M["steel_dark"], col,
            bevel=0.004)
        box(f"{name}_StandPost", 0.05, 0.05, 0.98, x, y + 0.13, 0.52, M["steel_painted"], col)
        box(f"{name}_StandSign", 0.26, 0.012, 0.30, x, y + 0.155, 1.72, M["sign_red"], col)
        text(f"{name}_StandSignText", "FIRE", 0.030, x, y + 0.148, 1.76, M["sign_white"], col)
        text(f"{name}_StandSignSub", "POINT", 0.020, x, y + 0.148, 1.68, M["sign_white"], col)
    cyl(f"{name}_Body", 0.078, 0.50, x, y, 0.78, M["fire_red"], col, seg=28)
    cyl(f"{name}_Shoulder", 0.078, 0.09, x, y, 1.075, M["fire_red"], col, seg=28, r2=0.045)
    cyl(f"{name}_Neck", 0.028, 0.06, x, y, 1.145, M["brass_dark"], col, seg=16)
    cyl(f"{name}_Valve", 0.040, 0.045, x, y, 1.19, M["steel_dark"], col, seg=16)
    cyl_between(f"{name}_Lever", (x - 0.05, y, 1.215), (x + 0.06, y, 1.235), 0.010,
                M["steel_galv"], col, seg=8)
    cyl(f"{name}_Hose", 0.014, 0.20, x + 0.09, y - 0.02, 1.05, M["plastic_black"], col,
        rot=(0.5, 0, 0.3), seg=10)
    cone(f"{name}_Horn", 0.055, 0.020, 0.11, x + 0.13, y - 0.06, 0.94, M["plastic_black"], col,
         rot=(math.pi, 0, 0), seg=20)
    box(f"{name}_Label", 0.13, 0.008, 0.20, x, y - 0.079, 0.86, M["label_white"], col)
    text(f"{name}_LabelText", "CO2", 0.038, x, y - 0.086, 0.88, M["label_black"], col)
    text(f"{name}_LabelSub", "FIRE", 0.016, x, y - 0.086, 0.80, M["label_black"], col)
    box(f"{name}_BaseRing", 0.10, 0.10, 0.02, x, y, 0.53, M["steel_dark"], col)


def _shower_eyewash(M, col):
    """Combined emergency shower and eyewash on the rear wall."""
    sx, sy = -1.30, 5.72
    # floor plate + drain
    box("S_Eyewash_FloorPlate", 0.90, 0.70, 0.02, sx, 5.55, 0.010, M["steel_galv"], col)
    grille("S_Eyewash_Drain", 0.24, 0.24, 0.012, sx, 5.50, 0.022, M["steel_dark"], col,
           count=4, axis="Y")
    # riser
    cyl("S_Shower_Riser", 0.035, 2.30, sx, sy, 1.15, M["steel_galv"], col, seg=18)
    cyl("S_Shower_HeadArm", 0.028, 0.34, sx, sy - 0.17, 2.28, M["steel_galv"], col,
        rot=(math.pi / 2, 0, 0), seg=14)
    cone("S_Shower_Head", 0.150, 0.045, 0.09, sx, sy - 0.33, 2.23, M["steel_galv"], col,
         rot=(math.pi, 0, 0), seg=28)
    tor("S_Shower_Head_Rim", 0.148, 0.010, sx, sy - 0.33, 2.185, M["chrome"], col,
        maj=28, minr=4)
    cyl("S_Shower_PullRod", 0.010, 0.60, sx + 0.07, sy - 0.02, 1.35, M["safety_red"], col, seg=8)
    cone("S_Shower_PullHandle", 0.030, 0.012, 0.05, sx + 0.07, sy - 0.02, 1.04,
         M["safety_red"], col, rot=(math.pi, 0, 0), seg=14)
    # eyewash basin and heads
    box("S_Eyewash_Basin", 0.34, 0.28, 0.10, sx, sy - 0.22, 1.06, M["steel_brushed"], col,
        bevel=0.008)
    box("S_Eyewash_BasinInner", 0.28, 0.22, 0.08, sx, sy - 0.22, 1.09, M["steel_dark"], col)
    pipe_run("S_Eyewash_Feed", [(sx, sy, 0.95), (sx, sy, 1.14), (sx, sy - 0.22, 1.14),
                                (sx, sy - 0.22, 1.10)], 0.012, M["chrome"], col, seg=8)
    for s in (-1, 1):
        cyl(f"S_Eyewash_Nozzle_{'L' if s < 0 else 'R'}", 0.022, 0.05,
            sx + s * 0.075, sy - 0.22, 1.16, M["plastic_red"], col, seg=12)
        cyl(f"S_Eyewash_Cap_{'L' if s < 0 else 'R'}", 0.030, 0.012,
            sx + s * 0.075, sy - 0.22, 1.19, M["safety_yellow"], col, seg=12)
    cyl("S_Eyewash_Valve", 0.024, 0.045, sx - 0.20, sy - 0.10, 1.02, M["band_green"], col, seg=14)
    box("S_Eyewash_Sign", 0.30, 0.015, 0.42, sx + 0.42, 5.86, 1.85, M["sign_green"], col)
    text("S_Eyewash_SignText", "EYE  WASH", 0.042, sx + 0.42, 5.848, 1.90, M["sign_white"], col)
    text("S_Eyewash_SignSub", "SHOWER", 0.030, sx + 0.42, 5.848, 1.80, M["sign_white"], col)
    # green floor marking
    box("S_Eyewash_FloorMark", 0.92, 0.72, 0.004, sx, 5.55, 0.020, M["sign_green"], col)


def _ppe(M, col, stat):
    px, py = -5.38, 5.60
    box("S_PPE_Board", 1.20, 0.03, 1.30, px, WALL_REAR, 1.62, M["paint_white_lab"], col,
        bevel=0.004)
    text("S_PPE_Title", "PPE  STATION", 0.060, px, WALL_REAR - 0.020, 2.20, M["label_black"], col)
    # coat hooks with lab coats
    for i, dx in enumerate((-0.40, -0.13, 0.14, 0.41)):
        cyl(f"S_PPE_Hook_{i+1}", 0.010, 0.09, px + dx, WALL_REAR - 0.06, 1.98,
            M["chrome"], col, rot=(math.pi / 2, 0, 0), seg=8)
        box(f"S_PPE_Coat_{i+1}", 0.20, 0.10, 0.62, px + dx, WALL_REAR - 0.13, 1.66,
            M["label_white"] if i % 2 == 0 else M["paint_cream"], col, bevel=0.012)
        box(f"S_PPE_CoatStripe_{i+1}", 0.20, 0.012, 0.05, px + dx, WALL_REAR - 0.185, 1.45,
            M["safety_yellow"], col)
    # goggle shelf and boxes
    box("S_PPE_Shelf", 1.14, 0.22, 0.025, px, WALL_REAR - 0.14, 1.22, M["steel_galv"], col,
        bevel=0.003)
    for i in range(3):
        box(f"S_PPE_GoggleBox_{i+1}", 0.16, 0.14, 0.09, px - 0.36 + i * 0.20,
            WALL_REAR - 0.14, 1.28, M["plastic_white"], stat, bevel=0.004)
        box(f"S_PPE_GoggleLens_{i+1}", 0.10, 0.02, 0.045, px - 0.36 + i * 0.20,
            WALL_REAR - 0.212, 1.30, M["glass"], stat)
    box("S_PPE_GloveDispenser", 0.24, 0.16, 0.30, px + 0.42, WALL_REAR - 0.11, 1.32,
        M["paint_gray"], stat, bevel=0.005)
    box("S_PPE_GloveSlot", 0.16, 0.012, 0.03, px + 0.42, WALL_REAR - 0.195, 1.20,
        M["label_black"], stat)
    text("S_PPE_GloveText", "NITRILE", 0.020, px + 0.42, WALL_REAR - 0.204, 1.36,
         M["label_white"], stat)


def _electrical(M, col, lab):
    # main distribution board, rear wall left of the door
    px = -7.10
    box("E_MainBoard_Body", 0.78, 0.14, 1.10, px, WALL_REAR - 0.05, 1.75, M["paint_gray"], col,
        bevel=0.006)
    box("E_MainBoard_Door", 0.72, 0.02, 1.04, px, WALL_REAR - 0.13, 1.75, M["paint_cream"], col,
        bevel=0.004)
    cyl("E_MainBoard_Handle", 0.012, 0.14, px + 0.29, WALL_REAR - 0.15, 1.75, M["chrome"], col,
        rot=(math.pi / 2, 0, 0), seg=10)
    for i in range(3):
        cyl(f"E_MainBoard_Lamp_{i+1}", 0.016, 0.014, px - 0.26 + i * 0.06,
            WALL_REAR - 0.146, 2.16, (M["led_green"], M["led_amber"], M["led_red"])[i], col,
            rot=(math.pi / 2, 0, 0), seg=10)
    text("E_MainBoard_Label", "MAIN  DISTRIBUTION", 0.030, px, WALL_REAR - 0.145, 2.24,
         M["label_black"], col)
    box("E_MainBoard_Warn", 0.20, 0.008, 0.20, px, WALL_REAR - 0.145, 1.30, M["safety_yellow"], col)
    text("E_MainBoard_WarnText", "HV", 0.070, px, WALL_REAR - 0.152, 1.30, M["label_black"], col)

    # freestanding mill / plant electrical cabinet
    cx, cy = -8.52, 0.55
    box("E_PlantCab_Body", 0.55, 1.00, 2.00, cx, cy, 1.03, M["paint_gray"], col, bevel=0.006)
    box("E_PlantCab_Plinth", 0.58, 1.03, 0.08, cx, cy, 0.04, M["steel_dark"], col)
    for i, dy in enumerate((-0.24, 0.24)):
        box(f"E_PlantCab_Door_{i+1}", 0.02, 0.46, 1.82, cx + 0.285, cy + dy, 1.03,
            M["paint_cream"], col, bevel=0.004)
        cyl(f"E_PlantCab_Handle_{i+1}", 0.012, 0.12, cx + 0.30, cy + dy + (-0.16 if i == 0 else 0.16),
            1.10, M["chrome"], col, rot=(0, math.pi / 2, 0), seg=10)
    for i in range(4):
        grille(f"E_PlantCab_Vent_{i+1}", 0.44, 0.012, 0.10, cx + 0.286, cy - 0.24 + 0.16 * (i // 2),
               0.30 + 0.14 * (i % 2), M["steel_dark"], col, count=3, axis="Z")
    box("E_PlantCab_Screen", 0.10, 0.006, 0.14, cx + 0.30, cy - 0.24, 1.68, M["screen_dark"], col)
    text("E_PlantCab_Label", "PLANT  400 V", 0.024, cx + 0.301, cy + 0.24, 1.90,
         M["label_black"], col, normal=(1, 0, 0))
    # cable from the cabinet into the mill
    cable_run("E_PlantCab_Feed",
              [(cx + 0.20, cy + 0.50, 2.02), (cx + 0.60, cy + 0.70, 2.10),
               (-7.90, -0.90, 2.10), (-7.90, -1.90, 1.60)], 0.022, M["cable_black"], col)

    # fire alarm call point + first aid, right of the door
    box("E_AlarmCall_Point", 0.14, 0.07, 0.20, -2.20, WALL_REAR - 0.04, 1.38, M["fire_red"], col,
        bevel=0.004)
    cyl("E_AlarmCall_Disc", 0.045, 0.02, -2.20, WALL_REAR - 0.075, 1.38, M["sign_white"], col,
        rot=(math.pi / 2, 0, 0), seg=20)
    text("E_AlarmCall_Text", "FIRE", 0.016, -2.20, WALL_REAR - 0.088, 1.30, M["label_white"], col)
    box("E_FirstAid_Box", 0.42, 0.14, 0.36, -2.55, WALL_REAR - 0.07, 1.55, M["sign_green"], col,
        bevel=0.006)
    box("E_FirstAid_CrossH", 0.18, 0.008, 0.05, -2.55, WALL_REAR - 0.146, 1.58, M["sign_white"], col)
    box("E_FirstAid_CrossV", 0.05, 0.008, 0.18, -2.55, WALL_REAR - 0.146, 1.58, M["sign_white"], col)

    # fire hose reel, left rear return wall
    hx, hy = WALL_LEFT + 0.12, 4.55
    cyl("E_HoseReel_Drum", 0.26, 0.22, hx, hy, 1.42, M["fire_red"], col,
        rot=(0, math.pi / 2, 0), seg=36)
    cyl("E_HoseReel_Hub", 0.10, 0.26, hx, hy, 1.42, M["steel_dark"], col,
        rot=(0, math.pi / 2, 0), seg=20)
    tor("E_HoseReel_Rim", 0.255, 0.014, hx, hy, 1.53, M["steel_galv"], col,
        rot=(0, math.pi / 2, 0), maj=36, minr=5)
    for i in range(6):
        a = 2 * math.pi * i / 6
        box(f"E_HoseReel_Spoke_{i+1}", 0.03, 0.46, 0.03, hx + 0.10, hy,
            1.42 + 0.0, M["fire_red"], col, rot=(-a, 0, 0))
    box("E_HoseReel_Bracket", 0.10, 0.12, 0.42, WALL_LEFT + 0.05, hy, 1.42, M["steel_dark"], col)
    pipe_run("E_HoseReel_Nozzle", [(hx + 0.11, hy - 0.18, 1.32), (hx + 0.11, hy - 0.28, 1.20),
                                   (hx + 0.11, hy - 0.30, 1.10)], 0.020, M["plastic_black"], col)
    box("E_HoseReel_Sign", 0.012, 0.30, 0.36, WALL_LEFT + 0.03, hy, 2.00, M["sign_red"], col)
    text("E_HoseReel_SignText", "HOSE", 0.040, WALL_LEFT + 0.040, hy, 2.02, M["sign_white"], col,
         normal=(1, 0, 0))

    # gas cylinder rack against the rear wall between the windows
    gx, gy = 4.05, 5.42
    box("E_Gas_Rack_Back", 0.70, 0.06, 1.30, gx, 5.84, 0.75, M["steel_painted"], col)
    for s in (-1, 1):
        box(f"E_Gas_Rack_Post_{'L' if s < 0 else 'R'}", 0.05, 0.34, 1.30, gx + s * 0.34,
            5.70, 0.75, M["steel_painted"], col)
    for i, (dx, mat, label) in enumerate(((-0.17, M["paint_navy"], "N2"), (0.17, M["paint_teal"], "Ar"))):
        cyl(f"E_Gas_{label}_Cylinder", 0.095, 1.22, gx + dx, 5.66, 0.66, mat, col, seg=26)
        cyl(f"E_Gas_{label}_Shoulder", 0.095, 0.09, gx + dx, 5.66, 1.30, mat, col, seg=26, r2=0.055)
        cyl(f"E_Gas_{label}_Neck", 0.030, 0.08, gx + dx, 5.66, 1.37, M["brass_dark"], col, seg=14)
        cyl(f"E_Gas_{label}_Regulator", 0.045, 0.07, gx + dx, 5.66, 1.44, M["steel_dark"], col, seg=16)
        cyl(f"E_Gas_{label}_Gauge", 0.032, 0.016, gx + dx, 5.62, 1.47, M["label_white"], col,
            rot=(math.pi / 2, 0, 0), seg=18)
        tor(f"E_Gas_{label}_Chain", 0.105, 0.008, gx + dx, 5.66, 0.95, M["steel_galv"], col,
            maj=22, minr=4)
        box(f"E_Gas_{label}_Label", 0.10, 0.008, 0.12, gx + dx, 5.555, 1.02, M["label_white"], col)
        text(f"E_Gas_{label}_LabelText", label, 0.045, gx + dx, 5.548, 1.02, M["label_black"], col)
    box("E_Gas_Rack_Sign", 0.36, 0.012, 0.16, gx, 5.555, 1.85, M["safety_yellow"], col)
    text("E_Gas_Rack_SignText", "GAS  CYLINDERS  —  CHAINED", 0.014, gx, 5.548, 1.85,
         M["label_black"], col)

    # compressed-air drop for the rolling line
    pipe_run("E_Air_Line",
             [(-8.30, 5.40, 3.36), (-8.30, 2.40, 3.36), (-8.30, 1.30, 2.40),
              (-8.30, 1.30, 1.10), (-8.30, -1.10, 1.10), (-7.60, -1.60, 1.10)],
             0.020, M["steel_galv"], col, seg=10)
    cyl("E_Air_Drop_Valve", 0.030, 0.05, -7.60, -1.60, 1.05, M["plastic_blue"], col, seg=14)
    for i, dx in enumerate((0.0,)):
        cyl(f"E_Air_Coupling_{i+1}", 0.020, 0.04, -7.60, -1.60, 0.99, M["brass"], col, seg=12)


def _tray(name, x0, x1, y, z, M, col, axis="X", width=0.24):
    if axis == "X":
        box(f"{name}_Rail_A", x1 - x0, 0.03, 0.03, (x0 + x1) / 2, y - width / 2, z,
            M["steel_galv"], col)
        box(f"{name}_Rail_B", x1 - x0, 0.03, 0.03, (x0 + x1) / 2, y + width / 2, z,
            M["steel_galv"], col)
        n = max(2, int((x1 - x0) / 0.40))
        for i in range(n + 1):
            box(f"{name}_Rung_{i+1}", 0.03, width, 0.02, x0 + (x1 - x0) * i / n, y, z - 0.01,
                M["steel_galv"], col)
        for i in range(max(2, int((x1 - x0) / 1.8) + 1)):
            hx = x0 + (x1 - x0) * i / max(1, int((x1 - x0) / 1.8))
            cyl_between(f"{name}_Hanger_{i+1}", (hx, y, 4.58), (hx, y, z + 0.02), 0.008,
                        M["steel_galv"], col, seg=6)
    else:
        box(f"{name}_Rail_A", 0.03, x1 - x0, 0.03, y - width / 2, (x0 + x1) / 2, z,
            M["steel_galv"], col)
        box(f"{name}_Rail_B", 0.03, x1 - x0, 0.03, y + width / 2, (x0 + x1) / 2, z,
            M["steel_galv"], col)
        n = max(2, int((x1 - x0) / 0.40))
        for i in range(n + 1):
            box(f"{name}_Rung_{i+1}", width, 0.03, 0.02, y, x0 + (x1 - x0) * i / n, z - 0.01,
                M["steel_galv"], col)
        for i in range(max(2, int((x1 - x0) / 1.8) + 1)):
            hy = x0 + (x1 - x0) * i / max(1, int((x1 - x0) / 1.8))
            cyl_between(f"{name}_Hanger_{i+1}", (y, hy, 4.58), (y, hy, z + 0.02), 0.008,
                        M["steel_galv"], col, seg=6)


def _cable_trays(M, col):
    _tray("E_Tray_Rear", -8.30, 8.30, 5.55, 3.38, M, col, axis="X")
    _tray("E_Tray_Right", -5.40, 5.30, 8.62, 3.38, M, col, axis="Y")
    _tray("E_Tray_Left", -5.40, 1.20, -8.32, 3.38, M, col, axis="Y")
    _tray("E_Tray_Mid", 1.10, 8.55, -1.10, 3.38, M, col, axis="X")

    drops = [
        ("VIM", [(-6.85, 5.55, 3.36), (-6.85, 4.75, 3.05), (-6.85, 4.30, 2.72)]),
        ("TEM", [(-1.70, 5.55, 3.36), (-1.70, 5.15, 3.02), (-1.70, 4.80, 2.86)]),
        ("XRD", [(1.48, 5.55, 3.36), (1.48, 4.95, 2.95), (1.48, 4.10, 2.55)]),
        ("Prep", [(2.35, -1.10, 3.36), (2.35, -1.55, 3.10), (2.35, -2.10, 2.20)]),
        ("Coater", [(4.33, -1.10, 3.36), (4.33, -1.55, 3.05), (4.33, -2.30, 2.05)]),
        ("Micro", [(6.15, -1.10, 3.36), (6.15, 0.20, 3.10), (6.15, 1.00, 2.55)]),
        ("Island", [(6.35, -1.10, 3.36), (6.35, -1.50, 3.05), (6.35, -1.70, 2.20)]),
        ("Mill", [(-8.32, -1.90, 3.36), (-8.32, -1.90, 2.60), (-7.60, -2.40, 2.35)]),
    ]
    for name, pts in drops:
        cable_run(f"E_Drop_{name}", pts, 0.020, M["cable_black"], col)
        cyl(f"E_Drop_{name}_Gland", 0.030, 0.06, pts[-1][0], pts[-1][1], pts[-1][2],
            M["steel_galv"], col, seg=12)


def _outlets(M, col):
    # rear wall outlets below the window sills
    xs = (-8.40, -7.00, -5.70, -3.90, -2.30, -0.95, 0.35, 1.60, 2.85, 3.60,
          4.90, 6.10, 7.30, 8.40)
    for i, x in enumerate(xs):
        box(f"E_Outlet_Rear_{i+1}_Plate", 0.14, 0.018, 0.16, x, WALL_REAR - 0.010, 0.34,
            M["plastic_white"], col, bevel=0.003)
        for k in (-1, 1):
            box(f"E_Outlet_Rear_{i+1}_Socket_{'L' if k < 0 else 'R'}", 0.045, 0.008, 0.075,
                x + k * 0.033, WALL_REAR - 0.020, 0.34, M["plastic_black"], col)
    ys = (-5.10, -3.90, -2.70, -1.50, -0.30, 0.90, 2.10, 3.30, 4.50)
    for i, y in enumerate(ys):
        box(f"E_Outlet_Right_{i+1}_Plate", 0.018, 0.14, 0.16, WALL_RIGHT - 0.010, y, 0.34,
            M["plastic_white"], col, bevel=0.003)
        for k in (-1, 1):
            box(f"E_Outlet_Right_{i+1}_Socket_{'F' if k < 0 else 'B'}", 0.008, 0.045, 0.075,
                WALL_RIGHT - 0.020, y + k * 0.033, 0.34, M["plastic_black"], col)
    # floor boxes for the benches
    for i, (x, y) in enumerate(((2.00, -1.95), (6.30, -1.55), (-0.20, 2.10))):
        box(f"E_FloorBox_{i+1}_Lid", 0.24, 0.24, 0.010, x, y, 0.020, M["steel_brushed"], col,
            bevel=0.003)
        box(f"E_FloorBox_{i+1}_Seam", 0.18, 0.006, 0.006, x, y, 0.027, M["steel_dark"], col)
        cyl(f"E_FloorBox_{i+1}_Cable", 0.014, 0.30, x + 0.06, y + 0.06, 0.10,
            M["cable_black"], col, rot=(0.3, 0.2, 0), seg=8)


def _zone_signs(M, col):
    signs = (
        ("ZONE 1", "VACUUM  MELTING", -6.55, 0.75, "1"),
        ("ZONE 2", "HOT  ROLLING", -3.10, 0.75, "2"),
        ("ZONE 3", "CHARACTERIZATION", 0.70, 0.75, "3"),
        ("ZONE 4", "SPECIMEN  PREPARATION", 3.55, 0.75, "4"),
        ("ZONE 5", "ANALYSIS", 6.55, 0.75, "5"),
    )
    for i, (head, body, x, y, num) in enumerate(signs):
        box(f"E_Sign_{i+1}_Panel", 1.10, 0.06, 0.30, x, y, 3.28, M["paint_navy"], col,
            bevel=0.005)
        box(f"E_Sign_{i+1}_Accent", 0.06, 0.062, 0.30, x - 0.52, y, 3.28, M["safety_yellow"], col)
        text(f"E_Sign_{i+1}_Head", head, 0.038, x + 0.04, y - 0.036, 3.36, M["safety_yellow"], col)
        text(f"E_Sign_{i+1}_Body", body, 0.026, x + 0.04, y - 0.036, 3.22, M["label_white"], col)
        cyl(f"E_Sign_{i+1}_RodA", 0.008, 1.18, x - 0.36, y, 4.02, M["steel_galv"], col, seg=6)
        cyl(f"E_Sign_{i+1}_RodB", 0.008, 1.18, x + 0.36, y, 4.02, M["steel_galv"], col, seg=6)

    # lounge sign, hung inside the think-room
    box("E_Sign_Lounge_Panel", 0.92, 0.05, 0.26, 6.75, 2.80, 3.05, M["wood_walnut"], col,
        bevel=0.005)
    text("E_Sign_Lounge_Head", "REST  &  THINK", 0.036, 6.75, 2.772, 3.11, M["label_white"], col)
    text("E_Sign_Lounge_Body", "ZONE 6  ·  QUIET  ROOM", 0.020, 6.75, 2.772, 2.99,
         M["safety_yellow"], col)
    cyl("E_Sign_Lounge_RodA", 0.007, 1.30, 6.38, 2.80, 3.85, M["steel_galv"], col, seg=6)
    cyl("E_Sign_Lounge_RodB", 0.007, 1.30, 7.12, 2.80, 3.85, M["steel_galv"], col, seg=6)


def _waste(M, col, stat):
    wx, wy = 0.85, -4.12
    box("E_Waste_Base", 0.90, 0.46, 0.05, wx, wy, 0.025, M["steel_dark"], col, bevel=0.004)
    for i, (dx, mat, label) in enumerate(((-0.24, M["paint_blue"], "METAL"),
                                          (0.02, M["paint_gray"], "WASTE"),
                                          (0.28, M["safety_yellow"], "SOLVENT"))):
        cyl(f"E_Waste_Bin_{i+1}", 0.105, 0.56, wx + dx, wy, 0.33, mat, col, seg=24)
        cyl(f"E_Waste_Bin_{i+1}_Lid", 0.108, 0.03, wx + dx, wy, 0.615, M["steel_dark"], col, seg=24)
        box(f"E_Waste_Bin_{i+1}_Label", 0.10, 0.008, 0.10, wx + dx, wy - 0.107, 0.40,
            M["label_white"], col)
        text(f"E_Waste_Bin_{i+1}_Text", label, 0.014, wx + dx, wy - 0.114, 0.40,
             M["label_black"], col)
    # fire blanket pouch on the prep bench end
    box("E_FireBlanket_Pouch", 0.30, 0.12, 0.42, 4.42, -2.42, 1.22, M["fire_red"], col,
        bevel=0.004)
    text("E_FireBlanket_Text", "FIRE", 0.024, 4.42, -2.486, 1.28, M["label_white"], col)
    text("E_FireBlanket_Sub", "BLANKET", 0.014, 4.42, -2.486, 1.20, M["label_white"], col)


def build_infrastructure(M, safety, electrical, labels):
    fire = ensure_collection("INFRA_Fire_Safety", safety)
    ppe = ensure_collection("INFRA_PPE_FirstAid", safety)
    power = ensure_collection("INFRA_Electrical", electrical)
    trays = ensure_collection("INFRA_Cable_Trays", electrical)
    signs = ensure_collection("INFRA_Zone_Signs", labels)
    waste = ensure_collection("INFRA_Waste", safety)

    _extinguisher(M, fire, -2.55, 5.70, "S_Ext_A")
    _extinguisher(M, fire, -8.55, -1.15, "S_Ext_B")
    _extinguisher(M, fire, 4.32, -1.72, "S_Ext_C", stand=True)
    _shower_eyewash(M, fire)
    _ppe(M, ppe, ppe)
    _electrical(M, power, electrical)
    _cable_trays(M, trays)
    _outlets(M, power)
    _zone_signs(M, signs)
    _waste(M, waste, waste)

    r1 = assembly("ASM_FireSafety", safety, (0.0, 0.0, 0.0))
    r2 = assembly("ASM_Electrical", electrical, (0.0, 0.0, 0.0))
    r3 = assembly("ASM_ZoneSigns", labels, (0.0, 0.0, 0.0))
    for col, root in ((fire, r1), (ppe, r1), (waste, r1), (power, r2), (trays, r2), (signs, r3)):
        parent_all(col, root)
