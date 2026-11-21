# ECHO — Josh arc deepening 3 + epilogue lenses (Sprint 6 of the second 10, Nov 21, 2026)

Josh arc 107 → **119 beats**. Three new ending lenses (12 → **15**).
Six new walk-and-talks (conversations 48 → **54**). Campaign 652 → **682
beats** (718 in the data with the 36 Rivers interludes), 794 → **824
triggers**, subtitled 156 → **175**, VO 144 → **163 beats / 327 lines**,
dialogue beats 139 → **149** (302 options), full-campaign walk 166 → **178
beats**, slice 2: 52 → **55 beats**, slice 3: 27 → **30 beats**. Josh mock
578 → **614 actors** (budget 700). QA cases 269 → **281** (JD3/EL3, all
NOT RUN).

## The 12 new beats

All inside existing chapters/states, on existing maps. No new maps, no
new ripples, no fixed-point touches, no timeline moves. Each beat has a
trigger, a lighting entry, a subtitle speaker, and (for the 10 dialogue
beats) a VO script entry.

| Beat | Ch. | Kind | Choice (flag A / flag B) |
|---|---|---|---|
| J07.3a The Neighbour | 7 | dialogue (Neighbour) | lie to her / tell the truth (`lied_neighbour` / `told_neighbour_truth`) |
| J9B.2a The Guide's Price | 9b | dialogue (Sewer Guide) | promise passage / promise medicine (`guide_promised_passage` / `guide_promised_medicine`) |
| J10.7a Through the Gates | 10 | objective | none — quiet beat after the fire |
| J12.3a The Warehouse, After | 12 | dialogue (FAR Leader) | tell her about the rig / keep it quiet (`told_leader_rig` / `kept_rig_quiet`) |
| J13B.1b Charlie's Wires | 13b | dialogue (Charlie) | trust Charlie's wiring / trust Ava's rewire (`trusted_charlie_wires` / `trusted_ava_wires`) |
| J13C.1a The Porch Light | 13c | sight hold 3 s | none — the porch light still on before the rewrite; shown, never played |
| J14.1a The Crowd's Voice | 14 | dialogue (Marcher) | hold the line / tell her the plan (`told_marcher_hold` / `told_marcher_plan`) |
| J15.2a Ava Counts | 15 | dialogue (Ava) | east hall / west hall (`chose_east_hall` / `chose_west_hall`) |
| J16.3a The Stairwell | 16 | dialogue (Charlie) | joke / stay quiet (`charlie_stairs_joke` / `charlie_stairs_quiet`) |
| J17.3a Charlie Hesitates | 17 | dialogue (Charlie) | wait for him / push him in (`waited_charlie_portal` / `pushed_charlie_portal`) |
| J18.3a The Cashier's Answer | 18 | dialogue (Cashier) | ask her what she told him / leave her be (`asked_cashier` / `left_cashier`) |
| J19.2a Dylan's Doubt | 19 | dialogue (Dylan) | leave the doubt / answer it (`dylan_doubt_unanswered` / `dylan_doubt_answered`) |

Every dialogue beat is a real choice: both options land a flag in the
shared save and are remembered by the present (`CHOICE_EFFECTS`, 20 new
entries). No choice changes a trial outcome, a ripple, or a fixed point.

## The three new ending lenses

Inserted in `ENDING_LENSES` after `the_echo` and before `the_quiet_return`,
and in the same order in `ending_for()` code order. No re-ordering of
existing lenses, no gating of existing lenses — that is Hunter's call
(see the sprint-8 note below).

| Lens | Flag | Line |
|---|---|---|
| the_price | `guide_promised_medicine` | You paid the sewer guide's price in medicine, not in promises — and the reset world kept the receipt. |
| the_plan | `told_marcher_plan` | You told the marcher the plan, and the crowd carried it up top while you carried it under. |
| the_doubt | `dylan_doubt_answered` | You answered Dylan's doubt in the library, and he went in knowing why. |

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

This sprint repeats the same pattern but deliberately safer: all three
new lens flags sit on the **SECOND option** of their beats. The
full-campaign walk takes first options only, so it earns none of them
and keeps primary **The Witness** with earned
[witness, named, erased, echo, quiet_return]. The slice-3 cold walk
also takes first options only, so it earns none of them and keeps
**The Quiet Return** with earned [quiet_return] only. A player who
picks the second option on J9B.2a, J14.1a, or J19.2a earns that lens
instead — the system works as designed; the walk just does not show it.

## Six new walk-and-talks (`JOSH3_` in `collectibles.py`)

Companions only (Dylan, Charlie, Ava, FAR leader — `COMPANIONS` has no
one else). All before ch. 15 for Ava, same rule as deepening 2.

| ID | Companion | State / map |
|---|---|---|
| josh3_conv_dylan_corner | Dylan | Riverside S2 |
| josh3_conv_charlie_market | Charlie | Riverside S2 |
| josh3_conv_dylan_warehouse | Dylan | FAR S3 |
| josh3_conv_ava_rig | Ava | FAR S3 |
| josh3_conv_charlie_stairs | Charlie | Campus S4 |
| josh3_conv_dylan_miami | Dylan | Miami S5 |

