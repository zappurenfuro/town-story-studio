"""Offline R6 character builder. Coordinates are screen right, up and toward lens."""
from pathlib import Path
import json, math, shutil,random
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw,ImageColor
from math import pi,sin,cos
R=Path(__file__).resolve().parents[1]
CAST=[
('hana','choir soloist, rose twin tails and sailor bow','ffdbc0 e8759a ffafbe 942d55 19889d ec527c 402e63 fff1d9'),
('rin','night-shift DJ, dark bob and headphones','fac6a7 272341 6050a0 161629 9861ff 383251 22223b 4fe3ee'),
('nia','basketball captain, two puffs and varsity jacket','a85939 321b2b 693445 221627 d77a28 f29023 3c2343 fff2d1'),
('faye','garden club artist, copper braids and flower beret','f7bd91 b64626 f47b39 6e3028 4b995e 3b8273 345574 ffca4a'),
('yuki','winter bookshop assistant, lilac hair and cat ears','ffe0ca c3b9f0 fffafa 826ca9 567fe0 87bcde 4f508f fff7ef'),
('sora','skater, high ponytail and visor','d79060 66303a b6573b 40243a 159f99 04999a 163559 ff9448')]
def rgb(c):return ImageColor.getrgb('#'+c)
def blend(a,b,f):return ''.join('%02x'%round(v*(1-f)+w*f) for v,w in zip(rgb(a),rgb(b)))
white='fff8ee';gold='ffc653';ink='271932'
def face(mood):
    im=Image.new('RGBA',(1024,1024));d=ImageDraw.Draw(im)
    def oval(x,y,w,h,c):d.ellipse((x-w,y-h,x+w,y+h),fill='#'+c)
    def path(pts,w,c=ink):
        d.line(pts,width=w,fill='#'+c,joint='curve')
        for x,y in (pts[0],pts[-1]):oval(x,y,w/2,w/2,c)
    def arc(x,y,w,h,sz,c=ink):path([(x+w*t,y+h*(1-t*t)) for t in np.linspace(-1,1,29)],sz,c)
    if mood=='blank':return im
    tears=mood in ('cry','teary','sob')
    upset=mood in ('worried','sad','pain','terror','scream') or tears
    angry=mood in ('angry','furious','evil')
    wide=mood in ('shock','scream','terror')
    closed=mood in ('sleep','joy','sob','pain','blushing')
    for s in (-1,1):
        x=512+s*(171 if idx!=1 else 182);y=558
        for i in range(30,0,-1):
            oval(x+s*45,662,i*3.1,i*1.2,'fe6583%02x'%round((1-i/31)**.65*(172 if mood=='blushing' else 108)))
        for u in [-19,0,19]:path([(x+s*50+u,654),(x+s*42+u,668)],5,'c34a6280')
        if idx in [2,3,5]:
            for ax,ay in [(39,88),(64,78),(87,91),(104,80)]:oval(x+ax*s,y+ay,5,5,'80322cbb')
        tilt=31 if angry else -22 if upset else (s*20 if mood in ['smug','sus'] else 0)
        path([(x-83*s,405+tilt),(x+15*s,383),(x+78*s,396-tilt)],13 if angry else 10,blend(ink,hair,.31))
        if closed:
            if mood in ('sob','pain'):path([(x+s*88,506),(x-s*77,556),(x+s*88,594)],24)
            else:arc(x,564,83,34 if mood=='sleep' else -46,22)
        elif mood=='love':
            for j in [-1,1]:oval(x+j*44,y-25,54,55,'e62462')
            d.polygon([(x-97,y-16),(x+97,y-16),(x,y+92)],fill='#e62462')
            oval(x-55,y-47,17,15,white)
        elif mood=='dizzy':
            path([(x+sin(t)*t*7,y+cos(t)*t*7) for t in np.arange(0,13,.2)],13)
        else:
            h=(103 if wide else [90,71,88,84,93,77][idx])
            w=98 if idx!=1 else 105
            top=y-h
            def rim(t):
                return y-(1-t*t)**.54*h-s*t*(28 if angry else 13)+(38 if mood in ('smug','sus') else 0)
            pts=[(x+w*t,rim(t)) for t in np.linspace(-1,1,53)]
            lower=[(x+w*t,y+h*.87*(1-t*t)**.57-13*s*t) for t in np.linspace(1,-1,41)]
            d.polygon(pts+lower,fill='#fffbf7')
            cx=x-s*10+(29 if mood=='sus' else 0)
            iw=41 if wide else (64 if idx in [1,5] else 70)
            ih=57 if wide else h*.98
            cy=y-10
            if not wide and mood in ('smug','sus'):cy+=9;ih-=18
            oval(cx,cy,iw,ih,ink)
            for j in range(17):
                t=j/16
                oval(cx,cy+ih*t*.54,iw*(.88-.21*t),ih*(.87-.53*t),blend(blend(iris,ink,.68),blend(iris,white,.29),t))
            oval(cx,cy-12,iw*.54,ih*.7,ink)
            oval(cx-21,cy-ih*.38,iw*.32,iw*.32,'ffffff')
            oval(cx+23,cy+ih*.32,iw*.15,iw*.15,'ffffff')
            path(pts,21)
            q=x+s*w
            d.polygon([(q,y-s*s*13),(q-40*s,y-h*.82),(q+36*s,y-h*.64)],fill='#'+ink)
            path([(q-22*s,y-h*.69),(q+7*s,y-h*.99)],10)
            arc(x,y+h*.88,35,4,6,ink)
        if tears:
            if mood!='teary':
                path([(x+s*61,631),(x+s*65,682),(x+s*71,798)],36,'57bdffdf')
                path([(x+s*55,634),(x+s*61,783)],7,'def6ff')
            oval(x+s*40,630,57,17,'6ed9ff')
            oval(x+s*57,624,19,5,'ffffff')
        if idx==3:
            d.ellipse((x-148,432,x+148,701),outline='#512334',width=16)
            path([(x-s*145,546),(512,536)],13,'512334')
    if mood in ('scream','talk','sob','terror','shock','joy','grin','cry','furious'):
        w,h=(42,50) if mood in ('talk','shock') else (86,78) if mood in ('scream','sob','terror') else (87,48)
        oval(512,758,w,h,ink);oval(512,760+h*.46,w*.65,h*.37,'f57b87')
        if mood in ('grin','joy','furious'):d.rounded_rectangle((451,723,573,754),12,'#fffafa')
    elif mood=='smug' or mood=='evil':path([(441,741),(505,759),(555,739),(589,707)],13)
    elif mood=='sleep':oval(512,739,22,17,ink)
    elif mood in ('worried','pain','teary'):path([(448,751),(478,730),(511,746),(545,730),(579,751)],12)
    elif mood in ('sus','neutral'):arc(512,739,42,5,12)
    else:arc(512,740,61,-24 if angry or upset else 27,13)
    return im.resize((768,768),Image.Resampling.LANCZOS)

