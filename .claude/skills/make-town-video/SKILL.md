---
name: make-town-video
description: Make a finished vertical "In this town..." Roblox-style story Short from an idea or a script, start to finish (script, characters, staging, voice, checks, render). Use when the user says "make a video", gives an "in this town / in this world" idea, pastes a script, or says "render it". Talks to the user like a beginner and does all the commands for them.
---

# Make a town story video

For a romance reel or a story like One Favor, Crooked Tie or Retake, use [make-town-romance](../make-town-romance/SKILL.md) for the script and its approval step. Resume production with the agreed script. Skip the generic town-rule opener, pitch count and runtime defaults for that mode.

The user talks; you do the work. Keep them posted in short, friendly lines ("Writing the script...", "Now drawing
the video, this part takes a while"). Never show them JSON or code unless they ask.

## Work from the engine folder, and the rules learned the hard way

Run from the Town Story Studio folder containing make_video.py. Read its `CLAUDE.md` "Hard rules" before staging. Short version:
- `python make_video.py check <name>` must print `0 problem(s)`: it catches people not facing each other (FACE), a named
  object/place/seat that is never framed (NOUN/PICTURE), staring at the lens (STARE), walking away from camera (BACK).
  A waiver (`"not_shown": {"word": "why"}`) is for idioms only and is printed to the user.
- Camera `az` is relative to the subject's facing unless `world_az: true`; use `world_az` for lens-square shots.
- Doors/curtains must sit ON a real wall. In our own sets the hero door is part of the set (see "Our own look" below); only the old sets
  (north_pole, maze, ...) need hand-placed doors. Never leave a door or curtain floating mid-room. +x is screen-LEFT.
- Floating text: beat `"signs"` (`over` an actor follows him; `name` lets a shot frame `prop:<name>`; `sfx: false` = silent).
  Keep panels small (size ~0.7) and put the tag in every shot's framing targets.
- Speed: `python make_video.py final <name> [--segs 4,5] --music-db 12`: 8 samples, 3 jobs, GPU grade + captions + NVENC in
  one pass, only the listed beats re-render. Never raise `--jobs` above 3 (slower on the 8 GB card).
- Nothing may clip or overlap: `check` prints `CLIP:` for bodies in props/furniture and props on set decor; a laptop goes on `dining_table` in `dining_room_desk` (mapped to own_dining); sitters start on their chair; never stand someone inside a desk/bed. See CLAUDE.md "nothing may clip".
- ALWAYS look at frames of the changed beats before sending (ffmpeg contact strips); a clean `check` is not enough.

## Our own look (default, 2026-12-12): read `bounce/OWN_LOOK.md` before staging

Everything around the characters is our own low-poly models and sets now (park, street, living room, dining room, bedroom, school
hall, cafeteria, white room). You keep writing the old names in plan.json (`"set": "park"`, `"on": "bench5"`, item `"pizza_slice"`,
prop `"door_leaf"`): `bounce/tools/own_look.py` maps them when the beat is built. Rules that come with it:
- People standing or sitting are perfectly still (never add sway, never turn `anim.STILL` off).
- Seats are real objects: `bench1-3` (park), `chair1-5` (dining; 1-2 face the lens), `chair1-16` (cafeteria), `sofa_l/m/r`, `chair1`/`bed_edge` (bedroom), `throne`. Exact table: OWN_LOOK.md. Anything else: make it.
- The hero door of a set has no leaf: every beat shows it closed, and a beat that opens it uses
  `own_look.leaf("<own set>", "wN")` in `props` plus the reach/push poses (recipe in OWN_LOOK.md). Never put a door in the middle of a room.
- A prop named with a word of the line (`"door"`, `"bench"`) makes the engine override your shots: pick another name.
- **A line names something we have no model for** (a bell tower, a bus, a sandwich...)? Do not use a box or the old bloxy prop:
  make the model (OWN_LOOK.md "Adding a model or a set": a few lines in `assets3d/make_samples.py`, one command, look at the sheet),
  then use it as `own_<name>`. Tell the user which new model you made. Same for a place with no set.
- `"side": true` on a shot waives the BACK check: use it only for walking-by / seen-from-behind shots and say so in your report.
- `check` cannot see a hedge or lamp post in front of the lens: ALWAYS look at the preview contact sheets (one frame per beat).
- Final renders need the GPU (NVENC), max 3 Blender jobs; a segment can crash the driver: re-run it with `--segs N`.
- The default score is synthesized locally. Use music you can publish. Keep voice credentials in the local keys.env file.

## 0. Ready?

If `settings.json` is missing or a command says something isn't installed, use the `setup` skill first.

## 1. The story

- **They pasted a script:** use it word for word. Only change it if they ask. If a line names something the engine
  can't show (see step 3), tell them which line and suggest a small rewording.
- **They gave an idea:** write the script with the `town-story-scripts` skill. Show them the script (just the text,
  plus the title) and ask "Want me to make this, or change anything?" Wait for a yes.
- **They have nothing:** use `town-story-scripts` to pitch 3 ideas and let them pick.
- **Length:** for a first video suggest 45-60 seconds (renders faster). Default otherwise ~90 s.
- Pick a short folder name: lowercase, underscores (`nose_grows`).

## 2. Start it

```
python make_video.py new <name> --text "<the whole script>"
python make_video.py cast
```

That makes `bounce/clips/<name>/` with `script.txt` and a starter `plan.json` (one beat per sentence).
Look at `assets/cast_lineup.jpg` to choose who plays whom. Ask the user only if they care ("Want to pick the
characters, or should I?"). Need someone who doesn't exist (a coach, a robot kid)? Use the `new-character` skill.

## 3. Stage it: write plan.json

Before the first video in a session, read:
1. `bounce/STORY_PIPELINE.md` (all rules: hooks, sets, props, verbs, checks): the whole file.
2. The docstring at the top of `bounce/tools/plan_story.py` (the plan.json format and every verb).
3. `examples/demo/plan.json` (a small working example).

Then fill in every beat:
- `"cast"`: role -> character name (`{"leo": "red", "mia": "mia"}`).
- Each beat: `"set"` (the place the line names: park, playground, school_front, school_hall, cafeteria, bedroom, driveway,
  dining_room, doctor_office, baseplate (= white room); they render as our own sets, see above; north_pole/maze/bus keep the old look), `"place"` (where everyone stands:
  `[x, y, yaw]`, yaw 0 faces the camera), `"do"` (actions on words: `"at": "w3"` = the 4th word of that beat).
- **Beat 1 is the hook:** the rule happening with big motion from the first frame (run, fall, crash, crowd...).
- Every object, place and action a line names must be on screen (props, `hold`, verbs). See STORY_PIPELINE.
- Shots are automatic. Add `"shots"` only to fix a problem. Sizes are `wide`, `medium`, `close`, `xclose`.
- Busy places get extras automatically; `"life": [walkers, groups]` changes it (`[0, 0]` = nobody).
- If no set fits a place in the script, you can build one (STORY_PIPELINE "Making and keeping new sets"), or pick
  the closest set. Tell the user which.

## 4. Voice

```
python make_video.py voice <name> --target <seconds>
```

Uses the voice in settings.json (free Microsoft voice by default; falls back to free Kokoro if that fails).
`--target` is the length they wanted. If the user recorded their own voice, put it at
`bounce/clips/<name>/audio/vo_raw.mp3` first; it always wins. `--redo` makes a fresh voice after a script change.

## 5. Check and fix (repeat until 0 problems)

```
python make_video.py check <name>
```

Fix **every** problem it lists in plan.json, then run it again. What the tags mean and how to fix each is in
STORY_PIPELINE section 5 (PICTURE, BACK, BLOCK, INSIDE, EDGE, TINY, CLIP, HOOK). Typical fixes: turn people to face
the camera, move them apart, give a shot a different `az` or size, fewer extras (`life`).

## 6. Preview and look

Tell the user: "Making a quick preview so I can check how it looks (a minute or two)."

```
python make_video.py preview <name>
```

Then **look at the contact sheets yourself**: `bounce/clips/<name>/sheet_01.jpg`, `sheet_02.jpg`, ... (one row = a
few seconds). Check: the right place for each line, faces visible, nobody tiny or cut off, no camera inside a wall,
the hook moves. Fix what's wrong in plan.json, then check + preview again. One or two rounds is normal.

You can offer the preview to the user too: `bounce/clips/<name>/out.mp4` (small, quick quality).

## 7. Final

Tell the user: "Now drawing the full-quality video. This is the slow part: roughly 5-30 minutes depending on the
length and your computer. I'll tell you when it's done."

```
python make_video.py final <name>
```

Run it in the background if you can. If the computer struggles, set `"render_jobs": 1` in settings.json.

## 8. Done!

- Tell them the file: `bounce/clips/<name>/out.mp4` (1080x1920, ready for YouTube Shorts / TikTok). Open the
  folder for them if you can.
- Check the exported audio as well as the pictures when possible. Say what was verified.
- To remix or change captions from the final frames, run python make_video.py post <name> --final. For changed pictures run check and render again.

## Town Story Studio v1

Use the town-story-director review before and after the render. Start with examples/miss_me_most/plan.json for a worked 22-beat plan. Choose elm_cypress for the warm kitchen or elm_linden for the bunk room. Use look.weather shower on town_high_street with the cast at y = -18.62 or mist on maze_hall at y = 1. Match the example's look.haze separately. Keep faces clear and put backlight on the far side of the cast. Check the handoff and first 12 frames before delivery. Use two jobs on a shared 8 GB GPU and one if the computer struggles.
