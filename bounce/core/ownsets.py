"""Layouts of our own sets (pure python): which own_* model stands where. render/setlib/own_<name>.py builds them in Blender,
propinfo reads them for seats and solid collision boxes, so a thing is placed once and known everywhere.
Coordinates: studs, +x screen-left, default camera on +y looking toward -y; floor models stand on z = 0.
A layout row is (model, x, y, yaw_deg, scale, z, wall): z > 0 = hung on a wall; wall = which indoor wall group it belongs to
("back" y-, "front" y+, "left" x-, "right" x+, None) so the camera cutaway hides it with that wall."""
import json
import math
import os
import random

_LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets3d", "own", "library_own.json")
SIZE = {k: tuple(v["size_studs"]) for k, v in json.load(open(_LIB)).items()}     # model -> (x, y, z) studs
SIZE["bench"] = (5.3, 1.9, 3.75)
SOLID = {"bed": (3.7, 2.3, 1.2), "nightstand": (1.0, 0.9, None), "wardrobe": (2.35, 1.0, None), "table": (3.5, 1.6, 2.65), "lamp": (0.5, 0.5, None), "bin": (0.8, 0.8, None), "tree": (0.7, 0.7, 4.0), "hydrant": (0.7, 0.7, None), "car": (4.5, 2.1, None),
         "house": (8.8, 7.2, None), "bookshelf": (2.0, 0.6, None), "floor_lamp": (0.8, 0.8, None), "locker": (0.8, 0.7, None)}   # half-extents, top z


def R(m, x, y, yaw=0.0, sc=1.0, z=0.0, wall=None):
    return (m, x, y, yaw, sc, z, wall)


def park():
    rng = random.Random(11)
    L = []
    benches = ((-12.0, -6.0), (8.0, -6.0), (28.0, -6.0))
    for x, y in benches:
        L.append(R("bench", x, y))
    for x in (-20.0, 14.0, 34.0):
        L.append(R("lamp", x, -4.4))
    for x in (-26.0, 24.0, 42.0):
        L.append(R("lamp", x, 4.4, 180.0))
    for x, y in ((-17.0, -5.4), (15.0, -5.4), (-25.0, -5.4)):
        L.append(R("bin", x, y))
    for i in range(14):                                        # hedge row behind the benches
        L.append(R("bush", -50 + i * 7.5 + rng.uniform(-1, 1), -10.0 + rng.uniform(-0.6, 0.6), rng.uniform(-15, 15), rng.uniform(0.9, 1.3)))
    for i in range(9):                                         # and a lower one on the camera side, clear of the middle
        x = -36 + i * 9.0 + rng.uniform(-1, 1)
        if abs(x) > 20:
            L.append(R("bush", x, 9.5 + rng.uniform(-0.5, 0.5), rng.uniform(-15, 15), rng.uniform(0.8, 1.1)))
    for i in range(24):                                        # picket fence along the back, beyond any camera behind the stage
        L.append(R("fence", -69.0 + i * 6.0, -40.0))
    L += _trees(rng, 46, 34, 70, 120, clear=(34, -44, 48), fence_y=-40.0)
    for x in (-60.0, -30.0, 0.0, 28.0, 58.0):                  # a few houses on the skyline
        L.append(R("house", x + rng.uniform(-5, 5), -85.0 - rng.uniform(0, 10)))
    return L, {"bench%d" % (i + 1): (x, y + 0.05, 0.0, 1.45) for i, (x, y) in enumerate(benches)}


def _trees(rng, n, r0, r1, r2, clear, fence_y=None):
    """n trees in a ring r0..r1 (first 2/3) and r1..r2; never inside |x| < clear[0], clear[1] < y < clear[2] (camera lanes)"""
    out = []
    for i in range(n):
        for _ in range(30):
            a = rng.uniform(0, 2 * math.pi)
            r = rng.uniform(r0, r1) if i < n * 2 // 3 else rng.uniform(r1, r2)
            x, y = math.cos(a) * r, math.sin(a) * r
            if abs(x) < clear[0] and clear[1] < y < clear[2]:
                continue
            if fence_y is not None and abs(y - fence_y) < 1.5 and abs(x) < 70:
                continue
            out.append(R("tree", x, y, rng.uniform(0, 360), rng.uniform(1.1, 1.8)))
            break
    return out


