# ECHO — QA audit, Sprint 6 (Nov 21, 2026)

Polish / QA consistency audit of the whole campaign as it stands after
Sprints 1–5. Read-only: nothing in this sprint edits a shared file. The
checker is `Content/Python/echo_kit/audit6.py`; this doc is its report.

## How to run it

```bash
python3 Content/Python/echo_kit/audit6.py   # from Content/Python/echo_kit/
python3 -m echo_kit.audit6                  # from Content/Python/
```

Exit 0 = no FIX / BLOCKER findings. Exit 1 = fix-needed findings exist.
This run: **exit 1 — 40 findings (22 FIX, 18 NOTE, 0 BLOCKER)**.

The checker loads the beat / puzzle / dialogue / quest / collectible data,
calls the `deepen` / `deepen3` / `deepen4` / `systems_deep` `register()`
merges in memory only (idempotent, no file writes), runs the full handoff
chain live on fresh `GameState` objects, and compares measured counts
against the numbers the docs claim. It does not run Unreal, does not
build levels, and does not touch the working tree.

## Verified counts (measured this session)

| What | Measured | Claimed | Verdict |
|---|---|---|---|
| Campaign beats | **389** — intro 33, Trial 1 20, Trials 2–7 74, Josh 93, hub quests 75, anchors 33, historic 50, rescue 11 | 389 (`Docs/deepen-sprint4.md`, `Docs/game-systems.md:418`) | PASS |
| Triggers | **490** — intro 39, Trial 1 29, trials 81, josh 124, anchors 36, historic 60, quests 121 | 39 intro (`Docs/intro-plan.md`) | PASS |
| Quests | **31** (26 hub + 5 historic) | 31 | PASS |
| Chapters in `CHAPTER_MAP` | **31** | 31 (`Docs/qa-playtest.md:18` lists the same 31) | PASS |
| Dialogue beats / options | **75 beats, 154 options**; 57 options set a flag | — | PASS (see §4) |
| Puzzles | **20** — 10 link, 7 pick, 3 order; all solvable | 20 (13 base + 3 + 3 + 1 deepen) | PASS |
| Subtitled beats | **73** (64 dialogue + 10 narration, JE.3 both) | 73 (`Docs/game-systems.md:585`) | PASS |
| VO beats / lines | **64 beats, 132 lines**, all placeholders | 62 / 128 in three places — STALE, see F-13–F-15, F-22 | FIX |
| Journal viewer | **23 Echoes / 10 Ledger / 14 journals / 30 conversations** | 12 / 10 / 8 / 30 (`Docs/game-systems.md:503`) — STALE, see F-16 | FIX |
| Collectibles defined | **28 Echoes, 19 journals/notes, 10 Ledger, 30 conversations** | — | 5 Echoes + 5 notes missing from the Journal, see F-01–F-02 |
| Mock actors (this session) | intro 288, hub 409, josh 536, trials 425, anchors 312, historic 336, design 23, trial1 617, all 492 — 0 failures each | STAGE_ACTORS pins intro/hub/josh/trials/anchors/all; historic + trial1 unpinned, design pinned 111 — see F-05–F-10 | FIX |
| FULL_LADDER | S0 → S1 → S1a → S1b → S2 → S2a → S3 → S3a → S4 → S5, contiguous | as claimed | PASS |
| Banned brands in player-facing text | **0 hits** in 2,131 scanned strings | never ship | PASS |
| Real-person names in hub / Sprint 4–5 text | **0 hits** | historic figures only in historic quests | PASS |

## Per-section findings

### §1 Counts — PASS

389 beats verified by direct count of the beat tables. The 370 total in
`COOPER_BUILD_NOTES.md` §17 is superseded by Sprint 4 (389); the notes
file has no §20 for Sprints 4–5 — see N-18, it is a missing section in a
dated log, not a wrong line.

### §2 Duplicate ids — PASS (with 6 known-pattern notes)

