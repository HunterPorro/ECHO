// The C++ collection path — implementation.

#include "EchoCollectibleAward.h"
#include "EchoCollectibleAwardData.h"
#include "EchoCollectiblesData.h"
#include "EchoCollectiblesJournal.h"
#include "EchoGameMode.h"
#include "EchoSaveGame.h"

void UEchoCollectibleAward::Initialize(AEchoGameMode* InGameMode)
{
	GameMode = InGameMode;
}

bool UEchoCollectibleAward::AwardCollectible(FName CollectibleId)
{
	// Unknown id: nothing to award, and the table is the
	// arbiter — an id the generator never wrote is not a
	// collectible, however much it looks like one (the three
	// BEAT_EFFECTS orphan flags — echo_chicago_photo,
	// echo_medici_coin, echo_archimedes_mirror — land here:
	// they are story flags, not collectible ids, and this
	// refuses them instead of inventing a journal entry).
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectibleAward: cannot award unknown collectible '%s'."),
			*CollectibleId.ToString());
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectibleAward: cannot award '%s' — no save is loaded."),
			*CollectibleId.ToString());
		return false;
	}
	UEchoCollectiblesJournal* Journal = FindJournal();
	if (!Journal)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectibleAward: cannot award '%s' — no collectibles journal is bound."),
			*CollectibleId.ToString());
		return false;
	}
	// Idempotency, first — the Python rule in every read
	// function (find_echo / read_ledger / read_journal /
	// read_historic_note / read_anchor_note return
	// "Already found" / "Already read"). The flag is a set
	// add, so recording twice would be harmless on its own;
	// refusing here is what keeps the found event from
	// firing twice, and what keeps a second interact press
	// from looking like a second award. This is a normal
	// refusal (a player pressing Interact on a spent
	// pickup), not an error — a plain log, not a warning.
	if (Save->Flags.Contains(Spec->FoundFlag))
	{
		UE_LOG(LogTemp, Log,
			TEXT("UEchoCollectibleAward: '%s' is already found (flag '%s') — refusing the second award."),
			*CollectibleId.ToString(), *Spec->FoundFlag.ToString());
		return false;
	}
	// The read gate, per type — the Python read functions,
	// in their own order (lock before already-read for
	// journals / notes, already-found before state for
	// Echoes; the already-found check above already ran for
	// every type, so the gate below is the only remaining
	// refusal). The journal's getters are the one
	// implementation of each rule — this class never
	// re-derives a lock, a state, or an expiry.
	//
	// Echo (find_echo): the current timeline state must be
	// in the entry's VisibleStates. The Timeline Sight hold
	// is NOT checked here — find_echo does not check it
	// either; the hold is the actor's visibility rule (the
	// Echo is hidden until Sight is held), and the award
	// enforces the state half only.
	// Ledger (read_ledger): NO gate. read_ledger checks
	// only already-read — any state's page can be read at
	// any time. Deliberately looser than the journal's
	// availability display, which shows a Ledger page as
	// available only in its own state: the award follows
	// the read rule, the display follows the display rule.
	// Journal / FieldNote (read_journal /
	// read_historic_note / read_anchor_note, systems_deep
	// JOURNAL_DEEP): the lock must be open — the anchor /
	// chapter reached, the anchor / historic quest complete
	// for a note, the unlock beat complete for a field note.
	// Conversation (conversations_for + finish): the
	// current state must match and the state must not have
	// passed the expiry. (Not-talked is the already-found
	// check above.)
	bool bGateOpen = true;
	switch (Spec->Type)
	{
	case EEchoCollectibleType::Echo:
	case EEchoCollectibleType::Conversation:
		bGateOpen = Journal->IsCollectibleAvailableNow(CollectibleId);
		break;
	case EEchoCollectibleType::Journal:
	case EEchoCollectibleType::FieldNote:
		bGateOpen = Journal->IsCollectibleUnlocked(CollectibleId);
		break;
	case EEchoCollectibleType::Ledger:
		// read_ledger has no gate — see the comment above.
		bGateOpen = true;
		break;
	default:
		bGateOpen = false;
		break;
	}
	if (!bGateOpen)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCollectibleAward: cannot award '%s' — its read gate is closed (wrong state, locked, or expired)."),
			*CollectibleId.ToString());
		return false;
	}
	// Flag FIRST, announce SECOND. The journal warns when
	// NotifyCollectibleFound runs before the flag is
	// recorded (the widget would re-read the entry as
	// not-found), so the order is load-bearing. This is the
	// only Flags.Add for a collectible in the module — the
	// journal is read-only, and the directors' beat-effect
	// flags (keycard_2010, the three orphan echo_* flags,
	// the Rivers recordings) are story flags, never journal
	// FoundFlags.
	Save->Flags.Add(Spec->FoundFlag);
	Journal->NotifyCollectibleFound(CollectibleId);
	return true;
}

bool UEchoCollectibleAward::AwardCollectibleForBeat(FName BeatId)
{
	// The generated mapping is consulted, never
	// hand-listed: a beat awards a journal collectible
	// exactly when its BEAT_EFFECTS "flag" IS that
	// collectible's FoundFlag. No beat does today — the
	// mapping is empty, so this is a silent false for
	// every beat, including the three orphan-flag beats
	// (A4B.4, H2B.7, H5B.7: their flags are story flags,
	// not FoundFlags, so they are not in the mapping and
	// award nothing here — the directors already set those
	// flags themselves in ApplyBeatEffect). The day Python
	// adds a real beat -> journal link, the regeneration
	// picks it up and this awards it with no C++ edit.
	const FName* Awarded = FEchoCollectibleAwardData::FindAwardedCollectible(BeatId);
	if (!Awarded)
	{
		return false;
	}
	return AwardCollectible(*Awarded);
}

bool UEchoCollectibleAward::IsCollectibleFound(FName CollectibleId) const
{
	UEchoCollectiblesJournal* Journal = FindJournal();
	if (Journal)
	{
		// The journal row's bFound — the same value the
		// widget shows, including the Ledger current-state
		// rule (the current state's page reads found even
		// before it is read). An unknown id reads as the
		// empty row, bFound false.
		return Journal->GetCollectibleRow(CollectibleId).bFound;
	}
	// No journal bound (unbound award path): fall back to
	// the flag itself, without the Ledger display rule.
	const FEchoCollectibleSpec* Spec = FEchoCollectiblesData::FindCollectible(CollectibleId);
	if (!Spec)
	{
		return false;
	}
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return false;
	}
	return Save->Flags.Contains(Spec->FoundFlag);
}

UEchoSaveGame* UEchoCollectibleAward::FindSaveGame() const
{
	if (!GameMode)
	{
		return nullptr;
	}
	return GameMode->CurrentSave;
}

UEchoCollectiblesJournal* UEchoCollectibleAward::FindJournal() const
{
	if (!GameMode)
	{
		return nullptr;
	}
	return GameMode->GetCollectiblesJournal();
}
