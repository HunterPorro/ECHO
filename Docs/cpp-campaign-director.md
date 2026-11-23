# ECHO C++ — the campaign director (ECHO-CODE-31)

The campaign director is the C++ owner of the full campaign: the
214-beat walk through the 25 direct-path chapters, the transitions
between all 31 chapters (detours included), the timeline-state
progression S0–S5, and the ending selection. It is the top-level
orchestrator: every chapter family now has a director (dialogue 23,
quests 24, anchors 25, historic 26, trials 27, anchor chapters 28,
hub 30), and this one strings them together. It owns order and
transitions only — it never walks a beat itself (the chapter
directors do that) and never moves the timeline state itself (the
time-travel manager does that).

Status: written and validator-checked, **NOT compiled** — no Unreal toolchain on this VM, so no C++ in this module has ever been
compiled anywhere. First compile happens on Hunter's laptop (see
§5). After this sprint the module is 61 headers / 61 sources, 114
local commits — corrected in code sprint 33 (ECHO-CODE-33): the
59 / 59 / 112 pin was this sprint's own count at the time, and
the intro director (sprint 32) plus the save delete (sprint 33)
have landed since.

The campaign is the walk `campaign_walk.py` `CAMPAIGN_BEATS`
defines: 214 beats from P01 ("Red Carpet") to JE.9, ending
The Witness (the primary ending lens `quiet_return` on a flag-free
save). The order is the direct path — the six Trials detour
chapters (6b, 6c, T4, T5, T6, T7) are never walked by it, even
though the chapter table carries them so the transitions know both
paths.

## 1. Files

| File | What it is |
| --- | --- |
| `Source/ECHO/Public/EchoCampaignData.h` / `Source/ECHO/Private/EchoCampaignData.cpp` | Generated data: 31 chapters, 363 beats, 214 campaign beats, 13 shift beats, 11 ripples, 2 silent entry moves. Regenerate with `Kit/tools/gen_campaign_data.py` — never hand-edit. |
| `Source/ECHO/Public/EchoCampaignDirector.h` / `Source/ECHO/Private/EchoCampaignDirector.cpp` | `AEchoCampaignDirector`: campaign start/resume/leave, the current-beat derivation, chapter transitions, state progression, shift gates, ending lenses, completion detection. |
| `Kit/tools/gen_campaign_data.py` | The generator. Reads `campaign_walk`, `game_state`, `intro_beats`, `trial1_beats`, `trials_beats`, `josh_beats`, `epilogue`, `timeline`, `state_diffs` after `deepen`/`deepen3`/`deepen4.register()`, and parses `CHAPTER_ORDER` out of `josh_runtime.py` source text (never imports the runtimes — they import `unreal`). Asserts every pin in §2 before writing. |
| `Source/ECHO/Public/EchoGameMode.h` / `Source/ECHO/Private/EchoGameMode.cpp` | `StartCampaign` / `GetCampaignDirector` (TActorIterator finder), and the sixth forward in `OnBeatCompleted`. |
| `Source/ECHO/Public/EchoHUD.h` / `Source/ECHO/Private/EchoHUD.cpp` | Campaign-progress getters (`GetCampaignProgressChapterName` / `GetCampaignProgressBeatText` / `GetCampaignProgressStageText` / counts / percent), seven `BlueprintImplementableEvent`s, `HandleCampaign*` handlers, binding in `BindWorldActors`. |

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`Kit/tools/gen_campaign_data.py` (same pattern as
`gen_hub_data.py`) reads the live Python tables and asserts, before
writing a line:

- 31 chapters (`game_state.CHAPTERS`), 25 direct chapters
  (`campaign_walk.CAMPAIGN_CHAPTERS` — the full order minus the six
  detours, in order), 363 beats across the 31 chapters, 214
  campaign beats (`campaign_walk.CAMPAIGN_BEATS`, no duplicates,
  no detour beat, grouped by chapter in direct order, matching
  each chapter's beat table exactly).
- Beat lists per chapter, from the beat tables. Ch. E is the Josh E
  beats (JE.1–JE.3) plus the epilogue walk (JE.4–JE.9) — the hub
  director's ch. E table ends at JE.3, the campaign's does not
  (11 beats).
- The 15-step canonical handoff chain run live on one `GameState`
  in audit6's order (`handoff_intro_to_trial1` → … →
  `handoff_miami_to_epilogue`), asserting each lands on the right
  chapter / returns the right map / ends in the right state — the
  entry handoffs (11→T4, 11b→T5, 13b→T6, 14→T7) leave the live
  state where it was (the trial moves it at its shift beat), and
  5→6 / 19→E leave S0 / S5, the states they are already in. The
  handoff constants agree where they carry a `to_state`
  (`INTRO_TO_TRIAL1` carries none); the map literals of the
  handoffs with no constant appear in their method source.
