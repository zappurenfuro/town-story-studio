"""own_cafe: a school cafeteria: four long tables with chairs on both sides, windows and a clock on the back wall, notice boards."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("oc", "own_cafe", ownsets.CAFE, ownsets.cafe()[0], [(0, 60.0)], floor="#dcd6c4", wall="#f3e6bd", skirt="#c9382f", garden=False, panels=4)
