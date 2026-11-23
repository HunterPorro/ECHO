// Anchor-chapter director for ECHO (Unreal 5.8).
//
// ECHO-CODE-28. The first C++ anchor-chapter director — the last
// chapter-director gap: the anchor director (sprint 25) owned
// anchor STATE — which anchors are known / reachable, which have
// been travelled to, the field rig, the fixed points, the
// micro-ripples — and the historic director (sprint 26) owned the
// historic CHAPTERS and the trials director (sprint 27) owned the
// TRIALS, but no director owned an anchor chapter's BEAT ORDER:
// enter A2, walk A2B.1→A2B.8 beat by beat, make the
// warn-or-stay-silent choice at A2B.5, take the spare key or
// leave it at A2B.7c, touch the isabella_death fixed point at
// A3B.7, and detect that the chapter is done. This director
// drives the chapter, from the generated table (Kit/tools/
// gen_anchor_chapter_data.py — the same 3 chapters, 64 beats,
// 34 choice effects, and 6 beat effects the Python directors
// hold).
//
// What this class owns:
//   - the chapter walk: EnterChapter / LeaveChapter /
//     AdvanceBeat / NotifyBeatCompleted — the C++ mirror of
//     anchors_runtime.py _activate_chapter / _complete /
//     _advance_chapter and anchors_beats.next_beat. A
//     chapter's beats ARE its stages, in order: the current
//     beat is the first uncompleted beat of the chapter's
//     chain, derived from the save's CompletedBeats every
//     time it is read, so no new save field remembers where a
//     chapter stands — a reload resumes at the first
//     uncompleted beat, and a beat completed by another
//     director is picked up the next time the beat is read.
//   - the choice: RecordAnchorChoice — the C++ mirror of
//     dialogue.py CHOICE_EFFECTS for the anchor beats. A
//     choice sets a flag the present remembers (A2B.5 warn ->
//     warned_shopkeeper, A2B.7c take -> spare_key_2010); it
//     never changes the chapter — the chapter stays
//     observation-only, and the warning in A3 still cannot
//     stick. The three tone-only dialogue beats (A3B.4, A4B.6,
//     A4B.7b) have no CHOICE_EFFECTS entries at all. A2B.5
//     stay_silent is the one choice entry with NO flag.
//   - the beat effects: ApplyBeatEffect — the C++ mirror of
//     anchors_runtime._complete's BEAT_EFFECTS step, in the
//     Python's order (fixed point, then micro-ripple, then
//     flag). The chapter's ripple beats apply their
//     micro-ripple (through the anchor director when one is
//     placed, so the OnMicroRippleApplied broadcast fires;
//     directly onto the save's Flags when none is placed,
//     reading the ripple flag from
//     FEchoAnchorDirectorData), the two flag beats set their
//     flag (keycard_2010 on A2B.7, echo_chicago_photo on
//     A4B.4), and A3B.7 touches the isabella_death fixed
//     point: +25 headache and the snap-back message, and the
//     beat still completes — the chapter continues, the way
//     the Python's touch_fixed_point only adds the spike and
//     returns a message, never teleports the player out.
//   - completion DETECTION: IsChapterComplete reads the
//     save's CompletedBeats (every beat of the chain marked),
//     never a flag — so a chapter completed by another
//     director is detected here the next time it is read.
//     When the last beat completes, FinishChapter asks the
//     anchor director to write the completion flag
//     (MarkAnchorComplete — best effort, the handoff flag is
//     the anchor director's write) and broadcasts
//     OnAnchorChapterCompleted. See the split below.
//   - the progress hook: the HUD anchor-chapter-progress
//     panel reads the active chapter's name, the current
//     beat's progress text ("Beat 3 of 21 — Three
//     Flickers"), and the completed / total beat counts off
//     this director, and the
//     OnAnchorChapterProgressChanged event fires on every
//     beat or chapter change. No widget layout — the layout
//     is a designer step.
//
// The anchor / quest-director split (read this before touching
// either file):
//   - The anchor-chapter director owns BEAT ORDER and
//     completion DETECTION. The anchor director owns the
//     handoff FLAGS: entering a chapter sets
//     anchor_<chapter>_open, and completing one sets
//     anchor_<chapter>_complete. EnterChapter best-efforts
//     the anchor director's MarkAnchorOpen, and FinishChapter
//     best-efforts its MarkAnchorComplete — the same split as
//     the historic director's open flag, except here the
//     anchor director owns BOTH flags, because there is no
//     quest to own the complete flag.
//   - There is NO quest link. Zero overlap between the
//     quest / historic stage beats and the 64 anchor beats —
//     verified live against the Python directors — so no
//     quest is accepted on entry, no quest stage advances
//     with the chapter, and no quest completes with it.
//     EnterChapter never calls StartQuest, and this director
//     never touches QuestsDone. The validator enforces both
//     by source inspection.
//   - One beat, one report, three readers. Every beat this
//     director completes goes through the game mode's
//     OnBeatCompleted, which forwards it to the quest director
//     FIRST, then the historic director, then the trials
//     director, then this director. The first three are silent
//     no-ops for an anchor beat; the forward is kept so the
//     wiring stays uniform across directors. An anchor
//     dialogue beat played through the dialogue director is
//     the same path in reverse: the dialogue director reports
//     the beat, the game mode forwards it, and this director
//     advances without re-reporting.
//   - If no anchor director is placed, EnterChapter still
//     walks the chapter and IsChapterComplete still reads
//     true when the beats are done — but the
//     anchor_<chapter>_open / anchor_<chapter>_complete flags
//     are never written, because nothing owns those writes
//     then. Level code must place both directors in an anchor
//     level; the HUD progress hook works with the
//     anchor-chapter director alone.
//   - The arrival beat is the anchor director's report, not
//     this director's. Level code calls the anchor director's
//     NotifyAnchorArrived on arrival, which reports the
//     chapter's first beat (A2B.1 / A3B.1 / A4B.1) to the game
//     mode; the game mode forwards it here, and the chapter
//     advances through NotifyBeatCompleted. EnterChapter
//     never reports the arrival beat itself.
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
//     would leave the player in the anchor map with chapter
//     13b — inconsistent — so the C++ keeps the finish and
//     the shift apart, and the split is stated here, not
//     silent.
//   - the snap-back ACTION: A3B.7's fixed point adds +25
//     headache and broadcasts the message here, but the
//     time-travel manager's TouchFixedPoint — which teleports
//     the player to the last stable anchor and fires
//     OnParadoxSnapBack — is NOT called for it, because the
//     Python never teleports on A3B.7: the chapter continues
//     to the next beat. Level code calls the manager's
//     TouchFixedPoint only for a free-form interference
//     outside a chapter beat.
//   - the beat gameplay itself: a beat is completed by
//     level code calling AdvanceBeat (or RecordAnchorChoice
//     for a choice beat), or by another director completing
//     the beat, which the game mode forwards here through
//     NotifyBeatCompleted. This director does not spawn
//     triggers, run patrols, or play dialogue — the
//     encounter / dialogue / cinematic directors own their
//     beats, and this one owns the chapter around them.
//     A dialogue beat played through the dialogue director
//     (game mode PlayDialogue) already sets the choice flag
//     (RecordDialoguePick) and reports the beat — the
//     anchor-chapter director picks it up through
//     NotifyBeatCompleted and advances WITHOUT re-setting
//     the flag or re-reporting the beat. RecordAnchorChoice
//     is the path for level code driving a choice WITHOUT
//     the dialogue director; the flag Add is idempotent, so
//     a choice recorded twice (dialogue director, then this
//     one) sets the flag once.
//   - the widget layout itself (the WBP_HUD
//     anchor-chapter-progress panel) — a designer / laptop
//     step, like WBP_DialogueChoice. The HUD exposes the
//     progress (chapter name + beat text + counts) and
//     forwards this director's events; the widget binds to
//     those.
//   - a save-Ava / save-Isabella branch: the fixed points
//     stay fixed (design doc Q2, still Hunter's call), and
//     no anchor beat saves anyone — A3B.7 proves it.

