# ECHO C++ — full-module compile-readiness audit (ECHO-CODE-19)

Code sprint 19, Nov 22, 2026. Eighteen sprints of uncompiled C++ is a lot
of surface for UBT/UHT to trip on, so this sprint is the pass that makes
the first compile on Hunter's laptop as smooth as possible. Nothing here
has been compiled anywhere — there is no Unreal toolchain on this VM —
and nothing in this document claims otherwise. What it does claim is
that every file was read from disk, every cross-file call was checked
against its declaration, every flagged line from sprints 1–18 was
re-checked against the current code, and two real compile bugs were
found and fixed (see §2).

**Current state:** 100 total commits (99 Cooper + Hunter's initial repo
commit), tree clean, `Source/ECHO/` 41 headers / 41 sources. No gameplay
counts changed (audit sprint, not content): 1,072 beats (1,124 in data),
1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29
cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN.

## 1. Method

Three passes, in order:

1. **Mechanical scan** (`/tmp/echo_audit.py`, run against the committed
   tree — not kept in the repo, it is a one-off audit harness): every
   `.h` has a matching `.cpp` and vice versa; every `.cpp` includes its
   own header first; `GENERATED_BODY()` present for every
   `UCLASS`/`USTRUCT`/`UINTERFACE`; every forward-declared type used
   in a `UPROPERTY` listed; every `UFUNCTION` declaration matched to a
   `ClassName::` definition and vice versa; every dynamic multicast
   delegate's `Broadcast` arg count matched to its declaration; every
   `AddDynamic` binding matched to a `UFUNCTION` handler; every project
   `#include` checked for whether any type it declares is used in the
   file; brace/paren/bracket balance with a proper scanner (block
   comments, then line comments, then strings, then char literals).
   Raw output: 141 findings. Most were false positives from the
   scanner's simplifications (see §4) — the real findings are §2.
2. **Manual re-check of all 18 sprints' flagged lines.** Every "lines
   to check first" entry in `Docs/cpp-module.md`, `Docs/cpp-combat.md`,
   `Docs/cpp-ai.md`, `Docs/cpp-save-converter.md`, `Docs/cpp-failstate.md`,
   `Docs/cpp-movement.md`, `Docs/cpp-timetravel.md`,
   `Docs/cpp-tools-companions.md`, `Docs/cpp-anchor-jump.md`,
   `Docs/cpp-cinematics.md`, `Docs/cpp-hud-menus.md`,
   `Docs/cpp-levels-statemachines.md`, `Docs/cpp-pause-savewriter.md`,
   `Docs/cpp-visuals-gameinstance.md`, `Docs/cpp-polish-sprint15.md`,
   `Docs/cpp-mrq-montage-niagara.md`, `Docs/cpp-sequences-audio.md`,
   and `Docs/cpp-destruction-vehicles.md` was re-read against the
   current code and marked resolved / still open / changed meaning
   (see §5). Where a line could be settled by reading the code
   (counts, uniqueness, signatures, include presence), it was settled
   here; where it needs UBT/UHT, it stays open and lands in the
   consolidated list in §3.
3. **Cross-file API grep + doc-pin sweep.** Every function called from
   another file (`FindAudioDirector`, `GetSlotFilePath`,
   `GetTimelineSightIntensity`, `SetVehicles`, `PlaySfxLoopAttached`,
   `HasSfxSound`, `CrumbleActiveClusters`, `FindWeaponData`,
   `FindOwningDirector`, `FEchoSha256::HashString` / `ShortHash`) was
   grepped for its declaration — all exist with the exact
   name/signature. Every doc pin on commit counts and SFX counts was
   re-checked against the live tree.

## 2. What the audit found and fixed

### 2.1 Two real compile bugs (fixed in this sprint)

**Bug 1 — `EchoAudioDirector.cpp:151`: `PlaySoundAtLocation` passed a
float where UE 5.8 expects a `FRotator`.** The call was
`UGameplayStatics::PlaySoundAtLocation(World, Sound, Location,
GetSfxVolumeFactor())`. The 5.8 signature is `PlaySoundAtLocation(
const UObject* WorldContextObject, USoundBase* Sound, FVector Location,
FRotator Rotation = FRotator::ZeroRotator, float VolumeMultiplier = 1.f,
...)` — there is no overload that takes a volume as the fourth
argument, and `float` does not implicitly convert to `FRotator`, so
this was a hard compile error. Fixed by inserting
`FRotator::ZeroRotator` before the volume. The two sibling calls in
`EchoToolEffects.cpp` (`PlaySoundAtLocation(World, FlareIgnitionSound,
Location)` and the smoke-pop one) pass only three arguments and were
already correct. This closes sprint 17's flagged item 12.

**Bug 2 — `EchoCombatComponent.cpp:360`: `UDamageType::StaticClass()`
with no `DamageType.h` include.** The file used `UDamageType::
StaticClass()` in the `ApplyDamage` call but included no header that
declares the full `UDamageType` type (`Kismet/GameplayStatics.h`
declares `ApplyDamage` but its `DamageType.h` inclusion could not be
verified from this VM, and sprint 2's own flagged item 9 already
called this out as the fix-if-needed). Fixed by adding
`#include "GameFramework/DamageType.h"`. One line, no behaviour
change. This closes sprint 2's flagged item 9.

### 2.2 One genuinely unused include (removed)

