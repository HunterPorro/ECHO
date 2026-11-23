// Quest director for ECHO (Unreal 5.8).
//
// ECHO-CODE-24. The first C++ quest director — the next big
// remaining C++ gap before this sprint: the quest list still
// lived in the Python directors (quests.py QUESTS, quest_beats.py
// BEATS, historic_beats.py BEATS) and the C++ side only answered
// "how much FAR trust does this save have?" (sprint 7,
// GetFarTrust) and "can it enter S3a?" (CanEnterS3a). This
// director accepts a quest, advances its stages, completes it
// (trust + scrip on the save), erases it when the timeline moves
// past its window, and reports every completed stage beat to the
// game mode — from the generated table (Kit/tools/
// gen_quest_data.py — the same 97 quests and 634 quest beats the
// Python directors hold).
//
// What this class owns:
//   - the quest table: FEchoQuestData (97 quests, 634 stage
//     beats, generated — never hand-edited).
//   - the lifecycle: AcceptQuest / AdvanceStage / FailQuest
//     (abandon — see below) / NotifyBeatCompleted (a beat
//     finished by another director, e.g. a dialogue beat inside
//     a quest chain, advances the stage without re-reporting
//     it) / the automatic completion when the last stage beat
//     completes, and the expiry on a timeline move
//     (HandleTimelineStateChanged, bound to the game mode's
//     OnTimelineStateChanged).
//   - the stage: a quest's stages ARE its beats, in order — the
//     Python directors have no separate stage list
//     (quest_beats.next_beat / historic_beats.next_beat return
//     the first beat not in completed_beats). The current stage
//     is derived from the save's CompletedBeats every time it is
//     read, so no new save field remembers where a quest stands:
//     a reload resumes at the first uncompleted beat, and a beat
//     completed by another director is picked up the next time
//     the stage is read.
//   - the rewards: a hub quest completes into QuestsDone (the
//     save's GetFarTrust then counts it — +2 for Q_FAR_RADIO,
//     Q_FAR_CONVOY, Q_FAR_WALL, +1 for any other FAR / Side
//     Labs quest — which is what opens the S3a gate in the
//     time-travel manager, CanEnterS3a, trust >= 3) and pays its
//     scrip (hub_economy.py PAYOUTS — six quests, 200 total —
//     through the save's AddScrip). A historic quest completes
//     into the flag "historic_<chapter>_complete" instead —
//     historic_runtime._advance_chapter never calls
//     complete_quest, so neither does this director — and pays
//     no scrip and no trust (the Historic chain counts for
//     neither).
//   - the beat report: every stage beat completed here reports
//     to the game mode's OnBeatCompleted (sprint 21/22), which
//     marks the save and fires the autosave check. A failed
//     (abandoned) quest reports nothing.
//   - the journal viewer (code sprint 36): the UEchoQuestJournal
//     owned by this director (created in BeginPlay), the read-only
//     full quest list — statuses, stages, objectives with done /
//     not-done state, rewards, scrip balance — for the WBP_Journal
//     screen. It reads everything through this director (the
//     table, GetQuestStatus, GetQuestStageIndex, the save) and
//     changes nothing; the HUD forwards its lists and fires
//     OnQuestJournalChanged on this director's delegates.
//   - the scrip shop (code sprint 42): the UEchoScripShop owned
//     by this director (created in BeginPlay, right after the
//     journal), the spend side of the scrip the quests pay in —
//     the hub_economy.py ITEMS catalog, the buy flow through the
//     save's SpendScrip, and the purchase record. It reads
//     everything through this director (the catalog table and
//     GetSaveGame) and is the shop's only home: the shop spends
//     the scrip this director pays, the journal (same owner)
//     shows the balance, and there is no placed shop actor —
//     the shop is data-driven (any of the 6 ids, any map), the
//     same ownership shape as the journal.
//
// What it deliberately does NOT own:
//   - the beat gameplay itself: a stage beat is completed by
//     level code calling AdvanceStage (or by another director
//     completing the beat, which the game mode forwards here
//     through NotifyBeatCompleted). This director does not
//     spawn triggers, run patrols, or play dialogue — the
//     encounter / dialogue / cinematic directors own their
//     beats, and this one owns the chain around them.
//   - the widget layout itself (the WBP_HUD quest tracker) — a
//     designer / laptop step, like WBP_DialogueChoice. The HUD
//     exposes the tracker (quest name + current stage text)
//     and forwards this director's events; the widget binds to
//     those.
//   - a fail state: the Python directors have NO fail
//     transition for quests (quests.py lists "failed" among the
//     status values, but no director ever sets it — the only
//     negative transition is expiry into the Erased log).
//     FailQuest here is the abandon path level code / the
//     widget needs: it clears the active quest, broadcasts
//     OnQuestFailed, and writes nothing to the save — the quest
//     stays available and can be accepted again, its completed
//     beats still standing in CompletedBeats.
//
// One deliberate difference from the Python directors: the
// Python quest_runtime._reset auto-activates the first available
// quest the moment the director starts, and its _activate
// announces the quest on screen. This director does the same
// (BeginPlay auto-activates the first available quest, in
// QUESTS order), but it does not print on screen — there is no
// console _say here; the HUD forwards OnQuestAccepted and the
// widget shows it.

