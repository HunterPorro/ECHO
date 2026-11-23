// Save / load menu for ECHO (Unreal 5.8) — code sprint 11 (ECHO-CODE-11).
//
// The save menu is the code-behind for the UMG save/load widget: it
// owns the DATA and the ACTIONS, the widget Blueprint owns the LOOK.
// Nothing here lays out a widget — a designer wires WBP_SaveMenu to
// the BlueprintImplementableEvents below (one row per slot, built
// from FEchoSaveSlotInfo), and the C++ only ever says "here are the
// slots" and "this slot loaded / saved".
//
// What this class owns:
//   - the slot list: the five slots from game_state.py SAVE_SLOTS
//     (slot_1, slot_2, slot_3, autosave, quick), read from the
//     JSON slot files in the project's Saved dir — the same
//     SLOT_FILENAMES the Python directors use
//     (ECHO_save_slot1.json, ..._slot2, ..._slot3, ..._autosave,
//     ECHO_save_quick.json). The Python directors are the source
//     of truth for the slot names and the filenames; this class
//     only restates them.
//   - one row per slot: the label (the loaded save's
//     BuildSlotLabel, mirroring game_state.py
//     slot_label_for_dict: "Ch. 12 — S3 — 6h 12m"), validity
//     (mirroring save_integrity_report: valid / corrupt / empty,
//     with the first validation error as the reason), chapter,
//     state, beats / quests / erased counts, headache, playtime.
//   - load / save: through UEchoSaveLoader (the JSON files) and
//     the game mode (the USaveGame slots). See the dual-format
//     note in Docs/cpp-hud-menus.md — the two formats are kept in
//     sync by the game mode's SaveToSlot, so a slot saved here
//     loads in both.
//
// What it deliberately does NOT own:
//   - the widget layout itself (WBP_SaveMenu), the pause menu
//     (the game mode's ShowSaveMenu pauses the game while this
//     menu is open — that is the pause behaviour for this menu,
//     not a separate pause screen), or the chapter-select /
//     settings / journal screens (menus.py — still Python specs,
//     not C++ yet).
//   - deleting a slot is OWNED here since code sprint 33
//     (ECHO-CODE-33): DeleteSlot below, through the game mode's
//     DeleteSaveSlot — both formats, with the loaded-slot
//     refusal. See Docs/cpp-save-delete.md.

#pragma once

#include "CoreMinimal.h"
#include "Blueprint/UserWidget.h"
#include "EchoTimelineTypes.h"
#include "EchoSaveMenu.generated.h"

class AEchoGameMode;
class UEchoSaveGame;

// One row of the save menu (game_state.py slot_summary_file).
USTRUCT(BlueprintType)
struct FEchoSaveSlotInfo
{
	GENERATED_BODY()

	// Slot id: "slot_1", "slot_2", "slot_3", "autosave", "quick".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FString SlotName;

	// Human-readable label, e.g. "Ch. 12 — S3 — 6h 12m"
	// (UEchoSaveGame::BuildSlotLabel, mirroring
	// game_state.py slot_label_for_dict). "Empty slot" when the
	// slot has no save, "Corrupt save" when it fails validation.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FText SlotLabel;

	// True when no save file exists for this slot.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	bool bIsEmpty = true;

	// True when a save exists and passes validation
	// (game_state.py save_integrity_report: valid). False for an
	// empty slot and for a corrupt one — read ErrorMessage to
	// tell them apart.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	bool bIsValid = false;

	// Chapter / state of the save ("?" when empty or corrupt).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FName Chapter = TEXT("?");

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	ETimelineState TimelineState = ETimelineState::Invalid;

	// Progress counts from the save (0 when empty or corrupt).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	int32 BeatsDone = 0;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	int32 QuestsDone = 0;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	int32 ErasedCount = 0;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	float Headache = 0.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	float PlaytimeSeconds = 0.0f;

	// First validation error, mirroring save_integrity_report's
	// missing_fields. Empty when the slot is valid or empty.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Save")
	FString ErrorMessage;
};

UCLASS()
class ECHO_API UEchoSaveMenu : public UUserWidget
{
	GENERATED_BODY()

public:
	virtual void NativeConstruct() override;

