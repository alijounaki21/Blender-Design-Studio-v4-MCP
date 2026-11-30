"""Zone D — metallographic specimen preparation bench."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

OX, OY = 5.55, 0.20
TOP_Z = 0.90


def build_prep(M, prep):
    cutting = ensure_collection("PREP_Cutting", prep)
    polishing = ensure_collection("PREP_Polishing", prep)
    storage = ensure_collection("PREP_Storage", prep)
    bench = ensure_collection("PREP_Bench", prep)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=24, r2=None):
        return cyl(name, r, h, OX + lx, OY + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    # --------------------------------------------------------------- bench
    bx("D_Bench_Top", 0.88, 3.40, 0.06, 0.0, 0.0, TOP_Z - 0.03, M["worktop"], bench, bevel=0.008)
    bx("D_Bench_BackSplash", 0.02, 3.40, 0.55, 0.43, 0.0, TOP_Z + 0.27, M["steel_galv"], bench)
    for i, ly in enumerate((-1.55, 0.0, 1.55)):
        bx(f"D_Bench_Leg_{i+1}", 0.06, 0.06, 0.84, -0.38, ly, 0.44, M["steel_painted"], bench)
        bx(f"D_Bench_Foot_{i+1}", 0.12, 0.12, 0.025, -0.38, ly, 0.045, M["steel_dark"], bench)
    bx("D_Bench_Stretcher", 0.05, 3.30, 0.05, -0.38, 0.0, 0.18, M["steel_painted"], bench)
    # under-bench cabinets
    bx("D_Bench_Cabinet_A", 0.72, 0.90, 0.72, 0.05, -1.05, 0.47, M["paint_gray"], bench, bevel=0.006)
    bx("D_Bench_Cabinet_B", 0.72, 0.90, 0.72, 0.05, 0.95, 0.47, M["paint_gray"], bench, bevel=0.006)
    for i in range(3):
        bx(f"D_Cabinet_A_Drawer_{i+1}", 0.64, 0.02, 0.19, 0.05, -1.51, 0.72 - i * 0.22,
           M["paint_cream"], bench, bevel=0.004)
        cy(f"D_Cabinet_A_Handle_{i+1}", 0.012, 0.16, 0.05, -1.525, 0.72 - i * 0.22,
           M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)
        bx(f"D_Cabinet_B_Drawer_{i+1}", 0.64, 0.02, 0.19, 0.05, 0.49, 0.72 - i * 0.22,
           M["paint_cream"], bench, bevel=0.004)
        cy(f"D_Cabinet_B_Handle_{i+1}", 0.012, 0.16, 0.05, 0.475, 0.72 - i * 0.22,
           M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)
    bx("D_Bench_PowerStrip", 0.06, 0.60, 0.045, -0.20, -0.10, TOP_Z + 0.02, M["plastic_white"], bench)
    for i in range(4):
        bx(f"D_Bench_PowerSocket_{i+1}", 0.02, 0.055, 0.028, -0.235, -0.35 + i * 0.13,
           TOP_Z + 0.02, M["plastic_black"], bench)

    # ------------------------------------------------ abrasive cutting machine
    cx, cy0 = 0.0, -1.05
    bx("D_Cut_Base", 0.56, 0.52, 0.28, cx, cy0, TOP_Z + 0.14, M["paint_gray"], cutting, bevel=0.010)
    bx("D_Cut_BasePlinth", 0.60, 0.56, 0.03, cx, cy0, TOP_Z + 0.015, M["steel_dark"], cutting)
    bx("D_Cut_Chamber", 0.50, 0.44, 0.30, cx, cy0 + 0.02, TOP_Z + 0.43, M["paint_gray"], cutting, bevel=0.008)
    bx("D_Cut_Chamber_Glass", 0.012, 0.40, 0.24, cx - 0.255, cy0 + 0.02, TOP_Z + 0.43,
       M["glass"], cutting)
    bx("D_Cut_Hood", 0.34, 0.30, 0.12, cx, cy0 + 0.02, TOP_Z + 0.64, M["steel_dark"], cutting, bevel=0.010)
    # cutting wheel (vertical, axis X)
    cy("D_Cut_Wheel", 0.150, 0.007, cx, cy0 + 0.02, TOP_Z + 0.47, M["steel_dark"], cutting,
       rot=(0, math.pi / 2, 0), seg=40)
    torus("D_Cut_Wheel_Rim", 0.146, 0.010, OX + cx, OY + cy0 + 0.02, TOP_Z + 0.47,
          M["rubber_gray"], cutting, rot=(0, math.pi / 2, 0), maj=40, minr=6)
    cy("D_Cut_Wheel_Hub", 0.030, 0.030, cx, cy0 + 0.02, TOP_Z + 0.47, M["steel_galv"], cutting,
       rot=(0, math.pi / 2, 0), seg=20)
    # vice and clamp
    bx("D_Cut_Vice_Jaw_F", 0.10, 0.09, 0.10, cx, cy0 - 0.10, TOP_Z + 0.34, M["steel_dark"], cutting, bevel=0.005)
    bx("D_Cut_Vice_Jaw_B", 0.10, 0.09, 0.10, cx, cy0 + 0.13, TOP_Z + 0.34, M["steel_dark"], cutting, bevel=0.005)
    cy("D_Cut_Vice_Screw", 0.018, 0.26, cx, cy0 + 0.26, TOP_Z + 0.34, M["steel_polished"], cutting,
       rot=(math.pi / 2, 0, 0), seg=14)
    cy("D_Cut_Vice_Handle", 0.010, 0.14, cx, cy0 + 0.40, TOP_Z + 0.34, M["steel_galv"], cutting,
       rot=(0, math.pi / 2, 0), seg=10)
    # coolant nozzle
    pipe_run("D_Cut_Coolant_Line",
             [(OX + 0.24, OY + cy0 + 0.24, TOP_Z + 0.30), (OX + 0.24, OY + cy0 + 0.24, TOP_Z + 0.50),
              (OX + 0.18, OY + cy0 + 0.14, TOP_Z + 0.53), (OX + 0.08, OY + cy0 + 0.04, TOP_Z + 0.50)],
             0.008, M["hose_blue"], cutting, seg=8)
    cy("D_Cut_Coolant_Valve", 0.018, 0.025, 0.24, cy0 + 0.24, TOP_Z + 0.36,
       M["plastic_blue"], cutting, seg=12)
    # front controls
    bx("D_Cut_ControlPanel", 0.20, 0.02, 0.12, -0.18, cy0 - 0.275, TOP_Z + 0.22,
       M["steel_dark"], cutting)
    cy("D_Cut_PowerKnob", 0.025, 0.020, -0.22, cy0 - 0.29, TOP_Z + 0.22,
       M["plastic_black"], cutting, rot=(math.pi / 2, 0, 0), seg=16)
    cy("D_Cut_EStop", 0.030, 0.025, -0.14, cy0 - 0.29, TOP_Z + 0.22,
       M["plastic_red"], cutting, rot=(math.pi / 2, 0, 0), seg=16)
    cy("D_Cut_GreenLamp", 0.010, 0.010, -0.20, cy0 - 0.29, TOP_Z + 0.27,
       M["led_green"], cutting, rot=(math.pi / 2, 0, 0), seg=10)
    bx("D_Cut_SplashTray", 0.54, 0.50, 0.025, cx, cy0 + 0.02, TOP_Z + 0.285,
       M["steel_galv"], cutting)
    text("D_Cut_Label", "ABRASIVE  CUTTER", 0.018, OX - 0.18, OY + cy0 - 0.292, TOP_Z + 0.155,
         M["label_white"], cutting)

    # ------------------------------------------------ grinding / polishing
    gx, gy0 = 0.0, 0.28
    bx("D_Polish_Base", 0.58, 0.76, 0.28, gx, gy0, TOP_Z + 0.14, M["paint_gray"], polishing, bevel=0.010)
    bx("D_Polish_BasePlinth", 0.62, 0.80, 0.03, gx, gy0, TOP_Z + 0.015, M["steel_dark"], polishing)
    bx("D_Polish_SplashBack", 0.02, 0.72, 0.28, 0.27, gy0, TOP_Z + 0.42, M["steel_galv"], polishing)
    for s in (-1, 1):
        bx(f"D_Polish_SplashSide_{'F' if s < 0 else 'B'}", 0.52, 0.02, 0.24,
           gx, gy0 + s * 0.35, TOP_Z + 0.40, M["steel_galv"], polishing)
    # two discs
    for i, (dy, mat, pad) in enumerate(((-0.14, M["steel_dark"], M["rubber_gray"]),
                                        (0.16, M["steel_dark"], M["paint_cream"]))):
        cy(f"D_Polish_Disc_{i+1}", 0.135, 0.025, gx, gy0 + dy, TOP_Z + 0.30,
           mat, polishing, seg=36)
        cy(f"D_Polish_Pad_{i+1}", 0.130, 0.012, gx, gy0 + dy, TOP_Z + 0.318,
           pad, polishing, seg=36)
        torus(f"D_Polish_Disc_Rim_{i+1}", 0.132, 0.010, OX + gx, OY + gy0 + dy, TOP_Z + 0.30,
              M["steel_galv"], polishing, maj=36, minr=5)
        cy(f"D_Polish_Disc_Hub_{i+1}", 0.025, 0.040, gx, gy0 + dy, TOP_Z + 0.30,
           M["steel_galv"], polishing, seg=16)
    # water tap
    pipe_run("D_Polish_WaterLine",
             [(OX + 0.24, OY + gy0 - 0.32, TOP_Z + 0.10), (OX + 0.24, OY + gy0 - 0.32, TOP_Z + 0.62),
              (OX + 0.24, OY + gy0 - 0.10, TOP_Z + 0.62), (OX + 0.18, OY + gy0 - 0.14, TOP_Z + 0.56)],
             0.012, M["chrome"], polishing, seg=10)
    cy("D_Polish_WaterValve", 0.020, 0.030, 0.24, gy0 - 0.32, TOP_Z + 0.46,
       M["plastic_blue"], polishing, seg=12)
    cy("D_Polish_WaterValve_Handle", 0.008, 0.08, 0.24, gy0 - 0.32, TOP_Z + 0.48,
       M["steel_galv"], polishing, rot=(0, math.pi / 2, 0), seg=8)
    # control knobs
    for i, dy in enumerate((-0.20, 0.02, 0.24)):
        cy(f"D_Polish_Knob_{i+1}", 0.028, 0.022, -0.22, gy0 + dy, TOP_Z + 0.20,
           M["plastic_black"], polishing, rot=(0, math.pi / 2, 0), seg=16)
    cy("D_Polish_SpeedDisplay", 0.030, 0.012, -0.22, gy0 + 0.42, TOP_Z + 0.24,
       M["screen_dark"], polishing, rot=(0, math.pi / 2, 0), seg=16)
    text("D_Polish_Label", "GRINDER / POLISHER", 0.018, OX - 0.22, OY + gy0 - 0.40, TOP_Z + 0.10,
         M["label_white"], polishing)

    # ------------------------------------------------------- mounting press
    mx, my0 = 0.02, 1.16
    bx("D_Mount_Base", 0.36, 0.36, 0.34, mx, my0, TOP_Z + 0.17, M["paint_gray"], storage, bevel=0.008)
    cy("D_Mount_Column", 0.075, 0.46, mx, my0, TOP_Z + 0.56, M["steel_polished"], storage, seg=24)
    bx("D_Mount_Head", 0.26, 0.24, 0.12, mx, my0, TOP_Z + 0.82, M["paint_gray"], storage, bevel=0.008)
    cy("D_Mount_Plunger", 0.045, 0.16, mx, my0, TOP_Z + 0.70, M["steel_polished"], storage, seg=18)
    cyl_between("D_Mount_Lever", (OX + mx + 0.08, OY + my0, TOP_Z + 0.86),
                (OX + mx + 0.34, OY + my0, TOP_Z + 0.74), 0.014, M["steel_dark"], storage, seg=10)
    sphere("D_Mount_LeverKnob", 0.028, OX + mx + 0.35, OY + my0, TOP_Z + 0.735,
           M["plastic_black"], storage, seg=14, rings=7)
    bx("D_Mount_Display", 0.12, 0.02, 0.07, mx - 0.10, my0 - 0.185, TOP_Z + 0.24,
       M["screen_dark"], storage)
    text("D_Mount_Temp", "180 °C", 0.022, OX + mx - 0.10, OY + my0 - 0.198, TOP_Z + 0.24,
         M["led_red"], storage)

    # ----------------------------------------------------- ultrasonic cleaner
    ux, uy = 0.0, 1.58
    bx("D_Ultrasonic_Tank", 0.42, 0.30, 0.20, ux, uy, TOP_Z + 0.11, M["steel_brushed"], storage, bevel=0.008)
    bx("D_Ultrasonic_Lid", 0.42, 0.30, 0.025, ux, uy, TOP_Z + 0.225, M["steel_brushed"], storage, bevel=0.005)
    bx("D_Ultrasonic_LidHandle", 0.10, 0.03, 0.025, ux, uy - 0.10, TOP_Z + 0.245,
       M["plastic_black"], storage)
    bx("D_Ultrasonic_Panel", 0.42, 0.02, 0.06, ux, uy - 0.16, TOP_Z + 0.075,
       M["steel_dark"], storage)
    for i in range(3):
        cy(f"D_Ultrasonic_Button_{i+1}", 0.010, 0.010, ux - 0.14 + i * 0.06, uy - 0.175, TOP_Z + 0.075,
           M["plastic_black"], storage, rot=(math.pi / 2, 0, 0), seg=10)
    bx("D_Ultrasonic_Display", 0.08, 0.01, 0.03, ux + 0.10, uy - 0.175, TOP_Z + 0.075,
       M["screen_dark"], storage)

    # ---------------------------------------------------- bench consumables
    # grinding disc stack
    for i in range(4):
        cy(f"D_GrindingDisc_{i+1}", 0.105, 0.008, -0.18, 0.66, TOP_Z + 0.008 + i * 0.010,
           M["rubber_gray"], storage, seg=28)
    # polishing pad stack
    for i in range(3):
        cy(f"D_PolishingPad_{i+1}", 0.100, 0.010, -0.18, 0.84, TOP_Z + 0.008 + i * 0.012,
           M["paint_cream"], storage, seg=28)
    # etchant bottles
    for i, (dy, mat) in enumerate(((0.98, M["glass_green"]), (1.06, M["glass"]), (1.14, M["glass_green"]))):
        cy(f"D_Etchant_Bottle_{i+1}", 0.026, 0.10, -0.14, dy, TOP_Z + 0.05, mat, storage, seg=18)
        cy(f"D_Etchant_Cap_{i+1}", 0.020, 0.022, -0.14, dy, TOP_Z + 0.11, M["plastic_black"], storage, seg=14)
        bx(f"D_Etchant_Label_{i+1}", 0.045, 0.012, 0.045, -0.14, dy - 0.027, TOP_Z + 0.05,
           M["label_white"], storage)
    # sample trays with mounted specimens
    for t, ty in enumerate((1.30, 1.44)):
        bx(f"D_SampleTray_{t+1}", 0.30, 0.12, 0.02, -0.12, ty, TOP_Z + 0.010, M["steel_galv"], storage)
        for i in range(4):
            cy(f"D_SampleMount_{t+1}{i+1}", 0.020, 0.012, -0.23 + i * 0.075, ty, TOP_Z + 0.026,
               M["brass"], storage, seg=16)
            cy(f"D_Sample_{t+1}{i+1}", 0.013, 0.006, -0.23 + i * 0.075, ty, TOP_Z + 0.034,
               M["graphite"], storage, seg=14)
    # gloves box and waste bin
    bx("D_Gloves_Box", 0.16, 0.10, 0.06, -0.22, -1.55, TOP_Z + 0.03, M["plastic_white"], storage, bevel=0.005)
    cy("D_WasteBin", 0.16, 0.42, -0.55, 1.55, 0.22, M["plastic_black"], storage, seg=24)

    # ---------------------------------------------------- overhead shelf
    bx("D_Shelf", 0.30, 3.10, 0.035, 0.24, 0.0, 1.92, M["steel_galv"], storage, bevel=0.005)
    for i, ly in enumerate((-1.35, 1.35)):
        bx(f"D_Shelf_Bracket_{i+1}", 0.26, 0.04, 0.16, 0.24, ly, 1.84, M["steel_dark"], storage)
        bx(f"D_Shelf_Bracket_Vert_{i+1}", 0.04, 0.04, 0.22, 0.37, ly, 1.80, M["steel_dark"], storage)
    # specimen archive boxes
    for i in range(6):
        bx(f"D_ArchiveBox_{i+1}", 0.16, 0.18, 0.08, 0.24, -1.10 + i * 0.30, 1.985,
           M["label_white"], storage, bevel=0.003)
        bx(f"D_ArchiveBox_Label_{i+1}", 0.10, 0.01, 0.035, 0.24, -1.10 + i * 0.30 - 0.091, 1.99,
           M["label_black"], storage)
    # solvent bottles on shelf
    for i, dy in enumerate((0.86, 0.96, 1.06)):
        cy(f"D_Shelf_Bottle_{i+1}", 0.030, 0.13, 0.24, dy, 2.01, M["glass_green"], storage, seg=18)
        cy(f"D_Shelf_BottleCap_{i+1}", 0.022, 0.020, 0.24, dy, 2.085, M["plastic_black"], storage, seg=14)

    # bench label
    bx("D_Bench_Plate", 0.015, 0.46, 0.10, -0.445, 0.0, 0.80, M["label_white"], bench)
    text("D_Bench_Plate_Title", "SPECIMEN  PREPARATION", 0.024, OX - 0.455, OY, 0.815,
         M["label_black"], bench, normal=(-1, 0, 0))
    text("D_Bench_Plate_Sub", "CUT  ·  MOUNT  ·  GRIND  ·  POLISH", 0.016, OX - 0.455, OY, 0.775,
         M["label_black"], bench, normal=(-1, 0, 0))

    r1 = assembly("ASM_PrepBench", prep, (OX, OY, 0.02))
    r2 = assembly("ASM_AbrasiveCutter", prep, (OX, OY - 1.05, TOP_Z))
    r3 = assembly("ASM_GrinderPolisher", prep, (OX, OY + 0.28, TOP_Z))
    r4 = assembly("ASM_PrepStorage", prep, (OX, OY, 0.02))
    for col, root in ((bench, r1), (cutting, r2), (polishing, r3), (storage, r4)):
        parent_all(col, root)
