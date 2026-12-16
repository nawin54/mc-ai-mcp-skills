# Reference-to-build — screenshots into voxel plans

Owners often bring screenshots (not world files). Treat them as **design
briefs**, not blueprints: match silhouette, proportion, palette and hero
motifs; do not promise pixel-for-pixel or 1:1 reproduction.

## 1. Read the reference

Write down (or ask the host to describe):

- Style family: gothic / asian-roof / steampunk / organic / ruin / modern.
- Silhouette: total height : width, number of masses, spires/arches/roof tiers.
- Setting: cliff, water, floating islands, city around it; note what touches
  the ground.
- Palette: 3-5 base block families + 1 accent; note trim and emissive blocks.
- Hero motifs (pick 3): e.g. pointed arch, flying buttress, tiered roof,
  lantern chain, carved face, tree canopy, bridge span.
- Texture density: which areas are detailed vs plain (usually 1-2 faces only).

## 2. Scale and site

- Choose a footprint that fits one session (<=256x128x256) and the block
  budget. For a showcase, 80x80 to 160x160 is enough; a full reference scene
  can be split into zones.
- Map the reference height to blocks (1 block ~1 m). If the image is a
  perspective screenshot, use ratios between masses, not absolute pixels.
- Survey the site (`get_heightmap`, `scan_region`) and pick the base datum.
  Default to **ground-attached** (see `ground-attach.md`); floating only if
  asked.

## 3. Slice plan (paper first)

- Front and side elevations as span tables per `Y` (see
  `geometry-organic.md`). For each layer list the filled runs you will place.
- Mark arches, roofs, spires, bridges as separate slice groups; each group
  should be one `apply_ops` phase.
- Keep one coordinate frame and one y datum for all groups; write the zone
  anchor down and reuse it.

## 4. Blockout and compare

1. Build foundations and the main masses only (no windows/trim).
2. Check 8-12 outline points with `get_block`; use `capture_view` from a
   matching angle if vision is available.
3. Compare with the reference on: silhouette ratio, mass count, roof pitch,
   hero motifs, and ground contact. List the 3 biggest mismatches.
4. Fix the blockout before any detail. Detail cannot rescue wrong massing.

## 5. Detail pass

- Apply the reference palette in layers: base -> structural trim -> accent.
- Add the hero motifs at full scale (arch rings, roof tiers, lantern chains,
  branch canopy), then stop; do not fill every surface.
- Light every 6-8 blocks along paths, eaves, and bridge decks; hide fixtures.
- Add 1-2 vignettes (statue, stall, lantern post) only on the main sightline.

## 6. Final checks

- Attachment: sample `y-1` under overhangs/arches/balconies; no floaters
  (unless explicitly requested).
- Continuity: seams between slice groups and zones; `scan_region` the joins.
- Seams: wall-top <-> roof/eave has no 1-block air row; buttresses sit on
  solid wall between windows (bay rhythm), not over glass.
- Cleanup/connectivity: no test/scaffold blocks (dirt/planks/lantern) left;
  wall/fence runs connected (no isolated posts).
- Palette: `find_blocks` the accent and foundation; counts should match the
  plan, not random patches.
- Report what matches the reference, what was abstracted, and any exception
  (floating, site replacement, palette substitution).

## Limits to state up front

- MCP tools are axis-aligned; curves/angles are stepped spans, so a statue or
  arch reads at normal viewing distance but not as a smooth mesh.
- No external map/schematic import: rebuild from the screenshot's math, or
  use a template the owner saved in-world.
- Perspective screenshots cannot be reproduced exactly; match proportions and
  motifs. Ask the owner which 2-3 features matter most if the image is
  ambiguous.
