# ECHO — Assets actually sourced (Nov 21, 2026 — sixth graphics pass, same day)

**What this is:** real source files now on disk in this repo — not a
catalogue, not a plan. **What it is not:** an Unreal import. Nothing
here has been imported into Unreal Editor, no `.uasset` exists for any
of it, and no in-engine screenshot exists. The import is Hunter's
laptop step (checklist in §4 below).

## 1. What was downloaded (Poly Haven, CC0)

All Poly Haven assets — textures, models, HDRIs — are **CC0**
(public domain, commercial use allowed, no attribution required).
Verified Nov 21, 2026 on https://polyhaven.com/license. No login was
needed and none was used. Every file was md5-checked against the
Poly Haven `/files` API on download; the full record (URLs, md5,
sha256, sizes) is in `Content/ECHO/Imported/MANIFEST.json`.

Downloaded with `/tmp/download_assets.py` (first pass) and
`/tmp/download_graphics2.py` (second pass) — both kept outside the
repo; re-run them to re-fetch or verify. All textures are **1k JPG**
(deliberate: 2K is plenty on the Radeon 880M, and 1k keeps the repo
push sane). Normal maps are the **DirectX** variant (`nor_dx`), which
is the one Unreal wants. Poly Haven's API was down (HTTP 522) during
the second pass, so slugs were found by web search and HEAD-probed
against `dl.polyhaven.org` before downloading; every file was still
md5/sha256-checked against the download manifest.

### Textures — 15 slugs, 45 files (diff + rough + nor_dx each)

| Catalogue key (`visual_design.MATERIAL_CATALOGUE`) | Poly Haven slug | Files in `Content/ECHO/Imported/PolyHaven/Textures/<slug>/` | Notes |
|---|---|---|---|
| `MI_Marble_White` | `marble_01` | `marble_01_{diff,rough,normal}_1k.jpg` | Cream marble tiles with veining (verified visually) — warm, not pure white. Gala columns / back wall. |
| `MI_Floor_BlackMarble` | `granite_tile` | `granite_tile_{diff,rough,normal}_1k.jpg` | **Stand-in, not marble:** dark grey slate tiles (verified visually). Reads as a dark gala floor; swap for a real Fab black marble later if Hunter wants the veined look. |
| `MI_Wall_Walnut` | `american_walnut_veneer` | `american_walnut_veneer_{diff,rough,normal}_1k.jpg` | Gala side walls. |
| `MI_Asphalt_Wet` | `asphalt_01` | `asphalt_01_{diff,rough,normal}_1k.jpg` | Trial 1 / Riverside streets. No separate puddle decal was sourced; wet look comes from the roughness map + lighting. |
| `MI_Concrete_Wet` | `concrete_pavement_02` | `concrete_pavement_02_{diff,rough,normal}_1k.jpg` | Gala plaza. |
| `MI_RedCarpet` | `velour_velvet` | `velour_velvet_{diff,rough,normal}_1k.jpg` | Deep red velvet (verified visually) — gala aisle + velvet ropes. |
| `MI_Brick_Red` | `red_brick` | `red_brick_{diff,rough,normal}_1k.jpg` | Riverside row houses, Cortaz building. |
| `MI_Wood_Floor` | `dark_wooden_planks` | `dark_wooden_planks_{diff,rough,normal}_1k.jpg` | Rivers home, killers' house floors. |
| `MI_Concrete_Rough` | `concrete_wall_001` | `concrete_wall_001_{diff,rough,normal}_1k.jpg` | Sewers, FAR warehouse, campus. |
| `MI_Metal_Corrugated` | `corrugated_iron` | `corrugated_iron_{diff,rough,normal}_1k.jpg` | Lab server racks, shutters. |
| `MI_Stone_Cemetery` | `granite_wall` | `granite_wall_{diff,rough,normal}_1k.jpg` | Headstones, chapel stone. |
| `MI_Snow` | `snow_01` | `snow_01_{diff,rough,normal}_1k.jpg` | FAR bridge snow, S3 ground. |
| `MI_Asphalt_Cracked` | `asphalt_06` | `asphalt_06_{diff,rough,normal}_1k.jpg` | S2/S4 ruined streets. |
| `MI_Palm_Trunk` | `palm_bark` | `palm_bark_{diff,rough,normal}_1k.jpg` | Miami palms (bark — the fronds still need a Fab palm or a modelled crown). |
| `MI_ArtDeco_Tile` | `patterned_terracotta_tiling` | `patterned_terracotta_tiling_{diff,rough,normal}_1k.jpg` | **Stand-in:** patterned terracotta, not pastel art-deco tile. Reads as period Miami flooring; swap later if Hunter wants the pastel look. |

### Textures — second pass, 30 more slugs, 90 files (Nov 21, 2026)

