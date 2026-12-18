# Style research log — 2026-12-18 sweep

Provenance for the 2026-12-18 style-atlas update (17 → 31 styles).

## Method and counts

- Tool: `scripts/style_scout.py` (SearXNG at `http://127.0.0.1:8080`; polite delay 1.5–3s; cache + results on `G:\mc-ai-mcp-cold\style-scout\research-20261218`).
- Queries: 95 attempted (33 intent × style auto + 34 uncovered-style + 24 technique + 4 follow-up); 57 returned results.
- Results: 287 rows, 279 unique URLs (215 before the follow-up sweep).
- Selection: 83 URLs opened; **62 pages fetched (HTTP 200) and reviewed from 31 domains** (23 domains not present in the earlier 14-query/3-image sweep).
- Blocked/rejected: 13 Reddit threads returned a login/JS shell (not counted as studied); 7 pages returned HTTP 403 (Planet Minecraft ×4, MinecraftMaps ×2, BuiltByBit ×1); 1 timeout (`switchbladegaming.com`); YouTube/Pinterest/TikTok/X results were used as discovery only (not fetchable as text), except their titles/snippets that appear in search listings.

## What changed in the skill

- `style-atlas.md`: added 14 new styles — §18 Baroque, §19 Byzantine, §20 Greco-Roman, §21 Indian/Hindu temple, §22 Mesoamerican/Mayan, §23 Korean hanok, §24 Brutalist, §25 Wild West, §26 Tropical/Coastal, §27 Ice/Frost palace, §28 Sky island (ground-attach exception), §29 Dwarven/Mountain hall, §30 Hobbit burrow, §31 Cyberpunk.
- Enriched existing entries: §1 castle build order/plan numbers, §2 Gothic scale data, §4 Japanese tiers/red stair, §6 Nordic turf roof/longhouse, §7 Mediterranean yellow stucco variant, §8 Moorish riad variant, §13 modern starter variant, §14 snow roof/shop arcade, §15 sponge/dry-room notes.
- `build-taxonomy.md`: scale reality check (mega), survival module growth + treehouse leaf rule, dungeon pacing, bridge deck/light rules, 75×75 arena reference, pixel/map-art conversion rules; coverage table updated.
- `geometry-organic.md`: corbelled-arch step math (16-wide nave = 7 courses above springing); cliff terraces that stop at different heights.
- `ground-attach.md`: sky-island exception details (ocean/low site, irregular outline, tapered dirt/rock keel).
- `palette.md`: palette idioms for cyberpunk, Indian temple, Wild West, ice, brutalist, dwarven and hobbit builds.
- `scripts/style_scout.py`: `--print` reconfigures stdout/stderr to UTF-8 with replacement so non-ASCII titles do not crash on Windows cp1252 consoles.

## Caveats

- Review was text/metadata based (titles, descriptions, extracted page text, material counts) — no image/vision pass in this sweep. New-style entries carry a **Confidence** line: high = step guide or measured data, medium = build description/listing traits, low-medium = search-listing only (Korean hanok).
- Search `novel_hint` is keyword-only; every promoted item was checked by hand. No raw third-party images or long copyrighted excerpts are stored in this repo.

## Reviewed sources (62 pages, HTTP 200)