- No duplicate beat ids across all 8 beat modules (389 unique).
- No duplicate trigger ids across modules (490 unique).
- No duplicate collectible / conversation ids across the 10 lists
  (12 / 8 / 10 / 30 / 5 / 3 / 6 / 3 / 5 / 5).
- Normalised dialogue choice ids are unique everywhere. Six beats share
  a *tone tag* across options (P02 `hopeful`, P04 `driven`, P05 `tender`,
  R02 `grief`, T03 `hope`, S02 `cold`) — the known pattern from
  `COOPER_BUILD_NOTES.md` §9, resolved by the `<beat>.<n>` fallback in
  `dialogue.normalize_choices`. See N-01–N-06. Not a bug.

### §3 Triggers — PASS (with 2 notes)

- All 389 beat triggers resolve to their module's `TRIGGERS` dict and
  name their own beat. All checklist entries in `CHECKLIST` /
  `CHECKLISTS` resolve (intro `CHECKLISTS` is label strings, not
  trigger refs — the checker handles both shapes).
- Two shift triggers carry no `'to'` destination — by design, see
  N-07–N-08: `TRG_S04_Portal` (portal = level change via the handoff)
  and `TRG_SHIFT_SnapBack` (snap-back = `settings.py` shift centre).
  Only the quest runtime teleports on `extra["to"]`
  (`quest_runtime.py:381`), and it only reads quest triggers. The two
  shapes should be documented once so the next reader does not
  "fix" them.

### §4 Dialogue flags / choices — PASS (with notes)

- Every flag a beat reads in `reads_flags` is produced by some
  `CHOICE_EFFECTS` / `BEAT_EFFECTS` entry. Every `CHOICE_EFFECTS` key
  matches a real dialogue option (via `normalize_choices`).
- 75 dialogue beats, 154 options, 57 with an effect: 27 beats have an
  effect on every option, 2 are mixed (R1B.2, R2B.2 — `warn` sets a
  flag, `silent` does not; by design, the silent path rescues but
  nobody remembers), 46 are tone-only (no option sets a flag — by
  design; full list in the checker output).
- 24 flags are produced but never read by any beat (N-09): the two
  branch flags (`convoy_ambush` / `convoy_sabotage`,
  `caravan_took_supplies` / `caravan_let_pass`), the Squad-knowledge
  flags (`squad_knows_josh` / `squad_blind` — still open, see
  `COOPER_BUILD_NOTES.md` §16), the warn flags (`warned_scholar` /
  `warned_camp` / `warned_lorenzo` / `warned_shopkeeper`), the
  micro-ripple receipt flags (`inkstone_library`, `ryoma_letter_copy`,
  `circle_rubbing_library`, `kept_inkstone`, `left_*`, `met_imhotep`),
  the Echo flags (`echo_medici_coin`, `echo_chicago_photo`,
  `echo_archimedes_mirror`), `keycard_2010`, `knife_standoff_survived`,
  `distraction_far_first` / `distraction_protest_now`. Recorded for
  later chapters / save flavour. Two of these contradict their own
  doc line: the notes say the convoy choice is "read by later
  chapters" and the caravan choice is "the game's second real branch"
  — nothing reads either flag yet. If a later chapter is meant to
  read them, that chapter does not exist yet; if not, the doc line
  should say "recorded for a future chapter".
- J19.2 has no choice effect, as designed (design-doc Q1: recorded
  only). No dialogue beat lacks a `DIALOGUE` entry and no `DIALOGUE`
  entry belongs to a non-dialogue beat.

### §5 Puzzles — PASS

All 20 puzzles have a dataset of the right type and a beat that exists.
All 10 link datasets: every left-side answer exists on the right side
(right sides may carry one decoy). All 7 pick datasets: exactly one
correct item each (S03 Cortaz, T3B.4 donations, J17.3 1992, A4B.5
names, H4B.7 steps, T02a torn_edge, T2B.5a golden_lantern). All 3
order datasets: unique step ids. No puzzle is unsolvable or mismatched.

