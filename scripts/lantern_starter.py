"""Make a separate Blender character from one packed Lantern collection."""
from pathlib import Path
import sys
import re
import bpy

def starter(library,source,label,out):
    if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,40}',label):
        raise ValueError('Use a short name starting with a letter')
    if out.exists():raise FileExistsError(out)
    if not library.is_file():raise FileNotFoundError(library)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(str(library),link=False) as (src,dst):
        if source not in src.collections:raise ValueError(src.collections)
        dst.collections=[source]
    group=dst.collections[0]
    bpy.context.scene.collection.children.link(group)
    root=bpy.data.objects[source+'_root']
    group.name=label
    for ob in group.objects:
        if ob.name.startswith(source+'_'):ob.name=label+ob.name[len(source):]
        if ob.name.startswith(source.title()+' • '):ob.name=label.title()+ob.name[len(source):]
        if ob.name.endswith('_joint'):ob.rotation_euler=(0,0,0)
    root['Expression']=0
    root.location=(0,0,0)
    root.rotation_euler=(0,0,0)
    root.select_set(True)
    bpy.context.view_layer.objects.active=root
    root.update_tag()
    bpy.context.view_layer.update()
    group.asset_mark()
    group.asset_data.description=label+' | editable Blender character, derived from '+source
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)

if __name__=='__main__':
    if '--' not in sys.argv:raise SystemExit('Pass -- library.blend source new_name')
    lib,source,label=sys.argv[sys.argv.index('--')+1:]
    starter(Path(lib).resolve(),source.lower(),label,Path.cwd()/(label+'.blend'))
