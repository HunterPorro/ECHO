# ECHO C++ Module — Code Sprint 1 (Nov 22, 2026)

The first real C++ in the project. Everything before this sprint was
Python directors (data + scripting) driving the stock Third Person
template Blueprint. This module is the start of the code track Hunter
asked for on Nov 22, 2026: "in terms of code not scripting want more
coding."

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact lines
the author is least sure about.

## Files

| File | What it is |
|---|---|
| `Source/ECHO/ECHO.Build.cs` | Module build rules; deps: Core, CoreUObject, Engine, InputCore, EnhancedInput, GameplayTasks, AIModule, UMG |
| `Source/ECHO.Target.cs` | Game target, adds the ECHO module |
| `Source/ECHOEditor.Target.cs` | Editor target, adds the ECHO module |
| `Source/ECHO/Public/ECHO.h` + `Private/ECHO.cpp` | Module declaration + `IMPLEMENT_MODULE(FEchoModule, ECHO)` |
| `Source/ECHO/Public/EchoTimelineTypes.h` + `Private/EchoTimelineTypes.cpp` | Shared types: `ETimelineState` (S0–S5), `FEchoErasedEntry`, `FDialoguePick`, `FEchoChapterEntry`, and `FEchoTimelineData` (state order, chapter map, erased quests, chapter gates) — the C++ mirror of `timeline.py` + `game_state.py` |
| `Source/ECHO/Public/EchoCharacter.h` + `Private/EchoCharacter.cpp` | `AEchoCharacter` — movement, stamina sprint, crouch, mantle detection, Enhanced Input, camera boom, interaction component |
| `Source/ECHO/Public/EchoInteractableInterface.h` + `Private/EchoInteractableInterface.cpp` | `IEchoInteractable` — `GetInteractionPrompt`, `Interact`, `CanInteract` (BlueprintNativeEvent) |
| `Source/ECHO/Public/EchoInteractionComponent.h` + `Private/EchoInteractionComponent.cpp` | `UEchoInteractionComponent` — nearest-interactable scan, focus, prompt, `TryInteract` |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `AEchoGameMode` — session, save slots, chapter/timeline state, playtime |
| `Source/ECHO/Public/EchoSaveGame.h` + `Private/EchoSaveGame.cpp` | `UEchoSaveGame` — save v6 fields (slots, playtime, beats, choices, quests, flags, erased log, headache, NG+, lenses, trials/anchors, scrip) |
| `Source/ECHO/Public/TimeTravelManager.h` + `Private/TimeTravelManager.cpp` | `ATimeTravelManager` — shift validation, ripple recording, headache, `OnTimelineShifted` |
| `Content/Python/echo_kit/cpp_validate.py` | Validator for this module (no Unreal needed) |

## What each class owns

### AEchoCharacter (replaces the template Blueprint for movement)
- Walk 300 / sprint 600 / crouch 150 cm/s; stamina 100, drains 20/s
  sprinting, regens 30/s otherwise. Sprint needs stamina, motion,
  and not crouched. Speed follows crouch state on the next tick.
- Camera boom (400 cm) + follow camera, `bOrientRotationToMovement`.
- Enhanced Input: Move / Look / Sprint / Crouch / Interact / Mantle
  actions are editable properties — the IA assets are made in the
  editor (see "First compile"), and every binding is null-guarded, so
  an unassigned action does nothing instead of crashing.
- `TryMantle()` is now a FULL VAULT (code sprint 6 — see
  `Docs/cpp-movement.md`): `FindMantleTarget()` runs the detection
  (forward trace at chest height, down trace to the ledge top,
  capsule overlap for standing room; max 130 cm), then the
  character is interpolated up and over the ledge in 0.45 s with a
  sine arc, in `MOVE_Flying` so gravity does not fight the move.
  Guards: no vault while sprinting, while already mantling, or
  with movement disabled; the ledge is re-checked mid-vault and a
  failed check cancels cleanly back to `MOVE_Walking`. No
  root-motion montage exists yet — the vault is code-driven.
- Timeline Sight is now in C++ too (code sprint 6 — see
  `Docs/cpp-movement.md`): a hold-breath input that slows movement
  (x0.5) and drains the headache meter (2/s, a design value) while
  held, cutting out at headache 100. The visual highlight is a HUD
  hook (`bIsTimelineSightActive` / `OnTimelineSightChanged`), not a
  finished post-process effect.

### UEchoInteractionComponent
- Sphere-overlaps every 0.15 s, keeps the nearest actor that
  implements `IEchoInteractable` and reports `CanInteract() == true`.
- Broadcasts focus changes for the HUD prompt; `TryInteract()` calls
  `Interact()` and re-scans immediately.

### AEchoGameMode
- `BeginPlay` tries the default slot (`slot_1`); nothing there means
  a fresh game. Never crashes on a bad save.
- Slots: `slot_1`, `slot_2`, `slot_3`, `autosave`, `quick` — the
  quick slot is separate, so a quick-save never overwrites a manual
  slot. A save NEWER than version 6 is refused (logged, fresh game).
- Playtime accrues every tick while a save is loaded.
- `ApplyTimelineState` is called by the time-travel manager only;
  direct calls from elsewhere are a bug.

### UEchoSaveGame (save v6)
- Same fields as `game_state.py`: chapter, timeline state, completed
  beats, choices, quests done, flags, erased log, headache (0–100),
  playtime, dialogue log, NG+ fields, ending lenses, trial/anchor
  progress maps, FAR scrip.
- `BuildSlotLabel()` mirrors the Python slot label (chapter + state
  + playtime). `MarkBeatComplete`, `AddHeadache` (clamped),
  `AddPlaytime` (never goes backwards) mirror the Python methods.
- **No converter exists yet.** A Python JSON save does not load into
  this class and a C++ slot does not load into the Python directors.
  They describe the same campaign with the same field/slot names on
  purpose, so a converter is writable — that is a later sprint.

  **Update (code sprint 4): the converter now exists** — see
  `Docs/cpp-save-converter.md`. `save_convert.py` converts a Python
  save v6 JSON to UE JSON and back (round-trip clean), and
  `UEchoSaveLoader` loads / writes / validates the UE JSON in C++.
  A Python save still does not load into this class directly (the
  loader reads the UE JSON form, not the Python file), and a C++
  slot still does not load into the Python directors directly (the
  converter is the way back). The Python checksum is SHA-256, which
  UE cannot verify — the converter checks it, the loader validates
  structure instead.

### ATimeTravelManager
- `CanShiftTo` validates: known state, forward in the story order,
  beat gate met (B12 before S1, T2B.12 before S1a, T3B.12 before
  S1b, T3B.12 + J07.5 before S2, T4B.7 before S2a, T5B.7 before S3,
  T6B.7 + FAR trust >= 3 before S3a, T7B.7 before S4, J17.4 before
  S5), FAR-trust gate (S3a only), chapter gate met (S1→6b, S1a→6c,
  S1b→7, S2→8, S2a→T5, S3→12, S3a→14, S4→16, S5→17 — S5 is gated
  on ch. 17, the J17.4 portal jump, not the ch. 18 landing).
  `GetShiftBlockReason` says why in words the HUD can show.
  See `Docs/cpp-timetravel.md` (code sprint 7).

## First compile (Hunter's laptop)

1. Pull the repo (this commit is local-only on the VM until the next
   bundle/push — it is NOT in the bundle-70 parts).
2. Open `ECHO.uproject` in Unreal Engine 5.8. It will offer to
   generate the Visual Studio / Rider project — say yes.
3. Build the `ECHOEditor` target (Development Editor). Fix whatever
   UBT/UHT reports, starting with "Lines to check first" below.
4. In the editor, create the Enhanced Input assets the character
   expects (one `Input Mapping Context` + eight `Input Actions`:
   Move (Vector2D), Look (Vector2D), Sprint, Crouch, Interact,
   Mantle, Attack (code sprint 2), Timeline Sight (code sprint 6,
   a hold action)), and assign them on a Blueprint child of
   `AEchoCharacter` (or directly on the class defaults). Suggested
   bindings: Move WASD, Look mouse, Sprint Shift, Crouch C,
   Interact E, Mantle Space — but Space is also Jump; Timeline
   Sight hold Q or hold right mouse — pick what feels right and
   note it.
5. In `Config/DefaultEngine.ini`, switch the default game mode ONLY
   after step 3 compiles and the character moves in PIE:
   `GlobalDefaultGameMode=/Script/ECHO.EchoGameMode` (currently the
   stock `BP_ThirdPersonGameMode`). Do not switch it before the first
   successful compile — the template Blueprint is the fallback until
   then.
6. Run the validator: `python3 Content/Python/echo_kit/cpp_validate.py`
   (no Unreal needed; checks module registration, header/.cpp pairs,
   TODO ticket format, banned patterns).

## Lines to check first

These are the lines the author is least sure will compile as written
in UE 5.8 (no toolchain here to verify). Check them before anything
else if the first build fails:

