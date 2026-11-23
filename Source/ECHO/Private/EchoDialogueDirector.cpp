// Dialogue director — implementation.

#include "EchoDialogueDirector.h"
#include "EchoAudioDirector.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTTSEngine.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "HAL/PlatformTime.h"
#include "Kismet/GameplayStatics.h"
#include "Math/UnrealMathUtility.h"

AEchoDialogueDirector::AEchoDialogueDirector()
{
	PrimaryActorTick.bCanEverTick = true;
}

void AEchoDialogueDirector::BeginPlay()
{
	Super::BeginPlay();
}

void AEchoDialogueDirector::EndPlay(const EEndPlayReason::Type EndPlayReason)
{
	// A session open when the level goes away restores input
	// and clears any ducking it applied — silently (the HUD
	// and the widget are going away too, so there is nobody
	// left to broadcast to).
	if (DialogueState == EEchoDialogueState::Open)
	{
		RestorePlayerInput();
	}
	if (bChoiceDuckApplied || bLineDuckApplied)
	{
		if (UEchoAudioDirector* Audio = FindAudioDirector())
		{
			Audio->ClearDucking();
		}
		bChoiceDuckApplied = false;
		bLineDuckApplied = false;
	}
	DialogueState = EEchoDialogueState::Idle;
	OfferedChoices.Empty();
	CurrentSpec = FEchoDialogueSpec();
	SessionDeadlineSeconds = 0.0;
	Super::EndPlay(EndPlayReason);
}

void AEchoDialogueDirector::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// The line duck outlives the session: it stays applied
	// while the picked VO line is actually playing, and
	// clears the moment the line ends (the audio director
	// reports IsVoLinePlaying false then — including when no
	// VO sound was ever assigned, in which case the line duck
	// was never applied at all).
	if (bLineDuckApplied)
	{
		UEchoAudioDirector* Audio = FindAudioDirector();
		if (!Audio || !Audio->IsVoLinePlaying())
		{
			if (Audio)
			{
				Audio->ClearDucking();
			}
			bLineDuckApplied = false;
		}
	}

	if (DialogueState != EEchoDialogueState::Open)
	{
		return;
	}
	if (SessionDeadlineSeconds <= 0.0 || !OfferedChoices.IsValidIndex(0))
	{
		return;
	}
	if (FPlatformTime::Seconds() >= SessionDeadlineSeconds)
	{
		// Timed out: the default (the first OFFERED choice)
		// fires, and the pick is recorded as timed out —
		// dialogue.py ChoiceSession.tick, exactly. The
		// default is index 0 of the offered list, not of the
		// full list: a gated option is hidden from the
		// session entirely, so it can never be the default.
		FinishPick(OfferedChoices[0], true);
	}
}

