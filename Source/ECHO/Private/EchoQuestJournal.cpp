// Quest journal viewer — implementation.

#include "EchoQuestJournal.h"
#include "EchoSaveGame.h"

void UEchoQuestJournal::Initialize(AEchoQuestDirector* Director)
{
	QuestDirector = Director;
}

TArray<FEchoQuestJournalRow> UEchoQuestJournal::GetJournalRows() const
{
	TArray<FEchoQuestJournalRow> Rows;
	if (!QuestDirector)
	{
		return Rows;
	}
	// QUESTS order (FEchoQuestData::GetQuestOrder) — the order
	// quest_runtime.available_quests returns them in, and the
	// order the director's auto-activation walks.
	for (const FName& QuestId : FEchoQuestData::GetQuestOrder())
	{
		if (const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId))
		{
			Rows.Add(BuildRow(*Spec));
		}
	}
	return Rows;
}

TArray<FEchoQuestJournalRow> UEchoQuestJournal::GetJournalRowsForChain(FName Chain) const
{
	TArray<FEchoQuestJournalRow> Rows;
	if (!QuestDirector || Chain.IsNone())
	{
		return Rows;
	}
	for (const FEchoQuestJournalRow& Row : GetJournalRows())
	{
		if (Row.Chain == Chain)
		{
			Rows.Add(Row);
		}
	}
	return Rows;
}

TArray<FEchoQuestJournalRow> UEchoQuestJournal::GetJournalRowsForStatus(EEchoQuestStatus Status) const
{
	TArray<FEchoQuestJournalRow> Rows;
	if (!QuestDirector)
	{
		return Rows;
	}
	for (const FEchoQuestJournalRow& Row : GetJournalRows())
	{
		if (Row.Status == Status)
		{
			Rows.Add(Row);
		}
	}
	return Rows;
}

TArray<FEchoQuestJournalRow> UEchoQuestJournal::GetJournalRowsFiltered(FName ChainFilter, EEchoQuestJournalStatusFilter StatusFilter) const
{
	TArray<FEchoQuestJournalRow> Rows;
	if (!QuestDirector)
	{
		return Rows;
	}
	// The filter's All maps to no status check; every other
	// filter value maps 1:1 onto the director's status. The
	// switch is exhaustive over the filter enum — a new filter
	// value that lands here with no case reads Unavailable, and
	// the log says so, instead of silently matching everything.
	EEchoQuestStatus WantedStatus = EEchoQuestStatus::Unavailable;
	bool bFilterByStatus = false;
	switch (StatusFilter)
	{
	case EEchoQuestJournalStatusFilter::All:
		break;
	case EEchoQuestJournalStatusFilter::Available:
		WantedStatus = EEchoQuestStatus::Available;
		bFilterByStatus = true;
		break;
	case EEchoQuestJournalStatusFilter::Active:
		WantedStatus = EEchoQuestStatus::Active;
		bFilterByStatus = true;
		break;
	case EEchoQuestJournalStatusFilter::Done:
		WantedStatus = EEchoQuestStatus::Done;
		bFilterByStatus = true;
		break;
	case EEchoQuestJournalStatusFilter::Erased:
		WantedStatus = EEchoQuestStatus::Erased;
		bFilterByStatus = true;
		break;
	case EEchoQuestJournalStatusFilter::Unavailable:
		WantedStatus = EEchoQuestStatus::Unavailable;
		bFilterByStatus = true;
		break;
	default:
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoQuestJournal: unknown status filter %d — reading as Unavailable."),
			static_cast<int32>(StatusFilter));
		WantedStatus = EEchoQuestStatus::Unavailable;
		bFilterByStatus = true;
		break;
	}
	for (const FEchoQuestJournalRow& Row : GetJournalRows())
	{
		if (!ChainFilter.IsNone() && Row.Chain != ChainFilter)
		{
			continue;
		}
		if (bFilterByStatus && Row.Status != WantedStatus)
		{
			continue;
		}
		Rows.Add(Row);
	}
	return Rows;
}

TArray<FEchoQuestJournalRow> UEchoQuestJournal::GetErasedQuestRows() const
{
	TArray<FEchoQuestJournalRow> Rows;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Rows;
	}
	// ErasedLog order — the order the quests died (menus.py
	// journal_pages' Erased page). The log dedupes by quest id
	// (the game_state.py rule), but a defensive check keeps a
	// doubled entry from doubling the row.
	TSet<FName> Seen;
	for (const FEchoErasedEntry& Entry : Save->ErasedLog)
	{
		if (Seen.Contains(Entry.QuestId))
		{
			continue;
		}
		Seen.Add(Entry.QuestId);
		if (const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(Entry.QuestId))
		{
			Rows.Add(BuildRow(*Spec));
		}
	}
	return Rows;
}

FEchoQuestJournalRow UEchoQuestJournal::GetQuestRow(FName QuestId) const
{
	FEchoQuestJournalRow Empty;
	if (!QuestDirector)
	{
		return Empty;
	}
	if (const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId))
	{
		return BuildRow(*Spec);
	}
	return Empty;
}

