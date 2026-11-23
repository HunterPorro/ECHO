// Anchor director — implementation.

#include "EchoAnchorDirector.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"
#include "TimeTravelManager.h"

AEchoAnchorDirector::AEchoAnchorDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoAnchorDirector::BeginPlay()
{
	Super::BeginPlay();

	// Bind the jump handler to the placed time-travel manager's
	// OnAnchorJumped (the quest director binds the game mode's
	// OnTimelineStateChanged the same way). With no manager
	// placed there is no jump to listen for — the director
	// still answers availability and ripples, but nothing ever
	// fires OnAnchorListChanged from a jump.
	if (ATimeTravelManager* Manager = FindTimeTravelManager())
	{
		CachedManager = Manager;
		Manager->OnAnchorJumped.AddDynamic(this, &AEchoAnchorDirector::HandleAnchorJumped);
		bBoundManagerJump = true;
	}
}

void AEchoAnchorDirector::EndPlay(const EEndPlayReason::Type EndPlayReason)
{
	if (CachedManager && bBoundManagerJump)
	{
		CachedManager->OnAnchorJumped.RemoveDynamic(this, &AEchoAnchorDirector::HandleAnchorJumped);
		bBoundManagerJump = false;
	}
	CachedManager = nullptr;
	Super::EndPlay(EndPlayReason);
}

void AEchoAnchorDirector::HandleAnchorJumped(FName FromAnchor, FName ToAnchor)
{
	// A jump changes the travelled state, so the list changes.
	// The jump itself is still the manager's — this only
	// re-broadcasts the list change for the HUD.
	OnAnchorListChanged.Broadcast();
}

AEchoGameMode* AEchoAnchorDirector::FindGameMode() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	return Cast<AEchoGameMode>(World->GetAuthGameMode());
}

UEchoSaveGame* AEchoAnchorDirector::FindSaveGame() const
{
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		return GameMode->CurrentSave;
	}
	return nullptr;
}

ATimeTravelManager* AEchoAnchorDirector::FindTimeTravelManager() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<ATimeTravelManager> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

void AEchoAnchorDirector::ReportBeatCompleted(FName BeatId) const
{
	if (BeatId.IsNone())
	{
		return;
	}
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		GameMode->OnBeatCompleted(BeatId);
	}
}

// -- Availability -------------------------------------------------------

bool AEchoAnchorDirector::HasFieldRig() const
{
	UEchoSaveGame* Save = FindSaveGame();
	return Save && Save->Flags.Contains(FName(TEXT("field_rig")));
}

bool AEchoAnchorDirector::IsTravelUnlocked() const
{
	// time_travel.py travel_unlocked: the "field_rig" flag, or
	// chapter 13b..19/E. The list is copied verbatim — the
	// T4/T5/T6/T7 detour chapters are NOT in it, so a detour
	// chapter alone does not unlock travel. This is the same
	// computation the time-travel manager runs when no
	// director is placed; the manager consults this when one
	// is, so the rule lives in exactly one place then.
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	if (Save->Flags.Contains(FName(TEXT("field_rig"))))
	{
		return true;
	}
	static const TArray<FName> RigChapters = {
		TEXT("13b"), TEXT("13c"), TEXT("14"), TEXT("15"),
		TEXT("16"), TEXT("17"), TEXT("18"), TEXT("19"), TEXT("E")
	};
	if (AEchoGameMode* GameMode = FindGameMode())
	{
		return RigChapters.Contains(GameMode->GetCurrentChapter());
	}
	return false;
}

bool AEchoAnchorDirector::UnlockFieldRig()
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	if (Save->Flags.Contains(FName(TEXT("field_rig"))))
	{
		return true;
	}
	Save->Flags.Add(FName(TEXT("field_rig")));
	UE_LOG(LogTemp, Log, TEXT("ECHO: field rig built (ch. 13b) — anchor travel unlocked."));
	// Unlocking the rig changes which anchors are available.
	OnAnchorListChanged.Broadcast();
	return true;
}

TArray<FName> AEchoAnchorDirector::GetAvailableAnchors() const
{
	TArray<FName> Available;
	if (!IsTravelUnlocked())
	{
		return Available;
	}

	UEchoSaveGame* Save = FindSaveGame();
	const bool bDidJ17 = Save &&
		Save->CompletedBeats.Contains(FName(TEXT("J17.4")));

	for (const FName& AnchorId : FEchoAnchorDirectorData::GetAnchorOrder())
	{
		const FEchoAnchorSpec* Anchor = FEchoAnchorData::FindAnchor(AnchorId);
		if (!Anchor)
		{
			continue;
		}
		// A5 (1989 Miami) is locked until ch. 17 is done
		// (time_travel.py anchors_available: the J17.4 beat).
		// Generalised on UnlockedBy == "17" so the rule lives
		// in the data, not in a hard-coded anchor id — the
		// same generalisation the manager uses.
		if (Anchor->UnlockedBy == FName(TEXT("17")) && !bDidJ17)
		{
			continue;
		}
		Available.Add(AnchorId);
	}
	return Available;
}

