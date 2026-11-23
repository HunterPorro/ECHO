# ECHO C++ — the quest director (ECHO-CODE-24)

Code sprint 24, Nov 22, 2026. The first C++ quest director —
the next big remaining C++ gap before this sprint: the quest
list still lived in the Python directors (`quests.py QUESTS`,
`quest_beats.py BEATS`, `historic_beats.py BEATS`) and the C++
side only answered "how much FAR trust does this save have?"
(sprint 7, `GetFarTrust`) and "can it enter S3a?"
(`CanEnterS3a`). This sprint builds the director that accepts a
quest, advances its stages, completes it (trust + scrip on the
save), erases it when the timeline moves past its window, and
reports every completed stage beat to the game mode — from a
generated table of the same 97 quests and 634 quest beats the
Python directors hold.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 105 total commits (104 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 47 headers / 47
sources. No gameplay counts changed (a director + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests (57 hub + 40 historic), 634 quest beats, 72 encounters,
14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54
anchors, 258 dialogue beats, 520 dialogue choices, 520 QA cases
all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_quest_data.py` | Generator: reads `quests.py` QUESTS + `quest_beats.py` BEATS + `historic_beats.py` BEATS + `hub_economy.py` PAYOUTS, writes the C++ table |
| `Source/ECHO/Public/EchoQuestData.h` + `Private/EchoQuestData.cpp` | GENERATED table: 97 quests, 634 stage beats (plain member assignment, like the dialogue / anchor / patrol tables) |
| `Source/ECHO/Public/EchoQuestDirector.h` + `Private/EchoQuestDirector.cpp` | `AEchoQuestDirector`: the lifecycle (accept / advance / fail-abandon / expiry / completion), the stage derivation, the rewards, the beat report |
| `Source/ECHO/Public/EchoSaveGame.h` + `Private/EchoSaveGame.cpp` | `AddScrip` — the scrip payout, clamped never-negative |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `StartQuest` / `GetQuestDirector` (the `TActorIterator` pattern, like `PlayDialogue`) + `OnBeatCompleted` forwards every completed beat to the quest director |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | Quest-tracker binding + getters (`GetQuestTrackerQuestName` / `GetQuestTrackerStageText`) + forwarded widget events |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_quest_director_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-24 marked done |

No new classes beyond the director and the generated data
structs. The save game, game mode, and HUD only gain methods /
members.

## 2. The Python rules mirrored, exactly

### 2.1 The table (generator)

`quests.py QUESTS` — 57 hub quests plus the 40 historic quests
appended from `historic_beats.HISTORIC_QUESTS` — in QUESTS order
(the generator emits `BuildQuests` in that order, never sorted:
the director's auto-activation walks QUESTS order, the way
`quest_runtime._auto_activate` takes the first available quest
in QUESTS order). Per quest the table stores:

- **Chain** — "Side Labs" (7), "FAR" (13), "World" (37),
  "Historic" (40). Only "FAR" and "Side Labs" count toward FAR
  trust (`quests.py far_trust` — the save's `GetFarTrust`
  already computes it from `QuestsDone`).
- **Name / giver / summary / reward / expires note** — the
  `quests.py` strings verbatim. The expires note is
  informational only: the expiry itself is computed from the
  timeline lists, never from this text (see §2.4).
- **AvailableIn** — `quests.py available_in` verbatim (216
  entries total). This is the accept gate
  (`quest_runtime._activate` refuses a quest whose state is not
  in it) and the available-quests list — but NOT the expiry
  computation (see §2.4).
- **Objectives** — the `quests.py objectives` list (287 total),
  the short list the journal shows. The per-stage objective text
  lives on the stage beats instead.
- **ScripPayout** — `hub_economy.py PAYOUTS`, 0 for every quest
  but the six hub-deepening-6 quests (40 / 30 / 50 / 20 / 35 /
  25, total 200).
- **HistoricChapter** — "H1".."H40" for a Historic-chain quest,
  `NAME_None` for a hub quest. The quest → chapter map lives in
  exactly one place in Python — `echo_validate.py _quests` —
  and is copied into the generator with that citation, because
  `HISTORIC_QUESTS` carries no chapter field and `HB.BEATS`
  carries no quest field; the two are joined only by that map.
  The generator asserts the pairing (registry index i+1 is
  chapter H(i+1)) instead of trusting it.
- **StageBeats** — the chain, in order: `quest_beats.quest_beats`
  for a hub quest (302 beats), `historic_beats.beats_for` for a
  historic quest (332 beats). Per stage beat: the beat id, the
  objective text, and the mechanic string ("walk", "hold (2 s):
  ...", "dialogue: ...", "sight", "follow (checklist): ...",
  ...). The last beat of a chain is the completion beat.

The generator pins the counts (97 quests, 302 hub beats, 332
historic beats, 634 total, 200 scrip) and fails loudly if the
Python directors add a quest or a beat — bump the pins when
that happens, the way the dialogue generator pins 258 / 520.
The generated `.cpp` is pure ASCII: the only non-ASCII
character in the quest tables is the em dash (U+2014), written
as `\u2014` escapes. The validator decodes the escapes and
compares the real strings (§4, test hook 1).

### 2.2 Stages are beats

The Python directors have no separate stage list. A quest's
stages ARE its beats, in order: `quest_beats.next_beat` returns
the first beat not in `completed_beats`, and
`historic_beats.next_beat` does the same per chapter. The
director mirrors that exactly: the current stage is the first
uncompleted beat of the active quest's chain, derived from the
save's `CompletedBeats` every time it is read
(`GetStageIndexFromSave`). No new save field remembers where a
quest stands — a reload resumes at the first uncompleted beat,
and a beat completed by another director is picked up the next
time the stage is read. The active quest id itself is runtime
state only (`quest_runtime STATE["active"]` is runtime-only
too); `BeginPlay` auto-activates the first available quest, in
QUESTS order (`_reset` → `_auto_activate`).

### 2.3 Accept / advance / complete

`AcceptQuest` mirrors `quest_runtime._activate`: the quest must
exist, a save must be loaded, the quest must not be done or
erased, and the current timeline state must be in its
`available_in` — otherwise it refuses with a log line (the
Python `_say` "QUEST EXPIRED: ..." is a log here; there is no
console `_say` in C++). Accepting a new quest replaces the
active one, the way `_activate` replaces `STATE["active"]` —
the old quest's progress persists in `CompletedBeats`, so it
resumes where it stopped when accepted again.

`AdvanceStage` mirrors `quest_runtime._complete`: the beat must
belong to the active quest's chain with every earlier beat
already complete (that is what "the current stage beat" means
once the beat may already be marked — see `NotifyBeatCompleted`
below). The beat reports to the game mode's `OnBeatCompleted`
(mark + autosave check, sprint 21/22), `OnQuestStageAdvanced`
fires, and when the chain is finished the quest completes
(`FinishQuest`, the `_complete` → `complete_quest` step when
`next_beat` is `None`).

Completion differs by chain, exactly as the Python directors
do it:

- **Hub quest:** the quest id joins `QuestsDone`
  (`game_state.complete_quest`), which is what `GetFarTrust`
  reads — so the S3a gate moves here, with no extra wiring:
  +2 for `Q_FAR_RADIO`, `Q_FAR_CONVOY`, `Q_FAR_WALL`, +1 for
  any other completed FAR / Side Labs quest, threshold 3
  (`FAR_TRUST_FOR_S3A`). The scrip payout lands through the
  save's new `AddScrip` (six quests, 200 total; every other
  quest pays 0). `OnQuestCompleted` broadcasts the quest, the
  save's FAR trust AFTER the completion, and the scrip paid.
- **Historic quest:** the flag `historic_<chapter>_complete`
  (lower-cased, e.g. `historic_h1_complete`) joins `Flags` —
  `historic_runtime._advance_chapter` never calls
  `complete_quest`, so neither does this director. No
  `QuestsDone` add, no scrip, no trust (the Historic chain
  counts for neither). Max FAR trust across all 97 quests is
  23, all of it from the 20 FAR / Side Labs quests.

`NotifyBeatCompleted` is the cross-director path: the game
mode's `OnBeatCompleted` forwards every completed beat here.
When the beat is the active quest's current stage beat, the
stage advances WITHOUT re-reporting the beat (it is already
marked — that is why this was called). The normal case is a
quest dialogue beat (`Q_LAB_COURIER.B5`, `Q_HUB_RECRUIT.B5`,
and 48 more dialogue-mechanic quest beats): the dialogue
director reports it, and this advances the chain. A
re-entrancy guard (`bReportingBeat`) covers the case where
this director itself reported the beat: the nested
notification is skipped, and the outer call does the broadcast
and the finish check exactly once — no double broadcast, no
double completion.

`FailQuest` is the abandon path, and it is stated plainly as
such: **the Python directors have NO fail transition for
quests.** `quests.py` lists "failed" among the status values,
but no director ever sets it — the only negative transition in
the code is expiry into the Erased log (verified by grep: no
"failed" in `quest_runtime.py` or `game_state.py` outside
unrelated words). `FailQuest` clears the active quest,
broadcasts `OnQuestFailed` with the reason given, and writes
nothing to the save: no beat is reported, no trust or scrip
moves, and the quest goes back to Available with its completed
beats still standing, so it can be accepted again.

### 2.4 Expiry — the design rule vs the live path

This is the one place the director deliberately follows the
LIVE path rather than the design rule, and the difference is
documented here so it is a decision, not a silent drift.

- The design rule (`quests.py` header): a quest expires when
  the world moves to a state not in its `available_in`.
  `game_state.py advance_timeline`'s comment calls
  `available_in` the arbiter. `quests_erased_when_moving`
  implements it (S4→S5 alone erases 47 quests).
- The live path (`game_state.advance_timeline` → `WorldState.
  advance` → `timeline.py ripples_between`): the Erased log
  gets only `STATES[to].erased_quests` — the original four
  quests, cumulative per state (S1b: posters; S2a: + courier;
  S3: + medic; S4: + power), and nothing is erased on S4→S5
  or on entering S3a/S5. The C++ mirror of those lists is
  `FEchoTimelineData::GetErasedQuestsForState` (sprint 7), and
  the time-travel manager already writes those same entries
  into the save's `ErasedLog` on the shift.

The director's `HandleTimelineStateChanged` (bound to the game
mode's `OnTimelineStateChanged`) takes the destination state's
list from `GetErasedQuestsForState`, dedupes by quest id
against the save's `ErasedLog` (the `game_state.py` dedupe
rule — the manager already wrote these entries on the same
shift), adds any entry the manager did not already write,
clears an expired active quest, and broadcasts `OnQuestErased`
for each newly erased quest.

Following `available_in` here instead would erase 47 quests
on S4→S5 — including all 40 historic quests, whose
`expires_note` says "Never erased — the past is outside the
timeline" — which no Python path does. If Hunter wants the
design rule enforced instead, the swap is one line (check
`AvailableIn` against the new state); it is a design decision,
not a bug fix, so it is not made here. `AvailableIn` is still
load-bearing in C++: it is the accept gate (§2.3) and the
available-quests list.

### 2.5 The FAR-trust flow into the S3a gate

No new gate code was needed, and none was written. The flow
already existed; this sprint is the first thing that feeds it
in C++:

quest completion → `QuestsDone` → `UEchoSaveGame::GetFarTrust`
(sprint 7, the `quests.py far_trust` mirror) → `CanEnterS3a`
(trust >= 3, `FAR_TRUST_FOR_S3A`) → `ATimeTravelManager::
CheckShift` refuses the S3a shift with `FarTrustGate` and
`GetShiftBlockReason` names the shortfall ("The F.A.R. does not
trust you enough yet — trust {0} of {1}. Help them first.").
Three FAR quests already reach the gate on their own
(posters + radio + wall = 1 + 2 + 2 = 5); the cheapest route is
any three +1 quests. `OnQuestCompleted` carries the post-
completion trust so the widget can show the gate moving.

## 3. Wiring

| Piece | Call |
|---|---|
| Level code | `AEchoGameMode::StartQuest(QuestId)` → `TActorIterator` finds the placed `AEchoQuestDirector` → `AcceptQuest` (same shape as `PlayDialogue`) |
| Level code | `AEchoQuestDirector::AdvanceStage(BeatId)` when the stage's gameplay completes (trigger walk, hold, checklist, sight, collectible — the director checks only the beat id; the mechanic string on the stage beat tells level code what completes it) |
| Other directors | `AEchoGameMode::OnBeatCompleted` forwards every completed beat to the placed quest director's `NotifyBeatCompleted` — a quest dialogue beat completes the stage through this path |
| Game mode | `AEchoGameMode::GetQuestDirector()` for level code and the HUD |
| HUD | Binds the placed quest director in `BindWorldActors` (re-tried in `Tick` while unbound, like the dialogue director) and forwards the five events as `BlueprintImplementableEvent`s, plus `OnQuestTrackerChanged` (quest id, name, stage text) on every tracker change |
| Widget | `AEchoHUD::GetQuestTrackerQuestName()` / `GetQuestTrackerStageText()` for the tracker panel; `GetQuestDirector()` for `AcceptQuest` / `AdvanceStage` / `FailQuest` |
| Save | `QuestsDone.Add` / `Flags.Add` / `AddScrip` on completion; `ErasedLog.Add` on expiry; `CompletedBeats` is the stage memory |

The game mode's `CurrentSave` is the trust source and the
stage memory: the director reads `TimelineState`,
`CompletedBeats`, `QuestsDone`, `Flags`, and `ErasedLog` off
it on every call — nothing is cached on the director except
the active quest id and the timeline binding, so a save loaded
after the director starts is picked up immediately.

## 4. Validation

`cpp_validate.py` gains `validate_quest_director_classes()`,
hooked into `main()` after the sprint-22 section. It checks:

- The files, the class / struct / delegate / enum declarations,
  and the `GetHistoricCompleteFlag` `"historic_%s_complete"`
  construction.
- The director's behaviour by source inspection: the accept
  gate (`AvailableIn.Contains(Save->TimelineState)`, the done /
  erased refusals), the stage rule (chain membership + earlier
  beats complete), the report (`ReportBeatCompleted` →
  `GameMode->OnBeatCompleted(BeatId)`), the re-entrancy guard
  (`bReportingBeat`), the hub completion (`QuestsDone.Add` +
  `AddScrip`), the historic completion (`Flags.Add` + the
  historic flag), the expiry (the destination state's erased
  list + the ErasedLog dedupe + `OnQuestErased`), the abandon
  (`FailQuest` clears the active quest with no save write), and
  the auto-activation in `BeginPlay`.
- The wiring: game mode (`StartQuest` / `GetQuestDirector`,
  `TActorIterator`, `AcceptQuest`, `OnBeatCompleted` →
  `NotifyBeatCompleted`), HUD (getters, events,
  `AddDynamic` bindings, the tracker getters), save
  (`AddScrip` → the never-negative clamp).
- **Test hook 1 — the generated table matches the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per quest, one sub-block per stage beat; the
  `\u2014` escapes are decoded first) and every field is
  compared against the live Python tables: chain, name, giver,
  summary, available_in, objectives, reward, expires note,
  scrip payout, historic chapter, and every stage beat's id /
  objective / mechanic. 97 quests, 634 stage beats.
- **Test hook 2 — a quest completion at the right stage
  accrues the right FAR trust.** Simulated through
  `game_state`: completing `Q_FAR_POSTERS` + `Q_FAR_RADIO` +
  `Q_FAR_WALL` gives trust 5 and opens S3a; completing a World
  quest (`Q_WORLD_ECHO`) gives 0; completing all 20 FAR / Side
  Labs quests gives the max 23. Plus the C++ side: the
  generated table's six scrip payouts match `hub_economy.
  PAYOUTS` and total 200, and the director completes a quest
  only when the last stage beat is complete (source inspection
  of the finish check).
- The doc pins (97, 302, 332, 634, `ECHO-CODE-24`, the method
  names, `historic_h1_complete`, `WBP_HUD`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-24)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes quest beats through
the Python directors, and no C++ quest state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 105 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-24
   addition to the consolidated first-compile list in
   `Docs/cpp-beat-hook-audit2.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the quest director: place an `AEchoQuestDirector`
   in the hub level, load a save at S1 — the director must
   auto-activate `Q_LAB_COURIER` (first available in QUESTS
   order) and the HUD tracker must show "The Courier" with
   "Follow the courier from the bodega. Do not be seen." Call
   `AdvanceStage("Q_LAB_COURIER.B1")` — the save's
   `CompletedBeats` must contain it and the tracker must move
   to B2 ("Photograph the lab door."). Advance B2–B6 — the
   save's `QuestsDone` must contain `Q_LAB_COURIER`,
   `GetFarTrust()` must read 1, and `OnQuestCompleted` must
   fire with trust 1 and scrip 0. Complete `Q_FAR_POSTERS` +
   `Q_FAR_RADIO` + `Q_FAR_WALL` — trust must read 5 and the
   time-travel manager must allow the S3a shift. Complete
   `Q_S0_UNDERTAKER` — `Scrip` must read 40. Complete a
   historic quest's chain (H1B.1–H1B.8) — `Flags` must contain
   `historic_h1_complete` and `QuestsDone` must NOT contain
   `Q_HIST_CHINA`. Shift S1→S1b — `ErasedLog` must hold
   `Q_FAR_POSTERS` (once, not twice — the manager and the
   director both write it) and the tracker must clear if it
   was the active quest. Call `FailQuest` on the active quest
   — the tracker must clear and the save must be untouched.
   Open a quest dialogue beat (`Q_LAB_COURIER.B5`) through the
   dialogue director and pick — the quest stage must advance
   without a second beat report.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoQuestData.h` — `GetHistoricCompleteFlag` inline:
   `FName(*FString::Printf(TEXT("historic_%s_complete"), ...))`
   with `HistoricChapter.ToString().ToLower()`.** The same
   `FString`-to-`FName` construction the dialogue data's
   `GetVoLineId` uses (sprint 23 #1, still open) — plus a
   `ToLower()` call on the temporary `FString` returned by
   `ToString()`. If UBT/UHT rejects either, build the name in
   the `.cpp` instead.
2. **`EchoQuestData.cpp` — `static const TArray<FName> Order = {
   FName(TEXT(...)), ... }` in `GetQuestOrder`.** A static
   local `TArray` built from an initializer list — the same
   shape as the `CheckpointBeats` static `TSet` in
   `EchoGameMode.cpp:294` (audit2 §4 #7, still open). If UBT
   rejects it, build the order with `Order.Add(...)` calls.
3. **`EchoQuestDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_ThreeParams` with an `ETimelineState` parameter
   (`FOnQuestErased`).** Dynamic delegates with enum params
   are standard, but this is the first delegate in the module
   carrying an `ETimelineState` — confirm UHT accepts the
   enum (declared in `EchoTimelineTypes.h`, included in this
   header).
4. **`EchoQuestDirector.h` — `TArray<FName>` returned by value
   from `UFUNCTION(BlueprintCallable, BlueprintPure)`
   (`GetAvailableQuests`).** A `TArray` return by value — the
   dialogue director already returns a `TArray<USTRUCT>` by
   value (sprint 23 #3, still open); a plain `FName` array
   should be the easier case, but confirm it.
5. **`EchoQuestDirector.cpp` — `CachedGameMode->
   OnTimelineStateChanged.RemoveDynamic(this,
   &AEchoQuestDirector::HandleTimelineStateChanged)` in
   `EndPlay`.** `RemoveDynamic` with a `UFUNCTION` handler —
   confirm the signature matches the `AddDynamic` binding
   (the module's other `RemoveDynamic` is the fall-montage
   hook, audit2 §4 #12, still open).
6. **`EchoGameMode.cpp` — `OnBeatCompleted` now calls
   `GetQuestDirector()` on every beat completion.** A
   `TActorIterator` scan per beat — the same cost as
   `IsInDanger`'s per-tick scan — but confirm no re-entrancy
   surprise: `NotifyBeatCompleted` advances the quest chain
   and can broadcast `OnQuestCompleted` while
   `OnBeatCompleted` is still on the stack. The
   `bReportingBeat` guard covers the director's own report;
   confirm the broadcast itself is safe mid-`OnBeatCompleted`.
7. **`EchoQuestDirector.cpp` — `Save->QuestsDone.Add(...)` /
   `Save->Flags.Add(...)` / `Save->ErasedLog.Add(Entry)` on a
   `UEchoSaveGame*` from `FindSaveGame()`.** Direct writes
   into the save's public `UPROPERTY` containers — the same
   shape as `MarkBeatComplete`'s `CompletedBeats.Add` — but
   confirm writing a `FEchoErasedEntry` struct (built on the
   stack, then added) needs no constructor.
8. **`EchoQuestDirector.h` — `const FEchoQuestSpec&
   GetStageIndexFromSave(const FEchoQuestSpec& Spec) const`
   taking a struct reference.** Passing a generated-table
   struct by const reference into a director method — should
   hold; confirm no UHT complaint about the struct type
   (it is a `USTRUCT(BlueprintType)` from `EchoQuestData.h`).

## 6. What is NOT yet in C++

- The UMG widget layout itself (the WBP_HUD quest-tracker
  panel) — a designer / laptop step. The HUD exposes the
  tracker (quest id, name, current stage text) and forwards
  the five quest events plus `OnQuestTrackerChanged`; the
  widget binds to those. No widget exists yet to show them.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
- The C++ anchor / historic / trials directors exist now
  (code sprints 25–27 — see `Docs/cpp-anchor-director.md`,
  `Docs/cpp-historic-director.md`,
  `Docs/cpp-trials-director.md`): this director owns the quest
  CHAINS (including the historic chains' beat order and
  completion flags), and the anchor / historic / trials beats
  themselves are walked by their own chapter directors in C++,
  reporting through `OnBeatCompleted`. A historic quest's beats
  are still completable by level code calling `AdvanceStage`
  (or by another director reporting them).
- The quest journal viewer (the `menus.py` journal: Echoes /
  Ledger / journals / conversations / Erased) — the save
  already carries `QuestsDone` and `ErasedLog` for it, but no
  C++ journal widget or viewer exists.
- The scrip shop: `AddScrip` pays scrip in, and the spend path
  is in C++ since code sprint 42 — `UEchoScripShop` sells the
  `hub_economy.py` ITEMS (bandage 15, painkillers 25, canned food
  20, extra cot 80, blackout curtains 60, radio battery 120)
  through `SpendScrip` + the `ScripPurchases` record (see
  `Docs/cpp-scrip-shop.md`); the Python-side round-trip closed
  in code sprint 43 (see
  `Docs/cpp-scrip-purchases-roundtrip.md`). (Sprint-24 record,
  left as written below the correction: this line used to say
  there was no spend path and no C++ shop UI, by the Python
  doc's own "Data-level only" note — that was true in sprint
  24 and is no longer true.)
- The `M_SightOutline` material; the `P_Smoke` particle
  system; the `NS_Smoke` Niagara system; `M_EnemyFall`; the
  29 MRQ preset assets; the 4 LevelSequence assets; the
  geometry-collection assets; the `BP_Convoy` / `BP_RamCar` /
  helicopter meshes; the four tool `.ogg` files; the
  `M_ECHO_Mix` SoundMix asset; `M_RippleTear`;
  `NS_RotorWash`.
- The `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, and
  `WBP_PauseMenu` layouts (unchanged — still designer / laptop
  steps).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
