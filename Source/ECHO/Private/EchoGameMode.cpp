// Game mode — implementation.

#include "EchoGameMode.h"
#include "EchoCharacter.h"
#include "EchoCinematicDirector.h"
#include "EchoEncounterDirector.h"
#include "EchoFailStateListener.h"
#include "EchoHUD.h"
#include "EchoLevelLoader.h"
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
}

void AEchoGameMode::BeginPlay()
{
	Super::BeginPlay();

	// Continue if a save exists, fresh game if not. LoadSaveFromSlot
	// already falls back to a fresh save on any failure.
	LoadSaveFromSlot(DefaultSaveSlot);

	// Level-load finish (ECHO-CODE-12): a hard OpenLevel destroys
	// the old level's time-travel manager, so the loader's pending
	// map survives as process-lifetime state on the loader class.
	// The new level's manager reports the load finished here — a
	// non-matching map is a normal level start and does nothing.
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
	// (this menu IS the pause behaviour — there is no separate
	// pause screen yet; see Docs/cpp-hud-menus.md).
	FInputModeUIOnly InputMode;
	InputMode.SetWidgetToFocus(ActiveSaveMenu->TakeWidget());
	PlayerController->SetInputMode(InputMode);
	PlayerController->bShowMouseCursor = true;
	UGameplayStatics::SetGamePaused(World, true);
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
		UGameplayStatics::SetGamePaused(World, false);
	}
	return true;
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