bool AEchoDialogueDirector::OpenSession(FName BeatId)
{
	const FEchoDialogueSpec* Spec = FEchoDialogueData::FindDialogue(BeatId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoDialogueDirector: no dialogue for beat '%s' — check the generated data table (Kit/tools/gen_dialogue_data.py)."),
			*BeatId.ToString());
		return false;
	}

	if (DialogueState == EEchoDialogueState::Open)
	{
		// A session already open is cancelled first (no beat
		// reported), like a cinematic already playing is
		// stopped first.
		CancelSession();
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
			TEXT("AEchoDialogueDirector: no player controller for dialogue beat '%s' — cannot take input."),
			*BeatId.ToString());
		return false;
	}

	// The offered list is available_choices (dialogue.py):
	// the save's FAR trust decides which trust-gated
	// options appear, through the sprint-21 surface. With
	// no save loaded (the template game mode) the trust is
	// 0 — the low-trust list, which always still offers a
	// real choice, because the gated option is never first.
	UEchoSaveGame* Save = FindSaveGame();
	const int32 FarTrust = Save ? Save->GetFarTrust() : 0;
	TArray<FEchoDialogueChoice> Offered;
	for (const FEchoDialogueChoice& Choice : Spec->Choices)
	{
		if (Save && !Save->IsTrustGatedChoiceAvailable(BeatId, Choice.Tag))
		{
			continue;
		}
		Offered.Add(Choice);
	}
	if (Offered.Num() == 0)
	{
		// Cannot happen for a real beat (the gated option
		// is never first), but a bad table must fail loudly
		// instead of opening a session with nothing to pick.
		UE_LOG(LogTemp, Error,
			TEXT("AEchoDialogueDirector: dialogue beat '%s' offers no choices at FAR trust %d — check TRUST_GATED_CHOICES in dialogue.py."),
			*BeatId.ToString(), FarTrust);
		return false;
	}

	CurrentSpec = *Spec;
	OfferedChoices = Offered;
	// The timed deadline scales by the session difficulty
	// (accessibility.py effective_timed_seconds); Normal
	// when there is no game mode to ask.
	EEchoDifficultyMode Difficulty = EEchoDifficultyMode::Normal;
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		Difficulty = GameMode->GetDifficulty();
	}
	const float EffectiveTimed = GetEffectiveTimedSeconds(BeatId, Difficulty);
	SessionDeadlineSeconds = EffectiveTimed > 0.0f
		? FPlatformTime::Seconds() + static_cast<double>(EffectiveTimed)
		: 0.0;
	SessionController = Controller;
	DialogueState = EEchoDialogueState::Open;

	// Movement and look are ignored while the session is
	// open — the cinematic pattern. The widget owns choice
	// input; the player cannot walk away mid-choice.
	TakePlayerInput();

	// The mix ducks while the player chooses
	// (audio.py MIX_DUCKING dialogue_choice_open: music
	// -12 dB, ambience -3 dB). With no audio director the
	// session still opens — the duck is a mix nicety, not
	// a playback gate.
	if (UEchoAudioDirector* Audio = FindAudioDirector())
	{
		bChoiceDuckApplied = Audio->ApplyDucking(FName(TEXT("dialogue_choice_open")));
		if (!bChoiceDuckApplied)
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoDialogueDirector: could not apply the dialogue_choice_open ducking context for beat '%s'."),
				*BeatId.ToString());
		}
	}

	OnDialogueOpened.Broadcast(CurrentSpec.BeatId, CurrentSpec.Speaker);

	// TTS (ECHO-CODE-47): the Python queue's subtitle half —
	// accessibility.py tts_queue reads each option as
	// "Speaker: line". The offered choices are the options,
	// so they are queued here, in the order the widget shows
	// them. The engine gates on the settings (disabled unless
	// bTextToSpeech), so a session with TTS off queues
	// nothing. The narration caption is NOT queued here —
	// accessibility.py NARRATION has no C++ mirror yet (see
	// EchoTTSEngine.h).
	if (UEchoTTSEngine* TTS = FindTTSEngine())
	{
		for (const FEchoDialogueChoice& Choice : OfferedChoices)
		{
			TTS->EnqueueSubtitle(CurrentSpec.Speaker, Choice.Text);
		}
	}
	return true;
}

bool AEchoDialogueDirector::ChooseChoice(int32 ChoiceNumber)
{
	if (DialogueState != EEchoDialogueState::Open)
	{
		return false;
	}
	// dialogue.py ChoiceSession.pick takes a 1-based number
	// first ("1. ...", "2. ..."), and a 0-based index second.
	int32 Index = INDEX_NONE;
	if (ChoiceNumber >= 1 && ChoiceNumber <= OfferedChoices.Num())
	{
		Index = ChoiceNumber - 1;
	}
	else if (ChoiceNumber >= 0 && ChoiceNumber < OfferedChoices.Num())
	{
		Index = ChoiceNumber;
	}
	if (Index == INDEX_NONE)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoDialogueDirector: choice %d is out of range for dialogue beat '%s' (1..%d)."),
			ChoiceNumber, *CurrentSpec.BeatId.ToString(), OfferedChoices.Num());
		return false;
	}
	return FinishPick(OfferedChoices[Index], false);
}