TArray<FName> AEchoAnchorDirector::GetKnownAnchors() const
{
	return FEchoAnchorDirectorData::GetAnchorOrder();
}

bool AEchoAnchorDirector::IsAnchorKnown(FName AnchorId) const
{
	return FEchoAnchorData::FindAnchor(AnchorId) != nullptr;
}

bool AEchoAnchorDirector::IsAnchorAvailable(FName AnchorId) const
{
	if (!IsAnchorKnown(AnchorId))
	{
		return false;
	}
	return GetAvailableAnchors().Contains(AnchorId);
}

// -- Travelled flags ----------------------------------------------------

bool AEchoAnchorDirector::HasTravelled(FName AnchorId) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	return Save->Flags.Contains(FName(*FString::Printf(TEXT("travelled_%s"), *AnchorId.ToString())));
}

TArray<FName> AEchoAnchorDirector::GetTravelledAnchors() const
{
	TArray<FName> Travelled;
	for (const FName& AnchorId : FEchoAnchorDirectorData::GetAnchorOrder())
	{
		if (HasTravelled(AnchorId))
		{
			Travelled.Add(AnchorId);
		}
	}
	return Travelled;
}

TArray<FName> AEchoAnchorDirector::GetUntravelledAvailableAnchors() const
{
	TArray<FName> Untravelled;
	for (const FName& AnchorId : GetAvailableAnchors())
	{
		if (!HasTravelled(AnchorId))
		{
			Untravelled.Add(AnchorId);
		}
	}
	return Untravelled;
}

// -- Anchor chapter state -----------------------------------------------

bool AEchoAnchorDirector::IsHandoffAnchor(FName AnchorId)
{
	// game_state.py handoff_to_anchor accepts A2 / A3 / A4 /
	// H1..H40 only. The anchor must also be known — H41 would
	// pass the numeric check but is not an anchor.
	if (!FEchoAnchorData::FindAnchor(AnchorId))
	{
		return false;
	}
	if (AnchorId == FName(TEXT("A2")) || AnchorId == FName(TEXT("A3")) ||
		AnchorId == FName(TEXT("A4")))
	{
		return true;
	}
	const FString IdString = AnchorId.ToString();
	if (IdString.Len() < 2 || IdString[0] != TEXT('H'))
	{
		return false;
	}
	const FString NumberPart = IdString.Mid(1);
	if (!NumberPart.IsNumeric())
	{
		return false;
	}
	const int32 Number = FCString::Atoi(*NumberPart);
	return Number >= 1 && Number <= 40;
}

FName AEchoAnchorDirector::GetHandoffFlag(FName AnchorId, bool bComplete)
{
	if (!IsHandoffAnchor(AnchorId))
	{
		return NAME_None;
	}
	// H1..H40 are historic visits ("historic_<id>_open"), A2 /
	// A3 / A4 are anchor visits ("anchor_<id>_open"). The ids
	// are lower-cased: "A2" -> "a2", "H36" -> "h36".
	const FString LowerId = AnchorId.ToString().ToLower();
	if (LowerId.StartsWith(TEXT("h")))
	{
		return FName(*FString::Printf(TEXT("historic_%s_%s"), *LowerId,
			bComplete ? TEXT("complete") : TEXT("open")));
	}
	return FName(*FString::Printf(TEXT("anchor_%s_%s"), *LowerId,
		bComplete ? TEXT("complete") : TEXT("open")));
}

bool AEchoAnchorDirector::MarkAnchorOpen(FName AnchorId)
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot open anchor '%s' — no save loaded."),
			*AnchorId.ToString());
		return false;
	}
	const FName Flag = GetHandoffFlag(AnchorId, false);
	if (Flag.IsNone())
	{
		// game_state.py handoff_to_anchor raises ValueError
		// here — C++ refuses cleanly instead, never a crash.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: anchor '%s' is not a handoff anchor (A2 / A3 / A4 / H1..H40)."),
			*AnchorId.ToString());
		return false;
	}
	if (!IsTravelUnlocked())
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot open anchor '%s' — anchors need the field rig (ch. 13b)."),
			*AnchorId.ToString());
		return false;
	}
	if (Save->Flags.Contains(Flag))
	{
		return true;
	}
	Save->Flags.Add(Flag);
	UE_LOG(LogTemp, Log, TEXT("ECHO: anchor '%s' open (%s)."), *AnchorId.ToString(), *Flag.ToString());
	OnAnchorOpened.Broadcast(AnchorId);
	return true;
}