| Catalogue key | Poly Haven slug | Notes |
|---|---|---|
| `MI_Cobblestone` | `cobblestone_floor_03` | Wet cobblestone, Trial 1 / Riverside streets. |
| `MI_Pavement` | `pavement_05` | Hub sidewalks. |
| `MI_Stone_Tiles` | `stone_tiles_03` | Plaza / campus stone. |
| `MI_Plaster` | `plastered_wall_04` | Interior walls, Rivers home / lab. |
| `MI_Stucco_White` | `white_stucco_02` | Gala exterior / Miami walls. |
| `MI_Plaster_Grey` | `grey_plaster_02` | Lab / warehouse walls. |
| `MI_Plaster_Yellow` | `yellow_plaster_02` | Miami High / 1989 interiors. |
| `MI_Ceiling` | `ceiling_interior` | Gala / home / lab ceilings. |
| `MI_Leather` | `fabric_leather_02` | Chairs, sofa, Rivers' office. |
| `MI_Leather_White` | `leather_white` | Gala seating. |
| `MI_Door_Wood` | `rough_pine_door` | Interior doors. |
| `MI_Garage_Door` | `wooden_garage_door` | Killers' house / warehouse doors. |
| `MI_Wood_Cabinet` | `wood_cabinet_worn_long` | Kitchen / lab cabinets. |
| `MI_Floor_Laminate` | `laminate_floor_02` | Apartments, offices. |
| `MI_Floor_Parquet` | `diagonal_parquet` | Gala side rooms, Rivers home. |
| `MI_Roof_Slate` | `roof_slates_02` | Riverside rooftops. |
| `MI_Bark` | `bark_brown_02` | Trees, Riverside / campus. |
| `MI_Bark_Pine` | `pine_bark` | Trees, funeral grounds. |
| `MI_Concrete_Floor` | `concrete_floor_worn_001` | Warehouse / lab floors. |
| `MI_Concrete_Smooth` | `smooth_concrete_floor` | Lab / modern interiors. |
| `MI_Marble_Tiles` | `marble_tiles` | **Better gala floor than `granite_tile`:** real marble tiles (avg RGB 139,128,113). Use this for the gala; `granite_tile` stays as dark-slate backup. |
| `MI_Slate_Floor` | `slate_floor_03` | Chapel / funeral floor. |
| `MI_Sand` | `sand_01` | Saqqara / historic anchors. |
| `MI_Terracotta_Floor` | `terracotta_floor_tiles` | Miami / Mediterranean floors. |
| `MI_Tatami` | `tatami_mat_borderless` | Kyoto anchor (H3, 1867). |
| `MI_Wood_Floor_Old` | `old_wooden_floor_03` | 1900s Chicago / historic interiors. |
| `MI_Wood_Floor_02` | `wooden_floor_02` | Second wood floor variant, homes. |
| `MI_Metal_Plate` | `metal_plate` | **Weathered/rusty steel (avg RGB 61,49,27) — NOT polished chrome.** Lab racks, shutters. The chrome key is the derived texture below. |
| `MI_Metal_Blue` | `blue_metal_plate` | Blue-painted steel, substation / hub. |
| `MI_Metal_Rusted` | `rusty_metal_04` | Rusted steel, S2/S4 ruins, car shells. |

### Textures — third pass, 13 more slugs, 39 files (Nov 21, 2026)

