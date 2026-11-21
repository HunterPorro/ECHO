# ECHO — Design realism, hero-map graphics pass 5 (Nov 21, 2026)

Fifth graphics pass, sprint 2 of the 10-sprint queue Hunter set
("Run 10 more sprints"). Hunter's prompt: "also keep adding
graphics detail and actual assets from online we need to really
build this thing out needs to look incredibly realistic and
beutiful." This pass does one thing the earlier passes did not:
it concentrates on the five **hero maps** — the gala, Rivers'
home, the lab, the hub, and Miami High — the maps the player
spends the most time looking at, at higher resolution where it
matters (2k for gala / lab / Miami), with three real prop models
and a golden-hour HDRI for Miami.

## 1. Two new keys whose names lie about their colour

Pass 5 measured every new texture (64x64 downsample average RGB
of the diff) and two of the eight are dishonest about what they
are. They are not fixed by re-documenting them — they are pinned
in the validator so a later pass cannot silently re-tint them,
and their dressing uses are narrowed to what they actually are:

| Key | Measured average | What it actually is, and how it is used |
|---|---|---|
| `MI_Walnut_Black` (`black_walnut_veneer_01`) | **#AB947E — pale tan, NOT dark walnut** | Pale walnut trim only: gala stage trim, Rivers home desk top, bar counter, door frame. Never where dark wood is the point. There is no dark walnut veneer on Poly Haven that is actually dark at 2k, so the dark-wood need stays open (see §7). |
| `MI_Plaster_Blue_Weathered` (`blue_plaster_weathered`) | **#87A49F — teal-grey-green, not blue** | Weathered wall only: Miami High walls, hub walls in torn states. Never as a blue wall — `MI_Plaster_Blue` (#7296AA) is the blue wall. |

The other six measure as advertised: brown leather #502D0F
(genuinely dark brown), checkered pavement #564B3E, painted
concrete #504A3F, brick pavement #4F4841, warm dark metal
#54483D, clay plaster #72593B.

## 2. What was downloaded (Poly Haven, CC0)

Downloaded with `/tmp/download_graphics5.py` (kept outside the
repo). Poly Haven's API was up for this pass, so slugs and md5s
came from `https://api.polyhaven.com/files/<slug>` directly; every
file was still md5/sha256-checked on download and recorded in
`Content/ECHO/Imported/MANIFEST.json`. No login was needed or used.

**8 textures, 24 files** — diff + normal + rough each, DirectX
normals. Five at 2k (hero maps), three at 1k:

| Slug | Res | Catalogue key | Use |
|---|---|---|---|
| `black_walnut_veneer_01` | 2k | `MI_Walnut_Black` | Pale walnut trim — gala stage, home desk, bar |
| `brown_leather` | 2k | `MI_Leather_Brown` | Dark brown leather — gala seating, home armchairs and sofa |
| `checkered_pavement_tiles` | 2k | `MI_Pavement_Checkered` | Checkered pavement — Miami plaza, hub square, gala entry inlay |
| `concrete_floor_painted` | 2k | `MI_Concrete_Painted` | Painted concrete floor — Project Isabella lab |
| `blue_plaster_weathered` | 2k | `MI_Plaster_Blue_Weathered` | Weathered plaster — Miami walls, hub walls in torn states |
| `brick_pavement_02` | 1k | `MI_Brick_Pavement` | Brick pavement — hub streets and plazas, Miami street |
| `metal_plate_02` | 1k | `MI_Metal_Plate_2` | Brushed metal plate — lab benches, portal base |
| `clay_plaster` | 1k | `MI_Plaster_Clay` | Warm clay plaster — home hallway, lab wall, Miami classrooms |

**3 models, 9 files** — FBX 1k + diff + roughness JPG each:

| Model | Use |
|---|---|
| `Chandelier_01` | Gala hall chandeliers (hero prop — the gala finally has a light fixture that is a thing, not a point light in empty air) |
| `Sofa_01` | Rivers home living room sofa |
| `WoodenTable_01` | Rivers home dining table, Miami library table, hub kiosk table |

**1 HDRI, 1 file** — `venice_sunset` (1k `.hdr`), the golden-hour
sunset sky for Miami 1989. The HDRI to-pull list stays empty: 10
HDRIs on disk, none left to pull.

Totals after this pass: **78 texture keys, 18 models, 10 HDRIs**
on disk in `Content/ECHO/Imported/` — 373 files, ~273 MB.
`Content/ECHO/Imported/` grew 47.3 MB in this pass (34 files).

## 3. Dressing: 30 new items across the 5 hero maps

Six per map, all in `graphics_detail5.DRESSING_EXTRA_5`, all
inside the maps' playable bounds, all fictional brands only
(Lakemont Ledger, Lucky Star Deli, Rivers Industries, Miami
High) — never real brands:

