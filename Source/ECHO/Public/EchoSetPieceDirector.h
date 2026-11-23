// Set-piece director for ECHO (Unreal 5.8).
//
// ECHO-CODE-10. Runs one scripted set piece at runtime, from the
// generated data table (Kit/tools/gen_cinematic_data.py — the same
// 16 pieces with 97 events and 16 camera rails the Python
// directors hold). A set piece is a timed list of staged events
// (destruction / camera / slowmo / shake / light / sound /
// dialogue) tied to a beat; the director fires them in order
// while the piece runs.
//
// What this class owns:
//   - playback: PlayPiece / StopPiece / TriggerForBeat (the piece
//     staged for a beat, mirroring piece_for_beat), the timed
//     event dispatch in Tick, and the piece's end (all events
//     played, plus a 2 s tail — a design value, flagged in
//     Docs/cpp-cinematics.md).
//   - the camera rail: a camera event dollies a spawned
//     CineCameraActor along the rail until the next event (or the
//     piece end), looking along the direction of travel. The
//     director takes and restores the view target the same way
//     the cinematic director does — but it does NOT disable
//     player input: a set piece plays while the player is still
//     in the world (the convoy is a walk objective in PIE until
//     BP_Convoy exists).
//   - slow motion: a slowmo event sets the global time dilation
//     for its seconds and restores it (1.0) when the time is up.
//     Slow motion is a director time scale, not a player power.
//   - the fail-safe: FailPiece uses the spec's fail field
//     (condition + checkpoint reset text) and broadcasts
//     OnSetPieceFailed; the piece resets and can be run again.
//     A fail never kills the player — the piece resets to its
//     checkpoint beat. An event whose rail is unknown, or a piece
//     whose camera actor cannot spawn, logs a warning and the
//     piece continues with the rest — never a crash.
//   - the Code Red Convoy chase (UEchoConvoyChase): the ch. 10
//     state machine, mirroring setpieces.py ConvoyChase exactly
//     (route west to east, x 0 to x 1500; speed 1500 cm/s, never
//     below 600; a ram drops it 300; 5 defib beats clear Rivers'
//     vision from 0.2 to 1.0). The chase is driven by level /
//     quest code calling Advance / Ram / Pit / Defib / Heli; the
//     convoy_ram piece's timed events fire through the normal
//     event path. Since code sprint 18 (ECHO-CODE-18) the chase
//     also drives the vehicle actors when the level assigns
//     them through SetVehicles — the lead car (BP_Convoy),
//     the ram car (BP_RamCar), and the helicopter — so Advance
//     moves the lead car to the next waypoint, Ram drops the
//     ram car's speed, Pit flips it, and Heli flies the
//     helicopter ahead. With no vehicles assigned the chase
//     works exactly as before (a walk objective in PIE).
//   - the destruction hook (UEchoDestruction, ECHO-CODE-18):
//     a destruction event fractures the geometry the event
//     names — the per-label collection first, then every
//     collection on the actors tagged "Destruction_<PieceId>"
//     — and falls back to the paper-tear ripple material
//     broadcast when there is no geometry at all. The piece
//     still plays either way.
//   - the four set-piece state machines (ECHO-CODE-12, code
//     sprint 12): UEchoPortalSurge (lab_portal), UEchoBreachRun
//     (campus_siege), UEchoTermiteWatch (gombe_mound),
//     UEchoLockHold (trial1_lock) — the setpieces.py machines
//     ported to C++ exactly. PlayPiece resets the machine for a
//     fresh run; a machine reset fails the piece through
//     FailPiece with the spec's checkpoint reset text.
//
// What it deliberately does NOT own: the destruction's
// geometry-collection assets (UEchoDestruction, code sprint 18,
// fractures what the designer assigns — the collections
// themselves are still the laptop step; a destruction event
// with no geometry fires the fallback broadcast and the piece
// still plays), the vehicle meshes (the chase drives the cars
// and the helicopter since code sprint 18 — the BP_Convoy /
// BP_RamCar / helicopter meshes are still the laptop step), the
// sound assets (a set-piece sound event's detail is free text,
// not an SFX_EVENTS key — the audio director plays it only on
// an exact key match and otherwise broadcasts
// OnSetPieceSoundUnresolved for the level), the dialogue lines
// (broadcast for the subtitle HUD; no VO is keyed by line), or
// the timed events' staging beyond firing them in order (the
// machines are the interactive state; the events are the
// staging). The light and sound events ARE wired since code
// sprint 17 (ECHO-CODE-17): they call into the game mode's
// audio director (UEchoAudioDirector), which scales the tagged
// lights and plays the matched sounds — the assets themselves
// (the light actors' tags, the USoundBase per id) are still the
// laptop step.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoSetPieceData.h"
#include "EchoSetPieceDirector.generated.h"

