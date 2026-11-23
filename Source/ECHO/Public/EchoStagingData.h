// Staging data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_staging_data.py
// The C++ data tables are the source of truth (every
// "L_..." level name in the anchor table, the chapter
// map, the historic / trials / hub / campaign / intro /
// epilogue tables and their return maps, the cinematic,
// encounter, set-piece, and collectible tables — 65 maps
// today). This file mirrors that union, so the C++
// staging check (UEchoStagingCheck) and the packaging
// config (Config/DefaultGame.ini MapsToCook,
// Kit/BuildStaged.bat) all read the same list the game
// itself references. Plain structs, not USTRUCTs: the
// staging check exposes its own report struct.
//
// Order is fixed: prologue / intro, trials, Josh hub
// maps, Miami, Rivers' office, the Lakemont hub, the
// Ripple demo map, anchor maps, historic maps;
// alphabetical inside each group.

#pragma once

#include "CoreMinimal.h"

// One staged map: its level name and the data tables
// that reference it (comma-separated source tags, e.g.
// "anchor,chapter" — see Docs/cpp-packaging-stages.md
// §2 for what each tag means).
struct FEchoStagedMap
{
	// Level asset name, e.g. L_Prologue_Gala.
	FName MapName;

	// Source tables that reference this map, e.g.
	// "anchor,chapter". Empty only when the map is
	// staged but unreferenced — which the validator
	// forbids, so this never happens in practice.
	FString Sources;
};

// Static access to the generated staged-map table.
struct FEchoStagingData
{
	// All staged maps, in staged order (prologue /
	// intro first, historic last).
	static const TArray<FEchoStagedMap>& GetStagedMaps();

	// Number of staged maps (65 today).
	static int32 GetStagedMapCount();

	// True when the map is in the staged list.
	static bool IsStagedMap(FName MapName);

	// The source tags for a staged map, or an empty
	// string when the map is not staged.
	static FString GetStagedMapSources(FName MapName);

private:
	// Builder for the table above (plain member
	// assignment).
	static TArray<FEchoStagedMap> BuildStagedMaps();
};
