// Quest director — implementation.

#include "EchoQuestDirector.h"
#include "EchoGameMode.h"
#include "EchoQuestJournal.h"
#include "EchoScripShop.h"
#include "EchoSaveGame.h"
#include "Engine/World.h"
#include "EngineUtils.h"

AEchoQuestDirector::AEchoQuestDirector()
{
	PrimaryActorTick.bCanEverTick = false;
}

void AEchoQuestDirector::BeginPlay()
{
	Super::BeginPlay();

	// Bind the timeline-move handler to the game mode's state
	// change (the game mode's BeginPlay runs before any actor's,
	// so the delegate exists by now). With the template game
	// mode there is nothing to bind to — the director still
	// accepts and advances quests, but nothing expires them,
	// because with the template game mode the timeline never
	// moves.
	if (UWorld* World = GetWorld())
	{
		if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
		{
			CachedGameMode = GameMode;
			GameMode->OnTimelineStateChanged.AddDynamic(this, &AEchoQuestDirector::HandleTimelineStateChanged);
			bBoundTimelineState = true;
		}
	}

	// Create the quest journal viewer (code sprint 36) before
	// auto-activation, so the HUD's journal-changed handler can
	// already read rows during the OnQuestAccepted broadcast
	// AutoActivate fires below. The journal lives on this
	// director (NewObject with the director as Outer) and reads
	// everything through it — there is no separate placed
	// journal actor.
	if (!QuestJournal)
	{
		QuestJournal = NewObject<UEchoQuestJournal>(this, TEXT("QuestJournal"));
		QuestJournal->Initialize(this);
	}

	// Create the scrip shop (code sprint 42) right after the
	// journal, so the HUD's shop binding in BindWorldActors
	// can already read rows during the OnQuestAccepted
	// broadcast AutoActivate fires below. The shop lives on
	// this director (NewObject with the director as Outer) and
	// reads everything through it — there is no separate placed
	// shop actor.
	if (!ScripShop)
	{
		ScripShop = NewObject<UEchoScripShop>(this, TEXT("ScripShop"));
		ScripShop->Initialize(this);
	}

	// Auto-activate the first available quest, in QUESTS order
	// (quest_runtime._reset -> _auto_activate). A no-op when
	// nothing is available or no save is loaded.
	AutoActivate();
}

void AEchoQuestDirector::EndPlay(const EEndPlayReason::Type EndPlayReason)
{
	if (bBoundTimelineState && CachedGameMode)
	{
		CachedGameMode->OnTimelineStateChanged.RemoveDynamic(this, &AEchoQuestDirector::HandleTimelineStateChanged);
		bBoundTimelineState = false;
	}
	CachedGameMode = nullptr;
	Super::EndPlay(EndPlayReason);
}

bool AEchoQuestDirector::AcceptQuest(FName QuestId)
{
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoQuestDirector: cannot accept unknown quest '%s'."),
			*QuestId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoQuestDirector: cannot accept quest '%s' — no save is loaded."),
			*QuestId.ToString());
		return false;
	}
	if (Save->QuestsDone.Contains(QuestId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoQuestDirector: quest '%s' is already done."),
			*QuestId.ToString());
		return false;
	}
	if (IsQuestErased(Save, QuestId))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoQuestDirector: quest '%s' is erased — its timeline is gone."),
			*QuestId.ToString());
		return false;
	}
	// quest_runtime._activate: the current state must be in
	// available_in, or the quest is expired in this timeline.
	if (!Spec->AvailableIn.Contains(Save->TimelineState))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoQuestDirector: QUEST EXPIRED: '%s' is gone in %s. It is in the Erased log."),
			*QuestId.ToString(), *FEchoTimelineData::StateToString(Save->TimelineState));
		return false;
	}
	// The stage is derived from CompletedBeats — a quest
	// accepted again resumes at its first uncompleted beat
	// (quest_beats.next_beat), never from the top.
	ActiveQuestId = QuestId;
	OnQuestAccepted.Broadcast(QuestId);
	return true;
}

bool AEchoQuestDirector::AdvanceStage(FName BeatId)
{
	return AdvanceStageInternal(BeatId, true);
}

bool AEchoQuestDirector::FailQuest(FName QuestId, const FString& Reason)
{
	if (ActiveQuestId.IsNone() || ActiveQuestId != QuestId)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoQuestDirector: cannot fail quest '%s' — it is not the active quest."),
			*QuestId.ToString());
		return false;
	}
	// Abandon: no Python counterpart (see the header comment).
	// Nothing is written to the save — no beat reported, no
	// trust or scrip moved — so the quest goes back to
	// Available with its completed beats still standing.
	ActiveQuestId = NAME_None;
	OnQuestFailed.Broadcast(QuestId, Reason);
	return true;
}

void AEchoQuestDirector::NotifyBeatCompleted(FName BeatId)
{
	if (BeatId.IsNone())
	{
		return;
	}
	// The beat is already marked on the save (that is why this
	// was called) — advance without reporting it again. While
	// this director is itself reporting a beat (bReportingBeat),
	// the nested notification is redundant: the outer
	// AdvanceStageInternal call does the broadcast and the
	// finish check itself once the report returns.
	if (bReportingBeat)
	{
		return;
	}
	AdvanceStageInternal(BeatId, false);
}

