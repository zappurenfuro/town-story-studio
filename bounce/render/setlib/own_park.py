"""own_park: the park rebuilt from our own low-poly models (layout in core/ownsets.py). Grass, a paved path along x, benches,
lamps, bins, hedges, a picket fence, trees and a skyline of houses."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownkit    # noqa: E402
import ownsets   # noqa: E402
import sets as S  # noqa: E402


def build(rng, lk):
    S.plane("op_grass", -2000, -2000, 2000, 2000, 0.0, S.mat("op_grass", "#74b34a", 0.9))
    S.plane("op_path", -400, -3.0, 400, 3.0, 0.03, S.mat("op_path", "#d6cfbd", 0.85))
    S.plane("op_kerb_a", -400, 3.0, 400, 3.35, 0.05, S.mat("op_kerb", "#b9b2a1", 0.8))
    S.plane("op_kerb_b", -400, -3.35, 400, -3.0, 0.05, S.mat("op_kerb2", "#b9b2a1", 0.8))
    ownkit.place_all("own_park", ownsets.park()[0])
