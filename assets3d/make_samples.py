"""blender -b --python make_samples.py -- <assets3d dir>
Our own low-poly models, first batch (style test). Writes own/<name>.glb, own/library_own.json, own/sheet_A.png (bench
in two finishes next to the KayKit bench) and own/sheet_B.png (door set, throne, pizza + slice, tree, house)."""
import bpy, sys, os, json, math
from mathutils import Vector, Matrix

ROOT = sys.argv[sys.argv.index("--") + 1]
sys.path.insert(0, ROOT)
import models as M
from models import box, cyl, blob, sector, prism, join, tris

OUT = ROOT + "/own"; os.makedirs(OUT, exist_ok=True)
LIB = {}


def shift(objs, dx):
    for o in objs: o.location.x += dx


# ------------------------------------------------------------------ models (studs, front = +y, origin = floor middle)
def bench(tag):
    P = []
    for sx in (-2.4, 2.4):
        P.append(box("side", (0.34, 1.9, 1.25), (sx, 0, 0), "metal", base=True, metal=0.3))
        P.append(box("post", (0.34, 0.32, 2.5), (sx, -0.85, 1.25), "metal", base=True, metal=0.3))
    for y in (-0.6, 0.0, 0.6):
        P.append(box("seat", (5.3, 0.5, 0.2), (0, y, 1.25), "wood", base=True))
    for z in (1.9, 2.5, 3.1):
        P.append(box("back", (4.9, 0.18, 0.5), (0, -0.85, z), "wood", base=True))
    o = join("bench_" + tag, P)
    return o, dict(sit=[0, 0.05, 1.45], stand=[0, 2.2, 0])


def door_set(dx=0.0, open_deg=0.0, tag="closed"):
    W, H, T = 13.0, 9.6, 0.7
    OW, OH = 5.2, 7.4
    P = [box("wl", ((W - OW) / 2, T, H), (-(OW + (W - OW) / 2) / 2 - 0.0, 0, 0), "wall", base=True, bevel=False),
         box("wr", ((W - OW) / 2, T, H), ((OW + (W - OW) / 2) / 2, 0, 0), "wall", base=True, bevel=False),
         box("lintel", (OW, T, H - OH), (0, 0, OH), "wall", base=True, bevel=False)]
    for sx in (-1, 1):
        P.append(box("jamb", (0.25, 0.95, OH), (sx * (OW / 2 - 0.125), 0, 0), "wood", base=True))
        P.append(box("base", (3.9, 0.9, 0.45), (sx * 4.05, 0.06, 0), "wood_d", base=True))
    P.append(box("head", (OW, 0.95, 0.25), (0, 0, OH - 0.25), "wood", base=True))
    wall = join("door_wall_" + tag, P)
    # leaf: hinge on the right (+x) edge, built around the hinge so it swings about z
    hx = OW / 2 - 0.25 - 0.04
    L = 4.5
    Q = [box("leaf", (L, 0.3, 7.0), (hx - L / 2, 0.0, 0.03), "door", base=True),
         box("pan1", (L - 1.2, 0.1, 2.6), (hx - L / 2, 0.19, 0.5), "door_l", base=True),
         box("pan2", (L - 1.2, 0.1, 2.6), (hx - L / 2, 0.19, 3.6), "door_l", base=True),
         cyl("knob", 0.17, 0.17, 0.35, (hx - L + 0.5, 0.3, 3.3), "knob", seg=6, rot=(-90, 0, 0), metal=0.5, base=False)]
    leaf = join("door_leaf_" + tag, Q)
    leaf.data.transform(Matrix.Translation((-hx, 0, 0))); leaf.location = (hx, 0, 0)
    leaf.rotation_euler.z = math.radians(-open_deg)
    shift([wall, leaf], dx)
    return wall, leaf, dict(hinge=[hx, 0, 0], open_axis="z, negative angle swings toward +y", stand_front=[0, 2.0, 0], stand_back=[0, -2.0, 0], opening=[OW, OH])


def throne():
    P = [box("plinth", (4.2, 3.8, 0.25), (0, 0, 0), "gold_d", base=True),
         box("seat", (3.0, 2.7, 1.15), (0, 0.1, 0.25), "gold", base=True, metal=0.3),
         box("cushion", (2.5, 2.2, 0.2), (0, 0.25, 1.4), "red", base=True),
         box("back", (3.6, 0.6, 5.8), (0, -1.15, 0.25), "gold", base=True, metal=0.3),
         box("panel", (2.5, 0.12, 4.0), (0, -0.78, 1.8), "red_d", base=True)]
    for sx in (-1.75, 1.75):
        P.append(box("arm", (0.5, 2.7, 2.3), (sx, 0.1, 0.25), "gold", base=True, metal=0.3))
        P.append(cyl("knob", 0.34, 0.34, 0.3, (sx, 1.1, 2.55), "gold_d", seg=8, metal=0.3))
    for x, h in ((-1.4, 0.9), (0, 1.5), (1.4, 0.9)):
        P.append(cyl("spike", 0.42, 0.0, h, (x, -1.15, 6.05), "gold_d", seg=4, metal=0.3, bevel=False))
    o = join("throne", P)
    return o, dict(sit=[0, 0.25, 1.6], stand=[0, 3.6, 0], armrest_z=2.55)


def pizza():
    cheese, crust, pep = [], [], []
    slices = []
    for i in range(8):
        a0 = 67.5 + 45 * i
        parts = [sector("ch", 0, 1.0, a0, a0 + 45, 0.1, (0, 0, 0), "cheese", arc=2), sector("cr", 1.0, 1.22, a0, a0 + 45, 0.2, (0, 0, 0), "crust", arc=2)]
        am = math.radians(a0 + 22.5)
        parts.append(cyl("pp", 0.17, 0.17, 0.05, (0.62 * math.cos(am), 0.62 * math.sin(am), 0.1), "pepp", seg=6, bevel=False))
        slices.append(parts)
    whole = join("pizza", [p for s in slices[1:] for p in s], flat=True)
    sl = join("pizza_slice", slices[0], flat=True)
    sl.data.transform(Matrix.Translation((0, -0.6, 0)))              # footprint middle at origin; tip -y, crust +y
    return whole, sl, dict(grip=[0, 0.75, 0.1], grip_yaw=180, tip=[0, -0.6, 0.05], crust_edge=[0, 0.62, 0.1])


def tree():
    trunk = join("trunk", [cyl("t", 0.6, 0.35, 3.6, (0, 0, 0), "trunk", seg=6)], flat=True)
    cs = [blob("c1", 2.6, (0, 0, 5.3), "green", squash=(1, 1, 0.9)), blob("c2", 1.9, (1.5, 0.5, 4.4), "green_d"),
          blob("c3", 1.8, (-1.3, -0.6, 6.5), "green_l"), blob("c4", 1.7, (-1.2, 1.0, 4.3), "green_d")]
    can = join("canopy", cs, flat=True)
    can.parent = trunk
    return trunk, can


