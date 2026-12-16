# Depth and layering — stop building cardboard

Flat facades are the second-largest AI tell after symmetry. Real buildings
have planes: windows recessed, roofs overhanging, columns proud. In Minecraft
that means one block of relief, repeated consistently.

## The one-block relief kit

| Move | How | Effect |
|---|---|---|
| Recessed window | Carve opening 1 deep with `wall_run`/`fill_box.holes`; set glass at the *inner* face, frame at the outer | Shadow line around every window |
| Projecting column | `fill_box` 1×wall-height×1 at corners and every 6–8 blocks | Vertical rhythm, corner weight |
| Plinth | floor `thickness:2` + one proud row of darker block at y=64 | Grounds the building against terrain |
| Eave overhang | ceiling deck at y=69, eave ring `fill_box` slabs at y=69 extending 1 block past walls | Roof shadow line on the facade |
| Recessed door | Door opening carved 1 deep; threshold block at the site row (y=64) | Human-scale entry, natural doorstep |

Keep every relief move to **one** block. Two-block insets read as alcoves and
break the facade rhythm unless they are deliberate balconies.

## Opening construction (the frame, not the hole)

A window is not a hole in glass. Build it as: sill + glass + lintel.

- Sill: `minecraft:stone_brick_slab` (`type:"bottom"`) or a stair with
  `half:"bottom"`, `facing` into the room, one row below the opening.
- Glass: `minecraft:glass_pane` preferred (`minecraft:glass` for hotel scale);
  panes inside the wall plane, not proud of it.
- Lintel: stair or full block one row above; on the accent material, one
  block wider than the opening on each side.
- Shutters (timber palettes): `minecraft:spruce_trapdoor` on both sides of
  the opening, `half:"top"`, `open:"false"`.

The frame can be done in a polish wave: the blockout carves openings, the
detail wave adds sills/lintels with `set_block` (quota 512 — frames add up;
batch them as `apply_ops` entries, which journal per op but spend no
`set_block` quota when using `fill_box` for runs).

## Bay rhythm and offsets

Define the bay grid before placing any facade element: pier width + window
width + solid gap (e.g. `pillar 1b -> solid wall 1-2b -> window 2-3b ->
solid wall 1-2b -> pillar 1b`). Buttresses, columns and pilasters must sit on
the solid wall between windows — never over glass. If a buttress lands on a
window, shift the window 1 block, pair windows flanking the column, or use a
pilaster/wall/fence instead. `verify_plan` checks ids only; confirm offsets
with `get_block`/`scan_region`/`capture_view`.

## Layering order (back to front)

1. Structural wall plane (wall base row 65, height 4).
2. Recessed glazing 1 block in.
3. Frames: sills, lintels, shutters — proud by 0 or +1.
4. Columns/pilasters proud by 1.
5. Eaves/overhang proud by 1 beyond the wall plane, at ceiling row 69.
6. Applied decoration (banners, buttons, vines) on top of the most proud plane.

Never put decoration on the recessed plane; it disappears into shadow.

## Roof layering

- Layer 1: ceiling deck (`fill_box` planks, y=69).
- Layer 2: eave ring, `slab type:"top"` at y=69 around the deck, overhang 1.
- Layer 3: gable/hip above y=69 made of stair runs — `stone_brick_stairs`
  or `dark_oak_stairs` with `facing` alternating per ring.
- Chimney: 2×2 `fill_box` column through the roof, +2 above the ridge, cap
  with a `slab type:"top"` and one `campfire` only if smoke is wanted.

Ridge lines should meet the gable exactly; a 1-block gap at the ridge is the
most visible error in small builds. Check with `get_block` at the peak cells.

## Depth checklist

- [ ] Every window recessed 1, with sill and lintel
- [ ] Corners have columns or 2+ block piers
- [ ] Eave overhang ≥1 on all sightline faces
- [ ] Plinth row visible at the ground line (y=64)
- [ ] No applied decoration on recessed planes
- [ ] Buttresses/columns on solid wall between windows (no glass overlap)
- [ ] Wall/fence runs connected (no isolated posts)
- [ ] Wall-top <-> roof/eave seam sealed (no 1-block air row)
- [ ] Ridge cells verified with `get_block`
