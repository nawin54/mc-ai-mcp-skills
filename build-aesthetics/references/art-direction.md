# Art direction — build like an architect, not a grid filler

The difference between a generated build and a designed one is **intent at the
right scale**: detail sized to the volume, structure that could stand up,
and a composition that is not just symmetry. Run this pass before detail and
again before the final report.

## 1. Scale and detail density

- **Match detail to volume.** A 30-block-high hall cannot be lit by a grid of
  single 1-block lanterns — they read as dots. Use chandelier clusters,
  chains, beams/corbels, hanging lantern groups, or hidden light blocks.
- **2+ block wall depth** on large castles: recess windows 1-2, add
  sill/lintel/arch/window trim; a bare rectangular cut in a 1-block wall
  reads flat and repetitive.
- **Floor patterns**: plank runs alone read cheap in big rooms. Add borders,
  inlays (jade/dark prismarine), checker/parquet bands, runners, and rugs;
  keep the pattern legible from the room's main sightline.
- **Furnishing density vs room volume**: an empty hall with one bookshelf row
  and one table looks unfinished. Give each room a focal zone (throne, altar,
  table, bed, enchanting dais) plus secondary vignettes.
- **Avoid copy-paste bays**: vary pilasters, banners, window groups, and
  accents; repetition should be a rhythm, not a stamp.

## 2. Structural plausibility

- **Balconies/overhangs need support**: corbels, brackets, joists, pillars or
  beams under the slab/overhang. A floating slab with hanging fence posts
  reads as scaffolding, not a castle balcony.
- **No glass as floor/ceiling** (except a deliberate skylight): floor and
  ceiling planes use solid materials (planks, stone, slabs, stairs). Glass is
  for windows; a glass floor between stories looks impossible and cuts across
  window openings from outside.
- **Check from outside and below**: after adding floors/decks, inspect the
  exterior wall/window alignment; a new floor line must not slice through the
  middle of a window or leave a blind wall.
- **Entrance and back doors must be walkable** before decorating: remove any
  retained old wall segments, verify doorways/openings from outside to
  inside, and check the service/back door too.
- **Entrance hierarchy**: the main entrance belongs at the primary front
  architectural bay (under the balcony/central arch, with approach stairs and
  porch). Never relocate the main entrance to the rear as a quick square
  hole; a back/service door is secondary, smaller and discreet. Keep the
  front/back hierarchy readable from outside.
- A portal needs a real frame: arched recess, lintel/trim, door leaves or
  portcullis, threshold/steps; a dark empty opening reads as a hole. The
  back/service door must not cut through the window rhythm or lack
  frame/steps/overhang.
- **Material coherence**: railings/fences/trim match the palette (dark oak
  with dark oak, deepslate with deepslate); bright oak against dark stone/wood
  reads as a different building.

## 3. Asymmetry and organic variation

- **Beauty is not symmetry alone.** Perfect 1:1 gables, identical roof tiers,
  and evenly spaced gold blocks look mathematical/toy-like.
- Vary the roof silhouette: dormers, chimneys, different slopes, a broken
  gable, a side turret, a finial/spire ornament instead of a raw gold block.
- Offset masses and bays deliberately; let one wing be taller/wider; add a
  small annex, stair turret, or buttress cluster to break the envelope.
- Keep coherence: asymmetry should read as a design choice, not random noise.

## 4. Themed functional blocks

- **Enchanting area**: keep the mechanics valid (15+ bookshelves within 2
  blocks horizontally and 0-1 vertically of the table, 1-block gap, no
  blocking blocks), then decorate: raised dais, purple stained-glass inlay or
  runic path, crying obsidian/amethyst accents, candles/end rods, lectern,
  carpet. It should read as a magical workshop, not a default starter ring.
- **Armory/storage/treasury**: chests, barrels, racks, armor stands with
  complete armor sets, item frames with weapons/treasure; add labeled
  partitions and enough light to read the contents.
- **Bedrooms**: real bed, bedside table, wardrobe/chest, carpet, lantern,
  banner; royal master suite vs guest rooms should differ in scale.
- **Dark rooms are allowed when intentional**: treasury/vault, underground
  armory, occult/alchemist chamber may stay windowless and moody — but give
  them real partitions, beams and a reason; do not leave living wings blind.

## 5. Window and room plan (before furnishing)

Write a room-by-room opening plan first:

