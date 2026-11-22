# ECHO — Gameplay deepening 7: combat + weapons + combat fairness (Nov 22, 2026)

Hunter: "Next sprint" — sprint 2 of the
seventh 10, combat. The chapters with the least combat were the five new
historic quests H31–H35 (no combat at all — the field rig had never
been fought on), plus four of the six new hub quests from hub deepening
6 — the undertaker's ledger, the ferry captain's crossing, the
print-shop apprentice's type, and the icehouse keeper's cold.
This pass adds 9 encounters, 1 weapon, weapon balance notes, 18 cover
points, and the combat-fairness layer (one entry per encounter across
all eight modules), all in data, all validator-checked, nothing played
in Unreal.

## What changed

- **New module `Content/Python/echo_kit/combat_deep7.py`** — 9
  encounters, same shape as `combat_deep6.py` (`cover`, `detection`,
  `checkpoint`, `tuned()`, `validate_combat_deep7()`), plus the
  `hard_ammo_floor` field that pass adds. Total encounters across
  the eight modules: **72** (10 systems-deep + 8 combat-deep + 9
  combat-deep-2 + 9 combat-deep-3 + 9 combat-deep-4 + 9
  combat-deep-5 + 9 combat-deep-6 + 9 combat-deep-7).
- **Hub encounters are new in shape, not just in place.** Hub quest
  beats live in `quest_beats.py`, not in the intro / trials / Josh /
  historic beat tables, and a hub quest has no chapter — it has a
  timeline state (`available_in`). So a hub encounter's "chapter"
  field is the state it is available in (S0 / S2 / S3 / S4), and
  the validator checks that state against the quest's own
  `available_in` list, the beat against the quest's own beat chain,
  and the map against `L_Hub_Lakemont`. The hub is one open map
  across all states, so the cover points are per district
  (Downtown / Harbor / the yard by the river), placed next to each
  quest beat's own checkpoint.
- **New cover points in `combat.py`** — 18, ten on the five H31–H35
  maps that had no cover at all (workbench / telephone box,
  lab bench / dynamo, dune / hangar, crate / fuel drum, lander leg /
  rock, all inside their map bounds (-2500..2500, -2000..2000)) and
  eight on the hub (parlour counter / headstone, landing crate /
  pier post, press table / type case, ice block / icehouse door,
  all inside the hub bounds (-3000..3000, -3000..3000)).
- **One new weapon in `weapons.py`** — fireman's axe (melee, 35 dmg,
  150 cm, infinite, unlock J07.3). A tool that doubles as a weapon:
  pulled from the Riverside firehouse door on the flickering street.
  Three swings drop a Normal enemy, four a Hard one — a last resort,
  not a loadout. Registry is now **14 weapons**
  (3 registry firearms + 11 new).
- **Weapon balance notes in `difficulty.py`** — new `WEAPON_BALANCE`
  entry for the fireman's axe, all three modes, plus a
  `weapon_balance_note()` read-back. The axe Hard note states the
  ammo floor does not apply to it (a melee weapon never runs out),
  like the lockpick set's. The encounter balance notes
  (`ENCOUNTER_BALANCE`, firefight / stealth_to_firefight / stealth)
  are unchanged: the ammo floor applies to firefights only, not
  stealth.
- **New module `Content/Python/echo_kit/combat_fairness.py`** — one
  fairness entry per encounter across all eight modules (72): what
  the player can see before the fight starts, how many seconds of
  warning they get, and what the escape route is. The 9 new entries
  are hand-written from each encounter's own fiction; the 63 earlier
  entries were derived from each encounter's own data by a fixed
  per-kind rule (visible cue = first sentence of the encounter's own
  detection note, or its first bark where it has no detection zone;
  warning = per-kind design value — stealth 4.0 s,
  stealth-to-firefight 3.0 s, firefight 3.0 s, spider 8.0 s,
  elevator 6.0 s; escape route = the encounter's own first cover
  point and checkpoint, or the sight line where the oldest module
  has no cover points at all). The generator is kept at
  `/tmp/gen_fairness.py` as the reproducible source. Every warning
  is a DESIGN-TIME value, not a measured one: no encounter has been
  played in Unreal, so no warning has been timed in-engine. The
  validator pins the floor every warning must clear: **2.0 s**,
  the time a player standing in the open at Normal suspicion
  (45 %/s) has before full detection (~2.2 s) — a warning under
  2.0 s would mean the player is seen before they can react, which
  is never fair. Minimum warning in the table is 3.0 s.