def house():
    P = [box("body", (16, 12, 7), (0, 0, 0), "wall", base=True, bevel=False),
         box("foot", (16.3, 12.3, 0.8), (0, 0, 0), "stone", base=True),
         box("chim", (1.4, 1.4, 3.4), (4.5, -2.5, 9.4), "stone", base=True),
         box("step", (4.6, 2.2, 0.5), (0, 6.9, 0), "stone", base=True),
         box("doorf", (3.4, 0.5, 6.0), (0, 6.1, 0.5), "white", base=True),
         box("door", (2.8, 0.3, 5.7), (0, 6.35, 0.5), "door", base=True),
         cyl("knob", 0.17, 0.17, 0.3, (0.9, 6.6, 3.3), "knob", seg=6, rot=(-90, 0, 0), base=False)]
    for sx in (-5, 5):
        P.append(box("winf", (3.4, 0.4, 3.4), (sx, 6.05, 2.2), "white", base=True))
        P.append(box("glass", (2.6, 0.5, 2.6), (sx, 6.1, 2.6), "glass", base=True))
    P.append(prism("roof", 17.6, 14.4, 5.0, (0, 0, 7.0), "roof"))
    o = join("house", P)
    return o


def lamp():
    P = [cyl("foot", 0.55, 0.38, 0.6, (0, 0, 0), "metal", seg=8, metal=0.3),
         cyl("pole", 0.15, 0.15, 6.2, (0, 0, 0.5), "metal", seg=6, metal=0.3),
         box("lantern", (1.0, 1.0, 1.3), (0, 0, 6.3), "cream", base=True),
         cyl("cap", 0.9, 0.15, 0.7, (0, 0, 7.6), "metal", seg=4, metal=0.3, bevel=False)]
    return join("lamp", P)


def bush():
    cs = [blob("b1", 1.4, (0, 0, 1.05), "green_d", squash=(1.3, 1, 0.75)), blob("b2", 1.1, (1.5, 0.4, 0.82), "green", squash=(1, 1, 0.75)),
          blob("b3", 1.0, (-1.4, -0.3, 0.75), "green_l", squash=(1, 1, 0.75))]
    return join("bush", cs, flat=True)


def fence():
    P = [box("rail1", (6.0, 0.2, 0.3), (0, -0.2, 0.7), "wood_l", base=True), box("rail2", (6.0, 0.2, 0.3), (0, -0.2, 1.8), "wood_l", base=True)]
    for x in (-2.9, 0.0, 2.9):
        P.append(box("post", (0.4, 0.4, 3.0), (x, -0.2, 0), "wood", base=True))
    for i in range(9):
        P.append(box("picket", (0.4, 0.15, 2.5), (-2.4 + i * 0.6, 0.0, 0.1), "white", base=True))
    return join("fence", P)


def bin_():
    P = [cyl("body", 0.75, 0.65, 2.0, (0, 0, 0), "green_d", seg=8), cyl("lid", 0.8, 0.8, 0.2, (0, 0, 2.0), "metal", seg=8, metal=0.3),
         box("flap", (0.9, 0.2, 0.2), (0, 0.55, 2.2), "metal", base=True, metal=0.3)]
    return join("bin", P)


def sofa():
    P = [box("leg", (0.4, 0.4, 0.4), (sx * 3.3, sy * 1.2, 0), "wood_d", base=True) for sx in (-1, 1) for sy in (-1, 1)]
    P += [box("body", (7.6, 3.0, 1.0), (0, 0, 0.4), "red_d", base=True),
          box("back", (6.0, 0.8, 2.3), (0, -1.1, 1.4), "red_d", base=True)]
    P += [box("arm", (0.9, 3.0, 2.2), (sx * 3.35, 0, 0.4), "red_d", base=True) for sx in (-1, 1)]
    for x in (-2.0, 0.0, 2.0):
        P.append(box("seat", (1.95, 2.3, 0.6), (x, 0.3, 1.4), "red", base=True))
        P.append(box("pillow", (1.9, 0.5, 1.5), (x, -0.65, 2.0), "red", base=True))
    return join("sofa", P), dict(sit_l=[-2.0, 0.3, 2.0], sit_m=[0.0, 0.3, 2.0], sit_r=[2.0, 0.3, 2.0])


def coffee_table():
    P = [box("top", (4.4, 2.4, 0.3), (0, 0, 1.4), "wood", base=True)]
    P += [box("leg", (0.35, 0.35, 1.4), (sx * 1.9, sy * 0.9, 0), "wood_d", base=True) for sx in (-1, 1) for sy in (-1, 1)]
    return join("coffee_table", P), dict(top_z=1.7)


def bookshelf():
    P = [box("side", (0.3, 1.2, 7.0), (sx * 1.85, 0, 0), "wood", base=True) for sx in (-1, 1)]
    P.append(box("back", (3.7, 0.15, 7.0), (0, -0.5, 0), "wood_d", base=True))
    for z in (0.0, 2.2, 4.4, 6.75):
        P.append(box("shelf", (3.7, 1.1, 0.25), (0, 0.05, z), "wood", base=True))
    cols = ("red", "green", "gold", "door_l", "cream")
    for r, z in enumerate((0.25, 2.45, 4.65)):
        for i in range(5):
            h = 1.5 + 0.2 * ((i * 3 + r) % 3)
            P.append(box("book", (0.45, 0.8, h), (-1.4 + i * 0.52, 0.0, z), cols[(i + r) % 5], base=True, bevel=False))
    return join("bookshelf", P)


def floor_lamp():
    P = [cyl("base", 0.8, 0.7, 0.25, (0, 0, 0), "metal", seg=8, metal=0.3), cyl("pole", 0.12, 0.12, 5.0, (0, 0, 0.2), "metal", seg=6, metal=0.3),
         cyl("shade", 1.0, 0.65, 1.5, (0, 0, 5.0), "cream", seg=8)]
    return join("floor_lamp", P)


def rug():
    P = [box("rug", (8.0, 5.5, 0.1), (0, 0, 0), "red_d", base=True, bevel=False), box("inner", (6.8, 4.3, 0.12), (0, 0, 0), "cream", base=True, bevel=False)]
    return join("rug", P, flat=True)


def window():
    P = [box("top", (3.8, 0.3, 0.3), (0, 0, 4.3), "white", base=True), box("bot", (3.8, 0.4, 0.3), (0, 0.05, 0), "white", base=True)]
    P += [box("side", (0.3, 0.3, 4.6), (sx * 1.75, 0, 0), "white", base=True) for sx in (-1, 1)]
    P += [box("glass", (3.3, 0.1, 4.0), (0, -0.05, 0.3), "glass", base=True, bevel=False), box("mull_v", (0.15, 0.2, 4.0), (0, 0, 0.3), "white", base=True, bevel=False),
          box("mull_h", (3.3, 0.2, 0.15), (0, 0, 2.2), "white", base=True, bevel=False)]
    return join("window", P)


def painting():
    P = [box("frame", (2.8, 0.2, 2.0), (0, 0, 0), "wood_d", base=True), box("sky", (2.4, 0.1, 0.85), (0, 0.1, 0.7), "glass", base=True, bevel=False),
         box("land", (2.4, 0.1, 0.7), (0, 0.1, 0.15 + 0.1), "green_l", base=True, bevel=False)]
    return join("painting", P)


