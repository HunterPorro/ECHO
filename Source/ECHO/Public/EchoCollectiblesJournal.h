// Collectibles journal viewer for ECHO (Unreal 5.8).
//
// ECHO-CODE-37. The C++ collectibles journal viewer — audit 4 and
// the quest journal (code sprint 36) named it as still not in C++:
// the save already carried the found flags for it (collectibles
// are recorded as Flags — "echo_<id>", "ledger_<state>",
// "journal_<id>", "note_<id>", "fieldnote_<id>", "talked_<id>"),
// and menus.py journal_pages already defined the six tabs
// (Echoes / Ledger / Rivers journals / field notes /
// conversations / Erased), but there was no C++ side — no way to
// show the found / not-found state, the per-type counts, or the
// Erased log entries that are conversations. This class is the
// read side of the collectibles system: the full 273-entry list
// with per-entry found state, per-type lists with found / total
// counts, and the Erased log — all read from the generated table
// (FEchoCollectiblesData, the generated 87-Echo / 10-Ledger /
// 88-journal / 6-field-note / 82-conversation table) + the save
// game's Flags, reusing the table's per-entry FoundFlag and the
// Python lock / visibility rules, duplicating neither.
//
// What this class owns:
//   - the journal rows: one FEchoCollectibleRow per collectible,
//     in menus.py journal_pages order (the generated table's
//     GetCollectibleOrder — the Echoes tab, then the Ledger tab
//     sorted by state, then the journals tab, then the field
//     notes, then the conversations tab), built on demand from
//     the spec + the save's Flags. A row is a snapshot: it is
//     rebuilt every time it is read, never cached, so a
//     collectible found after the journal opened shows up the
//     next time the widget re-reads the list.
//   - the filters: by type (Echo / Ledger / Journal / FieldNote
//     / Conversation), by found state, and the combined filter
//     (type + found). The type filter's All lives here, on the
//     viewer that needs it — the data enum is not extended.
//   - the per-type counts: found / total per type, and the
//     totals. The widget's tab badges read these, not a
//     recount of the filtered lists.
//   - the erased list in ErasedLog order: the order the entries
//     died (menus.py journal_pages' Erased page), not table
//     order — the one list whose order differs, because the
//     Erased page is a record of losses, in the order they
//     happened. Unlike the quest journal's erased list (which
//     shows only the erased QUESTS, with the full quest row
//     attached), this one shows the raw log: every entry the
//     log holds, quests AND conversations (a conversation goes
//     in the log when its state is erased — collectibles.py
//     header), as a bare id + from -> to, because a
//     conversation has no quest row to attach.
//   - the lock / availability state per entry (IsCollectible-
//     Unlocked / IsCollectibleAvailableNow), mirroring the
//     Python find / read rules exactly (see the .cpp).
//   - the found announcement: NotifyCollectibleFound, the one
//     call the future collection code makes after it records a
//     collectible's flag on the save. It broadcasts
//     OnCollectibleFound (the id + its type) and nothing else —
//     it never touches the save itself.
//
// What it deliberately does NOT own:
//   - any collectible state change. The journal is read-only:
//     it never adds a flag, never marks a beat, never writes
//     to the save. Finding an Echo, reading a Ledger page or a
//     journal, or finishing a conversation stays with the code
//     that awards it (the interaction component / the directors
//     — no C++ collection path exists yet; the Python
//     directors' find_echo / read_ledger / read_journal /
//     read_historic_note / read_anchor_note /
//     ConversationSession.finish are the awarding code today,
//     and the C++ interaction component will call
//     NotifyCollectibleFound after it sets the flag). The
//     validator enforces the negatives by source inspection.
//   - its own second event system for list changes. The
//     collectible-found announcement IS the journal's one
//     delegate (OnCollectibleFound) — there was no existing C++
//     delegate that covers "a collectible was found" (the game
//     mode's OnBeatCompleted covers beats, and most
//     collectibles are not beats), so this is the first, not a
//     duplicate. The HUD forwards it AND fires
//     OnCollectiblesJournalChanged on it, so the widget
//     re-reads the lists — the same pattern as the quest
//     journal's OnQuestJournalChanged on the quest director's
//     five delegates.
//   - the widget layout itself (WBP_Journal — menus.py's
//     journal-viewer checklist) — a designer / laptop step,
//     like WBP_HUD. The HUD exposes the open / close hook and
//     the filtered lists; the widget binds to those.
//   - the scrip shop spend path: the journal shows no balance
//     (the quest journal already shows the scrip balance the
//     shop would spend from; hub_economy.py: "Data-level only
//     — there is no shop UI").
//
// One deliberate difference from the Python journal: menus.py
// journal_pages returns six separate tab lists (echoes, ledger,
// rivers_journals, field_notes, conversations, erased). This
// viewer returns ONE list in tab order, filtered per type — the
// widget's tabs are filters over the one list, not six lists to
// keep in sync. The order inside each type is the Python tab's
// order, so a tab filtered by type reads exactly as the Python
// tab does.

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectiblesData.h"
#include "EchoTimelineTypes.h"
#include "EchoCollectiblesJournal.generated.h"

