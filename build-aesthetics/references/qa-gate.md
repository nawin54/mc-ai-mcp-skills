# QA gate — run before reporting a build done

Every build ends with this gate. Run the checks, fix failures, then report the
table with evidence. `verify_plan` checks ids only; geometry/state checks need
`get_block`/`scan_region`/`scan_light`/`capture_view`. `scan_light` returns
block/sky/effective light (0–15) + histogram + dark cells for a box; adapters
without `read_light` return `light_unsupported` (use visual/light-spacing checks
there, note the limitation).

| Check | How | Pass condition |
|---|---|---|
| Ground attachment | `get_block` at `y-1` under plinth, overhangs, balconies, entrance, trees | No floating mass; supports exist |
| Exterior structural plausibility | `get_block`/`scan_region` under balconies/overhangs; floor/ceiling planes | Corbels/brackets/joists exist; no glass floors/ceilings (skylight exception); walls 2+ deep |
| Entrance / back door clearance | Walk/read path from outside through front and back doors before furnishing | Both entrances open and walkable; no retained old wall blocks |
| Entrance hierarchy | Check main entrance at primary front bay (under balcony/arch) vs rear service door | Front reads as main approach; back door secondary/discreet |
| Decoration mix | Check rooms use small blocks/entities/effects, not only full blocks; focal point + height layers | Layered detail (candles/end rods/panes/NoAI displays/particles); no random full-block scatter |
| Window / room plan | Room-by-room check: living wings/halls/bedrooms/library have windows; dark rooms intentional | No unintended blind walls; dark rooms (treasury/vault/armory/occult) partitioned |
| Art direction / scale | Compare fixture size vs ceiling height/room volume; themed vignettes; variation | Chandeliers/chains/beams where tall; enchanting/armory/storage themed; asymmetry present, not toy-like |
| Furnishing density | Check each room has focal zone + secondary vignette vs volume | No empty hall/one-bookshelf room in a grand space |
| Seam / soffit | `get_block`/`scan_region` along wall-top <-> roof/eave | No 1-block air row; overhang has upside-down stairs/bottom slab/full block/cornice |
| Bay rhythm | `get_block`/`scan_region` on buttress/column columns vs window columns | Piers on solid wall between windows; no glass overlap; offsets consistent |
| Wall/fence connectivity | `get_block`/`scan_region` on wall/fence runs | Runs connect; no isolated posts |
| Exterior detail parity | Compare exterior elevations from 4 elevated corners + eye-level sides (`capture_view` or client captures) vs interior richness | Pilasters/buttresses, recessed window surrounds, banding, cornice/corbel bands, roof parapets/tile texture/roof lanterns; no flat brick hall + blank roof recording "exterior done" |
| Dome / sanctuary hierarchy | Check skyline proportions and east end from outside | Tall drum + dominant dome (gilded default; oxidized copper only weathered variant); projecting apse/sanctuary reads outside; no squat low-drum box |
| Courtyard legibility | Inspect from approach eye-level and elevated views | Unmistakable fountain/well focal point at eye level, defined path, layered planting with varied tree heights, enclosing wall/peristyle |
| Tall-volume lighting | `scan_light` on nave/aisle/vault boxes (threshold 8), dark-corner check at eye level + upper vault/dome perimeter | Chandelier clusters, aisle sconces/candelabra, hidden upper lights; vault/perimeter corners not underlit (6-8 floor lanterns insufficient); dark cells below 8 are intentional/explained |
| Geometry alignment | `get_block`/`scan_region` on columns, beams/soffits, raised walkways | Vertical piers only (no inward-canted columns blocking sightlines); beams/soffits aligned; no unsupported raised walkway outside courtyard |
| Surface variation | `scan_region palette`/samples across large walls and perimeter | Cracked/polished/mossy variants blended; no monolithic brick/stone expanse or stamped repeated perimeter bays |
| Blank-wall audit | Compare 4 exterior sides + rear elevation from captures; check long walls | No blank wall >15 blocks without relief: engaged columns/pilasters, recessed bands, niches, window group or cornice; rear not neglected |
| Exterior path/eave lighting | Check exterior approach/courtyard/under-eave lights in day/night captures | Lanterns/braziers every 6–8 blocks along path/columns/eaves; interior glow is not the only source |
| Water feature / perimeter transition | Aerial + approach views of pool/fountain and wall-to-grass edge | One clearly legible basin/fountain (not thin stripe channels); kerb/paving/planting frame it; sand/gravel/slabs/plants soften perimeter |
| Beam / ceiling support | Interior N/S/E/W views + `get_block` at beam ends/ceiling | No unsupported beam ends/cantilevers above wall tops (cap/bracket/corbel); no unintended open-to-sky ceiling gaps |
| Secondary room / sanctuary legibility | Check doors/arches to side rooms from approach; check sanctuary focal point | Side rooms have framed visible openings; sanctuary has focal entrance/dais/altar/offerings |
| Roof silhouette / accent balance | Exterior side/rear views; palette check | Varied roof tiers/cavetto/clerestory/terrace/finial; accent banding balanced, not dominating base stone |
| Cleanup | `scan_region`/`find_blocks` for dirt/planks/lantern/test blocks; `clear_entities` for drops/orbs/trapped mobs | No test/scaffold leftovers; drops/orbs cleared (named entities kept unless intended) |
| Palette / lighting | `find_blocks` accent/foundation; `scan_region palette`; `scan_light` over rooms/walkable boxes (threshold 8) | Palette matches plan; lights every 6-8 blocks; histogram/dark cells show walkable surfaces lit (no random patches) |
| Plan verification | `verify_plan` with the applied ops/cells | PASS (0 mismatches) |
| Evidence | `capture_view` before/after (`max_size` <= 512) | Coordinates, session_id, PASS/FAIL table, what matched/abstracted from reference |

If a check fails, fix and re-run that check before the final report. Do not
report "done" with a failing row.