def locker():
    P = [box("body", (1.6, 1.4, 7.0), (0, 0, 0), "door", base=True), box("door", (1.4, 0.1, 6.6), (0, 0.72, 0.2), "door_l", base=True, bevel=False)]
    P += [box("slit", (1.0, 0.05, 0.12), (0, 0.8, 5.7 + i * 0.3), "metal", base=True, bevel=False) for i in range(3)]
    P.append(box("handle", (0.12, 0.15, 0.6), (0.4, 0.82, 3.3), "knob", base=True, metal=0.5))
    return join("locker", P)


def clock():
    P = [cyl("ring", 1.35, 1.35, 0.2, (0, 0, 1.35), "metal", seg=12, rot=(-90, 0, 0), base=False, metal=0.3),
         cyl("face", 1.15, 1.15, 0.25, (0, 0.03, 1.35), "cream", seg=12, rot=(-90, 0, 0), base=False, bevel=False),
         box("hour", (0.1, 0.08, 0.75), (0, 0.17, 1.35 + 0.3), "metal", bevel=False), box("min", (0.55, 0.08, 0.1), (0.25, 0.17, 1.35), "metal", bevel=False)]
    return join("clock", P)


def noticeboard():
    P = [box("frame", (5.0, 0.25, 3.2), (0, 0, 0), "wood_l", base=True), box("cork", (4.6, 0.2, 2.8), (0, 0.1, 0.2), "crust", base=True, bevel=False)]
    for i, (x, z, c) in enumerate(((-1.5, 1.4, "white"), (-0.3, 1.0, "cream"), (1.0, 1.5, "white"), (1.6, 0.6, "gold"), (-1.2, 0.5, "red"))):
        P.append(box("paper", (0.9, 0.05, 1.1), (x, 0.22, z), c, base=True, bevel=False))
    return join("noticeboard", P)


def hydrant():
    P = [cyl("base", 0.65, 0.55, 0.3, (0, 0, 0), "metal", seg=8), cyl("body", 0.5, 0.45, 1.5, (0, 0, 0.3), "red", seg=8),
         cyl("cap", 0.6, 0.3, 0.45, (0, 0, 1.8), "red_d", seg=8),
         cyl("nz1", 0.2, 0.2, 0.6, (0.7, 0, 1.2), "red_d", seg=6, rot=(0, 90, 0), base=False), cyl("nz2", 0.2, 0.2, 0.6, (-0.7, 0, 1.2), "red_d", seg=6, rot=(0, 90, 0), base=False)]
    return join("hydrant", P)


def car():
    P = [box("body", (9.0, 4.0, 1.5), (0, 0, 0.8), "red", base=True), box("cabin", (5.0, 3.5, 1.3), (-0.6, 0, 2.3), "glass", base=True),
         box("roof", (5.3, 3.7, 0.25), (-0.6, 0, 3.6), "red", base=True), box("hood", (2.2, 3.9, 0.3), (3.3, 0, 2.2), "red", base=True)]
    P += [cyl("wheel", 0.95, 0.95, 0.7, (sx * 2.9, sy * 1.85, 0.95), "metal", seg=8, rot=(90, 0, 0), base=False, bevel=False) for sx in (-1, 1) for sy in (-1, 1)]
    P += [box("light", (0.15, 0.8, 0.45), (4.55, sy * 1.3, 1.4), "cream", base=True, bevel=False) for sy in (-1, 1)]
    P.append(box("bumper", (0.3, 3.9, 0.4), (4.45, 0, 0.55), "metal", base=True, metal=0.3))
    return join("car", P)


# ------------------------------------------------------------------ build + sheet
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    M._mats.clear()


def kaykit_bench():
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=ROOT + "/_src/KayKit-City-Builder-Bits-1.0/addons/kaykit_city_builder_bits/Assets/gltf/bench.gltf")
    objs = [o for o in bpy.data.objects if o not in before and o.name in bpy.context.view_layer.objects]
    root = bpy.data.objects.new("kk", None); bpy.context.scene.collection.objects.link(root)
    for o in objs:
        if o.parent is None or o.parent.name not in bpy.context.view_layer.objects: o.parent = root
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type == "MESH" for c in o.bound_box]
    k = 5.4 / (max(p.x for p in pts) - min(p.x for p in pts))
    root.scale = (k, k, k); root.rotation_euler.z = math.pi; bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type == "MESH" for c in o.bound_box]
    c = Vector((sum(p.x for p in pts) / len(pts), sum(p.y for p in pts) / len(pts), min(p.z for p in pts)))
    root.location = (-c.x, -c.y, -c.z)
    return [root] + objs


def export(name, objs, zero=False):
    """zero=True: export with the object's own location/rotation cleared (door leaf: hinge = origin)"""
    saved = [(o, o.location.copy(), o.rotation_euler.copy()) for o in objs] if zero else []
    for o, _, _ in saved: o.location, o.rotation_euler = (0, 0, 0), (0, 0, 0)
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=OUT + "/own_%s.glb" % name, use_selection=True, export_apply=True)
    for o, l, r in saved: o.location, o.rotation_euler = l, r


def render(items, path, maxh, ben=True, gap=6.0, vpad=9.0, el_deg=16):
    """items: [(label, [objects], width)] laid out left to right with Ben beside each"""
    import importlib; sys.path.insert(0, os.path.dirname(ROOT) + "/blender")
    import rbx_import
    av = rbx_import.import_avatar(os.path.dirname(ROOT) + "/assets/avatars_classic/ben")
    col = av["collection"]; sc = bpy.context.scene
    x = 0.0; cents = []
    for label, objs, w, sock in items:
        cx = -(x + (3.0 if ben else 0.5) + w / 2)          # lay out toward -x so the camera (right-front) reads left to right
        shift([o for o in objs if o.parent is None], cx)
        if ben:
            inst = bpy.data.objects.new("ben", None); inst.instance_type = "COLLECTION"; inst.instance_collection = col
            inst.location = (cx + w / 2 + 2.0, 0, 0); sc.collection.objects.link(inst)   # Ben faces +y, like the engine camera side
        t = bpy.data.curves.new("t", "FONT"); t.body = label; t.size = 1.0 if ben else 0.35; t.align_x = "CENTER"
        yaw = math.radians(20)
        to = bpy.data.objects.new("t", t); to.location = (cx - 0.8, 8.0 if ben else 2.5, 0); to.rotation_euler = (math.radians(90), 0, math.pi - yaw); sc.collection.objects.link(to)
        m = bpy.data.materials.new("tm"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0, 0, 0, 1); t.materials.append(m)
        for key, colr in (("sit", (0, 1, 0, 1)), ("grip", (1, 0, 0, 1))):
            if key in (sock or {}):
                p = sock[key]
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(cx + p[0], p[1], p[2]))
                sp = bpy.context.object; mm = bpy.data.materials.new("d"); mm.use_nodes = True
                for k_, v_ in (("Base Color", colr), ("Emission Color", colr), ("Emission Strength", 1.0)): mm.node_tree.nodes["Principled BSDF"].inputs[k_].default_value = v_
                sp.data.materials.append(mm)
        x += w + gap
    bpy.context.view_layer.layer_collection.children[col.name].exclude = True
    bpy.ops.mesh.primitive_plane_add(size=1, location=(-x / 2, 0, -0.01)); fl = bpy.context.object; fl.scale = (x + 60, 120, 1)
    m = bpy.data.materials.new("floor"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.8, 0.84, 0.82, 1); fl.data.materials.append(m)
    W = x + (8 if ben else 2); el, yaw = math.radians(el_deg), math.radians(20)
    cam = bpy.data.cameras.new("c"); cam.type = "ORTHO"; cam.ortho_scale = W
    co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
    tgt = Vector((-(x / 2 + (1.5 if ben else 0.3)), 0, maxh * 0.45))
    d = Vector((math.sin(yaw) * math.cos(el), math.cos(yaw) * math.cos(el), math.sin(el)))
    co.location = tgt + d * 90; co.rotation_euler = (math.radians(90) - el, 0, math.pi - yaw)
    sun = bpy.data.lights.new("s", "SUN"); sun.energy = 2.4
    so = bpy.data.objects.new("s", sun); so.rotation_euler = (math.radians(55), math.radians(8), math.radians(-35)); sc.collection.objects.link(so)
    w = bpy.data.worlds.new("w"); w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.86, 0.9, 0.94, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.75
    sc.world = w
    try: sc.render.engine = "BLENDER_EEVEE"
    except Exception: sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.render.resolution_x = 2400; sc.render.resolution_y = int((maxh + vpad) / W * 2400)
    sc.view_settings.view_transform = "Standard"; sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def sheet_A():
    reset(); items = []
    for tag, mode in (("hard", "hard"), ("soft", "soft")):
        M.STYLE["mode"] = mode
        o, s = bench(tag)
        items.append(("bench %s  %d tris" % (tag, tris(o)), [o], 5.6, s))
        if tag == "soft": export("bench", [o]); LIB["bench"] = dict(size_studs=[5.4, 2.0, 3.75], tris=tris(o), sockets=s)
    items.append(("KayKit bench (for comparison)", kaykit_bench(), 5.6, None))
    render(items, OUT + "/sheet_A.png", 4.5)


