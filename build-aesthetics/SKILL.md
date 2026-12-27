---
name: build-aesthetics
description: Playbook for AI agents building Minecraft structures that read as human-built with mc-ai-mcp — composition, palette discipline, depth, lighting, environment blending, proportions, detailing, and the recon → blockout → apply_ops → verify_plan → detail → polish loop. Use whenever you build, decorate, or polish a structure through the mc-ai-mcp tool set.
---

# build-aesthetics — make AI builds read as human-built

A build playbook for the mc-ai-mcp server (**51 tools, v0.18.0+**). Humans
build in passes; so do you. Rough massing, verify, detail, polish — never one
perfect pass from nothing. All rules here were measured on live gates; the
numbers and tool-choice rationale live in `references/real-runs.md`.

## When to use

- Building, extending, decorating, or polishing any structure through
  mc-ai-mcp (`plan_layout`, `apply_ops`, `wall_run`, `fill_box`…).
- Building from a **screenshot/reference image**, or any non-rectangular /
  organic form (arches, circles, statues, cliffs, trees).
- A build "looks AI-generated": flat facade, centered door, even roof, wrong
  scale, floating pieces, or a shape that is only boxes.
- Choosing materials, lighting, paths, or foliage around a structure.

Not for: redstone, command blocks, terrain generators, or non-mc-ai-mcp tool
sets. Only the 51 tools documented in `references/tool-map.md` are real —
never invent a tool.

## The loop (always in this order)

1. **Recon + site survey** — `get_heightmap`, `get_world_state`,
   `get_players`, `scan_region` over the footprint, `search_registry`
   (before any id), then `session_start` (origin + rotation + extent; all
   writes must stay inside the extent). Check ground height per edge and
   existing structures; ask before replacing them (`ground-attach.md`).
2. **Blockout** — `plan_layout` dry run for multi-floor hotels/inns;
   `clear_foundation` → `floor_slab` → `wall_run` → `fill_box` massing by
   hand for everything else. No detail blocks yet.
3. **Apply** — one `apply_ops` call per phase (1–256 ops); engine order.
4. **Verify** — `verify_plan` with the same ops (ids only, states ignored);
   `scan_region`/`get_block` for spot checks, plus `find_blocks` /
   `get_entities` / `get_biome` (v0.13.0) for targeted checks. Also check
   **ground attachment** (`y-1` under overhangs) and the **silhouette**
   against the reference before detailing. PASS before detailing.
5. **Detail** — state blocks (stairs, slabs, trapdoors, buttons, banners),
   then entities (`spawn_armor_stand`, `spawn_item_frame`, `spawn_display`,
   `summon_mob`). One vignette per room.
6. **Polish** — `replace_blocks` palette passes, `edit_block_states` for
   debug-stick fixes (never break/replace a block just to change its facing),
   `copy_region`+`paste_clipboard` to repeat modules instead of re-tracing
   them, `move_region` to relocate (undo restores both halves), `undo_last` for
   regressions. Run the **art-direction pass** (`art-direction.md`) and the
   **QA gate** (`qa-gate.md`) before reporting done. `capture_view` at start
   and end only.

## Non-negotiables

- **Ground attachment is the default.** Unless the user explicitly asks for a
  floating/sky structure (or names a floating site), every mass, arch,
  balcony, bridge and decoration must reach the ground or a supported
  structure. Survey `y-1` under overhangs; fix floaters with pillars,
  brackets, roots or walls (`ground-attach.md`). A sky/floating island is
  the explicit exception — confirm it, then follow `style-atlas.md` §28
  (irregular outline, tapered dirt/rock keel, ocean/low site).
- **Seal every seam (no slab/eave gap).** Before closing a roof, check the
  wall-top <-> roof/eave junction: no 1-block air row between wall and roof;
  support overhangs with upside-down stairs, bottom slabs, full blocks or a
  cornice; check `y-1` under eaves/overhangs (`ground-attach.md`,
  `depth-layering.md`).
- **Bay rhythm before facade detail.** Define the bay grid first (pier width,
  window width, solid gap); buttresses/columns/pilasters sit on solid wall
  between windows, never over glass; keep offsets consistent
  (`depth-layering.md`).
- **Walls and fences must connect.** After placing wall/fence runs, check
  connectivity; isolated posts mean missing neighbor/state updates — fix with
  `edit_block_states` or re-place; verify with `get_block`/`scan_region`.
- **Clean up test/scaffold blocks.** Before the final report, remove temporary
  dirt/planks/lantern/scaffold blocks and confirm test sessions reverted;
  scan the site for leftovers. Use `clear_entities` (v0.17.0) for item drops /
  XP orbs / trapped mobs (default item + experience_orb; named entities kept
  unless `include_named:true`).