### §6 Chapter handoffs — PASS (with 5 entry-state notes)

The canonical walk (same order as `echo_validate._trials_handoffs`)
runs live on a fresh `GameState` and lands on every expected chapter,
state and map, ending ch. E / S5; the FULL_LADDER is contiguous and
every step's chapter is in `CHAPTER_MAP`; anchors / historic quests
never move the chapter or the timeline (verified for A2/A3/A4/H1–H5,
including the pre-13b raise). Beat chapters outside `CHAPTER_MAP` are
exactly the anchor / historic chapters, as designed.

Five landings differ from the `CHAPTER_MAP` entry state (N-13–N-17).
`CHAPTER_MAP` states are the *no-detour* entry states and the save
stores `timeline_sid` separately, so this is not corruption — but a
fresh chapter-select load at those chapters would start at the entry
state, not the state the campaign actually arrives in:

| Chapter | Campaign arrives in | `CHAPTER_MAP` says |
|---|---|---|
| 7 (via Trials 2/3) | S1b | S1 |
| T4 | S1b in the bare chain* | S2 |
| 11b (via Trial 4) | S2a | S2 |
| 13c (via Trial 6) | S3a | S3 |
| 15 (via Trial 7) | S4 | S3a |

\* The T4 row is partly a chain artefact: the S1b → S2 live ripple
happens during ch. 7–8 play (`FULL_LADDER` step), which the handoff
chain skips, so the bare chain enters T4 in S1b. The other four rows
are the real detour-arrival pattern, already established in §12 for
ch. 15. Either document the pattern once in `game_state.py` or decide
that chapter select should restore the save's `timeline_sid` for a
chapter reached via a detour.

### §7 Collectibles — 2 FIX

F-01 and F-02 below. Everything else passes: ids unique, states valid,
maps known, conversations match the Journal exactly.

### §8 Subtitles / VO — 2 FIX

F-03 and F-04 below. The 11 missing beats are exactly the historic
dialogue beats. All 132 VO lines are marked placeholder; no recording
is claimed anywhere.

### §9 Banned brands / real people — PASS

0 banned-brand hits across 2,131 player-facing strings (beat names /
objectives / `on_start` / `on_done`, dialogue text + responses,
collectible titles + texts, quest summaries / objectives / rewards,
choice followups, Sprint 4/5 encounter / set-piece / route notes).
The only hits for the ban terms in the tree are the validators' own
ban lists and docs describing the rule ("none of that ships") — not
player-facing text. 0 real-person hits in hub NPCs / conversation
speakers / hub collectibles / Sprint 4–5 text. Script figures (Khan
flash J08.4, Capone anchor, Hitler flash in the ladder labels) are
the design doc's own material and out of scope for this check; the
Khan rule is enforced by the validator's banned-phrase check.

### §10 Performance — 6 FIX

F-05–F-10 below. Everything else passes: pinned stages match the
mock counts measured this session (intro 288, hub 409, josh 536,
trials 425, anchors 312, all 492).

### §11 Systems-deep — 3 FIX

F-11–F-13 below (the three pending merges from
`Docs/systems-deep-plan.md` §7). The deep content itself is clean:
all 10 encounters name real beats / maps / chapters, all 7 routes are
in bounds with valid node kinds and non-negative grip costs, all 5
set pieces have time-ordered events with valid kinds, all 5 music cues
name real trigger/end beats, all 10 chapter-select rules and all 6
journal notes name real beats, all 5 `VO_DEEP` beats exist, and
`register()` is idempotent (verified by calling it twice).

### §12 Quests — PASS

