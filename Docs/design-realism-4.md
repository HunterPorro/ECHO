# ECHO — Design realism, detail pass 4 (Nov 21, 2026)

Fourth detail / graphics pass, same night as pass 3. Hunter's prompt:
"next detail and graphics improve." This pass does three things pass 3
left open: it fixes the three stand-in materials pass 3 flagged
honestly instead of re-documenting them, it closes the HDRI to-pull
list, and it dresses the maps that were still thinnest (gala, Rivers
home, lab, hub, sewers, Miami High) with fictional signage and props
so the world reads as lived-in rather than greybox-plus-texture.

## 1. The three pass-3 stand-ins, fixed

Pass 3 measured three catalogue keys and found each one was lying
about what it was:

| Key | Pass 3 measurement | What pass 4 does |
|---|---|---|
| `MI_Tile_Blue` (`blue_floor_tiles_01`) | averages beige (#958B71) — blue pattern on a cream field, not a blue floor | **Replaced as the blue floor** by a new derived texture `MI_Tile_Blue_Ceramic` (glazed 8x8 tiles, cream grout, avg **#4977A0**, tile centre (56,99,154) — genuinely blue). `MI_Tile_Blue` is kept in the catalogue but retuned to **pattern accent only** (border inlay, never a whole floor). No Poly Haven floor tile is actually blue — floor_tiles_02/04/06/08/09 were all probed and are beige/brown stone — so this one is derived from scratch, like chrome and glass before it. |
| `MI_Grass` (`grass_ground`) | averages dry brown (#6D603D) — neglected lawn, not lush green | **Replaced as the lush lawn** by a real CC0 source, `MI_Grass_Lush` (`leafy_grass`, avg #978359 — leafy green over brown litter, visually verified greener than `grass_ground`). `MI_Grass` is retuned to **dry / neglected ground only**. |
| `MI_Brick_Painted` (`painted_brick`) | averages blue-grey (#779EAA) — a painted wall, but not the cream brick the dressing assumed | **Split, not replaced:** the wall use gets a real CC0 source, `MI_Plaster_Blue` (`blue_plaster_wall`, diff genuinely blue, avg **#7296AA** — an earlier #F4F4F4 reading was a wrong file pick), and the cream-brick use gets another real CC0 source, `MI_Brick_Painted_Cream` (`painted_worn_brick`, avg #AA9D77). `MI_Brick_Painted` is retuned to **blue-grey painted wall only**. |

The retunes are enforced, not just documented:
`graphics_detail4.RETUNED_USES` maps the three old keys to their
narrowed uses, and `validate_graphics_detail4()` fails if any of the
three appears in a pass-4 dressing item. The catalogue is now
**23/24** — unchanged in count, because the three fixes add new keys
rather than covering the one remaining gap: `MI_Ripple_Paper` is
still a torn-paper edge effect, not a surface, and no download can
cover it.

## 2. What was downloaded (Poly Haven, CC0)

Downloaded with `/tmp/download_graphics4.py` (kept outside the repo).
Poly Haven's API was down (HTTP 522) again, so slugs were found by
web search and HEAD-probed against `dl.polyhaven.org`; every file was
still md5-checked on download. No login was needed or used.

**3 textures, 9 files** — `leafy_grass`, `blue_plaster_wall`,
`painted_worn_brick` (diff + normal + rough each, 1k JPG, DirectX
normals).

**3 HDRIs, 1k `.hdr`** — `st_peters_square_night`,
`zwinger_night`, `cobblestone_parish_road`. This **closes the HDRI
to-pull list**: pass 2 left 5, pass 3 pulled 2, pass 4 pulls the
last 3. There are now **9 HDRIs on disk** and none left to pull.

**4 models** — `potted_plant_01` (15 files), `wooden_bookshelf_worn`
(8), `vintage_radio_transceiver` (15), `wall_clock` (11). 49 model
files in total.

**1 derived texture** — `blue_ceramic_tile` (diff + rough), generated
by `Content/ECHO/Imported/Derived/_generate.py`
(`blue_ceramic_tile()`, fixed seed).

Pass 4 added **63 files, ~35.3 MB downloaded** (+ 2 derived files).
`Content/ECHO/Imported/` is now **~223 MB, 332 files** (183 texture
+ 117 model + 9 HDRI + 18 derived incl. `_generate.py` + 3 audio
+ 2 manifests).

## 3. Dressing: 30 new items across 10 maps

`graphics_detail4.DRESSING_EXTRA_4` — 30 items, all fictional
brands only (Lakemont Ledger, Lucky Star Deli, Rivers Industries,
Miami High). The thinnest maps from passes 1–3 get the most:

- **Gala (4):** GalaEchoBanner, LedgerNewsstand, RiversBannerWall,
  MosaicStageFloor.
- **Rivers home (4):** FamilyPhotoWall, BookshelfStudyWall,
  RugBedroomRunner, ClockHallway.
- **Lab (3):** LabSafetySign, ProjectIsabellaBoard, LabBenchRow.
- **Hub (6):** DeliMenuBoard, LedgerPosterWall, FARPosterWall,
  PayphoneBooth, BluePlasterWallRow (the new blue plaster, genuinely
  blue), LushParkLawn (the new lush grass).
- **Sewers (3):** SewerWarningSign, FARArrowSign, CreamBrickJunction
  (the new cream brick).
- **Miami High (4):** MiamiHighSign, GymDancePoster,
  BlueCeramicBathroomFloor (the new blue tile's first use),
  LushSchoolQuad.
- **Riverside (2):** BluePlasterRuins, LushParkRegrowth — the park
  growing back in S5.
- **Office (2):** RiversDeskPlaque, OfficeBookshelfWall.
- **FAR warehouse (1):** RadioBench.
- **Campus (1):** CreamBrickLabWall.

13 model placements (`MODEL_PLACEMENTS_4`) put the 4 new models on
those maps: plants (gala, home, office, Miami), bookshelves (home
living room, office, Miami library), radios (FAR warehouse bench,
lab bench), clocks (home hallway, office, Miami, hub bodega).

## 4. Lighting polish: 6 entries

`LIGHTING_POLISH_4` — six map entries, each tying a new HDRI or a
new material into the lighting rigs, not a new lighting system:

- **Gala:** `st_peters_square_night` sky, key 40 / fill 12 lux —
  the plaza finally has a real night sky; the gala hall key stays warm.
- **Campus:** `zwinger_night`, key 30 / fill 10 lux — cool sky fill,
  warm lab windows stay the practicals.
- **Lab:** `zwinger_night`, key 25 / fill 8 lux — lab exterior at
  night; the portal stays the interior key.
- **Chicago 1900s anchor:** `cobblestone_parish_road`, key 300 /
  fill 100 lux — overcast daylight, soft grey key, no hard sun; the
  1900s anchor stops looking like a night map.
- **Miami 1989:** no HDRI, key 600 / fill 200 lux — the blue ceramic
  bathroom floor bounces a cool fill (+20 lux) under the warm Miami
  sun key; the sun stays the key.
- **Hub:** no HDRI, key 400 / fill 120 lux — the lush park lawn
  reads in daylight; the dry grass stays on the funeral lawn and the
  S2 ruins, where neglect is the point.

HDRI environments for the 3 new maps (`HDRI_ENVIRONMENTS_4`):
St. Peter's Square night for the gala plaza exterior (S0 night),
Zwinger night for campus / lab exteriors (S0, S4), cobblestone parish
road for Chicago 1900s daytime (A1900). `HDRI_TO_PULL_4` is empty —
the list is closed.

## 5. Ambient detail: 8 walk-and-talks, 6 collectibles

`collectibles.DETAIL4_*` — wired into the journal, the menus journal
viewer, and the audit:

- **4 Echoes:** `echo_deli_receipt` (S1, hub — a Lucky Star Deli
  receipt, "Two coffees, one sandwich. Somebody's lunch, the day
  before everything changed"), `echo_dance_ticket` (S5, Miami — a
  1989 spring-dance ticket kept in a library book for ten years),
  `echo_radio_dial` (S3, FAR warehouse — a card with the FAR radio
  frequencies, written in pencil in Charlie's handwriting; the dial
  still works), `echo_blue_tile` (S5, Miami — one blue ceramic tile
  pried loose from the bathroom floor: "Genuinely blue — the pattern
  tile in the gala was never this blue").
- **2 Josh field-note journals:** `detail4_journal_1` (unlock ch. 7
  — "The deli sign is still up. Lucky Star Deli, same menu board,
  same prices in pencil. The city changed around it and the sign did
  not notice"), `detail4_journal_2` (unlock ch. 18 — "The dance
  poster is still on the wall. Spring dance, 1989. He is seventeen
  and he does not know her yet, and the poster knows it before he
  does").
- **8 walk-and-talks:** `d4_deli_sign` (Dylan, S1→S1a — "Then the
  sign stays. Whatever else we change, the sign stays"),
  `d4_payphone` (Dylan, S2→S2a — the payphone that works and nobody
  uses), `d4_far_poster` (Charlie, S3→S3a — "That is the whole war,
  Josh"), `d4_sewer_arrow` (Charlie, S3→S3a — "In a sewer, an arrow
  is a promise"), `d4_radio_far` (FAR leader, S3→S3a — the radio
  "older than the revolution"), `d4_dance_poster` (Ava, S5 — "ask
  him to dance. Properly, this time"), `d4_library_books` (Ava, S5 —
  the library card says Rivers), `d4_park_regrowth` (Dylan, S5 —
  "Grass. Real grass, not the dry stuff… That is the ending, Josh.
  Not a speech. Grass").

Journal totals after this pass: **37 Echoes / 10 Ledger pages /
26 journals / 38 conversations** (was 33 / 10 / 24 / 30).

## 6. Wiring and validation

- `graphics_detail4.py` (new): 3-key extended catalogue + derived
  blue tile, `RETUNED_USES`, 3 HDRIs, 6 lighting-polish entries,
  30 dressing items, 13 model placements, `validate_graphics_detail4()`
  (0 errors on first run).
- `assets_sourced.py`: 4 new texture keys, 4 models, 3 HDRIs —
  **70 sourced assets, 15 models, 9 HDRIs**; `validate_sourced_assets()`
  0 errors. (One repair during wiring: two registry inserts landed
  after their dicts' closing braces and had to be moved inside; the
  file now parses and validates clean.)
- `settings.py`: `SOURCED_TEXTURES` 66 → 70 keys.
- `performance.py`: `MODEL_LOD` rows for the 4 new models (plant 2,
  bookshelf 2, radio 3, clock 2); comment updated 11 → 15 models.
- `collectibles.py`: `DETAIL4_ECHOES` / `DETAIL4_JOURNALS` /
  `DETAIL4_CONVERSATIONS`, `find_detail4_echo()`,
  `validate_detail4_collectibles()`; `CONVERSATIONS.extend(...)`
  and `journal()` include the new lists.
- `menus.py`: journal viewer shows the new Echoes and journals;
  validator counts updated.
- `audit6.py`: `all_echoes` / `all_journals` include the DETAIL4
  lists; the game-systems journal-totals claim updated to 37 / 26 / 38.
- `echo_validate.py`: new `_graphics_detail4()` section (import,
  wired into `main()`, PASSED line), plus `_collectibles` pins
  (conversations 30 → 38; S1 list gains `d4_deli_sign`; detail4
  Echo/journal behaviour checks).

Validation after this pass: `py_compile` OK; `echo_validate.py`
**PASSED**; `intro_validate.py` OK (33 beats, 39 triggers, 36 quests,
10 timeline states); `Kit/tools/mock_run.py` all targets
(all, intro, hub, josh, trials, anchors, trial1, historic, design,
slice, slice2, slice3, ripple) — **25 runs, 0 failures**;
`audit6.py` — **18 findings, 0 FIX, 18 notes** (the one FIX it
flagged mid-pass was a stale journal-totals line in
`Docs/game-systems.md`, fixed in this pass).

## 7. What is still NOT real

Same as every pass before this one: nothing here has run in Unreal.
The blue tile, the lush grass, the blue plaster and the cream brick
are real files with measured colours, but whether the blue tile reads
as blue under the gala chandeliers, whether the grass reads as lush
under the Riverside sun, and whether the deli sign backlight works at
night are all **Hunter's laptop questions** — they need the import
(§4 of `Docs/ASSETS-SOURCED.md`), the Material Instances, and a
Play-In-Editor look. The dressing items are data in the level
builders; they are not placed meshes until the builders run in the
editor. No beats were added in this pass (464 campaign beats, 492 in
data, unchanged); this was a detail pass, not a story pass.
