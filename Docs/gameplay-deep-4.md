# ECHO — Gameplay deepening 4: combat + weapons + difficulty (Nov 21, 2026)

Hunter: "Run 10 more sprints" then "After 10 do another 10" — this is
sprint 5 of the second 10: combat. The chapters with the least combat
were ch. 7 (none), ch. 9 (one), ch. 11 (one), ch. 11b (one), ch. 12
(one), ch. 6c (Trial 3, one), T4 and T7 (Trials 4 and 7, none), and
ch. 17 (one). This pass adds 9 encounters, 2 weapons, and balance
notes, all in data, all validator-checked, nothing played in Unreal.

## What changed

- **New module `Content/Python/echo_kit/combat_deep4.py`** — 9
  encounters, same shape as `combat_deep3.py` (`cover`,
  `detection`, `checkpoint`, `tuned()`,
  `validate_combat_deep4()`), plus a Hard ammo floor: a
  firefight's Hard ammo must cover its Hard enemy count (at
  least one round per enemy on Hard). Total encounters across
  the five modules: **45** (10 systems-deep + 8 combat-deep + 9
  combat-deep-2 + 9 combat-deep-3 + 9 combat-deep-4).
- **Two new weapons in `weapons.py`** — Death Squad pistol
  (firearm, 45 dmg, 1500 cm, 8 rounds, unlock J14.4) and
  flashlight (tool, 0 dmg, 1000 cm, infinite, unlock J07.2).
  Registry now **9 weapons** (3 registry + 6 new). Tools cannot
  kill; the flashlight never runs out and never becomes a weapon.
- **Balance notes in `difficulty.py`** — `ENCOUNTER_BALANCE`:
  per-kind, per-mode guidance the encounter modules are tuned
  against, for `firefight` and `stealth_to_firefight` (2 kinds x
  3 modes), read back through `balance_note(kind, mode)`. The
  firefight Hard note states the ammo floor.
- **6 new cover points in `combat.py`** — Trial 3 fundraiser
  (banquette, podium), Trial 4 drafting room (girder, scaffold),
  Trial 7 city hall (desk, column). Ch. 6c, T4 and T7 had no
  cover points at all before this pass.

## The encounters (one line each)

| Encounter | Beat | Ch. | Kind | Weapon | Why this beat |
|---|---|---|---|---|---|
| CE4_ch7_photos | J07.2 | 7 | stealth | — | Overlay on the Sight hold — a patrol sweeps the street while Josh reads the photos |
| CE4_ch9_chalkboard | J09.2 | 9 | stealth | — | Overlay on the chalkboard puzzle — a patrol passes the classroom door |
| CE4_ch11_sewer_plan | J11.3 | 11 | stealth | — | Overlay on the distraction dialogue — a guard patrols the sewer junction |
| CE4_ch11b_jump_cars | J11B.3 | 11b | stealth_to_firefight | josh_pistol | Stay low across two cars, then the third car is a firefight |
| CE4_ch12_whisper | J12.1a | 12 | stealth | — | Overlay on Dylan's whisper — a squad patrol sweeps the riverbank |
| CE4_ch6c_ledger | T3B.4 | 6c | stealth | — | Overlay on the file puzzle — fundraiser security passes the table |
| CE4_chT4_plans | T4B.3 | T4 | stealth | — | Overlay on the plan-swap checklist — a surveyor patrols the drafting room |
| CE4_chT7_deal | T7B.3 | T7 | stealth_to_firefight | rivers_pistol | The aide talks while the mayor's guard sweeps the hall; if seen, the hall is a firefight |
| CE4_ch17_lab_after | J17.2a | 17 | stealth | — | Overlay on the lab-after objective — the guards sweep the lab while Josh takes what matters |

## Design calls in this pass