- **Art direction before detail** (`art-direction.md`): detail must match
  room volume/ceiling height (chandelier clusters/chains/beams, not only
  tiny lanterns); 2+ wall depth with window lintel/arch/trim; floor inlays,
  not bare planks; avoid perfect symmetry/math-only massing — vary roof
  silhouette and add deliberate asymmetry; themed vignettes around
  functional blocks (enchanting dais/runic path/purple glass/amethyst,
  armory/storage/bedrooms).
- **Structural plausibility**: balconies/overhangs need corbels/brackets or
  joists (no floating slabs/fence); no glass floors/ceilings (glass only
  windows/skylights); check exterior wall/window alignment after adding
  floors; entrance and back doors must be clear and walkable before
  furnishing; keep material palette coherent (dark oak railings with dark
  oak, etc.).
- **Exterior parity + courtyard + tall-volume QA** (`art-direction.md` §7):
  exterior elevations must be as articulated as the interior (pilasters,
  recessed window surrounds, banding, cornice, roof parapets/roof lanterns —
  no flat brick box with blank roof); domed styles need a tall drum, dominant
  dome (gilded default; oxidized copper only weathered variant) and projecting
  apse; courtyards need an eye-level fountain/well focal point, path, layered
  planting with varied tree heights and enclosing wall; tall halls/domes need
  chandeliers/sconces/upper-vault lights, not only floor lanterns; vertical
  piers only (no inward-canted columns), aligned beams/soffits, no unsupported
  raised walkways; blend cracked/polished/mossy surface variants; finish
  exterior silhouette + courtyard core before deep interior detail.
- **Long-wall + exterior lighting + water + support QA** (`art-direction.md` §8):
  audit all four sides/rear — no blank wall >15 blocks (engaged columns/
  pilasters, recessed relief bands, niches, window groups, cornice); exterior
  path/eave/approach lights at 6–8 spacing (interior glow does not count); one
  clearly legible water focal basin/fountain (not two thin stripe channels)
  with layered planting and designed perimeter terrain transitions; no
  unsupported beam ends/cantilevers above wall tops and no unintended
  open-to-sky ceiling gaps; side rooms and sanctuary get framed visible
  doors/arches plus a focal dais/altar/offerings; vary roof silhouette (tiers/
  cavetto/clerestory/terrace/finial) and keep accent banding restrained.
- **Room-by-room window plan**: living wings/halls/bedrooms/library get
  windows (double lancet/rose/clerestory); treasury/vault/underground
  armory/occult chamber may stay intentionally dark with real partitions;
  no unintended blind walls.
- **Entrance hierarchy + decoration mix** (`art-direction.md`): main entrance
  at the primary front bay (under balcony/arch, with approach stairs/porch),
  never a quick rear hole; back/service door secondary. Decorate with small
  blocks + entities + effects (slabs/buttons/candles/end rods/panes/amethyst,
  NoAI floating displays/item frames/armor stands, particles/light) — full
  blocks only read random.
- **Non-rectangular geometry is voxelized in slices.** Never assume 45°:
  slopes are rational runs (2:3, 3:5, 1:4), curves are tables, organic forms
  are per-slice spans (`geometry-organic.md`). A box is a failure mode, not a
  default.
- **Reference images are design briefs.** Extract style, silhouette,
  proportions, palette and 2-3 hero motifs; build blockout first, compare,
  then detail (`reference-to-build.md`). Do not promise 1:1 reproduction.
  Choose the primary style language from `style-atlas.md` (31 styles:
  medieval, gothic, Tudor, Japanese castle, Chinese imperial, Nordic,
  Mediterranean, desert/Islamic, steampunk, elven, ruins, rustic, modern,
  alpine, underwater, nether, oriental-industrial fusion; 2026 additions:
  baroque, Byzantine, Greco-Roman, Indian temple, Mayan, Korean hanok,
  brutalist, wild west, tropical, ice palace, sky island, dwarven hall,
  hobbit burrow, cyberpunk).
- **3–5 base materials + 1 accent**, picked before placing. One accent per
  sightline.
- **1-block relief everywhere**: recessed windows, proud columns, eave
  overhang ≥1, plinth row. Flat facades are the #1 AI tell.
- **Off-center entrance** (≈1/3 facade) unless the build is deliberately
  symmetric; vary the roofline; break facades >15 blocks.
- **Window module every 3 blocks**; corners get 2+ blocks of wall or a
  column.
- **Light every 6–8 blocks**, hide the fixture (under-eave lanterns, light
  recessed behind stairs). Light level 8+ on walkable surfaces.
- **Shared site numbers** (every recipe uses these): ground top y=63, site
  row 64, floor top 64, feet 65, wall base 65, door rows 65–66, windows
  66–67, ceiling 69. `plan_layout` walls share the slab row instead — use
  `door:{w:1,h:3}` with `floor_height:5`. The planner centers its door and
  carves glassless openings: shift the origin for an off-center entrance,
  add glass in the polish wave.
