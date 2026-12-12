"""Original, adult R6 cast. Run with the TownStoryEngine Python environment."""
from pathlib import Path
import numpy as np,json,shutil,math,random
from math import pi,cos,sin,exp,sqrt
from scipy.interpolate import CubicSpline, PchipInterpolator
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from anime_cast import rgb,blend
R=Path(__file__).resolve().parents[1]
O=R/'finals/Nocturne'
artists=[
('vega','Vega, 27, music producer. Layered ink-blue hair, striped tie and fitted blazer.','ffe0bd','242245','555990','a066d7'),
('roux','Roux, 25, tattoo artist. Loose garnet bun and moto jacket.','f6cbaa','66091e','dc1740','b91b43'),
('eira','Eira, 28, stylist. Pearl fringe and silver zip jacket.','ffe1cb','e6dce1','fffdf8','89544b'),
('kaia','Kaia, 26, fashion photographer. Midnight half-up hair and graphic black tailoring.','d69877','191933','444985','6dc6e2'),
('maeve','Maeve, 29, sound engineer. A choppy black wolf cut and cool grey eyes.','f9d7b6','15131b','555261','6d8793'),
('solene','Solene, 26, florist. Strawberry waves with rose velvet tailoring.','ffe0c7','af7053','ffe1b8','529082'),
('inez','Inez, 27, violinist. Merlot waves, dark jacket and amber eyes.','e4ac86','6e3036','c86865','ba6823'),
('sable','Sable, 28, DJ. Black to scarlet ombre and amber eyes.','ffe3be','15121a','ec0013','974211'),
('lark','Lark, 25, illustrator. Ash shag with a long, loose fringe.','facba6','897672','eacaab','588877'),
('lilac','Lilac, 26, sound designer. Violet wolf cut with scalloped ends.','ffe1bb','34175b','b179ef','9254bd')]
def C(c):return '#'+c
def mix(a,b,t):return C(blend(a,b,t))
def ellipse(d,x,y,w,h,c):d.ellipse((x-w,y-h,x+w,y+h),fill=c)
def stroke(d,pts,w,c):
    xy=CubicSpline(np.linspace(0,1,len(pts)),np.array(pts),bc_type='natural')(np.linspace(0,1,44))
    d.line(list(map(tuple,xy)),fill=c,width=w,joint='curve')
def decal(mood):
    im=Image.new('RGBA',(1024,1024));d=ImageDraw.Draw(im);ink=['#211934','#330e1c','#665362','#10101a','#131019','#422c2b','#2a1115','#100b11'][idx]
    if mood=='blank':return im
    angry=mood in ['furious','angry','evil']
    worry=mood in ['worried','cry','teary','sob','terror','sad','pain']
    wide=mood in ['shock','scream','terror']
    closed=mood in ['sleep','joy','pain','sob']
    flat=mood in ['smug','sus','evil']
    for s in [-1,1]:
        x=512+s*211
        def pts(*ps):return [(x+s*u,v) for u,v in ps]
        def line(ps,w,col=ink):stroke(d,pts(*ps),w,col)
        if mood=='blushing':ellipse(d,x+45*s,695,104,55,'#ed3a59dc')
        else:
            for i in range(21,0,-1):ellipse(d,x+s*53,678,i*4.4,i*1.66,'#ff4766%02x'%round(37*(1-i/22)))
        if idx==0 and s<0:ellipse(d,x-89,677,9,9,'#572636')
        if idx==3:
            for dx,dy in [(57,678),(15,684),(-8,672),(84,663)]:ellipse(d,x+s*dx,dy,5,5,'#904325a8')
        tilt=55 if angry else -42 if worry else -4 if mood in ('happy','blushing','neutral') else 24 if not wide else -2
        if mood=='sus':tilt=s*48
        line([(-145,431+tilt),(-29,365),(69,323-tilt*.42),(130,323-tilt*.46)],9,ink)
        if closed:
            if mood in ['pain','sob']:line([(117,467),(-94,554),(104,591)],25)
            else:line([(-122,550),(-21,593 if mood=='sleep' else 492),(65,570 if mood=='sleep' else 485),(143,535)],20)
        elif mood=='love':
            for j in [-1,1]:ellipse(d,x+j*51,510,64,65,'#de2048')
            d.polygon([(x-110,534),(x+110,534),(x,654)],fill='#de2048')
            ellipse(d,x-58,478,19,19,'#ffffff')
        elif mood=='dizzy':
            line([(sin(t)*t*9,532+cos(t)*t*9) for t in np.linspace(0,13,36)],16)
        else:
            # The medial canthus is low. Leave the sclera open toward the temple.
            inside=(576 if not wide else 518)+(12 if angry else -24 if worry else -5 if mood=="happy" else 0)
            outside=[402,407,415,392,407,412,395,410][idx]+(14 if flat else -11 if angry else -51 if wide else 6 if worry else 0)
            floor=[591,595,596,585,582,594,581,566][idx]+(47 if wide else -6 if flat else 10 if worry else 0)
            t=np.linspace(0,1,90)
            U=inside+(outside-inside)*t-(68 if wide else 16 if angry else 32 if not flat else 24)*np.sin(t*pi)
            upper=[(x+s*(-164+365*u),v) for u,v in zip(t,U)]
            # Leave the tear duct open. The thin lower line grows toward the temple.
            lower=pts((-164,inside),(-111,floor-9),(-32,floor),(35,floor-1),(116,floor-11),
                      (165,floor-21),(189,floor-33),(202,floor-57),(201,outside))
            if wide:
                lower=pts((-164,inside),(-135,inside+58),(-90,floor-17),(-34,floor-2),(44,floor+1),(114,floor-12),(170,floor-42),(195,floor-91),(201,outside))
            mask=Image.new('L',im.size)
            ImageDraw.Draw(mask).polygon(upper+lower[::-1],255)
            eye=Image.new('RGBA',im.size,'#fffefb');e=ImageDraw.Draw(eye)
            cx=x-s*12+(39 if mood=='sus' else -12 if mood=='smug' else 0)
            cy=501+(15 if wide else -3 if angry else 0)
            radius=[87,86,84,82,84,87,82,81][idx] if not wide else 66
            ellipse(e,cx,cy,radius+10,radius*1.09+10,ink)
            for j in range(58):
                q=j/57
                ellipse(e,cx,cy+radius*.56*q,radius*(1-.245*q),radius*(1.09-.592*q),mix(blend(iris,'181631',.64),blend(iris,'ffffff',.17),q))
            ellipse(e,cx,cy+5,radius*.33,radius*.595,'#ffffff')
            e.line([(xx,yy+6) for xx,yy in upper],fill=ink,width=5)
            im.paste(eye,(0,0),mask)
            # A single swept lash with its peak just beyond the iris.
            weight=[53,51,47,57,54,49,56,61][idx] * (.83 if wide else 1.)
            ridge=[(xx+s*(8*u),yy-3-weight*np.sin(1.91*u)**.71) for (xx,yy),u in zip(upper,t)]
            d.polygon(upper+ridge[::-1],ink)
            d.polygon(pts((102,outside-24),(177,outside-46),(231,outside-74),(200,outside+1),(189,outside+51),(181,outside+5)),ink)
            if idx in (0,3,5,6):
                d.polygon(pts((145,outside-19),(173,outside-75),(175,outside-28)),ink)
            base_line=lower[1:-2]
            w=np.linspace(0,1,len(base_line))
            yy=CubicSpline(w,base_line,bc_type='natural')(t)
            d.polygon(list(map(tuple,yy))+[(p[0],p[1]+2+17*u**.86) for p,u in zip(yy,t)][::-1],ink)
            d.polygon(pts((119,floor-12),(213,floor-47),(197,floor-16),(173,floor-11),(115,floor+3)),ink)
            if wide:stroke(d,lower,6,ink)
        if mood in ['teary','cry','sob']:
            if mood!='teary':
                line([(85,579),(101,723),(113,850)],32,'#6ebdfad9')
                line([(78,587),(96,726),(106,830)],6,'#ffffff')
            ellipse(d,x+65*s,580,64,16,'#78c9ff')
            ellipse(d,x+72*s,576,29,5,'#ffffff')
    if mood=='blushing':ellipse(d,512,759,43,16,ink)
    elif mood in ['talk','shock','scream','terror','grin','cry','furious','sob','joy']:
        a,b=(56,29) if mood=='talk' else (40,35) if mood=='shock' else (86,49) if mood in ('grin','joy') else (72,75)
        ellipse(d,512,763,a,b,ink)
        ellipse(d,512,763+b*.53,a*.62,b*.34,'#b74960')
        d.rounded_rectangle((512-.67*a,766-.83*b,512+.66*a,765-.44*b),10,'#fffafb')
    elif mood=='angry':
        d.rounded_rectangle((447,724,579,784),24,ink);d.rounded_rectangle((459,733,567,756),9,'#fff9ee')
    elif mood in ('worry','sus','pain','sad','teary','worried'):stroke(d,[(450,766),(497,740),(542,748),(576,765)],12,ink)
    elif mood in ('smug','evil'):stroke(d,[(421,751),(498,773),(561,755),(609,707)],13,ink)
    elif mood in ('happy','blushing','love'):stroke(d,[(438,748),(507,781),(575,750)],12,ink)
    else:stroke(d,[(463,756),(511,751),(555,756)],13,ink)
    return im.resize((768,768),Image.Resampling.LANCZOS)

def geometry(**kw):return dict(verts=[],uvs=[],faces=[],normals=[],**kw)
def grid(g,pos,uv,cap=False):
    m,n,_=pos.shape
    start=len(g['verts'])
    g['verts']+=np.round((pos*[-1,1,-1]).reshape(-1,3),5).tolist()
    g['uvs']+=np.round(uv.reshape(-1,2),6).tolist()
    for j in range(m-1):
        for i in range(n-1):
            k=start+j*n+i;g['faces'].append([k,k+1,k+n+1,k+n])
    if cap:g['faces']+=[list(range(start+n-2,start-1,-1)),list(range(start+(m-1)*n,start+n*m-1))]
