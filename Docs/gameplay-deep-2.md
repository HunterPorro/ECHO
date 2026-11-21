# ECHO — Gameplay deepening 2: combat + traversal for the thin chapters (Nov 21, 2026)

Hunter: "now next sprint" — gameplay deepening. The chapters with the
least combat were ch. 9, 12, 13, 14, 17 and 19, and traversal had 7
routes. This pass adds 9 encounters and 3 routes, all in data, all
validator-checked, nothing played in Unreal.

## What changed

- **New module `Content/Python/echo_kit/combat_deep2.py`** — 9
  encounters, same shape as `combat_deep.py` (`cover`, `detection`,
  `checkpoint`, `tuned()`, `validate_combat_deep2()`). Total
  encounters across the three modules: **27** (10 systems-deep + 8
  combat-deep + 9 combat-deep-2).
- **New Miami cover points in `combat.py`** — `Cover_Locker`,
  `Cover_Bench`, `Cover_Column` on `L_Miami1989`, inside the Miami
  bounds. Miami was the only Josh map with no cover points at all.
- **3 new traversal routes in `traversal.py`** — `far_yard_wall`
  (ch. 12), `miami_roof_run` (ch. 19), `campus_roof_escape` (ch. 17).
  **10 routes total.**
- **Docs:** `Docs/combat-deep.md` extended with the full table,
  per-encounter notes and the new rules; this file; QA cases
  CD2-01–CD2-09 and TR2-01–TR2-03 appended to `Docs/qa-playtest.md`
  (all NOT RUN); count pins updated in `Docs/game-systems.md`,
  `Docs/GROK-HANDOFF.md`, `Docs/josh-arc-plan.md`.

## The encounters (one line each)

| Encounter | Beat | Ch. | Kind | Why this beat |
|---|---|---|---|---|
| CE2_ch9_textbook_sight | J09.4 | 9 | stealth | Patrol overlay on the textbook sight hold |
| CE2_ch12_yard_stealth | J12.1 | 12 | stealth | The beat is already a stealth trigger |
| CE2_ch13_last_stand | J13.1a | 13 | firefight | Covering fire, Josh 6 rounds, winnable on Hard |
| CE2_ch13_smoke_waypoints | J13.2 | 13 | stealth | Smoke shortens sight to 1800 cm |
| CE2_ch14_manhole_route | J14.2 | 14 | stealth | Squad sweep crosses the manhole above |
| CE2_ch14_sewer_water | J14.3 | 14 | stealth | Rising water is the clock, patrol is the test |
| CE2_ch17_confrontation_patrol | J17.1 | 17 | stealth | Patrol overlay on the Rivers confrontation |
| CE2_ch19_social_stealth | J19.1 | 19 | stealth | Social stealth: ask 2 students, do not stand out |
| CE2_ch19_hallway_run | J19.3 | 19 | stealth | Run, do not fight, firing behind you |

## Design calls in this pass

- **No duplicates across modules.** J13.1 and J15.3 are already
  covered (`CE_far_yard_holdout`, `CE_campus_hall_clear`), so this
  pass uses J13.1a / J13.2 and J17.1 instead. `TAKEN_BEATS` in
  `combat_deep2.py` enforces it.
- **Overlays, labelled as overlays.** J09.4 (sight hold) and J17.1
  (dialogue) are not combat beats; their encounters are patrols the
  player must not attract while the beat runs. Being seen resets
  the beat, never a death. This keeps the beat's own mechanic
  intact — the encounter is pressure on top of it, not a rewrite.
- **J13.1a is winnable on Hard, by contrast with J16.3.** The
  stairwell breach outruns Josh's 6 rounds on Hard (duck / run by
  design). The last stand's Hard waves total 3 enemies, so it fits
  the ammo. The two fights teach different lessons: one is a
  stand, the other is a retreat.
- **J19.3 never offers a shot back.** The beat says "run, do not
  fight", and the encounter honours it — the only stealth
  encounter in the game where the correct move is always to run.
- **No encounter on J19.2 or J19.4.** J19.2 is the kill / spare /
  talk choice (recorded, changes nothing yet); J19.4 is the final
  ripple (Q1 unresolved). Neither is a fight, and this pass does
  not make them one.

## Traversal routes (one line each)

| Route | Map | Ch. | Nodes | Length | Pairs with |
|---|---|---|---|---|---|
| far_yard_wall | L_Josh_FAR | 12 | 5 | 961 cm | CE2_ch12_yard_stealth |
| miami_roof_run | L_Miami1989 | 19 | 5 | 1104 cm | CE2_ch19_hallway_run |
| campus_roof_escape | L_Josh_Campus | 17 | 5 | 1104 cm | CE2_ch17_confrontation_patrol |

Each route's nodes sit inside its map bounds, grip costs are 0–15
per node, checkpoints at nodes 0 and 2, and every route completes
in a `TraversalRun` with grip to spare. None is under fire (only
the girder is, by validator rule).

## Validation

- `python3 -m echo_kit.combat_deep2` — PASSED (9 encounters).
- `echo_validate.py` — PASSED (new `_combat_deep2` section, pins
  27 total encounters and 10 routes).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py` — 0 failures on every target (all, intro, hub,
  josh, trials, anchors, trial1, historic, design, slice, slice2,
  slice3, ripple).
- `audit6.py` — exit 0, 0 FIX, 18 notes (same shape as before).

## Still needs the laptop

Push all local commits from his laptop (now 26 after this commit);
build the encounters in PIE and run CD2-01–CD2-09 and TR2-01–TR2-03
(all NOT RUN); weapon Blueprint + firing animation, NPC perception
AI, spider mesh / laser, and cover geometry for the 9 encounters
(the Miami locker / bench / column need real meshes at the cover
coordinates for the cover to read as cover in-engine). Everything
in "Still needs the laptop" from §30 still stands.
