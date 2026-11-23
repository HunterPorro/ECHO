// Hub director for ECHO (Unreal 5.8).
//
// ECHO-CODE-30. The first C++ hub director — the last chapter
// family with no C++ director: the anchor director (sprint 25)
// owned anchor STATE, the quest director (sprint 24) owned the
// quest chains, the historic director (sprint 26) owned the
// historic CHAPTERS, the trials director (sprint 27) owned the
// TRIALS, and the anchor-chapter director (sprint 28) owned the
// anchor CHAPTERS — but no director owned a hub chapter's BEAT
// ORDER: enter ch. 7, walk J07.1→J07.5a beat by beat, make the
// save-the-child-or-the-building choice at T2B.6 (trials), take
// the field rig at J13B.2, watch Ava die at J15.4, and detect
// that the chapter is done — or enter RV1, walk RV1B.1→RV1B.7
// as Rivers, give or hold the first order, and return to ch. 8.
// This director drives the chapter, from the generated table
// (Kit/tools/gen_hub_data.py — the same 25 chapters, 207 beats,
// 129 choice effects, 8 beat effects, 4 beat notes, and 24
// ending lenses the Python directors hold).
//
// What this class owns:
//   - the chapter walk: EnterChapter / LeaveChapter /
//     AdvanceBeat / NotifyBeatCompleted — the C++ mirror of
//     josh_runtime.py _activate_chapter / _complete /
//     _advance_chapter and josh_beats.next_beat (Josh), and
//     rivers_runtime.py _activate_chapter / _complete /
//     _advance_chapter and rivers_beats.next_beat (Rivers).
//     A chapter's beats ARE its stages, in order: the current
//     beat is the first uncompleted beat of the active
//     chapter's chain, derived from the save's CompletedBeats
//     every time it is read, so no new save field remembers
//     where a chapter stands — a reload resumes at the first
//     uncompleted beat, and a beat completed by another
//     director is picked up the next time the beat is read.
//   - the choice: RecordHubChoice — the C++ mirror of
//     dialogue.py CHOICE_EFFECTS for the hub beats. A choice
//     sets a flag the present remembers (J09.1a:
//     sided_dylan_ch9 / backed_charlie_ch9, read by J11.2a;
//     J12.1a: dylan_opened_up / dylan_saved_it, read by
//     J18.2a; RV1B.3: rivers_order_given / rivers_order_held,
//     read by RV2B.2); it never changes the chapter outcome.
//     The sixteen tone-only dialogue beats (J08.5, J09.1,
//     J09.3, J10.3a, J10.8, J12.3, J13.3a, J14.2a, J15.3a,
//     J17.1, J17.1a, J18.2a, J19.2, J19.3a, JE.2, JE.3) have
//     no CHOICE_EFFECTS entries at all — J19.2 is recorded
//     only (design doc Q1, still Hunter's call), JE.2 is the
//     timed 10 s gala speech, and J13.3 is the one three-tag
//     beat (the_truth / the_plan / dylan, all setting
//     knife_standoff_survived).
//   - the beat effects: ApplyBeatEffect — the C++ mirror of
//     the BEAT_EFFECTS step. The six Rivers recording beats
//     set their recording flag (rivers_recording_1..6,
//     rivers_beats.BEAT_EFFECTS — flag-only, no micro-ripple,
//     no fixed point: memories are not edits). The two Josh
//     specials are the hardcoded lines in
//     josh_runtime._complete (Josh has no BEAT_EFFECTS
//     table): J13B.2 sets field_rig (the field portal rig
//     unlock), J08.9 adds +25 headache (the ripple cost —
//     the crossing). The four story-beat notes (J08.4 the
//     Khan flash, J08.8 Isabella lives, J15.4 Ava's death,
//     J19.4 the UNRESOLVED final shot) carry NO state
//     change — they broadcast on OnHubStoryBeatNoted for the
//     widget to show. J15.4 touches the ava_death fixed
//     point in the Python's FIXED_POINTS list, but _complete
//     does NOT call touch_fixed_point for it: no +25, no
//     teleport, just the line — and this director does the
//     same. The time-travel manager's TouchFixedPoint is
//     deliberately NOT called for any hub beat.
//   - the shift beats: the director checks only the beat id.
//     A Josh shift beat's timeline move (J07.5 S1->S2, J11B.2
//     S2->S2a, J13C.2 S3->S3a, J17.4 S4->S5, J19.4 the final
//     ripple) is the time-travel manager's job — the ripple
//     headache (+25, skipped when the live state already is
//     the target — the GAP-7 rule) is charged there, never
//     here, so it is never applied twice. A Rivers shift beat
//     (the last beat of every Rivers chapter) moves nothing
//     at all: the return is level code's job, using
//     GetNextChapter / GetNextChapterMap.
//   - completion DETECTION: IsChapterComplete reads the
//     save's CompletedBeats (every beat of the chain marked),
//     never a flag — so a chapter completed by another
//     director is detected here the next time it is read.
//     When the last beat completes, FinishChapter broadcasts
//     OnHubChapterCompleted (chapter + next chapter + next
//     map) and clears the active chapter. For a Rivers
//     chapter it first writes rivers_<id>_complete itself
//     (the flag is this director's write, the way
//     rivers_runtime.py writes it directly); a Josh chapter
//     has no completion flag in Python, and there is NO
//     quest link — zero overlap between the hub beats and
//     the quest / historic stage beats — so this director
//     never calls StartQuest and never touches QuestsDone.
//   - the ending lenses: GetEarnedEndingLenses — the C++
//     mirror of epilogue.py ending_for, evaluated live from
//     the save's Flags, GetFarTrust(), the distinct erased
//     quest ids, and the historic-saved count, in
//     ENDING_LENSES order (the primary is the first earned
//     lens). The lenses are earned on main-path dialogue
//     picks — the live rule, exactly as the Python directors
//     implement it. Whether the lenses should need
//     side-quest flags instead is Hunter's call; nothing here
//     re-orders or re-gates them. After every beat completion
//     the director writes the earned set into the save's
//     EndingLensesEarned (the same live-write pattern as the
//     trials director's TrialProgress map), so the persisted
//     copy never lags the live rule — and it does so BEFORE
//     the beat report on the report path, so a checkpoint
//     autosave captures the new lens (the audit-29 ordering).
//   - the progress hook: the HUD hub-progress panel reads the
//     active chapter's name, the current beat's progress text
//     ("Beat 3 of 10 — The Billboard"), and the completed /
//     total beat counts off this director, and the
//     OnHubProgressChanged event fires on every beat or
//     chapter change. No widget layout — the layout is a
//     designer step.
//
// The quest-director split (read this before touching either
// file):
//   - There is none to keep: the data gives no quest link.
//     No hub beat is a quest stage beat, so no quest is
//     accepted on entry, no quest stage advances with the
//     chapter, and no quest completes with it. EnterChapter
//     never calls StartQuest, and this director never touches
//     QuestsDone. The validator enforces both by source
//     inspection.
//   - The game mode's OnBeatCompleted forwards every
//     completed beat to the quest director FIRST, then the
//     historic director, then the trials director, then the
//     anchor-chapter director, then this director — the order
//     is uniform, and a hub beat is a no-op in the first four.
//     A hub dialogue beat played through the dialogue director
//     (game mode PlayDialogue) already set the choice flag
//     (RecordDialoguePick) and reported the beat — this
//     director picks it up through NotifyBeatCompleted and
//     advances without re-setting the flag or re-reporting
//     the beat.
//
// The Josh / Rivers split (read this before driving a chapter):
//   - A Josh chapter SETS the save's CurrentChapter on entry
//     (josh_runtime._activate_chapter calls gs.set_chapter).
//     The C++ writes Save->CurrentChapter directly — NOT the
//     game mode's SetChapter, which resets the headache meter
//     to 0 on a chapter change, and the Python never resets
//     headache on chapter entry. On completion the chapter is
//     NOT advanced here: FinishChapter broadcasts the next
//     Josh chapter and level code enters it (StartHubChapter),
//     which sets CurrentChapter then. That is the same
//     finish-and-shift-apart split as the historic / trials /
//     anchor-chapter directors — the Python's _advance_chapter
//     auto-advances, the C++ broadcasts and lets level code
//     drive, so the map load and the chapter move stay
//     together. At the four trial joints (after 11, 11b, 13b,
//     14) level code checks the trials director FIRST: the
//     live game detours into Trials 4-7 there, and the trials
//     director's returns land on 11b, 12, 13c and 15.
//   - A Rivers chapter NEVER sets the save's chapter
//     (rivers_runtime.py says so plainly: Josh stays on the
//     chapter that unlocked the interlude) and never moves
//     the timeline state. Entering one writes
//     rivers_<id>_open directly onto the save (the Python
//     writes it directly too — no anchor-director handoff),
//     and completing one writes rivers_<id>_complete the
//     same way, before the completion broadcast. The enter
//     gate is the unlock: Josh must have reached the unlock
//     chapter (game_state.py chapter_reached) AND travel must
//     be unlocked (the field rig — the anchor director's
//     IsTravelUnlocked when one is placed, the same
//     computation otherwise). The entry state in the table is
//     the era the interlude is set in, never a gate (RV3 is
//     set in S0 and is entered from ch. 15 in S3a).
//   - A Josh chapter's enter gate is its entry state: the
//     live state must be at or ahead of it in timeline order
//     (the trials director's rule — arrive through the
//     handoff, never behind it). The live state ahead of the
//     entry state is kept, never reset backwards (the Trials
//     2-3 detour arrives at ch. 7 in S1b, ahead of S1).
//
// What it deliberately does NOT own:
//   - the jump to the chapter map: the time-travel manager
//     owns the jump (ECHO-CODE-9 / 12) and the anchor
//     director owns availability — EnterChapter assumes the
//     player is already in the chapter's map (level code
//     calls TravelToAnchor first). This director never calls
//     JumpToAnchor and never loads a map.
//   - the return shift: completing the last beat finishes the
//     chapter here, but setting the chapter and loading the
//     next map is level code's job (game mode SetChapter +
//     the loader, using GetNextChapter / GetNextChapterMap).
//     For ch. E there is no next chapter (NAME_None) — the
//     campaign is complete, and the epilogue walk (JE.4-JE.9,
//     epilogue.py) is the epilogue runtime's, not this
//     director's.
//   - the beat gameplay itself: a beat is completed by level
//     code calling AdvanceBeat (or RecordHubChoice for a
//     choice beat), or by another director completing the
//     beat, which the game mode forwards here through
//     NotifyBeatCompleted. This director does not spawn
//     triggers, run patrols, play dialogue, or run the
//     convoy chase — the encounter / dialogue / cinematic /
//     set-piece directors own their beats, and this one owns
//     the chapter around them. A dialogue beat played through
//     the dialogue director (game mode PlayDialogue) already
//     sets the choice flag (RecordDialoguePick) and reports
//     the beat — the hub director picks it up through
//     NotifyBeatCompleted and advances WITHOUT re-setting the
//     flag or re-reporting the beat. RecordHubChoice is the
//     path for level code driving a choice WITHOUT the
//     dialogue director; the flag Add is idempotent, so a
//     choice recorded twice (dialogue director, then this
//     one) sets the flag once.
//   - the widget layout itself (the WBP_HUD hub-progress
//     panel) — a designer / laptop step, like
//     WBP_DialogueChoice. The HUD exposes the progress
//     (chapter name + beat text + counts) and forwards this
//     director's events; the widget binds to those.
//   - a save-Ava / save-Isabella branch: the fixed points
//     stay fixed (design doc Q2, still Hunter's call). J15.4
//     takes Ava whatever is picked, J19.2 changes nothing
//     yet (design doc Q1), and no hub beat saves anyone.

