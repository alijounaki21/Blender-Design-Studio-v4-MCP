"""Zone 4 — specimen preparation: cutting, mounting, grinding/polishing, coating, fume hood."""

import math
import bpy
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

OX, OY = 2.35, -2.85
TOP_Z = 0.90


def _bench(M, prep):
    bench = ensure_collection("PREP_Bench", prep)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel, rot=rot)

    bx("D_Bench_Top", 4.40, 0.94, 0.06, 0.0, 0.0, TOP_Z - 0.03, M["worktop"], bench, bevel=0.008)
    bx("D_Bench_BackSplash", 4.40, 0.03, 0.52, 0.0, 0.475, TOP_Z + 0.26, M["steel_galv"], bench)
    for i, lx in enumerate((-2.08, -0.70, 0.70, 2.08)):
        for s in (-1, 1):
            bx(f"D_Bench_Leg_{i+1}{'F' if s < 0 else 'B'}", 0.06, 0.06, 0.84,
               lx, s * 0.40, 0.44, M["steel_painted"], bench)
            bx(f"D_Bench_Foot_{i+1}{'F' if s < 0 else 'B'}", 0.13, 0.13, 0.025,
               lx, s * 0.40, 0.045, M["steel_dark"], bench)
    for s in (-1, 1):
        bx(f"D_Bench_Stretcher_{'F' if s < 0 else 'B'}", 4.30, 0.04, 0.05, 0.0, s * 0.40, 0.18,
           M["steel_painted"], bench)
    # under-bench drawer units
    for i, lx in enumerate((-1.75, -0.55, 0.65, 1.75)):
        bx(f"D_Cabinet_{i+1}", 0.92, 0.80, 0.74, lx, 0.02, 0.47, M["paint_gray"], bench, bevel=0.006)
        for k in range(3):
            bx(f"D_Cabinet_{i+1}_Drawer_{k+1}", 0.84, 0.02, 0.19, lx, -0.395, 0.72 - k * 0.22,
               M["paint_cream"], bench, bevel=0.004)
            cyl(f"D_Cabinet_{i+1}_Handle_{k+1}", 0.012, 0.20, OX + lx, OY - 0.412,
                0.72 - k * 0.22, M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)
    # power strip and sockets
    bx("D_Bench_PowerStrip", 0.80, 0.06, 0.045, -0.10, 0.44, TOP_Z + 0.02, M["plastic_white"], bench)
    for i in range(6):
        bx(f"D_Bench_PowerSocket_{i+1}", 0.055, 0.02, 0.028, -0.42 + i * 0.13, 0.405,
           TOP_Z + 0.02, M["plastic_black"], bench)
    # overhead reagent shelf
    bx("D_Shelf", 4.10, 0.30, 0.035, 0.0, 0.34, 1.92, M["steel_galv"], bench, bevel=0.004)
    for i, lx in enumerate((-1.95, -0.65, 0.65, 1.95)):
        bx(f"D_Shelf_Bracket_{i+1}", 0.04, 0.28, 0.14, lx, 0.34, 1.83, M["steel_dark"], bench)
    for i in range(9):
        lx = -1.90 + i * 0.46
        bx(f"D_Shelf_Box_{i+1}", 0.20, 0.22, 0.10, lx, 0.34, 1.99, M["label_white"], bench, bevel=0.003)
        bx(f"D_Shelf_BoxLabel_{i+1}", 0.12, 0.01, 0.04, lx, 0.228, 1.99, M["label_black"], bench)
    for i, lx in enumerate((1.60, 1.72, 1.84)):
        cyl(f"D_Shelf_Bottle_{i+1}", 0.030, 0.13, OX + lx, OY + 0.34, 2.00, M["glass_green"],
            bench, seg=18)
        cyl(f"D_Shelf_BottleCap_{i+1}", 0.022, 0.020, OX + lx, OY + 0.34, 2.075,
            M["plastic_black"], bench, seg=14)
    # bench plate
    bx("D_Bench_Plate", 0.46, 0.015, 0.10, -2.20, 0.0, 0.80, M["label_white"], bench)
    text("D_Bench_Plate_Title", "SPECIMEN  PREPARATION", 0.023, OX - 2.21, OY, 0.815,
         M["label_black"], bench, normal=(-1, 0, 0))
    text("D_Bench_Plate_Sub", "CUT  ·  MOUNT  ·  GRIND  ·  POLISH  ·  COAT", 0.014,
         OX - 2.21, OY, 0.778, M["label_black"], bench, normal=(-1, 0, 0))
    return bench


