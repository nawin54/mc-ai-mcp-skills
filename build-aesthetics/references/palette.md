# Palette — 3–5 base blocks + 1 accent

A palette is a budget, not a menu. Pick it once, write it down, and spend it
consistently. The most common AI tell is not a wrong block — it is eight
reasonable blocks used evenly on one facade.

## The discipline

- **3–5 base blocks + 1 accent**, chosen before the blockout. Every extra
  material dilutes the read; more than ~6 distinct materials on one facade
  reads as static noise.
- **One accent per sightline.** The accent appears at the entrance, the
  roofline, or the corners — not all three at once.
- **Texture variance without new colors:** stairs, slabs, and walls in the
  *same* family fake depth (stone brick + stone brick stairs + stone brick
  wall on one facade). Shape variety reads richer than color variety.
- **Repeat motifs** (window module, pilaster rhythm) instead of sprinkling
  variety. Repetition is what reads as intent.
- Secondary faces (backs, inner courtyard) drop one palette step: base + one
  lighter variant. Save the accent for the primary sightline.

## Three ready palettes (ids verified common Java ids)

| Role | Harbor stone (default) | Nordic timber | White hotel |
|---|---|---|---|
| Base 1 | `minecraft:stone_bricks` | `minecraft:stripped_spruce_log` | `minecraft:white_concrete` |
| Base 2 | `minecraft:andesite` | `minecraft:spruce_planks` | `minecraft:smooth_stone` |
| Base 3 | `minecraft:cobblestone` | `minecraft:cobblestone` | `minecraft:quartz_block` |
| Roof/deck | `minecraft:spruce_planks` | `minecraft:dark_oak_planks` | `minecraft:smooth_stone` |
| Accent | `minecraft:deepslate_bricks` | `minecraft:dark_oak_planks` | `minecraft:light_gray_concrete` |
| Glass | `minecraft:glass_pane` | `minecraft:glass_pane` | `minecraft:glass` |

Rules of thumb:
- Keep the darkest material at the base (grounding) or the roofline (capping),
  not both.
- Wood accents on stone bases, stone accents on wood bases — never two woods
  fighting for accent.
- White hotel palette is for 5+ floors: large surfaces need a calm palette,
  or the building reads busy from distance.

## Palette idioms from 2026-12 surveys (sources in `style-research-2026-12.md`)

- **Cyberpunk:** black_concrete/obsidian/crying_obsidian + clay/gray_concrete
  mid-tones; limit bright accents to 1-2 (cyan + magenta: sea_lantern, magma)
  and let dark blocks dominate (`BlockBlend`).
- **Indian temple:** terracotta + orange_terracotta + chiseled_red_sandstone
  + brown_concrete + gold accent (`Bloxelizer` block counts).
- **Wild West:** mangrove timber + granite base + black_concrete frames +
  waxed_exposed_cut_copper trim; don't substitute acacia/spruce; unwaxed
  copper keeps oxidizing.
- **Ice palace:** packed_ice/blue_ice + calcite/white_concrete + snow +
  cyan/light_blue glass + sea lantern.
- **Brutalist:** gray_concrete/light_gray_concrete + stone/andesite/deepslate
  texture variance + iron_bars; one colour family, no gold ornament.
- **Dwarven hall:** polished_deepslate/blackstone + andesite/stone_bricks +
  gold accents + magma_block with obsidian kerbs.
- **Hobbit burrow:** grass/moss/dirt/coarse_dirt + cobble/stone_bricks face +
  oak/spruce door + flowers and vines.

## Paths, ground, and edging

- Path: `minecraft:dirt_path` replacing grass with `replace_blocks` along the
  worn line; edge with `minecraft:cobblestone` or `minecraft:andesite` at the
  site row (y=64) as a raised curb, or at y=63 for a flush border.
- Transition ring: coarse dirt, gravel, andesite, and mossy variants in a
  1–3 block band around the pad (see `environment.md`).
- Lighting fixture is part of the palette: pick ONE (`minecraft:lantern`
  hanging true/false) and repeat it. Mixed fixtures read as leftovers.

## Block states as palette

States are cheap visual variety on the same id:

- `minecraft:stone_brick_stairs` with `facing` + `half` for sills and cornices.
- `minecraft:stone_brick_slab` with `type:"top"` for eave shadow lines.
- `minecraft:spruce_trapdoor` with `facing`, `half:"top"`, `open:"false"` as
  shutters — same wood, new read.
- `minecraft:white_banner` with `rotation:"8"` (wall-hung) beside doors.

Confirm state support first: adapters without block-state capability reject
`states`; drop to shape-only blocks on those.

## Verification pass

After the detail wave, run one palette pass with `scan_region`
(`detail:"palette"`) over the facade box. If the top-12 palette contains ids
you did not choose, find them (`get_block` on suspicious spots) and either
adopt them into the palette or `replace_blocks` them out. The palette in the
world must match the palette on paper.
