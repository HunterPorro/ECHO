// Patrol behaviour — implementation. Mirrors patrols.py Patrol.step:
// walk to the next waypoint, pause there, advance per mode (loop
// wraps, pingpong reverses, once stops at the last waypoint).

#include "EchoPatrolComponent.h"
#include "EchoPatrolData.h"
#include "AIController.h"
#include "GameFramework/Character.h"
#include "GameFramework/Pawn.h"

UEchoPatrolComponent::UEchoPatrolComponent()
{
	PrimaryComponentTick.bCanEverTick = true;
}

void UEchoPatrolComponent::BeginPlay()
{
	Super::BeginPlay();
	if (bAutoStartPatrol && Waypoints.Num() >= 2)
	{
		StartPatrol();
	}
}

void UEchoPatrolComponent::TickComponent(float DeltaTime, ELevelTick TickType,
	FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);

	if (!bPatrolling && !bInvestigating && !bReturning)
	{
		return;
	}
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return;
	}

	if (PauseRemaining > 0.0f)
	{
		PauseRemaining = FMath::Max(0.0f, PauseRemaining - DeltaTime);
		return;
	}

	const FVector Target = GetCurrentTarget();
	const FVector OwnerLocation = Owner->GetActorLocation();
	if (FVector::Dist2D(OwnerLocation, Target) <= ArriveDistance)
	{
		ArriveAtTarget();
		return;
	}

	// The path follower stopped (idle) without reaching the target:
	// the destination is unreachable from here, so treat it as
	// arrived rather than standing still forever. Only trusted
	// after a short grace, so a request still starting up is not
	// misread as finished.
	if (bMoveRequested)
	{
		TimeSinceMoveRequest += DeltaTime;
		if (TimeSinceMoveRequest > 0.25f)
		{
			if (AAIController* Controller = Cast<AAIController>(Owner->GetInstigatorController()))
			{
				if (Controller->GetMoveStatus() == EPathFollowingStatus::Idle)
				{
					ArriveAtTarget();
					return;
				}
			}
		}
	}

	if (!bMoveRequested)
	{
		RequestMoveToTarget();
	}
}

bool UEchoPatrolComponent::SetRoute(const FEchoPatrolRoute& Route)
{
	if (Route.Waypoints.Num() < 2)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoPatrolComponent: route '%s' has %d waypoints — a patrol needs at least 2."),
			*Route.RouteId.ToString(), Route.Waypoints.Num());
		return false;
	}
	StopOwnerMovement();
	Waypoints = Route.Waypoints;
	Mode = Route.Mode;
	Speed = Route.Speed;
	PauseSeconds = Route.PauseSeconds;
	CurrentWaypointIndex = 0;
	Direction = 1;
	PauseRemaining = 0.0f;
	bPatrolling = false;
	bInvestigating = false;
	bInvestigateWaiting = false;
	bReturning = false;
	bMoveRequested = false;
	bRouteFinished = false;
	return true;
}

bool UEchoPatrolComponent::StartPatrol()
{
	if (Waypoints.Num() < 2)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoPatrolComponent: StartPatrol with no route — set waypoints first."));
		return false;
	}
	// Nearest waypoint first (see the header): the enemy spawns at a
	// cover point, not on the route.
	const int32 Nearest = FindNearestWaypointIndex();
	if (Nearest != INDEX_NONE)
	{
		CurrentWaypointIndex = Nearest;
	}
	Direction = 1;
	PauseRemaining = 0.0f;
	bPatrolling = true;
	bInvestigating = false;
	bReturning = false;
	bRouteFinished = false;
	bMoveRequested = false;
	return true;
}

void UEchoPatrolComponent::StopPatrol()
{
	bPatrolling = false;
	bInvestigating = false;
	bReturning = false;
	bMoveRequested = false;
	StopOwnerMovement();
}

void UEchoPatrolComponent::InvestigateAt(FVector Location)
{
	if (!bPatrolling && !bInvestigating && !bReturning)
	{
		// Nothing to leave: the owner stands still, so there is no
		// route to come back to. The controller only calls this
		// while the enemy is patrolling.
		return;
	}
	InvestigateTarget = Location;
	bInvestigating = true;
	bInvestigateWaiting = false;
	bPatrolling = false;
	bReturning = false;
	bMoveRequested = false;
}