def street():
    """sidewalk y -4..6 (stage), road y -16..-4, far sidewalk, houses both sides facing the road"""
    rng = random.Random(5)
    L = []
    for x in (-30.0, 22.0, 46.0, -54.0):
        L.append(R("lamp", x, -3.2))
    for x in (-16.0, 30.0):
        L.append(R("hydrant", x, -3.0))
    for x, y, yaw in ((-22.0, -6.4, 0.0), (14.0, -13.6, 180.0), (40.0, -6.4, 180.0), (-48.0, -13.6, 0.0), (66.0, -13.6, 0.0)):
        L.append(R("car", x, y, yaw))
    for x in (-8.0, 36.0):
        L.append(R("bin", x, -3.2))
    for i in range(6):                                         # far side: hedges and houses facing the road (no fence: the reverse camera stands out here)
        L.append(R("house", -60 + i * 24.0 + rng.uniform(-2, 2), -46.0))
        L.append(R("bush", -66 + i * 24.0 + rng.uniform(-2, 2), -24.0, rng.uniform(-15, 15), rng.uniform(0.8, 1.1)))
        if abs(-48 + i * 24.0) > 26:
            L.append(R("tree", -48 + i * 24.0 + rng.uniform(-3, 3), -21.0, rng.uniform(0, 360), rng.uniform(1.0, 1.4)))
    for i in range(6):                                         # camera side: houses turned to the road, far behind the camera lane
        L.append(R("house", -60 + i * 24.0 + rng.uniform(-2, 2), 58.0, 180.0))
        if abs(-52 + i * 24.0) > 26:
            L.append(R("tree", -52 + i * 24.0, 14.0, rng.uniform(0, 360), rng.uniform(1.0, 1.4)))
    L += _trees(rng, 24, 60, 100, 150, clear=(40, -30, 50))
    return L, {}


# indoor sets ----------------------------------------------------------------------------------------------------------
ROOM = dict(X0=-14.0, X1=14.0, Y0=-11.0, Y1=10.0, H=9.6)
HALL = dict(X0=-52.0, X1=52.0, Y0=-5.5, Y1=5.5, H=9.6)
BEDROOM = dict(X0=-12.0, X1=12.0, Y0=-11.0, Y1=9.0, H=9.6)
CAFE = dict(X0=-30.0, X1=30.0, Y0=-12.0, Y1=10.0, H=10.5)
WHITE = dict(X0=-11.0, X1=11.0, Y0=-9.0, Y1=8.0, H=9.6)


def room():
    Y0 = ROOM["Y0"]
    L = [R("door_wall", 0.0, Y0 + 0.5, wall="back"),
         R("sofa", -10.25, -8.4), R("painting", -10.25, Y0 + 0.95, 0.0, 1.0, 5.0, "back"),
         R("rug", 0.0, -3.0), R("coffee_table", 0.0, -3.0), R("floor_lamp", -4.8, -9.5),
         R("bookshelf", 10.25, Y0 + 1.5, wall="back"),
         R("window", ROOM["X1"] - 0.6, -4.0, 90.0, 1.0, 3.0, "right"), R("window", ROOM["X1"] - 0.6, 3.5, 90.0, 1.0, 3.0, "right"),
         R("painting", ROOM["X0"] + 0.6, -3.0, -90.0, 1.0, 4.8, "left")]
    for x, y, sc in ((-18.0, -26.0, 1.3), (19.0, -30.0, 1.5), (-32.0, -40.0, 1.7), (34.0, -24.0, 1.3), (-26.0, -52.0, 1.5), (27.0, -50.0, 1.6)):
        L.append(R("tree", x, y, x * 13 % 360, sc))              # seen through the door: the garden outside the back wall
    seats = {"sofa_l": (-10.25 - 2.0, -8.1, 0.0, 2.0), "sofa_m": (-10.25, -8.1, 0.0, 2.0), "sofa_r": (-10.25 + 2.0, -8.1, 0.0, 2.0)}
    return L, seats


