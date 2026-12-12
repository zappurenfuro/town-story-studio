# Our own look (2026-12-12): sets, models, still people

The user rejected the old procedural "bloxy" sets, props and interactions (floating doors, benches with nothing under them,
people shaking while standing still). The characters (R6 avatars + clothing) stay. Everything around them is our own
low-poly models and sets, flat colours with a one-segment chamfer. **This is the default for every video.**

## You change nothing in plan.json

`bounce/tools/own_look.py` runs at the start of every beat (plan_story.build_beat) and maps the OLD names:

| plan.json says | you get |
|---|---|
| set `park`, `playground` | `own_park` |
| `driveway`, `school_front` | `own_street` |
| `school_hall` | `own_hall` |
| `bedroom` | `own_bedroom` |
| `dining_room`, `dining_room_desk` | `own_dining` |
| `doctor_office`, `living_room` | `own_room` |
| `cafeteria` | `own_cafe` |
| `baseplate` | `own_white` (a plain white room) |
| held item `pizza_slice marker ticket tray mailbag bread mug cookie cake teddy sneakers pool_noodle` | our `own_*` model in the hand |
| prop `bike laptop clock_tower ticket sneakers night_light bread pizza_slice cake teddy` | our `own_*` model |
| prop `door_leaf` | the set's hero door leaf (see below) |
| seats `bench1..6`, `chair1..5` | the seats our sets really have |
| `phone`, `camera`, `selfie`, `photo` | unchanged (not remade yet) |

You can also write the own names directly (`"set": "own_hall"`, `"item": "own_mug"`, `"prop": "own_bell_tower"`).
A story that must keep the old look: `"look_pack": "classic"` in plan.json. Sets/props with no own version (north_pole, maze,
swing_set, school bus ...) still render the old way.

## Our sets (`bounce/render/setlib/own_*.py`, layouts in `bounce/core/ownsets.py`, shell in `render/ownroom.py`)

| set | what is in it | seats | notes |
|---|---|---|---|
| `own_park` | path, 3 benches (x -12, 8, 28 at y -6), lamps, bins, hedges, picket fence far back, trees, house skyline | `bench1 bench2 bench3` (x -12, 8, 28) | camera lanes kept clear; sitters face the camera |
| `own_street` | sidewalk (stage), road, parked cars, lamps, hydrants, bins, houses both sides | none | stage y -3.5..5.5 |
| `own_room` | living room: sofa, rug, coffee table, bookshelf, floor lamp, windows, paintings, door | `sofa_l sofa_m sofa_r` | garden + trees behind the door |
| `own_dining` | room shell + dining table with chairs | `chair1 chair2` (behind the table, face the camera), `chair3 chair4` (camera side, back to the lens), `chair5` (end), surface `dining_table` (top z 2.65) | old `chair4` is mapped to `chair2` |
| `own_bedroom` | bed (top z 2.6, pillow end x -10.6), nightstand, night light, wardrobe, rug, window, door | `chair1`, `bed_edge` | lie: `{"do":"lie","x":-7.8,"y":-7.9,"z":2.6}` |
| `own_hall` | school hallway 104 studs long: lockers + classroom doors on the back wall, clocks, windows, notice boards | none | hero door hinge (-4.19, -5.65) |
| `own_cafe` | 4 long tables with chairs both sides, windows + clock | `chair1..16` (even numbers face the camera side) | |
| `own_white` | an empty white room | none | for "a tiny white room" beats; signs float in it |

Indoor sets are cutaways: the wall between the camera and the room hides itself, the floor runs out toward the camera.
So the camera can stand where the front wall would be. A camera BEHIND the back wall sees the sky colour, not the room.

## Interactions that work (all proven on test clips)

- **Sit:** `{"do":"sit","on":"bench2"}` (or `chair2`, `sofa_m`, `throne` = an `own_throne` prop in the beat). Sitters are placed
  beside the seat, walk in and sit. People who sat in the previous beat get `"seated": true` (no re-sit at the cut).
- **Standing/sitting is perfectly still** (`anim.STILL = True`): no idle sway, no breathing shake. Do not turn it off.
- **Hold:** `{"do":"hold","item":"pizza_slice"}` flat things rest ON TOP of the hand (pizza slice, tray, bread, cookie, cake,
  ticket); fist things are gripped (marker, mug, mailbag, teddy, rope, sneakers). `eat` bites a slice.
- **Open a door:** the hero door of a set with a door (`own_hall own_room own_bedroom own_dining`) has NO leaf in the set. Every
  beat gets a closed leaf automatically; to open it write in the beat's `props`:
  `own_look.leaf("own_hall", "w13")` (python) = `{"prop":"own_door_leaf","name":"leaf","pos":[hx,hy,0],"path":[...]}` and
  the character: walk to 1.95 studs in front of the door (hall: y -3.7, x = door x -2.5), then
  `pose {"rarm.swing": 69, "rarm.raise": 0}` (fingertip on the knob) at the "handle" word and `pose {"rarm.swing": 73}` at
  the push, then `pose neutral`. Hinge: room/bedroom/dining (2.31, -10.5); hall (-4.19, -5.65).

