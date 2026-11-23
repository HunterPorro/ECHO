// Flicker data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_flicker_data.py
// The Python directors are the source of truth
// (anchors_beats.py + historic_beats.py TRIGGERS / CHECKLIST —
// the "Three Flickers" checklist beats: A2B.3, A3B.6b, and every
// historic quest's H<n>B.3). This file mirrors all 125 flicker
// points (5 anchor + 120 historic), so the C++ Timeline Sight
// effect (code sprint 15) highlights the same points the
// offline validators check. Plain member assignment is used
// throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.
//
// A flicker is a point in its anchor map's frame — the same
// frame the patrol routes use, so a level built to the Python
// frame puts it where the directors say it is.

#pragma once

#include "CoreMinimal.h"
#include "EchoFlickerData.generated.h"

// One Timeline Sight flicker: a moment leaking backwards,
// found as a checklist objective (anchors_beats.py /
// historic_beats.py TRIGGERS, kind "objective"). The sight
// effect highlights the flickers of the anchor the player is
// in, in range, up to its highlight budget — the HUD draws
// them from GetVisibleSightPoints, since a point has no actor
// to stencil.
USTRUCT(BlueprintType)
struct FEchoFlickerPoint
{
	GENERATED_BODY()

	// The trigger id, e.g. TRG_A2_Flicker1 / TRG_H1_Flicker1.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName TriggerId = NAME_None;

	// The anchor this flicker belongs to: A2, A3, H1..H40
	// (the beat id's prefix — A2B.3 -> A2, H12B.3 -> H12).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName AnchorId = NAME_None;

	// The checklist beat that owns it, e.g. A2B.3 / H1B.3.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName BeatId = NAME_None;

	// Location in the anchor map's frame (x, y, z) — the same
	// frame the patrol routes use.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FVector Location = FVector::ZeroVector;

	// The checklist label, e.g. "The door, later tonight".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FString Label;
};

// The generated flicker table: every flicker point in the
// directors, in (anchor, trigger) order.
USTRUCT(BlueprintType)
struct FEchoFlickerData
{
	GENERATED_BODY()

	// All 125 flicker points (5 anchor + 120 historic).
	static const TArray<FEchoFlickerPoint>& GetAllFlickers();

	// The flickers of one anchor, in trigger order — or an
	// empty array for an unknown anchor (NAME_None included:
	// the present has no flickers).
	static TArray<FEchoFlickerPoint> FindFlickersForAnchor(FName AnchorId);

	// One flicker by trigger id, or nullptr.
	static const FEchoFlickerPoint* FindFlicker(FName TriggerId);
};
