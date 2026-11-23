// Enemy pawn for ECHO (Unreal 5.8).
//
// The Death Squad agent (and, later, any other hostile NPC) as a
// real pawn: health, movement speeds, perception values, and a
// damage handler that reports to the encounter director. The
// director stays the authority for the fight — it owns the
// encounter state machine, the waves, detection, and the fail
// state — and this pawn is the body it moves around.
//
// Perception: the numbers are the director's numbers
// (combat.py Detection, via EchoCombat): sight range 2000 cm,
// half-angle 55 deg, suspicion 45 %/s while seen, 6 %/s decay
// while hidden. This pawn does NOT run its own perception: the
// director computes sight (range + cone + line trace) every tick
// and the AI controller reads the director's suspicion level.
// The enemy's DetectionRangeCm / DetectionConeDeg are the
// director's spec values copied at spawn, exposed here so the
// editor and the HUD can read what this enemy sees with.
//
// Movement speeds: patrol walk comes from the route data (Python
// routes: 60..150 cm/s); PatrolWalkSpeed is the fallback for an
// enemy with no route. AlertRunSpeed is the template run speed
// (settings.py T1_RUN_SPEED, 500 cm/s) — the enemy runs at it
// when chasing. The controller sets MaxWalkSpeed per state; this
// class only holds the values.
//
// Damage: TakeDamage forwards to the owning encounter director
// (ApplyDamageToEnemy), so waves advance and the fail state stays
// consistent. The director owns the enemy's health — this pawn
// mirrors it in Health. A dead enemy is destroyed by the director,
// never by this class. There is no player health system yet and
// the fail state is a reset, never a death, so this pawn never
// damages the player (that would need a player health system
// first).
//
// What this class deliberately does NOT own: the patrol route
// (UEchoPatrolComponent), the state machine (AEchoEnemyAIController),
// or the fall-down animation for a knocked-out enemy —
// SetIncapacitated stops the body and the thinking and drops it
// (ragdoll with a physics asset, a code-driven lying pose without
// one, since code sprint 15); a proper fall animation / montage is
// still a laptop step.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "EchoCombatTypes.h"
#include "EchoEnemy.generated.h"

class AEchoEncounterDirector;
class UEchoPatrolComponent;
struct FEchoPatrolRoute;

UCLASS()
class ECHO_API AEchoEnemy : public ACharacter
{
	GENERATED_BODY()

public:
	AEchoEnemy();

	virtual void BeginPlay() override;
	virtual float TakeDamage(float DamageAmount, FDamageEvent const& DamageEvent,
		AController* EventInstigator, AActor* DamageCauser) override;

	// -- Health (combat.py ENEMY_HEALTH, difficulty-scaled by the
	// director at spawn) ------------------------------------------------
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|AI")
	float MaxHealth = EchoCombat::EnemyHealth;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	float Health = EchoCombat::EnemyHealth;

	// -- Movement speeds ---------------------------------------------------
	// Walk speed when no route sets one (the route's own speed
	// wins when the enemy is patrolling).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|AI")
	float PatrolWalkSpeed = 120.0f;

	// Run speed when chasing the player (settings.py T1_RUN_SPEED).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|AI")
	float AlertRunSpeed = EchoCombat::AlertRunSpeed;

	// -- Perception (copied from the encounter spec at spawn) -------------
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|AI")
	float DetectionRangeCm = EchoCombat::DetectionRange;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|AI")
	float DetectionConeDeg = EchoCombat::DetectionHalfAngle;

	// -- Encounter wiring ----------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	TObjectPtr<AEchoEncounterDirector> OwningDirector = nullptr;

	// Index into the director's Enemies array, or INDEX_NONE when
	// the enemy was placed in the world, not spawned by a director.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	int32 EnemyIndex = INDEX_NONE;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	TObjectPtr<UEchoPatrolComponent> PatrolComponent = nullptr;

	// Called by the director right after spawning, once the enemy
	// is in the director's Enemies array: copies the difficulty-
	// scaled health and the spec's detection values, and hands the
	// director's patrol route (if one is set) to the patrol
	// component. Does nothing when the director is null.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	void SetupForEncounter(AEchoEncounterDirector* Director, int32 InEnemyIndex);

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	bool IsAlive() const { return Health > 0.0f && !bIncapacitated; }

	// -- Incapacitated (ECHO-CODE-6) ----------------------------------------
	// Knocked out non-lethally: the enemy stays in the world, stops
	// patrolling and stops detecting, and counts as cleared for its
	// wave — but it is not dead (Health is left as it was) and its
	// actor is not destroyed. The director sets this through
	// ApplyNonLethalToEnemy; the mirror flag in FEchoEnemyState is
	// the record the director reads.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	bool bIncapacitated = false;

	// Knock this enemy out. Stops the patrol component and any
	// in-progress movement, clears suspicion (the director already
	// did), and marks the pawn so the AI controller and TakeDamage
	// both leave it alone. Idempotent — calling it twice is safe.
	// The body also falls down (code sprint 15, ECHO-CODE-15):
	// a ragdoll when the mesh has a physics asset, a code-driven
	// lying pose when it does not. Either way the body stays in
	// the world, lying where it fell, and still counts toward
	// wave clears.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AI")
	void SetIncapacitated();

	// True when the body is lying down after a takedown — by
	// ragdoll (bRagdolled) or by the code-driven lying pose
	// (bLyingPose). False while the enemy is on its feet.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	bool bRagdolled = false;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|AI")
	bool bLyingPose = false;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	bool IsIncapacitated() const { return bIncapacitated; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	float GetHealth() const { return Health; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AI")
	float GetHealthFraction() const
	{
		return MaxHealth > 0.0f ? Health / MaxHealth : 0.0f;
	}

protected:
	// The director is the authority for death: when it kills this
	// enemy it destroys the actor. This only runs for an enemy
	// with no director (placed in the world, hit outside an
	// encounter): log and destroy, so a director-less enemy can
	// still die instead of standing at 0 health.
	void HandleDeathWithoutDirector();
};
