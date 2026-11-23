// Encounter director for ECHO (Unreal 5.8).
//
// One encounter at runtime: it reads a spec from the generated data
// table (Kit/tools/gen_encounter_data.py — the same 72 encounters
// the Python directors hold), spawns enemies at cover, runs
// detection, triggers the fail state, and exposes the fairness data.
//
// What this class owns:
//   - the encounter state machine: Inactive -> Active -> Cleared,
//     or Active -> Failed. Being seen resets the beat, never a
//     death — the fail state broadcasts OnEncounterFailed with the
//     checkpoint beat and the game mode / level Blueprint replays
//     it (TODO (ECHO-CODE-7): that listener does not exist yet).
//   - waves: firefights spawn the first wave at cover and the next
//     wave when the previous one is cleared. Stealth encounters
//     spawn ONE patrolling agent (the fiction's single agent) —
//     their waves are empty by design. Spider / elevator kinds
//     spawn no enemies: the spider is a hide and the elevator is
//     timed waves, and both stay set-piece logic in the directors
//     until the set-piece code sprint.
//   - detection, mirroring combat.py Detection exactly: suspicion
//     45 %/s while seen (scaled by difficulty), 6 %/s decay while
//     hidden, thresholds 30 / 60 / 100 -> suspicious / alerted /
//     hunting. Sight is range + cone + a line trace (the Python
//     takes los_blocked from the director; here the trace IS the
//     line of sight). Cover hides the player. Noise is discrete
//     events (glass 40, trip 25, gunshot 100) plus one design
//     value: sprinting is 25/s of noise to enemies in range (the
//     trip magnitude — flagged in Docs/cpp-combat.md, not in the
//     Python data).
//   - fairness: the spec's own VisibleCue / WarningSeconds /
//     EscapeRoute, exposed for the HUD. Warnings are design-time
//     values; the QA cases verify them in PIE.
//
// What it deliberately does NOT own: enemy AI movement and patrols
// (enemies stand at their cover points and turn toward the player
// when suspicious; patrol routes stay Python directors until the
// AI code sprint, TODO (ECHO-CODE-5)), the enemy pawn class itself
// (EnemyClass is an editable TSubclassOf<APawn>; when it is unset
// the enemies are tracked as data-only entries at their cover
// points and detection still runs from those positions), and the
// player health system (there is none yet — the fail state is a
// reset, never a death).

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoCombatTypes.h"
#include "EchoEncounterDirector.generated.h"

class AEchoCharacter;
class APawn;

// One enemy at runtime, as the director tracks it.
USTRUCT(BlueprintType)
struct FEchoEnemyState
{
	GENERATED_BODY()

	// Spawned pawn, or nullptr when EnemyClass is unset (data-only).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<APawn> SpawnedActor = nullptr;

	// Cover point label this enemy spawned at, or NAME_None.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FName CoverPointLabel;

	// World location (cover point, or the spawned actor's location).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FVector Location = FVector::ZeroVector;

	// Yaw the enemy is facing, in degrees. Set toward the player at
	// spawn; updated toward the player while suspicious or worse.
	// Patrol facing comes with the AI sprint (ECHO-CODE-5).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float FacingYaw = 0.0f;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float Health = EchoCombat::EnemyHealth;

	// Suspicion 0..100 (combat.py Detection.suspicion).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float Suspicion = 0.0f;

	// Total seconds this enemy has seen the player.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float SeenTotal = 0.0f;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	EEchoAlertLevel AlertLevel = EEchoAlertLevel::Calm;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	int32 WaveIndex = 0;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bAlive = true;

	// Taken down non-lethally (ECHO-CODE-6 owns the target state).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bIncapacitated = false;

	// False for the 10 oldest encounters, which have no cover data:
	// the enemy has no known position and cannot see the player.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bPositionKnown = true;
};

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnEncounterStarted, FName, EncounterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnEncounterFailed, FName, EncounterId, FName, CheckpointBeat);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnEncounterCleared, FName, EncounterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnEncounterWaveCleared, FName, EncounterId, int32, WaveIndex);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnEnemyAlertChanged, int32, EnemyIndex, EEchoAlertLevel, NewLevel);

