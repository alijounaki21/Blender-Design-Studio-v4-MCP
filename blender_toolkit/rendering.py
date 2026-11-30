"""Temporary low-cost preview settings that restore original scene settings."""

from contextlib import contextmanager


@contextmanager
def preview_settings(scene=None, resolution_percentage=50, cycles_samples=16, eevee_samples=16):
    """Temporarily reduce render cost; restore every changed setting on exit.

    This helper does not render or save the scene. Save final-quality settings
    separately. Only properties present in the installed Blender version change.
    """
    import bpy

    scene = scene or bpy.context.scene
    render = scene.render
    snapshot = {"resolution_percentage": render.resolution_percentage}
    try:
        render.resolution_percentage = max(1, min(100, int(resolution_percentage)))

        if scene.render.engine == "CYCLES" and hasattr(scene, "cycles"):
            if hasattr(scene.cycles, "samples"):
                snapshot["cycles.samples"] = scene.cycles.samples
                scene.cycles.samples = max(1, int(cycles_samples))
            if hasattr(scene.cycles, "use_denoising"):
                snapshot["cycles.use_denoising"] = scene.cycles.use_denoising
                scene.cycles.use_denoising = True
        else:
            eevee = getattr(scene, "eevee", None)
            if eevee is not None:
                for property_name in ("taa_render_samples", "taa_samples"):
                    if hasattr(eevee, property_name):
                        key = f"eevee.{property_name}"
                        snapshot[key] = getattr(eevee, property_name)
                        setattr(eevee, property_name, max(1, int(eevee_samples)))
                        break

        yield scene
    finally:
        render.resolution_percentage = snapshot["resolution_percentage"]
        if "cycles.samples" in snapshot:
            scene.cycles.samples = snapshot["cycles.samples"]
        if "cycles.use_denoising" in snapshot:
            scene.cycles.use_denoising = snapshot["cycles.use_denoising"]
        eevee = getattr(scene, "eevee", None)
        if eevee is not None:
            for key, value in snapshot.items():
                if key.startswith("eevee."):
                    setattr(eevee, key.split(".", 1)[1], value)
