// Collectibles journal viewer — implementation.

#include "EchoCollectiblesJournal.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"

void UEchoCollectiblesJournal::Initialize(AEchoGameMode* InGameMode)
{
	GameMode = InGameMode;
}

TArray<FEchoCollectibleRow> UEchoCollectiblesJournal::GetCollectibleRows() const
{
	TArray<FEchoCollectibleRow> Rows;
	if (!GameMode)
	{
		return Rows;
	}
	// menus.py journal_pages order (FEchoCollectiblesData::
	// GetCollectibleOrder) — the Echoes tab, then the Ledger
	// tab sorted by state, then the journals tab, then the
	// field notes, then the conversations tab. The viewer never
	// re-sorts: a tab filtered by type reads exactly as the
	// Python tab does.
	for (const FName& CollectibleId : FEchoCollectiblesData::GetCollectibleOrder())
	{
		if (const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId))
		{
			Rows.Add(BuildRow(*Spec));
		}
	}
	return Rows;
}

TArray<FEchoCollectibleRow> UEchoCollectiblesJournal::GetCollectibleRowsForType(EEchoCollectibleType Type) const
{
	TArray<FEchoCollectibleRow> Rows;
	if (!GameMode)
	{
		return Rows;
	}
	for (const FEchoCollectibleRow& Row : GetCollectibleRows())
	{
		if (Row.Type == Type)
		{
			Rows.Add(Row);
		}
	}
	return Rows;
}

TArray<FEchoCollectibleRow> UEchoCollectiblesJournal::GetCollectibleRowsForFound(bool bFound) const
{
	TArray<FEchoCollectibleRow> Rows;
	if (!GameMode)
	{
		return Rows;
	}
	for (const FEchoCollectibleRow& Row : GetCollectibleRows())
	{
		if (Row.bFound == bFound)
		{
			Rows.Add(Row);
		}
	}
	return Rows;
}

TArray<FEchoCollectibleRow> UEchoCollectiblesJournal::GetCollectibleRowsFiltered(EEchoCollectibleTypeFilter TypeFilter, EEchoCollectibleFoundFilter FoundFilter) const
{
	TArray<FEchoCollectibleRow> Rows;
	if (!GameMode)
	{
		return Rows;
	}
	// The filters map 1:1 onto the row's Type / bFound. The
	// filter values are resolved once, before the loop — an
	// invalid filter logs once and matches nothing, instead of
	// logging once per row. (The quest journal's
	// GetJournalRowsFiltered uses the same shape for its status
	// switch.)
	EEchoCollectibleType WantedType = EEchoCollectibleType::Echo;
	bool bFilterByType = false;
	switch (TypeFilter)
	{
	case EEchoCollectibleTypeFilter::All:
		break;
	case EEchoCollectibleTypeFilter::Echo:
		WantedType = EEchoCollectibleType::Echo;
		bFilterByType = true;
		break;
	case EEchoCollectibleTypeFilter::Ledger:
		WantedType = EEchoCollectibleType::Ledger;
		bFilterByType = true;
		break;
	case EEchoCollectibleTypeFilter::Journal:
		WantedType = EEchoCollectibleType::Journal;
		bFilterByType = true;
		break;
	case EEchoCollectibleTypeFilter::FieldNote:
		WantedType = EEchoCollectibleType::FieldNote;
		bFilterByType = true;
		break;
	case EEchoCollectibleTypeFilter::Conversation:
		WantedType = EEchoCollectibleType::Conversation;
		bFilterByType = true;
		break;
	default:
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectiblesJournal: unknown type filter %d — matching nothing."),
			static_cast<int32>(TypeFilter));
		return Rows;
	}
	bool bWantedFound = false;
	bool bFilterByFound = false;
	switch (FoundFilter)
	{
	case EEchoCollectibleFoundFilter::All:
		break;
	case EEchoCollectibleFoundFilter::Found:
		bWantedFound = true;
		bFilterByFound = true;
		break;
	case EEchoCollectibleFoundFilter::NotFound:
		bWantedFound = false;
		bFilterByFound = true;
		break;
	default:
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectiblesJournal: unknown found filter %d — matching nothing."),
			static_cast<int32>(FoundFilter));
		return Rows;
	}
	for (const FEchoCollectibleRow& Row : GetCollectibleRows())
	{
		if (bFilterByType && Row.Type != WantedType)
		{
			continue;
		}
		if (bFilterByFound && Row.bFound != bWantedFound)
		{
			continue;
		}
		Rows.Add(Row);
	}
	return Rows;
}