| # | Source | Outcome |
|---|---|---|
| 1 | [White Baroque Palace - Minecraft Build by MellowHat - MinecraftSchem](https://minecraftschem.com/content/4796/white-baroque-palace) | promoted §18 Baroque palace |
| 2 | [Baroque palace and gardens – Minecraft schematic](https://www.mc-planner.com/schematics/baroque-palace) | promoted §18 Baroque palace |
| 3 | [Minecraft Builds tagged "baroque" - MinecraftSchem](https://minecraftschem.com/builds/tag/baroque) | rejected (index page) |
| 4 | [Build a Mosque in Minecraft —](https://www.islamimagined.com/mosque-in-minecraft) | merged §8 (Moorish riad/mosque context) |
| 5 | [Greek Temple - Minecraft Decoration Build Guide / WBuilds](https://wbuilds.app/builds/decorations/greek-temple-b475) | promoted §20 Greco-Roman |
| 6 | [Roman — Minecraft Builds & Step-by-Step Tutorials / Brictora](https://brictora.build/minecraft-builds/roman) | reviewed §20 (14-build catalog) |
| 7 | [Indian Temple Minecraft Schematic & Step-by-Step Guide](https://bloxelizer.com/schematics/indian-temple) | promoted §21 Indian temple |
| 8 | [Indian Stone Temple - Minecraft Build by ImpossibleBuilds - MinecraftSchem](https://minecraftschem.com/content/1584/indian-stone-temple) | reviewed §21 (listing) |
| 9 | [Mayan Pyramid - Minecraft Build by ImpossibleBuilds - MinecraftSchem](https://minecraftschem.com/content/1580/mayan-pyramid) | promoted §22 Mayan pyramid |
| 10 | [Mayan Pyramid - Minecraft Build by LeonisBuilds - MinecraftSchem](https://minecraftschem.com/content/2011/mayan-pyramid) | reviewed §22 (listing) |
| 11 | [Minecraft Viking Village Blueprints and Norse Builds — MinePilot](https://www.myminepilot.com/collections/viking-norse) | merged §6 (turf roof, high seat, shield porch) |
| 12 | [Minecraft Brutalism Style: How to Build / minecraft.pl](https://minecraft.pl/en/building/styles/brutalism) | promoted §24 Brutalist |
| 13 | [How to Build Wild West House in Minecraft (290 Steps)](https://buildingguide.app/tutorials/wild-west-house) | promoted §25 Wild West |
| 14 | [28 Best Minecraft Beach House Ideas + Tropical Island Builds - TechShout](https://www.techshout.com/minecraft-beach-house-ideas-tropical-builds/) | promoted §26 Tropical |
| 15 | [Ice Castle - Minecraft Build Guide / WBuilds](https://wbuilds.app/builds/castles/ice-castle-b829) | promoted §27 Ice palace |
| 16 | [How to Build a Sky Island in Minecraft: 11 Steps (with Pictures)](https://www.wikihow.com/Build-a-Sky-Island-in-Minecraft) | promoted §28 Sky island |
| 17 | [Dwarven Open-Roof Mine Hall — Minecraft — MinePilot](https://www.myminepilot.com/builds/dwarven-mine-hall) | promoted §29 Dwarven hall |
| 18 | [Dwarven Underground Hall — Minecraft Build Guide](https://minespecs.com/builds/dwarven-hall/) | promoted §29 Dwarven hall + geometry-organic |
| 19 | [Deepdelve Dwarven Forge Hall Minecraft Schematic](https://www.schemcraft.com/schematics/deepdelve-dwarven-forge-hall) | reviewed §29 (forge variant) |
| 20 | [Hobbit Home - Minecraft House Build Guide / WBuilds](https://wbuilds.app/builds/houses/hobbit-home-b711) | promoted §30 Hobbit burrow |
| 21 | [How to Build a Castle in Minecraft: Step by Step Tutorial](https://bloxelizer.com/build-guides/castle) | merged §1 (build order, wall first) |
| 22 | [How to Build a Minecraft Castle (2026 Blueprint) - 8BitToast](https://8bittoast.com/minecraft-castle-blueprint/) | merged §1 (plan numbers 40×40) |
| 23 | [Terraforming Guide / ManaCube Official Wiki](https://manacube.wiki/creative/terraforming-for-beginners) | reviewed (JS page, no extractable text) |
| 24 | [Tutorial: Tips For Landscaping and Terraforming / Minecraft](https://www.minecraft.net/en-us/article/tutorial--tips-for-landscaping-and-terraforming) | reviewed (terraforming intro only) |
| 25 | [How to Build Dungeons in Minecraft - Minecraft.How](https://minecraft.how/blog/post/build-dungeon-minecraft) | merged taxonomy §6 (dungeon pacing) |
| 26 | [10 Best Minecraft Bridge Ideas for Every Crossing](https://blog.curseforge.com/best-minecraft-bridge-ideas/) | merged taxonomy §9 (bridge deck/light rhythm) |
| 27 | [10 Best Minecraft Base Ideas for Survival](https://blog.curseforge.com/best-minecraft-base-ideas-for-survival/) | merged taxonomy §4 (treehouse/leaves) |
| 28 | [Minecraft Survival Base Ideas & Blueprints — MinePilot](https://www.myminepilot.com/minecraft-survival-base-ideas) | merged taxonomy §4 (module growth) |
| 29 | [Classical Mediterranean Hill Town – Minecraft schematic / The Architect](https://thearchitectmod.com/builds/classical-mediterranean-hill-town/) | merged §7 (49×38×49 reference size) |
| 30 | [Japanese Castle - Minecraft Build Guide / WBuilds](https://wbuilds.app/builds/castles/japanese-castle-b689) | merged §4 (tiers, red central stair) |
| 31 | [Starter House - Minecraft Build Guide / WBuilds](https://wbuilds.app/builds/houses/starter-house-b96) | merged §13 (modern starter variant) |
| 32 | [Modern Minecraft Houses - Build Guides / WBuilds](https://wbuilds.app/builds/houses/style/modern) | reviewed (category index) |
| 33 | [Minecraft Farm Ideas: Crop, XP & Animal Farms / WBuilds](https://wbuilds.app/builds/farms) | reviewed (category index) |
| 34 | [Minecraft Redstone Builds & Contraptions / WBuilds](https://wbuilds.app/builds/redstone) | reviewed (category index) |
| 35 | [Minecraft Statue Ideas, Built Block by Block / WBuilds](https://wbuilds.app/builds/statues) | merged (statue layer-by-layer proportions) |
| 36 | [Gothic Cathedral · 208×99×173 Minecraft Schematic & Build Guide](https://bloxelizer.com/schematics/gothic-cathedral-2) | merged §2 (hero scale data) |
| 37 | [MEDITERRANEAN CITY Minecraft Schematic & Step-by-Step Guide](https://bloxelizer.com/schematics/mediterranean-city) | reviewed (materials/size only) |
| 38 | [Chinese Palace(Simple/No Interior) Minecraft Schematic](https://bloxelizer.com/schematics/chinese-palace-simple-no-interior) | reviewed (materials/size only) |
| 39 | [Steampunk — Minecraft Builds & Step-by-Step Tutorials / Brictora](https://brictora.build/minecraft-builds/steampunk) | reviewed (category index) |
| 40 | [Mega Bases — Minecraft Builds & Step-by-Step Tutorials / Brictora](https://brictora.build/minecraft-builds/mega-bases) | reviewed (category index) |
| 41 | [Statue Minecraft Tutorial (Step by Step) / Brictora](https://brictora.build/build/statue) | reviewed (tutorial metadata) |
| 42 | [Train Station Minecraft Tutorial (Step by Step) / Brictora](https://brictora.build/build/train-station) | reviewed (rails/train metadata) |
| 43 | [How to Build Winter Alpine Lodge in Minecraft / GorilloBuild](https://www.gorillobuild.com/builds/christmas-alpine-shops) | merged §14 (snow roof, shop arcade) |
| 44 | [Minecraft Farm Builds and Schematics / GorilloBuild](https://www.gorillobuild.com/builds/tag/farm) | reviewed (farm listing) |
| 45 | [Minecraft Ruins Blueprints – 53 Builds / GrabCraft](https://www.grabcraft.com/minecraft/ruins) | reviewed (ruin listing, no new traits) |
| 46 | [Minecraft Ancient Creations / Ancient Builds, Temples and Ruins](https://www.minecraft-schematics.com/theme/ancient/) | reviewed (ancient listing, no new traits) |
| 47 | [Gothic Cathedral - Minecraft Schematic - Shulkr](https://www.shulkr.com/en/schematics/hAJIPr3Ctcur/gothic-cathedral) | reviewed (gothic cathedral 147×133×85 size) |
| 48 | [List of All Redstone Builds and Redstone Guide / Minecraft｜Game8](https://game8.co/games/Minecraft/archives/377725) | reviewed (redstone list) |
| 49 | [Minecraft: Best Mega-Base Builds](https://gamerant.com/minecraft-best-mega-base-builds/) | reviewed (mega base list) |
| 50 | [Best Redstone Builds in Minecraft](https://gamerant.com/minecraft-insanely-useful-redstone-contraptions/) | reviewed (redstone list) |
| 51 | [Amazing Underwater Base Builds To Inspire You](https://www.thegamer.com/minecraft-best-underwater-base-ideas/) | merged §15 (sponge, dry room, reef) |
| 52 | [Minecraft Redstone Builds - Instructables](https://www.instructables.com/Minecraft-Redstone-Builds/) | reviewed (redstone listing) |
| 53 | [12x PvP Arenas – Minecraft PvP Arena Maps / BreadBuilds](https://www.breadbuilds.com/product/12x-arenas) | merged taxonomy §10 (75×75 arena size) |
| 54 | [Nether Fortress – Minecraft Server Spawn / BreadBuilds](https://www.breadbuilds.com/product/nether-fortress) | reviewed (325×249 server spawn) |
| 55 | [Dungeons Builds - MinecraftSchem](https://minecraftschem.com/builds/dungeons) | rejected (index page) |
| 56 | [Minecraft Builds tagged "lobby" - MinecraftSchem](https://minecraftschem.com/builds/tag/lobby) | rejected (index page) |
| 57 | [Yellow Mediterranean House / Two-Story Village Home - Minecraft Build by RaekonB](https://minecraftschem.com/content/5869/yellow-mediterranean-house-two-story-village-home) | merged §7 (yellow stucco variant) |
| 58 | [Nordic Village Pack - 100 best minecraft builds - PhytorMC](https://phytormc.com/shop/nordic-village-pack/) | merged §6 (Nordic colour variants) |
| 59 | [Minecraft Pixel Art & Map Art Generator - Image to Blocks](https://mctools.gg/pixel-art-generator) | merged taxonomy §11 (pixel/map rules) |
| 60 | [Best Minecraft Cyberpunk Palettes & Block Combinations (2026) / BlockBlend](https://blockblend.app/palettes/cyberpunk) | promoted §31 Cyberpunk + palette idioms |
| 61 | [Cyberpunk Minecraft Schematic & Step-by-Step Guide](https://bloxelizer.com/schematics/cyberpunk) | promoted §31 Cyberpunk |
| 62 | [Byzantine Cross-Dome Chapel — Minecraft — MinePilot](https://www.myminepilot.com/builds/byzantine-cross-dome-chapel) | promoted §19 Byzantine |

## Blocked / not counted

- HTTP HTTP 403 — https://www.planetminecraft.com/project/moorish-palace/
- HTTP HTTP 403 — https://www.planetminecraft.com/project/winter-castle-moorish-english-inspiration/
- HTTP HTTP 403 — https://www.planetminecraft.com/project/minecraft-tutorial-viking-longhouse/
- HTTP HTTP 403 — https://www.planetminecraft.com/project/tropical-island-house-interior-world-download/
- HTTP ERR URLError: <urlopen error [WinError 10060] A connection attempt failed because the connected party did not properly respond after a — https://www.switchbladegaming.com/minecraft/castle-build-guide/
- HTTP HTTP 403 — https://www.minecraftmaps.com/11703-parkour-arena
- HTTP HTTP 403 — https://builtbybit.com/resources/minecraft/builds/hub/
- HTTP HTTP 403 — https://www.minecraftmaps.com/tools/map-art-studio

## Reddit threads (JS/login shell — not counted)

- https://www.reddit.com/r/Minecraftbuilds/comments/1y2nkir/built_a_byzantine_church_roughly_based_on_gus/
- https://www.reddit.com/r/Minecraftbuilds/comments/1c66fxb/i_made_a_moorish_mansion/
- https://www.reddit.com/r/Minecraft/comments/1mm7wx0/ushaped_korean_hanok_build_multistory_courtyards/
- https://www.reddit.com/r/Minecraftbuilds/comments/1s40q7r/brutalist_minecraft_base/
- https://www.reddit.com/r/Minecraftbuilds/comments/1hnhmku/the_frostspire_palace_a_magical_minecraft_ice/
- https://www.reddit.com/r/Minecraftbuilds/comments/1htmwia/islamic_architecture_inspired_build/
- https://www.reddit.com/r/Minecraft/comments/yebjvz/interior_ideas_for_a_castle/
- https://www.reddit.com/r/Minecraft/comments/1o4aj3y/how_to_make_a_proper_enchantment_room/
- https://www.reddit.com/r/Minecraft/comments/covapt/these_are_4_tudor_house_designs_i_made_for_a/
- https://www.reddit.com/r/Minecraft/comments/ibdcjm/armor_and_weapons_storage_room_i_made_should_i/
- https://www.reddit.com/r/Minecraft/comments/1khb1ct/horizontal_pixel_art_generator_for_custom_map/
- https://www.reddit.com/r/Minecraft/comments/354ldt/desert_citadel/
- https://www.reddit.com/r/Minecraft/comments/pg6ujn/mega_base_ideas/

## Listing-only lead (not fetched)

- Korean hanok: `https://www.reddit.com/r/Minecraft/comments/1mm7wx0/ushaped_korean_hanok_build_multistory_courtyards/` (title only) + YouTube hanok tutorial listings (search results, not fetched).
- Moorish/Byzantine listings on Planet Minecraft (HTTP 403 pages; titles used as leads only; Byzantine traits come from the fetched MinePilot page).
