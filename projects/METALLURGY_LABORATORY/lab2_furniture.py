"""Zone 5 — analysis furniture: right-wall bench with metrology, workbench island,
tall sample storage, instrument trolley and seating.
"""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt,
    cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

TOP_Z = 0.90
BX, BY = 8.40, -3.05          # right-wall bench centre
IX, IY = 6.35, -2.85          # workbench island centre
ISLAND_TOP = 0.92

tor = torus


def _stool(M, col, x, y, name, seat_mat=None, h=0.64):
    seat_mat = seat_mat or M["plastic_black"]
    cyl(f"{name}_Seat", 0.185, 0.055, x, y, h, seat_mat, col, seg=28)
    tor(f"{name}_SeatRim", 0.183, 0.010, x, y, h + 0.028, M["steel_galv"], col, maj=28, minr=4)
    cyl(f"{name}_Column", 0.032, h - 0.22, x, y, (h - 0.22) / 2 + 0.20, M["steel_galv"], col, seg=14)
    cyl(f"{name}_Collar", 0.048, 0.05, x, y, 0.24, M["steel_dark"], col, seg=18)
    for i in range(5):
        a = 2 * math.pi * i / 5 + 0.3
        p = (x + 0.20 * math.cos(a), y + 0.20 * math.sin(a), 0.06)
        cyl_between(f"{name}_Leg_{i+1}", (x, y, 0.17), p, 0.018, M["steel_dark"], col, seg=8)
        sphere(f"{name}_Caster_{i+1}", 0.024, p[0], p[1], 0.045, M["rubber"], col, seg=12, rings=6)


