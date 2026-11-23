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
