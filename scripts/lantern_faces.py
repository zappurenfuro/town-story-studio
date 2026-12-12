"""Expression controls for the original R6 head UVs in the Lantern cast."""
import bpy
import json
import math
import numpy as np
from mathutils.bvhtree import BVHTree

def add_lashes(root,head,col,name,D):
    rays=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    moods=json.loads((D/'tests/moods.json').read_text())
    cut={'ayla':0,'briar':1,'cleo':2,'dahlia':3,'emi':4,'freya':5,'gia':6,'haru':7,'isla':4,'june':6}.get(name,4)
    def project(side,x,v):
        a=-side*(211+x)*1.26*.875/1024
        b=(512-v)*1.25*.89/1024-.024
        pos,n,f,dist=rays.ray_cast((a,1,b),(0,-1,0))
        if pos is None:raise ValueError((side,x,v,a,b))
        return (a,pos.y+.0025,b)
    N=68
    def shape(mood,amount):
        angry=mood in ['furious','angry','evil']
        worry=mood in ['worried','cry','teary','sob','terror','sad','pain']
        wide=mood in ['shock','scream','terror']
        closed=mood in ['sleep','joy','pain','sob']
        flat=mood in ['smug','sus','evil']
        if mood in ['blank','dizzy','love','pain','sob']:
            return [(0,0,0)]*(4*N)
        inside=(576 if not wide else 518)+(12 if angry else -24 if worry else -5 if mood=='happy' else 0)
        outside=[402,407,415,392,407,412,395,410][cut]+(14 if flat else -11 if angry else -51 if wide else 6 if worry else 0)
        arr=[]
        for side in (-1,1):
            for t in np.linspace(0,1,N):
                if closed:
                    x=-122+265*t
                    # Natural cubic through the expression atlas's closed eyelid.
                    vals=[550,593,570,535] if mood=='sleep' else [550,492,485,535]
                    def sample(p,t):
                        a,b,c,d=p
                        m=6*(a-2*b+c);n=6*(b-2*c+d)
                        deriv=(0,(4*m-n)/15,(4*n-m)/15,0)
                        k=min(int(t*3),2);z=3*t-k;w=1-z
                        return w*p[k]+z*p[k+1]+((w**3-w)*deriv[k]+(z**3-z)*deriv[k+1])/6
                    x=sample([-122,-21,65,143],t)
                    y=sample(vals,t)
                    lo=y+8+amount*6*math.sin(math.pi*t)
                    hi=y-8-amount*27*math.sin(math.pi*t)**.72
                else:
                    x=-164+365*t
                    y=inside+(outside-inside)*t-(68 if wide else 16 if angry else 32 if not flat else 24)*math.sin(t*math.pi)
                    sweep=math.sin(1.91*t)**.71
                    # Grow outwards. Only a few pixels enter the iris.
                    amt=amount*(.78 if wide else 1.)
                    hi=y-2-(49*(.83 if wide else 1.)+amt*42)*sweep
                    lo=y+1+(5+amt*10)*math.sin(math.pi*t)**.78
                arr.extend([project(side,x,hi),project(side,x,lo)])
        return arr
    faces=[]
    for eye in range(2):
        for j in range(N-1):
            k=eye*2*N+2*j
            face=(k,k+2,k+3,k+1)
            faces.append(face if eye==0 else face[::-1])
    mesh=bpy.data.meshes.new(name.title()+' • upper lash ribbons')
    mesh.from_pydata(shape('happy',0),[],faces)
    mesh.update()
    lash=bpy.data.objects.new(name.title()+' • upper lashes',mesh)
    col.objects.link(lash);lash.parent=head
    lash.visible_shadow=False
    lash.visible_diffuse=False
    lash.visible_glossy=False
    for poly in mesh.polygons:poly.use_smooth=True
    root['Lash weight']=.52
    root.id_properties_ui('Lash weight').update(min=0.,max=1.,description='0 original, 0.6 fuller, 1 heavy. Lower line unchanged.')
    def drive(obj,field,expr):
        d=obj.driver_add(field).driver;d.type='SCRIPTED'
        for name,prop in [('m','Expression'),('w','Lash weight')]:
            a=d.variables.new();a.type='SINGLE_PROP';a.name=name
            a.targets[0].id=root;a.targets[0].data_path='["'+prop+'"]'
        d.expression=expr
    basis=lash.shape_key_add(name='Basis',from_mix=False)
    # One shape pair for each distinct lid contour, including closed lids.
    groups={}
    for i,mood in enumerate(moods):
        coords=tuple(shape(mood,0))
        groups.setdefault(coords,[]).append(i)
    for coords,indices in groups.items():
        m=moods[indices[0]]
        mode='('+ ' or '.join('m=='+str(i) for i in indices)+')'
        slim=lash.shape_key_add(name=m+' lid',from_mix=False)
        weight=lash.shape_key_add(name=m+' weight',from_mix=False)
        weight.relative_key=slim
        for p,q,v,b in zip(slim.data,weight.data,coords,shape(m,1)):
            p.co=v;q.co=b
        drive(slim,'value','1 if '+mode+' else 0')
        drive(weight,'value','w if '+mode+' else 0')
    mat=bpy.data.materials.new(name.title()+' • lash ink');mat.use_nodes=True
    tree=mat.node_tree
    tree.nodes.clear()
    ink=tree.nodes.new('ShaderNodeEmission')
    ink.inputs[0].default_value=(.013,.010,.018,1)
    ink.location=(-230,0)
    out=tree.nodes.new('ShaderNodeOutputMaterial')
    tree.links.new(ink.outputs[0],out.inputs[0])
    mesh.materials.append(mat)
    # Clear the overlay completely at zero so the original can be evaluated exactly.
    drive(lash,'hide_render','w<0.0001')
    drive(lash,'hide_viewport','w<0.0001')

