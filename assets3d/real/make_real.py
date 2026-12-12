"""Realistic asset pack for the Town Story Engine: sculpt a high-poly asset, bake it down to a game mesh, ship a glb.
Run:  blender -b --python assets3d/real/make_real.py -- bench [res]
Work in metres (1 BU = 1 m, z up, origin = floor middle, front = +y); export scales to studs (1 stud = 0.28 m) so the
glb is a drop-in for assets3d/own (same sockets contract, see library_real.json).
Pipeline (skills: blender-sculpting, retopology-uv, texture-baking, game-optimization, asset-qa, export-pipelines):
  blockout boxes -> HIGH (bevel + subdivide + noise 'sculpt' + procedural PBR) -> LOW (chamfer boxes, UV) ->
  bake normal/AO/colour/rough/metal (Cycles GPU) -> LOD1 -> QA -> glb.
The 'sculpting' is procedural (Sculpt Mode crashes headless); brush work stays a human job."""
import bpy, bmesh, sys, os, math, json
from mathutils import Vector, Matrix

SK = os.path.expanduser("~/.claude/skills")
for s in ("blender-sculpting", "blender-retopology-uv", "blender-texture-baking", "blender-game-optimization",
          "blender-asset-qa"):
    sys.path.insert(0, f"{SK}/{s}/scripts")
import sculpt_ops, uv_pack, bake_maps, make_lods, qa_check, review_shots   # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
STUD = 0.28


# ---------------------------------------------------------------- tiny geometry kit
def boxes(parts, bevel=0.0, seg=1):
    """parts: [(size, centre, rot_x_deg)] -> one bmesh of (optionally chamfered) boxes"""
    bm = bmesh.new()
    for size, c, rx in parts:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
        m = Matrix.Translation(c) @ Matrix.Rotation(math.radians(rx), 4, "X") @ Matrix.Diagonal((*size, 1))
        bmesh.ops.transform(bm, matrix=m, verts=g)
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], offset=bevel, segments=seg,
                        affect="EDGES", clamp_overlap=True)
    return bm


def to_obj(name, bm, smooth_angle=None):
    if smooth_angle:     # chamfers shade smooth, hard corners stay split on export
        for e in bm.edges:
            if len(e.link_faces) == 2 and e.calc_face_angle(0) > smooth_angle:
                e.smooth = False
        for f in bm.faces:
            f.smooth = True
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return ob


def sel(ob):
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def add_mod(ob, kind, **kw):
    m = ob.modifiers.new(kind, kind)
    for k, v in kw.items(): setattr(m, k, v)
    return m


# ---------------------------------------------------------------- procedural PBR (read by the baker)
def mat_wood():
    m = bpy.data.materials.new("wood_w"); m.use_nodes = True; nt = m.node_tree; n = nt.nodes; L = nt.links.new
    b = n["Principled BSDF"]
    co = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.5, 55, 55)                 # long streaks along x = the grain
    g = n.new("ShaderNodeTexNoise"); g.inputs["Scale"].default_value = 3.0; g.inputs["Detail"].default_value = 9
    g.inputs["Roughness"].default_value = 0.65
    w = n.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = 2.2    # weathering patches
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.075, 0.034, 0.014, 1)
    cr.color_ramp.elements[1].color = (0.34, 0.18, 0.08, 1)
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.30, 0.72
    gr = n.new("ShaderNodeMix"); gr.data_type = "RGBA"; gr.inputs["B"].default_value = (0.28, 0.25, 0.21, 1)   # sun-bleached grey
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; bp.inputs["Distance"].default_value = 0.002
    L(co.outputs["Object"], mp.inputs["Vector"]); L(mp.outputs["Vector"], g.inputs["Vector"])
    L(co.outputs["Object"], w.inputs["Vector"])
    L(g.outputs["Fac"], cr.inputs["Fac"]); L(cr.outputs["Color"], gr.inputs["A"]); L(w.outputs["Fac"], gr.inputs["Factor"])
    L(gr.outputs["Result"], b.inputs["Base Color"]); L(g.outputs["Fac"], bp.inputs["Height"]); L(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 0.78
    return m


def mat_iron():
    m = bpy.data.materials.new("iron_w"); m.use_nodes = True; nt = m.node_tree; n = nt.nodes; L = nt.links.new
    b = n["Principled BSDF"]
    co = n.new("ShaderNodeTexCoord"); p = n.new("ShaderNodeTexNoise"); p.inputs["Scale"].default_value = 70; p.inputs["Detail"].default_value = 8
    r = n.new("ShaderNodeTexNoise"); r.inputs["Scale"].default_value = 9
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.52, 0.62
    cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].color = (1, 1, 1, 1)   # rust mask
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"
    mx.inputs["A"].default_value = (0.012, 0.013, 0.015, 1); mx.inputs["B"].default_value = (0.11, 0.035, 0.012, 1)
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.0015
    L(co.outputs["Object"], p.inputs["Vector"]); L(co.outputs["Object"], r.inputs["Vector"])
    L(r.outputs["Fac"], cr.inputs["Fac"]); L(cr.outputs["Color"], mx.inputs["Factor"]); L(mx.outputs["Result"], b.inputs["Base Color"])
    L(p.outputs["Fac"], bp.inputs["Height"]); L(bp.outputs["Normal"], b.inputs["Normal"])
    L(cr.outputs["Color"], b.inputs["Roughness"])      # rust is rough, bare iron is smooth-ish (value 0..1 reused)
    b.inputs["Metallic"].default_value = 0.85
    return m


