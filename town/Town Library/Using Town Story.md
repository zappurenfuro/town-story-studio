# Town Story

For the latest residential layouts, open [Elm Park Households](Elm%20Park%20Households/Elm%20Park%20Households.blend). Its [camera guide](Elm%20Park%20Households/Guide.md) covers the eight households, four upper floors and three view layers.

Open [Elm Park Town](Elm%20Park%20Town/Elm%20Park%20Town.blend) for the connected nine-block Blender scene. It includes furnished homes, six shops, a school, a gym, a hospital and a park. The [town guide](Elm%20Park%20Town/Guide.md) lists the camera positions and explains how to hide the roofs.

## High Street and individual assets

Open **High Street.blend** for a staged street with a camera and daylight. Press F12 to render. To edit an individual building, open **Library/Town Environments.blend** and select its collection in the Outliner. Hide its **Front** and **Roof** objects for an interior camera. Use the eye for the viewport and the camera icon for renders.

## Asset Browser

Choose **Town Story** from the library menu. Drag a building or an open room into the viewport as a collection, or drag individual props into your own scene. The 57 entries include three furnished buildings, four open rooms, six garden assets, twelve interior pieces, twenty-four furniture and street props, and eight bakery items. Use Material Preview or Rendered mode to see the finishes. The furniture masters are in **Masters**.

The Blender scenes use meters. The three original building assets on High Street each have one furnished room. The bedroom is a separate cottage layout. Doors, signs and fixtures on High Street are static models.

## TownStoryEngine

Set the beat’s `set` field to one of the six IDs below. The engine uses separate exterior and interior sets, so cut between them when a character goes inside. The story GLBs use studs, simplified geometry and baked color textures. Place individual items by their full prop ID. The older set names keep their existing choices.

| Set ID | Named seats | Surfaces | Staging area in studs |
| --- | --- | --- | --- |
| `town_living_room` | `sofa_r`, `armchair` | `sideboard`, `end_table` | X -8 to 8, Y -2 to 7 |
| `town_bedroom` | `armchair` | `bed`, `nightstand_l`, `nightstand_r` | X -5 to 5, Y 0.8 to 7 |
| `town_classroom` | `chair1`, `chair2`, `chair3`, `chair4` | `desk1`, `desk2`, `desk3`, `desk4` | X -3 to 3, Y -6 to 7 |
| `town_bakery` | `chair1`, `chair2`, `chair3`, `chair4` | `counter`, `table1`, `table2` | X -3.1 to 3.1, Y -1 to 6 |
| `town_bus_stop` | `bench_l`, `bench_r` | — | X -15 to 15, Y -0.5 to 6 |
| `town_high_street` | `bench_l`, `bench_r` | — | X -14 to 12, Y -22 to -17.5 |

The high street faces across the road. A short scene outside the bakery can start at `[-2, -20, 0]`. For a scene outside the school, use `[31.5, -20, 0]`. The bus-stop sidewalk is near the origin.

For a classroom beat, replace `reader` with a name in your cast. This places the notebook on the third desk and starts the actor seated.

```json
{
  "text": "She sat at the third desk.",
  "set": "town_classroom",
  "place": {"reader": [-4.6, 4.6, 180]},
  "do": [{"who": "reader", "do": "sit", "on": "chair3", "seated": true}],
  "props": [{"prop": "own_town_book", "on": "desk3"}]
}
```

To put the satchel in an actor’s right hand, use this entry in the beat’s `do` list.

```json
{"who": "reader", "do": "hold", "item": "own_town_bag", "at": 0}
```

## Home

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Oak-frame lounge chair | `own_town_lounge` | — | 490 |
| Two-seat linen sofa | `own_town_sofa` | — | 490 |
| Tambour sideboard | `own_town_sideboard` | — | 486 |
| Pleated tripod lamp | `own_town_lamp` | — | 487 |
| Pedestal end table | `own_town_endtable` | — | 424 |
| Salt-glazed vase | `own_town_vase` | Yes | 490 |
| Channel-stitched cushion | `own_town_pillow` | Yes | 490 |
| Tabletop radio | `own_town_radio` | Yes | 490 |

## School

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Steel-frame student desk | `own_town_desk` | — | 488 |
| Bent-plywood school chair | `own_town_chair` | — | 490 |
| Vented school locker | `own_town_locker` | — | 480 |
| Rolling chalkboard | `own_town_board` | — | 490 |
| Canvas school satchel | `own_town_bag` | Yes | 490 |
| Composition notebook | `own_town_book` | Yes | 178 |
| Vacuum flask | `own_town_bottle` | Yes | 490 |
| Classroom wall clock | `own_town_clock` | — | 378 |

## Street

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Timber park bench | `own_town_bench` | — | 490 |
| Fluted streetlight | `own_town_streetlamp` | — | 490 |
| Slatted litter bin | `own_town_bin` | — | 470 |
| Collection mailbox | `own_town_mailbox` | — | 490 |
| Cast-iron hydrant | `own_town_hydrant` | — | 473 |
| Reflective bollard | `own_town_bollard` | — | 490 |
| Sheffield cycle stand | `own_town_rack` | — | 490 |
| Bus stop and timetable | `own_town_stop` | — | 490 |

## Buildings

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Cedar cottage | `own_town_cottage` | — | 3,484 |
| Red brick school | `own_town_academy` | — | 1,706 |
| Corner bakery | `own_town_shop` | — | 1,994 |

## Gardens

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Summer elm | `own_town_elm` | — | 7,464 |
| Silver birch | `own_town_birch_tree` | — | 9,168 |
| Flowering hedge | `own_town_hedge` | — | 3,480 |
| Meadow grasses | `own_town_grass` | — | 420 |
| Stone planter with lavender | `own_town_urn` | — | 2,488 |
| Painted garden fence | `own_town_fence` | — | 408 |

## Interiors

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Potted bird of paradise | `own_town_fern` | — | 980 |
| Framed valley print | `own_town_art` | — | 26 |
| Brass pendant light | `own_town_pendant` | — | 340 |
| Books and oak shelves | `own_town_shelf` | — | 1,512 |
| Woven wool rug | `own_town_runner` | — | 84 |
| Quilted double bed | `own_town_bed` | — | 1,880 |
| Bedside drawers | `own_town_nightstand` | — | 312 |
| Fluted bakery counter | `own_town_counter` | — | 576 |
| Bistro table | `own_town_cafe_table` | — | 348 |
| Baker’s bread shelves | `own_town_cabinet` | — | 4,944 |
| Linen curtain pair | `own_town_curtain` | — | 1,676 |
| School noticeboard | `own_town_pinboard` | — | 14 |

## Bakery Counter

| Blender asset | Prop ID | Handheld | Engine triangles |
| --- | --- | --- | ---: |
| Country sourdough | `own_bakery_boule` | Yes | 494 |
| Scored baguette | `own_bakery_baguette` | Yes | 494 |
| Butter croissant | `own_bakery_croissant` | Yes | 494 |
| Sesame bagel | `own_bakery_bagel` | Yes | 494 |
| Cinnamon swirl | `own_bakery_bun` | Yes | 494 |
| Celadon coffee cup | `own_bakery_cup` | Yes | 494 |
| Stoneware side plate | `own_bakery_plate` | Yes | 494 |
| Maple serving board | `own_bakery_board` | Yes | 494 |

