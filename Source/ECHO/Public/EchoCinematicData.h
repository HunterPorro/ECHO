// Cinematic data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_cinematic_data.py
// The Python directors are the source of truth (cinematics.py
// SEQUENCES + EXISTING + CINE_META — 29 sequences with 121 shots,
// 4 referenced sequences built by other modules). This file mirrors
// all 29 sequences, so the C++ cinematic director (code sprint 10)
// reads the same data the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// Frames per second of every cinematic (cinematics.py FPS). Shot
// durations are (EndFrame - StartFrame) / CinematicFPS seconds.
constexpr float EchoCinematicFPS = 24.0f;

// One shot inside a cinematic sequence (cinematics.py shot tuple).
// A plain struct, not a USTRUCT: the cinematic director reads the
// spec by const reference and exposes its own properties.
struct FEchoCinematicShot
{
	// Shot label, e.g. "wide", "casket", "black".
	FName Label;

	// Frame range inside the sequence (contiguous from 0, no gaps
	// or overlaps — the Python validator enforces this).
	int32 StartFrame = 0;
	int32 EndFrame = 0;

	// Camera start / end positions (map coordinates, cm).
	FVector CamStart = FVector::ZeroVector;
	FVector CamEnd = FVector::ZeroVector;

	// Look target start / end positions (map coordinates, cm).
	FVector TargetStart = FVector::ZeroVector;
	FVector TargetEnd = FVector::ZeroVector;

	// Focal length in mm (14-200) and f-stop (1.2-16).
	float FocalMm = 35.0f;
	float FStop = 2.8f;

	// Move type: static / dolly / crane / arc / handheld.
	FName Move;

	// Focus actor by tag (e.g. "Rivers", "Josh", "Ava"), or
	// NAME_None when the shot holds on a place, not a person.
	FName FocusActor;

	// Lighting cue, e.g. "Overcast 1.0", "PortalCore 2.0".
	FString LightingCue;
};

// One cinematic sequence (cinematics.py SEQUENCES entry).
struct FEchoCinematicSpec
{
	// Sequence id, e.g. "LS_Intro_Funeral".
	FName SequenceId;

	// Level the sequence plays on, e.g. "L_Intro_Funeral".
	FName MapName;

	// Chapter the sequence belongs to, e.g. "2", "13b", "19 + E".
	FString Chapter;

	// Beat the sequence is tied to, e.g. "R02", "J17.4".
	FName Beat;

	// Mockup the sequence points at, e.g. "01-rainy-funeral.png".
	FString Mockup;

	// Music cue (audio.MUSIC_CUES), e.g. "funeral", "ripple".
	FName MusicCue;

	// Narration subtitle beat (accessibility.NARRATION), e.g. "R02".
	// The director broadcasts this id; the HUD looks up the caption.
	FName SubtitleBeat;

	// Total frames of the sequence (last shot's end).
	int32 TotalFrames = 0;

	// The shot list, in frame order.
	TArray<FEchoCinematicShot> Shots;
};

// A sequence the Python references but does NOT rebuild here
// (cinematics.py EXISTING). It is built by another module as a
// LevelSequence asset; the C++ director refuses to play it and
// says so — playing a LevelSequence needs ULevelSequencePlayer
// wiring on the laptop.
struct FEchoExistingSequence
{
	// Sequence id, e.g. "LS_Prologue_Unveiling".
	FName SequenceId;

	// Level the sequence plays on.
	FName MapName;

	// Module that builds it, e.g. "sequence.py".
	FString BuiltBy;

	// Total frames.
	int32 Frames = 0;

	// What it is, e.g. "Gala reveal, 6 shots".
	FString Note;
};

// Static access to the generated cinematic tables.
struct FEchoCinematicData
{
	// All 29 sequences, keyed by sequence id.
	static const TMap<FName, FEchoCinematicSpec>& GetSequences();

	// One sequence spec, or nullptr when the id is unknown.
	static const FEchoCinematicSpec* FindSequence(FName SequenceId);

	// All 4 referenced sequences, keyed by sequence id.
	static const TMap<FName, FEchoExistingSequence>& GetExisting();

	// One referenced sequence, or nullptr when the id is unknown.
	static const FEchoExistingSequence* FindExisting(FName SequenceId);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoCinematicSpec> BuildSequences();
	static TMap<FName, FEchoExistingSequence> BuildExisting();
};
