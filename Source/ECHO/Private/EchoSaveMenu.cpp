// Save / load menu — implementation (code sprint 11, ECHO-CODE-11).

#include "EchoSaveMenu.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoSaveLoader.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"

void UEchoSaveMenu::NativeConstruct()
{
	Super::NativeConstruct();
	RefreshSlotList();
}

TArray<FString> UEchoSaveMenu::GetSlotNames()
{
	// game_state.py SAVE_SLOTS, in menu order.
	return { TEXT("slot_1"), TEXT("slot_2"), TEXT("slot_3"), TEXT("autosave"), TEXT("quick") };
}

FString UEchoSaveMenu::GetSlotFileName(const FString& SlotName)
{
	// game_state.py SLOT_FILENAMES. The Python directors are the
	// source of truth for these names; this function only restates
	// them so the C++ menu reads the same files.
	if (SlotName == TEXT("slot_1"))
	{
		return TEXT("ECHO_save_slot1.json");
	}
	if (SlotName == TEXT("slot_2"))
	{
		return TEXT("ECHO_save_slot2.json");
	}
	if (SlotName == TEXT("slot_3"))
	{
		return TEXT("ECHO_save_slot3.json");
	}
	if (SlotName == TEXT("autosave"))
	{
		return TEXT("ECHO_save_autosave.json");
	}
	if (SlotName == TEXT("quick"))
	{
		return TEXT("ECHO_save_quick.json");
	}
	return FString();
}

FString UEchoSaveMenu::GetSaveDirectory()
{
	return FPaths::ProjectSavedDir();
}

FString UEchoSaveMenu::GetSlotFilePath(const FString& SlotName)
{
	const FString FileName = GetSlotFileName(SlotName);
	if (FileName.IsEmpty())
	{
		return FString();
	}
	return FPaths::Combine(GetSaveDirectory(), FileName);
}

TArray<FEchoSaveSlotInfo> UEchoSaveMenu::RefreshSlotList()
{
	SlotInfos.Empty();
	for (const FString& SlotName : GetSlotNames())
	{
		SlotInfos.Add(BuildSlotInfo(SlotName));
	}
	OnSlotListRefreshed(SlotInfos);
	return SlotInfos;
}

FEchoSaveSlotInfo UEchoSaveMenu::GetSlotInfo(const FString& SlotName) const
{
	for (const FEchoSaveSlotInfo& Info : SlotInfos)
	{
		if (Info.SlotName == SlotName)
		{
			return Info;
		}
	}
	FEchoSaveSlotInfo Empty;
	Empty.SlotName = SlotName;
	Empty.SlotLabel = FText::FromString(TEXT("Empty slot"));
	return Empty;
}

FEchoSaveSlotInfo UEchoSaveMenu::BuildSlotInfo(const FString& SlotName) const
{
	FEchoSaveSlotInfo Info;
	Info.SlotName = SlotName;

	const FString FilePath = GetSlotFilePath(SlotName);
	if (FilePath.IsEmpty() || !FPaths::FileExists(FilePath))
	{
		// No file: the slot is empty (game_state.py
		// slot_summary_file returns None for a missing file).
		Info.SlotLabel = FText::FromString(TEXT("Empty slot"));
		return Info;
	}

	FString JsonString;
	if (!FFileHelper::LoadFileToString(JsonString, *FilePath))
	{
		// Unreadable file: corrupt, never loadable.
		Info.bIsEmpty = false;
		Info.SlotLabel = FText::FromString(TEXT("Corrupt save"));
		Info.ErrorMessage = TEXT("Could not read the save file.");
		return Info;
	}

	// Validate the structure (mirrors
	// game_state.py save_integrity_report): a file that fails
	// validation is shown as corrupt and never loaded.
	FString Error;
	if (!UEchoSaveLoader::ValidateJsonString(JsonString, Error))
	{
		Info.bIsEmpty = false;
		Info.SlotLabel = FText::FromString(TEXT("Corrupt save"));
		Info.ErrorMessage = Error;
		return Info;
	}

	// Valid: load it for the row's counts and label.
	bool bSuccess = false;
	FString LoadError;
	UEchoSaveGame* Save = UEchoSaveLoader::LoadFromFile(FilePath, bSuccess, LoadError);
	if (!Save || !bSuccess)
	{
		Info.bIsEmpty = false;
		Info.SlotLabel = FText::FromString(TEXT("Corrupt save"));
		Info.ErrorMessage = LoadError.IsEmpty() ? TEXT("Could not load the save file.") : LoadError;
		return Info;
	}

	Info.bIsEmpty = false;
	Info.bIsValid = true;
	Info.SlotLabel = FText::FromString(Save->BuildSlotLabel());
	Info.Chapter = Save->CurrentChapter;
	Info.TimelineState = Save->TimelineState;
	Info.BeatsDone = Save->CompletedBeats.Num();
	Info.QuestsDone = Save->QuestsDone.Num();
	Info.ErasedCount = Save->ErasedLog.Num();
	Info.Headache = Save->Headache;
	Info.PlaytimeSeconds = Save->PlaytimeSeconds;
	return Info;
}

