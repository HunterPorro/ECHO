# ECHO — Historic time-travel side quests H6–H10 (Nov 21, 2026)

Sequel to `Docs/historic-quests-plan.md` (H1–H5). Same design, five new
eras. Hunter approved historic time-travel save quests on the Nov 20
voice call ("travel back in time… save the historic figure that
they're trying to kill the Death Squad… for example, travel back in
time… to like ancient China") and told Cooper to go in depth on all
sections and choose his own sprints.

## The five quests

All unlocked by the field rig in ch. 13b, played as Josh, 8 beats
each (H1–H5 are 10 beats each — H6–H10 drop the two Sprint 4
deepening beats, which were H1–H5-specific). Same shape as H1–H5:
arrive (B.1) → Timeline Sight look (B.2) → flickers (B.3) → puzzle
(B.4) → the real save choice (B.5: **intervene** → `squad_knows_josh`
vs **distract** → `squad_blind`; both save the figure) → stealth (B.6)
→ the save (B.7, applies the micro-ripple) → return to ch. 13b
(B.8, shift back to `L_Josh_FAR`, no chapter set, no timeline move).

| Quest | Figure | Date / place | What the Squad wants | Puzzle (B.4) | Micro-ripple in the present |
|---|---|---|---|---|---|
| H6 `Q_HIST_ALEXANDRIA` | Hypatia | 415 CE, Alexandria | The mob outside the library, egged on by a Squad agent | Link her commentaries to their subjects: Euclid→geometry, Ptolemy→astronomy, Diophantus→arithmetic | The Lakemont library holds her commentary on Euclid — a book that was burned, twice |
| H7 `Q_HIST_FLORENCE1503` | Leonardo da Vinci | 1503, Florence | A patron's man, come to burn one sketch | Pick the flying-machine sketch (mirror writing) from a portrait study and an anatomy study | The Lakemont museum has a Leonardo sketchbook page — a flying machine, drawn in mirror writing |
| H8 `Q_HIST_LONDON` | Ada Lovelace | 1843, London | A Squad agent after the Notes on the Analytical Engine | Order the Bernoulli program: variables → loop → print | The Lakemont library holds Ada's Notes — the first algorithm, printed and shelved |
| H9 `Q_HIST_PARIS` | Marie Curie | 1898, Paris | A Squad agent after her pitchblende samples in the shed | Link each ore to its element: pitchblende→radium, polonium sample→polonium, uranium ore→uranium | The Lakemont museum has a copy of a Curie notebook page (the originals are sealed away, and always were) |
| H10 `Q_HIST_CAMBRIDGE` | Alan Turing | 1936, Cambridge | A Squad agent after the 1936 paper at the college | Pick the universal-machine table from an adding-machine table and a cipher table | The Lakemont library holds Turing's 1936 paper — the machine that can be any machine |

## Historical grounding (checked Nov 21, 2026)

- **Hypatia (415 CE):** Alexandrian mathematician/astronomer, taught
  at the Library; killed by a mob in March 415 CE. The ancient sources
  credit her with commentaries on Euclid's *Elements*, Ptolemy's
  *Almagest* and Diophantus' *Arithmetica* — the puzzle links those
  three works to geometry, astronomy and arithmetic. No invented
  assassination: the mob is the historical threat, the Squad agent is
  the fictional nudge.
- **Leonardo (1503):** in Florence in 1503, working on the *Mona
  Lisa* and on flying-machine studies (mirror writing is real).
  The "patron's man" is fictional; the sketch-burning is the
  Death Squad premise, not a historical event.
- **Ada Lovelace (1843):** her Notes on the Analytical Engine were
  published in 1843 — the first algorithm (for the Bernoulli numbers)
  is real, and the program steps (set variables, loop, print) are the
  real shape of it. The Squad agent is fictional.
- **Marie Curie (1898):** in 1898 she and Pierre isolated polonium
  (July) and radium (December) from pitchblende residue in their
  Paris shed — the ore→element links are real. The shed, the
  crucibles and the glow are real; the Squad agent is fictional.
- **Alan Turing (1936):** "On Computable Numbers" was published in
  1936, defining the universal machine — a machine that can be any
  machine. The college setting is Cambridge, where he worked. The
  Squad agent is fictional.

No quest is set in 1939 Germany, no quest targets a child, no
historic figure is a fixed point, and no historic beat touches one
(validator-enforced, same as H1–H5).

## What changed in code

- `historic_beats.py`: 90 beats / 110 triggers / 10 historic quests
  (was 50 / 60 / 5); new maps `L_Historic_Alexandria415`,
  `L_Historic_Florence1503`, `L_Historic_London1843`,
  `L_Historic_Paris1898`, `L_Historic_Cambridge1936`; new Echoes
  `echo_hypatia_scroll`, `echo_leonardo_sketch`, `echo_ada_notes`,
  `echo_curie_notebook`, `echo_turing_paper` + notes
  `historic_note_6`–`historic_note_10`.
- `historic_levels.py`: `build_all()` now builds all 10 maps (was
  H1–H5 only — the mock was silently skipping the new maps until this
  was fixed). Each new map: 3 districts, 4 props, 3 NPCs, 3 lights,
  59 actors in the mock (old maps 66–68).
- `historic_runtime.py`: `CHAPTER_ORDER` / `HISTORIC_MAPS` /
  `AMBIENT_PATROLS` / `STEALTH_GUARDS` extended (PatronsMan added).
- `time_travel.py`: anchors A6–A10 + 5 micro-ripples
  (`saved_hypatia`, `saved_leonardo`, `saved_ada`, `saved_curie`,
  `saved_turing`).
- `game_state.py`: handoff map for H6–H10; `dialogue.py`: 10 new
  `CHOICE_EFFECTS` (same two flags); `puzzles.py`: 5 new puzzles
  (all solve — validator-checked); `collectibles.py`: 10 Echoes +
  10 notes; `lighting.py`: 5 new directional sun labels.
- `epilogue.py`: `HISTORIC_SAVE_FLAGS` / `HISTORIC_SAVE_NAMES` /
  `LIBRARY_LINES` 5 → 10 — JE.5 now reads all ten saves.
- `quest_beats.py`: the deepened labs/FAR missions (see below).

## Labs + FAR missions, deepened

Four quests went from quest-list stubs to 6 playable beats each
(+11 beats, 75 → 86 quest beats):

- **Q_LAB_POWER** (Downtown lab, 3 → 6): B4 The Backup (hold 10 s
  while the backup counts down), B5 The Server Room (collect the
  trial data), B6 Out in the Dark (report back). Hub consequence:
  the Downtown lab is dark in S3 — its windows stay black.
- **Q_LAB_GHOST** (ghost lab, 4 → 6): B5 The Prototype's Voice
  (dialogue with Witmore — tell him what it is, or warn him),
  B6 The Seam Closes (hold 5 s). Hub consequence: the ghost lab is
  gone from the hub — the seam alley is just an alley again.
- **Q_FAR_RADIO** (3 → 6): B4 The Broadcast, Live (hold 10 s),
  B5 The Patrol (hold 5 s while the patrol passes), B6 The City
  Hears (carry the tape to the safe house). Hub consequence: the
  radio is heard across the hub — the protest at the wall is louder.
- **Q_FAR_WALL** (3 → 6): B4 The Medics (checklist: reach both
  medics), B5 The Megaphone (dialogue — truth vs calm), B6 The
  Wall Holds (hold 10 s). Hub consequence: the protest survives
  into S3a.

Hub consequences are recorded in `quest_beats.HUB_CONSEQUENCES`
(validator-checked: every key is a real quest beat) and in each
beat's `on_done` line. The other two side labs (Q_LAB_HARBOR,
Q_LAB_CAMPUS) are still 2–3 beat chains and still flagged
invented / not Hunter-approved, same as before.