1. `Source/ECHO.Target.cs` / `Source/ECHOEditor.Target.cs` —
   `BuildSettingsVersion.Latest` and `EngineIncludeOrderVersion.Latest`.
   `Latest` exists for both in 5.8 as far as the author knows; if UBT
   rejects it, pin the concrete version (e.g. `BuildSettingsVersion.V5`).
2. `Source/ECHO/Public/EchoTimelineTypes.h` — `UENUM` values `S1a`,
   `S1b`, `S2a`, `S3a` as enum member names. Legal C++ identifiers;
   UHT should accept them, but confirm no name-mangling surprise.
3. `Source/ECHO/Private/EchoInteractionComponent.cpp` —
   `World->OverlapMultiByObjectType(Overlaps, Location, FQuat::Identity,
   FCollisionObjectQueryParams::AllObjects, Sphere)`. Parameter order
   (results, pos, quat, object params, shape) — verify against
   `World.h` in 5.8; the `FCollisionObjectQueryParams::AllObjects`
   static is the part most likely to be spelled differently.
4. `Source/ECHO/Public/EchoSaveGame.h` — `TSet<FName>` and
   `TMap<FName, int32>` as `UPROPERTY` members. TSet/TMap properties
   are supported, but confirm the generated code accepts `TSet<FName>`
   (if not, swap to `TArray<FName>` with uniqueness enforced in code).
5. `Source/ECHO/Public/EchoCharacter.cpp` — `ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PlayerController->GetLocalPlayer())`.
   The standard 5.x pattern; verify the `ULocalPlayer` include resolves
   (it comes via `EnhancedInputSubsystems.h`).
6. `Source/ECHO/Public/EchoCharacter.h` — `TObjectPtr<UInputAction>`
   / `TObjectPtr<UInputMappingContext>` as `EditDefaultsOnly`
   properties. Fine in 5.8, but confirm the `InputAction.h` /
   `InputMappingContext.h` includes are enough (they are included in
   the .cpp, not the header — forward declarations are used in the
   header, which is the usual pattern).
7. `Source/ECHO/Private/EchoGameMode.cpp` —
   `UGameplayStatics::CreateSaveGameObject(UEchoSaveGame::StaticClass())`.
   Standard; verify the cast compiles with the `USaveGame` return type.
8. `Source/ECHO/Public/TimeTravelManager.h` — `UENUM` declared inside
   the `UCLASS` body (`ETimelineShiftResult` nested in
   `ATimeTravelManager`). Nested UENUMs are allowed, but confirm UHT
   generates the enum header path the .cpp expects (it includes only
   the class header, which is correct for nested enums).
9. `Source/ECHO/Private/EchoTimelineTypes.cpp` — the chapter map is
   built with a braced initializer list of `{ key, { map, state } }`
   pairs into a `static const TMap<FName, FEchoChapterEntry>`.
   `FEchoChapterEntry` is a USTRUCT with `GENERATED_BODY()` and
   default member initializers; it should still aggregate-initialize,
   but if UHT rejects it, switch the map to a function that inserts
   entries one by one with `Add()`.

## What is NOT in C++ yet

- Combat is now in C++ (code sprint 2 — see `Docs/cpp-combat.md`):
  weapons, encounters, fairness, and the combat component. Enemy AI
  is now in C++ too (code sprint 3 — see `Docs/cpp-ai.md`): the
  enemy pawn, the patrol component, and the AI controller. The
  fail-state listener and the non-lethal takedown state are now in
  C++ too (code sprint 5 — see `Docs/cpp-failstate.md`): the game
  mode owns `UEchoFailStateListener`, which replays the checkpoint
  beat, and a takedown knocks the enemy out in place.
- AI patrols / NPC behaviour — the enemy side is now C++ (code
  sprint 3); the follow / escort / courier behaviours
  (`Follow`, `Escort`, `CourierWalk` in `patrols.py` — companions
  and the courier, not enemies) are in C++ since code sprint 8:
  `UEchoCompanionComponent` (see `Docs/cpp-tools-companions.md`).
- Cinematics / set pieces / camera rails — in C++ since code
  sprint 10: the cinematic + set-piece directors (see
  `Docs/cpp-cinematics.md`).
- Menus / UMG save-slot screens — the save/load menu + HUD +
  pause menu code-behind are in C++ since code sprints 11 / 13
  (see `Docs/cpp-hud-menus.md`, `Docs/cpp-pause-savewriter.md`);
  the widget layouts themselves are still a designer step, and
  `menus.py` still holds the 8-screen spec.
- Timeline Sight (hold-breath input), noise propagation, cover/lean.
  Timeline Sight is done in code sprint 6 (see
  `Docs/cpp-movement.md`) — the input, the movement slow, and the
  headache drain are C++; the visual highlight is in C++ since
  code sprint 14 (`UEchoTimelineSightEffect` — see
  `Docs/cpp-visuals-gameinstance.md`). Noise propagation and
  cover/lean are still not in C++.
- The Python JSON save <-> C++ USaveGame converter. The save
  converter is done (code sprint 4 — see
  `Docs/cpp-save-converter.md`): `save_convert.py` converts a
  save v6 JSON to UE JSON and back (round-trip clean on a sample
  save), and `UEchoSaveLoader` loads / writes / validates the UE
  JSON in C++. The Python checksum is SHA-256, verified on load
  since code sprint 14 (`FEchoSha256` — see
  `Docs/cpp-visuals-gameinstance.md`); the loader also writes
  Python saves directly since code sprint 13
  (`WritePythonSave`, see `Docs/cpp-pause-savewriter.md`). A UE
  JSON written by the loader carries no checksum; the converter
  adds one going back.
- The full mantle vault is done in code sprint 6 (see
  `Docs/cpp-movement.md`): detection + code-driven interpolation
  over the ledge. The root-motion montage is still an animation
  step for the laptop.

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Design-doc Q1–Q10, Miami High name,
save-Ava/Isabella branching, and ending-lens gating are still
Hunter's calls. No 1939 Germany content. No fixed point is touched
by any C++ here — the time-travel manager refuses shifts whose
chapter gate is not met, and never rewrites a fixed point.

## Ticket list (TODOs in the code)

- ECHO-CODE-1: (reserved) — first-compile checklist in this doc.
- ECHO-CODE-2: (done in code sprint 6) full mantle — code-driven
  vault interpolation over the ledge (`AEchoCharacter::TryMantle`
  / `FindMantleTarget` / `UpdateMantle` / `CancelMantle`), see
  `Docs/cpp-movement.md`. The root-motion montage is still an
  animation step for the laptop.
- ECHO-CODE-3: (done in code sprint 7) beat-level time-travel gate
  from `CompletedBeats` (`ATimeTravelManager::CheckShift` /
  `GetShiftBlockReason`, the per-state beat table in
  `FEchoTimelineData::GetBeatRequirementsForState`, FAR trust via
  `UEchoSaveGame::GetFarTrust` / `CanEnterS3a`) plus headache
  recovery in the game mode (`HeadacheRecoveryRate`, `IsInDanger`,
  chapter-change reset), see `Docs/cpp-timetravel.md`.
- ECHO-CODE-4: (done in code sprint 4) Python JSON save <-> C++
  USaveGame converter — `save_convert.py` + `UEchoSaveLoader`,
  see `Docs/cpp-save-converter.md`.
- ECHO-CODE-5: (done in code sprints 3 + 8) enemy AI pawn class +
  patrol movement + tool effects on the encounter director. The
  pawn and the patrols are done in code sprint 3 (`AEchoEnemy`,
  `UEchoPatrolComponent`, `AEchoEnemyAIController`,
  `PatrolRouteId` on the director); the tool effects (flare /
  smoke / flashlight / binoculars / lockpick) and the companion
  behaviours (follow / escort / courier) are done in code
  sprint 8 (`AEchoEncounterDirector::ApplyFlare` /
  `ApplySmoke`, `UEchoCombatComponent::UseTool` dispatch,
  `UEchoCompanionComponent`), see
  `Docs/cpp-tools-companions.md`.
- ECHO-CODE-6: (done in code sprint 5) non-lethal takedown target
  state (incapacitated) on the enemy pawn — the director knocks
  the enemy out in place instead of destroying it
  (`AEchoEncounterDirector::ApplyNonLethalToEnemy`,
  `AEchoEnemy::SetIncapacitated`,
  `UEchoCombatComponent::TryNonLethalTakedown`), see
  `Docs/cpp-failstate.md`. The fall-down pose / ragdoll is still
  an animation step for the laptop.
- ECHO-CODE-7: (done in code sprint 5) encounter fail-state
  listener — `UEchoFailStateListener`, owned by the game mode,
  hears `OnEncounterFailed` and replays the checkpoint beat
  (teleports the player to the encounter-start position and
  re-arms the encounter), see `Docs/cpp-failstate.md`.
