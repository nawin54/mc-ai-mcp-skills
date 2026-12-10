# Tool map — 30 tools (mc-ai-mcp v0.12.1)

Every tool below exists on the v0.12.1 branch this skill ships with. Parameters
listed are the ones a builder needs; the full JSON schemas live in
`mcp-server/src/tools/schemas.ts`. All coordinates are absolute world
positions `[x, y, z]`; boxes are inclusive `{min, max}`.

## Session and status (6)

| Tool | What it does | Key params |
|---|---|---|
| `session_start` | Reserve an absolute build region. Required before any write. Returns `session_id` + adapter capabilities. | `name`, `origin`, `rotation` (0/90/180/270), `extent {dx,dy,dz}`, `fine_edit?`, `adapter_id?` |
| `session_end` | Close a session. `keep_blocks:false` reverts the whole session; always releases the footprint lock. | `session_id`, `keep_blocks`, `release_lock` (default true) |
| `get_status` | Sessions, queue depth, per-adapter TPS/MSPT, capabilities. | `session_id?` |
| `get_players` | Online players (name, dimension, x/y/z, health) — use as build anchors. | `session_id` |
| `get_world_state` | Time of day and weather for the session's adapter. | `session_id` |
| `get_heightmap` | Compact top-down height grid (text). Cheapest site recon. | `session_id`, `region?`, `scale` 8–128 |

## Discovery and read-verify (3)

| Tool | What it does | Key params |
|---|---|---|
| `search_registry` | Read-only block/entity id catalog of the first online adapter. Substring match, paged. No session needed. | `kind` (`block`/`entity`), `query?` ≤64 chars, `limit` 1–50, `page` |
| `scan_region` | Compact box scan: top-12 palette (id+count), min/max top height, water/lava flags. Text only. | `session_id`, `box`, `detail` (`palette`/`height`/`both`) |
| `get_block` | Read one block: id plus state properties. `block=null` for air. | `session_id`, `pos` |

## Plan and vision (3)

| Tool | What it does | Key params |
|---|---|---|
| `plan_layout` | Server-side multi-floor hotel/inn planner. Corridor along X, two room rows, perimeter windows, ground door, corner columns, optional stair core. Dry run by default; returns `ops` ready for `apply_ops` plus `summary{rooms_per_floor,total_rooms,ops_count,blocks_estimate}`. Fit failures return `{ok:false, code:'fit', suggestions}`. | `origin`, `footprint {dx 5–256, dz 5–256}`, `floors` 1–64, `floor_height` 3–16 (use 4–5), `materials {wall, floor, column?, window?}`, `corridor_width` 1–16, `room {dx 2–64, dz 2–64}`, `window_spacing?` 1–32 (use 3), `door? {w 1–8, h 1–4}`, `stair_core? {dx, dz, position: nw/ne/sw/se}`, `roof?`, `apply?` |
| `verify_plan` | PASS/FAIL check that world matches a plan. Expands `set_block`/`fill_box`/`wall_run`/`floor_slab` ops server-side (overlap = last wins) or explicit `cells`. Compares block ids, states ignored; ≤10 mismatches reported; reply ≤2KB. | `session_id`, `expected {ops:[…]} | {cells:[{pos,block,states?}]} | [ops]`, `box?` |
| `capture_view` | Vision hook: `ir` = applied-vs-queued digest; `heightmap` = grid; `topdown_png` = image (Java Phase 4). Costs vision tokens — start/end only. | `session_id`, `mode`, `region?` |

## Bulk write (8 + sugar 2 = 10)

| Tool | What it does | Key params / budgets |
|---|---|---|
| `apply_ops` | Run 1–256 world ops in ONE call, in order. Allowed ops: `set_block`, `fill_box` (incl. holes), `replace_blocks`, `clone_region`, `paste_template`, `clear_foundation`, `wall_run`, `floor_slab`. Stops at first invalid op. | `session_id`, `ops` 1–256; error reply `{executed, error_index, error, remaining}` |
| `fill_box` | PRIMARY BULK. Fill an axis-aligned box. Async ticket. | `box`, `block`, `states?` (1–16 entries), `holes?` 1–16 boxes (carve windows/doors in one op), `wait?` |
| `wall_run` | SUGAR. 1-block-thick straight wall + openings, compiled to ONE fill_box+holes. | `from`, `to?` (same y, x or z), `axis`, `height` 1–64, `material`, `openings?` ≤32 `{offset, width, height, type: window/door}` — offsets count from `from` toward `to`; door starts at base row, window one row above |
| `floor_slab` | SUGAR. Thin floor slab: top layer at `box.min.y`, thickness extends downward. | `box` (footprint at level), `material`, `thickness` 1–16 (default 1) |
| `replace_blocks` | Mask replace inside extent (e.g. grass→path, palette swaps). | `box`, `from` (1–16 ids), `to`, `to_states?` |
| `clone_region` | Copy region to another anchor, optional mirror. | `src`, `dst`, `mirror?` (`x`/`z`) |
| `paste_template` | Paste a saved template with rotation — repeated modules. | `template`, `anchor`, `rotation?` |
| `compose_zone` | Paste 1–64 templates at anchors in one call. | `placements [{template, anchor}]` |
| `clear_foundation` | Clear/level ground INSIDE extent only. Not terrain sculpting. | `region`, `depth?` 1–32 |
| `set_block` | Fine-edit ONE block. **Quota 512 calls/session** (config `limits.fineEditMaxCalls`). | `pos`, `block`, `states?` |

## Templates (2)

| Tool | What it does | Key params |
|---|---|---|
| `save_template` | Save region as portable op-JSON (+ native export when adapter supports). Region ≤8192 blocks. | `name` (`[a-z0-9_-]`), `region`, `export_native?` |
| `list_templates` | List saved templates with dimensions and formats. | — |

## Control (2)

| Tool | What it does | Key params |
|---|---|---|
| `queue_control` | Pause/resume/cancel the placement queue. Cancel does NOT release the lock. | `session_id`, `action` |
| `undo_last` | Revert the last N ops from the adapter snapshot ring. | `session_id`, `ops` 1–64 |

## Decoration entities (4)

Entity budget **512/session**; tracked for `undo_last` and
`session_end(keep_blocks:false)`.

| Tool | What it does | Key params |
|---|---|---|
| `spawn_armor_stand` | Pose preset `standing/sitting/salute/sleeping/reading`, `small`, `invisible`, `arms`, `held_item`, yaw. | `pos`, `pose?`, `rotation?` |
| `spawn_display` | Java display entity (`item`/`block`/`text`), scale 0.1–8, billboard. Needs `entity_decor` capability (Java 1.20.2+). | `kind`, `pos`, `scale?`, `item?`/`block?`/`text?`, `billboard?`, `rotation?` |
| `spawn_item_frame` | Item frame facing n/s/e/w/up/down with optional item. Best-effort; Bedrock spawns an empty frame. | `pos`, `facing?`, `item?` |
| `summon_mob` | Summon mob by namespaced type with optional name. | `type`, `pos`, `name?` |

## Count check

6 + 3 + 3 + 10 + 2 + 2 + 4 = **30 tools** — matches `session_start`
capabilities and the v0.12.1 README tables.
