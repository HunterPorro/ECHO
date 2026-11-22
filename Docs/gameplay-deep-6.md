# ECHO — Gameplay deepening 6: combat + weapons + difficulty (Nov 22, 2026)

Hunter: "do the other sprints then do it right after" — sprint 4 of the
fourth 10, combat. The chapters with the least combat were the five new
historic quests H26–H30 (no combat at all — the field rig had never
been fought on), Trial 2 (the rooftop chase and the second can already
have encounters, the clue-linking beat did not), plus ch. 11 (the sewer
plan), ch. 14 (the manhole peek) and ch. 18 (the Miami outfit pick).
This pass adds 9 encounters, 2 weapons, weapon balance notes, and 10
cover points, all in data, all validator-checked, nothing played
in Unreal.

## What changed

- **New module `Content/Python/echo_kit/combat_deep6.py`** — 9
  encounters, same shape as `combat_deep5.py` (`cover`, `detection`,
  `checkpoint`, `tuned()`, `validate_combat_deep6()`), plus the
  `hard_ammo_floor` field that pass added. Total encounters across
  the seven modules: **63** (10 systems-deep + 8 combat-deep + 9
  combat-deep-2 + 9 combat-deep-3 + 9 combat-deep-4 + 9
  combat-deep-5 + 9 combat-deep-6).
- **New cover points in `combat.py`** — 10, two per map, on the
  five H26–H30 maps that had no cover at all: Alexandria (scroll
  shelf, column), Croton (sand table, colonnade), London 1928 (lab
  bench, cabinet), Pittsburgh (trial bench, vial rack) and London
  1953 (darkroom tray, shelf), all inside their map bounds
  (-2500..2500, -2000..2000). The Trial 2 / Josh maps already had
  cover from earlier passes and needed none.
- **Two new weapons in `weapons.py`** — FAR shotgun (firearm, 55 dmg,
  600 cm, 4 shells, unlock J14.1) and lockpick set (tool, 0 dmg,
  800 cm, infinite, unlock J11.1). Tools cannot kill; damage never
  scales with difficulty. Registry is now **13 weapons**
  (3 registry firearms + 10 new).
- **Weapon balance notes in `difficulty.py`** — new `WEAPON_BALANCE`
  table with Story / Normal / Hard notes for the two new weapons,
  plus a `weapon_balance_note()` accessor that raises on an unknown
  weapon or mode. The shotgun Hard note states the ammo floor in its
  own terms: 3 Hard shells against 125 HP enemies is one enemy's
  worth (3 hits at 55 dmg), so the floor binds and the director
  offers duck / run / hide after that, never a death. The lockpick
  note states the ammo floor does not apply to it on any mode — it
  is a tool, not a weapon. The encounter balance notes
  (`ENCOUNTER_BALANCE`, firefight / stealth_to_firefight / stealth)
  are unchanged: the ammo floor applies to firefights only, not
  stealth.

## The encounters

| ID | Beat | Kind | Weapon | Note |
|---|---|---|---|---|
| CE6_h26_alexandria | H26B.4 axioms (link) | stealth | — | Agent crosses the library; after the manuscript, not Euclid |
| CE6_h27_croton | H27B.4 numbers (link) | stealth | — | Agent walks the school; after the figures, not Pythagoras |
| CE6_h28_london | H28B.4 plate (pick) | stealth | — | Agent moves through the lab; after the plate, not Fleming |
| CE6_h29_pittsburgh | H29B.4 order (grow/kill/test) | stealth | — | Agent moves through the hall; after the vials, never the children |
| CE6_h30_darkroom | H30B.4 photograph (pick) | stealth | — | Agent moves through the darkroom; after the photograph, not Franklin |
| CE6_t2_alley | T2B.5 clues (link) | stealth_to_firefight | rivers_pistol | Watcher patrols the alley; if seen, firefight (6 rounds, 3 Hard enemies, 4 Hard rounds) |
| CE6_ch11_plan | J11.1 sewer steps (place) | stealth | — | Squad patrol sweeps the junction while Josh orders the steps |
| CE6_ch14_manhole | J14.4 manhole peek (hold 3 s) | stealth | — | Campus patrol passes above while Josh holds the peek |
| CE6_ch18_outfit | J18.1a outfit (pick) | stealth | — | Cashier watches the rack; Miami has no war, no patrols — one shopkeeper's attention |

Eight are overlays on non-combat beats: being seen resets the beat,
never a death. The one firefight (T2B.5) is against the landlord's
watcher, never the arsonist himself — the T2B.6 choice (the child or
the can) is untouched, and no child is in danger on screen. The
H29 agent goes after the vials; the trial children are participants
only, never a target, never in danger on screen. J14.4 is the beat
the squad pistol unlocks on, but the encounter never fires it.

