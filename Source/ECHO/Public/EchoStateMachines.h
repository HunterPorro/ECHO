// Set-piece state machines for ECHO (Unreal 5.8).
//
// ECHO-CODE-12. The four state machines in setpieces.py, ported to
// C++ exactly — same phases, same transitions, same messages, same
// reset-to-checkpoint rule. The Python directors stay the source of
// truth; these classes are the runtime mirror, the way
// UEchoConvoyChase mirrors ConvoyChase (sprint 10).
//
//   UEchoPortalSurge  — the ch. 5 lab portal (piece lab_portal,
//                       beat S01): charge, surge, stabilise.
//                       An overload resets to the S01 checkpoint.
//   UEchoBreachRun    — the ch. 17 lab breach (piece campus_siege,
//                       beat J17.1): approach, breach, hold,
//                       escape. Caught in the open resets to the
//                       J17.1 checkpoint.
//   UEchoTermiteWatch — the H24 termite-mound watch (piece
//                       gombe_mound, beat H24B.4): watch, hold,
//                       move. Spotted resets to the H24B.4
//                       checkpoint.
//   UEchoLockHold     — the Trial 1 lock pick (piece trial1_lock,
//                       beat B06): approach, pick, turn, open.
//                       The lock jams and resets to the B06
//                       checkpoint.
//
// A fail never kills the player: a reset returns the machine to
// its first phase and bumps Resets, and the set-piece director
// (which owns all four, the same way it owns the convoy chase)
// turns the reset into a FailPiece with the piece's checkpoint
// reset text. The piece can then be run again.
//
// Methods return false + a message when the transition is not
// allowed from the current phase (the Python returns (False,
// message) there — C++ returns bool and writes the message to
// the OutMessage out param, the same shape as sprint 4's
// out-param style). Reset methods always return true: a reset
// cannot fail. Status() is the one-line mirror of the Python's
// status().
//
// What they deliberately do NOT own: the timed events of their
// pieces (the set-piece director's event path still plays those
// — the machine is the interactive state, the events are the
// staging), the checkpoint replay itself (the director's
// FailPiece), or the lockpick's 3 s hold (the combat component's
// OnLockpickComplete is the natural trigger for LockHold->Pick(),
// but the wiring is level code — the lockpick is generic, the
// machine is Trial 1 specific).

#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "EchoStateMachines.generated.h"

// Fired when a machine resets (overload / caught / spotted /
// jam): the machine id ("portal_surge", "breach_run",
// "termite_watch", "lock_hold"). The set-piece director listens
// here and fails the piece that machine belongs to.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnStateMachineReset, FName, MachineId);

// Common base: phase, reset count, the reset delegate, and the
// identity the director uses to match a machine to its piece.
// Subclasses add their own transitions; Reset() returns the
// machine to its first phase (and zeroes its own extras, e.g.
// the portal charge) for a fresh run of the piece.
UCLASS(Abstract, BlueprintType)
class ECHO_API UEchoStateMachine : public UObject
{
	GENERATED_BODY()

public:
	// Current phase, as an FName ("idle", "approach", "watch" …).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|StateMachine")
	FName Phase = NAME_None;

	// Times this machine has reset (overload / caught / spotted /
	// jam). Zeroed by Reset() — a fresh run of the piece starts
	// clean.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|StateMachine")
	int32 Resets = 0;

	// The machine id the reset delegate carries ("portal_surge",
	// "breach_run", "termite_watch", "lock_hold").
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|StateMachine")
	virtual FName GetMachineId() const { return NAME_None; }

	// The checkpoint beat a reset returns to ("S01", "J17.1",
	// "H24B.4", "B06").
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|StateMachine")
	virtual FName GetCheckpointBeat() const { return NAME_None; }

	// The first phase, for Reset() ("idle", "approach", "watch").
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|StateMachine")
	virtual FName GetInitialPhase() const { return NAME_None; }

	// Fresh run: first phase, extras zeroed, Resets back to 0.
	// Does NOT fire OnMachineReset — a fresh run is not a fail.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	virtual void Reset();

	// One-line status, mirroring the Python's status().
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|StateMachine")
	virtual FString Status() const;

	// Fired when this machine resets.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|StateMachine")
	FOnStateMachineReset OnMachineReset;
};

// The ch. 5 lab portal (setpieces.py PortalSurge, piece
// lab_portal, beat S01): charge the ring, ride the surge,
// stabilise it. An overload resets to the S01 checkpoint.
UCLASS(BlueprintType)
class ECHO_API UEchoPortalSurge : public UEchoStateMachine
{
	GENERATED_BODY()

public:
	UEchoPortalSurge();

