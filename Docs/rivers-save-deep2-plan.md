# Rivers + save deepening 2 (Nov 21, 2026, sprint 9 of the second 10)

RV6 "The Last Order" (8 new Rivers interlude beats, Rivers 36 → 44)
plus four new save-system features in `game_state.py` (SAVE_VERSION
4 → 5). No new map, no new assets, no C++, no Unreal run — all data,
code, validators and docs, same as every sprint before it.

## RV6 "The Last Order" — after Josh ch. 17, S4, `L_Rivers_Office`

The portal jump happened, the lab is empty, and Rivers is left with
the city and the Squad. Same rules as RV1–RV5, validator-enforced
(`echo_validate._rivers`): a board-room decision, never a playable
killing; the disbanding is a signature, never a scene on the street;
the sweep itself is never staged, only the signature; no timeline
move, no micro-ripple, no fixed-point touch (`isabella_death`
absent from every Rivers effect).

| Beat | Mechanic | What happens |
|---|---|---|
| RV6B.1 The Office, After the Jump | objective | Walk to the desk. S4. The lab is empty, the city is still his. |
| RV6B.2 The Wall Map, One More Time | sight (3 s hold) | The wall map, marked up one more time — the crackdown districts, circled in red. |
| RV6B.3 Disband the Squad | dialogue, real choice | Disband them → `rivers_disbanded_squad`; keep them → `rivers_kept_squad`. |
| RV6B.4 The Posts | link puzzle | Match each remaining unit to its post (3 links). New `RIVERS_POSTS` / `RIVERS_POST_TASKS` in `puzzles.py`. The decoy is the loud option (march down the main street, where the city would see them); the plan is quiet, like RV1B.4. |
| RV6B.5 Tell Them the Truth | dialogue, real choice | Tell the city the truth → `rivers_told_truth`; keep the lie → `rivers_kept_lie`. |
| RV6B.6 The Crackdown, On the Wall | sight (3 s hold) | Reads `rivers_signed_crackdown` — the order RV5B.3 signed or delayed. |
| RV6B.7 Recording Five | collectible | `rivers_recording_5`, the fifth recording. |
| RV6B.8 Back to Josh | shift return | Back to ch. 17 on `L_Josh_Campus`. |

Wiring: `rivers_beats.py` (beats, triggers, DIALOGUE, BEAT_EFFECTS,
RECORDINGS, CHAPTERS/UNLOCKS/RETURN_MAP — RV6 unlocks at "17",
returns to "17"), `dialogue.py` CHOICE_EFFECTS +4, `puzzles.py`
(RV6B.4 link puzzle, solves offline, decoy rejected),
`lighting.py` BEAT_LIGHTS +3 (RV6B.2 office lamp, RV6B.5 board
lamp, RV6B.6 office lamp — same intensities as the RV5 set),
`vo_script.py` +2 beats / 4 lines (Rivers), `rivers_runtime.py`
(CHAPTER_ORDER + RV6, CHAPTER_NAMES + "The Last Order", recording
list + RV6B.7). All five new `rivers_*` flags are NG+ carry flags
(the `rivers_` prefix in `NGPLUS_CARRY_PREFIXES` — checked by
running the real `ngplus_carry_flags`, not by the exact list, which
does not hold rivers flags).

Office mock: 117 → 133 actors (8 triggers + 8 notes), per-map
budget raised 120 → 150 (hub precedent); stage budget was already
150, unchanged. `mock_run.py` `_rivers_checks` now pins 44 beats /
30 office beats (RV1 + RV2 + RV5 + RV6).

QA RV3-01–RV3-06 in `Docs/qa-playtest.md`, all NOT RUN.

## Save deepening 2 — four features, all in `game_state.py`

The save system lives in `game_state.py` (menu-side pieces in
`menus.py`); `game_state` is the arbiter and the menus delegate, so
the two can never drift — `echo_validate._save_deep` checks the
agreement instead of trusting either side alone. SAVE_VERSION 4 → 5.
A v4 save loads fine: a missing playtime means "unknown", never
corrupt (a missing checksum still means "legacy", never corrupt).

1. **Named save slots.** `SAVE_SLOTS = ("slot_1", "slot_2",
   "slot_3", "autosave")`, `SLOT_FILENAMES` maps each to
   `ECHO_save_slot1.json` / `slot2` / `slot3` / `autosave`.
   `save_to_slot(gs, slot, directory)` / `load_from_slot(slot,
   directory)` / `slot_summary_file(slot, directory)` live in
   `game_state.py`; `menus.py` delegates to them (its old local
   copies are gone). An unknown slot raises ValueError on both
   sides — the menu never silently writes a save to a made-up
   slot. An empty slot reads as None, never as a corrupt save.
   `slot_summary_file` reads the slot file and reports chapter,
   state, beats/quests done, Erased count, headache, playtime, and
   whether the file is a well-formed save (a corrupt file reports
   `valid: False` with its validation errors — the menu shows it
   as corrupt, it never loads it). `menus.slot_summary` now
   carries `playtime_seconds` too.

2. **Backup rotation.** `BACKUP_KEEP = 3`. `save()` now calls
   `rotate_backups(path)` before writing: `.bak1` → `.bak2` (the
   old `.bak2` is dropped), `.bak` → `.bak1`, the old save →
   `.bak`. `load()` falls back through `.bak`, `.bak1`, `.bak2`
   in order, and only starts fresh when all four files fail.
   A failed rotation never raises — the save still writes.

3. **Playtime tracking.** `GameState.playtime_seconds` (0.0 on a
   new save, "unknown" on a v4 save), `record_playtime(seconds)`
   adds a session's length — negative or non-numeric input is
   ignored, the total never goes backwards. Round-tripped in
   `to_dict` / `from_dict`, validated in `validate_save_dict`
   (a negative playtime fails validation), shown in the slot
   summary. The directors call `record_playtime()` on save; the
   value is wall-clock playtime the player accumulated, not an
   estimate.

4. **Rivers autosave checkpoints.** `AUTOSAVE_CHECKPOINTS_RIVERS`,
   one per interlude on its return beat (RV1B.7, RV2B.7, RV3B.7,
   RV4B.7, RV5B.8, RV6B.8). They are a separate dict because
   interlude chapters ("RV1".."RV6") are not campaign chapters
   and must never appear in CHAPTER_MAP or chapter select —
   `autosave_due()` checks both dicts, `autosave_points()` lists
   the campaign checkpoints first, then the interludes in order.

QA SV2-01–SV2-04 in `Docs/qa-playtest.md`, all NOT RUN.

## Totals after this sprint

- **44 Rivers beats** (36 + 8), 44 triggers, 5 recordings, 7
  dialogue beats, 5 puzzles, 10 Sight reads.
- **762 beats in the data** (718 campaign + 44 Rivers), **874
  triggers**, 166 dialogue beats / 336 options, **183 subtitled,
  171 VO beats / 343 lines** (all scripted, none recorded),
  **50 puzzles**, 309 distinct QA cases (all NOT RUN).
- Save v5. Office mock 133 actors (budget 150).

## What still needs the laptop

- Push the commit from his laptop; build the `rivers` stage in
  Unreal 5.8 + PIE playtests (RV3-01–RV3-06, SV2-01–SV2-04).
- The directors must call `available_choices` with `gs.far_trust`
  for the trust-gated FAR options (unchanged) and
  `record_playtime()` on save — the save-system side of that is
  code now, the in-editor call is a laptop step.
- VO recording (all 171 beats scripted, none recorded), the UMG
  save-slot screens (the slot contract is code; the widgets are
  not built), baked lighting, MetaHuman cast.
