// Intro director for ECHO (Unreal 5.8).
//
// ECHO-CODE-32. The first C++ intro director — the gap sprint 31
// named: the campaign director (sprint 31) strings the chapter
// directors together, and the trials director (sprint 27) owns
// Trial 1, the hub director (sprint 30) owns chapters 7-19 + E,
// but chapters P, 1-5 had no C++ chapter director at all — their
// beats completed only through the game mode's OnBeatCompleted,
// with no chapter walk, no choice handling, and no progress hook.
// This director drives them: enter ch. P, walk P01→P05 beat by
// beat (the Echo car unveil at the gala), take the limo home in
// ch. 1 (Isabella — the robbery, the scripted loss at I03),
// come home to the rainy funeral in ch. 2 (the eulogy, the
// board), drive to the killers' house in ch. 3 (the shooting,
// the cover-up), tear the photo in ch. 4 (the formula, Harvard),
// build the machine in ch. 5 (the objection, the target), and
// hand off into Trial 1 at S04 — the trials director owns Trial
// 1, this director ends where Trial 1 begins. The table is
// generated (Kit/tools/gen_intro_data.py — the same 6 chapters,
// 33 beats, 10 choice effects, and 2 beat notes the Python
// directors hold).
//
// What this class owns:
//   - the chapter walk: EnterChapter / LeaveChapter /
//     AdvanceBeat / NotifyBeatCompleted — the C++ mirror of
//     intro_runtime.py _start_beat / _complete and
//     intro_beats.next_beat. A chapter's beats ARE its stages,
//     in order: the current beat is the first uncompleted beat
//     of the active chapter's chain, derived from the save's
//     CompletedBeats every time it is read, so no new save
//     field remembers where a chapter stands — a reload resumes
//     at the first uncompleted beat, and a beat completed by
//     another director is picked up the next time the beat is
//     read.
//   - the choice: RecordIntroChoice — the C++ mirror of
//     dialogue.py CHOICE_EFFECTS for the intro beats, after
//     deepen.register(). A choice sets a flag a later beat
//     reads (P02a: board_announce_now / board_hold_release,
//     read by P04; I01a: driver_warned / driver_dismissed,
//     read by R03; R01a: police_told / police_held_back, read
//     by A02; R02a: promise_justice / promise_remember and
//     S01a: crew_told_truth / crew_told_cover, both read by
//     S02); it never changes a fixed outcome — Isabella cannot
//     be saved in ch. 1, the assistant is caged in ch. 5
//     whatever is picked, Rivers kills the robbers in ch. 3.
//     The six tone-only dialogue beats (P02, P04, P05, R02,
//     T03, S02) have no CHOICE_EFFECTS entries at all — their
//     tags repeat (both P05 options are "tender"), so the
//     dialogue director records them as "<beat>.<n>" ids and
//     no flag is set; P02 is timed 10 s and T03 is timed 15 s,
//     and that timing is the dialogue director's, not this
//     one's (sprint 23).
//   - the puzzles and checklists: the beat carries its puzzle
//     key (R03 board, R03a tipline, T02 formula, T02a drawer,
//     S03 target) and its checklist key + labels (A04 cover_up,
//     S01 build_lab) so level code knows what to open — the
//     datasets stay in puzzles.py, and the beat completes when
//     level code calls AdvanceBeat. A checklist beat completes
//     one item per entry into the trigger (intro_runtime.py
//     v0.2: one per tick completed the whole list in ~4 frames).
//   - the shift beat: S04 is the chapter's only shift beat,
//     and it moves no timeline state — the portal into Trial 1
//     leaves S0 until B11's snap-back. The timeline move is the
//     trials director's / time-travel manager's job, never
//     this director's. The director checks only the beat id.
//   - completion DETECTION: IsChapterComplete reads the
//     save's CompletedBeats (every beat of the chain marked),
//     never a flag — so a chapter completed by another
//     director is detected here the next time it is read.
//     When the last beat completes, FinishChapter broadcasts
//     OnIntroChapterCompleted (chapter + next chapter + next
//     map) and clears the active chapter. For ch. 5 the
//     intro_complete flag is written in AdvanceBeatInternal
//     BEFORE the beat report (handoff_intro_to_trial1 does
//     gs.flags.add ("intro_complete") directly — the flag is
//     this director's own write, and S04 is an autosave
//     checkpoint beat, so the write must land before the
//     report or the autosave misses it, the audit-29
//     ordering); the other chapters have no completion flag
//     in Python. The handoff into Trial 1 is
//     level code's job (game mode StartTrial), using
//     GetNextChapter / GetNextChapterMap.
//   - the progress hook: the HUD intro-progress panel reads
//     the active chapter's name, the current beat's progress
//     text ("Beat 3 of 7 — The Reveal"), and the completed /
//     total beat counts off this director, and the
//     OnIntroProgressChanged event fires on every beat or
//     chapter change. No widget layout — the layout is a
//     designer step.
//
// The quest-director split (read this before touching either
// file):
//   - There is none to keep: the data gives no quest link.
//     No intro beat is a quest stage beat (quest_beats.py
//     names no intro beat id), so no quest is accepted on
//     entry, no quest stage advances with the chapter, and no
//     quest completes with it. EnterChapter never calls
//     StartQuest, and this director never touches QuestsDone.
//     The validator enforces both by source inspection.
//   - The game mode's OnBeatCompleted forwards every
//     completed beat to the quest director FIRST, then the
//     historic director, then the trials director, then the
//     anchor-chapter director, then the hub director, then
//     this director, then the campaign director — the order is
//     uniform, and an intro beat is a no-op in the first five.
//     A dialogue beat played through the dialogue director
//     (game mode PlayDialogue) already set the choice flag
//     (RecordDialoguePick) and reported the beat — this
//     director picks it up through NotifyBeatCompleted and
//     advances without re-setting the flag or re-reporting
//     the beat.
//
// The trials / campaign split (read this before driving a
// chapter):
//   - This director ends at S04. It never walks a Trial 1
//     beat (B01-B12 are the trials director's), never sets the
//     chapter to "6" (the trials director's EnterTrial does),
//     and never loads the Trial 1 map — FinishChapter for ch.
//     5 broadcasts the next chapter ("6") and its map
//     (L_Trial1_Riverside2008) and level code enters it
//     (StartTrial). The campaign director tracks the intro
//     beats in its 214-beat order through NotifyBeatCompleted
//     (the game mode's seventh forward, after this one) — it
//     never walks them itself, and this director never
//     re-reports a beat the campaign already marked.
//   - An intro chapter SETS the save's CurrentChapter on entry
//     (intro_runtime.py starts on the chapter the save is in,
//     and handoff_intro_to_trial1 calls gs.set_chapter). The
//     C++ writes Save->CurrentChapter directly — NOT the game
//     mode's SetChapter, which resets the headache meter to 0
//     on a chapter change, and the Python never resets headache
//     on chapter entry. On completion the chapter is NOT
//     advanced here: FinishChapter broadcasts the next chapter
//     and level code enters it, which sets CurrentChapter then.
//     That is the same finish-and-shift-apart split as the
//     hub / historic / trials / anchor-chapter directors —
//     the Python's _complete auto-advances, the C++ broadcasts
//     and lets level code drive, so the map load and the
//     chapter move stay together. Ch. 2 spans two maps (R01 /
//     R01a / R03 / R03a at home, R02 / R02a at the funeral) —
//     the chapter map is L_Intro_Funeral (CHAPTER_MAP) and the
//     beat maps carry the rest; level code loads the current
//     beat's map (GetBeatMap), the way the intro runtime waits
//     for the next beat's map (GAP-1) instead of skipping past
//     it.
//   - An intro chapter's enter gate is its entry state: the
//     live state must be at or ahead of it in timeline order
//     (the trials director's rule — arrive through the
//     handoff, never behind it). Every intro chapter is S0,
//     the first state, so the gate can never refuse — the
//     director keeps the check anyway, so the rule stays in
//     one shape across directors.
//
// What it deliberately does NOT own:
//   - the jump to the chapter map or the portal shift: the
//     time-travel manager owns the jump (ECHO-CODE-9 / 12).
//     EnterChapter assumes the player is already in the
//     chapter's map. This director never calls JumpToAnchor
//     and never loads a map.
//   - the beat gameplay itself: a beat is completed by level
//     code calling AdvanceBeat (or RecordIntroChoice for a
//     choice beat), or by another director completing the
//     beat, which the game mode forwards here through
//     NotifyBeatCompleted. This director does not spawn
//     triggers, run patrols, play dialogue, run the deduction
//     puzzles, or drive the A01 night drive — the encounter /
//     dialogue / cinematic directors own their beats, and
//     this one owns the chapter around them. A dialogue beat
//     played through the dialogue director is the normal case.
//     RecordIntroChoice is the path for level code driving a
//     choice WITHOUT the dialogue director; the flag Add is
//     idempotent, so a choice recorded twice (dialogue
//     director, then this one) sets the flag once.
//   - the widget layout itself (the WBP_HUD intro-progress
//     panel) — a designer / laptop step, like
//     WBP_DialogueChoice. The HUD exposes the progress
//     (chapter name + beat text + counts) and forwards this
//     director's events; the widget binds to those.
//   - a save-Ava / save-Isabella branch: the fixed points stay
//     fixed (design doc Q2, still Hunter's call). I03 takes
//     Isabella whatever is picked — the scripted loss is a
//     line, not a fail — and no intro beat saves anyone. The
//     time-travel manager's TouchFixedPoint is deliberately
//     NOT called for any intro beat.