- **Two beats were considered and rejected, on the record.**
  J12.2 ("Bagged") is scripted — "you cannot fight it" — so it
  gets no encounter; J12.1a (Dylan's whisper) is the free beat
  around it. J17.2 (Rivers' suicide) is a cutscene the player
  watches with no player action, so it gets no encounter;
  J17.2a (the lab, after the shot) is the free beat around it,
  and the encounter starts after the shot. Both beats are in
  `FORBIDDEN_BEATS`, and the validator enforces it.
- **No duplicates across modules.** `TAKEN_BEATS` is the union
  of the four earlier modules' 35 beats, and the validator
  cross-checks it against those modules, so the tuple cannot
  drift silently.
- **Overlays, labelled as overlays.** All nine are overlays on
  non-combat beats (Sight, puzzle, dialogue, checklist,
  objective). Being seen resets the beat, never a death. Each
  beat's own mechanic is intact — the encounter is pressure on
  top of it, not a rewrite.
- **The Hard ammo floor is a floor, not a shooting-only win.**
  With 34 dmg a pistol needs 3 hits to drop a 100 HP enemy, so
  a Hard firefight is not won by shooting alone — combat.py's
  own Firefight rule still stands (when ammo runs out the
  director offers duck / run / hide, never a death). The floor
  only guarantees at least one round per Hard enemy: 4 Hard
  rounds vs 2 enemies (jump cars), 4 vs 3 (the deal). The
  earlier "winnable on every difficulty" wording from deep 3
  is not repeated here, because it overstated what the ammo
  counts prove.
- **Weapons do not re-tune the shooter profiles.** The squad
  pistol is new (45 dmg, between Josh's pistol and a squad
  rifle — a military pistol in untrained hands). Difficulty
  changes what the player faces (enemy HP / damage), not what
  the player carries — weapon damage never scales, and the
  validator pins squad-pistol damage at 45 on Hard.

## Difficulty table (menus) — unchanged

| Mode | Enemy HP | Enemy dmg | Detect range | Suspicion | Ammo | Timed | Spider sweep | Grip drain |
|---|---|---|---|---|---|---|---|---|
| Story | 75 | 30 | 1600 cm | 27 %/s | x2.0 | x1.5 | x1.5 | x0.6 |
| Normal | 100 | 50 | 2000 cm | 45 %/s | x1.0 | x1.0 | x1.0 | x1.0 |
| Hard | 125 | 70 | 2200 cm | 63 %/s | x0.75 | x0.75 | x0.75 | x1.4 |

## Validation

- `python3 -m echo_kit.combat_deep4` — PASSED (9 encounters).
- `python3 -m echo_kit.weapons` — PASSED (9 weapons, tools deal
  0, melee infinite, unlocks real, ammo scales with difficulty).
- `python3 -m echo_kit.difficulty` — PASSED (3 modes, shared
  multipliers pinned to accessibility, ordering strict, timed
  floor 5 s, balance notes read back).
- `echo_validate.py` — PASSED (new `_combat_deep4` section, pins
  45 total encounters, 9 weapons, 6 new, 2 balance-note kinds;
  "standard" tunes identically to "normal" for every encounter;
  Hard ammo floor holds for both firefights; QA pin 256 → 269).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py all` — 0 failures.
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape
  as before).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).
- One of my own bugs caught while wiring: an edit swallowed the
  `def mode_for(name):` line in `difficulty.py` (the
  `ENCOUNTER_BALANCE` block replaced the def line, leaving its
  body orphaned) — caught by `NameError: mode_for is not
  defined` on the first run, the def line restored, all three
  module validators green after.

## Counts after this sprint

**652 campaign beats** (688 in the data with the 36 Rivers
interludes), **794 triggers**, 53 quests, 156 subtitled, 144 VO
beats / 289 lines (all scripted, no recording); **45 combat
encounters**, **9 weapons**, 3 difficulty modes, 16 traversal
routes, **47 puzzles**, 84 texture keys / 21 models / 11 HDRIs.
No new beats, maps, chapters, or assets.

## Still needs the laptop

Push all local commits from his laptop (now 44 after this commit);
build the 9 encounters in PIE and run CD4-01–CD4-09, WP2-01–WP2-02
and DF2-01–DF2-02 (all NOT RUN); weapon Blueprints + firing
animations for the 2 new weapons (squad pistol, flashlight), NPC
perception AI, and cover geometry for the 9 encounters (the
Trial 3 banquette / podium, Trial 4 girder / scaffold and Trial 7
desk / column need real meshes at the cover coordinates for the
cover to read as cover in-engine). Everything in "Still needs the
laptop" from §48 still stands.
