# Historic quests H21–H25 — Copernicus, Mendel, Pasteur, Goodall, Carson (Nov 22, 2026)

Sprint 1 of the third batch of 10. Same shape as H1–H20: field rig
ch. 13b, Josh, 8 beats each, one real save choice (intervene
`squad_knows_josh` vs distract `squad_blind`), micro-ripple on the
`.8` Return beat, never a macro state move, never a fixed point,
no child target, no 1939 Germany.

## The five quests

| Quest | Figure | Date / place | What the Squad wants | Puzzle (.4) | Hold (.7) |
|---|---|---|---|---|---|
| H21 | Nicolaus Copernicus | 1543, Frombork | the De revolutionibus manuscript burned before the Sun-centred book is printed | link: observations → what they prove | Hold the Manuscript |
| H22 | Gregor Mendel | 1865, Brno | the pea records destroyed before the 3:1 ratio is read | order: cross, count, work out the ratio | Hold the Notebook |
| H23 | Louis Pasteur | 1885, Paris | the rabies vaccine destroyed before the first inoculation | pick: the attenuated vial | Hold the Vial |
| H24 | Jane Goodall | 1960, Gombe | the field notes burned before the tool-use observation is written down | link: what the chimps do → what it proves | Hold the Grass Blade |
| H25 | Rachel Carson | 1962, Silver Spring | the Silent Spring manuscript seized before the book is published | order: count, trace, write | Hold the Manuscript |

Dates / facts checked Nov 21–22, 2026 (web search, before use):
Copernicus's De revolutionibus orbium coelestium was published in
1543, the year he died, putting the Sun at the centre — the Earth
moves, turns, and leans (retrograde Mars, sunrise/sunset, the
seasons). Mendel read his pea paper to the Natural History Society
of Brno in 1865 (published 1866); crossing tall and short peas
gives a 3:1 ratio of dominant to recessive traits in the second
generation. Pasteur gave the first rabies inoculation on July 6,
1885, to 9-year-old Joseph Meister, using a cord dried fourteen
days — Meister is never a target, never in danger on screen, and
the Squad's agent only ever goes after the vial. Goodall arrived at
Gombe in July 1960 and on November 4, 1960 watched David Greybeard
fish for termites with a blade of grass — the first recorded
tool-making by a wild chimpanzee. Carson's Silent Spring was
published September 27, 1962, from her Silver Spring study,
counting dead birds and tracing the poison from sprayer to food
chain.

## What was built

- `historic_beats.py`: MAP_H21–H25, bounds, chapters, return-to 13b,
  figures, marks, 40 beats, 50 triggers, 5 checklists, 5 dialogue
  entries, 5 beat effects (micro-ripples), 5 quest registry entries
  (Q_HIST_FROMBORK / BRNO / PARIS1885 / GOMBE / SILVERSPRING),
  10 patrols.
- `historic_levels.py`: 5 greybox maps (L_Historic_Frombork1543,
  L_Historic_Brno1865, L_Historic_Paris1885,
  L_Historic_Gombe1960, L_Historic_SilverSpring1962) — 3 districts,
  4 props, 3 NPCs, 3 lights each; `build_all()` extended.
- `historic_runtime.py`: CHAPTER_ORDER, HISTORIC_MAPS, AMBIENT_PATROLS
  (figure + SquadAgent only — the third NPC has no patrol spec, by
  design).
- `lighting.py`: 5 new directional labels (FromborkSun, BrnoSun,
  ParisSun, GombeSun, SilverSpringSun) so the new suns count as
  directional, not point, in the mock.
- `time_travel.py`: 5 anchors + 5 micro-ripples
  (save_copernicus / save_mendel / save_pasteur / save_goodall /
  save_carson); the anchor-map allowlist in `validate_time_travel`
  extended with the five new maps.
- `game_state.py`: handoffs for H21–H25 (chapter stays 13b, timeline
  does not move).
- `dialogue.py`: CHOICE_EFFECTS for the five `.5` beats.
- `puzzles.py`: COPERNICUS_OBSERVATIONS + COPERNICUS_PROOFS (link),
  MENDEL_STEPS (order), PASTEUR_VIALS (pick), GOODALL_OBSERVATIONS +
  GOODALL_PROOFS (link), CARSON_STEPS (order); 5 new PUZZLES entries.
- `collectibles.py`: 5 historic Echoes + 5 field notes
  (HISTORIC_ECHOES / HISTORIC_NOTES 20 → 25).
- `epilogue.py`: 5 save flags (HISTORIC_SAVE_FLAGS 20 → 25), names,
  library lines — the seeded walk now earns 25 library lines.
- `graphics_detail3.py`: 5 lighting rigs + 5 establishing shots
  (LIGHTING_RIGS_3 21 → 26, ESTABLISHING_SHOTS 20 → 25).