# Coloured components are batched per moving part with a shared palette.
def surface(rows,c,closed=True,head=False):
    g=parts[part]
    v=np.array(rows);m,n,_=v.shape
    if not head and c not in palette:palette.append(c)
    start=len(g['verts'])
    for row in v:
        for x,y,z in row:
            g['verts'].append([-round(x,5),round(y,5),-round(z,5)])
            g['uvs'].append([round(.5+x/1.39,5),round(.5-y/1.30,5)] if head and z>0 else ([-1,-1] if head else [(palette.index(c)+.5)/64,.5]))
    for j in range(m-1):
        for i in range(n):
            k=start+j*n+i;l=start+j*n+(i+1)%n
            g['faces'].append([k,l,l+n,k+n])
    if closed:
        g['faces'].extend([list(range(start+n-1,start-1,-1)),list(range(start+(m-1)*n,start+m*n))])
def sp(t,p):return math.copysign(abs(t)**p,t)
def lathe(x,y,z,profile,c,p=1,n=24,head=False):
    surface([[(x+a*sp(sin(t),p),y+h,z+b*sp(cos(t),p)) for t in np.arange(n)*2*pi/n] for h,a,b in profile],c,head=head)
def orb(x,y,z,a,b,e,c,n=16):
    lathe(x,y,z,[(b*sin(t),a*cos(t),e*cos(t)) for t in np.linspace(-1.53,1.53,n//2+1)],c,1,n)
def box(x,y,z,w,h,b,c,r=.06):
    a,e=w/2,b/2;r=min(a*.64,r,h*.4,e*.64)
    pr=[(-h/2,a-r,e-r),(-h/2+r*.3,a-r*.24,e-r*.24),(-h/2+r,a,e)]
    lathe(x,y,z,pr+[(-u,v,w) for u,v,w in pr[::-1]],c,.18,20)
def tube(points,c,flat=1,n=10,steps=14):
    # Carry the cross-section along the spline without twisting the highlights.
    pts=np.asarray(points);curve=PchipInterpolator(range(len(pts)),pts)(np.linspace(0,len(pts)-1,steps))
    tangents=np.gradient(curve[:,:3],axis=0)
    rows=[];u=None
    for (x,y,z,r),t in zip(curve,tangents):
        t=t/np.linalg.norm(t)
        if u is None:u=np.cross([0,0,1] if abs(t[2])<.91 else [1,0,0],t)
        u=u-np.dot(t,u)*t;u/=np.linalg.norm(u)
        v=np.cross(t,u)
        rows.append([np.array([x,y,z])+r*(cos(a)*u+sin(a)*v*flat) for a in np.arange(n)*2*pi/n])
    surface(rows,c)
def rope(pts,r,c):tube([(*p,r) for p in pts],c,1,8,9)
def star(x,y,z,r,c,n=5):
    pts=[(x+sin(t)*r*f,y+cos(t)*r*f) for i,t in enumerate(np.arange(n*2)*pi/n) for f in [1 if i%2==0 else .51]]
    surface([[(u,v,z+.027) for u,v in pts],[(u,v,z-.027) for u,v in pts]],c)
def flower(x,y,z,r):
    for t in np.arange(5)*pi*2/5:orb(x+r*.62*sin(t),y+r*.62*cos(t),z,r*.48,r*.48,.047,white,12)
    orb(x,y,z+.04,r*.44,r*.44,.05,gold,12)
def bow(x,y,z,r,c):
    for s in [-1,1]:
        tube([(x,y,z,.085*r),(x+s*.33*r,y+.08*r,z,.22*r),(x+s*.42*r,y+.08*r,z,.17*r)],c,.5)
        tube([(x,y,z,.074*r),(x+s*.16*r,y-.23*r,z,.12*r),(x+s*.27*r,y-.38*r,z,.095*r)],c,.4)
    orb(x,y,z+.066,.13*r,.13*r,.115*r,blend(c,white,.15))

def hairstyle():
    # Rounded cheeks, flattened face plane and undercut at chin.
    lathe(0,.08,0,[(-.66,.15,.19),(-.62,.39,.41),(-.53,.60,.55),(-.38,.738,.645),(-.19,.79,.685),(.07,.8,.70),(.27,.78,.67),(.46,.71,.62),(.6,.51,.41),(.65,.26,.2)],skin,.74,48,True)
    for s in [-1,1]:orb(.779*s,-.049,.045,.105,.17,.079,skin)
    global part
    part='Hair'
    # Back of the hair, dome, locks around the temples.
    orb(0,.07,-.275,.894,.776,.646,dark,28)
    lathe(0,0,-.052,[(.327,.827,.765),(.43,.856,.808),(.57,.773,.767),(.71,.64,.644),(.828,.414,.428),(.867,.105,.11)],hair,.94,40)
    if idx in (1,4,0):
        for i in range(-4,5):
            x=i*.198
            length=[.99,.74,0,0,1.65,0][idx]
            tube([(x*.53,.66,-.40,.154),(x,.02,-.68+.44*x*x,.205),(x*1.06,-length*.73,-.79+.28*x*x,.206),(x*1.13,-length-.091*cos(i*4),-.73,.025)],blend(dark,hair,.45+(.25 if i%2 else 0)),.83)
    if idx==2:
        rng=random.Random(37)
        for s in [-1,1]:
            orb(s*.84,.64,-.253,.5,.49,.47,hair)
            for j in range(33):
                th=j*2.4;v=j/16-1;f=(1-v*v)**.5
                x=s*(.877+.428*f*sin(th));z=-.25+.409*f*cos(th)
                r=rng.uniform(.142,.248)
                orb(x,.693+v*.416,z,r,r,r,blend(hair,shine,rng.random()*.54),12)
            for j in range(4):
                orb(s*(.69-j*.165),.19+.10*j,.37+.1*j,.20,.20,.199,blend(hair,shine,j*.073))
            for j in range(8):orb(s*(.63+.05*sin(j)),.31-.113*j,.421,.116,.123,.13,hair,12)
            star(s*.77,.39,.588,.154,gold)
            orb(s*.85,-.21,.27,.076,.098,.077,gold)
        orb(0,.528,.665,.22,.155,.143,hair)
        return
    for s in [-1,1]:
        for j in [0,1,2]:
            z=.17*j+.07
            b=[.54,.69,.0,.48,1.18,.48][idx]+.08*sin(j*3)+.17*(1-j)
            tube([(.46*s,.68,-.04,.13),(.76*s,.384,z,.169),(.772*s,-.126,z,.144),((.727+.06*j)*s,-b*.75,z+.086,.137),((.64+.038*j)*s,-b,z+.14,.008)],blend(hair,dark,.15*(2-j)),.90)
        if idx==0:
            for j in [-1,0,1]:
                tube([(.61*s,.50,-.12,.134),((1.05+j*.125)*s,.47,.03+j*.17,.195),((1.18+j*.105)*s,.01,.02+j*.158,.229),((1.20+j*.171)*s,-.57,.12+j*.15,.142),((1.355+j*.18)*s,-.816-j*.143,.276,.013)],blend(hair,shine,.26*(j+1)),.89,14,24)
            bow(.913*s,.591,.427,.67,accent)
            star(.916*s,.609,.564,.084,gold)
        if idx==1:
            orb(s*.884,.02,.017,.244,.375,.334,ink)
            orb(s*.981,.021,.104,.194,.291,.294,accent)
            orb(s*1.017,.036,.157,.182,.272,.277,base)
            star(s*1.046,.036,.426,.126,accent,4)
        if idx==3:
            for j in range(8):
                y=-.336-j*.117;x=s*(.758+.069*(-1)**j)
                orb(x,y,.61+.067*sin(j),.168-j*.005,.154,.129,blend(hair,shine,.16+.28*(j%2)))
            bow(s*.727,-1.14,.811,.42,accent)
            tube([(.731*s,-1.15,.682,.105),(.752*s,-1.32,.702,.136),(.677*s,-1.507,.69,.016)],hair)
        if idx==4:
            for j,col in [(0,hair),(1,'ff96bd')]:
                f=1 if not j else .61
                tube([(.616*s,.522,.066+j*.17,.294*f),(.715*s,.848-.06*j,.051+j*.174,.199*f),(.849*s,1.146-.161*j,.0+j*.152,.024)],col,.69)
            star(.76*s,.306,.663,.143,white,4)
            star(.622*s,.209,.718,.075,gold,4)
    offset=[-.18,.40,0,-.261,.06,-.414][idx]
    for j,tip in enumerate([-.73,-.558,-.376,-.153,.036,.281,.511,.727]):
        u=tip+(.1 if idx==1 and j==4 else 0)
        a=.27*tip+.73*offset
        end=.245+.097*cos(j*4+idx*2)
        if idx==1:end=.119+.57*(tip+.02)**2
        if idx==4:end=.225+.079*(j%2)
        if idx==5:end=.238+.257*(tip+.14)**2
        if j in [0,7]:end=-.28 if idx!=1 else -.116
        z=.79-.449*tip**2
        pts=[(a,.742,.328,.111),(.65*a+.35*u,.638,.631-.19*tip*tip,.184),(.29*a+.71*u,.42+.041*(j%2),z,.171),(u,end,z+.016,.011)]
        col=blend(hair,shine,.12*(j%3)) if idx!=1 or j!=1 else accent
        tube(pts,col,.54,12,18)
        if j%3!=1:
            tube([(.48*a+.52*u,.609,z+.041,.008),(.36*a+.64*u,.52,z+.082,.032),(.23*a+.77*u,.458,z+.097,.005)],blend(col,shine,.6),.55,8,7)
    if idx==0:
        tube([(-.11,.795,-.034,.053),(-.293,1.13,.03,.047),(.012,1.198,.111,.037),(.096,1.07,.19,.009)],hair,.8)
    if idx==1:
        rope([(-1,.08,-.035),(-.834,.636,.0),(-.5,.887,0),(0,.961,0),(.5,.887,0),(.834,.636,0),(1,.08,-.035)],.079,ink)
        for j in (0,1):rope([(.523,.225+j*.11,.784),(.716,.352+j*.109,.651)],.029,accent)
    if idx==3:
        lathe(-.08,.604,-.098,[(0,.846,.815),(.127,.997,.874),(.291,.94,.796),(.439,.608,.526),(.464,.12,.117)],base,.98,32)
        orb(-.11,1.115,-.095,.092,.105,.086,base)
        flower(-.638,.775,.688,.193)
    if idx==5:
        for j in range(4):
            tube([(.39,.644,-.431,.15),(.798,.967,-.535+j*.142,.24),(1.15,.502,-.624+j*.132,.234),(1.24,-.152,-.606+j*.116,.185),(1.479,-.493+j*.094,-.523+j*.14,.019)],blend(hair,shine,.165*j),.8)
        lathe(0,.432,-.063,[(0,.932,.924),(.144,.896,.923),(.223,.831,.864)],base,1,36)
        orb(0,.466,.808,.919,.061,.475,base,32)
        star(-.028,.56,.889,.117,white)

def dress():
    global part
    part='Torso'
    blouse=[white,base,base,'ffecbe',base,white][idx]
    box(0,.021,0,1.93,1.985,1.0,blouse,.125)
    box(0,-.864,0,1.929,.19,1.03,pants if idx in [0,3,5] else base,.051)
    if idx==0:
        for s in [-1,1]:
            tube([(s*.72,.937,.488,.186),(s*.525,.757,.511,.151),(0,.32,.536,.086)],pants,.28)
            rope([(s*.77,.864,.559),(s*.434,.558,.576),(0,.29,.576)],.022,white)
        bow(0,.272,.607,1,base);star(0,.27,.779,.095,gold)
    if idx==1:
        orb(0,.757,-.355,1.074,.405,.43,base)
        for s in [-1,1]:
            rope([(s*.454,.916,.53),(s*.293,.689,.598),(s*.305,.25,.586)],.031,white)
            orb(s*.305,.227,.584,.046,.089,.052,accent)
        box(0,-.524,.497,1.252,.481,.093,pants)
        star(0,.018,.55,.287,accent,4)
        star(.327,-.122,.546,.105,'bc86fe',4)
        star(-.344,.219,.546,.096,white,4)
    if idx==2:
        for j in range(6):orb(0,.732-.266*j,.514,.047,.047,.036,white)
        for s in [-1,1]:
            rope([(s*.57,.945,.462),(s*.35,.732,.533),(0,.578,.534)],.042,pants)
            rope([(s*.75,-.193,.494),(s*.365,-.61,.504)],.051,white)
        star(-.527,.347,.531,.268,white)
        star(-.527,.347,.59,.177,pants)
        box(0,-.865,0,1.951,.069,1.044,pants,.025)
    if idx==3:
        for s in [-1,1]:
            box(.587*s,.551,.507,.252,.902,.088,pants)
            orb(.587*s,.305,.575,.076,.076,.055,gold)
        box(0,-.202,.50,1.48,1.109,.078,pants)
        box(0,-.319,.559,.948,.607,.043,blend(pants,white,.19))
        flower(.003,-.25,.612,.199)
    if idx==4:
        for j in range(2):
            box(0,.693+j*.199,0,1.98,.28,1.228,accent,.129)
        box(-.56,.239,.581,.389,1.04,.187,accent)
        for j in range(6):orb(-.72+j*.066,-.281,.581,.036,.118,.071,accent)
        for j in range(3):orb(.03,.344-.39*j,.509,.079,.079,.058,white)
        star(-.57,.115,.713,.156,base,4)
    if idx==5:
        for s in [-1,1]:
            box(.677*s,.08,.486,.654,1.743,.105,base)
            rope([(s*.313,.846,.59),(s*.313,-.727,.589)],.031,accent)
        rope([(-.896,.871,.615),(.68,-.57,.624)],.073,pants)
        box(.459,-.407,.65,.962,.636,.237,accent,.105)
        box(.465,-.305,.77,.776,.086,.051,white)
        orb(.186,-.388,.82,.046,.073,.025,pants)
    for s in [-1,1]:
        part=('Right' if s<0 else 'Left')+' Arm'
        sleeve=[white,base,white,'ffe6ae',base,base][idx]
        box(0,-.631,0,.789,.715,.788,skin,.136)
        box(0,.228,0,.954,1.568,.997,sleeve,.151)
        cuff=[pants,pants,base,base,white,accent][idx]
        box(0,-.437,0,.969,.239,1.009,cuff)
        for j in range([1,2,2,4,2,1][idx]):
            box(0,(-.434+j*.213 if idx!=3 else -.306+j*.347),0,.978,.064 if idx!=3 else .148,1.023,sleeve if j==0 and idx!=3 else cuff)
        if idx==1:star(0,.357,.545,.203,'af89ff')
        if idx==5:box(0,.409,0,.974,.223,1.012,white)
        part=('Right' if s<0 else 'Left')+' Leg'
        shorts=idx in (0,4,5)
        box(0,.022,0,.914,1.932,.916,white if shorts else pants,.09)
        if shorts:
            box(0,.63,0,.983,.747,1.026,pants)
            if idx!=5:
                for j in range(4):box(-.36+j*.24,.63,.484,.229,.736,.131,blend(pants,white,.083*(j%2)))
            for j in range(2):box(0,.058-j*.124,0,.933,.064,.944,base)
        elif idx in [1,5,3]:
            box(.321*s,.28,.415,.31,.57,.14,blend(pants,white,.101))
            box(.32*s,.421,.501,.316,.097,.055,blend(pants,white,.24))
        shoe=[pants,ink,base,hair,accent,base][idx]
        box(0,-.735,.062,.966,.495,1.185,shoe,.139)
        box(0,-.92,.075,.975,.16,1.217,white,.062)
        for j in range(2):box(0,-.713+j*.104,.639,.431,.041,.048,accent if idx in (1,4) else white,.014)
        if idx in (0,4):bow(0,-.631,.674,.338,base)
def build():
    global part,parts,palette
    folder=R/'assets/avatars_classic'/name
    spec=R/'avatars_classic'/(name+'.json')
    if folder.exists() and not (folder/'town-anime.txt').exists():raise FileExistsError(folder)
    folder.mkdir(exist_ok=True)
    (folder/'town-anime.txt').write_text('Made by scripts/anime_cast.py')
    palette=[];parts={}
    for key,q in json.loads((R/'assets/avatars_classic/mia/avatar.json').read_text())['parts'].items():
        parts[key]=dict(center=q['center'],pivot=q['pivot'],parent=q['parent'],texture=q['texture'],verts=[],faces=[],uvs=[],normals=[],color=[v/255 for v in rgb(skin)])
    parts['Hair']=dict(id='style',name='Hair',part='Head',texture='body.png',tint=[1,1,1],verts=[],faces=[],uvs=[],normals=[])
    part='Head';hairstyle();dress()
    for key in ('Head','Hair'):
        for p in parts[key]['verts']:
            p[0]*=1.15
            p[1]=round((p[1]+.57)*1.118-.57,5)
            p[2]*=1.085
    tex=Image.new('RGB',(64*16,16))
    for i,col in enumerate(palette):tex.paste(rgb(col),(16*i,0,16*i+16,16))
    assert len(palette)<64
    tex.save(folder/'body.png')
    sub=folder/'expressions';sub.mkdir(exist_ok=True)
    for p in (R/'assets/generated/faces').glob('*.png'):face(p.stem).save(sub/p.name)
    shutil.copyfile(sub/'happy.png',folder/'face.png')
    # Packed gallery atlas used by Blender's root expression control.
    cache=R/'finals/Anime Cast/tests'
    cache.mkdir(parents=True,exist_ok=True)
    moods=['happy']+sorted(f.stem for f in sub.glob('*.png') if f.stem!='happy')
    assert len(moods)==24
    atlas=Image.new('RGBA',(3072,2048))
    for i,m in enumerate(moods):
        with Image.open(sub/(m+'.png')) as im:
            atlas.paste(im.resize((512,512),Image.Resampling.LANCZOS),(i%6*512,i//6*512))
    atlas.save(cache/(name+'.png'))
    (cache/'moods.json').write_text(json.dumps(moods))
    for k,g in parts.items():
        assert np.isfinite(g['verts']).all()
        assert len(g['uvs'])==len(g['verts'])
        assert max(max(f) for f in g['faces'])<len(g['verts'])
    data=dict(name=name,rig='R6',height=1,parts=parts,accessories=[parts.pop('Hair')],expression_folder='expressions')
    (folder/'avatar.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
    spec.write_text(json.dumps(dict(name=name,role=role,rig='R6',height=1,skin='#'+skin,builder='scripts/anime_cast.py'),indent=2))
    print(name,sum(len(g['verts']) for g in list(parts.values())+data['accessories']),'vertices')
if __name__=='__main__':
    for idx,(name,role,colors) in enumerate(CAST):
        skin,hair,shine,dark,iris,base,pants,accent=colors.split()
        build()
