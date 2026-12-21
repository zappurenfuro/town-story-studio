# Town Story Studio

Make a vertical **“In This Town” animated short** in Blender. Stage a scene, time each action to a spoken word, and see the result before rendering the full reel. The project includes a connected town, smaller sets built for camera work, and skills for Claude Code and Codex.

[Download the current project ZIP](https://github.com/zappurenfuro/town-story-studio/archive/refs/heads/main.zip) · [First render](#get-the-first-shots-on-screen) · [Engine manual](ENGINE.md) · [Town guide](town/Town%20Library/Elm%20Park%20Households/Guide.md)

## Which version do I need?

**To write a romance or make a Blender reel**, start with this free project. It includes the romance shortcut, the furnished town and the Blender production workflow. You can also download the [Lantern cast](https://github.com/zappurenfuro/town-story-studio/releases/tag/lantern-v1.1.0) and [preview its expressions](https://github.com/zappurenfuro/town-story-studio/releases/download/lantern-v1.1.0/lantern-expressions.png).

**To film with the Roblox Studio cast**, [In This Town — Roblox Shorts Director on Agensi](https://www.agensi.io/skills/in-this-town-roblox-shorts-director) is the optional paid add-on. Version 1.3.1 includes 11 Studio looks, 24 expressions, 20 eye colors and a gallery for trying them on. Director also includes the Roll Call generator, action timing reports and editable Blender studies for Retake and Crooked Tie.

If you bought Director, follow the project link in its setup guide for the compatible Blender version. Install it in a separate private folder. Roblox Studio loads catalog items subject to availability and permissions.

## Story commands

Extract the current project and open the folder containing `make_video.py` in Codex or Claude Code. Keep the hidden `.agents` and `.claude` folders together. Both sets of shortcuts are included. The original [v1 download](https://github.com/zappurenfuro/town-story-studio/releases/tag/studio-v1.0.0) predates the romance shortcut.

**Try this in chat** — “Cook another romance reel. Show me the script first.”

You can start writing before installing Blender. Use plain English or type a shortcut in chat followed by your request.

| What you want | Codex | Claude Code | Example request |
| --- | --- | --- | --- |
| Set up the project | `$setup` | `/setup` | Check my computer and run the test video. |
| Pitch ideas | `$town-story-scripts` | `/town-story-scripts` | Give me three mysteries set at school. |
| Write a rom-com | `$make-town-romance` | `/make-town-romance` | My crush keeps missing the bus on purpose. Script first. |
| Design an actor | `$new-character` | `/new-character` | Make a new classmate in a green blazer. |
| Produce a reel | `$make-town-video` | `/make-town-video` | Use my approved script. Show a silent preview before narration. |
| Review a cut | `$town-story-director` | `/town-story-director` | Check whether the last joke works on mute. |

The [romance shortcut](.claude/skills/make-town-romance/SKILL.md) writes one original script by default. When you like it, say “Make this with the cast I picked.” It uses the same video workflow and includes a Blender thumbnail with the actual cast. You can ask for just the [cast sheet](assets/cast_lineup.jpg) or a rewrite at any point.

Setup prints the command list. To see it again without running setup, use `python setup_check.py --commands` in the project folder.

![Leo in the kitchen, a rain shower outside the shops, and the pepper handoff in the maze](docs/story.jpg)

In [Miss Me Most](examples/miss_me_most/plan.json), a sneeze sends Leo to whoever misses him most. His sister disappears, and every attempt to reach her puts him back in his mother's kitchen. The editable example covers 22 beats and 934 frames at 24 fps.

## Lantern character update

[Get the ten-character Blender gallery](https://github.com/zappurenfuro/town-story-studio/releases/tag/lantern-v1.1.0) · [Character names, expressions and rebuild commands](docs/Lantern.md)

![The Lantern cast](docs/lantern.png)

The first release brought the connected town, household interiors, weather and Miss Me Most into one project. The character update adds generators for the six After School and ten Nocturne characters, then ten more in Lantern. Lantern includes 33 expressions per Blender character and an editable starting rig for your next cast member. The story renderer now picks up each character’s own face textures and keeps the soft outline on props.

The v1 archive remains available for the original project. Use the current main branch for the new scripts and [shot syntax](bounce/tools/plan_story.py).

## Get the first shots on screen

Use Python 3.10+, FFmpeg with ffprobe, and Blender. The town files were made with Blender 5.3. Run these commands from the extracted project folder. Use a fresh Python environment if you already have other Blender tools installed.

```sh
python -m pip install -r requirements.txt
python setup_check.py
python scripts/prepare_example.py
python scripts/miss_me_preview.py 0 7 16
python scripts/miss_me_sheet.py 0 7 16
```

Open `bounce/clips/miss_me_most/review.jpg`. The first test uses the included timings and needs no voice key. It renders a few silent frames from the kitchen, street and maze. The script copies the example into a working directory once and refuses to overwrite existing edits. If the machine is short on memory, run one shot at a time.

## Render a narrated Short

The release supplies the screenplay, timing data, staging, original score generator and caption settings. The example voice recording is separate. For your own take, read [the script](examples/miss_me_most/script.txt) into `bounce/clips/miss_me_most/audio/vo_raw.wav`. Without a local recording the voice command calls the configured online speech service. The default uses Edge TTS. ElevenLabs is optional, uses your own key and may cost credits.

```sh
python make_video.py voice miss_me_most --target 42
python make_video.py check miss_me_most
python make_video.py preview miss_me_most --music-db 17
python make_video.py final miss_me_most --jobs 2 --music-db 17
```

Review the sheets after the preview. A new reading changes the timings, so check the landing, the short jump and the pepper handoff. Adjust the beat actions and score if needed. The final MP4 is in `bounce/clips/miss_me_most/out.mp4` at 1080 × 1920. To remix without rendering the scene again, run `python make_video.py post miss_me_most --final --music-db 17`. GPU post uses CUDA and NVENC when available. The CPU path needs extra disk space.

## Explore Elm Park

![Market Square after a shower](town/Town%20Library/Elm%20Park%20Households/After%20rain%2003.png)

Open **town → Town Library → Elm Park Households → Elm Park After Rain.blend** for the connected town. Select **Weather settings** in collection 12 to change the mist, streetlights and sun angle. The [weather guide](town/Town%20Library/Elm%20Park%20Households/After%20Rain.md) and [asset browser guide](town/Town%20Library/Using%20Town%20Story.md) cover the alternate cameras, floor plans and asset catalog.

The Blender world includes eight furnished households, the school, hospital, park and shops. The film renderer uses smaller sets and 111 individual GLB files in `assets3d/own`. Editing the town does not automatically update a shot. [elm_stage.py](assets3d/elm_stage.py) extracts the kitchen and bedroom units. [elm_weather.py](bounce/render/elm_weather.py) controls the shot-specific rain.

## Origin and credits

Based on [zappurenfuro/town-story-engine](https://github.com/zappurenfuro/town-story-engine), combining its main and fixes branches. Its earlier history comes from [Town Story Engine](https://github.com/CocajolaOffical/town-story-engine). This is an independent creator project and has no affiliation with Roblox.

Original code and documentation by zappurenfuro are licensed under [MITNC-1.0](LICENSE). Contributions by other Town Story Engine authors remain under the [MIT License](LICENSE-MIT). Use the original town assets in your own renders. Third-party items keep their own terms. See the [engine credits](ENGINE.md#license), [sound sources](assets/sfx/LICENSES.md) and [texture credits](assets/textures/LICENSES.md). The reference meshes include CC0 work by Kenney and Kay Lousberg, with notices in assets3d. Do not resell the raw sound library or assume that third-party character items, voices or music are cleared for every project. Keep settings.json, keys.env and production recordings local.


