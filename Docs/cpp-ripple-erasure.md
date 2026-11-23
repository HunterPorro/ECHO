# ECHO C++ — the Erased-log write on a ripple for conversations (ECHO-CODE-40)

Code sprint 40, Nov 22, 2026. The missing half sprint 39
named: the conversation session could open, walk, and finish
a conversation, and the collectibles journal could already
show Erased-log conversation rows when Python wrote them —
but the C++ time-travel manager only erased quests. Now a
timeline shift erases hub conversations too, in the same
Erased log, with the same entry shape, and the session
refuses an erased conversation as erased instead of merely
unavailable.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 123 total commits (121 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 71 headers / 71
sources. No gameplay counts changed (a write + gate sprint, not
content): 1,072 beats (1,124 in data), 1,282 triggers,
97 quests (57 hub + 40 historic), 634 quest beats, 287 quest
objectives, 72 encounters, 14 weapons, 98 patrols, 29
cinematics, 16 set pieces, 54 anchors, 258 dialogue beats, 273
collectibles (87 Echoes / 10 Ledger / 88 journals / 6 field
notes / 82 conversations), 82 conversations / 246 lines (3
lines each), 12 hub conversations / 11 erasable, 19 non-empty
ripple pairs, 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_ripple_erasure_data.py` | The generator: calls `hub_erased_on_ripple` for every forward (from, to) pair in `TL.ORDER` and emits the table below; pinned counts fail loudly on a Python change |
| `Source/ECHO/Public/EchoRippleErasureData.h` + `Private/EchoRippleErasureData.cpp` | `FEchoRippleErasureData::GetErasedConversationsForRipple(FromState, ToState)` — the generated 19-pair table (generated file, do not hand-edit) |
| `Source/ECHO/Public/TimeTravelManager.h` + `Private/TimeTravelManager.cpp` | `LastErasedConversations`, `ErasedConversationsForShift` (table + talked filter + ErasedLog dedupe), the write in `RequestTimelineShift` alongside the quest write |
| `Source/ECHO/Public/EchoTimelineTypes.h` | `FEchoErasedEntry` comment: the `QuestId` field carries a quest id OR a hub conversation id (the name stays — renaming it would break the loader, both journals, and the quest director) |
| `Source/ECHO/Public/EchoConversationSession.h` + `Private/EchoConversationSession.cpp` | `IsConversationErased` (the ErasedLog rule), `FindErasedEntry` (the one scan both the getter and the start refusal use), the erased-first refusal in `StartConversation` |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | `IsConversationErased` forward to the session, next to `IsConversationExpired` |
| `Source/ECHO/Private/EchoSaveLoader.cpp` | One comment: the `erased_log` triples are `[quest-or-conversation id, from_state, to_state]` (the code already read the id untyped — no behaviour change) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_ripple_erasure_classes()` section + the test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-40 marked done |

No second entry shape: the conversation rows are the same
`FEchoErasedEntry` (id, from state, to state) the quest
erasures use. No second list: the collectibles journal's
Erased tab already read `ErasedLog` in order for quests AND
conversations (sprint 37) — verified, not rebuilt. No new
event: the shift already broadcasts `OnTimelineShifted`, and
the journal rows are read on demand when the widget opens
the Erased tab.

## 2. The Python rules mirrored, exactly

### 2.1 The rule (`hub_erased_on_ripple`)

`hub_life.py hub_erased_on_ripple(from_sid, to_sid, talked)`:
a hub conversation is erased when it is **available in the
state the move leaves and not available in the state it lands
in, and not yet talked**. Available in a state means that
state is in the conversation's `states` and no later than its
`expires` (`TL.ORDER.index(sid) <= TL.ORDER.index(expires)`).
Unknown states raise `ValueError` in Python; C++ returns the
empty list instead (the manager only ever consults the table
with validated states, and never crashes on a bad one). One
more asymmetry, stated plainly: the Python function is
direction-agnostic — it would return the from-state talks for
a backward pair like S3 → S1 too, because it only asks
"available in from, not in to". The C++ table covers forward
pairs only, because the manager refuses a backward shift
before ever consulting it; a backward pair has no entry and
reads empty. The story never moves backward, so the two agree
on every move that can actually happen.

`game_state.py advance_timeline` writes the result into the
same `erased_log` as the erased quests, in the same
`(id, from_state, to_state)` tuple shape, with the same
**dedupe-by-id** rule (`if cid not in self.erased_quests()` —
the log is a list of ids, not of moves), and feeds the talked
filter from the save's flags (`talked_*`). Quests are written
first (from `WorldState.erased_log`), conversations second —
the C++ shift writes in the same order.

### 2.2 The map (generated, not hand-written)

Only the 12 `HUB_CONVERSATIONS` are ever erased. The other
70 conversations (the base list, the deepen / hub2–hub6 /
josh2–josh5 lists) expire by the `conversations_for` rule but
are never written to the Erased log by the Python directors,
so they are never written by C++ either. Every hub
conversation is available in exactly one state, so the
erased list depends only on the state left — every forward
destination out of that state erases the same conversations:

| Ripple out of | Erased (not yet talked) |
|---|---|
| S1 | `hl_conv_dylan_seam`, `hl_conv_ava_bodega` |
| S2 | `hl_conv_dylan_fracture`, `hl_conv_ava_harbor`, `hl_conv_far_basement` |
| S3 | `hl_conv_charlie_protest`, `hl_conv_ava_wall`, `hl_conv_far_roof` |
| S3a | `hl_conv_dylan_safehouse`, `hl_conv_charlie_checkpoint` |
| S4 | `hl_conv_charlie_south` |

19 non-empty forward pairs in total (8 out of S1, 5 out of
S2, 3 out of S3, 2 out of S3a, 1 out of S4). S0, S1a, S1b,
S2a, and S5 erase nothing — no hub conversation is available
in them. 11 of the 12 hub conversations are erasable;
`hl_conv_far_restored` (S5-only) is never erased, because
there is no forward move out of S5. A same-state move erases
nothing (`hub_erased_on_ripple("S1", "S1") == []`, pinned in
`hub_life_validate.py`).

The generator calls the Python function for every forward
pair and emits exactly what it returns — pairs sharing an
identical list share one static array in the emitted code,
but the switch still consults the (from, to) pair, so a
future Python change that splits a shared list regenerates
into a second array and the pair keeps its own entry. The
validator parses the generated table back and checks every
pair field-for-field against `hub_erased_on_ripple` (see §4),
so a Python change without a regeneration fails loudly, and
a hand edit to the generated file fails loudly too.

### 2.3 The manager write (`RequestTimelineShift`)

On a successful shift, next to the quest write and in the
same shape:

1. `LastErasedConversations =
   ErasedConversationsForShift(FromState, TargetState)` —
   the table list for the pair, minus already-talked
   conversations (the save's `talked_<id>` flag is set) and
   minus ids already in `ErasedLog` (the dedupe-by-id rule).
   The filtering lives here, in the manager, because the
   table cannot see the save — the generated function
   returns the raw list, and the caller applies both
   filters, exactly as `game_state.advance_timeline` applies
   them in Python.
2. One `FEchoErasedEntry` per conversation
   (`QuestId = <conversation id>`, `FromState`, `ToState`)
   appended to `Save->ErasedLog`, in table order.
3. The shift log line now reads "`%d quest(s) and %d
   conversation(s) erased`" so a shift that kills talks
   says so in the Output Log.

The write happens **before** `ApplyTimelineState` (which
broadcasts `OnTimelineStateChanged` to the quest director's
live handler) — the same position as the quest write, so the
log is complete before any listener reads it. An anchor jump
writes nothing: `JumpToAnchor` is a side visit, and the
macro state moves only through `RequestTimelineShift` — the
manager's jump doc already said jumps never erase quests,
and now the same holds for conversations. A refused shift
writes nothing on either half.

### 2.4 The session gate (`IsConversationErased` + the start refusal)

Erased and expired are different rules, and this sprint
keeps them apart:

- **Expired** (`IsConversationExpired`, sprint 39, unchanged):
  the pure index rule — the current state has moved past the
  conversation's `ExpiresState`. A conversation can be
  expired without being erased (any of the 70 non-hub
  conversations past its expiry).
- **Erased** (`IsConversationErased`, new): the conversation
  id is in the save's `ErasedLog`. False for an unknown id,
  a non-conversation id (an erased *quest* id is not an
  erased conversation — the log holds both, and the check
  requires a Conversation row first), while unbound, or with
  no save loaded.

An erased conversation is not always "expired" by the index
rule — the sharp case is `hl_conv_dylan_seam`: it is erased
by the S1 → S1a ripple, yet its expiry is S1a, so at S1a it
reads **erased but not expired**. That is why the session
needed the log rule at all: the journal gate would refuse it
as "not available in state S1a", and the expiry getter would
say it had not expired — both true, both unhelpful. Now
`StartConversation` checks the log **first**, before the
journal gate and before the talked / state / expiry refusal
reasons, and refuses with the ripple named ("erased on the
ripple S1 -> S1a — that timeline is gone"). The check is one
scan (`FindErasedEntry`, private — it copies the entry out,
so the refusal can log its From/To states without holding a
pointer into the save's array), used by both the getter and
the refusal, so the two can never drift apart.

`GetAvailableConversations` needs no change: the journal
gate already excludes every erased conversation (an erased
conversation is, by construction, not available in the state
landed in — either the state is not in its `states`, or the
state is past its expiry), so the available list never
offers one. The HUD gains the `IsConversationErased`
forward next to `IsConversationExpired`, so the widget's
"gone" state can show a conversation as erased (ripple
named) rather than merely absent.

### 2.5 The journal + the save (verified, not rebuilt)

- **Collectibles journal** (`UEchoCollectiblesJournal::
  GetErasedRows`, sprint 37): walks `ErasedLog` in order,
  dedupes by id defensively, and builds one
  `FEchoErasedCollectibleRow` per entry — quests AND
  conversations, bare (id + the states the world moved
  between). Verified by reading the code: a conversation id
  written by the manager lands in the Erased tab in log
  order with no change needed here. The HUD's
  `GetErasedCollectibleRows` forwards it.
- **Save loader** (`UEchoSaveLoader`): the `erased_log`
  triples are read as untyped strings into
  `Erased.QuestId` and only the two states are validated
  (`StateFromString` must not be Invalid) — a conversation
  id round-trips exactly like a quest id, through the
  Python-save writer (`WritePythonSave`) and the loader,
  with no code change. The one-line loader comment now
  says so.

### 2.6 One deliberate asymmetry (not built)

The quest erasures have **two** writers in C++: the manager
(on the shift) and the quest director's
`HandleTimelineStateChanged` (bound to the game mode's
`OnTimelineStateChanged` — the live path, which also clears
the active quest and broadcasts `OnQuestErased`). The
conversation erasures have **one**: the manager. That is
deliberate, not an oversight — no C++ caller moves the macro
state except the manager (`ApplyTimelineState` is called
only from `RequestTimelineShift`; no director calls it
directly), and the session has no per-shift state to clear
(a session is modal — no ripple can fire while one is open,
sprint 39 §2.5) and no `OnConversationErased` broadcast to
send. If a future caller ever moves the macro state without
the manager, quest erasures would still land (the director
handler) but conversation erasures would not — the fix then
is a session-side `HandleTimelineStateChanged` mirroring
the quest director's, with the same dedupe. Not built here:
there is no such caller today, and a handler with no caller
is dead code.

## 3. Wiring

| Piece | Call |
|---|---|
| Time-travel manager | `RequestTimelineShift` writes `LastErasedConversations` into `ErasedLog` alongside `LastErasedQuests`, before `ApplyTimelineState`; `ErasedConversationsForShift(FromState, ToState)` is the table + talked filter + dedupe |
| Conversation session | `StartConversation` refuses an erased conversation first (ripple named in the log); `IsConversationErased` is the widget-facing getter; `FindErasedEntry` is the one scan behind both |
| HUD | `IsConversationErased(FName)` forwards to the session (false when no session is bound); the erased list itself is the journal's `GetErasedCollectibleRows`, unchanged |
| Save | The manager is the only writer of conversation ErasedLog entries; the loader round-trips them untyped; the journal reads them in log order |
| Generator | `python3 Kit/tools/gen_ripple_erasure_data.py` regenerates the table from `hub_life.py` (run after any Python change to the hub conversations or the ripple rule) |

No new `OnBeatCompleted` forward: erasing a conversation
completes no beat. The shift's own source-beat report (the
`ReportBeatCompleted` call at the end of
`RequestTimelineShift`) is unchanged — the erased
conversations ride on the shift, not on a beat.

## 4. Validation

`cpp_validate.py` gains `validate_ripple_erasure_classes()`,
hooked into `main()` after
`validate_conversation_session_classes()` and before
`validate_banned_patterns()`. It checks:

- The files, the generator, the class / function / property
  declarations, and the manager / session / HUD additions.
- The generated table, parsed back field-for-field against
  the Python directors: all 19 non-empty (from, to) pairs
  with their exact conversation lists (in
  `hub_erased_on_ripple` order), the empty pairs (S0, S1a,
  S1b, S2a, S5 out; same-state; backward), the 11 erasable
  ids, `hl_conv_far_restored` never erased, every erased id
  a Conversation row of the merged collectibles table, and
  the shared-array shape (one array per state left).
- The manager behaviour by source inspection: the write
  alongside the quest write (before `ApplyTimelineState`),
  the talked filter (`talked_%s` against `Flags`), the
  ErasedLog dedupe, the `LastErasedConversations` property,
  the log line naming both counts, and the negatives (no
  write in `JumpToAnchor` — a jump is a side visit; no
  second entry struct — one `FEchoErasedEntry` shape).
- The session behaviour by source inspection: the erased
  refusal before the journal gate (ripple named from the
  entry's From/To states), `IsConversationErased` (the log
  scan with the Conversation-type requirement — an erased
  quest id reads false), `FindErasedEntry` (the single scan
  behind both), and the HUD forward.
- The journal + loader, verified by source inspection (the
  journal's `GetErasedRows` walks `ErasedLog` in order with
  the id dedupe; the loader reads the first triple element
  untyped and validates only the states).
- **Test hook 1 — a shift that erases conversations writes
  exactly one ErasedLog entry each.** Simulated through the
  Python directors: a save at S1 with `talked_hl_conv_
  ava_bodega` already set advances to S1a — `hub_erased_on_
  ripple("S1", "S1a", talked)` returns exactly
  `["hl_conv_dylan_seam"]`, `advance_timeline` appends
  exactly one entry `("hl_conv_dylan_seam", "S1", "S1a")`,
  and a second advance (S1a → S1b) writes nothing more for
  it (the dedupe — the id is already in `erased_quests()`).
  The C++ side is checked by source inspection (the table
  pair, the talked filter, the dedupe scan, the single
  `ErasedLog.Add` per id in the write loop).
- **Test hook 2 — the erased / expired split.** Simulated
  through the Python directors: at S1a, `hl_conv_dylan_seam`
  is in `erased_quests()` (erased) while `TL.ORDER.index(
  "S1a") <= TL.ORDER.index("S1a")` (not expired by the index
  rule — its expiry IS S1a); `hl_conv_dylan_fracture` is in
  neither (available at S2, not yet reached); and
  `hl_conv_far_restored` is never erased on any forward move
  out of any state. The C++ side is checked by source
  inspection (the session's `IsConversationErased` log scan
  vs `IsConversationExpired` index comparison).
- The doc pins (19, 11, `hl_conv_dylan_seam`,
  `hl_conv_far_restored`, `ECHO-CODE-40`, `GetErasedConversationsForRipple`,
  `ErasedConversationsForShift`, `LastErasedConversations`,
  `IsConversationErased`, `FindErasedEntry`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-40)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes beats through the
Python directors, and no C++ erasure state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 123 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-40 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the erasure: play with the `ECHO` game mode, load
   a save at S1 / ch. 7 with `talked_hl_conv_ava_bodega`
   already set and `hl_conv_dylan_seam` not talked. Call
   `RequestTimelineShift(S1a)` — it must succeed,
   `LastErasedConversations` must read exactly
   `[hl_conv_dylan_seam]` (ava_bodega talked, so not erased),
   the save's `ErasedLog` must hold exactly one new entry
   `("hl_conv_dylan_seam", S1, S1a)`, and the collectibles
   journal's Erased tab (`GetErasedCollectibleRows`) must
   show it in log order. Call `IsConversationErased(
   "hl_conv_dylan_seam")` — true; `IsConversationExpired(
   "hl_conv_dylan_seam")` — false at S1a (its expiry IS S1a);
   `StartConversation("hl_conv_dylan_seam")` — false, with
   the "erased on the ripple S1 -> S1a" log line;
   `StartConversation("hl_conv_ava_bodega")` — false too
   (already talked, the old reason). Call
   `IsConversationErased("Q_FAR_POSTERS")` — false (an
   erased quest is not an erased conversation). Jump to an
   anchor (`JumpToAnchor`) — `ErasedLog` must not change.
   Save the game (Python-save write) and reload it — the
   erased entry must survive the round trip, and the journal
   must still show it.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoRippleErasureData.h` — a generated header with no
   `UCLASS` / `USTRUCT` at all, only a plain struct with one
   static function, plus a `.generated.h` include.** The
   module's other generated data headers all carry
   `USTRUCT`s; this one carries none (the table is static
   arrays returned by a switch, like
   `FEchoTimelineData`). Confirm UHT skips a header whose
   only struct has no `GENERATED_BODY` and no `UPROPERTY`
   members, and that the `.generated.h` include is still
   correct there (the timeline-types header does the same
   shape — plain `FEchoTimelineData` + `.generated.h` —
   so this is in-module, but it is the first generated
   table header with no USTRUCT in it).
2. **`EchoRippleErasureData.cpp` — the nested switch:**
   an outer `switch (FromState)` whose cases open an inner
   `switch (ToState)` with `default: break;`, then `break;`
   before the outer `default`. Confirm the inner `break`
   exits the inner switch (not the outer case) and the
   outer `break` after the inner switch is reached, and
   that a from-state with no list (S0, S1a, S1b, S2a, S5)
   falls to the outer `default` and returns `None` — the
   same shape as the quest table's single switch, but the
   first nested switch in the module.
3. **`EchoRippleErasureData.cpp` — `static const TArray<FName>
   S1Erased = { TEXT(...) };` function-local statics built
   from initializer lists, returned by `const TArray<FName>&`.**
   The quest table does the same shape (sprint 7 #12, still
   open in the consolidated list) — confirm the reference
   stays valid (function-local statics) and the switch
   returns a reference to a static in every branch,
   including the fall-through to `None`.
4. **`TimeTravelManager.cpp` — `ErasedConversationsForShift`
   declared `const` in the header and defined `const` in
   the .cpp, calling the `const` `GetEchoGameMode()`.** A
   const member function reading the save through the
   game mode — the same shape as `CheckShift` (sprint 7
   #6, still open) — confirm the const chain compiles.
5. **`TimeTravelManager.cpp` — `FName(*FString::Printf(
   TEXT("talked_%s"), *ConversationId.ToString()))`.**
   Building a flag name from a temporary `FString` — the
   anchor jump does exactly this for `travelled_<anchor>`
   (sprint 9, still open in the consolidated list) —
   confirm the temporary lives long enough for the `FName`
   construction.
6. **`TimeTravelManager.cpp` — the shift log line with five
   format verbs (`%s -> %s`, source beat `%s`, `%d quest(s)
   and %d conversation(s) erased`).** Confirm the five
   arguments (two `StateToString` results, the source beat,
   `LastErasedQuests.Num()`, `LastErasedConversations.Num()`)
   match the verbs in order and type — the pre-sprint
   line had three verbs and three arguments.
7. **`EchoConversationSession.cpp` — `FindErasedEntry(FName,
   FEchoErasedEntry& OutEntry) const` with `OutEntry = Entry;`
   inside a range-for over `Save->ErasedLog`.** A `USTRUCT`
   copy-assign over a struct holding an `FName` + two enums
   — confirm the assignment compiles (the session's
   `CurrentSpec = FEchoCollectibleSpec()` reset does the
   same shape, sprint 39 #6, still open) and that taking
   the entry by const reference from the save's array is
   safe here (no `Add` happens during the scan).
8. **`EchoConversationSession.h` — the added `#include
   "EchoTimelineTypes.h"` for `FEchoErasedEntry` in the
   private `FindErasedEntry` declaration.** The session
   header previously included only `EchoCollectiblesData.h`
   (which does not include the timeline types) — the
   journal header includes both, so the include is
   in-module, but confirm no circular-include problem
   appears (`EchoTimelineTypes.h` includes nothing from
   this module beyond its own generated header).
9. **`EchoConversationSession.cpp` — the erased-first check
   in `StartConversation` calling `FindErasedEntry` before
   the journal gate, with `FEchoErasedEntry ErasedEntry;`
   default-constructed on the stack.** Confirm the
   default-constructed struct (an `FName` defaulting to
   `NAME_None`, two enums defaulting to `Invalid`) compiles
   as a local — `FEchoErasedEntry` has no explicit
   constructor, and the manager constructs it the same way
   (sprint 40, this file's sibling) — confirm both sites
   agree.
10. **`EchoHUD.cpp` — `IsConversationErased` calling the
    session's `IsConversationErased` through
    `CachedConversationSession`.** The `IsConversationExpired`
    forward directly above it does the same shape (sprint 39
    #11-adjacent) — confirm the const HUD getter calling the
    const session getter through the cached pointer compiles
    here too.

## 6. What is NOT yet in C++

- The UMG conversation widget layout itself — a designer /
  laptop step. The hook is here: the open flag, the current
  conversation / companion / prompt, the current line
  (speaker + text + index + total), the available list, the
  availability / expiry / **erased** getters, and all four
  events (plus the found event, which already fires through
  the award path). No widget exists yet to call
  `AdvanceConversation` or to show the erased state.
- The Timeline Sight hold completion hook into the award path
  (unchanged — the sight visuals exist, wiring the hold's
  completion into `AwardCollectible` is still the next
  interaction-component step, not this one).
- The scrip shop: the quest journal already shows the balance,
  but there is no spend path — `hub_economy.py` ITEMS (bandage
  15, painkillers 25, canned food 20, extra cot 80, blackout
  curtains 60, radio battery 120) has no C++ shop UI, by the
  Python doc's own "Data-level only" note. (BUILT in code sprint 42: `UEchoScripShop` — see `Docs/cpp-scrip-shop.md`.)
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged). Conversations add no VO ids: `audio.py`
  has no conversation VO lines, so the 246 conversation lines
  are subtitle-only by data, not by omission.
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
