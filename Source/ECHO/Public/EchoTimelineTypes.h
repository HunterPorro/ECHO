// Shared timeline types for ECHO (Unreal 5.8).
//
// This header is the C++ mirror of the Python directors' shared data:
//   - timeline.py  : STATES, ORDER, the per-state erased_quests
//   - game_state.py: CHAPTERS, CHAPTER_MAP, DETOUR_ARRIVALS, SAVE_VERSION
//
// Rule for this file: it may only restate what the Python directors
// already say. If the design changes a state, a chapter, or a gate,
// change the Python first, then mirror it here, then re-run
// Content/Python/echo_kit/cpp_validate.py.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.generated.h"

// Timeline states, in story order (timeline.py ORDER).
// S0 Origin, S1 Ripple, S1a Saved Block, S1b Rivers' City,
// S2 Fracture, S2a The Severed Line, S3 Martial Law, S3a No Home,
// S4 Lockdown, S5 Restored.
UENUM(BlueprintType)
enum class ETimelineState : uint8
{
	S0 UMETA(DisplayName = "S0 Origin"),
	S1 UMETA(DisplayName = "S1 Ripple"),
	S1a UMETA(DisplayName = "S1a Saved Block"),
	S1b UMETA(DisplayName = "S1b Rivers' City"),
	S2 UMETA(DisplayName = "S2 Fracture"),
	S2a UMETA(DisplayName = "S2a The Severed Line"),
	S3 UMETA(DisplayName = "S3 Martial Law"),
	S3a UMETA(DisplayName = "S3a No Home"),
	S4 UMETA(DisplayName = "S4 Lockdown"),
	S5 UMETA(DisplayName = "S5 Restored"),
	Invalid UMETA(DisplayName = "Invalid", Hidden)
};

// One entry of the "Erased" log: a side quest — or, since code
// sprint 40 (ECHO-CODE-40), a hub conversation — that expired
// when the timeline moved (game_state.py erased_log,
// timeline.py erased_quests, hub_life.py hub_erased_on_ripple).
// The Python log entry is an untyped (id, from_state,
// to_state) tuple — a quest id and a conversation id are both
// just ids in it — so this one struct carries both, and the
// field keeps its name: renaming it would break the save
// loader, both journals, and the quest director, for no
// behaviour change. The collectibles journal's Erased tab
// already showed both kinds (it reads the log, not the type);
// the time-travel manager is what writes the conversation
// rows, and the conversation session is what refuses them.
USTRUCT(BlueprintType)
struct FEchoErasedEntry
{
	GENERATED_BODY()

	// Quest id — or hub conversation id, since ECHO-CODE-40 —
	// that expired, e.g. Q_FAR_POSTERS, hl_conv_dylan_seam.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Timeline")
	FName QuestId;

	// State the world was in when the quest expired.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Timeline")
	ETimelineState FromState = ETimelineState::Invalid;

	// State the world moved to.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Timeline")
	ETimelineState ToState = ETimelineState::Invalid;
};

// One dialogue pick, in order (game_state.py dialogue_log).
USTRUCT(BlueprintType)
struct FDialoguePick
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FName BeatId;

	// The choice id the player picked (dialogue.py
	// record_choice records choice["id"]: the tag when the
	// beat's tags are unique, else "<beat>.<n>"). Named Tag
	// because the Python dialogue_log entry calls the field
	// "tag" — but the value stored here is the id, not the
	// raw tag (they are the same whenever the tags are
	// unique, which is most beats).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	FName Tag;

	// True when the pick was a timed-out default, not a real choice.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
	bool bTimedOut = false;
};

// Chapter -> (map, timeline state on entry), mirroring
// game_state.py CHAPTER_MAP. Only the built chapters are playable
// today; the rest are the design-doc roadmap, kept here so C++ never
// has to invent the next step.
USTRUCT(BlueprintType)
struct FEchoChapterEntry
{
	GENERATED_BODY()

