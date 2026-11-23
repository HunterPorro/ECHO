// Set-piece director — implementation.

#include "EchoSetPieceDirector.h"
#include "CineCameraActor.h"
#include "EchoAudioDirector.h"
#include "EchoConvoyVehicles.h"
#include "EchoDestruction.h"
#include "EchoGameMode.h"
#include "EchoStateMachines.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Math/UnrealMathUtility.h"

// ---------------------------------------------------------------- convoy
bool UEchoConvoyChase::Advance()
{
	if (bDone)
	{
		return false;
	}
	const TArray<FVector>& Route = FEchoSetPieceData::GetConvoyRoute();
	if (RouteIndex + 1 >= Route.Num())
	{
		Phase = FName(TEXT("gates"));
		bDone = true;
		// The convoy reached the gates — the lead car stops.
		if (LeadCar)
		{
			LeadCar->StopDriving();
		}
		return true;
	}
	RouteIndex += 1;
	const TArray<FName>& Phases = FEchoSetPieceData::GetConvoyPhases();
	// The phase follows the waypoint: approach, ram, pit, heli,
	// defib, gates — the same order as the Python's CONVOY_PHASES.
	Phase = Phases[FMath::Min(RouteIndex, Phases.Num() - 1)];
	// The lead car drives to the new waypoint (code sprint 18,
	// ECHO-CODE-18): with no car assigned the chase still
	// advances — the car is the picture, not the state machine.
	if (LeadCar)
	{
		LeadCar->SetSpeed(Speed);
		LeadCar->SetActorLocation(GetLocation());
		LeadCar->StartDriving();
	}
	return true;
}

bool UEchoConvoyChase::Ram()
{
	if (bDone)
	{
		return false;
	}
	Rams += 1;
	Speed = FMath::Max(FEchoSetPieceData::ConvoySpeedMin,
		Speed - 300.0f);
	if (Phase == FName(TEXT("approach")) || Phase == FName(TEXT("ram")))
	{
		Phase = FName(TEXT("ram"));
	}
	// The ram car shows the hit (code sprint 18): its own
	// speed drops 300 too, and OnRamHit broadcasts for the
	// slow-mo shot. With no ram car assigned the chase still
	// rams — the car is the picture, not the state machine.
	if (RamCar)
	{
		RamCar->Ram();
	}
	return true;
}

bool UEchoConvoyChase::Pit()
{
	if (bDone)
	{
		return false;
	}
	Pits += 1;
	Phase = FName(TEXT("pit"));
	// The ram car shows the PIT (code sprint 18): it flips and
	// stops, while the convoy keeps moving. With no ram car
	// assigned the chase still PITs — the flip is the picture.
	if (RamCar)
	{
		RamCar->Pit();
	}
	return true;
}

bool UEchoConvoyChase::Defib()
{
	if (DefibBeats >= FEchoSetPieceData::ConvoyDefibBeats)
	{
		return false;
	}
	DefibBeats += 1;
	Phase = FName(TEXT("defib"));
	Vision = 0.2f + 0.8f * (static_cast<float>(DefibBeats)
		/ static_cast<float>(FEchoSetPieceData::ConvoyDefibBeats));
	return true;
}

bool UEchoConvoyChase::Heli()
{
	if (bDone)
	{
		return false;
	}
	Phase = FName(TEXT("heli"));
	// The helicopter flies ahead of the convoy and hovers there
	// (code sprint 18): 500 cm ahead along the road, 300 cm up
	// (design values — the Python directors give no offset).
	// With no helicopter assigned the chase still calls the
	// heli — the aircraft is the picture, not the state machine.
	if (Helicopter)
	{
		Helicopter->HoverAt(GetLocation() + FVector(500.0f, 0.0f, 300.0f));
	}
	return true;
}

void UEchoConvoyChase::SetVehicles(AEchoConvoyCar* InLeadCar, AEchoConvoyCar* InRamCar, AEchoHelicopter* InHelicopter)
{
	LeadCar = InLeadCar;
	RamCar = InRamCar;
	Helicopter = InHelicopter;
}

FVector UEchoConvoyChase::GetLocation() const
{
	const TArray<FVector>& Route = FEchoSetPieceData::GetConvoyRoute();
	if (!Route.IsValidIndex(RouteIndex))
	{
		return FVector::ZeroVector;
	}
	return Route[RouteIndex];
}

