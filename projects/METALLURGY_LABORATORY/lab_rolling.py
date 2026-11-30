"""Zone B — laboratory two-high rolling mill."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

OX, OY = 2.0, 2.6
ROLL_LOW_Z = 0.67
ROLL_UP_Z = 0.96
STRIP_Z = 0.815


def build_rolling(M, rolling):
    frame = ensure_collection("ROLL_Frame", rolling)
    rolls = ensure_collection("ROLL_Rolls", rolling)
    drive = ensure_collection("ROLL_Drive", rolling)
    tables = ensure_collection("ROLL_Tables", rolling)
    controls = ensure_collection("ROLL_Controls", rolling)
    guards = ensure_collection("ROLL_Guards", rolling)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=24, r2=None):
        return cyl(name, r, h, OX + lx, OY + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    # ------------------------------------------------------------ foundation
    bx("B_Foundation_Plinth", 2.60, 2.05, 0.12, 0.05, 0.0, 0.06, M["floor_concrete"], frame, bevel=0.006)
    bx("B_Foundation_TopPlate", 2.35, 1.80, 0.035, 0.05, 0.0, 0.137, M["steel_dark"], frame)
    for i, (lx, ly) in enumerate(((-0.95, -0.75), (1.05, -0.75), (-0.95, 0.75), (1.05, 0.75))):
        bolt(f"B_AnchorBolt_{i+1}", OX + lx, OY + ly, 0.16, M["steel_galv"], frame,
             r=0.020, h=0.02, axis="Z")

    # ---------------------------------------------------------- mill housings
    for side, hx in (("L", -0.85), ("R", 0.85)):
        bx(f"B_Housing_{side}_Base", 0.32, 0.82, 0.17, hx, 0.0, 0.245, M["steel_painted"], frame, bevel=0.008)
        bx(f"B_Housing_{side}_UprightFront", 0.28, 0.17, 1.50, hx, -0.325, 1.00, M["steel_painted"], frame, bevel=0.010)
        bx(f"B_Housing_{side}_UprightBack", 0.28, 0.17, 1.50, hx, 0.325, 1.00, M["steel_painted"], frame, bevel=0.010)
        bx(f"B_Housing_{side}_TopCap", 0.32, 0.82, 0.21, hx, 0.0, 1.77, M["steel_painted"], frame, bevel=0.010)
        bx(f"B_Housing_{side}_WindowLinerF", 0.015, 0.02, 1.44, hx, -0.245, 1.00, M["steel_polished"], frame)
        bx(f"B_Housing_{side}_WindowLinerB", 0.015, 0.02, 1.44, hx, 0.245, 1.00, M["steel_polished"], frame)
        # bolts on the uprights
        for j, z in enumerate((0.35, 0.75, 1.45)):
            bolt(f"B_Housing_{side}_Bolt_F{j+1}", OX + hx, OY - 0.415, z,
                 M["steel_galv"], frame, r=0.014, h=0.012, axis="Y")
            bolt(f"B_Housing_{side}_Bolt_B{j+1}", OX + hx, OY + 0.415, z,
                 M["steel_galv"], frame, r=0.014, h=0.012, axis="Y")
        # bearing caps on the outer face
        for j, z in enumerate((ROLL_LOW_Z, ROLL_UP_Z)):
            bx(f"B_Housing_{side}_BearingCap_{j+1}", 0.05, 0.30, 0.28, hx + (0.16 if side == "L" else -0.16), 0.0, z,
               M["steel_dark"], frame, bevel=0.005)
            for k, (yy, zz) in enumerate(((-0.10, 0.10), (0.10, 0.10), (-0.10, -0.10), (0.10, -0.10))):
                bolt(f"B_Housing_{side}_CapBolt_{j+1}{k+1}",
                     OX + hx + (0.19 if side == "L" else -0.19), OY + yy, z + zz,
                     M["steel_galv"], frame, r=0.010, h=0.010, axis="X")
        # adjustment scale plate
        bx(f"B_Housing_{side}_ScalePlate", 0.09, 0.015, 0.30, hx, -0.414, 1.52,
           M["label_white"], frame)
        for k in range(6):
            bx(f"B_Housing_{side}_ScaleTick_{k+1}", 0.05, 0.008, 0.006,
               hx, -0.423, 1.40 + k * 0.045, M["label_black"], frame)

    # ------------------------------------------------------------- roll stack
    for name, z in (("Lower", ROLL_LOW_Z), ("Upper", ROLL_UP_Z)):
        cy(f"B_Roll_{name}_Body", 0.14, 1.16, 0.0, 0.0, z, M["steel_polished"], rolls,
           rot=(0, math.pi / 2, 0), seg=48)
        for s, sx in (("L", -1.0), ("R", 1.0)):
            cy(f"B_Roll_{name}_Neck_{s}", 0.075, 0.26, sx * 0.71, 0.0, z,
               M["steel_polished"], rolls, rot=(0, math.pi / 2, 0), seg=24)
            torus(f"B_Roll_{name}_EndRing_{s}", 0.145, 0.010, OX + sx * 0.57, OY, z,
                  M["steel_polished"], rolls, rot=(0, math.pi / 2, 0), maj=40, minr=6)
            # bearing chock in the housing window
            bx(f"B_Roll_{name}_Chock_{s}", 0.20, 0.30, 0.26, sx * 0.85, 0.0, z,
               M["steel_dark"], rolls, bevel=0.006)
            bx(f"B_Roll_{name}_ChockLiner_{s}", 0.21, 0.31, 0.05, sx * 0.85, 0.0, z + 0.10,
               M["brass"], rolls)
        # roll surface end chamfers
        for s in (-1, 1):
            torus(f"B_Roll_{name}_Chamfer_{'L' if s < 0 else 'R'}", 0.138, 0.006,
                  OX + s * 0.575, OY, z, M["steel_brushed"], rolls,
                  rot=(0, math.pi / 2, 0), maj=40, minr=5)

    # roll gap strip passing through
    bx("B_MetalStrip", 0.62, 2.75, 0.008, 0.0, 0.0, STRIP_Z, M["aluminum"], rolls)
    bx("B_MetalStrip_Edge_L", 0.008, 2.75, 0.010, -0.31, 0.0, STRIP_Z, M["steel_brushed"], rolls)
    bx("B_MetalStrip_Edge_R", 0.008, 2.75, 0.010, 0.31, 0.0, STRIP_Z, M["steel_brushed"], rolls)

    # ----------------------------------------------------- screwdown / wheels
    for side, hx in (("L", -0.85), ("R", 0.85)):
        for k, sy in enumerate((-0.20, 0.20)):
            cy(f"B_Screwdown_{side}_{k+1}", 0.026, 0.44, hx, sy, 1.90, M["steel_polished"],
               frame, seg=16)
            cy(f"B_ScrewdownNut_{side}_{k+1}", 0.048, 0.06, hx, sy, 1.70, M["brass"],
               frame, seg=6)
            handwheel(f"B_AdjustHandwheel_{side}_{k+1}", (OX + hx, OY + sy, 2.10), 0.13, "Z",
                      M["steel_dark"], frame, spokes=4, rim_mat=M["steel_painted"])
        # central pressure block
        bx(f"B_Screwdown_CrossBlock_{side}", 0.20, 0.60, 0.10, hx, 0.0, 1.69,
           M["steel_dark"], frame, bevel=0.005)

    # ---------------------------------------------------------------- drive
    bx("B_Drive_Base", 1.05, 0.70, 0.14, 1.45, -0.20, 0.22, M["steel_dark"], drive, bevel=0.006)
    # motor with cooling fins
    cy("B_Motor_Body", 0.21, 0.62, 1.48, -0.42, 0.55, M["paint_blue"], drive,
       rot=(math.pi / 2, 0, 0), seg=32)
    for i in range(9):
        torus(f"B_Motor_Fin_{i+1}", 0.215, 0.012, OX + 1.48, OY - 0.70 + i * 0.07, 0.55,
              M["paint_blue"], drive, rot=(math.pi / 2, 0, 0), maj=32, minr=5)
    cy("B_Motor_FanCowl", 0.20, 0.16, 1.48, -0.79, 0.55, M["steel_dark"], drive,
       rot=(math.pi / 2, 0, 0), seg=28)
    grille("B_Motor_FanGrille", 0.30, 0.02, 0.30, OX + 1.48, OY - 0.875, 0.55,
           M["steel_dark"], drive, count=5, axis="Z")
    bx("B_Motor_TerminalBox", 0.18, 0.16, 0.12, 1.48, -0.42, 0.79, M["steel_dark"], drive)
    bx("B_Motor_Foot_F", 0.24, 0.14, 0.12, 1.48, -0.60, 0.34, M["steel_dark"], drive)
    bx("B_Motor_Foot_B", 0.24, 0.14, 0.12, 1.48, -0.24, 0.34, M["steel_dark"], drive)
    # gearbox
    bx("B_Gearbox_Body", 0.52, 0.58, 0.58, 1.48, 0.18, 0.55, M["paint_blue"], drive, bevel=0.010)
    for i in range(5):
        bx(f"B_Gearbox_Fin_{i+1}", 0.55, 0.02, 0.42, 1.48, -0.05 + i * 0.10, 0.55,
           M["paint_blue"], drive)
    bx("B_Gearbox_InspectionCover", 0.34, 0.02, 0.30, 1.48, 0.475, 0.60,
       M["steel_painted"], drive, bevel=0.005)
    for i in range(4):
        bolt(f"B_Gearbox_CoverBolt_{i+1}", OX + 1.31 + (i % 2) * 0.34, OY + 0.49,
             0.47 + (i // 2) * 0.26, M["steel_galv"], drive, r=0.010, h=0.010, axis="Y")
    cy("B_Gearbox_OilSight", 0.045, 0.02, 1.48, 0.49, 0.34, M["glass"], drive,
       rot=(math.pi / 2, 0, 0), seg=20)
    cy("B_Gearbox_OilSightRing", 0.055, 0.025, 1.48, 0.48, 0.34, M["brass"], drive,
       rot=(math.pi / 2, 0, 0), seg=20)
    # motor-to-gearbox coupling
    cy("B_Coupling_Shaft", 0.055, 0.22, 1.48, -0.08, 0.55, M["steel_polished"], drive,
       rot=(math.pi / 2, 0, 0), seg=20)
    for s in (-1, 1):
        cy(f"B_Coupling_Flange_{'F' if s < 0 else 'B'}", 0.10, 0.035, 1.48, -0.08 + s * 0.10, 0.55,
           M["steel_dark"], drive, rot=(math.pi / 2, 0, 0), seg=24)
    # output spindle to lower roll
    cy("B_Output_Shaft", 0.050, 0.62, 1.14, 0.18, ROLL_LOW_Z, M["steel_polished"], drive,
       rot=(0, math.pi / 2, 0), seg=20)
    for s in (-1, 1):
        cy(f"B_Output_Coupling_{'L' if s < 0 else 'R'}", 0.095, 0.06, 0.86 + s * 0.05, 0.18, ROLL_LOW_Z,
           M["steel_dark"], drive, rot=(0, math.pi / 2, 0), seg=20)
    # lubrication lines
    pipe_run("B_Lube_Line_1",
             [(OX + 1.25, OY + 0.05, 0.82), (OX + 1.10, OY - 0.10, 0.82),
              (OX + 0.92, OY - 0.18, 0.80), (OX + 0.80, OY - 0.22, ROLL_LOW_Z + 0.16)],
             0.012, M["copper"], drive, seg=8)
    pipe_run("B_Lube_Line_2",
             [(OX + 1.25, OY + 0.32, 0.82), (OX + 1.05, OY + 0.36, 0.82),
              (OX + 0.88, OY + 0.30, 0.80), (OX + 0.80, OY + 0.24, ROLL_UP_Z + 0.16)],
             0.012, M["copper"], drive, seg=8)
    # motor cable
    cable_run("B_Motor_Cable",
              [(OX + 1.48, OY - 0.50, 0.79), (OX + 1.48, OY - 0.80, 0.60),
               (OX + 1.48, OY - 0.90, 0.14), (OX + 1.20, OY - 1.05, 0.05),
               (OX + 0.50, OY - 1.25, 0.05)],
              0.024, M["cable_black"], drive)

    # --------------------------------------------------------- feed / exit
    for side, ty in (("Feed", -1.35), ("Exit", 1.35)):
        bx(f"B_{side}Table_Top", 1.50, 0.90, 0.06, 0.0, ty, 0.72, M["steel_painted"], tables, bevel=0.006)
        for i, (lx, ly) in enumerate(((-0.65, ty - 0.36), (0.65, ty - 0.36), (-0.65, ty + 0.36), (0.65, ty + 0.36))):
            bx(f"B_{side}Table_Leg_{i+1}", 0.06, 0.06, 0.66, lx, ly, 0.38, M["steel_painted"], tables)
            bx(f"B_{side}Table_Foot_{i+1}", 0.12, 0.12, 0.025, lx, ly, 0.055, M["steel_dark"], tables)
        # conveyor rollers
        for i in range(6):
            ry = ty - 0.36 + i * 0.145
            cy(f"B_{side}Table_Roller_{i+1}", 0.040, 1.18, 0.0, ry, 0.771,
               M["steel_polished"], tables, rot=(0, math.pi / 2, 0), seg=18)
            for s in (-1, 1):
                cy(f"B_{side}Table_RollerBearing_{i+1}{'L' if s < 0 else 'R'}", 0.050, 0.03,
                   s * 0.61, ry, 0.771, M["steel_dark"], tables,
                   rot=(0, math.pi / 2, 0), seg=14)
        # side guides
        for s in (-1, 1):
            bx(f"B_{side}Table_Guide_{'L' if s < 0 else 'R'}", 0.035, 0.78, 0.10,
               s * 0.38, ty, 0.84, M["steel_galv"], tables)
            for i in range(2):
                bx(f"B_{side}Table_GuidePost_{'L' if s < 0 else 'R'}{i+1}", 0.04, 0.04, 0.16,
                   s * 0.38, ty - 0.30 + i * 0.60, 0.76, M["steel_dark"], tables)
        # table frame braces
        bx(f"B_{side}Table_Brace_F", 1.30, 0.04, 0.05, 0.0, ty - 0.36, 0.30, M["steel_painted"], tables)
        bx(f"B_{side}Table_Brace_B", 1.30, 0.04, 0.05, 0.0, ty + 0.36, 0.30, M["steel_painted"], tables)

    # ------------------------------------------------------------ guards
    for side, gy in (("Front", -0.44), ("Back", 0.44)):
        bx(f"B_Guard_Frame_{side}_Bottom", 1.24, 0.05, 0.05, 0.0, gy, 0.86,
           M["safety_yellow"], guards)
        bx(f"B_Guard_Frame_{side}_Top", 1.24, 0.05, 0.05, 0.0, gy, 1.36,
           M["safety_yellow"], guards)
        for s in (-1, 1):
            bx(f"B_Guard_Frame_{side}_Post_{'L' if s < 0 else 'R'}", 0.05, 0.05, 0.55,
               s * 0.60, gy, 1.11, M["safety_yellow"], guards)
        bx(f"B_Guard_Polycarbonate_{side}", 1.18, 0.012, 0.46, 0.0, gy, 1.11,
           M["glass"], guards)
        for s in (-1, 1):
            cy(f"B_Guard_Hinge_{side}_{'L' if s < 0 else 'R'}", 0.018, 0.10,
               s * 0.60, gy, 1.36, M["steel_galv"], guards,
               rot=(0, math.pi / 2, 0), seg=10)
    bx("B_Guard_Interlock", 0.10, 0.06, 0.12, -0.66, -0.44, 1.30,
       M["safety_yellow"], guards)
    cy("B_Guard_Interlock_LED", 0.012, 0.012, -0.66, -0.475, 1.33,
       M["led_green"], guards, rot=(math.pi / 2, 0, 0), seg=10)

    # --------------------------------------------------------- control console
    bx("B_Console_Base", 0.62, 0.42, 0.08, 0.0, -1.62, 0.16, M["steel_dark"], controls, bevel=0.006)
    bx("B_Console_Column", 0.16, 0.14, 0.82, 0.0, -1.62, 0.58, M["steel_painted"], controls)
    bx("B_Console_Body", 0.62, 0.34, 0.36, 0.0, -1.60, 1.12, M["paint_gray"], controls, bevel=0.008)
    bx("B_Console_Face", 0.58, 0.02, 0.32, 0.0, -1.775, 1.12, M["steel_dark"], controls)
    # thickness display
    bx("B_Thickness_Display_Bezel", 0.28, 0.02, 0.14, -0.12, -1.79, 1.18,
       M["steel_dark"], controls)
    bx("B_Thickness_Display", 0.24, 0.012, 0.10, -0.12, -1.802, 1.18,
       M["screen_dark"], controls)
    text("B_Thickness_Value", "2.54 mm", 0.042, OX - 0.12, OY - 1.810, 1.18,
         M["led_green"], controls)
    text("B_Thickness_Label", "THICKNESS", 0.020, OX - 0.12, OY - 1.810, 1.235,
         M["label_white"], controls)
    # speed display
    bx("B_Speed_Display", 0.18, 0.012, 0.08, 0.18, -1.802, 1.17,
       M["screen_dark"], controls)
    text("B_Speed_Value", "12.5", 0.034, OX + 0.18, OY - 1.810, 1.17,
         M["led_amber"], controls)
    text("B_Speed_Label", "m/min", 0.016, OX + 0.18, OY - 1.810, 1.135,
         M["label_white"], controls)
    # buttons and selector
    for i, mat in enumerate((M["led_green"], M["led_amber"], M["led_red"])):
        cy(f"B_Console_Button_{i+1}", 0.022, 0.018, -0.22 + i * 0.06, -1.795, 1.00,
           mat, controls, rot=(math.pi / 2, 0, 0), seg=14)
    cy("B_Console_Selector", 0.040, 0.030, 0.20, -1.795, 1.00,
       M["plastic_black"], controls, rot=(math.pi / 2, 0, 0), seg=20)
    bx("B_Console_EStop_Plate", 0.12, 0.02, 0.10, 0.20, -1.795, 1.075,
       M["safety_yellow"], controls)
    cy("B_Console_EStop", 0.040, 0.030, 0.20, -1.810, 1.075,
       M["plastic_red"], controls, rot=(math.pi / 2, 0, 0), seg=20)
    text("B_Console_Label", "TWO-HIGH  ROLLING  MILL", 0.020, OX, OY - 1.810, 0.965,
         M["label_white"], controls)

    # ------------------------------------------------- thickness gauge stand
    bx("B_Gauge_Base", 0.42, 0.30, 0.05, 0.0, 1.62, 0.70, M["steel_dark"], controls)
    bx("B_Gauge_Column", 0.10, 0.10, 0.46, -0.16, 1.62, 0.95, M["steel_painted"], controls)
    bx("B_Gauge_Arm_Top", 0.46, 0.10, 0.08, 0.05, 1.62, 1.17, M["steel_painted"], controls)
    bx("B_Gauge_Arm_Bottom", 0.46, 0.10, 0.08, 0.05, 1.62, 0.74, M["steel_painted"], controls)
    bx("B_Gauge_Sensor_Top", 0.10, 0.10, 0.06, 0.22, 1.62, 1.11, M["aluminum_dark"], controls)
    bx("B_Gauge_Sensor_Bottom", 0.10, 0.10, 0.06, 0.22, 1.62, 0.80, M["aluminum_dark"], controls)
    bx("B_Gauge_Display", 0.18, 0.02, 0.09, 0.10, 1.575, 1.19, M["screen_dark"], controls)
    text("B_Gauge_Value", "2.54", 0.032, OX + 0.10, OY + 1.563, 1.19, M["led_green"], controls)

    # ------------------------------------------------------ machine nameplate
    bx("B_Machine_Plate", 0.52, 0.015, 0.16, 0.0, -0.415, 1.55, M["label_white"], frame)
    text("B_Machine_Plate_Title", "LABORATORY  ROLLING  MILL", 0.030, OX, OY - 0.425, 1.585,
         M["label_black"], frame)
    text("B_Machine_Plate_Sub", "TYPE 2-HI  ·  ROLL Ø280 mm  ·  25 kW", 0.020, OX, OY - 0.425, 1.525,
         M["label_black"], frame)

    # assembly roots
    r1 = assembly("ASM_RollingMill_Frame", rolling, (OX, OY, 0.02))
    r2 = assembly("ASM_RollingMill_Rolls", rolling, (OX, OY, 0.02))
    r3 = assembly("ASM_RollingMill_Drive", rolling, (OX + 1.45, OY - 0.2, 0.02))
    r4 = assembly("ASM_RollingMill_Tables", rolling, (OX, OY, 0.02))
    r5 = assembly("ASM_RollingMill_Controls", rolling, (OX, OY - 1.6, 0.02))
    r6 = assembly("ASM_RollingMill_Guards", rolling, (OX, OY, 0.02))
    for col, root in ((frame, r1), (rolls, r2), (drive, r3), (tables, r4), (controls, r5), (guards, r6)):
        parent_all(col, root)
