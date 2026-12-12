"""Shared indoor shell for the own_* rooms (living room, bedroom, cafeteria, white room): cutaway walls (hidden when the camera
is behind them), floor that runs out toward the camera, ceiling panels + lights. Layouts come from core/ownsets.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "core"))
import ownkit    # noqa: E402
import sets as S  # noqa: E402
import sets_school as K  # noqa: E402
from sets import Batch, mat, emit_mat, plane, cutaway  # noqa: E402


def build_room(pre, set_name, D, layout, back_boxes, floor="#c99a63", wall="#f1e4c8", skirt="#8a5528", ceil="#efe8da", garden=True, panels=2):
    X0, X1, Y0, Y1, H = D["X0"], D["X1"], D["Y0"], D["Y1"], D["H"]
    plane(pre + "_floor", X0 - 0.5, Y0 - 0.5, X1 + 0.5, Y1 + 40.0, 0.0, mat(pre + "_floor", floor, 0.55))
    if garden:
        plane(pre + "_garden", X0 - 80, Y0 - 120, X1 + 80, Y0 - 0.5, 0.0, mat(pre + "_garden", "#74b34a", 0.9))
    wm, sm = mat(pre + "_wall", wall, 0.85), mat(pre + "_skirt", skirt, 0.6)
    roots = ownkit.place_all(set_name, layout)

    def group(name, boxes, p, n, key):
        B = Batch(name)
        for cx, cy, w, d in boxes:
            B.box((cx, cy, H / 2), (w, d, H), wm)
            B.box((cx + (0.0 if d < w else (0.35 if n[0] > 0 else -0.35)), cy + (0.0 if d > w else (0.35 if n[1] > 0 else -0.35)), 0.4),
                  (w if d < w else 0.25, d if d > w else 0.25, 0.8), sm)
        cutaway(B.build() + ownkit.meshes(roots, key), p, n)

    group(pre + "_back", [(cx, Y0 + 0.5, w, 0.7) for cx, w in back_boxes], (0, Y0, 0), (0, 1, 0), "back")
    group(pre + "_front", [(0, Y1 + 0.25, X1 - X0, 0.5)], (0, Y1, 0), (0, -1, 0), "front")
    group(pre + "_left", [(X0 - 0.25, (Y0 + Y1) / 2, 0.5, Y1 - Y0)], (X0, 0, 0), (1, 0, 0), "left")
    group(pre + "_right", [(X1 + 0.25, (Y0 + Y1) / 2, 0.5, Y1 - Y0)], (X1, 0, 0), (-1, 0, 0), "right")
    C = Batch(pre + "_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat(pre + "_ceiling", ceil, 0.8))
    cy = (Y0 + Y1) / 2
    xs = [(X0 + X1) / 2 + (k - (panels - 1) / 2) * (X1 - X0) / panels for k in range(panels)]
    for x in xs:
        C.box((x, cy, H - 0.15), (5.0, 3.0, 0.2), emit_mat(pre + "_panel", "#fff4dc", 1.6))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    for x in xs:
        K.area_light((x, cy, H - 0.4), (6.0, 6.0), 520.0, "#fff1d8", shadow=True, square=True)
    S.point(((X0 + X1) / 2, Y1 - 6.0, 7.0), "#fff4e6", 110.0, 1.0)
