"""own_dining: the living-room shell with a dining table and chairs (seats chair1-5, table top z 2.65), a real door at the back wall."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("od", "own_dining", ownsets.ROOM, ownsets.dining()[0], [(-10.25, 7.5), (10.25, 7.5)])