def sheet_B():
    reset(); M.STYLE["mode"] = "soft"; items = []
    w1, l1, s = door_set(0, 0, "closed"); items.append(("door set, closed  %d+%d tris" % (tris(w1), tris(l1)), [w1, l1], 10.0, None))
    w2, l2, _ = door_set(0, 80, "open"); items.append(("same door, swung open 80 deg", [w2, l2], 10.0, None))
    export("door_wall", [w1]); export("door_leaf", [l1], zero=True); LIB["door_set"] = dict(size_studs=[13, 0.95, 9.6], tris=tris(w1) + tris(l1), sockets=s)
    th, s = throne(); items.append(("throne  %d tris" % tris(th), [th], 4.4, s)); export("throne", [th]); LIB["throne"] = dict(size_studs=[4.2, 3.8, 7.5], tris=tris(th), sockets=s)
    render(items, OUT + "/sheet_B.png", 9.5)


def sheet_C():
    reset(); M.STYLE["mode"] = "soft"; items = []
    pz, sl, s = pizza()
    export("pizza", [pz]); export("pizza_slice", [sl]); LIB["pizza_slice"] = dict(size_studs=[1.0, 1.2, 0.2], tris=tris(sl), sockets=s)
    render([("pizza (7 of 8)  %d tris" % tris(pz), [pz], 2.6, None), ("slice  %d tris" % tris(sl), [sl], 1.6, s)], OUT + "/sheet_D.png", 0.8, ben=False, gap=1.2, vpad=3.0, el_deg=40)
    reset(); M.STYLE["mode"] = "soft"; items = []
    tr, can = tree(); items.append(("tree  %d tris" % (tris(tr) + tris(can)), [tr, can], 5.0, None)); export("tree", [tr, can]); LIB["tree"] = dict(size_studs=[5.5, 5.0, 8.4], tris=tris(tr) + tris(can), sockets={})
    ho = house(); items.append(("house  %d tris" % tris(ho), [ho], 17.0, None)); export("house", [ho]); LIB["house"] = dict(size_studs=[17.6, 14.4, 12], tris=tris(ho), sockets={})
    render(items, OUT + "/sheet_C.png", 12.5, vpad=10.0)


def sheet_E():
    reset(); M.STYLE["mode"] = "soft"; items = []
    for key, fn, sz, w in (("lamp", lamp, [1.8, 1.8, 8.3], 2.4), ("bush", bush, [4.4, 2.8, 2.2], 5.0), ("fence", fence, [6.0, 0.4, 3.1], 6.4), ("bin", bin_, [1.7, 1.7, 2.5], 2.2)):
        o = fn(); items.append(("%s  %d tris" % (key, tris(o)), [o], w, None)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets={})
    render(items, OUT + "/sheet_E.png", 8.5)


def sheet_F():
    reset(); M.STYLE["mode"] = "soft"
    rows = (("sofa", sofa, [7.6, 3.2, 3.6], 7.8, True), ("coffee_table", coffee_table, [4.4, 2.4, 1.7], 4.6, True), ("bookshelf", bookshelf, [4.0, 1.2, 7.0], 4.2, False),
            ("floor_lamp", floor_lamp, [2.0, 2.0, 6.5], 2.2, False), ("rug", rug, [8.0, 5.5, 0.14], 8.2, False), ("window", window, [3.8, 0.4, 4.6], 4.0, False),
            ("painting", painting, [2.8, 0.2, 2.0], 3.0, False))
    items = []
    for key, fn, sz, w, sk in rows:
        r = fn(); o, sock = (r if isinstance(r, tuple) else (r, {}))
        items.append(("%s  %d tris" % (key, tris(o)), [o], w, None)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets=sock)
    render(items, OUT + "/sheet_F.png", 7.5)
    reset(); M.STYLE["mode"] = "soft"
    rows = (("locker", locker, [1.6, 1.5, 7.0], 2.0), ("clock", clock, [2.7, 0.4, 2.7], 2.8), ("noticeboard", noticeboard, [5.0, 0.4, 3.2], 5.2),
            ("hydrant", hydrant, [1.8, 1.3, 2.4], 2.0), ("car", car, [9.2, 4.2, 3.9], 9.4))
    items = []
    for key, fn, sz, w in rows:
        o = fn(); items.append(("%s  %d tris" % (key, tris(o)), [o], w, None)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets={})
    render(items, OUT + "/sheet_G.png", 7.5)



# ------------------------------------------------------------------ batch 2: story props (furniture + held items)
M.PAL.update({"teddy": "#c68a52", "teddy_l": "#e6b983", "choc": "#5a3a22", "paper": "#f4f0e2", "blue": "#3d6fb5", "pink": "#e58fb0",
              "sheet": "#8fb7e8", "tray": "#8a96a3", "black": "#26282c", "ink": "#2b3a8a"})


def bed():
    P = [box("frame", (7.4, 4.6, 1.35), (0, 0, 0), "wood_d", base=True), box("matt", (7.0, 4.2, 0.9), (0, 0, 1.35), "white", base=True),
         box("head", (0.5, 4.6, 3.2), (-3.75, 0, 0), "wood", base=True), box("foot", (0.4, 4.6, 1.6), (3.75, 0, 0), "wood", base=True),
         box("blanket", (4.6, 4.3, 0.35), (1.1, 0, 2.25), "sheet", base=True), box("pillow", (1.5, 3.0, 0.5), (-2.8, 0, 2.25), "cream", base=True)]
    return join("bed", P), dict(top_z=2.6, head_x=-2.8)