#pragma once

#include "CoreMinimal.h"
#include "EchoIntroData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoIntroDirector.generated.h"

class AEchoGameMode;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnIntroChapterStarted, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnIntroBeatCompleted, FName, ChapterId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnIntroChapterCompleted, FName, ChapterId, FName, NextChapter, FName, NextMap);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnIntroChoiceMade, FName, BeatId, FName, Tag, FName, Flag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnIntroStoryBeatNoted, FName, BeatId, FString, Note);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnIntroProgressChanged, FName, ChapterId, int32, BeatIndex, int32, BeatCount);

UCLASS()
class ECHO_API AEchoIntroDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoIntroDirector();

	// Enter an intro chapter (intro_runtime.py _start_beat for
	// the chapter's first beat): the chapter must exist, a save
	// must be loaded, the chapter must not be complete (every
	// beat already marked), and the live timeline state must be
	// at or ahead of the chapter's entry state in timeline
	// order (S0 for all six — the gate can never refuse, but
	// the check stays, so the rule is one shape across
	// directors). Sets the active chapter and writes the
	// save's CurrentChapter directly (NOT the game mode's
	// SetChapter, which resets headache — the Python never
	// resets headache on chapter entry). Entering a new
	// chapter replaces the active one. Broadcasts
	// OnIntroChapterStarted and OnIntroProgressChanged. False
	// when any check fails — the log says which. The jump to
	// the chapter's map is NOT done here: level code loads the
	// chapter's map (GetChapterMap) itself, and the current
	// beat's map (GetBeatMap) for ch. 2, which spans two maps.
	// No quest is accepted on entry — the data gives no quest
	// link (this director never calls StartQuest).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Intro")
	bool EnterChapter(FName ChapterId);

	// Leave the active chapter without completing it
	// (intro_runtime._complete clears STATE on the chapter
	// move, and the portal shift is level code's job): clears
	// the active chapter and broadcasts
	// OnIntroProgressChanged. The completed beats stand in
	// CompletedBeats, so re-entering resumes at the first
	// uncompleted beat. False when no chapter is active.
	// Writes nothing to the save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Intro")
	bool LeaveChapter();

	// Complete the active chapter's current beat
	// (intro_runtime._complete): BeatId must be the current
	// beat — the first uncompleted beat of the active
	// chapter's chain. The beat reports to the game mode's
	// OnBeatCompleted (mark + autosave check, and the quest
	// director's NotifyBeatCompleted picks it up first — a
	// silent no-op for intro beats, ECHO-CODE-24),
	// OnIntroBeatCompleted fires, a story-beat note
	// broadcasts when the beat has one (I03 / S04 — message
	// only, no state change), and when the beat was the
	// chain's last, the chapter finishes (FinishChapter:
	// OnIntroChapterCompleted, active chapter cleared — the
	// ch. 5 intro_complete flag was already written before
	// the report, see AdvanceBeatInternal).
	// False when there is no active chapter or BeatId is not
	// the current beat — the log says which. The portal
	// shift's timeline move is NOT done here: level code
	// drives it through the trials director (StartTrial).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Intro")
	bool AdvanceBeat(FName BeatId);

	// Record a choice on the active chapter's current beat
	// and complete the beat (dialogue.py CHOICE_EFFECTS for
	// the intro beats, after deepen.register()): BeatId must
	// be the current beat and a choice beat, and Tag must be
	// one of its tags ("announce" / "hold" for P02a, "warn" /
	// "dismiss" for I01a, "open" / "guarded" for R01a, "vow" /
	// "remember" for R02a, "honest" / "cover" for S01a). The
	// choice's flag sets on the save, OnIntroChoiceMade fires
	// with the tag, the flag, and the follow-up line, and the
	// beat completes through AdvanceBeat (report + broadcast
	// + finish check). False when the beat is not the current
	// choice beat or the tag is unknown — the log says which.
	// This is the path for level code driving a choice WITHOUT
	// the dialogue director; a beat played through the
	// dialogue director already set the flag and reported the
	// beat, and this director picks it up through
	// NotifyBeatCompleted instead. A tone-only beat (P02, P04,
	// P05, R02, T03, S02) has no entries, so any tag for it
	// refuses here — level code completes it with
	// AdvanceBeat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Intro")
	bool RecordIntroChoice(FName BeatId, FName Tag);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here,
	// after the quest, historic, trials, anchor-chapter, and
	// hub directors): when the beat is the active chapter's
	// current beat, the chapter advances WITHOUT re-reporting
	// the beat (it is already marked — that is why this was
	// called) — and a story-beat note still broadcasts. An
	// intro dialogue beat played through the dialogue director
	// is the normal case. No-op for any other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Intro")
	void NotifyBeatCompleted(FName BeatId);

	// True when the id is one of the 6 intro chapters.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	bool IsChapterKnown(FName ChapterId) const;

	// All 6 chapter ids, in runtime order (P, 1, 2, 3, 4, 5).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	TArray<FName> GetChapterIds() const;

	// The active chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetActiveChapterId() const { return ActiveChapterId; }

	// The active chapter's current beat — the first
	// uncompleted beat of its chain — or NAME_None when no
	// chapter is active or the chain is finished (the chapter
	// is done; FinishChapter clears the active chapter the
	// moment the last beat completes, so this is a
	// just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetCurrentBeat() const;

	// The current beat's objective text (the HUD
	// intro-progress panel shows this), or empty when no
	// chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetCurrentBeatObjective() const;

	// The current beat's 0-based index in the chain, or -1
	// when no chapter is active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	int32 GetCurrentBeatIndex() const;

	// "Beat 3 of 7 — The Reveal": the HUD intro-progress
	// panel's line for the active chapter (index is 1-based
	// here, the way the widget shows it). Empty when no
	// chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetCurrentBeatProgressText() const;

	// The active chapter's display name ("The Unveiling" /
	// "Rain"), or empty when no chapter is active. The HUD
	// intro-progress panel shows this with the current beat
	// text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetActiveChapterName() const;

	// The display name for a chapter, or empty for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetChapterName(FName ChapterId) const;

	// The chapter's map ("L_Prologue_Gala" for P,
	// "L_Intro_Funeral" for ch. 2 — which spans two maps),
	// or NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetChapterMap(FName ChapterId) const;

	// The timeline state the chapter is set in (S0 for all
	// six — the intro is before the first timeline move).
	// Invalid for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	ETimelineState GetChapterEntryState(FName ChapterId) const;

	// Who the player plays as ("Rivers", "Isabella" for ch.
	// 1), or empty for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetChapterPlayAs(FName ChapterId) const;

	// The number of beats in a chapter's chain (5-7), or 0
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	int32 GetChapterBeatCount(FName ChapterId) const;

	// How many of a chapter's beats are complete on the save
	// (0 when no save is loaded).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	int32 GetCompletedBeatCount(FName ChapterId) const;

	// True when every beat of the chapter is complete on the
	// save (the first uncompleted beat is none). This is the
	// completion DETECTION — it reads CompletedBeats, never
	// a flag, so a chapter finished by another director is
	// detected here. False with no save loaded or for an
	// unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	bool IsChapterComplete(FName ChapterId) const;

	// True when the whole intro is complete (ch. 5 done —
	// S04 marked), i.e. the player is through the portal.
	// False with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	bool IsIntroComplete() const;

	// True when the chapter is open on the save: the save has
	// reached it (chapter_reached — intro chapters have no
	// open flag in Python).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	bool IsChapterOpen(FName ChapterId) const;

	// Chapters available right now: not complete, and the
	// enter gate holds (the live state at or ahead of the
	// entry state — S0, so always) — in runtime order (P,
	// 1-5). Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	TArray<FName> GetAvailableChapters() const;

	// Chapters whose beats are all complete, in runtime
	// order. Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	TArray<FName> GetCompletedChapters() const;

	// The choice tags for a beat, in table order ("announce",
	// "hold" for P02a). Empty for a beat with no choices (the
	// six tone-only beats, or any non-dialogue beat).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	TArray<FName> GetChoiceTags(FName BeatId) const;

	// The flag a (beat, tag) pick sets, or NAME_None for an
	// unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetChoiceFlag(FName BeatId, FName Tag) const;

	// The follow-up line for a (beat, tag) pick, or empty
	// for an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetChoiceFollowup(FName BeatId, FName Tag) const;

	// The story-beat note for a beat ("Scripted loss: ..." for
	// I03, "The portal opens. ..." for S04), or empty for a
	// beat with no note.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FString GetBeatNote(FName BeatId) const;

	// True when the beat is a shift beat (mechanic "shift...":
	// S04 only — the portal into Trial 1, which moves no
	// timeline state).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	bool IsShiftBeat(FName BeatId) const;

	// The chapter's shift beat (S04 for ch. 5), or NAME_None
	// for a chapter with no shift beat. The timeline move for
	// it is the trials director's / time-travel manager's job.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetShiftBeatId(FName ChapterId) const;

	// The beat's checkpoint — where a failed beat restarts
	// the player — and its facing yaw. (0, 0, 0) / 0.0 for
	// an unknown beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FVector GetBeatCheckpointLocation(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	float GetBeatCheckpointYaw(FName BeatId) const;

	// The beat's map (ch. 2 spans two maps — R01 plays at
	// home, R02 at the funeral), or NAME_None for an unknown
	// beat. Level code loads this map for the current beat
	// (the intro runtime's GAP-1 wait, not a skip).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetBeatMap(FName BeatId) const;

	// The flags a beat reads (reads_flags), or empty for a
	// beat that reads none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	TArray<FName> GetBeatReadsFlags(FName BeatId) const;

	// A checklist beat's key ("cover_up" for A04, "build_lab"
	// for S01) and its interaction labels, in order — or
	// NAME_None / empty for a beat with no checklist.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetBeatChecklistKey(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	TArray<FString> GetBeatChecklistLabels(FName BeatId) const;

	// A puzzle beat's key ("board" for R03, "tipline" for
	// R03a, "formula" for T02, "drawer" for T02a, "target"
	// for S03), or NAME_None for a beat with no puzzle. The
	// datasets stay in puzzles.py — the key tells level code
	// which puzzle to open.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetBeatPuzzleKey(FName BeatId) const;

	// The chapter the game hands to when this chapter
	// finishes: the next chapter in order ("1" after "P",
	// "6" after "5" — Trial 1), or NAME_None for a chapter
	// with no return (never for the 6). Level code enters it
	// (StartIntroChapter, or StartTrial for ch. 5) after
	// loading its map.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetNextChapter(FName ChapterId) const;

	// The map the next chapter is on (L_Trial1_Riverside2008
	// for ch. 5), or NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetNextChapterMap(FName ChapterId) const;

	// The game_state.py handoff method for the transition out
	// of this chapter ("handoff_intro_to_trial1" for ch. 5),
	// or NAME_None when it is a plain chapter activation.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Intro")
	FName GetHandoffMethod(FName ChapterId) const;

	// Fired when a chapter is entered (EnterChapter): the
	// chapter id. The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Intro")
	FOnIntroChapterStarted OnIntroChapterStarted;

	// Fired when a chapter beat completes: the chapter and
	// the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Intro")
	FOnIntroBeatCompleted OnIntroBeatCompleted;

	// Fired when a chapter's last beat completes: the chapter,
	// the next chapter ("6" for ch. 5 — Trial 1), and the next
	// map. For ch. 5 the intro_complete flag is already on the
	// save by then (AdvanceBeatInternal writes it before the
	// beat report, so the S04 checkpoint autosave captures it)
	// — this event is the broadcast, and the portal shift
	// itself is level code's job (StartTrial).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Intro")
	FOnIntroChapterCompleted OnIntroChapterCompleted;

	// Fired when an intro choice is recorded
	// (RecordIntroChoice): the beat, the tag, the flag set,
	// and the follow-up line. The HUD forwards this so the
	// widget can show the follow-up.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Intro")
	FOnIntroChoiceMade OnIntroChoiceMade;

	// Fired when a story beat completes (I03 / S04): the beat
	// and the note line. The widget shows the note; nothing
	// else changes.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Intro")
	FOnIntroStoryBeatNoted OnIntroStoryBeatNoted;

	// Fired whenever the intro progress changes (chapter
	// entered / left, beat completed, choice made): the
	// active chapter (NAME_None when none is active), the
	// current beat's 0-based index (-1 when none), and the
	// chapter's beat count. The widget re-reads the progress
	// getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Intro")
	FOnIntroProgressChanged OnIntroProgressChanged;

