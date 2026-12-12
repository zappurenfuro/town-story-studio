from pathlib import Path
import json
folder=Path(__file__).resolve().parents[1]/'bounce/clips/miss_me_most'
lines=["In this town, sneeze and you land beside whoever misses you most.","I sneezed halfway through my math test.","Mom. I'd been gone eleven minutes.","My little sister Mia thought that was hilarious.","Then, on Tuesday, she disappeared.","For three days I tried to sneeze my way to her.","I tried at school.","I tried across town.","Every single time, Mom.","On try forty-three, I only moved six inches.","Wait. Could she still miss me if she was holding me?","I hugged Mom. Don't let go.","One sniff of pepper, and...","Leo? You brought pepper?","Mia was trapped in the old maze.","She'd been trying to sneeze since Tuesday.","I gave her the pepper.","One tiny sneeze,","and Mom had her little girl back.","Now it was my turn.","Guess who missed me most.","Question four, Leo."]
plan={'cast':{'leo':'red','mia':'mia','mom':'mom','tutor':'teacher'},'polish':'soft_outline','beats':[]}
K='elm_cypress';B='elm_linden';S='town_classroom';M='maze_hall';T='town_high_street'
def d(who,verb,at=0,**kw):return dict(who=who,do=verb,at=at,**kw)
def pose(n,p,f,t=0):return d(n,'pose',t,pose=p,face=f,keep=True)
def face(n,f,t=0):return d(n,'face',t,face=f)
def sneeze(t,pep=False,warp=True,n='leo'):return d(n,'sneeze',t,pepper=pep,warp=warp)
def mill(n='leo',arm='up'):return d(n,'hold',item='pepper_mill',arm=arm)
def shot(on,size='medium',az=0,at=0,m='push',h='chest',**kw):
    o=dict(on=on.split() if ' ' in on else on,size={'c':'close','m':'medium','w':'wide','x':'xclose'}.get(size,size),at=at,az=az,world_az=True,height=h,move=m,amount=.16)
    o.update(kw);return o
def add(s,place,actions,shots,**kw):
    n=len(plan['beats'])
    b=dict(text=lines[n],set=s,place=place,do=actions,shots=shots,life=[0,0],**kw)
    if s==M:
        b['look']=dict(haze=dict(color='#365a71',start=9,scale=35,max=.56),weather='mist',ambient=dict(color='#97aec9',strength=.53),bloom=.24,sat=.97)
    elif s==T:
        b['look']=dict(haze=dict(color='#b4c9d4',start=10,scale=39,max=.38),weather='shower',sun=dict(energy=1.79,angle=14,color='#ffefdc'),ambient=dict(color='#becce4',strength=.77),sky=[[0,'#d3dce3'],[.29,'#919fab'],[.8,'#687a8b']],sat=.9)
    else:b['look']=dict(haze=dict(color='#ffdebf',start=15,scale=32,max=.112),bloom=.192,exposure=.125,sat=.94)
    plan['beats'].append(b)
def solo(y=1,yaw=17):return {'leo':[0,y,yaw]}
def pair(n='mom',gap=4.36,y=1):return {'leo':[-gap/2,y,-44],n:[gap/2,y,44]}
def tag(n,text,clr='#247d8a',z=6.86):return [dict(over=n,text=text,color=clr,name='count',size=.58,z=z,sfx=False)]
add(K,pair(),[d('leo','blink_in',height=3.18,time=.365),d('mom','shock',.237),sneeze(1.16,False,False),pose('mom','shrug','happy',1.53),d('leo','look',2.3,turn=19),face('leo','confused',2.71)],
    [shot('leo','m',-17,follow=True,kick=.37),shot('leo','c',-25,.761,punch=1.16),shot('leo mom','m',1,1.702,'pull'),shot('mom','c',28,2.838)])
add(S,solo(-.61,-21),[d('leo','hold',item='homework'),face('leo','worried'),d('leo','look',.26,nod=24),sneeze(1.836)],[shot('leo','m',8,h='high'),shot('leo','c',-18,1.02,punch=1.82)])
add(K,pair(),[d('leo','blink_in',height=1.61,time=.285),d('mom','wave',.26),pose('leo','facepalm','confused',.907)],
    [shot('mom leo','m',-5,'w0',pose_at=.324),shot('leo','c',-4,.847)],signs=tag('mom','11 MIN'))
add(B,pair('mia'),[pose('leo','hips','angry'),d('mia','point',.19,xy=[-2.19,1],face='grin'),pose('mia','cover','joy',1.163),d('mia','hop',1.325)],
    [shot('leo mia','m',-10),shot('mia','c',23,1.052,punch=1.42)])
