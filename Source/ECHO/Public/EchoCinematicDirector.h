// Cinematic director for ECHO (Unreal 5.8).
//
// ECHO-CODE-10. Plays one cinematic sequence at runtime, from the
// generated data table (Kit/tools/gen_cinematic_data.py — the same
// 29 sequences with 121 shots the Python directors hold). A
// sequence is a list of shots (camera start/end, look-target
// start/end, focal length, f-stop, move type, focus actor,
// lighting cue) at 24 fps; the director drives a spawned
// CineCameraActor along the shots, takes the view target, disables
// player movement/look input while it plays, and hands both back
// when it finishes or is skipped.
//
// What this class owns:
//   - playback: PlaySequence / StopSequence / SkipSequence, the
//     per-shot advance in Tick, and the camera interpolation
//     (linear for static shots, smoothstep easing for dolly /
//     crane / arc; handheld adds a small sine wobble — a design
//     value, 3 cm at ~7 Hz, flagged in Docs/cpp-cinematics.md).
//   - the view target + input: the player's previous view target
//     is saved at play time and restored on finish / skip / stop,
//     and movement + look input are ignored while a sequence
//     plays. A skip returns control to the player cleanly — the
//     same restore path as a natural finish.
//   - the subtitle hook: OnCinematicSubtitle broadcasts the
//     narration subtitle beat (accessibility.NARRATION) and the
//     focus actor for the current shot; the HUD looks the caption
//     up (FEchoNarrationData, code sprint 48). The director
//     never prints captions itself — but it does enqueue the
//     beat's narration caption through the TTS engine
//     (EnqueueNarrationForSubtitle), so the caption is spoken
//     in the Python queue's order.
//   - the fail-safe: a focus actor that is not in the level (no
//     actor with that tag) logs a warning and the shot plays on
//     its camera move alone — the sequence never stalls on a
//     missing actor.
//   - the 4 referenced sequences (code sprint 17,
//     ECHO-CODE-17): LS_Prologue_Unveiling, LS_Trial1_Shift,
//     LS_Trial1_Flythrough, LS_Ripple_Demo — LevelSequence
//     assets built by other modules, played through a
//     ULevelSequencePlayer (PlayReferencedSequence). The player
//     drives the playback; the director still takes and
//     restores the view target and player input, and still
//     broadcasts start / finish / skip. The asset's own tracks
//     carry its dialogue and music (there is no CINE_META
//     music cue or subtitle beat for a referenced sequence),
//     so the director fires no per-shot subtitle — unless the
//     designer assigns one in ReferencedSubtitleBeats, in
//     which case it broadcasts once at the start.
//   - the MRQ preset (code sprint 16, ECHO-CODE-16): when a
//     sequence starts, the director applies its preset spec from
//     the generated table (Kit/tools/gen_mrq_data.py — the same
//     29 specs cinematics.py MRQ_PRESET_SPECS holds) and
//     broadcasts OnMRQPresetApplied. The preset is the render
//     instruction, not the asset: an MRQ preset is an editor
//     asset (UMoviePipelineMasterConfig), so the C++ holds the
//     spec and hands it to the render pipeline — creating the
//     asset (copy MRQ_Gala_1080p_Draft, point it at
//     /Game/ECHO/Cinematics/<SequenceId>) is a laptop step.
//     The 4 referenced sequences have no preset and no apply.
//
// What it deliberately does NOT own: the music assets (the
// spec's MusicCue is played through the game mode's audio
// director — UEchoAudioDirector, code sprint 17 — and the
// laptop assigns the sound per cue id), or the HUD (all of it
// is delegates).

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoCinematicData.h"
#include "EchoMRQData.h"
#include "EchoCinematicDirector.generated.h"

class ACineCameraActor;
class ALevelSequenceActor;
class APlayerController;
class UEchoAudioDirector;
class UEchoTTSEngine;
class ULevelSequence;
class ULevelSequencePlayer;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnCinematicStarted, FName, SequenceId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnCinematicFinished, FName, SequenceId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnCinematicSkipped, FName, SequenceId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCinematicShotChanged, FName, SequenceId, FName, ShotLabel);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCinematicSubtitle, FName, SubtitleBeat, FName, FocusActor);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnMRQPresetApplied, FName, SequenceId, FName, PresetName);

UENUM(BlueprintType)
enum class EEchoCinematicState : uint8
{
	Idle,
	Playing,
	Finished
};

