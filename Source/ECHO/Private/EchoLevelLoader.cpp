// Level loader — implementation.

#include "EchoLevelLoader.h"
#include "EchoAnchorData.h"
#include "EchoGameInstance.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"
#include "TimeTravelManager.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"

// Cross-level state, process-lifetime fallback: used only when
// the world's GameInstance is not an UEchoGameInstance (a test
// world, or the .ini not picked up yet). The GameInstance is the
// home now (code sprint 14) — these statics are what a world
// without one falls back to. Nothing in this file touches them
// directly except the GetStored*/SetStored* helpers below.
FName UEchoLevelLoader::PendingLoadMapName = NAME_None;
FName UEchoLevelLoader::ReturnAnchorId = NAME_None;
FName UEchoLevelLoader::ReturnMapName = NAME_None;

bool UEchoLevelLoader::LoadAnchorMap(FName AnchorId)
{
	ATimeTravelManager* Manager = GetManager();
	if (!Manager)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: no time-travel manager — cannot load the map for '%s'."),
			*AnchorId.ToString());
		return false;
	}

	// The jump gates, reused — not re-implemented: unknown anchor,
	// no field rig, blackout, the A5 lock, the entry-state gates.
	// They run here, before the jump adds its +30 headache.
	const EAnchorJumpResult Gate = Manager->CanJumpToAnchor(AnchorId);
	if (Gate != EAnchorJumpResult::Success)
	{
		UE_LOG(LogTemp, Warning, TEXT("UEchoLevelLoader: anchor load to %s refused (%d: %s)."),
			*AnchorId.ToString(),
			static_cast<int32>(Gate),
			*Manager->GetJumpBlockReason(AnchorId).ToString());
		return false;
	}

	if (!Manager->JumpToAnchor(AnchorId))
	{
		// JumpToAnchor already logged the refusal.
		return false;
	}

	if (Manager->bLoadLevelOnJump)
	{
		// The jump already loaded the map (LoadMapForAnchor at
		// the end of JumpToAnchor) — nothing left to load.
		return true;
	}

	return LoadMapForAnchor(AnchorId);
}

bool UEchoLevelLoader::LoadMapForAnchor(FName AnchorId)
{
	ATimeTravelManager* Manager = GetManager();
	if (!Manager)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: no time-travel manager — cannot load the map for '%s'."),
			*AnchorId.ToString());
		return false;
	}

	// No gate re-run here, by design: the jump already succeeded
	// and already added +30 headache, so a jump that landed at
	// headache 100 would refuse its own load as a blackout if
	// CanJumpToAnchor ran again. Only the anchor and its map
	// name are validated here.
	const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);
	if (!Anchor)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: unknown anchor '%s' — no map to load."),
			*AnchorId.ToString());
		return false;
	}
	if (Anchor->MapName.IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: anchor '%s' has no map name — refusing the load."),
			*AnchorId.ToString());
		return false;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: no world — cannot load the map for '%s'."),
			*AnchorId.ToString());
		return false;
	}

	// Record the return before leaving: the anchor left behind
	// (the manager's LastStableAnchorId, set by JumpToAnchor
	// before this call) and its map — or the present map, from
	// the save's chapter entry, when the player came from the
	// present rather than another anchor. Stored on the
	// GameInstance (statics as fallback) so it survives the load.
	SetStoredReturnAnchorId(Manager->LastStableAnchorId);
	if (GetStoredReturnAnchorId().IsNone())
	{
		SetStoredReturnMapName(GetPresentMapName());
	}
	else
	{
		const FEchoAnchorSpec* ReturnAnchor = FEchoAnchorData::FindAnchor(GetStoredReturnAnchorId());
		SetStoredReturnMapName(ReturnAnchor ? ReturnAnchor->MapName : GetPresentMapName());
	}

	SetStoredPendingLoadMapName(Anchor->MapName);
	OnLevelLoadStarted.Broadcast(Anchor->MapName);

	// Nothing after this call may touch `this`: a hard OpenLevel
	// destroys the manager and this loader with the old level.
	// The load finishing is reported by NotifyLevelLoaded, from
	// the new level's game mode BeginPlay.
	UGameplayStatics::OpenLevel(this, Anchor->MapName);
	return true;
}

bool UEchoLevelLoader::ReturnToPreviousAnchor()
{
	if (GetStoredReturnMapName().IsNone())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: no return anchor recorded — the player never jumped, or already returned."));
		return false;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoLevelLoader: no world — cannot load the return map."));
		return false;
	}

	ATimeTravelManager* Manager = GetManager();
	const FName LeavingAnchor = Manager ? Manager->CurrentAnchorId : NAME_None;
	const FName DestinationAnchor = GetStoredReturnAnchorId();
	const FName DestinationMap = GetStoredReturnMapName();

	// The anchor just left becomes the new return anchor, so the
	// player can jump back again; the snap-back target follows
	// the same bookkeeping as a jump (the anchor left behind).
	if (LeavingAnchor.IsNone())
	{
		SetStoredReturnAnchorId(NAME_None);
		SetStoredReturnMapName(GetPresentMapName());
	}
	else
	{
		const FEchoAnchorSpec* LeavingSpec = FEchoAnchorData::FindAnchor(LeavingAnchor);
		SetStoredReturnAnchorId(LeavingAnchor);
		SetStoredReturnMapName(LeavingSpec ? LeavingSpec->MapName : GetPresentMapName());
	}

	if (Manager)
	{
		Manager->CurrentAnchorId = DestinationAnchor;
		Manager->LastStableAnchorId = LeavingAnchor;
	}

	SetStoredPendingLoadMapName(DestinationMap);
	OnLevelLoadStarted.Broadcast(DestinationMap);

	// As in LoadMapForAnchor: nothing after this call may touch
	// `this` — the old level (and this loader) is destroyed.
	UGameplayStatics::OpenLevel(this, DestinationMap);
	return true;
}