- **Never guess ids** — `search_registry {kind:"block"|"entity"}` first.
  Bedrock v0.12.1 ignores `fill_box.holes`; carve with air fills after.

## Version notes

- **Skill rules update 2026-12-27 (v34, v0.18.0 lighting QA):** added `scan_light` QA rows in `qa-gate.md` (tall-volume + palette/lighting) and tool-map entry; `scan_light` reports block/sky/effective 0–15 + histogram + dark cells (threshold 8) for a box, with `light_unsupported` on adapters lacking `read_light`. Use it to verify walkable interiors/paths instead of guessing fixture spacing.
- **Skill rules update 2026-12-20 (v33, Paper A/B feedback):** added
  `art-direction.md` §8 (blank-wall audit on all four sides/rear, exterior
  path/eave lighting, prominent single water focal point + perimeter terrain
  transition, beam/ceiling support from interior views, secondary-room and
  sanctuary legibility, roof silhouette/accent restraint), matching
  `qa-gate.md` rows (blank-wall audit, exterior lighting, water/perimeter,
  beam/ceiling support, secondary-room legibility, roof/accent balance),
  SKILL.md non-negotiable summary, and style-atlas research-trail calibration
  from the 2026-12-19/20 blind Paper round.
- **Skill rules update 2026-12-19 (v32, benchmark calibration):** applied the
  blind A/B paper-round judge feedback: added `art-direction.md` §7 exterior
  parity, dome/drum + sanctuary hierarchy, courtyard eye-level legibility,
  tall-volume lighting, geometry/soffit pitfalls, surface variation and
  time-box order; added matching rows to `qa-gate.md`; hardened §19 Byzantine
  (tall drum, dominant gilded dome default, projecting apse, squat-hall
  anti-patterns); added exterior parity/courtyard/tall-volume non-negotiable.
- **Skill rules update 2026-12-18:** research sweep (95 SearXNG queries, 62
  pages reviewed from 31 domains) added 14 styles to `style-atlas.md`
  (17 → 31: baroque, Byzantine, Greco-Roman, Indian temple, Mayan, Korean
  hanok, brutalist, wild west, tropical, ice palace, sky island, dwarven
  hall, hobbit burrow, cyberpunk), enriched existing entries, and added
  corbel-arch/cliff-terrace, bridge, dungeon pacing and pixel-art rules
  (`style-research-2026-12.md`). `style_scout.py --print` now survives
  non-ASCII output on Windows consoles; README documents the `npx skills
  add nawin54/mc-ai-mcp-skills` install.
- **Skill rules update 2026-12-17:** added `art-direction.md` (scale/detail
  density, structural plausibility, asymmetry/organic variation, themed
  functional blocks, room-by-room window plan) and expanded `qa-gate.md`
  (exterior structural plausibility, entrance/back-door clearance, window
  plan, art direction, furnishing density). Use an art-critic pass (vision
  helper, e.g. Gemini 3.8 Flash medium) when available.
- **v0.18.0+ (this file) — 51 tools:** v0.17.0's 50 tools plus `scan_light` (block/sky/effective light QA; Paper/Fabric/NeoForge block+sky, Bedrock total-only, unsupported adapters return `light_unsupported`).
- **v0.17.0+ — 50 tools:** v0.16.0's 49 tools plus
  `clear_entities` (remove item drops/XP orbs/trapped mobs in a box; default
  `minecraft:item` + `minecraft:experience_orb`, named preserved unless
  `include_named:true`; Paper embedded reference, broker/other adapters
  return `entity_clear_unsupported`). Also includes v0.16.1 fixes: undo
  restores block states, wall/fence runs connect, `get_nbt` path supports
  primitive tags, heightmap/capture_view honor `region`.
- **v0.16.0** — 49 tools: v0.15.0's 44 tools plus region
  transforms (`copy_region`/`paste_clipboard` with rotation+mirror and state
  mapping, `move_region` = copy+paste+guarded clear) and the block-state
  editor (`list_block_states`/`edit_block_states`, Paper embedded reference;
  other adapters `state_unsupported`). Paper 1.21.9+ NBT now uses the modern
  `ValueInput/ValueOutput` path, so `get_nbt`/`set_nbt` work on current Paper.
  `capture_view` takes `max_size` 32–1024 (default 512). Region clipboard is
  per-session, ≤262,144 blocks, cleared on `session_end`.
- **v0.15.0** — 44 tools: `submit_plan`/`plan_status` (plan approval,
  requester-bound) and `get_nbt`/`set_nbt` (Paper-first NBT,
  capability-gated); `search_registry` gains `kind:"item"|"dimension"`.
  Access modes via `/aibuild access`: `askeverytime` is the release default,
  so direct mutating calls return `needs_plan` until the owner approves a
  plan or switches to `autoapprove`/`fullaccess`. `actions` default to true
  in the release build (still owner-permission tools).