FString UEchoConvoyChase::Status() const
{
	return FString::Printf(TEXT("convoy: %s, waypoint %d/%d, speed %.0f cm/s, rams %d, pits %d, defib %d/%d, vision %.1f%s"),
		*Phase.ToString(), RouteIndex + 1,
		FEchoSetPieceData::GetConvoyRoute().Num(), Speed,
		Rams, Pits, DefibBeats, FEchoSetPieceData::ConvoyDefibBeats,
		Vision, bDone ? TEXT(", AT THE GATES") : TEXT(""));
}

// ------------------------------------------------------------- director
AEchoSetPieceDirector::AEchoSetPieceDirector()
{
	PrimaryActorTick.bCanEverTick = true;
	ConvoyChase = CreateDefaultSubobject<UEchoConvoyChase>(TEXT("ConvoyChase"));

	// The four state machines (ECHO-CODE-12): created with the
	// director, so they exist before any level's BeginPlay runs.
	PortalSurge = CreateDefaultSubobject<UEchoPortalSurge>(TEXT("PortalSurge"));
	BreachRun = CreateDefaultSubobject<UEchoBreachRun>(TEXT("BreachRun"));
	TermiteWatch = CreateDefaultSubobject<UEchoTermiteWatch>(TEXT("TermiteWatch"));
	LockHold = CreateDefaultSubobject<UEchoLockHold>(TEXT("LockHold"));

	// The destruction hook (ECHO-CODE-18): created with the
	// director, so it exists before any level's BeginPlay runs.
	Destruction = CreateDefaultSubobject<UEchoDestruction>(TEXT("Destruction"));
}

void AEchoSetPieceDirector::BeginPlay()
{
	Super::BeginPlay();

	// A machine reset fails the piece that machine belongs to
	// (HandleMachineReset). Bound once, here — never per piece,
	// or a reset would fail the same piece twice.
	if (PortalSurge)
	{
		PortalSurge->OnMachineReset.AddDynamic(this, &AEchoSetPieceDirector::HandleMachineReset);
	}
	if (BreachRun)
	{
		BreachRun->OnMachineReset.AddDynamic(this, &AEchoSetPieceDirector::HandleMachineReset);
	}
	if (TermiteWatch)
	{
		TermiteWatch->OnMachineReset.AddDynamic(this, &AEchoSetPieceDirector::HandleMachineReset);
	}
	if (LockHold)
	{
		LockHold->OnMachineReset.AddDynamic(this, &AEchoSetPieceDirector::HandleMachineReset);
	}
}

void AEchoSetPieceDirector::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Slow motion runs on real time: the dilation itself slows
	// DeltaTime, so a timer counted on the dilated clock would
	// run slow (a 2 s slowmo at 0.25 would last 8 real seconds).
	// Count it on GetRealTimeSeconds instead, so the event's
	// seconds mean seconds on screen.
	const float RealNow = GetWorld() ? GetWorld()->GetRealTimeSeconds() : 0.0f;
	if (SlowmoRemainingSeconds > 0.0f)
	{
		if (LastRealTimeSeconds > 0.0f)
		{
			SlowmoRemainingSeconds -= (RealNow - LastRealTimeSeconds);
		}
		if (SlowmoRemainingSeconds <= 0.0f)
		{
			RestoreTimeDilation();
		}
	}
	LastRealTimeSeconds = RealNow;

	if (SetPieceState != EEchoSetPieceState::Playing)
	{
		return;
	}

	ElapsedSeconds += DeltaTime;

	// Fire every event due by now, in time order.
	while (NextEventIndex < CurrentSpec.Events.Num()
		&& CurrentSpec.Events[NextEventIndex].TimeSeconds <= ElapsedSeconds)
	{
		FireEvent(CurrentSpec.Events[NextEventIndex]);
		++NextEventIndex;
		if (SetPieceState != EEchoSetPieceState::Playing)
		{
			// A fail during an event (or a stop) ends the piece.
			return;
		}
	}

	UpdateRailCamera();

	// The piece ends when all events have fired and the tail has run.
	if (NextEventIndex >= CurrentSpec.Events.Num())
	{
		const float LastEventTime = CurrentSpec.Events.Num() > 0
			? CurrentSpec.Events.Last().TimeSeconds : 0.0f;
		if (ElapsedSeconds >= LastEventTime + PieceEndTailSeconds)
		{
			FinishPiece();
		}
	}
}

bool AEchoSetPieceDirector::PlayPiece(FName PieceId)
{
	const FEchoSetPieceSpec* Spec = FEchoSetPieceData::FindPiece(PieceId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoSetPieceDirector: unknown set piece '%s' — check the generated data table."),
			*PieceId.ToString());
		return false;
	}

	if (SetPieceState == EEchoSetPieceState::Playing)
	{
		StopPiece();
	}

	CurrentSpec = *Spec;
	ElapsedSeconds = 0.0f;
	NextEventIndex = 0;
	SlowmoRemainingSeconds = 0.0f;
	ActiveRail = nullptr;
	SetPieceState = EEchoSetPieceState::Playing;

	// A fresh run of the piece starts its state machine clean
	// (first phase, extras zeroed, Resets back to 0). A piece
	// with no machine is a no-op.
	ResetMachineForPiece(PieceId);

	OnSetPieceStarted.Broadcast(CurrentSpec.PieceId);
	return true;
}

