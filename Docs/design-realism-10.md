# Design realism — graphics pass 10 (Nov 22, 2026)

Sprint 2 of the sixth batch of 10. Dresses the five new H31–H35
historic maps (Boston 1876, Menlo Park 1879, Kitty Hawk 1903,
Harbour Grace 1932, Moon 1969) with sourced Poly Haven CC0 assets,
plus four more Blender scripts for props the free sites do not
cover well. Same rules as passes 5–9: all CC0, md5/sha256-checked,
no login, no reused keys (one-slug-one-key, checked in
`echo_validate._sourced`).

## What was sourced

**6 new textures, 18 files** (diff + normal + rough each, DirectX
normals; one at 2k — coast sand; five at 1k):

| Key | Slug | Res | Use |
|---|---|---|---|
| `MI_Sand_Coast` | `coast_sand_01` | 2k | Kitty Hawk dunes |
| `MI_Moon_Regolith` | `moon_01` | 1k | Moon surface |
| `MI_Brick_Wall_1876` | `brick_wall_001` | 1k | Boston workshop walls |
| `MI_Wood_Planks_Brown` | `brown_planks_03` | 1k | Boston workshop floor |
| `MI_Grass_Sparse` | `sparse_grass` | 1k | Harbour Grace field |
| `MI_Dirt_Floor` | `dirt_floor` | 1k | Menlo Park lab floor |

**3 models, 6 files** (FBX 1k + diff JPG): `vintage_telephone_wall_clock`
(Boston workshop), `lightbulb_01` (Menlo Park bench), `binoculars`
(Kitty Hawk dunes + Harbour Grace field).

**1 HDRI**: `derelict_airfield_01` (1k.hdr) — overcast morning sky
over a grass field, for Harbour Grace 1932.

Totals after this pass: **108 texture keys / 33 models / 15 HDRIs**,
`Content/ECHO/Imported/` = 517 files, ~424 MB. The laptop step is
now **108 Material Instances** to create (was 102).

## Honest measured colours (64x64 downsample average of the diff)

The names lie again — the validator pins the measured averages, not
the names:

- `MI_Sand_Coast` averages **#81725B** — warm mid-brown grey, not
  pale sand. The dunes read as a warm tan-brown, which fits the
  Kitty Hawk morning; a pale-sand need stays open.
- `MI_Moon_Regolith` averages **#7D766C** — mid grey-BROWN, not
  grey. The Moon surface reads warm, not cold. A cold grey moon
  surface is still unsourced.
- `MI_Brick_Wall_1876` averages **#644A3B** — dark warm brown, not
  red. The Boston workshop reads as old dark brick; the standard
  red brick is `MI_Brick_Red` (pass 5).
- `MI_Wood_Planks_Brown` averages **#6B6359** — mid grey-brown, not
  brown. The workshop floor reads grey-brown; the warm brown
  planks are still unsourced.
- `MI_Grass_Sparse` averages **#4F3D15** — dark olive-brown, not
  green. The Harbour Grace field reads as dry late-spring grass;
  a green field is still unsourced.
- `MI_Dirt_Floor` averages **#B68B63** — warm tan. This one is
  honest: a packed-earth lab floor, exactly what Menlo Park needs.

Near-misses avoided: `sand_01`, `grass_ground`, and `metal_plate`
were already on disk since asset pass 1 — different slugs were
used instead, so no key was re-keyed and no file was duplicated.

## Lighting polish (5 entries, one per H31–H35 map)

- Boston 1876: warm workshop key 3000K, 35 lux, oil-lamp fill.
- Menlo Park 1879: cool lab key 4500K, 40 lux, bulb-point fill.
- Kitty Hawk 1903: bright dune sun 600 lux, sand-bounce fill.
- Harbour Grace 1932: overcast morning from the airfield HDRI,
  120 lux key, no hard shadows.
- Moon 1969: harsh sun 900 lux, **near-black fill 8.0 lux on
  purpose — there is no atmosphere**, so the shadows stay black.

