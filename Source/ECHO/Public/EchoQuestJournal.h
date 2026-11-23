// Quest journal viewer for ECHO (Unreal 5.8).
//
// ECHO-CODE-36. The C++ quest journal viewer — audit 4 named it as
// still not in C++: the save already carried QuestsDone and
// ErasedLog for it, the quest director (code sprint 24) owned the
// lifecycle, and the HUD exposed only the single tracked quest, so
// there was no way to show the full quest list. This class is the
// read side of the quest system: the full quest list with per-quest
// status, current stage + stage text, objectives with done /
// not-done state, rewards, and the scrip balance — all read from
// the quest director + the save game, reusing the quest director's
// data table (FEchoQuestData, the generated 97-quest / 634-beat
// table) and its stage derivation (the director's
// GetQuestStageIndex, the first uncompleted beat of the chain).
// It duplicates neither.
//
// What this class owns:
//   - the journal rows: one FEchoQuestJournalRow per quest, in
//     quests.py QUESTS order (the generated table's
//     GetQuestOrder — the hub quests in file order, then the 40
//     historic quests in registry order), built on demand from
//     the spec + the director's status + the save's
//     CompletedBeats. A row is a snapshot: it is rebuilt every
//     time it is read, so a quest completed, erased, or accepted
//     after the journal opened shows up the next time the widget
//     re-reads the list.
//   - the filters: by chain (FAR / Historic / Side Labs /
//     World), by status (Available / Active / Done / Erased /
//     Unavailable), and the combined filter (chain + status).
//     Availability at the current timeline state IS the
//     Available status — the director's GetQuestStatus already
//     derives it from available_in + the save, so there is no
//     second availability rule here.
//   - the erased list in ErasedLog order: the order the quests
//     died (menus.py journal_pages' Erased page), not QUESTS
//     order — the one list whose order differs, because the
//     Erased page is a record of losses, in the order they
//     happened.
//   - the scrip balance and the FAR trust, read straight off the
//     save (Save->Scrip, Save->GetFarTrust) — the same numbers
//     the quest tracker and the S3a gate read.
//
// What it deliberately does NOT own:
//   - any quest state change. The journal is read-only: it never
//     accepts, advances, fails, or erases a quest, never writes
//     to the save, never reports a beat. AcceptQuest /
//     AdvanceStage / FailQuest stay on the quest director, and
//     the widget calls those on the director (through the HUD's
//     GetQuestDirector), never on the journal. The validator
//     enforces the negatives by source inspection.
//   - its own event system. Quest changes are announced by the
//     quest director's delegates (OnQuestAccepted /
//     OnQuestStageAdvanced / OnQuestCompleted / OnQuestErased /
//     OnQuestFailed); the HUD forwards those AND fires
//     OnQuestJournalChanged on each one, so the widget re-reads
//     the list. There is no second broadcast to keep in sync.
//   - the widget layout itself (WBP_Journal — menus.py's
//     journal-viewer checklist) — a designer / laptop step, like
//     WBP_HUD. The HUD exposes the open / close hook and the
//     filtered lists; the widget binds to those.
//   - the scrip shop spend path: the journal shows the balance
//     (hub_economy.py ITEMS: bandage 15, painkillers 25, canned
//     food 20, extra cot 80, blackout curtains 60, radio battery
//     120), and the spend call lives on the scrip shop
//     (UEchoScripShop, code sprint 42 — SpendScrip on the save,
//     the purchase record in ScripPurchases). The journal still
//     shows the balance only; it never spends.
//   - the collectibles journal (menus.py journal_pages: Echoes /
//     Ledger / Rivers journals / field notes / conversations /
//     Erased): this viewer is the QUEST list only. The Erased
//     rows here are the erased QUESTS, in ErasedLog order — the
//     same log the collectibles journal's Erased page reads, but
//     only the quest entries, with the full quest row attached.
//
// One deliberate difference from the Python directors: the
// Python journal (menus.py) has no quest tab at all — the quest
// list lived in quest_runtime.available_quests / status() only.
// This viewer invents the quest tab, from the quest director's
// rules: the status order is the director's GetQuestStatus order
// (erased first, then done, then active, then available, then
// unavailable), the stage is the director's first-uncompleted-
// beat rule, and the per-stage done flags are direct
// CompletedBeats lookups — the same fact the director uses, not
// a second derivation.

#pragma once

#include "CoreMinimal.h"
#include "EchoQuestDirector.h"
#include "EchoQuestJournal.generated.h"

// One stage of a quest chain, as the journal shows it: the stage
// beat's objective text with its done / not-done state. The done
// state is a direct CompletedBeats lookup on the save — a stage is
// done when its beat id is in CompletedBeats — which is the same
// fact the quest director's stage derivation reads, not a second
// derivation. The short objectives list (quests.py objectives, 3
// lines per quest) is NOT staged here: Python has no per-objective
// completion, so the row carries it as plain text (Objectives)
// and the done state lives on the stage beats only.
USTRUCT(BlueprintType)
struct FEchoQuestJournalStage
{
	GENERATED_BODY()

