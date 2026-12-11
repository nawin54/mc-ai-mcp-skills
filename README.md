# mc-ai-mcp build-aesthetics skill

Agent playbook for building good-looking Minecraft structures with
[mc-ai-mcp](https://github.com/nawin54/mc-ai-mcp) `v0.14.0+` (40-tool set:
34 core tools + 6 opt-in actions). Everything in this bundle is done by
calling the server's real tools; there are no scripts and no images. On
`v0.12.1` the 30-tool subset still works — see Compatibility below.

## Install

Copy the `build-aesthetics/` folder into your host's skills directory:

| Host | Target |
|---|---|
| Qoder | `~/.qoder/skills/build-aesthetics/` |
| Claude (Code + Desktop) | `~/.claude/skills/build-aesthetics/` |
| Codex CLI | `$CODEX_HOME/skills/build-aesthetics/` (`~/.codex/skills/...`) |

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
│   ├── tool-map.md              # all 40 tools grouped by job, key params
│   ├── real-runs.md             # measured gate numbers, TEST_3 lessons, decision flow
│   ├── composition.md           # silhouette, massing, sightlines, scale
│   ├── proportions.md           # vertical stack + plan_layout fit rules
│   ├── palette.md               # 3–5 base + 1 accent, ready palettes, states
│   ├── depth-layering.md        # relief kit, window frames, roof layering
│   ├── lighting.md              # rhythm, hiding fixtures, night readability
│   ├── environment.md           # foundation carve, transition ring, paths, foliage
│   └── detailing.md             # human-tell pass, entities, vignettes
└── recipes/
    ├── house.md                 # 15×15 cottage: blockout → verify → detail → polish
    ├── hotel-5f.md              # plan_layout, verified 5-floor fixture numbers
    ├── walls-openings.md        # wall_run vs fill_box.holes, guard rules
    └── tower.md                 # 9×9 watchtower, quoins, battlements
```

## Compatibility

- Tool names, parameters, and budgets match mc-ai-mcp `v0.14.0`
  (40 tools = 34 core + 6 opt-in actions). On `v0.12.1` the 30-tool subset
  works: everything in `references/tool-map.md` except the Deep reads
  (`find_blocks`/`get_entities`/`get_biome`), `build_guide`, and the actions.
  If a newer release adds tools, check the live tool list before relying on
  anything not documented in `references/tool-map.md`.
- `plan_layout` changes in `v0.14.0`: its old maxima are now a
  **recommended** envelope — exceeding it returns `needs_confirmation`
  (ask the user, then re-call with `confirm:true`; success carries
  `warnings[]`) — and a **hard ceiling** (footprint ≤1024/side, floors
  ≤256, blocks_estimate ≤2,000,000) returns `too_large`, which `confirm`
  cannot bypass. Fit arithmetic is unchanged. On `v0.13.0` and `v0.12.1`
  the old hard maxima apply directly. See `references/tool-map.md`.
- Opt-in actions require the adapter to advertise `enable-actions=true`
  (default off → `actions_disabled`); every call emits one INFO audit line.
  They are not part of the build loop — use only with owner permission.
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
