// Trials director for ECHO (Unreal 5.8).
//
// ECHO-CODE-27. The first C++ trials director — the last
// remaining chapter director: the anchor director (sprint 25)
// owned anchor STATE, the quest director (sprint 24) owned the
// quest chains, and the historic director (sprint 26) owned
// the historic CHAPTERS — but no director owned a trial's BEAT
// ORDER: enter Trial 2, walk T2B.1→T2B.12j beat by beat, make
// the save-the-child-or-the-building choice at T2B.6, play the
// live snap-back shift at T2B.11, and detect that the trial is
// done. This director drives the trial, from the generated
// table (Kit/tools/gen_trials_data.py — the same 7 trials, 169
// beats, 68 choice effects, and 8 fail states the Python
// directors hold).
//
// What this class owns:
//   - the trial walk: EnterTrial / LeaveTrial / AdvanceBeat /
//     NotifyBeatCompleted — the C++ mirror of
//     trials_runtime.py _activate_chapter / _complete /
//     _advance_chapter and trials_beats.next_beat (Trial 1:
//     trial1_runtime.py _complete / _finish_beat, walked by
//     beat index). A trial's beats ARE its stages, in order:
//     the current beat is the first uncompleted beat of the
//     trial's chain, derived from the save's CompletedBeats
//     every time it is read, so no new save field remembers
//     where a trial stands — a reload resumes at the first
//     uncompleted beat, and a beat completed by another
//     director is picked up the next time the beat is read.
//   - the choice: RecordTrialChoice — the C++ mirror of
//     dialogue.py CHOICE_EFFECTS for the trial beats. A
//     choice sets a flag the present remembers (T2B.6:
//     saved_child_1978 / saved_building_1978); it never
//     changes the trial outcome. The fourteen tone-only
//     dialogue beats (T2B.10a, T3B.3, T3B.7, T3B.7a,
//     T3B.9a, T4B.2a, T4B.4 — the only three-option beat —
//     T5B.2a, T5B.4, T6B.2a, T6B.4, T7B.2a, T7B.3, T3B.12)
//     have no CHOICE_EFFECTS entries, so any tag for them
//     refuses here and level code completes them with
//     AdvanceBeat instead.
//   - the fail states: FailBeat — the C++ mirror of
//     trials_beats.py FAIL_STATES (the eight deepening-6
//     gameplay beats). A fail is a retry, never a death: the
//     beat is NOT marked complete, so it stays the current
//     beat; the headache cost (+5) applies to the save; the
//     world reaction (Consequence) goes out on
//     OnTrialBeatFailed for the widget to show. Trial 1's
//     fail path (blend spotted / too much noise) goes through
//     the existing fail-state listener (ECHO-CODE-7) — this
//     director does NOT rebuild it; it only exposes the
//     beat's checkpoint (GetBeatCheckpointLocation /
//     GetBeatCheckpointYaw) so the listener / level code can
//     teleport the player there.
//   - the live progress: GetTrialProgress — the C++ mirror
//     of save_convert.py derive_trial_progress, counted live
//     from the save's CompletedBeats every time it is read:
//     Trial 1 counts only the base beats (^B\d{2}$ — B01..
//     B12, twelve at most; the suffixed beats B01a / B12a
//     do NOT count), Trials 2-7 count every beat with their
//     prefix (^TnB\.). UpdateTrialProgressOnSave writes the
//     seven counts into the save's TrialProgress map (the
//     same map the save converter derives at conversion
//     time) after every beat completion, so the map stays
//     live. The director owns the live count; it does not
//     duplicate the converter's derivation — the rule is one
//     rule, applied live here and at conversion there.
//   - completion DETECTION and the completion FLAG:
//     IsTrialComplete reads the save's CompletedBeats (every
//     beat of the chain marked), never a flag — so a trial
//     finished by another director is detected here. When
//     the last beat completes, FinishTrial writes the
//     completion flag itself (trial1_complete ..
//     trial7_complete, plus trials_2_3_complete for Trial
//     3) and broadcasts OnTrialCompleted. There is NO quest
//     link — no quest chain holds a trial beat (verified:
//     zero overlap between the 634 quest-stage beats and
//     the 169 trial beats) — so the quest director never
//     touches a trial, and this director owns the flag
//     itself. That is the deliberate difference from the
//     historic director, whose flag the quest director
//     writes. The game mode still forwards every completed
//     beat to the quest director's NotifyBeatCompleted
//     (sprint 22 wiring) — a trial beat is a silent no-op
//     there, and the forward is kept so the wiring stays
//     uniform across directors.
//   - the progress hook: the HUD trials-progress panel reads
//     the active trial's name, the current beat's progress
//     text ("Beat 3 of 30 — Rooftop Chase"), and the
//     completed / total beat counts off this director, and
//     the OnTrialsProgressChanged event fires on every beat
//     or trial change. No widget layout — the layout is a
//     designer step.
//
// The quest-director split (read this before touching either
// file):
//   - There is none to keep: the data gives no quest link.
//     No trial beat is a quest stage beat, so no quest is
//     accepted on entry, no quest stage advances with the
//     trial, and no quest completes with it. EnterTrial
//     never calls StartQuest, and this director never touches
//     QuestsDone. The validator enforces both by source
//     inspection.
//   - The game mode's OnBeatCompleted forwards every
//     completed beat to the quest director FIRST, then the
//     historic director, then this director — the order is
//     uniform, and a trial beat is a no-op in the first two.
//     A trial dialogue beat played through the dialogue
//     director (game mode PlayDialogue) already set the
//     choice flag (RecordDialoguePick) and reported the beat
//     — this director picks it up through
//     NotifyBeatCompleted and advances without re-setting
//     the flag or re-reporting the beat.
//
// The shift (read this before driving a trial):
//   - The shift beat (B11, T2B.11, T3B.10, T4B.6, T5B.6,
//     T6B.6, T7B.6) sits MID-chain — the reflection beats
//     come after it — and its timeline move is the
//     time-travel manager's job, never this director's.
//     AdvanceBeat on a shift beat marks the beat and moves
//     to the next one; it does NOT move the timeline state.
//     Level code drives the shift through the manager
//     (TravelToAnchor / the shift call) using
//     GetShiftBeatId / GetShiftRippleFrom / GetShiftRippleTo
//     / GetShiftSeconds, and the manager owns the shift
//     headache (HeadachePerShift — currently 10.0f in C++
//     against the Python ripple contract of +25; the
//     director exposes GetShiftHeadacheCost so the mismatch
//     is visible, and never adds headache for a shift beat
//     itself, so the cost is never applied twice).
//   - The return shift is level code's job too (game mode
//     SetChapter + the loader, using GetReturnChapter /
//     GetReturnMap / GetReturnState). The Python
//     _advance_chapter returns the map for the caller to
//     load; setting the chapter without loading the map
//     would leave the player in the trial map with the wrong
//     chapter — inconsistent — so the C++ keeps the finish
//     and the shift apart, and the split is stated here, not
//     silent. The same split as the historic director's
//     FinishChapter (sprint 26).
//   - Trial 1 has TWO exits, and the table carries both:
//     the return (chapter 7, L_Hub_Lakemont, S1 — the B11
//     snap-back handoff, TRIAL1_TO_S1) and the detour
//     (chapter 6b, L_Trial2_Riverside1978 — the B12
//     aftermath branch, TRIAL1_TO_TRIALS2, which opens
//     Trials 2-3). Completing B12 sets trials_2_3_open, the
//     way handoff_trial1_to_trials2 does; entering Trial 2
//     does not set it again.
//
// What it deliberately does NOT own:
//   - the jump to the trial map: the time-travel manager
//     owns the jump (ECHO-CODE-9 / 12) — EnterTrial assumes
//     the player is already in the trial's map (level code
//     calls TravelToAnchor first). This director never calls
//     JumpToAnchor and never loads a map.
//   - the beat gameplay itself: a beat is completed by
//     level code calling AdvanceBeat (or RecordTrialChoice
//     for a choice beat), or by another director completing
//     the beat, which the game mode forwards here through
//     NotifyBeatCompleted. This director does not spawn
//     triggers, run patrols, play dialogue, or run the
//     getaway drive — the encounter / dialogue / cinematic
//     directors own their beats, and this one owns the trial
//     around them. The T3B.6 getaway is a vehicle beat whose
//     drive is still a scaffold (no BP_GetawayCar asset);
//     the director checks only the beat id, and level code
//     completes it the way trials_runtime does (walk
//     objective until the asset lands).
//   - the widget layout itself (the WBP_HUD trials-progress
//     panel) — a designer / laptop step, like
//     WBP_DialogueChoice. The HUD exposes the progress
//     (trial name + beat text + counts) and forwards this
//     director's events; the widget binds to those.
//   - a fail state for Trial 1's stealth beats: the
//     fail-state listener owns the replay (ECHO-CODE-7).
//     FailBeat here is the deepening-6 fail states only —
//     the eight beats in trials_beats.FAIL_STATES.
//   - a save-Ava / save-Isabella branch: the fixed points
//     stay fixed (design doc Q2, still Hunter's call), and
//     no trial touches one.

