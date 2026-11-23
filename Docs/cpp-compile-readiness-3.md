# ECHO C++ — third full-module compile-readiness audit (ECHO-CODE-29)

> Superseded by audit 4 (`Docs/cpp-compile-readiness-4.md`, code
> sprint 34). The pins in the "Current state" line below, the §1.1
> file count, and the §5 table header were refreshed in sprint 34
> to the audit-4 tree, and again in sprints 35–38 to the sprint-38
> tree, and again in sprint 43 to the sprint-43 tree (124 total
> commits, 73 headers / 73 sources, 146 C++ files), and again in
> sprint 44 to the sprint-44 tree (125 total commits, 73 headers /
> 73 sources, 146 C++ files), and again in sprint 45 to the
> sprint-45 tree (126 total commits, 75 headers / 75 sources,
> 150 C++ files), and again in sprint 46 to the sprint-46 tree
> (127 total commits, 75 headers / 75 sources, 150 C++ files),
> and again in sprint 47 to the sprint-47 tree
> (128 total commits, 78 headers / 78 sources, 156 C++ files),
> so the
> validators keep pinning the live tree; the §3
> per-sprint status text is the audit-3-time record and was left
> untouched.

Code sprint 29, Nov 22, 2026. Audit 2 (`Docs/cpp-beat-hook-audit2.md`)
is stale — sprints 23–28 added six new directors (dialogue, quest,
anchor, historic, trials, anchor-chapter) plus six generated data
tables, and touched the game mode, the HUD, the save game, the audio
director, and the time-travel manager. This is the pass that re-checks
the whole module against that new surface, so the first compile on
Hunter's laptop is worked from a list that is current, not from one
written before half the directors existed.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see "Lines to check
first" below (§4), which is now the single first-compile list for the
module (it supersedes `Docs/cpp-beat-hook-audit2.md` §4; that doc and
`Docs/cpp-compile-readiness.md` stay as the sprint-22 and sprint-19
records).

**Current state:** 128 total commits (127 Cooper + Hunter's initial
repo commit), tree clean, `Source/ECHO/` 78 headers / 78 sources.
No gameplay counts changed (audit + one wiring fix, not content):
1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72
encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces,
54 anchors, 258 dialogue beats, 520 dialogue choices, 634 quest
beats, 332 historic beats, 169 trial beats, 64 anchor-chapter beats,
57 micro-ripples, 48 beat effects, 54 arrival beats, 567 QA cases
all NOT RUN.

## 1. Method

Three passes, in order — the same method as sprints 19 and 22,
re-run against the current tree:

1. **Mechanical scan** (`/tmp/echo_audit29.py`, run against the
   committed tree — not kept in the repo, it is a one-off audit
   harness like sprint 19's and sprint 22's): every `.h` has a
   matching `.cpp` and vice versa; every `.cpp` includes its own
   header first; `GENERATED_BODY()` present for every
   `UCLASS`/`USTRUCT`/`UINTERFACE`; every `UFUNCTION` declaration
   matched to a `ClassName::` definition and vice versa (skipping
   `BlueprintImplementableEvent`, interface functions, and engine
   lifecycle overrides); every dynamic multicast delegate's
   `Broadcast` arg count matched to its declaration; every
   `AddDynamic` / `RemoveDynamic` binding matched to a `UFUNCTION`
   handler; every forward-declared type checked for by-value use;
   brace/paren/bracket balance with a proper scanner (block
   comments, then line comments, then strings, then char literals).
   Raw output: 4 findings. All 4 are the known false positives
   from the interface (see §1.1) — the real findings are §2.
   The scan also produced inventories for the audit's focus areas:
   every `FName(*FString::Printf(...))` site (12), every
   `.ToString().ToLower()` site (6), every `TEXT('X')` char
   comparison (1 real), every `FCString::Atoi` (1), every
   `\u` escape in the generated tables (1,345 across the six new
   data files, all `\u2014`), every `ReportBeatCompleted` /
   `NotifyBeatCompleted` / `bReportingBeat` site, every
   `IsPlaying()` call, and every `TActorIterator` scan in the
   game mode.
2. **Manual re-check of every flagged line from sprints 19–28.**
   Every "lines to check first" entry in
   `Docs/cpp-compile-readiness.md` (§3, sprint 19),
   `Docs/cpp-mix-ripple-rotor.md` (§6, sprint 20),
   `Docs/cpp-director-hooks.md` ("Lines to check first", sprint 21),
   `Docs/cpp-beat-hook-audit2.md` (§4, sprint 22),
   `Docs/cpp-dialogue-director.md` (§5, sprint 23),
   `Docs/cpp-quest-director.md` (§5, sprint 24),
   `Docs/cpp-anchor-director.md` (§5, sprint 25),
   `Docs/cpp-historic-director.md` (§5, sprint 26),
   `Docs/cpp-trials-director.md` (§5, sprint 27), and
   `Docs/cpp-anchor-chapter-director.md` (§5, sprint 28) was
   re-read against the current code and marked resolved / still
   open / fixed in this sprint (see §3). Where a line could be
   settled by reading the code (counts, uniqueness, signatures,
   include presence, access specifiers, literal-vs-table
   agreement), it was settled here; where it needs UBT/UHT, it
   stays open and lands in the consolidated list in §4.
3. **Cross-director wiring check + cross-file API grep + doc-pin
   sweep.** The four `TActorIterator` scans per beat in
   `OnBeatCompleted`, the broadcast-mid-`OnBeatCompleted` chains,
   the delegate signatures across all six new directors, the
   generated-table pointer returns, and the static
   `TArray`/`TMap` initializer lists were each checked as a
   system, not as isolated lines (see §1.2–§1.5). Every function
   the new wiring calls from another file was grepped for its
   declaration. Every doc pin on commit counts, file counts, and
   escape counts was re-checked against the live tree (see §2.2).

### 1.1 Scanner false positives (no change — documented so the next audit does not re-litigate them)

- **[gen] `EchoInteractableInterface.h`: 1 U-macro vs 2
  `GENERATED_BODY()`** — correct: an interface has both a
  `UINTERFACE` and a `UCLASS`, each with its own
  `GENERATED_BODY()` (sprint 19 §2.4 [A]).
- **[ufn] `EchoInteractableInterface.h`: `GetInteractionPrompt` /
  `Interact` / `CanInteract` declared, no definition** — correct:
  interface functions are implemented by implementers, never in
  the interface `.cpp` (sprint 19 §2.4 [C]).
- **Zero findings** in the [pair], [first], [fwdval], [deleg],
  [dyn], and [bal] categories: all 55 header/source pairs match,
  every `.cpp` includes its own header first, no forward-declared
  type is used by value, every delegate broadcast matches its
  declaration's arg count, every `AddDynamic` / `RemoveDynamic`
  binding names a declared `UFUNCTION`, and all 156 C++ files
  balance at 0. The reverse direction (own-class definitions with
  no header declaration) was checked separately: 0 mismatches.

### 1.2 The four TActorIterator scans per beat

