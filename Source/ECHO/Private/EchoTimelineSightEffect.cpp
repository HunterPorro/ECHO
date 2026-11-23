// Timeline Sight visual effect — implementation.

#include "EchoTimelineSightEffect.h"
#include "EchoCharacter.h"
#include "EchoCollectibleInteractable.h"
#include "EchoCollectiblesData.h"
#include "EchoCollectiblesJournal.h"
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
	// The hold dies with the component: clear it silently (no
	// cancel reason — the listeners are going away too). The
	// progress still goes to 0 through ClearRevealHold, so a
	// live HUD clears its ring; the HUD reads the progress
	// through the character, which is going away with it.
	ClearRevealHold();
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
	// The reveal hold runs after the sight update, so the focus
	// it reads is the one UpdateHighlight just settled — a focus
	// change and a hold tick never disagree for a frame.
	UpdateRevealHold(DeltaTime);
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
		// Releasing the sight cancels a running reveal hold
		// now, not on the next tick — the player let go, the
		// hold is over ("released"). The tick's !bSightActive
		// check is the backstop, for a hold started the same
		// frame the sight stops.
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("released")));
		}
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

// -- Echo reveal hold (code sprint 41, ECHO-CODE-41) --------------------
// The Python rules mirrored here, exactly:
//   - collectibles.py: an Echo is "visible only with Timeline
//     Sight (hold 3 s)". find_echo / find_historic_echo /
//     find_deepen4_echo / find_detail4_echo all check the same
//     two things, in the same order: already-found first, then
//     the current state in the entry's VisibleStates — and
//     record "echo_<id>".
//   - quest_runtime.py's sight tick: the hold accumulates while
//     the player is on the trigger and RESETS (not pauses) when
//     they leave it; a sight hold adds headache equal to its
//     duration on completion. The C++ hold resets on cancel
//     the same way — but it adds NO headache on completion:
//     the character already drains 2/s continuously while the
//     sight is held (code sprint 6), so a 3 s hold costs ~6
//     through the drain, and a +3 completion charge on top
//     would double-count the same hold.
//   - The award itself is never done here: the game mode's
//     AwardCollectible is the one writer of found flags, and
//     it enforces the state half (find_echo's rule, read
//     through the journal's IsCollectibleAvailableNow) and
//     the idempotency (an already-found Echo refuses). This
//     component only decides WHEN the sight has been held
//     long enough, and hands the id over.

float UEchoTimelineSightEffect::GetRevealHoldProgress() const
{
	if (!bRevealHoldActive)
	{
		return 0.0f;
	}
	// A 0 / negative duration completes on the next tick
	// (the divisor guard keeps this from dividing by zero);
	// a designer sets 3.0 s, the Python value.
	const float Need = FMath::Max(SightRevealHoldSeconds, 0.001f);
	return FMath::Clamp(RevealHoldElapsed / Need, 0.0f, 1.0f);
}

void UEchoTimelineSightEffect::CancelSightRevealHold()
{
	CancelRevealHoldWithReason(FName(TEXT("cancelled")));
}

AEchoGameMode* UEchoTimelineSightEffect::FindEchoGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return World->GetAuthGameMode<AEchoGameMode>();
}

