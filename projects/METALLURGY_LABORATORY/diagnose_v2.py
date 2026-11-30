"""Diagnostics: objects near a point, floor extents, camera framing, material audit."""

import bpy
from mathutils import Vector

scene = bpy.context.scene

print("=== OBJECTS NEAR (-3.5, 0.7) ===")
for obj in scene.objects:
    if obj.type == "EMPTY":
        continue
    loc = obj.matrix_world.translation
    if abs(loc.x + 3.5) < 1.2 and abs(loc.y - 0.7) < 1.2:
        dim = obj.dimensions
        print(f"{obj.name:44s} {obj.type:8s} loc=({loc.x:.2f},{loc.y:.2f},{loc.z:.2f}) "
              f"dim=({dim.x:.2f},{dim.y:.2f},{dim.z:.2f}) mat={obj.active_material.name if obj.active_material else None}")

print("=== LARGE FLAT DARK OBJECTS ===")
for obj in scene.objects:
    if obj.type != "MESH":
        continue
    dim = obj.dimensions
    if dim.z < 0.05 and dim.x > 0.3 and dim.y > 0.3:
        m = obj.active_material.name if obj.active_material else None
        loc = obj.matrix_world.translation
        print(f"{obj.name:44s} loc=({loc.x:.2f},{loc.y:.2f},{loc.z:.3f}) "
              f"dim=({dim.x:.2f},{dim.y:.2f},{dim.z:.3f}) mat={m}")

print("=== OBJECT COUNT BY COLLECTION ===")
for col in bpy.data.collections:
    n = len([o for o in col.objects if o.type != "EMPTY"])
    if n:
        print(f"{col.name:44s} {n}")

print("=== WORLD BOUNDS OF MESHES ===")
mn = Vector((1e9, 1e9, 1e9))
mx = Vector((-1e9, -1e9, -1e9))
for obj in scene.objects:
    if obj.type != "MESH":
        continue
    for c in obj.bound_box:
        w = obj.matrix_world @ Vector(c)
        mn = Vector((min(mn.x, w.x), min(mn.y, w.y), min(mn.z, w.z)))
        mx = Vector((max(mx.x, w.x), max(mx.y, w.y), max(mx.z, w.z)))
print("MIN", tuple(round(v, 2) for v in mn))
print("MAX", tuple(round(v, 2) for v in mx))

print("=== MATERIALS UNUSED ===")
used = set()
for obj in scene.objects:
    for slot in obj.material_slots:
        if slot.material:
            used.add(slot.material.name)
for m in bpy.data.materials:
    if m.name not in used:
        print("UNUSED", m.name)
