# ECHO — Design realism, hero maps second layer, graphics pass 9 (Nov 22, 2026)

Ninth graphics pass, sprint 1 of the fifth batch of 5 Hunter set
("do 5 more", with "next sprint focus on detail and visuals").
Passes 2–8 dressed the base maps, the historic maps, and the
H21–H30 maps. This pass goes back to the maps that carry the first
impression — the vertical-slice-1 hero maps (gala, Rivers home, lab,
Trial 1 Riverside 2008) plus Miami High 1989 — and gives them a
second material layer: 6 new textures, three real prop models, an
evening-street HDRI, and 30 more dressing items.

Trial 1 was checked for this pass and IS dressed again, unlike pass
8: pass 8 skipped it because re-dressing it would duplicate labels.
Pass 9 adds new material labels, not duplicates — the base pass gave
Trial 1 a street wall, a bodega front, and Cortaz marks; this pass
adds the brick bodega wall, the concrete-tile sidewalk, the worn-tile
bodega floor, the hardwood Cortaz flat floor, the plaster alley wall,
and the terrazzo bodega step. No label repeats, no collision.

This pass also continues the Blender line: four more bpy scripts
under `Kit/blender/` that Hunter runs locally in Blender to generate
the props the free sites do not cover (Echo car exterior body +
wheels, Death Squad convoy truck, Miami High trophy case, gala stage
podium) and export FBX for Unreal. See §7 and `Kit/blender/README.md`.

## 1. No reused keys this pass

Pass 6 found two of its eight slugs already on disk since pass 1 and
had to re-key them as reused keys. This pass checked all six texture
slugs against the on-disk catalogue before downloading: none was
already sourced. Every key here is new, and the one-slug-one-key
check in `echo_validate._sourced` still guards the whole catalogue
(102 keys, 102 slugs).

## 2. Three keys whose names lie about their colour

Pass 9 measured every new texture (64x64 downsample average RGB of
the diff) and three of the six are dishonest about what they are.
They are not fixed by re-documenting them — they are pinned in the
validator so a later pass cannot silently re-tint them, and their
dressing uses are narrowed to what they actually are:

| Key | Measured average | What it actually is, and how it is used |
|---|---|---|
| `MI_Terrazzo_Tiles` | #896C56 warm mid-brown | Warm brown terrazzo, NOT grey — the speckled grey school floor is still unsourced; this is the warm brown one. Miami hallway and library floors, gala stage apron, bodega step. |
| `MI_Plaster_White` | #8D877A mid grey-beige | Grey-beige plaster, NOT white — the bright-white gap pass 8 left open stays open; no bright white stone or plaster yet. Gala walls, home bedroom wall, lab and control walls, Trial 1 alley wall, Miami hallway wall. |
| `MI_Brick_Red_Large` | #A97352 warm brick-red brown | Genuinely redder than the dark villa brick #413222 — the large-format red brick. Trial 1 bodega wall, home fireplace wall, lab stair wall, Miami school wall. |

The other three are honest: `MI_Wood_Floor_Hardwood` is warm mid
brown hardwood #7F5F42, `MI_Tile_Worn_Floor` is dark warm grey-brown
worn tile #4A443A, `MI_Concrete_Tiles` is warm mid-brown grey
concrete tile #695946.

## 3. What was downloaded (Poly Haven, CC0)

Downloaded with `/tmp/download_graphics9.py` (kept outside the
repo). Poly Haven's API was up for this pass, so slugs and md5s came
from `https://api.polyhaven.com/files/<slug>` directly; every file was
still md5/sha256-checked on download and recorded in
`Content/ECHO/Imported/MANIFEST.json`. No login was needed or used.

**6 textures, 18 files** — diff + normal + rough each, DirectX
normals. One at 2k (the terrazzo — the Miami hallway is a hero
surface for the 1989 map), five at 1k:

| Slug | Res | Catalogue key | Use |
|---|---|---|---|
| `terrazzo_tiles` | 2k | `MI_Terrazzo_Tiles` | Terrazzo tiles — Miami High hallway and library floors, gala stage apron, bodega step |
| `wood_floor` | 1k | `MI_Wood_Floor_Hardwood` | Hardwood floor — Rivers home hallway and living room, lab control room, Miami gym, Trial 1 Cortaz flat |
| `large_red_bricks` | 1k | `MI_Brick_Red_Large` | Large red bricks — Trial 1 bodega wall, Rivers home fireplace wall, lab stair wall, Miami school wall |
| `white_plaster_02` | 1k | `MI_Plaster_White` | White plaster — gala walls, Rivers home bedroom wall, lab and control walls, Trial 1 alley wall, Miami hallway wall |
| `worn_tile_floor` | 1k | `MI_Tile_Worn_Floor` | Worn tile floor — lab server floor, Rivers home kitchen floor, Trial 1 bodega floor, gala backstage floor |
| `concrete_tiles` | 1k | `MI_Concrete_Tiles` | Concrete tiles — gala entry, Rivers home garage floor, lab cage floor, Trial 1 sidewalk, Miami street floor |

