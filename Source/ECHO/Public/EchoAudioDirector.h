// Audio director for ECHO (Unreal 5.8).
//
// ECHO-CODE-17. The one place that plays music, SFX, ambience,
// and drives the lighting rig for the set-piece hooks. The
// Python directors are the source of truth for the data
// (audio.py MUSIC_CUES — 41 cues; SFX_EVENTS — 77 events;
// AMBIENCE — 14 beds; MIX_DUCKING — 5 contexts), mirrored by
// Kit/tools/gen_audio_data.py into EchoAudioData. The director
// reads those tables and plays the sound the designer assigned
// per id — it never invents a cue, an event, or a bed.
//
// What this class owns:
//   - music: PlayMusicCue / StopMusic. One cue at a time; a new
//     cue stops the old one. The cue's volume is the player
//     settings' music volume times the master volume (menus.py
//     PlayerSettings defaults 70 / 80); with no game mode (a
//     level running the template game mode) the Python defaults
//     are used, so the mix matches the directors either way.
//   - SFX: PlaySfx. Diegetic events play at a location
//     (SpawnSoundAtLocation); UI events play 2D (SpawnSound2D).
//     The volume is the settings' SFX volume times master.
//     PlaySfxLoopAttached (code sprint 18, ECHO-CODE-18) plays
//     a looping event attached to a component — the tool burn /
//     hiss loops, which stop when their visual is destroyed.
//   - ambience: PlayAmbience / StopAmbience. A bed is the room
//     tone for a timeline state: the director starts the bed's
//     music cue (the bed's music_key) and broadcasts
//     OnAmbienceStarted with the bed name and layers, so a
//     MetaSound can layer the room tone on top. The bed and
//     layer sounds themselves are designer-assigned per state
//     (AmbienceSounds) — the table only names them.
//   - ducking: ApplyDucking / ClearDucking. The dB map from
//     MIX_DUCKING is applied to the director's own music and
//     ambience components (set from the base volume each time,
//     never compounded) and broadcast as OnDuckingChanged, so a
//     SoundMix asset can apply the same map to the rest of the
//     mix on the laptop.
//   - (Code sprint 20, ECHO-CODE-20: the SoundMix is no longer
//     a laptop-only step. The director owns a UEchoSoundMix
//     (SoundMix, created in the constructor); when a SoundMix
//     asset is assigned on it, ApplyDucking drives the duck
//     through the mix (PushSoundMixModifier) instead of the
//     direct volume path — the mix reaches buses the
//     director's own component cannot, notably the crowd bus
//     the gala_speech context ducks -9 dB. The direct path
//     stays as the fallback when no mix is assigned, and the
//     two never stack: a ducked bus is ducked once, by
//     whichever path owns it. See EchoSoundMix.h and
//     Docs/cpp-mix-ripple-rotor.md.)
//   - lighting: ApplyLightCue / RestoreLights. A light cue names
//     an actor by tag (the set-piece light events: TrainSparks,
//     HousePorchLamp, PortalCore, ...) and a multiplier; every
//     light component on every actor with that tag is scaled by
//     the multiplier from its own base intensity (remembered on
//     first application, so a second cue multiplies from the
//     base, never from the last cue). RestoreLights puts every
//     touched light back to its base.
//   - set-piece sound: PlaySetPieceSound. A set-piece sound
//     event's detail is free text ("floorboard creak, then
//     nothing") — it is NOT an SFX_EVENTS key (0 of the 13
//     sound events match a key exactly, checked against the
//     Python directors). When the detail does match a key
//     exactly, the event plays through PlaySfx at the player's
//     location; otherwise the director logs once and broadcasts
//     OnSetPieceSoundUnresolved, and the level acts on it —
//     the piece still plays, because the sound is a hook, not
//     a gate.
//
// What it deliberately does NOT own: the sound assets
// themselves (USoundBase slots, null until assigned — the
// laptop assigns them; a cue or event with no sound assigned
// logs and broadcasts its request delegate, and the sequence
// or piece still plays), the SoundMix asset for the rest of
// the mix (ducking is applied to this director's components
// and broadcast for the mix), Chaos destruction geometry
// (the set-piece destruction events stay a broadcast), or
// dialogue lines (a set-piece dialogue event stays a broadcast
// — the HUD subtitle system shows it; no VO is keyed by line).
// (Code sprint 20, ECHO-CODE-20: the SoundMix line above is
// out of date — the mix is now UEchoSoundMix, owned by this
// director (SoundMix below); only the M_ECHO_Mix asset and
// the three sound-class slots are still the laptop step. The
// destruction line is out of date too: the destruction itself
// is UEchoDestruction, and the paper-tear ripple on its
// fallback path is UEchoPaperTearRipple — see
// Docs/cpp-destruction-vehicles.md and
// Docs/cpp-mix-ripple-rotor.md.)
// (Code sprint 18, ECHO-CODE-18: the destruction itself is now
// UEchoDestruction, owned by the set-piece director — this
// director still does not own it; see
// Docs/cpp-destruction-vehicles.md.)
// (Code sprint 23, ECHO-CODE-23: the dialogue-director VO hook
// IS now keyed by line — PlayVoLine takes a "<beat>.<index>"
// line id from the dialogue director. The sentence above still
// holds for set-piece dialogue events: those stay a broadcast,
// and the HUD subtitle system shows them; no VO is keyed by a
// set-piece line.)

