// Save loader for ECHO (Unreal 5.8) — code sprint 4 (ECHO-CODE-4).
//
// Reads and writes the UE JSON form of a save (see
// Content/Python/echo_kit/save_convert.py and Docs/cpp-save-converter.md).
// The UE JSON uses the SAME field and slot names as the Python save
// (save v6), plus slot_name and the four derived fields
// (ending_lenses_earned, trial_progress, anchor_progress, scrip) —
// so a Python save converted by save_convert.py loads here, and a
// UE JSON written here converts back to a Python save.
//
// The checksum is read but NOT verified on load: the Python
// checksum is SHA-256, and the loader validates structure instead
// (version, chapter, state, ranges, types) and trusts that the
// converter already checked the checksum before writing the UE
// JSON. A UE JSON written by this loader carries NO checksum
// field — the converter adds one when converting back. (Code
// sprint 13 adds FEchoSha256 and WritePythonSave below, so the
// C++ side CAN now compute the Python checksum — but only the
// writer uses it; load-side verification is a follow-up, not a
// silent behaviour change. See Docs/cpp-pause-savewriter.md.)
//
// Tolerant load (same contract as game_state.from_dict and
// AEchoGameMode::LoadSaveFromSlot): a save NEWER than version 6 is
// refused (null + error, never a crash); unknown chapters / states
// fall back to the prologue (P / S0); headache is clamped 0..100;
// missing fields get their defaults. A file that is not JSON at all
// is refused the same way.

#pragma once

#include "CoreMinimal.h"
#include "EchoSaveLoader.generated.h"

class UEchoSaveGame;

UCLASS(BlueprintType)
class ECHO_API UEchoSaveLoader : public UObject
{
	GENERATED_BODY()

public:
	// Load a UE JSON save string into a new UEchoSaveGame (transient
	// outer — hand it to UGameplayStatics::SaveGameToSlot to persist
	// it, or adopt it as the game mode's CurrentSave). Returns null
	// and fills OutError on any refusal (not JSON, newer version,
	// bad structure). Never crashes on a bad save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	static UEchoSaveGame* LoadFromJsonString(const FString& JsonString, bool& bOutSuccess, FString& OutError);

	// Write a UEchoSaveGame out as UE JSON. The label is rebuilt
	// from the live fields (playtime accrues), and no checksum is
	// written — see the header comment. Returns false on a null save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	static bool SaveToJsonString(const UEchoSaveGame* Save, FString& OutJson);

	// File versions of the two calls above (plain text JSON files,
	// e.g. in the project's Saved dir). LoadFromFile refuses a
	// missing / unreadable file the same way as a bad save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	static UEchoSaveGame* LoadFromFile(const FString& FilePath, bool& bOutSuccess, FString& OutError);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	static bool SaveToFile(const UEchoSaveGame* Save, const FString& FilePath);

	// Structural validation of a UE JSON save string, mirroring
	// save_convert.validate_ue_dict: version, slot, chapter, state,
	// headache / playtime ranges, list and map types, dialogue and
	// erased-log entry shapes, derived-field types. False + OutError
	// naming the first problem; true when the string would load.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save", BlueprintPure)
	static bool ValidateJsonString(const FString& JsonString, FString& OutError);

	// -- Python save writer (code sprint 13, ECHO-CODE-13) -------------
	// Write a UEchoSaveGame out as a PYTHON save-v6 JSON string
	// (game_state.py to_dict format): the Python keys only (no
	// slot_name, none of the four derived fields), the label in
	// the Python format ("Chapter 12 — S3 — 6h 12m"), and a valid
	// checksum (SHA-256, first 16 hex, over the canonical JSON —
	// FEchoSha256). The string is the FILE form: Python's
	// json.dump(indent=2, sort_keys=True). Returns false on a null
	// save or a non-finite headache / playtime.
	//
	// This is the way back from C++ to Python saves: the file it
	// writes passes game_state.validate_save_dict with zero
	// errors, so the Python directors can load it directly. The
	// UE JSON sidecar (SaveToJsonString) is untouched — it still
	// carries no checksum, by design.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	static bool WritePythonSave(const UEchoSaveGame* Save, FString& OutJson);

	// File version of WritePythonSave (plain text JSON, e.g. a
	// slot file in the project's Saved dir). False when the save
	// cannot be written or the file cannot be written.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	static bool WritePythonSaveToFile(const UEchoSaveGame* Save, const FString& FilePath);

	// True for the five slot names (game_state.py SAVE_SLOTS):
	// slot_1, slot_2, slot_3, autosave, quick.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save", BlueprintPure)
	static bool IsValidSlotName(const FString& SlotName);
};