- **v0.14.0** — 40 tools; `plan_layout` size limits are advisory. Beyond the
  recommended envelope it returns `needs_confirmation` (ask the user, then
  re-call with `confirm:true`; success carries `warnings[]`); beyond the hard
  caps it returns `too_large` and `confirm` cannot bypass. The loop and all
  budgets below are unchanged.
- **v0.13.0** — 40 tools: 34 core plus deep reads (`find_blocks`,
  `get_entities`, `get_biome`), `build_guide`, and six opt-in actions;
  `plan_layout` still hard-caps at the old maxima (footprint ≤256/side,
  floors ≤64, room ≤64, floor_height ≤16) with no `confirm` flag.
- **v0.12.1** — the 30-tool subset: everything in the loop works except the
  deep reads, `build_guide`, and the actions. Tool map groups are the same;
  skip the v0.13.0 sections.
- **Actions are owner-permission tools** — enabled by default since v0.15.0
  (`enable-actions=true`; older configs may set false → `actions_disabled`),
  one INFO audit line per call. Never call them as part of a build or without
  explicit owner permission.

## File map — read what the task needs

| File | Read when |
|---|---|
| [references/workflow-loop.md](references/workflow-loop.md) | always — phases, shared numbers, budgets, error recovery, adapter gaps |
| [references/tool-map.md](references/tool-map.md) | choosing tools or params; all 51 tools grouped by job |
| [references/qa-gate.md](references/qa-gate.md) | final QA gate before reporting done (seams, bay rhythm, connectivity, cleanup, evidence) |
| [references/art-direction.md](references/art-direction.md) | art-direction pass: scale/detail, structural plausibility, asymmetry, themed rooms, window plan |
| [references/style-atlas.md](references/style-atlas.md) | 31 Minecraft architectural styles: silhouette, roof, palette, windows, motifs, lighting, anti-patterns, confidence |
| [references/build-taxonomy.md](references/build-taxonomy.md) | 15 intent categories (insane/easy/functional/survival/fantasy/etc.) with pros/cons and intent x style search matrix |
| [references/style-scout.md](references/style-scout.md) | auto-research loop: SearXNG/API search -> cache -> style proposals -> review before atlas |
| [references/style-research-2026-12.md](references/style-research-2026-12.md) | 2026-12-18 sweep evidence: 62 sources, what each changed, blocked/rejected links |
| [references/geometry-organic.md](references/geometry-organic.md) | arbitrary angles, curves, arches, statues, cliffs, trees (slice method) |
| [references/ground-attach.md](references/ground-attach.md) | site survey, foundations, anti-floating checks, floating exceptions |
| [references/reference-to-build.md](references/reference-to-build.md) | building from screenshots/reference images |
| [references/real-runs.md](references/real-runs.md) | measured gate numbers, TEST_3 lessons, decision flow (task → tool) |
| [references/composition.md](references/composition.md) | massing, silhouette, sightlines, scale |
| [references/proportions.md](references/proportions.md) | vertical stack, plan_layout fit rules, worked fixture |
| [references/palette.md](references/palette.md) | materials, three ready palettes, state blocks |
| [references/depth-layering.md](references/depth-layering.md) | facades, window framing, roof layering |
| [references/lighting.md](references/lighting.md) | fixture rhythm, hiding lights, night readability |
| [references/environment.md](references/environment.md) | terrain blending, paths, foliage, transition rings |
| [references/detailing.md](references/detailing.md) | the human-tell pass, entities, vignettes |
| [recipes/house.md](recipes/house.md) | a full 15×15 cottage: ops, verify, roof, polish |
| [recipes/hotel-5f.md](recipes/hotel-5f.md) | plan_layout with verified 5-floor numbers (35 rooms, 96 ops) |
| [recipes/walls-openings.md](recipes/walls-openings.md) | wall_run vs fill_box.holes, door/window guard rules |
| [recipes/tower.md](recipes/tower.md) | vertical stacking, quoins, battlements |
| [examples.md](examples.md) | three end-to-end prompt → build sequences with checks |

## Budgets (memorize)

`apply_ops` 1–256 ops/call, stops at first error
(`{executed, error_index, error, remaining}` — fix that op, resend the rest).
`wall_run` ≤32 openings; `fill_box` ≤16 holes and one op ≤262,144 blocks
(large boxes auto-chunk at 2048 blocks, but split deliberately for control).
`set_block` 512 calls/session (yes, inside `apply_ops` too); entities
512/session; `undo_last` 1–64 ops; `save_template` region ≤8192 blocks.
One session extent ≤256×128×256 — split big sites into non-overlapping zones
and end each with `keep_blocks:true`. `session_end keep_blocks:false` reverts
the whole session; always close your session.
