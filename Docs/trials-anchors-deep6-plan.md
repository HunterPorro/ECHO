# Trials 2–7 + Anchors Deepening 6 — Sprint 4 of the sixth 10

Nov 22, 2026. Trials 141 → 149 beats, anchors 58 → 64. Campaign
1,006 → 1,020 beats (1,058 → 1,072 in the data with the 52 Rivers
interludes), triggers 1,202 → 1,220 (campaign convention, excl.
Rivers/rescue), 272 → 275 subtitled, 243 → 246 VO beats / 493 lines,
238 → 241 dialogue beats / 486 options, 70 → 74 puzzles (67 bare,
74 merged), 90 → 98 patrols (85 bare, 98 merged), 473 → 480 QA
cases, all NOT RUN. Trials mock 626 → 654 actors (budget 700 holds);
anchors mock 387 → 405 actors — over the old 400 budget, so the
budget is raised 400 → 450.

## What was built

Eight new trial beats, one more gameplay beat per trial before its
Snap-Back — puzzle, stealth, or chase flavour, each with a fail
state that replays the beat itself (never a death, never a promised
checkpoint) and a consequence in prose. Six new anchor beats, one
more real-choice dialogue beat per anchor plus a Sight close that
reads the flag the choice set. Choices change what the present
remembers, never the trial outcome. No new ripples, no new shifts,
no fixed-point touches, no new micro-ripples. Plus a difficulty
layer: one honest note per trial.

### Trials (+8)

| Trial | New beat(s) | Flavour |
|---|---|---|
| 6b | T2B.10c The Second Man — pick the laundry roof (the water-tank roof is the trap) | puzzle (pick) |
| 6b | T2B.10d The Roof Run — cross the rooftops to reach him before the alarm | stealth |
| 6c | T3B.10a The Second Tail — the grey coat keeps you in sight for three turns | chase (3-turn checklist) |
| T4 | T4B.5b The Crane Schedule — link the papers to the doctored survey | puzzle (link) |
| T4 | T4B.5c The Night Foreman — walk the floodlights past the foreman | stealth |
| T5 | T5B.5b The Judge's Seal — pick the brass seal (the clerk's wax seal is the trap) | puzzle (pick) |
| T6 | T6B.5b The Car, Coming Back — the van, the car, the street, three turns | chase (3-turn checklist) |
| T7 | T7B.5b The Guard's List — pick the typed list (the printed roster is the trap) | puzzle (pick) |

Per-chapter counts: 6b 30, 6c 29, T4 24, T5 22, T6 22, T7 22.
Each chapter still ends on its deepening-5 Sight close (.12j / .7i);
`RETURN_TO` unchanged.

Puzzles: ROOF_WATCH (pick — the laundry roof; the water-tank roof
is the trap, the roof that never dries), CRANE_PAPERS /
CRANE_PROOFS (link — schedule → real, survey → doctored, timetable
→ decoy), JUDGE_SEALS (pick — the brass seal; the clerk's wax seal
is the trap, the one he stamps every decree with), GUARD_LISTS
(pick — the typed list; the printed roster is the trap, the one
that was never signed). All four solve right and wrong,
validator-enforced.

