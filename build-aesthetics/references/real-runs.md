# Real runs — measured evidence behind this playbook

Every number below comes from a live gate against Paper 1.21.11 with the
embedded MCP server, run on 2026-12-10/11 in the `mc-ai-mcp` repo (cases
1–7 on v0.12.1; cases 8–9 on v0.13.0 pre-release branches). Coordinates are
synthetic harness origins (e.g. `[0,100,0]`); no player names, tokens, or
real player coordinates appear here. Read this file when you want the
evidence for a rule, or when choosing between tools.

Raw evidence (repo root `mc-ai-mcp`):

| Case | Files |
|---|---|
| T-071 baseline hotel | `.gate/perf/BASELINE.md`, `results-baseline*.json` |
| T-072 `apply_ops` | `.gate/t072-live/RESULTS.md`, `results.json` |
| T-073 sugar openings | `.gate/t073-live/RESULTS.md`, `boot-t073.log` |
| T-074 `plan_layout` | `.gate/t074-live/RESULTS.md`, `e2e-run1.log` |
| T-075 deep reads | `.gate/t075-live/RESULTS.md`, `results.json` |
| T-076 `search_registry` | `.gate/t076-live/e2e-run1.log` |
| T-069 deep reads R2 (`find_blocks`/`get_entities`/`get_biome`) | `.gate/t069-live/RESULTS.md`, `results.json` |
| T-078 plan preview + accept/cancel | `.gate/t078-live/RESULTS.md`, `results.json` |
| T-070 opt-in actions live gate | pending — next release (unit/contract tests only on `feat/t070`; no `.gate/t070-live` yet) |
| Manual 5F hotel | `TEST_3.md` (repo root) |
| Release summary | `docs/releases/v0.12.1.md` |

## Case 1 — batch writes: `apply_ops` (T-072)

Session `[0,100,0]`, extent 32×16×32. Ten 1-block `fill_box` calls were run
standalone (bench A), then as one 10-op `apply_ops` (bench B), each followed
by queue polls and a `get_heightmap`.

| Bench | MCP calls | Wall time | Notes |
|---|---|---|---|
| A: 10 × `fill_box` | 14 | 394 ms | 10 write calls + 4 reads/polls |
| B: 1 × `apply_ops` | 4 | 142 ms | 1 write call, seq 11–20 |

- Write calls dropped 10 → 1; wall time dropped ~2.8×.
- `undo_last {ops:1}` after bench B reverted only the batch's last op
  (cell x9 back to air; x0–8 kept) — each batch entry is journaled
  separately.
- A bad batch `[ok, ok, outside-extent, ok]` returned
  `{executed:2, error_index:2, remaining:1, code:"out_of_extent"}`; the
  first two ops applied and the suffix was skipped.

Lessons: batch one phase into one call; keep every op inside the extent;
on failure fix only the op at `error_index` and resend `remaining`.

## Case 2 — sugar openings: `wall_run` / `floor_slab` / holes (T-073)

Same session shape. Each sugar call compiled server-side into a `fill_box`
with holes — the adapter log shows only `fill_box` entries: seq 1 (256
blocks, floor slab), seq 3 (32 blocks, walled run), seq 5/6 (3 and 4
blocks, mixed `apply_ops`).

| Call | Result |
|---|---|
| `floor_slab` 16×16, 1 call | 256/256 columns landed at y=100; `undo_last` restored 256/256 |
| `wall_run` 16 long, height 2, 5 windows (offsets 1,4,7,10,13) + 1×2 door (offset 8), 1 call | 10 solid columns top y=101; 5 window columns top y=100 (top row holed); door column back to terrain top |
| `apply_ops` `[fill_box+holes, floor_slab]` | `executed=2, remaining=0`; ring filled, center hole kept, slab 4 columns; `undo_last {ops:2}` reverted both |

Lessons: one sugar call = one op = one journal entry (undo per call). When
`get_block` is unavailable, a 2-high wall makes holes visible in the
top-down `get_heightmap` (solid → one row higher). On Bedrock v0.12.1
holes are ignored — carve air afterwards.

## Case 3 — planner: `plan_layout` (T-074)

Dry run of the golden hotel (43×23, 5 floors × 5, corridor 3, room 10×9,
stair 5×5 NW, roof):

```
ok=true, rooms_per_floor=7, total_rooms=35, columns_per_row=4,
ops_count=96, blocks_estimate=12472, height=26, dry run ≈20 ms
```