## Design calls

- **Trial 2's chapter is 6b, not T2.** Trials 2/3 live in chapters
  6b/6c; only T4–T7 use T-chapters. The first validator run caught
  this (the encounter said T2, the beat is 6b) — fixed in the module,
  not by moving the pin.
- **No firefight on the historic beats.** All five H26–H30 encounters
  are stealth overlays, like deep 5's H21–H25. A firefight in the
  field would put a gun in the room with the figure being saved;
  the pressure is the patrol, the save is the next beat's own.
- **The shotgun is deliberately the binding case for the ammo floor.**
  4 shells (3 on Hard) at 55 dmg is one Hard enemy's worth. It is
  the first weapon where the floor is not comfortable — that is the
  point of the weapon balance note, and the director's duck / run /
  hide offer is the escape hatch, per the Firefight rule in
  `combat.py`.
- **The lockpick set makes locked doors a hold, not a dead end.**
  It opens the sewer grates and service doors the traversal routes
  already use. It is a tool with no combat effect, so no encounter
  is gated on it.

## Bugs caught by the validators, all before commit

- **T2 chapter (see above):** the encounter said chapter T2; the
  beat T2B.5 is chapter 6b. Fixed in `combat_deep6.py`.
- **Three stale weapons pins in `echo_validate.py`:** `_combat_deep3`,
  `_combat_deep4` and `_combat_deep5` each pinned the registry at
  11 weapons / 8 new. All three moved to 13 / 10 with the content,
  per the audit-11 lesson — the pin follows the data, never the
  other way round. `_combat_deep4`'s total-encounter check moved
  54 → 63 (now sums all seven modules).
- **QA pin:** `echo_validate.py` pins the distinct QA-case count;
  13 new cases (CD6-01–CD6-09, WP4-01–WP4-02, DF4-01–DF4-02) moved
  it 403 → 416. All NOT RUN.

## Validation (all offline, no Unreal)

- `python3 -m echo_kit.combat_deep6` — PASSED (9 encounters, waves
  non-decreasing, checkpoints own-beat, no forbidden beats, no
  stealth-beat overlays, no duplicates with the six earlier modules,
  Hard ammo floor holds on CE6_t2_alley: 4 Hard rounds vs 3 Hard
  enemies).
- `python3 -m echo_kit.weapons` — PASSED (13 weapons, tools deal 0,
  melee infinite, unlocks real, ammo scales with difficulty).
- `python3 -m echo_kit.difficulty` — PASSED (3 modes, shared
  multipliers pinned to accessibility, weapon balance notes read
  back).
- `python3 Content/Python/echo_kit/echo_validate.py` — PASSED
  (incl. new `_combat_deep6` section; campaign walk 190 beats
  ending The Witness).
- `python3 Content/Python/echo_kit/intro_validate.py` — OK.
- `Kit/tools/mock_run.py all / historic / ripple` — 0 failures
  (historic still 1817 actors).
- `Content/Python/echo_kit/audit6.py` — 0 FIX, 18 notes (unchanged).
- `Content/Python/echo_kit/campaign_walk.py` — PASSED (190 beats,
  ending The Witness).
- QA cases CD6-01–CD6-09, WP4-01–WP4-02, DF4-01–DF4-02 added, all
  NOT RUN — **416 distinct QA cases, all NOT RUN**.

## Counts after this tranche

864 campaign beats (916 in the data with the 52 Rivers interludes),
1038 triggers, 75 quests, 228 subtitled, 207 VO beats / 415 lines,
63 puzzles, 16 traversal routes, **63 combat encounters, 13 weapons**,
3 difficulty modes, 96 texture keys / 27 models / 13 HDRIs,
`Imported/` ~383 MB. No new beats, maps, chapters, ripples, or
gameplay — combat pressure on nine existing beats only.

## NOT decided here

T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name,
save-Ava/Isabella branching untouched. No 1939 Germany content. No
VO recorded. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM).

## Still needs the laptop

Push all local commits from his laptop (now 63 after this commit —
the Nov 21 bundle covers only through 80ef2d3, and its part links
expire Nov 23, 07:26 UTC; a fresh bundle is due after the fourth
batch, per Hunter Nov 22); build the weapon Blueprints for the FAR
shotgun and the lockpick set (the lockpick needs a 3 s hold
interaction on locked grates/doors), run CD6-01–CD6-09, WP4-01–WP4-02
and DF4-01–DF4-02 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot. Everything
in "Still needs the laptop" from §67 still stands.