`AEchoGameMode::OnBeatCompleted` calls `GetQuestDirector()`,
`GetHistoricDirector()`, `GetTrialsDirector()`, and
`GetAnchorChapterDirector()` on every completed beat — four
`TActorIterator` scans, in that order, after `MarkBeatComplete`.
Each getter returns the first actor of its class in the world
(`GetWorld()` null-guarded, like every other finder in the game
mode). Cost: four iterator constructions per beat completion.
Beats complete a few times a minute in play; each scan is
O(actors in the level). Negligible — the same cost as the
`IsInDanger` per-tick scan the module already ships, and far
below one frame. No caching was added: the directors are
level-placed actors, and a cached pointer would go stale on a
level load; the scan is the correct shape here. One
level-authoring note, not a compile risk: the first actor wins,
so a level that accidentally places two directors of the same
class silently uses the first. The HUD binds the same way in
`BindWorldActors` (re-tried in `Tick` while unbound).

### 1.3 The broadcast-mid-OnBeatCompleted chains

Every `NotifyBeatCompleted` path was traced for a way back into
`OnBeatCompleted` (recursion) and for a state write that the
autosave must capture:

- **No recursion path exists.** Each director's notify path calls
  its `*Internal(BeatId, false)` — the `bReportBeat=false` form
  never calls `ReportBeatCompleted`. The `bReportingBeat` guard
  covers the director's own report (the nested forward the game
  mode fires while the director is mid-report is skipped, and the
  outer call does the broadcast and finish check exactly once).
  The broadcasts inside the forwards (`OnQuestCompleted`,
  `OnHistoricChapterCompleted`, `OnTrialCompleted`,
  `OnAnchorChapterCompleted`, `OnMicroRippleApplied`) go to the
  HUD and to widgets; no listener in the module calls
  `OnBeatCompleted`. The anchor director's `ApplyMicroRipple`
  (called from the historic / anchor-chapter effect paths)
  broadcasts only. The time-travel manager's shift report and
  the anchor director's arrival-beat report enter
  `OnBeatCompleted` from outside, never from inside a forward.
- **The state-write order is where the one real bug lived** (see
  §2.1): the autosave used to fire before the forwards, so the
  directors' notify-path writes landed after the save. Fixed by
  moving the autosave after the forwards. The dialogue director's
  own report path is unaffected in ordering (its flag is set in
  `RecordDialoguePick` before the report), and the encounter /
  cinematic / set-piece directors report after their own state
  changes, as sprint 22 established.

### 1.4 Delegate signatures across directors

Six new directors declare 27 dynamic multicast delegates
(dialogue 5, quest 5, anchor 5, historic 5, trials 6,
anchor-chapter 6). Every `Broadcast` call in the module was
checked against its declaration for arity (mechanical scan, 0
mismatches) and spot-checked for types: `FOnDialogueChoicePicked`
(FName, FName, FName, FString) ← (beat, choice id, tag, followup);
`FOnQuestErased` (FName, `ETimelineState`, `ETimelineState`) ←
(quest, old state, new state); `FOnMicroRippleApplied` (FName,
FName, FName, FString) ← (anchor, act, flag, effect);
`FOnTrialCompleted` (FName × 4) ← (trial, chapter, return
chapter, return map); `FOnTrialBeatFailed` (FName, FName, FString)
← (beat, retry beat, consequence);
`FOnAnchorChapterFixedPointTouched` (FName, FName, FString) ←
(beat, fixed point, message). All 27 delegates' HUD bindings
(`AddDynamic` in `BindWorldActors`) match declared `UFUNCTION`
handlers — the scanner's [dyn] category is clean, including the
four `RemoveDynamic` sites (enemy fall montage, cinematic
referenced-sequence finish, quest timeline-state binding, anchor
jump binding).

### 1.5 Generated-table pointer returns and static initializer lists

- **Pointer returns.** Every `Find*` that returns a pointer does
  so into a function-local static table built exactly once by a
  `Build*()` call and returned by `const&` — `GetTrials()` /
  `GetChapters()` / `GetQuests()` / `GetDialogues()` /
  `GetMicroRipples()` / `GetBeatEffects()` / `GetArrivalBeats()`
  are all that shape, and no table is ever appended to after
  construction. A pointer into one stays valid for the caller's
  use; the risk would only appear if a table were ever rebuilt
  after first use, and nothing does that. The one sub-question
  inside sprint 27 #1 (whether `FindTrialForBeat` iterates a
  `TMap` by value) is settled: it iterates `GetTrials()`, which
  returns `const TMap&` — no copy. This is one shared assumption
  across ~30 `return &` sites, not thirty separate risks; it
  stays as a watch item, not a ranked item.
