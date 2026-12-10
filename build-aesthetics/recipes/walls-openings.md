# Recipe — walls and openings (wall_run + fill_box.holes)

Walls are where most build calls go wrong: guessed ids, hand-carved windows
as dozens of 1-block fills, mismatched door rows. This recipe shows the two
supported carving paths and the guard rules.

Session: `harbor-walls`, `origin [192,63,192]`, `extent {dx:24,dy:16,dz:24}`
→ x/z 192..215, y 63..78. Demo facade: x 196..212 (17 long) at z=196, site
numbers from `references/workflow-loop.md` (wall base y=65).

## Rule table

| Rule | Value |
|---|---|
| Wall axis | `x` or `z` only; `from`/`to` must share y |
| Height | 1–64; hand-authored walls use 4 (5 for double-height halls) |
| Openings per run | ≤32; more → split into two runs |
| Offset | counts from `from` toward `to`; `offset + width ≤ length` |
| Door | starts at wall base (y=65); `height ≤ wall height` |
| Window | starts one row above base (y=66); `height + 1 ≤ wall height` |
| Output | ONE `fill_box` + `holes` op per run (one journal entry) |

## Wall 1 — front facade with door + windows (one op)

Lay the floor first (shared convention: top at y=64, thickness 2), so the
door at base row 65 stands on solid floor:

```json
{ "op": "floor_slab", "box": { "min": [196,64,196], "max": [212,64,212] },
  "material": "minecraft:stone_bricks", "thickness": 2 }
```

```json
{ "op": "wall_run", "from": [196,65,196], "to": [212,65,196], "axis": "x",
  "height": 5, "material": "minecraft:stone_bricks",
  "openings": [ { "offset": 3,  "width": 1, "height": 2, "type": "door" },
                { "offset": 1,  "width": 2, "height": 2, "type": "window" },
                { "offset": 6,  "width": 2, "height": 2, "type": "window" },
                { "offset": 10, "width": 2, "height": 2, "type": "window" },
                { "offset": 14, "width": 2, "height": 2, "type": "window" } ] }
```

Door at x = 196+3 = 199 (near the 1/3 line of 17); windows at 197–198,
202–203, 206–207, 210–211. Wall height 5 allows 2-high windows with one
header row above (window rows 66–67, header 68–69).

## Wall 2 — corner return (axis z)

```json
{ "op": "wall_run", "from": [196,65,196], "to": [196,65,212], "axis": "z",
  "height": 5, "material": "minecraft:stone_bricks",
  "openings": [ { "offset": 5,  "width": 2, "height": 2, "type": "window" },
                { "offset": 11, "width": 2, "height": 2, "type": "window" } ] }
```

The corner cell (196,65,196) is filled by both runs — same material, last
wins, no seam. Never leave corners to the glass or door ops.

## Wall 3 — fill_box.holes (when the shape is not a line)

`wall_run` is a line compiler; for an L, a 2-thick wall, or a piers-and-panel
facade, fill the plane and carve holes in the same op:

```json
{ "op": "fill_box",
  "box": { "min": [196,65,196], "max": [212,69,196] },
  "block": "minecraft:stone_bricks",
  "holes": [
    { "min": [199,65,196], "max": [199,66,196] },
    { "min": [202,66,196], "max": [203,67,196] },
    { "min": [206,66,196], "max": [207,67,196] },
    { "min": [210,66,196], "max": [211,67,196] }
  ] }
```

4 holes max 16, each must lie fully inside the fill box. Same visual result
as Wall 1, one op, but holes are explicit boxes — use this when openings are
not evenly spaced or the wall is 2+ thick.

## Door and window finish (detail wave)

Carve first, finish second:

```json
{ "op": "set_block", "pos": [199,65,196], "block": "minecraft:spruce_door",
  "states": { "facing": "south", "half": "lower", "hinge": "left" } }
{ "op": "set_block", "pos": [199,66,196], "block": "minecraft:spruce_door",
  "states": { "facing": "south", "half": "upper", "hinge": "left" } }
{ "op": "set_block", "pos": [202,65,196], "block": "minecraft:stone_brick_slab",
  "states": { "type": "bottom" } }
{ "op": "set_block", "pos": [203,65,196], "block": "minecraft:stone_brick_slab",
  "states": { "type": "bottom" } }
```

Sills sit UNDER the window cells (window 1 = x 202–203 at row 66, so sills
are x 202–203 at row 65). A sill beside the window is a floating slab.

Doors need BOTH halves (`half:"lower"` at base row, `half:"upper"` above) —
a lower half alone pops off. Sills sit one row below each window, proud or
flush but never floating. Shutters: reuse the wall plane with
`minecraft:spruce_trapdoor` and `half:"top"`.

## Verify with explicit cells

For single-row checks, `cells` is smaller than replaying ops (run this after
the blockout and before the finish wave — the sill `set_block`s move the
window-bottom cells off `stone_bricks`):

```json
verify_plan { "session_id": "<id>", "expected": { "cells": [
  { "pos": [196,65,196], "block": "minecraft:stone_bricks" },
  { "pos": [199,65,196], "block": "minecraft:air" },
  { "pos": [199,67,196], "block": "minecraft:stone_bricks" },
  { "pos": [202,66,196], "block": "minecraft:air" },
  { "pos": [202,65,196], "block": "minecraft:stone_bricks" }
] } }
```

Door base air at 65, stone header at 67 (door is 2 high, header above);
window air at 66 with sill stone at 65 (window starts one row above base).
Mismatches report `{pos, expected, actual}`, at most 10.

## Adapter notes

- Bedrock v0.12.1 ignores `fill_box.holes`: run the wall fills, then carve
  each opening with `fill_box` of `minecraft:air` (door: rows 65–66; window:
  rows 66–67).
- Adapters without block states reject door `states`; place a plain
  `minecraft:spruce_door` (adapter defaults) or leave the opening open.
- `clone_region` mirrors a finished wall bay (`mirror:"x"` or `"z"`) — build
  one 5-wide bay, clone it along the facade, then `wall_run` the remainder.
  Cloned door half-rows mirror hinges automatically; verify one cell after.
