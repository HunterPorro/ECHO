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
	FName MissingBeat;
	return CheckShift(TargetState, MissingBeat);
}

FText ATimeTravelManager::GetShiftBlockReason(ETimelineState TargetState) const
{
	FName MissingBeat;
	const ETimelineShiftResult Result = CheckShift(TargetState, MissingBeat);

	switch (Result)
	{
	case ETimelineShiftResult::Success:
		return FText::GetEmpty();
	case ETimelineShiftResult::UnknownState:
		return FText::FromString(TEXT("That timeline does not exist."));
	case ETimelineShiftResult::SameState:
		return FText::FromString(TEXT("You are already in that timeline."));
	case ETimelineShiftResult::NotForward:
		return FText::FromString(TEXT("Time only moves forward. The past stays past."));
	case ETimelineShiftResult::BeatGate:
		// MissingBeat is the first unmet requirement, in table order.
		return FText::Format(
			NSLOCTEXT("ECHO", "ShiftBlockedBeat", "The timeline is not ready yet — finish {0} first."),
			FText::FromName(MissingBeat));
	case ETimelineShiftResult::FarTrustGate:
	{
		AEchoGameMode* GameMode = GetEchoGameMode();
		const int32 Trust = (GameMode && GameMode->CurrentSave) ? GameMode->CurrentSave->GetFarTrust() : 0;
		return FText::Format(
			NSLOCTEXT("ECHO", "ShiftBlockedTrust", "The F.A.R. does not trust you enough yet — trust {0} of {1}. Help them first."),
			FText::AsNumber(Trust),
			FText::AsNumber(FEchoTimelineData::GetFarTrustThreshold()));
	}
	case ETimelineShiftResult::ChapterGate:
	{
		const FName RequiredChapter = FEchoTimelineData::GetRequiredChapterForState(TargetState);
		return FText::Format(
			NSLOCTEXT("ECHO", "ShiftBlockedChapter", "Not yet — the story reaches that timeline in chapter {0}."),
			FText::FromName(RequiredChapter));
	}
	case ETimelineShiftResult::NoGameMode:
	default:
		return FText::FromString(TEXT("No save loaded."));
	}
}

ETimelineShiftResult ATimeTravelManager::CheckShift(ETimelineState TargetState, FName& OutMissingBeat) const
{
	OutMissingBeat = NAME_None;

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

	// Rule 3: the beat-level gate. Every required beat must already
	// be in the save's CompletedBeats. The first missing beat, in
	// table order, is the one the reason names.
	for (const FName& RequiredBeat : FEchoTimelineData::GetBeatRequirementsForState(TargetState))
	{
		if (!GameMode->CurrentSave->CompletedBeats.Contains(RequiredBeat))
		{
			OutMissingBeat = RequiredBeat;
			return ETimelineShiftResult::BeatGate;
		}
	}

	// Rule 4: the FAR-trust gate (S3a only).
	if (FEchoTimelineData::StateRequiresFarTrust(TargetState) &&
		!GameMode->CurrentSave->CanEnterS3a())
	{
		return ETimelineShiftResult::FarTrustGate;
	}

	// Rule 5: the chapter gate for the target state.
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
		UE_LOG(LogTemp, Warning, TEXT("ECHO: timeline shift to %s refused (%d: %s). Source beat: %s"),
			*FEchoTimelineData::StateToString(TargetState),
			static_cast<int32>(Result),
			*GetShiftBlockReason(TargetState).ToString(),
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
