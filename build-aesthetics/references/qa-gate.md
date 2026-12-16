# QA gate — run before reporting a build done

Every build ends with this gate. Run the checks, fix failures, then report the
table with evidence. `verify_plan` checks ids only; geometry/state checks need
`get_block`/`scan_region`/`capture_view`.

| Check | How | Pass condition |
|---|---|---|
| Ground attachment | `get_block` at `y-1` under plinth, overhangs, balconies, entrance, trees | No floating mass; supports exist |
| Seam / soffit | `get_block`/`scan_region` along wall-top <-> roof/eave | No 1-block air row; overhang has upside-down stairs/bottom slab/full block/cornice |
| Bay rhythm | `get_block`/`scan_region` on buttress/column columns vs window columns | Piers on solid wall between windows; no glass overlap; offsets consistent |
| Wall/fence connectivity | `get_block`/`scan_region` on wall/fence runs | Runs connect; no isolated posts |
| Cleanup | `scan_region`/`find_blocks` for dirt/planks/lantern/test blocks; `clear_entities` for drops/orbs/trapped mobs | No test/scaffold leftovers; drops/orbs cleared (named entities kept unless intended) |
| Palette / lighting | `find_blocks` accent/foundation; `scan_region palette`; light spacing | Palette matches plan; lights every 6-8 blocks; no random patches |
| Plan verification | `verify_plan` with the applied ops/cells | PASS (0 mismatches) |
| Evidence | `capture_view` before/after (`max_size` <= 512) | Coordinates, session_id, PASS/FAIL table, what matched/abstracted from reference |

If a check fails, fix and re-run that check before the final report. Do not
report "done" with a failing row.
