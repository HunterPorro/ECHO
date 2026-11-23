# ECHO C++ — the intro director (ECHO-CODE-32)

The intro director is the C++ owner of the intro chapters: P, 1–5 —
6 chapters, 33 beats in all. It is the gap sprint 31 named: the
campaign director strings the chapter directors together, and the
trials director owns Trial 1, the hub director owns chapters 7–19 +
E, but chapters P, 1–5 had no C++ chapter director at all — their
beats completed only through the game mode's `OnBeatCompleted`,
with no chapter walk, no choice handling, and no progress hook.
This director closes that gap: it walks the unveiling at the gala
(P01–P05, the Echo car reveal), the ride home and the robbery
(ch. 1, Isabella — the scripted loss at I03), the rainy funeral
and the board (ch. 2), the killers' house (ch. 3 — the shooting,
the cover-up), the torn photo and Harvard (ch. 4), and the lab
(ch. 5 — the objection, the target), and hands off into Trial 1
at S04. The trials director owns Trial 1; this director ends
where Trial 1 begins.

Status: written and validator-checked, **NOT compiled** — no Unreal toolchain on this VM, so no C++ in this module has ever been
compiled anywhere. First compile happens on Hunter's laptop (see
§5). After this sprint the module is 61 headers / 61 sources, 113
local commits (112 + this sprint).

The intro director walks a chapter beat by beat, records intro
dialogue choices (every intro choice effect sets exactly one flag,
read by a later beat), carries the puzzle keys and checklist keys
so level code knows what to open, writes the `intro_complete`
flag before the S04 beat report (the audit-29 ordering — Trial 1's
director reads the flag on start), and detects chapter completion
from `CompletedBeats` only. It never touches a quest, never jumps
in time, never moves the timeline state, and never calls the
time-travel manager's `TouchFixedPoint` — the portal shift is
level code's job (see §2.6), and the I03 fixed point is a line,
not a snap-back.

## 1. Files

| File | What it is |
| --- | --- |
| `Source/ECHO/Public/EchoIntroData.h` / `Source/ECHO/Private/EchoIntroData.cpp` | Generated data: 6 chapters, 33 beats, 10 choice effects, 2 beat notes, 5 puzzle beats, 2 checklist beats, 1 shift beat. Regenerate with `Kit/tools/gen_intro_data.py` — never hand-edit. |
| `Source/ECHO/Public/EchoIntroDirector.h` / `Source/ECHO/Private/EchoIntroDirector.cpp` | `AEchoIntroDirector`: chapter entry, beat-walking, choices, puzzle / checklist keys, the Trial 1 handoff, completion detection. |
| `Kit/tools/gen_intro_data.py` | The generator. Reads `intro_beats`, `dialogue`, `puzzles`, `game_state` after `deepen`/`deepen3`/`deepen4.register()`, and parses the `handoff_intro_to_trial1` body out of `game_state.py` source text (never imports the runtime — it imports `unreal`). Asserts every pin in §2 before writing. |
| `Source/ECHO/Public/EchoGameMode.h` / `Source/ECHO/Private/EchoGameMode.cpp` | `StartIntroChapter` / `GetIntroDirector` (TActorIterator finder), and the seventh forward in `OnBeatCompleted` (after the hub forward, before the campaign forward). |
| `Source/ECHO/Public/EchoHUD.h` / `Source/ECHO/Private/EchoHUD.cpp` | Intro-progress getters (`GetIntroProgressChapterName` / `GetIntroProgressBeatText` / `GetIntroProgressStageText` / counts), six `BlueprintImplementableEvent`s, `HandleIntro*` handlers, binding in `BindWorldActors`. |
| `Source/ECHO/Public/EchoCampaignDirector.h` | Three stale comments updated: the intro chapters now have a C++ director (ECHO-CODE-32), and the campaign forward is the seventh, after the intro director. |
| `Kit/tools/gen_campaign_data.py` | One stale comment updated (the `ECampaignChapterOwner::Intro` comment and its `DisplayName`, now `"Intro director"`); `EchoCampaignData.h` regenerated — the diff is comment-only. |

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`Kit/tools/gen_intro_data.py` (same pattern as
`gen_hub_data.py`) reads the live Python tables and asserts,
before writing a line:

- 6 chapters / 33 beats. Per-chapter beats: P:7, 1:5, 2:6, 3:5,
  4:5, 5:5. Every beat id unique, every beat's trigger exists and
  names the beat, every trigger kind is one the director walks
  (`objective`, `hold`, `dialogue`, `stealth`, `shift`).
- 10 choice effects (5 beats × 2 tags: P02a announce / hold,
  I01a warn / dismiss, R01a open / guarded, R02a vow / remember,
  S01a honest / cover); every intro choice effect sets exactly
  one flag. The 6 tone-only dialogue beats (P02, P04, P05, R02,
  T03, S02) have NO entries — their tags repeat (both P05 options
  are `"tender"`), so the dialogue director records them as
  `"<beat>.<n>"` ids and no flag is set.
- 2 beat notes (I03, S04); 5 puzzle beats (R03 board, R03a
  tipline, T02 formula, T02a drawer, S03 target — each with a
  `puzzles.py` `PUZZLES` entry naming the beat); 2 checklist
  beats (A04 `cover_up`, 4 labels; S01 `build_lab`, 3 labels);
  exactly 1 shift beat (S04, whose trigger carries no ripple);
  2 timed beats (P02 10 s, T03 15 s — owned by the dialogue
  director, not carried here).
- Every `reads_flags` entry is set by an earlier beat's choice
  (the producer comes before the reader, in `BEATS` order):
  P04 reads `board_announce_now` / `board_hold_release`, R03
  reads `driver_warned` / `driver_dismissed`, A02 reads
  `police_told` / `police_held_back`, S02 reads
  `promise_justice` / `promise_remember` / `crew_told_truth` /
  `crew_told_cover`.
- Chapter names come from `Docs/intro-plan.md` (descriptive
  labels — **not Hunter-approved titles**); every chapter's
  `CHAPTER_MAP` entry state is S0, and its map is one of the
  chapter's beat maps (ch. 2 spans two maps — see §2.2).
- The handoff: `INTRO_TO_TRIAL1` is `{from_chapter: "5",
  to_chapter: "6", from_beat: "S04", to_map:
  "L_Trial1_Riverside2008"}`, and `handoff_intro_to_trial1`
  completes S04, sets chapter 6, and adds the `intro_complete`
  flag (asserted against the method's source text).

The intro chapters:

| Ch. | Name | Map | Entry | Play-as | Beats | Return |
| --- | --- | --- | --- | --- | --- | --- |
| P | The Unveiling | L_Prologue_Gala | S0 | Rivers | 7 | 1 / L_Intro_RiversHome |
| 1 | The Ride Home | L_Intro_RiversHome | S0 | Isabella | 5 | 2 / L_Intro_Funeral |
| 2 | Rain | L_Intro_Funeral | S0 | Rivers | 6 | 3 / L_Intro_KillersHouse |
| 3 | The Algorithm | L_Intro_KillersHouse | S0 | Rivers | 5 | 4 / L_Intro_RiversHome |
| 4 | Paper | L_Intro_RiversHome | S0 | Rivers | 5 | 5 / L_Intro_Lab |
| 5 | Project Isabella | L_Intro_Lab | S0 | Rivers | 5 | 6 / L_Trial1_Riverside2008 |

Ch. 2's chapter map is `L_Intro_Funeral` (`CHAPTER_MAP`), but its
beats span two maps: R01 / R01a / R03 / R03a play at home
(`L_Intro_RiversHome`), R02 / R02a at the funeral. Each beat
carries its own map (`GetBeatMap`), and level code loads the
current beat's map — the intro runtime's GAP-1 wait, not a skip:
the director waits for the player to load the next beat's map
instead of walking past beats on another map (before GAP-1, the
runtime ended the whole intro at P05 with 26 beats unplayed).

### 2.2 The chapter walk is the beat chain, per chapter

`EnterChapter` / `AdvanceBeat` / `NotifyBeatCompleted` follow the
hub director's shape exactly (same `AdvanceBeatInternal` with the
`bReportBeat` split and the `bReportingBeat` guard, same
`GetBeatIndexFromSave` first-uncompleted-beat derivation, same
`ResumeStartedChapter` with the `BeatIndex > 0` resume test).
The differences are all intro-shaped:

- There is no second family (no Rivers split): every chapter
  sets `Save->CurrentChapter` directly on entry — never the game
  mode's `SetChapter`, which resets headache, and the Python
  never resets headache on chapter entry.
- The enter gate is the entry state (S0 for all six). S0 is the
  first state in timeline order, so the gate can never refuse —
  the director keeps the check anyway, so the rule stays in one
  shape across directors (the trials director's rule: arrive
  through the handoff, never behind it).
- A beat completed out of order, or from another chapter's
  chain, advances nothing. On the report path an
  already-complete beat refuses (nothing applies twice); on the
  notify path a beat the save does not mark complete is a stale
  forward (nothing applies at all).
- The intro has NO beat-effects table (no `BEAT_EFFECTS` in the
  Python). The only state change on an intro beat is the ch. 5
  handoff flag, written in `AdvanceBeatInternal` before the beat
  report (§2.5) — not in `FinishChapter`.

### 2.3 The choice — what the present remembers, never the outcome

`RecordIntroChoice` mirrors `RecordHubChoice`: the beat must be
the active chapter's current beat and a choice beat, the tag must
be one of its two, the flag sets on the save (idempotent — a
choice the dialogue director already recorded sets the flag
once), `OnIntroChoiceMade` fires with tag / flag / follow-up, and
the beat completes through `AdvanceBeat`.

The five real choices and what they set:

| Beat | Tags | Flags set | Read by |
| --- | --- | --- | --- |
| P02a The Board Table | announce / hold | `board_announce_now` / `board_hold_release` | P04 |
| I01a The Driver's Warning | warn / dismiss | `driver_warned` / `driver_dismissed` | R03 |
| R01a The Call | open / guarded | `police_told` / `police_held_back` | A02 |
| R02a The Mourners | vow / remember | `promise_justice` / `promise_remember` | S02 |
| S01a The Crew | honest / cover | `crew_told_truth` / `crew_told_cover` | S02 |

A choice changes what Rivers says and what the next beat knows —
never a fixed outcome. Isabella cannot be saved in ch. 1, the
assistant is caged in ch. 5 whatever is picked, Rivers kills the
robbers in ch. 3. The six tone-only beats (P02, P04, P05, R02,
T03, S02) refuse any tag here and complete only via
`AdvanceBeat`; a beat played through the dialogue director
already set the flag and reported the beat, and this director
picks it up through `NotifyBeatCompleted` instead.

### 2.4 Puzzles and checklists — keys here, datasets elsewhere

The beat carries its puzzle key and its checklist key + labels so
level code knows what to open; the datasets stay in `puzzles.py`,
and the beat completes when level code calls `AdvanceBeat`:

| Beat | Key | Puzzle / checklist |
| --- | --- | --- |
| R03 The Board | `board` | Link 3 CCTV stills to suspects, any order |
| R03a The Tip Line | `tipline` | Link 3 tip-line callers to what they saw |
| T02 The Formula | `formula` | Place 3 equations in order |
| T02a The Drawer | `drawer` | Pick the item that proves the tear worked |
| S03 Choose the Target | `target` | Pick Cortaz from 3 files |
| A04 Cover-Up | `cover_up` | Pocket the casings / pour the gasoline / turn on the gas stove / light the candle |
| S01 The Lab | `build_lab` | Seat the ring component / run the cables / calibrate the portal |

A checklist beat completes one item per entry into the trigger
(`intro_runtime.py` v0.2: one per tick completed the whole list
in ~4 frames, before the player could do anything). Wrong puzzle
answers are rejected with feedback, never a fail — that is the
puzzle session's rule, not this director's.

### 2.5 The handoff flag — written before the report

`handoff_intro_to_trial1` completes S04, sets chapter 6, and
adds the `intro_complete` flag. In C++ the flag is written in
`AdvanceBeatInternal` BEFORE the beat report, when the beat is
ch. 5's last beat — not in `FinishChapter`. The order matters:
S04 is an autosave checkpoint beat, and the game mode fires the
autosave inside `OnBeatCompleted`; a flag written only in
`FinishChapter` (which runs after the report returns) would miss
the autosave. That is the audit-29 ordering, and it bites here
for a real reason: Trial 1's director reads `intro_complete` on
start (`trial1_runtime.py`), so a crash-and-resume from the S04
autosave without the flag would enter Trial 1 as if the player
had not come through the portal. The write is idempotent
(`TSet::Add`), so it sets once on either path; on the notify path
the same write lands before the autosave too, because the game
mode fires it after all the forwards. `FinishChapter` for ch. 5
only broadcasts — the flag is already on the save by then.

