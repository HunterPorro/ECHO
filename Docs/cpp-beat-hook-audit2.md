# ECHO C++ — beat hook wiring + second compile-readiness audit (ECHO-CODE-22)

Code sprint 22, Nov 22, 2026. Two pieces: (1) wire sprint 21's
`AEchoGameMode::OnBeatCompleted` into every C++ director, so a beat
completed in C++ actually marks the save and fires the autosave
check; (2) a second full-module compile-readiness audit, because
sprint 19's audit is stale — sprints 20 and 21 added new classes
(`UEchoSoundMix`, `UEchoPaperTearRipple`) and touched the audio
director, destruction, convoy vehicles, game mode, and save game.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§4), which is now the single
first-compile list for the module (it supersedes
`Docs/cpp-compile-readiness.md` §3; that doc stays as the sprint-19
record).

**Current state:** 103 total commits (102 Cooper + Hunter's initial
repo commit), tree clean, `Source/ECHO/` 43 headers / 43 sources. No
gameplay counts changed (wiring + audit sprint, not content):
1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72
encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces,
54 anchors, 520 QA cases all NOT RUN.

## 1. The beat hook — what each director now calls, and when

Every director reports a finished beat through one private helper,
`ReportBeatCompleted(FName BeatId)`, which null-guards the game mode
(the level may run the template game mode, or no game mode at all in
a test harness) and NAME_None-guards the beat, then calls the game
mode's `OnBeatCompleted`. The helper is the same shape in all four
places — `GetWorld()`, `Cast<AEchoGameMode>(World->
GetAuthGameMode())`, call — the exact pattern `FindAudioDirector`
already uses in the cinematic and set-piece directors, so the wiring
introduces no new API shape. A failed autosave never fails the beat:
`OnBeatCompleted` returns void, and `SaveToSlot`'s failure is a log,
not an exception. The report always runs **after** the director's own
state change and broadcast, so listeners see the finish first and the
save update second.

| Director | Call sites | Beat reported |
|---|---|---|
| `AEchoEncounterDirector` | `MarkBeatComplete()`; `CheckWaveCleared()` stealth branch; `CheckWaveCleared()` final-wave branch | `CurrentSpec.CheckpointBeat` |
| `AEchoCinematicDirector` | `FinishSequence()`; `SkipSequence()` (data-driven only) | `CurrentSpec.Beat` |
| `AEchoSetPieceDirector` | `FinishPiece()` | `CurrentSpec.Beat` |
| `ATimeTravelManager` | `RequestTimelineShift()` on success | `SourceBeat` (when given) |

### 1.1 Encounter director

`MarkBeatComplete()` only cleared the encounter's own state before
this sprint — a beat completed through the encounter director alone
never autosaved, which is exactly the gap sprint 21 named. It now
also reports `CurrentSpec.CheckpointBeat`. The two wave-clear paths
in `CheckWaveCleared` report the same beat: the stealth branch (one
agent, one wave) and the final-wave branch. The next-wave branch
does not report — the encounter is not over, another wave spawns.

Double reporting cannot happen through these three sites: every one
of them is guarded by `EncounterState == Active`, and the first one
to run moves the state to `Cleared`, so the other two return early.
A re-mark would be harmless anyway — `UEchoSaveGame::
MarkBeatComplete` is a `TSet` add, and the autosave would just
re-write the same slot.

One new include: `EchoEncounterDirector.cpp` now includes
`EchoGameMode.h` (after `EchoEnemy.h`, alphabetical). No include
cycle: `EchoGameMode.h` includes only `CoreMinimal.h`,
`GameFramework/GameModeBase.h`, `EchoSettings.h`, and
`EchoTimelineTypes.h`, and nothing in that chain includes the
encounter director's header.

10 of the 72 encounters have no checkpoint beat (`NAME_None` — the
10 oldest encounters, which predate the checkpoint data). The
NAME_None guard in the helper is load-bearing for them: without it
the director would mark a nameless beat complete on the save.

