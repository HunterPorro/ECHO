// Set-piece state machines — implementation.
// Mirrors setpieces.py PortalSurge / BreachRun / TermiteWatch /
// LockHold exactly: same phases, same transitions, same messages
// (the Python's own words), same reset-to-checkpoint rule. A
// method that the current phase does not allow returns false and
// writes the Python's refusal message to OutMessage; nothing
// changes then. A reset always succeeds and fires
// OnMachineReset for the set-piece director.

#include "EchoStateMachines.h"

// -- Base ---------------------------------------------------------------

void UEchoStateMachine::Reset()
{
	Phase = GetInitialPhase();
	Resets = 0;
}

FString UEchoStateMachine::Status() const
{
	return FString::Printf(TEXT("%s: %s, resets %d"),
		*GetMachineId().ToString(), *Phase.ToString(), Resets);
}

// -- PortalSurge ---------------------------------------------------------

UEchoPortalSurge::UEchoPortalSurge()
{
	// Python __init__: phase "idle", charge 0.
	Phase = FName(TEXT("idle"));
}

void UEchoPortalSurge::Reset()
{
	Super::Reset();
	Charge = 0.0f;
}

FString UEchoPortalSurge::Status() const
{
	return FString::Printf(TEXT("portal surge: %s, charge %.0f%%, resets %d"),
		*Phase.ToString(), Charge, Resets);
}

bool UEchoPortalSurge::ChargeRing(float Amount, FString& OutMessage)
{
	if (Phase == FName(TEXT("stable")))
	{
		OutMessage = TEXT("portal already stable");
		return false;
	}
	Charge = FMath::Min(100.0f, Charge + Amount);
	Phase = FName(TEXT("charging"));
	OutMessage = FString::Printf(TEXT("ring charging: %.0f%%"), Charge);
	return true;
}

bool UEchoPortalSurge::Surge(FString& OutMessage)
{
	if (Charge < 100.0f)
	{
		OutMessage = FString::Printf(TEXT("ring is only at %.0f%% — keep charging"), Charge);
		return false;
	}
	Phase = FName(TEXT("surge"));
	OutMessage = TEXT("SURGE — the paper tears, the portal opens");
	return true;
}

bool UEchoPortalSurge::Stabilise(FString& OutMessage)
{
	if (Phase != FName(TEXT("surge")))
	{
		OutMessage = TEXT("no surge to stabilise");
		return false;
	}
	Phase = FName(TEXT("stable"));
	OutMessage = TEXT("portal stable — time is like paper, and it holds");
	return true;
}

bool UEchoPortalSurge::Overload(FString& OutMessage)
{
	Charge = 0.0f;
	Phase = FName(TEXT("idle"));
	++Resets;
	OutMessage = TEXT("OVERLOAD — reset to the S01 checkpoint, the ring cools");
	OnMachineReset.Broadcast(GetMachineId());
	return true;
}

// -- BreachRun -----------------------------------------------------------

UEchoBreachRun::UEchoBreachRun()
{
	// Python __init__: phase "approach".
	Phase = FName(TEXT("approach"));
}

void UEchoBreachRun::Reset()
{
	Super::Reset();
	bDone = false;
}

FString UEchoBreachRun::Status() const
{
	return FString::Printf(TEXT("breach run: %s, resets %d%s"),
		*Phase.ToString(), Resets, bDone ? TEXT(", DONE") : TEXT(""));
}

bool UEchoBreachRun::Breach(FString& OutMessage)
{
	if (Phase != FName(TEXT("approach")))
	{
		OutMessage = TEXT("breach already happened");
		return false;
	}
	Phase = FName(TEXT("breach"));
	OutMessage = TEXT("BREACH — the lab door comes down");
	return true;
}

bool UEchoBreachRun::Hold(FString& OutMessage)
{
	if (Phase != FName(TEXT("breach")))
	{
		OutMessage = TEXT("nothing to hold against yet");
		return false;
	}
	Phase = FName(TEXT("hold"));
	OutMessage = TEXT("HOLD — Rivers remembers, the guards hesitate");
	return true;
}

