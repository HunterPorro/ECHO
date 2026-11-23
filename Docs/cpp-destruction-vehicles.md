# Code sprint 18: Chaos destruction + convoy vehicles + the four tool sounds (ECHO-CODE-18, Nov 22, 2026)

**NOT compiled.** No Unreal toolchain on this VM — nothing here has been
through UBT/UHT. The 12 lines to check first are in §6; the laptop steps
are in §7.

This sprint closes the three items the earlier sprints left open as
laptop steps: the Chaos destruction geometry behind the set-piece
destruction events, the BP_Convoy / BP_RamCar / helicopter actors
behind the convoy chase, and the four tool sound events in the
Python audio data (which sprint 15 noted had no `SFX_EVENTS`
entries). All three are code-only: no `.uasset` is created here —
the C++ holds the data and drives what the engine already has, and
names the assets Hunter must create or assign on his laptop.

## 1. Chaos destruction — `UEchoDestruction`

The set-piece director owns it (`CreateDefaultSubobject`, like the
convoy chase and the state machines), so it exists before any
level's `BeginPlay` runs. `FireEvent`'s destruction branch calls
`ApplyDestruction(PieceId, Label, Detail)` and still broadcasts
`OnSetPieceEvent` for every event, so a level that already acts on
the hook keeps working.

How one event finds its geometry (in order):

1. **The per-label map** — `DestructionCollections`, a
   designer-assigned `TMap<FName, TObjectPtr<UGeometryCollectionComponent>>`
   from the event's LABEL to its collection (e.g. "the platform
   shreds" -> the StationPlatform collection). Assigned on the
   set-piece director in the editor.
2. **The tag fallback** — every actor tagged
   `Destruction_<PieceId>` (e.g. `Destruction_severed_line`) has
   its geometry collections fractured. The level tags the
   destructible props; no per-event setup needed.
3. **Neither** — the Python fallback (`setpieces.py` LAPTOP STEPS:
   "the destruction needs Chaos destruction geometry (or the
   paper-tear ripple material on the props)"):
   `OnDestructionFallback` broadcasts with the piece, label, and
   detail, and the level applies the paper-tear ripple material
   to the prop (or hides it). Nothing is destroyed by code in
   that case, and the piece still plays — the destruction is a
   hook, not a gate.

`FractureCollection` breaks one collection: `SetSimulatePhysics(true)`
so the pieces fall, then `CrumbleActiveClusters()` so the clusters
break apart. A collection already fractured is remembered in
`FracturedCollections` and is not re-fractured — a piece replayed,
or two labels naming the same prop, does not break it twice.
`ApplyDestruction` returns how many collections were fractured
(0 = the fallback broadcast fired instead) and broadcasts
`OnDestructionFractured` with the count when it is more than 0.

The 9 destruction events in the Python directors, and what each
one wants:

| Piece | Label | What breaks |
|---|---|---|
| severed_line | the tear reaches the station | track tears ahead of the platform, paper-tear ripple |
| severed_line | the platform shreds | StationPlatform prop shreds into 40 pieces (RIPPLE_LOOK) |
| severed_line | the roof collapses | station roof folds, dust, no fire |
| severed_line | the line is gone | ElevatedTrack behind the station dissolves |
| chicago_raid | the door comes down | ChicagoFlatWall door panel breaks, dust |
| convoy_ram | the escort flips | RamCar flips, slow motion, convoy keeps moving |
| lab_portal | paper tears around the ring | the air tears like paper around the ring (RIPPLE_LOOK) |
| bridge_van | the doors open | snow falls off the van doors as they slide open |
| campus_siege | the door comes down | lab door panel breaks, glass, dust |

Three of the nine are NOT collections, and the doc says so on the
header itself so a designer does not assign one by mistake:
- **"the escort flips"** — the flip itself is the chase's `Pit()`
  (see §2); a collection here would shatter the car instead, so
  leave it unassigned unless the level wants both.
- **"paper tears around the ring"** — the air tears, RIPPLE_LOOK:
  a material, not a collection. Leave unassigned and let the
  fallback broadcast carry it.
