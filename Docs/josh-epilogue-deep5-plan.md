# ECHO — Josh arc deepening 5 + epilogue lenses (Sprint 5 of the fourth 10, Nov 22, 2026)

Josh arc 131 → **143 beats**. Three new ending lenses (18 → **21**).
Six new walk-and-talks (conversations 68 → **74**). Campaign 864 → **876
beats** (928 in the data with the 52 Rivers interludes), 1038 → **1050
triggers**, subtitled 228 → **238**, VO 207 → **217 beats / 435 lines**,
dialogue beats 202 → **212** (428 options), full-campaign walk 190 → **202
beats**, slice 2: 60 → **66 beats**, slice 3: 33 → **34 beats**. Josh mock
647 → **683 actors** (budget 700). QA cases 416 → **428** (JD5/EL5, all
NOT RUN).

This is the fifth sprint Hunter asked for on Nov 22, 2026 ("Keep building
5 more sprints please") — it completes the fourth batch of 10. No further
batch is queued unless he says so.

## The 12 new beats

All inside existing chapters/states, on existing maps. No new maps, no
new ripples, no fixed-point touches, no timeline moves. Each beat has a
trigger, a subtitle speaker, and (for the 10 dialogue beats) a VO script
entry. Lighting entries exist for all 12 — every new beat sits on a map
with a light label already in `all_labels`.

| Beat | Ch. | Kind | Choice (flag A / flag B) |
|---|---|---|---|
| J07.5a The Neighbour's Door | 7 | dialogue (Survivor) | knock back / let her pass (`knocked_neighbour_door` / `passed_neighbour_door`) |
| J08.6a Rivers' Hands | 8 | dialogue (Squad Leader) | ask what his hands did / stay silent (`asked_rivers_hands` / `stayed_silent_rivers`) |
| J09.4b The Radio | 9 | dialogue (Charlie) | tell them what the old anthem means / keep it (`told_radio_broadcast` / `kept_radio_quiet`) |
| J9B.3b The Shelter List | 9b | dialogue (Dylan) | carry the list / leave it (`carried_shelter_list` / `left_shelter_list`) |
| J10.8b The Driver's Name | 10 | dialogue (Squad Medic) | ask the driver's name / let him stay a stranger (`asked_driver_name` / `let_driver_stranger`) |
| J11.2c The Plan's Weak Spot | 11 | dialogue (Dylan) | name the weak spot / trust the plan blind (`named_weak_spot` / `trusted_plan_blind`) |
| J12.3c The Warehouse Light | 12 | dialogue (FAR Leader) | leave the light on / kill it (`left_warehouse_light` / `killed_warehouse_light`) |
| J13.3c The Guard's Coffee | 13 | dialogue (Dylan) | share the coffee / keep watch (`shared_guard_coffee` / `kept_watch_coffee`) |
| J13C.2a The Street After | 13c | objective | none — walk the street after the rewrite |
| J14.4b The Manhole Again | 14 | dialogue (Charlie) | go first / send Charlie (`went_first_manhole` / `sent_charlie_first`) |
| J16.3b The Keycard on the Stair | 16 | objective | none — leave the keycard on the stair |
| J17.2b The Date Is Wrong | 17 | dialogue (Dylan) | tell Dylan the date is wrong / keep it quiet (`told_dylan_date_wrong` / `kept_date_quiet`) |

Every dialogue beat is a real choice: both options land a flag in the
shared save and are remembered by the present (`CHOICE_EFFECTS`, 20 new
entries). No choice changes a trial outcome, a ripple, or a fixed point.
J17.2b only changes what Dylan knows about the date — the portal still
jumps as written (J17.3 sets 1992, arrives 1989).

## The three new ending lenses

Inserted in `ENDING_LENSES` after `the_kept` and before
`the_quiet_return`, and in the same order in `ending_for()` code order.
No re-ordering of existing lenses, no gating of existing lenses — that
is Hunter's call (see the sprint-8 note below).

| Lens | Flag | Line |
|---|---|---|
| the_silence | `stayed_silent_rivers` | You stayed silent about what Rivers' hands had done. The squad filed your silence with the rest. |
| the_list | `left_shelter_list` | You left the shelter list with the survivors. Someone else carried it home. |
| the_blind | `trusted_plan_blind` | You trusted the plan without naming its weak spot. The plan held. This time. |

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

This sprint repeats the same pattern as deepenings 3 and 4: all three
new lens flags sit on the **SECOND option** of their beats. The
full-campaign walk takes first options only, so it earns none of them
and keeps primary **The Witness** with earned
[witness, named, erased, echo, quiet_return]. The slice-3 cold walk
also takes first options only, so it earns none of them and keeps
**The Quiet Return** with earned [quiet_return] only. A player who
picks the second option on J08.6a, J9B.3b, or J11.2c earns that lens
instead — the system works as designed; the walk just does not show it.

## Six new walk-and-talks (`JOSH5_` in `collectibles.py`)

Companions only (Dylan, Charlie, Ava — `COMPANIONS` has no one else).
All before ch. 15 for Ava, same rule as deepening 2.

| ID | Companion | State / map |
|---|---|---|
| josh5_conv_ava_neighbour | Ava | Riverside S2 |
| josh5_conv_dylan_radio | Dylan | Riverside S2 |
| josh5_conv_charlie_weakspot | Charlie | Sewers S2 |
| josh5_conv_dylan_manhole | Dylan | Sewers S3a |
| josh5_conv_dylan_date | Dylan | Campus S4 |
| josh5_conv_charlie_miami | Charlie | Miami S5 |

## Wiring

- `josh_beats.py`: 12 beats + 12 triggers + 10 DIALOGUE entries.
  Ch. 7 is 10 beats, ch. 8 is 12, ch. 9 is 8, ch. 9b is 7, ch. 10 is 12,
  ch. 11 is 9, ch. 12 is 7, ch. 13 is 9, ch. 13c is 5, ch. 14 is 8,
  ch. 16 is 8, ch. 17 is 9.
- `dialogue.py`: 20 CHOICE_EFFECTS (dicts, `{"flag":..., "followup":...}`).
- `accessibility.py`: SPEAKERS +10; no new subtitle colour needed — the
  Survivor, Squad Leader, Charlie, Dylan, Squad Medic, and FAR Leader
  reuse colours already used elsewhere, so contrast checks pass
  unchanged.
- `lighting.py`: BEAT_LIGHTS +12, all using labels already on the same
  map.
- `vo_script.py`: 10 new script entries / 20 lines. No new speaker —
  every new entry's speaker already exists in the cast, so the cast
  stays 62 names. VO speaker-agreement rule: responses with no
  "Name:" prefix leave `_response_speaker` returning None, so the VO
  speaker must equal `SPEAKERS[bid]` — all 10 new entries follow this.
- `collectibles.py`: `JOSH5_CONVERSATIONS` (6) + `validate_josh5_collectibles()`.
- `epilogue.py`: 21 lenses; `validate_epilogue` seeds a save earning
  [silence, list, blind, quiet_return] with primary silence, and checks
  NG+ keeps all three flags.
- `campaign_walk.py`: walk 190 → 202, middle leg 44 → 49, dialogue
  picks 63 → 73, boundaries
  [0, 53, 119, 126, 135, 140, 145, 153, 160, 168, 202].
- `vertical_slice_2.py`: 60 → 66 beats, picks 17 → 23; segments wake
  (+J07.5a, 9→10), squad (+J08.6a, 11→12), friends (+J09.4b, 7→8),
  survivors (+J9B.3b, 6→7), convoy (+J10.8b, 11→12), sewers (+J11.2c,
  8→9); total est 56 → 59 min.
- `vertical_slice_3.py`: 33 → 34 beats, picks 15 → 16; segment
  confront (+J17.2b, 8→9); total est 37 → 38 min.
- `performance.py` / `audit6.py`: josh STAGE_ACTORS 647 → **683**,
  updated together (sprint-10 vacuous-pin lesson — the two pins must
  move as one). The mock measured 683 live; 647 + 12 beats is not 659,
  because each beat spawns more than one actor (trigger volume + note
  + marks). Re-measure, never add.
- `echo_validate.py`: new `_josh_deep5()` section; `_josh` 131 → 143
  with chapter pins 7: 9→10, 8: 11→12, 9: 7→8, 9b: 6→7, 10: 11→12,
  11: 8→9, 12: 6→7, 13: 8→9, 13c: 4→5, 14: 7→8, 16: 7→8, 17: 8→9;
  `_vo_script` 207/415 → 217/435; `_accessibility` 228 → 238 subtitled;
  `_epilogue` 18 → 21 lenses; `_slice2` 60 → 66; `_slice3` 33 → 34;
  `_campaign` 190/44 → 202/49; QA-case pin 416 → 428; `_collectibles`
  + josh5 validation, conversations 68 → 74 (the pin appears twice —
  both updated).
- `deepen3_validate.py`: EXPECTED_JOSH_BEATS +12 in order;
  EXPECTED_JOSH_CHAPTERS 7:10, 8:12, 9:8, 9b:7, 10:12, 11:9, 11b:8,
  12:7, 13:9, 13b:5, 13c:5, 14:8, 15:7, 16:8, 17:9, 18:7, 19:7, E:5;
  plus the second chapter-pin set in `_josh()` (ch. 10: 11→12,
  ch. 16: 7→8, ch. 17: 8→9) — that second set was caught by a failing
  run, not the first pass. The earlier deepening sections in
  `echo_validate.py` (`_josh_deep2`, `_josh_deep3`, `_josh_deep4`, and
  the `_josh_arc` chapter pins) also pin the totals as of their sprint
  and all had to move to 143 — same lesson, fourth time.
- `mock_run.py`: `_slice2_checks` and `_slice3_checks` pins 60→66 and
  33→34, docstrings 131 → 143 Josh beats.
- `editor_tools.py`: slice2 "60 beats" → 66, slice3 "33 beats" → 34,
  "VO covers 207 beats" → 217, josh mock "683 actors".

## Bugs caught by failing runs, not the first pass

(1) The build script's `insert_after_block` helper inserted new beats
between a `_b(...)` call's closing paren and its trailing comma — the
comment said "include a following comma if present" but the code did
not do it, so all 12 beat inserts (and the dialogue/VO bracket inserts)
landed with a stray comma line and `josh_beats.py` would not compile.
Fixed the helper to swallow the comma, reset the tree, re-ran.
(2) The `campaign_walk.py` docstring anchor for the deepening-4 lenses
note matched 0 times — "The" is mid-sentence there, not line-start, so
the anchor's leading spaces were wrong. Fixed the anchor.
(3) The `echo_validate.py` conversations pin appears twice — both
moved to 74 (same lesson as deepening 4, at 68).
(4) A stray duplicate fragment from an earlier edit made one
`audit6.py` rep call pass 4 arguments instead of 3, so `count` was a
string and the assert message itself raised a `TypeError` instead of
an `AssertionError` — the assert helper now builds its message with
concatenation, not `%` formatting, so a bad anchor can never hide
behind a formatting error again.

## QA cases

JD5-01–JD5-06 / EL5-01–EL5-06 in `Docs/qa-playtest.md`, all NOT RUN.
EL5-05 and EL5-06 pin the ending-unchanged decision: the full-campaign
walk still ends The Witness, the slice-3 cold walk still ends The Quiet
Return, because the new lens flags sit on second options.

## What was NOT built

- No new maps, ripples, or fixed-point touches. J13C.2a and J16.3b are
  objective beats only — the street after the rewrite, the keycard on
  the stair; no choice, no save branch. Save-Ava/Isabella branching is
  still Hunter's call.
- No 1939 Germany content. No re-order or gating of existing lenses.
  No change to `T1_LOOK` (still "night"). No VO recorded.
- Nothing in this sprint touches combat, weapons, audio, graphics, or
  the save format (still v6).
