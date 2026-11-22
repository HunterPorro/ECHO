# Historic quests H31–H35 — Bell, Edison, Wright Brothers, Earhart, Armstrong (Nov 22, 2026)

Sprint 1 of the sixth batch of 10. Same shape as H1–H30: field rig
ch. 13b, Josh, 8 beats each, one real save choice (intervene
`squad_knows_josh` vs distract `squad_blind`), micro-ripple on the
`.8` Return beat, never a macro state move, never a fixed point,
no child target, no 1939 Germany.

## The five quests

| Quest | Figure | Date / place | What the Squad wants | Puzzle (.4) | Hold (.7) |
|---|---|---|---|---|---|
| H31 | Alexander Graham Bell | 1876, Boston | the telephone receiver smashed before the first intelligible call | link: parts → what they prove | Hold the Receiver |
| H32 | Thomas Edison | 1879, Menlo Park | the carbonized cotton filament snapped before the 13.5-hour burn | pick: the filament that holds (cotton; platinum and paper fail) | Hold the Bulb |
| H33 | Wright Brothers | 1903, Kitty Hawk | the propeller damaged before the first powered flight | order: launch, control, land | Hold the Propeller |
| H34 | Amelia Earhart | 1932, Harbour Grace | the logbook taken before the solo Atlantic crossing | link: parts → what they prove | Hold the Logbook |
| H35 | Neil Armstrong | 1969, the Moon | the flight plan altered before the Eagle lands | order: descend, land, step | Hold the Flight Plan |

Dates / facts checked Nov 22, 2026 (web search, before use):
Bell's telephone patent issued March 7, 1876 (US 174,465); the
first intelligible call was March 10, 1876, in Boston — "Mr.
Watson, come here, I want you" — to his assistant Thomas Watson,
over a liquid transmitter. Edison's carbonized cotton thread
burned 13.5 hours at Menlo Park on October 21, 1879 (lab notes
date the test to the early morning of October 22); his chief
assistant was Charles Batchelor; platinum wire had been tried and
melted and was too expensive; bamboo came later. The Wrights flew
December 17, 1903, at Kitty Hawk: Orville first, 12 seconds /
120 feet at 10:35 AM; best flight Wilbur, 59 seconds / 852 feet;
John T. Daniels took the famous photograph; the launching rail
and wheeled dolly and the hip-cradle wing-warping are the working
details. Earhart flew May 20–21, 1932, Harbour Grace,
Newfoundland → Culmore near Londonderry, Northern Ireland, in the
red Lockheed Vega 5B — 2,026 miles in about 14h56m, first woman
solo across the Atlantic, second person after Lindbergh; the
flight fought a leaky fuel tank, a cracked manifold, and ice;
Bernt Balchen prepared and tested the plane. Armstrong landed the
Eagle in the Sea of Tranquility on July 20, 1969, Apollo 11 —
"Houston, Tranquility Base here. The Eagle has landed." at
4:17/4:18 PM EDT — and took the first step at 10:56 PM EDT: "one
small step for [a] man, one giant leap for mankind"; Buzz Aldrin
joined him on the surface.

## What was built

- `historic_beats.py`: MAP_H31–H35, bounds, chapters, return-to 13b,
  figures, marks, 40 beats, 60 triggers (12 per quest: Arrival,
  sight, 3 flickers, puzzle, Choice, Agent, hold, Return), 5
  checklists, 5 dialogue entries, 5 beat effects (micro-ripples),
  5 quest registry entries (Q_HIST_BOSTON1876 / MENLOPARK1879 /
  KITTYHAWK1903 / HARBOURGRACE1932 / MOON1969), 10 patrols.
- `historic_levels.py`: 5 greybox maps (L_Historic_Boston1876,
  L_Historic_MenloPark1879, L_Historic_KittyHawk1903,
  L_Historic_HarbourGrace1932, L_Historic_Moon1969) — 3 districts,
  4 props, 3 NPCs, 3 lights each; `build_all()` extended.
