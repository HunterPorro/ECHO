# ECHO C++ — the epilogue director (ECHO-CODE-35)

The epilogue director is the C++ owner of the epilogue walk: chapter
"E", S5, on L_Josh_Riverside — JE.4–JE.9, the walk through restored
Lakemont after JE.3. It is the last chapter family to get a C++
director: the hub director (sprint 30) owns ch. E up to JE.3, the
campaign director (sprint 31) carries all 11 ch. E beats in its
order table, but nothing walked the last six beats. Now every beat
of the 214-beat campaign has a C++ director that walks it.

Status: written and validator-checked, **NOT compiled** — no Unreal toolchain on this VM, so no C++ in this module has ever been
compiled anywhere. First compile happens on Hunter's laptop (see
§5). After this sprint the module is 63 headers / 63 sources, 116
local commits (115 + this sprint).

The epilogue director walks the walk beat by beat, records the JE.8
choice (tone-only — it sets no flag), exposes the face-variant and
library lines the walk reads off the save, consults the hub
director for the earned ending lenses (never re-deriving them),
exposes the final ripple as unresolved-but-named, and detects walk
completion from `CompletedBeats` only. It writes nothing to the save
except the beat marks the game mode makes on the report: the walk
READS the save, it never changes the ending — and JE.9, the walk's
last beat, is the campaign's last beat, so the campaign completes
through the campaign director, never through a second event here
(see §2.7).

## 1. Files

| File | What it is |
| --- | --- |
| `Source/ECHO/Public/EchoEpilogueData.h` / `Source/ECHO/Private/EchoEpilogueData.cpp` | Generated data: 6 beats, 6 triggers, 2 dialogue options, 2 face variants, 40 library lines, 6 anchor lines, 40 historic-save flags. Regenerate with `Kit/tools/gen_epilogue_data.py` — never hand-edit. |
| `Source/ECHO/Public/EchoEpilogueDirector.h` / `Source/ECHO/Private/EchoEpilogueDirector.cpp` | `AEchoEpilogueDirector`: the walk, the JE.8 choice, the variants, the ending consult, the final ripple, completion detection. |
| `Kit/tools/gen_epilogue_data.py` | The generator. Reads `epilogue`, `dialogue`, `time_travel`, `game_state`, `josh_beats` after `deepen`/`deepen3`/`deepen4.register()`, and `campaign_walk` for the last-beat pin. Asserts every pin in §2 before writing. |
| `Source/ECHO/Public/EchoGameMode.h` / `Source/ECHO/Private/EchoGameMode.cpp` | `StartEpilogue` / `GetEpilogueDirector` (TActorIterator finder), and the eighth forward in `OnBeatCompleted` — between the intro forward and the campaign forward, before the autosave. |
| `Source/ECHO/Public/EchoHUD.h` / `Source/ECHO/Private/EchoHUD.cpp` | Epilogue-progress getters (`GetEpilogueProgressChapterName` / `GetEpilogueProgressBeatText` / `GetEpilogueProgressStageText` / counts / primary lens + title + summary), four `BlueprintImplementableEvent`s, `HandleEpilogue*` handlers, binding in `BindWorldActors`. |

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`Kit/tools/gen_epilogue_data.py` (same pattern as
`gen_intro_data.py`) reads the live Python tables and asserts,
before writing a line:

- 6 beats, JE.4–JE.9 in order, chapter E, all on
  L_Josh_Riverside; entry state S5 (ch. E's `CHAPTER_MAP` entry
  state is S5 either way, and the walk's map is the beat map).
- 6 triggers, each resolving and naming its own beat, kind
  `"objective"` (JE.4–JE.7, JE.9) or `"dialogue"` (JE.8) —
  matching the beat's mechanic.
- Mechanics exactly `objective ×4, dialogue, objective` — JE.8
  is the walk's only dialogue beat.
- Checkpoints inside `MAP_BOUNDS[L_Josh_Riverside]`
  (-3000..3000, -3000..3000, 0..900).
- Every `reads_flags` entry is produced by an earlier beat: the
  historic-save flags are `MICRO_RIPPLES` receipt flags, and
  `squad_knows_josh` is a dialogue choice effect.
- JE.8 dialogue: 2 options (`say_hello` / `keep_walking`),
  normalising through `dialogue.normalize_choices` in
  `tag_text_response` format, and NO `CHOICE_EFFECTS` entry for
  JE.8 anywhere — it is tone-only.
- Face variants: exactly `squad_knows_josh` and `default`.
- Library lines: exactly the 40 historic-save flags, in quest
  order. Anchor lines: exactly the 6 anchor choice flags, in
  anchor order.
- The selectors agree with the tables on a synthetic save
  (`face_variant` default / known-face, `library_lines` for two
  saved figures in order, `anchor_lines` for one anchor flag).
- The walk itself: out-of-order triggers refused, all six beats
  advance in order, the walk finishes and records its beats —
  and JE.9 is `CAMPAIGN_BEATS[-1]` with the last six campaign
  beats exactly the walk.

The walk:

| Beat | Name | Trigger | Mechanic | Reads |
| --- | --- | --- | --- | --- |
| JE.4 | The Bodega, Restored | TRG_EP_Bodega | objective | — |
| JE.5 | The Library Remembers | TRG_EP_Library | objective | all 40 historic-save flags |
| JE.6 | The Wall Comes Down | TRG_EP_Wall | objective | — |
| JE.7 | The Memorial | TRG_EP_Memorial | objective | — |
| JE.8 | The Known Face | TRG_EP_Face | dialogue | squad_knows_josh |
| JE.9 | The Unveiling, Again | TRG_EP_Gala | objective | — |

Ch. E in the campaign table is 11 beats: JE.1–JE.3 (hub) plus
JE.4–JE.9 (this walk). The hub director's ch. E table ends at
JE.3; this director's table starts at JE.4. The two walks share
the chapter id "E" and nothing else.

### 2.2 The walk is the beat chain, in order

`EnterEpilogue` / `AdvanceBeat` / `NotifyBeatCompleted` follow the
intro director's shape exactly (same
`AdvanceBeatInternal(BeatId, bReportBeat)` funnel):

- **The gate** (`epilogue_runtime._start_walk`): the save must be
  at chapter E with JE.3 complete — the gala finale, which ends on
  black. The walk never sets `Save->CurrentChapter` — the save is
  already E — and never moves the timeline state (the walk is S5,
  the state JE.3 already left the world in). Python gates on
  chapter + JE.3 only, and so does this director: there is no
  live-state check, because the entry state here is era data, not
  a gate.
- **The current beat** is the first beat of the chain not in
  `CompletedBeats` (`epilogue.py EpilogueWalk.current`).
  `AdvanceBeat` refuses a beat that is not the current beat, a
  beat from another chain, and an already-complete beat;
  `NotifyBeatCompleted` ignores a beat the save does not mark
  complete (a stale forward) and a beat from no epilogue chain,
  silently. Out-of-order completion is refused — the walk is a
  walk, not a checklist.
- **Finish** does NOT set the chapter or load a map — same
  finish-and-shift-apart split as the hub / intro directors.
  `FinishWalk` clears the walk and broadcasts progress; the
  campaign completes through the campaign director (see §2.7).
- **Resume**: `BeginPlay` resumes the walk when its gate is met
  (chapter E, JE.3 complete) and at least one beat is complete
  and at least one is still open. A fresh save resumes nothing;
  level code calls `EnterEpilogue`. A completed walk resumes
  nothing — it is finished.
- **No quest on entry**: no quest chain holds an epilogue beat,
  so the director never accepts a quest here.

### 2.3 The choice — tone-only, recorded, never flagged

`RecordEpilogueChoice(BeatId, Tag)` mirrors `epilogue.py`
`DIALOGUE["JE.8"]` (2 options):