## Campaign totals after this sprint

- **522 beats** (intro 33, Trial 1 20, Trials 2–7 92, Josh 93,
  hub quests 104, anchors 33, historic 130, rescue 11, epilogue 6),
  **644 triggers**, **41 quests** (26 hub + 15 historic).
- **113 subtitled beats** (103 dialogue + 10 narration, JE.3 both),
  **108 VO beats / 217 lines** (103 dialogue + 5 barks, placeholders
  only — no recording exists).
- Journal: **42 Echoes / 10 Ledger / 31 journals / 38 conversations**.
- Mock: historic 926 actors (was 631), 0 failures; hub 499, intro
  288, josh 536, trials 425, anchors 312, design 111, trial1 617 —
  all 0 failures. Performance: 39 budget rows; historic stage
  926/1000 within budget (budget raised 700 → 1000, Nov 21, H11–H15).
  (Updated Nov 21, 2026 by the H11–H15 sprint; the H6–H10 numbers
  above are the totals after that sprint's own work, now superseded.)
- Playtime estimate (beat-count reasoning, not playtest): main
  story ~12–15 h, completionist ~20–25 h (was ~18–22 h — the ten
  historic quests and the deepened labs/FAR missions add ~2–3 h).

## Still needs Hunter on his laptop (unchanged)

Push all local commits from his laptop; build every map stage in
Unreal 5.8 + PIE playtests (`Docs/qa-playtest.md` — every case
still NOT RUN, including new HS-06); Fab downloads +
`MATERIAL_OVERRIDES`; MetaHuman / Echo car / weapon / spider /
elevator / `BP_RiversCar` / `BP_GetawayCar` / `BP_Convoy` assets;
MRQ presets for `LS_Intro_Funeral` / `LS_Josh_Elevator` /
`LS_Miami_Finale`; UMG dialogue widget. Decisions still open:
Trial 1 night vs 11 AM, design-doc Q1–Q10, Trials 2–7 target
approval, Miami High name, save-Ava/Isabella branching.
