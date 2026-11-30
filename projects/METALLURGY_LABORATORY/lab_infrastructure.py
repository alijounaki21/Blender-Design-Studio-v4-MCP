"""Safety equipment, electrical distribution, cable management and signage."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)


def build_infrastructure(M, safety, electrical, labels):
    fire = ensure_collection("SAFE_Fire", safety)
    ppe = ensure_collection("SAFE_PPE", safety)
    signs = ensure_collection("SAFE_Signage", safety)
    extraction = ensure_collection("SAFE_Extraction", safety)
    panels = ensure_collection("ELEC_Panels", electrical)
    trays = ensure_collection("ELEC_CableTrays", electrical)
    conduit = ensure_collection("ELEC_Conduit", electrical)
    lab_signs = ensure_collection("LAB_Signs", labels)

    # ------------------------------------------------------- fire extinguisher
    ex, ey = -0.15, 4.43
    box("S_FireExt_Bracket", 0.22, 0.06, 0.08, ex, ey + 0.02, 1.05, M["steel_dark"], fire)
    cyl("S_FireExt_Body", 0.080, 0.46, ex, ey - 0.04, 0.82, M["fire_red"], fire, seg=28)
    cyl("S_FireExt_Top", 0.050, 0.09, ex, ey - 0.04, 1.09, M["steel_dark"], fire, seg=20)
    cyl("S_FireExt_Valve", 0.025, 0.06, ex, ey - 0.04, 1.16, M["brass"], fire, seg=14)
    pipe_run("S_FireExt_Hose",
             [(ex, ey - 0.04, 1.16), (ex + 0.10, ey - 0.04, 1.14),
              (ex + 0.14, ey - 0.04, 0.95), (ex + 0.10, ey - 0.04, 0.82)],
             0.012, M["cable_black"], fire, seg=8)
    cone("S_FireExt_Nozzle", 0.020, 0.010, 0.06, ex + 0.10, ey - 0.04, 0.78,
         M["plastic_black"], fire, rot=(math.pi, 0, 0), seg=12)
    cyl("S_FireExt_Gauge", 0.018, 0.012, ex + 0.04, ey - 0.105, 1.10, M["label_white"], fire,
        rot=(math.pi / 2, 0, 0), seg=12)
    box("S_FireExt_Sign", 0.38, 0.02, 0.18, ex, ey + 0.04, 1.52, M["sign_red"], fire)
    text("S_FireExt_SignText", "FIRE", 0.060, ex, ey + 0.028, 1.54, M["sign_white"], fire)
    text("S_FireExt_SignSub", "EXTINGUISHER", 0.022, ex, ey + 0.028, 1.47, M["sign_white"], fire)
    box("S_FireExt_FloorMark", 0.40, 0.40, 0.004, ex, ey - 0.35, 0.017, M["safety_yellow"], fire)
    text("S_FireExt_FloorText", "KEEP CLEAR", 0.050, ex, ey - 0.35, 0.022, M["label_black"], fire,
         normal=(0, 0, 1), up=(0, 1, 0))

    # ------------------------------------------------------------- first aid
    box("S_FirstAid_Box", 0.30, 0.10, 0.24, -0.15, 4.44, 1.90, M["sign_green"], fire, bevel=0.006)
    box("S_FirstAid_Cross_V", 0.045, 0.012, 0.16, -0.15, 4.385, 1.90, M["sign_white"], fire)
    box("S_FirstAid_Cross_H", 0.14, 0.012, 0.045, -0.15, 4.385, 1.90, M["sign_white"], fire)
    text("S_FirstAid_Label", "FIRST  AID", 0.022, -0.15, 4.385, 1.74, M["label_white"], fire)

    # ----------------------------------------------------------- PPE cabinet
    px, py = 5.72, -4.22
    box("S_PPE_Cabinet", 0.56, 0.50, 1.15, px, py, 0.62, M["ppe_yellow"], ppe, bevel=0.008)
    box("S_PPE_Plinth", 0.60, 0.54, 0.06, px, py, 0.04, M["steel_dark"], ppe)
    for s in (-1, 1):
        box(f"S_PPE_GlassDoor_{'L' if s < 0 else 'R'}", 0.255, 0.012, 0.98,
            px + s * 0.135, py - 0.255, 0.66, M["glass"], ppe)
        box(f"S_PPE_DoorFrame_{'L' if s < 0 else 'R'}", 0.02, 0.02, 1.02,
            px + s * 0.02, py - 0.255, 0.66, M["aluminum_dark"], ppe)
        cyl(f"S_PPE_Handle_{'L' if s < 0 else 'R'}", 0.010, 0.10,
            px + s * 0.06, py - 0.265, 0.66, M["chrome"], ppe,
            rot=(0, math.pi / 2, 0), seg=8)
    # contents
    for i in range(3):
        box(f"S_PPE_GloveBox_{i+1}", 0.12, 0.10, 0.07, px - 0.12 + i * 0.12, py - 0.12, 0.95,
            M["plastic_white"], ppe, bevel=0.003)
    box("S_PPE_Goggles", 0.16, 0.08, 0.05, px - 0.12, py - 0.10, 0.78, M["glass"], ppe)
    box("S_PPE_Goggles_Frame", 0.18, 0.10, 0.02, px - 0.12, py - 0.10, 0.75, M["rubber"], ppe)
    for i in range(2):
        box(f"S_PPE_LabCoat_{i+1}", 0.20, 0.10, 0.42, px + 0.06 + i * 0.01, py - 0.05, 0.62,
            M["label_white"], ppe, bevel=0.006)
    box("S_PPE_Sign", 0.42, 0.02, 0.20, px, py - 0.02, 1.36, M["sign_green"], ppe)
    text("S_PPE_SignText", "PPE", 0.065, px, py - 0.032, 1.38, M["sign_white"], ppe)
    text("S_PPE_SignSub", "EYE  ·  HAND  ·  COAT", 0.020, px, py - 0.032, 1.30, M["sign_white"], ppe)

    # --------------------------------------------------------- safety signs
    def wall_sign(name, body, x, y, z, normal, w=0.34, h=0.16, mat=None, text_mat=None):
        n = normal
        box(name + "_Plate", w, 0.02, h, x, y, z, mat or M["sign_green"], signs, rot=(0, 0, 0))
        # offset text slightly along the normal
        tx = x + n[0] * 0.012
        ty = y + n[1] * 0.012
        text(name + "_Text", body, min(0.035, w / max(len(body), 1) * 1.6), tx, ty, z,
             text_mat or M["sign_white"], signs, normal=n)

    wall_sign("S_Sign_EyeProtection", "EYE PROTECTION", 5.98, 2.42, 1.78, (-1, 0, 0),
              w=0.44, h=0.18, mat=M["sign_green"])
    wall_sign("S_Sign_NoFood", "NO FOOD OR DRINK", 5.98, 2.10, 1.60, (-1, 0, 0),
              w=0.40, h=0.14, mat=M["sign_red"])
    wall_sign("S_Sign_HighVoltage", "HIGH VOLTAGE", 4.55, 4.455, 2.48, (0, -1, 0),
              w=0.42, h=0.16, mat=M["safety_yellow"], text_mat=M["label_black"])
    wall_sign("S_Sign_CrushHazard", "CRUSH HAZARD", 2.0, 2.16, 1.56, (0, -1, 0),
              w=0.40, h=0.16, mat=M["safety_yellow"], text_mat=M["label_black"])
    wall_sign("S_Sign_Hearing", "HEARING PROTECTION", 2.0, 2.16, 1.34, (0, -1, 0),
              w=0.46, h=0.14, mat=M["safety_yellow"], text_mat=M["label_black"])
    wall_sign("S_Sign_EmergencyShower", "EMERGENCY SHOWER", 5.98, 2.78, 1.42, (-1, 0, 0),
              w=0.44, h=0.14, mat=M["sign_green"])

    # ------------------------------------------------ fume extraction snorkel
    base = (5.92, 0.05, 2.65)
    joint1 = (5.55, 0.05, 2.35)
    joint2 = (5.35, -0.45, 2.05)
    hood = (5.30, -0.78, 1.82)
    cyl("S_Snorkel_WallMount", 0.09, 0.10, 5.96, 0.05, 2.65, M["steel_dark"], extraction,
        rot=(0, math.pi / 2, 0), seg=18)
    cyl_between("S_Snorkel_Arm1", base, joint1, 0.045, M["steel_galv"], extraction, seg=14)
    sphere("S_Snorkel_Joint1", 0.060, joint1[0], joint1[1], joint1[2], M["steel_dark"], extraction, seg=16, rings=8)
    cyl_between("S_Snorkel_Arm2", joint1, joint2, 0.045, M["steel_galv"], extraction, seg=14)
    sphere("S_Snorkel_Joint2", 0.060, joint2[0], joint2[1], joint2[2], M["steel_dark"], extraction, seg=16, rings=8)
    cyl_between("S_Snorkel_Arm3", joint2, hood, 0.040, M["steel_galv"], extraction, seg=14)
    cone("S_Snorkel_Hood", 0.22, 0.10, 0.16, hood[0], hood[1], hood[2] - 0.06,
         M["steel_galv"], extraction, seg=28)
    torus("S_Snorkel_HoodRim", 0.215, 0.012, hood[0], hood[1], hood[2] - 0.14,
          M["steel_dark"], extraction, maj=28, minr=5)
    pipe_run("S_Snorkel_Hose",
             [base, (5.75, 0.02, 2.50), joint1, (5.45, -0.20, 2.22), joint2,
              (5.33, -0.62, 1.98), (5.30, -0.74, 1.88)],
             0.020, M["rubber_gray"], extraction, seg=10)
    pipe_run("S_Snorkel_Duct",
             [(5.92, 0.05, 2.65), (5.92, 0.05, 3.20), (5.60, 0.05, 3.55),
              (5.20, 0.05, 3.80), (5.20, 0.05, 4.18)],
             0.10, M["steel_galv"], extraction, seg=18)
    box("S_Snorkel_Fan", 0.30, 0.30, 0.24, 5.92, 0.05, 3.32, M["steel_painted"], extraction, bevel=0.008)
    grille("S_Snorkel_FanGrille", 0.24, 0.02, 0.18, 5.92, -0.115, 3.32,
           M["steel_dark"], extraction, count=5, axis="Z")

    # -------------------------------------------------------- electrical panel
    epx, epy = 4.55, 4.44
    box("E_MainPanel_Body", 0.86, 0.18, 1.00, epx, epy, 1.92, M["paint_gray"], panels, bevel=0.008)
    box("E_MainPanel_Door", 0.80, 0.02, 0.94, epx, epy - 0.105, 1.92, M["paint_cream"], panels, bevel=0.004)
    for s in (-1, 1):
        box(f"E_MainPanel_Hinge_{'L' if s < 0 else 'R'}", 0.03, 0.04, 0.10,
            epx + s * 0.40, epy - 0.11, 1.92, M["steel_dark"], panels)
    cyl("E_MainPanel_Handle", 0.012, 0.16, epx + 0.30, epy - 0.125, 1.92, M["chrome"], panels,
        rot=(math.pi / 2, 0, 0), seg=10)
    # breaker rows visible through a window
    box("E_MainPanel_Window", 0.56, 0.012, 0.44, epx, epy - 0.118, 1.92, M["screen_dark"], panels)
    for r in range(3):
        for c in range(8):
            box(f"E_Breaker_{r+1}{c+1}", 0.040, 0.02, 0.070,
                epx - 0.24 + c * 0.068, epy - 0.128, 2.10 - r * 0.12,
                M["plastic_black"], panels)
    for i in range(6):
        box(f"E_Panel_Label_{i+1}", 0.08, 0.01, 0.025, epx - 0.28 + i * 0.11, epy - 0.135, 1.60,
            M["label_white"], panels)
    box("E_Panel_WarningLabel", 0.22, 0.01, 0.10, epx, epy - 0.122, 2.30, M["safety_yellow"], panels)
    text("E_Panel_WarningText", "DANGER", 0.026, epx, epy - 0.130, 2.30, M["label_black"], panels)
    pipe_run("E_MainPanel_Conduit",
             [(epx, epy, 1.42), (epx, epy, 0.08), (epx + 0.20, epy, 0.05)],
             0.030, M["steel_galv"], conduit, seg=12)
    text("E_Panel_FloorMark", "KEEP  CLEAR", 0.085, epx, 3.75, 0.022, M["label_black"], panels,
         normal=(0, 0, 1), up=(0, 1, 0))

    # sub-panel near casting
    box("E_SubPanel_Body", 0.38, 0.12, 0.56, -5.92, 3.30, 1.65, M["paint_gray"], panels, bevel=0.006)
    box("E_SubPanel_Door", 0.34, 0.02, 0.50, -5.92, 3.225, 1.65, M["paint_cream"], panels, bevel=0.003)
    for r in range(2):
        for c in range(4):
            box(f"E_SubBreaker_{r+1}{c+1}", 0.045, 0.02, 0.070,
                -6.05 + c * 0.075, 3.21, 1.80 - r * 0.13, M["plastic_black"], panels)
    text("E_SubPanel_Label", "ZONE A  ·  25 kW", 0.020, -5.92, 3.21, 1.45, M["label_white"], panels,
         normal=(1, 0, 0))

    # --------------------------------------------------------- cable trays
    # right wall tray
    box("E_Tray_Right_Rail_A", 0.035, 8.40, 0.035, 5.80, 0.10, 2.98, M["steel_galv"], trays)
    box("E_Tray_Right_Rail_B", 0.035, 8.40, 0.035, 5.92, 0.10, 2.98, M["steel_galv"], trays)
    for i in range(28):
        box(f"E_Tray_Right_Rung_{i+1}", 0.14, 0.025, 0.020, 5.86, -4.05 + i * 0.30, 2.96,
            M["steel_galv"], trays)
    for i, (dy, mat) in enumerate(((0.00, M["cable_black"]), (0.06, M["cable_blue"]), (-0.06, M["cable_black"]))):
        cable_run(f"E_Tray_Right_Cable_{i+1}",
                  [(5.86 + dy, -4.10, 3.00), (5.86 + dy, 4.30, 3.00)],
                  0.014, mat, trays)
    # rear wall tray above the window
    box("E_Tray_Rear_Rail_A", 11.60, 0.035, 0.035, 0.0, 4.30, 3.56, M["steel_galv"], trays)
    box("E_Tray_Rear_Rail_B", 11.60, 0.035, 0.035, 0.0, 4.42, 3.56, M["steel_galv"], trays)
    for i in range(38):
        box(f"E_Tray_Rear_Rung_{i+1}", 0.025, 0.14, 0.020, -5.70 + i * 0.31, 4.36, 3.54,
            M["steel_galv"], trays)
    for i, (dz, mat) in enumerate(((0.0, M["cable_black"]), (0.05, M["cable_blue"]))):
        cable_run(f"E_Tray_Rear_Cable_{i+1}",
                  [(-5.75, 4.36 + dz, 3.58), (5.75, 4.36 + dz, 3.58)],
                  0.013, mat, trays)
    # vertical drops
    pipe_run("E_Tray_Drop_Main",
             [(5.86, 2.98, 2.98), (5.86, 2.98, 1.42), (5.86, 2.98, 1.42)],
             0.022, M["steel_galv"], conduit, seg=10)
    pipe_run("E_Tray_Drop_Casting",
             [(5.86, 3.00, 3.00), (5.55, 3.00, 3.90), (5.55, 4.42, 3.90),
              (-5.70, 4.42, 3.90), (-5.70, 4.42, 1.80)],
             0.018, M["steel_galv"], conduit, seg=10)

    # ------------------------------------------------------------- outlets
    for i, (ox, oy, normal) in enumerate((
        (-2.20, 4.47, (0, -1, 0)), (0.90, 4.47, (0, -1, 0)),
        (5.96, 0.90, (-1, 0, 0)), (5.96, 3.80, (-1, 0, 0)),
        (-5.96, 3.20, (1, 0, 0)), (2.90, 4.47, (0, -1, 0)),
    )):
        box(f"E_Outlet_{i+1}", 0.10, 0.025, 0.10, ox, oy, 0.32, M["plastic_white"], conduit,
            rot=(0, 0, 0))
        box(f"E_Outlet_Cover_{i+1}", 0.08, 0.012, 0.08, ox + normal[0] * 0.015, oy + normal[1] * 0.015, 0.32,
            M["steel_galv"], conduit)
        cyl(f"E_Outlet_Socket_{i+1}", 0.020, 0.010, ox + normal[0] * 0.022, oy + normal[1] * 0.022, 0.32,
            M["label_black"], conduit, rot=(math.pi / 2, 0, 0) if normal[1] else (0, math.pi / 2, 0), seg=12)

    # ------------------------------------------------------- hanging zone signs
    zone_signs = (
        ("A", "ZONE A  ·  CASTING", -3.8, 1.05, 2.95),
        ("B", "ZONE B  ·  ROLLING MILL", 2.0, 1.05, 2.95),
        ("C", "ZONE C  ·  MICROSCOPY", -3.6, -2.45, 3.05),
        ("D", "ZONE D  ·  SPECIMEN PREP", 4.35, 1.05, 2.95),
        ("E", "ZONE E  ·  CHARACTERIZATION", 3.55, -3.95, 3.05),
    )
    for code, body, x, y, z in zone_signs:
        box(f"L_ZoneSign_{code}_Plate", 0.74, 0.025, 0.19, x, y, z, M["paint_blue"], lab_signs, bevel=0.004)
        text(f"L_ZoneSign_{code}_Text", body, 0.034, x, y - 0.020, z, M["label_white"], lab_signs)
        for s in (-1, 1):
            cyl(f"L_ZoneSign_{code}_Rod_{'L' if s < 0 else 'R'}", 0.008, 1.18,
                x + s * 0.28, y, z + 0.68, M["steel_galv"], lab_signs, seg=8)

    # room title on rear wall
    text("L_RoomTitle", "METALLURGY  LABORATORY", 0.165, -1.35, 4.46, 3.55,
         M["label_black"], lab_signs)
    text("L_RoomSubtitle", "MATERIALS  SCIENCE  ·  RESEARCH  ·  ANALYSIS", 0.062, -1.35, 4.46, 3.36,
         M["wall_accent"], lab_signs)

    r1 = assembly("ASM_FireSafety", safety, (0.0, 4.0, 0.02))
    r2 = assembly("ASM_PPEStation", safety, (5.72, -4.22, 0.02))
    r3 = assembly("ASM_ExtractionSystem", safety, (5.6, 0.0, 2.2))
    r4 = assembly("ASM_ElectricalDistribution", electrical, (4.55, 4.4, 1.9))
    r5 = assembly("ASM_Signage", labels, (0.0, 0.0, 2.9))
    for col, root in ((fire, r1), (ppe, r2), (extraction, r3), (panels, r4), (trays, r4), (conduit, r4), (lab_signs, r5), (signs, r5)):
        parent_all(col, root)