	// Stage beat id, e.g. "Q_LAB_COURIER.B3" or "H1B.8" — the
	// last beat of a chain is the quest's completion beat.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName BeatId;

	// The objective text, as printed on screen ("Photograph the
	// lab door."). The HUD quest tracker shows the current
	// stage's text; the journal shows every stage's.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Objective;

	// The beat kind the Python directors run for this stage
	// ("walk", "hold (2 s): ...", "dialogue: ...", "sight", ...).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Mechanic;

	// True when this stage's beat id is in the save's
	// CompletedBeats. False with no save loaded.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	bool bDone = false;
};

// One quest, as the journal shows it: the spec's display fields
// plus the live state derived from the director + the save. A
// snapshot — rebuilt on every read, never cached — so the list
// follows quest changes without a refresh call.
USTRUCT(BlueprintType)
struct FEchoQuestJournalRow
{
	GENERATED_BODY()

	// Quest id, e.g. "Q_LAB_COURIER" or "Q_HIST_CHINA".
	// NAME_None on the empty row GetQuestRow returns for an
	// unknown id.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName QuestId;

	// Chain: "Side Labs", "FAR", "World", or "Historic"
	// (quests.py QUESTS). Only "FAR" and "Side Labs" count
	// toward FAR trust.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName Chain;

	// Display name, e.g. "The Courier".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Name;

	// Who gives the quest, e.g. "FAR contact, Riverside".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Giver;

	// The quest summary, as printed when it is accepted.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Summary;

	// The quest's objectives (quests.py objectives) — the short
	// list the journal shows, one line per objective. Plain
	// text only: Python has no per-objective completion, so no
	// done state is invented for these — the done state lives
	// on Stages below.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	TArray<FString> Objectives;

	// The reward line, as printed on completion ("FAR trust +1,
	// lab location unlocked (Q_LAB_MEDIC)").
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString Reward;

	// The expiry note ("Erased when the world hits S2a — ...",
	// or "Never erased ..."). Informational only — the expiry
	// itself is computed from the timeline lists, never from
	// this text.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString ExpiresNote;

	// The status right now, from the quest director's
	// GetQuestStatus (erased first, then done, then active,
	// then available, then unavailable). NAME_None / unknown id
	// reads Unavailable.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	EEchoQuestStatus Status = EEchoQuestStatus::Unavailable;

	// The current stage's 0-based index in the chain — the
	// first uncompleted beat, from the director's
	// GetQuestStageIndex — or -1 when the chain is finished
	// (the quest is done) or no save is loaded.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	int32 CurrentStageIndex = -1;

	// The current stage beat, or NAME_None when there is none
	// (chain finished / no save).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FName CurrentStageBeat;

	// The current stage's objective text, or empty when there
	// is no current stage.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	FString CurrentStageObjective;

	// How many stages the chain has, and how many are complete
	// (stage beats in CompletedBeats). A done quest reads
	// CompletedStages == TotalStages.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	int32 TotalStages = 0;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	int32 CompletedStages = 0;

	// Scrip paid on completion (hub_economy.py PAYOUTS — only
	// the six hub-deepening-6 quests pay; every other quest
	// pays 0, story only). Total across all quests: 200.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	int32 ScripPayout = 0;

	// The FAR trust this quest pays on completion (quests.py
	// far_trust, per quest): +2 for Q_FAR_RADIO, Q_FAR_CONVOY,
	// Q_FAR_WALL, +1 for any other FAR / Side Labs quest, 0 for
	// a World or Historic quest. Prospective — the save's
	// GetFarTrust is the retrospective total.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	int32 TrustOnCompletion = 0;

	// Every stage of the chain, in order, with its done state.
	// The last stage is the completion beat.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
	TArray<FEchoQuestJournalStage> Stages;
};

// The status filter for the combined journal filter. Mirrors
// EEchoQuestStatus plus All (no filter). The director's enum is
// not extended with an All value — the filter's All lives here,
// on the viewer that needs it.
UENUM(BlueprintType)
enum class EEchoQuestJournalStatusFilter : uint8
{
	// No status filter — every status.
	All,
	// In the current timeline state, not done, not erased.
	Available,
	// The director's current quest (one at a time).
	Active,
	// In QuestsDone (hub) or flagged historic_<chapter>_complete.
	Done,
	// In the save's ErasedLog — its timeline window is gone.
	Erased,
	// Not available in the current state (and not done/erased).
	Unavailable
};

