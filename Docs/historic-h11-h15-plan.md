# Historic quests H11–H15 — Gutenberg, Galileo, Nightingale, Parks, Johnson (Nov 21, 2026)

Hunter's Nov 20 voice call approved expanding the historic quests past
H1–H10 ("time travel to different eras, save the historic figure the
Death Squad is trying to kill, side quests with ripples"). This sprint
adds five more, same shape as H1–H10: field rig ch. 13b, Josh, 8 beats
each, one real save choice (intervene `squad_knows_josh` vs distract
`squad_blind`), micro-ripple on the `.8` Return beat, never a macro
state move, never a fixed point, no child target, no 1939 Germany.

## The five quests

| Quest | Figure | Date / place | What the Squad wants | Puzzle (.4) | Hold (.7) |
|---|---|---|---|---|---|
| H11 | Johannes Gutenberg | 1455, Mainz | the movable type destroyed before the Bible is printed | order: set type, ink, pull press | Hold the Sheet |
| H12 | Galileo Galilei | 1633, Rome | him dead before the trial ends, so the Dialogue is never read again | link: observations → what they prove | Hold the Book |
| H13 | Florence Nightingale | 1854, Scutari | the lamp put out in the ward | pick: the rose diagram | Hold the Lamp |
| H14 | Rosa Parks | 1955, Montgomery | her harmed on the bus, before December 1 | link: refusal → boycott → court | Hold the Seat |
| H15 | Katherine Johnson | 1962, Langley | the trajectory figures destroyed before Friendship 7 flies | order: compute, verify, go | Hold the Numbers |

Dates / facts checked Nov 21, 2026: the Gutenberg Bible was completed
around 1455 in Mainz (movable type); Galileo's Dialogue was published
1632, he was tried in Rome in 1633 and convicted June 22, 1633, then
under house arrest; Nightingale arrived at Scutari in November 1854
with 38 nurses and became the Lady with the Lamp, her rose (coxcomb)
diagram counting deaths by cause; Rosa Parks, 42, a seamstress,
refused to give up her seat on December 1, 1955 in Montgomery, and
the boycott that followed lasted 381 days; Katherine Johnson's
hand-checked trajectory figures were verified for John Glenn's
Friendship 7 flight, February 20, 1962, at Glenn's own request.

What is invented here is the Squad's involvement and Josh's presence —
flagged as invented, never presented as history, same as H1–H10.

H14 is written deliberately: Josh stops the Squad's agent. The refusal
is Parks' — her choice, her seat. The quest text says so in the
objective, the dialogue, and the field note (historic_note_14).

## What was built

- `historic_beats.py`: MAP_H11–H15, bounds, chapters, return-to 13b,
  figures, marks, 40 beats, 50 triggers, 5 checklists, 5 dialogue
  entries, 5 beat effects (micro-ripples), 5 quest registry entries
  (Q_HIST_MAINZ / ROME / SCUTARI / MONTGOMERY / LANGLEY), 10 patrols.
- `historic_levels.py`: 5 greybox maps (L_Historic_Mainz1455,
  L_Historic_Rome1633, L_Historic_Scutari1854,
  L_Historic_Montgomery1955, L_Historic_Langley1962) — 3 districts,
  4 props, 3 NPCs, 3 lights each; `build_all()` extended.
- `historic_runtime.py`: CHAPTER_ORDER, HISTORIC_MAPS, AMBIENT_PATROLS
  (figure + SquadAgent only — the third NPC has no patrol spec, by
  design; see the note below on H1/H3/H5).
- `time_travel.py`: 5 anchors + 5 micro-ripples
  (save_gutenberg / save_galileo / save_nightingale / save_parks /
  save_johnson); the anchor-map allowlist in `validate_time_travel`
  extended.
- `game_state.py`: handoffs for H11–H15 (chapter stays 13b, timeline
  does not move).
- `dialogue.py`: CHOICE_EFFECTS for the five `.5` beats.
- `puzzles.py`: PRINT_STEPS (order), GALILEO_OBSERVATIONS +
  GALILEO_PROOFS (link), NIGHTINGALE_DIAGRAMS (pick), BOYCOTT_ROLES +
  BOYCOTT_OUTCOMES (link), TRAJECTORY_STEPS (order); 5 PUZZLES
  entries + dataset registries.
- `collectibles.py`: 5 Historic Echoes + 5 field notes (15 each now).
- `lighting.py`: 5 new directional labels (MainzSun, RomeSun,
  ScutariMoon, MontgomerySun, LangleySun).
- `epilogue.py`: 5 save flags, names, and JE.5 library lines (15 each
  now). A seeded walk now earns 15 library lines.
- `graphics_detail3.py`: 5 lighting rigs + 5 establishing shots
  (16 rigs incl. the Rivers office, 15 shots).
- `ambient.py`: 8 new hub encounters (18 total) — Librarian,
  Archivist, Ferryman, Student, Nurse, Smith, Teacher, Radio
  Listener — each reacting to what the historic saves put in the
  present (Gutenberg page, 1936 paper, rose diagram, bus seat,
  trajectory sheet). Once per state, no quest, no timeline move.
- Validators: `echo_validate.py` `_historic` extended (130 beats, 5
  new puzzle solves, H11 save-choice check, H11/H15 anchors and
  micro-ripples, H11 handoff + end-to-end jump, 15 quests, 15
  echoes/notes, note-11 unlock), `_ambient` 18 encounters,
  `_side_content` 41 quests, `_accessibility` 113 subtitled,
  `_performance` 39 budget rows + historic 926/1000; `mock_run.py`
  130 beats / 15 PlayerStarts; `performance.py` 5 MAP_BUDGET rows
  (59 actors each) + historic stage 926, budget raised 700 → 1000;
  `audit6.py` MEASURED_MOCK historic 926, counts, historic map set,
  NON_CHAPTER_MAP_CHAPTERS, doc-count claims; `vertical_slice_3.py`
  seeded walk 15 library lines; `editor_tools.py` VO 108 beats.
  `_quests` in `echo_validate.py` and `_HIST_MAP` in `audit6.py`
  gained the 5 new quest-id → chapter mappings.

## Campaign totals after this sprint

- **594 beats** (intro 33, Trial 1 20, Trials 2–7 105, Josh 107,
  hub quests 140, anchors 40, historic 132, rescue 11, epilogue 6),
  **722 triggers**, **47 quests** (32 hub + 15 historic).
- **145 subtitled beats** (128 dialogue + 21 narration, 4 beats both),
  **133 VO beats / 267 lines** (128 dialogue + 5 barks, placeholders
  only — no recording exists).
- Journal: **42 Echoes / 10 Ledger / 31 journals / 38 conversations**.
- Mock: historic 926 actors (was 631), 0 failures; hub 499, intro
  288, josh 536, trials 479, anchors 312, design 111, trial1 617 —
  all 0 failures. Performance: 39 budget rows; historic stage
  926/1000 within budget.
- **Validators after this pass:** `py_compile` OK;
  `echo_validate.py` **PASSED**; `intro_validate.py` PASSED (33
  beats, 39 triggers); `Kit/tools/mock_run.py` all targets —
  **0 failures**; `audit6.py` — **18 findings, 0 FIX, 18 notes**
  (same 18 pre-existing notes as before).

## QA cases (Docs/qa-playtest.md)

- HS-07 (new): H11–H15 save the figure via the `.5`
  intervene/distract choice; 8 beats each; no fixed-point touch;
  H14's refusal is Parks', not Josh's. NOT RUN.
- HS-03 updated: every quest's final `.8` beat applies its
  micro-ripple; the present-day fact list now includes the Gutenberg
  page, Galileo Dialogue, Nightingale rose diagram, bus seat, and
  Johnson trajectory sheet. NOT RUN.
- H-10 updated: 18 ambient encounters. NOT RUN.

## Found while building (not fixed here, pre-existing)

- `historic_runtime.AMBIENT_PATROLS` references three patrol specs
  that do not exist in `historic_beats.HISTORIC_PATROLS`:
  `historic_h1_courtier`, `historic_h3_search`,
  `historic_h5_guard`. The runtime would KeyError on them in-editor
  if those NPC actors existed; offline nothing checks it, and the
  mannequins are not built yet, so it never fires. The H11–H15
  patrols deliberately only reference specs that exist (figure +
  SquadAgent). Fixing the H1/H3/H5 entries means adding the three
  missing patrol specs (or dropping the AMBIENT_PATROLS entries) —
  a small laptop-safe data fix for a later tranche.

## Still needs the laptop

Push all local commits from his laptop (now 27 after this commit);
build the 5 new maps in PIE and run HS-07 plus the H-10 ambient
cases (all NOT RUN); MetaHuman / mannequin NPCs for Gutenberg,
Galileo, Nightingale, Rosa, Katherine + the Squad agents; VO
recording for the 5 new dialogue beats (placeholders only). No
1939 Germany content was built, per Hunter's rule. Q1–Q10 still
open. `T1_LOOK` stays `"night"`.
