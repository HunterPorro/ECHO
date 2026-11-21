# ECHO — Set pieces, traversal & packaging plan (ch. 8 / 10 / 11b, Nov 20, 2026)

This pass expands three chapters that were stubs in the Josh arc into
playable data, and starts the packaging prep. Everything here is pure
Python + greybox geometry. No `.uasset` is edited, nothing runs in
Unreal here, and nothing here decides anything Hunter has not decided.

## 1. Death Squad interludes — ch. 8, played as Unit 14 (9 beats)

Was 3 beats (Breach / Capone / The Robbery Night). Now 9:

| Beat | What happens | Mechanic |
|---|---|---|
| J08.1 Breach | Squad stacks on the Chicago flat door | combat, staged (squad) |
| J08.2 Capone | The squad does what it came to do | objective, staged — fixed point, not a choice |
| J08.3 The Robbery Night | Watch the burglars from the side of the house | stealth |
| J08.4 Khan | **A flash, not a playable beat** | sight hold (3 s), Timeline Sight vision only |
| J08.5 Debrief | The squad leader asks what you saw | dialogue (2 choices, tone only) |
| J08.6 Rivers Waits | Rivers waits in the dark of his own house | hold (4 s) |
| J08.7 The Ambush | Rivers takes the burglars | combat, staged, shooter "rivers" |
| J08.8 Isabella Lives | Isabella comes home, takes her medicine, lives | objective — fixed point |
| J08.9 Collapse | Crossing back costs you (+25 headache) | hold (3 s) |

**The Khan rule, stated plainly:** the Khan scene is a Timeline Sight
flash. It is shown, never played. There is no kill input, no choice,
no combat trigger, and no dialogue on J08.4 — a child killing is never
playable, staged, or choosable. The validator enforces all of it
(`echo_validate.py` `_josh`: J08.4's mechanic says NON-PLAYABLE, its
trigger is a sight hold, it has no DIALOGUE entry, and no combat
trigger names it). The design doc's recommendation was "non-playable
flash or cut" — this is the flash.

The ambush is the other fixed point in the chapter: Rivers taking the
burglars is what saves Isabella in this timeline. It is staged, not a
choice, and J08.8 says so. New shooter `rivers` in `combat.py`
(spread 40, ammo 6, damage 50) exists only for this beat.

New patrols: `squad_chicago` (the flat), `squad_robbery` (the house),
both on `L_Josh_Riverside`. New props: `ChicagoFlatInterior`,
`FireEscape` (also a traversal prop). New lights: `ChicagoFlatLamp`
(gaslight-dark for the flash), `HousePorchLamp` (the only light when
Rivers waits, full on when Isabella lives). New set pieces:
`chicago_raid` (breach) and `robbery_ambush` (the ambush), with the
`chicago_raid_cam` / `robbery_ambush_cam` rails.

## 2. Code Red Convoy chase — ch. 10 (8 beats)

Was 3 beats (Take the Wheel / Rammed / The Gates). Now 8:

| Beat | What happens | Mechanic |
|---|---|---|
| J10.1 Take the Wheel | The driver is hit, take the wheel | vehicle (convoy) |
| J10.2 Rammed | A German car rams you | combat, staged ram + wave |
| J10.3 The Gates | Helicopter cover to the gates | objective |
| J10.4 PIT Flip | The escort tries the same move — PIT it, slow motion | combat, wave of 1 |
| J10.5 Defib | Rivers' blurry first-person view, defib beats | hold (5 s), vision 0.2 → 1.0 |
| J10.6 Second Ram | A second German car tries the same move | combat, wave of 2 |
| J10.7 Helicopter Cover | The helicopter walks fire ahead to the gates | objective |
| J10.8 Revived | Rivers wakes — what do you tell him? | dialogue (2 choices, tone only) |

The chase is a state machine, `setpieces.ConvoyChase`: the armored
ambulance runs the convoy road (South district, y -1000) from the
wheel (x 0) to the gates (x 1500), speed 1500 cm/s, never below 600.
`D.ram()` drops speed 300 and fires the slow-mo; `D.pit()` flips the
escort; `D.defib()` runs one of 5 defib beats, clearing Rivers' vision
0.2 → 1.0; `D.heli()` walks fire ahead. The chase ends at the gates.

