// Interaction component — implementation.

#include "EchoInteractionComponent.h"
#include "EchoCollectibleInteractable.h"
#include "EchoGameMode.h"
#include "EchoInteractableInterface.h"
#include "EchoCharacter.h"
#include "Engine/World.h"

UEchoInteractionComponent::UEchoInteractionComponent()
{
	PrimaryComponentTick.bCanEverTick = true;
	PrimaryComponentTick.bStartWithTickEnabled = true;
}

void UEchoInteractionComponent::BeginPlay()
{
	Super::BeginPlay();
	ScanForInteractables();
}

void UEchoInteractionComponent::TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);

	TimeSinceScan += DeltaTime;
	if (TimeSinceScan >= ScanInterval)
	{
		TimeSinceScan = 0.0f;
		ScanForInteractables();
	}
}

void UEchoInteractionComponent::ScanForInteractables()
{
	AActor* Owner = GetOwner();
	UWorld* World = GetWorld();
	if (!Owner || !World)
	{
		return;
	}

	AEchoCharacter* Character = Cast<AEchoCharacter>(Owner);
	const FVector OwnerLocation = Owner->GetActorLocation();

	TArray<FOverlapResult> Overlaps;
	const FCollisionShape Sphere = FCollisionShape::MakeSphere(InteractionRadius);
	// All object types, then filter by interface: interactables need
	// no special collision channel, only collision enabled.
	World->OverlapMultiByObjectType(
		Overlaps,
		OwnerLocation,
		FQuat::Identity,
		FCollisionObjectQueryParams::AllObjects,
		Sphere
	);

	AActor* Nearest = nullptr;
	float NearestDistanceSq = TNumericLimits<float>::Max();

	for (const FOverlapResult& Overlap : Overlaps)
	{
		AActor* Candidate = Overlap.GetActor();
		if (!Candidate || Candidate == Owner)
		{
			continue;
		}
		if (!Candidate->Implements<UEchoInteractable>())
		{
			continue;
		}
		if (!IEchoInteractable::Execute_CanInteract(Candidate, Character))
		{
			continue;
		}
		const float DistanceSq = FVector::DistSquared(Candidate->GetActorLocation(), OwnerLocation);
		if (DistanceSq < NearestDistanceSq)
		{
			NearestDistanceSq = DistanceSq;
			Nearest = Candidate;
		}
	}

	if (Nearest != FocusedInteractable)
	{
		FocusedInteractable = Nearest;
		OnFocusedInteractableChanged.Broadcast(FocusedInteractable);
	}
}

void UEchoInteractionComponent::TryInteract()
{
	if (!FocusedInteractable)
	{
		return;
	}

	AEchoCharacter* Character = Cast<AEchoCharacter>(GetOwner());
	if (!IEchoInteractable::Execute_CanInteract(FocusedInteractable, Character))
	{
		return;
	}

	// The collectible route (ECHO-CODE-38): a focused actor
	// that carries a collectible id is awarded through the
	// collection path, not through its own Interact(). The
	// award path is the only writer of collectible
	// FoundFlags — the actor's Interact() never runs for a
	// collectible, so the flag + found event happen in
	// exactly one place. NAME_None (an actor that implements
	// the interface but carries no id) falls through to the
	// ordinary path below. No game mode (the template game
	// mode) means no award path: the interact is refused and
	// logged, never silently swallowed into Interact().
	if (FocusedInteractable->Implements<UEchoCollectibleInteractable>())
	{
		const FName CollectibleId = IEchoCollectibleInteractable::Execute_GetCollectibleId(FocusedInteractable);
		if (!CollectibleId.IsNone())
		{
			UWorld* World = GetWorld();
			AEchoGameMode* GameMode = World ? World->GetAuthGameMode<AEchoGameMode>() : nullptr;
			if (!GameMode)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("UEchoInteractionComponent: cannot award collectible '%s' — no ECHO game mode is running."),
					*CollectibleId.ToString());
				return;
			}
			GameMode->AwardCollectible(CollectibleId);
			// The award may have changed the world (a flag
			// set, the actor now spent and CanInteract false),
			// so re-scan immediately instead of waiting for
			// the interval — the same reason the ordinary
			// path re-scans below.
			ScanForInteractables();
			return;
		}
	}

	IEchoInteractable::Execute_Interact(FocusedInteractable, Character);
	// The interact may have changed the world (a door opened, a flag
	// set), so re-scan immediately instead of waiting for the interval.
	ScanForInteractables();
}

FText UEchoInteractionComponent::GetFocusedPrompt() const
{
	if (!FocusedInteractable)
	{
		return FText::GetEmpty();
	}
	return IEchoInteractable::Execute_GetInteractionPrompt(FocusedInteractable);
}
