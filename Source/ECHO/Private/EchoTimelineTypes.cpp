// Shared timeline data for ECHO — the C++ mirror of the Python
// directors (timeline.py + game_state.py). Every table below is copied
// from those modules, not invented here. If a table disagrees with the
// Python, the Python wins and this file is wrong.

#include "EchoTimelineTypes.h"

const TArray<ETimelineState>& FEchoTimelineData::GetStateOrder()
{
	static const TArray<ETimelineState> Order = {
		ETimelineState::S0, ETimelineState::S1, ETimelineState::S1a,
		ETimelineState::S1b, ETimelineState::S2, ETimelineState::S2a,
		ETimelineState::S3, ETimelineState::S3a, ETimelineState::S4,
		ETimelineState::S5
	};
	return Order;
}

const TArray<FName>& FEchoTimelineData::GetChapterOrder()
{
	static const TArray<FName> Chapters = {
		TEXT("P"), TEXT("1"), TEXT("2"), TEXT("3"), TEXT("4"), TEXT("5"),
		TEXT("6"), TEXT("6b"), TEXT("6c"), TEXT("7"), TEXT("8"), TEXT("9"),
		TEXT("9b"), TEXT("10"), TEXT("11"), TEXT("T4"), TEXT("11b"),
		TEXT("T5"), TEXT("12"), TEXT("13"), TEXT("13b"), TEXT("T6"),
		TEXT("13c"), TEXT("14"), TEXT("T7"), TEXT("15"), TEXT("16"),
		TEXT("17"), TEXT("18"), TEXT("19"), TEXT("E")
	};
	return Chapters;
}

const TMap<FName, FEchoChapterEntry>& FEchoTimelineData::GetChapterMap()
{
	// game_state.py CHAPTER_MAP, copied verbatim. Entry states are the
	// NO-DETOUR states; a save that reached a chapter via a Trials
	// detour arrives in a different state (game_state.py
	// DETOUR_ARRIVALS), and the save's own timeline_sid is the arbiter
	// at load — this map is only the default.
	static const TMap<FName, FEchoChapterEntry> ChapterMap = {
		{ TEXT("P"),   { TEXT("L_Prologue_Gala"),        ETimelineState::S0 } },
		{ TEXT("1"),   { TEXT("L_Intro_RiversHome"),     ETimelineState::S0 } },
		{ TEXT("2"),   { TEXT("L_Intro_Funeral"),        ETimelineState::S0 } },
		{ TEXT("3"),   { TEXT("L_Intro_KillersHouse"),   ETimelineState::S0 } },
		{ TEXT("4"),   { TEXT("L_Intro_RiversHome"),     ETimelineState::S0 } },
		{ TEXT("5"),   { TEXT("L_Intro_Lab"),            ETimelineState::S0 } },
		{ TEXT("6"),   { TEXT("L_Trial1_Riverside2008"), ETimelineState::S0 } },
		{ TEXT("6b"),  { TEXT("L_Trial2_Riverside1978"), ETimelineState::S1 } },
		{ TEXT("6c"),  { TEXT("L_Trial3_Midtown1990s"),  ETimelineState::S1a } },
		{ TEXT("7"),   { TEXT("L_Josh_Riverside"),       ETimelineState::S1 } },
		{ TEXT("8"),   { TEXT("L_Josh_Riverside"),       ETimelineState::S2 } },
		{ TEXT("9"),   { TEXT("L_Josh_Riverside"),       ETimelineState::S2 } },
		{ TEXT("9b"),  { TEXT("L_Josh_Riverside"),       ETimelineState::S2 } },
		{ TEXT("10"),  { TEXT("L_Josh_Riverside"),       ETimelineState::S2 } },
		{ TEXT("11"),  { TEXT("L_Josh_Sewers"),          ETimelineState::S2 } },
		{ TEXT("T4"),  { TEXT("L_Trial4_Elevated1960s"), ETimelineState::S2 } },
		{ TEXT("11b"), { TEXT("L_Josh_Riverside"),       ETimelineState::S2 } },
		{ TEXT("T5"),  { TEXT("L_Trial5_Courthouse1980s"), ETimelineState::S2a } },
		{ TEXT("12"),  { TEXT("L_Josh_FAR"),             ETimelineState::S3 } },
		{ TEXT("13"),  { TEXT("L_Josh_FAR"),             ETimelineState::S3 } },
		{ TEXT("13b"), { TEXT("L_Josh_FAR"),             ETimelineState::S3 } },
		{ TEXT("T6"),  { TEXT("L_Trial6_Family1990s"),   ETimelineState::S3 } },
		{ TEXT("13c"), { TEXT("L_Josh_Riverside"),       ETimelineState::S3 } },
		{ TEXT("14"),  { TEXT("L_Josh_Sewers"),          ETimelineState::S3a } },
		{ TEXT("T7"),  { TEXT("L_Trial7_CityHall"),      ETimelineState::S3a } },
		{ TEXT("15"),  { TEXT("L_Josh_Campus"),          ETimelineState::S3a } },
		{ TEXT("16"),  { TEXT("L_Josh_Campus"),          ETimelineState::S4 } },
		{ TEXT("17"),  { TEXT("L_Josh_Campus"),          ETimelineState::S4 } },
		{ TEXT("18"),  { TEXT("L_Miami1989"),            ETimelineState::S5 } },
		{ TEXT("19"),  { TEXT("L_Miami1989"),            ETimelineState::S5 } },
		{ TEXT("E"),   { TEXT("L_Prologue_Gala"),        ETimelineState::S5 } }
	};
	return ChapterMap;
}

