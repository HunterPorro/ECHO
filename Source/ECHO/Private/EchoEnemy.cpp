// Enemy pawn — implementation.

#include "EchoEnemy.h"
#include "EchoEnemyAIController.h"
#include "EchoEncounterDirector.h"
#include "EchoPatrolComponent.h"
#include "EchoPatrolData.h"
#include "GameFramework/CharacterMovementComponent.h"

AEchoEnemy::AEchoEnemy()
{
	PatrolComponent = CreateDefaultSubobject<UEchoPatrolComponent>(TEXT("PatrolComponent"));

	// The engine auto-possesses with the AI controller, so a
	// director-spawned enemy starts thinking without the level
	// wiring a controller by hand.
	AIControllerClass = AEchoEnemyAIController::StaticClass();
	AutoPossessAI = EAutoPossessAI::PlacedInWorldOrSpawned;
}

void AEchoEnemy::BeginPlay()
{
	Super::BeginPlay();
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = PatrolWalkSpeed;
	}
	if (!OwningDirector)
	{
		OwningDirector = AEchoEncounterDirector::FindOwningDirector(GetWorld(), this);
		if (OwningDirector)
		{
			EnemyIndex = OwningDirector->FindEnemyIndex(this);
		}
	}
}

float AEchoEnemy::TakeDamage(float DamageAmount, FDamageEvent const& DamageEvent,
	AController* EventInstigator, AActor* DamageCauser)
{
	const float Applied = Super::TakeDamage(DamageAmount, DamageEvent, EventInstigator, DamageCauser);
	if (Applied <= 0.0f || Health <= 0.0f || bIncapacitated)
	{
		// A knocked-out enemy takes no further damage: it is out
		// of the fight, not a target to finish off.
		return 0.0f;
	}

	AEchoEncounterDirector* Director = OwningDirector;
	if (!Director)
	{
		Director = AEchoEncounterDirector::FindOwningDirector(GetWorld(), this);
	}
	if (Director)
	{
		// The director owns the enemy's health and the waves: a hit
		// goes through it, and it destroys the actor when health
		// reaches 0. Sync the local mirror from the director's
		// state afterwards (it may have scaled or clamped it).
		Director->ApplyDamageToEnemy(this, Applied);
		Health = Director->GetEnemyHealth(this);
		return Applied;
	}

	// No director (placed in the world, hit outside an encounter):
	// track health locally and die standing up.
	Health = FMath::Max(0.0f, Health - Applied);
	if (Health <= 0.0f)
	{
		HandleDeathWithoutDirector();
	}
	return Applied;
}

void AEchoEnemy::SetupForEncounter(AEchoEncounterDirector* Director, int32 InEnemyIndex)
{
	if (!Director)
	{
		return;
	}
	OwningDirector = Director;
	EnemyIndex = InEnemyIndex;

	if (Director->Enemies.IsValidIndex(InEnemyIndex))
	{
		Health = Director->Enemies[InEnemyIndex].Health;
		MaxHealth = Health;
	}
	DetectionRangeCm = Director->CurrentSpec.DetectionRangeCm;
	DetectionConeDeg = Director->CurrentSpec.DetectionConeDeg;

	if (Director->PatrolRouteId != NAME_None)
	{
		if (const FEchoPatrolRoute* Route =
			FEchoPatrolData::FindPatrolRoute(Director->PatrolRouteId))
		{
			if (PatrolComponent && PatrolComponent->SetRoute(*Route))
			{
				PatrolComponent->StartPatrol();
			}
		}
		else
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoEnemy: patrol route '%s' not in the generated table — the enemy stands at its cover point."),
				*Director->PatrolRouteId.ToString());
		}
	}
	// PatrolRouteId unset = the sprint-2 behaviour: the enemy stands
	// at its cover point and the director turns its facing toward
	// the player when suspicious or worse.
}

void AEchoEnemy::SetIncapacitated()
{
	if (bIncapacitated)
	{
		return;
	}
	bIncapacitated = true;

	// Stop the body: no more patrol, no more pathfinding. The
	// controller's Tick already returns early for an incapacitated
	// pawn, so nothing will re-issue a move.
	if (PatrolComponent)
	{
		PatrolComponent->StopPatrol();
	}
	if (AController* Controller = GetController())
	{
		Controller->StopMovement();
	}
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->StopMovementImmediately();
	}
	// The fall-down pose / ragdoll is an animation step for the
	// laptop: until then the body stands where it was knocked out.
	// Health is deliberately left as it was — the enemy was not
	// hurt, it was knocked out.
	UE_LOG(LogTemp, Log, TEXT("AEchoEnemy: '%s' incapacitated (non-lethal takedown)."), *GetName());
}

void AEchoEnemy::HandleDeathWithoutDirector()
{
	UE_LOG(LogTemp, Log,
		TEXT("AEchoEnemy: '%s' died outside an encounter — destroying."),
		*GetName());
	Destroy();
}