def bedroom():
    D = BEDROOM; Y0 = D["Y0"]
    L = [R("door_wall", 0.0, Y0 + 0.5, wall="back"), R("bed", -7.8, -7.9), R("nightstand", -11.0, -4.4, 0.0, 1.0, 0.0, None),
         R("night_light", D["X0"] + 0.35, -4.4, -90.0, 1.0, 2.4, "left"), R("wardrobe", 9.25, Y0 + 1.4, wall="back"),
         R("rug", 4.0, -2.0), R("window", D["X1"] - 0.6, -3.0, 90.0, 1.0, 3.0, "right"), R("painting", -3.0, Y0 + 0.95, 0.0, 1.0, 5.2, "back"),
         R("chair", 7.0, -2.0, 160.0)]
    for x, y, sc in ((-18.0, -26.0, 1.3), (19.0, -30.0, 1.5), (-32.0, -40.0, 1.7), (30.0, -24.0, 1.3)):
        L.append(R("tree", x, y, x * 13 % 360, sc))
    return L, {"chair1": (7.0, -2.0, 160.0, 1.8), "bed_edge": (-4.2, -4.6, 90.0, 1.5)}


def cafe():
    D = CAFE; Y0, Y1 = D["Y0"], D["Y1"]
    L = []
    seats = {}
    n = 0
    for x in (-22.0, -7.0, 8.0, 23.0):
        L.append(R("table", x, -5.5))
        for dx in (-1.8, 1.8):
            n += 1
            L.append(R("chair", x + dx, -8.1, 0.0)); seats["chair%d" % n] = (x + dx, -8.0, 0.0, 1.8)
            n += 1
            L.append(R("chair", x + dx, -2.9, 180.0)); seats["chair%d" % n] = (x + dx, -3.0, 180.0, 1.8)
    for x in (-24.0, -8.0, 8.0, 24.0):
        L.append(R("window", x, Y0 + 0.6, 0.0, 1.0, 3.5, "back"))
    L += [R("clock", 0.0, Y0 + 0.6, 0.0, 1.0, 7.0, "back"), R("noticeboard", -14.0, Y1 - 0.2, 180.0, 1.0, 3.5, "front"), R("noticeboard", 14.0, Y1 - 0.2, 180.0, 1.0, 3.5, "front"),
          R("bin", -28.0, -10.5), R("bin", 28.0, -10.5), R("lamp", -28.5, 8.0), R("lamp", 28.5, 8.0)]
    return L, seats


def dining():
    D = ROOM; Y0 = D["Y0"]
    L = [R("door_wall", 0.0, Y0 + 0.5, wall="back"), R("table", 0.0, -3.0), R("window", D["X1"] - 0.6, -4.0, 90.0, 1.0, 3.0, "right"),
         R("window", D["X1"] - 0.6, 3.5, 90.0, 1.0, 3.0, "right"), R("painting", -10.25, Y0 + 0.95, 0.0, 1.0, 5.0, "back"), R("bookshelf", 10.25, Y0 + 1.5, wall="back"),
         R("floor_lamp", -12.0, -9.5)]
    seats = {}
    for i, (x, y, yaw) in enumerate(((-2.2, -5.4, 0.0), (2.2, -5.4, 0.0), (-2.2, -0.6, 180.0), (2.2, -0.6, 180.0))):
        L.append(R("chair", x, y, yaw)); seats["chair%d" % (i + 1)] = (x, y + (0.1 if yaw == 0 else -0.1), yaw, 1.8)
    L.append(R("chair", 4.5, -3.0, 90.0)); seats["chair5"] = (4.6, -3.0, 90.0, 1.8)
    for x, y, sc in ((-18.0, -26.0, 1.3), (19.0, -30.0, 1.5), (-32.0, -40.0, 1.7), (34.0, -24.0, 1.3)):
        L.append(R("tree", x, y, x * 13 % 360, sc))
    return L, seats


def white():
    return [], {}


HERO_CX = -6.5     # the hall door the stories use (hinge x = HERO_CX + 2.31)


def hall_segments():
    """back wall = 8 segments of 13 studs: lockers, door, lockers, door ... -> [(cx, kind)]"""
    return [(-45.5 + 13.0 * i, "lockers" if i % 2 == 0 else "door") for i in range(8)]


