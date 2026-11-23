// Timeline Sight visual effect for ECHO (Unreal 5.8).
//
// ECHO-CODE-14. The character owns the sight's STATE (sprint 6:
// bIsTimelineSightActive + OnTimelineSightChanged, headache drain
// 2/s, movement halved) and the HUD shows an indicator — but until
// now there was no VISUAL. This component is the visual: it lives
// on the player character, ramps an intensity 0..1 over ~0.3 s
// when the sight starts / stops, and drives three things from it:
//
//   1. The grade: the follow camera's own PostProcessSettings —
//      desaturation, grain, vignette, a cooler white temperature.
//      This needs NO asset: UCameraComponent::PostProcessSettings
//      is applied by the renderer on that camera, so the grade
//      shift is visible the moment this compiles. The base values
//      are captured from the camera on first use and restored when
//      the intensity returns to 0, so a level that already grades
//      its camera (visual_design.py palettes) is not clobbered.
//   2. The highlight: the focused interactable (the interaction
//      component's focus — the thing the sight is FOR: "read the
//      room") gets custom-depth stencil 1 while the sight is on.
//      The flags are the engine hook; the OUTLINE itself needs a
//      post-process material that reads stencil 1, which is a
//      laptop asset (M_SightOutline, see
//      Docs/cpp-visuals-gameinstance.md). Without it the flags do
//      nothing visible — the grade shift is the visible part.
//   3. The outline material, when assigned: SightOutlineMaterial
//      (a post-process material, EditDefaultsOnly, null until a
//      designer assigns it) is added to the camera's blendables
//      once, and its "SightIntensity" scalar parameter is driven
//      every tick. The blendable is never removed — at intensity 0
//      the material must pass the scene through unchanged (the doc
//      says so), so removing it would only risk a one-frame pop.
//
// What it deliberately does NOT do: touch the headache meter
// (the character's UpdateTimelineSight owns the 2/s drain) or
// movement speed (TimelineSightSpeedMultiplier). The wider
// highlight set — enemies, spotted patrol routes, flickers —
// is in C++ since code sprint 15 (ECHO-CODE-15): see below.
//
// The Echo reveal hold (code sprint 41, ECHO-CODE-41): holding
// the sight on a focused Echo completes the reveal. The sight
// effect owns the hold timer (UpdateRevealHold, ticked after
// UpdateSight): 3 s on one Echo (collectibles.py — "visible
// only with Timeline Sight (hold 3 s)"), then the award path
// (UEchoCollectibleAward, via the game mode) records the Echo —
// the effect never writes a flag itself. The hold cancels the
// way the lockpick hold does (code sprint 15): sight released,
// focus lost (looked away or out of the interaction range),
// moved more than 25 cm, or a vault started. The grade shift /
// outline behaviour above is untouched by the hold.

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoTimelineSightEffect.generated.h"

class AEchoCharacter;
class AEchoGameMode;
class UCameraComponent;
class UMaterialInstanceDynamic;
class UMaterialInterface;

// One thing the sight shows as a point (not an actor): a
// timeline flicker, or a waypoint of a patrol route the player
// has already read with the binoculars. Points have no actor
// to stencil, so the HUD draws them from
// GetVisibleSightPoints — the sight effect owns the list, the
// widget owns the markers.
USTRUCT(BlueprintType)
struct FEchoSightPoint
{
	GENERATED_BODY()

	// "flicker" or "waypoint".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName Kind = NAME_None;

	// The trigger id (flicker, e.g. TRG_A2_Flicker1) or the
	// route id + waypoint index (waypoint, e.g. "R_Bodega_3").
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName Id = NAME_None;

	// World location — the flicker's map-frame location, or
	// the waypoint's patrol-route location.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FVector Location = FVector::ZeroVector;

	// What the HUD shows next to the marker: the checklist
	// label ("The door, later tonight") or the route label.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FString Label;
};

// Fired when the sight intensity changes (the ramp, not just
// on/off): the HUD polls this value the same way it polls the
// meters, so the widget can fade its own highlight with it.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTimelineSightIntensityChanged, float, Intensity);

