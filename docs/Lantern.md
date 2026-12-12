# Lantern character library

[Download the packed Blender gallery](https://github.com/zappurenfuro/town-story-studio/releases/tag/lantern-v1.1.0) or build it from the source on main. The gallery was tested in Blender 5.3. All ten characters open with the same sharp eye shape and a visible lower lash. Their hairstyles, clothing and color palettes differ.

![Ten cast members](lantern.png)

## Use one character

In Blender choose File → Append → Lantern.blend → Collection. Choose the lowercase name. Move the root to position the whole character and rotate the six joint empties to pose it. Under Object Properties → Custom Properties, change **Expression** on the root. Set the interpolation to Constant when keyframing the integer expression control.

| Name | Role | Silhouette |
| --- | --- | --- |
| Ayla | Violin maker | White layers and two high flyaways |
| Briar | Botanist | Copper bun with loose curls |
| Cleo | Bookshop owner | Indigo bob and a straight fringe |
| Dahlia | Jazz pianist | Plum high ponytail |
| Emi | Set illustrator | Short ink shag |
| Freya | Pastry chef | Honey waves |
| Gia | Dance teacher | Side-swept burgundy hair |
| Haru | Sound designer | Dark teal fading to turquoise |
| Isla | Florist | Short rose layers |
| June | Photographer | Long chestnut waves |

## Expressions

The standard 24 expressions use an atlas. The last nine add separate facial geometry in the Blender gallery. **Lash weight** controls the original upper lids and the open smile. **Violet eyes** blends from each character’s own eye color to violet on expressions 24–32. **Pale lashes** affects expression 24. Expressions 25–32 use a fixed upper stroke. The story renderer uses the 24 named texture expressions when loading an avatar by name. Append the Blender collection when using the additional faces.

| Index | Expression | Index | Expression | Index | Expression |
| --- | --- | --- | --- | --- | --- |
| 0 | Happy, sharp eyes | 11 | Neutral | 22 | Terror |
| 1 | Angry | 12 | Pain | 23 | Worried |
| 2 | Blank | 13 | Sad | 24 | Open smile |
| 3 | Blushing | 14 | Scream | 25 | Soft smile |
| 4 | Cry | 15 | Shock | 26 | Side glance |
| 5 | Dizzy | 16 | Sleep | 27 | Wink |
| 6 | Evil | 17 | Smug | 28 | Flustered |
| 7 | Furious | 18 | Sob | 29 | Unimpressed |
| 8 | Grin | 19 | Suspicious | 30 | Determined |
| 9 | Joy | 20 | Talk | 31 | Holding tears |
| 10 | Love | 21 | Teary | 32 | Laugh |

![A selection of expressions](lantern-expressions.png)

## Build and check

Install the requirements from the repository root. Replace blender with your Blender executable if needed. The first command creates the rig files and expression maps. The second builds the gallery and renders a lineup. The third reopens the file, checks packed images, six joints and all 33 expression settings per character, and renders two close-ups.

```sh
python scripts/lantern.py
blender -b --python-exit-code 1 -P scripts/lantern_gallery.py
blender -b finals/Lantern/Lantern.blend --python-exit-code 1 -P scripts/lantern_check.py
```

The following example creates an independent, editable Blender file named Arden.blend in your current directory. It leaves the library untouched. This is a starting rig with no camera or lights. Edit the clothes, face and hair before using it as a new character.

```sh
blender -b --python-exit-code 1 -P scripts/lantern_starter.py -- finals/Lantern/Lantern.blend ayla Arden
```

Regeneration replaces generated assets for the selected names. Keep hand edits in a separate file. Rigid hair follows the head. Inspect the lower locks on deep turns and nods.

## Earlier cast studies

Run `python scripts/anime_cast.py` followed by `blender -b -P scripts/anime_gallery.py` for the six original After School rigs. Run `python scripts/nocturne.py` followed by `blender -b -P scripts/nocturne_gallery.py` for ten Nocturne rigs. These generators use their own modeled strands and painted textures. External Studio exports, personal reference media and production recordings are excluded.
