# mc-ai-mcp build-aesthetics skill

Agent playbook for building good-looking Minecraft structures with
[mc-ai-mcp](https://github.com/nawin54/mc-ai-mcp) `v0.17.0+` (50-tool set:
44 core tools + 6 opt-in actions). Everything in this bundle is done by
calling the server's real tools; the only script is the optional
Python-stdlib style research helper (`build-aesthetics/scripts/style_scout.py`).
No images are bundled. On `v0.16.0` the 49-tool subset still works, on
`v0.15.0` the 44-tool subset, on `v0.14.0` the 40-tool subset, and on
`v0.12.1` the 30-tool subset — see Compatibility below.

## Install

### npx (open skills CLI)

```bash
npx skills add nawin54/mc-ai-mcp-skills --skill build-aesthetics -g -a qoder -a codex -a claude-code
```

Or run `npx skills add nawin54/mc-ai-mcp-skills` interactively and pick
`build-aesthetics` plus your agent. Requires Node.js >= 22.20. Verified
2026-12-18: `npx skills add nawin54/mc-ai-mcp-skills --list` reports
`Found 1 skill: build-aesthetics`.

### Manual copy

Copy the `build-aesthetics/` folder into your host's skills directory:

| Host | Target |
|---|---|
| Qoder | `~/.qoder/skills/build-aesthetics/` |
| Claude (Code + Desktop) | `~/.claude/skills/build-aesthetics/` |
| Codex CLI | `$CODEX_HOME/skills/build-aesthetics/` (`~/.codex/skills/...`) |
| Universal (`.agents`) | `~/.agents/skills/build-aesthetics/` |

The skill activates when a task involves building, decorating, or polishing
structures with the mc-ai-mcp MCP server (`plan_layout`, `apply_ops`,
`wall_run`, `floor_slab`, `fill_box`, `scan_region`, `verify_plan`, …).

## Contents

```text
build-aesthetics/
├── SKILL.md                     # short index: the loop, non-negotiables, file map
├── examples.md                  # 3 end-to-end prompt → build sequences with checks
├── references/
│   ├── workflow-loop.md         # phases, shared site numbers, budgets, adapters
│   ├── tool-map.md              # all 50 tools grouped by job, key params
│   ├── qa-gate.md               # final QA gate before reporting done
│   ├── art-direction.md         # scale/detail, structure, asymmetry, window plan, exterior/courtyard/tall-volume + long-wall/lighting/water/support QA
│   ├── style-atlas.md           # 31 Minecraft styles: silhouette, palette, roof, windows, motifs, confidence
│   ├── build-taxonomy.md        # 15 build intents: pros/cons, search matrix, reference rubric
│   ├── style-scout.md           # auto research loop (SearXNG/API -> proposals -> review)
│   ├── style-proposals.md       # reviewed candidate queue from style_scout.py
│   ├── style-research-2026-12.md # 2026-12-18 sweep: 62 sources, outcomes, blocked links
│   ├── geometry-organic.md      # arbitrary angles, curves, arches, statues, cliffs
│   ├── ground-attach.md         # foundations, anti-floating checks, exceptions
│   ├── reference-to-build.md    # screenshots/reference images → voxel plans
│   ├── real-runs.md             # measured gate numbers, TEST_3 lessons, decision flow
│   ├── composition.md           # silhouette, massing, sightlines, scale
│   ├── proportions.md           # vertical stack + plan_layout fit rules
│   ├── palette.md               # 3–5 base + 1 accent, ready palettes, states, 2026 idioms
│   ├── depth-layering.md        # relief kit, window frames, roof layering
│   ├── lighting.md              # rhythm, hiding fixtures, night readability
│   ├── environment.md           # foundation carve, transition ring, paths, foliage
│   └── detailing.md             # human-tell pass, entities, vignettes
├── scripts/
│   └── style_scout.py           # optional SearXNG/API research helper (Python stdlib)
└── recipes/
    ├── house.md                 # 15×15 cottage: blockout → verify → detail → polish
    ├── hotel-5f.md              # plan_layout, verified 5-floor fixture numbers
    ├── walls-openings.md        # wall_run vs fill_box.holes, guard rules
    └── tower.md                 # 9×9 watchtower, quoins, battlements
```

