# ECHO C++ — fourth full-module compile-readiness audit (ECHO-CODE-34)

Code sprint 34, Nov 22, 2026. Audit 3 (`Docs/cpp-compile-readiness-3.md`)
is stale — sprints 30–33 added three new directors (hub, campaign,
intro) plus three generated data tables, a seventh `OnBeatCompleted`
forward, and the save-slot delete, and touched the game mode, the HUD,
the save game, the save loader, and the save menu. This is the pass
that re-checks the whole module against that new surface, so the
first compile on Hunter's laptop is worked from a list that is
current, not from one written before a third of the directors
existed.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see "Lines to check
first" below (§4), which is now the single first-compile list for the
module (it supersedes `Docs/cpp-compile-readiness-3.md` §4; that doc
and `Docs/cpp-beat-hook-audit2.md` stay as the sprint-29 and
sprint-22 records).

**Current state:** 125 total commits (124 Cooper + Hunter's initial
repo commit), tree clean, `Source/ECHO/` 73 headers / 73 sources.
No gameplay counts changed (audit + pin cleanup, not content):
1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72
encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces,
54 anchors, 258 dialogue beats, 520 dialogue choices, 634 quest
beats, 332 historic beats, 169 trial beats, 64 anchor-chapter beats,
207 hub beats, 214 campaign beats, 33 intro beats, 57 micro-ripples,
48 beat effects, 54 arrival beats, 520 QA cases all NOT RUN.

## 1. Method

Three passes, in order — the same method as sprints 19, 22, and 29,
re-run against the current tree:

1. **Mechanical scan** (`/tmp/echo_audit34.py`, run against the
   committed tree — not kept in the repo, it is a one-off audit
   harness like sprint 19's, sprint 22's, and sprint 29's): every
   `.h` has a matching `.cpp` and vice versa; every `.cpp`
   includes its own header first; `GENERATED_BODY()` present for
   every `UCLASS`/`USTRUCT`/`UINTERFACE`; every `UFUNCTION`
   declaration matched to a `ClassName::` definition and vice versa
   (skipping `BlueprintImplementableEvent`, interface functions,
   and engine lifecycle overrides); every dynamic multicast
   delegate's `Broadcast` arg count matched to its declaration;
   every `AddDynamic` / `RemoveDynamic` binding matched to a
   `UFUNCTION` handler; every forward-declared type checked for
   by-value use; brace/paren/bracket balance with a proper scanner
   (block comments, then line comments, then strings, then char
   literals). Raw output: 4 findings. All 4 are the known false
   positives from the interface (see §1.1) — the real findings are
   §2. The scan also produced inventories for the audit's focus
   areas: every `FName(*FString::Printf(...))` site (9), every
   `.ToString().ToLower()` site, every `TActorIterator` scan in
   the game mode, every `ReportBeatCompleted` /
   `NotifyBeatCompleted` / `bReportingBeat` site, every
   `IsPlaying()` call, every static `TArray`/`TSet` initializer
   list, and every `\u` escape in the generated tables (1,561,
   all `\u2014`).
2. **Manual re-check of every flagged line from sprints 19–33.**
   Every "lines to check first" entry in
   `Docs/cpp-compile-readiness.md` (§3, sprint 19),
   `Docs/cpp-mix-ripple-rotor.md` (§6, sprint 20),
   `Docs/cpp-director-hooks.md` ("Lines to check first", sprint 21),
   `Docs/cpp-beat-hook-audit2.md` (§4, sprint 22),
   `Docs/cpp-dialogue-director.md` (§5, sprint 23),
   `Docs/cpp-quest-director.md` (§5, sprint 24),
   `Docs/cpp-anchor-director.md` (§5, sprint 25),
   `Docs/cpp-historic-director.md` (§5, sprint 26),
   `Docs/cpp-trials-director.md` (§5, sprint 27),
   `Docs/cpp-anchor-chapter-director.md` (§5, sprint 28),
   `Docs/cpp-hub-director.md` (§5, sprint 30),
   `Docs/cpp-campaign-director.md` (§5, sprint 31),
   `Docs/cpp-intro-director.md` (§5, sprint 32), and
   `Docs/cpp-save-delete.md` (§5, sprint 33) was re-read against
   the current code and marked resolved / still open / fixed in
   this sprint (see §3). Where a line could be settled by reading
   the code (counts, uniqueness, signatures, include presence,
   access specifiers, literal-vs-table agreement), it was settled
   here; where it needs UBT/UHT, it stays open and lands in the
   consolidated list in §4.
3. **Cross-director wiring check + cross-file API grep + doc-pin
   sweep.** The seven `TActorIterator` scans per beat in
   `OnBeatCompleted`, the broadcast-mid-`OnBeatCompleted` chains,
   the delegate signatures across all nine directors, the
   generated-table pointer returns, and the static
   `TArray`/`TMap` initializer lists were each checked as a
   system, not as isolated lines (see §1.2–§1.5). Every function
   the new wiring calls from another file was grepped for its
   declaration. Every doc pin on commit counts, file counts, and
   escape counts was re-checked against the live tree (see §2.2).

### 1.1 Scanner false positives (no change — documented so the next audit does not re-litigate them)

- **[ufn] `EchoInteractableInterface.h`: `GetInteractionPrompt` /
  `Interact` / `CanInteract` declared, no definition** — correct:
  interface functions are implemented by implementers, never in
  the interface `.cpp` (sprint 19 §2.4 [C]).
- **[ufn-rev] `EchoInteractionComponent.cpp` defines
  `IEchoInteractable::Execute_Interact` with no header
  declaration** — correct: `Execute_*` is the UHT-generated
  interface dispatch the component calls; it is declared in the
  interface's generated header, never in a handwritten one.
- **Zero findings** in the [pair], [first], [gen], [fwdval],
  [deleg], [dyn], and [bal] categories: all 61 header/source pairs
  match, every `.cpp` includes its own header first, every
  `GENERATED_BODY()` matches its U-macro count (the interface's
  1-vs-2 is the known correct shape), no forward-declared type is
  used by value, every delegate broadcast matches its
  declaration's arg count, every `AddDynamic` / `RemoveDynamic`
  binding names a declared `UFUNCTION`, and all 146 C++ files
  balance at 0. The reverse direction (own-class definitions with
  no header declaration) was checked separately: 0 mismatches
  after the two interface false positives above.

### 1.2 The seven TActorIterator scans per beat

`AEchoGameMode::OnBeatCompleted` calls `GetQuestDirector()`,
`GetHistoricDirector()`, `GetTrialsDirector()`,
`GetAnchorChapterDirector()`, `GetHubDirector()`,
`GetIntroDirector()`, and `GetCampaignDirector()` on every
completed beat — seven `TActorIterator` scans, in that order,
after `MarkBeatComplete` and before `TriggerAutosaveForBeat`
(`EchoGameMode.cpp:614`, `:628`, `:642`, `:659`, `:675`, `:694`,
`:711`, autosave at `:732`). Each getter returns the first actor
of its class in the world (`GetWorld()` null-guarded, like every
other finder in the game mode). Cost: seven iterator constructions
per beat completion. Beats complete a few times a minute in play;
each scan is O(actors in the level). Negligible — the same cost as
the `IsInDanger` per-tick scan the module already ships, and far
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
  The campaign director has no report path at all — it never
  calls `ReportBeatCompleted`, so it has no `bReportingBeat`
  guard to need one, and its forward can never re-enter. The
  broadcasts inside the forwards (`OnQuestCompleted`,
  `OnHistoricChapterCompleted`, `OnTrialCompleted`,
  `OnAnchorChapterCompleted`, `OnMicroRippleApplied`,
  `OnHubChapterCompleted` / `OnHubEndingLensesChanged`,
  `OnIntroChapterCompleted`, `OnCampaignChapterCompleted` /
  `OnCampaignCompleted`) go to the HUD and to widgets; no listener
  in the module calls `OnBeatCompleted`. The anchor director's
  `ApplyMicroRipple` (called from the historic / anchor-chapter
  effect paths) broadcasts only. The time-travel manager's shift
  report and the anchor director's arrival-beat report enter
  `OnBeatCompleted` from outside, never from inside a forward.
- **The state-write order is the audit-29 rule, and all seven
  forwards now comply.** The autosave fires after all seven
  forwards (`EchoGameMode.cpp:732`). The three new directors'
  notify-path writes were checked one by one: the hub director's
  `ApplyBeatEffect` + `UpdateEndingLensesOnSave` run before its
  report (`EchoHubDirector.cpp:1016`, `:1033` vs `:1049`), so a
  newly earned ending lens lands before the autosave; the intro
  director's `intro_complete` write runs before its report
  (`EchoIntroDirector.cpp:706` vs `:739`), so the S04 checkpoint
  autosave captures it; the campaign director writes no save
  state at all — it only tracks the order and broadcasts — so
  its position relative to the autosave cannot stale anything.
  The dialogue director's own report path is unaffected in
  ordering (its flag is set in `RecordDialoguePick` before the
  report), and the encounter / cinematic / set-piece directors
  report after their own state changes, as sprint 22
  established.
- **One ordering nit, checked and left alone.** The intro
  director's `intro_complete` write sits before the
  already-complete / stale-forward check in
  `AdvanceBeatInternal` (`EchoIntroDirector.cpp:704`, check at
  `:708`). On the report path that is harmless — the flag is
  idempotent (`TSet::Add`) and the beat is complete, so the flag
  is earned anyway. On the notify path a stale forward would
  write the flag for a beat that never completed — but the only
  caller of `NotifyBeatCompleted` is `OnBeatCompleted`, which
  marks the beat before forwarding, so a stale S04 forward is
  unreachable in practice. No change made; the next audit should
  re-check this line if `NotifyBeatCompleted` ever gains a
  second caller.

### 1.4 Delegate signatures across directors

Nine directors declare 48 dynamic multicast delegates (dialogue
5, quest 5, anchor 5, historic 5, trials 6, anchor-chapter 6,
hub 8, intro 6, campaign 7). The module total is 109
`DECLARE_DYNAMIC_MULTICAST_DELEGATE*` sites (scanner count).
Every `Broadcast` call in the module was checked against its
declaration for arity (mechanical scan, 0 mismatches) and the 21
new delegates were spot-checked for types against their HUD
`BlueprintImplementableEvent` twins — all match:
`FOnHubChapterCompleted` (three `FName`) ↔
`OnHubChapterCompleted` (`EchoHUD.h:875`);
`FOnHubEndingLensesChanged` (zero params) ↔
`OnHubEndingLensesChanged` (`EchoHUD.h:906`);
`FOnHubChoiceMade` (three `FName` + `FString`) ↔ the HUD's
`OnHubChoiceMade`; `FOnIntroChoiceMade` (three `FName` +
`FString`) ↔ `OnIntroChoiceMade` (`EchoHUD.h:932`);
`FOnIntroStoryBeatNoted` (`FName` + `FString`) ↔
`OnIntroStoryBeatNoted` (`EchoHUD.h:938`);
`FOnCampaignChapterCompleted` (four `FName`) ↔
`OnCampaignChapterCompleted` (`EchoHUD.h:979`);
`FOnCampaignCompleted` (one `FName`) ↔ `OnCampaignCompleted`
(`EchoHUD.h:985`); `FOnCampaignProgressChanged` (`FName` + two
`int32`) ↔ `OnCampaignProgressChanged` (`EchoHUD.h:995`).
All 21 new delegates' HUD bindings (`AddDynamic` in
`BindWorldActors`: hub 8 at `EchoHUD.cpp:231–238`, intro 6 at
`:250–255`, campaign 7 at `:267–273`) match declared
`UFUNCTION` handlers — the scanner's [dyn] category is clean,
including the four `RemoveDynamic` sites (enemy fall montage,
cinematic referenced-sequence finish, quest timeline-state
binding, anchor jump binding).