All 31 quests have playable beats (hub quests via `QB.quest_beats`,
historic via `HB.beats_for`, 10 beats each), all `available_in`
states are real states, the FAR trust gate quests (posters / radio /
wall) are present with beats, and the two invented side labs
(`Q_LAB_HARBOR`, `Q_LAB_CAMPUS`) are still flagged `"invented": True`.

### §13 Doc counts — 9 FIX

F-14–F-22 below. The current numbers pass wherever they were updated
(`Docs/deepen-sprint4.md` 389, `Docs/game-systems.md:418` 389,
`:585` 73 subtitles, `Docs/intro-plan.md` 33/39,
`Docs/systems-deep-plan.md` §1). The failures are all stale figures
that a later sprint moved and nobody re-pinned.

## Ranked fix list

No blockers. Ranked by player impact, then by how cheap the fix is.

### 1. Historic collectibles are invisible in the Journal (F-01, F-02)

The 5 historic Echoes and 5 historic field notes exist in
`collectibles.py` (`HISTORIC_ECHOES`, line 138; `HISTORIC_NOTES`,
line 152), are findable through `find_echo` / `journal()`, and are
validated — but `menus.journal_pages()` (`menus.py:336-361`) never
includes them, so a player who finds one sees nothing in the Journal.

- **F-01** — `Content/Python/echo_kit/menus.py:338-339` — the echoes
  list is `CX.ECHOES + CX.HUB_ECHOES + CX.DEEPEN4_ECHOES`. Proposed
  fix: append `CX.HISTORIC_ECHOES` (journal then shows 28 Echoes).
- **F-02** — `Content/Python/echo_kit/menus.py:345-353` — the journals
  list is `CX.JOURNALS + CX.HUB_JOURNALS + CX.ANCHOR_NOTES`. Proposed
  fix: append `CX.HISTORIC_NOTES` (journal then shows 19 journals).
  Note the flag convention for the new rows before wiring: Echoes use
  `echo_<id>`, anchor notes use `note_<id>`; check what flag
  `read_historic_note` / `find_echo` actually sets for a historic note
  (`collectibles.py:183-208`) and match it, or the new rows will show
  as unfound forever.

### 2. Historic dialogue has no subtitles or VO (F-03, F-04)

Known gap since §17, still open. All 11 historic dialogue beats are
missing from both systems because neither source table includes
`HB.DIALOGUE`.

- **F-03** — `Content/Python/echo_kit/accessibility.py:283-293` —
  `all_subtitled_beats()` unions `IB / QB / JB / TRB / AB / RB / T1B`
  `.DIALOGUE` plus `NARRATION`, never `HB.DIALOGUE`. Proposed fix:
  add `HB.DIALOGUE` to the union (subtitled 73 → 84; the §15-era
  "40 beats" line in `Docs/audio-menus-accessibility.md:105` then
  needs the same update, see F-21).