void UEchoTimelineSightEffect::UpdateRevealHold(float DeltaTime)
{
	AEchoCharacter* Character = Cast<AEchoCharacter>(GetOwner());
	if (!Character)
	{
		// No character, no hold: clear silently (nothing to
		// cancel — there is no player holding anything).
		if (bRevealHoldActive)
		{
			ClearRevealHold();
		}
		return;
	}

	// The hold's target was awarded by another path mid-hold
	// (an Interact press awards through the same award path):
	// the hold ends silently, first, before any focus check
	// — the focus has already dropped (a found collectible
	// stops being focusable), and a "cancelled" reason for an
	// Echo that WAS found would be wrong. The found event
	// already fired; there is nothing to announce.
	AEchoGameMode* GameMode = FindEchoGameMode();
	if (bRevealHoldActive && GameMode &&
		GameMode->IsCollectibleFound(RevealHoldCollectibleId))
	{
		ClearRevealHold();
		return;
	}

	// Sight released: the hold is over ("released"). The
	// SetSightActive(false) call cancels immediately; this is
	// the backstop for a hold started the same frame.
	if (!bSightActive)
	{
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("released")));
		}
		return;
	}

	// A vault cancels the hold (the lockpick's mantle rule):
	// a vault moves the player by definition.
	if (Character->bIsMantling)
	{
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("mantle")));
		}
		return;
	}

	// Moved: further than SightRevealCancelDistanceCm from
	// where the hold started (the lockpick's moved rule — 3D,
	// so a drop off a ledge counts, and 25 cm is a shuffle,
	// not a step).
	if (bRevealHoldActive &&
		FVector::Dist(Character->GetActorLocation(), RevealHoldStartLocation) >
			SightRevealCancelDistanceCm)
	{
		CancelRevealHoldWithReason(FName(TEXT("moved")));
		return;
	}

	// The focused Echo: the interaction component's focus,
	// carrying a collectible id. Looking away, or the Echo
	// leaving the interaction range (220 cm — the focus
	// drops either way), both land here as "unfocused":
	// the lockpick uses the same one reason for the same
	// observable, and the sight's own 2000 / 2500 cm ranges
	// are for enemy / flicker highlights, not the hold.
	AActor* Focused = nullptr;
	if (Character->InteractionComponent)
	{
		Focused = Character->InteractionComponent->GetFocusedInteractable();
	}
	if (!IsValid(Focused) || !Focused->Implements<UEchoCollectibleInteractable>())
	{
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("unfocused")));
		}
		return;
	}
	const FName FocusedId = IEchoCollectibleInteractable::Execute_GetCollectibleId(Focused);
	if (FocusedId.IsNone())
	{
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("unfocused")));
		}
		return;
	}

	// Only Echoes reveal on a sight hold. A Ledger page, a
	// journal, a field note, or a conversation is read /
	// talked to through Interact — holding the sight on one
	// starts no hold, and a focus that moved from an Echo to
	// one of those cancels the old hold ("unfocused": the
	// player looked at something else).
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(FocusedId);
	if (!Spec || Spec->Type != EEchoCollectibleType::Echo)
	{
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("unfocused")));
		}
		return;
	}

	// A different Echo took the focus: the old hold is over
	// (looked away from the first Echo).
	if (bRevealHoldActive &&
		(Focused != RevealHoldTarget || FocusedId != RevealHoldCollectibleId))
	{
		CancelRevealHoldWithReason(FName(TEXT("unfocused")));
		return;
	}

	// No game mode (a test level on the template game mode)
	// or no journal: there is no award path and no state
	// gate to read, so no hold starts — the sight still
	// works, there is just nothing to reveal into. A hold
	// already running when the game mode goes away ends
	// silently (level travel destroys this component
	// anyway).
	if (!GameMode)
	{
		if (bRevealHoldActive)
		{
			ClearRevealHold();
		}
		return;
	}
	UEchoCollectiblesJournal* Journal = GameMode->GetCollectiblesJournal();
	if (!Journal)
	{
		if (bRevealHoldActive)
		{
			ClearRevealHold();
		}
		return;
	}

	// Already found: the backstop for an Echo that was
	// awarded between the top-of-tick check and here (the
	// top check is the normal path; this one covers a
	// same-tick award). Silent, like the top check.
	if (GameMode->IsCollectibleFound(FocusedId))
	{
		if (bRevealHoldActive)
		{
			ClearRevealHold();
		}
		return;
	}

	// State gate, every tick: the Echo must be visible in
	// the current timeline state (find_echo's rule, read
	// through the journal's IsCollectibleAvailableNow — the
	// same gate the award path enforces on completion). A
	// timeline shift mid-hold cancels ("unavailable") rather
	// than running out a hold the award would refuse.
	if (!Journal->IsCollectibleAvailableNow(FocusedId))
	{
		if (bRevealHoldActive)
		{
			CancelRevealHoldWithReason(FName(TEXT("unavailable")));
		}
		return;
	}

	// Start the hold on first sight of this Echo.
	if (!bRevealHoldActive)
	{
		bRevealHoldActive = true;
		RevealHoldTarget = Focused;
		RevealHoldCollectibleId = FocusedId;
		RevealHoldStartLocation = Character->GetActorLocation();
		RevealHoldElapsed = 0.0f;
	}

	// Advance. The hold resets on cancel, never pauses — the
	// Python sight tick pops the hold when the player leaves
	// the trigger, so a half-hold earns nothing.
	RevealHoldElapsed += DeltaTime;
	const float Progress = GetRevealHoldProgress();
	if (Progress >= 1.0f)
	{
		CompleteRevealHold();
		return;
	}
	BroadcastRevealProgress(Progress);
}

void UEchoTimelineSightEffect::CompleteRevealHold()
{
	const FName CompletedId = RevealHoldCollectibleId;
	ClearRevealHold();

	// The award path is the one writer of found flags — the
	// hold hands the id over and never touches the save
	// itself. It enforces the state gate and the idempotency
	// a final time, so a race between the tick's
	// availability check and this call can only refuse,
	// never double-award. The journal's OnCollectibleFound
	// (id + type) is the completion announcement.
	AEchoGameMode* GameMode = FindEchoGameMode();
	if (!GameMode)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoTimelineSightEffect: the reveal hold on '%s' completed with no game mode — nothing was awarded."),
			*CompletedId.ToString());
		return;
	}
	if (GameMode->AwardCollectible(CompletedId))
	{
		UE_LOG(LogTemp, Log,
			TEXT("UEchoTimelineSightEffect: Timeline Sight revealed Echo '%s'."),
			*CompletedId.ToString());
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoTimelineSightEffect: the reveal hold on '%s' completed but the award was refused (state gate or already found)."),
			*CompletedId.ToString());
	}
}

void UEchoTimelineSightEffect::CancelRevealHoldWithReason(FName Reason)
{
	if (!bRevealHoldActive)
	{
		return;
	}
	const FName CancelledId = RevealHoldCollectibleId;
	// Progress to 0 first (the widget clears its ring), then
	// the reason — the same order as the lockpick, which
	// clears its timer before broadcasting.
	ClearRevealHold();
	OnSightRevealCancelled.Broadcast(Reason, CancelledId);
}

void UEchoTimelineSightEffect::ClearRevealHold()
{
	bRevealHoldActive = false;
	RevealHoldTarget = nullptr;
	RevealHoldCollectibleId = NAME_None;
	RevealHoldElapsed = 0.0f;
	RevealHoldStartLocation = FVector::ZeroVector;
	BroadcastRevealProgress(0.0f);
}

void UEchoTimelineSightEffect::BroadcastRevealProgress(float Progress)
{
	if (!FMath::IsNearlyEqual(Progress, LastBroadcastRevealProgress, 0.01f))
	{
		LastBroadcastRevealProgress = Progress;
		OnSightRevealProgressChanged.Broadcast(Progress);
	}
}