bool AEchoDialogueDirector::ChooseChoiceByTag(FName ChoiceTag)
{
	if (DialogueState != EEchoDialogueState::Open)
	{
		return false;
	}
	for (const FEchoDialogueChoice& Choice : OfferedChoices)
	{
		if (Choice.Tag == ChoiceTag)
		{
			return FinishPick(Choice, false);
		}
	}
	// A trust-gated option the player has not earned is not
	// in the offered list, so it cannot be picked by tag —
	// that is the gate working, not a bug.
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoDialogueDirector: no offered choice with tag '%s' for dialogue beat '%s' — it may be trust-gated at this save's FAR trust."),
		*ChoiceTag.ToString(), *CurrentSpec.BeatId.ToString());
	return false;
}

bool AEchoDialogueDirector::ChooseChoiceById(FName ChoiceId)
{
	if (DialogueState != EEchoDialogueState::Open)
	{
		return false;
	}
	for (const FEchoDialogueChoice& Choice : OfferedChoices)
	{
		if (Choice.ChoiceId == ChoiceId)
		{
			return FinishPick(Choice, false);
		}
	}
	UE_LOG(LogTemp, Warning,
		TEXT("AEchoDialogueDirector: no offered choice with id '%s' for dialogue beat '%s' — it may be trust-gated at this save's FAR trust."),
		*ChoiceId.ToString(), *CurrentSpec.BeatId.ToString());
	return false;
}

void AEchoDialogueDirector::CancelSession()
{
	if (DialogueState != EEchoDialogueState::Open)
	{
		return;
	}
	const FName CancelledBeat = CurrentSpec.BeatId;
	RestorePlayerInput();
	if (bChoiceDuckApplied)
	{
		if (UEchoAudioDirector* Audio = FindAudioDirector())
		{
			Audio->ClearDucking();
		}
		bChoiceDuckApplied = false;
	}
	DialogueState = EEchoDialogueState::Idle;
	OfferedChoices.Empty();
	CurrentSpec = FEchoDialogueSpec();
	SessionDeadlineSeconds = 0.0;
	// No pick, no save record, no beat report: a cancel is
	// not a completion.
	OnDialogueCancelled.Broadcast(CancelledBeat);
}

float AEchoDialogueDirector::GetSecondsLeft() const
{
	if (DialogueState != EEchoDialogueState::Open || SessionDeadlineSeconds <= 0.0)
	{
		return -1.0f;
	}
	return FMath::Max(0.0f, static_cast<float>(SessionDeadlineSeconds - FPlatformTime::Seconds()));
}

float AEchoDialogueDirector::GetEffectiveTimedSeconds(FName BeatId, EEchoDifficultyMode Difficulty)
{
	const FEchoDialogueSpec* Spec = FEchoDialogueData::FindDialogue(BeatId);
	if (!Spec || Spec->TimedSeconds <= 0.0f)
	{
		return 0.0f;
	}
	// accessibility.py effective_timed_seconds: the base
	// seconds scaled by the difficulty, never below 5 s.
	float Multiplier = 1.0f;
	switch (Difficulty)
	{
	case EEchoDifficultyMode::Story:
		Multiplier = StoryTimedSecondsMult;
		break;
	case EEchoDifficultyMode::Hard:
		Multiplier = HardTimedSecondsMult;
		break;
	case EEchoDifficultyMode::Normal:
	default:
		Multiplier = 1.0f;
		break;
	}
	return FMath::Max(MinTimedSeconds, Spec->TimedSeconds * Multiplier);
}

