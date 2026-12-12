"""Optional lighting and parallax drizzle. No screen-space layer over the cast."""
import random
import bpy
import sets as S
from elm_rooms import area

def build_weather(mode,scene):
    maze=mode=='mist'
    if maze:
        area('Lantern edge',(-6.8,-2.85,7.1),(0,1.6,3.5),'#ffb05e',725,3.8,4)
        area('Cloudbreak',(5,2,9),(0,.4,4),'#94caed',477,4.8,4)
    elif mode=='shower':
        area('Cool skylight',(-5,-16,11),(0,-18,3),'#d5e7ff',846,8,6)
    else:return
    rng=random.Random(38)
    # One vertical periodic curtain of independent slanted drops, moving behind the stage.
    mh=bpy.data.meshes.new('Fine rain')
    verts=[];faces=[]
    for j in range(488 if maze else 352):
        x=rng.uniform(-8,10);y=rng.uniform(-12,-.83) if maze else rng.uniform(-23.8,-19.4)
        z=rng.uniform(0,47);h=rng.uniform(.17,.46);r=.016 if maze else .018
        i=len(verts);verts.extend([(x-r,y,z),(x+r,y,z),(x+.103,y,z+h)])
        faces.append((i,i+1,i+2))
    mh.from_pydata(verts,[],faces)
    obj=bpy.data.objects.new('Fine rain',mh);scene.collection.objects.link(obj)
    obj.visible_shadow=False
    m=S.mat('Silver drizzle','#9db7cb' if maze else '#cee4ef',.58,.31)
    m['no_haze']=True
    mh.materials.append(m)
    # Explicit keys keep velocity constant across Blender versions.
    for f in range(1,106):
        dt=(f-1)/24;obj.location=(-dt*1.52,0,-dt*15.8);obj.keyframe_insert('location',frame=f)

