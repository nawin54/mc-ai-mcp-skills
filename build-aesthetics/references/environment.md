# Environment — sit the build into the world

A building that ignores its terrain reads pasted-in. The environment pass is
cheap (a few dozen ops) and is the difference between "a model" and "a place".

## Site selection (recon, before session_start)

- `get_heightmap` with `scale` 16–32 over the candidate area. Choose a site
  where the build footprint spans **≤2 blocks** of height variance.
- Prefer a gentle rise (1–2 blocks) at the entrance side; it gives a free
  doorstep. A 6-block cliff under one corner means pick another site or a
  terraced plinth, not extra foundation walls.
- Check water/lava flags from `scan_region` if the site is ambiguous. Building
  over water needs piles; do not discover this during the wall pass.

## clear_foundation is a carve, not a sculpt

`clear_foundation` sets air from `region.min.y − depth` up to `region.max.y`
inside the region. It does not level or fill. So the correct usage is:

1. `clear_foundation` over the build footprint (not the whole extent) with
   `region.min.y` = site row (64) and `depth` 2–3 to cut through bumpy ground.
2. Immediately lay the floor `floor_slab` (`box.min.y:64`, `thickness:2`) over
   the same footprint — the slab fills the carve back to pad level (solid top
   at 64).
3. The result: interior pad flush at feet level 65, with exterior ground top
   still at 63 outside the footprint.

Never run `clear_foundation` over the full session extent; it creates a crater
ring around the build that the floor slab does not cover.

## Transition ring (the anti-paste tell)

Around the footprint, replace the first 1–3 blocks of ground with a coarser
mix, outside the foundation:

```json
{ "op": "replace_blocks",
  "box": { "min": [198, 63, 198], "max": [216, 63, 216] },
  "from": ["minecraft:grass_block"],
  "to": "minecraft:coarse_dirt" }
```

then shape corners with `minecraft:andesite` and `minecraft:mossy_cobblestone`
patches (2–4 blocks, irregular) and scatter 3–6 `minecraft:gravel` cells.
Keep the band irregular; a perfect 1-block rectangle is another generated tell.

## Paths

- Worn trail: `replace_blocks` `minecraft:grass_block` → `minecraft:dirt_path`
  at ground row y=63, 2–3 wide near the entrance, 1–2 wide away. Curve it:
  jog one cell every 5–8 blocks.
- Curb: solid border at site row y=64 (raised) or y=63 (flush). Pick one and
  keep it for the whole settlement. Raised curbs read better from player eye
  height and hide path/dirt seams.
- Junctions: 3×3 plaza cell of `minecraft:cobblestone` or `minecraft:andesite`
  at each path meeting; place the lighting post on the plaza, not in the path.

## Foliage (cluster, don't sprinkle)

- Trees: 2–3 leaf ids per scene (`minecraft:oak_leaves`,
  `minecraft:azalea_leaves`, `minecraft:dark_oak_leaves`), trunk
  `minecraft:oak_log` / `minecraft:dark_oak_log`. One species mass per region,
  not one of each per tree.
- Bushes: 1–2 block leaf clumps at foundation corners and beside doors —
  foliage should overlap the architecture, not sit politely beside it.
- Vines (`minecraft:vine` with `states`) on one wall of old buildings only;
  a fully vine-covered facade hides all your depth work.
- Flowers: patches of 4–8 of the same flower near path edges and under trees;
  single flowers everywhere read as sprinkles.

## Water and ground cover

- Pond edge: replace the rim with `minecraft:gravel`/`minecraft:sand` in a 1–2
  block band, then `minecraft:seagrass` inside if the adapter supports it.
- Grass tufts: skip. Minecraft's own grass noise is enough; adding tall grass
  over an AI build is a common tell of trying too hard.

## Environment checklist

- [ ] Footprint spans ≤2 blocks of height; entrance on the gentle side
- [ ] `clear_foundation` footprint-only, followed by a `floor_slab`
- [ ] Transition ring irregular, 1–3 blocks wide
- [ ] Path curved, curbed, junction plazas
- [ ] One foliage species mass per region; bushes overlap corners
- [ ] `scan_region detail:"height"` confirms no crater around the pad
