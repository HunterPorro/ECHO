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

void UEchoSaveGame::AddScrip(int32 Amount)
{
	if (Amount > 0)
	{
		Scrip = FMath::Max(0, Scrip + Amount);
	}
}

bool UEchoSaveGame::SpendScrip(int32 Amount, FString& OutReason)
{
	OutReason = TEXT("");
	if (Amount <= 0)
	{
		OutReason = FString::Printf(TEXT("Cannot spend %d scrip — the amount must be positive."), Amount);
		return false;
	}
	if (Scrip < Amount)
	{
		OutReason = FString::Printf(TEXT("Not enough scrip — %d needed, %d held."), Amount, Scrip);
		return false;
	}
	Scrip = FMath::Max(0, Scrip - Amount);
	return true;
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

void UEchoSaveGame::RecordDialoguePick(FName BeatId, FName ChoiceId, bool bTimedOut, FName Flag)
{
	// dialogue.py record_choice: complete_beat(beat, id) then
	// record_choice(beat, id, timed_out) then the effect flag.
	// MarkBeatComplete records the choice id in Choices (the
	// Python save's choices[beat] is the id, not the tag).
	MarkBeatComplete(BeatId, ChoiceId);
	FDialoguePick Pick;
	Pick.BeatId = BeatId;
	Pick.Tag = ChoiceId;
	Pick.bTimedOut = bTimedOut;
	DialogueLog.Add(Pick);
	if (!Flag.IsNone())
	{
		Flags.Add(Flag);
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

int32 UEchoSaveGame::GetTrustGateThreshold(FName BeatId, FName ChoiceTag)
{
	// dialogue.py TRUST_GATED_CHOICES, copied verbatim:
	// (Q_HUB_RECRUIT.B5, "speak") needs 2, (Q_HUB_RESCUE.B5,
	// "lead") needs 3. Everything else is ungated (0). The
	// two gated beats are quest beats (quest_beats.py DIALOGUE);
	// no other beat gates an option today.
	if (BeatId == TEXT("Q_HUB_RECRUIT.B5") && ChoiceTag == TEXT("speak"))
	{
		return 2;
	}
	if (BeatId == TEXT("Q_HUB_RESCUE.B5") && ChoiceTag == TEXT("lead"))
	{
		return 3;
	}
	return 0;
}

bool UEchoSaveGame::IsTrustGatedChoiceAvailable(FName BeatId, FName ChoiceTag) const
{
	// dialogue.py available_choices: an option is offered when
	// it is ungated, or when the save's FAR trust meets its
	// threshold. Never returns "no choice at all" for a real
	// beat — the gated option is never the first one, so the
	// widget always has the ungated option to offer.
	const int32 Threshold = GetTrustGateThreshold(BeatId, ChoiceTag);
	return Threshold <= 0 || GetFarTrust() >= Threshold;
}
