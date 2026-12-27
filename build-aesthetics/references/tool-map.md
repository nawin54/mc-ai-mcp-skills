# Tool map — the 51 tools of mc-ai-mcp v0.18.0

Every tool listed here is real and callable in v0.18.0: **45 core tools +
6 opt-in actions**. v0.18.0 adds `scan_light` (block/sky/effective light QA;
Paper/Fabric/NeoForge block+sky, Bedrock total-only, unsupported adapters return
`light_unsupported`). v0.17.0 adds `clear_entities` (entity cleanup). v0.16.0 adds the region transforms
(`copy_region`/`paste_clipboard`/`move_region`) and the block-state editor
(`edit_block_states`/`list_block_states`), and fixes Paper 1.21.9+ NBT via the
modern `ValueInput/ValueOutput` path. v0.15.0 added
`submit_plan`/`plan_status` (plan approval) and `get_nbt`/`set_nbt`
(Paper-first NBT), and extended `search_registry` to `kind:"item"|"dimension"`.
Access modes: `/aibuild access
askeverytime|autoapprove|fullaccess` — `askeverytime` is the release default,
so direct mutating calls return `needs_plan` until the owner approves a plan
or switches the mode. On v0.15.0 the **44-tool subset** works (no region/state
tools); on v0.14.0 the **40-tool subset**; on v0.12.1 the **30-tool subset** —
everything except the Deep reads, `build_guide`, and the actions. Parameters
shown are the ones a builder needs; full schemas live in
`mcp-server/src/tools/schemas.ts`. Coordinates are absolute world positions
`[x, y, z]`; boxes are inclusive `{min, max}`. Sessions must be opened before
any write.

## Session and status (6)

| Tool | What it does | Key params |
|---|---|---|
| `session_start` | Reserve a build region. Required before any write. Returns `session_id` + adapter capabilities. | `name`, `origin`, `rotation` 0/90/180/270, `extent {dx,dy,dz}` (inclusive), `fine_edit?`, `adapter_id?` |
| `session_end` | Close a session. `keep_blocks:false` reverts the whole session; always releases the footprint lock. | `session_id`, `keep_blocks`, `release_lock` (default true) |
| `get_status` | Sessions, queue depth, per-adapter TPS/MSPT, capabilities. | `session_id?` |
| `get_players` | Online players (name, dimension, x/y/z, health) — build anchors. | `session_id` |
| `get_world_state` | Time of day and weather. | `session_id` |
| `get_heightmap` | Compact top-down height grid (text). Cheapest site recon. | `session_id`, `region?`, `scale` 8–128 |

## Discovery and read-verify (4)

| Tool | What it does | Key params |
|---|---|---|
| `search_registry` | Read-only id catalog (first online adapter). Substring match, paged. No session needed. Paper: block/entity/item/dimension; Bedrock: static best-effort (`registry_search=false`). | `kind` (`block`/`entity`/`item`/`dimension`), `query?` ≤64 chars, `limit` 1–50, `page` |
| `scan_region` | Compact box scan: top-12 palette (id+count), min/max top height, water/lava flags. Text only. | `session_id`, `box`, `detail` (`palette`/`height`/`both`) |
| `scan_light` | Light QA scan of a box: block/sky/effective 0–15, min/max/avg + 16-bin histogram per channel, dark cells below threshold (default 8, cap 256) + `dark_total`/`truncated`. Java effective=max(block,sky); Bedrock total-only (`block/sky=null`, box ≤8192 cells). | `session_id`, `box`, `threshold?` 0–15 |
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
| `capture_view` | Vision hook: `ir` = applied-vs-queued digest; `heightmap` = grid; `topdown_png` = image (Java). `max_size` 32–1024 (default 512) downsamples the PNG; metadata reports `downsampled/scale`. Costs vision tokens — start/end only. | `session_id`, `mode`, `region?`, `max_size?` |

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

## Plan approval (2) — v0.15.0

| Tool | What it does | Key params |
|---|---|---|
| `submit_plan` | Submit a plan for approval/execution. `askeverytime`: requires `requester` online, stores a pending plan and messages the requester with ACCEPT/DENY (TTL 120s); `autoapprove`/`fullaccess`: executes immediately. Execution is server-side, in order ops_batches → nbt → actions, journaled per batch; a direct mutating call in `askeverytime` returns `needs_plan`. Broker mode has no in-game approval and returns `approval_unsupported` in askeverytime. | `session_id`, `requester?` (required in askeverytime unless set on session_start), `summary` 1–512, `ops?` 1–256 or `ops_batches?` 1–64 batches, `actions?` ≤16 typed action calls, `nbt?` ≤16 writes |
| `plan_status` | Poll a plan: `pending|approved|denied|expired|executed|failed`, executed/remaining counts, first error — never echoes payloads. | `plan_id` |

## NBT (2) — v0.15.0, Paper-first

| Tool | What it does | Key params |
|---|---|---|
| `get_nbt` | Read one entity (uuid or pos) or block entity (pos) inside the session extent as SNBT (≤32KB, depth ≤32). Optional `path` projects a subtree. Player NBT is never exposed. Requires adapter capability `nbt_read`. | `session_id`, `target` (`entity`/`block_entity`), `uuid?`, `pos?`, `path?` |
| `set_nbt` | Write SNBT (≤32KB, depth ≤32), merge by default; `replace` only in fullaccess. Denied block entities (bedrock/barrier/command_block + structure/jigsaw floor) return `denied_nbt`; always-denied keys are rejected; plan-based writes are allowlist-only. Requires `nbt_write`. Audit logs target/bytes/hash only. | `session_id`, `target`, `uuid?`, `pos?`, `nbt`, `merge` |