- No session needed for the dry run; it returned 96 ready ops.
- Fit failure (`room.dz:4`) returned `{ok:false, code:"fit"}` with
  `suggestions {room_dz:9, footprint_dz:13}` and an error that shows the
  depth equation (`21 = 3 + 2×9`).
- `apply:true` with `roof:false` executed 95 ops in ONE call (seq 1–95);
  3.66 s wall including ~40 calls of polling and heightmap reads.
- Heightmap proof: corner column 124 (walls reach floor 5), room interior
  120 (5th-floor slab), divider x=11 124, corridor wall z=9 124, back wall
  z=22 124 — checks 17/17 PASS.
- v1 limits (recorded in the gate notes): `materials.window` is accepted
  but openings stay glassless; floor 1 counts as guest rooms; the ground
  door is centered; the default `door.h:2` leaves a one-row crawl slot
  because the door base row is the slab row — use `door:{w:1,h:3}`.

## Case 4 — deep reads: `scan_region` / `get_block` / `verify_plan` (T-075)

Built a stone floor + two walls (one door, one window) with a single
3-op `apply_ops`, then read the world back as text:

| Call | Result |
|---|---|
| `scan_region detail:"both"` | palette stone=1024, stone_bricks=183; min_y=96, max_y=99; water=false, lava=false (4096 cells) |
| `get_block` wall / floor / air / door hole | `stone_bricks` / `stone` / `null` / `null` |
| `verify_plan {ops}` | PASS, checked=1207, reply ≤2 KB |
| `set_block` one wall cell → dirt, then `verify_plan` | FAIL, exactly 1 mismatch `{pos, expected:"minecraft:stone_bricks", actual:"minecraft:dirt"}`, reply 166 bytes |

Lessons: text reads replace screenshot loops; `verify_plan` with the same
ops you applied is the cheapest completeness check (1207 cells, sub-2 KB
reply); `get_block` returns `null` for carved openings.

## Case 5 — id catalog: `search_registry` (T-076)

`search_registry {kind:"block", query:"stairs", limit:50}` returned
`total=58`, reply 1620 bytes, lowercase namespaced ids (first six
alphabetical: acacia, andesite, bamboo_mosaic, bamboo, birch,
blackstone). Paging with `limit:2` returned different pages and
`has_more:true`; an empty query browsed the catalog with `total=1166`.
Gates: paging, caps, active-session reuse — 14/14 PASS.

Lesson: query the catalog before any id you are not certain of (blocks and
entities, e.g. `stairs`, `light`, `armor_stand`); never guess.

## Case 6 — hotel baseline: where the time goes (T-071)

Scripted 5-floor hotel (43×23, white concrete / smooth stone / quartz /
glass) driven through phases P1–P6, model latency = 0:

| Run | Calls | Blocks | Wall | Server exec | Server % |
|---|---|---|---|---|---|
| 1 | 237 (207 writes) | 34,240 | 6.03 s | 1,036 ms | 17.2% |
| 2 | 236 | 31,273 | 4.23 s | 399 ms | 9.4% |

- Queue wait: mean 23–27 ms, p50 ≈21–24 ms, p90 ≈41–43 ms, max 512 ms
  (one foundation backlog).
- Server time is concentrated: `clear_foundation` of 18,791 blocks cost
  455 ms = 44% of all server time; normal fills were 1–19 ms/op.
- P1 `get_heightmap` over a 64×48×128 extent ≈ 1.3 s (main-thread scan).
- The same build run by a model (TEST_3) took 25–35 min for 128 calls ≈
  11.7–16.4 s/call — the model, not the server, is >95% of wall time.

Lessons: optimize model turns, not server throughput. Batch writes
(`apply_ops`), use sugar ops, prefer text reads over screenshots, and
reserve `capture_view` for the start and end.

## Case 7 — the manual 5F hotel and what changed (TEST_3)

TEST_3 built the same 43×23 / 5-floor hotel by hand through the MCP tools
in ~30–35 minutes (release notes round to 25–35) and exposed the failure
modes the v0.12.1 tooling targets:

| Observed in TEST_3 | What the new workflow does | Evidence |
|---|---|---|
| ~128 single-op calls, model turn per call | `plan_layout` returns 96 ops in one dry run; `apply_ops` executes a whole phase in one call | T-074 (96 ops, 95 executed in 1 call), T-072 (10 fills → 1 write call) |
| Session dropped mid-build (`session_inactive`); partial revert left a missing partition — walls incomplete | Verify each phase with `verify_plan` before building on it; a single tampered cell is caught as 1 mismatch | T-075 (checked=1207; FAIL 1 mismatch, 166 B) |
| Openings hand-carved as many air fills | `wall_run`/`fill_box.holes` carve all windows + door in one op | T-073 (5 windows + 1×2 door in 1 call) |
| Entrance pitfalls: planner default `door.h:2` is a one-row crawl slot, the door is centered, windows stay glassless | Use `door:{w:1,h:3}`; shift the origin (or hand-build the front wall) for an off-center entrance; add glass in the polish wave | T-074 notes + planner source |
| No lighting fixtures and no décor entities in the finished build | Run the detail + polish waves: one fixture per 6–8 blocks, one vignette per room, entities via `spawn_*`/`summon_mob` | TEST_3 transcript (zero lantern/entity calls) → `lighting.md`, `detailing.md` |
| One mid-build error (`clone_region` mirror) overwritten by hand | Phase batches + `verify_plan` + `undo_last {ops:N}` localize and revert exactly | TEST_3 final report (no `undo_last` used); T-072 per-op undo |

The manual run did deliver the full structure (32 rooms, 3-wide corridor,
5×5 stair core, restaurant tables, 3-wide entrance + path) — the gaps were
process gaps (turns, verification, detail), not tool gaps.

## Case 8 — deep reads R2: `find_blocks` / `get_entities` / `get_biome` (T-069)

Same Paper rig, `tools/list` = 33 on that branch; session caps advertised
`read_map=true`, `read_entities=true`. Built a floor + wall with one
`apply_ops` (3 ops), then read it back target-first:

| Call | Result |
|---|---|
| `find_blocks` stone_bricks | total=32, 32 positions, `truncated=false`, sample `[0,101,0]` |
| `find_blocks` stone | total=257, **positions=256 (cap), truncated=true** — `total` still counts every match |
| `get_entities` (extent) | cow + armor_stand with type/uuid/pos, uuid non-empty |
| `get_entities` (1×2×1 box) | only the cows in that box; armor_stand excluded |
| `get_biome` | `minecraft:snowy_taiga` (the actual world biome), counts top matches dominant, sampled=256 |

Live defects found and fixed on the gate branch: Paper unloads chunks when
no players are online, so `get_entities` now loads the box's chunks before
scanning; `org.bukkit.block.Biome` is an interface on 1.21.3+, so `get_biome`
resolves the key reflectively. Lessons: narrow the box when `truncated` is
true; entity and biome reads are server-side facts, not screenshot guesses.

## Case 9 — plan preview + Accept/Cancel gate (T-078)

Direct-AI plans go through a preview gate before anything is queued:
`/aibuild plan` renders ops + bbox + palette, builds nothing, and needs an
explicit `plan accept` (or `[ACCEPT]` button for players); `plan cancel`
discards it. Gate PASS, 17 checks, `tools/list` = 33 unchanged:

| Check | Result |
|---|---|
| Stub 2-op plan (same preview → accept → router → queue code path) | preview `plan ready - 2 ops - bbox 28,78,28..29,79,29 (2x2x2)` + `palette: minecraft:gold_block x1, minecraft:stone x1` |
| `plan cancel` | `plan cancelled - nothing was built`; a later accept → `no pending plan` |
| `plan accept` | `building - queued 2, rejected 0`; the two cells verified in-world afterwards |
| 60 s timeout | plan removed by timeout; accept at 66 s → `no pending plan`, zero queue entries |

Honest limits (from the gate notes): clickable `[ACCEPT]/[CANCEL]` chat
buttons are sent only to `Player` senders, so the live gate drove the
console/RCON command fallback; owner-mismatch gating is unit-tested (no
second player); a real-LLM run was not exercised (no model configured on the
box — the stub injects through the same code path). Lesson for builders:
inspect the preview (ops count, bbox, palette) before accepting — it is the
cheapest place to catch a bad plan.

The six opt-in actions (T-070) have unit/contract coverage on `feat/t070`
(off by default, `actions_disabled`, one INFO audit line per call) but no
live gate yet — their live evidence will be added in the next release.

