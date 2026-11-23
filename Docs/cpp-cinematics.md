# Cinematics + set pieces in C++ (code sprint 10, ECHO-CODE-10)

Cinematics and set pieces are now real C++ directors, not just
Python data. The Python directors stay the source of truth for the
data — `Kit/tools/gen_cinematic_data.py` mirrors them into the
generated tables, and the two directors read those tables. All of
it is written and validator-checked, NOT compiled — there is no
Unreal toolchain on this VM.

## Data (generated, do not hand-edit)

- `Source/ECHO/Public/EchoCinematicData.h` / `Private/EchoCinematicData.cpp`
  — 29 sequences with 121 shots (`cinematics.py` SEQUENCES +
  CINE_META), plus the 4 referenced sequences (`cinematics.py`
  EXISTING) that other modules build as LevelSequence assets.
  A shot is a label, a frame range, camera start/end, look-target
  start/end, focal length (14-200 mm), f-stop (1.2-16), move
  (static / dolly / crane / arc / handheld), focus actor (a tag,
  or NAME_None), and a lighting cue. Every sequence plays at
  24 fps (`EchoCinematicFPS`); a shot lasts
  (EndFrame - StartFrame) / 24 seconds.
- `Source/ECHO/Public/EchoSetPieceData.h` / `Private/EchoSetPieceData.cpp`
  — 16 pieces with 97 events (`setpieces.py` PIECES), 16 camera rails
  (CAMERA_RAILS), and the convoy chase constants
  (route west to east, x 0 to x 1500; speed 1500 cm/s, never below
  600; 5 defib beats). An event is a time in seconds, a label, a
  kind (destruction / camera / slowmo / shake / light / sound /
  dialogue), and its detail — plus parsed numbers for slowmo
  (factor, seconds), light (multiplier), and shake (strength).

## AEchoCinematicDirector (`EchoCinematicDirector.h/.cpp`)

Plays one sequence at a time.

- `PlaySequence(SequenceId)` — false for an unknown id. One of
  the 4 referenced sequences (`cinematics.py` EXISTING) routes to
  `PlayReferencedSequence` and plays as a LevelSequence asset
  through a `ULevelSequencePlayer` (code sprint 17, see
  `Docs/cpp-sequences-audio.md`); the asset is assigned per id in
  `ReferencedSequenceAssets`, and with no asset assigned the call
  logs and returns false. A sequence already playing is stopped
  first, then the new one starts.
- While a sequence plays, the director drives a spawned
  `ACineCameraActor` along the shots (linear for static shots,
  smoothstep easing for dolly / crane / arc; handheld adds a
  small sine wobble — 3 cm at ~7 Hz, a design value, since the
  Python directors carry no handheld amplitude), takes the view
  target, and ignores player movement + look input. The focus
  actor is resolved by tag; when no actor with that tag is in
  the level, the shot plays on its camera move alone (a warning
  in the log, never a stall).
- `SkipSequence()` restores the saved view target and the input
  and fires `OnCinematicSkipped` — a skip returns control to the
  player cleanly, through the same restore path as a natural
  finish (`OnCinematicFinished`). `StopSequence()` restores
  without firing anything (used when a new sequence starts).
- `OnCinematicShotChanged` fires on every shot change (including
  the first shot); `OnCinematicSubtitle` fires with the narration
  subtitle beat and the focus actor — the HUD looks the caption
  up in `accessibility.NARRATION`. The director never prints
  captions itself. The spec's MusicCue is played through the game
  mode's audio director (`UEchoAudioDirector`, code sprint 17 —
  the sound per cue id is assigned on the laptop), and the shot's
  lighting cue rides the shot change for the lighting rig (the
  shot lighting cue itself is still a broadcast — the set-piece
  light events are the ones wired through the audio director).

## AEchoSetPieceDirector (`EchoSetPieceDirector.h/.cpp`)

Runs one set piece at a time.

- `PlayPiece(PieceId)` / `TriggerForBeat(BeatId)` — the latter
  mirrors `piece_for_beat`: it plays the piece staged for a
  beat, and returns false when no piece is staged for it.