| Room type | Windows | Notes |
|---|---|---|
| Living wings / halls / bedrooms / library / study | double lancet, rose, or clerestory windows | open to exterior; no blind walls |
| Kitchen / banquet | windows + vents | light for work; smoke/vent feature |
| Treasury / vault / underground armory / occult chamber | none or slit | intentionally dark, real partitions |
| Storage loft | small high window or vent | dark but ventilated |

Check every exterior face: a long blind wall with only fake buttresses and
tiny lanterns reads as a warehouse/prison. If a wall is intentionally blank,
give it a strong feature (banner, carving, buttress rhythm, climbing ivy,
large window group).

## 6. Decoration scale mix (blocks + entities + effects)

Full blocks alone read as random block placement. Layer:

- **Small blocks**: slabs, stairs, buttons, candles, end rods, glass panes,
  amethyst buds/clusters, chains, lightning rods, trapdoors, walls/fences.
- **Entities**: NoAI floating items/displays, item frames, armor stands, text
  displays. Use `spawn_display`/`spawn_item_frame`/`spawn_armor_stand`, and
  `set_nbt {NoAI:1b}` on summoned mobs for floating art where appropriate.
- **Effects**: particles from campfire/soul campfire, amethyst resonance,
  beacon/light blocks, candles; keep readable, not noisy.
- Example enchanting workshop: floating amethyst clusters/NoAI crystals above
  a dais, purple stained-glass runic path inlays, candles/end rods, lectern,
  bookshelf ring — not four amethyst full blocks in a row on the floor.
- Organize the mix: a dais/base/ring/path with vertical layering (floor ->
  low slabs -> pedestals -> floating items/end rods -> ceiling glow); never
  scatter full blocks randomly at one level. Give the area a focal point and
  readable path.

## 7. Exterior parity, courtyard legibility & tall-volume QA (2026-12-18 benchmark calibration)

- **Exterior detail parity:** the exterior must be as articulated as the interior.
  Add pilasters/buttresses, recessed arched windows with surrounds, stone/brick
  banding, cornice/corbel bands, roof parapets/tile texture/secondary domes or
  roof lanterns. A flat brick hall under a blank roof plane reads generic — check
  the hero silhouette from **4 elevated corners** plus eye-level sides before
  reporting done.
- **Dome/drum + sanctuary hierarchy (Byzantine/domed styles):** the dome is the
  landmark — tall octagonal drum with cardinal windows, dome clearly larger than
  a boxy nave, squinches/pendentives under the drum, and a projecting east apse
  that shows nave → narthex → sanctuary from outside. Default gilded/gold dome;
  oxidized copper is a weathered variant only when the brief allows. Ban squat
  low-drum brick boxes and disjointed stepped roofs.
- **Courtyard/landscape legibility:** give the courtyard an eye-level focal point
  (fountain/well — make the water feature unmistakable), a defined path, layered
  planting with varied tree heights, and an enclosing wall/peristyle. Check it
  from the approach sightline — "visible in topdown only" is a fail.
- **Tall-volume lighting:** in domes, vaults, and tall halls, 6-8 block floor
  lanterns are not enough — add chandelier clusters, aisle-column sconces/
  candelabra, and hidden lights for the upper vault/perimeter corners; run a
  dark-corner check at eye level.
- **Geometry pitfalls:** use vertical piers/columns — no inward-canted diagonal
  columns that block sightlines; keep ceiling beams/soffits aligned and regular;
  no raised walkways outside the courtyard boundary without structural support.
- **Surface variation:** blend cracked/polished/mossy variants (stone, brick,
  andesite) across large walls and interiors to avoid monolithic brick/stone
  expanses; vary perimeter wall segments so repetition doesn't read as a stamp.
- **Time-box order:** under a tight budget finish the exterior silhouette +
  courtyard core before deep interior furnishing; then return to interior
  detail. Never trade a flat exterior for interior richness.

## 8. Long-wall articulation, exterior lighting, water features & support QA (v33 calibration)

Derived from the 2026-12-19/20 blind Paper round (Ancient Egyptian temple
brief; v32 judged 7.65 vs v31 7.33). Apply to every style:

- **No blank perimeter walls:** after massing, audit all four sides and the
  rear. A long wall (>15 blocks) needs rhythm: engaged columns/pilasters,
  recessed relief bands, niches, window groups, stepped parapets or a strong
  cornice. Front-only detailing is a fail — side/rear views must carry the
  same visual budget as the entrance.
- **Exterior path/eave lighting:** warm interior light does not count as
  exterior lighting. Add path/kerb/column lanterns or braziers at 6–8 block
  spacing, under-eave lights and approach bollards so the processional route
  and courtyard stay legible in exterior views.