def headmesh(g):
    profile=[(-.582,.27,.26),(-.556,.404,.417),(-.485,.526,.505),(-.353,.602,.577),(-.2,.631,.603),(.22,.637,.613),(.39,.617,.599),(.513,.538,.51),(.585,.399,.41),(.619,.2,.2)]
    a=np.linspace(-pi,pi,57)
    f=lambda x:np.sign(x)*abs(x)**.79
    pos=np.array([np.stack([w*f(np.sin(a)),a*0+h,b*f(np.cos(a))],1) for h,w,b in profile])
    uv=np.stack([np.clip(.5+pos[:,:,0]/1.26,.001,.999),.5-pos[:,:,1]/1.25],2)
    uv[:,:,0]=np.where(abs(a)>pi/2,np.where(a>0,.999,.001),uv[:,:,0])
    grid(g,pos,uv,True)
def hairtex(profile=None):
    # Eight ink and graphite washes. One U sweep is the entire width of
    # a flat ribbon. Value changes run with the hair, never across its flow.
    image=Image.new('RGB',(4096,1024))
    r=np.random.default_rng(131)
    x=np.arange(512,dtype='f')[None,:]/512
    y=np.arange(1024,dtype='f')[:,None]/1024
    low,high=[
      ((10,10,21),(95,99,140)),((19,3,14),(167,23,45)),
      ((157,139,149),(249,243,243)),((8,8,20),(81,87,136)),
      ((8,7,11),(92,89,95)),((93,52,44),(255,205,162)),((38,9,22),(166,79,77)),((4,3,8),(64,59,65))
    ][idx]
    if name=='lark':low,high=(63,48,53),(227,204,188)
    if name=='lilac':low,high=(19,7,43),(158,104,226)
    if profile:low,high=rgb(profile[5]),rgb(profile[6])
    lo,hi=np.array(low),np.array(high)
    for k in range(8):
        u=x+.016*np.sin(6.1*y+8*x+k)*np.sin(np.pi*x)
        def pen(n):
            vals=r.normal(0,1,n+1)
            f=np.clip(u*n,0,n-.001);i=np.int32(f)
            return vals[i]*(1-f+i)+vals[i+1]*(f-i)
        grain=.048*pen(8)+.048*pen(31)+.050*pen(135)+.026*pen(276)
        v=y+.037*np.sin(3.9*x+1.7*k)+.009*pen(64)
        gloss=.239*np.exp(-((v-.29-.022*(k%3))/.14)**2)+.101*np.exp(-((v-.76)/.118)**2)
        a=[.294,.33,.674,.324,.334,.521,.384,.32][idx]+(k%4-2)*.047
        if name=="lark":a+=.149
        if name=="lilac":a+=.075
        val=a+gloss+grain*(.77 if idx==2 else 1.05)-.24*np.exp(-(v/.148)**2)+.093*np.sin(pi*x)**2
        # Long, individually tapered accents with slight variation in curvature.
        for j in range(62):
            h=r.uniform(.08,.98);wide=r.uniform(.6,2.8)
            c=r.uniform(2,507)+r.uniform(1,10)*np.sin(y*6+r.uniform(-3,3))
            span=r.uniform(.08,.51)
            q=np.arange(-4,5)[None,:]
            col=np.clip(np.int32(c)+q,0,511)
            val[np.arange(1024)[:,None],col]+=r.choice([-.15,.116,.088,-.09])*np.exp(-((col-c)/wide)**2)*np.exp(-((y-h)/span)**2)
        val-=.154*(np.exp(-x*24)+np.exp((x-1)*26))
        if profile:val=.49+.54*(val-.5)
        palette=lo+(hi-lo)*val[:,:,None]
        # Reserved narrow swatches for individual exposed fibers.
        for j,f in enumerate([.05,.22,.55,.80]):
            palette[:,j*5:j*5+5,:]=lo+(hi-lo)*((.302+.665*f if idx==2 else f)+.12*np.sin(y*5))[:,:,None]
        if idx==7:
            fade=np.clip((v-.342)/.51,0.,1.)[:,:,None]
            fade=fade*fade*(3-2*fade)
            ends=np.array([87,192,196]) if profile else np.array([147,0,10])+palette*np.array([2.9,.17,.29])
            palette=palette*(1-fade)+fade*ends
        image.paste(Image.fromarray(np.uint8(np.clip(palette,0,255))),(512*k,0))
    return image
def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-8)
def lock(points,normal=(0,0,1),fines=5,tone=None,blunt=False,sheen=0):
    """Sweep a gently cambered lock. Author the spine in x, height, depth and half-width."""
    c=np.array(points,float)
    lengths=np.linalg.norm(np.diff(c[:,:3],axis=0),axis=1)
    knots=np.r_[0,np.cumsum(lengths**.88)]
    knots/=knots[-1]
    n=min(50,max(len(c)*5,round(lengths.sum()*15),23))
    t=np.linspace(0,1,n)
    curve=CubicSpline(knots,c[:,:3],bc_type='natural')
    center=curve(t)
    radii=PchipInterpolator(knots,c[:,3])(t)[:,None]
    tangent=unit(curve(t,1))
    pole=np.array(normal,float)
    if pole.ndim==2:pole=unit(CubicSpline(knots,pole,bc_type='natural')(t))
    side=unit(np.cross(tangent,pole))
    for j in range(1,n):
        if side[j]@side[j-1]<0:side[j]*=-1
    # Limit the inside rail on tight bends. This avoids a crease that looks like a cut.
    bend=np.linalg.norm(np.gradient(side,axis=0),axis=1)/np.maximum(np.linalg.norm(np.gradient(center,axis=0),axis=1),.001)
    cap=.78/np.maximum(.2,bend)
    radii[:,0]=np.minimum(radii[:,0],cap)
    face=unit(np.cross(side,tangent))
    h=rng.randrange(8) if tone is None else tone
    g=t[:,None]
    def surface(f):
        return center[:,None,:]+(f[:,:,None]*side[:,None,:]+(.154*(1-f*f))[:,:,None]*face[:,None,:])*radii[:,None,:]
    w=np.broadcast_to(np.linspace(-1,1,7 if c[:,3].max()>.05 else 4),(n,7 if c[:,3].max()>.05 else 4))
    v=.01+.98*g
    if idx==7:
        # Ombre boundaries follow world height, even when a lock ends just below the eye.
        v=np.clip(.486-.48*center[:,1:2]+sheen,.009,.991)
    uv=np.stack([(h+.044+.948*(w+1)*.5)/8,np.broadcast_to(v,w.shape)],-1)
    grid(H,surface(w),uv)
    for j in range(fines):
        a=((j+fib_rng.uniform(.19,.81))/fines)*2-1
        if j==0:a=-1.04
        if j==fines-1:a=1.029
        drift=fib_rng.uniform(-.085,.085)*np.sin(g*pi)
        p=surface(a+drift)[:,0,:]
        taper=np.sin(.004+g*3.131)**.77
        p+=face*(.001+fib_rng.uniform(.002,.009)*taper)
        if abs(a)>1:
            p+=side*a*(fib_rng.uniform(.007,.028)*taper**2)
            if not blunt:p+=tangent*fib_rng.uniform(-.018,.038)*g**5
        half=fib_rng.uniform(.0012,.0031)*taper
        line=np.stack((p-side*half,p+side*half),1)
        color=fib_rng.choices([0,1,2,3],[3,4,2,1])[0]
        uu=np.full((n,2),(h+(2.5+color*5)/512)/8)
        grid(H,line,np.stack((uu,np.tile(v,(1,2))),-1))

def sweep(s,coords,width,depth,normal=0,fines=6,tone=None,blunt=False,shift=0):
    """Screen-space art direction for each lock, with depth at every anchor."""
    assert len(coords)==len(depth)==len(width)
    pts=[(x*s+shift,y,z,max(.0011,w)) for (x,y),z,w in zip(coords,depth,width)]
    lock(pts,(s*normal,0,1),fines,tone,blunt)

def thread(coords,d=.85,r=.014,normal=0,tone=None):
    z=np.linspace(d-.06,d+.02,len(coords)) if np.isscalar(d) else d
    w=[r*(.18+.82*sin(i*pi/(len(coords)-.4))**.6) for i in range(len(coords)-1)]+[.001]
    sweep(1,coords,w,z,normal,2 if r>.019 else 0,tone)

