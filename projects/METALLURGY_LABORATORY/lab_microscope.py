"""Zone C — reflected-light metallurgical microscope and inspection workstation."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, cable_run, grille, assembly, parent_all,
)

OX, OY = -3.6, -1.3
BENCH_Z = 0.92
MX, MY = -0.45, 0.02  # microscope centre on the bench


def build_microscope(M, micro):
    bench = ensure_collection("MICRO_Bench", micro)
    scope = ensure_collection("MICRO_Scope", micro)
    station = ensure_collection("MICRO_Workstation", micro)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=24, r2=None):
        return cyl(name, r, h, OX + lx, OY + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    # --------------------------------------------------------------- bench
    bx("C_Bench_Top", 1.86, 0.88, 0.06, 0.0, 0.0, 0.89, M["worktop"], bench, bevel=0.008)
    bx("C_Bench_BackRail", 1.86, 0.05, 0.10, 0.0, 0.435, 0.95, M["steel_galv"], bench)
    for i, (lx, ly) in enumerate(((-0.86, -0.36), (0.86, -0.36), (-0.86, 0.36), (0.86, 0.36))):
        bx(f"C_Bench_Leg_{i+1}", 0.065, 0.065, 0.84, lx, ly, 0.44, M["steel_painted"], bench)
        bx(f"C_Bench_Foot_{i+1}", 0.12, 0.12, 0.025, lx, ly, 0.045, M["steel_dark"], bench)
    bx("C_Bench_Stretcher_F", 1.66, 0.04, 0.05, 0.0, -0.36, 0.18, M["steel_painted"], bench)
    bx("C_Bench_Stretcher_B", 1.66, 0.04, 0.05, 0.0, 0.36, 0.18, M["steel_painted"], bench)
    # left drawer cabinet
    bx("C_Bench_Cabinet_L", 0.52, 0.72, 0.72, -0.56, 0.0, 0.47, M["paint_gray"], bench, bevel=0.006)
    for i in range(3):
        bx(f"C_Bench_Drawer_L{i+1}", 0.46, 0.02, 0.19, -0.56, -0.365, 0.72 - i * 0.22,
           M["paint_cream"], bench, bevel=0.004)
        cyl(f"C_Bench_DrawerHandle_L{i+1}", 0.012, 0.16, -0.56, -0.382, 0.72 - i * 0.22,
            M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)
    # right drawer cabinet
    bx("C_Bench_Cabinet_R", 0.52, 0.72, 0.72, 0.56, 0.0, 0.47, M["paint_gray"], bench, bevel=0.006)
    for i in range(3):
        bx(f"C_Bench_Drawer_R{i+1}", 0.46, 0.02, 0.19, 0.56, -0.365, 0.72 - i * 0.22,
           M["paint_cream"], bench, bevel=0.004)
        cyl(f"C_Bench_DrawerHandle_R{i+1}", 0.012, 0.16, 0.56, -0.382, 0.72 - i * 0.22,
            M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)
    # bench power strip and cable drop
    bx("C_Bench_PowerStrip", 0.52, 0.06, 0.045, -0.10, 0.40, 0.945, M["plastic_white"], bench)
    for i in range(4):
        bx(f"C_Bench_PowerSocket_{i+1}", 0.055, 0.02, 0.028, -0.30 + i * 0.13, 0.365, 0.945,
           M["plastic_black"], bench)
    cable_run("C_Bench_PowerCable",
              [(OX - 0.10, OY + 0.42, 0.94), (OX - 0.10, OY + 0.46, 0.80),
               (OX - 0.10, OY + 0.46, 0.05), (OX + 0.20, OY + 0.55, 0.03)],
              0.016, M["cable_black"], bench)

    # ----------------------------------------------------------- microscope
    mz = BENCH_Z
    # heavy base
    bx("C_Scope_Base", 0.36, 0.30, 0.075, MX, MY, mz + 0.038, M["aluminum_dark"], scope, bevel=0.012)
    bx("C_Scope_Base_Inset", 0.30, 0.24, 0.020, MX, MY, mz + 0.080, M["steel_dark"], scope, bevel=0.006)
    for i, (dx, dy) in enumerate(((-0.14, -0.11), (0.14, -0.11), (-0.14, 0.11), (0.14, 0.11))):
        cy(f"C_Scope_Foot_{i+1}", 0.020, 0.012, MX + dx, MY + dy, mz + 0.006,
           M["rubber"], scope, seg=14)
    # vertical column + dovetail
    bx("C_Scope_Column", 0.105, 0.095, 0.46, MX, MY + 0.105, mz + 0.30, M["aluminum_dark"], scope, bevel=0.010)
    bx("C_Scope_Dovetail", 0.125, 0.035, 0.40, MX, MY + 0.055, mz + 0.30, M["steel_polished"], scope)
    bx("C_Scope_ColumnCap", 0.12, 0.11, 0.035, MX, MY + 0.105, mz + 0.545, M["aluminum_dark"], scope, bevel=0.005)
    # arm and optical head
    bx("C_Scope_Arm", 0.13, 0.20, 0.09, MX, MY + 0.015, mz + 0.565, M["aluminum_dark"], scope, bevel=0.008)
    bx("C_Scope_Head", 0.20, 0.17, 0.15, MX, MY - 0.035, mz + 0.585, M["aluminum_dark"], scope, bevel=0.010)
    bx("C_Scope_Head_Face", 0.16, 0.02, 0.10, MX, MY - 0.125, mz + 0.585, M["steel_dark"], scope)
    # binocular eyepieces
    for i, dx in enumerate((-0.048, 0.048)):
        ang = math.radians(20)
        cy(f"C_Scope_EyepieceTube_{i+1}", 0.028, 0.13, MX + dx, MY - 0.085, mz + 0.675,
           M["aluminum_dark"], scope, rot=(ang, 0, 0), seg=20)
        cy(f"C_Scope_EyepieceRing_{i+1}", 0.033, 0.025, MX + dx, MY - 0.108, mz + 0.720,
           M["rubber"], scope, rot=(ang, 0, 0), seg=20)
        torus(f"C_Scope_Eyecup_{i+1}", 0.034, 0.008, OX + MX + dx, OY + MY - 0.110, mz + 0.733,
              M["rubber"], scope, rot=(ang, 0, 0), maj=20, minr=5)
        torus(f"C_Scope_DiopterRing_{i+1}", 0.030, 0.006, OX + MX + dx, OY + MY - 0.098, mz + 0.695,
              M["chrome"], scope, rot=(ang, 0, 0), maj=20, minr=4)
    # nosepiece turret + objectives
    cy("C_Scope_Turret", 0.078, 0.055, MX, MY - 0.035, mz + 0.495, M["steel_dark"], scope, seg=28)
    cy("C_Scope_Turret_Ring", 0.085, 0.012, MX, MY - 0.035, mz + 0.522, M["chrome"], scope, seg=28)
    objective_data = (("5x", 0.030, 0.075, M["safety_yellow"]),
                      ("10x", 0.028, 0.090, M["band_green"]),
                      ("20x", 0.026, 0.105, M["band_amber"]),
                      ("50x", 0.024, 0.125, M["band_red"]))
    for i, (label, r, length, band) in enumerate(objective_data):
        a = 2 * math.pi * i / 4
        ox = MX + 0.043 * math.cos(a)
        oy = MY - 0.035 + 0.043 * math.sin(a)
        cy(f"C_Scope_Objective_{label}", r, length, ox, oy, mz + 0.495 - length / 2,
           M["aluminum"], scope, seg=18)
        torus(f"C_Scope_Objective_Band_{label}", r * 0.98, 0.006, OX + ox, OY + oy,
              mz + 0.495 - length + 0.018, band, scope, maj=18, minr=4)
        cy(f"C_Scope_Objective_Lens_{label}", r * 0.55, 0.006, ox, oy,
           mz + 0.495 - length - 0.002, M["glass"], scope, seg=14)
    # mechanical stage
    bx("C_Scope_Stage", 0.24, 0.19, 0.020, MX, MY - 0.035, mz + 0.365, M["steel_brushed"], scope, bevel=0.004)
    bx("C_Scope_Stage_Insert", 0.10, 0.09, 0.008, MX, MY - 0.035, mz + 0.377, M["steel_dark"], scope)
    bx("C_Scope_Stage_Clip", 0.035, 0.065, 0.010, MX - 0.075, MY - 0.050, mz + 0.382, M["chrome"], scope)
    # specimen mount
    cy("C_Scope_Specimen_Mount", 0.032, 0.014, MX, MY - 0.035, mz + 0.382, M["brass"], scope, seg=24)
    cy("C_Scope_Specimen", 0.020, 0.008, MX, MY - 0.035, mz + 0.390, M["graphite"], scope, seg=20)
    # XY controls
    cy("C_Scope_XY_Knob_Coarse", 0.040, 0.030, MX + 0.145, MY - 0.075, mz + 0.345,
       M["aluminum_dark"], scope, rot=(0, math.pi / 2, 0), seg=20)
    cy("C_Scope_XY_Knob_Fine", 0.028, 0.040, MX + 0.175, MY - 0.075, mz + 0.345,
       M["chrome"], scope, rot=(0, math.pi / 2, 0), seg=20)
    for i in range(8):
        torus(f"C_Scope_XY_Knurl_{i+1}", 0.040, 0.003, OX + MX + 0.145, OY + MY - 0.075,
              mz + 0.345, M["steel_dark"], scope, rot=(0, math.pi / 2, 0), maj=20, minr=3)
    # coarse / fine focus knobs on both sides
    for s in (-1, 1):
        cy(f"C_Scope_CoarseKnob_{'L' if s < 0 else 'R'}", 0.052, 0.040,
           MX + s * 0.095, MY + 0.105, mz + 0.245, M["aluminum_dark"], scope,
           rot=(0, math.pi / 2, 0), seg=24)
        cy(f"C_Scope_FineKnob_{'L' if s < 0 else 'R'}", 0.032, 0.050,
           MX + s * 0.115, MY + 0.105, mz + 0.245, M["chrome"], scope,
           rot=(0, math.pi / 2, 0), seg=20)
        for i in range(10):
            torus(f"C_Scope_Knurl_{'L' if s < 0 else 'R'}_{i+1}", 0.052, 0.0025,
                  OX + MX + s * 0.095, OY + MY + 0.105, mz + 0.245,
                  M["steel_dark"], scope, rot=(0, math.pi / 2, 0), maj=24, minr=3)
    # reflected-light illuminator
    cy("C_Scope_LampHouse", 0.045, 0.13, MX, MY + 0.075, mz + 0.610, M["steel_dark"], scope,
       rot=(math.pi / 2, 0, 0), seg=24)
    cy("C_Scope_LampLens", 0.030, 0.020, MX, MY + 0.005, mz + 0.610, M["glass"], scope,
       rot=(math.pi / 2, 0, 0), seg=20)
    bx("C_Scope_BeamSplitter", 0.07, 0.07, 0.045, MX, MY + 0.005, mz + 0.560, M["steel_dark"], scope)
    bx("C_Scope_ApertureLever", 0.06, 0.015, 0.012, MX + 0.10, MY + 0.075, mz + 0.585,
       M["chrome"], scope)
    # camera attachment
    bx("C_Scope_CameraBody", 0.10, 0.09, 0.08, MX, MY + 0.135, mz + 0.690, M["plastic_black"], scope, bevel=0.006)
    cy("C_Scope_CameraLens", 0.030, 0.06, MX, MY + 0.135, mz + 0.735, M["aluminum_dark"], scope,
       seg=20)
    cy("C_Scope_CameraLensGlass", 0.022, 0.008, MX, MY + 0.135, mz + 0.768, M["glass"], scope, seg=18)
    cable_run("C_Scope_CameraCable",
              [(OX + MX, OY + MY + 0.155, mz + 0.690), (OX + MX, OY + MY + 0.28, mz + 0.62),
               (OX + MX + 0.45, OY + MY + 0.30, mz + 0.62), (OX + 0.40, OY + 0.16, mz + 0.04),
               (OX + 0.55, OY + 0.30, mz + 0.03)],
              0.012, M["cable_black"], scope)

    # ------------------------------------------------------- computer station
    mon_x, mon_y = 0.55, 0.05
    bx("C_Monitor_StandBase", 0.26, 0.18, 0.018, mon_x, mon_y, mz + 0.009, M["steel_dark"], station, bevel=0.005)
    bx("C_Monitor_Column", 0.05, 0.05, 0.18, mon_x, mon_y + 0.02, mz + 0.11, M["steel_dark"], station)
    bx("C_Monitor_Arm", 0.20, 0.05, 0.04, mon_x, mon_y - 0.04, mz + 0.19, M["steel_dark"], station)
    # monitor slightly angled toward the user
    ang = math.radians(-8)
    bx("C_Monitor_Bezel", 0.58, 0.035, 0.37, mon_x, mon_y - 0.10, mz + 0.31, M["plastic_black"], station,
       bevel=0.008, rot=(0, 0, ang))
    bx("C_Monitor_Screen", 0.545, 0.008, 0.325, mon_x, mon_y - 0.122, mz + 0.31, M["micrograph"], station,
       rot=(0, 0, ang))
    text("C_Monitor_Overlay", "LIVE  ·  500×", 0.024, OX + mon_x - 0.20, OY + mon_y - 0.130, mz + 0.435,
         M["label_white"], station, normal=(0, -1, 0))
    text("C_Monitor_Scale", "50 µm", 0.018, OX + mon_x + 0.18, OY + mon_y - 0.130, mz + 0.190,
         M["label_white"], station, normal=(0, -1, 0))
    # keyboard and mouse
    bx("C_Keyboard", 0.40, 0.14, 0.018, mon_x - 0.02, mon_y - 0.28, mz + 0.012, M["plastic_black"], station, bevel=0.004)
    for r in range(3):
        for c in range(10):
            bx(f"C_Keyboard_Key_{r+1}{c+1}", 0.030, 0.028, 0.006,
               mon_x - 0.02 - 0.165 + c * 0.036, mon_y - 0.28 - 0.045 + r * 0.040,
               mz + 0.024, M["plastic_white"], station)
    bx("C_Keyboard_Spacebar", 0.14, 0.026, 0.006, mon_x - 0.02, mon_y - 0.28 + 0.075, mz + 0.024,
       M["plastic_white"], station)
    sphere("C_Mouse", 0.035, OX + mon_x + 0.24, OY + mon_y - 0.28, mz + 0.030,
           M["plastic_black"], station, seg=16, rings=8, scale=(1.0, 1.5, 0.55))
    # PC tower under the bench
    bx("C_PC_Tower", 0.20, 0.44, 0.42, 0.62, 0.10, 0.27, M["plastic_black"], station, bevel=0.008)
    grille("C_PC_FrontGrille", 0.16, 0.02, 0.30, OX + 0.62, OY - 0.125, 0.27,
           M["steel_dark"], station, count=6, axis="Z")
    cy("C_PC_PowerButton", 0.012, 0.012, 0.62, -0.14, 0.43, M["led_green"], station,
       rot=(math.pi / 2, 0, 0), seg=10)
    cable_run("C_PC_Cable",
              [(OX + 0.62, OY + 0.10, 0.48), (OX + 0.62, OY + 0.32, 0.48),
               (OX + 0.62, OY + 0.32, 0.90), (OX + 0.55, OY + 0.10, 0.90)],
              0.012, M["cable_black"], station)

    # ------------------------------------------------------------- task light
    bx("C_TaskLight_Base", 0.10, 0.10, 0.025, MX + 0.28, MY + 0.22, mz + 0.012, M["steel_dark"], station)
    p0 = (OX + MX + 0.28, OY + MY + 0.22, mz + 0.03)
    p1 = (OX + MX + 0.28, OY + MY + 0.22, mz + 0.42)
    p2 = (OX + MX + 0.14, OY + MY + 0.04, mz + 0.60)
    cyl_between("C_TaskLight_Arm1", p0, p1, 0.012, M["steel_galv"], station, seg=10)
    cyl_between("C_TaskLight_Arm2", p1, p2, 0.012, M["steel_galv"], station, seg=10)
    sphere("C_TaskLight_Joint", 0.020, p1[0], p1[1], p1[2], M["steel_dark"], station, seg=12, rings=6)
    cone("C_TaskLight_Shade", 0.075, 0.035, 0.10, p2[0], p2[1], p2[2] - 0.04,
         M["steel_galv"], station, rot=(math.radians(160), 0, 0), seg=24)
    cy("C_TaskLight_Bulb", 0.030, 0.020, p2[0], p2[1], p2[2] - 0.085,
       M["ceiling_light"], station, seg=16)

    # --------------------------------------------------- bench accessories
    bx("C_Specimen_Tray", 0.34, 0.24, 0.025, -0.02, 0.24, mz + 0.012, M["steel_galv"], station, bevel=0.004)
    for i, (dx, dy) in enumerate(((-0.10, -0.05), (0.0, -0.05), (0.10, -0.05), (-0.05, 0.06), (0.05, 0.06))):
        cy(f"C_Specimen_Mount_{i+1}", 0.028, 0.014, MX + 0.43 + dx, MY + 0.24 + dy, mz + 0.032,
           M["brass"], station, seg=20)
        cy(f"C_Specimen_Sample_{i+1}", 0.018, 0.008, MX + 0.43 + dx, MY + 0.24 + dy, mz + 0.040,
           M["graphite"], station, seg=16)
    bx("C_LensTissue_Box", 0.11, 0.07, 0.035, -0.12, 0.30, mz + 0.018, M["plastic_white"], station, bevel=0.004)
    cy("C_ImmersionOil_Bottle", 0.022, 0.070, -0.24, 0.30, mz + 0.035, M["glass_green"], station, seg=18)
    cy("C_ImmersionOil_Cap", 0.018, 0.020, -0.24, 0.30, mz + 0.080, M["plastic_black"], station, seg=16)
    bx("C_Notebook", 0.22, 0.15, 0.012, 0.20, 0.30, mz + 0.006, M["paint_blue"], station, bevel=0.003)
    bx("C_Notebook_Pages", 0.20, 0.14, 0.006, 0.20, 0.30, mz + 0.014, M["label_white"], station)

    # bench nameplate
    bx("C_Bench_Plate", 0.46, 0.015, 0.10, 0.0, -0.445, 0.80, M["label_white"], bench)
    text("C_Bench_Plate_Title", "METALLOGRAPHIC  MICROSCOPE", 0.025, OX, OY - 0.455, 0.815,
         M["label_black"], bench)
    text("C_Bench_Plate_Sub", "REFLECTED LIGHT  ·  INSPECTION STATION C", 0.017, OX, OY - 0.455, 0.775,
         M["label_black"], bench)

    # stool
    sx, sy = 0.10, -0.80
    cy("C_Stool_Seat", 0.20, 0.06, sx, sy, 0.64, M["plastic_black"], bench, seg=28)
    cy("C_Stool_Column", 0.035, 0.42, sx, sy, 0.40, M["steel_galv"], bench, seg=16)
    for i in range(5):
        a = 2 * math.pi * i / 5
        p = (OX + sx + 0.18 * math.cos(a), OY + sy + 0.18 * math.sin(a), 0.12)
        cyl_between(f"C_Stool_Leg_{i+1}", (OX + sx, OY + sy, 0.18), p, 0.020,
                    M["steel_dark"], bench, seg=8)
        sphere(f"C_Stool_Caster_{i+1}", 0.025, p[0], p[1], 0.055, M["rubber"], bench, seg=12, rings=6)

    # assembly roots
    r1 = assembly("ASM_MicroscopeBench", micro, (OX, OY, 0.02))
    r2 = assembly("ASM_MetallurgicalMicroscope", micro, (OX + MX, OY + MY, BENCH_Z))
    r3 = assembly("ASM_MicroscopeWorkstation", micro, (OX + mon_x, OY + mon_y, BENCH_Z))
    for col, root in ((bench, r1), (scope, r2), (station, r3)):
        parent_all(col, root)
