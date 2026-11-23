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
//     timed waves, and both are set pieces now (ECHO-CODE-10):
//     BeginEncounterById hands them to the placed set-piece
//     director (AEchoSetPieceDirector), which plays the staged
//     piece for the encounter's checkpoint beat (or the piece
//     pinned on SetPieceId). No piece staged for the beat means
//     the encounter runs as a data-only set piece and still
//     completes through MarkBeatComplete.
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
// What it deliberately does NOT own: the player health system
// (there is none yet — the fail state is a reset, never a death).
// Tool effects live here since code sprint 8 (ECHO-CODE-5):
// flares pull patrols, smoke caps sight lines — both through the
// director, never around it.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoCombatTypes.h"
#include "EchoToolEffects.h"
#include "EchoEncounterDirector.generated.h"

class AEchoCharacter;
class AEchoSetPieceDirector;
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

// One smoke cloud (code sprint 8, ECHO-CODE-5): a popped smoke
// canister. While it lasts, every sight line that starts or ends
// inside it is capped at SmokeSightRangeCm (800 cm — weapons.py
// smoke_canister note: "drops every sight line in the room to
// 800 cm for the crossing"). The cloud covers its own range
// (SmokeRadiusCm, also 800 cm) around its centre and expires
// after SmokeDurationSeconds.
USTRUCT(BlueprintType)
struct FEchoSmokeCloud
{
	GENERATED_BODY()

	// Where the canister popped, in world space.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FVector Location = FVector::ZeroVector;

	// The cloud's radius in cm (the tool's range, 800).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float RadiusCm = EchoCombat::SmokeRadiusCm;

	// Sight lines inside the cloud are capped at this range, in cm.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float SightRangeCm = EchoCombat::SmokeSightRangeCm;

	// Seconds until the cloud clears.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	float RemainingSeconds = EchoCombat::SmokeDurationSeconds;
};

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

	// Set piece to play for a spider / elevator encounter
	// (ECHO-CODE-10), e.g. "campus_siege". NAME_None = no pinned
	// piece: the director plays the piece staged for this
	// encounter's checkpoint beat instead, and logs it when no
	// piece is staged for that beat. Ignored for other kinds.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName SetPieceId;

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

	// Active smoke clouds (code sprint 8): popped canisters that
	// have not expired yet. Expired in Tick, cleared in
	// ResetEncounter.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TArray<FEchoSmokeCloud> ActiveSmokeClouds;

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

	// -- Tool effects (code sprint 8, ECHO-CODE-5) -------------------------
	// A fired flare (weapons.py flare_gun: "pulls a patrol toward
	// the light and away from Josh, for one crossing"). Every
	// living enemy within FlareRangeCm (1500) of the flare has
	// its suspicion raised to at least the Suspicious threshold
	// (30) and its last stimulus set to the flare — so the AI
	// controller walks there to investigate instead of watching
	// the player. Returns how many enemies were pulled. Never
	// lowers suspicion, never pushes an enemy to Hunting on its
	// own (30 is Suspicious, not 100).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	int32 ApplyFlare(FVector Location);

	// A popped smoke canister (weapons.py smoke_canister: "drops
	// every sight line in the room to 800 cm for the crossing").
	// Adds a cloud at Location that lasts DurationSeconds
	// (SmokeDurationSeconds, 20 s, is a design value — the Python
	// directors give no duration). Returns false when the
	// encounter is not active; the cloud still expires on its own
	// when the encounter ends.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool ApplySmoke(FVector Location, float DurationSeconds = EchoCombat::SmokeDurationSeconds);

	// True when the location is inside any active smoke cloud.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool IsLocationInSmoke(FVector Location) const;

	// The sight range one enemy gets right now: the
	// difficulty-scaled spec range, capped at SmokeSightRangeCm
	// (800) when the player or the enemy is inside a smoke
	// cloud. Smoke never touches hearing — the noise range checks
	// in Tick and ReportNoise use the plain difficulty range.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	float GetEffectiveSightRange(const FEchoEnemyState& Enemy) const;

	// The smoke clouds currently active (for the HUD / FX).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	TArray<FEchoSmokeCloud> GetActiveSmokeClouds() const { return ActiveSmokeClouds; }

	// -- Tool visuals (code sprint 14, ECHO-CODE-14) ----------------------
	// The flare light + smoke emitter (UEchoToolEffects): the
	// picture for the fiction ApplyFlare / ApplySmoke already
	// apply. Owned by this director (CreateDefaultSubobject, the
	// same shape as the set-piece director's convoy chase) and
	// ticked from this director's Tick. Level code reads the
	// active visuals through these getters; the HUD reads the
	// mechanical clouds above.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<UEchoToolEffects> ToolEffects = nullptr;

	// The flare lights currently burning (one per fired flare).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	TArray<FEchoFlareVisual> GetActiveFlareVisuals() const;

	// The smoke emitters currently clearing (one per popped
	// canister whose template was assigned).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	TArray<FEchoSmokeVisual> GetActiveSmokeVisuals() const;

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

	// The placed set-piece director in this world, or nullptr when
	// no level placed one (ECHO-CODE-10). Spider / elevator
	// encounters hand themselves to it in BeginEncounterById.
	AEchoSetPieceDirector* FindSetPieceDirector() const;

protected:
	virtual void BeginPlay() override;

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode, or no game
	// mode at all in a test harness) and NAME_None-guarded
	// (the 10 oldest encounters have no checkpoint beat) —
	// a failed autosave never fails the beat: OnBeatCompleted
	// returns void and SaveToSlot's failure is a log, not an
	// exception. The encounter's own state is already Cleared
	// when this runs, so a report that somehow fires twice
	// re-marks an already-complete beat (a TSet add) and
	// re-writes the same autosave slot.
	void ReportBeatCompleted(FName BeatId) const;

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
