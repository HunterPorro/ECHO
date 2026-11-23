# ECHO C++ — the conversation session (ECHO-CODE-39)

Code sprint 39, Nov 22, 2026. The first C++ conversation
session — the collection path (code sprint 38) named it as
still not in C++: awarding a conversation IS its finish step
(`UEchoCollectibleAward`, through the game mode), but the
lines themselves were still walked by level code / Blueprint
— there was no C++ `ConversationSession` that opens a
conversation, plays its lines in order, and calls the award
on the last one. This sprint builds the session: start a
conversation by id, walk its lines one at a time (speaker +
text per line, shown through the HUD's subtitle path — the
dialogue-response shape), advance on input, finish (which
awards the conversation collectible through the award path),
cancel, and expiry (the `conversations_for` rule, exactly).

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 123 total commits (121 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 71 headers / 71
sources. No gameplay counts changed (a session + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers,
97 quests (57 hub + 40 historic), 634 quest beats, 287 quest
objectives, 72 encounters, 14 weapons, 98 patrols, 29
cinematics, 16 set pieces, 54 anchors, 258 dialogue beats, 273
collectibles (87 Echoes / 10 Ledger / 88 journals / 6 field
notes / 82 conversations), 82 conversations / 246 lines (3
lines each), 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoConversationSession.h` + `Private/EchoConversationSession.cpp` | `UEchoConversationSession`: the session — `StartConversation` / `AdvanceConversation` / `FinishConversation` / `CancelConversation`, the line getters, `GetAvailableConversations`, `IsConversationAvailable`, `IsConversationExpired`, the four delegates |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | The game mode owns the session (created in `BeginPlay` right after the award path), gains `GetConversationSession()` / `StartConversation()` / `AdvanceConversation()` / `FinishConversation()` / `CancelConversation()` |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | The session hook: `GetConversationSession()`, `IsConversationOpen()`, the current-conversation / current-line getters, `GetAvailableConversations()`, `IsConversationAvailable()`, `IsConversationExpired()`, and four `BlueprintImplementableEvent`s (`OnConversationStarted` / `OnConversationLine` / `OnConversationFinished` / `OnConversationCancelled`); the HUD binds the session's four delegates in `BindWorldActors` |
| `Source/ECHO/Public/EchoCollectibleAward.h` | Stale comment fixed: the award path now names `UEchoConversationSession` as the conversation walker instead of saying no C++ session exists |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_conversation_session_classes()` section + the test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-39 marked done |

No hand transcription, and no second generated table: the
conversation lines already live in the generated collectibles
table (`FEchoCollectiblesData`, from
`Kit/tools/gen_collectibles_data.py` — the Conversation rows:
id, companion, map, states, expiry, prompt, and the (speaker,
text) lines in order). The session reads that table through
`FindCollectible` and requires `Type == Conversation`, so the
lines can never drift from the journal rows — a second 82-row
copy would be a second source of truth. The validator parses
the generated table back and checks every conversation row
field-for-field against the Python directors (see §4).

## 2. The Python rules mirrored, exactly

### 2.1 The table (already generated)

`collectibles.py CONVERSATIONS` — 82 entries, merged at import
time from the base list (12), `hub_life.py`
`HUB_CONVERSATIONS` (12), `DEEPEN4_CONVERSATIONS` (6),
`DETAIL4_CONVERSATIONS` (8), `HUB2`–`HUB6_CONVERSATIONS` (4
each, 20), and `JOSH2`–`JOSH5_CONVERSATIONS` (6 each, 24) —
plus the `hub_life.py HubConversationSession` class, which is
a verbatim duplicate of `ConversationSession` for the hub
list (same `next_line` / `done` / `finish`); the merged table
covers both, so one C++ session covers both. Per entry the
table stores (the tuple shape is `(cid, companion, map,
centre, states, expires, prompt, lines)`):

- **Id** — e.g. `dylan_bodega`, `hl_conv_dylan_seam`.
  Unique across all 82 (the validator asserts it).
- **Companion** — Dylan 26 / Charlie 22 / Ava 20 / FAR leader
  14. The spec's `Companion` is the same value.
- **States** — the states the conversation can be started
  in (`VisibleStates` on the spec).
- **Expires** — the state it expires after
  (`ExpiresState` on the spec). No conversation is available
  after its expiry (the generator asserts it, the validator
  re-checks it).
- **Prompt** — the spec stores it inside `Title` as
  `"<companion> — <prompt>"` (`menus.py journal_pages`
  builds it); the session passes the title whole as the
  display title, it never splits it back apart.
- **Lines** — exactly 3 per conversation, 246 total, each a
  (speaker, text) pair. Speakers are Dylan, Charlie, Ava,
  FAR leader, or Josh. The spec's `Lines` carry them in
  order; the spec's `Text` is the same lines joined with
  `" / "` (the journal's display string, not the walk).

The session reads the spec's `FoundFlag` (`talked_<id>`) only
through the award path and the journal — it never re-derives
it, and it never re-implements a flag rule.

### 2.2 The session (`open_conversation` + `ConversationSession`)

`UEchoConversationSession::StartConversation` mirrors
`collectibles.py open_conversation` (unknown id → None) plus
the `conversations_for` gate:

- Unknown id: false (an error log — the Python returns None,
  the C++ session has no None to return, so it says so).
- Not a conversation: false (an Echo id, a Ledger state, a
  journal id — `FindCollectible` finds it, but the type is
  wrong; the Python `open_conversation` only searches the
  conversation list, so a non-conversation id is unknown
  there too).
- A session already open is cancelled first (no award), like
  a dialogue session already open is cancelled first.
- No save loaded: false (see §2.5 — the deliberate difference
  from the dialogue director).
- The gate itself is the journal's `IsCollectibleAvailableNow`
  (one rule, one place): the current state is in the entry's
  states, the entry is not yet talked, and the current state
  has not passed the expiry (`conversations_for`: `TL.ORDER.
  index(state) <= TL.ORDER.index(expires)`). The log names
  the refusal reason in the `conversations_for` order —
  already talked, wrong state, expired — so a refused start
  says why instead of failing silently.
- Opening shows no line: the widget calls
  `AdvanceConversation` to show the first one, mirroring the
  Python caller (`open_conversation` returns the session;
  `next_line()` plays the lines).

`AdvanceConversation` mirrors `next_line`: it shows the line
at `CurrentLineIndex + 1` (the index advances past the line it
returns) and broadcasts it as `OnConversationLine` (id,
speaker, text, 0-based index, total). Past the last line it
returns false and the session stays open on the last line —
the widget calls `FinishConversation` from there. `done()`
is `HasMoreLines()` inverted: no more lines to show.

`FinishConversation` mirrors `finish`: it awards the
conversation collectible through the game mode's
`AwardCollectible` — the collection path (code sprint 38),
the one writer of collectible `FoundFlags`. The award path
enforces the already-found refusal and the availability
gate, records the `talked_<id>` flag FIRST, and calls the
journal's `NotifyCollectibleFound` SECOND. This class never
touches `Flags` itself (the validator enforces the negative).
It returns the award result: true when the flag was newly
recorded. The session still closes on a refused award — the
lines were walked — and reports `bAwarded = false`, so the
conversation can be started again. The award is the finish
step, not the line count: finishing after any number of
lines walked (including none — the widget's skip path) still
awards, exactly like the Python `finish()` records
unconditionally.

`CancelConversation` has no Python equivalent — the Python
session is just dropped. It mirrors the dialogue director's
`CancelSession`: input is restored, no line is shown, no
award is made, no beat is reported.

### 2.3 Expiry (`IsConversationExpired`)

The `conversations_for` expiry half on its own: true when the
save's current timeline state has moved past the spec's
`ExpiresState` — an integer comparison on the ladder-ordered
`ETimelineState` (`S0, S1, S1a, S1b, S2, S2a, S3, S3a, S4,
S5`), the journal's shape (`StateFromString` on the stored
expiry name). False for an unknown id, a non-conversation id,
while unbound, with no save loaded, or when the conversation
carries no expiry (every conversation today carries one —
the generator asserts it). The start gate already enforces
the expiry through the journal; this getter is for the
widget's "gone" state, so it can show an expired conversation
as expired instead of merely absent.

`GetAvailableConversations` mirrors `conversations_for`
whole: every Conversation row whose state matches, that is
not yet talked, and whose state has not passed its expiry —
in generated table order, which IS `CONVERSATIONS` order
(the generator appends the conversations in list order).
The widget's companion list reads this. On the sample save
(§4) S3 offers exactly the conversations whose states include
S3 and whose expiry is S3 or later, not yet talked; S1 offers
exactly `[dylan_bodega, hl_conv_dylan_seam,
hl_conv_ava_bodega, d4_deli_sign, hb2_conv_dylan_ferry]`
(the `echo_validate.py` pin, re-checked here).

### 2.4 Subtitles + input

**Subtitles.** The HUD shows conversation lines through the
existing subtitle path — the dialogue-response shape, not
the cinematic-subtitle shape. The cinematic director
broadcasts a subtitle BEAT and the widget looks the caption
up in `accessibility.NARRATION` by beat id; a conversation
line has no `NARRATION` entry, so the session sends the text
with the event: `OnConversationLine` (id, speaker, text,
index, total), forwarded by the HUD as its own
`OnConversationLine` event. The widget shows the speaker +
text as the conversation subtitle. The HUD also keeps the
last line it saw (`LastConversationSpeaker` /
`LastConversationLineText`), so the final line stays readable
after the session closes — the session clears its own line on
finish, the same reason the dialogue getters keep
`LastDialogueResponse`.

**Input.** While a session is open, movement and look input
are ignored (`SetIgnoreMoveInput(true)` /
`SetIgnoreLookInput(true)` on the player controller,
restored on finish / cancel) — the same pattern as the
dialogue director. Line advance comes through the HUD
delegates: the widget reads the current line off the HUD and
calls `AdvanceConversation` on the session (via the HUD's
`GetConversationSession`). The advance key lives in the
widget, not here — the widget owns the look, this class owns
the data and the session. The dialogue director's caveat
applies here too: `SetIgnoreMoveInput` / `SetIgnoreLookInput`
ignore movement and look only. Other action bindings
(Interact, Attack, Pause) still fire while a session is open
— level design should open conversations away from
interactables.

### 2.5 Three deliberate differences from the Python directors

1. **No save, no session.** The dialogue director opens with
   no save loaded (trust 0 — the low-trust list). This session
   refuses to open with no save loaded: the conversation gate
   IS the save's state (current state + talked flag), and
   there is no sensible "trust 0" fallback for it — opening
   with no save would play lines that could never be awarded.
   With the template game mode, `StartConversation` logs and
   returns false.
2. **The finish re-checks the gate.** The Python `finish()`
   records the flag unconditionally, with no availability
   check — the check lives in `conversations_for`, at open
   time. Here the finish awards THROUGH the award path, which
   re-checks the gate — so a finish can be refused where the
   Python finish could not be. The gate cannot close
   mid-session (the session is modal — no ripple can fire
   while it is open), so the refusal is belt-and-braces, not a
   behaviour change.
3. **Cancel exists.** The Python session has no cancel; the
   C++ session gains `CancelConversation` (mirroring the
   dialogue director's `CancelSession`), because the C++
   session borrows input and must give it back.

One more structural difference, stated plainly: the session
is a `UObject` owned by the game mode, so there is no
`EndPlay` to restore input in (a `UObject` has none) — input
is restored on finish / cancel, and a level torn down
mid-session takes the player controller with it, so there is
nobody left to restore input for.

### 2.6 What finishing does NOT do

A conversation is NOT a campaign beat: there is no beat id
for one, so finishing never calls `OnBeatCompleted`, never
marks `CompletedBeats`, and never triggers an autosave. The
award (the `talked_<id>` flag) is the record — the next
checkpoint autosave captures it, like any other flag the save
carries. The dialogue director DOES report its beat; this
session does not, because a conversation has no beat to
report. There is also no VO line and no ducking: `audio.py`
has no VO lines and no `MIX_DUCKING` context for
conversations (the VO ids live in the dialogue table,
`"<beat>.<index>"`, and the ducks are
`dialogue_choice_open` / `dialogue_line_playing`) — so no
`PlayVoLine` call is made here and no duck is applied. The
lines play as subtitles only. If VO is ever recorded for
walk-and-talks, the line id and the duck belong in `audio.py`
first, then here.

## 3. Wiring

| Piece | Call |
|---|---|
| Game mode | Creates the session in `BeginPlay` (`NewObject<UEchoConversationSession>(this, TEXT("ConversationSession"))`, then `Initialize(this)`), right AFTER the award path — the finish awards through it, so the award path must exist first (the session reads it lazily through the game mode, so the order is belt-and-braces, not load-bearing). The session lives ON the game mode (not as a separate placed actor, and not on a director — there is no conversation director), because it reads everything through the game mode (the save, the journal, the award path) and there is exactly one game mode per level. A conversation is data-driven (any of the 82 ids, on any map), so there is nothing per-level to place |
| Game mode | `GetConversationSession()` — returns the owned member directly. No `TActorIterator` finder, the owner returns its own member. Null before `BeginPlay` creates it |
| Game mode | `StartConversation(FName)` / `AdvanceConversation()` / `FinishConversation()` / `CancelConversation()` — thin forwards to the session, false / no-op when no session exists yet (before `BeginPlay`). Level code starts a conversation through these |
| HUD | Binds the session's four delegates in `BindWorldActors` (re-tried in `Tick` while unbound, like every other binding — the session is a `UObject` on the game mode, not a placed actor, so there is no iterator scan; the HUD reads it off the cached game mode, the same shape as the collectibles journal binding). `GetConversationSession()` / `IsConversationOpen()` / the current-conversation and current-line getters / `GetAvailableConversations()` / `IsConversationAvailable()` / `IsConversationExpired()` (thin forwards, empty / false / -1 when no session is bound) + `OnConversationStarted` / `OnConversationLine` / `OnConversationFinished` / `OnConversationCancelled` |
| Widget | The conversation widget (a designer step — no layout exists yet) reads the current line off the HUD getters, advances with `AdvanceConversation`, finishes with `FinishConversation`, and shows the speaker + text on `OnConversationLine`. The found notice is the journal's `OnCollectibleFound`, already forwarded by the HUD (sprint 37) — the finish fires it through the award path before `OnConversationFinished` |
| Save | The session writes nothing directly: the finish awards through the award path, which is the only writer of collectible `FoundFlags`. The session reads `Flags` (the talked flag, for the refusal reason), `TimelineState` (state + expiry), and the generated table (the spec) |

No new `OnBeatCompleted` forward: the session never advances
beat state. A conversation finished anywhere is picked up the
next time the journal rows are built — and the HUD fires
nothing extra on it, because the found event already flows
through the journal's `OnCollectibleFound` (sprint 37) and the
HUD already forwards it and fires
`OnCollectiblesJournalChanged` on it.

## 4. Validation

`cpp_validate.py` gains `validate_conversation_session_classes()`,
hooked into `main()` after
`validate_collection_path_classes()` and before
`validate_banned_patterns()`. It checks:

- The files, the class / struct / enum / delegate declarations,
  and the game-mode / HUD additions.
- The generated table, parsed back field-for-field against the
  Python directors: all 82 conversation ids in
  `CONVERSATIONS` order, every companion (Dylan 26 / Charlie
  22 / Ava 20 / FAR leader 14), every states list, every
  expiry (no conversation available after its expiry), every
  prompt (the title's `"<companion> — <prompt>"` form), and
  every line in order (246 lines, 3 per conversation, speaker
  + text) — decoded from the `\u2014` escapes first. The
  session reads this table; this check is the drift guard (a
  hand edit to the generated file fails here, and a Python
  change without a regeneration fails here too).
- The session behaviour by source inspection: the start gate
  (the `FindCollectible` lookup, the `Type != Conversation`
  refusal, the no-save refusal, the
  `IsCollectibleAvailableNow` gate with the talked / state /
  expiry refusal reasons, the cancel-first when open), the
  line walk (`CurrentLineIndex + 1`, the `IsValidIndex` guard,
  the `OnConversationLine` broadcast with speaker + text +
  index + total), the finish (the award through the game
  mode's `AwardCollectible`, the `bAwarded` return, the
  close + `OnConversationFinished` broadcast), the cancel
  (input restore, no award), the input take/restore
  (`SetIgnoreMoveInput` / `SetIgnoreLookInput` true on start,
  false on finish / cancel), the expiry getter (the
  `StateFromString` comparison on the enum values), the
  available list (the `GetCollectibleOrder` walk, the
  Conversation type filter, the journal gate), and the
  negatives (no `Flags.Add` in the session — the award path
  is the only writer; no `OnBeatCompleted` in the session —
  a conversation is not a beat).
- **Test hook 1 — the session's available list matches the
  Python directors for a sample save.** The sample save is
  the sprint-37 one (S3, chapter 13b, the same flags,
  completed beats = `J9B.1a`). The expected list is derived
  with the Python rule (`conversations_for`: state matches,
  not yet talked, state not past expiry): at S3 the
  available conversations are the ones whose states include
  S3 and whose expiry is S3 or later, not yet talked; `dylan_sewers` is available, `dylan_bodega` is not
  (already talked), `hub3_talk_painter` is not (S0-only), and
  at S1 the list is exactly `[dylan_bodega,
  hl_conv_dylan_seam, hl_conv_ava_bodega, d4_deli_sign,
  hb2_conv_dylan_ferry]` (the `echo_validate.py` pin). The
  C++ side is checked by source inspection (the
  `GetCollectibleOrder` walk + the journal gate).
- **Test hook 2 — a session walks its lines and its finish
  awards.** Simulated through the Python directors:
  `open_conversation("dylan_bodega")` plays exactly 3 lines
  (first speaker Dylan), `done()` is true after the third,
  `next_line()` returns None after that, `finish(gs)`
  records `talked_dylan_bodega`, and the conversation leaves
  `conversations_for` afterwards; `open_conversation(
  "no_such_talk")` is None. The C++ side is checked by
  source inspection (the `IsValidIndex` walk, the finish's
  `AwardCollectible` call, and the award path's own test
  hook — sprint 38 — which already proves finishing
  `dylan_sewers` awards on the sample save and finishing
  `dylan_bodega` again is refused).
- The doc pins (82, 246, `ECHO-CODE-39`, the method names,
  `dylan_bodega`, `talked_dylan_bodega`, `dylan_sewers`,
  `hl_conv_dylan_seam`, `StartConversation`,
  `AdvanceConversation`, `FinishConversation`,
  `CancelConversation`, `GetConversationSession`,
  `IsConversationExpired`, `GetAvailableConversations`,
  `OnConversationLine`, `OnConversationFinished`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-39)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes beats through the
Python directors, and no C++ session state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 120 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-39 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the session: play with the `ECHO` game mode, load
   a save at S3 / ch. 13b with the sample flags from §4.
   `GetConversationSession()` on the game mode must return the
   session (not null — the game mode's `BeginPlay` created it
   after the award path); `GetAvailableConversations()` must
   include `dylan_sewers` and exclude `dylan_bodega`
   (already talked) and `hub3_talk_painter` (S0-only);
   `IsConversationExpired("dylan_bodega")` must read true at
   S3 (it expires after S1a) and `IsConversationExpired(
   "dylan_sewers")` false. Call `StartConversation(
   "dylan_sewers")` — `OnConversationStarted` must fire with
   companion Dylan, movement must be ignored while it is
   open, and `GetTotalLines()` must read 3. Call
   `AdvanceConversation()` three times — each must show the
   next line in order through `OnConversationLine` (speaker +
   text + index 0/1/2 of 3); a fourth call must return false
   with the session still open. Call `FinishConversation()` —
   it must return true, the `talked_dylan_sewers` flag must be
   on the save, `OnCollectibleFound` must have fired once for
   it, `OnConversationFinished` must fire with `bAwarded`
   true, and movement must be restored. Call
   `StartConversation("dylan_bodega")` — it must return false
   (already talked). Call `StartConversation("echo_far_band")`
   — it must return false (not a conversation). Start a
   conversation, then call `CancelConversation()` — no flag
   must be recorded, `OnConversationCancelled` must fire, and
   movement must be restored. The save must be unchanged by
   every session call except the one `FoundFlag` the finish
   awards through the award path.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoConversationSession.h` — `UPROPERTY()
   TObjectPtr<AEchoGameMode> GameMode` with only a forward
   declaration of `AEchoGameMode`.** The journal header does
   this for the same type (sprint 37 #3, still open) and the
   award header does it too (sprint 38 #3, still open) —
   confirm UHT accepts the forward-declared game mode type
   in a `UPROPERTY` on a third class.
2. **`EchoConversationSession.h` — `FEchoCollectibleSpec
   CurrentSpec` as a plain member (not a `UPROPERTY`).**
   A `USTRUCT` with nested `TArray` members held as a plain
   C++ member on a `UObject` — the dialogue director does
   the same with `FEchoDialogueSpec` (sprint 23, still open
   in the consolidated list) — confirm the struct copy
   (`CurrentSpec = *Spec`) and the `CurrentSpec =
   FEchoCollectibleSpec()` reset compile, and that the
   garbage collector does not need the member tracked (it
   holds no `UObject` pointers).
3. **`EchoConversationSession.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_FiveParams` with an `FString` + two `int32`
   parameters (`FOnConversationLine`).** Dynamic delegates
   with `FString` params are standard, but confirm UHT
   accepts the five-param form here (the module's other
   delegates are one-to-four params — this is the first
   five-param delegate in the module).
4. **`EchoConversationSession.h` — the inline getters
   `GetCurrentConversationId()` / `GetCurrentCompanion()` /
   `GetCurrentPrompt()` reading `CurrentSpec` members in a
   ternary.** Inline bodies in the header reading a struct
   member through the ternary — the dialogue director's
   inline getters do the same shape (sprint 23) — confirm
   the `FName` / `FString` returns compile in an inline body
   with the full `FEchoCollectibleSpec` type visible (the
   header includes `EchoCollectiblesData.h`).
5. **`EchoConversationSession.h` — `GetCurrentLineSpeaker()` /
   `GetCurrentLineText()` inline: `CurrentLine.Speaker` read
   through a ternary with a `CurrentLineIndex >= 0` guard.**
   The same inline-ternary shape as #4, on a second struct
   member — confirm the member read on the `CurrentLine`
   struct compiles in the header.
6. **`EchoConversationSession.cpp` — `CurrentSpec =
   FEchoCollectibleSpec()` in `FinishConversation` /
   `CancelConversation`.** A default-constructed `USTRUCT`
   assigned over a spec that holds `TArray` members —
   confirm the assignment frees the old arrays cleanly (the
   dialogue director's `CurrentSpec =
   FEchoDialogueSpec()` reset does the same shape, sprint 23
   #9-adjacent, still open).
7. **`EchoConversationSession.cpp` — `GameMode->GetWorld()`**
   on the `TObjectPtr<AEchoGameMode>` member. A `UObject`
   calling `GetWorld()` on its game-mode outer — confirm the
   call resolves through the `TObjectPtr` (the award path
   never calls `GetWorld`; the dialogue director calls it on
   itself as an actor, so this is the first `GetWorld`
   through a game-mode pointer in the module).
8. **`EchoConversationSession.cpp` — `GameMode->
   AwardCollectible(FinishedId)` in `FinishConversation`.**
   A `UObject` calling a `UFUNCTION` on the game mode
   through its `TObjectPtr` member — the award path calls
   `GameMode->GetCollectiblesJournal()` the same way (sprint
   38), so the shape is in-module, but confirm the `bool`
   return propagates.
9. **`EchoConversationSession.cpp` — `GameMode->
   GetCollectiblesJournal()` in `StartConversation` /
   `GetAvailableConversations` / `IsConversationAvailable`.**
   The journal getter is a non-const `UFUNCTION` on the game
   mode, called here from a non-const session method — the
   award path does the same (sprint 38 #5-adjacent) — confirm
   no const mismatch (the session's `GetAvailableConversations`
   / `IsConversationAvailable` are `BlueprintPure` const
   methods calling a non-const getter through the non-const
   `TObjectPtr` member, the HUD's const-getter shape).
10. **`EchoHUD.h` — `UPROPERTY() TObjectPtr<
    UEchoConversationSession> CachedConversationSession`
    with only a forward declaration of
    `UEchoConversationSession`.** The HUD header already does
    this for its cached directors (the proven in-module
    pattern) — confirm UHT accepts the forward-declared
    session type in a `UPROPERTY` on the HUD.
11. **`EchoHUD.cpp` — `GetConversationSession()` called
    inside `BindWorldActors` (a non-const method) while the
    HUD getter itself is const.** The collectibles-journal
    binding does the same shape (sprint 37 #11, still open)
    — confirm the const HUD getter calling the non-const
    game-mode getter through the non-const `CachedGameMode`
    pointer compiles here too.
12. **`EchoGameMode.cpp` — `NewObject<
    UEchoConversationSession>(this,
    TEXT("ConversationSession"))` in `BeginPlay`, right after
    the award-path creation.** `NewObject` with an explicit
    `FName` — the journal and award creations directly above
    it do the same shape (sprint 37 #10 / sprint 38 #10, still
    open); confirm three back-to-back `NewObject` calls with
    distinct names compile and the third object's
    `Initialize(this)` sees the award path already created.

## 6. What is NOT yet in C++

- The UMG conversation widget layout itself — a designer /
  laptop step. The hook is here: the open flag, the current
  conversation / companion / prompt, the current line
  (speaker + text + index + total), the available list, the
  availability / expiry getters, and all four events (plus
  the found event, which already fires through the award
  path). No widget exists yet to call `AdvanceConversation`.
- The Erased-log write on a ripple for conversations
  (`hub_life.py hub_erased_on_ripple` — available in the
  state left, not in the state landed in, not yet talked):
  BUILT in code sprint 40 (ECHO-CODE-40) — the time-travel
  manager writes the killed hub conversations into
  `ErasedLog` alongside the erased quests (the same
  `FEchoErasedEntry` shape), and the session refuses an
  erased conversation as erased (`IsConversationErased`),
  with the ripple named. See `Docs/cpp-ripple-erasure.md`.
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