Capability note: Paper advertises NBT when the probe resolves. Since v0.16.0
the probe tries the modern `ValueInput/ValueOutput` serializers first (Paper
1.21.9+, 26.x) and falls back to legacy `CompoundTag`; expect
`nbt_read/nbt_write=true` on current Paper. Fabric/NeoForge/Bedrock currently
advertise `nbt_read/write=false`.

## Bulk write (13) — region transforms v0.16.0

| Tool | What it does | Key params / budgets |
|---|---|---|
| `apply_ops` | Run 1–256 ops in ONE call, in order. Ops: `set_block`, `fill_box` (incl. holes), `replace_blocks`, `clone_region`, `paste_template`, `clear_foundation`, `wall_run`, `floor_slab`. Stops at first invalid op. | `session_id`, `ops`; error `{executed, error_index, error, remaining}` |
| `fill_box` | PRIMARY BULK. Fill an axis-aligned box. Async ticket. | `box`, `block`, `states?` 1–16, `holes?` 1–16 boxes, `wait?` |
| `wall_run` | SUGAR. 1-thick straight wall + openings → ONE `fill_box`+holes. | `from`, `to?` (same y, x or z), `axis`, `height` 1–64, `material`, `openings?` ≤32 `{offset,width,height,type}`; door starts at base row, window one row above; offsets count from `from` |
| `floor_slab` | SUGAR. Slab: top layer at `box.min.y`, `thickness` downward. | `box`, `material`, `thickness` 1–16 |
| `replace_blocks` | Mask replace inside extent (paths, palette swaps). | `box`, `from` (1–16 ids), `to`, `to_states?` |
| `clone_region` | Copy region to another anchor, optional mirror. | `src`, `dst`, `mirror?` (`x`/`z`) |
| `copy_region` | Snapshot a box into the per-session clipboard (≤262,144 blocks, block states included when the adapter reads them). One clipboard per session — a new copy replaces it; cleared on `session_end`. | `session_id`, `box` |
| `paste_clipboard` | Place the clipboard with min corner at `anchor`: rotation 0/90/180/270, mirror none/x/z (applied before rotation), optional `replace_air_only`. One journaled op, one undo snapshot; unsupported states reject the whole call (`state_unsupported:<block>:<prop>:<index>`). | `session_id`, `anchor`, `rotation?`, `mirror?`, `replace_air_only?` |
| `move_region` | Cut/move = copy + paste + guarded clear (only `delete_source:true`). If paste fails the source stays; undo restores both halves (`undo_last {ops:2}`). | `session_id`, `src`, `dst`, `rotation?`, `mirror?`, `delete_source` |
| `paste_template` | Paste a saved template with rotation — repeated modules. | `template`, `anchor`, `rotation?` |
| `compose_zone` | Paste 1–64 templates at anchors in one call. | `placements [{template, anchor}]` |
| `clear_foundation` | Clear/level ground inside extent: sets air from `region.min.y − depth` up to `region.max.y`. Follow with a floor slab. | `region`, `depth?` 1–32 |
| `set_block` | Fine-edit ONE block. Quota **512 calls/session**. | `pos`, `block`, `states?` |

## Block states (2) — v0.16.0, debug-stick equivalent

Paper embedded is the reference: patches are validated against the Paper
registry. `set_block`/`fill_box`/`replace_blocks` also accept optional
`states`/`to_states` on adapters that support states. Block states only —
never NBT.

| Tool | What it does | Key params |
|---|---|---|
| `list_block_states` | Valid properties + allowed values for one block id (bounded 32 props × 64 values). Use before inventing a state combo. | `block` |
| `edit_block_states` | Id-preserving partial merge of `states` into one existing block, one journaled `set_block` and one undo. Unknown property/value → `state_invalid`; deny-listed/air → `not_editable`. Fabric/NeoForge/broker return `state_unsupported` in v0.16. | `session_id`, `pos`, `states` |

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

## Entity cleanup (1) — v0.17.0

Paper embedded is the reference; broker/other adapters return
`entity_clear_unsupported` in v0.17.0. Never removes players; named entities
are preserved unless `include_named:true`.

| Tool | What it does | Key params |
|---|---|---|
| `clear_entities` | Remove non-player entities in the session extent or `box` filtered by `types` (default `minecraft:item` + `minecraft:experience_orb`). Returns `{removed, by_type, truncated}`. Use after terrain prep to clear drops/XP orbs and trapped mobs. | `session_id`, `box?`, `types?` 1–32 ids, `include_named?` (default false), `limit?` 1–512 (default 256) |

## Meta (1) — v0.13.0

| Tool | What it does | Key params |
|---|---|---|
| `build_guide` | Read-only curated aesthetics checklist, no `session_id`, no LLM. Topics: `composition`, `palette`, `lighting`, `proportions`, `detailing`, `loop` (omit topic → all six; unknown topic → `invalid_topic` listing valid ones). | `topic?` |

## Actions, opt-in (6) — v0.13.0

Off unless the adapter advertises `enable-actions=true`; from v0.15.0 the
release default is **enabled** (older builds/ configs default disabled) and
calls return `actions_disabled` when off. Every call emits one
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

Count check: 6 + 4 + 3 + 3 + 2 + 2 + 13 + 2 + 2 + 4 + 1 + 2 + 1 + 6 = **51 tools**
(45 core + 6 opt-in actions). v0.18.0 = 51 tools; v0.17.0 = 50; v0.16.0 = 49; v0.15.0 = 44 tools (no region/state tools);
v0.14.0 = 40; v0.12.1 = 30 (this map minus Deep/light reads, `build_guide`,
plan/NBT, region/state, and the actions).