`EchoEncounterDirector.cpp` included `EchoPatrolData.h` but uses no
symbol from it — no `FEchoPatrolRoute`, no `FEchoPatrolData`, only a
comment mentioning a patrol route. The director header does not
include it either, so nothing in the translation unit needed it.
Removed. Every other include the scanner flagged as "unused" was a
false positive: the symbol is used through member access on a
forward-declared type (`GameMode->CurrentSave->AddHeadache` needs the
complete `UEchoSaveGame` — `EchoCharacter.cpp`, `EchoHUD.cpp`,
`EchoLevelLoader.cpp`), through a namespace constant
(`EchoCombat::FlareRangeCm` — `EchoToolEffects.cpp`), through an
engine symbol the header name does not spell (`TActorIterator` from
`EngineUtils.h`, `EKeys` from `InputCoreTypes.h`, `FMath` from
`UnrealMathUtility.h`, `FTCHARToUTF8` from `StringConv.h`), or it is
the file's own header (`EchoInteractableInterface.cpp`).

### 2.3 Five stale doc pins (fixed)

- `Docs/cpp-visuals-gameinstance.md:277` said "Push all 95 local
  commits" — now 99 (100 after this sprint).
- `Docs/cpp-polish-sprint15.md:284` said "96 local commits" — now 99.
- `Docs/cpp-mrq-montage-niagara.md:278` said "97 local commits" — now 99.
- `Docs/cpp-sequences-audio.md:303` said "98 local commits" — now 99.
- `Docs/GROK-HANDOFF.md:55` said "73 SFX events" — 77 since sprint 18.
  (The older design docs — `Docs/audio-menus-accessibility.md`,
  `Docs/game-systems.md`, `Docs/gameplay-deep-7.md`,
  `Docs/qa-audit-15.md` — still quote 73; those are historical
  snapshots as of their writing, left alone per the sprint-18
  decision.)

The build-guide header and its `echo_validate.py` pins were also
moved 99 → 100 local commits / sprint 18 → sprint 19, and the Grok
handoff's sprint list gains sprint 19.

### 2.4 Scanner false positives (no change — documented so the next audit does not re-litigate them)

- `[A] EchoInteractableInterface.h: 1 decl vs 2 GENERATED_BODY()` —
  correct: an interface has both a `UINTERFACE` and a `UCLASS`,
  each with its own `GENERATED_BODY()`.
- `[C] EchoInteractableInterface.h: UFUNCTION CanInteract /
  GetInteractionPrompt / Interact have no definition` — correct:
  interface functions are implemented by implementers, never in the
  interface `.cpp`.
- `[D] "X::StaticClass defined but not declared"` — the scanner
  matched *call sites* (`AEchoCharacter::StaticClass()`,
  `UMaterialInstanceDynamic::Create`, `ACineCameraActor::StaticClass`),
  not definitions. The three real cross-file definitions it
  surfaced (`AEchoWeapon::FindWeaponData`,
  `AEchoEncounterDirector::FindOwningDirector`,
  `UEchoSaveMenu::GetSlotFilePath`, `FEchoSha256::HashString` /
  `ShortHash`) all have declarations in their own headers — verified
  by grep (§1, pass 3).
- `[H] EchoSaveLoader.cpp: paren imbalance 632 vs 634` — scanner
  artifact. A char-aware scan (comments, strings, char literals
  stripped, line-tracked) ends at depth 0 with no negative dip.
  All 82 C++ files balance at 0.

## 3. Consolidated ranked list — lines to check first on Hunter's laptop

Merged from all 18 sprints, de-duplicated. Ranked by likelihood of
breaking the first compile. Items marked RESOLVED in §5 are not
repeated here.

