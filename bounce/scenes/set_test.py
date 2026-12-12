"""Look at a set of ours: SET=own_park ANGLE=0|1|2 python bounce/run.py bounce/scenes/set_test.py --sheet-only --out ...
Three still angles per set: default camera, reverse, wide."""
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa: E402

SET = os.environ.get("SET", "own_park")


def build():
    S = anim.Scene("set_" + SET, duration=3.0, set_name=SET)
    a = S.actor("red", avatar="red", x=-2.0, y=0.0, yaw=0)
    b = S.actor("blue", avatar="red", x=2.0, y=0.0, yaw=0)
    if SET in ("own_room", "own_bedroom"):                      # the hero door: the set has the wall, the beat hangs the leaf
        S.props.append(dict(kind="lib", prop="own_door_leaf", name="leaf", pos=(2.31, -10.5, 0), yaw=0, size=(4.5, 0.3, 7.0)))
    if SET == "own_wedding":
        S.props.append(dict(kind="lib", prop="own_door_leaf", name="leaf", pos=(12.81, -14.5, 0), yaw=0, size=(4.5, 0.3, 7.0)))
    box = dict(pos=(0, 0, 0), size=(34, 8, 7)) if SET in ("own_office", "own_hospital") else dict(pos=(0, 0, 0), size=(34, 8, 7)) if SET in ("own_park", "own_street", "own_court") else dict(pos=(0, 0, 0), size=(16, 8, 7))
    angles = (("wide", 0, "chest"), ("wide", 125, "chest"), ("wide", 55, "high")) if SET in ("own_room", "own_bedroom") else (("wide", 0, "chest"), ("wide", 180, "chest"), ("wide", 55, "high"))
    for k, (size, az, h) in enumerate(angles):
        C.shot(S, k * 1.0, box, size=size, height=h, az=az, move="hold", world_az=True)
    return S
