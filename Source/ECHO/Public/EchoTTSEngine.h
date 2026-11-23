// Text-to-speech engine hook for ECHO (Unreal 5.8).
//
// ECHO-CODE-47. The TTS engine hook the QA triage
// (Docs/qa-triage.md §6, case AC2-03) was waiting for: the Python
// queue exists (accessibility.py tts_queue / tts_say) but nothing
// played it in-engine. This class is the C++ side of that queue —
// owned by the game mode, fed by the same path the Python queue
// uses (the dialogue director's sessions and the conversation
// session's lines), and handed to the platform TTS through the
// OnSpeakRequested delegate.
//
// What this class owns:
//   - the queue: lines in play order, {Kind, Text} — the same
//     shape as the Python queue ({kind, text}). EnqueueLine
//     sanitises the text first (SanitiseLine, the C++ mirror
//     of accessibility.py tts_say: the " (Flag: ...)" metadata
//     suffix is stripped, em dashes become pauses, double
//     spaces collapse, the line is trimmed; empty in, empty
//     out — an empty line is never queued).
//   - the speak path: SpeakNext pops the front line and hands
//     it to the platform synth — a bound OnSpeakRequested
//     delegate — at the settings' rate. With no synth bound
//     the line STAYS queued and SpeakNext returns false: the
//     queue IS the fallback (the Python queue's role — the
//     lines are readable off GetQueuedLines, so a laptop-step
//     synth, or the Python queue, can drain them). DrainQueue
//     speaks lines while a synth is bound and the queue is
//     non-empty.
//   - the gate + rate: IsEnabled / GetRate read the outer game
//     mode's PlayerSettings (bTextToSpeech / TtsRate, the
//     menus.py PlayerSettings fields) when there is one, and
//     fall back to the engine's own members (disabled, 1.0 —
//     the Python TTS defaults) when there is not. EnqueueLine
//     refuses a line while TTS is disabled, so the directors
//     never need to check the setting themselves.
//   - the kinds: "narration", "subtitle", "response",
//     "choice", "objective", "journal" — the Python TTS.reads
//     list, plus "choice" (the offered options) and "response"
//     (the line shown back after a pick), which the Python
//     queue also carries as subtitle lines.
//
// What it deliberately does NOT own:
//   - the platform synth itself: there is no cross-platform
//     TTS API in UE, and no synth is bundled here.
//     OnSpeakRequested is the slot the synth binds to — a
//     Windows SAPI wrapper, a platform plugin, or a Blueprint
//     that drives one — and it is null until assigned. Until
//     then the engine queues and logs, and nothing is spoken.
//     That is the hook, not the engine.
//   - the narration captions: accessibility.py NARRATION has
//     a C++ mirror now (FEchoNarrationData, the generated table
//     from Kit/tools/gen_narration_data.py, code sprint 48), and
//     EnqueueNarration queues a beat's caption through the same
//     gate as every other line. The cinematic director calls it
//     when it broadcasts a subtitle beat, so a cinematic's
//     narration is spoken in play order, ahead of the beat's
//     subtitles — the Python queue's order
//     (accessibility.py tts_queue).
//   - objectives / journal reads: objectives and journal
//     entries call tts_say on their own text in Python; the
//     C++ callers are EnqueueLine("objective") /
//     EnqueueLine("journal") — no caller wires them yet, and
//     the quest / journal directors are the follow-up.

#pragma once

#include "CoreMinimal.h"
#include "EchoTTSEngine.generated.h"

// One queued TTS line — the same shape as the Python queue's
// {kind, text} (accessibility.py tts_queue).
USTRUCT(BlueprintType)
struct FEchoTTSLine
{
	GENERATED_BODY()

	// Kind: "narration" / "subtitle" / "response" /
	// "choice" / "objective" / "journal" — the Python
	// TTS.reads list, plus "choice" and "response".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|TTS")
	FName Kind;

	// The speakable text (already sanitised by SanitiseLine).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|TTS")
	FString Text;
};

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnTTSSpeakRequested, FString, Text, float, Rate);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnTTSLineQueued, FName, Kind, FString, Text);

UCLASS(BlueprintType)
class ECHO_API UEchoTTSEngine : public UObject
{
	GENERATED_BODY()

public:
	// The speakable form of a caption — the C++ mirror of
	// accessibility.py tts_say: the " (Flag: ...)" metadata
	// suffix is stripped, em dashes become pauses (", "),
	// double spaces collapse, the line is trimmed. Empty in,
	// empty out for a real caption — never empty out for a
	// real caption, because an empty result is never queued.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TTS")
	static FString SanitiseLine(const FString& Text);

