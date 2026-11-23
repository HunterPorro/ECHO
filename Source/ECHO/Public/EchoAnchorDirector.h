// Anchor director for ECHO (Unreal 5.8).
//
// ECHO-CODE-25. The first C++ anchor director — the next remaining
// C++ gap before this sprint: the time-travel manager owned the
// jump (code sprint 9), but no director owned anchor STATE —
// which anchors are known / reachable at the current timeline
// state and chapter, which have been travelled to, whether the
// field rig exists, which fixed points bite, and which facts
// changed per anchor (the micro-ripples). This director owns
// that state, from the generated table (Kit/tools/
// gen_anchor_director_data.py — the same 57 micro-ripples, 48
// beat effects, and 54 arrival beats the Python directors hold,
// plus the 54-anchor table in FEchoAnchorData, which it reuses,
// never duplicates).
//
// What this class owns:
//   - availability: IsTravelUnlocked / GetAvailableAnchors /
//     IsAnchorAvailable — the C++ mirror of time_travel.py
//     travel_unlocked / anchors_available. The time-travel
//     manager consults these when a director is placed (its
//     gates — blackout, entry-state beats / trust / chapter —
//     stay on the manager; the director owns the state, the
//     manager owns the jump). With no director placed, the
//     manager falls back to its own identical computation, so
//     a level without a director behaves exactly the same.
//   - travelled flags: HasTravelled / GetTravelledAnchors /
//     GetUntravelledAvailableAnchors — the save's
//     travelled_<anchor> flags (time_travel.py jump() sets
//     them; the manager still does that — this director only
//     READS them).
//   - the field rig: HasFieldRig / UnlockFieldRig — the
//     "field_rig" flag (time_travel.py travel_unlocked: the
//     flag, or chapter 13b..19/E). UnlockFieldRig is the ch.
//     13b salvage, called by level code when the F.A.R. builds
//     the rig; it fires OnAnchorListChanged, because unlocking
//     the rig changes which anchors are available.
//   - anchor chapter state: MarkAnchorOpen / MarkAnchorComplete
//     / IsAnchorOpen / IsAnchorComplete — game_state.py
//     handoff_to_anchor / handoff_anchor_to_present: an anchor
//     visit sets anchor_<id>_open on entry and
//     anchor_<id>_complete on return (historic_<id>_open /
//     historic_<id>_complete for H1..H40), and returns to ch.
//     13b on L_Josh_FAR (GetReturnChapter / GetReturnMap).
//     The handoff set is A2 / A3 / A4 / H1..H40 only — the
//     Python raises ValueError for any other anchor, so this
//     director refuses those cleanly instead. MarkAnchorComplete
//     sets the flag only: it does NOT set the chapter to 13b
//     or load L_Josh_FAR — the return shift is level code's
//     job (game mode SetChapter + the loader), the way the
//     Python handoff returns the map for the caller to load.
//   - fixed points: IsFixedPoint / GetFixedPoints /
//     GetParadoxHeadache / GetFixedPointMessage — the 6 fixed
//     points (FEchoAnchorData, the same table the manager
//     reads), the +25 paradox cost, and the verbatim snap-back
//     line. The director owns the CHECK, the cost, and the
//     message; the snap-back ACTION stays on the manager
//     (TouchFixedPoint: +25 headache, return to the last stable
//     anchor, OnParadoxSnapBack) — the manager consults this
//     director's check when one is placed. Arriving at an
//     anchor never snaps on its own; only interfering does.
//   - micro-ripples: ApplyMicroRipple / HasMicroRipple /
//     GetMicroRippleFlag / GetMicroRippleEffect /
//     GetMicroRippleActs / GetMicroRippleMessage — the C++
//     mirror of time_travel.py micro_ripple(): an unknown
//     (anchor, act) is refused cleanly (the Python raises
//     ValueError there — C++ never crashes on it), an
//     already-done ripple returns true with "Already done:
//     <effect>" and changes nothing, and a new ripple sets
//     its flag on the save and broadcasts OnMicroRippleApplied.
//     The beat -> ripple binding (anchors_beats.py /
//     historic_beats.py BEAT_EFFECTS) is in the generated table
//     too: GetBeatMicroRippleAnchor / GetBeatMicroRippleAct /
//     GetBeatFixedPoint answer which beat applies which ripple
//     or touches which fixed point (A3B.7 -> isabella_death).
//   - arrival: GetArrivalBeat / NotifyAnchorArrived — the
//     anchor chapter's first beat (A2 -> A2B.1, A5 -> J18.1,
//     H1 -> H1B.1, ...). Level code calls NotifyAnchorArrived
//     when the player arrives in an anchor map: it marks the
//     anchor open (best effort — the handoff flag) and reports
//     the arrival beat to the game mode's OnBeatCompleted, so
//     the beat is marked and the autosave check fires for it.
//     The JUMP itself still reports nothing (sprint 22 rule):
//     JumpToAnchor never calls this — the arrival beat belongs
//     to the anchor chapter, and it is reported when the
//     chapter starts, not when the jump lands.
//
// What it deliberately does NOT own:
//   - the jump: gates, headache cost (+30), the travelled flag
//     write, the level load, and the snap-back movement are the
//     time-travel manager's (ECHO-CODE-9 / 12). This director
//     never calls JumpToAnchor and never loads a map.
//   - the beat gameplay itself: an anchor chapter's beats are
//     completed by level code / the (not yet built) anchor and
//     historic chapter directors. This director does not spawn
//     triggers, run patrols, or play dialogue — it owns the
//     state around them, and the arrival-beat report.
//   - the widget layout itself (the WBP_HUD anchor list) — a
//     designer / laptop step, like WBP_DialogueChoice. The HUD
//     exposes the list (known anchors + travelled state) and
//     forwards this director's events; the widget binds to
//     those.
//   - a save-Ava / save-Isabella branch: the fixed points stay
//     fixed (design doc Q2, still Hunter's call). The R2 /
//     khan-erasure bend lives in the rescue quest, not here —
//     IsFixedPoint still answers true for khan_erasure.

