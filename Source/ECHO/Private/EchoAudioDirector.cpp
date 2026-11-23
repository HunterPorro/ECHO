// Audio director — implementation.

#include "EchoAudioDirector.h"
#include "Components/AudioComponent.h"
#include "Components/LightComponent.h"
#include "EchoGameMode.h"
#include "EchoSoundMix.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Sound/SoundBase.h"

UEchoAudioDirector::UEchoAudioDirector()
{
	SoundMix = CreateDefaultSubobject<UEchoSoundMix>(TEXT("SoundMix"));
}

float UEchoAudioDirector::DbToLinear(float Db)
{
	return FMath::Pow(10.0f, Db / 20.0f);
}

float UEchoAudioDirector::GetMusicVolumeFactor() const
{
	// The game mode's player settings when one is available;
	// the Python defaults (music 70, master 80) when it is not
	// — so the mix matches the directors either way.
	const UWorld* World = GetWorld();
	const AEchoGameMode* GameMode = World
		? Cast<AEchoGameMode>(World->GetAuthGameMode()) : nullptr;
	const int32 MusicVolume = GameMode ? GameMode->PlayerSettings.MusicVolume : 70;
	const int32 MasterVolume = GameMode ? GameMode->PlayerSettings.MasterVolume : 80;
	return (static_cast<float>(MusicVolume) / 100.0f)
		* (static_cast<float>(MasterVolume) / 100.0f);
}

float UEchoAudioDirector::GetSfxVolumeFactor() const
{
	const UWorld* World = GetWorld();
	const AEchoGameMode* GameMode = World
		? Cast<AEchoGameMode>(World->GetAuthGameMode()) : nullptr;
	const int32 SfxVolume = GameMode ? GameMode->PlayerSettings.SfxVolume : 80;
	const int32 MasterVolume = GameMode ? GameMode->PlayerSettings.MasterVolume : 80;
	return (static_cast<float>(SfxVolume) / 100.0f)
		* (static_cast<float>(MasterVolume) / 100.0f);
}

float UEchoAudioDirector::GetAmbienceVolumeFactor() const
{
	const UWorld* World = GetWorld();
	const AEchoGameMode* GameMode = World
		? Cast<AEchoGameMode>(World->GetAuthGameMode()) : nullptr;
	const int32 AmbienceVolume = GameMode ? GameMode->PlayerSettings.AmbienceVolume : 70;
	const int32 MasterVolume = GameMode ? GameMode->PlayerSettings.MasterVolume : 80;
	return (static_cast<float>(AmbienceVolume) / 100.0f)
		* (static_cast<float>(MasterVolume) / 100.0f);
}

float UEchoAudioDirector::GetVoVolumeFactor() const
{
	const UWorld* World = GetWorld();
	const AEchoGameMode* GameMode = World
		? Cast<AEchoGameMode>(World->GetAuthGameMode()) : nullptr;
	const int32 VoVolume = GameMode ? GameMode->PlayerSettings.VoVolume : 90;
	const int32 MasterVolume = GameMode ? GameMode->PlayerSettings.MasterVolume : 80;
	return (static_cast<float>(VoVolume) / 100.0f)
		* (static_cast<float>(MasterVolume) / 100.0f);
}

void UEchoAudioDirector::UpdateMusicVolume()
{
	if (!MusicAudio)
	{
		return;
	}
	// Always from the base music volume and the current ducking
	// dB — never compounded, so a new context and a clear both
	// land exactly where the table says.
	MusicAudio->SetVolumeMultiplier(
		GetMusicVolumeFactor() * DbToLinear(CurrentMusicDuckDb));
}

bool UEchoAudioDirector::PlayMusicCue(FName CueId)
{
	const FEchoMusicCue* Cue = FEchoAudioData::FindMusicCue(CueId);
	if (!Cue)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: unknown music cue '%s' — check audio.py MUSIC_CUES."),
			* CueId.ToString());
		return false;
	}

	// One cue at a time: the old one stops first.
	StopMusic();
	CurrentMusicCue = CueId;

	TObjectPtr<USoundBase> Sound = MusicCueSounds.FindRef(CueId);
	if (!Sound)
	{
		// The cue is the instruction, the sound is the wiring:
		// the cue is still "playing" (CurrentMusicCue is set)
		// and the request broadcasts, so a MetaSound / Sound Cue
		// can be wired in Blueprint — the sequence still plays.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no sound assigned for music cue '%s' (%s, %d bpm) — assign MusicCueSounds['%s'] on the game mode's audio director, or bind OnMusicCueRequested."),
			* CueId.ToString(), *Cue->Mood, Cue->TempoBpm, *CueId.ToString());
		OnMusicCueRequested.Broadcast(CueId);
		return true;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: no world for music cue '%s'."),
			* CueId.ToString());
		return false;
	}
	MusicAudio = UGameplayStatics::SpawnSound2D(World, Sound, GetMusicVolumeFactor());
	UpdateMusicVolume();
	return true;
}

