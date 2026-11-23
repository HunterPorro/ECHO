# Historic quests H36–H40 — Tesla, Babbage, Hopper, Braille, Ride (Nov 22, 2026)

Sprint 1 of the eighth batch of 10. Same shape as H1–H35: field rig
ch. 13b, Josh, 8 beats each, one real save choice (intervene
`squad_knows_josh` vs distract `squad_blind`), micro-ripple on the
`.8` Return beat, never a macro state move, never a fixed point,
no child target, no 1939 Germany.

## The five quests

| Quest | Figure | Date / place | What the Squad wants | Puzzle (.4) | Hold (.7) |
|---|---|---|---|---|---|
| H36 | Nikola Tesla | 1888, New York | the AC induction motor smashed before the AIEE demonstration | link: parts → what they prove | Hold the Rotor |
| H37 | Charles Babbage | 1837, London | the Analytical Engine plans burned before the design is described | order: store, mill, cards | Hold the Plans |
| H38 | Grace Hopper | 1952, Philadelphia | the A-0 compiler tape cut before the first compilation | pick: the tape that compiles (A-0; FLOW-MATIC and COBOL fail — they come later) | Hold the Tape |
| H39 | Louis Braille | 1829, Paris | the braille book seized before the system is published | link: dots → what they spell | Hold the Book |
| H40 | Sally Ride | 1983, Cape Canaveral | the launch checklist altered before STS-7 lifts off | order: arm, deploy, land | Hold the Checklist |

Dates / facts checked Nov 22, 2026 (web search, before use):
Tesla's AC induction motor patent (US 381,968) was granted May 1,
1888; he demonstrated the motor to the AIEE on May 16, 1888, at
Columbia; Westinghouse licensed the AC patents in July 1888 for
$60,000 plus a $2.50-per-horsepower royalty; his backers were
Charles F. Peck and Alfred S. Brown; the motor's rotating magnetic
field needs no commutator. Babbage first described the Analytical
Engine in 1837 — a store (memory) and a mill (processor), fed by
punched cards taken from the Jacquard loom, with conditional
branching and loops; it was never built in his lifetime; Ada
Lovelace's Note G (1843) worked out the Bernoulli numbers on it.
Hopper built the A-0 compiler in 1952 at Eckert-Mauchly in
Philadelphia for the UNIVAC I — subroutines stored on tape under
three-number call signs, the first compiler; FLOW-MATIC and COBOL
came later, so they are the wrong picks here. Braille invented his
system in 1824 at age 15 and published it in 1829 — "Method of
Writing Words, Music, and Plain Songs by Means of Dots" — a
six-dot cell giving 63 characters, built on Charles Barbier's
12-dot night writing, at the Royal Institute for Blind Youth in
Paris. Ride flew STS-7 aboard Challenger from Kennedy Space Center
on June 18, 1983 — the first American woman in space — with
Crippen, Hauck, Fabian, and Thagard; the crew deployed Anik C2 and
Palapa B1 and worked the Canadarm, landing June 24, 1983.

## What was built

- `historic_beats.py`: MAP_H36–H40, bounds, chapters, return-to 13b,
  figures, marks, 40 beats, 50 triggers (10 per quest: Arrival,
  sight, 3 flickers, puzzle, Choice, Agent, hold, Return), 5
  checklists, 5 dialogue entries, 5 beat effects (micro-ripples),
  5 quest registry entries (Q_HIST_NEWYORK1888 / LONDON1837 /
  PHILADELPHIA1952 / PARIS1829 / CANAVERAL1983), 10 patrols.
- `historic_levels.py`: 5 greybox maps (L_Historic_NewYork1888,
  L_Historic_London1837, L_Historic_Philadelphia1952,
  L_Historic_Paris1829, L_Historic_Canaveral1983) — 3 districts,
  4 props, 3 NPCs, 3 lights each; `build_all()` extended.
