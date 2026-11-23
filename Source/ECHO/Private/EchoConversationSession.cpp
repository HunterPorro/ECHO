// Conversation session — implementation.

#include "EchoConversationSession.h"
#include "EchoCollectiblesJournal.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTTSEngine.h"
#include "EchoTimelineTypes.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"

void UEchoConversationSession::Initialize(AEchoGameMode* InGameMode)
{
	GameMode = InGameMode;
}

bool UEchoConversationSession::StartConversation(FName ConversationId)
{
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(ConversationId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoConversationSession: no conversation '%s' — check the generated collectibles table (Kit/tools/gen_collectibles_data.py)."),
			*ConversationId.ToString());
		return false;
	}
	if (Spec->Type != EEchoCollectibleType::Conversation)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoConversationSession: '%s' is not a conversation (it is a %d collectible) — a conversation id is required."),
			*ConversationId.ToString(), static_cast<int32>(Spec->Type));
		return false;
	}

	if (ConversationState == EEchoConversationState::Open)
	{
		// A session already open is cancelled first (no award),
		// like a dialogue session already open is cancelled
		// first.
		CancelConversation();
	}

	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		// The gate IS the save's state (current state + talked
		// flag) — there is no "trust 0" fallback to open at,
		// so a session with no save would play lines that
		// could never be awarded.
		UE_LOG(LogTemp, Error,
			TEXT("UEchoConversationSession: no save is loaded — cannot check whether conversation '%s' is available."),
			*ConversationId.ToString());
		return false;
	}

	// Erased first (ECHO-CODE-40): a conversation the timeline
	// killed is refused as erased — with the ripple named —
	// not as merely unavailable. The journal gate below would
	// refuse it too (the state no longer matches), but it
	// would say "not available in state", and an erased
	// conversation is not merely unavailable: the world that
	// held it is gone, and the Erased page says so. Checked
	// before the journal gate, and before the talked / state /
	// expiry reasons, so the refusal names the ripple.
	FEchoErasedEntry ErasedEntry;
	if (FindErasedEntry(ConversationId, ErasedEntry))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoConversationSession: conversation '%s' was erased on the ripple %s -> %s — that timeline is gone."),
			*ConversationId.ToString(),
			*FEchoTimelineData::StateToString(ErasedEntry.FromState),
			*FEchoTimelineData::StateToString(ErasedEntry.ToState));
		return false;
	}

	// The start gate is conversations_for, read through the
	// journal's IsCollectibleAvailableNow (one rule, one
	// place): the state matches, the entry is not yet talked,
	// and the state has not passed the expiry. The log names
	// the reason, in the conversations_for order (talked,
	// state, expiry), so a refused start says why instead of
	// failing silently.
	UEchoCollectiblesJournal* Journal = GameMode ? GameMode->GetCollectiblesJournal() : nullptr;
	if (!Journal || !Journal->IsCollectibleAvailableNow(ConversationId))
	{
		if (Save->Flags.Contains(Spec->FoundFlag))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("UEchoConversationSession: conversation '%s' is already talked (flag '%s')."),
				*ConversationId.ToString(), *Spec->FoundFlag.ToString());
		}
		else
		{
			const FName CurrentState(*FEchoTimelineData::StateToString(Save->TimelineState));
			if (!Spec->VisibleStates.Contains(CurrentState))
			{
				// The states this conversation is available
				// in, joined by hand — FString::Join takes a
				// string array, not a name array.
				FString AvailableStates;
				for (const FName& State : Spec->VisibleStates)
				{
					if (!AvailableStates.IsEmpty())
					{
						AvailableStates += TEXT(", ");
					}
					AvailableStates += State.ToString();
				}
				UE_LOG(LogTemp, Warning,
					TEXT("UEchoConversationSession: conversation '%s' is not available in state '%s' (available in %s)."),
					*ConversationId.ToString(), *CurrentState.ToString(),
					*AvailableStates);
			}
			else
			{
				UE_LOG(LogTemp, Warning,
					TEXT("UEchoConversationSession: conversation '%s' expired after state '%s' (current state '%s')."),
					*ConversationId.ToString(), *Spec->ExpiresState.ToString(), *CurrentState.ToString());
			}
		}
		return false;
	}

	UWorld* World = GameMode ? GameMode->GetWorld() : nullptr;
	if (!World)
	{
		return false;
	}
	APlayerController* Controller = UGameplayStatics::GetPlayerController(World, 0);
	if (!Controller)
	{
		UE_LOG(LogTemp, Error,
			TEXT("UEchoConversationSession: no player controller for conversation '%s' — cannot take input."),
			*ConversationId.ToString());
		return false;
	}

	CurrentSpec = *Spec;
	CurrentLineIndex = -1;
	CurrentLine = FEchoCollectibleLine();
	SessionController = Controller;
	ConversationState = EEchoConversationState::Open;

	// Movement and look are ignored while the session is
	// open — the dialogue-director pattern. The widget owns
	// line advance; the player cannot walk away mid-talk.
	TakePlayerInput();

	OnConversationStarted.Broadcast(CurrentSpec.CollectibleId, CurrentSpec.Companion, CurrentSpec.Title);
	return true;
}

