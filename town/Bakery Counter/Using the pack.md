# Bakery Counter

Eight original props for café, kitchen, and dining-room scenes. The Blender library uses real-world dimensions. The story exports use studs and are sized for the TownStoryEngine cast.

## In Blender

Open an Asset Browser and choose **Town Story - Bakery Counter** from the library menu. Drag a thumbnail into your scene. Use Material Preview or Rendered view to see the finishes. Each asset has a base-level origin for placing it on a table.

The daily library is in `Library/Bakery Counter.blend`. Its color and tangent-space normal maps are packed into the file. The separate file in `Sculpt Masters` contains the denser, editable geometry. Use that file when changing the scoring, pastry folds, ceramic profiles, or other shapes. Edits to a master are local to that file.

## In a TownStoryEngine beat

Use the full prop ID from the table below. To put a cup on the dining table, add this entry to the beat's `props` list in a dining-room scene.

```json
{"prop": "own_bakery_cup", "name": "coffee cup", "on": "dining_table", "x": 0, "y": -3}
```

To give an actor a croissant, add a hold action to the beat's `do` list. Replace `baker` with the actor's name in your plan.

```json
{"do": "hold", "who": "baker", "item": "own_bakery_croissant", "at": 0}
```

All eight props support placement and holding. The cup uses a handle grip. The other items rest on the hand. The engine models and their socket records are installed in TownStoryEngine's `assets3d/own` folder.

| Asset | Story prop ID | Daily Blender triangles | Sculpt triangles |
| --- | --- | ---: | ---: |
| Country sourdough | `own_bakery_boule` | 7,488 | 122,112 |
| Scored baguette | `own_bakery_baguette` | 7,488 | 122,112 |
| Butter croissant | `own_bakery_croissant` | 7,128 | 143,640 |
| Sesame bagel | `own_bakery_bagel` | 9,682 | 124,744 |
| Cinnamon swirl | `own_bakery_bun` | 6,956 | 124,700 |
| Celadon coffee cup | `own_bakery_cup` | 3,608 | 70,008 |
| Stoneware side plate | `own_bakery_plate` | 2,812 | 54,268 |
| Maple serving board | `own_bakery_board` | 2,172 | 41,468 |

Each story export uses 494 triangles. The Blender bagel has individually modeled sesame seeds. The story export carries the seeds in its texture.
