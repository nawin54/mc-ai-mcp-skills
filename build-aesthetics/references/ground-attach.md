# Ground attachment — default rule and checks

**Default: every structure is attached to the ground.** Floating is allowed
only when the user explicitly asks for a floating/sky structure (or names a
specific floating site). "I want it to look cool" is not permission to float.

## Pre-build site survey (mandatory)

1. `get_heightmap` + `scan_region` over the whole footprint (and 2-3 blocks
   beyond it). Record min/max ground height per edge.
2. If the footprint palette contains non-air blocks that are not your own
   session (buildings, paths, farms), **ask the user before replacing them**.
3. Choose one base datum. On slopes, use a plinth/terrace rather than
   averaging: the structure sits on a cut/fill platform, never on air.
4. Check water/lava flags. Building over water requires an explicit island or
   piles; ask first if the user did not request it.

## Foundations that read as grounded

- Clear/level with `clear_foundation` or `fill_box` stone under the whole
  footprint, 2-4 layers deep; extend 1 block beyond walls (footing).
- Columns/walls get a continuous footing run; do not spot-support them.
- On slopes: stepped retaining walls or terraces on the downhill side; the
  uphill side is cut into the hill (no gap behind the wall).
- Bridges/arches: piers reach the ground/water bed; abutments are embedded
  2+ blocks into both banks.
- Trees: roots flare into the ground; statues: rock plinth; airships: dock,
  mast, or mooring unless floating is requested.

## Anti-floating verification (after each phase)

1. Sample `get_block` at `y-1` under the outer corners, overhangs, balconies,
   arches, and any decoration wider than 1 block.
2. Walk the perimeter with `find_blocks` for the foundation material; a gap
   in the footing line is a floating risk.
3. `scan_region` the lowest 3 layers of the build: expected foundation blocks
   should cover the full footprint, not islands.
4. Remove or support anything that fails: add a pillar, wall, bracket, chain,
   or root. A 1-block cosmetic float is still a fail unless the user asked for
   a magic/floating theme.
5. Eave/soffit seam: check the row between wall top and roof/eave — no
   1-block air gap; overhangs need upside-down stairs, bottom slab, full block
   or cornice. `verify_plan` is id-only, so inspect with `get_block`/
   `scan_region`/`capture_view`.

## When the user asks for floating

- Confirm the exception in one sentence before building.
- Still add believable anchors when the style allows: chains, energy beams,
  docks, or a carved underside; a floating slab with a flat bottom reads as a
  bug.
- For a **sky/floating island** specifically: prefer ocean or low elevation
  (survivable fall + room under the build limit), keep the outline irregular,
  and taper a thick dirt/stone underside into a rock/root keel with hanging
  vines — see `style-atlas.md` §28.
- Record the exception in the final report (what floats and why).