FEchoCollectibleRow UEchoCollectiblesJournal::GetCollectibleRow(FName CollectibleId) const
{
	FEchoCollectibleRow Empty;
	if (!GameMode)
	{
		return Empty;
	}
	if (const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId))
	{
		return BuildRow(*Spec);
	}
	return Empty;
}

TArray<EEchoCollectibleType> UEchoCollectiblesJournal::GetCollectibleTypes() const
{
	// Tab order (menus.py journal_pages): Echoes, Ledger,
	// journals, field notes, conversations. Pure table data —
	// no game mode or save is needed to name the tabs.
	return {
		EEchoCollectibleType::Echo,
		EEchoCollectibleType::Ledger,
		EEchoCollectibleType::Journal,
		EEchoCollectibleType::FieldNote,
		EEchoCollectibleType::Conversation
	};
}

TArray<FEchoErasedCollectibleRow> UEchoCollectiblesJournal::GetErasedRows() const
{
	TArray<FEchoErasedCollectibleRow> Rows;
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Rows;
	}
	// ErasedLog order — the order the entries died (menus.py
	// journal_pages' Erased page, hud.py erased_page). The log
	// dedupes by id (the game_state.py rule), but a defensive
	// check keeps a doubled entry from doubling the row — the
	// same guard the quest journal keeps on its erased list.
	// The log holds quests AND conversations (a conversation
	// goes in when its state is erased — collectibles.py
	// header), and this tab shows both bare: an id + the
	// states the world moved between.
	TSet<FName> Seen;
	for (const FEchoErasedEntry& Entry : Save->ErasedLog)
	{
		if (Seen.Contains(Entry.QuestId))
		{
			continue;
		}
		Seen.Add(Entry.QuestId);
		FEchoErasedCollectibleRow Row;
		Row.CollectibleId = Entry.QuestId;
		Row.FromState = Entry.FromState;
		Row.ToState = Entry.ToState;
		Rows.Add(Row);
	}
	return Rows;
}

int32 UEchoCollectiblesJournal::GetTotalCollectibleCount() const
{
	return FEchoCollectiblesData::GetCollectibleOrder().Num();
}

int32 UEchoCollectiblesJournal::GetTotalCountForType(EEchoCollectibleType Type) const
{
	// Pure table data — counted off the specs, not the rows,
	// so the count is right even while unbound (no game mode,
	// no save).
	int32 Count = 0;
	for (const FName& CollectibleId : FEchoCollectiblesData::GetCollectibleOrder())
	{
		if (const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId))
		{
			if (Spec->Type == Type)
			{
				++Count;
			}
		}
	}
	return Count;
}

int32 UEchoCollectiblesJournal::GetFoundCount() const
{
	return GetCollectibleRowsForFound(true).Num();
}

int32 UEchoCollectiblesJournal::GetFoundCountForType(EEchoCollectibleType Type) const
{
	int32 Count = 0;
	for (const FEchoCollectibleRow& Row : GetCollectibleRowsForType(Type))
	{
		if (Row.bFound)
		{
			++Count;
		}
	}
	return Count;
}

bool UEchoCollectiblesJournal::IsCollectibleUnlocked(FName CollectibleId) const
{
	if (const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId))
	{
		return IsSpecUnlocked(FindSaveGame(), *Spec);
	}
	return false;
}

