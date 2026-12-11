---
name: build-aesthetics
description: Playbook for AI agents building Minecraft structures that read as human-built with mc-ai-mcp — composition, palette discipline, depth, lighting, environment blending, proportions, detailing, and the recon → blockout → apply_ops → verify_plan → detail → polish loop. Use whenever you build, decorate, or polish a structure through the mc-ai-mcp tool set.
---

# build-aesthetics — make AI builds read as human-built

A build playbook for the mc-ai-mcp server (**40 tools, v0.14.0+**). Humans
build in passes; so do you. Rough massing, verify, detail, polish — never one
perfect pass from nothing. All rules here were measured on live gates; the
numbers and tool-choice rationale live in `references/real-runs.md`.

## When to use

- Building, extending, decorating, or polishing any structure through
  mc-ai-mcp (`plan_layout`, `apply_ops`, `wall_run`, `fill_box`…).
- A build "looks AI-generated": flat facade, centered door, even roof, wrong
  scale.
- Choosing materials, lighting, paths, or foliage around a structure.

Not for: redstone, command blocks, terrain generators, or non-mc-ai-mcp tool
sets. Only the 40 tools documented in `references/tool-map.md` are real —
never invent a tool.

## The loop (always in this order)

1. **Recon** — `get_heightmap`, `get_world_state`, `get_players`,
   `search_registry` (before any id), then `session_start`
   (origin + rotation + extent; all writes must stay inside the extent).
2. **Blockout** — `plan_layout` dry run for multi-floor hotels/inns;
   `clear_foundation` → `floor_slab` → `wall_run` → `fill_box` massing by
   hand for everything else. No detail blocks yet.
3. **Apply** — one `apply_ops` call per phase (1–256 ops); engine order.
4. **Verify** — `verify_plan` with the same ops (ids only, states ignored);
   `scan_region`/`get_block` for spot checks, plus `find_blocks` /
   `get_entities` / `get_biome` (v0.13.0) for targeted checks. PASS before
   detailing.
5. **Detail** — state blocks (stairs, slabs, trapdoors, buttons, banners),
   then entities (`spawn_armor_stand`, `spawn_item_frame`, `spawn_display`,
   `summon_mob`). One vignette per room.
6. **Polish** — `replace_blocks` palette passes, small fixes, `undo_last` for
   regressions. `capture_view` at start and end only.

## Non-negotiables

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

- **v0.14.0+ (this file)** — the same 40 tools as v0.13.0; `plan_layout`
  size limits are now advisory. Beyond the recommended envelope it returns
  `needs_confirmation` (ask the user, then re-call with `confirm:true`;
  success carries `warnings[]`); beyond the hard caps it returns
  `too_large` and `confirm` cannot bypass. The loop and all budgets below
  are unchanged.
- **v0.13.0** — 40 tools: 34 core plus deep reads (`find_blocks`,
  `get_entities`, `get_biome`), `build_guide`, and six opt-in actions;
  `plan_layout` still hard-caps at the old maxima (footprint ≤256/side,
  floors ≤64, room ≤64, floor_height ≤16) with no `confirm` flag.
- **v0.12.1** — the 30-tool subset: everything in the loop works except the
  deep reads, `build_guide`, and the actions. Tool map groups are the same;
  skip the v0.13.0 sections.
- **Actions are opt-in** — off by default (`enable-actions=false` →
  `actions_disabled`), one INFO audit line per call. Never call them as part
  of a build or without explicit owner permission.

## File map — read what the task needs

| File | Read when |
|---|---|
| [references/workflow-loop.md](references/workflow-loop.md) | always — phases, shared numbers, budgets, error recovery, adapter gaps |
| [references/tool-map.md](references/tool-map.md) | choosing tools or params; all 40 tools grouped by job |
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
`wall_run` ≤32 openings; `fill_box` ≤16 holes; `set_block` 512 calls/session
(yes, inside `apply_ops` too); entities 512/session; `undo_last` 1–64 ops;
`save_template` region ≤8192 blocks. `session_end keep_blocks:true` keeps the
build and always releases the footprint lock — always close your session.
