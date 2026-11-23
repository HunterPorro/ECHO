# ECHO C++ — the hub director (ECHO-CODE-30)

The hub director is the C++ owner of the hub chapters: the Josh arc
(ch. 7–19 + E, 18 chapters, 155 beats) and the Rivers interludes
(RV1–RV7, 7 chapters, 52 beats) — 25 chapters, 207 beats in all. It
is the last chapter family to get a C++ director: prologue (sprint
23, dialogue), quests (24), anchors (25), historic (26), trials
(27), anchor chapters (28) all have one already.

Status: written and validator-checked, **NOT compiled** — no Unreal toolchain on this VM, so no C++ in this module has ever been
compiled anywhere. First compile happens on Hunter's laptop (see
§5). After this sprint the module is 57 headers / 57 sources, 111
local commits (110 + this sprint).

The hub director walks a chapter beat by beat, records hub dialogue
choices (every hub choice effect sets exactly one flag), applies the
eight beat effects (six Rivers recording flags, the field-rig flag,
one +25 headache), derives and writes the earned ending lenses, and
detects chapter completion from `CompletedBeats` only. It never
touches a quest, never jumps in time, and never calls the
time-travel manager's `TouchFixedPoint` — the shift beats' ripples
and the J15.4 fixed point are other systems' jobs (see §2.6).

## 1. Files

| File | What it is |
| --- | --- |
| `Source/ECHO/Public/EchoHubData.h` / `Source/ECHO/Private/EchoHubData.cpp` | Generated data: 25 chapters, 207 beats, 129 choice effects, 8 beat effects, 4 beat notes, 24 ending lenses, 40 historic-save flags. Regenerate with `Kit/tools/gen_hub_data.py` — never hand-edit. |
| `Source/ECHO/Public/EchoHubDirector.h` / `Source/ECHO/Private/EchoHubDirector.cpp` | `AEchoHubDirector`: chapter entry, beat-walking, choices, beat effects, ending lenses, completion detection. |
| `Kit/tools/gen_hub_data.py` | The generator. Reads `josh_beats`, `rivers_beats`, `dialogue`, `epilogue`, `quest_beats`, `historic_beats` after `deepen`/`deepen3`/`deepen4.register()`, and parses `CHAPTER_ORDER` / `CHAPTER_NAMES` out of `josh_runtime.py` / `rivers_runtime.py` source text (never imports the runtimes — they import `unreal`). Asserts every pin in §2 before writing. |
| `Source/ECHO/Public/EchoGameMode.h` / `Source/ECHO/Private/EchoGameMode.cpp` | `StartHubChapter` / `GetHubDirector` (TActorIterator finder), and the fifth forward in `OnBeatCompleted`. |
| `Source/ECHO/Public/EchoHUD.h` / `Source/ECHO/Private/EchoHUD.cpp` | Hub-progress getters (`GetHubProgressChapterName` / `GetHubProgressBeatText` / `GetHubProgressStageText` / counts), eight `BlueprintImplementableEvent`s, `HandleHub*` handlers, binding in `BindWorldActors`. |

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`Kit/tools/gen_hub_data.py` (same pattern as
`gen_anchor_chapter_data.py`) reads the live Python tables and
asserts, before writing a line:

- 18 Josh chapters / 155 beats, 7 Rivers chapters / 52 beats, 207
  beats total. Josh per-chapter beats: 7:10, 8:12, 9:9, 9b:7, 10:12,
  11:9, 11b:8, 12:8, 13:9, 13b:9, 13c:10, 14:8, 15:7, 16:8, 17:9,
  18:8, 19:7, E:5. Rivers: RV1–RV4: 7 each, RV5–RV7: 8 each.
- 129 choice effects (Josh 113 on 56 beats, Rivers 16 on 8 beats);
  every hub choice effect sets exactly one flag.
- 8 beat effects, 4 beat notes, 24 ending lenses, 40 historic-save
  flags, 18 checklist beats / 49 checklist items (Josh only — Rivers
  has no checklist).
- Zero overlap between the 207 hub beat ids and the 302 quest-beat
  ids or the 332 historic-beat ids — so there is NO quest link
  (§2.8).
- Every `reads_flags` entry is set by some choice; every
  lens-rule flag is in `CHOICE_EFFECTS`; every Rivers chapter's last
  beat has mechanic `"shift"`; J13.3's three tags all set the same
  flag (`knife_standoff_survived`).
