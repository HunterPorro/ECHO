// Time-travel manager for ECHO (Unreal 5.8).
//
// The gate for every timeline shift. It validates a requested shift
// against the state machine from timeline.py, records the ripple
// (erased quests and erased hub conversations, headache), and only
// then tells the game mode to apply the new state.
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
// The field-rig anchor jump (ECHO-CODE-9, code sprint 9) lives here
// too, because it shares the manager's gates: JumpToAnchor travels
// to one of the 54 anchors in time_travel.py ANCHORS (never a free
// date), costs +30 headache, is refused at headache 100 (blackout),
// and respects the beat-level gates of the anchor's entry state.
// A jump is a SIDE visit, not a macro shift: it does NOT erase
// quests and does NOT move the macro timeline state — the Python
// jump() only adds headache and the travelled_<id> flag, and the
// macro state moves only through RequestTimelineShift. Touching a
// fixed point (TouchFixedPoint) always snaps back to the last
// stable anchor with a +25 headache spike, mirroring
// time_travel.py touch_fixed_point — arriving at an anchor never
// snaps on its own; only interference does. Level loading for the
// anchor's map is ECHO-CODE-12 (UEchoLevelLoader, owned here):
// JumpToAnchor calls the loader after a successful jump when
// bLoadLevelOnJump is on.
//
// What it does NOT do: decide story beats. The beat-level gates
// above are the C++ mirror of the directors' gates, read off the
// save's CompletedBeats — the level code / directors still own
// completing the beats. It also does NOT load the anchor's map
// itself: JumpToAnchor records the jump and the save, and the
// owned UEchoLevelLoader loads the anchor's MapName (see
// Docs/cpp-levels-statemachines.md).

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoAnchorData.h"
#include "EchoTimelineTypes.h"
#include "TimeTravelManager.generated.h"

class AEchoGameMode;
class AEchoAnchorDirector;
class UEchoLevelLoader;

UENUM(BlueprintType)
enum class EAnchorJumpResult : uint8
{
	Success UMETA(DisplayName = "Success"),
	UnknownAnchor UMETA(DisplayName = "Unknown anchor"),
	NoGameMode UMETA(DisplayName = "No game mode / no save loaded"),
	RigNotUnlocked UMETA(DisplayName = "No field rig yet"),
	Blackout UMETA(DisplayName = "Headache 100 — blackout"),
	AnchorLocked UMETA(DisplayName = "Anchor locked until ch. 17 is done"),
	BeatGate UMETA(DisplayName = "A required story beat is not finished yet"),
	FarTrustGate UMETA(DisplayName = "The F.A.R. does not trust you enough yet"),
	ChapterGate UMETA(DisplayName = "Chapter gate not met yet")
};

UENUM(BlueprintType)
enum class EFixedPointResult : uint8
{
	SnapBack UMETA(DisplayName = "Paradox snap-back"),
	UnknownFixedPoint UMETA(DisplayName = "Unknown fixed point"),
	NoGameMode UMETA(DisplayName = "No game mode / no save loaded")
};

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

// Fired after a successful anchor jump: the anchor the player left
// (NAME_None when the player was in the present, not an anchor) and
// the anchor they arrived at.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnAnchorJumped, FName, FromAnchor, FName, ToAnchor);

// Fired when a jump is refused on blackout (headache 100). The HUD
// listens here for the blackout effect; the visual itself is a
// Blueprint / UMG hook, not a post-process setup in C++.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnAnchorJumpBlackout, FName, AnchorId);