- The 13 shift beats (trigger kind `"shift"`, exactly one per
  chapter in §2.4, none anywhere else), the 11 ripples (trigger
  extras, plus B11's from the `TRIAL1_TO_S1` constant — its
  trigger carries none), each ripple moving forward in timeline
  order and a `FULL_LADDER` step except S1→S2 (the direct-path
  ch. 7 ripple, which skips the detour states S1a/S1b).
- The detour arrivals (`DETOUR_ARRIVALS`): 7 → (T3B.12, S1b),
  11b → (T4B.7, S2a), 13c → (T6B.7, S3a), 15 → (T7B.7, S4). The
  arrival beat is a beat of the detour trial, NOT of the chapter
  it arrives at — and it is not the trial's last beat (T3's last
  is T3B.12j; the handoff fires on T3B.12, the snap-back beat).
- The direct-path state walk ends at S5 with exactly the five
  live ripples (S0→S1, S1→S2, S2→S2a, S3→S3a, S4→S5) and exactly
  the two silent entry moves (ch. 12 from S2a, ch. 16 from S3a).
- Every chapter's `CHAPTER_MAP` map is one of its beat maps
  (ch. 6's beats carry no map — then the map must be on the
  campaign play path), and every chapter's entry state matches
  its beat table where one exists (Josh `CHAPTERS`, trials rows,
  intro all S0).

The 31 chapters (map = `CHAPTER_MAP` map; entry / arrive =
§2.3; shift / ripple = §2.4):

| Ch. | Name | Owner | Map | Entry | Arrive | Shift | Ripple | Beats |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | The Unveiling | Intro | L_Prologue_Gala | S0 | S0 | — | — | 7 |
| 1 | The Ride Home | Intro | L_Intro_RiversHome | S0 | S0 | — | — | 5 |
| 2 | Rain | Intro | L_Intro_Funeral | S0 | S0 | — | — | 6 |
| 3 | The Algorithm | Intro | L_Intro_KillersHouse | S0 | S0 | — | — | 5 |
| 4 | Paper | Intro | L_Intro_RiversHome | S0 | S0 | — | — | 5 |
| 5 | Project Isabella | Intro | L_Intro_Lab | S0 | S0 | S04 | — | 5 |
| 6 | Trial 1 | Trials (T1) | L_Trial1_Riverside2008 | S0 | S0 | B11 | S0→S1 | 20 |
| 6b | The Fire of '78 | Trials (T2) | L_Trial2_Riverside1978 | S1 | — | T2B.11 | S1→S1a | 30 |
| 6c | The Councilman | Trials (T3) | L_Trial3_Midtown1990s | S1a | — | T3B.10 | S1a→S1b | 29 |
| 7 | Two Worlds | Hub | L_Josh_Riverside | S1 | S1 | J07.5 | S1→S2 | 10 |
| 8 | Interlude: The Squad | Hub | L_Josh_Riverside | S2 | S2 | — | — | 12 |
| 9 | Strangers | Hub | L_Josh_Riverside | S2 | S2 | — | — | 9 |
| 9b | Ruins of Riverside | Hub | L_Josh_Riverside | S2 | S2 | — | — | 7 |
| 10 | Code Red Convoy | Hub | L_Josh_Riverside | S2 | S2 | — | — | 12 |
| 11 | The Plan | Hub | L_Josh_Sewers | S2 | S2 | — | — | 9 |
| T4 | The Elevated Extension | Trials (T4) | L_Trial4_Elevated1960s | S2 | — | T4B.6 | S2→S2a | 24 |
| 11b | The Severed Line | Hub | L_Josh_Riverside | S2 | S2 | J11B.2 | S2→S2a | 8 |
| T5 | The Judge | Trials (T5) | L_Trial5_Courthouse1980s | S2a | — | T5B.6 | S2a→S3 | 22 |
| 12 | Recruited | Hub | L_Josh_FAR | S3 | S2a | — | — | 8 |
| 13 | Breach | Hub | L_Josh_FAR | S3 | S3 | — | — | 9 |
| 13b | The Tether | Hub | L_Josh_FAR | S3 | S3 | — | — | 9 |
| T6 | The Family | Trials (T6) | L_Trial6_Family1990s | S3 | — | T6B.6 | S3→S3a | 22 |
| 13c | No Place Like Home | Hub | L_Josh_Riverside | S3 | S3 | J13C.2 | S3→S3a | 10 |
| 14 | March on Rivers | Hub | L_Josh_Sewers | S3a | S3a | — | — | 8 |
| T7 | The Mayor | Trials (T7) | L_Trial7_CityHall | S3a | — | T7B.6 | S3a→S4 | 22 |
| 15 | Eyes in the Sky | Hub | L_Josh_Campus | S3a | S3a | — | — | 7 |
| 16 | The Spider + the glass elevator | Hub | L_Josh_Campus | S4 | S3a | — | — | 8 |
| 17 | Remember | Hub | L_Josh_Campus | S4 | S4 | J17.4 | S4→S5 | 9 |
| 18 | Miami, 1989 | Hub | L_Miami1989 | S5 | S5 | — | — | 8 |
| 19 | Miami High | Hub | L_Miami1989 | S5 | S5 | J19.4 | — | 7 |
| E | Echo | Hub | L_Prologue_Gala | S5 | S5 | — | — | 11 |

