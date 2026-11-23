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
// What it deliberately does NOT do: highlight enemies, patrol
// routes, or anchor flickers. The fiction says the sight shows
// "the room, before the night it ends" — the focused interactable
// is the concrete, defensible scope in C++; a wider highlight set
// is a follow-up, not invented here. It also does not touch the
// headache meter (the character's UpdateTimelineSight owns the
// 2/s drain) or movement speed (TimelineSightSpeedMultiplier).

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoTimelineSightEffect.generated.h"

class AEchoCharacter;
class UCameraComponent;
class UMaterialInstanceDynamic;
class UMaterialInterface;

// Fired when the sight intensity changes (the ramp, not just
// on/off): the HUD polls this value the same way it polls the
// meters, so the widget can fade its own highlight with it.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTimelineSightIntensityChanged, float, Intensity);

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

	// Fired when the ramped intensity changes (0.01 epsilon —
	// the same throttling the HUD uses for the meters).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimelineSight")
	FOnTimelineSightIntensityChanged OnTimelineSightIntensityChanged;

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

	// Set / clear the custom-depth flags on every primitive
	// component of one actor. Clearing on a destroyed actor is a
	// no-op (IsValid guards it).
	void SetActorHighlighted(AActor* Actor, bool bHighlighted);

	// The interaction component's focus changed: re-highlight
	// (the new focus gets the stencil when the sight is on).
	UFUNCTION()
	void HandleFocusedInteractableChanged(AActor* NewFocusedInteractable);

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
