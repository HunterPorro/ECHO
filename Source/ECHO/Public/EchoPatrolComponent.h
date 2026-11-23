// Patrol behaviour for ECHO enemies (Unreal 5.8).
//
// The code mirror of patrols.py Patrol: a route of waypoints with a
// pause at each stop, in loop / pingpong / once mode. The component
// owns route following only — it moves its owner along the route and
// reports arrivals. It does NOT decide when to leave the route:
// the AI controller (AEchoEnemyAIController) decides that from the
// director's suspicion level, and calls InvestigateAt /
// ReturnToPatrol on this component.
//
// Movement goes through the owner's AI controller (MoveToLocation),
// so the engine's pathfinding steers around obstacles instead of
// the component pushing the pawn through walls. Arrival is polled
// each tick by distance (plus the controller's move status going
// idle) rather than a move-finished delegate — a deliberate choice
// for the first compile; if the polling ever misses an arrival,
// bind UPathFollowingComponent::OnMoveFinished instead.
//
// What this class deliberately does NOT own: the patrol routes
// themselves (generated data — Kit/tools/gen_patrol_data.py, 98
// routes from patrols.py), the state machine (the controller), or
// detection (the encounter director is the single source of truth
// for suspicion). The follow / escort / courier behaviours in
// patrols.py (Follow, Escort, CourierWalk — companions and the
// courier, not enemies) live in UEchoCompanionComponent since
// code sprint 8 (Docs/cpp-tools-companions.md).

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoCombatTypes.h"
#include "EchoPatrolComponent.generated.h"

struct FEchoPatrolRoute;

DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnPatrolEvent);

UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
class ECHO_API UEchoPatrolComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	UEchoPatrolComponent();

	virtual void TickComponent(float DeltaTime, ELevelTick TickType,
		FActorComponentTickFunction* ThisTickFunction) override;

	// -- Route (set by SetRoute, or directly in the editor for a
	// placed enemy) -------------------------------------------------------
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	TArray<FVector> Waypoints;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	EEchoPatrolMode Mode = EEchoPatrolMode::Loop;

	// Walk speed in cm/s. The generated routes carry 60..150; a
	// route set by hand in the editor defaults to 100.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	float Speed = 100.0f;

	// Seconds to pause at each waypoint (Python routes: 1..10).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	float PauseSeconds = 2.0f;

	// How close the owner must get to a waypoint to count as arrived.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	float ArriveDistance = 50.0f;

	// Seconds to wait at an investigate target before reporting back.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	float InvestigateWaitSeconds = 3.0f;

	// Start patrolling from BeginPlay when a route is already set
	// (a placed enemy with editor waypoints). A director-spawned
	// enemy gets its route later, via SetRoute + StartPatrol, so
	// this is a no-op for it at BeginPlay.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|AI")
	bool bAutoStartPatrol = true;

	// -- Events ------------------------------------------------------------
	// Fired when the owner reaches an investigate target and has
	// waited InvestigateWaitSeconds there. The controller decides
	// what happens next (usually ReturnToPatrol).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AI")
	FOnPatrolEvent OnInvestigateComplete;

	// Fired when the owner reaches the nearest waypoint after a
	// ReturnToPatrol and resumes the route.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AI")
	FOnPatrolEvent OnReturnedToPatrol;

	// Fired when a "once" route reaches its last waypoint.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AI")
	FOnPatrolEvent OnPatrolFinished;

	// -- Control ---------------------------------------------------------------
	// Load a route from the generated table. Resets the runtime
	// state but does not start moving — call StartPatrol. Returns
	// false when the route has fewer than 2 waypoints.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	bool SetRoute(const FEchoPatrolRoute& Route);

	// Start (or resume) following the route from the nearest
	// waypoint. The Python Patrol starts at waypoints[0]; the C++
	// component starts at the nearest waypoint instead, because the
	// enemy spawns at a cover point, not on the route — a deliberate
	// divergence, so the enemy does not walk across the map to the
	// route's first point. Returns false when there is no route.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	bool StartPatrol();

	// Halt movement and stay put. The route position is kept, so
	// StartPatrol resumes from the same waypoint.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	void StopPatrol();

	// Leave the route and walk to a location (a noise, or the last
	// place the player was seen). On arrival the owner waits
	// InvestigateWaitSeconds, then OnInvestigateComplete fires and
	// the component stops — the controller decides the next move.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	void InvestigateAt(FVector Location);

	// Walk to the nearest waypoint and resume the route there.
	// On arrival OnReturnedToPatrol fires.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	void ReturnToPatrol();

	// -- Queries ------------------------------------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	bool IsPatrolling() const { return bPatrolling; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	bool IsInvestigating() const { return bInvestigating; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	bool IsReturning() const { return bReturning; }

	// True when the owner is following the route (not investigating,
	// returning, paused, or finished).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	bool IsOnPatrolRoute() const { return bPatrolling && !bInvestigating && !bReturning; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	float GetRouteSpeed() const { return Speed; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	int32 GetCurrentWaypointIndex() const { return CurrentWaypointIndex; }

protected:
	virtual void BeginPlay() override;

	// Current target: the waypoint, the investigate location, or
	// the return waypoint, depending on the mode.
	FVector GetCurrentTarget() const;

	// Issue a MoveToLocation for the current target. Returns false
	// when there is no AI controller to move through (the owner
	// then stands still — it never teleports).
	bool RequestMoveToTarget();

	// The owner arrived at the current target: advance the route,
	// finish the investigate wait, or finish the return.
	void ArriveAtTarget();

	// Advance CurrentWaypointIndex per Mode after a waypoint
	// arrival. Returns false when a "once" route is finished.
	bool AdvanceWaypoint();

	// Index of the waypoint nearest the owner, or INDEX_NONE.
	int32 FindNearestWaypointIndex() const;

	// Stop the owner's current pathfinding move, if any.
	void StopOwnerMovement();

	int32 CurrentWaypointIndex = 0;

	// +1 / -1 along the route (pingpong reverses at the ends).
	int32 Direction = 1;

	// Seconds left of the current pause (at a waypoint, or at an
	// investigate target).
	float PauseRemaining = 0.0f;

	// Seconds since the current MoveToLocation was issued. The
	// arrival poll only trusts the controller's idle status after
	// this grace, so a request still starting up is not read as
	// "already arrived".
	float TimeSinceMoveRequest = 0.0f;

	bool bPatrolling = false;
	bool bInvestigating = false;
	bool bReturning = false;
	bool bMoveRequested = false;
	bool bRouteFinished = false;

	// True while the investigate wait (InvestigateWaitSeconds) is
	// running at the investigate target. Without it, the arrival
	// check after the wait would re-arm the wait instead of
	// finishing the investigate.
	bool bInvestigateWaiting = false;

	FVector InvestigateTarget = FVector::ZeroVector;
};
