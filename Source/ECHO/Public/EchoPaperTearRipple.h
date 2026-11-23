// The paper-tear ripple material hook for ECHO (Unreal 5.8).
//
// ECHO-CODE-20. Code sprint 18's destruction fallback fired
// OnDestructionFallback and said the level applies the
// paper-tear ripple material or hides the prop. This class is
// the C++ hook behind that broadcast, owned by the destruction
// hook (UEchoDestruction, created in its constructor like the
// set-piece director's other subobjects): when a destruction
// event finds no geometry, the destruction hook hands the
// tagged prop to this class instead of leaving the whole job
// to the level.
//
// What this class owns:
//   - PlayRipple: drive the ripple on a prop actor. A
//     UMaterialInstanceDynamic is created from the assigned
//     ripple material and set on every material slot of every
//     mesh on the prop, then a scalar parameter ramps 0 -> 1
//     over RippleDurationSeconds (1.0 s by default, a design
//     value — the Python directors give no duration; the
//     ripple is the "time is like paper" tear, settings.py
//     RIPPLE_LOOK). OnRippleFinished broadcasts when the ramp
//     completes; the material stays at 1.0 (torn — a tear
//     does not untorn).
//   - the hide fallback: when no ripple material is assigned,
//     or the prop has no mesh to put it on, the prop is hidden
//     instead (SetActorHiddenInGame) and OnRippleHidden
//     broadcasts. That is the fallback the sprint-18 doc named
//     ("or hides the prop"), done in C++ instead of the level.
//   - one ripple at a time: a second PlayRipple while one is
//     running snaps the old one to torn (1.0, broadcast) and
//     starts the new one. Destruction events in a piece fire
//     seconds apart and the ramp is 1 s, so in practice they
//     never overlap — the rule is there so a replayed piece
//     cannot leave two ramps fighting over the timer.
//
// What it deliberately does NOT own: the ripple material
// itself (UMaterialInterface slot, null until assigned — the
// laptop creates M_RippleTear with a "RippleProgress" scalar;
// with no material the prop is hidden, the piece still plays),
// the prop (the caller hands it over — the destruction hook
// finds it by the Destruction_<PieceId> tag, a level or
// Blueprint can call PlayRipple directly with any actor), or
// the destruction itself (a prop with geometry still fractures
// through UEchoDestruction — this hook only runs on the
// fallback path, for the labels in UEchoDestruction's
// RippleLabels).

#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "EchoPaperTearRipple.generated.h"

class AActor;
class UMaterialInstanceDynamic;
class UMaterialInterface;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnPaperTearRippleFinished, FName, PieceId, FName, Label);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnPaperTearRippleHidden, FName, PieceId, FName, Label);

UCLASS(BlueprintType)
class ECHO_API UEchoPaperTearRipple : public UObject
{
	GENERATED_BODY()

public:
	// Play the paper-tear ripple on a prop actor: the ripple
	// material is applied to every material slot of every
	// mesh on the prop and its scalar ramps 0 -> 1 over
	// RippleDurationSeconds. Returns true while the ripple
	// is playing. Returns false when there is no ripple
	// material assigned or the prop has no mesh — in both
	// cases the prop is hidden instead and OnRippleHidden
	// broadcasts, so the piece still plays. A ripple already
	// playing is snapped to torn first (its finish
	// broadcasts), then the new one starts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Ripple")
	bool PlayRipple(AActor* Prop, FName PieceId, FName Label);

	// True while a ripple is ramping.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Ripple")
	bool IsRippling() const { return bRippling; }

	// True when a ripple material is assigned.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Ripple")
	bool HasRippleMaterial() const { return RippleMaterial != nullptr; }

	// Fired when a ripple ramp completes (the material is at
	// 1.0, torn): the piece and the event label.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Ripple")
	FOnPaperTearRippleFinished OnRippleFinished;

	// Fired when a prop is hidden instead of rippling (no
	// material assigned, or no mesh to put it on): the piece
	// and the event label.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Ripple")
	FOnPaperTearRippleHidden OnRippleHidden;

	// The paper-tear ripple material, assigned in the editor.
	// Null until assigned — a ripple with no material hides
	// the prop instead, and the log says so.
	//
	// What the designer must build (on the set-piece
	// director, field Destruction -> PaperTearRipple ->
	// RippleMaterial):
	//   M_RippleTear — a material with a scalar parameter
	//   named RippleParameterName (default "RippleProgress"):
	//   0 is the intact prop, 1 is fully torn (the paper-tear
	//   look from settings.py RIPPLE_LOOK — torn edges, ash,
	//   the tear spreading from the ring / the track). The
	//   material is applied to every slot of every mesh on the
	//   prop, so build it as a full replacement, not an overlay.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Ripple")
	TObjectPtr<UMaterialInterface> RippleMaterial = nullptr;

	// The scalar parameter the ramp drives on the ripple
	// material. The material must expose a parameter with
	// exactly this name. The default is "RippleProgress".
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Ripple")
	FName RippleParameterName = FName(TEXT("RippleProgress"));

	// Seconds for the 0 -> 1 ramp. A design value (1.0 s) —
	// the Python directors give no duration for the tear.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Ripple")
	float RippleDurationSeconds = 1.0f;

private:
	// One timer step: advance the ramp and set the scalar on
	// every live instance. Finishes (and broadcasts) at 1.0.
	UFUNCTION()
	void AdvanceRipple();

	// Snap the running ripple to torn (1.0 on every
	// instance), stop the timer, broadcast OnRippleFinished,
	// and clear the active state. Called when the ramp
	// completes and when a new ripple supersedes the old one.
	void FinishRipple();

	// Hide a prop that cannot ripple (no material, or no
	// mesh). The piece still plays; the prop is simply gone.
	void HideProp(AActor* Prop);

	// True while a ripple is ramping.
	bool bRippling = false;

	// Seconds elapsed in the running ramp.
	float RippleElapsedSeconds = 0.0f;

	// The piece and label of the running ripple (for the
	// finish broadcast).
	FName RipplePieceId = NAME_None;
	FName RippleLabel = NAME_None;

	// The material instances the running ramp drives (one per
	// mesh component on the prop). The meshes hold their own
	// references through SetMaterial, so clearing this array
	// does not destroy the torn look.
	TArray<TObjectPtr<UMaterialInstanceDynamic>> RippleInstances;

	// The ramp timer.
	FTimerHandle RippleTimerHandle;
};
