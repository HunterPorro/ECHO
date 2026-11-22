# Historic quests H26–H30 — Euclid, Pythagoras, Fleming, Salk, Franklin (Nov 22, 2026)

Sprint 1 of the fourth batch of 10. Same shape as H1–H25: field rig
ch. 13b, Josh, 8 beats each, one real save choice (intervene
`squad_knows_josh` vs distract `squad_blind`), micro-ripple on the
`.8` Return beat, never a macro state move, never a fixed point,
no child target, no 1939 Germany.

## The five quests

| Quest | Figure | Date / place | What the Squad wants | Puzzle (.4) | Hold (.7) |
|---|---|---|---|---|---|
| H26 | Euclid | c. 300 BCE, Alexandria | the Elements scrolls burned before the geometry is written down | link: axioms → what they prove | Hold the Scroll |
| H27 | Pythagoras | c. 530 BCE, Croton | the theorem tablet smashed before the 3-4-5 is taught | order: count, square, add | Hold the Tablet |
| H28 | Alexander Fleming | 1928, London | the penicillin plate binned before the mould is noticed | pick: the plate with the clear ring | Hold the Plate |
| H29 | Jonas Salk | 1955, Pittsburgh | the vaccine vials smashed before the trial results are read | order: grow, kill, test | Hold the Vials |
| H30 | Rosalind Franklin | 1953, London | the Photo 51 film seized before the helix is read | link: what the photograph shows → what it proves | Hold the Photograph |

Dates / facts checked Nov 22, 2026 (web search, before use):
Euclid worked in Alexandria c. 300 BCE; the Elements run to 13
books on 5 postulates and 465 propositions — the geometry that
every later proof stands on. Pythagoras was born on Samos c. 570
BCE and settled in Croton c. 530 BCE; a² + b² = c², and the 3-4-5
triangle is the working proof a builder can check with a rope.
Fleming, at St Mary's Hospital, London, found Penicillium mould
on a Staphylococcus plate on September 3, 1928; the Nobel Prize
followed in 1945, shared with Florey and Chain. Salk ran the polio
field trial from the University of Pittsburgh in April 1954 —
1.8 million children — and the results were announced April 12,
1955, under Thomas Francis Jr.; the trial children are
participants only, never targets, never in danger on screen, and
the Squad's agent only ever goes after the vials. Franklin took
Photo 51 at King's College London on May 2, 1952, with Raymond
Gosling; Watson saw it in January 1953, and the Watson & Crick
Nature paper followed April 25, 1953.

## What was built

- `historic_beats.py`: MAP_H26–H30, bounds, chapters, return-to 13b,
  figures, marks, 40 beats, 50 triggers, 5 checklists, 5 dialogue
  entries, 5 beat effects (micro-ripples), 5 quest registry entries
  (Q_HIST_ALEXANDRIA300 / CROTON / LONDON1928 / PITTSBURGH /
  LONDON1953), 10 patrols. (`Q_HIST_ALEXANDRIA` and `Q_HIST_LONDON`
  were already taken by H6 and H8, so the new ids carry the year.)
- `historic_levels.py`: 5 greybox maps (L_Historic_Alexandria300,
  L_Historic_Croton530, L_Historic_London1928,
  L_Historic_Pittsburgh1955, L_Historic_London1953) — 3 districts,
  4 props, 3 NPCs, 3 lights each; `build_all()` extended.
- `historic_runtime.py`: CHAPTER_ORDER, HISTORIC_MAPS, AMBIENT_PATROLS
  (figure + SquadAgent only — the third NPC has no patrol spec, by
  design).
- `lighting.py`: 5 new directional labels (AlexandriaSun300,
  CrotonSun, LondonSun1928, PittsburghSun, LondonSun1953) so the
  new suns count as directional, not point, in the mock.
- `time_travel.py`: 5 anchors + 5 micro-ripples
  (save_euclid / save_pythagoras / save_fleming / save_salk /
  save_franklin); the anchor-map allowlist in `validate_time_travel`
  extended with the five new maps.
- `game_state.py`: handoffs for H26–H30 (chapter stays 13b, timeline
  does not move).
- `dialogue.py`: CHOICE_EFFECTS for the five `.5` beats.
- `puzzles.py`: EUCLID_AXIOMS + EUCLID_PROOFS (link),
  PYTHAGORAS_NUMBERS (order), FLEMING_PLATES (pick), SALK_STEPS
  (order), FRANKLIN_PHOTOS + FRANKLIN_PROOFS (link); 5 new PUZZLES
  entries.
- `collectibles.py`: 5 historic Echoes + 5 field notes
  (HISTORIC_ECHOES / HISTORIC_NOTES 25 → 30).
- `epilogue.py`: 5 save flags (HISTORIC_SAVE_FLAGS 25 → 30), names,
  library lines — the seeded walk now earns 30 library lines.
- `graphics_detail3.py`: 5 lighting rigs + 5 establishing shots
  (LIGHTING_RIGS_3 26 → 31, ESTABLISHING_SHOTS 25 → 30).
- `ambient.py`: 8 new hub encounters (58 → 66) reacting to the new
  saves — Geometer, Lyre Player, Mould Watcher, Trial Nurse,
  Darkroom Assistant, Proof Reader, Vaccine Clerk, Helix Reader.
