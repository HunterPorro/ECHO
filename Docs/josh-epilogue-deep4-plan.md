# ECHO — Josh arc deepening 4 + epilogue lenses (Sprint 5 of the third 10, Nov 22, 2026)

Josh arc 119 → **131 beats**. Three new ending lenses (15 → **18**).
Six new walk-and-talks (conversations 58 → **64**). Campaign 758 → **770
beats** (814 in the data with the 44 Rivers interludes), 924 → **936
triggers**, subtitled 188 → **198**, VO 176 → **186 beats / 373 lines**,
dialogue beats 171 → **181** (366 options), full-campaign walk 178 → **190
beats**, slice 2: 55 → **60 beats**, slice 3: 30 → **33 beats**. Josh mock
614 → **647 actors** (budget 700). QA cases 337 → **349** (JD4/EL4, all
NOT RUN).

## The 12 new beats

All inside existing chapters/states, on existing maps. No new maps, no
new ripples, no fixed-point touches, no timeline moves. Each beat has a
trigger, a subtitle speaker, and (for the 10 dialogue beats) a VO script
entry. Lighting entries exist for 10 of the 12 — JE.1b has none, because
no gala-map light label exists yet (see Wiring).

| Beat | Ch. | Kind | Choice (flag A / flag B) |
|---|---|---|---|
| J07.4a The Survivor | 7 | dialogue (Survivor) | tell the truth / lie (`told_survivor_truth` / `lied_survivor`) |
| J09.4a The Changed Page | 9 | dialogue (Ava) | tell her the old history / keep it (`told_ava_old_history` / `kept_old_history`) |
| J9B.3a The Letter | 9b | dialogue (Dylan) | take the letter / leave it (`took_survivor_letter` / `left_survivor_letter`) |
| J10.8a The Driver | 10 | dialogue (Squad Medic) | help the medic / stay with Rivers (`helped_medic_driver` / `stayed_with_rivers`) |
| J11B.7a The Line Behind You | 11b | objective | none — cross the line after the station erases |
| J12.3b The Leader's Question | 12 | dialogue (FAR Leader) | swear on the plan / swear on Ava (`swore_on_plan` / `swore_on_ava`) |
| J13B.2a The First Jump | 13b | dialogue (Dylan) | don't wait / promise to return (`said_dont_wait` / `promised_to_return`) |
| J14.4a The Door | 14 | dialogue (Charlie) | go now / wait for the patrol (`went_now` / `waited_patrol`) |
| J15.4a The Hall, After | 15 | objective | none — walk the hall after Ava's death; the fixed point stands, no save branch |
| J18.3b The Tip Jar | 18 | dialogue (Cashier) | keep the cash / return it (`kept_tip_cash` / `returned_tip_cash`) |
| J19.1a Ask Dylan | 19 | dialogue (Dylan) | ask the locker kid / ask the teacher (`asked_locker_kid` / `asked_teacher`) |
| JE.1b Mom's Question | E | dialogue (Mom) | tell the truth / say school (`told_mom_truth` / `told_mom_school`) |

Every dialogue beat is a real choice: both options land a flag in the
shared save and are remembered by the present (`CHOICE_EFFECTS`, 20 new
entries). No choice changes a trial outcome, a ripple, or a fixed point.

## The three new ending lenses

Inserted in `ENDING_LENSES` after `the_doubt` and before
`the_quiet_return`, and in the same order in `ending_for()` code order.
No re-ordering of existing lenses, no gating of existing lenses — that
is Hunter's call (see the sprint-8 note below).

| Lens | Flag | Line |
|---|---|---|
| the_sworn | `swore_on_ava` | You swore on Ava's name, not on the plan — and the reset world kept the promise. |
| the_returned | `returned_tip_cash` | You put the tip-jar cash back. The shop kept its quiet, and you kept yours. |
| the_kept | `told_mom_school` | You told your mother school, and kept the truth. She believed you, and she knew. |

All three flags are in `KEPT_FLAGS_EXACT` (epilogue) and
`NGPLUS_CARRY_FLAGS_EXACT` (game_state), so New Game+ keeps them.

## The ending does NOT change in this sprint — deliberate

Sprint 8 of the first 10 changed the default ending: the full-campaign
walk (first option at every dialogue beat) used to end on The Erased and
now ends on The Witness, because the new Josh choices earn
witness/named/echo on the main path and witness outranks erased in
`LENS_ORDER`. Whether those lenses should need side-quest flags instead
of main-path dialogue picks is still Hunter's call, and Cooper did not
re-order or gate them.

This sprint repeats the same pattern as deepening 3: all three new lens
flags sit on the **SECOND option** of their beats. The full-campaign
walk takes first options only, so it earns none of them and keeps
primary **The Witness** with earned
[witness, named, erased, echo, quiet_return]. The slice-3 cold walk
also takes first options only, so it earns none of them and keeps
**The Quiet Return** with earned [quiet_return] only. A player who
picks the second option on J12.3b, J18.3b, or JE.1b earns that lens
instead — the system works as designed; the walk just does not show it.

## Six new walk-and-talks (`JOSH4_` in `collectibles.py`)

Companions only (Dylan, Charlie, Ava — `COMPANIONS` has no one else).
All before ch. 15 for Ava, same rule as deepening 2.

| ID | Companion | State / map |
|---|---|---|
| josh4_conv_ava_survivor | Ava | Riverside S2 |
| josh4_conv_dylan_letter | Dylan | Riverside S2 |
| josh4_conv_ava_jump | Ava | FAR S3 |
| josh4_conv_charlie_door | Charlie | Sewers S3 |
| josh4_conv_dylan_school | Dylan | Miami S5 |
| josh4_conv_ava_home | Ava | Gala S5 |

