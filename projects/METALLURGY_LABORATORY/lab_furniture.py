"""Zone F — general laboratory furniture: workbenches, cabinets, sink, trolley, desk."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)


def build_furniture(M, furniture):
    benches = ensure_collection("FURN_Benches", furniture)
    cabinets = ensure_collection("FURN_Cabinets", furniture)
    trolley = ensure_collection("FURN_Trolley", furniture)
    sink = ensure_collection("FURN_Sink", furniture)
    desk = ensure_collection("FURN_Workstation", furniture)

    # ------------------------------------------------------ workbench A (rear)
    ax, ay = 0.35, 4.05
    box("F_BenchA_Top", 1.10, 0.64, 0.05, ax, ay, 0.875, M["worktop"], benches, bevel=0.006)
    for i, (dx, dy) in enumerate(((-0.48, -0.25), (0.48, -0.25), (-0.48, 0.25), (0.48, 0.25))):
        box(f"F_BenchA_Leg_{i+1}", 0.055, 0.055, 0.84, ax + dx, ay + dy, 0.44, M["steel_painted"], benches)
        box(f"F_BenchA_Foot_{i+1}", 0.11, 0.11, 0.02, ax + dx, ay + dy, 0.04, M["steel_dark"], benches)
    box("F_BenchA_LowerShelf", 1.00, 0.52, 0.035, ax, ay, 0.25, M["steel_galv"], benches, bevel=0.004)
    box("F_BenchA_Pegboard", 1.04, 0.02, 0.78, ax, ay + 0.30, 1.42, M["bench_laminate"], benches)
    for i in range(9):
        box(f"F_BenchA_PegHole_{i+1}", 0.010, 0.006, 0.010, ax - 0.44 + i * 0.11, ay + 0.312, 1.75,
            M["trim"], benches)
    # hand tools on pegboard
    box("F_BenchA_Wrench1", 0.022, 0.012, 0.24, ax - 0.34, ay + 0.322, 1.58, M["steel_galv"], benches)
    box("F_BenchA_Wrench2", 0.018, 0.012, 0.20, ax - 0.22, ay + 0.322, 1.60, M["steel_galv"], benches)
    cyl("F_BenchA_Screwdriver1", 0.010, 0.20, ax - 0.05, ay + 0.322, 1.58, M["plastic_red"], benches, seg=10)
    cyl("F_BenchA_Screwdriver2", 0.010, 0.18, ax + 0.06, ay + 0.322, 1.59, M["plastic_blue"], benches, seg=10)
    box("F_BenchA_HammerHead", 0.10, 0.03, 0.035, ax + 0.22, ay + 0.322, 1.68, M["steel_dark"], benches)
    cyl("F_BenchA_HammerHandle", 0.014, 0.24, ax + 0.22, ay + 0.322, 1.55, M["wood"], benches, seg=10)
    # overhead cabinet
    box("F_BenchA_OverheadCabinet", 1.04, 0.36, 0.58, ax, ay + 0.22, 2.22, M["paint_gray"], cabinets, bevel=0.006)
    for s in (-1, 1):
        box(f"F_BenchA_OverheadDoor_{'L' if s < 0 else 'R'}", 0.49, 0.02, 0.50,
            ax + s * 0.255, ay + 0.035, 2.22, M["paint_cream"], cabinets, bevel=0.004)
        cyl(f"F_BenchA_OverheadHandle_{'L' if s < 0 else 'R'}", 0.010, 0.10,
            ax + s * 0.18, ay + 0.022, 2.22, M["steel_galv"], cabinets,
            rot=(0, math.pi / 2, 0), seg=10)
    box("F_BenchA_TaskLight", 0.90, 0.05, 0.03, ax, ay + 0.04, 1.92, M["ceiling_light"], benches)
    # bench items
    box("F_BenchA_ToolTray", 0.34, 0.22, 0.04, ax - 0.25, ay - 0.10, 0.92, M["steel_galv"], benches, bevel=0.004)
    for i in range(4):
        box(f"F_BenchA_ToolTray_Tool_{i+1}", 0.03, 0.15, 0.02, ax - 0.36 + i * 0.07, ay - 0.10, 0.945,
            M["steel_polished"], benches)
    box("F_BenchA_PartsBin_1", 0.14, 0.12, 0.10, ax + 0.12, ay - 0.12, 0.95, M["plastic_blue"], benches, bevel=0.004)
    box("F_BenchA_PartsBin_2", 0.14, 0.12, 0.10, ax + 0.30, ay - 0.12, 0.95, M["plastic_red"], benches, bevel=0.004)
    box("F_BenchA_Multimeter", 0.14, 0.10, 0.06, ax + 0.30, ay + 0.12, 0.93, M["plastic_black"], benches, bevel=0.004)
    box("F_BenchA_Multimeter_Screen", 0.08, 0.01, 0.035, ax + 0.30, ay + 0.066, 0.94, M["screen_dark"], benches)

    # --------------------------------------------------- workbench B (right)
    bx2, by2 = 5.62, 3.42
    box("F_BenchB_Top", 0.62, 1.20, 0.05, bx2, by2, 0.875, M["worktop"], benches, bevel=0.006)
    for i, (dx, dy) in enumerate(((-0.24, -0.55), (0.24, -0.55), (-0.24, 0.55), (0.24, 0.55))):
        box(f"F_BenchB_Leg_{i+1}", 0.055, 0.055, 0.84, bx2 + dx, by2 + dy, 0.44, M["steel_painted"], benches)
    box("F_BenchB_LowerShelf", 0.52, 1.10, 0.035, bx2, by2, 0.25, M["steel_galv"], benches, bevel=0.004)
    box("F_BenchB_BackPanel", 0.02, 1.18, 0.80, bx2 + 0.30, by2, 1.40, M["bench_laminate"], benches)
    # storage bins on lower shelf
    for i in range(3):
        box(f"F_BenchB_Bin_{i+1}", 0.34, 0.30, 0.16, bx2, by2 - 0.38 + i * 0.38, 0.35,
            M["plastic_white"], benches, bevel=0.004)
        box(f"F_BenchB_BinLabel_{i+1}", 0.20, 0.01, 0.05, bx2, by2 - 0.38 + i * 0.38 - 0.155, 0.37,
            M["label_white"], benches)
    # overhead shelf
    box("F_BenchB_Shelf", 0.40, 1.10, 0.035, bx2 + 0.10, by2, 1.90, M["steel_galv"], benches, bevel=0.004)
    for i, dy in enumerate((-0.50, 0.50)):
        box(f"F_BenchB_ShelfBracket_{i+1}", 0.36, 0.04, 0.14, bx2 + 0.10, by2 + dy, 1.82,
            M["steel_dark"], benches)

    # ----------------------------------------------------------- tall cabinets
    # right cabinet pulled inboard to clear the structural column and main panel
    for i, (cx, cy) in enumerate(((5.40, 4.30), (-5.72, 4.28))):
        box(f"F_TallCabinet_{i+1}", 0.56, 0.56, 2.10, cx, cy, 1.05, M["paint_gray"], cabinets, bevel=0.008)
        box(f"F_TallCabinet_{i+1}_Plinth", 0.60, 0.60, 0.06, cx, cy, 0.05, M["steel_dark"], cabinets)
        for s in (-1, 1):
            box(f"F_TallCabinet_{i+1}_Door_{'L' if s < 0 else 'R'}", 0.255, 0.02, 1.92,
                cx + s * 0.135, cy - 0.29, 1.05, M["paint_cream"], cabinets, bevel=0.004)
            cyl(f"F_TallCabinet_{i+1}_Handle_{'L' if s < 0 else 'R'}", 0.010, 0.12,
                cx + s * 0.055, cy - 0.305, 1.05, M["steel_galv"], cabinets,
                rot=(0, math.pi / 2, 0), seg=10)
        box(f"F_TallCabinet_{i+1}_Label", 0.28, 0.01, 0.08, cx, cy - 0.305, 1.72,
            M["label_white"], cabinets)
        text(f"F_TallCabinet_{i+1}_LabelText", "STORAGE", 0.022, cx, cy - 0.313, 1.72,
             M["label_black"], cabinets)

    # -------------------------------------------------------------- sink unit
    sx, sy = 5.62, 2.42
    box("F_Sink_BaseCabinet", 0.70, 0.62, 0.82, sx, sy, 0.44, M["paint_gray"], sink, bevel=0.008)
    box("F_Sink_Plinth", 0.74, 0.66, 0.06, sx, sy, 0.04, M["steel_dark"], sink)
    box("F_Sink_Top", 0.74, 0.66, 0.05, sx, sy, 0.875, M["worktop"], sink, bevel=0.006)
    box("F_Sink_Basin", 0.44, 0.34, 0.02, sx, sy - 0.05, 0.905, M["steel_brushed"], sink)
    box("F_Sink_BasinInner", 0.38, 0.28, 0.005, sx, sy - 0.05, 0.912, M["steel_dark"], sink)
    # faucet
    pipe_run("F_Sink_Faucet",
             [(sx + 0.22, sy - 0.16, 0.90), (sx + 0.22, sy - 0.16, 1.28),
              (sx + 0.22, sy - 0.05, 1.34), (sx + 0.10, sy - 0.02, 1.30)],
             0.014, M["chrome"], sink, seg=10)
    cyl("F_Sink_Handle_Hot", 0.020, 0.035, sx + 0.22, sy - 0.24, 1.10, M["plastic_red"], sink, seg=12)
    cyl("F_Sink_Handle_Cold", 0.020, 0.035, sx + 0.22, sy - 0.08, 1.10, M["plastic_blue"], sink, seg=12)
    box("F_Sink_SoapDispenser", 0.07, 0.07, 0.16, sx - 0.20, sy - 0.20, 0.98, M["plastic_white"], sink, bevel=0.005)
    # eye-wash station
    box("F_EyeWash_Bowl", 0.28, 0.24, 0.10, sx - 0.55, sy - 0.02, 0.95, M["steel_brushed"], sink, bevel=0.010)
    for i in range(2):
        cyl(f"F_EyeWash_Nozzle_{i+1}", 0.012, 0.10, sx - 0.62 + i * 0.14, sy - 0.02, 1.05,
            M["chrome"], sink, seg=10)
    pipe_run("F_EyeWash_Pipe",
             [(sx - 0.55, sy - 0.02, 0.90), (sx - 0.55, sy - 0.02, 1.20),
              (sx - 0.40, sy - 0.02, 1.22)],
             0.012, M["chrome"], sink, seg=8)
    box("F_EyeWash_Sign", 0.24, 0.02, 0.16, sx - 0.55, sy - 0.15, 1.55, M["sign_green"], sink)
    text("F_EyeWash_SignText", "EYE WASH", 0.030, sx - 0.55, sy - 0.162, 1.55,
         M["sign_white"], sink)

    # ---------------------------------------------------------- tool trolley
    tx, ty = 0.30, -0.25
    box("F_Trolley_Body", 0.72, 0.46, 0.78, tx, ty, 0.50, M["safety_red"], trolley, bevel=0.008)
    box("F_Trolley_Top", 0.76, 0.50, 0.04, tx, ty, 0.91, M["steel_dark"], trolley, bevel=0.004)
    for i in range(5):
        box(f"F_Trolley_Drawer_{i+1}", 0.66, 0.02, 0.12, tx, ty - 0.24, 0.78 - i * 0.14,
            M["steel_dark"], trolley, bevel=0.003)
        cyl(f"F_Trolley_Handle_{i+1}", 0.010, 0.28, tx, ty - 0.255, 0.78 - i * 0.14,
            M["chrome"], trolley, rot=(0, math.pi / 2, 0), seg=8)
    for i, (dx, dy) in enumerate(((-0.30, -0.18), (0.30, -0.18), (-0.30, 0.18), (0.30, 0.18))):
        cyl(f"F_Trolley_Caster_{i+1}", 0.045, 0.030, tx + dx, ty + dy, 0.055,
            M["rubber"], trolley, rot=(math.pi / 2, 0, 0), seg=14)
    cyl("F_Trolley_PushHandle", 0.016, 0.50, tx, ty + 0.26, 0.98, M["chrome"], trolley,
        rot=(0, math.pi / 2, 0), seg=10)
    for i in range(2):
        cyl_between(f"F_Trolley_PushHandlePost_{i+1}", (tx - 0.22 + i * 0.44, ty + 0.26, 0.91),
                    (tx - 0.22 + i * 0.44, ty + 0.26, 0.98), 0.014, M["chrome"], trolley, seg=8)

    # ------------------------------------------------------- computer desk
    dx, dy = -2.70, -3.90
    box("F_Desk_Top", 1.25, 0.66, 0.05, dx, dy, 0.75, M["bench_laminate"], desk, bevel=0.006)
    for i, (lx, ly) in enumerate(((-0.57, -0.27), (0.57, -0.27), (-0.57, 0.27), (0.57, 0.27))):
        box(f"F_Desk_Leg_{i+1}", 0.05, 0.05, 0.72, dx + lx, dy + ly, 0.38, M["steel_painted"], desk)
    box("F_Desk_Modesty", 1.15, 0.02, 0.40, dx, dy + 0.31, 0.48, M["paint_gray"], desk)
    box("F_Desk_MonitorBase", 0.24, 0.16, 0.02, dx, dy + 0.12, 0.785, M["steel_dark"], desk)
    box("F_Desk_MonitorColumn", 0.04, 0.04, 0.16, dx, dy + 0.14, 0.87, M["steel_dark"], desk)
    box("F_Desk_MonitorBezel", 0.54, 0.03, 0.34, dx, dy + 0.06, 1.06, M["plastic_black"], desk, bevel=0.006)
    box("F_Desk_MonitorScreen", 0.50, 0.008, 0.30, dx, dy + 0.042, 1.06, M["screen"], desk)
    text("F_Desk_MonitorTitle", "LAB  INFORMATION  SYSTEM", 0.022, dx - 0.18, dy + 0.034, 1.14,
         M["label_white"], desk)
    text("F_Desk_MonitorLine1", "Zone A  ·  furnace  1250 °C", 0.015, dx - 0.20, dy + 0.034, 1.09,
         M["label_white"], desk, align="LEFT")
    text("F_Desk_MonitorLine2", "Zone B  ·  mill  12.5 m/min", 0.015, dx - 0.20, dy + 0.034, 1.05,
         M["label_white"], desk, align="LEFT")
    text("F_Desk_MonitorLine3", "Zone C  ·  microscope  live", 0.015, dx - 0.20, dy + 0.034, 1.01,
         M["label_white"], desk, align="LEFT")
    box("F_Desk_Keyboard", 0.40, 0.14, 0.016, dx, dy - 0.10, 0.777, M["plastic_black"], desk, bevel=0.003)
    sphere("F_Desk_Mouse", 0.032, dx + 0.28, dy - 0.10, 0.79, M["plastic_black"], desk,
           seg=14, rings=7, scale=(1.0, 1.4, 0.55))
    box("F_Desk_PC", 0.20, 0.44, 0.42, dx + 0.46, dy + 0.16, 0.23, M["plastic_black"], desk, bevel=0.006)
    grille("F_Desk_PC_Grille", 0.16, 0.02, 0.28, dx + 0.46, dy - 0.065, 0.23,
           M["steel_dark"], desk, count=6, axis="Z")
    cable_run("F_Desk_Cable",
              [(dx, dy + 0.14, 0.78), (dx, dy + 0.32, 0.74),
               (dx + 0.46, dy + 0.32, 0.74), (dx + 0.46, dy + 0.16, 0.46)],
              0.010, M["cable_black"], desk)
    # chair
    chx, chy = dx + 0.02, dy - 0.55
    cyl("F_Desk_Chair_Seat", 0.21, 0.06, chx, chy, 0.46, M["plastic_black"], desk, seg=24)
    box("F_Desk_Chair_Back", 0.40, 0.06, 0.38, chx, chy + 0.21, 0.71, M["plastic_black"], desk, bevel=0.010)
    cyl("F_Desk_Chair_Column", 0.035, 0.34, chx, chy, 0.27, M["steel_galv"], desk, seg=14)
    for i in range(5):
        a = 2 * math.pi * i / 5
        p = (chx + 0.17 * math.cos(a), chy + 0.17 * math.sin(a), 0.10)
        cyl_between(f"F_Desk_Chair_Leg_{i+1}", (chx, chy, 0.14), p, 0.018, M["steel_dark"], desk, seg=8)
        sphere(f"F_Desk_Chair_Caster_{i+1}", 0.022, p[0], p[1], 0.045, M["rubber"], desk, seg=10, rings=5)

    # ---------------------------------------------------------- waste bins
    for i, (bx, by, mat) in enumerate(((-0.05, 3.75, M["plastic_black"]),
                                       (2.55, -0.55, M["safety_yellow"]),
                                       (5.25, 2.05, M["plastic_black"]))):
        cyl(f"F_WasteBin_{i+1}", 0.16, 0.46, bx, by, 0.24, mat, benches, seg=24)
        cyl(f"F_WasteBin_{i+1}_Lid", 0.17, 0.03, bx, by, 0.48, M["steel_dark"], benches, seg=24)

    # sample cart
    cart_x, cart_y = 3.35, 0.55
    box("F_SampleCart_Top", 0.60, 0.42, 0.04, cart_x, cart_y, 0.82, M["steel_galv"], benches, bevel=0.004)
    box("F_SampleCart_Shelf", 0.60, 0.42, 0.03, cart_x, cart_y, 0.35, M["steel_galv"], benches, bevel=0.004)
    for i, (dx, dy) in enumerate(((-0.25, -0.17), (0.25, -0.17), (-0.25, 0.17), (0.25, 0.17))):
        box(f"F_SampleCart_Post_{i+1}", 0.03, 0.03, 0.78, cart_x + dx, cart_y + dy, 0.42,
            M["steel_painted"], benches)
        cyl(f"F_SampleCart_Caster_{i+1}", 0.040, 0.025, cart_x + dx, cart_y + dy, 0.045,
            M["rubber"], benches, rot=(math.pi / 2, 0, 0), seg=12)
    for i in range(3):
        box(f"F_SampleCart_Box_{i+1}", 0.16, 0.12, 0.10, cart_x - 0.18 + i * 0.18, cart_y, 0.89,
            M["label_white"], benches, bevel=0.003)
        box(f"F_SampleCart_BoxLabel_{i+1}", 0.10, 0.01, 0.04, cart_x - 0.18 + i * 0.18, cart_y - 0.061, 0.89,
            M["label_black"], benches)

    r1 = assembly("ASM_GeneralWorkbenchA", furniture, (ax, ay, 0.02))
    r2 = assembly("ASM_GeneralWorkbenchB", furniture, (bx2, by2, 0.02))
    r3 = assembly("ASM_StorageCabinets", furniture, (0.0, 0.0, 0.02))
    r4 = assembly("ASM_SinkStation", furniture, (sx, sy, 0.02))
    r5 = assembly("ASM_ToolTrolley", furniture, (tx, ty, 0.02))
    r6 = assembly("ASM_ComputerWorkstation", furniture, (dx, dy, 0.02))
    for col, root in ((benches, r1), (cabinets, r3), (sink, r4), (trolley, r5), (desk, r6)):
        parent_all(col, root)