// Fired when touching a fixed point snaps the player back: the fixed
// point touched and the anchor they snap back to (NAME_None when
// there is no last stable anchor — the player stays in the present).
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnParadoxSnapBack, FName, FixedPoint, FName, ReturnAnchor);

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

	// Attempt the shift. On success: erased quests AND erased
	// hub conversations are appended to the save's Erased log,
	// headache rises, the game mode applies the new state, and
	// OnTimelineShifted fires. On failure: nothing changes, and
	// the result explains why.
	// SourceBeat is the beat that triggered the shift (e.g. the Trial
	// 1 final beat); it is logged, not validated — the beat-level
	// gate reads the save's CompletedBeats, not this argument.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimeTravel")
	bool RequestTimelineShift(ETimelineState TargetState, FName SourceBeat = NAME_None);

	// Quests erased by the most recent successful shift, if any.
	// Read this after OnTimelineShifted fires.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	TArray<FName> LastErasedQuests;

	// Hub conversations erased by the most recent successful
	// shift, if any (ECHO-CODE-40: hub_life.py
	// hub_erased_on_ripple — available in the state left, not
	// in the state landed in, not yet talked). Read this after
	// OnTimelineShifted fires, next to LastErasedQuests. A
	// conversation already talked is never in here (the talked
	// filter), and neither is one already in the ErasedLog
	// (the dedupe) — this is the list that was actually
	// written, not the raw table list.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	TArray<FName> LastErasedConversations;

	// Headache added per successful shift (game_state.py headache
	// meter, 0..100, shared by Timeline Sight and time travel).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	float HeadachePerShift = 10.0f;

	// Fired after a successful shift. Level code listens here to swap
	// actor groups per state (the Ripple demo's State A / State B
	// swap, generalised).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimeTravel")
	FOnTimelineShifted OnTimelineShifted;

	// -- Field-rig anchor jump (ECHO-CODE-9) -------------------------
	// time_travel.py jump(): the field portal rig (ch. 13b) takes
	// Josh to the anchor eras only, never to a free date. A jump is
	// a side visit: it costs +30 headache and sets the
	// travelled_<anchor> flag, but it does NOT erase quests and
	// does NOT move the macro timeline state.

	// Has Josh got the field portal rig? (time_travel.py
	// travel_unlocked: the "field_rig" flag, or chapter 13b..19/E.)
	// When an anchor director is placed (ECHO-CODE-25), this
	// consults the director — the director owns the rig state,
	// the manager owns the jump — and falls back to the
	// computation below when none is placed, so a level without
	// a director behaves exactly the same.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	bool IsTravelUnlocked() const;

	// Anchor ids Josh can travel to right now (time_travel.py
	// anchors_available): empty before the field rig; A5 (1989
	// Miami) stays out until the J17.4 beat is complete. When
	// an anchor director is placed, this consults the
	// director's list; otherwise it computes the same list
	// itself (see IsTravelUnlocked).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	TArray<FName> GetAvailableAnchors() const;

	// Is this jump allowed right now? Pure check, changes nothing.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	EAnchorJumpResult CanJumpToAnchor(FName AnchorId) const;

	// Why would this jump be refused, in words the HUD can show?
	// Empty text when the jump is allowed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	FText GetJumpBlockReason(FName AnchorId) const;

	// Attempt the jump. On success: headache +30, the
	// travelled_<anchor> flag is set on the save, CurrentAnchorId
	// moves to the anchor (LastStableAnchorId keeps the anchor
	// left behind), and OnAnchorJumped fires. Level code loads the
	// anchor's MapName from FEchoAnchorData. On failure: nothing
	// changes, except a blackout refusal fires OnAnchorJumpBlackout
	// for the HUD. A jump never erases quests and never moves the
	// macro state — that is RequestTimelineShift's job.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimeTravel")
	bool JumpToAnchor(FName AnchorId);

	// Try to interfere with a fixed point. Always snaps back
	// (time_travel.py touch_fixed_point): +25 headache, the player
	// returns to the last stable anchor, and OnParadoxSnapBack
	// fires. Returns SnapBack for a known point, UnknownFixedPoint
	// otherwise (the Python raises ValueError there — C++ refuses
	// cleanly instead, never a crash). The fixed-point CHECK, the
	// +25 cost, and the message live on the anchor director
	// (ECHO-CODE-25) when one is placed; the snap-back ACTION
	// stays here. With no director placed, the check reads
	// FEchoAnchorData directly and the cost is this manager's
	// ParadoxHeadache — same behaviour either way.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimeTravel")
	EFixedPointResult TouchFixedPoint(FName FixedPoint);

	// The snap-back message for a fixed point, in words the HUD can
	// show ("PARADOX SNAP-BACK: ... Headache +25 (now 55).").
	// Empty text for an unknown point.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimeTravel")
	FText GetFixedPointMessage(FName FixedPoint) const;

	// The anchor the player is in right now, or NAME_None when in
	// the present (not an anchor). Session state, not saved — the
	// save records travelled_<anchor> flags, not where the player
	// currently stands.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	FName CurrentAnchorId = NAME_None;

	// The anchor the player was in before the current one — the
	// snap-back target. NAME_None when there is none (the player
	// has never jumped, or came from the present).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	FName LastStableAnchorId = NAME_None;

	// Headache added per successful anchor jump (time_travel.py
	// JUMP_HEADACHE). Distinct from the +10 macro-shift cost:
	// a jump costs three times a shift.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	float HeadachePerJump = 30.0f;

	// Headache at which travel blacks out (time_travel.py
	// BLACKOUT_HEADACHE). At or above this, jumps are refused
	// until the meter recovers (game mode Tick) or a chapter
	// change resets it.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	float BlackoutHeadache = 100.0f;

	// Headache added by a paradox snap-back (time_travel.py
	// touch_fixed_point: +25).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	float ParadoxHeadache = 25.0f;

	// Fired after a successful anchor jump.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimeTravel")
	FOnAnchorJumped OnAnchorJumped;

	// Fired when a jump is refused on blackout.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimeTravel")
	FOnAnchorJumpBlackout OnAnchorJumpBlackout;

	// Fired when a fixed point snaps the player back.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimeTravel")
	FOnParadoxSnapBack OnParadoxSnapBack;

	// -- Level loading for anchor maps (ECHO-CODE-12) ------------------
	// The loader this manager owns: after a successful jump it
	// loads the anchor's MapName (see UEchoLevelLoader). The jump
	// records the travel; the loader moves the player between
	// levels. Level code that wants jump + load in one call uses
	// the loader's LoadAnchorMap (or the game mode's
	// TravelToAnchor); JumpToAnchor alone jumps without loading
	// when bLoadLevelOnJump is off, so a test harness can jump
	// without loading a level.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimeTravel")
	TObjectPtr<UEchoLevelLoader> LevelLoader = nullptr;

	// Load the anchor's map after a successful jump (default
	// true). Off means JumpToAnchor records the jump and returns
	// without loading — the manager stays testable without a
	// level load, and level code loads explicitly through the
	// loader when it wants the map.
	UPROPERTY(EditDefaultsOnly, BlueprintReadWrite, Category = "ECHO|TimeTravel")
	bool bLoadLevelOnJump = true;