### 1.2 Cinematic director

`FinishSequence()` reports `CurrentSpec.Beat`, captured before the
restore (like `FinishedId` — the restore does not clear
`CurrentSpec` today, but the beat belongs to the sequence that just
played, not to whatever plays next). `SkipSequence()` reports the
same beat for a data-driven sequence: the Python directors' `skip()`
marks the beat complete and advances, so the C++ skip reports it
too. The skipped beat is captured before the restore, like
`SkippedId`.

A skipped or finished **referenced** sequence reports nothing — see
§2.1.

### 1.3 Set-piece director

`FinishPiece()` reports `CurrentSpec.Beat`, captured before the
restore (like `FinishedId`). All 16 pieces carry a Beat in the
generated table (verified: 16 `Piece.Beat =` assignments in
`EchoSetPieceData.cpp`), so this always reports in practice; the
NAME_None guard is for a hand-built spec only.

`FailPiece()` and `StopPiece()` deliberately report nothing: a fail
resets the piece to its checkpoint beat, it does not complete the
beat, and a stop is not a finish.

### 1.4 Time-travel manager

`RequestTimelineShift()` reports `SourceBeat` on success, after the
shift is applied and `OnTimelineShifted` fires — so the autosave
that fires for a checkpoint source beat (e.g. B12, J17.4) persists
the post-shift save (erased quests, headache, new state). The
director that called the shift already completed the beat through
its own path, so this is a re-mark (a `TSet` add) plus the autosave
trigger. When the caller gave no source beat (`NAME_None`, the
default), nothing is marked and the shift still stands.

An anchor jump deliberately reports nothing — see §2.2. `TouchFixedPoint`
reports nothing either: a snap-back is a failure, not a completion.

### 1.5 What the wiring covers end to end

The game mode's own entry points (`PlayCinematic`,
`PlaySetPiece`, `PlaySetPieceForBeat`) delegate to these directors,
so they are covered by the directors' reporting. The encounter
director's spider / elevator handoff is covered twice over, and
consistently: the set piece it hands to reports the piece's Beat,
and the encounter's own `MarkBeatComplete` reports the
CheckpointBeat — and `FindPieceForBeat` matches a piece by
`spec.Beat == BeatId`, so the two are the same beat.

## 2. The two deliberate non-reports

The task's shorthand was "timeline shift/jump completed" and
"cinematic finished/skipped" without qualification. The data does
not support a beat for two of those paths, and inventing one would
corrupt the save — so these two report nothing, stated plainly here
instead of silently guessed.

### 2.1 Referenced sequences have no beat in the data

`FEchoExistingSequence` (the 4 referenced sequences —
`LS_Prologue_Unveiling`, `LS_Trial1_Shift`, `LS_Trial1_Flythrough`,
`LS_Ripple_Demo`) carries no `Beat` field: `cinematics.py`
`EXISTING` holds only map / built_by / frames / note, and
`CINE_META` does not cover them. The Python runtimes do not play
any of them inside a named beat either (only a comment in
`trial1.py` ties the shift sequence to the B11 staging). The likely
beats — P03 for the unveiling, B11 for the Trial 1 shift — are a
designer decision, not data. Marking a guessed beat could satisfy a
shift gate early (B11 is the S1 gate), so the director reports
nothing rather than guessing. The level that plays a referenced
sequence reports its own beat through the game mode's
`OnBeatCompleted` when it knows which beat it is. The comment on
`HandleReferencedSequenceFinished` says this in the code.

### 2.2 An anchor jump completes no beat

`time_travel.py jump()` only adds headache and the
`travelled_<anchor>` flag — it completes no beat, and no anchor
spec carries a beat. Reporting the anchor id as a "beat" would put
a non-beat id (`A2`, `H1`) into `CompletedBeats` on the save.
The anchor chapter's arrival beat (A2B.1, H1B.1, …) belongs to that
chapter's director, which reports it through its own path when
built. If Hunter wants a jump itself to autosave, the clean options
are (a) the anchor chapter's director reports its arrival beat on
arrival (the honest path — it is a real beat), or (b) the jump
takes an explicit beat parameter from level code. Neither is built
here; the manager does not invent one.