class ACineCameraActor;
class AEchoConvoyCar;
class AEchoHelicopter;
class APlayerController;
class UEchoAudioDirector;
class UEchoBreachRun;
class UEchoDestruction;
class UEchoLockHold;
class UEchoPortalSurge;
class UEchoStateMachine;
class UEchoTermiteWatch;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSetPieceStarted, FName, PieceId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSetPieceFinished, FName, PieceId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnSetPieceFailed, FName, PieceId, FString, FailCondition, FString, CheckpointReset);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnSetPieceEvent, FName, PieceId, FName, Label, FName, Kind, FString, Detail);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSetPieceShake, float, Strength);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSetPieceCameraRail, FName, RailId);

// The Code Red Convoy chase (setpieces.py ConvoyChase), as a
// UObject the set-piece director owns. Pure state machine: no
// vehicle asset is needed to drive it — BP_Convoy is a laptop
// step, and until then the chase plays as a walk objective while
// this object tracks the route, the speed, the rams, the PITs,
// and Rivers' vision.
UCLASS(BlueprintType)
class ECHO_API UEchoConvoyChase : public UObject
{
	GENERATED_BODY()

public:
	// Waypoint index into the convoy route (0 = the wheel, 3 = the gates).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	int32 RouteIndex = 0;

	// Speed in cm/s. Starts at 1500, never below 600.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	float Speed = FEchoSetPieceData::ConvoySpeedStart;

	// Current phase: approach / ram / pit / heli / defib / gates.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	FName Phase = FName(TEXT("approach"));

	// Rams taken, PITs landed, defib beats given.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	int32 Rams = 0;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	int32 Pits = 0;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	int32 DefibBeats = 0;

	// Rivers' first-person view clarity (1.0 = clear). Starts at
	// 1.0; the first defib drops it to 0.2 and each beat after
	// clears it a little more, to 1.0 after 5 beats.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	float Vision = 1.0f;

	// True once the convoy reaches the gates.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	bool bDone = false;

	// Move one waypoint down the road. Returns false when the
	// convoy is already at the gates.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool Advance();

	// A ram car hits the ambulance: speed drops 300 (never below
	// the minimum), slow motion fires.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool Ram();

	// PIT the escort car: it flips, slow motion, convoy keeps moving.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool Pit();

	// One defib beat on Rivers: his blurry first-person view
	// clears a little. Returns false after the 5th beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool Defib();

	// Helicopter support walks fire ahead of the convoy.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool Heli();

	// Current route location (the waypoint the convoy is at).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	FVector GetLocation() const;

	// One-line status, mirroring ConvoyChase.status().
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	FString Status() const;

	// Assign the vehicle actors the chase drives (code sprint
	// 18, ECHO-CODE-18): the lead car (BP_Convoy — the
	// ambulance), the ram car (BP_RamCar — the German escort
	// car), and the helicopter covering the convoy. Level code
	// calls this after placing the actors (or in the level
	// Blueprint); any of the three may be null — the chase
	// drives only the ones it has, and works exactly as before
	// with none assigned.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	void SetVehicles(AEchoConvoyCar* InLeadCar, AEchoConvoyCar* InRamCar, AEchoHelicopter* InHelicopter);

	// The lead car (BP_Convoy), or nullptr when none is
	// assigned. Advance moves it to the next waypoint and
	// drives it at the chase speed; reaching the gates stops it.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<AEchoConvoyCar> LeadCar = nullptr;

	// The ram car (BP_RamCar), or nullptr when none is
	// assigned. Ram() drops its speed 300 and broadcasts;
	// Pit() flips it and stops it.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<AEchoConvoyCar> RamCar = nullptr;

	// The helicopter covering the convoy, or nullptr when none
	// is assigned. Heli() flies it 500 cm ahead of the convoy
	// and 300 cm up, and hovers it there.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<AEchoHelicopter> Helicopter = nullptr;
};