def add_smile(root,head,col,name,D):
    rays=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    root.id_properties_ui('Expression').update(max=24,soft_max=24,description='Original expressions 0–23, 24 open smile')
    root['Expression']=24
    root['Pale lashes']=1.
    root['Violet eyes']=1.
    for prop in ('Violet eyes','Pale lashes'):
        root.id_properties_ui(prop).update(min=0.,max=1.,description='Open smile • '+prop)
    def driver(target,prop,key,expr='v'):
        d=target.driver_add(prop).driver
        v=d.variables.new();v.name='v';v.type='SINGLE_PROP'
        v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]'
        d.expression=expr
    for f in head.active_material.node_tree.animation_data.drivers:
        expr=f.driver.expression
        f.driver.expression=('.33333333333333' if f.array_index==0 else '.75')+' if m==24 else ('+expr+')'
    for f in bpy.data.objects[name.title()+' • upper lashes'].animation_data.drivers:
        f.driver.expression='m==24 or w<0.0001'
    def color(hex):
        return (*( (int(hex[j:j+2],16)/255.)**2.2 for j in (0,2,4)),1)
    def mat(name,a,b=None,key=None):
        m=bpy.data.materials.new('Smile • '+name);m.use_nodes=True
        t=m.node_tree;t.nodes.clear()
        em=t.nodes.new('ShaderNodeEmission')
        em.inputs[0].default_value=color(a)
        if b:
            mix=t.nodes.new('ShaderNodeMixRGB');mix.location=(-245,0)
            mix.inputs[1].default_value=color(a);mix.inputs[2].default_value=color(b)
            t.links.new(mix.outputs[0],em.inputs[0]);driver(mix.inputs[0],'default_value',key)
        out=t.nodes.new('ShaderNodeOutputMaterial');out.location=(240,0)
        t.links.new(em.outputs[0],out.inputs[0]);return m
    white=mat('Ivory','fffafa')
    iris=mat('Iris','8adcc2','c090ed','Violet eyes')
    shadow=mat('Iris shade','55998e','9765c6','Violet eyes')
    rim=mat('Iris rim','1d1724','170c2b','Violet eyes')
    mouth=mat('Mouth','221113')
    lash=mat('Upper sweep','1b1722','f3eef6','Pale lashes')
    brow=mat('Brows','362733','fff2e3','Pale lashes')
    vs=[];fs=[];slots=[];materials=[white,iris,shadow,rim,mouth,lash,brow]
    def onskin(x,y,d):
        a=-x*.00129
        b=-.008-(y-240)*.00129
        pt,n,i,ds=rays.ray_cast((a,1,b),(0,-1,0))
        assert pt is not None
        return (a,pt.y+d,b)
    def add(x0,x1,upper,lower,material,depth,n=90,rows=6):
        k=len(vs)
        for i,x in enumerate(np.linspace(x0,x1,n)):
            lo=upper(x);hi=max(lower(x),lo+.05)
            for j in range(rows+1):
                vs.append(onskin(x,lo+(hi-lo)*(j/rows),depth))
                if i*j:
                    z=len(vs)-1;stride=rows+1
                    f=(z-stride-1,z-1,z,z-stride)
                    fs.append(f if x0>x1 else f[::-1]);slots.append(materials.index(material))
    def bell(t):return max(0,1-t*t)**.5
    def oval(cx,cy,rx,ry,m,d):
        add(cx-rx,cx+rx,lambda x:cy-ry*bell((x-cx)/rx),lambda x:cy+ry*bell((x-cx)/rx),m,d,72)
    def lid(t):return 273-119*t-27*math.sin(math.pi*t)
    for side in (-1,1):
        def u(x):return (side*x-46)/304
        add(side*46,side*350,lambda x:lid(u(x)),lambda x:273+63*(1-(1-u(x))**4)-3*u(x),white,.002,106,12)
        cx=side*161
        def circle(r,m,d):
            add(cx-r,cx+r,lambda x:max(lid(u(x))-4,242-r*bell((x-cx)/r)),lambda x:242+r*bell((x-cx)/r),m,d,94,10)
        circle(83,rim,.0035)
        circle(74.5,iris,.005)
        add(cx-74,cx+74,lambda x:max(lid(u(x))-4,242-74*bell((x-cx)/74)),lambda x:242-16*bell((x-cx)/74),shadow,.0064)
        add(cx-30,cx+30,lambda x:max(lid(u(x))-4,231-63*bell((x-cx)/30)),lambda x:231+63*bell((x-cx)/30),rim,.008)
        add(cx-24,cx+24,lambda x:max(lid(u(x))-4,230-57*bell((x-cx)/24)),lambda x:230+57*bell((x-cx)/24),white,.0095)
        add(side*83,side*334,lambda x:155-84*math.sin((side*x-83)/251*1.6),lambda x:155-84*math.sin((side*x-83)/251*1.6)+7*math.sin((side*x-83)*math.pi/251)**.5,brow,.005)
    # Slightly turned-up corners. Leave both ends of the dark mouth visible.
    add(-64,64,lambda x:453-6*(x/64)**4,lambda x:449+37*(1-(x/64)**2),mouth,.003)
    for side in (-1,1):oval(58*side,451,6,5,mouth,.004)
    add(-40,40,lambda x:459-1.5*(x/40)**2,lambda x:479-18*(x/40)**4,white,.006)
    # Tapered lash strip remains editable, independently from the eye and iris.
    start=len(vs)
    def buildlashes(w):
        for side in (-1,1):
            def u(x):return (side*x-36)/318
            def top(x):return lid((side*x-46)/304)-(.8+math.sin(u(x)*1.88)**.8*(24+w*31))
            def bottom(x):return lid((side*x-46)/304)+2+5*math.sin(math.pi*u(x))
            add(side*36,side*354,top,bottom,lash,.012,96)
    buildlashes(0)
    end=len(vs)
    mesh=bpy.data.meshes.new(name.title()+' • smile and eyes')
    mesh.from_pydata(vs,[],fs)
    mesh.update()
    for m in materials:mesh.materials.append(m)
    for i,p in enumerate(mesh.polygons):p.material_index=slots[i]
    ob=bpy.data.objects.new(name.title()+' • open smile',mesh)
    col.objects.link(ob);ob.parent=head;ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_glossy=False
    ob.shape_key_add(name='Basis',from_mix=False)
    heavy=ob.shape_key_add(name='Upper sweep',from_mix=False)
    buildlashes(1)
    for j in range(end-start):heavy.data[start+j].co=vs[end+j]
    driver(heavy,'value','Lash weight')
    for prop in ['hide_render','hide_viewport']:driver(ob,prop,'Expression','v!=24')

