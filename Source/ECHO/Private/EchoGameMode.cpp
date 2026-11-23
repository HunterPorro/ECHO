// Game mode — implementation.

#include "EchoGameMode.h"
#include "EchoAudioDirector.h"
#include "EchoCharacter.h"
#include "EchoCinematicDirector.h"
#include "EchoEncounterDirector.h"
#include "EchoFailStateListener.h"
#include "EchoHUD.h"
#include "EchoLevelLoader.h"
#include "EchoPauseMenu.h"
#include "EchoSaveGame.h"
#include "EchoSaveLoader.h"
#include "EchoSaveMenu.h"
#include "EchoSetPieceDirector.h"
#include "TimeTravelManager.h"
#include "Blueprint/UserWidget.h"
#include "EngineUtils.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"

AEchoGameMode::AEchoGameMode()
{
	PrimaryActorTick.bCanEverTick = true;

	// The C++ character is the default pawn. The template Blueprint
	// character stays in the project as a fallback until this class
	// is proven in PIE (see Docs/cpp-module.md).
	DefaultPawnClass = AEchoCharacter::StaticClass();

	// The HUD is the C++ code-behind (ECHO-CODE-11): the game mode
	// spawns AEchoHUD, and the WBP_HUD widget binds to its events.
	HUDClass = AEchoHUD::StaticClass();

	// The fail-state listener (ECHO-CODE-7): a component on the
	// game mode, so it exists before any level's BeginPlay and can
	// bind to every placed encounter director in its own BeginPlay.
	FailStateListener = CreateDefaultSubobject<UEchoFailStateListener>(TEXT("FailStateListener"));

	// The audio director (ECHO-CODE-17): a component on the game
	// mode, so it exists before any level's BeginPlay and the
	// cinematic / set-piece directors can find it through
	// GetAudioDirector. It plays nothing on its own — the
	// directors call into it.
	AudioDirector = CreateDefaultSubobject<UEchoAudioDirector>(TEXT("AudioDirector"));
}

void AEchoGameMode::BeginPlay()
{
	Super::BeginPlay();

	// Settings first (ECHO-CODE-13): the pause menu reads them,
	// and the session difficulty comes from the file (or the
	// Python defaults when the file is missing / corrupt).
	LoadPlayerSettings();

	// Continue if a save exists, fresh game if not. LoadSaveFromSlot
	// already falls back to a fresh save on any failure.
	LoadSaveFromSlot(DefaultSaveSlot);

	// Level-load finish (ECHO-CODE-12, GameInstance home since
	// ECHO-CODE-14): a hard OpenLevel destroys the old level's
	// time-travel manager, so the loader's pending map survives
	// on the GameInstance (process-lifetime statics on the loader
	// class are only the fallback when a world runs the default
	// GameInstance). The new level's manager reports the load
	// finished here — a non-matching map is a normal level start
	// and does nothing.
	if (ATimeTravelManager* Manager = GetTimeTravelManager())
	{
		if (Manager->LevelLoader)
		{
			Manager->LevelLoader->NotifyLevelLoaded(FName(*GetWorld()->GetMapName()));
		}
	}
}

void AEchoGameMode::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Playtime accrues while a save is loaded (game_state.py
	// record_playtime, called on save there; here it accrues live so
	// a crash still leaves the last written total close to true).
	if (CurrentSave && DeltaTime > 0.0f)
	{
		CurrentSave->AddPlaytime(DeltaTime);

		// Headache recovery (ECHO-CODE-3): the meter drains back
		// slowly, but only out of danger — not while Timeline Sight
		// is held (it is draining the meter) and not while an
		// encounter is active. AddHeadache clamps at 0, so a
		// negative amount is a recovery. A meter at 100 still
		// needs ~100 s of calm play to clear at the default rate.
		if (CurrentSave->Headache > 0.0f && !IsInDanger() && !IsTimelineSightActive())
		{
			CurrentSave->AddHeadache(-HeadacheRecoveryRate * DeltaTime);
		}
	}
}

bool AEchoGameMode::PlayCinematic(FName SequenceId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoCinematicDirector> It(World); It; ++It)
	{
		return It->PlaySequence(SequenceId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no cinematic director is placed in the level — cannot play '%s'."),
		*SequenceId.ToString());
	return false;
}

bool AEchoGameMode::SkipCinematic()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoCinematicDirector> It(World); It; ++It)
	{
		if (It->IsPlaying())
		{
			It->SkipSequence();
			return true;
		}
		return false;
	}
	return false;
}