- ECHO-CODE-9: (done in code sprint 9) field-rig anchor jump —
  `ATimeTravelManager::JumpToAnchor` / `TouchFixedPoint`, the
  generated 54-anchor table (`EchoAnchorData`, from
  `time_travel.py` ANCHORS + FIXED_POINTS), +30 jump headache,
  blackout at 100, paradox snap-back to the last stable anchor,
  see `Docs/cpp-anchor-jump.md`. (ECHO-CODE-8 was never assigned;
  the next open ticket number after 7 was 9.)
- ECHO-CODE-10: (done in code sprint 10) cinematics + set pieces
  director — `AEchoCinematicDirector` (29 sequences / 121 shots
  from `cinematics.py`, view-target + input take/restore, skip)
  and `AEchoSetPieceDirector` (16 pieces / 97 events / 16 rails
  from `setpieces.py`, timed event dispatch, rail dolly, slowmo,
  fail-to-checkpoint) plus the `UEchoConvoyChase` state machine,
  see `Docs/cpp-cinematics.md`. The 4 referenced sequences stay
  LevelSequence assets (played through a `ULevelSequencePlayer`
  since code sprint 17, ECHO-CODE-17); the four set-piece state machines
  (PortalSurge, BreachRun, TermiteWatch, LockHold) were ported
  in code sprint 12 (ECHO-CODE-12), see below.
- ECHO-CODE-11: (done in code sprint 11) HUD + save/load menus
  code-behind — `AEchoHUD` (meters, interaction prompt, Timeline
  Sight indicator, alert readout, cinematic subtitle, checkpoint
  notice; widget events only, no canvas drawing, no health meter
  because there is no player health system) and `UEchoSaveMenu`
  (five slots from their JSON files, labels + validity, load /
  save through the loader + the game mode), the game mode spawns
  the HUD (`HUDClass`) and owns the menu show/hide +
  `AdoptLoadedSave`, and `SaveToSlot` writes both the USaveGame
  slot and the JSON sidecar, see `Docs/cpp-hud-menus.md`. The
  widget layouts themselves (WBP_HUD, WBP_SaveMenu) are still
  laptop / designer steps. The dedicated pause menu is no longer
  a laptop step: it was built in code sprint 13
  (ECHO-CODE-13), see `Docs/cpp-pause-savewriter.md`.
- ECHO-CODE-15: (done in code sprint 15) the polish sprint — the
  incapacitated fall-down (`AEchoEnemy::SetIncapacitated`
  ragdolls the mesh when it has a physics asset, pitches it flat
  by code when it does not; `bRagdolled` / `bLyingPose`), lockpick
  movement cancellation (`UEchoCombatComponent` ticks while a hold
  runs and cancels on mantle / moved 25 cm / unfocused, with
  `OnLockpickCancelled`), the wider Timeline Sight highlight set
  (`UEchoTimelineSightEffect`: living enemies on stencil 1 within
  2000 cm, spotted-route waypoints and the 125 generated flicker
  points as HUD points via `GetVisibleSightPoints` /
  `OnSightPointsChanged`, budget 12 points / 8 enemies), and the
  flare/smoke audio hooks (`UEchoToolEffects`: four `USoundBase`
  slots — S_FlareIgnition / S_FlareBurnLoop / S_SmokePop /
  S_SmokeHiss — one-shots + loops, stopped when their visual
  expires; the four events are `SFX_EVENTS` keys since code
  sprint 18 and the sounds play through the audio director
  with the slots as fallback),
  see `Docs/cpp-polish-sprint15.md`.
- ECHO-CODE-19: (done in code sprint 19) the full-module
  compile-readiness audit: every header/source pair read from disk,
  include chains / UFUNCTION signatures / delegate broadcasts /
  AddDynamic bindings / cross-file APIs checked, all 18 sprints'
  flagged lines re-checked (most resolved, the rest consolidated
  into a ranked 12-item first-compile list), two real compile bugs
  fixed (`PlaySoundAtLocation` passed a float where UE 5.8 expects
  a `FRotator`; `UDamageType::StaticClass()` with no `DamageType.h`
  include), one unused include removed, five stale doc pins fixed,
  see `Docs/cpp-compile-readiness.md`.
- ECHO-CODE-20: (done in code sprint 20) the last small hooks —
  the SoundMix (`UEchoSoundMix`, owned by the audio director:
  the 5 MIX_DUCKING contexts drive the assigned `USoundMix`
  through `PushSoundMixModifier` / `PopSoundMixModifier`, and
  the director ducks through the mix when one is assigned,
  direct volume ducking as the fallback), the paper-tear ripple
  material hook (`UEchoPaperTearRipple`, owned by the
  destruction hook: the `RippleProgress` scalar ramps 0 -> 1
  over 1.0 s on the tagged prop, hide-the-prop fallback when no
  material is assigned; only the two tear labels ripple), and
  the rotor Niagara hook (`AEchoHelicopter::RotorNiagaraSystem`,
  spawned when assigned and driven with the rotor speed, code
  spin as the fallback),
  see `Docs/cpp-mix-ripple-rotor.md`.
- ECHO-CODE-21: (done in code sprint 21) the director hooks —
  record_playtime on save (the game mode's session clock:
  `RecordSessionPlaytime()` accrues real time into the save
  before `SaveToSlot` / `WritePythonSaveToSlot` write, and the
  Python directors accrue through `record_session_playtime()`
  in `save_shared()`; the old per-tick accrual is gone, one
  path, no double counting), far_trust in available_choices
  (`dialogue.open_session` takes `far_trust` and offers
  `available_choices`, all nine directors pass live trust, and
  the C++ side mirrors the two gates in
  `UEchoSaveGame::IsTrustGatedChoiceAvailable`), and the
  autosave checkpoint gap (Trials 4–7 entry beats T4B.1–T7B.1
  added as checkpoints; the Python firing arms in
  `complete_beat` and fires in `save_shared()`, the C++ firing
  is `OnBeatCompleted` / `TriggerAutosaveForBeat` on the
  21-beat checkpoint table),
  see `Docs/cpp-director-hooks.md`.
- ECHO-CODE-22: (done in code sprint 22) the beat hook wired into
  every C++ director (`ReportBeatCompleted` on the encounter,
  cinematic, set-piece, and time-travel directors: each beat
  completion path reports its beat to the game mode's
  `OnBeatCompleted`, which marks the save and fires the autosave
  check — null-guarded and NAME_None-guarded, so a failed
  autosave never fails the beat; a referenced sequence and an
  anchor jump deliberately report nothing, because the data
  gives them no beat) plus the second full-module
  compile-readiness audit (all sprint 19/20/21 flagged lines
  re-checked against the current files, no new compile bugs,
  the mechanical scan's 70 findings all false positives, and a
  fresh ranked 12-item first-compile list that supersedes the
  sprint-19 list),
  see `Docs/cpp-beat-hook-audit2.md`.
- ECHO-CODE-23: (done in code sprint 23) the first C++ dialogue
  director (`AEchoDialogueDirector`: the session — open / pick
  by number, tag, or id / cancel / timed auto-pick — the
  trust-gated offered list through the sprint-21
  `IsTrustGatedChoiceAvailable` surface, move/look input
  take and restore like a cinematic, the response line as a
  subtitle, the picked choice's `"<beat>.<index>"` VO line id
  to the audio director's new `PlayVoLine`, the
  `dialogue_choice_open` / `dialogue_line_playing` ducking
  contexts, the pick recorded on the save by
  `RecordDialoguePick`, and the beat reported to
  `OnBeatCompleted`; the generated table holds all 258 dialogue
  beats / 520 choices, parsed back and checked field-for-field
  against the Python directors; the game mode gains
  `PlayDialogue` / `GetDialogueDirector` and the HUD the
  dialogue binding, getters, and forwarded events),
  see `Docs/cpp-dialogue-director.md`.
- ECHO-CODE-24: (done in code sprint 24) the first C++ quest
  director (`AEchoQuestDirector`: accept / advance / abandon /
  expiry / completion from the generated table of all 97 quests
  / 634 quest beats, parsed back and checked field-for-field
  against the Python directors; stages are the beats in order,
  derived from the save's `CompletedBeats`, so no new save field;
  hub completion lands in `QuestsDone` (which is what
  `GetFarTrust` reads, so the S3a gate moves with no extra
  wiring) and pays scrip through the save's new `AddScrip`;
  historic completion records the `historic_<chapter>_complete`
  flag instead, never `QuestsDone`; expiry follows the live
  Python path — the destination state's `erased_quests` list,
  deduped against `ErasedLog` — not the `available_in` design
  rule, which would erase 47 quests on S4→S5 including all 40
  historic ones; the game mode gains `StartQuest` /
  `GetQuestDirector` and forwards every completed beat to
  `NotifyBeatCompleted`, and the HUD gains the quest-tracker
  binding, getters, and forwarded events),
  see `Docs/cpp-quest-director.md`.
