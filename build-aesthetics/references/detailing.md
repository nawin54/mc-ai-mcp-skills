# Detailing — the human tell pass

Blockout makes it correct; detailing makes it human. This pass runs only
after `verify_plan` passes on the massing. Detail placed on an unverified
blockout multiplies mismatches and burns budget.

## Where to spend detail

- The primary sightline (approach + entrance + one roofline feature), at
  roughly **one element per 3–4 blocks**.
- One "lived-in" corner per room. One, not every wall.
- Backs and hidden faces stay plain. Negative space is part of the read.

## The kit

| Element | Tool / id | Use |
|---|---|---|
| Railings / trim | `fill_box` of `minecraft:oak_fence` or wall blocks along edges | balconies, porch edges, path junctions |
| Fake hardware | one `minecraft:stone_button` (or wood) per 3–4 blocks at head height | facade rhythm, shutters, doors |
| Shutters | `minecraft:spruce_trapdoor`, `states:{half:"top", open:"false", facing:…}` | window sides, one pair per opening |
| Floor hatches | trapdoor flat at floor level | shops, kitchens, docks |
| Barrels/crates | `fill_box` `minecraft:barrel` clusters 2×2 or 1×2 at corners | stockrooms, docks, cellars |
| Banners | `minecraft:white_banner`, `states:{rotation:"8"}` | wall-hung beside doors; one per facade |
| Item frames | `spawn_item_frame {facing, item}` | maps in shops, tools in workrooms |
| Vignette stand | `spawn_armor_stand {pose, arms, held_item, rotation}` | guard posts, counters, reading corner |
| Mob flavor | `summon_mob {type}` with optional name | market stalls, stables, one per scene max |

## Composition of a vignette

One corner per room with exactly three layers:

1. **Vertical**: banner or framed map on the wall.
2. **Surface**: barrel, trapdoor hatch, or flower pot arrangement on the floor.
3. **Living**: armor stand or display entity with a pose and an item.

Three layers, not eight props. If a corner needs a caption to read, remove
elements until it reads without one.

## Entity rules

- Entity budget is 512/session shared across `spawn_armor_stand`,
  `spawn_display`, `spawn_item_frame`, and `summon_mob`.
- Every entity is tracked: `undo_last` reverts them, and
  `session_end(keep_blocks:false)` removes them. Test entities at the end of
  the detail wave, not mid-blockout.
- `spawn_display` needs the `entity_decor` capability (Java 1.20.2+). On
  Bedrock, use item frames and armor stands only.
- `spawn_item_frame` on Bedrock spawns an empty frame — acceptable as blank
  shutter decor, but do not rely on its contents.

## Repetition beats variety

- Pick ONE shutter color, ONE banner color (`minecraft:white_banner` unless a
  palette accent demands otherwise), ONE fence wood per build.
- Buttons: same material on every facade, same row. Their power is rhythm.
- Barrels always in the same orientation; mixed rotations read as debris.

## Detail checklist

- [ ] Massing verified before any detail op
- [ ] Sightline detail density ~1 element per 3–4 blocks
- [ ] Every window with shutters OR sill+lintel, not both randomly
- [ ] One vignette per room, three layers max
- [ ] One railing material, one banner color, one fence wood
- [ ] Buttresses/columns aligned to bay grid (never over glass)
- [ ] Wall-top/eave seam sealed (no air row)
- [ ] No test/scaffold blocks left (dirt/planks/lantern)
- [ ] Entities budget-checked; `scan_region palette` still matches palette doc
