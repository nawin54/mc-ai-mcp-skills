# Workflow loop — plan → apply → verify → detail → polish

Humans build in passes. So should you. One perfect build placed from nothing
reads as machined; a verified blockout plus two deliberate detail passes reads
as human. This file defines the phase loop and the shared numeric conventions
every recipe in this bundle reuses.

## Shared site conventions (all recipes)

Pick these once per build and keep them identical in every file you touch:

| Layer | Row (y) | Meaning |
|---|---|---|
| Ground top | 63 | highest solid terrain block after `clear_foundation` + pad fill |
| Site row | 64 | first air row: paths-as-trails, curbs, posts, doorsteps |
| Floor slab top | 64 | `floor_slab` `box.min.y:64`, `thickness:2` fills y 63–64 |
| Walking feet level | 65 | first air row above the floor |
| Wall base (hand-authored) | 65 | `wall_run` starts at `floor top + 1` |
| Door | rows 65–66 | `wall_run` opening `{type:"door", width:1, height:2}` |
| Window | rows 66–67 | starts one row above wall base |
| Ceiling deck | 69 | `fill_box` planks over the wall box (walls are 4 high: 65–68) |

`plan_layout` differs by one row on purpose: its walls rise from the slab row
itself (`origin y` = first slab row). Its door base row is the slab row, so a
`door.h:2` opening is only one passable row — use `door: {w:1, h:3}` with
`floor_height:5` for genuinely walkable doors. See `recipes/hotel-5f.md`.

## Phase 1 — Recon

1. `get_heightmap` over the target area, `scale` 16–32. Note surface min/max.
2. `get_world_state` — time/weather for exterior lighting decisions.
3. `get_players` — use player coordinates as orientation anchors when present.
4. `search_registry` before ANY id you are not 100% sure of. Blocks and
   entities. Never guess `oak_log` vs `oak_wood`.
5. `session_start` with a footprint that leaves a 2–4 block apron around the
   build: `origin`, `rotation` 0/90/180/270, `extent {dx,dy,dz}`. Extent is
   inclusive: `origin..origin+extent-1`. All writes must stay inside.

## Phase 2 — Blockout (massing only)

- Multi-floor hotel/inn/dorm: `plan_layout` dry run first. Read
  `summary.rooms_per_floor`, `ops_count`, `blocks_estimate`. On
  `{ok:false, code:"fit"}` apply the numeric `suggestions` and rerun.
- Everything else: author coarse ops by hand — `clear_foundation`,
  `floor_slab`, `wall_run`, `fill_box`. No detail blocks in this phase.
- Commit in ONE `apply_ops` call per floor or per structural step (1–256 ops).

## Phase 3 — Apply

Order matters and mirrors real construction:

1. `clear_foundation` on the interior footprint (not the whole extent).
2. `floor_slab` (thickness 2 for a plinth, 1 for upper decks).
3. `wall_run` for each wall, openings compiled in the same op.
4. `fill_box` for ceiling decks, roofs, columns.
5. `replace_blocks` for paths/palette swaps.

## Phase 4 — Verify (text, not screenshots)

`verify_plan` with the SAME ops you just applied (ids only; states ignored).
PASS → detail. FAIL → at most 10 mismatches `{pos, expected, actual}`; fix
with one small `apply_ops` and re-verify. Spot-check one-off placements with
`get_block`, read large interiors with `scan_region`
(`detail:"palette"` first, then `"height"`), and use the v0.13.0 deep reads
for targeted checks: `find_blocks` (every position of ≤16 ids, ≤256
positions + total), `get_entities` (non-player entities, ≤256 rows),
`get_biome` (dominant biome + top-3 counts).

## Phase 5 — Detail, then polish

- Art-direction pass (before detail): match detail/fixture scale to room
  volume (`art-direction.md`), plan structure (corbels, 2+ wall depth, no
  glass floors), write room-by-room window plan, verify entrance and back
  door clear/walkable before furnishing (main entrance at front bay; back
  door secondary), mix small blocks + entities/effects for decoration, add
  deliberate asymmetry/organic roof variation and themed vignettes around
  functional blocks.
