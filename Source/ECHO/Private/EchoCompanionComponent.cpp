// Companion behaviour — implementation.
//
// Mirrors patrols.py Follow / Escort / CourierWalk, one mode at a
// time. The Python classes are pure (step(dt, ...) returns a new
// position and a status string); here the same decisions drive a
// real pawn through its AI controller, so the engine's
// pathfinding steers around obstacles. Arrival is polled by
// distance plus the controller's idle status, the same choice the
// patrol component makes — a deliberate first-compile decision;
// if the polling ever misses an arrival, bind
// UPathFollowingComponent::OnMoveFinished instead.

#include "EchoCompanionComponent.h"
#include "AIController.h"
#include "GameFramework/Character.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Navigation/PathFollowingComponent.h"

UEchoCompanionComponent::UEchoCompanionComponent()
{
	PrimaryComponentTick.bCanEverTick = true;
}

TArray<FVector> UEchoCompanionComponent::GetCourierRoute()
{
	// patrols.py COURIER_ROUTE, verbatim: bodega -> yard ->
	// service door. The courier route IS the Q_LAB_COURIER.B1
	// checklist.
	return TArray<FVector>{
		FVector(-1800.0f, 1200.0f, 120.0f),
		FVector(-2000.0f, 1400.0f, 120.0f),
		FVector(-2200.0f, 1500.0f, 120.0f),
	};
}

TArray<FVector> UEchoCompanionComponent::GetMedicRoute()
{
	// patrols.py MEDIC_ROUTE, verbatim: the Q_LAB_MEDIC.B2
	// checklist. The Escort mode follows its leader, not this
	// route — the route is here for the quest director to use
	// when the medic leads instead of following.
	return TArray<FVector>{
		FVector(-2200.0f, 1500.0f, 120.0f),
		FVector(-2000.0f, 1400.0f, 120.0f),
		FVector(-2000.0f, -500.0f, 120.0f),
	};
}

void UEchoCompanionComponent::BeginPlay()
{
	Super::BeginPlay();

	ResolveLeader();
	if (bAutoStart && Leader)
	{
		StartCompanion();
	}
}

void UEchoCompanionComponent::SetMode(EEchoCompanionMode NewMode)
{
	Mode = NewMode;
	// patrols.py defaults for the mode. A mode change mid-run
	// keeps the current route position; the quest director calls
	// StartCompanion to resume with the new defaults.
	switch (Mode)
	{
	case EEchoCompanionMode::Follow:
		Speed = EchoCombat::CompanionFollowSpeed;
		StopDistance = EchoCombat::CompanionFollowStopDistance;
		break;
	case EEchoCompanionMode::Escort:
		Speed = EchoCombat::CompanionEscortSpeed;
		StopDistance = EchoCombat::CompanionEscortStopDistance;
		MaxDistance = EchoCombat::CompanionEscortMaxDistance;
		break;
	case EEchoCompanionMode::Courier:
		Speed = EchoCombat::CompanionCourierSpeed;
		WaitDistance = EchoCombat::CompanionCourierWaitDistance;
		if (Waypoints.Num() < 2)
		{
			Waypoints = GetCourierRoute();
		}
		break;
	}
	ApplySpeed();
}

bool UEchoCompanionComponent::StartCompanion()
{
	ResolveLeader();
	if (!Leader)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCompanionComponent: StartCompanion with no leader — set Leader or spawn a player first."));
		return false;
	}
	if (Mode == EEchoCompanionMode::Courier && Waypoints.Num() < 2)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCompanionComponent: StartCompanion in Courier mode with no route — set waypoints first."));
		return false;
	}
	ApplySpeed();
	bCompanionActive = true;
	TimeSinceRepath = RepathInterval; // re-path on the first tick
	TimeSinceMoveRequest = 0.0f;
	bMoveRequested = false;
	SetStatus(EEchoCompanionStatus::Following);
	return true;
}

void UEchoCompanionComponent::StopCompanion()
{
	bCompanionActive = false;
	StopOwnerMovement();
	bMoveRequested = false;
	SetStatus(EEchoCompanionStatus::Idle);
}

void UEchoCompanionComponent::TickComponent(float DeltaTime, ELevelTick TickType,
	FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);

	if (!bCompanionActive || !Leader)
	{
		return;
	}
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return;
	}

	if (Mode == EEchoCompanionMode::Courier)
	{
		TickCourier(DeltaTime);
	}
	else
	{
		TickFollower(DeltaTime);
	}
}

void UEchoCompanionComponent::TickFollower(float DeltaTime)
{
	AActor* Owner = GetOwner();
	if (!Owner || !Leader)
	{
		return;
	}
	const float DistanceToLeader = FVector::Dist(Owner->GetActorLocation(), GetLeaderLocation());

	// Escort only: further than max_dist, the escort stops and
	// waits instead of teleporting after the player (patrols.py
	// Escort.update). The delegate is the hook the quest
	// director uses to warn the player.
	if (Mode == EEchoCompanionMode::Escort && DistanceToLeader > MaxDistance)
	{
		StopOwnerMovement();
		bMoveRequested = false;
		SetStatus(EEchoCompanionStatus::Waiting);
		return;
	}

	// Inside stop_dist: stop and stay with the leader
	// (patrols.py Follow.update returns "waiting", Escort
	// returns "with_you").
	if (DistanceToLeader <= StopDistance)
	{
		StopOwnerMovement();
		bMoveRequested = false;
		SetStatus(Mode == EEchoCompanionMode::Escort
			? EEchoCompanionStatus::WithYou
			: EEchoCompanionStatus::Waiting);
		return;
	}

	// Outside stop_dist: walk toward the leader, re-pathing as
	// the leader moves.
	SetStatus(EEchoCompanionStatus::Following);
	TimeSinceRepath += DeltaTime;
	if (!bMoveRequested || TimeSinceRepath >= RepathInterval)
	{
		RequestMoveTo(GetLeaderLocation(), StopDistance);
		TimeSinceRepath = 0.0f;
	}
}