- `historic_runtime.py`: CHAPTER_ORDER, HISTORIC_MAPS, AMBIENT_PATROLS
  (figure + SquadAgent only — the third NPC has no patrol spec, by
  design).
- `lighting.py`: 5 new directional labels (BostonSun1876,
  MenloParkSun, KittyHawkSun, HarbourGraceSun, MoonSun) so the new
  suns count as directional, not point, in the mock.
- `time_travel.py`: 5 anchors + 5 micro-ripples (saved_bell /
  saved_edison / saved_wrights / saved_earhart / saved_armstrong);
  the anchor-map allowlist in `validate_time_travel` extended with
  the five new maps.
- `game_state.py`: handoffs for H31–H35 (chapter stays 13b, timeline
  does not move).
- `dialogue.py`: CHOICE_EFFECTS for the five `.5` beats (10 entries).
- `puzzles.py`: BELL_PARTS + BELL_PROOFS (link),
  EDISON_FILAMENTS (pick), WRIGHT_STEPS (order), EARHART_PARTS +
  EARHART_PROOFS (link), MOON_STEPS (order); 5 new PUZZLES entries.
- `collectibles.py`: 5 historic Echoes + 5 field notes
  (HISTORIC_ECHOES / HISTORIC_NOTES 30 → 35).
- `epilogue.py`: 5 save flags (HISTORIC_SAVE_FLAGS 30 → 35), names,
  library lines — the seeded walk now earns 35 library lines.
- `graphics_detail3.py`: 5 lighting rigs + 5 establishing shots
  (LIGHTING_RIGS_3 31 → 36, ESTABLISHING_SHOTS 30 → 35).
- `ambient.py`: 8 new hub encounters (74 → 82) reacting to the new
  saves — Switchboard Operator, Lamp Lighter, Glider Pilot,
  Barnstormer, Moon Watcher, Telegraph Clerk, Flight Mechanic,
  Astronaut Trainee.
- `vo_script.py`: 5 new scripted beats, 2 lines each (H31B.5–H35B.5).
- `performance.py`: 5 new MAP_BUDGET rows (59 actors each),
  STAGE_ACTORS historic 1817 → 2112, STAGE_BUDGETS historic
  2000 → 2200 (the stage outgrew 2000, so the budget follows the
  measured count — hub precedent, it does not pretend the count
  did not move).
- Validators re-pinned: `echo_validate.py` (_historic 252 → 292 beats,
  quests 81 → 86, puzzles 65 → 70, ambient 74 → 82, VO 232/465 →
  237/475, subtitled 261 → 266, historic stage 1817/2000 →
  2112/2200, MAP_BUDGET rows 54 → 59, QA cases 457 → 458, plus
  H31–H35 puzzle solves, save-choice, anchors, micro-ripples and
  handoff checks), `mock_run.py` (_historic_checks 252 → 292 beats,
  PlayerStarts 30 → 35), `audit6.py` (MEASURED_MOCK historic
  1817 → 2112, _HIST_MAP, NON_CHAPTER_MAP_CHAPTERS H31–H35,
  counts 930 → 970, doc-count claims), `vertical_slice_3.py`
  (seeded walk 30 → 35), `editor_tools.py` (VO covers 232 → 237).
- Docs re-pinned: `Docs/game-systems.md`, `Docs/qa-playtest.md`
  (HS-11 added), `Docs/audio-menus-accessibility.md`,
  `Docs/vo-script.md`, `Docs/epilogue-plan.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/GROK-HANDOFF.md`.

## Bugs found and fixed during this build (all before commit)

- The build script needed three anchor fixes before it ran clean:
  the time_travel allowlist has Pittsburgh1955 and London1953 on
  separate lines (not one line); the two subtitled checks in
  echo_validate.py have different shapes (one split across two
  lines, one single-line); and the four live quest-count checks,
  the hub-deepening-5 print, and the historic stage check live in
  echo_validate.py, not audit6.py — the line numbers in the handoff
  had been misattributed. Build script is `/tmp/make_h31.py`.