UCLASS(BlueprintType)
class ECHO_API UEchoQuestJournal : public UObject
{
	GENERATED_BODY()

public:
	// Bind this journal to its quest director. Called by the
	// director in BeginPlay, right after the journal is created
	// (NewObject with the director as Outer). The journal reads
	// everything through the director — the table, the status,
	// the stage, the save — so it must be bound before any row
	// is read; every getter returns empty / 0 while unbound.
	void Initialize(AEchoQuestDirector* Director);

	// True when Initialize has bound a director.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	bool IsBound() const { return QuestDirector != nullptr; }

	// The quest director this journal reads from, or nullptr
	// while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	AEchoQuestDirector* GetQuestDirector() const { return QuestDirector; }

	// Every quest, in quests.py QUESTS order (the generated
	// table's GetQuestOrder). Empty while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FEchoQuestJournalRow> GetJournalRows() const;

	// The quests of one chain ("Side Labs", "FAR", "World", or
	// "Historic"), in QUESTS order. NAME_None matches no chain —
	// use GetJournalRows for the unfiltered list. Empty while
	// unbound, or for an unknown chain.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FEchoQuestJournalRow> GetJournalRowsForChain(FName Chain) const;

	// The quests in one status, in QUESTS order. Empty while
	// unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FEchoQuestJournalRow> GetJournalRowsForStatus(EEchoQuestStatus Status) const;

	// The combined filter: ChainFilter NAME_None means any
	// chain, StatusFilter All means any status. Availability at
	// the current timeline state is the Available status — the
	// director's GetQuestStatus already derives it from
	// available_in + the save, so there is no second
	// availability rule here. Empty while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FEchoQuestJournalRow> GetJournalRowsFiltered(FName ChainFilter, EEchoQuestJournalStatusFilter StatusFilter) const;

	// The erased quests, in ErasedLog order — the order they
	// died (menus.py journal_pages' Erased page) — not QUESTS
	// order. The one list whose order differs, because the
	// Erased page is a record of losses, in the order they
	// happened. Empty while unbound, or when nothing is erased.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FEchoQuestJournalRow> GetErasedQuestRows() const;

	// One quest's row, or the empty row (QuestId NAME_None,
	// Status Unavailable) for an unknown id. Empty while
	// unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	FEchoQuestJournalRow GetQuestRow(FName QuestId) const;

	// The four chains, in first-appearance order in the table
	// ("Side Labs", "FAR", "World", "Historic"). Pure table
	// data — returned even while unbound, since no save is
	// needed to name the chains.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FName> GetQuestChains() const;

	// The save's scrip balance (hub_economy.py: paper chits the
	// safe house honours). 0 with no save loaded. The journal
	// shows the balance only — the spend path is the scrip shop
	// (UEchoScripShop, code sprint 42; the shop's WBP_Shop
	// layout is the laptop step).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetScripBalance() const;

	// The save's FAR trust (the retrospective total — the same
	// number the S3a gate reads). 0 with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetFarTrust() const;

	// How many quests the table holds (97). Pure table data —
	// returned even while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetTotalQuestCount() const;

	// How many quests are in one status right now. 0 while
	// unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetQuestCountForStatus(EEchoQuestStatus Status) const;

	// How many quests are in one chain. Pure table data —
	// returned even while unbound.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetQuestCountForChain(FName Chain) const;

	// The FAR trust one quest pays on completion (quests.py
	// far_trust, per quest): +2 for Q_FAR_RADIO, Q_FAR_CONVOY,
	// Q_FAR_WALL, +1 for any other FAR / Side Labs quest, 0 for
	// a World or Historic quest — or for an unknown id. The
	// save's GetFarTrust is the retrospective total over
	// QuestsDone; this is the prospective value per quest.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetTrustForQuest(FName QuestId) const;

private:
	// The quest director this journal reads from. A UPROPERTY
	// so the garbage collector keeps the journal's owner link
	// alive with the director that created it (NewObject with
	// the director as Outer, in the director's BeginPlay).
	UPROPERTY()
	TObjectPtr<AEchoQuestDirector> QuestDirector = nullptr;

	// The game mode's current save, through the director — or
	// nullptr with no director bound or no save loaded.
	UEchoSaveGame* FindSaveGame() const;

	// Build one quest's row from its spec: the display fields
	// off the spec, the status off the director's
	// GetQuestStatus, the stage off the director's
	// GetQuestStageIndex, the per-stage done flags off the
	// save's CompletedBeats, the scrip off the spec, and the
	// prospective trust off the far_trust rule. Unknown id is
	// never passed in — callers check FindQuest first.
	FEchoQuestJournalRow BuildRow(const FEchoQuestSpec& Spec) const;

	// The prospective FAR trust for a spec (quests.py far_trust,
	// per quest). Static so GetTrustForQuest and BuildRow share
	// the one rule — and so the rule lives in exactly one place
	// on this class, next to the save's retrospective GetFarTrust.
	static int32 GetTrustOnCompletion(const FEchoQuestSpec& Spec);
};
