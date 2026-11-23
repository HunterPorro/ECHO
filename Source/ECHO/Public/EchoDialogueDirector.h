// Dialogue director for ECHO (Unreal 5.8).
//
// ECHO-CODE-23. The first C++ dialogue director — the biggest
// remaining C++ gap before this sprint: the choice list still
// lived in the Python directors (dialogue.py DIALOGUE) and the
// C++ side only answered "is this option offered at this save's
// trust?" (sprint 21). This director opens a real choice session
// in C++, from the generated data table (Kit/tools/
// gen_dialogue_data.py — the same 258 beats and 520 choices the
// Python directors hold), waits for a real pick, records it on
// the save, and reports the completed beat to the game mode.
//
// What this class owns:
//   - the session: OpenSession / ChooseChoice / ChooseChoiceByTag
//     / ChooseChoiceById / CancelSession, the offered list
//     (available_choices — the trust-gated option is hidden
//     until the save's FAR trust earns it, through the
//     sprint-21 IsTrustGatedChoiceAvailable surface), and the
//     timed deadline (TIMED_SECONDS, scaled by difficulty —
//     accessibility.py effective_timed_seconds: Story 1.5x,
//     Hard 0.75x, never below 5 s; wall-clock, so a paused
//     editor does not eat the timer).
//   - the pick: the response line is broadcast as a subtitle,
//     the picked choice's VO line id ("<beat>.<index>",
//     audio.py vo_lines) goes to the game mode's audio director
//     (PlayVoLine — the id is the hook, no VO is recorded yet),
//     the ducking context switches from dialogue_choice_open
//     (while choosing) to dialogue_line_playing (while the line
//     plays), and the pick is recorded on the save
//     (RecordDialoguePick: the choice id in Choices, the pick
//     in DialogueLog with its timed-out flag, the effect flag
//     in Flags — dialogue.py record_choice, exactly).
//   - the input: while a session is open, movement and look
//     input are ignored — the same pattern as the cinematic
//     director (SetIgnoreMoveInput / SetIgnoreLookInput on the
//     player controller, restored on pick / cancel / EndPlay).
//     Choice selection itself comes through the HUD delegates:
//     the WBP_DialogueChoice widget reads the offered choices
//     off the HUD (GetAvailableChoices) and calls ChooseChoice
//     (or ChooseChoiceByTag / ById) on this director. The
//     number-key handling (1 / 2 / 3) lives in the widget, not
//     here — the widget owns the look, this class owns the data
//     and the session.
//   - the beat report: a picked beat (including a timed-out
//     auto-pick — the Python directors record timed_out=True
//     and complete the beat) reports to the game mode's
//     OnBeatCompleted, which marks the save and fires the
//     autosave check (sprint 21/22). A cancelled session
//     reports nothing: no pick, no beat.
//
// What it deliberately does NOT own:
//   - the widget layout itself (WBP_DialogueChoice) — a
//     designer / laptop step, like WBP_HUD. The HUD exposes
//     the session (beat, speaker, offered choices, seconds
//     left) and forwards this director's events; the widget
//     binds to those.
//   - the VO audio files — 258 beats / 520 lines scripted,
//     none recorded. PlayVoLine broadcasts the line id when
//     no sound is assigned, so a MetaSound / Sound Cue can be
//     wired in Blueprint.
//   - the other directors: quest / anchor / historic / trials
//     beats still complete through the Python directors. This
//     director plays ONE dialogue beat when level code asks
//     for it (game mode PlayDialogue); it does not drive a
//     chapter's beat order.
//
// One deliberate difference from the Python directors: in the
// Python console path the player can still move while a choice
// session is open (the beat pauses, the player does not). Here
// the session is modal — movement is ignored while it is open
// — because the C++ session is driven by a widget, and a player
// walking away mid-choice would leave the prompt behind. The
// timed rule, the trust gate, the choice ids, the effects, and
// the recording are all unchanged.

#pragma once

#include "CoreMinimal.h"
#include "EchoCombatTypes.h"
#include "EchoDialogueData.h"
#include "GameFramework/Actor.h"
#include "EchoDialogueDirector.generated.h"