**3 models, 7 files** — FBX 1k each; the covered car and the
grandfather clock ship one diff JPG each, the display shelves ship
diff + rough JPGs:

| Model | Use |
|---|---|
| `covered_car` | Draped Echo on the gala turntable + covered car in Rivers garage (2 placements) |
| `vintage_grandfather_clock_01` | Grandfather clock in Rivers home hallway + Miami library (2 placements) |
| `wooden_display_shelves_01` | Display shelves in the Miami library + Rivers home study (2 placements) |

**1 HDRI, 1 file** — `modern_evening_street` (1k `.hdr`), the
evening street sky for Trial 1 Riverside 2008 at night. The HDRI
to-pull list stays empty: 14 HDRIs on disk, none left to pull.

Totals after this pass: **102 texture keys, 30 models, 14 HDRIs**
on disk in `Content/ECHO/Imported/` — 492 files, ~420 MB.
`Content/ECHO/Imported/` grew ~20 MB in this pass (26 new files).

## 4. Dressing: 30 new items across 5 maps

Six per map, all in `graphics_detail9.DRESSING_EXTRA_9`, all
inside the maps' playable bounds, all fictional brands only
(Lakemont Ledger, Lucky Star Deli, Rivers Industries) — never real
brands:

| Map | The new items | What changes, in theory |
|---|---|---|
| `L_Prologue_Gala` | Grey-beige plaster gala wall, stage back, and press wall; concrete tile entry; worn tile backstage floor; hardwood green-room floor | The gala stops being bare marble and drape: plaster walls that bounce the chandelier gold, a tile entry underfoot, a worn backstage floor, a warm green-room floor. |
| `L_Intro_RiversHome` | Hardwood hallway floor; grey-beige plaster bedroom wall; worn tile kitchen floor; concrete tile garage floor; red brick fireplace wall; terrazzo entry step | The home stops being all parquet and rug: hardwood in the hall, tile in the kitchen, a red brick fireplace wall, a terrazzo step at the door. |
| `L_Intro_Lab` | Worn tile server floor; grey-beige plaster lab and control walls; concrete tile cage floor; hardwood control floor; red brick stair wall | The lab stops being painted concrete everywhere: worn tile under the servers, a hardwood control floor as the one warm surface, a red brick stair wall. |
| `L_Trial1_Riverside2008` | Red brick bodega wall; concrete tile sidewalk; worn tile bodega floor; hardwood Cortaz flat floor; grey-beige plaster alley wall; terrazzo bodega step | The street stops being plain pavement: a red brick bodega wall catching the streetlight, a tile sidewalk going near-black in the wet, a hardwood floor inside the Cortaz flat. |
| `L_Miami1989` | Warm brown terrazzo hallway and library floors; hardwood gym floor; grey-beige plaster hallway wall; concrete tile street floor; red brick school wall | The school stops being bare greybox: warm terrazzo in the halls and the library, an amber hardwood gym floor, a red brick wall outside. |

Model placements (6): 2 covered cars (gala turntable, Rivers
garage), 2 grandfather clocks (Rivers hallway, Miami library), 2
display shelves (Miami library, Rivers study).

## 5. Lighting polish: 5 entries, one per dressed map

`graphics_detail9.LIGHTING_POLISH_9` ties the new materials into
the rigs (the rigs themselves live in `graphics_detail3.py` since
sprint 1 of this batch): the gala is a warm chandelier interior (50
lux key) so the grey-beige plaster reads warm gold and the covered
car is the bright object; Rivers home is a warm evening interior
(32 lux) with the clock face catching the key; the lab is a cool
portal key (38 lux) over worn tile, the hardwood control floor the
one warm object; Trial 1 is night street from the evening HDRI (18
lux) with the Lucky Star neon the bright object; Miami is golden-hour
sunset (650 lux key) from the Venice HDRI (pass 5) so the warm
terrazzo hallway glows and the gym floor goes amber.

## 6. Wiring and validation

- `graphics_detail9.py` (new): the extended 6-key catalogue with
  per-key tuning (roughness / metalness / normal strength /
  measured base colour), the HDRI environment record, the 5
  lighting-polish entries, the 30 dressing items, the 6 model
  placements, and `validate_graphics_detail9()` (0 errors).
  It checks tuning ranges, hex colours, licence records, files
  on disk (res-aware filenames), key collisions against the
  pass-2/3/4/5/6/7/8 catalogues and the base catalogue, the three
  honest measurements, HDRI files / maps / states, dressing bounds
  and label collisions, banned brands, and model FBX files.
- `assets_sourced.py`: now records **102 sourced assets, 30
  models, 14 HDRIs**; `validate_sourced_assets()` passes. The
  dicts are pass-grouped, not sorted — the pass-9 entries append
  at the end of each dict, like every earlier pass. (The wiring
  script first tried sorted insertion and a pprint transform that
  could not reproduce the file's continuation columns — the file
  was built per-pass with fixed columns 31/20/37 for textures, so
  the entries are now written from a template validated against
  the `MI_Sandstone_White` block.)