- The beat must be the current beat and JE.8, and the tag must be
  one of its two options (`say_hello` / `keep_walking`). Every
  other beat refuses here — level code completes it with
  `AdvanceBeat`.
- **JE.8 sets NO flag.** There is no `CHOICE_EFFECTS` entry for
  it anywhere: the variant is in the line the director prints
  (the face variant, §2.4), not in a flag. `OnEpilogueChoiceMade`
  fires with Flag `NAME_None` and the follow-up is the option's
  response line, and the choice completes the beat (record →
  report → broadcast → finish check, exactly once).
- **The dialogue director owns the session** (timing, VO, the
  save record via `RecordDialoguePick`). This is the path for
  level code driving the choice WITHOUT the dialogue director; a
  JE.8 session played through the dialogue director already
  recorded the pick and reported the beat, and this director
  picks it up through `NotifyBeatCompleted` instead. This path
  records nothing on the save except completing the beat.

### 2.4 The variants — what the present remembers, read-only

All three variant getters read the save and return lines; none of
them writes anything:

- **Face variant** (`epilogue.py face_variant`): the JE.8
  stranger line for this save — the `squad_knows_josh` line when
  the Squad saw Josh intervene in a historic quest, the default
  line when they never did. The director prints it; it never
  branches on it.
- **Library lines** (`epilogue.py library_lines`): the JE.5 lines
  for the figures this save actually saved, in quest order. A
  figure Josh did not save has no line — the shelf is empty where
  their artefact would have been.
- **Anchor lines** (`epilogue.py anchor_lines`): the JE.5 lines
  for the anchor choices this save actually made, in anchor
  order. Memories, not ripples: no flag here moves a timeline
  state.
- **Historic-saved count**: the count of the 40
  `HISTORIC_SAVE_FLAGS` on the save — the same count the hub
  director uses for the `remembered` lens (which needs 3).

### 2.5 Beat effects — there are none

