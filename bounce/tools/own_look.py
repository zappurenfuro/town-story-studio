"""The engine's own look (2026-12-12): our own low-poly sets and models replace the old procedural ones.
plan_story.build_beat calls apply(beat) once per beat, so plan.json keeps the OLD names ("park", "bench5", "pizza_slice",
"door_leaf" ...) and still renders in the new look. Opt out for an old story with  "look_pack": "classic"  in plan.json.

What it maps: set -> own_* set, held items and props -> own_* models, seats -> our seat names, sitters start standing beside
their seat, runs that came in from the far wall start at the near edge of the walkway, the hero door gets a real leaf
(closed in every beat of a set that has a door, open with own_look.leaf(set, opens_at)), the old floating "door" is renamed
(a prop named like a word of the line makes the engine cut away from the shots you wrote)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "core")]
import propinfo  # noqa: E402

SETMAP = {"park": "own_park", "playground": "own_park", "driveway": "own_street", "school_front": "own_street", "school_hall": "own_hall",
          "bedroom": "own_bedroom", "dining_room": "own_dining", "dining_room_desk": "own_dining", "doctor_office": "own_room",
          "cafeteria": "own_cafe", "baseplate": "own_white", "living_room": "own_room",
          "courthouse": "own_court", "wedding_hall": "own_wedding", "graduation": "own_grad", "office": "own_office", "hospital": "own_hospital", "hospital_room": "own_hospital"}
ITEMS = {"pizza_slice": "own_pizza_slice", "marker": "own_marker", "ticket": "own_ticket", "tray": "own_tray", "mailbag": "own_mailbag", "bread": "own_bread",
         "mug": "own_mug", "cookie": "own_cookie", "cake": "own_cake", "teddy": "own_teddy", "sneakers": "own_sneakers", "pool_noodle": "own_rope"}
PROPS = {"bike": "own_bike", "laptop": "own_laptop", "clock_tower": "own_bell_tower", "ticket": "own_ticket", "sneakers": "own_sneakers", "night_light": "own_night_light",
         "bread": "own_bread", "pizza_slice": "own_pizza_slice", "cake": "own_cake", "teddy": "own_teddy"}
SCALE = {"own_sneakers": 0.6, "own_ticket": 0.8, "own_cake": 1.15}              # old props were drawn at other sizes
DROP = {"park_bench"}                                                            # our park has its own benches
SEATS = {"own_park": {"bench1": "bench1", "bench2": "bench2", "bench3": "bench3", "bench4": "bench2", "bench5": "bench2", "bench6": "bench1"},
         "own_dining": {"chair1": "chair1", "chair2": "chair2", "chair3": "chair3", "chair4": "chair2", "chair5": "chair1"},
         "own_cafe": {"chair1": "chair1", "chair2": "chair2", "chair3": "chair3", "chair4": "chair4"}}
HERO = {"own_hall": (-4.19, -5.65), "own_room": (2.31, -10.5), "own_bedroom": (2.31, -10.5), "own_dining": (2.31, -10.5), "own_wedding": (12.81, -14.5)}      # hero door hinge (x, y)
YSTART = {"own_hall": -4.3, "own_street": -3.3, "own_park": -4.3}                 # near edge of the walkway


def leaf(set_, opens=None, name="leaf"):
    """the hero door leaf of `set_`: closed, or swinging open from word "wN" / seconds `opens` (a prop with a path)"""
    hx, hy = HERO[set_]
    p = dict(prop="own_door_leaf", name=name, pos=[hx, hy, 0], yaw=0, scale=1.0)
    if opens is not None:
        f = (lambda dt: "%s+%s" % (opens, dt)) if isinstance(opens, str) else (lambda dt: opens + dt)
        p["path"] = [[0, hx, hy, 0], [opens, hx, hy, 0], [f(0.35), hx, hy, 20], [f(1.1), hx, hy, 85]]
    return p


def apply(b, plan=None):
    """map one beat dict in place (once)"""
    if b.get("_own") or (plan or {}).get("look_pack") == "classic":
        return b
    b["_own"] = True
    s0 = b.get("set", "baseplate")
    s = b["set"] = SETMAP.get(s0, s0)
    if b.get("look") in ("room", "hall"):
        b.pop("look")
    place, do = b.get("place") or {}, b.get("do") or []
    for d in do:
        if d.get("item") in ITEMS:
            d["item"] = ITEMS[d["item"]]
    old = {n: list(v) for n, v in place.items()}
    for d in do:                                         # sitters start standing beside the seat; the others keep their place relative to it
        if d.get("do") == "sit" and d.get("on") in SEATS.get(s, {}):
            d["on"] = SEATS[s][d["on"]]
        if d.get("do") == "sit" and d.get("on") not in (None, "floor") and d.get("who") in place and not d.get("seated") and (d["on"] in propinfo.SEATS.get(s, {}) or d["on"] == "throne"):
            st = propinfo.seat(s, d["on"], b.get("props", []))
            sx, sy = st["x"], st["y"]
            dx = sx - old[d["who"]][0]
            place[d["who"]] = [sx + (3.6 if s == "own_park" else 2.6), sy + 0.3, 0]
            for n in place:
                if n != d["who"] and n in old:
                    place[n] = [old[n][0] + dx] + list(old[n][1:])
    if s in YSTART:                                      # old runs came in from y -9 (the far wall)
        short = set()
        for n, v in place.items():
            if len(v) >= 2 and v[1] <= -8.5:
                place[n] = [v[0], YSTART[s]] + list(v[2:]); short.add(n)
        for d in do:
            if d.get("do") == "turn" and d.get("who") in short and d.get("at") == 1.0:
                d["at"] = 0.7                            # the run is shorter now: turn toward the partner sooner
    props, renamed = [], {}
    for p in b.get("props", []):
        n = p.get("prop")
        if n in DROP or (n == "night_light" and s == "own_bedroom"):
            continue
        if n == "door_leaf" and s in HERO:
            renamed[p.get("name", "door")] = "leaf"
            props.append(leaf(s))
            continue
        if n in PROPS:
            p = dict(p, prop=PROPS[n], scale=p.get("scale", 1.0) * SCALE.get(PROPS[n], 1.0))
            if PROPS[n] == "own_sneakers" and p.get("pos"):
                p["pos"] = [p["pos"][0], p["pos"][1] - 1.2, p["pos"][2]]
            if PROPS[n] == "own_laptop":
                p["yaw"] = 180                           # screen toward the person sitting behind the table
        props.append(p)
    if s in HERO and not any(str(p.get("name", "")).startswith("leaf") for p in props):
        props.append(leaf(s, name="leaf_c"))             # a doorway never stands empty
    if props or "props" in b:
        b["props"] = props
    if renamed:                                          # shots that named the old door prop
        for sh in b.get("shots") or []:
            if isinstance(sh.get("on"), list):
                sh["on"] = [("prop:" + renamed[x[5:]]) if isinstance(x, str) and x.startswith("prop:") and x[5:] in renamed else x for x in sh["on"]]
            elif isinstance(sh.get("on"), str) and sh["on"].startswith("prop:") and sh["on"][5:] in renamed:
                sh["on"] = "prop:" + renamed[sh["on"][5:]]
        if b.get("keyprop"):
            b["keyprop"] = [("prop:" + renamed[x[5:]]) if isinstance(x, str) and x.startswith("prop:") and x[5:] in renamed else x for x in b["keyprop"]]
    return b
