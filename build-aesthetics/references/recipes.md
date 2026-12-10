# Recipes — worked, op-level examples

All examples assume a session was opened first:

```json
session_start { "name": "harbor-inn", "origin": [192,63,192], "rotation": 0,
                "extent": { "dx": 40, "dy": 16, "dz": 40 } }
```

Every write below must stay inside that extent. Resolve ids with
`search_registry` (kind `block`/`entity`) before copying these snippets —
the ids shown are the common Java ones. Pad level: the recipes assume the site
is leveled (clear_foundation + get_heightmap) so the surrounding ground top is
y=64 and the cottage floor row is y=64 (top surface y=65) — that makes door
thresholds flush, the classic cause of 1-block door lips.

## Recipe A — Modular inn (plan_layout dry run first)

`plan_layout` is a hotel/inn planner: corridor along X, two room rows, windows,
ground door, optional stair core. **Fit rules:** interior depth
`dz − 2` must equal `corridor_width + 2 × room.dz`; `room.dx` must divide the
interior width into whole rooms; `door.h ≤ floor_height`.

```json
plan_layout { "origin": [200,64,200],
  "footprint": { "dx": 21, "dz": 16 },
  "floors": 3, "floor_height": 5,
  "materials": { "wall": "minecraft:stone_bricks", "floor": "minecraft:spruce_planks",
                 "column": "minecraft:deepslate_bricks", "window": "minecraft:glass_pane" },
  "corridor_width": 4,
  "room": { "dx": 6, "dz": 5 },
  "window_spacing": 3,
  "door": { "w": 1, "h": 2 },
  "stair_core": { "dx": 3, "dz": 5, "position": "nw" },
  "roof": true }
```

Check the reply: `ok:true`, `summary.rooms_per_floor`, `ops_count`,
`blocks_estimate`. If `ok:false` with `code:"fit"`, apply `suggestions`
(e.g. `footprint_dz` or `room_dz`) and rerun — still a dry run.

To commit the blockout you can either set `"apply": true` (server enqueues the
same ops through the apply_ops path, needs `session_id`) or take the returned
`ops` array and send it to `apply_ops` yourself so you can add your own ops in
the same batch.

## Recipe B — Cottage blockout by hand (one apply_ops call)

