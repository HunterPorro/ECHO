// MRQ preset data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_mrq_data.py
// The Python directors are the source of truth
// (cinematics.py MRQ_PRESET_SPECS — one per sequence in
// SEQUENCES: preset "MRQ_<name>_1080p_Draft", 1920x1080,
// 24 fps, EXR, burn-in on, copied from MRQ_Gala_1080p_Draft
// and pointed at /Game/ECHO/Cinematics/<name>). This file
// mirrors all 29 preset specs, so the C++ cinematic director
// (code sprint 16) applies the same preset the offline
// validators check. Plain member assignment is used
// throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.
//
// An MRQ preset is an EDITOR asset (UMoviePipelineMasterConfig):
// the C++ side holds the spec and hands it to the render
// pipeline — it does not create the asset. The preset asset
// itself (one per sequence, copied from MRQ_Gala_1080p_Draft)
// is still a laptop step; see
// Docs/cpp-mrq-montage-niagara.md.

#pragma once

#include "CoreMinimal.h"
#include "EchoMRQData.generated.h"

// One sequence's Movie Render Queue preset spec, mirrored from
// cinematics.py MRQ_PRESET_SPECS. The preset asset is named
// MRQ_<SequenceId>_1080p_Draft and lives at
// /Game/ECHO/Cinematics/MRQ_<SequenceId>_1080p_Draft (copied
// from MRQ_Gala_1080p_Draft, pointed at
// /Game/ECHO/Cinematics/<SequenceId>).
USTRUCT(BlueprintType)
struct FEchoMRQPreset
{
	GENERATED_BODY()

	// The sequence this preset renders, e.g. LS_Intro_Funeral.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FName SequenceId = NAME_None;

	// The preset asset name, e.g. MRQ_LS_Intro_Funeral_1080p_Draft.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FName PresetName = NAME_None;

	// Render resolution (1920 x 1080 for every sequence).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	int32 ResolutionX = 1920;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	int32 ResolutionY = 1080;

	// Frames per second (24 — EchoCinematicFPS).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	int32 FrameRate = 24;

	// Output format ("EXR" for every sequence).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FString OutputFormat = TEXT("EXR");

	// Burn-in on (true for every sequence).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	bool bBurnIn = true;

	// The preset this one is copied from (MRQ_Gala_1080p_Draft).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FName SourcePreset = NAME_None;

	// The sequence asset path the preset points at, e.g.
	// /Game/ECHO/Cinematics/LS_Intro_Funeral.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FString SequencePath;
};

// The generated MRQ preset table: one preset spec per sequence
// in the directors, in sequence order.
USTRUCT(BlueprintType)
struct FEchoMRQData
{
	GENERATED_BODY()

	// All 29 preset specs.
	static const TArray<FEchoMRQPreset>& GetAllPresets();

	// One sequence's preset spec, or nullptr for an unknown
	// sequence (the 4 referenced sequences have no preset —
	// they are LevelSequence assets, not director-played).
	static const FEchoMRQPreset* FindPresetForSequence(FName SequenceId);

	// One preset by asset name, or nullptr.
	static const FEchoMRQPreset* FindPreset(FName PresetName);
};
