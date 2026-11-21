# ECHO — Design realism, remaining-maps graphics pass 6 (Nov 21, 2026)

Sixth graphics pass, sprint 3 of the second 10-sprint queue Hunter
set ("After 10 do another 10"). Pass 5 dressed the five hero maps;
this pass dresses the maps pass 5 never touched — Trial 2, Trial 3,
Trial 4, Trial 7, historic China 105 CE and Egypt c. 2650 BCE, and
the three Josh maps that were still greybox bare (FAR camp, sewers,
campus) — with six new textures, two reused materials, three real
prop models, a storm HDRI for the FAR camp, and 30 more dressing
items.

## 1. Two of the eight materials were already on disk

The pass started by picking eight slugs and downloading them all —
then the validator's key-collision check (and a `git ls-files`
check) showed two of them were already in the repo since the first
assets pass (commit `a975ad4`):

| Slug | Already on disk as | Reused, not re-keyed |
|---|---|---|
| `corrugated_iron` | `MI_Metal_Corrugated` (base catalogue, pass 1) | `graphics_detail6.REUSED_KEYS_6`, measured #A9B2AE |
| `dark_wooden_planks` | `MI_Wood_Floor` (base catalogue, pass 1) | `graphics_detail6.REUSED_KEYS_6`, measured #53493E |

The re-downloaded bytes were md5-identical to the files already
tracked, so nothing on disk changed for those two slugs; the
manifest entries were restored to their pass-1 records. The
duplicate keys (`MI_Metal_Corrugated_Iron`, `MI_Planks_Dark`)
were deleted before they ever reached a commit — two keys from
the same files would have meant two Material Instances from one
source. The validator now has a one-slug-one-key check in
`echo_validate.py` (`_sourced`) so this fails loudly if it ever
recurs, and `graphics_detail6` checks each reused key is a real
base-catalogue key whose assets record names the same slug.

## 2. Three keys whose names lie about their colour

Pass 6 measured every new texture (64x64 downsample average RGB
of the diff). Two of the six new keys are dishonest about what
they are, and one reused key is too. They are pinned in the
validator so a later pass cannot silently re-tint them:

| Key | Measured average | What it actually is, and how it is used |
|---|---|---|
| `MI_Brick_Mossy` (`mossy_brick`) | **#261F0C — near-black brown, NOT green** | Dark sewer / tenement brick only. The moss reads in the normal/rough variation, never as a green wall. |
| `MI_Wood_Floor` (`dark_wooden_planks`, reused) | **#53493E — mid grey-brown, not very dark** | Worn planks only — FAR camp floor, tenement floor, ballroom floor. Never where near-black wood is the point. |
| `MI_Sandstone_Blocks` (`large_sandstone_blocks`, pass 3) | **#55534A — grey, NOT warm sand** | Grey stone blocks, already on disk since pass 3. Not used by this pass. |

One measurement went the other way: `MI_Sandstone_Old`
(`old_sandstone_02`) measures **#88683E — genuinely warm brown
sandstone**. It fills the warm-sandstone need pass 5 left open
(the pass-3 blocks are grey), and it is the pyramid face, the
ramp, and the city hall steps. The other new keys measure as
advertised: moss concrete #57571D genuinely olive-green, green
rusted metal #3E4C33 dark green, fresh snow #A5A5A7 light grey,
mossy stone wall #4E4430 brown-olive.

## 3. What was downloaded (Poly Haven, CC0)

Downloaded with `/tmp/download_graphics6.py` (kept outside the
repo; the old-sandstone replacement came from
`/tmp/download_old_sandstone.py`). Poly Haven's API was up for
this pass, so slugs and md5s came from
`https://api.polyhaven.com/files/<slug>` directly; every file was
still md5/sha256-checked on download and recorded in
`Content/ECHO/Imported/MANIFEST.json`. No login was needed or used.

**6 new textures, 18 files** — diff + normal + rough each,
DirectX normals. One at 2k (the sewer mossy brick, the most-seen
remaining surface), five at 1k:

