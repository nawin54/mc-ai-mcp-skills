# Build taxonomy — intents, categories, pros/cons, search matrix

Classify a request by **intent** first, then by **style** (`style-atlas.md`):

| Intent | Typical ask | Scale | Difficulty | Best for |
|---|---|---|---|---|
| Showcase / Insane / Mega | "insane build", "mega base", "wow" | huge (multi-zone) | high | screenshots, server landmarks |
| Easy / Beginner | "easy build", "starter house" | small | low | early survival, tutorials |
| Functional / Redstone / Farm | "functional build", "auto farm" | small-medium | medium-high | survival efficiency |
| Survival base | "survival base", "starter base" | small-medium | medium | progression, storage, defense |
| Architectural style | "medieval castle", "Japanese castle" | medium-large | medium-high | themed worlds, RP |
| Fantasy / Story / RPG | "fantasy build", "lore build" | medium-large | high | adventure maps, storytelling |
| Organic / Statue / Terraforming | "statue", "terrain", "custom tree" | medium-huge | high | landmarks, natural scenes |
| Interior / Decoration | "interior", "cozy room" | small-medium | medium | making shells livable |
| Infrastructure / Transport | "bridge", "station", "harbor" | medium-huge | medium-high | connecting builds |
| Mini-game / Arena / Adventure | "arena", "parkour", "obby" | medium | medium-high | maps, servers |
| Pixel Art / Map Art | "pixel art", "map art" | flat/vertical | medium | logos, murals |
| Technical / Contraption | "redstone", "flying machine" | small-medium | very high | engineering showcases |
| Biome / Dimension-specific | "nether base", "underwater" | medium | high | themed worlds |
| Community / Hub / Event | "server hub", "lobby" | large | high | multiplayer spaces |
| Renovation / Ruin-to-life | "fix this", "ruin build" | medium | medium-high | story, survival upgrades |

## 1. Insane / Mega Showcase ("insane build", "mega base")

- **Definition:** scale, silhouette and spectacle first; multi-zone complexes,
  megastructures, giant statues, terraformed landmarks.
- **Search terms:** `minecraft insane build`, `minecraft mega base`,
  `minecraft biggest build showcase`, `minecraft megabuild timelapse`.
- **Pros:** unforgettable silhouette; strong at distance; great for
  cinematic/screenshot content; forces bold composition.
- **Cons:** huge block/time cost; interior/small detail often suffers; easy
  to become empty shells; risk of floating/scaled-up boxes; hard to light
  and verify.
- **Design rules:** one dominant focal mass + 2-3 supporting masses; break
  symmetry; sub-structures at human scale; plan zones and circulation;
  structural supports (piers/corbels) under suspended masses; detail density
  increases near the hero view; use art-direction + QA gate.
- **Scale reality check (2026 refs):** 218 catalogued castles range from
  486 to 6,443,309 blocks, median under 67,605 (`Bloxelizer`). Pick a size
  band before blockout; a "mega" build that is just an enlarged box loses
  the human-scale detail that sells it.
- **When not to:** small survival early-game; low block budget; when no
  clear silhouette idea.

## 2. Easy / Beginner ("easy build", "starter house")

- **Definition:** compact, resource-cheap, fast to build; teaches shape and
  palette.
- **Search terms:** `minecraft easy build`, `minecraft starter house`,
  `minecraft simple house tutorial`, `minecraft easy build survival`.
- **Pros:** quick win; low material cost; good for early survival and
  tutorials; easy to replicate.
- **Cons:** limited detail; can look generic; often boxy; limited room for
  interiors; scaling up naively loses proportion.
- **Design rules:** 1-2 materials + accent; one clear roof shape; recessed
  door/window; 1-block relief; small garden/path; use the same shape
  language when scaling.
- **When not to:** hero landmark; themed builds that need specific style.

## 3. Functional / Redstone / Farm ("functional build", "auto farm")

- **Definition:** efficiency and reliability first: farms, storage systems,
  doors, lighting, automated processing, item sorting.
- **Search terms:** `minecraft functional build`, `minecraft redstone build`,
  `minecraft auto farm tutorial`, `minecraft storage system`.
- **Pros:** real gameplay value; repeatable; can be compact; teaches game
  mechanics.
- **Cons:** redstone can be fragile across versions/loaders; hidden wiring
  often ugly; large farms can lag (entity/AI/hopper limits); hard to debug
  in survival; aesthetic can be an afterthought.
