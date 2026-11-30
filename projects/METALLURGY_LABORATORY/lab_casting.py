"""Zone A — induction melting furnace and casting station."""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt, bolt_row,
    handwheel, cyl_between, helix_points, polyline_tube, cable_run, pipe_run,
    grille, assembly, parent_all,
)

OX, OY = -3.8, 2.6


def build_casting(M, casting):
    furnace = ensure_collection("CAST_Furnace", casting)
    platform = ensure_collection("CAST_Platform", casting)
    extraction = ensure_collection("CAST_Extraction", casting)
    safety = ensure_collection("CAST_Safety", casting)
    tools = ensure_collection("CAST_Tools", casting)

    def bx(name, sx, sy, sz, lx, ly, lz, mat, col, bevel=0.0):
        return box(name, sx, sy, sz, OX + lx, OY + ly, lz, mat, col, bevel=bevel)

    def cy(name, r, h, lx, ly, lz, mat, col, rot=(0, 0, 0), seg=24, r2=None):
        return cyl(name, r, h, OX + lx, OY + ly, lz, mat, col, rot=rot, seg=seg, r2=r2)

    # ------------------------------------------------------------ skid frame
    bx("A_Skid_Frame", 2.45, 1.55, 0.16, -0.35, 0.05, 0.10, M["steel_painted"], furnace, bevel=0.008)
    bx("A_Skid_TopPlate", 2.30, 1.42, 0.03, -0.35, 0.05, 0.195, M["steel_galv"], furnace)
    for i, (lx, ly) in enumerate(((-1.45, -0.62), (0.75, -0.62), (-1.45, 0.72), (0.75, 0.72))):
        cy(f"A_Skid_Foot_{i+1}", 0.055, 0.10, lx, ly, 0.07, M["steel_dark"], furnace, seg=16)
        bolt(f"A_Skid_FootBolt_{i+1}", OX + lx, OY + ly, 0.205, M["steel_dark"], furnace,
             r=0.014, h=0.014, axis="Z")
    bx("A_Refractory_HeatMat", 1.35, 1.10, 0.025, -0.72, 0.05, 0.215, M["refractory"], furnace)

    # ------------------------------------------------------------ furnace
    bx("A_Furnace_Plinth", 0.98, 0.98, 0.12, -0.75, 0.05, 0.28, M["steel_dark"], furnace, bevel=0.006)
    cy("A_Furnace_Body", 0.40, 0.94, -0.75, 0.05, 0.80, M["steel_painted"], furnace, seg=40)
    for i, z in enumerate((0.40, 0.58, 0.76, 0.94, 1.12)):
        torus(f"A_Furnace_Band_{i+1}", 0.405, 0.018, OX - 0.75, OY + 0.05, z,
              M["steel_galv"], furnace, maj=40, minr=6)
    # induction coil (one continuous copper helix)
    coil_pts = helix_points((OX - 0.75, OY + 0.05), 0.465, 0.48, 6.0, 0.085, steps=110)
    polyline_tube("A_Induction_Coil", coil_pts, 0.017, M["copper"], furnace, seg=8)
    for i, lx in enumerate((-1.20, -0.30)):
        cy(f"A_Coil_BusBar_{i+1}", 0.022, 0.80, lx, 0.05, 0.82, M["copper"], furnace, seg=10)
    # crucible and glowing melt
    cy("A_Crucible_Body", 0.285, 0.40, -0.75, 0.05, 1.14, M["graphite"], furnace, seg=40)
    cy("A_Crucible_Lip", 0.305, 0.045, -0.75, 0.05, 1.345, M["graphite"], furnace, seg=40)
    cy("A_Molten_Pool", 0.235, 0.012, -0.75, 0.05, 1.325, M["molten"], furnace, seg=40)
    torus("A_Crucible_RefractoryRim", 0.285, 0.028, OX - 0.75, OY + 0.05, 1.345,
          M["refractory"], furnace, maj=40, minr=8)
    bx("A_Pour_Spout", 0.10, 0.24, 0.045, -0.75, -0.20, 1.33, M["graphite"], furnace, bevel=0.006)
    bx("A_Furnace_TopCover_Back", 0.52, 0.22, 0.05, -0.75, 0.26, 1.36, M["refractory"], furnace, bevel=0.006)
    # trunnions and tilting cradle
    for i, lx in enumerate((-1.20, -0.30)):
        bx(f"A_Trunnion_Bracket_{i+1}", 0.10, 0.34, 0.34, lx, 0.05, 0.78, M["steel_dark"], furnace, bevel=0.005)
        cy(f"A_Trunnion_Pin_{i+1}", 0.055, 0.14, lx, 0.05, 0.78, M["steel_polished"], furnace,
           rot=(0, math.pi / 2, 0), seg=20)
    bx("A_Tilt_Cradle", 1.05, 0.72, 0.10, -0.75, 0.05, 0.33, M["steel_painted"], furnace, bevel=0.005)
    # tilt gearbox and handwheel
    bx("A_Tilt_Gearbox", 0.24, 0.26, 0.26, -1.30, 0.05, 0.55, M["steel_painted"], furnace, bevel=0.006)
    cy("A_Tilt_Shaft", 0.035, 0.30, -1.44, 0.05, 0.55, M["steel_polished"], furnace,
       rot=(0, math.pi / 2, 0), seg=14)
    handwheel("A_Tilt_Handwheel", (OX - 1.58, OY + 0.05, 0.55), 0.17, "X",
              M["steel_dark"], furnace, spokes=5, rim_mat=M["steel_painted"])
    # refractory spout lip detail
    bx("A_Spout_Lip", 0.12, 0.05, 0.025, -0.75, -0.33, 1.345, M["refractory"], furnace)

    # ------------------------------------------------------ control cabinet
    bx("A_Control_Cabinet", 0.48, 0.38, 1.15, -1.48, 0.46, 0.72, M["steel_painted"], furnace, bevel=0.008)
    bx("A_Control_Face", 0.42, 0.02, 1.05, -1.48, 0.265, 0.72, M["paint_gray"], furnace)
    bx("A_Temp_Display_Bezel", 0.24, 0.03, 0.14, -1.48, 0.245, 1.12, M["steel_dark"], furnace)
    bx("A_Temp_Display", 0.20, 0.012, 0.10, -1.48, 0.228, 1.12, M["screen_dark"], furnace)
    text("A_Temp_Display_Text", "1250 °C", 0.048, OX - 1.48, OY + 0.219, 1.12,
         M["led_red"], furnace)
    text("A_Temp_Display_Label", "CRUCIBLE", 0.024, OX - 1.48, OY + 0.219, 1.205,
         M["label_white"], furnace)
    # power dial
    cy("A_Power_Dial_Base", 0.062, 0.025, -1.52, 0.248, 0.93, M["steel_dark"], furnace,
       rot=(math.pi / 2, 0, 0), seg=24)
    cy("A_Power_Dial_Knob", 0.045, 0.035, -1.52, 0.232, 0.93, M["plastic_black"], furnace,
       rot=(math.pi / 2, 0, 0), seg=20)
    bx("A_Power_Dial_Marker", 0.008, 0.012, 0.030, -1.52, 0.226, 0.965, M["label_white"], furnace)
    for i, (lx, mat) in enumerate(((-1.60, M["led_green"]), (-1.52, M["led_amber"]), (-1.44, M["led_red"]))):
        cy(f"A_Status_Lamp_{i+1}", 0.014, 0.012, lx, 0.240, 1.00, mat, furnace,
           rot=(math.pi / 2, 0, 0), seg=12)
    for i in range(4):
        cy(f"A_Control_Button_{i+1}", 0.020, 0.018, -1.60 + i * 0.045, 0.240, 0.80,
           M["plastic_black"] if i < 3 else M["plastic_red"], furnace,
           rot=(math.pi / 2, 0, 0), seg=14)
    bx("A_EStop_Plate", 0.12, 0.025, 0.10, -1.34, 0.245, 0.98, M["safety_yellow"], furnace)
    cy("A_EStop_Button", 0.040, 0.035, -1.34, 0.225, 0.98, M["plastic_red"], furnace,
       rot=(math.pi / 2, 0, 0), seg=20)
    cy("A_Analog_Gauge", 0.070, 0.025, -1.62, 0.245, 0.68, M["steel_dark"], furnace,
       rot=(math.pi / 2, 0, 0), seg=24)
    cy("A_Analog_Gauge_Face", 0.058, 0.010, -1.62, 0.228, 0.68, M["label_white"], furnace,
       rot=(math.pi / 2, 0, 0), seg=24)
    bx("A_Analog_Gauge_Needle", 0.005, 0.006, 0.045, -1.62, 0.220, 0.69, M["safety_red"], furnace)
    grille("A_Cabinet_Vent", 0.30, 0.012, 0.14, OX - 1.48, OY + 0.255, 0.34,
           M["steel_dark"], furnace, count=5, axis="Z")
    bx("A_Cabinet_Plinth", 0.52, 0.42, 0.05, -1.48, 0.46, 0.14, M["steel_dark"], furnace)

    # power / cooling cabinet
    bx("A_Power_Cabinet", 0.55, 0.42, 1.25, -1.52, -0.22, 0.76, M["steel_painted"], furnace, bevel=0.008)
    grille("A_Power_Vent", 0.34, 0.02, 0.55, OX - 1.52, OY - 0.435, 0.82,
           M["steel_dark"], furnace, count=8, axis="Z")
    bx("A_Power_CopperBus", 0.05, 0.03, 0.80, -1.30, -0.02, 0.85, M["copper"], furnace)
    bx("A_Power_Breaker", 0.16, 0.02, 0.22, -1.62, -0.44, 1.02, M["steel_dark"], furnace)
    for i in range(3):
        bx(f"A_Power_Breaker_Switch_{i+1}", 0.025, 0.015, 0.06, -1.68 + i * 0.06, -0.455, 1.02,
           M["plastic_black"], furnace)

    # ------------------------------------------------------- casting table
    bx("A_Casting_Table_Top", 1.30, 0.96, 0.09, 0.95, 0.02, 0.72, M["steel_painted"], platform, bevel=0.006)
    bx("A_Casting_Table_Refractory", 1.14, 0.82, 0.025, 0.95, 0.02, 0.777, M["refractory"], platform)
    for i, (lx, ly) in enumerate(((0.40, -0.40), (1.50, -0.40), (0.40, 0.44), (1.50, 0.44))):
        bx(f"A_Casting_Leg_{i+1}", 0.075, 0.075, 0.62, lx, ly, 0.37, M["steel_painted"], platform)
        bx(f"A_Casting_Foot_{i+1}", 0.14, 0.14, 0.025, lx, ly, 0.045, M["steel_dark"], platform)
    bx("A_Casting_CrossBrace_Front", 1.10, 0.04, 0.05, 0.95, -0.40, 0.26, M["steel_painted"], platform)
    bx("A_Casting_CrossBrace_Back", 1.10, 0.04, 0.05, 0.95, 0.44, 0.26, M["steel_painted"], platform)
    # two-part mold flask
    bx("A_Mold_Drag", 0.58, 0.48, 0.17, 0.95, 0.02, 0.865, M["refractory"], platform, bevel=0.008)
    bx("A_Mold_Cope", 0.58, 0.48, 0.17, 0.95, 0.02, 1.035, M["refractory"], platform, bevel=0.008)
    bx("A_Mold_PartingLine", 0.60, 0.50, 0.012, 0.95, 0.02, 0.952, M["steel_dark"], platform)
    for i, (lx, ly) in enumerate(((0.68, -0.20), (1.22, -0.20), (0.68, 0.24), (1.22, 0.24))):
        bx(f"A_Mold_Clamp_{i+1}", 0.035, 0.035, 0.34, lx, ly, 0.97, M["steel_galv"], platform)
        bolt(f"A_Mold_ClampBolt_{i+1}", OX + lx, OY + ly, 1.15, M["steel_dark"], platform,
             r=0.010, h=0.012, axis="Z")
    cy("A_Pouring_Basin", 0.105, 0.11, 0.95, 0.02, 1.18, M["refractory"], platform, seg=28)
    cy("A_Pouring_Basin_Pool", 0.070, 0.008, 0.95, 0.02, 1.235, M["molten"], platform, seg=28)
    bx("A_Mold_Sprue", 0.045, 0.045, 0.06, 0.95, 0.02, 1.16, M["graphite"], platform)
    # ingot molds on the floor
    for i, (lx, ly) in enumerate(((1.65, 0.55), (1.45, 0.62), (1.25, 0.55))):
        bx(f"A_IngotMold_{i+1}", 0.14, 0.30, 0.10, lx, ly, 0.06, M["steel_dark"], platform, bevel=0.005)
        bx(f"A_Ingot_{i+1}", 0.10, 0.25, 0.035, lx, ly, 0.115, M["hot_steel"], platform)

    # --------------------------------------------------------- extraction
    cone("A_Extraction_Hood", 0.58, 0.28, 0.34, OX - 0.75, OY + 0.05, 2.20,
         M["steel_galv"], extraction, seg=40)
    torus("A_Extraction_Hood_Rim", 0.57, 0.022, OX - 0.75, OY + 0.05, 2.04,
          M["steel_galv"], extraction, maj=40, minr=6)
    cy("A_Extraction_Duct_Vertical", 0.16, 1.82, -0.75, 0.05, 3.28, M["steel_galv"], extraction, seg=28)
    for i, z in enumerate((2.55, 3.05, 3.55)):
        torus(f"A_Extraction_Duct_Clamp_{i+1}", 0.17, 0.016, OX - 0.75, OY + 0.05, z,
              M["steel_dark"], extraction, maj=28, minr=6)
    pipe_run("A_Extraction_Duct_Horizontal",
             [(OX - 0.75, OY + 0.05, 3.60), (OX - 0.75, OY + 0.60, 3.60), (OX - 0.75, OY + 1.20, 3.60)],
             0.16, M["steel_galv"], extraction, seg=24)
    bx("A_Extraction_Fan", 0.42, 0.42, 0.30, -0.75, 0.85, 3.60, M["steel_painted"], extraction, bevel=0.008)
    grille("A_Extraction_Fan_Grille", 0.34, 0.012, 0.24, OX - 0.75, OY + 1.065, 3.60,
           M["steel_dark"], extraction, count=5, axis="Z")
    bx("A_Extraction_Control", 0.18, 0.10, 0.22, -1.02, 0.85, 3.30, M["steel_painted"], extraction)
    cy("A_Extraction_Control_Knob", 0.030, 0.02, -1.02, 0.795, 3.30, M["plastic_black"], extraction,
       rot=(math.pi / 2, 0, 0), seg=14)

    # ------------------------------------------------------ cooling circuit
    bx("A_Chiller_Unit", 0.62, 0.52, 0.85, -1.95, 0.72, 0.45, M["paint_gray"], furnace, bevel=0.010)
    grille("A_Chiller_Grille", 0.46, 0.02, 0.40, OX - 1.95, OY + 0.985, 0.55,
           M["steel_dark"], furnace, count=7, axis="Z")
    cy("A_Chiller_Fan", 0.16, 0.02, -1.95, 1.005, 0.55, M["steel_dark"], furnace,
       rot=(math.pi / 2, 0, 0), seg=28)
    cy("A_Chiller_FanHub", 0.04, 0.03, -1.95, 1.015, 0.55, M["steel_galv"], furnace,
       rot=(math.pi / 2, 0, 0), seg=16)
    pipe_run("A_Coolant_Supply",
             [(OX - 1.95, OY + 0.72, 0.80), (OX - 1.95, OY + 0.72, 1.05),
              (OX - 1.25, OY + 0.55, 1.05), (OX - 1.25, OY + 0.20, 0.95),
              (OX - 1.10, OY + 0.05, 0.85)],
             0.026, M["hose_blue"], furnace, seg=10)
    pipe_run("A_Coolant_Return",
             [(OX - 1.95, OY + 0.55, 0.70), (OX - 1.70, OY + 0.40, 0.70),
              (OX - 1.55, OY + 0.05, 0.70), (OX - 1.15, OY + 0.05, 0.60)],
             0.026, M["hose_green"], furnace, seg=10)

    # --------------------------------------------------------- safety rail
    rail_pts = [(-2.00, -1.18), (-0.20, -1.18), (1.55, -1.18)]
    for i, (lx, ly) in enumerate(rail_pts):
        cy(f"A_Safety_Post_{i+1}", 0.045, 1.10, lx, ly, 0.57, M["safety_yellow"], safety, seg=16)
        torus(f"A_Safety_Post_Base_{i+1}", 0.075, 0.018, OX + lx, OY + ly, 0.03,
              M["steel_dark"], safety, maj=16, minr=5)
        cy(f"A_Safety_Post_Cap_{i+1}", 0.050, 0.05, lx, ly, 1.13, M["plastic_black"], safety, seg=16)
    for i in range(2):
        x0 = rail_pts[i][0]
        x1 = rail_pts[i + 1][0]
        for j, z in enumerate((0.60, 1.02)):
            cyl_between(f"A_Safety_Rail_{i+1}{j+1}",
                        (OX + x0, OY - 1.18, z), (OX + x1, OY - 1.18, z),
                        0.030, M["safety_yellow"], safety, seg=12)
    # hazard sign on the rail
    bx("A_Safety_Sign_Back", 0.42, 0.02, 0.26, 0.45, -1.19, 0.86, M["safety_yellow"], safety)
    text("A_Safety_Sign_Text", "HOT  SURFACE", 0.045, OX + 0.45, OY - 1.205, 0.88,
         M["label_black"], safety)
    text("A_Safety_Sign_Sub", "PPE REQUIRED", 0.032, OX + 0.45, OY - 1.205, 0.81,
         M["label_black"], safety)

    # ---------------------------------------------------------- tool rack
    bx("A_ToolRack_Board", 0.06, 0.90, 0.90, -2.05, 0.10, 1.10, M["bench_laminate"], tools, bevel=0.006)
    bx("A_ToolRack_Post_L", 0.07, 0.07, 1.70, -2.05, -0.28, 0.85, M["steel_painted"], tools)
    bx("A_ToolRack_Post_R", 0.07, 0.07, 1.70, -2.05, 0.48, 0.85, M["steel_painted"], tools)
    for i in range(5):
        cy(f"A_ToolRack_Peg_{i+1}", 0.012, 0.10, -2.00, -0.20 + i * 0.15, 1.38,
           M["steel_galv"], tools, rot=(0, math.pi / 2, 0), seg=8)
    # crucible tongs
    for i, off in enumerate((-0.025, 0.025)):
        cyl_between(f"A_CrucibleTongs_Arm_{i+1}",
                    (OX - 2.00, OY - 0.18 + off, 1.42),
                    (OX - 1.78, OY - 0.10 + off, 0.70),
                    0.012, M["steel_dark"], tools, seg=8)
    torus("A_CrucibleTongs_Pivot", 0.030, 0.010, OX - 1.99, OY - 0.18, 1.42,
          M["steel_galv"], tools, rot=(0, math.pi / 2, 0), maj=16, minr=5)
    # ladle
    cy("A_Ladle_Cup", 0.075, 0.10, -1.88, 0.05, 1.22, M["steel_dark"], tools, seg=20)
    cy("A_Ladle_Cup_Inner", 0.060, 0.010, -1.88, 0.05, 1.265, M["graphite"], tools, seg=20)
    cyl_between("A_Ladle_Handle", (OX - 1.88, OY + 0.05, 1.27), (OX - 1.80, OY + 0.32, 1.48),
                0.012, M["steel_dark"], tools, seg=8)
    # skimmer
    cyl_between("A_Skimmer_Handle", (OX - 2.00, OY + 0.28, 1.40), (OX - 1.82, OY + 0.22, 0.92),
                0.010, M["steel_dark"], tools, seg=8)
    cy("A_Skimmer_Disc", 0.055, 0.008, -1.82, 0.22, 0.91, M["steel_galv"], tools, seg=20)
    # heat gloves and a small tray
    bx("A_Glove_Tray", 0.40, 0.28, 0.03, -1.90, -0.42, 0.95, M["steel_galv"], tools)
    for i, off in enumerate((-0.08, 0.08)):
        bx(f"A_HeatGlove_{i+1}", 0.10, 0.22, 0.035, -1.94 + off, -0.42, 0.98,
           M["refractory"], tools, bevel=0.010)

    # -------------------------------------------------------- cable routing
    cable_run("A_Power_Cable",
              [(OX - 1.48, OY + 0.46, 0.14), (OX - 1.48, OY + 0.46, 0.02),
               (OX - 1.20, OY + 0.55, 0.02), (OX - 0.90, OY + 0.62, 0.02),
               (OX - 0.20, OY + 0.62, 0.02), (OX + 0.30, OY + 0.62, 0.02)],
              0.020, M["cable_black"], furnace)
    cable_run("A_Signal_Cable",
              [(OX - 1.48, OY + 0.40, 0.20), (OX - 1.48, OY + 0.40, 0.03),
               (OX - 1.35, OY + 0.60, 0.03), (OX - 1.10, OY + 0.60, 0.03)],
              0.012, M["cable_blue"], furnace)

    # machine identification plate
    bx("A_Machine_Plate", 0.32, 0.015, 0.10, -1.48, 0.247, 0.48, M["label_white"], furnace)
    text("A_Machine_Plate_Text", "INDUCTION  FURNACE", 0.022, OX - 1.48, OY + 0.238, 0.50,
         M["label_black"], furnace)
    text("A_Machine_Plate_Sub", "MODEL  IMF-25  ·  25 kW", 0.016, OX - 1.48, OY + 0.238, 0.455,
         M["label_black"], furnace)

    # assembly roots
    r1 = assembly("ASM_CastingFurnace", casting, (OX - 0.75, OY + 0.05, 0.02))
    r2 = assembly("ASM_CastingPlatform", casting, (OX + 0.95, OY + 0.02, 0.02))
    r3 = assembly("ASM_CastingExtraction", casting, (OX - 0.75, OY + 0.05, 2.0))
    r4 = assembly("ASM_CastingSafety", casting, (OX, OY, 0.02))
    r5 = assembly("ASM_CastingTools", casting, (OX - 1.9, OY + 0.1, 0.02))
    for col, root in ((furnace, r1), (platform, r2), (extraction, r3), (safety, r4), (tools, r5)):
        parent_all(col, root)