- **"the doors open"** — the van doors slide, they do not break.
  Leave unassigned.

What the designer must build (on the set-piece director Blueprint
child, field `Destruction` -> `DestructionCollections`, or by
tagging the props `Destruction_<PieceId>` in the level):
- **One `UGeometryCollection` asset per destructible prop**
  (StationPlatform — 40 pieces; the station roof; the
  ElevatedTrack; the Chicago flat door panel; the lab door
  panel), placed in the level as a GeometryCollectionActor /
  component. Until one exists, its event fires the fallback
  broadcast and the piece still plays.

## 2. The convoy vehicles — `AEchoConvoyCar` + `AEchoHelicopter`

The chase state machine (`UEchoConvoyChase`, code sprint 10) has
driven the route, the speed, the rams, the PITs, and Rivers'
vision as pure numbers. These are the actors it drives, when the
level assigns them through `UEchoConvoyChase::SetVehicles` (any
of the three may be null — the chase drives only the ones it has,
and works exactly as before with none assigned, a walk objective
in PIE).

### The cars — `AEchoConvoyCar`

One class for both cars: the ambulance (BP_Convoy, the lead
vehicle) and the German escort car (BP_RamCar, the car that rams
the ambulance at J10.2 and flips on the PIT at J10.4).

- `MeshAsset` (`UStaticMesh*`, null until assigned) is set on the
  `Mesh` component in `BeginPlay`. With no mesh the car still
  drives, invisibly, and the log says so once.
- `Advance()` moves the lead car to the next waypoint and drives
  it at the chase speed — the car rolls continuously from the
  last waypoint at the chase speed (1500 cm/s down to the 600
  floor), and the next `Advance()` re-syncs it to the next
  waypoint. Reaching the gates stops it. (The chase is driven by
  discrete calls, so a level that stalls between calls leaves
  the car rolling — that is the level's business, not a bug.)
- `Ram()` drops the car's own speed 300 (the chase's number —
  the chase's `Ram()` already dropped the chase speed by the
  same 300) and broadcasts `OnRamHit` for the slow-mo shot.
- `Pit()` flips the car: the mesh rolls 180 degrees around its
  forward axis, the car stops driving for good, and `OnPitted`
  broadcasts — while the convoy keeps moving. A car already
  flipped does not flip twice.

### The helicopter — `AEchoHelicopter`

- `MeshAsset` (the body, skids, tail) and `RotorMeshAsset` (the
  main rotor blades), both null until assigned. With no body mesh
  the helicopter still flies, invisibly; with no rotor mesh it
  still flies, the rotor just does not show. The log says so once
  for each.
- `RotorMesh` is spun in `Tick` around the vertical axis (yaw) at
  `RotorSpeed` — 1440 deg/s by default (4 rev/s, a fast idle; a
  design value, the Python directors give no number).
- `Heli()` flies it 500 cm ahead of the convoy along the road and
  300 cm up (design values, the Python directors give no offset)
  and hovers it there; `MoveTo` flies to a point at the convoy
  speed and broadcasts `OnArrived` within 10 cm (the helicopter
  never orbits the point). The rotor starts with the flight when
  it is not already spinning.

What the designer must build (on the BP_Convoy / BP_RamCar /
helicopter Blueprint children, fields `MeshAsset` /
`RotorMeshAsset`):
- **BP_Convoy** — the ambulance mesh (the chase's lead vehicle,
  ch. 10, Rivers in the back).
- **BP_RamCar** — the German escort car mesh (the car that rams
  the ambulance and flips on the PIT).
- **The helicopter mesh + rotor mesh** (the body, skids, tail,
  and the main rotor blades).

## 3. The four tool sounds — `S_FlareIgnition` / `S_FlareBurnLoop` / `S_SmokePop` / `S_SmokeHiss`

Sprint 15 noted `audio.py` had no `SFX_EVENTS` entries for flare
or smoke (the closest were the `fire_crackle` bed and the
`gas_hiss` event). They exist now, in the same shape as every
other entry (`bus` / `priority` / `source` / `note`):

