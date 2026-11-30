"""Extended material library for the v2 metallurgy laboratory.

Builds on the v1 palette (lab_materials) and adds the finishes required by the
vacuum induction melter, hot rolling line, TEM, XRD, coater and the rest room.
"""

from lab_materials import build_materials as _base, make_mat, make_micrograph_mat
import bpy


def _make_micrograph_v2():
    """Etched grain-boundary micrograph: grey grains, thin dark boundaries."""
    mat = bpy.data.materials.new("MAT_Micrograph_V2")
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")

    # primary grain network - thin dark boundaries on a mid grey base
    vor = nodes.new("ShaderNodeTexVoronoi")
    vor.location = (-980, 260)
    vor.inputs["Scale"].default_value = 18.0
    vor.feature = "DISTANCE_TO_EDGE"

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.location = (-760, 260)
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.030, 0.030, 0.028, 1.0)
    ramp.color_ramp.elements[1].position = 0.055
    ramp.color_ramp.elements[1].color = (0.46, 0.45, 0.405, 1.0)
    links.new(vor.outputs["Distance"], ramp.inputs["Fac"])

    # per-grain brightness variation so the grains do not read as one flat tone
    grain = nodes.new("ShaderNodeTexVoronoi")
    grain.location = (-980, 0)
    grain.inputs["Scale"].default_value = 18.0
    grain.feature = "F1"

    desat = nodes.new("ShaderNodeHueSaturation")
    desat.location = (-760, 0)
    desat.inputs["Saturation"].default_value = 0.10
    desat.inputs["Value"].default_value = 1.35
    links.new(grain.outputs["Color"], desat.inputs["Color"])

    tone = nodes.new("ShaderNodeMixRGB")
    tone.location = (-520, 140)
    tone.blend_type = "MULTIPLY"
    tone.inputs["Fac"].default_value = 0.22
    links.new(ramp.outputs["Color"], tone.inputs["Color1"])
    links.new(desat.outputs["Color"], tone.inputs["Color2"])

    # fine second-phase speckle
    noise = nodes.new("ShaderNodeTexNoise")
    noise.location = (-760, -220)
    noise.inputs["Scale"].default_value = 48.0
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = 0.55

    spec = nodes.new("ShaderNodeMixRGB")
    spec.location = (-300, 60)
    spec.blend_type = "MULTIPLY"
    spec.inputs["Fac"].default_value = 0.12
    links.new(tone.outputs["Color"], spec.inputs["Color1"])
    links.new(noise.outputs["Color"], spec.inputs["Color2"])

    links.new(spec.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(spec.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Roughness"].default_value = 0.50
    bsdf.inputs["Emission Strength"].default_value = 0.45
    return mat


def build_materials():
    M = _base()

    # ---------------------------------------------------------- machine paint
    M["paint_white_lab"] = make_mat("MAT_Paint_White_Lab", (0.70, 0.70, 0.67), 0.05, 0.36)
    M["paint_white_shadow"] = make_mat("MAT_Paint_White_Shadow", (0.55, 0.55, 0.52), 0.05, 0.44)
    M["paint_teal"] = make_mat("MAT_Paint_Teal", (0.04, 0.20, 0.22), 0.10, 0.38)
    M["paint_navy"] = make_mat("MAT_Paint_Navy", (0.035, 0.07, 0.15), 0.15, 0.36)
    M["paint_graphite"] = make_mat("MAT_Paint_Graphite", (0.09, 0.10, 0.115), 0.30, 0.40)
    M["steel_blue"] = make_mat("MAT_Steel_Blue", (0.05, 0.12, 0.24), 0.65, 0.28)
    M["steel_cast"] = make_mat("MAT_Steel_Cast", (0.20, 0.20, 0.21), 0.90, 0.58)
    M["hood_steel"] = make_mat("MAT_Hood_Steel", (0.28, 0.29, 0.30), 0.60, 0.64)
    M["copper_coil"] = make_mat("MAT_Copper_Coil", (0.52, 0.21, 0.09), 1.0, 0.34)
    M["brass_dark"] = make_mat("MAT_Brass_Dark", (0.42, 0.31, 0.12), 1.0, 0.42)
    M["insulation"] = make_mat("MAT_Ceramic_Insulation", (0.60, 0.58, 0.52), 0.0, 0.95)
    M["refractory_dark"] = make_mat("MAT_Refractory_Dark", (0.22, 0.20, 0.18), 0.0, 0.92)

    # --------------------------------------------------------------- glasses
    M["glass_smoke"] = make_mat("MAT_Glass_Smoke", (0.10, 0.11, 0.12), 0.0, 0.08,
                                transmission=0.55, ior=1.5)
    M["glass_blue"] = make_mat("MAT_Glass_Blue", (0.20, 0.36, 0.55), 0.0, 0.05,
                               transmission=0.80, ior=1.52)
    M["glass_view"] = make_mat("MAT_Glass_Viewport_V2", (0.03, 0.028, 0.025), 0.0, 0.03,
                               transmission=0.95, ior=1.05)
    M["glass_display"] = make_mat("MAT_Glass_Display", (0.88, 0.92, 0.93), 0.0, 0.015,
                                  transmission=0.94, ior=1.45)

    # ------------------------------------------------------------- emissives
    M["led_blue"] = make_mat("MAT_LED_Blue", (0.01, 0.03, 0.08), 0.0, 0.3,
                             emission=(0.16, 0.42, 1.0), emit_strength=7.0)
    M["led_white"] = make_mat("MAT_LED_White", (0.05, 0.05, 0.05), 0.0, 0.3,
                              emission=(0.85, 0.92, 1.0), emit_strength=5.0)
    M["heating_element"] = make_mat("MAT_Heating_Element", (0.18, 0.06, 0.02), 0.4, 0.55,
                                    emission=(1.0, 0.34, 0.04), emit_strength=7.0)
    M["warm_glow"] = make_mat("MAT_Warm_Glow", (0.25, 0.10, 0.03), 0.0, 0.6,
                              emission=(1.0, 0.55, 0.22), emit_strength=3.2)
    M["hot_billet"] = make_mat("MAT_Hot_Billet", (0.38, 0.14, 0.05), 0.55, 0.48,
                               emission=(1.0, 0.40, 0.08), emit_strength=2.4)
    M["hot_strip"] = make_mat("MAT_Hot_Strip", (0.30, 0.11, 0.04), 0.75, 0.42,
                              emission=(1.0, 0.38, 0.07), emit_strength=1.6)
    M["screen_amber"] = make_mat("MAT_Screen_Amber", (0.01, 0.008, 0.004), 0.0, 0.16,
                                 emission=(1.0, 0.58, 0.12), emit_strength=3.4)
    M["screen_cyan"] = make_mat("MAT_Screen_Cyan", (0.004, 0.012, 0.014), 0.0, 0.16,
                                emission=(0.12, 0.70, 0.78), emit_strength=2.8)
    M["ceiling_light_warm"] = make_mat("MAT_Ceiling_Light_Warm", (0.85, 0.78, 0.66), 0.0, 0.4,
                                       emission=(1.0, 0.80, 0.56), emit_strength=4.5)

    # ------------------------------------------------------------ rest room
    M["fabric_sofa"] = make_mat("MAT_Fabric_Sofa", (0.16, 0.18, 0.20), 0.0, 0.94)
    M["fabric_teal"] = make_mat("MAT_Fabric_Teal", (0.05, 0.19, 0.19), 0.0, 0.92)
    M["fabric_rust"] = make_mat("MAT_Fabric_Rust", (0.34, 0.12, 0.05), 0.0, 0.92)
    M["fabric_cream"] = make_mat("MAT_Fabric_Cream", (0.55, 0.52, 0.45), 0.0, 0.92)
    M["wood_oak"] = make_mat("MAT_Wood_Oak", (0.40, 0.27, 0.13), 0.0, 0.52)
    M["wood_walnut"] = make_mat("MAT_Wood_Walnut", (0.16, 0.09, 0.05), 0.0, 0.48)
    M["rug_wool"] = make_mat("MAT_Rug_Wool", (0.34, 0.30, 0.24), 0.0, 1.0)
    M["plant_green"] = make_mat("MAT_Plant_Green", (0.05, 0.20, 0.07), 0.0, 0.72)
    M["plant_dark"] = make_mat("MAT_Plant_Dark", (0.025, 0.10, 0.045), 0.0, 0.75)
    M["terracotta"] = make_mat("MAT_Terracotta", (0.32, 0.14, 0.08), 0.0, 0.80)
    M["soil"] = make_mat("MAT_Soil", (0.045, 0.032, 0.022), 0.0, 0.95)
    M["cork"] = make_mat("MAT_Cork", (0.30, 0.20, 0.10), 0.0, 0.85)
    M["paper"] = make_mat("MAT_Paper", (0.80, 0.80, 0.76), 0.0, 0.62)
    M["paper_yellow"] = make_mat("MAT_Paper_Yellow", (0.80, 0.66, 0.12), 0.0, 0.62)
    M["paper_blue"] = make_mat("MAT_Paper_Blue", (0.20, 0.42, 0.62), 0.0, 0.62)
    M["ceramic_mug"] = make_mat("MAT_Ceramic_Mug", (0.72, 0.70, 0.66), 0.0, 0.20)

    # ----------------------------------------------------------- architecture
    M["floor_walk"] = make_mat("MAT_Floor_Walkway", (0.22, 0.24, 0.26), 0.0, 0.24)
    M["concrete_polished"] = make_mat("MAT_Concrete_Polished", (0.26, 0.26, 0.25), 0.0, 0.32)
    M["acoustic_panel"] = make_mat("MAT_Acoustic_Panel", (0.30, 0.26, 0.21), 0.0, 0.88)
    M["tile_white"] = make_mat("MAT_Tile_White", (0.66, 0.67, 0.66), 0.0, 0.22)
    M["wall_warm"] = make_mat("MAT_Wall_Warm", (0.58, 0.53, 0.46), 0.0, 0.62)
    M["wall_deep"] = make_mat("MAT_Wall_Deep_Teal", (0.045, 0.13, 0.14), 0.0, 0.55)

    # calmer exterior sky so the windows read as daylight, not blown-out white
    M["window_sky"] = make_mat("MAT_Window_Sky_V2", (0.34, 0.44, 0.56), 0.0, 0.6,
                               emission=(0.58, 0.72, 0.92), emit_strength=1.15)

    # legible metallographic micrograph for the TEM / microscope monitors
    M["micrograph"] = _make_micrograph_v2()

    return M