def nightstand():
    P = [box("body", (2.0, 1.8, 2.0), (0, 0, 0.3), "wood", base=True), box("drawer", (1.6, 0.1, 0.8), (0, 0.9, 1.2), "wood_d", base=True, bevel=False),
         box("knob", (0.25, 0.15, 0.25), (0, 1.0, 1.5), "knob", base=True, metal=0.5)]
    P += [box("leg", (0.3, 0.3, 0.3), (sx * 0.8, sy * 0.7, 0), "wood_d", base=True) for sx in (-1, 1) for sy in (-1, 1)]
    return join("nightstand", P)


def wardrobe():
    P = [box("body", (4.4, 1.9, 7.0), (0, 0, 0), "wood", base=True), box("dl", (2.0, 0.12, 6.3), (-1.05, 0.95, 0.35), "wood_l", base=True, bevel=False),
         box("dr", (2.0, 0.12, 6.3), (1.05, 0.95, 0.35), "wood_l", base=True, bevel=False), box("top", (4.7, 2.1, 0.3), (0, 0, 7.0), "wood_d", base=True)]
    P += [box("knob", (0.25, 0.2, 0.7), (sx * 0.3, 1.05, 3.0), "knob", base=True, metal=0.5) for sx in (-1, 1)]
    return join("wardrobe", P)


def table():
    P = [box("top", (7.0, 3.2, 0.35), (0, 0, 2.3), "wood_l", base=True)]
    P += [box("leg", (0.4, 0.4, 2.3), (sx * 3.1, sy * 1.2, 0), "wood_d", base=True) for sx in (-1, 1) for sy in (-1, 1)]
    return join("table", P), dict(top_z=2.65)


def chair():
    P = [box("seat", (1.9, 1.9, 0.3), (0, 0.1, 1.5), "wood_l", base=True), box("back", (1.9, 0.3, 2.2), (0, -0.85, 1.6), "wood", base=True)]
    P += [box("leg", (0.3, 0.3, 1.5), (sx * 0.7, sy * 0.8 + 0.1, 0), "wood_d", base=True) for sx in (-1, 1) for sy in (-1, 1)]
    return join("chair", P), dict(sit=[0, 0.1, 1.8])


def night_light():
    P = [box("plug", (0.55, 0.3, 0.7), (0, 0, 0), "white", base=True), box("bulb", (0.35, 0.18, 0.4), (0, 0.2, 0.15), "gold", base=True, bevel=False)]
    return join("night_light", P)


def laptop():
    P = [box("base", (2.4, 1.6, 0.14), (0, 0, 0), "metal", base=True, metal=0.3), box("keys", (2.0, 0.9, 0.04), (0, 0.2, 0.14), "black", base=True, bevel=False),
         box("scr", (2.4, 0.12, 1.6), (0, -0.78, 0.1), "metal", base=True, metal=0.3, rot=(-12, 0, 0)), box("glass", (2.1, 0.05, 1.3), (0, -0.68, 0.3), "glass", base=True, bevel=False, rot=(-12, 0, 0))]
    return join("laptop", P)


def bike():
    P = []
    for y in (-1.7, 1.7):
        P.append(cyl("tyre", 1.3, 1.3, 0.22, (0, y, 1.3), "black", seg=10, rot=(0, 90, 0), base=False, bevel=False))
        P.append(cyl("rim", 0.95, 0.95, 0.3, (0, y, 1.3), "metal", seg=10, rot=(0, 90, 0), base=False, bevel=False, metal=0.3))
    P += [box("bar1", (0.18, 3.0, 0.2), (0, 0.1, 1.6), "red", rot=(-18, 0, 0)), box("bar2", (0.18, 2.2, 0.2), (0, -0.1, 2.3), "red"),
          box("fork", (0.18, 0.25, 1.9), (0, 1.55, 0.6), "red", base=True), box("stem", (0.15, 0.15, 1.0), (0, 1.6, 2.1), "metal", base=True, metal=0.3),
          box("handle", (1.5, 0.2, 0.2), (0, 1.6, 3.0), "black"), box("seat", (0.5, 1.0, 0.25), (0, -1.0, 2.9), "black"), box("post", (0.15, 0.15, 0.8), (0, -0.95, 2.2), "metal", base=True, metal=0.3)]
    return join("bike", P), dict(seat=[0, -1.0, 3.0])


def sneakers():
    P = []
    for sx in (-0.5, 0.5):
        P.append(box("sole", (0.8, 2.0, 0.25), (sx, 0, 0), "white", base=True)); P.append(box("upper", (0.75, 1.3, 0.55), (sx, -0.25, 0.25), "red", base=True))
        P.append(box("toe", (0.72, 0.7, 0.35), (sx, 0.65, 0.25), "cream", base=True))
    return join("sneakers", P), dict(grip=[0, 0, 0.4])


def marker():
    P = [cyl("body", 0.24, 0.24, 1.7, (0, 0, 0), "ink", seg=6), cyl("tip", 0.24, 0.07, 0.4, (0, 0, 1.7), "black", seg=6), cyl("cap", 0.27, 0.27, 0.5, (0, 0, -0.3), "red", seg=6)]
    return join("marker", P), dict(grip=[0, 0, 0.7])


def ticket():
    P = [box("card", (1.3, 0.7, 0.05), (0, 0, 0), "gold", base=True, bevel=False), box("stripe", (1.3, 0.16, 0.07), (0, -0.15, 0), "red", base=True, bevel=False),
         box("hole1", (0.18, 0.18, 0.08), (-0.45, 0.15, 0), "paper", base=True, bevel=False), box("hole2", (0.18, 0.18, 0.08), (0.45, 0.15, 0), "paper", base=True, bevel=False)]
    return join("ticket", P, flat=True), dict(grip=[0, 0, 0.0])


def tray():
    P = [box("base", (2.0, 1.5, 0.12), (0, 0, 0), "tray", base=True), box("rimf", (2.0, 0.1, 0.25), (0, 0.7, 0), "tray", base=True), box("rimb", (2.0, 0.1, 0.25), (0, -0.7, 0), "tray", base=True),
         box("riml", (0.1, 1.5, 0.25), (-0.95, 0, 0), "tray", base=True), box("rimr", (0.1, 1.5, 0.25), (0.95, 0, 0), "tray", base=True),
         box("roll", (0.7, 0.4, 0.3), (-0.4, 0.2, 0.12), "crust", base=True), box("apple", (0.4, 0.4, 0.4), (0.5, 0.2, 0.12), "red", base=True), box("milk", (0.35, 0.35, 0.6), (0.4, -0.35, 0.12), "white", base=True)]
    return join("tray", P), dict(grip=[0, 0, 0.0])


def mailbag():
    P = [box("body", (1.6, 0.7, 1.3), (0, 0, 0), "wood_d", base=True), box("flap", (1.6, 0.8, 0.12), (0, 0, 1.2), "wood", base=True),
         box("strapl", (0.12, 0.12, 0.9), (-0.45, 0, 1.3), "wood", base=True), box("strapr", (0.12, 0.12, 0.9), (0.45, 0, 1.3), "wood", base=True),
         box("strapt", (0.9, 0.12, 0.12), (0, 0, 2.15), "wood", base=True), box("letter", (0.7, 0.05, 0.5), (0, 0.4, 0.75), "paper", base=True, bevel=False)]
    return join("mailbag", P), dict(grip=[0, 0, 2.2])


