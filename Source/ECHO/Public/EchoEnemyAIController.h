// Enemy AI controller for ECHO (Unreal 5.8).
//
// A pure C++ state machine — no Behaviour Tree assets. The four
// states and their transitions:
//
//   Patrol      -> the patrol component walks the route. Entered on
//                  spawn, and on return from Return.
//   Investigate -> the director's suspicion crossed 30 (Suspicious):
//                  walk to the last stimulus (the place the player
//                  was seen, or the noise that was heard) and look
//                  around. When the patrol component reports the
//                  investigate finished -> Return.
//   Chase       -> suspicion crossed 60 (Alerted) or 100 (Hunting):
//                  run at the player (AlertRunSpeed). Re-pathed
//                  every 0.5 s, because the player moves. At 100
//                  the director fires the fail state, so a Chase
//                  at Hunting is brief by design.
//   Return      -> suspicion decayed back to Calm while the enemy
//                  is off its route: walk to the nearest waypoint
//                  and resume the route. When the patrol component
//                  reports the return finished -> Patrol.
//
// Transitions are driven by the director's suspicion level, read
// every tick — the director is the single source of truth for
// detection (range + cone + line trace, 45 %/s while seen, 6 %/s
// decay while hidden). The controller never computes sight itself,
// so the C++ and the Python directors cannot disagree about
// whether the player was seen.
//
// A Behaviour Tree can replace this later if Hunter prefers one:
// the states map 1:1 onto BT tasks (patrol / investigate / chase /
// return) and the director's alert level is the blackboard key.
// Nothing else in the game reads the controller's state — the HUD
// reads the director — so the swap is contained here.
//
// An incapacitated enemy (ECHO-CODE-6) never reaches this
// controller's Tick: AEchoEnemy::IsAlive() is false once knocked
// out, so Tick returns early and the pawn stands where it fell.
// What this class deliberately does NOT own: detection (the
// director) or route following (the patrol component).

#pragma once

#include "CoreMinimal.h"
#include "AIController.h"
#include "EchoCombatTypes.h"
#include "EchoEnemyAIController.generated.h"

class AEchoEnemy;
class AEchoEncounterDirector;
class UEchoPatrolComponent;

// The AI states. Patrol / Investigate / Chase / Return.
UENUM(BlueprintType)
enum class EEchoAIState : uint8
{
	Patrol UMETA(DisplayName = "Patrol"),
	Investigate UMETA(DisplayName = "Investigate"),
	Chase UMETA(DisplayName = "Chase"),
	Return UMETA(DisplayName = "Return")
};

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnAIStateChanged, EEchoAIState, NewState);

UCLASS()
class ECHO_API AEchoEnemyAIController : public AAIController
{
	GENERATED_BODY()

public:
	AEchoEnemyAIController();

	virtual void Tick(float DeltaTime) override;

	// -- State ---------------------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	EEchoAIState CurrentState = EEchoAIState::Patrol;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|AI")
	FOnAIStateChanged OnAIStateChanged;

	// -- Tuning ---------------------------------------------------------------
	// How often Chase re-paths to the player, in seconds. The player
	// moves, so a single MoveToActor goes stale fast.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|AI")
	float ChaseRepathInterval = 0.5f;

	// -- Control ---------------------------------------------------------------
	// Move the state machine to a new state (drives the patrol
	// component / movement for the new state). Called by Tick from
	// the director's alert level, and by the patrol component's
	// completion events.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	void SetState(EEchoAIState NewState);

protected:
	virtual void OnPossess(APawn* InPawn) override;

	// The patrol component finished investigating: go home.
	UFUNCTION()
	void HandleInvestigateComplete();

	// The patrol component reached the route again: patrol.
	UFUNCTION()
	void HandleReturnedToPatrol();

	// Read the director's alert level for this enemy and move the
	// state machine. Returns false when there is no enemy or no
	// director (a placed enemy with no encounter stays patrolling).
	bool UpdateStateFromDirector(float DeltaTime);

	// Start / stop the movement for the current state.
	void EnterPatrol();
	void EnterInvestigate();
	void EnterChase();
	void EnterReturn();

	// The enemy pawn this controller possesses (cached on possess).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	TObjectPtr<AEchoEnemy> EnemyPawn = nullptr;

	// The director that owns this enemy (cached from the pawn).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	TObjectPtr<AEchoEncounterDirector> OwningDirector = nullptr;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	TObjectPtr<UEchoPatrolComponent> PatrolComponent = nullptr;

	// Seconds since Chase last re-pathed to the player.
	float ChaseRepathTimer = 0.0f;
};