## The encounters

| ID | Beat | Kind | Weapon | Note |
|---|---|---|---|---|
| CE7_h31_boston | H31B.4 parts (link) | stealth | — | Agent crosses the workshop; after the parts, not Bell |
| CE7_h32_menlo | H32B.4 filaments (pick) | stealth | — | Agent moves through the lab; after the filament, not Edison |
| CE7_h33_kittyhawk | H33B.4 steps (order) | stealth | — | Agent walks the dunes; after the propeller, not the Wrights |
| CE7_h34_harbour | H34B.4 parts (link) | stealth | — | Agent moves through the hangar; after the logbook, not Earhart |
| CE7_h35_moon | H35B.4 steps (order) | stealth | — | Agent crosses the landing site; after the flight plan, not Armstrong |
| CE7_hub_undertaker | Q_S0_UNDERTAKER.B3 names (hold) | stealth | — | Clerk crosses the square checking names; after the ledger, not the undertaker |
| CE7_hub_captain | Q_S2_CAPTAIN.B3 tiller (hold) | stealth | — | Patrol sweeps the landing with a lamp; after the manifest, not the captain |
| CE7_hub_apprentice | Q_S3_APPRENTICE.B3 press (hold) | stealth | — | Inspector walks the print shop; after the type, not the apprentice |
| CE7_hub_icehouse | Q_S4_ICEHOUSE.B3 block (hold) | stealth_to_firefight | josh_pistol | Pair comes to seize the ice; if seen, firefight (6 rounds, 3 Hard enemies, 4 Hard rounds); avoidable by staying behind the block |

Eight are overlays on non-combat beats: being seen resets the beat,
never a death. The one firefight (the icehouse) is against the Squad
pair that came to seize the ice — the keeper is never the fight's
target and is never in danger on screen, and the fight is avoidable
entirely by staying behind the ice block. The H35 agent crosses the
landing site in a suit; the agent is after the flight plan, never
Armstrong.

## Design calls

- **A hub encounter's chapter is its state.** Hub quests are gated
  by timeline state, not by chapter, so the encounter says S0 / S2 /
  S3 / S4 and the validator checks it against the quest's own
  `available_in`. The beat check reads the quest's own chain, and
  the map is always `L_Hub_Lakemont`. No quest was re-chaptered to
  fit the combat shape — the combat shape bent instead.
- **No firefight on the historic beats.** All five H31–H35 encounters
  are stealth overlays, like deep 5's H21–H25 and deep 6's H26–H30.
  A firefight in the field would put a gun in the room with the
  figure being saved; the pressure is the patrol, the save is the
  next beat's own.
- **The fireman's axe is a tool first.** It was made to open doors,
  not to fight, and the game never asks it to kill a named person.
  Its balance note is the honest one: 35 damage is three swings on
  Normal, four on Hard, so it is one enemy's worth of work and then
  some — the director offers duck / run / hide after that, never a
  death.
- **Fairness covers all 72 encounters, not just the nine new ones.**
  A fairness layer that only covers the newest pass would let an
  older encounter stay unfair silently. The 63 derived entries are
  marked as derived in the module docstring, and the per-kind rule
  that built them is stated there too, so a future pass can re-derive
  them instead of trusting them.

## Bugs caught by the validators, all before commit

