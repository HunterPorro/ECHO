// Encounter data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_encounter_data.py
// The Python directors are the source of truth (combat.py
// COVER_POINTS, the eight ENCOUNTERS tables, combat_fairness.py
// FAIRNESS). This file mirrors all 72 encounters, their fairness
// entries, and all 72 cover points, so the C++ encounter director
// (code sprint 2) reads the same data the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"
#include "EchoCombatTypes.h"

// Static access to the generated encounter + cover tables.
struct FEchoEncounterData
{
	// All 72 encounter specs, keyed by encounter id.
	static const TMap<FName, FEchoEncounterSpec>& GetEncounterSpecs();

	// One encounter spec, or nullptr when the id is unknown.
	static const FEchoEncounterSpec* FindEncounterSpec(FName EncounterId);

	// All 72 cover points, grouped by map name.
	static const TMap<FName, TArray<FEchoCoverPoint>>& GetCoverPoints();

	// Cover points for one map, or nullptr when the map is unknown.
	static const TArray<FEchoCoverPoint>* FindCoverPoints(FName MapName);

private:
	// Builders for the two tables above (plain member assignment).
	static TMap<FName, FEchoEncounterSpec> BuildEncounterSpecs();
	static TMap<FName, TArray<FEchoCoverPoint>> BuildCoverPoints();
};