class AEchoGameMode;
class UEchoSaveGame;

// One conversation line, as the journal shows it: who says it
// and the line itself. The row carries the lines in order (the
// Python CONVERSATIONS entries carry them as (speaker, text)
// pairs); the row's Text is the lines joined with " / "
// (menus.py journal_pages), so a widget that wants one string
// reads Text and a widget that wants the speakers reads Lines.
USTRUCT(BlueprintType)
struct FEchoCollectibleRow
{
	GENERATED_BODY()

	// Collectible id, e.g. "echo_bodega_menu", "S1" (a Ledger
	// page is keyed by its state), "rivers_journal_1",
	// "fieldnote_market", "dylan_bodega". NAME_None on the
	// empty row GetCollectibleRow returns for an unknown id.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName CollectibleId;

	// Which tab this entry sits on.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	EEchoCollectibleType Type = EEchoCollectibleType::Echo;

	// Display title (menus.py journal_pages builds it: an
	// Echo's name, a Ledger headline, "Rivers' journal —
	// <unlock>" / "Josh's field note — ch. <unlock>" /
	// "Josh's field note — anchor <a>" / "Josh's field note
	// — historic <chapter>", a field note's own title, or
	// "<companion> — <prompt>" for a conversation).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FString Title;

	// Display text: an Echo's description, a Ledger page's
	// body, a journal / note's text, a field note's text, or
	// a conversation's lines joined with " / " (menus.py).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FString Text;

	// True when the save carries this entry's FoundFlag —
	// with the one Ledger exception below. False with no save
	// loaded. The journal never invents a found state: it
	// reads the flag the awarding code recorded.
	//
	// Ledger exception (menus.py journal_pages): a Ledger
	// page is "found" when it has been read (flag
	// ledger_<state>) OR when its state IS the current
	// timeline state — the current state's page is always
	// readable, so it reads as found even before it is read.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	bool bFound = false;

	// True when the entry's lock is open (the journal / field
	// note read rules — see IsCollectibleUnlocked). Echoes,
	// Ledger pages and conversations have no lock and always
	// read true. False with no save loaded.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	bool bUnlocked = false;

	// True when the entry can be found / read / started right
	// now (the visibility rules — see
	// IsCollectibleAvailableNow). False with no save loaded.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	bool bAvailableNow = false;

	// Map the collectible sits on, or NAME_None for a field
	// note (JOURNAL_DEEP carries no map).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName Map;

	// Timeline states the collectible is visible / available
	// in (Echoes: the states it is visible in, Timeline Sight
	// only; conversations: the states it can be started in).
	// Empty for a Ledger page, a journal, or a field note.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	TArray<FName> VisibleStates;

	// What unlocks a journal: the anchor / chapter id ("A1",
	// "A2", "13b", "E", "7", "H1"). NAME_None for every other
	// type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName Unlock;

	// The beat that unlocks a field note (e.g. "J9B.1a").
	// NAME_None for every other type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName UnlockBeat;

	// The companion a conversation walks with ("Dylan",
	// "Charlie", "Ava", "FAR leader"). NAME_None for every
	// other type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName Companion;

	// The state a conversation expires after. NAME_None for
	// every other type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName ExpiresState;

	// A conversation's lines, in order (speaker + text).
	// Empty for every other type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	TArray<FEchoCollectibleLine> Lines;
};