- `ambient.py`: 8 new hub encounters (42 → 50) reacting to the new
  saves — Stargazer, Seed Keeper, Garden Monk, Lab Assistant,
  Field Researcher, Birdwatcher, Bookbinder, Chemist.
- `vo_script.py`: 5 new scripted beats, 2 lines each (H21B.5–H25B.5).
- `performance.py`: 5 new MAP_BUDGET rows (59 actors each),
  STAGE_ACTORS historic 1227 → 1522, STAGE_BUDGETS historic stays 1600.
- Validators re-pinned: `echo_validate.py` (_historic 172 → 212 beats,
  quests 59 → 64, puzzles 50 → 55, ambient 42 → 50, VO 171/343 →
  176/353, subtitled 183 → 188, historic stage 1227/1600 → 1522/1600,
  MAP_BUDGET rows 44 → 49, QA cases 309 → 310, plus H21–H25 puzzle
  solves, save-choice, anchors, micro-ripples and handoff checks),
  `mock_run.py` (_historic_checks 172 → 212 beats, PlayerStarts
  20 → 25), `audit6.py` (MEASURED_MOCK historic 1227 → 1522,
  _HIST_MAP, counts 718 → 758, doc-count claims),
  `vertical_slice_3.py` (seeded walk 20 → 25), `editor_tools.py`
  (VO covers 171 → 176).
- Docs re-pinned: `Docs/game-systems.md`, `Docs/qa-playtest.md`
  (HS-09 added), `Docs/audio-menus-accessibility.md`,
  `Docs/vo-script.md`, `Docs/epilogue-plan.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/GROK-HANDOFF.md`.

## Bugs found and fixed during this build (all before commit)

- The build script's `ins` helper was not idempotent: the anchor
  survives insertion, so re-running the script duplicated blocks
  (epilogue names landed 5 times, beats/triggers/VO the same).
  Recovered by resetting the tree to `f0c438e` and re-running a
  fixed script once; the helper now checks text presence first.
  The fixed script is `/tmp/build_final.py` (reproducible from a
  clean tree).
- `epilogue.py` HISTORIC_SAVE_NAMES: the insertion landed after the
  dict's closing `}` (the anchor included the brace). Fixed to
  insert before the brace.
- `historic_levels.py` PROPS: the insertion anchor was only the
  first line of the H20 block, splitting it in two. Fixed to anchor
  on the full H20 block.
- `Q_HIST_PARIS` collided with H9's quest id (Marie Curie, Paris
  1898). The new quest is `Q_HIST_PARIS1885`.
- H23's hold trigger `TRG_H23_Vial` collided with its puzzle
  trigger of the same name — a dict dedupe swallowed one of them.
  Renamed the hold trigger `TRG_H23_Hold`. The dedupe had hidden
  one TriggerBox, so the live historic mock moved 1521 → 1522
  after the rename; the pin follows the live count (audit 11 guard).
- H24/H25 prop districts were swapped against their coordinates:
  the first two props sit in the first district (room), the third
  in the second (garden), the fourth in the third (street).
  Re-districted (TermiteMound/GrassBlade → Forest, CampTable →
  Clearing, BirdFeeder → Study).
- `echo_validate._quests`' `_hist_ch` map and `audit6._HIST_MAP`
  both needed the five new quest ids, and `time_travel`'s
  anchor-map allowlist needed the five new maps — all three were
  missed on the first pass and caught by the validators.

## Validator results

- `echo_validate.py` — PASSED (all sections, incl. historic, campaign
  walk 178 beats ending The Witness, slices 1/2/3).
- `intro_validate.py` — OK (33 beats, 39 triggers, 64 quests, 10 states).
- `Kit/tools/mock_run.py` (all + ripple) — 0 failures; `mock_run.py
  historic` — 0 failures: 1522 actors (636 StaticMesh, 312
  TargetPoint, 262 TriggerBox, 212 Note, 50 PointLight, 25
  PlayerStart, 25 DirectionalLight), 212 beats, 262 triggers,
  25 maps.
- `audit6.py` — exit 0, 0 FIX findings (18 NOTE findings, same as before).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** 758 campaign beats (802 in the data
with the 44 Rivers interludes), 924 triggers, 64 quests (39 hub +
25 historic), 171 dialogue beats / 346 options, 188 subtitled, 176
VO beats / 353 lines, 55 puzzles, 16 traversal routes, 45 combat
encounters, 9 weapons, 3 difficulty modes, 84 texture keys / 21
models / 11 HDRIs. Journal now shows 60 Echoes / 10 Ledger / 49
journals / 58 conversations. Historic stage mock is 1522 actors
(budget 1600). **310 distinct QA cases, all NOT RUN** — no PASS /
FAIL result has ever been recorded. Top 10 in-engine risks are in
`Docs/qa-audit-11.md` §7 (a fresh audit is due after the third batch).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 50 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh
bundle is due after the third batch, per Hunter Nov 22); import the
84 assets, create the 84 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §54 still stands.