def add_reactions(root,head,col,name,D):
    rays=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())

    names=['Soft smile','Side glance','Wink','Flustered','Unimpressed','Determined','Holding tears','Laugh']
    root.id_properties_ui('Expression').update(max=32,soft_max=32,description='0–24 prior expressions. '+', '.join(str(25+j)+' '+m for j,m in enumerate(names)))
    root['Expression']=25
    root['Lash weight']=.55
    root['Violet eyes']=1.
    root['Pale lashes']=1.
    for f in head.active_material.node_tree.animation_data.drivers:
        f.driver.expression=f.driver.expression.replace('m==24','m>=24')
    for f in bpy.data.objects[name.title()+' • upper lashes'].animation_data.drivers:
        f.driver.expression='m>=24 or w<0.0001'
    def driver(target,prop,key,expr='v'):
        d=target.driver_add(prop).driver
        v=d.variables.new();v.name='v';v.type='SINGLE_PROP'
        v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]'
        d.expression=expr
    def color(hex):
        return (*( (int(hex[j:j+2],16)/255.)**2.2 for j in (0,2,4)),1)
    def mat(name,a,b=None,key=None):
        m=bpy.data.materials.new('Iris • '+name);m.use_nodes=True
        t=m.node_tree;t.nodes.clear()
        em=t.nodes.new('ShaderNodeEmission')
        em.inputs[0].default_value=color(a)
        if b:
            mix=t.nodes.new('ShaderNodeMixRGB');mix.location=(-245,0)
            mix.inputs[1].default_value=color(a);mix.inputs[2].default_value=color(b)
            t.links.new(mix.outputs[0],em.inputs[0]);driver(mix.inputs[0],'default_value',key)
        out=t.nodes.new('ShaderNodeOutputMaterial');out.location=(240,0)
        t.links.new(em.outputs[0],out.inputs[0]);return m
    white=mat('Ivory','fffafa')
    iris=mat('Iris','8adcc2','c090ed','Violet eyes')
    shadow=mat('Iris shade','55998e','9765c6','Violet eyes')
    rim=mat('Iris rim','1d1724','170c2b','Violet eyes')
    mouth=mat('Mouth','221113')
    lash=mat('Wing','211629','302137','Violet eyes')
    brow=mat('Tapered brows','433441','594058','Violet eyes')
    vs=[];fs=[];slots=[];materials=[white,iris,shadow,rim,mouth,lash,brow]
    def onskin(x,y,d):
        a=-x*.00129
        b=-.008-(y-240)*.00129
        pt,n,i,ds=rays.ray_cast((a,1,b),(0,-1,0))
        assert pt is not None
        return (a,pt.y+d,b)
    def add(x0,x1,upper,lower,material,depth,n=54,rows=5):
        k=len(vs)
        for i,x in enumerate(np.linspace(x0,x1,n)):
            lo=upper(x);hi=max(lower(x),lo+.05)
            for j in range(rows+1):
                vs.append(onskin(x,lo+(hi-lo)*(j/rows),depth))
                if i*j:
                    z=len(vs)-1;stride=rows+1
                    f=(z-stride-1,z-1,z,z-stride)
                    fs.append(f if x0>x1 else f[::-1]);slots.append(materials.index(material))
    def bell(t):return max(0,1-t*t)**.5
    def oval(cx,cy,rx,ry,m,d):
        add(cx-rx,cx+rx,lambda x:cy-ry*bell((x-cx)/rx),lambda x:cy+ry*bell((x-cx)/rx),m,d,52)

    shine=mat('Spark','ffffff')
    glow=mat('Reflected light','ccfff1','f8d6ff','Violet eyes')
    pupil=mat('Pupil','204a4c','542e77','Violet eyes')
    rose=mat('Rose','ef9689')
    pink=mat('Lip','dc7780')
    tear=mat('Tear','9fd6fb')
    shade=mat('Inner','6b2a43')
    materials.extend([shine,glow,pupil,rose,pink,tear,shade])
    def smile(width,up,depth,y=458,teeth=True):
        # curved parted lips with upturned corners
        w=width
        def top(x):return y-up*(x/w)**2
        def gap(x):return depth*max(.001,1-(x/w)**2)**.82
        add(-w,w,lambda x:top(x)-4,lambda x:top(x)+5+gap(x),mouth,.003)
        if depth>10:
            add(-w*.86,w*.86,lambda x:top(x)+1,lambda x:top(x)+gap(x),shade,.0044)
            if teeth:
                add(-w*.78,w*.78,lambda x:top(x)+1,lambda x:top(x)+min(gap(x),depth*.45),white,.0055)
            add(-w*.6,w*.6,lambda x:top(x)+gap(x)-.41*depth*bell(x/(w*.60)),lambda x:top(x)+gap(x),pink,.006)
    def almond(side,m,index):
        closed=m==32 or (m==27 and side==1)
        center=side*(164 if m!=28 else 158)
        if closed:
            def cr(x):return 185+65*((x-center)/132)**2
            add(center-136,center+136,lambda x:cr(x)-22*bell((x-center)/136),lambda x:cr(x)+8*bell((x-center)/136),lash,.005)
            add(side*261,side*316,lambda x:219-.34*(abs(x)-261),lambda x:232-.56*(abs(x)-261),lash,.006)
            return
        inner=[274,267,262,245,248,285,236][index]
        outer=[161,195,145,154,202,155,182][index]
        bottom=[315,305,320,338,300,310,326][index]
        if m==26 and side>0:inner-=19;outer-=19
        def t(x):return (x*side-50)/271
        def upper(x):return inner+(outer-inner)*t(x)-[34,18,42,56,12,13,48][index]*math.sin(t(x)*math.pi)
        def lower(x):return inner+(bottom-inner)*max(0,1-(2*t(x)-1)**2)**.51-13*t(x)
        add(50*side,321*side,upper,lower,white,.002,92,9)
        add(side*139,side*321,lambda x:lower(x)-2,lambda x:lower(x)+1+7*((side*x-139)/182)**1.4,lash,.004)
        cx=center+[-2,42,-3,12,1,0,5][index]
        cy=[238,226,236,231,233,232,229][index]
        rad=[71,66,76,63,65,67,79][index]
        def lens(r,ht,mat,z,shift=0):
            def top(x):return max(upper(x)-1,cy+shift-ht*bell((x-cx)/r))
            def base(x):return min(lower(x),cy+shift+ht*bell((x-cx)/r))
            add(cx-r,cx+r,top,base,mat,z,68,9)
        lens(rad,rad*1.12,rim,.005)
        lens(rad-8,rad*1.12-9,shadow,.0065)
        lens(rad-10,rad*.78,iris,.008,rad*.22)
        lens(rad*.58,rad*.29,glow,.0095,rad*.68)
        lens(rad*.40,rad*.70,pupil,.011,-3)
        # Keep the specular fleck under the open lid on narrowed expressions.
        x=cx-24
        y=max(upper(x)+13,cy-21)
        oval(x,y,11 if m not in (28,31) else 16,13 if m not in (28,31) else 17,shine,.013)
        oval(cx+25,cy+26,5.3,5.3,shine,.013)
        if m==31:
            oval(209*side,304,53,12,tear,.014)
            oval(190*side,301,22,5,shine,.015)
        def thick(x):return [36,33,38,25,36,43,30][index]*max(0,math.sin(t(x)*1.95))**.80
        add(50*side,321*side,lambda x:upper(x)-thick(x),lambda x:upper(x)+3,lash,.016,76)
        y=upper(295*side)
        add(282*side,358*side,lambda x:y-26-(abs(x)-282)*.4,lambda x:y+5-(abs(x)-282)*.795,lash,.017)
        add(298*side,329*side,lambda x:y-24-(abs(x)-298)*1.04,lambda x:y-(abs(x)-298)*1.81,lash,.018)
    for i,m in enumerate(range(25,33)):
        vs=[];fs=[];slots=[]
        for side in (-1,1):
            almond(side,m,i)
            def br(x):
                t=(x*side-98)/210
                y=[108,96+23*side,106,56,124,145,48,81][i]
                return y+[ -28,-15-26*side,-28,25,-6,-80,61,-24][i]*t-22*math.sin(math.pi*t)
            add(98*side,308*side,lambda x:br(x)-6*bell((side*x-203)/105),lambda x:br(x)+6*bell((side*x-203)/105),brow,.006)
            if m in (25,27,28,31,32):
                for j in (-1,0,1):
                    xx=side*(229+j*23)
                    z=350+abs(j)*2
                    add(xx-10,xx+10,lambda x:z-(x-xx)*1.1-4*bell((x-xx)/10),lambda x:z-(x-xx)*1.1+4*bell((x-xx)/10),rose,.004)
        if m==25:smile(66,12,24)
        if m==26:
            add(-52,66,lambda x:456-.002*(x+25)**2,lambda x:456-.002*(x+25)**2+11*bell((x-7)/59),mouth,.004)
        if m==27:smile(83,10,52,451)
        if m==28:oval(0,463,22,25,mouth,.004);oval(0,474,16,9,pink,.006)
        if m==29:smile(51,-3,0,457)
        if m==30:smile(62,-11,0,451)
        if m==31:
            add(-51,51,lambda x:459+11*(x/51)**2+3*math.cos(x/10),lambda x:459+11*(x/51)**2+3*math.cos(x/10)+10*bell(x/51),mouth,.004)
        if m==32:smile(89,5,77,435)
        mesh=bpy.data.meshes.new(names[i])
        mesh.from_pydata(vs,[],fs);mesh.update()
        for material in materials:mesh.materials.append(material)
        for p,slot in zip(mesh.polygons,slots):p.material_index=slot
        ob=bpy.data.objects.new(name.title()+' • '+str(m)+' '+names[i],mesh)
        col.objects.link(ob)
        ob.parent=head;ob.visible_shadow=False;ob.visible_glossy=False;ob.visible_diffuse=False
        for prop in ['hide_viewport','hide_render']:driver(ob,prop,'Expression','v!='+str(m))
        assert not mesh.validate()