| Event | Bus | Priority | Note |
|---|---|---|---|
| S_FlareIgnition | sfx | 2 | a road flare struck — the flare gun, Trial 1 / the hub streets |
| S_FlareBurnLoop | sfx | 3 | looping, 30 s, attached to the flare light |
| S_SmokePop | sfx | 2 | a smoke canister popping — the 800 cm cloud |
| S_SmokeHiss | sfx | 3 | looping, 20 s, attached to the cloud emitter |

The counts move with them: **41 music cues, 77 SFX events, 14
ambience beds, 5 ducking contexts** (73 events before this
sprint). `Kit/tools/gen_audio_data.py` regenerates the table
(the assert is 77 now), `EchoAudioData` holds all 77, and the
pins that quoted 73 move too: `echo_validate.py` (the SFX count
check and the AU4-05 QA pin) and `Docs/qa-playtest.md` AU4-05 /
AU5-05 (41 cues / 77 SFX / 34 files). The older design docs
(`Docs/audio-menus-accessibility.md`, `Docs/game-systems.md`,
`Docs/gameplay-deep-7.md`, `Docs/qa-audit-15.md`,
`Docs/GROK-HANDOFF.md`) still quote 73 — they are historical
counts as of their writing, not live pins, and were left alone.
The `.ogg` files themselves are still a laptop step (no file
sourced yet — the notes say "to-pull", the `footstep_leaves`
precedent — so no `SOUND_CATALOGUE` entry was invented).

The wiring is end to end. The audio director gains two methods:

- `PlaySfxLoopAttached(EventId, AttachTo)` — plays a looping
  event attached to a component (the tool burn / hiss loops),
  at the settings' SFX volume times master, and returns the
  `UAudioComponent*` (null when the id is unknown, no sound is
  assigned, or there is no world). The loop stops when the
  component it is attached to is destroyed
  (`bStopWhenAttachedToDestroyed`) — and the caller also stops
  it explicitly when the visual expires, the same way the tool
  effects stop their loops in `Tick`. The sound must be a
  looping asset; a one-shot here would play once and go quiet.
- `HasSfxSound(EventId)` — true when a sound is assigned for
  the event in `SfxSounds`. Callers that have their own
  fallback sound check this first, so a director that exists
  but has no sound for the event does not swallow the caller's
  fallback.

`UEchoToolEffects` now finds the audio director (the same shape
as `AEchoSetPieceDirector::FindAudioDirector`) and plays each
tool sound through it when it has a sound for the event — at the
settings' SFX volume, which the sprint-15 slots did not apply —
and falls back to its four `USoundBase` slots when the level
runs the template game mode (no audio director) or the director
has no sound for the event. A tool with no sound anywhere still
does its fiction, silently, and the log says so once per use.
The slots are now the fallback, not the only path — their
comments say so.

## 4. What changed in the docs

- `Docs/cpp-module.md`: ECHO-CODE-18, and the ECHO-CODE-17 line
  no longer says 73 SFX events (77 now), and the ECHO-CODE-15
  line no longer says `audio.py` has no matching `SFX_EVENTS`
  entries.
- `Docs/cpp-cinematics.md`: Chaos destruction geometry and
  BP_Convoy / BP_RamCar / the helicopter mesh are no longer
  laptop steps — the hook and the actors are C++; the geometry
  collections, the meshes, and the rotor Niagara are.
- `Docs/cpp-sequences-audio.md`: 73 -> 77 in the table
  description, the laptop step, and the validator section.
- `Docs/cpp-polish-sprint15.md` §5: the four tool sound assets
  and their `audio.py` entries are no longer open — the entries
  and the wiring are this sprint; the `.ogg` files are the
  remaining step.
- `Docs/cpp-mrq-montage-niagara.md`: the four tool sound assets
  and their entries are no longer open (same note).
- Build guide + Grok handoff + `echo_validate` pins moved
  98 -> 99 / sprint 17 -> sprint 18.

## 5. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`) — designer/laptop step.
- **The geometry-collection assets** — one per destructible prop
  (StationPlatform 40 pieces, the station roof, the
  ElevatedTrack, the Chicago flat door panel, the lab door
  panel); the hook fractures what the designer assigns.
