# Recipe — 5-floor harbor hotel (plan_layout, verified numbers)

This recipe uses the server-side planner with the golden v0.12.1 fixture
values, so the expected reply below is deterministic. Session:
`harbor-hotel`, `origin [192,56,192]`, `extent {dx:64,dy:40,dz:48}` →
world x 192..255, y 56..95, z 192..239. Ground top y=59; first slab row 60.

## Step 0 — Session

```json
session_start { "name": "harbor-hotel", "origin": [192,56,192], "rotation": 0,
                "extent": { "dx": 64, "dy": 40, "dz": 48 } }
search_registry { "kind": "block", "query": "white_concrete" }
```

`get_heightmap` first: the planner lays 1-thick slabs at y=60, so the terrain
under x/z 196..238 must top out at y=59. If terrain pokes above y=59, run
`clear_foundation` over the footprint (region min [196,60,196], max
[238,62,218], depth 1) and then backfill the plinth with one `fill_box` of
`minecraft:smooth_stone` at y=59 — the planner does not emit foundation
blocks, and a cleared footprint must not be left hollow under the slab.

## Step 1 — plan_layout dry run

```json
plan_layout {
  "origin": [196,60,196],
  "footprint": { "dx": 43, "dz": 23 },
  "floors": 5, "floor_height": 5,
  "materials": { "wall": "minecraft:white_concrete",
                 "floor": "minecraft:smooth_stone",
                 "column": "minecraft:quartz_block",
                 "window": "minecraft:glass" },
  "corridor_width": 3,
  "room": { "dx": 10, "dz": 9 },
  "window_spacing": 3,
  "door": { "w": 1, "h": 3 },
  "stair_core": { "dx": 5, "dz": 5, "position": "nw" },
  "roof": true
}
```

Fit walk-through (all rules in `references/proportions.md`):
interior `41×21`; `21 = 3 + 2×9` ✓; `cols = floor(41/10) = 4` ✓;
`5×5` stair fits `room.dz 9` ✓. Expected summary:

| Field | Value |
|---|---|
| `rooms_per_floor` | 7 (8 slots − 1 replaced by the stair core) |
| `total_rooms` | 35 |
| `columns_per_row` | 4 |
| `ops_count` | 96 |
| `height` | 26 (5×5 + 1 roof) |
| `blocks_estimate` | 12426 with `door.h:3` (12472 with the default h:2) |

The `door.h:3` is deliberate: plan_layout's door base row is the slab row,
so h:2 leaves a one-row crawl slot. h:3 gives the standard 2-block walkable
opening; it also carves 46 more cells (1 front + 40 corridor + 5 stair
doors), hence 12426. Door lands at x = 196 + 21 = 217, front wall at
z = 196.

Planner v1 limits (verified in T-074): the door is centered on the facade —
shift the origin or rebuild the front wall by hand if the 1/3 rule matters;
`materials.window` carves openings but places no glass (add it in polish);
floor 1 counts as guest rooms (there is no lobby contract).

If the reply is `{ok:false, code:"fit"}`: apply the numeric `suggestions`
(usually `room_dz` or `footprint_dz`), rerun the dry run. Never force values.

## Larger footprints — confirm first, then compose

Fit arithmetic is unchanged in v0.14.0: rooms still tile the interior
exactly, so `(footprint.dz − 2 − corridor_width) / 2` must be a whole
`room.dz` (43×23 with corridor 3 → 9, as above). The 43×23 run sits inside
the recommended envelope (footprint ≤256/side, room ≤64, corridor ≤16), so
v0.14.0 returns the same reply as v0.12.1 — no confirmation needed. One run
comfortably covers interior depth ≤ 16 + 2×64 = 144. Very long builds still
compose several planner sections stitched on a shared wall line; one giant
plan is not the tool for them.

Sizes beyond the recommended envelope return
`{ok:false, code:"needs_confirmation", beyond:[{param,value,recommended}]}`
— ask the user before re-calling with `confirm:true`; success then carries
the same list as `warnings[]`. Hard caps (1024/side, floors 256,
2,000,000 blocks) return `too_large`, and `confirm` cannot bypass them.

Example — the user asks for footprint 100×300:

| Turn | Content |
|---|---|
| User | "Build the harbor hotel, 5 floors, footprint 100×300." |
| You | `plan_layout {footprint:{dx:100,dz:300}, floors:5, corridor_width:4, room:{dx:14,dz:147}, window_spacing:10, …}` → `{ok:false, code:"needs_confirmation", beyond:[{param:"footprint.dz", value:300, recommended:256}, {param:"room.dz", value:147, recommended:64}]}` |
| You (to user) | "300 deep and 147-deep rooms are past the planner's recommended envelope. Proceed as one confirmed plan, or compose it from shorter sections?" |
| User | "Confirmed — one plan." |
| You | same call + `"confirm":true` → `{ok:true, ops, summary, warnings:[…]}` |

The example tiles — `(300 − 2 − 4) / 2 = 147` is whole — and
`window_spacing:10` keeps the 300-long sides at 30 windows (≤32 cap; spacing
3 would yield 100 and return `code:"fit"`). When the arithmetic does not
land whole, or a wall needs more than 32 window openings, compose sections
instead of forcing params.

## Step 2 — Apply (two options)

Option A — planner enqueues directly:

```json
plan_layout { "...": "same params as above", "apply": true, "session_id": "<id>" }
```

Option B — take `reply.ops` (96 ops ≤ 256) and add your own first-floor ops
in the same batch:

```json
apply_ops { "session_id": "<id>", "ops": [ /* the 96 ops from plan_layout, in order */ ] }
```

`plan_layout` ops are deterministic and ordered: slab, 4 outer walls,
2 corridor walls, 2×(cols−1) partitions, stair walls, 4 corner columns per
floor; roof slab last. Do not reorder them.

## Step 3 — Verify

`verify_plan` accepts the same returned ops (fill_box/wall_run/floor_slab are
expanded server-side; ids only, states ignored):

```json
verify_plan { "session_id": "<id>", "expected": { "ops": [ /* plan ops */ ] },
              "box": { "min": [196,60,196], "max": [238,85,218] } }
```

PASS → polish. FAIL → at most 10 mismatches; re-apply the missing cells with
one `apply_ops` and verify again. Read the interior with
`scan_region {detail:"palette"}` before adding furniture.

## Step 4 — Polish (exterior read + vignette)

The slab row (60) makes the interior feet level 61; outside ground top is 59
(feet 60). Add the entrance step band so the threshold is flush:

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "fill_box", "box": { "min": [216,60,195], "max": [218,60,195] },
    "block": "minecraft:quartz_block" },
  { "op": "set_block", "pos": [216,61,194], "block": "minecraft:oak_fence" },
  { "op": "set_block", "pos": [216,62,194], "block": "minecraft:lantern",
    "states": { "hanging": "false" } },
  { "op": "set_block", "pos": [218,61,194], "block": "minecraft:oak_fence" },
  { "op": "set_block", "pos": [218,62,194], "block": "minecraft:lantern",
    "states": { "hanging": "false" } },
  { "op": "replace_blocks", "box": { "min": [196,60,196], "max": [238,60,196] },
    "from": ["minecraft:white_concrete"], "to": "minecraft:smooth_stone" }
] }
```

The last op is a facade read fix: the ground-floor base row becomes a stone
plinth under the white walls. Mirror it on the other three outer walls if
the sightline includes them.

```json
spawn_armor_stand { "session_id": "<id>", "pos": [218,61,204], "pose": "standing",
                    "arms": true, "held_item": "minecraft:book", "rotation": 90 }
spawn_item_frame { "session_id": "<id>", "pos": [217,62,207], "facing": "south",
                   "item": "minecraft:map" }
```

Frame at the corridor wall plane z=207 (south face of the north room row);
concierge stands inside the third north room. One vignette per public room —
stop there, do not carpet the lobby.

## Step 5 — Evidence and close

```json
scan_region { "session_id": "<id>", "box": { "min": [196,60,196], "max": [238,85,218] },
              "detail": "both" }
capture_view { "session_id": "<id>", "mode": "ir" }
session_end { "session_id": "<id>", "keep_blocks": true }
```

Palette check: white_concrete, smooth_stone, quartz_block, glass + your two
polish ids. Anything else is a stray op. `session_end keep_blocks:true` keeps
the build and releases the footprint lock.