def _cutter(M, prep):
    col = ensure_collection("PREP_Cutting", prep)
    cx, cy0 = -1.62, 0.0

    def bx(name, sx, sy, sz, lx, ly, lz, mat, c, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, c, bevel=bevel, rot=rot)

    bx("D_Cut_Base", 0.56, 0.54, 0.26, cx, cy0, TOP_Z + 0.13, M["paint_gray"], col, bevel=0.010)
    bx("D_Cut_Plinth", 0.60, 0.58, 0.03, cx, cy0, TOP_Z + 0.015, M["steel_dark"], col)
    bx("D_Cut_Chamber", 0.50, 0.46, 0.32, cx, cy0 + 0.02, TOP_Z + 0.42, M["paint_gray"], col, bevel=0.008)
    bx("D_Cut_Chamber_Glass", 0.012, 0.40, 0.26, cx - 0.255, cy0 + 0.02, TOP_Z + 0.42,
       M["glass"], col)
    bx("D_Cut_Chamber_Frame", 0.014, 0.42, 0.28, cx - 0.262, cy0 + 0.02, TOP_Z + 0.42,
       M["steel_dark"], col)
    bx("D_Cut_Hood", 0.36, 0.32, 0.10, cx, cy0 + 0.02, TOP_Z + 0.63, M["steel_dark"], col, bevel=0.008)
    # blade: disc in the XZ plane, axis Y
    cyl("D_Cut_Wheel", 0.155, 0.008, OX + cx, OY + cy0 + 0.02, TOP_Z + 0.46, M["steel_dark"], col,
        rot=(math.pi / 2, 0, 0), seg=44)
    torus("D_Cut_Wheel_Rim", 0.150, 0.012, OX + cx, OY + cy0 + 0.02, TOP_Z + 0.46,
          M["rubber_gray"], col, rot=(math.pi / 2, 0, 0), maj=44, minr=6)
    cyl("D_Cut_Wheel_Hub", 0.032, 0.034, OX + cx, OY + cy0 + 0.02, TOP_Z + 0.46,
        M["steel_galv"], col, rot=(math.pi / 2, 0, 0), seg=20)
    for i in range(6):
        a = 2 * math.pi * i / 6
        bx(f"D_Cut_WheelHole_{i+1}", 0.030, 0.012, 0.030,
           cx + 0.075 * math.cos(a), cy0 + 0.02, TOP_Z + 0.46 + 0.075 * math.sin(a),
           M["steel_galv"], col, rot=(0, -a, 0))
    # vice
    bx("D_Cut_Vice_Jaw_F", 0.12, 0.09, 0.12, cx, cy0 - 0.12, TOP_Z + 0.33, M["steel_dark"], col, bevel=0.005)
    bx("D_Cut_Vice_Jaw_B", 0.12, 0.09, 0.12, cx, cy0 + 0.13, TOP_Z + 0.33, M["steel_dark"], col, bevel=0.005)
    cyl("D_Cut_Vice_Screw", 0.018, 0.28, OX + cx, OY + cy0 + 0.27, TOP_Z + 0.33,
        M["steel_polished"], col, rot=(math.pi / 2, 0, 0), seg=14)
    cyl("D_Cut_Vice_Handle", 0.010, 0.16, OX + cx, OY + cy0 + 0.42, TOP_Z + 0.33,
        M["steel_galv"], col, rot=(0, math.pi / 2, 0), seg=10)
    # coolant
    pipe_run("D_Cut_Coolant_Line",
             [(OX + cx + 0.24, OY + cy0 + 0.26, TOP_Z + 0.28),
              (OX + cx + 0.24, OY + cy0 + 0.26, TOP_Z + 0.52),
              (OX + cx + 0.17, OY + cy0 + 0.14, TOP_Z + 0.55),
              (OX + cx + 0.06, OY + cy0 + 0.04, TOP_Z + 0.51)],
             0.008, M["hose_blue"], col, seg=8)
    cyl("D_Cut_Coolant_Valve", 0.018, 0.025, OX + cx + 0.24, OY + cy0 + 0.26, TOP_Z + 0.36,
        M["plastic_blue"], col, seg=12)
    # controls
    bx("D_Cut_ControlPanel", 0.22, 0.02, 0.13, cx - 0.18, cy0 - 0.285, TOP_Z + 0.21,
       M["steel_dark"], col)
    cyl("D_Cut_PowerKnob", 0.025, 0.020, OX + cx - 0.22, OY + cy0 - 0.30, TOP_Z + 0.21,
        M["plastic_black"], col, rot=(math.pi / 2, 0, 0), seg=16)
    cyl("D_Cut_EStop", 0.030, 0.025, OX + cx - 0.14, OY + cy0 - 0.30, TOP_Z + 0.21,
        M["plastic_red"], col, rot=(math.pi / 2, 0, 0), seg=16)
    cyl("D_Cut_GreenLamp", 0.010, 0.010, OX + cx - 0.20, OY + cy0 - 0.30, TOP_Z + 0.265,
        M["led_green"], col, rot=(math.pi / 2, 0, 0), seg=10)
    bx("D_Cut_SplashTray", 0.54, 0.52, 0.025, cx, cy0 + 0.02, TOP_Z + 0.275, M["steel_galv"], col)
    text("D_Cut_Label", "ABRASIVE  CUT-OFF", 0.017, OX + cx - 0.16, OY + cy0 - 0.302,
         TOP_Z + 0.155, M["label_white"], col)
    return col


