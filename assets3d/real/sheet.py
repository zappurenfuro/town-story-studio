"""Proof sheet: HIGH | LOW textured | LOW wire | old own_ model | LOW next to an R6-sized dummy (5 studs tall).
blender -b assets3d/real/work/<n>/<n>.blend --python assets3d/real/sheet.py -- <n> <out.png> [res_x]"""
import bpy, sys, os, math
from mathutils import Vector

name, out = sys.argv[sys.argv.index("--") + 1:][:2]
HERE = os.path.dirname(os.path.abspath(__file__)); STUD = 0.28
sc = bpy.context.scene
hi, lo = bpy.data.objects[f"{name}_high"], bpy.data.objects[f"{name}_low"]


def dup(o, x, wire=False):
    c = o.copy(); c.data = o.data.copy(); sc.collection.objects.link(c); c.location.x += x
    if wire:
        c.data.materials.clear(); m = bpy.data.materials.new("w"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.9, 0.55, 0.1, 1); c.data.materials.append(m)
        w = c.modifiers.new("w", "WIREFRAME"); w.thickness = 0.004; w.use_replace = True
    return c


hi.location.x -= 3.4; lo.location.x -= 1.7; dup(lo, 1.7, True); dup(lo, 5.1 - 1.7 + 0, False).location.x = 3.4; # wire at 0, textured copy beside the dummy
# old low-poly model, scaled studs -> metres
old = os.path.join(HERE, "..", "own", f"own_{name}.glb")
if os.path.exists(old):
    b = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=old)
    for o in set(bpy.data.objects) - b:
        if o.parent is None: o.scale = (STUD,) * 3; o.location.x += 1.7
# R6 dummy: torso 2x2x1, arms/legs 1x2x1, head 1.2x1x1 (studs), standing beside the textured low
def box(sz, loc, col):
    bpy.ops.mesh.primitive_cube_add(size=1, location=[v * STUD for v in loc]); o = bpy.context.active_object
    o.scale = [v * STUD for v in sz]; m = bpy.data.materials.new("d"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = col; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = False
    o.location.x += 5.1; o.location.y += 0.1
for sz, loc, col in (((1, 2, 1), (-0.5, 0, 1), (.12, .25, .55, 1)), ((1, 2, 1), (0.5, 0, 1), (.12, .25, .55, 1)),
                      ((2, 1, 2), (0, 0, 3), (.2, .35, .75, 1)), ((1, 2, 1), (-1.5, 0, 3), (.9, .75, .5, 1)),
                      ((1, 2, 1), (1.5, 0, 3), (.9, .75, .5, 1)), ((1.2, 1.2, 1), (0, 0, 4.5), (.9, .75, .5, 1))):
    box((sz[0], sz[2], sz[1]), (loc[0], loc[1], loc[2]), col)
# floor + light + camera
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); fl = bpy.context.active_object
fm = bpy.data.materials.new("f"); fm.use_nodes = True; fm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.25, .25, .25, 1); fl.data.materials.append(fm)
sun = bpy.data.lights.new("s", "SUN"); sun.energy = 2.6; so = bpy.data.objects.new("s", sun); sc.collection.objects.link(so)
so.rotation_euler = (math.radians(50), 0, math.radians(145))
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.9
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.ortho_scale = 12.6
cam.location = (0.6, 8, 4.4); cam.rotation_euler = (math.radians(68), 0, math.radians(180))
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 16
sc.render.resolution_x = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 2000; sc.render.resolution_y = int(sc.render.resolution_x * 0.30)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print("SHEET", out)
# close 3/4 shots: high and textured low, same camera framing
cam.data.type = "PERSP"; cam.data.lens = 50
sc.render.resolution_x, sc.render.resolution_y = 1100, 700
for tag, ob in (("high", hi), ("low", lo)):
    c = ob.location + Vector((1.05, 1.5, 0.95)); cam.location = c
    cam.rotation_euler = (Vector((0, 0, 0.35)) + ob.location - c).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = out.replace(".png", "_" + tag + ".png"); bpy.ops.render.render(write_still=True)