def install(rig,name,folder):
    control=rig['root']
    for fn in (add_lashes,add_smile,add_reactions):
        fn(control,rig['parts']['Head'],rig['collection'],name,folder)
    # Keep each actor's own iris color on the nine optional mesh expressions.
    palette=dict(ayla='9163bf',briar='91b891',cleo='da853a',dahlia='85d3dd',emi='68a689',
                 freya='6989bd',gia='f7be53',haru='8fcae6',isla='ab475d',june='99bd8c')
    code=palette.get(name,'68a689')
    iris=np.asarray([(int(code[j:j+2],16)/255)**2.2 for j in (0,2,4)])
    for ob in rig['collection'].objects:
        if ob.type!='MESH' or ' • ' not in ob.name:continue
        for mat in ob.data.materials:
            label=mat.name.split(' • ')[-1].split('.')[0]
            factors={'Iris':(1.,.04),'Iris shade':(.51,.0),'Pupil':(.16,.0),'Reflected light':(.5,.48)}
            if label not in factors:continue
            factor,lift=factors[label]
            mix=next((node for node in mat.node_tree.nodes if node.type=='MIX_RGB'),None)
            if mix:mix.inputs[1].default_value=(*np.minimum(1.,iris*factor+lift),1.)
    control['Expression']=0
    control['Lash weight']=.52
    control['Violet eyes']=0.
    control['Pale lashes']=0.
    control.update_tag()
