# ECHO — Design realism, H26-H30 graphics pass 8 (Nov 22, 2026)

Eighth graphics pass, sprint 2 of the fourth batch of 10 Hunter set
("Keep building 5 more sprints please"). Pass 7 dressed the five
H21-H25 historic maps plus Trial 5/6. This pass dresses the five new
H26-H30 historic maps (Alexandria c. 300 BCE, Croton c. 530 BCE,
London 1928, Pittsburgh 1955, London 1953) — with 6 new textures,
three real prop models, a harbour sunset HDRI, and 30 more dressing
items.

Trial 1 was checked for this pass and is NOT dressed again: it
already has dressing in `graphics_detail.py` (the base pass) — a
street wall, bodega front, and Cortaz marks on
`L_Trial1_Riverside2008`. Re-dressing it would duplicate labels, not
add depth.

This pass also starts the Blender line: four bpy scripts under
`Kit/blender/` that Hunter runs locally in Blender to generate the
props the free sites do not cover (Miami High locker row, Echo car
dashboard, Rivers office wall map, 1980s classroom desk) and export
FBX for Unreal. See §7 and `Kit/blender/README.md`.

## 1. No reused keys this pass

Pass 6 found two of its eight slugs already on disk since pass 1 and
had to re-key them as reused keys. This pass checked all six texture
slugs against the on-disk catalogue before downloading: none was
already sourced. Every key here is new, and the one-slug-one-key
check in `echo_validate._sourced` still guards the whole catalogue
(96 keys, 96 slugs).

## 2. Four keys whose names lie about their colour

Pass 8 measured every new texture (64x64 downsample average RGB of
the diff) and four of the six are dishonest about what they are.
They are not fixed by re-documenting them — they are pinned in the
validator so a later pass cannot silently re-tint them, and their
dressing uses are narrowed to what they actually are:

| Key | Measured average | What it actually is, and how it is used |
|---|---|---|
| `MI_Sandstone_White` (`white_sandstone_blocks_02`) | **#B2A38F — pale warm sandstone, NOT white** | Warm beige-grey stone: Alexandria library walls and garden walls, Croton school walls. Never where a bright white stone is the point. |
| `MI_Mosaic_Old` (`old_mosaic_floor`) | **#695C49 — dark olive-brown, NOT bright tesserae** | Old mosaic floors only: Alexandria library floor, Croton school floor, London 1953 courtyard. |
| `MI_Brick_Villa` (`brick_villa_floor`) | **#413222 — very dark brown, NOT red brick** | Old dark brick underfoot: Croton courtyard floor and wall. |
| `MI_Wood_Painted_Black` (`black_painted_planks`) | **#191A1F — near-black blue-grey, genuinely near-black** | Darkroom floor and wall, London 1953. **This fills the black-wood need pass 5 left open** — `MI_Wood_Paneled_Dark` is very dark brown #291511, this is darker. |

The other two measure as advertised: dirty tiles #43220F dark
olive-brown grime (the dirt is the point), brown floor tiles #886E54
mid warm brown.

## 3. What was downloaded (Poly Haven, CC0)

Downloaded with `/tmp/download_graphics8.py` (kept outside the
repo). Poly Haven's API was up for this pass, so slugs and md5s came
from `https://api.polyhaven.com/files/<slug>` directly; every file was
still md5/sha256-checked on download and recorded in
`Content/ECHO/Imported/MANIFEST.json`. No login was needed or used.

**6 textures, 18 files** — diff + normal + rough each, DirectX
normals. One at 2k (the white sandstone — the library is a hero
surface for H26), five at 1k:

| Slug | Res | Catalogue key | Use |
|---|---|---|---|
| `white_sandstone_blocks_02` | 2k | `MI_Sandstone_White` | White sandstone — Alexandria library walls and garden walls, Croton school walls |
| `old_mosaic_floor` | 1k | `MI_Mosaic_Old` | Old mosaic — Alexandria library floor, Croton school floor, London 1953 courtyard |
| `brick_villa_floor` | 1k | `MI_Brick_Villa` | Villa brick — Croton courtyard floor and wall |
| `dirty_tiles` | 1k | `MI_Tile_Dirty` | Dirty tiles — London 1928 lab floor and wall, Pittsburgh 1955 ward wall |
| `brown_floor_tiles` | 1k | `MI_Tile_Brown_Floor` | Brown floor tiles — Pittsburgh 1955 lab and ward floors |
| `black_painted_planks` | 1k | `MI_Wood_Painted_Black` | Black painted planks — London 1953 darkroom floor and wall |