#pragma once

#include "CoreMinimal.h"
#include "EchoAudioData.h"
#include "EchoAudioDirector.generated.h"

class UAudioComponent;
class UEchoSoundMix;
class USceneComponent;
class USoundBase;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnMusicCueRequested, FName, CueId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSfxRequested, FName, EventId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnAmbienceStarted, FName, StateId, FName, Bed, FName, MusicKey);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnDuckingChanged, FName, ContextId, float, MusicDb, float, AmbienceDb);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnLightCueApplied, FName, LightName, float, Multiplier);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnVoLineRequested, FName, LineId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnSetPieceSoundUnresolved, FString, Detail);

UCLASS(BlueprintType)
class ECHO_API UEchoAudioDirector : public UObject
{
	GENERATED_BODY()

public:
	UEchoAudioDirector();

	// Play a music cue by id (audio.MUSIC_CUES). Returns false
	// when the id is unknown. A cue already playing is stopped
	// first. When no sound is assigned for the cue, the cue is
	// still "playing" (CurrentMusicCue is set) and
	// OnMusicCueRequested broadcasts, so a MetaSound / Sound Cue
	// can be wired in Blueprint — the sequence still plays,
	// because the sound is a wiring step, not a playback gate.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool PlayMusicCue(FName CueId);

	// Stop the music cue currently playing. A no-op when none
	// is playing (or when the cue was request-only, with no
	// sound assigned).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	void StopMusic();

	// The music cue currently playing, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	FName GetCurrentMusicCue() const { return CurrentMusicCue; }

	// Play one SFX event by id (audio.SFX_EVENTS) at a location.
	// Diegetic events play at the location; UI events play 2D
	// (the location is ignored). Returns false when the id is
	// unknown. When no sound is assigned for the event, the
	// request broadcasts OnSfxRequested and the call still
	// returns true — the event fired, the asset is the missing
	// piece, not the call.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool PlaySfx(FName EventId, FVector Location);

	// Play one SFX event by id, 2D (no location). Same contract
	// as PlaySfx; the event's source field decides which of the
	// two a caller should use, and this is the one for UI
	// events and for callers with no location to give.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool PlaySfx2D(FName EventId);