# ---------------------------------------------------------------- assets: (wood parts, iron parts, extra high-only bolts)
def bench():
    w, tilt = 1.512, 10.0
    d = Vector((0, -math.sin(math.radians(tilt)), math.cos(math.radians(tilt))))
    nrm = Vector((0, math.cos(math.radians(tilt)), math.sin(math.radians(tilt))))
    B = Vector((0, -0.215, 0.47))
    wood = [((w, 0.075, 0.028), (0, y, 0.396), 0) for y in (0.165, 0.08, -0.005, -0.09)]
    wood += [((w, 0.022, 0.078), tuple(B + d * (0.045 + 0.1 * k) + nrm * 0.0225), tilt) for k in range(5)]
    iron = []
    for sx in (-0.66, 0.66):
        iron += [((0.04, 0.05, 0.42), (sx, 0.14, 0.21), 0), ((0.04, 0.05, 0.40), (sx, -0.215, 0.20), 0),
                 ((0.04, 0.43, 0.035), (sx, -0.0075, 0.365), 0),
                 ((0.05, 0.36, 0.03), (sx, -0.04, 0.62), 0), ((0.035, 0.04, 0.25), (sx, 0.14, 0.495), 0)]
        c = Vector((0, -0.215, 0.40)) + d * 0.33
        iron.append(((0.045, 0.03, 0.66), (sx, c.y, c.z), tilt))
    bolts = [(sx, y, 0.41) for sx in (-0.66, 0.66) for y in (0.165, 0.08, -0.005, -0.09)]
    bolts += [tuple(Vector((sx, *(B + d * (0.045 + 0.1 * k) + nrm * 0.0335)[1:]))) + (None, tilt) for sx in (-0.66, 0.66) for k in range(5)]
    return wood, iron, bolts


ASSETS = {"bench": dict(fn=bench, sockets={"sit": [0, 0.05, 1.45], "stand": [0, 2.2, 0]})}


# ---------------------------------------------------------------- pipeline
def build_high(name, wood, iron, bolts):
    """High poly in 3 steps: chamfer + subdivide (soft forms), noise displacement (sculpted breakup), joined per material."""
    out = []
    for tag, parts, mat, noise in (("wood", wood, mat_wood(), "detail=0.0018,0.06"), ("iron", iron, mat_iron(), "detail=0.0008,0.03")):
        bm = boxes(parts, bevel=0.004, seg=3)
        ob = to_obj(f"{name}_{tag}_hi", bm); ob.data.materials.append(mat)
        add_mod(ob, "SUBSURF", levels=3, render_levels=3)
        sel(ob); bpy.ops.object.modifier_apply(modifier="SUBSURF")
        sculpt_ops.run(objects=[ob.name], ops=[noise, "apply"])
        out.append(ob)
    bm = bmesh.new()      # bolt heads: domes on the iron
    for x, y, z, *r in bolts:
        rot = r[1] if len(r) == 2 else 0.0
        g = bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=10, radius=0.011)["verts"]
        bmesh.ops.transform(bm, matrix=Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rot), 4, "X") @ Matrix.Diagonal((1, 1, 0.45, 1)), verts=g)
    bo = to_obj(f"{name}_bolts_hi", bm); bo.data.materials.append(bpy.data.materials["iron_w"]); out.append(bo)
    sel(out[0])
    for o in out: o.select_set(True)
    bpy.context.view_layer.objects.active = out[0]
    bpy.ops.object.join()
    hi = bpy.context.view_layer.objects.active; hi.name = f"{name}_high"
    bpy.ops.object.shade_smooth()
    return hi


def build_low(name, wood, iron):
    bm = boxes(wood + iron, bevel=0.004, seg=1)
    lo = to_obj(f"{name}_low", bm, smooth_angle=math.radians(35))
    return lo


def place(ob, bb_from):
    """origin = floor middle of the footprint of bb_from; z=0 floor"""
    mn = Vector((min(v[i] for v in bb_from) for i in range(3))); mx = Vector((max(v[i] for v in bb_from) for i in range(3)))
    return Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))


