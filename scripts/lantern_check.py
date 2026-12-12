"""Verify packed files and every expression before making the close-up sheet."""
import bpy
from pathlib import Path
from mathutils import Vector
D=Path(bpy.data.filepath).parent
s=bpy.context.scene
names='ayla briar cleo dahlia emi freya gia haru isla june'.split()
for i,n in enumerate(names):
    r=bpy.data.objects[n+'_root']
    col=bpy.data.collections[n]
    assert col.asset_data and len([o for o in col.objects if o.name.endswith('_joint')])==6
    assert r['Expression']==0
    for o in col.objects:
        if o.type=='MESH':
            assert len(o.data.polygons) and not o.data.validate()
            for m in o.data.materials:
                for t in m.node_tree.nodes:
                    if t.type=='TEX_IMAGE':assert t.image.packed_file
    add=next(node for node in bpy.data.objects[n+'_Head'].active_material.node_tree.nodes if node.type=='VECT_MATH' and node.operation=='ADD')
    for m in range(33):
        r['Expression']=m
        r.update_tag()
        bpy.context.view_layer.update()
        x,y,_=add.inputs[1].default_value
        j=m if m<24 else 2
        assert abs(x-j%6/6)<1e-6 and abs(y-(3-j//6)/4)<1e-6,(n,m,x,y)
        visible=[o for o in col.objects if o.type=='MESH' and o.parent==bpy.data.objects[n+'_Head'] and not o.hide_render and o.name!=n+'_Hair']
        assert len(visible)==1,(n,m,[o.name for o in visible])
        if m>=25:assert '• '+str(m)+' ' in visible[0].name
    print('PASS',n,'33 expressions')
    r.location.x=(4.5-i)*3.6
    r.rotation_euler[2]=0
    for obj in col.objects:
        if obj.name.endswith('_joint'):obj.rotation_euler=(0,0,0)
    r['Expression']=0
    r.update_tag()
cp=bpy.context.preferences.addons['cycles'].preferences
try:
    cp.compute_device_type='OPTIX';cp.get_devices()
    for d in cp.devices:d.use=d.type=='OPTIX'
    if any(d.use for d in cp.devices):s.cycles.device='GPU'
except TypeError:pass
c=s.camera
c.location=(0,36,4.44)
c.rotation_euler=(Vector((0,0,4.44))-c.location).to_track_quat('-Z','Y').to_euler()
c.data.ortho_scale=36
s.render.resolution_x=5120
s.render.resolution_y=512
s.render.resolution_percentage=100
s.cycles.samples=8
s.world.color=(.22,.26,.34)
for mode in ['Eyes','Reactions']:
    if mode=='Reactions':
        for n,num in zip(names,[24,27,26,30,31,25,29,28,32,17]):
            r=bpy.data.objects[n+'_root']
            r['Expression']=num
            r.update_tag()
    s.render.filepath=str(D/(mode+'.png'))
    bpy.ops.render.render(write_still=True)