## Decision flow — which tool, when

| You need | Call | Why |
|---|---|---|
| Site heights / variance | `get_heightmap` | Cheapest text recon; scale 8–128 |
| Time / weather | `get_world_state` | Lighting decisions before blockout |
| Player anchor | `get_players` | Orientation for entrance/path |
| An id you are not sure of | `search_registry` | Verified catalog, paged, no session needed |
| Box composition summary | `scan_region` | Palette + min/max height + water/lava |
| One block + states | `get_block` | Spot checks; `null` = air/hole |
| Every position of specific blocks | `find_blocks` | ≤16 ids; 256 positions + `total`/`truncated` |
| Spawned entities / mobs | `get_entities` | ≤256 rows, type/uuid/pos; box optional |
| Biome at the site | `get_biome` | Dominant + top-3 counts, per-column sample |
| Remind yourself of the rules | `build_guide` | Six curated topics, no session needed |
| Multi-floor hotel / inn / dorm | `plan_layout` (dry) | 96 ops + fit suggestions in ~20 ms |
| Apply that plan | `plan_layout {apply:true}` or `apply_ops {ops:reply.ops}` | One call, extent-checked |
| Straight wall with windows/door | `wall_run` | One call → one `fill_box`+holes op |
| Floor / deck slab | `floor_slab` | Thickness downward from `box.min.y` |
| L-shape, 2-thick wall, uneven openings | `fill_box` + `holes` | Explicit hole boxes, ≤16 |
| Mixed structural phase | `apply_ops` | 1–256 ops, stops at first error |
| Copy a region / module | `clone_region`, `save_template` → `paste_template`, `compose_zone` | Repetition without re-authoring |
| Paths / palette swaps | `replace_blocks` | Mask replace inside extent |
| Carve ground under the build | `clear_foundation` | Footprint-only, then slab |
| One-off fix | `set_block` | 512-call quota per session |
| Verify massing | `verify_plan {ops}` | Same ops you applied; ≤10 mismatches, ≤2 KB |
| Verify a few cells | `verify_plan {cells}` | Cheaper than replaying a plan |
| Undo a regression | `undo_last {ops:N}` | Per-op journal, 1–64 |
| Decor | `spawn_armor_stand` / `spawn_item_frame` / `spawn_display` / `summon_mob` | 512 entities/session, tracked |
| Server interaction (time, weather, player) | opt-in actions (v0.13.0) | Off by default; one INFO audit line; owner permission only |
| Pause / cancel queue | `queue_control` | Cancel keeps the lock; close with `session_end` |
| See it | `capture_view` | `ir` first; `topdown_png` costs vision tokens |
| Finish | `session_end {keep_blocks:true}` | Keeps blocks, releases the footprint lock |

## Number cheat sheet

| Fact | Value | Source |
|---|---|---|
| 10 fills: standalone vs batch | 14 calls/394 ms → 4 calls/142 ms (~2.8×) | T-072 |
| Windowed wall + door | 1 call → 1 `fill_box` op (32 box cells) | T-073 |
| 16×16 slab | 1 call → 256 columns | T-073 |
| Golden plan (43×23, 5F) | 96 ops, 12,472 blocks, 26 high, ≈20 ms dry | T-074 |
| Golden plan with `door.h:3` | 96 ops, 12,426 blocks (46 door cells more) | planner source, recomputed |
| `verify_plan` completeness | 1,207 cells PASS; 1-cell tamper → 1 mismatch, 166 B | T-075 |
| `scan_region` palette | stone=1024, stone_bricks=183, min_y 96 / max_y 99 | T-075 |
| Registry `stairs` | 58 hits, 1,620 B; browser total 1,166 | T-076 |
| `find_blocks` cap | 257 matches → 256 positions, `truncated=true`, `total=257` | T-069 |
| `get_biome` sample | 256 columns, dominant + top-3 counts | T-069 |
| Plan preview gate | 17 checks PASS; 60 s timeout auto-cancels | T-078 |
| Opt-in actions | 6 tools (34→40); live gate pending next release | T-070 branch |
| Hotel baseline | 237 calls / 34,240 blocks / 6.03 s; server 17.2% | T-071 |
| Queue wait | p50 ≈21 ms, p90 ≈43 ms | T-071 |
| Manual hotel | ~30–35 min, 128 calls → model >95% of wall | TEST_3, v0.12.1 notes |