def _right_bench(M, col, cab, stat):
    """col = bench frame, cab = under-bench pedestals, stat = instruments."""
    # ---------------------------------------------------------------- carcass
    box("A_Bench_Top", 0.92, 2.70, 0.06, BX, BY, TOP_Z - 0.03, M["worktop"], col, bevel=0.006)
    box("A_Bench_Upstand", 0.03, 2.70, 0.16, 8.845, BY, TOP_Z + 0.07, M["steel_galv"], col)
    for i, y in enumerate((-4.28, -3.52, -2.76, -2.00, -1.80)):
        for s in (-1, 1):
            box(f"A_Bench_Leg_{i+1}{'F' if s < 0 else 'B'}", 0.06, 0.06, 0.84,
                BX + s * 0.38, y, 0.44, M["steel_painted"], col)
            box(f"A_Bench_Foot_{i+1}{'F' if s < 0 else 'B'}", 0.12, 0.12, 0.022,
                BX + s * 0.38, y, 0.045, M["steel_dark"], col)
    for s in (-1, 1):
        box(f"A_Bench_Stretcher_{'F' if s < 0 else 'B'}", 0.04, 2.50, 0.05,
            BX + s * 0.38, BY, 0.18, M["steel_painted"], col)
    # under-bench drawer pedestals
    for i, y in enumerate((-4.00, -3.20, -2.20)):
        box(f"A_Pedestal_{i+1}", 0.78, 0.70, 0.74, BX, y, 0.47, M["paint_gray"], cab, bevel=0.005)
        for k in range(3):
            box(f"A_Pedestal_{i+1}_Drawer_{k+1}", 0.02, 0.64, 0.19, BX - 0.395, y, 0.72 - k * 0.22,
                M["paint_cream"], cab, bevel=0.003)
            cyl(f"A_Pedestal_{i+1}_Handle_{k+1}", 0.011, 0.18, BX - 0.412, y, 0.72 - k * 0.22,
                M["steel_galv"], cab, rot=(math.pi / 2, 0, 0), seg=10)
    # wall rail and small shelf above the bench (below the window sill)
    box("A_Bench_WallRail", 0.05, 2.60, 0.04, 8.86, BY, 1.28, M["aluminum_dark"], col)
    for i, y in enumerate((-4.25, -3.65, -2.45, -1.85)):
        box(f"A_Bench_RailHook_{i+1}", 0.03, 0.03, 0.10, 8.845, y, 1.20, M["steel_galv"], col)
    box("A_Bench_Shelf", 0.30, 1.10, 0.03, 8.72, -1.95, 1.42, M["steel_galv"], col, bevel=0.003)
    for i in range(3):
        box(f"A_Bench_ShelfBox_{i+1}", 0.20, 0.22, 0.14, 8.72, -2.30 + i * 0.26, 1.51,
            M["label_white"], stat, bevel=0.003)

    # ------------------------------------------------------------ lab sink
    sy = -4.12
    box("A_Sink_Rim", 0.52, 0.42, 0.025, BX, sy, TOP_Z + 0.012, M["steel_brushed"], col, bevel=0.004)
    box("A_Sink_Basin", 0.42, 0.32, 0.20, BX, sy, TOP_Z - 0.10, M["steel_dark"], col)
    box("A_Sink_Inner", 0.38, 0.28, 0.18, BX, sy, TOP_Z - 0.085, M["steel_galv"], col)
    pipe_run("A_Sink_Faucet",
             [(BX + 0.22, sy + 0.16, TOP_Z), (BX + 0.22, sy + 0.16, TOP_Z + 0.30),
              (BX + 0.10, sy + 0.02, TOP_Z + 0.30), (BX + 0.10, sy + 0.02, TOP_Z + 0.18)],
             0.013, M["chrome"], col, seg=10)
    cyl("A_Sink_Valve", 0.018, 0.03, BX + 0.22, sy + 0.16, TOP_Z + 0.22, M["plastic_blue"], col, seg=12)
    cyl_between("A_Sink_ValveLever", (BX + 0.22, sy + 0.16, TOP_Z + 0.235),
                (BX + 0.30, sy + 0.16, TOP_Z + 0.245), 0.008, M["steel_galv"], col, seg=8)
    pipe_run("A_Sink_Drain",
             [(BX, sy, TOP_Z - 0.16), (BX + 0.10, sy + 0.10, TOP_Z - 0.30),
              (BX + 0.10, sy + 0.10, 0.30), (BX + 0.30, sy + 0.16, 0.10)],
             0.020, M["plastic_white"], col, seg=8)
    box("A_Sink_SplashGuard", 0.03, 0.44, 0.22, 8.845, sy, TOP_Z + 0.13, M["glass_frost"], col)

    # ------------------------------------------------------ hardness tester
    hy = -3.52
    box("A_Hard_Base", 0.42, 0.44, 0.26, BX, hy, TOP_Z + 0.13, M["paint_white_lab"], stat, bevel=0.008)
    box("A_Hard_Plinth", 0.46, 0.48, 0.025, BX, hy, TOP_Z + 0.012, M["steel_dark"], stat)
    box("A_Hard_Column", 0.11, 0.13, 0.52, BX + 0.13, hy, TOP_Z + 0.52, M["paint_white_lab"], stat,
        bevel=0.006)
    box("A_Hard_Arm", 0.26, 0.14, 0.12, BX + 0.02, hy, TOP_Z + 0.70, M["paint_white_lab"], stat,
        bevel=0.006)
    cyl("A_Hard_Objective", 0.030, 0.10, BX + 0.02, hy, TOP_Z + 0.60, M["aluminum_dark"], stat, seg=20)
    cyl("A_Hard_Indenter", 0.010, 0.03, BX + 0.02, hy, TOP_Z + 0.535, M["chrome"], stat, seg=10)
    cyl("A_Hard_Anvil", 0.075, 0.035, BX + 0.02, hy, TOP_Z + 0.31, M["steel_polished"], stat, seg=28)
    cyl("A_Hard_AnvilPost", 0.030, 0.10, BX + 0.02, hy, TOP_Z + 0.26, M["steel_galv"], stat, seg=14)
    bx = BX - 0.20
    box("A_Hard_Panel", 0.012, 0.26, 0.20, bx, hy, TOP_Z + 0.44, M["paint_graphite"], stat)
    box("A_Hard_Display", 0.008, 0.17, 0.075, bx - 0.008, hy, TOP_Z + 0.49, M["screen_amber"], stat)
    text("A_Hard_Value", "HV 380", 0.032, bx - 0.014, hy, TOP_Z + 0.49, M["label_black"], stat,
         normal=(-1, 0, 0))
    text("A_Hard_Label", "VICKERS", 0.014, bx - 0.014, hy, TOP_Z + 0.415, M["label_white"], stat,
         normal=(-1, 0, 0))
    for i in range(3):
        cyl(f"A_Hard_Button_{i+1}", 0.011, 0.012, bx - 0.010, hy - 0.07 + i * 0.05,
            TOP_Z + 0.365, M["plastic_black"], stat, rot=(0, math.pi / 2, 0), seg=10)
    cyl("A_Hard_Eyepiece", 0.036, 0.06, BX + 0.02, hy - 0.10, TOP_Z + 0.74, M["aluminum_dark"], stat,
        rot=(math.pi / 2, 0, 0), seg=20)
    # test block on the anvil
    cyl("A_Hard_TestBlock", 0.045, 0.020, BX + 0.02, hy, TOP_Z + 0.338, M["steel_polished"], stat, seg=24)

    # ------------------------------------------------------ analytical balance
    by = -3.02
    box("A_Balance_Body", 0.36, 0.40, 0.11, BX, by, TOP_Z + 0.055, M["paint_white_lab"], stat,
        bevel=0.008)
    box("A_Balance_Plinth", 0.38, 0.42, 0.02, BX, by, TOP_Z + 0.010, M["steel_dark"], stat)
    box("A_Balance_Deck", 0.34, 0.38, 0.015, BX, by, TOP_Z + 0.115, M["steel_brushed"], stat)
    # draft shield
    for i, (sx, sy2, dx, dy) in enumerate(((0.30, 0.006, 0.0, -0.175), (0.30, 0.006, 0.0, 0.175),
                                           (0.006, 0.30, -0.165, 0.0), (0.006, 0.30, 0.165, 0.0))):
        box(f"A_Balance_Glass_{i+1}", sx, sy2, 0.30, BX + dx, by + dy, TOP_Z + 0.275,
            M["glass"], stat)
    box("A_Balance_ShieldTop", 0.34, 0.38, 0.015, BX, by, TOP_Z + 0.43, M["paint_white_lab"], stat,
        bevel=0.003)
    cyl("A_Balance_Pan", 0.070, 0.008, BX, by, TOP_Z + 0.165, M["chrome"], stat, seg=28)
    cyl("A_Balance_PanPost", 0.012, 0.04, BX, by, TOP_Z + 0.135, M["steel_galv"], stat, seg=10)
    box("A_Balance_Display", 0.008, 0.15, 0.05, BX - 0.185, by, TOP_Z + 0.075, M["screen_dark"], stat)
    text("A_Balance_Value", "12.4836 g", 0.020, BX - 0.192, by, TOP_Z + 0.075, M["led_green"], stat,
         normal=(-1, 0, 0))
    for i in range(3):
        cyl(f"A_Balance_Button_{i+1}", 0.009, 0.010, BX - 0.186, by + 0.14 + i * 0.0,
            TOP_Z + 0.035, M["plastic_black"], stat, rot=(0, math.pi / 2, 0), seg=10)

    # ------------------------------------------------- granite plate + height gauge
    gy = -2.45
    box("A_Granite_Plate", 0.52, 0.58, 0.12, BX, gy, TOP_Z + 0.075, M["marble"], stat, bevel=0.004)
    for i, (dx, dy) in enumerate(((-0.20, -0.24), (0.20, -0.24), (-0.20, 0.24), (0.20, 0.24))):
        cyl(f"A_Granite_Foot_{i+1}", 0.018, 0.015, BX + dx, gy + dy, TOP_Z + 0.008,
            M["rubber"], stat, seg=12)
    # height gauge
    box("A_Gauge_Base", 0.20, 0.14, 0.035, BX + 0.10, gy + 0.12, TOP_Z + 0.152,
        M["steel_dark"], stat, bevel=0.004)
    box("A_Gauge_Column", 0.045, 0.045, 0.46, BX + 0.10, gy + 0.12, TOP_Z + 0.40,
        M["steel_polished"], stat, bevel=0.004)
    box("A_Gauge_Slider", 0.075, 0.075, 0.075, BX + 0.10, gy + 0.12, TOP_Z + 0.55,
        M["steel_galv"], stat, bevel=0.004)
    box("A_Gauge_Arm", 0.30, 0.030, 0.030, BX - 0.05, gy + 0.12, TOP_Z + 0.55,
        M["steel_polished"], stat)
    box("A_Gauge_Scriber", 0.020, 0.014, 0.075, BX - 0.20, gy + 0.12, TOP_Z + 0.515,
        M["steel_dark"], stat)
    cyl("A_Gauge_Wheel", 0.022, 0.020, BX + 0.10, gy + 0.165, TOP_Z + 0.47,
        M["chrome"], stat, rot=(math.pi / 2, 0, 0), seg=14)
    # gauge blocks, caliper and micrometer on the plate
    for i in range(5):
        box(f"A_GaugeBlock_{i+1}", 0.055, 0.030, 0.020, BX - 0.10, gy - 0.20 + i * 0.045,
            TOP_Z + 0.145, M["steel_polished"], stat, bevel=0.002)
    box("A_Caliper_Beam", 0.26, 0.020, 0.012, BX + 0.02, gy - 0.22, TOP_Z + 0.146,
        M["steel_polished"], stat)
    box("A_Caliper_Jaw1", 0.020, 0.055, 0.040, BX - 0.10, gy - 0.22, TOP_Z + 0.140,
        M["steel_polished"], stat)
    box("A_Caliper_Jaw2", 0.020, 0.055, 0.040, BX + 0.10, gy - 0.22, TOP_Z + 0.140,
        M["steel_polished"], stat)
    box("A_Caliper_Screen", 0.045, 0.006, 0.022, BX + 0.02, gy - 0.234, TOP_Z + 0.152,
        M["screen_dark"], stat)
    box("A_Micrometer_Frame", 0.10, 0.055, 0.020, BX - 0.02, gy + 0.24, TOP_Z + 0.146,
        M["steel_dark"], stat, bevel=0.010)
    cyl("A_Micrometer_Thimble", 0.016, 0.035, BX + 0.05, gy + 0.24, TOP_Z + 0.146,
        M["chrome"], stat, rot=(0, math.pi / 2, 0), seg=16)
    box("A_Micrometer_Stand", 0.14, 0.10, 0.030, BX - 0.02, gy + 0.24, TOP_Z + 0.128,
        M["wood_walnut"], stat, bevel=0.004)

    # ------------------------------------------------ sample trays and storage
    ty = -1.95
    box("A_Sample_Tray", 0.42, 0.30, 0.025, BX, ty, TOP_Z + 0.012, M["steel_galv"], stat, bevel=0.004)
    for i in range(6):
        dx = -0.13 + (i % 3) * 0.13
        dy = -0.06 + (i // 3) * 0.12
        cyl(f"A_SampleMount_{i+1}", 0.030, 0.016, BX + dx, ty + dy, TOP_Z + 0.033,
            M["brass"], stat, seg=20)
        cyl(f"A_Sample_{i+1}", 0.019, 0.009, BX + dx, ty + dy, TOP_Z + 0.045,
            M["graphite"], stat, seg=16)
    box("A_SampleBox", 0.26, 0.20, 0.09, BX + 0.02, ty + 0.40, TOP_Z + 0.045,
        M["plastic_white"], stat, bevel=0.004)
    box("A_SampleBox_Label", 0.14, 0.010, 0.035, BX + 0.02, ty + 0.305, TOP_Z + 0.055,
        M["label_white"], stat)
    text("A_SampleBox_Text", "Ti-6Al-4V", 0.020, BX + 0.02, ty + 0.299, TOP_Z + 0.055,
         M["label_black"], stat, normal=(-1, 0, 0))

    # bench plate
    box("A_Bench_Plate", 0.015, 0.50, 0.10, BX - 0.47, -2.55, 0.78, M["label_white"], col)
    text("A_Bench_Plate_Title", "ANALYSIS  BENCH", 0.024, BX - 0.480, -2.55, 0.80,
         M["label_black"], col, normal=(-1, 0, 0))
    text("A_Bench_Plate_Sub", "HARDNESS  ·  MASS  ·  METROLOGY", 0.014, BX - 0.480, -2.55, 0.762,
         M["label_black"], col, normal=(-1, 0, 0))


def _island(M, col, cab, stat):
    # ---------------------------------------------------------------- carcass
    box("A_Island_Top", 0.98, 2.20, 0.06, IX, IY, ISLAND_TOP - 0.03, M["worktop"], col, bevel=0.006)
    for i, y in enumerate((-3.88, -3.05, -2.22, -1.82)):
        for s in (-1, 1):
            box(f"A_Island_Leg_{i+1}{'F' if s < 0 else 'B'}", 0.06, 0.06, 0.86,
                IX + s * 0.42, y, 0.45, M["steel_painted"], col)
            box(f"A_Island_Foot_{i+1}{'F' if s < 0 else 'B'}", 0.12, 0.12, 0.022,
                IX + s * 0.42, y, 0.045, M["steel_dark"], col)
    for s in (-1, 1):
        box(f"A_Island_Stretcher_{'F' if s < 0 else 'B'}", 0.04, 2.00, 0.05,
            IX + s * 0.42, IY, 0.18, M["steel_painted"], col)
    # central drawer bank
    box("A_Island_Cabinet", 0.62, 1.10, 0.70, IX, IY, 0.46, M["paint_gray"], cab, bevel=0.006)
    for k in range(3):
        box(f"A_Island_Drawer_{k+1}", 0.56, 0.02, 0.19, IX, IY - 0.565, 0.70 - k * 0.21,
            M["paint_cream"], cab, bevel=0.003)
        cyl(f"A_Island_Handle_{k+1}", 0.011, 0.20, IX, IY - 0.582, 0.70 - k * 0.21,
            M["steel_galv"], cab, rot=(0, math.pi / 2, 0), seg=10)
    # lower shelf
    box("A_Island_Shelf", 0.80, 1.90, 0.03, IX, IY, 0.32, M["steel_galv"], col, bevel=0.003)
    box("A_Island_ShelfBoxA", 0.34, 0.40, 0.18, IX - 0.10, IY - 0.70, 0.43, M["plastic_blue"], stat,
        bevel=0.004)
    box("A_Island_ShelfBoxB", 0.34, 0.40, 0.18, IX - 0.10, IY + 0.10, 0.43, M["plastic_white"], stat,
        bevel=0.004)

    # ------------------------------------------------------------- pegboard
    py = IY + 1.10
    box("A_Pegboard_Frame", 0.94, 0.03, 0.92, IX, py, 1.62, M["aluminum_dark"], col)
    box("A_Pegboard", 0.88, 0.012, 0.86, IX, py - 0.020, 1.62, M["bench_laminate"], col)
    for r in range(4):
        for c in range(8):
            cyl(f"A_PegHole_{r+1}{c+1}", 0.007, 0.010, IX - 0.385 + c * 0.11, py - 0.028,
                1.34 + r * 0.19, M["trim"], col, rot=(math.pi / 2, 0, 0), seg=8)
    # tools on the pegboard
    for i, (dx, mat, length) in enumerate(((-0.30, M["steel_galv"], 0.26),
                                           (-0.20, M["steel_galv"], 0.22),
                                           (-0.10, M["plastic_red"], 0.20),
                                           (0.00, M["plastic_blue"], 0.18),
                                           (0.12, M["steel_dark"], 0.16))):
        box(f"A_PegTool_{i+1}", 0.020, 0.012, length, IX + dx, py - 0.034, 1.66, mat, col)
    box("A_PegHammer_Head", 0.10, 0.032, 0.035, IX + 0.24, py - 0.034, 1.72, M["steel_dark"], col)
    cyl("A_PegHammer_Handle", 0.013, 0.22, IX + 0.24, py - 0.034, 1.60, M["wood"], col, seg=10)
    cyl("A_PegTape", 0.050, 0.030, IX + 0.36, py - 0.040, 1.44, M["safety_yellow"], col,
        rot=(math.pi / 2, 0, 0), seg=20)
    box("A_PegShelf", 0.86, 0.16, 0.025, IX, py - 0.08, 1.14, M["steel_galv"], col, bevel=0.003)
    for i in range(4):
        box(f"A_PegShelfBin_{i+1}", 0.14, 0.12, 0.10, IX - 0.30 + i * 0.20, py - 0.08, 1.20,
            (M["plastic_blue"], M["plastic_red"], M["plastic_white"], M["safety_yellow"])[i],
            stat, bevel=0.003)

    # ------------------------------------------------------ computer station
    mx, my = IX - 0.02, IY - 0.30
    box("A_PC_MonitorBase", 0.24, 0.17, 0.016, mx, my, ISLAND_TOP + 0.008, M["steel_dark"], stat,
        bevel=0.004)
    box("A_PC_MonitorColumn", 0.05, 0.05, 0.18, mx, my + 0.02, ISLAND_TOP + 0.10,
        M["steel_dark"], stat)
    box("A_PC_MonitorArm", 0.18, 0.05, 0.035, mx, my - 0.04, ISLAND_TOP + 0.185,
        M["steel_dark"], stat)
    ang = math.radians(12)
    box("A_PC_Bezel", 0.60, 0.035, 0.38, mx, my - 0.10, ISLAND_TOP + 0.32, M["plastic_black"], stat,
        bevel=0.006, rot=(0, 0, ang))
    box("A_PC_Screen", 0.56, 0.008, 0.335, mx, my - 0.121, ISLAND_TOP + 0.32, M["screen_cyan"], stat,
        rot=(0, 0, ang))
    text("A_PC_Title", "PROCESS  DATA", 0.030, mx - 0.20, my - 0.129, ISLAND_TOP + 0.45,
         M["label_white"], stat, normal=(0, -1, 0))
    text("A_PC_Line1", "VIM  1650 °C   ·   8.2e-4 mbar", 0.018, mx - 0.20, my - 0.129,
         ISLAND_TOP + 0.39, M["led_green"], stat, normal=(0, -1, 0), align="LEFT")
    text("A_PC_Line2", "ROLL  gap 4.20 mm   ·   1120 °C", 0.018, mx - 0.20, my - 0.129,
         ISLAND_TOP + 0.35, M["led_green"], stat, normal=(0, -1, 0), align="LEFT")
    text("A_PC_Line3", "XRD  run 14 / 20   ·   2θ 10–90°", 0.018, mx - 0.20, my - 0.129,
         ISLAND_TOP + 0.31, M["screen_amber"], stat, normal=(0, -1, 0), align="LEFT")
    box("A_PC_Keyboard", 0.42, 0.14, 0.016, mx - 0.02, my - 0.30, ISLAND_TOP + 0.010,
        M["plastic_black"], stat, bevel=0.003)
    for r in range(3):
        for c in range(10):
            box(f"A_PC_Key_{r+1}{c+1}", 0.030, 0.028, 0.005,
                mx - 0.19 + c * 0.037, my - 0.345 + r * 0.040, ISLAND_TOP + 0.021,
                M["plastic_white"], stat)
    sphere("A_PC_Mouse", 0.032, mx + 0.30, my - 0.28, ISLAND_TOP + 0.028,
           M["plastic_black"], stat, seg=14, rings=7, scale=(1.0, 1.5, 0.55))
    # tower under the bench
    box("A_PC_Tower", 0.20, 0.42, 0.44, IX + 0.30, IY - 0.90, 0.24, M["paint_graphite"], stat,
        bevel=0.005)
    for i in range(4):
        box(f"A_PC_TowerSlot_{i+1}", 0.16, 0.010, 0.012, IX + 0.30, IY - 0.90 + 0.10,
            0.38 - i * 0.03, M["steel_dark"], stat)
    cable_run("A_PC_Cable",
              [(IX + 0.30, IY - 0.69, 0.40), (IX + 0.30, IY - 0.60, 0.70),
               (IX + 0.20, IY - 0.45, ISLAND_TOP - 0.05)], 0.010, M["cable_black"], stat)

    # ------------------------------------------------------ bench instruments
    # portable ultrasonic thickness gauge
    bx2, by2 = IX - 0.22, IY + 0.55
    box("A_UTG_Body", 0.20, 0.14, 0.07, bx2, by2, ISLAND_TOP + 0.035, M["paint_gray"], stat,
        bevel=0.006)
    box("A_UTG_Screen", 0.12, 0.006, 0.05, bx2, by2 - 0.073, ISLAND_TOP + 0.045,
        M["screen_dark"], stat)
    text("A_UTG_Value", "4.02 mm", 0.018, bx2, by2 - 0.079, ISLAND_TOP + 0.045, M["led_green"],
         stat, normal=(0, -1, 0))
    cable_run("A_UTG_Probe", [(bx2 + 0.10, by2, ISLAND_TOP + 0.02),
                              (bx2 + 0.20, by2 - 0.06, ISLAND_TOP + 0.01),
                              (bx2 + 0.30, by2 - 0.10, ISLAND_TOP + 0.015)],
              0.006, M["cable_black"], stat)
    cyl("A_UTG_ProbeTip", 0.014, 0.05, bx2 + 0.31, by2 - 0.10, ISLAND_TOP + 0.020,
        M["chrome"], stat, rot=(math.pi / 2, 0, 0), seg=12)
    # sample blocks waiting for measurement
    for i in range(3):
        box(f"A_Island_Block_{i+1}", 0.10, 0.07, 0.045, IX - 0.30, IY + 0.10 - i * 0.10,
            ISLAND_TOP + 0.023, M["steel_brushed"], stat, bevel=0.003)
    box("A_Island_Notebook", 0.20, 0.26, 0.012, IX + 0.26, IY + 0.10, ISLAND_TOP + 0.006,
        M["paper"], stat, bevel=0.002)
    cyl("A_Island_PenCup", 0.034, 0.09, IX + 0.30, IY - 0.10, ISLAND_TOP + 0.045,
        M["paint_teal"], stat, seg=18)
    for i in range(3):
        cyl(f"A_Island_Pen_{i+1}", 0.005, 0.14, IX + 0.30 + 0.007 * (i - 1), IY - 0.10,
            ISLAND_TOP + 0.10, (M["safety_red"], M["plastic_blue"], M["label_black"])[i],
            stat, seg=6)

    # island plate
    box("A_Island_Plate", 0.015, 0.44, 0.09, IX - 0.50, IY - 0.60, 0.80, M["label_white"], col)
    text("A_Island_Plate_Title", "WORKBENCH", 0.026, IX - 0.510, IY - 0.60, 0.818,
         M["label_black"], col, normal=(-1, 0, 0))
    text("A_Island_Plate_Sub", "MEASUREMENT  ·  RECORDS", 0.015, IX - 0.510, IY - 0.60, 0.780,
         M["label_black"], col, normal=(-1, 0, 0))


def _storage(M, col, cab):
    # ------------------------------------------------- tall sample storage unit
    sx, sy = 8.55, -5.10
    # open carcass so the shelves and sample boxes are visible through the glass
    box("A_Store_Back", 0.02, 1.20, 2.05, sx + 0.27, sy, 1.025, M["paint_white_lab"], cab)
    for s in (-1, 1):
        box(f"A_Store_Side_{'F' if s < 0 else 'B'}", 0.56, 0.02, 2.05,
            sx, sy + s * 0.59, 1.025, M["paint_white_lab"], cab, bevel=0.004)
    box("A_Store_TopShell", 0.56, 1.20, 0.04, sx, sy, 2.045, M["paint_white_lab"], cab)
    box("A_Store_Plinth", 0.52, 1.16, 0.08, sx, sy, 0.04, M["steel_dark"], cab)
    box("A_Store_Top", 0.58, 1.22, 0.04, sx, sy, 2.065, M["steel_brushed"], cab, bevel=0.004)
    for i in range(3):
        z = 0.62 + i * 0.50
        box(f"A_Store_Shelf_{i+1}", 0.48, 1.10, 0.020, sx, sy, z, M["steel_galv"], cab)
        for k in range(4):
            box(f"A_Store_Box_{i+1}{k+1}", 0.34, 0.20, 0.16, sx, sy - 0.40 + k * 0.26, z + 0.09,
                (M["plastic_white"], M["plastic_blue"], M["label_white"],
                 M["paint_cream"])[(i + k) % 4], cab, bevel=0.003)
            box(f"A_Store_BoxLabel_{i+1}{k+1}", 0.10, 0.012, 0.045, sx - 0.18,
                sy - 0.40 + k * 0.26, z + 0.09, M["label_white"], cab)
    # glass doors with edge frames only
    for i, dy in enumerate((-0.29, 0.29)):
        box(f"A_Store_Door_{i+1}", 0.02, 0.55, 1.86, sx - 0.295, sy + dy, 1.06, M["glass"], cab)
        box(f"A_Store_DoorFrame_{i+1}_T", 0.035, 0.58, 0.04, sx - 0.285, sy + dy, 1.99,
            M["aluminum_dark"], cab)
        box(f"A_Store_DoorFrame_{i+1}_B", 0.035, 0.58, 0.04, sx - 0.285, sy + dy, 0.14,
            M["aluminum_dark"], cab)
        box(f"A_Store_DoorFrame_{i+1}_L", 0.035, 0.03, 1.86, sx - 0.285, sy + dy - 0.275, 1.06,
            M["aluminum_dark"], cab)
        box(f"A_Store_DoorFrame_{i+1}_R", 0.035, 0.03, 1.86, sx - 0.285, sy + dy + 0.275, 1.06,
            M["aluminum_dark"], cab)
        cyl(f"A_Store_DoorHandle_{i+1}", 0.011, 0.14, sx - 0.305, sy + dy + (-0.24 if i == 0 else 0.24),
            1.05, M["chrome"], cab, rot=(0, math.pi / 2, 0), seg=10)
    text("A_Store_Label", "SAMPLE  ARCHIVE", 0.032, sx - 0.31, sy, 1.98, M["label_black"], cab,
         normal=(-1, 0, 0))


def _trolley(M, col, stat):
    tx, ty = 5.30, -1.55
    for i, (dx, dy) in enumerate(((-0.26, -0.19), (0.26, -0.19), (-0.26, 0.19), (0.26, 0.19))):
        box(f"A_Trolley_Post_{i+1}", 0.025, 0.025, 0.86, tx + dx, ty + dy, 0.47,
            M["steel_galv"], col)
        sphere(f"A_Trolley_Caster_{i+1}", 0.030, tx + dx, ty + dy, 0.05, M["rubber"], col,
               seg=12, rings=6)
    box("A_Trolley_Shelf_Top", 0.60, 0.44, 0.025, tx, ty, 0.88, M["worktop"], col, bevel=0.004)
    box("A_Trolley_Shelf_Low", 0.60, 0.44, 0.022, tx, ty, 0.28, M["steel_galv"], col, bevel=0.004)
    for s in (-1, 1):
        box(f"A_Trolley_Rail_{'F' if s < 0 else 'B'}", 0.60, 0.022, 0.05, tx, ty + s * 0.21, 0.84,
            M["steel_galv"], col)
        cyl(f"A_Trolley_Handle_{'F' if s < 0 else 'B'}", 0.016, 0.56, tx, ty + s * 0.21, 0.99,
            M["chrome"], col, rot=(0, math.pi / 2, 0), seg=12)
    for i in range(3):
        box(f"A_Trolley_Bin_{i+1}", 0.16, 0.14, 0.11, tx - 0.18 + i * 0.18, ty, 0.945,
            (M["plastic_blue"], M["plastic_white"], M["safety_yellow"])[i], stat, bevel=0.003)
    box("A_Trolley_Tray", 0.34, 0.26, 0.022, tx, ty - 0.02, 0.30, M["steel_galv"], stat, bevel=0.003)
    for i in range(4):
        cyl(f"A_Trolley_Sample_{i+1}", 0.028, 0.020, tx - 0.10 + (i % 2) * 0.12,
            ty - 0.06 + (i // 2) * 0.10, 0.32, M["brass"], stat, seg=18)


def _showcase(M, col, stat):
    """Low materials showcase near the presentation edge of the hall."""
    sx, sy = 0.30, -5.12
    box("A_Show_Base", 1.94, 0.58, 0.10, sx, sy, 0.05, M["steel_dark"], col, bevel=0.006)
    box("A_Show_Plinth", 1.86, 0.52, 0.62, sx, sy, 0.44, M["paint_navy"], col, bevel=0.008)
    box("A_Show_Deck", 1.90, 0.56, 0.035, sx, sy, 0.775, M["wood_walnut"], col, bevel=0.004)
    box("A_Show_Felt", 1.72, 0.40, 0.012, sx, sy, 0.800, M["fabric_cream"], stat)
    # glass hood
    box("A_Show_Glass_Front", 1.86, 0.010, 0.30, sx, sy - 0.255, 0.955, M["glass_display"], col)
    box("A_Show_Glass_Back", 1.86, 0.010, 0.30, sx, sy + 0.255, 0.955, M["glass_display"], col)
    box("A_Show_Glass_L", 0.010, 0.52, 0.30, sx - 0.925, sy, 0.955, M["glass_display"], col)
    box("A_Show_Glass_R", 0.010, 0.52, 0.30, sx + 0.925, sy, 0.955, M["glass_display"], col)
    box("A_Show_Glass_Top", 1.88, 0.54, 0.010, sx, sy, 1.110, M["glass_display"], col)
    for i in range(4):
        box(f"A_Show_Post_{i+1}", 0.018, 0.018, 0.32, sx + (-0.92 if i < 2 else 0.92),
            sy + (-0.25 if i % 2 == 0 else 0.25), 0.955, M["brass"], col)
    box("A_Show_LED", 1.60, 0.02, 0.010, sx, sy + 0.20, 1.098, M["led_white"], stat)
    # specimen blocks with labels
    specimens = (
        ("STEEL", M["steel_polished"], 0.16, 0.10, 0.07),
        ("AL", M["aluminum"], 0.13, 0.09, 0.06),
        ("TI", M["steel_cast"], 0.14, 0.10, 0.07),
        ("CU", M["copper_coil"], 0.15, 0.09, 0.05),
        ("BRASS", M["brass"], 0.12, 0.08, 0.06),
        ("GRAPHITE", M["graphite"], 0.10, 0.10, 0.08),
    )
    for i, (label, mat, bw, bd, bh) in enumerate(specimens):
        x = sx - 0.66 + i * 0.265
        box(f"A_Show_Specimen_{i+1}", bw, bd, bh, x, sy - 0.02, 0.806 + bh / 2, mat, stat,
            bevel=0.003)
        text(f"A_Show_Label_{i+1}", label, 0.016, x, sy - 0.185, 0.800, M["label_black"], stat,
             normal=(0, -1, 0))
    box("A_Show_Plate", 0.70, 0.012, 0.09, sx, sy - 0.30, 0.66, M["label_white"], col)
    text("A_Show_Plate_Title", "MATERIALS  SHOWCASE", 0.024, sx, sy - 0.308, 0.672,
         M["label_black"], col)
    text("A_Show_Plate_Sub", "ALLOY  ·  CERAMIC  ·  COMPOSITE", 0.013, sx, sy - 0.308, 0.638,
         M["label_black"], col)


def build_furniture(M, furniture):
    benches = ensure_collection("FURN_Analysis_Bench", furniture)
    island = ensure_collection("FURN_Workbench_Island", furniture)
    pedestals = ensure_collection("FURN_Bench_Pedestals", furniture)
    storage = ensure_collection("FURN_Sample_Archive", furniture)
    seating = ensure_collection("FURN_Seating", furniture)
    trolley = ensure_collection("FURN_Trolley", furniture)
    showcase = ensure_collection("FURN_Materials_Showcase", furniture)

    _right_bench(M, benches, pedestals, island)
    _island(M, island, pedestals, island)
    _storage(M, storage, storage)
    _trolley(M, trolley, island)
    _showcase(M, showcase, showcase)

    _stool(M, seating, 6.02, -4.22, "A_Stool_A")
    _stool(M, seating, 6.68, -4.22, "A_Stool_B")
    _stool(M, seating, 7.45, -2.55, "A_Stool_C")
    _stool(M, seating, 7.45, -3.45, "A_Stool_D")

    r1 = assembly("ASM_AnalysisBench", furniture, (BX, BY, 0.0))
    r2 = assembly("ASM_WorkbenchIsland", furniture, (IX, IY, 0.0))
    r3 = assembly("ASM_SampleStorage", furniture, (8.55, -5.10, 0.0))
    r4 = assembly("ASM_InstrumentTrolley", furniture, (5.30, -1.55, 0.0))
    r5 = assembly("ASM_AnalysisSeating", furniture, (IX, IY, 0.0))
    r6 = assembly("ASM_MaterialsShowcase", furniture, (0.30, -5.12, 0.0))
    for col, root in ((benches, r1), (island, r2), (pedestals, r1), (storage, r3),
                      (trolley, r4), (seating, r5), (showcase, r6)):
        parent_all(col, root)
