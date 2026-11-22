# ECHO — Design realism, H21-H25 + Trial 5/6 graphics pass 7 (Nov 22, 2026)

Seventh graphics pass, sprint 2 of the third batch of 10 Hunter set
("nah do the other sprints then do it right after"). Pass 5 dressed
the five hero maps; pass 6 dressed Trial 2/3/4/7, China 105, Egypt
2650, FAR, sewers, campus. This pass dresses the maps those two
never touched — the five new H21-H25 historic maps (Frombork 1543,
Brno 1865, Paris 1885, Gombe 1960, Silver Spring 1962) plus the two
Trial maps that still reuse the same Trial material story with no
dressing of their own (Trial 5 courthouse, Trial 6 family home) —
with 6 new textures, three real prop models, a rainforest HDRI, and
30 more dressing items.

## 1. No reused keys this pass

Pass 6 found two of its eight slugs already on disk since pass 1 and
had to re-key them as reused keys. This pass checked all six texture
slugs against the on-disk catalogue before downloading: none was
already sourced. Every key here is new, and the one-slug-one-key
check in `echo_validate._sourced` still guards the whole catalogue
(90 keys, 90 slugs).

## 2. Three keys whose names lie about their colour

Pass 7 measured every new texture (64x64 downsample average RGB of
the diff) and three of the six are dishonest about what they are.
They are not fixed by re-documenting them — they are pinned in the
validator so a later pass cannot silently re-tint them, and their
dressing uses are narrowed to what they actually are:

| Key | Measured average | What it actually is, and how it is used |
|---|---|---|
| `MI_Wood_Paneled_Dark` (`dark_paneled_wood`) | **#291511 — genuinely very dark brown** | Dark panelled wood: Silver Spring study panelling and desk, Trial 5 courtroom bench and archive shelves, Paris lab bench, Frombork tower desk. **This fills the dark-wood need pass 5 left open** — `MI_Walnut_Black` is pale tan #AB947E and stays the pale trim. |
| `MI_Forest_Floor` (`forest_floor`) | **#A07F57 — dry leaf-litter brown, NOT green** | Leaf litter underfoot only: Gombe clearing, forest ground, jungle trail. Never as a green jungle floor — the green jungle floor need stays open. |
| `MI_Tile_White_Long` (`long_white_tiles`) | **#CDC6B5 — warm cream, NOT clinical white** | Aged tile only: Paris lab floor and wall, Trial 5 courtroom floor, Trial 6 bathroom. Never where a bright white tile is the point. |

The other three measure as advertised: castle brick #87785D warm
mid-brown, farm soil #573F27 dark brown, old linoleum #B0834F warm
ochre.

## 3. What was downloaded (Poly Haven, CC0)

Downloaded with `/tmp/download_graphics7.py` (kept outside the
repo). Poly Haven's API was up for this pass, so slugs and md5s came
from `https://api.polyhaven.com/files/<slug>` directly; every file was
still md5/sha256-checked on download and recorded in
`Content/ECHO/Imported/MANIFEST.json`. No login was needed or used.

**6 textures, 18 files** — diff + normal + rough each, DirectX
normals. One at 2k (the castle brick — the tower is a hero surface
for H21), five at 1k:

| Slug | Res | Catalogue key | Use |
|---|---|---|---|
| `castle_brick_01` | 2k | `MI_Brick_Castle` | Castle brick — Frombork cathedral tower and cathedral wall/floor, Trial 5 courthouse steps |
| `farm_soil` | 1k | `MI_Soil_Farm` | Farm soil — Brno monastery garden pea beds and path, Gombe termite mound, Silver Spring garden beds |
| `long_white_tiles` | 1k | `MI_Tile_White_Long` | Long white tiles — Paris lab floor and wall, Trial 5 courtroom floor, Trial 6 bathroom |
| `forest_floor` | 1k | `MI_Forest_Floor` | Forest floor — Gombe clearing, forest ground, jungle trail |
| `dark_paneled_wood` | 1k | `MI_Wood_Paneled_Dark` | Dark panelled wood — Silver Spring study, Trial 5 courtroom, Paris lab bench, Frombork tower desk |
| `old_linoleum_flooring_01` | 1k | `MI_Linoleum_Old` | Old linoleum — Trial 6 family kitchen and post office floor |

**3 models, 7 files** — FBX 1k + diff JPG each (the television also
ships a roughness JPG):

| Model | Use |
|---|---|
| `vintage_microscope` | Pasteur's lab bench microscope, Paris 1885 (2 placements on the bench) |
| `seadogs_compass` | Copernicus's tower desk compass, Frombork 1543 (2 placements on the desk) |
| `Television_01` | 1990s family home television, Trial 6 (2 placements in the living room) |

**1 HDRI, 1 file** — `rainforest_trail` (1k `.hdr`), the rainforest
canopy sky for Gombe 1960. The HDRI to-pull list stays empty: 12
HDRIs on disk, none left to pull.

Totals after this pass: **90 texture keys, 24 models, 12 HDRIs**
on disk in `Content/ECHO/Imported/` — 430 files, ~345 MB.
`Content/ECHO/Imported/` grew ~23 MB in this pass (26 files).

## 4. Dressing: 30 new items across 7 maps

Four to six per map, all in `graphics_detail7.DRESSING_EXTRA_7`, all
inside the maps' playable bounds, all fictional brands only
(Lakemont Ledger, Lucky Star Deli, Rivers Industries) — never real
brands:

| Map | The new items | What changes, in theory |
|---|---|---|
| `L_Historic_Frombork1543` | Castle brick tower wall, cathedral wall and floor, street wall; dark wood study floor and tower desk | The tower stops being bare greybox: old brick underfoot and overhead, a dark wood desk the compass sits on. |
| `L_Historic_Brno1865` | Farm-soil pea beds and garden path, castle brick monastery wall, dark wood garden bench | The garden stops being flat ground: turned earth in the beds, a path between them, a monastery wall behind. |
| `L_Historic_Paris1885` | Cream tile lab floor and wall, dark wood lab bench, castle brick courtyard wall | The lab stops being a bare room: tile underfoot and on the wall, a dark bench the microscope sits on. |
| `L_Historic_Gombe1960` | Leaf-litter clearing ground, trail, camp ground; farm-soil termite mound | The clearing stops being flat ground: brown leaf litter underfoot, a soil mound at its centre — the termite mound is the bright object. |
| `L_Historic_SilverSpring1962` | Dark wood study panel wall, floor, desk; farm-soil garden beds | The study stops being a bare room: dark panelling on the wall, a dark desk, a garden outside the window. |
| `L_Trial5_Courthouse1980s` | Dark wood court panelling, archive shelves; cream tile court floor; castle brick court steps | The courthouse stops being bare greybox: panelled walls, a tile floor, an archive that reads as a room full of shelves. |
| `L_Trial6_Family1990s` | Ochre linoleum kitchen and post office floors, dark wood family floor, cream tile bathroom | The family home stops being bare greybox: a linoleum kitchen, a dark wood living room, a tiled bathroom — a 1990s home, not a box. |

Model placements (6): 2 microscopes on the Paris lab bench, 2
compasses on the Frombork tower desk, 2 televisions in the Trial 6
living room.

## 5. Lighting polish: 7 entries, one per dressed map

`graphics_detail7.LIGHTING_POLISH_7` ties the new materials into
the rigs: Frombork is a dusk study (150 lux key) so the castle brick
reads under candle warm; Brno is a noon garden (280 lux) so the soil
reads in sun; Paris is a gaslight lab at dusk (60 lux) so the cream
tile catches the lamp and the dark bench goes near-black; Gombe is
hard noon sun through the canopy (340 lux) from the `rainforest_trail`
HDRI; Silver Spring is a lamp-warm dusk study (80 lux) so the dark
panelling reads as panelling, not a black void; Trial 5 is a
fluorescent civic interior (90 lux); Trial 6 is a warm domestic
evening (70 lux) with the television as the bright object.

## 6. Wiring and validation

- `graphics_detail7.py` (new): the extended 6-key catalogue with
  per-key tuning (roughness / metalness / normal strength /
  measured base colour), the HDRI environment record, the 7
  lighting-polish entries, the 30 dressing items, the 6 model
  placements, and `validate_graphics_detail7()` (0 errors).
  It checks tuning ranges, hex colours, licence records, files
  on disk (res-aware filenames), key collisions against the
  pass-2/3/4/5/6 catalogues and the base catalogue, the three
  honest measurements, HDRI files / maps / states, dressing bounds
  and label collisions, banned brands, and model FBX files.
- `assets_sourced.py`: now records **90 sourced assets, 24
  models, 12 HDRIs**; `validate_sourced_assets()` passes.
- `settings.py`: `SOURCED_TEXTURES` now has **90 keys** and the
  commented `MATERIAL_OVERRIDES` lines cover all 90 — the
  laptop step is now 90 Material Instances to create (was 84).
- `performance.py`: LOD guidance for the 3 new models
  (microscope 2, compass 2, television 2).
- `echo_validate.py`: new `_graphics_detail7()` section pins 6
  keys / 1 at 2k / 1 HDRI / 7 polish / 30 dressing / 6
  placements and the three honest measurements; the `_sourced`
  section now pins 90 / 24 / 12; the `_unreal_ready` section
  now pins 90 MIs. Full `echo_validate.py` PASSED;
  `intro_validate.py` OK; `Kit/tools/mock_run.py` 0 failures on
  all targets; audit 18 findings, 0 FIX, 18 notes (unchanged).

## 7. What changed, in theory vs in-engine

In theory (the data): the five new historic maps and the two Trial
maps now have a material story each — castle brick + dark wood at
Frombork, soil + brick at Brno, cream tile + dark wood in Paris,
leaf litter + soil at Gombe, dark wood + soil at Silver Spring,
dark wood + cream tile in the courthouse, linoleum + dark wood in
the family home. The lab has a microscope, the tower has a compass,
the family home has a television, Gombe has a rainforest sky.

In-engine (the truth): **nothing has changed yet.** No
Material Instance exists, no texture is imported, no dressing
item is placed, no HDRI is a sky. All of it is text and files
on disk. The first time any of this is visible is when Hunter
opens the project on his laptop, imports per
`Docs/ASSETS-SOURCED.md` §4, creates the 90 Material
Instances, and runs PIE. The mock run still shows the same
warnings as before: mannequins in bind pose, no walk animation,
no MetaHuman cast, no Echo car mesh.

## 8. What is still NOT real

- **No green jungle floor.** `MI_Forest_Floor` is dry leaf-litter
  brown; there is still no green jungle floor texture. A Fab
  jungle-floor material, or a derived greening of the leaf litter,
  is the fix if Hunter wants the Gombe ground to read green.
- **No bright white tile.** `MI_Tile_White_Long` is warm cream;
  `MI_Tile_Blue_Ceramic` (derived) remains the blue tile.
- **No MetaHumans, no Echo car mesh, no Fab downloads, no
  `.uasset` files.** The microscope, compass, and television are
  the first real small props for the historic maps; the cast, the
  car, the weapons, the spider, the elevator car, and the convoy
  are still specs on the laptop list.
- **No in-engine screenshot.** The seven maps are more dressed
  in data, not more proven in the editor. The QA cases D7-01–
  D7-08 in `Docs/qa-playtest.md` are all NOT RUN, like every
  other case in the repo.