- **Design rules:** document inputs/outputs/overflow; keep wiring hidden in
  walls/under floor; chunk-load awareness; light and sound control; decorate
  the shell around the mechanism; test failure modes (power loss, full
  storage, server restart).
- **When not to:** creative showcase where function is irrelevant.

## 4. Survival Base / Progression Base

- **Definition:** a base that grows with the player: starter shelter →
  storage → farms → enchant/armory → defense.
- **Search terms:** `minecraft survival base`, `minecraft starter base`,
  `minecraft base progression ideas`, `minecraft survival house`.
- **Pros:** practical; strong player attachment; can look organic as it
  grows; supports story/lore.
- **Cons:** easily becomes a cluttered box farm; poor expansion planning;
  defense/aesthetic tension; storage chaos.
- **Design rules:** plan expansion axis; separate public/private/logistics;
  hide farms behind facades; keep a clear entrance and courtyard; leave
  room for future wings; use consistent palette across phases.
- **Module growth (2026 ref):** expand in connected modules — mine entrance,
  storage, portal room, dock, barn, tower — so the base grows naturally
  (`MinePilot`). Treehouse rule: leaves decay past 6 blocks from a log, so
  keep canopy trunk logs (`CurseForge`).
- **When not to:** one-off artistic builds.

## 5. Architectural Style Builds

- **Definition:** the building is driven by a recognizable real/fantasy
  architectural language (medieval, gothic, Japanese, Nordic, desert, etc.).
- **Search terms:** `minecraft {style} build`, `minecraft {style} tutorial`,
  `minecraft {style} castle house`.
- **Pros:** clear identity; reference images give concrete motifs; strong
  silhouette; communities recognize and appreciate it.
- **Cons:** requires research; easy to mix styles accidentally; details can
  become pastiche; large sizes demand proportion discipline.
- **Design rules:** use `style-atlas.md`; pick one primary + one accent;
  match roof language, wall depth, windows and motifs; compare silhouette
  against references before detail.
- **When not to:** modern/abstract briefs; when the reference already mixes
  styles (treat as fusion, not pure).

## 6. Fantasy / Story / RPG ("fantasy build", "lore build")

- **Definition:** worldbuilding-first: towns, dungeons, temples, quest
  hubs, ancient ruins; narrative and visual storytelling.
- **Search terms:** `minecraft fantasy build`, `minecraft lore build`,
  `minecraft RPG map`, `minecraft dungeon build`.
- **Pros:** immersive; encourages lore, NPCs, quests, set pieces; strong
  community/creator value.
- **Cons:** high scope creep; needs narrative logic; interiors large;
  lighting/mood difficult; hard to verify.
- **Design rules:** define a story beat per zone; use landmarks and sight
  lines; guide player path with light/color/terrain; keep functional
  gameplay elements; QA gate for accessibility; avoid random prop scatter.
- **Dungeon pacing (2026 ref, `Minecraft.How`):** difficulty rises with
  depth — ground-floor entrance hints at danger, corridors with minor traps,
  then spawner rooms, final chamber the real threat. 2-3 storeys give
  vertical interest; dead-end branches build tension; Y 16-40 fits natural
  caves; 30 blocks = small, 50-80 = medium, >100 feels empty. Favour angled
  corridors and asymmetry, mix 2-3 materials, and leave intentional cracks,
  vines, moss and water leaks.
- **When not to:** strict modern/engineering briefs.

## 7. Organic / Statue / Terraforming

- **Definition:** natural forms and sculptural landmarks: statues, dragons,
  trees, cliffs, mountains, rivers, islands.
- **Search terms:** `minecraft statue build`, `minecraft terraforming`,
  `minecraft custom tree tutorial`, `minecraft organic build`.
- **Pros:** impressive at distance; breaks boxiness; great centerpieces;
  pairs well with style builds.
- **Cons:** hardest to do well with blocky tools; easy to produce blobs or
  floaters; needs multi-angle planning; massive block volume.
- **Design rules:** use slice/span method (geometry-organic.md); build
  silhouette from front/side; support from ground; add layered palette
  (lit/shadow/detail); use slabs/stairs for curves; verify ground contact
  and scale from multiple views.
- **When not to:** small footprints; quick builds.

## 8. Interior / Decoration

- **Definition:** making shells livable: rooms, furniture, themed vignettes,
  functional blocks (enchanting, storage, armory, bedroom, kitchen).
- **Search terms:** `minecraft interior ideas`, `minecraft room decor`,
  `minecraft castle interior`, `minecraft cozy room build`.