- `echo_validate.py` caught 9 missed pins on the first run:
  `puzzles.validate_puzzles()` compares the exact PUZZLES key set
  (H31B.4–H35B.4 were missing from both the set literal and its
  error string), historic quests / echoes / notes still pinned at
  30, and two VO pins in the hub-deepening-4/5 sections still at
  232/465. Fixed in `/tmp/fix_h31.py`; re-ran green.
- `audit6.py` caught the journals count: the live Journal shows
  67 journals, not 62 — the 5 new HISTORIC_NOTES feed
  `menus.journal_pages()` rivers_journals, so 62 → 67 follows
  from the notes, not from a new journal table. Fixed the
  doc-count claim's condition (its label had been updated but the
  `== 62` condition left behind — same class as the H26 audio
  claim bug), `Docs/game-systems.md:621`, and the HD5-05 case
  text in `Docs/qa-playtest.md` (73 Echoes → 78, 62 → 67).
  `Docs/qa-audit-13.md` keeps 62 as the at-the-time record.
- No hold-trigger collisions this time: the H31–H35 hold triggers
  (TRG_H31_Receiver, TRG_H32_Bulb, TRG_H33_Propeller,
  TRG_H34_Logbook, TRG_H35_FlightPlan) are named differently from
  their puzzle triggers (Telephone, Filament, Flight, Crossing,
  Landing), so the H28/H30 dict-dedupe bug class does not recur.

## Validator results

- `echo_validate.py` — PASSED (all sections, incl. historic, campaign
  walk 202 beats ending The Witness, slices 1/2/3).
- `intro_validate.py` — OK (33 beats, 39 triggers, 86 quests, 10 states).
- `campaign_walk.py` — PASSED: 202 beats, 25 chapters, walk P/S0 ->
  ch. E/S5, headache 100 (capped), ending The Witness (main path only).
- `Kit/tools/mock_run.py` (all + historic) — 0 failures;
  `mock_run.py historic` — 0 failures: 2112 actors (886 StaticMesh,
  432 TargetPoint, 362 TriggerBox, 292 Note, 70 PointLight, 35
  PlayerStart, 35 DirectionalLight), 292 beats, 362 triggers,
  292 notes, 105 lights, 35 maps.
- `vertical_slice_3.py` — PASSED: 34 beats, cold walk ends The Quiet
  Return; seeded walk saved 35 / library lines 35.
- `audit6.py` — exit 0, 0 FIX findings (18 NOTE findings, same as before).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** 970 campaign beats (1022 in the data
with the 52 Rivers interludes), 1,160 triggers, 86 quests (51 hub +
35 historic), 232 dialogue beats / 468 options (343 with an effect,
was 333 — the 10 new CHOICE_EFFECTS entries), 266 subtitled, 237
VO beats / 475 lines, 70 puzzles, 90 patrols (HISTORIC_PATROLS
holds 73 specs). Journal now shows 78 Echoes / 10 Ledger / 67
journals / 78 conversations. Historic stage mock is 2112 actors
(budget 2200). **458 distinct QA cases, all NOT RUN** — no PASS /
FAIL result has ever been recorded. Texture keys / models / HDRIs
unchanged from §74 (102 / 30 / 14); combat, traversal, cinematics,
set pieces, ending lenses unchanged. Top 10 in-engine risks are in
`Docs/qa-audit-11.md` §7 (a fresh audit is due after the third
batch — still outstanding).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 71 after this commit — the Nov 22 bundle covers only through
831bb2b, so a fresh bundle is due after the sixth batch, on
Hunter's go); import the 102 assets, create the 102 Material
Instances, build slice 1 first and run VS-01–VS-12 in PIE (all NOT
RUN); MetaHumans, Echo car, Material Instances, lighting bake,
first real screenshot. Everything in "Still needs the laptop" from
§74 still stands.
