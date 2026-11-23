// Game mode for ECHO (Unreal 5.8).
//
// Owns the session: which campaign is loaded, which chapter and
// timeline state the player is in, and the save slot. The timeline
// state machine itself is the S0..S5 order from timeline.py; the
// actual SHIFT (validation, ripple recording, headache) lives in
// ATimeTravelManager — the game mode only applies a state once the
// manager has approved it.
//
// Save flow (mirrors game_state.py):
//   BeginPlay -> try the default slot; nothing there -> fresh game.
//   SaveToSlot / LoadSaveFromSlot -> UGameplayStatics slot functions.
//   A save with a version NEWER than this build is refused (logged,
//   fresh game started) — the Python's tolerant-load rule: never
//   crash the game on a bad save, just say so.
// Playtime accrues every tick while a save is loaded, matching the
// Python's record_playtime() on save.
//
// Fail state (ECHO-CODE-7): the game mode owns the
// UEchoFailStateListener component, which binds to every encounter
// director's OnEncounterFailed and replays the checkpoint beat.
// Being seen resets the beat, never a death — see
// Docs/cpp-failstate.md.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "EchoTimelineTypes.h"
#include "EchoGameMode.generated.h"

class AEchoCharacter;
class UEchoFailStateListener;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnTimelineStateChanged, ETimelineState, OldState, ETimelineState, NewState);

UCLASS()
class ECHO_API AEchoGameMode : public AGameModeBase
{
	GENERATED_BODY()

public:
	AEchoGameMode();

	virtual void BeginPlay() override;
	virtual void Tick(float DeltaTime) override;

	// -- Save slots (game_state.py SAVE_SLOTS) -------------------------
	// Slot names: "slot_1", "slot_2", "slot_3", "autosave", "quick".
	// The quick slot is separate from the manual slots, so a
	// quick-save never overwrites a named save the player cares about.

	// Load a slot into CurrentSave. Missing / corrupt / newer-version
	// -> returns false and CurrentSave is a fresh game.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool LoadSaveFromSlot(const FString& SlotName, int32 UserIndex = 0);

	// Write CurrentSave into a slot. Updates the slot label first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool SaveToSlot(const FString& SlotName, int32 UserIndex = 0);

	// Quick-save to the dedicated quick slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool QuickSave(int32 UserIndex = 0);

	// Quick-load from the dedicated quick slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool QuickLoad(int32 UserIndex = 0);

	// Start over: fresh save in the default slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void StartNewGame();

	// -- Chapter / timeline state ----------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	ETimelineState GetTimelineState() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	FName GetCurrentChapter() const;

	// Set the chapter (validated against the chapter order; unknown
	// chapters are rejected, never crash). Does NOT change the
	// timeline state — chapter and state move together through the
	// chapter map, and ApplyTimelineState is the state side.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void SetChapter(FName Chapter);

	// Apply a new timeline state. Called by ATimeTravelManager AFTER
	// it validates the shift; direct calls from anywhere else are a
	// bug (the manager is the gate). Broadcasts OnTimelineStateChanged.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void ApplyTimelineState(ETimelineState NewState);

	// The save this session is playing on. Never null after BeginPlay.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Save")
	TObjectPtr<UEchoSaveGame> CurrentSave = nullptr;

	// Slot loaded at BeginPlay when one exists.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Save")
	FString DefaultSaveSlot = TEXT("slot_1");

	// Fired whenever the timeline state actually changes.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Game")
	FOnTimelineStateChanged OnTimelineStateChanged;

	// The fail-state listener (ECHO-CODE-7): binds to every
	// encounter director's OnEncounterFailed and replays the
	// checkpoint beat on a failed encounter. Created with the game
	// mode, so it exists before any level's BeginPlay runs. Read
	// FailCount / LastFailedEncounterId on it for the HUD.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<UEchoFailStateListener> FailStateListener = nullptr;

	// Chapter -> (map, entry state), mirroring game_state.py
	// CHAPTER_MAP. Convenience accessor for Blueprint / level code.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	static bool GetChapterEntry(FName Chapter, FEchoChapterEntry& OutEntry);

protected:
	// Fresh save with the prologue defaults.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	UEchoSaveGame* CreateFreshSave();
};
