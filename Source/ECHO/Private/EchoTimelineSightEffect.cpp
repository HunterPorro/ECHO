// Timeline Sight visual effect — implementation.

#include "EchoTimelineSightEffect.h"
#include "EchoCharacter.h"
#include "EchoCombatComponent.h"
#include "EchoEncounterDirector.h"
#include "EchoFlickerData.h"
#include "EchoGameMode.h"
#include "EchoInteractionComponent.h"
#include "EchoPatrolData.h"
#include "TimeTravelManager.h"
#include "Camera/CameraComponent.h"
#include "Components/PrimitiveComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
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

		// Remember patrol routes the player reads with the
		// binoculars, so the sight can show their waypoints
		// (code sprint 15). Same once-per-BeginPlay binding.
		if (Character->CombatComponent)
		{
			Character->CombatComponent->OnRouteSpotted.AddDynamic(
				this, &UEchoTimelineSightEffect::HandleRouteSpotted);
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
	for (AActor* Enemy : HighlightedEnemies)
	{
		SetActorHighlighted(Enemy, false);
	}
	HighlightedEnemies.Empty();
	VisibleSightPoints.Empty();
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

	// The wider set (code sprint 15): living enemies in range
	// get the stencil, and the flicker / waypoint points are
	// rebuilt for the HUD. Both are cheap when the sight is off
	// (they clear and return) and when nothing changed.
	UpdateEnemyHighlights();
	UpdateSightPoints();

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

void UEchoTimelineSightEffect::HandleRouteSpotted(FName RouteId, FVector EnemyLocation)
{
	// The binoculars read a patrol route: from now on the sight
	// shows its waypoints (UpdateSightPoints reads this set).
	// The enemy's location is not needed here — the route is
	// the read, not the enemy — but the delegate carries it, so
	// it is named and unused.
	(void)EnemyLocation;
	if (RouteId != NAME_None)
	{
		SpottedRouteIds.Add(RouteId);
	}
}

FName UEchoTimelineSightEffect::GetCurrentAnchorId() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return NAME_None;
	}
	AEchoGameMode* GameMode = World->GetAuthGameMode<AEchoGameMode>();
	if (!GameMode)
	{
		return NAME_None;
	}
	ATimeTravelManager* Manager = GameMode->GetTimeTravelManager();
	if (!Manager)
	{
		return NAME_None;
	}
	return Manager->CurrentAnchorId;
}

void UEchoTimelineSightEffect::UpdateEnemyHighlights()
{
	// The wanted set: living, non-incapacitated enemies with a
	// spawned actor, within SightEnemyRangeCm of the player,
	// nearest first, up to MaxSightEnemyHighlights. Nothing
	// when the sight is off or still ramping up from 0.
	TArray<AActor*> Wanted;
	if (bSightActive && CurrentIntensity > 0.0f)
	{
		AActor* Owner = GetOwner();
		UWorld* World = GetWorld();
		if (Owner && World)
		{
			const FVector PlayerLocation = Owner->GetActorLocation();
			struct FEnemyCandidate
			{
				AActor* Actor;
				float DistSq;
			};
			TArray<FEnemyCandidate> Candidates;
			for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
			{
				AEchoEncounterDirector* Director = *It;
				if (!Director)
				{
					continue;
				}
				for (const FEchoEnemyState& Enemy : Director->Enemies)
				{
					if (!Enemy.bAlive || Enemy.bIncapacitated)
					{
						continue;
					}
					AActor* EnemyActor = Enemy.SpawnedActor;
					if (!IsValid(EnemyActor))
					{
						continue;
					}
					const float DistSq = FVector::DistSquared(
						PlayerLocation, EnemyActor->GetActorLocation());
					if (DistSq <= SightEnemyRangeCm * SightEnemyRangeCm)
					{
						Candidates.Add({EnemyActor, DistSq});
					}
				}
			}
			Candidates.Sort([](const FEnemyCandidate& A, const FEnemyCandidate& B)
			{
				return A.DistSq < B.DistSq;
			});
			const int32 Cap = FMath::Max(0, MaxSightEnemyHighlights);
			for (int32 i = 0; i < Candidates.Num() && Wanted.Num() < Cap; ++i)
			{
				Wanted.Add(Candidates[i].Actor);
			}
		}
	}

	// Diff against the current set: only touch flags on a
	// change, the same way UpdateHighlight does for the focus.
	for (AActor* Enemy : HighlightedEnemies)
	{
		if (!Wanted.Contains(Enemy))
		{
			SetActorHighlighted(Enemy, false);
		}
	}
	for (AActor* Enemy : Wanted)
	{
		if (!HighlightedEnemies.Contains(Enemy))
		{
			SetActorHighlighted(Enemy, true);
		}
	}
	HighlightedEnemies.Empty();
	for (AActor* Enemy : Wanted)
	{
		HighlightedEnemies.Add(Enemy);
	}
}