EEchoQuestStatus AEchoQuestDirector::GetQuestStatus(FName QuestId) const
{
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId);
	if (!Spec)
	{
		return EEchoQuestStatus::Unavailable;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return EEchoQuestStatus::Unavailable;
	}
	if (IsQuestErased(Save, QuestId))
	{
		return EEchoQuestStatus::Erased;
	}
	// Done: a hub quest in QuestsDone; a historic quest flagged
	// historic_<chapter>_complete (historic_runtime never calls
	// complete_quest, so it never lands in QuestsDone).
	if (Spec->IsHistoric())
	{
		if (Save->Flags.Contains(Spec->GetHistoricCompleteFlag()))
		{
			return EEchoQuestStatus::Done;
		}
	}
	else if (Save->QuestsDone.Contains(QuestId))
	{
		return EEchoQuestStatus::Done;
	}
	if (ActiveQuestId == QuestId)
	{
		return EEchoQuestStatus::Active;
	}
	if (Spec->AvailableIn.Contains(Save->TimelineState))
	{
		return EEchoQuestStatus::Available;
	}
	return EEchoQuestStatus::Unavailable;
}

TArray<FName> AEchoQuestDirector::GetAvailableQuests() const
{
	TArray<FName> Available;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Available;
	}
	// QUESTS order (FEchoQuestData::GetQuestOrder) — the order
	// quest_runtime.available_quests returns them in.
	for (const FName& QuestId : FEchoQuestData::GetQuestOrder())
	{
		if (GetQuestStatus(QuestId) == EEchoQuestStatus::Available)
		{
			Available.Add(QuestId);
		}
	}
	return Available;
}

FName AEchoQuestDirector::GetCurrentStageBeat() const
{
	if (ActiveQuestId.IsNone())
	{
		return NAME_None;
	}
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(ActiveQuestId);
	if (!Spec)
	{
		return NAME_None;
	}
	const int32 StageIndex = GetStageIndexFromSave(*Spec);
	if (StageIndex < 0 || StageIndex >= Spec->StageBeats.Num())
	{
		return NAME_None;
	}
	return Spec->StageBeats[StageIndex].BeatId;
}

FString AEchoQuestDirector::GetCurrentStageObjective() const
{
	if (ActiveQuestId.IsNone())
	{
		return FString();
	}
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(ActiveQuestId);
	if (!Spec)
	{
		return FString();
	}
	const int32 StageIndex = GetStageIndexFromSave(*Spec);
	if (StageIndex < 0 || StageIndex >= Spec->StageBeats.Num())
	{
		return FString();
	}
	return Spec->StageBeats[StageIndex].Objective;
}

int32 AEchoQuestDirector::GetCurrentStageIndex() const
{
	if (ActiveQuestId.IsNone())
	{
		return -1;
	}
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(ActiveQuestId);
	if (!Spec)
	{
		return -1;
	}
	return GetStageIndexFromSave(*Spec);
}

int32 AEchoQuestDirector::GetQuestStageIndex(FName QuestId) const
{
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId);
	if (!Spec)
	{
		return -1;
	}
	return GetStageIndexFromSave(*Spec);
}

FString AEchoQuestDirector::GetActiveQuestName() const
{
	if (ActiveQuestId.IsNone())
	{
		return FString();
	}
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(ActiveQuestId);
	return Spec ? Spec->Name : FString();
}

void AEchoQuestDirector::HandleTimelineStateChanged(ETimelineState OldState, ETimelineState NewState)
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	// The live Python path (game_state.advance_timeline via
	// timeline.py STATES[to].erased_quests): the destination
	// state's erased list, cumulative per state. The
	// time-travel manager already wrote these same entries into
	// the save's ErasedLog on the shift, so anything already
	// logged here is a duplicate — dedupe by quest id, the
	// game_state.py rule — and only the newly erased quests
	// get an entry and a broadcast.
	const TArray<FName>& Erased = FEchoTimelineData::GetErasedQuestsForState(NewState);
	for (const FName& QuestId : Erased)
	{
		if (IsQuestErased(Save, QuestId))
		{
			continue;
		}
		FEchoErasedEntry Entry;
		Entry.QuestId = QuestId;
		Entry.FromState = OldState;
		Entry.ToState = NewState;
		Save->ErasedLog.Add(Entry);
		if (ActiveQuestId == QuestId)
		{
			ActiveQuestId = NAME_None;
		}
		OnQuestErased.Broadcast(QuestId, OldState, NewState);
	}
}

UEchoSaveGame* AEchoQuestDirector::FindSaveGame() const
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

