// Rescue director for ECHO (Unreal 5.8).
//
// ECHO-CODE-47. The first C++ rescue director — the thin PIE
// wrapper the QA triage (Docs/qa-triage.md §6, case R-06) was
// waiting for: RescueDirector is pure Python, and there was no
// Unreal director wrapper yet. This class is that wrapper, the
// way the anchor director (code sprint 25) wraps the anchor
// state — a placed AActor the level drives, reading the
// generated table (Kit/tools/gen_rescue_data.py — the same 3
// quests, 11 beats, 13 triggers, 4 checklist entries, and 4
// dialogue options the Python directors hold).
//
// What this class owns:
//   - the quest lifecycle: Start / NextBeat / CompleteBeat —
//     the C++ mirror of rescue_anchors.py RescueDirector. A
//     quest starts only with the field rig (time_travel.py
//     travel_unlocked — the "field_rig" flag, or chapter
//     13b..19/E); an unknown quest, a quest already done, or a
//     start without the rig is refused cleanly with a reason,
//     never a crash. Beats complete in order; an out-of-order
//     beat is refused. Completing the last beat finishes the
//     quest: the micro-ripple applies when the warn flag is set
//     (R3 has no warn gate, so its ripple always applies), the
//     "rescued_<quest>" flag is set, and the message is the
//     Python's own words, ending "Back to ch. 13b."
//   - the state: CurrentQuest / IsQuestActive / GetDoneBeats /
//     HasRescued / GetRescuedQuests — the save's
//     "rescued_<quest>" flags (rescue_anchors.py sets them;
//     this director only READS them for the done check and
//     WRITES the one flag at finish).
//   - the beat report: completing a beat reports it to the
//     game mode's OnBeatCompleted (the anchor-chapter /
//     historic director pattern), so the beat is marked on the
//     save and the autosave check fires for it. The ripple
//     itself is applied through the placed anchor director's
//     ApplyMicroRipple — this director never writes a ripple
//     flag itself.
//   - the safety rule: the rescue is warn / hide / misdirect
//     ONLY. No child is ever harmed, no killing is playable,
//     no combat against a child exists anywhere in this
//     director — the generated table asserts the same banned
//     phrases validate_rescue_anchors() enforces, and this
//     director has no damage, weapon, or combat call at all.
//
// What it deliberately does NOT own:
//   - the jump or the map load: the quest plays on its anchor
//     map (L_Anchor_Changan / L_Anchor_Steppe / the A4 map),
//     reached by the time-travel manager's TravelToAnchor.
//     This director never calls JumpToAnchor and never loads
//     a map.
//   - the return shift: finishing a quest does NOT set the
//     chapter to 13b or load L_Josh_FAR — the return is level
//     code's job (game mode SetChapter + the loader), the way
//     the Python handoff returns the map for the caller to
//     load. The director only reports the finish and sets the
//     flag.
//   - the warn flag itself: the warn / stay-silent pick is a
//     dialogue beat (R1B.2 / R2B.2), and the dialogue director
//     records the pick's flag on the save (RecordDialoguePick).
//     This director only READS the flag at finish.
//   - the beat gameplay itself: a rescue chapter's beats are
//     completed by level code (trigger volumes calling
//     CompleteBeat, the dialogue director for the warn beats,
//     the hold mechanic for the hide beats). This director does
//     not spawn triggers, run patrols, or play dialogue — it
//     owns the state around them, and the order they complete
//     in.

#pragma once

#include "CoreMinimal.h"
#include "EchoRescueData.h"
#include "GameFramework/Actor.h"
#include "EchoRescueDirector.generated.h"

class AEchoAnchorDirector;
class AEchoGameMode;
class ATimeTravelManager;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnRescueStarted, FName, QuestId, FName, AnchorId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnRescueBeatCompleted, FName, QuestId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnRescueFinished, FName, QuestId, FName, RippleFlag, FString, Message);

