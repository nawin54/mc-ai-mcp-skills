---
name: build-aesthetics
description: Playbook for AI agents building Minecraft structures that read as human-built with mc-ai-mcp — composition, palette discipline, depth, lighting, environment blending, proportions, detailing, and the recon → blockout → apply_ops → verify_plan → detail → polish loop. Use whenever you build, decorate, or polish a structure through the mc-ai-mcp tool set.
---

# build-aesthetics — make AI builds read as human-built

This skill is a build playbook, not a tool. Everything below is done by calling
the mc-ai-mcp server's **30 tools** (v0.12.1). Every tool name in this bundle is
real and callable; if a tool is not listed by your host, check `get_status` and
the adapter capabilities returned by `session_start` before proceeding.

Core idea: humans build in passes. Rough massing first, verify, then detail,
then polish. Never try to place a final, fully detailed build in one pass from
nothing — the tool loop below exists so each pass can be verified cheaply with
text, not screenshots.

## The loop (always in this order)

1. **Recon** — `session_start` (reserve origin + rotation + extent), then
   `get_heightmap` for terrain, `get_world_state` for day/night context, and
   `search_registry` before naming any block or entity id. Never guess ids.
2. **Blockout** — `plan_layout` dry run for modular multi-floor buildings
   (hotel/inn/dorm). For everything else, author coarse ops by hand and check
   counts before enqueueing. Massing only: floors, walls, openings.
3. **Apply** — one `apply_ops` call per phase (up to 256 ops per call), in
   engine order: `clear_foundation` → `floor_slab` → `wall_run` → `fill_box`.
4. **Verify** — `verify_plan` with the same ops that were applied (or key
   cells). PASS/FAIL in text; fix mismatches before adding detail.
5. **Detail** — second `apply_ops` wave for state blocks (stairs, slabs,
   fences, buttons, trapdoors, banners) plus `spawn_armor_stand`,
   `spawn_item_frame`, `spawn_display`, `summon_mob` for entities.
6. **Polish** — `replace_blocks` palette passes, `wall_run`/`fill_box` fixes,
   `undo_last` for regressions.
7. **Evidence** — `capture_view` only at the start and at the end. Between the
   two, read with text tools (`scan_region`, `get_block`, `verify_plan`).

## Composition

- **Silhouette first.** A build must read from 64+ blocks away. Vary the
  roofline (gable + chimney + dormer instead of one flat slab), and break long
  facades with a projecting wing or porch. Flat boxes are the #1 tell.
- **Rule of thirds.** Put the entrance or the main feature at roughly 1/3 of
  the facade width, not dead center. Asymmetric massing reads human.
- **Scale.** 1 block = 1 m; the player is ~1.8 blocks tall. A "cozy" room is
  5–7 blocks across; a hall is 9–12. If a door feels small in your head, it is
  correct — real doors feel small at build scale.

## Palette discipline

- Pick **3–5 base blocks + 1 accent** before placing anything. Example base:
  stone bricks / andesite / deepslate bricks; accent: dark oak. Every extra
  material dilutes the read.
- **Texture variance without new colors:** use stairs, slabs, and walls of the
  *same* material family to fake depth (e.g. stone brick + stone brick stairs +
  stone brick wall on one facade).
- **Avoid noise.** More than ~6 distinct materials on one facade reads as
  static. Repeat motifs (window module, pilaster rhythm) instead of sprinkling
  variety. One accent material per sightline.

## Depth and layering

- **Inset surfaces by 1 block.** Windows sit 1 block back from the wall plane;
  doors sit in a 1-block-deep reveal. Flat facades read as cardboard.
- **Overhangs.** Let upper floors, eaves, or roof edges overhang by 1 block.
  Use upside-down stairs under eaves for the shadow line.
- **Window framing.** Frame openings with trapdoors (shutters), stairs (sills
  and lintels), or walls with posts instead of glass floating in a flat wall.

## Lighting design

- Place lanterns (or torches early-game) every **6–8 blocks** along paths,
  corridors, and eaves. Consistent spacing matters more than the fixture.
- **Hide the lights.** Lanterns under eaves (`hanging:"true"`), light blocks
  recessed behind stairs/slabs, or lamps inside tree canopies. The goal is lit
  surfaces, not visible lamps. Confirm the light block id with
  `search_registry` (kind `block`, query `light`) — ids differ between Java and
  Bedrock adapters.