class APlayerController;
class AEchoGameMode;
class UEchoAudioDirector;
class UEchoSaveGame;
class UEchoTTSEngine;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnDialogueOpened, FName, BeatId, FString, Speaker);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnDialogueChoicePicked, FName, BeatId, FName, ChoiceId, FName, ChoiceTag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnDialogueClosed, FName, BeatId, FName, ChoiceId, bool, bTimedOut);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnDialogueCancelled, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnDialogueResponse, FName, BeatId, FString, Speaker, FString, ResponseText);

UENUM(BlueprintType)
enum class EEchoDialogueState : uint8
{
	Idle,
	Open
};

UCLASS()
class ECHO_API AEchoDialogueDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoDialogueDirector();

	virtual void Tick(float DeltaTime) override;

	// Open a dialogue session for a beat (dialogue.py
	// open_session). Returns false when the beat has no
	// dialogue in the generated table, when there is no
	// player controller to take input from, or when the
	// offered list comes out empty (cannot happen for a
	// real beat — the gated option is never first — but the
	// check is here so a bad table fails loudly instead of
	// opening a session with nothing to pick). A session
	// already open is cancelled first (no beat reported),
	// like a cinematic already playing is stopped first.
	// The offered list is available_choices: the save's
	// FAR trust (0 with no save loaded) decides which
	// trust-gated options appear, through
	// IsTrustGatedChoiceAvailable — the sprint-21 surface.
	// Timed beats get a wall-clock deadline (TIMED_SECONDS,
	// scaled by the session difficulty); untimed beats wait
	// as long as the player needs.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Dialogue")
	bool OpenSession(FName BeatId);

	// Pick by 1-based number, as printed ("1. ...",
	// "2. ...") — dialogue.py ChoiceSession.pick also
	// accepts a 0-based index, so this does too (0..N-1).
	// False when no session is open or the number is out
	// of range. The pick records on the save, reports the
	// beat, and closes the session.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Dialogue")
	bool ChooseChoice(int32 ChoiceNumber);

	// Pick by option tag ("ambush") or by choice id
	// ("P02.2"). False when no session is open or no
	// OFFERED choice matches — a trust-gated option the
	// player has not earned is not in the offered list, so
	// it cannot be picked by tag either.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Dialogue")
	bool ChooseChoiceByTag(FName ChoiceTag);

	UFUNCTION(BlueprintCallable, Category = "ECHO|Dialogue")
	bool ChooseChoiceById(FName ChoiceId);

	// Cancel the open session without a pick: input is
	// restored, no pick is recorded, no beat is reported.
	// Level code calls this when the scene moves on without
	// the player answering (or the director's EndPlay does
	// it silently). A no-op when nothing is open.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Dialogue")
	void CancelSession();

	// True while a choice session is open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	bool IsSessionOpen() const { return DialogueState == EEchoDialogueState::Open; }

	// The beat the open session is for, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	FName GetCurrentBeatId() const { return DialogueState == EEchoDialogueState::Open ? CurrentSpec.BeatId : NAME_None; }

	// The speaker of the open session, or empty when idle.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	FString GetCurrentSpeaker() const { return DialogueState == EEchoDialogueState::Open ? CurrentSpec.Speaker : FString(); }

	// The choices the player may pick right now — the
	// trust-filtered list (available_choices), in print
	// order. Empty when no session is open. The widget
	// reads the option texts off this.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	TArray<FEchoDialogueChoice> GetAvailableChoices() const { return OfferedChoices; }

	// Seconds left on a timed session, or -1 when the open
	// session is untimed (or no session is open). The
	// widget shows the countdown from this.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	float GetSecondsLeft() const;

	// The timed seconds for a beat at a difficulty
	// (accessibility.py effective_timed_seconds): the
	// table's TIMED_SECONDS scaled by the difficulty
	// (Story 1.5x, Normal 1x, Hard 0.75x), never below 5 s;
	// 0 when the beat is untimed. Static so the widget can
	// show the deadline before opening the session.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Dialogue")
	static float GetEffectiveTimedSeconds(FName BeatId, EEchoDifficultyMode Difficulty);

	// Fired when a session opens: the beat and its speaker.
	// The widget reads the choices off GetAvailableChoices.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Dialogue")
	FOnDialogueOpened OnDialogueOpened;

	// Fired when the player picks (or the timer auto-picks):
	// the beat, the choice id the save records, the option
	// tag the effect looks up by, and the effect followup
	// line (empty for a tone-only pick).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Dialogue")
	FOnDialogueChoicePicked OnDialogueChoicePicked;

	// Fired when a session closes with a pick: the beat,
	// the choice id, and whether the pick was a timed-out
	// default (dialogue.py timed_out=True — recorded on the
	// save, so a replay can tell a rushed pick from a
	// chosen one).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Dialogue")
	FOnDialogueClosed OnDialogueClosed;

	// Fired when a session is cancelled with no pick.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Dialogue")
	FOnDialogueCancelled OnDialogueCancelled;

	// Fired when a pick is made: the beat, the speaker, and
	// the response line the game shows back. The HUD
	// forwards this as the dialogue subtitle — the caption
	// text lives in the generated table, so the widget does
	// not look it up in accessibility.py (the cinematic
	// subtitle path does look its caption up by beat id;
	// the dialogue response carries its text here instead,
	// because the response belongs to the picked choice,
	// not to the beat).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Dialogue")
	FOnDialogueResponse OnDialogueResponse;

