# End-to-end examples — prompt to verified build

Three complete agent runs. Each shows the full tool sequence with the real
call shapes; the op-level detail lives in the matching `recipes/` file.
Numbers follow `references/workflow-loop.md` (ground top y=63, site row
y=64, wall base y=65 hand-authored).

## Example 1 — "Build a cozy fisherman cottage by the harbor"

**Recon**

```json
get_status {}
search_registry { "kind": "block", "query": "spruce" }
get_heightmap { "session_id": "<id>", "region": { "min": [196,63,196], "max": [220,78,220] }, "scale": 16 }
session_start { "name": "harbor-cottage", "origin": [192,63,192], "rotation": 0,
                "extent": { "dx": 32, "dy": 16, "dz": 32 } }
```

**Plan** — 15×15 footprint at x/z 200..214, door at the 1/3 line, windows on
a 3-ish rhythm, gable roof, path + two lantern posts. Ops as in
`recipes/house.md` Step 1 (11 ops) and Step 3 (roof/door, 12 ops).

**Apply / verify**

```json
apply_ops { "session_id": "<id>", "ops": [ /* 11 blockout ops */ ] }
verify_plan { "session_id": "<id>", "expected": [ /* floor_slab + front wall_run */ ] }
```

**Checks**
- `scan_region {detail:"both"}`: top-12 palette = spruce, dark oak, stone
  bricks, cobblestone, dirt path; no glass in the top counts except pane.
- `get_block [205,74,207]` = dark_oak_planks (ridge).
- Door threshold at [205,64,199] stone, interior floor top 64 → no lip.
- 1 `capture_view {mode:"ir"}` at the end.

**Failure modes**: heightmap variance >2 under the footprint → move the site;
door carved at the wrong offset → re-run the wall `wall_run`, verify again.

## Example 2 — "A 5-floor harbor hotel with a lobby and rooms"

**Recon + plan**

```json
session_start { "name": "harbor-hotel", "origin": [192,56,192], "rotation": 0,
                "extent": { "dx": 64, "dy": 40, "dz": 48 } }
plan_layout { "origin": [196,60,196], "footprint": { "dx": 43, "dz": 23 },
  "floors": 5, "floor_height": 5,
  "materials": { "wall": "minecraft:white_concrete", "floor": "minecraft:smooth_stone",
                 "column": "minecraft:quartz_block", "window": "minecraft:glass" },
  "corridor_width": 3, "room": { "dx": 10, "dz": 9 }, "window_spacing": 3,
  "door": { "w": 1, "h": 3 }, "stair_core": { "dx": 5, "dz": 5, "position": "nw" },
  "roof": true }
```

Expected summary: `rooms_per_floor 7`, `total_rooms 35`, `ops_count 96`,
`height 26`, `blocks_estimate 12426` (door h:3; 12472 with default h:2 —
the walkable door carves 46 more cells). On `ok:false code:"fit"` apply
`suggestions` and rerun — never force params.

**Apply** — either `apply:true` + `session_id` on the same call, or replay
`reply.ops` through `apply_ops` (96 ops, under the 256 limit):

```json
apply_ops { "session_id": "<id>", "ops": [ /* reply.ops in order */ ] }
verify_plan { "session_id": "<id>", "expected": { "ops": [ /* reply.ops */ ] },
              "box": { "min": [196,60,196], "max": [238,85,218] } }
```

**Polish** — entrance step band at y=60 outside z=195, two lantern posts,
ground-row plinth `replace_blocks` white_concrete → smooth_stone, one
concierge armor stand, one framed map (see `recipes/hotel-5f.md` Step 4).

**Checks**
- `scan_region` palette: white_concrete, smooth_stone, quartz_block, glass.
- `get_block [217,61,196]` = air (first walkable door row; the slab row 60 is
  the threshold block below it).
- `get_block [217,60,195]` = quartz_block (entrance step band).
- Entity budget after polish: 2 (< 512).

## Example 3 — "A stone watchtower with battlements"

**Recon**

```json
session_start { "name": "harbor-tower", "origin": [192,63,192], "rotation": 0,
                "extent": { "dx": 24, "dy": 36, "dz": 24 } }
get_heightmap { "session_id": "<id>", "scale": 24 }
```

**Apply** — 9×9 footprint x/z 199..207, four 5-high storeys, decks at
70/76/82/88, quoins, parapet 89 + merlons 90 (`recipes/tower.md`; 34 ops in
one `apply_ops`).

**Verify**

```json
verify_plan { "session_id": "<id>", "expected": { "cells": [
  { "pos": [200,90,199], "block": "minecraft:air" },
  { "pos": [201,90,199], "block": "minecraft:stone_bricks" },
  { "pos": [203,64,208], "block": "minecraft:stone_bricks" }
] } }
```

**Checks**
- Merlon rhythm: even offsets hidden, odd offsets solid (both faces).
- Quoins: `get_block [199,70,199]` = deepslate_bricks (deck row included).
- Ladder access: there is no ladder tool — if a climbable interior is in
  scope, carve a 1×1 shaft (`fill_box.holes`) and place ladders with
  `set_block`, budgeting the 512 quota before you start.

## Cross-example budget ledger

| Build | apply_ops calls | ops total | set_block (quota) | entities |
|---|---|---|---|---|
| Cottage | 3 | 31 | 22 (door 2, posts 4, shutters 16) | 2 |
| Hotel | 2 | 102 (96 + 6 polish) | 4 | 2 |
| Tower | 1 | 34 | 6 (door 2, lanterns 4) | 1 |

Every example ends with one `capture_view {mode:"ir"}` and
`session_end {keep_blocks:true}`. If any phase fails, fix the smallest op
that explains the mismatch and re-verify — do not restart the build.