// Fired when the visible sight-point list changes while the
// sight is on (a flicker / waypoint entered or left range, or
// the sight stopped and the list emptied). The HUD polls
// GetVisibleSightPoints on this event — the list itself is not
// passed, so the delegate stays a plain no-param broadcast.
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnSightPointsChanged);

// Fired when the Echo reveal-hold progress changes (code sprint
// 41, ECHO-CODE-41): the hold progress 0..1, throttled to a 0.01
// change like the intensity. The HUD polls the same value, so
// the widget can bind here or read the HUD — one value, two
// paths, like the sight intensity.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSightRevealProgressChanged, float, Progress);

// A running Echo reveal hold was cancelled before its 3 s
// finished (code sprint 41, ECHO-CODE-41). Reason is one of
// "released" (the player let go of Timeline Sight), "unfocused"
// (the Echo stopped being the interaction focus — the player
// looked away, or it left the interaction range), "moved" (the
// player moved further than SightRevealCancelDistanceCm from
// where the hold started), "mantle" (the player vaulted),
// "unavailable" (the Echo stopped being visible in the current
// timeline state mid-hold), or "cancelled"
// (CancelSightRevealHold called directly). The lockpick's
// FOnLockpickCancelled is the model — same shape, same reasons
// where the two holds share one, plus "released" (the lockpick
// is not tied to a held input) and "unavailable" (a door does
// not stop being visible in a state). The HUD reads the
// progress going to 0 on a cancel; level code reads the reason
// here. A hold that ends because the Echo was awarded by
// another path mid-hold (an Interact press) is NOT a cancel —
// it ends silently, because the found event already fired.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnSightRevealCancelled, FName, Reason, FName, CollectibleId);

UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
class ECHO_API UEchoTimelineSightEffect : public UActorComponent
{
	GENERATED_BODY()

public:
	UEchoTimelineSightEffect();

	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override;
	virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction) override;

	// Start / stop the visual. Start is a no-op when already
	// active; stop is a no-op when inactive. The character calls
	// these from StartTimelineSight / StopTimelineSight — the
	// state lives there, the look lives here.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimelineSight")
	void SetSightActive(bool bActive);

	// Current ramped intensity, 0..1. 0 when the sight is off,
	// 1 when it has been on for SightRampSeconds or more. The
	// HUD reads this (AEchoHUD::GetTimelineSightIntensity).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	float GetIntensity() const { return CurrentIntensity; }

	// True while the sight is on (target intensity 1). The ramp
	// may still be running — read GetIntensity for the ramp.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	bool IsSightActive() const { return bSightActive; }

	// Seconds for the intensity to ramp 0 -> 1 (and back). A
	// design value — the Python directors have no ramp; 0.3 s
	// is fast enough to feel responsive and slow enough to read
	// as a breath held, not a switch flipped.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightRampSeconds = 0.3f;

	// The grade at full intensity (design values — the Python
	// directors define no sight grade; the palettes in
	// visual_design.py sit around saturation 0.65..1.2 and grain
	// 0.05..0.30, and the sight is the cold, held-breath end of
	// that range). Each value is lerped from the camera's own
	// base value at intensity 0 to this value at intensity 1.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightSaturation = 0.7f;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightFilmGrain = 0.15f;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightVignette = 0.5f;

	// White temperature in Kelvin at full intensity (the camera's
	// base is ~6500 K; 8000 K reads cold without going blue).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightWhiteTemp = 8000.0f;

	// Post-process material that reads stencil 1 and draws the
	// outline, assigned in the editor (M_SightOutline — see the
	// doc for what the material must do). Null until assigned:
	// the grade shift still works, the outline just does not
	// render. The material's scalar parameter "SightIntensity"
	// is driven every tick; at 0 it must pass the scene through
	// unchanged.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	TObjectPtr<UMaterialInterface> SightOutlineMaterial = nullptr;

	// Custom-depth stencil value for the highlighted actor (the
	// focused interactable). 1 is the sight's value — no other
	// system in ECHO uses custom depth yet, so there is nothing
	// to collide with; if one arrives, it must pick another value.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	int32 SightStencilValue = 1;

	// How far the sight reads living enemies, in cm (code
	// sprint 15, ECHO-CODE-15). A design value — the Python
	// directors define no sight range: 2000 cm is the
	// detection range (combat.py Detection), so the sight
	// shows exactly the enemies that could see the player.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightEnemyRangeCm = 2000.0f;

	// How far the sight reads flickers and patrol waypoints, in
	// cm (a design value — the Python defines no sight range).
	// 2500 cm is a room and a half past the enemy range, so a
	// flicker across the bodega still reads.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightHighlightRangeCm = 2500.0f;

	// The highlight budget (design values — the Python defines
	// no cap): at most MaxSightEnemyHighlights living enemies
	// carry the stencil, and at most MaxSightHighlights points
	// (flickers + waypoints, nearest first) are exposed to the
	// HUD. The budget keeps the sight readable — a room full
	// of flickers would be noise, not information.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	int32 MaxSightEnemyHighlights = 8;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	int32 MaxSightHighlights = 12;

	// Fired when the ramped intensity changes (0.01 epsilon —
	// the same throttling the HUD uses for the meters).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimelineSight")
	FOnTimelineSightIntensityChanged OnTimelineSightIntensityChanged;

	// Fired when the visible sight-point list changes. The HUD
	// polls GetVisibleSightPoints on this event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimelineSight")
	FOnSightPointsChanged OnSightPointsChanged;

	// The flickers and patrol waypoints the sight currently
	// shows, nearest first, up to MaxSightHighlights — empty
	// when the sight is off. Points, not actors: the HUD draws
	// the markers from this list.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	TArray<FEchoSightPoint> GetVisibleSightPoints() const { return VisibleSightPoints; }

	// -- Echo reveal hold (code sprint 41, ECHO-CODE-41) ------------
	// Holding Timeline Sight on a focused Echo reveals it: the
	// hold runs while the sight is held, the Echo stays the
	// interaction focus, the player stays still, and the Echo
	// stays visible in the current state; at
	// SightRevealHoldSeconds the award path records the Echo
	// (the game mode's AwardCollectible — the one writer of
	// found flags; this component never writes one). The grade
	// shift / outline behaviour above is untouched — the hold
	// is a timer on the focus, not a second visual.

	// Seconds of held sight on one Echo to complete the reveal.
	// NOT a design value: collectibles.py says the Echoes are
	// "visible only with Timeline Sight (hold 3 s)", and the
	// quest directors' sight triggers carry their own hold
	// (the Q_WORLD_ECHO quest echoes hold 2.0 s — but those
	// are quest beats, not journal awards, and the quest
	// director owns them; this hold is the journal Echoes').
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightRevealHoldSeconds = 3.0f;

	// How far the player may move from where the reveal hold
	// started before the hold cancels. Borrowed from the
	// lockpick (code sprint 15, LockpickCancelDistanceCm):
	// 25 cm is a shuffle, not a step, so any real movement
	// cancels while a breath or a camera turn does not. The
	// Python directors define no distance — the lockpick's
	// value is the in-module precedent, not a new invention.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float SightRevealCancelDistanceCm = 25.0f;

	// Fired when the reveal-hold progress changes (0.01
	// epsilon — the same throttling as the intensity).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimelineSight")
	FOnSightRevealProgressChanged OnSightRevealProgressChanged;

	// Fired when a running reveal hold is cancelled (see the
	// delegate — reason + collectible id). No completion
	// delegate: completion awards through the award path,
	// and the journal's OnCollectibleFound (id + type) is
	// the completion announcement — a second one would be a
	// duplicate "Echo found" event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimelineSight")
	FOnSightRevealCancelled OnSightRevealCancelled;

	// The reveal-hold progress, 0..1: 0 when no hold is
	// running, 1 when the hold has run SightRevealHoldSeconds.
	// The HUD polls this (AEchoHUD::GetSightRevealHoldProgress)
	// and fires its own event on a real change, so the widget
	// draws its hold ring from the HUD, like the sight
	// intensity. No widget layout lives here — the ring itself
	// is a designer step.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	float GetRevealHoldProgress() const;

	// The Echo the running hold is on, or NAME_None when no
	// hold is running. The widget reads the journal row off
	// this id to name the Echo under the hold ring.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	FName GetRevealHoldCollectibleId() const { return RevealHoldCollectibleId; }

	// True while a reveal hold is running on an Echo.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	bool IsRevealHoldActive() const { return bRevealHoldActive; }

	// Cancel a running reveal hold (reason "cancelled").
	// No-op when no hold is running. The tick cancels on its
	// own for release / unfocus / move / mantle /
	// unavailable — this is the explicit call, for level code
	// that starts a cutscene or a dialogue over a hold.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimelineSight")
	void CancelSightRevealHold();