bool AEchoDialogueDirector::FinishPick(const FEchoDialogueChoice& Choice, bool bTimedOut)
{
	// Captured before the close: the close clears the spec,
	// and the pick belongs to the beat that just played, not
	// to whatever opens next (the cinematic director's
	// FinishSequence does the same with FinishedBeat).
	const FName PickedBeat = CurrentSpec.BeatId;
	const FString PickedSpeaker = CurrentSpec.Speaker;
	const FEchoDialogueChoice PickedChoice = Choice;
	const FName VoLineId = CurrentSpec.GetVoLineId(PickedChoice.ChoiceIndex);

	// The picked line's VO (audio.py vo_lines: the line id is
	// "<beat>.<index>"). No VO is recorded yet, so the audio
	// director broadcasts the id when no sound is assigned —
	// the line still "plays" as a request. The ducking
	// switches to dialogue_line_playing (music -6 dB) only
	// while a real VO sound is playing; Tick clears it when
	// the line ends.
	UEchoAudioDirector* Audio = FindAudioDirector();
	if (Audio)
	{
		Audio->PlayVoLine(VoLineId);
		if (Audio->IsVoLinePlaying())
		{
			bLineDuckApplied = Audio->ApplyDucking(FName(TEXT("dialogue_line_playing")));
		}
	}

	OnDialogueChoicePicked.Broadcast(PickedBeat, PickedChoice.ChoiceId, PickedChoice.Tag, PickedChoice.Followup);
	OnDialogueResponse.Broadcast(PickedBeat, PickedSpeaker, PickedChoice.Response);

	// TTS (ECHO-CODE-47): the line shown back after the pick
	// (the response), plus the followup line when the pick
	// has one — the Python queue's response half
	// (accessibility.py tts_queue). The engine gates on the
	// settings, so a session with TTS off queues nothing.
	if (UEchoTTSEngine* TTS = FindTTSEngine())
	{
		TTS->EnqueueResponse(PickedChoice.Response);
		if (!PickedChoice.Followup.IsEmpty())
		{
			TTS->EnqueueLine(FName(TEXT("subtitle")), PickedChoice.Followup);
		}
	}

	// Record the pick on the save (dialogue.py record_choice):
	// the choice id in Choices, the pick in DialogueLog with
	// its timed-out flag, the effect flag in Flags. With no
	// save loaded the pick still broadcasts — the session
	// played — but nothing is persisted.
	if (UEchoSaveGame* Save = FindSaveGame())
	{
		Save->RecordDialoguePick(PickedBeat, PickedChoice.ChoiceId, bTimedOut, PickedChoice.Flag);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoDialogueDirector: no save loaded — dialogue pick '%s' for beat '%s' is not recorded."),
			*PickedChoice.ChoiceId.ToString(), *PickedBeat.ToString());
	}

	RestorePlayerInput();
	if (bChoiceDuckApplied && !bLineDuckApplied)
	{
		// The choice duck goes away with the session — unless
		// the line duck took over, in which case Tick clears
		// it when the VO line ends.
		if (Audio)
		{
			Audio->ClearDucking();
		}
		bChoiceDuckApplied = false;
	}
	else if (bChoiceDuckApplied && bLineDuckApplied)
	{
		// The line duck replaced the choice duck (a new
		// context replaces the old one in ApplyDucking), so
		// the choice duck is already gone — only the flag
		// needs clearing.
		bChoiceDuckApplied = false;
	}
	DialogueState = EEchoDialogueState::Idle;
	OfferedChoices.Empty();
	CurrentSpec = FEchoDialogueSpec();
	SessionDeadlineSeconds = 0.0;

	OnDialogueClosed.Broadcast(PickedBeat, PickedChoice.ChoiceId, bTimedOut);
	// The beat is complete on the save too (ECHO-CODE-22):
	// the game mode marks it and fires the autosave check
	// for it — after the close broadcast, so listeners see
	// the finish first and the save update second. A
	// timed-out auto-pick reports the same way: the Python
	// directors record timed_out=True and complete the beat.
	ReportBeatCompleted(PickedBeat);
	return true;
}

bool AEchoDialogueDirector::TakePlayerInput()
{
	if (!SessionController)
	{
		return false;
	}
	SessionController->SetIgnoreMoveInput(true);
	SessionController->SetIgnoreLookInput(true);
	return true;
}

void AEchoDialogueDirector::RestorePlayerInput()
{
	if (SessionController)
	{
		SessionController->SetIgnoreMoveInput(false);
		SessionController->SetIgnoreLookInput(false);
		SessionController = nullptr;
	}
}

UEchoAudioDirector* AEchoDialogueDirector::FindAudioDirector() const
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

UEchoTTSEngine* AEchoDialogueDirector::FindTTSEngine() const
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

UEchoSaveGame* AEchoDialogueDirector::FindSaveGame() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		return GameMode->CurrentSave;
	}
	return nullptr;
}

void AEchoDialogueDirector::ReportBeatCompleted(FName BeatId) const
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
