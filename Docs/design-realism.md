# ECHO — Design realism pass 3 (Nov 21, 2026)

Hunter: "keep improving the design and make it more realistic."
This pass is the third graphics/asset pass, not a story pass. No
beats, chapters, or decisions changed. `T1_LOOK` stays `"night"`,
Q1–Q10 stay open, no 1939 Germany content.

## What changed

**Assets sourced (Poly Haven CC0, md5/sha256-verified):**
13 new textures (39 files), 2 new HDRIs, 2 new FBX models —
55 files, ~33 MB. `Content/ECHO/Imported/` is now **~187 MB,
269 files**. Full record: `Docs/ASSETS-SOURCED.md` + `MANIFEST.json`.

- Textures that dress the maps that were still bare: decrepit
  wallpaper (Rivers home / killers' house / office), dirty carpet,
  rusty metal grate (lab / sewers), sandstone blocks (Saqqara),
  marble mosaic (gala entry / Miami / Syracuse), blue-grey painted
  brick (hub / bodega / ruins), herringbone parquet (gala / home /
  office), clay roof tiles (Miami), gravel (alleys / sewers /
  courtyards), old stone wall (Chicago / historic), concrete block
  (FAR warehouse / campus / lab), blue-pattern tile (Miami High),
  dry grass (funeral lawn / park).
- HDRIs: `dikhololo_night` (steppe anchor sky — the star field is
  the key light) and `preller_drive` (S3a empty night streets).
- Models: `Barrel_01` (oxide_grey variant — lab / sewers / hub)
  and `SchoolDesk_01` (Miami High classrooms, pairs with the
  SchoolChair_01 already in the repo).

**Derived glass (in-repo, `Derived/_generate.py`):** `dark_glass`
and `frosted_glass` — Poly Haven has no glass texture, so these are
made from scratch like chrome/gold in pass 2. This takes the base
24-key catalogue from **21/24 to 23/24 texture-sourced**. The only
key left is `MI_Ripple_Paper`, a torn-paper edge effect, not a
surface — no texture can cover it, and that is by design, not a gap.

**Lighting:** rigs for the 10 historic maps + the Rivers office
(the two map groups pass 2 never covered), and time-of-day rigs
(dawn/day/dusk/night) for the hub, Riverside, and Miami — the three
outdoor maps now change across the day instead of holding one look.
3 more volumetric specs (steppe dust, S3a drizzle, Saqqara night
dust). Establishing shots (focal/aperture/DoF) for all 10 historic
maps — the one wide shot that sells each era.

**Dressing:** 44 more items across 18 maps, including the historic
maps and the Rivers office, which had no dressing before. Every
item reuses level-builder bounds and is checked against them by
`validate_graphics_detail3()`.

**Honest stand-ins (do not mistake these for the real thing):**
- `blue_floor_tiles_01` averages beige (#958B71) — blue pattern on
  a cream field, not a blue floor.
- `grass_ground` averages dry brown (#6D603D) — a neglected lawn,
  not lush green. It suits the funeral grounds and the S2 ruins;
  it is not a park lawn.
- `painted_brick` averages blue-grey (#779EAA) — a painted wall,
  used as one.
- Barrel_01's 'explosive' hazard variant was deliberately not
  downloaded; oxide_grey is the one in the repo.

## What still looks placeholder

- **Everything is still greybox + textures on disk.** No material
  instance exists, no mesh is imported, no lighting is baked, no
  screenshot exists. The realism in this pass is data + source
  files; the look only becomes real when Hunter imports them
  (checklist: `Docs/ASSETS-SOURCED.md` §4) and bakes lighting.
- **People:** no MetaHumans, no Mixamo clips — the cast is still
  mannequins with tinted fabrics. Nothing in this pass changes that.
- **Echo car:** no mesh. Car paint / chrome / tire / dark glass
  are all derived stand-ins now; Epic Automotive Materials on Fab
  would still be better for the reveal close-up.
- **Palms:** Miami has bark (`MI_Palm_Trunk`) but no fronds — a Fab
  palm or a modelled crown is still needed.
- **HDRIs still to pull:** `st_peters_square_night` (gala plaza),
  `zwinger_night` (campus/lab), `cobblestone_parish_road`
  (Chicago daytime) — all CC0, same slugs, in
  `graphics_detail3.HDRI_TO_PULL_3`.
- **1k textures throughout.** 1k is the deliberate working
  resolution on the Radeon 880M; hero close-ups (gala floor, Echo
  paint, Isabella's face) want 2k/4k swaps from the same slugs.

## Validation

- `validate_graphics_detail3()`: 0 errors (44 dressing items,
  13 keys, 2 glass, 2 HDRIs, 11 rigs, 10 establishing shots,
  7 model placements).
- `validate_sourced_assets()`: 0 errors; `coverage()` now counts
  the base-catalogue intersection honestly: **23/24** (it used to
  return the raw sourced-key count against 24).
- `echo_validate.py`: PASSED, with new `_graphics_detail()` and
  `_graphics_detail3()` sections (pass 2's validator was never
  wired in — this pass wires both).
- `mock_run.py`: 0 failures on every target (all, slice, slice2,
  slice3, hub 499, josh 536, intro 288, trials 425, anchors 312,
  historic 631, rivers 92, design 111, trial1 617).
- `audit6.py`: exit 0, 0 fix-needed, 18 notes (same shape as before).

## Still needs Hunter's laptop

Push all local commits (now 23); import per §4 (textures with
sRGB off on rough/normal, DirectX normals, "Flip Green Channel"
off); create the 66 Material Instances and uncomment
`settings.py` `MATERIAL_OVERRIDES`; apply the pass-3 dressing +
lighting rigs + HDRI sky lights; bake lighting; take the first
real screenshot. The GAP-1–GAP-7 fixes and the VS/CE/SC/CW QA
cases are still NOT RUN in-editor.