bool AEchoGameMode::PlaySetPiece(FName PieceId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return It->PlayPiece(PieceId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no set-piece director is placed in the level — cannot play '%s'."),
		*PieceId.ToString());
	return false;
}

bool AEchoGameMode::PlaySetPieceForBeat(FName BeatId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return It->TriggerForBeat(BeatId);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoGameMode: no set-piece director is placed in the level — cannot trigger the piece for beat '%s'."),
		*BeatId.ToString());
	return false;
}

AEchoSetPieceDirector* AEchoGameMode::GetSetPieceDirector()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

ATimeTravelManager* AEchoGameMode::GetTimeTravelManager()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<ATimeTravelManager> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

bool AEchoGameMode::TravelToAnchor(FName AnchorId)
{
	ATimeTravelManager* Manager = GetTimeTravelManager();
	if (!Manager)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoGameMode: no time-travel manager is placed in the level — cannot travel to '%s'."),
			*AnchorId.ToString());
		return false;
	}
	if (!Manager->LevelLoader)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoGameMode: the time-travel manager has no level loader — cannot travel to '%s'."),
			*AnchorId.ToString());
		return false;
	}
	return Manager->LevelLoader->LoadAnchorMap(AnchorId);
}

bool AEchoGameMode::IsInDanger() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		if (It->EncounterState == EEchoEncounterState::Active)
		{
			return true;
		}
	}
	return false;
}

bool AEchoGameMode::IsTimelineSightActive() const
{
	APawn* PlayerPawn = UGameplayStatics::GetPlayerCharacter(GetWorld(), 0);
	AEchoCharacter* Character = Cast<AEchoCharacter>(PlayerPawn);
	return Character && Character->bIsTimelineSightActive;
}

UEchoSaveGame* AEchoGameMode::CreateFreshSave()
{
	UEchoSaveGame* FreshSave = Cast<UEchoSaveGame>(UGameplayStatics::CreateSaveGameObject(UEchoSaveGame::StaticClass()));
	if (FreshSave)
	{
		FreshSave->SlotName = DefaultSaveSlot;
		FreshSave->SlotLabel = FreshSave->BuildSlotLabel();
	}
	return FreshSave;
}

void AEchoGameMode::StartNewGame()
{
	CurrentSave = CreateFreshSave();
}

bool AEchoGameMode::LoadSaveFromSlot(const FString& SlotName, int32 UserIndex)
{
	USaveGame* Loaded = UGameplayStatics::LoadGameFromSlot(SlotName, UserIndex);
	UEchoSaveGame* EchoSave = Cast<UEchoSaveGame>(Loaded);

	if (!EchoSave)
	{
		// Missing or corrupt (or a save from another game): fresh
		// game, never a crash. Mirrors game_state.py GameState.load()
		// falling back through the backup chain to a fresh state.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: no usable save in slot '%s'; starting fresh."), *SlotName);
		CurrentSave = CreateFreshSave();
		return false;
	}

	if (EchoSave->SaveFileVersion > UEchoSaveGame::SaveVersion)
	{
		// Newer than this build. The Python loads tolerantly and says
		// so; the C++ refuses the slot (a newer save may carry fields
		// this build cannot honour) and starts fresh instead.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: save in slot '%s' is version %d, newer than this build (%d); starting fresh."),
			*SlotName, EchoSave->SaveFileVersion, UEchoSaveGame::SaveVersion);
		CurrentSave = CreateFreshSave();
		return false;
	}

	CurrentSave = EchoSave;
	CurrentSave->SlotName = SlotName;
	return true;
}

bool AEchoGameMode::SaveToSlot(const FString& SlotName, int32 UserIndex)
{
	if (!CurrentSave)
	{
		return false;
	}

	CurrentSave->SlotName = SlotName;
	CurrentSave->SlotLabel = CurrentSave->BuildSlotLabel();
	const bool bSaved = UGameplayStatics::SaveGameToSlot(CurrentSave, SlotName, UserIndex);
	if (!bSaved)
	{
		return false;
	}

	// Dual-format save (ECHO-CODE-11): the USaveGame slot above is
	// the C++ runtime's format, and the JSON slot file is the
	// Python directors' format (game_state.py SLOT_FILENAMES).
	// Writing both here — the one place every save goes through —
	// keeps them in sync, so the save menu lists what the game
	// actually saved and the Python directors can read it back.
	// A JSON write failure is a warning, not a failed save: the
	// USaveGame slot is authoritative for the C++ game.
	if (!UEchoSaveLoader::SaveToFile(CurrentSave, UEchoSaveMenu::GetSlotFilePath(SlotName)))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: saved slot '%s' as a USaveGame, but the JSON sidecar failed to write."), *SlotName);
	}
	return true;
}