protected:
	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override;

private:
	// Current session state.
	EEchoDialogueState DialogueState = EEchoDialogueState::Idle;

	// The beat's spec (a copy of the generated table entry).
	FEchoDialogueSpec CurrentSpec;

	// The trust-filtered offered list (available_choices).
	TArray<FEchoDialogueChoice> OfferedChoices;

	// Wall-clock seconds (FPlatformTime::Seconds) when the
	// open session's deadline falls, or 0 when the session
	// is untimed. dialogue.py ChoiceSession.tick uses a
	// monotonic clock too — a paused editor does not eat
	// the timer. (This actor does not tick while the game
	// is paused, so a pause defers the auto-pick until the
	// resume — the deadline is still wall-clock, so it
	// fires at once then if the time is already past.)
	double SessionDeadlineSeconds = 0.0;

	// The player controller whose move/look input this
	// session borrowed, or nullptr when idle.
	TObjectPtr<APlayerController> SessionController = nullptr;

	// Ducking the session applied (audio.py MIX_DUCKING):
	// the choice duck (dialogue_choice_open) while the
	// player chooses, the line duck (dialogue_line_playing)
	// while the picked VO line plays. The line duck
	// outlives the session — Tick clears it when the line
	// ends. A new context replaces the old one in
	// ApplyDucking, so at most one of the two is live.
	bool bChoiceDuckApplied = false;
	bool bLineDuckApplied = false;

	// The timed-seconds floor (accessibility.py
	// MIN_TIMED_SECONDS): Hard never makes a timed beat
	// unanswerable.
	static constexpr float MinTimedSeconds = 5.0f;

	// The difficulty multipliers
	// (accessibility.py DIFFICULTY timed_seconds_mult).
	static constexpr float StoryTimedSecondsMult = 1.5f;
	static constexpr float HardTimedSecondsMult = 0.75f;

	// Resolve the pick and close the session: VO line,
	// ducking, broadcasts, save record, input restore,
	// beat report. Called by the three Choose* entry
	// points and by Tick on timeout. bTimedOut marks a
	// timed-out default (the first offered choice).
	bool FinishPick(const FEchoDialogueChoice& Choice, bool bTimedOut);

	// Take move/look input from the player controller
	// (the cinematic pattern). False when there is no
	// controller to take it from.
	bool TakePlayerInput();

	// Give move/look input back. No-op when idle.
	void RestorePlayerInput();

	// The game mode's audio director (UEchoAudioDirector,
	// ECHO-CODE-17), or nullptr when the level runs the
	// template game mode (no audio director) — the VO line
	// id then simply is not played, and the session still
	// completes.
	UEchoAudioDirector* FindAudioDirector() const;

	// The game mode's TTS engine hook (UEchoTTSEngine,
	// ECHO-CODE-47), or nullptr when the level runs the
	// template game mode (no TTS engine) — the lines are
	// simply never queued, and the session still completes.
	// The engine itself gates on the settings (disabled
	// unless bTextToSpeech), so this finder never needs to
	// check the setting — it only finds the engine.
	UEchoTTSEngine* FindTTSEngine() const;

	// The game mode's current save, or nullptr when the
	// level runs the template game mode (no save) — the
	// session still opens at trust 0, but the pick is not
	// recorded and no beat is reported.
	UEchoSaveGame* FindSaveGame() const;

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode) and
	// NAME_None-guarded — a failed autosave never fails the
	// beat.
	void ReportBeatCompleted(FName BeatId) const;
};
