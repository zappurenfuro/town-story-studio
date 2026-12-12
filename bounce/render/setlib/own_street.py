"""own_street: a neighbourhood street from our own models. Near sidewalk y -4..6 (the stage), road y -16..-4 with a dashed
centre line, far sidewalk, houses with fences and hedges on both sides facing the road, parked cars, lamps, hydrants."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownkit    # noqa: E402
import ownsets   # noqa: E402
import sets as S  # noqa: E402


def build(rng, lk):
    S.plane("os_grass", -2000, -2000, 2000, 2000, 0.0, S.mat("os_grass", "#74b34a", 0.9))
    walk = S.mat("os_walk", "#d3d0c6", 0.85)
    S.plane("os_walk_near", -400, -4.0, 400, 6.0, 0.04, walk)
    S.plane("os_walk_far", -400, -22.0, 400, -16.0, 0.04, walk)
    S.plane("os_road", -400, -16.0, 400, -4.0, 0.02, S.mat("os_road", "#51565e", 0.9))
    kerb = S.mat("os_kerb", "#aaa79d", 0.8)
    for n, (a, b) in (("a", (-4.0, -3.6)), ("b", (-16.4, -16.0)), ("c", (5.6, 6.0)), ("d", (-22.0, -21.6))):
        S.plane("os_kerb_" + n, -400, a, 400, b, 0.07, kerb)
    dash = S.mat("os_dash", "#e8c64a", 0.7)
    for i in range(-40, 40):
        S.plane("os_dash%d" % i, i * 8.0, -10.15, i * 8.0 + 4.0, -9.85, 0.05, dash)
    ownkit.place_all("own_street", ownsets.street()[0])
