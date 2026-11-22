# Rivers interludes RV1–RV7 — play as Rivers, memories only (Nov 22, 2026)

Full plan: `Docs/rivers-plan.md` (this file). Built Nov 21, 2026.
Hunter keeps asking to go deeper on the current sections, and the one
perspective the game never plays is Rivers' own. The intro (ch. P, 1–5)
is Rivers, but it is a straight line: gala, robbery, funeral, lab,
Trial 1. These four interludes are the other side of the story — the
decisions Josh only ever sees the consequences of.

## The seven interludes (52 beats, 52 triggers, 7 beats each — RV5, RV6 and RV7 have 8)

| # | Name | Unlock (Josh ch.) | Map / state | What happens |
|---|---|---|---|---|
| RV1 | The Founder | 8 | L_Rivers_Office / S2 | Rivers founds the Death Squad, gives the first order, briefs the first unit |
| RV2 | The City | 12 | L_Rivers_Office / S3 | Rivers rules Rivers' City — the wall, the ruling, the protest outside it |
| RV3 | The Ambush | 15 | L_Anchor_RobberyNight / S0 | The robbery night, from Rivers' side — staging the ambush in the garden, waiting |
| RV4 | The Letter | 19 | L_Intro_Lab / S5 | The lab, before the finale — the final recording, the letter to Isabella |
| RV5 | The Crackdown | 16 | L_Rivers_Office / S4 | Rivers reviews the crackdown orders — sign them, or hold them one more night |
| RV6 | The Last Order | 17 | L_Rivers_Office / S4 | Rivers disbands the Squad, or keeps them — and tells the city the truth, or keeps the lie |
| RV7 | The Ledger | 18 | L_Rivers_Office / S4 | Rivers burns the files, or keeps the ledger — the roster of names is the one file that must not survive |

Unlocks: an interlude unlocks once Josh has reached its unlock chapter
(`rivers_beats.UNLOCKS`, gated by `game_state.chapter_reached`) AND the
field rig exists (ch. 13b, `time_travel.travel_unlocked`) — the archive
is where Josh watches them. RV1/RV2 unlock at ch. 8/12, before the rig
is built, so they wait until 13b in practice. The return shift hands
back to the Josh chapter that unlocked the interlude, on its map
(RV1 → 8 / L_Josh_Riverside, RV2 → 12 / L_Josh_FAR, RV3 → 15 /
L_Josh_Campus, RV4 → 19 / L_Miami1989, RV5 → 16 / L_Josh_Campus,
RV6 → 17 / L_Josh_Campus, RV7 → 18 / L_Miami1989).

## What they are — and what they are not

- **Memories, not edits.** No timeline move, no micro-ripple, no
  fixed-point touch, no `gs.chapter` set (Josh stays on the unlock
  chapter). The validator enforces it: every `BEAT_EFFECTS` entry is
  a plain flag, and no effect mentions `isabella_death`.
- **The choices are real, and they are read later.** RV1B.3 give the
  order / hold it → `rivers_order_given` / `rivers_order_held`
  (RV2B.2 reads `rivers_order_given`); RV2B.2 sign / refuse the
  ruling → `rivers_signed_ruling` / `rivers_refused_ruling`; RV3B.4
  wait / go in → `rivers_waited` / `rivers_went_in`; RV4B.3 record /
  burn → `rivers_recorded_message` / `rivers_burned_letter`; RV5B.3
  sign / delay the crackdown → `rivers_signed_crackdown` /
  `rivers_delayed_crackdown` (RV5B.6 reads `rivers_signed_ruling`).
  The other flags (`rivers_order_held`, the ruling flags, the RV3/RV4
  flags, the RV5 flags, the four recording flags) are produced but not
  yet read — recorded for the epilogue lenses / save flavour, per the
  audit's "flags produced but never read" note. New Game+ keeps every
  `rivers_*` flag (`game_state.NGPLUS_CARRY_PREFIXES`).
- **RV3 does not stage the shot.** The shot is heard through the
  window and reported in the beat text (RV3B.6, hold 3 s), like
  Giuliano's death in H2 — never played, never a mechanic. Nothing
  here touches the `isabella_death` fixed point.
- **The founding is a board-room decision, not a playable killing.**
  No beat in this module has a combat trigger. The two stealth beats
  (RV2B.3 past the protest, RV3B.2 the robbers checking the street)
  reset to checkpoint on 100% suspicion, never death, per `combat.py`.
- **They do not decide any design-doc question.** RV4 ends before the
  suicide — the suicide is J19's cutscene, untouched here. Q1–Q10
  still open. Save-Ava/Isabella branching untouched.
- **The four recordings** (RV1B.6 / RV2B.6 / RV4B.6 / RV5B.7, flags
  `rivers_recording_1/2/3/4`, text in `rivers_beats.RECORDINGS`) are
  collectibles in this module, not in `collectibles.py` — they are
  Rivers' own words, and the journal already has 8 of his pages.