## 3. The audit — method and findings

### 3.1 Method

Three passes, in order — the same method as sprint 19, re-run
against the current tree:

1. **Mechanical scan** (`/tmp/echo_audit22.py`, run against the
   committed tree — not kept in the repo, it is a one-off audit
   harness like sprint 19's): every `.h` has a matching `.cpp`
   and vice versa; every `.cpp` includes its own header first;
   `GENERATED_BODY()` present for every `UCLASS`/`USTRUCT`/
   `UINTERFACE`; every `UFUNCTION` declaration matched to a
   `ClassName::` definition and vice versa (skipping
   `BlueprintImplementableEvent` and interface functions);
   every dynamic multicast delegate's `Broadcast` arg count
   matched to its declaration; every `AddDynamic` /
   `RemoveDynamic` binding matched to a `UFUNCTION` handler;
   brace/paren/bracket balance with a proper scanner (block
   comments, then line comments, then strings, then char
   literals). Raw output: 70 findings. All 70 are false
   positives from the scanner's simplifications (see §3.2) —
   the real findings are §3.3 (none are compile bugs).
2. **Manual re-check of the sprint 19, 20, and 21 flagged lines.**
   Every "lines to check first" entry in
   `Docs/cpp-compile-readiness.md` (§3, sprint 19),
   `Docs/cpp-mix-ripple-rotor.md` (§6, sprint 20), and
   `Docs/cpp-director-hooks.md` ("Lines to check first",
   sprint 21) was re-read against the current code and marked
   resolved / still open (see §3.4). The new sprint-20 classes
   (`EchoSoundMix`, `EchoPaperTearRipple`) and the touched files
   (audio director, destruction, convoy vehicles, game mode,
   save game) were read in full. Where a line could be settled
   by reading the code (counts, uniqueness, signatures, include
   presence), it was settled here; where it needs UBT/UHT, it
   stays open and lands in the consolidated list in §4.
3. **Cross-file API grep + doc-pin sweep.** Every function the
   new wiring calls from another file (`OnBeatCompleted`,
   `GetAuthGameMode`, `IsNone`) was grepped for its
   declaration — all exist with the exact name/signature. The
   new `ReportBeatCompleted` declarations (4) match their
   definitions (4), and all 8 call sites resolve to them.
   Every doc pin on commit counts was re-checked against the
   live tree (see §3.3).

### 3.2 Scanner false positives (no change — documented so the next audit does not re-litigate them)

- **55× "declares X with no definition"** — every one is a
  `UFUNCTION` defined **inline in the header** (`GetCurrentMusicCue`,
  `IsPlayingReferencedSequence`, `GetAudioDirector`,
  `IsSaveMenuOpen`, `GetDifficulty`, `IsFlashlightOn`,
  `IsFollowing`, `GetSpeed`, `GetPaperTearRipple`,
  `GetActiveSmokeClouds`, `IsAlive`, `GetFocusedInteractable`,
  `IsRippling`, `IsPatrolling`, `GetDestruction`, `HasMix`,
  `GetMachineId`, `GetIntensity`, `GetActiveFlareVisuals`, and
  35 more of the same shape). Inline definitions need no `.cpp`
  body. Verified by reading a sample of 21; the rest follow the
  identical `Type Name() const { return Member; }` shape.
- **14× "defines X with no header declaration"** — every one is
  a **call site**, not a definition: `::StaticClass` (the
  sprint-19 §2.4 [D] class — `AEchoWeapon::StaticClass`,
  `UMaterialInstanceDynamic::Create`, `ACineCameraActor::
  StaticClass`), `ULevelSequencePlayer::CreateLevelSequencePlayer`,
  `AEchoWeapon::FindWeaponData`, `AEchoEncounterDirector::
  FindOwningDirector` (×2), `UEchoSaveMenu::GetSlotFilePath`
  (×2). The three real cross-file definitions sprint 19
  surfaced (`AEchoWeapon::FindWeaponData`, `AEchoEncounterDirector::
  FindOwningDirector`, `UEchoSaveGame::GetSlotFilePath`) all still
  have declarations in their own headers — verified by grep.
- **[gen] `EchoInteractableInterface.h`: 1 U-macro vs 2
  `GENERATED_BODY()`** — correct: an interface has both a
  `UINTERFACE` and a `UCLASS`, each with its own
  `GENERATED_BODY()` (sprint 19 §2.4 [A]).
- **Zero findings** in the [pair], [first], [fwdval], [deleg],
  [dyn], and [bal] categories: all 43 header/source pairs match,
  every `.cpp` includes its own header first, no forward-declared
  type is used by value, every delegate broadcast matches its
  declaration's arg count, every `AddDynamic` / `RemoveDynamic`
  binding names a declared `UFUNCTION`, and all 86 C++ files
  balance at 0.

### 3.3 What the audit found and fixed

**No new real compile bugs.** The sprint-19 fixes are still in
place, verified by reading (not by trusting the old doc):

- `EchoAudioDirector.cpp:157` — `PlaySoundAtLocation(World,
  Sound, Location, FRotator::ZeroRotator,
  GetSfxVolumeFactor())` (was :151; the line moved when sprint 20
  added the SoundMix creation). The pre-fix 4-argument call is
  gone.
- `EchoCombatComponent.cpp` still includes
  `GameFramework/DamageType.h` (checked by `cpp_validate.py`,
  which runs green).
- `EchoEncounterDirector.cpp` still does **not** include the
  unused `EchoPatrolData.h` (checked by `cpp_validate.py`).

**One stale doc pin (fixed):** `Docs/UNREAL-BUILD-GUIDE.md:10`
said "after code sprint 20: 101 local commits" — the tree was
already at 102 after sprint 21. Now 103 after this sprint, and
the header names sprint 22. `Docs/GROK-HANDOFF.md` gains
sprint 22 in its sprint list ("all twenty" → "all twenty-two"
with the two new entries named). `Docs/cpp-module.md` gains the
ECHO-CODE-22 ticket entry.

### 3.4 Per-sprint flagged-line status

"Resolved" means settled by reading the current code. "Still open"
means it needs UBT/UHT on Hunter's laptop and is in §4 (or noted
as a runtime/PIE check, not a compile risk). Sprint 19's §5 already
covers sprints 1–18; this section covers only 19, 20, and 21.

