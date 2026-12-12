# Miss Me Most

Open the [story plan](plan.json), [narration](script.txt) and [phrase captions](Miss%20Me%20Most.srt). The engine burns in word captions. The SRT is for a separate edit.

Run these commands in TownStoryEngine. First run python scripts/prepare_example.py. The finished example includes the narration in the mix. Supply your own voice for a new render as described in the project README. Realign and check your take before running the following commands.

```powershell
python make_video.py check miss_me_most
python make_video.py final miss_me_most --jobs 2 --music-db 17
python scripts/miss_me_delivery.py
```

For an existing render, change the grade, gold words or caption placement in [finishing.json](finishing.json) and [accents.json](accents.json), then use the following commands to keep the Blender frames.

```powershell
python make_video.py post miss_me_most --final --music-db 17
python scripts/miss_me_delivery.py
```

To change one shot, edit the matching beat of plan.json, run the check and use `--segs 7` with the final command to replace just the street shot. The other segments must be present. Regenerating the plan from [the staging script](../../scripts/miss_me_most_stage.py) replaces direct edits to plan.json.

| Beat numbers | Where to edit |
| --- | --- |
| 0–4 | Leo lands in the Cypress kitchen. The test paper establishes the last joke. Mia is last seen at the Linden bunks. |
| 5–9 | Leo tries the pepper at school and outside the shops. The short jump in the kitchen gives him the clue. |
| 10–12 | His mother holds him so his sneeze can take him to Mia. |
| 13–19 | The maze includes the handoff of the pepper mill on beat 16 and the cut back to the kitchen on beat 18. |
| 20–21 | The classroom returns and the teacher holds out the test paper. |

The kitchen and bunks are built from the town through [elm_rooms.py](../../bounce/render/elm_rooms.py) and [Elm_stage.blend](../../assets3d/Elm_stage.blend). The [lighting and rain](../../bounce/render/elm_weather.py) are specific to the street and maze coordinates. The two look.weather options are shower for town_high_street and mist for maze_hall. Haze strength is separate in look.haze. The [action module](../../bounce/tools/elm_actions.py) handles the landing, tiny jump, pepper handoff and sneeze.

[The score](../../scripts/miss_me_score.py) includes mallets, bass, taps, rain texture and timed breaths. [The dialogue edit](../../scripts/miss_me_lines.py) backs up your aligned take as audio/narration_original.wav and applies local pitch changes to two lines. The voice and sound cues follow [timings.json](timings.json). Changing the spoken text requires retiming.


