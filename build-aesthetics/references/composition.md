# Composition — silhouette, massing, sightlines

Composition is what a build reads as from 64+ blocks away, before any block
texture matters. AI builds most often fail here: one flat box, centered door,
even roof. Fix the massing first; detail cannot save a bad silhouette.

## Silhouette first

- A build must read as one recognizable shape in fog distance. Test: describe
  it in five words ("gabled inn with porch"). If you cannot, simplify.
- Variety on the roofline: gable + chimney + dormer beats one flat slab.
  Vary at least two roof heights on anything wider than 15 blocks.
- Break long facades: projecting wing, porch, stair turret, or a recessed bay
  every 15–20 blocks. A 30-block flat wall is always wrong.
- Ground the build: plinth row, foundation ledge, or terrace. A wall meeting
  grass with no transition reads pasted-in (see `environment.md`).

## Rule of thirds, not symmetry

- Put the entrance or main feature at roughly **1/3 of the facade width**, not
  dead center. Asymmetric massing is the cheapest human tell.
- Keep the primary sightline (approach + entrance + one roofline feature)
  composed; the back and hidden faces may be plain. Spend detail budget on the
  sightline: roughly one detail element per 3–4 blocks along it.
- If a build is symmetric by intent (tower, temple), lean into it: strong
  corner columns, centered monument door, symmetric window rhythm. Half-symmetry
  is the failure mode.

## Scale discipline

- 1 block = 1 m. The player is ~1.8 blocks tall. A door is 1×2.
- Cozy room 5–7 across, hall 9–12, cathedral only if you mean it.
- Floors: `plan_layout floor_height:5` (4 clear interior blocks) is the
  human-scale default; 4 gives 3 clear blocks and reads cramped on long
  corridors.
- Doors feel huge in your head and small on screen. A 1-wide door with a
  stone frame reads correct; a 3-wide door reads as a garage unless it is
  the intended grand entrance.
- Roofline height ≈ 1/3 of the wall height for domestic builds; equal parts
  is civic scale; roof taller than walls is a church.

## Component hierarchy

Decide before placing anything:

1. **Dominant mass** — one volume at least 60% of the footprint. Everything
   else attaches to it.
2. **Secondary masses** — wing, porch, turret, chimney. Each must be smaller
   and simpler than the dominant mass.
3. **Connectors** — bridges, stairs, paths. Thinner and lower than both.

If two masses are the same size, the build reads as two buildings colliding.
Make one clearly secondary or merge them.

## Window and door rhythm

- Window module every **3** blocks (`window_spacing:3`, or opening offsets
  3, 6, 9…). Double windows in pairs every 6–9 also reads human; random
  gaps read generated.
- Ground floor: fewer, larger openings. Upper floors: repeated smaller
  windows. Reversing this reads wrong at a glance.
- Corners are structure: leave 2+ blocks of wall at each corner before the
  first window. Corner columns on public buildings (`materials.column` in
  `plan_layout`, or corner `fill_box` columns) sell the frame.

## Blockout checklist before detailing

- [ ] Silhouette describable in five words; roofline varies
- [ ] Entrance off-center or a deliberate centered monument
- [ ] One mass clearly dominant; secondary masses smaller
- [ ] Window module present and rhythmic; corners framed
- [ ] `verify_plan` PASS on massing ops
- [ ] No detail blocks placed yet (detail pass comes after verification)
