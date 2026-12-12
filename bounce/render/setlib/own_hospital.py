"""own_hospital: hospital ward: two beds, IV stands, monitors, windows, clock (our own models)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownroom   # noqa: E402
import ownsets   # noqa: E402


def build(rng, lk):
    ownroom.build_room("oho", "own_hospital", ownsets.HOSP, ownsets.hospital()[0], [(0, 34.0)], floor="#cfd8d4", wall="#e8f1ee", skirt="#9cc9b8", ceil="#f4efe6", garden=True, panels=3)