#pragma once

#include "CoreMinimal.h"
#include "EchoTrialsData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoTrialsDirector.generated.h"

class AEchoGameMode;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTrialStarted, FName, TrialId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnTrialBeatCompleted, FName, TrialId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnTrialCompleted, FName, TrialId, FName, ChapterId, FName, ReturnChapter, FName, ReturnMap);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnTrialChoiceMade, FName, BeatId, FName, Tag, FName, Flag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnTrialBeatFailed, FName, BeatId, FName, RetryBeat, FString, Consequence);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnTrialsProgressChanged, FName, TrialId, int32, BeatIndex, int32, BeatCount);

UCLASS()
class ECHO_API AEchoTrialsDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoTrialsDirector();

	// Enter a trial (trials_runtime.py _activate_chapter;
	// Trial 1: trial1_runtime.py _reset + the B12 handoff):
	// the trial must exist, a save must be loaded, the trial
	// must not be complete (every beat already marked), and
	// the current timeline state must be at or ahead of the
	// trial's entry state in timeline order (S0..S5) — never
	// behind it. A save ahead of the entry state keeps its
	// live state (the Python rule: a player arriving via a
	// detour keeps the live state; the Python also forwards
	// through the diff when the entry state is ahead, but
	// that move belongs to the time-travel manager here, so
	// this director refuses instead and the log says to
	// arrive through the handoff). Sets the active trial and
	// the trial's open flag when it has one (trial4_open ..
	// trial7_open — the handoff methods' write; Trial 2's
	// trials_2_3_open is the detour flag, set when B12
	// completes, not here). Entering a new trial replaces
	// the active one. Broadcasts OnTrialStarted and
	// OnTrialsProgressChanged. False when any check fails —
	// the log says which. The jump to the trial's map is NOT
	// done here: level code calls TravelToAnchor first. No
	// quest is accepted on entry — the data gives no quest
	// link (this director never calls StartQuest).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	bool EnterTrial(FName TrialId);

	// Leave the active trial without completing it
	// (trials_runtime._advance_chapter clears STATE, and the
	// return shift is level code's job): clears the active
	// trial and broadcasts OnTrialsProgressChanged. The
	// completed beats stand in CompletedBeats, so
	// re-entering resumes at the first uncompleted beat.
	// False when no trial is active. Writes nothing to the
	// save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	bool LeaveTrial();

	// Complete the active trial's current beat
	// (trials_runtime._complete; Trial 1: trial1_runtime
	// _finish_beat): BeatId must be the current beat — the
	// first uncompleted beat of the active trial's chain.
	// The beat reports to the game mode's OnBeatCompleted
	// (mark + autosave check, and the quest director's
	// NotifyBeatCompleted picks it up — a silent no-op for
	// trial beats, ECHO-CODE-24), OnTrialBeatCompleted
	// fires, the live trial progress is written to the
	// save's TrialProgress map, and when the beat was the
	// chain's last, the trial finishes (FinishTrial: the
	// completion flag is written here, OnTrialCompleted,
	// active trial cleared). Completing Trial 1's B12 also
	// sets trials_2_3_open (the detour flag —
	// handoff_trial1_to_trials2). False when there is no
	// active trial or BeatId is not the current beat — the
	// log says which. The shift beat's timeline move is NOT
	// done here: level code drives it through the
	// time-travel manager.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	bool AdvanceBeat(FName BeatId);

	// Record a choice on the active trial's current beat
	// and complete the beat (dialogue.py CHOICE_EFFECTS for
	// the trial beats): BeatId must be the current beat and
	// a choice beat, and Tag must be one of its tags
	// ("save_child" / "save_building" for T2B.6). The
	// choice's flag sets on the save (every trial choice
	// effect sets one), OnTrialChoiceMade fires with the
	// tag, the flag, and the follow-up line, and the beat
	// completes through AdvanceBeat (report + broadcast +
	// finish check). False when the beat is not the current
	// choice beat or the tag is unknown — the log says
	// which. This is the path for level code driving a
	// choice WITHOUT the dialogue director; a beat played
	// through the dialogue director already set the flag and
	// reported the beat, and this director picks it up
	// through NotifyBeatCompleted instead. A tone-only beat
	// (fourteen of them, incl. three-option T4B.4) has no
	// entries, so any tag for it refuses here — level code
	// completes it with AdvanceBeat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	bool RecordTrialChoice(FName BeatId, FName Tag);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here,
	// after the quest and historic directors): when the beat
	// is the active trial's current beat, the trial advances
	// WITHOUT re-reporting the beat (it is already marked —
	// that is why this was called). A trial dialogue beat
	// played through the dialogue director is the normal
	// case. No-op for any other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	void NotifyBeatCompleted(FName BeatId);

	// Fail the active trial's current beat (trials_beats.py
	// FAIL_STATES — the eight deepening-6 gameplay beats):
	// the beat must be the current beat and have a fail
	// state. The beat is NOT marked complete (it stays the
	// current beat — a retry, never a death), the fail's
	// headache cost (+5) applies to the save, and
	// OnTrialBeatFailed fires with the retry beat (always
	// the beat itself) and the world reaction. False when
	// the beat is not the current beat or has no fail state.
	// The player teleport to the beat's checkpoint is level
	// code's job (GetBeatCheckpointLocation / Yaw); Trial
	// 1's stealth-beat replay goes through the existing
	// fail-state listener, not here.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Trials")
	bool FailBeat(FName BeatId);

	// True when the id is one of the 7 trials.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	bool IsTrialKnown(FName TrialId) const;

	// All 7 trial ids, in trials_difficulty.py TRIALS order
	// (T1..T7).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FName> GetTrialIds() const;

	// The active trial, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetActiveTrialId() const { return ActiveTrialId; }

	// The active trial's current beat — the first uncompleted
	// beat of its chain — or NAME_None when no trial is
	// active or the chain is finished (the trial is done;
	// FinishTrial clears the active trial the moment the
	// last beat completes, so this is a just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetCurrentBeat() const;

	// The current beat's objective text (the HUD
	// trials-progress panel shows this), or empty when no
	// trial is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetCurrentBeatObjective() const;

	// The current beat's 0-based index in the chain, or -1
	// when no trial is active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	int32 GetCurrentBeatIndex() const;

	// "Beat 3 of 30 — Rooftop Chase": the HUD
	// trials-progress panel's line for the active trial
	// (index is 1-based here, the way the widget shows it).
	// Empty when no trial is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetCurrentBeatProgressText() const;

	// The active trial's display name ("The Fire of '78"),
	// or empty when no trial is active. The HUD
	// trials-progress panel shows this with the current beat
	// text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetActiveTrialName() const;

	// The display name for a trial, or empty for an unknown
	// trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetTrialName(FName TrialId) const;

	// The chapter id for a trial ("6b" for T2), or NAME_None
	// for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetChapterForTrial(FName TrialId) const;

	// The trial id for a chapter ("T2" for 6b), or NAME_None
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetTrialForChapter(FName ChapterId) const;

	// The trial's map ("L_Trial2_Riverside1978" for T2), or
	// NAME_None for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetTrialMap(FName TrialId) const;

	// Who the player plays as in the trial ("Rivers
	// (+Tyler, John)" / "Death Squad operative (Unit 14)"),
	// or empty for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetTrialPlayAs(FName TrialId) const;

	// The number of beats in a trial's chain (20–30), or 0
	// for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	int32 GetTrialBeatCount(FName TrialId) const;

	// How many of a trial's beats are complete on the save
	// (0 when no save is loaded). Trial 1 counts only the
	// base beats (B01..B12) — the live progress rule,
	// save_convert.py derive_trial_progress.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	int32 GetTrialProgress(FName TrialId) const;

	// How many of a trial's beats are complete on the save,
	// counting every beat of the chain (including Trial 1's
	// suffixed beats) — the HUD completed count, not the
	// TrialProgress rule. 0 when no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	int32 GetCompletedBeatCount(FName TrialId) const;

	// True when every beat of the trial is complete on the
	// save (trials_beats.next_beat returns None). This is
	// the completion DETECTION — it reads CompletedBeats,
	// never the trialN_complete flag, so a trial finished by
	// another director is detected here. False with no save
	// loaded or for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	bool IsTrialComplete(FName TrialId) const;

	// True when the save carries the trial's open flag
	// (trial4_open .. trial7_open, trials_2_3_open). False
	// for a trial with no open flag (T1, T3) or with no save
	// loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	bool IsTrialOpen(FName TrialId) const;

	// Trials available right now: not complete, and the
	// current timeline state at or ahead of the trial's
	// entry state — in T1..T7 order. Empty with no save
	// loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FName> GetAvailableTrials() const;

	// Trials whose beats are all complete, in T1..T7 order.
	// Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FName> GetCompletedTrials() const;

	// The choice tags for a beat, in table order
	// ("save_child", "save_building" for T2B.6). Empty for a
	// beat with no choices (the fourteen tone-only beats, or
	// any non-dialogue beat).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FName> GetChoiceTags(FName BeatId) const;

	// The flag a (beat, tag) pick sets, or NAME_None for an
	// unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetChoiceFlag(FName BeatId, FName Tag) const;

	// The follow-up line for a (beat, tag) pick, or empty
	// for an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetChoiceFollowup(FName BeatId, FName Tag) const;

	// The fail state for a beat: the fail text, the retry
	// beat (always the beat itself), the world reaction, and
	// the headache cost (5.0). Empty / NAME_None / 0.0 when
	// the beat has no fail state (only the eight
	// deepening-6 gameplay beats do).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetBeatFailText(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetBeatFailRetryBeat(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetBeatFailConsequence(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	float GetBeatFailHeadacheCost(FName BeatId) const;

	// The beat's checkpoint — where a failed beat restarts
	// the player — and its facing yaw. (0, 0, 0) / 0.0 for
	// an unknown beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FVector GetBeatCheckpointLocation(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	float GetBeatCheckpointYaw(FName BeatId) const;

	// The flags a beat reads (trials_beats.py reads_flags),
	// or empty for a beat that reads none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FName> GetBeatReadsFlags(FName BeatId) const;

	// A checklist beat's trigger ids (in order) and labels,
	// or empty for a beat with no checklist.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FName> GetBeatChecklistTriggers(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	TArray<FString> GetBeatChecklistLabels(FName BeatId) const;

	// The trial's shift beat (B11 / T2B.11 / T3B.10 /
	// T4B.6 / T5B.6 / T6B.6 / T7B.6), or NAME_None for an
	// unknown trial. The timeline move for it is the
	// time-travel manager's job.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetShiftBeatId(FName TrialId) const;

	// The shift's live ripple (from -> to), e.g. S1 -> S1a
	// for Trial 2. Invalid for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	ETimelineState GetShiftRippleFrom(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	ETimelineState GetShiftRippleTo(FName TrialId) const;

	// The seconds the shift wave takes (11.0 for Trial 1,
	// 12.0 for Trials 2-7) and the headache the Python ripple
	// contract charges (+25). The manager owns the actual
	// shift headache (HeadachePerShift); this is the
	// contract value, exposed so the mismatch is visible.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	float GetShiftSeconds(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	float GetShiftHeadacheCost(FName TrialId) const;

	// The trial's difficulty note (trials_difficulty.py
	// DIFFICULTY): what makes it hard, the skill it tests,
	// the beat a fail restarts from, the worst-case resume
	// checkpoint, and the retry cost in prose. Empty /
	// NAME_None for an unknown trial.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetTrialHardPart(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetTrialSkill(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetTrialRetryFrom(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetTrialWorstCaseResume(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FString GetTrialRetryCost(FName TrialId) const;

	// The chapter a trial returns to ("6c" for Trial 2,
	// "7" for Trial 1 and Trial 3), the map it returns to,
	// and the state it leaves the player in — or NAME_None /
	// Invalid for an unknown trial. Setting the chapter and
	// loading the map is level code's job.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetReturnChapter(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetReturnMap(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	ETimelineState GetReturnState(FName TrialId) const;

	// Trial 1's detour branch only: the chapter ("6b"), the
	// map ("L_Trial2_Riverside1978"), and the beat that
	// opens it ("B12"). NAME_None for Trials 2-7.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetDetourChapter(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetDetourMap(FName TrialId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Trials")
	FName GetDetourFromBeat(FName TrialId) const;

	// Fired when a trial is entered (EnterTrial): the trial
	// id. The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Trials")
	FOnTrialStarted OnTrialStarted;

	// Fired when a trial beat completes: the trial and the
	// beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Trials")
	FOnTrialBeatCompleted OnTrialBeatCompleted;

	// Fired when a trial's last beat completes: the trial,
	// its chapter, the return chapter, and the return map.
	// The completion flag is already on the save by then
	// (FinishTrial writes it) — this event is the
	// broadcast, and the return shift itself is level
	// code's job.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Trials")
	FOnTrialCompleted OnTrialCompleted;

	// Fired when a trial choice is recorded
	// (RecordTrialChoice): the beat, the tag, the flag set,
	// and the follow-up line. The HUD forwards this so the
	// widget can show the follow-up.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Trials")
	FOnTrialChoiceMade OnTrialChoiceMade;

	// Fired when a trial beat fails (FailBeat): the beat,
	// the retry beat (always the beat itself), and the world
	// reaction. The widget shows the reaction; the beat
	// stays current, so the player retries it.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Trials")
	FOnTrialBeatFailed OnTrialBeatFailed;

	// Fired whenever the trials progress changes (trial
	// entered / left, beat completed, choice made, beat
	// failed): the active trial (NAME_None when none is
	// active), the current beat's 0-based index (-1 when
	// none), and the trial's beat count. The widget re-reads
	// the progress getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Trials")
	FOnTrialsProgressChanged OnTrialsProgressChanged;

