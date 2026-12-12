"""Build the portable, expression-driven Blender cast from the same engine meshes."""
import bpy,sys,math,json
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
O=R/'finals/Anime Cast'
sys.path.insert(0,str(R/'blender'))
import rbx_import as av
names='hana rin nia faye yuki sora'.split()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name='After school'
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.use_denoising=True
cp=bpy.context.preferences.addons['cycles'].preferences
try:
    cp.compute_device_type='OPTIX';cp.get_devices()
    for d in cp.devices:d.use=d.type=='OPTIX'
    if any(d.use for d in cp.devices):s.cycles.device='GPU'
except TypeError:pass
s.render.resolution_x=3456;s.render.resolution_y=1008;s.render.resolution_percentage=100
s.view_settings.view_transform='Khronos PBR Neutral'
s.world=bpy.data.worlds.new('Sky')
s.world.color=(.44,.49,.66)
def rgb(c):return (*av.lin([int(c[j:j+2],16)/255 for j in range(0,6,2)]),1.)
def mat(c):
    m,nt,bs=av._principled(c,.66)
    bs.inputs['Base Color'].default_value=rgb(c)
    m.diffuse_color=rgb(c)
    return m
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def light(pos,p,w,size,color):
    bpy.ops.object.light_add(type='AREA',location=pos)
    o=bpy.context.object;o.data.color=rgb(color)[:3];o.data.energy=w;o.data.shape='DISK';o.data.size=size;aim(o,p)
def uv_driver(r,n):
    root=r['root']
    modes=json.loads((O/'tests/moods.json').read_text())
    root['Expression']=0
    root.id_properties_ui('Expression').update(min=0,max=len(modes)-1,description=', '.join(f'{j} {m}' for j,m in enumerate(modes)))
    nt=r['parts']['Head'].active_material.node_tree
    tex=next(node for node in nt.nodes if node.type=='TEX_IMAGE')
    tex.image=bpy.data.images.load(str(O/'tests'/(n+'.png')))
    tex.image.name=n+' • expressions'
    uv=nt.nodes.new('ShaderNodeTexCoord')
    uv.location=(-1120,100)
    prev=uv.outputs['UV']
    for i,(op,val) in enumerate([('MAXIMUM',(.003,.003,0)),('MINIMUM',(.997,.997,0)),('MULTIPLY',(1/6,1/4,1)),('ADD',(0,0,0))]):
        node=nt.nodes.new('ShaderNodeVectorMath');node.operation=op;node.location=(-930+187*i,80)
        node.inputs[1].default_value=val
        nt.links.new(prev,node.inputs[0]);prev=node.outputs[0]
    tex.location=(-178,70)
    nt.links.new(prev,tex.inputs['Vector'])
    for j,expr in enumerate(['(m%6)/6.0','(3-floor(m/6))/4.0']):
        d=node.inputs[1].driver_add('default_value',j).driver
        v=d.variables.new();v.name='m';v.type='SINGLE_PROP';v.targets[0].id=root;v.targets[0].data_path='["Expression"]'
        d.expression=expr
def pose(r,p,angles):r['joints'][p].rotation_euler=tuple(math.radians(a) for a in angles)
def platform(x,z,c):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=2.44,depth=.84,location=(x,0,z-.33))
    o=bpy.context.object;o.data.materials.append(mat(c));o.name='Stage'
    m=o.modifiers.new('Roundover','BEVEL');m.width=.062;m.segments=4
    o.modifiers.new('Normals','WEIGHTED_NORMAL')
font=bpy.data.fonts.load(str(R/'assets/fonts/Montserrat-800.ttf'))
modes=json.loads((O/'tests/moods.json').read_text())
guide=bpy.data.texts.new('Cast controls')
guide.write('Move each character with her root. Pose by rotating the six joint empties. On a root, Object Properties > Custom Properties > Expression selects the face. Right click to keyframe it.\n\n'+'\n'.join(f'{i}   {m}' for i,m in enumerate(modes)))
for i,n in enumerate(names):
    x=(2.5-i)*5.57
    r=av.import_avatar(str(R/'assets/avatars_classic'/n))
    root=r['root'];root.location=(x,0,0)
    root.empty_display_type='CIRCLE';root.empty_display_size=1.6
    for j in r['joints'].values():j.empty_display_size=.145
    for o in r['collection'].objects:
        if o.type=='MESH':
            assert len(o.data.vertices)>0 and not o.data.validate()
            for p in o.data.polygons:
                if len(p.vertices)>4:p.use_smooth=False
    uv_driver(r,n)
    r['collection'].asset_mark()
    r['collection'].asset_data.description=n.title()+' • TownStoryEngine poseable R6 character'
    root.rotation_euler[2]=math.radians([9, -14,9,-6,14,-9][i])
    pose(r,'Head',([2,0,0,3,0,-2][i],[6,-5,3,-7,4,-3][i],[-5,9,-6,3,-9,6][i]))
    pose(r,'Left Arm',[(23,15,1),(0,4,0),(32,19,0),(12,8,4),(0,6,0),(49,19,0)][i])
    pose(r,'Right Arm',[(10,-7,0),(25,-7,0),(-7,-10,0),(8,-5,0),(17,-9,0),(-21,-12,0)][i])
    platform(x,-.09,['ffbccc','b4b2f2','ffd37d','a1dfbf','c6d4ff','93ded9'][i])
    bpy.ops.object.text_add(location=(x,2.54,-.394),rotation=(math.pi/2,0,math.pi))
    o=bpy.context.object;o.name=n.title()+' nameplate';t=o.data;t.body=n.title();t.font=font;t.size=.596;t.extrude=.009;t.align_x='CENTER';t.align_y='CENTER';t.materials.append(mat('1f1c43'))
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.83))
bpy.context.object.data.materials.append(mat('dbe1f7'))
for x in [-12,0,12]:
    light((x+3,6,11),(x,0,3),1150,7,'ffe6d6')
    light((x-3,-4,9),(x,0,4),1450,6,'d2deff')
    light((x-4,7,5),(x,0,4),480,6,'fff9ed')
bpy.ops.object.camera_add(location=(0,53,9.6))
cam=s.camera=bpy.context.object
aim(cam,(0,0,2.53));cam.data.type='ORTHO';cam.data.ortho_scale=34.35
s.render.filepath='//After School.png'
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        a.spaces.active.region_3d.view_perspective='CAMERA'
        a.spaces.active.region_3d.view_camera_zoom=15
        a.spaces.active.overlay.show_overlays=False
        a.spaces.active.shading.color_type='TEXTURE'
        a.spaces.active.shading.type='MATERIAL'
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active=bpy.data.objects['hana_root']
bpy.data.objects['hana_root'].select_set(True)
bpy.ops.file.pack_all()
s.render.image_settings.file_format='PNG'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(O/'After School.blend'),compress=True)
bpy.ops.render.render(write_still=True)
