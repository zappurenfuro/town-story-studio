"""own_office: subscription office: three desks with laptops, notice board, clock, windows (our own models)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("oof", "own_office", ownsets.OFFICE, ownsets.office()[0], [(0, 40.0)], floor="#b9b4a8", wall="#eef0f2", skirt="#8c9aa8", ceil="#f4efe6", garden=True, panels=3)