	// Play one SFX event by id as a loop attached to a
	// component (code sprint 18, ECHO-CODE-18): the tool burn /
	// hiss loops. Returns the audio component playing the loop,
	// or nullptr when the id is unknown, no sound is assigned,
	// or there is no world. The loop stops when the component
	// it is attached to is destroyed
	// (bStopWhenAttachedToDestroyed) — the caller also stops it
	// explicitly when the visual expires, the same way the tool
	// effects stop their loops in Tick. The volume is the
	// settings' SFX volume times master, like PlaySfx. The
	// sound must be a looping asset (a USoundWave with looping
	// enabled, or a Sound Cue set to loop) — a one-shot asset
	// here would play once and go quiet. An event with no
	// sound assigned logs, broadcasts OnSfxRequested, and
	// returns nullptr — the event fired, the asset is the
	// missing piece, not the call.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	UAudioComponent* PlaySfxLoopAttached(FName EventId, USceneComponent* AttachTo);

	// True when a sound is assigned for an SFX event id in
	// SfxSounds (code sprint 18). Callers that have their own
	// fallback sound (the tool effects' slots) check this first,
	// so a director that exists but has no sound for the event
	// does not swallow the caller's fallback.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	bool HasSfxSound(FName EventId) const;

	// Play one VO line by id (code sprint 23, ECHO-CODE-23):
	// "<beat>.<index>" (audio.py vo_lines — the dialogue
	// director passes the picked choice's line id). One line
	// at a time; a new line stops the old one. The sound is
	// designer-assigned per line id (VoLineSounds); with no
	// sound assigned the line is still "playing"
	// (CurrentVoLine is set) and OnVoLineRequested
	// broadcasts, so a MetaSound / Sound Cue can be wired in
	// Blueprint — the dialogue still completes, because the
	// recording is the missing piece, not the call. Returns
	// false only for a NAME_None id or with no world to play
	// in. There is no generated VO table to validate against
	// here — the line ids live in the dialogue table
	// (EchoDialogueData), and only the dialogue director
	// calls this, with ids it built from that table.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool PlayVoLine(FName LineId);

	// Stop the VO line currently playing. A no-op when none
	// is playing (or when the line was request-only, with no
	// sound assigned).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	void StopVoLine();

	// The VO line currently playing (or requested), or
	// NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	FName GetCurrentVoLine() const { return CurrentVoLine; }

	// True while a VO sound is actually playing (a sound
	// assigned and still sounding — not request-only). The
	// dialogue director reads this to know when the line
	// duck (dialogue_line_playing) may clear.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	bool IsVoLinePlaying() const;

	// Start the ambience bed for a timeline state (audio.
	// AMBIENCE). Returns false when the state is unknown. The
	// bed's music cue starts through PlayMusicCue, and
	// OnAmbienceStarted broadcasts the bed name and layers, so
	// a MetaSound can layer the room tone. The bed and layer
	// sounds are designer-assigned per state id
	// (AmbienceSounds); a state with no sound assigned still
	// starts its music cue and still broadcasts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool PlayAmbience(FName StateId);

	// Stop the ambience bed currently playing (its music cue
	// stops with it). A no-op when none is playing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	void StopAmbience();

	// The ambience state currently playing, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	FName GetCurrentAmbience() const { return CurrentAmbience; }

	// Apply a ducking context (audio.MIX_DUCKING). Returns false
	// when the context is unknown. When a SoundMix asset is
	// assigned on the director's SoundMix (code sprint 20,
	// ECHO-CODE-20), the duck is driven through the mix
	// (PushSoundMixModifier) instead of the direct volume
	// path below — the mix reaches buses this director's own
	// music component cannot, notably the crowd bus the
	// gala_speech context ducks -9 dB. The direct path stays
	// as the fallback when no mix is assigned, and the two
	// never stack: a ducked bus is ducked once, by whichever
	// path owns it. Either way the dB map is set from the
	// table each time, never compounded, and OnDuckingChanged
	// broadcasts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool ApplyDucking(FName ContextId);

	// Clear the ducking context: the music component goes back
	// to its base volume (direct path) or the mix is popped
	// (mix path), and OnDuckingChanged broadcasts NAME_None
	// with 0 dB. A no-op when nothing is ducked.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	void ClearDucking();

	// The ducking context currently applied, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	FName GetCurrentDuckingContext() const { return CurrentDuckingContext; }