## Puzzles (all solve, offline-checked)

- RV1B.4 link: match each Death Squad unit to its task
  (`RIVERS_UNITS` / `RIVERS_UNIT_TASKS`; the decoy is the loud
  option — storm the front door — the plan is quiet).
- RV3B.5 pick: the signal the squad is waiting for (the window
  light; the horn is too loud, a shout warns the robbers).
- RV4B.4 order: the three lab steps, portal → anchor → return.
- RV5B.4 pick: the order the crackdown runs on (the curfew order;
  the sweep is a war, not an order, and a broadcast warns the
  targets first).

## Maps and geometry

- **One new map: `L_Rivers_Office`** (`rivers_levels.py`, greybox):
  4 districts (Office / Boardroom / Terrace / Hallway), 10 props
  (desk, wall map, boardroom table, terrace rail…), 3 NPC mannequins
  (Aide, Guard, Assistant), 4 lights (OfficeLamp, BoardLamp,
  TerraceMoon — directional — HallLamp). Mock rivers: **117 actors**,
  0 failures (22 TriggerBoxes, 22 Notes, 1 PlayerStart, 3 point
  lights, 1 directional). Stage budget 150.
- **RV3 reuses `L_Anchor_RobberyNight`** and **RV4 reuses
  `L_Intro_Lab`** — their geometry belongs to their own stages;
  the Rivers director reads trigger volumes from `rivers_beats.py`.
  **RV5 reuses the office** (`L_Rivers_Office`) — no new map.

## Systems touched (same pattern as the rescue beats)

`rivers_beats.py` (44 beats, 44 triggers, 7 dialogue, 5 puzzles),
`rivers_levels.py` (office greybox), `rivers_runtime.py` (PIE
director, Slate tick — same shape as `anchors_runtime.py`),
`game_state.chapter_reached()` (new helper), `dialogue.py`
(10 CHOICE_EFFECTS entries), `puzzles.py` (4 datasets + solve
checks), `patrols.py` (3 office patrols), `lighting.py`
(13 BEAT_LIGHTS entries + `TerraceMoon` directional),
`audio.py` (VO for the 5 dialogue beats + `L_Rivers_Office`
footstep surface), `accessibility.py` (subtitles for the 5 dialogue
beats + RV3B.6 narration), `performance.py` (office budget row +
rivers stage 117/150), `main.py` / `echo_build_all.py` /
`init_unreal.py` (`rivers` stage + director arming),
`mock_run.py` (`rivers` target), `echo_validate.py` (`_rivers` +
`_rivers_levels` + `_save_deep`), `audit6.py` (rivers in ALL_BEATS /
ALL_DIALOGUE, RV1–RV5 in NON_CHAPTER_MAP_CHAPTERS, rivers NOTE count
check). Sprint 9 of 10 also deepened the save system in
`game_state.py`: chapter select (`chapter_unlocked` /
`chapter_select_load`), NG+ carry-over (`NGPLUS_CARRY_PREFIXES`,
now including `rivers_*` and `saved_*`), autosave checkpoints
(`AUTOSAVE_CHECKPOINTS`, one per handoff), and a checksum guard
(`SAVE_VERSION` 4, `validate_save_dict`).

Counts after this tranche (the original Rivers tranche; the
current totals are in `Docs/game-systems.md`): **474 beats in the
data** (446 campaign + 28 rivers interludes — the audit's pinned 446
is the campaign total without the interludes, same as before);
**97 subtitled** (87 dialogue + 10 narration, JE.3 both),
**92 VO beats / 185 lines** (87 dialogue + 5 barks, placeholders
only). Mock: rivers 92, all other stages unchanged (trial1 617,
trials 425, anchors 312, historic 631, hub 444, all 492, ripple 729).

Counts after sprint 9 of 10 (RV5 + save deepening): **630 beats in
the data** (594 campaign + 36 rivers interludes), **146 subtitled**
(129 dialogue + 21 narration, 4 beats both), **134 VO beats / 269
lines** (129 dialogue + 5 barks, scripted, no recording). Mock:
rivers 117 actors, 0 failures.

## How to play it (Hunter's laptop)

`ECHO_STAGES=rivers` builds the office; then Play-In-Editor on
`L_Rivers_Office` (the rivers director is armed on editor start).
In the Output Log Python console:

```
D.start_chapter("RV1")          # unlock-gated: Josh ch. 8 + field rig
D.status()
D.choose("give_order") / D.choose("hold_order")
D.link("unit_alpha", "flank_west") / D.place(2) / D.pick("signal_window")
D.skip()
```

