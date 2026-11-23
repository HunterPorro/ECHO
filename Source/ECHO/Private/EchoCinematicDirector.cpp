// Cinematic director — implementation.

#include "EchoCinematicDirector.h"
#include "Camera/CameraActor.h"
#include "CineCameraActor.h"
#include "EchoAudioDirector.h"
#include "EchoGameMode.h"
#include "EchoTTSEngine.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "LevelSequence.h"
#include "LevelSequenceActor.h"
#include "LevelSequencePlayer.h"
#include "Math/UnrealMathUtility.h"
#include "MovieSceneSequencePlaybackSettings.h"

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

	// A referenced sequence is driven by its
	// ULevelSequencePlayer, not by this clock — the player
	// fires OnFinished, and Tick has nothing to advance.
	if (bPlayingReferenced)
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
		EnqueueNarrationForSubtitle(CurrentSpec.SubtitleBeat);
	}

	UpdateCamera();
}

bool AEchoCinematicDirector::PlaySequence(FName SequenceId)
{
	const FEchoCinematicSpec* Spec = FEchoCinematicData::FindSequence(SequenceId);
	if (!Spec)
	{
		// One of the 4 referenced sequences (cinematics.py
		// EXISTING) plays as a LevelSequence asset through a
		// ULevelSequencePlayer (code sprint 17, ECHO-CODE-17)
		// — not through the shot clock.
		if (FEchoCinematicData::FindExisting(SequenceId))
		{
			return PlayReferencedSequence(SequenceId);
		}
		UE_LOG(LogTemp, Error,
			TEXT("AEchoCinematicDirector: unknown cinematic sequence '%s' — check the generated data table."),
			*SequenceId.ToString());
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

	// The music cue for this sequence (code sprint 17,
	// ECHO-CODE-17): CINE_META's music_cue, played through the
	// game mode's audio director. With no audio director (the
	// level runs the template game mode) the cue simply does
	// not play — the sequence still plays, and the log says
	// which cue was skipped. A cue with no sound assigned
	// broadcasts its request delegate from the director.
	if (CurrentSpec.MusicCue != NAME_None)
	{
		if (UEchoAudioDirector* Audio = FindAudioDirector())
		{
			Audio->PlayMusicCue(CurrentSpec.MusicCue);
		}
		else
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoCinematicDirector: no audio director for sequence '%s' — music cue '%s' does not play."),
				*SequenceId.ToString(), *CurrentSpec.MusicCue.ToString());
		}
	}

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
	EnqueueNarrationForSubtitle(CurrentSpec.SubtitleBeat);
	UpdateCamera();
	return true;
}

bool AEchoCinematicDirector::PlayReferencedSequence(FName SequenceId)
{
	const FEchoExistingSequence* Existing = FEchoCinematicData::FindExisting(SequenceId);
	if (!Existing)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoCinematicDirector: '%s' is not a referenced sequence — check cinematics.py EXISTING."),
			*SequenceId.ToString());
		return false;
	}

	// There is no data-only fallback for a referenced sequence:
	// the LevelSequence asset IS the sequence (its tracks carry
	// the camera, the dialogue, and the music). With no asset
	// assigned, the call logs and returns false — the level
	// still has the shot-interpolated sequences to play.
	TObjectPtr<ULevelSequence> SequenceAsset = ReferencedSequenceAssets.FindRef(SequenceId);
	if (!SequenceAsset)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoCinematicDirector: no LevelSequence asset assigned for referenced sequence '%s' (built by %s, %d frames, on %s) — assign ReferencedSequenceAssets['%s'] on the director (asset /Game/ECHO/Cinematics/%s)."),
			*SequenceId.ToString(), *Existing->BuiltBy, Existing->Frames,
			*Existing->MapName.ToString(), *SequenceId.ToString(), *SequenceId.ToString());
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
			TEXT("AEchoCinematicDirector: no player controller for referenced sequence '%s' — cannot take the view target."),
			*SequenceId.ToString());
		return false;
	}

	// The player drives the playback (auto-play, normal rate,
	// no loop). The director takes the input itself, the same
	// way it does for a shot-interpolated sequence — the
	// player's own input flags stay off, so a skip is the one
	// path back to the player.
	FMovieSceneSequencePlaybackSettings Settings;
	Settings.bAutoPlay = true;
	Settings.PlayRate = 1.0f;
	Settings.bDisableMovementInput = false;
	Settings.bDisableLookAtInput = false;
	Settings.bHidePlayer = false;
	Settings.bHideHud = false;

	ALevelSequenceActor* SequenceActor = nullptr;
	ReferencedPlayer = ULevelSequencePlayer::CreateLevelSequencePlayer(
		this, SequenceAsset, Settings, SequenceActor);
	if (!ReferencedPlayer)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoCinematicDirector: could not create a ULevelSequencePlayer for referenced sequence '%s'."),
			*SequenceId.ToString());
		return false;
	}
	ReferencedSequenceActor = SequenceActor;
	ReferencedPlayer->OnFinished.AddDynamic(this, &AEchoCinematicDirector::HandleReferencedSequenceFinished);

	CurrentReferencedId = SequenceId;
	bPlayingReferenced = true;
	PlayingController = Controller;
	SavedViewTarget = Controller->GetViewTarget();
	Controller->SetIgnoreMoveInput(true);
	Controller->SetIgnoreLookInput(true);
	CinematicState = EEchoCinematicState::Playing;

	OnCinematicStarted.Broadcast(SequenceId);

	// The asset's own tracks carry the dialogue, so there is no
	// per-shot subtitle — unless the designer assigned a
	// narration beat for this sequence, in which case it
	// broadcasts once, at the start, with no focus actor.
	if (FName SubtitleBeat = ReferencedSubtitleBeats.FindRef(SequenceId);
		SubtitleBeat != NAME_None)
	{
		OnCinematicSubtitle.Broadcast(SubtitleBeat, NAME_None);
		EnqueueNarrationForSubtitle(SubtitleBeat);
	}
	return true;
}