void UEchoAudioDirector::StopMusic()
{
	if (MusicAudio)
	{
		MusicAudio->Stop();
		MusicAudio = nullptr;
	}
	CurrentMusicCue = NAME_None;
}

bool UEchoAudioDirector::PlaySfx(FName EventId, FVector Location)
{
	const FEchoSfxEvent* Event = FEchoAudioData::FindSfxEvent(EventId);
	if (!Event)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: unknown SFX event '%s' — check audio.py SFX_EVENTS."),
			* EventId.ToString());
		return false;
	}

	TObjectPtr<USoundBase> Sound = SfxSounds.FindRef(EventId);
	if (!Sound)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no sound assigned for SFX event '%s' (%s, priority %d) — assign SfxSounds['%s'] on the game mode's audio director, or bind OnSfxRequested."),
			* EventId.ToString(), *Event->Note, Event->Priority, *EventId.ToString());
		OnSfxRequested.Broadcast(EventId);
		return true;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	if (Event->Source == FName(TEXT("ui")))
	{
		// UI events play 2D — the location is ignored.
		UGameplayStatics::SpawnSound2D(World, Sound, GetSfxVolumeFactor());
	}
	else
	{
		UGameplayStatics::PlaySoundAtLocation(World, Sound, Location, FRotator::ZeroRotator, GetSfxVolumeFactor());
	}
	return true;
}

bool UEchoAudioDirector::PlaySfx2D(FName EventId)
{
	const FEchoSfxEvent* Event = FEchoAudioData::FindSfxEvent(EventId);
	if (!Event)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: unknown SFX event '%s' — check audio.py SFX_EVENTS."),
			* EventId.ToString());
		return false;
	}

	TObjectPtr<USoundBase> Sound = SfxSounds.FindRef(EventId);
	if (!Sound)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no sound assigned for SFX event '%s' (%s, priority %d) — assign SfxSounds['%s'] on the game mode's audio director, or bind OnSfxRequested."),
			* EventId.ToString(), *Event->Note, Event->Priority, *EventId.ToString());
		OnSfxRequested.Broadcast(EventId);
		return true;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	UGameplayStatics::SpawnSound2D(World, Sound, GetSfxVolumeFactor());
	return true;
}

bool UEchoAudioDirector::PlayVoLine(FName LineId)
{
	if (LineId.IsNone())
	{
		return false;
	}

	// One line at a time: the old one stops first.
	StopVoLine();
	CurrentVoLine = LineId;

	TObjectPtr<USoundBase> Sound = VoLineSounds.FindRef(LineId);
	if (!Sound)
	{
		// The line id is the instruction, the sound is the
		// wiring: the line is still "playing" (CurrentVoLine
		// is set) and the request broadcasts, so a MetaSound
		// / Sound Cue can be wired in Blueprint — the
		// dialogue still completes. No VO has been recorded
		// yet (263 beats / 527 lines scripted — 258 dialogue
		// beats / 520 choice lines + 5 bark beats / 7 lines
		// in VO_DEEP), so this is the normal case today, not
		// an error.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no sound assigned for VO line '%s' — assign VoLineSounds['%s'] on the game mode's audio director, or bind OnVoLineRequested."),
			*LineId.ToString(), *LineId.ToString());
		OnVoLineRequested.Broadcast(LineId);
		return true;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	VoAudio = UGameplayStatics::SpawnSound2D(World, Sound, GetVoVolumeFactor());
	return true;
}

void UEchoAudioDirector::StopVoLine()
{
	if (VoAudio)
	{
		VoAudio->Stop();
		VoAudio = nullptr;
	}
	CurrentVoLine = NAME_None;
}

