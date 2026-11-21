# ECHO — Visual design + Unreal Editor tools (Nov 20, 2026)

The look of the game and the editor side Hunter asked for, as data +
Python the editor runs. **Nothing here is final art and nothing here
ran in Unreal Editor** — this VM cannot run it. What exists is the art
direction as validated data, dressing that spawns in the editor, and
shot lists that build real LevelSequences on the laptop.

## 1. Palettes — one look per timeline state (`visual_design.PALETTES`)

Derived from the tunables already in `settings.py` (gala sky, ripple
State A/B, Trial 1 night/morning) and design-doc ch. 10.1.

| State | Look |
|---|---|
| S0 Origin | Warm gold, blue hour, clear evening |
| S1 Ripple | Twilight, last light, warm bodega neon |
| S1a Saved Block | Hopeful, uneasy, warm sodium |
| S1b Rivers' City | Sleek, branded, teal surveillance |
| S2 Fracture | Cold rainy night, orange fire, desaturated ash |
| S2a Severed Line | Empty, grey, rain |
| S3 Martial Law | Grey, floodlights, smoke + snow |
| S3a No Home | Candlelit, rain at night |
| S4 Lockdown | Burning, smoke + ash, orange fire |
| S5 Restored | Golden hour, humid, warm |
| A2008 | Cold rainy night, red/blue neon on wet asphalt |
| A1989 Miami | Sun-bleached golden hour, pastels, dirt |
| A1900 Chicago | Sepia noir, gaslight, coal smoke |

`visual_design.post_process_for(sid)` turns a palette into a
post-process spec (saturation, grain, vignette, bloom, white temp,
exposure EV, fog). `editor_tools.apply_palette(map, sid)` writes that
spec as a Note actor on the map so the lighting artist has the exact
numbers in the level.

## 2. Materials — the Fab / Megascans catalogue (`visual_design.MATERIAL_CATALOGUE`)

24 entries from `Kit/ASSETS.md`: black marble, white marble, walnut,
wet asphalt, concrete, red carpet, gold, Automotive Materials car
paint / glass / chrome / tire, red brick, scorched brick, wood floor,
rough concrete, corrugated metal, frosted glass, cemetery stone,
snow, cracked asphalt, palm trunk, art-deco tile, aged paper,
ripple paper. Each names its Fab search, the
`settings.MATERIAL_OVERRIDES` hook it fills, its licence, and its
priority (1 = biggest win first). **Check the price and licence on
the listing before building around it** — nothing here downloads
anything, and the whole Quixel library being free on Fab (Nov 5, 2026)
is a listing fact, not a guarantee.

## 3. Dressing — 56 items across 12 maps (`visual_design.DRESSING`)

Set dressing as data: label, centre, size, material, colour, room /
district, states. Centres reuse the level builders' own prop centres
where possible, so dressing cannot drift from the geometry it dresses.
Until the Fab meshes land, dressing spawns as boxes with a material +
colour; `visual_design.apply_dressing(world, map)` spawns them tagged
`ECHO.Dress.<map>.<label>` (+ `ECHO.State.<sid>` per state, so a
ripple can hide them like any other state-tagged prop).

## 4. The ripple look — "time is like paper"

`visual_design.RIPPLE_LOOK`: burning paper edge (ember orange,
320 nits), cyan-white shell, 110 cm edge, 32 cm tear wobble,
40 shreds, 100 embers. Values are the ones in `settings.py`
(`RIPPLE_*`) — the spec cites them, it does not restate different
numbers.

## 5. What NOT to ship (enforced by the validator)

Hunter's six mockup frames (`Docs/concept-art/`) are the direction,
not the art. Two things baked into them must never ship:

1. **The GTA / Red Dead-style HUD** — minimap, health bars,
   objective prompts, the words "Red Dead Redemption". ECHO's HUD
   is the original paper-and-time HUD (`hud.py`).
2. **Real brands** — Budweiser, Chicago Tribune, Dolphins.
   Fictional brands only: Lakemont Ledger, Lucky Star Deli, Rivers
   Industries, Echo, Joshua Industries, Lakemont Lager.

`validate_visual_design()` rejects any dressing label containing a
banned brand, and any palette / material / dressing entry that is
malformed (bad hex, unknown material, centre outside its map's
bounds, unknown state).

## 6. Cinematics — three new shot lists (`cinematics.SEQUENCES`)

| Sequence | Map | Frames | Shots |
|---|---|---|---|
| `LS_Intro_Funeral` | L_Intro_Funeral | 360 (15 s) | 4 — wide crane, procession dolly, casket, Rivers |
| `LS_Josh_Elevator` | L_Josh_Campus | 480 (20 s) | 5 — doors, duck (handheld), muzzle, floor, out |
| `LS_Miami_Finale` | L_Miami1989 | 600 (25 s) | 5 — street, hallway, library, slow-mo, **black** |

The gala reveal, Trial 1 shift / flythrough and ripple demo already
exist (`sequence.py`, `trial1_sequence.py`, `ripple.py`) — this
module references them, it does not rebuild them. The Miami finale
ends on black by design: design-doc Q1 (who fires the final shot,
is young Rivers killed or spared) is UNRESOLVED, Hunter's call.

`cinematics.build_sequence(name)` builds a real LevelSequence in the
editor (camera per shot, camera-cut track, same helpers as
`sequence.build_main`). No MRQ preset exists for the three new
sequences yet — `editor_tools.render_shot(name)` prints the exact
command-line render for the laptop once the preset is created
(copy `MRQ_Gala_1080p_Draft`, point it at the new sequence).

## 7. Editor tools (`editor_tools.py`)

One-click build / verify / dress / render, from the Output Log
Python console:

```python
from echo_kit import editor_tools as ET
ET.checklist()                          # 15 steps, in order
ET.verify()                             # offline validators, in-process
ET.dress_all()                          # dressing on every existing map
ET.apply_palette("L_Hub_Lakemont", "S3")
ET.build_cinematics()                   # the three new sequences
ET.render_shot("LS_Intro_Funeral")      # MRQ command for the laptop
ET.build_all()                          # verify, then dress + cinematics
```

`main.py` has a new `design` stage (never part of `all`):

```powershell
$env:ECHO_STAGES = "design"
UnrealEditor-Cmd.exe ECHO.uproject -ExecutePythonScript="Content/Python/echo_build_all.py"
# design_dress only, or design_cine only, with ECHO_STAGES=design_dress / design_cine
```

The design stage never rebuilds a level — it only dresses maps that
already exist and builds the three cinematics — so it cannot wipe a
director's live actors.

## 8. What still needs the laptop

- Run `ECHO_STAGES=design` in the editor and judge the dressing,
  palettes and shot lists in play (mock_run proves the code paths
  execute: design stage, 0 failures, 56 dressing actors + 14 cameras
  when the maps exist).
- Download the Fab / Megascans / Epic packs in `MATERIAL_CATALOGUE`
  and fill `settings.MATERIAL_OVERRIDES` (check each licence).
- MetaHuman cast, Echo car mesh, weapon / spider / elevator assets
  (see `Kit/ASSETS.md` and `Docs/game-systems.md`).
- Create MRQ presets for the three new cinematics and render Drafts.
- Playtest: the design pass is data + builders, not a playtest.
  Trial 1 look (night vs 11 AM) and design-doc Q1–Q10 are still
  Hunter's calls, untouched here.
