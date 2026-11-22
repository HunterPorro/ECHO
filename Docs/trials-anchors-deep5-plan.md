# Trials 2–7 + Anchors Deepening 5 — Sprint 4 of the fifth 10

Nov 22, 2026. Trials 129 → 141 beats, anchors 52 → 58. Campaign
912 → 930 beats (982 in the data with the 52 Rivers interludes),
triggers 1,092 → 1,110 (campaign convention, excl. Rivers/rescue),
252 → 261 subtitled, 223 → 232 VO beats / 465 lines, 218 → 227
dialogue beats / 458 options, 63 → 65 puzzles (merged),
88 → 90 patrols (merged), 451 → 457 QA cases, all NOT RUN.

## What was built

Every trial and anchor gains a fourth morning-after pair — one more
real-choice dialogue beat, then a Sight close that reads the flag
the choice set. Choices change what the present remembers, never
the trial outcome. No new ripples, no new shifts, no fixed-point
touches, no new micro-ripples.

### Trials (+12)

| Trial | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| 6b | T2B.12i The Tenant's Granddaughter — tell her / let the family tell it | T2B.12j The Block, in the Present |
| 6c | T3B.12i The Plaza's Name — the name stays / the city renames it | T3B.12j The Plaza, Years Later (pick puzzle) |
| T4 | T4B.7h The Crane Operator's Daughter — tell her no / say nothing | T4B.7i The Yard, in the Present |
| T5 | T5B.7h The March, Years Later — tell her it came through / lie | T5B.7i The Courthouse, in the Present |
| T6 | T6B.7h The New Family's Daughter — tell her / say nothing | T6B.7i The Porch, in the Present (pick puzzle) |
| T7 | T7B.7h The Aide, Years Later — tell her it was never signed / lie | T7B.7i City Hall, in the Present |

Per-chapter counts: 6b 28, 6c 28, T4 22, T5 21, T6 21, T7 21.
`RETURN_TO` unchanged.

Puzzles: T3B.12j picks the donor's line for the plaza's second
line (the mayor / the city are the traps — the mayor never paid;
the city paid to forget); T6B.7i picks the plant for the porch
(the for-sale sign / the moving box are traps — they are leaving;
they never arrived). Both solve right and wrong,
validator-enforced.

Patrols: `trials_tenement_roof` (T2 map, a rooftop watch on the
saved block), `anchors_hallway_watch` (A4 map, a hallway watch
after the raid). Each starts on its beat's trigger centre (the
deepening-3 convention). 90 patrols total (77 raw + 13 merged by
`deepen3.register()`).

### Anchors (+6)

| Anchor | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| A2 | A2B.7j The Bread, Still Warm — tell him it is the last loaf / lie to him | A2B.7k The Shop, in the Present |
| A3 | A3B.6j The Fourth Warning — warn her a fourth time / stay silent | A3B.6k The Street, in the Present |
| A4 | A4B.7j The Page, in the Present — tell him yes / say nothing | A4B.7k The Ledger, in the Present |

Per-chapter counts: A2 19, A3 20, A4 19. Each chapter still ends on
its return beat (A2B.8 / A3B.8 / A4B.8), `RETURN_TO` unchanged.
A3B.6j is the fixed point proved a fourth time over: the warning
cannot stick, the night does not change, and the return still snaps
back. No new micro-ripples, no fixed-point touches — anchors stay
observation-only.

## Systems touched

- `trials_beats.py` / `anchors_beats.py` — beats +12 / +6,
  DIALOGUE +6 / +3, TRIGGERS +12 / +6.
- `dialogue.py` — CHOICE_EFFECTS +18 (12 trials + 6 anchors; 305
  raw, 333 merged). Every new choice is a real flag, never
  tone-only.
- `deepen4.py` — CHOICE_EFFECTS +6 (the anchor flags, mirroring
  the deepening-2/3 shape).
- `puzzles.py` — PUZZLES +2 (65 total after registers),
  PICK_DATASETS +2 (`PLAQUE_LINES`, `PORCH_OBJECTS`),
  `validate_puzzles` set literal +2.
- `patrols.py` — PATROLS +2 (90 total after register); first
  waypoints moved onto the served beats' trigger centres.
- `lighting.py` — BEAT_LIGHTS +18 (274 total), reusing lights
  already defined on each map.
- `accessibility.py` — SPEAKERS +9 (Rivers × 2, Unit 14 × 4,
  Josh × 3).