UENUM(BlueprintType)
enum class EEchoSetPieceState : uint8
{
	Idle,
	Playing,
	Finished,
	Failed
};

UCLASS()
class ECHO_API AEchoSetPieceDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoSetPieceDirector();

	virtual void Tick(float DeltaTime) override;

	// Play a set piece by id. Returns false when the id is
	// unknown. A piece already playing is stopped first (camera
	// restored, slow motion restored) and then the new one starts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool PlayPiece(FName PieceId);

	// Play the piece staged for a beat (mirrors piece_for_beat).
	// Returns false when no piece is staged for that beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	bool TriggerForBeat(FName BeatId);

	// Stop the current piece without finishing it: camera and slow
	// motion are restored, no delegate fires.
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	void StopPiece();

	// Fail the current piece: the spec's fail field is the
	// condition and the checkpoint reset text, and OnSetPieceFailed
	// broadcasts both. The piece resets and can be run again — a
	// fail never kills the player. A no-op when nothing is playing,
	// or when the piece has no fail field (the four original
	// pieces predate it: they log the reason and stop instead).
	UFUNCTION(BlueprintCallable, Category = "ECHO|SetPiece")
	void FailPiece(const FString& Reason);

	// True while a piece is playing.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	bool IsPlaying() const;

	// The piece currently playing, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	FName GetCurrentPieceId() const;

	// Fired when a piece starts playing.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|SetPiece")
	FOnSetPieceStarted OnSetPieceStarted;

	// Fired when a piece plays all its events (plus the tail).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|SetPiece")
	FOnSetPieceFinished OnSetPieceFinished;

	// Fired when a piece fails: the piece id, the fail condition,
	// and the checkpoint reset text.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|SetPiece")
	FOnSetPieceFailed OnSetPieceFailed;

	// Fired for every staged event as it comes due: the piece id,
	// the event label, its kind, and its detail. Light, sound,
	// and destruction events are wired since code sprints 17–18
	// (the audio director scales the lights and plays the
	// matched sounds; the destruction hook fractures the
	// geometry) — but the broadcast still fires for every kind,
	// so a level that already acts on the hook keeps working.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|SetPiece")
	FOnSetPieceEvent OnSetPieceEvent;

	// Fired for a shake event, with its strength (0-1). The HUD /
	// level applies the camera shake; the director never assumes
	// a shake class exists.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|SetPiece")
	FOnSetPieceShake OnSetPieceShake;

	// Fired when a camera event starts a rail dolly, with the rail id.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|SetPiece")
	FOnSetPieceCameraRail OnSetPieceCameraRail;

	// The Code Red Convoy chase this director owns. Created with
	// the director, so it exists before any level's BeginPlay runs.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<UEchoConvoyChase> ConvoyChase = nullptr;

	// The destruction hook this director owns (code sprint 18,
	// ECHO-CODE-18). Created with the director, so it exists
	// before any level's BeginPlay runs. FireEvent calls it for
	// destruction events; the level reads it for the fractured
	// / fallback delegates.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<UEchoDestruction> Destruction = nullptr;

	// The destruction hook (code sprint 18).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	UEchoDestruction* GetDestruction() const { return Destruction; }

	// The four set-piece state machines (ECHO-CODE-12), created
	// with the director like the convoy chase. Level / quest code
	// drives them through the getters below; PlayPiece resets the
	// machine for the piece being played, and a machine reset
	// fails that piece (see HandleMachineReset).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<UEchoPortalSurge> PortalSurge = nullptr;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<UEchoBreachRun> BreachRun = nullptr;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<UEchoTermiteWatch> TermiteWatch = nullptr;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<UEchoLockHold> LockHold = nullptr;

	// The state machine for a piece, or nullptr when the piece
	// has none (lab_portal -> PortalSurge, campus_siege ->
	// BreachRun, gombe_mound -> TermiteWatch, trial1_lock ->
	// LockHold; the other twelve pieces are timed events only).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	UEchoStateMachine* FindMachineForPiece(FName PieceId);

	// The portal-surge machine (piece lab_portal, beat S01).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	UEchoPortalSurge* GetPortalSurge() const { return PortalSurge; }

	// The breach-run machine (piece campus_siege, beat J17.1).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	UEchoBreachRun* GetBreachRun() const { return BreachRun; }

	// The termite-watch machine (piece gombe_mound, beat H24B.4).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	UEchoTermiteWatch* GetTermiteWatch() const { return TermiteWatch; }

	// The lock-hold machine (piece trial1_lock, beat B06).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|SetPiece")
	UEchoLockHold* GetLockHold() const { return LockHold; }

	// The camera this director drives during a rail dolly. Spawned
	// on the first camera event, destroyed when the piece ends.
	// Null when no rail is running.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|SetPiece")
	TObjectPtr<ACineCameraActor> SetPieceCamera = nullptr;

