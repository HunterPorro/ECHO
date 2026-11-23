// Timeline Sight visual effect — implementation.

#include "EchoTimelineSightEffect.h"
#include "EchoCharacter.h"
#include "EchoInteractionComponent.h"
#include "Camera/CameraComponent.h"
#include "Components/PrimitiveComponent.h"
#include "Engine/World.h"
#include "Materials/MaterialInstanceDynamic.h"

UEchoTimelineSightEffect::UEchoTimelineSightEffect()
{
	PrimaryComponentTick.bCanEverTick = true;
}

void UEchoTimelineSightEffect::BeginPlay()
{
	Super::BeginPlay();

	// The camera is the character's follow camera. The grade is
	// driven on it directly (its PostProcessSettings are applied
	// by the renderer — no asset needed for the grade shift).
	AEchoCharacter* Character = Cast<AEchoCharacter>(GetOwner());
	if (Character)
	{
		SightCamera = Character->FollowCamera;

		// Re-highlight when the focus moves while the sight is on.
		// AddDynamic does not dedupe, but BeginPlay runs once per
		// component, so this binds exactly once.
		if (Character->InteractionComponent)
		{
			Character->InteractionComponent->OnFocusedInteractableChanged.AddDynamic(
				this, &UEchoTimelineSightEffect::HandleFocusedInteractableChanged);
		}
	}

	if (SightCamera)
	{
		// Capture the base grade so ApplyGrade can restore it
		// exactly when the sight stops. ColorSaturation is an
		// FVector4 (RGB + alpha); the alpha stays 1.
		BaseSaturation = SightCamera->PostProcessSettings.ColorSaturation;
		BaseFilmGrain = SightCamera->PostProcessSettings.FilmGrainIntensity;
		BaseVignette = SightCamera->PostProcessSettings.VignetteIntensity;
		BaseWhiteTemp = SightCamera->PostProcessSettings.WhiteTemp;
		bCapturedBaseSettings = true;
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoTimelineSightEffect: no follow camera — the sight grade will not render."));
	}
}

void UEchoTimelineSightEffect::EndPlay(const EEndPlayReason::Type EndPlayReason)
{
	// Leave nothing highlighted and the camera ungraded when this
	// component goes away (level travel, pawn destroy).
	SetActorHighlighted(HighlightedActor, false);
	HighlightedActor = nullptr;
	if (SightCamera && bCapturedBaseSettings)
	{
		SightCamera->PostProcessSettings.ColorSaturation = BaseSaturation;
		SightCamera->PostProcessSettings.FilmGrainIntensity = BaseFilmGrain;
		SightCamera->PostProcessSettings.VignetteIntensity = BaseVignette;
		SightCamera->PostProcessSettings.WhiteTemp = BaseWhiteTemp;
		SightCamera->PostProcessSettings.bOverride_ColorSaturation = false;
		SightCamera->PostProcessSettings.bOverride_FilmGrainIntensity = false;
		SightCamera->PostProcessSettings.bOverride_VignetteIntensity = false;
		SightCamera->PostProcessSettings.bOverride_WhiteTemp = false;
	}
	Super::EndPlay(EndPlayReason);
}

void UEchoTimelineSightEffect::TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);
	UpdateSight(DeltaTime);
}

void UEchoTimelineSightEffect::SetSightActive(bool bActive)
{
	if (bActive == bSightActive)
	{
		return;
	}
	bSightActive = bActive;

	// The highlight follows the state immediately (the grade
	// ramps); when the sight stops the stencil comes off now,
	// not after the 0.3 s fade — a stopped sight shows nothing.
	if (!bSightActive)
	{
		UpdateHighlight();
	}
	else
	{
		UpdateHighlight();
	}
}

void UEchoTimelineSightEffect::UpdateSight(float DeltaTime)
{
	const float Target = bSightActive ? 1.0f : 0.0f;
	if (FMath::IsNearlyEqual(CurrentIntensity, Target, 0.001f))
	{
		CurrentIntensity = Target;
	}
	else if (SightRampSeconds > 0.0f)
	{
		const float Step = DeltaTime / SightRampSeconds;
		CurrentIntensity = FMath::Clamp(
			CurrentIntensity + (Target > CurrentIntensity ? Step : -Step), 0.0f, 1.0f);
	}
	else
	{
		CurrentIntensity = Target;
	}

	ApplyGrade();

	// The highlight is re-checked every tick, not just on focus
	// change: the focused actor can be destroyed, or the sight
	// can ramp up under an existing focus. UpdateHighlight is
	// cheap when nothing changed (it only touches flags on a
	// change of actor).
	UpdateHighlight();

	if (!FMath::IsNearlyEqual(CurrentIntensity, LastBroadcastIntensity, 0.01f))
	{
		LastBroadcastIntensity = CurrentIntensity;
		OnTimelineSightIntensityChanged.Broadcast(CurrentIntensity);
	}
}

