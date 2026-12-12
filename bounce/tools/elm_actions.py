"""Reusable teleport choreography for plan_story, with opt-in matching exit and entrance."""
import math

def burst(S,a,t,arrival=False):
    x,y=a.value('root.x',t),a.value('root.y',t)
    S.effect(t,'sparkle',pos=(x,y,2.73),n=9,area=2.55,size=.67)
    S.effect(t,'impact',pos=(x,y,.114),radius=1.59,n=10,style='ground',frames=4)
    S.effect(t,'flash',color='#b5f5ff',half=1.55,peak=.29,frames=5)
    S.effect(t,'sfx',name='sparkle',gain=.36)
    S.effect(max(0,t-.094),'sfx',name='whoosh',gain=.35)

def act(S,actors,a,t,d,dur):
    v=d['do']
    if v=='blink_in':
        h=d.get('height',2.23);span=d.get('time',.342)
        a.face(t,d.get('face','shock'))
        a.key(t,{'arms.raise':(52,42),'arms.swing':(-18,-14),'torso.roll':13,'head.tilt':-9,'legs.swing':22})
        a.move(t+span*.31,span*.7,{'arms.raise':(33,30),'arms.swing':(-21,-31),'torso.roll':-6,'head.tilt':6,'torso.pitch':23,'legs.swing':0,'head.nod':19},ease='smooth')
        a.move(t+span+.083,.19,{'arms.raise':(4,4),'arms.swing':(0,0),'torso.roll':0,'head.tilt':0,'torso.pitch':0,'head.nod':-5},ease='out')
        @a.layer
        def fall(actor,tt):
            u=(tt-t)/span
            return {'root.z':h*(1-.55*u-.45*u*u)} if 0<=u<1 else {}
        burst(S,a,t,True)
        S.effect(t+span,'sfx',name='thud',gain=.53)
        S.effect(t+span,'dust',pos=(a.value('root.x',t),a.value('root.y',t),.09),spread=1.24,n=7)
    elif v=='blink_step':
        a.move(t,.065,{'root.x':a.value('root.x',t)+d.get('dx',.58)},ease='out')
        burst(S,a,t)
    elif v=='sneeze':
        # Inhale, fold, rebound. Keep the upper body still after the reaction.
        arm=111 if d.get('pepper') else 62
        a.move(max(0,t-.38),.176,{'rarm.swing':arm,'rarm.twist':24,'larm.swing':32,'head.nod':-23,'torso.pitch':-12,'torso.roll':-6},ease='smooth')
        a.face(max(0,t-.21),'worried')
        a.move(max(0,t-.112),.114,{'rarm.swing':76,'rarm.twist':8,'larm.swing':97,'head.nod':29,'torso.pitch':29,'torso.roll':6},ease='out')
        a.face(t-.031,'sleep')
        S.effect(t,'sfx',name='ui_pop',gain=.34)
        if d.get('warp',True):
            burst(S,a,t+.045)
            a.show(t+.109,False)
        else:
            a.face(t+.19,d.get('face','confused'))
            a.move(t+.088,.17,{'arms.swing':(2,82 if d.get('pepper') else 4),'head.nod':0,'torso.pitch':0,'torso.roll':0,'rarm.twist':0})
    elif v=='give' and d.get("style")=="pass_pepper":
        b=actors[d['to']]
        for actor,start,end in [(a,0,t),(b,t,dur)]:
            if not hasattr(actor,'held'):actor.held=[]
            actor.held.append([d.get('item','pepper_mill'),start,end-(.0001 if actor is a else 0)])
        a.key(0,{'rarm.swing':72})
        a.move(.016,t-.084,{'rarm.swing':93,'rarm.twist':8,'torso.pitch':7})
        b.move(.012,t-.083,{'rarm.swing':92,'rarm.twist':68,'torso.pitch':8})
        a.move(t+.064,.256,{'rarm.swing':3,'torso.pitch':0,'rarm.twist':0})
        b.move(t+.08,.306,{'rarm.swing':112,'rarm.twist':22,'torso.pitch':-4})
        S.effect(t,'sfx',name='ui_pop',gain=.27)

