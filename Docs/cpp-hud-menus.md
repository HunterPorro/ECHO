# HUD + save/load menus in C++ (code sprint 11, ECHO-CODE-11)

The in-game HUD and the save/load menu, as C++ code-behind for UMG
widgets. The C++ owns the data and the events; the widget Blueprints
own the look. Nothing in this sprint draws on the canvas or lays out
a widget — there are no `.uasset` files here, and no WBP_HUD /
WBP_SaveMenu exists yet. Building those widgets is a laptop step
(§6).

**NOT compiled** — there is no Unreal toolchain on this VM. The
code below is written, manually reviewed, and validator-checked, but
nothing here has been through UBT/UHT. The 12 lines least sure to
compile are in §7; they are the first things to check on Hunter's
laptop.

## 1. What was built

| Class | File | What it is |
|---|---|---|
| `AEchoHUD` | `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | `AHUD` subclass: the in-game HUD code-behind. Polls the live values, binds to the directors / listener / character, and fires widget events on change. |
| `UEchoSaveMenu` | `Source/ECHO/Public/EchoSaveMenu.h` + `Private/EchoSaveMenu.cpp` | `UUserWidget` subclass: the save/load menu code-behind. Lists the five slots from their JSON files, loads / saves through the loader + the game mode. |
| `FEchoSaveSlotInfo` | in `EchoSaveMenu.h` | One slot row (game_state.py `slot_summary_file`). |
| Game-mode wiring | `EchoGameMode.h/.cpp` | `HUDClass = AEchoHUD`, `SaveMenuClass` + `ShowSaveMenu` / `HideSaveMenu`, `AdoptLoadedSave`, and the dual-format write in `SaveToSlot`. |

## 2. AEchoHUD — the in-game HUD

### Data it exposes (BlueprintPure getters)

- **Meters:** `GetStamina()` / `GetMaxStamina()` (character,
  `CurrentStamina` / `MaxStamina`), `GetHeadache()` (game mode's
  current save, 0..100). Polled every tick; the change events fire
  only when a value actually moves (0.01 epsilon), never every frame.
- **Interaction prompt:** `GetInteractionPrompt()` /
  `GetFocusedInteractable()` (the interaction component's focused
  actor + prompt text).
- **Timeline state / chapter:** `GetTimelineState()` /
  `GetCurrentChapter()` (game mode).
- **Timeline Sight:** `IsTimelineSightActive()` (character's
  `bIsTimelineSightActive`).
- **Encounter readout:** `GetHighestSuspicion()` (highest suspicion
  across the living enemies of the active director),
  `GetAlertLevel()` (the director's own thresholds — 30 Suspicious
  / 60 Alerted / 100 Hunting — restated, not re-decided),
  `GetWarningSeconds()` / `GetEncounterVisibleCue()` /
  `GetEncounterEscapeRoute()` (the active encounter's fairness
  spec), `GetActiveEncounterId()`.
- **Cinematics:** `IsCinematicPlaying()` /
  `GetCurrentCinematicId()` (the placed cinematic director),
  `GetCurrentSubtitleBeat()` / `GetSubtitleFocusActor()` (the last
  `OnCinematicSubtitle` broadcast — the widget looks the caption
  up in `accessibility.NARRATION` by this beat id; the HUD never
  prints captions itself).
- **Fail state:** `GetFailCount()` /
  `GetLastFailedEncounterId()` / `GetLastCheckpointBeat()` (the game
  mode's fail-state listener).

### Events the widget must bind (BlueprintImplementableEvent)

| Event | When it fires |
|---|---|
| `OnStaminaChanged(Current, Max)` | Stamina or max stamina changed |
| `OnHeadacheChanged(Headache)` | Headache meter changed |
| `OnInteractionPromptChanged(Prompt, Target)` | Focused interactable changed (including to none — hide the prompt) |
| `OnTimelineSightChanged(bActive)` | Timeline Sight started / stopped |
| `OnAlertLevelChanged(NewLevel, HighestSuspicion, WarningSeconds)` | Alert level, highest suspicion, or warning seconds changed |
| `OnEncounterStarted / OnEncounterCleared / OnEncounterFailed(EncounterId, CheckpointBeat)` | An encounter started, cleared, or failed |
| `OnCinematicStarted / OnCinematicFinished / OnCinematicSkipped(SequenceId)` | A sequence started, played out, or was skipped — hide the gameplay HUD while one plays |
| `OnCinematicShotChanged(SequenceId, ShotLabel)` | Shot changed (including the first shot) |
| `OnCinematicSubtitle(SubtitleBeat, FocusActor)` | A narration subtitle beat arrived — look the caption up by beat id |
| `OnCheckpointReplayed(EncounterId, CheckpointBeat)` | A failed encounter replayed from its checkpoint ("Seen — back to the checkpoint") |

### Binding

The HUD resolves the game mode / character / interaction component
lazily in `Tick` (it can exist before the pawn spawns) and binds to
the placed directors lazily too. Each source is bound exactly once —
`AddDynamic` does not dedupe, so a second bind would fire the
handler twice. The encounter-director list grows as new directors
appear in the world; the cinematic director is the first placed one.
The alert readout itself is polled, not event-driven (the level
changes too fast for events alone), by scanning for the active
director the same way `AEchoGameMode::IsInDanger` does.

The widget is created by the HUD, not by the player controller:
`HUDWidgetClass` (a `UUserWidget` Blueprint class, e.g. `WBP_HUD`,
assigned in the editor) is instantiated in `BeginPlay` and added to
the viewport. The widget binds to the events above in its own Event
Construct — the HUD never touches the widget's layout.

### No health meter — a deliberate omission

There is **no player health system in ECHO** (ECHO-CODE-7 design:
being seen resets the beat, never a death — there is nothing to
damage the player with). The HUD exposes stamina and headache as
the two live meters and invents no health value. If a health system
is designed later, it plugs into the same pattern (a getter + an
`OnHealthChanged` event). The torn-paper HUD spec in `hud.py`
(headache as a vignette/pulse, never a bar; state indicator only
during Timeline Sight) is the widget's design guide, not something
this class implements.

## 3. UEchoSaveMenu — the save/load menu

### The slot list

The five slots are `game_state.py` `SAVE_SLOTS`, in menu order:
`slot_1`, `slot_2`, `slot_3`, `autosave`, `quick`. The JSON files
are `SLOT_FILENAMES` (`ECHO_save_slot1.json`, `..._slot2`,
`..._slot3`, `..._autosave`, `ECHO_save_quick.json`) in the
project's Saved dir (`FPaths::ProjectSavedDir`). The Python
directors are the source of truth for the names and filenames;
`GetSlotNames()` / `GetSlotFileName()` / `GetSlotFilePath()` only
restate them.

`RefreshSlotList()` rebuilds `SlotInfos` from the files on disk and
broadcasts `OnSlotListRefreshed`. It runs in `NativeConstruct`
(menu opened) and after every load / save, so the rows never go
stale. One `FEchoSaveSlotInfo` per slot:

| Field | Meaning |
|---|---|
| `SlotName` | `slot_1` … `quick` |
| `SlotLabel` | `BuildSlotLabel()` — "Ch. 12 — S3 — 6h 12m" (mirrors `slot_label_for_dict`). "Empty slot" when no file, "Corrupt save" when validation fails |
| `bIsEmpty` / `bIsValid` | No file / file exists and passes validation (mirrors `save_integrity_report`: valid) |
| `Chapter` / `TimelineState` | From the loaded save ("?" / Invalid when empty or corrupt) |
| `BeatsDone` / `QuestsDone` / `ErasedCount` / `Headache` / `PlaytimeSeconds` | Progress counts from the save (0 when empty or corrupt) |
| `ErrorMessage` | First validation error (mirrors `save_integrity_report`'s `missing_fields`). Empty when valid or empty |

A slot that fails validation is shown as corrupt and **never
loaded** — the same rule as `game_state.py` `slot_summary_file` /
`load_from_slot`.

### Load / save

- `LoadSlot(SlotName)`: reads the JSON slot file through
  `UEchoSaveLoader::LoadFromFile` and adopts it via the game
  mode's `AdoptLoadedSave` (which also persists it to the USaveGame
  slot, so both formats agree). When **no JSON file exists** for
  the slot, it falls back to the game mode's USaveGame slot of the
  same name (a save written by the C++ game before its JSON sidecar
  existed). A corrupt JSON file is refused. Fires `OnSlotLoaded`.
- `SaveSlot(SlotName)`: calls the game mode's `SaveToSlot`, which
  persists the USaveGame slot **and** the JSON slot file (see §4),
  then refreshes the list. Fires `OnSlotSaved`.
- `DeleteSlot(SlotName)`: calls the game mode's `DeleteSaveSlot`
  (code sprint 33, ECHO-CODE-33 — see
  `Docs/cpp-save-delete.md`), which deletes the USaveGame slot
  **and** the JSON sidecar (+ its `.bak` chain), then refreshes
  the list. Fires `OnSlotDeleted`. Refuses an unknown slot name
  and the slot `CurrentSave` was loaded from or last saved to.
- Unknown slot ids are refused with a log line — the menu never
  loads from, saves to, or deletes a made-up slot (the same rule
  as `game_state.py` `slot_path`).

### Events the widget must bind

| Event | When it fires |
|---|---|
| `OnSlotListRefreshed(Slots)` | After the list is rebuilt (menu open, after a load, after a save) — rebuild the rows from this |
| `OnSlotLoaded(SlotName, bSuccess)` | After a load attempt — show the failure, or close the menu on success |
| `OnSlotSaved(SlotName, bSuccess)` | After a save attempt |
| `OnSlotDeleted(SlotName, bSuccess)` | After a delete attempt — show the failure (unknown slot, or the loaded slot), or rebuild the rows from the refreshed list on success |

## 4. The dual-format save (the decision this sprint makes)

The C++ game has **two** save formats, and before this sprint they
could drift:

- **USaveGame slots** — `UGameplayStatics::SaveGameToSlot` writes
  `Saved/SaveGames/<slot>.sav`. This is the C++ runtime's format;
  the game mode's `LoadSaveFromSlot` reads it.
- **JSON slot files** — `ECHO_save_slot1.json` etc. in `Saved/`.
  This is the Python directors' format; `UEchoSaveLoader` reads
  and writes it, and the save menu lists it.

This sprint makes `AEchoGameMode::SaveToSlot` write **both**: the
USaveGame slot first (authoritative for the C++ game — a JSON write
failure is a warning, not a failed save), then the JSON sidecar via
`UEchoSaveLoader::SaveToFile`. `SaveToSlot` is the one place every
save goes through (`QuickSave` calls it, the menu calls it,
`AdoptLoadedSave` calls it), so the two formats stay in sync from
here on. A slot saved through the menu loads in both formats; a
slot the Python directors wrote loads through the menu's JSON path.

## 5. Game-mode wiring

- `HUDClass = AEchoHUD::StaticClass()` in the game-mode
  constructor: the game mode spawns the HUD. A Blueprint child of
  the game mode can override `HUDClass` if it needs a different
  HUD.
- `SaveMenuClass` (`TSubclassOf<UEchoSaveMenu>`, EditDefaultsOnly):
  the widget Blueprint class, assigned in the editor (e.g.
  `WBP_SaveMenu`). Null until a designer assigns it — `ShowSaveMenu`
  logs and returns false then; it never creates a bare `UUserWidget`.
- `ShowSaveMenu()`: creates the widget from `SaveMenuClass`, adds
  it to the viewport, refreshes the slot list, switches input to
  UI-only (focused on the menu), shows the mouse cursor, and pauses
  the game. Opening it twice is a no-op (true).
- `HideSaveMenu()`: removes the widget, restores game-only input,
  hides the cursor, unpauses. False when no menu is open.
- `AdoptLoadedSave(LoadedSave, SlotName)`: makes a loader-loaded
  save the `CurrentSave` and persists it through `SaveToSlot`, so
  both formats are written from the same save. False on a null save.

The pause behaviour lives here, in one shared rule (code sprint
13, `UpdateMenuPauseState`): the game is paused exactly while a
menu is open. Opening the save menu pauses the game; closing it
unpauses — unless the pause menu is open, in which case the game
stays paused. The dedicated pause menu now exists too (see
`Docs/cpp-pause-savewriter.md`); the two menus never stack.

## 6. What is NOT yet in C++

- **The widget layouts themselves** (`WBP_HUD`, `WBP_SaveMenu`):
  a designer builds them in the editor and binds the events in
  §§2–3. First widget to build is the dialogue-choice widget on
  P02 (the oldest open widget step, from §15 of the build notes),
  then the HUD, then the save menu. The save menu needs
  `SaveMenuClass` assigned on a game-mode Blueprint child before
  `ShowSaveMenu` can open anything.
- **A dedicated pause menu** (resume / settings / quit to menu):
  built in code sprint 13 — `UEchoPauseMenu` code-behind,
  `FEchoPlayerSettings`, the game mode owning both menus with
  one shared pause rule — see `Docs/cpp-pause-savewriter.md`.
  Only the `WBP_PauseMenu` layout itself is still a designer
  step. `menus.py` still holds the 8-screen spec (main menu,
  pause, chapter select, settings, journal, dialogue choice, HUD,
  how-to-play) — the HUD + save/load + pause are C++ now.
- **The Timeline Sight visual effect** (post-process / outline):
  in C++ since code sprint 14 — the character's
  `UEchoTimelineSightEffect` owns the grade + the focused
  interactable's custom-depth highlight, and the HUD reads the
  ramped intensity (`GetTimelineSightIntensity` /
  `OnTimelineSightIntensityChanged`). Still a designer step: the
  **M_SightOutline** post-process material.
- **Flare / smoke visuals**: in C++ since code sprint 14 — the
  director's `UEchoToolEffects` spawns the flare light and the
  smoke emitter from `ApplyFlare` / `ApplySmoke`. Still a designer
  step: the **P_Smoke** particle system.
- **Level loading for anchor maps**: built in code sprint 12 —
  `UEchoLevelLoader` jumps + loads in one call (see
  `Docs/cpp-levels-statemachines.md`); the game mode's
  `TravelToAnchor` is the entry point.
- **MRQ presets** (29 cinematic specs): built in code sprint 16
  — `FEchoMRQData` + the cinematic director's `ApplyMRQPreset`
  (see `Docs/cpp-mrq-montage-niagara.md`); the preset *assets*
  themselves are still a laptop step.
- **Deleting a slot**: built in code sprint 33 — the Python
  `delete_slot` plus `AEchoGameMode::DeleteSaveSlot` /
  `UEchoSaveMenu::DeleteSlot`, both formats, with the
  loaded-slot refusal (see `Docs/cpp-save-delete.md`).

## 7. First-compile steps (Hunter's laptop)

1. Open `ECHO.uproject` in Unreal 5.8; the module already lists
   `UMG` in `ECHO.Build.cs` (added in code sprint 1 for exactly
   this), so no build-file change is needed.
2. Build the `ECHOEditor` target (Development Editor); fix whatever
   UBT/UHT reports, starting with the 12 lines below.
3. In the editor, create a Blueprint child of `AEchoGameMode`
   (or use the existing one) and set `SaveMenuClass` to a
   `WBP_SaveMenu` Blueprint child of `UEchoSaveMenu`; create
   `WBP_HUD` as a Blueprint child of `UUserWidget` and assign it
   as `HUDWidgetClass` on a Blueprint child of `AEchoHUD` — the
   HUD creates it in `BeginPlay`, and the widget binds to the
   HUD's events in its own Event Construct.
4. PIE the HUD: sprint (stamina falls, recovers), hold Timeline
   Sight (headache climbs, sight indicator on), walk into an
   encounter (alert readout rises with suspicion, warning seconds
   show), play a cinematic (gameplay HUD hides, subtitle beat
   arrives), fail an encounter (checkpoint notice fires).
5. PIE the save menu: open it (game pauses, mouse appears), save
   to slot_1 (row shows "Ch. … — S… — …h …m"), load it back,
   corrupt the JSON file by hand and confirm the row says
   "Corrupt save" and refuses to load.

### Lines to check first (12)

1. `EchoHUD.h` — `UPROPERTY(BlueprintAssignable)` is not used
   here (the HUD's events are `BlueprintImplementableEvent`, not
   delegates); confirm UHT accepts `BlueprintImplementableEvent`
   on an `AHUD` subclass the same way it does on actors.
2. `EchoHUD.h` — `TArray<TObjectPtr<AEchoEncounterDirector>>`
   as a plain `UPROPERTY()` (GC-tracked list of bound directors).
3. `EchoHUD.cpp` — `AddDynamic` binding to the character's
   `OnTimelineSightChanged` (a one-param dynamic multicast
   delegate declared on `AEchoCharacter`) from the HUD.
4. `EchoHUD.cpp` — `AddDynamic` binding to the interaction
   component's `OnFocusedInteractableChanged` (`AActor*` param).
5. `EchoHUD.cpp` — `Director->GetFairness().VisibleCue` (calling
   a `BlueprintPure` getter that returns a struct by value, then
   reading a member — confirm no copy-lifetime complaint).
6. `EchoHUD.cpp` — `BoundEncounterDirectors.Contains(Director)`
   on a `TArray<TObjectPtr<...>>` (pointer equality through
   `TObjectPtr`).
7. `EchoSaveMenu.h` — `FEchoSaveSlotInfo` as a `BlueprintType`
   struct containing an `FText` member (`SlotLabel`).
8. `EchoSaveMenu.h` — `OnSlotListRefreshed(const
   TArray<FEchoSaveSlotInfo>&)` as a `BlueprintImplementableEvent`
   (const-ref TArray of a BlueprintType struct).
9. `EchoSaveMenu.cpp` — `FPaths::ProjectSavedDir()` + `FPaths::Combine`
   (needs `Misc/Paths.h`; `CoreMinimal.h` may already pull it in).
10. `EchoSaveMenu.cpp` — `FPaths::FileExists(FilePath)` spelling
    in 5.8.
11. `EchoGameMode.cpp` — `HUDClass = AEchoHUD::StaticClass()` in
    the `AGameModeBase` constructor (the `HUDClass` member lives
    on the base class; confirm the assignment is legal there).
12. `EchoGameMode.cpp` — `CreateWidget<UEchoSaveMenu>
    (PlayerController, SaveMenuClass)` + `InputMode.
    SetWidgetToFocus(ActiveSaveMenu->TakeWidget())` (`TakeWidget`
    returns a `TSharedRef<SWidget>`; `SetWidgetToFocus` takes a
    `TSharedPtr<SWidget>`).

## 8. Validator

`Content/Python/echo_kit/cpp_validate.py` gains
`validate_hud_menu_classes()`: both classes exist and declare the
APIs above, the HUD binds to every source exactly once, the save
menu mirrors the five slot names / filenames, the game mode sets
`HUDClass` and owns the menu show/hide + `AdoptLoadedSave`, the
dual-format write lives in `SaveToSlot`, this doc documents both
classes and says NOT compiled, and the ticket is closed (no
ticket-tagged TODO remains in `Source` or in this doc /
`Docs/cpp-module.md`).
