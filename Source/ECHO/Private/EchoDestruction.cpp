// Chaos destruction — implementation.

#include "EchoDestruction.h"
#include "EchoPaperTearRipple.h"
#include "Engine/World.h"
#include "GeometryCollection/GeometryCollectionComponent.h"
#include "Kismet/GameplayStatics.h"

UEchoDestruction::UEchoDestruction()
{
	PaperTearRipple = CreateDefaultSubobject<UEchoPaperTearRipple>(TEXT("PaperTearRipple"));
}

AActor* UEchoDestruction::FindRippleProp(FName PieceId)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	const FName Tag = FName(*FString::Printf(TEXT("Destruction_%s"), *PieceId.ToString()));
	TArray<AActor*> Tagged;
	UGameplayStatics::GetAllActorsWithTag(World, Tag, Tagged);
	for (AActor* Actor : Tagged)
	{
		if (Actor)
		{
			return Actor;
		}
	}
	return nullptr;
}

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
		// 3. Neither — the paper-tear ripple hook (code
		// sprint 20, ECHO-CODE-20) first, for the labels in
		// RippleLabels only: the hook drives the ripple
		// material on the prop tagged "Destruction_<PieceId>"
		// (or hides it when no material is assigned). The
		// other fallback labels ("the escort flips" — the
		// chase's Pit(); "the doors open" — the sliding van
		// doors) are not rippled: hiding the RamCar or the
		// van would break the piece. The fallback broadcast
		// still fires either way, so the level can do more.
		bool bRipplePlayed = false;
		bool bRippleHidden = false;
		if (PaperTearRipple && RippleLabels.Contains(Label))
		{
			if (AActor* Prop = FindRippleProp(PieceId))
			{
				// PlayRipple returns false only when it hid
				// the prop instead (no material assigned, or
				// the prop has no mesh) — that IS the hide
				// fallback, and the broadcast below still
				// fires.
				bRipplePlayed = PaperTearRipple->PlayRipple(Prop, PieceId, Label);
				bRippleHidden = !bRipplePlayed;
			}
		}
		if (bRipplePlayed)
		{
			UE_LOG(LogTemp, Log,
				TEXT("UEchoDestruction: no geometry for set piece '%s' event '%s' — the paper-tear ripple is playing on the tagged prop. Assign DestructionCollections['%s'] to fracture it instead, or bind OnDestructionFallback."),
				*PieceId.ToString(), *Label.ToString(), *Label.ToString());
		}
		else if (bRippleHidden)
		{
			UE_LOG(LogTemp, Warning,
				TEXT("UEchoDestruction: no geometry for set piece '%s' event '%s' — the ripple hook hid the tagged prop (no ripple material assigned, or the prop has no mesh). Assign M_RippleTear on the set-piece director (Destruction -> PaperTearRipple -> RippleMaterial), or DestructionCollections['%s'] to fracture it instead."),
				*PieceId.ToString(), *Label.ToString(), *Label.ToString());
		}
		else
		{
			// No ripple (not a tear label, or no prop tagged
			// "Destruction_<PieceId>"): the level applies the
			// paper-tear ripple material (or hides the prop).
			// The piece still plays; the destruction is a
			// hook, not a gate.
			UE_LOG(LogTemp, Warning,
				TEXT("UEchoDestruction: no geometry for set piece '%s' event '%s' ('%s') — the level must apply the paper-tear ripple material (or hide the prop). Assign DestructionCollections['%s'] or tag the prop 'Destruction_%s'."),
				*PieceId.ToString(), *Label.ToString(), *Detail,
				*Label.ToString(), *PieceId.ToString());
		}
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