def _mounter(M, prep):
    col = ensure_collection("PREP_Mounting", prep)
    mx, my0 = -0.72, 0.0

    def bx(name, sx, sy, sz, lx, ly, lz, mat, c, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, c, bevel=bevel, rot=rot)

    bx("D_Mount_Base", 0.38, 0.38, 0.36, mx, my0, TOP_Z + 0.18, M["paint_gray"], col, bevel=0.008)
    bx("D_Mount_Plinth", 0.42, 0.42, 0.03, mx, my0, TOP_Z + 0.015, M["steel_dark"], col)
    cyl("D_Mount_Column", 0.080, 0.48, OX + mx, OY + my0, TOP_Z + 0.60, M["steel_polished"], col, seg=24)
    bx("D_Mount_Head", 0.28, 0.26, 0.14, mx, my0, TOP_Z + 0.88, M["paint_gray"], col, bevel=0.008)
    cyl("D_Mount_Plunger", 0.048, 0.18, OX + mx, OY + my0, TOP_Z + 0.73, M["steel_polished"], col, seg=18)
    cyl_between("D_Mount_Lever", (OX + mx + 0.09, OY + my0, TOP_Z + 0.93),
                (OX + mx + 0.38, OY + my0, TOP_Z + 0.79), 0.015, M["steel_dark"], col, seg=10)
    sphere("D_Mount_LeverKnob", 0.030, OX + mx + 0.39, OY + my0, TOP_Z + 0.785,
           M["plastic_black"], col, seg=14, rings=7)
    bx("D_Mount_Display", 0.13, 0.02, 0.08, mx - 0.11, my0 - 0.195, TOP_Z + 0.25,
       M["screen_dark"], col)
    text("D_Mount_Temp", "180 °C", 0.024, OX + mx - 0.11, OY + my0 - 0.208, TOP_Z + 0.25,
         M["led_red"], col)
    for i in range(3):
        cyl(f"D_Mount_Button_{i+1}", 0.011, 0.012, OX + mx + 0.02 + i * 0.05,
            OY + my0 - 0.195, TOP_Z + 0.17, M["plastic_black"], col,
            rot=(math.pi / 2, 0, 0), seg=10)
    # mould cylinder on the platen
    cyl("D_Mount_Mould", 0.055, 0.10, OX + mx, OY + my0, TOP_Z + 0.42, M["steel_polished"], col, seg=24)
    cyl("D_Mount_MouldCap", 0.060, 0.02, OX + mx, OY + my0, TOP_Z + 0.48, M["steel_dark"], col, seg=24)
    return col