def foundation():
    # Buried scalp, small enough to leave space beneath the bangs.
    a=np.linspace(-pi,pi,97)
    theta=np.linspace(.003,1,29)[:,None]*(2.49-1.47*np.clip((np.cos(a)-.28)/.52,0,1))
    w=np.sin(theta)**.82
    shape=lambda v:np.sign(v)*abs(v)**.78
    grid(H,np.stack([.688*w*shape(np.sin(a)),.811*np.cos(theta),.71*w*shape(np.cos(a))-.048],-1)[::-1],
          np.stack(np.meshgrid(np.linspace(.133,.247,len(a)),np.linspace(.76,.013,len(theta))),-1))
    # Long back layers finish separately, following the curve over the shoulders.
    for j in range(-8,9):
        f=j/8;x=.71*f
        bottom=[-1.95,-1.28,-1.91,-2.03,-1.548,-1.92,-2.19,-1.985][idx]+.186*f*f+rng.uniform(-.108,.114)
        flare=[.154,.194,.049,.136,.12,.312,.329,.171][idx]
        phase=.086*sin(j*4.45+.5)
        lock([(f*.07,.886,-.08,.051),(.71*x,.722,-.546+.124*f*f,.151),
              (x,.251,-.805+.235*f*f,.172),(x*.967,-.45,-.798+.184*f*f,.153),
              (x+phase+flare*f*.53,bottom*.664,-.812+.153*f*f,.142),
              (x+phase+flare*f*.83,bottom*.89,-.77+.121*f*f,.109),
              (x*.88+phase*.94+flare*f*.84+sin(j*3.99)*.098,bottom,-.726,.002)],(0,0,-1),4)
    for s in (-1,1):
        for j in range(7):
            f=j/6;z=.399-.936*f
            tip=[-.83,-.66,-1.41,-.688,-.78,-.72,-.81,-.89][idx]+.157*sin(3.82*j+s)
            r=.704+.046*sin(j*1.7+.8)
            pts=[(.01*s,.874,.135-.315*f,.035),(.415*s,.765,.704*z,.133),
                 (.655*s,.471,z*.94,.144),((r+.013)*s,.098,z,.123),
                 (r*s,-.3,z,.138),((r+.088*sin(j*4.1))*s,tip*.77,z+.02,.087),
                 ((r-.081+.122*sin(j*2.35))*s,tip,z+.082,.001)]
            lock(pts,[(0,1,0),(.61*s,.76,z),(.8*s,.36,z),(s,0,z),(s,0,z),(s,0,z),(s,0,z)],4)
        # A dark underlayer joins the crown and the base of the bangs.
        for j in range(4):
            f=j/3
            sweep(s,[(.005,.838),(.28,.73),(.495,.49),(.54+.15*f,.233),(.614+.067*f,-.093)],
                  [.061,.167,.17,.125,0],[.062,.449,.577-.148*f,.558-.184*f,.468-.176*f],.48,4,0)

def twist(x,y,z,r):
    """Bundles wound over a soft knot. Crossings on the front and rear have distinct depths."""
    a=np.linspace(-pi,pi,43);b=np.linspace(-1.569,1.569,22)[:,None]
    m=r*np.cos(b)*.89
    grid(H,np.stack([x+m*np.sin(a),y+r*.83*np.sin(b)+0*a,z+m*np.cos(a)],-1),
         np.stack(np.meshgrid(np.linspace(.134,.247,len(a)),np.linspace(.93,.04,len(b))),-1))
    for j in range(12):
        q=j*pi/6
        phi=np.linspace(-1.59,1.69,8)
        pts=[];norm=[]
        for t in phi:
            a=q+t*.97
            f=r*(1+.115*sin(q*4.38))*cos(t)
            pts.append((x+f*sin(a),y+r*.92*sin(t),z+f*cos(a),r*(.085+.36*cos(t))))
            norm.append((cos(t)*sin(a),sin(t),cos(t)*cos(a)))
        lock(pts,norm,4)

def crown():
    # The two banks of the part lift, then fan away from each other.
    lifts=[1.187,.989,.89,1.033,.986,1.016,1.161,1.058]
    y=lifts[idx]
    for s in (-1,1):
        # Move from the part to the side of the head without reversing a rail.
        # The last bands lay flat onto the back and tuck under the long lengths.
        for j in range(13):
            f=j/12
            phi=-.591+1.79*f
            ux=cos(phi);uz=-sin(phi)
            h=y-.122*(2*f-.795)**2+.012*cos(j*2.68+s*.71)
            dx=.028*s if idx==0 else -.022*s if idx==3 else 0
            height=.037*sin(j*3.21+s)
            tip=(-.31 if idx==1 else -.56 if idx!=2 else -1.416)-.14*cos(j*2.42+s)
            radius=(.743+.019*sin(4.65*j+.89*s))*(.979 if idx==2 else 1.)
            p=[(dx,h-.088,uz*.461,.063),(.181*s*ux+dx,h,uz*.554,.128),
               (.42*s*ux,h-.137,uz*.668,.15),(.667*s*ux,.523+height,uz*.762,.14),
               (radius*s*ux,.206+height,uz*.828,.127),
               ((radius-.014)*s*ux,-.164,uz*.763-.045,.092),
               ((radius-.113)*s*ux,tip,uz*.721-.118,.001)]
            normals=[(0,1,uz*.42),(.21*s*ux,1,.53*uz),(.531*s*ux,.77,uz),
                     (.823*s*ux,.45,uz),(s*ux,.22,uz),(s*ux,0,uz),(s*ux,0,uz)]
            lock(p,normals,5)
    # Seal the small hollow at the part, below the visible top strands.
    lock([(.003,y-.125,-.427,.064),(-.011,y-.092,-.161,.081),(.016,y-.11,.202,.087),(.009,y-.189,.451,.072)],(0,1,0),2,0)
    return y

def falls():
    # Front lengths are planned as distinct curves with their own weight and rhythm.
    # Coordinates at shoulder, waist, bend, and end, with a separate open edge.
    designs=[
        [(.57,.716,.84,.53,-2.11),(.64,.58,.47,.75,-1.85),(.602,.87,.73,1.056,-1.896),(.58,.459,.395,.323,-2.073),(.71,.916,1.09,.961,-1.793)],
        [(.585,.593,.48,.732,-1.86),(.58,.765,.99,.844,-1.321),(.547,.424,.637,.385,-1.666)],
        [(.648,.631,.581,.448,-1.944),(.72,.73,.768,.669,-1.836),(.581,.549,.493,.319,-1.518)],
        [(.528,.396,.72,.584,-2.133),(.582,.69,.94,.572,-2.001),(.554,.427,.57,.302,-1.849),(.72,.717,1.044,.781,-1.983)],
        [(.527,.65,.962,.666,-2.043),(.584,.93,1.107,.946,-1.882),(.448,.452,.63,.392,-1.75),(.609,.811,.794,.937,-2.203),(.537,.729,.704,.51,-1.889)],
        [(.507,.405,.764,.547,-2.145),(.56,.457,.696,.957,-1.947),(.635,.885,1.134,.791,-1.868),(.67,.752,.999,1.193,-1.685),(.512,.26,.707,.584,-1.786)],
        [(.56,.69,1.024,.655,-2.174),(.635,.931,1.177,1.486,-1.919),(.459,.417,.795,.412,-1.981),(.578,.758,.861,.988,-2.274),(.68,.905,1.024,1.355,-1.768)],
        [(.46,.374,.778,.467,-2.263),(.503,.526,.749,1.073,-1.26),(.672,.59,.833,.624,-2.01),(.566,.441,.647,.392,-1.832)]]
    for s in (-1,1):
        for j,(a,b,c,d,e) in enumerate(designs[idx]):
            if idx==2 and s<0 and j==2:continue
            if idx==2 and j!=2:e+=.153*s
            e+=.083*sin(j*5.71+.67*s)+(.255 if idx==1 and s<0 else 0)
            p=.052*sin(j*3.69+s*2.1)
            d+=p*2
            if idx==0 and s<0:b+=.078;d+=.169*sin(j*1.42);e+=.089
            if idx==3 and s>0:b-=.046;c+=.098
            # Shoulder gathers in, then falls freely, with varying depths.
            w=([.157,.121,.092,.067,.047] if idx!=2 else [.123,.101,.033])[j]
            if idx==1:w*=.82
            z=.682+(.061 if j in (0,3) else 0)+.026*j
            # Roll the ends onto the inside of the wave. Keep a thin edge of light between turns.
            if idx==4:
                turns=[
                    [(.924,-1.323),(1.018,-1.687),(.941,-1.983),(.716,-2.083)],
                    [(1.179,-1.307),(1.283,-1.594),(1.226,-1.841),(1.094,-1.98)],
                    [(.641,-1.312),(.598,-1.55),(.435,-1.787),(.281,-1.861)],
                    [(.804,-1.403),(.953,-1.777),(.875,-2.051),(.678,-2.136)],
                    [(.787,-1.295),(.882,-1.603),(.807,-1.806),(.671,-1.869)]][j]
                sweep(s,[(.565,.433),(.688,-.076),(a,-.58),(b,-1.064)]+[(x+p,h+.029*s) for x,h in turns],
                    [.043,.119,w,1.03*w,w*.91,w*.693,w*.28,.001],[.364,.475,.61,z+.015,z+.127,z+.106,z+.08,z+.04],.15,7)
                continue
            if idx==6:
                turns=[
                    [(1.034,-1.403),(.979,-1.718),(.809,-2.032),(.912,-2.214)],
                    [(1.097,-1.426),(1.17,-1.744),(1.444,-1.925),(1.692,-1.807)],
                    [(.772,-1.284),(.756,-1.581),(.572,-1.795),(.329,-1.943)],
                    [(.88,-1.421),(.821,-1.737),(.718,-2.029),(.807,-2.209)],
                    [(1.141,-1.339),(1.229,-1.667),(1.367,-1.779),(1.596,-1.703)]][j]
                w=[.188,.172,.133,.071,.05][j]
                sweep(s,[(.583,.401),(.685,-.083),(a,-.55),(b,-1.02)]+[(x+p*.6,h+.034*s) for x,h in turns],
                    [.041,.114,.123,w,w*1.08,w*.85,w*.42,.001],[.389,.464,.584,z+.01,z+.082,z+.053,z+.061,z+.039],.09,8)
                continue
            if idx==5:
                turns=[
                    [(.528,-1.289),(.808,-1.52),(.826,-1.754),(.666,-1.995),(.773,-2.168)],
                    [(.591,-1.302),(.818,-1.478),(.912,-1.687),(.786,-1.888),(.661,-1.921)],
                    [(1.127,-1.215),(1.205,-1.411),(1.101,-1.646),(.956,-1.792),(.978,-1.945)],
                    [(1.041,-1.269),(1.29,-1.408),(1.385,-1.602),(1.279,-1.786),(1.126,-1.743)],
                    [(.462,-1.241),(.705,-1.524),(.677,-1.751),(.52,-1.947),(.564,-2.108)]][j]
                w=[.144,.132,.138,.081,.064][j]
                sweep(s,[(.572,.413),(.704,-.139),(a,-.531),(b,-.942)]+[(x+p,h+.047*s) for x,h in turns],
                      [.038,.118,.102,w,w,w*.894,w*.67,w*.35,.001],[.347,.463,.606,z+.048,z+.1,z+.083,z+.114,z+.07,z+.031],.12,7)
                continue
            if idx==1 and j==1:
                sweep(s,[(.521,.38),(.688,-.083),(.645,-.564),(.923,-.963),(1.018,-1.108),(1.289,-1.16+.06*s)],
                     [.03,.121,.134,.112,.081,.001],[.282,.458,.592,.69,.724,.7],.149,6)
                continue
            sweep(s,[(.553,.443),(.681+p*.52,-.052),(a,-.552),(b+p*.75,e*.482),
                 (c+p,e*.758),(d,e)],[.053,.132,w,w*1.05,w*.721,.002],
                 [.35,.469,.61,z+.044,z+.128,z+.104],.13,7 if j<3 else 4)
        if idx==2:continue
        # The slender strands start inside a wider lock and separate at the shoulder.
        for j in (range(3) if idx not in (4,5,6) else ()):
            a,b,c,d,e=designs[idx][j]
            p=sin(j*2.6+s)*.155
            sweep(s,[(.661,-.064),(a,-.548),(b+p,e*.56),(c+.124*np.sign(j-1),e*.81),
                (d+.212*sin(j+s*.624),e+.117*cos(j*2.34+s))],[.018,.045,.028,.018,.001],
                [.485,.605,.781,.848,.873],.09,3)
        if idx in (4,5,6):
            r=1.337+.044*s
            thread([(.647*s,-.291),(.715*s,-.752),(1.061*s,-1.091),(r*s,-1.397),((r-.005)*s,-1.656),((r-.141)*s,-1.862)], [.467,.648,.72,.771,.786,.74],.025)
            if idx==6:
                sweep(s,[(.649,.09),(.684,-.251),(.778,-.512),(.965,-.726),(1.171,-.761+.043*s)],
                     [.019,.102,.062,.027,0],[.409,.517,.59,.672,.61],.2,4)
                thread([(.609*s,-.529),(.49*s,-.897),(.705*s,-1.228),(.679*s,-1.545),(.442*s,-1.774),(.24*s,-1.771)],.841,.019)
            if idx==5:
                thread([(.548*s,-.881),(.451*s,-1.204),(.736*s,-1.492),(.864*s,-1.835),(.72*s,-2.069),(.775*s,-2.172)],.876,.027)
        if idx in [0,3,5,7]:
            end=1.24 if idx==5 else .975
            sweep(s,[(.686,-.115),(.61,-.551),(.723,-.874),(end,-.991), (end+.115,-.92+.04*s)],
                  [.02,.073,.068,.025,.001],[.393,.574,.724,.68,.603],.09,3)
            if idx==5:
                thread([(.69*s,-.686),(.99*s,-.87),(1.142*s,-.831),(1.144*s,-.696),(.997*s,-.682)],.677,.011)