- **Sprint 19 (consolidated 12, §4 of that doc):** #1
  `FString(1, ANSICHAR)` — still open (§4 #1, now at
  `EchoSaveLoader.cpp:294` and `:299`). #2 `Payload->Values.Add`
  — still open (§4 #2, still `:738`). #3 `PlaySoundAtLocation`
  fix — **still fixed** (§3.3; verify the fix compiles). #4
  `TMap<FName, TObjectPtr<...>>` UPROPERTYs — still open
  (§4 #4; the four sites are unchanged). #5 static `FName`
  definitions in `EchoLevelLoader.cpp:19–21` — still open as a
  check; the definitions match the header declarations at
  `EchoLevelLoader.h:198–200`. #6 sight post-process members +
  `AddOrUpdateBlendable` — still open (§4 #5; the blendable call
  is at `EchoTimelineSightEffect.cpp:222`). #7
  `CreateLevelSequencePlayer` + playback-settings fields — still
  open (§4 #6; the call is unchanged by this sprint). #8
  `SpawnSystemAtLocation` 9 args — still open (the call at
  `EchoToolEffects.cpp:127` still passes 9 args in the documented
  order). #9 state-machine `UFUNCTION` overrides + `FString&`
  out param — still open. #10 `TSet<FName>` / `TMap<FName,
  int32>` UPROPERTYs — still open (`EchoSaveGame.h` now has
  five `TSet<FName>` members and two `TMap<FName, int32>`
  members). #11 out-ref params on `UFUNCTION`s — still open
  (the three headers still carry them). #12 fall montage hook —
  still open (§4 #12; `AddDynamic` / `RemoveDynamic` still
  present in `EchoEnemy.cpp:187` / `:208`).
- **Sprint 20 (12 items, `Docs/cpp-mix-ripple-rotor.md` §6):**
  #1 `SoundMix->SoundClassEffects` public and writable — still
  open (§4 #3). #2 `FSoundClassAdjuster` field names —
  still open (§4 #3, merged with #1: the member and the field
  names are one API surface). #3 `PushSoundMixModifier` /
  `PopSoundMixModifier` signatures + pop-then-re-push — still
  open (§4 #10; the pop-then-push in `ApplyDuckingContext` is
  load-bearing if the engine ignores a re-push of an
  already-pushed mix). #4 `CreateDefaultSubobject<UEchoSoundMix>`
  on the audio director — still open (also-watch cluster; now
  8 such sites, see §4). #5
  `CreateDefaultSubobject<UEchoPaperTearRipple>` on the
  destruction hook — still open (same cluster). #6
  `TArray<FName> RippleLabels` initializer list in the header
  — still open (§4 #9, at `EchoDestruction.h:193`). #7 timer
  binding to `AdvanceRipple` — the handler is `UFUNCTION()`
  (`EchoPaperTearRipple.h:130–131`), which is what the binding
  needs; the `SetTimer` member-pointer overload itself is
  standard, so this is **resolved as far as reading can take
  it** and drops off the list (it stays a runtime check only
  in the sense that the timer must actually fire in PIE).
  #8 `Mesh->GetNumMaterials()` on a `UPrimitiveComponent` —
  **resolved by reading**: `GetNumMaterials()` and
  `SetMaterial()` are both `UPrimitiveComponent` methods in
  5.x, and the Timeline Sight effect's
  `GetComponents<UPrimitiveComponent>` is the same shape.
  #9 `UMaterialInstanceDynamic::Create(RippleMaterial, this)`
  — **resolved by reading**: the same call as the Timeline
  Sight effect's outline instance, which sprint 14 already
  verified. #10 `SpawnSystemAttached` 8-arg order — **resolved
  by reading against the documented 5.8 order** (system,
  component, socket, location, rotation, location type,
  `bAutoDestroy`, `bAutoActivate` — the call at
  `EchoConvoyVehicles.cpp:159` passes exactly those, in that
  order). #11 `SetFloatParameter` on `UNiagaraComponent` —
  **resolved by reading**: the method exists on
  `UNiagaraComponent`; what stays open is only the behaviour
  question (whether a system with no `RotorSpeed` parameter
  ignores the set silently), which is a PIE check, not a
  compile risk. #12 `TObjectPtr<UNiagaraSystem>` /
  `TObjectPtr<UNiagaraComponent>` with only forward
  declarations — still open (cluster; the declarations are at
  `EchoConvoyVehicles.h:48–49`).
- **Sprint 21 (12 items, `Docs/cpp-director-hooks.md`):** #1
  plain `double` member — still open (§4 #8, at
  `EchoGameMode.h:438`). #2 the `private:` section after
  `protected:` — still open (the layout is at
  `EchoGameMode.h:427` `protected:` / `:432` `private:`).
  #3 `HAL/PlatformTime.h` + `FPlatformTime::Seconds()` —
  still open (include at `EchoGameMode.cpp:20`, calls at
  `:266` and `:283`). #4 `static_cast<float>` double-to-float
  narrowing — still open (at `:277`, the only `AddPlaytime`
  caller left — the per-tick accrual is gone, verified by
  grep). #5 static local `TSet<FName>` initializer list —
  still open (§4 #7, at `EchoGameMode.cpp:294`; the same shape
  as the `DoubleTrustQuests` set in `EchoSaveGame.cpp:66`).
  #6 `RecordSessionPlaytime()` called from `SaveToSlot` and
  `WritePythonSaveToSlot` — still open (calls at `:378` and
  `:623`; neither caller is const). #7
  `ResetSessionPlaytimeClock()` on every path that assigns
  `CurrentSave` — still open (calls at `:257`, `:343`,
  `:355`, `:361`, `:413`, plus the definition at `:281`).
  #8 `FName == TEXT(...)` in `GetTrustGateThreshold` — still
  open (at `EchoSaveGame.cpp:94` / `:98`). #9 static
  `UFUNCTION(BlueprintCallable, BlueprintPure)` on a
  `USaveGame` — still open (also-watch). #10 static
  `UFUNCTION(BlueprintCallable, BlueprintPure)` on the game
  mode — still open (also-watch; the declaration is at
  `EchoGameMode.h:118`). #11 `SaveToSlot(TEXT("autosave"))`
  with the default `UserIndex = 0` — still open (at
  `EchoGameMode.cpp:318`). #12 the removed per-tick accrual —
  **resolved**: grep confirms `AddPlaytime` has exactly one
  caller left (`RecordSessionPlaytime`, `:277`), and nothing
  else in the module called into the old accrual.

## 4. Consolidated ranked list — lines to check first on Hunter's laptop

Merged from sprints 19, 20, and 21, de-duplicated, re-verified
against the current files. Ranked by likelihood of breaking the
first compile. This is the single first-compile list now — it
supersedes `Docs/cpp-compile-readiness.md` §3. Items marked
RESOLVED in §3.4 are not repeated here.

1. **`EchoSaveLoader.cpp:294` / `:299` — `FString(1,
   static_cast<ANSICHAR>(Buffer[0]))`.** (Sprint 19 #1.) The
   `(count, char)` `FString` constructor with an `ANSICHAR`
   widened to `TCHAR` — the single most likely first error.
   Fallback: `FString::Chr(Buffer[0])`.
2. **`EchoSaveLoader.cpp:738` — `Payload->Values.Add(Pair.Key,
   Pair.Value)`.** (Sprint 19 #2.) `FJsonObject::Values` is a
   public `TMap<FString, TSharedPtr<FJsonValue>>` in UE 5.x, so
   this should hold — but direct map writes into a JSON object
   are the unusual part. If UBT rejects it, build the object
   through `SetStringField` / `SetObjectField` instead.
3. **`EchoSoundMix.cpp` — `SoundMix->SoundClassEffects` (the
   `TArray<FSoundClassAdjuster>` member on `USoundMix`) and the
   `FSoundClassAdjuster` fields set here (`SoundClass`,
   `VolumeAdjuster`, `PitchAdjuster`).** (Sprint 20 #1/#2.)
   Confirm the member is public and writable at runtime, the
   field names in 5.8, and whether the struct needs
   `VoiceCenterChannelVolumeAdjuster` / `bApplyToChildren` set
   explicitly or defaults hold. New since sprint 19, and the
   least-verified API surface in the module — hence #3.
4. **The `TMap<FName, TObjectPtr<...>>` UPROPERTYs with only a forward
   declaration of the value type.** (Sprint 19 #4.)
   `EchoAudioDirector.h` (`MusicCueSounds` / `SfxSounds` /
   `AmbienceSounds` — `USoundBase`),
   `EchoCinematicDirector.h` (`ReferencedSequenceAssets` —
   `ULevelSequence`), `EchoDestruction.h`
   (`DestructionCollections` — `UGeometryCollectionComponent`).
   Plain `TObjectPtr` UPROPERTYs with forward declarations are
   the module-wide pattern and UHT accepts them; the `TMap`
   value form is the one to watch. If UHT complains, add the
   full include to the header (`Sound/SoundBase.h`,
   `LevelSequence.h`,
   `GeometryCollection/GeometryCollectionComponent.h`).
5. **`EchoTimelineSightEffect.cpp` — `SightCamera->PostProcessSettings`
   members (`ColorSaturation` / `FilmGrainIntensity` /
   `VignetteIntensity` / `WhiteTemp` + the `bOverride_*` flags) and
   `SightCamera->AddOrUpdateBlendable(SightOutlineInstance)`
   (at `:222`).** (Sprint 19 #6.) The member names are the thing
   to verify against `PostProcessSettings` in 5.8; the blendable
   must be a `UMaterialInterface`.
6. **`EchoCinematicDirector.cpp:229–239` —
   `ULevelSequencePlayer::CreateLevelSequencePlayer(this,
   SequenceAsset, Settings, SequenceActor)` and the
   `FMovieSceneSequencePlaybackSettings` fields (`bAutoPlay`,
   `PlayRate`, `bDisableMovementInput`, `bDisableLookAtInput`,
   `bHidePlayer`, `bHideHud`).** (Sprint 19 #7.) Argument order
   and field names to confirm in 5.8.
7. **`EchoGameMode.cpp:294` — `static const TSet<FName>
   CheckpointBeats = { TEXT(...) ... }`.** (Sprint 21 #5.) A
   static local `TSet` built from an initializer list (same shape
   as the `DoubleTrustQuests` set in `EchoSaveGame.cpp:66`,
   which sprint 7 already flagged — if UBT rejects it, use a
   static `TArray<FName>` and a `Contains` check).
8. **`EchoGameMode.h:438` — `double SessionPlaytimeStartSeconds =
   0.0;` as a plain (non-UPROPERTY) member on a `UCLASS`.**
   (Sprint 21 #1.) Plain members are legal, but confirm UHT
   does not complain about a `double` member without a property
   specifier.
9. **`EchoDestruction.h:193` — the `TArray<FName> RippleLabels`
   member with an initializer list in the header (`= {
   FName(TEXT(...)), FName(TEXT(...)) }`).** (Sprint 20 #6.)
   Confirm the default member init holds for a `UPROPERTY`
   array.
10. **`EchoSoundMix.cpp` — `UGameplayStatics::PushSoundMixModifier(World, SoundMix)`
    and `PopSoundMixModifier(World, SoundMix)`.** (Sprint 20 #3.)
    Confirm the 5.8 signatures take the world context object
    first, and that popping then re-pushing the same mix is the
    way to re-apply edited adjusters — if the engine ignores a
    re-push of an already-pushed mix, the pop-then-push in
    `ApplyDuckingContext` is load-bearing.
11. **Out-ref params on `UFUNCTION`s.** (Sprint 19 #11.)
    `EchoSaveLoader.h` — static `UFUNCTION`s with `bool&
    bOutSuccess` + `FString& OutError` alongside a return value;
    `EchoCharacter.h` — `FindMantleTarget(FVector&
    OutStandLocation, float& OutLedgeHeight)`; `EchoGameMode.h` —
    `GetChapterEntry(FName, FEchoChapterEntry& OutEntry)`. UHT
    should generate out pins for these; if it complains, mark the
    params `UPARAM(ref)` or drop the `UFUNCTION`.
12. **`EchoEnemy.h` / `EchoEnemy.cpp` — the fall montage hook.**
    (Sprint 19 #12.) `AnimInstance->Montage_Play(FallMontage)`,
    `OnMontageEnded.AddDynamic(this,
    &AEchoEnemy::HandleFallMontageEnded)` with the `(UAnimMontage*,
    bool)` signature, the matching `RemoveDynamic`, and
    `UPROPERTY() TObjectPtr<UAnimMontage> FallMontage` with only a
    forward declaration in the header.

Also watch (one notch below the twelve): the `CreateDefaultSubobject`
cluster for plain `UObject` subobjects — `UEchoLevelLoader`
(sprint 12 #6), `UEchoToolEffects` (sprint 14 #10),
`UEchoDestruction` (sprint 18 #10), `UEchoConvoyChase` + the four
state machines (sprint 10 #11, 12 #10), and now `UEchoSoundMix`
(sprint 20 #4) and `UEchoPaperTearRipple` (sprint 20 #5) — the same
shape in eight places, so it compiles or breaks everywhere at once;
the `static UFUNCTION(BlueprintCallable, BlueprintPure)` question
(sprint 21 #9/#10 — `GetTrustGateThreshold` on the save game,
`IsAutosaveCheckpointBeat` on the game mode); the `private:` after
`protected:` layout in `EchoGameMode.h` (sprint 21 #2); and the new
sprint-22 `ReportBeatCompleted` helpers — they reuse the exact
`Cast<AEchoGameMode>(World->GetAuthGameMode())` shape `FindAudioDirector`
already uses in the same files, including in `const` methods, so
they introduce no new API shape (the one new thing is the
`#include "EchoGameMode.h"` in `EchoEncounterDirector.cpp`, which
has no include cycle — see §1.1).

## 5. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_DialogueChoice`, `WBP_PauseMenu`) — a designer/laptop
  step. No widget exists yet to call
  `IsTrustGatedChoiceAvailable`; the C++ side only answers the
  per-option query.
- The `M_SightOutline` material; the `P_Smoke` particle system;
  the `NS_Smoke` Niagara system; `M_EnemyFall`; the 29 MRQ
  preset assets; the 4 LevelSequence assets; the
  geometry-collection assets; the `BP_Convoy` / `BP_RamCar` /
  helicopter meshes; the four tool `.ogg` files; the
  `M_ECHO_Mix` SoundMix asset; `M_RippleTear`;
  `NS_RotorWash`.
- The C++ dialogue director exists since code sprint 23
  (`AEchoDialogueDirector` — see
  `Docs/cpp-dialogue-director.md`): it owns the sessions and
  reports through `OnBeatCompleted`, and the choice list lives
  in the Python directors (`dialogue.py DIALOGUE`) as the
  generated dialogue table. The C++ side also answers "is this
  option offered at this save's trust?"
- The C++ beat directors beyond the four wired here exist now:
  the quest / anchor / historic / trials directors (code
  sprints 24–27 — see `Docs/cpp-quest-director.md`,
  `Docs/cpp-anchor-director.md`,
  `Docs/cpp-historic-director.md`,
  `Docs/cpp-trials-director.md`), so their beats complete (and
  autosave) through `OnBeatCompleted`, not through the Python
  `complete_beat` + `save_shared` path.

## 6. First-compile steps for the laptop

1. Pull all 103 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on Hunter's
   go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list in §4 top-down — start with §4 #1
   (`FString(1, ANSICHAR)`) and #2 (`Payload->Values.Add`), then
   the SoundMix member/fields (#3), then the `TMap` UPROPERTYs
   (#4), then the sight post-process members (#5) and the
   sequence-player call (#6).
4. If UBT reports a missing module, enable the plugin first
   (Niagara and Geometry Collection are already enabled in the
   `.uproject`; LevelSequence/MovieScene ship with Sequencer).
5. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays the
   fallback until then).
6. PIE-test the beat hook: clear an encounter whose checkpoint
   beat is an autosave checkpoint (e.g. the encounter on B12) —
   the autosave slot must hold a save at that beat. Clear a
   non-checkpoint encounter — the autosave slot must be
   untouched. Finish a data-driven cinematic (e.g. the funeral,
   R02) — the save's `CompletedBeats` must contain R02. Skip
   the same cinematic — same result. Play a referenced sequence
   (the gala unveiling) — no beat is marked (see §2.1) and the
   game must not crash on the missing report. Jump to an anchor
   — no beat is marked (see §2.2), the `travelled_<anchor>`
   flag is set, headache +30. Shift with a source beat (B12 →
   S1) — the beat is marked and the autosave fires.
7. PIE-test every flow in the sprint docs' "Still needs the laptop"
   sections and all 520 QA cases in `Docs/qa-playtest.md` (all NOT RUN).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No
push (no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
