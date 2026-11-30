"""Zone 3 — characterisation: 200 kV TEM, XRD diffractometer, metallographic microscope."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, pipe_run, cable_run, grille, assembly, parent_all,
)

TEM_X, TEM_Y = -1.70, 4.32
XRD_X, XRD_Y = 1.48, 2.88
MIC_X, MIC_Y = 6.15, 1.15


# ---------------------------------------------------------------------------
# TEM
# ---------------------------------------------------------------------------

def build_tem(M, char):
    base = ensure_collection("CHAR_TEM_Base", char)
    column = ensure_collection("CHAR_TEM_Column", char)
    optics = ensure_collection("CHAR_TEM_Optics", char)
    vacuum = ensure_collection("CHAR_TEM_Vacuum", char)
    station = ensure_collection("CHAR_TEM_Station", char)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, TEM_X + lx, TEM_Y + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=28, r2=None):
        return cyl(name, r, h, TEM_X + lx, TEM_Y + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    def tor(name, R, r, lx, ly, lz, mat, col, rot=(0, 0, 0), maj=40, minr=8):
        return torus(name, R, r, TEM_X + lx, TEM_Y + ly, lz, mat, col, rot=rot, maj=maj, minr=minr)

    # ------------------------------------------------------------- plinth
    bx("T_Plinth", 1.62, 1.10, 0.12, 0.0, 0.0, 0.06, M["steel_dark"], base, bevel=0.006)
    for i, (dx, dy) in enumerate(((-0.68, -0.42), (0.68, -0.42), (-0.68, 0.42), (0.68, 0.42))):
        cy(f"T_LevelFoot_{i+1}", 0.045, 0.06, dx, dy, 0.03, M["steel_galv"], base, seg=14)
        cy(f"T_LevelPad_{i+1}", 0.070, 0.014, dx, dy, 0.008, M["rubber"], base, seg=18)

    # ------------------------------------------------------------- cabinet
    bx("T_Cabinet", 1.44, 0.98, 0.90, 0.0, 0.0, 0.57, M["paint_white_lab"], base, bevel=0.010)
    bx("T_Cabinet_Top", 1.48, 1.02, 0.05, 0.0, 0.0, 1.045, M["steel_brushed"], base, bevel=0.005)
    bx("T_Cabinet_Kick", 1.40, 0.94, 0.06, 0.0, 0.0, 0.15, M["steel_dark"], base)
    # front control panel
    bx("T_ControlPanel", 0.54, 0.02, 0.44, -0.36, -0.505, 0.68, M["steel_dark"], base, bevel=0.004)
    bx("T_ControlScreen", 0.30, 0.010, 0.20, -0.36, -0.518, 0.76, M["screen_cyan"], base)
    text("T_ControlTitle", "TEM  200 kV", 0.030, TEM_X - 0.36, TEM_Y - 0.526, 0.795,
         M["label_white"], base)
    text("T_ControlValue", "2.4e-8 mbar", 0.020, TEM_X - 0.36, TEM_Y - 0.526, 0.725,
         M["led_green"], base)
    for i in range(5):
        cy(f"T_ControlKnob_{i+1}", 0.018, 0.018, -0.50 + i * 0.055, -0.515, 0.60,
           M["plastic_black"], base, rot=(math.pi / 2, 0, 0), seg=14)
    for i, mat in enumerate((M["led_green"], M["led_amber"], M["led_red"])):
        cy(f"T_PilotLamp_{i+1}", 0.012, 0.012, -0.20 + i * 0.045, -0.515, 0.82, mat, base,
           rot=(math.pi / 2, 0, 0), seg=10)
    # side vent grilles
    grille("T_Cabinet_Vent_L", 0.02, 0.34, 0.40, TEM_X - 0.725, TEM_Y, 0.60, M["steel_dark"],
           base, count=7, axis="Z")
    grille("T_Cabinet_Vent_R", 0.02, 0.34, 0.40, TEM_X + 0.725, TEM_Y, 0.60, M["steel_dark"],
           base, count=7, axis="Z")
    # nameplate
    bx("T_NamePlate", 0.50, 0.014, 0.12, 0.30, -0.510, 0.86, M["label_white"], base)
    text("T_NamePlate_Title", "TRANSMISSION  ELECTRON  MICROSCOPE", 0.020, TEM_X + 0.30,
         TEM_Y - 0.519, 0.878, M["label_black"], base)
    text("T_NamePlate_Sub", "TYPE  TEM-200  ·  200 kV  ·  LaB6", 0.014, TEM_X + 0.30,
         TEM_Y - 0.519, 0.836, M["label_black"], base)

    # -------------------------------------------------------------- column
    bx("T_Column_BasePlate", 0.54, 0.54, 0.06, 0.0, 0.02, 1.10, M["steel_dark"], column)
    bx("T_Column_TopPlate", 0.50, 0.50, 0.05, 0.0, 0.02, 2.46, M["steel_dark"], column)
    for i, (dx, dy) in enumerate(((-0.20, -0.20), (0.20, -0.20), (-0.20, 0.20), (0.20, 0.20))):
        bx(f"T_Column_Post_{i+1}", 0.045, 0.045, 1.34, dx, 0.02 + dy, 1.78,
           M["steel_polished"], column)
        bx(f"T_Column_PostFoot_{i+1}", 0.07, 0.07, 0.05, dx, 0.02 + dy, 1.135,
           M["steel_dark"], column)
    # glazing on the four sides
    for i, (sx, sy, dx, dy) in enumerate(((0.37, 0.008, 0.0, -0.20), (0.37, 0.008, 0.0, 0.24),
                                          (0.008, 0.37, -0.20, 0.02), (0.008, 0.37, 0.20, 0.02))):
        bx(f"T_Column_Glass_{i+1}", sx, sy, 1.28, dx, dy, 1.78, M["glass"], column)
    # top and bottom collars
    bx("T_Column_CollarLow", 0.44, 0.44, 0.05, 0.0, 0.02, 1.16, M["steel_brushed"], column)
    bx("T_Column_CollarHigh", 0.44, 0.44, 0.05, 0.0, 0.02, 2.40, M["steel_brushed"], column)

    # ---------------------------------------------------------- lens stack
    stack = ((2.30, 0.150, M["copper_coil"], "CONDENSER 1"),
             (2.16, 0.135, M["copper_coil"], "CONDENSER 2"),
             (2.02, 0.090, M["steel_polished"], "APERTURE"),
             (1.70, 0.165, M["copper_coil"], "OBJECTIVE"),
             (1.55, 0.095, M["steel_polished"], "SA APERTURE"),
             (1.42, 0.135, M["copper_coil"], "INTERMEDIATE"),
             (1.28, 0.125, M["copper_coil"], "PROJECTOR"))
    for i, (z, R, mat, label) in enumerate(stack):
        tor(f"T_Lens_{i+1}_Coil", R, 0.024, 0.0, 0.02, z, mat, optics, maj=36, minr=8)
        tor(f"T_Lens_{i+1}_Clamp", R + 0.014, 0.008, 0.0, 0.02, z, M["steel_dark"], optics,
            maj=36, minr=4)
        cy(f"T_Lens_{i+1}_Bore", R * 0.55, 0.055, 0.0, 0.02, z, M["steel_polished"], optics,
           seg=28)
        # small label plate on the front glass
        bx(f"T_Lens_{i+1}_Label", 0.16, 0.008, 0.022, 0.0, -0.215, z, M["label_white"], optics)
        text(f"T_Lens_{i+1}_LabelText", label, 0.009, TEM_X, TEM_Y - 0.220, z,
             M["label_black"], optics)
    # specimen chamber
    bx("T_SpecimenChamber", 0.50, 0.46, 0.22, 0.0, 0.02, 1.86, M["steel_brushed"], column,
       bevel=0.010)
    bx("T_SpecimenChamber_Top", 0.54, 0.50, 0.04, 0.0, 0.02, 1.985, M["steel_painted"], column)
    cy("T_SpecimenPort", 0.075, 0.14, 0.0, -0.26, 1.86, M["steel_polished"], column,
       rot=(math.pi / 2, 0, 0), seg=24)
    cy("T_SpecimenPort_Knob", 0.055, 0.05, 0.0, -0.345, 1.86, M["steel_dark"], column,
       rot=(math.pi / 2, 0, 0), seg=20)
    cyl_between("T_SpecimenRod", (TEM_X, TEM_Y - 0.36, 1.86),
                (TEM_X, TEM_Y - 0.10, 1.86), 0.020, M["chrome"], column, seg=12)
    sphere("T_SpecimenRod_Handle", 0.030, TEM_X, TEM_Y - 0.375, 1.86,
           M["plastic_black"], column, seg=14, rings=7)
    # viewing screen (green phosphor)
    cy("T_ViewingScreen", 0.105, 0.012, 0.0, 0.02, 1.19, M["led_green"], optics, seg=32)
    tor("T_ViewingScreen_Rim", 0.112, 0.010, 0.0, 0.02, 1.19, M["steel_dark"], optics,
        maj=32, minr=4)
    # column accessories: apertures, stigmator, deflector boxes
    for i, z in enumerate((2.09, 1.48, 1.34)):
        bx(f"T_Column_Box_{i+1}", 0.22, 0.10, 0.10, 0.0, -0.24, z, M["steel_dark"], optics,
           bevel=0.004)
        cy(f"T_Column_BoxKnob_{i+1}", 0.022, 0.03, 0.0, -0.30, z, M["chrome"], optics,
           rot=(math.pi / 2, 0, 0), seg=14)

    # ---------------------------------------------------------- electron gun
    cy("T_Gun_Insulator", 0.115, 0.10, 0.0, 0.02, 2.535, M["ceramic"], column, seg=28)
    cy("T_Gun_Body", 0.105, 0.20, 0.0, 0.02, 2.665, M["steel_polished"], column, seg=28)
    cy("T_Gun_Cap", 0.075, 0.10, 0.0, 0.02, 2.80, M["steel_dark"], column, seg=24)
    tor("T_Gun_Ring", 0.115, 0.014, 0.0, 0.02, 2.72, M["copper_coil"], column, maj=28, minr=6)
    for i in range(6):
        a = 2 * math.pi * i / 6
        cy(f"T_Gun_Bolt_{i+1}", 0.010, 0.016, 0.115 * math.cos(a), 0.02 + 0.115 * math.sin(a),
           2.60, M["steel_galv"], column, seg=8)
    # HV cable to the tank
    cable_run("T_HV_Cable",
              [(TEM_X + 0.10, TEM_Y + 0.02, 2.70), (TEM_X + 0.26, TEM_Y + 0.10, 2.60),
               (TEM_X + 0.40, TEM_Y + 0.18, 2.20), (TEM_X + 0.52, TEM_Y + 0.26, 1.30),
               (TEM_X + 0.62, TEM_Y + 0.30, 0.85)],
              0.026, M["cable_black"], column)
    bx("T_HV_Tank", 0.24, 0.20, 0.30, 0.72, 0.30, 0.70, M["paint_graphite"], column, bevel=0.006)
    text("T_HV_TankLabel", "HV", 0.030, TEM_X + 0.72, TEM_Y + 0.195, 0.76, M["safety_yellow"], column)

    # -------------------------------------------------------------- vacuum
    cy("T_TurboPump", 0.105, 0.34, 0.46, 0.06, 1.55, M["steel_polished"], vacuum, seg=28)
    for i in range(6):
        tor(f"T_TurboFin_{i+1}", 0.115, 0.010, 0.46, 0.06, 1.41 + i * 0.05,
            M["steel_brushed"], vacuum, maj=28, minr=5)
    cyl_between("T_TurboNeck", (TEM_X + 0.46, TEM_Y + 0.06, 1.72),
                (TEM_X + 0.24, TEM_Y + 0.06, 1.86), 0.055, M["steel_polished"], vacuum, seg=16)
    bx("T_IonPump", 0.26, 0.22, 0.22, -0.46, 0.10, 0.90, M["paint_graphite"], vacuum, bevel=0.005)
    cyl_between("T_IonPumpLine", (TEM_X - 0.34, TEM_Y + 0.10, 1.01),
                (TEM_X - 0.22, TEM_Y + 0.10, 1.30), 0.030, M["steel_polished"], vacuum, seg=12)
    pipe_run("T_Foreline",
             [(TEM_X + 0.46, TEM_Y + 0.06, 1.38), (TEM_X + 0.58, TEM_Y + 0.16, 1.10),
              (TEM_X + 0.62, TEM_Y + 0.20, 0.35), (TEM_X + 0.40, TEM_Y + 0.34, 0.20)],
             0.022, M["steel_galv"], vacuum, seg=10)

    # ------------------------------------------------------------- monitor
    bx("T_Monitor_ArmBase", 0.14, 0.12, 0.04, 0.86, -0.10, 1.09, M["steel_dark"], station)
    cyl_between("T_Monitor_Arm1", (TEM_X + 0.86, TEM_Y - 0.10, 1.11),
                (TEM_X + 0.86, TEM_Y - 0.16, 1.42), 0.022, M["steel_galv"], station, seg=10)
    cyl_between("T_Monitor_Arm2", (TEM_X + 0.86, TEM_Y - 0.16, 1.42),
                (TEM_X + 0.74, TEM_Y - 0.30, 1.46), 0.020, M["steel_galv"], station, seg=10)
    bx("T_Monitor_Bezel", 0.50, 0.03, 0.32, 0.70, -0.32, 1.46, M["plastic_black"], station,
       bevel=0.006, rot=(0, 0, math.radians(-14)))
    bx("T_Monitor_Screen", 0.46, 0.008, 0.28, 0.70, -0.338, 1.46, M["micrograph"], station,
       rot=(0, 0, math.radians(-14)))
    text("T_Monitor_Overlay", "HREM  ·  800 kX", 0.018, TEM_X + 0.57, TEM_Y - 0.345, 1.575,
         M["label_white"], station, normal=(0, -1, 0))
    text("T_Monitor_Scale", "5 nm", 0.014, TEM_X + 0.84, TEM_Y - 0.345, 1.365,
         M["label_white"], station, normal=(0, -1, 0))

    # chiller at the right of the plinth
    bx("T_Chiller", 0.46, 0.42, 0.52, 1.02, 0.18, 0.38, M["paint_gray"], station, bevel=0.008)
    grille("T_Chiller_Grille", 0.34, 0.02, 0.26, TEM_X + 1.02, TEM_Y - 0.035, 0.44,
           M["steel_dark"], station, count=6, axis="Z")
    pipe_run("T_Chiller_Hose",
             [(TEM_X + 1.02, TEM_Y + 0.30, 0.58), (TEM_X + 0.86, TEM_Y + 0.36, 0.70),
              (TEM_X + 0.62, TEM_Y + 0.34, 0.86), (TEM_X + 0.46, TEM_Y + 0.22, 1.20)],
             0.020, M["hose_blue"], station, seg=8)

    # ------------------------------------------------------ assembly roots
    r1 = assembly("ASM_TEM_Base", char, (TEM_X, TEM_Y, 0.0))
    r2 = assembly("ASM_TEM_Column", char, (TEM_X, TEM_Y, 1.10))
    r3 = assembly("ASM_TEM_Vacuum", char, (TEM_X, TEM_Y, 0.0))
    for col, root in ((base, r1), (column, r2), (optics, r2), (vacuum, r3), (station, r1)):
        parent_all(col, root)


# ---------------------------------------------------------------------------
# XRD
# ---------------------------------------------------------------------------

def build_xrd(M, char):
    base = ensure_collection("CHAR_XRD_Base", char)
    enclosure = ensure_collection("CHAR_XRD_Enclosure", char)
    gonio = ensure_collection("CHAR_XRD_Goniometer", char)
    station = ensure_collection("CHAR_XRD_Station", char)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, XRD_X + lx, XRD_Y + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=28, r2=None):
        return cyl(name, r, h, XRD_X + lx, XRD_Y + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    def tor(name, R, r, lx, ly, lz, mat, col, rot=(0, 0, 0), maj=48, minr=8):
        return torus(name, R, r, XRD_X + lx, XRD_Y + ly, lz, mat, col, rot=rot, maj=maj, minr=minr)

    # ------------------------------------------------------------- plinth
    bx("X_Plinth", 2.04, 1.18, 0.12, 0.0, 0.0, 0.06, M["steel_dark"], base, bevel=0.006)
    for i, (dx, dy) in enumerate(((-0.88, -0.46), (0.88, -0.46), (-0.88, 0.46), (0.88, 0.46))):
        cy(f"X_LevelFoot_{i+1}", 0.045, 0.06, dx, dy, 0.03, M["steel_galv"], base, seg=14)
        cy(f"X_LevelPad_{i+1}", 0.072, 0.014, dx, dy, 0.008, M["rubber"], base, seg=18)

    # ------------------------------------------------------------- cabinet
    bx("X_Cabinet", 1.96, 1.10, 0.88, 0.0, 0.0, 0.56, M["paint_white_lab"], base, bevel=0.012)
    bx("X_Cabinet_Top", 2.00, 1.14, 0.06, 0.0, 0.0, 1.03, M["steel_brushed"], base, bevel=0.006)
    bx("X_Cabinet_Kick", 1.90, 1.04, 0.06, 0.0, 0.0, 0.15, M["steel_dark"], base)
    # left control bay
    bx("X_ControlBay", 0.56, 0.02, 0.62, -0.62, -0.565, 0.60, M["paint_graphite"], base, bevel=0.005)
    bx("X_ControlScreen_Bezel", 0.34, 0.02, 0.24, -0.62, -0.578, 0.74, M["steel_dark"], base)
    bx("X_ControlScreen", 0.30, 0.010, 0.20, -0.62, -0.590, 0.74, M["screen"], base)
    text("X_ControlTitle", "XRD  CONTROL", 0.020, XRD_X - 0.62, XRD_Y - 0.598, 0.80,
         M["label_white"], base)
    text("X_ControlValue", "2θ  10–90°", 0.017, XRD_X - 0.62, XRD_Y - 0.598, 0.735,
         M["led_green"], base)
    for i in range(4):
        cy(f"X_ControlButton_{i+1}", 0.016, 0.016, -0.80 + i * 0.05, -0.585, 0.56,
           M["plastic_black"], base, rot=(math.pi / 2, 0, 0), seg=12)
    cy("X_ControlKey", 0.024, 0.020, -0.44, -0.585, 0.56, M["chrome"], base,
       rot=(math.pi / 2, 0, 0), seg=14)
    text("X_Brand", "XRD-3000", 0.038, XRD_X - 0.62, XRD_Y - 0.598, 0.46,
         M["label_black"], base)
    # right bay: sample changer + vents
    bx("X_SampleDoor", 0.62, 0.02, 0.56, 0.60, -0.565, 0.58, M["paint_white_shadow"], base,
       bevel=0.005)
    cy("X_SampleDoor_Handle", 0.014, 0.16, 0.60, -0.585, 0.60, M["chrome"], base,
       rot=(0, math.pi / 2, 0), seg=10)
    grille("X_Cabinet_Vent", 0.30, 0.02, 0.24, 0.90, -0.560, 0.52, M["steel_dark"], base,
           count=6, axis="Z")

    # ------------------------------------------------------------ enclosure
    # open-front cabinet: panels only, so the goniometer is visible through the glass
    bx("X_Enclosure_Base", 1.86, 1.04, 0.10, 0.0, 0.0, 1.07, M["paint_graphite"], enclosure,
       bevel=0.012)
    bx("X_Enclosure_Left", 0.03, 1.04, 1.06, -0.915, 0.0, 1.60, M["paint_graphite"], enclosure)
    bx("X_Enclosure_Right", 0.03, 1.04, 1.06, 0.915, 0.0, 1.60, M["paint_graphite"], enclosure)
    bx("X_Enclosure_TopBand", 1.86, 1.04, 0.07, 0.0, 0.0, 2.135, M["paint_graphite"], enclosure)
    bx("X_Enclosure_Top", 1.90, 1.08, 0.08, 0.0, 0.0, 2.17, M["paint_white_lab"], enclosure,
       bevel=0.008)
    bx("X_Enclosure_BackPanel", 1.78, 0.03, 0.96, 0.0, 0.50, 1.60, M["paint_white_shadow"], enclosure)
    # ------------------------------------------- front face frame + glazed doors
    # light reveal around the dark chamber so the opening reads on the white cabinet
    bx("X_Reveal_Top", 1.92, 0.06, 0.06, 0.0, -0.545, 2.085, M["paint_white_lab"], enclosure,
       bevel=0.004)
    bx("X_Reveal_Bot", 1.92, 0.06, 0.06, 0.0, -0.545, 1.125, M["paint_white_lab"], enclosure,
       bevel=0.004)
    for s in (-1, 1):
        bx(f"X_Reveal_Side_{'L' if s < 0 else 'R'}", 0.06, 0.06, 0.96, s * 0.95, -0.545,
           1.605, M["paint_white_lab"], enclosure, bevel=0.004)
    # twin doors: anodised stiles and rails with the glazing recessed behind them
    for i, lx in enumerate((-0.475, 0.475)):
        bx(f"X_Door_Frame_{i+1}_Top", 0.90, 0.045, 0.07, lx, -0.552, 2.030,
           M["aluminum_dark"], enclosure, bevel=0.003)
        bx(f"X_Door_Frame_{i+1}_Bot", 0.90, 0.045, 0.07, lx, -0.552, 1.180,
           M["aluminum_dark"], enclosure, bevel=0.003)
        bx(f"X_Door_Frame_{i+1}_L", 0.07, 0.045, 0.86, lx - 0.415, -0.552, 1.605,
           M["aluminum_dark"], enclosure, bevel=0.003)
        bx(f"X_Door_Frame_{i+1}_R", 0.07, 0.045, 0.86, lx + 0.415, -0.552, 1.605,
           M["aluminum_dark"], enclosure, bevel=0.003)
        bx(f"X_Door_Glass_{i+1}", 0.83, 0.010, 0.82, lx, -0.570, 1.605,
           M["glass_display"], enclosure)
        bx(f"X_Door_Handle_{i+1}", 0.022, 0.028, 0.26, lx + (0.365 if i == 0 else -0.365),
           -0.592, 1.560, M["chrome"], enclosure, bevel=0.004)
        bx(f"X_Door_Hinge_{i+1}", 0.032, 0.05, 0.10, lx + (0.445 if i == 0 else -0.445),
           -0.566, 1.960, M["steel_galv"], enclosure)
    bx("X_Door_CenterPost", 0.05, 0.05, 0.92, 0.0, -0.560, 1.605, M["paint_white_lab"],
       enclosure, bevel=0.003)
    # electrostatic discharge / grounding tag on the door rail
    bx("X_Door_Tag", 0.16, 0.010, 0.07, -0.60, -0.586, 1.905, M["safety_yellow"], enclosure)
    # interior liner
    bx("X_Interior_Floor", 1.70, 0.90, 0.04, 0.0, 0.02, 1.11, M["steel_dark"], enclosure)
    bx("X_Interior_Ceiling", 1.70, 0.90, 0.03, 0.0, 0.02, 2.10, M["steel_dark"], enclosure)
    for i, lx in enumerate((-0.86, 0.86)):
        bx(f"X_Interior_Side_{i+1}", 0.03, 0.92, 1.00, lx, 0.02, 1.60, M["steel_dark"], enclosure)

    # ------------------------------------------------------- goniometer ring
    # vertical ring in the XZ plane
    tor("X_Gonio_Ring", 0.44, 0.030, 0.0, 0.06, 1.60, M["steel_polished"], gonio,
        rot=(math.pi / 2, 0, 0), maj=64, minr=10)
    tor("X_Gonio_Ring_Inner", 0.40, 0.012, 0.0, 0.06, 1.60, M["steel_dark"], gonio,
        rot=(math.pi / 2, 0, 0), maj=64, minr=6)
    for i in range(12):
        a = 2 * math.pi * i / 12
        bx(f"X_Gonio_Segment_{i+1}", 0.10, 0.055, 0.045,
           0.44 * math.cos(a), 0.06, 1.60 + 0.44 * math.sin(a), M["steel_brushed"], gonio,
           rot=(0, -a, 0))
    # theta / 2-theta scale arcs
    tor("X_Gonio_ScaleArc", 0.49, 0.008, 0.0, 0.06, 1.60, M["label_white"], gonio,
        rot=(math.pi / 2, 0, 0), maj=64, minr=4)
    # X-ray tube housing at the lower left of the ring
    bx("X_Tube_Housing", 0.26, 0.30, 0.30, -0.40, 0.06, 1.36, M["steel_dark"], gonio, bevel=0.010)
    bx("X_Tube_Housing_Top", 0.22, 0.26, 0.05, -0.40, 0.06, 1.53, M["paint_red"] if "paint_red" in M else M["safety_red"], gonio)
    cy("X_Tube_Collimator", 0.030, 0.16, -0.30, -0.02, 1.42, M["steel_polished"], gonio,
       rot=(math.pi / 2, 0, 0), seg=16)
    cy("X_Tube_Port", 0.045, 0.05, -0.26, -0.12, 1.42, M["brass"], gonio,
       rot=(math.pi / 2, 0, 0), seg=18)
    # sample stage at the ring centre
    bx("X_Sample_Stage", 0.24, 0.22, 0.04, 0.0, 0.06, 1.48, M["steel_brushed"], gonio, bevel=0.004)
    cy("X_Sample_Spindle", 0.030, 0.16, 0.0, 0.06, 1.42, M["chrome"], gonio, seg=16)
    cy("X_Sample_Holder", 0.055, 0.018, 0.0, 0.06, 1.51, M["brass"], gonio, seg=24)
    bx("X_Sample_Specimen", 0.045, 0.045, 0.006, 0.0, 0.06, 1.522, M["steel_polished"], gonio)
    bx("X_Sample_Translation", 0.14, 0.10, 0.30, 0.0, 0.20, 1.36, M["steel_dark"], gonio)
    # detector arm on the right
    bx("X_Detector_Arm", 0.30, 0.10, 0.09, 0.34, 0.06, 1.76, M["steel_polished"], gonio,
       rot=(0, math.radians(-40), 0))
    bx("X_Detector_Head", 0.18, 0.22, 0.20, 0.46, 0.06, 1.88, M["steel_dark"], gonio, bevel=0.006)
    cy("X_Detector_Nose", 0.040, 0.12, 0.38, 0.06, 1.80, M["steel_polished"], gonio,
       rot=(0, math.radians(50), 0), seg=16)
    cable_run("X_Detector_Cable",
              [(XRD_X + 0.46, XRD_Y + 0.18, 1.86), (XRD_X + 0.60, XRD_Y + 0.30, 1.70),
               (XRD_X + 0.66, XRD_Y + 0.36, 1.30), (XRD_X + 0.66, XRD_Y + 0.36, 1.12)],
              0.014, M["cable_black"], gonio)
    # interior light
    bx("X_Interior_Light", 0.30, 0.06, 0.02, 0.0, 0.30, 2.07, M["led_white"], gonio)

    # --------------------------------------------------- warning + display
    bx("X_Warning_Label", 0.30, 0.010, 0.16, -0.72, -0.566, 1.95, M["safety_yellow"], enclosure)
    text("X_Warning_Text", "X-RAYS", 0.036, XRD_X - 0.72, XRD_Y - 0.573, 1.97,
         M["label_black"], enclosure)
    text("X_Warning_Sub", "DO NOT OPEN", 0.013, XRD_X - 0.72, XRD_Y - 0.573, 1.925,
         M["label_black"], enclosure)
    bx("X_Beacon_Base", 0.12, 0.12, 0.05, 0.72, -0.20, 2.23, M["steel_dark"], enclosure)
    cyl("X_Beacon", 0.050, 0.09, XRD_X + 0.72, XRD_Y - 0.20, 2.30, M["led_red"], enclosure, seg=20)
    # nameplate
    bx("X_NamePlate", 0.62, 0.014, 0.14, 0.30, -0.566, 0.90, M["label_white"], base)
    text("X_NamePlate_Title", "X-RAY  DIFFRACTOMETER", 0.026, XRD_X + 0.30, XRD_Y - 0.574, 0.918,
         M["label_black"], base)
    text("X_NamePlate_Sub", "θ/2θ  ·  Cu Kα  ·  3 kW", 0.017, XRD_X + 0.30, XRD_Y - 0.574, 0.876,
         M["label_black"], base)
    # top vent
    cy("X_Vent", 0.07, 0.18, 0.72, 0.30, 2.30, M["steel_galv"], enclosure, seg=18)
    tor("X_Vent_Ring", 0.078, 0.010, 0.72, 0.30, 2.39, M["steel_dark"], enclosure,
        maj=20, minr=4)

    # --------------------------------------------------------- assembly
    r1 = assembly("ASM_XRD_Cabinet", char, (XRD_X, XRD_Y, 0.0))
    r2 = assembly("ASM_XRD_Goniometer", char, (XRD_X, XRD_Y, 1.10))
    for col, root in ((base, r1), (enclosure, r1), (gonio, r2), (station, r1)):
        parent_all(col, root)


# ---------------------------------------------------------------------------
# Metallographic microscope island
# ---------------------------------------------------------------------------

def build_metallography(M, char):
    bench = ensure_collection("CHAR_Micro_Bench", char)
    scope = ensure_collection("CHAR_Micro_Scope", char)
    station = ensure_collection("CHAR_Micro_Station", char)

    TOP_Z = 0.90
    MX, MY = -0.42, 0.02

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        return box(name, sx, sy, sz, MIC_X + lx, MIC_Y + ly, lz, mat, col, bevel=bevel, rot=rot)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=24, r2=None):
        return cyl(name, r, h, MIC_X + lx, MIC_Y + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    def tor(name, R, r, lx, ly, lz, mat, col, rot=(0, 0, 0), maj=32, minr=8):
        return torus(name, R, r, MIC_X + lx, MIC_Y + ly, lz, mat, col, rot=rot, maj=maj, minr=minr)

    # bench
    bx("C_Bench_Top", 2.30, 0.92, 0.06, 0.0, 0.0, TOP_Z - 0.03, M["worktop"], bench, bevel=0.008)
    bx("C_Bench_BackRail", 2.30, 0.05, 0.10, 0.0, 0.455, TOP_Z + 0.02, M["steel_galv"], bench)
    for i, (lx, ly) in enumerate(((-1.08, -0.38), (1.08, -0.38), (-1.08, 0.38), (1.08, 0.38))):
        bx(f"C_Bench_Leg_{i+1}", 0.065, 0.065, 0.84, lx, ly, 0.44, M["steel_painted"], bench)
        bx(f"C_Bench_Foot_{i+1}", 0.13, 0.13, 0.025, lx, ly, 0.045, M["steel_dark"], bench)
    bx("C_Bench_Stretcher_F", 2.10, 0.04, 0.05, 0.0, -0.38, 0.18, M["steel_painted"], bench)
    bx("C_Bench_Stretcher_B", 2.10, 0.04, 0.05, 0.0, 0.38, 0.18, M["steel_painted"], bench)
    for s, lx in (("L", -0.78), ("R", 0.78)):
        bx(f"C_Bench_Cabinet_{s}", 0.56, 0.76, 0.72, lx, 0.0, 0.47, M["paint_gray"], bench,
           bevel=0.006)
        for i in range(3):
            bx(f"C_Bench_Drawer_{s}{i+1}", 0.50, 0.02, 0.19, lx, -0.385, 0.72 - i * 0.22,
               M["paint_cream"], bench, bevel=0.004)
            cy(f"C_Bench_DrawerHandle_{s}{i+1}", 0.012, 0.16, lx, -0.402, 0.72 - i * 0.22,
               M["steel_galv"], bench, rot=(0, math.pi / 2, 0), seg=10)
    bx("C_Bench_PowerStrip", 0.56, 0.06, 0.045, 0.10, 0.42, TOP_Z + 0.02, M["plastic_white"], bench)
    for i in range(4):
        bx(f"C_Bench_PowerSocket_{i+1}", 0.055, 0.02, 0.028, -0.10 + i * 0.13, 0.385,
           TOP_Z + 0.02, M["plastic_black"], bench)

    # microscope
    mz = TOP_Z
    bx("C_Scope_Base", 0.38, 0.32, 0.080, MX, MY, mz + 0.040, M["aluminum_dark"], scope, bevel=0.012)
    bx("C_Scope_Base_Inset", 0.32, 0.26, 0.020, MX, MY, mz + 0.084, M["steel_dark"], scope, bevel=0.006)
    for i, (dx, dy) in enumerate(((-0.15, -0.12), (0.15, -0.12), (-0.15, 0.12), (0.15, 0.12))):
        cy(f"C_Scope_Foot_{i+1}", 0.020, 0.012, MX + dx, MY + dy, mz + 0.006, M["rubber"], scope, seg=14)
    bx("C_Scope_Column", 0.110, 0.100, 0.48, MX, MY + 0.110, mz + 0.31, M["aluminum_dark"], scope, bevel=0.010)
    bx("C_Scope_Dovetail", 0.130, 0.035, 0.42, MX, MY + 0.058, mz + 0.31, M["steel_polished"], scope)
    bx("C_Scope_ColumnCap", 0.125, 0.115, 0.035, MX, MY + 0.110, mz + 0.565, M["aluminum_dark"], scope, bevel=0.005)
    bx("C_Scope_Arm", 0.135, 0.21, 0.095, MX, MY + 0.015, mz + 0.585, M["aluminum_dark"], scope, bevel=0.008)
    bx("C_Scope_Head", 0.21, 0.18, 0.16, MX, MY - 0.038, mz + 0.605, M["aluminum_dark"], scope, bevel=0.010)
    bx("C_Scope_Head_Face", 0.17, 0.02, 0.11, MX, MY - 0.132, mz + 0.605, M["steel_dark"], scope)
    ang = math.radians(20)
    for i, dx in enumerate((-0.050, 0.050)):
        cy(f"C_Scope_EyepieceTube_{i+1}", 0.029, 0.135, MX + dx, MY - 0.090, mz + 0.695,
           M["aluminum_dark"], scope, rot=(ang, 0, 0), seg=20)
        cy(f"C_Scope_EyepieceRing_{i+1}", 0.034, 0.025, MX + dx, MY - 0.113, mz + 0.742,
           M["rubber"], scope, rot=(ang, 0, 0), seg=20)
        tor(f"C_Scope_Eyecup_{i+1}", 0.035, 0.008, MX + dx, MY - 0.116, mz + 0.755,
            M["rubber"], scope, rot=(ang, 0, 0), maj=20, minr=5)
        tor(f"C_Scope_DiopterRing_{i+1}", 0.031, 0.006, MX + dx, MY - 0.102, mz + 0.716,
            M["chrome"], scope, rot=(ang, 0, 0), maj=20, minr=4)
    cy("C_Scope_Turret", 0.080, 0.055, MX, MY - 0.038, mz + 0.515, M["steel_dark"], scope, seg=28)
    cy("C_Scope_Turret_Ring", 0.088, 0.012, MX, MY - 0.038, mz + 0.542, M["chrome"], scope, seg=28)
    objectives = (("5x", 0.030, 0.075, M["safety_yellow"]),
                  ("10x", 0.028, 0.090, M["band_green"]),
                  ("20x", 0.026, 0.105, M["band_amber"]),
                  ("50x", 0.024, 0.125, M["band_red"]))
    for i, (label, r, length, band) in enumerate(objectives):
        a = 2 * math.pi * i / 4
        ox, oy = MX + 0.044 * math.cos(a), MY - 0.038 + 0.044 * math.sin(a)
        cy(f"C_Scope_Objective_{label}", r, length, ox, oy, mz + 0.515 - length / 2,
           M["aluminum"], scope, seg=18)
        tor(f"C_Scope_Objective_Band_{label}", r * 0.98, 0.006, ox, oy,
            mz + 0.515 - length + 0.018, band, scope, maj=18, minr=4)
        cy(f"C_Scope_Objective_Lens_{label}", r * 0.55, 0.006, ox, oy,
           mz + 0.515 - length - 0.002, M["glass"], scope, seg=14)
    bx("C_Scope_Stage", 0.25, 0.20, 0.020, MX, MY - 0.038, mz + 0.385, M["steel_brushed"], scope, bevel=0.004)
    bx("C_Scope_Stage_Insert", 0.10, 0.09, 0.008, MX, MY - 0.038, mz + 0.397, M["steel_dark"], scope)
    bx("C_Scope_Stage_Clip", 0.035, 0.065, 0.010, MX - 0.078, MY - 0.052, mz + 0.402, M["chrome"], scope)
    cy("C_Scope_Specimen_Mount", 0.032, 0.014, MX, MY - 0.038, mz + 0.402, M["brass"], scope, seg=24)
    cy("C_Scope_Specimen", 0.020, 0.008, MX, MY - 0.038, mz + 0.410, M["graphite"], scope, seg=20)
    cy("C_Scope_XY_Knob_Coarse", 0.040, 0.030, MX + 0.150, MY - 0.078, mz + 0.365,
       M["aluminum_dark"], scope, rot=(0, math.pi / 2, 0), seg=20)
    cy("C_Scope_XY_Knob_Fine", 0.028, 0.040, MX + 0.182, MY - 0.078, mz + 0.365,
       M["chrome"], scope, rot=(0, math.pi / 2, 0), seg=20)
    for s in (-1, 1):
        cy(f"C_Scope_CoarseKnob_{'L' if s < 0 else 'R'}", 0.054, 0.040,
           MX + s * 0.098, MY + 0.110, mz + 0.255, M["aluminum_dark"], scope,
           rot=(0, math.pi / 2, 0), seg=24)
        cy(f"C_Scope_FineKnob_{'L' if s < 0 else 'R'}", 0.033, 0.050,
           MX + s * 0.120, MY + 0.110, mz + 0.255, M["chrome"], scope,
           rot=(0, math.pi / 2, 0), seg=20)
    cy("C_Scope_LampHouse", 0.046, 0.13, MX, MY + 0.078, mz + 0.630, M["steel_dark"], scope,
       rot=(math.pi / 2, 0, 0), seg=24)
    cy("C_Scope_LampLens", 0.030, 0.020, MX, MY + 0.005, mz + 0.630, M["glass"], scope,
       rot=(math.pi / 2, 0, 0), seg=20)
    bx("C_Scope_BeamSplitter", 0.07, 0.07, 0.045, MX, MY + 0.005, mz + 0.580, M["steel_dark"], scope)
    bx("C_Scope_CameraBody", 0.10, 0.09, 0.08, MX, MY + 0.140, mz + 0.710, M["plastic_black"], scope, bevel=0.006)
    cy("C_Scope_CameraLens", 0.030, 0.06, MX, MY + 0.140, mz + 0.755, M["aluminum_dark"], scope, seg=20)

    # monitor + keyboard
    mon_x, mon_y = 0.62, 0.02
    bx("C_Monitor_StandBase", 0.26, 0.18, 0.018, mon_x, mon_y, mz + 0.009, M["steel_dark"], station, bevel=0.005)
    bx("C_Monitor_Column", 0.05, 0.05, 0.18, mon_x, mon_y + 0.02, mz + 0.11, M["steel_dark"], station)
    bx("C_Monitor_Arm", 0.20, 0.05, 0.04, mon_x, mon_y - 0.04, mz + 0.19, M["steel_dark"], station)
    ang2 = math.radians(-10)
    bx("C_Monitor_Bezel", 0.64, 0.035, 0.40, mon_x, mon_y - 0.10, mz + 0.33, M["plastic_black"], station,
       bevel=0.008, rot=(0, 0, ang2))
    bx("C_Monitor_Screen", 0.60, 0.008, 0.355, mon_x, mon_y - 0.122, mz + 0.33, M["micrograph"], station,
       rot=(0, 0, ang2))
    text("C_Monitor_Overlay", "LIVE  ·  500×", 0.026, MIC_X + mon_x - 0.22, MIC_Y + mon_y - 0.130,
         mz + 0.470, M["label_white"], station, normal=(0, -1, 0))
    text("C_Monitor_Scale", "50 µm", 0.018, MIC_X + mon_x + 0.20, MIC_Y + mon_y - 0.130,
         mz + 0.190, M["label_white"], station, normal=(0, -1, 0))
    bx("C_Keyboard", 0.42, 0.14, 0.018, mon_x - 0.02, mon_y - 0.30, mz + 0.012, M["plastic_black"], station, bevel=0.004)
    for r in range(3):
        for c in range(10):
            bx(f"C_Keyboard_Key_{r+1}{c+1}", 0.030, 0.028, 0.006,
               mon_x - 0.02 - 0.172 + c * 0.037, mon_y - 0.30 - 0.045 + r * 0.040,
               mz + 0.024, M["plastic_white"], station)
    sphere("C_Mouse", 0.035, MIC_X + mon_x + 0.28, MIC_Y + mon_y - 0.30, mz + 0.030,
           M["plastic_black"], station, seg=16, rings=8, scale=(1.0, 1.5, 0.55))

    # bench accessories
    bx("C_Specimen_Tray", 0.34, 0.24, 0.025, -0.02, 0.26, mz + 0.012, M["steel_galv"], station, bevel=0.004)
    for i, (dx, dy) in enumerate(((-0.10, -0.05), (0.0, -0.05), (0.10, -0.05), (-0.05, 0.06), (0.05, 0.06))):
        cy(f"C_Specimen_Mount_{i+1}", 0.028, 0.014, -0.02 + dx, 0.26 + dy, mz + 0.032,
           M["brass"], station, seg=20)
        cy(f"C_Specimen_Sample_{i+1}", 0.018, 0.008, -0.02 + dx, 0.26 + dy, mz + 0.040,
           M["graphite"], station, seg=16)
    cy("C_ImmersionOil_Bottle", 0.022, 0.070, 0.18, 0.30, mz + 0.035, M["glass_green"], station, seg=18)
    cy("C_ImmersionOil_Cap", 0.018, 0.020, 0.18, 0.30, mz + 0.080, M["plastic_black"], station, seg=16)
    bx("C_Notebook", 0.22, 0.15, 0.012, 0.28, 0.28, mz + 0.006, M["paint_blue"], station, bevel=0.003)
    bx("C_Notebook_Pages", 0.20, 0.14, 0.006, 0.28, 0.28, mz + 0.014, M["label_white"], station)
    bx("C_TaskLight_Base", 0.10, 0.10, 0.025, -0.90, 0.30, mz + 0.012, M["steel_dark"], station)
    p0 = (MIC_X - 0.90, MIC_Y + 0.30, mz + 0.03)
    p1 = (MIC_X - 0.90, MIC_Y + 0.30, mz + 0.42)
    p2 = (MIC_X - 0.76, MIC_Y + 0.10, mz + 0.60)
    cyl_between("C_TaskLight_Arm1", p0, p1, 0.012, M["steel_galv"], station, seg=10)
    cyl_between("C_TaskLight_Arm2", p1, p2, 0.012, M["steel_galv"], station, seg=10)
    sphere("C_TaskLight_Joint", 0.020, p1[0], p1[1], p1[2], M["steel_dark"], station, seg=12, rings=6)
    cone("C_TaskLight_Shade", 0.075, 0.035, 0.10, p2[0], p2[1], p2[2] - 0.04,
         M["steel_galv"], station, rot=(math.radians(160), 0, 0), seg=24)

    # bench plate
    bx("C_Bench_Plate", 0.46, 0.015, 0.10, 0.0, -0.465, 0.80, M["label_white"], bench)
    text("C_Bench_Plate_Title", "METALLOGRAPHIC  MICROSCOPE", 0.023, MIC_X, MIC_Y - 0.475, 0.815,
         M["label_black"], bench)
    text("C_Bench_Plate_Sub", "REFLECTED LIGHT  ·  INSPECTION  STATION", 0.015, MIC_X, MIC_Y - 0.475,
         0.778, M["label_black"], bench)

    # stool
    sx, sy = 0.20, -0.86
    cy("C_Stool_Seat", 0.20, 0.06, sx, sy, 0.64, M["plastic_black"], bench, seg=28)
    cy("C_Stool_Column", 0.035, 0.42, sx, sy, 0.40, M["steel_galv"], bench, seg=16)
    for i in range(5):
        a = 2 * math.pi * i / 5
        p = (MIC_X + sx + 0.18 * math.cos(a), MIC_Y + sy + 0.18 * math.sin(a), 0.12)
        cyl_between(f"C_Stool_Leg_{i+1}", (MIC_X + sx, MIC_Y + sy, 0.18), p, 0.020,
                    M["steel_dark"], bench, seg=8)
        sphere(f"C_Stool_Caster_{i+1}", 0.025, p[0], p[1], 0.055, M["rubber"], bench, seg=12, rings=6)

    r1 = assembly("ASM_MetallographyBench", char, (MIC_X, MIC_Y, 0.0))
    r2 = assembly("ASM_MetallurgicalMicroscope", char, (MIC_X + MX, MIC_Y + MY, TOP_Z))
    r3 = assembly("ASM_MicroscopeWorkstation", char, (MIC_X + mon_x, MIC_Y + mon_y, TOP_Z))
    for col, root in ((bench, r1), (scope, r2), (station, r3)):
        parent_all(col, root)


def build_characterization(M, char):
    build_tem(M, char)
    build_xrd(M, char)
    build_metallography(M, char)