- `vo_script.py`: 5 new scripted beats, 2 lines each (H26B.5–H30B.5).
- `performance.py`: 5 new MAP_BUDGET rows (59 actors each),
  STAGE_ACTORS historic 1522 → 1817, STAGE_BUDGETS historic
  1600 → 2000 (the stage outgrew 1600, so the budget follows the
  measured count — hub precedent, it does not pretend the count
  did not move).
- Validators re-pinned: `echo_validate.py` (_historic 212 → 252 beats,
  quests 70 → 75, puzzles 58 → 63, ambient 58 → 66, VO 202/405 →
  207/415, subtitled 223 → 228, historic stage 1522/1600 → 1817/2000,
  MAP_BUDGET rows 49 → 54, QA cases 388 → 389, plus H26–H30 puzzle
  solves, save-choice, anchors, micro-ripples and handoff checks),
  `mock_run.py` (_historic_checks 212 → 252 beats, PlayerStarts
  25 → 30), `audit6.py` (MEASURED_MOCK historic 1522 → 1817,
  _HIST_MAP, NON_CHAPTER_MAP_CHAPTERS H26–H30, counts 824 → 864,
  doc-count claims), `vertical_slice_3.py` (seeded walk 25 → 30),
  `editor_tools.py` (VO covers 202 → 207).
- Docs re-pinned: `Docs/game-systems.md`, `Docs/qa-playtest.md`
  (HS-10 added), `Docs/audio-menus-accessibility.md`,
  `Docs/vo-script.md`, `Docs/epilogue-plan.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/GROK-HANDOFF.md`.

## Bugs found and fixed during this build (all before commit)

- The transform script needed three fixes before it ran clean:
  a backslash-n where `build_final.py` has a real newline in the
  QA-pin rep, and the hub-deepening-4 print rep targeted repo text
  instead of build-script text (it has to be a new rep call in the
  generated script, not a replacement in the template). The fixed
  transform is `/tmp/make_h26.py`, the generated script
  `/tmp/build_h26.py` (reproducible from a clean tree at `d764d00`).
- H28/H30 hold triggers collided with their puzzle triggers of the
  same name — a dict dedupe swallowed one of them. Same bug class
  as H23 in the last sprint. Renamed the holds
  `TRG_H28_PlateHold` / `TRG_H30_PhotoHold`. The dedupe had hidden
  one TriggerBox each, so the live historic mock moved 1815 → 1817
  after the rename; the pin follows the live count (audit 11 guard).
  The pin was briefly set to 1815 on the first validator run's
  word, then moved back to 1817 once the triggers were restored —
  the collision, not the pin, was wrong.
- The QA doc rep (HS-10) never made it into the transform script,
  so the first build pass added no QA case; the 389 pin caught it.
  HS-10, the HS-03 ripple list, and the qa-playtest.md header
  counts were added by hand afterward.
- The audio doc-count claim in `audit6.py` had its text updated
  to 228 but its condition left at `subtitled == 223` — caught by
  audit6, fixed to 228.
- `audit6.py` NON_CHAPTER_MAP_CHAPTERS listed H1–H25 only — caught
  by audit6, H26–H30 added.
- Drive-by text fix, same class as the H25B.1 fix in the last
  sprint's notes: H23B.1 read "The the laboratory is ahead." and
  H24B.1 read "The the clearing is ahead." Both fixed; a repo-wide
  grep for `"The the [a-z]` now finds no remaining instance.

## Validator results

- `echo_validate.py` — PASSED (all sections, incl. historic, campaign
  walk 190 beats ending The Witness, slices 1/2/3).
- `intro_validate.py` — OK (33 beats, 39 triggers, 75 quests, 10 states).
- `Kit/tools/mock_run.py` (all + ripple) — 0 failures; `mock_run.py
  historic` — 0 failures: 1817 actors (761 StaticMesh, 372
  TargetPoint, 312 TriggerBox, 252 Note, 60 PointLight, 30
  PlayerStart, 30 DirectionalLight), 252 beats, 312 triggers,
  30 maps.
- `audit6.py` — exit 0, 0 FIX findings (18 NOTE findings, same as before).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** 864 campaign beats (916 in the data
with the 52 Rivers interludes), 1038 triggers, 75 quests (45 hub +
30 historic), 202 dialogue beats / 408 options, 228 subtitled, 207
VO beats / 415 lines, 63 puzzles. Journal now shows 69 Echoes / 10
Ledger / 58 journals / 68 conversations. Historic stage mock is
1817 actors (budget 2000). **389 distinct QA cases, all NOT RUN** —
no PASS / FAIL result has ever been recorded. Texture keys / models /
HDRIs unchanged from §64 (90 / 24 / 12); combat, traversal,
cinematics, set pieces, ending lenses unchanged. Top 10 in-engine
risks are in `Docs/qa-audit-11.md` §7 (a fresh audit is due after
the third batch — still outstanding).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 60 after this commit — the Nov 22 bundle covers only through
d764d00, and its part links expire Nov 23, 07:26 UTC; the fresh
439 MB bundle is one commit behind after this sprint, re-bundle
after the fourth batch, per Hunter Nov 22); import the 90 assets,
create the 90 Material Instances, build slice 1 first and run
VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car, Material
Instances, lighting bake, first real screenshot. Everything in
"Still needs the laptop" from §54 still stands.