void UEchoPatrolComponent::ReturnToPatrol()
{
	if (Waypoints.Num() < 2)
	{
		return;
	}
	const int32 Nearest = FindNearestWaypointIndex();
	if (Nearest == INDEX_NONE)
	{
		return;
	}
	CurrentWaypointIndex = Nearest;
	Direction = 1;
	bReturning = true;
	bInvestigating = false;
	bPatrolling = false;
	bMoveRequested = false;
}

FVector UEchoPatrolComponent::GetCurrentTarget() const
{
	if (bInvestigating)
	{
		return InvestigateTarget;
	}
	if (Waypoints.IsValidIndex(CurrentWaypointIndex))
	{
		return Waypoints[CurrentWaypointIndex];
	}
	return GetOwner() ? GetOwner()->GetActorLocation() : FVector::ZeroVector;
}

bool UEchoPatrolComponent::RequestMoveToTarget()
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
			TEXT("UEchoPatrolComponent: owner '%s' has no AI controller — the enemy stands still."),
			*Owner->GetName());
		return false;
	}
	const EPathFollowingRequestResult Result =
		Controller->MoveToLocation(GetCurrentTarget(), ArriveDistance);
	TimeSinceMoveRequest = 0.0f;
	if (Result == EPathFollowingRequestResult::Failed)
	{
		// Unreachable from here (no nav mesh, or the target is
		// behind a wall the follower cannot route around): treat
		// the target as arrived on the next tick rather than
		// standing still forever. The arrival poll sees the
		// controller idle and advances.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoPatrolComponent: MoveToLocation failed for '%s' — treating the waypoint as arrived."),
			*Owner->GetName());
	}
	bMoveRequested = true;
	return true;
}

void UEchoPatrolComponent::ArriveAtTarget()
{
	bMoveRequested = false;
	TimeSinceMoveRequest = 0.0f;

	if (bInvestigating)
	{
		// Wait at the investigate target, then hand back to the
		// controller. The pause runs in TickComponent; when it
		// expires the arrival check fires again and the wait is
		// finished (bInvestigateWaiting stops the wait re-arming
		// itself on that second arrival).
		if (!bInvestigateWaiting)
		{
			bInvestigateWaiting = true;
			PauseRemaining = InvestigateWaitSeconds;
			return;
		}
		bInvestigating = false;
		bInvestigateWaiting = false;
		OnInvestigateComplete.Broadcast();
		return;
	}

	if (bReturning)
	{
		bReturning = false;
		bPatrolling = true;
		OnReturnedToPatrol.Broadcast();
		return;
	}

	// A waypoint arrival: pause, then advance per mode. The pause
	// runs in TickComponent; the index advances immediately so the
	// next target is ready when the pause expires.
	PauseRemaining = PauseSeconds;
	if (!AdvanceWaypoint())
	{
		// A "once" route reached its last waypoint.
		bPatrolling = false;
		bRouteFinished = true;
		StopOwnerMovement();
		OnPatrolFinished.Broadcast();
	}
}

bool UEchoPatrolComponent::AdvanceWaypoint()
{
	const int32 Count = Waypoints.Num();
	switch (Mode)
	{
	case EEchoPatrolMode::Loop:
		CurrentWaypointIndex = (CurrentWaypointIndex + 1) % Count;
		return true;
	case EEchoPatrolMode::PingPong:
		if (CurrentWaypointIndex + Direction >= Count ||
			CurrentWaypointIndex + Direction < 0)
		{
			Direction *= -1;
		}
		CurrentWaypointIndex += Direction;
		return true;
	case EEchoPatrolMode::Once:
	default:
		if (CurrentWaypointIndex >= Count - 1)
		{
			return false;
		}
		CurrentWaypointIndex += 1;
		return true;
	}
}

int32 UEchoPatrolComponent::FindNearestWaypointIndex() const
{
	const AActor* Owner = GetOwner();
	if (!Owner || Waypoints.Num() == 0)
	{
		return INDEX_NONE;
	}
	const FVector OwnerLocation = Owner->GetActorLocation();
	int32 BestIndex = 0;
	float BestDistSq = FVector::DistSquared2D(OwnerLocation, Waypoints[0]);
	for (int32 i = 1; i < Waypoints.Num(); ++i)
	{
		const float DistSq = FVector::DistSquared2D(OwnerLocation, Waypoints[i]);
		if (DistSq < BestDistSq)
		{
			BestDistSq = DistSq;
			BestIndex = i;
		}
	}
	return BestIndex;
}

void UEchoPatrolComponent::StopOwnerMovement()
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