Detour chapters (6b, 6c, T4, T5, T6, T7) have no arrive state —
the direct path never arrives at them. Ch. 2 spans two maps:
R01/R01a and R03/R03a play at home (`L_Intro_RiversHome`),
R02/R02a at the funeral (`L_Intro_Funeral`); the chapter files
under the funeral map. Ch. E's epilogue beats (JE.4–JE.9) play on
`L_Josh_Riverside` while the chapter files under
`L_Prologue_Gala`.

Chapter names are descriptive labels, not Hunter-approved titles:
intro from `Docs/intro-plan.md`, trials from the trials
director's names (`gen_trials_data.py` `TRIAL_NAMES` — T4 "The
Elevated Extension" is the descriptive label from
`Docs/trials-plan.md`, "erase the 1960s Elevated extension"),
Josh from `Docs/josh-arc-plan.md` (the hub generator's
`JOSH_CHAPTER_NAMES`).

### 2.2 The campaign order — 214 beats, direct path only

`GetCampaignBeats()` is `campaign_walk.CAMPAIGN_BEATS` in order,
first P01, P01a, P02 … last JE.7, JE.8, JE.9. Per direct chapter:
P:7, 1:5, 2:6, 3:5, 4:5, 5:5 (intro 33), 6:20 (Trial 1), 7:10,
8:12, 9:9, 9b:7, 10:12, 11:9, 11b:8, 12:8, 13:9, 13b:9, 13c:10,
14:8, 15:7, 16:8, 17:9, 18:8, 19:7 (Josh 155), E:11 (JE.1–JE.3
plus JE.4–JE.9). The detour chapters' 149 beats (6b:30, 6c:29,
T4:24, T5:22, T6:22, T7:22) are in the chapter table but never in
the order — a player on a detour still reads the next direct-path
beat as the campaign's current beat.

The current beat is the first order beat not in
`CompletedBeats` (`GetCurrentCampaignBeat`), or `NAME_None` when
the campaign is done. It is derived from the save every read —
never stored, never advanced by this director. Completing a
detour beat does not move it: completing all of Trials 2–3 while
mid-Trial-1 leaves the current beat on B01a (Trial 1 interleaves
its `.a` beats — B01, B01a, B02, B02a, B03, B03a, B04 … — so
completing B01–B03 lands on B01a, NOT B04; the validator's resume
hook uses order indices, not beat ids, for exactly this reason).
`GetCurrentBeatProgressText` is "Beat N of 214 — <name>", the
progress line the HUD shows.

### 2.3 Transitions — two orders, one chapter at a time

Every chapter carries both exits:

- `NextChapter` / `NextMap` / `HandoffMethod` — the FULL order
  (`game_state.CHAPTERS`): chapter 6 → 6b (the detour), 11 → T4,
  11b → T5, 13b → T6, 14 → T7.
- `NextDirectChapter` / `DirectNextMap` / `DirectHandoffMethod`
  — the DIRECT order (`campaign_walk.CAMPAIGN_CHAPTERS`):
  chapter 6 → 7 (skipping Trials 2–3), 11 → 11b, 11b → 12,
  13b → 13c, 14 → 15.

