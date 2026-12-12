"""own_white: a tiny plain white room (nothing in it, floating signs carry the story)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("ow", "own_white", ownsets.WHITE, [], [(0, 22.0)], floor="#f2f2ee", wall="#fbfbf8", skirt="#dcdcd6", ceil="#ffffff", garden=False)