UCLASS()
class ECHO_API AEchoEncounterDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoEncounterDirector();

	virtual void Tick(float DeltaTime) override;

	// -- Setup (set in the editor, per encounter placement) -------------
	// Encounter id from the generated table, e.g. "CE7_hub_icehouse".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName EncounterId;

	// Difficulty the waves and detection scale on.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	EEchoDifficultyMode Difficulty = EEchoDifficultyMode::Normal;

	// Enemy pawn class to spawn. Unset = data-only tracking: enemies
	// are recorded at their cover points and detection still runs,
	// but nothing visible spawns. The AI sprint provides the class
	// (TODO (ECHO-CODE-5)).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TSubclassOf<APawn> EnemyClass;

	// The player. Resolved from the first player controller in
	// BeginPlay when unset.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TObjectPtr<AEchoCharacter> PlayerCharacter = nullptr;

	// -- Events ------------------------------------------------------------
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnEncounterStarted OnEncounterStarted;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnEncounterFailed OnEncounterFailed;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnEncounterCleared OnEncounterCleared;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnEncounterWaveCleared OnWaveCleared;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnEnemyAlertChanged OnEnemyAlertChanged;

	// -- Runtime state -------------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FEchoEncounterSpec CurrentSpec;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	EEchoEncounterState EncounterState = EEchoEncounterState::Inactive;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TArray<FEchoEnemyState> Enemies;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	int32 ActiveWave = 0;

	// -- Control ---------------------------------------------------------------
	// Start the encounter named by EncounterId.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool BeginEncounter();

	// Start a named encounter (overrides the EncounterId property).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool BeginEncounterById(FName InEncounterId);

	// End the encounter without a result (level unloaded, beat skipped).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void EndEncounter();

	// Back to Inactive with no enemies, ready to run again.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void ResetEncounter();

	// The beat director calls this when the beat completes: the
	// encounter is cleared without a fight.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void MarkBeatComplete();

	// -- Fairness (combat_fairness.py, exposed for the HUD) --------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	FEchoEncounterFairness GetFairness() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	float GetWarningSeconds() const;

	// -- Combat hooks (called by UEchoCombatComponent) -------------------------
	// A noise event (glass 40, trip 25, gunshot 100): every living
	// enemy within detection range of the noise gains that much
	// suspicion. Returns true when any enemy heard it.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool ReportNoise(float Amount, FVector Location);

	// Damage a spawned enemy. Returns false when the actor is not one
	// of this encounter's enemies. A dead wave advances the fight.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool ApplyDamageToEnemy(APawn* Enemy, float Damage);

	// Take an enemy down without killing it. The incapacitated state
	// itself is the AI sprint's job (TODO (ECHO-CODE-6)): for now the
	// enemy is out of the fight and counts as cleared for its wave.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool ApplyNonLethalToEnemy(APawn* Enemy);

	// True when this director owns the actor as an enemy.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool HasEnemy(AActor* Actor) const;

	// The director in this world that owns the actor, or nullptr.
	static AEchoEncounterDirector* FindOwningDirector(UWorld* World, AActor* Actor);

	// -- Queries ------------------------------------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	int32 GetEnemiesAlive() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	int32 GetTotalEnemyCount() const;

	// Wave enemy counts for the current difficulty (empty for stealth).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	TArray<int32> GetWavesForDifficulty() const;

protected:
	virtual void BeginPlay() override;

	// Spawn one wave of enemies at the spec's cover points.
	void SpawnWave(int32 WaveIndex);

	// One enemy's detection step (combat.py Detection.step).
	void UpdateEnemyDetection(int32 Index, float DeltaTime);

	// Sight check: range + cone + line trace. Mirrors
	// combat.py can_see, with the trace as the line of sight.
	bool CanEnemySeePlayer(const FEchoEnemyState& Enemy) const;

	// True when the player is tucked behind a cover point on this map.
	bool IsPlayerInCover() const;

	// Apply a noise amount to one enemy and re-evaluate its level.
	void ApplyNoiseToEnemy(int32 Index, float Amount);

	// Suspicion hit 100: broadcast the fail state. Never a death.
	void TriggerFailState();

	// All enemies of the active wave are down: advance, or clear.
	void CheckWaveCleared();

	// Eye position for a sight trace (actor location, or the cover
	// point for a data-only enemy).
	FVector GetEnemyEyeLocation(const FEchoEnemyState& Enemy) const;

	FVector GetPlayerLocation() const;

	void ResolvePlayer();

	int32 FindEnemyIndex(APawn* Enemy) const;
};