def cheeks():
    # Short hooked cheek locks. Tuck each successive layer in toward the jaw.
    for s in (-1,1):
        if idx==2:
            sweep(s,[(.381,.743),(.596,.459),(.636,-.027),(.584,-.412),(.377,-.72+.102*s)],
                  [.061,.097,.093,.054,.001],[.417,.515,.536,.583,.664],.25,6)
            continue
        count=([2,3,0,2,2,3,3,3] if s==-1 else [3,2,0,3,3,2,2,2])[idx]
        for j in range(count):
            f=j/(count-1)
            bend=.694+.103*f+.042*sin(j*3.68+idx+s)
            tip=[.322,.376,.3,.229,.293,.314,.225,.228][idx]+.063*f-.044*s+.07*cos(3.687*j+s+idx)
            end=[-.314,-.411,-.42,-.274,-.313,-.287,-.309,-.235][idx]-.183*f-.033*s+.061*sin(j*4.2+idx+s)
            if idx==1 and j==1:end-=.141
            z=.784-.054*f
            sweep(s,[(.282,.76),(.534+.085*f,.442),(bend-.026,.076-.078*f),(bend-.105,end+.171),
                     ((tip+bend)*.493,end+.035+.044*sin(j*4.29+idx)),(tip,end)],
                [.011,.095,.113,.108,.042,.001],[.513,.633,.69-.023*f,z,z+.019,z+.041],.21,6)
        thread([(s*.47,.52),(s*.722,.23),(s*.726,-.15),(s*.484,-.393),(s*.323,-.408)],
                [.56,.699,.786,.833,.858],.009)
        if idx==1:
            sweep(s,[(.428,.557),(.577,.265),(.543,-.142),(.467,-.482),(.493,-.762+.063*s)],
                     [.044,.076,.055,.031,0],[.487,.65,.679,.752,.786],.169,5)
            continue
        # Open loops by the temples.
        for j in range(2):
            a=.966+.103*cos(s*2.45+j*1.81)
            e=-.56+.126*sin(s+j*2.08)
            sweep(s,[(.474,.641),(.76,.301),(a,.028),(a-.08,-.221),(.692+.12*sin(j+s+idx),e)],
                    [.021,.058,.043-j*.029,.024-.017*j,.001],[.489,.558,.516,.431,.396],.32,3)


def fringe(y):
    """Separate design paths for each side. Numbers specify the last three
    stations after the root and the glide across the forehead."""
    flip={0:1,3:-1,4:1,5:-1,6:1}[idx]
    part={0:-.117,3:-.184,4:-.078,5:.081,6:.13}[idx]
    # Each clump has its own root spread, accent, trajectory and endpoint.
    banks={
       0:[(-.45,-.59,.26,-.734,.122,-.931,.089,.096),(-.385,-.476,.303,-.533,.141,-.661,-.009,.133),
          (-.281,-.306,.271,-.383,.173,-.532,.15,.138),(-.172,-.195,.298,-.156,.132,-.267,.023,.097),
          (-.091,-.135,.362,-.049,.163,-.106,-.069,.112),(-.07,.02,.342,.151,.134,.16,-.041,.139),
          (.054,.168,.354,.308,.184,.51,.113,.119),(.223,.461,.392,.644,.205,.835,.198,.154)],
       3:[(-.46,-.542,.396,-.676,.259,-.701,.073,.117),(-.32,-.461,.254,-.578,.144,-.669,.07,.118),
          (-.25,-.229,.303,-.26,.159,-.401,.089,.118),(-.154,-.172,.235,-.08,.126,-.157,.006,.121),
          (.012,.035,.348,.061,.138,-.018,.04,.122),(.114,.227,.407,.302,.247,.252,.094,.121),
          (.269,.474,.345,.511,.141,.69,.033,.138),(.267,.394,.467,.579,.31,.814,.323,.103)],
       4:[(-.325,-.543,.312,-.816,.089,-1.044,.122,.12),(-.261,-.434,.335,-.524,.19,-.715,.145,.156),
          (-.222,-.312,.283,-.299,.147,-.427,.073,.124),(-.114,-.204,.298,-.126,.187,-.147,.055,.128),
          (-.081,.008,.291,.083,.104,-.036,-.035,.126),(.05,.179,.386,.36,.214,.391,.098,.115),
          (.162,.338,.283,.496,.158,.594,.004,.136),(.236,.432,.392,.673,.264,.836,.314,.092)],
       5:[(-.429,-.566,.277,-.752,.141,-.911,.175,.137),(-.328,-.351,.316,-.421,.19,-.596,.094,.155),
          (-.228,-.229,.377,-.142,.169,-.026,.058,.13),(-.12,-.019,.35,.088,.193,.105,.027,.134),
          (.019,.195,.41,.248,.184,.412,.101,.109),(.249,.428,.354,.642,.158,.766,.064,.148)],
       6:[(-.345,-.511,.344,-.633,.184,-.819,.02,.142),(-.244,-.303,.327,-.406,.193,-.551,.123,.129),
          (-.158,-.211,.462,-.134,.226,-.219,.092,.129),(-.03,-.108,.296,-.039,.119,.118,.019,.13),
          (.03,.071,.354,.185,.183,.15,.016,.141),(.145,.284,.249,.378,.15,.521,.166,.14),
          (.302,.484,.371,.556,.191,.725,.135,.152)]}
    for j,(b,u,v,x,z,p,q,r) in enumerate(banks[idx]):
        side=1 if u>0 else -1
        h=.675+.044*sin(j*1.567+.75*idx)
        lift=.064*cos(j*3.692+idx*.62)
        depth=.813-.204*abs(u)**1.3+lift*.37
        sweep(flip,[(part+.038*side,y-.119),(.709*b+part*.29,h),(u,v),(x,z),(p,q)],
              [.04,r*1.153,r,r*.64,0],[.294,.627+.04*cos(j*2.52),depth,depth+.043,depth+.011],.19*side,7)
    # A long lock lifted at the root crosses a shorter one. Its thin
    # companion curves separate before the tip to expose pockets of skin.
    detail={
       0:[(-.122,1.11),(-.218,.942),(-.104,.611),(.207,.391),(.493,.329),(.687,.392)],
       4:[(-.051,.943),(-.147,.82),(-.079,.621),(.067,.47),(.127,.246),(.261,.159)],
       3:[(-.122,.993),(-.24,.8),(-.09,.528),(.12,.465),(.321,.543),(.416,.654)],
       5:[(.088,.884),(-.089,.824),(-.18,.53),(-.015,.334),(.202,.314),(.386,.413)],
       6:[(.127,1.1),(.018,.941),(-.071,.669),(.001,.425),(.144,.33),(.399,.274)]}[idx]
    sweep(flip,detail,[.015,.047,.058,.042,.022,.001],[.243,.581,.827,.935,.948,.865],.01,5,3)
    if idx in (0,4,6):
        sweep(flip,[(part,.81),(part-.12,.551),(-.085,.292),(.049,.105),(.013,-.039)],
             [.01,.063,.052,.024,.001],[.473,.796,.839,.883,.905],.04,4,2)
        thread([(part,.752),(part-.108,.486),(-.193,.256),(-.302,.163),(-.418,.178)],
               [.603,.826,.878,.823,.807],.012)
    if idx==4:
        thread([(-.088,.829),(.189,.651),(.307,.373),(.245,.164),(.154,.056)], [.616,.794,.862,.881,.871],.023)
        sweep(-1,[(.199,.76),(.397,.659),(.46,.48),(.667,.353),(.836,.441)],
              [.026,.053,.049,.028,0],[.54,.677,.79,.742,.638],.11,5,2)
    if idx==3:
        thread([(.086,.94),(.291,.688),(.254,.431),(.033,.322),(-.129,.401)], [.341,.682,.837,.878,.857],.017)
    if idx==5:
        thread([(.01,.902),(-.274,.666),(-.306,.38),(-.197,.199),(.018,.162)], [.498,.751,.817,.876,.852],.022)