	// -- Slot names / files (game_state.py SAVE_SLOTS /
	// SLOT_FILENAMES — the Python directors are the source of
	// truth; this class only restates them) -----------------------

	// The five slot ids, in menu order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	static TArray<FString> GetSlotNames();

	// The JSON filename for a slot, e.g. "ECHO_save_slot1.json".
	// Empty when the slot id is unknown.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	static FString GetSlotFileName(const FString& SlotName);

	// The directory the JSON slot files live in: the project's
	// Saved dir (FPaths::ProjectSavedDir).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	static FString GetSaveDirectory();

	// Full path to a slot's JSON file. Empty when the slot id is
	// unknown.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	static FString GetSlotFilePath(const FString& SlotName);

	// -- The slot list -------------------------------------------------
	// Rebuild the slot list from the files on disk and broadcast
	// OnSlotListRefreshed. Call it when the menu opens and after
	// every load / save, so the rows never go stale.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	TArray<FEchoSaveSlotInfo> RefreshSlotList();

	// The last refreshed list (empty until RefreshSlotList runs).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Save")
	TArray<FEchoSaveSlotInfo> SlotInfos;

	// One row from the last refreshed list, or an empty row with
	// just the slot id when the slot is unknown.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Save")
	FEchoSaveSlotInfo GetSlotInfo(const FString& SlotName) const;

	// -- Load / save -----------------------------------------------------
	// Load a slot into the game mode's CurrentSave. Reads the JSON
	// slot file through UEchoSaveLoader and adopts it (the game
	// mode persists it to the USaveGame slot too, so both formats
	// agree). When no JSON file exists for the slot, falls back to
	// the game mode's USaveGame slot of the same name. A corrupt
	// JSON file is refused — the menu shows it as corrupt and
	// never loads it. Returns false on any refusal.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool LoadSlot(const FString& SlotName, int32 UserIndex = 0);

	// Save the game mode's CurrentSave into a slot. Writes through
	// the game mode's SaveToSlot, which persists the USaveGame
	// slot AND the JSON slot file, so the row updates from the
	// same write. Refreshes the list afterwards. Returns false
	// when there is no save to write (no game mode / no save).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool SaveSlot(const FString& SlotName, int32 UserIndex = 0);

	// Delete a slot, both formats, through the game mode's
	// DeleteSaveSlot (ECHO-CODE-33): the USaveGame slot AND
	// the JSON sidecar (+ its .bak chain). Refuses an unknown
	// slot name and the slot CurrentSave was loaded from or
	// last saved to — the game mode owns both refusals, this
	// only forwards the call and refreshes the list. A slot
	// that never existed counts as deleted, so the row reads
	// "Empty slot" at once. Returns false on any refusal or
	// when either format survives the delete.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool DeleteSlot(const FString& SlotName, int32 UserIndex = 0);

	// -- Widget events (the WBP_SaveMenu bindings) -----------------------
	// Fired after the slot list is rebuilt (menu open, after a
	// load, after a save). The widget rebuilds its rows from this.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Save")
	void OnSlotListRefreshed(const TArray<FEchoSaveSlotInfo>& Slots);

	// Fired after a load / save attempt, with the result. The
	// widget shows the failure (or closes the menu on success).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Save")
	void OnSlotLoaded(const FString& SlotName, bool bSuccess);

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Save")
	void OnSlotSaved(const FString& SlotName, bool bSuccess);

	// Fired after a delete attempt, with the result. The widget
	// shows the failure (a refused delete names the reason in
	// the log — unknown slot, or the loaded slot); the list is
	// already refreshed by then, so a success shows the row as
	// "Empty slot" at once.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Save")
	void OnSlotDeleted(const FString& SlotName, bool bSuccess);

protected:
	// Build one row: empty when no file, corrupt (with the first
	// error) when validation fails, full when it loads.
	FEchoSaveSlotInfo BuildSlotInfo(const FString& SlotName) const;

	// The game mode in this world, or nullptr.
	AEchoGameMode* ResolveGameMode() const;
};
