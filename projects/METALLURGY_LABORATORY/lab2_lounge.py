"""Zone 6 — rest and creativity room behind the glass partition (x 4.6..8.9, y 2.4..5.9).

Warm oak, teal and rust textiles, plants, low pendant light and an idea wall: a calm
counterpoint to the cool industrial laboratory.
"""

import math
from lab_lib import (
    ensure_collection, box, cyl, cone, sphere, torus, text, bolt,
    cyl_between, cable_run, assembly, parent_all,
)

LX, LY = 6.75, 4.15

tor = torus


def _plant(M, col, x, y, z, scale=1.0, name="Plant", leaves=9, pot_r=0.14):
    s = scale
    cyl(f"{name}_Pot", pot_r * s, 0.30 * s, x, y, z + 0.15 * s, M["terracotta"], col, seg=28)
    tor(f"{name}_PotRim", pot_r * s, 0.018 * s, x, y, z + 0.30 * s, M["terracotta"], col,
        maj=28, minr=6)
    cyl(f"{name}_Soil", pot_r * s * 0.92, 0.03 * s, x, y, z + 0.29 * s, M["soil"], col, seg=24)
    # stems
    for i in range(4):
        a = 2 * math.pi * i / 4 + 0.4
        p0 = (x, y, z + 0.30 * s)
        p1 = (x + 0.13 * s * math.cos(a), y + 0.13 * s * math.sin(a), z + (0.85 + 0.12 * i) * s)
        cyl_between(f"{name}_Stem_{i+1}", p0, p1, 0.010 * s, M["plant_dark"], col, seg=8)
    # leaves
    for i in range(leaves):
        a = 2 * math.pi * i / leaves
        r = 0.22 * s
        lz = z + (0.55 + 0.10 * (i % 4)) * s
        sphere(f"{name}_Leaf_{i+1}", 0.13 * s, x + r * math.cos(a), y + r * math.sin(a), lz,
               M["plant_green"] if i % 2 else M["plant_dark"], col,
               seg=14, rings=7, scale=(1.0, 0.45, 0.30))
        cyl_between(f"{name}_LeafStem_{i+1}",
                    (x + 0.05 * s * math.cos(a), y + 0.05 * s * math.sin(a), lz - 0.10 * s),
                    (x + r * math.cos(a), y + r * math.sin(a), lz), 0.006 * s,
                    M["plant_dark"], col, seg=6)


def _armchair(M, col, x, y, facing, fabric, name):
    """facing: +1 looks toward +Y, -1 toward -Y, 2 toward +X, -2 toward -X."""
    rot = {1: 0.0, -1: math.pi, 2: -math.pi / 2, -2: math.pi / 2}[facing]

    def part(sx, sy, sz, dx, dy, dz, mat, bevel=0.0):
        # local coords rotated about Z
        wx = x + dx * math.cos(rot) - dy * math.sin(rot)
        wy = y + dx * math.sin(rot) + dy * math.cos(rot)
        return box(f"{name}_{mat.name}_{abs(dx*1000):.0f}_{abs(dy*1000):.0f}_{abs(dz*1000):.0f}",
                   sx, sy, sz, wx, wy, dz, mat, col, bevel=bevel, rot=(0, 0, rot))

    part(0.72, 0.70, 0.16, 0.0, 0.0, 0.32, M["wood_walnut"], bevel=0.008)
    part(0.66, 0.62, 0.12, 0.0, 0.02, 0.44, fabric, bevel=0.030)
    part(0.66, 0.16, 0.46, 0.0, 0.28, 0.64, fabric, bevel=0.030)
    for s in (-1, 1):
        part(0.12, 0.66, 0.28, s * 0.31, 0.0, 0.46, fabric, bevel=0.025)
    for sx in (-0.28, 0.28):
        for sy in (-0.26, 0.26):
            cyl(f"{name}_Leg_{sx:+.2f}_{sy:+.2f}", 0.020, 0.26,
                x + sx * math.cos(rot) - sy * math.sin(rot),
                y + sx * math.sin(rot) + sy * math.cos(rot), 0.14,
                M["wood_walnut"], col, seg=10, r2=0.014)


