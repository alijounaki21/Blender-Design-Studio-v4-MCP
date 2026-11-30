"""Industrial laboratory material library (Principled BSDF, Blender 5.3)."""

import bpy


def _bsdf(mat):
    for node in mat.node_tree.nodes:
        if node.type == "BSDF_PRINCIPLED":
            return node
    raise RuntimeError(f"Material {mat.name!r} has no Principled BSDF")


def _set(mat, key, value, required=False, aliases=()):
    node = _bsdf(mat)
    for name in (key,) + tuple(aliases):
        sock = node.inputs.get(name)
        if sock is not None:
            sock.default_value = value
            return name
    if required:
        available = [s.name for s in node.inputs]
        raise RuntimeError(f"Required socket {key!r} missing on {mat.name!r}; available: {available}")
    return None


def make_mat(name, base, metallic=0.0, rough=0.5, emission=None, emit_strength=0.0,
             transmission=0.0, ior=1.45, alpha=1.0, coat=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    color = tuple(base) + (1.0,) if len(base) == 3 else tuple(base)
    _set(mat, "Base Color", color, required=True)
    _set(mat, "Metallic", metallic, required=True)
    _set(mat, "Roughness", rough, required=True)
    _set(mat, "IOR", ior)
    _set(mat, "Alpha", alpha)
    if coat:
        _set(mat, "Coat Weight", coat)
    if transmission:
        _set(mat, "Transmission Weight", transmission, aliases=("Transmission",))
    if emission is not None:
        ecol = tuple(emission) + (1.0,) if len(emission) == 3 else tuple(emission)
        _set(mat, "Emission Color", ecol, aliases=("Emission",))
        _set(mat, "Emission Strength", emit_strength)
    if alpha < 1.0 and hasattr(mat, "blend_method"):
        try:
            mat.blend_method = "BLEND"
        except Exception:
            pass
    return mat


def make_micrograph_mat():
    """Emissive metallographic microstructure for the inspection monitor."""
    mat = bpy.data.materials.new("MAT_Micrograph_Display")
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    bsdf = _bsdf(mat)

    vor = nodes.new("ShaderNodeTexVoronoi")
    vor.location = (-700, 200)
    vor.inputs["Scale"].default_value = 48.0
    vor.feature = "DISTANCE_TO_EDGE"

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.location = (-480, 200)
    ramp.color_ramp.elements[0].position = 0.02
    ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.025, 1.0)
    ramp.color_ramp.elements[1].position = 0.22
    ramp.color_ramp.elements[1].color = (0.72, 0.70, 0.64, 1.0)
    links.new(vor.outputs["Distance"], ramp.inputs["Fac"])

    noise = nodes.new("ShaderNodeTexNoise")
    noise.location = (-480, -80)
    noise.inputs["Scale"].default_value = 140.0
    noise.inputs["Detail"].default_value = 6.0

    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.location = (-240, 160)
    mix.inputs["Factor"].default_value = 0.35
    links.new(ramp.outputs["Color"], mix.inputs[6])
    links.new(noise.outputs["Color"], mix.inputs[7])

    links.new(mix.outputs[2], bsdf.inputs["Emission Color"])
    _set(mat, "Emission Strength", 1.6)
    _set(mat, "Base Color", (0.02, 0.02, 0.025, 1.0))
    _set(mat, "Roughness", 0.28)
    return mat