def bread():
    P = [box("loaf", (1.2, 0.6, 0.45), (0, 0, 0), "crust", base=True), blob("dome", 0.42, (0, 0, 0.5), "crust", squash=(1.45, 0.75, 0.6)), box("cut", (0.9, 0.08, 0.05), (0, 0, 0.9), "wood_l", base=True, bevel=False)]
    return join("bread", P), dict(grip=[0, 0, 0.0])


def mug():
    P = [cyl("cup", 0.42, 0.38, 0.8, (0, 0, 0), "white", seg=8), cyl("tea", 0.36, 0.36, 0.05, (0, 0, 0.78), "choc", seg=8, bevel=False),
         box("handle", (0.14, 0.5, 0.45), (0.0, 0.58, 0.18), "white", base=True, bevel=False)]
    return join("mug", P), dict(grip=[0, 0, 0.3])


def cookie():
    P = [cyl("c", 0.38, 0.38, 0.14, (0, 0, 0), "crust", seg=8)]
    P += [box("chip", (0.1, 0.1, 0.05), (0.16 * i - 0.1, 0.12 * (i % 2) - 0.05, 0.14), "choc", base=True, bevel=False) for i in range(3)]
    return join("cookie", P, flat=True), dict(grip=[0, 0, 0.0])


def cake():
    P = [cyl("l1", 1.15, 1.15, 0.7, (0, 0, 0), "cream", seg=10), cyl("l2", 0.95, 0.95, 0.65, (0, 0, 0.7), "pink", seg=10), cyl("top", 0.97, 0.97, 0.12, (0, 0, 1.35), "white", seg=10),
         cyl("candle", 0.07, 0.07, 0.45, (0, 0, 1.47), "blue", seg=5, bevel=False), cyl("flame", 0.1, 0.0, 0.25, (0, 0, 1.92), "gold", seg=5, bevel=False), blob("cherry", 0.18, (0.5, 0.2, 1.55), "red")]
    return join("cake", P), dict(grip=[0, 0, 0.0])


def teddy():
    P = [blob("body", 0.5, (0, 0, 0.55), "teddy", squash=(1, 0.85, 1.05)), blob("head", 0.38, (0, 0, 1.25), "teddy"), blob("snout", 0.18, (0, 0.3, 1.18), "teddy_l"),
         blob("earl", 0.14, (-0.28, 0, 1.55), "teddy"), blob("earr", 0.14, (0.28, 0, 1.55), "teddy"), blob("legl", 0.2, (-0.28, 0.12, 0.2), "teddy"), blob("legr", 0.2, (0.28, 0.12, 0.2), "teddy"),
         blob("arml", 0.16, (-0.55, 0.1, 0.65), "teddy"), blob("armr", 0.16, (0.55, 0.1, 0.65), "teddy"), blob("eye", 0.05, (-0.13, 0.33, 1.32), "black", subdiv=0), blob("eye2", 0.05, (0.13, 0.33, 1.32), "black", subdiv=0)]
    return join("teddy", P, flat=True), dict(grip=[0, 0, 0.6])


def rope():
    P = [cyl("r", 0.16, 0.16, 4.2, (0, 0, 0), "cream", seg=6, rot=(-90, 0, 0), base=False), blob("knot", 0.3, (0, 2.1, 0), "wood_l", subdiv=1), box("tassel", (0.3, 0.3, 0.8), (0, 2.1, -0.6), "red", bevel=False)]
    return join("rope", P, flat=True), dict(grip=[0, -1.5, 0.0])


def bell_tower():
    P = [box("base", (5.8, 5.8, 8.0), (0, 0, 0), "stone", base=True), box("belt", (6.2, 6.2, 0.5), (0, 0, 8.0), "stone", base=True),
         box("shaft", (4.6, 4.6, 4.6), (0, 0, 8.5), "wall", base=True), box("belfry", (5.0, 5.0, 3.6), (0, 0, 13.1), "wall_d", base=True), prism("roof", 6.0, 6.0, 3.4, (0, 0, 16.7), "roof")]
    for sy, rot in ((1, 0), (-1, 0)):
        P.append(cyl("ring", 1.3, 1.3, 0.25, (0, sy * 2.32, 10.8), "black", seg=12, rot=(90, 0, 0), base=False, bevel=False))
        P.append(cyl("face", 1.05, 1.05, 0.3, (0, sy * 2.36, 10.8), "white", seg=12, rot=(90, 0, 0), base=False, bevel=False))
        P.append(box("hand1", (0.12, 0.3, 0.8), (0, sy * 2.5, 10.8 + 0.4), "black", bevel=False)); P.append(box("hand2", (0.6, 0.3, 0.12), (0.3, sy * 2.5, 10.8), "black", bevel=False))
        P.append(box("arch", (2.4, 0.3, 2.4), (0, sy * 2.55, 13.5), "black", base=True, bevel=False))
    for sx in (-1, 1):
        P.append(box("archs", (0.3, 2.4, 2.4), (sx * 2.55, 0, 13.5), "black", base=True, bevel=False))
    P += [cyl("bell", 0.9, 0.5, 1.3, (0, 0, 13.6), "gold", seg=8, metal=0.3), box("door", (1.6, 0.2, 3.2), (0, 2.95, 0), "door", base=True, bevel=False)]
    return join("bell_tower", P)


def sheet_H():
    reset(); M.STYLE["mode"] = "soft"
    rows = (("bed", bed, [7.4, 4.6, 3.2], 7.6), ("nightstand", nightstand, [2.0, 1.8, 2.3], 2.2), ("wardrobe", wardrobe, [4.7, 2.1, 7.3], 4.9), ("table", table, [7.0, 3.2, 2.65], 7.2),
            ("chair", chair, [1.9, 1.9, 3.8], 2.1), ("night_light", night_light, [0.55, 0.3, 0.7], 0.8), ("laptop", laptop, [2.4, 1.6, 1.9], 2.6), ("bike", bike, [0.5, 4.6, 3.4], 1.2))
    items = []
    for key, fn, sz, w in rows:
        r = fn(); o, sock = (r if isinstance(r, tuple) else (r, {}))
        items.append(("%s  %d tris" % (key, tris(o)), [o], w, None)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets=sock)
    render(items, OUT + "/sheet_H.png", 7.8, ben=False, gap=1.6, vpad=3.0)
    reset(); M.STYLE["mode"] = "soft"
    rows = (("sneakers", sneakers, [1.6, 2.0, 0.8]), ("marker", marker, [0.54, 0.54, 2.4]), ("ticket", ticket, [1.3, 0.7, 0.07]), ("tray", tray, [2.0, 1.5, 0.7]), ("mailbag", mailbag, [1.6, 0.8, 2.3]),
            ("bread", bread, [1.2, 0.6, 0.9]), ("mug", mug, [0.9, 1.1, 0.8]), ("cookie", cookie, [0.76, 0.76, 0.2]), ("cake", cake, [2.3, 2.3, 2.1]), ("teddy", teddy, [1.1, 0.9, 1.6]),
            ("rope", rope, [0.6, 5.0, 0.6]), ("bell_tower", bell_tower, [6.2, 6.2, 20.1]))
    items = []
    for key, fn, sz in rows:
        r = fn(); o, sock = (r if isinstance(r, tuple) else (r, {}))
        items.append(("%s  %d" % (key, tris(o)), [o], max(sz[0], 1.4) + 0.4 if key != "rope" else 1.6, sock)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets=sock)
    render(items, OUT + "/sheet_I.png", 20.5, ben=False, gap=1.0, vpad=3.0, el_deg=24)