### 1.5 Generated-table pointer returns and static initializer lists

- **Pointer returns.** Every `Find*` that returns a pointer does
  so into a function-local static table built exactly once by a
  `Build*()` call and returned by `const&` — `GetTrials()` /
  `GetChapters()` / `GetQuests()` / `GetDialogues()` /
  `GetMicroRipples()` / `GetBeatEffects()` / `GetArrivalBeats()` /
  `GetCampaignBeats()` / `GetChapterOrder()` are all that shape,
  and no table is ever appended to after construction. The three
  new data headers follow it exactly (`EchoHubData.h:243`
  `return &Beat`, `EchoIntroData.h:224` `return &Beat`, and the
  campaign data's `FindChapterForBeat` the same way). A pointer
  into one stays valid for the caller's use; the risk would only
  appear if a table were ever rebuilt after first use, and
  nothing does that. This is one shared assumption across ~35
  `return &` sites, not thirty-five separate risks; it stays as
  a watch item, not a ranked item.
- **Static initializer lists.** The shape appears in 30+ places:
  `CheckpointBeats` (`TSet`, game mode), `FarQuests` /
  `DoubleTrustQuests` (save game), the seven order tables (quest /
  historic / trials / anchor-chapter / hub / campaign / intro,
  `TArray<FName>`), the four `RigChapters` lists (anchor
  director, anchor-chapter director fallback, time-travel
  manager, hub director fallback), the erased-quest lists and
  beat-requirement lists (`EchoTimelineTypes.cpp`),
  `RippleLabels` (destruction, a `UPROPERTY` member init in the
  header), and the chapter map (`TMap`, timeline types). It is
  bog-standard C++ (`TArray`/`TSet` have `initializer_list`
  constructors) and either compiles everywhere or nowhere — the
  one exception is the `UPROPERTY` member-init form
  (`RippleLabels`), which is why the cluster stays ranked (§4 #8)
  rather than dropped. Two notes new in this audit: the hub
  data's three order lists (`EchoHubData.cpp:25` /
  `:57` / `:82` — combined, Josh, Rivers) use the explicit
  `FName(TEXT(...))` form per element, the safer shape; the
  campaign (`EchoCampaignData.cpp:23` / `:61` / `:93`) and intro
  (`EchoIntroData.cpp:22`) order lists use bare `TEXT(...)`
  elements, the same implicit-conversion form as the older order
  tables. The anchor director's `BuildAnchorOrder` is still the
  counterexample that avoids the shape entirely (plain `Add`
  calls).

## 2. What the audit found and fixed

### 2.1 No new real compile bugs — and one old item resolved by reading

**No new real compile bugs.** The mechanical scan is clean apart
from the two known interface false positives (§1.1), and every
flagged line from sprints 19–33 re-reads as either still open
(needs UBT/UHT, §4) or resolved by reading (§3). The three new
directors introduce no new API shape: their `ReportBeatCompleted`
helpers (hub, intro) reuse the exact
`Cast<AEchoGameMode>(World->GetAuthGameMode())` shape sprint 22
already uses, the campaign director never reports at all, and
their `TActorIterator` finders, `TSet`/`TMap` containers, and
`FString::Printf` progress texts are the same shapes the module
already ships.

**One old item resolved by reading — `ResetSessionPlaytimeClock`
on every `CurrentSave` path (sprint 21 #7).** Audit 3 left this
open with four call sites. Re-checked against the current file:
there are five `CurrentSave =` assignments in
`EchoGameMode.cpp` — `StartNewGame` (`:534`), two load-failure
fresh saves (`:746`, `:758`), `AdoptLoadedSave` (`:763`), and
`LoadSaveFromSlot` (`:812`) — and a `ResetSessionPlaytimeClock()`
call follows every one of them (`:535`, `:747`, `:759`, `:765`,
`:817`; definition at `:559`). The playtime clock cannot start
from a stale value on any save-load path. This drops off the
ranked list's also-watch (it was never a ranked item, only a
watch); the `RecordSessionPlaytime()` calls from `SaveToSlot`
(`:782`) and `WritePythonSaveToSlot` (`:1080`) stay a watch item
(neither caller is const, which is what the check needs).

### 2.2 Stale doc pins (fixed)

- `Docs/cpp-compile-readiness-3.md` pinned "110 total commits" /
  "55 headers / 55 sources" and "all 110 C++ files balance at 0"
  (§1.1) plus the §5 table header "55 headers / 55 sources" —
  audit-3-time snapshots, four sprints stale. Updated to 115 total
  commits (114 Cooper + Hunter's initial repo commit), 61 headers
  / 61 sources, and 122 C++ files, with a superseded note at the
  top of that doc. Its §3 per-sprint status text is the audit-3
  record and was left untouched.
- `Docs/GROK-HANDOFF.md` said "all thirty-one" and its sprint
  list stopped at sprint 31 — now "all thirty-four", with sprints
  32 (intro director), 33 (save-slot delete), and 34 (this audit)
  named.
- `Docs/UNREAL-BUILD-GUIDE.md` said "after code sprint 31 …
  112 local commits" and "code sprints 1–30" — now sprint 34,
  115 local commits, sprints 1–34, with the intro director, the
  save-slot delete, and this audit named in the module summary.
- `Docs/cpp-module.md` gains the ECHO-CODE-34 ticket entry.
- Deliberately left: the per-sprint docs pin their own sprint's
  counts (e.g. `Docs/cpp-anchor-chapter-director.md` says 55
  headers / 55 sources — sprint 28's count at its time, and
  `Docs/cpp-beat-hook-audit2.md` says 103 commits / 43 headers).
  Those are historical records of what the tree looked like when
  the sprint landed, the same way audit 2's pins were left alone
  by audit 3. Only the documents the validators enforce as
  current (this audit doc, audit 3's doc, the build guide, the
  Grok handoff) are refreshed.

### 2.3 The sprint-19 fixes are still in place

Verified by reading, not by trusting the old docs:

- `EchoAudioDirector.cpp:168` — `PlaySoundAtLocation(World, Sound,
  Location, FRotator::ZeroRotator, GetSfxVolumeFactor())` (was
  :151 in sprint 19, :157 in audit 2, :168 in audit 3 — the line
  has not moved since audit 3). The pre-fix 4-argument call is
  gone. `cpp_validate.py` also checks both the fixed call and the
  absence of the old call.
- `EchoCombatComponent.cpp:13` still includes
  `GameFramework/DamageType.h` (checked by `cpp_validate.py`).
- `EchoEncounterDirector.cpp` still does **not** include the
  unused `EchoPatrolData.h` (checked by `cpp_validate.py`).

### 2.4 The sprint-29 fix is still in place

Verified by reading `EchoGameMode.cpp:600–733` in full:
`MarkBeatComplete` first, then the seven director forwards in
order (quest `:614`, historic `:628`, trials `:642`,
anchor-chapter `:659`, hub `:675`, intro `:694`, campaign `:711`),
then `TriggerAutosaveForBeat` exactly once at `:732`, after all
of them. The comment above the autosave call now names the hub
director's ending-lens writes alongside the trial, quest, and
historic writes. `cpp_validate.py` now checks all seven forwards
(audit 3's validator checked five — the intro and campaign
forwards are new in this audit's validator).

## 3. Per-sprint flagged-line status

"Resolved" means settled by reading the current code or by a fix in
this sprint. "Still open" means it needs UBT/UHT on Hunter's laptop
and is in §4 (or noted as a runtime/PIE check, not a compile risk).
Sprint 19's §5 already covers sprints 1–18; audit 3's §3 covers
19–28 in full and 23–28 in detail. This section covers 19–22
briefly (line-number updates only), 23–28 in brief (carried from
audit 3 — nothing moved except the line numbers noted), and 30–33
in full.

- **Sprint 19 (consolidated 12):** #1 `FString(1, ANSICHAR)` —
  still open (§4 #1, now `EchoSaveLoader.cpp:295` / `:300`).
  #2 `Payload->Values.Add` — still open (§4 #2, now `:739`).
  #3 `PlaySoundAtLocation` fix — **still fixed** (§2.3; verify
  the fix compiles). #4 `TMap<FName, TObjectPtr<...>>`
  UPROPERTYs — still open (§4 #4; now six sites — see sprint 30
  note below). #5 static `FName` definitions in
  `EchoLevelLoader.cpp:19–21` — still open as a check; the
  definitions match the header declarations at
  `EchoLevelLoader.h:198–200`. #6 sight post-process members +
  `AddOrUpdateBlendable` — still open (§4 #5; the blendable call
  is still at `EchoTimelineSightEffect.cpp:222`). #7
  `CreateLevelSequencePlayer` + playback-settings fields — still
  open (§4 #6; the call is now at
  `EchoCinematicDirector.cpp:238`). #8
  `SpawnSystemAtLocation` 9 args — still open (the call at
  `EchoToolEffects.cpp:127` still passes 9 args in the documented
  order). #9 state-machine `UFUNCTION` overrides + `FString&`
  out param — still open (also-watch). #10 `TSet<FName>` /
  `TMap<FName, int32>` UPROPERTYs — still open
  (`EchoSaveGame.h` has five `TSet<FName>` members and three
  `TMap` members, unchanged since audit 3). #11 out-ref params on `UFUNCTION`s
  — still open (§4 #11). #12 fall montage hook — still open (§4
  #12; `Montage_Play` at `EchoEnemy.cpp:179`, `AddDynamic` /
  `RemoveDynamic` still present at `:187` / `:208`).
- **Sprint 20 (12 items):** #1/#2 `SoundMix->SoundClassEffects`
  + `FSoundClassAdjuster` fields — still open (§4 #3; push at
  `EchoSoundMix.cpp:33`, pop at `:46`, member access at `:61` /
  `:73`). #3 `PushSoundMixModifier` / `PopSoundMixModifier` +
  pop-then-re-push — still open (folded into §4 #3's text and
  also-watch). #4 `CreateDefaultSubobject<UEchoSoundMix>` —
  still open (cluster, still 12 plain-`UObject` sites — see §4
  also-watch; no new sites in sprints 30–33). #5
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
  (now at `EchoGameMode.h:660`; also-watch). #2 the `private:`
  section after `protected:` — still open (now at
  `EchoGameMode.h:649` `protected:` / `:654` `private:`; also-
  watch). #3 `HAL/PlatformTime.h` + `FPlatformTime::Seconds()` —
  still open (include at `EchoGameMode.cpp:29`, calls at `:544`
  and `:561` — the calls moved when sprints 30–33 edited the
  file). #4 `static_cast<float>` double-to-float narrowing —
  still open (at `:555`). #5 static local `TSet<FName>`
  initializer list — still open (§4 #8, at
  `EchoGameMode.cpp:572`; the same shape as the
  `DoubleTrustQuests` set in `EchoSaveGame.cpp:92`). #6
  `RecordSessionPlaytime()` called from `SaveToSlot` and
  `WritePythonSaveToSlot` — still open (calls at `:782` and
  `:1080`; neither caller is const). #7
  `ResetSessionPlaytimeClock()` on every path that assigns
  `CurrentSave` — **resolved** (§2.1: all five assignments are
  followed by a reset). #8 `FName == TEXT(...)` in
  `GetTrustGateThreshold` — still open (at
  `EchoSaveGame.cpp:120` / `:124`). #9 static `UFUNCTION
  (BlueprintCallable, BlueprintPure)` on a `USaveGame` — still
  open (§4 #10). #10 static `UFUNCTION(BlueprintCallable,
  BlueprintPure)` on the game mode — still open (§4 #10; the
  declaration is at `EchoGameMode.h:147`). #11
  `SaveToSlot(TEXT("autosave"))` with the default `UserIndex = 0`
  — still open (at `EchoGameMode.cpp:596`). #12 the removed
  per-tick accrual — resolved (audit 2).
- **Sprint 22 (consolidated 12):** superseded by §4 below. The
  two deliberate non-reports (referenced sequences, anchor jumps)
  are unchanged and still enforced by `cpp_validate.py`. The
  `ReportBeatCompleted` helpers are unchanged in shape; the
  campaign director is the first director with no report path at
  all (§1.3).
- **Sprint 23 (dialogue, 12 items):** #1 `GetVoLineId` inline
  `FName(*FString::Printf(...))` — still open (§4 #7, at
  `EchoDialogueData.h:122` — the line moved when the file was
  re-read; the construction is unchanged). #2 `\u2014` escapes
  in `TEXT()` literals (244) — **resolved as far as reading can
  take it** (audit 3; the total is now 1,561 across nine files,
  all `\u2014`, zero raw non-ASCII bytes in code lines — see
  §1.5). #3 `TArray<FEchoDialogueChoice>` by value from
  `UFUNCTION(BlueprintCallable, BlueprintPure)` — still open (§4
  #9; the director's getter is inline in the header at
  `EchoDialogueDirector.h:177`, the HUD's is now at
  `EchoHUD.cpp:532`, header `EchoHUD.h:270`). #4
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams` with an
  `FString` (`FOnDialogueChoicePicked`) — still open (also-watch;
  the module now has nine four-param delegates with an
  `FString`, all broadcast-arity-verified). #5 static
  `UFUNCTION` `GetEffectiveTimedSeconds` taking
  `EEchoDifficultyMode` — still open (§4 #10; the declaration
  is at `EchoDialogueDirector.h:192`). #6 `TMap<FName,
  TObjectPtr<USoundBase>>` `VoLineSounds` — still open (§4 #4,
  the sixth `TMap` site, at `EchoAudioDirector.h:372`). #7
  `VoAudio->IsPlaying()` — resolved as far as reading can take
  it (audit 3; PIE check only). #8 `ApplyDucking` contexts —
  resolved (audit 3). #9 `RecordDialoguePick` USTRUCT assignment
  — resolved (audit 3). #10 `EndPlay` override signature —
  resolved (audit 3). #11 `GetAvailableChoices` empty temporary
  — resolved (audit 3). #12 double `Cast<AEchoGameMode>` —
  resolved (audit 3).
- **Sprint 24 (quest, 8 items):** #1 `GetHistoricCompleteFlag`
  inline `FName(*FString::Printf(...))` with
  `ToString().ToLower()` — still open (§4 #7, at
  `EchoQuestData.h:154`). #2 `GetQuestOrder` static `TArray`
  initializer list — still open (§4 #8, at
  `EchoQuestData.cpp:19`). #3 `FOnQuestErased` ThreeParams with
  an `ETimelineState` — resolved as far as reading can take it
  (audit 3). #4 `GetAvailableQuests` `TArray<FName>` by value
  from `UFUNCTION` — still open (§4 #9, at
  `EchoQuestDirector.h:186`). #5 `RemoveDynamic` in `EndPlay` —
  resolved (audit 3). #6 `OnBeatCompleted` calls
  `GetQuestDirector()` per beat; broadcast safety — resolved in
  full (audit 3 + §1.2–§1.3 here: seven scans now, still
  negligible; no recursion path; autosave after all forwards).
  #7 `Save->QuestsDone.Add` / `Flags.Add` / `ErasedLog.Add` —
  resolved (audit 3). #8 `GetStageIndexFromSave(const
  FEchoQuestSpec& Spec) const` — resolved (audit 3).
- **Sprint 25 (anchor, 12 items):** #1 `FindMicroRipple` /
  `FindBeatEffect` returning a pointer into a `static TArray` —
  still open as a watch (§1.5). #2 `BuildAnchorOrder` static
  `TArray` built with `Add` calls — resolved as far as reading
  can take it (audit 3). #3 `FOnMicroRippleApplied` FourParams
  with an `FString` — still open (also-watch; broadcast
  verified). #4 static `UFUNCTION` `GetReturnChapter` /
  `GetReturnMap` — still open (§4 #10, at
  `EchoAnchorDirector.h:236` / `:241`). #5 `IdString[0] !=
  TEXT('H')` — resolved (audit 3). #6 `FCString::Atoi` after
  `IsNumeric()` — resolved (audit 3). #7 `LowerId.StartsWith`
  after `ToString().ToLower()` — resolved (audit 3). #8
  `Director->ParadoxHeadache` — resolved (audit 3). #9
  `RemoveDynamic` in `EndPlay` — resolved (audit 3). #10 HUD
  `GetKnownAnchors` / `GetAvailableAnchors` /
  `GetTravelledAnchors` returning `TArray<FName>` by value —
  still open (§4 #9; now at `EchoHUD.cpp:559` / `:564` /
  `:569`). #11 `TObjectPtr<ATimeTravelManager> CachedManager`
  as a `UPROPERTY`-less plain member — resolved (audit 3). #12
  a generated header with two plain structs, only
  `CoreMinimal.h` — still open (also-watch; the same shape now
  in nine data headers).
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
  (§4 #10, at `EchoHistoricDirector.h:407`). #7 `Printf` em dash
  literal — resolved as far as reading can take it (audit 3).
  #8 `FindAnchorDirector` / `FindGameMode` includes — resolved
  (audit 3). #9 `OnBeatCompleted` calls `GetHistoricDirector()`
  per beat — resolved (audit 3 + §1.2 here). #10 HUD progress
  getters chained call — resolved (audit 3). #11
  `GetBeatIndexFromSave(const FEchoHistoricChapterSpec& Spec)
  const` — resolved (audit 3). #12 generated header with four
  plain structs — still open (also-watch).
- **Sprint 27 (trials, 12 items):** #1 `FindTrialForBeat`
  iterating a `static const TMap` — half resolved (audit 3);
  pointer half stays a watch (§1.5). #2 `GetTrialOrder` static
  `TArray` initializer list — still open (§4 #8, at
  `EchoTrialsData.cpp:23`). #3 `FOnTrialChoiceMade` /
  `FOnTrialCompleted` FourParams with an `FString` — still open
  (also-watch). #4 `FOnTrialsProgressChanged` (two `int32`) and
  `FOnTrialBeatFailed` (two `FName` + `FString`) — still open
  (also-watch). #5 `Printf` em dash literal — resolved (audit
  3). #6 `IsTrialComplete`'s `-1` ambiguity — resolved (audit
  3). #7 `Save->Flags.Add(TEXT("trials_2_3_open"))` literal vs
  the spec's `OpenFlag` — resolved as matching (audit 3). #8
  `GetBeatIndexFromSave(const FEchoTrialSpec& Spec) const` —
  resolved (audit 3). #9 generated header with four plain
  structs — still open (also-watch). #10 `OnBeatCompleted`
  calls `GetTrialsDirector()` per beat — resolved (audit 3 +
  §1.2 here). #11 HUD progress getters chained call — resolved
  (audit 3). #12 `FindSaveGame` / `FindGameMode` `Cast`
  includes — resolved (audit 3).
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
  (§4 #10, at `EchoAnchorChapterDirector.h:460` / `:465`). #7
  `Printf` em dash literal — resolved (audit 3).
  #8 fallback message `Printf` rounding — resolved (audit 3).
  #9 `IsTravelUnlocked` fallback static `RigChapters`
  initializer list — still open as a shape (§4 #8); resolved as
  matching the anchor director's list verbatim. #10
  `FindAnchorDirector` / `FindGameMode` includes — resolved
  (audit 3). #11 `OnBeatCompleted` calls
  `GetAnchorChapterDirector()` per beat (four scans) — resolved
  (audit 3 + §1.2 here; seven scans now). #12 HUD progress
  getters chained call — resolved (audit 3). #13
  `GetBeatIndexFromSave(const FEchoAnchorChapterSpec& Spec)
  const` — resolved (audit 3). #14 generated header with four
  plain structs — still open (also-watch).
- **Sprint 29 (third audit, 1 fix):** the autosave fired before
  the director forwards — **fixed in that sprint and still
  fixed** (§2.4: the autosave is at `EchoGameMode.cpp:732`,
  after all seven forwards, exactly once). The three stale doc
  pins it corrected (dialogue 242 → 244, build guide 112, Grok
  twenty-nine → thirty) have themselves gone stale since — the
  guide and handoff pins are refreshed again in this sprint
  (§2.2), and the audit-3 doc's own pins are refreshed to the
  audit-4 tree.
- **Sprint 30 (hub, 12 items):** #1 `UpdateEndingLensesOnSave`:
  the explicit `EarnedSet.Reserve` / `Add` loop and the
  `Save->EndingLensesEarned == EarnedSet` comparison — still
  open as a watch (also-watch; the loop is at
  `EchoHubDirector.cpp:832`, the comparison at `:837`; the
  `TSet` `operator==` is the unverified API half — if UHT/UBT
  rejects it, compare `Num()` + `Contains` per element
  instead). #2 `IsTravelUnlocked`: the fallback `static const
  TArray<FName> RigChapters` initializer list — still open as a
  shape (§4 #8, at `EchoHubDirector.cpp:724`); **resolved as
  matching**: the list is verbatim the anchor director's
  (`EchoAnchorDirector.cpp:122` — 13b, 13c, 14, 15, 16, 17, 18,
  19, E), and the anchor director is consulted first when one
  is placed. #3 `EnterChapter`: the
  `*FEchoTimelineData::StateToString(…)` dereferences inside
  `UE_LOG` — still open as a watch (at
  `EchoHubDirector.cpp:85–86`; the function returns `FString`,
  verified in `EchoTimelineTypes.h` — but the log call is the
  only place this director calls it, same shape as the intro
  director's). #4 `GetCurrentBeatProgressText`:
  `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
  em-dash literal — **resolved as far as reading can take it**
  (same as sprint 26 #7: the file is UTF-8, the generated data
  file already carries `\u` escapes for the same characters).
  #5 `ComputeEarnedEndingLenses`: the `Lens.MaxFarTrust < 0`
  sentinel check and the `continue` chain — still open as a
  watch (at `EchoHubDirector.cpp:901`; a misplaced `continue`
  would silently drop a lens — a logic risk, not a compile
  one, and the validator's test hook 2 exercises the lens
  derivation in Python). #6 `EchoHUD.cpp` — the eight
  `AddDynamic` binds — **resolved**: all eight are present
  (`EchoHUD.cpp:231–238`) and the scanner's [dyn] category is
  clean, including the zero-parameter
  `OnHubEndingLensesChanged` bind. #7 `EchoGameMode.cpp` — the
  fifth forward in `OnBeatCompleted` — **resolved**: the
  forward is at `:675`, after the anchor-chapter forward and
  before `TriggerAutosaveForBeat` at `:732` (audit-29 order;
  the validator now checks all seven forwards). #8
  `EchoHubData.cpp` (generated) — the `\u2014` / `\u2019`
  escapes — **resolved as far as reading can take it**: 195
  occurrences, all `\u2014`, zero raw non-ASCII bytes in code
  lines, and the validator's test hook 1 decodes them back and
  compares field-for-field. #9 `EchoHubDirector.h` — the eight
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations —
  **resolved**: all eight broadcast arities verified by the
  scanner and their HUD event twins checked for matching
  parameter counts (§1.4). #10 `EchoHubDirector.cpp` —
  `ResumeStartedChapter`: the `BeatIndex > 0` resume test —
  still open as a watch (at `:1086`; a `>= 0` would resume a
  fresh chapter and a finished one — a logic risk, not a
  compile one). #11 `EchoHubDirector.cpp` — `RecordHubChoice`:
  the `Save->Flags.Add(Effect->Flag)` before
  `AdvanceBeatInternal(BeatId, true)` — **resolved**: the Add
  is at `:194`, the advance call follows it, so the autosave
  captures the flag. #12 `EchoHubDirector.h` —
  `GetEarnedEndingLenses()` is `const` but reads the save
  through `FindSaveGame()` — still open as a watch (the
  declaration is at `:570`; a `const`-correctness slip anywhere
  in that chain is a compile error).
- **Sprint 31 (campaign, 13 items):** #1 `NotifyBeatCompleted`:
  `FEchoCampaignData::GetCampaignBeats().Last().BeatId` — still
  open as a watch (at `EchoCampaignDirector.cpp:156`; `.Last()`
  on an empty table would crash rather than return — the
  generator asserts 214, so it cannot be empty as generated).
  #2 `GetStateAtBeat`: the `Spec->Beats.Find(Spec->ShiftBeat)` /
  `Find(BeatId)` calls with the `INDEX_NONE` guards, and the
  strict `BeatIndex > ShiftIndex` comparison — still open as a
  watch (at `:486` / `:492`; a `>=` would put B11 in S1 and
  J07.5 in S2 a beat early — a logic risk, not a compile one).
  #3 `IsChapterComplete`: the `GetBeatIndexFromSave(*Spec) < 0
  && FindSaveGame() != nullptr` form — **resolved**: the
  `FindSaveGame()` half is present at `:338`, so a save-less
  level does not report every chapter complete. #4
  `FOnCampaignChapterCompleted` (`DECLARE_DYNAMIC_MULTICAST_
  DELEGATE_FourParams`, four `FName` params) and the matching
  `BlueprintImplementableEvent` — **resolved**: the delegate is
  at `EchoCampaignDirector.h:159`, the HUD event at
  `EchoHUD.h:979`, both four `FName` params (§1.4). #5
  `StartCampaign`: the direct `Save->CurrentChapter =
  TEXT("P")` write and the `GetCampaignCompletedBeats() > 0`
  refuse — **resolved**: the refuse is at `:46`, the write at
  `:61` — refuse before write, and the write stays direct
  (never the game mode's chapter setter). #6 `EchoGameMode.cpp`
  — the sixth forward in `OnBeatCompleted` — **resolved**: the
  forward is at `:711`, after the hub forward and before the
  autosave (the validator now checks all seven). #7
  `EchoCampaignDirector.h` — the `#include
  "TimeTravelManager.h"` — **resolved**: the include is at
  `:148`, and `TimeTravelManager.h` includes only
  `GameFramework/Actor.h`, `EchoAnchorData.h`, and
  `EchoTimelineTypes.h` — nothing in that chain includes the
  campaign director, so there is no circular include. #8
  `CanShiftToNextState` / `GetNextShiftBlockReason`: the
  `Manager->CanShiftTo(Target)` / `Manager->
  GetShiftBlockReason(Target)` calls — **resolved**: the calls
  are at `:590` / `:605`, passing the `ETimelineState` target
  straight through, and the manager declares both with that
  signature (`TimeTravelManager.h` — verified by grep, and the
  campaign director's include of that header is what makes the
  type visible). #9 `EchoHUD.cpp` — the seven `AddDynamic`
  binds — **resolved**: all seven are present
  (`EchoHUD.cpp:267–273`) and the scanner's [dyn] category is
  clean. #10 `UpdateActiveChapterFromSave`: the
  `OnCampaignChapterChanged` broadcast passing `NAME_None` —
  still open as a watch (HUD handlers and Blueprint listeners
  must tolerate a `None` chapter id there — a runtime contract,
  not a compile risk). #11 `GetNextShiftBeat`: the loop skipping
  non-shift beats and rippless shifts — **resolved**: the
  `RippleTo == ETimelineState::Invalid` check is at
  `EchoCampaignDirector.cpp:532–560`, so S04 and J19.4 never
  surface. #12 `ECampaignChapterOwner` (`Intro` / `Trials` /
  `Hub`) — **resolved**: the generated data file writes
  `ECampaignChapterOwner::Intro` etc., and the enum is declared
  in `EchoCampaignDirector.h` — the generator and the header
  agree (the validator's test hook 1 compares the table
  field-for-field). #13 `GetCurrentBeatProgressText`:
  `FString::Printf` em-dash literal — resolved as far as
  reading can take it (same as sprint 30 #4).
- **Sprint 32 (intro, 12 items):** #1 `EchoIntroData.cpp`
  (generated) — the `\u2014` / `\u2019` escapes — **resolved as
  far as reading can take it**: 6 occurrences, all `\u2014`,
  zero raw non-ASCII bytes in code lines. #2
  `AdvanceBeatInternal`: the `Spec->ChapterId ==
  FName(TEXT("5")) && BeatIndex == Spec->Beats.Num() - 1` guard
  for the `intro_complete` write — **resolved**: the guard is
  at `EchoIntroDirector.cpp:704`, the write at `:706`, before
  the already-complete check and before the beat report — with
  the one ordering nit noted in §1.3 (the write sits before the
  stale-forward check; the stale path is unreachable from the
  only caller). #3 `GetCurrentBeatProgressText`:
  `FString::Printf` em-dash literal — resolved as far as
  reading can take it (same as sprint 30 #4). #4 `EchoHUD.cpp`
  — the six `AddDynamic` binds — **resolved**: all six are
  present (`EchoHUD.cpp:250–255`) and the scanner's [dyn]
  category is clean. #5 `EchoGameMode.cpp` — the seventh
  forward in `OnBeatCompleted` — **resolved**: the forward is
  at `:694`, after the hub forward and before the campaign
  forward and the autosave (the validator now checks all
  seven). #6 `EchoIntroDirector.h` — the six
  `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations —
  **resolved**: all six broadcast arities verified by the
  scanner and their HUD event twins checked (§1.4). #7
  `EnterChapter`: the `*FEchoTimelineData::StateToString(…)`
  dereferences inside `UE_LOG` — still open as a watch (same
  shape as the hub director's, §1.4 sprint 30 #3). #8
  `EchoIntroData.h` — `FEchoIntroData::FindChapterForBeat`:
  the `for (const TPair<FName, FEchoIntroChapterSpec>& Pair :
  GetChapters())` iteration and the `&Pair.Value` return —
  **resolved as far as reading can take it**: the iteration is
  over `GetChapters()`, which returns `const TMap&` (no copy),
  and the pointer return is the §1.5 shape. #9
  `ResumeStartedChapter`: the `BeatIndex > 0` resume test —
  still open as a watch (at `EchoIntroDirector.cpp:776`; same
  logic risk as the hub director's). #10 `RecordIntroChoice`:
  the `Save->Flags.Add(Effect->Flag)` before
  `AdvanceBeatInternal(BeatId, true)` — **resolved**: the Add
  is at `:157`, the advance call follows it. #11
  `GetCurrentBeat()` and the other progress getters are `const`
  but read the save through `FindSaveGame()` — still open as a
  watch (a `const`-correctness slip anywhere in that chain is a
  compile error). #12 `IsShiftBeat` / `GetShiftBeatId`:
  `Beat.Mechanic.StartsWith(TEXT("shift"))` — **resolved**:
  the table has exactly one `"shift"` mechanic (S04), and the
  validator's test hook 1 pins that count.
- **Sprint 33 (save delete, 8 items):** #1 `EchoSaveLoader.cpp`
  — `IFileManager::Get().Delete(*FilePath)` — still open as a
  watch (the `Delete` overloads in 5.8 — `RequireExists`
  defaults true, so a missing file returns false; the
  `FileExists` guard above it is what makes a missing file
  count as gone). #2 `EchoSaveLoader.cpp` — `#include
  "HAL/FileManager.h"` — **resolved**: the include is present
  at `:8`. #3 `EchoGameMode.cpp` —
  `UGameplayStatics::DeleteGameInSlot(SlotName, UserIndex)` —
  still open as a watch (the code does not trust the return
  value and re-checks with `DoesSaveGameExist` at `:847`, so a
  signature that returns void would fail at `:846`, not at the
  call). #4 `EchoGameMode.cpp` —
  `UGameplayStatics::DoesSaveGameExist(SlotName, UserIndex)` —
  still open as a watch (confirm it reports on the `.sav` file,
  not the JSON sidecar — the sidecar is checked separately
  through `DeleteFile`). #5 `EchoGameMode.cpp` —
  `SidecarPath + Suffix` where `Suffix` is a `const TCHAR*` —
  still open as a watch (at `:864`; `FString + const TCHAR*`
  concatenation — a missing overload would fail here). #6
  `EchoGameMode.cpp` — `static const TCHAR* BackupSuffixes[]`
  inside the function — **resolved as far as reading can take
  it**: a function-local static array of string literals is
  plain C++, not a UPROPERTY, so UHT never sees it. #7
  `EchoSaveMenu.h` — `OnSlotDeleted(const FString& SlotName,
  bool bSuccess)` as a `BlueprintImplementableEvent` — still
  open as a watch (at `:208`; a signature drift from
  `OnSlotLoaded` / `OnSlotSaved` is a compile error in the
  generated glue, not in this header). #8 `EchoGameMode.cpp` —
  `CreateFreshSave` no longer sets `SlotName` — **resolved**:
  the empty `SlotName` is documented in `EchoSaveGame.h`, the
  label is built from chapter / state / playtime, and
  `SaveToSlot` sets the slot before any file is written, so no
  file is ever written with an empty `slot_name`.

## 4. Consolidated ranked list — lines to check first on Hunter's laptop

Merged from sprints 19–33, de-duplicated, re-verified against the
current files. Ranked by likelihood of breaking the first compile.
This is the single first-compile list now — it supersedes
`Docs/cpp-compile-readiness-3.md` §4. Items marked RESOLVED in §3 are
not repeated here.

1. **`EchoSaveLoader.cpp:295` / `:300` — `FString(1,
   static_cast<ANSICHAR>(Buffer[0]))`.** (Sprint 19 #1.) The
   `(count, char)` `FString` constructor with an `ANSICHAR`
   widened to `TCHAR` — the single most likely first error.
   Fallback: `FString::Chr(Buffer[0])`.
2. **`EchoSaveLoader.cpp:739` — `Payload->Values.Add(Pair.Key,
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
   `ApplyDuckingContext` is load-bearing. (Push at `:33`, pop at
   `:46`, member access at `:61` / `:73`.)
4. **The `TMap<FName, TObjectPtr<...>>` UPROPERTYs with only a forward
   declaration of the value type.** (Sprint 19 #4, sprint 23 #6.)
   `EchoAudioDirector.h` (`MusicCueSounds` / `SfxSounds` /
   `AmbienceSounds` / `VoLineSounds` — `USoundBase`, at `:348` /
   `:354` / `:362` / `:372`), `EchoCinematicDirector.h`
   (`ReferencedSequenceAssets` — `ULevelSequence`, at `:230`),
   `EchoDestruction.h` (`DestructionCollections` —
   `UGeometryCollectionComponent`, at `:159`). Six sites now, up
   from five in audit 3. Plain `TObjectPtr` UPROPERTYs with
   forward declarations are the module-wide pattern and UHT
   accepts them; the `TMap` value form is the one to watch. If
   UHT complains, add the full include to the header
   (`Sound/SoundBase.h`, `LevelSequence.h`,
   `GeometryCollection/GeometryCollectionComponent.h`).
5. **`EchoTimelineSightEffect.cpp` — `SightCamera->PostProcessSettings`
   members (`ColorSaturation` / `FilmGrainIntensity` /
   `VignetteIntensity` / `WhiteTemp` + the `bOverride_*` flags) and
   `SightCamera->AddOrUpdateBlendable(SightOutlineInstance)`
   (at `:222`).** (Sprint 19 #6.) The member names are the thing
   to verify against `PostProcessSettings` in 5.8; the blendable
   must be a `UMaterialInterface`.
6. **`EchoCinematicDirector.cpp:238` —
   `ULevelSequencePlayer::CreateLevelSequencePlayer(this,
   SequenceAsset, Settings, SequenceActor)` and the
   `FMovieSceneSequencePlaybackSettings` fields (`bAutoPlay`,
   `PlayRate`, `bDisableMovementInput`, `bDisableLookAtInput`,
   `bHidePlayer`, `bHideHud`).** (Sprint 19 #7.) Argument order
   and field names to confirm in 5.8.
7. **The `FName(*FString::Printf(...))` inline builders with
   `.ToLower()` on a temporary.** (Sprints 23 #1, 24 #1, 26 #1,
   28 #1, 30 — two new sites.) `EchoDialogueData.h:122`
   (`GetVoLineId`, no `ToLower()` — `FName(*FString::Printf(
   TEXT("%s.%d"), *BeatId.ToString(), InChoiceIndex))`),
   `EchoQuestData.h:154` (`GetHistoricCompleteFlag`),
   `EchoHistoricData.h:138` / `:150` (`GetHistoricOpenFlag` /
   `GetHistoricCompleteFlag`),
   `EchoAnchorChapterData.h:207` / `:220` (`GetAnchorOpenFlag` /
   `GetAnchorCompleteFlag`), and — new since audit 3 —
   `EchoHubData.h:255` / `:266` (`GetRiversOpenFlag` /
   `GetRiversCompleteFlag`, the same `FName(*FString::Printf(
   TEXT("rivers_%s_open"), *ChapterId.ToString().ToLower()))`
   shape). The construction itself is sound (`FString::Printf`
   returns a value, `FName(const TCHAR*)` copies it into the
   name table, the temporary lives to the end of the full
   expression), and calling the non-const `ToLower()` on an
   rvalue is legal C++ — the only way this breaks is if UE
   5.8's `FString::ToLower` is lvalue-ref-qualified, which it
   is not in 5.x as far as can be checked from this VM. The
   `.cpp` forms of the same construction
   (`EchoAnchorDirector.cpp:212/:283/:286`,
   `TimeTravelManager.cpp:508`, `EchoDestruction.cpp:21/:54`)
   use named locals or no `ToLower()` and are unambiguously
   fine. If UBT rejects the header forms, build the name in the
   `.cpp` instead (or in a named local first).
8. **Static `TArray` / `TSet` initializer lists.** (Sprints 7 #1/#2,
   9 #4, 20 #6, 21 #5, 24 #2, 25 #9, 26 #2, 27 #2, 28 #2/#9,
   30 #2.) One shared assumption in 30+ places:
   `EchoGameMode.cpp:572` (`CheckpointBeats`, `TSet`),
   `EchoSaveGame.cpp:83` / `:92` (`FarQuests` / `DoubleTrustQuests`),
   the seven order tables (`EchoQuestData.cpp:19`,
   `EchoHistoricData.cpp:20`, `EchoTrialsData.cpp:23`,
   `EchoAnchorChapterData.cpp:23`, `EchoHubData.cpp:25` / `:57` /
   `:82`, `EchoCampaignData.cpp:23` / `:61` / `:93`,
   `EchoIntroData.cpp:22`), the four `RigChapters` lists
   (`EchoAnchorDirector.cpp:122`,
   `EchoAnchorChapterDirector.cpp:577`,
   `TimeTravelManager.cpp:266`, `EchoHubDirector.cpp:724`), the
   erased-quest and beat-requirement lists
   (`EchoTimelineTypes.cpp`), and the `UPROPERTY` member-init
   form (`EchoDestruction.h:193`, `RippleLabels`).
   `TArray`/`TSet` have `initializer_list` constructors, so this
   should hold — but if it does not, it breaks everywhere at
   once. The safe shape is already in the module: the anchor
   director's `BuildAnchorOrder` builds its list with plain
   `Add` calls, the hub data's three order lists use the
   explicit `FName(TEXT(...))` form per element, and the game
   mode's `IsAutosaveCheckpointBeat` could switch to `Add` calls
   the same way.
9. **`TArray` returned by value from `UFUNCTION(BlueprintCallable,
   BlueprintPure)`.** (Sprints 23 #3, 24 #4, 25 #10.)
   `EchoDialogueDirector.h:177` (`GetAvailableChoices`,
   `TArray<FEchoDialogueChoice>` — the first `TArray<USTRUCT>`
   return in the module; the HUD's copy at
   `EchoHUD.cpp:532`, header `EchoHUD.h:270`),
   `EchoQuestDirector.h:186` (`GetAvailableQuests`,
   `TArray<FName>`), `EchoHUD.cpp` (`GetKnownAnchors` /
   `GetAvailableAnchors` / `GetTravelledAnchors`, `TArray<FName>`,
   at `:559` / `:564` / `:569`). A `TArray` return by value
   should hold; the `USTRUCT`-array form is the one to watch.
10. **`static UFUNCTION(BlueprintCallable, BlueprintPure)`.**
    (Sprints 21 #9/#10, 23 #5, 25 #4, 26 #6, 28 #6.)
    `GetTrustGateThreshold` (save game, `EchoSaveGame.h:205`),
    `IsAutosaveCheckpointBeat` (game mode,
    `EchoGameMode.h:147`), `GetEffectiveTimedSeconds`
    (dialogue director — takes an `EEchoDifficultyMode`, which
    is `UENUM(BlueprintType)`, at `EchoDialogueDirector.h:192`),
    `GetReturnChapter` / `GetReturnMap` (anchor, historic, and
    anchor-chapter directors — `FName` returns, at
    `EchoAnchorDirector.h:236` / `:241`,
    `EchoHistoricDirector.h:407`, and
    `EchoAnchorChapterDirector.h:460` / `:465`). Static
    `UFUNCTION`s are used across the module; confirm UHT picks
    each one up the same way.
11. **Out-ref params on `UFUNCTION`s.** (Sprints 4 #7, 6 #6, 12 #8.)
    `EchoSaveLoader.h` — static `UFUNCTION`s with `bool&
    bOutSuccess` + `FString& OutError` alongside a return value
    (at `:47` / `:59`); `EchoCharacter.h` —
    `FindMantleTarget(FVector& OutStandLocation, float&
    OutLedgeHeight)` (at `:149`); `EchoGameMode.h` —
    `GetChapterEntry(FName, FEchoChapterEntry& OutEntry)` (at
    `:647`). UHT should generate out pins for these; if it
    complains, mark the params `UPARAM(ref)` or drop the
    `UFUNCTION`.
12. **`EchoEnemy.h` / `EchoEnemy.cpp` — the fall montage hook.**
    (Sprint 19 #12.) `AnimInstance->Montage_Play(FallMontage)`
    (at `:179`), `OnMontageEnded.AddDynamic(this,
    &AEchoEnemy::HandleFallMontageEnded)` with the `(UAnimMontage*,
    bool)` signature (at `:187`), the matching `RemoveDynamic`
    (at `:208`), and `UPROPERTY() TObjectPtr<UAnimMontage>
    FallMontage` with only a forward declaration in the header.

Also watch (one notch below the twelve): the `CreateDefaultSubobject`
cluster for plain `UObject` subobjects — still 12 sites
(`UEchoFailStateListener` + `UEchoAudioDirector` on the game mode,
`UEchoLevelLoader` on the manager, `UEchoToolEffects` on the
encounter director, `UEchoConvoyChase` + the four state machines +
`UEchoDestruction` on the set-piece director, `UEchoSoundMix` on
the audio director, `UEchoPaperTearRipple` on the destruction hook)
— the same shape in twelve places, so it compiles or breaks
everywhere at once; the hub director's `TSet` `operator==`
(`Save->EndingLensesEarned == EarnedSet`, `EchoHubDirector.cpp:837`
— sprint 30 #1, the unverified API half of the lens write; if UBT
rejects it, compare `Num()` + `Contains` per element instead);
the campaign director's `GetCampaignBeats().Last()` JE.9 test
(`EchoCampaignDirector.cpp:156` — sprint 31 #1, the generator
asserts 214, so the table cannot be empty as generated); the
intro director's `intro_complete` write sitting before the
stale-forward check (`EchoIntroDirector.cpp:704–707` — §1.3, the
stale path is unreachable from the only caller); the new delegate
shapes (21 new delegates — nine four-param delegates with an
`FString` in total, three three-param delegates with two
`int32`, one with an `ETimelineState`, two with two `FName`s and
an `FString`, one zero-parameter delegate — all
broadcast-arity-verified, §1.4); the pointer returns into the
static generated tables (§1.5); the nine generated data headers
with plain structs and no `.generated.h` include (sprints 9 #11,
25 #12, 26 #12, 27 #9, 28 #14); the `double
SessionPlaytimeStartSeconds` plain member (`EchoGameMode.h:660`)
and the `private:` after `protected:` layout (`:649` / `:654`);
`EchoToolEffects.cpp:127` `SpawnSystemAtLocation` with 9 arguments
(verified against the documented 5.8 order — kept here because a
nine-argument call is one typo from a different overload);
`EchoStateMachines.h` — `UFUNCTION` virtual methods overridden in
subclasses *without* re-marking `UFUNCTION`; `VoAudio->IsPlaying()`
(`EchoAudioDirector.cpp:254`); the `\u2014` escapes (1,561 across
the nine generated data files — dialogue 244, quest 297,
anchor-director-data 39, historic 496, trials 199,
anchor-chapter 70, hub 195, campaign 15, intro 6, all `\u2014`,
zero raw non-ASCII bytes in code lines) and the literal em dashes
in `Printf` format strings (now in the hub, campaign, and intro
progress texts too) and in `EchoAnchorData.cpp` string literals
(one shared UTF-8 source assumption); `HAL/PlatformTime.h` +
`FPlatformTime::Seconds()` (`EchoGameMode.cpp:29`, calls at
`:544` / `:561`); the `static_cast<float>` double-to-float
narrowing at `:555`; `RecordSessionPlaytime()` called from
`SaveToSlot` (`:782`) and `WritePythonSaveToSlot` (`:1080`);
`FName == TEXT(...)` in `GetTrustGateThreshold`
(`EchoSaveGame.cpp:120` / `:124`); `SaveToSlot(TEXT("autosave"))`
with the default `UserIndex = 0` (`EchoGameMode.cpp:596`); the
save-delete watch items (sprint 33 #1/#3/#4/#5/#7 — `Delete`
overloads, `DeleteGameInSlot` return, `DoesSaveGameExist`
scope, `SidecarPath + Suffix`, `OnSlotDeleted` signature); and
the `TMap<TObjectPtr<ULightComponent>, float>` private member on
the audio director (sprint 17 #9); the collectibles journal (sprint
37 #1/#2/#3/#4/#5/#6/#7/#8/#9/#10/#11/#12 — the
`TArray<FEchoCollectibleRow>` and single-struct `BlueprintPure`
returns, the `TObjectPtr<AEchoGameMode>` with only a forward
declaration, the braced-list `GetCollectibleTypes()` return, the
`Left(5)` / `Printf` / `StateToString` / `StateFromString`
constructions, the `NewObject` on the game mode in `BeginPlay`,
the `if`-initializer getters through the non-const cached game
mode, and the journal-header include chain); and the generated
data files are now eleven, not ten — the beat-award table joins
them (`EchoCollectibleAwardData`, 0 rows; the collectibles table
is `EchoCollectiblesData`, 276 `\\u2014` escapes).

## 5. Per-file findings table

73 headers / 73 sources. "Fwd" = forward-declared types in that
header (the module-wide pattern — see §4 #4 for the `TMap` subset
that is actually risky). "New" = added in sprints 30–33.
"Changed" = touched by sprints 30–33. Everything not listed here
was re-scanned clean by the mechanical pass and is unchanged since
audit 3 (its §5 table still stands for those files). "Fixed" =
changed in this sprint.

| File | Fwd | Findings |
|---|---|---|
| EchoHubData.h/.cpp | 0 | New (sprint 30). GENERATED table: 25 chapters, 207 beats, 129 choice effects, 8 beat effects, 4 beat notes, 24 ending lenses, 40 historic-save flags, 195 `\u2014` escapes, zero raw non-ASCII bytes in code lines. `GetRiversOpenFlag` / `GetRiversCompleteFlag` inline builders (§4 #7). Three order lists, all in the explicit `FName(TEXT(...))` form (§1.5). |
| EchoHubDirector.h/.cpp | 3 | New (sprint 30). 8 delegates (§1.4); `EarnedSet` `TSet` comparison (also-watch); `RigChapters` fallback matches the anchor director verbatim (resolved); `StateToString` derefs in `UE_LOG` (watch); lens update before report (§1.3); `BeatIndex > 0` resume test (watch); flag-before-report in `RecordHubChoice` (resolved). |
| EchoCampaignData.h/.cpp | 0 | New (sprint 31). GENERATED table: 31 chapters, 363 beats, 214 campaign beats, 13 shift beats, 11 ripples, 2 silent entry moves, 15 `\u2014` escapes. `GetCampaignBeats().Last()` JE.9 test (also-watch). |
| EchoCampaignDirector.h/.cpp | 1 | New (sprint 31). 7 delegates (§1.4); no report path and no `bReportingBeat` guard by design (§1.3); `TimeTravelManager.h` include, no cycle (resolved); `CanShiftTo` / `GetShiftBlockReason` passthrough (resolved); `GetNextShiftBeat` ripple check (resolved); `IsChapterComplete` `-1` + `FindSaveGame()` (resolved); `NAME_None` chapter-changed broadcast (watch). |
| EchoIntroData.h/.cpp | 0 | New (sprint 32). GENERATED table: 6 chapters, 33 beats, 10 choice effects, 2 beat notes, 5 puzzle beats, 2 checklist beats, 1 shift beat, 6 `\u2014` escapes. `FindChapterForBeat` iterates the `const TMap&` (resolved). |
| EchoIntroDirector.h/.cpp | 3 | New (sprint 32). 6 delegates (§1.4); `intro_complete` written before the report, guard at `:704` (resolved, with the §1.3 ordering nit); `StateToString` derefs in `UE_LOG` (watch); `BeatIndex > 0` resume test (watch); flag-before-report in `RecordIntroChoice` (resolved); `StartsWith(TEXT("shift"))` (resolved — exactly one shift mechanic). |
| EchoGameMode.h/.cpp | 15 | Changed. **Verified:** seven forwards + autosave last (§2.4). `CheckpointBeats` static `TSet` now at `:572` (§4 #8). `double` member now at `:660`, `protected:` `:649` / `private:` `:654` (also-watch). `ResetSessionPlaytimeClock()` on all five `CurrentSave` paths (resolved, §2.1). `DeleteSaveSlot` + `DeleteGameInSlot` / `DoesSaveGameExist` (sprint 33 watch items). `StartHubChapter` / `StartCampaign` / `StartIntroChapter` finders (sprint 30–32). |
| EchoHUD.h/.cpp | 13 | Changed. Binds all nine directors in `BindWorldActors` (hub 8, intro 6, campaign 7 — resolved); `TArray<FName>` progress getters (§4 #9); `GetAvailableChoices` now at `EchoHUD.cpp:532` (header `:270`). All 21 new delegate/event arities match (§1.4). |
| EchoSaveGame.h/.cpp | 0 | Changed. Five `TSet<FName>` + three `TMap` UPROPERTYs (audit-19 #10, still open). `SlotName` empty-means-fresh comment (sprint 33, resolved). |
| EchoAudioDirector.h/.cpp | 4 | Changed. `PlayVoLine` / `StopVoLine` / `IsVoLinePlaying` / `VoLineSounds` (the sixth `TMap` site, §4 #4). `PlaySoundAtLocation` fix still in place (§2.3). |
| EchoSaveLoader.h/.cpp | 0 | Changed. `DeleteFile` + `HAL/FileManager.h` include (sprint 33 #2 resolved, #1 still a watch). Out-ref `UFUNCTION` params (§4 #11). |
| EchoSaveMenu.h/.cpp | 0 | Changed. `DeleteSlot` + `OnSlotDeleted` event (sprint 33 #7, watch). List refresh after delete. |
| TimeTravelManager.h/.cpp | 3 | Unchanged in shape. Consulted by the campaign director (`CanShiftTo` / `GetShiftBlockReason`) and the hub director (`IsTravelUnlocked` fallback); no include cycle with the campaign header (resolved, §3 sprint 31 #7). |
| ECHO.Build.cs | — | Clean. Modules unchanged since audit 2: Core, CoreUObject, Engine, InputCore, EnhancedInput, GameplayTasks, AIModule, UMG, Json, Niagara, LevelSequence, MovieScene, GeometryCollectionEngine. The three new directors need no new module. |
| ECHO.uproject / Config/DefaultEngine.ini | — | Clean. Engine 5.8, module `ECHO` Runtime/Default. `GameInstanceClass=/Script/ECHO.EchoGameInstance` set (sprint 14). `GlobalDefaultGameMode` still the template Blueprint until after a successful compile + PIE movement test (deliberate). |

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD` — including the
  dialogue-choice, quest-tracker, anchor-list, historic-progress,
  trials-progress, anchor-chapter-progress, hub-progress,
  intro-progress, and campaign-progress panels — `WBP_SaveMenu`,
  `WBP_DialogueChoice`, `WBP_PauseMenu`, the loading screen) —
  designer/laptop steps; the C++ code-behind is done (sprints 11,
  13, 23–32) and `ShowSaveMenu` / `ShowPauseMenu` return false
  until the widget classes are assigned on a game-mode Blueprint
  child.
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
  lab door panel), `BP_Convoy` / `BP_RamCar` / helicopter meshes,
  the four tool `.ogg` files (`S_FlareIgnition` /
  `S_FlareBurnLoop` / `S_SmokePop` / `S_SmokeHiss` — the
  `SFX_EVENTS` entries exist since sprint 18, the files are still
  to pull), `M_RippleTear`, `NS_RotorWash`, and the 108 sourced
  Poly Haven assets + their Material Instances.
- A proper fall animation/montage beyond the hook (the hook is
  done; the montage asset is not).
- The scrip shop: `AddScrip` pays scrip in, but there is no spend
  path — `hub_economy.py` ITEMS has no C++ shop UI, by the Python
  doc's own "Data-level only" note. (BUILT in code sprint 42:
  `UEchoScripShop` now owns the spend path — see
  `Docs/cpp-scrip-shop.md`.)
- The quest journal viewer (the `menus.py` journal: Echoes /
  Ledger / journals / conversations / Erased) — the save already
  carries `QuestsDone` and `ErasedLog` for it, but no C++ journal
  widget or viewer exists. (BUILT in code sprint 36:
  `UEchoQuestJournal` — see `Docs/cpp-quest-journal.md`.)
- The epilogue runtime (JE.4–JE.9) — the campaign's ch. E table
  carries all 11 beats, but no C++ epilogue director walks the
  last six yet. (BUILT in code sprint 35:
  `AEchoEpilogueDirector` — see `Docs/cpp-epilogue-director.md`.)
- Every chapter type now has a C++ director (intro / trial / Josh
  / historic / trials / anchor-chapter / hub / campaign, plus the
  dialogue, quest, and anchor directors that serve them). What
  remains unbuilt in C++ is the play layer underneath them, not
  another director: the UMG widget layouts, the vehicle / weapon /
  spider / elevator assets, and the recorded VO.

## 7. First-compile steps for the laptop

1. Pull all 115 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on Hunter's
   go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list in §4 top-down — start with §4 #1
   (`FString(1, ANSICHAR)`) and #2 (`Payload->Values.Add`), then
   the SoundMix member/fields (#3), then the `TMap` UPROPERTYs
   (#4), then the sight post-process members (#5) and the
   sequence-player call (#6), then the new `FName` builders (#7 —
   now nine sites, including the two new hub ones at
   `EchoHubData.h:255` / `:266`).
   The autosave ordering (§2.4) should already compile — it is a
   moved call, not a new API — but verify the behaviour it fixes:
   clear a trial checkpoint beat and confirm the autosave slot
   holds the post-beat `TrialProgress`.
4. If UBT reports a missing module, enable the plugin first
   (Niagara and Geometry Collection are already enabled in the
   `.uproject`; LevelSequence/MovieScene ship with Sequencer).
5. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays the
   fallback until then).
6. PIE-test the autosave fix (§2.4): load a save at S0, complete
   Trial 1 through B12 — the autosave slot must hold
   `TrialProgress["T1"]` = 12 (not 11) and the
   `trials_2_3_open` flag. Complete T2B.12 — the autosave must
   hold `TrialProgress["T2"]` = 20 (T2B.12 is the 20th beat of
   the 30-beat T2 chain in table order; the pre-fix autosave
   read 19). Then PIE-test the hub lens write (a hub beat that
   earns a lens must show it in the autosave slot), the intro
   flag (the S04 autosave slot must hold `intro_complete`), and
   every flow in the sprint docs' "Still needs the laptop"
   sections and all 520 QA cases in `Docs/qa-playtest.md` (all NOT RUN).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No
push (no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
