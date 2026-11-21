# Historic quests H16–H20 — Kepler, Anning, Darwin, Newton, Tubman (Nov 21, 2026)

Hunter's Nov 20 voice call approved expanding the historic quests past
H1–H10 ("time travel to different eras, save the historic figure the
Death Squad is trying to kill, side quests with ripples"). This sprint
adds five more, same shape as H1–H15: field rig ch. 13b, Josh, 8 beats
each, one real save choice (intervene `squad_knows_josh` vs distract
`squad_blind`), micro-ripple on the `.8` Return beat, never a macro
state move, never a fixed point, no child target, no 1939 Germany.

## The five quests

| Quest | Figure | Date / place | What the Squad wants | Puzzle (.4) | Hold (.7) |
|---|---|---|---|---|---|
| H16 | Johannes Kepler | 1609, Prague | the Astronomia Nova manuscript burned before the laws are printed | link: observations → what they prove | Hold the Ellipse |
| H17 | Mary Anning | 1823, Lyme Regis | the first complete plesiosaur smashed on the shore | pick: the plesiosaur | Hold the Fossil |
| H18 | Charles Darwin | 1859, Down House | the Origin manuscript destroyed before it is published | order: observe, select, publish | Hold the Manuscript |
| H19 | Isaac Newton | 1687, Cambridge | the Principia manuscript burned before Halley can print it | link: observations → what they prove | Hold the Proof |
| H20 | Harriet Tubman | 1863, Combahee River | the landing scouted out, so the boats never come in | pick: the safe landing | Hold the Lantern |

Dates / facts checked Nov 21, 2026 (web search, before use):
Kepler's Astronomia Nova was published in 1609 with the first two
laws of planetary motion (Mars moves in an ellipse; equal areas in
equal times), from Tycho Brahe's observations — Brahe died in 1601
and Kepler succeeded him as Imperial Mathematician; the third law
(period-distance) came in Harmonices Mundi, 1619. Mary Anning found
the first complete plesiosaur skeleton in December 1823 at Lyme
Regis, aged 24; she was 12 at the 1811 ichthyosaur find (her brother
Joseph found the skull, she dug the rest out in 1812) — the quest is
set in 1823 so no child is ever the target. Darwin's On the Origin
of Species was published 24 November 1859, first printing 1,250
copies, sold out on the day; he had lived at Down House since 1842.
Newton's Principia was first published in 1687 (laws of motion and
universal gravitation, proving Kepler's laws); Edmond Halley
persuaded him to publish and paid for the printing. Harriet Tubman
escaped slavery in 1849, ran the Underground Railroad (about 70
people freed, about 13 trips), and as a Union scout/spy guided the
Combahee River Raid in June 1863, which freed over 750 enslaved
people.

What is invented here is the Squad's involvement and Josh's presence —
flagged as invented, never presented as history, same as H1–H15.

H20 is written deliberately: Josh stops the Squad's agent only. The
raid is Tubman's — she scouted the river herself, and the boats came
in on her lantern. The quest text says so in the objective, the
dialogue, and the field note (historic_note_20).

## What was built

- `historic_beats.py`: MAP_H16–H20, bounds, chapters, return-to 13b,
  figures, marks, 40 beats, 50 triggers, 5 checklists, 5 dialogue
  entries, 5 beat effects (micro-ripples), 5 quest registry entries
  (Q_HIST_PRAGUE / LYME / DOWNE / CAMBRIDGE1687 / COMBAHEE), 10 patrols.
- `historic_levels.py`: 5 greybox maps (L_Historic_Prague1609,
  L_Historic_Lyme1823, L_Historic_Downe1859,
  L_Historic_Cambridge1687, L_Historic_Combahee1863) — 3 districts,
  4 props, 3 NPCs, 3 lights each; `build_all()` extended. Two prop
  fixes during validation: PigeonCote moved into Garden bounds and
  SandwalkBench re-districted to Garden (no "Sandwalk" district exists).
- `historic_runtime.py`: CHAPTER_ORDER, HISTORIC_MAPS, AMBIENT_PATROLS
  (figure + SquadAgent only — the third NPC has no patrol spec, by
  design).
- `lighting.py`: 5 new directional labels (PragueSun, LymeMoon,
  DowneSun, CambridgeSun1687, CombaheeMoon) so the new suns/moons
  count as directional, not point, in the mock.
- `time_travel.py`: 5 anchors + 5 micro-ripples
  (save_kepler / save_anning / save_darwin / save_newton /
  save_tubman); the anchor-map allowlist in `validate_time_travel`
  extended.
- `game_state.py`: handoffs for H16–H20 (chapter stays 13b, timeline
  does not move).
- `dialogue.py`: CHOICE_EFFECTS for the five `.5` beats.
- `puzzles.py`: KEPLER_OBSERVATIONS + KEPLER_PROOFS (link),
  ANNING_FOSSILS (pick), DARWIN_STEPS (order), NEWTON_OBSERVATIONS +
  NEWTON_PROOFS (link), TUBMAN_LANDINGS (pick); 5 new PUZZLES entries.
- `collectibles.py`: 5 historic Echoes + 5 field notes
  (HISTORIC_ECHOES / HISTORIC_NOTES 15 → 20).
- `epilogue.py`: 5 save flags (HISTORIC_SAVE_FLAGS 15 → 20), names,
  library lines — the seeded walk now earns 20 library lines.
- `graphics_detail3.py`: 5 lighting rigs + 5 establishing shots
  (LIGHTING_RIGS_3 16 → 21, ESTABLISHING_SHOTS 15 → 20).
- `ambient.py`: 8 new hub encounters (26 → 34) reacting to the new
  saves — Astronomer, Fossil Hunter, Naturalist, Optician,
  Riverwoman, Second Pressman, Museum Guard, Schoolboy.
- `vo_script.py`: 5 new scripted beats, 2 lines each (H16B.5–H20B.5).
- `performance.py`: 5 new MAP_BUDGET rows (59 actors each),
  STAGE_ACTORS historic 932 → 1227, STAGE_BUDGETS historic 1000 → 1300.
- Validators re-pinned: `echo_validate.py` (_historic 132 → 172 beats,
  quests 47 → 52, puzzles 42 → 47, ambient 26 → 34, VO 134/269 →
  139/279, subtitled 146 → 151, historic stage 932/1000 → 1227/1300,
  MAP_BUDGET rows 39 → 44, plus H16–H20 puzzle solves, save-choice,
  anchors, micro-ripples and handoff checks), `mock_run.py`
  (_historic_checks 132 → 172 beats, PlayerStarts 15 → 20),
  `audit6.py` (MEASURED_MOCK historic 932 → 1227, _HIST_MAP, counts
  594 → 634, doc-count claims), `vertical_slice_3.py` (seeded walk
  15 → 20), `editor_tools.py` (VO covers 134 → 139).
- Docs re-pinned: `Docs/game-systems.md`, `Docs/qa-playtest.md`
  (HS-08 added), `Docs/audio-menus-accessibility.md`,
  `Docs/vo-script.md`, `Docs/epilogue-plan.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/GROK-HANDOFF.md`.

## Validator results

- `echo_validate.py` — PASSED (all sections, incl. historic, campaign
  walk 166 beats ending The Witness, slices 1/2/3).
- `intro_validate.py` — OK (33 beats, 39 triggers, 52 quests, 10 states).
- `Kit/tools/mock_run.py` (all + ripple) — 0 failures; `mock_run.py
  historic` — 0 failures: 1227 actors, 172 beats, 212 triggers,
  20 PlayerStarts, 20 DirectionalLights, 40 point lights.
- `audit6.py` — exit 0, 0 FIX findings (18 NOTE findings, same as before).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** 634 campaign beats (670 in the data
with the 36 Rivers interludes), 772 triggers, 52 quests (32 hub +
20 historic), 134 dialogue beats, 151 subtitled, 139 VO beats / 279
lines, 47 puzzles, 16 traversal routes, 36 combat encounters,
7 weapons, 3 difficulty modes, 78 texture keys / 18 models / 10
HDRIs. Journal now shows 51 Echoes / 10 Ledger / 40 journals /
48 conversations. Historic stage mock is 1227 actors (budget 1300).
**236 distinct QA cases, all NOT RUN** — no PASS / FAIL result has
ever been recorded. Top 10 in-engine risks are in
`Docs/qa-audit-10.md` §7.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 40 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); import the
78 assets, create the 78 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §43 still stands.
