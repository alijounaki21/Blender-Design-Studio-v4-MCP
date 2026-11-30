"""Evaluated bounds and camera-projection helpers for Blender."""


_RENDERABLE_TYPES = {"MESH", "CURVE", "SURFACE", "FONT", "META", "VOLUME"}


def aim_camera(camera, target):
    """Aim a Blender camera's local -Z axis toward a world-space target."""
    from mathutils import Vector

    target_vector = Vector(target)
    direction = target_vector - camera.location
    if direction.length == 0:
        raise ValueError("Camera location and target must not be identical")
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return camera


def evaluated_world_bounds(scene=None, objects=None, exclude_names=()):
    """Return evaluated world-space AABB and its 8 corners, or None if empty.

    Pass an explicit object iterable to exclude floors, backdrops, helpers and
    intentionally off-shot assemblies. By default, hidden/non-renderable scene
    objects are ignored; this is a starting point, not an automatic shot policy.
    """
    import bpy
    from mathutils import Vector

    scene = scene or bpy.context.scene
    depsgraph = bpy.context.evaluated_depsgraph_get()
    candidates = list(objects) if objects is not None else list(scene.objects)
    excluded = set(exclude_names)
    minimum = [float("inf")] * 3
    maximum = [float("-inf")] * 3
    found = False

    for obj in candidates:
        if obj.name in excluded or obj.hide_render or obj.type not in _RENDERABLE_TYPES:
            continue
        evaluated = obj.evaluated_get(depsgraph)
        try:
            local_corners = evaluated.bound_box
        except Exception:
            continue
        if not local_corners:
            continue
        for corner in local_corners:
            point = evaluated.matrix_world @ Vector(corner)
            for axis in range(3):
                minimum[axis] = min(minimum[axis], point[axis])
                maximum[axis] = max(maximum[axis], point[axis])
            found = True

    if not found:
        return None

    min_tuple = tuple(minimum)
    max_tuple = tuple(maximum)
    corners = [
        (x, y, z)
        for x in (minimum[0], maximum[0])
        for y in (minimum[1], maximum[1])
        for z in (minimum[2], maximum[2])
    ]
    return {"min": min_tuple, "max": max_tuple, "corners": corners}


def camera_frame_report(scene, camera, points, margin=0.05):
    """Project world points and report depth, normalized bounds and frame fit."""
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view

    if camera is None:
        raise ValueError("A camera is required")
    bpy = __import__("bpy")
    bpy.context.view_layer.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()
    camera_eval = camera.evaluated_get(depsgraph)
    inverse = camera_eval.matrix_world.inverted()
    projected = []

    for point in points:
        world_point = Vector(point)
        ndc = world_to_camera_view(scene, camera_eval, world_point)
        camera_point = inverse @ world_point
        projected.append({
            "x": float(ndc.x),
            "y": float(ndc.y),
            "depth": float(-camera_point.z),
            "in_front": bool(-camera_point.z > 0),
        })

    if not projected:
        return {"passed": False, "reason": "No points supplied", "points": []}

    xs = [item["x"] for item in projected]
    ys = [item["y"] for item in projected]
    depths = [item["depth"] for item in projected]
    in_front = all(item["in_front"] for item in projected)
    within = all(
        margin <= item["x"] <= 1.0 - margin
        and margin <= item["y"] <= 1.0 - margin
        for item in projected
    )
    clip_start = camera.data.clip_start
    clip_end = camera.data.clip_end
    clipping_ok = all(clip_start <= depth <= clip_end for depth in depths)

    return {
        "passed": bool(in_front and within and clipping_ok),
        "all_points_in_front": in_front,
        "within_margin": within,
        "clipping_ok": clipping_ok,
        "margin": float(margin),
        "bounds_2d": {"min_x": min(xs), "max_x": max(xs), "min_y": min(ys), "max_y": max(ys)},
        "depth": {"min": min(depths), "max": max(depths)},
        "points": projected,
    }


def bounds_camera_report(scene, camera, bounds, margin=0.05):
    """Convenience wrapper to project all eight corners of an AABB."""
    if not bounds or "corners" not in bounds:
        raise ValueError("Valid evaluated bounds are required")
    return camera_frame_report(scene, camera, bounds["corners"], margin=margin)