### 2.6 Shift beats — the portal moves no state

S04 is the intro's only shift beat, and its trigger carries no
ripple: the portal into Trial 1 leaves the timeline in S0 until
B11's snap-back moves it to S1. The director checks only the beat
id (`IsShiftBeat` / `GetShiftBeatId`); the timeline move is the
trials director's / time-travel manager's job, never this
director's. It never calls `JumpToAnchor`,
`RequestTimelineShift`, or `ApplyTimelineState`, and never writes
a timeline state. The two story-beat notes (I03, S04) are
messages only: I03's scripted loss is a line — the director says
plainly that Isabella is shot and it cannot be changed, not yet,
with no fail, no headache change, and no teleport — and the
time-travel manager's `TouchFixedPoint` is deliberately NOT called
for any intro beat.

### 2.7 The quest / trials / campaign split — there is none to keep

- **Quests:** no intro beat is a quest stage beat
  (`quest_beats.py` names no intro beat id), so no quest is
  accepted on entry, no quest stage advances with the chapter,
  and no quest completes with it. `EnterChapter` never calls
  `StartQuest`, and this director never touches `QuestsDone`.
  The game mode's `OnBeatCompleted` still forwards every intro
  beat to the quest director FIRST — a silent no-op there — so
  the order stays uniform.