| Slug | Res | Catalogue key | Use |
|---|---|---|---|
| `mossy_brick` | 2k | `MI_Brick_Mossy` | Dark mossy brick — sewer walls, Trial 2 tenement walls |
| `concrete_moss` | 1k | `MI_Concrete_Moss` | Moss-covered concrete — sewer walls and floor |
| `green_metal_rust` | 1k | `MI_Metal_Rust_Green` | Green rusted metal — sewer pipes, FAR stove pipe, Trial 4 girders |
| `old_sandstone_02` | 1k | `MI_Sandstone_Old` | Old sandstone — Egypt pyramid site, Trial 7 city hall steps |
| `snow_02` | 1k | `MI_Snow_Fresh` | Fresh snow — FAR camp ground, snowy bridge, campus steps |
| `mossy_stone_wall` | 1k | `MI_Stone_Wall_Mossy` | Mossy stone wall — Florence 1478, Trial 7, Trial 2 stairwell, campus |

**3 models, 6 files** — FBX 1k + diff/roughness JPG each
(`Lantern_01` ships no JPG textures, FBX only):

| Model | Use |
|---|---|
| `Lantern_01` | Sewer lanterns (2) and FAR camp lantern (1) — the sewers finally have a light source that is a thing, not a point light in empty air |
| `WoodenChair_01` | Trial 3 fundraiser chairs (2), campus lecture chair (1) |
| `concrete_road_barrier` | FAR checkpoint barrier, Trial 7 city hall barrier |

**1 HDRI, 1 file** — `approaching_storm` (1k `.hdr`), the storm
sky for the FAR camp. The HDRI to-pull list stays empty: 11
HDRIs on disk, none left to pull.

Totals after this pass: **84 texture keys, 21 models, 11 HDRIs**
on disk in `Content/ECHO/Imported/` — 398 files, ~297 MB.
`Content/ECHO/Imported/` grew 25 files in this pass (18 texture
+ 6 model + 1 HDRI, ~26 MB kept on disk).

## 4. Dressing: 30 new items across 9 maps

Three or four per map, all in `graphics_detail6.DRESSING_EXTRA_6`,
all inside the maps' playable bounds, all fictional brands only —
never real brands:

| Map | The new items | What changes, in theory |
|---|---|---|
| `L_Trial2_Riverside1978` (4) | Mossy brick tenement wall, dark planks tenement floor, mossy stone stairwell, rusted green pipe run | The 1978 tenement stops being a grey box: dark brick walls, a plank floor, a stone stairwell, pipes that have been wet for years. |
| `L_Trial3_Midtown1990s` (3) | Mossy stone fundraiser wall, dark planks ballroom floor, corrugated iron service door | The fundraiser ballroom gets a plank floor and a stone wall behind the crowd; the service door is corrugated iron, not flat grey. |
| `L_Trial4_Elevated1960s` (3) | Corrugated iron elevated roof, rusted green girder, dark planks platform | The elevated stops being bare girders: a corrugated roof overhead, a rusted girder, a plank platform underfoot. |
| `L_Trial7_CityHall` (4) | Mossy stone hall wall, dark planks court floor, corrugated iron roof edge, old sandstone steps | City hall gets warm sandstone steps, a stone wall, and a plank court floor — civic, not grey. |
| `L_Historic_China105` (3) | Dark planks workshop floor, mossy stone workshop wall, mossy brick kiln wall | Cai Lun's paper workshop stops being a flat floor: planks underfoot, stone and dark brick walls, a kiln wall. |
| `L_Historic_Egypt2650` (3) | Old sandstone pyramid face, old sandstone ramp, dark planks scaffold floor | The pyramid site finally has warm sandstone — a face and a ramp — instead of the grey blocks pass 3 left. |
| `L_Josh_FAR` (4) | Fresh snow camp ground, corrugated iron shelter roof, dark planks camp floor, rusted green stove pipe | The FAR camp stops being bare ground: snow underfoot, corrugated shelter roofs, a plank floor, a stove pipe. |
| `L_Josh_Sewers` (3) | Mossy brick sewer wall, moss concrete sewer floor, rusted green sewer pipe | The sewers stop being smooth concrete: dark mossy brick walls, an olive-green moss floor, rusted pipes. |
| `L_Josh_Campus` (3) | Mossy stone campus wall, dark planks lecture floor, fresh snow campus steps | The S4 campus gets a mossy stone wall, a plank lecture floor, and snow on the steps. |

Model placements (8): 3 lanterns (2 sewers, 1 FAR camp),
3 wooden chairs (2 Trial 3 ballroom, 1 campus), 2 concrete
road barriers (FAR checkpoint, Trial 7 city hall).

## 5. Lighting polish: 9 entries, one per dressed map

