"""Zone 1 — vacuum induction melting system (VIM-X500), recreated from the v3 build.

Horizontal water-jacketed melt chamber with a bolted front door and sight glass,
top charging hopper, copper induction coil around a graphite crucible, turbo and
roughing pumps, power/control cabinet and a water chiller.
"""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

OX, OY = -6.85, 3.65
CH_Z = 1.30          # chamber axis height
CH_R = 0.62


def build_vim(M, vim):
    frame = ensure_collection("VIM_Frame", vim)
    chamber = ensure_collection("VIM_Chamber", vim)
    coil = ensure_collection("VIM_Coil_Crucible", vim)
    vacuum = ensure_collection("VIM_Vacuum", vim)
    power = ensure_collection("VIM_Power_Control", vim)
    cooling = ensure_collection("VIM_Cooling", vim)
    charge = ensure_collection("VIM_Charging", vim)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=32, r2=None):
        return cyl(name, r, h, OX + lx, OY + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    def tor(name, R, r, lx, ly, lz, mat, col, rot=(0, 0, 0), maj=40, minr=8):
        return torus(name, R, r, OX + lx, OY + ly, lz, mat, col, rot=rot, maj=maj, minr=minr)

    # ---------------------------------------------------------------- skid
    bx("VIM_Skid", 2.30, 1.50, 0.20, 0.0, 0.0, 0.10, M["steel_dark"], frame, bevel=0.008)
    bx("VIM_Skid_Deck", 2.20, 1.42, 0.04, 0.0, 0.0, 0.215, M["steel_painted"], frame)
    for i, (lx, ly) in enumerate(((-1.02, -0.62), (1.02, -0.62), (-1.02, 0.62), (1.02, 0.62))):
        cy(f"VIM_LevelFoot_{i+1}", 0.055, 0.06, lx, ly, 0.03, M["steel_galv"], frame, seg=16)
        cy(f"VIM_LevelPad_{i+1}", 0.085, 0.018, lx, ly, 0.008, M["rubber"], frame, seg=20)
    # saddle cradles under the chamber
    for i, ly in enumerate((-0.30, 0.30)):
        bx(f"VIM_Cradle_{i+1}", 1.06, 0.14, 0.42, 0.0, ly, 0.48, M["steel_painted"], frame, bevel=0.008)
        bx(f"VIM_CradlePad_{i+1}", 0.98, 0.10, 0.06, 0.0, ly, 0.70, M["rubber_gray"], frame)

    # ------------------------------------------------------------- chamber
    cy("VIM_Chamber_Body", CH_R, 0.92, 0.0, 0.02, CH_Z, M["steel_brushed"], chamber,
       rot=(math.pi / 2, 0, 0), seg=56)
    # water-jacket bands
    for i, ly in enumerate((-0.38, -0.10, 0.18, 0.44)):
        tor(f"VIM_Chamber_Band_{i+1}", CH_R + 0.006, 0.022, 0.0, ly, CH_Z,
            M["steel_polished"], chamber, rot=(math.pi / 2, 0, 0), maj=56, minr=8)
    # rear dome
    sphere("VIM_Chamber_RearDome", CH_R, OX, OY + 0.48, CH_Z, M["steel_brushed"], chamber,
           seg=48, rings=20, scale=(1.0, 0.34, 1.0))
    cy("VIM_Chamber_RearRing", CH_R + 0.02, 0.05, 0.0, 0.46, CH_Z, M["steel_painted"], chamber,
       rot=(math.pi / 2, 0, 0), seg=56)
    # top service port
    cy("VIM_TopPort", 0.16, 0.16, 0.0, 0.02, CH_Z + CH_R + 0.04, M["steel_painted"], chamber, seg=28)
    tor("VIM_TopPort_Flange", 0.19, 0.018, 0.0, 0.02, CH_Z + CH_R + 0.12,
        M["steel_polished"], chamber, maj=32, minr=6)
    bolt_row("VIM_TopPort_Bolt", (OX - 0.16, OY + 0.02, CH_Z + CH_R + 0.125),
             (OX + 0.16, OY + 0.02, CH_Z + CH_R + 0.125), 8, M["steel_galv"], chamber,
             r=0.010, h=0.012, axis="Z")

    # front flange + door
    cy("VIM_FrontFlange", CH_R + 0.075, 0.09, 0.0, -0.47, CH_Z, M["steel_painted"], chamber,
       rot=(math.pi / 2, 0, 0), seg=56)
    cy("VIM_FrontFlange_Face", CH_R + 0.055, 0.03, 0.0, -0.525, CH_Z, M["steel_polished"], chamber,
       rot=(math.pi / 2, 0, 0), seg=56)
    # door disc
    cy("VIM_Door", CH_R + 0.02, 0.12, 0.0, -0.60, CH_Z, M["steel_brushed"], chamber,
       rot=(math.pi / 2, 0, 0), seg=56)
    cy("VIM_Door_Inner", CH_R - 0.05, 0.03, 0.0, -0.665, CH_Z, M["steel_painted"], chamber,
       rot=(math.pi / 2, 0, 0), seg=48)
    # segmented reinforcing ribs on the door
    for i in range(12):
        a = 2 * math.pi * i / 12
        rx, rz = (CH_R - 0.06) * math.cos(a), (CH_R - 0.06) * math.sin(a)
        bx(f"VIM_Door_Rib_{i+1}", 0.075, 0.03, 0.20, rx, -0.665, CH_Z + rz,
           M["steel_painted"], chamber, rot=(0, -a, 0))
        bx(f"VIM_Door_Clamp_{i+1}", 0.09, 0.10, 0.06, rx * 1.02, -0.63, CH_Z + rz * 1.02,
           M["steel_dark"], chamber, rot=(0, -a, 0))
    tor("VIM_Door_OuterRing", CH_R - 0.01, 0.028, 0.0, -0.668, CH_Z, M["steel_polished"], chamber,
        rot=(math.pi / 2, 0, 0), maj=56, minr=8)
    # blue accent ring around the sight glass
    tor("VIM_Sight_AccentRing", 0.295, 0.020, 0.0, -0.678, CH_Z, M["steel_blue"], chamber,
        rot=(math.pi / 2, 0, 0), maj=48, minr=8)
    tor("VIM_Sight_ClampRing", 0.262, 0.026, 0.0, -0.686, CH_Z, M["steel_dark"], chamber,
        rot=(math.pi / 2, 0, 0), maj=48, minr=8)
    cy("VIM_Sight_Glass", 0.238, 0.014, 0.0, -0.728, CH_Z, M["glass_view"], chamber,
       rot=(math.pi / 2, 0, 0), seg=48)
    # shallow lit cavity with the melt pool visible through the sight glass
    cy("VIM_Sight_Cavity", 0.222, 0.020, 0.0, -0.686, CH_Z, M["refractory_dark"], chamber,
       rot=(math.pi / 2, 0, 0), seg=40)
    cy("VIM_Melt_Pool", 0.156, 0.014, 0.0, -0.700, CH_Z, M["molten"], coil, seg=36)
    tor("VIM_Crucible_Rim", 0.174, 0.016, 0.0, -0.702, CH_Z, M["graphite"], coil,
        rot=(math.pi / 2, 0, 0), maj=40, minr=6)
    sphere("VIM_Melt_Glow", 0.060, OX, OY - 0.706, CH_Z, M["warm_glow"], coil,
           seg=20, rings=10, scale=(1.0, 0.15, 1.0))
    # door hinge and swing handle
    bx("VIM_Door_Hinge_Upper", 0.10, 0.14, 0.16, -0.66, -0.58, CH_Z + 0.46, M["steel_dark"], chamber)
    bx("VIM_Door_Hinge_Lower", 0.10, 0.14, 0.16, -0.66, -0.58, CH_Z - 0.46, M["steel_dark"], chamber)
    cy("VIM_Door_Hinge_Pin", 0.022, 1.06, -0.66, -0.52, CH_Z, M["steel_polished"], chamber, seg=14)
    cy("VIM_Door_HandleHub", 0.055, 0.07, 0.44, -0.70, CH_Z, M["steel_dark"], chamber,
       rot=(math.pi / 2, 0, 0), seg=20)
    cyl_between("VIM_Door_HandleArm", (OX + 0.44, OY - 0.74, CH_Z),
                (OX + 0.20, OY - 0.80, CH_Z - 0.10), 0.020, M["chrome"], chamber, seg=12)
    sphere("VIM_Door_HandleKnob", 0.030, OX + 0.19, OY - 0.805, CH_Z - 0.11,
           M["plastic_black"], chamber, seg=14, rings=7)
    # nameplate
    bx("VIM_NamePlate", 0.46, 0.018, 0.13, 0.0, -0.672, CH_Z - 0.29, M["label_white"], chamber)
    text("VIM_NamePlate_Title", "VIM-X500", 0.048, OX, OY - 0.684, CH_Z - 0.272,
         M["label_black"], chamber)
    text("VIM_NamePlate_Sub", "VACUUM  INDUCTION  MELTER", 0.017, OX, OY - 0.684, CH_Z - 0.325,
         M["label_black"], chamber)

    # ------------------------------------------------------ coil / crucible
    # induction coil wrapped around the crucible inside the chamber
    for i in range(6):
        z = CH_Z - 0.22 + i * 0.072
        tor(f"VIM_Coil_Turn_{i+1}", 0.215, 0.016, 0.0, 0.02, z, M["copper_coil"], coil,
            maj=40, minr=6)
    for i in range(3):
        a = 2 * math.pi * i / 3
        cyl(f"VIM_Coil_Stem_{i+1}", 0.012, 0.42, 0.215 * math.cos(a), 0.02 + 0.215 * math.sin(a),
            CH_Z - 0.03, M["copper_coil"], coil, seg=8)
    cy("VIM_Crucible_Body", 0.175, 0.44, 0.0, 0.02, CH_Z - 0.05, M["graphite"], coil, seg=36)
    cy("VIM_Crucible_Top", 0.190, 0.04, 0.0, 0.02, CH_Z + 0.17, M["graphite"], coil, seg=36)
    cy("VIM_Crucible_Melt", 0.150, 0.012, 0.0, 0.02, CH_Z + 0.186, M["molten"], coil, seg=32)
    cy("VIM_Crucible_Pedestal", 0.22, 0.12, 0.0, 0.02, CH_Z - 0.33, M["refractory"], coil, seg=32)
    # coil bus bars leaving the chamber to the power cabinet
    pipe_run("VIM_Coil_Busbar_A",
             [(OX - 0.20, OY + 0.02, CH_Z - 0.24), (OX - 0.36, OY + 0.02, CH_Z - 0.30),
              (OX - 0.52, OY - 0.10, 0.95), (OX - 0.72, OY - 0.10, 0.95)],
             0.020, M["copper_coil"], coil, seg=10)
    pipe_run("VIM_Coil_Busbar_B",
             [(OX - 0.20, OY + 0.02, CH_Z + 0.16), (OX - 0.38, OY + 0.02, CH_Z + 0.22),
              (OX - 0.54, OY - 0.06, 1.12), (OX - 0.72, OY - 0.06, 1.12)],
             0.020, M["copper_coil"], coil, seg=10)

    # ---------------------------------------------------------- charging
    # hopper on top, gate valve and drop pipe into the chamber
    cone("VIM_Hopper", 0.30, 0.10, 0.34, 0.0, 0.02, 2.36, M["steel_brushed"], charge, seg=28)
    cy("VIM_Hopper_Neck", 0.10, 0.14, 0.0, 0.02, 2.13, M["steel_polished"], charge, seg=24)
    bx("VIM_GateValve", 0.26, 0.26, 0.14, 0.0, 0.02, 2.00, M["steel_painted"], charge, bevel=0.006)
    cy("VIM_GateValve_Flange", 0.13, 0.04, 0.0, 0.02, 1.925, M["steel_polished"], charge, seg=24)
    cy("VIM_DropPipe", 0.085, 0.30, 0.0, 0.02, 1.80, M["steel_polished"], charge, seg=24)
    handwheel("VIM_GateValve_Wheel", (OX + 0.26, OY + 0.02, 2.00), 0.10, "X",
              M["steel_dark"], charge, spokes=4, rim_mat=M["paint_blue"])
    # charge chute / feed tray
    bx("VIM_ChargeTray", 0.34, 0.24, 0.03, 0.34, 0.02, 2.52, M["steel_galv"], charge)
    for i in range(5):
        bx(f"VIM_ChargeIngot_{i+1}", 0.05, 0.16, 0.05, 0.22 + i * 0.055, 0.02, 2.56,
           M["steel_polished"], charge)
    # pressure gauge on the top port
    cy("VIM_TopGauge_Stem", 0.020, 0.10, -0.22, 0.02, CH_Z + CH_R + 0.18, M["steel_polished"],
       charge, seg=12)
    cy("VIM_TopGauge_Dial", 0.075, 0.03, -0.22, 0.02, CH_Z + CH_R + 0.25, M["label_white"],
       charge, rot=(0, 0, 0), seg=28)
    tor("VIM_TopGauge_Rim", 0.078, 0.010, -0.22, 0.02, CH_Z + CH_R + 0.265, M["chrome"], charge,
        maj=28, minr=5)
    bx("VIM_TopGauge_Needle", 0.006, 0.055, 0.004, -0.22, 0.045, CH_Z + CH_R + 0.267,
       M["label_black"], charge)

    # ------------------------------------------------------------- vacuum
    # turbo pump under the right side of the chamber
    cy("VIM_Turbo_Body", 0.165, 0.42, 0.62, 0.18, 0.62, M["steel_polished"], vacuum, seg=32)
    for i in range(7):
        tor(f"VIM_Turbo_Fin_{i+1}", 0.175, 0.014, 0.62, 0.18, 0.44 + i * 0.055,
            M["steel_brushed"], vacuum, maj=32, minr=6)
    cy("VIM_Turbo_TopFlange", 0.20, 0.04, 0.62, 0.18, 0.845, M["steel_painted"], vacuum, seg=32)
    cyl_between("VIM_Turbo_Neck", (OX + 0.62, OY + 0.18, 0.86),
                (OX + 0.44, OY + 0.10, CH_Z - 0.30), 0.075, M["steel_polished"], vacuum, seg=20)
    # roughing pump on the floor
    bx("VIM_RoughPump_Base", 0.44, 0.30, 0.12, 0.72, 0.62, 0.24, M["steel_dark"], vacuum, bevel=0.006)
    cy("VIM_RoughPump_Body", 0.13, 0.40, 0.72, 0.62, 0.42, M["paint_blue"], vacuum,
       rot=(0, math.pi / 2, 0), seg=28)
    cy("VIM_RoughPump_Motor", 0.095, 0.20, 0.96, 0.62, 0.42, M["paint_graphite"], vacuum,
       rot=(0, math.pi / 2, 0), seg=24)
    grille("VIM_RoughPump_Grille", 0.22, 0.02, 0.20, OX + 1.07, OY + 0.62, 0.42,
           M["steel_dark"], vacuum, count=5, axis="Z")
    pipe_run("VIM_Foreline",
             [(OX + 0.72, OY + 0.62, 0.55), (OX + 0.72, OY + 0.55, 0.62),
              (OX + 0.62, OY + 0.40, 0.62), (OX + 0.62, OY + 0.18, 0.40)],
             0.030, M["steel_galv"], vacuum, seg=12)
    # vacuum gauge cluster
    for i, (lx, lz) in enumerate(((0.34, 1.86), (0.48, 1.86))):
        cy(f"VIM_VacGauge_{i+1}", 0.048, 0.025, lx, -0.30, lz, M["label_white"], vacuum,
           rot=(math.pi / 2, 0, 0), seg=24)
        tor(f"VIM_VacGauge_Rim_{i+1}", 0.050, 0.008, lx, -0.315, lz, M["chrome"], vacuum,
            rot=(math.pi / 2, 0, 0), maj=24, minr=4)
        bx(f"VIM_VacGauge_Needle_{i+1}", 0.005, 0.004, 0.035, lx, -0.322, lz + 0.012,
           M["label_black"], vacuum)
    # ion gauge tube
    cy("VIM_IonGauge", 0.045, 0.14, -0.30, 0.28, 1.98, M["steel_polished"], vacuum, seg=16)
    cable_run("VIM_IonGauge_Cable",
              [(OX - 0.30, OY + 0.28, 2.05), (OX - 0.42, OY + 0.34, 1.90),
               (OX - 0.56, OY + 0.30, 1.60), (OX - 0.72, OY + 0.10, 1.55)],
              0.010, M["cable_black"], vacuum)

    # ------------------------------------------------------ power / control
    px, py = -1.28, -0.02
    bx("VIM_PowerCabinet", 0.62, 0.46, 1.42, px, py, 0.71, M["paint_navy"], power, bevel=0.008)
    bx("VIM_PowerCabinet_Plinth", 0.66, 0.50, 0.06, px, py, 0.03, M["steel_dark"], power)
    bx("VIM_PowerCabinet_Top", 0.64, 0.48, 0.04, px, py, 1.44, M["steel_dark"], power)
    # front panel inset
    bx("VIM_PowerPanel", 0.54, 0.02, 0.86, px, py - 0.235, 0.94, M["steel_dark"], power)
    # HMI screen
    bx("VIM_HMI_Bezel", 0.26, 0.02, 0.19, px - 0.09, py - 0.248, 1.20, M["steel_painted"], power)
    bx("VIM_HMI_Screen", 0.22, 0.010, 0.15, px - 0.09, py - 0.257, 1.20, M["screen_cyan"], power)
    text("VIM_HMI_Value", "1.4e-4", 0.026, OX + px - 0.09, OY + py - 0.263, 1.21,
         M["label_white"], power)
    text("VIM_HMI_Label", "mbar", 0.014, OX + px - 0.09, OY + py - 0.263, 1.165,
         M["label_white"], power)
    # power dial
    cy("VIM_PowerDial", 0.070, 0.03, px + 0.14, py - 0.252, 1.20, M["label_white"], power,
       rot=(math.pi / 2, 0, 0), seg=28)
    tor("VIM_PowerDial_Rim", 0.072, 0.008, px + 0.14, py - 0.267, 1.20, M["chrome"], power,
        rot=(math.pi / 2, 0, 0), maj=28, minr=4)
    cyl_between("VIM_PowerDial_Needle", (OX + px + 0.14, OY + py - 0.270, 1.20),
                (OX + px + 0.17, OY + py - 0.270, 1.245), 0.004, M["label_black"], power, seg=6)
    text("VIM_PowerDial_Label", "kW", 0.016, OX + px + 0.14, OY + py - 0.272, 1.13,
         M["label_white"], power)
    # indicator lamps
    for i, (mat, lz) in enumerate(((M["led_green"], 1.05), (M["led_amber"], 1.05), (M["led_red"], 1.05))):
        cy(f"VIM_PilotLamp_{i+1}", 0.016, 0.014, px - 0.17 + i * 0.055, py - 0.250, lz,
           mat, power, rot=(math.pi / 2, 0, 0), seg=12)
    # e-stop
    bx("VIM_EStop_Plate", 0.10, 0.02, 0.09, px + 0.17, py - 0.252, 0.98, M["safety_yellow"], power)
    cy("VIM_EStop", 0.038, 0.028, px + 0.17, py - 0.262, 0.98, M["plastic_red"], power,
       rot=(math.pi / 2, 0, 0), seg=20)
    # key switch and labels
    cy("VIM_KeySwitch", 0.022, 0.022, px + 0.17, py - 0.255, 0.88, M["chrome"], power,
       rot=(math.pi / 2, 0, 0), seg=14)
    bx("VIM_Label_Plate", 0.30, 0.012, 0.08, px, py - 0.245, 0.80, M["label_white"], power)
    text("VIM_Label_Text", "INDUCTION  POWER  SUPPLY", 0.016, OX + px, OY + py - 0.253, 0.80,
         M["label_black"], power)
    # side cooling grille
    grille("VIM_PowerCabinet_Grille", 0.02, 0.30, 0.34, OX + px - 0.315, OY + py, 0.55,
           M["steel_dark"], power, count=7, axis="Z")
    # warning label
    bx("VIM_HighVoltage_Label", 0.14, 0.010, 0.14, px - 0.10, py - 0.248, 0.70,
       M["safety_yellow"], power)
    text("VIM_HighVoltage_Symbol", "⚡", 0.075, OX + px - 0.10, OY + py - 0.255, 0.70,
         M["label_black"], power)

    # ------------------------------------------------------------- cooling
    bx("VIM_Chiller_Body", 0.66, 0.58, 0.92, 1.42, 0.72, 0.50, M["paint_gray"], cooling, bevel=0.010)
    bx("VIM_Chiller_Plinth", 0.70, 0.62, 0.05, 1.42, 0.72, 0.025, M["steel_dark"], cooling)
    grille("VIM_Chiller_Grille", 0.44, 0.02, 0.34, OX + 1.42, OY + 0.42, 0.62,
           M["steel_dark"], cooling, count=6, axis="Z")
    bx("VIM_Chiller_Panel", 0.22, 0.02, 0.14, 1.30, 0.43, 0.86, M["steel_dark"], cooling)
    text("VIM_Chiller_Temp", "18.4 °C", 0.024, OX + 1.30, OY + 0.418, 0.86,
         M["led_blue"], cooling)
    cy("VIM_Chiller_Fan", 0.14, 0.03, 1.42, 0.72, 0.97, M["steel_dark"], cooling, seg=28)
    for i in range(5):
        bx(f"VIM_Chiller_FanBlade_{i+1}", 0.24, 0.05, 0.012, 1.42, 0.72, 0.985,
           M["steel_galv"], cooling, rot=(0, 0, 2 * math.pi * i / 5))
    # coolant hoses
    pipe_run("VIM_Coolant_Supply",
             [(OX + 0.44, OY + 0.40, 0.92), (OX + 0.72, OY + 0.46, 0.86),
              (OX + 1.06, OY + 0.50, 0.72), (OX + 1.20, OY + 0.60, 0.72)],
             0.026, M["hose_blue"], cooling, seg=10)
    pipe_run("VIM_Coolant_Return",
             [(OX + 0.44, OY + 0.28, 0.82), (OX + 0.78, OY + 0.32, 0.74),
              (OX + 1.06, OY + 0.44, 0.62), (OX + 1.20, OY + 0.58, 0.62)],
             0.026, M["hose_green"], cooling, seg=10)
    pipe_run("VIM_Chiller_Power",
             [(OX + 1.42, OY + 0.44, 0.30), (OX + 1.42, OY + 0.30, 0.12),
              (OX + 0.90, OY - 0.30, 0.06), (OX - 0.30, OY - 0.30, 0.05)],
             0.020, M["cable_black"], cooling, seg=8)

    # --------------------------------------------------- extraction hood
    cone("VIM_Extraction_Hood", 0.66, 0.30, 0.36, 0.0, 0.02, 3.02, M["hood_steel"], frame,
         seg=32)
    cy("VIM_Extraction_Skirt", 0.665, 0.10, 0.0, 0.02, 2.79, M["hood_steel"], frame, seg=32)
    tor("VIM_Extraction_Hood_Rim", 0.65, 0.024, 0.0, 0.02, 2.84, M["steel_dark"], frame,
        maj=36, minr=6)
    cy("VIM_Extraction_Duct", 0.16, 1.42, 0.0, 0.02, 3.90, M["steel_galv"], frame, seg=28)
    for i in range(3):
        tor(f"VIM_Extraction_Clamp_{i+1}", 0.172, 0.016, 0.0, 0.02, 3.42 + i * 0.42,
            M["steel_dark"], frame, maj=28, minr=6)
    bx("VIM_Extraction_Fan", 0.42, 0.42, 0.30, 0.62, 0.02, 4.05, M["steel_painted"], frame, bevel=0.008)
    grille("VIM_Extraction_Fan_Grille", 0.34, 0.012, 0.24, OX + 0.62, OY + 0.02, 3.90,
           M["steel_dark"], frame, count=5, axis="Z")
    # duct tie-in to the ceiling branch
    pipe_run("VIM_Extraction_TieIn",
             [(OX, OY + 0.02, 4.30), (OX, OY + 0.02, 4.42), (OX, OY + 1.20, 4.42),
              (OX, OY + 1.20, 4.42)],
             0.16, M["steel_galv"], frame, seg=14)

    # ------------------------------------------------------------ mold cart
    cx, cy0 = 0.35, -1.55
    bx("VIM_MoldCart_Top", 0.92, 0.56, 0.05, cx, cy0, 0.72, M["steel_dark"], frame, bevel=0.005)
    for i, (lx, ly) in enumerate(((-0.38, -0.20), (0.38, -0.20), (-0.38, 0.20), (0.38, 0.20))):
        bx(f"VIM_MoldCart_Leg_{i+1}", 0.05, 0.05, 0.68, cx + lx, cy0 + ly, 0.37,
           M["steel_painted"], frame)
        cy(f"VIM_MoldCart_Caster_{i+1}", 0.045, 0.035, cx + lx, cy0 + ly, 0.045,
           M["rubber"], frame, rot=(math.pi / 2, 0, 0), seg=14)
    bx("VIM_MoldCart_Handle", 0.06, 0.50, 0.05, cx - 0.50, cy0, 0.95, M["steel_galv"], frame)
    for s in (-1, 1):
        bx(f"VIM_MoldCart_HandlePost_{'L' if s < 0 else 'R'}", 0.05, 0.05, 0.24,
           cx - 0.50, cy0 + s * 0.22, 0.84, M["steel_galv"], frame)
    # ingot moulds
    for i, (lx, ly) in enumerate(((-0.26, 0.02), (0.0, 0.02), (0.26, 0.02))):
        bx(f"VIM_IngotMold_{i+1}", 0.16, 0.34, 0.30, cx + lx, cy0 + ly, 0.90,
           M["steel_cast"], frame, bevel=0.008)
        bx(f"VIM_IngotMold_Cavity_{i+1}", 0.10, 0.26, 0.02, cx + lx, cy0 + ly, 1.055,
           M["refractory_dark"], frame)
        bx(f"VIM_Ingot_{i+1}", 0.085, 0.24, 0.10, cx + lx, cy0 + ly, 1.01,
           M["hot_billet"], frame, bevel=0.004)
    bx("VIM_MoldCart_Tongs", 0.30, 0.05, 0.02, cx + 0.02, cy0 - 0.24, 0.76,
       M["steel_dark"], frame)

    # ------------------------------------------------------- assembly roots
    r1 = assembly("ASM_VIM_Skid", vim, (OX, OY, 0.0))
    r2 = assembly("ASM_VIM_Chamber", vim, (OX, OY, CH_Z))
    r3 = assembly("ASM_VIM_PowerCabinet", vim, (OX - 1.28, OY - 0.02, 0.0))
    r4 = assembly("ASM_VIM_Chiller", vim, (OX + 1.42, OY + 0.72, 0.0))
    r5 = assembly("ASM_VIM_Charging", vim, (OX, OY + 0.02, 1.95))
    r6 = assembly("ASM_VIM_MoldCart", vim, (OX + 0.35, OY - 1.55, 0.0))
    for col, root in ((frame, r1), (chamber, r2), (power, r3), (cooling, r4),
                      (charge, r5), (coil, r2), (vacuum, r2)):
        parent_all(col, root)