bool UEchoCollectiblesJournal::IsCollectibleAvailableNow(FName CollectibleId) const
{
	if (const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId))
	{
		return IsSpecAvailableNow(FindSaveGame(), *Spec);
	}
	return false;
}

void UEchoCollectiblesJournal::NotifyCollectibleFound(FName CollectibleId)
{
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectiblesJournal: cannot announce unknown collectible '%s'."),
			*CollectibleId.ToString());
		return;
	}
	// The awarding code records the flag first, then calls
	// this — a save that is loaded but does not yet carry the
	// flag means the call came in the wrong order, and the
	// widget would re-read the entry as not-found. No save
	// loaded (the template game mode) skips the check: there
	// is no flag to read, and the broadcast is still useful.
	UEchoSaveGame* Save = FindSaveGame();
	if (Save && !Save->Flags.Contains(Spec->FoundFlag))
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectiblesJournal: '%s' was announced before its flag '%s' was recorded on the save — record the flag first."),
			*CollectibleId.ToString(), *Spec->FoundFlag.ToString());
	}
	OnCollectibleFound.Broadcast(CollectibleId, Spec->Type);
}

UEchoSaveGame* UEchoCollectiblesJournal::FindSaveGame() const
{
	if (!GameMode)
	{
		return nullptr;
	}
	return GameMode->CurrentSave;
}

FEchoCollectibleRow UEchoCollectiblesJournal::BuildRow(const FEchoCollectibleSpec& Spec) const
{
	FEchoCollectibleRow Row;
	Row.CollectibleId = Spec.CollectibleId;
	Row.Type = Spec.Type;
	Row.Title = Spec.Title;
	Row.Text = Spec.Text;
	Row.Map = Spec.Map;
	Row.VisibleStates = Spec.VisibleStates;
	Row.Unlock = Spec.Unlock;
	Row.UnlockBeat = Spec.UnlockBeat;
	Row.Companion = Spec.Companion;
	Row.ExpiresState = Spec.ExpiresState;
	Row.Lines = Spec.Lines;

	// The found state, the lock, and the availability all come
	// off the save — with no game mode bound BuildRow is never
	// called (every caller checks first), but the guard keeps
	// the row honest if that ever changes: no save means
	// not-found, locked, unavailable.
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return Row;
	}
	// Found: the save carries the spec's FoundFlag — except a
	// Ledger page, which also reads as found when its state IS
	// the current timeline state (menus.py journal_pages: the
	// current state's page is always readable, so it reads as
	// found even before it is read).
	Row.bFound = Save->Flags.Contains(Spec.FoundFlag);
	if (!Row.bFound && Spec.Type == EEchoCollectibleType::Ledger)
	{
		Row.bFound = FEchoTimelineData::StateToString(Save->TimelineState) == Spec.CollectibleId.ToString();
	}
	Row.bUnlocked = IsSpecUnlocked(Save, Spec);
	Row.bAvailableNow = IsSpecAvailableNow(Save, Spec);
	return Row;
}