#pragma once

#include "CoreMinimal.h"
#include "EchoQuestData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoQuestDirector.generated.h"

class AEchoGameMode;
class UEchoQuestJournal;
class UEchoScripShop;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnQuestAccepted, FName, QuestId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnQuestStageAdvanced, FName, QuestId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnQuestCompleted, FName, QuestId, int32, FarTrust, int32, ScripPaid);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnQuestErased, FName, QuestId, ETimelineState, FromState, ETimelineState, ToState);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnQuestFailed, FName, QuestId, FString, Reason);

// Quest status (quests.py: available, active, done, erased,
// failed). "failed" never persists — FailQuest is an abandon
// (the quest goes back to Available, its completed beats still
// standing), so it is not a status this returns.
UENUM(BlueprintType)
enum class EEchoQuestStatus : uint8
{
	// In the current timeline state, not done, not erased.
	Available,
	// The director's current quest (one at a time).
	Active,
	// In QuestsDone (hub) or flagged historic_<chapter>_complete.
	Done,
	// In the save's ErasedLog — its timeline window is gone.
	Erased,
	// Not available in the current state (and not done/erased):
	// the window has not opened yet, or has already passed
	// without the quest being erased by a move this director saw.
	Unavailable
};

UCLASS()
class ECHO_API AEchoQuestDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoQuestDirector();

	// Accept a quest (quest_runtime._activate): the quest must
	// exist, the save must be loaded, the quest must not be done
	// or erased, and the current timeline state must be in its
	// available_in. Accepting a new quest replaces the active
	// one (the Python _activate does the same — the old quest's
	// progress persists in CompletedBeats, so it resumes where
	// it stopped when accepted again). False when any check
	// fails — the log says which. Broadcasts OnQuestAccepted.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Quest")
	bool AcceptQuest(FName QuestId);

	// Complete the active quest's current stage beat
	// (quest_runtime._complete): BeatId must be the current
	// stage beat — the first uncompleted beat of the active
	// quest's chain. The beat reports to the game mode's
	// OnBeatCompleted (mark + autosave check), OnQuestStageAdvanced
	// fires, and when the beat was the chain's last, the quest
	// completes (FinishQuest: QuestsDone / historic flag, scrip,
	// OnQuestCompleted). False when there is no active quest or
	// BeatId is not the current stage beat — the log says which.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Quest")
	bool AdvanceStage(FName BeatId);

	// Abandon the active quest (no Python counterpart — see the
	// header comment: the Python directors have no fail
	// transition, only expiry). Only the active quest can be
	// failed, and only while it is active. Clears the active
	// quest, broadcasts OnQuestFailed, and writes nothing to the
	// save: no beat is reported, no trust or scrip moves, and
	// the quest goes back to Available with its completed beats
	// still standing. False when the quest is not the active one.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Quest")
	bool FailQuest(FName QuestId, const FString& Reason);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here):
	// when the beat is the active quest's current stage beat,
	// the stage advances WITHOUT re-reporting the beat (it is
	// already marked — that is why this was called). A quest
	// dialogue beat (Q_LAB_COURIER.B5, Q_HUB_RECRUIT.B5) is the
	// normal case: the dialogue director reports it, and this
	// advances the chain. No-op for any other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Quest")
	void NotifyBeatCompleted(FName BeatId);

	// The status of a quest right now (see EEchoQuestStatus).
	// NAME_None / unknown id reads Unavailable.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	EEchoQuestStatus GetQuestStatus(FName QuestId) const;

	// Quests available in the current timeline state, not done,
	// not erased — in quests.py QUESTS order (the generated
	// table's GetQuestOrder, the order _auto_activate walks).
	// Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	TArray<FName> GetAvailableQuests() const;

	// The active quest, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	FName GetActiveQuestId() const { return ActiveQuestId; }

	// The active quest's current stage beat — the first
	// uncompleted beat of its chain — or NAME_None when no
	// quest is active or the chain is finished (the quest is
	// done; FinishQuest clears the active quest the moment the
	// last beat completes, so this is a just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	FName GetCurrentStageBeat() const;

	// The current stage's objective text (the HUD quest
	// tracker shows this), or empty when no quest is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	FString GetCurrentStageObjective() const;

	// The current stage's 0-based index in the chain, or -1
	// when no quest is active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetCurrentStageIndex() const;

	// The active quest's display name, or empty when no quest
	// is active. The HUD quest tracker shows this with the
	// current stage objective.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	FString GetActiveQuestName() const;

	// The scrip shop, owned by this director (code sprint 42,
	// ECHO-CODE-42): the spend side of the scrip the quests pay
	// in — the hub_economy.py ITEMS catalog (6 items), the buy
	// flow through the save's SpendScrip, and the purchase
	// record. Created in BeginPlay right after the journal and
	// bound to this director; nullptr before BeginPlay. The HUD
	// and the game mode read the shop through here — the shop
	// lives ON the director (not as a separate placed actor),
	// because it spends the scrip this director pays and reads
	// everything through it, the same ownership shape as the
	// journal.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	UEchoScripShop* GetScripShop() const { return ScripShop; }

	// The quest journal viewer owned by this director (code
	// sprint 36, ECHO-CODE-36): the full quest list with
	// per-quest status, current stage, objectives with done /
	// not-done state, rewards, and the scrip balance — read-only,
	// it never changes quest state. Created in BeginPlay and
	// bound to this director; nullptr before BeginPlay. The HUD
	// and the game mode read the journal through here — the
	// journal lives ON the director (not as a separate placed
	// actor), because it reads everything through the director
	// and there is exactly one quest director per level.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	UEchoQuestJournal* GetQuestJournal() const { return QuestJournal; }

	// The first uncompleted beat index of a quest's chain on the
	// save — the C++ mirror of quest_beats.next_beat /
	// historic_beats.next_beat, for ANY quest, not just the
	// active one (GetCurrentStageIndex covers the active quest
	// only). -1 when every beat is complete (the quest is done),
	// when the quest is unknown, or when no save is loaded. The
	// quest journal reads the stage off this — it never derives
	// the stage itself.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Quest")
	int32 GetQuestStageIndex(FName QuestId) const;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save). Plain C++ accessor
	// over FindSaveGame — the quest journal's only way to read
	// the save (its per-stage done flags, the scrip balance,
	// the FAR trust, the ErasedLog order).
	UEchoSaveGame* GetSaveGame() const { return FindSaveGame(); }

	// Fired when a quest is accepted: the quest id. The HUD
	// forwards this as its own OnQuestAccepted event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Quest")
	FOnQuestAccepted OnQuestAccepted;

	// Fired when a stage beat completes: the quest and the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Quest")
	FOnQuestStageAdvanced OnQuestStageAdvanced;

	// Fired when a quest completes: the quest, the save's FAR
	// trust AFTER this completion (so the widget can show the
	// S3a gate moving — trust 3 opens it), and the scrip paid
	// (0 for every quest but the six PAYOUTS quests).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Quest")
	FOnQuestCompleted OnQuestCompleted;

	// Fired when a quest expires on a timeline move: the quest
	// and the states moved between. The HUD forwards this so
	// the widget can show the "Erased" notice.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Quest")
	FOnQuestErased OnQuestErased;

	// Fired when the active quest is abandoned (FailQuest):
	// the quest and the reason given. Nothing is written to
	// the save.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Quest")
	FOnQuestFailed OnQuestFailed;

