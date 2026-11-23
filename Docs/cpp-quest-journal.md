# ECHO C++ — the quest journal viewer (ECHO-CODE-36)

Code sprint 36, Nov 22, 2026. The first C++ quest journal viewer —
audit 4 named it as still not in C++: the save already carried
`QuestsDone` and `ErasedLog` for it, the quest director (code
sprint 24) owned the lifecycle, and the HUD exposed only the single
tracked quest, so there was no way to show the full quest list. This
sprint builds the read side of the quest system: the full 97-quest
list with per-quest status, current stage + stage text, objectives
with done / not-done state, rewards, and the scrip balance — all read
from the quest director + the save game, reusing the director's data
table and stage derivation, duplicating neither.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 118 total commits (117 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 66 headers / 66
sources. No gameplay counts changed (a viewer + wiring sprint, not
content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests
(57 hub + 40 historic), 634 quest beats, 287 quest objectives, 72
encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces,
54 anchors, 258 dialogue beats, 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoQuestJournal.h` + `Private/EchoQuestJournal.cpp` | `UEchoQuestJournal`: the viewer — the row structs (`FEchoQuestJournalRow`, `FEchoQuestJournalStage`), the status filter enum, the full list + chain / status / combined filters + erased-in-log-order list, the single-row getter, the chain list, the scrip balance, the FAR trust, the counts |
| `Source/ECHO/Public/EchoQuestDirector.h` + `Private/EchoQuestDirector.cpp` | The director gains the journal it owns (`QuestJournal`, created in `BeginPlay`, bound to the director), `GetQuestJournal()`, `GetQuestStageIndex(FName)` (the first-uncompleted-beat rule for ANY quest), and `GetSaveGame()` (the journal's only way to read the save) |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `GetQuestJournal()` — the `TActorIterator` finder, the same pattern as `GetQuestDirector` |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | The journal hook: `GetQuestJournal()`, `OpenQuestJournal()` / `CloseQuestJournal()` / `IsQuestJournalOpen()`, the filtered-list getters (thin forwards to the journal), and three `BlueprintImplementableEvent`s (`OnQuestJournalOpened` / `OnQuestJournalClosed` / `OnQuestJournalChanged`); `OnQuestJournalChanged` fires at the end of each of the five existing `HandleQuest*` handlers |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_quest_journal_classes()` section + the test hook |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-36 marked done |

No new generated table: the journal reads the sprint-24 generated
table (`FEchoQuestData`, 97 quests / 634 stage beats) through
`FindQuest` / `GetQuestOrder` — the same table the quest director
reads, and the same table the sprint-24 test hook already checks
field-for-field against the Python directors. There is nothing new
to generate, and nothing to drift.

## 2. The Python rules mirrored, exactly

### 2.1 The rows are snapshots, in QUESTS order

`GetJournalRows` walks `FEchoQuestData::GetQuestOrder()` — the
hub quests in `quests.py` file order, then the 40 historic quests
in registry order — and builds one `FEchoQuestJournalRow` per
quest. A row is rebuilt on every read, never cached: a quest
completed, erased, or accepted after the journal opened shows up
the next time the widget re-reads the list. There is no refresh
call and no stale row.

Per row, the display fields come straight off the spec (chain,
name, giver, summary, objectives, reward, expires note, scrip
payout); the live fields come from the director + the save:

- **Status** — the director's `GetQuestStatus`, with its order:
  erased (in `ErasedLog`) first, then done (hub: in `QuestsDone`;
  historic: the `historic_<chapter>_complete` flag), then active
  (the director's current quest), then available (the current
  timeline state in `available_in`), then unavailable. The
  journal never derives a status itself — the order matters, and
  it lives in exactly one place (the director).
- **Stage** — the director's new `GetQuestStageIndex(QuestId)`:
  the first uncompleted beat of the chain (`quest_beats.next_beat`
  / `historic_beats.next_beat`), or -1 when the chain is finished
  or no save is loaded. The director's existing
  `GetCurrentStageIndex` covers the active quest only; the journal
  needs the stage for every quest, so the per-quest form is the
  new public method, wrapping the same private
  `GetStageIndexFromSave`. The current stage beat + objective
  text are the chain entries at that index.
- **Per-stage done flags** — direct `CompletedBeats` lookups on
  the save, one per stage beat. This is the same fact the stage
  derivation reads, not a second derivation: a stage is done when
  its beat id is in `CompletedBeats`. `CompletedStages` counts
  them; a done quest reads `CompletedStages == TotalStages`.
- **Scrip payout** — the spec's `ScripPayout`
  (`hub_economy.py PAYOUTS`: 40 / 30 / 50 / 20 / 35 / 25 on the
  six hub-deepening-6 quests, 0 everywhere else, 200 total).
- **Prospective trust** — the `quests.py far_trust` rule, per
  quest: +2 for `Q_FAR_RADIO`, `Q_FAR_CONVOY`, `Q_FAR_WALL`, +1
  for any other FAR / Side Labs quest, 0 for a World or Historic
  quest. The save's `GetFarTrust` is the same rule run over
  `QuestsDone` (the retrospective total); the journal's
  `GetTrustOnCompletion` is the prospective value per quest. If
  Python changes a weight, both places must move together — the
  validator pins the three double-trust ids in both.

The short objectives list (`quests.py objectives`, 287 lines
total — 3 per quest, except `Q_WORLD_ECHO` and
`Q_WORLD_ECHO2`, which carry 1 each) is carried on the row as
plain text only. Python has no per-objective completion, so no
done state is invented for it: the done state lives on the stage
beats, which ARE the completion unit (a quest's stages are its
beats, sprint 24 §2.2). A widget that wants a checkable list uses
`Stages`; a widget that wants the short summary uses
`Objectives`.

### 2.2 The filters

- **By chain** (`GetJournalRowsForChain`): the spec's `Chain`
  (`"Side Labs"` 7, `"FAR"` 13, `"World"` 37, `"Historic"` 40).
  `NAME_None` matches no chain — the unfiltered list is
  `GetJournalRows`. `GetQuestChains` returns the four chains in
  first-appearance order in the table (`"Side Labs"`, `"FAR"`,
  `"World"`, `"Historic"`).
- **By status** (`GetJournalRowsForStatus`): the director's
  `EEchoQuestStatus` — Available / Active / Done / Erased /
  Unavailable.
- **Combined** (`GetJournalRowsFiltered`): `ChainFilter`
  `NAME_None` means any chain; `StatusFilter` is the journal's
  own `EEchoQuestJournalStatusFilter` (All / Available / Active /
  Done / Erased / Unavailable), which maps 1:1 onto the
  director's status. The director's enum is not extended with an
  All value — the filter's All lives on the viewer that needs it.
- **Availability at the current timeline state** IS the Available
  status. The director's `GetQuestStatus` already derives it from
  `available_in` + the save (`quest_runtime.available_quests`:
  unfinished quests available in the current state), so there is
  no second availability rule here. A quest whose window has
  passed without being erased reads Unavailable, not Erased —
  the live path only erases the four quests in the timeline
  lists (sprint 24 §2.4), and the journal follows the director.
- **Erased, in log order** (`GetErasedQuestRows`): the one list
  whose order differs. Every other list is QUESTS order; the
  erased list is `ErasedLog` order — the order the quests died —
  matching `menus.py journal_pages`' Erased page. The log
  dedupes by quest id (the `game_state.py` rule); the journal
  keeps a defensive `Seen` set so a doubled entry can never
  double the row.

### 2.3 The scrip balance and the FAR trust

`GetScripBalance` reads `Save->Scrip` (0 with no save loaded);
`GetFarTrust` reads `Save->GetFarTrust` (0 with no save loaded).
These are the same numbers the quest tracker and the S3a gate
read — the journal shows them, it does not compute them. There
is no spend path: `hub_economy.py ITEMS` (bandage 15,
painkillers 25, canned food 20, extra cot 80, blackout curtains
60, radio battery 120) has no C++ shop UI, by the Python doc's
own "Data-level only" note — the journal shows the balance the
shop would spend from. (BUILT in code sprint 42:
`UEchoScripShop` now spends from this balance — see
`Docs/cpp-scrip-shop.md`.)

### 2.4 Read-only, and no second event system

The journal writes nothing: no `QuestsDone.Add`, no `Flags.Add`,
no `ErasedLog.Add`, no `AddScrip`, no `AcceptQuest` /
`AdvanceStage` / `FailQuest`, no beat report. The validator
enforces the negatives by source inspection. Accepting /
advancing / failing a quest stays on the director, and the widget
calls those on the director (through the HUD's
`GetQuestDirector`), never on the journal.

Quest changes are announced by the director's delegates
(`OnQuestAccepted` / `OnQuestStageAdvanced` / `OnQuestCompleted` /
`OnQuestErased` / `OnQuestFailed`); the HUD forwards those AND
fires `OnQuestJournalChanged` at the end of each of the five
`HandleQuest*` handlers, so the widget re-reads the getters.
There is no second broadcast to keep in sync, and no
`OnJournalQuestAccepted` — the journal's change event carries no
payload, like the anchor list's `OnAnchorListChanged`: the list
itself is data, not an event payload.

### 2.5 The one deliberate invention

The Python journal (`menus.py journal_pages`) has NO quest tab —
the quest list lived in `quest_runtime.available_quests` /
`status()` only. This viewer invents the quest tab, from the
quest director's rules: the status order is the director's
`GetQuestStatus` order, the stage is the director's
first-uncompleted-beat rule, and the per-stage done flags are
direct `CompletedBeats` lookups. The collectibles journal
(Echoes / Ledger / Rivers journals / field notes / conversations /
Erased) is a different viewer and was built in code sprint 37 —
see `Docs/cpp-collectibles-journal.md`. The only overlap is the
Erased log, and this viewer shows only its quest
entries, with the full quest row attached.

## 3. Wiring

| Piece | Call |
|---|---|
| Quest director | Creates the journal in `BeginPlay` (`NewObject<UEchoQuestJournal>(this, TEXT("QuestJournal"))`, then `Initialize(this)`), BEFORE `AutoActivate()` — so the HUD's journal-changed handler can already read rows during the `OnQuestAccepted` broadcast auto-activation fires. The journal lives ON the director (not as a separate placed actor), because it reads everything through the director and there is exactly one quest director per level. |
| Quest director | `GetQuestJournal()` (nullptr before `BeginPlay`), `GetQuestStageIndex(FName)` (public, wraps `GetStageIndexFromSave`), `GetSaveGame()` (plain C++ accessor over `FindSaveGame` — the journal's only way to read the save) |
| Game mode | `GetQuestJournal()` — finds the placed quest director (`TActorIterator`, the same pattern as `GetQuestDirector`) and returns its journal; null when no director is placed or before the director's `BeginPlay` creates it |
| HUD | Binds nothing new: it already binds the quest director in `BindWorldActors` (re-tried in `Tick` while unbound). The journal is read off the cached director. `GetQuestJournal()` / `OpenQuestJournal()` / `CloseQuestJournal()` / `IsQuestJournalOpen()` + the filtered-list getters (thin forwards, empty / 0 when no journal is bound) + `OnQuestJournalOpened` / `OnQuestJournalClosed` / `OnQuestJournalChanged` |
| Widget | `WBP_Journal` (menus.py's journal-viewer checklist) reads the lists off the HUD getters and re-reads them on `OnQuestJournalChanged`; it calls `AcceptQuest` / `AdvanceStage` / `FailQuest` on the HUD's `GetQuestDirector()`, never on the journal. The layout is the designer's — this sprint is data + events only. |
| Save | Read-only: `CompletedBeats` (per-stage done flags), `QuestsDone` / `Flags` (via the director's status), `ErasedLog` (erased order), `Scrip`, `GetFarTrust()` |

No new `OnBeatCompleted` forward: the journal reads state, it
never advances it. A beat completed anywhere is picked up the
next time a row is built — and the HUD fires
`OnQuestJournalChanged` on the quest events that follow it.

## 4. Validation

`cpp_validate.py` gains `validate_quest_journal_classes()`,
hooked into `main()` after `validate_epilogue_director_classes()`
and before `validate_banned_patterns()`. It checks:

- The files, the class / struct / enum / delegate declarations,
  and the director / game-mode / HUD additions.
- The viewer behaviour by source inspection: the read-only
  negatives (no `QuestsDone.Add`, `Flags.Add`, `ErasedLog.Add`,
  `AddScrip`, `AcceptQuest`, `AdvanceStage`, `FailQuest`,
  `CompletedBeats.Add` in the journal), the reuse (the director's
  `GetQuestStatus` + `GetQuestStageIndex` + `GetSaveGame`, the
  generated table's `FindQuest` / `GetQuestOrder`, the
  `CompletedBeats.Contains` per-stage flags, `Save->Scrip`,
  `Save->GetFarTrust`), the filters (chain equality, the status
  switch with its All case, the ErasedLog-order erased list with
  its `Seen` dedupe), the director's journal creation in
  `BeginPlay` before `AutoActivate`, the game-mode finder
  (`TActorIterator<AEchoQuestDirector>` → `GetQuestJournal()`),
  and the HUD (open / close / the forwards / the three events /
  `OnQuestJournalChanged` in all five `HandleQuest*` handlers).
- **Test hook — the journal's filtered lists match the Python
  directors' quest states field-for-field for a sample save.**
  The sample save is S3, `quests_done` =
  `Q_FAR_POSTERS` + `Q_FAR_RADIO` + `Q_S0_UNDERTAKER`, flags =
  `historic_h1_complete`, erased log = `Q_FAR_POSTERS` (S1 →
  S1b), completed beats = all `Q_FAR_RADIO` + `Q_LAB_COURIER`
  B1–B2 + all H1 (10 beats) + all `Q_S0_UNDERTAKER` +
  `Q_FAR_CONVOY` B1–B2, active = `Q_FAR_CONVOY`, scrip = 40.
  The validator derives the expected statuses with the
  director's rule (erased → done → active → available →
  unavailable) and checks: `Q_FAR_POSTERS` Erased (erased
  beats done — the erased check comes first, so a quest that
  was finished and then erased reads Erased), `Q_FAR_RADIO`
  Done 6/6 stage -1, `Q_S0_UNDERTAKER` Done 6/6 stage -1,
  `Q_HIST_CHINA` Done 10/10 stage -1 (the flag, not
  `QuestsDone`), `Q_FAR_CONVOY` Active stage 2, 2/6 done,
  `Q_LAB_COURIER` Unavailable at S3 (its `available_in` ends
  at S2) stage 2, 2/6 done, `Q_WORLD_ECHO` Available stage 0
  (its only stage), `Q_FAR_WALL` Available stage 0; the status
  counts Available 53 / Active 1 / Done 3 / Erased 1 /
  Unavailable 39 (97 total); the chain counts Side Labs 7 /
  FAR 13 / World 37 / Historic 40; FAR trust 3 (posters +1,
  radio +2 — the S3a gate opens); the six scrip payouts total
  200; the erased list in log order is exactly
  `[Q_FAR_POSTERS]`; and the C++ side by source inspection (the
  journal's `BuildRow` reads the status off `GetQuestStatus`,
  the stage off `GetQuestStageIndex`, the done flags off
  `CompletedBeats.Contains`, the balance off `Save->Scrip`,
  the trust off `Save->GetFarTrust`, and the erased rows off
  `ErasedLog`).
- The doc pins (97, 634, 287, `ECHO-CODE-36`, the method names,
  `Q_FAR_POSTERS`, `historic_h1_complete`, `WBP_Journal`, and
  the not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-36)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The campaign
walk is unaffected: it completes quest beats through the Python
directors, and no C++ journal state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 118 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-36 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the journal: place an `AEchoQuestDirector` in the
   hub level, load a save at S3 with `Q_FAR_RADIO` done and
   `Q_FAR_CONVOY` active at stage 2. `GetQuestJournal()` on the
   game mode must return the journal (not null — the director's
   `BeginPlay` created it); `GetJournalRows()` must return 97
   rows in QUESTS order; the `Q_FAR_RADIO` row must read Done,
   stage -1, 6/6 stages done; the `Q_FAR_CONVOY` row must read
   Active, stage 2, "Scout the convoy route (3 checkpoints)"
   still open; `GetJournalRowsForChain("FAR")` must return 13
   rows; `GetJournalRowsForStatus(Available)` must return the
   S3-available quests; `GetErasedQuestRows()` must return the
   erased quests in the order they died; `GetScripBalance()`
   must read the save's scrip. Call `OpenQuestJournal()` on the
   HUD — `OnQuestJournalOpened` must fire and `IsQuestJournalOpen()`
   must read true. Complete a quest stage — `OnQuestJournalChanged`
   must fire and the next `GetJournalRows()` read must show the
   new stage. Call `AcceptQuest` on the director — the journal
   must show the new active quest, and the save must be
   unchanged by every journal call (the journal writes nothing).

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoQuestJournal.h` — `TArray<FEchoQuestJournalRow>`
   returned by value from `UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetJournalRows` and the three filtered
   getters).** A `TArray<USTRUCT>` return by value — the
   dialogue director already returns a `TArray<USTRUCT>` by
   value (sprint 23 #3, still open); a struct with a nested
   `TArray<FEchoQuestJournalStage>` should be the same shape,
   but confirm it — especially the nested array inside the
   returned struct.
2. **`EchoQuestJournal.h` — `FEchoQuestJournalRow` returned by
   value from `UFUNCTION(BlueprintCallable, BlueprintPure)`
   (`GetQuestRow`).** A single `USTRUCT` return by value — the
   same shape as the dialogue director's struct returns, but
   confirm a struct carrying two `TArray` members (Objectives
   + Stages) passes UHT.
3. **`EchoQuestDirector.h` — `UPROPERTY() TObjectPtr<
   UEchoQuestJournal> QuestJournal` with only a forward
   declaration of `UEchoQuestJournal`.** The HUD header already
   does this for its cached directors (the proven in-module
   pattern), but this is the first `TObjectPtr` to a `UObject`
   (not an `AActor`) held this way — confirm UHT accepts the
   forward-declared `UObject` type in a `UPROPERTY`.
4. **`EchoQuestDirector.h` — the inline `GetQuestJournal()`
   returning the `TObjectPtr` member, and the inline
   `GetSaveGame()` calling the private `FindSaveGame()`.**
   Inline getters in the header are the HUD's pattern
   (`GetQuestDirector()`), but confirm the `TObjectPtr`-to-raw-
   pointer conversion compiles in an inline body with only the
   forward declaration visible.
5. **`EchoQuestDirector.cpp` — `NewObject<UEchoQuestJournal>(
   this, TEXT("QuestJournal"))` in `BeginPlay`.** `NewObject`
   with an explicit `FName` — confirm the two-argument form
   (Outer, Name) is right for a `UObject` created on an actor,
   and that `Initialize(this)` after it is the correct order
   (the journal's `BeginPlay`-time creation must precede
   `AutoActivate()`'s broadcast).
6. **`EchoQuestJournal.cpp` — `GetJournalRowsFiltered`: the
   `switch` over `EEchoQuestJournalStatusFilter` with a
   `default:` arm.** Confirm UHT / the compiler accepts a
   `default:` on a `UENUM`-typed switch that is otherwise
   exhaustive — if the compiler warns on an unreachable default
   (it is reachable only for a cast-in invalid value), drop the
   arm and let the enum's range do the work.
7. **`EchoQuestJournal.cpp` — `Spec.Chain != TEXT("FAR")` in
   `GetTrustOnCompletion`.** An `FName` compared directly with
   a `TEXT()` literal — the save's `GetTrustGateThreshold`
   already does `BeatId == TEXT(...)` (sprint 21), so the shape
   is in-module, but confirm the `!=` form resolves the same
   way.
8. **`EchoQuestJournal.cpp` — `static const TSet<FName>
   DoubleTrustQuests = { TEXT(...), ... }` inside
   `GetTrustOnCompletion`.** A static local `TSet` built from
   an initializer list — the same shape as the save's
   `GetFarTrust` (sprint 24) and the `CheckpointBeats` static
   `TSet` in `EchoGameMode.cpp:294` (audit2 §4 #7, still open).
   If UBT rejects it, build the set with `Add(...)` calls.
9. **`EchoHUD.h` — `#include "EchoQuestJournal.h"` (which
   includes `EchoQuestDirector.h`).** The HUD header previously
   only forward-declared the quest director; the journal's row
   struct must be a complete type for the `TArray<
   FEchoQuestJournalRow>` returns. Confirm no include cycle:
   the journal header includes the director header, the director
   header does NOT include the journal header (forward
   declaration only), so the chain terminates.
10. **`EchoHUD.cpp` — `if (UEchoQuestJournal* Journal =
    GetQuestJournal())` in every journal getter.** An
    `if`-initializer with a pointer declaration — standard C++,
    but confirm the `GetQuestJournal()` const call inside the
    const getter resolves (the HUD's `GetQuestJournal` is
    const, the director's is const).
11. **`EchoQuestJournal.h` — `UFUNCTION(BlueprintCallable,
    BlueprintPure)` on `GetQuestRow` returning
    `FEchoQuestJournalRow` with `EEchoQuestStatus Status =
    EEchoQuestStatus::Unavailable` as a default member
    initializer.** Default member initializers on `USTRUCT`
    fields are the module's pattern (the quest data structs
    use `int32 ScripPayout = 0`), but confirm an enum default
    initializer passes UHT the same way.
12. **`EchoGameMode.cpp` — `GetQuestJournal()` calling
    `GetQuestDirector()->GetQuestJournal()`.** Two chained
    finder calls, no dereference of the journal itself — confirm
    no include of `EchoQuestJournal.h` is needed here (the
    pointer is only returned, never dereferenced), and that the
    game mode's `UFUNCTION` returning `UEchoQuestJournal*` with
    only a forward declaration in the header passes UHT.

## 6. What is NOT yet in C++

- The UMG journal widget layout itself (`WBP_Journal` —
  `menus.py`'s journal-viewer checklist) — a designer / laptop
  step. The hook is here: the open flag, the filtered lists,
  the single-row getter, the scrip balance, the trust, the
  counts, and all three events (plus the five quest events,
  which already fire).
- The collectibles journal (`menus.py journal_pages`: Echoes /
  Ledger / Rivers journals / field notes / conversations /
  Erased) — a different viewer, built in code sprint 37
  (`UEchoCollectiblesJournal`, see
  `Docs/cpp-collectibles-journal.md`). This
  sprint is the QUEST list only.
- The scrip shop: the journal shows the balance, but there is no
  spend path — `hub_economy.py` ITEMS (bandage 15, painkillers
  25, canned food 20, extra cot 80, blackout curtains 60, radio
  battery 120) has no C++ shop UI, by the Python doc's own
  "Data-level only" note.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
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
