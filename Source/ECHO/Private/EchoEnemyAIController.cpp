// Enemy AI controller — implementation. Pure C++ state machine;
// see the header for the state diagram and the Behaviour Tree note.

#include "EchoEnemyAIController.h"
#include "EchoEnemy.h"
#include "EchoEncounterDirector.h"
#include "EchoPatrolComponent.h"
#include "GameFramework/CharacterMovementComponent.h"

AEchoEnemyAIController::AEchoEnemyAIController()
{
	PrimaryActorTick.bCanEverTick = true;
}

void AEchoEnemyAIController::OnPossess(APawn* InPawn)
{
	Super::OnPossess(InPawn);
	EnemyPawn = Cast<AEchoEnemy>(InPawn);
	if (!EnemyPawn)
	{
		return;
	}
	PatrolComponent = EnemyPawn->PatrolComponent;
	OwningDirector = EnemyPawn->OwningDirector;
	if (PatrolComponent)
	{
		PatrolComponent->OnInvestigateComplete.AddDynamic(
			this, &AEchoEnemyAIController::HandleInvestigateComplete);
		PatrolComponent->OnReturnedToPatrol.AddDynamic(
			this, &AEchoEnemyAIController::HandleReturnedToPatrol);
	}
	CurrentState = EEchoAIState::Patrol;
}

void AEchoEnemyAIController::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
	if (!EnemyPawn || !EnemyPawn->IsAlive())
	{
		return;
	}
	UpdateStateFromDirector(DeltaTime);
}

void AEchoEnemyAIController::SetState(EEchoAIState NewState)
{
	if (NewState == CurrentState)
	{
		return;
	}
	CurrentState = NewState;
	ChaseRepathTimer = 0.0f;
	switch (CurrentState)
	{
	case EEchoAIState::Patrol:
		EnterPatrol();
		break;
	case EEchoAIState::Investigate:
		EnterInvestigate();
		break;
	case EEchoAIState::Chase:
		EnterChase();
		break;
	case EEchoAIState::Return:
		EnterReturn();
		break;
	}
	OnAIStateChanged.Broadcast(CurrentState);
}

bool AEchoEnemyAIController::UpdateStateFromDirector(float DeltaTime)
{
	if (!OwningDirector)
	{
		// No encounter: a placed enemy with no director stays
		// patrolling whatever route it has (or stands still).
		return false;
	}
	const EEchoAlertLevel AlertLevel =
		OwningDirector->GetEnemyAlertLevel(EnemyPawn);

	switch (AlertLevel)
	{
	case EEchoAlertLevel::Hunting:
	case EEchoAlertLevel::Alerted:
		if (CurrentState != EEchoAIState::Chase)
		{
			SetState(EEchoAIState::Chase);
		}
		else
		{
			// Re-path to the player: a single MoveToActor goes
			// stale as soon as the player moves.
			ChaseRepathTimer += DeltaTime;
			if (ChaseRepathTimer >= ChaseRepathInterval)
			{
				ChaseRepathTimer = 0.0f;
				EnterChase();
			}
		}
		break;
	case EEchoAlertLevel::Suspicious:
		if (CurrentState != EEchoAIState::Investigate &&
			CurrentState != EEchoAIState::Chase)
		{
			// Chase never steps down to Investigate: an enemy
			// that was running at the player does not slow to a
			// walk because suspicion dipped under 60.
			SetState(EEchoAIState::Investigate);
		}
		break;
	case EEchoAlertLevel::Calm:
	default:
		if (CurrentState == EEchoAIState::Chase ||
			CurrentState == EEchoAIState::Investigate)
		{
			SetState(EEchoAIState::Return);
		}
		break;
	}
	return true;
}

void AEchoEnemyAIController::HandleInvestigateComplete()
{
	if (CurrentState == EEchoAIState::Investigate)
	{
		SetState(EEchoAIState::Return);
	}
}

void AEchoEnemyAIController::HandleReturnedToPatrol()
{
	if (CurrentState == EEchoAIState::Return)
	{
		SetState(EEchoAIState::Patrol);
	}
}

void AEchoEnemyAIController::EnterPatrol()
{
	if (!EnemyPawn)
	{
		return;
	}
	if (UCharacterMovementComponent* Movement = EnemyPawn->GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = PatrolComponent
			? PatrolComponent->GetRouteSpeed()
			: EnemyPawn->PatrolWalkSpeed;
	}
	if (PatrolComponent && !PatrolComponent->IsPatrolling())
	{
		PatrolComponent->StartPatrol();
	}
}

void AEchoEnemyAIController::EnterInvestigate()
{
	if (!EnemyPawn || !OwningDirector || !PatrolComponent)
	{
		return;
	}
	if (UCharacterMovementComponent* Movement = EnemyPawn->GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = EnemyPawn->PatrolWalkSpeed;
	}
	// Walk to the last stimulus — the place the player was seen,
	// or the noise that was heard, whichever the director recorded
	// most recently.
	const FVector Target = OwningDirector->GetEnemyLastStimulusLocation(EnemyPawn);
	PatrolComponent->InvestigateAt(Target);
}

void AEchoEnemyAIController::EnterChase()
{
	if (!EnemyPawn || !OwningDirector)
	{
		return;
	}
	if (UCharacterMovementComponent* Movement = EnemyPawn->GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = EnemyPawn->AlertRunSpeed;
	}
	APawn* Player = OwningDirector->PlayerCharacter;
	if (!Player)
	{
		return;
	}
	// Run at the player. Acceptance 150 cm: the chase ends when
	// the enemy reaches the player (the fail state fires first —
	// suspicion hits 100 while the enemy is still closing in).
	MoveToActor(Player, 150.0f);
}

void AEchoEnemyAIController::EnterReturn()
{
	if (!EnemyPawn || !PatrolComponent)
	{
		return;
	}
	if (UCharacterMovementComponent* Movement = EnemyPawn->GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = EnemyPawn->PatrolWalkSpeed;
	}
	StopMovement();
	PatrolComponent->ReturnToPatrol();
}
