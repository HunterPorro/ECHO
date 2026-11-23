# ECHO C++ — the anchor-chapter director (ECHO-CODE-28)

Code sprint 28, Nov 22, 2026. The first C++ anchor-chapter
director — the last chapter-director gap: the anchor director
(sprint 25) owned anchor STATE, the quest director (sprint 24)
owned the quest chains, the historic director (sprint 26) owned
the historic CHAPTERS, and the trials director (sprint 27) owned
the TRIALS — but no director owned an anchor chapter's BEAT
ORDER: enter A2, walk A2B.1→A2B.8 beat by beat, make the
warn-or-stay-silent choice at A2B.5, take the spare key or
leave it at A2B.7c, touch the isabella_death fixed point at
A3B.7, and detect that the chapter is done. This sprint builds
the director that drives the chapter, from a generated table of
the same 3 chapters, 64 beats, 34 choice effects, and 6 beat
effects the Python directors hold — and wires the game mode to
forward every completed beat to it, and the HUD to show the
anchor-chapter progress.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 109 total commits (108 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 55 headers / 55
sources. No gameplay counts changed (a director + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests (57 hub + 40 historic), 634 quest beats, 332 historic
beats, 169 trial beats, 64 anchor-chapter beats, 72 encounters,
14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54
anchors, 57 micro-ripples, 48 beat effects, 54 arrival beats,
258 dialogue beats, 520 dialogue choices, 520 QA cases all NOT
RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_anchor_chapter_data.py` | Generator: reads `anchors_beats.py` CHAPTERS / BEATS / TRIGGERS / DIALOGUE / CHECKLIST / BEAT_EFFECTS / RETURN_TO / RETURN_MAP, `dialogue.py` CHOICE_EFFECTS, `time_travel.py` MICRO_RIPPLES / FIXED_POINTS, `game_state.py` handoff_to_anchor / handoff_anchor_to_present (all AFTER `deepen` / `deepen3` / `deepen4.register()`), writes the C++ table |
| `Source/ECHO/Public/EchoAnchorChapterData.h` + `Private/EchoAnchorChapterData.cpp` | GENERATED table: 3 chapters, 64 beats, 34 choice effects, 6 beat effects (plain member assignment, like the quest / dialogue / anchor / historic / trials tables) |
| `Source/ECHO/Public/EchoAnchorChapterDirector.h` + `Private/EchoAnchorChapterDirector.cpp` | `AEchoAnchorChapterDirector`: enter / leave / advance / choice / notify, beat effects incl. the A3B.7 fixed point, completion detection, progress hook |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `StartAnchorChapter` / `GetAnchorChapterDirector` (the `TActorIterator` pattern, like `StartHistoricChapter`) + `OnBeatCompleted` forwards every completed beat to the anchor-chapter director (after the trials director) |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | Anchor-chapter-progress binding + getters (`GetAnchorChapterProgressChapterName` / `GetAnchorChapterProgressBeatText` / `GetAnchorChapterProgressStageText` / counts) + forwarded events (`OnAnchorChapterStarted` / `OnAnchorChapterBeatCompleted` / `OnAnchorChapterCompleted` / `OnAnchorChapterChoiceMade` / `OnAnchorChapterFixedPointTouched` / `OnAnchorChapterProgressChanged`) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_anchor_chapter_director_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-28 marked done |

No new save fields. The save game is untouched — the director
reads `CompletedBeats`, `Flags`, and `CurrentChapter` off the
game mode's `CurrentSave` on every call, and writes only
`Flags` (choice flags and flag-only beat effects) and headache
(the +25 fixed-point cost, through `AddHeadache`) — and,
through the game mode, `CompletedBeats`. The handoff flags
(`anchor_<chapter>_open` / `anchor_<chapter>_complete`) are
written by the anchor director, never here.

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`anchors_beats.py BEATS` — 64 beats in 3 chapters (A2: 21,
A3: 22, A4: 21). Per beat the table stores the id, chapter,
name, objective, trigger, mechanic, on_start, and on_done —
plus the checkpoint location / yaw (every beat carries one —
the fail-state listener and level code use it as the restart
point), the flags the beat reads, and the checklist triggers /
labels. The generator asserts the chapter shape: the first
beat is `<chapter>B.1`, the last beat is `<chapter>B.8` with
mechanic `"shift"` (the return home), and there is exactly
one shift beat per chapter. The chapter order is `CHAPTERS`
order (A2..A4), never sorted.

`anchors_beats.py CHAPTERS` — per chapter the map
(`L_Anchor_Bodega2010` / `L_Anchor_RobberyNight` /
`L_Anchor_Chicago1900s`), the entry state (S1 / S0 / S1),
and the play-as ("Josh (observer)" for all three).
`RETURN_TO` is `"13b"` for all three chapters and
`RETURN_MAP` is `"L_Josh_FAR"` — the generator asserts both,
and the table exposes them as `GetReturnChapter` /
`GetReturnMap`.

The entry state is the ERA the anchor is set in, not a gate:
`anchors_runtime.py` says so plainly ("the entry state in
`anchors_beats.CHAPTERS` is the era the anchor is set in, not
a state the player arrives in") and the chapters never move
the timeline state. The table stores it as data for the HUD
(`GetChapterEntryState`); the director never refuses a chapter
for its entry state. The enter gate is the field rig instead
(§2.2).

The chapter display names — A2 "The Robbery Day", A3 "The
Crowded Night", A4 "Capone's Chicago" — come from the
`anchors_beats.py` section headers ("A2: The Robbery Day
(2010)", "A3: The Crowded Night", "A4: Capone's Chicago").
They are descriptive labels from the data file, not
Hunter-approved titles, flagged as such here (the same
treatment as Trial 4's "The Elevated Extension" in sprint
27). The anchor table (`FEchoAnchorData`) carries different
display names for the HUD anchor list ("2010, the bodega
robbery day", "The night of Isabella's robbery",
"Early-1900s Chicago"); this table carries the chapter names
the progress panel shows.

`dialogue.py CHOICE_EFFECTS` — 34 anchor entries across 17
choice beats, AFTER `deepen.register()` / `deepen3.register()`
/ `deepen4.register()` (sprint 23/25 lesson: the register()
merges add data at import time — deepen3 / deepen4 merge the
deepening anchor choice effects). Every choice beat has
exactly two tags; every dialogue-mechanic beat offers exactly
two options in `anchors_beats.DIALOGUE`; the three tone-only
dialogue beats (A3B.4, A4B.6, A4B.7b) have NO entries — the
generator asserts that exact set. A2B.5 `stay_silent` is the
one choice entry with NO flag. The generator asserts every
`reads_flags` flag is set by some choice.

`anchors_beats.py BEAT_EFFECTS` — 6 entries: 4 micro-ripples
(A2B.6 → A2 `leave_note`, A2B.7 → A2 `take_keycard`, A4B.7 →
A4 `copy_ledger`, A4B.7c → A4 `read_name`), 2 plain flags
(A2B.7 `keycard_2010` — the one beat with BOTH a ripple and a
flag — and A4B.4 `echo_chicago_photo`), and 1 fixed point
(A3B.7 → `isabella_death`). The generator asserts every
ripple key exists in the merged `MICRO_RIPPLES` (after the
register() calls), that the fixed point is in `FIXED_POINTS`,
and that A3B.7 is the ONLY fixed-point beat.

`anchors_beats.py CHECKLIST` — 2 checklist beats, 5 items
(A2B.3: 3 flickers, A3B.6b: 2 flickers). The generator asserts
every checklist trigger id exists in `TRIGGERS`, and every
beat trigger exists too (67 triggers).

The generator pins the counts (3 / 64 / 34 / 6 / 2 / 5) and
fails loudly if the Python directors add one — bump the pins
when that happens, the way the trials generator pins 7 / 169 /
68 / 8 / 7 / 18. The generated `.cpp` is pure ASCII: the only
non-ASCII characters in the anchor tables are em dashes
(U+2014) and curly quotes / apostrophes, written as `\u`
escapes. The validator decodes the escapes and compares the
real strings (§4, test hook 1).

### 2.2 The chapter walk is the beat chain, per chapter

The Python directors have no separate stage list for an
anchor chapter either. A chapter's beats ARE its stages, in
order: `anchors_beats.next_beat` returns the first beat not
in `completed_beats`. The director mirrors that exactly: the
current beat is the first uncompleted beat of the active
chapter's chain, derived from the save's `CompletedBeats`
every time it is read (`GetBeatIndexFromSave`). No new save
field remembers where a chapter stands — a reload resumes at
the first uncompleted beat, and a beat completed by another
director is picked up the next time the beat is read. The
active chapter id itself is runtime state only
(`anchors_runtime STATE["chapter"]` is runtime-only too);
`BeginPlay` resumes the first started-but-unfinished chapter
in A2..A4 order — a chapter with at least one beat complete
and at least one still open. A fresh save resumes nothing;
level code calls `EnterChapter`. One chapter at a time: if
beats of two chapters are partial, the first in order wins,
and `EnterChapter` replaces it — level code enters exactly
the chapter the player travelled to.

`EnterChapter` mirrors `anchors_runtime._activate_chapter`
plus the `game_state.py` `handoff_to_anchor` gate: the
chapter must exist, a save must be loaded, the chapter must
not be complete, and travel must be unlocked — the current
chapter in 13b..19/E, or the `field_rig` flag. The anchor
director owns that computation (`IsTravelUnlocked`) when one
is placed; the fallback is the identical rule, copied
verbatim. It sets the active chapter and marks the chapter
open through the anchor director (`MarkAnchorOpen`, best
effort — the handoff flag is the anchor director's write).
Entering a new chapter replaces the active one. It does NOT
jump to the chapter's map — level code calls `TravelToAnchor`
first, and this director never calls `JumpToAnchor` (the
validator checks that). It accepts NO quest — there is no
quest link (§2.5), so it never calls `StartQuest`.

`AdvanceBeat` mirrors `anchors_runtime._complete`: the beat
must be the current beat of the active chapter. The beat's
effect applies first (BEAT_EFFECTS, §2.4 — fixed point, then
micro-ripple, then flag, the Python's order), then the beat
reports to the game mode's `OnBeatCompleted` (mark + autosave
check, sprint 21/22 — and the quest director's
`NotifyBeatCompleted` picks it up inside that call, a silent
no-op for anchor beats, §2.5), `OnAnchorChapterBeatCompleted`
fires, and when the beat was the chain's last, the chapter
finishes (`FinishChapter`, §2.6).

`NotifyBeatCompleted` is the cross-director path: the game
mode's `OnBeatCompleted` forwards every completed beat here,
after the quest, historic, and trials directors. When the
beat is the active chapter's current beat, the chapter
advances WITHOUT re-reporting the beat (it is already marked
— that is why this was called) — but the beat's effect STILL
applies, because the reporting director does not apply
BEAT_EFFECTS (`anchors_runtime._complete` does). The normal
cases are an anchor dialogue beat played through the dialogue
director, and the arrival beat reported by the anchor
director's `NotifyAnchorArrived`. A re-entrancy guard
(`bReportingBeat`) covers the case where this director itself
reported the beat: the nested notification is skipped, and
the outer call does the broadcast and the finish check exactly
once — no double broadcast, no double completion. The beat's
state is checked BEFORE the effect applies on both paths: an
already-complete beat refuses on the report path, and a beat
the save does not mark complete is a stale forward on the
notify path — so a stale forward never applies an effect for
a beat that never completed.

`LeaveChapter` clears the active chapter with no save write
(the completed beats stand, so re-entering resumes at the
first uncompleted beat). The return shift is level code's job
(§2.6).

### 2.3 The choice — what the present remembers, never the chapter

`RecordAnchorChoice` mirrors `dialogue.py CHOICE_EFFECTS`
for the anchor beats. A choice sets a flag the present
remembers; it never changes the chapter — the chapter stays
observation-only, and the warning in A3 still cannot stick.
A2B.5 is the warn choice (warn → `warned_shopkeeper`, stay
silent → no flag); A2B.7c is the spare-key choice (take →
`spare_key_2010`, leave → `left_spare_key`); the deepening
choices are the neighbour / regular / boy / landlady pairs
(`a2b_told_neighbour` / `a2b_lied_neighbour`, and so on down
to `a4f_told_safe` / `a4f_silent_safe`). The three tone-only
beats (A3B.4, A4B.6, A4B.7b) have no entries, so any tag for
them refuses here and level code completes them with
`AdvanceBeat` instead.

Two flags ARE ripple flags too: `warned_shopkeeper` is the
(A2, `warn_shopkeeper`) ripple flag, and `spare_key_2010` is
the (A2, `take_spare_key`) ripple flag — but the choice sets
them directly, the way `dialogue.py record_choice` does, NOT
through `ApplyMicroRipple`: no BEAT_EFFECTS entry covers
A2B.5 or A2B.7c, so no `OnMicroRippleApplied` fires for a
choice pick. That is a deliberate mirror of the Python, not
an omission — the flag lands either way, and the ripple's
effect text is the same flag's story.

The choice's flag sets on the save (NAME_None for A2B.5
stay-silent — nothing is set), `OnAnchorChapterChoiceMade`
fires with the beat, the tag, the flag, and the follow-up
line, and the beat completes through `AdvanceBeat` (effect +
report + broadcast + finish check). This is the path for
level code driving a choice WITHOUT the dialogue director. A
beat played through the dialogue director (game mode
`PlayDialogue`) already set the flag (`RecordDialoguePick`)
and reported the beat — this director picks it up through
`NotifyBeatCompleted` and advances without re-setting the
flag or re-reporting the beat. The flag Add is idempotent, so
a choice recorded twice (dialogue director, then this one)
sets the flag once.

### 2.4 Beat effects — ripple, flag, and the one fixed point

`ApplyBeatEffect` mirrors `anchors_runtime._complete`'s
BEAT_EFFECTS step, in the Python's order: fixed point, then
micro-ripple, then flag.

- **Fixed point (A3B.7 only).** The beat touches
  `isabella_death`: +25 headache (the anchor director's
  `ParadoxHeadache` when one is placed, 25.0 otherwise) and
  the snap-back message, broadcast on
  `OnAnchorChapterFixedPointTouched`. The beat still completes
  and the chapter continues — the Python's `touch_fixed_point`
  adds the spike and returns a message, it never teleports the
  player out of the chapter. The time-travel manager's
  fixed-point call is deliberately NOT used here: it returns
  the player to the last stable anchor and fires the paradox
  snap-back event, which the Python never does for A3B.7.
  Level code calls the manager's fixed-point call only for a
  free-form interference outside a chapter beat. The message
  is the anchor director's `GetFixedPointMessage` when one is
  placed (the headache shown is the meter AFTER the spike, so
  the spike lands before the message is read); otherwise the
  same line is built directly.
- **Micro-ripple.** Through the anchor director when one is
  placed (`ApplyMicroRipple`, so its `OnMicroRippleApplied`
  broadcast fires and the HUD shows the effect line), and
  otherwise by setting the ripple flag straight onto the save
  (read from `FEchoAnchorDirectorData` — the same table the
  anchor director reads). Either way the flag lands exactly
  once: `ApplyMicroRipple` is already-done-safe, and a flag
  Add is a set add.
- **Plain flag.** A2B.7 sets `keycard_2010` (alongside its
  ripple — the one beat with both), A4B.4 sets
  `echo_chicago_photo`.

One ordering note, stated plainly because it is easy to get
backwards: on the report path the effect applies BEFORE the
beat is reported. The finish check after the report must see
the ripple flag set — the way `_complete` applies the effect
before advancing to the next beat.

### 2.5 The anchor / quest-director split — there is none to keep

This is the one split the next sprint must not blur, so it is
stated here in full:

- **There is NO quest link.** Zero overlap between the quest /
  historic stage beats and the 64 anchor beats — verified live
  against the Python directors. No anchor beat is a quest stage
  beat, so no quest is accepted on entry, no quest stage
  advances with the chapter, and no quest completes with it.
  `EnterChapter` never calls `StartQuest`, and this director
  never touches `QuestsDone`. The validator enforces both by
  source inspection.
- **The anchor-chapter director owns BEAT ORDER and completion
  DETECTION.** The anchor director owns the handoff FLAGS:
  `anchor_<chapter>_open` on entry (`MarkAnchorOpen`) and
  `anchor_<chapter>_complete` on return (`MarkAnchorComplete`,
  called best-effort by this director's `FinishChapter`). This
  is the same split as the historic director's open flag,
  except here the anchor director owns BOTH flags, because
  there is no quest to own the complete flag. This director
  never writes either flag directly (the validator enforces
  that too), and never touches `QuestsDone`.
- **One beat, one report, four readers.** Every beat this
  director completes goes through the game mode's
  `OnBeatCompleted`, which forwards it to the quest director
  FIRST, then the historic director, then the trials director,
  then this director. The first three are silent no-ops for an
  anchor beat; the forward is kept so the wiring stays uniform
  across directors. An anchor dialogue beat played through the
  dialogue director is the same path in reverse: the dialogue
  director reports the beat, the game mode forwards it, and
  this director advances without re-reporting.
- **If no anchor director is placed**, `EnterChapter` still
  walks the chapter and `IsChapterComplete` still reads true
  when the beats are done — but the
  `anchor_<chapter>_open` / `anchor_<chapter>_complete` flags
  are never written, because nothing owns those writes then.
  Level code must place both directors in an anchor level; the
  HUD progress hook works with the anchor-chapter director
  alone.
- **The arrival beat is the anchor director's report, not this
  director's.** Level code calls the anchor director's
  `NotifyAnchorArrived` on arrival, which reports the
  chapter's first beat to the game mode; the game mode
  forwards it here, and the chapter advances through
  `NotifyBeatCompleted`. `EnterChapter` never reports the
  arrival beat itself.

### 2.6 Completion — detection here, flag there, shift elsewhere

When the last beat completes, `FinishChapter` asks the anchor
director to write the completion flag (`MarkAnchorComplete`,
best effort), broadcasts `OnAnchorChapterCompleted` (chapter
only — there is no quest id to carry, unlike the historic
director's event), and clears the active chapter. The flag
lands BEFORE the broadcast, so a listener reading the save on
`OnAnchorChapterCompleted` sees the chapter complete.

`FinishChapter` does NOT set the chapter to 13b or load
`L_Josh_FAR` — the return shift is level code's job (game
mode `SetChapter` + the loader, using `GetReturnChapter` /
`GetReturnMap`). The Python `_advance_chapter` returns the
map for the caller to load; setting the chapter without
loading the map would leave the player in the anchor map with
chapter 13b — inconsistent — so the C++ keeps the finish and
the shift apart, and the split is stated here, not silent.
The same split as the historic director's `FinishChapter`
(sprint 26) and the anchor director's `MarkAnchorComplete`
(sprint 25).

## 3. Wiring

| Piece | Call |
|---|---|
| Level code | `AEchoGameMode::StartAnchorChapter(ChapterId)` → `TActorIterator` finds the placed `AEchoAnchorChapterDirector` → `EnterChapter` (same shape as `StartHistoricChapter`); travel to the chapter map first with `TravelToAnchor` |
| Level code | `AEchoAnchorChapterDirector::AdvanceBeat(BeatId)` when the beat's gameplay completes (trigger walk, hold, checklist, sight, collectible, puzzle, stealth — the director checks only the beat id; the mechanic string on the beat tells level code what completes it) |
| Level code | `AEchoAnchorChapterDirector::RecordAnchorChoice(BeatId, Tag)` for a choice beat driven without the dialogue director; `AEchoGameMode::PlayDialogue(BeatId)` for one driven through the dialogue director (the flag + report come from there, this director picks it up through `NotifyBeatCompleted`) |
| Level code | `AEchoAnchorDirector::NotifyAnchorArrived(AnchorId)` on arrival in the anchor map — it reports the chapter's first beat, which the game mode forwards here |
| Level code | The return shift through the loader (game mode `SetChapter` + the loader, using `GetReturnChapter` / `GetReturnMap`); the A3B.7 snap-back needs nothing from level code (the +25 headache and message land in the beat effect) |
| Other directors | `AEchoGameMode::OnBeatCompleted` forwards every completed beat to the placed anchor-chapter director's `NotifyBeatCompleted` (after the quest, historic, and trials directors) — an anchor dialogue beat completes the chapter through this path |
| Game mode | `AEchoGameMode::GetAnchorChapterDirector()` for level code and the HUD |
| HUD | Binds the placed anchor-chapter director in `BindWorldActors` (re-tried in `Tick` while unbound, like the quest / anchor / historic / trials directors) and forwards the six events as `BlueprintImplementableEvent`s, plus `OnAnchorChapterProgressChanged` on every progress change |
| Widget | `AEchoHUD::GetAnchorChapterProgressChapterName()` / `GetAnchorChapterProgressBeatText()` / `GetAnchorChapterProgressStageText()` / `GetAnchorChapterProgressCompletedBeats()` / `GetAnchorChapterProgressTotalBeats()` for the anchor-chapter-progress panel; `GetAnchorChapterDirector()` for `EnterChapter` / `AdvanceBeat` / `RecordAnchorChoice` |
| Save | `Flags.Add` on choice flags and flag-only beat effects; headache +25 on A3B.7 (through `AddHeadache`); `CompletedBeats` is the chapter memory (written by the game mode's `OnBeatCompleted`); the `anchor_<chapter>_open` / `anchor_<chapter>_complete` flags are written by the anchor director, never here |

The game mode's `CurrentSave` is the state source: the
director reads `CurrentChapter`, `CompletedBeats`, and `Flags`
off it on every call — nothing is cached on the director
except the active chapter id, so a save loaded after the
director starts is picked up immediately (except the active
chapter itself, which `BeginPlay` resumes from the save).

## 4. Validation

`cpp_validate.py` gains `validate_anchor_chapter_director_classes()`,
hooked into `main()` after the sprint-27 section. It checks:

- The files, the class / struct / delegate declarations, and
  the generator pins (3 / 64 / 34 / 6 / 2 / 5, the three
  `register()` calls, the chapter names / flags / tone-only
  set).
- The director's behaviour by source inspection: the enter
  gate (the field rig — `IsTravelUnlocked`, the open-flag
  mark through the anchor director), the beat rule (chain
  membership + earlier beats complete), the effect apply
  (fixed point +25 with the snap-back broadcast, the ripple
  through the anchor director with the
  `FEchoAnchorDirectorData` fallback, the flag), the report
  (`ReportBeatCompleted` → `GameMode->OnBeatCompleted`),
  the re-entrancy guard (`bReportingBeat`), the finish check
  (`GetBeatIndexFromSave(*Spec) < 0`), the completion-flag
  ask (`MarkAnchorComplete`), the resume in `BeginPlay`, and
  the deliberate negatives — no `StartQuest`, no `QuestsDone`,
  no `JumpToAnchor`, no `SetChapter`, no manager fixed-point
  call, and no direct handoff-flag write anywhere in the
  director.
- The wiring: game mode (`StartAnchorChapter` /
  `GetAnchorChapterDirector`, `TActorIterator`,
  `EnterChapter`, `OnBeatCompleted` →
  `NotifyBeatCompleted` after the trials director), HUD
  (binding, progress getters, events).
- **Test hook 1 — the generated table matches the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per chapter, one sub-block per beat, one
  block per choice effect, one block per beat effect; the
  `\u` escapes are decoded first) and every field is compared
  against the live Python tables: every chapter's name / map /
  entry state / play-as / return chapter / map / open flag /
  complete flag, every beat's id / name / objective / trigger /
  mechanic / on_start / on_done / checkpoint / reads_flags /
  checklist (in order), every choice's tag / flag / followup
  (34), and every beat effect's ripple anchor / act / flag /
  fixed point (6). The chapter order must be A2..A4.
- **Test hook 2 — an anchor chapter completion is detected
  from CompletedBeats only.** Simulated in Python (the
  handoff raises before ch. 13b and sets `anchor_a2_open` at
  13b; complete every A2 beat; `next_beat` is None; the return
  sets `anchor_a2_complete` + chapter 13b on `L_Josh_FAR`;
  A2B.5 `warn` sets `warned_shopkeeper` while `stay_silent`
  sets no flag; A2B.7c `take` sets `spare_key_2010`; touching
  `isabella_death` adds +25 headache and the beat still
  completes; zero overlap between the 64 anchor beats and the
  quest / historic stage beats) and checked in C++ by source
  inspection (`IsChapterComplete` reads `CompletedBeats`,
  never the flag; `FinishChapter` asks the anchor director to
  write the flag; the director never calls `StartQuest` and
  never touches `QuestsDone`, never jumps, never sets the
  chapter, and never calls the manager's fixed-point call).
- The doc pins (3, 64, 34, 6, `ECHO-CODE-28`, the method
  names, `warned_shopkeeper`, `spare_key_2010`,
  `anchor_a2_complete`, `isabella_death`, `IsChapterComplete`,
  `GetCurrentBeatProgressText`, `WBP_HUD`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-28)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes anchor beats through
the Python directors, and no C++ anchor-chapter state changes
the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 109 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-28
   addition to the consolidated first-compile list in
   `Docs/cpp-beat-hook-audit2.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the anchor-chapter director: place an
   `AEchoAnchorChapterDirector` and an `AEchoAnchorDirector`
   in the hub level, load a save at ch. 13b with the
   `field_rig` flag — `GetAvailableChapters()` must list all
   three chapters and the HUD progress panel must be empty
   (no chapter active). Call `StartAnchorChapter("A2")` —
   the save's `Flags` must contain `anchor_a2_open` and the
   HUD must show "The Robbery Day" with "Beat 1 of 21 —
   Arrival, 2010". Call `AdvanceBeat("A2B.1")` — the save's
   `CompletedBeats` must contain it and the progress must
   read "Beat 2 of 21 — The Bodega, Alive". Call
   `AdvanceBeat("A2B.3")` out of order — it must refuse and
   change nothing. Advance to A2B.5 and call
   `RecordAnchorChoice("A2B.5", "warn")` — the save's `Flags`
   must contain `warned_shopkeeper` and the beat must be
   complete. Call `RecordAnchorChoice("A2B.5", "stay_silent")`
   on a fresh walk instead — no flag must be set. Advance to
   A2B.7c and call `RecordAnchorChoice("A2B.7c", "take")` —
   the save's `Flags` must contain `spare_key_2010`, and no
   `OnMicroRippleApplied` must have fired for the pick.
   Complete A2B.6–A2B.7 — the save's `Flags` must contain
   `note_in_wall` and `keycard_2010`. Complete A2B.8 — the
   save's `Flags` must contain `anchor_a2_complete` and
   `OnAnchorChapterCompleted` must fire with (A2). Call
   `EnterChapter("A2")` again — it must refuse (complete).
   Call `EnterChapter("A99")` — it must refuse (unknown).
   Load a save before ch. 13b with no `field_rig` flag and
   call `StartAnchorChapter("A3")` — it must refuse. Load a
   save at ch. 13b, enter A3, and advance to A3B.7 — the
   headache must rise by 25, `OnAnchorChapterFixedPointTouched`
   must fire with (A3B.7, isabella_death, the snap-back
   message), the beat must be complete, and the chapter must
   still be active on A3B.6a (no teleport out). Play A3B.4
   through the dialogue director instead — the chapter must
   advance once and no flag must be set (tone-only beat).
   Call the anchor director's `NotifyAnchorArrived("A3")` on
   a fresh A3 walk — `A3B.1` must be marked and the chapter
   must be on A3B.2. Remove the anchor director from the
   level and repeat the A4 walk — the chapter must still
   complete and `IsChapterComplete("A4")` must read true, but
   `anchor_a4_open` / `anchor_a4_complete` must NOT be set
   (nothing owns those writes then).

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoAnchorChapterData.h` — `GetAnchorOpenFlag` /
   `GetAnchorCompleteFlag` inline:
   `FName(*FString::Printf(TEXT("anchor_%s_open"),
   ...))` with `ChapterId.ToString().ToLower()`.** The same
   `FString`-to-`FName` construction the historic data's
   `GetHistoricOpenFlag` uses (sprint 26 #1, still open) —
   plus a `ToLower()` call on the temporary `FString`
   returned by `ToString()`. If UBT/UHT rejects either, build
   the name in the `.cpp` instead.
2. **`EchoAnchorChapterData.cpp` — `static const TArray<FName>
   Order = { FName(TEXT(...)), ... }` in
   `GetChapterOrder`.** A static local `TArray` built from an
   initializer list — the same shape as the `CheckpointBeats`
   static `TSet` in `EchoGameMode.cpp` (audit2 §4 #7, still
   open) and the quest / historic / trials orders (sprint 24
   #2 / sprint 26 #2 / sprint 27 #2, still open). If UBT
   rejects it, build the order with `Order.Add(...)` calls.
3. **`EchoAnchorChapterData.h` — `FindBeat` returning a pointer
   into a `TArray` (`return &Beat;` inside a range-for over
   `Beats`), and `FindChapterForBeat` returning a pointer
   into a `static TMap` value.** The same shape as the anchor
   data's `FindMicroRipple` (sprint 25 #1, still open) and the
   historic data's `FindChapterForBeat` (sprint 26 #3, still
   open) — the tables are built once and never appended to
   after, so in practice the pointers stay valid; confirm
   anyway.
4. **`EchoAnchorChapterDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_FourParams` with an `FString` parameter
   (`FOnAnchorChapterChoiceMade`).** Dynamic delegates with
   `FString` params are standard, and the historic / trials
   directors already have them (sprint 26 #4 / sprint 27 #3,
   still open) — confirm UHT accepts the arity and the
   `FString` here too.
5. **`EchoAnchorChapterDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_ThreeParams` with two `int32` parameters
   (`FOnAnchorChapterProgressChanged`) and one with two
   `FName`s and an `FString`
   (`FOnAnchorChapterFixedPointTouched`).** The first
   three-param delegate in the module with two ints was the
   historic progress one (sprint 26 #5, still open) — confirm
   UHT accepts both shapes here.
6. **`EchoAnchorChapterDirector.h` — `static UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetReturnChapter` / `GetReturnMap`).**
   Static `UFUNCTION`s are used in the module already
   (`IsAutosaveCheckpointBeat`, sprint 21; the anchor
   director's `GetReturnChapter`, sprint 25 #4, still open;
   the historic director's, sprint 26 #6, still open) —
   confirm the `FName` return is picked up the same way.
7. **`EchoAnchorChapterDirector.cpp` — `FString::Printf(TEXT("Beat
   %d of %d — %s"), BeatIndex + 1, Spec->Beats.Num(),
   *Spec->Beats[BeatIndex].Name)` in
   `GetCurrentBeatProgressText`.** `Beats.Num()` returns
   `int32`, matching `%d`; the em dash is a literal in the
   format string, the same shape as the historic / trials
   directors' (sprint 26 #7 / sprint 27 #5, still open) —
   confirm the literal survives the source encoding (the file
   is UTF-8, like the rest of the module).
8. **`EchoAnchorChapterDirector.cpp` — `FString::Printf(TEXT("PARADOX
   SNAP-BACK: %s is a fixed point. The timeline throws you out.
   Headache +25 (now %.0f)."), *Effect->FixedPoint.ToString(),
   Save->Headache)` in the `ApplyBeatEffect` fallback.**
   `%.0f` with a `float` (`Save->Headache`) and `%s` with a
   `TCHAR*` from `*FName::ToString()` — confirm the format
   matches, and that the fallback message matches the anchor
   director's `GetFixedPointMessage` text exactly (the
   validator checks the Python message, not this string —
   compare by eye on first compile).
9. **`EchoAnchorChapterDirector.cpp` — `IsTravelUnlocked`
   falling back to a `static const TArray<FName> RigChapters`
   built with an initializer list.** The same shape as the
   anchor director's own `RigChapters` static (sprint 25,
   unflagged) — confirm the initializer list compiles here
   too, and that the list matches the anchor director's
   verbatim (13b, 13c, 14, 15, 16, 17, 18, 19, E).
10. **`EchoAnchorChapterDirector.cpp` — `FindAnchorDirector` /
    `FindGameMode` using `TActorIterator` / `Cast` on
    `World->GetAuthGameMode()`.** The same shape as the
    historic director's (sprint 26 #8, still open) — confirm
    the includes resolve (`EngineUtils.h` for the iterator,
    `EchoGameMode.h` for the cast, `EchoAnchorDirector.h` for
    the director).
11. **`EchoGameMode.cpp` — `OnBeatCompleted` now calls
    `GetAnchorChapterDirector()` on every beat completion,
    after `GetQuestDirector()`, `GetHistoricDirector()`, and
    `GetTrialsDirector()`.** Four `TActorIterator` scans per
    beat — the same cost as the quest scan alone (sprint 24
    #6, still open) — but confirm no re-entrancy surprise:
    `NotifyBeatCompleted` applies the beat effect (a ripple
    through the anchor director, or the +25 fixed-point
    headache) and can broadcast
    `OnAnchorChapterCompleted` while `OnBeatCompleted` is
    still on the stack. The `bReportingBeat` guard covers the
    director's own report; confirm the broadcast itself is
    safe mid-`OnBeatCompleted`.
12. **`EchoHUD.cpp` — `GetAnchorChapterProgressCompletedBeats` /
    `GetAnchorChapterProgressTotalBeats` calling
    `CachedAnchorChapterDirector->GetActiveChapterId()` inside
    the getter.** A chained call on the cached director pointer
    with a null check one line above — the same shape as the
    historic / trials getters (sprint 26 #10 / sprint 27 #11,
    still open); confirm no UHT complaint about the call chain
    in a `BlueprintPure` getter.
13. **`EchoAnchorChapterDirector.h` — `GetBeatIndexFromSave(const
    FEchoAnchorChapterSpec& Spec) const` taking a generated-table
    struct by const reference.** Passing a plain (non-
    `USTRUCT`) struct by const reference into a director
    method — the quest director passes its `USTRUCT` spec the
    same way (sprint 24 #8, still open) and the historic /
    trials directors their plain structs (sprint 26 #11 /
    sprint 27 #8, still open); confirm no UHT complaint about
    the plain-struct type here.
14. **`EchoAnchorChapterData.h` — a generated header with four
    plain `struct`s (no `USTRUCT`/`UCLASS`) that includes only
    `CoreMinimal.h` plus `EchoTimelineTypes.h`.** Same shape
    as the anchor / historic / trials data headers (sprint 9
    #11 / sprint 25 #12 / sprint 26 #12 / sprint 27 #9, still
    open) — confirm UHT is happy with it.

## 6. What is NOT yet in C++

- The UMG anchor-chapter-progress widget layout itself (the
  WBP_HUD anchor-chapter-progress panel) — a designer / laptop
  step. The HUD exposes the progress (chapter name + beat text
  + stage text + completed / total counts) and forwards the six
  anchor-chapter events; the widget binds to those. No widget
  exists yet to show them.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
- The C++ anchor-chapter directors are now complete (A2/A3/A4
  — this sprint). Every chapter type now has a C++ director:
  intro / trial / Josh / historic / trials / anchor-chapter.
  What remains unbuilt in C++ is the play layer underneath
  them, not another director: the UMG widget layouts, the
  vehicle / weapon / spider / elevator assets, and the
  recorded VO.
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
High name, save-Ava / Isabella branching, ending-lens gating, no
1939 Germany content. The chapter display names ("The Robbery
Day", "The Crowded Night", "Capone's Chicago") are descriptive
labels from the `anchors_beats.py` section headers, not
Hunter-approved titles. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
