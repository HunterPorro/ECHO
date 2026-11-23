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
//     checkpoint beat and the fail-state listener (ECHO-CODE-7,
//     UEchoFailStateListener, owned by the game mode) replays it.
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
//   - the checkpoint: the player's position and rotation at
//     encounter start, recorded in BeginEncounterById. The
//     fail-state listener teleports the player back to it on a
//     failed encounter.
//
// What it deliberately does NOT own: tool effects on the director
// (TODO (ECHO-CODE-5)), and the player health system (there is
// none yet — the fail state is a reset, never a death).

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
	// A spawned AEchoEnemy faces along its patrol route while
	// patrolling (the movement component orients it to velocity)
	// and toward the player while chasing; this value is the
	// data-only mirror the HUD reads.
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

	// Taken down non-lethally (ECHO-CODE-6): the enemy is out of
	// the fight and counts as cleared for its wave, but its actor
	// stays in the world — knocked out, not destroyed. bAlive is
	// false (the director's detection, tick, and wave-clear loops
	// all skip it), Health is left as it was (the enemy was not
	// hurt, it was knocked out), and the pawn's own
	// bIncapacitated flag mirrors this one.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bIncapacitated = false;

	// Most recent stimulus: where the player was last seen, or the
	// noise most recently heard, in world space. The AI controller
	// walks here when it investigates. Updated by the director, not
	// by the enemy — the director is the single source of truth
	// for detection.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FVector LastStimulusLocation = FVector::ZeroVector;

	// World time (seconds) the stimulus above was recorded at.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float LastStimulusTime = 0.0f;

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
	// but nothing visible spawns. Set it to AEchoEnemy (or a
	// Blueprint child of it) and the director spawns real enemies
	// with the patrol component and the AI controller (code sprint
	// 3, see Docs/cpp-ai.md).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TSubclassOf<APawn> EnemyClass;

	// Patrol route from the generated table (Kit/tools/
	// gen_patrol_data.py, 98 routes), assigned to spawned AEchoEnemy
	// pawns. NAME_None = no route: the enemy stands at its cover
	// point, as in sprint 2. Set in the editor, per encounter
	// placement — the encounter spec does not carry a route, because
	// a route belongs to a place, not to a fight.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName PatrolRouteId;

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

	// The checkpoint for this encounter (ECHO-CODE-7): the player's
	// position and rotation at the moment the encounter began,
	// recorded in BeginEncounterById. The fail-state listener
	// teleports the player back here on a failed encounter. Zero
	// when the encounter began with no player character — the
	// listener then re-arms the encounter without moving the
	// player.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FVector CheckpointPlayerLocation = FVector::ZeroVector;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FRotator CheckpointPlayerRotation = FRotator::ZeroRotator;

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

	// Take an enemy down without killing it (ECHO-CODE-6): the
	// enemy is knocked out — it stays in the world, stops
	// patrolling and stops detecting, and counts as cleared for
	// its wave. Its actor is NOT destroyed. Returns false when the
	// actor is not one of this encounter's enemies, or is already
	// incapacitated.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool ApplyNonLethalToEnemy(APawn* Enemy);

	// True when the actor is one of this encounter's enemies and
	// is currently incapacitated (knocked out, still in the world).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool IsEnemyIncapacitated(APawn* Enemy) const;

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

	// -- Per-enemy reads (the AI controller's interface to this
	// director). Each takes a spawned enemy pawn and returns -1 /
	// Calm / ZeroVector when the pawn is not one of this
	// encounter's enemies. The controller reads these every tick;
	// it never computes detection itself.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	float GetEnemyHealth(APawn* Enemy) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	float GetEnemySuspicion(APawn* Enemy) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	EEchoAlertLevel GetEnemyAlertLevel(APawn* Enemy) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	FVector GetEnemyLastStimulusLocation(APawn* Enemy) const;

	// Index of a spawned enemy in the Enemies array, or INDEX_NONE.
	int32 FindEnemyIndex(APawn* Enemy) const;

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
	// NoiseLocation is where the noise came from (the player for
	// sprint noise, the event location for glass / gunshots): the
	// enemy's LastStimulusLocation is set to it, so the AI
	// controller knows where to investigate. ZeroVector means
	// "no location" — the stimulus is not updated.
	void ApplyNoiseToEnemy(int32 Index, float Amount, FVector NoiseLocation = FVector::ZeroVector);

	// Suspicion hit 100: broadcast the fail state. Never a death.
	void TriggerFailState();

	// All enemies of the active wave are down: advance, or clear.
	void CheckWaveCleared();

	// Eye position for a sight trace (actor location, or the cover
	// point for a data-only enemy).
	FVector GetEnemyEyeLocation(const FEchoEnemyState& Enemy) const;

	FVector GetPlayerLocation() const;

	void ResolvePlayer();
};