def shoulders_wolf():
    # Stepped layers around the collar. Offset lengths so the two
    # silhouettes read differently all the way down to the scapula.
    for s in [-1,1]:
        for j in range(6):
            a=j/5
            phase=cos(j*2.17+s)
            h=-1.491+.179*phase+.087*s
            x=.503+.231*a
            c=.414+.233*a+phase*.065
            w=.077+.041*cos(pi*a*.77)
            sweep(s,[(.548,.32),(.672+.059*phase,-.05),(.692+.037*a,-.307),
                    (x,-.631+.051*phase),(c+.079,-.924),(c+.131,h+.186),
                    (c-.026+.242*sin(j*2.097+s),h)],
                 [.042,.116,.126,.122,w+.03,w*.761,.001],
                 [.33,.428,.526,.699,.777-.049*a,.797-.03*a,.765],.22,6)
        for j in range(3):
            f=j/2
            h=-.87-f*.377-.091*s
            a=.853+f*.05+.03*s
            sweep(s,[(.665,.167),(.747,-.182),(.627,-.556),(.739,h+.125),(a,h), (a+.183,h+.065)],
                  [.026,.079,.11,.095,.037,0],[.312,.418,.571,.716,.758,.69],.155,5)
        sweep(s,[(.634,-.163),(.547,-.579),(.46,-.812),(.336,-.982+.086*s),(.114,-1.057+.07*s)],
              [.013,.101,.088,.042,.001],[.528,.729,.779,.851,.882],.079,6)
    thread([(-.78,-.175),(-.878,-.456),(-.716,-.79),(-.743,-1.087),(-.942,-1.279)], [.31,.454,.627,.705,.702],.021)
    thread([(.722,-.152),(.609,-.488),(.726,-.809),(.938,-.874),(1.128,-.791)],.709,.018)

def side_flicks(y):
    # Separate silhouettes on the right and left. Each curve grows from
    # under a larger section and turns in the direction of the local flow.
    routes={
      0:[(-1,.756,.523,1.041,.561,.131),(-1,.827,.293,1.016,.444,.094),
         (-1,.99,.119,1.226,.234,.15),(-1,.895,.031,1.05,-.219,.065),
         (1,.912,.707,1.019,.798,.058),(1,.814,.466,1.143,.497,.143),
         (1,.791,.283,.989,.251,.117),(1,.982,.163,1.275,.464,.129),(1,.847,-.044,1.058,.113,.078)],
      4:[(-1,.876,.397,1.082,.534,.102),(-1,.939,.152,1.166,.249,.116),(-1,.976,.044,1.203,.075,.095),
         (1,.9,.611,1.16,.527,.047),(1,.777,.345,1.11,.417,.125),(1,.9,.154,1.083,.26,.123),(1,.878,.028,1.149,.092,.078)],
      3:[(-1,.762,.344,.921,.425,.075),(-1,.922,.047,1.203,.129,.082),
         (1,.89,.021,1.136,.246,.06)],
      5:[(-1,.752,.33,1.095,.453,.111),(-1,.819,.208,1.187,.332,.141),(-1,.904,-.037,1.123,.103,.122),
         (1,.846,.456,1.012,.609,.092),(1,.81,.245,1.091,.273,.113),(1,.945,.168,1.121,.193,.067),(1,.823,.067,1.053,.262,.072)],
      6:[(-1,.866,.402,1.066,.383,.095),(-1,.854,.137,1.236,.216,.176),(-1,.862,.055,1.06,.009,.087),
         (1,.797,.362,1.097,.338,.134),(1,.903,.202,1.166,.337,.118),(1,.886,.107,.997,.214,.093)],
      7:[(-1,.872,.521,1.176,.398,.086),(-1,.903,.353,1.137,.481,.098),(-1,.951,.17,1.104,.033,.061),
         (1,.835,.274,1.063,.078,.062)]}
    for j,(s,x,m,tip,end,w) in enumerate(routes[idx]):
        z=.478+.119*cos(j*3.92+idx)
        l=min(end,m)-.03
        if end<m:l=.644*m+.356*end
        sweep(s,[(.073,y-.083),(.327,y-.071-.069*(j%3)),(.59,(y+m)*.484),
                (x,m),(x*.48+.52*tip,l),(tip,end)],
             [.035,.102,w*1.141,w*.741,.321*w,.001],[.157,.395,z+.166,z+.062,z-.029,z-.13],.21,6)
    if idx in (0,3,4,7):
        thread([(-.049,y-.113),(-.326,y+.041),(-.566,y-.043),(-.783,y-.37),(-1.02,y-.571),(-1.214,y-.562)],.155,.018)
        thread([(.142,y-.138),(.465,y-.066),(.757,y-.309),(.903,y-.611),(1.117,y-.706)],.194,.012)
    if idx==0:
        thread([(-.638,.467),(-1.074,.247),(-1.123,-.014),(-1.052,-.161)],.414,.024)
        thread([(.511,.647),(.769,.537),(1.061,.504),(1.203,.371),(1.095,.177)],.521,.016)
        thread([(.311,.978),(.597,.681),(.847,.407),(1.157,.374),(1.259,.556)],.497,.029)
    if idx==4:
        thread([(.066,.943),(.37,1.053),(.717,.858),(.878,.617),(1.176,.506)],.154,.02)
        thread([(-.239,.82),(-.527,.556),(-.639,.301),(-.923,.231),(-1.073,.326)],.721,.019)
        thread([(-.611,.319),(-.953,.19),(-1.011,-.104),(-.922,-.272)],.383,.014)
    if idx==5:
        thread([(-.324,.97),(-.632,.712),(-.945,.683),(-.989,.815),(-.927,.874),(-.803,.861)],.42,.022)
    if idx==6:
        thread([(-.041,1.044),(-.298,1.163),(-.69,.933),(-.99,.84),(-1.208,.919)],.318,.023)

def fit_head(head,hair):
    # Preserve neck pivot, face UVs and skeleton. Conform the lower hair to
    # shoulder space, leaving the neck-anchored R6 head free to turn.
    skull=np.asarray(head['verts'])
    skull*=np.array([.875,.89,.914])
    skull[:,1]-=.024
    head['verts']=np.round(skull,6).tolist()
    v=np.array(hair['verts'])*[-1,1,-1]
    x,y,z=v.T.copy()
    def smooth(q):
        t=np.clip(q,0,1)
        return t*t*(3-2*t)
    # Style-specific parting, root lift, side pressure and wave phase.
    d=[-.114,.071,-.067,.134,-.098,.101,-.092,-.077][idx]
    wind=[-.054,.069,.033,.104,-.052,-.075,.068,-.087][idx]
    k=idx*1.729
    length=smooth((-y-.32)/.91)
    root=smooth((y-.18)/.835)
    mid=np.exp(-((y-.047)/.479)**2)
    edge=smooth((abs(x)-.392)/.59)
    fore=smooth((z-.15)/.47)
    if idx==2:wind*=.34
    x1=x+d*root*(1-edge*.57)
    x1+=wind*fore*np.exp(-((y-.316)/.326)**2)*(.866-edge*.562)
    x1+=edge*(.048*np.sin(3.8*y+k+z*1.158)+.031*np.cos(5.24*y-2.26*x+k))*(.22 if idx==2 else 1.)
    x1+=length*(.046*np.sin(3.189*y+k+z*.736)+.037*np.sin(4.82*y+k-x))*(.28 if idx==2 else 1.)
    y1=y+.053*np.sin(3.42*x+k)*root+.119*edge*np.sin(2.04*x+z*2.97+k+1.63*y)
    y1+=.095*length*np.sin(1.939*x+k+z*1.38)
    y1+=fore*mid*(.031*np.sin(7.4*x+k)-.018*np.cos(3.794*x-1.4*y))
    # Clear the upper lashes, leaving a narrow point between the brows.
    clearance=[.066,.065,.005,.043,.041,.018,.078,.037][idx]
    if name=='lark':clearance=.065
    y1+=fore*clearance*np.exp(-((y-.065)/.228)**2)*np.exp(-((abs(x)-.214)/.305)**2)
    if idx==2:y1=y1*.45+y*.55
    if name in ('lilac','lark'):x1+=.052*fore*smooth((.31-y)/.4)
    # Keep the ends of the fringe in front of the cheek during head turns.
    z1=z+.032*edge*np.cos(3.573*x+1.36*y+k)
    # Avoid compressing the lateral locks into the jacket and keep
    # the longer lengths at the waist. The shoulder hook is deliberately short.
    x1*=.872+.051*length
    y1*=.87+.104*length
    z1*=.909+.099*smooth((-.215-y)/.366)
    y1-=.024
    hair['verts']=np.round(np.stack([-x1,y1,-z1],1),6).tolist()