def _polisher(M, prep):
    col = ensure_collection("PREP_Polishing", prep)
    gx, gy0 = 0.28, 0.02

    def bx(name, sx, sy, sz, lx, ly, lz, mat, c, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, c, bevel=bevel, rot=rot)

    bx("D_Polish_Base", 0.72, 0.80, 0.28, gx, gy0, TOP_Z + 0.14, M["paint_gray"], col, bevel=0.010)
    bx("D_Polish_Plinth", 0.76, 0.84, 0.03, gx, gy0, TOP_Z + 0.015, M["steel_dark"], col)
    bx("D_Polish_SplashBack", 0.03, 0.78, 0.30, gx + 0.34, gy0, TOP_Z + 0.44, M["steel_galv"], col)
    bx("D_Polish_SplashSide_B", 0.66, 0.03, 0.26, gx, gy0 + 0.39, TOP_Z + 0.42,
       M["steel_galv"], col)
    # low front lip only, so the wheels stay visible
    bx("D_Polish_SplashSide_F", 0.66, 0.03, 0.055, gx, gy0 - 0.39, TOP_Z + 0.325,
       M["steel_galv"], col)
    # two discs along X
    for i, (dx, pad) in enumerate(((-0.17, M["rubber_gray"]), (0.17, M["paint_cream"]))):
        cyl(f"D_Polish_Disc_{i+1}", 0.145, 0.028, OX + gx + dx, OY + gy0, TOP_Z + 0.30,
            M["steel_dark"], col, seg=40)
        cyl(f"D_Polish_Pad_{i+1}", 0.140, 0.012, OX + gx + dx, OY + gy0, TOP_Z + 0.320,
            pad, col, seg=40)
        torus(f"D_Polish_Disc_Rim_{i+1}", 0.142, 0.010, OX + gx + dx, OY + gy0, TOP_Z + 0.30,
              M["steel_galv"], col, maj=40, minr=5)
        cyl(f"D_Polish_Disc_Hub_{i+1}", 0.026, 0.042, OX + gx + dx, OY + gy0, TOP_Z + 0.30,
            M["steel_galv"], col, seg=16)
    # specimen holder with weights resting on the left disc
    cyl("D_Polish_Holder", 0.060, 0.020, OX + gx - 0.17, OY + gy0, TOP_Z + 0.335,
        M["aluminum"], col, seg=24)
    for i in range(3):
        cyl(f"D_Polish_Weight_{i+1}", 0.052, 0.030, OX + gx - 0.17, OY + gy0,
            TOP_Z + 0.360 + i * 0.032, M["steel_brushed"], col, seg=24)
    cyl("D_Polish_WeightPost", 0.012, 0.14, OX + gx - 0.17, OY + gy0, TOP_Z + 0.40,
        M["chrome"], col, seg=10)
    # water tap
    pipe_run("D_Polish_WaterLine",
             [(OX + gx + 0.30, OY + gy0 - 0.36, TOP_Z + 0.10),
              (OX + gx + 0.30, OY + gy0 - 0.36, TOP_Z + 0.66),
              (OX + gx + 0.30, OY + gy0 - 0.10, TOP_Z + 0.66),
              (OX + gx + 0.24, OY + gy0 - 0.16, TOP_Z + 0.60)],
             0.012, M["chrome"], col, seg=10)
    cyl("D_Polish_WaterValve", 0.020, 0.030, OX + gx + 0.30, OY + gy0 - 0.36, TOP_Z + 0.48,
        M["plastic_blue"], col, seg=12)
    cyl("D_Polish_WaterValve_Handle", 0.008, 0.09, OX + gx + 0.30, OY + gy0 - 0.36,
        TOP_Z + 0.50, M["steel_galv"], col, rot=(0, math.pi / 2, 0), seg=8)
    # control panel
    bx("D_Polish_Panel", 0.22, 0.02, 0.16, gx - 0.28, gy0 - 0.405, TOP_Z + 0.22,
       M["steel_dark"], col)
    for i, dx in enumerate((-0.06, 0.0, 0.06)):
        cyl(f"D_Polish_Knob_{i+1}", 0.022, 0.020, OX + gx - 0.28 + dx, OY + gy0 - 0.42,
            TOP_Z + 0.22, M["plastic_black"], col, rot=(math.pi / 2, 0, 0), seg=14)
    bx("D_Polish_SpeedDisplay", 0.11, 0.01, 0.05, gx - 0.28, gy0 - 0.425, TOP_Z + 0.31,
       M["screen_dark"], col)
    text("D_Polish_SpeedValue", "300", 0.022, OX + gx - 0.28, OY + gy0 - 0.432,
         TOP_Z + 0.31, M["led_green"], col)
    text("D_Polish_SpeedUnit", "rpm", 0.011, OX + gx - 0.22, OY + gy0 - 0.432,
         TOP_Z + 0.31, M["label_white"], col)
    text("D_Polish_Label", "GRINDER  /  POLISHER", 0.017, OX + gx - 0.28, OY + gy0 - 0.432,
         TOP_Z + 0.11, M["label_white"], col)
    # consumable stacks
    for i in range(4):
        cyl(f"D_GrindingDisc_{i+1}", 0.105, 0.008, OX + gx + 0.52, OY + gy0 + 0.20,
            TOP_Z + 0.008 + i * 0.010, M["rubber_gray"], col, seg=28)
    for i in range(3):
        cyl(f"D_PolishingPad_{i+1}", 0.100, 0.010, OX + gx + 0.52, OY + gy0 + 0.36,
            TOP_Z + 0.008 + i * 0.012, M["paint_cream"], col, seg=28)
    return col


