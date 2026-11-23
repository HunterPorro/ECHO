// Narration-caption data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_narration_data.py
// The Python directors are the source of truth
// (accessibility.py NARRATION). This file mirrors all 47
// captions, so the C++ TTS engine (code sprint 48) can enqueue
// a narration caption for a beat and the HUD can resolve a
// subtitle beat to its caption text. Plain member assignment is
// used throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.
//
// A caption is a bracketed stage direction, e.g. "[Rain on the
// roof. Black umbrellas. The chapel, in fog.]" — the caption
// text itself, brackets included. The TTS engine strips the
// brackets before speaking (accessibility.py tts_queue calls
// n.strip("[]")); the HUD shows the caption as written.

#pragma once

#include "CoreMinimal.h"

// One narration caption (accessibility.py NARRATION entry):
// the caption for a beat with no dialogue.
struct FEchoNarrationCaption
{
	// Beat id, e.g. "I03" / "J08.4" / "H21B.1".
	FName BeatId;

	// Caption text, brackets included, e.g. "[Isabella hides.
	// The robbers find her. She cannot be saved — not yet.]".
	FString Caption;
};

// Static access to the generated narration table.
struct FEchoNarrationData
{
	// All 47 narration captions, in accessibility.py NARRATION
	// order.
	static const TArray<FEchoNarrationCaption>& GetCaptions();

	// One caption's text, or nullptr when the beat has no
	// narration caption.
	static const FString* FindCaption(FName BeatId);

	// True when the beat has a narration caption.
	static bool HasCaption(FName BeatId);

private:
	// Builder for the table above (plain member assignment).
	static TArray<FEchoNarrationCaption> BuildCaptions();
};