- **The paper-tear ripple material** — the C++ hook is code
  sprint 20 (`UEchoPaperTearRipple`, see
  `Docs/cpp-mix-ripple-rotor.md`); the M_RippleTear material
  (scalar `RippleProgress`) is the remaining laptop step.
- **BP_Convoy / BP_RamCar meshes and the helicopter mesh +
  rotor mesh** — the actors drive what the designer assigns.
- **The rotor Niagara** — the C++ hook is code sprint 20
  (`AEchoHelicopter::RotorNiagaraSystem`, see
  `Docs/cpp-mix-ripple-rotor.md`); the NS_RotorWash system
  (float parameter `RotorSpeed`) is the remaining laptop step.
  The `helicopter_rotor` SFX event plays through the audio
  director.
- **The four tool `.ogg` files** — the events and the wiring are
  this sprint; no file sourced yet, to-pull.
- **M_SightOutline** (the post-process outline material) and
  **P_Smoke** (the Cascade smoke particle system) — the two
  assets sprint 14 named.
- **NS_Smoke** (the Niagara smoke system), **M_EnemyFall** (the
  fall montage), and the 29 **MRQ_\<SequenceId\>_1080p_Draft**
  preset assets — the assets sprint 16 named.
- **The 4 LevelSequence assets** (LS_Prologue_Unveiling,
  LS_Trial1_Shift, LS_Trial1_Flythrough, LS_Ripple_Demo) — the
  assets sprint 17 named.
- **The per-id sound assets** — a `USoundBase` per music cue (41),
  per SFX event (77 now), and per ambience state (14), assigned
  in the `MusicCueSounds` / `SfxSounds` / `AmbienceSounds` maps
  on the game mode's audio director.
- **The SoundMix asset** for the rest of the mix — ducking is
  applied to the audio director's own music component and
  broadcast for the mix; the SoundMix that ducks the rest is a
  laptop step.

## 6. Lines to check first on compile

1. `EchoDestruction.cpp` — `#include "GeometryCollection/GeometryCollectionComponent.h"`
   (the include path for `UGeometryCollectionComponent` in 5.8 —
   confirm it is `GeometryCollection/...`, not
   `GeometryCollectionEngine/...`).
2. `EchoDestruction.cpp` — `Collection->CrumbleActiveClusters()`
   (confirm the method exists on `UGeometryCollectionComponent`
   in 5.8 and that it breaks the active clusters without a
   strain argument).
3. `EchoDestruction.cpp` — `Collection->SetSimulatePhysics(true)`
   on a geometry collection component (confirm it starts the
   Chaos simulation for the collection).
4. `EchoDestruction.cpp` — `Actor->GetComponents<UGeometryCollectionComponent>(Collections)`
   (the templated `GetComponents` on `AActor` — same shape as
   the light-component lookup in the audio director, flagged
   there too).
5. `EchoDestruction.cpp` — `GetWorld()` on a UObject whose outer
   is an actor (the destruction hook's world comes from the
   director's outer chain — same shape as sprint 12's level
   loader, flagged there too).
6. `EchoDestruction.h` — `TMap<FName, TObjectPtr<UGeometryCollectionComponent>>`
   `DestructionCollections` with only a forward declaration of
   `UGeometryCollectionComponent` in the header (same shape as
   the forward-declared `TObjectPtr` members elsewhere —
   confirm UHT accepts it).
7. `EchoConvoyVehicles.cpp` — `Mesh->SetRelativeRotation(FRotator(0.0f, 0.0f, 180.0f))`
   (confirm the roll lays the car on its side, not upside-down
   through the road — the sign and axis are the guess).
8. `EchoConvoyVehicles.cpp` — `RotorMesh->AddLocalRotation(FRotator(0.0f, RotorSpeed * DeltaTime, 0.0f))`
   (confirm yaw is the vertical axis for the rotor spin).
9. `EchoConvoyVehicles.h` — `CreateDefaultSubobject<USceneComponent>(TEXT("Root"))`
   as the root component (confirm a plain scene component is a
   valid root for an actor with mesh components attached).
