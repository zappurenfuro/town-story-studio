"""Film sets built with the actual Elm Park furniture. Only load the units used in this view."""
import bpy, math
from pathlib import Path
import ownroom,sets as S
from mathutils import Vector

def area(name,p,to,color,power,w,h):
    lamp=bpy.data.lights.new(name,'AREA');lamp.energy=power;lamp.color=S.hexcol(color)[:3]
    lamp.shape='RECTANGLE';lamp.size=w;lamp.size_y=h
    ob=bpy.data.objects.new(name,lamp);bpy.context.scene.collection.objects.link(ob)
    ob.location=p;ob.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return ob

def build(name):
    kitchen=name=='elm_cypress'
    dim=dict(X0=-13,X1=13,Y0=-10.7,Y1=10.5,H=10.35)
    layout=([['town_fern',10.78,-4.32,0,1.21,0,None],['town_clock',-2.75,-9.63,6,1.18,6.31,'back'],
        ['bakery_boule',-2.12,-4.34,17,1.18,3.41,None],['bakery_croissant',.922,-3.34,35,1.05,3.225,None]]
       if kitchen else [['town_fern',10.2,-4.68,0,1.08,0,None],['town_lamp',-10.44,-4.86,0,1.1,0,None],
       ['town_chair',-6.84,-4.91,185,1.0,0,None],['town_book',-6.76,-7.61,17,1,2.835,None]])
    layout=[r for r in layout if r[0]!='town_book']
    ownroom.build_room('elm',name,dim,layout,[(0,26)],floor='#b77e55' if kitchen else '#c39467',
      wall='#cf7954' if kitchen else '#84ada7',skirt='#edd9bb',garden=False)
    rows=([('stove',-3.87,-8.38,0,3.55,0),('island',.52,-4.29,0,3.43,0),('pantry',7.14,-8.68,0,3.68,0)]
       if kitchen else [('bunk',5.18,-6.93,90,3.87,0),('flags',4.33,-9.524,0,3.708,8.222),
           ('desk',-6.88,-7.87,0,3.52,0),('mat',-.461,-4.915,0,2.812,0)])
    with bpy.data.libraries.load(str(Path(__file__).resolve().parents[2]/'assets3d'/'Elm_stage.blend'),link=False) as (src,dst):
        dst.objects=['EP_'+row[0] for row in rows]
    for ob,(tag,x,y,a,s,z) in zip(dst.objects,rows):
        bpy.context.scene.collection.objects.link(ob)
        ob.location=(x,y,z);ob.rotation_euler.z=math.radians(a);ob.scale=(s,s,s)
    B=S.Batch('elm_sash');x=-2.74 if not kitchen else -5.32
    m=S.mat('painted trim','#ffebc9',.46);sky=S.mat('glowing pane','#ffdfa7',.49,1.18)
    for side in [-1,1]:
        xx=x+1.43*side
        B.box((xx,-9.744,6.32),(2.71,.14,4.55),sky)
        B.box((xx,-9.59,6.72),(2.84,.151,.113),m)
    for xx in [x-2.88,x,x+2.88]:B.box((xx,-9.61,6.31),(.18,.22,4.86),m)
    for zz in (3.998,8.632):B.box((x,-9.63,zz),(6,.39,.222),m)
    S.cutaway(B.build(),(0,-10.7,0),(0,1,0))
    area('Late afternoon',(-7,-8.9,7.53),(1,2,2.73),'#ffcc86',1150,4.2,3.5)
    area('Sky bounce',(9,3.6,6.21),(0,1,3.5),'#dbeaff',370,5,4.5)