bool AEchoGameMode::AdoptLoadedSave(UEchoSaveGame* LoadedSave, const FString& SlotName, int32 UserIndex)
{
	if (!LoadedSave)
	{
		return false;
	}
	CurrentSave = LoadedSave;
	CurrentSave->SlotName = SlotName;
	CurrentSave->SlotLabel = CurrentSave->BuildSlotLabel();

	// Persist it through SaveToSlot, so the USaveGame slot and
	// the JSON sidecar are both written from this same save.
	return SaveToSlot(SlotName, UserIndex);
}

bool AEchoGameMode::ShowSaveMenu()
{
	if (ActiveSaveMenu)
	{
		return true;
	}
	// The two menus never stack: opening the save menu from the
	// pause menu closes the pause menu first. The game stays
	// paused throughout (UpdateMenuPauseState, below).
	if (ActivePauseMenu)
	{
		ActivePauseMenu->RemoveFromParent();
		ActivePauseMenu = nullptr;
	}
	if (!SaveMenuClass)
	{
		UE_LOG(LogTemp, Warning, TEXT("AEchoGameMode: no save menu class assigned (SaveMenuClass) — assign a WBP_SaveMenu Blueprint child of UEchoSaveMenu in the editor."));
		return false;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	APlayerController* PlayerController = World->GetFirstPlayerController();
	if (!PlayerController)
	{
		return false;
	}

	UEchoSaveMenu* Menu = CreateWidget<UEchoSaveMenu>(PlayerController, SaveMenuClass);
	if (!Menu)
	{
		return false;
	}
	ActiveSaveMenu = Menu;
	ActiveSaveMenu->AddToViewport();
	ActiveSaveMenu->RefreshSlotList();

	// UI-only input while the menu is open, and the game paused
	// while any menu is open (UpdateMenuPauseState). The pause
	// menu is the other screen that pauses the game (ECHO-CODE-13);
	// the two menus never stack.
	FInputModeUIOnly InputMode;
	InputMode.SetWidgetToFocus(ActiveSaveMenu->TakeWidget());
	PlayerController->SetInputMode(InputMode);
	PlayerController->bShowMouseCursor = true;
	UpdateMenuPauseState();
	return true;
}

bool AEchoGameMode::HideSaveMenu()
{
	if (!ActiveSaveMenu)
	{
		return false;
	}
	ActiveSaveMenu->RemoveFromParent();
	ActiveSaveMenu = nullptr;

	UWorld* World = GetWorld();
	if (World)
	{
		if (APlayerController* PlayerController = World->GetFirstPlayerController())
		{
			PlayerController->SetInputMode(FInputModeGameOnly());
			PlayerController->bShowMouseCursor = false;
		}
		// Unpause only when no other menu is open (the pause
		// menu may still be up — it never is here, since
		// ShowSaveMenu closed it, but the rule is the same
		// everywhere: see UpdateMenuPauseState).
		UpdateMenuPauseState();
	}
	return true;
}

bool AEchoGameMode::ShowPauseMenu()
{
	if (ActivePauseMenu)
	{
		return true;
	}
	// The two menus never stack: opening the pause menu from the
	// save menu closes the save menu first. The game stays paused
	// throughout.
	if (ActiveSaveMenu)
	{
		ActiveSaveMenu->RemoveFromParent();
		ActiveSaveMenu = nullptr;
	}
	if (!PauseMenuClass)
	{
		UE_LOG(LogTemp, Warning, TEXT("AEchoGameMode: no pause menu class assigned (PauseMenuClass) — assign a WBP_PauseMenu Blueprint child of UEchoPauseMenu in the editor."));
		return false;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	APlayerController* PlayerController = World->GetFirstPlayerController();
	if (!PlayerController)
	{
		return false;
	}

	UEchoPauseMenu* Menu = CreateWidget<UEchoPauseMenu>(PlayerController, PauseMenuClass);
	if (!Menu)
	{
		return false;
	}
	ActivePauseMenu = Menu;
	ActivePauseMenu->AddToViewport();

	// UI-only input while the menu is open (same pattern as the
	// save menu); the game pauses while any menu is open.
	FInputModeUIOnly InputMode;
	InputMode.SetWidgetToFocus(ActivePauseMenu->TakeWidget());
	PlayerController->SetInputMode(InputMode);
	PlayerController->bShowMouseCursor = true;
	UpdateMenuPauseState();
	return true;
}

bool AEchoGameMode::HidePauseMenu()
{
	if (!ActivePauseMenu)
	{
		return false;
	}
	ActivePauseMenu->RemoveFromParent();
	ActivePauseMenu = nullptr;

	UWorld* World = GetWorld();
	if (World)
	{
		if (APlayerController* PlayerController = World->GetFirstPlayerController())
		{
			PlayerController->SetInputMode(FInputModeGameOnly());
			PlayerController->bShowMouseCursor = false;
		}
		UpdateMenuPauseState();
	}
	return true;
}

bool AEchoGameMode::TogglePauseMenu()
{
	if (ActivePauseMenu)
	{
		return HidePauseMenu();
	}
	return ShowPauseMenu();
}

void AEchoGameMode::UpdateMenuPauseState()
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}
	// Paused exactly while a menu is open. Switching menus
	// (pause -> save, save -> pause) passes through here with
	// one menu still open, so the game never unpauses
	// mid-switch; closing the last open menu unpauses.
	UGameplayStatics::SetGamePaused(World, IsAnyMenuOpen());
}

