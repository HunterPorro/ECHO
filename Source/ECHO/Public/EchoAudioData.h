// Audio data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_audio_data.py
// The Python directors are the source of truth
// (audio.py MUSIC_CUES — 41 music cues; SFX_EVENTS — 77 SFX
// events; AMBIENCE — 14 timeline-state ambience beds;
// MIX_DUCKING — 5 ducking contexts). This file mirrors all of
// them, so the C++ audio director (code sprint 17) plays the
// same cues, events, beds, and ducking the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on USTRUCT
// aggregate rules.
//
// This file holds DATA only — cue moods and tempos, event buses
// and priorities, bed layers and music keys, ducking dB maps.
// The sound itself is an asset: the audio director holds
// per-id USoundBase slots the designer assigns on the laptop
// (see Docs/cpp-sequences-audio.md). A cue or event with no
// sound assigned logs and broadcasts its request delegate —
// the sequence or piece still plays.

#pragma once

#include "CoreMinimal.h"
#include "EchoAudioData.generated.h"

// One music cue, mirrored from audio.py MUSIC_CUES. The cue is
// the composition instruction (mood, tempo, trigger and end
// beats); the sound asset is assigned per cue id on the audio
// director (MusicCueSounds), on the laptop.
USTRUCT(BlueprintType)
struct FEchoMusicCue
{
	GENERATED_BODY()

	// The cue id, e.g. "funeral", "ripple", "convoy".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName CueId = NAME_None;

	// The mood, e.g. "sparse piano, rain on the roof".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FString Mood;

	// Tempo in beats per minute.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	int32 TempoBpm = 0;

	// The beat that triggers the cue, e.g. "R02".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName TriggerBeat = NAME_None;

	// The beat that ends the cue, or NAME_None when it plays on
	// until something else stops it.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName EndBeat = NAME_None;
};

// One SFX event, mirrored from audio.py SFX_EVENTS. The event
// is the mix instruction (bus, priority, diegetic vs UI); the
// sound asset is assigned per event id on the audio director
// (SfxSounds), on the laptop.
USTRUCT(BlueprintType)
struct FEchoSfxEvent
{
	GENERATED_BODY()

	// The event id, e.g. "glass_break", "ripple_tear".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName EventId = NAME_None;

	// The mix bus: "music" / "sfx" / "vo" / "ambience" / "ui".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName Bus = NAME_None;

	// Priority 1..5 (1 = loudest, never ducked away).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	int32 Priority = 5;

	// "diegetic" (in the world, played at a location) or "ui"
	// (played 2D, no location).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName Source = NAME_None;

	// What it is, e.g. "Noise +40 (combat.NOISE_GLASS)".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FString Note;
};

// One timeline-state ambience bed, mirrored from audio.py
// AMBIENCE. The bed is the room tone (named bed + layers +
// rain amount) and the music cue it leans on; the bed and
// layer sounds are assigned per state id on the audio
// director, on the laptop.
USTRUCT(BlueprintType)
struct FEchoAmbienceBed
{
	GENERATED_BODY()

	// The timeline state, e.g. "S0", "S2", "A2008".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName StateId = NAME_None;

	// The bed name, e.g. "city_evening", "war_ruin".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName Bed = NAME_None;

	// The layer names, e.g. "traffic_distant", "rain_heavy".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	TArray<FName> Layers;

	// Rain amount 0..1 for the state.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	float Rain = 0.0f;

	// The music cue the state leans on (a MUSIC_CUES id).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName MusicKey = NAME_None;
};

// One ducking context, mirrored from audio.py MIX_DUCKING.
// A missing bus key means 0 dB for that bus (no duck).
USTRUCT(BlueprintType)
struct FEchoDuckingContext
{
	GENERATED_BODY()

	// The context id, e.g. "dialogue_choice_open".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	FName ContextId = NAME_None;

	// dB change for the music bus (0 when the context does
	// not duck music).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	float MusicDb = 0.0f;

	// dB change for the ambience bus (0 when the context does
	// not duck ambience).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	float AmbienceDb = 0.0f;

	// dB change for the crowd bus (0 when the context does
	// not duck the crowd).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Audio")
	float CrowdDb = 0.0f;
};

// The generated audio tables: 41 music cues, 77 SFX events,
// 14 ambience beds, 5 ducking contexts.
USTRUCT(BlueprintType)
struct FEchoAudioData
{
	GENERATED_BODY()

	// All 41 music cues, in cue-id order.
	static const TArray<FEchoMusicCue>& GetAllMusicCues();

	// One music cue, or nullptr for an unknown cue id.
	static const FEchoMusicCue* FindMusicCue(FName CueId);

	// All 77 SFX events, in event-id order.
	static const TArray<FEchoSfxEvent>& GetAllSfxEvents();

	// One SFX event, or nullptr for an unknown event id.
	static const FEchoSfxEvent* FindSfxEvent(FName EventId);

	// All 14 ambience beds, in state-id order.
	static const TArray<FEchoAmbienceBed>& GetAllAmbienceBeds();

	// One ambience bed, or nullptr for an unknown state id.
	static const FEchoAmbienceBed* FindAmbienceBed(FName StateId);

	// All 5 ducking contexts, in context-id order.
	static const TArray<FEchoDuckingContext>& GetAllDuckingContexts();

	// One ducking context, or nullptr for an unknown context id.
	static const FEchoDuckingContext* FindDuckingContext(FName ContextId);
};
