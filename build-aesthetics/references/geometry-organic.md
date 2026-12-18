# Geometry for arbitrary angles and organic forms

mc-ai-mcp writes axis-aligned blocks (`fill_box`, `wall_run`, `set_block`).
Every non-orthogonal shape is therefore **voxelized into spans**. Do the math
on paper first, then place spans. Never assume 45°: slopes are rational runs
(e.g. 2:3, 3:5, 1:4) and curves are tables.

## The slice method (use for everything non-rectangular)

1. Pick a slice axis: `Y` for elevations/roofs/statues, `X` or `Z` for
   reliefs and hull profiles.
2. For each slice, compute the filled spans on the other axis from the
   reference profile or formula. Example: at `y=80`, the tower is filled from
   `x=-3..3` and `z=-3..3` (a 7x7 ring), so two `fill_box` runs per layer.
3. Round spans deterministically: `start=floor(center-half)`,
   `end=ceil(center+half)`; keep the same rule for every slice so layers align.
4. Apply slices in `apply_ops` (<=256 ops; a large fill is auto-chunked at
   2048 blocks, but split manually when >~262k blocks/op).
5. Check 4-8 sample blocks per slice group with `get_block`, and check the
   underside for support (see `ground-attach.md`).

## Arbitrary-angle lines and walls (not just 45°)

- A wall/road between `(x0,z0)` and `(x1,z1)` is a run per row/column:
  `x = x0 + round((z-z0) * dx/dz)`; the run length is the wall thickness.
- For `dx:dz = 3:7`, the offset pattern per z step is 0,0,1,1,1,2,2,...;
  do not force 1:1 steps. Any rational slope works.
- Thicken diagonals to 2-3 blocks; 1-wide diagonal walls read as a staircase.
- Cap diagonal edges with stairs/slabs to smooth the silhouette, but keep the
  structural run solid underneath (no floating caps).
- Curved roads: `x = center + A*sin(z*f)`; per-row span from the tangent
  width; add curbs with a second run offset by the half-width.

## Curves, arches, domes

- Circle radius `r`: half-width `w(y)=floor(sqrt(r*r - y*y))` for `y=0..r`.
  Use `w(y)+1` for an outer ring, `w(y)` for the inner hole. Rings of 2-3
  blocks read better than 1.
- Ellipse: `w(y)=floor(rx*sqrt(1-(y/ry)^2))`; cone/spire: radius decreases
  linearly per layer (e.g. 6,5,5,4,4,3,3,2,2,1); hemisphere/dome: same
  circle table in `Y`, or `w=floor(r*sqrt(1-(y/r)^2))`.
- Octagon: start as a circle, then chamfer corners by `0.29*r` blocks.
- **Gothic pointed arch**: two circular arcs with centers offset horizontally;
  build the arch ring (2-3 thick) along the arc, fill the spandrels above with
  wall blocks, and add a keystone. Flying buttresses are an arc path plus a
  vertical pier rooted in the ground.
- **Corbelled arch**: steps in 1 block per course — a 16-wide nave needs
  7 courses above the springing (`MineSpecs`). Do that sum before fixing the
  ceiling height, not after the headroom is gone.
- **Bridge cable**: parabola `y=a(x-h)^2+k`; place the cable per column and
  hang vertical rods every 2-4 blocks. Piers must reach the ground.
- Balloon/airship hull: ellipse slices in `X` and `Z`; ribs every 4-6 blocks;
  gondola attached to the hull. If floating was not requested, add a dock,
  mast, or pier (see ground-attach).

## Organic forms

- **Statue / face**: draw front and side silhouettes at the target scale.
  For each `y`, intersect the front span and the side span; carve the
  interior; add a 1-block surface-detail pass (cheeks, brow, hair). Tie the
  base into a rock plinth so the figure is supported.
- **Tree**: trunk is a 1-3 wide stepped path; branches are recursive short
  runs with decreasing width; canopy is 2-4 overlapping ellipsoids; roots
  flare 2-4 blocks into the ground. Never leave a canopy floating without a
  visible trunk/branch connection.
- **Cliff / rock**: derive per-column heights from `get_heightmap` plus a
  small deterministic noise; place stepped terraces, not a straight box.
  Use retaining walls for buildings cut into the slope; roots/vegetation at
  the base. Stop each course at a different height — one-block terraces in
  cobblestone, andesite and stone read as a cliff face; one flat course of
  stone reads as a wall (`MineSpecs`).
- **Ruins / broken arches**: delete spans from a full arch table; keep the
  remaining pieces connected to piers or ground.

## Silhouette and continuity checks

- After blockout, sample the outline with `get_block` at 8-12 points and, if
  the host supports vision, `capture_view` from two angles.
- `find_blocks` for the palette along the silhouette; a missing step or a
  single gap breaks the read.
- `scan_region` the joints between slices (y boundaries, zone seams) to catch
  off-by-one holes; fix in the same phase.
- Keep one coordinate frame for the whole build; re-anchoring mid-shape is
  the usual cause of "continues wrong after one pass".