protected:
	// Runs every gate in order and, when one fails, names the
	// missing beat (BeatGate) or leaves it NAME_None. CanShiftTo
	// and GetShiftBlockReason both call this, so the check and the
	// reason can never drift apart.
	ETimelineShiftResult CheckShift(ETimelineState TargetState, FName& OutMissingBeat) const;

	// The state gates only (ECHO-CODE-3 rules 3–5): beat gate,
	// FAR-trust gate, chapter gate — no known-state, same-state,
	// or forward-only check. CheckShift calls this after the
	// forward check; CheckAnchorJump calls it for the anchor's
	// entry state, so the gates live in exactly one place.
	ETimelineShiftResult CheckStateGates(ETimelineState TargetState, FName& OutMissingBeat) const;

	// Runs every jump gate in order and, when one fails, names the
	// missing beat (BeatGate) or leaves it NAME_None. CanJumpToAnchor
	// and GetJumpBlockReason both call this.
	EAnchorJumpResult CheckAnchorJump(FName AnchorId, FName& OutMissingBeat) const;

	// The macro state an anchor belongs to, from the anchor's
	// chapter field (trailing "+" stripped) looked up in the
	// chapter map. Invalid when the chapter is not in the map
	// (the R1–R3 rescue chapters), which means the anchor has no
	// state gate — the jump is gated only by the rig, the
	// blackout, and the A5 lock.
	ETimelineState GetEntryStateForAnchor(const FEchoAnchorSpec& Anchor) const;

	// Quests that expire when the world moves INTO this state
	// (timeline.py STATES[state].erased_quests).
	TArray<FName> ErasedQuestsForShift(ETimelineState ToState) const;

	// Hub conversations this ripple kills, ready to write
	// (ECHO-CODE-40): the raw table list for the (FromState,
	// ToState) pair (FEchoRippleErasureData, generated from
	// hub_life.py hub_erased_on_ripple), minus the ones the
	// Python directors would not write — a conversation
	// already talked (its talked_<id> flag is on the save;
	// hub_erased_on_ripple's talked filter, fed by
	// game_state.advance_timeline from the save's flags) and
	// a conversation already in the save's ErasedLog (the
	// game_state.py dedupe-by-id rule — the quest director's
	// HandleTimelineStateChanged applies the same dedupe for
	// quests, and the collectibles journal dedupes its erased
	// rows defensively too). The quest half has no talked
	// filter — quests are never "talked" — so it stays a raw
	// table read; this half needs the save, so it reads it
	// here instead of in RequestTimelineShift, keeping the
	// write loop the same shape as the quest loop. Empty
	// when the ripple erases nothing (most shifts), and empty
	// when there is no game mode or no save loaded — a shift
	// cannot succeed then anyway (CanShiftTo refuses it), so
	// an empty list here never hides a missed write.
	TArray<FName> ErasedConversationsForShift(ETimelineState FromState, ETimelineState ToState) const;

	AEchoGameMode* GetEchoGameMode() const;

	// The placed anchor director (ECHO-CODE-25), or nullptr
	// when the level placed none. The availability, fixed-point,
	// and paradox-cost consults below use this; with no
	// director placed they fall back to the manager's own
	// identical computation, so a level without a director
	// behaves exactly the same.
	AEchoAnchorDirector* GetAnchorDirector() const;

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (GetEchoGameMode is null with the template game mode)
	// and NAME_None-guarded — a failed autosave never fails
	// the shift. Only the shift reports: an anchor jump
	// completes no beat (time_travel.py jump() only adds
	// headache and a travelled_<anchor> flag), so JumpToAnchor
	// deliberately reports nothing — the anchor chapter's
	// arrival beat belongs to that chapter's director, which
	// reports it through its own path.
	void ReportBeatCompleted(FName BeatId);
};