bool UEchoCollectiblesJournal::IsSpecUnlocked(const UEchoSaveGame* Save, const FEchoCollectibleSpec& Spec)
{
	// Echoes, Ledger pages and conversations have no lock —
	// an Echo is gated by visibility (its states), a Ledger
	// page by its state, a conversation by its states and
	// expiry — so they always read unlocked. The lock lives
	// only on journals and field notes.
	if (!Save)
	{
		return false;
	}
	if (Spec.Type == EEchoCollectibleType::FieldNote)
	{
		// systems_deep JOURNAL_DEEP: unlocked when its
		// unlock_beat is in CompletedBeats.
		return Save->CompletedBeats.Contains(Spec.UnlockBeat);
	}
	if (Spec.Type != EEchoCollectibleType::Journal)
	{
		return true;
	}
	// A journal's lock depends on which read function owns it
	// (collectibles.py): the Rivers journals and the hub /
	// Josh / detail4 field notes are read by read_journal
	// (flag "journal_<id>"); the anchor notes are read by
	// read_anchor_note and the historic notes by
	// read_historic_note (flag "note_<id>"). The FoundFlag
	// prefix is the discriminator — the same split the Python
	// read functions make.
	const FString FlagPrefix = Spec.FoundFlag.ToString().Left(5);
	if (FlagPrefix == TEXT("note_"))
	{
		const FString UnlockLower = Spec.Unlock.ToString().ToLower();
		if (Spec.Unlock.ToString().StartsWith(TEXT("A")))
		{
			// Anchor note (read_anchor_note): locked until its
			// anchor is complete — open alone does not unlock
			// it, unlike a Rivers journal on the same anchor.
			return Save->Flags.Contains(FName(*FString::Printf(TEXT("anchor_%s_complete"), *UnlockLower)));
		}
		// Historic note (read_historic_note): locked until its
		// quest completes (flag historic_<chapter>_complete).
		return Save->Flags.Contains(FName(*FString::Printf(TEXT("historic_%s_complete"), *UnlockLower)));
	}
	// read_journal: A1 needs Trial 1 complete; any other A*
	// anchor needs the anchor open OR complete; anything else
	// is a chapter, and needs the chapter reached.
	const FString UnlockText = Spec.Unlock.ToString();
	if (UnlockText == TEXT("A1"))
	{
		return Save->Flags.Contains(TEXT("trial1_complete"));
	}
	if (UnlockText.StartsWith(TEXT("A")))
	{
		const FString UnlockLower = UnlockText.ToLower();
		return Save->Flags.Contains(FName(*FString::Printf(TEXT("anchor_%s_open"), *UnlockLower)))
			|| Save->Flags.Contains(FName(*FString::Printf(TEXT("anchor_%s_complete"), *UnlockLower)));
	}
	return Save->HasReachedChapter(Spec.Unlock);
}

bool UEchoCollectiblesJournal::IsSpecAvailableNow(const UEchoSaveGame* Save, const FEchoCollectibleSpec& Spec)
{
	if (!Save)
	{
		return false;
	}
	// The current timeline state, as the name the Python
	// directors use ("S0" .. "S5").
	const FName CurrentState(*FEchoTimelineData::StateToString(Save->TimelineState));
	switch (Spec.Type)
	{
	case EEchoCollectibleType::Echo:
		// collectibles.py echo_at: visible on its map in one
		// of its states (Timeline Sight only — the sight
		// itself is the character's, not the journal's, so
		// this is the state half of the rule).
		return Spec.VisibleStates.Contains(CurrentState);
	case EEchoCollectibleType::Ledger:
		// menus.py: the current state's page is always
		// readable.
		return Spec.CollectibleId == CurrentState;
	case EEchoCollectibleType::Journal:
	case EEchoCollectibleType::FieldNote:
		// A journal / field note is available when its lock
		// is open.
		return IsSpecUnlocked(Save, Spec);
	case EEchoCollectibleType::Conversation:
		// collectibles.py conversations_for: the state
		// matches, the entry is not yet talked (a finished
		// conversation is done, not available — the row's
		// bFound already says so, so this checks the state
		// half), and the state has not passed the expiry.
		// ETimelineState is declared in ladder order
		// (S0, S1, S1a, S1b, S2, S2a, S3, S3a, S4, S5), so
		// the "has not passed" check is an integer
		// comparison against TL.ORDER.
		if (!Spec.VisibleStates.Contains(CurrentState))
		{
			return false;
		}
		if (Save->Flags.Contains(Spec.FoundFlag))
		{
			return false;
		}
		return static_cast<int32>(Save->TimelineState) <= static_cast<int32>(FEchoTimelineData::StateFromString(Spec.ExpiresState.ToString()));
	default:
		return false;
	}
}
