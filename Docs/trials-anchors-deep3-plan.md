# Trials 2–7 + Anchors Deepening 3 — Sprint 7 of the second 10

Nov 21, 2026. Trials 105 → 117 beats, anchors 40 → 46. Campaign
664 → 682 beats (718 in the data with the 36 Rivers interludes),
806 → 824 triggers, 166 → 175 subtitled, 154 → 163 VO beats /
327 lines, 158 dialogue beats / 320 options, 47 → 49 puzzles,
293 QA cases, all NOT RUN.

## What was built

Every trial and anchor gains a second post-close reflection — the
morning after the deepening-2 close: a real-choice dialogue beat,
then a Sight close that reads the flag the choice set. Choices
change what the present remembers, never the trial outcome. No new
ripples, no new shifts, no fixed-point touches.

### Trials (+12)

| Trial | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| 6b | T2B.12e The Boy's Mother — tell her / keep quiet | T2B.12f The Block's New Name (pick puzzle) |
| 6c | T3B.12e The Donor's Daughter — tell her / deflect | T3B.12f The Plaza, at Night |
| T4 | T4B.7d The Crane Operator, Again — tell him / say nothing | T4B.7e The Site, After the Men Leave |
| T5 | T5B.7d The Judge, Again — tell her / lie to her | T5B.7e The Judge's Next Ruling (pick puzzle) |
| T6 | T6B.7d The New Family's Boy — tell him / say nothing | T6B.7e The House, at Dusk |
| T7 | T7B.7d The Mayor, Again — tell him / say nothing | T7B.7e The Podium, at Night |

Per-chapter counts: 6b 24, 6c 24, T4 18, T5 17, T6 17, T7 17.
`RETURN_TO` unchanged.

Puzzles: T2B.12f picks the tenant's name for the rebuilt block's
cornerstone (the boy / the landlord are the traps — the boy was
saved, not the saver; the landlord paid to burn the block);
T5B.7e picks the injunction from the judge's draft rulings (appeal /
resignation are traps — too slow, and giving up). Both solve right
and wrong, validator-enforced.

Patrols: `trials_rooftop_watch` (T2 map, the watchman on the saved
block's rooftops), `anchors_street_cop` (A4 map, the Chicago beat
cop). 86 patrols total in `patrols.py`.

### Anchors (+6)

| Anchor | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| A2 | A2B.7f The Regular, Again — tell him / lie to him | A2B.7g The Counter, in the Present |
| A3 | A3B.6f The Neighbour's Light — warn her / stay silent | A3B.6g The House, in the Present |
| A4 | A4B.7f The Landlady, Again — tell her / say nothing | A4B.7g The Street, in the Present |

Per-chapter counts: A2 15, A3 16, A4 15. Each chapter still ends on
its return beat (A2B.8 / A3B.8 / A4B.8), `RETURN_TO` unchanged.
A3B.6f is the fixed point proved twice over: the warning cannot
stick, the night does not change, and the return still snaps back.
No new micro-ripples, no fixed-point touches — anchors stay
observation-only.

## Systems touched

- `dialogue.py` — CHOICE_EFFECTS +24 (18 trials + 6 anchors; 167
  total). Every new choice is a real flag, never tone-only.
- `puzzles.py` — BLOCK_NAMES + JUDGE_RULINGS datasets, 2 new pick
  puzzles, 49 total at validate time (42 literal + 7 registered)
- `patrols.py` — 2 new patrols, 86 total
- `lighting.py` — BEAT_LIGHTS +18 (existing map lights only)
- `accessibility.py` — SPEAKERS +9 (175 subtitled beats total)
- `vo_script.py` — +9 entries / 18 lines (163 beats / 327 lines),
  cast 48 → 55 names (Mother, Daughter, Operator, Boy, Mayor,
  Regular, Landlady). Line 1 is the speaker the choice addresses;
  line 2 is Josh / narration, the Sight close that reads the flag.
- `deepen4.py` — CHOICE_EFFECTS gained the 3 anchor choices verbatim
  (20 total there), so its merge cannot collide with `dialogue.py`

## Validators

- New `echo_validate.py` section `_trials_anchors_deep3` (per-chapter
  counts, chapter-end beats, anchor second-to-last Sight closes,
  RETURN_TO unchanged, both new puzzles solve right and wrong, all
  9 new choices set their flags, reads_flags produced before they
  are read, new patrols in bounds, no new trial shift, no new
  anchor fixed-point / micro-ripple, all 9 new beats VO-scripted).
- Pins updated: echo_validate, audit6, mock_run, deepen4_validate,
  deepen3_validate, performance (STAGE_ACTORS + budgets), puzzles
  (expected-keys set), editor_tools (VO covers 163 beats).
- Two real budget moves, both measured live, not estimated:
  trials mock 518 → 554 actors (budget 550 → 600), anchors
  333 → 351 (budget 350 → 400). The `_qa_audit_10` live re-run
  caught both — the pins had not drifted, the stages had outgrown
  them. Hub precedent: the budget follows the measured count.
- Two script fixes while building: the `/tmp/deep3_edits.py` edit
  script's T3 anchor assumed T3B.12d had a `reads_flags` line it
  does not have (the anchor is the beat block's end instead), and
  the VO cast was 48 names, not 44 — the sprint-7 plan's "44 → 51"
  was stale; the true move is 48 → 55, and `Docs/vo-script.md`
  now says 55.
- All green: echo_validate, intro_validate, deepen3_validate,
  deepen4_validate, mock_run (all targets, 0 failures), audit6
  (0 FIX / 18 notes), campaign_walk (178 beats, ending The
  Witness — unchanged; the new beats are not on the walk's path).

## Mock results

- trials: 554 actors, 124 TriggerBoxes, 117 Notes, 20 lights,
  6 maps, 0 failures
- anchors: 351 actors, 62 TriggerBoxes, 57 Notes (46 anchors +
  11 rescue), 0 failures

## QA cases (all NOT RUN)

TD3-01–TD3-06, AD3-01–AD3-06 in `Docs/qa-playtest.md` (293 cases
total, all NOT RUN).

## Not decided here

- Trial 2–7 targets are inventions, NOT Hunter-approved (TR-08,
  BLOCKED — Hunter's call).
- `T1_LOOK` stays `"night"`. Q1–Q10 still open. Miami High name,
  save-Ava/Isabella branching untouched. No 1939 Germany content.
- The dated deepening-2 section in `Docs/trials-plan.md` still
  says "71 patrols" — that was its at-the-time total and stays,
  per the sprint-10 dated-log rule. The live total is 86.
