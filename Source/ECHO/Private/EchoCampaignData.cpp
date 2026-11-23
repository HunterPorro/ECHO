// Campaign data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_campaign_data.py
// Mirrors the Python directors: 31 chapters, 363 beats, 214 campaign beats, 13 shift beats, 11 ripples, 2 silent entry moves
// (campaign_walk.py CAMPAIGN_BEATS / CAMPAIGN_CHAPTERS,
// game_state.py CHAPTERS / CHAPTER_MAP / DETOUR_ARRIVALS /
// the handoff methods + constants, intro_beats.py /
// trial1_beats.py / trials_beats.py / josh_beats.py /
// epilogue.py for the beat tables, timeline.py ORDER,
// state_diffs.py FULL_LADDER).

#include "EchoCampaignData.h"

const TMap<FName, FEchoCampaignChapterSpec>& FEchoCampaignData::GetChapters()
{
	static TMap<FName, FEchoCampaignChapterSpec> Chapters = BuildChapters();
	return Chapters;
}

const TArray<FName>& FEchoCampaignData::GetChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("P")),
		FName(TEXT("1")),
		FName(TEXT("2")),
		FName(TEXT("3")),
		FName(TEXT("4")),
		FName(TEXT("5")),
		FName(TEXT("6")),
		FName(TEXT("6b")),
		FName(TEXT("6c")),
		FName(TEXT("7")),
		FName(TEXT("8")),
		FName(TEXT("9")),
		FName(TEXT("9b")),
		FName(TEXT("10")),
		FName(TEXT("11")),
		FName(TEXT("T4")),
		FName(TEXT("11b")),
		FName(TEXT("T5")),
		FName(TEXT("12")),
		FName(TEXT("13")),
		FName(TEXT("13b")),
		FName(TEXT("T6")),
		FName(TEXT("13c")),
		FName(TEXT("14")),
		FName(TEXT("T7")),
		FName(TEXT("15")),
		FName(TEXT("16")),
		FName(TEXT("17")),
		FName(TEXT("18")),
		FName(TEXT("19")),
		FName(TEXT("E")),
	};
	return Order;
}

const TArray<FName>& FEchoCampaignData::GetCampaignChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("P")),
		FName(TEXT("1")),
		FName(TEXT("2")),
		FName(TEXT("3")),
		FName(TEXT("4")),
		FName(TEXT("5")),
		FName(TEXT("6")),
		FName(TEXT("7")),
		FName(TEXT("8")),
		FName(TEXT("9")),
		FName(TEXT("9b")),
		FName(TEXT("10")),
		FName(TEXT("11")),
		FName(TEXT("11b")),
		FName(TEXT("12")),
		FName(TEXT("13")),
		FName(TEXT("13b")),
		FName(TEXT("13c")),
		FName(TEXT("14")),
		FName(TEXT("15")),
		FName(TEXT("16")),
		FName(TEXT("17")),
		FName(TEXT("18")),
		FName(TEXT("19")),
		FName(TEXT("E")),
	};
	return Order;
}

const TArray<FName>& FEchoCampaignData::GetDetourChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("6b")),
		FName(TEXT("6c")),
		FName(TEXT("T4")),
		FName(TEXT("T5")),
		FName(TEXT("T6")),
		FName(TEXT("T7")),
	};
	return Order;
}

const TArray<FEchoCampaignBeatSpec>& FEchoCampaignData::GetCampaignBeats()
{
	static TArray<FEchoCampaignBeatSpec> Beats = BuildCampaignBeats();
	return Beats;
}

const FEchoCampaignChapterSpec* FEchoCampaignData::FindChapter(FName ChapterId)
{
	return GetChapters().Find(ChapterId);
}