## Camera and check gotchas learned on the test beat

- A prop whose `name` is a word of the line (`"door"`, `"bench"`) makes the engine cut to its own shot and ignore yours. The
  door leaf is renamed `leaf` automatically; name your own props something else than words of the line.
- `"side": true` on a shot waives the BACK check (profile on purpose: walking by, a door seen from behind). It is a waiver:
  say so in your report.
- Running "in from the far wall" (y -9) is converted to a short dash from the near edge of the hall/street/park (y -4.3 / -3.3).
- Shots with a world az near 180 stand behind the back wall: the door leaf (a prop, not part of the wall group) then floats.
  Keep the camera inside (world az -40..40) for door beats.
- Blender can crash on a segment (access violation in the GPU driver): re-run that one segment with `--segs N`.
- `check` does not see set dressing in front of the lens (a hedge, a lamp post): look at the preview contact sheet.

## Adding a model or a set (you may need to: every story names something new)

1. A model: write a function in `assets3d/make_samples.py` with helpers from `assets3d/models.py` (`box cyl blob sector prism
   join`, palette `PAL`), units = studs, origin = floor middle, front = +y, held items: +y forward, +z up, a `grip` socket.
   Add it to a `sheet_*` function (export + library entry), then
   `blender -b --python assets3d/make_samples.py -- <assets3d dir> H` (letters A B C E F H pick sheets). It merges into
   `assets3d/own/library_own.json` and is a usable prop `own_<name>` at once. Budget: props 50-500 tris.
   Held items: add `("<name>", FLAT|FIST)` to the loop in `bounce/core/propinfo.py` (FLAT = on the hand, FIST = gripped) and
   test with `TEST=held ITEMS=a,b python bounce/run.py bounce/scenes/interact_test.py --out bounce/out/t_held`.
2. A set: a layout function in `bounce/core/ownsets.py` (rows `R(model, x, y, yaw, scale, z, wall)`, seats dict), registered in
   `SETS`; `bounce/render/setlib/own_<name>.py` (+ `.json` with use/look/stage); indoor sets call
   `ownroom.build_room(...)`. Test: `SET=own_<name> python bounce/run.py bounce/scenes/set_test.py --sheet-only --out ...`
   and read `bounce/out/set_check_own_<name>.txt` (it must say 0 floating).
3. Map the old name in `own_look.py` (SETMAP/ITEMS/PROPS) so old plans use it.
4. Look at the stills before you use it. Rebuild the graph/notes if the project asks.

## Added for "The Block List" (wedding / graduation / courthouse)

Sets (old names `courthouse`, `wedding_hall`, `graduation` map to them):
| set | what | seats / notes |
|---|---|---|
| `own_wedding` | hall, flower arch + runner at the back wall (y~-13), rows of white chairs (front row y=-8, blocks at x=+-6..12, aisle between), hero door back-left (hinge 12.81,-14.5, use `own_look.leaf("own_wedding","wN")`) | front-row chair at x=6 is a green armchair, seat `reserved`; others `chair1..n`. Stand actors at y~-11, x in [-5.5,3.5] (3/4 to the lens, +-38 yaw); the camera on the arch side (world az +-150) sees faces of people in the chairs, close/medium only |
| `own_grad` | same hall with a stage, curtains, paintings | stand in front of the stage at y~-4; the back of the hall is y>6 |
| `own_court` | courthouse (columns, steps) on a plaza, 4 street lamps, bench, bin | stage x in [-22,22], y in [-12,8] |

New models (`assets3d/make_samples.py` sheet J): `wedding_chair`, `flower_arch`, `runner`, `courthouse`, `stage`, and the held items `own_phone` (upright, screen toward the lens), `own_letter`, `own_photo` (explicit names; the classic `phone` hold is untouched). Held-item grips are FIST in `propinfo`.

Rules learned: two people stand 4.4 studs apart on the same y with `no_autoface: true` and yaw +-38 (autoface clamps to 60 and trips BACK); `hide`/`show` exactly on a shot cut makes a clean "he vanishes for Leo, not for everyone" (never `vanish`); a floating tag at ~0.6 size is readable, 0.3 is not; wide shots at bus stop/court leave empty ground: use `medium`; the `high` camera over the back wall shows a green band (outside plane).

## Known limits (say them in your report)

- `shot_check.SEAT_PROPS` (own_throne/bench/chair/bed): BLOCK/INSIDE/CLIP ignore these props for everybody, not only the sitter. Look at the frames.
- A prop that the line names but sits behind a person in the shot passes `check` (PICTURE) while hidden (true_lie "his shoes": the stranger is framed with the shoes at his feet).
- Real seat table of every set: `python -c "import sys; sys.path[:0]=['bounce/core']; import ownsets; [print(s, ownsets.seats(s)) for s in ownsets.SETS]"`.
- The `lie` action takes `{"x","y","z","yaw"}` (bed top z 2.6) or `{"on":"bed"}` (see plan_story.py docstring).
- Audio uses the generated bed unless the clip supplies its own audio/music.wav or audio/music.mp3.