| Map | The six new items | What changes, in theory |
|---|---|---|
| `L_Prologue_Gala` | Walnut stage trim, leather seat row, walnut podium front, leather press chairs, walnut bar counter, checkered entry inlay | The gala stops being a marble hall with a carpet: the stage has a walnut edge, the seats read as leather, the entry floor has a checker inlay underfoot. |
| `L_Intro_RiversHome` | Walnut desk top, leather armchair pair, clay plaster hall, walnut bookshelf trim, leather sofa row, walnut door frame | The home stops being all white stucco: a warm clay-plaster hallway, a leather sofa and armchairs, a walnut desk — the robbery-night home reads as lived-in before it reads as a crime scene. |
| `L_Intro_Lab` | Painted concrete lab floor, metal bench tops, metal portal base, painted concrete server floor, clay plaster lab wall, walnut control desk | The lab floor stops being smooth grey — painted concrete with wear — and the portal finally sits on a metal base instead of floating on a flat floor. |
| `L_Hub_Lakemont` | Brick pavement street, brick pavement plaza, checkered hub square, clay plaster bodega wall, weathered blue hub wall (S2/S2a only), walnut kiosk counter | The hub stops being asphalt everywhere: brick underfoot in Riverside and Downtown, a checker square, a bodega wall that is clay plaster instead of grey. |
| `L_Miami1989` | Weathered blue Miami wall, checkered Miami plaza, clay plaster classroom, walnut library desk, leather gym bleacher, brick pavement Miami street | Miami High stops being a flat stucco box: weathered walls, a checker plaza, a library desk and gym bleachers the player can actually see as furniture. |

Model placements (7): 2 chandeliers in the gala hall, 2 sofas
in the Rivers home living room, 3 wooden tables (home dining,
Miami library, hub kiosk).

## 4. Lighting polish: 5 entries, one per hero map

`graphics_detail5.LIGHTING_POLISH_5` ties the new materials into
the rigs: the gala keeps its warm key (45 lux) with the chandelier
as the practical; the home is a warm evening interior (30 lux)
so the walnut and leather read in lamplight; the lab is a cool
fill (12 lux) bouncing off the painted concrete under the portal
key; the hub is daylight (420 lux) so the brick pavement reads
under the sun; Miami is the golden-hour sunset key (650 lux)
from the `venice_sunset` HDRI — the 1989 finale finally has a
sunset sky instead of a flat backdrop.

## 5. Wiring and validation

- `graphics_detail5.py` (new): the extended 8-key catalogue with
  per-key tuning (roughness / metalness / normal strength /
  measured base colour), the HDRI environment record, the 5
  lighting-polish entries, the 30 dressing items, the 7 model
  placements, and `validate_graphics_detail5()` (0 errors).
  It checks tuning ranges, hex colours, licence records, files
  on disk (res-aware filenames), key collisions against the
  pass-2/3/4 catalogues and the base catalogue, the two honest
  measurements, HDRI files / maps / states, dressing bounds and
  label collisions, banned brands, and model FBX files.
- `assets_sourced.py`: now records **78 sourced assets, 18
  models, 10 HDRIs**; `validate_sourced_assets()` passes.
- `settings.py`: `SOURCED_TEXTURES` now has **78 keys** and the
  commented `MATERIAL_OVERRIDES` lines cover all 78 — the
  laptop step is now 78 Material Instances to create (was 70).
- `performance.py`: LOD guidance for the 3 new models
  (chandelier 3 LODs, sofa 3, table 2).
- `echo_validate.py`: new `_graphics_detail5()` section pins 8
  keys / 5 at 2k / 1 HDRI / 5 polish / 30 dressing / 7
  placements and the two honest measurements; the
  `_unreal_ready` section now pins 78 Material Instances.
  Full `echo_validate.py` PASSED; `intro_validate.py` OK;
  `Kit/tools/mock_run.py` 5 targets, 0 failures; audit 18
  findings, 0 FIX, 18 notes (unchanged).

## 6. What changed, in theory vs in-engine

In theory (the data): the five hero maps now have a material
story each — walnut + leather + checker at the gala, warm clay
plaster + leather at home, painted concrete + dark metal at the
lab, brick + checker in the hub, weathered plaster + checker +
sunset in Miami. The gala has chandeliers, the home has a sofa,
the lab has a portal base, Miami has a sunset.

In-engine (the truth): **nothing has changed yet.** No
Material Instance exists, no texture is imported, no dressing
item is placed, no HDRI is a sky. All of it is text and files
on disk. The first time any of this is visible is when Hunter
opens the project on his laptop, imports per
`Docs/ASSETS-SOURCED.md` §4, creates the 78 Material
Instances, and runs PIE. The mock run still shows the same
warnings as before: mannequins in bind pose, no walk animation,
no MetaHuman cast, no Echo car mesh.

## 7. What is still NOT real

- **No dark walnut.** `MI_Walnut_Black` is pale tan despite the
  name; there is no dark walnut veneer on Poly Haven that is
  actually dark at 2k. A Fab dark-wood material, or a derived
  darkening of the veneer, is the fix if Hunter wants dark wood.
- **No blue weathered plaster.** `MI_Plaster_Blue_Weathered` is
  teal-green; `MI_Plaster_Blue` remains the blue wall.
- **No bright steel.** `MI_Metal_Plate_2` is warm dark metal;
  `MI_Chrome` (derived) is still the chrome.
- **No MetaHumans, no Echo car mesh, no Fab downloads, no
  `.uasset` files.** The chandelier, sofa, and table are the
  first real furniture models; the cast, the car, the weapons,
  the spider, the elevator car, and the convoy are still
  specs on the laptop list.
- **No in-engine screenshot.** The hero maps are more dressed
  in data, not more proven in the editor. The QA cases D5-01–
  D5-08 in `Docs/qa-playtest.md` are all NOT RUN, like every
  other case in the repo.