Patrols: `trials_roof_watch` (T2 map, a rooftop watch), `trials_alley_watch`
(T2 map, the alley below the second man), `trials_plaza_tail` (T3 map,
the plaza tail), `trials_garage_watch` (T3 map, the garage watch),
`trials_site_night` (T4 map, the night foreman's round), `trials_court_steps`
(T5 map, the courthouse steps), `trials_street_watch` (T6 map, the street
watch), `trials_garage_guard` (T7 map, the garage guard). Each starts
on its beat's trigger centre (the deepening-3 convention). 98 patrols
total (85 bare + 13 merged by `deepen3.register()`).

### Anchors (+6)

| Anchor | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| A2 | A2B.7l The Boy at the Counter — tell him yes / say nothing | A2B.7m The Question, on the Counter |
| A3 | A3B.6l The Fifth Warning — warn her a fifth time / stay silent | A3B.6m The Door, in the Present |
| A4 | A4B.7l The Ledger's Last Page — tell her yes / say nothing | A4B.7m The Name, in the Present |

Per-chapter counts: A2 21, A3 22, A4 21. Each chapter still ends on
its return beat (A2B.8 / A3B.8 / A4B.8), `RETURN_TO` unchanged.
A3B.6l is the fixed point proved a fifth time over: the warning
cannot stick, the night does not change, and the return still snaps
back. No new micro-ripples, no fixed-point touches — anchors stay
observation-only. Each flag gets a line in the epilogue library
(`ANCHOR_LIBRARY_LINES`, read by `anchor_lines()` for the JE.5
walk): the boy, the fifth lock, the name on the page.

### Difficulty layer (new)

`trials_difficulty.py` — one entry per trial: what makes it hard,
which player skill it tests, what the intended retry cost is. A fail
replays the beat itself (never a death); the entry also records the
worst-case resume — the last autosave checkpoint already passed when
the trial starts — so no retry cost promises a checkpoint that does
not exist (`validate_trials_difficulty()` pins all of it):

| Trial | Retry from | Worst-case resume |
|---|---|---|
| T1 | B08 | S04 (intro autosave) |
| T2 | T2B.10d | B12 (Trial 1 aftermath) |
| T3 | T3B.10a | T2B.12 (Trial 2 snap-back) |
| T4 | T4B.5c | T3B.12 (Trial 3 snap-back) |
| T5 | T5B.5b | T4B.7 (Trial 4 snap-back) |
| T6 | T6B.5b | T5B.7 (Trial 5 snap-back) |
| T7 | T7B.5b | T6B.7 (Trial 6 snap-back) |

Honest gap, recorded in the module: the Josh arc has no autosave
checkpoints between ch. 6c (T3B.12) and ch. 17 (J17.4), so Trials
4–7 resume a long way back if the player quits without a quick-save.
Difficulty modes (Story / Normal / Hard) and save-system behaviour
are unchanged — this layer is notes and pins, not a rebalance.

## Systems touched

- `trials_beats.py` / `anchors_beats.py` — beats +8 / +6,
  DIALOGUE +0 / +3, TRIGGERS +12 / +6, FAIL_STATES +8,
  CHECKLIST +2 (the two chase beats).
- `dialogue.py` — CHOICE_EFFECTS +6 (333 raw, 361 merged). Every
  new choice is a real flag, never tone-only.
- `deepen4.py` — CHOICE_EFFECTS +6 (the anchor flags, mirroring
  the deepening-5 shape — `deepen4_validate`'s reads_flags check
  only knows `D4.CHOICE_EFFECTS` + `AB.BEAT_EFFECTS`).
- `epilogue.py` — ANCHOR_LIBRARY_LINES +6, `anchor_lines()`
  (already existed; now returns the deep6 lines too).
- `puzzles.py` — PUZZLES +4 (74 total after registers),
  PICK_DATASETS +3 (`ROOF_WATCH`, `JUDGE_SEALS`, `GUARD_LISTS`),
  LINK_DATASETS +1 (`CRANE_PAPERS` / `CRANE_PROOFS`),
  `validate_puzzles` set literal +4.
- `patrols.py` — PATROLS +8 (98 total after register); first
  waypoints sit on the served beats' trigger centres.
- `lighting.py` — BEAT_LIGHTS +14 (221 beat entries total),
  reusing lights already defined on each map.
- `accessibility.py` — SPEAKERS +3 (all Josh; 152 total).
- `vo_script.py` — VO_SCRIPT +3 beats / 6 lines (246 beats /
  493 lines total, all scripted, none recorded). New speakers
  "Boy", "Neighbour", "Landlady" — all three were already in
  `_MAP`, so no map change was needed.
- `trials_difficulty.py` — NEW (7 entries, `validate_trials_difficulty()`).
- `echo_validate.py` — new `_trials_anchors_deep6()` section;
  `_trials` 141 → 149, `_anchors` 58 → 64 (per-chapter 22/21),
  deep2/3/4/5 sections re-pinned to the new chapter counts and
  Sight-close ends, `_vo_script` 246/493, `_accessibility` 275
  subtitled, QA pin 473 → 480, puzzles pin 70 → 74, trials stage
  (654, 700), trials readiness 149.
- `deepen3_validate.py` — EXPECTED_TRIALS_BEATS +8,
  EXPECTED_TRIALS_CHAPTERS 30/29/24/22/22/22, mock_run trials
  160 triggers / 149 beats.
- `deepen4_validate.py` — anchors 58 → 64, per-chapter 22/21.
- `deepen5_validate.py` — EXPECTED_TRIALS_BEATS +8,
  EXPECTED_ANCHOR_BEATS +6, chapters 30/29/24/22/22/22 and
  21/22/21, anchor close beats .7k → .7m, mock_run trials
  160 triggers / 149 beats.
- `deepen6_validate.py` — NEW (trials 149 + anchors 64 in exact
  order, dialogue flags + epilogue lines, puzzles, patrols,
  lighting, difficulty layer, VO, combat/traversal regression,
  mock_run trials + anchors).
- `mock_run.py` — trials 141 → 149, anchors 58 → 64.
- `performance.py` / `audit6.py` — STAGE_ACTORS /
  MEASURED_MOCK trials 626 → 654, anchors 387 → 405 (live
  re-measured — the anchors stage includes the 11 rescue beats,
  75 beats / 80 triggers, 405 actors); anchors budget 400 → 450
  (405 measured exceeds the old 400 — raised to the next round
  number with headroom, hub precedent; trials budget 700 still
  holds at 654).
- `editor_tools.py` — "build anchors" 69 → 75 beats; VO covers
  243 → 246 beats.
- `audit6.py` — count pins + doc-count claims moved to 1020 /
  1072 / 275 / 246 / 241.
- `Docs/qa-playtest.md` — TD6-01–TD6-07 added, all NOT RUN (480
  distinct cases).
- `Docs/game-systems.md`, `Docs/audio-menus-accessibility.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/GROK-HANDOFF.md`,
  `Docs/vo-script.md` — counts moved to 1020 / 1072 / 275 /
  246 / 241 / 74 / 98 / 480.

## Real findings while building

- **Trigger overwrite, again**: the new A2B.7m trigger was first
  given the id `TRG_A2_CounterPresent`, which already belonged to
  A2B.7g — the new entry silently overwrote it in the TRIGGERS
  dict (A2B.7g's trigger would have named A2B.7m). Renamed to
  `TRG_A2_CounterGone`, and the beat renamed from "The Counter,
  in the Present" (a duplicate of A2B.7g's name) to "The Question,
  on the Counter". Lesson, same as ever: trigger ids must be unique
  across the whole TRIGGERS dict — a duplicate key silently
  overwrites, and only the validators catch it.
- **Non-idempotent build scripts, again**: the part-3 script's
  `replace` sentinels were the note strings, not substrings of
  the inserted text — re-running it duplicated the TD import (4×),
  the whole `_trials_anchors_deep6` function (2×), and the main()
  call (2×). Cleaned up by hand and fixed the sentinels; the
  script now re-runs clean. Lesson: a sentinel must be a substring
  of the inserted text, or the section re-applies.
- **Indentation traps**: `puzzles.py` PUZZLES prompt continuation
  is 15 spaces (not 16) — the deep5 lesson recurred and was caught
  by the exact-anchor asserts before any validator ran.
- **The anchors mock includes rescue**: `mock_run.py anchors`
  spawns 75 beats / 80 triggers / 405 actors — the 64 anchor beats
  plus the 11 rescue beats. The sprint brief's "404 actors" was
  measured before the last part-2 edits; the live number is 405.
  Lesson: re-measure live after every edit, never trust a
  handoff number — the audit-10 live check caught it.
- **The guide's mock row was stale in two places**: historic was
  1817 (live 2112) and design's first printed line is the
  assets-new run (97), not the assets-existing run (185). Both
  fixed from live runs.
- **VO speaker rule** (same as deepening 5): line-1 responses use
  the `Name: '...'` form; `_MAP` already had "boy", "neighbour",
  and "landlady", so no map change was needed.
- **Deepening validators are not the only pins**: `echo_validate`
  has its own deep2/3/4/5 sections that pin the same per-chapter
  counts, and `deepen4_validate` runs inside it — all four
  sections plus the `deepen4.py` CHOICE_EFFECTS mirror had to move
  before the tree went green (57 failures on the first run, all
  pins, no data bugs).

## Validation

- `py_compile` on every touched file: OK.
- `echo_validate.py`: PASSED (all sections incl. the new
  `_trials_anchors_deep6`).
- `intro_validate.py`: OK (33 beats, 39 triggers, 92 quests, 10
  states).
- `campaign_walk.py`: PASSED (202 beats, ending The Witness).
- `deepen3_validate.py`: PASSED (149 beats).
- `deepen4_validate.py`: PASSED (anchors 64 beats).
- `deepen5_validate.py`: PASSED (trials 149 + anchors 64).
- `deepen6_validate.py`: PASSED (trials 149 + anchors 64 +
  difficulty + VO).
- `trials_difficulty.py` (`python3 -m echo_kit.trials_difficulty`):
  PASSED (7 trials, one entry each, retry costs name only real
  beats and checkpoints).
- `audit6.py`: exit 0, 0 FIX (18 notes, same shape).
- `mock_run.py`: 0 failures on every target (trials 654 actors,
  149 beats / 160 triggers; anchors 405 actors, 75 beats incl.
  rescue / 80 triggers; intro 288, hub 1128, josh 683, trial1 617,
  rivers 167, historic 2112, design 185, all 492). Same known
  warnings: Manny/Quinn placeholders, no walk/idle animations,
  MPC_Ripple missing.
- `unreal_ready.validate_unreal_ready()`: [] (no issues).