- **Pros:** high visual payoff per block; makes large shells usable; tests
  art-direction skills (scale, mix, window plan).
- **Cons:** can become prop clutter; dark rooms; full-block scatter; scale
  mismatch in large halls; difficult lighting.
- **Design rules:** focal zone + secondary vignettes; mix small blocks +
  entities + effects; dais/height layers; window/room plan; light every
  6-8 blocks; never leave a grand room empty; use art-direction.md.
- **When not to:** exterior-only showcase.

## 9. Infrastructure / Transport

- **Definition:** bridges, roads, railways, canals, harbors, skyways,
  stations, aqueducts.
- **Search terms:** `minecraft bridge build`, `minecraft train station`,
  `minecraft harbor build`, `minecraft aqueduct`.
- **Pros:** connects builds into a world; strong structural/engineering
  beauty; useful for servers.
- **Cons:** large spans require supports; can dominate landscape; traffic
  and terrain blending hard; risk of pointless megastructure.
- **Design rules:** pick a style (medieval stone arch, steel truss, oriental
  timber); show structural logic (piers, arches, cables); integrate terrain
  ramps; add light rhythm; avoid floating spans.
- **Bridge details (2026 ref, `CurseForge`):** bottom-slab deck (mobs cannot
  spawn on bottom slabs at any light level); posts with lanterns no more
  than ~14 blocks apart; stone arches step up from both piers with
  upside-down stairs; line both edges with posts, fences and lanterns.
- **When not to:** isolated small builds.

## 10. Mini-game / Arena / Adventure

- **Definition:** gameplay-driven maps: PvP arenas, parkour/obby, adventure
  maps, lobbies, hide-and-seek, droppers.
- **Search terms:** `minecraft arena build`, `minecraft parkour map`,
  `minecraft adventure map`, `minecraft lobby build`.
- **Pros:** social/playable; clear functional goals; strong server value.
- **Cons:** gameplay balance and sightlines; spawn/kit areas; repeatability;
  aesthetics often sacrificed for function; needs playtesting.
- **Design rules:** define player flow and sightlines; fair teams/spawns;
  cover and verticality; clear landmarks; test with real players; keep
  playable space readable; layer theme over function. Common PvP arena
  footprint in server packs: 75×75 per map (`BreadBuilds` 12-arena pack).
- **When not to:** pure aesthetic showcase.

## 11. Pixel Art / Map Art

- **Definition:** 2D/vertical images built from blocks: logos, characters,
  murals, map-art walls/floors.
- **Search terms:** `minecraft pixel art`, `minecraft map art tutorial`,
  `minecraft mural build`, `minecraft anime pixel art`.
- **Pros:** recognizable; scalable; great for logos/server branding; no
  structural complexity.
- **Cons:** needs accurate grid/color mapping; perspective/viewpoint
  dependent; huge block counts for large images; poor 3D integration.
- **Design rules:** choose palette before; grid/scale plan; view from the
  intended angle; use map-art tools if on Java; integrate into wall/floor
  with a frame/lighting; avoid dithering noise.
- **Conversion rules (2026 ref, `mctools.gg`):** bold, simple images with few
  colours read best — crop close to the subject; turn dithering off for
  logos/sprites so flat areas stay one block; staircase shading roughly
  triples the usable map palette; one map = 128×128 blocks (map art is flat,
  viewed through a filled map; wall pixel art is upright).
- **When not to:** 3D architecture briefs.

## 12. Technical / Contraption

- **Definition:** redstone machines, flying machines, computers, doors,
  elevators, storage tech, farms with compact logic.
- **Search terms:** `minecraft redstone contraption`, `minecraft flying
  machine`, `minecraft redstone computer`, `minecraft hidden door`.
- **Pros:** intellectual showcase; compact logic; strong community niche.
- **Cons:** version/loader sensitive; debugging hard; can lag; often hidden
  or ugly; needs documentation.
- **Design rules:** isolate logic from decoration; label inputs/outputs;
  test edge cases and restarts; use observer/piston/hopper limits; provide
  a manual override; hide wiring; keep a clean shell.
- **When not to:** no redstone/functions needed.

## 13. Biome / Dimension-specific

- **Definition:** builds driven by environment: Nether fortress, End city,
  underwater/Atlantean, alpine lodge, desert citadel, swamp hut.
- **Search terms:** `minecraft nether base`, `minecraft underwater base`,
  `minecraft end city build`, `minecraft swamp build`.