**3 models, 5 files** — FBX 1k each; the vase also ships diff +
rough JPGs, the encyclopedia set and the camera ship no include
textures at 1k (the API include set is empty for both):

| Model | Use |
|---|---|
| `book_encyclopedia_set_01` | Euclid's library encyclopedia set, Alexandria 300 BCE (2 placements on the scroll table) |
| `antique_ceramic_vase_01` | Pythagoras's school ceramic vase, Croton 530 BCE (2 placements: school and courtyard) |
| `Camera_01` | Franklin's darkroom camera, London 1953 (2 placements on the darkroom bench) |

**1 HDRI, 1 file** — `small_harbour_sunset` (1k `.hdr`), the harbour
sunset sky for Alexandria 300 BCE. The HDRI to-pull list stays
empty: 13 HDRIs on disk, none left to pull.

Totals after this pass: **96 texture keys, 27 models, 13 HDRIs**
on disk in `Content/ECHO/Imported/` — 460 files, ~378 MB.
`Content/ECHO/Imported/` grew ~23 MB in this pass (24 files).

## 4. Dressing: 30 new items across 5 maps

Six per map, all in `graphics_detail8.DRESSING_EXTRA_8`, all
inside the maps' playable bounds, all fictional brands only
(Lakemont Ledger, Lucky Star Deli, Rivers Industries) — never real
brands:

| Map | The new items | What changes, in theory |
|---|---|---|
| `L_Historic_Alexandria300` | Sandstone library wall, floor mosaic, scroll table; mosaic garden path, sandstone garden and street walls | The library stops being bare greybox: pale warm stone walls, a dark mosaic floor, a stone scroll table the encyclopedia set sits on, a harbour sunset outside. |
| `L_Historic_Croton530` | Dark villa-brick courtyard floor and wall, sandstone school wall, mosaic school floor, sandstone sand table and street wall | The school stops being a bare room: dark brick underfoot in the courtyard, a mosaic floor inside, a stone table with the triangle drawn in sand. |
| `L_Historic_London1928` | Dirty tile lab floor and wall, dark wood lab bench and petri shelf, dirty tile courtyard floor, castle brick courtyard wall | The lab stops being a bare room: grimy tile underfoot and on the wall, a dark bench the plates sit on — the dirt is the point, it is 1928. |
| `L_Historic_Pittsburgh1955` | Brown tile lab floor and wall, brown tile ward floor, dirty tile ward wall, dark wood lab bench, castle brick street wall | The clinic stops being bare greybox: brown tile in the lab and the ward, a grimy ward wall, a dark bench the vials sit on. |
| `L_Historic_London1953` | Near-black plank darkroom floor and wall, dark wood darkroom bench, mosaic courtyard floor, sandstone courtyard and street walls | The darkroom stops being a bare room: near-black planks, a dark bench the camera sits on, a mosaic courtyard outside the door. |

Model placements (6): 2 encyclopedia sets on the Alexandria scroll
table, 2 vases in the Croton school and courtyard, 2 cameras on the
Franklin darkroom bench.

## 5. Lighting polish: 5 entries, one per dressed map

`graphics_detail8.LIGHTING_POLISH_8` ties the new materials into
the rigs (the rigs themselves live in `graphics_detail3.py` since
sprint 1 of this batch): Alexandria is a dusk harbour (140 lux key)
so the pale sandstone reads warm under the sunset HDRI; Croton is
hard noon sun (300 lux) on the dark villa brick; London 1928 is a
gaslight lab at dusk (55 lux) so the dirty tile goes near-black in
the corners; Pittsburgh is a fluorescent clinic interior (95 lux);
London 1953 is a darkroom safelight (25 lux) — near-black planks,
the red lamp the only warm light, the photograph the bright object.

## 6. Wiring and validation

- `graphics_detail8.py` (new): the extended 6-key catalogue with
  per-key tuning (roughness / metalness / normal strength /
  measured base colour), the HDRI environment record, the 5
  lighting-polish entries, the 30 dressing items, the 6 model
  placements, and `validate_graphics_detail8()` (0 errors).
  It checks tuning ranges, hex colours, licence records, files
  on disk (res-aware filenames), key collisions against the
  pass-2/3/4/5/6/7 catalogues and the base catalogue, the four
  honest measurements, HDRI files / maps / states, dressing bounds
  and label collisions, banned brands, and model FBX files.