The named handoffs (14, all `game_state.py` `GameState`
methods; every other transition is a plain chapter activation
landing on the next chapter's `CHAPTER_MAP` map):

| From | Method | To | Map | State |
| --- | --- | --- | --- | --- |
| 5 | `handoff_intro_to_trial1` | 6 | L_Trial1_Riverside2008 | stays S0 |
| 6 | `handoff_trial1_to_trials2` | 6b | L_Trial2_Riverside1978 | → S1 |
| 6 | `handoff_trial1_to_s1` (direct only) | 7 | L_Hub_Lakemont | → S1 |
| 6b | `handoff_trials2_to_trials3` | 6c | L_Trial3_Midtown1990s | → S1a |
| 6c | `handoff_trials3_to_josh` | 7 | L_Josh_Riverside | → S1b |
| 11 | `handoff_josh_to_trial4` | T4 | L_Trial4_Elevated1960s | stays S1b |
| T4 | `handoff_trial4_to_11b` | 11b | L_Josh_Riverside | → S2a |
| 11b | `handoff_11b_to_trial5` | T5 | L_Trial5_Courthouse1980s | stays S2a |
| T5 | `handoff_trial5_to_12` | 12 | L_Josh_FAR | → S3 |
| 13b | `handoff_13b_to_trial6` | T6 | L_Trial6_Family1990s | stays S3 |
| T6 | `handoff_trial6_to_13c` | 13c | L_Josh_Riverside | → S3a |
| 14 | `handoff_14_to_trial7` | T7 | L_Trial7_CityHall | stays S3a |
| T7 | `handoff_trial7_to_15` | 15 | L_Josh_Campus | → S4 |
| 17 | `handoff_campus_to_miami` | 18 | L_Miami1989 | → S5 |
| 19 | `handoff_miami_to_epilogue` | E | L_Prologue_Gala | stays S5 |

The constant-based handoffs (`INTRO_TO_TRIAL1`,
`TRIAL1_TO_TRIALS2`, `TRIALS2_TO_TRIALS3`, `TRIALS3_TO_JOSH`,
`TRIAL4_TO_11B`, `TRIAL5_TO_12`, `TRIAL6_TO_13C`,
`TRIAL7_TO_15`, plus `TRIAL1_TO_S1` for the direct ch. 6 exit)
return the constant's `to_map`; the literal handoffs
(`handoff_josh_to_trial4`, `handoff_11b_to_trial5`,
`handoff_13b_to_trial6`, `handoff_14_to_trial7`,
`handoff_campus_to_miami`, `handoff_miami_to_epilogue`) return
the map directly. The C++ table carries no handoff to-state:
the state effect of a transition is the chapter's ripple /
silent move / entry state (§2.4), not the handoff's.

`OnCampaignChapterCompleted` fires with all four values
(ChapterId, NextChapter, NextDirectChapter, NextMap = the
DIRECT next map — the map the campaign lands on when following
the direct path). Level code checks the trials director FIRST at
the four trial joints, where the full-order next chapter IS the
detour.

### 2.4 Timeline-state progression — entry, arrive, silent, ripple

Three states per chapter, all read off the table:

- **Entry state** — `CHAPTER_MAP`'s state: the state the chapter
  plays in unless its own shift beat moves it (ch. 7's J07.5
  moves S1→S2 mid-chapter; ch. 11b's J11B.2 moves S2→S2a).
- **Arrive state** — the state the direct path is in when the
  chapter is reached, before any silent move: ch. 12 arrives in
  S2a (11b's ripple landed S2a), ch. 16 arrives in S3a (13c's
  ripple landed S3a). Detour chapters have none.
- **Silent entry move** (GAP-6) — the chapter activation moves
  the world forward with no ripple wave and no headache: ch. 12
  from S2a (its entry is S3), ch. 16 from S3a (its entry is S4).

`GetStateAtBeat(BeatId)` is the chapter entry state — unless the
beat comes STRICTLY AFTER the chapter's shift beat, in which case
the ripple has already landed and the beat plays in the To state.
The shift beat itself still plays in the From state (B11 in S0,
J07.5 in S1): the ripple lands on its completion, and the
time-travel manager owns that move (with the GAP-7 rule — skipped
when the live state already is the target), never this director.

`GetExpectedTimelineState` is the state while playing the current
beat (S5 when the campaign is complete — ch. E, reached at
J17.4's portal jump). `IsTimelineStateInSync` compares the save's
live state to it — and returns TRUE while the save's current
chapter is a detour chapter: a detour legitimately runs ahead of
the direct path (the live state is the detour arrival state —
S1b for ch. 7 via T3, S2a for 11b via T4, S3a for 13c via T6, S4
for 15 via T7), which is expected, not a bug. The detour's own
expectation is `GetChapterDetourEntryState`.

The five direct-path ripples: S0→S1 (B11), S1→S2 (J07.5),
S2→S2a (J11B.2), S3→S3a (J13C.2), S4→S5 (J17.4). The detour
ripples (T2B.11 S1→S1a, T3B.10 S1a→S1b, T4B.6 S2→S2a, T5B.6
S2a→S3, T6B.6 S3→S3a, T7B.6 S3a→S4) are in the table for the
trials director's chapters, not the direct path.

### 2.5 Shift beats — the gates are the manager's, this director only names the target

The 13 shift beats (trigger kind `"shift"`):

| Beat | Ch. | Ripple | Note |
| --- | --- | --- | --- |
| S04 | 5 | — | The portal into Trial 1. The state stays S0 until B11. |
| B11 | 6 | S0→S1 | From the `TRIAL1_TO_S1` constant's `to_state`, NOT its trigger (the trigger extra is `{'delay': 'T1_SHIFT_DELAY'}`). |
| T2B.11 | 6b | S1→S1a | |
| T3B.10 | 6c | S1a→S1b | |
| J07.5 | 7 | S1→S2 | Not a `FULL_LADDER` step — it skips the detour states S1a/S1b. |
| T4B.6 | T4 | S2→S2a | |
| J11B.2 | 11b | S2→S2a | |
| T5B.6 | T5 | S2a→S3 | |
| J13C.2 | 13c | S3→S3a | |
| T6B.6 | T6 | S3→S3a | |
| T7B.6 | T7 | S3a→S4 | |
| J17.4 | 17 | S4→S5 | The portal jump to Miami. |
| J19.4 | 19 | — | UNRESOLVED final ripple (design doc Q1). Its trigger is kind `"shift"` with extra `{"to": …}` only. |

`GetNextShiftBeat` is the next shift beat at or after the current
beat, in the 214-beat order, that carries a ripple — S04 and
J19.4 never surface (the campaign's last shift is J17.4).
`CanShiftToNextState` / `GetNextShiftBlockReason` consult the
placed time-travel manager's `CanShiftTo` / `GetShiftBlockReason`
for the next ripple's target — the beat gate, the FAR-trust gate,
and the chapter gate live there (ECHO-CODE-3) and are NOT
re-implemented here. No manager placed returns
`ETimelineShiftResult::NoGameMode`; no next shift returns
`ETimelineShiftResult::UnknownState`. This director never calls
`RequestTimelineShift` or `ApplyTimelineState` and never writes a
timeline state.

### 2.6 Ending selection — read off the hub director, never re-derived

`GetEarnedEndingLenses` / `GetPrimaryEndingLens` consult the
placed hub director and return exactly what it derives
(`epilogue.py` `ending_for`, in `ENDING_LENSES` order — the
primary is the first earned lens). No hub director placed means
no lenses to read. The ending-lens gating question stays open
and undecided — this director mirrors the live rule and decides
nothing. `OnCampaignCompleted` fires on JE.9 with the primary
lens; a flag-free save ends The Witness (`quiet_return`).

### 2.7 The chapter-director split — who owns what

| Owner | Chapters | Director | What it owns |
| --- | --- | --- | --- |
| Intro | P, 1–5 | Intro director (sprint 32) | The campaign director names the owner so level code knows; it never walks the beats itself. The intro director (`AEchoIntroDirector`, `Docs/cpp-intro-director.md`) walks ch. P–5 and hands to Trial 1 at S04. |
| Trials | 6, 6b, 6c, T4, T5, T6, T7 | Trials director (sprint 27) | Beat-walking, fail retries at +5 headache, live trial progress, its own completion flag, the detour handoffs' state moves (at the shift beats). |
| Hub | 7–19, E | Hub director (sprint 30) | Beat-walking, choices, beat effects, the Rivers interludes, the earned ending lenses. |

The campaign director's job on top of them:

- **Start**: `StartCampaign` refuses when any campaign beat is
  complete (use `ResumeCampaign`) or a campaign is already
  active; sets the active chapter "P" and writes
  `Save->CurrentChapter` directly — NOT through the game mode's
  chapter setter, which resets the headache meter (the hub
  director's rule). A fresh save's `CurrentChapter` is already
  "P"; the write makes the start explicit rather than assumed.
- **Resume**: `ResumeCampaign` / `BeginPlay` resume the first
  chapter in campaign order with at least one beat complete and
  at least one still open (`GetBeatIndexFromSave(*Spec) > 0` — a
  chapter with zero beats complete is not resumed, a finished
  chapter has index -1 and is not resumed). A fresh save resumes
  nothing; a completed campaign resumes nothing either.
- **Leave**: `LeaveCampaign` clears the active chapter with no
  save write — the completed beats stand in `CompletedBeats`,
  so resuming picks up at the first unfinished beat.
- **Notify**: `NotifyBeatCompleted` is the game mode's sixth
  forward (after hub, before the autosave — §3). A beat outside
  the 214-beat order is a silent no-op (a detour beat, a Rivers
  beat, an anchor / historic / quest beat). A campaign beat
  completed while no campaign was started in this session picks
  the campaign up from the save, at the beat's chapter. It never
  re-reports (the beat is already marked); it broadcasts
  `OnCampaignBeatCompleted`, `OnCampaignChapterCompleted` on the
  chapter's last beat, `OnCampaignCompleted` on JE.9, and
  `OnCampaignChapterChanged` when the derived current chapter
  moves (to `NAME_None` when the campaign completes), then
  `OnCampaignProgressChanged(ChapterId, BeatIndex, 214)`.
- **Never**: no `SetChapter` (game-mode call), no `JumpToAnchor`,
  no `RequestTimelineShift`, no `ApplyTimelineState`, no timeline
  state write, no `StartQuest`, no `QuestsDone`, no
  `TouchFixedPoint`. The validator enforces every one of these by
  source inspection.

### 2.8 Completion — detection from CompletedBeats only

- `IsChapterComplete` reads `CompletedBeats` only
  (`GetBeatIndexFromSave(*Spec) < 0` — which is ALSO the
  no-save value, so the `FindSaveGame() != nullptr` check is
  what distinguishes "finished" from "no save loaded").
- `IsCampaignComplete` is the current beat being `NAME_None`.
- `GetCampaignProgressPercent` is completed / 214 × 100. Detour
  beats never count — they are not in the order.
- The chapter directors own their own completion flags (the
  trials director's flag, the hub director's Rivers flags); this
  director writes no completion flag of its own.

## 3. Wiring

| Call | Where | What it does |
| --- | --- | --- |
| `StartCampaign()` | `AEchoGameMode` | Finds the placed campaign director (TActorIterator, same pattern as `StartHubChapter`) and starts the campaign on it. False when no director is placed or the save already has campaign beats. |
| `GetCampaignDirector()` | `AEchoGameMode` | The placed campaign director, or nullptr. Level code and the HUD use this. |
| `OnBeatCompleted` sixth forward | `AEchoGameMode::OnBeatCompleted` | After the quest → historic → trials → anchor-chapter → hub forwards: `CampaignDirector->NotifyBeatCompleted(BeatId)`. `TriggerAutosaveForBeat` stays AFTER all six forwards (audit-29 ordering). The campaign forward writes no save state — it only tracks the order and broadcasts — so its position relative to the autosave cannot stale anything. |
| Campaign-progress getters | `AEchoHUD` | `GetCampaignDirector()`, `GetCampaignProgressChapterId()` / `GetCampaignProgressChapterName()` / `GetCampaignProgressBeatText()` / `GetCampaignProgressStageText()` / `GetCampaignProgressCompletedBeats()` / `GetCampaignProgressTotalBeats()` / `GetCampaignProgressPercent()` — read the director's `GetCurrentChapter()` / `GetCurrentChapterName()` / `GetCurrentBeatProgressText()` / `GetCurrentBeatObjective()` / counts. No widget layout — the layout is a designer step (WBP_HUD). |
| Campaign events | `AEchoHUD` | `OnCampaignStarted` / `OnCampaignResumed` / `OnCampaignBeatCompleted(ChapterId, BeatId)` / `OnCampaignChapterChanged(OldChapter, NewChapter)` / `OnCampaignChapterCompleted(ChapterId, NextChapter, NextDirectChapter, NextMap)` / `OnCampaignCompleted(PrimaryLens)` / `OnCampaignProgressChanged(ChapterId, BeatIndex, BeatCount)`, forwarded from the director's delegates via `HandleCampaign*` handlers bound in `BindWorldActors` (re-tried in `Tick` while unbound). |

## 4. Validation

`Content/Python/echo_kit/cpp_validate.py::validate_campaign_director_classes()`,
hooked into `main()` after `validate_hub_director_classes()` and
before `validate_banned_patterns()`. It checks:

- The files and the class/delegate declarations; the generator pins
  (31/25/214/363/13/11/2, the three `register()` calls,
  `INTRO_CHAPTER_NAMES`, `TRIAL_CHAPTER_NAMES`,
  `JOSH_CHAPTER_NAMES`, `CHAPTER_OWNERS`, `FULL_HANDOFFS`,
  `DIRECT_HANDOFFS`, `HANDOFF_CONSTANTS`,
  `SHIFT_BEATS_BY_CHAPTER`, `RIPPLES_BY_CHAPTER`,
  `SILENT_ENTRY_MOVES_BY_CHAPTER`).
- Director behaviour by source inspection: the direct
  `CurrentChapter` write in `StartCampaign`, the resume rule
  (`GetBeatIndexFromSave(*Spec) > 0`), the manager consult
  (`CanShiftTo` / `GetShiftBlockReason`), the hub-director
  consult (`GetEarnedEndingLenses` / `GetPrimaryEndingLens`),
  the broadcasts, and the negatives — no `SetChapter`, no
  `JumpToAnchor`, no `RequestTimelineShift`, no
  `ApplyTimelineState`, no timeline-state write, no `StartQuest`,
  no `QuestsDone`, no `TouchFixedPoint`.
- Wiring: game mode `StartCampaign` / `GetCampaignDirector` and
  the `OnBeatCompleted` forward after the hub forward and before
  the autosave call; HUD binding, getters and events.
- **Test hook 1** — the generated `.cpp` parsed back (chapter
  blocks, order-beat blocks, three order arrays; `\u` escapes
  decoded) and compared field-for-field against the live Python
  tables: the pinned design tables checked against the live
  triggers / constants / state walk first (13 shift beats from
  trigger kind `"shift"`, 11 ripples from trigger extras plus
  `TRIAL1_TO_S1`, 2 silent moves from the walk, detour arrivals
  from `DETOUR_ARRIVALS`), then every chapter's name / map /
  entry state / owner / trial / detour entry state / detour
  beat / beat list in order / next / next-direct / next map /
  direct next map / handoff / direct handoff / shift beat /
  ripple / silent entry move / arrive state, and every order
  beat's id / chapter / name / objective in order. (This file's
  beat text carries no non-ASCII characters, so no `\u` escapes
  appear in the generated `.cpp` — unlike the hub table.)
- **Test hook 2** — resuming from a mid-campaign save lands on
  the first unfinished beat, simulated in Python: a fresh save
  starts on P01; completing the 33 intro beats lands on
  `CAMPAIGN_BEATS[33]` (B01, ch. 6); completing the next five
  order beats lands on `CAMPAIGN_BEATS[38]` (B03a — Trial 1
  interleaves its `.a` beats, so B01–B03 does NOT land on B04);
  completing every Trials 2–3 detour beat does NOT move the
  current beat; completing all 214 finishes the campaign, ending
  The Witness via `epilogue.ending_for` on a flag-free save —
  plus C++ source inspection (`GetCurrentCampaignBeat` derives
  from `CompletedBeats`, the resume rule, `IsCampaignComplete`
  is the current beat being `NAME_None`).
- Doc pins, and the closed-ticket check (no TODO
  (ECHO-CODE-31) in `Source` or this doc).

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
2. Place one `AEchoCampaignDirector` in the ch. P test level (next
   to the hub / trials directors already there), with a save
   loaded. PIE, then `StartCampaign()` from the game mode: the HUD
   campaign-progress line should read "Beat 1 of 214 — Red
   Carpet" and the chapter name "The Unveiling".
3. Walk ch. P: complete P01–P05 (P01a/P02a are the interleaved
   beats). At P05 the chapter finishes:
   `OnCampaignChapterCompleted` fires with NextChapter `"1"`,
   NextDirectChapter `"1"`, NextMap `L_Intro_RiversHome`; the
   derived current chapter moves to `"1"` and
   `OnCampaignChapterChanged` fires once.
4. Resume: save after P03, reload, PIE — the director resumes ch.
   P at P04 without level code calling `StartCampaign`. A fresh
   save resumes nothing; a save with all 214 beats complete
   resumes nothing either.
5. Trial joints: finish ch. 6 through B11 — the shift gate
   `CanShiftToNextState` should name target S1 before B11
   completes, and the time-travel manager plays the S0→S1 ripple
   (this director never plays it). After B12, level code must
   check the trials director FIRST (6b) before the campaign's
   direct exit to ch. 7 — the campaign's `NextChapter` is `"6b"`,
   its `NextDirectChapter` is `"7"`.
6. Detour check: while on the Trials 2–3 detour, the HUD
   campaign-progress line still reads the next direct-path beat
   (B01a if Trial 1 is mid-walk), and `IsTimelineStateInSync`
   returns true while the save's current chapter is a detour
   chapter.
7. Ending: on a flag-free save, complete all 214 beats —
   `OnCampaignCompleted` fires with primary lens `quiet_return`
   (The Witness). Set `told_squad_flash` first and the primary
   becomes `witness` — read off the hub director, in
   `ENDING_LENSES` order.
8. Shift gates: with no time-travel manager placed,
   `CanShiftToNextState` returns `NoGameMode`; after the
   campaign's last shift (J17.4) it returns `UnknownState`.

### Lines to check first

Ranked by how unsure manual review leaves them. Nothing here is
known-broken — nothing has ever been compiled, so every line is
unproven — but these are the ones where the UE API surface is
easiest to get wrong:

1. `EchoCampaignDirector.cpp` — `NotifyBeatCompleted`:
   `FEchoCampaignData::GetCampaignBeats().Last().BeatId` (the
   JE.9 completion test). `.Last()` on the const `TArray` ref is
   the same pattern as the hub director's `GetCompletionBeatId`,
   but if the generated table were ever empty it would crash
   rather than return — the generator asserts 214, so it cannot
   be empty as generated.
2. `EchoCampaignDirector.cpp` — `GetStateAtBeat`: the
   `Spec->Beats.Find(Spec->ShiftBeat)` / `Find(BeatId)` calls
   with the `INDEX_NONE` guards, and the strict `BeatIndex >
   ShiftIndex` comparison (the shift beat itself plays in the
   From state — a `>=` here would put B11 in S1 and J07.5 in S2
   a beat early).
3. `EchoCampaignDirector.cpp` — `IsChapterComplete`: the
   `GetBeatIndexFromSave(*Spec) < 0 && FindSaveGame() != nullptr`
   form — `GetBeatIndexFromSave` returns -1 both when the chain
   is finished AND when no save is loaded, so dropping the
   `FindSaveGame()` half would report every chapter complete on
   a save-less level.
4. `EchoCampaignDirector.h` — `FOnCampaignChapterCompleted`
   (`DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams`, four
   `FName` params) and the matching `BlueprintImplementableEvent`
   `OnCampaignChapterCompleted` in `EchoHUD.h`: a parameter-count
   mismatch between the delegate and the event is a compile error
   in the generated glue, not in either header.
5. `EchoCampaignDirector.cpp` — `StartCampaign`: the direct
   `Save->CurrentChapter = TEXT("P")` write and the
   `GetCampaignCompletedBeats() > 0` refuse — the write must stay
   direct (never the game mode's chapter setter, which resets
   headache), and the refuse must stay before the write, or a
   mid-campaign save could be restarted over.
6. `EchoGameMode.cpp` — the sixth forward in `OnBeatCompleted`:
   `CampaignDirector->NotifyBeatCompleted(BeatId)` placed after
   the hub forward and before `TriggerAutosaveForBeat`. The
   ordering is the audit-29 rule; the campaign forward writes no
   save state, so a misplaced one cannot stale the autosave the
   way the hub forward could — but the uniform order (quest →
   historic → trials → anchor chapter → hub → campaign) is what
   the validator pins.
7. `EchoCampaignDirector.h` — the `#include
   "TimeTravelManager.h"` for the `ETimelineShiftResult` return
   type of `CanShiftToNextState`. That header does not include
   the campaign director, so there is no circular include — but
   if the enum lives under a different name in the manager
   header, the failure surfaces here first.
8. `EchoCampaignDirector.cpp` — `CanShiftToNextState` /
   `GetNextShiftBlockReason`: the `Manager->CanShiftTo(Target)`
   / `Manager->GetShiftBlockReason(Target)` calls pass the
   `ETimelineState` target straight through — a signature
   mismatch on the manager side (e.g. a `FName` target) fails
   here, not in the manager.
9. `EchoHUD.cpp` — the seven `AddDynamic` binds in
   `BindWorldActors`, especially `OnCampaignCompleted` (one
   `FName` param, matching `HandleCampaignCompleted`) and
   `OnCampaignProgressChanged` (`FName` + two `int32`, matching
   `HandleCampaignProgressChanged`).
10. `EchoCampaignDirector.cpp` — `UpdateActiveChapterFromSave`:
    the `OnCampaignChapterChanged` broadcast passes
    `NAME_None` as the new chapter when the campaign completes
    — HUD handlers and Blueprint listeners must tolerate a
    `None` chapter id there.
11. `EchoCampaignDirector.cpp` — `GetNextShiftBeat`: the loop
    over `GetCampaignBeats()` from the current index, skipping
    non-shift beats and rippless shifts (`RippleTo ==
    ETimelineState::Invalid`) — S04 and J19.4 must never surface
    as the next shift; a dropped ripple check would name S04 as
    the next shift at the start of the campaign.
12. `EchoCampaignDirector.h` — `ECampaignChapterOwner` (`Intro` /
    `Trials` / `Hub`): the generated data file writes
    `ECampaignChapterOwner::Intro` etc. — an enum-value rename in
    either file breaks the generated file at once.
13. `EchoCampaignDirector.cpp` — `GetCurrentBeatProgressText`:
    `FString::Printf(TEXT("Beat %d of %d — %s"), …)` with an
    em-dash literal in the format string (the same pattern as the
    hub director's progress text, also uncompiled — a
    format-string encoding slip would show here first).

## 6. What is NOT yet in C++

- The UMG campaign-progress widget layout itself (WBP_HUD panel)
  — a designer / laptop step. The hook is here: chapter id and
  name, beat text ("Beat N of 214 — <name>"), stage text
  (objective), completed / 214 counts, percent, and all seven
  events.
- The C++ intro director — built in code sprint 32
  (`AEchoIntroDirector`, `Docs/cpp-intro-director.md`): ch. P–5
  have an owner (`Intro`), a place in the order, and a chapter
  director that walks their beats and hands to Trial 1 at S04.
  The campaign director still never walks a beat itself.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded.
- `M_SightOutline`, `P_Smoke`, `NS_Smoke`, `M_EnemyFall`, the 29
  MRQ preset assets, the 4 LevelSequence assets, the
  geometry-collection assets, `BP_Convoy` / `BP_RamCar` /
  helicopter meshes, the four tool .ogg files, the `M_ECHO_Mix`
  SoundMix asset, `M_RippleTear`, `NS_RotorWash`, and the
  `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, `WBP_PauseMenu`
  layouts.
- The epilogue runtime (JE.4–JE.9) — the campaign's ch. E table
  carries all 11 beats, and the C++ epilogue director (code sprint
  35, `Docs/cpp-epilogue-director.md`) now walks the last six.

Open decisions, NOT made here (carried from the task): Trial 1
night vs script 11 AM (`T1_LOOK` stays `"night"`), design-doc
Q1–Q10 (including J19.4's final shot and the save-Ava / Isabella
branching — J19.4's ripple stays UNRESOLVED here), the Miami High
name, and the ending-lens gating question (this director consults
the hub director's derivation and decides nothing). No 1939
Germany rescue content — not built, and not to be built without
Hunter's explicit call. Chapter names are descriptive labels from
`Docs/intro-plan.md`, `Docs/trials-plan.md`, and
`Docs/josh-arc-plan.md`, not Hunter-approved titles.