#pragma once

#include "CoreMinimal.h"
#include "EchoAnchorData.h"
#include "EchoAnchorDirectorData.h"
#include "GameFramework/Actor.h"
#include "EchoAnchorDirector.generated.h"

class AEchoGameMode;
class ATimeTravelManager;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnAnchorOpened, FName, AnchorId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnAnchorCompleted, FName, AnchorId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnAnchorArrived, FName, AnchorId, FName, ArrivalBeat);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnMicroRippleApplied, FName, AnchorId, FName, Act, FName, Flag, FString, Effect);
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnAnchorListChanged);

UCLASS()
class ECHO_API AEchoAnchorDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoAnchorDirector();

	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override;

	// -- Availability (time_travel.py travel_unlocked /
	// anchors_available) -----------------------------------------
	// Has Josh got the field portal rig? (time_travel.py
	// travel_unlocked: the "field_rig" flag, or chapter
	// 13b..19/E — the list is copied verbatim, so the T4/T5/
	// T6/T7 detour chapters alone do not unlock travel.)
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool IsTravelUnlocked() const;

	// The "field_rig" flag alone (no chapter fallback).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool HasFieldRig() const;

	// Build the field rig (ch. 13b salvage): set the
	// "field_rig" flag on the save. Called by level code when
	// the F.A.R. salvages the Death Squad car. Fires
	// OnAnchorListChanged — unlocking the rig changes which
	// anchors are available. False with no save loaded (the
	// flag is already set: true, no second broadcast).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Anchor")
	bool UnlockFieldRig();

	// Anchor ids Josh can travel to right now
	// (time_travel.py anchors_available): empty before the
	// field rig; A5 (1989 Miami) stays out until the J17.4
	// beat is complete. In FEchoAnchorDirectorData anchor
	// order (A1..A11, R1..R3, H1..H40).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	TArray<FName> GetAvailableAnchors() const;

	// All 54 anchor ids, in time_travel.py ANCHORS order —
	// the order the HUD anchor list shows them in.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	TArray<FName> GetKnownAnchors() const;

	// True when the id is one of the 54 anchors.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool IsAnchorKnown(FName AnchorId) const;

	// True when the anchor is known AND in GetAvailableAnchors
	// right now. False for an unknown anchor — the manager's
	// CheckAnchorJump uses this for the A5 lock when a
	// director is placed (the rig check above it already ran,
	// so the only way a known anchor is missing from the list
	// is the A5 lock).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool IsAnchorAvailable(FName AnchorId) const;

	// -- Travelled flags (time_travel.py jump) --------------------
	// True when the save carries the travelled_<anchor> flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool HasTravelled(FName AnchorId) const;

	// Anchors the save has travelled to, in anchor order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	TArray<FName> GetTravelledAnchors() const;

	// Available anchors not travelled to yet, in anchor order
	// — the HUD list's unvisited rows.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	TArray<FName> GetUntravelledAvailableAnchors() const;

	// -- Anchor chapter state (game_state.py handoff_to_anchor /
	// handoff_anchor_to_present) ----------------------------------
	// Start an anchor visit (handoff_to_anchor): the anchor
	// must be in the handoff set (A2 / A3 / A4 / H1..H40 —
	// the Python raises ValueError for any other anchor) and
	// travel must be unlocked. Sets anchor_<id>_open (or
	// historic_<id>_open for H1..H40) on the save and
	// broadcasts OnAnchorOpened. False when any check fails —
	// the log says which. Calling it twice is a no-op (true,
	// no second broadcast).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Anchor")
	bool MarkAnchorOpen(FName AnchorId);

	// Finish an anchor visit (handoff_anchor_to_present):
	// sets anchor_<id>_complete (or historic_<id>_complete)
	// on the save and broadcasts OnAnchorCompleted. It does
	// NOT set the chapter to 13b or load L_Josh_FAR — the
	// return shift is level code's job (game mode SetChapter
	// + the loader, using GetReturnChapter / GetReturnMap).
	// False for an anchor outside the handoff set or with no
	// save loaded. Calling it twice is a no-op (true).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Anchor")
	bool MarkAnchorComplete(FName AnchorId);

	// True when the save carries the anchor_<id>_open /
	// historic_<id>_open flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool IsAnchorOpen(FName AnchorId) const;

	// True when the save carries the anchor_<id>_complete /
	// historic_<id>_complete flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool IsAnchorComplete(FName AnchorId) const;

	// The chapter an anchor visit returns to ("13b" —
	// anchors_beats.py RETURN_TO, game_state.py
	// handoff_anchor_to_present).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	static FName GetReturnChapter();

	// The map an anchor visit returns to ("L_Josh_FAR" —
	// anchors_beats.py RETURN_MAP).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	static FName GetReturnMap();

	// -- Fixed points (time_travel.py FIXED_POINTS) ---------------
	// True when the name is one of the 6 fixed points
	// (FEchoAnchorData, the same table the manager reads).
	// The R2 / khan-erasure bend lives in the rescue quest,
	// not here: this still answers true for khan_erasure.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool IsFixedPoint(FName Point) const;

	// All 6 fixed points, in time_travel.py FIXED_POINTS order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	TArray<FName> GetFixedPoints() const;

	// Headache added by a paradox snap-back (time_travel.py
	// touch_fixed_point: +25). The manager reads this when a
	// director is placed, so the cost lives in exactly one
	// place then; its own ParadoxHeadache is the fallback.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Anchor")
	float ParadoxHeadache = 25.0f;

	// The snap-back message for a fixed point, in words the HUD
	// can show ("PARADOX SNAP-BACK: ... Headache +25 (now 55).").
	// Empty text for an unknown point. The headache shown is
	// the meter AFTER the spike — the caller (the manager)
	// adds the spike before reading this, the way the
	// manager's own GetFixedPointMessage works.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FText GetFixedPointMessage(FName FixedPoint) const;

	// -- Micro-ripples (time_travel.py micro_ripple) --------------
	// True when the save carries the ripple's flag.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	bool HasMicroRipple(FName AnchorId, FName Act) const;

	// The ripple's save flag, or NAME_None for an unknown
	// (anchor, act) pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FName GetMicroRippleFlag(FName AnchorId, FName Act) const;

	// The ripple's present-state effect text, or empty for an
	// unknown (anchor, act) pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FString GetMicroRippleEffect(FName AnchorId, FName Act) const;

	// The acts available in one anchor (e.g. A2: warn_shopkeeper,
	// leave_note, take_keycard, take_spare_key), in table order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	TArray<FName> GetMicroRippleActs(FName AnchorId) const;

	// Do a small act in an anchor (time_travel.py
	// micro_ripple): an unknown (anchor, act) is refused
	// cleanly (false — the Python raises ValueError there);
	// an already-done ripple returns true, changes nothing,
	// and broadcasts nothing ("Already done: <effect>"); a
	// new ripple sets its flag on the save and broadcasts
	// OnMicroRippleApplied. False with no save loaded.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Anchor")
	bool ApplyMicroRipple(FName AnchorId, FName Act);

	// The micro-ripple message for (anchor, act), in words the
	// HUD can show: "Micro-ripple: <effect>" for a new ripple,
	// "Already done: <effect>" when its flag is already set,
	// empty text for an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FText GetMicroRippleMessage(FName AnchorId, FName Act) const;

	// The beat -> ripple binding (anchors_beats.py /
	// historic_beats.py BEAT_EFFECTS): the anchor and act a
	// beat applies, or NAME_None when the beat applies no
	// ripple (A3B.7) or the beat is unknown. Level code /
	// the chapter directors call ApplyMicroRipple with these.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FName GetBeatMicroRippleAnchor(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FName GetBeatMicroRippleAct(FName BeatId) const;

	// The fixed point a beat touches, or NAME_None when the
	// beat touches none (every beat but A3B.7 ->
	// isabella_death). Level code calls the manager's
	// TouchFixedPoint with this.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FName GetBeatFixedPoint(FName BeatId) const;

	// -- Arrival (the anchor chapter's first beat) ----------------
	// The anchor chapter's first beat id (A2 -> A2B.1, A5 ->
	// J18.1, H1 -> H1B.1, A1 -> B01), or NAME_None for an
	// unknown anchor (never for the 54 — every anchor has one
	// in the data).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Anchor")
	FName GetArrivalBeat(FName AnchorId) const;

	// The player arrived in an anchor map: mark the anchor
	// open (best effort — the handoff flag; a failure there
	// does not fail the arrival) and report the arrival beat
	// to the game mode's OnBeatCompleted, so the beat is
	// marked and the autosave check fires for it. Broadcasts
	// OnAnchorArrived. False for an unknown anchor or with no
	// save loaded. Called by LEVEL CODE on arrival — the
	// manager's JumpToAnchor NEVER calls this: the jump
	// reports nothing (sprint 22 rule), and the arrival beat
	// belongs to the anchor chapter, reported when the chapter
	// starts, not when the jump lands.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Anchor")
	bool NotifyAnchorArrived(FName AnchorId);

	// Fired when an anchor visit starts (MarkAnchorOpen): the
	// anchor id. The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Anchor")
	FOnAnchorOpened OnAnchorOpened;

	// Fired when an anchor visit finishes (MarkAnchorComplete):
	// the anchor id.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Anchor")
	FOnAnchorCompleted OnAnchorCompleted;

	// Fired when the player arrives in an anchor map
	// (NotifyAnchorArrived): the anchor and its arrival beat
	// (NAME_None when the data gives none — never for the 54).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Anchor")
	FOnAnchorArrived OnAnchorArrived;

	// Fired when a micro-ripple lands (ApplyMicroRipple sets
	// a new flag): the anchor, the act, the flag, and the
	// present-state effect text. Already-done ripples do not
	// fire this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Anchor")
	FOnMicroRippleApplied OnMicroRippleApplied;

	// Fired whenever the anchor list changes: a jump landed
	// (the manager's OnAnchorJumped), the field rig unlocked,
	// or an anchor opened / completed. The widget re-reads
	// the list getters on this — the list itself is data, not
	// an event payload.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Anchor")
	FOnAnchorListChanged OnAnchorListChanged;