const FEchoCampaignChapterSpec* FEchoCampaignData::FindChapterForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoCampaignChapterSpec>& Pair : GetChapters())
	{
		if (Pair.Value.HasBeat(BeatId))
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

const FEchoCampaignBeatSpec* FEchoCampaignData::FindCampaignBeat(FName BeatId)
{
	for (const FEchoCampaignBeatSpec& Beat : GetCampaignBeats())
	{
		if (Beat.BeatId == BeatId)
		{
			return &Beat;
		}
	}
	return nullptr;
}

int32 FEchoCampaignData::GetCampaignBeatIndex(FName BeatId)
{
	const TArray<FEchoCampaignBeatSpec>& Beats = GetCampaignBeats();
	for (int32 Index = 0; Index < Beats.Num(); ++Index)
	{
		if (Beats[Index].BeatId == BeatId)
		{
			return Index;
		}
	}
	return -1;
}

bool FEchoCampaignData::IsCampaignBeat(FName BeatId)
{
	return GetCampaignBeatIndex(BeatId) >= 0;
}

TMap<FName, FEchoCampaignChapterSpec> FEchoCampaignData::BuildChapters()
{
	TMap<FName, FEchoCampaignChapterSpec> Chapters;
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("P"));
		Chapter.Name = FString(TEXT("The Unveiling"));
		Chapter.Owner = ECampaignChapterOwner::Intro;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Prologue_Gala"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("P01")));
		Chapter.Beats.Add(FName(TEXT("P01a")));
		Chapter.Beats.Add(FName(TEXT("P02")));
		Chapter.Beats.Add(FName(TEXT("P02a")));
		Chapter.Beats.Add(FName(TEXT("P03")));
		Chapter.Beats.Add(FName(TEXT("P04")));
		Chapter.Beats.Add(FName(TEXT("P05")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("1"));
		Chapter.NextDirectChapter = FName(TEXT("1"));
		Chapter.NextMap = FName(TEXT("L_Intro_RiversHome"));
		Chapter.DirectNextMap = FName(TEXT("L_Intro_RiversHome"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("1"));
		Chapter.Name = FString(TEXT("The Ride Home"));
		Chapter.Owner = ECampaignChapterOwner::Intro;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Intro_RiversHome"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("I01")));
		Chapter.Beats.Add(FName(TEXT("I01a")));
		Chapter.Beats.Add(FName(TEXT("I02")));
		Chapter.Beats.Add(FName(TEXT("I02a")));
		Chapter.Beats.Add(FName(TEXT("I03")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("2"));
		Chapter.NextDirectChapter = FName(TEXT("2"));
		Chapter.NextMap = FName(TEXT("L_Intro_Funeral"));
		Chapter.DirectNextMap = FName(TEXT("L_Intro_Funeral"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("2"));
		Chapter.Name = FString(TEXT("Rain"));
		Chapter.Owner = ECampaignChapterOwner::Intro;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Intro_Funeral"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("R01")));
		Chapter.Beats.Add(FName(TEXT("R01a")));
		Chapter.Beats.Add(FName(TEXT("R02")));
		Chapter.Beats.Add(FName(TEXT("R02a")));
		Chapter.Beats.Add(FName(TEXT("R03")));
		Chapter.Beats.Add(FName(TEXT("R03a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("3"));
		Chapter.NextDirectChapter = FName(TEXT("3"));
		Chapter.NextMap = FName(TEXT("L_Intro_KillersHouse"));
		Chapter.DirectNextMap = FName(TEXT("L_Intro_KillersHouse"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("3"));
		Chapter.Name = FString(TEXT("The Algorithm"));
		Chapter.Owner = ECampaignChapterOwner::Intro;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Intro_KillersHouse"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("A01")));
		Chapter.Beats.Add(FName(TEXT("A02")));
		Chapter.Beats.Add(FName(TEXT("A02a")));
		Chapter.Beats.Add(FName(TEXT("A03")));
		Chapter.Beats.Add(FName(TEXT("A04")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("4"));
		Chapter.NextDirectChapter = FName(TEXT("4"));
		Chapter.NextMap = FName(TEXT("L_Intro_RiversHome"));
		Chapter.DirectNextMap = FName(TEXT("L_Intro_RiversHome"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("4"));
		Chapter.Name = FString(TEXT("Paper"));
		Chapter.Owner = ECampaignChapterOwner::Intro;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Intro_RiversHome"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T01")));
		Chapter.Beats.Add(FName(TEXT("T02")));
		Chapter.Beats.Add(FName(TEXT("T02a")));
		Chapter.Beats.Add(FName(TEXT("T03")));
		Chapter.Beats.Add(FName(TEXT("T03a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("5"));
		Chapter.NextDirectChapter = FName(TEXT("5"));
		Chapter.NextMap = FName(TEXT("L_Intro_Lab"));
		Chapter.DirectNextMap = FName(TEXT("L_Intro_Lab"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("5"));
		Chapter.Name = FString(TEXT("Project Isabella"));
		Chapter.Owner = ECampaignChapterOwner::Intro;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Intro_Lab"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("S01")));
		Chapter.Beats.Add(FName(TEXT("S01a")));
		Chapter.Beats.Add(FName(TEXT("S02")));
		Chapter.Beats.Add(FName(TEXT("S03")));
		Chapter.Beats.Add(FName(TEXT("S04")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("6"));
		Chapter.NextDirectChapter = FName(TEXT("6"));
		Chapter.NextMap = FName(TEXT("L_Trial1_Riverside2008"));
		Chapter.DirectNextMap = FName(TEXT("L_Trial1_Riverside2008"));
		Chapter.HandoffMethod = FName(TEXT("handoff_intro_to_trial1"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_intro_to_trial1"));
		Chapter.ShiftBeat = FName(TEXT("S04"));
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("6"));
		Chapter.Name = FString(TEXT("Trial 1"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T1"));
		Chapter.Map = FName(TEXT("L_Trial1_Riverside2008"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("B01")));
		Chapter.Beats.Add(FName(TEXT("B01a")));
		Chapter.Beats.Add(FName(TEXT("B02")));
		Chapter.Beats.Add(FName(TEXT("B02a")));
		Chapter.Beats.Add(FName(TEXT("B03")));
		Chapter.Beats.Add(FName(TEXT("B03a")));
		Chapter.Beats.Add(FName(TEXT("B04")));
		Chapter.Beats.Add(FName(TEXT("B04a")));
		Chapter.Beats.Add(FName(TEXT("B05")));
		Chapter.Beats.Add(FName(TEXT("B05a")));
		Chapter.Beats.Add(FName(TEXT("B06")));
		Chapter.Beats.Add(FName(TEXT("B07")));
		Chapter.Beats.Add(FName(TEXT("B07a")));
		Chapter.Beats.Add(FName(TEXT("B08")));
		Chapter.Beats.Add(FName(TEXT("B08a")));
		Chapter.Beats.Add(FName(TEXT("B09")));
		Chapter.Beats.Add(FName(TEXT("B10")));
		Chapter.Beats.Add(FName(TEXT("B11")));
		Chapter.Beats.Add(FName(TEXT("B12")));
		Chapter.Beats.Add(FName(TEXT("B12a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("6b"));
		Chapter.NextDirectChapter = FName(TEXT("7"));
		Chapter.NextMap = FName(TEXT("L_Trial2_Riverside1978"));
		Chapter.DirectNextMap = FName(TEXT("L_Hub_Lakemont"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trial1_to_trials2"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_trial1_to_s1"));
		Chapter.ShiftBeat = FName(TEXT("B11"));
		Chapter.RippleFrom = ETimelineState::S0;
		Chapter.RippleTo = ETimelineState::S1;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S0;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("6b"));
		Chapter.Name = FString(TEXT("The Fire of '78"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T2"));
		Chapter.Map = FName(TEXT("L_Trial2_Riverside1978"));
		Chapter.EntryState = ETimelineState::S1;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T2B.1")));
		Chapter.Beats.Add(FName(TEXT("T2B.2")));
		Chapter.Beats.Add(FName(TEXT("T2B.3")));
		Chapter.Beats.Add(FName(TEXT("T2B.3a")));
		Chapter.Beats.Add(FName(TEXT("T2B.4")));
		Chapter.Beats.Add(FName(TEXT("T2B.5")));
		Chapter.Beats.Add(FName(TEXT("T2B.5a")));
		Chapter.Beats.Add(FName(TEXT("T2B.6")));
		Chapter.Beats.Add(FName(TEXT("T2B.6a")));
		Chapter.Beats.Add(FName(TEXT("T2B.6b")));
		Chapter.Beats.Add(FName(TEXT("T2B.7")));
		Chapter.Beats.Add(FName(TEXT("T2B.8")));
		Chapter.Beats.Add(FName(TEXT("T2B.9")));
		Chapter.Beats.Add(FName(TEXT("T2B.10")));
		Chapter.Beats.Add(FName(TEXT("T2B.10a")));
		Chapter.Beats.Add(FName(TEXT("T2B.10b")));
		Chapter.Beats.Add(FName(TEXT("T2B.10c")));
		Chapter.Beats.Add(FName(TEXT("T2B.10d")));
		Chapter.Beats.Add(FName(TEXT("T2B.11")));
		Chapter.Beats.Add(FName(TEXT("T2B.12")));
		Chapter.Beats.Add(FName(TEXT("T2B.12a")));
		Chapter.Beats.Add(FName(TEXT("T2B.12b")));
		Chapter.Beats.Add(FName(TEXT("T2B.12c")));
		Chapter.Beats.Add(FName(TEXT("T2B.12d")));
		Chapter.Beats.Add(FName(TEXT("T2B.12e")));
		Chapter.Beats.Add(FName(TEXT("T2B.12f")));
		Chapter.Beats.Add(FName(TEXT("T2B.12g")));
		Chapter.Beats.Add(FName(TEXT("T2B.12h")));
		Chapter.Beats.Add(FName(TEXT("T2B.12i")));
		Chapter.Beats.Add(FName(TEXT("T2B.12j")));
		Chapter.bIsDetour = true;
		Chapter.NextChapter = FName(TEXT("6c"));
		Chapter.NextDirectChapter = FName(TEXT("7"));
		Chapter.NextMap = FName(TEXT("L_Trial3_Midtown1990s"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trials2_to_trials3"));
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = FName(TEXT("T2B.11"));
		Chapter.RippleFrom = ETimelineState::S1;
		Chapter.RippleTo = ETimelineState::S1a;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::Invalid;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("6c"));
		Chapter.Name = FString(TEXT("The Councilman"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T3"));
		Chapter.Map = FName(TEXT("L_Trial3_Midtown1990s"));
		Chapter.EntryState = ETimelineState::S1a;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T3B.1")));
		Chapter.Beats.Add(FName(TEXT("T3B.2")));
		Chapter.Beats.Add(FName(TEXT("T3B.2a")));
		Chapter.Beats.Add(FName(TEXT("T3B.3")));
		Chapter.Beats.Add(FName(TEXT("T3B.4")));
		Chapter.Beats.Add(FName(TEXT("T3B.4a")));
		Chapter.Beats.Add(FName(TEXT("T3B.5a")));
		Chapter.Beats.Add(FName(TEXT("T3B.5")));
		Chapter.Beats.Add(FName(TEXT("T3B.5b")));
		Chapter.Beats.Add(FName(TEXT("T3B.6")));
		Chapter.Beats.Add(FName(TEXT("T3B.7")));
		Chapter.Beats.Add(FName(TEXT("T3B.7a")));
		Chapter.Beats.Add(FName(TEXT("T3B.7b")));
		Chapter.Beats.Add(FName(TEXT("T3B.8")));
		Chapter.Beats.Add(FName(TEXT("T3B.9")));
		Chapter.Beats.Add(FName(TEXT("T3B.9a")));
		Chapter.Beats.Add(FName(TEXT("T3B.10a")));
		Chapter.Beats.Add(FName(TEXT("T3B.10")));
		Chapter.Beats.Add(FName(TEXT("T3B.11")));
		Chapter.Beats.Add(FName(TEXT("T3B.12")));
		Chapter.Beats.Add(FName(TEXT("T3B.12b")));
		Chapter.Beats.Add(FName(TEXT("T3B.12c")));
		Chapter.Beats.Add(FName(TEXT("T3B.12d")));
		Chapter.Beats.Add(FName(TEXT("T3B.12e")));
		Chapter.Beats.Add(FName(TEXT("T3B.12f")));
		Chapter.Beats.Add(FName(TEXT("T3B.12g")));
		Chapter.Beats.Add(FName(TEXT("T3B.12h")));
		Chapter.Beats.Add(FName(TEXT("T3B.12i")));
		Chapter.Beats.Add(FName(TEXT("T3B.12j")));
		Chapter.bIsDetour = true;
		Chapter.NextChapter = FName(TEXT("7"));
		Chapter.NextDirectChapter = FName(TEXT("7"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trials3_to_josh"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_trials3_to_josh"));
		Chapter.ShiftBeat = FName(TEXT("T3B.10"));
		Chapter.RippleFrom = ETimelineState::S1a;
		Chapter.RippleTo = ETimelineState::S1b;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::Invalid;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("7"));
		Chapter.Name = FString(TEXT("Two Worlds"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S1;
		Chapter.DetourEntryState = ETimelineState::S1b;
		Chapter.DetourBeat = FName(TEXT("T3B.12"));
		Chapter.Beats.Add(FName(TEXT("J07.1")));
		Chapter.Beats.Add(FName(TEXT("J07.1a")));
		Chapter.Beats.Add(FName(TEXT("J07.2")));
		Chapter.Beats.Add(FName(TEXT("J07.2a")));
		Chapter.Beats.Add(FName(TEXT("J07.3")));
		Chapter.Beats.Add(FName(TEXT("J07.3a")));
		Chapter.Beats.Add(FName(TEXT("J07.4")));
		Chapter.Beats.Add(FName(TEXT("J07.4a")));
		Chapter.Beats.Add(FName(TEXT("J07.5")));
		Chapter.Beats.Add(FName(TEXT("J07.5a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("8"));
		Chapter.NextDirectChapter = FName(TEXT("8"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = FName(TEXT("J07.5"));
		Chapter.RippleFrom = ETimelineState::S1;
		Chapter.RippleTo = ETimelineState::S2;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S1;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("8"));
		Chapter.Name = FString(TEXT("Interlude: The Squad"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J08.1")));
		Chapter.Beats.Add(FName(TEXT("J08.2")));
		Chapter.Beats.Add(FName(TEXT("J08.3")));
		Chapter.Beats.Add(FName(TEXT("J08.4")));
		Chapter.Beats.Add(FName(TEXT("J08.5")));
		Chapter.Beats.Add(FName(TEXT("J08.5a")));
		Chapter.Beats.Add(FName(TEXT("J08.6")));
		Chapter.Beats.Add(FName(TEXT("J08.6a")));
		Chapter.Beats.Add(FName(TEXT("J08.7")));
		Chapter.Beats.Add(FName(TEXT("J08.8")));
		Chapter.Beats.Add(FName(TEXT("J08.9")));
		Chapter.Beats.Add(FName(TEXT("J08.9a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("9"));
		Chapter.NextDirectChapter = FName(TEXT("9"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S2;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("9"));
		Chapter.Name = FString(TEXT("Strangers"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J09.1")));
		Chapter.Beats.Add(FName(TEXT("J09.1a")));
		Chapter.Beats.Add(FName(TEXT("J09.2")));
		Chapter.Beats.Add(FName(TEXT("J09.3")));
		Chapter.Beats.Add(FName(TEXT("J09.3a")));
		Chapter.Beats.Add(FName(TEXT("J09.4")));
		Chapter.Beats.Add(FName(TEXT("J09.4a")));
		Chapter.Beats.Add(FName(TEXT("J09.4b")));
		Chapter.Beats.Add(FName(TEXT("J09.4c")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("9b"));
		Chapter.NextDirectChapter = FName(TEXT("9b"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S2;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("9b"));
		Chapter.Name = FString(TEXT("Ruins of Riverside"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J9B.1")));
		Chapter.Beats.Add(FName(TEXT("J9B.1a")));
		Chapter.Beats.Add(FName(TEXT("J9B.2")));
		Chapter.Beats.Add(FName(TEXT("J9B.2a")));
		Chapter.Beats.Add(FName(TEXT("J9B.3")));
		Chapter.Beats.Add(FName(TEXT("J9B.3a")));
		Chapter.Beats.Add(FName(TEXT("J9B.3b")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("10"));
		Chapter.NextDirectChapter = FName(TEXT("10"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S2;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("10"));
		Chapter.Name = FString(TEXT("Code Red Convoy"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J10.1")));
		Chapter.Beats.Add(FName(TEXT("J10.2")));
		Chapter.Beats.Add(FName(TEXT("J10.3")));
		Chapter.Beats.Add(FName(TEXT("J10.3a")));
		Chapter.Beats.Add(FName(TEXT("J10.4")));
		Chapter.Beats.Add(FName(TEXT("J10.5")));
		Chapter.Beats.Add(FName(TEXT("J10.6")));
		Chapter.Beats.Add(FName(TEXT("J10.7")));
		Chapter.Beats.Add(FName(TEXT("J10.7a")));
		Chapter.Beats.Add(FName(TEXT("J10.8")));
		Chapter.Beats.Add(FName(TEXT("J10.8a")));
		Chapter.Beats.Add(FName(TEXT("J10.8b")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("11"));
		Chapter.NextDirectChapter = FName(TEXT("11"));
		Chapter.NextMap = FName(TEXT("L_Josh_Sewers"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Sewers"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S2;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("11"));
		Chapter.Name = FString(TEXT("The Plan"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Sewers"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J11.1")));
		Chapter.Beats.Add(FName(TEXT("J11.1a")));
		Chapter.Beats.Add(FName(TEXT("J11.2")));
		Chapter.Beats.Add(FName(TEXT("J11.2a")));
		Chapter.Beats.Add(FName(TEXT("J11.2b")));
		Chapter.Beats.Add(FName(TEXT("J11.2c")));
		Chapter.Beats.Add(FName(TEXT("J11.3")));
		Chapter.Beats.Add(FName(TEXT("J11.3a")));
		Chapter.Beats.Add(FName(TEXT("J11.3b")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("T4"));
		Chapter.NextDirectChapter = FName(TEXT("11b"));
		Chapter.NextMap = FName(TEXT("L_Trial4_Elevated1960s"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = FName(TEXT("handoff_josh_to_trial4"));
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S2;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("T4"));
		Chapter.Name = FString(TEXT("The Elevated Extension"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T4"));
		Chapter.Map = FName(TEXT("L_Trial4_Elevated1960s"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T4B.1")));
		Chapter.Beats.Add(FName(TEXT("T4B.2")));
		Chapter.Beats.Add(FName(TEXT("T4B.2b")));
		Chapter.Beats.Add(FName(TEXT("T4B.2a")));
		Chapter.Beats.Add(FName(TEXT("T4B.3")));
		Chapter.Beats.Add(FName(TEXT("T4B.3a")));
		Chapter.Beats.Add(FName(TEXT("T4B.4")));
		Chapter.Beats.Add(FName(TEXT("T4B.4a")));
		Chapter.Beats.Add(FName(TEXT("T4B.5")));
		Chapter.Beats.Add(FName(TEXT("T4B.5a")));
		Chapter.Beats.Add(FName(TEXT("T4B.5b")));
		Chapter.Beats.Add(FName(TEXT("T4B.5c")));
		Chapter.Beats.Add(FName(TEXT("T4B.6")));
		Chapter.Beats.Add(FName(TEXT("T4B.6a")));
		Chapter.Beats.Add(FName(TEXT("T4B.7")));
		Chapter.Beats.Add(FName(TEXT("T4B.7a")));
		Chapter.Beats.Add(FName(TEXT("T4B.7b")));
		Chapter.Beats.Add(FName(TEXT("T4B.7c")));
		Chapter.Beats.Add(FName(TEXT("T4B.7d")));
		Chapter.Beats.Add(FName(TEXT("T4B.7e")));
		Chapter.Beats.Add(FName(TEXT("T4B.7f")));
		Chapter.Beats.Add(FName(TEXT("T4B.7g")));
		Chapter.Beats.Add(FName(TEXT("T4B.7h")));
		Chapter.Beats.Add(FName(TEXT("T4B.7i")));
		Chapter.bIsDetour = true;
		Chapter.NextChapter = FName(TEXT("11b"));
		Chapter.NextDirectChapter = FName(TEXT("11b"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trial4_to_11b"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_trial4_to_11b"));
		Chapter.ShiftBeat = FName(TEXT("T4B.6"));
		Chapter.RippleFrom = ETimelineState::S2;
		Chapter.RippleTo = ETimelineState::S2a;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::Invalid;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("11b"));
		Chapter.Name = FString(TEXT("The Severed Line"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.DetourEntryState = ETimelineState::S2a;
		Chapter.DetourBeat = FName(TEXT("T4B.7"));
		Chapter.Beats.Add(FName(TEXT("J11B.1")));
		Chapter.Beats.Add(FName(TEXT("J11B.2")));
		Chapter.Beats.Add(FName(TEXT("J11B.3")));
		Chapter.Beats.Add(FName(TEXT("J11B.4")));
		Chapter.Beats.Add(FName(TEXT("J11B.5")));
		Chapter.Beats.Add(FName(TEXT("J11B.6")));
		Chapter.Beats.Add(FName(TEXT("J11B.7")));
		Chapter.Beats.Add(FName(TEXT("J11B.7a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("T5"));
		Chapter.NextDirectChapter = FName(TEXT("12"));
		Chapter.NextMap = FName(TEXT("L_Trial5_Courthouse1980s"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.HandoffMethod = FName(TEXT("handoff_11b_to_trial5"));
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = FName(TEXT("J11B.2"));
		Chapter.RippleFrom = ETimelineState::S2;
		Chapter.RippleTo = ETimelineState::S2a;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S2;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("T5"));
		Chapter.Name = FString(TEXT("The Judge"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T5"));
		Chapter.Map = FName(TEXT("L_Trial5_Courthouse1980s"));
		Chapter.EntryState = ETimelineState::S2a;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T5B.1")));
		Chapter.Beats.Add(FName(TEXT("T5B.2")));
		Chapter.Beats.Add(FName(TEXT("T5B.2a")));
		Chapter.Beats.Add(FName(TEXT("T5B.3")));
		Chapter.Beats.Add(FName(TEXT("T5B.3a")));
		Chapter.Beats.Add(FName(TEXT("T5B.4")));
		Chapter.Beats.Add(FName(TEXT("T5B.4a")));
		Chapter.Beats.Add(FName(TEXT("T5B.5")));
		Chapter.Beats.Add(FName(TEXT("T5B.5a")));
		Chapter.Beats.Add(FName(TEXT("T5B.5b")));
		Chapter.Beats.Add(FName(TEXT("T5B.6")));
		Chapter.Beats.Add(FName(TEXT("T5B.6a")));
		Chapter.Beats.Add(FName(TEXT("T5B.7")));
		Chapter.Beats.Add(FName(TEXT("T5B.7a")));
		Chapter.Beats.Add(FName(TEXT("T5B.7b")));
		Chapter.Beats.Add(FName(TEXT("T5B.7c")));
		Chapter.Beats.Add(FName(TEXT("T5B.7d")));
		Chapter.Beats.Add(FName(TEXT("T5B.7e")));
		Chapter.Beats.Add(FName(TEXT("T5B.7f")));
		Chapter.Beats.Add(FName(TEXT("T5B.7g")));
		Chapter.Beats.Add(FName(TEXT("T5B.7h")));
		Chapter.Beats.Add(FName(TEXT("T5B.7i")));
		Chapter.bIsDetour = true;
		Chapter.NextChapter = FName(TEXT("12"));
		Chapter.NextDirectChapter = FName(TEXT("12"));
		Chapter.NextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trial5_to_12"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_trial5_to_12"));
		Chapter.ShiftBeat = FName(TEXT("T5B.6"));
		Chapter.RippleFrom = ETimelineState::S2a;
		Chapter.RippleTo = ETimelineState::S3;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::Invalid;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("12"));
		Chapter.Name = FString(TEXT("Recruited"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_FAR"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J12.1")));
		Chapter.Beats.Add(FName(TEXT("J12.1a")));
		Chapter.Beats.Add(FName(TEXT("J12.2")));
		Chapter.Beats.Add(FName(TEXT("J12.3")));
		Chapter.Beats.Add(FName(TEXT("J12.3a")));
		Chapter.Beats.Add(FName(TEXT("J12.3b")));
		Chapter.Beats.Add(FName(TEXT("J12.3c")));
		Chapter.Beats.Add(FName(TEXT("J12.3d")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("13"));
		Chapter.NextDirectChapter = FName(TEXT("13"));
		Chapter.NextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::S2a;
		Chapter.ArriveState = ETimelineState::S2a;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("13"));
		Chapter.Name = FString(TEXT("Breach"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_FAR"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J13.1")));
		Chapter.Beats.Add(FName(TEXT("J13.1a")));
		Chapter.Beats.Add(FName(TEXT("J13.1b")));
		Chapter.Beats.Add(FName(TEXT("J13.2")));
		Chapter.Beats.Add(FName(TEXT("J13.2a")));
		Chapter.Beats.Add(FName(TEXT("J13.3")));
		Chapter.Beats.Add(FName(TEXT("J13.3a")));
		Chapter.Beats.Add(FName(TEXT("J13.3b")));
		Chapter.Beats.Add(FName(TEXT("J13.3c")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("13b"));
		Chapter.NextDirectChapter = FName(TEXT("13b"));
		Chapter.NextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_FAR"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S3;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("13b"));
		Chapter.Name = FString(TEXT("The Tether"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_FAR"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J13B.1")));
		Chapter.Beats.Add(FName(TEXT("J13B.1a")));
		Chapter.Beats.Add(FName(TEXT("J13B.1b")));
		Chapter.Beats.Add(FName(TEXT("J13B.2")));
		Chapter.Beats.Add(FName(TEXT("J13B.2a")));
		Chapter.Beats.Add(FName(TEXT("J13B.2b")));
		Chapter.Beats.Add(FName(TEXT("J13B.2c")));
		Chapter.Beats.Add(FName(TEXT("J13B.2d")));
		Chapter.Beats.Add(FName(TEXT("J13B.2e")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("T6"));
		Chapter.NextDirectChapter = FName(TEXT("13c"));
		Chapter.NextMap = FName(TEXT("L_Trial6_Family1990s"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = FName(TEXT("handoff_13b_to_trial6"));
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S3;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("T6"));
		Chapter.Name = FString(TEXT("The Family"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T6"));
		Chapter.Map = FName(TEXT("L_Trial6_Family1990s"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T6B.1")));
		Chapter.Beats.Add(FName(TEXT("T6B.2")));
		Chapter.Beats.Add(FName(TEXT("T6B.2a")));
		Chapter.Beats.Add(FName(TEXT("T6B.3")));
		Chapter.Beats.Add(FName(TEXT("T6B.4")));
		Chapter.Beats.Add(FName(TEXT("T6B.4a")));
		Chapter.Beats.Add(FName(TEXT("T6B.4b")));
		Chapter.Beats.Add(FName(TEXT("T6B.5")));
		Chapter.Beats.Add(FName(TEXT("T6B.5a")));
		Chapter.Beats.Add(FName(TEXT("T6B.5b")));
		Chapter.Beats.Add(FName(TEXT("T6B.6")));
		Chapter.Beats.Add(FName(TEXT("T6B.6a")));
		Chapter.Beats.Add(FName(TEXT("T6B.7")));
		Chapter.Beats.Add(FName(TEXT("T6B.7a")));
		Chapter.Beats.Add(FName(TEXT("T6B.7b")));
		Chapter.Beats.Add(FName(TEXT("T6B.7c")));
		Chapter.Beats.Add(FName(TEXT("T6B.7d")));
		Chapter.Beats.Add(FName(TEXT("T6B.7e")));
		Chapter.Beats.Add(FName(TEXT("T6B.7f")));
		Chapter.Beats.Add(FName(TEXT("T6B.7g")));
		Chapter.Beats.Add(FName(TEXT("T6B.7h")));
		Chapter.Beats.Add(FName(TEXT("T6B.7i")));
		Chapter.bIsDetour = true;
		Chapter.NextChapter = FName(TEXT("13c"));
		Chapter.NextDirectChapter = FName(TEXT("13c"));
		Chapter.NextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Riverside"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trial6_to_13c"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_trial6_to_13c"));
		Chapter.ShiftBeat = FName(TEXT("T6B.6"));
		Chapter.RippleFrom = ETimelineState::S3;
		Chapter.RippleTo = ETimelineState::S3a;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::Invalid;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("13c"));
		Chapter.Name = FString(TEXT("No Place Like Home"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.DetourEntryState = ETimelineState::S3a;
		Chapter.DetourBeat = FName(TEXT("T6B.7"));
		Chapter.Beats.Add(FName(TEXT("J13C.1")));
		Chapter.Beats.Add(FName(TEXT("J13C.1a")));
		Chapter.Beats.Add(FName(TEXT("J13C.2")));
		Chapter.Beats.Add(FName(TEXT("J13C.2a")));
		Chapter.Beats.Add(FName(TEXT("J13C.3")));
		Chapter.Beats.Add(FName(TEXT("J13C.3a")));
		Chapter.Beats.Add(FName(TEXT("J13C.3b")));
		Chapter.Beats.Add(FName(TEXT("J13C.3c")));
		Chapter.Beats.Add(FName(TEXT("J13C.3d")));
		Chapter.Beats.Add(FName(TEXT("J13C.3e")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("14"));
		Chapter.NextDirectChapter = FName(TEXT("14"));
		Chapter.NextMap = FName(TEXT("L_Josh_Sewers"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Sewers"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = FName(TEXT("J13C.2"));
		Chapter.RippleFrom = ETimelineState::S3;
		Chapter.RippleTo = ETimelineState::S3a;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S3;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("14"));
		Chapter.Name = FString(TEXT("March on Rivers"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Sewers"));
		Chapter.EntryState = ETimelineState::S3a;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J14.1")));
		Chapter.Beats.Add(FName(TEXT("J14.1a")));
		Chapter.Beats.Add(FName(TEXT("J14.2")));
		Chapter.Beats.Add(FName(TEXT("J14.2a")));
		Chapter.Beats.Add(FName(TEXT("J14.3")));
		Chapter.Beats.Add(FName(TEXT("J14.4")));
		Chapter.Beats.Add(FName(TEXT("J14.4a")));
		Chapter.Beats.Add(FName(TEXT("J14.4b")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("T7"));
		Chapter.NextDirectChapter = FName(TEXT("15"));
		Chapter.NextMap = FName(TEXT("L_Trial7_CityHall"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.HandoffMethod = FName(TEXT("handoff_14_to_trial7"));
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S3a;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("T7"));
		Chapter.Name = FString(TEXT("The Mayor"));
		Chapter.Owner = ECampaignChapterOwner::Trials;
		Chapter.TrialId = FName(TEXT("T7"));
		Chapter.Map = FName(TEXT("L_Trial7_CityHall"));
		Chapter.EntryState = ETimelineState::S3a;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("T7B.1")));
		Chapter.Beats.Add(FName(TEXT("T7B.2")));
		Chapter.Beats.Add(FName(TEXT("T7B.2a")));
		Chapter.Beats.Add(FName(TEXT("T7B.3")));
		Chapter.Beats.Add(FName(TEXT("T7B.4")));
		Chapter.Beats.Add(FName(TEXT("T7B.4a")));
		Chapter.Beats.Add(FName(TEXT("T7B.4b")));
		Chapter.Beats.Add(FName(TEXT("T7B.5")));
		Chapter.Beats.Add(FName(TEXT("T7B.5a")));
		Chapter.Beats.Add(FName(TEXT("T7B.5b")));
		Chapter.Beats.Add(FName(TEXT("T7B.6")));
		Chapter.Beats.Add(FName(TEXT("T7B.6a")));
		Chapter.Beats.Add(FName(TEXT("T7B.7")));
		Chapter.Beats.Add(FName(TEXT("T7B.7a")));
		Chapter.Beats.Add(FName(TEXT("T7B.7b")));
		Chapter.Beats.Add(FName(TEXT("T7B.7c")));
		Chapter.Beats.Add(FName(TEXT("T7B.7d")));
		Chapter.Beats.Add(FName(TEXT("T7B.7e")));
		Chapter.Beats.Add(FName(TEXT("T7B.7f")));
		Chapter.Beats.Add(FName(TEXT("T7B.7g")));
		Chapter.Beats.Add(FName(TEXT("T7B.7h")));
		Chapter.Beats.Add(FName(TEXT("T7B.7i")));
		Chapter.bIsDetour = true;
		Chapter.NextChapter = FName(TEXT("15"));
		Chapter.NextDirectChapter = FName(TEXT("15"));
		Chapter.NextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.HandoffMethod = FName(TEXT("handoff_trial7_to_15"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_trial7_to_15"));
		Chapter.ShiftBeat = FName(TEXT("T7B.6"));
		Chapter.RippleFrom = ETimelineState::S3a;
		Chapter.RippleTo = ETimelineState::S4;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::Invalid;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("15"));
		Chapter.Name = FString(TEXT("Eyes in the Sky"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Campus"));
		Chapter.EntryState = ETimelineState::S3a;
		Chapter.DetourEntryState = ETimelineState::S4;
		Chapter.DetourBeat = FName(TEXT("T7B.7"));
		Chapter.Beats.Add(FName(TEXT("J15.1")));
		Chapter.Beats.Add(FName(TEXT("J15.2")));
		Chapter.Beats.Add(FName(TEXT("J15.2a")));
		Chapter.Beats.Add(FName(TEXT("J15.3")));
		Chapter.Beats.Add(FName(TEXT("J15.3a")));
		Chapter.Beats.Add(FName(TEXT("J15.4")));
		Chapter.Beats.Add(FName(TEXT("J15.4a")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("16"));
		Chapter.NextDirectChapter = FName(TEXT("16"));
		Chapter.NextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S3a;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("16"));
		Chapter.Name = FString(TEXT("The Spider + the glass elevator"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Campus"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J16.1")));
		Chapter.Beats.Add(FName(TEXT("J16.1a")));
		Chapter.Beats.Add(FName(TEXT("J16.1b")));
		Chapter.Beats.Add(FName(TEXT("J16.2")));
		Chapter.Beats.Add(FName(TEXT("J16.2a")));
		Chapter.Beats.Add(FName(TEXT("J16.3")));
		Chapter.Beats.Add(FName(TEXT("J16.3a")));
		Chapter.Beats.Add(FName(TEXT("J16.3b")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("17"));
		Chapter.NextDirectChapter = FName(TEXT("17"));
		Chapter.NextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.DirectNextMap = FName(TEXT("L_Josh_Campus"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::S3a;
		Chapter.ArriveState = ETimelineState::S3a;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("17"));
		Chapter.Name = FString(TEXT("Remember"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Josh_Campus"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J17.1")));
		Chapter.Beats.Add(FName(TEXT("J17.1a")));
		Chapter.Beats.Add(FName(TEXT("J17.1b")));
		Chapter.Beats.Add(FName(TEXT("J17.2")));
		Chapter.Beats.Add(FName(TEXT("J17.2a")));
		Chapter.Beats.Add(FName(TEXT("J17.2b")));
		Chapter.Beats.Add(FName(TEXT("J17.3")));
		Chapter.Beats.Add(FName(TEXT("J17.3a")));
		Chapter.Beats.Add(FName(TEXT("J17.4")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("18"));
		Chapter.NextDirectChapter = FName(TEXT("18"));
		Chapter.NextMap = FName(TEXT("L_Miami1989"));
		Chapter.DirectNextMap = FName(TEXT("L_Miami1989"));
		Chapter.HandoffMethod = FName(TEXT("handoff_campus_to_miami"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_campus_to_miami"));
		Chapter.ShiftBeat = FName(TEXT("J17.4"));
		Chapter.RippleFrom = ETimelineState::S4;
		Chapter.RippleTo = ETimelineState::S5;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S4;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("18"));
		Chapter.Name = FString(TEXT("Miami, 1989"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Miami1989"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J18.1")));
		Chapter.Beats.Add(FName(TEXT("J18.1a")));
		Chapter.Beats.Add(FName(TEXT("J18.2")));
		Chapter.Beats.Add(FName(TEXT("J18.2a")));
		Chapter.Beats.Add(FName(TEXT("J18.3")));
		Chapter.Beats.Add(FName(TEXT("J18.3a")));
		Chapter.Beats.Add(FName(TEXT("J18.3b")));
		Chapter.Beats.Add(FName(TEXT("J18.3c")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("19"));
		Chapter.NextDirectChapter = FName(TEXT("19"));
		Chapter.NextMap = FName(TEXT("L_Miami1989"));
		Chapter.DirectNextMap = FName(TEXT("L_Miami1989"));
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S5;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("19"));
		Chapter.Name = FString(TEXT("Miami High"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Miami1989"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("J19.1")));
		Chapter.Beats.Add(FName(TEXT("J19.1a")));
		Chapter.Beats.Add(FName(TEXT("J19.2")));
		Chapter.Beats.Add(FName(TEXT("J19.2a")));
		Chapter.Beats.Add(FName(TEXT("J19.3")));
		Chapter.Beats.Add(FName(TEXT("J19.3a")));
		Chapter.Beats.Add(FName(TEXT("J19.4")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = FName(TEXT("E"));
		Chapter.NextDirectChapter = FName(TEXT("E"));
		Chapter.NextMap = FName(TEXT("L_Prologue_Gala"));
		Chapter.DirectNextMap = FName(TEXT("L_Prologue_Gala"));
		Chapter.HandoffMethod = FName(TEXT("handoff_miami_to_epilogue"));
		Chapter.DirectHandoffMethod = FName(TEXT("handoff_miami_to_epilogue"));
		Chapter.ShiftBeat = FName(TEXT("J19.4"));
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S5;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoCampaignChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("E"));
		Chapter.Name = FString(TEXT("Echo"));
		Chapter.Owner = ECampaignChapterOwner::Hub;
		Chapter.TrialId = NAME_None;
		Chapter.Map = FName(TEXT("L_Prologue_Gala"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.DetourEntryState = ETimelineState::Invalid;
		Chapter.DetourBeat = NAME_None;
		Chapter.Beats.Add(FName(TEXT("JE.1")));
		Chapter.Beats.Add(FName(TEXT("JE.1a")));
		Chapter.Beats.Add(FName(TEXT("JE.1b")));
		Chapter.Beats.Add(FName(TEXT("JE.2")));
		Chapter.Beats.Add(FName(TEXT("JE.3")));
		Chapter.Beats.Add(FName(TEXT("JE.4")));
		Chapter.Beats.Add(FName(TEXT("JE.5")));
		Chapter.Beats.Add(FName(TEXT("JE.6")));
		Chapter.Beats.Add(FName(TEXT("JE.7")));
		Chapter.Beats.Add(FName(TEXT("JE.8")));
		Chapter.Beats.Add(FName(TEXT("JE.9")));
		Chapter.bIsDetour = false;
		Chapter.NextChapter = NAME_None;
		Chapter.NextDirectChapter = NAME_None;
		Chapter.NextMap = NAME_None;
		Chapter.DirectNextMap = NAME_None;
		Chapter.HandoffMethod = NAME_None;
		Chapter.DirectHandoffMethod = NAME_None;
		Chapter.ShiftBeat = NAME_None;
		Chapter.RippleFrom = ETimelineState::Invalid;
		Chapter.RippleTo = ETimelineState::Invalid;
		Chapter.SilentEntryMoveFrom = ETimelineState::Invalid;
		Chapter.ArriveState = ETimelineState::S5;
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	return Chapters;
}

TArray<FEchoCampaignBeatSpec> FEchoCampaignData::BuildCampaignBeats()
{
	TArray<FEchoCampaignBeatSpec> Beats;
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P01"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("Red Carpet"));
		Beat.Objective = FString(TEXT("Walk the red carpet into the hall."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P01a"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("The Press Pit"));
		Beat.Objective = FString(TEXT("Walk past the press pit. They are already shouting questions."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P02"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("The Speech"));
		Beat.Objective = FString(TEXT("Give the speech. Hit the beats when the crowd is with you."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P02a"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("The Board Table"));
		Beat.Objective = FString(TEXT("Marlow corners you off-stage. Give him an answer."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P03"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("The Reveal"));
		Beat.Objective = FString(TEXT("Point at the car. Unveil the Echo."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P04"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("Backstage"));
		Beat.Objective = FString(TEXT("Walk the red carpet with the assistant. Set the board meeting."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("P05"));
		Beat.ChapterId = FName(TEXT("P"));
		Beat.Name = FString(TEXT("Isabella"));
		Beat.Objective = FString(TEXT("Talk to Isabella. She is sick. She wants you to stay."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("I01"));
		Beat.ChapterId = FName(TEXT("1"));
		Beat.Name = FString(TEXT("The Limo"));
		Beat.Objective = FString(TEXT("Ride home. Look out at Lakemont."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("I01a"));
		Beat.ChapterId = FName(TEXT("1"));
		Beat.Name = FString(TEXT("The Driver's Warning"));
		Beat.Objective = FString(TEXT("Eddie the driver saw something. Decide what to do with it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("I02"));
		Beat.ChapterId = FName(TEXT("1"));
		Beat.Name = FString(TEXT("Home Alone"));
		Beat.Objective = FString(TEXT("Put your things down. Then listen."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("I02a"));
		Beat.ChapterId = FName(TEXT("1"));
		Beat.Name = FString(TEXT("The Heels"));
		Beat.Objective = FString(TEXT("Take your heels off. Keep one in your hand."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("I03"));
		Beat.ChapterId = FName(TEXT("1"));
		Beat.Name = FString(TEXT("Glass"));
		Beat.Objective = FString(TEXT("Hide. Survive as long as you can."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("R01"));
		Beat.ChapterId = FName(TEXT("2"));
		Beat.Name = FString(TEXT("11 PM"));
		Beat.Objective = FString(TEXT("Come home. Open the door."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("R01a"));
		Beat.ChapterId = FName(TEXT("2"));
		Beat.Name = FString(TEXT("The Call"));
		Beat.Objective = FString(TEXT("Call Detective Okafor. Decide how much to tell him."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("R02"));
		Beat.ChapterId = FName(TEXT("2"));
		Beat.Name = FString(TEXT("Rainy Funeral"));
		Beat.Objective = FString(TEXT("Give the eulogy. Choose what you say about her."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("R02a"));
		Beat.ChapterId = FName(TEXT("2"));
		Beat.Name = FString(TEXT("The Mourners"));
		Beat.Objective = FString(TEXT("Walk the cemetery path. Aunt Celia is waiting."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("R03"));
		Beat.ChapterId = FName(TEXT("2"));
		Beat.Name = FString(TEXT("The Board"));
		Beat.Objective = FString(TEXT("Link the evidence. Find who did this."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("R03a"));
		Beat.ChapterId = FName(TEXT("2"));
		Beat.Name = FString(TEXT("The Tip Line"));
		Beat.Objective = FString(TEXT("Link each tip-line caller to what they saw."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("A01"));
		Beat.ChapterId = FName(TEXT("3"));
		Beat.Name = FString(TEXT("Night Drive"));
		Beat.Objective = FString(TEXT("Drive to their house. Do not be seen."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("A02"));
		Beat.ChapterId = FName(TEXT("3"));
		Beat.Name = FString(TEXT("Sneak In"));
		Beat.Objective = FString(TEXT("Get inside without being heard."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("A02a"));
		Beat.ChapterId = FName(TEXT("3"));
		Beat.Name = FString(TEXT("The Back Window"));
		Beat.Objective = FString(TEXT("Look through the back window before you go in."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("A03"));
		Beat.ChapterId = FName(TEXT("3"));
		Beat.Name = FString(TEXT("The Shooting"));
		Beat.Objective = FString(TEXT("Do it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("A04"));
		Beat.ChapterId = FName(TEXT("3"));
		Beat.Name = FString(TEXT("Cover-Up"));
		Beat.Objective = FString(TEXT("Leave nothing. Casings, gasoline, stove, candle."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("T01"));
		Beat.ChapterId = FName(TEXT("4"));
		Beat.Name = FString(TEXT("Time Is Like Paper"));
		Beat.Objective = FString(TEXT("Tear the photo. See it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("T02"));
		Beat.ChapterId = FName(TEXT("4"));
		Beat.Name = FString(TEXT("The Formula"));
		Beat.Objective = FString(TEXT("Work the formula. Fill the whiteboard."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("T02a"));
		Beat.ChapterId = FName(TEXT("4"));
		Beat.Name = FString(TEXT("The Drawer"));
		Beat.Objective = FString(TEXT("Open the drawer. Pick the thing that proves the tear worked."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("T03"));
		Beat.ChapterId = FName(TEXT("4"));
		Beat.Name = FString(TEXT("Harvard"));
		Beat.Objective = FString(TEXT("Convince Professor Witmore."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("T03a"));
		Beat.ChapterId = FName(TEXT("4"));
		Beat.Name = FString(TEXT("The Walk to Harvard"));
		Beat.Objective = FString(TEXT("Walk with Witmore to the window. Hear the cost."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("S01"));
		Beat.ChapterId = FName(TEXT("5"));
		Beat.Name = FString(TEXT("The Lab"));
		Beat.Objective = FString(TEXT("Build the machine. No mistakes."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("S01a"));
		Beat.ChapterId = FName(TEXT("5"));
		Beat.Name = FString(TEXT("The Crew"));
		Beat.Objective = FString(TEXT("Brief the crew. Decide what they get to know."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("S02"));
		Beat.ChapterId = FName(TEXT("5"));
		Beat.Name = FString(TEXT("The Objection"));
		Beat.Objective = FString(TEXT("Hear her out. Then decide."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("S03"));
		Beat.ChapterId = FName(TEXT("5"));
		Beat.Name = FString(TEXT("Choose the Target"));
		Beat.Objective = FString(TEXT("Pick the test target. John Cortaz."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("S04"));
		Beat.ChapterId = FName(TEXT("5"));
		Beat.Name = FString(TEXT("Into Trial 1"));
		Beat.Objective = FString(TEXT("Suit up. Walk into the portal."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B01"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Arrival"));
		Beat.Objective = FString(TEXT("Hide the suits."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B01a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Portal Dies"));
		Beat.Objective = FString(TEXT("Watch the portal fold shut behind you."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B02"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Alley"));
		Beat.Objective = FString(TEXT("Find the street."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B02a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Under the El"));
		Beat.Objective = FString(TEXT("Walk under the El. A train passes overhead."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B03"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Blend In"));
		Beat.Objective = FString(TEXT("Walk to the corner. Keep your head down."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B03a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Beat Cop"));
		Beat.Objective = FString(TEXT("The officer is looking at you. Answer him with your face."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B04"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Lucky Star"));
		Beat.Objective = FString(TEXT("Cross Delancey."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B04a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Boy Waves"));
		Beat.Objective = FString(TEXT("The boy waves. Wave back, or keep walking."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B05"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Address"));
		Beat.Objective = FString(TEXT("Cross Cutler. Find the address."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B05a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Shoe Shop"));
		Beat.Objective = FString(TEXT("Read the sign. This is his shop, too."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B06"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Lock"));
		Beat.Objective = FString(TEXT("Pick the lock. Tyler and John screen you."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B07"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Split Up"));
		Beat.Objective = FString(TEXT("Split up. Find him."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B07a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Stairwell"));
		Beat.Objective = FString(TEXT("Climb the stairs slowly. Every step creaks."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B08"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Downstairs"));
		Beat.Objective = FString(TEXT("Search the apartment. Stay quiet."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B08a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Photograph"));
		Beat.Objective = FString(TEXT("Search the living room. Link what Cortaz kept to what it proves."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B09"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Upstairs"));
		Beat.Objective = FString(TEXT("Follow the TV."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B10"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Gas and a Candle"));
		Beat.Objective = FString(TEXT("Regroup downstairs."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B11"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Snap-Back"));
		Beat.Objective = FString(TEXT("Get out-"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B12"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("Aftermath"));
		Beat.Objective = FString(TEXT("Walk to the Lucky Star. See what changed."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("B12a"));
		Beat.ChapterId = FName(TEXT("6"));
		Beat.Name = FString(TEXT("The Ledger, Changed"));
		Beat.Objective = FString(TEXT("Read the Ledger on the news stand. It says something different now."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.1"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("Wake Up"));
		Beat.Objective = FString(TEXT("Wake up. First person. The room is wrong."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.1a"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("The Textbook"));
		Beat.Objective = FString(TEXT("Three things changed overnight \u2014 a photo, a textbook, a newspaper. Link each to what it proves."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.2"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("Two Photos"));
		Beat.Objective = FString(TEXT("Look at the photos. Both versions are true."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.2a"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("Dad's Chair"));
		Beat.Objective = FString(TEXT("Dad's chair. Empty, in one version. Occupied, in the other."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.3"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("The Billboard"));
		Beat.Objective = FString(TEXT("Run to the corner. The billboard is Rivers."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.3a"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("The Neighbour"));
		Beat.Objective = FString(TEXT("A neighbour on her step asks if you are all right. What do you tell her?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.4"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("Run"));
		Beat.Objective = FString(TEXT("Run to the ruined school. Bombs are falling."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.4a"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("The Survivor"));
		Beat.Objective = FString(TEXT("A man hides in the ruined school doorway. The bombs are still falling. What do you tell him?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.5"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("The Ripple"));
		Beat.Objective = FString(TEXT("The world changes around you. S1 -> S2, live."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J07.5a"));
		Beat.ChapterId = FName(TEXT("7"));
		Beat.Name = FString(TEXT("The Neighbour's Door"));
		Beat.Objective = FString(TEXT("A neighbour knocks on the ruined school door, looking for her son. Knock back, or let her pass?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.1"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Breach"));
		Beat.Objective = FString(TEXT("Breach the apartment. Early-1900s Chicago."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.2"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Capone"));
		Beat.Objective = FString(TEXT("A young Al Capone. The squad does what it came to do."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.3"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("The Robbery Night"));
		Beat.Objective = FString(TEXT("Rivers ambushes the burglars at his own house. Isabella lives."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.4"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Khan"));
		Beat.Objective = FString(TEXT("A flash. Another flat, another child. You did not choose this."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.5"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Debrief"));
		Beat.Objective = FString(TEXT("The squad leader asks what you saw in the flash."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.5a"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("What You Saw, Again"));
		Beat.Objective = FString(TEXT("Alone with the leader: he asks again what the flash showed."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.6"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Rivers Waits"));
		Beat.Objective = FString(TEXT("Rivers is in the dark of his own house, waiting for the burglars."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.6a"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Rivers' Hands"));
		Beat.Objective = FString(TEXT("Rivers waits in the dark. The leader watches him. Ask what his hands did, or stay silent?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.7"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("The Ambush"));
		Beat.Objective = FString(TEXT("Rivers takes the burglars. Isabella lives."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.8"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Isabella Lives"));
		Beat.Objective = FString(TEXT("Isabella comes home, takes her medicine, and lives."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.9"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("Collapse"));
		Beat.Objective = FString(TEXT("Crossing back costs you. The vision ends."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J08.9a"));
		Beat.ChapterId = FName(TEXT("8"));
		Beat.Name = FString(TEXT("The Other Timeline"));
		Beat.Objective = FString(TEXT("One last sight as the vision ends: the house, whole, Dad alive."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.1"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("Strangers"));
		Beat.Objective = FString(TEXT("They do not know you. Prove you know them."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.1a"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("Charlie's Joke Falls Flat"));
		Beat.Objective = FString(TEXT("Charlie jokes. Dylan snaps. Whose side are you on?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.2"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("The Chalkboard"));
		Beat.Objective = FString(TEXT("Work it out on the chalkboard. Link the bodega, the fire, and Rivers."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.3"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("Ava Remembers"));
		Beat.Objective = FString(TEXT("Ava half-remembers you. She passes out."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.3a"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("Ava's Headache"));
		Beat.Objective = FString(TEXT("Ava's half-memory gives her a headache. Hold her hand through it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.4"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("The Textbook"));
		Beat.Objective = FString(TEXT("The textbook changes in your hands. Timeline Sight, again."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.4a"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("The Changed Page"));
		Beat.Objective = FString(TEXT("Ava asks what the book said before it changed. Tell her, or keep it to yourself."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.4b"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("The Radio"));
		Beat.Objective = FString(TEXT("Charlie finds a radio that still plays the old world. Tell them what it says, or keep it to yourself?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J09.4c"));
		Beat.ChapterId = FName(TEXT("9"));
		Beat.Name = FString(TEXT("The Captain's Crossing"));
		Beat.Objective = FString(TEXT("The ferry captain's river is not on the Squad's map. Trust the river, or fear it?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.1"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("Cross Riverside"));
		Beat.Objective = FString(TEXT("Cross war-torn Riverside to find Charlie's sewer guide."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.1a"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("The Market Stall"));
		Beat.Objective = FString(TEXT("A Death Squad foot patrol works the market. Cross it without being seen."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.2"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("The Guide"));
		Beat.Objective = FString(TEXT("Find Charlie's friend, the sewer guide."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.2a"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("The Guide's Price"));
		Beat.Objective = FString(TEXT("The guide names his price before he names the way."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.3"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("Echoes of War"));
		Beat.Objective = FString(TEXT("Find 3 echoes in the ruins (Timeline Sight)."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.3a"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("The Letter"));
		Beat.Objective = FString(TEXT("A survivor asks you to carry a letter across the district. Take it, or leave it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J9B.3b"));
		Beat.ChapterId = FName(TEXT("9b"));
		Beat.Name = FString(TEXT("The Shelter List"));
		Beat.Objective = FString(TEXT("A survivor hands Dylan a list of names at the shelter. Carry it across the district, or leave it with them?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.1"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Take the Wheel"));
		Beat.Objective = FString(TEXT("The driver is hit. Take the wheel of the armored ambulance."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.2"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Rammed"));
		Beat.Objective = FString(TEXT("A German car rams you. PIT it \u2014 slow motion."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.3"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("The Gates"));
		Beat.Objective = FString(TEXT("Helicopter cover to the Rivers Industries gates. Defib beats."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.3a"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Rivers' Hand"));
		Beat.Objective = FString(TEXT("In the ambulance, Rivers grabs your wrist. What do you promise him?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.4"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("PIT Flip"));
		Beat.Objective = FString(TEXT("The escort car tries the same move. PIT it \u2014 slow motion."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.5"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Defib"));
		Beat.Objective = FString(TEXT("Rivers' eyes open. The ceiling of the ambulance is blurred."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.6"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Second Ram"));
		Beat.Objective = FString(TEXT("A second German car tries the same move. Clear the wave."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.7"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Helicopter Cover"));
		Beat.Objective = FString(TEXT("The helicopter walks fire ahead of you to the gates."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.7a"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Through the Gates"));
		Beat.Objective = FString(TEXT("The helicopter lifts off. The convoy rolls through the gates."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.8"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("Revived"));
		Beat.Objective = FString(TEXT("Rivers wakes. What do you tell him?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.8a"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("The Driver"));
		Beat.Objective = FString(TEXT("The hit driver is in the back, and the medic is working on him. Help, or stay with Rivers."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J10.8b"));
		Beat.ChapterId = FName(TEXT("10"));
		Beat.Name = FString(TEXT("The Driver's Name"));
		Beat.Objective = FString(TEXT("The driver is still breathing, barely. The medic works on him. Ask his name, or let him stay a stranger?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.1"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Map"));
		Beat.Objective = FString(TEXT("Plan the heist on the school map. Order the sewer steps."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.1a"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Second Map"));
		Beat.Objective = FString(TEXT("The plan needs a way out, not just a way in. Link each sewer landmark to its exit."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.2"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Rehearsal"));
		Beat.Objective = FString(TEXT("Run the sewer plan as a what-if. It ends when Dylan says it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.2a"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Rehearsal, Again"));
		Beat.Objective = FString(TEXT("Run it again, with the distraction in. Dylan and Charlie remember what you said on the roof."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.2b"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("Ava's Map"));
		Beat.Objective = FString(TEXT("Ava takes the pencil. The plan is hers to mark now."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.2c"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Plan's Weak Spot"));
		Beat.Objective = FString(TEXT("Ava studies the sewer map. There is a weak spot in the plan, and she knows it. Name it, or trust the plan?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.3"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Distraction"));
		Beat.Objective = FString(TEXT("Choose the distraction. A protest needs the F.A.R."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.3a"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("The Protesters' Names"));
		Beat.Objective = FString(TEXT("The march needs a list of names. Who carries it into the crowd?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11.3b"));
		Beat.ChapterId = FName(TEXT("11"));
		Beat.Name = FString(TEXT("Charlie's Route"));
		Beat.Objective = FString(TEXT("Charlie has a second way in: over the roofs, not through the sewers."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.1"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("The Elevated"));
		Beat.Objective = FString(TEXT("Ride the Elevated to the F.A.R. contact."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.2"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("The Track Dissolves"));
		Beat.Objective = FString(TEXT("The Death Squad erases the line under you. S2 -> S2a, live."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.3"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("Jump Cars"));
		Beat.Objective = FString(TEXT("Jump cars. Climb along the outside of the train."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.4"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("Leap to the Station"));
		Beat.Objective = FString(TEXT("Leap to the collapsing station as the L line is erased behind you."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.5"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("Climb Outside"));
		Beat.Objective = FString(TEXT("Climb along the outside of the car while the line collapses."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.6"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("Girder Walk"));
		Beat.Objective = FString(TEXT("The L-train girder. Balance, no handrail, under fire."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.7"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("Station Collapse"));
		Beat.Objective = FString(TEXT("The station erases behind you. Scripted destruction, chase camera."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J11B.7a"));
		Beat.ChapterId = FName(TEXT("11b"));
		Beat.Name = FString(TEXT("The Line Behind You"));
		Beat.Objective = FString(TEXT("Cross the line. The station is gone behind you."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.1"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("The Snowy Bridge"));
		Beat.Objective = FString(TEXT("Under the snowy bridge, with comms. The van is coming."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.1a"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("Dylan's Whisper"));
		Beat.Objective = FString(TEXT("Under the bridge, Dylan whispers about his parents. Ask him to tell you, or tell him to save it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.2"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("Bagged"));
		Beat.Objective = FString(TEXT("Bagged and zip-tied. Josh loses his comms."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.3"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("The DNA Test"));
		Beat.Objective = FString(TEXT("The F.A.R. warehouse. The DNA test \u2014 and the truth about Dylan's parents."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.3a"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("The Warehouse, After"));
		Beat.Objective = FString(TEXT("The test is done. The leader is watching you. What do you tell her?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.3b"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("The Leader's Question"));
		Beat.Objective = FString(TEXT("The leader tests your story. Swear on the plan, or swear on Ava's name."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.3c"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("The Warehouse Light"));
		Beat.Objective = FString(TEXT("The warehouse lamp is on, and the snow makes it visible for a mile. Leave it on, or kill it?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J12.3d"));
		Beat.ChapterId = FName(TEXT("12"));
		Beat.Name = FString(TEXT("The Harbour Clock"));
		Beat.Objective = FString(TEXT("The clockmaker sent his key. The harbour clock is the ferry's clock \u2014 wind it, or let it stop."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.1"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("Doors Blow"));
		Beat.Objective = FString(TEXT("The Death Squad blows the doors. Survive and escape."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.1a"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("The Last Stand"));
		Beat.Objective = FString(TEXT("A F.A.R. soldier holds the door so you can run. Cover him."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.1b"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("The Soldier's Name"));
		Beat.Objective = FString(TEXT("A wounded soldier, behind the crate. Dylan asks his name."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.2"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("Smoke Escape"));
		Beat.Objective = FString(TEXT("Follow the leader through the smoke to the hatch."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.2a"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("Smoke Talk"));
		Beat.Objective = FString(TEXT("In the smoke, Dylan walks beside you. What do you tell him?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.3"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("The Knife"));
		Beat.Objective = FString(TEXT("The F.A.R. leader holds a knife to your throat. Talk."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.3a"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("The Knife Lowers"));
		Beat.Objective = FString(TEXT("The leader asks why he should trust a kid who remembers a world that never was."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.3b"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("The Leader's Name"));
		Beat.Objective = FString(TEXT("The leader gives his name. He asks for yours."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13.3c"));
		Beat.ChapterId = FName(TEXT("13"));
		Beat.Name = FString(TEXT("The Guard's Coffee"));
		Beat.Objective = FString(TEXT("Charlie has a stolen thermos of the guards' coffee. Share it on the wall, or keep watch instead?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.1"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("Steal the Rig"));
		Beat.Objective = FString(TEXT("Steal the field portal rig back from the scavenger yard."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.1a"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("Ava's Hands"));
		Beat.Objective = FString(TEXT("Ava's hands shake on the rig. Steady them."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.1b"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("Charlie's Wires"));
		Beat.Objective = FString(TEXT("The rig hums, but the wires cross. Charlie and Ava disagree about whose way holds."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.2"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("Get It Working"));
		Beat.Objective = FString(TEXT("Ava and Charlie get the rig working. Player time travel unlocks."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.2a"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("The First Jump"));
		Beat.Objective = FString(TEXT("Before the first anchor jump: Ava and Charlie ask if you are sure. Promise to come back, or do not wait up."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.2b"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("The Voice in the Wire"));
		Beat.Objective = FString(TEXT("Ava asks what saving Bell's telephone was for \u2014 her mother's voice, or the war's."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.2c"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("The Light That Stayed"));
		Beat.Objective = FString(TEXT("Dylan asks if Edison's bulb matters when the Squad keeps the lights out anyway."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.2d"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("The First Flight"));
		Beat.Objective = FString(TEXT("Charlie asks whether saving the Wright brothers' Flyer means the Squad gets planes sooner."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13B.2e"));
		Beat.ChapterId = FName(TEXT("13b"));
		Beat.Name = FString(TEXT("The Ledger of the Dead"));
		Beat.Objective = FString(TEXT("Charlie brings word from Downtown: the undertaker keeps a ledger, and the Squad wants it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.1"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("Home"));
		Beat.Objective = FString(TEXT("Go home with the new portal rig."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.1a"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Porch Light"));
		Beat.Objective = FString(TEXT("The porch light is still on. Your house, for three more seconds."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.2"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Rewrite"));
		Beat.Objective = FString(TEXT("Watch your street, your house and your mother rewrite themselves. S3 -> S3a."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.2a"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Street, After"));
		Beat.Objective = FString(TEXT("Walk the street after the rewrite. Your mom is a stranger now. Keep walking."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.3"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("Rooftop Escape"));
		Beat.Objective = FString(TEXT("A Death Squad team homing in on the anomaly ambushes you. Escape over the rooftops."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.3a"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Solo Crossing"));
		Beat.Objective = FString(TEXT("Ava asks if you would have let Earhart fly alone across the Atlantic."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.3b"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Small Step"));
		Beat.Objective = FString(TEXT("Dylan asks what Armstrong's moon landing was, if one small step was all it took."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.3c"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Scrip"));
		Beat.Objective = FString(TEXT("FAR pays in scrip now. Take it, or refuse it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.3d"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Type"));
		Beat.Objective = FString(TEXT("The print-shop apprentice sets Squad posters by day and FAR's by night. Which type would you set?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J13C.3e"));
		Beat.ChapterId = FName(TEXT("13c"));
		Beat.Name = FString(TEXT("The Cold That Holds"));
		Beat.Objective = FString(TEXT("Charlie tells you about the icehouse keeper \u2014 ice is the only cold the Squad cannot ration."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.1"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("The March"));
		Beat.Objective = FString(TEXT("The protest builds. 2,000 to 5,000 people, unarmed."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.1a"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("The Crowd's Voice"));
		Beat.Objective = FString(TEXT("A marcher grabs your sleeve. She wants to know what comes next."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.2"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("Down the Manhole"));
		Beat.Objective = FString(TEXT("Through the sewers, guided by Charlie's friend."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.2a"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("The Guide's Story"));
		Beat.Objective = FString(TEXT("The sewer guide tells you why he stays under the city."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.3"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("Sewer Infiltration"));
		Beat.Objective = FString(TEXT("The sewer infiltration for real. Flooding, patrols, the guide."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.4"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("Peek"));
		Beat.Objective = FString(TEXT("Peek out of the manhole. First person. The campus is right there."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.4a"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("The Door"));
		Beat.Objective = FString(TEXT("Dylan asks if the door is really the way in. Go now, or wait for the patrol."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J14.4b"));
		Beat.ChapterId = FName(TEXT("14"));
		Beat.Name = FString(TEXT("The Manhole, Again"));
		Beat.Objective = FString(TEXT("The manhole again, the patrol turning. Go first, or send Charlie first?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.1"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("Tail the Guard"));
		Beat.Objective = FString(TEXT("Tail a guard. Block the door with Dylan's foot."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.2"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("The Keycard"));
		Beat.Objective = FString(TEXT("Guard room: grab the keycard. Ava guides you on comms."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.2a"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("Ava Counts"));
		Beat.Objective = FString(TEXT("Keycard in hand. Two halls ahead. Ava counts the guards on the cameras."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.3"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("Overwatch"));
		Beat.Objective = FString(TEXT("Overwatch stealth: Ava spots on camera, the boys move."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.3a"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("Ava's Last Call"));
		Beat.Objective = FString(TEXT("Ava, on comms: 'Josh. Listen. If this goes quiet \u2014'"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.4"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("Ava's Death"));
		Beat.Objective = FString(TEXT("Ava is found on comms. FIXED POINT \u2014 scripted. She cannot be saved."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J15.4a"));
		Beat.ChapterId = FName(TEXT("15"));
		Beat.Name = FString(TEXT("The Hall, After"));
		Beat.Objective = FString(TEXT("Walk the hall as the alarms rise. Ava's voice is gone. The fixed point stands."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.1"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("The Spider"));
		Beat.Objective = FString(TEXT("Hide from the mech spider. Its lasers sweep the rooms."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.1a"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("Above the Spider"));
		Beat.Objective = FString(TEXT("The spider sweeps the floor. Above it, the scaffold. Climb, and stay out of the beam."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.1b"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("Ava on Comms"));
		Beat.Objective = FString(TEXT("Above the spider, Charlie plays Ava's last call back."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.2"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("The Glass Elevator"));
		Beat.Objective = FString(TEXT("Ride the glass elevator under fire. Elevator music. Hit the deck."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.2a"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("The Elevator Song"));
		Beat.Objective = FString(TEXT("Between waves, Charlie hums the elevator music."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.3"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("Stairwell Breach"));
		Beat.Objective = FString(TEXT("Take the stairs. Flank the guards. Breach the lab."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.3a"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("The Stairwell"));
		Beat.Objective = FString(TEXT("On the stairs, Charlie is out of breath. The lab is one floor up."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J16.3b"));
		Beat.ChapterId = FName(TEXT("16"));
		Beat.Name = FString(TEXT("The Keycard on the Stair"));
		Beat.Objective = FString(TEXT("A guard's keycard lies on the stair. You leave it where it fell, and open the door your own way."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.1"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Confrontation"));
		Beat.Objective = FString(TEXT("Confront Rivers. Timeline Sight forces his memories."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.1a"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Rivers Remembers Isabella"));
		Beat.Objective = FString(TEXT("He remembers. Not the war, not the machine. Her."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.1b"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Rivers' Apology"));
		Beat.Objective = FString(TEXT("Rivers apologises. To you, to the crew, to the world he broke."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.2"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Rivers' Choice"));
		Beat.Objective = FString(TEXT("Rivers shoots himself. A cutscene beat \u2014 the player does not kill him."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.2a"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("The Lab, After"));
		Beat.Objective = FString(TEXT("After the shot: the lab, and what stays in it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.2b"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("The Date Is Wrong"));
		Beat.Objective = FString(TEXT("The portal is set, and the date is wrong. Tell Dylan, or say nothing and let him jump anyway?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.3"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Set the Portal"));
		Beat.Objective = FString(TEXT("Set the portal. The screen says 1992 Jan 1. (The script's dates do not reconcile \u2014 flagged, not fixed.)"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.3a"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Charlie Hesitates"));
		Beat.Objective = FString(TEXT("The portal is set. Charlie hesitates at the edge of it."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J17.4"));
		Beat.ChapterId = FName(TEXT("17"));
		Beat.Name = FString(TEXT("Push Them In"));
		Beat.Objective = FString(TEXT("Push Dylan in. Charlie hesitates. Jump."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.1"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("Dirty Miami"));
		Beat.Objective = FString(TEXT("A dirty 1989 Miami. Golden hour, pastels, litter."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.1a"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("The Outfits"));
		Beat.Objective = FString(TEXT("Three outfits on the rack \u2014 a pastel shirt, a leather jacket, a suit. Pick the one that does not stand out."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.2"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("Shoplifting"));
		Beat.Objective = FString(TEXT("Shoplift 80s clothes. Charlie distracts the cashier."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.2a"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("Dylan Tells It"));
		Beat.Objective = FString(TEXT("Miami, 1989. No war, no patrols. Dylan finally tells you about his parents."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.3"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("The Commander Arrives"));
		Beat.Objective = FString(TEXT("The Death Squad Commander follows you through a portal. Hide."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.3a"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("The Cashier's Answer"));
		Beat.Objective = FString(TEXT("After the Commander leaves, the cashier is alone with what she saw."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.3b"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("The Tip Jar"));
		Beat.Objective = FString(TEXT("The tip-jar cash you stole in the shop. Keep it, or put it back."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J18.3c"));
		Beat.ChapterId = FName(TEXT("18"));
		Beat.Name = FString(TEXT("The Lamp Was Lit"));
		Beat.Objective = FString(TEXT("Charlie tells you about the lighthouse keeper's daughter, and her log that proves the lamp was lit."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.1"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("Blend In"));
		Beat.Objective = FString(TEXT("Blend in at school. Ask students where Rivers is."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.1a"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("Ask Dylan"));
		Beat.Objective = FString(TEXT("Dylan knows this school. Who do you ask about Rivers first?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.2"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("The Argument"));
		Beat.Objective = FString(TEXT("Argue over what to do with young Rivers. Recorded only \u2014 Hunter has not decided the outcome."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.2a"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("Dylan's Doubt"));
		Beat.Objective = FString(TEXT("After the argument, Dylan doubts. Not the plan \u2014 the crew."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.3"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("The Storming"));
		Beat.Objective = FString(TEXT("The Death Squad storms the school. Hallway escape to the library."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.3a"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("Charlie's Last Joke"));
		Beat.Objective = FString(TEXT("The squad is in the hall. Charlie grins. 'If this is the end \u2014'"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("J19.4"));
		Beat.ChapterId = FName(TEXT("19"));
		Beat.Name = FString(TEXT("The Final Ripple"));
		Beat.Objective = FString(TEXT("Slow motion: bullets fly toward Josh. One gunshot. Black."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.1"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("Wake Up Home"));
		Beat.Objective = FString(TEXT("Wake up in your normal life. Hug your mom."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.1a"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("Mom's Cooking"));
		Beat.Objective = FString(TEXT("Mom cooks. The smell is the same as before the war."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.1b"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("Mom's Question"));
		Beat.Objective = FString(TEXT("Mom asks where you have been all these years. Tell her the truth, or say school."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.2"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("Ten Years Later"));
		Beat.Objective = FString(TEXT("Ten years later: the Joshua Industries gala. The same speech."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.3"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("Ava"));
		Beat.Objective = FString(TEXT("Your wife is revealed to be Ava. 'I could tell.'"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.4"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("The Bodega, Restored"));
		Beat.Objective = FString(TEXT("Walk to the bodega. The bell over the door still rings."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.5"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("The Library Remembers"));
		Beat.Objective = FString(TEXT("Walk to the library. What you saved is on the shelves now."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.6"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("The Wall Comes Down"));
		Beat.Objective = FString(TEXT("Walk to where the Rivers Industries wall stood."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.7"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("The Memorial"));
		Beat.Objective = FString(TEXT("Walk to the FAR memorial. Read the names."));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.8"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("The Known Face"));
		Beat.Objective = FString(TEXT("A stranger stops you on the street. Do they know your face?"));
		Beats.Add(Beat);
	}
	{
		FEchoCampaignBeatSpec Beat;
		Beat.BeatId = FName(TEXT("JE.9"));
		Beat.ChapterId = FName(TEXT("E"));
		Beat.Name = FString(TEXT("The Unveiling, Again"));
		Beat.Objective = FString(TEXT("Ten years later: the Joshua Industries gala. The same speech."));
		Beats.Add(Beat);
	}
	return Beats;
}