## Dressing (30 items, 6 per map) and model placements (6)

Six dressing items per H31–H35 map in `graphics_detail10.py`
(workshop benches and telephone wires in Boston; lab benches, bulb
rigs, and battery jars in Menlo Park; dunes, glider trestles, and
the marker stone at Kitty Hawk; field fence, hangar door, and fuel
drums at Harbour Grace; regolith mounds, the flag, and the LM leg
on the Moon). Model placements: 2 wall telephones (workshop +
attic), 2 bulbs (lab bench + bulb rig), 2 binoculars (dunes +
field).

## Blender scripts (4 new, 12 total)

- `wright_flyer.py` — simplified Wright Flyer biplane, 6.00 m span.
  The real Flyer spanned 12.3 m; the script notes this and builds
  a half-scale stand-in so it fits the greybox dune without
  dwarfing the player. Two wings, struts, canard, rudder, props.
- `telephone_box.py` — 1876 wall telephone box, 0.50 x 0.28 x
  0.75 m: wooden box, slanted top, receiver hook, handset, crank.
- `edison_lab_bench.py` — 2.00 x 0.80 x 0.90 m lab bench with a
  bulb rig (glass bulb sphere on a socket) and two battery jars.
- `lunar_module_leg.py` — 2.20 m lunar module leg section: ascent
  stage box, main leg at 30 degrees, secondary strut, footpad
  disc. The leg's lower end lands at z = 0.064, the footpad
  centre — checked by hand, since the first draft put it below
  the floor (z = -0.086).

All four are syntax-checked only (`python3 -m py_compile`) and
have never run in Blender — no Blender is installed on this VM.
See `Kit/blender/README.md` for the run commands and the honest
status note.

## What this pass deliberately does NOT dress

The Trial maps are already covered by passes 6–7 (Trial 2/3/4/7
dressed, Trial 5/6 reuse the same material story). No Trial map
was thin enough to need pass-10 dressing, so all 30 items went to
the five new historic maps. The five H31–H35 maps were the thin
ones — they shipped greybox-only in sprint 1.

## Wiring

- `settings.py`: `SOURCED_TEXTURES` 102 → 108 keys; commented
  `MATERIAL_OVERRIDES` lines 102 → 108.
- `assets_sourced.py`: `SOURCED_ASSETS` 102 → 108 entries,
  `SOURCED_MODELS` 30 → 33, `SOURCED_HDRIS` 14 → 15.
- `performance.py`: LOD rows for the 3 new models (2 LODs each).
- `echo_validate.py`: new `_graphics_detail10()` section (6 keys /
  1 at 2k / 1 HDRI / 5 polish / 30 dressing / 6 placements);
  `_sourced` pins 108 / 33 / 15; `_unreal_ready` pins 108 Material
  Instances; QA pin 458 → 466; `_qa_audit_13` guard pins moved
  the same way (71 local commits, 466 QA cases — the guard's own
  docstring says a sprint that moves a count must move the string
  too).
- `editor_tools.py`: "unreal ready" step now says 108 MIs.
- Docs re-pinned: `UNREAL-BUILD-GUIDE.md` (71 commits, 108 / 33 /
  15, ~424 MB, 466 QA cases), `GROK-HANDOFF.md` (108 assets, 108
  MIs, 15 HDRIs, ~424 MB), `ASSETS-SOURCED.md` (§5 totals, §6
  validator paragraph).
- QA: D10-01–D10-08 added to `Docs/qa-playtest.md`, all NOT RUN.
  Total **466 distinct QA cases, all NOT RUN**.

## Totals after this pass

108 texture keys / 33 models / 15 HDRIs, `Imported/` 517 files
~424 MB, catalogue 23/24 (`MI_Ripple_Paper` still the one
uncovered entry — a torn-paper edge effect, not a surface).
Campaign counts unchanged: 970 beats (1022 in data), 1,160
triggers, 86 quests, 21 ending lenses, save v6. No new beats,
no new quests, no timeline moves — this pass is dressing only.
