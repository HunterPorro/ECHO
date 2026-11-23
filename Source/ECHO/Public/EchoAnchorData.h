// Anchor data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_data.py
// The Python directors are the source of truth (time_travel.py
// ANCHORS + FIXED_POINTS — 54 anchors, 6 fixed points). This file
// mirrors all 54 anchors, so the C++ time-travel manager (code
// sprint 9) reads the same anchors the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// One anchor era (time_travel.py ANCHORS entry). A plain struct,
// not a USTRUCT: the time-travel manager exposes the anchor's
// fields as its own properties and takes the spec by const
// reference.
struct FEchoAnchorSpec
{
	// Anchor id, e.g. "A2", "R1", "H36".
	FName AnchorId;

	// Display name, e.g. "2010, the bodega robbery day".
	FString Name;

	// Display date, e.g. "Jan 22, 2010" ("year unstated" for A3).
	FString Date;

	// Level the anchor plays on, e.g. "L_Anchor_Bodega2010".
	FName MapName;

	// Chapter the anchor belongs to, e.g. "6", "13b+", "18", "T4+".
	// A trailing "+" means "this chapter and after" (the Python
	// chapter field); the manager strips it before looking the
	// chapter up in the chapter map.
	FName Chapter;

	// Chapter that opens the anchor, e.g. "13b" (most anchors),
	// "6" (A1), "17" (A5, 1989 Miami — which in practice also
	// needs the J17.4 beat, see the manager).
	FName UnlockedBy;
};

// Static access to the generated anchor + fixed-point tables.
struct FEchoAnchorData
{
	// All 54 anchors, keyed by anchor id.
	static const TMap<FName, FEchoAnchorSpec>& GetAnchors();

	// One anchor spec, or nullptr when the id is unknown.
	static const FEchoAnchorSpec* FindAnchor(FName AnchorId);

	// All 6 fixed points (time_travel.py FIXED_POINTS).
	static const TArray<FName>& GetFixedPoints();

	// True when the name is one of the 6 fixed points.
	static bool IsFixedPoint(FName Point);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoAnchorSpec> BuildAnchors();
	static TArray<FName> BuildFixedPoints();
};