void AEchoCinematicDirector::HandleReferencedSequenceFinished()
{
	if (!bPlayingReferenced)
	{
		return;
	}
	const FName FinishedId = CurrentReferencedId;
	// The player has already finished: stop it now, before the
	// restore, so the restore destroys the sequence actor after
	// the player stops (the documented order). No RemoveDynamic
	// here — removing a binding during its own broadcast is
	// unsafe, and the player is dropped and garbage-collected
	// either way; the stop path (RestoreGameplay) still unbinds
	// when a playing sequence is stopped or skipped.
	if (ReferencedPlayer)
	{
		ReferencedPlayer->Stop();
		ReferencedPlayer = nullptr;
	}
	RestoreGameplay();
	CinematicState = EEchoCinematicState::Finished;
	OnCinematicFinished.Broadcast(FinishedId);
	// No beat report here (ECHO-CODE-22): FEchoExistingSequence
	// carries no Beat — cinematics.py EXISTING has no beat per
	// sequence, only map / built_by / frames / note — so there
	// is no beat to mark. The likely beats (P03 for the
	// unveiling, B11 for the Trial 1 shift) are a designer
	// decision, not data; marking a guessed beat could satisfy
	// a shift gate early, so the director reports nothing
	// rather than guessing. The level that plays a referenced
	// sequence reports its own beat through the game mode's
	// OnBeatCompleted when it knows which beat it is.
}

UEchoAudioDirector* AEchoCinematicDirector::FindAudioDirector() const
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

UEchoTTSEngine* AEchoCinematicDirector::FindTTSEngine() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		return GameMode->GetTTSEngine();
	}
	return nullptr;
}

void AEchoCinematicDirector::EnqueueNarrationForSubtitle(FName SubtitleBeat) const
{
	if (SubtitleBeat.IsNone())
	{
		return;
	}
	// A beat with no narration caption is a no-op (most
	// subtitle beats are dialogue beats — their lines reach
	// TTS through the dialogue director, not here), and a
	// missing engine is a no-op too: the subtitle still
	// broadcasts, and the caption is still shown by the HUD.
	if (UEchoTTSEngine* TTS = FindTTSEngine())
	{
		TTS->EnqueueNarration(SubtitleBeat);
	}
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
	// A referenced sequence has no CurrentSpec — its id is the
	// one the player is driving.
	const FName SkippedId = bPlayingReferenced
		? CurrentReferencedId : CurrentSpec.SequenceId;
	// A skipped sequence still completes its beat (ECHO-CODE-22):
	// the Python directors' skip() marks the beat complete and
	// advances, so the C++ skip reports it too. A referenced
	// sequence has no beat in the data (FEchoExistingSequence
	// carries no Beat), so a skipped referenced sequence
	// reports nothing — see HandleReferencedSequenceFinished.
	// Captured before the restore, like SkippedId: the restore
	// does not clear CurrentSpec today, but the beat belongs to
	// the sequence that just played, not to whatever plays next.
	const FName SkippedBeat = bPlayingReferenced
		? NAME_None : CurrentSpec.Beat;
	RestoreGameplay();
	OnCinematicSkipped.Broadcast(SkippedId);
	ReportBeatCompleted(SkippedBeat);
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
	// A referenced sequence stops with its player: unbind the
	// finish handler first, so a stop does not fire the finish
	// broadcast on the way out, then stop the player and drop
	// the actor it spawned.
	if (ReferencedPlayer)
	{
		ReferencedPlayer->OnFinished.RemoveDynamic(this, &AEchoCinematicDirector::HandleReferencedSequenceFinished);
		ReferencedPlayer->Stop();
		ReferencedPlayer = nullptr;
	}
	if (ReferencedSequenceActor)
	{
		ReferencedSequenceActor->Destroy();
		ReferencedSequenceActor = nullptr;
	}
	CurrentReferencedId = NAME_None;
	bPlayingReferenced = false;
	// The music cue this sequence started stops with it — a
	// skipped or finished cinematic does not leave its music
	// playing over gameplay. With no audio director there is
	// nothing to stop.
	if (UEchoAudioDirector* Audio = FindAudioDirector())
	{
		Audio->StopMusic();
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
	// Captured before the restore, like FinishedId.
	const FName FinishedBeat = CurrentSpec.Beat;
	RestoreGameplay();
	CinematicState = EEchoCinematicState::Finished;
	OnCinematicFinished.Broadcast(FinishedId);
	// The sequence's beat is complete on the save too
	// (ECHO-CODE-22): the game mode marks it and fires the
	// autosave check for it.
	ReportBeatCompleted(FinishedBeat);
}

void AEchoCinematicDirector::ReportBeatCompleted(FName BeatId) const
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