	// Ring charge, 0..100.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|StateMachine")
	float Charge = 0.0f;

	virtual FName GetMachineId() const override { return FName(TEXT("portal_surge")); }
	virtual FName GetCheckpointBeat() const override { return FName(TEXT("S01")); }
	virtual FName GetInitialPhase() const override { return FName(TEXT("idle")); }
	virtual void Reset() override;
	virtual FString Status() const override;

	// Add charge (0..100). Returns false + a message when the
	// portal is already stable — charge after that is meaningless.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool ChargeRing(float Amount, FString& OutMessage);

	// The paper tears and the portal opens — only at full charge.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Surge(FString& OutMessage);

	// Hold the portal open. Only from the surge.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Stabilise(FString& OutMessage);

	// Surge overload: reset to the S01 checkpoint, never a death.
	// Always succeeds; fires OnMachineReset.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Overload(FString& OutMessage);
};

// The ch. 17 lab breach (setpieces.py BreachRun, piece
// campus_siege, beat J17.1): approach, breach, hold, escape.
// Caught in the open resets to the J17.1 checkpoint.
UCLASS(BlueprintType)
class ECHO_API UEchoBreachRun : public UEchoStateMachine
{
	GENERATED_BODY()

public:
	UEchoBreachRun();

	// True once the run has escaped to the portal.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|StateMachine")
	bool bDone = false;

	virtual FName GetMachineId() const override { return FName(TEXT("breach_run")); }
	virtual FName GetCheckpointBeat() const override { return FName(TEXT("J17.1")); }
	virtual FName GetInitialPhase() const override { return FName(TEXT("approach")); }
	virtual void Reset() override;
	virtual FString Status() const override;

	// The guards come through the door. Only from approach.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Breach(FString& OutMessage);

	// Hold behind the bench while Rivers remembers. Only from breach.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Hold(FString& OutMessage);

	// Slip out to the portal while they hesitate. Only from hold.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Escape(FString& OutMessage);

	// Caught in the open: reset to the J17.1 checkpoint.
	// Always succeeds; fires OnMachineReset.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Caught(FString& OutMessage);
};

// The H24 termite-mound watch (setpieces.py TermiteWatch, piece
// gombe_mound, beat H24B.4): watch, hold, move. Spotted by the
// Squad's agent resets to the H24B.4 checkpoint.
UCLASS(BlueprintType)
class ECHO_API UEchoTermiteWatch : public UEchoStateMachine
{
	GENERATED_BODY()

public:
	UEchoTermiteWatch();

	// True once the watch has moved to the next cover.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|StateMachine")
	bool bDone = false;

	virtual FName GetMachineId() const override { return FName(TEXT("termite_watch")); }
	virtual FName GetCheckpointBeat() const override { return FName(TEXT("H24B.4")); }
	virtual FName GetInitialPhase() const override { return FName(TEXT("watch")); }
	virtual void Reset() override;
	virtual FString Status() const override;

	// Hold behind the trees while the chimpanzee fishes. Only from watch.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Hold(FString& OutMessage);

	// Slip to the next cover while the agent looks away. Only from hold.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Move(FString& OutMessage);

	// Spotted by the Squad's agent: reset to the H24B.4
	// checkpoint. Always succeeds; fires OnMachineReset.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Spotted(FString& OutMessage);
};

// The Trial 1 lock pick (setpieces.py LockHold, piece
// trial1_lock, beat B06): approach, pick, turn, open. The lock
// jams and the hold resets to the B06 checkpoint.
UCLASS(BlueprintType)
class ECHO_API UEchoLockHold : public UEchoStateMachine
{
	GENERATED_BODY()

public:
	UEchoLockHold();

	// True once the door is open.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|StateMachine")
	bool bDone = false;

	virtual FName GetMachineId() const override { return FName(TEXT("lock_hold")); }
	virtual FName GetCheckpointBeat() const override { return FName(TEXT("B06")); }
	virtual FName GetInitialPhase() const override { return FName(TEXT("approach")); }
	virtual void Reset() override;
	virtual FString Status() const override;

	// Work the pick in the lock. Only from approach.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Pick(FString& OutMessage);

	// Turn the cylinder. Only from picking.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Turn(FString& OutMessage);

	// Open the door. Only from turning.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Open(FString& OutMessage);

	// The lock jams: reset to the B06 checkpoint. Always
	// succeeds; fires OnMachineReset.
	UFUNCTION(BlueprintCallable, Category = "ECHO|StateMachine")
	bool Jam(FString& OutMessage);
};