def hall():
    Y0, Y1 = HALL["Y0"], HALL["Y1"]
    L = []
    for cx, kind in hall_segments():
        if kind == "door":
            L.append(R("door_wall", cx, Y0 - 0.35 + 0.2, wall="back"))
            if cx != HERO_CX:                                      # the hero door has no leaf here: the beat hangs it (opens, closes)
                L.append(R("door_leaf", cx + 2.31, Y0 - 0.35 + 0.2, wall="back"))
        else:
            for k in range(8):
                L.append(R("locker", cx - 5.6 + k * 1.6, Y0 + 0.7, wall="back"))
    for x in (-39.0, 39.0):
        L.append(R("noticeboard", x, Y1 - 0.2, 180.0, 1.0, 3.2, "front"))
    for x in (-13.0, 13.0):
        L.append(R("clock", x, Y1 - 0.2, 180.0, 1.0, 6.4, "front"))
    for x in (-26.0, 0.0, 26.0):
        L.append(R("window", x, Y1 - 0.2, 180.0, 1.0, 3.0, "front"))
    return L, {}


# ceremony hall + courthouse (story "The Block List") --------------------------------------------------------------------
WEDDING = dict(X0=-17.0, X1=17.0, Y0=-15.0, Y1=11.0, H=14.0)
ROWS_Y = (-8.0, -5.2, -2.4, 0.4, 3.2)
CHAIR_X = (6.0, 8.1, 10.2, 12.3, -6.0, -8.1, -10.2, -12.3)         # two blocks either side of a wide aisle (x = +6 is the left block, screen-left)


def _ceremony(kind):
    D = WEDDING; Y0 = D["Y0"]
    L = [R("window", D["X1"] - 0.6, -3.0, 90.0, 1.0, 4.2, "right"), R("window", D["X1"] - 0.6, 5.0, 90.0, 1.0, 4.2, "right"),
         R("window", D["X0"] + 0.6, -3.0, -90.0, 1.0, 4.2, "left"), R("window", D["X0"] + 0.6, 5.0, -90.0, 1.0, 4.2, "left"),
         R("town_lamp", -14.0, -12.5), R("town_lamp", 14.5, -12.5)]
    seats = {}
    if kind == "wedding":
        L += [R("door_wall", 10.5, Y0 + 0.5, wall="back"), R("flower_arch", 0.0, Y0 + 1.6, 0.0, 1.2), R("runner", 0.0, -1.0),
              R("town_endtable", -6.5, Y0 + 2.0), R("town_vase", -6.5, Y0 + 2.0, 0.0, 1.6, 1.702), R("town_endtable", 6.5, Y0 + 2.0), R("town_vase", 6.5, Y0 + 2.0, 0.0, 1.6, 1.702)]
    else:
        L += [R("stage", 0.0, Y0 + 4.2), R("painting", -9.0, Y0 + 0.95, 0.0, 1.0, 7.0, "back"), R("painting", 9.0, Y0 + 0.95, 0.0, 1.0, 7.0, "back")]
    n = 0
    for iy, y in enumerate(ROWS_Y if kind == "wedding" else ROWS_Y[1:]):
        for x in CHAIR_X:
            if kind == "wedding" and iy == 0 and x == 6.0:
                L.append(R("town_lounge", x, y, 180.0, 1.0)); seats["reserved"] = (x, y - 0.05, 180.0, 1.99)         # the father's chair: a different seat
                continue
            n += 1
            L.append(R("wedding_chair", x, y, 180.0)); seats["chair%d" % n] = (x, y - 0.1, 180.0, 1.8)
    return L, seats


def wedding():
    return _ceremony("wedding")


def grad():
    return _ceremony("grad")


COURT_Y = -20.0


def court():
    """plaza in front of the courthouse steps (stage y -6..6), lamps, benches, bins, trees"""
    rng = random.Random(9)
    L = [R("courthouse", 0.0, COURT_Y)]
    for x in (-18.0, 18.0, -34.0, 34.0):
        L.append(R("town_streetlamp", x, -9.0))
    for x in (-24.0, 24.0):
        L.append(R("town_bench", x, -9.0, 0.0)); L.append(R("town_bin", x + 4.2, -9.0))
    for x in (-40.0, 40.0, -56.0, 58.0):
        L.append(R("tree", x, -14.0 + rng.uniform(-2, 2), rng.uniform(0, 360), rng.uniform(1.2, 1.6)))
    for i in range(10):
        x = -44 + i * 10.0
        if abs(x) > 18:
            L.append(R("bush", x, -33.0, rng.uniform(-15, 15), rng.uniform(1.0, 1.4)))
    L += _trees(rng, 18, 70, 110, 150, clear=(40, -40, 40))
    return L, {}