def _ultrasonic(M, prep):
    col = ensure_collection("PREP_Ultrasonic", prep)
    ux, uy = 1.28, 0.04

    def bx(name, sx, sy, sz, lx, ly, lz, mat, c, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, c, bevel=bevel, rot=rot)

    bx("D_Ultrasonic_Tank", 0.44, 0.32, 0.20, ux, uy, TOP_Z + 0.11, M["steel_brushed"], col, bevel=0.008)
    bx("D_Ultrasonic_Basket", 0.34, 0.22, 0.10, ux, uy, TOP_Z + 0.16, M["steel_galv"], col)
    for i in range(3):
        bx(f"D_Ultrasonic_BasketHandle_{i+1}", 0.06, 0.02, 0.10, ux - 0.12 + i * 0.12,
           uy - 0.12, TOP_Z + 0.22, M["steel_galv"], col)
    bx("D_Ultrasonic_Lid", 0.44, 0.32, 0.025, ux, uy, TOP_Z + 0.225, M["steel_brushed"], col, bevel=0.005)
    bx("D_Ultrasonic_LidHandle", 0.10, 0.03, 0.025, ux, uy - 0.10, TOP_Z + 0.245,
       M["plastic_black"], col)
    bx("D_Ultrasonic_Panel", 0.44, 0.02, 0.07, ux, uy - 0.17, TOP_Z + 0.075, M["steel_dark"], col)
    for i in range(3):
        cyl(f"D_Ultrasonic_Button_{i+1}", 0.010, 0.010, OX + ux - 0.14 + i * 0.06,
            OY + uy - 0.185, TOP_Z + 0.075, M["plastic_black"], col,
            rot=(math.pi / 2, 0, 0), seg=10)
    bx("D_Ultrasonic_Display", 0.10, 0.01, 0.04, ux + 0.10, uy - 0.185, TOP_Z + 0.075,
       M["screen_dark"], col)
    text("D_Ultrasonic_Time", "12:00", 0.020, OX + ux + 0.10, OY + uy - 0.192, TOP_Z + 0.075,
         M["led_green"], col)
    return col


