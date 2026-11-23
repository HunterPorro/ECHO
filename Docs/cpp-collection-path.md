# ECHO C++ — the collection path (ECHO-CODE-38)

Code sprint 38, Nov 22, 2026. The first C++ collection path —
sprint 37 and the collectibles journal named it as still not in
C++: the journal was read-only by design, and no C++ code awarded
a collectible — the Python directors' `find_echo` / `read_ledger` /
`read_journal` / `read_historic_note` / `read_anchor_note` /
`ConversationSession.finish` were the awarding code, the
interaction component had no collectible branch, and no director
called `NotifyCollectibleFound`. This sprint builds the write
side: the one place in C++ that records a collectible as found,
the interaction-component route that reaches it, and the beat
check that consults the award mapping on every beat completion.
The journal stays read-only — the award path is the only writer.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 123 total commits (121 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 71 headers / 71
sources. No gameplay counts changed (an award path + wiring
sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers,
97 quests (57 hub + 40 historic), 634 quest beats, 287 quest
objectives, 72 encounters, 14 weapons, 98 patrols, 29
cinematics, 16 set pieces, 54 anchors, 258 dialogue beats, 273
collectibles (87 Echoes / 10 Ledger / 88 journals / 6 field
notes / 82 conversations), 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_collectible_awards.py` | The generator: reads the three `BEAT_EFFECTS` tables + the journal `FoundFlag` set and writes the award mapping below. Pinned counts fail loudly instead of writing a short table |
| `Source/ECHO/Public/EchoCollectibleAwardData.h` + `Private/EchoCollectibleAwardData.cpp` | The generated beat -> collectible mapping (`FEchoCollectibleAwardData`, 0 rows today — see §2.3) — never hand-edited |
| `Source/ECHO/Public/EchoCollectibleAward.h` + `Private/EchoCollectibleAward.cpp` | `UEchoCollectibleAward`: the award path — `AwardCollectible` (the single writer), `AwardCollectibleForBeat` (the beat check), `IsCollectibleFound` (the Blueprint found check) |
| `Source/ECHO/Public/EchoCollectibleInteractable.h` + `Private/EchoCollectibleInteractable.cpp` | `IEchoCollectibleInteractable`: the interface a collectible actor implements to carry its collectible id (the .cpp exists only so the header has a matching source, like `EchoInteractableInterface.cpp`) |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | The game mode owns the award path (created in `BeginPlay` right after the journal), gains `GetCollectibleAward()` / `AwardCollectible()` / `AwardCollectibleForBeat()` / `IsCollectibleFound()`, and calls the beat check from `OnBeatCompleted` before the autosave |
| `Source/ECHO/Public/EchoInteractionComponent.h` + `Private/EchoInteractionComponent.cpp` | `TryInteract()` routes a focused actor that implements `IEchoCollectibleInteractable` through the award path instead of through `Interact()` |
| `Source/ECHO/Public/EchoCollectiblesJournal.h` | Stale comments fixed: the journal now names `UEchoCollectibleAward` as its caller instead of saying no C++ collection path exists |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_collection_path_classes()` section + the test hook |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-38 marked done |

No hand transcription: the mapping is generated, and the
validator parses the generated entries back and checks them
against the Python directors (see §4).

## 2. The Python rules mirrored, exactly

### 2.1 What awards a journal collectible, in Python

The six read functions are the ONLY awarding code. Nothing
else in Python sets a journal `FoundFlag`:

| Type | Python award | Flag | Gate (enforced by the award) |
|---|---|---|---|
| Echo | `find_echo` / `find_historic_echo` / `find_deepen4_echo` / `find_detail4_echo` | `echo_<id>` | already-found refusal, then current state in `VisibleStates` |
| Ledger | `read_ledger` | `ledger_<state>` | already-read refusal only — NO state gate |
| Journal (Rivers / hub / Josh / detail4) | `read_journal` | `journal_<id>` | lock first (A1: `trial1_complete`; A*: `anchor_<a>_open` OR `anchor_<a>_complete`; chapter: reached), then already-read |
| Journal (anchor / historic note) | `read_anchor_note` / `read_historic_note` | `note_<id>` | lock first (`anchor_<a>_complete` ONLY for anchor notes — open alone does not unlock one; `historic_<c>_complete` for historic notes), then already-read |
| Field note | the `systems_deep` `JOURNAL_DEEP` read path (menus.py 6th tab) | `fieldnote_<id>` (the flag in the entry itself) | `unlock_beat` in `CompletedBeats` |
| Conversation | `ConversationSession.finish` | `talked_<id>` | availability first (`conversations_for`: state matches, not yet talked, state not past expiry) |

`AwardCollectible` mirrors that table, per type, in the
Python's own order per type (already-found before state for
Echoes, lock before already-read for journals / notes — the
already-found check runs first for every type in C++, so the
gate is the only remaining refusal after it). It never
re-derives a flag: the spec's `FoundFlag` is read off the
generated table (`FEchoCollectiblesData`), the same table the
journal reads. It never re-implements a gate either: the lock
and availability checks are the journal's public getters
(`IsCollectibleUnlocked` / `IsCollectibleAvailableNow`) —
one rule, one place.

Two deliberate differences, both documented in the code:

- **Ledger: the award follows the read rule, not the display
  rule.** `read_ledger` has no state gate — any state's page
  can be read at any time — but the journal's availability
  display shows a Ledger page as available only in its own
  state (sprint 37 §2.4). `AwardCollectible` takes no gate
  for Ledger pages. A widget that greys out a non-current
  page is showing availability, not awardability; the award
  path is the read rule.
- **Echo: the award enforces the state half only.** `find_echo`
  checks only the state + already-found; the Timeline Sight
  hold (3 s, per the collectibles header) is the actor's
  visibility rule — the Echo is hidden until Sight is held —
  not the award function's. The award path enforces the state
  half; the level / sight system enforces the hold.

### 2.2 Idempotency

Every Python read function refuses an already-found entry
(`find_echo`: "Already found"; `read_ledger` / `read_journal`:
"Already read"). `AwardCollectible` does the same: when the
save already carries the spec's `FoundFlag` it returns false,
records nothing, and broadcasts nothing — a plain log, not a
warning, because a second Interact press on a spent pickup is
normal play, not an error. Collecting twice never
double-awards and never re-fires `OnCollectibleFound`. The
flag write itself is a `TSet` add, so even a caller that
bypassed the check could not duplicate the flag — but the
refusal is what keeps the event from firing twice.

The flag is recorded FIRST and the journal's
`NotifyCollectibleFound` is called SECOND. The order is
load-bearing: the journal warns when the flag is not
recorded yet (the widget would re-read the entry as
not-found), so the award path is the one caller that
guarantees the order. `AwardCollectible` is the ONLY
`Flags.Add` for a collectible in the module — the journal is
read-only, and the directors' beat-effect flags
(`keycard_2010`, the three orphan `echo_*` flags, the Rivers
`rivers_recording_N` flags) are story flags, never journal
`FoundFlags`.

### 2.3 The beat mapping is empty — by ground truth, not by omission

The game mode's `OnBeatCompleted` calls
`AwardCollectibleForBeat` for every completed beat, and the
generated mapping (`FEchoCollectibleAwardData`, from
`Kit/tools/gen_collectible_awards.py`) has **0 rows**. That
is what the Python directors say, checked three ways:

- **The beat "collectible" triggers award nothing.** The
  keycard (A2B.7), the prototype (Q_LAB_GHOST.B3), the Capone
  photograph (A4B.4), the Rivers recordings (RV*B.6/.7), the
  quest pickups (manifest, papers, samples) — the Python
  runtimes complete the beat and hide the pickup actor on
  those triggers. None of them calls a read function, and
  none of them sets a journal flag. They are beat mechanics
  (pick up the object to advance the beat), not journal
  awards.
- **The three `BEAT_EFFECTS` flags that look like Echo awards
  are story flags, not journal awards.** `A4B.4` sets
  `echo_chicago_photo`, `H2B.7` sets `echo_medici_coin`,
  `H5B.7` sets `echo_archimedes_mirror` — but no collectible
  id `chicago_photo`, `medici_coin`, or `archimedes_mirror`
  exists in the 273-entry table, so there is no journal row
  for them to light up. Worse, the strings would not match
  even if the entries existed: `find_echo` records
  `echo_<id>`, so an entry id `chicago_photo` would record
  `echo_echo_chicago_photo`, not `echo_chicago_photo`. The
  beat flags and the journal flags are two different
  namespaces that happen to share a prefix. The C++
  directors already set those three flags themselves in
  `ApplyBeatEffect` — the award path deliberately does NOT
  touch them, and the generator pins them as known orphans
  (see §2.4).
- **The quest echoes are Sight visions, not journal entries.**
  Q_WORLD_ECHO / Q_WORLD_ECHO2's echoes are `sight` triggers
  (hold 2.0 s); completing their stage beat sets no flag.
  The field notes unlock on a beat (`unlock_beat` in
  `CompletedBeats`) but are awarded by being read, not by
  the beat completing — the beat UNLOCKS, the award path
  AWARDS. No mapping entry for them either.

So `AwardCollectibleForBeat` returns false silently for every
beat today. The table and the hook still exist, because the
day Python adds a real beat -> journal link (a
`BEAT_EFFECTS` `"flag"` that IS a journal `FoundFlag`), the
regeneration picks it up and the award fires with no C++
edit — the generator's `EXPECTED_BEAT_AWARDS` pin (0) is
what fails loudly instead of silently writing a short table.
The mapping is consulted on the beat path and the direct
award on the interact path; a beat that awards nothing is
not an error, it is the common case.

### 2.4 The generator's orphan pins

`gen_collectible_awards.py` rebuilds the journal `FoundFlag`
set by the same six rules `gen_collectibles_data.py` uses
(273 flags, asserted), reads the three `BEAT_EFFECTS` tables
(anchors / historic / rivers — the only beat tables that set
a flag on completion), and maps a beat exactly when its flag
IS a journal `FoundFlag`. It also asserts:

- The three known orphans are still there, on their beats,
  and still NOT journal `FoundFlags` (`A4B.4` /
  `echo_chicago_photo`, `H2B.7` / `echo_medici_coin`, `H5B.7` /
  `echo_archimedes_mirror`). If Python ever adds a journal
  entry for one of them, the generator fails and a human
  decides whether the beat or the journal owns the award —
  the flag strings do not match the `find_echo` rule, so the
  decision cannot be automated.
- No OTHER beat flag starts with a collectible-looking prefix
  (`echo_` / `ledger_` / `journal_` / `note_` / `fieldnote_` /
  `talked_`) unless it is mapped or a known orphan. A new
  one fails loudly instead of being silently ignored.
- The beat-flag-effect count is pinned (10: anchors 2,
  historic 2, rivers 6) and every `BEAT_EFFECTS` beat id
  exists in its module's beat list.

The `CHOICE_EFFECTS` flags (`ava_echo_kept` /
`ava_echo_let_go`) are NOT in scope: they are choice flags,
not beat flags, and neither is a journal `FoundFlag`.

### 2.5 The interaction route

A collectible actor is an ordinary interactable
(`IEchoInteractable`: prompt + `Interact` + `CanInteract`)
that ALSO implements `IEchoCollectibleInteractable` and
returns its collectible id from `GetCollectibleId`
(`"echo_bodega_menu"`, `"S1"` for a Ledger page,
`"rivers_journal_2"`, `"dylan_bodega"`). `TryInteract`
checks that interface first on the focused actor: when it
is implemented and the id is not `NAME_None`, the component
reads the id, gets the game mode, and calls
`AwardCollectible` — `Interact()` never runs for a
collectible, so the flag + found event happen in exactly
one place. `NAME_None` (an actor that implements the
interface but carries no id) falls through to the ordinary
path. No game mode (the template game mode) means no award
path: the interact is refused with a warning, never silently
swallowed into `Interact()`.

The actor's own `Interact()` should be empty on a
collectible actor. If a Blueprint implements both and its
`Interact()` also awards, the award is idempotent — the
second call refuses — but that is a bug in the Blueprint,
not a second award path.

`CanInteract` on a collectible actor must return false once
the collectible is found, so the component stops focusing
it — the interface's own "a spent interactable returns
false forever" rule. The Blueprint reads that off the game
mode's `IsCollectibleFound`, which returns the journal row's
`bFound` — the same value the widget shows, including the
Ledger current-state rule. With no journal bound it falls
back to the flag itself (without the Ledger display rule).

After an award the component re-scans immediately, the same
as after an ordinary interact: the actor is now spent and
`CanInteract` false, so the focus moves on without waiting
for the scan interval.

### 2.6 The game-mode beat hook, and the autosave order

`OnBeatCompleted` calls `AwardCollectibleForBeat(BeatId)`
AFTER all eight director forwards and BEFORE
`TriggerAutosaveForBeat` — the sprint-29 ordering rule.
The award writes a `FoundFlag` to the save, and a checkpoint
autosave must capture it; firing the autosave first would
write the slot one award behind (the same staleness sprint
29 fixed for trial checkpoints). The award is idempotent and
the forwards never re-report, so the hook cannot loop. The
three orphan-flag beats are unaffected: their flags land in
the directors' `ApplyBeatEffect` during the forwards, and
the award check after them finds no mapping entry for the
beat and returns false silently.

## 3. Wiring

| Piece | Call |
|---|---|
| Game mode | Creates the award path in `BeginPlay` (`NewObject<UEchoCollectibleAward>(this, TEXT("CollectibleAward"))`, then `Initialize(this)`), right AFTER the journal — the award path reads the journal's gates and fires its found announcement, so the journal must exist first (the award path reads the journal lazily through `FindJournal()`, so the order is belt-and-braces, not load-bearing). The award path lives ON the game mode (not as a separate placed actor, and not on a director — there is no collectibles director), because it writes the save, which the game mode owns, and announces through the journal, which the game mode owns |
| Game mode | `GetCollectibleAward()` — returns the owned member directly. No `TActorIterator` finder, the owner returns its own member. Null before `BeginPlay` creates it |
| Game mode | `AwardCollectible(FName)` / `AwardCollectibleForBeat(FName)` / `IsCollectibleFound(FName)` — thin forwards to the award path, false when no award path exists yet (before `BeginPlay`). Level code and Blueprints award through these; the HUD needs no new hook — the found event already flows through the journal's `OnCollectibleFound` (sprint 37) and the HUD already forwards it and fires `OnCollectiblesJournalChanged` on it |
| Interaction component | `TryInteract()` checks `Implements<UEchoCollectibleInteractable>()` on the focused actor before `Interact()`; a collectible id routes to `GameMode->AwardCollectible(id)` (game mode via `GetWorld()->GetAuthGameMode<AEchoGameMode>()`, the character's pattern), then re-scans |
| Collectible actor (Blueprint) | Implements `IEchoInteractable` (prompt + `CanInteract` false once found, via `IsCollectibleFound`) + `IEchoCollectibleInteractable` (`GetCollectibleId`); its `Interact()` stays empty |
| Journal | Unchanged behaviour — `NotifyCollectibleFound` is now actually called, by the award path, after the flag is set. The journal's own warning (flag not recorded yet) can now only fire on a caller that bypasses the award path |
| Save | The award path is the only writer of collectible `FoundFlags` in C++: `Flags.Add(Spec->FoundFlag)` once per award, then the journal announcement. No other save field is touched by an award |

No new delegate: the found announcement is the journal's
`OnCollectibleFound`, fired by `NotifyCollectibleFound` —
this class never broadcasts directly, so there is exactly
one "a collectible was found" event in the module.

## 4. Validation

`cpp_validate.py` gains `validate_collection_path_classes()`,
hooked into `main()` after
`validate_collectibles_journal_classes()` and before
`validate_banned_patterns()`. It checks:

- The files, the class / interface / generated-table
  declarations, and the game-mode / interaction-component
  additions.
- The generated table, parsed back field-for-field against
  the Python directors: 0 beat awards (the mapping is empty),
  all 10 beat flag effects accounted for (anchors 2, historic
  2, rivers 6), the three orphan flags present in Python
  `BEAT_EFFECTS` on their beats and absent from both the
  mapping and the journal `FoundFlag` set, and no other
  collectible-looking beat flag anywhere.
- The award behaviour by source inspection: the idempotent
  already-found refusal (`Flags.Contains(Spec->FoundFlag)`
  before any `Flags.Add`, returning false), the flag-then-
  notify order (`Flags.Add` before `NotifyCollectibleFound`
  in `AwardCollectible`), the per-type gates (Echo /
  Conversation through `IsCollectibleAvailableNow`, Journal /
  FieldNote through `IsCollectibleUnlocked`, Ledger with no
  gate, unknown type refused), the beat check consulting the
  generated mapping (`FindAwardedCollectible`) and returning
  false silently with no entry, the journal staying read-only
  (no `Flags.Add` in `EchoCollectiblesJournal.cpp` — the
  award path is the only writer), the game mode's ownership
  (creation in `BeginPlay` after the journal, `GetCollectibleAward`
  returning the member), the `OnBeatCompleted` hook (the
  `AwardCollectibleForBeat` call sits after the campaign
  forward and before `TriggerAutosaveForBeat`), and the
  interaction route (the `Implements<UEchoCollectibleInteractable>`
  check, the `GetCollectibleId` read, the `GetAuthGameMode`
  lookup, and the re-scan after the award).
- **Test hook — the award rules match the Python directors
  for a sample save.** The sample save is the sprint-37 one
  (S3, chapter 13b, flags = `echo_echo_bodega_menu` +
  `echo_echo_train_ticket` + `echo_echo_paper_sheet` +
  `ledger_S1` + `journal_rivers_journal_1` +
  `journal_rivers_journal_2` + `note_historic_note_1` +
  `note_anchor_note_a2` + `fieldnote_market` +
  `talked_dylan_bodega` + `talked_charlie_wall` +
  `trial1_complete` + `anchor_a2_open` +
  `anchor_a2_complete` + `historic_h1_complete`,
  completed beats = `J9B.1a`, erased log =
  `hl_conv_dylan_seam` then `Q_FAR_POSTERS`). The validator
  derives the expected award outcome with the Python rules
  and checks: awarding `echo_far_band` succeeds (S3 is in
  its visible states, not yet found); awarding
  `echo_bodega_menu` again is refused (already found);
  awarding `S3` (the S3 Ledger page — the page's id IS its
  state, the flag is `ledger_S3`) succeeds (read_ledger has no
  state gate, and the S1 page is already read); awarding `rivers_journal_3` is refused
  (locked — no A3 flag); awarding `fieldnote_holdout` is
  refused (its unlock beat `J13.1` is not complete);
  awarding `dylan_bodega` again is refused (already talked);
  awarding `dylan_sewers` succeeds (S3, not expired, not
  talked); awarding `echo_chicago_photo` is refused
  (unknown id — the orphan flag is not a collectible);
  awarding for beat `A4B.4` awards nothing (no mapping
  entry); awarding for beat `H2B.7` awards nothing. The C++
  side is checked by source inspection (the already-found
  refusal, the per-type gates, the mapping lookup, and the
  flag-then-notify order).
- The doc pins (273, 87, 10, 88, 6, 82, `ECHO-CODE-38`, the
  method names, `echo_echo_bodega_menu`, `echo_chicago_photo`,
  `echo_medici_coin`, `echo_archimedes_mirror`,
  `AwardCollectible`, `AwardCollectibleForBeat`,
  `IsCollectibleFound`, `GetCollectibleAward`,
  `IEchoCollectibleInteractable`, `GetCollectibleId`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-38)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes beats through the
Python directors, and no C++ award state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 119 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-38 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the award path: play with the `ECHO` game mode, load
   a save at S3 / ch. 13b with the sample flags from §4.
   `GetCollectibleAward()` on the game mode must return the
   award path (not null — the game mode's `BeginPlay` created
   it after the journal); `AwardCollectible("echo_far_band")`
   must return true and the `echo_far_band` row must read found
   afterwards, with `OnCollectibleFound` fired once;
   `AwardCollectible("echo_bodega_menu")` must return false
   (already found) and fire nothing; `AwardCollectible(
   "rivers_journal_3")` must return false (locked);
   `AwardCollectible("echo_chicago_photo")` must return false
   (unknown id — the orphan flag is not a collectible);
   `AwardCollectibleForBeat("A4B.4")` must return false (no
   mapping entry); `IsCollectibleFound("echo_far_band")` must
   read true after the award and false before it. Place a
   Blueprint actor implementing both interfaces with id
   `echo_far_band` and press Interact in range — the award
   must fire through the component route, and a second press
   must do nothing (the actor's `CanInteract` reads false
   once found). The save must be unchanged by every award
   call except the one `FoundFlag` the award records.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoCollectibleAwardData.h` — the generated header with
   an empty `BuildBeatAwards` body.** A `TMap<FName, FName>`
   built with zero `Add` calls — confirm an empty builder
   still compiles and the static `GetBeatAwards()` returns
   a valid empty map (the collectibles table's builder
   always adds entries, so this is the first empty generated
   table in the module).
2. **`EchoCollectibleAwardData.cpp` — `FindAwardedCollectible`
   returning `GetBeatAwards().Find(BeatId)`.** A `const FName*`
   returned from a `const TMap` `Find` — confirm the const
   overload resolves (the collectibles data's `FindCollectible`
   does the same shape for a `TMap<FName,
   FEchoCollectibleSpec>`, so the shape is in-module, but
   this is the first `FName`-valued map).
3. **`EchoCollectibleAward.h` — `UPROPERTY() TObjectPtr<
   AEchoGameMode> GameMode` with only a forward declaration
   of `AEchoGameMode`.** The journal header does this for
   the same type (sprint 37 #3, still open) — confirm UHT
   accepts the forward-declared game mode type in a
   `UPROPERTY` on a second class.
4. **`EchoCollectibleAward.cpp` — `AwardCollectible`: the
   `switch (Spec->Type)` over `EEchoCollectibleType` with a
   `default:` arm that sets `bGateOpen = false`.** A switch
   over an enum class with all five cases plus a default —
   confirm no `-Werror` / UBT warning fires for the
   default-covered switch (the encounter / quest directors
   switch over enums, but this is the first switch in the
   module that assigns through every arm into one local).
5. **`EchoCollectibleAward.cpp` — `IsCollectibleFound` (const)
   calling `GameMode->GetCollectiblesJournal()` (non-const)
   through the `TObjectPtr` member.** A const method calling
   a non-const method on the pointed-to game mode — the HUD
   does the same shape through its cached game mode (sprint
   37 #11, still open) — confirm the `TObjectPtr` const
   `operator->` returns a non-const pointer here.
6. **`EchoCollectibleAward.cpp` — `Journal->
   GetCollectibleRow(CollectibleId).bFound` in the const
   `IsCollectibleFound`.** A `USTRUCT` returned by value
   from a const `UFUNCTION`, member-read in the same
   expression — confirm the temporary's member access
   compiles (the journal's own `BuildRow` reads the same
   shape, but this is the first cross-class read of a
   returned row struct).
7. **`EchoCollectibleInteractable.h` — a second
   `UINTERFACE(MinimalAPI, BlueprintType)` in the module,
   with a single `BlueprintNativeEvent` returning `FName`.**
   The interactable interface is the proven pattern, but
   confirm a second `UINTERFACE` in the same module
   generates cleanly, and that `Execute_GetCollectibleId`
   resolves for a Blueprint implementer (the
   `BlueprintNativeEvent` return-by-value shape is the
   prompt getter's shape on `IEchoInteractable`).
8. **`EchoInteractionComponent.cpp` — `FocusedInteractable->
   Implements<UEchoCollectibleInteractable>()`.** `Implements`
   with a `UINTERFACE` class argument on an `AActor*` —
   confirm the template resolves for the second interface
   (the scan already calls `Implements<UEchoInteractable>`
   on the same pointer, so the shape is in-module, but this
   is the first second-interface check on one actor).
9. **`EchoInteractionComponent.cpp` — `IEchoCollectibleInteractable::
   Execute_GetCollectibleId(FocusedInteractable)` returning
   `FName`, then `CollectibleId.IsNone()`.** The static
   `Execute_` call on the interface — confirm the generated
   `Execute_` function exists for a `BlueprintNativeEvent`
   with a `const` qualifier (the prompt getter's `Execute_`
   call is also const, so the shape is in-module).
10. **`EchoGameMode.cpp` — `NewObject<UEchoCollectibleAward>(
    this, TEXT("CollectibleAward"))` in `BeginPlay`, right
    after the journal creation.** `NewObject` with an
    explicit `FName` — the journal creation directly above
    it does the same shape (sprint 37 #10, still open);
    confirm the two back-to-back `NewObject` calls with
    distinct names compile and the second object's
    `Initialize(this)` sees the journal already created.
11. **`EchoGameMode.cpp` — `OnBeatCompleted`: the
    `AwardCollectibleForBeat(BeatId);` call between the
    campaign forward and `TriggerAutosaveForBeat(BeatId);`.**
    A bare call with its return value discarded, in the
    middle of the forward chain — confirm no unused-result
    warning fires (the `TriggerAutosaveForBeat` call below
    it discards its `bool` the same way, so the shape is
    in-module).
12. **`EchoGameMode.h` — `IsCollectibleFound` declared const
    while `AwardCollectible` / `AwardCollectibleForBeat`
    are non-const, all three forwarding to the award path.**
    Confirm the const forward (`CollectibleAward->
    IsCollectibleFound`) compiles when the member is a
    `TObjectPtr` (the game mode's `GetDifficulty` is const
    and reads a plain member, but this is the first const
    game-mode method that calls through a `TObjectPtr`
    member).

## 6. What is NOT yet in C++

- The UMG collectibles widget layout itself (`WBP_Journal` —
  `menus.py`'s journal-viewer checklist) — a designer / laptop
  step. The hook is here: the open flag, the filtered lists,
  the single-row getter, the per-type counts, the lock /
  availability state, the erased list, and all four events
  (plus the found event, which now actually fires).
- The Timeline Sight hold that reveals an Echo — BUILT in code
  sprint 41 (`Docs/cpp-sight-reveal-hook.md`):
  `UEchoTimelineSightEffect` owns the 3 s hold on the focused
  Echo (lockpick-shaped cancellation: released / unfocused /
  moved / mantle / unavailable) and calls `AwardCollectible`
  on completion; the HUD gets the hold-progress hook
  (0–1). The award path still enforces the state half
  (`find_echo`'s rule); the hold is the sight system's
  enforcement of the visibility half.
- The C++ conversation session — BUILT in code sprint 39
  (`Docs/cpp-conversation-session.md`): `UEchoConversationSession`
  (owned by the game mode, created in `BeginPlay` right after the
  award path) opens a conversation by id, walks its lines one at a
  time through the HUD's subtitle path, and finishes through the
  award path (`AwardCollectible`), which records `talked_<id>` and
  fires the journal's found announcement.
- The three orphan beat flags have no journal entries
  (`echo_chicago_photo` / `echo_medici_coin` /
  `echo_archimedes_mirror`). Whether the photograph, the
  coin, and the mirror should BECOME journal Echoes — with
  names, text, maps, centres, and visible states, and with
  the flag strings reconciled against the `find_echo`
  `echo_<id>` rule — is a content decision for Hunter, not
  a C++ one. This sprint deliberately adds no entries: the
  generator pins the orphans so the decision cannot drift
  in silently.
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
