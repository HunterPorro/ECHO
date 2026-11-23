// Collectibles data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_collectibles_data.py
// The Python directors are the source of truth
// (collectibles.py — the Echoes, the Ledger pages, the Rivers
// journals and Josh's field notes, the historic / anchor notes,
// and the companion walk-and-talks — plus systems_deep.py
// JOURNAL_DEEP, the sixth field-note section, and hub_life.py,
// whose lists are merged into collectibles.py at import time —
// 87 Echoes, 10 Ledger pages, 88 journals / notes, 6 field
// notes, 82 conversations: 273 collectibles). This file mirrors
// every collectible, so the C++ collectibles journal (code
// sprint 37) reads the same entries the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on USTRUCT
// aggregate rules.
//
// The table order is menus.py journal_pages order: the Echoes
// tab, then the Ledger tab (sorted by state), then the journals
// tab (Rivers' journals, then Josh's field notes, then the
// anchor notes, then the historic notes), then the systems_deep
// field notes, then the conversations tab. The journal viewer
// filters that order per type; it never re-sorts.
//
// FoundFlag is stored per entry because the Python flag rule
// is NOT one rule: an Echo records "echo_<id>" (the id already
// starts with "echo_", so the flag is "echo_echo_bodega_menu"),
// a Ledger page records "ledger_<state>", a Rivers journal or
// a hub / Josh field note records "journal_<id>", an anchor or
// historic note records "note_<id>", a systems_deep field note
// records its own "fieldnote_<id>" flag, and a conversation
// records "talked_<id>". The journal reads FoundFlag straight
// off the spec — it never re-derives a flag, so it can never
// get one of the six rules wrong.

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectiblesData.generated.h"

// The five collectible kinds (menus.py journal_pages tabs).
// FieldNote is the systems_deep JOURNAL_DEEP section — the
// sixth tab — kept apart from Journal (the Rivers journals +
// Josh's field notes + anchor / historic notes) because its
// found flag ("fieldnote_<id>") and its unlock (a beat id, not
// an anchor / chapter) follow different rules.
UENUM(BlueprintType)
enum class EEchoCollectibleType : uint8
{
	// Objects from erased timelines, visible only with
	// Timeline Sight (collectibles.py ECHOES + the hub /
	// deepen4 / historic / detail4 lists).
	Echo,
	// The Lakemont Ledger front page for one timeline state
	// (collectibles.py LEDGER_PAGES).
	Ledger,
	// Rivers' journals, Josh's field notes, the anchor notes
	// and the historic notes (collectibles.py JOURNALS +
	// HUB_JOURNALS + HUB2–HUB6_JOURNALS + JOSH6_JOURNALS +
	// DETAIL4_JOURNALS + ANCHOR_NOTES + HISTORIC_NOTES).
	Journal,
	// The systems_deep JOURNAL_DEEP field notes (unlock on a
	// beat, flag "fieldnote_<id>").
	FieldNote,
	// Companion walk-and-talks (collectibles.py
	// CONVERSATIONS, merged at import time).
	Conversation
};

// One line of a conversation (collectibles.py CONVERSATIONS
// entries carry lines as (speaker, text) pairs). The journal
// row carries the lines in order, plus the joined Text on the
// spec (menus.py joins the line texts with " / ").
USTRUCT(BlueprintType)
struct FEchoCollectibleLine
{
	GENERATED_BODY()

	// Who says it ("Dylan", "Charlie", "Ava", "FAR leader",
	// or "Josh").
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FString Speaker;

	// The line itself.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FString Text;
};

// One collectible (one entry of one menus.py journal tab).
USTRUCT(BlueprintType)
struct FEchoCollectibleSpec
{
	GENERATED_BODY()

	// Collectible id, e.g. "echo_bodega_menu", "S1" (a Ledger
	// page is keyed by its state), "rivers_journal_1",
	// "fieldnote_market", "dylan_bodega".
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

	// The exact save flag that records this collectible as
	// found (collectibles.py find_echo / read_ledger /
	// read_journal / read_historic_note / read_anchor_note /
	// ConversationSession.finish, systems_deep JOURNAL_DEEP):
	// "echo_<id>" for an Echo, "ledger_<state>" for a Ledger
	// page, "journal_<id>" for a Rivers journal or a hub /
	// Josh field note, "note_<id>" for an anchor or historic
	// note, "fieldnote_<id>" for a field note, "talked_<id>"
	// for a conversation. The journal reads this flag — it
	// never re-derives one.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName FoundFlag;

	// Map the collectible sits on (collectibles.py centre
	// maps), or NAME_None for a field note (JOURNAL_DEEP
	// carries no map).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName Map;

	// Timeline states the collectible is visible / available
	// in (Echoes: the states it is visible in, Timeline Sight
	// only; conversations: the states it can be started in).
	// Empty for a Ledger page (keyed by its own state), a
	// journal, or a field note.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	TArray<FName> VisibleStates;

	// What unlocks a journal: the anchor / chapter id
	// ("A1", "A2", "13b", "E", "7", "H1" for a historic
	// note's chapter). Empty for every other type — a
	// Ledger page is keyed by its state, a field note
	// unlocks on UnlockBeat, an Echo / conversation is
	// gated by VisibleStates instead.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName Unlock;

	// The beat that unlocks a field note (systems_deep
	// JOURNAL_DEEP "unlock_beat", e.g. "J9B.1a"). Empty for
	// every other type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName UnlockBeat;

	// The companion a conversation walks with ("Dylan",
	// "Charlie", "Ava", "FAR leader"). Empty for every other
	// type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName Companion;

	// The state a conversation expires after
	// (collectibles.py conversations_for: a conversation is
	// gone once the world moves past this state). Empty for
	// every other type.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	FName ExpiresState;

	// A conversation's lines, in order (speaker + text).
	// Empty for every other type — the display Text on the
	// spec already carries the joined lines.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
	TArray<FEchoCollectibleLine> Lines;
};

// Static access to the generated collectibles table.
struct FEchoCollectiblesData
{
	// All 273 collectibles, keyed by collectible id.
	static const TMap<FName, FEchoCollectibleSpec>& GetCollectibles();

	// Collectible ids in menus.py journal_pages order (the
	// Echoes tab, then the Ledger tab sorted by state, then
	// the journals tab, then the field notes, then the
	// conversations tab). The journal viewer walks this order
	// — it never re-sorts — so the C++ tabs read in exactly
	// the order the Python journal shows them.
	static const TArray<FName>& GetCollectibleOrder();

	// One collectible spec, or nullptr when the id is unknown.
	static const FEchoCollectibleSpec* FindCollectible(FName CollectibleId);

private:
	// Builder for the table above (plain member assignment).
	static TMap<FName, FEchoCollectibleSpec> BuildCollectibles();
};