bool UEchoBreachRun::Escape(FString& OutMessage)
{
	if (Phase != FName(TEXT("hold")))
	{
		OutMessage = TEXT("cannot escape before the hold");
		return false;
	}
	Phase = FName(TEXT("escape"));
	bDone = true;
	OutMessage = TEXT("ESCAPE — out to the portal, the breach is behind you");
	return true;
}

bool UEchoBreachRun::Caught(FString& OutMessage)
{
	Phase = FName(TEXT("approach"));
	++Resets;
	OutMessage = TEXT("CAUGHT — reset to the J17.1 checkpoint, back behind the bench");
	OnMachineReset.Broadcast(GetMachineId());
	return true;
}

// -- TermiteWatch --------------------------------------------------------

UEchoTermiteWatch::UEchoTermiteWatch()
{
	// Python __init__: phase "watch".
	Phase = FName(TEXT("watch"));
}

void UEchoTermiteWatch::Reset()
{
	Super::Reset();
	bDone = false;
}

FString UEchoTermiteWatch::Status() const
{
	return FString::Printf(TEXT("termite watch: %s, resets %d%s"),
		*Phase.ToString(), Resets, bDone ? TEXT(", DONE") : TEXT(""));
}

bool UEchoTermiteWatch::Hold(FString& OutMessage)
{
	if (Phase != FName(TEXT("watch")))
	{
		OutMessage = TEXT("nothing to hold against yet");
		return false;
	}
	Phase = FName(TEXT("hold"));
	OutMessage = TEXT("HOLD — the chimpanzee fishes, the agent waits");
	return true;
}

bool UEchoTermiteWatch::Move(FString& OutMessage)
{
	if (Phase != FName(TEXT("hold")))
	{
		OutMessage = TEXT("cannot move before the hold");
		return false;
	}
	Phase = FName(TEXT("move"));
	bDone = true;
	OutMessage = TEXT("MOVE — to the next cover, the mound behind you");
	return true;
}

bool UEchoTermiteWatch::Spotted(FString& OutMessage)
{
	Phase = FName(TEXT("watch"));
	++Resets;
	OutMessage = TEXT("SPOTTED — reset to the H24B.4 checkpoint, back behind the trees");
	OnMachineReset.Broadcast(GetMachineId());
	return true;
}

// -- LockHold ------------------------------------------------------------

UEchoLockHold::UEchoLockHold()
{
	// Python __init__: phase "approach".
	Phase = FName(TEXT("approach"));
}

void UEchoLockHold::Reset()
{
	Super::Reset();
	bDone = false;
}

FString UEchoLockHold::Status() const
{
	return FString::Printf(TEXT("lock hold: %s, resets %d%s"),
		*Phase.ToString(), Resets, bDone ? TEXT(", DONE") : TEXT(""));
}

bool UEchoLockHold::Pick(FString& OutMessage)
{
	if (Phase != FName(TEXT("approach")))
	{
		OutMessage = TEXT("the pick is already in the lock");
		return false;
	}
	Phase = FName(TEXT("picking"));
	OutMessage = TEXT("PICK — the tumbler gives a little");
	return true;
}

bool UEchoLockHold::Turn(FString& OutMessage)
{
	if (Phase != FName(TEXT("picking")))
	{
		OutMessage = TEXT("nothing to turn yet");
		return false;
	}
	Phase = FName(TEXT("turning"));
	OutMessage = TEXT("TURN — the cylinder moves");
	return true;
}

bool UEchoLockHold::Open(FString& OutMessage)
{
	if (Phase != FName(TEXT("turning")))
	{
		OutMessage = TEXT("cannot open before the turn");
		return false;
	}
	Phase = FName(TEXT("open"));
	bDone = true;
	OutMessage = TEXT("OPEN — click, the door opens");
	return true;
}

bool UEchoLockHold::Jam(FString& OutMessage)
{
	Phase = FName(TEXT("approach"));
	++Resets;
	OutMessage = TEXT("JAMMED — reset to the B06 checkpoint, the door stays shut");
	OnMachineReset.Broadcast(GetMachineId());
	return true;
}