**Scaffolding, said plainly:** no `BP_Convoy` asset exists yet, so in
PIE the chase is a walk objective and the director says so. The state
machine is the chase; the asset is the art. New sequence
`LS_Josh_Convoy` (480 frames, 5 shots: wheel / ram / flip / defib /
gates). New props: `Ambulance`, `RamCar`. New lights:
`ConvoyHeadlights`, `HelicopterSpot`. New set piece `convoy_ram`.

## 3. Traversal — Uncharted-style climb / jump / slide / balance

`traversal.py`: routes are waypoint data, a `TraversalRun` tracks grip
and checkpoints. Rules:

- Node kinds: climb / grab / jump / slide / balance / shimmy / vault / drop.
- Grip is a meter, not a death: a move costs grip, at 0 the player
  slips and resets to the last checkpoint, grip refilled. Same rule as
  combat/stealth elsewhere in ECHO.
- Node 0 is always a checkpoint. Every route has ≥ 4 nodes.
- "Climbing under fire" is a route flag: the girder drains +2 grip/s
  while on it. It does not add a health bar or a fail state beyond the
  slip-and-reset.

Routes (6):

| Route | Map | Beats | Notes |
|---|---|---|---|
| fire_escape_riverside | L_Josh_Riverside | ch. 9b | Teaches the grip meter, no enemies |
| scaffold_campus | L_Josh_Campus | ch. 13c | Poles and planks around the guard room |
| train_outside | L_Josh_Riverside | J11B.5 | Outside the moving L-train car |
| girder_severed_line | L_Josh_Riverside | J11B.6 | **Under fire** — balance, no handrail |
| sewer_pipe | L_Josh_Sewers | ch. 14 | Shimmy over the flooded stretch |
| rooftop_downtown | L_Josh_Riverside | ch. 13c | Fast way across Downtown when streets are patrolled |

The director creates the run on a `traversal:` beat (`josh_runtime`
`_start_beat`), checklist triggers advance it, and `D.climb()` does
the same from the console. `D.traversal_status()` reports it.

**Laptop steps:** a climbable-surface tag + mantling animation set for
`BP_ThirdPersonCharacter`, a ledge-grab Animation Montage, a balance
walk (girder) animation, a slide animation, and ledge/grab volumes on
the greybox props (`FireEscape`, `Scaffold`, `GirderWalk`,
`StationPlatform`). Until those exist the routes play as checklist
walks in PIE and the director says so.

## 4. Set-piece framework — scripted destruction, chase cameras, slow motion

`setpieces.py`: a `SetPiece` is a timed event list
(destruction / camera / slowmo / shake / light / sound / dialogue),
played in order while the beat's hold runs. Slow motion is a director
time scale (factor 0.05–0.9, a few seconds), not a player power. Chase
cameras run on `CAMERA_RAILS` (4 rails, all inside
`L_Josh_Riverside`).

Pieces (4): `severed_line` (J11B.7, 9 events), `chicago_raid`
(J08.1), `robbery_ambush` (J08.7), `convoy_ram` (J10.2).

### The Severed Line — ch. 11b (7 beats)

Was 4 beats (The Elevated / The Track Dissolves / Jump Cars / Leap to
the Station). Now 7 — the train, the track dissolving, jumping cars,
the leap, plus:

| Beat | What happens | Mechanic |
|---|---|---|
| J11B.5 Climb Outside | Climb the outside of the car | traversal, route `train_outside` |
| J11B.6 Girder Walk | The L-train girder, under fire | traversal, route `girder_severed_line` |
| J11B.7 Station Collapse | The station erases behind you | setpiece, hold (4 s) |

The set piece plays the paper-tear wave reaching the station: track
tears, chase camera on the rail, platform shreds (40 pieces, the
`RIPPLE_LOOK` count), slow motion 0.25 as the roof goes, the roof
collapses, the line dissolves behind the station, lights drop. New
sequence `LS_Severed_Line` (360 frames, 4 shots: train / tear /
girder / collapse). New props: `GirderWalk`, `StationPlatform`.

## 5. Packaging prep — PIE directors → packaged GameMode