- **Trials:** this director ends at S04. It never walks a Trial
  1 beat (B01–B12 are the trials director's), never sets the
  chapter to `"6"` (the trials director's `EnterTrial` does),
  and never loads the Trial 1 map. `FinishChapter` for ch. 5
  broadcasts next chapter `"6"` and next map
  `L_Trial1_Riverside2008`; level code enters it with
  `StartTrial("T1")`.
- **Campaign:** the campaign director tracks the 33 intro beats
  in its 214-beat order through `NotifyBeatCompleted` (the game
  mode's seventh forward, after this one) — it never walks them
  itself, and this director never re-reports a beat the campaign
  already marked. Completing all 33 intro beats leaves the
  campaign's current beat at B01 in ch. 6.

### 2.8 Completion — detection here, flag there, shift elsewhere

`IsChapterComplete` reads `CompletedBeats` (every beat of the
chain marked), never a flag — so a chapter finished by another
director is detected here the next time it is read. `IsIntroComplete`
is `IsChapterComplete("5")`: the check is the chapter detection,
not the `intro_complete` flag. When the last beat completes,
`FinishChapter` broadcasts `OnIntroChapterCompleted` (chapter +
next chapter + next map) and clears the active chapter; level code
enters the next chapter, which sets `CurrentChapter` then. That is
the same finish-and-shift-apart split as the hub / historic /
trials / anchor-chapter directors. `BeginPlay` resumes the first
started-but-unfinished chapter in runtime order (P, 1–5); a fresh
save resumes nothing.

## 3. Wiring

- Game mode: `StartIntroChapter` / `GetIntroDirector` use the
  `TActorIterator<AEchoIntroDirector>` finder pattern, like every
  other director finder. `OnBeatCompleted` forwards every
  completed beat to the intro director as its seventh forward —
  after the hub forward, before the campaign forward, before the
  autosave (`TriggerAutosaveForBeat`). The ordering is the
  audit-29 rule: the `intro_complete` flag is written before the
  report, so the S04 checkpoint autosave captures it.
- HUD: six `BlueprintImplementableEvent`s (`OnIntroChapterStarted`
  / `OnIntroBeatCompleted` / `OnIntroChapterCompleted` /
  `OnIntroChoiceMade` / `OnIntroStoryBeatNoted` /
  `OnIntroProgressChanged`), six progress getters
  (`GetIntroProgressChapterId` / `GetIntroProgressChapterName` /
  `GetIntroProgressBeatText` / `GetIntroProgressStageText` /
  `GetIntroProgressCompletedBeats` /
  `GetIntroProgressTotalBeats`), and the `HandleIntro*` handlers
  bound in `BindWorldActors`. The progress line reads "Beat 3 of
  7 — The Reveal" for ch. P (1-based, the way the widget shows
  it). No widget layout — the layout is a designer step.
- Campaign director: three stale comments updated (the intro
  chapters now have a C++ director; the campaign forward is the
  seventh). The campaign generator's `Intro` enum comment and
  `DisplayName` were updated the same way, and
  `EchoCampaignData.h` regenerated — the diff is comment-only.

## 4. Validation

`Content/Python/echo_kit/cpp_validate.py` gains
`validate_intro_director_classes()` (ECHO-CODE-32), registered in
`main()` after the campaign validator. It checks:

- The doc and the generator exist; the generator pins
  `EXPECTED_CHAPTERS = 6`, `EXPECTED_BEATS = 33`,
  `EXPECTED_CHOICE_EFFECTS = 10`, `EXPECTED_BEAT_NOTES = 2`,
  `EXPECTED_PUZZLE_BEATS = 5`, `EXPECTED_CHECKLIST_BEATS = 2`,
  `EXPECTED_SHIFT_BEATS = 1`, `EXPECTED_TONE_ONLY_DIALOGUE_BEATS
  = 6`, `EXPECTED_TIMED_BEATS = 2`, and calls
  `deepen` / `deepen3` / `deepen4.register()` first.
- The new classes: headers, sources, declarations (director +
  data + game mode + HUD).
- The split, by source inspection: the director never sets the
  chapter through the game mode, never jumps, never shifts the
  timeline, never starts a quest, never touches `QuestsDone` or
  a fixed point — and it does write `Save->CurrentChapter`
  directly on entry, does write `intro_complete` before the beat
  report, does resume with `GetBeatIndexFromSave(*Spec) > 0`,
  and does broadcast beat / chapter / progress.
- The wiring: game mode finder + start, the seventh forward in
  `OnBeatCompleted` (hub < intro < campaign < autosave), HUD
  binding + progress getters + events.
- Test hook 1: the generated table matches the Python directors
  field-for-field. The generated `.cpp` is parsed back (one block
  per chapter, one beat block per beat) and every field is compared
  against the live Python tables: every chapter's name / map /
  entry state / play-as / beat list / return chapter / return map
  / handoff, and every beat's id / chapter / name / objective /
  trigger / mechanic / map / on-start / on-done / checkpoint /
  reads-flags / checklist key + labels / puzzle key — plus the 10
  choice effects and the 2 beat notes. The pinned design tables
  (chapter names, play-as, puzzle / checklist keys, the handoff
  constant) are checked against the live triggers / constants /
  dialogue tables first, so a generator-side drift fails here too.
- Test hook 2: an intro chapter completion is detected from
  `CompletedBeats` only. Simulated in Python (a fresh save starts
  on P01; completing P01–P06 leaves P05 current and ch. P
  incomplete; completing all 7 leaves ch. P complete and the
  current beat I01; completing all 33 leaves the intro complete,
  the next chapter `"6"`, the next map
  `L_Trial1_Riverside2008`, and the `intro_complete` flag set —
  the same chain `handoff_intro_to_trial1` performs live), and
  checked in C++ by source inspection (`IsChapterComplete` is
  `GetBeatIndexFromSave(*Spec) < 0` with a save loaded;
  `IsIntroComplete` is `IsChapterComplete("5")`).
- The doc: what the piece owns, the exact Python rules, the
  trials / campaign split, and the not-yet-in-C++ list.
- The ticket is closed: no open ticket marker for this sprint
  may remain in `Source` or in the new doc.
- The audit-3 header/source pins move 59 → 61 (the four new
  files). The pairing / own-header-first / TODO-ticket /
  absolute-path checks for the new work ride on
  `validate_compile_readiness_audit` and
  `validate_banned_patterns`, which already cover `Source`
  repo-wide.

`cpp_validate.py` passes. `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py` still
pass unchanged (no Python director changed — the only Python
change in this sprint is the validator and the generator).

## 5. First compile (Hunter's laptop)

No C++ in this module has ever been compiled. On the laptop, with
UE 5.8 and the module open:

1. Compile the module. Fix whatever the compiler reports — start
   with the "Lines to check first" list below, then work through
   the errors in order (the first error is usually the real one;
   the rest are its echo).
2. Place one `AEchoIntroDirector` in the gala test level (next to
   the directors already there), with a save loaded. PIE, then
   `StartIntroChapter("P")` from the game mode: the HUD
   intro-progress line should read "Beat 1 of 7 — Red Carpet"
   and the chapter name "The Unveiling".
3. Walk ch. P: `AdvanceBeat` through P01–P05. P02 is a timed
   dialogue beat (10 s) — play it through the dialogue director
   (`PlayDialogue("P02")`); the intro director picks it up through
   `NotifyBeatCompleted` without re-setting any flag. At P05 the
   chapter finishes: `OnIntroChapterCompleted` fires with
   NextChapter `"1"` and NextMap `L_Intro_RiversHome`; the
   director goes idle.
4. Choices: in ch. P, `RecordIntroChoice("P02a", "announce")`
   sets `board_announce_now` and completes P02a; a tone-only beat
   (P05) refuses any tag and completes only via `AdvanceBeat`.
   In ch. 1, `RecordIntroChoice("I01a", "warn")` sets
   `driver_warned`, which R03 reads in ch. 2.
5. The scripted loss: `AdvanceBeat("I03")` in ch. 1 completes the
   beat and fires the "Scripted loss: … cannot be changed — not
   yet." note on `OnIntroStoryBeatNoted` with NO fail, NO headache
   change, and NO teleport.
6. The handoff: complete ch. 5 through S04. The save gains the
   `intro_complete` flag BEFORE the S04 checkpoint autosave fires
   (check the autosave slot: the flag is there), and
   `OnIntroChapterCompleted` fires with NextChapter `"6"` and
   NextMap `L_Trial1_Riverside2008`. Level code then calls
   `StartTrial("T1")`.
7. Resume: save mid-chapter (e.g. after P03), reload, PIE — the
   director resumes ch. P at P04 without level code calling
   `EnterChapter`. A fresh save resumes nothing.
8. Ch. 2's two maps: enter ch. 2, walk R01 at home, then load
   `L_Intro_Funeral` for R02 — `GetBeatMap("R02")` returns the
   funeral map, `GetChapterMap("2")` returns it too, and the
   director does not skip R02 when the map changes.

### Lines to check first

Ranked by how unsure manual review leaves them. Nothing here is
known-broken — nothing has ever been compiled, so every line is
unproven — but these are the ones where the UE API surface is
easiest to get wrong:

1. `EchoIntroData.cpp` (generated) — the `\u2014` / `\u2019`
   escapes in beat text: the generator writes them as C++
   `\u` escapes inside `TEXT("…")` string literals, which the
   compiler must decode. The validator's test hook 1 decodes
   them back and compares field-for-field (see §4), so a
   mismatch would fail validation before compile — but if the
   compiler rejects a `\u` escape in a `TEXT()` literal, the
   whole generated file fails at once.
2. `EchoIntroDirector.cpp` — `AdvanceBeatInternal`: the
   `Spec->ChapterId == FName(TEXT("5")) && BeatIndex ==
   Spec->Beats.Num() - 1` guard for the `intro_complete` write,
   placed before the already-complete check and before the beat
   report. If the guard is wrong, the flag lands late (the S04
   autosave misses it) or never.
3. `EchoIntroDirector.cpp` — `GetCurrentBeatProgressText`:
   `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
   em-dash literal in the format string (the generated data file
   already carries `\u` escapes for the same characters, so the
   encoding is consistent — but a format-string encoding slip
   would show here first).
4. `EchoHUD.cpp` — the six `AddDynamic` binds in
   `BindWorldActors`, especially `OnIntroChapterCompleted`
   (three `FName` parameters, matching
   `HandleIntroChapterCompleted`) and `OnIntroStoryBeatNoted`
   (`FName` + `FString`, matching `HandleIntroStoryBeatNoted`).
5. `EchoGameMode.cpp` — the seventh forward in
   `OnBeatCompleted`: `IntroDirector->NotifyBeatCompleted(BeatId)`
   placed after the hub forward and before the campaign forward
   and `TriggerAutosaveForBeat`. The ordering is the audit-29
   rule; a misplaced forward re-introduces the one-beat-behind
   autosave on the S04 flag write.
6. `EchoIntroDirector.h` — the six
   `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` declarations,
   especially `FOnIntroChapterCompleted` (three `FName` params)
   and `FOnIntroChoiceMade` (two `FName` + `FName` + `FString`):
   a parameter-count mismatch between the delegate and the
   `BlueprintImplementableEvent` of the same shape in
   `EchoHUD.h` is a compile error in the generated glue, not in
   either header.
7. `EchoIntroDirector.cpp` — `EnterChapter`: the
   `*FEchoTimelineData::StateToString(…)` dereferences inside
   `UE_LOG` (returns `FString`, verified in the header — but the
   log call is the only place this director calls it).
8. `EchoIntroData.h` — `FEchoIntroData::FindChapterForBeat`:
   the `for (const TPair<FName, FEchoIntroChapterSpec>& Pair :
   GetChapters())` iteration over a `const TMap&` and the
   `&Pair.Value` return (copied verbatim from the hub data's
   identical function, which is itself uncompiled).
9. `EchoIntroDirector.cpp` — `ResumeStartedChapter`: the
   `BeatIndex > 0` resume test (a chapter with zero beats
   complete is not resumed; a chapter with all beats complete
   has index -1 and is not resumed). A `>= 0` here would resume
   a fresh chapter and a finished one.
10. `EchoIntroDirector.cpp` — `RecordIntroChoice`: the
    `Save->Flags.Add(Effect->Flag)` before
    `AdvanceBeatInternal(BeatId, true)` — the flag must land
    before the beat report, so the autosave captures it. If the
    order were reversed, a crash-and-resume after the autosave
    would lose the choice's flag while keeping the beat.
11. `EchoIntroDirector.h` — `GetCurrentBeat()` and the other
    progress getters are `const` but read the save through
    `FindSaveGame()` (also `const`, via `GetWorld()` + `Cast`):
    a `const`-correctness slip anywhere in that chain is a
    compile error, not a runtime one.
12. `EchoIntroDirector.cpp` — `IsShiftBeat` /
    `GetShiftBeatId`: `Beat.Mechanic.StartsWith(TEXT("shift"))`
    on the generated `Mechanic` `FString` (the trigger kind,
    `"shift"` for S04 only). A mechanic string that merely
    contained `"shift"` would false-positive; the table has
    exactly one.

## 6. What is NOT yet in C++

- The UMG intro-progress widget layout itself (WBP_HUD panel) — a
  designer / laptop step. The hook is here: chapter name, beat
  text, stage text, counts, and all six events.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded.
- `M_SightOutline`, `P_Smoke`, `NS_Smoke`, `M_EnemyFall`, the 29
  MRQ preset assets, the 4 LevelSequence assets, the
  geometry-collection assets, `BP_Convoy` / `BP_RamCar` /
  helicopter meshes, the four tool .ogg files, the `M_ECHO_Mix`
  SoundMix asset, `M_RippleTear`, `NS_RotorWash`, and the
  `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, `WBP_PauseMenu`
  layouts.
- The companion marks (`intro_beats.py` `companions` — where
  Isabella, the robbers, the crew stand per beat) and the free
  lore / collectible triggers (`TRG_L01_News`, `TRG_C01_Photo`,
  …): level content, owned by `intro_levels.py` / the intro
  runtime's free-trigger tick — the director walks beats, not
  props.
- The A01 night drive vehicle (tag `ECHO.Vehicle.A01` — the drive
  is a scaffold that falls back to walking until the vehicle actor
  exists, built from the Chaos vehicle template on the laptop),
  the deduction-puzzle UI (the director carries the puzzle key;
  the datasets and the session live in `puzzles.py`), and the
  timed-dialogue sessions themselves (P02 10 s, T03 15 s — the
  dialogue director's).
- The epilogue runtime (JE.4–JE.9) — not intro, but the campaign
  order's tail; the intro director's last beat is S04.

Open decisions, NOT made here (carried from the task): Trial 1
night vs script 11 AM (`T1_LOOK` stays `"night"`), design-doc
Q1–Q10 (including J19.4's final shot and the save-Ava / Isabella
branching), the Miami High name, and the ending-lens gating
question (the intro director earns no lenses and decides nothing
about them). No 1939 Germany rescue content — not built, and not
to be built without Hunter's explicit call. Chapter names are
descriptive labels from `Docs/intro-plan.md`, not Hunter-approved
titles.