#pragma once

#include "CoreMinimal.h"
#include "EchoHubData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoHubDirector.generated.h"

class AEchoAnchorDirector;
class AEchoGameMode;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnHubChapterStarted, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnHubBeatCompleted, FName, ChapterId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnHubChapterCompleted, FName, ChapterId, FName, NextChapter, FName, NextMap);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnHubChoiceMade, FName, BeatId, FName, Tag, FName, Flag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnHubStoryBeatNoted, FName, BeatId, FString, Note);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnHubProgressChanged, FName, ChapterId, int32, BeatIndex, int32, BeatCount);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnHubEndingLensEarned, FName, LensId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnHubEndingLensesChanged);

UCLASS()
class ECHO_API AEchoHubDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoHubDirector();

	// Enter a hub chapter (josh_runtime.py _activate_chapter
	// for a Josh chapter, rivers_runtime.py _activate_chapter
	// for a Rivers chapter): the chapter must exist, a save
	// must be loaded, and the chapter must not be complete
	// (every beat already marked). A Josh chapter also needs
	// the live timeline state at or ahead of its entry state
	// in timeline order (S0..S5 — never behind it); a Rivers
	// chapter needs its unlock (Josh has reached the unlock
	// chapter, and travel is unlocked — the field rig). Sets
	// the active chapter. For a Josh chapter it also sets the
	// save's CurrentChapter directly (NOT the game mode's
	// SetChapter, which resets headache — the Python never
	// resets headache on chapter entry). For a Rivers chapter
	// it writes rivers_<id>_open directly onto the save (the
	// Python writes it directly too) and leaves CurrentChapter
	// alone. Entering a new chapter replaces the active one.
	// Broadcasts OnHubChapterStarted and
	// OnHubProgressChanged. False when any check fails — the
	// log says which. The jump to the chapter's map is NOT
	// done here: level code calls TravelToAnchor first. No
	// quest is accepted on entry — the data gives no quest
	// link (this director never calls StartQuest).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Hub")
	bool EnterChapter(FName ChapterId);

	// Leave the active chapter without completing it
	// (josh_runtime._advance_chapter clears STATE, and the
	// return shift is level code's job): clears the active
	// chapter and broadcasts OnHubProgressChanged. The
	// completed beats stand in CompletedBeats, so
	// re-entering resumes at the first uncompleted beat.
	// False when no chapter is active. Writes nothing to
	// the save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Hub")
	bool LeaveChapter();

	// Complete the active chapter's current beat
	// (josh_runtime._complete / rivers_runtime._complete):
	// BeatId must be the current beat — the first
	// uncompleted beat of the active chapter's chain. The
	// beat's effect applies first (recording flag / field
	// rig flag / +25 headache — the BEAT_EFFECTS step),
	// the earned ending lenses are re-derived and written
	// to the save, then the beat reports to the game mode's
	// OnBeatCompleted (mark + autosave check, and the quest
	// director's NotifyBeatCompleted picks it up — a silent
	// no-op for hub beats, ECHO-CODE-24),
	// OnHubBeatCompleted fires, a story-beat note
	// broadcasts when the beat has one (J08.4 / J08.8 /
	// J15.4 / J19.4 — message only, no state change), and
	// when the beat was the chain's last, the chapter
	// finishes (FinishChapter: the Rivers completion flag
	// is written here, OnHubChapterCompleted, active
	// chapter cleared). False when there is no active
	// chapter or BeatId is not the current beat — the log
	// says which. The shift beat's timeline move is NOT
	// done here: level code drives it through the
	// time-travel manager.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Hub")
	bool AdvanceBeat(FName BeatId);

	// Record a choice on the active chapter's current beat
	// and complete the beat (dialogue.py CHOICE_EFFECTS for
	// the hub beats): BeatId must be the current beat and
	// a choice beat, and Tag must be one of its tags
	// ("sided_dylan" / "backed_charlie" for J09.1a,
	// "the_truth" / "the_plan" / "dylan" for J13.3 — all
	// three setting knife_standoff_survived). The choice's
	// flag sets on the save, OnHubChoiceMade fires with the
	// tag, the flag, and the follow-up line, and the beat
	// completes through AdvanceBeat (effect + report +
	// broadcast + finish check). False when the beat is not
	// the current choice beat or the tag is unknown — the
	// log says which. This is the path for level code
	// driving a choice WITHOUT the dialogue director; a beat
	// played through the dialogue director already set the
	// flag and reported the beat, and this director picks
	// it up through NotifyBeatCompleted instead. A tone-only
	// beat (sixteen of them, incl. J19.2 and JE.2) has no
	// entries, so any tag for it refuses here — level code
	// completes it with AdvanceBeat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Hub")
	bool RecordHubChoice(FName BeatId, FName Tag);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here,
	// after the quest, historic, trials, and anchor-chapter
	// directors): when the beat is the active chapter's
	// current beat, the chapter advances WITHOUT re-reporting
	// the beat (it is already marked — that is why this was
	// called) — but the beat's effect STILL applies (the
	// reporting director does not apply BEAT_EFFECTS;
	// josh_runtime._complete does), the ending lenses are
	// re-derived, and a story-beat note still broadcasts. A
	// hub dialogue beat played through the dialogue director
	// is the normal case. No-op for any other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Hub")
	void NotifyBeatCompleted(FName BeatId);

	// True when the id is one of the 25 hub chapters.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	bool IsChapterKnown(FName ChapterId) const;

	// All 25 chapter ids, in runtime order (Josh 7..E, then
	// Rivers RV1..RV7).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetChapterIds() const;

	// The 18 Josh chapter ids, in josh_runtime.py
	// CHAPTER_ORDER (7..E).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetJoshChapterIds() const;

	// The 7 Rivers chapter ids, in rivers_runtime.py
	// CHAPTER_ORDER (RV1..RV7).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetRiversChapterIds() const;

	// True when the chapter is a Rivers interlude (RV1-RV7).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	bool IsRiversChapter(FName ChapterId) const;

	// The active chapter, or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetActiveChapterId() const { return ActiveChapterId; }

	// The active chapter's current beat — the first
	// uncompleted beat of its chain — or NAME_None when no
	// chapter is active or the chain is finished (the chapter
	// is done; FinishChapter clears the active chapter the
	// moment the last beat completes, so this is a
	// just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetCurrentBeat() const;

	// The current beat's objective text (the HUD hub-progress
	// panel shows this), or empty when no chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetCurrentBeatObjective() const;

	// The current beat's 0-based index in the chain, or -1
	// when no chapter is active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	int32 GetCurrentBeatIndex() const;

	// "Beat 3 of 10 — The Billboard": the HUD hub-progress
	// panel's line for the active chapter (index is 1-based
	// here, the way the widget shows it). Empty when no
	// chapter is active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetCurrentBeatProgressText() const;

	// The active chapter's display name ("Two Worlds" /
	// "The Founder"), or empty when no chapter is active.
	// The HUD hub-progress panel shows this with the current
	// beat text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetActiveChapterName() const;

	// The display name for a chapter, or empty for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetChapterName(FName ChapterId) const;

	// The chapter's map ("L_Josh_Riverside" for ch. 7,
	// "L_Rivers_Office" for RV1), or NAME_None for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetChapterMap(FName ChapterId) const;

	// The timeline state the chapter is set in (S1 for ch. 7,
	// S2 for ch. 8, S5 for ch. 18-19 + E) — the era, and for
	// a Josh chapter also the enter gate. Invalid for an
	// unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	ETimelineState GetChapterEntryState(FName ChapterId) const;

	// Who the player plays as ("Josh", "Death Squad operative
	// (Unit 14)", "Rivers", "Josh (Dr. Joshua)"), or empty
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetChapterPlayAs(FName ChapterId) const;

	// The Josh chapter that unlocks a Rivers interlude
	// ("8" for RV1), or NAME_None for a Josh chapter or an
	// unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetUnlockChapter(FName ChapterId) const;

	// The number of beats in a chapter's chain (5–12), or 0
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	int32 GetChapterBeatCount(FName ChapterId) const;

	// How many of a chapter's beats are complete on the save
	// (0 when no save is loaded).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	int32 GetCompletedBeatCount(FName ChapterId) const;

	// True when every beat of the chapter is complete on the
	// save (josh_beats.next_beat returns None). This is the
	// completion DETECTION — it reads CompletedBeats, never
	// a flag, so a chapter finished by another director is
	// detected here. False with no save loaded or for an
	// unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	bool IsChapterComplete(FName ChapterId) const;

	// True when the chapter is open on the save: a Rivers
	// chapter carries its rivers_<id>_open flag; a Josh
	// chapter is open once the save has reached it
	// (chapter_reached — Josh chapters have no open flag in
	// Python).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	bool IsChapterOpen(FName ChapterId) const;

	// Chapters available right now: not complete, and the
	// enter gate holds (a Josh chapter: the live state at or
	// ahead of its entry state; a Rivers chapter: unlocked)
	// — in runtime order (Josh 7..E, then Rivers RV1..RV7).
	// Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetAvailableChapters() const;

	// Chapters whose beats are all complete, in runtime
	// order. Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetCompletedChapters() const;

	// The choice tags for a beat, in table order
	// ("the_truth", "the_plan", "dylan" for J13.3). Empty for
	// a beat with no choices (the sixteen tone-only beats, or
	// any non-dialogue beat).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetChoiceTags(FName BeatId) const;

	// The flag a (beat, tag) pick sets, or NAME_None for an
	// unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetChoiceFlag(FName BeatId, FName Tag) const;

	// The follow-up line for a (beat, tag) pick, or empty
	// for an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetChoiceFollowup(FName BeatId, FName Tag) const;

	// The plain flag a beat sets on completion
	// ("rivers_recording_1" for RV1B.6, "field_rig" for
	// J13B.2), or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetBeatFlag(FName BeatId) const;

	// The headache a beat adds on completion (25.0 for
	// J08.9), or 0.0. The shift beats' ripple headache is
	// NOT here — the time-travel manager charges it.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	float GetBeatHeadacheCost(FName BeatId) const;

	// The story-beat note for a beat ("FLASH: shown, not
	// played. ..." for J08.4), or empty for a beat with no
	// note.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetBeatNote(FName BeatId) const;

	// True when the beat is a shift beat (mechanic "shift...":
	// a Josh live ripple / portal jump / final ripple, or a
	// Rivers return home).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	bool IsShiftBeat(FName BeatId) const;

	// The chapter's shift beat (J07.5 / J11B.2 / J13C.2 /
	// J17.4 / J19.4 for the five Josh chapters that have one,
	// the last beat for a Rivers chapter), or NAME_None for a
	// chapter with no shift beat. The timeline move for it is
	// the time-travel manager's job.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetShiftBeatId(FName ChapterId) const;

	// The beat's checkpoint — where a failed beat restarts
	// the player — and its facing yaw. (0, 0, 0) / 0.0 for
	// an unknown beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FVector GetBeatCheckpointLocation(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	float GetBeatCheckpointYaw(FName BeatId) const;

	// The flags a beat reads (reads_flags), or empty for a
	// beat that reads none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetBeatReadsFlags(FName BeatId) const;

	// A checklist beat's trigger ids (in order) and labels,
	// or empty for a beat with no checklist.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetBeatChecklistTriggers(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FString> GetBeatChecklistLabels(FName BeatId) const;

	// The chapter the game hands to when this chapter
	// finishes: the next Josh chapter in CHAPTER_ORDER
	// ("8" after "7", "E" after "19"), or the unlock chapter
	// for a Rivers chapter ("8" for RV1) — or NAME_None for
	// ch. E, where the campaign is complete. Level code
	// enters it (StartHubChapter) after loading its map;
	// at the four trial joints (after 11, 11b, 13b, 14) level
	// code checks the trials director FIRST.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetNextChapter(FName ChapterId) const;

	// The map the next chapter is on, or NAME_None for ch. E.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetNextChapterMap(FName ChapterId) const;

	// -- Ending lenses (epilogue.py ending_for) --------------------
	// The ending lenses this save earns right now, in
	// ENDING_LENSES order (the primary is the first). Empty
	// with no save loaded — but "quiet_return" is always
	// earned, so a loaded save earns at least one.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	TArray<FName> GetEarnedEndingLenses() const;

	// The primary ending lens (the first earned lens), or
	// NAME_None with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FName GetPrimaryEndingLens() const;

	// True when the save earns the lens right now.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	bool IsEndingLensEarned(FName LensId) const;

	// The title / summary for a lens, or empty for an unknown
	// lens id.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetEndingLensTitle(FName LensId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	FString GetEndingLensSummary(FName LensId) const;

	// How many historic figures the save saved (the count of
	// HISTORIC_SAVE_FLAGS on the save — "remembered" needs
	// 3). 0 with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Hub")
	int32 GetHistoricSavedCount() const;

	// Fired when a chapter is entered (EnterChapter): the
	// chapter id. The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubChapterStarted OnHubChapterStarted;

	// Fired when a chapter beat completes: the chapter and
	// the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubBeatCompleted OnHubBeatCompleted;

	// Fired when a chapter's last beat completes: the chapter,
	// the next chapter (NAME_None for ch. E), and the next
	// map. For a Rivers chapter the rivers_<id>_complete flag
	// is already on the save by then (FinishChapter writes it
	// before this fires) — this event is the broadcast, and
	// the shift itself is level code's job.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubChapterCompleted OnHubChapterCompleted;

	// Fired when a hub choice is recorded (RecordHubChoice):
	// the beat, the tag, the flag set, and the follow-up line.
	// The HUD forwards this so the widget can show the
	// follow-up.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubChoiceMade OnHubChoiceMade;

	// Fired when a story beat completes (J08.4 / J08.8 /
	// J15.4 / J19.4): the beat and the note line. The widget
	// shows the note; nothing else changes.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubStoryBeatNoted OnHubStoryBeatNoted;

	// Fired whenever the hub progress changes (chapter
	// entered / left, beat completed, choice made): the
	// active chapter (NAME_None when none is active), the
	// current beat's 0-based index (-1 when none), and the
	// chapter's beat count. The widget re-reads the progress
	// getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubProgressChanged OnHubProgressChanged;

	// Fired when a beat completion earns a new ending lens:
	// the lens id. The widget re-reads GetEarnedEndingLenses
	// on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubEndingLensEarned OnHubEndingLensEarned;

	// Fired whenever the earned ending-lens set changes
	// (a lens earned, or — on a save load — the set as a
	// whole). The widget re-reads GetEarnedEndingLenses on
	// this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Hub")
	FOnHubEndingLensesChanged OnHubEndingLensesChanged;

