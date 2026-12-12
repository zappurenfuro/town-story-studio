"""Shared bits for the own_* sets in render/setlib: place a layout from core/ownsets.py and check nothing floats."""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "core"))
import proplib  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")     # run.py hides Blender stdout, so the check goes to a file


def place_all(set_name, layout):
    """-> [(model, root, z, wall)]; writes out/set_check_<set>.txt listing floor models whose lowest point is not on z = 0"""
    roots = []
    for m, x, y, yaw, sc, z, wall in layout:
        r = proplib.build("own_" + m)
        r.location, r.rotation_euler, r.scale = (x, y, z), (0, 0, math.radians(yaw)), (sc, sc, sc)
        roots.append((m, r, z, wall))
    bpy.context.view_layer.update()
    bad = []
    for m, r, z, wall in roots:
        zs = [(o.matrix_world @ Vector(c)).z for o in r.children_recursive if o.type == "MESH" for c in o.bound_box]
        if zs and abs(min(zs) - z) > 0.05:
            bad.append("FLOATING: %s min z %.2f (expected %.2f)" % (m, min(zs), z))
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "set_check_%s.txt" % set_name), "w").write("%s: %d models placed, %d floating\n%s\n" % (set_name, len(roots), len(bad), "\n".join(bad)))
    return roots


def meshes(roots, wall):
    return [o for m, r, z, w in roots if w == wall for o in r.children_recursive if o.type == "MESH"]