`packaging.py` is the port plan as data, and `Docs/game-systems.md`
§14 carries the same plan in prose. The directors today are
editor-only (Slate tick callbacks, editor subsystem, Output Log).
The plan:

1. Freeze the data contracts (beat tables, FULL_LADDER, SAVE_VERSION 2).
2. Port the save → `BP_ECHO_SaveGame` (USaveGame, same fields, tolerant load).
3. Build `BP_ECHO_Director` (one actor, Tick-driven, one chapter at a time, intro first).
4. Replace the Slate tick with Tick + trigger volumes (no editor subsystem calls).
5. Replace console commands with Enhanced Input + UMG (`BP_ECHO_PlayerController`).
6. Build the HUD + dialogue + puzzle widgets (headache stays a vignette, never a bar; J19.2 stays recorded-only).
7. Port the ripple (Director functions + ripple material, no editor group swap).
8. Port set pieces, convoy, traversal (needs the blocked assets).
9. Port the cinematics (Level Sequence Player on the Director; MRQ stays editor-only).
10. Wire the vehicle assets (once meshes exist).
11. Package Win64 (Development first).
12. Packaged smoke test: P01 → B12, then one Josh chapter, compared against the validator.

21 runtime modules have port entries, 9 data modules port as
DataTables / DataAssets, 12 Blueprints are listed (GameMode,
Director, PlayerController, SaveGame, 3 widgets, TimeTravel
component, 4 vehicles). **Blocked on assets: `vehicles`, `combat`,
`traversal`.** Nothing claims done — every step is planned or blocked
until the laptop pass does it and a packaged smoke test passes.
`editor_tools.py` does NOT port (it stays the editor checklist tool)
and `echo_validate.py` does NOT port (it keeps running offline as the
arbiter).

## 6. What changed, file by file

- **New:** `traversal.py` (6 routes, TraversalRun, validate), `setpieces.py`
  (4 pieces, 4 camera rails, ConvoyChase, validate), `packaging.py`
  (21 port entries, 12 steps, 12 blueprints, validate),
  `Docs/setpieces-plan.md` (this file).
- **Beats:** `josh_beats.py` 61 → 75 beats, 84 → 102 triggers (ch. 8: 3→9,
  ch. 10: 3→8, ch. 11b: 4→7). New dialogue J08.5, J10.8. New marks:
  KhanFlat, Ambulance, Gates, FireEscape, GirderStart, StationPlatform,
  Scaffold, SewerPipe.
- **Levels:** `josh_levels.py` +7 props (ChicagoFlatInterior, Ambulance,
  RamCar, GirderWalk, StationPlatform, FireEscape, Scaffold,
  SewerPipeClimb), +3 NPCs (YoungCapone, SquadMedic, ConvoyDriver),
  +6 lights (ChicagoFlatLamp, HousePorchLamp, ConvoyHeadlights,
  HelicopterSpot, TrainSparks, GirderWorkLamp). Mock josh: 410 → 481 actors.
- **Runtime:** `josh_runtime.py` — TraversalRun / ConvoyChase / SetPiece
  state on the director, `D.climb()` / `D.ram()` / `D.pit()` / `D.defib()` /
  `D.heli()` / `D.traversal_status()` / `D.convoy_status()` /
  `D.setpiece_status()`, flash + fixed-point messages on J08.4 / J08.8.
- **Systems:** `combat.py` +1 shooter (`rivers`, for the ambush only);
  `patrols.py` +3 (`squad_chicago`, `squad_robbery`, `convoy_escort`);
  `lighting.py` +10 BEAT_LIGHTS entries; `cinematics.py` +2 sequences
  (`LS_Josh_Convoy` 480f, `LS_Severed_Line` 360f); `editor_tools.py`
  checklist 16 → 17 steps (packaging prep).
- **Validator:** `echo_validate.py` +3 sections (traversal, setpieces,
  packaging), josh count 61 → 75, cinematics +2 sequences, checklist 17.

## 7. NOT decided here

T1_LOOK stays "night". Design-doc Q1–Q10 still open for Hunter.
Miami High name, save-Ava/Isabella branching — untouched. No new
targets invented: ch. 8 / 10 / 11b are the script's and the design
doc's own chapters, expanded, not new ones.