#pragma once

#include "CoreMinimal.h"
#include "EchoAnchorChapterData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoAnchorChapterDirector.generated.h"

class AEchoAnchorDirector;
class AEchoGameMode;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnAnchorChapterStarted, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnAnchorChapterBeatCompleted, FName, ChapterId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnAnchorChapterCompleted, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnAnchorChapterChoiceMade, FName, BeatId, FName, Tag, FName, Flag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnAnchorChapterFixedPointTouched, FName, BeatId, FName, FixedPoint, FString, Message);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnAnchorChapterProgressChanged, FName, ChapterId, int32, BeatIndex, int32, BeatCount);

UCLASS()
class ECHO_API AEchoAnchorChapterDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoAnchorChapterDirector();

	// Enter an anchor chapter (anchors_runtime.py
	// _activate_chapter): the chapter must exist, a save must
	// be loaded, the chapter must not be complete (every beat
	// already marked), and travel must be unlocked
	// (game_state.py handoff_to_anchor: the current chapter
	// in 13b..19/E, or the field_rig flag — read off the
	// anchor director's IsTravelUnlocked when one is placed,
	// the same computation otherwise). Sets the active
	// chapter and marks the chapter open through the anchor
	// director (MarkAnchorOpen, best effort — the handoff
	// flag is the anchor director's write). Entering a new
	// chapter replaces the active one. Broadcasts
	// OnAnchorChapterStarted and
	// OnAnchorChapterProgressChanged. False when any check
	// fails — the log says which. The jump to the chapter's
	// map is NOT done here: level code calls TravelToAnchor
	// first. No quest is accepted on entry — the data gives
	// no quest link (this director never calls StartQuest).
	// The entry state in the table (S1 for A2 / A4, S0 for
	// A3) is the era the anchor is set in, never a gate.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AnchorChapter")
	bool EnterChapter(FName ChapterId);

	// Leave the active chapter without completing it
	// (anchors_runtime._advance_chapter clears STATE, and
	// the return shift is level code's job): clears the
	// active chapter and broadcasts
	// OnAnchorChapterProgressChanged. The completed beats
	// stand in CompletedBeats, so re-entering resumes at
	// the first uncompleted beat. False when no chapter is
	// active. Writes nothing to the save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AnchorChapter")
	bool LeaveChapter();

	// Complete the active chapter's current beat
	// (anchors_runtime._complete): BeatId must be the
	// current beat — the first uncompleted beat of the active
	// chapter's chain. The beat's effect applies first
	// (fixed point, then micro-ripple, then flag —
	// anchors_beats.BEAT_EFFECTS, in the Python's order),
	// then the beat reports to the game mode's
	// OnBeatCompleted (mark + autosave check, and the quest
	// director's NotifyBeatCompleted picks it up — a silent
	// no-op for anchor beats, ECHO-CODE-24),
	// OnAnchorChapterBeatCompleted fires, and when the beat
	// was the chain's last, the chapter finishes
	// (FinishChapter: the anchor director writes
	// anchor_<chapter>_complete, OnAnchorChapterCompleted,
	// active chapter cleared). False when there is no active
	// chapter or BeatId is not the current beat — the log
	// says which. The return shift is NOT done here: level
	// code drives it through the loader.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AnchorChapter")
	bool AdvanceBeat(FName BeatId);

	// Record a choice on the active chapter's current beat
	// and complete the beat (dialogue.py CHOICE_EFFECTS for
	// the anchor beats): BeatId must be the current beat
	// and a choice beat, and Tag must be one of its tags
	// ("warn" / "stay_silent" for A2B.5). The choice's flag
	// sets on the save (NAME_None for A2B.5 stay_silent —
	// nothing is set), OnAnchorChapterChoiceMade fires with
	// the tag, the flag, and the follow-up line, and the
	// beat completes through AdvanceBeat (effect + report +
	// broadcast + finish check). False when the beat is not
	// the current choice beat or the tag is unknown — the
	// log says which. This is the path for level code driving
	// a choice WITHOUT the dialogue director; a beat played
	// through the dialogue director already set the flag and
	// reported the beat, and this director picks it up
	// through NotifyBeatCompleted instead.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AnchorChapter")
	bool RecordAnchorChoice(FName BeatId, FName Tag);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here,
	// after the quest, historic, and trials directors):
	// when the beat is the active chapter's current beat,
	// the chapter advances WITHOUT re-reporting the beat (it
	// is already marked — that is why this was called) — but
	// the beat's effect STILL applies (the reporting
	// director does not apply BEAT_EFFECTS;
	// anchors_runtime._complete does). An anchor dialogue
	// beat played through the dialogue director is the
	// normal case; the arrival beat reported by the anchor
	// director's NotifyAnchorArrived is the other. No-op
	// for any other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|AnchorChapter")
	void NotifyBeatCompleted(FName BeatId);

	// True when the id is one of the 3 anchor chapters.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	bool IsChapterKnown(FName ChapterId) const;

	// All 3 chapter ids, in anchors_beats.py CHAPTERS order
	// (A2..A4).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FName> GetChapterIds() const;

	// The active chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetActiveChapterId() const { return ActiveChapterId; }

	// The active chapter's current beat — the first
	// uncompleted beat of its chain — or NAME_None when no
	// chapter is active or the chain is finished (the chapter
	// is done; FinishChapter clears the active chapter the
	// moment the last beat completes, so this is a
	// just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetCurrentBeat() const;

	// The current beat's objective text (the HUD
	// anchor-chapter-progress panel shows this), or empty
	// when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FString GetCurrentBeatObjective() const;

	// The current beat's 0-based index in the chain, or -1
	// when no chapter is active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	int32 GetCurrentBeatIndex() const;

	// "Beat 3 of 21 — Three Flickers": the HUD
	// anchor-chapter-progress panel's line for the active
	// chapter (index is 1-based here, the way the widget
	// shows it). Empty when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FString GetCurrentBeatProgressText() const;

	// The active chapter's display name ("The Robbery Day"),
	// or empty when no chapter is active. The HUD
	// anchor-chapter-progress panel shows this with the
	// current beat text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FString GetActiveChapterName() const;

	// The display name for a chapter, or empty for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FString GetChapterName(FName ChapterId) const;

	// The chapter's map ("L_Anchor_Bodega2010" for A2), or
	// NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetChapterMap(FName ChapterId) const;

	// The timeline state the chapter is set in (S1 for A2 /
	// A4, S0 for A3) — the era, not a gate. Invalid for an
	// unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	ETimelineState GetChapterEntryState(FName ChapterId) const;

	// Who the player plays as ("Josh (observer)"), or empty
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FString GetChapterPlayAs(FName ChapterId) const;

	// The number of beats in a chapter's chain (21–22), or 0
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	int32 GetChapterBeatCount(FName ChapterId) const;

	// How many of a chapter's beats are complete on the save
	// (0 when no save is loaded).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	int32 GetCompletedBeatCount(FName ChapterId) const;

	// True when every beat of the chapter is complete on the
	// save (anchors_beats.next_beat returns None). This is
	// the completion DETECTION — it reads CompletedBeats,
	// never the anchor_<chapter>_complete flag, so a chapter
	// finished by another director is detected here. False
	// with no save loaded or for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	bool IsChapterComplete(FName ChapterId) const;

	// True when the save carries the anchor_<chapter>_open
	// flag (the anchor director's MarkAnchorOpen writes it).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	bool IsChapterOpen(FName ChapterId) const;

	// Chapters available right now: not complete, and travel
	// unlocked (the field rig — the same gate as
	// EnterChapter) — in A2..A4 order. Empty with no save
	// loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FName> GetAvailableChapters() const;

	// Chapters whose beats are all complete, in A2..A4 order.
	// Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FName> GetCompletedChapters() const;

	// The choice tags for a beat, in table order ("warn",
	// "stay_silent" for A2B.5). Empty for a beat with no
	// choices (the three tone-only beats, or any
	// non-dialogue beat).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FName> GetChoiceTags(FName BeatId) const;

	// The flag a (beat, tag) pick sets, or NAME_None for a
	// tone-only pick (A2B.5 stay_silent) or an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetChoiceFlag(FName BeatId, FName Tag) const;

	// The follow-up line for a (beat, tag) pick, or empty
	// for an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FString GetChoiceFollowup(FName BeatId, FName Tag) const;

	// The beat -> ripple binding (anchors_beats.py
	// BEAT_EFFECTS): the anchor and act a beat's completion
	// applies, or NAME_None when the beat applies no ripple
	// (A3B.7, A4B.4) or the beat is unknown.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetBeatMicroRippleAnchor(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetBeatMicroRippleAct(FName BeatId) const;

	// The plain flag a beat sets on completion
	// ("keycard_2010" for A2B.7,
	// "echo_chicago_photo" for A4B.4), or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetBeatFlag(FName BeatId) const;

	// The fixed point a beat touches ("isabella_death" for
	// A3B.7), or NAME_None for every other beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FName GetBeatFixedPoint(FName BeatId) const;

	// The beat's checkpoint — where a failed beat restarts
	// the player — and its facing yaw. (0, 0, 0) / 0.0 for
	// an unknown beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	FVector GetBeatCheckpointLocation(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	float GetBeatCheckpointYaw(FName BeatId) const;

	// The flags a beat reads (anchors_beats.py reads_flags),
	// or empty for a beat that reads none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FName> GetBeatReadsFlags(FName BeatId) const;

	// A checklist beat's trigger ids (in order) and labels,
	// or empty for a beat with no checklist.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FName> GetBeatChecklistTriggers(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	TArray<FString> GetBeatChecklistLabels(FName BeatId) const;

	// The chapter every anchor visit returns to ("13b" —
	// anchors_beats.py RETURN_TO).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	static FName GetReturnChapter();

	// The map every anchor visit returns to ("L_Josh_FAR" —
	// anchors_beats.py RETURN_MAP).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|AnchorChapter")
	static FName GetReturnMap();

	// Fired when a chapter is entered (EnterChapter): the
	// chapter id. The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AnchorChapter")
	FOnAnchorChapterStarted OnAnchorChapterStarted;

	// Fired when a chapter beat completes: the chapter and
	// the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AnchorChapter")
	FOnAnchorChapterBeatCompleted OnAnchorChapterBeatCompleted;

	// Fired when a chapter's last beat completes: the chapter.
	// The anchor_<chapter>_complete flag is already on the
	// save by then (FinishChapter asks the anchor director
	// to write it before this fires) — this event is the
	// broadcast, and the return shift itself is level
	// code's job.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AnchorChapter")
	FOnAnchorChapterCompleted OnAnchorChapterCompleted;

	// Fired when an anchor choice is recorded
	// (RecordAnchorChoice): the beat, the tag, the flag set
	// (NAME_None for A2B.5 stay_silent), and the follow-up
	// line. The HUD forwards this so the widget can show
	// the follow-up.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AnchorChapter")
	FOnAnchorChapterChoiceMade OnAnchorChapterChoiceMade;

	// Fired when a beat touches a fixed point (A3B.7 only):
	// the beat, the fixed point, and the snap-back message
	// ("PARADOX SNAP-BACK: ... Headache +25 (now <n>).").
	// The headache is already on the save by then, and the
	// beat still completes — the chapter continues.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AnchorChapter")
	FOnAnchorChapterFixedPointTouched OnAnchorChapterFixedPointTouched;

	// Fired whenever the anchor-chapter progress changes
	// (chapter entered / left, beat completed, choice made):
	// the active chapter (NAME_None when none is active),
	// the current beat's 0-based index (-1 when none), and
	// the chapter's beat count. The widget re-reads the
	// progress getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|AnchorChapter")
	FOnAnchorChapterProgressChanged OnAnchorChapterProgressChanged;

