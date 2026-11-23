// Cinematic director — implementation.

#include "EchoCinematicDirector.h"
#include "Camera/CameraActor.h"
#include "CineCameraActor.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Math/UnrealMathUtility.h"

AEchoCinematicDirector::AEchoCinematicDirector()
{
	PrimaryActorTick.bCanEverTick = true;
}

void AEchoCinematicDirector::BeginPlay()
{
	Super::BeginPlay();
}

void AEchoCinematicDirector::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	if (CinematicState != EEchoCinematicState::Playing)
	{
		return;
	}

	ElapsedSeconds += DeltaTime;
	const float DurationSeconds = static_cast<float>(CurrentSpec.TotalFrames) / EchoCinematicFPS;
	if (ElapsedSeconds >= DurationSeconds)
	{
		FinishSequence();
		return;
	}

	// Advance the shot when the playhead crosses a shot boundary.
	const int32 PlayheadFrame = static_cast<int32>(ElapsedSeconds * EchoCinematicFPS);
	int32 ShotIndex = INDEX_NONE;
	for (int32 Index = 0; Index < CurrentSpec.Shots.Num(); ++Index)
	{
		const FEchoCinematicShot& Shot = CurrentSpec.Shots[Index];
		if (PlayheadFrame >= Shot.StartFrame && PlayheadFrame < Shot.EndFrame)
		{
			ShotIndex = Index;
			break;
		}
	}
	if (ShotIndex == INDEX_NONE)
	{
		// The playhead is past the last shot's end but before the
		// sequence end (rounding): hold the last shot.
		ShotIndex = CurrentSpec.Shots.Num() - 1;
	}
	if (ShotIndex != CurrentShotIndex)
	{
		CurrentShotIndex = ShotIndex;
		const FEchoCinematicShot& Shot = CurrentSpec.Shots[CurrentShotIndex];
		OnCinematicShotChanged.Broadcast(CurrentSpec.SequenceId, Shot.Label);
		OnCinematicSubtitle.Broadcast(CurrentSpec.SubtitleBeat, Shot.FocusActor);
	}

	UpdateCamera();
}

bool AEchoCinematicDirector::PlaySequence(FName SequenceId)
{
	const FEchoCinematicSpec* Spec = FEchoCinematicData::FindSequence(SequenceId);
	if (!Spec)
	{
		if (FEchoCinematicData::FindExisting(SequenceId))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoCinematicDirector: sequence '%s' is a referenced LevelSequence asset (built by another module) — play it with a ULevelSequencePlayer, not this director."),
				*SequenceId.ToString());
		}
		else
		{
			UE_LOG(LogTemp, Error,
				TEXT("AEchoCinematicDirector: unknown cinematic sequence '%s' — check the generated data table."),
				*SequenceId.ToString());
		}
		return false;
	}

	if (CinematicState == EEchoCinematicState::Playing)
	{
		StopSequence();
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	APlayerController* Controller = UGameplayStatics::GetPlayerController(World, 0);
	if (!Controller)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoCinematicDirector: no player controller for sequence '%s' — cannot take the view target."),
			*SequenceId.ToString());
		return false;
	}

	CurrentSpec = *Spec;
	ElapsedSeconds = 0.0f;
	CurrentShotIndex = 0;
	PlayingController = Controller;
	SavedViewTarget = Controller->GetViewTarget();

	// The MRQ preset for this sequence (code sprint 16,
	// ECHO-CODE-16): the render instruction for the sequence
	// about to play — 1920x1080 / 24 fps / EXR / burn-in, from
	// the generated table. A missing preset only logs (the
	// sequence still plays; the preset asset is a laptop
	// step, not a playback gate).
	ApplyMRQPreset(SequenceId);

	CinematicCamera = World->SpawnActor<ACineCameraActor>(
		ACineCameraActor::StaticClass(), FVector::ZeroVector, FRotator::ZeroRotator);
	if (!CinematicCamera)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoCinematicDirector: could not spawn a CineCameraActor for sequence '%s'."),
			*SequenceId.ToString());
		PlayingController = nullptr;
		SavedViewTarget = nullptr;
		return false;
	}

	Controller->SetViewTarget(CinematicCamera);
	Controller->SetIgnoreMoveInput(true);
	Controller->SetIgnoreLookInput(true);
	CinematicState = EEchoCinematicState::Playing;

	const FEchoCinematicShot& FirstShot = CurrentSpec.Shots[0];
	OnCinematicStarted.Broadcast(CurrentSpec.SequenceId);
	OnCinematicShotChanged.Broadcast(CurrentSpec.SequenceId, FirstShot.Label);
	OnCinematicSubtitle.Broadcast(CurrentSpec.SubtitleBeat, FirstShot.FocusActor);
	UpdateCamera();
	return true;
}