void UEchoTimelineSightEffect::ApplyGrade()
{
	if (!SightCamera || !bCapturedBaseSettings)
	{
		return;
	}

	if (CurrentIntensity <= 0.0f)
	{
		// Fully off: restore the base grade exactly and clear
		// the overrides, so the camera is as it was before the
		// sight ever ran (a level's own palette grade is not
		// left half-applied).
		SightCamera->PostProcessSettings.ColorSaturation = BaseSaturation;
		SightCamera->PostProcessSettings.FilmGrainIntensity = BaseFilmGrain;
		SightCamera->PostProcessSettings.VignetteIntensity = BaseVignette;
		SightCamera->PostProcessSettings.WhiteTemp = BaseWhiteTemp;
		SightCamera->PostProcessSettings.bOverride_ColorSaturation = false;
		SightCamera->PostProcessSettings.bOverride_FilmGrainIntensity = false;
		SightCamera->PostProcessSettings.bOverride_VignetteIntensity = false;
		SightCamera->PostProcessSettings.bOverride_WhiteTemp = false;
		return;
	}

	// On: lerp each value from the captured base to the sight
	// target, scaled by the ramped intensity. The saturation
	// alpha stays 1 — only the RGB desaturates.
	const float T = CurrentIntensity;
	FVector4 Saturation = BaseSaturation;
	Saturation.X = FMath::Lerp(BaseSaturation.X, SightSaturation, T);
	Saturation.Y = FMath::Lerp(BaseSaturation.Y, SightSaturation, T);
	Saturation.Z = FMath::Lerp(BaseSaturation.Z, SightSaturation, T);
	SightCamera->PostProcessSettings.ColorSaturation = Saturation;
	SightCamera->PostProcessSettings.FilmGrainIntensity =
		FMath::Lerp(BaseFilmGrain, SightFilmGrain, T);
	SightCamera->PostProcessSettings.VignetteIntensity =
		FMath::Lerp(BaseVignette, SightVignette, T);
	SightCamera->PostProcessSettings.WhiteTemp =
		FMath::Lerp(BaseWhiteTemp, SightWhiteTemp, T);
	SightCamera->PostProcessSettings.bOverride_ColorSaturation = true;
	SightCamera->PostProcessSettings.bOverride_FilmGrainIntensity = true;
	SightCamera->PostProcessSettings.bOverride_VignetteIntensity = true;
	SightCamera->PostProcessSettings.bOverride_WhiteTemp = true;

	// The outline material, when one is assigned: created once,
	// added to the camera's blendables once, and driven by the
	// same intensity. At 0 the material must pass the scene
	// through unchanged (see the header) — it is never removed,
	// so there is no one-frame pop on stop.
	if (SightOutlineMaterial)
	{
		if (!SightOutlineInstance)
		{
			SightOutlineInstance = UMaterialInstanceDynamic::Create(SightOutlineMaterial, this);
			if (SightOutlineInstance)
			{
				SightCamera->AddOrUpdateBlendable(SightOutlineInstance);
			}
		}
		if (SightOutlineInstance)
		{
			SightOutlineInstance->SetScalarParameterValue(TEXT("SightIntensity"), CurrentIntensity);
		}
	}
}

void UEchoTimelineSightEffect::UpdateHighlight()
{
	// The highlighted actor is the focused interactable while
	// the sight is on; nothing when it is off or unfocused.
	AActor* Wanted = nullptr;
	if (bSightActive && CurrentIntensity > 0.0f)
	{
		if (AEchoCharacter* Character = Cast<AEchoCharacter>(GetOwner()))
		{
			if (Character->InteractionComponent)
			{
				Wanted = Character->InteractionComponent->GetFocusedInteractable();
			}
		}
	}

	if (Wanted == HighlightedActor)
	{
		return;
	}
	SetActorHighlighted(HighlightedActor, false);
	HighlightedActor = Wanted;
	SetActorHighlighted(HighlightedActor, true);
}

void UEchoTimelineSightEffect::SetActorHighlighted(AActor* Actor, bool bHighlighted)
{
	if (!IsValid(Actor))
	{
		return;
	}
	TArray<UPrimitiveComponent*> Primitives;
	Actor->GetComponents<UPrimitiveComponent>(Primitives);
	for (UPrimitiveComponent* Primitive : Primitives)
	{
		if (!IsValid(Primitive))
		{
			continue;
		}
		Primitive->SetRenderCustomDepth(bHighlighted);
		if (bHighlighted)
		{
			Primitive->SetCustomDepthStencilValue(SightStencilValue);
		}
	}
}

void UEchoTimelineSightEffect::HandleFocusedInteractableChanged(AActor* NewFocusedInteractable)
{
	// The focus moved: the new focus gets the stencil when the
	// sight is on, the old one loses it. UpdateHighlight does
	// the comparison — this handler just triggers it.
	(void)NewFocusedInteractable;
	UpdateHighlight();
}
