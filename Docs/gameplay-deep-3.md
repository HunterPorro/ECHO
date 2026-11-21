# ECHO — Gameplay deepening 3: combat + weapons + difficulty (Nov 21, 2026)

Hunter: "Run 10 more sprints" — sprint 4 of 10, combat. The chapters
with the least combat were ch. 2 (the intro had no combat at all),
ch. 6b (Trial 2), ch. 10 (the car chase), ch. 13 and ch. 15. This
pass adds 9 encounters, a weapons registry, and a single difficulty
module, all in data, all validator-checked, nothing played in Unreal.

## What changed

- **New module `Content/Python/echo_kit/combat_deep3.py`** — 9
  encounters, same shape as `combat_deep.py` / `combat_deep2.py`
  (`cover`, `detection`, `checkpoint`, `tuned()`,
  `validate_combat_deep3()`), plus a `weapon` field: the weapon the
  encounter is fought with, so Firefight ammo comes from the
  weapon, not from a bare shooter profile. Total encounters across
  the four modules: **36** (10 systems-deep + 8 combat-deep + 9
  combat-deep-2 + 9 combat-deep-3).
- **New module `Content/Python/echo_kit/weapons.py`** — 7 weapons:
  3 registry firearms the directors already hand out (Josh's
  pistol 34 dmg / 6 rounds, squad rifle 50 / 30, Rivers' pistol
  50 / 6 — damage and ammo unchanged from the shooter profiles)
  and **4 new**: FAR rifle (40 dmg, 2400 cm, 12 rounds, unlock
  J13.1a), flare gun (tool, 0 dmg, 1500 cm, 3 flares, unlock
  J09.4), crowbar (melee, 30 dmg, 150 cm, infinite, unlock J11.2),
  smoke canister (tool, 0 dmg, 800 cm, 2 canisters, unlock J13.2).
  Tools cannot kill; melee is arm's reach and never runs out.
- **New module `Content/Python/echo_kit/difficulty.py`** — Story /
  Normal / Hard, one table. There was no difficulty.py before:
  the multipliers lived in `accessibility.DIFFICULTY` as story /
  standard / hard. "Normal" here is the same mode the rest of the
  code calls "standard" (`mode_for("standard") == "normal"`), and
  the shared multipliers are pinned equal to
  `accessibility.DIFFICULTY` by the validator, so there is one
  source of truth per tunable and two spellings of one mode name.
  New modifiers: enemy HP 75 / 100 / 125, enemy damage 30 / 50 /
  70. Timed beats never go below 5 s on any mode.
- **New cover points in `combat.py`** — Rivers home (sofa,
  doorframe, kitchen counter, inside the RiversHome bounds) and
  Trial 2 tenement (chimney, water tank, parapet at z=600 roof
  height, stairwell, tenant door, inside the Trial 2 bounds).
  Ch. 2 and ch. 6b had no cover points at all before this pass.

## The encounters (one line each)

| Encounter | Beat | Ch. | Kind | Weapon | Why this beat |
|---|---|---|---|---|---|
| CE3_ch2_home_dark | R01 | 2 | stealth | — | The dark house — slip room to room while the burglars sweep it |
| CE3_ch2_the_call | R01a | 2 | stealth | — | Overlay on the Okafor call — whisper, do not be heard |
| CE3_ch6b_rooftop_chase | T2B.3 | 6b | stealth_to_firefight | rivers_pistol | Chase across the rooftops, third roof is a firefight |
| CE3_ch6b_second_can | T2B.6b | 6b | stealth | — | The hall, in smoke — take the second can quietly |
| CE3_ch10_pit_flip | J10.4 | 10 | firefight | squad_rifle | Clear the escort's gunner, then PIT, slow motion |
| CE3_ch10_heli_cover | J10.7 | 10 | stealth | — | The helicopter spotlight walks fire ahead — move between sweeps |
| CE3_ch13_knife_talk | J13.3 | 13 | stealth | — | Overlay on the timed knife dialogue — talk, do not be seen |
| CE3_ch15_keycard_lift | J15.2 | 15 | stealth | — | The guard room — grab the keycard on Ava's "now" |
| CE3_ch15_last_call | J15.3a | 15 | stealth | — | Overlay on Ava's last call — stay hidden while she talks |

