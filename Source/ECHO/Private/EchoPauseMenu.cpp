// Pause menu — implementation.

#include "EchoPauseMenu.h"
#include "EchoGameMode.h"
#include "Input/Reply.h"
#include "InputCoreTypes.h"
#include "Kismet/GameplayStatics.h"

void UEchoPauseMenu::NativeConstruct()
{
	Super::NativeConstruct();
	OnPauseMenuOpened();
}

FReply UEchoPauseMenu::NativeOnKeyDown(const FGeometry& InGeometry, const FKeyEvent& InKeyEvent)
{
	// Escape closes the menu — the same key that opened it. The
	// character's Pause binding cannot fire while the menu is open
	// (input mode is UI-only then), so the widget owns the close
	// key. Any other key falls through to the default handling.
	if (InKeyEvent.GetKey() == EKeys::Escape)
	{
		Resume();
		return FReply::Handled();
	}
	return Super::NativeOnKeyDown(InGeometry, InKeyEvent);
}

bool UEchoPauseMenu::Resume()
{
	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode)
	{
		return false;
	}
	OnPauseMenuClosed();
	return GameMode->HidePauseMenu();
}

bool UEchoPauseMenu::OpenSaveMenu()
{
	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode)
	{
		return false;
	}
	// The game mode hides the pause menu first (the two menus
	// never stack) and the game stays paused while the save menu
	// is open. Closing the save menu afterwards returns to
	// gameplay — the pause menu does not reappear on its own.
	OnPauseMenuClosed();
	return GameMode->ShowSaveMenu();
}

bool UEchoPauseMenu::QuitToTitle()
{
	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode)
	{
		return false;
	}

	// Autosave first (best effort): quitting should never lose
	// the session. A failed autosave is a warning, not a refusal
	// to quit.
	if (!GameMode->SaveToSlot(TEXT("autosave")))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: quit to title: the autosave failed; quitting anyway."));
	}

	OnPauseMenuClosed();
	GameMode->HidePauseMenu();

	if (!GameMode->TitleMapName.IsNone())
	{
		UWorld* World = GetWorld();
		if (World)
		{
			UGameplayStatics::OpenLevel(World, GameMode->TitleMapName);
			return true;
		}
		return false;
	}

	// No title level in the project yet (there is no title map —
	// only L_Prologue_Gala, L_Riverside_Ripple and
	// L_Trial1_Riverside2008 exist). The Blueprint child shows
	// the main-menu widget instead; the game stays in the level,
	// unpaused, with the autosave written.
	UE_LOG(LogTemp, Warning, TEXT("ECHO: quit to title: no title map assigned (TitleMapName) — broadcasting OnQuitToTitleRequested for the main-menu widget."));
	OnQuitToTitleRequested();
	return true;
}

void UEchoPauseMenu::SetMasterVolume(int32 Volume)
{
	ApplySettingsChange([Volume](FEchoPlayerSettings& Settings)
	{
		Settings.MasterVolume = FMath::Clamp(Volume, 0, 100);
	});
}

void UEchoPauseMenu::SetMusicVolume(int32 Volume)
{
	ApplySettingsChange([Volume](FEchoPlayerSettings& Settings)
	{
		Settings.MusicVolume = FMath::Clamp(Volume, 0, 100);
	});
}

void UEchoPauseMenu::SetSfxVolume(int32 Volume)
{
	ApplySettingsChange([Volume](FEchoPlayerSettings& Settings)
	{
		Settings.SfxVolume = FMath::Clamp(Volume, 0, 100);
	});
}

void UEchoPauseMenu::SetVoVolume(int32 Volume)
{
	ApplySettingsChange([Volume](FEchoPlayerSettings& Settings)
	{
		Settings.VoVolume = FMath::Clamp(Volume, 0, 100);
	});
}

void UEchoPauseMenu::SetAmbienceVolume(int32 Volume)
{
	ApplySettingsChange([Volume](FEchoPlayerSettings& Settings)
	{
		Settings.AmbienceVolume = FMath::Clamp(Volume, 0, 100);
	});
}

void UEchoPauseMenu::SetDifficulty(EEchoDifficultyMode Difficulty)
{
	// The enum cannot carry an unknown value, so this always
	// applies — the "unknown difficulty is ignored" rule lives
	// in the settings file load (FromJson), not here.
	ApplySettingsChange([Difficulty](FEchoPlayerSettings& Settings)
	{
		Settings.Difficulty = Difficulty;
	});
}

void UEchoPauseMenu::SetSubtitles(bool bEnabled)
{
	ApplySettingsChange([bEnabled](FEchoPlayerSettings& Settings)
	{
		Settings.bSubtitles = bEnabled;
	});
}

void UEchoPauseMenu::ResetSettingsToDefaults()
{
	ApplySettingsChange([](FEchoPlayerSettings& Settings)
	{
		Settings = FEchoPlayerSettings();
	});
}

int32 UEchoPauseMenu::GetMasterVolume() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings.MasterVolume : FEchoPlayerSettings().MasterVolume;
}

int32 UEchoPauseMenu::GetMusicVolume() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings.MusicVolume : FEchoPlayerSettings().MusicVolume;
}

int32 UEchoPauseMenu::GetSfxVolume() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings.SfxVolume : FEchoPlayerSettings().SfxVolume;
}

int32 UEchoPauseMenu::GetVoVolume() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings.VoVolume : FEchoPlayerSettings().VoVolume;
}

int32 UEchoPauseMenu::GetAmbienceVolume() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings.AmbienceVolume : FEchoPlayerSettings().AmbienceVolume;
}

EEchoDifficultyMode UEchoPauseMenu::GetDifficulty() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->GetDifficulty() : EEchoDifficultyMode::Normal;
}

bool UEchoPauseMenu::GetSubtitles() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings.bSubtitles : true;
}

FEchoPlayerSettings UEchoPauseMenu::GetPlayerSettings() const
{
	AEchoGameMode* GameMode = ResolveGameMode();
	return GameMode ? GameMode->PlayerSettings : FEchoPlayerSettings();
}

AEchoGameMode* UEchoPauseMenu::ResolveGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(UGameplayStatics::GetGameMode(World));
}

void UEchoPauseMenu::ApplySettingsChange(TFunction<void(FEchoPlayerSettings&)> Mutate)
{
	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode)
	{
		return;
	}
	Mutate(GameMode->PlayerSettings);
	GameMode->SavePlayerSettings();
	OnSettingsChanged();
}