protected:
	virtual void BeginPlay() override;

private:
	// The active chapter id, or NAME_None. Runtime state only
	// — the Python anchors_runtime STATE["chapter"] is
	// runtime-only too; a reload re-derives the beat from
	// CompletedBeats, and BeginPlay resumes the first
	// started-but-unfinished chapter in A2..A4 order (a
	// chapter with at least one beat complete and at least
	// one still open). One chapter at a time: if beats of two
	// chapters are partial, the first in order wins, and
	// EnterChapter replaces it — level code enters exactly
	// the chapter the player travelled to.
	FName ActiveChapterId = NAME_None;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — EnterChapter
	// and AdvanceBeat refuse then, and the progress getters
	// read empty / -1, the same way the historic director
	// behaves with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The placed anchor director, or nullptr when the level
	// placed none (the open / complete flag marks and the
	// micro-ripple apply fall back to direct flag writes
	// then, and the travel-unlock check falls back to the
	// same computation).
	AEchoAnchorDirector* FindAnchorDirector() const;

	// True when travel is unlocked right now (game_state.py
	// handoff_to_anchor: the current chapter in 13b..19/E,
	// or the field_rig flag). Consults the anchor
	// director's IsTravelUnlocked when one is placed — the
	// rule lives in exactly one place then — and otherwise
	// runs the same computation (the field_rig flag, or the
	// game mode's current chapter in the rig-chapter list).
	bool IsTravelUnlocked() const;

	// The first uncompleted beat index of a chapter's chain
	// on the save, or -1 when every beat is complete (the
	// chapter is done) — the C++ mirror of
	// anchors_beats.next_beat. -1 when there is no save (the
	// beat cannot be derived) or the chapter is unknown.
	int32 GetBeatIndexFromSave(const FEchoAnchorChapterSpec& Spec) const;

	// Apply a beat's effect on completion
	// (anchors_runtime._complete's BEAT_EFFECTS step, in the
	// Python's order: fixed point, then micro-ripple, then
	// flag). A fixed point adds +25 headache (the anchor
	// director's ParadoxHeadache when one is placed, 25.0
	// otherwise) and broadcasts
	// OnAnchorChapterFixedPointTouched with the snap-back
	// message — the beat still completes, and the chapter
	// continues. A micro-ripple goes through the anchor
	// director when one is placed (ApplyMicroRipple, so its
	// OnMicroRippleApplied broadcast fires) and otherwise
	// sets the ripple flag straight onto the save (read from
	// FEchoAnchorDirectorData); a plain flag sets straight
	// onto the save. No-op when the beat has no effect. The
	// time-travel manager's TouchFixedPoint is deliberately
	// NOT called here: it teleports the player to the last
	// stable anchor, which the Python never does for A3B.7.
	void ApplyBeatEffect(FName BeatId, UEchoSaveGame* Save);

	// Finish a chapter whose last beat just completed
	// (anchors_runtime._advance_chapter, minus the return
	// shift): ask the anchor director to write the
	// completion flag (MarkAnchorComplete, best effort —
	// with no anchor director placed the flag is simply
	// never written), broadcast OnAnchorChapterCompleted
	// with the chapter, clear the active chapter, and
	// broadcast OnAnchorChapterProgressChanged. It does NOT
	// set the chapter to 13b or load L_Josh_FAR — the
	// return shift is level code's job.
	void FinishChapter(const FEchoAnchorChapterSpec& Spec);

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
	// A2..A4 order (anchors_runtime._reset activates the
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