bool UEchoAudioDirector::IsVoLinePlaying() const
{
	return VoAudio != nullptr && VoAudio->IsPlaying();
}

UAudioComponent* UEchoAudioDirector::PlaySfxLoopAttached(FName EventId, USceneComponent* AttachTo)
{
	const FEchoSfxEvent* Event = FEchoAudioData::FindSfxEvent(EventId);
	if (!Event)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: unknown SFX event '%s' — check audio.py SFX_EVENTS."),
			* EventId.ToString());
		return nullptr;
	}
	if (!AttachTo)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no component to attach SFX loop '%s' to."),
			* EventId.ToString());
		return nullptr;
	}

	TObjectPtr<USoundBase> Sound = SfxSounds.FindRef(EventId);
	if (!Sound)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no sound assigned for SFX event '%s' (%s, priority %d) — assign SfxSounds['%s'] on the game mode's audio director, or bind OnSfxRequested."),
			* EventId.ToString(), *Event->Note, Event->Priority, *EventId.ToString());
		OnSfxRequested.Broadcast(EventId);
		return nullptr;
	}

	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	// Attached, and stopped when the component is destroyed —
	// the caller also stops it explicitly when the visual
	// expires (the tool effects stop their loops in Tick).
	// The volume is the settings' SFX volume times master.
	return UGameplayStatics::SpawnSoundAttached(
		Sound, AttachTo, NAME_None, FVector::ZeroVector,
		EAttachLocation::KeepRelativeOffset, true, GetSfxVolumeFactor());
}

bool UEchoAudioDirector::HasSfxSound(FName EventId) const
{
	const TObjectPtr<USoundBase> Sound = SfxSounds.FindRef(EventId);
	return Sound != nullptr;
}

bool UEchoAudioDirector::PlayAmbience(FName StateId)
{
	const FEchoAmbienceBed* Bed = FEchoAudioData::FindAmbienceBed(StateId);
	if (!Bed)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: unknown ambience state '%s' — check audio.py AMBIENCE."),
			* StateId.ToString());
		return false;
	}
	if (CurrentAmbience == StateId)
	{
		// Already playing this bed — no restart, the music cue
		// would cut out and start over.
		return true;
	}

	// The bed's music cue is the bed's music: it starts through
	// PlayMusicCue, so the cue rules (one at a time, settings
	// volumes, request broadcast when unassigned) all apply.
	StopAmbience();
	CurrentAmbience = StateId;
	PlayMusicCue(Bed->MusicKey);

	// The bed sound itself (room tone) is designer-assigned per
	// state id. A state with no sound still starts its music cue
	// and still broadcasts — the room tone is the missing piece,
	// not the call.
	if (TObjectPtr<USoundBase> BedSound = AmbienceSounds.FindRef(StateId))
	{
		if (UWorld* World = GetWorld())
		{
			UGameplayStatics::SpawnSound2D(World, BedSound, GetAmbienceVolumeFactor());
		}
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: no bed sound assigned for ambience state '%s' (bed '%s') — assign AmbienceSounds['%s'] on the game mode's audio director."),
			* StateId.ToString(), *Bed->Bed.ToString(), *StateId.ToString());
	}

	OnAmbienceStarted.Broadcast(StateId, Bed->Bed, Bed->MusicKey);
	return true;
}

void UEchoAudioDirector::StopAmbience()
{
	if (CurrentAmbience == NAME_None)
	{
		return;
	}
	CurrentAmbience = NAME_None;
	// The bed's music cue stops with the bed. (A bed sound that
	// was spawned 2D has no component to stop — it plays out;
	// the bed sound is a room tone, not a loop the director owns.)
	StopMusic();
}

