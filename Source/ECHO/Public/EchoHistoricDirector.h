// Historic director for ECHO (Unreal 5.8).
//
// ECHO-CODE-26. The first C++ historic director — the next big
// remaining C++ gap before this sprint: the anchor director
// (sprint 25) owned anchor STATE — which anchors are known /
// reachable, which have been travelled to, the field rig, the
// fixed points, the micro-ripples — but no director owned a
// historic chapter's BEAT ORDER: enter H1, walk H1B.1→H1B.8
// beat by beat, make the intervene-vs-distract choice at the
// .5 beat, apply the chapter's micro-ripple on completion, and
// detect that the chapter is done. The quest director (sprint
// 24) already owns the historic QUEST chains — the same 332
// beats as stage beats — but it advances a stage only when
// level code calls AdvanceStage or another director reports
// the beat; it does not drive a chapter. This director drives
// the chapter, from the generated table (Kit/tools/
// gen_historic_data.py — the same 40 chapters, 332 beats, 90
// choice effects, and 45 beat effects the Python directors
// hold).
//
// What this class owns:
//   - the chapter walk: EnterChapter / LeaveChapter /
//     AdvanceBeat / NotifyBeatCompleted — the C++ mirror of
//     historic_runtime.py _activate_chapter / _complete /
//     _advance_chapter and historic_beats.next_beat. A
//     chapter's beats ARE its stages, in order: the current
//     beat is the first uncompleted beat of the chapter's
//     chain, derived from the save's CompletedBeats every
//     time it is read, so no new save field remembers where a
//     chapter stands — a reload resumes at the first
//     uncompleted beat, and a beat completed by another
//     director is picked up the next time the beat is read.
//   - the choice: RecordHistoricChoice — the C++ mirror of
//     dialogue.py CHOICE_EFFECTS for the historic beats. The
//     .5 beat of every chapter is the save choice — HOW, not
//     whether: intervene (the Squad sees your face, flag
//     squad_knows_josh) or distract (the Squad never sees
//     you, flag squad_blind). Both save the figure; the
//     micro-ripple is applied by the chapter's final beat,
//     never by the choice. The other dialogue beats have
//     their own pairs (H2B.4 warn_lorenzo / warn_giuliano,
//     H4B.4 speak_imhotep / warn_overseer, H1B.7b give /
//     keep, H3B.7b copy / leave, H5B.7b rub / leave); H5B.4
//     is tone-only, with no CHOICE_EFFECTS entries at all.
//   - the beat effects: ApplyBeatEffect — the C++ mirror of
//     historic_runtime._complete's BEAT_EFFECTS step. The
//     chapter's final beat applies its micro-ripple (through
//     the anchor director when one is placed, so the
//     OnMicroRippleApplied broadcast fires; directly onto the
//     save's Flags when none is placed, reading the ripple
//     flag from FEchoAnchorDirectorData), and the two
//     flag-only beats (H2B.7 echo_medici_coin, H5B.7
//     echo_archimedes_mirror) set their flag. No historic
//     beat touches a fixed point — the figures are not in
//     FIXED_POINTS, and the generator asserts that.
//   - completion DETECTION: IsChapterComplete reads the
//     save's CompletedBeats (every beat of the chain marked),
//     never a flag — so a chapter completed by another
//     director is detected here the next time it is read.
//     When the last beat completes, FinishChapter broadcasts
//     OnHistoricChapterCompleted and clears the active
//     chapter. The completion FLAG itself
//     ("historic_<chapter>_complete") is NOT written here —
//     the quest director writes it (FinishQuest on the
//     historic quest), and this director never touches
//     QuestsDone either. See the split below.
//   - the progress hook: the HUD historic-progress panel
//     reads the active chapter's quest name, the current
//     beat's progress text ("Beat 3 of 10 — The Recipe"),
//     and the completed / total beat counts off this
//     director, and the OnHistoricProgressChanged event
//     fires on every beat or chapter change. No widget
//     layout — the layout is a designer step.
//
// The quest-director split (read this before touching either
// file):
//   - The historic director owns BEAT ORDER and completion
//     DETECTION. The quest director owns the historic QUEST:
//     its accept gate (available_in), its stage chain (the
//     same 332 beats), and the completion FLAG
//     (historic_<chapter>_complete) plus the Erased log.
//     EnterChapter best-efforts the quest director's accept
//     (game mode StartQuest on the chapter's quest id), so
//     the quest tracks the chapter the historic director is
//     walking; every beat this director reports goes through
//     the game mode's OnBeatCompleted, which forwards it to
//     the quest director's NotifyBeatCompleted — so the quest
//     stage advances with the chapter, and when the last
//     beat completes the quest director writes the flag
//     (FinishQuest) while this director detects the finish
//     and broadcasts OnHistoricChapterCompleted. One beat,
//     one report, two readers.
//   - If no quest director is placed, EnterChapter still
//     walks the chapter and IsChapterComplete still reads
//     true when the beats are done — but the
//     historic_<chapter>_complete flag is never written,
//     because nothing owns that write then. Level code must
//     place both directors in a historic level; the HUD
//     progress hook works with the historic director alone.
//   - The anchor director owns the handoff flags: entering
//     a chapter sets historic_<chapter>_open, and this
//     director asks the anchor director to set it
//     (MarkAnchorOpen, best effort) instead of writing the
//     flag itself. The open flag is READ here (IsChapterOpen)
//     and written there — the same split as the arrival beat
//     in sprint 25.
//
// What it deliberately does NOT own:
//   - the jump to the chapter map: the time-travel manager
//     owns the jump (ECHO-CODE-9 / 12) and the anchor
//     director owns availability — EnterChapter assumes the
//     player is already in the chapter's map (level code
//     calls TravelToAnchor first). This director never calls
//     JumpToAnchor and never loads a map.
//   - the return shift: completing the last beat (mechanic
//     "shift") finishes the chapter here, but setting the
//     chapter to 13b and loading L_Josh_FAR is level code's
//     job (game mode SetChapter + the loader, using
//     GetReturnChapter / GetReturnMap) — the same split as
//     the anchor director's MarkAnchorComplete. The Python
//     _advance_chapter returns the map for the caller to
//     load; setting the chapter without loading the map
//     would leave the player in the historic map with
//     chapter 13b — inconsistent — so the C++ keeps the
//     finish and the shift apart, and the split is stated
//     here, not silent.
//   - the beat gameplay itself: a beat is completed by
//     level code calling AdvanceBeat (or RecordHistoricChoice
//     for a choice beat), or by another director completing
//     the beat, which the game mode forwards here through
//     NotifyBeatCompleted. This director does not spawn
//     triggers, run patrols, or play dialogue — the
//     encounter / dialogue / cinematic directors own their
//     beats, and this one owns the chapter around them.
//     A dialogue beat played through the dialogue director
//     (game mode PlayDialogue) already sets the choice flag
//     (RecordDialoguePick) and reports the beat — the
//     historic director picks it up through
//     NotifyBeatCompleted and advances WITHOUT re-setting
//     the flag or re-reporting the beat. RecordHistoricChoice
//     is the path for level code driving a choice WITHOUT
//     the dialogue director; the flag Add is idempotent, so
//     a choice recorded twice (dialogue director, then this
//     one) sets the flag once.
//   - the widget layout itself (the WBP_HUD historic-
//     progress panel) — a designer / laptop step, like
//     WBP_DialogueChoice. The HUD exposes the progress
//     (quest name + beat text + counts) and forwards this
//     director's events; the widget binds to those.
//   - a save-Ava / save-Isabella branch: the fixed points
//     stay fixed (design doc Q2, still Hunter's call), and
//     no historic beat touches one.

