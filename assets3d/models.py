"""Shared helpers for our own low-poly models. Units = studs, z up, origin = middle of the footprint on the floor,
FRONT = +y. A model is built from parts (chamfered boxes, tapered cylinders, sectors) joined into one mesh per
object, one flat colour per part from PAL. STYLE "soft" = 1-segment chamfer + smooth-by-angle; "hard" = flat facets."""
import bpy, bmesh, math
from mathutils import Vector, Matrix

STYLE = {"mode": "soft", "bevel": 0.07}
PAL = {  # sRGB hex, one shared palette so every asset sits in the same world
    "wood": "#b9783c", "wood_d": "#8a5528", "wood_l": "#d9a05f", "metal": "#4c5560", "wall": "#f1e4c8", "wall_d": "#d9c8a4",
    "gold": "#f0b928", "gold_d": "#c98f12", "red": "#c9382f", "red_d": "#8f2420", "cream": "#f6e7b8", "crust": "#d8934a",
    "cheese": "#f4c64a", "pepp": "#b8332a", "green": "#4fa85a", "green_d": "#3c8a4a", "green_l": "#74c46a", "trunk": "#8d5b34",
    "glass": "#8fcbea", "white": "#f4f4f0", "roof": "#b34a3a", "stone": "#a9aaa5", "door": "#2f4a7a", "door_l": "#46689f", "knob": "#e8c44a",
}
_mats = {}


def mat(key, metal=0.0):
    k = (key, metal)
    if k not in _mats:
        m = bpy.data.materials.new(key); m.use_nodes = True
        h = PAL[key].lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (c[0] ** 2.2, c[1] ** 2.2, c[2] ** 2.2, 1)
        b.inputs["Roughness"].default_value = 0.75 if not metal else 0.35
        b.inputs["Metallic"].default_value = metal
        _mats[k] = m
    return _mats[k]


def _obj(name, bm, mat_, loc=(0, 0, 0), rot=(0, 0, 0), bevel=True, parent=None):
    if bevel and STYLE["mode"] == "soft" and STYLE["bevel"] > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=STYLE["bevel"], segments=1, affect="EDGES", clamp_overlap=True)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); me.materials.append(mat_)
    ob.location, ob.rotation_euler = loc, tuple(math.radians(a) for a in rot)
    bpy.context.scene.collection.objects.link(ob)
    if parent: ob.parent = parent
    return ob


def box(name, size, loc, color, rot=(0, 0, 0), metal=0.0, bevel=True, base=False):
    """size = (x, y, z); loc = centre, or the middle of the bottom face when base=True"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    if base:
        loc = (loc[0], loc[1], loc[2] + size[2] / 2)
    return _obj(name, bm, mat(color, metal), loc, rot, bevel)


def cyl(name, r_bottom, r_top, h, loc, color, seg=8, rot=(0, 0, 0), metal=0.0, bevel=True, base=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r_bottom, radius2=r_top, depth=h)
    if base: loc = (loc[0], loc[1], loc[2] + h / 2)
    return _obj(name, bm, mat(color, metal), loc, rot, bevel)


def blob(name, r, loc, color, subdiv=1, squash=(1, 1, 1)):
    """faceted ico-sphere for foliage/rocks: always flat-shaded, no chamfer"""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=r)
    for v in bm.verts: v.co = Vector((v.co.x * squash[0], v.co.y * squash[1], v.co.z * squash[2]))
    o = _obj(name, bm, mat(color), loc, bevel=False)
    o["flat"] = True
    return o


def sector(name, r0, r1, a0, a1, h, loc, color, arc=3, rot=(0, 0, 0)):
    """flat annular sector (r0 = 0 gives a pizza wedge), angles in degrees, thickness h from z = 0"""
    bm = bmesh.new(); n = arc + 1
    pts = [(math.cos(math.radians(a0 + (a1 - a0) * i / arc)), math.sin(math.radians(a0 + (a1 - a0) * i / arc))) for i in range(n)]
    outer = [(x * r1, y * r1) for x, y in pts]
    inner = [(0.0, 0.0)] if r0 == 0 else [(x * r0, y * r0) for x, y in pts]
    loop = outer + (inner[::-1] if r0 else inner)
    lo = [bm.verts.new((x, y, 0)) for x, y in loop]; hi = [bm.verts.new((x, y, h)) for x, y in loop]
    m = len(loop)
    bm.faces.new(hi); bm.faces.new(lo[::-1])
    for i in range(m): bm.faces.new((lo[i], lo[(i + 1) % m], hi[(i + 1) % m], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return _obj(name, bm, mat(color), loc, rot, bevel=False)


def join(name, parts, flat=None):
    for o in bpy.data.objects: o.select_set(False)
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active; ob.name = name
    ob.data.transform(ob.matrix_world); ob.matrix_world = Matrix.Identity(4)   # origin back to world 0,0,0
    flat = (STYLE["mode"] == "hard") if flat is None else flat
    me = ob.data
    for p in me.polygons: p.use_smooth = not flat
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True)
    if not flat:
        try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
        except Exception: pass
    return ob


def tris(ob):
    return sum(len(p.vertices) - 2 for p in ob.data.polygons)


def prism(name, w, d, h, loc, color, base=True):
    """gable roof: ridge along x, triangle cross-section in y-z"""
    bm = bmesh.new()
    a = [bm.verts.new((-w / 2, -d / 2, 0)), bm.verts.new((-w / 2, d / 2, 0)), bm.verts.new((-w / 2, 0, h))]
    b = [bm.verts.new((w / 2, -d / 2, 0)), bm.verts.new((w / 2, d / 2, 0)), bm.verts.new((w / 2, 0, h))]
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i, j in ((0, 1), (1, 2), (2, 0)): bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return _obj(name, bm, mat(color), loc, bevel=True)