void UEchoCompanionComponent::TickCourier(float DeltaTime)
{
	AActor* Owner = GetOwner();
	if (!Owner || !Leader || !Waypoints.IsValidIndex(CurrentWaypointIndex))
	{
		return;
	}

	// Further than wait_dist behind, the courier waits at the
	// next waypoint — he will not outrun the player and vanish
	// (patrols.py CourierWalk.update).
	const float DistanceToLeader = FVector::Dist(Owner->GetActorLocation(), GetLeaderLocation());
	if (DistanceToLeader > WaitDistance)
	{
		StopOwnerMovement();
		bMoveRequested = false;
		SetStatus(EEchoCompanionStatus::Waiting);
		return;
	}

	SetStatus(EEchoCompanionStatus::Following);
	const FVector Target = Waypoints[CurrentWaypointIndex];

	// Arrival polled by distance, plus the controller's idle
	// status after a short grace (the patrol component's choice:
	// a request still starting up is not read as finished).
	if (FVector::Dist(Owner->GetActorLocation(), Target) <= ArriveDistance)
	{
		ArriveAtWaypoint();
		return;
	}
	if (bMoveRequested)
	{
		TimeSinceMoveRequest += DeltaTime;
		if (TimeSinceMoveRequest > 0.25f)
		{
			if (AAIController* Controller = Cast<AAIController>(Owner->GetInstigatorController()))
			{
				if (Controller->GetMoveStatus() == EPathFollowingStatus::Idle)
				{
					ArriveAtWaypoint();
					return;
				}
			}
		}
	}

	if (!bMoveRequested)
	{
		RequestMoveTo(Target, ArriveDistance);
	}
}

void UEchoCompanionComponent::ArriveAtWaypoint()
{
	bMoveRequested = false;
	TimeSinceMoveRequest = 0.0f;
	// "once": the last waypoint finishes the route.
	if (CurrentWaypointIndex >= Waypoints.Num() - 1)
	{
		bCompanionActive = false;
		StopOwnerMovement();
		SetStatus(EEchoCompanionStatus::Finished);
		OnRouteFinished.Broadcast();
		return;
	}
	++CurrentWaypointIndex;
}

bool UEchoCompanionComponent::RequestMoveTo(FVector Target, float AcceptanceRadius)
{
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return false;
	}
	AAIController* Controller = Cast<AAIController>(Owner->GetInstigatorController());
	if (!Controller)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCompanionComponent: owner '%s' has no AI controller — the companion stands still."),
			*Owner->GetName());
		return false;
	}
	const EPathFollowingRequestResult Result =
		Controller->MoveToLocation(Target, AcceptanceRadius);
	TimeSinceMoveRequest = 0.0f;
	if (Result == EPathFollowingRequestResult::Failed)
	{
		// Unreachable from here (no nav mesh, or the target is
		// behind a wall the follower cannot route around): the
		// arrival poll sees the controller idle and advances (or
		// the next re-path retries for a moving leader).
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCompanionComponent: MoveToLocation failed for '%s' — treating the target as arrived."),
			*Owner->GetName());
	}
	bMoveRequested = true;
	return true;
}

void UEchoCompanionComponent::StopOwnerMovement()
{
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return;
	}
	if (AAIController* Controller = Cast<AAIController>(Owner->GetInstigatorController()))
	{
		Controller->StopMovement();
	}
}

FVector UEchoCompanionComponent::GetLeaderLocation() const
{
	return Leader ? Leader->GetActorLocation() : FVector::ZeroVector;
}

void UEchoCompanionComponent::ResolveLeader()
{
	if (Leader)
	{
		return;
	}
	if (APlayerController* Controller = UGameplayStatics::GetPlayerController(GetWorld(), 0))
	{
		Leader = Controller->GetPawn();
	}
}

void UEchoCompanionComponent::ApplySpeed()
{
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return;
	}
	if (ACharacter* Character = Cast<ACharacter>(Owner))
	{
		if (UCharacterMovementComponent* Movement = Character->GetCharacterMovement())
		{
			Movement->MaxWalkSpeed = Speed;
		}
	}
}

void UEchoCompanionComponent::SetStatus(EEchoCompanionStatus NewStatus)
{
	if (NewStatus == Status)
	{
		return;
	}
	Status = NewStatus;
	switch (Status)
	{
	case EEchoCompanionStatus::Waiting:
		OnCompanionWaiting.Broadcast();
		break;
	case EEchoCompanionStatus::Following:
		OnCompanionFollowing.Broadcast();
		break;
	case EEchoCompanionStatus::WithYou:
		OnCompanionWithYou.Broadcast();
		break;
	default:
		break;
	}
}
