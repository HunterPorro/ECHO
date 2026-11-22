# ECHO — Gameplay deepening 5: combat + weapons + difficulty (Nov 22, 2026)

Hunter: "do the other sprints then do it right after" — sprint 4 of the
third 10, combat. The chapters with the least combat were the five new
historic quests H21–H25 (no combat at all — the field rig had never
been fought on), Trial 5 (the courthouse) and Trial 6 (the family
home), plus ch. 13b (the rig theft) and ch. 18 (the Miami shoplift).
This pass adds 9 encounters, 2 weapons, a stealth balance kind, and
14 cover points, all in data, all validator-checked, nothing played
in Unreal.

## What changed

- **New module `Content/Python/echo_kit/combat_deep5.py`** — 9
  encounters, same shape as `combat_deep4.py` (`cover`, `detection`,
  `checkpoint`, `tuned()`, `validate_combat_deep5()`), plus the
  `hard_ammo_floor` field that pass added. Total encounters across
  the six modules: **54** (10 systems-deep + 8 combat-deep + 9
  combat-deep-2 + 9 combat-deep-3 + 9 combat-deep-4 + 9
  combat-deep-5).
- **New cover points in `combat.py`** — 14, two per map, on the
  seven maps that had no cover at all: Frombork (study desk, tower
  parapet), Brno (garden wall, potting bench), Paris (lab bench,
  cabinet), Gombe (fallen log, thicket), Silver Spring (study desk,
  bookshelf), Trial 5 courthouse (archive shelf, court bench) and
  Trial 6 family home (moving van, porch rail), all inside their
  map bounds. The brief said 6 — 14 is what the seven newly-fought
  maps actually needed, one pair each; see Design calls.
- **Two new weapons in `weapons.py`** — squad knife (melee, 25 dmg,
  150 cm, infinite, unlock J13B.1) and binoculars (tool, 0 dmg,
  3000 cm, infinite, unlock J18.2). Tools cannot kill; melee is
  arm's reach and never runs out. Registry is now **11 weapons**
  (3 registry firearms + 8 new).
- **Stealth balance kind in `difficulty.py`** — `ENCOUNTER_BALANCE`
  gains a third kind, `stealth`, with Story / Normal / Hard notes.
  The Hard note states the ammo floor does NOT apply there: a
  stealth encounter has no firefight, so there is nothing to cover,
  and being seen still only resets the beat. The validator pins
  three kinds now, and `balance_note("spider", ...)` still raises.

## The encounters (one line each)

| Encounter | Beat | Ch. | Kind | Weapon | Why this beat |
|---|---|---|---|---|---|
| CE5_h21_frombork | H21B.4 | H21 | stealth | — | Overlay on the sky-observations link puzzle — the agent crosses the study |
| CE5_h22_brno | H22B.4 | H22 | stealth | — | Overlay on the cross/count/ratio order puzzle — the agent walks the garden |
| CE5_h23_paris | H23B.4 | H23 | stealth | — | Overlay on the vial pick puzzle — the agent moves through the lab |
| CE5_h24_gombe | H24B.4 | H24 | stealth | — | Overlay on the chimps link puzzle — the agent pushes through the clearing |
| CE5_h25_silver | H25B.4 | H25 | stealth | — | Overlay on the count/trace/write order puzzle — the agent moves through the study |
| CE5_t5_ruling | T5B.3 | T5 | stealth_to_firefight | rivers_pistol | The clerk patrols the archive while Rivers swaps the ruling; seen, it is a firefight |
| CE5_t6_letter | T6B.3 | T6 | stealth | — | Overlay on the 3 s letter-swap hold — the postman lingers on the street |
| CE5_ch13b_rig | J13B.1 | 13b | stealth | — | Scavengers sweep the yard while Josh steals the rig back |
| CE5_ch18_shoplift | J18.2 | 18 | stealth | — | The cashier's attention is the patrol while Charlie distracts her |

## Design calls in this pass

- **The historic .6 beats are not overlaid, on purpose.** H21B.6–
  H25B.6 ("Do not be seen. Watch where the agent goes.") are already
  stealth beats — an encounter overlay on one would double the same
  mechanic. The .4 puzzle beats are the overlay targets instead: the
  puzzle is the beat's own, the patrol is the pressure on top of it.
  `STEALTH_BEATS` in `combat_deep5.py` guards this, and the validator
  refuses any encounter on one.
