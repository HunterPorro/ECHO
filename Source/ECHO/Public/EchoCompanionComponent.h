// Companion behaviour for ECHO (Unreal 5.8).
//
// The code mirror of patrols.py Follow / Escort / CourierWalk:
// the companions and the courier, not enemies. One component with
// three modes — the modes share the movement plumbing (an AI
// controller MoveToLocation, arrival polled by distance plus the
// controller's idle status) and differ only in what they follow
// and when they wait:
//
//   Follow   -> walk toward a moving leader and stop inside
//               stop_dist (patrols.py Follow: Trial 1 companions
//               Tyler/John walking to their beat marks).
//   Escort   -> follow the player, and wait when the player gets
//               further than max_dist away instead of teleporting
//               after them (patrols.py Escort: the medic).
//   Courier  -> walk a route in order ("once") and wait at the
//               next waypoint when the player falls too far
//               behind (patrols.py CourierWalk: the courier's
//               bodega -> yard -> service door run).
//
// All distances are cm, all speeds cm/s, and the defaults are
// patrols.py verbatim (COURIER_SPEED 120, MEDIC_SPEED 180,
// FOLLOW_SPEED 220, FOLLOW_STOP_DIST 300, ESCORT_MAX_DIST 1200,
// COURIER_WAIT_DIST 1500, COURIER_ROUTE / MEDIC_ROUTE). The
// component owns movement only — it does NOT decide who the
// leader is or when a companion joins: the quest director (or
// the beat) sets Leader and Mode and calls StartCompanion.
//
// Movement goes through the owner's AI controller
// (MoveToLocation), like UEchoPatrolComponent — so the engine's
// pathfinding steers around obstacles instead of the component
// pushing the pawn through walls. The owner must therefore be a
// pawn with an AI controller (an ACharacter with AutoPossessAI,
// as AEchoEnemy has); without one the companion stands still and
// logs, it never teleports. The level needs a NavMeshBoundsVolume
// covering the route, as with patrols.
//
// What this class deliberately does NOT own: the companion's
// dialogue, quest flags, or fail states (the quest director);
// the routes themselves beyond the two mirrored statics
// (COURIER_ROUTE / MEDIC_ROUTE from patrols.py — the 98 patrol
// routes live in the generated table, Kit/tools/
// gen_patrol_data.py); detection (the encounter director).

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoCombatTypes.h"
#include "EchoCompanionComponent.generated.h"

DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnCompanionEvent);

UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
class ECHO_API UEchoCompanionComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	UEchoCompanionComponent();

	virtual void TickComponent(float DeltaTime, ELevelTick TickType,
		FActorComponentTickFunction* ThisTickFunction) override;

	// -- Mirrored routes (patrols.py, verbatim) ---------------------------
	// The courier's route: bodega -> yard -> service door.
	static TArray<FVector> GetCourierRoute();
	// The medic's route: the Q_LAB_MEDIC.B2 checklist. The Escort
	// mode follows its leader, not this route — the route is here
	// for the quest director to use when the medic leads instead.
	static TArray<FVector> GetMedicRoute();

	// -- Setup (set by the quest director, or in the editor) --------------
	// Which behaviour this companion runs.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	EEchoCompanionMode Mode = EEchoCompanionMode::Follow;

	// The actor to follow (Follow / Escort) or to wait for
	// (Courier). Unset in the editor, it resolves to the player
	// pawn in BeginPlay — a companion follows the player unless
	// the quest director says otherwise.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	TObjectPtr<AActor> Leader = nullptr;

	// Walk speed in cm/s. SetMode applies the patrols.py default
	// for the mode (Follow 220, Escort 180, Courier 120); editable
	// afterwards for tuning. Applied to the owner's movement
	// component on StartCompanion.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	float Speed = EchoCombat::CompanionFollowSpeed;

	// Stop this far from the leader (Follow 300, Escort 250).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	float StopDistance = EchoCombat::CompanionFollowStopDistance;

	// Further than this, the escort stops and waits (1200). Only
	// used in Escort mode.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	float MaxDistance = EchoCombat::CompanionEscortMaxDistance;

	// Further than this behind, the courier waits at the next
	// waypoint (1500). Only used in Courier mode.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	float WaitDistance = EchoCombat::CompanionCourierWaitDistance;

	// The route the courier walks, in order ("once"). SetMode
	// loads COURIER_ROUTE when this is empty.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	TArray<FVector> Waypoints;

	// How close the owner must get to a waypoint to count as
	// arrived (courier mode).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	float ArriveDistance = 50.0f;

	// How often a moving leader is re-pathed, in seconds (the
	// leader moves, so a single MoveToLocation goes stale fast).
	// The AI controller's Chase uses the same 0.5 s.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	float RepathInterval = 0.5f;

	// Start following from BeginPlay when a leader is already set.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Companions")
	bool bAutoStart = true;

	// -- Live state ---------------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Companions")
	EEchoCompanionStatus Status = EEchoCompanionStatus::Idle;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Companions")
	bool bCompanionActive = false;

	// -- Events ---------------------------------------------------------------
	// The companion stopped because the player is too far away
	// (escort past max_dist, courier past wait_dist). The quest
	// director listens to this and warns the player — the
	// component never warns on its own.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Companions")
	FOnCompanionEvent OnCompanionWaiting;

	// The companion is moving toward its leader again.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Companions")
	FOnCompanionEvent OnCompanionFollowing;

	// The escort is close beside the player.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Companions")
	FOnCompanionEvent OnCompanionWithYou;

	// A courier reached the last waypoint of its route.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Companions")
	FOnCompanionEvent OnRouteFinished;

	// -- Control ---------------------------------------------------------------
	// Apply a mode: sets the patrols.py defaults for speed,
	// stop / max / wait distances, and loads COURIER_ROUTE for a
	// courier with no waypoints yet. Does not start moving —
	// call StartCompanion.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Companions")
	void SetMode(EEchoCompanionMode NewMode);

	// Start (or resume) the companion behaviour. Resolves the
	// leader to the player pawn when unset. Returns false when
	// there is no leader, or (courier) no route.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Companions")
	bool StartCompanion();

	// Halt movement and stay put. The courier's route position is
	// kept, so StartCompanion resumes from the same waypoint.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Companions")
	void StopCompanion();

	// -- Queries ------------------------------------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Companions")
	bool IsFollowing() const { return Status == EEchoCompanionStatus::Following; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Companions")
	bool IsWaiting() const { return Status == EEchoCompanionStatus::Waiting; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Companions")
	int32 GetCurrentWaypointIndex() const { return CurrentWaypointIndex; }

protected:
	virtual void BeginPlay() override;

	// The leader's location, or ZeroVector when there is none.
	FVector GetLeaderLocation() const;

	// Resolve an unset Leader to the player pawn.
	void ResolveLeader();

	// Apply Speed to the owner's movement component, when the
	// owner is a character.
	void ApplySpeed();

	// Set the status, broadcasting the matching event when it
	// actually changes.
	void SetStatus(EEchoCompanionStatus NewStatus);

	// One tick of Follow / Escort behaviour (a moving leader).
	void TickFollower(float DeltaTime);

	// One tick of Courier behaviour (a waypoint route).
	void TickCourier(float DeltaTime);

	// Issue a MoveToLocation for a target, through the owner's AI
	// controller. Returns false when there is no controller to
	// move through (the owner then stands still — it never
	// teleports).
	bool RequestMoveTo(FVector Target, float AcceptanceRadius);

	// Stop the owner's current pathfinding move, if any.
	void StopOwnerMovement();

	// The courier arrived at the current waypoint: advance, or
	// finish the route.
	void ArriveAtWaypoint();

	int32 CurrentWaypointIndex = 0;

	// Seconds since the last MoveToLocation for a moving leader.
	float TimeSinceRepath = 0.0f;

	// Seconds since the current MoveToLocation was issued. The
	// arrival poll only trusts the controller's idle status after
	// this grace, so a request still starting up is not read as
	// "already arrived".
	float TimeSinceMoveRequest = 0.0f;

	bool bMoveRequested = false;
};