- ECHO-CODE-25: (done in code sprint 25) the first C++ anchor
  director (`AEchoAnchorDirector`: availability, travelled
  flags, field rig, handoff open/complete flags, fixed-point
  check + cost + message, micro-ripples, arrival-beat report,
  from the generated table of all 57 micro-ripples (49 in
  time_travel.py + 8 merged by deepen4.register()), 48 beat
  effects, and 54 arrival beats, parsed back and checked
  field-for-field against the Python directors; the anchor
  table itself is reused from `FEchoAnchorData`, never
  duplicated; the time-travel manager consults the director
  for availability, the A5 lock, the fixed-point check, and the
  paradox cost, with its own identical computation as the
  fallback when no director is placed — the director owns the
  state, the manager owns the jump; the jump still reports
  nothing (sprint 22 rule) and the arrival beat reports only
  through `NotifyAnchorArrived`, called by level code; the
  game mode gains `GetAnchorDirector` and the HUD gains the
  anchor-list binding, getters, and forwarded events),
  see `Docs/cpp-anchor-director.md`.
- ECHO-CODE-26: (done in code sprint 26) the first C++ historic
  director (`AEchoHistoricDirector`: enter / leave / advance /
  choice / notify from the generated table of all 40 historic
  chapters / 332 beats / 90 choice effects / 45 beat effects,
  parsed back and checked field-for-field against the Python
  directors; the chapter walk derives the current beat from the
  save's `CompletedBeats`, so no new save field; the .5-beat
  choice is intervene (`squad_knows_josh`) vs distract
  (`squad_blind`) — HOW, not whether — and the micro-ripple is
  applied by the final beat, never by the choice; beat effects
  apply through the anchor director with a direct flag-write
  fallback; completion is DETECTED from `CompletedBeats` while
  the `historic_<chapter>_complete` flag stays the quest
  director's write and `QuestsDone` is never touched — the
  validator enforces both by source inspection; the game mode
  gains `StartHistoricChapter` / `GetHistoricDirector` and
  forwards every completed beat to `NotifyBeatCompleted` after
  the quest director, and the HUD gains the historic-progress
  binding, getters, and forwarded events),
  see `Docs/cpp-historic-director.md`.
- ECHO-CODE-27: (done in code sprint 27) the first C++ trials
  director (`AEchoTrialsDirector`: enter / leave / advance /
  choice / fail / notify from the generated table of all 7
  trials / 169 beats / 68 choice effects / 8 fail states,
  parsed back and checked field-for-field against the Python
  directors; the trial walk derives the current beat from the
  save's `CompletedBeats`, so no new save field; the entry
  gate is the live timeline state at or ahead of the trial's
  entry state; the T2B.6 choice is save the child
  (`saved_child_1978`) vs save the building
  (`saved_building_1978`) — WHICH, not whether; fail states
  are a retry, never a death (+5 headache, beat stays
  current); completion is DETECTED from `CompletedBeats` and
  the `trialN_complete` flag is written HERE — there is no
  quest link (zero overlap between the 634 quest-stage beats
  and the 169 trial beats), so the director never calls
  `StartQuest` and never touches `QuestsDone`, enforced by
  source inspection; the live trial progress is written to the
  save's `TrialProgress` map after every beat (Trial 1 counts
  only its 12 base beats); Trial 1's B12 completion sets
  `trials_2_3_open` (the detour flag); the shift beat's
  timeline move and the return shift stay the time-travel
  manager's / level code's job; the game mode gains
  `StartTrial` / `GetTrialsDirector` and forwards every
  completed beat to `NotifyBeatCompleted` after the historic
  director, and the HUD gains the trials-progress binding,
  getters, and forwarded events),
  see `Docs/cpp-trials-director.md`.
- ECHO-CODE-28: (done in code sprint 28) the first C++ anchor-chapter
  director (`AEchoAnchorChapterDirector`: enter / leave / advance /
  choice / notify from the generated table of all 3 anchor chapters /
  64 beats / 34 choice effects / 6 beat effects, parsed back and
  checked field-for-field against the Python directors; the chapter
  walk derives the current beat from the save's `CompletedBeats`, so
  no new save field; the enter gate is the field rig (current chapter
  13b..19/E or the `field_rig` flag — the entry state S1/S0/S1 is the
  era the anchor is set in, never a gate); the A2B.5 warn choice sets
  `warned_shopkeeper` and A2B.7c take sets `spare_key_2010` (both
  ripple flags, set directly by the choice, never through
  `ApplyMicroRipple`); beat effects apply in the Python's order
  (fixed point, then micro-ripple, then flag) and A3B.7 touches
  `isabella_death` for +25 headache and the snap-back message with
  no teleport — the manager's fixed-point call is deliberately not
  used there; completion is DETECTED from `CompletedBeats` while the
  `anchor_<chapter>_complete` flag stays the anchor director's write
  (`MarkAnchorComplete`, best effort) and `QuestsDone` is never
  touched — there is no quest link (zero overlap between the quest /
  historic stage beats and the 64 anchor beats), enforced by source
  inspection; the game mode gains `StartAnchorChapter` /
  `GetAnchorChapterDirector` and forwards every completed beat to
  `NotifyBeatCompleted` after the trials director, and the HUD gains
  the anchor-chapter-progress binding, getters, and forwarded
  events),
  see `Docs/cpp-anchor-chapter-director.md`.
- ECHO-CODE-29: (done in code sprint 29) the third full-module
  compile-readiness audit — audit 2 is stale, sprints 23–28 having
  added six directors (dialogue, quest, anchor, historic, trials,
  anchor-chapter) plus five generated tables. The mechanical scan
  (55/55 header/source pairs, own-header-first includes,
  GENERATED_BODY, UFUNCTION decl/def both directions, delegate
  broadcast arity + types, AddDynamic/RemoveDynamic bindings,
  brace balance) finds nothing new — its only 4 findings are the
  known interface false positives. The one real bug found is a
  logic bug, not a compile bug: `AEchoGameMode::OnBeatCompleted`
  fired the autosave BEFORE the four director forwards, so the
  autosave at every trial checkpoint (B12, T2B.12, T3B.12,
  T4B.7–T7B.7, T4B.1–T7B.1) was written one beat behind on live
  TrialProgress and, at B12, without the `trials_2_3_open` detour
  flag — fixed by moving `TriggerAutosaveForBeat` after the
  forwards. Four sprint-23–28 flagged items are resolved by
  reading (`GetStageIndexFromSave` / `GetBeatIndexFromSave` are
  plain methods, never UFUNCTIONs, in all four chapter directors;
  the `trials_2_3_open` literal matches Trial 2's table OpenFlag;
  `IsTrialComplete`'s `-1` is disambiguated by its
  `FindSaveGame()` check; the anchor director's
  `ParadoxHeadache` is a public UPROPERTY). The consolidated
  ranked 12-item first-compile list in
  `Docs/cpp-compile-readiness-3.md` supersedes audit 2's list.
  See `Docs/cpp-compile-readiness-3.md`.
- ECHO-CODE-30: (done in code sprint 30) the first C++ hub
  director — the second-to-last chapter family with no C++
  director (the intro was the last, built in code sprint 32).
  A generated 25-chapter / 207-beat / 129-choice-effect /
  8-beat-effect / 4-beat-note / 24-ending-lens table
  (`EchoHubData`, from `Kit/tools/gen_hub_data.py`) drives
  `AEchoHubDirector`:
  the Josh arc (ch. 7–19 + E, 155 beats) with its entry-state gate
  (live state at or ahead of the entry state, never reset
  backwards) and the Rivers interludes (RV1–RV7, 52 beats) with
  their unlock gate (unlock chapter reached AND travel unlocked
  via the field rig — never the entry state); hub choice records
  (every effect sets exactly one flag); the eight beat effects
  (six Rivers recording flags, `field_rig` on J13B.2, +25 headache
  on J08.9); the four story-beat notes, message only, never a
  fixed-point call; ending-lens derivation in `ENDING_LENSES`
  order — the live `ending_for` rule mirrored exactly, the
  gating question NOT decided; completion DETECTED from
  `CompletedBeats` while the `rivers_<id>_complete` flag is this
  director's own write and `QuestsDone` is never touched — there
  is no quest link (zero overlap between the quest / historic /
  trials / anchor beats and the 207 hub beats), enforced by source
  inspection; the game mode gains `StartHubChapter` /
  `GetHubDirector` and forwards every completed beat to
  `NotifyBeatCompleted` after the anchor-chapter director (the
  fifth forward — the autosave stays after all five), and the HUD
  gains the hub-progress binding, getters, and eight forwarded
  events. See `Docs/cpp-hub-director.md`.
