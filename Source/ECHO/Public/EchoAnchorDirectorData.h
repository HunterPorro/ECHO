// Anchor-director data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_director_data.py
// The Python directors are the source of truth
// (time_travel.py MICRO_RIPPLES after deepen4.register(),
// anchors_beats.py / historic_beats.py BEAT_EFFECTS, and the
// anchor arrival beats). This file mirrors all 57 micro-ripples,
// 48 beat effects, and 54 arrival beats, so the C++ anchor
// director (code sprint 25) reads the same anchor state the
// offline validators check. Plain member assignment is used
// throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// One micro-ripple (time_travel.py MICRO_RIPPLES entry, after
// deepen4.register() merges its 8): a small act in an anchor
// that changes a FACT in the present, never the macro state.
// A plain struct, not a USTRUCT: the anchor director exposes
// the ripple's fields as its own properties and takes the spec
// by const reference.
struct FEchoMicroRippleSpec
{
	// Anchor id, e.g. "A2", "H36".
	FName AnchorId;

	// Act id, e.g. "warn_shopkeeper", "save_tesla".
	FName Act;

	// Save flag set when the act is done, e.g.
	// "warned_shopkeeper", "saved_tesla".
	FName Flag;

	// Present-state effect text, e.g. "The shopkeeper's store
	// is open in the present." Shown by the HUD when the ripple
	// lands.
	FString Effect;
};

// One beat effect (anchors_beats.py / historic_beats.py
// BEAT_EFFECTS entry that carries a micro_ripple or a
// fixed_point): which beat applies which ripple, or which
// fixed point it touches. Flag-only entries (A4B.4
// echo_chicago_photo, H2B.7 echo_medici_coin) are collectible
// flags, not ripples, and are NOT here — they stay with the
// chapter directors.
struct FEchoAnchorBeatEffect
{
	// Beat id, e.g. "A2B.6", "H1B.8", "A3B.7".
	FName BeatId;

	// The micro-ripple this beat applies, or NAME_None when
	// the beat applies no ripple (A3B.7).
	FName MicroRippleAnchor;

	// The act this beat applies, or NAME_None.
	FName MicroRippleAct;

	// The fixed point this beat touches, or NAME_None when
	// the beat touches none (every beat but A3B.7).
	FName FixedPoint;
};

// Static access to the generated anchor-director tables.
struct FEchoAnchorDirectorData
{
	// All 57 micro-ripples, in time_travel.py insertion order
	// (deepen4's 8 appended by register()).
	static const TArray<FEchoMicroRippleSpec>& GetMicroRipples();

	// One micro-ripple spec, or nullptr when the (anchor, act)
	// pair is unknown.
	static const FEchoMicroRippleSpec* FindMicroRipple(FName AnchorId, FName Act);

	// The ripples of one anchor, in table order.
	static TArray<FEchoMicroRippleSpec> GetRipplesForAnchor(FName AnchorId);

	// All 48 beat effects, sorted by beat id.
	static const TArray<FEchoAnchorBeatEffect>& GetBeatEffects();

	// One beat's effect, or nullptr when the beat applies no
	// ripple and touches no fixed point.
	static const FEchoAnchorBeatEffect* FindBeatEffect(FName BeatId);

	// Anchor id -> arrival beat id (54 entries: the anchor
	// chapter's first beat, on the anchor's map).
	static const TMap<FName, FName>& GetArrivalBeats();

	// One anchor's arrival beat id, or NAME_None when the
	// anchor is unknown (never for the 54 — every anchor has
	// one in the data).
	static FName FindArrivalBeat(FName AnchorId);

	// All 54 anchor ids, in time_travel.py ANCHORS order
	// (A1..A11, R1..R3, H1..H40) — the order the HUD anchor
	// list shows them in. A TMap's iteration order is not the
	// Python order, so the list lives here, not in
	// FEchoAnchorData.
	static const TArray<FName>& GetAnchorOrder();

private:
	// Builders for the tables above (plain member assignment).
	static TArray<FEchoMicroRippleSpec> BuildMicroRipples();
	static TArray<FEchoAnchorBeatEffect> BuildBeatEffects();
	static TMap<FName, FName> BuildArrivalBeats();
	static TArray<FName> BuildAnchorOrder();
};