- **Night readability.** Walkable interiors and paths need light level 8+ so
  the build still reads at night; check `get_world_state` and do one
  `capture_view` review at night for exterior builds if your host supports it.

## Environment integration

- **Terrain blending.** `clear_foundation` levels the pad inside the session
  extent only — it is not terrain sculpting. Outside the pad, blend with a
  transition ring (coarse dirt, gravel, andesite, mossy variants) instead of a
  hard cut. Use `get_heightmap` to choose the site; a 1–2 block slope into the
  foundation beats a 6-block cliff.
- **Path edging.** 1-block borders (slabs, stairs, cobble) keep paths from
  dissolving into grass; run `replace_blocks` grass→path for worn trails and
  let the border curve, never a perfect rectangle.
- **Foliage.** Cluster, don't sprinkle: 2–3 leaf types per tree mass, bushes at
  corners, flowers in patches. Foliage should overlap architecture (vines,
  overgrown planters), not sit politely beside it.

## Proportions

| Rule | Value | Where it applies |
|---|---|---|
| Floor height | **4–5** blocks floor-to-ceiling plate | `plan_layout` `floor_height: 4–5`; manual walls `wall_run` `height: 4–5` |
| Doorway | **1×2** (width×height) | `wall_run` opening `width:1, height:2, type:"door"` |
| Window rhythm | every **3** blocks | `plan_layout` `window_spacing: 3`; manual walls, opening offsets 3, 6, 9… |
| Room width | 5–7 cozy, 9–12 hall | `plan_layout` `room: {dx, dz}` |

A door opening starts at the wall base row; a window opening starts one row
above it (`wall_run` compiles both into ONE `fill_box` + holes op). Windows
need `height + 1 <= wall height`; a 3+ high wall supports 2-high windows.

## Detailing pass (the human tell)

After the verified blockout, add a second, deliberate layer:

- **Fences and walls** as railing/trim (`fill_box` of `minecraft:*_fence` or
  wall blocks along edges).
- **Buttons** on facades at head height, one per 3–4 blocks, as fake hardware.
- **Trapdoors** as shutters (window sides), floor hatches, and barrel lids.
- **Item frames** (`spawn_item_frame`) inside shops, maps on walls, and one
  "lived-in" corner per room.
- **Banners** via block states (`minecraft:white_banner`, `states:
  {rotation:"8"}`), hung from walls beside doors.
- **Armor stands** (`spawn_armor_stand`) with `arms:true`, a pose
  (`standing|sitting|salute|sleeping|reading`) and `held_item` for guards,
  shops, and vignettes.
- **Rule of thumb:** detail the primary sightline (approach + entrance) at one
  element per 3–4 blocks; leave backs and hidden faces plain.

## Workflow hygiene (enforced by the server, learn once)

- **`search_registry` before every new id** — blocks and entities. Guessing
  `minecraft:oak_wood` vs `minecraft:oak_log` burns a batch.
- **Carve, don't chop.** Windows and doors are `fill_box.holes` (1–16 boxes
  per fill) or `wall_run.openings` (≤32) — not dozens of small fills.
- **Batch.** `apply_ops` runs 1–256 ops per call; it stops at the first error
  and returns `{executed, error_index, error, remaining}` — fix the op at
  `error_index`, resubmit the rest. Earlier ops stay applied.
- **Budgets.** `set_block` is fine-edit only: 512 calls/session (config
  `limits.fineEditMaxCalls`) — reserve it for the last one-off placements.
  Entities (armor stands, frames, displays, mobs) are capped at 512/session and
  are tracked for `undo_last` and `session_end(keep_blocks:false)`.
- **All writes stay inside the session extent** fixed at `session_start`
  (origin + rotation 0/90/180/270 + extent). Out-of-extent ops are rejected.
- **Adapter gaps.** Adapters that lack block-state support reject `states`;
  `spawn_display` needs the `entity_decor` capability (Java 1.20.2+); Bedrock
  v0.12.1 ignores `fill_box.holes` — carve doors and windows with air fills
  after the wall on those adapters.
- **Undo.** `undo_last` reverts the last N ops (1–64) step by step; both
  `apply_ops` batch entries and sugar ops count per op in the journal.

## References

- [references/tool-map.md](references/tool-map.md) — all 30 tools grouped by
  job, with key parameters and budgets.
- [references/recipes.md](references/recipes.md) — worked op-level recipes:
  modular inn, cottage blockout, path + lighting, interior vignette.
