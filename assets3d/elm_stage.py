"""Extract movable scenic units from the artist's Elm Park Households source. Run with Blender 5.3."""
import bpy,sys
from pathlib import Path
from mathutils import Matrix
D=Path(__file__).parent
src=Path(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else D.parent/'town/Town Library/Elm Park Households/Elm Park Households.blend'
bpy.ops.wm.open_mainfile(filepath=str(src))
units={}
for o in bpy.context.scene.objects:
    if o.type!='MESH':continue
    c=o.users_collection[0].name
    if 'Cypress' in c and 'Upper' not in c and any(s in o.name for s in ['pantry','Range and','Bread board']):
        print(c,o.name,o.location[:]);units[o.name]=o
    if 'Linden' in c and any(s in o.name for s in ['Twin bunks','Play mat','Writing desk','bunting']):
        print(c,o.name,o.location[:]);units[o.name]=o
    if 'Alder' in c and ('Upright' in o.name or 'Framed record' in o.name):
        print(c,o.name,o.location[:]);units[o.name]=o
col=bpy.data.collections.new('Elm Park film props')
for key,tag in [('Twin bunks','bunk'),('Play mat','mat'),('Writing desk','desk'),('bunting','flags'),('pantry','pantry'),('Range and','stove'),('Bread board','island'),('Upright','piano'),('Framed record','record')]:
    ob=next(v for k,v in units.items() if key in k)
    du=ob.copy();du.name='EP_'+tag;du.location=(0,0,0);du.rotation_euler=(0,0,0);col.objects.link(du)
bpy.data.libraries.write(str(D/'Elm_stage.blend'),{col},compress=True)