- **Pros:** strong atmosphere; environment gives free contrast; unique
  materials; memorable.
- **Cons:** hostile environment/lighting; resource access; portal/airlock
  needs; palette can become monotonous; terrain damage.
- **Design rules:** use biome palette; add safe entry/airlock; light with
  environment colors; support structures against water/lava/void; keep
  navigation readable; protect against mobs.
- **When not to:** overworld-only briefs.

## 14. Community / Hub / Event

- **Definition:** spawn hubs, lobbies, event stages, marketplaces, community
  centers, server landmarks.
- **Search terms:** `minecraft server hub`, `minecraft lobby build`,
  `minecraft event stage`, `minecraft marketplace build`.
- **Pros:** social focal point; showcases server brand; high visibility.
- **Cons:** must handle many players; performance/streaming; navigation
  signs; maintenance; high expectation.
- **Design rules:** clear wayfinding; central focal landmark; portals/shops
  arranged by sightlines; performance-aware density; safe spawn; NPC stalls;
  themed zones.
- **When not to:** single-player lore build.

## 15. Renovation / Ruin-to-life

- **Definition:** improving an existing build or turning ruins into a
  functional/story location.
- **Search terms:** `minecraft build renovation`, `minecraft ruin build`,
  `minecraft fix build`, `minecraft abandoned castle`.
- **Pros:** cheaper than new build; tests observation/repair; strong
  before/after; rewards exploration.
- **Cons:** legacy geometry/palette limits; risk of breaking owner's work;
  hidden blocks/floating; requires careful inspection.
- **Design rules:** inventory existing structure and palette; keep what
  works; fix structure/entrance/glass/window plan first; add narrative
  layers (overgrowth, collapsed sections, new owners); verify no floating
  and no blocked paths; preserve memory landmarks.
- **When not to:** when a fresh build is cheaper than repair.

## Intent × style search matrix

Use these query patterns to research any style at any intent:

| Intent | Query pattern |
|---|---|
| Insane | `minecraft {style} insane build` / `{style} mega base` |
| Easy | `minecraft {style} easy build` / `{style} starter house tutorial` |
| Functional | `minecraft {style} functional build` / `{style} farm redstone` |
| Interior | `minecraft {style} interior` / `{style} room decoration` |
| Tutorial | `minecraft {style} tutorial step by step` |
| Showcase | `minecraft {style} showcase` / `{style} timelapse` |
| Comparison | `minecraft {style} vs {style2}` / `build style pros cons` |

## Reference evaluation rubric (score 0-2 each)

1. **Silhouette** — recognizable at 64+ blocks, varied masses, clear hero.
2. **Proportion/scale** — detail density matches volume; human-scale doors.
3. **Structural plausibility** — supports/corbels, no floating, no glass floors.
4. **Palette discipline** — 3-5 base + 1 accent; coherent materials.
5. **Opening logic** — windows/doors/entrance hierarchy purposeful.
6. **Story/function** — does it serve its intent (farm, home, lore, arena)?
   Copy traits, not blocks; note what to avoid.

## Research scope and scaling

This pass used **14 WebSearch queries (~80 result links)** plus **3 ImageSearch
queries (30 image candidates)** and earlier **vision-helper analyses**
(Nordic/desert/industrial references, critique screenshots). The image tool
caps results per query and web search caps results per call, so 30,000
websites/images in one session is not feasible directly. To scale:

1. **Search API** (SerpAPI/Bing/Google Custom Search) + a queue script that
   dedupes URLs and stores title/snippet/thumbnail metadata.
2. **Image pipeline**: download thumbnails → cluster by perceptual hash →
   send representative images per cluster to a vision helper → store
   style tags (silhouette/roof/palette/motifs) instead of raw images.
3. **Sampling target**: 50-100 results per (intent × style) cell, 20-30
   styles = 1,000-3,000 curated observations; 30k raw results is a crawl,
   not a manual study.
4. Rate-limit and respect robots/terms; store only metadata/thumbnails and
   cite the source URLs.

**Current coverage (2026-12-18):** taxonomy 15 intent categories + style
atlas 31 styles. Sweeps: first pass 14 WebSearch queries (~80 links) + 3
ImageSearch queries (30 images) + 3 vision analyses; 2026-12-18 pass 95
SearXNG queries (287 results, 279 unique URLs) → 83 pages selected → 62
pages fetched/reviewed from 31 domains, 23 of them new vs the first pass
(full log: `style-research-2026-12.md`). Scaling past manual review still
needs API keys or a crawler budget.