protected:
	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override;

	// The timeline-move handler, bound to the game mode's
	// OnTimelineStateChanged in BeginPlay (AddDynamic — it must
	// be a UFUNCTION). It expires the quests the move kills and
	// clears an expired active quest.
	//
	// Which quests a move kills follows the LIVE Python path,
	// not the design rule: quests.py says a quest expires when
	// the world leaves its available_in, and game_state.py's
	// advance_timeline comment calls available_in the arbiter —
	// but the code appends WorldState.erased_log, which comes
	// from timeline.py STATES[to].erased_quests (only the
	// original four quests, cumulative per state; nothing is
	// erased on S4->S5 or on entering S3a/S5). The C++ mirror
	// of those lists is FEchoTimelineData::
	// GetErasedQuestsForState (sprint 7), and the time-travel
	// manager already writes the same entries into the save's
	// ErasedLog on the shift — so this handler takes that
	// list for the new state, dedupes by quest id against the
	// save's ErasedLog (the game_state.py dedupe rule), adds
	// any entries the manager did not already write, and
	// broadcasts OnQuestErased for each newly erased quest.
	// Following available_in here instead would erase 47
	// quests on S4->S5 — including all 40 historic quests,
	// whose expires_note says "Never erased" — which no Python
	// path does. If Hunter wants the design rule enforced
	// instead, the swap is one line (check AvailableIn against
	// the new state); it is a design decision, not a bug fix,
	// so it is not made here.
	UFUNCTION()
	void HandleTimelineStateChanged(ETimelineState OldState, ETimelineState NewState);

