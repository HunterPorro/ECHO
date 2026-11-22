# Rivers + save deepening 3 (Nov 22, 2026, sprint 8 of the third 10)

RV7 "The Ledger" (8 beats, after Josh ch. 18, S4, on `L_Rivers_Office`)
plus save deepening 3: slot labels, the quick slot, the structured
integrity report, SAVE_VERSION 5 → 6.

## RV7 "The Ledger" — what was built

Same rules as RV1–RV6, validator-enforced: a board-room decision
only, never a playable killing; the burning is a signature never a
scene on the street; the roster is a list of names, never a target;
no timeline move, no micro-ripple, no fixed-point touch,
`isabella_death` absent. No new map.

- **RV7B.1 The Office, Before Miami** — objective, walk to the desk.
- **RV7B.2 The Wall Map, Last Time** — Timeline Sight, 3 s hold.
- **RV7B.3 Burn the Files** — dialogue, real choice: burn the files
  (`rivers_burned_files`) or keep the ledger (`rivers_kept_ledger`).
- **RV7B.4 The Names** — pick puzzle, new `RIVERS_FILES` dataset:
  the Squad roster is the file that must not survive; the gala guest
  list (innocent names) and the Echo press release (already public)
  are the traps.
- **RV7B.5 The Window, One Last Time** — hold, 3 s of quiet.
- **RV7B.6 The Squad, On the Wall** — Timeline Sight, reads
  `rivers_disbanded_squad` (the order RV6B.3 gave or withheld).
- **RV7B.7 Recording Six** — collectible, `rivers_recording_6`.
- **RV7B.8 Back to Josh** — return shift to ch. 18 on `L_Miami1989`.

Wiring: `rivers_beats.py` (beats, triggers, dialogue, recordings),
`rivers_runtime.py` (chapter order, names, recording beats),
`dialogue.py` CHOICE_EFFECTS, `puzzles.py` (`RIVERS_FILES`,
`RV7B.4`, self-checks), `lighting.py` (RV7B.2 / RV7B.5 / RV7B.6,
same intensities as RV5/RV6), `vo_script.py` (RV7B.3, 2 lines,
Rivers). Rivers: 44 → 52 beats, 38 office beats, 52 triggers.
Both new flags are NG+ carry flags via the `rivers_` prefix.

## Save deepening 3 — what was built (all in `game_state.py`)

`game_state` is the arbiter; `menus` delegates. SAVE_VERSION 5 → 6.

1. **Save-slot metadata.** Every save stores a human-readable label
   (`to_dict()["label"]`, e.g. "Chapter 12 — S3 — 6h 15m": chapter +
   state + playtime). `slot_label_for_dict(d)` builds it from a saved
   dict, `slot_label_for_state(gs)` from a live state, and
   `slot_summary_file()` / `menus.slot_summary()` show it. A v5 save
   has no stored label; the summary derives one from chapter / state
   / playtime instead. A missing playtime reads as 0h 00m
   ("unknown", never corrupt).
2. **Quick-save / quick-load.** A dedicated `quick` slot
   (`ECHO_save_quick.json`), separate from slot_1/2/3, with its own
   .bak/.bak1/.bak2 backup chain — a quick-save never overwrites a
   named save. `quick_save(gs, directory)` / `quick_load(directory)`
   in `game_state.py`, delegated by `menus.quick_save` /
   `menus.quick_load`. The slot contract is now 5 slots
   (slot_1/2/3 + autosave + quick).
3. **Save integrity report.** `save_integrity_report(d)` returns a
   structured dict with seven keys — valid, version, chapter, state,
   checksum, playtime, missing_fields — so a menu can say *what* is
   wrong with a save instead of only that it failed. `missing_fields`
   is `validate_save_dict()`'s error list; a missing checksum is a
   legacy save, not corruption, and the report says so.
   `validate_save_dict()` still returns the plain error list — its
   old callers keep working. `GameState.load()` records the report
   of the file actually loaded as `LAST_INTEGRITY_REPORT` (or, when
   nothing loaded, the report of the first candidate it tried). A
   candidate whose report is invalid is skipped, never trusted, so
   the backup chain still works: a corrupt primary falls back to
   its .bak and the report describes the backup that loaded.
4. **Rivers autosave for RV7.** `AUTOSAVE_CHECKPOINTS_RIVERS["RV7"]`
   is `("RV7B.8", "interlude complete — back to chapter 18")`, in
   the separate dict, so RV7 never leaks into CHAPTER_MAP or chapter
   select. Seven Rivers autosave checkpoints now.

## What is deliberately NOT built here

- No new map, no new MetaHuman, no in-engine work of any kind.
- The epilogue does not read the RV7 flags yet (same as RV1–RV6:
  reading the rivers flags in the ending lenses is a future
  decision, not built here).
- The quick slot is a menu slot like the others; no key binding is
  specified here — the UMG save screen owns the binding.
- `load()` still returns a fresh GameState when every candidate
  fails; it never raises on a bad save (the game must never refuse
  to start).

## QA

New validator section `echo_validate._save_deep3` (RV3-07–RV3-12 and
SV3-01–SV3-06 in `Docs/qa-playtest.md`, all NOT RUN): the report's
shape and what it names, the label in the save and in both summaries,
the quick slot's own file and backup chain (and that it never touches
slot_1), `load()` logging the report on a clean load, on a fallback
to .bak, and on an all-corrupt chain, and the RV7 flags as NG+
carry flags.
