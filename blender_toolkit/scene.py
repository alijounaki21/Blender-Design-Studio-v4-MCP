"""Scene and assembly helpers for use inside Blender's bundled Python."""


def ensure_collection(scene, name, parent=None):
    """Get or create a collection and link it beneath parent or scene root."""
    import bpy

    collection = bpy.data.collections.get(name)
    if collection is None:
        collection = bpy.data.collections.new(name)
    owner = parent if parent is not None else scene.collection
    if owner.children.get(collection.name) is None:
        owner.children.link(collection)
    return collection


def create_assembly_root(name, location=(0.0, 0.0, 0.0), collection=None):
    """Create a named Empty suitable as a documented assembly pivot/root."""
    import bpy

    root = bpy.data.objects.new(name, None)
    root.empty_display_type = "PLAIN_AXES"
    root.location = location
    target_collection = collection if collection is not None else bpy.context.scene.collection
    target_collection.objects.link(root)
    return root


def parent_keep_world(child, parent):
    """Parent child while preserving its current world transform."""
    world_matrix = child.matrix_world.copy()
    child.parent = parent
    child.matrix_world = world_matrix
    return child