# ---- batch 3 (story "The Block List"): ceremony + courthouse + hand items --------------------------------------------
M.PAL.update({"marble": "#e6e1d3", "marble_d": "#c9c3b2", "petal": "#f2b8c6", "petal_w": "#fbf6ee", "screen": "#5ab0ff", "plum": "#6b3f5e"})


def wedding_chair():
    P = [box("seat", (1.7, 1.7, 0.22), (0, 0.1, 1.55), "paper", base=True), box("back", (1.7, 0.2, 1.7), (0, -0.78, 1.77), "white", base=True),
         box("rail", (1.9, 0.26, 0.22), (0, -0.78, 3.3), "white", base=True)]
    P += [box("leg", (0.22, 0.22, 1.55), (sx * 0.7, sy * 0.7 + 0.1, 0), "white", base=True) for sx in (-1, 1) for sy in (-1, 1)]
    return join("wedding_chair", P), dict(sit=[0, 0.1, 1.8])


def flower_arch():
    P = [cyl("postl", 0.32, 0.32, 9.0, (-3.7, 0, 0), "white", seg=8), cyl("postr", 0.32, 0.32, 9.0, (3.7, 0, 0), "white", seg=8),
         box("beam", (8.4, 0.5, 0.5), (0, 0, 9.0), "white", base=True), box("cl", (1.6, 0.5, 0.45), (-3.3, 0, 8.45), "white", rot=(0, 45, 0)), box("cr", (1.6, 0.5, 0.45), (3.3, 0, 8.45), "white", rot=(0, -45, 0))]
    for i, (x, z, r, c) in enumerate(((-3.7, 8.3, 0.75, "petal"), (-3.9, 6.6, 0.6, "petal_w"), (-3.5, 4.8, 0.55, "green_l"), (3.7, 8.3, 0.75, "petal"), (3.9, 6.6, 0.6, "petal_w"), (3.5, 4.8, 0.55, "green_l"),
                                        (-2.0, 9.4, 0.65, "petal_w"), (0.0, 9.75, 0.8, "petal"), (2.0, 9.4, 0.65, "petal_w"), (-1.0, 9.6, 0.55, "green_l"), (1.0, 9.6, 0.55, "green_l"), (-3.7, 9.4, 0.7, "green_l"), (3.7, 9.4, 0.7, "green_l"))):
        P.append(blob("fl%d" % i, r, (x, 0.15, z), c, subdiv=1))
    return join("flower_arch", P), {}


def courthouse():
    P = [box("t1", (32.0, 10.0, 0.6), (0, 0, 0), "marble_d", base=True), box("t2", (28.0, 8.0, 0.6), (0, -1.0, 0.6), "marble", base=True), box("t3", (25.0, 6.0, 0.6), (0, -2.0, 1.2), "marble_d", base=True),
         box("body", (22.0, 3.4, 12.0), (0, -4.3, 1.8), "stone", base=True), box("door", (4.4, 0.3, 7.2), (0, -2.55, 1.8), "door", base=True), box("doorf", (5.2, 0.35, 0.5), (0, -2.55, 9.0), "marble_d", base=True),
         box("knob", (0.3, 0.2, 0.3), (1.3, -2.35, 5.2), "knob", base=True, bevel=False), box("winl", (2.6, 0.3, 5.0), (-7.4, -2.55, 3.6), "glass", base=True), box("winr", (2.6, 0.3, 5.0), (7.4, -2.55, 3.6), "glass", base=True),
         box("entab", (23.0, 4.2, 1.7), (0, -2.9, 13.8), "marble_d", base=True), prism("ped", 23.0, 4.4, 3.2, (0, -2.9, 15.5), "marble"), box("seal", (2.2, 0.3, 2.2), (0, -0.8, 15.6), "gold", base=True)]
    P += [cyl("col%d" % i, 0.65, 0.55, 12.0, (-9.0 + i * 3.6, -1.0, 1.8), "marble", seg=8) for i in range(6)]
    P += [box("capi%d" % i, (1.5, 1.5, 0.5), (-9.0 + i * 3.6, -1.0, 13.3), "marble_d", base=True) for i in range(6)]
    return join("courthouse", P), {}


def stage():
    P = [box("deck", (26.0, 8.0, 1.4), (0, 0, 0), "wood_d", base=True), box("trim", (26.2, 0.3, 0.5), (0, 4.0, 0.2), "wood", base=True),
         box("st1", (6.0, 1.4, 0.7), (-9.0, 4.7, 0), "wood", base=True), box("st2", (6.0, 1.4, 0.7), (9.0, 4.7, 0), "wood", base=True),
         box("cur_l", (6.0, 0.6, 11.0), (-10.0, -3.6, 1.4), "red_d", base=True), box("cur_r", (6.0, 0.6, 11.0), (10.0, -3.6, 1.4), "red_d", base=True), box("cur_m", (14.0, 0.4, 11.0), (0, -3.9, 1.4), "plum", base=True)]
    return join("stage", P), {}


def runner():
    P = [box("strip", (3.8, 24.0, 0.07), (0, 0, 0), "red_d", base=True, bevel=False), box("edgel", (0.25, 24.0, 0.09), (-1.8, 0, 0), "gold", base=True, bevel=False), box("edger", (0.25, 24.0, 0.09), (1.8, 0, 0), "gold", base=True, bevel=False)]
    return join("runner", P, flat=True), {}


def phone():      # held upright, screen toward +y (the camera): the audience sees the screen
    P = [box("body", (1.25, 0.14, 2.2), (0, 0.5, 0), "black", base=True), box("screen", (1.08, 0.03, 2.0), (0, 0.585, 0.1), "screen", base=True, bevel=False)]
    return join("phone", P), dict(grip=[0, 0.5, 0.3])


def letter():
    P = [box("sheet", (1.6, 0.05, 2.1), (0, 0.5, 0), "paper", base=True, bevel=False)]
    P += [box("ln%d" % i, (1.15, 0.03, 0.07), (0, 0.53, 0.35 + i * 0.28), "ink", base=True, bevel=False) for i in range(6)]
    return join("letter", P, flat=True), dict(grip=[0, 0.5, 0.3])


def photo():
    P = [box("frame", (2.3, 0.12, 1.8), (0, 0.5, 0), "wood_d", base=True), box("sky", (2.0, 0.04, 1.5), (0, 0.58, 0.15), "blue", base=True, bevel=False),
         box("deck", (2.0, 0.05, 0.5), (0, 0.6, 0.15), "wood_l", base=True, bevel=False)]
    P += [box("p%d" % i, (0.16, 0.06, 0.3), (-0.7 + i * 0.35, 0.63, 0.4), "ink", base=True, bevel=False) for i in range(5)]
    P += [box("dad", (0.2, 0.07, 0.35), (0.82, 0.64, 1.1), "red", base=True, bevel=False)]
    return join("photo", P, flat=True), dict(grip=[0, 0.5, 0.3])


