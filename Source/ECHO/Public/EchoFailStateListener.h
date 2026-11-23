// Fail-state listener for ECHO (Unreal 5.8).
//
// ECHO-CODE-7. Listens to every encounter director's OnEncounterFailed
// broadcast and replays the checkpoint beat: the player goes back to
// where they were when the encounter began, the encounter re-arms
// from its checkpoint, and the fight runs again. Being seen resets
// the beat, never a death — there is no player health system, and
// this class never damages or kills the player.
//
// What this class owns:
//   - binding to the directors in this world (BeginPlay scans for
//     placed directors; BindDirector covers a director spawned at
//     runtime, after BeginPlay — a level script that spawns a
//     director must call it, or the fail state broadcasts to
//     nobody and the encounter sits Failed until something else
//     re-arms it).
//   - the checkpoint replay itself: teleport the player to the
//     checkpoint the director recorded at encounter start, zero
//     their velocity, reset the encounter and re-arm it with the
//     same encounter id. The replay is guarded against re-entrancy
//     (bReplaying) and against a director that already recovered
//     (the handler only acts while the director is in Failed
//     state), so a second broadcast for the same failure is a
//     no-op instead of a second teleport.
//   - the failure count (FailCount / LastFailedEncounterId /
//     LastCheckpointBeat), exposed for the HUD ("Seen — back to
//     the checkpoint").
//
// What the checkpoint is: the player's position and rotation at the
// moment the encounter began (the director records them in
// BeginEncounterById as CheckpointPlayerLocation /
// CheckpointPlayerRotation). It is NOT the beat's trigger centre —
// the Python directors do not carry a per-beat player start in the
// C++ data, so encounter-start position is the honest, available
// checkpoint. If the player had no position (no player character
// when the encounter began), the replay still resets and re-arms
// the encounter, and logs that the teleport was skipped.
//
// What it deliberately does NOT own: detection (the director), the
// fail-state decision (the director's TriggerFailState), the save
// (no autosave on failure — the checkpoint is the encounter start,
// not a save slot), or the HUD (OnCheckpointReplayed is the hook).

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoFailStateListener.generated.h"

class AEchoCharacter;
class AEchoEncounterDirector;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCheckpointReplayed, FName, EncounterId, FName, CheckpointBeat);

UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
class ECHO_API UEchoFailStateListener : public UActorComponent
{
	GENERATED_BODY()

public:
	UEchoFailStateListener();

	virtual void BeginPlay() override;

	// -- Setup ---------------------------------------------------------------
	// Bind one director's OnEncounterFailed to this listener. Called
	// for every placed director in BeginPlay; call it by hand for a
	// director spawned at runtime. Binding the same director twice
	// is harmless — the handler ignores a director that is not in
	// Failed state.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void BindDirector(AEchoEncounterDirector* Director);

	// -- Live state ------------------------------------------------------------
	// How many times any encounter has failed since this session
	// began (a failed stealth run, a spotted approach — the count
	// the HUD can show, not a death counter: there are no deaths).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	int32 FailCount = 0;

	// The last encounter that failed, and the checkpoint beat it
	// replayed from.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FName LastFailedEncounterId;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FName LastCheckpointBeat;

	// -- Events ------------------------------------------------------------------
	// Fired after a checkpoint replay completes (player restored,
	// encounter re-armed). The HUD listens here.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnCheckpointReplayed OnCheckpointReplayed;

	// -- Control -------------------------------------------------------------------
	// The fail-state handler, bound to OnEncounterFailed. A dynamic
	// multicast delegate returns void, so this is void — the work
	// (and the bool result) lives in ReplayCheckpoint, which a
	// level Blueprint can also call by hand.
	UFUNCTION(Category = "ECHO|Combat")
	void HandleEncounterFailed(FName EncounterId, FName CheckpointBeat);

	// Replay one failed encounter from its checkpoint: restore the
	// player, reset and re-arm the encounter, count the failure.
	// Returns true when the replay actually ran. A second broadcast
	// for the same failure, or a broadcast for a director that
	// already recovered, returns false and does nothing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool ReplayCheckpoint(FName EncounterId, FName CheckpointBeat);

protected:
	// Find the director for an encounter id, preferring one in
	// Failed state. Null when no director in this world carries
	// that id (a stale broadcast, or a director destroyed since
	// the failure).
	AEchoEncounterDirector* FindDirectorById(FName EncounterId) const;

	// Restore the player to the checkpoint the director recorded:
	// teleport to CheckpointPlayerLocation / Rotation and zero
	// velocity. Returns false when there is no player or no
	// checkpoint to restore to (the encounter is still re-armed).
	bool RestorePlayerToCheckpoint(AEchoEncounterDirector* Director) const;

	// The player. Resolved from the first player controller when
	// unset.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<AEchoCharacter> PlayerCharacter = nullptr;

	// True while a replay is running, so a broadcast that arrives
	// mid-replay (a second enemy hitting 100 in the same tick)
	// does not start a second teleport.
	bool bReplaying = false;

	void ResolvePlayer();
};
