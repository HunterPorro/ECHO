// Beat -> collectible award mapping for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_collectible_awards.py
// The Python directors are the source of truth
// (anchors_beats.py / historic_beats.py / rivers_beats.py
// BEAT_EFFECTS, checked against the journal FoundFlags from
// collectibles.py + hub_life.py + systems_deep.py). A beat
// awards a journal collectible exactly when its BEAT_EFFECTS
// "flag" IS that collectible's FoundFlag.
//
// The mapping is EMPTY today, and that is the honest result:
// no Python beat awards a journal collectible. The beat
// "collectible" triggers complete the beat and hide the pickup
// actor; the journal collectibles are awarded only through the
// six read functions (find_echo / read_ledger / read_journal /
// read_historic_note / read_anchor_note /
// ConversationSession.finish), which UEchoCollectibleAward
// mirrors directly. The three BEAT_EFFECTS flags that look
// like Echo awards are plain story flags, not journal awards:
//   A4B.4  "echo_chicago_photo"
//   H2B.7  "echo_medici_coin"
//   H5B.7  "echo_archimedes_mirror"
// None of them matches a journal FoundFlag (no collectible id
// "chicago_photo", "medici_coin" or "archimedes_mirror"
// exists, and find_echo would record "echo_<id>", not the
// bare flag). The generator pins them as known orphans and
// fails loudly if Python ever adds a journal entry for one,
// or adds a new collectible-looking beat flag — so a human
// decides whether the beat or the journal owns the award.
// The day Python adds a real beat -> journal link, the
// regeneration picks it up and the award fires with no C++
// edit; the game mode consults this table on every beat
// completion (AEchoGameMode::OnBeatCompleted, before the
// autosave, so a checkpoint autosave captures the award).

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectibleAwardData.generated.h"

// Static access to the generated beat -> collectible award
// mapping.
struct FEchoCollectibleAwardData
{
	// Beat id -> collectible id, for every beat that awards a
	// journal collectible. Empty today (see the file header):
	// no Python beat awards one.
	static const TMap<FName, FName>& GetBeatAwards();

	// The collectible a beat awards, or nullptr when the beat
	// awards none (every beat today).
	static const FName* FindAwardedCollectible(FName BeatId);

	// How many beats award a collectible (0 today).
	static int32 GetBeatAwardCount();

private:
	// Builder for the table above.
	static TMap<FName, FName> BuildBeatAwards();
};