- `settings.py`: `SOURCED_TEXTURES` now has **102 keys** and the
  commented `MATERIAL_OVERRIDES` lines cover all 102 — the
  laptop step is now 102 Material Instances to create (was 96).
  (Same lesson here: the last entry has no trailing comma, so the
  append anchor has to be the dict's closing `}` on its own line,
  not the first `}\n` after the dict start — the first draft of
  the wiring script glued the new Terrazzo line onto the
  Wood_Painted_Black line and `settings.py` would not compile.
  Fixed the anchor, fixed the file, re-ran.)
- `performance.py`: LOD guidance for the 3 new models
  (covered car 2, grandfather clock 2, display shelves 2).
- `echo_validate.py`: new `_graphics_detail9()` section pins 6
  keys / 1 at 2k / 1 HDRI / 5 polish / 30 dressing / 6
  placements and the three honest measurements; the `_sourced`
  section now pins 102 / 30 / 14; the `_unreal_ready` section
  now pins 102 MIs. Full `echo_validate.py` PASSED;
  `intro_validate.py` OK; `Kit/tools/mock_run.py` 0 failures on
  all targets; QA cases 428 → 436 (D9-01–D9-08, all NOT RUN).

## 7. Blender props — four more this pass

Four bpy scripts under `Kit/blender/`, written for Hunter to run
locally in Blender on his computer (no Blender is installed on
this VM, so they are syntax-checked only — never run in Blender):

- `echo_car_body.py` — Echo car exterior body panels + wheels,
  4.60 x 1.90 x 1.35 m low sleek coupe: floor pan, body slab with
  bevelled nose and tail, glasshouse cabin, hood and trunk lids,
  front and rear light bars, side skirts, four wheels.
- `convoy_truck.py` — Death Squad convoy truck, 7.00 x 2.50 x
  3.20 m boxy troop truck: chassis, cab with windshield slab,
  grille and front bumper, six wheels, roof light bar.
- `trophy_case.py` — Miami High 1989 hallway trophy case, 1.80 x
  0.50 x 2.00 m: plinth, wood frame, glass front slab, three
  shelves of trophies.
- `gala_podium.py` — Gala stage podium, 0.70 x 0.55 x 1.20 m:
  weighted base, tapered column, slanted reading top, front logo
  plate, mic head.

Each script is self-contained, runs headless via
`blender --background --python <script>.py`, and exports FBX to
`Content/ECHO/Imported/Blender/<name>.fbx` (override with
`ECHO_BLENDER_OUT`). Built in metres, exported with
`global_scale=100` so 1 m becomes 100 cm in Unreal. All four face
+Y (front). See `Kit/blender/README.md` for the exact commands,
the import notes, and the honest status: the first run on Hunter's
machine is the real test — run one script, import its FBX, check
the scale and the shape, then run the rest.

## 8. What changed, in theory vs in-engine

In theory (the data): the five hero maps now have a second material
layer each — grey-beige plaster and concrete tile at the gala, warm
hardwood and red brick at home, worn tile and hardwood in the lab,
red brick and near-black tile sidewalk at Trial 1, warm terrazzo and
amber hardwood at Miami High. The gala has a draped Echo on the
turntable, the home has a grandfather clock in the hall, the Miami
library has a clock and display shelves, Trial 1 has an evening
street sky. Four Blender scripts wait to be run for the car body,
the convoy truck, the trophy case, and the gala podium.

In-engine (the truth): **nothing has changed yet.** No
Material Instance exists, no texture is imported, no dressing
item is placed, no HDRI is a sky, no Blender script has run. All
of it is text and files on disk. The first time any of this is
visible is when Hunter opens the project on his laptop, imports
per `Docs/ASSETS-SOURCED.md` §4, creates the 102 Material
Instances, runs the Blender scripts, and runs PIE. The mock run
still shows the same warnings as before: mannequins in bind pose,
no walk animation, no MetaHuman cast, no Echo car mesh.

## 9. What is still NOT real

- **No bright white stone or plaster.** `MI_Plaster_White` is
  grey-beige #8D877A and `MI_Sandstone_White` is pale warm beige
  #B2A38F; there is still no bright white stone texture.
- **No grey terrazzo.** `MI_Terrazzo_Tiles` is warm brown
  #896C56; the speckled grey school floor is still unsourced.
- **No MetaHumans, no Echo car mesh, no Fab downloads, no
  `.uasset` files.** The covered car, clock, and shelves are the
  first real large props for the hero maps; the cast, the car
  (the Blender body is a script, not a mesh), the weapons, the
  spider, the elevator car, and the convoy are still specs on the
  laptop list. The four Blender props are scripts, not meshes —
  they become meshes only when Hunter runs them.
- **No in-engine screenshot.** The five maps are more dressed
  in data, not more proven in the editor. The QA cases D9-01–
  D9-08 in `Docs/qa-playtest.md` are all NOT RUN, like every
  other QA case.