protected:
	// The follow camera, and the post-process settings it had
	// before the sight ever ran — captured once in BeginPlay so
	// the grade can be restored exactly when the sight stops.
	UPROPERTY()
	TObjectPtr<UCameraComponent> SightCamera = nullptr;

	// The dynamic instance of SightOutlineMaterial, created once
	// on first use and kept as the camera's blendable.
	UPROPERTY()
	TObjectPtr<UMaterialInstanceDynamic> SightOutlineInstance = nullptr;

	// The actor currently carrying the custom-depth highlight,
	// or nullptr. Cleared (flags off) whenever the focus changes
	// or the sight stops.
	UPROPERTY()
	TObjectPtr<AActor> HighlightedActor = nullptr;

	// The living enemies currently carrying the custom-depth
	// highlight (code sprint 15): in range, alive, not
	// incapacitated. Cleared whenever the set changes or the
	// sight stops.
	UPROPERTY()
	TArray<TObjectPtr<AActor>> HighlightedEnemies;

	// Patrol routes the player has already read with the
	// binoculars (OnRouteSpotted): only these routes' waypoints
	// are shown as sight points. A route the player has never
	// read stays unread — the sight shows what Josh knows, not
	// the whole map.
	TSet<FName> SpottedRouteIds;

	// The sight points currently exposed to the HUD (flickers
	// + spotted-route waypoints, nearest first, capped).
	UPROPERTY()
	TArray<FEchoSightPoint> VisibleSightPoints;

	// The reveal hold's running state (code sprint 41,
	// ECHO-CODE-41): the Echo being held on, the actor it
	// sits on, how far through the 3 s the hold is, and
	// where the player stood when the hold started (the
	// moved-cancellation baseline, the lockpick's shape).
	// All four reset together when the hold ends, completes,
	// or cancels — never one without the others.
	UPROPERTY()
	TObjectPtr<AActor> RevealHoldTarget = nullptr;

	FName RevealHoldCollectibleId = NAME_None;
	float RevealHoldElapsed = 0.0f;
	FVector RevealHoldStartLocation = FVector::ZeroVector;
	bool bRevealHoldActive = false;
	float LastBroadcastRevealProgress = 0.0f;

	// The anchor the player is in right now (the time-travel
	// manager's CurrentAnchorId, NAME_None in the present).
	// Flickers are per-anchor, so this decides which of the
	// 125 generated points can show.
	FName GetCurrentAnchorId() const;

	// The game mode, or nullptr with no world / the template
	// game mode. The hold reads the award path and the
	// journal's gates through it; with no game mode there is
	// no hold to run (a test level still shows the sight).
	AEchoGameMode* FindEchoGameMode() const;

	// Advance the Echo reveal hold one tick (code sprint 41):
	// start it when the sight is held on a focused, unfound,
	// currently-visible Echo; advance it while the sight
	// stays held, the focus stays on that Echo, and the
	// player stays still; complete it at
	// SightRevealHoldSeconds (the award path records the
	// Echo); cancel it on release / unfocus / move / mantle /
	// unavailable. A hold that ends because the Echo was
	// awarded by another path mid-hold ends silently (the
	// found event already fired). Called from TickComponent
	// after UpdateSight, so the focus the hold reads is the
	// one UpdateHighlight just settled.
	void UpdateRevealHold(float DeltaTime);

	// The hold ran its 3 s: clear the hold state, then award
	// the Echo through the game mode's award path (the one
	// writer of found flags). The award is idempotent — an
	// already-found Echo refuses — and enforces the state
	// gate, so a race between the tick's availability check
	// and the award can only refuse, never double-award.
	// The journal's OnCollectibleFound is the completion
	// announcement; there is no second event here.
	void CompleteRevealHold();

	// Cancel a running hold with a reason (see the
	// FOnSightRevealCancelled delegate). No-op when no hold
	// is running. The progress goes to 0 first (the widget
	// clears its ring), then the reason broadcasts.
	void CancelRevealHoldWithReason(FName Reason);

	// Clear the hold state without broadcasting a cancel
	// reason: the progress still goes to 0 (the widget clears
	// its ring either way, and the HUD polls the value), but
	// no OnSightRevealCancelled fires — the silent end (the
	// Echo was awarded by another path mid-hold, or the
	// component is ending play).
	void ClearRevealHold();

	// Broadcast the reveal progress when it really changed
	// (0.01 epsilon — the same throttling as the intensity).
	void BroadcastRevealProgress(float Progress);

	// Ramp one tick toward the target (1 when active, 0 when
	// not), then apply the grade + highlight at the new value.
	void UpdateSight(float DeltaTime);

	// Drive the camera's PostProcessSettings from the intensity:
	// lerp each value from the captured base to the sight target,
	// with the override flags on while the intensity is above 0.
	// At intensity 0 the base settings are restored and the
	// overrides cleared, so the camera is exactly as it was.
	void ApplyGrade();

	// The focused interactable gets the stencil while the sight
	// is on; anything else loses it. Called when the intensity
	// crosses 0, when the focus changes, and when the sight stops.
	void UpdateHighlight();

	// The living enemies in range get the stencil while the
	// sight is on (code sprint 15): nearest first, up to
	// MaxSightEnemyHighlights. Called every tick — cheap when
	// nothing changed (flags are only touched on a change of
	// set). Incapacitated enemies are never highlighted: a
	// knocked-out body is not a threat the sight needs to show.
	void UpdateEnemyHighlights();

	// Rebuild the visible sight-point list (code sprint 15):
	// the current anchor's flickers in range, plus the
	// waypoints of patrol routes the player has read with the
	// binoculars, nearest first, up to MaxSightHighlights.
	// Fires OnSightPointsChanged only when the list actually
	// changed.
	void UpdateSightPoints();

	// Set / clear the custom-depth flags on every primitive
	// component of one actor. Clearing on a destroyed actor is a
	// no-op (IsValid guards it).
	void SetActorHighlighted(AActor* Actor, bool bHighlighted);

	// The interaction component's focus changed: re-highlight
	// (the new focus gets the stencil when the sight is on).
	UFUNCTION()
	void HandleFocusedInteractableChanged(AActor* NewFocusedInteractable);

	// The binoculars read a patrol route: remember it, so the
	// sight can show its waypoints from now on.
	UFUNCTION()
	void HandleRouteSpotted(FName RouteId, FVector EnemyLocation);

	// The camera's base grade values, captured in BeginPlay —
	// the four scalars ApplyGrade lerps. Stored as scalars, not
	// as an FPostProcessSettings value, so this header needs no
	// post-process include; the .cpp reads the camera's struct.
	FVector4 BaseSaturation = FVector4(1.0f, 1.0f, 1.0f, 1.0f);
	float BaseFilmGrain = 0.0f;
	float BaseVignette = 0.0f;
	float BaseWhiteTemp = 6500.0f;
	bool bCapturedBaseSettings = false;

	float CurrentIntensity = 0.0f;
	bool bSightActive = false;
	float LastBroadcastIntensity = -1.0f;
};