protected:
	virtual void BeginPlay() override;

private:
	// The active chapter id, or NAME_None. Runtime state only
	// — the Python intro_runtime STATE["idx"] is runtime-only
	// too; a reload re-derives the beat from CompletedBeats,
	// and BeginPlay resumes the first started-but-unfinished
	// chapter in runtime order (a chapter with at least one
	// beat complete and at least one still open). One chapter
	// at a time: if beats of two chapters are partial, the
	// first in order wins, and EnterChapter replaces it —
	// level code enters exactly the chapter the player
	// travelled to.
	FName ActiveChapterId = NAME_None;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — EnterChapter
	// and AdvanceBeat refuse then, and the progress getters
	// read empty / -1, the same way the hub director behaves
	// with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The first uncompleted beat index of a chapter's chain
	// on the save, or -1 when every beat is complete (the
	// chapter is done) — the C++ mirror of the runtime's
	// STATE["idx"] walk (the first beat not in
	// completed_beats). -1 when there is no save (the
	// beat cannot be derived) or the chapter is unknown.
	int32 GetBeatIndexFromSave(const FEchoIntroChapterSpec& Spec) const;

	// Broadcast a beat's story note when it has one (I03 /
	// S04 — message only, no state change). No-op for any
	// other beat.
	void BroadcastBeatNote(FName BeatId) const;

	// Finish a chapter whose last beat just completed
	// (intro_runtime._complete, minus the shift): broadcast
	// OnIntroChapterCompleted with the chapter, its next
	// chapter, and its next map; clear the active chapter;
	// and broadcast OnIntroProgressChanged. The ch. 5
	// intro_complete flag is already on the save by now
	// (AdvanceBeatInternal writes it before the beat report —
	// the audit-29 ordering). It does NOT set the chapter or
	// load the next map — the shift is level code's job.
	void FinishChapter(const FEchoIntroChapterSpec& Spec, UEchoSaveGame* Save);

	// Advance one beat, with or without reporting the beat to
	// the game mode. AdvanceBeat reports (the beat was
	// completed HERE); NotifyBeatCompleted does not (the beat
	// was already reported by the director that completed
	// it). Both funnel here so the beat-completed broadcast,
	// the note broadcast, the progress broadcast, and the
	// last-beat -> FinishChapter step happen exactly once per
	// beat.
	bool AdvanceBeatInternal(FName BeatId, bool bReportBeat);

	// Resume the first started-but-unfinished chapter, in
	// runtime order (a fresh save enters nothing here and level
	// code calls EnterChapter). Called in BeginPlay; a no-op
	// when nothing was started or no save is loaded.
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