- **F-04** — `Content/Python/echo_kit/audio.py:411-441` —
  `vo_lines()` builds from the same 7 tables, never `HB.DIALOGUE`.
  Proposed fix: add the `HB.DIALOGUE` loop with the
  `"tag_text_response"` order (VO 64 beats / 132 lines → 75 / ~154
  lines; the exact line count follows from the 11 beats' options).

### 3. Sprint 5 merges still pending (F-11, F-12, F-13)

All three are one-line edits named in `Docs/systems-deep-plan.md`
§7 (lines 147-185), verified still absent by source search. Until
they land, Sprint 5 content exists in data but is unreachable in the
UI.

- **F-11** — `Content/Python/echo_kit/audio.py:411-441` — add the
  9th source loop over `VO_DEEP` in `vo_lines()` (5 beats, 7 lines).
- **F-12** — `Content/Python/echo_kit/menus.py:336-361` — add a 6th
  section to `journal_pages()` reading `JOURNAL_DEEP` (found =
  `fieldnote_<id>` in `gs.flags`).
- **F-13** — `Content/Python/echo_kit/menus.py` — chapter select:
  when a chapter row is opened, consult `CHAPTER_SELECT_DEEP` and
  list its encounters whose `unlock_beat` is in `gs.beats`. (Note:
  the H3 / A4 rules unlock in the historic / anchors directors, not
  chapter select — the rules say so.)

### 4. Performance bookkeeping (F-05–F-10)

- **F-05** — `Content/Python/echo_kit/performance.py:85-86` —
  `STAGE_ACTORS` has no `historic` entry (mock measured 336 actors
  this session). Proposed fix: add `"historic": 336` and a
  `"historic": <budget>` row to `STAGE_BUDGETS`.
- **F-06** — same lines — `STAGE_ACTORS` has no `trial1` entry (mock
  measured 617 actors this session). Proposed fix: add
  `"trial1": 617` and a budget.
- **F-07** — same lines — `STAGE_ACTORS["design"]` is 111 but
  `mock_run.py design` spawns 23 actors. The 111 counts 88 dressing
  items + 23 cameras, i.e. design *elements*, not spawned actors.
  Proposed fix: pick one definition and pin it in both places
  (either `design: 23` spawned actors, or rename the pinned figure
  to design elements and stop comparing it to the mock).
- **F-08** — `Content/Python/echo_kit/performance.py:34-84` —
  `MAP_BUDGET` has no rows for the 5 `L_Historic_*` maps (the §17
  known gap, still open). Proposed fix: add 5 rows with the measured
  per-map counts — and move the pin in
  `Content/Python/echo_kit/echo_validate.py:1732`
  (`len(PF.MAP_BUDGET) == 23`) to 28 at the same time, or the
  validator will fail on the fix.
- **F-09** — `Content/Python/echo_kit/performance.py:45-46` — the
  `L_Trial1_Riverside2008` row still says "Unmeasured offline (Trial
  1 slice; no mock target of its own)". Proposed fix: replace the
  note — `mock_run.py trial1` exists and measured 617 actors this
  session (same staleness as F-06; fix together).
- **F-10** — same row — the Trial 1 mock spawns 617 actors against a
  300 budget. Proposed fix: raise the budget (hub precedent: 300 →
  450) or split the count; do not lower the mock count by hand.

### 5. Stale numbers in the docs (F-14–F-22)

All verified against the measured counts in the table above. None of
these affect the game; they affect the next person trusting the docs.

- **F-14** — `Docs/game-systems.md:395-396` — "71 subtitled beats,
  62 VO beats". Measured 73 / 64. Fix: 73 subtitled, 64 VO beats.
- **F-15** — `Docs/game-systems.md:570` — "VO placeholders for all
  62 dialogue beats". Measured 64. Fix: 64 (75 once F-04 lands).
- **F-16** — `Docs/game-systems.md:503` — journal totals "12 Echoes
  / 10 Ledger pages / 8 journals / 30 conversations". The Journal
  now shows 23 / 10 / 14 / 30 (28 / 19 once F-01–F-02 land). Fix the
  line to the current totals.
- **F-17** — `Docs/qa-playtest.md:18` — "370 beats total — intro 33,
  Trial 1 20, Trials 2–7 74, Josh arc 93, hub quests 75, anchors 24,
  historic 40, rescue 11". Measured 389; anchors 33; historic 50.
- **F-18** — `Docs/qa-playtest.md:104` — section header "Anchors
  (A2/A3/A4) — 24 beats, 3 maps". Measured 33 beats, 5 maps
  (3 anchor + 2 rescue). The test cases under it are still valid;
  only the header count is stale.
- **F-19** — `Docs/qa-playtest.md:113` — section header "Historic
  quests (H1–H5) — 40 beats, 5 maps". Measured 50 beats.
- **F-20** — `Docs/qa-playtest.md:193` — "the Sprint 3 dialogue
  beats ARE covered (71 subtitled, 62 VO) — only the historic five
  are missing". Two errors: the totals are now 73 / 64, and it is
  not "the historic five" — it is 11 historic *dialogue beats*
  (5 quests). Fix both halves.