- **H23: the boy is never a target.** Joseph Meister is 9 and is
  never in danger on screen — the agent is after the vial, not the
  boy. The encounter note says so, and QA CD5-03 checks it.
- **T5B.3a is untouched.** The second copy of the ruling, in the
  judge's chambers, is its own beat — this pass only covers the first
  swap (T5B.3). The firefight is Rivers' pistol, 6 rounds, Hard
  waves total 3 enemies against 4 Hard rounds.
- **J18.2 has no patrols, by design.** Miami 1989 has no war and no
  patrols — the "guard" is one shopkeeper's attention while Charlie
  distracts her. The encounter is played that way, not as a squad
  sweep.
- **Historic chapters are not in CHAPTER_MAP, by design.** H21–H25
  are field-rig chapters, like the anchors and the Rivers interludes
  (`audit6.NON_CHAPTER_MAP_CHAPTERS` already lists H21–H25). The
  validator allows a chapter that is in CHAPTER_MAP or in the
  historic registry, and the beat's own chapter must still match.
  This is the first combat module that indexes the historic beat
  table at all.
- **Cover count: 14, not 6.** The brief said 6 new cover points, but
  it also prioritised the five historic maps plus Trial 5 and Trial 6
  — seven maps with no cover at all. One point per map would have
  left every encounter with a single hiding spot; two per map is the
  smallest pair that gives the director a real choice. The deviation
  is on the record here, not hidden in the counts.
- **No duplicates across modules.** All 44 beats covered by the five
  earlier modules are in `TAKEN_BEATS`, cross-checked against those
  modules by the validator, so it cannot drift silently.
- **Overlays, labelled as overlays.** Eight of the nine encounters
  are patrols the player must not attract while the beat runs. Being
  seen resets the beat, never a death. This keeps each beat's own
  mechanic intact — the encounter is pressure on top of it, not a
  rewrite.
- **The ch. 18 encounter never stages a theft as violence.** The
  shoplift is a social-stealth read, not a fight — there is no
  firefight in 1989 Miami, and no weapon is drawn there.

## Validation

- `python3 -m echo_kit.combat_deep5` — PASSED (9 encounters, Hard
  ammo floor holds for the one firefight: 4 Hard rounds vs 3 Hard
  enemies).
- `python3 -m echo_kit.weapons` — PASSED (11 weapons, tools deal 0,
  melee infinite, unlocks real, ammo scales with difficulty).
- `python3 -m echo_kit.difficulty` — PASSED (3 modes, 3 balance
  kinds, stealth Hard note states the floor does not apply).
- `echo_validate.py` — PASSED (new `_combat_deep5` section; total
  encounters 45 → 54, weapons 9 → 11, new weapons 6 → 8, balance
  kinds 2 → 3, QA pin 324 → 337).
- `intro_validate.py` — PASSED. `Kit/tools/mock_run.py` — 0 failures
  on all targets. `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes
  (same shape; audit6 only checks systems-deep encounters, and
  `NON_CHAPTER_MAP_CHAPTERS` already lists H21–H25). `campaign_walk.py`
  — PASSED (178 beats, ending The Witness). `deepen_validate` /
  `deepen3_validate` / `deepen4_validate` — all PASSED. `py_compile`
  clean on every touched module.
- QA cases CD5-01–CD5-09, WP3-01–WP3-02, DF3-01–DF3-02 added, all
  NOT RUN — **337 distinct QA cases, all NOT RUN**.

## Counts after this tranche

758 campaign beats (802 in the data with the 44 Rivers interludes),
924 triggers, 64 quests, 188 subtitled, 176 VO beats / 353 lines,
55 puzzles, 16 traversal routes, **54 combat encounters, 11 weapons**,
3 difficulty modes, 90 texture keys / 24 models / 12 HDRIs,
`Imported/` ~355 MB. No new beats, maps, chapters, ripples, or
gameplay — the encounters are overlays on existing beats.

## NOT decided here

T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name,
save-Ava/Isabella branching untouched. No 1939 Germany content. No VO
recorded.

## Still needs the laptop

Push all local commits from his laptop (now 53 after this commit —
the Nov 21 bundle covers only through 80ef2d3, and its part links
expire Nov 23, 07:26 UTC; a fresh bundle is due after the third
batch, per Hunter Nov 22); play CD5-01–CD5-09, WP3-01–WP3-02 and
DF3-01–DF3-02 in PIE (all NOT RUN); weapon Blueprints + firing
animations + NPC perception AI for the new encounters. Everything in
"Still needs the laptop" from §57 still stands.
