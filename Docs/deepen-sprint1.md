# ECHO — Sprint 1 deepening record: intro (ch. P, 1–5) + Trial 1 (ch. 6)

Date: Nov 21, 2026. Status: built + validated offline, UNCOMMITTED (the
working tree also holds two sibling tranches' uncommitted work — see
"Coordination" below). Nothing pushed (same auth blocker as before).

## What was built

### Intro: 22 → 33 beats, 26 → 39 triggers (`intro_beats.py`)

| Beat | Chapter / map | Mechanic | Consequence |
|---|---|---|---|
| P01a The Press Pit | P / gala | walk; overheard press/board talk (Mara Voss, Lakemont Ledger; Ellis Marlow, board chair) | named gala life |
| P02a The Board Table | P / gala | dialogue | flag `board_announce_now` / `board_hold_release`, read by P04 |
| I01a The Driver's Warning | 1 / home | dialogue | flag `driver_warned` / `driver_dismissed`, read by R03 |
| I02a The Heels | 1 / home | hold 2 s ("heels") | the heel becomes the weapon (script p.3) |
| R01a The Call | 2 / home | dialogue | flag `police_told` / `police_held_back`, read by A02 |
| R02a The Mourners | 2 / funeral | dialogue | flag `promise_justice` / `promise_remember`, read by S02 |
| R03a The Tip Line | 2 / home | NEW puzzle (link): 3 callers → what they saw | the robbery was cased, not random |
| A02a The Back Window | 3 / killers' house | walk; the stash on the table | + free collectible C03 (cash roll) |
| T02a The Drawer | 4 / home | NEW puzzle (pick): the item that proves the tear worked | the torn edge glows |
| T03a The Walk to Harvard | 4 / home | walk-and-talk | Witmore names the cost |
| S01a The Crew | 5 / lab | dialogue | flag `crew_told_truth` / `crew_told_cover`, read by S02 |

Plus free lore L03 (Isabella's voicemail, bedroom). Every new dialogue
choice sets a real flag in the shared GameState (`dialogue.py` effects,
via `deepen.py` — see below); every flag is read by a later beat's
`reads_flags`, and the validator checks the producer comes before the
reader. Fixed outcomes are untouched: Isabella still dies, the assistant
is still caged, Rivers still kills the robbers.

### Trial 1: 12 → 20 beats, 21 → 29 triggers (`trial1_beats.py`)

B01a The Portal Dies · B02a Under the El · B03a The Beat Cop (Trial 1's
first real dialogue choice: nod / look away → `cop_nodded` / `cop_wary`,
read by B04) · B04a The Boy Waves · B05a The Shoe Shop · B07a The Stairwell
(hold 2 s; `T1_HOLD_SECONDS["stairs"] = 2.0`) · B08a The Photograph (NEW
puzzle, link 3 kept objects → what they prove) · B12a The Ledger, Changed
(the front page says something different now). B12a — not B12 — now closes
the slice and hands off to chapter 7 / L_Hub_Lakemont; B12's on_done is now
just the walk to the Lucky Star.

### Systems

- `trial1_runtime.py` now opens ChoiceSessions and PuzzleSessions, same
  pattern as the intro director: `D.choose(1)` / `D.choose("nod")`,
  `D.link("photo_cortaz", "knew_victim")`, `D.place()`, `D.pick()`,
  `D.hint()`, `D.puzzle()`. Status shows open choice/puzzle.
- `intro_runtime.py`: `HOLD_SECONDS["heels"] = 2.0`; PATROL_BEATS is now
  (spec, actor) pairs; P01a (gala_press → Press1) and S01a (lab crew →
  Priya/Owen) patrol. P01a's actor does not exist yet — the gala
  mannequins need the `INTRO.NPC.Press1` tag on the laptop; until then
  the patrol is a no-op.
- `patrols.py`: 10 new patrols (gala_press, gala_guest1/2, home_driver,
  funeral_mourner, lab_crew_priya/owen, t1_officer, t1_owner, t1_son).
  Waypoints reuse the new beats' trigger centres.
- `intro_levels.py`: 9 new props (Heels, Phone, Drawer, VoicemailMachine,
  MournerBench, CashRoll, BackWindow, CrewDesks) + 4 NPCs (Driver,
  AuntCelia, Priya, Owen).
- `lighting.py` (via `deepen.py`): 9 new intro beat-light entries. Trial 1
  has no beat-light hook (actor-based lights), gala beats have none
  (gala.py owns the gala lights) — both carry cues in `light_guide`.
- `visual_design.py`: 12 new dressing items (80 total).
- `accessibility.py`: speakers Marlow / Eddie / Okafor / Celia / Priya /
  Officer (+ colours), plus a "FAR" colour — the default quest speaker
  had none, which the sibling's 5 new quest dialogue beats exposed.
  `subtitle_for` / VO now cover `trial1_beats.DIALOGUE` (B03a).
- `audio.py`: VO placeholders now cover B03a too.

### Validation

- New: `Content/Python/echo_kit/deepen_validate.py` — the section for
  this sprint (intro 33/39, trial1 20/29, dialogue picks + flags +
  reads_flags chain, 3 puzzles solved right/wrong, patrols in bounds,
  merged lighting, subtitles/VO, dressing 80). It runs
  `echo_validate.main()` FIRST as the whole-tree check.
- `intro_validate.py`: passes (33 beats, 39 triggers, 26 quests,
  10 states). Allowed holds now include "heels".
- `deepen_validate.py`: PASSES (exit 0).
- `mock_run.py intro` 288 actors, 0 failures; `trial1` 617 actors
  (29 triggers, 20 notes), 0 failures; `all`/`ripple`/`hub`/`trials`/
  `anchors`/`josh`/`design` all 0 failures.
- `echo_validate.py` standalone: FAILED (4) — 3 lines are this sprint's
  known-stale `_trial1` count check (expects 12 beats, now 20), and 1 is
  the sibling's stale hard-coded subtitled-beats count (40; now 53 and
  moving as the siblings add dialogue beats). See "Left for the merge".