UCLASS()
class ECHO_API AEchoCinematicDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoCinematicDirector();

	virtual void Tick(float DeltaTime) override;

	// Play a sequence by id. Returns false when the id is unknown.
	// One of the 4 referenced sequences (cinematics.py EXISTING)
	// routes to PlayReferencedSequence and plays as a
	// LevelSequence asset through a ULevelSequencePlayer. A
	// sequence already playing is stopped first (camera + input
	// restored) and then the new one starts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool PlaySequence(FName SequenceId);

	// Play one of the 4 referenced sequences (cinematics.py
	// EXISTING) through a ULevelSequencePlayer (code sprint 17,
	// ECHO-CODE-17). The LevelSequence asset is assigned per id
	// in ReferencedSequenceAssets; with no asset assigned the
	// call logs and returns false — there is no data-only
	// fallback for a referenced sequence, because the asset IS
	// the sequence (its tracks carry the camera, dialogue, and
	// music). The player drives the playback; the director still
	// takes and restores the view target and player input, and
	// still broadcasts start / finish / skip. A referenced
	// sequence already playing is stopped first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool PlayReferencedSequence(FName SequenceId);

	// True while a referenced sequence is playing.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	bool IsPlayingReferencedSequence() const { return bPlayingReferenced; }

	// The referenced sequence currently playing, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	FName GetCurrentReferencedSequenceId() const { return bPlayingReferenced ? CurrentReferencedId : NAME_None; }

	// Stop the current sequence without finishing it: camera and
	// input are restored, no delegate fires. Used internally when
	// a new sequence starts; level code that wants a finish event
	// should let the sequence play out or call SkipSequence.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	void StopSequence();

	// Skip the current sequence: camera and input are restored and
	// OnCinematicSkipped fires. A no-op when nothing is playing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	void SkipSequence();

	// True while a sequence is playing.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	bool IsPlaying() const;

	// The sequence currently playing, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	FName GetCurrentSequenceId() const;

	// The shot currently on screen, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	FName GetCurrentShotLabel() const;

	// Seconds into the current sequence.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	float GetElapsedSeconds() const;

	// Apply a sequence's MRQ preset (code sprint 16,
	// ECHO-CODE-16): look the preset spec up in the generated
	// table (EchoMRQData — cinematics.py MRQ_PRESET_SPECS),
	// remember it as the active preset, and broadcast
	// OnMRQPresetApplied with the preset asset name. Returns
	// false for an unknown sequence (or one of the 4 referenced
	// sequences, which have no preset). The preset is the
	// render instruction, not the asset: an MRQ preset is an
	// editor asset (UMoviePipelineMasterConfig), so this does
	// not create it — the laptop creates it (copy
	// MRQ_Gala_1080p_Draft, point it at
	// /Game/ECHO/Cinematics/<SequenceId>). PlaySequence calls
	// this for every sequence it starts.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Cinematic")
	bool ApplyMRQPreset(FName SequenceId);

	// The MRQ preset applied to the sequence currently playing
	// (a copy of the generated spec), or a default preset when
	// idle. The HUD / render pipeline reads the preset name
	// from here.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Cinematic")
	FEchoMRQPreset GetActiveMRQPreset() const { return ActiveMRQPreset; }

	// Fired when a sequence starts playing.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Cinematic")
	FOnCinematicStarted OnCinematicStarted;

	// Fired when a sequence's MRQ preset is applied (at play
	// time, before the first shot). The render pipeline listens
	// for the preset asset name here; the preset asset itself
	// is a laptop step (see ApplyMRQPreset).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Cinematic")
	FOnMRQPresetApplied OnMRQPresetApplied;

	// Fired when a sequence plays to its last frame.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Cinematic")
	FOnCinematicFinished OnCinematicFinished;

	// Fired when a sequence is skipped.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Cinematic")
	FOnCinematicSkipped OnCinematicSkipped;

	// Fired when the shot changes (including the first shot).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Cinematic")
	FOnCinematicShotChanged OnCinematicShotChanged;

	// Fired when the shot changes: the narration subtitle beat for
	// this sequence and the focus actor of the new shot. The HUD
	// looks the caption up in accessibility.NARRATION.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Cinematic")
	FOnCinematicSubtitle OnCinematicSubtitle;

	// The camera this director drives. Spawned on PlaySequence,
	// destroyed on finish / skip / stop. Null when idle.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Cinematic")
	TObjectPtr<ACineCameraActor> CinematicCamera = nullptr;

	// The LevelSequence asset for each referenced sequence, by
	// id (cinematics.py EXISTING: LS_Prologue_Unveiling,
	// LS_Trial1_Shift, LS_Trial1_Flythrough, LS_Ripple_Demo).
	// Assigned on the director in the editor. Null until
	// assigned — a referenced sequence with no asset assigned
	// cannot play (PlayReferencedSequence logs and returns
	// false). The asset lives at
	// /Game/ECHO/Cinematics/<SequenceId> and is built by the
	// module cinematics.py EXISTING names (sequence.py,
	// trial1_sequence.py, ripple.py).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Cinematic")
	TMap<FName, TObjectPtr<ULevelSequence>> ReferencedSequenceAssets;

	// An optional narration subtitle beat per referenced
	// sequence (accessibility.NARRATION), by id. The Python
	// directors carry no subtitle beat for a referenced
	// sequence — its LevelSequence asset's own tracks carry
	// the dialogue — so this map is empty by default and the
	// director fires no per-shot subtitle for one. When a
	// designer assigns a beat here, PlayReferencedSequence
	// broadcasts OnCinematicSubtitle once, at the start, with
	// the beat and NAME_None for the focus actor.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Cinematic")
	TMap<FName, FName> ReferencedSubtitleBeats;