void UEchoTimelineSightEffect::UpdateSightPoints()
{
	// The wanted list: the current anchor's flickers in range,
	// plus the waypoints of patrol routes the player has read
	// with the binoculars, nearest first, up to
	// MaxSightHighlights. Empty when the sight is off.
	TArray<FEchoSightPoint> Wanted;
	if (bSightActive && CurrentIntensity > 0.0f)
	{
		AActor* Owner = GetOwner();
		if (Owner)
		{
			const FVector PlayerLocation = Owner->GetActorLocation();
			const float RangeSq = SightHighlightRangeCm * SightHighlightRangeCm;

			// Flickers: the 125 generated points, filtered to
			// the anchor the player is in. In the present
			// (NAME_None) there are no flickers — the present
			// has not leaked yet.
			const FName AnchorId = GetCurrentAnchorId();
			if (AnchorId != NAME_None)
			{
				for (const FEchoFlickerPoint& Flicker :
					FEchoFlickerData::FindFlickersForAnchor(AnchorId))
				{
					if (FVector::DistSquared(PlayerLocation, Flicker.Location) <= RangeSq)
					{
						FEchoSightPoint Point;
						Point.Kind = FName(TEXT("flicker"));
						Point.Id = Flicker.TriggerId;
						Point.Location = Flicker.Location;
						Point.Label = Flicker.Label;
						Wanted.Add(Point);
					}
				}
			}

			// Waypoints: only routes the player has read.
			// Waypoints are in the same map frame as the
			// patrol routes the component already walks.
			for (const FName& RouteId : SpottedRouteIds)
			{
				const FEchoPatrolRoute* Route = FEchoPatrolData::FindPatrolRoute(RouteId);
				if (!Route)
				{
					continue;
				}
				for (int32 i = 0; i < Route->Waypoints.Num(); ++i)
				{
					const FVector& Waypoint = Route->Waypoints[i];
					if (FVector::DistSquared(PlayerLocation, Waypoint) <= RangeSq)
					{
						FEchoSightPoint Point;
						Point.Kind = FName(TEXT("waypoint"));
						Point.Id = FName(*FString::Printf(TEXT("%s_%d"),
							*RouteId.ToString(), i));
						Point.Location = Waypoint;
						Point.Label = FString::Printf(TEXT("Patrol route %s — waypoint %d"),
							*RouteId.ToString(), i + 1);
						Wanted.Add(Point);
					}
				}
			}

			Wanted.Sort([&PlayerLocation](const FEchoSightPoint& A, const FEchoSightPoint& B)
			{
				return FVector::DistSquared(PlayerLocation, A.Location) <
					FVector::DistSquared(PlayerLocation, B.Location);
			});
			const int32 Cap = FMath::Max(0, MaxSightHighlights);
			while (Wanted.Num() > Cap)
			{
				Wanted.RemoveAt(Wanted.Num() - 1);
			}
		}
	}

	// Broadcast only on a real change (same ids, same order,
	// same count = same list).
	bool bChanged = Wanted.Num() != VisibleSightPoints.Num();
	if (!bChanged)
	{
		for (int32 i = 0; i < Wanted.Num(); ++i)
		{
			if (Wanted[i].Id != VisibleSightPoints[i].Id ||
				Wanted[i].Kind != VisibleSightPoints[i].Kind)
			{
				bChanged = true;
				break;
			}
		}
	}
	if (bChanged)
	{
		VisibleSightPoints = Wanted;
		OnSightPointsChanged.Broadcast();
	}
}
