// Quest data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_quest_data.py
// The Python directors are the source of truth (quests.py QUESTS
// — 57 hub quests plus the 40 historic quests appended from
// historic_beats.HISTORIC_QUESTS — quest_beats.py BEATS for the
// hub beat chains, historic_beats.py BEATS for the historic beat
// chains, and hub_economy.py PAYOUTS for the scrip paid on
// completion — 97 quests, 634 quest beats). This file mirrors
// every quest, so the C++ quest director (code sprint 24) reads
// the same chains the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// A quest's stages ARE its beats, in order: the Python directors
// have no separate stage list (quest_beats.next_beat returns the
// first beat not in completed_beats; historic_beats.next_beat
// does the same per chapter). The director derives the current
// stage from the save's CompletedBeats, so no new save field is
// needed to remember where a quest stands — a reload resumes at
// the first uncompleted beat of the chain.

#pragma once

#include "CoreMinimal.h"
#include "EchoQuestData.generated.h"

// One stage of a quest chain (quest_beats.py / historic_beats.py
// BEATS entry). A USTRUCT, so the HUD quest tracker can read the
// current stage's objective straight off the director.
USTRUCT(BlueprintType)
struct FEchoQuestStageBeat
{
	GENERATED_BODY()

	// Stage beat id, e.g. "Q_LAB_COURIER.B3" or "H1B.8" — the
	// last beat of a chain is the quest's completion beat.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName BeatId;

	// The objective text, as printed on screen ("Photograph the
	// lab door."). The HUD quest tracker shows this for the
	// current stage.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Objective;

	// The beat kind the Python directors run for this stage
	// ("walk", "hold (2 s): ...", "dialogue: ...", "sight", ...).
	// Level code reads it to decide what completes the stage;
	// the director itself only checks the beat id.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Mechanic;
};

// One quest (quests.py QUESTS entry + its beat chain).
USTRUCT(BlueprintType)
struct FEchoQuestSpec
{
	GENERATED_BODY()

	// Quest id, e.g. "Q_LAB_COURIER" or "Q_HIST_CHINA".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName QuestId;

	// Chain: "Side Labs", "FAR", "World", or "Historic"
	// (quests.py QUESTS). Only "FAR" and "Side Labs" count
	// toward FAR trust (quests.py far_trust — the save's
	// GetFarTrust already computes it from QuestsDone).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName Chain;

	// Display name, e.g. "The Courier".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Name;

	// Who gives the quest, e.g. "FAR contact, Riverside".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Giver;

	// The quest summary, as printed when it is accepted.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Summary;

	// Timeline states the quest is available in
	// (quests.py available_in). When the world moves to a state
	// not in this list, the quest is EXPIRED by the design rule
	// (quests.py header) — but the LIVE path
	// (game_state.advance_timeline via timeline.py STATES[].erased_quests)
	// only erases the four quests those lists name, so the
	// director expires from the timeline lists (see
	// HandleTimelineStateChanged), not from this list. This list
	// is still load-bearing: it is the accept gate
	// (quest_runtime._activate refuses a quest whose state is
	// not in it) and the available-quests list.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	TArray<FName> AvailableIn;

	// The quest's objectives (quests.py objectives) — the short
	// list the journal shows, one line per objective. The
	// per-stage objective text lives on StageBeats instead.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	TArray<FString> Objectives;

	// The reward line, as printed on completion ("FAR trust +1,
	// lab location unlocked (Q_LAB_MEDIC)").
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Reward;

	// The expiry note ("Erased when the world hits S2a — ...",
	// or "Never erased ..."). Informational only — the expiry
	// itself is computed from AvailableIn, never from this text.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString ExpiresNote;

	// Scrip paid on completion (hub_economy.py PAYOUTS — only
	// the six hub-deepening-6 quests pay; every other quest
	// pays 0, story only). Total across all quests: 200.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	int32 ScripPayout = 0;

	// Historic chapter ("H1".."H40") for a Historic-chain
	// quest, or NAME_None for a hub quest. The historic quest
	// -> chapter map lives in exactly one place in Python —
	// echo_validate.py _quests — and is copied into the
	// generator (Kit/tools/gen_quest_data.py); this field is
	// how the director tells the two kinds apart at runtime.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName HistoricChapter;

	// The stage chain, in order (quest_beats.py BEATS for a hub
	// quest, historic_beats.py BEATS for a historic quest).
	// The last beat is the completion beat: when it is marked
	// complete, the quest is done.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	TArray<FEchoQuestStageBeat> StageBeats;

	// True for a Historic-chain quest (HistoricChapter set).
	// A historic quest never lands in QuestsDone on the save —
	// historic_runtime._advance_chapter records the flag
	// "historic_<chapter>_complete" instead — so the director
	// must ask this before deciding how to record a completion.
	bool IsHistoric() const { return !HistoricChapter.IsNone(); }

	// The completion flag a historic quest records on the save
	// (historic_runtime._advance_chapter): "historic_h1_complete"
	// for chapter H1, lower-cased. NAME_None for a hub quest.
	FName GetHistoricCompleteFlag() const
	{
		if (HistoricChapter.IsNone())
		{
			return NAME_None;
		}
		return FName(*FString::Printf(TEXT("historic_%s_complete"),
			*HistoricChapter.ToString().ToLower()));
	}
};

// Static access to the generated quest table.
struct FEchoQuestData
{
	// All 97 quests, keyed by quest id.
	static const TMap<FName, FEchoQuestSpec>& GetQuests();

	// Quest ids in quests.py QUESTS order (the hub quests in
	// file order, then the 40 historic quests in registry
	// order). The director's auto-activation walks this order
	// — quest_runtime._auto_activate takes the first available
	// quest in QUESTS order, not alphabetical order — so the
	// table itself is built in this order too (the generator
	// emits BuildQuests in QUESTS order, never sorted).
	static const TArray<FName>& GetQuestOrder();

	// One quest spec, or nullptr when the id is unknown.
	static const FEchoQuestSpec* FindQuest(FName QuestId);

	// The quest a beat belongs to, or nullptr when no quest
	// chain holds that beat id.
	static const FEchoQuestSpec* FindQuestForBeat(FName BeatId);

private:
	// Builder for the table above (plain member assignment).
	static TMap<FName, FEchoQuestSpec> BuildQuests();
};