The walk has no `BEAT_EFFECTS` table. No epilogue beat sets a
flag, adds headache, touches a fixed point, or plays a ripple —
the walk READS the save, it never changes the ending. The
director writes nothing to the save except the beat marks the
game mode makes on the report (which is the game mode's write,
not this director's). The validator enforces the negatives by
source inspection: no `Flags.Add`, no `AddHeadache`, no
`TouchFixedPoint`, no `JumpToAnchor`, no `StartQuest`, no
`QuestsDone`.

### 2.6 Ending selection — the hub director's derivation, reused

`GetEarnedEndingLenses` / `GetPrimaryEndingLens` /
`GetEndingLensTitle` / `GetEndingLensSummary` /
`GetEndingSummary` consult the placed hub director — exactly the
way the campaign director does (sprint 31). `GetEndingSummary`
joins the earned lenses' summaries with `" / "`, in
`ENDING_LENSES` order, mirroring `epilogue.py ending_for`'s
summary. The lens table itself lives in the hub data
(`EchoHubData`); it is NOT duplicated here. **The open
ending-lens gating question is NOT decided here**: this mirrors
the current live rule exactly as the Python directors implement
it, and decides nothing.

### 2.7 The final ripple — named, unresolved, never played

J19.4 (`handoff_miami_to_epilogue`) is the final ripple and it is
UNRESOLVED (design doc Q1). This director never plays it: no
ripple, no +25 headache, no teleport. It exposes the beat
(`GetFinalRippleBeatId` → J19.4), the flag
(`GetFinalRippleFlag` → `final_ripple_unresolved`), and that it
is unresolved (`IsFinalRippleResolved` → false), so level code
never has to guess where the ripple lives. When Hunter decides
Q1, `IsFinalRippleResolved` is the getter that changes; the walk
never plays the ripple either way.

### 2.8 Completion — detection here, campaign event there

- `IsEpilogueComplete` reads `CompletedBeats` only (the first
  uncompleted beat is -1). A walk whose beats were all completed
  by another director is detected here the next time it is read.
  The walk has no completion flag at all.
- **There is NO `OnEpilogueCompleted` delegate.** JE.9 is the
  campaign's last beat (`CAMPAIGN_BEATS[-1]`), so the game mode's
  forward to the campaign director fires `OnCampaignCompleted`
  with the primary lens (read off the hub director — never
  re-derived) when JE.9 reports. That IS the completion event.
  `FinishWalk` only clears the walk and broadcasts progress.
- **Ordering inside the JE.9 report.** The campaign director's
  forward runs inside the report (the game mode's eighth forward
  is the epilogue's own; the campaign's is after it — see §3), so
  `OnCampaignCompleted` fires before `FinishWalk` runs. That is
  the same shape as every other chapter director (the hub
  director's `OnHubChapterCompleted` for JE.3 fires the same
  way, inside the report, before the hub director's own
  beat-completed broadcast). A listener reading the save on
  `OnCampaignCompleted` sees JE.9 marked; a listener reading
  this director's progress on that event still sees the walk on
  JE.9 until the epilogue broadcast lands immediately after.

### 2.9 The hub / campaign split — the walk ends where the campaign ends

- **Hub director** owns JE.1–JE.3 (ch. E's hub table ends at
  JE.3) and the ending-lens derivation. This director never walks
  a hub beat, and the hub director never walks an epilogue beat.
  The gate between them is JE.3.
- **Campaign director** owns the 214-beat order. This director
  owns the epilogue beats and the ending, and never duplicates
  the campaign order. A beat completed here is picked up by the
  campaign director through `NotifyBeatCompleted` — the game
  mode's forward after this director's own — and advances the
  campaign order without re-reporting the beat.
- **Quest director** owns quest stages, FAR trust, scrip, expiry.
  An epilogue beat is never a quest stage beat.
- **Dialogue director** owns the JE.8 session, timed beats, VO,
  trust-gated sessions and the save record
  (`RecordDialoguePick`). This director records the pick's
  response and completes the beat; it does not run the session.
- **Time-travel manager** owns the shift-beat ripples (GAP-7
  rule) and fixed points — including the final ripple, J19.4,
  which stays unresolved here.

## 3. Wiring

| Call | Where | What it does |
| --- | --- | --- |
| `StartEpilogue()` | `AEchoGameMode` | Finds the placed epilogue director (TActorIterator, same pattern as `StartCampaign`) and enters the walk on it. False when no director is placed or the walk cannot be entered. |
| `GetEpilogueDirector()` | `AEchoGameMode` | The placed epilogue director, or nullptr. Level code and the HUD use this. |
| `OnBeatCompleted` eighth forward | `AEchoGameMode::OnBeatCompleted` | After the intro forward, before the campaign forward: `EpilogueDirector->NotifyBeatCompleted(BeatId)`. `TriggerAutosaveForBeat` stays AFTER all eight forwards (audit-29 ordering). The epilogue forward writes no save state, so its position relative to the autosave cannot stale anything — but the campaign forward after it is the one that fires `OnCampaignCompleted` for JE.9, so the order matters: epilogue first, campaign last. |
| Epilogue-progress getters | `AEchoHUD` | `GetEpilogueDirector()`, `GetEpilogueProgressChapterId()` / `GetEpilogueProgressChapterName()` / `GetEpilogueProgressBeatText()` / `GetEpilogueProgressStageText()` / `GetEpilogueProgressCompletedBeats()` / `GetEpilogueProgressTotalBeats()` / `GetEpiloguePrimaryEndingLens()` / `GetEpilogueEndingLensTitle()` / `GetEpilogueEndingSummary()` — read the director's progress text / objective / counts / primary lens. No widget layout — the layout is a designer step (WBP_HUD). |
| Epilogue events | `AEchoHUD` | `OnEpilogueStarted` / `OnEpilogueBeatCompleted` / `OnEpilogueChoiceMade` / `OnEpilogueProgressChanged`, forwarded from the director's delegates via `HandleEpilogue*` handlers bound in `BindWorldActors` (re-tried in `Tick` while unbound). There is deliberately NO `OnEpilogueCompleted` event: the campaign's `OnCampaignCompleted` (already bound) IS the completion event. |

## 4. Validation

`Content/Python/echo_kit/cpp_validate.py::validate_epilogue_director_classes()`,
hooked into `main()` after
`validate_compile_readiness_audit4_classes()` and before
`validate_banned_patterns()`. It checks:

- The files and the class/delegate declarations; the generator pins
  (6/6/2/2/40/6/40, the three `register()` calls, the walk
  chapter / map / entry state / gate beat / final beat / final
  ripple beat + flag).
- Director behaviour by source inspection: the JE.3 gate, no
  `CurrentChapter` write on entry, the walk rule, the tone-only
  JE.8 choice (`NAME_None` flag, response follow-up), the
  variant / library getters reading the save, the ending consult
  via `FindHubDirector` (no re-derivation — no
  `ComputeEarnedEndingLenses` here), the final ripple exposed
  but never played, the report + `bReportingBeat` guard, the
  finish step with no second completion event (no
  `OnCampaignCompleted.Broadcast` in this director), resume,
  and the negatives — no `Flags.Add`, no `AddHeadache`, no
  `TouchFixedPoint`, no `JumpToAnchor`, no `StartQuest`, no
  `QuestsDone`, no `SetChapter`.
- Wiring: game mode `StartEpilogue` / `GetEpilogueDirector` and
  the `OnBeatCompleted` forward after the intro one and before
  the campaign one, with the autosave after all eight; HUD
  binding, getters and events.
- **Test hook 1** — the generated `.cpp` parsed back (beat
  blocks, dialogue / face-variant / library-line blocks; `\u`
  escapes decoded) and compared field-for-field against the live
  Python tables: every beat id / name / objective / trigger /
  mechanic / map / on-start / on-done / checkpoint /
  reads-flags in order, both JE.8 options (tag / line /
  response), both face variants, all 40 library lines and 6
  anchor lines (flag / line), and the 40 historic-save flags.
- **Test hook 2** — epilogue completion fires the campaign
  completion, simulated in Python: `EpilogueWalk` finishes after
  6 advances and records all six beats, JE.9 is
  `CAMPAIGN_BEATS[-1]` and the campaign's last six beats are
  exactly the walk — plus C++ source inspection (the epilogue
  forward sits before the campaign forward, and the campaign
  director's `NotifyBeatCompleted` fires `OnCampaignCompleted`
  on the last campaign beat).
- Doc pins, and the closed-ticket check (no TODO
  (ECHO-CODE-35) in `Source` or this doc).

Validators run after this sprint (all passing):
`cpp_validate.py`, `echo_validate.py`, `intro_validate.py`,
`campaign_walk.py`, `mock_run.py` (default target).
`python3 -m echo_kit.epilogue` (from `Content/Python/`) also
passes (its own `validate_epilogue`; the module uses relative
imports, so it cannot be run as a bare script path).

## 5. First compile (Hunter's laptop)

No C++ in this module has ever been compiled. On the laptop, with
UE 5.8 and the module open:

1. Compile the module. Fix whatever the compiler reports — start
   with the "Lines to check first" list below, then work through
   the errors in order (the first error is usually the real one;
   the rest are its echo).
2. Place one `AEchoEpilogueDirector` in the ch. E test level (next
   to the hub / campaign directors already there), with a save at
   chapter E and JE.3 complete. PIE, then `StartEpilogue()` from
   the game mode: the HUD epilogue-progress line should read
   "Beat 1 of 6 — The Bodega, Restored" and the chapter name
   "Echo".
3. Walk JE.4–JE.7: `AdvanceBeat` through the triggers. JE.5's
   library lines should list exactly the figures the save saved
   (none on a fresh walk — the shelf is empty). JE.8: open the
   dialogue session (dialogue director), pick `say_hello` — the
   choice fires with no flag set, the response prints, and the
   face-variant line prints the default line unless
   `squad_knows_josh` is on the save.
4. `AdvanceBeat("JE.9")`: the walk finishes AND the campaign
   completes — `OnCampaignCompleted` fires with the primary lens
   (the hub director's derivation; on a flag-free save that is
   `quiet_return`, "The Quiet Return"). The epilogue director
   fires no second completion event.
5. Resume: save mid-walk (e.g. after JE.5), reload, PIE — the
   director resumes the walk at JE.6 without level code calling
   `EnterEpilogue`. A fresh save resumes nothing; a save at
   chapter E without JE.3 refuses `EnterEpilogue` outright.
6. Lenses: on a save with `told_squad_flash` set, the primary is
   `witness` and the ending summary joins the earned summaries
   with " / ". The epilogue director never re-derives these —
   change a flag on the save and the HUD line follows the hub
   director.

### Lines to check first

Ranked by how unsure manual review leaves them. Nothing here is
known-broken — nothing has ever been compiled, so every line is
unproven — but these are the ones where the UE API surface is
easiest to get wrong:

1. `EchoEpilogueData.cpp` (generated) — the `\u2014` escapes in
   beat and library text: 38 occurrences, all `\u2014`, zero raw
   non-ASCII bytes in code lines. The generator writes them as
   C++ `\u` escapes inside `TEXT("…")` string literals, which
   the compiler must decode — the validator's test hook 1 decodes
   them back and compares field-for-field, so a mismatch would
   fail validation before compile, but if the compiler rejects a
   `\u` escape in a `TEXT()` literal, the whole generated file
   fails at once.
2. `EchoEpilogueDirector.h` — the four
   `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations,
   especially `FOnEpilogueStarted` (zero params — the
   `DECLARE_DYNAMIC_MULTICAST_DELEGATE` form, the same shape as
   the hub director's `FOnHubEndingLensesChanged`) and
   `FOnEpilogueChoiceMade` (four params with an `FString`): a
   parameter-count mismatch between the delegate and the
   `BlueprintImplementableEvent` of the same shape in
   `EchoHUD.h` is a compile error in the generated glue, not in
   either header.
3. `EchoEpilogueDirector.cpp` — `GetEndingSummary`:
   `FString::Join(Summaries, TEXT(" / "))` over a
   `TArray<FString>`. Confirm the `Join` overload taking a
   `TArray<FString>` and a `const TCHAR*` separator exists in
   5.8 — if it does not, build the string with a loop and
   `+=` instead.
4. `EchoGameMode.cpp` — the eighth forward in `OnBeatCompleted`:
   `EpilogueDirector->NotifyBeatCompleted(BeatId)` placed after
   the intro forward and before the campaign forward and
   `TriggerAutosaveForBeat`. The ordering is the audit-29 rule
   plus the campaign-last rule: a misplaced forward would fire
   `OnCampaignCompleted` before the epilogue director finished
   its own walk bookkeeping (or after the autosave).
5. `EchoHUD.cpp` — the four `AddDynamic` binds in
   `BindWorldActors`, especially `OnEpilogueStarted` (a
   zero-parameter delegate bound to a zero-parameter
   `HandleEpilogueStarted`) and `OnEpilogueChoiceMade` (three
   `FName` + `FString`, matching `HandleEpilogueChoiceMade`).
6. `EchoEpilogueDirector.cpp` — `GetCurrentBeatProgressText`:
   `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
   em-dash literal in the format string (the generated data file
   already carries `\u` escapes for the same characters, so the
   encoding is consistent — but a format-string encoding slip
   would show here first).
7. `EchoEpilogueDirector.cpp` — `GetFaceVariantLine`: the
   `Save->Flags.Contains(FName(TEXT("squad_knows_josh"))) ?
   FName(TEXT("squad_knows_josh")) : NAME_None` ternary — both
   arms are `FName`, so the type is unambiguous, but the
   `FindFaceVariant(Flag)` lookup must return the default variant
   for `NAME_None` (the generator writes it with
   `Variant.Flag = NAME_None`).
8. `EchoEpilogueDirector.cpp` — `RecordEpilogueChoice`: the
   `FEchoEpilogueData::GetBeats()[BeatIndex].BeatId` indexing on
   a `const TArray&` return — the same shape as the intro
   director's `Spec->Beats[BeatIndex]`, but over a function-local
   static table rather than a chapter spec.
9. `EchoEpilogueDirector.h` — `GetEarnedEndingLenses()` and the
   other ending getters are `const` but read the hub director
   through `FindHubDirector()` (also `const`, via `GetWorld()` +
   `TActorIterator`): a `const`-correctness slip anywhere in that
   chain is a compile error, not a runtime one.
10. `EchoEpilogueDirector.cpp` — `ResumeStartedWalk`: the
    `BeatIndex > 0` resume test combined with the
    `IsEpilogueUnlocked()` gate (chapter E + JE.3 complete). A
    `>= 0` here would resume a fresh walk; a missing gate check
    would resume the walk on a save that never finished the gala.
11. `EchoEpilogueDirector.cpp` — `EnterEpilogue`: the deliberate
    absence of a `Save->CurrentChapter` write (the save is already
    E). If a future edit adds one through the game mode's
    `SetChapter`, it would reset the headache meter to 0 on
    epilogue entry — the Python never resets headache there.
12. `EchoEpilogueDirector.cpp` — `AdvanceBeatInternal`: the
    `GetBeatIndexFromSave() < 0` finish check after the report —
    the campaign director's `OnCampaignCompleted` fires inside
    the report, before `FinishWalk` runs. If a listener on
    `OnCampaignCompleted` reads this director's progress getters,
    it still sees the walk on JE.9 until the epilogue broadcast
    lands immediately after (see §2.8).

## 6. What is NOT yet in C++

- The UMG epilogue-progress widget layout and the ending screen
  itself (WBP_HUD panel) — a designer / laptop step. The hook is
  here: beat text, stage text, counts, the primary lens + title +
  summary, and all four events (plus the campaign's
  `OnCampaignCompleted`, which IS the completion event).
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded.
- `M_SightOutline`, `P_Smoke`, `NS_Smoke`, `M_EnemyFall`, the 29
  MRQ preset assets, the 4 LevelSequence assets, the
  geometry-collection assets, `BP_Convoy` / `BP_RamCar` /
  helicopter meshes, the four tool .ogg files, the `M_ECHO_Mix`
  SoundMix asset, `M_RippleTear`, `NS_RotorWash`, and the
  `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, `WBP_PauseMenu`
  layouts.
- New Game+ (`epilogue.py new_game_plus` / `game_state.py
  start_new_game_plus`): the carry-over list lives in Python and
  no C++ starts a NG+ run yet — level code does, through the save.
  This director never starts one.
- The final ripple itself (J19.4, `handoff_miami_to_epilogue`):
  UNRESOLVED (design doc Q1). This director names it and exposes
  its flag; playing it is the time-travel manager's / campaign
  director's job once Hunter decides it.

Open decisions, NOT made here (carried from the task): Trial 1
night vs script 11 AM (`T1_LOOK` stays `"night"`), design-doc
Q1–Q10 (including J19.4's final shot and the save-Ava / Isabella
branching — J19.4's ripple stays UNRESOLVED here), the Miami High
name, and the ending-lens gating question (this director consults
the hub director's live rule exactly and decides nothing). No 1939
Germany rescue content — not built, and not to be built without
Hunter's explicit call. Chapter names are descriptive labels from
`Docs/josh-arc-plan.md`, not Hunter-approved titles.
