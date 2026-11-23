# ECHO C++ — save-slot delete (ECHO-CODE-33)

Deleting a save slot, in both halves of the game: the Python
directors gain `delete_slot` and the C++ side gains
`AEchoGameMode::DeleteSaveSlot` + `UEchoSaveMenu::DeleteSlot` +
`UEchoSaveLoader::DeleteFile`. Sprint 11 noted deleting a slot
was not in the Python directors either — a slot was overwritten,
never deleted. Now it is deleted, both formats at once, with the
one refusal that matters: never the slot currently loaded.

Status: written and validator-checked, **NOT compiled** — no Unreal toolchain on this VM, so no C++ in this module has ever been
compiled anywhere. First compile happens on Hunter's laptop (see
§5). After this sprint the module is 61 headers / 61 sources, 114
local commits (113 + this sprint).

## 1. Files

| File | What it is |
| --- | --- |
| `Content/Python/echo_kit/game_state.py` | `delete_slot(slot, directory, loaded_slot=None)` — the Python delete: the slot file + its `.bak` / `.bak1` / `.bak2` backup chain. |
| `Content/Python/echo_kit/menus.py` | `delete_slot(slot, directory, loaded_slot=None)` — the menu delegate (game_state is the arbiter). |
| `Source/ECHO/Public/EchoSaveLoader.h` / `Source/ECHO/Private/EchoSaveLoader.cpp` | `UEchoSaveLoader::DeleteFile(FilePath)` — delete one file; gone afterwards counts as deleted. |
| `Source/ECHO/Public/EchoGameMode.h` / `Source/ECHO/Private/EchoGameMode.cpp` | `AEchoGameMode::DeleteSaveSlot(SlotName, UserIndex)` — the dual-format delete + both refusals. `CreateFreshSave` leaves `SlotName` empty now (see §3). |
| `Source/ECHO/Public/EchoSaveMenu.h` / `Source/ECHO/Private/EchoSaveMenu.cpp` | `UEchoSaveMenu::DeleteSlot(SlotName, UserIndex)` + the `OnSlotDeleted` widget event; the list refreshes after a delete. |
| `Source/ECHO/Public/EchoSaveGame.h` | `SlotName` comment: empty means "not loaded from or saved to any slot yet". Two stale comments fixed (the converter exists since sprint 4; the dialogue director exists since sprint 23). |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_save_delete_classes()` section + test hook (live delete in a temp dir). |
| `Docs/cpp-save-delete.md` | This doc. |

## 2. The Python rules mirrored, exactly

### 2.1 What "delete a slot" means

The five slots are `game_state.py` `SAVE_SLOTS`, in menu order:
`slot_1`, `slot_2`, `slot_3`, `autosave`, `quick`. The JSON files
are `SLOT_FILENAMES` (`ECHO_save_slot1.json`, `..._slot2`,
`..._slot3`, `..._autosave`, `ECHO_save_quick.json`) in the
project's Saved dir. A slot is more than its one file: the Python
`save()` rotates backups before writing (`.bak` → `.bak1` →
`.bak2`, `rotate_backups`), so a slot written three times has
four files. Deleting the slot deletes all four — deleting the
main file and leaving a `.bak` behind would let the next load
resurrect a save the player just deleted (the load falls back
through the backup chain).

### 2.2 The Python delete

`game_state.delete_slot(slot, directory, loaded_slot=None)`:

- **Unknown slot** — raises `ValueError`, through `slot_path`
  (the same rule as `save_to_slot` / `load_from_slot`: the menu
  never silently writes — or deletes — a made-up slot).
- **No save directory** — returns `(False, "no save directory")`
  (the `slot_path` returns-`None` case, the same shape as
  `save_to_slot` returning `None`).
- **The loaded slot** — returns `(False, "slot '<id>' is
  currently loaded")` when `slot == loaded_slot`. The Python
  directors track no loaded slot of their own, so the caller
  passes it in (`None` means "nothing is loaded"); the C++
  game mode reads its own `CurrentSave->SlotName` instead.
- **Otherwise** — removes the slot file and `.bak` / `.bak1` /
  `.bak2` when they exist, and returns `(True, "deleted slot
  '<id>' (N file(s))")`. A slot that never existed counts as
  gone: deleting an empty slot succeeds with 0 files removed.
  A file that cannot be removed returns `(False, "could not
  delete '<path>'")` at once — the earlier files in the chain
  stay deleted, and the message names the one that survived.
  The `(ok, message)` tuple shape is the `touch_fixed_point` /
  `micro_ripple` convention.

`menus.delete_slot` is the thin delegate, the same shape as
`menus.save_to_slot` / `load_from_slot` (game_state is the
arbiter, so the menu and the save system can never drift).

### 2.3 The dual-format delete rule (C++)

The C++ game has **two** save formats, and sprint 11 made the
game mode's `SaveToSlot` write both so they stay in sync. A
delete must undo both, or the slot comes back:

- **USaveGame slot** — `UGameplayStatics::DeleteGameInSlot`
  removes `Saved/SaveGames/<slot>.sav`. Gone afterwards counts
  as deleted (`!DoesSaveGameExist` after the call), so a slot
  that never existed is not a failure here.
- **JSON sidecar** — `UEchoSaveLoader::DeleteFile` removes the
  `SLOT_FILENAMES` file in `FPaths::ProjectSavedDir`, plus the
  `.bak` / `.bak1` / `.bak2` backups a Python-written slot may
  have left. The C++ writer never rotates backups, so a
  C++-only slot has just the one file — the loop still runs,
  and the missing backups count as gone.

`AEchoGameMode::DeleteSaveSlot` is the one place a delete goes
through (the menu calls it; nothing else deletes a slot), the
same way `SaveToSlot` is the one place a save goes through.
It returns true only when **both** formats are gone; a
surviving format logs which one and returns false. The menu's
`DeleteSlot` forwards the call, then `RefreshSlotList()` — the
row reads "Empty slot" at once — and fires `OnSlotDeleted`.

`UEchoSaveLoader::DeleteFile` is deliberately a single-file
delete: it knows nothing about slots, formats, or refusals, so
a future caller can delete any file (a settings backup, a
stale export) through the same rule — gone afterwards counts
as deleted, an empty path is nothing to delete.

## 3. The CurrentSave refusal

`DeleteSaveSlot` refuses the slot `CurrentSave` was loaded from
or last saved to:

```cpp
if (CurrentSave && !CurrentSave->SlotName.IsEmpty()
        && CurrentSave->SlotName == SlotName)
```

Deleting the save the session is playing on would strand the
game with no file to autosave back to — the next checkpoint
autosave would recreate the slot from memory, silently
un-deleting it, or the player would quit believing the save
was gone while the session still held it. The refusal is the
guard: load or save to another slot first, then delete.

**The fresh-game edge, fixed in this sprint.** `CreateFreshSave`
used to set `FreshSave->SlotName = DefaultSaveSlot`
(`"slot_1"`), so a fresh game — one that had never been saved
anywhere — refused deleting `slot_1`. That blocked the exact
case where a delete is most useful: a corrupt `slot_1` whose
load had just failed, leaving a fresh game in its place.
`CreateFreshSave` now leaves `SlotName` empty, and the
`SlotName` comment on `UEchoSaveGame` records the meaning:
empty = "not loaded from or saved to any slot yet". Load /
save / adopt set it to the real slot, so the refusal still
fires for every genuinely loaded save. Nothing else reads
`SlotName` expecting `"slot_1"` for a fresh save — the label
is built from chapter / state / playtime, not the slot, and
`SaveToSlot` sets the slot before any file is written, so no
file is ever written with an empty `slot_name`.

The Python side has the same refusal with the same shape:
`delete_slot` takes `loaded_slot` as a parameter (the Python
directors track no loaded slot) and refuses when the slot
matches it.

## 4. Validation

`Content/Python/echo_kit/cpp_validate.py::validate_save_delete_classes()`,
hooked into `main()` after `validate_intro_director_classes()` and
before `validate_banned_patterns()`. It checks:

- The Python delete: `delete_slot` exists in `game_state.py`
  and `menus.py` (delegate), refuses an unknown slot through
  `slot_path`, refuses the loaded slot, removes the file +
  the three backup suffixes, and returns the `(ok, message)`
  tuple. `game_state.py` still carries `SAVE_SLOTS` /
  `SLOT_FILENAMES` unchanged — this sprint adds a function,
  not a slot.
- The C++ delete: the loader declares + implements
  `DeleteFile` (with the `HAL/FileManager.h` include, the
  empty-path / missing-file cases, and `IFileManager::Delete`);
  the game mode declares + implements `DeleteSaveSlot` (the
  `IsValidSlotName` refusal, the `CurrentSave->SlotName`
  refusal, `DeleteGameInSlot` + `DoesSaveGameExist`, the
  sidecar + `.bak` / `.bak1` / `.bak2` loop through
  `DeleteFile`); the menu declares + implements `DeleteSlot`
  (the `IsValidSlotName` refusal, the game-mode forward, the
  `RefreshSlotList` + `OnSlotDeleted` after the delete) and
  the `OnSlotDeleted` event; `CreateFreshSave` no longer sets
  `SlotName` to `DefaultSaveSlot`; `EchoSaveGame.h` documents
  the empty meaning and no longer claims there is no
  converter or no dialogue director.
- The touched files still pass the global checks
  (`validate_headers_and_sources`: every `.h` has a matching
  `.cpp`, every `.cpp` includes its own header first;
  `validate_banned_patterns`: no hard-coded absolute paths,
  no ticket-less TODO) — no new files were added, so the
  module stays 61 headers / 61 sources.
- **Test hook** — the delete runs live in a temp dir on a real
  save: a `GameState` is written to `slot_1` through
  `save_to_slot` (which rotates a `.bak` in on the second
  write), `delete_slot` removes the file + the backup and
  `slot_summary_file` returns `None` afterwards; deleting the
  loaded slot (`loaded_slot="slot_1"`) is refused and the file
  survives; deleting an unknown slot raises `ValueError`;
  deleting an empty slot succeeds. The C++ half is source
  inspection (the menu refreshes its list after a delete —
  `RefreshSlotList` in `DeleteSlot`).
- Doc pins, and the closed-ticket check (no TODO
  (ECHO-CODE-33) in `Source` or this doc).

Validators run after this sprint (all passing):
`cpp_validate.py`, `echo_validate.py`, `intro_validate.py`,
`campaign_walk.py`, `mock_run.py` (default target).

## 5. First compile (Hunter's laptop)

No C++ in this module has ever been compiled. On the laptop, with
UE 5.8 and the module open:

1. Compile the module. Fix whatever the compiler reports — start
   with the "Lines to check first" list below, then work through
   the errors in order (the first error is usually the real one;
   the rest are its echo).
2. PIE the save menu: save to `slot_2` (row shows the label),
   delete `slot_2` from the menu — the row must read "Empty
   slot" at once, `OnSlotDeleted(slot_2, true)` fires, and both
   `Saved/SaveGames/slot_2.sav` and `Saved/ECHO_save_slot2.json`
   must be gone. Load `slot_1`, then delete `slot_1` from the
   menu — it must refuse (`OnSlotDeleted(slot_1, false)`), the
   files must survive, and the log must name the loaded slot.
3. Python round-trip: write a save to a slot from the Python
   directors, delete it from the C++ menu — the `.bak` chain
   must go with it, so the Python `slot_summary_file` reads
   `None` afterwards, not a resurrected backup.
4. Fresh-game check: start a new game (no save in `slot_1`),
   open the menu — deleting `slot_1` must be allowed (nothing
   to delete), and deleting a slot with a save in it while the
   fresh game is unsaved must succeed without touching the
   in-memory game.

### Lines to check first

Ranked by how unsure manual review leaves them. Nothing here is
known-broken — nothing has ever been compiled, so every line is
unproven — but these are the ones where the UE API surface is
easiest to get wrong:

1. `EchoSaveLoader.cpp` — `IFileManager::Get().Delete(*FilePath)`
   (the `Delete` overloads in 5.8 — `RequireExists` defaults
   true, so a missing file returns false; the `FileExists`
   guard above it is what makes a missing file count as gone.
   If the guard and the delete disagree on a locked file, the
   delete returns false and the game mode logs it.)
2. `EchoSaveLoader.cpp` — `#include "HAL/FileManager.h"` (the
   include path for `IFileManager` in 5.8 — confirm it is
   `HAL/...`, not `Misc/...`).
3. `EchoGameMode.cpp` — `UGameplayStatics::DeleteGameInSlot
   (SlotName, UserIndex)` (the return value in 5.8 — the code
   does not trust it and re-checks with `DoesSaveGameExist`,
   so a signature that returns void would fail here, not at
   the call).
4. `EchoGameMode.cpp` — `UGameplayStatics::DoesSaveGameExist
   (SlotName, UserIndex)` (confirm it reports on the `.sav`
   file, not the JSON sidecar — the sidecar is checked
   separately through `DeleteFile`).
5. `EchoGameMode.cpp` — `SidecarPath + Suffix` where `Suffix`
   is a `const TCHAR*` (`TEXT(".bak")` etc.) — `FString +
   const TCHAR*` concatenation; a missing overload would fail
   here.
6. `EchoGameMode.cpp` — `static const TCHAR* BackupSuffixes[]`
   inside the function (a function-local static array of string
   literals — confirm no UHT complaint; it is plain C++, not a
   UPROPERTY).
7. `EchoSaveMenu.h` — `OnSlotDeleted(const FString& SlotName,
   bool bSuccess)` as a `BlueprintImplementableEvent` (same
   shape as `OnSlotLoaded` / `OnSlotSaved` — a signature drift
   from the other two events is a compile error in the
   generated glue, not in this header).
8. `EchoGameMode.cpp` — `CreateFreshSave` no longer sets
   `SlotName`: confirm nothing in the save path reads
   `CurrentSave->SlotName` before `SaveToSlot` sets it
   (`SaveToJsonString` writes `slot_name` from it, but is only
   called from `SaveToSlot` after the set — a Blueprint calling
   `SaveToFile` directly on a fresh save would write an empty
   `slot_name`, which loads back as empty, not as an error).

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_DialogueChoice`, `WBP_PauseMenu`) — a designer / laptop
  step. The hook is here: `DeleteSlot` + `OnSlotDeleted`, and
  the list refreshes itself, so the widget only needs a delete
  button per row that calls `DeleteSlot` and a confirm dialog
  before it (deleting is destructive — the `.bak` chain goes
  with the slot, so there is no undo).
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded.
- `M_SightOutline`, `P_Smoke`, `NS_Smoke`, `M_EnemyFall`, the 29
  MRQ preset assets, the 4 LevelSequence assets, the
  geometry-collection assets, `BP_Convoy` / `BP_RamCar` /
  helicopter meshes, the four tool .ogg files, the `M_ECHO_Mix`
  SoundMix asset, `M_RippleTear`, `NS_RotorWash`.

Open decisions, NOT made here (carried from the task): Trial 1
night vs script 11 AM (`T1_LOOK` stays `"night"`), design-doc
Q1–Q10 (including J19.4's final shot and the save-Ava / Isabella
branching — J19.4's ripple stays UNRESOLVED), the Miami High
name, and the ending-lens gating question. No 1939 Germany
rescue content — not built, and not to be built without
Hunter's explicit call. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
