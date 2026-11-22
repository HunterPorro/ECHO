# Epilogue + New Game+ plan

The ending is not a cutscene. It is a walk through the city Josh
saved, and it reads the save instead of rewriting it.

## The walk (ch. E, S5, `L_Josh_Riverside`)

Six beats, JE.4–JE.9, on the Riverside map the finale already uses.
The walk is driven by the josh director after JE.3 — a laptop step
not yet wired (see "Laptop work" below). The walk never changes the
ending; it only shows it.

| Beat | Moment | Reads |
| --- | --- | --- |
| JE.4 | The Bodega, Restored | — |
| JE.5 | The Library Remembers | the 30 historic save flags; one line per figure saved |
| JE.6 | The Wall Comes Down | — |
| JE.7 | The Memorial | the Erased log |
| JE.8 | The Known Face | `squad_knows_josh` vs default — dialogue, 2 tone-only options |
| JE.9 | The Unveiling, Again | — |

JE.2/JE.3 are untouched. Q1 (who fires in 1989, the final library
shot) is still unresolved by design — the epilogue does not answer
it.

## Ending lenses (9, priority order)

`ending_for(gs)` is deterministic: first lens whose condition holds.

1. **known_face** — `squad_knows_josh` (the Squad saw Josh's face
   in a historic quest; JE.8 plays its variant).
2. **remembered** — 3+ historic figures saved.
3. **family** — `saved_child_1978`.
4. **trusted** — FAR trust ≥ 6.
5. **ally** — FAR trust ≥ 3.
6. **erased** — Erased log ≥ 5.
7. **caravan** — `caravan_took_supplies`.
8. **convoy** — `convoy_ambush`.
9. **quiet_return** — always earned; the default ending.

An empty save earns only `quiet_return`. The lenses are earned
sets, not a single ending pick — `ending_lenses(gs)` returns all
that hold, in priority order.

## New Game+

`new_game_plus(gs)` returns a fresh save at P / S0, `ngplus=True`,
cycles +1, `ngplus_chapters` = chapters reached in this save ∪
previous cycles, flag `new_game_plus_cycle_<n>`.

Kept across the cycle: collectible flags (`echo_`, `journal_`,
`ledger_`, `note_`, `fieldnote_`, `talked_`) and the exact choice
flags (30 historic saves, `squad_knows_josh` / `squad_blind`,
caravan/convoy flags, `saved_child_1978` / `saved_building_1978`).
Reset: beats, quests, Erased log, headache.

`ngplus_summary(gs)` returns the NG+ screen data. The main menu
gains a New Game+ entry, greyed out until a save has finished ch. E.
Chapter select unlocks chapters in `gs.ngplus_chapters` even when
the fresh save is still at P.

## Chapter entry states (detours)

Chapter select and the replay screens need the state a chapter
*starts in*, not the canonical one, when the player arrived there
through a Trial detour:

| Chapter | Detour arrival | Entry state |
| --- | --- | --- |
| 7 | T3B.12 | S1b |
| 11b | T4B.7 | S2a |
| 13c | T6B.7 | S3a |
| 15 | T7B.7 | S4 |

`chapter_entry_state(ch, gs)` returns the detour state when the
save carries the trial's final beat, else `CHAPTER_MAP` state. T4
is deliberately NOT special-cased: its S1b bare-chain arrival is a
chain artefact, because the S1b→S2 live ripple happens during ch.
7–8 play (see the code comment in `game_state.py`).

## Save version

`SAVE_VERSION` is 4. v3 saves load fine (a missing checksum means legacy, never corrupt); NG+ fields default off, and NG+ now keeps all `rivers_*` flags too.
A v2 save that already finished ch. E can start NG+ — the
`ngplus_chapters` are derived from its chapter on the first
`new_game_plus()` call.

## Laptop work (not done here)

- Drive the epilogue walk JE.4–JE.9 from the josh director after
  JE.3 on `L_Josh_Riverside` in S5.
- Build the New Game+ menu entry (greyed until ch. E is finished)
  and the NG+ summary screen in the UMG MainMenu widget.
- Chapter select must call `chapter_entry_state()` for the entry
  state (already wired in `chapter_select_entries()`).
- Play the walk once per ending lens and check JE.5's library lines
  against the historic saves in the save.

## Validation

- `python3 -m echo_kit.epilogue_validate` — walk, lenses, NG+,
  JE.8 subtitles + VO, then the full `echo_validate` tree.
- `echo_validate.py` `_epilogue` section pins 6 beats / 9 lenses.
- `audit6.py` includes the epilogue module in BEAT_MODULES, so the
  campaign total is now 395 beats / 496 triggers.