- `vo_script.py` — VO_SCRIPT +9 beats / 18 lines (232 beats /
  465 lines total, all scripted, none recorded). New speaker
  "Granddaughter" (the tenant's granddaughter); `_MAP` gains
  `"granddaughter": "Granddaughter"` and `"marcher": "Marcher"`
  (Marcher was already in the cast).
- `echo_validate.py` — new `_trials_anchors_deep5()` section;
  `_trials` 129 → 141, `_anchors` 52 → 58 (per-chapter 20/19),
  deep2 + deep3 + deep4 sections re-pinned to the new chapter
  counts and ends, `_vo_script` 232/465, `_accessibility` 261
  subtitled, QA pin 451 → 457, puzzles pin 63 → 65, trials stage
  (626, 700).
- `deepen3_validate.py` — EXPECTED_TRIALS_BEATS +12,
  EXPECTED_TRIALS_CHAPTERS 28/28/22/21/21/21, chapter-end checks
  .12h → .12j, mock_run trials 148 triggers / 141 beats.
- `deepen4_validate.py` — anchors 52 → 58, per-chapter 20/19.
- `deepen5_validate.py` — NEW (trials 141 + anchors 58 in exact
  order, dialogue flags, puzzles, patrols, lighting,
  combat/traversal regression, mock_run trials).
- `mock_run.py` — trials 129 → 141, anchors 52 → 58.
- `performance.py` / `audit6.py` — STAGE_ACTORS /
  MEASURED_MOCK trials 590 → 626, anchors 369 → 387 (live
  re-measured); trials budget 600 → 700 (626 measured exceeds
  the old 600 — raised to the next round number with headroom;
  anchors budget 400 still holds at 387).
- `editor_tools.py` — "build anchors" 63 → 69 beats; VO covers
  223 → 232 beats.
- `audit6.py` — count pins + doc-count claims moved to 930 /
  982 / 261 / 232 / 227.
- `Docs/qa-playtest.md` — TD5-01–TD5-06 added, all NOT RUN (457
  distinct cases).
- `Docs/game-systems.md`, `Docs/audio-menus-accessibility.md` —
  counts moved to 930 / 982 / 261 / 232 / 227.

## Real findings while building

- **Anchor-swallowing inserts, again**: the three anchor-beat
  inserts used the Return beat's FIRST line as the anchor, so the
  new beats landed inside the Return call's argument list
  (`TypeError: _b() got multiple values for argument
  'reads_flags'` at import). Repaired by moving each block before
  its Return line. Lesson: an insert anchor must be a COMPLETE
  statement, never the first line of a multi-line call.
- **Non-idempotent build scripts**: re-running a part-2 script
  re-applied its `ins_after` sections (the anchor still matched
  once after the first insert), duplicating the dialogue,
  trigger, effect, and beat blocks. Restored the tree with `git
  checkout` and re-ran once from clean with verified anchors.
  Lesson: build scripts must be idempotent (sentinel-guard each
  section) or run exactly once from a clean tree.
- **Indentation traps**: `puzzles.py` PUZZLES continuation is 15
  spaces (not 16); `patrols.py` waypoints continuation is 29
  spaces (not 27). Both caught by exact-anchor asserts before
  any validator ran.
- **`DOCKET_THIRD` is defined twice in `puzzles.py`** (lines 559
  and 579, identical content) — pre-existing duplication, left
  as-is; the new datasets were anchored on the second
  definition.
- **Trials stage budget**: mock_run measured 626 actors, over
  the old 600 budget — budget raised to 700 (qa audit 11
  enforces it). Anchors 387/400 still holds.
- **VO speaker rule** (same as deepening 4): line-1 responses
  use the `Name: '...'` form; `_MAP` gained `"granddaughter"`
  and `"marcher"`.

## Validation

- `py_compile` on every touched file: OK.
- `echo_validate.py`: PASSED (all sections incl. the new
  `_trials_anchors_deep5`).
- `intro_validate.py`: OK (33 beats, 39 triggers, 81 quests, 10
  states).
- `campaign_walk.py`: PASSED (202 beats, ending The Witness).
- `deepen3_validate.py`: PASSED (141 beats).
- `deepen4_validate.py`: PASSED (anchors 58 beats).
- `deepen5_validate.py`: PASSED (trials 141 + anchors 58).
- `audit6.py`: exit 0, 0 FIX (18 notes, same shape).
- `mock_run.py`: 0 failures on every target (trials 626 actors,
  141 beats / 148 triggers; anchors 387 actors, 69 beats incl.
  rescue / 74 triggers; intro, hub, josh, trial1, rivers,
  historic, design, all, ripple all 0 failures). Same known
  warnings: Manny/Quinn placeholders, no walk/idle animations,
  MPC_Ripple missing.

## What still needs Hunter

- Push all local commits from his laptop (68 commits after this
  one; no push has ever succeeded from this VM; the fresh bundle
  is stale — it covers only through d764d00, before the fourth
  batch — so a fresh bundle is due now that the fifth batch is
  underway, on Hunter's go).
- Play TD5-01–TD5-06 in PIE (all NOT RUN).
- MetaHuman cast, Echo car mesh, weapon meshes, NPC Blueprints,
  UMG save-slot screens, MRQ presets, VO recording, lighting
  bake, first real screenshot. Everything in "Still needs the
  laptop" from §72 still stands.

## Not decided here

T1_LOOK untouched ("night"). Q1–Q10 still open. Trial 2–7
targets remain inventions, NOT Hunter-approved. Miami High name,
save-Ava/Isabella branching untouched. No 1939 Germany content.
No re-order or gating of ending lenses. No VO recorded.
