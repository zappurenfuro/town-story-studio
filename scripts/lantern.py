"""Ten original adult characters designed for close portrait shots."""
from pathlib import Path
import json
import sys
import numpy as np
import nocturne as n

# name, role, cut, outfit, skin, hair shadow/highlight, iris, jacket, trim, length, sway, fringe, shape
CAST = [
 ('ayla','Ayla, 24. Violin maker',0,3,'ffd8bd','d5d8ed','fffdfa','9163bf','262c42','cc596a',.89,.041,.025,'air'),
 ('briar','Briar, 28. Botanist',1,1,'b77958','592335','b85643','91b891','233938','e0a27a',.74,-.08,.031,'bun'),
 ('cleo','Cleo, 26. Bookshop owner',2,2,'f6c09c','161937','494366','da853a','493944','f3d2a1',.57,.055,.036,'bob'),
 ('dahlia','Dahlia, 27. Jazz pianist',3,6,'e5a77d','32234b','95649b','85d3dd','2f2237','e1bdd6',1.14,-.1,.022,'pony'),
 ('emi','Emi, 23. Set illustrator',4,0,'ffdbc7','17171f','414350','68a689','1a2535','76bdc1',.75,.113,.035,'shag'),
 ('freya','Freya, 30. Pastry chef',5,5,'ecc39f','b8754e','fbe1a0','6989bd','7a3840','e9bf7c',1.08,.118,.024,'wave'),
 ('gia','Gia, 25. Dance teacher',6,4,'9c5d46','231628','743340','f7be53','252333','e2816f',.94,-.13,.04,'sweep'),
 ('haru','Haru, 29. Sound designer',7,7,'fad7c0','101f2d','235567','8fcae6','21222c','75b7bc',.72,.074,.015,'dip'),
 ('isla','Isla, 26. Florist',4,2,'ffcfbc','a95376','f9bdd0','ab475d','544668','f8d4cd',.62,-.075,.05,'crop'),
 ('june','June, 28. Photographer',6,3,'eab68c','463025','926853','99bd8c','37332d','dcb871',1.19,.055,.027,'long')
]

def finish(mesh,profile):
    length,drift,fringe,shape=profile[-4:]
    v=np.array(mesh['verts'])
    x,y,z=v.T.copy()
    def s(a):
        b=np.clip(a,0,1)
        return b*b*(3-2*b)
    tail=s((-.15-y)/1.1)
    fore=s((-z-.27)/.36)
    bang=s((y+.19)/.18)*s((.65-y)/.44)*fore*s((.6-np.abs(x))/.26)
    v[:,1]=y+np.minimum(y+.19,0)*(length-1)+bang*(fringe+.018*np.cos(10*x+drift*21))
    v[:,0]+=tail*drift+.043*bang*np.sin(6*x+13*drift)
    v[:,0]*=1+(.13 if shape in ['crop','shag'] else -.04 if shape in ['sweep','long'] else .01)*s((abs(x)-.32)/.59)
    if shape in ('sweep','crop','bob'):
        v[:,0]*=-1
        mesh['faces']=[list(reversed(f)) for f in mesh['faces']]
    if shape=='crop':
        v[:,1]+=np.maximum(0,x)*tail*.38
    if shape=='long':
        v[:,0]+=.086*np.sin(5*y+z)*tail
    # Roll the silhouette away from the jacket.
    v[:,2]-=.04*fore*s((-v[:,1]-.19)/.49)
    mesh['verts']=np.round(v,6).tolist()

def generate(profile):
    name,role,cut,style,skin,lo,hi,iris=profile[:8]
    n.name,n.role,n.idx,n.skin,n.base,n.light,n.iris=name,role,cut,skin,lo,hi,iris
    n.O=n.R/'finals'/'Lantern'
    n.build(profile,finish)

if __name__=='__main__':
    wanted=set(sys.argv[1:])
    missed=wanted-{p[0] for p in CAST}
    if missed:raise SystemExit('Unknown character '+str(sorted(missed)))
    for profile in CAST:
        if not wanted or profile[0] in wanted:generate(profile)