private:
	// The scrip shop (code sprint 42): created in BeginPlay
	// with this director as Outer and bound to it. A UPROPERTY
	// so the garbage collector keeps it alive with the
	// director. It spends scrip (SpendScrip, the purchase
	// record) — the journal next to it stays read-only.
	UPROPERTY()
	TObjectPtr<UEchoScripShop> ScripShop = nullptr;

	// The quest journal viewer (code sprint 36): created in
	// BeginPlay with this director as Outer and bound to it.
	// A UPROPERTY so the garbage collector keeps it alive with
	// the director. Read-only — it never accepts, advances,
	// fails, or erases a quest, and never writes to the save.
	UPROPERTY()
	TObjectPtr<UEchoQuestJournal> QuestJournal = nullptr;

	// The active quest id, or NAME_None. Runtime state only —
	// the Python quest_runtime STATE["active"] is runtime-only
	// too; a reload re-derives the stage from CompletedBeats,
	// and BeginPlay auto-activates the first available quest
	// (quest_runtime._reset -> _auto_activate).
	FName ActiveQuestId = NAME_None;

	// The game mode this director bound its timeline handler
	// to (cached in BeginPlay so EndPlay can unbind). Null
	// with the template game mode — the director still accepts
	// and advances quests then, but nothing expires them,
	// because with the template game mode the timeline never
	// moves.
	TObjectPtr<AEchoGameMode> CachedGameMode = nullptr;

	// True while the timeline handler is bound (AddDynamic does
	// not dedupe, so a second bind would fire the handler twice).
	bool bBoundTimelineState = false;

	// Re-entrancy guard for the beat report (see
	// AdvanceStageInternal): true while this director is itself
	// reporting a stage beat through the game mode's
	// OnBeatCompleted, so the nested NotifyBeatCompleted the
	// game mode sends back for that same beat is skipped — the
	// outer call does the broadcast and the finish check once.
	// Plain member, not a UPROPERTY — it is call-stack state,
	// never saved.
	bool bReportingBeat = false;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — AcceptQuest and
	// AdvanceStage refuse then, and the status getters read
	// Unavailable / empty, the same way the dialogue director
	// opens at trust 0 with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The first uncompleted beat index of a quest's chain on
	// the save, or -1 when every beat is complete (the quest is
	// done) — the C++ mirror of quest_beats.next_beat /
	// historic_beats.next_beat. -1 when there is no save (the
	// stage cannot be derived) or the quest is unknown.
	int32 GetStageIndexFromSave(const FEchoQuestSpec& Spec) const;

	// True when the quest id is already in the save's ErasedLog.
	bool IsQuestErased(const UEchoSaveGame* Save, FName QuestId) const;

	// Complete a quest whose last stage beat just completed
	// (quest_runtime._complete calling game_state.complete_quest
	// when next_beat is None). Hub quest: QuestsDone.Add, scrip
	// through AddScrip. Historic quest: the
	// "historic_<chapter>_complete" flag in Flags, no QuestsDone
	// add, no scrip. Clears the active quest, then broadcasts
	// OnQuestCompleted with the save's FAR trust after the
	// completion (so the S3a gate's movement is visible) and the
	// scrip paid. No-op with no save.
	void FinishQuest(const FEchoQuestSpec& Spec);

	// Advance one stage, with or without reporting the beat to
	// the game mode. AdvanceStage reports (the beat was completed
	// HERE); NotifyBeatCompleted does not (the beat was already
	// reported by the director that completed it). Both funnel
	// here so the stage-advanced broadcast and the
	// last-beat -> FinishQuest step happen exactly once per beat.
	bool AdvanceStageInternal(FName BeatId, bool bReportBeat);

	// Accept the first available quest, in QUESTS order
	// (quest_runtime._auto_activate). Called in BeginPlay; a
	// no-op when nothing is available or no save is loaded.
	// Announced through OnQuestAccepted, like AcceptQuest.
	void AutoActivate();

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode) and
	// NAME_None-guarded — a failed autosave never fails the beat.
	void ReportBeatCompleted(FName BeatId) const;
};
