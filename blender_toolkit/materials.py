"""Explicit Principled BSDF socket helpers; never silently skip a socket."""


def principled_node(material):
    if material is None or not getattr(material, "use_nodes", False) or material.node_tree is None:
        raise RuntimeError("Material must exist and have nodes enabled")
    nodes = [node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED"]
    if not nodes:
        raise RuntimeError(f"Material {material.name!r} has no Principled BSDF node")
    if len(nodes) > 1:
        raise RuntimeError(f"Material {material.name!r} has multiple Principled BSDF nodes; select one explicitly")
    return nodes[0]


def set_principled_input(material, socket_name, value, aliases=(), allow_linked=False):
    """Set a required Principled input; aliases must be explicitly supplied.

    Example for a version-specific transmission socket:
    set_principled_input(mat, "Transmission Weight", 0.8, aliases=("Transmission",))
    """
    node = principled_node(material)
    candidates = (socket_name,) + tuple(aliases)
    socket = None
    matched_name = None
    for candidate in candidates:
        socket = node.inputs.get(candidate)
        if socket is not None:
            matched_name = candidate
            break
    if socket is None:
        available = [item.name for item in node.inputs]
        raise RuntimeError(
            f"Required Principled input {socket_name!r} is missing on Blender's installed version. "
            f"Explicitly choose a supported alias. Available inputs: {available}"
        )
    if socket.is_linked and not allow_linked:
        raise RuntimeError(
            f"Principled input {matched_name!r} is linked; changing default_value would not control it. "
            "Inspect or deliberately replace the link instead."
        )
    socket.default_value = value
    return {"socket": matched_name, "value": socket.default_value, "linked": bool(socket.is_linked)}


def inspect_principled(material):
    """Return current Principled input defaults and link state for diagnostics."""
    node = principled_node(material)
    values = {}
    for socket in node.inputs:
        try:
            value = socket.default_value
            if hasattr(value, "__iter__") and not isinstance(value, (str, bytes)):
                value = list(value)
        except Exception:
            value = None
        values[socket.name] = {"value": value, "linked": bool(socket.is_linked)}
    return {"material": material.name, "node": node.name, "inputs": values}