bool AEchoCinematicDirector::ApplyMRQPreset(FName SequenceId)
{
	const FEchoMRQPreset* Preset = FEchoMRQData::FindPresetForSequence(SequenceId);
	if (!Preset)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoCinematicDirector: no MRQ preset spec for sequence '%s' — the sequence plays without one. The 4 referenced sequences have no preset; for a director-played sequence, re-run Kit/tools/gen_mrq_data.py."),
			*SequenceId.ToString());
		return false;
	}

	// The spec is the render instruction: 1920x1080, 24 fps,
	// EXR, burn-in — the values cinematics.py MRQ_PRESET_SPECS
	// holds. The preset ASSET (UMoviePipelineMasterConfig,
	// MRQ_<SequenceId>_1080p_Draft, copied from
	// MRQ_Gala_1080p_Draft and pointed at
	// /Game/ECHO/Cinematics/<SequenceId>) is a laptop step:
	// this remembers the spec and hands the name to the
	// render pipeline through OnMRQPresetApplied. It does not
	// create the asset, and a sequence whose asset does not
	// exist yet still plays — the render just has no preset
	// to queue against.
	ActiveMRQPreset = *Preset;
	OnMRQPresetApplied.Broadcast(SequenceId, Preset->PresetName);
	UE_LOG(LogTemp, Log,
		TEXT("AEchoCinematicDirector: MRQ preset '%s' applied to sequence '%s' (%dx%d, %d fps, %s, burn-in %s) — render with /Game/ECHO/Cinematics/%s."),
		*Preset->PresetName.ToString(), *SequenceId.ToString(),
		Preset->ResolutionX, Preset->ResolutionY, Preset->FrameRate,
		*Preset->OutputFormat, Preset->bBurnIn ? TEXT("on") : TEXT("off"),
		*Preset->SequencePath);
	return true;
}

void AEchoCinematicDirector::StopSequence()
{
	if (CinematicState != EEchoCinematicState::Playing)
	{
		return;
	}
	RestoreGameplay();
}

void AEchoCinematicDirector::SkipSequence()
{
	if (CinematicState != EEchoCinematicState::Playing)
	{
		return;
	}
	const FName SkippedId = CurrentSpec.SequenceId;
	RestoreGameplay();
	OnCinematicSkipped.Broadcast(SkippedId);
}

bool AEchoCinematicDirector::IsPlaying() const
{
	return CinematicState == EEchoCinematicState::Playing;
}

FName AEchoCinematicDirector::GetCurrentSequenceId() const
{
	return CinematicState == EEchoCinematicState::Playing
		? CurrentSpec.SequenceId : NAME_None;
}

FName AEchoCinematicDirector::GetCurrentShotLabel() const
{
	if (CinematicState != EEchoCinematicState::Playing
		|| !CurrentSpec.Shots.IsValidIndex(CurrentShotIndex))
	{
		return NAME_None;
	}
	return CurrentSpec.Shots[CurrentShotIndex].Label;
}

float AEchoCinematicDirector::GetElapsedSeconds() const
{
	return ElapsedSeconds;
}

AActor* AEchoCinematicDirector::ResolveFocusActor(FName FocusActor) const
{
	if (FocusActor == NAME_None)
	{
		return nullptr;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	TArray<AActor*> Found;
	UGameplayStatics::GetAllActorsWithTag(World, FocusActor, Found);
	if (Found.Num() == 0)
	{
		// Fail-safe: the shot plays on its camera move alone.
		// The focus actor is a tag on a placed actor; a level that
		// never placed one still gets the cinematic.
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoCinematicDirector: focus actor '%s' is not in the level — shot '%s' plays without it."),
			*FocusActor.ToString(), *GetCurrentShotLabel().ToString());
		return nullptr;
	}
	return Found[0];
}