- Tick fires the staged events in time order. Camera events
  start a rail dolly: a spawned `ACineCameraActor` moves along
  the rail until the next event (or the piece end — the Python
  data carries no per-event duration, so the window is the gap
  to the next staged event), looking along the direction of
  travel. The piece ends when all events have fired, plus a
  2 s tail (a design value — the Python directors carry no tail;
  the last event's dust and dialogue need a beat to land).
  Unlike a cinematic, a set piece does NOT disable player input
  — the player is still in the world (the convoy is a walk
  objective in PIE until BP_Convoy exists).
- Slowmo events set the global time dilation for their seconds
  and restore it (1.0) when the time is up. The restore timer
  counts on real time (`GetRealTimeSeconds`), not the dilated
  Tick delta — a 2 s slowmo at 0.25 ends after 2 real seconds,
  not 8. Slow motion is a director time scale, not a player power.
- Destruction / light / sound / dialogue events broadcast
  `OnSetPieceEvent` for the level to act on; shake events
  broadcast `OnSetPieceShake` with their strength. The director
  never spawns Chaos geometry or plays audio itself — those
  assets do not exist yet (the Python doc's own laptop steps).
- `FailPiece(Reason)` uses the spec's fail field (condition +
  checkpoint reset text) and broadcasts `OnSetPieceFailed`. A
  fail never kills the player: the piece resets to its
  checkpoint beat and can be run again. The four original pieces
  (severed_line, chicago_raid, robbery_ambush, convoy_ram)
  predate the fail field — for them a fail logs the reason and
  stops the piece instead, since there is no checkpoint reset
  to run.
- Fail-safe throughout: an event whose rail is unknown, a
  camera actor that cannot spawn, or an unknown event kind logs
  a warning and the piece continues with the rest — never a crash.

## UEchoConvoyChase (in `EchoSetPieceDirector.h/.cpp`)

The ch. 10 Code Red Convoy chase, owned by the set-piece
director, mirroring `setpieces.py` ConvoyChase exactly: route
west to east (x 0, the wheel, to x 1500, the gates), phases
approach / ram / pit / heli / defib / gates, speed 1500 cm/s
(~54 km/h) dropping 300 per ram and never below 600, 5 defib
beats clearing Rivers' vision from 0.2 to 1.0. Level / quest
code drives it with `Advance()` / `Ram()` / `Pit()` /
`Defib()` / `Heli()`; `Status()` is the one-line mirror of the
Python's `status()`. No vehicle asset is needed to drive it.

## Wiring

- The game mode is the entry point level code calls:
  `PlayCinematic(SequenceId)` / `SkipCinematic()` /
  `PlaySetPiece(PieceId)` / `PlaySetPieceForBeat(BeatId)` find
  the placed director in the world and call it. False + a log
  line when no director is placed.
- The encounter director's spider / elevator encounters
  (sprint 2 left them as set-piece logic in the directors) now
  hand themselves to the placed set-piece director: a level can
  pin a piece on the encounter's `SetPieceId`, otherwise the
  director plays the piece staged for the encounter's
  checkpoint beat. No piece staged for the beat means the
  encounter runs as a data-only set piece and still completes
  through `MarkBeatComplete`.

## What is NOT in C++ yet

- The 4 LevelSequence *assets* for the referenced sequences (the
  player path is C++ since code sprint 17 — see
  `Docs/cpp-sequences-audio.md`; creating the assets is a laptop
  step), the 29 MRQ preset *assets* (the spec table and the
  apply step are C++ since code sprint 16 — see
  `Docs/cpp-mrq-montage-niagara.md`; creating the preset assets
  is a laptop step), the per-id sound assets for the music cues /
  SFX events / ambience beds (the audio director is C++ since
  code sprint 17 — see `Docs/cpp-sequences-audio.md`; assigning
  the sounds is a laptop step), Chaos destruction geometry (the
  hook is C++ since code sprint 18 — `UEchoDestruction`, see
  `Docs/cpp-destruction-vehicles.md`; the geometry-collection
  assets and the paper-tear ripple material are laptop steps),
  BP_Convoy / BP_RamCar and the helicopter mesh + rotor Niagara
  (the actors are C++ since code sprint 18, same doc; the meshes
  and the rotor Niagara are laptop steps),
  menus / UMG (including a skip prompt during cinematics), the
  Timeline Sight visual effect, flare / smoke visuals, and level
  loading for anchor maps (now in C++ — `UEchoLevelLoader`,
  code sprint 12, see `Docs/cpp-levels-statemachines.md`). The
  four state machines (PortalSurge, BreachRun, TermiteWatch,
  LockHold) are also C++ now (code sprint 12, same doc) — their
  pieces play through the timed event path AND the interactive
  state machine.

## First steps for Hunter to use this (on his laptop)

1. Compile the `ECHOEditor` target in UE 5.8 and fix whatever
   UBT/UHT reports, starting with the 12 lines below.
2. Place one `AEchoCinematicDirector` and one
   `AEchoSetPieceDirector` in a level (they need no setup —
   they read the generated tables).
3. Call `PlayCinematic("LS_Intro_Funeral")` from the game mode
   (or a level Blueprint): the camera cranes over the rainy
   funeral for 15 s, then hands the view back. Press skip
   mid-sequence (call `SkipCinematic()`) and confirm the view
   and input come back immediately.
4. Call `PlaySetPiece("severed_line")`: the station shreds on
   its timed events, the camera dollies the rail, slow motion
   fires at 3 s and restores, and the piece finishes ~2 s after
   the last event. Call `FailPiece()` mid-piece and confirm the
   fail delegate carries the checkpoint reset text.
5. Drive the convoy: `Advance()` moves the chase down the road,
   `Ram()` drops the speed 300, `Defib()` five times clears
   Rivers' vision to 1.0, and `Advance()` past the last waypoint
   ends at the gates.
6. Sanity check anytime without Unreal:
   `python3 Content/Python/echo_kit/cpp_validate.py` and
   `python3 Kit/tools/gen_cinematic_data.py` (re-run the
   generator after any cinematic / set-piece director change).

## Lines to check first

1. `EchoCinematicDirector.cpp` — `Controller->SetViewTarget(CinematicCamera)` with one argument (no transition params) in 5.8.
2. `EchoCinematicDirector.cpp` — `Controller->GetViewTarget()` return type (`AActor*`) and null when no view target is set.
3. `EchoCinematicDirector.cpp` — `SetIgnoreMoveInput(true)` / `SetIgnoreLookInput(true)` on `APlayerController` (the Enhanced Input bindings must respect them — confirm in PIE).
4. `EchoCinematicDirector.cpp` — `FRotationMatrix::MakeFromX(ToTarget.GetSafeNormal()).Rotator()` for the look-at rotation.
5. `EchoCinematicDirector.cpp` — `FMath::Lerp` on two `FVector`s (may need explicit `FMath::Lerp<FVector>`).
6. `EchoCinematicDirector.cpp` — `World->SpawnActor<ACineCameraActor>(ACineCameraActor::StaticClass(), Location, Rotation)` (the class-arg overload).
7. `EchoCinematicDirector.h` — `DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCinematicShotChanged, FName, SequenceId, FName, ShotLabel)` with two FName params (same shape as sprint 5's two-param delegates, unproven here).
8. `EchoSetPieceDirector.cpp` — `UGameplayStatics::SetGlobalTimeDilation(GetWorld(), Factor)` signature in 5.8.
9. `EchoSetPieceDirector.cpp` — `GetWorld()->GetRealTimeSeconds()` on `UWorld` (the slowmo timer's real-time clock).
10. `EchoSetPieceDirector.cpp` — `CurrentSpec.Events.Last()` on an empty `TArray` (guarded by the `Num() > 0` check — confirm the ternary compiles).
11. `EchoSetPieceDirector.h` — `CreateDefaultSubobject<UEchoConvoyChase>(TEXT("ConvoyChase"))` for a plain `UObject` subobject of an actor (same shape as the game mode's fail-state listener component, but a UObject, not a component).
12. `EchoSetPieceDirector.cpp` — `FEchoSetPieceData::FindPieceForBeat` returning a pointer into a `TMap` value (`&Pair.Value` — the map is function-local static, so the pointer stays valid; confirm no lifetime surprise).