#pragma once

#include "CoreMinimal.h"
#include "EchoHistoricData.h"
#include "EchoQuestData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoHistoricDirector.generated.h"

class AEchoAnchorDirector;
class AEchoGameMode;
class AEchoQuestDirector;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnHistoricChapterStarted, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnHistoricBeatCompleted, FName, ChapterId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnHistoricChapterCompleted, FName, ChapterId, FName, QuestId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnHistoricChoiceMade, FName, BeatId, FName, Tag, FName, Flag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnHistoricProgressChanged, FName, ChapterId, int32, BeatIndex, int32, BeatCount);

UCLASS()
class ECHO_API AEchoHistoricDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoHistoricDirector();

	// Enter a historic chapter (historic_runtime.py
	// _activate_chapter): the chapter must exist, a save must
	// be loaded, the chapter must not be complete (every beat
	// already marked), and the current timeline state must be
	// in the chapter quest's available_in (S3 / S3a / S4 —
	// the quest director's accept gate, read off
	// FEchoQuestData so the two directors never disagree
	// about it). Sets the active chapter, marks the chapter
	// open through the anchor director (MarkAnchorOpen, best
	// effort — the handoff flag is the anchor director's
	// write), and best-efforts the quest director's accept
	// (game mode StartQuest on the chapter's quest id, so the
	// quest tracks the chapter being walked). Entering a new
	// chapter replaces the active one. Broadcasts
	// OnHistoricChapterStarted and OnHistoricProgressChanged.
	// False when any check fails — the log says which. The
	// jump to the chapter's map is NOT done here: level code
	// calls TravelToAnchor first.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Historic")
	bool EnterChapter(FName ChapterId);

	// Leave the active chapter without completing it
	// (historic_runtime._advance_chapter clears STATE, and
	// the return shift is level code's job): clears the
	// active chapter and broadcasts OnHistoricProgressChanged.
	// The completed beats stand in CompletedBeats, so
	// re-entering resumes at the first uncompleted beat.
	// False when no chapter is active. Writes nothing to the
	// save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Historic")
	bool LeaveChapter();

	// Complete the active chapter's current beat
	// (historic_runtime._complete): BeatId must be the
	// current beat — the first uncompleted beat of the active
	// chapter's chain. The beat's effect applies first
	// (micro-ripple / flag, historic_beats.BEAT_EFFECTS),
	// then the beat reports to the game mode's
	// OnBeatCompleted (mark + autosave check, and the quest
	// director's NotifyBeatCompleted picks it up —
	// ECHO-CODE-24), OnHistoricBeatCompleted fires, and when
	// the beat was the chain's last, the chapter finishes
	// (FinishChapter: OnHistoricChapterCompleted, active
	// chapter cleared — the historic_<chapter>_complete flag
	// itself is the quest director's write, never this
	// director's). False when there is no active chapter or
	// BeatId is not the current beat — the log says which.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Historic")
	bool AdvanceBeat(FName BeatId);

	// Record a choice on the active chapter's current beat
	// and complete the beat (dialogue.py CHOICE_EFFECTS for
	// the historic beats): BeatId must be the current beat
	// and a choice beat, and Tag must be one of its tags
	// ("intervene" / "distract" for a .5 beat). The choice's
	// flag sets on the save (NAME_None for a tone-only pick —
	// nothing is set), OnHistoricChoiceMade fires with the
	// tag, the flag, and the follow-up line, and the beat
	// completes through AdvanceBeat (effect + report +
	// broadcast + finish check). False when the beat is not
	// the current choice beat or the tag is unknown — the
	// log says which. This is the path for level code driving
	// a choice WITHOUT the dialogue director; a beat played
	// through the dialogue director already set the flag and
	// reported the beat, and this director picks it up
	// through NotifyBeatCompleted instead.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Historic")
	bool RecordHistoricChoice(FName BeatId, FName Tag);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here):
	// when the beat is the active chapter's current beat, the
	// chapter advances WITHOUT re-reporting the beat (it is
	// already marked — that is why this was called) — but the
	// beat's effect still applies (the reporting director
	// does not apply BEAT_EFFECTS; historic_runtime._complete
	// does). A historic dialogue beat played through the
	// dialogue director is the normal case. No-op for any
	// other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Historic")
	void NotifyBeatCompleted(FName BeatId);

	// True when the id is one of the 40 historic chapters.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	bool IsChapterKnown(FName ChapterId) const;

	// All 40 chapter ids, in historic_beats.py CHAPTERS order
	// (H1..H40).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	TArray<FName> GetChapterIds() const;

	// The active chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetActiveChapterId() const { return ActiveChapterId; }

	// The active chapter's current beat — the first
	// uncompleted beat of its chain — or NAME_None when no
	// chapter is active or the chain is finished (the chapter
	// is done; FinishChapter clears the active chapter the
	// moment the last beat completes, so this is a
	// just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetCurrentBeat() const;

	// The current beat's objective text (the HUD historic-
	// progress panel shows this), or empty when no chapter
	// is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetCurrentBeatObjective() const;

	// The current beat's 0-based index in the chain, or -1
	// when no chapter is active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	int32 GetCurrentBeatIndex() const;

	// "Beat 3 of 10 — The Recipe": the HUD historic-progress
	// panel's line for the active chapter (index is 1-based
	// here, the way the widget shows it). Empty when no
	// chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetCurrentBeatProgressText() const;

	// The active chapter's quest display name ("Paper, 105
	// CE"), or empty when no chapter is active. The HUD
	// historic-progress panel shows this with the current
	// beat text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetActiveChapterQuestName() const;

	// The quest id for a chapter ("Q_HIST_CHINA" for H1), or
	// NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetQuestIdForChapter(FName ChapterId) const;

	// The figure / year / place / threat for a chapter
	// (historic_beats.py FIGURES), or empty for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetChapterFigure(FName ChapterId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetChapterYear(FName ChapterId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetChapterPlace(FName ChapterId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetChapterThreat(FName ChapterId) const;

	// The chapter's map ("L_Historic_China105" for H1), or
	// NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetChapterMap(FName ChapterId) const;

	// The number of beats in a chapter's chain (8–11), or 0
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	int32 GetChapterBeatCount(FName ChapterId) const;

	// How many of a chapter's beats are complete on the save
	// (0 when no save is loaded).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	int32 GetCompletedBeatCount(FName ChapterId) const;

	// True when every beat of the chapter is complete on the
	// save (historic_beats.next_beat returns None). This is
	// the completion DETECTION — it reads CompletedBeats,
	// never the historic_<chapter>_complete flag, so a
	// chapter finished by another director is detected here.
	// False with no save loaded or for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	bool IsChapterComplete(FName ChapterId) const;

	// True when the save carries the historic_<chapter>_open
	// flag (the anchor director's MarkAnchorOpen writes it).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	bool IsChapterOpen(FName ChapterId) const;

	// Chapters available right now: not complete, and the
	// current timeline state in the chapter quest's
	// available_in (S3 / S3a / S4) — in H1..H40 order. Empty
	// with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	TArray<FName> GetAvailableChapters() const;

	// Chapters whose beats are all complete, in H1..H40
	// order. Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	TArray<FName> GetCompletedChapters() const;

	// The choice tags for a beat, in table order
	// ("intervene", "distract" for a .5 beat). Empty for a
	// beat with no choices (H5B.4, or any non-dialogue beat).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	TArray<FName> GetChoiceTags(FName BeatId) const;

	// The flag a (beat, tag) pick sets, or NAME_None for a
	// tone-only pick or an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetChoiceFlag(FName BeatId, FName Tag) const;

	// The follow-up line for a (beat, tag) pick, or empty
	// for an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FString GetChoiceFollowup(FName BeatId, FName Tag) const;

	// The beat -> ripple binding (historic_beats.py
	// BEAT_EFFECTS): the anchor and act a beat's completion
	// applies, or NAME_None when the beat applies no ripple
	// (the two flag-only beats) or the beat is unknown.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetBeatMicroRippleAnchor(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetBeatMicroRippleAct(FName BeatId) const;

	// The plain flag a beat sets on completion
	// ("echo_medici_coin" for H2B.7,
	// "echo_archimedes_mirror" for H5B.7), or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	FName GetBeatFlag(FName BeatId) const;

	// The chapter every historic visit returns to ("13b" —
	// historic_beats.py RETURN_TO).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	static FName GetReturnChapter();

	// The map every historic visit returns to ("L_Josh_FAR" —
	// historic_beats.py RETURN_MAP).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Historic")
	static FName GetReturnMap();

	// Fired when a chapter is entered (EnterChapter): the
	// chapter id. The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Historic")
	FOnHistoricChapterStarted OnHistoricChapterStarted;

	// Fired when a chapter beat completes: the chapter and
	// the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Historic")
	FOnHistoricBeatCompleted OnHistoricBeatCompleted;

	// Fired when a chapter's last beat completes: the chapter
	// and its quest id. The historic_<chapter>_complete flag
	// itself is written by the quest director (FinishQuest),
	// on the same beat report — this event is the detection,
	// not the write.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Historic")
	FOnHistoricChapterCompleted OnHistoricChapterCompleted;

	// Fired when a historic choice is recorded
	// (RecordHistoricChoice): the beat, the tag, the flag set
	// (NAME_None for a tone-only pick), and the follow-up
	// line. The HUD forwards this so the widget can show the
	// follow-up.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Historic")
	FOnHistoricChoiceMade OnHistoricChoiceMade;

	// Fired whenever the historic progress changes (chapter
	// entered / left, beat completed, choice made): the
	// active chapter (NAME_None when none is active), the
	// current beat's 0-based index (-1 when none), and the
	// chapter's beat count. The widget re-reads the progress
	// getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Historic")
	FOnHistoricProgressChanged OnHistoricProgressChanged;