bool AEchoSetPieceDirector::TriggerForBeat(FName BeatId)
{
	const FEchoSetPieceSpec* Spec = FEchoSetPieceData::FindPieceForBeat(BeatId);
	if (!Spec)
	{
		return false;
	}
	return PlayPiece(Spec->PieceId);
}

void AEchoSetPieceDirector::StopPiece()
{
	if (SetPieceState != EEchoSetPieceState::Playing)
	{
		return;
	}
	RestorePiece();
}

void AEchoSetPieceDirector::FailPiece(const FString& Reason)
{
	if (SetPieceState != EEchoSetPieceState::Playing)
	{
		return;
	}
	const FName FailedId = CurrentSpec.PieceId;
	if (CurrentSpec.FailCondition.IsEmpty())
	{
		// The four original pieces predate the fail field: there
		// is no checkpoint reset to run, so the piece stops and
		// the reason is logged.
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoSetPieceDirector: set piece '%s' failed (%s) but has no fail field — stopping, no checkpoint reset."),
			*FailedId.ToString(), *Reason);
		RestorePiece();
		return;
	}
	RestorePiece();
	SetPieceState = EEchoSetPieceState::Failed;
	OnSetPieceFailed.Broadcast(FailedId, CurrentSpec.FailCondition, CurrentSpec.FailReset);
}

bool AEchoSetPieceDirector::IsPlaying() const
{
	return SetPieceState == EEchoSetPieceState::Playing;
}

FName AEchoSetPieceDirector::GetCurrentPieceId() const
{
	return SetPieceState == EEchoSetPieceState::Playing
		? CurrentSpec.PieceId : NAME_None;
}