## Compatibility

- Tool names, parameters, and budgets match mc-ai-mcp `v0.17.0`
  (50 tools = 44 core + 6 opt-in actions). `v0.17.0` adds `clear_entities`
  (remove item drops/XP orbs/trapped mobs; default `minecraft:item` +
  `minecraft:experience_orb`, named preserved unless `include_named:true`;
  Paper embedded reference). `v0.16.0` adds the region
  transforms (`copy_region`/`paste_clipboard`/`move_region` with
  rotation+mirror and strict state mapping) and the block-state editor
  (`edit_block_states`/`list_block_states`; Paper embedded reference).
  `v0.15.0` adds
  `submit_plan`/`plan_status` (plan approval) and `get_nbt`/`set_nbt`
  (Paper-first NBT), and extends `search_registry` to `kind:"item"|"dimension"`.
  Access modes via `/aibuild access askeverytime|autoapprove|fullaccess`;
  `askeverytime` is the release default, so direct mutating calls return
  `needs_plan` until the owner approves a plan or switches the mode.
  On `v0.15.0` the 44-tool subset works (no region/state tools); on `v0.14.0`
  the 40-tool subset (no plan/NBT); on `v0.12.1` the 30-tool subset: everything
  in `references/tool-map.md` except the Deep reads
  (`find_blocks`/`get_entities`/`get_biome`), `build_guide`, the plan/NBT
  tools, region/state, and the actions. If a newer release adds tools, check
  the live tool list before relying on anything not documented in
  `references/tool-map.md`.
- **Ground attachment is the default** (`references/ground-attach.md`):
  floating only when the user explicitly asks; survey `y-1` under overhangs
  after each phase. Non-rectangular shapes must be voxelized in slices
  (`references/geometry-organic.md`) — arbitrary slopes, curves, arches,
  statues, cliffs and trees, not just 45°.
- `plan_layout` changes in `v0.14.0`: its old maxima are now a
  **recommended** envelope — exceeding it returns `needs_confirmation`
  (ask the user, then re-call with `confirm:true`; success carries
  `warnings[]`) — and a **hard ceiling** (footprint ≤1024/side, floors
  ≤256, blocks_estimate ≤2,000,000) returns `too_large`, which `confirm`
  cannot bypass. Fit arithmetic is unchanged. On `v0.13.0` and `v0.12.1`
  the old hard maxima apply directly. See `references/tool-map.md`.
- Actions are opt-in tools. From `v0.15.0` the release default is
  `enable-actions=true` (older builds default off → `actions_disabled`);
  every call emits one INFO audit line. They are not part of the build loop —
  use only with owner permission.
- NBT is Paper-first and capability-gated (`nbt_read`/`nbt_write`).
  Since `v0.16.0` the probe tries the modern `ValueInput/ValueOutput`
  serializers first (Paper 1.21.9+, 26.x) and falls back to legacy
  `CompoundTag`, so current Paper advertises `true`. Fabric/NeoForge and
  Bedrock currently advertise `nbt_read/write=false`. Never make NBT a build
  dependency. Audit logs contain target/bytes/hash only, never contents.
- Bedrock notes: `fill_box.holes` is ignored (carve air afterwards),
  `scan_region`/`verify_plan` are best-effort (`read_deep=false`),
  `search_registry` returns a static best-effort list (`registry_search=false`),
  item frames spawn empty. Paper is the reference adapter.
- Recipes assume the shared site numbers in
  `references/workflow-loop.md`; change them there first if your world pad
  differs.
- The measured evidence behind the rules (gate numbers, tool-choice
  decision flow, manual-build lessons) is in
  `references/real-runs.md`.

## License

Apache-2.0. See `LICENSE` and `NOTICE`. Skill content is original work for
this project.