protected:
	virtual void BeginPlay() override;

private:
	// Current playback state.
	EEchoSetPieceState SetPieceState = EEchoSetPieceState::Idle;

	// The piece playing now (a copy of the generated spec).
	FEchoSetPieceSpec CurrentSpec;

	// Seconds since the piece started.
	float ElapsedSeconds = 0.0f;

	// Index of the next event to fire.
	int32 NextEventIndex = 0;

	// Seconds of slow motion left (0 = normal time). A slowmo
	// event sets the global time dilation and this timer; when it
	// reaches 0 the dilation is restored to 1.0. The timer counts
	// on REAL time (GetRealTimeSeconds), not the dilated Tick
	// delta — a 2 s slowmo at 0.25 must end after 2 real seconds,
	// not 8.
	float SlowmoRemainingSeconds = 0.0f;

	// Real-time clock for the slowmo timer above.
	float LastRealTimeSeconds = 0.0f;

	// The rail currently being dollied, and when it started.
	// Null rail = no dolly running.
	const FEchoCameraRail* ActiveRail = nullptr;
	float RailStartSeconds = 0.0f;
	float RailWindowSeconds = 0.0f;

	// The player controller whose view target a rail dolly
	// borrowed, and the view target to restore.
	TObjectPtr<APlayerController> RailController = nullptr;
	TObjectPtr<AActor> SavedViewTarget = nullptr;

	// Tail after the last event before the piece finishes (a
	// design value — the Python directors carry no tail; the
	// last event's dust and dialogue need a beat to land).
	static constexpr float PieceEndTailSeconds = 2.0f;

	// Fire one staged event (dispatch by kind).
	void FireEvent(const FEchoSetPieceEvent& Event);

	// Start a rail dolly for a camera event: take the view target
	// and dolly along the rail until the next event (or the piece
	// end). An unknown rail id logs a warning and the event is
	// skipped — the piece continues with the rest.
	void StartRailDolly(FName RailId);

	// Move the rail camera for the current dolly (interpolation
	// along the rail waypoints, looking along the direction of
	// travel).
	void UpdateRailCamera();

	// Restore the view target and destroy the rail camera.
	void EndRailDolly();

	// Restore slow motion to normal time.
	void RestoreTimeDilation();

	// Restore camera + slow motion and clear the playback state.
	void RestorePiece();

	// Finish the piece naturally (all events played + tail):
	// restore and broadcast OnSetPieceFinished.
	void FinishPiece();

	// Reset the state machine for a piece to a fresh run
	// (first phase, extras zeroed, Resets back to 0). A piece
	// with no machine is a no-op. Called by PlayPiece.
	void ResetMachineForPiece(FName PieceId);

	// The piece a machine belongs to, or NAME_None
	// (portal_surge -> lab_portal, breach_run -> campus_siege,
	// termite_watch -> gombe_mound, lock_hold -> trial1_lock).
	FName GetPieceIdForMachine(FName MachineId) const;

	// The game mode's audio director (UEchoAudioDirector,
	// ECHO-CODE-17), or nullptr when the level runs the template
	// game mode (no audio director) — the light and sound events
	// then broadcast only, and the piece still plays.
	UEchoAudioDirector* FindAudioDirector() const;

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode) and
	// NAME_None-guarded — a failed autosave never fails the
	// beat. A failed or stopped piece reports nothing: a fail
	// resets the piece to its checkpoint, it does not complete
	// the beat.
	void ReportBeatCompleted(FName BeatId) const;

	// A machine reset: when the reset machine's piece is the one
	// playing, fail it (FailPiece with the spec's fail
	// condition — the broadcast carries the checkpoint reset
	// text). A reset while no piece is playing, or while a
	// different piece is playing, only logs — the machine can
	// be driven outside its piece, and that is not a fail.
	UFUNCTION()
	void HandleMachineReset(FName MachineId);
};
