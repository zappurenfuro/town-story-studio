"""own_wedding / own_grad: the ceremony hall (flower arch + runner + chairs facing it, a door in the back wall; or a stage + curtains for the graduation)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    D = ownsets.WEDDING
    ownroom.build_room("ow", "own_wedding", D, ownsets.wedding()[0], [(-6.5, 21.0)], floor="#c8b08a", wall="#f4ece0", skirt="#c9c3b2", ceil="#f4efe6", garden=True, panels=3)
