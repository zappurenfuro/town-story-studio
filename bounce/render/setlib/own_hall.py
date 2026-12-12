"""own_hall: a school hallway from our own models: a back wall of lockers alternating with classroom doors (own_door_wall +
closed own_door_leaf), clocks, windows and notice boards on the camera-side wall. Walls, ends and ceiling are cutaways."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "core"))
import ownkit    # noqa: E402
import ownsets   # noqa: E402
import sets as S  # noqa: E402
import sets_school as K  # noqa: E402
from sets import Batch, mat, emit_mat, plane, cutaway  # noqa: E402

R = ownsets.HALL


def build(rng, lk):
    X0, X1, Y0, Y1, H = R["X0"], R["X1"], R["Y0"], R["Y1"], R["H"]
    plane("oh_floor", X0 - 0.5, Y0 - 0.5, X1 + 0.5, Y1 + 40.0, 0.0, mat("oh_floor", "#d4d6d2", 0.35))
    stripe = mat("oh_stripe", "#6f9ac4", 0.5)
    for y in (-4.0, 4.0):
        plane("oh_stripe%d" % y, X0, y - 0.2, X1, y + 0.2, 0.02, stripe)
    wall, skirt = mat("oh_wall", "#f1e4c8", 0.85), mat("oh_skirt", "#46689f", 0.6)
    roots = ownkit.place_all("own_hall", ownsets.hall()[0])
    B = Batch("oh_back")                                               # slabs behind the lockers (door segments are models)
    for cx, kind in ownsets.hall_segments():
        if kind == "lockers":
            B.box((cx, Y0 - 0.35 + 0.2, H / 2), (13.0, 0.7, H), wall)
    cutaway(B.build() + ownkit.meshes(roots, "back"), (0, Y0, 0), (0, 1, 0))
    F = Batch("oh_front")
    F.box((0, Y1 + 0.25, H / 2), (X1 - X0, 0.5, H), wall)
    F.box((0, Y1 - 0.1, 0.45), (X1 - X0, 0.25, 0.9), skirt)
    cutaway(F.build() + ownkit.meshes(roots, "front"), (0, Y1, 0), (0, -1, 0))
    for side, x, n in (("l", X0, (1, 0, 0)), ("r", X1, (-1, 0, 0))):
        E = Batch("oh_end" + side)
        E.box((x + (-0.25 if side == "l" else 0.25), 0, H / 2), (0.5, Y1 - Y0 + 1.4, H), wall)
        cutaway(E.build(), (x, 0, 0), n)
    C = Batch("oh_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 80, Y1 - Y0 + 60, 0.4), mat("oh_ceiling", "#e9e6dc", 0.8))
    xs = [-45 + 18 * i for i in range(6)]
    for x in xs:
        C.box((x, 0, H - 0.15), (6.0, 1.6, 0.2), emit_mat("oh_panel", "#f5fbff", 1.8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    for x in xs:
        K.area_light((x, 0.0, H - 0.4), (7.0, 4.0), 420.0, "#f4fbff", shadow=True)