	// Level asset name, e.g. L_Trial1_Riverside2008.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Chapter")
	FName MapName;

	// No-detour entry state for this chapter.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Chapter")
	ETimelineState EntryState = ETimelineState::S0;
};

class ECHO_API FEchoTimelineData
{
public:
	// All ten states, in story order (timeline.py ORDER).
	static const TArray<ETimelineState>& GetStateOrder();

	// Full chapter map (game_state.py CHAPTER_MAP).
	static const TMap<FName, FEchoChapterEntry>& GetChapterMap();

	// All chapters, in story order (game_state.py CHAPTERS).
	static const TArray<FName>& GetChapterOrder();

	// Quests that expire when the world moves INTO this state
	// (timeline.py STATES[state].erased_quests).
	static const TArray<FName>& GetErasedQuestsForState(ETimelineState State);

	// The chapter the player must have reached before the world may
	// move INTO this state (derived from timeline.py STATES[].requires
	// and game_state.py CHAPTER_MAP). S0 has no gate.
	// S5 is gated on chapter 17, not 18: the shift happens during
	// ch. 17 (J17.4 portal jump); ch. 18 is where the player lands.
	static FName GetRequiredChapterForState(ETimelineState State);

	// The story beats that must be in the save's CompletedBeats
	// before the world may move INTO this state — the beat-level
	// gate (ECHO-CODE-3), mirroring timeline.py STATES[].requires
	// and the directors' handoff beats (game_state.py):
	//   S1  Trial 1 complete            -> B12
	//   S1a Trial 2 complete            -> T2B.12
	//   S1b Trial 3 complete            -> T3B.12
	//   S2  Trial 3 + ch. 7 ripple      -> T3B.12, J07.5
	//   S2a Trial 4 complete            -> T4B.7
	//   S3  Trial 5 complete            -> T5B.7
	//   S3a Trial 6 complete + FAR trust -> T6B.7 (trust is separate,
	//       see StateRequiresFarTrust / UEchoSaveGame::GetFarTrust)
	//   S4  Trial 7 complete            -> T7B.7
	//   S5  J17.4 portal jump (ch. 17)  -> J17.4
	// S0 has no beat gate. The chapter gate (above) still applies
	// on top of this one; the manager checks beats first, then
	// chapters. J07.5 is the ch. 7 ripple beat (josh_beats.py
	// TRG_J07_Ripple, ripple S1 -> S2); J17.4 is the portal-jump
	// beat (TRG_J17_Jump, ripple S4 -> S5). For S5 the beat must
	// already be complete when the shift is requested — the level
	// code marks J17.4 complete and then requests the shift, the
	// same order the Python director plays the trigger.
	static const TArray<FName>& GetBeatRequirementsForState(ETimelineState State);

	// True when the state ALSO needs FAR trust >= 3 on top of its
	// beat gate (timeline.py S3a: "Trial 6 complete + FAR trust
	// >= 3 (quests.py)"). Only S3a. The threshold itself is
	// GetFarTrustThreshold; the trust value comes from the save
	// (UEchoSaveGame::GetFarTrust, mirroring game_state.py).
	static bool StateRequiresFarTrust(ETimelineState State);

	// FAR trust needed to enter S3a (quests.py FAR_TRUST_FOR_S3A).
	static int32 GetFarTrustThreshold();

	// Index of a state in the story order, or -1 when unknown.
	static int32 GetStateIndex(ETimelineState State);

	// Index of a chapter in the story order, or -1 when unknown.
	static int32 GetChapterIndex(FName Chapter);

	// True when the current chapter is at or past the target chapter.
	static bool HasReachedChapter(FName CurrentChapter, FName TargetChapter);

	// "S0" .. "S5", or "Invalid".
	static FString StateToString(ETimelineState State);

	// Parses "S0" .. "S5"; anything else returns Invalid.
	static ETimelineState StateFromString(const FString& StateName);
};