- `historic_runtime.py`: CHAPTER_ORDER, HISTORIC_MAPS, AMBIENT_PATROLS
  (figure + SquadAgent only — the third NPC has no patrol spec, by
  design).
- `lighting.py`: 5 new directional labels (NewYorkSun1888,
  LondonSun1837, PhiladelphiaSun1952, ParisSun1829,
  CanaveralSun1983) so the new suns count as directional, not
  point, in the mock.
- `time_travel.py`: 5 anchors + 5 micro-ripples (saved_tesla /
  saved_babbage / saved_hopper / saved_braille / saved_ride);
  the anchor-map allowlist in `validate_time_travel` extended with
  the five new maps.
- `game_state.py`: handoffs for H36–H40 (chapter stays 13b, timeline
  does not move).
- `dialogue.py`: CHOICE_EFFECTS for the five `.5` beats (10 entries).
- `puzzles.py`: TESLA_PARTS + TESLA_PROOFS (link),
  BABBAGE_STEPS (order), HOPPER_TAPES (pick), BRAILLE_DOTS +
  BRAILLE_LETTERS (link), RIDE_STEPS (order); 5 new PUZZLES entries.
- `collectibles.py`: 5 historic Echoes + 5 field notes
  (HISTORIC_ECHOES / HISTORIC_NOTES 35 → 40).
- `epilogue.py`: 5 save flags (HISTORIC_SAVE_FLAGS 35 → 40), names,
  library lines — the seeded walk now earns 40 library lines.
- `graphics_detail3.py`: 5 lighting rigs + 5 establishing shots
  (LIGHTING_RIGS_3 36 → 41, ESTABLISHING_SHOTS 35 → 40).
- `ambient.py`: 8 new hub encounters (90 → 98) reacting to the new
  saves — Dynamo Engineer, Difference Engineer, Tape Librarian,
  Finger Reader, Flight Controller, Patent Clerk, Code Teacher,
  Star Watcher.
- `vo_script.py`: 5 new scripted beats, 2 lines each (H36B.5–H40B.5).
- `performance.py`: 5 new MAP_BUDGET rows (59 actors each),
  STAGE_ACTORS historic 2112 → 2407, STAGE_BUDGETS historic
  2200 → 2500 (the stage outgrew 2200, so the budget follows the
  measured count — hub precedent, it does not pretend the count
  did not move).
- Validators re-pinned: `echo_validate.py` (_historic 292 → 332 beats,
  quests 92 → 97, puzzles 74 → 79, ambient 90 → 98, VO 258/517 →
  263/527, subtitled 293 → 298, historic stage 2112/2200 →
  2407/2500, MAP_BUDGET rows 59 → 64, QA cases 519 → 520, plus
  H36–H40 puzzle solves, save-choice, anchors, micro-ripples and
  handoff checks), `mock_run.py` (_historic_checks 292 → 332 beats,
  PlayerStarts 35 → 40), `audit6.py` (MEASURED_MOCK historic
  2112 → 2407, _HIST_MAP, NON_CHAPTER_MAP_CHAPTERS H36–H40,
  counts 1032 → 1072, doc-count claims), `vertical_slice_3.py`
  (seeded walk 35 → 40), `editor_tools.py` (VO covers 258 → 263).
- Docs re-pinned: `Docs/game-systems.md`, `Docs/qa-playtest.md`
  (HS-12 added), `Docs/audio-menus-accessibility.md`,
  `Docs/vo-script.md`, `Docs/epilogue-plan.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/GROK-HANDOFF.md`.

## Bugs found and fixed during this build (all before commit)

- `echo_validate.py` caught a missed `_hist_ch` map on the first run:
  `_quests` maps every Q_HIST_ id to its chapter, and the five new
  quest ids were not in it (KeyError on Q_HIST_NEWYORK1888). Fixed
  by adding the five entries; the 8-beat default already fit.
