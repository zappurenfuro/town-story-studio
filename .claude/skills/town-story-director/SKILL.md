---
name: town-story-director
description: Director's checklist for the Roblox "In this town" story engine (TownStoryEngine). Use BEFORE staging a plan.json and AFTER every render, to catch what the per-shot checks cannot: dead air, repeated shots or scenes in a row, people re-sitting at every cut, items that are named but never handled, tiny actors in wide shots, stories that do not make sense.
---

# Town story director

Run `python make_video.py check <clip>` (it includes bounce/tools/story_lint.py), then look at frames. A clean check is the floor, not the goal.

## 1. Retention (the script, before staging)
- No silence over 1.4 s. Fill a "montage" with a narrated line instead of a mute beat. Waive one beat with `"silence_ok": "why"`.
- Open loop in 3 s, one idea, close it last. A new picture about every 2 s.
- Never the same shot (subject + size + angle) twice in a row. Never more than 6 beats in one set in a row: cut to another place or a cutaway. A scene may come back later.
- Every shot cut must change something the eye can read: subject, size of at least one step, or angle of 30 degrees or more. Two wides in a row at a small angle change look identical.

## 2. Handling objects (every noun a line says)
- Brought / handed / grabbed / ate / pressed: the beat needs hold, give, eat, carry or a press action at that word, and a shot where the item is big enough to read.
- Hands-on contact: the item must be in the hand in the shot where the line says so, not on the table.
- A prop that appears must have a reason: where it came from, who owns it, where it goes. Two different people never share the same prop instance (use the plain variant).

## 3. Positioning and stillness
- People who sit stay seated across cuts: `"seated": true` on the sit of every later beat of the same scene. People are perfectly still (`anim.STILL`, our own look): never add sway. The set, props and held items are our own models (`bounce/OWN_LOOK.md`): if a noun has no model, make one, never a box.
- Nothing floats, clips or overlaps (CLIP). Seated actors do not walk through the table. Items sit on a surface, not inside it.
- Faces: both people in a conversation are visible. No back-of-head close-ups. No staring at the lens.

## 4. Common sense and story
- Who knows what, when. Cause then effect in the order the line says it. A character cannot be in two places.
- The place is the place the line names. Time of day, season, light look match the line.
- The ending pays off the hook; the last line is a callback, not a moral.
- Kid-safe, original names.

## 5. Look
- Use `"polish": "soft_outline"` in plan.json (or `--polish`). It adds soft light, trim, table skirt and outlines. Not on `trion` for extra lights (skipped automatically).
- Wide shots with tiny actors under a tall ceiling waste the frame: frame the actors at about a third of the height or cut closer.

## 6. After the render
Contact sheet, one frame per 3 s at about 200 px wide. Check against sections 1-5. Say what you could not check (the voice, how it sounds).
