// Level loader — implementation.

#include "EchoLevelLoader.h"
#include "EchoAnchorData.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"
#include "TimeTravelManager.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"

// Cross-level state, process-lifetime: a hard OpenLevel destroys
// the manager and this loader with the old level, so the pending
// load and the return anchor survive here until the new level's
// manager reads them. A custom GameInstance subclass is the proper
// long-term home (see the header).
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
	// present rather than another anchor.
	ReturnAnchorId = Manager->LastStableAnchorId;
	if (ReturnAnchorId.IsNone())
	{
		ReturnMapName = GetPresentMapName();
	}
	else
	{
		const FEchoAnchorSpec* ReturnAnchor = FEchoAnchorData::FindAnchor(ReturnAnchorId);
		ReturnMapName = ReturnAnchor ? ReturnAnchor->MapName : GetPresentMapName();
	}

	PendingLoadMapName = Anchor->MapName;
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
	if (ReturnMapName.IsNone())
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
	const FName DestinationAnchor = ReturnAnchorId;
	const FName DestinationMap = ReturnMapName;

	// The anchor just left becomes the new return anchor, so the
	// player can jump back again; the snap-back target follows
	// the same bookkeeping as a jump (the anchor left behind).
	if (LeavingAnchor.IsNone())
	{
		ReturnAnchorId = NAME_None;
		ReturnMapName = GetPresentMapName();
	}
	else
	{
		const FEchoAnchorSpec* LeavingSpec = FEchoAnchorData::FindAnchor(LeavingAnchor);
		ReturnAnchorId = LeavingAnchor;
		ReturnMapName = LeavingSpec ? LeavingSpec->MapName : GetPresentMapName();
	}

	if (Manager)
	{
		Manager->CurrentAnchorId = DestinationAnchor;
		Manager->LastStableAnchorId = LeavingAnchor;
	}

	PendingLoadMapName = DestinationMap;
	OnLevelLoadStarted.Broadcast(DestinationMap);

	// As in LoadMapForAnchor: nothing after this call may touch
	// `this` — the old level (and this loader) is destroyed.
	UGameplayStatics::OpenLevel(this, DestinationMap);
	return true;
}

void UEchoLevelLoader::NotifyLevelLoaded(FName MapName)
{
	if (PendingLoadMapName.IsNone())
	{
		return;
	}

	// PIE prefixes the map name (UEDPIE_0_L_Anchor_Bodega2010)
	// and a cooked build carries the package path — EndsWith
	// matches the anchor map name at the end either way. A
	// non-matching map is a normal level start, not the end of
	// a requested load.
	if (!MapName.ToString().EndsWith(PendingLoadMapName.ToString()))
	{
		return;
	}

	const FName FinishedMap = PendingLoadMapName;
	PendingLoadMapName = NAME_None;
	OnLevelLoadFinished.Broadcast(FinishedMap);
}

FName UEchoLevelLoader::GetReturnAnchorId() const
{
	return ReturnAnchorId;
}

FName UEchoLevelLoader::GetReturnMapName() const
{
	return ReturnMapName;
}

FName UEchoLevelLoader::GetPendingLoadMapName() const
{
	return PendingLoadMapName;
}

void UEchoLevelLoader::ClearPendingLoad()
{
	PendingLoadMapName = NAME_None;
}

ATimeTravelManager* UEchoLevelLoader::GetManager() const
{
	// The manager creates this loader with CreateDefaultSubobject,
	// so the outer IS the manager.
	return Cast<ATimeTravelManager>(GetOuter());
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