TArray<FName> UEchoQuestJournal::GetQuestChains() const
{
	TArray<FName> Chains;
	// First-appearance order in the table: "Side Labs", "FAR",
	// "World", "Historic". Pure table data — no director or save
	// is needed to name the chains.
	for (const FName& QuestId : FEchoQuestData::GetQuestOrder())
	{
		if (const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId))
		{
			if (!Chains.Contains(Spec->Chain))
			{
				Chains.Add(Spec->Chain);
			}
		}
	}
	return Chains;
}

int32 UEchoQuestJournal::GetScripBalance() const
{
	UEchoSaveGame* Save = FindSaveGame();
	return Save ? Save->Scrip : 0;
}

int32 UEchoQuestJournal::GetFarTrust() const
{
	UEchoSaveGame* Save = FindSaveGame();
	return Save ? Save->GetFarTrust() : 0;
}

int32 UEchoQuestJournal::GetTotalQuestCount() const
{
	return FEchoQuestData::GetQuestOrder().Num();
}

int32 UEchoQuestJournal::GetQuestCountForStatus(EEchoQuestStatus Status) const
{
	return GetJournalRowsForStatus(Status).Num();
}

int32 UEchoQuestJournal::GetQuestCountForChain(FName Chain) const
{
	// Pure table data — counted off the specs, not the rows, so
	// the count is right even while unbound (no director, no
	// save). NAME_None matches no chain.
	int32 Count = 0;
	if (Chain.IsNone())
	{
		return Count;
	}
	for (const FName& QuestId : FEchoQuestData::GetQuestOrder())
	{
		if (const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId))
		{
			if (Spec->Chain == Chain)
			{
				++Count;
			}
		}
	}
	return Count;
}

int32 UEchoQuestJournal::GetTrustForQuest(FName QuestId) const
{
	if (const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId))
	{
		return GetTrustOnCompletion(*Spec);
	}
	return 0;
}

UEchoSaveGame* UEchoQuestJournal::FindSaveGame() const
{
	if (!QuestDirector)
	{
		return nullptr;
	}
	return QuestDirector->GetSaveGame();
}

FEchoQuestJournalRow UEchoQuestJournal::BuildRow(const FEchoQuestSpec& Spec) const
{
	FEchoQuestJournalRow Row;
	Row.QuestId = Spec.QuestId;
	Row.Chain = Spec.Chain;
	Row.Name = Spec.Name;
	Row.Giver = Spec.Giver;
	Row.Summary = Spec.Summary;
	Row.Objectives = Spec.Objectives;
	Row.Reward = Spec.Reward;
	Row.ExpiresNote = Spec.ExpiresNote;
	Row.ScripPayout = Spec.ScripPayout;
	Row.TrustOnCompletion = GetTrustOnCompletion(Spec);
	Row.TotalStages = Spec.StageBeats.Num();

	// The status and the stage come from the director — this
	// class never derives either itself. With no director bound
	// BuildRow is never called (every caller checks first), but
	// the guard keeps the row honest if that ever changes.
	if (!QuestDirector)
	{
		return Row;
	}
	Row.Status = QuestDirector->GetQuestStatus(Spec.QuestId);
	const int32 StageIndex = QuestDirector->GetQuestStageIndex(Spec.QuestId);
	Row.CurrentStageIndex = StageIndex;
	if (StageIndex >= 0 && StageIndex < Spec.StageBeats.Num())
	{
		Row.CurrentStageBeat = Spec.StageBeats[StageIndex].BeatId;
		Row.CurrentStageObjective = Spec.StageBeats[StageIndex].Objective;
	}

	// Per-stage done flags: direct CompletedBeats lookups on
	// the save. With no save loaded every stage reads not-done
	// and the current stage reads -1 (the director's
	// GetQuestStageIndex returns -1 with no save).
	UEchoSaveGame* Save = FindSaveGame();
	for (const FEchoQuestStageBeat& StageBeat : Spec.StageBeats)
	{
		FEchoQuestJournalStage Stage;
		Stage.BeatId = StageBeat.BeatId;
		Stage.Objective = StageBeat.Objective;
		Stage.Mechanic = StageBeat.Mechanic;
		Stage.bDone = Save ? Save->CompletedBeats.Contains(StageBeat.BeatId) : false;
		if (Stage.bDone)
		{
			++Row.CompletedStages;
		}
		Row.Stages.Add(Stage);
	}
	return Row;
}

int32 UEchoQuestJournal::GetTrustOnCompletion(const FEchoQuestSpec& Spec)
{
	// quests.py far_trust, per quest: only the FAR and Side
	// Labs chains count, and Q_FAR_RADIO, Q_FAR_CONVOY and
	// Q_FAR_WALL count double. The save's GetFarTrust is the
	// same rule run over QuestsDone — if Python changes a
	// weight, both places must move together.
	if (Spec.Chain != TEXT("FAR") && Spec.Chain != TEXT("Side Labs"))
	{
		return 0;
	}
	static const TSet<FName> DoubleTrustQuests = {
		TEXT("Q_FAR_RADIO"), TEXT("Q_FAR_CONVOY"), TEXT("Q_FAR_WALL")
	};
	return DoubleTrustQuests.Contains(Spec.QuestId) ? 2 : 1;
}
