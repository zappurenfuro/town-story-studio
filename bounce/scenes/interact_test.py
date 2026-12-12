"""Interaction tests with our own models (step 3 of the rebuild). One scene per interaction, picked with TEST=:
    TEST=sit   python bounce/run.py bounce/scenes/interact_test.py --out bounce/out/t_sit      walk up and sit on the bench
    TEST=pizza python bounce/run.py bounce/scenes/interact_test.py --out bounce/out/t_pizza    hold a slice, bite it
    TEST=door  python bounce/run.py bounce/scenes/interact_test.py --out bounce/out/t_door     push the door open, walk through
Nobody gets an idle sway here: standing still means still."""
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, walk as W, sit as SI, act as A, use as U, shots as C  # noqa: E402,F401

F = anim.F30
TEST = os.environ.get("TEST", "sit")
HX = 2.31   # door hinge x (assets3d/own/library_own.json door_set.sockets.hinge)


def build_sit():
    S = anim.Scene("t_sit", duration=9.0, set_name="baseplate")
    S.props.append(dict(kind="lib", prop=os.environ.get("BENCH", "own_bench"), name="bench", pos=(0, -4.0, 0), yaw=0, size=(5.3, 1.9, 3.75)))
    a = S.actor("red", avatar="red", x=-10.0, y=3.0, yaw=-90)
    t = W.walk(a, 0.2, 0.0, -2.5, scene=S)
    W.release(a, t + 2 * F)
    t_sit = t + 0.35
    t_end = SI.sit(a, t_sit, seat=dict(x=0.0, y=-3.95, yaw=0.0, h=1.45, box=False), scene=S, face="neutral")
    SI.sit_idle(a, t_end, t_end + 2.2, amp=0.0)
    S.duration = t_end + 2.4
    bench = dict(pos=(0, -4.0, 0), size=(5.3, 1.9, 3.75))
    C.shot(S, 0.0, a, size="wide", height="high", az=35, move="hold", follow=True)
    C.shot(S, t_sit - 0.1, a, size="wide", height="chest", az=-30, move="hold", pose_t=t_end)
    C.shot(S, t_end + 0.5, a, size="medium", height="chest", az=80, move="hold", pose_t=t_end)
    return S


def build_pizza():
    S = anim.Scene("t_pizza", duration=7.0, set_name="baseplate")
    a = S.actor("red", avatar="red", x=0.0, y=0.0, yaw=0)
    a.held = [["own_pizza_slice", 0.0, 7.0]]
    A.pose(a, 0.0, {"rarm.swing": 90, "rarm.raise": 0})                  # slice held out in front
    for k, (sw, ra, tw) in enumerate(((105, -10, 0), (110, 25, 0), (115, 0, 40), (125, 20, 30))):
        a.move(1.0 + k * 1.5, 0.4, {"rarm.swing": sw, "rarm.raise": ra, "rarm.twist": tw}, ease="smooth")
    C.shot(S, 0.0, a, size="close", height="chest", az=60, move="hold", world_az=True)
    C.shot(S, 0.9, a, size="medium", height="chest", az=0, move="hold", world_az=True)
    C.shot(S, 3.2, a, size="medium", height="chest", az=30, move="hold", world_az=True)
    return S


def build_pizza_static():
    S = anim.Scene("t_pizza_s", duration=3.0, set_name="baseplate")
    a = S.actor("red", avatar="red", x=0.0, y=0.0, yaw=0)
    a.held = [["own_pizza_slice", 0.0, 3.0]]
    A.pose(a, 0.0, {"rarm.swing": 90, "rarm.raise": 0})
    for k, az in enumerate((90, 0, -60)):
        C.shot(S, k * 1.0, a, size="medium", height="chest", az=az, move="hold", world_az=True)
    return S


def build_held():
    """TEST=held ITEMS=marker,tray,...: everybody holds one of our items, arm out, three views"""
    items = os.environ.get("ITEMS", "marker,tray").split(",")
    S = anim.Scene("t_held", duration=3.0, set_name="baseplate")
    S.actors = S.actors if hasattr(S, "actors") else []
    for k, it in enumerate(items):
        a = S.actor("a%d" % k, avatar="red", x=0.0, y=k * 14.0, yaw=0)
        a.held = [["own_" + it, 0.0, 99.0]]
        A.pose(a, 0.0, {"rarm.swing": 90, "rarm.raise": 0})
    S.duration = 0.5 * len(items) + 0.5
    for k, a_ in enumerate(S.actors):
        C.shot(S, 0.5 * k, a_, size="medium", height="chest", az=90, move="hold", world_az=True)
    return S


def build_still():
    S = anim.Scene("t_still", duration=8.0, set_name="baseplate")
    a = S.actor("red", avatar="red", x=-4.0, y=0.0, yaw=0)
    b = S.actor("blue", avatar="red", x=4.0, y=0.0, yaw=0)
    SI.hold(a, 0.0, 8.0, kind="alive")           # what plan_story gives an idle actor
    U.alive_layer(b, 0.0, 8.0)                   # ... and a busy one
    S.props.append(dict(kind="lib", prop="own_bench", name="bench", pos=(0, -9.0, 0), yaw=0, size=(5.3, 1.9, 3.75)))
    c = S.actor("green", avatar="red", x=0.0, y=-8.95, yaw=0)
    SI.sit(c, 0.2, seat=dict(x=0.0, y=-8.95, yaw=0.0, h=1.45, box=False), scene=S)
    SI.sit_idle(c, 1.0, 8.0)                     # default amp, the old full rock
    C.shot(S, 0.0, dict(pos=(0, -3, 0), size=(14, 10, 6)), size="wide", height="chest", az=0, move="hold", world_az=True)
    return S


def build_door():
    S = anim.Scene("t_door", duration=9.0, set_name="baseplate")
    S.props.append(dict(kind="lib", prop="own_door_wall", name="wall", pos=(0, 0, 0), yaw=0, size=(13.0, 0.95, 9.6)))
    a = S.actor("red", avatar="red", x=-0.2, y=11.0, yaw=180)
    t = W.walk(a, 0.2, -0.2, 1.95, scene=S)
    W.release(a, t + 2 * F)
    t_reach = t + 0.15
    A.pose(a, t_reach, {"rarm.swing": 69, "rarm.raise": 0}, dur=0.4)
    t_push = t_reach + 0.5
    a.move(t_push, 0.3, {"rarm.swing": 73}, ease="smooth")
    t_open = t_push + 0.1
    S.props.append(dict(kind="lib", prop="own_door_leaf", name="leaf", pos=(HX, 0, 0), yaw=0, size=(4.5, 0.3, 7.0),
                        path=[(0.0, HX, 0, 0), (t_open, HX, 0, 0), (t_open + 0.35, HX, 0, 20), (t_open + 1.1, HX, 0, 85)]))
    A.pose(a, t_open + 0.6, "rest", dur=0.4)
    t = W.walk(a, t_open + 0.9, -0.2, -7.0, scene=S)
    S.duration = t + 0.8
    C.shot(S, 0.0, a, size="wide", height="chest", az=35, move="hold", follow=True)
    C.shot(S, t_reach - 0.1, a, size="medium", height="chest", az=90, move="hold", pose_t=t_push + 0.3)
    C.shot(S, t_open + 0.5, a, size="wide", height="chest", az=15, move="hold", world_az=True, pose_t=t_open + 0.5)
    return S


def build():
    return {"sit": build_sit, "pizza": build_pizza, "pizzas": build_pizza_static, "held": build_held, "still": build_still, "door": build_door}[TEST]()
