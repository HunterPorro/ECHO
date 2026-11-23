// Text-to-speech engine hook — implementation (ECHO-CODE-47).

#include "EchoTTSEngine.h"
#include "EchoGameMode.h"
#include "EchoNarrationData.h"
#include "EchoSettings.h"

FString UEchoTTSEngine::SanitiseLine(const FString& Text)
{
	// accessibility.py tts_say, verbatim: the " (Flag: ...)"
	// metadata suffix is stripped, em dashes become pauses,
	// double spaces collapse, the line is trimmed.
	FString Out = Text;
	const int32 FlagIndex = Out.Find(TEXT(" (Flag:"));
	if (FlagIndex != INDEX_NONE)
	{
		Out = Out.Left(FlagIndex);
	}
	// " — " (space, em dash, space) becomes ", ", then a bare
	// em dash becomes ", " — the Python replaces the spaced
	// form first, then the bare form.
	Out = Out.Replace(TEXT(" \u2014 "), TEXT(", "));
	Out = Out.Replace(TEXT("\u2014"), TEXT(", "));
	while (Out.Contains(TEXT("  ")))
	{
		Out = Out.Replace(TEXT("  "), TEXT(" "));
	}
	return Out.TrimStartAndEnd();
}

bool UEchoTTSEngine::EnqueueLine(FName Kind, const FString& Text)
{
	if (!IsEnabled())
	{
		return false;
	}
	const FString Speakable = SanitiseLine(Text);
	if (Speakable.IsEmpty())
	{
		return false;
	}
	FEchoTTSLine Line;
	Line.Kind = Kind;
	Line.Text = Speakable;
	QueuedLines.Add(Line);
	OnLineQueued.Broadcast(Kind, Speakable);
	return true;
}

bool UEchoTTSEngine::EnqueueSubtitle(const FString& Speaker, const FString& Text)
{
	// accessibility.py tts_queue, subtitle form:
	// "Speaker: line".
	return EnqueueLine(FName(TEXT("subtitle")),
		Speaker.IsEmpty() ? Text : Speaker + TEXT(": ") + Text);
}

bool UEchoTTSEngine::EnqueueResponse(const FString& Text)
{
	return EnqueueLine(FName(TEXT("response")), Text);
}

bool UEchoTTSEngine::EnqueueConversationLine(const FString& Speaker, const FString& Text)
{
	return EnqueueSubtitle(Speaker, Text);
}

bool UEchoTTSEngine::EnqueueNarration(FName BeatId)
{
	// accessibility.py tts_queue, narration form: the caption
	// with its brackets stripped (n.strip("[]")), then through
	// tts_say. The strip removes the leading "[" and the
	// trailing "]" — TrimStartAndEnd on the bracket character
	// only; an inner bracket would survive, and no caption
	// has one (the generator asserts the bracketed form).
	const FString* Caption = FEchoNarrationData::FindCaption(BeatId);
	if (!Caption)
	{
		return false;
	}
	FString Speakable = *Caption;
	Speakable.TrimStartAndEndInline();
	// The brackets are the first and last characters (the
	// generator asserts the bracketed form); RemoveFromStart /
	// RemoveFromEnd take exactly those off. An inner bracket
	// would survive, and no caption has one.
	Speakable.RemoveFromStart(TEXT("["));
	Speakable.RemoveFromEnd(TEXT("]"));
	return EnqueueLine(FName(TEXT("narration")), Speakable);
}

bool UEchoTTSEngine::SpeakNext()
{
	if (QueuedLines.Num() == 0)
	{
		return false;
	}
	if (!OnSpeakRequested.IsBound())
	{
		// No platform synth is bound — the line stays queued
		// (the fallback), and the log says so once per call.
		// A laptop-step synth, or the Python queue, drains it.
		UE_LOG(LogTemp, Log,
			TEXT("ECHO: TTS has no platform synth bound — %d line(s) queued, none spoken."),
			QueuedLines.Num());
		return false;
	}
	const FEchoTTSLine Line = QueuedLines[0];
	QueuedLines.RemoveAt(0);
	OnSpeakRequested.Broadcast(Line.Text, GetRate());
	return true;
}

int32 UEchoTTSEngine::DrainQueue()
{
	int32 Spoken = 0;
	while (SpeakNext())
	{
		++Spoken;
	}
	return Spoken;
}

void UEchoTTSEngine::ClearQueue()
{
	QueuedLines.Empty();
}

bool UEchoTTSEngine::IsEnabled() const
{
	// The outer game mode's settings win when there is one
	// (this engine is created by the game mode, so its outer
	// IS the game mode); without one, the engine's own flag.
	if (const AEchoGameMode* GameMode = Cast<AEchoGameMode>(GetOuter()))
	{
		return GameMode->PlayerSettings.bTextToSpeech;
	}
	return bEnabled;
}

float UEchoTTSEngine::GetRate() const
{
	if (const AEchoGameMode* GameMode = Cast<AEchoGameMode>(GetOuter()))
	{
		return FMath::Clamp(GameMode->PlayerSettings.TtsRate, 0.5f, 2.0f);
	}
	return StoredRate;
}
