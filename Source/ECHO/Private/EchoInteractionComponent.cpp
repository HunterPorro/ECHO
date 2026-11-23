// Interaction component — implementation.

#include "EchoInteractionComponent.h"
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
