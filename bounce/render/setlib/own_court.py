"""own_court: a courthouse (marble steps + columns + door) at the back of a paved plaza with lamps, benches, bins, trees and hedges."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownkit    # noqa: E402
import ownsets   # noqa: E402
import sets as S  # noqa: E402


def build(rng, lk):
    S.plane("oc_grass", -2000, -2000, 2000, 2000, 0.0, S.mat("oc_grass", "#74b34a", 0.9))
    S.plane("oc_plaza", -120, -26.0, 120, 18.0, 0.04, S.mat("oc_plaza", "#d3d0c6", 0.85))
    joint = S.mat("oc_joint", "#b4b1a6", 0.85)
    for i in range(-15, 16):
        S.plane("oc_j%d" % i, i * 8.0, -26.0, i * 8.0 + 0.12, 18.0, 0.05, joint)
    ownkit.place_all("own_court", ownsets.court()[0])