def build_materials():
    M = {}
    # Floors / architecture
    M["floor_epoxy"] = make_mat("MAT_Floor_Epoxy", (0.16, 0.18, 0.20), 0.0, 0.28)
    M["floor_concrete"] = make_mat("MAT_Floor_Concrete", (0.16, 0.16, 0.155), 0.0, 0.88)
    M["floor_joint"] = make_mat("MAT_Floor_Joint", (0.05, 0.05, 0.05), 0.0, 0.7)
    M["wall"] = make_mat("MAT_Wall_Paint", (0.52, 0.54, 0.53), 0.0, 0.58)
    M["wall_accent"] = make_mat("MAT_Wall_Accent", (0.06, 0.14, 0.22), 0.0, 0.45)
    M["ceiling"] = make_mat("MAT_Ceiling_Paint", (0.58, 0.59, 0.58), 0.0, 0.72)
    M["trim"] = make_mat("MAT_Trim_Dark", (0.10, 0.11, 0.12), 0.2, 0.5)

    # Metals
    M["steel_brushed"] = make_mat("MAT_Steel_Brushed", (0.54, 0.55, 0.56), 1.0, 0.34)
    M["steel_polished"] = make_mat("MAT_Steel_Polished", (0.62, 0.63, 0.64), 1.0, 0.16)
    M["steel_painted"] = make_mat("MAT_Steel_Painted", (0.075, 0.10, 0.13), 0.25, 0.42)
    M["steel_dark"] = make_mat("MAT_Steel_Dark", (0.035, 0.04, 0.045), 0.8, 0.38)
    M["steel_galv"] = make_mat("MAT_Steel_Galvanized", (0.42, 0.44, 0.45), 0.9, 0.46)
    M["aluminum"] = make_mat("MAT_Aluminum_Machined", (0.60, 0.61, 0.62), 1.0, 0.27)
    M["aluminum_dark"] = make_mat("MAT_Aluminum_Anodized", (0.18, 0.20, 0.23), 0.7, 0.33)
    M["copper"] = make_mat("MAT_Copper", (0.70, 0.34, 0.19), 1.0, 0.25)
    M["brass"] = make_mat("MAT_Brass", (0.70, 0.53, 0.23), 1.0, 0.30)
    M["chrome"] = make_mat("MAT_Chrome", (0.78, 0.79, 0.80), 1.0, 0.10)

    # Paints / plastics
    M["paint_blue"] = make_mat("MAT_Paint_Blue", (0.07, 0.16, 0.28), 0.1, 0.40)
    M["paint_gray"] = make_mat("MAT_Paint_Gray", (0.20, 0.22, 0.24), 0.1, 0.44)
    M["paint_cream"] = make_mat("MAT_Paint_Cream", (0.54, 0.53, 0.48), 0.05, 0.45)
    M["paint_green"] = make_mat("MAT_Paint_Green", (0.08, 0.20, 0.14), 0.1, 0.42)
    M["plastic_white"] = make_mat("MAT_Plastic_White", (0.66, 0.66, 0.64), 0.0, 0.38)
    M["plastic_black"] = make_mat("MAT_Plastic_Black", (0.025, 0.025, 0.028), 0.0, 0.42)
    M["plastic_red"] = make_mat("MAT_Plastic_Red", (0.55, 0.03, 0.02), 0.0, 0.36)
    M["plastic_blue"] = make_mat("MAT_Plastic_Blue", (0.03, 0.12, 0.38), 0.0, 0.36)
    # non-emissive magnification colour bands (microscope objectives)
    M["band_green"] = make_mat("MAT_Band_Green", (0.05, 0.30, 0.10), 0.0, 0.40)
    M["band_amber"] = make_mat("MAT_Band_Amber", (0.78, 0.36, 0.03), 0.0, 0.40)
    M["band_red"] = make_mat("MAT_Band_Red", (0.55, 0.03, 0.02), 0.0, 0.40)
    M["rubber"] = make_mat("MAT_Rubber_Black", (0.018, 0.018, 0.018), 0.0, 0.88)
    M["rubber_gray"] = make_mat("MAT_Rubber_Gray", (0.10, 0.10, 0.10), 0.0, 0.82)

    # Glass / ceramic / stone
    M["glass"] = make_mat("MAT_Glass_Clear", (0.90, 0.95, 0.97), 0.0, 0.015,
                          transmission=0.95, ior=1.45)
    M["glass_frost"] = make_mat("MAT_Glass_Frosted", (0.84, 0.89, 0.91), 0.0, 0.34,
                                transmission=0.60, ior=1.45)
    M["glass_green"] = make_mat("MAT_Glass_Green", (0.18, 0.40, 0.24), 0.0, 0.05,
                                transmission=0.85, ior=1.50)
    M["refractory"] = make_mat("MAT_Refractory_Ceramic", (0.48, 0.42, 0.33), 0.0, 0.86)
    M["graphite"] = make_mat("MAT_Crucible_Graphite", (0.075, 0.075, 0.082), 0.15, 0.72)
    M["ceramic"] = make_mat("MAT_Ceramic_White", (0.88, 0.88, 0.86), 0.0, 0.16)
    M["marble"] = make_mat("MAT_Marble", (0.66, 0.66, 0.63), 0.0, 0.22)
    M["worktop"] = make_mat("MAT_Stainless_Worktop", (0.44, 0.45, 0.45), 0.9, 0.30)

    # Bench / wood
    M["bench_laminate"] = make_mat("MAT_Bench_Laminate", (0.14, 0.16, 0.18), 0.0, 0.48)
    M["wood"] = make_mat("MAT_Wood", (0.30, 0.20, 0.11), 0.0, 0.62)

    # Safety
    M["safety_yellow"] = make_mat("MAT_Safety_Yellow", (0.82, 0.60, 0.03), 0.0, 0.42)
    M["safety_red"] = make_mat("MAT_Safety_Red", (0.58, 0.03, 0.02), 0.0, 0.40)
    M["fire_red"] = make_mat("MAT_Fire_Red", (0.52, 0.02, 0.01), 0.15, 0.38)
    M["ppe_yellow"] = make_mat("MAT_PPE_Yellow", (0.78, 0.54, 0.02), 0.05, 0.44)

    # Emissive
    M["led_green"] = make_mat("MAT_LED_Green", (0.02, 0.10, 0.03), 0.0, 0.3,
                              emission=(0.10, 1.0, 0.28), emit_strength=9.0)
    M["led_red"] = make_mat("MAT_LED_Red", (0.10, 0.01, 0.01), 0.0, 0.3,
                            emission=(1.0, 0.06, 0.02), emit_strength=9.0)
    M["led_amber"] = make_mat("MAT_LED_Amber", (0.10, 0.05, 0.01), 0.0, 0.3,
                              emission=(1.0, 0.45, 0.02), emit_strength=9.0)
    M["screen"] = make_mat("MAT_Screen_Display", (0.008, 0.012, 0.018), 0.0, 0.18,
                           emission=(0.10, 0.28, 0.42), emit_strength=2.6)
    M["screen_white"] = make_mat("MAT_Screen_White", (0.02, 0.02, 0.02), 0.0, 0.18,
                                 emission=(0.85, 0.92, 1.0), emit_strength=3.2)
    M["screen_dark"] = make_mat("MAT_Screen_Dark", (0.006, 0.008, 0.010), 0.0, 0.12,
                                emission=(0.02, 0.05, 0.07), emit_strength=1.2)
    M["sign_green"] = make_mat("MAT_Sign_Green", (0.02, 0.12, 0.05), 0.0, 0.4,
                               emission=(0.05, 0.75, 0.22), emit_strength=3.0)
    M["sign_red"] = make_mat("MAT_Sign_Red", (0.15, 0.01, 0.01), 0.0, 0.4,
                             emission=(0.85, 0.06, 0.02), emit_strength=3.0)
    M["sign_white"] = make_mat("MAT_Sign_White", (0.02, 0.02, 0.02), 0.0, 0.4,
                               emission=(0.9, 0.9, 0.85), emit_strength=2.4)
    M["window_sky"] = make_mat("MAT_Window_Sky", (0.30, 0.40, 0.52), 0.0, 0.6,
                               emission=(0.62, 0.76, 0.92), emit_strength=2.8)
    M["ceiling_light"] = make_mat("MAT_Ceiling_Light", (0.90, 0.88, 0.84), 0.0, 0.4,
                                  emission=(1.0, 0.97, 0.92), emit_strength=6.0)

    # Hot metal / process
    M["molten"] = make_mat("MAT_Molten_Metal", (0.85, 0.30, 0.04), 0.0, 0.35,
                           emission=(1.0, 0.42, 0.06), emit_strength=5.0)
    M["hot_steel"] = make_mat("MAT_Hot_Steel", (0.42, 0.20, 0.10), 0.7, 0.45,
                              emission=(0.9, 0.25, 0.03), emit_strength=0.8)

    # Labels / micrograph
    M["label_white"] = make_mat("MAT_Label_White", (0.76, 0.76, 0.73), 0.0, 0.45)
    M["label_black"] = make_mat("MAT_Label_Black", (0.018, 0.018, 0.018), 0.0, 0.45)
    M["micrograph"] = make_micrograph_mat()

    # Cables / hoses
    M["cable_black"] = make_mat("MAT_Cable_Black", (0.015, 0.015, 0.015), 0.0, 0.72)
    M["cable_blue"] = make_mat("MAT_Cable_Blue", (0.02, 0.08, 0.30), 0.0, 0.62)
    M["hose_blue"] = make_mat("MAT_Hose_Blue", (0.03, 0.22, 0.52), 0.0, 0.52)
    M["hose_green"] = make_mat("MAT_Hose_Green", (0.05, 0.30, 0.12), 0.0, 0.52)

    return M