void AEchoCinematicDirector::UpdateCamera()
{
	if (!CinematicCamera || !CurrentSpec.Shots.IsValidIndex(CurrentShotIndex))
	{
		return;
	}
	const FEchoCinematicShot& Shot = CurrentSpec.Shots[CurrentShotIndex];

	// Alpha inside this shot (0 at its first frame, 1 at its last).
	const float ShotStartSeconds = static_cast<float>(Shot.StartFrame) / EchoCinematicFPS;
	const float ShotDurationSeconds =
		static_cast<float>(Shot.EndFrame - Shot.StartFrame) / EchoCinematicFPS;
	float Alpha = 0.0f;
	if (ShotDurationSeconds > 0.0f)
	{
		Alpha = FMath::Clamp((ElapsedSeconds - ShotStartSeconds) / ShotDurationSeconds, 0.0f, 1.0f);
	}
	// Static shots move linearly (the Python's ease 0.0); every
	// other move eases in and out (the Python's ease 0.6).
	const float EasedAlpha = Shot.Move == FName(TEXT("static"))
		? Alpha : Alpha * Alpha * (3.0f - 2.0f * Alpha);

	FVector CameraLocation = FMath::Lerp(Shot.CamStart, Shot.CamEnd, EasedAlpha);
	FVector TargetLocation = FMath::Lerp(Shot.TargetStart, Shot.TargetEnd, EasedAlpha);

	// Handheld: a small sine wobble on the camera, so the shot
	// reads as held, not locked off.
	if (Shot.Move == FName(TEXT("handheld")))
	{
		const float WobbleTime = ElapsedSeconds * HandheldFrequencyHz * 2.0f * PI;
		CameraLocation.X += HandheldAmplitudeCm * FMath::Sin(WobbleTime);
		CameraLocation.Y += HandheldAmplitudeCm * FMath::Sin(WobbleTime * 0.83f);
		CameraLocation.Z += HandheldAmplitudeCm * 0.5f * FMath::Sin(WobbleTime * 1.17f);
	}

	// A focus actor overrides the shot's target point: the camera
	// tracks the actor instead of the empty mark.
	if (AActor* Focus = ResolveFocusActor(Shot.FocusActor))
	{
		TargetLocation = Focus->GetActorLocation();
	}

	const FVector ToTarget = TargetLocation - CameraLocation;
	const FRotator CameraRotation = ToTarget.IsNearlyZero()
		? CinematicCamera->GetActorRotation()
		: FRotationMatrix::MakeFromX(ToTarget.GetSafeNormal()).Rotator();
	CinematicCamera->SetActorLocationAndRotation(CameraLocation, CameraRotation);
}

void AEchoCinematicDirector::RestoreGameplay()
{
	if (PlayingController)
	{
		if (SavedViewTarget)
		{
			PlayingController->SetViewTarget(SavedViewTarget);
		}
		PlayingController->SetIgnoreMoveInput(false);
		PlayingController->SetIgnoreLookInput(false);
		PlayingController = nullptr;
		SavedViewTarget = nullptr;
	}
	if (CinematicCamera)
	{
		CinematicCamera->Destroy();
		CinematicCamera = nullptr;
	}
	CinematicState = EEchoCinematicState::Idle;
	CurrentShotIndex = INDEX_NONE;
	ElapsedSeconds = 0.0f;
	// The active preset goes back to default with the
	// sequence: GetActiveMRQPreset reads the preset of the
	// sequence currently playing, and nothing is playing now.
	ActiveMRQPreset = FEchoMRQPreset();
}

void AEchoCinematicDirector::FinishSequence()
{
	const FName FinishedId = CurrentSpec.SequenceId;
	RestoreGameplay();
	CinematicState = EEchoCinematicState::Finished;
	OnCinematicFinished.Broadcast(FinishedId);
}