protected:
	virtual void BeginPlay() override;

private:
	// The active chapter id, or NAME_None. Runtime state only
	// — the Python josh_runtime / rivers_runtime STATE
	// ["chapter"] is runtime-only too; a reload re-derives
	// the beat from CompletedBeats, and BeginPlay resumes the
	// first started-but-unfinished chapter in runtime order
	// (a chapter with at least one beat complete and at least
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
	// placed none (the travel-unlock check falls back to the
	// same computation then).
	AEchoAnchorDirector* FindAnchorDirector() const;

	// True when travel is unlocked right now (time_travel.py
	// travel_unlocked: the field_rig flag, or the current
	// chapter in 13b..19/E). Consults the anchor director's
	// IsTravelUnlocked when one is placed — the rule lives in
	// exactly one place then — and otherwise runs the same
	// computation (the field_rig flag, or the game mode's
	// current chapter in the rig-chapter list).
	bool IsTravelUnlocked() const;

	// True when a Rivers chapter is unlocked right now
	// (rivers_runtime._unlocked): Josh has reached the unlock
	// chapter (chapter_reached) AND travel is unlocked (the
	// field rig). False for a Josh chapter or an unknown
	// chapter.
	bool IsRiversUnlocked(const FEchoHubChapterSpec& Spec) const;

	// The first uncompleted beat index of a chapter's chain
	// on the save, or -1 when every beat is complete (the
	// chapter is done) — the C++ mirror of
	// josh_beats.next_beat / rivers_beats.next_beat. -1 when
	// there is no save (the beat cannot be derived) or the
	// chapter is unknown.
	int32 GetBeatIndexFromSave(const FEchoHubChapterSpec& Spec) const;

	// Apply a beat's effect on completion (the BEAT_EFFECTS
	// step): a recording flag sets straight onto the save
	// (RVnB.6 / RVnB.7), J13B.2 sets field_rig, J08.9 adds
	// +25 headache. No-op when the beat has no effect. The
	// time-travel manager's TouchFixedPoint is deliberately
	// NOT called here: no hub beat teleports (J15.4's fixed
	// point is a line, not a snap-back).
	void ApplyBeatEffect(FName BeatId, UEchoSaveGame* Save);

	// Broadcast a beat's story note when it has one (J08.4 /
	// J08.8 / J15.4 / J19.4 — message only, no state change).
	// No-op for any other beat.
	void BroadcastBeatNote(FName BeatId) const;

	// Re-derive the earned ending lenses from the save
	// (epilogue.py ending_for, in ENDING_LENSES order) and
	// write the set into the save's EndingLensesEarned — the
	// same live-write pattern as the trials director's
	// TrialProgress map. Fires OnHubEndingLensEarned once per
	// newly earned lens and OnHubEndingLensesChanged when the
	// set changed. No-op with no save. Called BEFORE the beat
	// report on the report path, so a checkpoint autosave
	// captures the new lens (the audit-29 ordering).
	void UpdateEndingLensesOnSave(UEchoSaveGame* Save);

	// The ending lenses a save earns, in ENDING_LENSES order
	// (epilogue.py ending_for, exactly): flag / alt-flag
	// lenses, the saved-count lens (remembered, 3+), the FAR
	// trust lenses (trusted at 6+, ally at 3-5 — an if / elif,
	// so trust >= 6 earns trusted and NOT ally), the erased
	// lens (5+ distinct erased quests), and quiet_return,
	// always. The primary is the first entry.
	TArray<FName> ComputeEarnedEndingLenses(UEchoSaveGame* Save) const;

	// Finish a chapter whose last beat just completed
	// (josh_runtime._advance_chapter / rivers_runtime.
	// _advance_chapter, minus the shift): for a Rivers
	// chapter write rivers_<chapter>_complete directly onto
	// the save (best effort is not needed — the flag is this
	// director's own write, the way rivers_runtime.py
	// writes it); broadcast OnHubChapterCompleted with the
	// chapter, its next chapter, and its next map; clear the
	// active chapter; and broadcast OnHubProgressChanged. It
	// does NOT set the chapter or load the next map — the
	// shift is level code's job.
	void FinishChapter(const FEchoHubChapterSpec& Spec, UEchoSaveGame* Save);

	// Advance one beat, with or without reporting the beat to
	// the game mode. AdvanceBeat reports (the beat was
	// completed HERE); NotifyBeatCompleted does not (the beat
	// was already reported by the director that completed
	// it). Both funnel here so the effect, the lens update,
	// the beat-completed broadcast, the note broadcast, the
	// progress broadcast, and the last-beat -> FinishChapter
	// step happen exactly once per beat.
	bool AdvanceBeatInternal(FName BeatId, bool bReportBeat);

	// Resume the first started-but-unfinished chapter, in
	// runtime order (josh_runtime._reset activates the saved
	// chapter — this director only resumes one that was
	// STARTED, so a fresh save enters nothing here and level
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