- ECHO-CODE-31: (done in code sprint 31) the first C++ campaign
  director — the top-level orchestrator that strings the chapter
  families together. A generated 31-chapter / 363-beat /
  214-campaign-beat table (`EchoCampaignData`, from
  `Kit/tools/gen_campaign_data.py`) drives `AEchoCampaignDirector`:
  the 214-beat campaign order (`campaign_walk.CAMPAIGN_BEATS`,
  direct path only — the six Trials detour chapters are carried
  in the table but never walked); chapter transitions in both
  orders (full order via the detour, direct order skipping it —
  chapter 6 only, `handoff_trial1_to_s1` to 7 via `L_Hub_Lakemont`
  vs `handoff_trial1_to_trials2` to 6b); timeline-state
  progression (chapter entry states, the 11 ripples, the 2 silent
  entry moves at ch. 12 from S2a and ch. 16 from S3a, the shift
  beat playing in its From state); ending selection read off the
  hub director, never re-derived, the gating question NOT
  decided; start / resume (first chapter in campaign order with
  a beat complete and a beat still open) / leave; the game mode
  gains `StartCampaign` / `GetCampaignDirector` and forwards
  every completed beat to `NotifyBeatCompleted` after the hub
  director (the sixth forward — the autosave stays after all
  six), and the HUD gains the campaign-progress binding,
  getters, and seven forwarded events. The director owns order +
  transitions only: it never walks a beat, never moves timeline
  state, never sets the chapter, never jumps, never starts a
  quest, never touches a fixed point — enforced by source
  inspection. See `Docs/cpp-campaign-director.md`.
- ECHO-CODE-32: (done in code sprint 32) the first C++ intro
  director — the last chapter family with no C++ director. A
  generated 6-chapter / 33-beat / 10-choice-effect / 2-beat-note
  / 5-puzzle-beat / 2-checklist-beat / 1-shift-beat table
  (`EchoIntroData`, from `Kit/tools/gen_intro_data.py`) drives
  `AEchoIntroDirector`: the intro chapters (P, 1–5, 33 beats)
  with chapter walk, choices, puzzle / checklist keys, and the
  Trial 1 handoff at S04 with `intro_complete` written before
  the beat report (the audit-29 ordering, so the S04 checkpoint
  autosave captures it); the game mode gains
  `StartIntroChapter` / `GetIntroDirector` and forwards every
  completed beat to `NotifyBeatCompleted` after the hub director
  (the sixth forward — the campaign forward is the seventh, and
  the autosave stays after all seven), and the HUD gains the
  intro-progress binding, getters, and six forwarded events.
  See `Docs/cpp-intro-director.md`.
- ECHO-CODE-33: (done in code sprint 33) save-slot delete, in
  both halves: the Python `delete_slot` (`game_state.py` +
  `menus.py` delegate — the slot file + its `.bak` / `.bak1` /
  `.bak2` backup chain) and the C++ `AEchoGameMode::
  DeleteSaveSlot` (the USaveGame slot via
  `UGameplayStatics::DeleteGameInSlot` + the JSON sidecar via
  `UEchoSaveLoader::DeleteFile`, same backup chain) with the
  loaded-slot refusal (`CurrentSave->SlotName`); the save menu
  gains `DeleteSlot` + `OnSlotDeleted` and refreshes its list
  after a delete. `CreateFreshSave` leaves `SlotName` empty now,
  so a fresh game refuses no delete. See
  `Docs/cpp-save-delete.md`.
- ECHO-CODE-34: (done in code sprint 34) the fourth full-module
  compile-readiness audit: the whole module (61 headers / 61
  sources) re-checked against the flagged lines from sprints
  19–33, the seven `OnBeatCompleted` forwards, the
  broadcast-mid-`OnBeatCompleted` chains, the delegate
  signatures across all nine directors, the generated-table
  pointer returns, and the static initializer lists. No new real
  compile bugs found; one old item resolved by reading
  (`ResetSessionPlaytimeClock` on all five `CurrentSave` paths);
  the sprint-19 and sprint-29 fixes verified still in place; the
  stale pins refreshed (audit 3's doc 110 -> 115 commits /
  55 -> 61 headers/sources, the build guide 112 -> 115 commits,
  the Grok handoff thirty-one -> thirty-four); a fresh ranked
  12-item first-compile list superseding audit 3's. See
  `Docs/cpp-compile-readiness-4.md`.
- ECHO-CODE-35: (done in code sprint 35) the first C++ epilogue
  director: the generated 6-beat / 6-trigger / 2-dialogue-option /
  2-face-variant / 40-library-line / 6-anchor-line /
  40-historic-save-flag table (`EchoEpilogueData`, from
  `Kit/tools/gen_epilogue_data.py`) drives
  `AEchoEpilogueDirector`: the walk JE.4–JE.9 (chapter E, S5, on
  L_Josh_Riverside, entered after JE.3) with the tone-only JE.8
  choice (no flag), the face-variant / library / anchor lines read
  off the save, the ending lenses consulted from the hub director
  (never re-derived), the final ripple J19.4 named but unresolved
  and never played, and completion detection from CompletedBeats
  only — with NO second completion event (JE.9 is the campaign's
  last beat, so the campaign director's `OnCampaignCompleted` IS
  the completion event); the game mode gains `StartEpilogue` /
  `GetEpilogueDirector` and forwards every completed beat to
  `NotifyBeatCompleted` after the intro director (the eighth
  forward — the campaign forward is after it, and the autosave
  stays after all eight), and the HUD gains the epilogue-progress
  binding, getters (beat text + counts + primary lens + title +
  summary), and four forwarded events. The stale pins refreshed
  (audit 3's + audit 4's docs 115 -> 116 commits / 61 -> 63
  headers/sources, the build guide 115 -> 116 commits, the Grok
  handoff thirty-four -> thirty-five). See
  `Docs/cpp-epilogue-director.md`.
