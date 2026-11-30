"""Zone 2 — laboratory hot rolling mill with integrated reheat chamber.

Layout: strip travels along +X. Reheat furnace at the entry, two-high mill stand
in the centre, instrumented runout table at the exit. Rolls turn about Y.
"""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

OY = -3.45
FURN_X = -7.95
MILL_X = -5.05
PASS_Z = 0.90
ROLL_LOW_Z = 0.815
ROLL_UP_Z = 0.985
ROLL_R = 0.135
ROLL_LEN = 0.96


def build_rolling(M, rolling):
    found = ensure_collection("ROLL_Foundation", rolling)
    furnace = ensure_collection("ROLL_Reheat_Furnace", rolling)
    frame = ensure_collection("ROLL_Mill_Frame", rolling)
    rolls = ensure_collection("ROLL_Rolls", rolling)
    drive = ensure_collection("ROLL_Drive", rolling)
    tables = ensure_collection("ROLL_Tables", rolling)
    cooling = ensure_collection("ROLL_Cooling", rolling)
    guards = ensure_collection("ROLL_Guards", rolling)
    controls = ensure_collection("ROLL_Controls", rolling)

    def bx(name, sx, sy, sz, x, y, z, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, x, y, z, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, x, y, z, mat, col, rot=(0, 0, 0), seg=28, r2=None):
        return cyl(name, r, h, x, y, z, mat, col, rot=rot, seg=seg, r2=r2)

    def tor(name, R, r, x, y, z, mat, col, rot=(0, 0, 0), maj=40, minr=8):
        return torus(name, R, r, x, y, z, mat, col, rot=rot, maj=maj, minr=minr)

    # ---------------------------------------------------------- foundations
    bx("B_Furnace_Plinth", 1.92, 1.52, 0.16, FURN_X, OY, 0.08, M["floor_concrete"], found, bevel=0.006)
    bx("B_Furnace_SteelBase", 1.80, 1.42, 0.04, FURN_X, OY, 0.18, M["steel_dark"], found)
    bx("B_Mill_Plinth", 1.55, 2.95, 0.18, MILL_X, OY - 0.10, 0.09, M["floor_concrete"], found, bevel=0.008)
    bx("B_Mill_TopPlate", 1.35, 2.70, 0.04, MILL_X, OY - 0.10, 0.20, M["steel_dark"], found)
    for i, (dx, dy) in enumerate(((-0.60, -1.25), (0.60, -1.25), (-0.60, 1.05), (0.60, 1.05))):
        bolt(f"B_Mill_Anchor_{i+1}", MILL_X + dx, OY - 0.10 + dy, 0.235, M["steel_galv"],
             found, r=0.022, h=0.022, axis="Z")

    # --------------------------------------------------------- reheat furnace
    fx = FURN_X
    bx("B_Furnace_Shell", 1.68, 1.32, 1.42, fx, OY, 0.92, M["paint_graphite"], furnace, bevel=0.012)
    # insulated outer cladding panels
    for i, dy in enumerate((-0.50, 0.0, 0.50)):
        bx(f"B_Furnace_Cladding_{i+1}", 1.70, 0.24, 1.18, fx, OY + dy, 0.94,
           M["steel_painted"], furnace, bevel=0.004)
    bx("B_Furnace_Top", 1.70, 1.34, 0.10, fx, OY, 1.68, M["steel_painted"], furnace, bevel=0.006)
    # front access door, hinges, handle and labels (facing the hall)
    bx("B_Furnace_FrontDoor", 0.88, 0.035, 0.66, fx, OY - 0.676, 0.96,
       M["steel_painted"], furnace, bevel=0.006)
    bx("B_Furnace_FrontDoor_Inset", 0.70, 0.014, 0.48, fx, OY - 0.697, 0.96,
       M["paint_graphite"], furnace)
    for i, dz in enumerate((-0.26, 0.0, 0.26)):
        bx(f"B_Furnace_FrontHinge_{i+1}", 0.05, 0.05, 0.07, fx - 0.455, OY - 0.690,
           0.96 + dz, M["steel_dark"], furnace)
    bx("B_Furnace_FrontHandle", 0.04, 0.05, 0.24, fx + 0.38, OY - 0.706, 0.96,
       M["chrome"], furnace, bevel=0.004)
    bx("B_Furnace_NamePlate", 0.62, 0.014, 0.13, fx, OY - 0.706, 1.50,
       M["label_white"], furnace)
    text("B_Furnace_NamePlate_Text", "REHEAT  FURNACE", 0.032, fx, OY - 0.716, 1.514,
         M["label_black"], furnace)
    text("B_Furnace_NamePlate_Sub", "1180 °C  ·  ZONE 1", 0.016, fx, OY - 0.716, 1.478,
         M["label_black"], furnace)
    bx("B_Furnace_WarnLabel", 0.24, 0.012, 0.14, fx - 0.58, OY - 0.700, 1.42,
       M["safety_yellow"], furnace)
    text("B_Furnace_WarnText", "HOT", 0.044, fx - 0.58, OY - 0.708, 1.440,
         M["label_black"], furnace)
    text("B_Furnace_WarnSub", "SURFACE", 0.016, fx - 0.58, OY - 0.708, 1.398,
         M["label_black"], furnace)
    for i, dx in enumerate((-0.80, 0.80)):
        bx(f"B_Furnace_CornerRib_{i+1}", 0.055, 0.045, 1.34, fx + dx, OY - 0.680, 0.94,
           M["steel_dark"], furnace)
    # refractory door frame on the mill side (+X)
    bx("B_Furnace_DoorFrame", 0.10, 0.86, 0.62, fx + 0.85, OY, 0.90, M["steel_dark"], furnace, bevel=0.006)
    bx("B_Furnace_Opening", 0.06, 0.62, 0.30, fx + 0.89, OY, PASS_Z, M["warm_glow"], furnace)
    # sliding door, parked half-open
    bx("B_Furnace_Door", 0.06, 0.80, 0.58, fx + 0.93, OY, 1.02, M["refractory"], furnace, bevel=0.006)
    bx("B_Furnace_Door_Plate", 0.02, 0.74, 0.52, fx + 0.965, OY, 1.02, M["steel_painted"], furnace)
    bx("B_Furnace_Door_Port", 0.015, 0.16, 0.12, fx + 0.978, OY, 1.02, M["glass_view"], furnace)
    bx("B_Furnace_Door_Handle", 0.05, 0.05, 0.22, fx + 0.99, OY - 0.42, 1.02, M["chrome"], furnace)
    bx("B_Furnace_Door_Track_Top", 0.10, 0.90, 0.05, fx + 0.95, OY, 1.34, M["steel_dark"], furnace)
    bx("B_Furnace_Door_Track_Bot", 0.10, 0.90, 0.05, fx + 0.95, OY, 0.70, M["steel_dark"], furnace)
    # chamber interior: hearth, elements, billet
    bx("B_Furnace_Hearth", 0.80, 0.56, 0.06, fx + 0.42, OY, PASS_Z - 0.05, M["refractory"], furnace)
    for i, dy in enumerate((-0.24, -0.08, 0.08, 0.24)):
        bx(f"B_Furnace_Element_{i+1}", 0.72, 0.035, 0.035, fx + 0.40, OY + dy, PASS_Z + 0.16,
           M["heating_element"], furnace)
    for i, dz in enumerate((0.08, 0.24)):
        bx(f"B_Furnace_ElementSide_{i+1}", 0.72, 0.03, 0.03, fx + 0.40, OY - 0.30, PASS_Z + dz,
           M["heating_element"], furnace)
        bx(f"B_Furnace_ElementSideB_{i+1}", 0.72, 0.03, 0.03, fx + 0.40, OY + 0.30, PASS_Z + dz,
           M["heating_element"], furnace)
    bx("B_Furnace_Billet", 0.62, 0.46, 0.075, fx + 0.40, OY, PASS_Z - 0.005, M["hot_billet"], furnace,
       bevel=0.004)
    # thermocouple + flue
    cy("B_Furnace_Thermocouple", 0.018, 0.26, fx - 0.10, OY + 0.52, 1.78, M["steel_polished"],
       furnace, seg=10)
    cy("B_Furnace_ThermocoupleHead", 0.045, 0.07, fx - 0.10, OY + 0.52, 1.92, M["plastic_black"],
       furnace, seg=16)
    cone("B_Furnace_Flue", 0.16, 0.10, 0.30, fx - 0.35, OY + 0.10, 1.90, M["steel_galv"], furnace, seg=20)
    cy("B_Furnace_FluePipe", 0.09, 1.05, fx - 0.35, OY + 0.10, 2.60, M["steel_galv"], furnace, seg=20)
    # gas / atmosphere panel
    bx("B_Furnace_GasPanel", 0.30, 0.10, 0.34, fx - 0.62, OY - 0.70, 1.20, M["steel_dark"], furnace,
       bevel=0.005)
    for i, dz in enumerate((0.10, 0.0, -0.10)):
        cy(f"B_Furnace_GasValve_{i+1}", 0.035, 0.03, fx - 0.62, OY - 0.76, 1.20 + dz,
           M["brass"], furnace, rot=(math.pi / 2, 0, 0), seg=16)
    pipe_run("B_Furnace_GasLine",
             [(fx - 0.62, OY - 0.76, 1.34), (fx - 0.62, OY - 0.86, 1.45),
              (fx - 0.62, OY - 0.86, 2.35), (fx - 0.35, OY + 0.10, 2.55)],
             0.018, M["copper"], furnace, seg=8)
    # furnace control cabinet
    bx("B_Furnace_Control", 0.34, 0.28, 0.62, fx - 0.86, OY - 0.62, 1.20, M["paint_gray"], furnace,
       bevel=0.008)
    bx("B_Furnace_ControlFace", 0.30, 0.02, 0.50, fx - 0.86, OY - 0.765, 1.20, M["steel_dark"], furnace)
    bx("B_Furnace_PID", 0.20, 0.012, 0.10, fx - 0.86, OY - 0.777, 1.32, M["screen_dark"], furnace)
    text("B_Furnace_TempValue", "1180", 0.042, fx - 0.86, OY - 0.786, 1.325,
         M["led_red"], furnace)
    text("B_Furnace_TempUnit", "°C", 0.020, fx - 0.74, OY - 0.786, 1.325, M["led_red"], furnace)
    text("B_Furnace_TempLabel", "SET  ·  ZONE 1", 0.015, fx - 0.86, OY - 0.786, 1.268,
         M["label_white"], furnace)
    for i in range(4):
        cy(f"B_Furnace_Button_{i+1}", 0.013, 0.014, fx - 0.96 + i * 0.045, OY - 0.777, 1.14,
           M["plastic_black"], furnace, rot=(math.pi / 2, 0, 0), seg=10)
    cy("B_Furnace_OverTempLamp", 0.016, 0.014, fx - 0.86, OY - 0.777, 1.08, M["led_amber"],
       furnace, rot=(math.pi / 2, 0, 0), seg=12)
    text("B_Furnace_OverTempLabel", "OVER-TEMP", 0.012, fx - 0.86, OY - 0.786, 1.045,
         M["label_white"], furnace)
    cable_run("B_Furnace_PowerCable",
              [(fx - 0.86, OY - 0.76, 0.92), (fx - 0.86, OY - 0.90, 0.60),
               (fx - 0.86, OY - 0.90, 0.08), (fx - 0.40, OY - 0.98, 0.04)],
              0.018, M["cable_black"], furnace)

    # ------------------------------------------------------- transfer rollers
    for i in range(4):
        rx = fx + 0.98 + i * 0.24
        cy(f"B_Transfer_Roller_{i+1}", 0.045, 0.62, rx, OY, PASS_Z - 0.06, M["steel_dark"],
           tables, rot=(math.pi / 2, 0, 0), seg=18)
        for s in (-1, 1):
            cy(f"B_Transfer_Bearing_{i+1}{'F' if s < 0 else 'B'}", 0.052, 0.035,
               rx, OY + s * 0.33, PASS_Z - 0.06, M["steel_galv"], tables,
               rot=(math.pi / 2, 0, 0), seg=14)
    for s in (-1, 1):
        bx(f"B_Transfer_Rail_{'F' if s < 0 else 'B'}", 0.98, 0.05, 0.09,
           fx + 1.34, OY + s * 0.36, PASS_Z - 0.10, M["steel_painted"], tables)
        bx(f"B_Transfer_Leg_{'F' if s < 0 else 'B'}", 0.06, 0.06, 0.70,
           fx + 1.34, OY + s * 0.36, 0.35, M["steel_painted"], tables)
    # hot billet on the transfer table
    bx("B_Transfer_Billet", 0.56, 0.42, 0.065, fx + 1.24, OY, PASS_Z + 0.02, M["hot_billet"], tables,
       bevel=0.004)
    bx("B_Transfer_Scale", 0.60, 0.46, 0.006, fx + 1.24, OY, PASS_Z - 0.015, M["steel_dark"], tables)

    # ------------------------------------------------------------ mill stand
    mx = MILL_X
    for side, hy in (("Front", OY - 0.55), ("Back", OY + 0.55)):
        bx(f"B_Housing_{side}_Base", 0.98, 0.32, 0.18, mx, hy, 0.31, M["steel_painted"], frame,
           bevel=0.008)
        bx(f"B_Housing_{side}_UprightL", 0.20, 0.28, 1.34, mx - 0.40, hy, 1.07,
           M["steel_painted"], frame, bevel=0.010)
        bx(f"B_Housing_{side}_UprightR", 0.20, 0.28, 1.34, mx + 0.40, hy, 1.07,
           M["steel_painted"], frame, bevel=0.010)
        bx(f"B_Housing_{side}_TopCap", 0.98, 0.34, 0.22, mx, hy, 1.82, M["steel_painted"], frame,
           bevel=0.010)
        bx(f"B_Housing_{side}_WindowLinerL", 0.03, 0.02, 1.18, mx - 0.285, hy, 1.03,
           M["steel_polished"], frame)
        bx(f"B_Housing_{side}_WindowLinerR", 0.03, 0.02, 1.18, mx + 0.285, hy, 1.03,
           M["steel_polished"], frame)
        bx(f"B_Housing_{side}_WindowLinerTop", 0.60, 0.02, 0.03, mx, hy, 1.63,
           M["steel_polished"], frame)
        # bolts
        for j, z in enumerate((0.45, 0.85, 1.50)):
            bolt(f"B_Housing_{side}_BoltL{j+1}", mx - 0.40, hy - 0.155, z,
                 M["steel_galv"], frame, r=0.014, h=0.012, axis="Y")
            bolt(f"B_Housing_{side}_BoltR{j+1}", mx + 0.40, hy - 0.155, z,
                 M["steel_galv"], frame, r=0.014, h=0.012, axis="Y")
        # bearing caps outside the housing
        for j, z in enumerate((ROLL_LOW_Z, ROLL_UP_Z)):
            oy = hy + (0.17 if side == "Back" else -0.17)
            bx(f"B_Housing_{side}_BearingCap_{j+1}", 0.36, 0.06, 0.30, mx, oy, z,
               M["steel_dark"], frame, bevel=0.006)
            for k, (dx, dz) in enumerate(((-0.12, 0.10), (0.12, 0.10), (-0.12, -0.10), (0.12, -0.10))):
                bolt(f"B_Housing_{side}_CapBolt_{j+1}{k+1}", mx + dx, oy, z + dz,
                     M["steel_galv"], frame, r=0.010, h=0.010, axis="Y")

    # ------------------------------------------------------------- roll stack
    for label, z in (("Lower", ROLL_LOW_Z), ("Upper", ROLL_UP_Z)):
        cy(f"B_Roll_{label}_Body", ROLL_R, ROLL_LEN, mx, OY, z, M["steel_polished"], rolls,
           rot=(math.pi / 2, 0, 0), seg=56)
        # ground finish bands + end chamfers
        for s in (-1, 1):
            tor(f"B_Roll_{label}_EndRing_{'F' if s < 0 else 'B'}", ROLL_R + 0.004, 0.008,
                mx, OY + s * 0.455, z, M["steel_brushed"], rolls,
                rot=(math.pi / 2, 0, 0), maj=48, minr=5)
            cy(f"B_Roll_{label}_Neck_{'F' if s < 0 else 'B'}", 0.075, 0.26,
               mx, OY + s * 0.60, z, M["steel_polished"], rolls,
               rot=(math.pi / 2, 0, 0), seg=24)
            bx(f"B_Roll_{label}_Chock_{'F' if s < 0 else 'B'}", 0.24, 0.20, 0.26,
               mx, OY + s * 0.60, z, M["steel_dark"], rolls, bevel=0.006)
            bx(f"B_Roll_{label}_ChockLiner_{'F' if s < 0 else 'B'}", 0.25, 0.21, 0.05,
               mx, OY + s * 0.60, z + 0.105, M["brass"], rolls)
        # roll wipers
        for s in (-1, 1):
            bx(f"B_Roll_{label}_Wiper_{'F' if s < 0 else 'B'}", 0.90, 0.02, 0.04,
               mx, OY + s * 0.40, z + 0.10, M["rubber_gray"], rolls)

    # entry and exit guides
    for s, gx in (("Entry", mx - 0.33), ("Exit", mx + 0.33)):
        bx(f"B_{s}_Guide_Top", 0.18, 0.66, 0.05, gx, OY, ROLL_UP_Z + 0.09, M["brass_dark"], rolls)
        bx(f"B_{s}_Guide_Bottom", 0.18, 0.66, 0.05, gx, OY, ROLL_LOW_Z - 0.09, M["brass_dark"], rolls)
        for k, sy in enumerate((-0.30, 0.30)):
            bx(f"B_{s}_Guide_Side_{k+1}", 0.18, 0.04, 0.30, gx, OY + sy, PASS_Z, M["steel_dark"], rolls)

    # strip through the mill (hot side) and along the runout
    bx("B_Strip_Hot", 0.70, 0.52, 0.030, mx + 0.10, OY, PASS_Z, M["hot_strip"], rolls)
    bx("B_Strip_Hot_Edge_F", 0.70, 0.012, 0.034, mx + 0.10, OY - 0.26, PASS_Z, M["steel_dark"], rolls)
    bx("B_Strip_Hot_Edge_B", 0.70, 0.012, 0.034, mx + 0.10, OY + 0.26, PASS_Z, M["steel_dark"], rolls)
    bx("B_Strip_Cool", 1.90, 0.52, 0.026, mx + 1.40, OY, PASS_Z - 0.002, M["aluminum"], rolls)
    bx("B_Strip_Cool_Edge_F", 1.90, 0.010, 0.030, mx + 1.40, OY - 0.26, PASS_Z, M["steel_brushed"], rolls)
    bx("B_Strip_Cool_Edge_B", 1.90, 0.010, 0.030, mx + 1.40, OY + 0.26, PASS_Z, M["steel_brushed"], rolls)

    # --------------------------------------------------------- screwdowns
    for side, hy in (("Front", OY - 0.55), ("Back", OY + 0.55)):
        for k, dx in enumerate((-0.20, 0.20)):
            cy(f"B_Screwdown_{side}_{k+1}", 0.030, 0.50, mx + dx, hy, 2.00,
               M["steel_polished"], frame, seg=16)
            cy(f"B_ScrewdownNut_{side}_{k+1}", 0.055, 0.07, mx + dx, hy, 1.76,
               M["brass"], frame, seg=6)
            handwheel(f"B_AdjustHandwheel_{side}_{k+1}", (mx + dx, hy, 2.22), 0.135, "Z",
                      M["steel_dark"], frame, spokes=4, rim_mat=M["steel_painted"])
        bx(f"B_Screwdown_CrossBlock_{side}", 0.66, 0.22, 0.10, mx, hy, 1.70,
           M["steel_dark"], frame, bevel=0.005)
        # hydraulic roll-balance capsules
        for k, dx in enumerate((-0.30, 0.30)):
            cy(f"B_HydraulicCapsule_{side}_{k+1}", 0.055, 0.24, mx + dx, hy, 1.62,
               M["steel_dark"], frame, seg=18)
            pipe_run(f"B_HydraulicHose_{side}_{k+1}",
                     [(mx + dx, hy, 1.52), (mx + dx, hy + (0.28 if side == "Back" else -0.28), 1.50),
                      (mx + dx, hy + (0.28 if side == "Back" else -0.28), 1.20)],
                     0.010, M["cable_black"], frame, seg=8)

    # roll gap indicator on the front housing
    bx("B_GapIndicator_Plate", 0.26, 0.02, 0.18, mx - 0.55, OY - 0.72, 1.42,
       M["label_white"], frame)
    text("B_GapIndicator_Value", "0.42", 0.038, mx - 0.55, OY - 0.732, 1.44,
         M["label_black"], frame)
    text("B_GapIndicator_Label", "ROLL GAP mm", 0.013, mx - 0.55, OY - 0.732, 1.385,
         M["label_black"], frame)

    # --------------------------------------------------------------- drive
    dx0, dy0 = mx, OY - 1.95
    bx("B_Drive_Base", 0.72, 1.00, 0.16, dx0, dy0, 0.24, M["steel_dark"], drive, bevel=0.006)
    # gearbox nearest the mill
    bx("B_Gearbox_Body", 0.52, 0.46, 0.58, dx0, dy0 + 0.42, 0.72, M["paint_blue"], drive, bevel=0.010)
    for i in range(5):
        bx(f"B_Gearbox_Fin_{i+1}", 0.54, 0.02, 0.44, dx0, dy0 + 0.21 + i * 0.10, 0.72,
           M["paint_blue"], drive)
    bx("B_Gearbox_Cover", 0.34, 0.02, 0.32, dx0, dy0 + 0.655, 0.76, M["steel_painted"], drive,
       bevel=0.005)
    for i in range(4):
        bolt(f"B_Gearbox_Bolt_{i+1}", dx0 - 0.12 + (i % 2) * 0.24, dy0 + 0.67,
             0.64 + (i // 2) * 0.22, M["steel_galv"], drive, r=0.010, h=0.010, axis="Y")
    cy("B_Gearbox_OilSight", 0.048, 0.02, dx0, dy0 + 0.67, 0.50, M["glass"], drive,
       rot=(math.pi / 2, 0, 0), seg=20)
    tor("B_Gearbox_OilSightRing", 0.056, 0.008, dx0, dy0 + 0.66, 0.50, M["brass"], drive,
        rot=(math.pi / 2, 0, 0), maj=20, minr=4)
    # motor behind the gearbox
    cy("B_Motor_Body", 0.225, 0.62, dx0, dy0 - 0.12, 0.72, M["paint_blue"], drive,
       rot=(math.pi / 2, 0, 0), seg=36)
    for i in range(9):
        tor(f"B_Motor_Fin_{i+1}", 0.232, 0.012, dx0, dy0 - 0.40 + i * 0.065, 0.72,
            M["paint_blue"], drive, rot=(math.pi / 2, 0, 0), maj=36, minr=5)
    cy("B_Motor_FanCowl", 0.215, 0.16, dx0, dy0 - 0.51, 0.72, M["steel_dark"], drive,
       rot=(math.pi / 2, 0, 0), seg=28)
    grille("B_Motor_FanGrille", 0.30, 0.02, 0.30, dx0, dy0 - 0.595, 0.72,
           M["steel_dark"], drive, count=5, axis="Z")
    bx("B_Motor_TerminalBox", 0.20, 0.18, 0.14, dx0, dy0 - 0.12, 0.97, M["steel_dark"], drive)
    bx("B_Motor_Foot_F", 0.26, 0.12, 0.14, dx0, dy0 - 0.34, 0.50, M["steel_dark"], drive)
    bx("B_Motor_Foot_B", 0.26, 0.12, 0.14, dx0, dy0 + 0.10, 0.50, M["steel_dark"], drive)
    # couplings and spindle to the lower roll
    cy("B_Coupling_Front", 0.095, 0.10, dx0, dy0 + 0.16, 0.72, M["steel_dark"], drive,
       rot=(math.pi / 2, 0, 0), seg=24)
    cy("B_Coupling_Rear", 0.095, 0.10, dx0, dy0 - 0.42, 0.72, M["steel_dark"], drive,
       rot=(math.pi / 2, 0, 0), seg=24)
    cyl_between("B_MainSpindle", (dx0, dy0 + 0.68, ROLL_LOW_Z),
                (dx0, OY - 0.62, ROLL_LOW_Z), 0.062, M["steel_polished"], drive, seg=20)
    for s in (-1, 1):
        cy(f"B_SpindleCoupling_{'A' if s < 0 else 'B'}", 0.105, 0.07,
           dx0, (dy0 + 0.68 + OY - 0.62) / 2 + s * 0.42, ROLL_LOW_Z,
           M["steel_dark"], drive, rot=(math.pi / 2, 0, 0), seg=24)
    # motor cable
    cable_run("B_Motor_Cable",
              [(dx0 + 0.10, dy0 - 0.18, 0.97), (dx0 + 0.30, dy0 - 0.24, 0.80),
               (dx0 + 0.44, dy0 - 0.30, 0.40), (dx0 + 0.44, dy0 - 0.42, 0.06),
               (dx0 + 0.10, dy0 - 0.60, 0.04)],
              0.024, M["cable_black"], drive)
    # lubrication lines
    pipe_run("B_Lube_Line_1",
             [(dx0 + 0.26, dy0 + 0.55, 0.95), (dx0 + 0.34, dy0 + 0.70, 0.95),
              (dx0 + 0.34, OY - 0.62, 0.95), (dx0 + 0.20, OY - 0.62, ROLL_LOW_Z + 0.18)],
             0.010, M["copper"], drive, seg=8)

    # --------------------------------------------------------------- tables
    # runout table from mill exit to the right
    tx0, tx1 = mx + 0.78, mx + 3.45
    bx("B_Runout_Frame", tx1 - tx0, 0.92, 0.06, (tx0 + tx1) / 2, OY, PASS_Z - 0.10,
       M["steel_painted"], tables, bevel=0.005)
    for i in range(7):
        rx = tx0 + 0.20 + i * 0.34
        cy(f"B_Runout_Roller_{i+1}", 0.042, 0.72, rx, OY, PASS_Z - 0.055, M["steel_polished"],
           tables, rot=(math.pi / 2, 0, 0), seg=18)
        for s in (-1, 1):
            cy(f"B_Runout_Bearing_{i+1}{'F' if s < 0 else 'B'}", 0.050, 0.035,
               rx, OY + s * 0.38, PASS_Z - 0.055, M["steel_dark"], tables,
               rot=(math.pi / 2, 0, 0), seg=14)
    for i, lx in enumerate((tx0 + 0.12, (tx0 + tx1) / 2, tx1 - 0.12)):
        for s in (-1, 1):
            bx(f"B_Runout_Leg_{i+1}{'F' if s < 0 else 'B'}", 0.06, 0.06, 0.72,
               lx, OY + s * 0.40, 0.36, M["steel_painted"], tables)
            bx(f"B_Runout_Foot_{i+1}{'F' if s < 0 else 'B'}", 0.14, 0.14, 0.025,
               lx, OY + s * 0.40, 0.012, M["steel_dark"], tables)
    for s in (-1, 1):
        bx(f"B_Runout_Guide_{'F' if s < 0 else 'B'}", tx1 - tx0, 0.04, 0.09,
           (tx0 + tx1) / 2, OY + s * 0.43, PASS_Z + 0.07, M["steel_galv"], tables)
    # hot strip cooling along the runout
    for i in range(4):
        bx(f"B_Runout_StripHot_{i+1}", 0.42, 0.52, 0.028, tx0 + 0.28 + i * 0.42, OY,
           PASS_Z, M["hot_strip"], tables)
    bx("B_Runout_StripCool", 0.60, 0.52, 0.026, tx1 - 0.30, OY, PASS_Z, M["aluminum"], tables)

    # --------------------------------------------------------- cooling spray
    pipe_run("B_Coolant_Header",
             [(mx - 0.55, OY + 0.52, 1.42), (mx + 1.30, OY + 0.52, 1.42),
              (mx + 1.30, OY + 0.52, 1.22)],
             0.026, M["hose_blue"], cooling, seg=12)
    for i in range(5):
        nx = mx - 0.35 + i * 0.32
        pipe_run(f"B_Coolant_Nozzle_{i+1}",
                 [(nx, OY + 0.52, 1.42), (nx, OY + 0.46, 1.30), (nx, OY + 0.34, 1.22)],
                 0.010, M["hose_blue"], cooling, seg=8)
        cy(f"B_Coolant_Tip_{i+1}", 0.016, 0.02, nx, OY + 0.32, 1.21, M["brass"], cooling,
           rot=(math.pi / 3, 0, 0), seg=10)
    bx("B_Coolant_Tray", 1.30, 0.50, 0.06, mx + 0.25, OY + 0.62, 0.60, M["steel_galv"], cooling,
       bevel=0.004)
    pipe_run("B_Coolant_Drain",
             [(mx + 0.80, OY + 0.62, 0.57), (mx + 0.80, OY + 0.80, 0.40),
              (mx + 0.80, OY + 0.80, 0.06), (mx + 0.40, OY + 0.92, 0.04)],
             0.020, M["hose_blue"], cooling, seg=8)
    bx("B_Scale_Pan", 0.90, 0.50, 0.10, mx, OY - 0.72, 0.24, M["steel_dark"], cooling, bevel=0.004)
    bx("B_Scale_Pile", 0.70, 0.34, 0.04, mx, OY - 0.72, 0.31, M["floor_joint"], cooling)

    # --------------------------------------------------------------- guards
    for side, gy in (("Front", OY - 0.86), ("Back", OY + 0.86)):
        bx(f"B_Guard_{side}_Bottom", 1.30, 0.05, 0.05, mx, gy, 0.96, M["safety_yellow"], guards)
        bx(f"B_Guard_{side}_Top", 1.30, 0.05, 0.05, mx, gy, 1.48, M["safety_yellow"], guards)
        for s in (-1, 1):
            bx(f"B_Guard_{side}_Post_{'L' if s < 0 else 'R'}", 0.05, 0.05, 0.58,
               mx + s * 0.63, gy, 1.22, M["safety_yellow"], guards)
        bx(f"B_Guard_{side}_Polycarbonate", 1.22, 0.012, 0.48, mx, gy, 1.22, M["glass"], guards)
        for s in (-1, 1):
            cy(f"B_Guard_{side}_Hinge_{'L' if s < 0 else 'R'}", 0.018, 0.10,
               mx + s * 0.63, gy, 1.48, M["steel_galv"], guards, rot=(0, math.pi / 2, 0), seg=10)
    bx("B_Guard_Interlock", 0.10, 0.06, 0.12, mx - 0.70, OY - 0.86, 1.42,
       M["safety_yellow"], guards)
    cy("B_Guard_Interlock_LED", 0.012, 0.012, mx - 0.70, OY - 0.895, 1.45,
       M["led_green"], guards, rot=(math.pi / 2, 0, 0), seg=10)
    bx("B_Machine_Plate", 0.66, 0.015, 0.18, mx, OY - 0.885, 1.62, M["label_white"], frame)
    text("B_Machine_Plate_Title", "HOT  ROLLING  MILL", 0.036, mx, OY - 0.895, 1.655,
         M["label_black"], frame)
    text("B_Machine_Plate_Sub", "2-HI  ·  ROLL Ø270  ·  30 kW  ·  1180 °C", 0.019,
         mx, OY - 0.895, 1.598, M["label_black"], frame)

    # ---------------------------------------------------- thickness gauge
    gx = mx + 0.95
    bx("B_Gauge_Frame_Base", 0.34, 0.24, 0.05, gx, OY - 0.62, 0.72, M["steel_dark"], controls)
    bx("B_Gauge_Frame_Column", 0.12, 0.12, 0.62, gx, OY - 0.62, 1.05, M["steel_painted"], controls)
    bx("B_Gauge_Frame_ArmTop", 0.30, 0.12, 0.09, gx, OY - 0.44, 1.34, M["steel_painted"], controls)
    bx("B_Gauge_Frame_ArmBot", 0.30, 0.12, 0.09, gx, OY - 0.44, 0.74, M["steel_painted"], controls)
    bx("B_Gauge_SensorTop", 0.10, 0.10, 0.06, gx, OY - 0.30, 1.28, M["aluminum_dark"], controls)
    bx("B_Gauge_SensorBot", 0.10, 0.10, 0.06, gx, OY - 0.30, 0.80, M["aluminum_dark"], controls)
    bx("B_Gauge_Display", 0.20, 0.02, 0.10, gx, OY - 0.695, 1.30, M["screen_dark"], controls)
    text("B_Gauge_Value", "2.54", 0.034, gx, OY - 0.707, 1.30, M["led_green"], controls)
    text("B_Gauge_Label", "THICKNESS  mm", 0.012, gx, OY - 0.707, 1.255, M["label_white"], controls)

    # ------------------------------------------------------ operator console
    cx, cy0 = mx, OY - 1.72
    bx("B_Console_Base", 0.80, 0.50, 0.10, cx, cy0, 0.18, M["steel_dark"], controls, bevel=0.006)
    bx("B_Console_Column", 0.18, 0.16, 0.86, cx, cy0, 0.62, M["steel_painted"], controls)
    bx("B_Console_Body", 0.86, 0.40, 0.34, cx, cy0 - 0.02, 1.14, M["paint_gray"], controls,
       bevel=0.008, rot=(math.radians(-12), 0, 0))
    bx("B_Console_Face", 0.82, 0.02, 0.30, cx, cy0 - 0.205, 1.14, M["steel_dark"], controls,
       rot=(math.radians(-12), 0, 0))
    # temperature display
    bx("B_Console_TempBezel", 0.26, 0.02, 0.13, cx - 0.22, cy0 - 0.215, 1.19,
       M["steel_dark"], controls)
    bx("B_Console_TempScreen", 0.22, 0.012, 0.09, cx - 0.22, cy0 - 0.226, 1.19,
       M["screen_dark"], controls)
    text("B_Console_TempValue", "1142", 0.036, cx - 0.22, cy0 - 0.234, 1.19, M["led_red"], controls)
    text("B_Console_TempLabel", "STRIP  °C", 0.013, cx - 0.22, cy0 - 0.234, 1.145,
         M["label_white"], controls)
    # thickness display
    bx("B_Console_ThkScreen", 0.18, 0.012, 0.09, cx + 0.10, cy0 - 0.226, 1.19,
       M["screen_dark"], controls)
    text("B_Console_ThkValue", "2.54", 0.030, cx + 0.10, cy0 - 0.234, 1.19, M["led_green"], controls)
    text("B_Console_ThkLabel", "mm", 0.012, cx + 0.10, cy0 - 0.234, 1.148, M["label_white"], controls)
    # speed display
    bx("B_Console_SpdScreen", 0.16, 0.012, 0.09, cx + 0.32, cy0 - 0.226, 1.19,
       M["screen_dark"], controls)
    text("B_Console_SpdValue", "8.5", 0.028, cx + 0.32, cy0 - 0.234, 1.19, M["led_amber"], controls)
    text("B_Console_SpdLabel", "m/min", 0.011, cx + 0.32, cy0 - 0.234, 1.148,
         M["label_white"], controls)
    # buttons
    for i, mat in enumerate((M["led_green"], M["led_amber"], M["led_red"])):
        cy(f"B_Console_Button_{i+1}", 0.020, 0.016, cx - 0.32 + i * 0.055, cy0 - 0.222, 1.03,
           mat, controls, rot=(math.pi / 2, 0, 0), seg=12)
    cy("B_Console_GapKnob", 0.040, 0.030, cx + 0.30, cy0 - 0.222, 1.03, M["plastic_black"],
       controls, rot=(math.pi / 2, 0, 0), seg=20)
    bx("B_Console_EStop_Plate", 0.12, 0.02, 0.10, cx + 0.12, cy0 - 0.222, 1.02,
       M["safety_yellow"], controls)
    cy("B_Console_EStop", 0.040, 0.030, cx + 0.12, cy0 - 0.232, 1.02, M["plastic_red"],
       controls, rot=(math.pi / 2, 0, 0), seg=20)
    text("B_Console_Label", "HOT  ROLLING  CONTROL", 0.018, cx, cy0 - 0.234, 0.99,
         M["label_white"], controls)

    # ------------------------------------------------------- mill extraction
    cone("B_Extraction_Hood", 0.70, 0.32, 0.30, mx, OY, 3.02, M["hood_steel"], frame, seg=28)
    cyl("B_Extraction_Skirt", 0.705, 0.10, mx, OY, 2.82, M["hood_steel"], frame, seg=28)
    torus("B_Extraction_Hood_Rim", 0.70, 0.022, mx, OY, 2.77, M["steel_dark"], frame,
          maj=32, minr=5)
    cy("B_Extraction_Duct", 0.14, 1.28, mx, OY, 3.80, M["steel_galv"], frame, seg=24)
    for i in range(3):
        tor(f"B_Extraction_Clamp_{i+1}", 0.152, 0.014, mx, OY, 3.32 + i * 0.40,
            M["steel_dark"], frame, maj=24, minr=5)

    # ------------------------------------------------------ assembly roots
    r1 = assembly("ASM_HotRolling_Furnace", rolling, (FURN_X, OY, 0.0))
    r2 = assembly("ASM_HotRolling_MillStand", rolling, (MILL_X, OY, 0.0))
    r3 = assembly("ASM_HotRolling_Drive", rolling, (MILL_X, OY - 1.95, 0.0))
    r4 = assembly("ASM_HotRolling_Tables", rolling, (MILL_X, OY, 0.0))
    r5 = assembly("ASM_HotRolling_Console", rolling, (MILL_X, OY - 1.72, 0.0))
    for col, root in ((found, r2), (furnace, r1), (frame, r2), (rolls, r2),
                      (drive, r3), (tables, r4), (cooling, r2), (guards, r2),
                      (controls, r5)):
        parent_all(col, root)