RV3 needs `L_Anchor_RobberyNight` loaded, RV4 needs `L_Intro_Lab`
loaded — build those stages first (`anchors`, `intro`).

## What still needs the laptop

- Push the commit from his laptop; build the `rivers` stage in
  Unreal 5.8 + PIE playtests (`Docs/qa-playtest.md` cases RV-01–RV-05,
  all NOT RUN).
- The office is greybox with mannequin NPCs — no MetaHuman cast, no
  real office assets (Fab / Megascans), no baked lighting.
- The UMG dialogue widget (console picks only, same as every other
  director); VO recording (placeholders only).

## Deepening 2 (Nov 21, 2026, sprint 9 of the second 10): RV6 "The Last Order"
## Deepening 3 (Nov 22, 2026, sprint 8 of the third 10): RV7 "The Ledger"

RV7 is the seventh interlude — 8 beats, after Josh ch. 18, in S4, on
`L_Rivers_Office` (no new map). Miami is next and the ledger is still
on the desk: burn the files, or keep the ledger. Same rules as
RV1–RV6, validator-enforced: a board-room decision only, never a
playable killing; the burning is a signature never a scene on the
street; the roster is a list of names, never a target; no timeline
move, no micro-ripple, no fixed-point touch, `isabella_death` absent.

- **RV7B.1 The Office, Before Miami** — objective, walk to the desk.
- **RV7B.2 The Wall Map, Last Time** — Timeline Sight, 3 s hold, the
  crackdown districts circled in red.
- **RV7B.3 Burn the Files** — dialogue, real choice: burn the files
  (`rivers_burned_files`) or keep the ledger (`rivers_kept_ledger`).
  Both flags are NG+ carry flags via the `rivers_` prefix.
- **RV7B.4 The Names** — pick puzzle, new `RIVERS_FILES` dataset:
  the Squad roster is the file that must not survive; the gala guest
  list (innocent names) and the Echo press release (already public)
  are the traps.
- **RV7B.5 The Window, One Last Time** — hold, 3 s of quiet.
- **RV7B.6 The Squad, On the Wall** — Timeline Sight, reads
  `rivers_disbanded_squad`, the order RV6B.3 gave or withheld.
- **RV7B.7 Recording Six** — collectible, `rivers_recording_6`,
  the sixth recording.
- **RV7B.8 Back to Josh** — return shift to ch. 18 on `L_Miami1989`.
  Rivers autosave checkpoint on the return beat, in the separate
  dict, so RV7 never leaks into CHAPTER_MAP or chapter select.

Save deepening 3 shipped in the same sprint (see
`Docs/rivers-save-deep3-plan.md`): slot labels, the quick slot, the
structured integrity report, SAVE_VERSION 5 → 6.


RV6 is the sixth interlude — 8 beats, after Josh ch. 17, in S4, on
`L_Rivers_Office` (no new map). The portal jump happened, the lab is
empty, and Rivers is left with the city and the Squad.

- **RV6B.1 The Office, After the Jump** — objective, walk to the desk.
- **RV6B.2 The Wall Map, One More Time** — Timeline Sight, 3 s hold,
  the crackdown districts circled in red.
- **RV6B.3 Disband the Squad** — dialogue, real choice: disband them
  (`rivers_disbanded_squad`) or keep them on the streets
  (`rivers_kept_squad`).
- **RV6B.4 The Posts** — link puzzle, new `RIVERS_POSTS` /
  `RIVERS_POST_TASKS`: match each remaining unit to its post. The
  decoy is the loud option (march down the main street, where the
  city would see them); the plan is quiet, like RV1B.4.
- **RV6B.5 Tell Them the Truth** — dialogue, real choice: tell the
  city the truth (`rivers_told_truth`) or keep the lie
  (`rivers_kept_lie`).
- **RV6B.6 The Crackdown, On the Wall** — Timeline Sight, reads
  `rivers_signed_crackdown` (the order RV5B.3 signed or delayed).
- **RV6B.7 Recording Five** — collectible, `rivers_recording_5`,
  the fifth recording.
- **RV6B.8 Back to Josh** — shift return to ch. 17 on
  `L_Josh_Campus`.

Same rules as RV1–RV5, validator-enforced: a board-room decision,
never a playable killing; the disbanding is a signature, never a
scene on the street; the sweep itself is never staged, only the
signature; no timeline move, no micro-ripple, no fixed-point touch
(`isabella_death` absent). All five new `rivers_*` flags are NG+
carry flags (the `rivers_` prefix). Office mock is now 133 actors
(117 + 8 triggers + 8 notes), budget raised 120 → 150 (hub
precedent). QA RV3-01–RV3-06 in `Docs/qa-playtest.md`, all NOT RUN.
Full plan: `Docs/rivers-save-deep2-plan.md`.
- Reading the rivers flags in the epilogue lenses is a future
  decision, not built here.
