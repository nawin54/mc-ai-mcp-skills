# mc-ai-mcp build-aesthetics skill

Agent playbook for building good-looking Minecraft structures with
[mc-ai-mcp](https://github.com/nawin54/mc-ai-mcp) `v0.12.1+` (30-tool set).
Complements the protocol-level `build_guide` tool: MCP returns a compact
checklist; this skill carries the full reasoning, tool map, and recipes.

## Install

Copy the `build-aesthetics/` folder into your host's skills directory:

| Host | Target |
|---|---|
| Qoder | `~/.qoder/skills/build-aesthetics/` |
| Claude (Code + Desktop) | `~/.claude/skills/build-aesthetics/` |
| Codex CLI | `$CODEX_HOME/skills/build-aesthetics/` (`~/.codex/skills/...`) |

The skill activates when a task involves building or designing structures
with the mc-ai-mcp MCP server (tools such as `plan_layout`, `apply_ops`,
`wall_run`, `floor_slab`, `fill_box`, `scan_region`, `verify_plan`).

## Contents

- `build-aesthetics/SKILL.md` — main playbook: composition, palette
  discipline, depth & layering, lighting, environment integration,
  proportions, detailing pass, iterative loop (plan → apply → verify → detail).
- `build-aesthetics/references/tool-map.md` — which mc-ai-mcp tool to use for
  each phase, with parameters.
- `build-aesthetics/references/recipes.md` — worked examples (walls with
  window/door openings, floors, roofs, decoration passes).

## Compatibility

- Tool names and counts match mc-ai-mcp `v0.12.1` (30 tools). If a newer
  release adds tools, prefer `search_registry` / `build_guide` for the live
  list.
- Bedrock notes: `fill_box.holes`, deep reads (`scan_region`/`verify_plan`)
  and `plan_layout` openings are best-effort on Bedrock (`read_deep=false`);
  Paper is the reference adapter.

## License

Apache-2.0. See `LICENSE` and `NOTICE`. Skill content is original work for
this project.