bool AEchoAnchorDirector::MarkAnchorComplete(FName AnchorId)
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot complete anchor '%s' — no save loaded."),
			*AnchorId.ToString());
		return false;
	}
	const FName Flag = GetHandoffFlag(AnchorId, true);
	if (Flag.IsNone())
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: anchor '%s' is not a handoff anchor (A2 / A3 / A4 / H1..H40)."),
			*AnchorId.ToString());
		return false;
	}
	if (Save->Flags.Contains(Flag))
	{
		return true;
	}
	Save->Flags.Add(Flag);
	UE_LOG(LogTemp, Log, TEXT("ECHO: anchor '%s' complete (%s)."), *AnchorId.ToString(), *Flag.ToString());
	OnAnchorCompleted.Broadcast(AnchorId);
	return true;
}

bool AEchoAnchorDirector::IsAnchorOpen(FName AnchorId) const
{
	UEchoSaveGame* Save = FindSaveGame();
	const FName Flag = GetHandoffFlag(AnchorId, false);
	return Save && !Flag.IsNone() && Save->Flags.Contains(Flag);
}

bool AEchoAnchorDirector::IsAnchorComplete(FName AnchorId) const
{
	UEchoSaveGame* Save = FindSaveGame();
	const FName Flag = GetHandoffFlag(AnchorId, true);
	return Save && !Flag.IsNone() && Save->Flags.Contains(Flag);
}

FName AEchoAnchorDirector::GetReturnChapter()
{
	return FName(TEXT("13b"));
}

FName AEchoAnchorDirector::GetReturnMap()
{
	return FName(TEXT("L_Josh_FAR"));
}

// -- Fixed points --------------------------------------------------------

bool AEchoAnchorDirector::IsFixedPoint(FName Point) const
{
	return FEchoAnchorData::IsFixedPoint(Point);
}

TArray<FName> AEchoAnchorDirector::GetFixedPoints() const
{
	return FEchoAnchorData::GetFixedPoints();
}

FText AEchoAnchorDirector::GetFixedPointMessage(FName FixedPoint) const
{
	if (!FEchoAnchorData::IsFixedPoint(FixedPoint))
	{
		return FText::GetEmpty();
	}

	UEchoSaveGame* Save = FindSaveGame();
	const float Headache = Save ? Save->Headache : 0.0f;
	// time_travel.py touch_fixed_point, verbatim: the headache
	// shown is the meter AFTER the +25 spike (the caller adds
	// the spike before, or the HUD reads the live meter).
	return FText::Format(
		NSLOCTEXT("ECHO", "AnchorFixedPointSnapBack", "PARADOX SNAP-BACK: {0} is a fixed point. The timeline throws you out. Headache +25 (now {1})."),
		FText::FromName(FixedPoint),
		FText::AsNumber(FMath::RoundToInt(Headache)));
}

// -- Micro-ripples -------------------------------------------------------

bool AEchoAnchorDirector::HasMicroRipple(FName AnchorId, FName Act) const
{
	const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(AnchorId, Act);
	UEchoSaveGame* Save = FindSaveGame();
	return Ripple && Save && Save->Flags.Contains(Ripple->Flag);
}

FName AEchoAnchorDirector::GetMicroRippleFlag(FName AnchorId, FName Act) const
{
	const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(AnchorId, Act);
	return Ripple ? Ripple->Flag : NAME_None;
}

FString AEchoAnchorDirector::GetMicroRippleEffect(FName AnchorId, FName Act) const
{
	const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(AnchorId, Act);
	return Ripple ? Ripple->Effect : FString();
}

TArray<FName> AEchoAnchorDirector::GetMicroRippleActs(FName AnchorId) const
{
	TArray<FName> Acts;
	for (const FEchoMicroRippleSpec& Ripple : FEchoAnchorDirectorData::GetRipplesForAnchor(AnchorId))
	{
		Acts.Add(Ripple.Act);
	}
	return Acts;
}