- Chapter names come from `Docs/josh-arc-plan.md` (Josh, descriptive
  labels — **not Hunter-approved titles**) and
  `rivers_runtime.py` `CHAPTER_NAMES` (Rivers, asserted equal to the
  doc's names).

The Josh chapters:

| Ch. | Name | Map | Entry | Play-as | Beats |
| --- | --- | --- | --- | --- | --- |
| 7 | Two Worlds | L_Josh_Riverside | S1 | Josh | 10 |
| 8 | Interlude: The Squad | L_Josh_Riverside | S2 | Death Squad operative (Unit 14) | 12 |
| 9 | Strangers | L_Josh_Riverside | S2 | Josh | 9 |
| 9b | Ruins of Riverside | L_Josh_Riverside | S2 | Josh (+Dylan, Charlie, Ava) | 7 |
| 10 | Code Red Convoy | L_Josh_Riverside | S2 | Death Squad driver (Unit 14) | 12 |
| 11 | The Plan | L_Josh_Sewers | S2 | Josh & friends | 9 |
| 11b | The Severed Line | L_Josh_Riverside | S2 | Josh (+Dylan) | 8 |
| 12 | Recruited | L_Josh_FAR | S3 | Josh | 8 |
| 13 | Breach | L_Josh_FAR | S3 | Josh | 9 |
| 13b | The Tether | L_Josh_FAR | S3 | Josh | 9 |
| 13c | No Place Like Home | L_Josh_Riverside | S3 | Josh | 10 |
| 14 | March on Rivers | L_Josh_Sewers | S3a | Josh | 8 |
| 15 | Eyes in the Sky | L_Josh_Campus | S3a | Josh (+Ava on comms) | 7 |
| 16 | The Spider + the glass elevator | L_Josh_Campus | S4 | Josh | 8 |
| 17 | Remember | L_Josh_Campus | S4 | Josh | 9 |
| 18 | Miami, 1989 | L_Miami1989 | S5 | Josh, Charlie, Dylan | 8 |
| 19 | Miami High | L_Miami1989 | S5 | Josh | 7 |
| E | Echo | L_Prologue_Gala | S5 | Josh (Dr. Joshua) | 5 |

Ch. E in this table is JE.1, JE.1a, JE.1b, JE.2, JE.3 only —
epilogue beats JE.4–JE.9 (`epilogue.py` `EPILOGUE_BEATS`) belong to
the epilogue runtime, NOT the hub director.

The Rivers chapters:

| Ch. | Name | Map | Entry | Unlocks at | Return | Beats |
| --- | --- | --- | --- | --- | --- | --- |
| RV1 | The Founder | L_Rivers_Office | S2 | Josh ch. 8 | ch. 8 / L_Josh_Riverside | 7 |
| RV2 | The City | L_Rivers_Office | S3 | Josh ch. 12 | ch. 12 / L_Josh_FAR | 7 |
| RV3 | The Ambush | L_Anchor_RobberyNight | S0 | Josh ch. 15 | ch. 15 / L_Josh_Campus | 7 |
| RV4 | The Letter | L_Intro_Lab | S5 | Josh ch. 19 | ch. 19 / L_Miami1989 | 7 |
| RV5 | The Crackdown | L_Rivers_Office | S4 | Josh ch. 16 | ch. 16 / L_Josh_Campus | 8 |
| RV6 | The Last Order | L_Rivers_Office | S4 | Josh ch. 17 | ch. 17 / L_Josh_Campus | 8 |
| RV7 | The Ledger | L_Rivers_Office | S4 | Josh ch. 18 | ch. 18 / L_Miami1989 | 8 |

A Josh chapter's `ReturnChapter` / `ReturnMap` is the NEXT Josh
chapter and its map (E has none — the campaign ends). A Rivers
chapter's `ReturnChapter` / `ReturnMap` is its unlock chapter and
its map — the interlude returns Josh to where he was.

### 2.2 The chapter walk is the beat chain, per chapter

`EnterChapter` / `AdvanceBeat` / `NotifyBeatCompleted` follow the
anchor-chapter director's shape exactly (same
`AdvanceBeatInternal(BeatId, bReportBeat)` funnel):

