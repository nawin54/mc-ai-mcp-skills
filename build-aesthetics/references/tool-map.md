# Tool map — the 40 tools of mc-ai-mcp v0.14.0

Every tool listed here is real and callable in v0.14.0: **34 core tools +
6 opt-in actions**. v0.14.0 changes only `plan_layout` params (advisory
limits + `confirm` — see below). On v0.12.1 the **30-tool subset** still works —
everything except the Deep reads, `build_guide`, and the actions (the loop,
budgets, and shared numbers are unchanged). Parameters shown are the ones a
builder needs; full schemas live in `mcp-server/src/tools/schemas.ts`.
Coordinates are absolute world positions `[x, y, z]`; boxes are inclusive
`{min, max}`. Sessions must be opened before any write.

## Session and status (6)

| Tool | What it does | Key params |
|---|---|---|
| `session_start` | Reserve a build region. Required before any write. Returns `session_id` + adapter capabilities. | `name`, `origin`, `rotation` 0/90/180/270, `extent {dx,dy,dz}` (inclusive), `fine_edit?`, `adapter_id?` |
| `session_end` | Close a session. `keep_blocks:false` reverts the whole session; always releases the footprint lock. | `session_id`, `keep_blocks`, `release_lock` (default true) |
| `get_status` | Sessions, queue depth, per-adapter TPS/MSPT, capabilities. | `session_id?` |
| `get_players` | Online players (name, dimension, x/y/z, health) — build anchors. | `session_id` |
| `get_world_state` | Time of day and weather. | `session_id` |
| `get_heightmap` | Compact top-down height grid (text). Cheapest site recon. | `session_id`, `region?`, `scale` 8–128 |

## Discovery and read-verify (3)

| Tool | What it does | Key params |
|---|---|---|
| `search_registry` | Read-only block/entity id catalog (first online adapter). Substring match, paged. No session needed. | `kind` (`block`/`entity`), `query?` ≤64 chars, `limit` 1–50, `page` |
| `scan_region` | Compact box scan: top-12 palette (id+count), min/max top height, water/lava flags. Text only. | `session_id`, `box`, `detail` (`palette`/`height`/`both`) |
| `get_block` | Read one block: id plus state properties. `block:null` for air. | `session_id`, `pos` |

## Deep reads (3) — v0.13.0

Targeted text reads that replace `get_block` sweeps and screenshot loops.
All three stay inside the session extent and cap replies: positions/rows
≤256 with `total`/`truncated` flags.

| Tool | What it does | Key params |
|---|---|---|
| `find_blocks` | Every position of 1–16 block ids inside a box: `{positions:[{pos,id}], total, truncated}`. `total` counts ALL matches; at most 256 positions are returned. | `session_id`, `box`, `blocks` 1–16 ids |
| `get_entities` | Non-player entities (type, uuid, pos) in the extent or inside `box` — check spawned decorations without screenshots. Max 256 rows. On Paper it loads the box's chunks first, so it works with no players online. | `session_id`, `box?` |
| `get_biome` | Dominant biome of a box plus top-3 counts, sampled per column at mid-Y: `{biome, counts:[{id,count}], sampled}`. | `session_id`, `box` |

## Plan and vision (3)

| Tool | What it does | Key params |
|---|---|---|
| `plan_layout` | Server-side hotel/inn planner: corridor along X, two room rows, perimeter windows, ground door, corner columns, optional stair core. Dry run by default; returns `ops` ready for `apply_ops` + `summary {rooms_per_floor, total_rooms, ops_count, blocks_estimate}`. Fit failures return `{ok:false, code:"fit", suggestions}`. Size limits are advisory since v0.14.0 — see the limits table below. | `origin`, `footprint {dx,dz}` 5–1024 (recommended ≤256/side), `floors` 1–256 (recommended ≤64), `floor_height` 3–32 (recommended ≤16, use 5), `materials {wall, floor, column?, window?}`, `corridor_width` 1–64 (recommended ≤16), `room {dx,dz}` 2–256 (recommended ≤64), `window_spacing?` 1–64 (use 3), `door? {w,h}`, `stair_core? {dx,dz,position}`, `roof?`, `confirm?`, `apply?` |
| `verify_plan` | PASS/FAIL check that the world matches a plan. Expands `set_block`/`fill_box`/`wall_run`/`floor_slab` server-side (overlap = last wins) or explicit `cells`. Compares ids only; ≤10 mismatches; reply ≤2KB. | `session_id`, `expected {ops:[…]}\|{cells:[…]}\|[ops]`, `box?` |
| `capture_view` | Vision hook: `ir` = applied-vs-queued digest; `heightmap` = grid; `topdown_png` = image (Java). Costs vision tokens — start/end only. | `session_id`, `mode`, `region?` |

### plan_layout size gates (v0.14.0)

Fit errors come first (`code:"fit"`); then size gates apply in this order:

| Gate | Values | Reply |
|---|---|---|
| Recommended | footprint ≤256/side, floors ≤64, floor_height ≤16, corridor_width ≤16, room ≤64, window_spacing ≤32, stair ≤32, blocks_estimate ≤300,000 | runs normally, no `warnings` |
| Beyond recommended, within hard caps | any value above its recommended limit | `{ok:false, code:"needs_confirmation", beyond:[{param,value,recommended}], blocks_estimate, advice}` — nothing is journaled |
| Hard caps | footprint ≤1024/side, floors ≤256, floor_height ≤32, corridor_width ≤64, room ≤256, window_spacing ≤64, stair ≤128, blocks_estimate ≤2,000,000 | `{ok:false, code:"too_large"}` even with `confirm:true` — split the build |