## Wiring

- `josh_beats.py`: 12 beats + 12 triggers + 10 DIALOGUE entries.
  Ch. 7 is 9 beats, ch. 9 is 7, ch. 9b is 6, ch. 10 is 11, ch. 11b is 8,
  ch. 12 is 6, ch. 13b is 5, ch. 14 is 7, ch. 15 is 7, ch. 18 is 7,
  ch. 19 is 7, ch. E is 5.
- `dialogue.py`: 20 CHOICE_EFFECTS (dicts, `{"flag":..., "followup":...}`).
- `accessibility.py`: SPEAKERS +10; 1 new subtitle colour, Mom #E8A0A0
  (Survivor, Squad Medic, Cashier, FAR Leader, Ava, Dylan, Charlie
  reuse colours already used elsewhere), so contrast checks pass
  unchanged.
- `lighting.py`: BEAT_LIGHTS +10, all using labels already on the same
  map. JE.1b deliberately has NO lighting entry: `all_labels` has no
  gala-map label, and `validate_lighting()` only checks entries that
  exist — the validator guards this with an explicit JE.1b check, so
  the gap is on the record, not silent. A gala light label is a laptop
  step (add it to the gala map in `josh_levels.py`).
- `vo_script.py`: VO_SPEAKERS +1 (Mom); 10 new script entries / 20 lines.
  Cast is 62 names. VO speaker-agreement rule: responses with no
  "Name:" prefix leave `_response_speaker` returning None, so the VO
  speaker must equal `SPEAKERS[bid]` — all 10 new entries follow this.
- `collectibles.py`: `JOSH4_CONVERSATIONS` (6) + `validate_josh4_collectibles()`.
- `epilogue.py`: 18 lenses; `validate_epilogue` seeds a save earning
  [sworn, returned, kept, quiet_return] with primary sworn, and checks
  NG+ keeps all three flags.
- `campaign_walk.py`: walk 178 → 190, middle leg 40 → 44, dialogue
  picks 53 → 63, boundaries
  [0, 53, 113, 119, 127, 132, 136, 143, 150, 157, 190].
- `vertical_slice_2.py`: 55 → 60 beats, picks 13 → 17; segments wake
  (+J07.4a, 8→9), friends (+J09.4a, 6→7), survivors (+J9B.3a, 5→6),
  convoy (+J10.8a, 10→11); total est 51 → 56 min (still within 30–60).
  The walk's chapter-12 unlock branch moved from J11B.7 to J11B.7a —
  J11B.7 is no longer the last beat of the slice, and the walk ended
  at chapter 11b until the branch moved (caught by a failing run).
- `vertical_slice_3.py`: 30 → 33 beats, picks 12 → 15; segments miami
  (+J18.3b, 6→7), library (+J19.1a, 6→7), home (+JE.1b, 4→5);
  total est 34 → 37 min. The section-1 length pin (30) was missed in
  the first pass and caught by a failing run — there are two
  `len(SLICE3_BEATS)` checks in that file, not one.
- `performance.py` / `audit6.py`: josh STAGE_ACTORS 614 → **647**,
  updated together (sprint-10 vacuous-pin lesson — the two pins must
  move as one).
- `echo_validate.py`: new `_josh_deep4()` section; `_josh` 119 → 131
  with chapter pins 7: 8→9, 9: 6→7, 9b: 5→6, 10: 10→11, 11b: 7→8,
  12: 5→6, 13b: 4→5, 14: 6→7, 15: 6→7, 18: 6→7, 19: 6→7, E: 4→5;
  `_vo_script` 176/353 → 186/373; `_accessibility` 188 → 198 subtitled;
  `_epilogue` 15 → 18 lenses; `_slice2` 55 → 60; `_slice3` 30 → 33;
  `_campaign` 178/40 → 190/44; QA-case pin 337 → 349; `_collectibles`
  + josh4 validation, conversations 58 → 64 (the pin appears twice —
  both updated).
- `deepen3_validate.py`: EXPECTED_JOSH_BEATS +12 in order;
  EXPECTED_JOSH_CHAPTERS 7:9, 9:7, 9b:6, 10:11, 11b:8, 12:6, 13b:5,
  14:7, 15:7, 18:7, 19:7, E:5; plus the second chapter-pin set in
  `_josh()` (ch. 10: 10→11, ch. 11b: 7→8) — that second set was caught
  by a failing run, not the first pass.
- `mock_run.py`: `_slice2_checks` and `_slice3_checks` pins 55→60 and
  30→33, docstrings 119 → 131 Josh beats.
- `editor_tools.py`: slice2 "55 beats" → 60, slice3 "30 beats" → 33,
  "VO covers 176 beats" → 186, josh mock "647 actors".

## QA cases

JD4-01–JD4-06 / EL4-01–EL4-06 in `Docs/qa-playtest.md`, all NOT RUN.
EL4-05 and EL4-06 pin the ending-unchanged decision: the full-campaign
walk still ends The Witness, the slice-3 cold walk still ends The Quiet
Return, because the new lens flags sit on second options.

## What was NOT built

- No new maps, ripples, or fixed-point touches. J15.4a is an objective
  beat only — the hall after Ava's death, the fixed point stands, no
  save-Ava branch. That decision is Hunter's.
- No 1939 Germany content. No save-Isabella branching. No re-order or
  gating of existing lenses. No change to `T1_LOOK` (still "night").
- No traversal routes on the intro-Lab or historic maps (only the Josh
  runtime opens `TraversalRun`s — same known limitation as sprint 5).
- Nothing in this sprint touches combat, weapons, audio, graphics, or
  the save format (still v5).
