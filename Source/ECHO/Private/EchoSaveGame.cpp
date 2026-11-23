// C++ save — implementation.

#include "EchoSaveGame.h"

UEchoSaveGame::UEchoSaveGame()
{
	// Defaults are the fresh-game defaults from game_state.py:
	// prologue, S0, empty everything, headache 0, playtime unknown.
}

void UEchoSaveGame::AddHeadache(float Amount)
{
	Headache = FMath::Clamp(Headache + Amount, 0.0f, 100.0f);
}

void UEchoSaveGame::AddPlaytime(float Seconds)
{
	if (Seconds > 0.0f)
	{
		PlaytimeSeconds += Seconds;
	}
}

FString UEchoSaveGame::BuildSlotLabel() const
{
	// Mirrors game_state.py slot_label_for_dict: chapter + state +
	// playtime, in one human-readable line.
	const int32 TotalSeconds = FMath::Max(0, FMath::RoundToInt(PlaytimeSeconds));
	const int32 Hours = TotalSeconds / 3600;
	const int32 Minutes = (TotalSeconds % 3600) / 60;
	return FString::Printf(TEXT("Ch. %s — %s — %dh %02dm"),
		*CurrentChapter.ToString(),
		*FEchoTimelineData::StateToString(TimelineState),
		Hours, Minutes);
}

bool UEchoSaveGame::HasReachedChapter(FName Chapter) const
{
	return FEchoTimelineData::HasReachedChapter(CurrentChapter, Chapter);
}

void UEchoSaveGame::MarkBeatComplete(FName BeatId, FName ChoiceTag)
{
	CompletedBeats.Add(BeatId);
	if (!ChoiceTag.IsNone())
	{
		Choices.Add(BeatId, ChoiceTag);
	}
}

int32 UEchoSaveGame::GetFarTrust() const
{
	// quests.py far_trust, copied verbatim: every completed quest
	// in the FAR or Side Labs chains counts; Q_FAR_RADIO,
	// Q_FAR_CONVOY and Q_FAR_WALL count double. The 20 ids below
	// are every quest in those two chains (quests.py QUESTS).
	static const TArray<FName> FarQuests = {
		TEXT("Q_LAB_COURIER"), TEXT("Q_LAB_MEDIC"), TEXT("Q_LAB_POWER"),
		TEXT("Q_LAB_GHOST"), TEXT("Q_FAR_POSTERS"), TEXT("Q_FAR_RADIO"),
		TEXT("Q_FAR_CONVOY"), TEXT("Q_FAR_WALL"), TEXT("Q_HUB_RECRUIT"),
		TEXT("Q_HUB_RESCUE"), TEXT("Q_S3_CARAVAN"), TEXT("Q_S3_CHECKPOINT"),
		TEXT("Q_LAB_HARBOR"), TEXT("Q_LAB_CAMPUS"), TEXT("Q_LAB_SEWER"),
		TEXT("Q_S3_PRINT"), TEXT("Q_S3_WIRE"), TEXT("Q_S3_BAKER"),
		TEXT("Q_S3_RUNNER"), TEXT("Q_S2_CAPTAIN")
	};
	static const TSet<FName> DoubleTrustQuests = {
		TEXT("Q_FAR_RADIO"), TEXT("Q_FAR_CONVOY"), TEXT("Q_FAR_WALL")
	};

	int32 Trust = 0;
	for (const FName& QuestId : FarQuests)
	{
		if (QuestsDone.Contains(QuestId))
		{
			Trust += DoubleTrustQuests.Contains(QuestId) ? 2 : 1;
		}
	}
	return Trust;
}

bool UEchoSaveGame::CanEnterS3a() const
{
	// game_state.py can_enter_s3a: far_trust >= FAR_TRUST_FOR_S3A.
	return GetFarTrust() >= FEchoTimelineData::GetFarTrustThreshold();
}
