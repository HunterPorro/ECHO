// Time-travel manager — implementation.

#include "TimeTravelManager.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"

ATimeTravelManager::ATimeTravelManager()
{
	PrimaryActorTick.bCanEverTick = false;
}

AEchoGameMode* ATimeTravelManager::GetEchoGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

TArray<FName> ATimeTravelManager::ErasedQuestsForShift(ETimelineState ToState) const
{
	return FEchoTimelineData::GetErasedQuestsForState(ToState);
}

ETimelineShiftResult ATimeTravelManager::CanShiftTo(ETimelineState TargetState) const
{
	if (TargetState == ETimelineState::Invalid)
	{
		return ETimelineShiftResult::UnknownState;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	if (!GameMode || !GameMode->CurrentSave)
	{
		return ETimelineShiftResult::NoGameMode;
	}

	const ETimelineState CurrentState = GameMode->GetTimelineState();
	if (TargetState == CurrentState)
	{
		return ETimelineShiftResult::SameState;
	}

	// Rule 2: forward only, in the story order.
	if (FEchoTimelineData::GetStateIndex(TargetState) <= FEchoTimelineData::GetStateIndex(CurrentState))
	{
		return ETimelineShiftResult::NotForward;
	}

	// Rule 3: the chapter gate for the target state.
	const FName RequiredChapter = FEchoTimelineData::GetRequiredChapterForState(TargetState);
	if (!RequiredChapter.IsNone() &&
		!FEchoTimelineData::HasReachedChapter(GameMode->GetCurrentChapter(), RequiredChapter))
	{
		return ETimelineShiftResult::ChapterGate;
	}

	return ETimelineShiftResult::Success;
}

bool ATimeTravelManager::RequestTimelineShift(ETimelineState TargetState, FName SourceBeat)
{
	ETimelineShiftResult Result = CanShiftTo(TargetState);
	if (Result != ETimelineShiftResult::Success)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: timeline shift to %s refused (%d). Source beat: %s"),
			*FEchoTimelineData::StateToString(TargetState),
			static_cast<int32>(Result),
			*SourceBeat.ToString());
		return false;
	}

	AEchoGameMode* GameMode = GetEchoGameMode();
	UEchoSaveGame* Save = GameMode ? GameMode->CurrentSave : nullptr;
	if (!Save)
	{
		return false;
	}

	const ETimelineState FromState = GameMode->GetTimelineState();

	// Record the ripple: erased quests go on the save's Erased log
	// (game_state.py erased_log), exactly like WorldState.advance().
	LastErasedQuests = ErasedQuestsForShift(TargetState);
	for (const FName& QuestId : LastErasedQuests)
	{
		FEchoErasedEntry Entry;
		Entry.QuestId = QuestId;
		Entry.FromState = FromState;
		Entry.ToState = TargetState;
		Save->ErasedLog.Add(Entry);
	}

	// The shift hurts: headache rises (shared meter, clamped 0..100).
	Save->AddHeadache(HeadachePerShift);

	GameMode->ApplyTimelineState(TargetState);

	UE_LOG(LogTemp, Log, TEXT("ECHO: timeline shifted %s -> %s (source beat %s, %d quest(s) erased)."),
		*FEchoTimelineData::StateToString(FromState),
		*FEchoTimelineData::StateToString(TargetState),
		*SourceBeat.ToString(),
		LastErasedQuests.Num());

	OnTimelineShifted.Broadcast(FromState, TargetState);
	return true;
}
