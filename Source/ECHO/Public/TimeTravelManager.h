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
//   3. The target's chapter gate must be met: the save's chapter must
//      be at or past the chapter the state first appears in
//      (timeline.py STATES[].requires, via
//      FEchoTimelineData::GetRequiredChapterForState).
//   4. Fixed points: shifting to S5 is gated on ch. 17 (J17.4 portal
//      jump). The fixed-point list itself (Isabella's death, the
//      Death Squad, the war) is design data, not code — this manager
//      never rewrites a fixed point, it only refuses a shift whose
//      gate is not met.
//
// What it does NOT do: decide story beats. The beat-level gates
// ("Trial 1 complete") live in the Python directors and in the save's
// CompletedBeats; the chapter gate here is the C++ mirror of those
// gates at chapter granularity. A later code sprint wires the
// beat-level gate in TODO (ECHO-CODE-3).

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
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	ETimelineShiftResult CanShiftTo(ETimelineState TargetState) const;

	// Attempt the shift. On success: erased quests are appended to
	// the save's Erased log, headache rises, the game mode applies
	// the new state, and OnTimelineShifted fires. On failure: nothing
	// changes, and the result explains why.
	// SourceBeat is the beat that triggered the shift (e.g. the Trial
	// 1 final beat); it is logged, not validated — beat-level gates
	// are a later sprint (ECHO-CODE-3).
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
	// Quests that expire when the world moves INTO this state
	// (timeline.py STATES[state].erased_quests).
	TArray<FName> ErasedQuestsForShift(ETimelineState ToState) const;

	AEchoGameMode* GetEchoGameMode() const;
};