add(B,{'mia':[2.18,1,21]},[d('mia','wave',0),d('mia','vanish',1.143)],[shot('mia','m',-7,0,'pull',punch=1.11)],sfx=[['rise',.21,.34]])
add(B,solo(1.14,-19),[mill(),face('leo','teary'),d('leo','look',.16,nod=18),sneeze(1.901,True)],[shot('leo','m',-5),shot('leo','c',14,1.11)],signs=tag('leo','DAY 3','#ae4838'))
add(S,solo(.08,14),[mill(),sneeze(.712,True)],[shot('leo','m',-6,h='ground',punch=.689)])
add(T,solo(-18.62,-23),[mill(),sneeze(.84,True)],[shot('leo','m',9,h='chest',punch=.804)])
add(K,pair(),[d('leo','blink_in',height=1.824,time=.27),mill(arm='down'),pose('mom','cover','teary',.15),face('leo','worried',.48)],[shot('mom leo','m',3,pose_at=.312),shot('mom','c',19,.778)])
add(K,pair(gap=4.36),[mill(),pose('mom','cover','teary'),sneeze(1.208,True,False),d('leo','blink_step',1.345,dx=.58),d('leo','look',1.807,nod=24)],[shot('leo mom prop:count','m',0),shot('leo mom','m',-17,1.002,'push','high',punch=1.36)],signs=tag('leo','TRY 43','#ba5730'))
add(K,pair(gap=3.78),[mill(arm='down'),d('leo','shock',0),face('leo','happy',.68),pose('mom','shrug','confused',.82),d('leo','nod',1.667)],[shot('leo','c',-16),shot('mom','m',19,.974),shot('leo','c',-8,1.781)])
add(K,pair(gap=2.21),[mill(arm='down'),d('leo','hug',.167,to='mom',until=1.9,face='teary')],[shot('leo mom','m',0,0,'push'),shot('leo mom','c',-13,.909)],contacts=[['leo','mom',0,'end']])
add(K,pair(gap=2.21),[d('leo','hug',0,to='mom',until=1.53,face='worried'),mill(arm='down'),sneeze(1.123,True)],[shot('leo mom','m',11,0,'push',punch=1.097)],contacts=[['leo','mom',0,'end']])
add(M,pair('mia'),[d('leo','blink_in',height=1.35,time=.234),mill(),face('mia','shock'),d('mia','point',.472,xy=[-2.18,1],face='happy')],[shot('mia leo','m',-6,pose_at=.292),shot('mia','c',27,.611)])
add(M,pair('mia'),[mill(),face('leo','worried'),pose('mia','hands_on_head','worried'),d('mia','look',.716,turn=-23)],[shot('leo mia','m',9,0,'pull','high'),shot('leo','c',-10,1.134)])
add(M,pair('mia'),[mill(),face('leo','confused'),sneeze(.702,False,False,'mia'),pose('mia','shrug','teary',1.166)],[shot('mia','c',21),shot('mia','m',-7,1.096,'pull')])
add(M,pair('mia',gap=3.98),[face('mia','worried'),face('leo','happy'),d('leo','give',.499,to='mia',style='pass_pepper',item='pepper_mill')],[shot('leo mia','m',2,0,'push',punch=.49)])
add(M,pair('mia',gap=3.98),[mill('mia'),face('leo','happy'),sneeze(.852,True,True,'mia')],[shot('mia','m',-4,0,'pull',punch=.832)])
add(K,{'mia':[-1.105,1,-43],'mom':[1.105,1,43]},[d('mia','blink_in',height=1.36,time=.274),mill('mia','down'),d('mia','hug',.478,to='mom',until=1.84,face='joy')],[shot('mia mom','m',2,0,'push',pose_at=.3),shot('mia mom','c',14,.922)],contacts=[['mia','mom',0,'end']])
add(M,solo(1,19),[face('leo','happy'),sneeze(.857)],[shot('leo','c',-6,punch=.85)])
add(S,solo(.05,-23),[d('leo','blink_in',height=1.73,time=.294),face('leo','confused',.52),d('leo','look',.674,turn=-29)],[shot('leo','m',11,pose_at=.36,kick=.29),shot('leo','x',-16,.744)])
add(S,{'tutor':[0,-4.232,18]},[d('tutor','hold',item='homework'),face('tutor','smug'),d('tutor','nod',.616)],[shot('tutor','m',-9,0,'push',punch=.396),shot('tutor','c',15,.995)])
(folder/'plan.json').write_text(json.dumps(plan,indent=2))


