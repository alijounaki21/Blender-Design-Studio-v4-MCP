"""List tall objects near the middle of the lab to identify silhouettes."""

import bpy
from mathutils import Vector

rows = []
for obj in bpy.data.objects:
    if obj.type != "MESH":
        continue
    bb = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    xs = [p.x for p in bb]
    ys = [p.y for p in bb]
    zs = [p.z for p in bb]
    cx = (min(xs) + max(xs)) / 2.0
    cz = max(zs)
    if cz > 2.6 and -3.0 < cx < 1.0:
        rows.append((cz, cx, min(ys), max(ys), max(xs) - min(xs), max(ys) - min(ys),
                     obj.name, obj.data.materials[0].name if obj.data.materials else "-"))

for r in sorted(rows, reverse=True)[:40]:
    print("PROBE z=%.2f x=%.2f y=[%.2f,%.2f] dx=%.2f dy=%.2f %s | %s" % r)
print("PROBE_COUNT", len(rows))