int32 AEchoQuestDirector::GetStageIndexFromSave(const FEchoQuestSpec& Spec) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return -1;
	}
	// quest_beats.next_beat / historic_beats.next_beat: the
	// first beat of the chain not in completed_beats, or -1
	// when the chain is finished (the quest is done).
	for (int32 Index = 0; Index < Spec.StageBeats.Num(); ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec.StageBeats[Index].BeatId))
		{
			return Index;
		}
	}
	return -1;
}

bool AEchoQuestDirector::IsQuestErased(const UEchoSaveGame* Save, FName QuestId) const
{
	if (!Save)
	{
		return false;
	}
	for (const FEchoErasedEntry& Entry : Save->ErasedLog)
	{
		if (Entry.QuestId == QuestId)
		{
			return true;
		}
	}
	return false;
}

void AEchoQuestDirector::FinishQuest(const FEchoQuestSpec& Spec)
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return;
	}
	int32 ScripPaid = 0;
	if (Spec.IsHistoric())
	{
		// historic_runtime._advance_chapter: the flag, not
		// QuestsDone — historic quests never call
		// complete_quest, pay no scrip, and earn no FAR trust
		// (the Historic chain counts for neither).
		Save->Flags.Add(Spec.GetHistoricCompleteFlag());
	}
	else
	{
		// game_state.complete_quest: the quest id joins
		// quests_done, which is what GetFarTrust reads — so the
		// S3a gate (CanEnterS3a, trust >= 3) moves here, with
		// no extra wiring. The scrip payout is hub_economy.py
		// PAYOUTS (six quests, 200 total); every other quest
		// pays 0.
		Save->QuestsDone.Add(Spec.QuestId);
		ScripPaid = Spec.ScripPayout;
		if (ScripPaid > 0)
		{
			Save->AddScrip(ScripPaid);
		}
	}
	ActiveQuestId = NAME_None;
	// FAR trust AFTER this completion, so the widget can show
	// the S3a gate moving (trust 3 opens it).
	OnQuestCompleted.Broadcast(Spec.QuestId, Save->GetFarTrust(), ScripPaid);
}

bool AEchoQuestDirector::AdvanceStageInternal(FName BeatId, bool bReportBeat)
{
	if (ActiveQuestId.IsNone())
	{
		return false;
	}
	const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(ActiveQuestId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	// The beat must belong to the active quest's chain, and every
	// beat before it must already be complete — that is what
	// "the current stage beat" means once the beat may already
	// be marked (NotifyBeatCompleted runs after the other
	// director marked it; AdvanceStage runs before it is marked).
	// A beat completed out of order, or from another quest's
	// chain, advances nothing.
	int32 BeatIndex = -1;
	for (int32 Index = 0; Index < Spec->StageBeats.Num(); ++Index)
	{
		if (Spec->StageBeats[Index].BeatId == BeatId)
		{
			BeatIndex = Index;
			break;
		}
	}
	if (BeatIndex < 0)
	{
		// Silent on the notify path: OnBeatCompleted forwards
		// EVERY beat here (P02, B12, ...), and most of them
		// belong to no quest chain at all.
		return false;
	}
	for (int32 Index = 0; Index < BeatIndex; ++Index)
	{
		if (!Save->CompletedBeats.Contains(Spec->StageBeats[Index].BeatId))
		{
			if (bReportBeat)
			{
				UE_LOG(LogTemp, Warning,
					TEXT("AEchoQuestDirector: beat '%s' is not the current stage of quest '%s' (an earlier stage is still open)."),
					*BeatId.ToString(), *ActiveQuestId.ToString());
			}
			return false;
		}
	}
	if (bReportBeat)
	{
		if (Save->CompletedBeats.Contains(BeatId))
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoQuestDirector: beat '%s' is already complete — cannot advance quest '%s' on it again."),
				*BeatId.ToString(), *ActiveQuestId.ToString());
			return false;
		}
		// quest_runtime._complete: complete_beat first, then the
		// next beat — or the quest, when the chain is finished.
		// The report marks the beat on the save and fires the
		// autosave check (ECHO-CODE-21/22). The nested
		// NotifyBeatCompleted this triggers (the game mode
		// forwards every completed beat here) is skipped via
		// bReportingBeat — the broadcast and finish check below
		// are the ones that count, exactly once.
		bReportingBeat = true;
		ReportBeatCompleted(BeatId);
		bReportingBeat = false;
	}
	else if (!Save->CompletedBeats.Contains(BeatId))
	{
		// Notify path, and the beat was never actually completed
		// (a stale forward) — nothing to do, silently.
		return false;
	}
	OnQuestStageAdvanced.Broadcast(ActiveQuestId, BeatId);
	// The chain is finished when every stage beat is now
	// complete (GetStageIndexFromSave reads the live save, so
	// it sees the beat this call just marked).
	if (GetStageIndexFromSave(*Spec) < 0)
	{
		FinishQuest(*Spec);
	}
	return true;
}

void AEchoQuestDirector::AutoActivate()
{
	for (const FName& QuestId : GetAvailableQuests())
	{
		if (AcceptQuest(QuestId))
		{
			return;
		}
	}
}

void AEchoQuestDirector::ReportBeatCompleted(FName BeatId) const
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
