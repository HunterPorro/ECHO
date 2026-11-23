// Set-piece data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_cinematic_data.py
// The Python directors are the source of truth (setpieces.py
// PIECES + CAMERA_RAILS + the convoy chase — 16 pieces with 97
// events, 16 camera rails). This file mirrors all 16 pieces, so
// the C++ set-piece director (code sprint 10) reads the same data
// the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// One staged event inside a set piece (setpieces.py event tuple:
// (t_seconds, label, kind, detail)). Kind is one of destruction /
// camera / slowmo / shake / light / sound / dialogue.
struct FEchoSetPieceEvent
{
	// Seconds since the piece started (events are in time order).
	float TimeSeconds = 0.0f;

	// Event label, e.g. "the platform shreds".
	FString Label;

	// Event kind, e.g. "destruction", "camera", "slowmo".
	FName Kind;

	// Detail: a rail id (camera), a sound / dialogue line, a
	// destruction description, or a light label. Slowmo and shake
	// also carry their numbers in the fields below; the detail
	// string holds the Python repr for traceability.
	FString Detail;

	// Slowmo factor (0.05-0.9) and duration in seconds; only
	// meaningful when Kind is "slowmo".
	float SlowmoFactor = 1.0f;
	float SlowmoSeconds = 0.0f;

	// Light multiplier; only meaningful when Kind is "light".
	float LightMultiplier = 1.0f;

	// Shake strength (0-1); only meaningful when Kind is "shake".
	float ShakeStrength = 0.0f;
};

// One set piece (setpieces.py PIECES entry).
struct FEchoSetPieceSpec
{
	// Piece id, e.g. "severed_line", "convoy_ram".
	FName PieceId;

	// Level the piece plays on, e.g. "L_Josh_Riverside".
	FName MapName;

	// Beat the piece is tied to, e.g. "J11B.7".
	FName Beat;

	// Fail condition, e.g. "spotted by the patrol" — empty for the
	// four original pieces, which predate the fail field.
	FString FailCondition;

	// Checkpoint reset text, e.g. "reset to the J12.1 checkpoint,
	// back under the bridge" — empty for the four original pieces.
	// A fail never kills the player: the piece resets to this
	// checkpoint and can be run again.
	FString FailReset;

	// The staged events, in time order.
	TArray<FEchoSetPieceEvent> Events;
};

// One chase-camera rail (setpieces.py CAMERA_RAILS entry).
struct FEchoCameraRail
{
	// Rail id, e.g. "convoy_chase_cam".
	FName RailId;

	// Level the rail sits on.
	FName MapName;

	// Waypoints along the rail (map coordinates, cm).
	TArray<FVector> Waypoints;
};

// Static access to the generated set-piece tables, plus the
// convoy chase constants (setpieces.py CONVOY_*).
struct FEchoSetPieceData
{
	// All 16 pieces, keyed by piece id.
	static const TMap<FName, FEchoSetPieceSpec>& GetPieces();

	// One piece spec, or nullptr when the id is unknown.
	static const FEchoSetPieceSpec* FindPiece(FName PieceId);

	// The piece tied to a beat, or nullptr when no piece is
	// staged for that beat (mirrors piece_for_beat).
	static const FEchoSetPieceSpec* FindPieceForBeat(FName BeatId);

	// All 16 camera rails, keyed by rail id.
	static const TMap<FName, FEchoCameraRail>& GetRails();

	// One camera rail, or nullptr when the id is unknown.
	static const FEchoCameraRail* FindRail(FName RailId);

	// The Code Red Convoy chase route (setpieces.py CONVOY_ROUTE):
	// the ambulance runs west to east, x 0 (the wheel) to x 1500
	// (the gates), on the convoy road (y -1000).
	static const TArray<FVector>& GetConvoyRoute();

	// The convoy phases in order: approach / ram / pit / heli /
	// defib / gates.
	static const TArray<FName>& GetConvoyPhases();

	// Convoy chase constants (setpieces.py): start speed 1500 cm/s
	// (~54 km/h), never below 600 cm/s, 5 defib beats to clear
	// Rivers' vision from 0.2 to 1.0.
	static constexpr float ConvoySpeedStart = 1500.0f;
	static constexpr float ConvoySpeedMin = 600.0f;
	static constexpr int32 ConvoyDefibBeats = 5;

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoSetPieceSpec> BuildPieces();
	static TMap<FName, FEchoCameraRail> BuildRails();
	static TArray<FVector> BuildConvoyRoute();
	static TArray<FName> BuildConvoyPhases();
};