void UEchoLevelLoader::NotifyLevelLoaded(FName MapName)
{
	if (GetStoredPendingLoadMapName().IsNone())
	{
		return;
	}

	// PIE prefixes the map name (UEDPIE_0_L_Anchor_Bodega2010)
	// and a cooked build carries the package path — EndsWith
	// matches the anchor map name at the end either way. A
	// non-matching map is a normal level start, not the end of
	// a requested load.
	if (!MapName.ToString().EndsWith(GetStoredPendingLoadMapName().ToString()))
	{
		return;
	}

	const FName FinishedMap = GetStoredPendingLoadMapName();
	SetStoredPendingLoadMapName(NAME_None);
	OnLevelLoadFinished.Broadcast(FinishedMap);
}

FName UEchoLevelLoader::GetReturnAnchorId() const
{
	return GetStoredReturnAnchorId();
}

FName UEchoLevelLoader::GetReturnMapName() const
{
	return GetStoredReturnMapName();
}

FName UEchoLevelLoader::GetPendingLoadMapName() const
{
	return GetStoredPendingLoadMapName();
}

void UEchoLevelLoader::ClearPendingLoad()
{
	SetStoredPendingLoadMapName(NAME_None);
}

ATimeTravelManager* UEchoLevelLoader::GetManager() const
{
	// The manager creates this loader with CreateDefaultSubobject,
	// so the outer IS the manager.
	return Cast<ATimeTravelManager>(GetOuter());
}

UEchoGameInstance* UEchoLevelLoader::GetEchoGameInstance() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	// GetGameInstance takes the world context object (this) —
	// the cast is null when the project runs the default
	// GameInstance (a test world, or the .ini not picked up yet),
	// and the statics below are the fallback then.
	return Cast<UEchoGameInstance>(UGameplayStatics::GetGameInstance(this));
}

// The stored state, GameInstance first, statics as fallback.
// Every read and write in this file goes through these six, so
// there is exactly one place where the two homes are chosen
// between — the loader never reads both, and never writes one
// while reading the other.
FName UEchoLevelLoader::GetStoredPendingLoadMapName() const
{
	if (UEchoGameInstance* GameInstance = GetEchoGameInstance())
	{
		return GameInstance->PendingLoadMapName;
	}
	return PendingLoadMapName;
}

void UEchoLevelLoader::SetStoredPendingLoadMapName(FName Value)
{
	if (UEchoGameInstance* GameInstance = GetEchoGameInstance())
	{
		GameInstance->PendingLoadMapName = Value;
		return;
	}
	PendingLoadMapName = Value;
}

FName UEchoLevelLoader::GetStoredReturnAnchorId() const
{
	if (UEchoGameInstance* GameInstance = GetEchoGameInstance())
	{
		return GameInstance->ReturnAnchorId;
	}
	return ReturnAnchorId;
}

void UEchoLevelLoader::SetStoredReturnAnchorId(FName Value)
{
	if (UEchoGameInstance* GameInstance = GetEchoGameInstance())
	{
		GameInstance->ReturnAnchorId = Value;
		return;
	}
	ReturnAnchorId = Value;
}

FName UEchoLevelLoader::GetStoredReturnMapName() const
{
	if (UEchoGameInstance* GameInstance = GetEchoGameInstance())
	{
		return GameInstance->ReturnMapName;
	}
	return ReturnMapName;
}

void UEchoLevelLoader::SetStoredReturnMapName(FName Value)
{
	if (UEchoGameInstance* GameInstance = GetEchoGameInstance())
	{
		GameInstance->ReturnMapName = Value;
		return;
	}
	ReturnMapName = Value;
}

FName UEchoLevelLoader::GetPresentMapName() const
{
	UWorld* World = GetWorld();
	AEchoGameMode* GameMode = World ? Cast<AEchoGameMode>(World->GetAuthGameMode()) : nullptr;
	if (!GameMode || !GameMode->CurrentSave)
	{
		return NAME_None;
	}
	const FName Chapter = GameMode->GetCurrentChapter();
	const TMap<FName, FEchoChapterEntry>& ChapterMap = FEchoTimelineData::GetChapterMap();
	const FEchoChapterEntry* Entry = ChapterMap.Find(Chapter);
	return Entry ? Entry->MapName : NAME_None;
}