def blunt(y):
    # Cut fringe. Maintain small windows between banks of hair at the hairline.
    for j in range(-7,8):
        f=j/7
        x=f*(.497 if idx!=7 else .341)
        w=rng.uniform(.021,.039) if idx==2 else .041 if idx==1 else .028
        if j%3==0:w*=.78
        h=(.158 if idx==2 else .124 if idx==7 else .069)+(.016 if idx==2 else .035)*cos(j*2.194)+.018*f**2
        b=.039*sin(j*1.35) if idx==1 else .017*cos(j*1.8)
        sweep(1,[(.018*x,y-.207),(.58*x+b,.605),(.91*x+b,.325),(x+b*.49+.018*sin(2.17*j),h)],
            [.056,.081,w*1.18,w],[.442,.659-.122*f*f,.729-.142*f*f,.701-.133*f*f],.26*f,4,blunt=True)
    if idx==2:
        thread([(.014,.818),(-.251,.71),(-.54,.481),(-.62,.098),(-.584,-.166)], [.32,.584,.633,.645,.652],.018)
        thread([(.077,.726),(.115,.468),(.081,.19),(.166,.061)], [.549,.741,.766,.738],.012)
        sweep(1,[(.316,.616),(.516,.354),(.56,-.141),(.497,-.42),(.341,-.607)],[.014,.046,.058,.042,0],[.526,.592,.669,.701,.716],.13,5)
        return
    for s in (-1,1):
        for j in range(3):
            a=.091*j
            sweep(s,[(0,y-.106),(.165+a,.635),(.239+a,.331),(.374+a,.162),(.533+a,.014+.045*j)],
              [.033,.127,.118,.061,.001],[.302,.641,.743-.069*j,.741-.061*j,.679-.041*j],.26,5)
    if idx==7:
        sweep(1,[(0,.923),(.166,.709),(.233,.464),(.119,.31),(-.028,.236)],
              [.047,.124,.09,.048,0],[.339,.658,.824,.842,.835],.09,6)
        thread([(.048,.882),(.306,.706),(.369,.461),(.223,.282)], [.51,.699,.8,.855],.021)
    else:
        thread([(.016,.871),(-.215,.596),(-.267,.224),(-.231,.039),(-.182,-.041)],[.346,.676,.786,.77,.762],.025)
        thread([(.007,.875),(.106,.578),(.127,.268),(.076,.117),(.047,-.021)],[.267,.722,.768,.783,.761],.022)

def upswept():
    if idx==1:
        twist(-.085,1.006,-.474,.345)
        for s in [-1,1]:
            for j in range(4):
                b=j*.129
                pts=[(.308*s,.668-b*.9,.527),(.568*s,.633-b,.521),(.728*s,.612-b,.204),
                    (.654*s,.708-b,-.29),(.381*s,.819-b*.68,-.642),(.016*s,.935-b*.15,-.727)]
                lock([(*p,w) for p,w in zip(pts,[.02,.124,.142,.149,.127,.018])],
                  [(.58*s,.21,.8),(s,.27,.624),(s,.28,.08),(s,.44,-.54),(.52*s,.51,-.92),(0,.21,-1)],5)
            thread([(.056*s,.984),(.318*s,1.002),(.502*s,1.06+.04*s),(.568*s,1.158+.08*s),(.513*s,1.273+.057*s)],-.123,.041)
            thread([(.182*s,1.017),(.421*s,.927),(.569*s,.988+.05*s),(.586*s,1.071+.077*s)],-.19,.016)
        thread([(-.049,1.077),(-.163,1.328),(-.406,1.28),(-.598,1.063)],-.108,.028)
        thread([(-.17,1.113),(-.068,1.383),(.063,1.415),(.211,1.303),(.23,1.23)],-.164,.018)
        thread([(.065,1.127),(.194,1.258),(.357,1.241),(.402,1.14)],-.25,.021)
    else:
        twist(.762,.308,-.44,.27)
        thread([(.656,.369),(.777,.644),(.977,.719),(1.116,.601),(1.121,.438)],-.244,.017)
        thread([(.684,.177),(.913,.261),(1.09,.444),(1.037,.612),(.885,.595)],-.237,.024)
        thread([(.773,.36),(.951,.071),(.895,-.224),(.826,-.344)],-.154,.013)
        thread([(.585,.362),(.81,.579),(1.033,.533),(1.158,.337)],-.159,.016)
        sweep(1,[(.363,.683),(.594,.419),(.687,.234),(.922,.246),(1.022,.364)],
            [.023,.147,.085,.033,0],[.531,.494,.327,.112,-.054],.415,6)

def wolf_layers(y):
    """A compact, shaggy ash cut and a longer violet cut with curling ends."""
    short=name=='lark'
    for s in (-1,1):
        # Shoulder bends. Each width peaks before the curl.
        if short:
            layers=[
               [(.659,-.423),(.619,-.683),(.721,-.894),(.984,-.929)],
               [(.537,-.621),(.641,-.968),(.786,-1.101),(.957,-1.059)],
               [(.508,-.829),(.577,-1.209),(.731,-1.352),(.931,-1.309)],
               [(.546,-.854),(.599,-1.307),(.529,-1.446),(.344,-1.529)],
               [(.71,-.641),(.848,-.943),(.977,-1.029),(1.106,-1.003)]]
        else:
            layers=[
               [(.59,-.636),(.758,-.987),(.942,-1.12),(1.223,-1.018)],
               [(.657,-.874),(.91,-1.482),(.894,-1.717),(.646,-1.909)],
               [(.436,-.924),(.542,-1.378),(.707,-1.499),(.923,-1.411)],
               [(.571,-.861),(.782,-1.489),(.628,-1.864),(.323,-1.869)],
               [(.79,-.78),(1.041,-1.379),(1.001,-1.662),(.732,-1.785)]]
        for j,ends in enumerate(layers):
            offset=.067*sin(j*2.03+s)
            tips=[(x+offset*(.55+t*.23),h+.089*cos(2.69*j+s)) for t,(x,h) in enumerate(ends)]
            width=[.139,.142,.106,.123,.064][j]
            z=.767+(.04 if j in (2,3) else -.034)
            sweep(s,[(.53,.421),(.67,-.044),(.589+offset,-.395)]+tips,
                 [.051,.116,.126,width,width*.922,width*.567,.001],[.399,.494,.556,.686,z,z+.022,z-.058],.2,6)
        # Alternate hooks turn toward the cheek and then away from the collar.
        for j in range(3):
            h=-.216-.14*j-.047*s
            sweep(s,[(.404,.641),(.617,.33),(.654+.054*j,.048-.06*j),(.562+.053*j,h+.074),(.267+.035*j,h)],
                [.052,.123,.137,.086,.001],[.512,.621,.697,.787,.834],.11,6)
        turns=[(.822,.427,1.164,.478),(.831,.192,1.127,.274),(.892,.066,1.038,.168),(.811,-.233,1.016,-.27)]
        for j,(a,b,c,d) in enumerate(turns):
            if j==0 and not short:continue
            if j==2 and s<0:continue
            h=.082*cos(2.718*j+s)
            w=.163 if j==1 else .076
            sweep(s,[(.057,y-.091),(.297,y-.088-j*.048),(.519,(y+b)*.474),(a,b+h),(c-.126,d+h-.068),(c,d+h+.043*s)],
                  [.02,.125,w*1.19,w*.798,.033,.001],[.13,.405,.627,.571,.509,.444],.193,7)
        if short:
            sweep(s,[(.629,.235),(.724,-.038),(.781,-.317),(.911,-.532),(1.079,-.58)],
               [.017,.128,.098,.061,.001],[.418,.465,.491,.516,.456],.284,5)
            thread([(.572*s,-.328),(.52*s,-.668),(.604*s,-.954),(.488*s,-1.267),(.307*s,-1.336)],
                  [.54,.736,.859,.842,.814],.029)
        else:
            thread([(.511*s,-.038),(.71*s,-.431),(.596*s,-.861),(.78*s,-1.226),(.967*s,-1.322)],.673,.029)
            thread([(.751*s,-.645),(.987*s,-1.001),(1.096*s,-1.473),(.958*s,-1.788),(.75*s,-1.813)],
                  [.546,.64,.686,.769,.781],.023)
    if short:
        for j,(a,b,c,e,w) in enumerate([(-.482,-.515,-.761,.147,.103),(-.28,-.327,-.521,.09,.13),
                   (-.196,-.113,-.215,.057,.099),(-.098,-.056,.134,-.17,.084),(.054,.115,.058,.02,.138),
                   (.165,.336,.539,.142,.158),(.317,.54,.891,.274,.124)]):
            sweep(1,[(-.168,y-.12),(.618*a,.689),(a,.394),(b,.179+.078*cos(j*1.99)),(c,e)],
                 [.04,w*1.33,w*1.106,w*.761,.001],[.32,.615,.815-abs(a)*.138,.844-.226*abs(b),.836-.227*abs(c)],a*.261,7)
        thread([(-.031,.936),(.016,1.113),(.228,1.134),(.524,.975),(.861,.67),(1.131,.565),(1.281,.642)],.318,.025)
        thread([(-.18,.952),(-.418,1.011),(-.654,.882),(-.807,.671),(-1.002,.652)],.366,.016)
        thread([(-.131,.751),(-.212,.537),(-.13,.218),(.035,.031),(.027,-.078)],[.532,.82,.846,.848,.854],.018)
    else:
        for j,(a,b,c,e,w) in enumerate([(-.438,-.748,-1.129,.425,.143),(-.314,-.481,-.83,.203,.167),(-.187,-.153,-.049,.041,.143),
                        (-.066,.047,.137,.089,.131),(.162,.224,.031,.033,.133),(.29,.49,.836,.289,.151),(.48,.804,1.119,.516,.121)]):
            sweep(1,[(.062,y-.119),(.669*a,.727),(a,.454),(b,.239+.102*abs(b)),(c,e)],
                 [.038,w*1.326,w,w*.611,.001],[.284,.674,.836-abs(a)*.183,.869-.272*abs(b),.823-.336*abs(c)],a*.41,7)
        thread([(.029,1.011),(.111,1.212),(.359,1.18),(.511,1.063)],.293,.017)
        thread([(-.035,.761),(-.126,.492),(.033,.267),(.254,.161),(.364,.038)], [.638,.84,.913,.929,.87],.023)
        thread([(-.126,.747),(-.301,.526),(-.24,.28),(-.137,.115)], [.593,.761,.879,.868],.019)