// One Erased-log entry, as the journal's Erased tab shows it:
// the id that died and the states the world moved between.
// Unlike the quest journal's erased rows (full quest rows),
// this is the raw log — a conversation that died has no quest
// row to attach, and menus.py journal_pages' Erased page shows
// the log entries bare ("Lost when the world moved S1 -> S1b").
USTRUCT(BlueprintType)
struct FEchoErasedCollectibleRow
{
	GENERATED_BODY()

	// The id that expired — a quest id (Q_FAR_POSTERS) or a
	// conversation id (hl_conv_dylan_seam).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName CollectibleId;

	// State the world was in when the entry expired, and the
	// state it moved to.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	ETimelineState FromState = ETimelineState::Invalid;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	ETimelineState ToState = ETimelineState::Invalid;
};

// The type filter for the combined journal filter. Mirrors
// EEchoCollectibleType plus All (no filter). The data enum is
// not extended with an All value — the filter's All lives here,
// on the viewer that needs it.
UENUM(BlueprintType)
enum class EEchoCollectibleTypeFilter : uint8
{
	// No type filter — every type.
	All,
	// Objects from erased timelines.
	Echo,
	// The Lakemont Ledger front page for one state.
	Ledger,
	// Rivers' journals / Josh's field notes / anchor notes /
	// historic notes.
	Journal,
	// The systems_deep JOURNAL_DEEP field notes.
	FieldNote,
	// Companion walk-and-talks.
	Conversation
};

// The found filter for the combined journal filter. Mirrors
// the row's bFound plus All (no filter).
UENUM(BlueprintType)
enum class EEchoCollectibleFoundFilter : uint8
{
	// No found filter — found and not-found alike.
	All,
	// Found (the save carries the entry's FoundFlag).
	Found,
	// Not yet found.
	NotFound
};

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCollectibleFound, FName, CollectibleId, EEchoCollectibleType, Type);

UCLASS(BlueprintType)
class ECHO_API UEchoCollectiblesJournal : public UObject
{
	GENERATED_BODY()

public:
	// Bind this journal to its game mode. Called by the game
	// mode in BeginPlay, right after the journal is created
	// (NewObject with the game mode as Outer). The journal
	// reads everything through the game mode — the save
	// (CurrentSave) — so it must be bound before any row is
	// read; every getter returns empty / 0 / false while
	// unbound.
	void Initialize(AEchoGameMode* GameMode);

	// True when Initialize has bound a game mode.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	bool IsBound() const { return GameMode != nullptr; }

	// The game mode this journal reads from, or nullptr while
	// unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	AEchoGameMode* GetGameMode() const { return GameMode; }

	// Every collectible, in menus.py journal_pages order (the
	// generated table's GetCollectibleOrder — the Echoes tab,
	// then the Ledger tab sorted by state, then the journals
	// tab, then the field notes, then the conversations tab).
	// Empty while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	TArray<FEchoCollectibleRow> GetCollectibleRows() const;

	// The collectibles of one type, in table order. Empty
	// while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	TArray<FEchoCollectibleRow> GetCollectibleRowsForType(EEchoCollectibleType Type) const;

	// The found (true) or not-yet-found (false) collectibles,
	// in table order. Empty while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	TArray<FEchoCollectibleRow> GetCollectibleRowsForFound(bool bFound) const;

	// The combined filter: TypeFilter All means any type,
	// FoundFilter All means any found state. Empty while
	// unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	TArray<FEchoCollectibleRow> GetCollectibleRowsFiltered(EEchoCollectibleTypeFilter TypeFilter, EEchoCollectibleFoundFilter FoundFilter) const;

	// One collectible's row, or the empty row (CollectibleId
	// NAME_None) for an unknown id. Empty while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	FEchoCollectibleRow GetCollectibleRow(FName CollectibleId) const;

	// The five types, in tab order (Echo, Ledger, Journal,
	// FieldNote, Conversation). Pure table data — returned
	// even while unbound, since no save is needed to name
	// the tabs.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	TArray<EEchoCollectibleType> GetCollectibleTypes() const;

	// The erased entries, in ErasedLog order — the order they
	// died (menus.py journal_pages' Erased page) — not table
	// order. The one list whose order differs, because the
	// Erased page is a record of losses, in the order they
	// happened. Empty while unbound, or when nothing is
	// erased. Quests AND conversations: the log holds both,
	// and this tab shows both bare (id + from -> to).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	TArray<FEchoErasedCollectibleRow> GetErasedRows() const;