def _coater(M, prep):
    """Compact sputter / carbon coater for TEM specimen preparation."""
    col = ensure_collection("PREP_Coater", prep)
    cx, cy0 = 1.98, 0.02

    def bx(name, sx, sy, sz, lx, ly, lz, mat, c, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, c, bevel=bevel, rot=rot)

    bx("D_Coater_Base", 0.46, 0.40, 0.26, cx, cy0, TOP_Z + 0.13, M["paint_graphite"], col, bevel=0.010)
    bx("D_Coater_Plinth", 0.50, 0.44, 0.025, cx, cy0, TOP_Z + 0.012, M["steel_dark"], col)
    # top deck with chamber
    bx("D_Coater_Deck", 0.46, 0.40, 0.03, cx, cy0, TOP_Z + 0.275, M["steel_brushed"], col)
    cyl("D_Coater_ChamberBase", 0.155, 0.035, OX + cx, OY + cy0, TOP_Z + 0.305,
        M["steel_dark"], col, seg=36)
    torus("D_Coater_ChamberBaseRing", 0.158, 0.012, OX + cx, OY + cy0, TOP_Z + 0.322,
          M["brass"], col, maj=36, minr=5)
    # bell jar
    cyl("D_Coater_BellJar", 0.148, 0.28, OX + cx, OY + cy0, TOP_Z + 0.46, M["glass"], col, seg=36)
    cyl("D_Coater_TopPlate", 0.165, 0.035, OX + cx, OY + cy0, TOP_Z + 0.615, M["steel_brushed"], col, seg=36)
    cyl("D_Coater_TopKnob", 0.035, 0.05, OX + cx, OY + cy0, TOP_Z + 0.655, M["plastic_black"], col, seg=16)
    # electrodes + target visible through the jar
    cyl("D_Coater_Target", 0.055, 0.010, OX + cx, OY + cy0, TOP_Z + 0.55, M["copper"], col, seg=24)
    cyl("D_Coater_Shutter", 0.070, 0.006, OX + cx - 0.05, OY + cy0, TOP_Z + 0.52,
        M["steel_dark"], col, seg=24)
    cyl("D_Coater_Stage", 0.070, 0.012, OX + cx, OY + cy0, TOP_Z + 0.36, M["steel_polished"], col, seg=28)
    bx("D_Coater_Sample", 0.030, 0.030, 0.004, cx, cy0, TOP_Z + 0.368, M["steel_polished"], col)
    # front panel: gauge, timer, current knob
    bx("D_Coater_Panel", 0.42, 0.02, 0.20, cx, cy0 - 0.205, TOP_Z + 0.15, M["steel_dark"], col)
    cyl("D_Coater_Gauge", 0.045, 0.020, OX + cx - 0.12, OY + cy0 - 0.218, TOP_Z + 0.19,
        M["label_white"], col, rot=(math.pi / 2, 0, 0), seg=24)
    torus("D_Coater_GaugeRim", 0.047, 0.007, OX + cx - 0.12, OY + cy0 - 0.228, TOP_Z + 0.19,
          M["chrome"], col, rot=(math.pi / 2, 0, 0), maj=24, minr=4)
    bx("D_Coater_GaugeNeedle", 0.005, 0.004, 0.030, cx - 0.12, cy0 - 0.232, TOP_Z + 0.202,
       M["label_black"], col)
    text("D_Coater_GaugeLabel", "10⁻² mbar", 0.009, OX + cx - 0.12, OY + cy0 - 0.232,
         TOP_Z + 0.155, M["label_white"], col)
    bx("D_Coater_TimerDisplay", 0.10, 0.01, 0.05, cx + 0.10, cy0 - 0.218, TOP_Z + 0.19,
       M["screen_dark"], col)
    text("D_Coater_Timer", "60 s", 0.020, OX + cx + 0.10, OY + cy0 - 0.225, TOP_Z + 0.19,
         M["led_amber"], col)
    cyl("D_Coater_CurrentKnob", 0.028, 0.022, OX + cx + 0.10, OY + cy0 - 0.218, TOP_Z + 0.11,
        M["plastic_black"], col, rot=(math.pi / 2, 0, 0), seg=16)
    cyl("D_Coater_Button", 0.014, 0.014, OX + cx + 0.18, OY + cy0 - 0.218, TOP_Z + 0.11,
        M["led_green"], col, rot=(math.pi / 2, 0, 0), seg=12)
    text("D_Coater_Label", "SPUTTER  /  CARBON  COATER", 0.012, OX + cx, OY + cy0 - 0.225,
         TOP_Z + 0.055, M["label_white"], col)
    # vacuum line to a small pump on the floor
    pipe_run("D_Coater_VacLine",
             [(OX + cx + 0.15, OY + cy0 + 0.02, TOP_Z + 0.30),
              (OX + cx + 0.30, OY + cy0 + 0.10, TOP_Z + 0.20),
              (OX + cx + 0.34, OY + cy0 + 0.20, 0.40),
              (OX + cx + 0.34, OY + cy0 + 0.24, 0.12)],
             0.018, M["steel_galv"], col, seg=8)
    bx("D_Coater_Pump", 0.30, 0.26, 0.24, cx + 0.40, cy0 + 0.34, 0.14, M["paint_graphite"], col,
       bevel=0.005)
    grille("D_Coater_Pump_Grille", 0.20, 0.02, 0.14, OX + cx + 0.40, OY + cy0 + 0.205, 0.14,
           M["steel_dark"], col, count=4, axis="Z")
    # argon cylinder beside the bench
    ax, ay = 2.55, 0.34
    cyl("D_Argon_Cylinder", 0.115, 1.10, OX + ax, OY + ay, 0.55, M["paint_teal"], col, seg=28)
    cyl("D_Argon_Shoulder", 0.115, 0.10, OX + ax, OY + ay, 1.10, M["paint_teal"], col, seg=28, r2=0.075)
    cyl("D_Argon_Neck", 0.035, 0.10, OX + ax, OY + ay, 1.20, M["brass"], col, seg=16)
    cyl("D_Argon_Regulator", 0.055, 0.09, OX + ax, OY + ay, 1.29, M["steel_dark"], col, seg=18)
    cyl("D_Argon_Gauge", 0.040, 0.02, OX + ax, OY + ay - 0.07, 1.32, M["label_white"], col,
        rot=(math.pi / 2, 0, 0), seg=20)
    pipe_run("D_Argon_Line",
             [(OX + ax, OY + ay, 1.28), (OX + ax - 0.10, OY + ay, 1.20),
              (OX + ax - 0.10, OY + ay - 0.20, 1.05), (OX + cx + 0.10, OY + cy0 + 0.10, 1.10)],
             0.008, M["hose_green"], col, seg=8)
    # cylinder restraint chain
    torus("D_Argon_Chain", 0.125, 0.008, OX + ax, OY + ay, 0.85, M["steel_galv"], col,
          maj=24, minr=4)
    return col


