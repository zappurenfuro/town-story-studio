"""own_room: a living room from our own models: back wall with a real door (own_door_wall; hang an own_door_leaf at hinge
(2.31, -10.5) in the beat to open it), sofa, rug + coffee table, bookshelf, floor lamp, windows, paintings. Walls are cutaways."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("or", "own_room", ownsets.ROOM, ownsets.room()[0], [(-10.25, 7.5), (10.25, 7.5)])
