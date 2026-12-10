# Recipe — harbor watchtower (vertical stack, 9×9, 4 storeys)

Towers test vertical discipline: repeated plans, aligned openings, and a top
that reads from 64+ blocks. Session: `harbor-tower`, `origin [192,63,192]`,
`extent {dx:24,dy:36,dz:24}` → x/z 192..215, y 63..98. Tower footprint
x/z 199..207 (9×9), storey height 5 (4 clear rows), 4 storeys.

## Vertical plan

| Element | Rows (y) |
|---|---|
| Floor slab top (ground) | 64 (`thickness:2` fills 63–64) |
| Storey 1 walls / feet | 65–69 / 65 |
| Deck 2 slab top | 70 |
| Storey 2 walls | 71–75 |
| Deck 3 slab top | 76 |
| Storey 3 walls | 77–81 |
| Deck 4 slab top | 82 |
| Storey 4 walls | 83–87 |
| Top deck slab | 88 |
| Parapet row / merlons | 89 / 90 |

All storeys share the same 9×9 plan and the same opening offsets — that
repetition is what makes a tower read as designed.

## Step 1 — Core stack (one apply_ops call, 34 ops)

```json
apply_ops { "session_id": "<id>", "ops": [
  { "op": "clear_foundation",
    "region": { "min": [199,64,199], "max": [207,74,207] }, "depth": 2 },
  { "op": "floor_slab", "box": { "min": [199,64,199], "max": [207,64,207] },
    "material": "minecraft:stone_bricks", "thickness": 2 },

  { "op": "wall_run", "from": [199,65,199], "to": [207,65,199], "axis": "x",
    "height": 5, "material": "minecraft:stone_bricks",
    "openings": [ { "offset": 4, "width": 1, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [199,65,207], "to": [207,65,207], "axis": "x",
    "height": 5, "material": "minecraft:stone_bricks",
    "openings": [ { "offset": 4, "width": 1, "height": 2, "type": "door" } ] },
  { "op": "wall_run", "from": [199,65,199], "to": [199,65,207], "axis": "z",
    "height": 5, "material": "minecraft:stone_bricks",
    "openings": [ { "offset": 4, "width": 1, "height": 2, "type": "window" } ] },
  { "op": "wall_run", "from": [207,65,199], "to": [207,65,207], "axis": "z",
    "height": 5, "material": "minecraft:stone_bricks",
    "openings": [ { "offset": 4, "width": 1, "height": 2, "type": "window" } ] }
] }
```

Repeat the same four `wall_run` entries at `from.y`/`to.y` = 71, 77, 83
(upper storeys use windows only, no door), and add the deck slabs:

```json
  { "op": "floor_slab", "box": { "min": [199,70,199], "max": [207,70,207] },
    "material": "minecraft:stone_bricks" },
  { "op": "floor_slab", "box": { "min": [199,76,199], "max": [207,76,207] },
    "material": "minecraft:stone_bricks" },
  { "op": "floor_slab", "box": { "min": [199,82,199], "max": [207,82,207] },
    "material": "minecraft:stone_bricks" },
  { "op": "floor_slab", "box": { "min": [199,88,199], "max": [207,88,207] },
    "material": "minecraft:stone_bricks" }
```

Storey 4 walls sit at 83–87 and the top deck at 88 — the deck row is one
above the last wall row, unlike the planner's shared-row convention.

## Step 2 — Quoins and battlements (same batch or a second one)

Corner quoins: 4 accent columns through the full height (writes after the
walls, so they win):

```json
  { "op": "fill_box", "box": { "min": [199,65,199], "max": [199,88,199] },
    "block": "minecraft:deepslate_bricks" },
  { "op": "fill_box", "box": { "min": [207,65,199], "max": [207,88,199] },
    "block": "minecraft:deepslate_bricks" },
  { "op": "fill_box", "box": { "min": [199,65,207], "max": [199,88,207] },
    "block": "minecraft:deepslate_bricks" },
  { "op": "fill_box", "box": { "min": [207,65,207], "max": [207,88,207] },
    "block": "minecraft:deepslate_bricks" }
```

Parapet: solid ring at y=89, merlon row at y=90 with holes at the even
offsets (one op per side, holes ≤16):

```json
  { "op": "fill_box", "box": { "min": [199,89,199], "max": [207,89,199] },
    "block": "minecraft:stone_bricks" },
  { "op": "fill_box", "box": { "min": [199,90,199], "max": [207,90,199] },
    "block": "minecraft:stone_bricks",
    "holes": [ { "min": [200,90,199], "max": [200,90,199] },
               { "min": [202,90,199], "max": [202,90,199] },
               { "min": [204,90,199], "max": [204,90,199] },
               { "min": [206,90,199], "max": [206,90,199] } ] }
```

Repeat the two parapet ops for the south (z=207), west (x=199), east (x=207)
edges — 8 ops total. Corners fill twice; same material, no seam.

## Step 3 — Verify the stack

```json
verify_plan { "session_id": "<id>", "expected": {
  "ops": [
    { "op": "floor_slab", "box": { "min": [199,64,199], "max": [207,64,207] },
      "material": "minecraft:stone_bricks", "thickness": 2 },
    { "op": "wall_run", "from": [199,65,207], "to": [207,65,207], "axis": "x",
      "height": 5, "material": "minecraft:stone_bricks",
      "openings": [ { "offset": 4, "width": 1, "height": 2, "type": "door" } ] }
  ] },
  "box": { "min": [198,63,198], "max": [208,90,208] } }
```

Then `get_block` one merlon gap and one merlon cell:
`[200,90,199]` must be air, `[201,90,199]` must be stone_bricks.

## Step 4 — Polish

- Doorstep flush: `fill_box` `minecraft:stone_bricks` at [203,64,208]
  (door x = 199+4 = 203; outside site row 64) — same trick as `recipes/house.md`.
- Door halves: two `set_block` entries at [203,65,207] and [203,66,207]
  (`half:"lower"`/`"upper"`, `facing:"north"`).
- Lighting: one hanging lantern per storey attached under each deck at
  [203,69,203], [203,75,203], [203,81,203], [203,87,203] with
  `states:{hanging:"true"}` — row ceiling − 1, so the deck block above
  supports the hook.
- Sightline: `spawn_item_frame` on the interior wall of storey 4 for a view
  marker; keep storey interiors nearly empty — the tower reads from outside.

## Step 5 — Close

```json
scan_region { "session_id": "<id>", "box": { "min": [198,63,198], "max": [208,91,208] },
              "detail": "both" }
capture_view { "session_id": "<id>", "mode": "ir" }
```

Expected palette: stone_bricks, deepslate_bricks, plus door/lantern/frame
ids. Storey count and merlon rhythm should match the plan table above; if a
merlon is missing, one `get_block` per suspect cell finds it cheaper than a
re-scan.