- `assets_sourced.py`: now records **96 sourced assets, 27
  models, 13 HDRIs**; `validate_sourced_assets()` passes.
- `settings.py`: `SOURCED_TEXTURES` now has **96 keys** and the
  commented `MATERIAL_OVERRIDES` lines cover all 96 — the
  laptop step is now 96 Material Instances to create (was 90).
- `performance.py`: LOD guidance for the 3 new models
  (encyclopedia set 2, vase 2, camera 2).
- `echo_validate.py`: new `_graphics_detail8()` section pins 6
  keys / 1 at 2k / 1 HDRI / 5 polish / 30 dressing / 6
  placements and the four honest measurements; the `_sourced`
  section now pins 96 / 27 / 13; the `_unreal_ready` section
  now pins 96 MIs. Full `echo_validate.py` PASSED;
  `intro_validate.py` OK; `Kit/tools/mock_run.py` 0 failures on
  all targets; audit 18 findings, 0 FIX, 18 notes (unchanged).

## 7. Blender props — new this pass

Four bpy scripts under `Kit/blender/`, written for Hunter to run
locally in Blender on his computer (no Blender is installed on
this VM, so they are syntax-checked only — never run in Blender):

- `locker_row.py` — Miami High 1989 locker row, 6 lockers with
  doors, vent slits, handles, number plates, shared plinth.
- `echo_dashboard.py` — Echo car dashboard + centre console,
  gauge pods, screen, shifter, steering wheel (torus, six-spoke
  bars, hub) on a column.
- `wall_map_frame.py` — Rivers office wall map, 2.40 x 1.60 m,
  frame rails, map panel, 8 pins marking the Squad's posts,
  legend plate.
- `classroom_desk_1989.py` — 1980s classroom desk with attached
  chair, modesty panel, book tray, leg panels.

Each script is self-contained, runs headless via
`blender --background --python <script>.py`, and exports FBX to
`Content/ECHO/Imported/Blender/<name>.fbx` (override with
`ECHO_BLENDER_OUT`). Built in metres, exported with
`global_scale=100` so 1 m becomes 100 cm in Unreal. See
`Kit/blender/README.md` for the exact commands, the import notes,
and the honest status: the first run on Hunter's machine is the
real test — run one script, import its FBX, check the scale and
the shape, then run the rest.

## 8. What changed, in theory vs in-engine

In theory (the data): the five new historic maps now have a
material story each — pale sandstone + dark mosaic at Alexandria,
dark villa brick + mosaic at Croton, grimy tile + dark wood in
London 1928, brown tile + grimy ward wall in Pittsburgh,
near-black planks + dark wood in London 1953. The library has an
encyclopedia set, the school has a vase, the darkroom has a camera,
Alexandria has a harbour sunset sky. Four Blender scripts wait to
be run for the locker row, the Echo dashboard, the wall map, and
the 1989 classroom desk.

In-engine (the truth): **nothing has changed yet.** No
Material Instance exists, no texture is imported, no dressing
item is placed, no HDRI is a sky, no Blender script has run. All
of it is text and files on disk. The first time any of this is
visible is when Hunter opens the project on his laptop, imports
per `Docs/ASSETS-SOURCED.md` §4, creates the 96 Material
Instances, runs the Blender scripts, and runs PIE. The mock run
still shows the same warnings as before: mannequins in bind pose,
no walk animation, no MetaHuman cast, no Echo car mesh.

## 9. What is still NOT real

- **No bright white stone.** `MI_Sandstone_White` is pale warm
  beige #B2A38F; there is still no bright white stone texture.
- **No bright mosaic.** `MI_Mosaic_Old` is dark olive-brown
  #695C49; a bright tesserae floor is still unsourced.
- **No red brick floor.** `MI_Brick_Villa` is very dark brown
  #413222; the red brick is `MI_Brick_Red` / `MI_Brick_Painted`,
  not a floor.
- **No MetaHumans, no Echo car mesh, no Fab downloads, no
  `.uasset` files.** The encyclopedia set, vase, and camera are
  the first real small props for the H26-H30 maps; the cast, the
  car, the weapons, the spider, the elevator car, and the convoy
  are still specs on the laptop list. The four Blender props are
  scripts, not meshes — they become meshes only when Hunter runs
  them.
- **No in-engine screenshot.** The five maps are more dressed
  in data, not more proven in the editor. The QA cases D8-01–
  D8-08 in `Docs/qa-playtest.md` are all NOT RUN, like every
  other case in the repo.
