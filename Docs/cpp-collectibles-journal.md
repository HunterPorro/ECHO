# ECHO C++ — the collectibles journal viewer (ECHO-CODE-37)

Code sprint 37, Nov 22, 2026. The first C++ collectibles journal
viewer — audit 4 and the quest journal (code sprint 36) named it
as still not in C++: the save already carried the found flags for
it, and `menus.py journal_pages` already defined the six tabs
(Echoes / Ledger / Rivers journals / field notes / conversations
/ Erased), but there was no C++ side — no way to show the found /
not-found state, the per-type counts, or the Erased-log entries
that are conversations. This sprint builds the read side of the
collectibles system: the full 273-entry list with per-entry found
state, per-type lists with found / total counts, the lock and
availability state per entry, and the Erased log — all read from
the generated table + the save game's `Flags`, reusing the
table's per-entry `FoundFlag` and the Python lock / visibility
rules, duplicating neither.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 123 total commits (121 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 71 headers / 71
sources. No gameplay counts changed (an award path + wiring
sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests (57 hub + 40 historic), 634 quest beats, 287 quest
objectives, 72 encounters, 14 weapons, 98 patrols, 29
cinematics, 16 set pieces, 54 anchors, 258 dialogue beats, 273
collectibles (87 Echoes / 10 Ledger / 88 journals / 6 field
notes / 82 conversations), 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_collectibles_data.py` | The generator: reads `collectibles.py` (+ `hub_life.py`, merged at import time) and `systems_deep.py JOURNAL_DEEP` after calling the four deepening `register()`s, and writes the generated table below. Pinned counts fail loudly instead of writing a short table |
| `Source/ECHO/Public/EchoCollectiblesData.h` + `Private/EchoCollectiblesData.cpp` | The generated table (`FEchoCollectiblesData`, 273 collectibles in `menus.py journal_pages` order) — never hand-edited |
| `Source/ECHO/Public/EchoCollectiblesJournal.h` + `Private/EchoCollectiblesJournal.cpp` | `UEchoCollectiblesJournal`: the viewer — the row structs (`FEchoCollectibleRow`, `FEchoErasedCollectibleRow`), the type / found filter enums, the full list + type / found / combined filters + erased-in-log-order list, the single-row getter, the type list, the per-type found / total counts, the lock / availability getters, and `NotifyCollectibleFound` + the `OnCollectibleFound` delegate |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | The game mode owns the journal (created in `BeginPlay` after the save loads, with the game mode as Outer) and gains `GetCollectiblesJournal()` — no `TActorIterator` finder, the owner returns its own member |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | The journal hook: `GetCollectiblesJournal()`, `OpenCollectiblesJournal()` / `CloseCollectiblesJournal()` / `IsCollectiblesJournalOpen()`, the filtered-list getters, the counts, and four `BlueprintImplementableEvent`s (`OnCollectiblesJournalOpened` / `OnCollectiblesJournalClosed` / `OnCollectibleFound` / `OnCollectiblesJournalChanged`); the HUD binds the journal's `OnCollectibleFound` in `BindWorldActors` and fires `OnCollectiblesJournalChanged` on it |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_collectibles_journal_classes()` section + the test hook |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-37 marked done |

No hand transcription: the table is generated, and the
validator parses the generated entries back and checks every
id, flag, and count against the Python directors (see §4).

## 2. The Python rules mirrored, exactly

### 2.1 The rows are snapshots, in journal_pages order

`GetCollectibleRows` walks `FEchoCollectiblesData::
GetCollectibleOrder()` — the Echoes tab, then the Ledger tab
sorted by state, then the journals tab, then the field notes,
then the conversations tab — and builds one
`FEchoCollectibleRow` per collectible. A row is rebuilt on every
read, never cached: a collectible found after the journal opened
shows up the next time the widget re-reads the list. There is no
refresh call and no stale row.

Per row, the display fields come straight off the spec (type,
title, text, map, visible states, unlock, unlock beat,
companion, expiry, lines); the live fields come from the save:

- **Found** — the save carries the spec's `FoundFlag`. The
  flag rule is NOT one rule, and the journal never re-derives
  one: the table stores the exact flag per entry (see §2.2).
  With no save loaded every entry reads not-found.
- **Ledger exception** — a Ledger page also reads as found
  when its state IS the current timeline state (`menus.py
  journal_pages`: the current state's page is always readable,
  so it reads as found even before it is read). On the sample
  save (§4) the S3 page reads found with no `ledger_S3` flag.
- **Unlocked / available now** — the lock rules (§2.3) and the
  visibility rules (§2.4), read off the same save. A row
  carries both, so the widget can show "locked until A3" and
  "visible in S3" without deriving either itself.

### 2.2 The six found flags

`collectibles.py` records each kind under a different flag, and
the generator stores the exact flag on the spec (`FoundFlag`) —
the journal reads it, it never computes one:

| Type | Flag | Recorded by |
|---|---|---|
| Echo | `echo_<id>` — the id already starts with `echo_`, so the flag is `echo_echo_bodega_menu` | `find_echo` / `find_historic_echo` / `find_deepen4_echo` / `find_detail4_echo` |
| Ledger | `ledger_<state>` | `read_ledger` |
| Journal (Rivers / hub / Josh / detail4) | `journal_<id>` | `read_journal` |
| Journal (anchor / historic note) | `note_<id>` | `read_anchor_note` / `read_historic_note` |
| Field note | `fieldnote_<id>` (the flag in the `JOURNAL_DEEP` entry itself) | the systems_deep read path |
| Conversation | `talked_<id>` | `ConversationSession.finish` |

The double `echo_` is the Python rule, not a typo: `find_echo`
does `gs.flags.add("echo_%s" % echo_id)` where the id is
already `echo_bodega_menu`, and `echo_validate.py` pins
`"echo_echo_bodega_menu" in gs.flags`. The generator asserts
the same flag, and the validator re-checks it (§4). If Python
ever changes a flag rule, regenerate — the validator fails on
the drift.

### 2.3 The locks (IsCollectibleUnlocked)

The journal / field-note read rules, from `collectibles.py`
`read_journal` / `read_historic_note` / `read_anchor_note` and
`systems_deep.py JOURNAL_DEEP`. Echoes, Ledger pages and
conversations have no lock and always read unlocked — an Echo
is gated by visibility, a Ledger page by its state, a
conversation by its states and expiry, not by a lock.

- **Rivers journals** (`journal_<id>`, unlock `A1` / `A2`…`A7` /
  chapter): `A1` needs `trial1_complete`; any other `A*`
  anchor needs `anchor_<a>_open` OR `anchor_<a>_complete`;
  anything else is a chapter and needs it reached
  (`Save->HasReachedChapter`).
- **Hub / Josh / detail4 field notes** (`journal_<id>`, unlock
  a chapter): the chapter reached.
- **Anchor notes** (`note_<id>`, unlock `A2`/`A3`/`A4`):
  `anchor_<a>_complete` ONLY — open alone does not unlock
  one, unlike a Rivers journal on the same anchor
  (`read_anchor_note` vs `read_journal`). The `FoundFlag`
  prefix (`note_` vs `journal_`) is the discriminator, the
  same split the Python read functions make.
- **Historic notes** (`note_<id>`, unlock `H1`…`H40`):
  `historic_<chapter>_complete`.
- **Field notes** (`fieldnote_<id>`): the `unlock_beat` in
  `CompletedBeats`.

With no save loaded everything reads locked — the rules need
`Flags` / `CompletedBeats` / the chapter.

### 2.4 Availability now (IsCollectibleAvailableNow)

The find / start rules, from `collectibles.py echo_at` /
`conversations_for` and the read rules:

- **Echo** — the current timeline state is in its
  `VisibleStates` (the Timeline Sight half of the rule is the
  character's, not the journal's — this is the state half).
- **Ledger** — its state is the current state (the current
  state's page is always readable).
- **Journal / field note** — its lock is open (§2.3).
- **Conversation** — the current state is in its states, the
  entry is not yet talked (a finished conversation is done,
  not available), and the current state has not passed its
  expiry (`conversations_for`: `TL.ORDER.index(state) <=
  TL.ORDER.index(expires)`). `ETimelineState` is declared in
  ladder order (`S0, S1, S1a, S1b, S2, S2a, S3, S3a, S4, S5`),
  so the "has not passed" check is an integer comparison on
  the enum values.

### 2.5 The filters and the counts

- **By type** (`GetCollectibleRowsForType`): the spec's `Type`
  (`Echo` 87 / `Ledger` 10 / `Journal` 88 / `FieldNote` 6 /
  `Conversation` 82).
- **By found** (`GetCollectibleRowsForFound`): the row's
  `bFound`.
- **Combined** (`GetCollectibleRowsFiltered`): `TypeFilter`
  `All` means any type, `FoundFilter` `All` means any found
  state. The filter enums carry the `All` values — the data
  enum is not extended with one, the same split the quest
  journal makes for its status filter. An invalid filter value
  logs once and matches nothing (the resolution happens before
  the loop, not once per row).
- **Counts** — `GetTotalCountForType` counts off the specs
  (pure table data, right even while unbound); `GetFoundCount`
  / `GetFoundCountForType` count off the rows (0 with no save
  loaded). The widget's tab badges read these, not a recount
  of the filtered lists.
- **Erased, in log order** (`GetErasedRows`): the one list
  whose order differs. Every other list is table order; the
  erased list is `ErasedLog` order — the order the entries
  died — matching `menus.py journal_pages`' Erased page and
  `hud.py erased_page`. Unlike the quest journal's erased
  list (which shows only the erased QUESTS, with the full
  quest row attached), this one shows the raw log: every
  entry the log holds, quests AND conversations (a
  conversation goes in the log when its state is erased —
  `collectibles.py` header; `echo_validate.py` pins
  `hl_conv_dylan_seam` erased on S1→S1a), as a bare id +
  from → to, because a conversation has no quest row to
  attach. The log dedupes by id (the `game_state.py` rule);
  the journal keeps a defensive `Seen` set so a doubled
  entry can never double the row.

### 2.6 Read-only, and the one new delegate

The journal writes nothing: no `Flags.Add`, no
`CompletedBeats.Add`, no `QuestsDone.Add`, no `ErasedLog.Add`,
no `AddScrip`, no `MarkBeatComplete`, no beat report. The
validator enforces the negatives by source inspection.
Finding an Echo, reading a Ledger page or a journal, or
finishing a conversation stays with the code that awards it —
the C++ collection path (`UEchoCollectibleAward`, code sprint
38, `Docs/cpp-collection-path.md`), which sets the flag and
then calls `NotifyCollectibleFound`; the Python directors'
`find_echo` / `read_ledger` / `read_journal` /
`read_historic_note` / `read_anchor_note` /
`ConversationSession.finish` are the awarding code in the
Python half.

`NotifyCollectibleFound` is the journal's one announcement:
it broadcasts `OnCollectibleFound` (the id + its type) and
nothing else — it never touches the save. It warns on an
unknown id (no broadcast) and warns when a save is loaded but
does not yet carry the flag (the flag must be recorded first,
or the widget re-reads the entry as not-found). There was no
existing C++ delegate that covers "a collectible was found"
(the game mode's `OnBeatCompleted` covers beats, and most
collectibles are not beats), so this is the first, not a
duplicate — and the HUD forwards it AND fires
`OnCollectiblesJournalChanged` on it, so the widget re-reads
the lists. That is the same pattern as the quest journal's
`OnQuestJournalChanged` on the quest director's five
delegates: one delegate on the source, one re-read signal on
the HUD, no second event system.

### 2.7 One deliberate difference from the Python journal

`menus.py journal_pages` returns six separate tab lists
(`echoes`, `ledger`, `rivers_journals`, `field_notes`,
`conversations`, `erased`). This viewer returns ONE list in
tab order, filtered per type — the widget's tabs are filters
over the one list, not six lists to keep in sync. The order
inside each type is the Python tab's order, so a tab filtered
by type reads exactly as the Python tab does.

## 3. Wiring

| Piece | Call |
|---|---|
| Game mode | Creates the journal in `BeginPlay` (`NewObject<UEchoCollectiblesJournal>(this, TEXT("CollectiblesJournal"))`, then `Initialize(this)`), AFTER `LoadSaveFromSlot` — so `CurrentSave` exists when the journal first reads it (the journal reads the save lazily on every getter, so the order is belt-and-braces, not load-bearing). The journal lives ON the game mode (not as a separate placed actor, and not on a director — there is no collectibles director), because it reads everything through the game mode's `CurrentSave` and there is exactly one game mode per level |
| Game mode | `GetCollectiblesJournal()` — returns the owned member directly. No `TActorIterator` finder is needed: the owner returns its own member. Null before `BeginPlay` creates it |
| HUD | Binds the journal's `OnCollectibleFound` in `BindWorldActors` (re-tried in `Tick` while unbound, like every other binding — the journal is a `UObject` on the game mode, not a placed actor, so there is no iterator scan; the HUD reads it off the cached game mode). `GetCollectiblesJournal()` / `OpenCollectiblesJournal()` / `CloseCollectiblesJournal()` / `IsCollectiblesJournalOpen()` + the filtered-list getters + the counts (thin forwards, empty / 0 when no journal is bound) + `OnCollectiblesJournalOpened` / `OnCollectiblesJournalClosed` / `OnCollectibleFound` / `OnCollectiblesJournalChanged` |
| Widget | `WBP_Journal` (`menus.py`'s journal-viewer checklist) reads the lists off the HUD getters and re-reads them on `OnCollectiblesJournalChanged`; it shows the found notice on `OnCollectibleFound`. The layout is the designer's — this sprint is data + events only |
| Save | Read-only: `Flags` (the found state, via the spec's `FoundFlag`), `CompletedBeats` (field-note unlocks), `CurrentChapter` (journal chapter locks), `TimelineState` (Echo visibility, Ledger current-state rule, conversation state / expiry), `ErasedLog` (erased order) |

No new `OnBeatCompleted` forward: the journal reads state, it
never advances it. A collectible found anywhere is picked up the
next time a row is built — and the HUD fires
`OnCollectiblesJournalChanged` on the found event that follows
it.

## 4. Validation

`cpp_validate.py` gains `validate_collectibles_journal_classes()`,
hooked into `main()` after `validate_quest_journal_classes()`
and before `validate_banned_patterns()`. It checks:

- The files, the class / struct / enum / delegate declarations,
  and the game-mode / HUD additions.
- The generated table, parsed back field-for-field against the
  Python directors: all 273 ids in `menus.py journal_pages`
  order, the per-list counts (Echoes 12 / 5 / 4 / 4 / 4 / 4 / 4
  / 6 / 40 / 4, Ledger 10, journals 8 / 3 / 4 / 4 / 4 / 4 / 4 /
  12 / 2 / 3 / 40, field notes 6, conversations 82 with
  Dylan 26 / Charlie 22 / Ava 20 / FAR leader 14), every
  entry's `FoundFlag` (including the double-`echo_` flag and
  the `note_` flags on the anchor / historic notes), and spot
  texts (the bodega menu, the S1 Ledger headline, Rivers
  journal 1, the `dylan_bodega` lines joined with `" / "`).
- The viewer behaviour by source inspection: the read-only
  negatives (no `Flags.Add`, `CompletedBeats.Add`,
  `QuestsDone.Add`, `ErasedLog.Add`, `AddScrip`,
  `MarkBeatComplete` in the journal), the reuse (the generated
  table's `FindCollectible` / `GetCollectibleOrder`, the save's
  `Flags.Contains`, `CompletedBeats.Contains`,
  `HasReachedChapter`, `ErasedLog`, `FEchoTimelineData::
  StateToString` / `StateFromString`), the Ledger
  current-state rule, the lock rules (the `trial1_complete`
  / `anchor_<a>_open` / `anchor_<a>_complete` / `historic_<c>_
  complete` flags and the `note_` prefix split), the
  availability rules (the visible-states check, the expiry
  comparison), the combined filter (both `All` cases, resolved
  before the loop), the erased list in log order with its
  `Seen` dedupe, the game mode's ownership (creation in
  `BeginPlay` after `LoadSaveFromSlot`, `GetCollectiblesJournal`
  returning the member), and the HUD (open / close / the
  forwards / the counts / the four events / the
  `OnCollectibleFound` binding and `OnCollectiblesJournalChanged`
  in `HandleCollectibleFound`).
- **Test hook — the journal's per-type counts match the Python
  directors for a sample save.** The sample save is S3, chapter
  13b, flags = `echo_echo_bodega_menu` + `echo_echo_train_ticket`
  + `echo_echo_paper_sheet` + `ledger_S1` +
  `journal_rivers_journal_1` + `journal_rivers_journal_2` +
  `note_historic_note_1` + `note_anchor_note_a2` +
  `fieldnote_market` + `talked_dylan_bodega` +
  `talked_charlie_wall` + `trial1_complete` + `anchor_a2_open`
  + `anchor_a2_complete` + `historic_h1_complete`,
  completed beats = `J9B.1a`, erased log =
  `hl_conv_dylan_seam` (S1 → S1a) then `Q_FAR_POSTERS`
  (S1 → S1b). The validator derives the expected found state
  with the Python rules and checks: Echoes 3/87, Ledger 2/10
  (S1 read, S3 current-state — the S3 page reads found with
  no `ledger_S3` flag), journals 4/88 (two `journal_` flags,
  one anchor note, one historic note), field notes 1/6,
  conversations 2/82, total 12/273; `echo_far_band` available
  now and `echo_bodega_menu` not (S1 is not the current
  state); Ledger S3 available now and S1 not; Rivers journal
  3 locked (no A3 flag) and journal 2 unlocked (A2 open);
  historic note 2 locked and anchor note 3 locked (complete
  only — open alone does not unlock an anchor note);
  `fieldnote_holdout` locked (its beat `J13.1` is not
  complete) and `fieldnote_market` unlocked; `dylan_sewers`
  available now, `dylan_bodega` not (already talked), and
  `hub3_talk_painter` not (S0-only); the erased list in log
  order is exactly `[hl_conv_dylan_seam, Q_FAR_POSTERS]` —
  the conversation entry first, because S1 → S1a died before
  S1 → S1b. The C++ side is checked by source inspection
  (the journal's `BuildRow` reads the found state off
  `FoundFlag` via `Flags.Contains`, the Ledger rule off
  `StateToString`, the locks off the flag / beat / chapter
  rules, the availability off the state / expiry rules, and
  the erased rows off `ErasedLog`).
- The doc pins (273, 87, 10, 88, 6, 82, `ECHO-CODE-37`, the
  method names, `echo_echo_bodega_menu`, `ledger_S1`,
  `journal_rivers_journal_1`, `note_historic_note_1`,
  `fieldnote_market`, `talked_dylan_bodega`,
  `hl_conv_dylan_seam`, `GetCollectiblesJournal`,
  `NotifyCollectibleFound`, `OnCollectibleFound`,
  `OpenCollectiblesJournal`, `CloseCollectiblesJournal`,
  `OnCollectiblesJournalChanged`, `WBP_Journal`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-37)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The campaign
walk is unaffected: it completes beats through the Python
directors, and no C++ journal state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 119 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-37 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the journal: play with the `ECHO` game mode, load a
   save at S3 / ch. 13b with the sample flags from §4.
   `GetCollectiblesJournal()` on the game mode must return the
   journal (not null — the game mode's `BeginPlay` created it);
   `GetCollectibleRows()` must return 273 rows in journal_pages
   order; the `echo_bodega_menu` row must read found with title
   "A menu from the bodega, 2010"; the S3 Ledger row must read
   found (the current-state rule) with no `ledger_S3` flag on
   the save; `GetCollectibleRowsForType(Echo)` must return 87
   rows and `GetFoundCountForType(Echo)` must read 3;
   `GetCollectibleRowsFiltered(Conversation, Found)` must
   return the 2 talked conversations; `GetErasedRows()` must
   return `[hl_conv_dylan_seam, Q_FAR_POSTERS]` in that order;
   `IsCollectibleUnlocked("rivers_journal_3")` must read false
   and `IsCollectibleUnlocked("fieldnote_market")` true. Call
   `OpenCollectiblesJournal()` on the HUD —
   `OnCollectiblesJournalOpened` must fire and
   `IsCollectiblesJournalOpen()` must read true. Call
   `NotifyCollectibleFound("echo_far_band")` after setting the
   `echo_echo_far_band` flag — `OnCollectibleFound` must fire
   and the next `GetCollectibleRows()` read must show it found;
   the save must be unchanged by every journal call except the
   flag the caller set (the journal writes nothing).

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoCollectiblesJournal.h` — `TArray<FEchoCollectibleRow>`
   returned by value from `UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetCollectibleRows` and the three filtered
   getters).** A `TArray<USTRUCT>` return by value — the quest
   journal already returns a `TArray<USTRUCT>` by value (sprint
   36 #1, still open); a struct with a nested
   `TArray<FEchoCollectibleLine>` should be the same shape, but
   confirm it — especially the nested array inside the returned
   struct.
2. **`EchoCollectiblesJournal.h` — `FEchoCollectibleRow`
   returned by value from `UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetCollectibleRow`).** A single `USTRUCT`
   return by value — the same shape as the quest journal's
   `GetQuestRow` (sprint 36 #2, still open), but confirm a struct
   carrying five `TArray` members (VisibleStates + Lines, plus
   the three `FString`/`FName` scalars that matter) passes UHT.
3. **`EchoCollectiblesJournal.h` — `UPROPERTY()
   TObjectPtr<AEchoGameMode> GameMode` with only a forward
   declaration of `AEchoGameMode`.** The HUD header already does
   this for its cached directors (the proven in-module pattern),
   and the quest journal does it for its director (sprint 36 #3,
   still open) — but this is the first `TObjectPtr` to an
   `AGameModeBase` subclass held this way, so confirm UHT
   accepts the forward-declared game mode type in a
   `UPROPERTY`.
4. **`EchoCollectiblesJournal.h` — the inline `GetGameMode()`
   returning the `TObjectPtr` member.** Inline getters in the
   header are the HUD's pattern (`GetQuestDirector()`), but
   confirm the `TObjectPtr`-to-raw-pointer conversion compiles
   in an inline body with only the forward declaration visible
   (sprint 36 #4 is the same question for the quest journal).
5. **`EchoCollectiblesJournal.cpp` — `GetCollectibleTypes()`
   returning a braced initializer list of enum values
   (`return { EEchoCollectibleType::Echo, ... };`).** A
   `TArray<Enum>` built from an initializer list in a return
   statement — the generated table's `GetCollectibleOrder`
   returns a `static const TArray<FName>` built the same way,
   but confirm the non-static return-by-value form with an
   enum element type compiles.
6. **`EchoCollectiblesJournal.cpp` — `IsSpecUnlocked`: `const
   FString FlagPrefix = Spec.FoundFlag.ToString().Left(5);`
   and `FlagPrefix == TEXT("note_")`.** An `FString` built from
   a `Left()` slice, compared with a `TEXT()` literal — confirm
   the `==` form resolves (the `!=` form on `FName` is
   in-module, sprint 36 #7, but this is `FString` vs literal).
7. **`EchoCollectiblesJournal.cpp` — `IsSpecUnlocked`: the
   `FName(*FString::Printf(TEXT("anchor_%s_complete"),
   *UnlockLower))` construction.** An `FName` built from a
   `Printf` temporary — the quest data's
   `GetHistoricCompleteFlag` already builds an `FName` from a
   `Printf` (sprint 24), so the shape is in-module, but confirm
   the lower-cased `FString` argument form compiles the same way.
8. **`EchoCollectiblesJournal.cpp` — `IsSpecAvailableNow`:
   `const FName CurrentState(*FEchoTimelineData::
   StateToString(Save->TimelineState));`.** An `FName` built from
   a returned-by-value `FString` temporary — the game mode
   already does `FName(*GetWorld()->GetMapName())`, so the shape
   is in-module, but confirm the `static` function call in the
   dereference compiles.
9. **`EchoCollectiblesJournal.cpp` — `IsSpecAvailableNow`: the
   expiry comparison `static_cast<int32>(Save->TimelineState)
   <= static_cast<int32>(FEchoTimelineData::StateFromString(
   Spec.ExpiresState.ToString()))`.** Two `static_cast<int32>`
   on enum values, one of them through a `StateFromString`
   call — confirm the cast on the `StateFromString` return
   compiles, and that `StateFromString` returns `Invalid`
   (not a crash) for an empty expiry — the guard is the
   `VisibleStates.Contains` check above it, which fails first
   for a non-conversation, so the cast is only reached for
   conversations, which always carry an expiry.
10. **`EchoGameMode.cpp` — `NewObject<UEchoCollectiblesJournal>(
    this, TEXT("CollectiblesJournal"))` in `BeginPlay`.** `NewObject`
    with an explicit `FName` — the quest director does the same
    for its journal (sprint 36 #5, still open); confirm the
    two-argument form (Outer, Name) is right for a `UObject`
    created on the game mode, and that creating it after
    `LoadSaveFromSlot` (not in the constructor, like the audio
    director) is the correct order.
11. **`EchoHUD.cpp` — `if (UEchoCollectiblesJournal* Journal =
    GetCollectiblesJournal())` in every collectibles getter, and
    the same shape in `BindWorldActors`.** An `if`-initializer
    with a pointer declaration — the quest journal getters use
    the same shape (sprint 36 #10, still open) — but confirm the
    `GetCollectiblesJournal()` const call inside the const getter
    resolves (the HUD's `GetCollectiblesJournal` is const, the
    game mode's is not — the call goes through the non-const
    `CachedGameMode` pointer, which is the same shape as the
    quest journal's director call).
12. **`EchoHUD.h` — `#include "EchoCollectiblesJournal.h"` (which
    includes `EchoCollectiblesData.h` and
    `EchoTimelineTypes.h`).** The HUD header previously included
    the quest journal header for the same reason (the row struct
    must be a complete type for the `TArray<
    FEchoCollectibleRow>` returns). Confirm no include cycle:
    the journal header includes the data + timeline-types
    headers, neither of which includes the HUD header, so the
    chain terminates — and the game mode header does NOT include
    the journal header (forward declaration only).

## 6. What is NOT yet in C++

- The UMG collectibles widget layout itself (`WBP_Journal` —
  `menus.py`'s journal-viewer checklist) — a designer / laptop
  step. The hook is here: the open flag, the filtered lists,
  the single-row getter, the per-type counts, the lock /
  availability state, the erased list, and all four events
  (plus the found event, which already fires).
- The C++ collection path itself — BUILT in code sprint 38
  (`Docs/cpp-collection-path.md`): `UEchoCollectibleAward` is the
  one writer of collectible `FoundFlags` (flag first, then the
  journal's `NotifyCollectibleFound`), the interaction component
  routes collectible interactables through it, and the game
  mode's `OnBeatCompleted` consults the generated beat ->
  collectible mapping (0 rows — no Python beat awards a journal
  collectible; the three orphan `echo_*` beat flags are story
  flags, not journal awards). The Timeline Sight hold that
  reveals an Echo — BUILT in code sprint 41
  (`Docs/cpp-sight-reveal-hook.md`): the sight effect owns the
  3 s hold on the focused Echo and calls the award path on
  completion. The C++ conversation session is BUILT in code sprint 39
  (`Docs/cpp-conversation-session.md`): `UEchoConversationSession`
  walks the lines and finishes through the award path.
- The scrip shop: the quest journal already shows the balance,
  but there is no spend path — `hub_economy.py` ITEMS (bandage
  15, painkillers 25, canned food 20, extra cot 80, blackout
  curtains 60, radio battery 120) has no C++ shop UI, by the
  Python doc's own "Data-level only" note. (BUILT in code sprint 42: `UEchoScripShop` — see `Docs/cpp-scrip-shop.md`.)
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