protected:
	virtual void BeginPlay() override;

private:
	// The active chapter id, or NAME_None. Runtime state only
	// — the Python historic_runtime STATE["chapter"] is
	// runtime-only too; a reload re-derives the beat from
	// CompletedBeats, and BeginPlay resumes the first
	// started-but-unfinished chapter in H1..H40 order (a
	// chapter with at least one beat complete and at least
	// one still open). One chapter at a time: if beats of two
	// chapters are partial, the first in order wins, and
	// EnterChapter replaces it — level code enters exactly
	// the chapter the player travelled to.
	FName ActiveChapterId = NAME_None;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — EnterChapter
	// and AdvanceBeat refuse then, and the progress getters
	// read empty / -1, the same way the quest director
	// behaves with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The placed anchor director, or nullptr when the level
	// placed none (the open-flag mark and the micro-ripple
	// apply fall back to direct flag writes then).
	AEchoAnchorDirector* FindAnchorDirector() const;

	// The first uncompleted beat index of a chapter's chain
	// on the save, or -1 when every beat is complete (the
	// chapter is done) — the C++ mirror of
	// historic_beats.next_beat. -1 when there is no save
	// (the beat cannot be derived) or the chapter is unknown.
	int32 GetBeatIndexFromSave(const FEchoHistoricChapterSpec& Spec) const;

	// Apply a beat's effect on completion
	// (historic_runtime._complete's BEAT_EFFECTS step): a
	// micro-ripple goes through the anchor director when one
	// is placed (ApplyMicroRipple, so its
	// OnMicroRippleApplied broadcast fires) and otherwise
	// sets the ripple flag straight onto the save (read from
	// FEchoAnchorDirectorData); a plain flag sets straight
	// onto the save. No-op when the beat has no effect. No
	// historic beat touches a fixed point.
	void ApplyBeatEffect(FName BeatId, UEchoSaveGame* Save);

	// Finish a chapter whose last beat just completed
	// (historic_runtime._advance_chapter, minus the return
	// shift): broadcast OnHistoricChapterCompleted with the
	// chapter and its quest id, clear the active chapter, and
	// broadcast OnHistoricProgressChanged. It does NOT set
	// the historic_<chapter>_complete flag (the quest
	// director's FinishQuest does that, on the same beat
	// report) and does NOT set the chapter to 13b or load
	// L_Josh_FAR — the return shift is level code's job.
	void FinishChapter(const FEchoHistoricChapterSpec& Spec);

	// Advance one beat, with or without reporting the beat to
	// the game mode. AdvanceBeat reports (the beat was
	// completed HERE); NotifyBeatCompleted does not (the beat
	// was already reported by the director that completed
	// it). Both funnel here so the effect, the
	// beat-completed broadcast, the progress broadcast, and
	// the last-beat -> FinishChapter step happen exactly once
	// per beat.
	bool AdvanceBeatInternal(FName BeatId, bool bReportBeat);

	// Resume the first started-but-unfinished chapter, in
	// H1..H40 order (historic_runtime._reset activates the
	// first chapter with a next beat — this director only
	// resumes one that was STARTED, so a fresh save enters
	// nothing here and level code calls EnterChapter).
	// Called in BeginPlay; a no-op when nothing was started
	// or no save is loaded.
	void ResumeStartedChapter();

	// Broadcast the current progress (active chapter,
	// current beat index, beat count) — called after every
	// enter / leave / beat / choice, so the widget never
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
