// Pause menu for ECHO (Unreal 5.8) — code sprint 13 (ECHO-CODE-13).
//
// The pause menu is the code-behind for the UMG pause widget: it
// owns the DATA and the ACTIONS, the widget Blueprint owns the LOOK.
// Nothing here lays out a widget — a designer wires WBP_PauseMenu
// to the BlueprintImplementableEvents below, and the C++ only ever
// says "here are the settings" and "this button was pressed".
//
// What this class owns:
//   - resume: closes the menu through the game mode (which
//     unpauses — the game is paused while any menu is open, see
//     AEchoGameMode::UpdateMenuPauseState).
//   - save: opens the save menu through the game mode. The save
//     menu replaces the pause menu (the two never stack — the game
//     mode hides the pause menu when the save menu opens, and the
//     game stays paused). Closing the save menu afterwards returns
//     to gameplay, not to the pause menu — the pause menu does not
//     reappear on its own.
//   - settings: audio volumes + difficulty, wired to the game
//     mode's PlayerSettings (FEchoPlayerSettings, mirroring
//     menus.py PlayerSettings) — every change applies immediately
//     and persists to ECHO_settings.json. The other settings
//     (subtitles, colour-blind, photosensitivity, camera shake,
//     head bob, ...) travel in the same struct and are readable
//     here, but the pause menu only exposes volume + difficulty
//     controls; the rest are read through the getters for a
//     settings screen built later.
//   - quit to title: autosaves, closes the menu, and opens the
//     game mode's TitleMapName — or, when no title map is
//     assigned (there is no title level in the project yet),
//     broadcasts OnQuitToTitleRequested so a Blueprint child can
//     show the main-menu widget instead. It never deletes a save.
//
// What it deliberately does NOT own:
//   - the widget layout itself (WBP_PauseMenu), the chapter-select
//     / journal screens (menus.py — still Python specs, not C++
//     yet), or deleting a slot (not in the Python directors
//     either — a slot is overwritten, never deleted).
//
// Input: the Pause action (AEchoCharacter::PauseAction) opens the
// menu from gameplay. While the menu is open the input mode is
// UI-only, so the character's binding cannot fire — Escape closes
// the menu instead (NativeOnKeyDown below), the same key the
// player used to open it.

#pragma once

#include "CoreMinimal.h"
#include "Blueprint/UserWidget.h"
#include "EchoCombatTypes.h"
#include "EchoSettings.h"
#include "EchoPauseMenu.generated.h"

class AEchoGameMode;

UCLASS()
class ECHO_API UEchoPauseMenu : public UUserWidget
{
	GENERATED_BODY()

public:
	virtual void NativeConstruct() override;
	virtual FReply NativeOnKeyDown(const FGeometry& InGeometry, const FKeyEvent& InKeyEvent) override;

	// -- Actions (the WBP_PauseMenu button bindings) ---------------------
	// Resume: close the menu through the game mode (which
	// unpauses). Returns false when there is no game mode.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool Resume();

	// Save: open the save menu through the game mode. The pause
	// menu closes first (the two menus never stack); the game
	// stays paused while the save menu is open. Returns false
	// when the save menu cannot open (no SaveMenuClass assigned).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool OpenSaveMenu();

	// Quit to title: autosave first (best effort — a failed
	// autosave is a warning, not a refusal to quit), close the
	// menu, unpause, then open the game mode's TitleMapName. When
	// no title map is assigned, broadcasts
	// OnQuitToTitleRequested instead and stays in the level — a
	// Blueprint child shows the main-menu widget then.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Menu")
	bool QuitToTitle();

	// -- Settings (audio volume + difficulty) ----------------------------
	// Every setter applies immediately to the game mode's
	// PlayerSettings and persists to ECHO_settings.json, then
	// fires OnSettingsChanged. Volumes clamp 0..100 (the Python
	// clamps); an unknown difficulty is ignored (the Python
	// from_dict keeps its default).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetMasterVolume(int32 Volume);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetMusicVolume(int32 Volume);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetSfxVolume(int32 Volume);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetVoVolume(int32 Volume);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetAmbienceVolume(int32 Volume);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetDifficulty(EEchoDifficultyMode Difficulty);

	// Subtitles on/off (menus.py PlayerSettings.subtitles). The
	// pause menu exposes it because the subtitle toggle is a
	// one-tap setting players reach for mid-game; the rest of
	// the settings struct is read-only here.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void SetSubtitles(bool bEnabled);

	// Reset every setting to the Python defaults (master 80,
	// music 70, sfx 80, vo 90, ambience 70, subtitles on,
	// difficulty standard) and persist. Fires OnSettingsChanged.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Settings")
	void ResetSettingsToDefaults();

	// -- Settings reads (the widget binds its sliders to these) ---------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	int32 GetMasterVolume() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	int32 GetMusicVolume() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	int32 GetSfxVolume() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	int32 GetVoVolume() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	int32 GetAmbienceVolume() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	EEchoDifficultyMode GetDifficulty() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	bool GetSubtitles() const;

	// The whole settings struct, for a settings screen built
	// later (read-only here — the setters above are the writes).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Settings")
	FEchoPlayerSettings GetPlayerSettings() const;

	// -- Widget events (the WBP_PauseMenu bindings) -----------------------
	// Fired when the menu opens / closes (NativeConstruct /
	// Resume / OpenSaveMenu / QuitToTitle).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Menu")
	void OnPauseMenuOpened();

	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Menu")
	void OnPauseMenuClosed();

	// Fired after any setting changes (a setter, a reset). The
	// widget re-reads the getters above.
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Settings")
	void OnSettingsChanged();

	// Fired by QuitToTitle when no title map is assigned — the
	// Blueprint child shows the main-menu widget (there is no
	// title level in the project yet, so the C++ cannot open one).
	UFUNCTION(BlueprintImplementableEvent, Category = "ECHO|Menu")
	void OnQuitToTitleRequested();

protected:
	// The game mode in this world, or nullptr.
	AEchoGameMode* ResolveGameMode() const;

	// Apply one settings change: write it into the game mode's
	// PlayerSettings, persist the file, fire OnSettingsChanged.
	// The Func receives the settings struct to mutate; the bool
	// says whether the change was accepted (false = no persist,
	// no event — used by the difficulty setter on an unknown
	// value, though the enum cannot carry one).
	void ApplySettingsChange(TFunction<void(FEchoPlayerSettings&)> Mutate);
};
