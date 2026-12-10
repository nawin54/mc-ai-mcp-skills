# Recipe — harbor cottage (hand-authored blockout, 15×15)

End-to-end single-storey cottage with the shared site numbers from
`references/workflow-loop.md`: ground top y=63, site row y=64, floor top y=64,
wall base y=65, door rows 65–66, windows 66–67, ceiling y=69.

Session: `harbor-cottage`, `origin [192,63,192]`, `extent {dx:32,dy:16,dz:32}`
→ world x/z 192..223, y 63..78. Cottage occupies x/z 200..214.

## Step 0 — Recon

```json
get_heightmap { "session_id": "<id>", "region": { "min": [196,63,196], "max": [220,78,220] }, "scale": 16 }
search_registry { "kind": "block", "query": "spruce" }
session_start { "name": "harbor-cottage", "origin": [192,63,192], "rotation": 0,
                "extent": { "dx": 32, "dy": 16, "dz": 32 } }
```

If the heightmap shows >2 blocks of variance under the footprint, move the
site 5–8 blocks rather than raising the foundation.

## Step 1 — Blockout (one apply_ops call, 11 ops)

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "clear_foundation",
    "region": { "min": [200,64,200], "max": [214,70,214] }, "depth": 3 },
  { "op": "floor_slab", "box": { "min": [200,64,200], "max": [214,64,214] },
    "material": "minecraft:spruce_planks", "thickness": 2 },

  { "op": "wall_run", "from": [200,65,200], "to": [214,65,200], "axis": "x",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 5,  "width": 1, "height": 2, "type": "door" },
                  { "offset": 1,  "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [200,65,214], "to": [214,65,214], "axis": "x",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 3,  "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [200,65,200], "to": [200,65,214], "axis": "z",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 4,  "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [214,65,200], "to": [214,65,214], "axis": "z",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 4,  "width": 2, "height": 2, "type": "window" },
                  { "offset": 10, "width": 2, "height": 2, "type": "window" } ] },

  { "op": "fill_box", "box": { "min": [200,69,200], "max": [214,69,214] },
    "block": "minecraft:spruce_planks" },
  { "op": "fill_box", "box": { "min": [199,69,199], "max": [215,69,199] },
    "block": "minecraft:spruce_slab", "states": { "type": "top" } },
  { "op": "fill_box", "box": { "min": [199,69,215], "max": [215,69,215] },
    "block": "minecraft:spruce_slab", "states": { "type": "top" } },
  { "op": "fill_box", "box": { "min": [199,69,199], "max": [199,69,215] },
    "block": "minecraft:spruce_slab", "states": { "type": "top" } },
  { "op": "fill_box", "box": { "min": [215,69,199], "max": [215,69,215] },
    "block": "minecraft:spruce_slab", "states": { "type": "top" } }
] }
```

Why these numbers: `clear_foundation` carves the interior only (footprint
200..214), and the `thickness:2` slab refills it to solid y 63–64. Walls are
4 high on base row 65; door offset 5 sits at the 1/3 line (x=205); windows
stay on the 3-ish rhythm (offsets 1/10, 3/10, 4/10). The ceiling deck is at
y=69; the eave ring is the same row, 1 block proud on every side.

## Step 2 — Verify before detailing

```json
verify_plan { "session_id": "<id>", "expected": [
  { "op": "floor_slab", "box": { "min": [200,64,200], "max": [214,64,214] },
    "material": "minecraft:spruce_planks", "thickness": 2 },
  { "op": "wall_run", "from": [200,65,200], "to": [214,65,200], "axis": "x",
    "height": 4, "material": "minecraft:stripped_spruce_log",
    "openings": [ { "offset": 5, "width": 1, "height": 2, "type": "door" } ] }
] }
```

PASS → Step 3. FAIL → fix at most 10 mismatches with one `fill_box`/`wall_run`
patch, re-verify.

## Step 3 — Detail wave (door, roof, shutters, threshold)

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "fill_box", "box": { "min": [205,64,199], "max": [205,64,199] },
    "block": "minecraft:stone_bricks" },
  { "op": "set_block", "pos": [205,65,200], "block": "minecraft:spruce_door",
    "states": { "facing": "south", "half": "lower", "hinge": "left" } },
  { "op": "set_block", "pos": [205,66,200], "block": "minecraft:spruce_door",
    "states": { "facing": "south", "half": "upper", "hinge": "left" } },

  { "op": "fill_box", "box": { "min": [199,70,199], "max": [215,70,201] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "south", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,70,213], "max": [215,70,215] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "north", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,71,201], "max": [215,71,203] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "south", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,71,211], "max": [215,71,213] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "north", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,72,203], "max": [215,72,205] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "south", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,72,209], "max": [215,72,211] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "north", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,73,205], "max": [215,73,207] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "south", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,73,207], "max": [215,73,209] },
    "block": "minecraft:dark_oak_stairs", "states": { "facing": "north", "half": "bottom" } },
  { "op": "fill_box", "box": { "min": [199,74,207], "max": [215,74,207] },
    "block": "minecraft:dark_oak_planks" }
] }
```

The threshold block at [205,64,199] matches the interior floor top (64), so
feet level is 65 on both sides — no door lip. Roof bands overlap by one row
(each higher band starts where the lower band ends) so every step has a
block underneath; the ridge row sits above the last pair of bands.

## Step 4 — Polish (approach, lighting, vignette)

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "replace_blocks", "box": { "min": [203,63,192], "max": [207,63,199] },
    "from": ["minecraft:grass_block"], "to": "minecraft:dirt_path" },
  { "op": "fill_box", "box": { "min": [202,64,192], "max": [202,64,199] },
    "block": "minecraft:cobblestone" },
  { "op": "fill_box", "box": { "min": [208,64,192], "max": [208,64,199] },
    "block": "minecraft:cobblestone" },
  { "op": "set_block", "pos": [202,64,196], "block": "minecraft:oak_fence" },
  { "op": "set_block", "pos": [202,65,196], "block": "minecraft:lantern",
    "states": { "hanging": "false" } },
  { "op": "set_block", "pos": [202,66,201], "block": "minecraft:spruce_trapdoor",
    "states": { "facing": "west", "half": "top", "open": "false" } }
] }
```

```json
spawn_item_frame { "session_id": "<id>", "pos": [209,66,201],
                   "facing": "north", "item": "minecraft:map" }
spawn_armor_stand { "session_id": "<id>", "pos": [209,65,210], "arms": true,
                    "pose": "standing", "held_item": "minecraft:iron_sword",
                    "rotation": 270 }
```

One lantern post mirrors on x=208 (add the same two `set_block` entries).
Shutters repeat on both sides of each window — budget them (2 per window,
8 windows = 16 `set_block` calls, still far under the 512 quota).

## Step 5 — Final evidence

```json
scan_region { "session_id": "<id>", "box": { "min": [196,63,196], "max": [218,78,218] },
              "detail": "both" }
get_block  { "session_id": "<id>", "pos": [205,74,207] }
capture_view { "session_id": "<id>", "mode": "ir" }
```

Expected palette: spruce planks/logs, dark oak roof, stone bricks threshold,
cobblestone curb, dirt path. Any other id means a stray op — find it with
`get_block` and `replace_blocks` it out.
