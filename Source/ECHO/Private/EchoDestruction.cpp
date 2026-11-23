// Chaos destruction — implementation.

#include "EchoDestruction.h"
#include "Engine/World.h"
#include "GeometryCollection/GeometryCollectionComponent.h"
#include "Kismet/GameplayStatics.h"

int32 UEchoDestruction::ApplyDestruction(FName PieceId, FName Label, const FString& Detail)
{
	int32 Fractured = 0;

	// 1. The per-label collection, assigned by the designer.
	if (TObjectPtr<UGeometryCollectionComponent> Labelled =
		DestructionCollections.FindRef(Label))
	{
		if (FractureCollection(Labelled))
		{
			Fractured += 1;
		}
	}

	// 2. The tag fallback: every actor tagged
	// "Destruction_<PieceId>" has its geometry collections
	// fractured. The level tags the destructible props.
	UWorld* World = GetWorld();
	if (World)
	{
		const FName Tag = FName(*FString::Printf(TEXT("Destruction_%s"), *PieceId.ToString()));
		TArray<AActor*> Tagged;
		UGameplayStatics::GetAllActorsWithTag(World, Tag, Tagged);
		for (AActor* Actor : Tagged)
		{
			if (!Actor)
			{
				continue;
			}
			TArray<UGeometryCollectionComponent*> Collections;
			Actor->GetComponents<UGeometryCollectionComponent>(Collections);
			for (UGeometryCollectionComponent* Collection : Collections)
			{
				if (FractureCollection(Collection))
				{
					Fractured += 1;
				}
			}
		}
	}

	if (Fractured > 0)
	{
		OnDestructionFractured.Broadcast(PieceId, Label, Fractured);
	}
	else
	{
		// 3. Neither — the Python fallback: the level applies
		// the paper-tear ripple material (or hides the prop).
		// The piece still plays; the destruction is a hook,
		// not a gate.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoDestruction: no geometry for set piece '%s' event '%s' ('%s') — the level must apply the paper-tear ripple material (or hide the prop). Assign DestructionCollections['%s'] or tag the prop 'Destruction_%s'."),
			*PieceId.ToString(), *Label.ToString(), *Detail,
			*Label.ToString(), *PieceId.ToString());
		OnDestructionFallback.Broadcast(PieceId, Label, Detail);
	}
	return Fractured;
}

bool UEchoDestruction::FractureCollection(UGeometryCollectionComponent* Collection)
{
	if (!Collection || !IsValid(Collection))
	{
		return false;
	}
	if (FracturedCollections.Contains(Collection))
	{
		// Already broken — a replayed piece or a second label
		// naming the same prop does not re-fracture it.
		return false;
	}
	FracturedCollections.Add(Collection);

	// Simulate physics so the pieces fall, then crumble the
	// active clusters so they break apart. A collection that
	// was already simulating still crumbles.
	Collection->SetSimulatePhysics(true);
	Collection->CrumbleActiveClusters();
	return true;
}