**Confirmation flow (agent rule):** `needs_confirmation` → the agent MUST
ask the user whether a build this large is intended (quote `beyond`) → only
after explicit approval, re-call the same params plus `confirm:true` → the
reply is `{ok:true, ops, summary, warnings:[…]}` carrying the same list as
`warnings[]`. Never auto-confirm and never re-call with `confirm:true`
before the user answers.

## Bulk write (10)

| Tool | What it does | Key params / budgets |
|---|---|---|
| `apply_ops` | Run 1–256 ops in ONE call, in order. Ops: `set_block`, `fill_box` (incl. holes), `replace_blocks`, `clone_region`, `paste_template`, `clear_foundation`, `wall_run`, `floor_slab`. Stops at first invalid op. | `session_id`, `ops`; error `{executed, error_index, error, remaining}` |
| `fill_box` | PRIMARY BULK. Fill an axis-aligned box. Async ticket. | `box`, `block`, `states?` 1–16, `holes?` 1–16 boxes, `wait?` |
| `wall_run` | SUGAR. 1-thick straight wall + openings → ONE `fill_box`+holes. | `from`, `to?` (same y, x or z), `axis`, `height` 1–64, `material`, `openings?` ≤32 `{offset,width,height,type}`; door starts at base row, window one row above; offsets count from `from` |
| `floor_slab` | SUGAR. Slab: top layer at `box.min.y`, `thickness` downward. | `box`, `material`, `thickness` 1–16 |
| `replace_blocks` | Mask replace inside extent (paths, palette swaps). | `box`, `from` (1–16 ids), `to`, `to_states?` |
| `clone_region` | Copy region to another anchor, optional mirror. | `src`, `dst`, `mirror?` (`x`/`z`) |
| `paste_template` | Paste a saved template with rotation — repeated modules. | `template`, `anchor`, `rotation?` |
| `compose_zone` | Paste 1–64 templates at anchors in one call. | `placements [{template, anchor}]` |
| `clear_foundation` | Clear/level ground inside extent: sets air from `region.min.y − depth` up to `region.max.y`. Follow with a floor slab. | `region`, `depth?` 1–32 |
| `set_block` | Fine-edit ONE block. Quota **512 calls/session**. | `pos`, `block`, `states?` |

## Templates (2)

| Tool | What it does | Key params |
|---|---|---|
| `save_template` | Save a region as portable op-JSON (+ native export when supported). Region ≤8192 blocks. | `name` `[a-z0-9_-]`, `region`, `export_native?` |
| `list_templates` | List saved templates with dimensions and formats. | — |

## Control (2)

| Tool | What it does | Key params |
|---|---|---|
| `queue_control` | Pause/resume/cancel the placement queue. Cancel does NOT release the lock. | `session_id`, `action` |
| `undo_last` | Revert the last N ops (per-op journal). | `session_id`, `ops` 1–64 |

## Decoration entities (4)

Budget 512/session; tracked by `undo_last` and `session_end(keep_blocks:false)`.

| Tool | What it does | Key params |
|---|---|---|
| `spawn_armor_stand` | Pose `standing/sitting/salute/sleeping/reading`, `small`, `invisible`, `arms`, `held_item`, yaw. | `pos`, `pose?`, `rotation?` |
| `spawn_display` | Java display entity (`item`/`block`/`text`), scale 0.1–8, billboard. Needs `entity_decor` (Java 1.20.2+). | `kind`, `pos`, `scale?`, `item?`/`block?`/`text?`, `billboard?`, `rotation?` |
| `spawn_item_frame` | Item frame facing n/s/e/w/up/down, optional item. Bedrock spawns an empty frame. | `pos`, `facing?`, `item?` |
| `summon_mob` | Summon mob by namespaced type, optional name. | `type`, `pos`, `name?` |

## Meta (1) — v0.13.0

| Tool | What it does | Key params |
|---|---|---|
| `build_guide` | Read-only curated aesthetics checklist, no `session_id`, no LLM. Topics: `composition`, `palette`, `lighting`, `proportions`, `detailing`, `loop` (omit topic → all six; unknown topic → `invalid_topic` listing valid ones). | `topic?` |

## Actions, opt-in (6) — v0.13.0

Off unless the adapter advertises `enable-actions=true`; the default is
**disabled** and calls return `actions_disabled`. Every call emits one
**INFO audit line** (who / tool / args summary / result / ms). These are
server interactions, not construction — use them only with explicit owner
permission.

| Tool | What it does | Key params |
|---|---|---|
| `teleport_player` | Teleport an online player by exact name to block coordinates. Typed args only. | `player`, `pos` |
| `give_item` | Give 1–64 of a namespaced item id to an online player; rejects when the stack cannot fit. | `player`, `item`, `count` 1–64 |
| `send_message` | Private chat message to one online player — not a broadcast. | `player`, `message` ≤256 chars |
| `set_time` | World time: `day`/`noon`/`night`/`midnight` or explicit ticks 0–24000. | `time` |
| `set_weather` | Weather `clear`/`rain`/`thunder`; optional auto-clear after `duration_s` 1–3600 (best-effort per adapter). | `weather`, `duration_s?` |
| `play_sound` | Play a namespaced sound id for one player or at block coords — exactly one of `player`/`pos`. | `sound`, `player?` XOR `pos?` |

Count check: 6 + 3 + 3 + 3 + 10 + 2 + 2 + 4 + 1 + 6 = **40 tools**
(34 core + 6 opt-in actions). v0.12.1 = this map minus Deep reads,
`build_guide`, and the actions = 30.