- **Josh entry gate** (`josh_runtime._activate_chapter`): the live
  state must be at or ahead of the chapter's entry state in timeline
  order (S0, S1, S1a, S1b, S2, S2a, S3, S3a, S4, S5), never behind.
  A live state AHEAD of the entry state is kept, never reset
  backwards — the Trials 2–3 detour arrives at ch. 7 in S1b, ahead
  of S1. Entry writes `Save->CurrentChapter` directly onto the save
  — NOT through the game mode's `SetChapter`, which resets the
  headache meter to 0, and Python never resets headache on chapter
  entry.
- **Rivers entry gate** (`rivers_runtime._unlocked`): Josh must have
  reached the unlock chapter (`HasReachedChapter` — the save's
  chapter at or past it in `CHAPTERS` order, trials included), AND
  travel must be unlocked (the field rig, or the current chapter in
  13b..19/E — the anchor director's `IsTravelUnlocked`, consulted
  when one is placed, else the identical computation). The entry
  state is era data only, never a gate: RV3 is S0, entered from
  ch. 15 in S3a. Entry writes `rivers_<id>_open` directly onto the
  save and leaves `CurrentChapter` alone — Josh stays on the chapter
  that unlocked the interlude.
- **The current beat** is the first beat of the chapter not in
  `CompletedBeats` (`josh_beats.next_beat` /
  `rivers_beats.next_beat`). `AdvanceBeat` refuses a beat that is
  not the current beat, a beat from another chapter's chain, and an
  already-complete beat; `NotifyBeatCompleted` ignores a beat the
  save does not mark complete (a stale forward) and a beat from no
  hub chapter, silently.
- **Finish** does NOT set the chapter or load a map — same
  finish-and-shift-apart split as the historic / trials /
  anchor-chapter directors. Python's `_advance_chapter`
  auto-advances; C++ broadcasts `OnHubChapterCompleted` with
  NextChapter / NextMap and level code enters it via
  `StartHubChapter`. At the four trial joints level code checks the
  trials director FIRST: after ch. 11 → T4 → 11b, after 11b → T5 →
  12, after 13b → T6 → 13c, after 14 → T7 → 15.
- **Resume**: `BeginPlay` resumes the first chapter (Josh 7..E,
  then Rivers RV1..RV7) with at least one beat complete and at
  least one still open. A fresh save resumes nothing; level code
  calls `EnterChapter`. A chapter whose beats are all complete is
  NOT resumed — it is finished.
- **No quest on entry**: no quest chain holds a hub beat, so the
  director never accepts a quest here.

### 2.3 The choice — what the present remembers, never the chapter

`RecordHubChoice(BeatId, Tag)` mirrors `dialogue.py`
`CHOICE_EFFECTS` (129 effects):

- The beat must be the current beat of the active chapter, and the
  tag must have an effect for it. Every hub choice effect sets
  exactly one flag — there is no no-flag case (unlike anchor A2B.5
  stay-silent, where the flag is `NAME_None`). The flag sets on the
  save, `OnHubChoiceMade` fires with the flag and the follow-up
  line, and the choice completes the beat (effect → lens update →
  report → broadcast → finish check, exactly once).
- **Tone-only dialogue beats** (16, all Josh — no `CHOICE_EFFECTS`
  entries, so any tag refuses here; level code completes them with
  `AdvanceBeat`): J08.5, J09.1, J09.3, J10.3a, J10.8, J12.3,
  J13.3a, J14.2a, J15.3a, J17.1, J17.1a, J18.2a, J19.2, J19.3a,
  JE.2, JE.3. (J09.1, J13.3 and J19.2 are the three-option beats;
  J13.3 is the only three-tag choice beat — tags the_truth /
  the_plan / dylan, all setting `knife_standoff_survived`.)
- **Timed beats** (J13.3 = 10 s, JE.2 = 10 s, in `dialogue.py`
  `TIMED_SECONDS`) are owned by the dialogue director, not this
  one — this director records the pick, it does not run the clock.
- **Choice flags read by later beats** (`reads_flags`): J11.2a /
  J13.2a read `sided_dylan_ch9` / `backed_charlie_ch9` (J09.1a);
  J18.2a reads `dylan_opened_up` / `dylan_saved_it` (J12.1a);
  RV2B.2 reads `rivers_order_given`; RV5B.6 reads
  `rivers_signed_ruling`; RV6B.6 reads `rivers_signed_crackdown`;
  RV7B.6 reads `rivers_disbanded_squad`. All are set by some
  choice — the generator asserts it. This director does not branch
  on them; it exposes them via `GetBeatReadsFlags` for level code /
  the dialogue director.