bool AEchoAnchorDirector::ApplyMicroRipple(FName AnchorId, FName Act)
{
	const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(AnchorId, Act);
	if (!Ripple)
	{
		// time_travel.py micro_ripple raises ValueError here —
		// C++ refuses cleanly instead, never a crash.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: no micro-ripple '%s' in anchor '%s'."),
			*Act.ToString(), *AnchorId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot apply micro-ripple '%s' in '%s' — no save loaded."),
			*Act.ToString(), *AnchorId.ToString());
		return false;
	}
	if (Save->Flags.Contains(Ripple->Flag))
	{
		UE_LOG(LogTemp, Log, TEXT("ECHO: micro-ripple already done: %s"), *Ripple->Effect);
		return true;
	}
	Save->Flags.Add(Ripple->Flag);
	UE_LOG(LogTemp, Log, TEXT("ECHO: micro-ripple: %s"), *Ripple->Effect);
	OnMicroRippleApplied.Broadcast(AnchorId, Act, Ripple->Flag, Ripple->Effect);
	return true;
}

FText AEchoAnchorDirector::GetMicroRippleMessage(FName AnchorId, FName Act) const
{
	const FEchoMicroRippleSpec* Ripple = FEchoAnchorDirectorData::FindMicroRipple(AnchorId, Act);
	UEchoSaveGame* Save = FindSaveGame();
	if (!Ripple || !Save)
	{
		return FText::GetEmpty();
	}
	// time_travel.py micro_ripple, verbatim: "Micro-ripple:
	// <effect>" for a new ripple, "Already done: <effect>"
	// when its flag is already set.
	if (Save->Flags.Contains(Ripple->Flag))
	{
		return FText::Format(
			NSLOCTEXT("ECHO", "MicroRippleAlreadyDone", "Already done: {0}"),
			FText::FromString(Ripple->Effect));
	}
	return FText::Format(
		NSLOCTEXT("ECHO", "MicroRippleApplied", "Micro-ripple: {0}"),
		FText::FromString(Ripple->Effect));
}

FName AEchoAnchorDirector::GetBeatMicroRippleAnchor(FName BeatId) const
{
	const FEchoAnchorBeatEffect* Effect = FEchoAnchorDirectorData::FindBeatEffect(BeatId);
	return Effect ? Effect->MicroRippleAnchor : NAME_None;
}

FName AEchoAnchorDirector::GetBeatMicroRippleAct(FName BeatId) const
{
	const FEchoAnchorBeatEffect* Effect = FEchoAnchorDirectorData::FindBeatEffect(BeatId);
	return Effect ? Effect->MicroRippleAct : NAME_None;
}

FName AEchoAnchorDirector::GetBeatFixedPoint(FName BeatId) const
{
	const FEchoAnchorBeatEffect* Effect = FEchoAnchorDirectorData::FindBeatEffect(BeatId);
	return Effect ? Effect->FixedPoint : NAME_None;
}

// -- Arrival -------------------------------------------------------------

FName AEchoAnchorDirector::GetArrivalBeat(FName AnchorId) const
{
	return FEchoAnchorDirectorData::FindArrivalBeat(AnchorId);
}

bool AEchoAnchorDirector::NotifyAnchorArrived(FName AnchorId)
{
	if (!IsAnchorKnown(AnchorId))
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot arrive at unknown anchor '%s'."),
			*AnchorId.ToString());
		return false;
	}
	if (!FindSaveGame())
	{
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot arrive at anchor '%s' — no save loaded."),
			*AnchorId.ToString());
		return false;
	}

	// The handoff flag (best effort — a failure here does not
	// fail the arrival: the player IS in the anchor, and the
	// arrival beat is the point of this call).
	MarkAnchorOpen(AnchorId);

	const FName ArrivalBeat = GetArrivalBeat(AnchorId);
	if (ArrivalBeat.IsNone())
	{
		// Never for the 54 — every anchor has an arrival beat
		// in the data. If the data drifts, the arrival still
		// stands; the beat is just unreported.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: anchor '%s' has no arrival beat in the data — nothing reported."),
			*AnchorId.ToString());
	}
	else
	{
		// The arrival beat reports to the game mode (mark +
		// autosave check, ECHO-CODE-22). The JUMP never calls
		// this — see the header: jumps report nothing.
		ReportBeatCompleted(ArrivalBeat);
	}

	UE_LOG(LogTemp, Log, TEXT("ECHO: arrived at anchor '%s' (arrival beat '%s')."),
		*AnchorId.ToString(), *ArrivalBeat.ToString());
	OnAnchorArrived.Broadcast(AnchorId, ArrivalBeat);
	return true;
}