`graphics_detail6.LIGHTING_POLISH_6` ties the new materials into
the rigs: Trial 2 is a night tenement (8 lux key — a single bulb
over dark brick), Trial 3 a warm fundraiser ballroom (40 lux),
Trial 4 an elevated at dusk (25 lux), Trial 7 a cool civic
interior (35 lux), China a workshop in daylight (300 lux), Egypt
a desert sun on warm sandstone (500 lux), the FAR camp a storm
key from the `approaching_storm` HDRI (180 lux over fresh snow),
the sewers a lantern-lit damp (6 lux), and the campus an
overcast S4 grey key (120 lux, snow on the steps).

## 6. Wiring and validation

- `graphics_detail6.py` (new): the 6-key catalogue with
  per-key tuning (roughness / metalness / normal strength /
  measured base colour), the `REUSED_KEYS_6` record, the HDRI
  environment record, the 9 lighting-polish entries, the 30
  dressing items, the 8 model placements, and
  `validate_graphics_detail6()` (0 errors). It checks tuning
  ranges, hex colours, licence records, files on disk (res-aware
  filenames), key collisions against the pass-2/3/4/5 catalogues
  and the base catalogue, the three honest measurements, HDRI
  files / maps / states, dressing bounds and label collisions,
  banned brands, model FBX files, and that the two reused keys
  are real base-catalogue keys whose assets record names the
  same slug.
- `assets_sourced.py`: now records **84 sourced assets, 21
  models, 11 HDRIs**; `validate_sourced_assets()` passes.
- `settings.py`: `SOURCED_TEXTURES` now has **84 keys** and the
  commented `MATERIAL_OVERRIDES` lines cover all 84 — the
  laptop step is now 84 Material Instances to create (was 78).
- `performance.py`: LOD guidance for the 3 new models
  (lantern 2 LODs, chair 2, barrier 1 — a concrete block needs
  no LODs).
- `echo_validate.py`: new `_graphics_detail6()` section pins 6
  new keys / 2 reused keys / 1 at 2k / 1 HDRI / 9 polish / 30
  dressing / 8 placements and the three honest measurements;
  the `_sourced` section now pins 84 / 21 / 11 and fails if
  two keys ever share one slug; the `_unreal_ready` section
  now pins 84 Material Instances. Full `echo_validate.py`
  PASSED; `intro_validate.py` OK; `Kit/tools/mock_run.py`
  all targets, 0 failures; audit 18 findings, 0 FIX, 18 notes
  (unchanged).

## 7. What changed, in theory vs in-engine

In theory (the data): the Trial maps, two historic maps, and the
FAR camp / sewers / campus now have a material story each — dark
mossy brick and rusted green pipes in the sewers, warm sandstone
in Egypt, snow and corrugated iron at the FAR camp, dark planks
on the Trial floors. The sewers have lanterns, the fundraiser
has chairs, the checkpoint has a barrier, the camp has a storm
sky.

In-engine (the truth): **nothing has changed yet.** No
Material Instance exists, no texture is imported, no dressing
item is placed, no HDRI is a sky. All of it is text and files
on disk. The first time any of this is visible is when Hunter
opens the project on his laptop, imports per
`Docs/ASSETS-SOURCED.md` §4, creates the 84 Material
Instances, and runs PIE. The mock run still shows the same
warnings as before: mannequins in bind pose, no walk animation,
no MetaHuman cast, no Echo car mesh.

## 8. What is still NOT real

- **No dark walnut, still.** Unchanged from pass 5.
- **No blue weathered plaster.** Unchanged from pass 5.
- **No bright steel.** Unchanged from pass 5.
- **Trial 5 and Trial 6 maps have no pass-6 dressing of their
  own.** They reuse the same Trial material story (mossy brick,
  dark planks, rusted green metal, corrugated iron) — the keys
  exist for them, but no dressing items were placed on
  `L_Trial5_Courthouse1980s` or `L_Trial6_Family1990s`. A
  later pass can dress them from the same catalogue.
- **No MetaHumans, no Echo car mesh, no Fab downloads, no
  `.uasset` files.** The lantern, chair, and barrier are the
  first real props for these maps; the cast, the car, the
  weapons, the spider, the elevator car, and the convoy are
  still specs on the laptop list.
- **No in-engine screenshot.** The remaining maps are more
  dressed in data, not more proven in the editor. The QA cases
  D6-01–D6-08 in `Docs/qa-playtest.md` are all NOT RUN, like
  every other case in the repo.