- **Four stale weapons pins in `echo_validate.py`:** `_combat_deep3`,
  `_combat_deep4`, `_combat_deep5` and `_combat_deep6` each pinned
  the registry at 13 weapons / 10 new. All four moved to 14 / 11
  with the content, per the audit-11 lesson — the pin follows the
  data, never the other way round. `_combat_deep4`'s total-encounter
  check moved 63 → 72 (now sums all eight modules).
  `_combat_deep6`'s weapon-balance pin moved 2 → 3, and
  `difficulty.py`'s own balance-notes pin moved to the three weapons.
- **QA pin:** `echo_validate.py` pins the distinct QA-case count;
  12 new cases (CD7-01–CD7-09, WP5-01, DF5-01, CF7-01) moved it
  486 → 498. All NOT RUN.
- **Fairness escape-route check:** the first run failed 10 entries —
  the escape routes name cover points by their short names ("the
  workbench", not "Cover_Workbench"), and the check compared the
  full label. The check now matches the short name with spaces
  removed, and the spider encounter's escape now names its hide
  spot instead of hiding behind a generic "hide".

## Validation (all offline, no Unreal)

- `python3 -m echo_kit.combat_deep7` — PASSED (9 encounters, waves
  non-decreasing, checkpoints own-beat, no forbidden beats, no
  stealth-beat overlays, no duplicates with the seven earlier
  modules, Hard ammo floor holds on CE7_hub_icehouse: 4 Hard rounds
  vs 3 Hard enemies).
- `python3 -m echo_kit.combat_fairness` — PASSED (72 fairness
  entries, one per encounter, min warning 3.0 s).
- `python3 -m echo_kit.weapons` — PASSED (14 weapons, tools deal 0,
  melee infinite, unlocks real, ammo scales with difficulty).
- `python3 -m echo_kit.difficulty` — PASSED (3 modes, shared
  multipliers pinned to accessibility, weapon balance notes read
  back).
- `python3 Content/Python/echo_kit/echo_validate.py` — PASSED
  (incl. new `_combat_deep7` section; campaign walk 202 beats
  ending The Witness).
- `python3 Content/Python/echo_kit/intro_validate.py` — OK.
- `Kit/tools/mock_run.py all` — 0 failures.
- `Content/Python/echo_kit/audit6.py` — 0 FIX, 18 notes (unchanged).
- `Content/Python/echo_kit/campaign_walk.py` — PASSED (202 beats,
  ending The Witness).
- QA cases CD7-01–CD7-09, WP5-01, DF5-01, CF7-01 added, all
  NOT RUN — **498 distinct QA cases, all NOT RUN**.

## Counts after this tranche

1020 campaign beats (1072 in the data with the 52 Rivers interludes),
1220 triggers, 92 quests (57 hub + 35 historic), 241 dialogue beats /
486 options, 275 subtitled, 246 VO beats / 493 lines, 143 Josh beats,
21 ending lenses, 82 conversations, 74 puzzles, 98 patrols,
**72 combat encounters, 14 weapons**, 23 cinematics, 13 set pieces,
13 camera rails, 4 state machines, 108 texture keys / 33 models /
15 HDRIs, `Imported/` ~424 MB, 34 audio files / 73 SFX / 41 music
cues, save v6, **498 QA cases all NOT RUN**. No new beats, quests,
maps, chapters, ripples, or gameplay — combat pressure on nine
existing beats, one new weapon, and a fairness layer over all 72
encounters.

## NOT decided here

T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name,
save-Ava/Isabella branching untouched. No 1939 Germany content. No
Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git
auth on this VM). No bundle built or uploaded — that needs Hunter's go.

## Still needs the laptop

Push all 77 local commits from his laptop (the Nov 22 487 MB bundle
covers only through 831bb2b — a fresh bundle is due after the seventh
batch, on Hunter's go); play the QA cases in PIE (all NOT RUN,
including the 12 new ones); import the 108 sourced assets and create
the 108 Material Instances; run the 12 Blender scripts and import the
FBX props; MetaHumans, Echo car mesh, weapon meshes (including the
fireman's axe), NPC Blueprints, UMG save-slot screens, VO recording.
The fairness warnings are design-time values — the CD7 and CF7 cases
are the in-engine check that they hold.