UCLASS()
class ECHO_API AEchoRescueDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoRescueDirector();

	virtual void BeginPlay() override;

	// -- Quest lifecycle (rescue_anchors.py RescueDirector) --------
	// Start a rescue quest: the field rig must be unlocked
	// (travel_unlocked), the quest must be known, and it must
	// not already be done ("rescued_<quest>" on the save).
	// False + OutReason when any of those fails — the log
	// says which. True + the quest's anchor when it starts.
	// A quest already active is cancelled first (no beats
	// reported), like a dialogue session already open is
	// cancelled first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Rescue")
	bool StartQuest(FName QuestId, FString& OutReason);

	// The quest currently running, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	FName GetCurrentQuest() const { return CurrentQuest; }

	// True while a rescue quest is running.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	bool IsQuestActive() const { return CurrentQuest != NAME_None; }

	// The next beat to complete, or NAME_None when no quest
	// is running or the quest is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	FName GetNextBeat() const;

	// Complete a beat, in order. False + OutReason when no
	// quest is running, the quest is already finished, or the
	// beat is not the next one — the log says which. True
	// when the beat completes: the beat is reported to the
	// game mode's OnBeatCompleted (marked on the save, the
	// autosave check fires), and completing the last beat
	// finishes the quest (see FinishQuest below).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Rescue")
	bool CompleteBeat(FName BeatId, FString& OutReason);

	// The beats completed in the running quest, in order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	TArray<FName> GetDoneBeats() const { return DoneBeats; }

	// -- Rescued flags (rescue_anchors.py "rescued_<quest>") --------
	// True when the save carries the rescued flag for the quest.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	bool HasRescued(FName QuestId) const;

	// Quests the save has rescued, in rescue_anchors.py QUESTS order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Rescue")
	TArray<FName> GetRescuedQuests() const;

	// -- Table lookups (FEchoRescueData, generated) ------------------
	// Plain statics, not UFUNCTIONs: the specs are plain
	// structs, not USTRUCTs, so they cannot cross the
	// Blueprint boundary by pointer or by value — C++ level
	// code reads them, the way it reads FEchoDialogueData.
	// One quest's spec, or nullptr when the id is unknown.
	static const FEchoRescueQuestSpec* FindQuestSpec(FName QuestId) { return FEchoRescueData::FindQuest(QuestId); }

	// The beats of one quest, in order.
	static TArray<FEchoRescueBeatSpec> GetQuestBeats(FName QuestId) { return FEchoRescueData::BeatsForQuest(QuestId); }

	// -- Events --------------------------------------------------------
	// Fired when a quest starts: the quest and its anchor.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Rescue")
	FOnRescueStarted OnRescueStarted;

	// Fired when a beat completes: the quest and the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Rescue")
	FOnRescueBeatCompleted OnRescueBeatCompleted;

	// Fired when a quest finishes: the quest, the ripple flag
	// it set (NAME_None when no ripple applied — the rescue
	// worked but nobody remembers), and the finish message.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Rescue")
	FOnRescueFinished OnRescueFinished;

private:
	// The running quest, or NAME_None. The beats completed in
	// it, in order — cleared on start, never on finish (the
	// HUD reads the finished quest off OnRescueFinished).
	FName CurrentQuest = NAME_None;
	TArray<FName> DoneBeats;

	// Finish the running quest: apply the micro-ripple when
	// the warn flag is set (or always for R3, which has no
	// warn gate), set the "rescued_<quest>" flag, and return
	// the finish message. The chapter is NOT moved — the
	// return to 13b is level code's job.
	FString FinishQuest();

	// Has Josh got the field portal rig? The placed
	// time-travel manager owns the answer (it consults the
	// anchor director first); with no manager placed, the
	// anchor director; with neither, the identical fallback
	// (the "field_rig" flag, or chapter 13b..19/E — the list
	// is copied verbatim from time_travel.py travel_unlocked).
	bool IsTravelUnlocked() const;

	AEchoGameMode* FindGameMode() const;
	UEchoSaveGame* FindSaveGame() const;
	AEchoAnchorDirector* FindAnchorDirector() const;
	ATimeTravelManager* FindTimeTravelManager() const;
};
