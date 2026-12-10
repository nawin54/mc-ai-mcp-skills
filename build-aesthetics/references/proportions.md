# Proportions — numbers that stay consistent

Every recipe and example in this bundle uses this table. Do not invent local
variants; if a build needs different numbers, change them here first and
update every downstream file.

## Vertical stack (hand-authored builds)

| Element | Rows (y) | Tool |
|---|---|---|
| Pad solid top | 63 | `clear_foundation` + pad fill |
| Floor slab | solid 63–64 (`box.min.y:64`, `thickness:2`) | `floor_slab` |
| Walking feet level | 65 | — |
| Wall base | 65 | `wall_run from/to` at y 65 |
| Door opening | 65–66 (width 1) | `wall_run openings {type:"door", height:2}` |
| Window opening | 66–67 (height 2) | `wall_run openings {type:"window"}` |
| Wall top | 68 (height 4) | `wall_run height:4` |
| Ceiling deck | 69 | `fill_box` planks |
| Upper floor slab | top at 69+4 = 73 (`floor_height:4`) | `floor_slab` |

Rules:
- Door height ≤ wall height; window height + 1 ≤ wall height (the window sits
  one row above the wall base).
- `wall_run` openings count offsets from `from` toward `to`; door base row =
  wall base row, window base row = wall base + 1.
- Multi-floor stack: slab top rows 64, 68, 72, 76… (`floor_height:4`) or
  64, 69, 74… (`floor_height:5`). Keep one value per building.

## plan_layout stack (planner owns the geometry)

- `origin y` = first slab row (64 in all examples). Slab solid top at origin y;
  walls rise from the same row, so the door base row is the slab row.
  Use `door:{w:1,h:3}` with `floor_height:5` to get a 2-block walkable opening;
  `h:2` leaves a one-row crawl slot.
- Floor `f` slab row = `origin.y + f × floor_height`.
- Height = `floors × floor_height + (roof ? 1 : 0)`.
- Windows are 1 wide × 2 high, spacing 3 (`window_spacing`).

## Horizontal modules

| Module | Blocks | Where |
|---|---|---|
| Corridor | 3–4 wide | `plan_layout corridor_width` |
| Hotel room | 6–10 × 5–9 | `plan_layout room` |
| Cottage interior | 11–13 (15 footprint − 2 walls) | `wall_run` box |
| Door → first window | ≥2 | opening offsets |
| Corner pier | ≥2 | opening offsets / columns |

## plan_layout fit rules (memorize)

| Rule | Formula / value |
|---|---|
| Interior | `ix = footprint.dx − 2`, `iz = footprint.dz − 2`; both ≥3 |
| Depth | `iz = corridor_width + 2 × room.dz` exactly |
| Columns | `cols = floor(ix / room.dx)` ≥1; ≤32 |
| Door | `door.h ≤ floor_height`, `door.w ≤ room.dx` |
| Stair | `stair_core.dz ≤ room.dz`; core must overlap ≥1 room slot |
| Ops | `floors × (9 + 2×cols + stair?2:0) + roof?1:0` ≤256 |
| Extras | `door.w ≤ room.dx`; windows need `floor_height ≥ 3` (2-high window + 1) |

Worked example (golden fixture, verified): footprint 43×23, floors 5,
floor_height 5, corridor 3, room 10×9, stair 5×5 `nw`, roof true →
`rooms_per_floor 7`, `total_rooms 35`, `ops_count 96`, `height 26`,
`blocks_estimate 12472` with the fixture's default `door.h:2` (12466 with
`door.h:3` for walkable doors — the recipe uses h:3).
Full recipe in `recipes/hotel-5f.md`.

## Sight line and reach

- Player reach ≈ 5 blocks: interactive details (buttons, frames, signs) go on
  the lower 2 rows of walls, not above y = feet + 3.
- Ceiling below 4 clear blocks reads as basement; above 6 reads as hall.
- Towers: width:height ≈ 1:2 to 1:4 for readable landmarks; beyond 1:5 it
  becomes a needle and loses the top silhouette.
