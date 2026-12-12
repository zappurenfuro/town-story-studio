"""Build the three furnished town sets from their setlib metadata."""
import os
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent / "core"))
import ownkit
import ownroom
import ownsets
import setinfo
import sets as S

def build(name):
    layout=setinfo.get(name)["layout"]
    if name in ("town_bus_stop", "town_high_street"):
        S.plane("town_grass",-180,-180,180,180,0,S.mat("town_verge","#78946d",.9))
        concrete=S.mat("town_concrete","#c2beb2",.85)
        S.plane("town_walk",-140,-4,140,7,.045,concrete)
        S.plane("town_far_walk",-140,-24,140,-17,.045,concrete)
        S.plane("town_road",-140,-17,140,-4,.020,S.mat("town_asphalt","#545658",.88))
        pale=S.mat("town_road_paint","#dfd5b4",.75)
        for i in range(-18,19):
            S.plane("town_centre_"+str(i),i*7,-10.63,i*7+3.4,-10.48,.032,pale)
        for i in range(-15,16):
            S.plane("town_joint_"+str(i),i*4,-3.92,i*4+.019,6.97,.047,S.mat("town_joints","#a5a39a",.82))
        for x in (-61,-31.5,-2,31.5,65):
            S.plane("town_entry",x-2.55,-27,x+2.55,-23.98,.044,concrete)
        for j in range(8):
            S.plane("town_crosswalk",-3.7,-16.45+1.57*j,-.15,-15.77+1.57*j,.04,pale)
        ownkit.place_all(name,layout)
        return
    home=name!="town_classroom"
    dim=dict(X0=-11 if home else -13,X1=11 if home else 13,Y0=-8.9 if home else -10.4,Y1=9 if home else 10,H=9.6)
    ownroom.build_room(name,name,dim,layout,[(0,dim['X1']-dim['X0'])],
                       floor="#bc966f" if home else "#b3b7aa",wall="#e7decc" if home else "#dedfce",
                       skirt="#8c7459" if home else "#75867c",garden=False)


    # Sash windows are shallow set pieces and follow the rear-wall cutaway.
    back_y=dim["Y0"]+.92
    width=5.8 if home else 5.1
    cx={"town_living_room":-4.1, "town_bedroom":6.8, "town_bakery":8.51}.get(name,8.3)
    if name=="town_bakery":
        width=3.65
    cz=5.3 if home else 5.5
    glaze=S.mat(name+"_glass","#9eafb1",.25)
    trim=S.mat(name+"_trim","#e7e2d4",.55)
    window=S.Batch(name+"_sash")
    window.box((cx,back_y,cz),(width,.10,3.55),glaze)
    for x in (cx-width/2,cx,cx+width/2):
        window.box((x,back_y+.095,cz),(.13,.14,3.67),trim)
    for z in (cz-1.77,cz+.20,cz+1.77):
        window.box((cx,back_y+.10,z),(width+.15,.16,.115),trim)
    window.box((cx,back_y+.21,cz-1.82),(width+.40,.46,.12),trim)
    for i in range(4):
        window.box((cx,back_y+.20,cz+1.62-i*.147),(width,.18,.067),trim)
    S.cutaway(window.build(),(0,dim["Y0"],0),(0,1,0))
    if name=="town_living_room":
        woven=S.mat("town_wool_rug","#918575",.94)
        S.plane("town_wool_ground",-4.7,-2.2,3.0,1.10,.012,woven)
        stripe=S.mat("town_wool_selvedge","#746d62",.90)
        for edge in (-4.55,-4.45,2.75,2.85):
            S.plane("town_selvedge",edge,-2.18,edge+.034,1.08,.014,stripe)
    elif name=="town_classroom":
        rail=S.Batch("classroom_pin_rail")
        rail.box((0,back_y,3.10),(dim["X1"]-dim["X0"],.105,.14),S.mat("town_maple_trim","#b6a387",.58))
        S.cutaway(rail.build(),(0,dim["Y0"],0),(0,1,0))