protected:
	virtual void BeginPlay() override;

private:
	// Current playback state.
	EEchoCinematicState CinematicState = EEchoCinematicState::Idle;

	// The sequence playing now (a copy of the generated spec).
	FEchoCinematicSpec CurrentSpec;

	// The MRQ preset applied to the sequence playing now (a
	// copy of the generated spec). Default when idle.
	FEchoMRQPreset ActiveMRQPreset;

	// Seconds since the sequence started.
	float ElapsedSeconds = 0.0f;

	// Index of the shot on screen, or INDEX_NONE when idle.
	int32 CurrentShotIndex = INDEX_NONE;

	// The player controller whose input and view target this
	// director borrowed, and the view target to restore.
	TObjectPtr<APlayerController> PlayingController = nullptr;
	TObjectPtr<AActor> SavedViewTarget = nullptr;

	// Referenced-sequence playback (code sprint 17,
	// ECHO-CODE-17): the ULevelSequencePlayer driving the
	// sequence, its LevelSequenceActor, the id playing, and
	// the flag that says the player (not the shot clock) is
	// driving. All null / NAME_None / false when idle or when
	// a shot-interpolated sequence is playing.
	TObjectPtr<ULevelSequencePlayer> ReferencedPlayer = nullptr;
	TObjectPtr<ALevelSequenceActor> ReferencedSequenceActor = nullptr;
	FName CurrentReferencedId = NAME_None;
	bool bPlayingReferenced = false;

	// Handheld wobble: 3 cm at ~7 Hz (design values — the Python
	// directors carry no handheld amplitude; a real camera move
	// needs some, and this is small enough to read as a held
	// camera, not an earthquake).
	static constexpr float HandheldAmplitudeCm = 3.0f;
	static constexpr float HandheldFrequencyHz = 7.0f;

	// Resolve the focus actor for a shot by tag. Returns nullptr
	// (and logs a warning) when no actor with that tag is in the
	// level — the shot plays on its camera move alone.
	AActor* ResolveFocusActor(FName FocusActor) const;

	// Move the camera for the current shot at the current elapsed
	// time (interpolation + look-at + handheld wobble).
	void UpdateCamera();

	// Restore the saved view target and player input, destroy the
	// camera actor, and clear the playback state.
	void RestoreGameplay();

	// Finish the sequence naturally (last frame reached): restore
	// gameplay and broadcast OnCinematicFinished.
	void FinishSequence();

	// The referenced sequence finished (the player's OnFinished
	// fired): restore gameplay and broadcast
	// OnCinematicFinished with the referenced id.
	UFUNCTION()
	void HandleReferencedSequenceFinished();

	// The game mode's audio director (UEchoAudioDirector,
	// ECHO-CODE-17), or nullptr when the level runs the template
	// game mode (no audio director) — the music cue then simply
	// does not play, and the sequence still plays.
	UEchoAudioDirector* FindAudioDirector() const;

	// The game mode's TTS engine (UEchoTTSEngine, ECHO-CODE-47),
	// or nullptr when the level runs the template game mode
	// (no TTS engine) — the narration then simply is not
	// queued, and the subtitle still broadcasts.
	UEchoTTSEngine* FindTTSEngine() const;

	// Enqueue a subtitle beat's narration caption through the
	// TTS engine (ECHO-CODE-48): the caption is the Python
	// queue's narration line for the beat, spoken before the
	// beat's subtitles. Null-guarded (no engine) and
	// NAME_None-guarded, and a beat with no caption is a
	// no-op — most subtitle beats are dialogue beats, and
	// their lines reach TTS through the dialogue director.
	void EnqueueNarrationForSubtitle(FName SubtitleBeat) const;

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode) and
	// NAME_None-guarded (a referenced sequence has no beat in
	// the data — see HandleReferencedSequenceFinished) — a
	// failed autosave never fails the beat.
	void ReportBeatCompleted(FName BeatId) const;
};
