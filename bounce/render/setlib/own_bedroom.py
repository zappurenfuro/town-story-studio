"""own_bedroom: bed with a pillow and blanket, nightstand, night light on the wall, wardrobe, rug, window, a real door (hang an
own_door_leaf at hinge (2.31, -10.5)). Seats: chair1. Lying: the bed top is z 2.6, pillow end x -10.6."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("ob", "own_bedroom", ownsets.BEDROOM, ownsets.bedroom()[0], [(-9.25, 5.5), (9.25, 5.5)], floor="#b98f5f", wall="#d9e4f0", skirt="#46689f")
