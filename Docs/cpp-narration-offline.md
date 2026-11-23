# ECHO — NARRATION table mirror + the next offline tranche (ECHO-CODE-48)

Code sprint 48, Nov 23, 2026. Two things: the TTS engine can
finally enqueue narration captions — `accessibility.py`
NARRATION now has a C++ mirror (`FEchoNarrationData`, 47
captions, generated, field-for-field) — and the offline-covered
QA count grows from 53 to 83 (the trials-deepening tranche, 30
cases, run live in `trials_deepening_offline.py`).

**Status: written and validator-checked, NOT compiled, NOT
playtested.** There is no Unreal toolchain on this VM, so nothing
here has been through UBT/UHT and no PIE session has run. The
first compile and the first PIE session both happen on Hunter's
laptop — see §6.

**Current state:** 129 total commits (128 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 79 headers /
79 sources. 1,072 beats (1,124 in data), 1,282 triggers, 97
quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics,
16 set pieces, 54 anchors, **567 QA cases all NOT RUN** —
**83 offline-covered / 431 pie-only / 53 blocked** (§4).

## 1. The NARRATION table mirror

`Kit/tools/gen_narration_data.py` reads `accessibility.py`
NARRATION and writes `Source/ECHO/Public/EchoNarrationData.h`
+ `Source/ECHO/Private/EchoNarrationData.cpp` — the same
generator pattern as `gen_rescue_data.py` (plain structs, plain
member assignment, no USTRUCT, so nothing depends on USTRUCT
aggregate rules; `cpp_escape` keeps the file pure ASCII, with
the em dashes and the right single quote in the captions as
`\u` escapes).

The table holds all **47 captions**, in NARRATION order, and
the generator asserts what the Python validator asserts:
every caption names a real beat in the beat tables (intro,
quest, josh, trials, anchors, trial1, rivers, historic,
rescue, epilogue), every caption is a bracketed stage
direction, none is empty, and none carries a `(Flag: ...)`
metadata suffix. `FEchoNarrationData` offers `GetCaptions()`,
`FindCaption(BeatId)` (a `const FString*`, null when the beat
has no narration caption), and `HasCaption(BeatId)`.

### Wiring

- **TTS engine** (`UEchoTTSEngine::EnqueueNarration`, code
  sprint 48): looks the caption up in the table, strips the
  brackets (the Python calls `n.strip("[]")` in `tts_queue`),
  then goes through the same `SanitiseLine` + gate as every
  other line — TTS off, or an empty result, queues nothing.
  False when the beat has no narration caption. This closes
  the sprint-47 follow-up: the narration half of the Python
  queue now reaches the engine.
- **Cinematic director** (`AEchoCinematicDirector`, code
  sprint 48): `FindTTSEngine()` (the `FindAudioDirector`
  pattern — the game mode's engine, null when the level runs
  the template game mode) and `EnqueueNarrationForSubtitle`,
  called at all three subtitle-broadcast sites — the Tick
  shot change, the first shot of `PlaySequence`, and the
  assigned narration beat of `PlayReferencedSequence`. A beat
  with no caption is a no-op (most subtitle beats are
  dialogue beats — their lines reach TTS through the dialogue
  director, not here), and a missing engine is a no-op too:
  the subtitle still broadcasts, and the caption is still
  shown by the HUD. The narration line is queued before the
  beat's subtitles, the Python queue's order.
- **HUD** (`AEchoHUD::GetNarrationCaption`, code sprint 48):
  a static `BlueprintPure` that resolves a subtitle beat to
  its caption text (brackets included), or an empty string
  when the beat has no narration caption. The widget calls
  this with `GetCurrentSubtitleBeat()` instead of carrying
  its own copy of the caption table. The HUD still never
  prints captions itself.

### What it deliberately does NOT do

- The platform synth is still unbound (`OnSpeakRequested`
  is null until assigned — a Windows SAPI wrapper, a
  platform plugin, or a Blueprint driving one). With no
  synth bound the narration line stays queued, the fallback,
  exactly like every other line. AC2-03 stays pie-only in
  the audio step: the queue is heard there.
- Objectives / journal reads are still unwired callers
  (`EnqueueLine("objective")` / `EnqueueLine("journal")`
  exist; no director calls them yet — the quest / journal
  directors are the follow-up, as in sprint 47).

## 2. The tranche picked — trials deepenings 2–6 (30 cases)

The triage left 431 PIE-only cases after the save tranche.
The largest coherent tranche that can genuinely be checked
offline is the trials-deepening set — **TD2-01..06,
TD3-01..06, TD4-01..06, TD5-01..06, TD6-01..06 (30 cases)**
— because the Python directors already implement every rule
those cases check, on the live sessions, with no editor:
dialogue choices and their flags, Sight closes reading the
flags, pick / link puzzles, patrol routes, fail states, the
epilogue library lines, and the 3-turn chase checklists.
The other candidate tranches were smaller or not genuinely
offline-able:

- **Detail passes D4–D10 (58 cases):** the largest group on
  paper, but every case's How says "In PIE" — the assertion
  is a visual read ("reads blue", "the sky reads as a real
  place", "no item floats"). The data half is checkable
  (the hex values, the HDRI keys, the dressing counts, the
  one-slug-one-key rule — D6-08 / D7-08 / D8-08 / D9-08 /
  D10-08 already name the offline check), but the case
  itself is the in-engine look. Marking all 58
  offline-covered on data checks alone would overclaim the
  way sprint 47 refused to for the autosave firing path.
- **Historic quests HS + H (22 cases):** the .5 choices, the
  .8 micro-ripples, and the era lists are data-checkable,
  but H-04..H-12 are plays (a timed rescue, a 5-second hold,
  an Echo hunt through Timeline Sight) — only about half
  the tranche is genuinely offline.
- **Rivers interludes RV3-01..12 (12 cases):** flags,
  puzzles, and gates are data-checkable, but the tranche is
  a third the size of the trials one.

The new checker is
`Content/Python/echo_kit/trials_deepening_offline.py`
(`validate_trials_deepening_offline()`, runnable as
`python3 -m echo_kit.trials_deepening_offline` from
`Content/Python`). It runs all 30 flows live and returns a
list of error strings (empty = every flow passes). The triage
generator names it as the validator for all 30 cases
(`trials_deepening_offline.validate_trials_deepening_offline`),
and `cpp_validate.py` calls it live.

| Case | What runs offline |
|---|---|
| TD2-01 / TD3-01 / TD4-01 / TD5-01 | Each trial choice beat offers two options; each option sets its own flag in a fresh GameState via `record_choice`; each followup is non-empty; the beat's trigger is not a shift (the trial outcome is unchanged either way) |
| TD2-02 / TD3-02 / TD4-02 / TD5-02 | Each Sight close's `reads_flags` are exactly the flags the paired choice beat produces, produced earlier in the same chapter |
| TD2-03 / TD2-04 / TD3-03 / TD3-04 / TD4-03 / TD4-04 / TD5-03 / TD5-04 | The pick puzzles solve right and wrong (a wrong pick is rejected with 1 wrong, the right pick completes) |
| TD2-05 / TD3-05 / TD4-05 / TD5-05 | The patrols loop their waypoints inside their maps |
| TD2-06 / TD3-06 / TD4-06 / TD5-06 | No new trial beat is a shift; no new anchor beat touches a fixed point or adds a micro-ripple |
| TD6-01 | Every new gameplay beat has a fail state: retry from the beat itself, fail + consequence text, headache cost 0..100 |
| TD6-02 | The three anchor choices set their flags; the Sight closes read them; the epilogue library lines appear for those flags (`anchor_lines` returns the 3 flagged lines) |
| TD6-03 / TD6-04 | The pick puzzles (roof, seal, list) and the link puzzle (one wrong link, then all three right links) |
| TD6-05 | The pick puzzle (list) and the two 3-turn chase checklists (3 entries each, every trigger exists, labelled turn 1–3) |
| TD6-06 | The eight new patrols loop inside their maps and start on their beats' trigger centres |

### Two things the first run caught (fixed, not waived)

- **Deepening 2 has only four Sight closes, not six.**
  T3B.12d and T5B.7c are pick puzzles with no `reads_flags`
  — my first table listed them as closes and the checker
  failed them. The table now lists the four real closes
  (T2B.12d, T4B.7c, T6B.7c, T7B.7c); the two puzzles are
  covered by the -03 / -04 puzzle checks.
- **Four deepening-6 patrols are `pingpong`, not `loop`.**
  `trials_alley_watch`, `trials_garage_watch`,
  `trials_court_steps`, `trials_garage_guard` reverse at the
  ends instead of walking a ring — but `Patrol.step`
  walks them forever (only `"once"` terminates), so the QA
  case's "loops its waypoints" holds for both modes. The
  check accepts `loop` and `pingpong` and rejects `once`,
  and says so in the error text.

### The honest limit on the TD cases

Those cases say "play the choice" / "walk the patrol" /
"pick the wrong name first". The offline check drives the
same sessions the game runs (`dialogue.open_session`,
`PuzzleSession`, `GameState.record_choice`,
`Patrol.step`'s mode) on the live directors — the rules,
not a re-typed copy of them. The in-engine half (walking
the patrol in PIE, seeing the Sight close name the pick on
screen, the fail replay in play) still needs the laptop —
these cases move to offline-covered on the strength of the
Python run + the C++ table agreement (the trials director
carries the same beats, choices, and patrols — see
`Docs/cpp-trials-director.md`), and this doc says so. The
Sight close's "must name what you picked" is checked as the
`reads_flags` mechanism: the close lists exactly the flags
the choice beat produces. The close's `on_done` text names
both branches generically ("The tenant knows, or she does
not"), so the flag read — not a text match — is the
assertion.

## 3. Triage movement

Counts move 53 / 461 / 53 -> **83 offline-covered / 431
pie-only / 53 blocked (567 total)**. The trials PIE step
(Step 6) drops 37 -> 7 cases (TR-01–07 only); its step
numbering is kept stable, the same way the retired save step
kept its number in sprint 47. No case was invented, no case
was run in-engine. No QA-doc row changed status this sprint
(the TD rows were already NOT RUN; the triage, not the doc,
is the record of coverage). TD6-07 was already
offline-covered (`trials_difficulty`), so the TD prefix now
carries 31 offline-covered cases.

The remaining blocked clusters are unchanged: weapon Blueprints 21,
NPC Blueprints 9, UMG widgets 9, VO recordings 9, tool audio/visuals 2,
Hunter's call 2, hub mannequins 1 (H-11 stays blocked — the 4 hub mannequins are
Hunter's laptop step in `hub_levels.NPCS`, not code).

## 4. Validators (all on the committed tree)

py_compile clean; `cpp_validate` PASSED (incl. the new
narration / offline section + the trials-deepening run live,
30 cases, 0 errors); `echo_validate` PASSED;
`intro_validate` OK (33 beats, 39 triggers, 97 quests);
`campaign_walk` PASSED (214 beats ending The Witness);
`mock_run --all` 0 failures; `audit6` 0 FIX / 18 notes
(pre-existing notes only). Brace/paren/bracket balance 0 on
all touched C++ files with the proper scanner. No gameplay
counts changed (code sprint, not content): 1,072 beats (1,124
in data), 1,282 triggers, 97 quests, 72 encounters, 14
weapons, 98 patrols, 29 cinematics, 16 set pieces, 54
anchors, 567 QA cases (83 offline-covered / 431 pie-only /
53 blocked). C++ module now 79 headers / 79 sources.

## 5. Lines to check first on compile (12)

1. `EchoNarrationData.h` — plain structs, no USTRUCT: UHT
   skips them (the same shape as `EchoRescueData.h`).
2. `EchoNarrationData.cpp` — `static TArray<...>` inside
   `GetCaptions()` (the rescue-data shape).
3. `EchoNarrationData.cpp` — `\u2014` / `\u2019` escapes
   inside `TEXT()` literals.
4. `EchoTTSEngine.cpp` — `RemoveFromStart(TEXT("["))` /
   `RemoveFromEnd(TEXT("]"))` on an `FString`.
5. `EchoTTSEngine.cpp` — `TrimStartAndEndInline()` on an
   `FString`.
6. `EchoTTSEngine.h` — `EnqueueNarration(FName)` as a
   `UFUNCTION` on the existing class.
7. `EchoCinematicDirector.h` — `UEchoTTSEngine*` return type
   with only a forward declaration in the header.
8. `EchoCinematicDirector.cpp` — `FindTTSEngine()` casting
   `GetAuthGameMode()` to `AEchoGameMode`.
9. `EchoCinematicDirector.cpp` — `EnqueueNarrationForSubtitle`
   as a `const` method calling the non-const `FindTTSEngine()`
   (the finder is `const`, like `FindAudioDirector()`).
10. `EchoHUD.h` — `static FString GetNarrationCaption(FName)`
    as a `UFUNCTION(BlueprintCallable, BlueprintPure)`.
11. `EchoHUD.cpp` — dereferencing the `const FString*` from
    `FEchoNarrationData::FindCaption` (null-guarded).
12. `EchoTTSEngine.cpp` — include order: `EchoNarrationData.h`
    after `EchoGameMode.h`.

## 6. Still needs the laptop

Compile the `ECHOEditor` target in UE 5.8 and fix whatever
UBT/UHT reports, starting with the 12 lines above; PIE the
narration flows (play a cinematic with a narration subtitle
beat — e.g. LS_Intro_Funeral / R02 — and confirm the caption
is queued ahead of the beat's subtitles, the HUD resolves it
through `GetNarrationCaption`, and a dialogue beat's subtitle
enqueues nothing extra; with TTS off nothing is queued; with
no synth bound the line stays queued); PIE the trials
deepening flows in Step 6's remaining 7 cases (TR-01–07);
push all 129 local commits from his laptop (the Nov 22 487 MB
bundle covers only through `831bb2b` — a fresh bundle is due,
on his go); play the QA cases in PIE (431 left, all NOT RUN);
build the asset list in `Docs/cpp-compile-readiness-5.md` §6
(M_SightOutline, P_Smoke, NS_Smoke, M_EnemyFall, 29 MRQ preset
assets, 4 LevelSequence assets, SoundMix, geometry-collection
assets, BP_Convoy/BP_RamCar/helicopter meshes, the four tool
`.ogg` files). Everything in "Still needs the laptop" from
§6 of `Docs/cpp-offline-coverage.md` still stands.

## 7. NOT decided here

T1_LOOK stays "night", Q1–Q10 open, Miami High name,
save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
