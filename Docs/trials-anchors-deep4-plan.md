# Trials 2–7 + Anchors Deepening 4 — Sprint 6 of the third 10

Nov 22, 2026. Trials 117 → 129 beats, anchors 46 → 52. Campaign
770 → 788 beats (832 in the data with the 44 Rivers interludes),
triggers 928 → 946 (measured — see §"Trigger-count correction"
below), 198 → 207 subtitled, 186 → 195 VO beats / 391 lines,
181 → 190 dialogue beats / 384 options, 55 → 57 puzzles,
86 → 88 patrols, 349 → 361 QA cases, all NOT RUN.

## What was built

Every trial and anchor gains a third post-close reflection — the
morning after the deepening-3 close: a real-choice dialogue beat,
then a Sight close that reads the flag the choice set. Choices
change what the present remembers, never the trial outcome. No new
ripples, no new shifts, no fixed-point touches.

### Trials (+12)

| Trial | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| 6b | T2B.12g The Cornerstone, Read Aloud — tell her / let the stone speak | T2B.12h The Block, Years Later (pick puzzle) |
| 6c | T3B.12g The Donor's Son — tell him / deflect | T3B.12h The Plaza, in the Present |
| T4 | T4B.7f The Foreman's Son — tell him / say nothing | T4B.7g The Site, in the Present |
| T5 | T5B.7f The Clerk's Daughter — tell her / lie to her | T5B.7g The Docket's Third Case (pick puzzle) |
| T6 | T6B.7f The Boy, Grown — tell him / say nothing | T6B.7g The House, in the Present |
| T7 | T7B.7f The Protester, Again — tell her / lie to her | T7B.7g The Podium, in the Present |

Per-chapter counts: 6b 26, 6c 26, T4 20, T5 19, T6 19, T7 19.
`RETURN_TO` unchanged.

Puzzles: T2B.12h picks the tenant's line for the block's memorial
(the boy / the landlord are the traps — the boy was saved, not the
saver; the landlord paid to burn the block); T5B.7g picks the
march's permit renewal from the docket's next cases (the union vote
/ the newspaper's licence are traps — too slow, and already
revoked). Both solve right and wrong, validator-enforced.

Patrols: `trials_plaza_night` (T3 map, the plaza at night),
`anchors_garden_watch` (A3 map, the garden after the warning).
88 patrols total in `patrols.py` (75 base + 13 merged by
`deepen3.register()`).

### Anchors (+6)

| Anchor | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| A2 | A2B.7h The Shutter, Down — tell him / lie to him | A2B.7i The Bodega, in the Present |
| A3 | A3B.6h The Neighbour's Porch Light — warn her / stay silent | A3B.6i The Garden, in the Present |
| A4 | A4B.7h The Boy, Again — tell him / say nothing | A4B.7i The Hallway, in the Present |

Per-chapter counts: A2 17, A3 18, A4 17. Each chapter still ends on
its return beat (A2B.8 / A3B.8 / A4B.8), `RETURN_TO` unchanged.
A3B.6h is the fixed point proved a third time over: the warning
cannot stick, the night does not change, and the return still snaps
back. No new micro-ripples, no fixed-point touches — anchors stay
observation-only.

## Systems touched

- `dialogue.py` — CHOICE_EFFECTS +18 (12 trials + 6 anchors; 185
  total). Every new choice is a real flag, never tone-only.
- `deepen4.py` — CHOICE_EFFECTS +6 (the anchor flags, mirroring
  the deepening-2/3 shape).
- `puzzles.py` — PUZZLES +2 (57 total after `deepen3.register()`),
  PICK_DATASETS +2 (`MEMORIAL_LINES`, `DOCKET_THIRD`),
  `validate_puzzles` set literal +2.
- `patrols.py` — PATROLS +2 (88 total after register).
- `lighting.py` — BEAT_LIGHTS +18, reusing lights already defined
  on each map.
- `accessibility.py` — SPEAKERS +9 (Rivers × 2, Unit 14 × 4,
  Josh × 3).
- `vo_script.py` — VO_SCRIPT +9 beats / 18 lines (195 beats /
  391 lines total, all scripted, none recorded). New speaker
  "Son" (the donor's son and the foreman's son share one voice);
  cast 62 → 63 names. `_MAP` gains `"son": "Son"`.
- `echo_validate.py` — new `_trials_anchors_deep4()` section;
  `_trials` 117 → 129, `_anchors` 46 → 52 (per-chapter 18/17),
  deep2 + deep3 sections re-pinned to the new chapter counts and
  ends, `_vo_script` 195/391, `_accessibility` 207 subtitled,
  QA pin 349 → 361, puzzles pin 55 → 57, `_performance` trials
  stage (590, 600).
- `deepen3_validate.py` — EXPECTED_TRIALS_BEATS +12,
  EXPECTED_TRIALS_CHAPTERS 26/26/20/19/19/19, chapter-end checks
  .12f → .12h, mock_run trials 136 triggers / 129 beats.