def hair():
    foundation()
    y=crown()
    if name in ('lark','lilac'):
        wolf_layers(y)
        return
    if idx==4:shoulders_wolf()
    else:falls()
    cheeks()
    if idx in (1,3):upswept()
    if idx not in (1,2):side_flicks(y)
    if idx in (1,2,7):blunt(y)
    else:fringe(y)
    if idx==0:
        for s in (-1,1):
            sweep(s,[(.47,.398),(.681,.114),(.798,-.103),(.949,-.224),(1.074,-.189)],
                 [.023,.107,.078,.037,.001],[.471,.556,.541,.464,.414],.21,5)
            sweep(s,[(.605,.077),(.753,-.187),(.8,-.356),(.959,-.467),(1.101,-.409+.046*s)],
                 [.022,.083,.061,.03,.001],[.531,.573,.558,.494,.429],.28,4)
            sweep(s,[(.634,-.197),(.638,-.577),(.453,-.982),(.244,-1.269),(.219,-1.537+.21*s)],
                 [.031,.057,.046,.023,.001],[.427,.607,.736,.814,.861],.17,4)
        thread([(.069,1.082),(-.066,1.309),(.021,1.42),(.219,1.382),(.381,1.254),(.504,1.029)],.19,.024)
        thread([(.023,1.068),(.053,1.304),(.257,1.349),(.492,1.233),(.572,.967)],.31,.013)
        thread([(.024,1.103),(.258,1.214),(.593,1.227),(.861,1.148)],.176,.022)
    if idx in (3,5):
        f=1 if idx==3 else .81
        thread([(.037,.985),(-.013,1.251),(-.302*f,1.436),(-.603*f,1.406),(-.815*f,1.209),(-.766*f,1.028)],.112,.016)
        thread([(.078,.934),(-.031,1.065),(-.198,1.114),(-.357,1.052),(-.546,.863)],.22,.01)
    if idx in (4,6,7):
        for s in (-1,1):
            thread([(0,y-.13),(.042*s,y+.011),(.225*s,y+.047),(.481*s,y-.076),(.741*s,y-.346)],.164,.012)
        if idx==4:thread([(.021,.947),(-.012,1.106),(-.197,1.158),(-.339,1.09)],.159,.017)
    if idx in (1,3,4,5,6,7):
        s=1 if idx in (1,4,6) else -1
        sweep(s,[(.621,.344),(.752,-.042),(.78,-.361),(.873,-.601),(1.073,-.678+.081*s)],
              [.017,.083,.089,.058,.001],[.321,.431,.473,.39,.36],.38,5)
        thread([(-.541*s,.169),(-.854*s,-.032),(-.972*s,-.279),(-.97*s,-.532),(-1.093*s,-.587)],[.432,.486,.505,.514,.441],.019)
    if idx in (0,4,7):
        thread([(-.18,.868),(-.475,.756),(-.795,.461),(-.841,.236)],.553,.017)

def crest(d,x,y,r):
    d.polygon([(x-r,y-r),(x+r,y-r),(x+r*.83,y+r*.49),(x,y+r),(x-r*.83,y+r*.49)],'#251125','#cabd91',4)
    d.ellipse((x-r*.68,y-r*.65,x+r*.68,y+r*.53),outline='#cf122d',width=8)
    for s in [-1,1]:
        for j in range(6):ellipse(d,x+r*s*(1.15-.079*j),y-r*.21+j*r*.247,6,4,'#ded3be')
    star=[(x+r*f*sin(t),y-.1*r-r*f*cos(t)) for j,t in enumerate(np.arange(8)*pi/4) for f in [.613 if j%2==0 else .203]]
    d.polygon(star,fill='#ffffff')
def outfit(profile=None):
    idx=[0,1,2,3,3,1,0,3][design]
    atlas=Image.new('RGB',(2048,2048))
    rng=np.random.default_rng(idx+12)
    def plaid(c):
        y,x=np.mgrid[:512,:512]
        q=(x%114<51)*37+(y%99<41)*31+(x%114<7)*93+(y%99<6)*82+(abs(x%114-61)<2)*70+(abs(y%99-53)<2)*70
        fold=.61+.39*((x%86)/86)**.64
        return Image.fromarray(np.uint8(np.clip((np.array(c)+q[:,:,None])*fold[:,:,None],0,255)))
    cotton=['#16151d','#201d22','#151319','#15141b'][idx]
    col=['#c6c6ce','#b31935','#fafafa','#dee0f1','#b5bed5','#d29681','#d4a082','#f9f3f2'][design]
    if design>=4:cotton=['#151726','#4a2831','#251d21','#19181e'][design-4]
    if profile:cotton,col=C(profile[8]),C(profile[9])
    whit='#f9f6f6'
    for row in range(4):
        for panel in range(4):
            top=panel==3
            im=Image.new('RGB',(512,512),cotton);d=ImageDraw.Draw(im)
            if row==0: # Jacket
                d.rectangle((0,466,512,512),'#0d0c13')
                for k in range(0,512,6):d.line((k,466,k,512),'#302d35',2)
                if idx in [0,3]:d.rectangle((0,478,512,489),whit)
                if panel==0:
                    d.polygon([(59,0),(450,0),(260,344)],whit)
                    d.polygon([(157,0),(354,0),(259,86)],C(skin))
                    for j in [-1,1]:
                        x=256;u=j
                        d.polygon([(x+u*122,0),(x+u*195,139),(x+u*113,157),(x+u*169,192),(x+u*6,369),(x,312)],'#2b2931')
                        line=[(x+u*141,7),(x+u*199,137),(x+u*116,153),(x+u*165,193),(x,344)]
                        if idx in (1,3):d.line(line,col,11)
                        elif idx==0:d.line(line,'#464550',4)
                        d.line((x+u*213,334,x+u*91,345),col if idx==3 else '#393740',11)
                        d.line((x+u*178,156,x+u*172,250),'#1b1a20',3)
                    if idx==2:
                        d.polygon([(97,0),(411,0),(266,491),(237,494)],'#f3eef0')
                        d.polygon([(143,0),(369,0),(335,97),(285,134),(233,137),(175,92)],C(skin))
                        stroke(d,[(155,24),(201,113),(256,154),(311,113),(357,24)],5,'#5a505b')
                        d.polygon([(256,143),(272,173),(256,205),(240,173)],'#272134')
                        ellipse(d,252,168,4,6,whit)
                        for j in [-1,1]:
                            d.line((256+162*j,1,256+16*j,487),'#dedbe2',11)
                            for y in range(14,492,9):
                                x=256+j*(162-146*y/487)
                                d.line((x-6,y,x+6,y),'#797880',4)
                        d.arc((315,149,419,256),165,390,whit,9);stroke(d,[(316,188),(373,279),(443,223),(398,158),(365,202)],8,whit)
                        for i,letter in enumerate('NIGHT'):
                            d.text((62,106+52*i),letter,font=ImageFont.truetype(str(R/'assets/fonts/Montserrat-900.ttf'),38),fill=whit)
                    else:
                        if idx==3 or idx==1:
                            d.polygon([(225,86),(286,86),(307,218),(256,309),(208,218)],col if idx==1 else '#27242c')
                            for y in range(111,228,34):d.line((223,y,288,y-17),'#ebebed',6)
                        else:
                            for j in [-1,1]:
                                d.polygon([(256,83),(256+88*j,31),(256+72*j,148)],'#38333b','#0a0910',5)
                            ellipse(d,256,89,23,19,'#211e25')
                        for y in range(347,468,46):ellipse(d,256,y,8,9,whit)
                        if idx!=0:crest(d,398,216,41)
                        else:
                            stroke(d,[(375,211),(425,177),(437,207),(386,257),(370,189),(410,181)],7,whit)
                if panel==1:
                    for j in [-1,1]:d.line((256+j*124,0,256+j*104,466),'#24242a',5)
                    if idx==2:
                        for j in range(8):
                            for sign in [-1,1]:
                                stroke(d,[(256,300),(256+sign*(65+14*j),210+9*j),(256+sign*174,68+23*j)],7,whit)
                        ellipse(d,256,268,19,56,whit)
                if top:d.rectangle((0,0,512,512),cotton)
            elif row==1:
                if not top:
                    d.rectangle((0,468,512,512),C(skin));d.rectangle((0,452,512,467),whit if idx!=1 else '#3f3945')
                    d.line((0,438,512,438),'#35313a',4)
                    if idx==1:d.rectangle((0,426,512,436),col)
                    if panel==2 and idx in [1,3]:crest(d,252,171,72)
                    if idx==2:
                        for y in [124,174,224]:d.line((195,y,351,y-47),whit,12)
            elif row==2:
                im=plaid([17,15,24] if idx!=1 else [92,4,23]).resize((1024,256),Image.Resampling.LANCZOS).crop((0,0,512,512)) if idx!=2 else Image.new('RGB',(512,512),'#191820')
                d=ImageDraw.Draw(im)
                if not top:
                    cutoff=[87,92,117,82][idx]
                    d.rectangle((0,cutoff,512,512),C(skin))
                    d.rectangle((0,cutoff-9,512,cutoff-1),'#28242e')
                    d.rectangle((0,cutoff,512,cutoff+8),mix(skin,'3e1924',.17))
                    boot=[359,330,232,404][idx]
                    if idx==2:d.rectangle((0,boot,512,512),'#fff9fa')
                    else:d.rectangle((0,boot,512,512),'#201d26')
                    for y in [boot+9,boot+18,457,491,498]:d.line((0,y,512,y),'#87828d' if idx!=2 else '#d7ccd4',4)
                    if panel==0 and idx!=2:
                        for y in range(boot+29,453,17):
                            for j in [-1,1]:
                                ellipse(d,256+j*57,y,6,5,whit)
                                d.line((256+j*57,y,256-j*57,y+15),'#bebcc6',4)
            else:im=Image.new('RGB',(512,512),[cotton,C(skin),'#1d1a20','#eae2e6'][panel])
            if row==0 and panel!=3:
                # Jacket tails meet the flared upper skirt on the actual waist.
                cut=380
                fill=plaid([17,15,24] if idx!=1 else [92,4,23]) if idx!=2 else Image.new("RGB",(512,512),"#1f1b24")
                im=im.resize((512,cut),Image.Resampling.LANCZOS)
                panel_img=Image.new('RGB',(512,512))
                panel_img.paste(im,(0,0))
                panel_img.paste(fill.resize((512,256),Image.Resampling.LANCZOS).crop((0,124,512,256)),(0,cut))
                im=panel_img;d=ImageDraw.Draw(im)
                d.rectangle((0,cut-9,512,cut+7),'#131019')
                for j in range(9,510,13):d.line((j,cut-5,j+7,cut-5),'#76727d',1)
                if panel==0:
                    d.rounded_rectangle((223,cut-13,289,cut+13),4,fill='#17151e',outline='#bbb2a6',width=4)
                    d.line((256,cut,289,cut),'#d0c3bb',3)
                    if idx==0:
                        # Violet diagonal necktie and contrasting piping.
                        d.polygon([(230,50),(282,50),(296,172),(256,228),(216,172)],'#28243b')
                        for i in range(75,185,26):
                            d.line((224,i,287,i-22),'#ccc8e1',6)
                        for side in (-1,1):
                            d.line([(256+side*141,4),(256+side*197,102),(256+side*116,114),(256+side*164,143),(256,255)],'#c7c5d5',6)
            yy,xx=np.mgrid[0:512,0:512]
            g=.845+.181*np.sin(xx*pi/512)+rng.normal(0,.04,xx.shape)
            if row in [0,1]:
                g-=.25*np.exp(-yy/42)-.045*np.cos(.03*yy+.021*xx)
                g-=.152*np.exp(-abs(yy-416)/13)*np.sin(xx*.018)**2
                if row==1:g+=.043*np.cos(yy*.08+np.sin(xx*.018)*2)*(yy>275)
                if row==0 and panel==0:
                    g-=.36*np.exp(-((xx-256)/153)**2-((yy-4)/92)**2)
                    g-=.42*np.exp(-((abs(xx-256)-176+.255*yy)/19)**2)*(yy<325)
                    g-=.46*np.exp(-((abs(xx-256)-184)/46)**2-(yy/217)**2)
            elif row==2:g-=.145*np.exp(-((yy-[87,92,117,82][idx])/31)**2)
            if row!=3:g+=.022*np.sin(yy*.59)+.02*np.cos(xx*.451)
            atlas.paste(Image.fromarray(np.uint8(np.clip(np.asarray(im)*g[:,:,None],0,255))),(panel*512,row*512))
    return atlas