- J19.2's choice is recorded only, with no effect — design doc Q1,
  still open (see §6).

### 2.4 Beat effects — ripple, flag, and the notes that are only lines

`ApplyBeatEffect` covers the 8 generated beat effects only:

- **Six Rivers recording flags** (`BEAT_EFFECTS`): RV1B.6 →
  `rivers_recording_1`, RV2B.6 → `rivers_recording_2`, RV4B.6 →
  `rivers_recording_3`, RV5B.7 → `rivers_recording_4`, RV6B.7 →
  `rivers_recording_5`, RV7B.7 → `rivers_recording_6`. They set
  straight onto the save — memories are not edits, so there is no
  micro-ripple and no fixed point here.
- **J13B.2 → `field_rig`**: the field portal rig unlocks time
  travel (`josh_runtime._complete`). This is the flag the Rivers
  unlock and the anchor director's `IsTravelUnlocked` read.
- **J08.9 → +25 headache** (`RIPPLE_HEADACHE`): the crossing costs
  you. `AddHeadache` clamps 0–100.
- The effect applies on BOTH paths (report and notify): the
  reporting director does not apply `BEAT_EFFECTS`, so the notify
  path must apply it here. The apply is idempotent — a flag Add is
  a set add, and the J08.9 +25 lands once because the beat completes
  once (the report path refuses an already-complete beat).

The four **beat notes** (`OnHubStoryBeatNoted`, message only, no
state change):

- J08.4 — "FLASH: shown, not played. The Khan scene is a Timeline
  Sight vision — there is no kill input, no choice, and it is never
  playable."
- J08.8 — "FIXED POINT: Isabella lives in this timeline now. The
  ambush is the point that saves her."
- J15.4 — "FIXED POINT: Ava's death is in the timeline now. It
  cannot be undone in this playthrough." This touches `ava_death`
  in `time_travel.FIXED_POINTS`, but `_complete` does NOT call
  `touch_fixed_point` — no +25, no teleport. This director never
  calls `TouchFixedPoint` for any hub beat.
- J19.4 — "UNRESOLVED (design doc Q1): Hunter has not decided who
  fires the final shot. The beat ends on black."

### 2.5 The Rivers unlock — travel, not the era

See §2.2: a Rivers chapter unlocks when Josh has reached its unlock
chapter AND travel is unlocked. The entry state (S0 for RV3, S4 for
RV5–RV7) is the era the interlude is set in. Rivers chapters never
set `CurrentChapter` and never move timeline state; entry writes
`rivers_<id>_open`, completion writes `rivers_<id>_complete`,
directly on the save. `IsChapterOpen`: Rivers → the open flag is
present; Josh → `HasReachedChapter(ChapterId)` (Josh chapters have
no open flag in Python).

### 2.6 Shift beats — the ripple is the time-travel manager's job

