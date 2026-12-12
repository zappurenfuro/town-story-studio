"""Run from the original household .blend in Blender 5.3 background mode."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
root=Path(bpy.data.filepath).parent
assert Path(bpy.data.filepath).name=='Elm Park Households.blend'
s.world=s.world.copy()
s.world.name="Elm Park | Sun after rain"
sky=s.world.node_tree.nodes.get("Sky Texture")
sky.sun_elevation=math.radians(19)
sky.sun_rotation=math.radians(123)
sky.sun_size=math.radians(3)
sky.sun_intensity=.73
sky.aerosol_density=1.38
sky.air_density=1.11
s.world.node_tree.nodes['Background'].inputs[1].default_value=.34
s.view_settings.exposure=-.62
def collection(name):
    c=bpy.data.collections.new(name);s.collection.children.link(c);return c
f=collection("11 • Mist  |  toggle for clear air")
lights=collection("12 • Warm streetlights")
# Limit air to a shallow layer above town instead of fogging the entire sky.
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,0,8))
ob=bpy.context.object;ob.name="Haze over the streets";ob.scale=(81,69,8.55);ob.display_type='WIRE';ob.hide_select=True
for c in list(ob.users_collection):c.objects.unlink(ob)
f.objects.link(ob)
mist=bpy.data.materials.new("Weather | Cool mist")
mist.use_nodes=True
nt=mist.node_tree
nt.nodes.remove(nt.nodes['Principled BSDF'])
fog=nt.nodes.new("ShaderNodeVolumeScatter")
fog.location=(0,-60);fog.inputs['Color'].default_value=(.74,.875,1,1)
fog.inputs['Density'].default_value=.0018;fog.inputs['Anisotropy'].default_value=.21
nt.links.new(fog.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
ob.data.materials.append(mist)
for name,a,b in [('asphalt',.159,.56),('paving',.273,.63)]:
    m=bpy.data.materials[name]
    nt=m.node_tree;bs=nt.nodes.get("Principled BSDF")
    anchor=bs.location
    def node(kind,x,y,label):
        q=nt.nodes.new(kind);q.location=(anchor.x+x,anchor.y+y);q.label=label;return q
    tex=node('ShaderNodeTexCoord',-1020,-730,'World units')
    noise=node("ShaderNodeTexNoise",-775,-730,"Edges of drying patches")
    noise.inputs["Scale"].default_value=.86
    noise.inputs["Detail"].default_value=4
    noise.inputs["Roughness"].default_value=.577
    ramp=node("ShaderNodeValToRGB",-474,-710,"Patches of rainwater")
    c=ramp.color_ramp;c.interpolation='EASE'
    for e,x,v in zip(c.elements,(.373,.548),(a,b)):
        e.position=x;e.color=(v,v,v,1)
    nt.links.new(tex.outputs['Object'],noise.inputs['Vector'])
    nt.links.new(noise.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bs.inputs['Roughness'])
    bs.inputs['Coat Weight'].default_value=.16 if name=='asphalt' else .084
    nt.links.new(ramp.outputs[0],bs.inputs['Coat Roughness'])
# Streetlights share their bulbs and illumination settings for quick dusk adjustments.
light=bpy.data.lights.new('Weather | Streetlight pool','POINT')
light.color=(1,.52,.209);light.energy=68;light.shadow_soft_size=.38
glass=bpy.data.materials['opal'].copy();glass.name='Weather | Lamp glass'
bs=glass.node_tree.nodes['Principled BSDF']
bs.inputs['Emission Color'].default_value=(1,.605,.264,1)
bs.inputs['Emission Strength'].default_value=6.8
for o in list(s.objects):
    if o.type!='MESH' or not o.name.startswith('Fluted streetlight'):continue
    for slot in o.material_slots:
        if slot.material and slot.material.name=='opal':
            slot.link='OBJECT';slot.material=glass
    bulb=bpy.data.objects.new("Pool of light",light)
    lights.objects.link(bulb);bulb.parent=o;bulb.location=(0,0,2.55)
control=bpy.data.objects.new('Weather settings',None)
lights.objects.link(control)
control.empty_display_type='CIRCLE'
control.location=(0,0,15)
def slider(label,init,lo,hi,targets):
    control[label]=init
    control.id_properties_ui(label).update(min=lo,max=hi,precision=3)
    for obj,prop,mult in targets:
        d=obj.driver_add(prop).driver
        v=d.variables.new();v.name='value';v.type='SINGLE_PROP'
        v.targets[0].id=control;v.targets[0].data_path='["'+label+'"]'
        d.expression='value*'+str(mult)
slider('Haze',1.,0.,3.,[(fog.inputs['Density'],'default_value',.0018)])
slider('Lamps',1.,0.,4.,[(light,'energy',68),(glass.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',6.8)])
slider('Sun angle',19.,3.,70.,[(sky,'sun_elevation',math.pi/180)])
s.camera=bpy.data.objects['03 Market Square']
s.render.filepath="//After rain/"
s.render.use_single_layer=True
bpy.context.view_layer.objects.active=s.camera
ob.select_set(False)
for sc in bpy.data.screens:
    for a in sc.areas:
        if a.type=='VIEW_3D':
            a.spaces.active.region_3d.view_perspective='CAMERA'
            a.spaces.active.overlay.show_overlays=False
s['Weather notes']='11 toggles shallow mist, 12 controls lamp pools. Adjust the sun in World, and Patches of rainwater in asphalt and paving.'
if '--save-town' in sys.argv:
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'Elm Park After Rain.blend'),compress=True)
s.render.threads_mode='FIXED';s.render.threads=6
s.render.resolution_percentage=60;s.cycles.samples=18
s.cycles.use_denoising=True;s.render.image_settings.file_format='PNG'
s.cycles.max_bounces=4
for n in sys.argv[sys.argv.index('--')+1:]:
    if not n.isdigit():continue
    s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(n+' '))
    s.render.filepath=str(root/('After rain '+n+'.png'))
    bpy.ops.render.render(write_still=True)

