"""Objective scene and output-file checks. Numeric success is not visual approval."""

from pathlib import Path
import struct


def validate_scene(scene=None, required_object_names=(), require_camera=True):
    """Return structured objective checks for a Blender scene."""
    import bpy

    scene = scene or bpy.context.scene
    checks = []

    def add(name, passed, details):
        checks.append({"name": name, "passed": bool(passed), "details": str(details)})

    camera_ok = scene.camera is not None
    add("active_camera", (camera_ok or not require_camera), "Active camera set" if camera_ok else "No active camera")

    scene_object_names = {obj.name for obj in scene.objects}
    missing = [name for name in required_object_names if name not in scene_object_names]
    add("required_objects", not missing, "All requested objects found" if not missing else f"Missing: {missing}")

    resolution_ok = scene.render.resolution_x > 0 and scene.render.resolution_y > 0
    add("render_dimensions", resolution_ok, f"{scene.render.resolution_x}x{scene.render.resolution_y}")

    frame_ok = scene.frame_start <= scene.frame_end
    add("frame_range", frame_ok, f"{scene.frame_start}-{scene.frame_end}")

    output_path = scene.render.filepath
    add("render_output_path", bool(output_path), output_path or "Render filepath is empty")

    return {"passed": all(item["passed"] for item in checks), "checks": checks}


def verify_file(path, minimum_bytes=1):
    path = Path(path)
    exists = path.is_file()
    size = path.stat().st_size if exists else 0
    return {"path": str(path), "exists": exists, "size_bytes": size, "passed": bool(exists and size >= minimum_bytes)}


def verify_png(path, expected_dimensions=None):
    """Verify PNG signature and IHDR dimensions without third-party packages."""
    path = Path(path)
    result = verify_file(path, minimum_bytes=24)
    result.update({"format": "PNG", "dimensions": None})
    if not result["passed"]:
        return result
    try:
        with path.open("rb") as stream:
            header = stream.read(24)
        if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
            result["passed"] = False
            result["error"] = "Invalid PNG signature or IHDR"
            return result
        width, height = struct.unpack(">II", header[16:24])
        result["dimensions"] = [width, height]
        if expected_dimensions and tuple(expected_dimensions) != (width, height):
            result["passed"] = False
            result["error"] = f"Expected {tuple(expected_dimensions)}, got {(width, height)}"
    except OSError as exc:
        result["passed"] = False
        result["error"] = str(exc)
    return result


def verify_blend_file(path):
    """Check existence and nonzero size only; this does not prove file validity."""
    result = verify_file(path, minimum_bytes=1)
    result["format"] = "BLEND (file-presence check only)"
    return result
