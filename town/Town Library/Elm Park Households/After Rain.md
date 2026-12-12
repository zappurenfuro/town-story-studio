# Elm Park after rain

[Open the full Blender scene](Elm%20Park%20After%20Rain.blend). The town opens on camera 03 at Market Square. The permanent [morning version](Elm%20Park%20Households.blend) is still available.

In the Outliner, expand **12 • Warm streetlights** and select **Weather settings**. Open **Object Properties → Custom Properties**. These controls can be keyframed.

| Control | Starting value | Effect |
| --- | --- | --- |
| Haze | 1 | Changes the thin layer of mist over the streets. Set it to 0 for clear air. |
| Lamps | 1 | Changes the glass glow and pools of light together. |
| Sun angle | 19 | Raises or lowers the sun in degrees. Use 35 to shorten the shadows. |

The asphalt and paving respond to the sun with patches of differing roughness. In the Shader Editor, adjust **Patches of rainwater** in either material to change how much of it catches the light. Use Cycles rendered view or F12 to check the result. For faster layout work, disable **11 • Mist** in the viewport.

Browse the [fountain](After%20rain%2002.png), [shops](After%20rain%2003.png), [houses](After%20rain%2004.png) and [Cypress kitchen](After%20rain%2037.png). The [household guide](Guide.md) lists the interior cameras, roof layers and room layouts.

The Blender scene shows the town just after a shower. The film runs in TownStoryEngine with smaller sets for the camera, including animated drizzle on the street and in the maze. The town controls affect this Blender file only.