bool UEchoConversationSession::AdvanceConversation()
{
	if (ConversationState != EEchoConversationState::Open)
	{
		return false;
	}
	// next_line: the index advances past the line it returns,
	// and returns nothing once every line has played. The
	// session stays open on the last line — the widget calls
	// FinishConversation from there.
	const int32 NextIndex = CurrentLineIndex + 1;
	if (!CurrentSpec.Lines.IsValidIndex(NextIndex))
	{
		return false;
	}
	CurrentLineIndex = NextIndex;
	CurrentLine = CurrentSpec.Lines[CurrentLineIndex];

	OnConversationLine.Broadcast(CurrentSpec.CollectibleId, CurrentLine.Speaker, CurrentLine.Text, CurrentLineIndex, CurrentSpec.Lines.Num());

	// TTS (ECHO-CODE-47): the conversation line, as
	// "Speaker: Text" — the journal half of the Python queue
	// (accessibility.py tts_queue reads the collectible /
	// companion lines the same way). The engine gates on the
	// settings, so a session with TTS off queues nothing.
	if (GameMode)
	{
		if (UEchoTTSEngine* TTS = GameMode->GetTTSEngine())
		{
			TTS->EnqueueConversationLine(CurrentLine.Speaker, CurrentLine.Text);
		}
	}
	return true;
}

bool UEchoConversationSession::FinishConversation()
{
	if (ConversationState != EEchoConversationState::Open)
	{
		return false;
	}
	// Captured before the close: the close clears the spec,
	// and the finish belongs to the conversation that just
	// played, not to whatever opens next (the dialogue
	// director's FinishPick does the same with PickedBeat).
	const FName FinishedId = CurrentSpec.CollectibleId;

	// The finish step (collectibles.py
	// ConversationSession.finish): award the conversation
	// collectible through the game mode's award path — the
	// one writer of collectible FoundFlags. The award path
	// enforces the already-found refusal and the availability
	// gate, records the talked_<id> flag FIRST, and calls the
	// journal's NotifyCollectibleFound SECOND. This class
	// never touches Flags itself. No beat is reported: a
	// conversation is not a campaign beat, so OnBeatCompleted
	// is never called here — the award is the record, and the
	// next checkpoint autosave captures it.
	bool bAwarded = false;
	if (GameMode)
	{
		bAwarded = GameMode->AwardCollectible(FinishedId);
	}
	if (!bAwarded)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoConversationSession: conversation '%s' finished but its award was refused (already talked, or the gate closed) — the session still closes."),
			*FinishedId.ToString());
	}

	RestorePlayerInput();
	ConversationState = EEchoConversationState::Idle;
	CurrentSpec = FEchoCollectibleSpec();
	CurrentLineIndex = -1;
	CurrentLine = FEchoCollectibleLine();

	OnConversationFinished.Broadcast(FinishedId, bAwarded);
	return bAwarded;
}