	// Apply a light cue: every light component on every actor
	// with the tag LightName is scaled by Multiplier from its
	// own base intensity (remembered on first application).
	// Returns the number of light components scaled (0 when no
	// actor carries the tag — the cue logs and the piece still
	// plays). Broadcasts OnLightCueApplied.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	int32 ApplyLightCue(FName LightName, float Multiplier);

	// Restore every light this director has touched to its base
	// intensity. Level code calls this when a piece ends (or
	// when the lighting rig should reset); the director never
	// restores on its own, because a light cue is scene state
	// ("porch lamp on" stays on until the level says otherwise).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	void RestoreLights();

	// Play a set-piece sound event by its detail string. When
	// the detail exactly matches an SFX_EVENTS key, the event
	// plays through PlaySfx at the player's location and the
	// call returns true. Otherwise (the normal case — 0 of the
	// 13 sound events in the Python directors match a key) the
	// director logs once and broadcasts OnSetPieceSoundUnresolved
	// with the detail, and returns false — the level acts on
	// it, and the piece still plays.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Audio")
	bool PlaySetPieceSound(const FString& Detail);

	// Fired when a music cue is requested but no sound is
	// assigned for it. A MetaSound / Sound Cue listens here.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnMusicCueRequested OnMusicCueRequested;

	// Fired when an SFX event is requested but no sound is
	// assigned for it. A MetaSound / Sound Cue listens here.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnSfxRequested OnSfxRequested;

	// Fired when a VO line is requested but no sound is
	// assigned for it (code sprint 23, ECHO-CODE-23). A
	// MetaSound / Sound Cue listens here. No VO has been
	// recorded yet — 263 beats / 527 lines scripted (258
	// dialogue beats / 520 choice lines + 5 bark beats / 7
	// lines in VO_DEEP) — so this is the normal case today,
	// not an error.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnVoLineRequested OnVoLineRequested;

	// Fired when an ambience bed starts: the state, the bed
	// name, and the music cue it leans on.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnAmbienceStarted OnAmbienceStarted;

	// Fired when ducking is applied or cleared: the context id
	// (NAME_None on clear) and the music / ambience dB.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnDuckingChanged OnDuckingChanged;

	// Fired when a light cue is applied: the light tag and the
	// multiplier. (0 lights scaled still broadcasts — the cue
	// fired, the rig is the missing piece.)
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnLightCueApplied OnLightCueApplied;

	// Fired when a set-piece sound event's detail matches no
	// SFX_EVENTS key. The level acts on the detail string.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Audio")
	FOnSetPieceSoundUnresolved OnSetPieceSoundUnresolved;

	// The sound for each music cue, by cue id (audio.MUSIC_CUES).
	// Assigned on the game mode's audio director in the editor
	// (a Blueprint child of the game mode, or the director's
	// defaults). Null until assigned — a cue with no sound
	// broadcasts OnMusicCueRequested instead of playing.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio")
	TMap<FName, TObjectPtr<USoundBase>> MusicCueSounds;

	// The sound for each SFX event, by event id (audio.SFX_EVENTS).
	// Same contract as MusicCueSounds: null until assigned, and
	// an event with no sound broadcasts OnSfxRequested.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio")
	TMap<FName, TObjectPtr<USoundBase>> SfxSounds;

	// The bed / layer sounds for each ambience state, by state
	// id (audio.AMBIENCE). The bed sound is the room tone; the
	// layers are the named layers of the bed. Null until
	// assigned — a state with no sound still starts its music
	// cue and still broadcasts OnAmbienceStarted.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio")
	TMap<FName, TObjectPtr<USoundBase>> AmbienceSounds;

	// The sound for each VO line, by line id
	// ("<beat>.<index>", audio.py vo_lines — code sprint 23,
	// ECHO-CODE-23). Assigned on the game mode's audio
	// director in the editor. Null until assigned — a line
	// with no sound broadcasts OnVoLineRequested instead of
	// playing. All 520 lines are unassigned today (no VO has
	// been recorded); the map is empty by default.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Audio")
	TMap<FName, TObjectPtr<USoundBase>> VoLineSounds;