const TArray<FName>& FEchoTimelineData::GetErasedQuestsForState(ETimelineState State)
{
	// timeline.py STATES[state].erased_quests, copied verbatim.
	static const TArray<FName> None;
	static const TArray<FName> S1bErased = { TEXT("Q_FAR_POSTERS") };
	static const TArray<FName> S2Erased = { TEXT("Q_FAR_POSTERS") };
	static const TArray<FName> S2aErased = { TEXT("Q_FAR_POSTERS"), TEXT("Q_LAB_COURIER") };
	static const TArray<FName> S3Erased = { TEXT("Q_FAR_POSTERS"), TEXT("Q_LAB_COURIER"), TEXT("Q_LAB_MEDIC") };
	static const TArray<FName> S4Erased = { TEXT("Q_FAR_POSTERS"), TEXT("Q_LAB_COURIER"), TEXT("Q_LAB_MEDIC"), TEXT("Q_LAB_POWER") };

	switch (State)
	{
	case ETimelineState::S1b: return S1bErased;
	case ETimelineState::S2:  return S2Erased;
	case ETimelineState::S2a: return S2aErased;
	case ETimelineState::S3:  return S3Erased;
	case ETimelineState::S4:  return S4Erased;
	default:                  return None;
	}
}

FName FEchoTimelineData::GetRequiredChapterForState(ETimelineState State)
{
	// Derived from timeline.py STATES[].requires and the chapter map:
	// the first chapter whose entry state is this state. S5 is the
	// exception: the shift happens during ch. 17 (J17.4 portal jump),
	// so the gate is ch. 17, not the ch. 18 landing.
	switch (State)
	{
	case ETimelineState::S0:  return NAME_None;
	case ETimelineState::S1:  return TEXT("6b");
	case ETimelineState::S1a: return TEXT("6c");
	case ETimelineState::S1b: return TEXT("7");
	case ETimelineState::S2:  return TEXT("8");
	case ETimelineState::S2a: return TEXT("T5");
	case ETimelineState::S3:  return TEXT("12");
	case ETimelineState::S3a: return TEXT("14");
	case ETimelineState::S4:  return TEXT("16");
	case ETimelineState::S5:  return TEXT("17");
	default:                  return NAME_None;
	}
}