	// Queue a line for speaking. False when TTS is disabled
	// or the line sanitises to empty (nothing is queued).
	// True when the line is queued — the synth speaks it
	// through SpeakNext / DrainQueue, or it waits in the
	// queue as the fallback.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	bool EnqueueLine(FName Kind, const FString& Text);

	// Queue a subtitle line as "Speaker: Text" — the Python
	// queue's subtitle form (accessibility.py tts_queue).
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	bool EnqueueSubtitle(const FString& Speaker, const FString& Text);

	// Queue the line shown back after a dialogue pick.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	bool EnqueueResponse(const FString& Text);

	// Queue a conversation line as "Speaker: Text" — the
	// collectible / companion lines the conversation session
	// shows (the journal half of the Python queue).
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	bool EnqueueConversationLine(const FString& Speaker, const FString& Text);

	// Queue the narration caption for a beat — the caption half
	// of the Python queue (accessibility.py tts_queue: the
	// narration line comes first, before the beat's subtitles).
	// The caption is looked up in FEchoNarrationData (the
	// generated mirror of accessibility.py NARRATION, code
	// sprint 48); the brackets are stripped before speaking
	// (the Python calls n.strip("[]")), then the line goes
	// through the same SanitiseLine + gate as every other line.
	// False when the beat has no narration caption, when TTS
	// is disabled, or when the caption sanitises to empty.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	bool EnqueueNarration(FName BeatId);

	// Speak the front line: pop it and hand it to the bound
	// platform synth (OnSpeakRequested) at the settings'
	// rate. False when the queue is empty (nothing to speak)
	// or when no synth is bound — the line stays queued, the
	// fallback, and the log says so once per call.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	bool SpeakNext();

	// Speak lines while a synth is bound and the queue is
	// non-empty. Returns the number of lines spoken.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	int32 DrainQueue();

	// The queued lines, in play order (a copy — the caller
	// cannot mutate the queue through it).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TTS")
	TArray<FEchoTTSLine> GetQueuedLines() const { return QueuedLines; }

	// Lines waiting to be spoken.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TTS")
	int32 GetQueueLength() const { return QueuedLines.Num(); }

	// Drop every queued line. The synth is not stopped — a
	// line already handed to it keeps playing.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	void ClearQueue();

	// True when a platform synth is bound to OnSpeakRequested.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TTS")
	bool IsSynthBound() const { return OnSpeakRequested.IsBound(); }

	// True when TTS is enabled: the outer game mode's
	// PlayerSettings.bTextToSpeech when there is one, else
	// the engine's own bEnabled (false — the Python default).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TTS")
	bool IsEnabled() const;

	// The speak rate: the outer game mode's
	// PlayerSettings.TtsRate (clamped 0.5..2.0, the Python
	// rate_range) when there is one, else the engine's own
	// StoredRate (1.0 — the Python default).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TTS")
	float GetRate() const;

	// Set the engine's own enabled / rate (used when there
	// is no game mode to read the settings from, e.g. a
	// level running the template game mode). With a game
	// mode, the settings win and these are ignored.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	void SetEnabled(bool bInEnabled) { bEnabled = bInEnabled; }

	UFUNCTION(BlueprintCallable, Category = "ECHO|TTS")
	void SetRate(float InRate) { StoredRate = FMath::Clamp(InRate, 0.5f, 2.0f); }

	// Fired when a line is handed to the platform synth: the
	// text and the rate to speak it at. A platform synth
	// (a Windows SAPI wrapper, a platform plugin, a
	// Blueprint driving one) binds here — null until
	// assigned, and nothing is spoken until it is.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TTS")
	FOnTTSSpeakRequested OnSpeakRequested;

	// Fired when a line is queued (the synth may be unbound —
	// the queue is the fallback, so the line is still there
	// to be drained later).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TTS")
	FOnTTSLineQueued OnLineQueued;

private:
	// The queue, in play order.
	UPROPERTY()
	TArray<FEchoTTSLine> QueuedLines;

	// The engine's own enabled / rate, used only when there
	// is no outer game mode to read the settings from.
	UPROPERTY()
	bool bEnabled = false;

	UPROPERTY()
	float StoredRate = 1.0f;
};