- **Static initializer lists.** The shape appears in 25+ places:
  `CheckpointBeats` (`TSet`, game mode), `FarQuests` /
  `DoubleTrustQuests` (save game), the four order tables
  (quest / historic / trials / anchor-chapter, `TArray<FName>`),
  the three `RigChapters` lists (anchor director, anchor-chapter
  director fallback, time-travel manager), the erased-quest
  lists and beat-requirement lists (`EchoTimelineTypes.cpp`),
  `RippleLabels` (destruction, a `UPROPERTY` member init in the
  header), and the chapter map (`TMap`, timeline types). It is
  bog-standard C++ (`TArray`/`TSet` have `initializer_list`
  constructors) and either compiles everywhere or nowhere — the
  one exception is the `UPROPERTY` member-init form
  (`RippleLabels`), which is why the cluster stays ranked (§4 #8)
  rather than dropped. The anchor director's `BuildAnchorOrder`
  is the counterexample that avoids the shape entirely (plain
  `Add` calls).

## 2. What the audit found and fixed

### 2.1 One real logic bug — the autosave fired before the director forwards (fixed in this sprint)

**The bug.** `AEchoGameMode::OnBeatCompleted` did, in order:
`MarkBeatComplete(BeatId)` → `TriggerAutosaveForBeat(BeatId)` →
the four director forwards (`NotifyBeatCompleted`). The directors'
notify paths write state *after* the autosave was already written:

- The trials director's `AdvanceBeatInternal` reports the beat
  (line ~865) and only then writes the live `TrialProgress`
  (`UpdateTrialProgressOnSave`, line ~881) and, for B12, the
  `trials_2_3_open` detour flag (line ~875) — and, for the last
  beat, `FinishTrial`'s completion flag (line ~889).
- The quest director's `AdvanceStageInternal` reports the beat
  (line ~458) and only then broadcasts and runs `FinishQuest`
  (line ~473: `QuestsDone` / scrip / the historic completion flag).
- The historic and anchor-chapter directors apply their beat
  effects before their own reports, but their finish detection
  and completion-flag asks run after the report returns.

Eleven checkpoint beats are trial beats — B12, T2B.12, T3B.12,
T4B.7, T5B.7, T6B.7, T7B.7, T4B.1, T5B.1, T6B.1, T7B.1
(`IsAutosaveCheckpointBeat`, `EchoGameMode.cpp:469`) — so the
autosave at each of them was written one beat behind on live
`TrialProgress`, and at B12 it was also missing
`trials_2_3_open`. A crash-and-resume from that autosave would
show `TrialProgress["T1"]` as 11 instead of 12 and leave Trials
2–3 locked until B12 was replayed. The quest / historic beats
are not checkpoints today, so their post-report writes were not
observably stale — but the ordering was wrong for them in the
same way, and the fix makes all four directors correct at once.

**Before** (`EchoGameMode.cpp`, `OnBeatCompleted`):
```cpp
	CurrentSave->MarkBeatComplete(BeatId);
	TriggerAutosaveForBeat(BeatId);
	// A quest stage beat completed by another director advances
	// the quest chain (ECHO-CODE-24): ...
	if (AEchoQuestDirector* QuestDirector = GetQuestDirector())
	{
		QuestDirector->NotifyBeatCompleted(BeatId);
	}
	// ... historic, trials, anchor-chapter forwards ...
```

**After** (same function — the call moves to the end, after the
anchor-chapter forward):
```cpp
	CurrentSave->MarkBeatComplete(BeatId);
	// A quest stage beat completed by another director advances
	// the quest chain (ECHO-CODE-24): ...
	if (AEchoQuestDirector* QuestDirector = GetQuestDirector())
	{
		QuestDirector->NotifyBeatCompleted(BeatId);
	}
	// ... historic, trials, anchor-chapter forwards ...
	// The autosave fires AFTER the director forwards, not before
	// them (ECHO-CODE-29): the directors' NotifyBeatCompleted
	// paths write state the autosave must capture — the trials
	// director's live TrialProgress + the B12 detour flag
	// (trials_2_3_open), the quest director's FinishQuest
	// (QuestsDone / scrip / the historic completion flag), and
	// the historic / anchor-chapter beat effects. Firing it
	// first wrote the autosave one beat behind on every trial
	// checkpoint (B12, T2B.12, T3B.12, T4B.7–T7B.7, T4B.1–T7B.1):
	// TrialProgress read one lower, and at B12 the detour flag
	// was missing — a crash-and-resume from that autosave left
	// Trials 2–3 locked until B12 was replayed. The forwards
	// never re-report (each director's bReportingBeat guard),
	// so moving the save later cannot loop.
	TriggerAutosaveForBeat(BeatId);
```

The move is safe: `SaveToSlot` (inside `TriggerAutosaveForBeat`)
does not call `OnBeatCompleted`, and no forward re-reports (§1.3).
It also matches the principle sprint 22 stated for the
time-travel manager — the save update runs after the state change
— which `OnBeatCompleted` itself was violating for the four new
directors. The only other autosave caller,
`EchoPauseMenu.cpp:66` (`SaveToSlot(TEXT("autosave"))` on a manual
pause-menu save), is unrelated and untouched.

### 2.2 Three stale doc pins (fixed)

- `Docs/cpp-dialogue-director.md` §2.1 said the dialogue tables
  carry 242 em dashes — the generated file carries 244 `\u2014`
  escapes, all of them `\u2014`, and the validator's field-for-field
  test hook confirms the table matches the Python directors
  exactly. The doc pin was simply off by 2; now 244.
- `Docs/UNREAL-BUILD-GUIDE.md` said "after code sprint 22 …
  103 local commits" and "code sprints 1–22" — now sprint 29,
  110 local commits, sprints 1–29 (with the six new directors
  named in the module summary).
- `Docs/GROK-HANDOFF.md` said "all twenty-two" — now
  "all twenty-nine", with sprints 23–28 named.
- `Docs/cpp-module.md` gains the ECHO-CODE-29 ticket entry.

### 2.3 The sprint-19 fixes are still in place

Verified by reading, not by trusting the old docs:

- `EchoAudioDirector.cpp:168` — `PlaySoundAtLocation(World, Sound,
  Location, FRotator::ZeroRotator, GetSfxVolumeFactor())` (was
  :151 in sprint 19, :157 in audit 2; the line moved when later
  sprints edited the file). The pre-fix 4-argument call is gone.
  `cpp_validate.py` also checks both the fixed call and the
  absence of the old call.
- `EchoCombatComponent.cpp:13` still includes
  `GameFramework/DamageType.h` (checked by `cpp_validate.py`).
- `EchoEncounterDirector.cpp` still does **not** include the
  unused `EchoPatrolData.h` (checked by `cpp_validate.py`).

## 3. Per-sprint flagged-line status

"Resolved" means settled by reading the current code or by a fix in
this sprint. "Still open" means it needs UBT/UHT on Hunter's laptop
and is in §4 (or noted as a runtime/PIE check, not a compile risk).
Sprint 19's §5 already covers sprints 1–18; audit 2's §3.4 covers
19–21 in full. This section covers 19–22 briefly (line-number
updates only) and 23–28 in full.

- **Sprint 19 (consolidated 12):** #1 `FString(1, ANSICHAR)` —
  still open (§4 #1, still `EchoSaveLoader.cpp:294` / `:299`).
  #2 `Payload->Values.Add` — still open (§4 #2, still `:738`).
  #3 `PlaySoundAtLocation` fix — **still fixed** (§2.3; verify
  the fix compiles). #4 `TMap<FName, TObjectPtr<...>>`
  UPROPERTYs — still open (§4 #4; now five sites — see sprint 23
  #6). #5 static `FName` definitions in
  `EchoLevelLoader.cpp:19–21` — still open as a check; the
  definitions match the header declarations at
  `EchoLevelLoader.h:198–200`. #6 sight post-process members +
  `AddOrUpdateBlendable` — still open (§4 #5; the blendable call
  is still at `EchoTimelineSightEffect.cpp:222`). #7
  `CreateLevelSequencePlayer` + playback-settings fields — still
  open (§4 #6; the call is unchanged by sprints 23–28). #8
  `SpawnSystemAtLocation` 9 args — still open (the call at
  `EchoToolEffects.cpp:127` still passes 9 args in the documented
  order; now also-watch, see §4). #9 state-machine `UFUNCTION`
  overrides + `FString&` out param — still open (also-watch).
  #10 `TSet<FName>` / `TMap<FName, int32>` UPROPERTYs — still open
  (`EchoSaveGame.h` now has five `TSet<FName>` members and three
  `TMap` members). #11 out-ref params on `UFUNCTION`s — still
  open (§4 #11). #12 fall montage hook — still open (§4 #12;
  `AddDynamic` / `RemoveDynamic` still present in
  `EchoEnemy.cpp:187` / `:208`).
- **Sprint 20 (12 items):** #1/#2 `SoundMix->SoundClassEffects`
  + `FSoundClassAdjuster` fields — still open (§4 #3).
  #3 `PushSoundMixModifier` / `PopSoundMixModifier` + pop-then-
  re-push — still open (folded into §4 #3's text and also-watch;
  the pop-then-push in `ApplyDuckingContext` is load-bearing if
  the engine ignores a re-push of an already-pushed mix). #4
  `CreateDefaultSubobject<UEchoSoundMix>` — still open (cluster,
  now 12 sites — see §4 also-watch). #5
  `CreateDefaultSubobject<UEchoPaperTearRipple>` — still open
  (same cluster). #6 `TArray<FName> RippleLabels` initializer
  list in the header — still open (§4 #8, at
  `EchoDestruction.h:193`). #7 timer binding to `AdvanceRipple`
  — resolved (audit 2). #8 `Mesh->GetNumMaterials()` — resolved
  (audit 2). #9 `UMaterialInstanceDynamic::Create` — resolved
  (audit 2). #10 `SpawnSystemAttached` 8-arg order — resolved
  (audit 2). #11 `SetFloatParameter` — resolved as far as reading
  can take it (audit 2; behaviour is a PIE check). #12
  `TObjectPtr<UNiagaraSystem>` / `TObjectPtr<UNiagaraComponent>`
  with only forward declarations — still open (cluster;
  `EchoConvoyVehicles.h:48–49`).
- **Sprint 21 (12 items):** #1 plain `double` member — still open
  (now at `EchoGameMode.h:564`; also-watch). #2 the `private:`
  section after `protected:` — still open (now at
  `EchoGameMode.h:553` `protected:` / `:558` `private:`; also-
  watch). #3 `HAL/PlatformTime.h` + `FPlatformTime::Seconds()` —
  still open (include at `EchoGameMode.cpp:20`, calls at `:266`
  and `:283` — lines unchanged). #4 `static_cast<float>`
  double-to-float narrowing — still open (at `:277`). #5 static
  local `TSet<FName>` initializer list — still open (§4 #8, at
  `EchoGameMode.cpp:469`; the same shape as the `DoubleTrustQuests`
  set in `EchoSaveGame.cpp:92`). #6 `RecordSessionPlaytime()`
  called from `SaveToSlot` and `WritePythonSaveToSlot` — still
  open (calls at `:608` and `:853`; neither caller is const).
  #7 `ResetSessionPlaytimeClock()` on every path that assigns
  `CurrentSave` — still open (calls at `:573`, `:585`, `:591`,
  `:643`, plus the definition at `:456`). #8 `FName == TEXT(...)`
  in `GetTrustGateThreshold` — still open (at
  `EchoSaveGame.cpp:120` / `:124`). #9 static `UFUNCTION
  (BlueprintCallable, BlueprintPure)` on a `USaveGame` — still
  open (§4 #10). #10 static `UFUNCTION(BlueprintCallable,
  BlueprintPure)` on the game mode — still open (§4 #10; the
  declaration is at `EchoGameMode.h:125`). #11
  `SaveToSlot(TEXT("autosave"))` with the default `UserIndex = 0`
  — still open (at `EchoGameMode.cpp:493`). #12 the removed
  per-tick accrual — resolved (audit 2).
- **Sprint 22 (consolidated 12):** superseded by §4 below. The
  two deliberate non-reports (referenced sequences, anchor jumps)
  are unchanged and still enforced by `cpp_validate.py`. The
  `ReportBeatCompleted` helpers are unchanged in shape; the one
  ordering assumption inside them — that the autosave fires
  before the forwards — is **fixed in this sprint** (§2.1).
- **Sprint 23 (dialogue, 12 items):** #1 `GetVoLineId` inline
  `FName(*FString::Printf(...))` — still open (§4 #7, at
  `EchoDialogueData.h:122`). #2 `\u2014` escapes in `TEXT()`
  literals (244) — **resolved as far as reading can take it**:
  all 244 escapes are `\u2014`, the six generated data files
  carry zero raw non-ASCII bytes in code lines, and the
  validator decodes the escapes and compares the real strings
  field-for-field; the fallback (UTF-8 with BOM, raw em dashes)
  is recorded in the sprint-23 doc. It drops off the ranked list
  (the residual is MSVC accepting universal character names in a
  wide literal, which is legal C++). #3 `TArray<FEchoDialogueChoice>`
  by value from `UFUNCTION(BlueprintCallable, BlueprintPure)` —
  still open (§4 #9; the director's getter is inline in the
  header at `EchoDialogueDirector.h:177`, the HUD's is at
  `EchoHUD.cpp:475`). #4 `DECLARE_DYNAMIC_MULTICAST_DELEGATE_
  FourParams` with an `FString` (`FOnDialogueChoicePicked`) —
  still open (also-watch; the module now has six four-param
  delegates with an `FString`, all broadcast-arity-verified).
  #5 static `UFUNCTION` `GetEffectiveTimedSeconds` taking
  `EEchoDifficultyMode` — still open (§4 #10; the include-cycle
  half is resolved — `EchoCombatTypes.h` includes only
  `CoreMinimal.h` and its generated header, and the enum is
  `UENUM(BlueprintType)`). #6 `TMap<FName, TObjectPtr<USoundBase>>`
  `VoLineSounds` — still open (§4 #4, the fifth `TMap` site). #7
  `VoAudio->IsPlaying()` on a `UAudioComponent` — **resolved as
  far as reading can take it**: `IsPlaying()` is the standard
  `UAudioComponent` method, and the duck-clearing logic reads it
  in `Tick` (`EchoAudioDirector.cpp:254`); what stays open is
  only the behaviour question (it returns false once the sound
  finishes), which is a PIE check, not a compile risk. #8
  `ApplyDucking` with the two dialogue contexts — **resolved**:
  the contexts exist in the generated audio data (5 contexts,
  checked by `cpp_validate.py`), and `ApplyDucking` replaces
  the current context, so a first application with no prior duck
  is the normal case. #9 `RecordDialoguePick` USTRUCT assignment
  into `DialogueLog` — **resolved**: `FDialoguePick` is a
  `USTRUCT` with default member inits; `FDialoguePick Pick;
  Pick.BeatId = ...; DialogueLog.Add(Pick);` needs no constructor.
  #10 `EndPlay` override signature — **resolved**: `virtual void
  EndPlay(const EEndPlayReason::Type EndPlayReason) override`
  matches `AActor::EndPlay`, with the `Super::EndPlay` call.
  #11 `GetAvailableChoices` returning an empty temporary —
  **resolved**: return-by-value copy, no lifetime surprise.
  #12 the double `Cast<AEchoGameMode>` in `OpenSession` +
  `GetDifficulty()` — **resolved**: `GetDifficulty()` is a public
  `UFUNCTION`, `EchoGameMode.h` is included, and the cast pattern
  is used four times in the same file.
- **Sprint 24 (quest, 8 items):** #1 `GetHistoricCompleteFlag`
  inline `FName(*FString::Printf(...))` with
  `ToString().ToLower()` — still open (§4 #7, at
  `EchoQuestData.h:154–155`). #2 `GetQuestOrder` static `TArray`
  initializer list — still open (§4 #8, at
  `EchoQuestData.cpp:19`). #3 `FOnQuestErased` ThreeParams with
  an `ETimelineState` — **resolved as far as reading can take
  it**: the enum is `UENUM(BlueprintType)` in
  `EchoTimelineTypes.h`, included in this header, and the
  broadcast args were verified (`QuestId, OldState, NewState`).
  It stays a low watch (first delegate in the module carrying
  that enum). #4 `GetAvailableQuests` `TArray<FName>` by value
  from `UFUNCTION` — still open (§4 #9, at
  `EchoQuestDirector.h:186`). #5 `RemoveDynamic` in `EndPlay` —
  **resolved**: it matches the `AddDynamic` binding in
  `BeginPlay` (same handler, verified by the scanner); the other
  three `RemoveDynamic` sites match too. #6 `OnBeatCompleted`
  calls `GetQuestDirector()` per beat; broadcast safety —
  **resolved in full**: the four-scan cost is negligible (§1.2),
  the broadcast chains were traced with no re-entrancy path
  (§1.3), and the autosave-ordering half is **fixed in this
  sprint** (§2.1). #7 `Save->QuestsDone.Add` / `Flags.Add` /
  `ErasedLog.Add(Entry)` — **resolved**: public `UPROPERTY`
  containers, and the stack-built `FEchoErasedEntry` needs no
  constructor. #8 `GetStageIndexFromSave(const FEchoQuestSpec&
  Spec) const` — **resolved**: it is a plain method, not a
  `UFUNCTION` — UHT never sees the declaration, so the struct-
  by-const-reference shape is ordinary C++.
- **Sprint 25 (anchor, 12 items):** #1 `FindMicroRipple` /
  `FindBeatEffect` returning a pointer into a `static TArray` —
  still open as a watch (§1.5; the tables are built once and
  never appended to after). #2 `BuildAnchorOrder` static
  `TArray` built with `Add` calls — **resolved as far as reading
  can take it**: plain `Add` calls, no initializer list — the
  safer shape, and the pattern the other order tables could
  switch to. #3 `FOnMicroRippleApplied` FourParams with an
  `FString` — still open (also-watch; broadcast verified). #4
  static `UFUNCTION` `GetReturnChapter` / `GetReturnMap` —
  still open (§4 #10). #5 `IdString[0] != TEXT('H')` —
  **resolved**: `FString::operator[]` returns a `TCHAR`,
  `TEXT('H')` is a `TCHAR` literal, and the `Len() < 2` guard
  runs first. #6 `FCString::Atoi(*NumberPart)` after
  `IsNumeric()` — **resolved**: `CoreMinimal.h` brings
  `FCString` in, and `IsNumeric()` guards the parse. #7
  `LowerId.StartsWith(TEXT("h"))` after
  `ToString().ToLower()` — **resolved**: `LowerId` is a named
  local in the `.cpp`, not a temporary (only the header inline
  builders use the temporary form — §4 #7). #8
  `Director->ParadoxHeadache` — **resolved**: a public
  `UPROPERTY` (`EchoAnchorDirector.h:260`, under `public:` at
  :130). #9 `RemoveDynamic` in `EndPlay` — **resolved** (same
  as sprint 24 #5). #10 HUD `GetKnownAnchors` /
  `GetAvailableAnchors` / `GetTravelledAnchors` returning
  `TArray<FName>` by value — still open (§4 #9). #11
  `TObjectPtr<ATimeTravelManager> CachedManager` as a
  `UPROPERTY`-less plain member — **resolved**: a `TObjectPtr`
  resolves through its handle + serial number and yields
  `nullptr` after the object is destroyed, so a stale cache
  fails safe on the null check; the actors are level-owned and
  the cache is re-bound in `BeginPlay`. #12 a generated header
  with two plain structs, only `CoreMinimal.h` — still open
  (also-watch; the same shape now in six data headers — if UHT
  chokes on one it chokes on all six, and UHT skips headers
  with no U-macros and no `.generated.h` include).
- **Sprint 26 (historic, 12 items):** #1
  `GetHistoricOpenFlag` / `GetHistoricCompleteFlag` inline +
  `ToLower()` — still open (§4 #7, at
  `EchoHistoricData.h:138` / `:150`). #2 `GetChapterOrder`
  static `TArray` initializer list — still open (§4 #8, at
  `EchoHistoricData.cpp:20`). #3 `FindBeat` pointer into a
  `TArray`; `FindChapterForBeat` pointer into a `static TMap`
  value — still open as a watch (§1.5). #4
  `FOnHistoricChoiceMade` FourParams with an `FString` — still
  open (also-watch). #5 `FOnHistoricProgressChanged` ThreeParams
  with two `int32` — still open (also-watch). #6 static
  `UFUNCTION` `GetReturnChapter` / `GetReturnMap` — still open
  (§4 #10). #7 `FString::Printf(TEXT("Beat %d of %d — %s"), ...)`
  em dash literal — **resolved as far as reading can take it**:
  the file is UTF-8 (UE's default `/utf-8`), and the same bytes
  already appear as raw em dashes inside `TEXT()` string
  literals in `EchoAnchorData.cpp` ("105 CE, Luoyang — Cai Lun
  and paper", etc.) — one shared source-encoding assumption,
  not three separate risks. #8 `FindAnchorDirector` /
  `FindGameMode` `TActorIterator` / `Cast` includes —
  **resolved**: `EngineUtils.h`, `EchoGameMode.h`, and
  `EchoAnchorDirector.h` are included in the `.cpp`. #9
  `OnBeatCompleted` calls `GetHistoricDirector()` per beat —
  **resolved** (same as sprint 24 #6); the autosave-ordering
  half is **fixed** (§2.1). #10 HUD progress getters calling
  `CachedHistoricDirector->GetActiveChapterId()` inside the
  getter — **resolved**: the null check sits one line above and
  `GetCompletedBeatCount` takes the `FName` by value. #11
  `GetBeatIndexFromSave(const FEchoHistoricChapterSpec& Spec)
  const` — **resolved**: plain method, not a `UFUNCTION`
  (same as sprint 24 #8). #12 generated header with four plain
  structs — still open (also-watch, same as sprint 25 #12).
- **Sprint 27 (trials, 12 items):** #1 `FindTrialForBeat`
  iterating a `static const TMap` and returning a pointer into
  it — **half resolved**: the iteration is over `GetTrials()`,
  which returns `const TMap&` (no copy); the pointer half stays
  a watch (§1.5). #2 `GetTrialOrder` static `TArray` initializer
  list — still open (§4 #8, at `EchoTrialsData.cpp:23`). #3
  `FOnTrialChoiceMade` / `FOnTrialCompleted` FourParams with an
  `FString` — still open (also-watch). #4
  `FOnTrialsProgressChanged` (two `int32`) and
  `FOnTrialBeatFailed` (two `FName` + `FString`) — still open
  (also-watch). #5 `Printf` em dash literal — **resolved** (same
  as sprint 26 #7). #6 `IsTrialComplete`'s `-1` ambiguity —
  **resolved**: `GetBeatIndexFromSave(*Spec) < 0 &&
  FindSaveGame() != nullptr` — the second check is exactly what
  distinguishes "chain finished" from "no save loaded". #7
  `Save->Flags.Add(TEXT("trials_2_3_open"))` raw literal vs the
  spec's `OpenFlag` — **resolved as matching**: the table's Trial
  2 `OpenFlag` IS `trials_2_3_open`
  (`EchoTrialsData.cpp:499`), and the spec carries no
  `DetourFlag` field (only `DetourChapter` / `DetourMap` /
  `DetourFromBeat`), so the literal is the only way to name it
  without a generator change. Drift note: if the table's
  `OpenFlag` ever changes, this literal does not follow — the
  validator's test hook 2 checks the flag, so a drift fails
  loudly rather than silently. #8 `GetBeatIndexFromSave(const
  FEchoTrialSpec& Spec) const` — **resolved**: plain method, not
  a `UFUNCTION`. #9 generated header with four plain structs —
  still open (also-watch). #10 `OnBeatCompleted` calls
  `GetTrialsDirector()` per beat — **resolved** (same as sprint
  24 #6); the autosave-ordering half is **fixed** (§2.1) — and
  this is the director where the fix is observable (the trial
  checkpoints). #11 HUD progress getters chained call —
  **resolved** (same as sprint 26 #10). #12 `FindSaveGame` /
  `FindGameMode` `Cast` includes — **resolved**: `EchoGameMode.h`
  is included in the `.cpp`.
- **Sprint 28 (anchor-chapter, 14 items):** #1
  `GetAnchorOpenFlag` / `GetAnchorCompleteFlag` inline +
  `ToLower()` — still open (§4 #7, at
  `EchoAnchorChapterData.h:207` / `:220`). #2 `GetChapterOrder`
  static `TArray` initializer list — still open (§4 #8, at
  `EchoAnchorChapterData.cpp:23`). #3 `FindBeat` pointer into a
  `TArray`; `FindChapterForBeat` pointer into a `static TMap`
  value — still open as a watch (§1.5). #4
  `FOnAnchorChapterChoiceMade` FourParams with an `FString` —
  still open (also-watch). #5 `FOnAnchorChapterProgressChanged`
  (two `int32`) and `FOnAnchorChapterFixedPointTouched` (two
  `FName` + `FString`) — still open (also-watch). #6 static
  `UFUNCTION` `GetReturnChapter` / `GetReturnMap` — still open
  (§4 #10). #7 `Printf` em dash literal — **resolved** (same as
  sprint 26 #7). #8 fallback message `Printf(TEXT("PARADOX
  SNAP-BACK: %s ... %.0f"), ...)` — **resolved**: the format
  matches the anchor director's `GetFixedPointMessage` text
  exactly; the one difference is rounding (`%.0f` is
  round-half-even, `FMath::RoundToInt` is round-half-away), so
  the displayed headache could differ by 1 only when the meter
  sits at exactly x.5 — display-only, fallback path only. #9
  `IsTravelUnlocked` fallback static `RigChapters` initializer
  list — still open as a shape (§4 #8); **resolved as matching**:
  the list is verbatim the anchor director's (13b, 13c, 14, 15,
  16, 17, 18, 19, E), and the anchor director is consulted first
  when one is placed, so the fallback only runs with no director
  in the level. #10 `FindAnchorDirector` / `FindGameMode`
  includes — **resolved** (same as sprint 26 #8). #11
  `OnBeatCompleted` calls `GetAnchorChapterDirector()` per beat
  (four scans) — **resolved** (same as sprint 24 #6); the
  autosave-ordering half is **fixed** (§2.1). #12 HUD progress
  getters chained call — **resolved** (same as sprint 26 #10).
  #13 `GetBeatIndexFromSave(const FEchoAnchorChapterSpec& Spec)
  const` — **resolved**: plain method, not a `UFUNCTION`. #14
  generated header with four plain structs — still open
  (also-watch).

## 4. Consolidated ranked list — lines to check first on Hunter's laptop

Merged from sprints 19–28, de-duplicated, re-verified against the
current files. Ranked by likelihood of breaking the first compile.
This is the single first-compile list now — it supersedes
`Docs/cpp-beat-hook-audit2.md` §4. Items marked RESOLVED in §3 are
not repeated here.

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
   `VolumeAdjuster`, `PitchAdjuster`), plus
   `UGameplayStatics::PushSoundMixModifier(World, SoundMix)` /
   `PopSoundMixModifier(World, SoundMix)`.** (Sprint 20 #1/#2/#3.)
   Confirm the member is public and writable at runtime, the
   field names in 5.8, whether the struct needs
   `VoiceCenterChannelVolumeAdjuster` / `bApplyToChildren` set
   explicitly or defaults hold, that the 5.8 push/pop signatures
   take the world context object first, and that popping then
   re-pushing the same mix is the way to re-apply edited
   adjusters — if the engine ignores a re-push of an
   already-pushed mix, the pop-then-push in
   `ApplyDuckingContext` is load-bearing.
4. **The `TMap<FName, TObjectPtr<...>>` UPROPERTYs with only a forward
   declaration of the value type.** (Sprint 19 #4, sprint 23 #6.)
   `EchoAudioDirector.h` (`MusicCueSounds` / `SfxSounds` /
   `AmbienceSounds` / `VoLineSounds` — `USoundBase`),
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
7. **The `FName(*FString::Printf(...))` inline builders with
   `.ToLower()` on a temporary.** (Sprints 23 #1, 24 #1, 26 #1,
   28 #1.) `EchoDialogueData.h:122` (`GetVoLineId`),
   `EchoQuestData.h:154` (`GetHistoricCompleteFlag`),
   `EchoHistoricData.h:138` / `:150` (`GetHistoricOpenFlag` /
   `GetHistoricCompleteFlag`),
   `EchoAnchorChapterData.h:207` / `:220` (`GetAnchorOpenFlag` /
   `GetAnchorCompleteFlag`) — all of the form
   `FName(*FString::Printf(TEXT("historic_%s_complete"),
   *ChapterId.ToString().ToLower()))`. The construction itself
   is sound (`FString::Printf` returns a value, `FName(const
   TCHAR*)` copies it into the name table, the temporary lives
   to the end of the full expression), and calling the non-const
   `ToLower()` on an rvalue is legal C++ — the only way this
   breaks is if UE 5.8's `FString::ToLower` is lvalue-ref-
   qualified, which it is not in 5.x as far as can be checked
   from this VM. The `.cpp` forms of the same construction
   (`EchoAnchorDirector.cpp:212/:283/:286`,
   `TimeTravelManager.cpp:508`, `EchoDestruction.cpp:21/:54`)
   use named locals or no `ToLower()` and are unambiguously
   fine. If UBT rejects the header forms, build the name in the
   `.cpp` instead (or in a named local first).
8. **Static `TArray` / `TSet` initializer lists.** (Sprints 7 #1/#2,
   9 #4, 20 #6, 21 #5, 24 #2, 25 #9, 26 #2, 27 #2, 28 #2/#9.)
   One shared assumption in 25+ places:
   `EchoGameMode.cpp:469` (`CheckpointBeats`, `TSet`),
   `EchoSaveGame.cpp:83` / `:92` (`FarQuests` / `DoubleTrustQuests`),
   the four order tables (`EchoQuestData.cpp:19`,
   `EchoHistoricData.cpp:20`, `EchoTrialsData.cpp:23`,
   `EchoAnchorChapterData.cpp:23`), the three `RigChapters`
   lists (`EchoAnchorDirector.cpp:122`,
   `EchoAnchorChapterDirector.cpp:577`,
   `TimeTravelManager.cpp:266`), the erased-quest and
   beat-requirement lists (`EchoTimelineTypes.cpp`), and the
   `UPROPERTY` member-init form (`EchoDestruction.h:193`,
   `RippleLabels`). `TArray`/`TSet` have `initializer_list`
   constructors, so this should hold — but if it does not, it
   breaks everywhere at once. The safe shape is already in the
   module: the anchor director's `BuildAnchorOrder` builds its
   list with plain `Add` calls, and the game mode's
   `IsAutosaveCheckpointBeat` could switch to it the same way.
9. **`TArray` returned by value from `UFUNCTION(BlueprintCallable,
   BlueprintPure)`.** (Sprints 23 #3, 24 #4, 25 #10.)
   `EchoDialogueDirector.h:177` (`GetAvailableChoices`,
   `TArray<FEchoDialogueChoice>` — the first `TArray<USTRUCT>`
   return in the module; the HUD's copy at
   `EchoHUD.cpp:475`), `EchoQuestDirector.h:186`
   (`GetAvailableQuests`, `TArray<FName>`), `EchoHUD.cpp`
   (`GetKnownAnchors` / `GetAvailableAnchors` /
   `GetTravelledAnchors`, `TArray<FName>`). A `TArray` return by
   value should hold; the `USTRUCT`-array form is the one to
   watch.
10. **`static UFUNCTION(BlueprintCallable, BlueprintPure)`.**
    (Sprints 21 #9/#10, 23 #5, 25 #4, 26 #6, 28 #6.)
    `GetTrustGateThreshold` (save game),
    `IsAutosaveCheckpointBeat` (game mode,
    `EchoGameMode.h:125`), `GetEffectiveTimedSeconds`
    (dialogue director — takes an `EEchoDifficultyMode`, which
    is `UENUM(BlueprintType)`), `GetReturnChapter` /
    `GetReturnMap` (anchor, historic, and anchor-chapter
    directors — `FName` returns). Static `UFUNCTION`s are used
    across the module; confirm UHT picks each one up the same
    way.
11. **Out-ref params on `UFUNCTION`s.** (Sprints 4 #7, 6 #6, 12 #8.)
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
cluster for plain `UObject` subobjects — now 12 sites
(`UEchoFailStateListener` + `UEchoAudioDirector` on the game mode,
`UEchoLevelLoader` on the manager, `UEchoToolEffects` on the
encounter director, `UEchoConvoyChase` + the four state machines +
`UEchoDestruction` on the set-piece director, `UEchoSoundMix` on
the audio director, `UEchoPaperTearRipple` on the destruction hook)
— the same shape in twelve places, so it compiles or breaks
everywhere at once; the new delegate shapes (six four-param
delegates with an `FString`, three three-param delegates with two
`int32`, one with an `ETimelineState`, two with two `FName`s and an
`FString` — all broadcast-arity-verified, §1.4); the pointer returns
into the static generated tables (§1.5); the six generated data
headers with plain structs and no `.generated.h` include (sprints
9 #11, 25 #12, 26 #12, 27 #9, 28 #14); the `double
SessionPlaytimeStartSeconds` plain member (`EchoGameMode.h:564`)
and the `private:` after `protected:` layout (`:553` / `:558`);
`EchoToolEffects.cpp:127` `SpawnSystemAtLocation` with 9 arguments
(verified against the documented 5.8 order — kept here because a
nine-argument call is one typo from a different overload);
`EchoStateMachines.h` — `UFUNCTION` virtual methods overridden in
subclasses *without* re-marking `UFUNCTION`; `VoAudio->IsPlaying()`
(`EchoAudioDirector.cpp:254`); the `\u2014` escapes (1,345 across
the six new data files — verified pure-ASCII code, §3 sprint 23
#2) and the literal em dashes in `Printf` format strings and in
`EchoAnchorData.cpp` string literals (one shared UTF-8 source
assumption); `HAL/PlatformTime.h` + `FPlatformTime::Seconds()`
(`EchoGameMode.cpp:20`, calls at `:266` / `:283`); the
`static_cast<float>` double-to-float narrowing at `:277`;
`RecordSessionPlaytime()` called from `SaveToSlot` (`:608`) and
`WritePythonSaveToSlot` (`:853`); `ResetSessionPlaytimeClock()` on
every `CurrentSave` path (`:573`, `:585`, `:591`, `:643`);
`FName == TEXT(...)` in `GetTrustGateThreshold`
(`EchoSaveGame.cpp:120` / `:124`); `SaveToSlot(TEXT("autosave"))`
with the default `UserIndex = 0`; and the `TMap<TObjectPtr<
ULightComponent>, float>` private member on the audio director
(sprint 17 #9).

## 5. Per-file findings table

78 headers / 78 sources. "Fwd" = forward-declared types in that
header (the module-wide pattern — see §4 #4 for the `TMap` subset
that is actually risky). "New" = added in sprints 23–28.
"Changed" = touched by sprints 23–28. Everything not listed here
was re-scanned clean by the mechanical pass and is unchanged since
audit 2 (its §4 table still stands for those files). "Fixed" =
changed in this sprint.

| File | Fwd | Findings |
|---|---|---|
| EchoDialogueData.h/.cpp | 0 | New (sprint 23). GENERATED table: 258 beats, 520 choices, 244 `\u2014` escapes, zero raw non-ASCII bytes in code lines. `GetVoLineId` inline builder (§4 #7). `FindChoice` pointer return (§1.5). |
| EchoDialogueDirector.h/.cpp | 4 | New (sprint 23). `TArray<USTRUCT>` return (§4 #9); static `UFUNCTION` with enum param (§4 #10); four-param `FString` delegate (also-watch). `EndPlay` signature, ducking contexts, `RecordDialoguePick` path, double game-mode cast — all resolved (§3). |
| EchoQuestData.h/.cpp | 0 | New (sprint 24). GENERATED table: 97 quests, 634 stage beats, 297 `\u2014` escapes. `GetHistoricCompleteFlag` inline builder (§4 #7); `GetQuestOrder` init list (§4 #8). |
| EchoQuestDirector.h/.cpp | 2 | New (sprint 24). `TArray<FName>` return (§4 #9); `ETimelineState` delegate (resolved, §3); `RemoveDynamic` (resolved); `GetStageIndexFromSave` plain method (resolved). |
| EchoAnchorDirectorData.h/.cpp | 0 | New (sprint 25). GENERATED table: 57 ripples, 48 beat effects, 54 arrival beats, 39 `\u2014` escapes. Pointer returns (§1.5). `BuildAnchorOrder` uses `Add` calls (the safe shape). |
| EchoAnchorDirector.h/.cpp | 3 | New (sprint 25). Static `UFUNCTION` returns (§4 #10); `IdString[0]`, `FCString::Atoi`, `ParadoxHeadache`, `RemoveDynamic`, plain `TObjectPtr` cache — all resolved (§3). |
| EchoHistoricData.h/.cpp | 0 | New (sprint 26). GENERATED table: 40 chapters, 332 beats, 90 choice effects, 45 beat effects, 496 `\u2014` escapes. Inline flag builders (§4 #7); `GetChapterOrder` init list (§4 #8); pointer returns (§1.5). |
| EchoHistoricDirector.h/.cpp | 4 | New (sprint 26). Static `UFUNCTION` returns (§4 #10); two-int32 progress delegate (also-watch); `GetBeatIndexFromSave` plain method (resolved); HUD chained getters (resolved). |
| EchoTrialsData.h/.cpp | 0 | New (sprint 27). GENERATED table: 7 trials, 169 beats, 68 choice effects, 8 fail states, 199 `\u2014` escapes. `GetTrialOrder` init list (§4 #8); `FindTrialForBeat` iterates the `const TMap&` (resolved half). |
| EchoTrialsDirector.h/.cpp | 2 | New (sprint 27). Four-param `FString` delegates + two-int32 progress delegate (also-watch); `IsTrialComplete` `-1` (resolved); `trials_2_3_open` literal matches the table (resolved); `GetBeatIndexFromSave` plain method (resolved). |
| EchoAnchorChapterData.h/.cpp | 0 | New (sprint 28). GENERATED table: 3 chapters, 64 beats, 34 choice effects, 6 beat effects, 70 `\u2014` escapes. Inline flag builders (§4 #7); `GetChapterOrder` init list (§4 #8); pointer returns (§1.5). |
| EchoAnchorChapterDirector.h/.cpp | 3 | New (sprint 28). Static `UFUNCTION` returns (§4 #10); `RigChapters` fallback matches the anchor director verbatim (resolved as matching); fallback message format (resolved, §3); `GetBeatIndexFromSave` plain method (resolved). |
| EchoGameMode.h/.cpp | 15 | Changed. **Fixed:** autosave now fires after the four director forwards (§2.1). Four `TActorIterator` scans per beat (§1.2). `double` member now at `:564`, `protected:` `:553` / `private:` `:558` (also-watch). `CheckpointBeats` static `TSet` (§4 #8). |
| EchoHUD.h/.cpp | 13 | Changed. Binds all six new directors in `BindWorldActors` (re-tried in `Tick`); `TArray<FName>` progress getters (§4 #9); chained director calls in the progress getters (resolved, §3). |
| EchoSaveGame.h/.cpp | 0 | Changed. `RecordDialoguePick` (resolved, §3); `AddScrip`; five `TSet<FName>` + three `TMap` UPROPERTYs (audit-19 #10, still open). |
| EchoAudioDirector.h/.cpp | 4 | Changed. `PlayVoLine` / `StopVoLine` / `IsVoLinePlaying` / `VoLineSounds` (the fifth `TMap` site, §4 #4). `PlaySoundAtLocation` fix still in place (§2.3). |
| TimeTravelManager.h/.cpp | 3 | Changed. Consults the anchor director (availability, A5 lock, fixed point, paradox cost, message); own identical computation is the fallback. No include cycle (forward declarations in the headers, full includes in the `.cpp` files). |
| ECHO.Build.cs | — | Clean. Modules unchanged since audit 2: Core, CoreUObject, Engine, InputCore, EnhancedInput, GameplayTasks, AIModule, UMG, Json, Niagara, LevelSequence, MovieScene, GeometryCollectionEngine. The six new directors need no new module. |
| ECHO.uproject / Config/DefaultEngine.ini | — | Clean. Engine 5.8, module `ECHO` Runtime/Default. `GameInstanceClass=/Script/ECHO.EchoGameInstance` set (sprint 14). `GlobalDefaultGameMode` still the template Blueprint until after a successful compile + PIE movement test (deliberate). |

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD` — including the
  dialogue-choice, quest-tracker, anchor-list, historic-progress,
  trials-progress, and anchor-chapter-progress panels —
  `WBP_SaveMenu`, `WBP_DialogueChoice`, `WBP_PauseMenu`, the
  loading screen) — designer/laptop steps; the C++ code-behind
  is done (sprints 11, 13, 23–28) and `ShowSaveMenu` /
  `ShowPauseMenu` return false until the widget classes are
  assigned on a game-mode Blueprint child.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded. `PlayVoLine` broadcasts the line id when no sound
  is assigned; the `VoLineSounds` map is empty by default.
- The asset list for Hunter's laptop: `M_SightOutline`
  (post-process material, stencil 1, `"SightIntensity"` scalar),
  `P_Smoke` (Cascade particle system, ~20 s, ~800 cm), `NS_Smoke`
  (Niagara system), `M_EnemyFall` (fall montage —
  `AEchoEnemy::FallMontage`, null until assigned), the 29 MRQ
  preset assets, the 4 `LevelSequence` assets, the SoundMix asset
  (`M_ECHO_Mix`), geometry-collection assets (StationPlatform 40
  pieces, station roof, ElevatedTrack, Chicago flat door panel,
  lab door panel), `BP_Convoy` / `BP_RamCar` / helicopter meshes
  + rotor Niagara (`NS_RotorWash`), the four tool `.ogg` files
  (`S_FlareIgnition` / `S_FlareBurnLoop` / `S_SmokePop` /
  `S_SmokeHiss` — the `SFX_EVENTS` entries exist since sprint 18,
  the files are still to pull), `M_RippleTear`, and the 108
  sourced Poly Haven assets + their Material Instances.
- A proper fall animation/montage beyond the hook (the hook is
  done; the montage asset is not).
- The scrip shop: `AddScrip` pays scrip in, but there is no spend
  path — `hub_economy.py` ITEMS has no C++ shop UI, by the Python
  doc's own "Data-level only" note.
- The quest journal viewer (the `menus.py` journal: Echoes /
  Ledger / journals / conversations / Erased) — the save already
  carries `QuestsDone` and `ErasedLog` for it, but no C++ journal
  widget or viewer exists.
- Every chapter type now has a C++ director (intro / trial / Josh
  / historic / trials / anchor-chapter, plus the dialogue, quest,
  and anchor directors that serve them). What remains unbuilt in
  C++ is the play layer underneath them, not another director:
  the UMG widget layouts, the vehicle / weapon / spider /
  elevator assets, and the recorded VO.

## 7. First-compile steps for the laptop

1. Pull all 110 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on Hunter's
   go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list in §4 top-down — start with §4 #1
   (`FString(1, ANSICHAR)`) and #2 (`Payload->Values.Add`), then
   the SoundMix member/fields (#3), then the `TMap` UPROPERTYs
   (#4), then the sight post-process members (#5) and the
   sequence-player call (#6), then the new `FName` builders (#7).
   The fixed autosave ordering (§2.1) should already compile —
   it is a moved call, not a new API — but verify the behaviour
   it fixes: clear a trial checkpoint beat and confirm the
   autosave slot holds the post-beat `TrialProgress`.
4. If UBT reports a missing module, enable the plugin first
   (Niagara and Geometry Collection are already enabled in the
   `.uproject`; LevelSequence/MovieScene ship with Sequencer).
5. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays the
   fallback until then).
6. PIE-test the autosave fix (§2.1): load a save at S0, complete
   Trial 1 through B12 — the autosave slot must hold
   `TrialProgress["T1"]` = 12 (not 11) and the
   `trials_2_3_open` flag. Complete T2B.12 — the autosave must
   hold `TrialProgress["T2"]` = 20 (T2B.12 is the 20th beat of
   the 30-beat T2 chain in table order; the pre-fix autosave
   read 19). Then PIE-test
   every flow in the sprint docs' "Still needs the laptop"
   sections and all 567 QA cases in `Docs/qa-playtest.md` (all NOT RUN).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No
push (no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
