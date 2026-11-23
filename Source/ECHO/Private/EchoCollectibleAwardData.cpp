// Beat -> collectible award mapping for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_collectible_awards.py
// Mirrors the Python directors: 0 beat(s) award a journal collectible.

#include "EchoCollectibleAwardData.h"

const TMap<FName, FName>& FEchoCollectibleAwardData::GetBeatAwards()
{
	static TMap<FName, FName> BeatAwards = BuildBeatAwards();
	return BeatAwards;
}

const FName* FEchoCollectibleAwardData::FindAwardedCollectible(FName BeatId)
{
	return GetBeatAwards().Find(BeatId);
}

int32 FEchoCollectibleAwardData::GetBeatAwardCount()
{
	return GetBeatAwards().Num();
}

TMap<FName, FName> FEchoCollectibleAwardData::BuildBeatAwards()
{
	TMap<FName, FName> BeatAwards;
	return BeatAwards;
}