The five Josh shift beats: J07.5 (live ripple S1→S2), J11B.2
(S2→S2a), J13C.2 (S3→S3a), J17.4 (portal jump S4→S5), J19.4 (final
ripple, UNRESOLVED Q1). Every Rivers chapter's last beat is also a
shift beat (the return to Josh's chapter).

This director NEVER plays a ripple. The ripple — including its +25
headache and the GAP-7 rule (skip the ripple when the live state
already equals the target, e.g. T6 already moved S3→S3a before
J13C.2; the beat still completes and teleports) — is the
time-travel manager's job, via `begin_ripple`. This director
exposes `IsShiftBeat` / `GetShiftBeatId` so level code knows which
beat hands off to the manager. J17.4's handoff is
`handoff_campus_to_miami` (ch. 18, S5, `miami_unlocked`); J19.4's
is `handoff_miami_to_epilogue` (ch. E, `final_ripple_unresolved`).

### 2.7 Ending lenses — the live rule, mirrored, not re-gated

`ComputeEarnedEndingLenses` implements `epilogue.py` `ending_for`
exactly, in `ENDING_LENSES` order (24 lenses). The primary is the
first earned lens, so the order here IS the rule — never sort, never
reorder. **The open ending-lens gating question is NOT decided
here**: this mirrors the current live rule exactly as the Python
directors implement it.

| Lens | Earned when |
| --- | --- |
| known_face | `squad_knows_josh` |
| witness | `told_squad_flash` |
| remembered | saved_count ≥ 3 (count of the 40 `HISTORIC_SAVE_FLAGS` — `saved_cai_lun` … `saved_ride` — on the save) |
| family | `saved_child_1978` |
| named | `soldier_named` |
| trusted | FAR trust ≥ 6 |
| ally | FAR trust 3–5 (an if/elif in `ending_for`: trust ≥ 6 earns `trusted`, NOT `ally`) |
| erased | distinct erased quests ≥ 5 (the Erased log dedupes per quest id) |
| caravan | `caravan_took_supplies` OR `caravan_let_pass` |
| convoy | `convoy_ambush` OR `convoy_sabotage` |
| echo | `ava_echo_kept` |
| price | `guide_promised_medicine` |
| plan | `told_marcher_plan` |
| doubt | `dylan_doubt_answered` |
| sworn | `swore_on_ava` |
| returned | `returned_tip_cash` |
| kept | `told_mom_school` |
| silence | `stayed_silent_rivers` |
| list | `left_shelter_list` |
| blind | `trusted_plan_blind` |
| uncounted | `let_squad_keep_ledger` |
| cold | `took_ice_short_keeper` |
| dark_lamp | `told_daughter_lamp_dark` |
| quiet_return | always |

FAR trust is `Save->GetFarTrust()`: every completed quest in the
FAR or Side Labs chains counts, Q_FAR_RADIO / Q_FAR_CONVOY /
Q_FAR_WALL count double. `UpdateEndingLensesOnSave` writes the
earned set into `Save->EndingLensesEarned` (the trials-director
TrialProgress live-write pattern) and fires `OnHubEndingLensEarned`
per newly earned lens, then `OnHubEndingLensesChanged`. It runs
BEFORE `ReportBeatCompleted` on the report path, so a checkpoint
autosave captures a newly earned lens (the audit-29 ordering
lesson); on the notify path it runs inside the game-mode forward,
before the autosave too. The lenses are earned on main-path
dialogue picks — which picks set which flags is the choice table
(§2.3), not a separate gate.

### 2.8 The quest / historic / trials split — there is none to keep

Verified live: **zero overlap** between the 207 hub beat ids and
the 302 quest-beat ids or the 332 historic-beat ids. So there is NO
quest link: the hub director never calls `StartQuest`, never touches
`QuestsDone`, and the game-mode forward to the quest director is a
silent no-op for hub beats. The split with the other directors:

- **Quest director** owns quest stages, FAR trust, scrip, expiry.
  A hub beat is never a quest stage beat.
- **Historic director** owns the 40 historic chapters — the hub
  director only COUNTS the 40 `saved_*` flags for the `remembered`
  lens; the historic director owns setting them.
- **Trials director** owns T1–T7 and the four hub/trial joints
  (§2.2). The hub director never enters a trial.
- **Anchor director** owns anchors, travelled flags, fixed points,
  micro-ripples. The hub director consults its `IsTravelUnlocked`
  for the Rivers gate and never calls `JumpToAnchor` or
  `TouchFixedPoint`.
- **Dialogue director** owns timed beats, VO, trust-gated sessions
  and the save record (`RecordDialoguePick`). The hub director
  records the pick's flag and completes the beat; it does not run
  the dialogue session.

### 2.9 Completion — detection here, flag there, shift elsewhere

- `IsChapterComplete` reads `CompletedBeats` only (the first
  uncompleted beat is -1). A chapter whose beats were all completed
  by another director is detected here the next time it is read.
- A Rivers chapter's `rivers_<id>_complete` flag is this
  director's own write in `FinishChapter`, BEFORE the
  `OnHubChapterCompleted` broadcast — a listener reading the save
  on the broadcast sees the chapter complete. A Josh chapter has no
  completion flag at all.
- `FinishChapter` does not set the chapter or load a map (§2.2).

## 3. Wiring

| Call | Where | What it does |
| --- | --- | --- |
| `StartHubChapter(ChapterId)` | `AEchoGameMode` | Finds the placed hub director (TActorIterator, same pattern as `StartAnchorChapter`) and enters the chapter on it. False when no director is placed or the chapter cannot be entered. |
| `GetHubDirector()` | `AEchoGameMode` | The placed hub director, or nullptr. Level code and the HUD use this. |
| `OnBeatCompleted` fifth forward | `AEchoGameMode::OnBeatCompleted` | After the quest → historic → trials → anchor-chapter forwards: `HubDirector->NotifyBeatCompleted(BeatId)`. `TriggerAutosaveForBeat` stays AFTER all five forwards (audit-29 ordering). |
| Hub-progress getters | `AEchoHUD` | `GetHubDirector()`, `GetHubProgressChapterId()` / `GetHubProgressChapterName()` / `GetHubProgressBeatText()` / `GetHubProgressStageText()` / `GetHubProgressCompletedBeats()` / `GetHubProgressTotalBeats()` — read the director's `GetActiveChapterName()` / `GetCurrentBeatProgressText()` / `GetCurrentBeatObjective()` / counts. No widget layout — the layout is a designer step (WBP_HUD). |
| Hub events | `AEchoHUD` | `OnHubChapterStarted` / `OnHubBeatCompleted` / `OnHubChapterCompleted(ChapterId, NextChapter, NextMap)` / `OnHubChoiceMade` / `OnHubStoryBeatNoted` / `OnHubProgressChanged` / `OnHubEndingLensEarned` / `OnHubEndingLensesChanged`, forwarded from the director's delegates via `HandleHub*` handlers bound in `BindWorldActors` (re-tried in `Tick` while unbound). |

## 4. Validation

`Content/Python/echo_kit/cpp_validate.py::validate_hub_director_classes()`,
hooked into `main()` after
`validate_compile_readiness_audit3_classes()` and before
`validate_banned_patterns()`. It checks:

- The files and the class/delegate declarations; the generator pins
  (18/7/207/129/8/4/24/40/18/49, the three `register()` calls,
  `JOSH_CHAPTER_NAMES`, `RIVERS_CHAPTER_NAMES`,
  `TONE_ONLY_BEATS`, `LENS_RULES`).
- Director behaviour by source inspection: the Josh entry-state
  gate via `GetStateIndex`, the Rivers unlock, the `CurrentChapter`
  direct write for Josh only, the Rivers flag writes, the beat
  rule, the effect apply, the lens update before the report, the
  report + `bReportingBeat` guard, the finish check
  (`GetBeatIndexFromSave(*Spec) < 0`), resume, and the negatives —
  no `StartQuest`, no `QuestsDone`, no `JumpToAnchor`, no
  `SetChapter`, no `TouchFixedPoint`.
- Wiring: game mode `StartHubChapter` / `GetHubDirector` and the
  `OnBeatCompleted` forward after the anchor-chapter one; HUD
  binding, getters and events.
- **Test hook 1** — the generated `.cpp` parsed back (chapter
  blocks, beat sub-blocks, choice/effect/note/lens blocks; `\u`
  escapes decoded) and compared field-for-field against the live
  Python tables: every chapter name/map/entry/play-as/is-rivers/
  unlock/open/complete/return, every beat id/name/objective/
  trigger/mechanic/on_start/on_done/checkpoint/reads_flags/
  checklist in order, every choice tag/flag/followup, every beat
  effect flag/headache/note, every beat note, every lens id/title/
  summary/rule field, and the 40 historic save flags; chapter
  order Josh 7..E then Rivers RV1..RV7.
- **Test hook 2** — hub chapter completion detected from
  `CompletedBeats` only, simulated in Python: completing every
  ch. 7 beat → `next_beat` is None; J13B.2 sets `field_rig`; the
  J08.9-equivalent +25 via `add_headache` with no
  `touch_fixed_point`; the Rivers unlock raises before ch. 8 / the
  rig, with `rivers_rv1_open` / `rivers_rv1_complete` flags;
  `ending_for` on a synthetic save earns witness / known_face /
  etc. and the primary is the first earned; zero overlap with
  quest / historic / trials / anchor beats — plus C++ source
  inspection (`IsChapterComplete` reads `CompletedBeats`,
  `FinishChapter` writes the Rivers flag, no quest calls).
- Doc pins, and the closed-ticket check (no TODO
  (ECHO-CODE-30) in `Source` or this doc).

Validators run after this sprint (all passing):
`cpp_validate.py`, `echo_validate.py`, `intro_validate.py`,
`campaign_walk.py`, `mock_run.py` (default target).

## 5. First compile (Hunter's laptop)

No C++ in this module has ever been compiled. On the laptop, with
UE 5.8 and the module open:

1. Compile the module. Fix whatever the compiler reports — start
   with the "Lines to check first" list below, then work through
   the errors in order (the first error is usually the real one;
   the rest are its echo).
2. Place one `AEchoHubDirector` in the ch. 7 test level (next to
   the anchor / trials / historic directors already there), with a
   save loaded. PIE, then `StartHubChapter("7")` from the game
   mode: the HUD hub-progress line should read "Beat 1 of 10 —
   Wake Up" and the chapter name "Two Worlds".
3. Walk ch. 7: `AdvanceBeat` through J07.1–J07.10. J07.5 is a shift
   beat — the director completes it and the time-travel manager
   plays the ripple (S1→S2, +25 headache); this director never
   plays it. At J07.10 the chapter finishes:
   `OnHubChapterCompleted` fires with NextChapter `"8"` and
   NextMap `L_Josh_Riverside`; the director goes idle.
4. `AdvanceBeat("J13B.2")` in ch. 13b (or complete the chapter up
   to it): the save gains the `field_rig` flag, and the Rivers
   gate opens — `StartHubChapter("RV1")` now succeeds where it
   refused before, writes `rivers_rv1_open`, and leaves
   `CurrentChapter` on `"8"`.
5. `AdvanceBeat("J08.9")` in ch. 8: headache rises exactly +25
   (once — replaying the beat refuses). `AdvanceBeat("J15.4")` in
   ch. 15: the "FIXED POINT: Ava's death…" note fires on
   `OnHubStoryBeatNoted` with NO headache change and NO teleport.
6. Choices: in ch. 9, `RecordHubChoice("J09.1a", "sided_dylan")`
   sets `sided_dylan_ch9` and completes J09.1a; a tone-only beat
   (J09.1) refuses any tag and completes only via `AdvanceBeat`.
   J13.3's three tags all set `knife_standoff_survived`.
7. Lenses: on a save with `told_squad_flash` set, the earned set
   contains `witness` and the primary is the first earned lens in
   `ENDING_LENSES` order — not the most recent. Set FAR trust to 6
   (complete six FAR/Side-Labs quests, or three with the double
   ones): `trusted` earns and `ally` does NOT.
8. Resume: save mid-chapter (e.g. after J07.3), reload, PIE — the
   director resumes ch. 7 at J07.4 without level code calling
   `EnterChapter`. A fresh save resumes nothing.
9. Trial joints: finish ch. 11 — level code must check the trials
   director FIRST (T4) before entering 11b; the hub director's
   NextChapter is `"11b"` either way.

### Lines to check first

Ranked by how unsure manual review leaves them. Nothing here is
known-broken — nothing has ever been compiled, so every line is
unproven — but these are the ones where the UE API surface is
easiest to get wrong:

1. `EchoHubDirector.cpp` — `UpdateEndingLensesOnSave`: the
   explicit `EarnedSet.Reserve` / `Add` loop and the
   `Save->EndingLensesEarned == EarnedSet` comparison (TSet
   `operator==` on two `TSet<FName>`s). The earlier draft built
   the set with `TSet<FName> EarnedSet(Earned)` — a from-TArray
   constructor this toolchain may not have — and was rewritten
   to the loop before committing.
2. `EchoHubDirector.cpp` — `IsTravelUnlocked`: the fallback
   `static const TArray<FName> RigChapters = { TEXT("13b"), … }`
   initializer list (an implicit `const TCHAR*` → `FName`
   conversion per element). Copied verbatim from the
   anchor-chapter director's identical list, which is itself
   uncompiled — if it fails, both need the `FName(TEXT(…))`
   form.
3. `EchoHubDirector.cpp` — `EnterChapter`: the
   `*FEchoTimelineData::StateToString(…)` dereferences inside
   `UE_LOG` (returns `FString`, verified in the header — but the
   log call is the only place this director calls it).
4. `EchoHubDirector.cpp` — `GetCurrentBeatProgressText`:
   `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
   em-dash literal in the format string (the generated data file
   already carries `\u` escapes for the same characters, so the
   encoding is consistent — but a format-string encoding slip
   would show here first).
5. `EchoHubDirector.cpp` — `ComputeEarnedEndingLenses`: the
   `Lens.MaxFarTrust < 0` sentinel check (`MaxFarTrust` defaults
   to -1, is 5 only for `ally`) and the `continue` chain that
   makes each lens test exactly one rule — a misplaced `continue`
   would silently drop a lens.
6. `EchoHUD.cpp` — the eight `AddDynamic` binds in
   `BindWorldActors`, especially
   `OnHubEndingLensesChanged` (a zero-parameter delegate bound
   to a zero-parameter `HandleHubEndingLensesChanged`) and
   `OnHubChapterCompleted` (three `FName` parameters, matching
   `HandleHubChapterCompleted`).
7. `EchoGameMode.cpp` — the fifth forward in `OnBeatCompleted`:
   `HubDirector->NotifyBeatCompleted(BeatId)` placed after the
   anchor-chapter forward and before `TriggerAutosaveForBeat`.
   The ordering is the audit-29 rule; a misplaced forward
   re-introduces the one-beat-behind autosave on lens writes.
8. `EchoHubData.cpp` (generated) — the `\u2014` / `\u2019`
   escapes in beat text: the generator writes them as C++
   `\u` escapes inside `TEXT("…")` string literals, which the
   compiler must decode. The validator's test hook 1 decodes
   them back and compares field-for-field (see §4), so a
   mismatch would fail validation before compile — but if the
   compiler rejects a `\u` escape in a `TEXT()` literal, the
   whole generated file fails at once.
9. `EchoHubDirector.h` — the eight `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*`
   declarations, especially `FOnHubChapterCompleted` (three
   `FName` params) and `FOnHubEndingLensesChanged` (no params):
   a parameter-count mismatch between the delegate and the
   `BlueprintImplementableEvent` of the same shape in
   `EchoHUD.h` is a compile error in the generated glue, not in
   either header.
10. `EchoHubDirector.cpp` — `ResumeStartedChapter`: the
    `BeatIndex > 0` resume test (a chapter with zero beats
    complete is not resumed; a chapter with all beats complete
    has index -1 and is not resumed). A `>= 0` here would resume
    a fresh chapter and a finished one.
11. `EchoHubDirector.cpp` — `RecordHubChoice`: the
    `Save->Flags.Add(Effect->Flag)` before
    `AdvanceBeatInternal(BeatId, true)` — the flag must land
    before the beat report, so the autosave captures it. If the
    order were reversed, a crash-and-resume after the autosave
    would lose the choice's flag while keeping the beat.
12. `EchoHubDirector.h` — `GetEarnedEndingLenses()` is `const`
    but reads the save through `FindSaveGame()` (also `const`,
    via `GetWorld()` + `Cast`): a `const`-correctness slip
    anywhere in that chain is a compile error, not a runtime one.

## 6. What is NOT yet in C++

- The UMG hub-progress widget layout itself (WBP_HUD panel) — a
  designer / laptop step. The hook is here: chapter name, beat
  text, stage text, counts, and all eight events.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded.
- `M_SightOutline`, `P_Smoke`, `NS_Smoke`, `M_EnemyFall`, the 29
  MRQ preset assets, the 4 LevelSequence assets, the
  geometry-collection assets, `BP_Convoy` / `BP_RamCar` /
  helicopter meshes, the four tool .ogg files, the `M_ECHO_Mix`
  SoundMix asset, `M_RippleTear`, `NS_RotorWash`, and the
  `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, `WBP_PauseMenu`
  layouts.
- The epilogue runtime (JE.4–JE.9) — ch. E's hub table ends at
  JE.3; the epilogue director (code sprint 35,
  `Docs/cpp-epilogue-director.md`) owns JE.4–JE.9.
- The dialogue director owns timed beats (J13.3 / JE.2, 10 s each)
  and the VO / ducking hooks; the time-travel manager owns the
  shift-beat ripples (GAP-7 rule) and fixed points.

Open decisions, NOT made here (carried from the task): Trial 1
night vs script 11 AM (`T1_LOOK` stays `"night"`), design-doc
Q1–Q10 (including J19.4's final shot and the save-Ava / Isabella
branching), the Miami High name, and the ending-lens gating
question (this director mirrors the live `ending_for` rule exactly
and decides nothing). No 1939 Germany rescue content — not built,
and not to be built without Hunter's explicit call. Chapter names
are descriptive labels from `Docs/josh-arc-plan.md` and
`rivers_runtime.py`, not Hunter-approved titles.