	// The SoundMix (code sprint 20, ECHO-CODE-20), created in
	// the constructor. It holds the mix spec from MIX_DUCKING
	// and drives the assigned USoundMix asset through
	// PushSoundMixModifier / PopSoundMixModifier. The asset
	// itself (M_ECHO_Mix) and the three sound-class slots are
	// assigned on this object in the editor (audio director
	// -> SoundMix -> SoundMix / MusicSoundClass /
	// AmbienceSoundClass / CrowdSoundClass). With no mix
	// assigned, ducking falls back to the direct volume path
	// on this director's own music component.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	TObjectPtr<UEchoSoundMix> SoundMix = nullptr;

	// The SoundMix, for Blueprint callers that want to drive
	// the mix directly (or assign its asset and classes).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Audio")
	UEchoSoundMix* GetSoundMix() const { return SoundMix; }

private:
	// The music cue currently playing (or requested), or
	// NAME_None. Set even when no sound is assigned — the cue
	// is the instruction, the sound is the wiring.
	FName CurrentMusicCue = NAME_None;

	// The ambience state currently playing, or NAME_None.
	FName CurrentAmbience = NAME_None;

	// The ducking context currently applied, or NAME_None.
	FName CurrentDuckingContext = NAME_None;

	// The ducking dB currently applied to the music component
	// (0 when nothing is ducked, or when the mix owns the
	// duck — the mix path leaves the component at its base
	// volume so the two paths never stack). Kept so
	// ClearDucking and a new context both set from the base
	// volume, never from the last duck.
	float CurrentMusicDuckDb = 0.0f;

	// True while the current ducking context is driven through
	// the SoundMix (code sprint 20) rather than the direct
	// volume path. ClearDucking pops the mix when this is set.
	bool bDuckingViaMix = false;

	// The music component playing the current cue, or nullptr
	// (request-only cue, or nothing playing).
	TObjectPtr<UAudioComponent> MusicAudio = nullptr;

	// The VO component playing the current line, or nullptr
	// (request-only line, or nothing playing — code sprint 23).
	TObjectPtr<UAudioComponent> VoAudio = nullptr;

	// The VO line currently playing (or requested), or
	// NAME_None. Set even when no sound is assigned — the
	// line id is the instruction, the sound is the wiring.
	FName CurrentVoLine = NAME_None;

	// Base intensities of the lights this director has touched,
	// by component. A second cue for the same light multiplies
	// from the base, never from the last cue; RestoreLights
	// puts every one back.
	TMap<TObjectPtr<class ULightComponent>, float> BaseLightIntensities;

	// dB to a linear volume multiplier (10 ^ (Db / 20)).
	static float DbToLinear(float Db);

	// The music volume factor from the player settings (music
	// volume times master volume, 0..1). The game mode's
	// PlayerSettings when one is available; the Python
	// defaults (music 70, master 80) when it is not — so the
	// mix matches the directors either way.
	float GetMusicVolumeFactor() const;

	// The SFX volume factor (sfx volume times master volume,
	// 0..1). Same fallback as GetMusicVolumeFactor.
	float GetSfxVolumeFactor() const;

	// The VO volume factor (vo volume times master volume,
	// 0..1 — code sprint 23, ECHO-CODE-23). Same fallback as
	// GetMusicVolumeFactor (vo 90, master 80 — menus.py
	// PlayerSettings defaults).
	float GetVoVolumeFactor() const;

	// The ambience volume factor (ambience volume times master
	// volume, 0..1). Same fallback as GetMusicVolumeFactor.
	float GetAmbienceVolumeFactor() const;

	// (Re)apply the music component's volume from the base
	// music volume and the current ducking dB. Called after a
	// cue starts, after ducking is applied, and after it is
	// cleared — always from the base, never compounded.
	void UpdateMusicVolume();
};