bool UEchoAudioDirector::ApplyDucking(FName ContextId)
{
	const FEchoDuckingContext* Context = FEchoAudioData::FindDuckingContext(ContextId);
	if (!Context)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoAudioDirector: unknown ducking context '%s' — check audio.py MIX_DUCKING."),
			* ContextId.ToString());
		return false;
	}
	CurrentDuckingContext = ContextId;

	// Mix-driven ducking first (code sprint 20, ECHO-CODE-20):
	// when a SoundMix asset is assigned, the mix owns the
	// duck — the direct volume path below is the fallback,
	// not an addition, so the two never stack. The component
	// stays at its base volume (CurrentMusicDuckDb 0) and the
	// mix ducks the buses, including the crowd bus the direct
	// path cannot reach. When the mix path fails (no mix
	// assigned, or no world to push into), fall through to
	// the direct path.
	if (SoundMix && SoundMix->HasMix())
	{
		if (SoundMix->ApplyDuckingContext(ContextId))
		{
			bDuckingViaMix = true;
			CurrentMusicDuckDb = 0.0f;
			// Restore the component to its base volume (a
			// previous direct duck is undone) — the mix owns
			// the duck from here, so the component must not
			// carry one of its own.
			UpdateMusicVolume();
			OnDuckingChanged.Broadcast(ContextId, Context->MusicDb, Context->AmbienceDb);
			return true;
		}
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: SoundMix ducking failed for context '%s' — falling back to direct volume ducking."),
			*ContextId.ToString());
	}
	bDuckingViaMix = false;
	CurrentMusicDuckDb = Context->MusicDb;
	UpdateMusicVolume();
	OnDuckingChanged.Broadcast(ContextId, Context->MusicDb, Context->AmbienceDb);
	return true;
}

void UEchoAudioDirector::ClearDucking()
{
	if (CurrentDuckingContext == NAME_None)
	{
		return;
	}
	CurrentDuckingContext = NAME_None;
	CurrentMusicDuckDb = 0.0f;
	// Mix-driven ducking (code sprint 20): pop the mix when
	// it owns the current duck. The direct path needs nothing
	// more than the volume restore below.
	if (bDuckingViaMix && SoundMix)
	{
		SoundMix->ClearDucking();
		bDuckingViaMix = false;
	}
	UpdateMusicVolume();
	OnDuckingChanged.Broadcast(NAME_None, 0.0f, 0.0f);
}

int32 UEchoAudioDirector::ApplyLightCue(FName LightName, float Multiplier)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return 0;
	}
	TArray<AActor*> Found;
	UGameplayStatics::GetAllActorsWithTag(World, LightName, Found);
	int32 Scaled = 0;
	for (AActor* Actor : Found)
	{
		if (!Actor)
		{
			continue;
		}
		TArray<ULightComponent*> Lights;
		Actor->GetComponents<ULightComponent>(Lights);
		for (ULightComponent* Light : Lights)
		{
			if (!Light)
			{
				continue;
			}
			// Remember the base intensity on first application, so
			// a second cue multiplies from the base, never from
			// the last cue.
			if (!BaseLightIntensities.Contains(Light))
			{
				BaseLightIntensities.Add(Light, Light->GetIntensity());
			}
			Light->SetIntensity(BaseLightIntensities[Light] * Multiplier);
			++Scaled;
		}
	}
	if (Scaled == 0)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoAudioDirector: light cue '%s' x%.2f found no light — no actor in the level carries the '%s' tag. The piece still plays; tag the light on the laptop."),
			* LightName.ToString(), Multiplier, *LightName.ToString());
	}
	OnLightCueApplied.Broadcast(LightName, Multiplier);
	return Scaled;
}

void UEchoAudioDirector::RestoreLights()
{
	for (auto& Pair : BaseLightIntensities)
	{
		if (Pair.Key)
		{
			Pair.Key->SetIntensity(Pair.Value);
		}
	}
	BaseLightIntensities.Empty();
}

bool UEchoAudioDirector::PlaySetPieceSound(const FString& Detail)
{
	// A set-piece sound event's detail is free text
	// ("floorboard creak, then nothing") — it is NOT an
	// SFX_EVENTS key. 0 of the 13 sound events in the Python
	// directors match a key exactly, so the normal case is the
	// broadcast below. Only an exact match plays.
	const FName EventId(*Detail);
	if (FEchoAudioData::FindSfxEvent(EventId))
	{
		FVector Location = FVector::ZeroVector;
		if (UWorld* World = GetWorld())
		{
			if (APawn* Pawn = UGameplayStatics::GetPlayerPawn(World, 0))
			{
				Location = Pawn->GetActorLocation();
			}
		}
		return PlaySfx(EventId, Location);
	}
	UE_LOG(LogTemp, Warning,
		TEXT("UEchoAudioDirector: set-piece sound '%s' matches no SFX event — the level acts on it (see OnSetPieceSoundUnresolved)."),
		* Detail);
	OnSetPieceSoundUnresolved.Broadcast(Detail);
	return false;
}