- **Water feature & courtyard prominence:** make one unmistakable water focal
  point (large reflecting basin/pool or fountain) rather than two thin
  channels that read as stripes from aerial views. Frame it with kerbs,
  processional paving, layered palms/reeds/planting and a shaded colonnade;
  add perimeter terrain transitions (sand/gravel/slabs/planting) so stone
  walls meet grass through a designed edge, not an abrupt cut.
- **Beam/ceiling support:** no unsupported beam ends or cantilevers above
  interior wall tops — cap, bracket or corbel every projecting member. No
  wide open-to-sky gaps where a ceiling/roof is intended (deliberate light
  wells/slots must read as designed features); verify from interior N/S/E/W
  views.
- **Secondary room & sanctuary legibility:** give side chapels/offering
  rooms/priest rooms clearly framed doors or arches visible from the main
  approach, and give the sanctuary a strong focal entrance, dais, altar and
  visible offerings. Do not hide programmed rooms behind blank walls.
- **Roof silhouette & accent restraint:** vary the roofline with stepped
  tiers, cavetto cornices, clerestory/terrace massing or a focal finial
  instead of a monolithic rectangular block; use bold accent banding
  (terracotta/red/gold) as an accent balanced with transitional stone tones,
  not as the dominant facade colour.

## 9. Art-critic pass

When a vision-capable helper or art critic is available (for example Gemini
3.8 Flash at medium effort), capture before/after views and ask for a short
critique: scale/detail, structural plausibility, window plan, symmetry vs
variation, theme. Fix the top 3 mismatches before the final report.

## Art-direction checklist

- [ ] Fixture scale matches ceiling height/room volume (chandeliers/chains/beams, not only tiny lanterns)
- [ ] Window heads have lintel/arch/trim; large walls have depth
- [ ] Floors have intentional pattern/inlay; no bare plank expanse in a grand room
- [ ] Balconies/overhangs have corbels/brackets/joists; nothing floats
- [ ] No glass floors/ceilings (skylight exception)
- [ ] Entrance and back doors are clear and walkable before furnish
- [ ] Main entrance at primary front bay; back door secondary/discreet
- [ ] Main entrance has arch/frame/door/lintel/steps, not just a dark opening
- [ ] Decoration mixes small blocks + entities/effects, not full blocks only
- [ ] Decoration has focal point, height layers and path (not random full-block scatter)
- [ ] Roof silhouette varied (dormers/chimneys/finials); no crude gold corner blocks
- [ ] Asymmetry/organic variation present but coherent
- [ ] Functional blocks (enchanting/armory/storage/bedrooms) have themed decor
- [ ] Room-by-room window plan honored; dark rooms intentional and partitioned
- [ ] Furnishing density matches room volume (focal zone + secondary vignettes)
- [ ] Exterior elevation detail matches interior (pilasters, recessed window surrounds, banding, cornice, roof parapets/roof lanterns); no flat brick box + blank roof
- [ ] Domed styles: tall drum + dominant dome + projecting apse/sanctuary readable from outside; gilded dome default (oxidized copper only as weathered variant)
- [ ] Courtyard/landscape legible at eye level: unmistakable fountain/well focal point, path, layered planting with varied tree heights, enclosing wall/peristyle
- [ ] Tall-volume lighting reaches upper vault/dome perimeter corners (chandeliers, sconces, hidden lights — not only floor lanterns)
- [ ] Vertical piers/columns only (no inward-canted columns); beams/soffits aligned; no unsupported raised walkways outside the courtyard
- [ ] Surface variation blended across large walls (cracked/polished/mossy variants); perimeter bays not a repeated stamp
- [ ] Time-box order followed: exterior silhouette + courtyard core finished before deep interior furnishing
- [ ] All four sides/rear audited: long walls have engaged columns/relief bands/niches/cornice; no blank rear expanse
- [ ] Exterior path/eave/approach lighting present at 6–8 spacing (interior glow not the only light)
- [ ] One prominent water focal point readable from aerial + approach (not thin stripes); layered planting + perimeter terrain transition
- [ ] No unsupported beam ends/cantilevers above interior wall tops; no unintended open-to-sky ceiling gaps
- [ ] Side/secondary rooms legible via framed doors/arches from main approach; sanctuary has focal entrance/dais/offerings
- [ ] Roof silhouette varied (tiers/cavetto/clerestory/terrace/finial); accent banding restrained against base stone