void AEchoGameMode::LoadPlayerSettings()
{
	PlayerSettings = FEchoPlayerSettings::LoadFromFile();
}

bool AEchoGameMode::SavePlayerSettings()
{
	return PlayerSettings.SaveToFile();
}

void AEchoGameMode::SetDifficulty(EEchoDifficultyMode Difficulty)
{
	PlayerSettings.Difficulty = Difficulty;
	SavePlayerSettings();
}

bool AEchoGameMode::WritePythonSaveToSlot(const FString& SlotName)
{
	if (!CurrentSave)
	{
		return false;
	}
	if (!UEchoSaveLoader::IsValidSlotName(SlotName))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: unknown save slot '%s' — refusing to write a Python save."), *SlotName);
		return false;
	}
	// The Python directors read this exact path (SLOT_FILENAMES).
	return UEchoSaveLoader::WritePythonSaveToFile(CurrentSave, UEchoSaveMenu::GetSlotFilePath(SlotName));
}

bool AEchoGameMode::QuickSave(int32 UserIndex)
{
	return SaveToSlot(TEXT("quick"), UserIndex);
}

bool AEchoGameMode::QuickLoad(int32 UserIndex)
{
	return LoadSaveFromSlot(TEXT("quick"), UserIndex);
}

ETimelineState AEchoGameMode::GetTimelineState() const
{
	return CurrentSave ? CurrentSave->TimelineState : ETimelineState::S0;
}

FName AEchoGameMode::GetCurrentChapter() const
{
	return CurrentSave ? CurrentSave->CurrentChapter : TEXT("P");
}

void AEchoGameMode::SetChapter(FName Chapter)
{
	if (!CurrentSave)
	{
		return;
	}
	if (FEchoTimelineData::GetChapterIndex(Chapter) < 0)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: unknown chapter '%s'; ignoring SetChapter."), *Chapter.ToString());
		return;
	}
	if (Chapter == CurrentSave->CurrentChapter)
	{
		return;
	}
	CurrentSave->CurrentChapter = Chapter;

	// A new chapter is a rest point: the headache meter resets
	// fully (ECHO-CODE-3). The shift cost and the Timeline Sight
	// drain still apply within a chapter, so the meter keeps its
	// bite where the story wants it.
	CurrentSave->Headache = 0.0f;
}

void AEchoGameMode::ApplyTimelineState(ETimelineState NewState)
{
	if (!CurrentSave)
	{
		return;
	}
	if (NewState == ETimelineState::Invalid || NewState == CurrentSave->TimelineState)
	{
		return;
	}

	const ETimelineState OldState = CurrentSave->TimelineState;
	CurrentSave->TimelineState = NewState;
	OnTimelineStateChanged.Broadcast(OldState, NewState);
}

bool AEchoGameMode::GetChapterEntry(FName Chapter, FEchoChapterEntry& OutEntry)
{
	const TMap<FName, FEchoChapterEntry>& ChapterMap = FEchoTimelineData::GetChapterMap();
	const FEchoChapterEntry* Entry = ChapterMap.Find(Chapter);
	if (!Entry)
	{
		return false;
	}
	OutEntry = *Entry;
	return true;
}