- **F-21** — `Docs/audio-menus-accessibility.md:105` — "Subtitles —
  40 beats: all 31 dialogue beats". Measured 73 subtitled / 75
  dialogue beats. (This is the §15-era figure, never re-pinned.)
- **F-22** — `Content/Python/echo_kit/editor_tools.py:122` —
  checklist step "VO covers 62 beats". Measured 64. Fix: 64
  (75 once F-04 lands).

## Notes (no fix required, recorded for the record)

- **N-01–N-06** — Shared tone tags (P02/P04/P05/R02/T03/S02) —
  known pattern, `normalize_choices` fallback. No action.
- **N-07–N-08** — Shift triggers `TRG_S04_Portal` and
  `TRG_SHIFT_SnapBack` have no `'to'` — by design (handoff /
  settings centre). Document the two shift flavours once so nobody
  "fixes" them.
- **N-09** — 24 produced-but-never-read flags (see §4). Two doc
  lines over-claim their future: the convoy flags ("read by later
  chapters") and the caravan flags ("second real branch") are read
  by nothing yet. Either a future chapter reads them or the lines
  should say so.
- **N-10** — 46 tone-only dialogue beats (full list in the checker
  output). By design.
- **N-11–N-12** — R1B.2 / R2B.2 are mixed (warn sets a flag, silent
  does not). By design (rescue plan: silent rescues, nobody
  remembers).
- **N-13–N-17** — Chapter-select entry states vs detour arrivals
  (ch. 7 / T4 / 11b / 13c / 15). See §6 table. Document the pattern
  once in `game_state.py`, or decide chapter select restores the
  save's `timeline_sid`.
- **N-18** — `COOPER_BUILD_NOTES.md` has no section for Sprints 4–5;
  its latest total (370, §17) is superseded by
  `Docs/deepen-sprint4.md` (389). Dated log, so a missing section,
  not a wrong line — but the parent's reconcile should add the
  section, since the file is the first thing a new sprint reads.

## What is now verified (vs what still needs Hunter in Unreal)

Verified offline by this audit (plus the passing validators):
`echo_validate.py`, `intro_validate.py`, `deepen_validate.py`,
`deepen3_validate.py`, `deepen4_validate.py`,
`hub_life_validate.py`, `systems_deep_validate.py` all pass, and
`mock_run.py` reports 0 failures on every target (intro 288, hub
409, josh 536, trials 425, anchors 312, historic 336, design 23,
trial1 617, all 492). On top of that, this audit independently
re-verified: 389 unique beats / 490 unique triggers / 0 duplicate
collectible ids; every trigger and checklist entry resolves; every
read flag is produced; all 20 puzzles are solvable; the full
handoff chain walks end to end in the shared save (P → 6 → 7 → 6b →
6c → 7 → T4 → 11b → T5 → 12 → T6 → 13c → T7 → 15 → 18 → E) and the
FULL_LADDER is contiguous; anchors never move the chapter; the
Journal, subtitles and VO counts are measured, not claimed; no
banned brand or out-of-scope real-person name appears in any
player-facing string.

Still needs Hunter on his laptop (Unreal Editor 5.8, nothing here
claims otherwise):
- Everything in `Docs/qa-playtest.md` — every case is still NOT RUN:
  build each stage (`ECHO_STAGES=intro/hub/josh/trials/anchors/
  historic/design`), Play-In-Editor, drive the directors from the
  Output Log console.
- The fixes above (F-01–F-13) are one-line data/code edits plus doc
  re-pins; they are verifiable offline the same way, but the
  *feel* of the Journal with 28 Echoes, the historic subtitles in
  play, and the Sprint 5 encounter replays can only be judged in
  the editor.
- The standing laptop list is unchanged: 4 NPC Blueprints, 4 hub
  mannequins, MetaHuman cast, Echo car / weapon / spider / elevator
  / `BP_RiversCar` / `BP_GetawayCar` / `BP_Convoy` assets, 7 UMG
  widgets, 6 audio Blueprints + the 3 OGG imports, VO recording,
  MRQ presets, gala + Trial 1 actor counts measured in the editor
  (the mock says 617 for Trial 1; the editor is the arbiter), push
  + playtest. All commits local only; nothing was pushed from here.

## What this sprint could NOT do

- No Unreal Editor run, no Play-In-Editor session, no in-engine
  screenshots — this VM cannot run Unreal. The validators passing
  is not a playtest, and nothing in this report should be read as
  one.
- No shared-file edits, per the sprint rules — every inconsistency
  above is reported with file + line + proposed fix for the parent
  to reconcile, not fixed in place. That includes the doc numbers:
  this report corrects nothing in the docs themselves.
- No new content decisions: T1_LOOK stays `"night"`, design-doc
  Q1–Q10 stay open, the Miami High name is untouched, save-Ava /
  save-Isabella branching is untouched, no new chapters / targets /
  real people, no fixed point added or bent, the Khan flash stays
  non-playable, no 1939 Germany content.
- No live counts were re-measured for the gala map (no mock target)
  or for per-map actor counts inside a stage (the mock reports stage
  totals only) — the Trial 1 617 and historic 336 figures are stage
  totals, and the per-map rows in `MAP_BUDGET` for the historic maps
  will need the editor or a per-map mock split before they can be
  pinned as measured.

## Appendix — findings verified by hand (not just by the checker)

1. Historic Echoes / notes missing from the Journal: ran
   `menus.journal_pages(GameState())` directly — 23 Echoes, 14
   journals; the 5 `HISTORIC_ECHOES` and 5 `HISTORIC_NOTES` are
   absent, while `find_echo` / `journal()` in `collectibles.py`
   do find them.
2. VO 64 beats / 132 lines vs the docs' 62 / 128: ran
   `audio.vo_lines()` directly; the +2 beats / +4 lines are the
   Sprint 4 dialogue beats A2B.7c and A4B.7b (the other three new
   Sprint 4 dialogue beats are historic, so they are also the ones
   missing from VO).
3. Trial 1 mock 617 vs budget 300 + stale note: ran
   `mock_run.py trial1` (617 actors, 0 failures) and read
   `performance.py:45-46` (note still says "Unmeasured offline ...
   no mock target of its own") and `:85-86` (no `trial1` key in
   `STAGE_ACTORS`).
4. 11 historic dialogue beats missing subtitles + VO: ran
   `accessibility.all_subtitled_beats()` (73) and `vo_lines()`
   (64) against the 75 dialogue beats; the missing 11 are exactly
   `HB.DIALOGUE` — both functions' source loops list the same 7
   tables and never `HB` (`accessibility.py:292`,
   `audio.py:424-430`).
5. Sprint 5 merges pending: grepped `audio.py` and `menus.py` for
   `VO_DEEP` / `JOURNAL_DEEP` / `CHAPTER_SELECT_DEEP` — no hits;
   the merge instructions are `Docs/systems-deep-plan.md:147-185`.
6. Doc staleness: every F-14–F-22 claim was read at its cited
   line and compared to the measured count in the table above
   (e.g. `Docs/qa-playtest.md:18` still says 370 / anchors 24 /
   historic 40; `Docs/game-systems.md:395-396` still says 71 / 62).
7. The two shift triggers: read `IB.TRIGGERS['TRG_S04_Portal']`
   and `TB.TRIGGERS['TRG_SHIFT_SnapBack']` — both have empty /
   delay-only extras — and confirmed no director reads `["to"]`
   on them (`quest_runtime.py:381` is the only `["to"]` read, and
   only for quest triggers), so the missing `'to'` is a shape
   note, not a bug.