void AEchoSetPieceDirector::FireEvent(const FEchoSetPieceEvent& Event)
{
	if (Event.Kind == FName(TEXT("camera")))
	{
		StartRailDolly(FName(*Event.Detail));
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else if (Event.Kind == FName(TEXT("slowmo")))
	{
		UGameplayStatics::SetGlobalTimeDilation(GetWorld(), Event.SlowmoFactor);
		SlowmoRemainingSeconds = Event.SlowmoSeconds;
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else if (Event.Kind == FName(TEXT("shake")))
	{
		OnSetPieceShake.Broadcast(Event.ShakeStrength);
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else if (Event.Kind == FName(TEXT("light")))
	{
		// Lighting (code sprint 17, ECHO-CODE-17): the audio
		// director scales every light on every actor tagged
		// with the detail (TrainSparks, HousePorchLamp,
		// PortalCore, ...) by the event's multiplier, from each
		// light's own base intensity. With no audio director
		// (the level runs the template game mode) the cue is
		// broadcast only, and the log says so.
		if (UEchoAudioDirector* Audio = FindAudioDirector())
		{
			Audio->ApplyLightCue(FName(*Event.Detail), Event.LightMultiplier);
		}
		else
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoSetPieceDirector: no audio director for set piece '%s' — light cue '%s' x%.2f does not apply."),
				*CurrentSpec.PieceId.ToString(), *Event.Detail, Event.LightMultiplier);
		}
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else if (Event.Kind == FName(TEXT("sound")))
	{
		// Sound (code sprint 17, ECHO-CODE-17): the audio
		// director plays the event when its detail exactly
		// matches an SFX_EVENTS key (0 of the 13 sound events
		// do — the details are free text like "floorboard
		// creak, then nothing"); otherwise it logs and
		// broadcasts OnSetPieceSoundUnresolved, and the level
		// acts on the detail. Either way the event broadcasts
		// below, so a level that already acts on the hook
		// keeps working.
		if (UEchoAudioDirector* Audio = FindAudioDirector())
		{
			Audio->PlaySetPieceSound(Event.Detail);
		}
		else
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoSetPieceDirector: no audio director for set piece '%s' — sound '%s' does not play."),
				*CurrentSpec.PieceId.ToString(), *Event.Detail);
		}
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else if (Event.Kind == FName(TEXT("destruction")))
	{
		// Destruction (code sprint 18, ECHO-CODE-18): the
		// destruction hook fractures the geometry the event
		// names — the per-label collection first, then every
		// collection on the actors tagged
		// "Destruction_<PieceId>" — and falls back to the
		// paper-tear ripple material broadcast when there is
		// no geometry at all. The event still broadcasts
		// below, so a level that already acts on the hook
		// keeps working.
		if (Destruction)
		{
			Destruction->ApplyDestruction(CurrentSpec.PieceId, Event.Label, Event.Detail);
		}
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else if (Event.Kind == FName(TEXT("dialogue")))
	{
		// Hook, unchanged: the level acts on it (the subtitle
		// HUD for dialogue). The director never plays VO itself
		// — those assets do not exist yet.
		OnSetPieceEvent.Broadcast(CurrentSpec.PieceId, Event.Label, Event.Kind, Event.Detail);
	}
	else
	{
		// Fail-safe: an unknown kind logs a warning and the piece
		// continues with the rest — never a crash.
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoSetPieceDirector: set piece '%s' event '%s' has unknown kind '%s' — skipping it."),
			*CurrentSpec.PieceId.ToString(), *Event.Label, *Event.Kind.ToString());
	}
}

void AEchoSetPieceDirector::StartRailDolly(FName RailId)
{
	const FEchoCameraRail* Rail = FEchoSetPieceData::FindRail(RailId);
	if (!Rail || Rail->Waypoints.Num() < 2)
	{
		// Fail-safe: an unknown rail (or one with a single point)
		// logs a warning and the piece continues with the rest.
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoSetPieceDirector: set piece '%s' names unknown rail '%s' — skipping the camera event."),
			*CurrentSpec.PieceId.ToString(), *RailId.ToString());
		return;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}
	if (!SetPieceCamera)
	{
		SetPieceCamera = World->SpawnActor<ACineCameraActor>(
			ACineCameraActor::StaticClass(), FVector::ZeroVector, FRotator::ZeroRotator);
		if (!SetPieceCamera)
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoSetPieceDirector: could not spawn a CineCameraActor for rail '%s' — skipping the camera event."),
				*RailId.ToString());
			return;
		}
		if (APlayerController* Controller = UGameplayStatics::GetPlayerController(World, 0))
		{
			RailController = Controller;
			SavedViewTarget = Controller->GetViewTarget();
			Controller->SetViewTarget(SetPieceCamera);
		}
	}

	// The dolly runs until the next event (or the piece end): the
	// Python data carries no per-event duration, so the window is
	// the gap to the next staged event.
	float WindowSeconds = PieceEndTailSeconds;
	for (int32 Index = NextEventIndex + 1; Index < CurrentSpec.Events.Num(); ++Index)
	{
		WindowSeconds = CurrentSpec.Events[Index].TimeSeconds - ElapsedSeconds;
		break;
	}
	ActiveRail = Rail;
	RailStartSeconds = ElapsedSeconds;
	RailWindowSeconds = FMath::Max(WindowSeconds, 0.5f);
	OnSetPieceCameraRail.Broadcast(RailId);
	UpdateRailCamera();
}

void AEchoSetPieceDirector::UpdateRailCamera()
{
	if (!ActiveRail || !SetPieceCamera)
	{
		return;
	}
	if (ActiveRail->Waypoints.Num() < 2)
	{
		return;
	}
	// Progress along the rail, 0 at the event's start, 1 at the
	// end of its window. The camera looks along the direction of
	// travel (the next waypoint), since the rails carry no look
	// targets of their own.
	const float Alpha = FMath::Clamp(
		(ElapsedSeconds - RailStartSeconds) / RailWindowSeconds, 0.0f, 1.0f);
	const float SegmentFloat = Alpha * static_cast<float>(ActiveRail->Waypoints.Num() - 1);
	const int32 Segment = FMath::Min(
		static_cast<int32>(SegmentFloat), ActiveRail->Waypoints.Num() - 2);
	const float SegmentAlpha = FMath::Clamp(SegmentFloat - static_cast<float>(Segment), 0.0f, 1.0f);
	const FVector CameraLocation = FMath::Lerp(
		ActiveRail->Waypoints[Segment], ActiveRail->Waypoints[Segment + 1], SegmentAlpha);
	const FVector LookTarget = ActiveRail->Waypoints[FMath::Min(
		Segment + 1, ActiveRail->Waypoints.Num() - 1)];
	const FVector ToTarget = LookTarget - CameraLocation;
	const FRotator CameraRotation = ToTarget.IsNearlyZero()
		? SetPieceCamera->GetActorRotation()
		: FRotationMatrix::MakeFromX(ToTarget.GetSafeNormal()).Rotator();
	SetPieceCamera->SetActorLocationAndRotation(CameraLocation, CameraRotation);
}