bool UEchoSaveMenu::LoadSlot(const FString& SlotName, int32 UserIndex)
{
	if (!UEchoSaveLoader::IsValidSlotName(SlotName))
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: unknown save slot '%s' — the menu never loads a made-up slot."), *SlotName);
		OnSlotLoaded(SlotName, false);
		return false;
	}

	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode)
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: no game mode in this world — cannot load slot '%s'."), *SlotName);
		OnSlotLoaded(SlotName, false);
		return false;
	}

	const FString FilePath = GetSlotFilePath(SlotName);
	if (!FilePath.IsEmpty() && FPaths::FileExists(FilePath))
	{
		// JSON slot file exists: load it through the loader and
		// adopt it. A corrupt file is refused — the menu shows it
		// as corrupt and never loads it (same rule as
		// game_state.py load_from_slot).
		bool bSuccess = false;
		FString Error;
		UEchoSaveGame* Save = UEchoSaveLoader::LoadFromFile(FilePath, bSuccess, Error);
		if (!Save || !bSuccess)
		{
			UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: slot '%s' failed to load: %s"), *SlotName, *Error);
			OnSlotLoaded(SlotName, false);
			return false;
		}
		const bool bAdopted = GameMode->AdoptLoadedSave(Save, SlotName, UserIndex);
		RefreshSlotList();
		OnSlotLoaded(SlotName, bAdopted);
		return bAdopted;
	}

	// No JSON file for this slot: fall back to the game mode's
	// USaveGame slot of the same name (a save written by the C++
	// game before its JSON sidecar existed, or a slot the menu
	// has never written). Missing / corrupt there means a fresh
	// game, per the game mode's tolerant-load rule.
	const bool bLoaded = GameMode->LoadSaveFromSlot(SlotName, UserIndex);
	RefreshSlotList();
	OnSlotLoaded(SlotName, bLoaded);
	return bLoaded;
}

bool UEchoSaveMenu::SaveSlot(const FString& SlotName, int32 UserIndex)
{
	if (!UEchoSaveLoader::IsValidSlotName(SlotName))
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: unknown save slot '%s' — the menu never saves to a made-up slot."), *SlotName);
		OnSlotSaved(SlotName, false);
		return false;
	}

	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode || !GameMode->CurrentSave)
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: no save to write into slot '%s'."), *SlotName);
		OnSlotSaved(SlotName, false);
		return false;
	}

	// SaveToSlot persists the USaveGame slot AND the JSON slot
	// file, so the row updates from the same write.
	const bool bSaved = GameMode->SaveToSlot(SlotName, UserIndex);
	RefreshSlotList();
	OnSlotSaved(SlotName, bSaved);
	return bSaved;
}

bool UEchoSaveMenu::DeleteSlot(const FString& SlotName, int32 UserIndex)
{
	if (!UEchoSaveLoader::IsValidSlotName(SlotName))
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: unknown save slot '%s' — the menu never deletes a made-up slot."), *SlotName);
		OnSlotDeleted(SlotName, false);
		return false;
	}

	AEchoGameMode* GameMode = ResolveGameMode();
	if (!GameMode)
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoSaveMenu: no game mode in this world — cannot delete slot '%s'."), *SlotName);
		OnSlotDeleted(SlotName, false);
		return false;
	}

	// DeleteSaveSlot owns the dual-format delete and both
	// refusals (unknown slot, loaded slot). Refresh afterwards
	// so the row reads "Empty slot" at once.
	const bool bDeleted = GameMode->DeleteSaveSlot(SlotName, UserIndex);
	RefreshSlotList();
	OnSlotDeleted(SlotName, bDeleted);
	return bDeleted;
}

AEchoGameMode* UEchoSaveMenu::ResolveGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(UGameplayStatics::GetGameMode(World));
}
