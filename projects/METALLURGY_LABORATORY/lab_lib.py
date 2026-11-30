"""Shared geometry, material and scene helpers for the metallurgy laboratory build.

All dimensions are metres. World axes: +X right, +Y back, +Z up.
The room spans X[-6,6], Y[-4.5,4.5], Z[0,4.2].
"""

import bpy
import bmesh
import math
from mathutils import Vector, Matrix


# ----------------------------------------------------------------------------
# Collections / assembly
# ----------------------------------------------------------------------------

def ensure_collection(name, parent=None):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
    owner = parent if parent is not None else bpy.context.scene.collection
    if owner.children.get(col.name) is None:
        owner.children.link(col)
    return col


def assembly(name, col, location=(0.0, 0.0, 0.0)):
    root = bpy.data.objects.new(name, None)
    root.empty_display_type = "PLAIN_AXES"
    root.empty_display_size = 0.25
    root.location = location
    col.objects.link(root)
    return root


def parent_all(col, root):
    """Parent every direct object in a collection to an assembly root, keeping world transforms.

    Objects are authored in world space with no parent, so their local matrix equals
    their world matrix. Setting the parent inverse to the root's inverse keeps the
    evaluated world transform unchanged without re-writing matrix_basis.
    """
    # The assembly roots are unparented, so their local matrix is their world
    # matrix. Using matrix_world here can return a stale identity before the
    # dependency graph updates, which would double the root offset.
    inv = root.matrix_basis.inverted()
    for obj in list(col.objects):
        if obj is root:
            continue
        obj.parent = root
        obj.matrix_parent_inverse = inv


# ----------------------------------------------------------------------------
# Mesh primitives
# ----------------------------------------------------------------------------

def _finish(name, me, col, material, location, rotation):
    obj = bpy.data.objects.new(name, me)
    obj.location = location
    obj.rotation_euler = rotation
    col.objects.link(obj)
    if material is not None:
        me.materials.append(material)
    return obj


def box(name, sx, sy, sz, x, y, z, material, col, bevel=0.0, rot=(0.0, 0.0, 0.0), segments=1):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = _finish(name, me, col, material, (x, y, z), rot)
    if bevel > 0.0:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = segments
        mod.limit_method = "ANGLE"
        mod.angle_limit = math.radians(35.0)
    return obj


def cyl(name, r, h, x, y, z, material, col, rot=(0.0, 0.0, 0.0), seg=24, r2=None, smooth=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=False, segments=seg,
        radius1=r, radius2=(r if r2 is None else r2), depth=h,
    )
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = _finish(name, me, col, material, (x, y, z), rot)
    if smooth:
        for p in me.polygons:
            if abs(p.normal.z) < 0.75:
                p.use_smooth = True
    return obj


def cone(name, r_bottom, r_top, h, x, y, z, material, col, rot=(0.0, 0.0, 0.0), seg=32):
    return cyl(name, r_bottom, h, x, y, z, material, col, rot=rot, seg=seg, r2=r_top)