## Design calls in this pass

- **Ch. 16 is not in this pass on purpose.** J16.1, J16.1a, J16.2
  and J16.3 are all already covered (spider, spider nest,
  elevator, stairwell breach), so there is no free beat left
  there — adding one would double a fight chapter select already
  plays. The brief's ch. 16 slot is covered by that existing
  coverage.
- **No duplicates across modules.** T2B.10, J13.1, J13.1a, J13.2,
  J15.1 and J15.3 are already covered, so this pass uses the free
  beats around them. `TAKEN_BEATS` in `combat_deep3.py` enforces
  it, and the validator also checks every new beat against the
  full taken list.
- **Overlays, labelled as overlays.** R01a (the call), J13.3 (the
  knife, timed 10 s) and J15.3a (Ava's last call) are not combat
  beats; their encounters are patrols the player must not attract
  while the beat runs. Being seen resets the beat, never a death.
  This keeps each beat's own mechanic intact — the encounter is
  pressure on top of it, not a rewrite.
- **The ch. 2 encounters never stage Isabella's death.** It is
  the fixed point the R01 beat's own text holds off-screen. The
  encounters are Rivers slipping through the dark house while the
  burglars sweep it, and the call he makes after. No weapon is
  ever offered on a fixed-point beat.
- **J15.3a never touches J15.4.** Ava's last call is the beat
  before her death; the encounter is the patrol outside the hall
  while she talks, and it ends when the call ends.
- **Weapons do not re-tune the shooter profiles.** A firearm's
  damage matches its shooter profile where it has one (squad
  rifle 50 = squad, Rivers' pistol 50 = rivers, Josh's pistol
  34 = josh). The FAR rifle is new (40 dmg, between Josh's pistol
  and a squad rifle — a resistance weapon, not a military one).
  Difficulty changes what the player faces (enemy HP / damage),
  not what the player carries — weapon damage never scales.
- **Winnable on every difficulty.** The two firefights fit their
  ammo on Hard: the rooftop chase totals 3 enemies against 6
  rounds (Rivers' pistol), the PIT flip totals 3 against 30
  (squad rifle). The FAR rifle's 12 rounds become 9 on Hard,
  still enough for any single encounter in the game.

## Difficulty table (menus)

| Mode | Enemy HP | Enemy dmg | Detect range | Suspicion | Ammo | Timed | Spider sweep | Grip drain |
|---|---|---|---|---|---|---|---|---|
| Story | 75 | 30 | 1600 cm | 27 %/s | x2.0 | x1.5 | x1.5 | x0.6 |
| Normal | 100 | 50 | 2000 cm | 45 %/s | x1.0 | x1.0 | x1.0 | x1.0 |
| Hard | 125 | 70 | 2200 cm | 63 %/s | x0.75 | x0.75 | x0.75 | x1.4 |

## Validation

- `python3 -m echo_kit.difficulty` — PASSED (3 modes, shared
  multipliers pinned to accessibility, ordering strict, timed
  floor 5 s). Two of my own bugs caught while wiring: an extra
  closing brace in the table, and a `%`-format bug in the mode
  check.
- `python3 -m echo_kit.weapons` — PASSED (7 weapons, tools deal
  0, melee infinite, unlocks real, ammo scales with difficulty).
- `python3 -m echo_kit.combat_deep3` — PASSED (9 encounters).
- `echo_validate.py` — PASSED (new `_combat_deep3` section, pins
  36 total encounters, 7 weapons, 4 new, 3 modes; "standard"
  tunes identically to "normal" for every encounter).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py` — 0 failures on all targets.
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape
  as before).

## Still needs the laptop

Push all local commits from his laptop (now 33 after this commit);
build the 9 encounters in PIE and run CD3-01–CD3-09, WP-01–WP-04
and DF-01–DF-03 (all NOT RUN); weapon Blueprints + firing
animations for the 4 new weapons (FAR rifle, flare gun, crowbar,
smoke canister), NPC perception AI, and cover geometry for the 9
encounters (the Rivers-home sofa / doorframe / kitchen counter
and the Trial 2 chimney / water tank / parapet / stairwell /
tenant door need real meshes at the cover coordinates for the
cover to read as cover in-engine). Everything in "Still needs the
laptop" from §37 still stands.

---

# ECHO — Gameplay deepening 3 (continued): traversal + puzzles for the thin chapters (Nov 21, 2026)

Hunter: "Run 10 more sprints" then "After 10 do another 10" — this is
sprint 5 of the first 10: traversal + puzzles. The chapters with the
least traversal were ch. 7 (none), ch. 9b (hub, none), ch. 13 (FAR,
one), ch. 15 (lab ducts, none), ch. 18 (Miami, none) and ch. E (gala,
none). The quests with no deduction puzzle were H2 (Lorenzo), H5
(Archimedes), A3 (Crowded Night), T4 (the rail extension), ch. 7
(Josh waking up) and ch. 18 (Miami).

## 6 new traversal routes (10 → 16)

All in `traversal.py`, same shape as the existing ten (nodes with
label / position / kind / grip cost / height delta, checkpoints
including node 0, slip resets to the last checkpoint, never a death).
None is under fire — only the girder is, and the validator still
enforces that. Host beats are named in each note; the three routes
the beats name still open themselves, and the other thirteen open
from the console (see `D.open_route` below).

- **school_fire_escape** (L_Josh_Riverside, ch. 7, J07.1 area) —
  6 nodes, 800 cm, checkpoints 0/3. The ruined school's fire escape
  on arrival: the first climb of the Josh arc, before the bombs
  start falling. Teaches the grip meter early, with no enemies.
- **hub_alley_climb** (L_Josh_Riverside, ch. 9b) — 5 nodes, 683 cm,
  checkpoints 0/2. The alley behind the bodega, the hub's everyday
  climb — over the back wall and down into the yard, the way the
  kids take when the street is watched.
- **campus_lab_ducts** (L_Josh_Campus, ch. 15) — 5 nodes, 883 cm,
  checkpoints 0/2. The campus lab's vent ducts above the guard
  room — the way to the keycard roof without crossing the hall Ava
  is watching. A shimmy, not a climb.
- **far_barn_loft** (L_Josh_FAR, ch. 13) — 6 nodes, 883 cm,
  checkpoints 0/3. The FAR barn loft, the lookout over the yard.
- **miami_bleacher_run** (L_Miami1989, ch. 18) — 6 nodes, 966 cm,
  checkpoints 0/2. The bleachers and the scoreboard, over the top
  row and down to the court — the way across the gym that does not
  cross the hall or the cashier.
- **gala_catwalk** (L_Prologue_Gala, ch. E) — 5 nodes, 1300 cm,
  checkpoints 0/2. The catwalk above the stage, the way to see the
  whole room from above before the speech, ten years later.

**`D.open_route(route_id)`** (`josh_runtime.py`, new): the three
routes the beats name open themselves when their beat starts; the
other thirteen are data the laptop build wires to greybox props, and
a playtester opens them from the console — `D.open_route("hub_alley_climb")`,
then `D.climb()` node by node. Opening a route replaces an open one;
an unknown id is refused plainly and leaves the open route alone.

**Not built, by design:** the intro Lab map (`L_Intro_Lab`) and the
historic maps have no traversal opener in their runtimes — only the
Josh runtime opens `TraversalRun`s. A lab gantry route and historic
routes (e.g. the Syracuse siege wall) are data-modelled the same
way, but they need a small runtime extension in `intro_runtime.py` /
`historic_runtime.py` first. Flagged as a future sprint, not faked
here — no route in this pass names a map its runtime cannot open.

## 6 new puzzles (33 → 39 total)

All in `puzzles.py` (canonical registry + datasets + solver tests),
each with a new "a" variant beat following the deepen pattern
(R03a, T2B.5a, J11.1a, A2B.7b). No existing beat's mechanic changed.

- **H2B.4a The Conspirators' Parts** (link, Florence 1478) — the
  dagger, the letter and the bell from H2B.3, linked to what each
  proves. The conspiracy is real (Pazzi, Duomo, April 26, 1478);
  the Squad joining it late is the game's invention.
- **H5B.4a The Machines** (link, Syracuse 212 BCE) — the claw, the
  mirror and the screw, linked to what each does. The machines are
  real; the link is the puzzle.
- **A3B.4a The Night, In Order** (order, Crowded Night) — the door,
  the gate latch and the siren, placed in the order they happened.
- **T4B.2b The Desk Drawer** (pick, 1960s rail extension) — the
  survey, the permit and the invoice; only the survey proves the
  line was condemned. The permit is the trap (it approves the build).
- **J07.1a The Textbook** (link, ch. 7) — a photo, a textbook and a
  newspaper, each changed overnight, linked to what each proves. A
  warm-up for the chalkboard (J09.2).
- **J18.1a The Outfits** (pick, ch. 18) — a pastel shirt, a leather
  jacket and a suit; only the pastel shirt does not stand out in
  1989 Miami at golden hour.

Puzzle types now: link 18, order 8, pick 13 (39 total, incl. the 7
"a" variants merged from deepen / deepen3 / deepen4).

## Beat-count changes (pins updated everywhere)

Six new beats, so the campaign total moves 522 → **528** (intro 33,
Trial 1 20, Trials 2–7 93, Josh 95, hub quests 104, anchors 34,
historic 132, rescue 11, epilogue 6; 556 in the data with the 28
Rivers interludes), triggers 644 → **650**. The full-campaign walk
moves 152 → **154 beats** (slice 2: 46 → 47 with J07.1a; slice 3:
24 → 25 with J18.1a; middle leg unchanged at 29). Per-module pins
updated in `echo_validate.py`, `deepen4_validate.py`, `audit6.py`,
`Kit/tools/mock_run.py`, `campaign_walk.py`, `vertical_slice_2.py`,
`vertical_slice_3.py`, and the live docs (`Docs/game-systems.md`,
`Docs/qa-playtest.md`, `Docs/GROK-HANDOFF.md`,
`Docs/UNREAL-BUILD-GUIDE.md`, `Docs/vertical-slice-2.md`,
`Docs/vertical-slice-3.md`, `Docs/campaign-walk.md`,
`Docs/historic-h11-h15-plan.md` totals). Dated sprint logs
(deepen-sprint3/4, josh-arc-plan, anchors-plan) keep their
at-the-time counts — they are history, not live claims.

## Validation (Sprint 5)

- `python3 -m echo_kit.puzzles` — validate_puzzles passes (39 puzzles).
- `python3 -m echo_kit.traversal` — validate_traversal passes (16 routes).
- `python3 -m echo_kit.vertical_slice_2` — PASSED (47 beats, 4 puzzles solved).
- `python3 -m echo_kit.vertical_slice_3` — PASSED (25 beats, 2 puzzles solved).
- `python3 -m echo_kit.campaign_walk` — PASSED (154 beats).
- `python3 -m echo_kit.deepen4_validate` — PASSED (anchors 34, H1–H5 52).
- `echo_validate.py` — PASSED (new `_traversal_puzzles_deep3` section).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py` — 0 failures on all targets.
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape).

## Counts after Sprint 5

**528 campaign beats** (556 in the data with the 28 Rivers
interludes), **650 triggers**, 41 quests, 120 subtitled, 108 VO beats
/ 217 lines (all scripted, no recording); **16 traversal routes**,
**39 puzzles** (18 link, 8 order, 13 pick), 36 combat encounters,
7 weapons, 3 difficulty modes, 78 texture keys / 18 models / 10
HDRIs. No new maps, chapters, or assets.

## Still needs the laptop (Sprint 5)

Push all local commits from his laptop (now 34 after this commit);
build the 6 new routes in PIE with climbable-surface tags, mantling /
ledge-grab / balance / slide animations and ledge volumes on the
greybox props, and run TR3-01–TR3-07; build the 6 new puzzle beats
in PIE with their trigger volumes and run PZ3-01–PZ3-06 (all NOT
RUN); the intro-Lab and historic traversal openers are a runtime
extension, not a data change. Everything in "Still needs the laptop"
from §38 still stands.