void AEchoSetPieceDirector::EndRailDolly()
{
	if (RailController)
	{
		if (SavedViewTarget)
		{
			RailController->SetViewTarget(SavedViewTarget);
		}
		RailController = nullptr;
		SavedViewTarget = nullptr;
	}
	if (SetPieceCamera)
	{
		SetPieceCamera->Destroy();
		SetPieceCamera = nullptr;
	}
	ActiveRail = nullptr;
}

void AEchoSetPieceDirector::RestoreTimeDilation()
{
	SlowmoRemainingSeconds = 0.0f;
	UGameplayStatics::SetGlobalTimeDilation(GetWorld(), 1.0f);
}

void AEchoSetPieceDirector::RestorePiece()
{
	EndRailDolly();
	if (SlowmoRemainingSeconds > 0.0f)
	{
		RestoreTimeDilation();
	}
	SetPieceState = EEchoSetPieceState::Idle;
	NextEventIndex = 0;
	ElapsedSeconds = 0.0f;
}

void AEchoSetPieceDirector::FinishPiece()
{
	const FName FinishedId = CurrentSpec.PieceId;
	// Captured before the restore, like FinishedId: the
	// restore does not clear CurrentSpec today, but the beat
	// belongs to the piece that just played, not to whatever
	// plays next.
	const FName FinishedBeat = CurrentSpec.Beat;
	RestorePiece();
	SetPieceState = EEchoSetPieceState::Finished;
	OnSetPieceFinished.Broadcast(FinishedId);
	// The piece's beat is complete on the save too
	// (ECHO-CODE-22): the game mode marks it and fires the
	// autosave check for it. Every one of the 16 pieces has a
	// Beat in the generated table, so this always reports —
	// the NAME_None guard is for a hand-built spec only.
	ReportBeatCompleted(FinishedBeat);
}

void AEchoSetPieceDirector::ReportBeatCompleted(FName BeatId) const
{
	if (BeatId.IsNone())
	{
		return;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		GameMode->OnBeatCompleted(BeatId);
	}
}

// ---------------------------------------------------------------- state machines

UEchoStateMachine* AEchoSetPieceDirector::FindMachineForPiece(FName PieceId)
{
	if (PieceId == FName(TEXT("lab_portal")))
	{
		return PortalSurge;
	}
	if (PieceId == FName(TEXT("campus_siege")))
	{
		return BreachRun;
	}
	if (PieceId == FName(TEXT("gombe_mound")))
	{
		return TermiteWatch;
	}
	if (PieceId == FName(TEXT("trial1_lock")))
	{
		return LockHold;
	}
	return nullptr;
}

void AEchoSetPieceDirector::ResetMachineForPiece(FName PieceId)
{
	UEchoStateMachine* Machine = FindMachineForPiece(PieceId);
	if (Machine)
	{
		Machine->Reset();
	}
}

FName AEchoSetPieceDirector::GetPieceIdForMachine(FName MachineId) const
{
	if (MachineId == FName(TEXT("portal_surge")))
	{
		return FName(TEXT("lab_portal"));
	}
	if (MachineId == FName(TEXT("breach_run")))
	{
		return FName(TEXT("campus_siege"));
	}
	if (MachineId == FName(TEXT("termite_watch")))
	{
		return FName(TEXT("gombe_mound"));
	}
	if (MachineId == FName(TEXT("lock_hold")))
	{
		return FName(TEXT("trial1_lock"));
	}
	return NAME_None;
}

UEchoAudioDirector* AEchoSetPieceDirector::FindAudioDirector() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		return GameMode->GetAudioDirector();
	}
	return nullptr;
}

void AEchoSetPieceDirector::HandleMachineReset(FName MachineId)
{
	// A machine reset only fails the piece when that machine's
	// piece is the one playing. A reset outside its piece (level
	// code driving a machine on its own) is not a fail — it
	// only logs.
	if (SetPieceState != EEchoSetPieceState::Playing)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoSetPieceDirector: state machine '%s' reset while no piece is playing — nothing to fail."),
			*MachineId.ToString());
		return;
	}
	if (GetPieceIdForMachine(MachineId) != CurrentSpec.PieceId)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoSetPieceDirector: state machine '%s' reset while piece '%s' is playing — not its machine, nothing to fail."),
			*MachineId.ToString(),
			*CurrentSpec.PieceId.ToString());
		return;
	}
	// FailPiece broadcasts the spec's fail condition and
	// checkpoint reset text (all four machine pieces carry a
	// fail field); the piece resets and can be run again.
	FailPiece(CurrentSpec.FailCondition);
}
