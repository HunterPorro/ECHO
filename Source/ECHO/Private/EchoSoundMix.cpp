// The SoundMix — implementation.

#include "EchoSoundMix.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"
#include "Sound/SoundClass.h"
#include "Sound/SoundMix.h"

float UEchoSoundMix::DbToLinear(float Db)
{
	return FMath::Pow(10.0f, Db / 20.0f);
}

bool UEchoSoundMix::PushMix()
{
	if (!SoundMix)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoSoundMix: no SoundMix asset assigned — assign M_ECHO_Mix on the game mode's audio director (SoundMix -> SoundMix). The audio director ducks its own music component directly until then."));
		return false;
	}
	if (bMixPushed)
	{
		// Already on the stack — pushing twice would stack
		// the same mix.
		return true;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}
	UGameplayStatics::PushSoundMixModifier(World, SoundMix);
	bMixPushed = true;
	return true;
}

void UEchoSoundMix::PopMix()
{
	if (!bMixPushed || !SoundMix)
	{
		return;
	}
	if (UWorld* World = GetWorld())
	{
		UGameplayStatics::PopSoundMixModifier(World, SoundMix);
	}
	bMixPushed = false;
}

void UEchoSoundMix::SetClassAdjuster(USoundClass* SoundClass, float VolumeMultiplier)
{
	if (!SoundMix || !SoundClass)
	{
		return;
	}
	// Find the existing adjuster for this class, or add one.
	// The adjuster is set from the table each time, never
	// compounded, so a new context and a clear both land
	// exactly where the table says.
	for (FSoundClassAdjuster& Adjuster : SoundMix->SoundClassEffects)
	{
		if (Adjuster.SoundClass == SoundClass)
		{
			Adjuster.VolumeAdjuster = VolumeMultiplier;
			return;
		}
	}
	FSoundClassAdjuster Adjuster;
	Adjuster.SoundClass = SoundClass;
	Adjuster.VolumeAdjuster = VolumeMultiplier;
	Adjuster.PitchAdjuster = 1.0f;
	SoundMix->SoundClassEffects.Add(Adjuster);
}

int32 UEchoSoundMix::ApplyAdjustersToMix(float MusicDb, float AmbienceDb, float CrowdDb)
{
	int32 Written = 0;
	// A missing class is only worth a warning when the
	// context actually ducks that bus — a 0 dB duck on a
	// missing class changes nothing, so clearing the mix
	// stays quiet.
	if (MusicSoundClass)
	{
		SetClassAdjuster(MusicSoundClass, DbToLinear(MusicDb));
		++Written;
	}
	else if (MusicDb != 0.0f)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoSoundMix: no music sound class assigned — the music duck (%.1f dB) is skipped. Assign MusicSoundClass on the audio director's SoundMix."),
			MusicDb);
	}
	if (AmbienceSoundClass)
	{
		SetClassAdjuster(AmbienceSoundClass, DbToLinear(AmbienceDb));
		++Written;
	}
	else if (AmbienceDb != 0.0f)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoSoundMix: no ambience sound class assigned — the ambience duck (%.1f dB) is skipped. Assign AmbienceSoundClass on the audio director's SoundMix."),
			AmbienceDb);
	}
	if (CrowdSoundClass)
	{
		SetClassAdjuster(CrowdSoundClass, DbToLinear(CrowdDb));
		++Written;
	}
	else if (CrowdDb != 0.0f)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoSoundMix: no crowd sound class assigned — the crowd duck (%.1f dB) is skipped. Assign CrowdSoundClass on the audio director's SoundMix."),
			CrowdDb);
	}
	return Written;
}

bool UEchoSoundMix::ApplyDuckingContext(FName ContextId)
{
	const FEchoDuckingContext* Context = FEchoAudioData::FindDuckingContext(ContextId);
	if (!Context)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoSoundMix: unknown ducking context '%s' — check audio.py MIX_DUCKING."),
			*ContextId.ToString());
		return false;
	}
	if (!SoundMix)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoSoundMix: no SoundMix asset assigned for ducking context '%s' — assign M_ECHO_Mix on the game mode's audio director (SoundMix -> SoundMix). The audio director falls back to direct volume ducking."),
			*ContextId.ToString());
		return false;
	}
	if (!GetWorld())
	{
		return false;
	}

	// The dB map is written into the mix first, then the mix
	// is (re-)pushed so the edited adjusters take effect. A
	// context change pops the old push before pushing again —
	// the adjusters are the mix's state, the push is what the
	// audio stack hears.
	ApplyAdjustersToMix(Context->MusicDb, Context->AmbienceDb, Context->CrowdDb);
	PopMix();
	CurrentDuckingContext = ContextId;
	if (!PushMix())
	{
		CurrentDuckingContext = NAME_None;
		return false;
	}
	OnDuckingChanged.Broadcast(ContextId, Context->MusicDb, Context->AmbienceDb, Context->CrowdDb);
	return true;
}

void UEchoSoundMix::ClearDucking()
{
	if (CurrentDuckingContext == NAME_None)
	{
		return;
	}
	CurrentDuckingContext = NAME_None;
	// The adjusters go back to 1.0 (no duck) before the pop,
	// so the mix asset is left exactly as the designer made
	// it — a cleared mix ducks nothing for the next push.
	if (SoundMix)
	{
		ApplyAdjustersToMix(0.0f, 0.0f, 0.0f);
	}
	PopMix();
	OnDuckingChanged.Broadcast(NAME_None, 0.0f, 0.0f, 0.0f);
}