15×15 cottage at x/z 200–214. Floor row y=64 (top surface y=65), walls from
y=65, 4 high (y 65–68) — floor height 4. Doorway 1×2 flush with the floor top,
windows 2×2 at offsets 1 and 10 — hand-carved through `wall_run.openings`, no
separate air fills.

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "clear_foundation", "region": { "min": [199,64,199], "max": [215,67,215] }, "depth": 3 },
  { "op": "floor_slab", "box": { "min": [200,64,200], "max": [214,64,214] },
    "material": "minecraft:spruce_planks", "thickness": 2 },
  { "op": "wall_run", "from": [200,65,200], "to": [214,65,200], "axis": "x",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 6, "width": 1, "height": 2, "type": "door" },
                  { "offset": 1, "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [200,65,214], "to": [214,65,214], "axis": "x",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 2, "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [200,65,200], "to": [200,65,214], "axis": "z",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 4, "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [214,65,200], "to": [214,65,214], "axis": "z",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 4, "width": 1, "height": 2, "type": "door" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "fill_box", "box": { "min": [200,68,200], "max": [214,68,214] },
    "block": "minecraft:spruce_planks" },
  { "op": "fill_box", "box": { "min": [199,69,199], "max": [215,69,215] },
    "block": "minecraft:spruce_slab", "states": { "type": "top" } }
] }
```

Notes: `thickness:2` puts a foundation row at y=63 under the floor (plinth).
The roof box is 1 block larger than the walls on every side — that is the
overhang. `wall_run` compiles each wall plus its openings into ONE
`fill_box` + holes op; on adapters that ignore holes (Bedrock v0.12.1), follow
up with `fill_box` of `minecraft:air` over each opening.

## Recipe C — Path, edging, and lighting

Replace ground, then edge with solid borders, then a batched lantern run —
all as ops (no per-block chatty calls). Pad top y=64, so posts stand at y=64.

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "replace_blocks", "box": { "min": [195,63,195], "max": [219,63,219] },
    "from": ["minecraft:grass_block"], "to": "minecraft:dirt_path" },
  { "op": "fill_box", "box": { "min": [195,64,195], "max": [195,64,219] },
    "block": "minecraft:cobblestone" },
  { "op": "fill_box", "box": { "min": [219,64,195], "max": [219,64,219] },
    "block": "minecraft:cobblestone" },
  { "op": "fill_box", "box": { "min": [195,64,195], "max": [219,64,195] },
    "block": "minecraft:cobblestone" },
  { "op": "fill_box", "box": { "min": [195,64,219], "max": [219,64,219] },
    "block": "minecraft:cobblestone" },
  { "op": "set_block", "pos": [200,64,202], "block": "minecraft:oak_fence" },
  { "op": "set_block", "pos": [200,65,202], "block": "minecraft:lantern",
    "states": { "hanging": "false" } },
  { "op": "set_block", "pos": [207,64,202], "block": "minecraft:oak_fence" },
  { "op": "set_block", "pos": [207,65,202], "block": "minecraft:lantern",
    "states": { "hanging": "false" } },
  { "op": "set_block", "pos": [214,64,202], "block": "minecraft:oak_fence" },
  { "op": "set_block", "pos": [214,65,202], "block": "minecraft:lantern",
    "states": { "hanging": "false" } }
] }
```

Border blocks and fence posts sit on the pad surface row y=64 (ground top
surface at y=64); fence + lantern posts every 6–8 blocks along the main
sightline; identical posts read better than mixed fixture types.

## Recipe D — Interior vignette (detail wave)

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "set_block", "pos": [203,66,200], "block": "minecraft:spruce_trapdoor",
    "states": { "facing": "south", "half": "top", "open": "true" } },
  { "op": "set_block", "pos": [207,67,200], "block": "minecraft:white_banner",
    "states": { "rotation": "8" } }
] }
```

```json
spawn_item_frame { "session_id": "<id>", "pos": [204,66,200],
                   "facing": "south", "item": "minecraft:map" }
spawn_armor_stand { "session_id": "<id>", "pos": [205,65,203], "arms": true,
                    "pose": "salute", "held_item": "minecraft:iron_sword",
                    "rotation": 180 }
```

One vignette per room: a framed map, a banner, a posed stand. Do not fill every
wall — negative space is part of the read.

## Recipe E — Verify the blockout before detailing

`verify_plan` expands `set_block` / `fill_box` / `wall_run` / `floor_slab` ops
(overlap = last wins) and compares block ids only (states ignored):

```json
verify_plan { "session_id": "<id>", "expected": [
  { "op": "floor_slab", "box": { "min": [200,64,200], "max": [214,64,214] },
    "material": "minecraft:spruce_planks", "thickness": 2 },
  { "op": "wall_run", "from": [200,65,200], "to": [214,65,200], "axis": "x",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 6, "width": 1, "height": 2, "type": "door" } ] }
] }
```

PASS → add detail. FAIL → at most 10 mismatches `{pos, expected, actual}`;
fix with a small `apply_ops` (usually one `fill_box`) and re-verify.

## Recipe F — Batch error recovery

`apply_ops` stops at the first invalid op. A typical reply:

```json
{ "executed": 5, "error_index": 5,
  "error": "box outside session extent", "remaining": [ /* ops 6..N */ ] }
```

Fix the op at `error_index` (here: move the box inside the extent), then resend
only `remaining` — ops 0–4 are already applied and journaled. `undo_last`
with `ops:N` reverts the last N applied ops step by step.