## Wiring

- `josh_beats.py`: 12 beats + 12 triggers + 10 DIALOGUE entries.
  Ch. 8 is 11 beats, ch. 10 is 10, ch. 16 is 7, ch. 17 is 8.
- `dialogue.py`: 20 CHOICE_EFFECTS (dicts, `{"flag":..., "followup":...}`).
- `accessibility.py`: SPEAKERS +10; 4 new subtitle colours, all already
  used elsewhere (Sewer Guide #B0C8D8, Marcher #A0D8A0, Cashier #D8D8A0,
  Neighbour #D8C8A0), so contrast checks pass unchanged.
- `lighting.py`: BEAT_LIGHTS +12, all using labels already on the same map.
- `vo_script.py`: VO_SPEAKERS +3 (Sewer Guide, Marcher, Cashier;
  Neighbour was already in the cast); 10 new script entries / 20 lines.
  Cast is 44 names. VO speaker-agreement rule: responses with no
  "Name:" prefix leave `_response_speaker` returning None, so the VO
  speaker must equal `SPEAKERS[bid]` — all 10 new entries follow this.
- `collectibles.py`: `JOSH3_CONVERSATIONS` (6) + `validate_josh3_collectibles()`.
- `epilogue.py`: 15 lenses; `validate_epilogue` seeds a save earning
  [price, plan, doubt, quiet_return] with primary price, and checks NG+
  keeps all three flags.
- `campaign_walk.py`: `_SIGHT_HOLDS` + J13C.1a (3.0 s); walk 166 → 178,
  middle leg 34 → 40, dialogue picks 43 → 53, boundaries
  [0, 53, 108, 113, 121, 125, 129, 135, 141, 148, 178].
- `vertical_slice_2.py`: 52 → 55 beats, picks 11 → 13; segments wake
  (+J07.3a, est 6→7), survivors (+J9B.2a, 4→5), convoy (+J10.7a, 7→8);
  total est 48 → 51 min (still within 30–60).
- `vertical_slice_3.py`: 27 → 30 beats, picks 9 → 12; segments confront
  (+J17.3a, 7→8), miami (+J18.3a, 5→6), library (+J19.2a, 7→8);
  total est 31 → 34 min.
- `performance.py` / `audit6.py`: josh STAGE_ACTORS 578 → **614**,
  updated together (sprint-10 vacuous-pin lesson — the two pins must
  move as one; `_qa_audit_10` live-checks only trials/anchors/historic/
  design, NOT josh, so the josh pin can still drift silently).
- `echo_validate.py`: new `_josh_deep3()` section; `_josh` 107 → 119
  with chapter pins 16: 6→7, 17: 7→8, 10: 9→10; `_vo_script` 144/289 →
  154/309; `_accessibility` 156 → 166 subtitled; `_epilogue` 12 → 15
  lenses; `_slice2` 52 → 55; `_slice3` 27 → 30; `_campaign` 166/34 →
  178/40; QA-case pin 269 → 281; `_collectibles` + josh3 validation,
  conversations 48 → 54 (the pin appears twice — both updated).
- `deepen3_validate.py`: EXPECTED_JOSH_BEATS +12 in order;
  EXPECTED_JOSH_CHAPTERS 7:8, 9b:5, 10:10, 12:5, 13b:4, 13c:4, 14:6,
  15:6, 16:7, 17:8, 18:6, 19:6; plus the second chapter-pin set in
  `_josh()` (ch. 16: 6→7, ch. 17: 7→8, ch. 10: 9→10) — that second set
  was caught by a failing run, not the first pass.
- `mock_run.py`: `_slice2_checks` and `_slice3_checks` pins 52→55 and
  27→30, docstrings 107 → 119 Josh beats.
- `editor_tools.py`: slice2 "46 beats" → 55, slice3 "24 beats" → 30,
  "VO covers 144 beats" → 154, josh mock "614 actors".

## QA cases

JD3-01–JD3-06 / EL3-01–EL3-06 in `Docs/qa-playtest.md`, all NOT RUN.
EL3-05 and EL3-06 pin the ending-unchanged decision: the full-campaign
walk still ends The Witness, the slice-3 cold walk still ends The Quiet
Return, because the new lens flags sit on second options.

## What was NOT built

- No new maps, ripples, or fixed-point touches. J13C.1a is a sight hold
  only — the porch light is shown, never played, and the rewrite still
  plays unchanged.
- No 1939 Germany content. No save-Ava/Isabella branching. No re-order
  or gating of existing lenses. No change to `T1_LOOK` (still "night").
- No traversal routes on the intro-Lab or historic maps (only the Josh
  runtime opens `TraversalRun`s — same known limitation as sprint 5).
- Nothing in this sprint touches combat, weapons, audio, graphics, or
  the save format (still v4).
