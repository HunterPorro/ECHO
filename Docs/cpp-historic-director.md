# ECHO C++ — the historic director (ECHO-CODE-26)

Code sprint 26, Nov 22, 2026. The first C++ historic director —
the next big remaining C++ gap before this sprint: the anchor
director (sprint 25) owned anchor STATE — which anchors are
known / reachable, which have been travelled to, the field rig,
the fixed points, the micro-ripples — and the quest director
(sprint 24) owned the historic QUEST chains, but no director
owned a historic chapter's BEAT ORDER: enter H1, walk
H1B.1→H1B.8 beat by beat, make the intervene-vs-distract choice
at the .5 beat, apply the chapter's micro-ripple on completion,
and detect that the chapter is done. This sprint builds the
director that drives the chapter, from a generated table of the
same 40 chapters, 332 beats, 90 choice effects, and 45 beat
effects the Python directors hold — and wires the game mode to
forward every completed beat to it, and the HUD to show the
historic progress.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 107 total commits (106 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 51 headers / 51
sources. No gameplay counts changed (a director + wiring sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97
quests (57 hub + 40 historic), 634 quest beats, 332 historic
beats, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16
set pieces, 54 anchors, 57 micro-ripples, 48 beat effects, 54
arrival beats, 258 dialogue beats, 520 dialogue choices, 520 QA
cases all NOT RUN.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_historic_data.py` | Generator: reads `historic_beats.py` BEATS / CHAPTERS / FIGURES / RETURN_TO / RETURN_MAP / BEAT_EFFECTS / HISTORIC_QUESTS and `dialogue.py` CHOICE_EFFECTS (after `deepen` / `deepen3` / `deepen4.register()`), writes the C++ table |
| `Source/ECHO/Public/EchoHistoricData.h` + `Private/EchoHistoricData.cpp` | GENERATED table: 40 chapters, 332 beats, 90 choice effects, 45 beat effects (plain member assignment, like the quest / dialogue / anchor tables) |
| `Source/ECHO/Public/EchoHistoricDirector.h` + `Private/EchoHistoricDirector.cpp` | `AEchoHistoricDirector`: enter / leave / advance / choice / notify, beat effects, completion detection, progress hook |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `StartHistoricChapter` / `GetHistoricDirector` (the `TActorIterator` pattern, like `StartQuest`) + `OnBeatCompleted` forwards every completed beat to the historic director (after the quest director) |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | Historic-progress binding + getters (`GetHistoricProgressQuestName` / `GetHistoricProgressBeatText` / `GetHistoricProgressStageText` / counts) + forwarded events (`OnHistoricChapterStarted` / `OnHistoricBeatCompleted` / `OnHistoricChapterCompleted` / `OnHistoricChoiceMade` / `OnHistoricProgressChanged`) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_historic_director_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-26 marked done |

No new save fields. The save game is untouched — the director
reads `CompletedBeats`, `Flags`, and `TimelineState` off the
game mode's `CurrentSave` on every call, and writes only
`Flags` (choice flags, ripple flags, flag-only beat effects)
and, through the game mode, `CompletedBeats`.

## 2. The Python rules mirrored, exactly

### 2.1 The tables (generator)

`historic_beats.py BEATS` — 332 beats in 40 chapters (H1: 10,
H2: 11, H3: 10, H4: 10, H5: 11, H6–H40: 8 each). Per beat the
table stores the id, chapter, name, objective, trigger,
mechanic, on_start, and on_done — the quest director's table
already held the historic beats' id / objective / mechanic
(sprint 24), but not the name, trigger, or on_start / on_done
lines, which the chapter walk and the HUD progress panel need.
The generator asserts the chapter shape: the first beat is
`<chapter>B.1`, the last beat's mechanic is `"shift"` (the
portal home), and every chapter's entry state is S3, played as
Josh. The chapter order is `CHAPTERS` order (H1..H40), never
sorted.

`historic_beats.py CHAPTERS / FIGURES` — per chapter the map
(`L_Historic_China105` … `L_Historic_Canaveral1983`), the
figure (Cai Lun … Sally Ride), the year, the place, and the
threat (what the Squad is trying to erase). `RETURN_TO` is
`"13b"` for all 40 chapters and `RETURN_MAP` is
`"L_Josh_FAR"` — the generator asserts both, and the table
exposes them as `GetReturnChapter` / `GetReturnMap`.

`historic_beats.py HISTORIC_QUESTS` — the 40 historic quests,
joined to their chapters by the same quest → chapter map
`gen_quest_data.py` carries (copied from `echo_validate.py`
`_quests` — the only place in Python that joins them). The
generator asserts the pairing (registry index i+1 is chapter
H(i+1)), the way the quest generator does.

`dialogue.py CHOICE_EFFECTS` — 90 historic entries across 45
beats, AFTER `deepen.register()` / `deepen3.register()` /
`deepen4.register()` (sprint 23/25 lesson: the register()
merges add data at import time — deepen4 merges the H1B.7b /
H3B.7b / H5B.7b choice effects). Every `.5` beat has exactly
the two tags (intervene / distract); the other dialogue beats
have exactly two tags as well (H2B.4 warn_lorenzo /
warn_giuliano, H4B.4 speak_imhotep / warn_overseer, H1B.7b
give / keep, H3B.7b copy / leave, H5B.7b rub / leave). H5B.4
is the one dialogue-mechanic historic beat with NO choice
entries: a tone-only pick, recorded but with no flag — the
generator asserts it is the only one.

`historic_beats.py BEAT_EFFECTS` — 45 entries: 43
micro-ripples (one per chapter's final `.8` beat, plus
H1B.7a take_sample, H2B.7b ring_bells, H4B.7b keep_chisel)
and 2 plain flags (H2B.7 `echo_medici_coin`, H5B.7
`echo_archimedes_mirror`). The generator asserts every
ripple key exists in the merged `MICRO_RIPPLES` (after the
register() calls) and that NO historic beat touches a fixed
point — the figures are not in `FIXED_POINTS`, and the
validator enforces that too.

The generator pins the counts (40 / 332 / 90 / 45 / 43) and
fails loudly if the Python directors add one — bump the pins
when that happens, the way the quest generator pins 97 / 302
/ 332 / 634. The generated `.cpp` is pure ASCII: the only
non-ASCII characters in the historic tables are em dashes
(U+2014) and curly quotes / apostrophes, written as `\u`
escapes. The validator decodes the escapes and compares the
real strings (§4, test hook 1).

### 2.2 The chapter walk is the quest walk, per chapter

The Python directors have no separate stage list for a
historic chapter either. A chapter's beats ARE its stages, in
order: `historic_beats.next_beat` returns the first beat not
in `completed_beats`. The director mirrors that exactly: the
current beat is the first uncompleted beat of the active
chapter's chain, derived from the save's `CompletedBeats`
every time it is read (`GetBeatIndexFromSave`). No new save
field remembers where a chapter stands — a reload resumes at
the first uncompleted beat, and a beat completed by another
director is picked up the next time the beat is read. The
active chapter id itself is runtime state only
(`historic_runtime STATE["chapter"]` is runtime-only too);
`BeginPlay` resumes the first started-but-unfinished chapter
in H1..H40 order — a chapter with at least one beat complete
and at least one still open. A fresh save resumes nothing;
level code calls `EnterChapter`. One chapter at a time: if
beats of two chapters are partial, the first in order wins,
and `EnterChapter` replaces it — level code enters exactly
the chapter the player travelled to.

`EnterChapter` mirrors `historic_runtime._activate_chapter`:
the chapter must exist, a save must be loaded, the chapter
must not be complete, and the current timeline state must be
in the chapter quest's `available_in` (S3 / S3a / S4) — read
off `FEchoQuestData`, the same table the quest director reads
for its accept gate, so the two directors can never disagree
about it. It sets the active chapter, marks the chapter open
through the anchor director (`MarkAnchorOpen`, best effort —
the handoff flag is the anchor director's write), and
best-efforts the quest director's accept (game mode
`StartQuest` on the chapter's quest id, so the quest tracks
the chapter being walked). Entering a new chapter replaces
the active one. It does NOT jump to the chapter's map — level
code calls `TravelToAnchor` first, and this director never
calls `JumpToAnchor` (the validator checks that).

`AdvanceBeat` mirrors `historic_runtime._complete`: the beat
must be the current beat of the active chapter. The beat's
effect applies first (BEAT_EFFECTS, §2.4), then the beat
reports to the game mode's `OnBeatCompleted` (mark + autosave
check, sprint 21/22 — and the quest director's
`NotifyBeatCompleted` picks it up inside that call, §2.5),
`OnHistoricBeatCompleted` fires, and when the beat was the
chain's last, the chapter finishes (`FinishChapter`, §2.6).

`NotifyBeatCompleted` is the cross-director path: the game
mode's `OnBeatCompleted` forwards every completed beat here,
after the quest director. When the beat is the active
chapter's current beat, the chapter advances WITHOUT
re-reporting the beat (it is already marked — that is why
this was called) — but the beat's effect STILL applies, because
the reporting director does not apply BEAT_EFFECTS
(`historic_runtime._complete` does). The normal case is a
historic dialogue beat played through the dialogue director:
it reports the beat, and this advances the chapter. A
re-entrancy guard (`bReportingBeat`) covers the case where
this director itself reported the beat: the nested
notification is skipped, and the outer call does the broadcast
and the finish check exactly once — no double broadcast, no
double completion. The beat's state is checked BEFORE the
effect applies on both paths: an already-complete beat
refuses on the report path, and a beat the save does not mark
complete is a stale forward on the notify path — so a stale
forward never applies an effect for a beat that never
completed.

`LeaveChapter` clears the active chapter with no save write
(the completed beats stand, so re-entering resumes at the
first uncompleted beat). The return shift is level code's job
(§2.6).

### 2.3 The choice — HOW, not whether

`RecordHistoricChoice` mirrors `dialogue.py CHOICE_EFFECTS`
for the historic beats. The `.5` beat of every chapter is the
save choice — HOW, not whether: intervene (the Squad sees
your face, flag `squad_knows_josh`) or distract (the Squad
never sees you, flag `squad_blind`). Both save the figure;
the micro-ripple is applied by the chapter's final beat,
never by the choice — the validator checks that the `.5`
entries carry no `micro_ripple`. The other dialogue beats
have their own pairs (warn one brother, speak to Imhotep or
warn the overseer, give the inkstone or keep it, copy the
letter or leave it, take a rubbing or leave the circles);
some picks set no flag at all (H2B.4 `warn_giuliano` —
Giuliano dies anyway, history not the Squad — and H4B.4
`warn_overseer`), and H5B.4 has no entries at all, so any tag
for it refuses here and level code completes it with
`AdvanceBeat` instead.

The choice's flag sets on the save (NAME_None for a tone-only
pick sets nothing), `OnHistoricChoiceMade` fires with the
beat, the tag, the flag, and the follow-up line, and the beat
completes through `AdvanceBeat` (effect + report + broadcast
+ finish check). This is the path for level code driving a
choice WITHOUT the dialogue director. A beat played through
the dialogue director (game mode `PlayDialogue`) already set
the flag (`RecordDialoguePick`) and reported the beat — this
director picks it up through `NotifyBeatCompleted` and
advances without re-setting the flag or re-reporting the beat.
The flag Add is idempotent, so a choice recorded twice
(dialogue director, then this one) sets the flag once.

### 2.4 Beat effects — the ripple, through the anchor director

`ApplyBeatEffect` mirrors `historic_runtime._complete`'s
BEAT_EFFECTS step. The chapter's final beat applies its
micro-ripple: through the anchor director when one is placed
(`ApplyMicroRipple`, so its `OnMicroRippleApplied` broadcast
fires and the HUD shows the effect line), and otherwise by
setting the ripple flag straight onto the save (read from
`FEchoAnchorDirectorData` — the same table the anchor
director reads). Either way the flag lands exactly once:
`ApplyMicroRipple` is already-done-safe, and a flag Add is a
set add. The two flag-only beats set their flag straight onto
the save (`echo_medici_coin`, `echo_archimedes_mirror`). No
historic beat touches a fixed point — there is no snap-back
path here, and the generator asserts that.

One ordering note, stated plainly because it is easy to get
backwards: on the report path the effect applies BEFORE the
beat is reported. The quest director's `NotifyBeatCompleted`
runs inside the report, and the finish check after it must
see the ripple flag set — the way `_complete` applies the
effect before advancing to the next beat.

### 2.5 The quest-director split

This is the one split the next sprint must not blur, so it is
stated here in full:

- **The historic director owns BEAT ORDER and completion
  DETECTION.** The quest director owns the historic QUEST:
  its accept gate (`available_in`), its stage chain (the same
  332 beats), and the completion FLAG
  (`historic_<chapter>_complete`) plus the Erased log.
- **One beat, one report, two readers.** Every beat this
  director completes goes through the game mode's
  `OnBeatCompleted`, which forwards it to the quest director
  FIRST and then to this director. The quest director advances
  its stage; when the beat was the chain's last, it writes the
  flag (`FinishQuest` — hub quests land in `QuestsDone`,
  historic quests get the flag, never `QuestsDone`, no scrip,
  no trust). This director then detects the finish from
  `CompletedBeats` and broadcasts
  `OnHistoricChapterCompleted`.
- **This director never writes the completion flag and never
  touches `QuestsDone`.** The validator enforces both by
  source inspection (`historic_%s_complete` and `QuestsDone`
  must not appear in `EchoHistoricDirector.cpp` at all).
  `IsChapterComplete` reads `CompletedBeats` (every beat of
  the chain marked — `next_beat` is None), never the flag, so
  a chapter finished by another director is detected here.
  The flag-name builders on the chapter spec
  (`GetHistoricOpenFlag` / `GetHistoricCompleteFlag`) are READ
  helpers only — the anchor director writes the open flag,
  the quest director writes the complete flag.
- **If no quest director is placed**, `EnterChapter` still
  walks the chapter and `IsChapterComplete` still reads true
  when the beats are done — but the
  `historic_<chapter>_complete` flag is never written,
  because nothing owns that write then. Level code must place
  both directors in a historic level; the HUD progress hook
  works with the historic director alone.

### 2.6 Completion — detection here, flag there, shift elsewhere

When the last beat completes, `FinishChapter` broadcasts
`OnHistoricChapterCompleted` (chapter + quest id) and clears
the active chapter. The quest director's `FinishQuest` already
ran on the same beat report (the game mode forwarded the beat
to it inside the report, before this director's finish check)
— so the `historic_<chapter>_complete` flag is already on the
save by then, when a quest director is placed. This director
only detects the finish and broadcasts it; it never writes
the flag itself (§2.5).

`FinishChapter` does NOT set the chapter to 13b or load
`L_Josh_FAR` — the return shift is level code's job (game
mode `SetChapter` + the loader, using `GetReturnChapter` /
`GetReturnMap`). The Python `_advance_chapter` returns the
map for the caller to load; setting the chapter without
loading the map would leave the player in the historic map
with chapter 13b — inconsistent — so the C++ keeps the
finish and the shift apart, and the split is stated here, not
silent. The same split as the anchor director's
`MarkAnchorComplete` (sprint 25).

## 3. Wiring

| Piece | Call |
|---|---|
| Level code | `AEchoGameMode::StartHistoricChapter(ChapterId)` → `TActorIterator` finds the placed `AEchoHistoricDirector` → `EnterChapter` (same shape as `StartQuest`); travel to the chapter map first with `TravelToAnchor` |
| Level code | `AEchoHistoricDirector::AdvanceBeat(BeatId)` when the beat's gameplay completes (trigger walk, hold, checklist, sight, collectible, puzzle, stealth — the director checks only the beat id; the mechanic string on the beat tells level code what completes it) |
| Level code | `AEchoHistoricDirector::RecordHistoricChoice(BeatId, Tag)` for a choice beat driven without the dialogue director; `AEchoGameMode::PlayDialogue(BeatId)` for one driven through the dialogue director (the flag + report come from there, this director picks the beat up through `NotifyBeatCompleted`) |
| Other directors | `AEchoGameMode::OnBeatCompleted` forwards every completed beat to the placed historic director's `NotifyBeatCompleted` (after the quest director) — a historic dialogue beat completes the chapter through this path |
| Game mode | `AEchoGameMode::GetHistoricDirector()` for level code and the HUD |
| HUD | Binds the placed historic director in `BindWorldActors` (re-tried in `Tick` while unbound, like the quest / anchor directors) and forwards the five events as `BlueprintImplementableEvent`s, plus `OnHistoricProgressChanged` on every progress change |
| Widget | `AEchoHUD::GetHistoricProgressQuestName()` / `GetHistoricProgressBeatText()` / `GetHistoricProgressStageText()` / `GetHistoricProgressCompletedBeats()` / `GetHistoricProgressTotalBeats()` for the historic-progress panel; `GetHistoricDirector()` for `EnterChapter` / `AdvanceBeat` / `RecordHistoricChoice` |
| Save | `Flags.Add` on choice flags, ripple flags, and flag-only beat effects; `CompletedBeats` is the chapter memory (written by the game mode's `OnBeatCompleted`); the `historic_<chapter>_complete` flag is written by the quest director, never here |

The game mode's `CurrentSave` is the state source: the
director reads `TimelineState`, `CompletedBeats`, and `Flags`
off it on every call — nothing is cached on the director
except the active chapter id, so a save loaded after the
director starts is picked up immediately (except the active
chapter itself, which `BeginPlay` resumes from the save).

## 4. Validation

`cpp_validate.py` gains `validate_historic_director_classes()`,
hooked into `main()` after the sprint-25 section. It checks:

- The files, the class / struct / delegate declarations, and
  the generator pins (40 / 332 / 90 / 45 / 43, the three
  `register()` calls, the quest → chapter map).
- The director's behaviour by source inspection: the enter
  gate (`AvailableIn.Contains(Save->TimelineState)`, the
  done refusal), the open-flag mark and quest accept
  (`MarkAnchorOpen` / `StartQuest`, best effort), the beat
  rule (chain membership + earlier beats complete), the
  effect apply (anchor-director ripple with the
  `FEchoAnchorDirectorData` fallback, the choice flag), the
  report (`ReportBeatCompleted` → `GameMode->OnBeatCompleted`),
  the re-entrancy guard (`bReportingBeat`), the finish check
  (`GetBeatIndexFromSave(*Spec) < 0`), the resume in
  `BeginPlay`, and the three deliberate negatives — no
  `QuestsDone`, no `historic_%s_complete` write, no
  `JumpToAnchor`, no `SetChapter` anywhere in the director.
- The wiring: game mode (`StartHistoricChapter` /
  `GetHistoricDirector`, `TActorIterator`, `EnterChapter`,
  `OnBeatCompleted` → `NotifyBeatCompleted` after the quest
  director), HUD (binding, progress getters, events).
- **Test hook 1 — the generated table matches the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per chapter, one sub-block per beat, one
  block per choice effect, one block per beat effect; the
  `\u` escapes are decoded first) and every field is compared
  against the live Python tables: every chapter's quest /
  figure / year / place / threat / map (the quest checked
  against the generator's own map, the same copy
  `gen_quest_data.py` carries), every beat's id / name /
  objective / trigger / mechanic / on_start / on_done (in
  order), every choice's tag / flag / followup (90), and every
  beat effect's ripple anchor / act and flag (45). The chapter
  order must be H1..H40.
- **Test hook 2 — a historic quest completion sets the right
  flag without touching QuestsDone.** Simulated in Python
  (complete every H1 beat; `next_beat` is None; the flag
  `_advance_chapter` records is `historic_h1_complete`;
  `historic_runtime.py` never calls `complete_quest`; the
  H1 beats leave `Q_HIST_CHINA` out of `quests_done`) and
  checked in C++ by source inspection (the quest director's
  historic branch writes the flag; the historic director
  writes neither the flag nor `QuestsDone`). Plus the
  intervene-vs-distract rule in Python: H1B.5 intervene sets
  `squad_knows_josh`, distract sets `squad_blind`, neither
  applies the micro-ripple (H1B.8 applies `save_cai_lun`).
- The doc pins (40, 332, 90, 45, `ECHO-CODE-26`, the method
  names, `squad_knows_josh`, `squad_blind`,
  `IsChapterComplete`, `GetCurrentBeatProgressText`,
  `WBP_HUD`, and the not-yet-in-C++ list), and the
  closed-ticket check (no TODO `(ECHO-CODE-26)` in `Source`
  or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The
campaign walk is unaffected: it completes historic beats
through the Python directors, and no C++ historic state
changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 107 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-26
   addition to the consolidated first-compile list in
   `Docs/cpp-beat-hook-audit2.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the historic director: place an
   `AEchoHistoricDirector`, an `AEchoQuestDirector`, and an
   `AEchoAnchorDirector` in the hub level, load a save at S3
   with the `field_rig` flag — `GetAvailableChapters()` must
   list all 40 chapters and the HUD progress panel must be
   empty (no chapter active). Call
   `StartHistoricChapter("H1")` — the quest director must
   show `Q_HIST_CHINA` active and the HUD must show "Paper,
   105 CE" with "Beat 1 of 10 — Arrival, Luoyang 105". Call
   `AdvanceBeat("H1B.1")` — the save's `CompletedBeats` must
   contain it and the progress must read "Beat 2 of 10 — The
   Workshop". Call `AdvanceBeat("H1B.3")` out of order — it
   must refuse and change nothing. Call
   `RecordHistoricChoice("H1B.5", "distract")` after advancing
   to it — the save's `Flags` must contain `squad_blind` and
   NOT `squad_knows_josh`, and the beat must be complete.
   Play `H1B.5` again through the dialogue director instead —
   the flag must set once and the chapter must advance once.
   Advance H1B.6–H1B.8 — the save's `Flags` must contain
   `historic_h1_complete` (written by the quest director)
   and the ripple flag for `save_cai_lun`, `QuestsDone` must
   NOT contain `Q_HIST_CHINA`, and `OnHistoricChapterCompleted`
   must fire with (H1, Q_HIST_CHINA). Call
   `EnterChapter("H1")` again — it must refuse (complete).
   Call `EnterChapter("H99")` — it must refuse (unknown).
   Remove the quest director from the level and repeat the
   H2 walk — the chapter must still complete and
   `IsChapterComplete("H2")` must read true, but
   `historic_h2_complete` must NOT be set (nothing owns that
   write then).

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoHistoricData.h` — `GetHistoricOpenFlag` /
   `GetHistoricCompleteFlag` inline:
   `FName(*FString::Printf(TEXT("historic_%s_complete"),
   ...))` with `ChapterId.ToString().ToLower()`.** The same
   `FString`-to-`FName` construction the quest data's
   `GetHistoricCompleteFlag` uses (sprint 24 #1, still open)
   — plus a `ToLower()` call on the temporary `FString`
   returned by `ToString()`. If UBT/UHT rejects either, build
   the name in the `.cpp` instead.
2. **`EchoHistoricData.cpp` — `static const TArray<FName>
   Order = { FName(TEXT(...)), ... }` in
   `GetChapterOrder`.** A static local `TArray` built from an
   initializer list — the same shape as the `CheckpointBeats`
   static `TSet` in `EchoGameMode.cpp` (audit2 §4 #7, still
   open) and the quest order (sprint 24 #2, still open). If
   UBT rejects it, build the order with `Order.Add(...)`
   calls.
3. **`EchoHistoricData.h` — `FindBeat` returning a pointer
   into a `TArray` (`return &Beat;` inside a range-for over
   `Beats`), and `FindChapterForBeat` returning a pointer
   into a `static TMap` value.** The same shape as the anchor
   data's `FindMicroRipple` (sprint 25 #1, still open) — the
   tables are built once and never appended to after, so in
   practice the pointers stay valid; confirm anyway.
4. **`EchoHistoricDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_FourParams` with an `FString` parameter
   (`FOnHistoricChoiceMade`).** Dynamic delegates with
   `FString` params are standard, and the anchor director
   already has a four-param delegate with one (sprint 25 #3,
   still open) — confirm UHT accepts the arity and the
   `FString` here too.
5. **`EchoHistoricDirector.h` — `DECLARE_DYNAMIC_MULTICAST_
   DELEGATE_ThreeParams` with two `int32` parameters
   (`FOnHistoricProgressChanged`).** The first three-param
   delegate in the module with two ints — confirm UHT
   accepts it.
6. **`EchoHistoricDirector.h` — `static UFUNCTION(BlueprintCallable,
   BlueprintPure)` (`GetReturnChapter` / `GetReturnMap`).**
   Static `UFUNCTION`s are used in the module already
   (`IsAutosaveCheckpointBeat`, sprint 21; the anchor
   director's `GetReturnChapter`, sprint 25 #4, still open)
   — confirm the `FName` return is picked up the same way.
7. **`EchoHistoricDirector.cpp` — `FString::Printf(TEXT("Beat
   %d of %d — %s"), BeatIndex + 1, Spec->Beats.Num(),
   *Spec->Beats[BeatIndex].Name)` in
   `GetCurrentBeatProgressText`.** `Beats.Num()` returns
   `int32`, matching `%d`; the em dash is a literal in the
   format string, the same shape as the quest director's log
   lines — confirm the literal survives the source encoding
   (the file is UTF-8, like the rest of the module).
8. **`EchoHistoricDirector.cpp` — `FindAnchorDirector` /
   `FindGameMode` using `TActorIterator` / `Cast` on
   `World->GetAuthGameMode()`.** The same shape as the
   quest director's `FindSaveGame` and the anchor director's
   `FindTimeTravelManager` — confirm the includes resolve
   (`EngineUtils.h` for the iterator, `EchoGameMode.h` for
   the cast).
9. **`EchoGameMode.cpp` — `OnBeatCompleted` now calls
   `GetHistoricDirector()` on every beat completion, after
   `GetQuestDirector()`.** Two `TActorIterator` scans per
   beat — the same cost as the quest scan alone (sprint 24
   #6, still open) — but confirm no re-entrancy surprise:
   `NotifyBeatCompleted` applies the beat effect (a ripple
   through the anchor director) and can broadcast
   `OnHistoricChapterCompleted` while `OnBeatCompleted` is
   still on the stack. The `bReportingBeat` guard covers the
   director's own report; confirm the broadcast itself is
   safe mid-`OnBeatCompleted`.
10. **`EchoHUD.cpp` — `GetHistoricProgressCompletedBeats` /
    `GetHistoricProgressTotalBeats` calling
    `CachedHistoricDirector->GetActiveChapterId()` inside the
    getter.** A chained call on the cached director pointer
    with a null check one line above — confirm no UHT
    complaint about the call chain in a `BlueprintPure`
    getter.
11. **`EchoHistoricDirector.h` — `const
    FEchoHistoricChapterSpec& GetBeatIndexFromSave(const
    FEchoHistoricChapterSpec& Spec) const` taking a generated-
    table struct by const reference.** Passing a plain
    (non-`USTRUCT`) struct by const reference into a director
    method — the quest director passes its `USTRUCT` spec the
    same way (sprint 24 #8, still open); confirm no UHT
    complaint about the plain-struct type here.
12. **`EchoHistoricData.h` — a generated header with four
    plain `struct`s (no `USTRUCT`/`UCLASS`) that includes only
    `CoreMinimal.h`.** Same shape as the anchor data header
    (sprint 9 #11 / sprint 25 #12, still open) — confirm UHT
    is happy with it.

## 6. What is NOT yet in C++

- The UMG widget layout itself (the WBP_HUD historic-progress
  panel) — a designer / laptop step. The HUD exposes the
  progress (quest name + beat text + stage text + completed /
  total counts) and forwards the five historic events; the
  widget binds to those. No widget exists yet to show them.
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
- The C++ trials director exists now (code sprint 27 — see
  `Docs/cpp-trials-director.md`), and the anchor chapters
  (A2/A3/A4) have their own chapter director (code sprint 28 —
  see `Docs/cpp-anchor-chapter-director.md`). This director owns
  the historic CHAPTERS (H1..H40 beat order, choices, ripples,
  completion detection); the Trials (T1..T7) are walked by the
  trials director.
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
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