def sheet_J():
    reset(); M.STYLE["mode"] = "soft"
    rows = (("wedding_chair", wedding_chair, [1.9, 1.9, 3.5], 2.3), ("flower_arch", flower_arch, [9.0, 1.2, 10.4], 10.0), ("runner", runner, [3.8, 24.0, 0.1], 5.0),
            ("phone", phone, [1.25, 0.7, 2.2], 2.0), ("letter", letter, [1.6, 0.6, 2.1], 2.0), ("photo", photo, [2.3, 0.7, 1.8], 2.6))
    items = []
    for key, fn, sz, w in rows:
        r = fn(); o, sock = (r if isinstance(r, tuple) else (r, {}))
        items.append(("%s  %d" % (key, tris(o)), [o], w, sock)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets=sock)
    render(items, OUT + "/sheet_J.png", 11.0, ben=False, gap=1.4, vpad=3.0, el_deg=22)
    reset(); M.STYLE["mode"] = "soft"
    M.PAL.update({"marble": "#e6e1d3", "marble_d": "#c9c3b2", "petal": "#f2b8c6", "petal_w": "#fbf6ee", "screen": "#5ab0ff", "plum": "#6b3f5e"})
    items = []
    for key, fn, sz, w in (("courthouse", courthouse, [32.0, 10.0, 18.7], 32.0), ("stage", stage, [26.0, 8.0, 12.4], 26.0)):
        r = fn(); o, sock = (r if isinstance(r, tuple) else (r, {}))
        items.append(("%s  %d" % (key, tris(o)), [o], w, sock)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets=sock)
    render(items, OUT + "/sheet_K.png", 19.0, ben=True, gap=4.0, vpad=3.0, el_deg=16)


def hosp_bed():
    P = [box("frame", (7.4, 4.6, 1.3), (0, 0, 0.3), "metal", base=True), box("matt", (7.0, 4.2, 0.9), (0, 0, 1.6), "white", base=True),
         box("head", (0.4, 4.6, 3.4), (-3.75, 0, 0.3), "white", base=True), box("foot", (0.3, 4.6, 2.2), (3.75, 0, 0.3), "white", base=True),
         box("blanket", (4.8, 4.3, 0.4), (1.0, 0, 2.5), "hblue", base=True), box("pillow", (1.5, 3.0, 0.5), (-2.8, 0, 2.5), "white", base=True),
         box("railn", (4.4, 0.15, 0.7), (0.6, 2.35, 2.6), "metal", base=True, metal=0.5), box("rails", (4.4, 0.15, 0.7), (0.6, -2.35, 2.6), "metal", base=True, metal=0.5)]
    P += [box("w%d" % i, (0.5, 0.5, 0.3), (sx * 3.3, sy * 1.9, 0), "black", base=True) for i, (sx, sy) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1)))]
    return join("hosp_bed", P), dict(top_z=2.6, head_x=-2.8)


def iv_stand():
    P = [cyl("base", 0.9, 0.9, 0.25, (0, 0, 0), "metal", seg=8), cyl("pole", 0.12, 0.12, 7.0, (0, 0, 0.25), "metal", seg=6), box("arm", (1.6, 0.15, 0.15), (0.5, 0, 7.1), "metal", base=True)]
    P += [box("bag", (0.7, 0.35, 1.1), (1.1, 0, 5.9), "glass", base=True), box("drip", (0.12, 0.12, 0.9), (1.1, 0, 5.0), "white", base=True)]
    return join("iv_stand", P), {}


def monitor():
    P = [box("stand", (0.3, 0.3, 3.2), (0, 0, 0), "metal", base=True, metal=0.5), box("foot", (1.6, 1.2, 0.2), (0, 0, 0), "metal", base=True), box("case", (2.0, 0.5, 1.5), (0, 0, 3.2), "metal", base=True),
         box("scr", (1.7, 0.1, 1.2), (0, 0.28, 3.35), "screen", base=True, bevel=False)]
    return join("monitor", P), {}


def curtain():     # a hung hospital curtain: rail + pleated cloth, 8 wide
    P = [box("rail", (8.0, 0.2, 0.2), (0, 0, 8.2), "metal", base=True)]
    P += [box("p%d" % i, (1.0, 0.3 + 0.18 * (i % 2), 7.3), (-3.5 + i, 0.09 * (i % 2), 0.9), "curt" if i % 2 else "curt_d", base=True, bevel=False) for i in range(8)]
    return join("curtain", P), {}


def stairs():      # six steps rising away from the camera (-y): the risers face +y
    P = [box("s%d" % k, (6.0, 1.6, (k + 1) * 1.0), (0, -k * 1.6, 0), "stone", base=True) for k in range(6)]
    P += [box("wl", (0.5, 9.6, 1.4), (-3.25, -4.0, 0), "stone", base=True), box("wr", (0.5, 9.6, 1.4), (3.25, -4.0, 0), "stone", base=True)]   # low side walls
    return join("stairs", P), {}


def receipt():
    P = [box("strip", (0.9, 0.05, 3.2), (0, 0.5, 0), "paper", base=True, bevel=False)]
    P += [box("ln%d" % i, (0.6, 0.03, 0.07), (0, 0.54, 0.3 + i * 0.32), "ink", base=True, bevel=False) for i in range(8)]
    return join("receipt", P, flat=True), dict(grip=[0, 0.5, 0.3])


def sheet_L():
    reset(); M.STYLE["mode"] = "soft"
    M.PAL.update({"hblue": "#9cc9e8", "curt": "#7db8aa", "curt_d": "#5f9c8e", "mint": "#d6ece3"})
    rows = (("hosp_bed", hosp_bed, [7.4, 4.6, 3.4], 7.6), ("iv_stand", iv_stand, [1.8, 1.8, 7.2], 2.5), ("monitor", monitor, [2.0, 1.2, 4.7], 2.4), ("curtain", curtain, [8.0, 0.5, 8.4], 8.4),
            ("stairs", stairs, [6.4, 9.6, 6.6], 7.0), ("receipt", receipt, [0.9, 0.6, 3.2], 1.2))
    items = []
    for key, fn, sz, w in rows:
        r = fn(); o, sock = (r if isinstance(r, tuple) else (r, {}))
        items.append(("%s  %d" % (key, tris(o)), [o], w, sock)); export(key, [o]); LIB[key] = dict(size_studs=sz, tris=tris(o), sockets=sock)
    render(items, OUT + "/sheet_L.png", 13.0, ben=False, gap=2.0, vpad=3.0, el_deg=20)


_only = sys.argv[sys.argv.index("--") + 2:]
if not _only or "A" in _only: sheet_A()
if not _only or "B" in _only: sheet_B()
if not _only or "C" in _only: sheet_C()
if not _only or "E" in _only: sheet_E()
if not _only or "F" in _only: sheet_F()
if not _only or "H" in _only: sheet_H()
if not _only or "J" in _only: sheet_J()
if not _only or "L" in _only: sheet_L()
_f = OUT + "/library_own.json"
_old = json.load(open(_f)) if os.path.exists(_f) else {}
_old.update(LIB)                      # merge: a partial run never drops other models
json.dump(_old, open(_f, "w"), indent=1)
print("DONE", {k: v["tris"] for k, v in LIB.items()})