- Seam pass (before closing roof): check wall-top <-> roof/eave for a 1-block
  air row; fill with upside-down stairs, bottom slab, full block or cornice;
  inspect with `get_block`/`scan_region`/`capture_view` (`verify_plan` is
  id-only and misses gaps).
- Bay pass: define the bay grid (pier/window/solid gap) before adding
  buttresses/columns; piers sit on solid wall between windows, never over
  glass; keep offsets consistent.
- Connectivity pass: check wall/fence runs connect (no isolated posts); fix
  states with `edit_block_states` or re-place.
- Cleanup pass: remove test/scaffold blocks (dirt/planks/lantern) and verify
  test sessions reverted; scan the site for leftovers before final capture.
  Use `clear_entities` (v0.17.0) for item drops/XP orbs/trapped mobs
  (default `minecraft:item` + `minecraft:experience_orb`; named preserved).
- Detail wave: state blocks via `apply_ops` (`set_block` entries are journaled
  individually), then entities via `spawn_*`/`summon_mob`.
- Polish wave: `replace_blocks` palette passes, `wall_run`/`fill_box` fixes,
  `undo_last` for regressions (reverts 1–64 ops step by step).
- `capture_view` only at the start and at the end (`mode:"ir"` first; it is
  far cheaper than `topdown_png`). Between them, read with text tools.

## Opt-in actions (v0.13.0) — never without owner permission

Six action tools exist for server interaction, not construction. They are
**off by default** (`enable-actions=false` → `actions_disabled`) and every
call writes one INFO audit line (who / tool / args / result / ms). Use them
only when the server owner explicitly asked for the effect — never to probe
a server, and never as part of the build loop.

| Goal | Example |
|---|---|
| Night pass for screenshots | `set_time {time:"night"}` (also `day`/`noon`/`midnight` or ticks 0–24000) |
| Rain for a mood shot | `set_weather {weather:"rain", duration_s:600}` — clears itself afterwards |
| Tell the owner a build finished | `send_message {player:"<name>", message:"…"}` ≤256 chars, private |
| Bring the owner to inspect | `teleport_player {player:"<name>", pos:[x,y,z]}` |
| Hand over a build item | `give_item {player:"<name>", item:"minecraft:diamond", count:1..64}` |
| Confirm a UI/detail ping | `play_sound {sound:"minecraft:ui.button.click", player:"<name>"}` |

Restore daylight with `set_time {time:"day"}` if you changed time; weather
`duration_s` restores clear automatically (best-effort per adapter).

## Budgets and failure recovery

| Limit | Value | Consequence |
|---|---|---|
| `apply_ops` ops per call | 1–256 | stops at first error: `{executed, error_index, error, remaining}` |
| `wall_run` openings | ≤32 | more → split the wall into two runs |
| `fill_box` holes | 1–16 | carve many windows in one fill |
| `set_block` quota | 512 calls/session | reserve for one-off placements |
| Entity budget | 512/session | armor stands, displays, frames, mobs combined |
| `save_template` region | ≤8192 blocks | larger → split into modules |
| `undo_last` | 1–64 ops | earlier snapshots persist; no full-session undo except `session_end` |

On batch failure: fix the op at `error_index`, resend ONLY `remaining` — ops
before the error are already applied and journaled. If a palette pass goes
wrong, `undo_last {ops:N}` walks back exactly N journaled ops.

## Adapter notes

- Paper is the reference adapter (holes, states, deep reads, `topdown_png`).
- Bedrock v0.12.1: ignore `fill_box.holes` — carve openings afterwards with
  `fill_box` of `minecraft:air`; `scan_region`/`verify_plan` are best-effort
  when `read_deep=false`; `spawn_item_frame` spawns an empty frame.
- Adapters without block-state support reject `states`; drop state overrides
  and keep shapes only.