- ECHO-CODE-36: (done in code sprint 36) the first C++ quest
  journal viewer: `UEchoQuestJournal` (owned by the quest
  director, created in `BeginPlay` before `AutoActivate()`) reads
  the full 97-quest list with per-quest status, current stage +
  stage text, objectives with done / not-done state, rewards, and
  the scrip balance off the director's generated table
  (`FEchoQuestData`) + `GetQuestStatus` + the new
  `GetQuestStageIndex(FName)` + the save (`CompletedBeats`,
  `Scrip`, `GetFarTrust()`, `ErasedLog`) — read-only, it never
  changes quest state and invents no second event system (the HUD
  fires `OnQuestJournalChanged` on the director's five delegates);
  the filters are by chain (Side Labs 7 / FAR 13 / World 37 /
  Historic 40), by status, the combined filter, and the erased
  list in `ErasedLog` order; the game mode gains
  `GetQuestJournal()` (the `TActorIterator` finder) and the HUD
  gains the journal hook (`OpenQuestJournal` / `CloseQuestJournal`
  / `IsQuestJournalOpen`, the filtered-list getters, and
  `OnQuestJournalOpened` / `OnQuestJournalClosed` /
  `OnQuestJournalChanged`). The stale pins refreshed (audit 3's +
  audit 4's docs 116 -> 117 commits / 63 -> 64 headers/sources,
  the build guide 116 -> 117 commits, the Grok handoff
  thirty-five -> thirty-six, `echo_validate.py`'s build-guide
  pins 116 -> 117 / sprint 35 -> 36). See
  `Docs/cpp-quest-journal.md`.
- ECHO-CODE-37: (done in code sprint 37) the first C++ collectibles
  journal viewer: `UEchoCollectiblesJournal` (owned by the game
  mode, created in `BeginPlay` after the save loads) reads the full
  273-entry collectibles list (87 Echoes / 10 Ledger / 88 journals
  / 6 field notes / 82 conversations) with per-entry found state,
  per-type found / total counts, the lock and availability state,
  and the Erased log off the generated table
  (`FEchoCollectiblesData`, from `Kit/tools/
  gen_collectibles_data.py`) + the save (`Flags` via the spec's
  `FoundFlag`, `CompletedBeats`, `CurrentChapter`,
  `TimelineState`, `ErasedLog`) — read-only, it never changes
  collectible state, and the found announcement is the journal's
  one new delegate (`OnCollectibleFound`, fired by
  `NotifyCollectibleFound` after the awarding code sets the flag —
  no existing C++ delegate covered "a collectible was found"); the
  filters are by type, by found, the combined filter, and the
  erased list in `ErasedLog` order (quests AND conversations);
  the game mode gains `GetCollectiblesJournal()` (it owns the
  journal — no director exists for collectibles, so no
  `TActorIterator` finder) and the HUD gains the journal hook
  (`OpenCollectiblesJournal` / `CloseCollectiblesJournal` /
  `IsCollectiblesJournalOpen`, the filtered-list getters, the
  counts, and `OnCollectiblesJournalOpened` /
  `OnCollectiblesJournalClosed` / `OnCollectibleFound` /
  `OnCollectiblesJournalChanged`). The stale pins refreshed (audit
  3's + audit 4's docs 117 -> 118 commits / 64 -> 66
  headers/sources / 128 -> 132 C++ files, the build guide 117 ->
  118 commits / sprint 36 -> 37, the Grok handoff thirty-six ->
  thirty-seven, `echo_validate.py`'s build-guide pins 117 -> 118 /
  sprint 36 -> 37). See `Docs/cpp-collectibles-journal.md`.
- ECHO-CODE-38: (done in code sprint 38) the first C++ collection
  path: `UEchoCollectibleAward` (owned by the game mode, created in
  `BeginPlay` right after the journal) is the one writer of
  collectible `FoundFlags` — idempotent (an already-found
  collectible is refused, never double-awarded), per-type Python
  read gates (Echo / Conversation state + expiry, journal / field
  note lock, Ledger no gate — `read_ledger` has none), flag
  recorded first and the journal's `NotifyCollectibleFound` second
  (the journal stays read-only) — plus the generated beat ->
  collectible mapping (`FEchoCollectibleAwardData`, from
  `Kit/tools/gen_collectible_awards.py`, 0 rows: no Python beat
  awards a journal collectible; the three orphan `echo_*` beat
  flags — `echo_chicago_photo` A4B.4, `echo_medici_coin` H2B.7,
  `echo_archimedes_mirror` H5B.7 — are story flags, not journal
  awards, and are pinned as known orphans), the new
  `IEchoCollectibleInteractable` interface (a collectible actor
  carries its id; the interaction component routes it through the
  award path instead of `Interact()`), and the game mode's
  `OnBeatCompleted` consulting the mapping before the autosave
  (the sprint-29 ordering rule — a checkpoint autosave captures
  the award); the game mode gains `GetCollectibleAward()` /
  `AwardCollectible()` / `AwardCollectibleForBeat()` /
  `IsCollectibleFound()`. The stale pins refreshed (audit 3's +
  audit 4's docs 118 -> 119 commits / 66 -> 69 headers / 69
  sources / 132 -> 138 C++ files, the build guide 118 -> 119
  commits / sprint 37 -> 38, the Grok handoff thirty-seven ->
  thirty-eight, `echo_validate.py`'s build-guide pins 118 -> 119 /
  sprint 37 -> 38, `cpp_validate.py`'s audit live-count checks
  118 -> 119 / 66 -> 69 / 68). See `Docs/cpp-collection-path.md`.
- ECHO-CODE-39: (done in code sprint 39) the first C++ conversation
  session: `UEchoConversationSession` (owned by the game mode,
  created in `BeginPlay` right after the award path) starts a
  conversation by id through the `conversations_for` gate (state
  matches, not yet talked, state not past expiry — read through the
  journal's `IsCollectibleAvailableNow`), walks its lines one at a
  time (speaker + text per line, broadcast as `OnConversationLine`
  through the HUD's subtitle path — the dialogue-response shape),
  and finishes through the game mode's `AwardCollectible` (the
  `talked_<id>` flag, then the journal's found announcement) — no
  beat is reported (a conversation is not a campaign beat), no VO
  or ducking (`audio.py` has none for conversations), input is
  ignored while open (the dialogue-director pattern); no second
  generated table — the lines are the Conversation rows of the
  generated collectibles table (82 conversations / 246 lines, 3
  each), read through `FindCollectible` with a `Type ==
  Conversation` requirement. The game mode gains
  `GetConversationSession()` / `StartConversation()` /
  `AdvanceConversation()` / `FinishConversation()` /
  `CancelConversation()`; the HUD gains the session hook, the
  current-line getters, `GetAvailableConversations()`,
  `IsConversationAvailable()` / `IsConversationExpired()`, and
  four forwarded events. The stale pins refreshed (audit 3's +
  audit 4's docs 119 -> 120 commits / 69 -> 70 headers / 70
  sources / 138 -> 140 C++ files, the build guide 119 -> 120
  commits / sprint 38 -> 39, the Grok handoff thirty-eight ->
  thirty-nine, `echo_validate.py`'s build-guide pins 119 -> 120 /
  sprint 38 -> 39, `cpp_validate.py`'s audit live-count checks
  119 -> 120 / 69 -> 70). See `Docs/cpp-conversation-session.md`.
- ECHO-CODE-40: (done in code sprint 40) the Erased-log write on a
  ripple for conversations: `FEchoRippleErasureData` (generated from
  `hub_life.py hub_erased_on_ripple` by
  `Kit/tools/gen_ripple_erasure_data.py` — 19 non-empty forward
  pairs, 11 erasable hub conversations of 12,
  `hl_conv_far_restored` never erased) drives the time-travel
  manager's `ErasedConversationsForShift` (table + talked filter +
  ErasedLog dedupe), and `RequestTimelineShift` writes the killed
  conversations into the save's `ErasedLog` alongside the erased
  quests, in the same `FEchoErasedEntry` shape (the conversation id
  in its `QuestId` field — the Python log entry is an untyped id
  tuple); the conversation session gains `IsConversationErased`
  (the ErasedLog rule — erased is not expired:
  `hl_conv_dylan_seam` is erased by the S1 -> S1a ripple yet
  expires after S1a) and refuses an erased conversation first in
  `StartConversation`, with the ripple named, and the HUD forwards
  `IsConversationErased`; the collectibles journal's Erased tab
  already showed the log's conversation rows in log order
  (verified, not rebuilt), and the save loader already round-trips
  the ids untyped. The stale pins refreshed (audit 3's + audit 4's
  docs 120 -> 121 commits / 70 -> 71 headers / 71 sources /
  140 -> 142 C++ files, the build guide 120 -> 121 commits /
  sprint 39 -> 40, the Grok handoff thirty-nine -> forty,
  `echo_validate.py`'s build-guide pins 120 -> 121 / sprint 39 ->
  40, `cpp_validate.py`'s audit live-count checks 120 -> 121 /
  70 -> 71). See `Docs/cpp-ripple-erasure.md`.
- ECHO-CODE-41: (done in code sprint 41) the Timeline Sight hold
  completion hook into the award path: `UEchoTimelineSightEffect`
  owns the 3 s hold on the focused Echo (the Python value —
  `collectibles.py` "visible only with Timeline Sight (hold 3
  s)"; the 16 quest echoes hold 2.0 s but are quest beats, not
  journal awards, and stay with the quest director) and calls
  the game mode's `AwardCollectible` on completion — the award
  path is the one writer of found flags, and the effect never
  writes one; the hold cancels in the lockpick's shape
  (released / unfocused / moved 25 cm / mantle / unavailable,
  plus the silent end when the Echo was awarded by another
  path mid-hold), resets on cancel, and adds no headache on
  completion (the sight's 2/s drain is already the cost); the
  character forwards the progress and the Echo id, and the HUD
  polls the progress in `UpdateMeters` and fires
  `OnSightRevealProgressChanged` (0–1, no widget layout — a
  designer step). The stale pins refreshed (audit 3's + audit
  4's docs 121 -> 122 commits, the build guide 121 -> 122
  commits / sprint 40 -> 41, the Grok handoff forty -> forty-one,
  `echo_validate.py`'s build-guide pins 121 -> 122 / sprint 40 ->
  41, `cpp_validate.py`'s audit live-count checks 121 -> 122).
  See `Docs/cpp-sight-reveal-hook.md`.
- ECHO-CODE-42: (done in code sprint 42) the scrip shop spend
  path — the last functional gap named in every audit: the
  `hub_economy.py` ITEMS catalog mirrored as a generated table
  (6 items, 200 lifetime scrip payout, 120 max price),
  `UEchoScripShop` (owned by the quest director, created in
  `BeginPlay` right after the journal) with the buy flow
  (unknown -> no save -> already-owned safehouse -> insufficient
  balance -> `SpendScrip` -> record -> broadcast), `SpendScrip`
  on the save (the one writer of scrip going out — `AddScrip`
  stays the one writer of scrip coming in) with its out reason,
  the `ScripPurchases` record (item id -> times bought, safehouse
  0 / 1, recovery counting repeat buys), the loader round-trip
  for `scrip_purchases` in the UE JSON sidecar only (the
  Python-format export writes no purchases field — Python has
  none, and its scrip is derived earned, not a balance, so a
  re-import refunds spends; flagged as the Python-side
  follow-up), the game mode's `GetScripShop()` finder +
  `BuyScripItem` forward, and the HUD's scrip-balance hook
  (balance + last purchase, open / close, the rows, the four
  events, no widget layout — a designer step). No mechanical
  item effect is applied: the Python effects are prose only and
  there is no player-health or safehouse-upgrade system in
  Python or C++ to apply one to, so the deduction + the record
  IS the effect today; `Q_S4_SHOP` is a story quest, not this
  shop (its "buy" choice sets the story flag
  `shop_bought_candles`, no price, no scrip). The stale pins
  refreshed (audit 3's + audit 4's docs 122 -> 123 commits /
  71 -> 73 headers / 73 sources / 142 -> 146 C++ files, the
  build guide 122 -> 123 commits / sprint 41 -> 42, the Grok
  handoff forty-one -> forty-two, `echo_validate.py`'s
  build-guide pins 122 -> 123 / sprint 41 -> 42,
  `cpp_validate.py`'s audit live-count checks 122 -> 123 /
  71 -> 73). See `Docs/cpp-scrip-shop.md`.
- ECHO-CODE-43: (done in code sprint 43) the Python-side scrip
  purchases field — the follow-up sprint 42 named: the
  `scrip_purchases` record (item id -> times bought) now
  round-trips in the Python save too, not just the UE JSON
  sidecar. `game_state.py` carries the field (`to_dict` /
  `from_dict` / `validate_save_dict`, plus the `scrip_balance`
  property); a legacy save without it loads as zero purchases
  (tolerant load, no version bump — `SAVE_VERSION` stays 6).
  `hub_economy.spent_scrip` prices the purchases, and
  `save_convert.derive_scrip` is now the balance — earned
  (PAYOUTS over `quests_done`) minus spent, never below zero.
  `save_convert.py` carries the field both ways (`UE_KEYS`
  gains it; it is stored, not one of the four derived fields);
  the sample save buys two bandages, so the round-trip pin
  reads scrip 40 (70 earned − 30 spent) with
  `scrip_purchases == {"item_bandage": 2}`. The C++ writer
  (`BuildPythonSaveObject`) writes the field, the serializers
  gain the `PythonIntObjectFields` rule so nested counts write
  as bare integers (`"2"`, not `"2.0"`) in both the canonical
  (checksum) and pretty (file) forms, and the loader derives
  the balance (`DeriveScripBalance` — quest-table payouts
  minus shop-catalog prices, never below zero) when a loaded
  file carries no `scrip` field, i.e. a Python-format file.
  The stale pins refreshed (audit 3's + audit 4's docs 123 ->
  124 commits, the build guide 123 -> 124 commits / sprint 42
  -> 43, the Grok handoff forty-two -> forty-three,
  `echo_validate.py`'s build-guide pins 123 -> 124 / sprint 42
  -> 43, `cpp_validate.py`'s audit live-count checks 123 ->
  124). See `Docs/cpp-scrip-purchases-roundtrip.md`.
- ECHO-CODE-44: (done in code sprint 44) the fifth full-module
  compile-readiness audit — audit 4 was nine sprints stale
  (sprints 35–43 added the epilogue director, two journals,
  the collection path, the conversation session, the ripple
  erasure, the sight-reveal hook, the scrip shop, and the
  purchases round-trip). A mechanical scan harness (9 checks
  over all 73 header/source pairs) re-checked every flagged
  line from sprints 19–43: zero new compile bugs, and the
  two real first-scan hits were harness artifacts (SoundMix
  delegate arity — the member's declared delegate type
  resolves the 4-arg broadcast; Initialize/NativeConstruct
  false positives from a regex swallowing `UFUNCTION(...)`
  macros). The sprint-19 fixes (PlaySoundAtLocation
  `FRotator::ZeroRotator`, the `DamageType.h` include), the
  sprint-29 autosave ordering (eight director forwards before
  `AwardCollectibleForBeat`, autosave exactly once and last),
  and the sprint-43 serializer changes (bare-int counts,
  `DeriveScripBalance`) were all re-verified still in place.
  The ranked 12-item first-compile list is refreshed in
  `Docs/cpp-compile-readiness-5.md` (supersedes audit 4's):
  the top risks are still the `FString(1, ANSICHAR)` in the
  save loader, the `Payload->Values.Add` call, and the
  SoundMix member/fields + push/pop. Stale pins resolved:
  audit 3's + audit 4's docs 124 -> 125 commits, the build
  guide 124 -> 125 commits / sprint 43 -> 44, the Grok handoff
  forty-three -> forty-four, `echo_validate.py`'s build-guide
  pins 124 -> 125 / sprint 43 -> 44, `cpp_validate.py`'s audit
  live-count checks 124 -> 125; the "no spend path" lines in
  the audit-4 §6 and the sprints 36–41 §6s are annotated BUILT
  (scrip shop, sprint 42; quest journal, sprint 36; epilogue,
  sprint 35), and the epilogue doc's escape count is corrected
  38 -> 39. See `Docs/cpp-compile-readiness-5.md`.
- ECHO-CODE-45: (done in code sprint 45) the packaging +
  staging config (ECHO_STAGES) — the standing laptop step is
  now defined: the staged-build configuration is generated
  from the live C++ data tables, not hand-kept.
  `Kit/tools/gen_staging_data.py` parses the 14 data tables
  (anchor, chapter map, historic / trials / hub / campaign /
  intro / epilogue + return maps, cinematic, encounter,
  set-piece, collectible) and emits `FEchoStagingData` (65
  staged maps, staged order, per-map provenance tags);
  `Config/DefaultGame.ini` carries the same 65 maps as
  `MapsToCook` plus the Shipping packaging settings
  (`BuildConfiguration=PPBC_Shipping`, `BuildTarget=ECHO`);
  the Game/Editor target files already existed and already
  cover Shipping (a configuration, not a target);
  `Kit/BuildStaged.bat` runs the RunUAT BuildCookRun command
  for the 65 maps (engine found via `%UE_PATH%` or the 5.8
  registry key, output to `Saved\StagedBuilds\Windows`); and
  `UEchoStagingCheck` (a `UBlueprintFunctionLibrary`) walks
  the staged list at runtime with
  `FPackageName::DoesPackageExist` on `/Game/ECHO/Maps/` and
  reports present / missing per map. The Python-only names
  (`L_Historic_Saqqara`, `L_Hub`, `L_Trial1`,
  `L_Trial2_1978`–`L_Trial6_1990s`) are runtime keys / editor
  shorthand, not levels, and are pinned NOT staged. The
  first-compile risks are the new API shapes
  (`DoesPackageExist` signature/include, static `UFUNCTION`s
  returning a USTRUCT) and the two least-sure `.ini` keys
  (`Build`, `bSkipEditorContent`). Stale pins refreshed
  (audit 3's + audit 4's + audit 5's docs 125 -> 126 commits /
  73 -> 75 headers/sources, the build guide 125 -> 126
  commits / sprint 44 -> 45, the Grok handoff forty-four ->
  forty-five, `echo_validate.py`'s build-guide pins 125 -> 126
  / sprint 44 -> 45, `cpp_validate.py`'s audit live-count
  checks 73 -> 75). See `Docs/cpp-packaging-stages.md`.
- ECHO-CODE-46: (done in code sprint 46) the QA triage + PIE
  checklist — the 567 QA cases in `Docs/qa-playtest.md` are
  all NOT RUN, and this sprint sorts them for Hunter's first
  laptop session instead of running any: `Kit/qa/qa-triage.json`
  (generated by `Kit/qa/gen_qa_triage.py` from the live QA doc)
  maps every case to offline-covered (39 — the validators that
  cover them, all run live this session), pie-only (473 — in
  13 ordered checklist steps, compile first, campaign walk
  last), or blocked (55 — weapon / NPC Blueprints, UMG
  widgets, VO recordings, a TTS hook, 4 hub mannequins, the
  rescue wrapper, 2 Hunter decisions). One real bug found by
  the triage work: the QA inventory itself undercounted —
  `echo_validate.py`'s inventory regex required two characters
  before the dash and silently dropped the 47 single-letter-
  prefix cases (I- / J- / H- / A- / R-), so every "520 QA
  cases" pin in the repo was wrong; the regex and the pin are
  now 567 (audit-5 doc, packaging doc, build guide, Grok
  handoff moved with it; historical per-sprint docs left as
  records). No Python or C++ gameplay bug was found — all six
  offline validators pass and all mock runs are 0 failures.
  See `Docs/qa-triage.md`.
- ECHO-CODE-47: (done in code sprint 47) the offline QA
  coverage expansion + the small blocked items — the save/load
  tranche goes offline (14 cases: SV-01..04, SV2-01..04,
  SV3-01..06, run live in `Content/Python/echo_kit/save_offline.py`
  `validate_save_offline()` in throwaway temp dirs, 0 errors;
  the autosave cases drive the arm + the write halves, since
  `save_shared()` needs the editor's Saved dir), the TTS engine
  hook (`UEchoTTSEngine`, owned by the game mode via
  `CreateDefaultSubobject`, found through `GetTTSEngine()`:
  the `{Kind, Text}` queue, `SanitiseLine` mirroring
  `accessibility.py tts_say`, `SpeakNext()` handing the front
  line to the bound `OnSpeakRequested` synth at the settings'
  rate — with no synth bound the line stays queued, the
  fallback; fed by the dialogue director's `OpenSession`
  (each offered choice as a subtitle line) and `FinishPick`
  (response + followup), and by the conversation session's
  `AdvanceConversation`; the narration captions are NOT
  enqueued — `accessibility.py NARRATION` has no C++ mirror
  yet), and the rescue director wrapper (`AEchoRescueDirector`,
  a placed actor found through the game mode's
  `GetRescueDirector()`, reading the generated
  `EchoRescueData` table — 3 quests, 11 beats, 13 triggers,
  4 checklist entries, 4 dialogue options, field-for-field
  against `rescue_anchors.py`; the rig gate, the in-order
  rule, the warn-flag finish, the ripple through the placed
  anchor director, the beat report to the game mode's
  `OnBeatCompleted`). The 4 hub mannequins (H-11) stay
  blocked — they are Hunter's laptop step in
  `hub_levels.NPCS`, not code. Counts move 39 / 473 / 55 ->
  53 offline-covered / 461 pie-only / 53 blocked (567
  total); the save PIE step is retired with count 0, R-06
  joins the anchors step, AC2-03 joins the audio step.
  `Kit/qa/gen_qa_triage.py` gains the 14 save entries, loses
  AC2-03 from BLOCKED, gains the AC2 -> audio step rule, and
  the R-06 QA-doc row changes from BLOCKED to NOT RUN (the
  one QA-doc status change this sprint). `cpp_validate.py`
  gains `validate_offline_coverage_classes()` (the save run
  live, the rescue table field-for-field, the rescue
  director, the TTS engine + call sites, the triage counts,
  the sprint doc, the closed-ticket check) and the triage
  counts pin moves to (53, 461, 53). See
  `Docs/cpp-offline-coverage.md`. (The narration captions
  were still not enqueued here — `accessibility.py` NARRATION
  had no C++ mirror yet; that mirror was built in code sprint
  48, ECHO-CODE-48, below.)
- ECHO-CODE-48: (done in code sprint 48) the NARRATION table
  mirror + the next offline tranche — the generated
  `FEchoNarrationData` table (47 captions, field-for-field
  against `accessibility.py` NARRATION, from
  `Kit/tools/gen_narration_data.py`), `UEchoTTSEngine::
  EnqueueNarration` (brackets stripped, then the same
  `SanitiseLine` + gate as every other line), the cinematic
  director's `FindTTSEngine` / `EnqueueNarrationForSubtitle`
  (called at all three subtitle-broadcast sites, so a
  cinematic's narration is queued ahead of the beat's
  subtitles), and the HUD's static `GetNarrationCaption`
  (resolves a subtitle beat to its caption text for the
  widget). The offline-covered QA count grows 53 -> 83 with
  the trials-deepening tranche (TD2-01..06, TD3-01..06,
  TD4-01..06, TD5-01..06, TD6-01..06, run live in
  `Content/Python/echo_kit/trials_deepening_offline.py`
  `validate_trials_deepening_offline()`, 0 errors); the
  trials PIE step drops 37 -> 7 cases. See
  `Docs/cpp-narration-offline.md`.
- ECHO-CODE-18: (done in code sprint 18) Chaos destruction
  (`UEchoDestruction`, owned by the set-piece director: the
  per-label `DestructionCollections` map, the
  `Destruction_<PieceId>` tag fallback, `CrumbleActiveClusters`,
  the fallback broadcast for the paper-tear ripple material;
  `"GeometryCollectionEngine"` added to `ECHO.Build.cs`), the
  convoy vehicles (`AEchoConvoyCar` / `AEchoHelicopter` — the
  mesh slots, Ram / Pit / MoveTo / HoverAt — driven by the
  chase through `SetVehicles`), and the four tool sounds now
  in `audio.py` (`S_FlareIgnition` / `S_FlareBurnLoop` /
  `S_SmokePop` / `S_SmokeHiss` — 77 SFX events now, the table
  regenerated by `gen_audio_data.py`; the audio director gains
  `PlaySfxLoopAttached` + `HasSfxSound`, and the tool effects
  play through the director with the four slots as fallback),
  see `Docs/cpp-destruction-vehicles.md`.
- ECHO-CODE-17: (done in code sprint 17) the 4 referenced
  sequences via `ULevelSequencePlayer`
  (`AEchoCinematicDirector::PlayReferencedSequence`, the asset
  per id in `ReferencedSequenceAssets`, the optional subtitle
  beat per id in `ReferencedSubtitleBeats`; `PlaySequence`
  routes EXISTING ids there; `"LevelSequence"` + `"MovieScene"`
  added to `ECHO.Build.cs`) and the music / lighting / sound
  wiring (`UEchoAudioDirector`, owned by the game mode: 41 music
  cues, 77 SFX events, 14 ambience beds, 5 ducking contexts
  generated from `audio.py` by `Kit/tools/gen_audio_data.py`;
  the cinematic director plays each sequence's `MusicCue` and
  stops it on restore; the set-piece director's light and sound
  events call into it — the 4 LevelSequence assets, the per-id
  sound assets, and the 14 light tags are still laptop /
  designer steps), see `Docs/cpp-sequences-audio.md`.
- ECHO-CODE-16: (done in code sprint 16) MRQ presets for the 29
  sequences (`FEchoMRQData`, generated from
  `cinematics.py MRQ_PRESET_SPECS` by `Kit/tools/gen_mrq_data.py`;
  `AEchoCinematicDirector::ApplyMRQPreset` applies the spec at
  play time and broadcasts `OnMRQPresetApplied` — the 29 preset
  *assets* are still laptop steps), the fall montage hook
  (`AEchoEnemy::FallMontage`, played first on incapacitation with
  the ragdoll / lying pose taking over when it ends), and the
  Niagara smoke hook (`UEchoToolEffects::SmokeNiagaraSystem`,
  Niagara first with the Cascade template as fallback; `"Niagara"`
  added to `ECHO.Build.cs`), see
  `Docs/cpp-mrq-montage-niagara.md`. The UMG layouts themselves,
  the **M_SightOutline** post-process material, the **P_Smoke**
  particle system, **NS_Smoke**, the 29 MRQ preset assets,
  **M_EnemyFall**, and the four tool sound assets are still
  laptop / designer steps.
- ECHO-CODE-14: (done in code sprint 14) the Timeline Sight
  visual + flare/smoke visuals + the GameInstance home +
  load-side checksum verification — `UEchoTimelineSightEffect`
  (grade via the follow camera's PostProcessSettings, no asset
  needed; focused interactable's custom-depth highlight; outline
  material hook, `SightOutlineMaterial`), the character's
  `GetTimelineSightIntensity` and the HUD's
  `OnTimelineSightIntensityChanged`, `UEchoToolEffects` (flare
  point light decaying over 30 s, smoke emitter from an assigned
  particle template) owned by the encounter director and driven
  from `ApplyFlare` / `ApplySmoke`, `UEchoGameInstance`
  (`PendingLoadMapName` / `ReturnAnchorId` / `ReturnMapName`,
  wired in `Config/DefaultEngine.ini`, the loader's statics now
  only the fallback), and `UEchoSaveLoader` verifying the SHA-256
  checksum on load (missing = legacy save, present-but-wrong =
  refused), see `Docs/cpp-visuals-gameinstance.md`. The UMG
  layouts themselves, MRQ presets, the **M_SightOutline**
  post-process material, and the **P_Smoke** particle system are
  still laptop / designer steps.
- ECHO-CODE-13: (done in code sprint 13) the dedicated pause
  menu + the C++ Python-save writer — `UEchoPauseMenu`
  (resume / save / settings / quit to title, Escape to close),
  `FEchoPlayerSettings` (mirroring `menus.py` PlayerSettings
  field for field, `ECHO_settings.json`), the game mode owning
  both menus with one shared pause rule (paused exactly while
  a menu is open) and the character's `PauseAction`, a
  self-contained SHA-256 (`FEchoSha256`), and
  `UEchoSaveLoader::WritePythonSave` (a UE save → a Python
  save-v6 JSON file with the correct canonical-JSON checksum,
  proven by a Python mirror that matches `json.dumps`
  byte-for-byte), see `Docs/cpp-pause-savewriter.md`. The UMG
  layouts themselves and MRQ presets are still laptop /
  designer steps. (The Timeline Sight visual effect,
  flare/smoke visuals, and the custom GameInstance subclass
  were still laptop steps here — they were built in code sprint
  14, ECHO-CODE-14, above.)
- ECHO-CODE-12: (done in code sprint 12) level loading for
  anchor maps + the four set-piece state machines —
  `UEchoLevelLoader` (jump + load in one call reusing the
  manager's gates, post-jump map load without re-gating, return
  to the previous anchor, load-started / load-finished
  delegates, cross-level state (GameInstance home since code
  sprint 14 — the process-lifetime statics are only the fallback
  now)) owned by the time-travel manager (`LevelLoader`,
  `bLoadLevelOnJump`), the
  game mode's `TravelToAnchor` / `GetTimeTravelManager` /
  `GetSetPieceDirector`, and `UEchoPortalSurge` /
  `UEchoBreachRun` / `UEchoTermiteWatch` / `UEchoLockHold`
  (the `setpieces.py` machines ported exactly, owned by the
  set-piece director, reset on `PlayPiece`, failing their piece
  on a reset), see `Docs/cpp-levels-statemachines.md`. The UMG
  loading-screen layout itself is still a laptop / designer step.
  (The custom GameInstance subclass for the loader's cross-level
  state was still a laptop step here — it was built in code
  sprint 14, ECHO-CODE-14, above.)