1. **`EchoSaveLoader.cpp` — `FormatPythonFloat`: `FString(1,
   static_cast<ANSICHAR>(Buffer[0]))`.** (Sprint 13 #1.) The
   `(count, char)` `FString` constructor with an `ANSICHAR` widened
   to `TCHAR` — the single most likely first error. Fallback:
   `FString::Chr(Buffer[0])`.
2. **`EchoSaveLoader.cpp:738` — `Payload->Values.Add(Pair.Key,
   Pair.Value)`.** (Sprint 14 #12; sprint 4 #8 is the same shape,
   iterating `(*Object)->Values`.) `FJsonObject::Values` is a public
   `TMap<FString, TSharedPtr<FJsonValue>>` in UE 5.x, so this should
   hold — but direct map writes into a JSON object are the unusual
   part. If UBT rejects it, build the object through
   `SetStringField` / `SetObjectField` instead.
3. **`EchoAudioDirector.cpp:151` — `PlaySoundAtLocation(World,
   Sound, Location, FRotator::ZeroRotator, GetSfxVolumeFactor())`.**
   (Sprint 17 #12.) **Fixed in this sprint** — the pre-fix call
   passed the volume as the fourth argument and would not compile.
   Verify the fix compiles; the two 3-argument sibling calls in
   `EchoToolEffects.cpp` were already correct.
4. **The `TMap<FName, TObjectPtr<...>>` UPROPERTYs with only a forward
   declaration of the value type.** (Sprints 17 #6/#8, 18 #6.)
   `EchoAudioDirector.h:263/269/277` (`MusicCueSounds` /
   `SfxSounds` / `AmbienceSounds` — `USoundBase`),
   `EchoCinematicDirector.h:230` (`ReferencedSequenceAssets` —
   `ULevelSequence`), `EchoDestruction.h:139`
   (`DestructionCollections` — `UGeometryCollectionComponent`).
   Plain `TObjectPtr` UPROPERTYs with forward declarations are the
   module-wide pattern and UHT accepts them; the `TMap` value form
   is the one to watch. If UHT complains, add the full include to
   the header (`Sound/SoundBase.h`, `LevelSequence.h`,
   `GeometryCollection/GeometryCollectionComponent.h`).
5. **`EchoLevelLoader.cpp:19–21` — `static FName` member definitions
   at file scope, and `UGameplayStatics::OpenLevel(this,
   Anchor->MapName)` + `GetWorld()` on a UObject.** (Sprints 12
   #1/#2/#3, 14 #11.) The definitions (`FName
   UEchoLevelLoader::PendingLoadMapName = NAME_None;` etc.) match
   the header declarations at `EchoLevelLoader.h:198–200`. `OpenLevel`
   with a UObject world context and the `FName` overload is the
   standard call; `GetWorld()` on a UObject follows the outer chain.
   Compile should hold — the check is that the world is non-null in
   PIE, which is a runtime check, not a compile one.
6. **`EchoTimelineSightEffect.cpp` — `SightCamera->PostProcessSettings`
   members (`ColorSaturation` / `FilmGrainIntensity` /
   `VignetteIntensity` / `WhiteTemp` + the `bOverride_*` flags) and
   `SightCamera->AddOrUpdateBlendable(SightOutlineInstance)`.**
   (Sprint 14 #1/#2.) The member names are the thing to verify
   against `PostProcessSettings` in 5.8; the blendable must be a
   `UMaterialInterface`.
7. **`EchoCinematicDirector.cpp:229–239` —
   `ULevelSequencePlayer::CreateLevelSequencePlayer(this,
   SequenceAsset, Settings, SequenceActor)` and the
   `FMovieSceneSequencePlaybackSettings` fields (`bAutoPlay`,
   `PlayRate`, `bDisableMovementInput`, `bDisableLookAtInput`,
   `bHidePlayer`, `bHideHud`).** (Sprint 17 #1/#2.) Argument order
   and field names to confirm in 5.8.
8. **`EchoToolEffects.cpp:127` — `UNiagaraFunctionLibrary::
   SpawnSystemAtLocation(World, SmokeNiagaraSystem, Location,
   FRotator::ZeroRotator, FVector::OneVector, true, true,
   ENCPoolMethod::None, true)`.** (Sprint 16 #9.) The call matches
   the documented 5.8 order (scale, `bAutoDestroy`,
   `bAutoActivate`, pool method, `bPreCullCheck`) — kept here
   because a nine-argument call is one typo from a different
   overload.
9. **`EchoStateMachines.h` — `UFUNCTION` virtual methods overridden
   in subclasses *without* re-marking `UFUNCTION`, and
   `UFUNCTION(BlueprintCallable)` methods with a non-const `FString&
   OutMessage` out param.** (Sprint 12 #7/#8.) The override inherits
   the spec; the `FString&` output pin is the same shape as sprint
   4's `bool&` (which is also still open — see #11).
10. **`EchoSaveGame.h` — `TSet<FName>` and `TMap<FName, int32>` as
    `UPROPERTY` members.** (Sprint 1 #4.) TSet/TMap properties are
    supported; `TSet<FName>` is the one to watch — if the generated
    code rejects it, swap to `TArray<FName>` with uniqueness enforced
    in code.
11. **Out-ref params on `UFUNCTION`s.** (Sprints 4 #7, 6 #6, 12 #8.)
    `EchoSaveLoader.h` — static `UFUNCTION`s with `bool&
    bOutSuccess` + `FString& OutError` alongside a return value;
    `EchoCharacter.h` — `FindMantleTarget(FVector&
    OutStandLocation, float& OutLedgeHeight)`; `EchoGameMode.h` —
    `GetChapterEntry(FName, FEchoChapterEntry& OutEntry)`. UHT
    should generate out pins for these; if it complains, mark the
    params `UPARAM(ref)` or drop the `UFUNCTION`.
12. **`EchoEnemy.h` / `EchoEnemy.cpp` — the fall montage hook.**
    (Sprint 16 #5/#6/#7/#8.) `AnimInstance->Montage_Play(FallMontage)`,
    `OnMontageEnded.AddDynamic(this,
    &AEchoEnemy::HandleFallMontageEnded)` with the `(UAnimMontage*,
    bool)` signature, the matching `RemoveDynamic`, and
    `UPROPERTY() TObjectPtr<UAnimMontage> FallMontage` with only a
    forward declaration in the header.

Also watch (one notch below the twelve): the `CreateDefaultSubobject`
cluster for plain `UObject` subobjects of actors — `UEchoLevelLoader`
(sprint 12 #6), `UEchoToolEffects` (sprint 14 #10), `UEchoDestruction`
(sprint 18 #10), `UEchoConvoyChase` + the four state machines
(sprint 10 #11, 12 #10) — the same shape in six places, so it
compiles or breaks everywhere at once; the C++17 if-with-initializer
in `EchoCinematicDirector.cpp` and `EchoToolEffects.cpp` (sprints 17
#7, 18 #12 — UE 5.8 compiles C++20 by default, so this should hold);
and `EchoSettings.h` — `FEchoPlayerSettings` has no `ECHO_API` but is
returned by value from a `UFUNCTION` (sprint 13 #5 — same-module use,
should hold).

## 4. Per-file findings table

41 headers / 41 sources. "Fwd" = forward-declared types used in
`UPROPERTY` members in that header (the module-wide pattern — see
§3 #4 for the `TMap` subset that is actually risky). "Fixed" =
changed in this sprint. Everything else was verified clean by the
mechanical scan + manual re-check; "—" means no finding.

| File | Fwd | Findings |
|---|---|---|
| ECHO.h / ECHO.cpp | 0 | Clean. `IMPLEMENT_MODULE(FEchoModule, ECHO)` present. |
| EchoAnchorData.h/.cpp | 0 | Clean. Plain structs, no `.generated.h` — UHT skips the header entirely (sprint 9 #11 resolved). |
| EchoAudioData.h/.cpp | 0 | Clean. 77 SFX events (generator assert holds). |
| EchoAudioDirector.h/.cpp | 3 | **Fixed:** `PlaySoundAtLocation` 4th-arg bug (§2.1). 3 `TMap<FName, TObjectPtr<USoundBase>>` UPROPERTYs (§3 #4); `TMap<TObjectPtr<ULightComponent>, float>` private member — key type forward-declared, `Components/LightComponent.h` included in the `.cpp` (sprint 17 #9, still open). |
| EchoCharacter.h/.cpp | 15 | 15 forward-declared `TObjectPtr` UPROPERTYs (9 `UInputAction`, `UInputMappingContext`, `UCameraComponent`, `USpringArmComponent`, `UEchoCombatComponent`, `UEchoInteractionComponent`, `UEchoTimelineSightEffect`) — the pattern, not a bug. `bIsMantling` confirmed public (sprint 15 #7 resolved). |
| EchoCinematicData.h/.cpp | 0 | Clean. |
| EchoCinematicDirector.h/.cpp | 2 | `TMap<FName, TObjectPtr<ULevelSequence>>` (§3 #4). `CreateLevelSequencePlayer` + playback-settings fields (§3 #7). |
| EchoCombatComponent.h/.cpp | 2 | **Fixed:** missing `DamageType.h` include (§2.1). `TSubclassOf<AEchoWeapon> WeaponClass` + `TObjectPtr<AEchoWeapon> EquippedWeapon` with forward declaration (sprint 2 #12 resolved — assignment lives in the `.cpp`). |
| EchoCombatTypes.h/.cpp | 0 | Clean. |
| EchoCompanionComponent.h/.cpp | 0 | Clean. |
| EchoConvoyVehicles.h/.cpp | 6 | 6 forward-declared `TObjectPtr` UPROPERTYs (`UStaticMesh`, `UStaticMeshComponent`). Roll sign/axis is a PIE check, not compile (sprint 18 #7/#8). |
| EchoDestruction.h/.cpp | 2 | `TMap<FName, TObjectPtr<UGeometryCollectionComponent>>` (§3 #4). Include path `GeometryCollection/GeometryCollectionComponent.h` verified as the documented 5.8 path (sprint 18 #1 resolved); `CrumbleActiveClusters()` is the documented Chaos API (sprint 18 #2, still open as a check). |
| EchoEncounterData.h/.cpp | 0 | Clean. 2,170-line generated table — no UHT/UBT function-size limit is known; kept as a watch item only. |
| EchoEncounterDirector.h/.cpp | 3 | **Fixed:** removed unused `#include "EchoPatrolData.h"` (§2.2). 3 forward-declared `TObjectPtr`/`TSubclassOf` UPROPERTYs. |
| EchoEnemy.h/.cpp | 3 | Fall montage hook (§3 #12). `TObjectPtr<UAnimMontage>` forward-declared. |
| EchoEnemyAIController.h/.cpp | 3 | 3 forward-declared `TObjectPtr` UPROPERTYs. No-param delegate bindings verified matching (sprint 3 #5 resolved). |
| EchoFailStateListener.h/.cpp | 1 | 1 forward-declared `TObjectPtr` UPROPERTY. Handler signature matches `FOnEncounterFailed` (sprint 5 #1 resolved). |
| EchoFlickerData.h/.cpp | 0 | Clean. 125 flicker points, generator asserts hold. |
| EchoGameInstance.h/.cpp | 0 | Clean. Wired in `Config/DefaultEngine.ini` (`GameInstanceClass=/Script/ECHO.EchoGameInstance`). |
| EchoGameMode.h/.cpp | 7 | 7 forward-declared `TObjectPtr`/`TSubclassOf` UPROPERTYs (audio director, fail-state listener, pause menu, save menu, save game). `HUDClass = AEchoHUD::StaticClass()` in constructor (sprint 11 #11, standard). |
| EchoHUD.h/.cpp | 8 | 8 forward-declared `TObjectPtr` UPROPERTYs. All `AddDynamic` bindings verified against delegate signatures. |
| EchoInteractableInterface.h/.cpp | 0 | Clean. Scanner `[A]`/`[C]` findings are false positives (§2.4). |
| EchoInteractionComponent.h/.cpp | 0 | Clean. `OverlapMultiByObjectType` signature verified (sprint 1 #3 resolved). |
| EchoLevelLoader.h/.cpp | 1 | Static `FName` definitions match declarations (§3 #5). |
| EchoMRQData.h/.cpp | 0 | Clean. |
| EchoPatrolComponent.h/.cpp | 0 | Clean. |
| EchoPatrolData.h/.cpp | 0 | Clean. Plain structs, no `.generated.h` (sprint 3 #8 resolved). |
| EchoPauseMenu.h/.cpp | 0 | Clean. `EKeys::Escape` include verified present (sprint 13 #8 resolved); `FString(1, ANSICHAR)` is in the loader, not here. |
| EchoSaveGame.h/.cpp | 0 | `TSet<FName>` / `TMap<FName, int32>` UPROPERTYs (§3 #10). Static-local `TSet`/`TArray` initializer lists (sprint 7 #1/#2, still open). |
| EchoSaveLoader.h/.cpp | 0 | `FString(1, ANSICHAR)` (§3 #1), `Payload->Values.Add` (§3 #2), `FCStringAnsi::Snprintf "%.*e"` + `Atof` (sprint 13 #2/#3, still open), surrogate-pair emission (sprint 13 #4, still open). SHA-256 tables verified: `Sha256K` 64 entries, `Sha256H0` 8 (sprint 13 #11 resolved). Paren-balance scanner finding was a false positive (§2.4). |
| EchoSaveMenu.h/.cpp | 0 | Clean. `FPaths::ProjectSavedDir` / `FileExists` verified standard (sprint 11 #9/#10 resolved). |
| EchoSetPieceData.h/.cpp | 0 | Clean. |
| EchoSetPieceDirector.h/.cpp | 9 | 9 forward-declared `TObjectPtr` UPROPERTYs (camera, convoy cars, helicopter, 4 state machines, destruction). `FindMachineForPiece` base-pointer return verified (sprint 12 #11 resolved). |
| EchoSettings.h/.cpp | 0 | `FName` defaults `= TEXT("none")` / `= TEXT("reduce")` — implicit `FName(const TCHAR*)` constructor, verified (sprint 13 #6 resolved). No `ECHO_API` on the struct (sprint 13 #5, same-module — resolved). |
| EchoSha256.h/.cpp | 0 | Clean. Self-contained FIPS 180-4; NIST vectors in the header. |
| EchoStateMachines.h/.cpp | 0 | UFUNCTION override + `FString&` out-param (§3 #9). |
| EchoTimelineSightEffect.h/.cpp | 3 | Post-process member names + blendable (§3 #6). Local-struct + capturing-lambda `Sort` verified valid C++ (sprint 15 #9/#10 resolved). |
| EchoTimelineTypes.h/.cpp | 0 | Clean. `S1a`/`S1b`/`S2a`/`S3a` enum members still open (sprint 1 #2). Chapter-map aggregate init still open (sprint 1 #9). |
| EchoToolEffects.h/.cpp | 11 | 11 forward-declared `TObjectPtr` UPROPERTYs (light, audio, Niagara, Cascade, sounds). `SpawnSystemAtLocation` 9-arg call verified against the documented signature (§3 #8). `SpawnSoundAttached` arg order verified (§2 — see the signature check in §5, sprint 15 #11 / 18 #11). |
| EchoWeapon.h/.cpp | 1 | 1 forward-declared `TObjectPtr` UPROPERTY. |
| TimeTravelManager.h/.cpp | 1 | `NSLOCTEXT` keys verified unique (8 keys, each once — sprint 9 #9 resolved). `CheckShift` const-ness matches header and definition (sprint 7 #6/#7 resolved). `FText::AsNumber(int32)` overloads verified (sprint 7 #4, 9 #10 resolved). |
| ECHO.Build.cs | — | Clean. Modules: Core, CoreUObject, Engine, InputCore, EnhancedInput, GameplayTasks, AIModule, UMG, Json, Niagara, LevelSequence, MovieScene, GeometryCollectionEngine. Plugins enabled in the `.uproject`: PythonScriptPlugin, EditorScriptingUtilities, SequencerScripting, MovieRenderPipeline, Niagara, ChaosVehiclesPlugin, EnhancedInput, ModelingToolsEditorMode. |
| ECHO.uproject / Config/DefaultEngine.ini | — | Clean. Engine 5.8, module `ECHO` Runtime/Default. `GameInstanceClass=/Script/ECHO.EchoGameInstance` set (sprint 14). `GlobalDefaultGameMode` still the template Blueprint until after a successful compile + PIE movement test (deliberate). |

## 5. Per-sprint flagged-line status

"Resolved" means settled by reading the current code or by a fix in
this sprint. "Still open" means it needs UBT/UHT on Hunter's laptop
and is in §3 (or noted as a runtime/PIE check, not a compile risk).

- **Sprint 1 (9 items):** #1 `BuildSettingsVersion.Latest` —
  resolved (valid in 5.8). #2 `S1a`/`S1b` enum names — still open.
  #3 `OverlapMultiByObjectType` — resolved (signature
  `(results, pos, quat, object params, shape)` matches the call;
  `FCollisionObjectQueryParams::AllObjects` exists). #4
  `TSet`/`TMap` UPROPERTY — still open (§3 #10). #5
  `GetSubsystem` — resolved (documented pattern). #6
  forward-declared `TObjectPtr<UInputAction>` — still open (cluster).
  #7 `CreateSaveGameObject` cast — resolved. #8 nested `UENUM` —
  resolved (allowed). #9 chapter-map aggregate init — still open.
- **Sprint 2 (12):** #1 `UENUM` + namespace `constexpr` — resolved.
  #2 `TArray` + nested struct UPROPERTY — resolved. #3 `= {};` on
  `TArray` — resolved. #4 2,170-line generated file — watch item
  only, no known UHT limit. #5 `TActorIterator` — resolved. #6
  `SpawnActor<APawn>(TSubclassOf<APawn>, ...)` — resolved (explicit
  template param, implicit `UClass*` conversion). #7 zero-length
  sweep — resolved (valid overlap test). #8 `DoesSocketExist` —
  resolved (exists on `USkinnedMeshComponent`). #9 `UDamageType`
  include — **fixed in this sprint** (§2.1). #10 `FName` no default
  — resolved (default-constructs to `NAME_None`). #11
  `GetSafeNormal2D` zero vector — runtime, fails safe, not a compile
  risk. #12 `WeaponClass` assignment in `.cpp` — resolved.
- **Sprint 3 (12):** #1 `GetInstigatorController` — resolved (exists
  on `AActor`). #2 `GetMoveStatus()` / `EPathFollowingStatus::Idle`
  — resolved. #3/#4 `MoveToLocation` / `MoveToActor` two-arg —
  resolved (defaults exist in 5.x). #5 no-param delegate binding —
  resolved. #6 `AIControllerClass` assignment in `.cpp` — resolved.
  #7 `TakeDamage` signature — resolved (matches `AActor::TakeDamage`
  exactly, `override` accepted). #8 generated header with no
  U-macros — resolved (no `.generated.h` include, UHT skips it).
  #9 reading the director's public `TArray` — resolved. #10
  `SpawnActor` + `Cast<AEchoEnemy>` — resolved. #11 `UENUM` as
  delegate param — resolved. #12 `DistSquared2D` / `Dist2D` —
  resolved.
- **Sprint 4 (10):** #1 `TJsonReaderFactory` / `FJsonSerializer` —
  still open (signature spellings, cannot verify without engine
  headers). #2 `TryGetArrayField` / `TryGetObjectField` const-pointer
  out params — still open. #3 `TJsonWriterFactory` / `Serialize` —
  still open. #4 `FJsonValue*` constructors via `MakeShareable` —
  still open. #5 `NewObject<UEchoSaveGame>(GetTransientPackage())`
  — resolved (standard). #6 `FFileHelper` load/save — resolved.
  #7 static `UFUNCTION` with `bool&` + object return — still open
  (§3 #11). #8 iterating `(*Object)->Values` — still open (§3 #2).
  #9 `TSet<FName>::Array()` — resolved (exists). #10 `"Json"` public
  in Build.cs — resolved.
- **Sprint 5 (12):** #1 handler `void (FName, FName)` vs `bool`
  work function — resolved (signatures verified matching). #2
  `TeleportTo(Location, Rotation)` two-arg — resolved (defaults
  exist). #3 `SetActorLocation(..., ETeleportType::TeleportPhysics)`
  — resolved (standard). #4 BeginPlay binding order — runtime/PIE
  check, not compile. #5 `CreateDefaultSubobject` on game mode —
  resolved. #6 `StopMovement()` — resolved. #7
  `StopMovementImmediately()` name — resolved. #8
  `Cast<AEchoEnemy>(Enemy)` — resolved. #9 checkpoint `UPROPERTY`
  members — resolved. #10 `IsEnemyIncapacitated` call order —
  logic, not compile. #11 `IsAlive()` semantics — logic, not
  compile. #12 `FindDirectorById` preference — logic, not compile.
- **Sprint 6 (12):** #1 one-param delegate on character — still open
  (UHT). #2 `GetAuthGameMode<T>()` — resolved. #3 `MOVE_Flying` /
  `MOVE_Walking` — resolved. #4 `PI` constant — resolved. #5
  `SetActorLocation` sweep bool — resolved. #6 `FindMantleTarget`
  `&` out params — still open (§3 #11). #7 `GetCharacterMovement()`
  from `const` — resolved (const overload exists). #8
  `ETriggerEvent::Completed` on hold — runtime/PIE check. #9
  `CurrentSave->AddHeadache` — resolved (includes present). #10
  `FVector` default member init — resolved. #11 `FMath::Lerp`
  on `FVector`s — resolved (overload exists). #12 mantle re-check
  trace numbers — runtime/PIE check.
- **Sprint 7 (12):** #1 static-local `TSet` init list — still open.
  #2 static-local `TArray` init list — still open. #3 `NSLOCTEXT`
  + `FText::Format` — resolved. #4 `FText::AsNumber(int32)` —
  resolved. #5 `ETimelineShiftResult` enum growth — still open
  (Blueprint staleness, laptop step). #6/#7 `CheckShift` const +
  out-ref — resolved (header and definition match). #8
  `TActorIterator` in `const` — resolved. #9
  `GetPlayerCharacter` — resolved. #10 reading
  `bIsTimelineSightActive` — resolved. #11 `CurrentSave->Headache`
  assignment — resolved. #12 `GetBeatRequirementsForState` returning
  `const TArray&` to statics — resolved.
- **Sprint 8 (12):** #1 mutating array element via `operator[]` —
  resolved. #2 `FVector::Dist2D` — resolved. #3 `FName` id
  comparisons — resolved. #4 `FindComponentByClass` include —
  resolved. #5 `SetTimer` member binding — resolved. #6
  `Cast<AAIController>` — resolved. #7 `GetMoveStatus()` —
  resolved. #8 `MoveToLocation` two-arg — resolved. #9
  `GetPlayerController` in a component — resolved. #10
  `TObjectPtr<AActor> Leader` — still open (cluster). #11
  `constexpr` blocks in UHT header — resolved. #12 static functions
  returning `TArray<FVector>` — resolved.
- **Sprint 9 (12):** #1/#2 new `UENUM`s — still open (Blueprint
  staleness). #3 `FName` default member init — resolved. #4 static
  `TArray` init list — still open. #5 range-for over `const TMap&`
  — resolved. #6 `Find` on `const TMap&` — resolved. #7
  `LeftChopInline` — resolved (exists on `FString`). #8
  `FName(*FString::Printf(...))` — resolved. #9 `NSLOCTEXT` key
  uniqueness — **resolved in this sprint** (8 keys, each once).
  #10 `FText::AsNumber(FMath::RoundToInt(...))` — resolved. #11
  generated header, no U-macros — resolved. #12 54-block function
  size — watch item only.
- **Sprint 10 (12):** #1 `SetViewTarget` one-arg — resolved
  (defaults exist). #2 `GetViewTarget()` return — resolved. #3
  `SetIgnoreMoveInput` / `SetIgnoreLookInput` — runtime/PIE check
  (Enhanced Input must respect them). #4 `FRotationMatrix::MakeFromX`
  — resolved. #5 `FMath::Lerp` on `FVector`s — resolved. #6
  `SpawnActor<ACineCameraActor>` class-arg overload — resolved.
  #7 two-`FName` delegate — still open (UHT). #8
  `SetGlobalTimeDilation` — resolved. #9 `GetRealTimeSeconds()` —
  resolved. #10 `CurrentSpec.Events.Last()` guard — resolved. #11
  `CreateDefaultSubobject<UEchoConvoyChase>` — still open
  (cluster, §3 also-watch). #12 pointer into static `TMap` —
  resolved.
- **Sprint 11 (12):** #1 `BlueprintImplementableEvent` on `AHUD` —
  resolved. #2 `TArray<TObjectPtr<...>>` UPROPERTY — resolved.
  #3/#4 `AddDynamic` bindings (character / interaction component)
  — resolved (signatures verified). #5 `GetFairness().VisibleCue`
  — resolved. #6 `Contains` on `TArray<TObjectPtr<...>>` —
  resolved. #7 `FEchoSaveSlotInfo` with `FText` — resolved. #8
  `BlueprintImplementableEvent` with `const TArray&` param — still
  open (low). #9 `FPaths::ProjectSavedDir` / `Combine` — resolved.
  #10 `FPaths::FileExists` — resolved. #11 `HUDClass` assignment —
  resolved. #12 `TakeWidget()` `TSharedRef` → `TSharedPtr` —
  resolved (implicit conversion exists).
- **Sprint 12 (12):** #1 static `FName` definitions — resolved as
  matching (§3 #5). #2 `GetWorld()` on UObject — compile-resolved,
  runtime null-check remains. #3 `OpenLevel(this, FName)` — resolved.
  #4 `EndsWith(const FString&)` — resolved. #5
  `TObjectPtr<UEchoLevelLoader>` forward-declared — still open
  (cluster). #6 `CreateDefaultSubobject<UEchoLevelLoader>` — still
  open (cluster). #7 UFUNCTION overrides without re-marking — still
  open (§3 #9). #8 `FString&` out param — still open (§3 #9/#11).
  #9 `UCLASS(Abstract, BlueprintType)` with UPROPERTYs — resolved.
  #10 `AddDynamic` one-param `FName` bindings — resolved
  (signatures verified). #11 `FindMachineForPiece` base pointer —
  resolved. #12 `FName(*GetWorld()->GetMapName())` — resolved.
- **Sprint 13 (12):** #1 `FString(1, ANSICHAR)` — still open (§3
  #1). #2 `FCStringAnsi::Snprintf "%.*e"` — still open. #3
  `FCStringAnsi::Atof` — still open. #4 surrogate-pair emission —
  still open. #5 `FEchoPlayerSettings` no `ECHO_API` — resolved
  (same-module). #6 `FName` `TEXT()` defaults — **resolved in this
  sprint** (implicit `FName(const TCHAR*)` constructor). #7
  `TFunction<void(FEchoPlayerSettings&)>` — resolved. #8
  `EKeys::Escape` — **resolved in this sprint** (include present in
  the `.cpp`). #9 `TObjectPtr`/`TSubclassOf<UEchoPauseMenu>`
  forward-declared — still open (cluster). #10 `TakeWidget()`
  conversion — resolved. #11 SHA-256 tables — **resolved in this
  sprint** (K 64, H0 8, counted). #12 `WritePythonSaveToSlot` /
  `GetSlotFilePath` static — resolved (verified static, null
  guarded).
- **Sprint 14 (12):** #1 post-process member names — still open (§3
  #6). #2 `AddOrUpdateBlendable` — still open (§3 #6). #3
  `UMaterialInstanceDynamic::Create(..., this)` — resolved. #4
  `GetComponents<UPrimitiveComponent>` — resolved. #5
  `TObjectPtr<UMaterialInstanceDynamic>` — still open (cluster).
  #6 `SpawnActor<APointLight>` — resolved. #7
  `GetComponentByClass<UPointLightComponent>` — resolved. #8
  `SpawnEmitterAtLocation` — resolved. #9 `DeactivateSystem()` +
  `DestroyComponent()` — resolved. #10
  `CreateDefaultSubobject<UEchoToolEffects>` — still open (cluster).
  #11 `UGameplayStatics::GetGameInstance(this)` — resolved. #12
  `Payload->Values.Add` — still open (§3 #2).
- **Sprint 15 (12):** #1 `GetMesh()->GetPhysicsAsset()` — resolved.
  #2 `"Ragdoll"` collision profile — runtime/PIE check (template
  project ships it). #3 `SetSimulatePhysics` + `WakeAllRigidBodies`
  order — resolved as API, runtime order check remains. #4
  `SetCollisionEnabled(ECollisionEnabled::NoCollision)` — resolved.
  #5 `SetRelativeRotation(FRotator(-90, 0, 0))` sign — runtime/PIE
  check. #6 `PrimaryComponentTick.bCanEverTick` — resolved. #7
  `Character->bIsMantling` — **resolved in this sprint** (public,
  `EchoCharacter.h:136`, `public:` at :60, `protected:` at :283).
  #8 `FVector::Dist` 3D cancel — runtime check (moving platforms).
  #9 local struct + lambda `Sort` — resolved. #10 capturing-lambda
  `Sort` on `TArray<FEchoSightPoint>` — resolved. #11
  `SpawnSoundAttached` arg order — resolved (verified against the
  5.8 signature: location, location type, `bStopWhenAttachedToDestroyed`,
  volume — the ToolEffects calls pass 6 args, volume defaults to 1).
  #12 lambda-initialised static `TArray` in generated data — resolved.
- **Sprint 16 (12):** #1 plain struct member in an actor — resolved.
  #2 default-constructing a USTRUCT — resolved. #3 `ApplyMRQPreset`
  delegate mid-setup — runtime check. #4 lambda-initialised static
  `TArray` — resolved. #5 `Montage_Play` return — resolved. #6/#7
  `OnMontageEnded` Add/RemoveDynamic — resolved (signature
  `(UAnimMontage*, bool)` verified). #8 `TObjectPtr<UAnimMontage>`
  forward-declared — still open (cluster, §3 #12). #9
  `SpawnSystemAtLocation` 9 args — resolved as matching the
  documented signature, kept as §3 #8 because of the arg count. #10
  `UNiagaraComponent::Deactivate()` — resolved. #11
  `static_cast<USceneComponent*>` — resolved. #12 `"Niagara"` in
  Build.cs + plugin enabled — **resolved in this sprint** (plugin
  `Enabled: true` in `ECHO.uproject`, module in Build.cs).
- **Sprint 17 (12):** #1 `CreateLevelSequencePlayer` — still open
  (§3 #7). #2 playback-settings fields — still open (§3 #7). #3
  `OnFinished` no-param handler — resolved (`FOnMovieSceneSequencePlayerEvent`
  is no-param). #4 `Stop()` inside `OnFinished` — runtime check. #5
  `Destroy()` after stop — runtime check. #6 `TMap<FName,
  TObjectPtr<ULevelSequence>>` — still open (§3 #4). #7 C++17
  if-with-initializer — resolved (UE 5.8 compiles C++20 by default).
  #8 `TMap<FName, TObjectPtr<USoundBase>>` — still open (§3 #4). #9
  `TMap<TObjectPtr<ULightComponent>, float>` — still open. #10
  `GetWorld()` on UObject (audio director) — compile-resolved,
  runtime null-check remains. #11 `GetComponents<ULightComponent>` +
  intensity get/set — resolved. #12 `SpawnSound2D` /
  `PlaySoundAtLocation` volume position — **fixed in this sprint**
  for `PlaySoundAtLocation` (§2.1); `SpawnSound2D(World, Sound,
  Volume)` verified correct.
- **Sprint 18 (12):** #1 GeometryCollection include path —
  **resolved in this sprint** (documented 5.8 path). #2
  `CrumbleActiveClusters()` — still open (documented Chaos API, kept
  as a check). #3 `SetSimulatePhysics` on a collection — resolved.
  #4 `GetComponents<UGeometryCollectionComponent>` — resolved. #5
  `GetWorld()` on UObject — compile-resolved. #6 `TMap<FName,
  TObjectPtr<UGeometryCollectionComponent>>` — still open (§3 #4).
  #7/#8 rotation sign/axis — runtime/PIE checks. #9
  `USceneComponent` as root — resolved. #10
  `CreateDefaultSubobject<UEchoDestruction>` — still open (cluster).
  #11 `SpawnSoundAttached` volume as 7th arg — resolved (verified:
  `Sound, AttachTo, NAME_None, FVector::ZeroVector,
  EAttachLocation::KeepRelativeOffset, true, Volume`). #12 C++17
  if-with-initializer — resolved.

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`, the loading screen) — designer/laptop steps;
  the C++ code-behind is done (sprints 11, 13) and `ShowSaveMenu` /
  `ShowPauseMenu` return false until the widget classes are assigned
  on a game-mode Blueprint child.
- The asset list for Hunter's laptop: `M_SightOutline` (post-process
  material, stencil 1, `"SightIntensity"` scalar), `P_Smoke`
  (Cascade particle system, ~20 s, ~800 cm), `NS_Smoke` (Niagara
  system), `M_EnemyFall` (fall montage — `AEchoEnemy::FallMontage`,
  null until assigned), the 29 MRQ preset assets, the 4
  `LevelSequence` assets, the SoundMix asset, geometry-collection
  assets (StationPlatform 40 pieces, station roof, ElevatedTrack,
  Chicago flat door panel, lab door panel), `BP_Convoy` /
  `BP_RamCar` / helicopter meshes + rotor Niagara, the four tool
  `.ogg` files (`S_FlareIgnition` / `S_FlareBurnLoop` / `S_SmokePop`
  / `S_SmokeHiss` — the `SFX_EVENTS` entries exist since sprint 18,
  the files are still to pull), and the 108 sourced Poly Haven assets
  + their Material Instances.
- A proper fall animation/montage beyond the hook (the hook is done;
  the montage asset is not).
- The incapacitated fall-down pose is C++ (sprint 15); the lockpick
  movement cancellation is C++ (sprint 15); the wider Timeline Sight
  highlight set is C++ (sprint 15); the four tool sounds are C++
  (sprint 18). Nothing on the old open list remains un-built in C++
  except the items above.

## 7. First-compile steps for the laptop

1. Pull all 100 local commits (the Nov 22 487 MB bundle covers only
   through `831bb2b` — a fresh bundle is due, on Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list in §3 top-down — start with §3 #1
   (`FString(1, ANSICHAR)`) and #2 (`Payload->Values.Add`), then
   the `TMap` UPROPERTYs (#4), then the sight post-process members
   (#6) and the sequence-player call (#7). The two fixed bugs (§2.1)
   should already compile; if they do not, the fix itself is the
   first thing to re-check.
4. If UBT reports a missing module, enable the plugin first
   (Niagara and Geometry Collection are already enabled in the
   `.uproject`; LevelSequence/MovieScene ship with Sequencer).
5. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays the
   fallback until then).
6. PIE-test every flow in the sprint docs' "Still needs the laptop"
   sections and all 520 QA cases in `Docs/qa-playtest.md` (all NOT RUN).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No
push (no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