def sphere(name, r, x, y, z, material, col, seg=24, rings=12, scale=(1.0, 1.0, 1.0)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    for v in bm.verts:
        v.co.x *= scale[0]
        v.co.y *= scale[1]
        v.co.z *= scale[2]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = _finish(name, me, col, material, (x, y, z), (0.0, 0.0, 0.0))
    for p in me.polygons:
        p.use_smooth = True
    return obj


def torus(name, R, r, x, y, z, material, col, rot=(0.0, 0.0, 0.0), maj=32, minr=10):
    verts = []
    faces = []
    for i in range(maj):
        u = 2.0 * math.pi * i / maj
        cu, su = math.cos(u), math.sin(u)
        for j in range(minr):
            v = 2.0 * math.pi * j / minr
            cv, sv = math.cos(v), math.sin(v)
            verts.append(((R + r * cv) * cu, (R + r * cv) * su, r * sv))
    for i in range(maj):
        for j in range(minr):
            a = i * minr + j
            b = ((i + 1) % maj) * minr + j
            c = ((i + 1) % maj) * minr + (j + 1) % minr
            d = i * minr + (j + 1) % minr
            faces.append((a, b, c, d))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    obj = _finish(name, me, col, material, (x, y, z), rot)
    for p in me.polygons:
        p.use_smooth = True
    return obj


def cyl_between(name, p1, p2, r, material, col, seg=12):
    p1 = Vector(p1)
    p2 = Vector(p2)
    d = p2 - p1
    length = d.length
    if length < 1e-6:
        return None
    mid = (p1 + p2) * 0.5
    rot = d.to_track_quat("Z", "Y").to_euler()
    return cyl(name, r, length, mid.x, mid.y, mid.z, material, col, rot=rot, seg=seg)


def polyline_tube(name, points, radius, material, col, seg=8, caps=True, smooth=True):
    pts = [Vector(p) for p in points]
    n = len(pts)
    if n < 2:
        return None
    rings = []
    for i, p in enumerate(pts):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = pts[i + 1] - pts[i - 1]
        t.normalize()
        ref = Vector((0.0, 0.0, 1.0))
        if abs(t.dot(ref)) > 0.9:
            ref = Vector((1.0, 0.0, 0.0))
        nrm = t.cross(ref).normalized()
        bnr = t.cross(nrm).normalized()
        ring = []
        for k in range(seg):
            a = 2.0 * math.pi * k / seg
            ring.append(p + radius * (math.cos(a) * nrm + math.sin(a) * bnr))
        rings.append(ring)
    verts = []
    for ring in rings:
        verts.extend([tuple(v) for v in ring])
    faces = []
    for i in range(n - 1):
        for k in range(seg):
            a = i * seg + k
            b = i * seg + (k + 1) % seg
            c = (i + 1) * seg + (k + 1) % seg
            d = (i + 1) * seg + k
            faces.append((a, b, c, d))
    if caps:
        faces.append(tuple(range(seg - 1, -1, -1)))
        base = (n - 1) * seg
        faces.append(tuple(base + k for k in range(seg)))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    obj = _finish(name, me, col, material, (0.0, 0.0, 0.0), (0.0, 0.0, 0.0))
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return obj


def helix_points(center, radius, z0, turns, pitch, steps=80):
    cx, cy = center
    pts = []
    for i in range(steps + 1):
        t = turns * 2.0 * math.pi * i / steps
        pts.append((cx + radius * math.cos(t), cy + radius * math.sin(t), z0 + pitch * t / (2.0 * math.pi)))
    return pts


# ----------------------------------------------------------------------------
# Detail helpers
# ----------------------------------------------------------------------------

def bolt(name, x, y, z, material, col, r=0.012, h=0.014, axis="Z", washer=True):
    rot = {"Z": (0.0, 0.0, 0.0), "Y": (math.pi / 2.0, 0.0, 0.0), "X": (0.0, math.pi / 2.0, 0.0)}[axis]
    if washer:
        cyl(name + "_washer", r * 1.7, h * 0.25, x, y, z, material, col, rot=rot, seg=12)
    return cyl(name, r, h, x, y, z, material, col, rot=rot, seg=6)


def bolt_row(name, start, end, count, material, col, r=0.011, h=0.012, axis="Z"):
    s = Vector(start)
    e = Vector(end)
    for i in range(count):
        t = (i + 0.5) / count
        p = s.lerp(e, t)
        bolt(f"{name}_{i+1:02d}", p.x, p.y, p.z, material, col, r=r, h=h, axis=axis)


def handwheel(name, center, radius, axis, material, col, spokes=5, rim_mat=None):
    c = Vector(center)
    axis = axis.upper()
    rot = {"Z": (0.0, 0.0, 0.0), "Y": (math.pi / 2.0, 0.0, 0.0), "X": (0.0, math.pi / 2.0, 0.0)}[axis]
    torus(name + "_rim", radius, radius * 0.10, c.x, c.y, c.z, rim_mat or material, col, rot=rot, maj=32, minr=8)
    cyl(name + "_hub", radius * 0.17, radius * 0.30, c.x, c.y, c.z, material, col, rot=rot, seg=16)
    if axis == "Z":
        u, v = Vector((1, 0, 0)), Vector((0, 1, 0))
    elif axis == "Y":
        u, v = Vector((1, 0, 0)), Vector((0, 0, 1))
    else:
        u, v = Vector((0, 1, 0)), Vector((0, 0, 1))
    for i in range(spokes):
        a = 2.0 * math.pi * i / spokes
        p = c + radius * 0.92 * (math.cos(a) * u + math.sin(a) * v)
        cyl_between(f"{name}_spoke_{i+1}", c, p, radius * 0.045, material, col, seg=8)
    knob = c + radius * 0.92 * u
    sphere(name + "_knob", radius * 0.10, knob.x, knob.y, knob.z, material, col, seg=12, rings=6)


def caster(name, x, y, z, material, col, wheel_mat=None, size=0.06):
    box(name + "_bracket", size * 1.2, size * 1.2, size * 1.4, x, y, z + size * 0.8, material, col)
    cyl(name + "_wheel", size, size * 0.7, x, y, z + size * 0.5, wheel_mat or material, col,
        rot=(math.pi / 2.0, 0.0, 0.0), seg=16)


def text(name, body, size, x, y, z, material, col, normal=(0, -1, 0), up=(0, 0, 1),
         extrude=0.0015, align="CENTER"):
    cu = bpy.data.curves.new(name, type="FONT")
    cu.body = body
    cu.size = size
    cu.align_x = align
    cu.align_y = "CENTER"
    cu.extrude = extrude
    obj = bpy.data.objects.new(name, cu)
    obj.location = (x, y, z)
    col.objects.link(obj)
    if material is not None:
        cu.materials.append(material)
    orient(obj, normal, up)
    return obj


def orient(obj, normal, up=(0, 0, 1)):
    n = Vector(normal).normalized()
    u = Vector(up).normalized()
    x_axis = u.cross(n).normalized()
    u = n.cross(x_axis).normalized()
    rot = Matrix((x_axis, u, n)).transposed()
    obj.rotation_euler = rot.to_euler()


def grille(name, sx, sy, sz, x, y, z, material, col, count=6, axis="Y"):
    """Slotted vent grille made from thin slats."""
    if axis == "Y":
        step = sy / count
        for i in range(count):
            box(f"{name}_slat_{i+1}", sx * 0.92, step * 0.42, sz * 0.92,
                x, y - sy / 2 + step * (i + 0.5), z, material, col)
    else:
        step = sz / count
        for i in range(count):
            box(f"{name}_slat_{i+1}", sx * 0.92, sy * 0.92, step * 0.42,
                x, y, z - sz / 2 + step * (i + 0.5), material, col)


def pipe_run(name, points, radius, material, col, seg=10):
    return polyline_tube(name, points, radius, material, col, seg=seg)


def cable_run(name, points, radius, material, col):
    return polyline_tube(name, points, radius, material, col, seg=8)


# ----------------------------------------------------------------------------
# Render helpers
# ----------------------------------------------------------------------------

def aim_camera(camera, target):
    d = Vector(target) - camera.location
    camera.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def add_area_light(name, location, target, energy, size, color, col, size_y=None):
    data = bpy.data.lights.new(name, type="AREA")
    data.energy = energy
    data.color = color
    data.shape = "RECTANGLE"
    data.size = size
    if size_y is not None:
        data.size_y = size_y
    obj = bpy.data.objects.new(name, data)
    obj.location = location
    col.objects.link(obj)
    d = Vector(target) - Vector(location)
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return obj


def add_spot(name, location, target, energy, size, color, col, blend=0.3):
    data = bpy.data.lights.new(name, type="SPOT")
    data.energy = energy
    data.color = color
    data.spot_size = math.radians(size)
    data.spot_blend = blend
    obj = bpy.data.objects.new(name, data)
    obj.location = location
    col.objects.link(obj)
    d = Vector(target) - Vector(location)
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return obj