- `deepen4_validate.py` — anchors 46 → 52, per-chapter 18/17.
- `mock_run.py` — trials 117 → 129, anchors 46 → 52.
- `performance.py` / `audit6.py` — STAGE_ACTORS /
  MEASURED_MOCK trials 554 → 590, anchors 351 → 369 (live
  re-measured; budgets 600/400 still hold).
- `editor_tools.py` — VO covers 195 beats.
- `Docs/qa-playtest.md` — TD4-01–TD4-06 / AD4-01–AD4-06 added,
  all NOT RUN (361 distinct cases).

## Trigger-count correction

Sprint 5's docs claimed 936 triggers. Measured the same way
audit6 counts them (BEAT_MODULES, no rescue), the true total at
6891fb8 was **928** (intro 39, trial1 29, trials 124, josh 162,
anchors 49, historic 262, quests 257, epilogue 6). The 936 was
stale by 8 — it was never re-measured when it was written. This
sprint adds 18 triggers (12 trials + 6 anchors), so the true
total is now **946**. GROK-HANDOFF.md now says 946. (A first
draft of this sprint wrote 954 by adding 18 to the stale 936 —
caught by re-measuring before commit.)

## Real findings while building

- **The build script's `rep` helper only replaced the first
  occurrence** (`str.replace(old, new, 1)`) while asserting the
  count — so the count=2 reps for the deep2/deep3 per-chapter
  counts only moved deep2. Deep3's two blocks were re-pinned
  directly afterwards. Lesson for the next sprint: a count>1 rep
  must replace all occurrences, or use a disambiguating anchor.
- **VO speaker rule**: a line-1 response that does not name its
  speaker as `Name: '...'` counts as narration, and a narration
  line's speaker must be the beat speaker, Josh, Rivers, or the
  narrator. All nine new line-1 responses were rewritten in the
  deepening-3 `Name: '...'` form; `_MAP` gained `"son"`.
- **Trigger-name collision**: `TRG_T7_Protester` already exists
  (T7B.2a, the plaza protester). The new beat uses
  `TRG_T7_Protester2`.
- **Anchor-swallowing inserts**: three `ins` anchors ended
  mid-line (a comment line in `dialogue.py`, the dict close in
  `deepen4.py`, the dict close in `vo_script.py`) and the inserted
  text landed on the same line / outside the dict. All three were
  repaired before any validator ran. Lesson: anchors must end at
  a line boundary.
- **vo-script.md coverage table**: the Trials/Anchors rows were
  stale since deepening 2 (and arithmetically off — 24 beats /
  60 lines, 5 beats / 16 lines). Re-measured from `VO_SCRIPT`:
  Trials 42 beats / 84 lines, Anchors 14 beats / 28 lines. The
  table's other rows are still stale (they sum to fewer than the
  195 total) — a full table rebuild is a separate audit task, not
  this sprint.
- **`/tmp` is 512 MB**: a full `git archive` extract of the old
  tree ran out of disk. Use a Python-only pathspec for old-tree
  measurements.

## Validation

- `py_compile` on every touched file: OK.
- `echo_validate.py`: PASSED (all sections incl. the new
  `_trials_anchors_deep4`, `_qa_audit_10`, `_qa_audit_11`).
- `intro_validate.py`: OK (33 beats, 39 triggers, 64 quests).
- `deepen3_validate.py`: PASSED (129 beats).
- `deepen4_validate.py`: PASSED (52 beats).
- `deepen_validate.py`: PASSED.
- `audit6.py`: exit 0, 0 FIX (18 notes, same shape).
- `mock_run.py`: 0 failures on every target (trials 590 actors,
  129 beats / 136 triggers; anchors 369 actors, 63 beats incl.
  rescue / 68 triggers; intro, hub, josh, trial1, rivers,
  historic, design, all, ripple all 0 failures). Same known
  warnings: Manny/Quinn placeholders, no walk/idle animations,
  MPC_Ripple missing.

## What still needs Hunter

- Push all local commits from his laptop (55 commits after this
  one; no push has ever succeeded from this VM; the old bundle
  only covers through 80ef2d3 and its part links expire Nov 23,
  07:26 UTC; a fresh bundle is due after the third batch, per
  Hunter Nov 22).
- Play TD4-01–TD4-06 and AD4-01–AD4-06 in PIE (all NOT RUN).
- MetaHuman cast, Echo car mesh, weapon meshes, NPC Blueprints,
  UMG save-slot screens, MRQ presets, VO recording, lighting
  bake, first real screenshot. Everything in "Still needs the
  laptop" from §59 still stands.

## Not decided here

T1_LOOK untouched ("night"). Q1–Q10 still open. Trial 2–7
targets remain inventions, NOT Hunter-approved. Miami High name,
save-Ava/Isabella branching untouched. No 1939 Germany content.
No re-order or gating of ending lenses. No VO recorded.