10. `EchoSetPieceDirector.cpp` — `CreateDefaultSubobject<UEchoDestruction>(TEXT("Destruction"))`
    for a plain `UObject` subobject of an actor (same shape as
    sprint 12's level loader and sprint 14's tool effects —
    flagged there too).
11. `EchoAudioDirector.cpp` — `UGameplayStatics::SpawnSoundAttached(Sound, AttachTo, NAME_None, FVector::ZeroVector, EAttachLocation::KeepRelativeOffset, true, GetSfxVolumeFactor())`
    (confirm the volume multiplier is the 7th argument, after
    `bStopWhenAttachedToDestroyed`).
12. `EchoToolEffects.cpp` — the C++17 if-with-initializer
    `if (UEchoAudioDirector* Audio = FindAudioDirector(); Audio && Audio->HasSfxSound(...))`
    (same shape as sprint 17's `CreateLevelSequencePlayer` call
    site — confirm the module compiles as C++17 or later in 5.8).

## 7. Still needs the laptop

- Compile the `ECHOEditor` target in UE 5.8 and fix whatever
  UBT/UHT reports, starting with the 12 lines above. Enable the
  Geometry Collection plugin if the editor reports the
  `GeometryCollectionEngine` module missing.
- PIE the destruction: assign a collection for "the platform
  shreds" and run `severed_line` — the platform should shred
  into its pieces at 2.0 s, `OnDestructionFractured` should fire
  with 1, and the piece should still play. Remove the collection
  and confirm the fallback broadcast fires and the piece still
  plays. Tag an actor `Destruction_severed_line` and confirm
  the tag path fractures it. Replay the piece and confirm the
  same collection does not re-fracture.
- PIE the vehicles: place BP_Convoy / BP_RamCar / the helicopter,
  call `ConvoyChase->SetVehicles(...)`, then `Advance` — the
  lead car should move to the next waypoint and roll at the
  chase speed; `Ram` — the ram car's speed should drop 300;
  `Pit` — the ram car should flip and stop while the convoy
  keeps moving; `Heli` — the helicopter should fly 500 cm
  ahead and 300 cm up and hover, rotor spinning. With no
  vehicles assigned, the chase should still advance / ram / PIT
  / heli exactly as before.
- PIE the tool sounds: assign the four sounds on the audio
  director's `SfxSounds` map and fire a flare — the ignition
  should play through the director at the settings' SFX volume
  and the burn loop should stop when the light goes out. Remove
  the director's sound and confirm the ToolEffects slot plays
  instead. Assign neither and confirm the flare still burns,
  silently, with the log line.
- Build the geometry-collection assets (StationPlatform 40
  pieces, the station roof, the ElevatedTrack, the Chicago flat
  door panel, the lab door panel), the BP_Convoy / BP_RamCar /
  helicopter meshes, the rotor Niagara, and the four tool `.ogg`
  files; assign the per-id sounds (41 cues, 77 events, 14 beds).
- Push all 99 local commits from his laptop (the Nov 22 487 MB
  bundle covers only through `831bb2b` — a fresh bundle is due,
  on his go).
- Play the QA cases in PIE (all NOT RUN). Import the 108 sourced
  assets and create the 108 Material Instances; run the 12
  Blender scripts and import the FBX props; MetaHumans, Echo car
  mesh, weapon meshes, NPC Blueprints, VO recording. Everything
  in "Still needs the laptop" from §101 still stands.

## 8. Validator

`cpp_validate.py` gains `validate_destruction_vehicles_classes()`:
the destruction hook (the per-label map, the tag fallback, the
fracture call, the two delegates, the director ownership, the
`FireEvent` branch, the 9-event test hook against the Python
directors), the vehicle actors (the mesh slots, the drive / flip
/ fly entry points, the chase wiring), the four tool sound events
(the `audio.py` shape, the regenerated 77-event table, the
generator assert, the audio director's loop-attached play +
`HasSfxSound`, the tool effects' director-first wiring with the
slot fallback), the Build.cs module (`GeometryCollectionEngine`),
the doc, and the closed-ticket check (no leftover sprint-18
ticket marker in Source or the new doc).