Downloaded with `/tmp/download_graphics3.py` (kept outside the repo).
This time the Poly Haven API was up, so slugs were picked from the
real asset list and every file was md5-checked against the `/files`
API on download (one run wrote the textures + HDRIs, then failed on
the model API structure — fixed and re-run; a fix-up script then
swapped Barrel_01 to the oxide_grey variant and fetched
SchoolDesk_01's map-key-style textures).

| Catalogue key | Poly Haven slug | Notes |
|---|---|---|
| `MI_Wallpaper` | `decrepit_wallpaper` | Rivers home / killers' house / office wallpaper. |
| `MI_Carpet_Dirty` | `dirty_carpet` | Home living room, gala side rooms, office rug. |
| `MI_Metal_Grate` | `metal_grate_rusty` | Lab floor, sewer walkways. |
| `MI_Sandstone_Blocks` | `large_sandstone_blocks` | Saqqara H4 pyramid base, historic stone. |
| `MI_Mosaic_Marble` | `marble_mosaic_tiles` | Gala entry, Miami courtyard, Syracuse H5. |
| `MI_Brick_Painted` | `painted_brick` | Blue-grey painted brick — hub walls, bodega, ruins. Pass 4: retuned to blue-grey painted wall only; the cream-brick use is now `MI_Brick_Painted_Cream`, the blue-plaster use is `MI_Plaster_Blue`. |
| `MI_Floor_Herringbone` | `herringbone_parquet` | Gala side rooms, Rivers home, office. |
| `MI_Roof_Clay` | `clay_roof_tiles` | Miami / Riverside roofs. |
| `MI_Gravel` | `gravel` | Hub alleys, sewer beds, historic courtyards. |
| `MI_Stone_Wall_Old` | `old_stone_wall` | Chicago 1900s, historic interiors. |
| `MI_Concrete_Block` | `concrete_block_wall` | FAR warehouse, campus, lab server rooms. |
| `MI_Tile_Blue` | `blue_floor_tiles_01` | **Stand-in:** averages beige (#958B71) — blue pattern on a cream field, not a blue floor. Pass 4: **fixed** — the blue floor is now derived `MI_Tile_Blue_Ceramic` (avg #4977A0, genuinely blue); this key is pattern accent only. |
| `MI_Grass` | `grass_ground` | **Stand-in:** averages dry brown (#6D603D) — neglected lawn, not lush green. Pass 4: **fixed** — the lush lawn is now `MI_Grass_Lush` (`leafy_grass`, avg #978359); this key is dry / neglected ground only. |

### Textures — fourth pass, 3 more slugs, 9 files (Nov 21, 2026)

Downloaded with `/tmp/download_graphics4.py` (kept outside the repo).
Poly Haven's API was down (HTTP 522) again, so slugs were found by
web search and HEAD-probed against `dl.polyhaven.org`; every file was
still md5-checked on download. No login was needed or used. These
three fix the pass-3 stand-ins (see the amended notes above).

| Catalogue key | Poly Haven slug | Notes |
|---|---|---|
| `MI_Grass_Lush` | `leafy_grass` | The lush lawn — leafy green over brown litter, avg #978359, visually verified greener than `grass_ground`. Hub park, Miami quad, Riverside regrowth. |
| `MI_Plaster_Blue` | `blue_plaster_wall` | Genuinely blue plaster, avg #7296AA. Hub wall row, Riverside ruins. (An earlier #F4F4F4 reading was a wrong file pick.) |
| `MI_Brick_Painted_Cream` | `painted_worn_brick` | Cream painted brick, avg #AA9D77. Sewer junction, campus lab wall. |

### Textures — fifth pass (hero maps), 8 more slugs, 24 files, 5 at 2k (Nov 21, 2026)

Downloaded with `/tmp/download_graphics5.py` (kept outside the repo).
Poly Haven's API was up for this pass, so slugs and md5s came from
`https://api.polyhaven.com/files/<slug>` directly; every file was
still md5/sha256-checked on download. No login was needed or used.
The 2k textures are for the hero maps (gala / lab / Miami); the 1k
ones are for hub streets and plaster where 1k is enough. Two of the
eight names lie about their colour — the validator pins the measured
averages so a later pass cannot silently re-tint them in the docs.

| Catalogue key | Poly Haven slug | Res | Notes |
|---|---|---|---|
| `MI_Walnut_Black` | `black_walnut_veneer_01` | 2k | **Name lies: averages pale tan (#AB947E), NOT dark walnut.** Pale walnut trim only — gala stage, Rivers home desk, bar counter. No dark walnut veneer on Poly Haven is actually dark at 2k; the dark-wood need stays open. |
| `MI_Leather_Brown` | `brown_leather` | 2k | Genuinely dark brown leather (#502D0F). Gala seating, Rivers home armchairs and sofa — the seats finally read as leather, not cloth. |
| `MI_Pavement_Checkered` | `checkered_pavement_tiles` | 2k | Checkered pavement (#564B3E). Miami plaza, hub square, gala entry inlay — the checker pattern reads at 2k; at 1k it would mush into grey. |
| `MI_Concrete_Painted` | `concrete_floor_painted` | 2k | Painted concrete floor (#504A3F). Project Isabella lab floors — the lab floor stops being smooth grey. |
| `MI_Plaster_Blue_Weathered` | `blue_plaster_weathered` | 2k | **Name lies: averages teal-grey-green (#87A49F), not blue.** Weathered wall only — Miami walls, hub walls in torn states. `MI_Plaster_Blue` is the blue wall. |
| `MI_Brick_Pavement` | `brick_pavement_02` | 1k | Brick pavement (#4F4841). Hub streets and plazas, Miami street — the hub stops being asphalt everywhere. |
| `MI_Metal_Plate_2` | `metal_plate_02` | 1k | Warm dark metal (#54483D), not bright steel. Lab benches, portal base. `MI_Chrome` is the chrome. |
| `MI_Plaster_Clay` | `clay_plaster` | 1k | Warm clay plaster (#72593B). Rivers home hallway, lab wall, Miami classrooms — the home stops being all white stucco. |

### Textures — sixth pass (remaining maps), 6 new slugs, 18 files, 1 at 2k (Nov 21, 2026)

Downloaded with `/tmp/download_graphics6.py` (kept outside the repo;
the old-sandstone replacement came from `/tmp/download_old_sandstone.py`).
Poly Haven's API was up for this pass, so slugs and md5s came from
`https://api.polyhaven.com/files/<slug>` directly; every file was
still md5/sha256-checked on download. No login was needed or used.
Two of the eight materials this pass picked were already on disk
since the first pass — `corrugated_iron` (`MI_Metal_Corrugated`) and
`dark_wooden_planks` (`MI_Wood_Floor`) — so they are reused under
their base-catalogue keys, not re-keyed (see
`Docs/design-realism-6.md` §1). Two of the six new keys' names lie
about their colour — the validator pins the measured averages so a
later pass cannot silently re-tint them in the docs.

| Catalogue key | Poly Haven slug | Res | Notes |
|---|---|---|---|
| `MI_Brick_Mossy` | `mossy_brick` | 2k | **Name lies: averages near-black brown (#261F0C), NOT green.** Dark sewer / tenement brick only — the moss reads in the normal/rough variation, never as a green wall. |
| `MI_Concrete_Moss` | `concrete_moss` | 1k | Moss-covered concrete (#57571D, genuinely olive-green). Sewer walls and floor — the sewer floor finally reads as damp and overgrown. |
| `MI_Metal_Rust_Green` | `green_metal_rust` | 1k | Green rusted metal (#3E4C33). Sewer pipes, FAR stove pipe, Trial 4 girders. |
| `MI_Sandstone_Old` | `old_sandstone_02` | 1k | Old sandstone (#88683E, genuinely warm brown). Egypt pyramid site, Trial 7 city hall steps — fills the warm-sandstone need pass 5 left open; the pass-3 blocks are grey. |
| `MI_Snow_Fresh` | `snow_02` | 1k | Fresh snow (#A5A5A7). FAR camp ground, snowy bridge, campus steps — the FAR camp finally has snow underfoot. |
| `MI_Stone_Wall_Mossy` | `mossy_stone_wall` | 1k | Mossy stone wall (#4E4430, brown-olive). Florence 1478, Trial 7 city hall, Trial 2 stairwell, campus. |

### HDRIs — 4 environment maps, 1k `.hdr` (second pass, Nov 21, 2026)

| HDRI | Use |
|---|---|
| `vignaioli_night` | Night rain, Trial 1 Riverside. |
| `cobblestone_street_night` | Night streets, hub / Riverside. |
| `victoria_sunset` | Miami golden hour, 1989 finale. |
| `cloudy_vondelpark` | Overcast funeral, S0. |

Import as a texture (sRGB off), then use as the sky / HDRI backdrop
per `graphics_detail.HDRI_ENVIRONMENTS`. To pull next:
`dikhololo_night`, `preller_drive`, `st_peters_square_night`,
`zwinger_night`, `cobblestone_parish_road` (recorded in
`graphics_detail.HDRI_TO_PULL`).

### HDRIs — third pass, 2 more (Nov 21, 2026)

| HDRI | Use |
|---|---|
| `dikhololo_night` | Night savanna, stars — steppe anchor A1100 sky. |
| `preller_drive` | Night suburban street — S3a night streets. |

Still to pull: `st_peters_square_night`, `zwinger_night`,
`cobblestone_parish_road` (recorded in
`graphics_detail3.HDRI_TO_PULL_3`).

### HDRIs — fourth pass, 3 more (Nov 21, 2026)

| HDRI | Use |
|---|---|
| `st_peters_square_night` | Night square — gala plaza exterior, S0 night. |
| `zwinger_night` | Night courtyard — campus / lab exteriors. |
| `cobblestone_parish_road` | Overcast old-town street — Chicago 1900s daytime. |
| `venice_sunset` | Golden-hour sunset — Miami 1989 sky (fifth pass). |
| `approaching_storm` | Storm sky — FAR camp, Trial maps at night (sixth pass). |
| `rainforest_trail` | Rainforest canopy light — Gombe 1960 clearing (seventh pass). |
| `small_harbour_sunset` | Harbour sunset — Alexandria 300 BCE library (eighth pass). |

Nothing left to pull: the HDRI to-pull list is now empty (13 HDRIs
on disk, the 13th `small_harbour_sunset` recorded in
`graphics_detail8.HDRI_ENVIRONMENTS_8`).

### 3D models — 24 FBX (FBX + its 1k textures)

| Model | Files in `Content/ECHO/Imported/PolyHaven/Models/<slug>/` | Used for |
|---|---|---|
| `street_lamp_01` | `street_lamp_01_1k.fbx` + 5 textures | Trial 1 / Riverside streets, gala plaza |
| `street_lamp_02` | `street_lamp_02_1k.fbx` + 5 textures | Riverside / hub streets |
| `fire_hydrant` | `fire_hydrant_1k.fbx` + 8 textures | Riverside streets |
| `metal_trash_can` | `metal_trash_can_1k.fbx` + 8 textures | Trial 1 alley, hub alleys |
| `wooden_crate_01` | `wooden_crate_01_1k.fbx` + 4 textures | FAR warehouse, sewers |
| `planter_box_01` | `planter_box_01_1k.fbx` + 4 textures | Gala plaza, Riverside stoops |
| `water_manhole_cover` | `water_manhole_cover_1k.fbx` + 4 textures | Sewer infiltration, Riverside streets |
| `SchoolChair_01` | `SchoolChair_01_1k.fbx` + 4 textures | Miami High 1989 classrooms |
| `cardboard_box_01` | `cardboard_box_01_1k.fbx` + 3 textures | FAR warehouse / sewers / moving boxes — Rivers home, lab |
| `Barrel_01` | `Barrel_01_1k.fbx` + 6 textures (oxide_grey variant) | Lab / sewers / hub barrels. The FBX ships 4 variants; oxide_grey is the one downloaded — the 'explosive' hazard variant was deliberately not taken. |
| `SchoolDesk_01` | `SchoolDesk_01_1k.fbx` + 6 textures | Miami High 1989 classrooms (pairs with SchoolChair_01). |
| `potted_plant_01` | `potted_plant_01_1k.fbx` + 14 textures | Gala plaza, Rivers home, office, Miami High. |
| `wooden_bookshelf_worn` | `wooden_bookshelf_worn_1k.fbx` + 7 textures | Rivers home study, office, Miami library (fourth pass). |
| `vintage_radio_transceiver` | `vintage_radio_transceiver_1k.fbx` + 14 textures | FAR radio bench, lab bench (fourth pass). |
| `wall_clock` | `wall_clock_1k.fbx` + 10 textures | Home hallway, office, Miami classroom, hub bodega (fourth pass). |
| `Chandelier_01` | `Chandelier_01_1k.fbx` + 2 textures | Gala hall chandeliers, 2 placements (fifth pass, hero prop). |
| `Sofa_01` | `Sofa_01_1k.fbx` + 2 textures | Rivers home living room sofa, 2 placements (fifth pass, hero prop). |
| `WoodenTable_01` | `WoodenTable_01_1k.fbx` + 2 textures | Rivers home dining table, Miami library table, hub kiosk table — 3 placements (fifth pass). |
| `Lantern_01` | `Lantern_01_1k.fbx` (no JPG textures shipped) | Sewer lanterns (2) and FAR camp lantern (1) — 3 placements (sixth pass). |
| `WoodenChair_01` | `WoodenChair_01_1k.fbx` + 2 textures | Trial 3 fundraiser chairs (2), campus lecture chair (1) — 3 placements (sixth pass). |
| `concrete_road_barrier` | `concrete_road_barrier_1k.fbx` + 1 texture | FAR checkpoint barrier, Trial 7 city hall barrier — 2 placements (sixth pass). |
| `vintage_microscope` | `vintage_microscope_1k.fbx` + 1 texture | Pasteur lab bench microscope, Paris 1885 — 2 placements (seventh pass). |
| `seadogs_compass` | `seadogs_compass_1k.fbx` + 1 texture | Copernicus tower desk compass, Frombork 1543 — 2 placements (seventh pass). |
| `Television_01` | `Television_01_1k.fbx` + 2 textures | 1990s family home television, Trial 6 — 2 placements (seventh pass). |
| `book_encyclopedia_set_01` | `book_encyclopedia_set_01_1k.fbx` (no textures shipped) | Alexandria library encyclopedia set — 2 placements (eighth pass). |
| `antique_ceramic_vase_01` | `antique_ceramic_vase_01_1k.fbx` + 2 textures | Croton school ceramic vase — 2 placements (eighth pass). |
| `Camera_01` | `Camera_01_1k.fbx` (no textures shipped) | Franklin darkroom camera — 2 placements (eighth pass). |
| `wooden_bookshelf_worn` | `wooden_bookshelf_worn_1k.fbx` + 7 textures | Rivers home study, office, Miami library. |
| `vintage_radio_transceiver` | `vintage_radio_transceiver_1k.fbx` + 14 textures | FAR warehouse radio bench, lab bench. |
| `wall_clock` | `wall_clock_1k.fbx` + 10 textures | Home hallway, office, Miami classroom, hub bodega. |

Model textures are the FBX's own include set at 1k (diff JPG, plus
metal / rough / normal as EXR or PNG where Poly Haven only ships
those). The two big folders are the second material variants
(`fire_hydrant` "aged" set, `metal_trash_can` "rust" set, ~23 MB and
~18 MB) — kept, because the FBX references both material slots;
deleting them would break the import. Total import folder after the
second pass: **~153 MB, ~196 files** (135 texture + 54 model +
4 HDRI + 6 derived files + `MANIFEST.json`). The second pass alone
added **98 files, 65.2 MB** (90 texture + 4 HDRI + 4 model files),
all md5/sha256-verified. Total import folder after the third pass:
**~187 MB, 269 files** (174 texture + 68 model + 6 HDRI + 16
derived + 4 audio files + `MANIFEST.json`). The third pass alone added
**55 files, ~33 MB** (39 texture + 2 HDRI + 14 model files),
all md5/sha256-verified; a first download run wrote 0-byte files
(script read the data but never wrote it) — caught by a file-size
check, fixed, and re-run clean. Total import folder after the fourth
pass: **~223 MB, 332 files** (183 texture + 117 model + 9 HDRI + 18
derived incl. `_generate.py` + 3 audio + 2 manifests). The fourth
pass alone added **63 files** (61 downloaded, ~35.3 MB: 9 texture +
3 HDRI + 49 model files; plus 2 derived blue-ceramic files),
all md5/sha256-verified. Total import folder after the fifth
pass: **~273 MB, 373 files**. The sixth pass alone added
**25 files, ~26 MB kept on disk** (18 texture + 6 model + 1 HDRI
files; two slugs it first downloaded turned out to be already on
disk since pass 1, so their bytes were md5-identical and added
nothing — see `Docs/design-realism-6.md` §1). Total import folder
after the sixth pass: **~297 MB, 398 files** (225 texture + 132
model + 11 HDRI + 18 derived incl. `_generate.py` + 11 audio +
`MANIFEST.json`). Total import folder after the seventh pass: **~345 MB, 430 files**
(243 texture + 139 model + 12 HDRI + 18 derived incl. `_generate.py` + 17 audio +
`MANIFEST.json`). The seventh pass alone added **26 files, ~23 MB** (18 texture +
7 model + 1 HDRI), all md5/sha256-verified. Total import folder
after the tenth pass: **~428 MB, 523 files** (297 texture + 157
model + 15 HDRI + 34 audio + 18 derived + 2 manifests, measured
Nov 22, 2026).

## 2. Derived in-repo textures (made here, not downloaded)

Generated by `Content/ECHO/Imported/Derived/_generate.py` (fixed
random seed — re-run it to regenerate byte-identically):

| Catalogue key | File | How |
|---|---|---|
| `MI_Brick_Scorched` | `Derived/scorched_brick/scorched_brick_diff_1k.jpg` | Poly Haven `red_brick` (CC0) darkened 48%, desaturated, soot blotches. Verified visually: dark sooty red brick. Rough + normal are **shared with `red_brick`** (not duplicated). |
| `MI_Paper_Ledger` | `Derived/aged_paper/aged_paper_diff_1k.jpg` + `aged_paper_rough_1k.jpg` | Procedural from scratch: cream paper, fibre noise, stains, edge burn. Verified visually. Lakemont Ledger pages / notes — fictional masthead only. |
| `MI_Gold` | `Derived/gold_brass/gold_brass_{diff,rough}_1k.jpg` | Procedural brass (avg RGB 203,164,43). Stand-in: real Fab gold/brass is still better, but this reads as gilt trim in the gala. |
| `MI_CarPaint_Pearl` | `Derived/car_paint_pearl/car_paint_pearl_{diff,rough}_1k.jpg` | Procedural near-black pearl paint (avg RGB 14,13,18) with metallic flakes. Stand-in: Epic Automotive paint is still better. |
| `MI_Chrome` | `Derived/chrome/chrome_{diff,rough}_1k.jpg` | Procedural polished chrome (avg RGB 216,216,218). NOT `metal_plate` — that is weathered steel (`MI_Metal_Plate`). |
| `MI_Tire` | `Derived/tire_rubber/tire_rubber_{diff,rough}_1k.jpg` | Procedural tire rubber with tread grooves (avg RGB 25,25,25). |
| `MI_CarGlass_Dark` | `Derived/dark_glass/dark_glass_{diff,rough}_1k.jpg` | Procedural dark glass (near-black blue-grey, faint sheen). Third pass: Poly Haven has no glass texture — same honest-derived approach as chrome. In Unreal: roughness 0.05. |
| `MI_Glass_Frosted` | `Derived/frosted_glass/frosted_glass_{diff,rough}_1k.jpg` | Procedural frosted glass (pale blue-grey, heavy blurred blotches). Third pass. In Unreal: translucent, roughness 0.4, opacity 0.35, refraction 1.0. |
| `MI_Tile_Blue_Ceramic` | `Derived/blue_ceramic_tile/blue_ceramic_tile_{diff,rough}_1k.jpg` | Procedural glazed 8x8 blue ceramic tile, cream grout (avg #4977A0, tile centre (56,99,154)). Fourth pass — fixes the `MI_Tile_Blue` stand-in: no Poly Haven floor tile is actually blue (floor_tiles_02/04/06/08/09 probed, all beige/brown stone), so this is derived from scratch like chrome/glass. Miami bathroom floor. |

## 3. Coverage against the 24-material catalogue

**Now sourced on disk (23 of 24):** everything from the first two
passes plus the 13 third-pass textures, the two derived glass
textures, and the 3 fourth-pass textures plus the derived blue
ceramic tile. The extended catalogues in
`graphics_detail.EXTENDED_CATALOGUE` (35 keys),
`graphics_detail3.EXTENDED_CATALOGUE_3` (13 keys),
`graphics_detail4.EXTENDED_CATALOGUE_4` (3 keys) and
`graphics_detail5.EXTENDED_CATALOGUE_5` (8 keys) and
`graphics_detail6.EXTENDED_CATALOGUE_6` (6 keys) and
`graphics_detail7.EXTENDED_CATALOGUE_7` (6 keys) and
`graphics_detail8.EXTENDED_CATALOGUE_8` (6 keys) and
`graphics_detail9.EXTENDED_CATALOGUE_9` (6 keys) and
`graphics_detail10.EXTENDED_CATALOGUE_10` (6 keys) plus the derived
textures mean **108 material keys have source files on disk in total**
(102 was the pass-9 count, 96 the pass-8 count).

**Still not sourced as a texture (1 of 24) — and honestly not
texture-shaped:** `MI_Ripple_Paper` (already in-repo procedural,
`MPC_Ripple` — a torn-paper edge effect, not a surface; no download
can cover it). The two glass keys that were unsourced in pass 2 are
now covered by the derived textures in §2 above; Epic Automotive
Materials on Fab would still be better for the Echo reveal close-up.

## 4. Import checklist — Hunter's laptop, Unreal Editor 5.8

Do this once, in order. Nothing below was done on this VM.

1. **Pull the repo** (this pass is local-only until pushed; the
   `Content/ECHO/Imported/` folder comes with it — ~428 MB, so let
   the pull finish).
2. **Textures:** in the Content Browser, right-click
   `Content/ECHO/Imported/PolyHaven/Textures/<slug>/` → **Import**
   is not needed for files already on disk under `Content/` — the
   editor picks them up on project open / rescan. For each texture
   set, confirm the three maps imported as: diffuse → sRGB on,
   roughness → sRGB **off**, normal (`*_normal_1k.jpg`) → sRGB off,
   **Compression: Normalmap**, and check "Flip Green Channel" is
   **off** (these are DirectX normals).
3. **Materials:** for each catalogue key, create a Material Instance
   named `MI_<key>` under
   `Content/ECHO/Imported/PolyHaven/Materials/` (e.g.
   `MI_Floor_BlackMarble`), parented to the project's master
   material, and plug in Diffuse / Roughness / Normal. Then
   uncomment the matching line in `settings.py`
   `MATERIAL_OVERRIDES` (they are written out, commented, with the
   intended paths — see §5) and re-run
   `setup.ps1 -Stages "level,sequence"`. `materials.get()` warns
   and falls back to the generated material if a path is missing, so
   a half-finished set degrades gracefully instead of breaking the
   build.
4. **Models:** drag each `.fbx` from
   `Content/ECHO/Imported/PolyHaven/Models/<slug>/` into the
   Content Browser (or **Import** it). Import at **1k**, **do not**
   generate LODs by hand (the editor can), and let it pull its
   `textures/` folder in alongside. Place them by hand where the
   dressing / level builders expect them: street lamps on Delancey
   and the gala plaza, hydrant + trash can in the Trial 1 alley,
   crates in the FAR warehouse / sewers, planters on the gala plaza,
   manhole cover at the sewer entry, school chairs in Miami High.
   The greybox dressing boxes they replace are tagged
   `ECHO.Dress.<map>.<label>` — delete the box when the mesh lands.
5. **HDRIs:** import each `.hdr` (sRGB off), then set the sky /
   HDRI backdrop per map from `graphics_detail.HDRI_ENVIRONMENTS`
   (night rain for Trial 1, golden hour for Miami, overcast for the
   funeral). Add the volumetric / weather specs from
   `graphics_detail.WEATHER_VOLUMETRICS` (rain, snow, smoke, dust)
   and the per-state post-process volumes from
   `graphics_detail` / `visual_design.post_process_for(state)`.
6. **Verify:** run `python3 Content/Python/echo_kit/echo_validate.py`
   (offline, must pass first), then
   `ET.verify()` in the editor console, then Play-In-Editor on
   `L_Prologue_Gala` and `L_Trial1_Riverside2008` and judge the
   materials in play. 1k textures are the working resolution; swap
   individual sets to 2k from the same Poly Haven slugs if a
   close-up needs it (re-run `/tmp/download_assets.py` /
   `/tmp/download_graphics2.py` with the resolution changed — the
   scripts are outside the repo, ask Cooper for them, or
   re-download the slug from polyhaven.com).

## 5. Wiring done on this VM (text/Python only)

- `Content/Python/echo_kit/assets_sourced.py` (new): the
  `SOURCED_ASSETS` record — every sourced file, its catalogue key,
  its intended `/Game/...` path after import, its licence, and
  `validate_sourced_assets()`, which checks every file exists on
  disk, is non-empty, is a readable image / FBX, and has a licence
  record. Run it standalone: `python3 assets_sourced.py`.
- `settings.py`: `SOURCED_TEXTURES` now has **108 keys** (was 102)
  and the commented `MATERIAL_OVERRIDES` lines cover all 108, to
  uncomment after step 3 above. `ECHO_CAR_MESH`,
  `CAST_BLUEPRINTS` and `IDLE_ANIM` are untouched (still empty —
  no car, no MetaHumans, no Mixamo clips were sourced here).
- `visual_design.py`: 23 of 24 `MATERIAL_CATALOGUE` entries now
  carry a `"sourced"` record (source, slug, licence, folder) — the
  two new ones are the derived dark glass / frosted glass.
  The one uncovered entry (`MI_Ripple_Paper`) still says
  procedural, honestly.
- `graphics_detail.py` (new, second pass): the extended 35-key
  catalogue (30 new Poly Haven keys + 5 Fab-gap records), the
  realistic-materials tuning table (`BASE_TUNING`: roughness /
  metalness / normal strength per material), lighting rigs for all
  17 maps, volumetric fog / rain / snow specs, HDRI environments
  (4 on disk + 5 to pull), camera / depth-of-field / lens specs
  for the 6 cinematics, 40 extra dressing items across 17 maps
  (reusing level-builder prop centres), and model placements for
  all 9 models. `validate_graphics_detail()` passes (0 errors).
- `assets_sourced.py`: now records **78 sourced assets, 18 models,
  10 HDRIs** (was 70 / 15 / 9 in pass 4, 66 / 11 / 6 in pass 3,
  51 / 9 / 4 in pass 2, 17 / 8 / 0 in pass 1);
  `validate_sourced_assets()` also checks the HDRIs now and passes.
  `coverage()` now counts the base-catalogue intersection honestly:
  **23/24** (it used to return the raw sourced-key count, 51,
  against 24).
- `graphics_detail3.py` (new, third pass): the extended 13-key
  catalogue + 2 derived glass records, 2 more HDRIs (6 total, 3
  still to pull), lighting rigs for the 15 historic maps + the
  Rivers office, time-of-day rigs (dawn/day/dusk/night) for the
  hub / Riverside / Miami, 3 more volumetric specs, establishing
  shots for all 15 historic maps, 44 extra dressing items across
  18 maps (including the historic maps and the office, which had
  no dressing before), and model placements for Barrel_01 +
  SchoolDesk_01. `validate_graphics_detail3()` passes (0 errors).
- `performance.py`: LOD guidance added for Barrel_01 (2 LODs) and
  SchoolDesk_01 (3 LODs, like the chair).
- `echo_validate.py` **is** wired in this pass (unlike pass 2):
  new `_graphics_detail()` and `_graphics_detail3()` sections
  run both graphics validators + the sourced-assets check and pin
  23/24 coverage, 66 keys, 11 models, 6 HDRIs.
- `graphics_detail4.py` (new, fourth pass): the extended 3-key
  catalogue + derived blue tile, `RETUNED_USES` (the three pass-3
  stand-ins narrowed to their honest uses, enforced by the
  validator), 3 more HDRIs (9 total, none left to pull), 6
  lighting-polish entries, 30 extra dressing items across 10 maps,
  and model placements for the 4 new models (13 placements).
  `validate_graphics_detail4()` passes (0 errors).
- `performance.py`: LOD guidance added for the 4 fourth-pass models
  (plant 2 LODs, bookshelf 2, radio 3, clock 2).
- `echo_validate.py`: new `_graphics_detail4()` section runs the
  pass-4 validator and pins 78 keys, 18 models, 10 HDRIs (updated
  from 70 / 15 / 9 in this pass); the
  `_collectibles` section pins 38 conversations (was 30) and the
  detail4 Echo / journal behaviour.
- `graphics_detail5.py` (new, fifth pass, hero maps): the extended
  8-key catalogue (5 keys at 2k for the gala / lab / Miami hero
  maps, 3 at 1k), 1 more HDRI (`venice_sunset`, Miami golden hour —
  the HDRI to-pull list stays empty, 10 on disk), 5 lighting-polish
  entries for the 5 hero maps, 30 extra dressing items across those
  5 maps (6 each), and model placements for the 3 new models
  (7 placements: 2 chandeliers, 2 sofas, 3 tables).
  `validate_graphics_detail5()` passes (0 errors) and pins the two
  honest measurements — walnut #AB947E (pale tan, not dark) and
  weathered blue plaster #87A49F (teal-green, not blue).
- `performance.py`: LOD guidance added for the 3 fifth-pass models
  (chandelier 3 LODs, sofa 3, table 2).
- `echo_validate.py`: new `_graphics_detail5()` section runs the
  pass-5 validator and pins 8 keys / 5 at 2k / 1 HDRI / 5 polish /
  30 dressing / 7 placements; the `_unreal_ready` section now pins
  78 Material Instances to create (was 70).
- `graphics_detail6.py` (new, sixth pass, remaining maps): the
  extended 6-key catalogue (1 key at 2k for the sewer mossy brick,
  5 at 1k) plus `REUSED_KEYS_6` — `corrugated_iron` and
  `dark_wooden_planks` were already on disk since pass 1 as
  `MI_Metal_Corrugated` / `MI_Wood_Floor`, so they are reused, not
  re-keyed; 1 more HDRI (`approaching_storm`, FAR camp storm sky —
  the HDRI to-pull list stays empty, 11 on disk), 9
  lighting-polish entries for the 9 dressed maps, 30 extra dressing
  items across those 9 maps, and model placements for the 3 new
  models (8 placements: 3 lanterns, 3 chairs, 2 barriers).
  `validate_graphics_detail6()` passes (0 errors) and pins the
  three honest measurements — mossy brick #261F0C (near-black
  brown, not green), dark planks #53493E (mid grey-brown, not very
  dark, via the reused key), old sandstone #88683E (genuinely warm,
  filling the warm-sandstone need pass 5 left open).
- `performance.py`: LOD guidance added for the 3 sixth-pass models
  (lantern 2 LODs, chair 2, barrier 1) and the 3 seventh-pass models
  (microscope 2 LODs, compass 2, television 2) and the 3 eighth-pass models
  (encyclopedia set 2 LODs, vase 2, camera 2).
- `echo_validate.py`: new `_graphics_detail6()` section runs the
  pass-6 validator and pins 6 new keys / 2 reused keys / 1 at 2k /
  1 HDRI / 9 polish / 30 dressing / 8 placements; the `_sourced`
  section now pins 84 / 21 / 11 and fails if two keys ever share
  one Poly Haven slug; the `_unreal_ready` section now pins 84
  Material Instances to create (was 78). Pass 7 adds a new
  `_graphics_detail7()` section (6 new keys / 1 at 2k / 1 HDRI /
  7 polish / 30 dressing / 6 placements); the `_sourced` section
  now pins 90 / 24 / 12 and the `_unreal_ready` section now pins 90
  Material Instances to create (was 84). Pass 8 adds a new
  `_graphics_detail8()` section (6 new keys / 1 at 2k / 1 HDRI /
  5 polish / 30 dressing / 6 placements); the `_sourced` section
  now pins 96 / 27 / 13 and the `_unreal_ready` section now pins 96
  Material Instances to create (was 90). Pass 9 adds a new
  `_graphics_detail9()` section (6 new keys / 1 at 2k / 1 HDRI /
  5 polish / 30 dressing / 6 placements); the `_sourced` section
  now pins 102 / 30 / 14 and the `_unreal_ready` section now pins 102
  Material Instances to create (was 96). Pass 10 adds a new
  `_graphics_detail10()` section (6 new keys / 1 at 2k / 1 HDRI /
  5 polish / 30 dressing / 6 placements); the `_sourced` section
  now pins 108 / 33 / 15 and the `_unreal_ready` section now pins 108
  Material Instances to create (was 102).

## 6. What is still NOT in the repo (needs Hunter in Unreal / Fab)

- **MetaHumans** (Dr. Rivers, Isabella, assistant) — create inside
  UE 5.6+ MetaHuman Creator, per `Kit/ASSETS.md` §4.
- **Echo car mesh** — free concept / sci-fi car from Fab, plus Epic
  Automotive Materials for paint / glass / chrome / tire.
- **City Sample Vehicles / Crowds / Game Animation Sample** —
  Fab, Epic Games (drivable cars, crowd, 500+ mocap anims).
- **Weapon, spider, elevator car, convoy / ambulance assets** —
  still needed for the Josh arc set pieces; no CC0 equivalents
  were sourced in this pass.
- **Frosted glass / car glass** — derived stand-ins are now in the
  repo (see §2: `dark_glass`, `frosted_glass`); Epic Automotive
  Materials on Fab would still be better for the Echo reveal
  close-up.
- **Sound** — crowd applause, camera shutter, rain on glass:
  Fab audio or freesound.org (login-gated download — not done
  here).
- **Anything `.uasset`** — no material instances, meshes, or
  Blueprints were created here. The first real screenshot of the
  game still has to come from Hunter's laptop after §4.