protected:
	// The jump handler, bound to the time-travel manager's
	// OnAnchorJumped in BeginPlay (AddDynamic — it must be a
	// UFUNCTION). A jump changes the travelled state, so the
	// list changes: fire OnAnchorListChanged. The jump itself
	// is still the manager's — this only re-broadcasts the
	// list change for the HUD.
	UFUNCTION()
	void HandleAnchorJumped(FName FromAnchor, FName ToAnchor);

private:
	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — the availability
	// and travelled getters read empty / false then, and the
	// mutating calls refuse, the same way the quest director
	// behaves with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The placed time-travel manager, or nullptr when the
	// level placed none (cached in BeginPlay so EndPlay can
	// unbind).
	ATimeTravelManager* FindTimeTravelManager() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The handoff flag for an anchor visit: "anchor_<id>_open"
	// / "anchor_<id>_complete" for A2/A3/A4, "historic_<id>_open"
	// / "historic_<id>_complete" for H1..H40 (game_state.py
	// handoff_to_anchor / handoff_anchor_to_present — the ids
	// are lower-cased, "A2" -> "a2", "H36" -> "h36").
	// NAME_None for an anchor outside the handoff set.
	static FName GetHandoffFlag(FName AnchorId, bool bComplete);

	// True when the anchor is in the handoff set (A2 / A3 /
	// A4 / H1..H40) — the only anchors game_state.py
	// handoff_to_anchor accepts.
	static bool IsHandoffAnchor(FName AnchorId);

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode) and
	// NAME_None-guarded — a failed autosave never fails the
	// arrival. Only the arrival reports: the jump reports
	// nothing (see NotifyAnchorArrived).
	void ReportBeatCompleted(FName BeatId) const;

	// The manager this director bound its jump handler to
	// (cached in BeginPlay so EndPlay can unbind). Null with
	// no manager placed — the director still answers
	// availability and ripples then, but no jump ever fires
	// OnAnchorListChanged, because with no manager there is
	// no jump.
	TObjectPtr<ATimeTravelManager> CachedManager = nullptr;

	// True while the jump handler is bound (AddDynamic does
	// not dedupe, so a second bind would fire the handler twice).
	bool bBoundManagerJump = false;
};
