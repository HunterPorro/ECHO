# ECHO C++ — the trials director (ECHO-CODE-27)

Code sprint 27, Nov 22, 2026. The first C++ trials director —
the last remaining chapter director: the anchor director
(sprint 25) owned anchor STATE, the quest director (sprint 24)
owned the quest chains, and the historic director (sprint 26)
owned the historic CHAPTERS — but no director owned a trial's
BEAT ORDER: enter Trial 2, walk T2B.1→T2B.12j beat by beat, make
the save-the-child-or-the-building choice at T2B.6, play the
live snap-back shift at T2B.11, and detect that the trial is
done. This sprint builds the director that drives the trial,
from a generated table of the same 7 trials, 169 beats, 68
choice effects, and 8 fail states the Python directors hold —
and wires the game mode to forward every completed beat to it,
and the HUD to show the trials progress.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 108 total commits (107 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 53 headers / 53
sources. No gameplay counts changed (a director + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests (57 hub + 40 historic), 634 quest beats, 332 historic
beats, 169 trial beats, 72 encounters, 14 weapons, 98 patrols,
29 cinematics, 16 set pieces, 54 anchors, 57 micro-ripples, 48
beat effects, 54 arrival beats, 258 dialogue beats, 520
dialogue choices, 520 QA cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_trials_data.py` | Generator: reads `trial1_beats.py` / `trials_beats.py` TRIALS / BEATS / FAIL_STATES / CHECKLISTS, `dialogue.py` CHOICE_EFFECTS, `trials_difficulty.py` DIFFICULTY, `game_state.py` CHAPTER_MAP + handoffs, `state_diffs.py` FULL_LADDER, `timeline_runtime.py` RIPPLE_SECONDS / RIPPLE_HEADACHE, `settings.py` T1_SHIFT_FRAMES / FPS (all AFTER `deepen` / `deepen3` / `deepen4.register()`), writes the C++ table |
| `Source/ECHO/Public/EchoTrialsData.h` + `Private/EchoTrialsData.cpp` | GENERATED table: 7 trials, 169 beats, 68 choice effects, 8 fail states (plain member assignment, like the quest / dialogue / anchor / historic tables) |
| `Source/ECHO/Public/EchoTrialsDirector.h` + `Private/EchoTrialsDirector.cpp` | `AEchoTrialsDirector`: enter / leave / advance / choice / fail / notify, live trial progress, completion detection + flag, progress hook |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `StartTrial` / `GetTrialsDirector` (the `TActorIterator` pattern, like `StartQuest`) + `OnBeatCompleted` forwards every completed beat to the trials director (after the historic director) |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | Trials-progress binding + getters (`GetTrialsProgressTrialName` / `GetTrialsProgressBeatText` / `GetTrialsProgressStageText` / counts) + forwarded events (`OnTrialStarted` / `OnTrialBeatCompleted` / `OnTrialCompleted` / `OnTrialChoiceMade` / `OnTrialBeatFailed` / `OnTrialsProgressChanged`) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_trials_director_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-27 marked done |

No new save fields. The save game is untouched — the director
reads `CompletedBeats`, `Flags`, and `TimelineState` off the
game mode's `CurrentSave` on every call, and writes only
`Flags` (choice flags, the open / completion / detour flags),
`TrialProgress` (the live trial counts), and headache (the
+5 fail cost, through `AddHeadache`) — and, through the game
mode, `CompletedBeats`.

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`trial1_beats.py` + `trials_beats.py` — 169 beats in 7 trials:
T1 (ch. 6): 20, T2 (6b): 30, T3 (6c): 29, T4: 24, T5: 22,
T6: 22, T7: 22. Per beat the table stores the id, trial,
chapter, name, objective, trigger, mechanic, on_start, and
on_done — plus the script ref (Trial 1 only), the checkpoint
location / yaw (every beat carries one — the fail-state
listener and level code use it as the restart point), the
flags the beat reads, and the checklist triggers / labels.
The generator asserts the chapter shape: the first beat is
the trial's arrival beat, the last beat is the aftermath beat
(B12a / T2B.12j / T3B.12j / T4B.7i / T5B.7i / T6B.7i /
T7B.7i), and there is exactly one shift beat per trial,
mid-chain (the reflection beats come after it). The trial
order is `trials_difficulty.py TRIALS` order (T1..T7), never
sorted.

`trials_beats.py TRIALS` / `game_state.py CHAPTER_MAP` — per
trial the chapter (6 / 6b / 6c / T4 / T5 / T6 / T7), the map
(`L_Trial1_Riverside2008` … `L_Trial7_CityHall`), the entry
state (S0 / S1 / S1a / S2 / S2a / S3 / S3a), who the player
plays as (T1 and T2 "Rivers (+Tyler, John)", T3 "Rivers",
T4–T7 "Death Squad operative (Unit 14)"), and the display
name ("Trial 1", "The Fire of '78", "The Councilman", "The
Judge", "The Family", "The Mayor"). Trial 4 has NO short
title anywhere in the Python — the table carries the
descriptive label "The Elevated Extension" from
`Docs/trials-plan.md` ("erase the 1960s Elevated extension"),
flagged as such, not as a Hunter-approved name.

`game_state.py` handoffs — per trial the return chapter, the
return map, and the return state (T1: 7 / L_Hub_Lakemont /
S1; T2: 6c / L_Trial3_Midtown1990s / S1a; T3: 7 /
L_Josh_Riverside / S1b; T4: 11b / L_Josh_Riverside / S2a; T5:
12 / L_Josh_FAR / S3; T6: 13c / L_Josh_Riverside / S3a; T7:
15 / L_Josh_Campus / S4), the open flag (T4–T7
`trialN_open`; T1 and T3 have none), the completion flag
(`trialN_complete`, plus `trials_2_3_complete` for T3), and
Trial 1's detour (chapter 6b, map
`L_Trial2_Riverside1978`, from beat B12). The generator
asserts the handoff from_beat is in the trial's chain, the
shift ripple is a `FULL_LADDER` step, and the shift ripple's
to-state matches the handoff's to_state. One difference to
note: T1's return map is `L_Hub_Lakemont` (the B11 snap-back
handoff, `TRIAL1_TO_S1`), while `CHAPTER_MAP` chapter 7
points at `L_Josh_Riverside` — the table carries the handoff
form, because the return is the handoff's, not the chapter
map's.

`dialogue.py CHOICE_EFFECTS` — 68 trial entries across 34
choice beats, AFTER `deepen.register()` / `deepen3.register()`
/ `deepen4.register()` (sprint 23/25 lesson: the register()
merges add data at import time — deepen4 merges the T2B.6
choice effects). Every choice beat has exactly two tags
(T2B.6: `save_child` / `save_building`); the generator
asserts that, and that the fourteen tone-only dialogue beats
(T2B.10a, T3B.3, T3B.7, T3B.7a, T3B.9a, T4B.2a, T4B.4, T5B.2a,
T5B.4, T6B.2a, T6B.4, T7B.2a, T7B.3, T3B.12) have NO entries
— T4B.4 is the only three-option dialogue beat
(bribe / threat / truth) and it has none either. Every trial
choice effect sets exactly one flag (T2B.6: `saved_child_1978`
/ `saved_building_1978`); the generator asserts every
`reads_flags` flag is set by some choice.

`trials_beats.py FAIL_STATES` — 8 entries (T2B.10c, T2B.10d,
T3B.10a, T4B.5b, T4B.5c, T5B.5b, T6B.5b, T7B.5b): the fail
text, the retry beat (always the beat itself), the world
reaction, and the cost (`("headache", 5)`). The generator
asserts every fail state retries from itself with that cost.
The Python `trials_runtime` never applies the cost (data-only,
validated by `echo_validate`) — the C++ applying it on
`FailBeat` is a deliberate, documented difference: the cost
is in the data, and a fail with no cost is a free retry.

`trials_beats.py CHECKLISTS` — 7 checklist beats, 18 items
(T2B.3: 3, T2B.8: 2, T3B.8: 3, T3B.10a: 3, T6B.5b: 3, T4B.3: 2,
T5B.3: 2). The generator asserts every checklist trigger id
exists in `TRIGGERS`, and every beat trigger exists too (189
triggers: 29 T1 + 160 T2–T7).

`trials_difficulty.py DIFFICULTY` — one entry per trial: the
hard part, the skill it tests, the beat a fail restarts from,
the worst-case resume checkpoint, and the retry cost in prose.
The generator runs `validate_trials_difficulty()` and pins the
seven entries.

The generator pins the counts (7 / 169 / 68 / 8 / 7 / 18) and
fails loudly if the Python directors add one — bump the pins
when that happens, the way the historic generator pins 40 /
332 / 90 / 45. The generated `.cpp` is pure ASCII: the only
non-ASCII characters in the trial tables are em dashes
(U+2014) and curly quotes / apostrophes, written as `\u`
escapes. The validator decodes the escapes and compares the
real strings (§4, test hook 1).

**Python inconsistency, flagged, not fixed here.**
`trials_runtime._advance_chapter` writes `"trial_%s_complete"
% cur.lower()` — `trial_t4_complete` — while the
`game_state.py` handoff methods write `trial4_complete`,
which is what `echo_validate` checks. The C++ mirrors the
handoff form (`trialN_complete`), because the handoff is the
form the rest of the game reads. If the Python runtime is
ever fixed to match, the C++ needs no change; if the handoff
is ever changed to match the runtime, the table does.

### 2.2 The trial walk is the beat chain, per trial

The Python directors have no separate stage list for a trial
either. A trial's beats ARE its stages, in order:
`trials_beats.next_beat` returns the first beat not in
`completed_beats` (Trial 1: `trial1_beats.beat_index`, the
same rule). The director mirrors that exactly: the current
beat is the first uncompleted beat of the active trial's
chain, derived from the save's `CompletedBeats` every time
it is read (`GetBeatIndexFromSave`). No new save field
remembers where a trial stands — a reload resumes at the
first uncompleted beat, and a beat completed by another
director is picked up the next time the beat is read. The
active trial id itself is runtime state only
(`trials_runtime STATE["chapter"]` is runtime-only too);
`BeginPlay` resumes the first started-but-unfinished trial
in T1..T7 order — a trial with at least one beat complete
and at least one still open. A fresh save resumes nothing;
level code calls `EnterTrial`. One trial at a time: if beats
of two trials are partial, the first in order wins, and
`EnterTrial` replaces it — level code enters exactly the
trial the player travelled to.

`EnterTrial` mirrors `trials_runtime._activate_chapter` (Trial
1: `trial1_runtime._reset` + the B12 handoff): the trial must
exist, a save must be loaded, the trial must not be complete,
and the current timeline state must be at or ahead of the
trial's entry state in story order (S0..S5) — never behind
it. A save ahead of the entry state keeps its live state (a
player arriving via a detour); a save behind it is refused —
the Python forwards through the diff then, but that move
belongs to the time-travel manager here, so this director
refuses instead and the log says to arrive through the
handoff. It sets the active trial and the trial's open flag
when it has one (`trial4_open` .. `trial7_open` — the
handoff methods' write, set directly on `Save->Flags`; the
anchor director's `MarkAnchorOpen` is NOT used here, it only
handles anchor ids, and trial flags are not anchors).
Entering a new trial replaces the active one. It does NOT
jump to the trial's map — level code calls `TravelToAnchor`
first, and this director never calls `JumpToAnchor` (the
validator checks that). It accepts NO quest — there is no
quest link (§2.5), so it never calls `StartQuest`.

`AdvanceBeat` mirrors `trials_runtime._complete` (Trial 1:
`trial1_runtime._finish_beat`): the beat must be the current
beat of the active trial — chain membership plus every
earlier beat complete. The beat reports to the game mode's
`OnBeatCompleted` (mark + autosave check, sprint 21/22 —
and the quest director's `NotifyBeatCompleted` picks it up
inside that call, a silent no-op for trial beats, §2.5),
`OnTrialBeatCompleted` fires, the live trial progress is
written to the save's `TrialProgress` map (§2.6), and when
the beat was the chain's last, the trial finishes
(`FinishTrial`, §2.6). Completing Trial 1's B12 also sets
`trials_2_3_open` — the detour flag
(`handoff_trial1_to_trials2`) — on the beat, not on entering
Trial 2, so a player who completes B12 and quits still has
the trials open.

`NotifyBeatCompleted` is the cross-director path: the game
mode's `OnBeatCompleted` forwards every completed beat here,
after the quest and historic directors. When the beat is the
active trial's current beat, the trial advances WITHOUT
re-reporting the beat (it is already marked — that is why
this was called). The normal case is a trial dialogue beat
played through the dialogue director: it reports the beat,
and this advances the trial. A re-entrancy guard
(`bReportingBeat`) covers the case where this director itself
reported the beat: the nested notification is skipped, and
the outer call does the broadcast and the finish check exactly
once — no double broadcast, no double completion. The beat's
state is checked BEFORE anything applies on both paths: an
already-complete beat refuses on the report path, and a beat
the save does not mark complete is a stale forward on the
notify path — so a stale forward never advances a trial for a
beat that never completed.

`LeaveTrial` clears the active trial with no save write (the
completed beats stand, so re-entering resumes at the first
uncompleted beat). The return shift is level code's job
(§2.6).

### 2.3 The choice — WHICH, not whether

`RecordTrialChoice` mirrors `dialogue.py CHOICE_EFFECTS` for
the trial beats. T2B.6 is the save choice — WHICH, not
whether: save the child (flag `saved_child_1978`) or save the
building (flag `saved_building_1978`). Both save one of them;
the trial outcome never changes — a choice sets a flag the
present remembers, never the trial's result. The other choice
beats have their own pairs (B03a: nod / look away —
`cop_nodded` / `cop_wary`; T3B.12's tone-only pick has no
entries, like the other thirteen). Every trial choice effect
sets exactly one flag — there are no NAME_None trial choice
effects, unlike the historic director's tone-only picks.

The choice's flag sets on the save, `OnTrialChoiceMade`
fires with the beat, the tag, the flag, and the follow-up
line, and the beat completes through `AdvanceBeat` (report +
broadcast + finish check). This is the path for level code
driving a choice WITHOUT the dialogue director. A beat played
through the dialogue director (game mode `PlayDialogue`)
already set the flag (`RecordDialoguePick`) and reported the
beat — this director picks it up through `NotifyBeatCompleted`
and advances without re-setting the flag or re-reporting the
beat. The flag Add is idempotent, so a choice recorded twice
(dialogue director, then this one) sets the flag once. A
tone-only beat (fourteen of them, incl. three-option T4B.4)
has no entries, so any tag for it refuses here and level code
completes it with `AdvanceBeat` instead.

### 2.4 The fail states — a retry, never a death

`FailBeat` mirrors `trials_beats.py FAIL_STATES` — the eight
deepening-6 gameplay beats. The beat must be the current beat
of the active trial and have a fail state. The beat is NOT
marked complete (it stays the current beat — a retry, never a
death), the fail's headache cost (+5) applies to the save
through `AddHeadache`, and `OnTrialBeatFailed` fires with the
retry beat (always the beat itself) and the world reaction
(the consequence string — what the world does about the fail).
The player teleport to the beat's checkpoint is level code's
job (`GetBeatCheckpointLocation` / `GetBeatCheckpointYaw` —
every trial beat carries a checkpoint in the table).

Trial 1's fail path is NOT here: the blend-spotted / too-much-
noise replay goes through the existing fail-state listener
(ECHO-CODE-7) — this director does not rebuild it; it only
exposes the checkpoint so the listener / level code can
teleport the player there. `FailBeat` is the deepening-6 fail
states only.

### 2.5 The quest / historic-director split — there is none to keep

This is the one split the next sprint must not blur, so it is
stated here in full:

- **There is NO quest link.** Zero overlap between the 634
  quest-stage beats (quest + historic) and the 169 trial
  beats — verified live against the Python directors. No
  trial beat is a quest stage beat, so no quest is accepted
  on entry, no quest stage advances with the trial, and no
  quest completes with it. `EnterTrial` never calls
  `StartQuest`, and this director never touches `QuestsDone`.
  The validator enforces both by source inspection
  (`StartQuest` and `QuestsDone` must not appear in
  `EchoTrialsDirector.cpp` at all).
- **The trials director owns BEAT ORDER, completion DETECTION,
  and the completion FLAG.** Unlike the historic director,
  whose flag the quest director writes (§2.5 of
  `cpp-historic-director.md`), there is no director that could
  write a trial's flag — so this one writes it itself in
  `FinishTrial` (`trialN_complete`, plus
  `trials_2_3_complete` for T3). `IsTrialComplete` reads
  `CompletedBeats` (every beat of the chain marked —
  `next_beat` is None), never the flag, so a trial finished by
  another director is detected here.
- **One beat, one report, three readers.** Every beat this
  director completes goes through the game mode's
  `OnBeatCompleted`, which forwards it to the quest director
  FIRST, then the historic director, then this director. The
  quest and historic directors are silent no-ops for a trial
  beat; the forward is kept so the wiring stays uniform across
  directors. A trial dialogue beat played through the dialogue
  director is the same path in reverse: the dialogue director
  reports the beat, the game mode forwards it, and this
  director advances without re-reporting.
- **The historic director is not in the trial path at all.**
  Trials and historic chapters are different chapter types
  (ch. 6/6b/6c/T4–T7 vs H1..H40) with different chains, and a
  beat id belongs to at most one of them — `FindTrialForBeat`
  and the historic `FindChapterForBeat` never both match.

### 2.6 Completion — detection here, flag here, shift elsewhere, progress live

When the last beat completes, `FinishTrial` writes the
completion flag (`CompleteFlag`, plus `ExtraCompleteFlags` —
`trials_2_3_complete` for Trial 3) to the save, broadcasts
`OnTrialCompleted` (trial + chapter + return chapter + return
map), and clears the active trial. The flag lands BEFORE the
broadcast, so a listener reading the save on
`OnTrialCompleted` sees the trial complete.

`FinishTrial` does NOT set the chapter or load the return map
— the return shift is level code's job (game mode `SetChapter`
+ the loader, using `GetReturnChapter` / `GetReturnMap` /
`GetReturnState`). The Python `_advance_chapter` returns the
map for the caller to load; setting the chapter without
loading the map would leave the player in the trial map with
the wrong chapter — inconsistent — so the C++ keeps the
finish and the shift apart, and the split is stated here, not
silent. The same split as the historic director's
`FinishChapter` (sprint 26).

The live progress is the save converter's rule, applied live
(`save_convert.py derive_trial_progress`): Trial 1 counts only
the base beats (`^B\d{2}$` — B01..B12, twelve at most; the
suffixed beats B01a / B12a do NOT count), Trials 2–7 count
every beat with their prefix (`^TnB\.`). `GetTrialProgress`
counts from `CompletedBeats` with `FEchoTrialsData::
IsBeatOfTrial` every time it is read; `UpdateTrialProgressOnSave`
writes all seven counts into the save's `TrialProgress` map
after every beat completion, so the map stays live. The
director owns the live count; it does not duplicate the
converter's derivation — the rule is one rule, applied live
here and at conversion there. The HUD completed count is
different on purpose: `GetCompletedBeatCount` counts every
beat of the chain (including Trial 1's suffixed beats), because
the widget shows "12 of 20", not the save rule's "12 of 12".

### 2.7 The shift — data here, move elsewhere

The shift beat (B11, T2B.11, T3B.10, T4B.6, T5B.6, T6B.6,
T7B.6) sits MID-chain — the reflection beats come after it —
and its timeline move is the time-travel manager's job, never
this director's. `AdvanceBeat` on a shift beat marks the beat
and moves to the next one; it does NOT move the timeline
state. Level code drives the shift through the manager
(`TravelToAnchor` / the shift call) using `GetShiftBeatId` /
`GetShiftRippleFrom` / `GetShiftRippleTo` / `GetShiftSeconds`,
and the manager owns the shift headache. Every shift ripple
is a consecutive `FULL_LADDER` step (S0→S1, S1→S1a, S1a→S1b,
S2→S2a, S2a→S3, S3→S3a, S3a→S4) — the generator asserts that,
and that the ripple's to-state matches the handoff's
to_state. The shift takes 12 seconds for Trials 2–7
(`timeline_runtime RIPPLE_SECONDS`) and 11 seconds for Trial
1 (`settings T1_SHIFT_FRAMES` 264 / FPS 24) — the table
carries both, and the director exposes them as data.

One pre-existing mismatch, stated plainly: the Python ripple
contract charges +25 headache (`timeline_runtime
RIPPLE_HEADACHE`), but the C++ time-travel manager's
`HeadachePerShift` is 10.0f. The director exposes
`GetShiftHeadacheCost` (25.0) so the mismatch is visible, and
never adds headache for a shift beat itself — so the cost is
never applied twice. Fixing the manager's value is a
time-travel-manager decision, not this sprint's.

Trial 1 has TWO exits, and the table carries both: the return
(chapter 7, `L_Hub_Lakemont`, S1 — the B11 snap-back handoff,
`TRIAL1_TO_S1`) and the detour (chapter 6b,
`L_Trial2_Riverside1978` — the B12 aftermath branch,
`TRIAL1_TO_TRIALS2`, which opens Trials 2–3). The detour is
exposed separately (`GetDetourChapter` / `GetDetourMap` /
`GetDetourFromBeat`); level code chooses which exit to take.
The B12 completion sets `trials_2_3_open` (§2.2) either way.

## 3. Wiring

| Piece | Call |
|---|---|
| Level code | `AEchoGameMode::StartTrial(TrialId)` → `TActorIterator` finds the placed `AEchoTrialsDirector` → `EnterTrial` (same shape as `StartQuest`); travel to the trial map first with `TravelToAnchor` |
| Level code | `AEchoTrialsDirector::AdvanceBeat(BeatId)` when the beat's gameplay completes (trigger walk, hold, checklist, sight, collectible, puzzle, stealth, getaway — the director checks only the beat id; the mechanic string on the beat tells level code what completes it) |
| Level code | `AEchoTrialsDirector::RecordTrialChoice(BeatId, Tag)` for a choice beat driven without the dialogue director; `AEchoGameMode::PlayDialogue(BeatId)` for one driven through the dialogue director (the flag + report come from there, this director picks the beat up through `NotifyBeatCompleted`) |
| Level code | `AEchoTrialsDirector::FailBeat(BeatId)` when a deepening-6 gameplay beat fails (retry, +5 headache, beat stays current); Trial 1 stealth-beat replay goes through the fail-state listener, not here |
| Level code | The shift beat's timeline move and the return shift through the time-travel manager (using `GetShiftBeatId` / `GetShiftRippleFrom` / `GetShiftRippleTo` / `GetShiftSeconds` and `GetReturnChapter` / `GetReturnMap` / `GetReturnState`); the detour through `GetDetourChapter` / `GetDetourMap` |
| Other directors | `AEchoGameMode::OnBeatCompleted` forwards every completed beat to the placed trials director's `NotifyBeatCompleted` (after the quest and historic directors) — a trial dialogue beat completes the trial through this path |
| Game mode | `AEchoGameMode::GetTrialsDirector()` for level code and the HUD |
| HUD | Binds the placed trials director in `BindWorldActors` (re-tried in `Tick` while unbound, like the quest / anchor / historic directors) and forwards the six events as `BlueprintImplementableEvent`s, plus `OnTrialsProgressChanged` on every progress change |
| Widget | `AEchoHUD::GetTrialsProgressTrialName()` / `GetTrialsProgressBeatText()` / `GetTrialsProgressStageText()` / `GetTrialsProgressCompletedBeats()` / `GetTrialsProgressTotalBeats()` for the trials-progress panel; `GetTrialsDirector()` for `EnterTrial` / `AdvanceBeat` / `RecordTrialChoice` / `FailBeat` |
| Save | `Flags.Add` on choice flags, open / completion / detour flags; `TrialProgress` written after every beat completion; headache +5 on a fail (through `AddHeadache`); `CompletedBeats` is the trial memory (written by the game mode's `OnBeatCompleted`) |

The game mode's `CurrentSave` is the state source: the
director reads `TimelineState`, `CompletedBeats`, and `Flags`
off it on every call — nothing is cached on the director
except the active trial id, so a save loaded after the
director starts is picked up immediately (except the active
trial itself, which `BeginPlay` resumes from the save).

## 4. Validation

`cpp_validate.py` gains `validate_trials_director_classes()`,
hooked into `main()` after the sprint-26 section. It checks:

- The files, the class / struct / delegate declarations, and
  the generator pins (7 / 169 / 68 / 8 / 7 / 18, the three
  `register()` calls, the chapter / handoff / ladder
  agreement).
- The director's behaviour by source inspection: the enter
  gate (timeline-state index at or ahead of the entry state,
  the done refusal), the open-flag write (direct
  `Save->Flags.Add`, NOT `MarkAnchorOpen`), the detour flag
  on B12, the beat rule (chain membership + earlier beats
  complete), the choice flag, the fail rule (beat not marked,
  +5 headache, broadcast), the report (`ReportBeatCompleted`
  → `GameMode->OnBeatCompleted`), the re-entrancy guard
  (`bReportingBeat`), the finish check
  (`GetBeatIndexFromSave(*Spec) < 0`), the completion-flag
  write in `FinishTrial`, the live-progress write
  (`UpdateTrialProgressOnSave` → `Save->TrialProgress`), the
  resume in `BeginPlay`, and the deliberate negatives — no
  `StartQuest`, no `QuestsDone`, no `JumpToAnchor`, no
  `SetChapter` anywhere in the director.
- The wiring: game mode (`StartTrial` / `GetTrialsDirector`,
  `TActorIterator`, `EnterTrial`, `OnBeatCompleted` →
  `NotifyBeatCompleted` after the historic director), HUD
  (binding, progress getters, events).
- **Test hook 1 — the generated table matches the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per trial, one sub-block per beat, one block
  per choice effect, one block per fail state; the `\u`
  escapes are decoded first) and every field is compared
  against the live Python tables: every trial's chapter / map
  / entry state / play-as / return chapter / map / state /
  open flag / complete flag / extra flags / detour / shift
  beat / ripple / seconds / headache / difficulty, every
  beat's id / name / objective / trigger / mechanic / on_start
  / on_done / script ref / checkpoint / reads_flags /
  checklist (in order), every choice's tag / flag / followup
  (68), and every fail state's fail / retry / consequence /
  cost (8). The trial order must be T1..T7.
- **Test hook 2 — a trial completion is detected from
  CompletedBeats only.** Simulated in Python (complete every
  T2 beat; `next_beat` is None; the handoff sets
  `trial2_complete` + chapter 6c + state S1a; T2B.6
  `save_child` sets `saved_child_1978`; the trial-progress
  rule counts T1 at 12 max vs T2 at all 30) and checked in C++
  by source inspection (`IsTrialComplete` reads
  `CompletedBeats`, never the flag; `FinishTrial` writes the
  flag; the director never calls `StartQuest` and never
  touches `QuestsDone`).
- The doc pins (7, 169, 68, 8, `ECHO-CODE-27`, the method
  names, `saved_child_1978`, `saved_building_1978`,
  `trial2_complete`, `IsTrialComplete`,
  `GetCurrentBeatProgressText`, `WBP_HUD`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-27)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes trial beats through
the Python directors, and no C++ trial state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 108 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-27
   addition to the consolidated first-compile list in
   `Docs/cpp-beat-hook-audit2.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the trials director: place an
   `AEchoTrialsDirector` in the hub level, load a save at S0
   with no trial beats — `GetAvailableTrials()` must list
   only T1 and the HUD progress panel must be empty (no trial
   active). Call `StartTrial("T1")` — the HUD must show
   "Trial 1" with "Beat 1 of 20 — Arrival". Call
   `AdvanceBeat("B01")` — the save's `CompletedBeats` must
   contain it, `TrialProgress["T1"]` must read 1, and the
   progress must read "Beat 2 of 20 — The Portal Dies". Call
   `AdvanceBeat("B03")` out of order — it must refuse and
   change nothing. Advance to B03a and call
   `RecordTrialChoice("B03a", "nod")` — the save's `Flags`
   must contain `cop_nodded` and NOT `cop_wary`, and the beat
   must be complete. Advance to B11 (the shift beat) and call
   `AdvanceBeat("B11")` — the beat must complete and the
   trial must move on, but the timeline state must NOT have
   changed (the shift is the manager's job). Advance B12 —
   the save's `Flags` must contain `trials_2_3_open`, and
   `GetAvailableTrials()` must now list T2. Complete B12a —
   the save's `Flags` must contain `trial1_complete`,
   `OnTrialCompleted` must fire with (T1, 6, 7,
   L_Hub_Lakemont), and `TrialProgress["T1"]` must read 12
   (not 20 — the suffixed beats do not count). Call
   `EnterTrial("T1")` again — it must refuse (complete). Call
   `EnterTrial("T99")` — it must refuse (unknown). Load a
   save at S1 with B12a complete and call `StartTrial("T2")`
   — the HUD must show "The Fire of '78" with "Beat 1 of 30
   — Arrival, Riverside 1978". Advance to T2B.6 and call
   `RecordTrialChoice("T2B.6", "save_child")` — the save's
   `Flags` must contain `saved_child_1978` and NOT
   `saved_building_1978`. Advance to T2B.10c and call
   `FailBeat("T2B.10c")` — the beat must stay the current
   beat, headache must rise by 5, and `OnTrialBeatFailed`
   must fire with the retry beat T2B.10c. Call
   `RecordTrialChoice("T2B.10a", "calm")` — it must refuse
   (tone-only beat). Complete all 30 T2 beats —
   `trial2_complete` must be set, `TrialProgress["T2"]` must
   read 30, and `GetAvailableTrials()` must list T3.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoTrialsData.h` — `FindTrialForBeat` iterating a
   `static const TMap` by value (`for (const auto& Pair :
   Trials)`) and returning a pointer into a `static TMap`
   value.** The same shape as the anchor data's
   `FindMicroRipple` (sprint 25 #1, still open) and the
   historic data's `FindChapterForBeat` (sprint 26 #3, still
   open) — the tables are built once and never appended to
   after, so in practice the pointers stay valid; confirm
   anyway.
2. **`EchoTrialsData.cpp` — `static const TArray<FName>
   Order = { FName(TEXT(...)), ... }` in
   `GetTrialOrder`.** A static local `TArray` built from an
   initializer list — the same shape as the `CheckpointBeats`
   static `TSet` in `EchoGameMode.cpp` (audit2 §4 #7, still
   open) and the quest / historic orders (sprint 24 #2 /
   sprint 26 #2, still open). If UBT rejects it, build the
   order with `Order.Add(...)` calls.
3. **`EchoTrialsDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_FourParams` with an `FString` parameter
   (`FOnTrialChoiceMade`, `FOnTrialCompleted`).** Dynamic
   delegates with `FString` params are standard, and the
   historic director already has one (sprint 26 #4, still
   open) — confirm UHT accepts the arity and the `FString`
   here too.
4. **`EchoTrialsDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_ThreeParams` with two `int32` parameters
   (`FOnTrialsProgressChanged`) and one with two `FName`s
   and an `FString` (`FOnTrialBeatFailed`).** The first
   three-param delegate in the module with two ints was the
   historic progress one (sprint 26 #5, still open) — confirm
   UHT accepts both shapes here.
5. **`EchoTrialsDirector.cpp` — `FString::Printf(TEXT("Beat
   %d of %d — %s"), BeatIndex + 1, Spec->Beats.Num(),
   *Spec->Beats[BeatIndex].Name)` in
   `GetCurrentBeatProgressText`.** `Beats.Num()` returns
   `int32`, matching `%d`; the em dash is a literal in the
   format string, the same shape as the historic director's
   (sprint 26 #7, still open) — confirm the literal survives
   the source encoding (the file is UTF-8, like the rest of
   the module).
6. **`EchoTrialsDirector.cpp` — `IsTrialComplete` calling
   `GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() !=
   nullptr`.** `GetBeatIndexFromSave` returns -1 both when
   the chain is finished AND when no save is loaded, so the
   second check is what distinguishes the two — confirm the
   double `FindSaveGame()` call (once inside
   `GetBeatIndexFromSave`, once here) is not flagged, and
   that the `-1` reading is right in both cases.
7. **`EchoTrialsDirector.cpp` — `Save->Flags.Add(TEXT("trials_2_3_open"))`
   in `AdvanceBeatInternal`.** A raw `TEXT()` literal added
   to the flags set, instead of the spec's `OpenFlag` field
   (Trial 2's `OpenFlag` IS `trials_2_3_open`, but the detour
   flag is set on the B12 beat, not on entering Trial 2 —
   the spec field is the enter flag). Confirm the literal
   matches the table's `OpenFlag` for T2 and that the
   duplication is intentional, not a drift risk.
8. **`EchoTrialsDirector.h` — `GetBeatIndexFromSave(const
   FEchoTrialSpec& Spec) const` taking a generated-table
   struct by const reference.** Passing a plain (non-
   `USTRUCT`) struct by const reference into a director
   method — the quest director passes its `USTRUCT` spec the
   same way (sprint 24 #8, still open) and the historic
   director its plain struct (sprint 26 #11, still open);
   confirm no UHT complaint about the plain-struct type here.
9. **`EchoTrialsData.h` — a generated header with four plain
   `struct`s (no `USTRUCT`/`UCLASS`) that includes only
   `CoreMinimal.h` plus `EchoTimelineTypes.h`.** Same shape
   as the anchor / historic data headers (sprint 9 #11 /
   sprint 25 #12 / sprint 26 #12, still open) — confirm UHT
   is happy with it.
10. **`EchoGameMode.cpp` — `OnBeatCompleted` now calls
    `GetTrialsDirector()` on every beat completion, after
    `GetQuestDirector()` and `GetHistoricDirector()`.** Three
    `TActorIterator` scans per beat — the same cost as the
    quest scan alone (sprint 24 #6, still open) — but confirm
    no re-entrancy surprise: `NotifyBeatCompleted` can
    broadcast `OnTrialCompleted` and write the completion
    flag while `OnBeatCompleted` is still on the stack. The
    `bReportingBeat` guard covers the director's own report;
    confirm the broadcast itself is safe mid-`OnBeatCompleted`.
11. **`EchoHUD.cpp` — `GetTrialsProgressCompletedBeats` /
    `GetTrialsProgressTotalBeats` calling
    `CachedTrialsDirector->GetActiveTrialId()` inside the
    getter.** A chained call on the cached director pointer
    with a null check one line above — the same shape as the
    historic getters (sprint 26 #10, still open); confirm no
    UHT complaint about the call chain in a `BlueprintPure`
    getter.
12. **`EchoTrialsDirector.cpp` — `FindSaveGame` / `FindGameMode`
    using `Cast` on `World->GetAuthGameMode()`.** The same
    shape as the historic director's (sprint 26 #8, still
    open) — confirm the includes resolve (`EchoGameMode.h`
    for the cast, `EchoSaveGame.h` for `CurrentSave`).

## 6. What is NOT yet in C++

- The UMG trials-progress widget layout itself (the WBP_HUD
  trials-progress panel) — a designer / laptop step. The HUD
  exposes the progress (trial name + beat text + stage text +
  completed / total counts) and forwards the six trial events;
  the widget binds to those. No widget exists yet to show them.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
- The C++ anchor-chapter (A2/A3/A4) directors exist now (code
  sprint 28 — see `Docs/cpp-anchor-chapter-director.md`). This
  director owns the TRIALS (T1..T7 beat order, choices, fail
  states, live progress, completion detection + flag); the
  anchor chapters are walked by their own director.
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
1939 Germany content. Trials 2–7 targets remain the inventions
flagged in `Docs/trials-plan.md` as NOT Hunter-approved
(fictional Lakemont figures only, never real people; no trial
touches a fixed point) — this sprint mirrors the data exactly
and invents no new trial content. Trial 4's display name ("The
Elevated Extension") is a descriptive label from
`trials-plan.md`, not a Hunter-approved title. No Unreal run,
PIE, MRQ render, or in-engine screenshot. No push (no git auth
on this VM). No bundle built or uploaded — that needs Hunter's go.
