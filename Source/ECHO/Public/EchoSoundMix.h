// The SoundMix for ECHO (Unreal 5.8).
//
// ECHO-CODE-20. Code sprint 17 left the SoundMix asset as a
// laptop step, and the audio director applied ducking volumes
// directly to its own music component. This class is the C++
// side of the mix: it holds the mix spec from the Python audio
// data (audio.py MIX_DUCKING — 5 ducking contexts, mirrored by
// Kit/tools/gen_audio_data.py into EchoAudioData as
// FEchoDuckingContext: music / ambience / crowd dB per context)
// and drives the assigned USoundMix through
// PushSoundMixModifier / PopSoundMixModifier.
//
// How it works: the designer creates ONE SoundMix asset
// (M_ECHO_Mix — see Docs/cpp-mix-ripple-rotor.md) and assigns
// it here, plus the three sound-class slots the data ducks
// (music, ambience, crowd). Applying a context writes the
// context's dB map into the mix's SoundClassEffects (one
// adjuster per assigned class, set from the table each time,
// never compounded) and pushes the mix; clearing restores the
// adjusters to 1.0 and pops it. A context change re-pushes
// (pop, then push) so the edited adjusters take effect.
//
// What this class owns:
//   - ApplyDuckingContext / ClearDucking: the mix-driven duck.
//     The audio director calls these when a mix is assigned;
//     the director's direct volume ducking is the fallback
//     when no mix is assigned — the two never stack, so a
//     ducked bus is ducked once, by whichever path owns it.
//   - PushMix / PopMix: the raw push / pop, for Blueprint
//     callers that drive the mix outside a ducking context
//     (a menu that wants the mix up while the game is paused).
//
// What it deliberately does NOT own: the SoundMix asset
// itself (USoundMix slot, null until assigned — the laptop
// creates M_ECHO_Mix; with no mix assigned every method logs
// and returns false, and the director falls back to direct
// ducking), the sound classes' own volumes (the player
// settings' music / SFX / ambience volumes still scale the
// components — the mix ducks on top of them), or any sound
// asset (the mix ducks buses, it does not play anything).

#pragma once

#include "CoreMinimal.h"
#include "EchoAudioData.h"
#include "UObject/NoExportTypes.h"
#include "EchoSoundMix.generated.h"

class USoundClass;
class USoundMix;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnSoundMixDuckingChanged, FName, ContextId, float, MusicDb, float, AmbienceDb, float, CrowdDb);

UCLASS(BlueprintType)
class ECHO_API UEchoSoundMix : public UObject
{
	GENERATED_BODY()

public:
	// Push the assigned mix onto the audio stack. Returns
	// false when no mix is assigned or there is no world (a
	// no-op, never a crash). A mix already pushed is not
	// pushed twice.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio|Mix")
	bool PushMix();

	// Pop the assigned mix off the audio stack. A no-op when
	// the mix is not pushed (or none is assigned).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio|Mix")
	void PopMix();

	// Apply a ducking context (audio.MIX_DUCKING) through the
	// mix: the context's dB map is written into the mix's
	// SoundClassEffects (one adjuster per assigned sound
	// class) and the mix is pushed (re-pushed when a context
	// is already applied, so the edited adjusters take
	// effect). Returns false when the context is unknown, no
	// mix is assigned, or there is no world — the caller
	// (the audio director) falls back to direct volume
	// ducking in that case. A context whose bus has no sound
	// class assigned simply does not duck that bus, and the
	// log says which class is missing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio|Mix")
	bool ApplyDuckingContext(FName ContextId);

	// Clear the ducking context: the adjusters go back to
	// 1.0, the mix is popped, and OnDuckingChanged broadcasts
	// NAME_None with 0 dB. A no-op when nothing is ducked.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio|Mix")
	void ClearDucking();

	// True when a SoundMix asset is assigned.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio|Mix")
	bool HasMix() const { return SoundMix != nullptr; }

	// True while the mix is pushed on the audio stack.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio|Mix")
	bool IsMixPushed() const { return bMixPushed; }

	// The ducking context currently applied through the mix,
	// or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio|Mix")
	FName GetCurrentDuckingContext() const { return CurrentDuckingContext; }

	// Fired when ducking is applied or cleared through the
	// mix: the context id (NAME_None on clear) and the music
	// / ambience / crowd dB. The audio director's
	// OnDuckingChanged still fires too — a Blueprint listener
	// can bind to either; the mix's broadcast carries the
	// crowd dB the director's does not.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio|Mix")
	FOnSoundMixDuckingChanged OnDuckingChanged;

	// The SoundMix asset the ducking contexts drive.
	// Assigned on the game mode's audio director in the
	// editor (audio director -> SoundMix -> SoundMix).
	// Null until assigned — with no mix the audio director
	// ducks its own music component directly instead.
	//
	// What the designer must build (on the game mode's audio
	// director, field SoundMix -> SoundMix):
	//   M_ECHO_Mix — one USoundMix asset. Its
	//   SoundClassEffects are written by this class at
	//   runtime, so the asset needs no per-context setup in
	//   the editor: create the mix, leave its adjusters at
	//   1.0, and assign the three sound classes below.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio|Mix")
	TObjectPtr<USoundMix> SoundMix = nullptr;

	// The sound class for the music bus (audio.MIX_DUCKING's
	// music_db). Assigned in the editor. Null until assigned
	// — a context's music duck is skipped for the bus when
	// its class is missing, and the log says so.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio|Mix")
	TObjectPtr<USoundClass> MusicSoundClass = nullptr;

	// The sound class for the ambience bus (MIX_DUCKING's
	// ambience_db). Same contract as MusicSoundClass.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio|Mix")
	TObjectPtr<USoundClass> AmbienceSoundClass = nullptr;

	// The sound class for the crowd bus (MIX_DUCKING's
	// crowd_db — the gala_speech context ducks the crowd
	// -9 dB and nothing else, so without this class the
	// gala speech ducks nothing at all). Same contract as
	// MusicSoundClass.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio|Mix")
	TObjectPtr<USoundClass> CrowdSoundClass = nullptr;

private:
	// The ducking context currently applied through the mix,
	// or NAME_None.
	FName CurrentDuckingContext = NAME_None;

	// True while the mix is pushed on the audio stack.
	bool bMixPushed = false;

	// dB to a linear volume multiplier (10 ^ (Db / 20)) —
	// the same conversion the audio director uses for its
	// direct ducking, so a context ducks by the same amount
	// whichever path owns it.
	static float DbToLinear(float Db);

	// Write one bus's volume multiplier into the mix's
	// SoundClassEffects for its sound class (finding the
	// existing adjuster for the class, or adding one).
	// A null class is a no-op — the caller logs it.
	void SetClassAdjuster(USoundClass* SoundClass, float VolumeMultiplier);

	// Write the whole dB map into the mix: one adjuster per
	// assigned sound class, each set from the table (never
	// compounded). Returns how many adjusters were written
	// (0 when no sound class is assigned at all).
	int32 ApplyAdjustersToMix(float MusicDb, float AmbienceDb, float CrowdDb);
};