const TArray<FName>& FEchoTimelineData::GetBeatRequirementsForState(ETimelineState State)
{
	// timeline.py STATES[].requires + the directors' handoff beats
	// (game_state.py TRIAL*_TO_* / DETOUR_ARRIVALS), copied
	// verbatim. S2 needs the ch. 7 ripple beat J07.5 on top of
	// Trial 3 (josh_beats.py TRG_J07_Ripple); S3a's FAR-trust half
	// is not a beat — see StateRequiresFarTrust.
	static const TArray<FName> None;
	static const TArray<FName> S1Beats = { TEXT("B12") };
	static const TArray<FName> S1aBeats = { TEXT("T2B.12") };
	static const TArray<FName> S1bBeats = { TEXT("T3B.12") };
	static const TArray<FName> S2Beats = { TEXT("T3B.12"), TEXT("J07.5") };
	static const TArray<FName> S2aBeats = { TEXT("T4B.7") };
	static const TArray<FName> S3Beats = { TEXT("T5B.7") };
	static const TArray<FName> S3aBeats = { TEXT("T6B.7") };
	static const TArray<FName> S4Beats = { TEXT("T7B.7") };
	static const TArray<FName> S5Beats = { TEXT("J17.4") };

	switch (State)
	{
	case ETimelineState::S1:  return S1Beats;
	case ETimelineState::S1a: return S1aBeats;
	case ETimelineState::S1b: return S1bBeats;
	case ETimelineState::S2:  return S2Beats;
	case ETimelineState::S2a: return S2aBeats;
	case ETimelineState::S3:  return S3Beats;
	case ETimelineState::S3a: return S3aBeats;
	case ETimelineState::S4:  return S4Beats;
	case ETimelineState::S5:  return S5Beats;
	default:                  return None;
	}
}

bool FEchoTimelineData::StateRequiresFarTrust(ETimelineState State)
{
	// timeline.py S3a requires "Trial 6 complete + FAR trust >= 3".
	// Every other state's requires is beats only.
	return State == ETimelineState::S3a;
}

int32 FEchoTimelineData::GetFarTrustThreshold()
{
	// quests.py FAR_TRUST_FOR_S3A.
	return 3;
}

int32 FEchoTimelineData::GetStateIndex(ETimelineState State)
{
	return GetStateOrder().IndexOfByKey(State);
}

int32 FEchoTimelineData::GetChapterIndex(FName Chapter)
{
	return GetChapterOrder().IndexOfByKey(Chapter);
}

bool FEchoTimelineData::HasReachedChapter(FName CurrentChapter, FName TargetChapter)
{
	const int32 Current = GetChapterIndex(CurrentChapter);
	const int32 Target = GetChapterIndex(TargetChapter);
	if (Current < 0 || Target < 0)
	{
		return false;
	}
	return Current >= Target;
}

FString FEchoTimelineData::StateToString(ETimelineState State)
{
	switch (State)
	{
	case ETimelineState::S0:  return TEXT("S0");
	case ETimelineState::S1:  return TEXT("S1");
	case ETimelineState::S1a: return TEXT("S1a");
	case ETimelineState::S1b: return TEXT("S1b");
	case ETimelineState::S2:  return TEXT("S2");
	case ETimelineState::S2a: return TEXT("S2a");
	case ETimelineState::S3:  return TEXT("S3");
	case ETimelineState::S3a: return TEXT("S3a");
	case ETimelineState::S4:  return TEXT("S4");
	case ETimelineState::S5:  return TEXT("S5");
	default:                  return TEXT("Invalid");
	}
}

ETimelineState FEchoTimelineData::StateFromString(const FString& StateName)
{
	if (StateName == TEXT("S0"))  return ETimelineState::S0;
	if (StateName == TEXT("S1"))  return ETimelineState::S1;
	if (StateName == TEXT("S1a")) return ETimelineState::S1a;
	if (StateName == TEXT("S1b")) return ETimelineState::S1b;
	if (StateName == TEXT("S2"))  return ETimelineState::S2;
	if (StateName == TEXT("S2a")) return ETimelineState::S2a;
	if (StateName == TEXT("S3"))  return ETimelineState::S3;
	if (StateName == TEXT("S3a")) return ETimelineState::S3a;
	if (StateName == TEXT("S4"))  return ETimelineState::S4;
	if (StateName == TEXT("S5"))  return ETimelineState::S5;
	return ETimelineState::Invalid;
}
