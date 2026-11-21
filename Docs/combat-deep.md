# ECHO — Combat deepening: 8 encounters for the Josh arc (Nov 21, 2026)

The systems pass (`systems_deep.py`) shipped 10 encounters; this
module (`combat_deep.py`) adds 8 more, all on Josh-arc beats in
chapters 8, 11, 11b, 15 and 16 — the chapters the second vertical
slice plays through (8, 11, 11b) and the two chapters after it
(15, 16). Same shape as the systems-deep encounters, plus the three
fields a playtest actually needs: `cover` (cover-point labels from
`combat.COVER_POINTS`), `detection` (the Detection zone: range,
cone, what changes per difficulty), and `checkpoint` (the beat the
director resets to on a fail — always the encounter's own beat; a
fail is a retry, never a death). Everything is validator-checked by
`combat_deep.validate_combat_deep()` and by the `_combat_deep`
section of `echo_validate.py`. Nothing here has been played in
Unreal — no weapon Blueprint, no firing animation, no spider mesh,
no NPC perception AI exists yet. The director's Firefight /
Detection / SpiderScan are the playable stand-ins until Hunter
builds those on his laptop.

## The encounters

| # | Encounter | Beat | Map | Ch. | Kind | Shooter | Waves (Story / Std / Hard) | Ammo (Std) | Checkpoint |
|---|---|---|---|---|---|---|---|---|---|
| 1 | CE_ch8_breach_clear | J08.1 | L_Josh_Riverside | 8 | firefight | squad | [2] / [2,1] / [2,2] | 30 | J08.1 |
| 2 | CE_ch8_ambush_rivers | J08.7 | L_Josh_Riverside | 8 | firefight | rivers | [2] / [2] / [2,1] | 6 | J08.7 |
| 3 | CE_ch11_sewer_guard | J11.2 | L_Josh_Sewers | 11 | stealth | — | — | — | J11.2 |
| 4 | CE_ch11_girder_fire | J11B.6 | L_Josh_Riverside | 11b | stealth_to_firefight | josh | [1] / [2] / [2,1] | 6 | J11B.6 |
| 5 | CE_ch15_tail_guard | J15.1 | L_Josh_Campus | 15 | stealth | — | — | — | J15.1 |
| 6 | CE_ch15_hall_overwatch | J15.3 | L_Josh_Campus | 15 | stealth | — | — | — | J15.3 |
| 7 | CE_ch16_stairwell_breach | J16.3 | L_Josh_Campus | 16 | firefight | josh | [2] / [2,1] / [2,2,1] | 6 | J16.3 |
| 8 | CE_ch16_spider_nest | J16.1 | L_Josh_Campus | 16 | spider | — | — (sweep 8 s) | — | J16.1 |

Tuning (same multipliers as the rest of the game, from
`accessibility.DIFFICULTY`): suspicion 27 / 45 / 63 %/s, detection
range 1600 / 2000 / 2200 cm, spider sweep 12 / 8 / 6 s, ammo base ×
2 / ×1 / ×0.67 floored at 1. `combat_deep.tuned(id, difficulty)`
computes all of it; the validator runs it for all 8 × 3.

## Per-encounter notes

- **CE_ch8_breach_clear (J08.1):** staged breach — Unit 14 holds
  the door while the squad clears room by room. The waves are the
  squad's targets, not the player's kills. Cover: the car, the wall.
- **CE_ch8_ambush_rivers (J08.7):** staged ambush — Rivers takes
  the burglars while Unit 14 holds the perimeter. The player never
  fires on Rivers and no wave ever targets Isabella: her living is
  the fixed point (J08.8).
- **CE_ch11_sewer_guard (J11.2):** the rehearsal — a second guard
  walks the junction lane on Standard+ (ping-pong patrol); on Story
  the lane is empty. Being seen resets the rehearsal to the manhole.
  Cover: the pipe, the junction wall (new points in
  `combat.COVER_POINTS`, inside the Sewers bounds).
- **CE_ch11_girder_fire (J11B.6):** the girder under fire (route
  `girder_severed_line`, `under_fire` True). There is no cover on a
  girder — the only defence is speed and the grip meter. If seen,
  the squad opens up; a slip or a shot resets to the car roof
  checkpoint. Detection range 2200 cm: the squad watches from the
  platform.
- **CE_ch15_tail_guard (J15.1):** tail the guard across 2 waypoints;
  Ava calls them on comms. A second patrol joins the hall on Hard.
  Being seen resets to the stairwell door.