	// How many collectibles the table holds (273). Pure table
	// data — returned even while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	int32 GetTotalCollectibleCount() const;

	// How many collectibles are of one type. Pure table data
	// — returned even while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	int32 GetTotalCountForType(EEchoCollectibleType Type) const;

	// How many collectibles are found right now. 0 while
	// unbound, or with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	int32 GetFoundCount() const;

	// How many collectibles of one type are found right now.
	// 0 while unbound, or with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	int32 GetFoundCountForType(EEchoCollectibleType Type) const;

	// True when the entry's lock is open (the journal / field
	// note read rules — collectibles.py read_journal /
	// read_historic_note / read_anchor_note and systems_deep
	// JOURNAL_DEEP's unlock_beat). Echoes, Ledger pages and
	// conversations have no lock and always read true. False
	// for an unknown id, while unbound, or with no save
	// loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	bool IsCollectibleUnlocked(FName CollectibleId) const;

	// True when the entry can be found / read / started right
	// now (collectibles.py echo_at / conversations_for and
	// the read rules): an Echo visible in the current state,
	// a Ledger page for the current state, an unlocked journal
	// / field note, a conversation whose state matches and
	// has not passed its expiry. False for an unknown id,
	// while unbound, or with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Collectible")
	bool IsCollectibleAvailableNow(FName CollectibleId) const;

	// Announce that a collectible was found. Call AFTER the
	// awarding code records the collectible's flag on the save
	// — this method never touches the save itself (the
	// journal is read-only). No C++ collection path calls it
	// yet: the Python directors' find_echo / read_ledger /
	// read_journal / read_historic_note / read_anchor_note /
	// ConversationSession.finish are the awarding code today,
	// and the C++ interaction component will call this after
	// it sets the flag. Unknown id: a warning, no broadcast.
	// A save that is loaded but does NOT yet carry the flag:
	// a warning too — the flag must be recorded first, or the
	// widget re-reads the entry as not-found.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Collectible")
	void NotifyCollectibleFound(FName CollectibleId);

	// Fired when a collectible is found (NotifyCollectible-
	// Found): the collectible id and its type. The HUD
	// forwards this as its own OnCollectibleFound event and
	// fires OnCollectiblesJournalChanged on it, so the widget
	// re-reads the lists. There was no existing C++ delegate
	// that covers "a collectible was found" (the game mode's
	// OnBeatCompleted covers beats, and most collectibles are
	// not beats) — this is the first, not a duplicate.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Collectible")
	FOnCollectibleFound OnCollectibleFound;

private:
	// The game mode this journal reads from. A UPROPERTY so
	// the garbage collector keeps the journal's owner link
	// alive with the game mode that created it (NewObject
	// with the game mode as Outer, in the game mode's
	// BeginPlay).
	UPROPERTY()
	TObjectPtr<AEchoGameMode> GameMode = nullptr;

	// The game mode's current save, or nullptr with no game
	// mode bound or no save loaded (the game mode always has
	// one after its BeginPlay — a fresh game when no slot
	// exists — so null here means the journal is unbound or
	// the level runs the template game mode).
	UEchoSaveGame* FindSaveGame() const;

	// Build one collectible's row from its spec: the display
	// fields off the spec, the found state off the save's
	// Flags (plus the Ledger current-state rule), the lock
	// and availability off the Python rules. Unknown id is
	// never passed in — callers check FindCollectible first.
	FEchoCollectibleRow BuildRow(const FEchoCollectibleSpec& Spec) const;

	// The lock rule for one spec, given the save (null save
	// reads locked — the rules need Flags / CompletedBeats /
	// the chapter). Static so IsCollectibleUnlocked and
	// BuildRow share the one rule — and so the rule lives in
	// exactly one place on this class.
	static bool IsSpecUnlocked(const UEchoSaveGame* Save, const FEchoCollectibleSpec& Spec);

	// The availability rule for one spec, given the save (null
	// save reads unavailable). Static, for the same reason as
	// IsSpecUnlocked.
	static bool IsSpecAvailableNow(const UEchoSaveGame* Save, const FEchoCollectibleSpec& Spec);
};