def _fume_hood(M, prep):
    """Floor-standing ducted fume hood with sash, sink and interior light."""
    col = ensure_collection("PREP_FumeHood", prep)
    hx, hy = 4.72, -4.42

    def bx(name, sx, sy, sz, lx, ly, lz, mat, c, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, hx + lx, hy + ly, lz, mat, c, bevel=bevel, rot=rot)

    bx("D_Hood_Plinth", 0.96, 0.82, 0.10, 0.0, 0.0, 0.05, M["steel_dark"], col, bevel=0.004)
    bx("D_Hood_Base", 0.92, 0.78, 0.72, 0.0, 0.0, 0.46, M["paint_white_lab"], col, bevel=0.008)
    for i in range(2):
        bx(f"D_Hood_Door_{i+1}", 0.40, 0.02, 0.60, -0.22 + i * 0.44, -0.40, 0.46,
           M["paint_white_shadow"], col, bevel=0.004)
        cyl(f"D_Hood_DoorHandle_{i+1}", 0.012, 0.16, hx - 0.22 + i * 0.44, hy - 0.418, 0.66,
            M["chrome"], col, rot=(0, math.pi / 2, 0), seg=10)
    bx("D_Hood_Worktop", 0.94, 0.80, 0.04, 0.0, 0.0, 0.84, M["worktop"], col, bevel=0.004)
    # side walls + back
    for s in (-1, 1):
        bx(f"D_Hood_Side_{'L' if s < 0 else 'R'}", 0.05, 0.80, 1.42, s * 0.445, 0.0, 1.57,
           M["paint_white_lab"], col)
    bx("D_Hood_Back", 0.90, 0.05, 1.42, 0.0, 0.375, 1.57, M["paint_white_lab"], col)
    bx("D_Hood_Baffle", 0.80, 0.03, 0.90, 0.0, 0.33, 1.42, M["steel_galv"], col)
    for i in range(4):
        bx(f"D_Hood_BaffleSlot_{i+1}", 0.74, 0.01, 0.05, 0.0, 0.315, 1.10 + i * 0.20,
           M["steel_dark"], col)
    # sash: two sliding glass panels
    bx("D_Hood_SashFrame", 0.94, 0.06, 0.06, 0.0, -0.38, 1.62, M["aluminum_dark"], col)
    bx("D_Hood_SashGlass", 0.90, 0.012, 0.78, 0.0, -0.38, 1.20, M["glass"], col)
    bx("D_Hood_SashHandle", 0.24, 0.03, 0.03, 0.0, -0.415, 1.00, M["chrome"], col)
    bx("D_Hood_Header", 0.96, 0.84, 0.10, 0.0, 0.0, 2.32, M["paint_white_lab"], col, bevel=0.006)
    # interior light
    bx("D_Hood_Light", 0.70, 0.08, 0.02, 0.0, 0.10, 2.25, M["led_white"], col)
    # sink + faucet
    bx("D_Hood_Sink", 0.34, 0.28, 0.03, 0.22, 0.16, 0.865, M["steel_brushed"], col)
    bx("D_Hood_SinkBasin", 0.28, 0.22, 0.12, 0.22, 0.16, 0.80, M["steel_dark"], col)
    pipe_run("D_Hood_Faucet",
             [(hx + 0.22, hy + 0.34, 0.87), (hx + 0.22, hy + 0.34, 1.14),
              (hx + 0.22, hy + 0.20, 1.14), (hx + 0.22, hy + 0.20, 1.06)],
             0.012, M["chrome"], col, seg=10)
    cyl("D_Hood_FaucetValve", 0.018, 0.03, hx + 0.22, hy + 0.34, 0.98, M["plastic_blue"], col, seg=12)
    # duct to the ceiling
    cyl("D_Hood_Duct", 0.145, 2.10, hx, hy + 0.10, 3.40, M["steel_galv"], col, seg=24)
    torus("D_Hood_DuctRing", 0.155, 0.014, hx, hy + 0.10, 2.50, M["steel_dark"], col, maj=24, minr=5)
    bx("D_Hood_DuctFan", 0.36, 0.34, 0.26, 0.0, 0.10, 2.62, M["steel_painted"], col, bevel=0.006)
    grille("D_Hood_DuctFan_Grille", 0.28, 0.012, 0.20, hx, hy - 0.075, 2.62,
           M["steel_dark"], col, count=4, axis="Z")
    # label
    bx("D_Hood_Label", 0.42, 0.012, 0.10, 0.0, -0.412, 0.72, M["safety_yellow"], col)
    text("D_Hood_LabelText", "FUME  HOOD", 0.020, hx, hy - 0.420, 0.72, M["label_black"], col)
    return col


def build_prep(M, prep):
    _bench(M, prep)
    _cutter(M, prep)
    _mounter(M, prep)
    _polisher(M, prep)
    _ultrasonic(M, prep)
    _coater(M, prep)
    _fume_hood(M, prep)

    r1 = assembly("ASM_PrepBench", prep, (OX, OY, 0.0))
    r2 = assembly("ASM_AbrasiveCutter", prep, (OX - 1.62, OY, TOP_Z))
    r3 = assembly("ASM_MountingPress", prep, (OX - 0.72, OY, TOP_Z))
    r4 = assembly("ASM_GrinderPolisher", prep, (OX + 0.28, OY, TOP_Z))
    r5 = assembly("ASM_SputterCoater", prep, (OX + 1.98, OY, TOP_Z))
    r6 = assembly("ASM_FumeHood", prep, (4.72, -4.42, 0.0))
    for key, root in (("PREP_Bench", r1), ("PREP_Cutting", r2), ("PREP_Mounting", r3),
                      ("PREP_Polishing", r4), ("PREP_Coater", r5), ("PREP_Ultrasonic", r1),
                      ("PREP_FumeHood", r6)):
        col = bpy.data.collections.get(key)
        if col is not None:
            parent_all(col, root)
