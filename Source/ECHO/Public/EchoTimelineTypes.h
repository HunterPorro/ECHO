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

// One entry of the "Erased" log: a side quest that expired when the
// timeline moved (game_state.py erased_log, timeline.py erased_quests).
USTRUCT(BlueprintType)
struct FEchoErasedEntry
{
	GENERATED_BODY()

	// Quest id that expired, e.g. Q_FAR_POSTERS.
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

	// Tone tag the player picked, e.g. "witness", "named", "echo".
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
