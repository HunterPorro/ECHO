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
#include "EchoSettings.h"
#include "EchoTimelineTypes.h"
#include "EchoGameMode.generated.h"

class AEchoCharacter;
class AEchoCinematicDirector;
class AEchoSetPieceDirector;
class ATimeTravelManager;
class UEchoAudioDirector;
class UEchoFailStateListener;
class UEchoPauseMenu;
class UEchoSaveGame;
class UEchoSaveMenu;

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

	// Adopt a save loaded from outside the USaveGame slots (the
	// save menu's UEchoSaveLoader path): make it the CurrentSave
	// and persist it to the USaveGame slot of the same name, so
	// the JSON file and the USaveGame slot agree afterwards.
	// Returns false on a null save (nothing is adopted).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool AdoptLoadedSave(UEchoSaveGame* LoadedSave, const FString& SlotName, int32 UserIndex = 0);

	// Start over: fresh save in the default slot.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Game")
	void StartNewGame();

	// -- Chapter / timeline state ----------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	ETimelineState GetTimelineState() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	FName GetCurrentChapter() const;

	// True while any placed encounter director is in its Active
	// state (ECHO-CODE-3, headache recovery): the player is "in
	// danger" while a fight is live, and the headache meter does
	// not recover then. No directors placed, or none active, means
	// the player is out of danger.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	bool IsInDanger() const;

	// True while the player character is holding Timeline Sight
	// (ECHO-CODE-3, headache recovery): the meter does not recover
	// while the sight is draining it. False with no player pawn.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	bool IsTimelineSightActive() const;

	// Set the chapter (validated against the chapter order; unknown
	// chapters are rejected, never crash). Does NOT change the
	// timeline state — chapter and state move together through the
	// chapter map, and ApplyTimelineState is the state side.
	// A real chapter change also resets the headache meter to 0
	// (ECHO-CODE-3): a new chapter is a rest point. Setting the
	// same chapter again does not reset it.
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

	// Headache recovery rate, per second (ECHO-CODE-3). A design
	// value — the Python directors define no recovery rate, and
	// sprint 6 left the meter with no way down at all. 1/s means a
	// full meter takes 100 s of calm play to clear; Timeline Sight
	// drains at 2/s and a shift costs +10, so the meter still
	// bites when it is used hard. Tune it in the editor. Recovery
	// pauses while Timeline Sight is held or an encounter is
	// active, and the meter resets fully on a chapter change
	// (see Tick / SetChapter).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Game")
	float HeadacheRecoveryRate = 1.0f;

	// The fail-state listener (ECHO-CODE-7): binds to every
	// encounter director's OnEncounterFailed and replays the
	// checkpoint beat on a failed encounter. Created with the game
	// mode, so it exists before any level's BeginPlay runs. Read
	// FailCount / LastFailedEncounterId on it for the HUD.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<UEchoFailStateListener> FailStateListener = nullptr;

	// The audio director (ECHO-CODE-17): the one place that
	// plays music, SFX, and ambience, and drives the lighting
	// rig for the set-piece hooks. Created with the game mode,
	// so it exists before any level's BeginPlay runs. The
	// cinematic and set-piece directors find it through
	// GetAudioDirector; with the template game mode there is
	// no audio director, and the cues simply do not play.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	TObjectPtr<UEchoAudioDirector> AudioDirector = nullptr;

	// The audio director, or nullptr when the level runs the
	// template game mode (no audio director). Level and
	// director code null-checks it before playing anything.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	UEchoAudioDirector* GetAudioDirector() const { return AudioDirector; }

	// -- Cinematics / set pieces (ECHO-CODE-10) -------------------------
	// The game mode is the entry point level code calls: it finds
	// the placed director in the world and starts the sequence or
	// piece by id. False when no director is placed (the level
	// never placed one) or the id is unknown — the log says which.
	// A cinematic takes the view target and player input while it
	// plays and hands both back on finish or skip.

	// Play a cinematic sequence by id.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool PlayCinematic(FName SequenceId);

	// Skip the cinematic currently playing. False when none is playing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool SkipCinematic();

	// Play a set piece by id.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool PlaySetPiece(FName PieceId);

	// Play the set piece staged for a beat. False when no piece is
	// staged for that beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool PlaySetPieceForBeat(FName BeatId);

	// The placed set-piece director, or nullptr when the level
	// placed none. Level code uses this to drive the four state
	// machines the director owns (PortalSurge, BreachRun,
	// TermiteWatch, LockHold — ECHO-CODE-12).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	AEchoSetPieceDirector* GetSetPieceDirector();

	// The placed time-travel manager, or nullptr when the level
	// placed none. Level code uses this for jumps and the level
	// loader (ECHO-CODE-12).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	ATimeTravelManager* GetTimeTravelManager();

	// Jump to an anchor AND load its map, in one call (the
	// loader's LoadAnchorMap): the jump gates run first, then
	// the jump, then the map load. False when the jump is
	// refused or no manager is placed. JumpToAnchor alone (on
	// the manager) jumps without loading when its
	// bLoadLevelOnJump flag is off.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimeTravel")
	bool TravelToAnchor(FName AnchorId);

	// -- HUD + save menu (ECHO-CODE-11) ----------------------------------
	// The HUD class this game mode spawns: AEchoHUD (the in-game
	// HUD code-behind). Set in the constructor — a Blueprint child
	// of this game mode can override HUDClass with a WBP_HUD
	// subclass if it needs a different HUD.
	//
	// The save menu widget class, assigned in the editor (a
	// Blueprint child of UEchoSaveMenu, e.g. WBP_SaveMenu).
	// Null until a designer assigns it — ShowSaveMenu logs and
	// returns false then, it never creates a bare UUserWidget.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Menu")
	TSubclassOf<UEchoSaveMenu> SaveMenuClass = nullptr;

	// The save menu currently open, or nullptr.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Menu")
	TObjectPtr<UEchoSaveMenu> ActiveSaveMenu = nullptr;

	// Open the save menu: create the widget from SaveMenuClass,
	// add it to the viewport, switch input to UI-only, and pause
	// the game. False when no menu class is assigned or there is
	// no player controller. Opening it twice is a no-op (true).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool ShowSaveMenu();

	// Close the save menu: remove it from the viewport, restore
	// game-only input, and unpause — but only when no other menu
	// is open (the pause menu may be open underneath; the game
	// stays paused then — see UpdateMenuPauseState). False when
	// no menu is open.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool HideSaveMenu();

	// True while the save menu is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Menu")
	bool IsSaveMenuOpen() const { return ActiveSaveMenu != nullptr; }

	// -- Pause menu (ECHO-CODE-13) ---------------------------------------
	// The pause menu widget class, assigned in the editor (a
	// Blueprint child of UEchoPauseMenu, e.g. WBP_PauseMenu).
	// Null until a designer assigns it — ShowPauseMenu logs and
	// returns false then, it never creates a bare UUserWidget.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Menu")
	TSubclassOf<UEchoPauseMenu> PauseMenuClass = nullptr;

	// The pause menu currently open, or nullptr.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Menu")
	TObjectPtr<UEchoPauseMenu> ActivePauseMenu = nullptr;

	// Open the pause menu: create the widget from PauseMenuClass,
	// add it to the viewport, switch input to UI-only, and pause
	// the game. Closes the save menu first (the two menus never
	// stack — the game stays paused throughout). False when no
	// menu class is assigned or there is no player controller.
	// Opening it twice is a no-op (true).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool ShowPauseMenu();

	// Close the pause menu: remove it from the viewport, restore
	// game-only input, and unpause — but only when no other menu
	// is open (see UpdateMenuPauseState). False when no menu is
	// open.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool HidePauseMenu();

	// Toggle the pause menu: open it when closed, close it when
	// open. The Pause action (AEchoCharacter::PauseAction) calls
	// this. While a menu is open the input mode is UI-only, so
	// the action cannot fire then — the widget's Escape key
	// closes the menu instead.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool TogglePauseMenu();

	// True while the pause menu is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Menu")
	bool IsPauseMenuOpen() const { return ActivePauseMenu != nullptr; }

	// True while any menu is open (pause or save). The game is
	// paused exactly while this is true.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Menu")
	bool IsAnyMenuOpen() const { return ActivePauseMenu != nullptr || ActiveSaveMenu != nullptr; }

	// The title map QuitToTitle opens (UEchoPauseMenu). Empty by
	// default: there is no title level in the project yet (only
	// L_Prologue_Gala, L_Riverside_Ripple and
	// L_Trial1_Riverside2008 exist), so quitting with no map
	// assigned broadcasts OnQuitToTitleRequested instead and the
	// Blueprint child shows the main-menu widget.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Menu")
	FName TitleMapName = NAME_None;

	// -- Player settings (ECHO-CODE-13) ----------------------------------
	// The session settings (FEchoPlayerSettings, mirroring
	// menus.py PlayerSettings): audio volumes, subtitles,
	// difficulty, colour-blind mode, photosensitivity, camera
	// shake, head bob, ... Loaded from ECHO_settings.json in
	// BeginPlay (missing / corrupt file -> the Python defaults),
	// saved on every change. Settings live here, never in the
	// campaign save — the Python rule (menus.py).
	UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "ECHO|Settings")
	FEchoPlayerSettings PlayerSettings;

	// Load the settings from ECHO_settings.json (defaults when
	// the file is missing or corrupt). Called in BeginPlay; the
	// pause menu never calls it (it writes through
	// SavePlayerSettings instead).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void LoadPlayerSettings();

	// Persist the current settings to ECHO_settings.json. False
	// when the write fails.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	bool SavePlayerSettings();

	// The session difficulty (PlayerSettings.Difficulty). The
	// pause menu sets it; the encounter directors keep their
	// per-placement Difficulty, which still wins per encounter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	EEchoDifficultyMode GetDifficulty() const { return PlayerSettings.Difficulty; }

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetDifficulty(EEchoDifficultyMode Difficulty);

	// Write CurrentSave as a PYTHON save-v6 file to a slot's JSON
	// path (UEchoSaveLoader::WritePythonSaveToFile) — the way back
	// from C++ to Python saves. The file passes
	// game_state.validate_save_dict with zero errors, so the
	// Python directors can load it directly. This is an explicit
	// export, not part of SaveToSlot: SaveToSlot keeps writing
	// the UE JSON sidecar (no checksum, by design).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	bool WritePythonSaveToSlot(const FString& SlotName);

	// The pause state lives in one place: the game is paused
	// exactly while a menu is open. Every show / hide goes
	// through here, so switching menus (pause -> save, save ->
	// pause) never unpauses mid-switch, and closing the last
	// open menu always unpauses.
	void UpdateMenuPauseState();

	// Chapter -> (map, entry state), mirroring game_state.py
	// CHAPTER_MAP. Convenience accessor for Blueprint / level code.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Game")
	static bool GetChapterEntry(FName Chapter, FEchoChapterEntry& OutEntry);

protected:
	// Fresh save with the prologue defaults.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Save")
	UEchoSaveGame* CreateFreshSave();
};
