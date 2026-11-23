// Time-travel manager for ECHO (Unreal 5.8).
//
// The gate for every timeline shift. It validates a requested shift
// against the state machine from timeline.py, records the ripple
// (erased quests, headache), and only then tells the game mode to
// apply the new state.
//
// Validation rules (all mirrored from the Python directors):
//   1. The target must be a known state (S0..S5).
//   2. The target must be FORWARD in the story order — the story
//      never walks backwards; S5 is reached by the portal jump, which
//      is itself forward in the order.
//   3. The beat-level gate (ECHO-CODE-3): the beats in
//      FEchoTimelineData::GetBeatRequirementsForState must already
//      be in the save's CompletedBeats — Trial 1's final beat B12
//      before S1, T2B.12 before S1a, T3B.12 before S1b, T3B.12 +
//      the ch. 7 ripple beat J07.5 before S2, T4B.7 before S2a,
//      T5B.7 before S3, T6B.7 before S3a, T7B.7 before S4, J17.4
//      before S5. A blocked shift fails cleanly and GetShiftBlockReason
//      tells the HUD why, in words.
//   4. The FAR-trust gate (S3a only): the save's FAR trust must be
//      >= 3 (quests.py FAR_TRUST_FOR_S3A, via UEchoSaveGame).
//   5. The target's chapter gate must be met: the save's chapter must
//      be at or past the chapter the state first appears in
//      (timeline.py STATES[].requires, via
//      FEchoTimelineData::GetRequiredChapterForState). Beats are
//      checked before chapters: a shift blocked on story progress
//      says so, not that the chapter is wrong.
//   6. Fixed points: shifting to S5 is gated on ch. 17 (J17.4 portal
//      jump). The fixed-point list itself (Isabella's death, the
//      Death Squad, the war) is design data, not code — this manager
//      never rewrites a fixed point, it only refuses a shift whose
//      gate is not met.
//
// What it does NOT do: decide story beats. The beat-level gates
// above are the C++ mirror of the directors' gates, read off the
// save's CompletedBeats — the level code / directors still own
// completing the beats.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoTimelineTypes.h"
#include "TimeTravelManager.generated.h"

class AEchoGameMode;

UENUM(BlueprintType)
enum class ETimelineShiftResult : uint8
{
	Success UMETA(DisplayName = "Success"),
	UnknownState UMETA(DisplayName = "Unknown state"),
	SameState UMETA(DisplayName = "Already in that state"),
	NotForward UMETA(DisplayName = "Shifts only move forward in the story order"),
	BeatGate UMETA(DisplayName = "A required story beat is not finished yet"),
	FarTrustGate UMETA(DisplayName = "The F.A.R. does not trust you enough yet"),
	ChapterGate UMETA(DisplayName = "Chapter gate not met yet"),
	NoGameMode UMETA(DisplayName = "No game mode / no save loaded")
};

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnTimelineShifted, ETimelineState, FromState, ETimelineState, ToState);

UCLASS()
class ECHO_API ATimeTravelManager : public AActor
{
	GENERATED_BODY()

public:
	ATimeTravelManager();

	// Is this shift allowed right now? Pure check, changes nothing.
	// Beats are checked before chapters (rule 3 before rule 5).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	ETimelineShiftResult CanShiftTo(ETimelineState TargetState) const;

	// Why would this shift be refused, in words the HUD can show?
	// Empty text when the shift is allowed. The beat name is the
	// first unmet requirement (e.g. "B12"); the trust line names
	// the trust the save has and the trust it needs.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	FText GetShiftBlockReason(ETimelineState TargetState) const;

	// Attempt the shift. On success: erased quests are appended to
	// the save's Erased log, headache rises, the game mode applies
	// the new state, and OnTimelineShifted fires. On failure: nothing
	// changes, and the result explains why.
	// SourceBeat is the beat that triggered the shift (e.g. the Trial
	// 1 final beat); it is logged, not validated — the beat-level
	// gate reads the save's CompletedBeats, not this argument.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimeTravel")
	bool RequestTimelineShift(ETimelineState TargetState, FName SourceBeat = NAME_None);

	// Quests erased by the most recent successful shift, if any.
	// Read this after OnTimelineShifted fires.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	TArray<FName> LastErasedQuests;

	// Headache added per successful shift (game_state.py headache
	// meter, 0..100, shared by Timeline Sight and time travel).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	float HeadachePerShift = 10.0f;

	// Fired after a successful shift. Level code listens here to swap
	// actor groups per state (the Ripple demo's State A / State B
	// swap, generalised).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimeTravel")
	FOnTimelineShifted OnTimelineShifted;

protected:
	// Runs every gate in order and, when one fails, names the
	// missing beat (BeatGate) or leaves it NAME_None. CanShiftTo
	// and GetShiftBlockReason both call this, so the check and the
	// reason can never drift apart.
	ETimelineShiftResult CheckShift(ETimelineState TargetState, FName& OutMissingBeat) const;

	// Quests that expire when the world moves INTO this state
	// (timeline.py STATES[state].erased_quests).
	TArray<FName> ErasedQuestsForShift(ETimelineState ToState) const;

	AEchoGameMode* GetEchoGameMode() const;
};