- `echo_validate.py` caught 7 more missed pins on the second run:
  five `len(Q.QUESTS) == 92` checks in the dialogue / epilogue /
  menus / accessibility / audit sections (92 → 97), and the
  historic echo/note counts in `collectibles.validate_collectibles`
  — which pins them twice, once in the `!= 35` comparison and once
  in the message string (35 → 40 in both places; fixing only the
  message left a "40, expected 40" failure). Fixed both.
- Trigger headline corrected by live measurement, not by adding:
  the handoff first said 1,292 triggers (1,232 + 60 assumed), but
  the audit-15 convention counts 10 triggers per historic quest,
  not 12 — Arrival, sight, 3 flickers, puzzle, Choice, Agent,
  hold, Return — so the real delta is +50 and the headline is
  **1,282** (intro 39, Trial 1 29, Trials 160, Josh 186, anchors
  67, historic 412, quests 383, epilogue 6; rescue anchors hold 13
  more outside the headline, same convention as audit 14). Fixed
  `Docs/GROK-HANDOFF.md` and the `_qa_audit_13` check to 1,282.
  Note: `Docs/historic-h31-h35-plan.md` says "60 triggers (12 per
  quest)" for H31–H35 while listing the same 10 items — the same
  miscount, kept as the at-the-time record in that dated doc.
- No hold-trigger collisions this time: the H36–H40 hold triggers
  (TRG_H36_Rotor, TRG_H37_Plans, TRG_H38_Tape, TRG_H39_Book,
  TRG_H40_Checklist) live in HB.TRIGGERS as the B.7 beat triggers
  and are named differently from their puzzle triggers (Motor,
  Engine, Compiler, Dots, Launch), so the H28/H30 dict-dedupe bug
  class does not recur. Build script is `/tmp/make_h36.py`.

## Validator results

- `echo_validate.py` — PASSED (all sections, incl. historic, campaign
  walk 214 beats ending The Witness, slices 1/2/3).
- `intro_validate.py` — OK (33 beats, 39 triggers, 97 quests, 10 states).
- `campaign_walk.py` — PASSED: 214 beats, 25 chapters, walk P/S0 ->
  ch. E/S5, headache 100 (capped), ending The Witness (main path only).
- `Kit/tools/mock_run.py` (all + historic) — 0 failures;
  `mock_run.py historic` — 0 failures: 2407 actors (1011 StaticMesh,
  492 TargetPoint, 412 TriggerBox, 332 Note, 80 PointLight, 40
  PlayerStart, 40 DirectionalLight), 332 beats, 412 triggers,
  332 notes, 120 lights, 40 maps.
- `vertical_slice_3.py` — PASSED: 35 beats, cold walk ends The Quiet
  Return; seeded walk saved 40 / library lines 40.
- `audit6.py` — exit 0, 0 FIX findings (18 NOTE findings, same as before).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** 1,072 campaign beats (1,124 in the data
with the 52 Rivers interludes), 1,282 triggers, 97 quests (57 hub +
40 historic), 258 dialogue beats / 520 options, 298 subtitled, 263
VO beats / 527 lines, 79 puzzles, 98 patrols (HISTORIC_PATROLS
holds 83 specs). Journal now shows 87 Echoes / 10 Ledger / 88
journals / 82 conversations. Historic stage mock is 2407 actors
(budget 2500). **520 distinct QA cases, all NOT RUN** — no PASS /
FAIL result has ever been recorded. Texture keys / models / HDRIs
unchanged from §84 (108 / 33 / 15); combat, traversal, cinematics,
set pieces, ending lenses unchanged. Top 10 in-engine risks are in
`Docs/qa-audit-11.md` §7 (a fresh audit is due after the third
batch — still outstanding).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 82 after this commit — the Nov 22 bundle covers only through
831bb2b, so a fresh bundle is due after the eighth batch, on
Hunter's go); import the 108 assets, create the 108 Material
Instances, build slice 1 first and run VS-01–VS-12 in PIE (all NOT
RUN); MetaHumans, Echo car, Material Instances, lighting bake,
first real screenshot. Everything in "Still needs the laptop" from
§84 still stands.