def sculpt_jacket(p,normals):
    idx=[0,1,2,3,3,1,0,3][design]
    # Profile is in joint-local coordinates. Compute the inverse transpose of
    # the actual deformation, keeping the panel seams smooth at every height.
    from numpy import exp
    waist=[.678,.692,.723,.667][idx]
    ykeys=[-1,-.955,-.8,-.565,-.47,-.365,-.185,.08,.34,.56,.77,.93,1]
    width=PchipInterpolator(ykeys,[.993,.991,.906,waist+.074,waist+.021,waist,waist+.04,.818,.906,.969,.994,.998,.99])
    depth=PchipInterpolator(ykeys,[1,1,.938,.823,.793,.779,.828,.919,1.022,1.032,1.,.991,.98])
    def map_xyz(p):
        x,y,z=np.moveaxis(p,-1,0)
        # Broad tailored front and a slight lip at the waist.
        front=np.clip(z/.49,0,1)**2
        lapel=exp(-((y-.401)/.39)**2)*(1-.67*x*x)
        belt=exp(-((y+.456)/.043)**2)
        pleats=np.clip((-y-.49)*2.0,0,1)*(.006*np.cos(12*pi*x)+.005*np.cos(24*pi*x))
        return np.stack([x*(width(y)+belt*.011),y,z*(depth(y)+belt*.047)+front*(.089*lapel+pleats)],axis=-1)
    eps=.0001
    jac=np.stack([(map_xyz(p+b)-map_xyz(p-b))/(2*eps) for b in np.eye(3)*eps],axis=-2)
    ns=np.linalg.solve(jac,normals[...,None])[...,0]
    return map_xyz(p),ns/np.linalg.norm(ns,axis=-1,keepdims=True)
def bodymesh(g,row):
    idx=[0,1,2,3,3,1,0,3][design]
    # Six beveled UV panels, with split normals shared across the edges.
    r=.041;size=np.array([.998 if row==0 else .499,.999,.498])
    for j,(u,v) in enumerate([((1,0,0),(0,1,0)),((-1,0,0),(0,1,0)),((0,0,-1),(0,1,0)),((0,0,1),(0,1,0)),((1,0,0),(0,0,-1)),((1,0,0),(0,0,1))]):
        u=np.array(u);v=np.array(v);w=np.cross(u,v)
        def ed(a):
            k=1-r/(abs(a)@size)
            q=[-1,-(k+1)*.5,-k,k,(k+1)*.5,1]
            if row==0:
                div=49 if a[1] else 32 if a[0] else 6
                q=sorted(q+np.linspace(-k,k,div+1).tolist()[1:-1])
            return q
        x,y=np.meshgrid(ed(u),ed(v))
        pos=(u*x[:,:,None]+v*y[:,:,None]+w)*size
        inside=np.clip(pos,r-size,size-r)
        normals=pos-inside;normals/=np.linalg.norm(normals,axis=-1,keepdims=True)
        col=[0,1,2,2,3,3][j];a=row
        if j==5:a=3;col=row
        uv=np.stack([(col+.5+.487*x)/4,(a+.5-.487*y)/4],2)
        surface=inside+r*normals
        if row==0:surface,normals=sculpt_jacket(surface,normals)
        grid(g,surface,uv)
        g['normals']+=np.round((normals*[-1,1,-1]).reshape(-1,3),6).tolist()

def build(profile=None,finish=None):
    global H,rng,fib_rng,design
    design={'lark':0,'lilac':3}.get(name,idx)
    if profile:design=profile[3]
    fib_rng=random.Random(9001+idx)
    rng=random.Random(737+idx)
    directory=R/'assets/avatars_classic'/name
    if directory.exists() and not (directory/'nocturne.txt').is_file():raise FileExistsError(directory)
    directory.mkdir(exist_ok=True)
    (directory/'nocturne.txt').write_text('Original character built by scripts/nocturne.py')
    src=json.loads((R/'assets/avatars_classic/mia/avatar.json').read_text())
    parts={}
    for key,temp in src['parts'].items():
        g=geometry(center=temp['center'],pivot=temp['pivot'],parent=temp['parent'],texture=temp['texture'],color=[v/255 for v in rgb(skin)])
        if key=='Head':headmesh(g)
        else:bodymesh(g,0 if key=='Torso' else 1 if 'Arm' in key else 2)
        parts[key]=g
    H=geometry(id='fiber',name='Hair',part='Head',texture='hair.png',tint=[1,1,1])
    if profile and profile[-1] in ('crop','long'):
        foundation()
        wolf_layers(crown())
    else:
        hair()
    fit_head(parts['Head'],H)
    if finish:finish(H,profile)
    for g in list(parts.values())+[H]:
        assert np.isfinite(g['verts']).all() and len(g['uvs'])==len(g['verts'])
    data=dict(name=name,rig='R6',height=1.12,parts=parts,accessories=[H],expression_folder='expressions',fiber_detail=True,ink_hair=True)
    if profile:data['flat_paint']=True
    (directory/'avatar.json').write_text(json.dumps(data,allow_nan=False,separators=(',',':')))
    (R/'avatars_classic'/(name+'.json')).write_text(json.dumps(dict(name=name,role=role,rig='R6',height=1.12,skin='#'+skin,builder='scripts/lantern.py' if profile else 'scripts/nocturne.py'),indent=2))
    hairtex(profile).save(directory/'hair.png')
    outfit(profile).save(directory/'body.png')
    sub=directory/'expressions';sub.mkdir(exist_ok=True)
    modes=['happy']+sorted(p.stem for p in (R/'assets/generated/faces').glob('*.png') if p.stem!='happy')
    assert len(modes)==24
    atlas=Image.new('RGBA',(3072,2048))
    for j,mood in enumerate(modes):
        im=decal(mood);im.save(sub/(mood+'.png'))
        atlas.paste(im.resize((512,512),Image.Resampling.LANCZOS),(j%6*512,j//6*512))
    shutil.copyfile(sub/'happy.png',directory/'face.png')
    (O/'tests').mkdir(parents=True,exist_ok=True)
    atlas.save(O/'tests'/(name+'.png'))
    (O/'tests/moods.json').write_text(json.dumps(modes))
    print(name,len(H['verts']),'hair vertices')
if __name__=='__main__':
    import sys
    for slot,(name,role,skin,base,light,iris) in enumerate(artists):
        idx={8:4,9:6}.get(slot,slot)
        if not sys.argv[1:] or name in sys.argv[1:]:build()