## Coordination — why `deepen.py` exists

Two sibling tranches are running in parallel in this tree (NPC AI / FAR
missions / QA; historic time-travel side quests). When this sprint
started the tree was clean; the siblings then modified `dialogue.py`,
`puzzles.py`, `lighting.py`, `echo_validate.py`, `game_state.py`,
`quests.py`, `quest_beats.py`, `time_travel.py`, `collectibles.py`,
`main.py`, `echo_build_all.py`, `init_unreal.py` (plus new files
`historic_beats.py`, `historic_levels.py`, `historic_runtime.py`,
`npc_ai.py`, `ambient.py`, and later `anchors_beats.py`,
`quest_runtime.py`, `mock_run.py`, `COOPER_BUILD_NOTES.md`,
`Docs/game-systems.md`). Per the sprint's coordination rule, no
sibling-dirty file was edited after that point. The registrations this
sprint needs in the shared systems therefore live in the NEW file
`Content/Python/echo_kit/deepen.py` (12 choice effects, 3 puzzle
datasets, 9 beat-light entries) and are merged by `deepen.register()`,
called at import by `intro_runtime.py` and `trial1_runtime.py`. The
merge is idempotent and raises on a real key collision. `deepen.py`
also documents the move-back: once the sibling tranches land, move the
entries into dialogue.py / puzzles.py / lighting.py proper and delete
`deepen.py` + the merge calls; `deepen_validate.py` verifies the move.

Files this sprint edited that were clean at the time (and are still
only this sprint's changes in the diff): `intro_beats.py`,
`trial1_beats.py`, `intro_runtime.py`, `trial1_runtime.py`,
`intro_levels.py`, `intro_validate.py`, `patrols.py`, `settings.py`,
`accessibility.py`, `audio.py`, `visual_design.py`,
`Docs/intro-plan.md`, `Docs/trial1-plan.md`. New files: `deepen.py`,
`deepen_validate.py`, this doc.

One deliberate cross-tranche touch: `accessibility.py` gained a "FAR"
subtitle colour. The sibling's 5 new quest dialogue beats
(Q_S0_TIPLINE.B1, Q_S0_WITMORE.B3, Q_S0_INVESTOR.B2, Q_S1A_FAMILIES.B2,
Q_S3_CARAVAN.B2) have no SPEAKERS entry, so they fall back to the
default quest speaker "FAR", which had no colour and failed
validation. The colour (same gold as FAR Leader/Commander) fixes the
validator without presuming speakers for the sibling's beats.

## Left for the merge (parent / sibling tranches)

1. `echo_validate.py` `_trial1`: expect 20 beats
   `['B01','B01a','B02','B02a','B03','B03a','B04','B04a','B05','B05a','B06',
   'B07','B07a','B08','B08a','B09','B10','B11','B12','B12a']`, last beat
   B12a, B12a closes the slice. (`deepen_validate.py` already checks all
   of this; the fix is only the stale hard-code in echo_validate.)
2. `echo_validate.py` `_dialogue`: pass `trial1_dialogue=TB.DIALOGUE`
   (its `validate_dialogue` already accepts the parameter — the sibling
   added it) so B03a's effects are checked there too. And `_accessibility`:
   the hard-coded subtitled-beats count (40) is stale — it was 51, then
   53 within one hour as the siblings add dialogue beats; replace with
   the live count or drop the hard-code.
3. Move `deepen.py`'s registrations into dialogue.py / puzzles.py /
   lighting.py and delete `deepen.py` (+ the `DP.register()` calls in the
   two directors). Verify with `deepen_validate.py`.
4. Laptop: tag a gala mannequin `INTRO.NPC.Press1` (press pit) so the
   P01a patrol has an actor; play-test the new beats in PIE (P02a, I01a,
   R01a, R02a, S01a, B03a choices; R03a, T02a, B08a puzzles; B07a hold;
   B12a handoff).

## NOT decided here

T1_LOOK stays "night". Design-doc Q1–Q10 open. Miami High name,
save-Ava/Isabella branching untouched. No new chapters, no new targets:
the tip-line callers, the drawer items, Cortaz's kept objects, the
squad's sedan — all invented witnesses/props for the beats, never real
people. The historic-quests tranche's H-beats and the NPC AI tranche's
new quests were not touched.