# office + hospital ward (story "The Breathing Subscription") -------------------------------------------------------------
OFFICE = dict(X0=-20.0, X1=20.0, Y0=-12.0, Y1=9.0, H=11.0)
HOSP = dict(X0=-17.0, X1=17.0, Y0=-11.0, Y1=9.0, H=10.0)


def office():
    D = OFFICE; Y0 = D["Y0"]
    L = [R("window", -13.0, Y0 + 0.6, 0.0, 1.0, 4.0, "back"), R("window", 13.0, Y0 + 0.6, 0.0, 1.0, 4.0, "back"), R("noticeboard", 0.0, Y0 + 0.6, 0.0, 1.0, 5.2, "back"),
         R("town_clock", 6.5, Y0 + 0.6, 0.0, 1.5, 7.6, "back"), R("rug", 0.0, -3.0, 0.0, 2.0),
         R("bookshelf", -18.0, -6.0, 90.0, 1.0, 0.0, "left"), R("window", D["X1"] - 0.6, -2.0, 90.0, 1.0, 4.0, "right"), R("town_lamp", 17.0, -9.5), R("town_lamp", -17.0, -9.5)]
    seats = {}
    for n, x in enumerate((-10.0, 0.0, 10.0), 1):
        L += [R("town_desk", x, -7.2, 180.0, 1.6), R("laptop", x, -7.2, 0.0, 1.0, 4.2), R("town_chair", x, -9.6, 0.0)]
        seats["chair%d" % n] = (x, -9.5, 0.0, 1.8)
    L += [R("bin", 15.0, -9.0), R("bush", -15.5, -9.5, 0.0, 0.7)]
    return L, seats


def hospital():
    D = HOSP; Y0 = D["Y0"]
    L = [R("window", -11.0, Y0 + 0.6, 0.0, 1.0, 4.4, "back"), R("window", 11.0, Y0 + 0.6, 0.0, 1.0, 4.4, "back"), R("town_clock", 0.0, Y0 + 0.6, 0.0, 1.5, 7.4, "back"),
         R("hosp_bed", -9.5, -7.9), R("hosp_bed", 9.5, -7.9), R("iv_stand", -14.2, -5.0), R("iv_stand", 14.2, -5.0),
         R("monitor", -14.8, -9.6, 25.0), R("monitor", 14.8, -9.6, -25.0), R("nightstand", -1.4, -9.6, 0.0, 1.0, 0.0, None), R("nightstand", 1.4, -9.6, 0.0, 1.0, 0.0, None),
         R("rug", 0.0, -2.0, 0.0, 2.0), R("window", D["X1"] - 0.6, -2.0, 90.0, 1.0, 4.4, "right"), R("window", D["X0"] + 0.6, -2.0, -90.0, 1.0, 4.4, "left")]
    return L, {"bedA_edge": (-9.0, -5.5, 0.0, 1.85), "bedB_edge": (9.0, -5.5, 0.0, 1.85)}


SETS = {"own_park": park, "own_street": street, "own_room": room, "own_hall": hall, "own_bedroom": bedroom, "own_cafe": cafe, "own_white": white, "own_dining": dining, "own_wedding": wedding, "own_grad": grad, "own_court": court, "own_office": office, "own_hospital": hospital}


def seats(set_name):
    return SETS[set_name]()[1] if set_name in SETS else {}


def solids(set_name):
    """-> {name: (x0, y0, x1, y1, z_top)} collision boxes, in the same form as propinfo.SURFACES"""
    out = {}
    if set_name not in SETS:
        return out
    for i, (m, x, y, yaw, sc, z, wall) in enumerate(SETS[set_name]()[0]):
        if m in SOLID and z == 0:
            hx, hy, top = SOLID[m]
            out["%s%d" % (m, i)] = (x - hx * sc, y - hy * sc, x + hx * sc, y + hy * sc, (top if top else SIZE[m][2]) * sc)
    return out