def finish_material(lo, name, texdir):
    """one material: BC (with baked AO) / ORM (G rough, B metal) / N -> glTF-friendly Principled"""
    import numpy as np
    P = lambda s: os.path.join(texdir, f"T_{name}_{s}.png")
    bc, ao = bpy.data.images.load(P("BC")), bpy.data.images.load(P("AO"))
    a, o = np.empty(len(bc.pixels), np.float32), np.empty(len(ao.pixels), np.float32)
    bc.pixels.foreach_get(a); ao.pixels.foreach_get(o)
    a = a.reshape(-1, 4); o = o.reshape(-1, 4)[:, :1]
    a[:, :3] *= 0.4 + 0.6 * o                                    # AO baked into colour: cheap contact shading for EEVEE
    bc.pixels.foreach_set(a.ravel()); bc.filepath_raw = P("BCAO"); bc.file_format = "PNG"; bc.save()
    m = bpy.data.materials.new(name + "_real"); m.use_nodes = True; nt = m.node_tree; n = nt.nodes; L = nt.links.new
    b = n["Principled BSDF"]
    def img(path, data):
        t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.image.colorspace_settings.name = "Non-Color" if data else "sRGB"; return t
    L(img(P("BCAO"), False).outputs["Color"], b.inputs["Base Color"])
    orm = img(P("ORM"), True); sp = n.new("ShaderNodeSeparateColor")
    L(orm.outputs["Color"], sp.inputs["Color"]); L(sp.outputs["Green"], b.inputs["Roughness"]); L(sp.outputs["Blue"], b.inputs["Metallic"])
    nm = n.new("ShaderNodeNormalMap"); L(img(P("N"), True).outputs["Color"], nm.inputs["Color"]); L(nm.outputs["Normal"], b.inputs["Normal"])
    lo.data.materials.clear(); lo.data.materials.append(m)


def export(ob, path, to_studs=True):
    sel(ob)
    s = 1 / STUD if to_studs else 1
    ob.scale = (s, s, s); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.export_scene.gltf(filepath=path, use_selection=True, export_apply=True, export_format="GLB")
    ob.scale = (1, 1, 1)


def run(name, res=1024):
    A = ASSETS[name]; work = os.path.join(HERE, "work", name); tex = os.path.join(work, "tex"); os.makedirs(tex, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    wood, iron, bolts = A["fn"]()
    hi = build_high(name, wood, iron, bolts)
    lo = build_low(name, wood, iron)
    # recentre both on the footprint, floor at z=0
    org = place(lo, [lo.matrix_world @ v.co for v in lo.data.vertices])
    for o in (hi, lo):
        o.data.transform(Matrix.Translation(-org))
    bpy.context.view_layer.update()
    uv_pack.run(objects=[lo.name], method="smart", angle=66.0, res=res, margin_px=8)
    rep = bake_maps.run(low=lo.name, high=[hi.name], maps=["normal", "ao", "basecolor", "roughness", "metallic"],
                        res=res, samples=48, margin_px=8, extrusion=0.01, out=tex, name=name, pack_orm=True)
    print("BAKE", json.dumps({k: v for k, v in rep.items() if k in ("device", "backend", "warnings", "results")}, default=str)[:600])
    finish_material(lo, name, tex)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(work, f"{name}.blend"))
    tris = lambda o: sum(len(p.vertices) - 2 for p in o.data.polygons)
    qa = qa_check.run(objects=[lo.name], profile="game"); print("QA", json.dumps(qa, default=str)[:900])
    size = [round(d / STUD, 2) for d in lo.dimensions]
    lods = make_lods.run(objects=[lo.name], ratios=[0.3], mode="collapse")
    l1 = bpy.data.objects.get(lo.name + "_LOD1")
    print("LODS", json.dumps(lods, default=str)[:300])
    pack = os.path.join(HERE, "pack"); os.makedirs(pack, exist_ok=True)
    export(lo, os.path.join(pack, f"real_{name}.glb"))
    if l1 is not None:
        l1.hide_set(False); l1.hide_viewport = False; l1.hide_render = False; l1.data.materials.clear(); l1.data.materials.append(lo.data.materials[0])
        export(l1, os.path.join(pack, f"real_{name}_lod1.glb"))
    libf = os.path.join(pack, "library_real.json"); lib = json.load(open(libf)) if os.path.exists(libf) else {}
    lib[name] = {"size_studs": size, "tris": tris(lo), "tris_lod1": tris(l1) if l1 else None, "tris_high": tris(hi),
                 "tex": f"{res}px BC(+AO)/ORM/N", "sockets": A["sockets"]}
    json.dump(lib, open(libf, "w"), indent=1)
    print("TRIS hi", tris(hi), "lo", tris(lo), "lod1", tris(l1) if l1 else None, "size_studs", size)
    return hi, lo


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    run(a[0], int(a[1]) if len(a) > 1 else 1024)
