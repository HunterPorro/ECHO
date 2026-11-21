# Trials 2–7 + Anchors Deepening 2 — Sprint 7 of 10

Nov 21, 2026. Trials 93 → 105 beats, anchors 34 → 40. Campaign
582 beats (610 in the data with the 28 Rivers interludes),
710 triggers, 135 subtitled, 123 VO beats / 247 lines.

(Note: superseded by the Josh deepening 2 sprint, same day — 594
beats, 722 triggers, 145 subtitled, 133 VO beats / 267 lines.)

## What was built

Every trial and anchor gains a post-close reflection: a real-choice
dialogue beat, then a Sight close that reads the flag the choice set.
Choices change what the present remembers, never the trial outcome.
No new ripples, no new shifts, no fixed-point touches.

### Trials (+12)

| Trial | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| 6b | T2B.12c The Tenant's Window — tell her / say nothing | T2B.12d The Block, in Both Versions |
| 6c | T3B.12c The Donor's Toast — raise a glass / keep it down | T3B.12d The Plaque's Second Name (pick puzzle) |
| T4 | T4B.7b The Foreman, Again — pay him / walk past | T4B.7c The Site, in Both Versions |
| T5 | T5B.7b The Clerk, Again — tell her / let her go | T5B.7c The Docket's Second Case (pick puzzle) |
| T6 | T6B.7b The Neighbour, Again — reassure / say nothing | T6B.7c The Porch Light, in Both Versions |
| T7 | T7B.7b The Aide, Again — comfort her again / let her go | T7B.7c The Podium, in Both Versions |

Per-chapter counts: 6b 22, 6c 22, T4 16, T5 15, T6 15, T7 15.
`RETURN_TO` unchanged.

Puzzles: T3B.12d picks Rivers' name for the plaque (Hale / city are
the traps — the plaque shows both names either way); T5B.7c picks the
protest permit from the docket (tax case / injury claim are traps).
Both solve right and wrong, validator-enforced.

Patrols: `trials_saved_block` (T2 map, the saved tenement block),
`trials_plaza_guard` (T7 map, the plaza). 71 patrols total.

### Anchors (+6)

| Anchor | Dialogue (real choice) | Sight close (reads the flag) |
|---|---|---|
| A2 | A2B.7d The Neighbour at the Counter — tell him / lie to him | A2B.7e The Shop, in the Present |
| A3 | A3B.6d The Neighbour at the Fence — warn her / stay silent | A3B.6e The Street, in the Present |
| A4 | A4B.7d The Boy's Father — tell him / say nothing | A4B.7e The Page, in the Present |

Per-chapter counts: A2 13, A3 14, A4 13. Each chapter still ends on
its return beat (A2B.8 / A3B.8 / A4B.8), `RETURN_TO` unchanged.
A3B.6d is the design's proof of the fixed point: the warning cannot
stick, the night does not change, and the return still snaps back.
No new micro-ripples, no fixed-point touches — anchors stay
observation-only.

## Systems touched

- `dialogue.py` — CHOICE_EFFECTS +18 (9 new dialogue beats × 2 tags)
- `puzzles.py` — PLAQUE_NAMES + DOCKET_CASES datasets, 2 new pick
  puzzles, 41 total
- `patrols.py` — 2 new patrols, 71 total
- `lighting.py` — BEAT_LIGHTS +18 (existing map lights only)
- `accessibility.py` — SPEAKERS +9 (118 dialogue beats total)
- `vo_script.py` — +9 entries / 18 lines (123 beats / 247 lines)
- `deepen4.py` — CHOICE_EFFECTS gained the 3 anchor choices verbatim
  (14 total there), so its merge cannot collide with `dialogue.py`

## Validators

- New `echo_validate.py` section `_trials_anchors_deep2`.
- Pins updated: echo_validate, audit6, mock_run, deepen4_validate,
  deepen3_validate (which also gained the previously-missing
  T4B.2b, J07.1a, J18.1a in its expected orders — it now passes for
  the first time).
- Side fix: `deepen_validate.py` `_lighting` never passed the Rivers
  beats/lights to `validate_lighting`, so it failed 13 lines on the
  clean tree. Fixed; now passes.
- All green: echo_validate, intro_validate, mock_run (all targets,
  0 failures), audit6 (exit 0, notes only), deepen_validate,
  deepen3_validate, deepen4_validate, hub_life_validate,
  epilogue_validate, systems_deep_validate.

## Mock results

- trials: 518 actors, 112 TriggerBoxes, 105 Notes, 20 lights,
  6 maps, 0 failures
- anchors: 333 actors, 56 TriggerBoxes, 51 Notes (40 anchors +
  11 rescue), 0 failures

## QA cases (all NOT RUN)

TD2-01–TD2-06, AD2-01–AD2-06 in `Docs/qa-playtest.md`.

## Not decided here

- Trial 2–7 targets are inventions, NOT Hunter-approved (TR-08,
  BLOCKED — Hunter's call).
- `T1_LOOK` stays `"night"`. Q1–Q10 still open. Miami High name,
  save-Ava/Isabella branching untouched. No 1939 Germany content.