def _pendant(M, col, x, y, z_top, drop, name):
    cyl(f"{name}_Cord", 0.006, drop, x, y, z_top - drop / 2, M["cable_black"], col, seg=6)
    cyl(f"{name}_Canopy", 0.045, 0.03, x, y, z_top - 0.015, M["steel_dark"], col, seg=16)
    cone(f"{name}_Shade", 0.115, 0.045, 0.14, x, y, z_top - drop, M["paint_graphite"], col, seg=28)
    cyl(f"{name}_Bulb", 0.035, 0.03, x, y, z_top - drop - 0.075, M["ceiling_light_warm"], col, seg=16)
    tor(f"{name}_ShadeRim", 0.114, 0.008, x, y, z_top - drop - 0.068, M["brass"], col,
        maj=28, minr=4)


def build_lounge(M, lounge):
    shell = ensure_collection("LOUNGE_Shell_Finish", lounge)
    soft = ensure_collection("LOUNGE_Seating", lounge)
    tables = ensure_collection("LOUNGE_Tables_Storage", lounge)
    deco = ensure_collection("LOUNGE_Decor", lounge)
    light = ensure_collection("LOUNGE_Lighting", lounge)

    # ---------------------------------------------------------- floor finish
    box("L_Rug", 3.10, 2.35, 0.012, 6.55, 4.30, 0.014, M["rug_wool"], shell, bevel=0.004)
    box("L_Rug_Border", 3.20, 2.45, 0.006, 6.55, 4.30, 0.008, M["fabric_cream"], shell)
    # timber inlay strip along the glazing
    box("L_TimberInlay_X", 0.10, 3.40, 0.010, 4.72, 4.15, 0.012, M["wood_oak"], shell)
    box("L_TimberInlay_Y", 4.10, 0.10, 0.010, 6.75, 2.52, 0.012, M["wood_oak"], shell)

    # --------------------------------------------------------------- sofa
    sx, sy = 6.60, 5.42
    box("L_Sofa_Plinth", 2.10, 0.86, 0.16, sx, sy, 0.24, M["wood_walnut"], soft, bevel=0.010)
    for i, dx in enumerate((-0.53, 0.53)):
        box(f"L_Sofa_SeatCushion_{i+1}", 1.00, 0.74, 0.15, sx + dx, sy - 0.04, 0.40,
            M["fabric_sofa"], soft, bevel=0.045)
        box(f"L_Sofa_BackCushion_{i+1}", 1.00, 0.20, 0.40, sx + dx, sy + 0.28, 0.63,
            M["fabric_sofa"], soft, bevel=0.055)
    for s in (-1, 1):
        box(f"L_Sofa_Arm_{'L' if s < 0 else 'R'}", 0.16, 0.86, 0.46, sx + s * 1.03, sy, 0.46,
            M["fabric_sofa"], soft, bevel=0.035)
    for i, (dx, dy, mat, ang) in enumerate(((-0.55, 0.02, M["fabric_rust"], 0.12),
                                            (0.50, 0.05, M["fabric_cream"], -0.10))):
        box(f"L_Sofa_ThrowCushion_{i+1}", 0.36, 0.12, 0.36, sx + dx, sy + 0.12, 0.56,
            mat, soft, bevel=0.055, rot=(0, 0, ang))
    for i, (dx, dy) in enumerate(((-0.95, -0.34), (0.95, -0.34), (-0.95, 0.34), (0.95, 0.34))):
        cyl(f"L_Sofa_Leg_{i+1}", 0.022, 0.20, sx + dx, sy + dy, 0.11, M["wood_walnut"], soft,
            seg=10, r2=0.016)

    # ----------------------------------------------------------- armchairs
    _armchair(M, soft, 5.55, 3.98, 1, M["fabric_teal"], "L_Armchair_A")
    _armchair(M, soft, 7.62, 3.98, 1, M["fabric_cream"], "L_Armchair_B")

    # -------------------------------------------------------- coffee table
    tx, ty = 6.58, 4.62
    cyl("L_CoffeeTable_Top", 0.50, 0.045, tx, ty, 0.40, M["wood_oak"], tables, seg=48)
    cyl("L_CoffeeTable_Shelf", 0.42, 0.020, tx, ty, 0.16, M["wood_walnut"], tables, seg=40)
    for i in range(3):
        a = 2 * math.pi * i / 3 + 0.5
        cyl(f"L_CoffeeTable_Leg_{i+1}", 0.018, 0.38, tx + 0.36 * math.cos(a),
            ty + 0.36 * math.sin(a), 0.20, M["steel_dark"], tables, seg=10)
    # books, mug and a small plant
    box("L_Table_BookA", 0.26, 0.19, 0.035, tx - 0.12, ty + 0.04, 0.442, M["paint_teal"], tables,
        bevel=0.003)
    box("L_Table_BookB", 0.23, 0.17, 0.030, tx - 0.11, ty + 0.03, 0.474, M["fabric_rust"], tables,
        bevel=0.003, rot=(0, 0, 0.12))
    cyl("L_Table_Mug", 0.040, 0.085, tx + 0.18, ty - 0.10, 0.465, M["ceramic_mug"], tables, seg=20)
    tor("L_Table_MugHandle", 0.030, 0.008, tx + 0.22, ty - 0.10, 0.465, M["ceramic_mug"], tables,
        rot=(math.pi / 2, 0, 0), maj=16, minr=4)
    _plant(M, tables, tx + 0.20, ty + 0.16, 0.422, scale=0.34, name="L_TablePlant", leaves=7,
           pot_r=0.055)

    # ---------------------------------------------------------- bookshelf
    bx, by = 8.58, 4.15
    # open carcass: sides, top and bottom only, so the shelves and books read
    for s in (-1, 1):
        box(f"L_Shelf_Side_{'Front' if s < 0 else 'Back'}", 0.34, 0.03, 1.92,
            bx, by + s * 0.935, 0.96, M["wood_walnut"], tables, bevel=0.004)
    box("L_Shelf_Top", 0.34, 1.90, 0.03, bx, by, 1.905, M["wood_walnut"], tables, bevel=0.004)
    box("L_Shelf_Bottom", 0.34, 1.90, 0.03, bx, by, 0.015, M["wood_walnut"], tables, bevel=0.004)
    box("L_Shelf_Back", 0.02, 1.84, 1.80, bx + 0.15, by, 0.98, M["wood_oak"], tables)
    for i in range(4):
        z = 0.30 + i * 0.42
        box(f"L_Shelf_Board_{i+1}", 0.32, 1.84, 0.035, bx, by, z, M["wood_oak"], tables, bevel=0.003)
        # books
        n = 9 + i * 2
        for k in range(n):
            bw = 0.035 + 0.010 * ((k + i) % 3)
            mat = (M["paint_teal"], M["fabric_rust"], M["label_white"], M["paint_navy"],
                   M["fabric_cream"], M["safety_yellow"])[(k + i) % 6]
            box(f"L_Shelf_Book_{i+1}_{k+1}", 0.24, bw, 0.26 + 0.02 * (k % 3),
                bx, by - 0.82 + k * 0.075, z + 0.155, mat, tables, bevel=0.002)
    # objects on top
    _plant(M, tables, bx, by - 0.60, 1.93, scale=0.45, name="L_ShelfPlant", leaves=8, pot_r=0.07)
    cyl("L_Shelf_Vase", 0.055, 0.22, bx, by + 0.55, 2.03, M["ceramic"], tables, seg=24, r2=0.035)

    # ------------------------------------------------------------ credenza
    cx, cy = 7.85, 2.63
    box("L_Credenza_Body", 1.30, 0.42, 0.68, cx, cy, 0.42, M["wood_oak"], tables, bevel=0.008)
    box("L_Credenza_Top", 1.34, 0.46, 0.035, cx, cy, 0.775, M["wood_walnut"], tables, bevel=0.004)
    for i in range(2):
        box(f"L_Credenza_Door_{i+1}", 0.60, 0.02, 0.56, cx - 0.32 + i * 0.64, cy - 0.22, 0.42,
            M["wood_oak"], tables, bevel=0.004)
        cyl(f"L_Credenza_Handle_{i+1}", 0.010, 0.10, cx - 0.32 + i * 0.64, cy - 0.235, 0.46,
            M["brass"], tables, rot=(math.pi / 2, 0, 0), seg=8)
    for i, dx in enumerate((-0.48, 0.48)):
        cyl(f"L_Credenza_Leg_{i+1}", 0.018, 0.10, cx + dx, cy, 0.05, M["steel_dark"], tables, seg=8)
    # coffee station
    box("L_CoffeeMachine_Body", 0.26, 0.30, 0.34, cx - 0.34, cy, 0.97, M["paint_graphite"], tables,
        bevel=0.008)
    box("L_CoffeeMachine_Face", 0.20, 0.02, 0.18, cx - 0.34, cy - 0.16, 1.00, M["steel_brushed"], tables)
    cyl("L_CoffeeMachine_Spout", 0.012, 0.05, cx - 0.34, cy - 0.19, 0.93, M["chrome"], tables, seg=10)
    cyl("L_CoffeeMachine_Cup", 0.030, 0.06, cx - 0.34, cy - 0.22, 0.84, M["ceramic_mug"], tables, seg=16)
    cyl("L_Kettle", 0.085, 0.17, cx + 0.18, cy, 0.89, M["steel_brushed"], tables, seg=24)
    tor("L_Kettle_Handle", 0.065, 0.010, cx + 0.18, cy + 0.06, 0.96, M["plastic_black"], tables,
        rot=(math.pi / 2, 0, 0), maj=20, minr=4)
    for i, dx in enumerate((-0.02, 0.10, 0.22)):
        cyl(f"L_Mug_{i+1}", 0.032, 0.075, cx + dx, cy - 0.10, 0.835, M["ceramic_mug"], tables, seg=18)
    # small plant on the credenza
    _plant(M, tables, cx + 0.52, cy + 0.02, 0.795, scale=0.40, name="L_CredenzaPlant", leaves=7,
           pot_r=0.06)

    # ---------------------------------------------------------- writing desk
    dx, dy = 5.02, 4.92
    box("L_Desk_Top", 0.58, 1.14, 0.045, dx, dy, 0.745, M["wood_oak"], tables, bevel=0.005)
    for i, (lx, ly) in enumerate(((-0.24, -0.50), (0.24, -0.50), (-0.24, 0.50), (0.24, 0.50))):
        box(f"L_Desk_Leg_{i+1}", 0.035, 0.035, 0.72, dx + lx, dy + ly, 0.37,
            M["steel_dark"], tables)
    box("L_Desk_Modesty", 0.02, 0.96, 0.30, dx - 0.26, dy, 0.56, M["wood_walnut"], tables)
    # laptop, notebook, pen cup, lamp
    box("L_Desk_LaptopBase", 0.28, 0.20, 0.015, dx, dy + 0.10, 0.777, M["aluminum"], tables, bevel=0.003)
    box("L_Desk_LaptopScreen", 0.28, 0.012, 0.19, dx, dy + 0.21, 0.865, M["aluminum_dark"], tables,
        bevel=0.003, rot=(math.radians(-16), 0, 0))
    box("L_Desk_LaptopDisplay", 0.255, 0.004, 0.165, dx, dy + 0.205, 0.868, M["screen_white"], tables,
        rot=(math.radians(-16), 0, 0))
    box("L_Desk_Notebook", 0.18, 0.24, 0.012, dx + 0.02, dy - 0.28, 0.774, M["paper"], tables, bevel=0.002)
    cyl("L_Desk_PenCup", 0.035, 0.09, dx + 0.19, dy - 0.44, 0.815, M["paint_teal"], tables, seg=18)
    for i in range(3):
        cyl(f"L_Desk_Pen_{i+1}", 0.005, 0.15, dx + 0.19 + 0.008 * (i - 1), dy - 0.44,
            0.87, (M["safety_red"], M["plastic_blue"], M["label_black"])[i], tables, seg=6)
    # desk lamp
    cyl("L_DeskLamp_Base", 0.060, 0.020, dx - 0.14, dy + 0.44, 0.777, M["steel_dark"], tables, seg=20)
    cyl_between("L_DeskLamp_Arm", (dx - 0.14, dy + 0.44, 0.79), (dx - 0.14, dy + 0.30, 1.06),
                0.010, M["steel_dark"], tables, seg=8)
    cone("L_DeskLamp_Shade", 0.075, 0.035, 0.09, dx - 0.14, dy + 0.28, 1.03,
         M["paint_graphite"], tables, rot=(math.radians(150), 0, 0), seg=20)
    cyl("L_DeskLamp_Bulb", 0.028, 0.02, dx - 0.14, dy + 0.26, 1.005, M["ceiling_light_warm"], tables, seg=12)
    # chair
    chx, chy = 5.52, 4.92
    cyl("L_DeskChair_Seat", 0.21, 0.06, chx, chy, 0.46, M["fabric_cream"], tables, seg=28)
    box("L_DeskChair_Back", 0.06, 0.40, 0.36, chx + 0.20, chy, 0.68, M["fabric_cream"], tables,
        bevel=0.020)
    cyl("L_DeskChair_Column", 0.030, 0.36, chx, chy, 0.27, M["steel_galv"], tables, seg=12)
    for i in range(5):
        a = 2 * math.pi * i / 5
        cyl_between(f"L_DeskChair_Leg_{i+1}", (chx, chy, 0.12),
                    (chx + 0.17 * math.cos(a), chy + 0.17 * math.sin(a), 0.06), 0.016,
                    M["steel_dark"], tables, seg=6)
        sphere(f"L_DeskChair_Caster_{i+1}", 0.022,
               chx + 0.17 * math.cos(a), chy + 0.17 * math.sin(a), 0.045,
               M["rubber"], tables, seg=10, rings=5)

    # --------------------------------------------------------- idea / pin wall
    box("L_PinBoard_Frame", 0.04, 1.10, 1.05, 4.70, 4.95, 1.80, M["aluminum"], deco)
    box("L_PinBoard_Cork", 0.025, 1.02, 0.97, 4.685, 4.95, 1.80, M["cork"], deco)
    notes = ((0.32, 0.22, M["paper_yellow"]), (0.24, 0.18, M["paper"]),
             (0.28, 0.20, M["paper_blue"]), (0.20, 0.16, M["paper_yellow"]),
             (0.30, 0.22, M["paper"]), (0.22, 0.16, M["safety_yellow"]))
    for i, (w, h, mat) in enumerate(notes):
        nxp = 4.66 + (i % 3) * 0.02
        box(f"L_PinBoard_Note_{i+1}", 0.006, w, h, nxp, 4.52 + (i % 3) * 0.30,
            2.10 - (i // 3) * 0.34, mat, deco, rot=(0, 0, 0.05 * (i % 2)))
    text("L_PinBoard_Title", "IDEAS  ·  OPEN  QUESTIONS", 0.040, 4.655, 4.95, 2.28,
         M["label_black"], deco, normal=(-1, 0, 0))
    # framed micrograph prints on the rear wall above the sofa
    for i, (x, mat, body) in enumerate(((5.55, M["micrograph"], "MICROSTRUCTURE  ·  Ti-6Al-4V"),
                                        (7.55, M["paint_teal"], "PROCESS  MAP  ·  PHASE  FIELD"))):
        box(f"L_Art_Frame_{i+1}", 0.92, 0.05, 0.66, x, 5.86, 2.28, M["aluminum"], deco)
        box(f"L_Art_Panel_{i+1}", 0.86, 0.02, 0.60, x, 5.835, 2.28, mat, deco)
        text(f"L_Art_Label_{i+1}", body, 0.030, x, 5.825, 2.05, M["label_white"], deco)
    # clock / small shelf clock
    cyl("L_WallClock", 0.14, 0.04, 8.86, 5.30, 2.55, M["wood_walnut"], deco,
        rot=(0, math.pi / 2, 0), seg=28)
    cyl("L_WallClock_Face", 0.12, 0.010, 8.835, 5.30, 2.55, M["paper"], deco,
        rot=(0, math.pi / 2, 0), seg=28)

    # ------------------------------------------------------------- plants
    _plant(M, deco, 4.98, 5.55, 0.0, scale=1.15, name="L_FloorPlantA", leaves=11, pot_r=0.17)
    _plant(M, deco, 8.52, 5.62, 0.0, scale=0.95, name="L_FloorPlantB", leaves=10, pot_r=0.15)

    # ------------------------------------------------------------ lighting
    for i, dx in enumerate((-0.42, 0.0, 0.42)):
        _pendant(M, light, 6.58 + dx, 4.62, 4.58, 1.90, f"L_Pendant_{i+1}")
    # floor lamp
    lx, ly = 8.40, 3.30
    cyl("L_FloorLamp_Base", 0.16, 0.025, lx, ly, 0.013, M["steel_dark"], light, seg=28)
    cyl("L_FloorLamp_Pole", 0.016, 1.42, lx, ly, 0.73, M["steel_dark"], light, seg=12)
    cone("L_FloorLamp_Shade", 0.20, 0.13, 0.26, lx, ly, 1.54, M["fabric_cream"], light, seg=32)
    cyl("L_FloorLamp_Bulb", 0.050, 0.04, lx, ly, 1.46, M["ceiling_light_warm"], light, seg=16)
    tor("L_FloorLamp_Rim", 0.198, 0.008, lx, ly, 1.41, M["brass"], light, maj=32, minr=4)

    # ---------------------------------------------------------- assembly
    r1 = assembly("ASM_ThinkRoom_Seating", lounge, (LX, LY, 0.0))
    r2 = assembly("ASM_ThinkRoom_Tables", lounge, (LX, LY, 0.0))
    r3 = assembly("ASM_ThinkRoom_Decor", lounge, (LX, LY, 0.0))
    r4 = assembly("ASM_ThinkRoom_Lighting", lounge, (LX, LY, 0.0))
    for col, root in ((shell, r1), (soft, r1), (tables, r2), (deco, r3), (light, r4)):
        parent_all(col, root)
