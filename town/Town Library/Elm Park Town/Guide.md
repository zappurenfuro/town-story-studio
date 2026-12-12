# Elm Park Town

Open [Elm Park Town.blend](Elm%20Park%20Town.blend) in Blender 5.3. The buildings and interiors share one scene, in meters. The textures and sign font are packed into the file. You can move the blend file on its own.

## Find a location

Browse the [street and park views](Around%20Elm%20Park.jpg), [furnished interiors](Inside%20Elm%20Park.jpg) and [floor plans](Floor%20plans.jpg). Each number matches a camera in the Blender file.

The table follows the [overview camera](01%20Town%20overview.png) from the far side to the near side, left to right. Each row corresponds to one strip of three blocks.

| Left | Middle | Right |
| --- | --- | --- |
| Willow and Laurel | Birch and Alder | Linden and Juniper |
| Valley Hospital | Founders Park | Elm Park School |
| Magnolia and Cypress | Market Square | School gym and field |

The bakery, bookshop and florist face the park. The grocer, coffee shop and clothing store face the outer road. A paved service alley runs between the two rows.

## Set up a shot

1. Choose **Town** for exterior shots or shots inside a room with the ceiling in place. For floor plans choose **Open interiors** in the view layer menu at the top right. Both use the same objects, so edits carry over.
2. Expand **10 • Cameras** in the Outliner. Select a camera, move the pointer over the 3D viewport and press **Ctrl Numpad 0**. Use **F12** to render. Return to **01 Town overview** for the full town.
3. To move freely, leave camera view with **Numpad 0**. Select a prop in the Outliner and press **Numpad decimal** to frame it. **Shift Alt Z** toggles overlays. Use Material Preview or Rendered shading to see the textures.
4. Use **R Z** on a hinged entry or bathroom door. You can also keyframe its Z rotation. Door swings are manual. Interior openings connect the rooms and halls.

| Cameras | Views |
| --- | --- |
| 01–04 | Town, fountain, shops and homes |
| 05–08 | School entrance, classroom, library and gym |
| 09–12 | Hospital entrance, ward, imaging and reception |
| 13–14 | Living room and coffee shop |
| 15–18 | School, hospital, house and market floor plans with Open interiors |
| 19–20 | Sports ground and park |

## Editing and performance

Save a copy for your story. Buildings are grouped by location. Loose furniture can be moved individually. Parts of the architecture and built-in furnishings share a mesh. To split a part out, use Edit Mode, hover over the part, press **L** for linked geometry and **P → Selection**.

Trees and furniture reuse meshes. To change the shape of only one copy, make its object data single-user before editing. If the viewport slows down, hide **08 • Planting** or the locations outside your shot. Use the Outliner eye for viewport visibility and the camera icon for render visibility.

The scene is a Blender set. The separate TownStoryEngine set definitions and scale conversions are unchanged.
