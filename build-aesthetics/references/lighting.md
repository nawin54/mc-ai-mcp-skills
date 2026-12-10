# Lighting — let the walls glow, not the lamps

Lighting is the difference between a screenshot build and a playable one.
Two goals: read at night, and never see the fixture that does the work.

## Placement rhythm

- One fixture every **6–8 blocks** along paths, corridors, and eaves.
  Consistent spacing matters more than fixture choice.
- Interior rooms: one central fixture per room, or two on opposite wall rows
  for 9+ wide halls. Corners stay dim — that is correct.
- Entrances: light the door from both sides one row above the door lintel,
  never overhead in the approach sightline.
- Stairs and level changes: light the landing, not the flight. Shadows on
  stairs read as depth; a lamp over each step reads as a runway.

## Hiding the fixture

| Trick | Build |
|---|---|
| Under-eave lantern | `minecraft:lantern` with `states:{hanging:"true"}` at y=68 under the eave ring |
| Recessed light | `set_block` a light source behind a stair/slab pocket, facing the room |
| Canopy lamp | lantern inside a leaf cluster above a path junction |
| Floor lamp | `minecraft:lantern` on a 1-block `fence` post at y=64 — the one place a visible fixture is correct |

Confirm the exact light-block id with `search_registry {kind:"block",
query:"light"}` — ids differ across Java/Bedrock adapters. Never hardcode
`minecraft:light_block` without confirming the adapter supports it.

## Night readability

- Walkable floors and paths need light level 8+ everywhere a player walks at
  night. Spawn-proofing (level 0 mob blocks) is a bonus, not the goal.
- Check `get_world_state`; if it is day, note the assumption and do the
  night review only if the host can set time. Do not waste a `capture_view`
  on a daylight exterior review.
- Exterior landmark builds: one `capture_view {mode:"ir"}` after the lighting
  wave is enough; the digest shows applied vs queued, not brightness. For
  actual night look, a `topdown_png` once at the end is the budget.

## Lighting pass recipe (as ops)

Pad top y=63, posts on site row y=64. Every 7 blocks along the approach:

```json
{ "op": "fill_box", "box": { "min": [199, 64, 202], "max": [199, 64, 202] },
  "block": "minecraft:oak_fence" }
```
then the lantern one row above:
```json
{ "op": "set_block", "pos": [199, 65, 202], "block": "minecraft:lantern",
  "states": { "hanging": "false" } }
```

Batch a full avenue as `apply_ops` entries; each entry is journaled
separately for `undo_last`, but `set_block` entries still consume the
fine-edit quota (512/session) even inside a batch. When a run is longer than
a handful of posts, prefer `fill_box` strips (posts via fence blocks need
`set_block` anyway) and budget the quota up front.

Do not light back faces that are never seen at night. Spend the ops on the
approach, the entrance, and the corridor spine.

## Common mistakes

- Torch spam every 2 blocks: reads as a construction site.
- Lantern floating with no support block: check adjacency, especially under
  eaves where `hanging:true` needs a block above.
- Lighting the roof but not the door: the approach is the sightline.
- Mixed fixtures (torch + lantern + sea lantern) on one facade: pick one.
