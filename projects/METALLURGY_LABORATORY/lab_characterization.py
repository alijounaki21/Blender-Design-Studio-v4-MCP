"""Zone E — material characterization: hardness, balance, metrology, muffle furnace."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

OX, OY = 4.35, -2.80
TOP_Z = 0.90


def build_characterization(M, char):
    bench = ensure_collection("CHAR_Bench", char)
    hardness = ensure_collection("CHAR_Hardness", char)
    balance = ensure_collection("CHAR_Balance", char)
    furnace = ensure_collection("CHAR_Furnace", char)
    metrology = ensure_collection("CHAR_Metrology", char)
    cabinet = ensure_collection("CHAR_Storage", char)
    desk = ensure_collection("CHAR_Workstation", char)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=24, r2=None):
        return cyl(name, r, h, OX + lx, OY + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    # --------------------------------------------------------------- bench
    bx("E_Bench_Top", 0.82, 2.85, 0.06, 0.0, 0.0, TOP_Z - 0.03, M["worktop"], bench, bevel=0.008)
    bx("E_Bench_BackRail", 0.03, 2.85, 0.10, 0.40, 0.0, TOP_Z + 0.02, M["steel_galv"], bench)
    for i, ly in enumerate((-1.30, 0.0, 1.30)):
        bx(f"E_Bench_Leg_{i+1}", 0.06, 0.06, 0.84, -0.34, ly, 0.44, M["steel_painted"], bench)
        bx(f"E_Bench_Foot_{i+1}", 0.12, 0.12, 0.025, -0.34, ly, 0.045, M["steel_dark"], bench)
    bx("E_Bench_Stretcher", 0.05, 2.70, 0.05, -0.34, 0.0, 0.18, M["steel_painted"], bench)
    bx("E_Bench_Cabinet", 0.72, 1.10, 0.72, 0.02, -0.70, 0.47, M["paint_gray"], bench, bevel=0.006)
    for i in range(3):
        bx(f"E_Cabinet_Drawer_{i+1}", 0.64, 0.02, 0.19, 0.02, -1.26, 0.72 - i * 0.22,
           M["paint_cream"], bench, bevel=0.004)
        cy(f"E_Cabinet_Handle_{i+1}", 0.012, 0.16, 0.02, -1.275, 0.72 - i * 0.22,
           M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)

    # ------------------------------------------------------- hardness tester
    hx, hy = 0.0, -0.95
    bx("E_Hardness_Base", 0.46, 0.42, 0.12, hx, hy, TOP_Z + 0.06, M["paint_gray"], hardness, bevel=0.010)
    for i, (dx, dy) in enumerate(((-0.18, -0.16), (0.18, -0.16), (-0.18, 0.16), (0.18, 0.16))):
        cy(f"E_Hardness_Foot_{i+1}", 0.022, 0.014, hx + dx, hy + dy, TOP_Z + 0.007,
           M["rubber"], hardness, seg=12)
    bx("E_Hardness_Column", 0.16, 0.22, 0.62, hx + 0.12, hy, TOP_Z + 0.43, M["paint_gray"], hardness, bevel=0.008)
    bx("E_Hardness_Arm", 0.32, 0.18, 0.12, hx - 0.02, hy, TOP_Z + 0.78, M["paint_gray"], hardness, bevel=0.008)
    bx("E_Hardness_Head", 0.12, 0.14, 0.12, hx - 0.08, hy, TOP_Z + 0.68, M["steel_dark"], hardness, bevel=0.006)
    cy("E_Hardness_Indenter", 0.020, 0.10, hx - 0.08, hy, TOP_Z + 0.60, M["chrome"], hardness, seg=16)
    cone("E_Hardness_IndenterTip", 0.012, 0.002, 0.025, hx - 0.08, hy, TOP_Z + 0.545,
         M["chrome"], hardness, seg=12)
    cy("E_Hardness_Anvil", 0.085, 0.045, hx - 0.08, hy, TOP_Z + 0.16, M["steel_brushed"], hardness, seg=28)
    cy("E_Hardness_Specimen", 0.050, 0.020, hx - 0.08, hy, TOP_Z + 0.195, M["steel_polished"], hardness, seg=24)
    # elevation handwheel
    handwheel("E_Hardness_Elevation", (OX + hx - 0.28, OY + hy, TOP_Z + 0.08), 0.085, "X",
              M["steel_dark"], hardness, spokes=4, rim_mat=M["steel_painted"])
    # display and controls
    bx("E_Hardness_Display", 0.18, 0.02, 0.10, hx + 0.10, hy - 0.225, TOP_Z + 0.55,
       M["screen_dark"], hardness)
    text("E_Hardness_Value", "HV 245", 0.032, OX + hx + 0.10, OY + hy - 0.238, TOP_Z + 0.55,
         M["led_green"], hardness)
    text("E_Hardness_Label", "VICKERS", 0.015, OX + hx + 0.10, OY + hy - 0.238, TOP_Z + 0.505,
         M["label_white"], hardness)
    for i in range(3):
        cy(f"E_Hardness_Button_{i+1}", 0.012, 0.012, hx + 0.02 + i * 0.05, hy - 0.225, TOP_Z + 0.44,
           M["plastic_black"], hardness, rot=(math.pi / 2, 0, 0), seg=10)
    bx("E_Hardness_LoadDial", 0.10, 0.02, 0.10, hx + 0.12, hy - 0.115, TOP_Z + 0.44,
       M["label_white"], hardness)
    text("E_Hardness_LoadText", "10 kgf", 0.018, OX + hx + 0.12, OY + hy - 0.128, TOP_Z + 0.44,
         M["label_black"], hardness)

    # ------------------------------------------------------------ balance
    bal_y = -0.15
    bx("E_Balance_MarbleBase", 0.34, 0.32, 0.06, 0.0, bal_y, TOP_Z + 0.03, M["marble"], balance, bevel=0.006)
    bx("E_Balance_Body", 0.28, 0.26, 0.10, 0.0, bal_y, TOP_Z + 0.11, M["plastic_white"], balance, bevel=0.005)
    # draft shield frame
    for i, (dx, dy, sx, sy) in enumerate(((-0.13, 0, 0.012, 0.24), (0.13, 0, 0.012, 0.24),
                                          (0, -0.12, 0.25, 0.012), (0, 0.12, 0.25, 0.012))):
        bx(f"E_Balance_Frame_{i+1}", sx, sy, 0.28, dx, bal_y + dy, TOP_Z + 0.30,
           M["aluminum"], balance)
    for i, (dx, dy, sx, sy) in enumerate(((-0.12, 0, 0.008, 0.23), (0.12, 0, 0.008, 0.23),
                                          (0, -0.11, 0.24, 0.008), (0, 0.11, 0.24, 0.008))):
        bx(f"E_Balance_Glass_{i+1}", sx, sy, 0.25, dx, bal_y + dy, TOP_Z + 0.30,
           M["glass"], balance)
    bx("E_Balance_GlassTop", 0.25, 0.23, 0.010, 0.0, bal_y, TOP_Z + 0.445, M["glass"], balance)
    bx("E_Balance_DoorHandle", 0.015, 0.03, 0.05, -0.145, bal_y - 0.06, TOP_Z + 0.32,
       M["aluminum"], balance)
    cy("E_Balance_Pan", 0.060, 0.012, 0.0, bal_y, TOP_Z + 0.20, M["steel_brushed"], balance, seg=28)
    cy("E_Balance_PanPost", 0.015, 0.04, 0.0, bal_y, TOP_Z + 0.17, M["chrome"], balance, seg=12)
    bx("E_Balance_Display", 0.18, 0.02, 0.06, 0.0, bal_y - 0.145, TOP_Z + 0.10,
       M["screen_dark"], balance)
    text("E_Balance_Value", "0.0000 g", 0.022, OX, OY + bal_y - 0.158, TOP_Z + 0.10,
         M["led_green"], balance)
    # calibration weight
    cy("E_Balance_CalWeight", 0.030, 0.045, 0.24, bal_y + 0.12, TOP_Z + 0.025,
       M["brass"], balance, seg=20)
    cy("E_Balance_CalWeightKnob", 0.012, 0.015, 0.24, bal_y + 0.12, TOP_Z + 0.055,
       M["brass"], balance, seg=14)

    # --------------------------------------------------------- metrology
    met_y = 0.55
    bx("E_Metrology_GranitePlate", 0.34, 0.30, 0.045, 0.0, met_y, TOP_Z + 0.022, M["marble"], metrology, bevel=0.006)
    # digital caliper
    bx("E_Caliper_Beam", 0.24, 0.018, 0.010, -0.02, met_y - 0.06, TOP_Z + 0.050, M["steel_polished"], metrology)
    bx("E_Caliper_Jaw_Fixed", 0.018, 0.050, 0.028, -0.13, met_y - 0.075, TOP_Z + 0.045, M["steel_polished"], metrology)
    bx("E_Caliper_Jaw_Slide", 0.018, 0.050, 0.028, 0.02, met_y - 0.075, TOP_Z + 0.045, M["steel_polished"], metrology)
    bx("E_Caliper_Display", 0.06, 0.025, 0.018, -0.05, met_y - 0.045, TOP_Z + 0.058, M["screen_dark"], metrology)
    text("E_Caliper_Value", "12.48", 0.016, OX - 0.05, OY + met_y - 0.060, TOP_Z + 0.058,
         M["led_green"], metrology)
    # micrometer set
    for i, dy in enumerate((-0.02, 0.06, 0.14)):
        bx(f"E_Micrometer_Frame_{i+1}", 0.07, 0.035, 0.012, 0.10, met_y + dy, TOP_Z + 0.048,
           M["steel_dark"], metrology)
        cy(f"E_Micrometer_Anvil_{i+1}", 0.012, 0.050, 0.07, met_y + dy, TOP_Z + 0.048,
           M["chrome"], metrology, rot=(0, math.pi / 2, 0), seg=12)
        cy(f"E_Micrometer_Thimble_{i+1}", 0.018, 0.030, 0.14, met_y + dy, TOP_Z + 0.048,
           M["chrome"], metrology, rot=(0, math.pi / 2, 0), seg=14)
    bx("E_Micrometer_Case", 0.16, 0.22, 0.03, 0.10, met_y + 0.06, TOP_Z + 0.015, M["wood"], metrology)
    # height gauge
    bx("E_HeightGauge_Base", 0.14, 0.10, 0.03, -0.12, met_y + 0.12, TOP_Z + 0.045, M["steel_dark"], metrology)
    bx("E_HeightGauge_Column", 0.025, 0.025, 0.22, -0.12, met_y + 0.12, TOP_Z + 0.16, M["steel_polished"], metrology)
    bx("E_HeightGauge_Arm", 0.10, 0.02, 0.02, -0.07, met_y + 0.12, TOP_Z + 0.24, M["steel_polished"], metrology)
    bx("E_HeightGauge_Scriber", 0.02, 0.012, 0.05, -0.01, met_y + 0.12, TOP_Z + 0.22, M["chrome"], metrology)
    # sample trays
    for t, dy in enumerate((1.10, 1.24)):
        bx(f"E_SampleTray_{t+1}", 0.28, 0.10, 0.018, -0.10, dy, TOP_Z + 0.009, M["steel_galv"], metrology)
        for i in range(4):
            cy(f"E_SampleMount_{t+1}{i+1}", 0.020, 0.010, -0.20 + i * 0.07, dy, TOP_Z + 0.023,
               M["brass"], metrology, seg=16)

    # ----------------------------------------------------- muffle furnace
    fx, fy = 0.95, -0.05
    bx("E_Furnace_Stand", 0.58, 0.52, 0.60, fx, fy, 0.32, M["steel_painted"], furnace, bevel=0.008)
    for i, (dx, dy) in enumerate(((-0.24, -0.20), (0.24, -0.20), (-0.24, 0.20), (0.24, 0.20))):
        cy(f"E_Furnace_StandFoot_{i+1}", 0.030, 0.030, fx + dx, fy + dy, 0.03,
           M["steel_dark"], furnace, seg=12)
    bx("E_Furnace_Body", 0.52, 0.48, 0.48, fx, fy, 0.86, M["paint_gray"], furnace, bevel=0.012)
    bx("E_Furnace_Door", 0.36, 0.02, 0.30, fx - 0.265, fy, 0.86, M["refractory"], furnace, bevel=0.006)
    bx("E_Furnace_DoorFrame", 0.40, 0.025, 0.34, fx - 0.255, fy, 0.86, M["steel_dark"], furnace)
    cy("E_Furnace_DoorHandle", 0.012, 0.18, fx - 0.28, fy + 0.10, 0.86, M["chrome"], furnace,
       rot=(math.pi / 2, 0, 0), seg=10)
    for i, (dz, dy) in enumerate(((0.94, -0.18), (0.78, -0.18))):
        bx(f"E_Furnace_Hinge_{i+1}", 0.04, 0.06, 0.05, fx - 0.28, fy + dy, dz,
           M["steel_galv"], furnace)
    bx("E_Furnace_Controller", 0.20, 0.16, 0.16, fx + 0.36, fy - 0.12, 1.02, M["steel_dark"], furnace, bevel=0.006)
    bx("E_Furnace_ControllerDisplay", 0.12, 0.012, 0.06, fx + 0.36, fy - 0.205, 1.04,
       M["screen_dark"], furnace)
    text("E_Furnace_Temp", "1150 °C", 0.022, OX + fx + 0.36, OY + fy - 0.216, 1.04,
         M["led_red"], furnace)
    for i in range(3):
        cy(f"E_Furnace_Button_{i+1}", 0.010, 0.010, fx + 0.30 + i * 0.05, fy - 0.205, 0.98,
           M["plastic_black"], furnace, rot=(math.pi / 2, 0, 0), seg=10)
    cone("E_Furnace_VentHood", 0.12, 0.06, 0.16, fx, fy, 1.18, M["steel_galv"], furnace, seg=24)
    cy("E_Furnace_VentPipe", 0.055, 1.30, fx, fy, 1.90, M["steel_galv"], furnace, seg=20)
    cable_run("E_Furnace_Cable",
              [(OX + fx + 0.36, OY + fy - 0.12, 0.95), (OX + fx + 0.36, OY + fy - 0.30, 0.80),
               (OX + fx + 0.36, OY + fy - 0.35, 0.05), (OX + fx + 0.10, OY + fy - 0.40, 0.03)],
              0.014, M["cable_black"], furnace)

    # ------------------------------------------------------ sample cabinet
    cab_x, cab_y = 1.10, -1.05
    bx("E_SampleCabinet", 0.62, 0.52, 2.00, cab_x, cab_y, 1.00, M["paint_gray"], cabinet, bevel=0.008)
    bx("E_SampleCabinet_Plinth", 0.66, 0.56, 0.06, cab_x, cab_y, 0.05, M["steel_dark"], cabinet)
    for i in range(4):
        bx(f"E_SampleCabinet_Drawer_{i+1}", 0.54, 0.02, 0.30, cab_x, cab_y - 0.275, 0.32 + i * 0.36,
           M["paint_cream"], cabinet, bevel=0.004)
        cy(f"E_SampleCabinet_Handle_{i+1}", 0.012, 0.20, cab_x, cab_y - 0.29, 0.32 + i * 0.36,
           M["steel_galv"], cabinet, rot=(0, math.pi / 2, 0), seg=10)
        bx(f"E_SampleCabinet_Label_{i+1}", 0.16, 0.01, 0.05, cab_x, cab_y - 0.30, 0.45 + i * 0.36,
           M["label_white"], cabinet)
    bx("E_SampleCabinet_TopBox", 0.50, 0.44, 0.24, cab_x, cab_y, 2.12, M["paint_cream"], cabinet, bevel=0.005)
    text("E_SampleCabinet_Title", "SPECIMEN  ARCHIVE", 0.020, OX + cab_x, OY + cab_y - 0.225, 2.12,
         M["label_black"], cabinet)

    # --------------------------------------------------- measurement desk
    dx, dy0 = -1.15, -0.75
    bx("E_Desk_Top", 1.15, 0.64, 0.05, dx, dy0, 0.75, M["bench_laminate"], desk, bevel=0.006)
    for i, (lx, ly) in enumerate(((-0.52, -0.26), (0.52, -0.26), (-0.52, 0.26), (0.52, 0.26))):
        bx(f"E_Desk_Leg_{i+1}", 0.05, 0.05, 0.72, dx + lx, dy0 + ly, 0.38, M["steel_painted"], desk)
    bx("E_Desk_Modesty", 1.05, 0.02, 0.42, dx, dy0 + 0.30, 0.48, M["paint_gray"], desk)
    bx("E_Desk_MonitorBase", 0.22, 0.15, 0.02, dx, dy0 + 0.10, 0.785, M["steel_dark"], desk)
    bx("E_Desk_MonitorColumn", 0.04, 0.04, 0.16, dx, dy0 + 0.12, 0.87, M["steel_dark"], desk)
    bx("E_Desk_MonitorBezel", 0.50, 0.03, 0.31, dx, dy0 + 0.04, 1.04, M["plastic_black"], desk, bevel=0.006)
    bx("E_Desk_MonitorScreen", 0.46, 0.008, 0.27, dx, dy0 + 0.022, 1.04, M["screen"], desk)
    text("E_Desk_MonitorTitle", "HARDNESS  MAP", 0.024, OX + dx - 0.16, OY + dy0 + 0.014, 1.11,
         M["label_white"], desk)
    text("E_Desk_MonitorValue", "HV 0.1  ·  24 indents", 0.016, OX + dx - 0.16, OY + dy0 + 0.014, 1.06,
         M["label_white"], desk)
    bx("E_Desk_Keyboard", 0.36, 0.13, 0.016, dx, dy0 - 0.10, 0.777, M["plastic_black"], desk, bevel=0.003)
    sphere("E_Desk_Mouse", 0.030, OX + dx + 0.26, OY + dy0 - 0.10, 0.79,
           M["plastic_black"], desk, seg=14, rings=7, scale=(1.0, 1.4, 0.55))
    bx("E_Desk_PC", 0.18, 0.40, 0.40, dx + 0.42, dy0 + 0.15, 0.22, M["plastic_black"], desk, bevel=0.006)
    cable_run("E_Desk_Cable",
              [(OX + dx, OY + dy0 + 0.12, 0.78), (OX + dx, OY + dy0 + 0.30, 0.75),
               (OX + dx + 0.42, OY + dy0 + 0.30, 0.75), (OX + dx + 0.42, OY + dy0 + 0.15, 0.45)],
              0.010, M["cable_black"], desk)
    # task chair
    chx, chy = dx + 0.05, dy0 - 0.55
    cy("E_Chair_Seat", 0.20, 0.06, chx, chy, 0.46, M["plastic_black"], desk, seg=24)
    bx("E_Chair_Back", 0.38, 0.06, 0.36, chx, chy + 0.20, 0.70, M["plastic_black"], desk, bevel=0.010)
    cy("E_Chair_Column", 0.035, 0.34, chx, chy, 0.27, M["steel_galv"], desk, seg=14)
    for i in range(5):
        a = 2 * math.pi * i / 5
        p = (OX + chx + 0.17 * math.cos(a), OY + chy + 0.17 * math.sin(a), 0.10)
        cyl_between(f"E_Chair_Leg_{i+1}", (OX + chx, OY + chy, 0.14), p, 0.018,
                    M["steel_dark"], desk, seg=8)
        sphere(f"E_Chair_Caster_{i+1}", 0.022, p[0], p[1], 0.045, M["rubber"], desk, seg=10, rings=5)

    # bench label
    bx("E_Bench_Plate", 0.015, 0.50, 0.10, -0.44, 0.0, 0.80, M["label_white"], bench)
    text("E_Bench_Plate_Title", "MATERIAL  CHARACTERIZATION", 0.022, OX - 0.45, OY, 0.815,
         M["label_black"], bench, normal=(-1, 0, 0))
    text("E_Bench_Plate_Sub", "HARDNESS  ·  MASS  ·  METROLOGY", 0.015, OX - 0.45, OY, 0.775,
         M["label_black"], bench, normal=(-1, 0, 0))

    r1 = assembly("ASM_CharacterizationBench", char, (OX, OY, 0.02))
    r2 = assembly("ASM_HardnessTester", char, (OX, OY - 0.95, TOP_Z))
    r3 = assembly("ASM_PrecisionBalance", char, (OX, OY - 0.15, TOP_Z))
    r4 = assembly("ASM_MuffleFurnace", char, (OX + 0.95, OY - 0.05, 0.02))
    r5 = assembly("ASM_MeasurementWorkstation", char, (OX - 1.15, OY - 0.75, 0.02))
    for col, root in ((bench, r1), (hardness, r2), (balance, r3), (furnace, r4), (desk, r5), (metrology, r1), (cabinet, r1)):
        parent_all(col, root)