protected:
	virtual void BeginPlay() override;

private:
	// The active trial id, or NAME_None. Runtime state only
	// — the Python trials_runtime STATE["chapter"] is
	// runtime-only too; a reload re-derives the beat from
	// CompletedBeats, and BeginPlay resumes the first
	// started-but-unfinished trial in T1..T7 order (a trial
	// with at least one beat complete and at least one still
	// open). One trial at a time: if beats of two trials are
	// partial, the first in order wins, and EnterTrial
	// replaces it — level code enters exactly the trial the
	// player travelled to.
	FName ActiveTrialId = NAME_None;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — EnterTrial and
	// AdvanceBeat refuse then, and the progress getters read
	// empty / -1, the same way the historic director behaves
	// with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The first uncompleted beat index of a trial's chain on
	// the save, or -1 when every beat is complete (the trial
	// is done) — the C++ mirror of trials_beats.next_beat /
	// trial1_beats.beat_index. -1 when there is no save (the
	// beat cannot be derived) or the trial is unknown.
	int32 GetBeatIndexFromSave(const FEchoTrialSpec& Spec) const;

	// Write the live trial progress (save_convert.py
	// derive_trial_progress) into the save's TrialProgress
	// map — all seven counts, counted from CompletedBeats
	// with FEchoTrialsData::IsBeatOfTrial. Called after every
	// beat completion, so the map stays live. No-op with no
	// save. This is the live count, not a second derivation:
	// the converter derives the same map at conversion time
	// from the Python save's completed_beats.
	void UpdateTrialProgressOnSave(UEchoSaveGame* Save) const;

	// Finish a trial whose last beat just completed
	// (trials_runtime._advance_chapter, minus the return
	// shift): write the completion flag (CompleteFlag, plus
	// ExtraCompleteFlags — trials_2_3_complete for Trial 3)
	// to the save, broadcast OnTrialCompleted with the trial,
	// its chapter, the return chapter, and the return map,
	// clear the active trial, and broadcast
	// OnTrialsProgressChanged. It does NOT set the chapter
	// or load the return map — the return shift is level
	// code's job. There is NO quest link, so no quest
	// director is consulted here (and none may be — the
	// validator enforces that this director never calls
	// StartQuest and never touches QuestsDone).
	void FinishTrial(const FEchoTrialSpec& Spec, UEchoSaveGame* Save);

	// Advance one beat, with or without reporting the beat to
	// the game mode. AdvanceBeat reports (the beat was
	// completed HERE); NotifyBeatCompleted does not (the beat
	// was already reported by the director that completed
	// it). Both funnel here so the beat-completed broadcast,
	// the progress write, the progress broadcast, and the
	// last-beat -> FinishTrial step happen exactly once per
	// beat.
	bool AdvanceBeatInternal(FName BeatId, bool bReportBeat);

	// Resume the first started-but-unfinished trial, in
	// T1..T7 order (trials_runtime._reset activates the first
	// chapter with a next beat — this director only resumes
	// one that was STARTED, so a fresh save enters nothing
	// here and level code calls EnterTrial). Called in
	// BeginPlay; a no-op when nothing was started or no save
	// is loaded.
	void ResumeStartedTrial();

	// Broadcast the current progress (active trial, current
	// beat index, beat count) — called after every enter /
	// leave / beat / choice / fail, so the widget never
	// polls.
	void BroadcastProgressChanged();

	// Report a completed beat to the game mode (ECHO-CODE-22):
	// the game mode's OnBeatCompleted marks the beat on the
	// save and fires the autosave check for it. Null-guarded
	// (the level may run the template game mode) and
	// NAME_None-guarded — a failed autosave never fails the
	// beat.
	void ReportBeatCompleted(FName BeatId) const;

	// Re-entrancy guard for the beat report (see
	// AdvanceBeatInternal): true while this director is itself
	// reporting a beat through the game mode's
	// OnBeatCompleted, so the nested NotifyBeatCompleted the
	// game mode sends back for that same beat is skipped — the
	// outer call does the broadcast and the finish check once.
	// Plain member, not a UPROPERTY — it is call-stack state,
	// never saved.
	bool bReportingBeat = false;
};