- **CE_ch15_hall_overwatch (J15.3):** move only when Ava says the
  hall is clear; on Hard a roaming squad member patrols the hall.
  This beat sits two beats before J15.4 (Ava's death, a fixed point);
  the encounter never touches it.
- **CE_ch16_stairwell_breach (J16.3):** 2 stairwell waypoints, then
  the wave. Josh has 6 rounds; on Hard the third wave (5 enemies
  total) cannot be shot through, so the director must offer duck /
  run — that is the design, not a bug (see `combat.py`: 3 hits kill
  1 enemy, so 9 hits would be needed for 3 enemies on 6 rounds).
- **CE_ch16_spider_nest (J16.1):** the sweep is 360 degrees — there
  is no safe angle, only timing. Hold your breath with `D.breath()`
  while the beam is on you; being spotted resets to the desk. The
  scaffold route `spider_scaffold` (J16.1a) is the way over it.

## Rules (enforced by the validator)

- **No encounter touches a fixed point.** J15.4 (Ava's death) and
  J08.4 (the Khan flash) have no encounter and never will.
- **Waves never decrease** across Story → Standard → Hard, and a
  firefight's ammo comes from `combat.SHOOTERS` for its shooter.
- **"Shooter" is the player character's weapon profile** and must
  match the beat's own trigger where the beat is a combat beat
  (J08.1 squad, J08.7 rivers). Stealth beats have shooter None.
- **Stealth kinds need a detection zone; staged firefights must not
  carry one** (there is nothing to detect).
- **Cover labels must be real points** in `combat.COVER_POINTS` for
  the encounter's map, and detection ranges stay in 1200–2600 cm.
- **One encounter per beat** in this module; the convoy beats
  (J10.2, J10.4, J10.6) are `setpieces.ConvoyChase`, not Firefight,
  so they have no encounter here.

## What still needs Hunter's laptop (Blueprint / animation gaps)

- **Weapon Blueprint + firing animation** — every firefight
  (J08.1, J08.7, J11B.6, J16.3) runs on the director's Firefight
  until a weapon exists. No muzzle, no recoil, no reload animation.
- **NPC perception AI** — every stealth beat (J11.2, J15.1, J15.3)
  runs on the director's Detection zone until guards have real
  sight cones and patrol AI. The `npc_ai.py` specs (GuardBrain,
  difficulty multipliers) are the build sheet.
- **Spider mesh + laser** — J16.1 runs on `combat.SpiderScan`
  (timed sweep + hold-breath) until the spider has a mesh and a
  visible beam.
- **Cover geometry** — the cover labels are points in data; the
  greybox needs the actual car / wall / dumpster / pipe / desk /
  cabinet / pillar / crate meshes at those coordinates for the
  cover to read as cover in-engine.

## QA cases

Combat-deep cases are CE-01–CE-08 in `Docs/qa-playtest.md`. All
NOT RUN — every one needs the editor.

## Combat deepening 2: 9 encounters for the thin chapters (Nov 21, 2026)

The systems pass shipped 10 encounters and the first combat-deep
pass added 8 on ch. 8 / 11 / 11b / 15 / 16. This module
(`combat_deep2.py`) adds 9 more on the chapters that were still thin
on combat — ch. 9, 12, 13, 14, 17 and 19 — **27 encounters in total**
across the three modules. Same shape, same rules, same validator
(`combat_deep2.validate_combat_deep2()` + the `_combat_deep2` section
of `echo_validate.py`, which also pins the 27 total). Nothing here
has been played in Unreal. The next pass, combat-deep-3
(`Docs/gameplay-deep-3.md`), adds 9 more on ch. 2 / 6b / 10 / 13 /
15 plus a weapons registry (7 weapons, 4 new) and a difficulty
module (Story / Normal / Hard) — **36 encounters in total**.

| # | Encounter | Beat | Map | Ch. | Kind | Shooter | Waves (Story / Std / Hard) | Ammo (Std) | Checkpoint |
|---|---|---|---|---|---|---|---|---|---|
| 9 | CE2_ch9_textbook_sight | J09.4 | L_Josh_Riverside | 9 | stealth | — | — | — | J09.4 |
| 10 | CE2_ch12_yard_stealth | J12.1 | L_Josh_FAR | 12 | stealth | — | — | — | J12.1 |
| 11 | CE2_ch13_last_stand | J13.1a | L_Josh_FAR | 13 | firefight | josh | [1] / [1,1] / [2,1] | 6 | J13.1a |
| 12 | CE2_ch13_smoke_waypoints | J13.2 | L_Josh_FAR | 13 | stealth | — | — | — | J13.2 |
| 13 | CE2_ch14_manhole_route | J14.2 | L_Josh_Sewers | 14 | stealth | — | — | — | J14.2 |
| 14 | CE2_ch14_sewer_water | J14.3 | L_Josh_Sewers | 14 | stealth | — | — | — | J14.3 |
| 15 | CE2_ch17_confrontation_patrol | J17.1 | L_Josh_Campus | 17 | stealth | — | — | — | J17.1 |
| 16 | CE2_ch19_social_stealth | J19.1 | L_Miami1989 | 19 | stealth | — | — | — | J19.1 |
| 17 | CE2_ch19_hallway_run | J19.3 | L_Miami1989 | 19 | stealth | — | — | — | J19.3 |

### Per-encounter notes

- **CE2_ch9_textbook_sight (J09.4):** stealth overlay on a sight
  hold — a Death Squad patrol crosses the schoolyard while Josh
  holds Timeline Sight on the textbook. On Story the yard is empty
  and the hold is free. Being seen breaks the hold and resets to
  the sight start. Cover: the car, the wall.
- **CE2_ch12_yard_stealth (J12.1):** the FAR yard — stay out of the
  patrol's sight cone to reach the abduction. A second patrol joins
  the fence line on Hard. Being seen resets to the yard gate.
  Cover: the crate, the barrel.
- **CE2_ch13_last_stand (J13.1a):** covering fire while the FAR line
  falls back. Josh has 6 rounds; the Hard waves (3 enemies) fit the
  ammo, so this one is winnable on every difficulty — unlike the
  J16.3 stairwell breach, where Hard outruns the ammo by design.
  Cover: the crate, the shelf.
- **CE2_ch13_smoke_waypoints (J13.2):** three waypoints through the
  smoke; the smoke shortens every sight line to 1800 cm, which is
  the encounter's whole point. A patrol crosses each waypoint on
  Standard+, two on Hard. Cover: the shelf, the crate.
- **CE2_ch14_manhole_route (J14.2):** follow the guide down while a
  squad sweep crosses the manhole above. On Story the street above
  is empty. Cover: the pipe, the grate.
- **CE2_ch14_sewer_water (J14.3):** three waypoints in rising water
  while a guard walks the junction. The water is the clock, the
  patrol is the test. On Hard a second guard walks the far pipe.
  Cover: the junction, the pipe.
- **CE2_ch17_confrontation_patrol (J17.1):** stealth overlay on a
  dialogue beat — a guard patrol sweeps the hall behind Rivers
  while the confrontation plays. Being seen resets the
  confrontation. On Story the hall is empty and the dialogue is
  free. Cover: the pillar, the crate.
- **CE2_ch19_social_stealth (J19.1):** social stealth — ask 2
  students without standing out. A prefect patrols the hall;
  asking in the open on Standard+ draws his eye. Cover: the locker
  row, the bench (new points in `combat.COVER_POINTS`, inside the
  Miami bounds).
- **CE2_ch19_hallway_run (J19.3):** two waypoints with firing behind
  you — run, do not fight. The encounter never offers a shot back.
  On Hard a squad member enters the hall and cuts the first
  waypoint off. This beat sits one beat before J19.4 (the final
  ripple, Q1 unresolved); the encounter never touches it. Cover:
  the column, the locker.

### Rules added in this pass (enforced by the validator)

- **No duplicate beats across modules.** `TAKEN_BEATS` lists the 9
  beats already covered by systems-deep / combat-deep; this module
  refuses any of them. That is why ch. 13 uses J13.1a / J13.2
  (J13.1 is `CE_far_yard_holdout`) and ch. 17 uses J17.1 (J15.3 is
  `CE_campus_hall_clear`).
- **No encounter on J19.2 or J19.4.** J19.2 is a dialogue choice
  (kill / spare / talk — recorded, changes nothing yet) and J19.4
  is the final ripple cutscene (Q1 unresolved). Neither is a fight.
- **Overlays are labelled as overlays.** J09.4 and J17.1 are not
  combat beats; their encounters are patrols the player must not
  attract while the beat runs. The notes say so explicitly, so a
  playtester does not read them as a changed beat.

### Traversal routes added in this pass (10 total)

- **`far_yard_wall`** (L_Josh_FAR, ch. 12, 5 nodes, 961 cm): over
  the yard wall instead of through the gate, while the yard patrol
  walks the fence line. Pairs with CE2_ch12_yard_stealth.
- **`miami_roof_run`** (L_Miami1989, ch. 19, 5 nodes, 1104 cm):
  over the gym roof and down the awning to the court — the way out
  that does not cross the hall. Pairs with CE2_ch19_hallway_run.
- **`campus_roof_escape`** (L_Josh_Campus, ch. 17, 5 nodes,
  1104 cm): over the hall roof and down to the quad, while the
  guard patrol sweeps the hall below. Pairs with
  CE2_ch17_confrontation_patrol.

All three are `under_fire` False (only the girder is under fire, by
validator rule), all nodes sit inside their map bounds, and every
route completes in a `TraversalRun` with grip to spare.

### QA cases

Combat-deep-2 cases are CD2-01–CD2-09 and traversal cases TR2-01–
TR2-03 in `Docs/qa-playtest.md`. All NOT RUN — every one needs the
editor.