void UEchoConversationSession::CancelConversation()
{
	if (ConversationState != EEchoConversationState::Open)
	{
		return;
	}
	const FName CancelledId = CurrentSpec.CollectibleId;
	RestorePlayerInput();
	ConversationState = EEchoConversationState::Idle;
	CurrentSpec = FEchoCollectibleSpec();
	CurrentLineIndex = -1;
	CurrentLine = FEchoCollectibleLine();
	// No line, no award, no beat report: a cancel is not a
	// completion.
	OnConversationCancelled.Broadcast(CancelledId);
}

TArray<FName> UEchoConversationSession::GetAvailableConversations() const
{
	TArray<FName> Available;
	if (!GameMode)
	{
		return Available;
	}
	UEchoCollectiblesJournal* Journal = GameMode->GetCollectiblesJournal();
	if (!Journal)
	{
		return Available;
	}
	// conversations_for walks CONVERSATIONS in list order —
	// the generated table's conversations tab IS that order,
	// so walking GetCollectibleOrder keeps the same order.
	for (const FName& CollectibleId : FEchoCollectiblesData::GetCollectibleOrder())
	{
		const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId);
		if (!Spec || Spec->Type != EEchoCollectibleType::Conversation)
		{
			continue;
		}
		if (Journal->IsCollectibleAvailableNow(CollectibleId))
		{
			Available.Add(CollectibleId);
		}
	}
	return Available;
}

bool UEchoConversationSession::IsConversationAvailable(FName ConversationId) const
{
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(ConversationId);
	if (!Spec || Spec->Type != EEchoCollectibleType::Conversation)
	{
		return false;
	}
	if (!GameMode)
	{
		return false;
	}
	UEchoCollectiblesJournal* Journal = GameMode->GetCollectiblesJournal();
	if (!Journal)
	{
		return false;
	}
	return Journal->IsCollectibleAvailableNow(ConversationId);
}

bool UEchoConversationSession::IsConversationExpired(FName ConversationId) const
{
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(ConversationId);
	if (!Spec || Spec->Type != EEchoCollectibleType::Conversation)
	{
		return false;
	}
	if (Spec->ExpiresState.IsNone())
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// conversations_for: expired once the current state has
	// moved past the expiry — an integer comparison on the
	// ladder-ordered enum, the journal's shape.
	return static_cast<int32>(Save->TimelineState) > static_cast<int32>(FEchoTimelineData::StateFromString(Spec->ExpiresState.ToString()));
}

bool UEchoConversationSession::IsConversationErased(FName ConversationId) const
{
	FEchoErasedEntry ErasedEntry;
	return FindErasedEntry(ConversationId, ErasedEntry);
}

bool UEchoConversationSession::FindErasedEntry(FName ConversationId, FEchoErasedEntry& OutEntry) const
{
	// Not a conversation, not an erased conversation: the
	// log holds quest ids too, and an erased quest
	// (Q_FAR_POSTERS) must not read as an erased
	// conversation. The Type check is the same one
	// StartConversation makes — the id must be a
	// Conversation row of the generated table first.
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(ConversationId);
	if (!Spec || Spec->Type != EEchoCollectibleType::Conversation)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// The log dedupes by id (the game_state.py rule), so
	// there is at most one entry per conversation — the
	// first match is the entry.
	for (const FEchoErasedEntry& Entry : Save->ErasedLog)
	{
		if (Entry.QuestId == ConversationId)
		{
			OutEntry = Entry;
			return true;
		}
	}
	return false;
}

bool UEchoConversationSession::TakePlayerInput()
{
	if (!SessionController)
	{
		return false;
	}
	SessionController->SetIgnoreMoveInput(true);
	SessionController->SetIgnoreLookInput(true);
	return true;
}

void UEchoConversationSession::RestorePlayerInput()
{
	if (SessionController)
	{
		SessionController->SetIgnoreMoveInput(false);
		SessionController->SetIgnoreLookInput(false);
		SessionController = nullptr;
	}
}

UEchoSaveGame* UEchoConversationSession::FindSaveGame() const
{
	if (!GameMode)
	{
		return nullptr;
	}
	return GameMode->CurrentSave;
}
