// Campaign director for ECHO (Unreal 5.8).
//
// ECHO-CODE-31. The first C++ campaign director — the top-level
// orchestrator: every chapter family now has a director (the
// dialogue director owns dialogue beats, the quest director owns
// quest chains, the anchor director owns anchor state, the
// historic director owns historic chapters, the trials director
// owns trials, the anchor-chapter director owns anchor chapters,
// the hub director owns hub chapters) but nothing strings them
// together into the full campaign. This director does that: the
// 214-beat direct-path order (campaign_walk.py CAMPAIGN_BEATS,
// P -> E), the 31-chapter full order with the six Trials detours
// (game_state.py CHAPTERS), which director owns each chapter,
// the handoff between chapters, the timeline-state progression
// (S0-S5), and the ending selection (the hub director's earned
// ending lenses — reused, never re-derived).
//
// What this class owns:
//   - the campaign ORDER: the 214-beat direct path, in order
//     (campaign_walk.py CAMPAIGN_BEATS — intro 33 + Trial 1 20
//     + Josh 155 + epilogue 6). The current beat is the first
//     unfinished beat of the order, derived from the save's
//     CompletedBeats every time it is read, so no new save field
//     remembers where the campaign stands — a reload resumes at
//     the first unfinished beat, and a beat completed by another
//     director is picked up the next time the order is read.
//     Detour beats (Trials 2-7) are NOT in the order: while the
//     player is on a detour, the campaign's current beat stays
//     on the next direct-path beat — the trials director's own
//     progress line shows the detour, this one shows the
//     campaign.
//   - the chapter TRANSITIONS: which director owns each chapter
//     (Intro / Trials / Hub), the next chapter in the full order
//     (via the detour: 6 -> 6b, 11 -> T4) and on the direct path
//     (6 -> 7, 11 -> 11b), the map each transition lands on, and
//     the game_state.py handoff method that performs it ("" when
//     the transition is a plain chapter activation). Chapter 6
//     has two exits: the detour (handoff_trial1_to_trials2, to
//     6b on L_Trial2_Riverside1978) and the direct one
//     (handoff_trial1_to_s1, to 7 via L_Hub_Lakemont — the hub
//     map — then handoff_hub_to_josh to ch. 7). This director
//     never performs a transition itself: it names the next
//     chapter, the next map, and the handoff, and level code
//     drives it (game mode SetChapter + the loader, checking
//     the trials director first at the four trial joints).
//   - the timeline-state PROGRESSION: the state the player is in
//     while playing each beat (GetStateAtBeat — the chapter's
//     entry state, or the shift ripple's To state for beats after
//     the chapter's shift beat), the state the save should be in
//     right now (GetExpectedTimelineState), and whether the live
//     state matches it (IsTimelineStateInSync — direct path only:
//     a detour legitimately runs ahead, see below). The shift
//     gates themselves are the time-travel manager's
//     (ECHO-CODE-3): CanShiftToNextState /
//     GetNextShiftBlockReason consult the placed manager's
//     CanShiftTo / GetShiftBlockReason for the next ripple's
//     target state — this director never re-implements a gate,
//     never moves the timeline state itself, and never calls
//     ApplyTimelineState.
//   - the ENDING selection: GetEarnedEndingLenses /
//     GetPrimaryEndingLens consult the placed hub director's
//     derivation (epilogue.py ending_for, in ENDING_LENSES
//     order — the live rule, mirrored there, not re-gated
//     here). The ending-lens gating question stays open and
//     undecided. OnCampaignCompleted fires with the primary
//     lens when the last campaign beat (JE.9) completes.
//   - campaign START / RESUME: StartCampaign (a fresh save,
//     chapter P) and ResumeCampaign (from the save's
//     CompletedBeats — the first started-but-unfinished chapter
//     in campaign order), mirroring the chapter directors'
//     BeginPlay resume. BeginPlay resumes the same way.
//   - the progress hook: the HUD campaign-progress panel reads
//     the current chapter's name, the current beat's progress
//     text ("Beat 137 of 214 — The Severed Line"), the current
//     beat's objective, and the completed / total beat counts
//     off this director, and the OnCampaignProgressChanged event
//     fires on every beat or chapter change. No widget layout —
//     the layout is a designer step.
//
// The chapter-director split (read this before touching either
// file):
//   - This director never walks a beat itself. A beat is
//     completed by the owning director (hub / trials / dialogue)
//     or by level code calling the game mode's OnBeatCompleted
//     (the intro chapters, P, 1-5, have no C++ chapter director
//     yet). This director picks the completion up through
//     NotifyBeatCompleted — the game mode's sixth forward, after
//     the hub director — and advances the campaign order without
//     re-reporting the beat (it is already marked).
//   - This director never sets the chapter (no SetChapter — the
//     hub director's rule, ECHO-CODE-30: SetChapter resets the
//     headache meter, and the Python never resets headache on
//     chapter entry; StartCampaign writes Save->CurrentChapter
//     directly, the way the hub director does on entry), never
//     jumps in time (no JumpToAnchor, no RequestTimelineShift),
//     never accepts a quest (no StartQuest, no QuestsDone —
//     there is no quest link: no campaign beat is a quest stage
//     beat), and never touches a fixed point (no
//     TouchFixedPoint). The validator enforces all of it by
//     source inspection.
//   - The timeline state moves only through the time-travel
//     manager (the shift beats' ripples, with the GAP-7 rule)
//     and the chapter activations' silent entry moves (GAP-6:
//     ch. 12 S2a->S3, ch. 16 S3a->S4 — the activation moves the
//     world forward with no ripple wave and no headache, and
//     the Trials detours T5 / T7 DO play those moves as
//     ripples). This director records both moves in its table
//     and exposes them; it performs neither.
//   - The ending lenses are earned on main-path dialogue picks
//     and side-quest flags — which picks set which flags is the
//     hub director's choice table and the quest director's
//     chains, not a separate gate here. This director only
//     READS the earned set, from the hub director, when the
//     campaign ends (and exposes it live for the HUD).
//
// What it deliberately does NOT own:
//   - the beat gameplay itself: a beat is completed by its
//     owning director or by level code, never here. This
//     director does not spawn triggers, run patrols, play
//     dialogue, or run the convoy chase.
//   - the jump to the chapter map or the return shift: level
//     code's job (game mode SetChapter + the loader, using
//     GetNextChapter / GetNextDirectChapter /
//     GetDirectNextChapterMap, and the time-travel manager for
//     the shift). For ch. E there is no next chapter
//     (NAME_None) — the campaign is complete.
//   - the Rivers interludes (RV1-RV7), the anchor chapters
//     (A2-A4), and the historic chapters (H1-H40): they are not
//     campaign chapters and are never in the campaign order.
//     They unlock in their own directors; the campaign order
//     never walks them.
//   - the widget layout itself (the WBP_HUD campaign-progress
//     panel) — a designer / laptop step, like WBP_DialogueChoice.
//     The HUD exposes the progress (chapter name + beat text +
//     counts) and forwards this director's events; the widget
//     binds to those.
//   - a save-Ava / save-Isabella branch: the fixed points stay
//     fixed (design doc Q2, still Hunter's call). J15.4 takes
//     Ava whatever is picked, J19.2 changes nothing yet
//     (design doc Q1), and no campaign beat saves anyone.

#pragma once

#include "CoreMinimal.h"
#include "EchoCampaignData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "TimeTravelManager.h"
#include "EchoCampaignDirector.generated.h"

class AEchoGameMode;
class AEchoHubDirector;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnCampaignStarted, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnCampaignResumed, FName, ChapterId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCampaignBeatCompleted, FName, ChapterId, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnCampaignChapterChanged, FName, OldChapter, FName, NewChapter);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnCampaignChapterCompleted, FName, ChapterId, FName, NextChapter, FName, NextDirectChapter, FName, NextMap);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnCampaignCompleted, FName, PrimaryLens);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnCampaignProgressChanged, FName, ChapterId, int32, BeatIndex, int32, BeatCount);

UCLASS()
class ECHO_API AEchoCampaignDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoCampaignDirector();

	// Start the campaign on a fresh save (campaign_walk.py
	// walk_campaign starts on a fresh GameState, chapter P,
	// S0): the save must have no campaign beat complete yet
	// (otherwise ResumeCampaign is the call — a started
	// campaign is resumed, never restarted), and no campaign
	// must already be active here. Sets the active chapter to
	// "P" and writes Save->CurrentChapter directly — NOT the
	// game mode's SetChapter, which resets the headache meter
	// (the hub director's rule, ECHO-CODE-30; a fresh save
	// has headache 0 either way, but the write stays direct
	// so the two directors never disagree about it).
	// Broadcasts OnCampaignStarted and
	// OnCampaignProgressChanged. False when any check fails —
	// the log says which. Level code then plays the intro
	// (the intro chapters have no C++ director yet; their
	// beats complete through the game mode's OnBeatCompleted,
	// dialogue beats through the dialogue director).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Campaign")
	bool StartCampaign();

	// Resume the campaign from the save's CompletedBeats (the
	// chapter directors' BeginPlay resume, applied to the
	// campaign order): the first chapter in campaign order
	// with at least one beat complete and at least one still
	// open becomes the active chapter. A fresh save resumes
	// nothing (level code calls StartCampaign); a completed
	// campaign resumes nothing either. Broadcasts
	// OnCampaignResumed and OnCampaignProgressChanged. False
	// when nothing was started — the log says which.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Campaign")
	bool ResumeCampaign();

	// Leave the campaign without completing it (the chapter
	// directors' LeaveChapter, applied to the campaign):
	// clears the active chapter and broadcasts
	// OnCampaignProgressChanged. The completed beats stand in
	// CompletedBeats, so resuming picks up at the first
	// unfinished beat. False when no campaign is active.
	// Writes nothing to the save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Campaign")
	bool LeaveCampaign();

	// A beat finished by ANOTHER director or by level code
	// (the game mode's OnBeatCompleted forwards every
	// completed beat here, after the quest, historic, trials,
	// anchor-chapter, and hub directors): when the beat is in
	// the 214-beat campaign order, the campaign advances —
	// OnCampaignBeatCompleted fires, and when the beat was its
	// chapter's last, OnCampaignChapterCompleted fires with
	// the chapter, its next chapter (full order), its next
	// direct chapter, and the direct next map; when the beat
	// was the campaign's last (JE.9), OnCampaignCompleted
	// fires with the primary ending lens (read off the hub
	// director — never re-derived here). The active chapter
	// follows the derived current chapter, broadcasting
	// OnCampaignChapterChanged when it moves. No-op for any
	// other beat (a detour beat, a Rivers beat, an anchor /
	// historic / quest beat) — the campaign order never walks
	// them, so completing one changes nothing here. This
	// never re-reports the beat (it is already marked) and
	// never writes the save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Campaign")
	void NotifyBeatCompleted(FName BeatId);

	// True when the id is one of the 31 campaign chapters.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsChapterKnown(FName ChapterId) const;

	// All 31 chapter ids, in full order (game_state.py
	// CHAPTERS — detours included).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	TArray<FName> GetChapterIds() const;

	// The 25 direct-path chapter ids, in campaign order
	// (campaign_walk.py CAMPAIGN_CHAPTERS, P -> E).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	TArray<FName> GetCampaignChapterIds() const;

	// The 6 detour chapter ids (6b, 6c, T4-T7), in full order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	TArray<FName> GetDetourChapterIds() const;

	// True when the chapter is a detour chapter (6b, 6c,
	// T4-T7): in the full order but NOT in the campaign order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsDetourChapter(FName ChapterId) const;

	// The active chapter (set by StartCampaign /
	// ResumeCampaign, advanced by NotifyBeatCompleted), or
	// NAME_None when the campaign was never started in this
	// session. The derived current chapter (GetCurrentChapter)
	// is the arbiter — this is the entered / resumed marker,
	// the same split as the chapter directors' active ids.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetActiveChapterId() const { return ActiveChapterId; }

	// The current chapter — the chapter of the first
	// unfinished campaign beat — or NAME_None when the
	// campaign is complete or no save is loaded. Derived
	// from CompletedBeats every time it is read, so a beat
	// completed by another director is picked up at once.
	// During a Trials detour this is the NEXT direct-path
	// chapter (the detour's beats are not in the order) —
	// the trials director's own progress line shows the
	// detour itself.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetCurrentChapter() const;

	// The current campaign beat — the first unfinished beat
	// of the 214-beat order — or NAME_None when the campaign
	// is complete or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetCurrentCampaignBeat() const;

	// The current beat's 0-based index in the 214-beat order,
	// or -1 when the campaign is complete or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	int32 GetCurrentBeatIndex() const;

	// "Beat 137 of 214 — The Severed Line": the HUD
	// campaign-progress panel's line (index is 1-based here,
	// the way the widget shows it). Empty when the campaign
	// is complete or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FString GetCurrentBeatProgressText() const;

	// The current beat's objective text (the HUD
	// campaign-progress panel shows this), or empty when the
	// campaign is complete or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FString GetCurrentBeatObjective() const;

	// The current chapter's display name ("The Unveiling" /
	// "Two Worlds"), or empty when the campaign is complete
	// or no save is loaded. The HUD campaign-progress panel
	// shows this with the current beat text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FString GetCurrentChapterName() const;

	// The display name for a chapter, or empty for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FString GetChapterName(FName ChapterId) const;

	// Which chapter director owns a chapter's beats (Intro /
	// Trials / Hub), or Intro for an unknown chapter. The
	// intro chapters have no C++ director yet — the owner
	// tells level code that, it does not walk the beats.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ECampaignChapterOwner GetChapterOwner(FName ChapterId) const;

	// The trial id ("T1".."T7") for a Trials chapter, or
	// NAME_None for an Intro / Hub chapter or an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetChapterTrialId(FName ChapterId) const;

	// The chapter's map (game_state.py CHAPTER_MAP), or
	// NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetChapterMap(FName ChapterId) const;

	// The timeline state the chapter is set in (S0 for P,
	// 1-6, S1 for ch. 7, S5 for ch. 18-19 + E) — the era,
	// and the state a chapter-select load starts in. Invalid
	// for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetChapterEntryState(FName ChapterId) const;

	// The state the direct path arrives in before the
	// chapter's entry move (S2a for ch. 12, S3a for ch. 16 —
	// the arrive state of every other chapter is its entry
	// state). Invalid for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetChapterArriveState(FName ChapterId) const;

	// The state a direct-path chapter activation silently
	// moves FROM (GAP-6: S2a for ch. 12, S3a for ch. 16),
	// or Invalid for a chapter whose activation moves
	// nothing. The move has no ripple wave and no headache.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetChapterSilentEntryMoveFrom(FName ChapterId) const;

	// The timeline state a Trials detour arrives in
	// (DETOUR_ARRIVALS: S1b for ch. 7, S2a for ch. 11b, S3a
	// for ch. 13c, S4 for ch. 15), or Invalid for a chapter
	// with no detour arrival. The live state is AHEAD of the
	// entry state there, and is kept, never reset backwards.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetChapterDetourEntryState(FName ChapterId) const;

	// The beat whose completion marks the detour arrival
	// (T3B.12 for ch. 7, T4B.7 for ch. 11b, T6B.7 for ch.
	// 13c, T7B.7 for ch. 15), or NAME_None.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetChapterDetourBeat(FName ChapterId) const;

	// The number of beats in a chapter's chain (5-30), or 0
	// for an unknown chapter. Ch. E counts 11 (the Josh E
	// beats JE.1-JE.3 plus the epilogue walk JE.4-JE.9) —
	// the hub director's ch. E table ends at JE.3, this one
	// does not.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	int32 GetChapterBeatCount(FName ChapterId) const;

	// How many of a chapter's beats are complete on the save
	// (0 when no save is loaded).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	int32 GetCompletedBeatCount(FName ChapterId) const;

	// True when every beat of the chapter is complete on the
	// save. This is the completion DETECTION — it reads
	// CompletedBeats, never a flag, so a chapter finished by
	// another director is detected here. False with no save
	// loaded or for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsChapterComplete(FName ChapterId) const;

	// True when every one of the 214 campaign beats is
	// complete on the save. False with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsCampaignComplete() const;

	// How many of the 214 campaign beats are complete on the
	// save (0 when no save is loaded). Detour beats never
	// count — they are not in the order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	int32 GetCampaignCompletedBeats() const;

	// The campaign's total beat count (214), or 0 when the
	// table is empty (never for the generated table).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	int32 GetCampaignTotalBeats() const;

	// Campaign progress, 0.0-100.0 (completed / 214). 0.0
	// with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	float GetCampaignProgressPercent() const;

	// The chapter a beat belongs to, or NAME_None for a beat
	// in no chapter's chain (a Rivers / anchor / historic /
	// quest beat).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetChapterForBeat(FName BeatId) const;

	// True when the beat is in the 214-beat campaign order.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsCampaignBeat(FName BeatId) const;

	// The chapter's first beat ("P01" / "B01" / "J07.1" /
	// "JE.1"), or NAME_None for an unknown chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetChapterFirstBeat(FName ChapterId) const;

	// The chapter's last beat, or NAME_None for an unknown
	// chapter.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetChapterLastBeat(FName ChapterId) const;

	// The chapter the game hands to when this chapter
	// finishes, in the full CHAPTERS order (via the detour:
	// "6b" after "6", "T4" after "11"), or NAME_None for
	// ch. E, where the campaign is complete. Level code
	// checks the trials director first at the four trial
	// joints — the full-order next chapter IS the detour
	// there, so following it literally takes the detour.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetNextChapter(FName ChapterId) const;

	// The next chapter on the direct path (campaign_walk.py
	// CAMPAIGN_CHAPTERS order: "7" after "6", "11b" after
	// "11"), or NAME_None for ch. E.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetNextDirectChapter(FName ChapterId) const;

	// The map the full-order transition lands on (the
	// handoff's return map, or the next chapter's CHAPTER_MAP
	// map for a plain activation), or NAME_None for ch. E.
	// Ch. 6's is L_Trial2_Riverside1978 (the detour).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetNextChapterMap(FName ChapterId) const;

	// The map the direct-path transition lands on, or
	// NAME_None for ch. E. Ch. 6's is L_Hub_Lakemont (the
	// hub map — then handoff_hub_to_josh to ch. 7).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetDirectNextChapterMap(FName ChapterId) const;

	// The game_state.py handoff method that performs the
	// full-order transition out of this chapter (e.g.
	// "handoff_josh_to_trial4" for ch. 11), or NAME_None
	// when the transition is a plain chapter activation.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetHandoffMethod(FName ChapterId) const;

	// The game_state.py handoff method for the direct-path
	// transition (e.g. "handoff_trial1_to_s1" for ch. 6),
	// or NAME_None when it is a plain chapter activation.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetDirectHandoffMethod(FName ChapterId) const;

	// True when the beat is its chapter's shift-trigger beat
	// (mechanic / trigger kind "shift": S04, B11, T2B.11,
	// T3B.10, J07.5, T4B.6, J11B.2, T5B.6, J13C.2, T6B.6,
	// T7B.6, J17.4, J19.4).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsShiftBeat(FName BeatId) const;

	// The chapter's shift beat, or NAME_None for a chapter
	// with no shift beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetShiftBeatId(FName ChapterId) const;

	// The shift beat's timeline move (from its trigger's
	// ripple, or the handoff's to_state for B11): S1->S2 for
	// J07.5. Invalid / Invalid when the shift beat carries
	// no ripple (S04: the portal into Trial 1; J19.4: the
	// UNRESOLVED final ripple — design doc Q1).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetShiftRippleFrom(FName ChapterId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetShiftRippleTo(FName ChapterId) const;

	// -- Timeline-state progression (ECHO-CODE-3 gates, reused) --
	// The timeline state the player is in while playing this
	// beat (the direct path): the chapter's entry state, or
	// the shift ripple's To state for a beat AFTER the
	// chapter's shift beat (the shift beat itself still plays
	// in the From state — the ripple lands on its
	// completion). B11 plays in S0, B12 in S1; J07.5 plays in
	// S1, J07.6 in S2; every ch. 12 beat plays in S3 (the
	// silent entry move happened at activation). Invalid for
	// a beat in no chapter's chain.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetStateAtBeat(FName BeatId) const;

	// The timeline state the save should be in right now —
	// the state while playing the current campaign beat, or
	// S5 when the campaign is complete. Invalid with no save
	// loaded. Direct path only: a detour legitimately runs
	// ahead (see IsTimelineStateInSync).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetExpectedTimelineState() const;

	// True when the save's live timeline state matches the
	// expected state (GetExpectedTimelineState). A mismatch
	// on the direct path is a bug (the state moved without a
	// beat, or a beat completed without its shift); a
	// mismatch while the save's current chapter is a detour
	// chapter (6b, 6c, T4-T7) is EXPECTED — the detour's
	// arrival state is ahead of the direct path by design —
	// so this returns true then, and level code reads
	// GetChapterDetourEntryState for the detour's own
	// expectation. False with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	bool IsTimelineStateInSync() const;

	// The next shift beat at or after the current campaign
	// beat in the 214-beat order that carries a ripple (B11,
	// J07.5, J11B.2, J13C.2, J17.4 on the direct path), or
	// NAME_None when no shift is left (the campaign is done,
	// or only J19.4's rippless final ripple remains).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetNextShiftBeat() const;

	// The next shift's target state (the ripple's To state),
	// or Invalid when there is no next shift beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineState GetNextShiftTargetState() const;

	// Is the next shift allowed right now? Consults the
	// placed time-travel manager's CanShiftTo for the next
	// shift's target state — the beat gate (ECHO-CODE-3),
	// the FAR-trust gate, and the chapter gate live there,
	// never here. NoGameMode when no manager is placed;
	// UnknownState when there is no next shift beat. The
	// level code marks the shift beat complete and then
	// requests the shift, the same order the Python director
	// plays the trigger.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	ETimelineShiftResult CanShiftToNextState() const;

	// Why would the next shift be refused, in words the HUD
	// can show? Consults the placed manager's
	// GetShiftBlockReason. Empty text when the shift is
	// allowed, when no manager is placed, or when there is
	// no next shift beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FText GetNextShiftBlockReason() const;

	// -- Ending selection (the hub director's derivation, reused) --
	// The ending lenses this save earns right now, in
	// ENDING_LENSES order (the primary is the first) — read
	// off the placed hub director, never re-derived here.
	// Empty when no hub director is placed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	TArray<FName> GetEarnedEndingLenses() const;

	// The primary ending lens (the first earned lens), or
	// NAME_None when no hub director is placed or no save is
	// loaded. The ending-lens gating question is NOT decided
	// here — this mirrors the hub director's live rule.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Campaign")
	FName GetPrimaryEndingLens() const;

	// Fired when the campaign starts (StartCampaign): the
	// chapter id ("P"). The HUD forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignStarted OnCampaignStarted;

	// Fired when the campaign resumes from a save
	// (ResumeCampaign, and BeginPlay's resume): the chapter
	// resumed at.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignResumed OnCampaignResumed;

	// Fired when a campaign beat completes: the chapter and
	// the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignBeatCompleted OnCampaignBeatCompleted;

	// Fired when the derived current chapter moves (a beat
	// completion lands the campaign in a new chapter): the
	// old chapter and the new one (NAME_None when the
	// campaign just completed).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignChapterChanged OnCampaignChapterChanged;

	// Fired when a chapter's last beat completes: the
	// chapter, its next chapter in the full order, its next
	// chapter on the direct path, and the direct next map
	// (the map the campaign lands on when following the
	// direct path — level code checks the trials director
	// first at the four trial joints, where the full-order
	// next chapter IS the detour).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignChapterCompleted OnCampaignChapterCompleted;

	// Fired when the campaign's last beat (JE.9) completes:
	// the primary ending lens (read off the hub director).
	// The widget reads the earned set off
	// GetEarnedEndingLenses on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignCompleted OnCampaignCompleted;

	// Fired whenever the campaign progress changes (campaign
	// started / resumed / left, beat completed, chapter
	// changed): the active chapter (NAME_None when none is
	// active), the current beat's 0-based index in the
	// 214-beat order (-1 when the campaign is complete), and
	// the campaign's total beat count (214). The widget
	// re-reads the progress getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Campaign")
	FOnCampaignProgressChanged OnCampaignProgressChanged;

protected:
	virtual void BeginPlay() override;

private:
	// The active chapter id, or NAME_None. Runtime state only
	// — the Python directors keep the active chapter in
	// runtime STATE too; a reload re-derives the beat from
	// CompletedBeats, and BeginPlay resumes the first
	// started-but-unfinished chapter in campaign order (a
	// chapter with at least one beat complete and at least
	// one still open). One campaign at a time: the current
	// beat is the first unfinished beat of the 214-beat
	// order, whatever the active chapter says — the active
	// chapter is the entered / resumed marker, the derived
	// current chapter is the arbiter.
	FName ActiveChapterId = NAME_None;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — StartCampaign
	// and ResumeCampaign refuse then, and the progress getters
	// read empty / -1, the same way the hub director behaves
	// with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The placed hub director, or nullptr when the level
	// placed none (the ending-lens consult falls back to
	// empty / NAME_None then).
	AEchoHubDirector* FindHubDirector() const;

	// The placed time-travel manager, or nullptr when the
	// level placed none (the shift-gate consult falls back
	// to NoGameMode then).
	ATimeTravelManager* FindTimeTravelManager() const;

	// The first uncompleted beat index of a chapter's chain
	// on the save, or -1 when every beat is complete (the
	// chapter is done) — the C++ mirror of
	// josh_beats.next_beat / trials_beats.next_beat. -1 when
	// there is no save (the beat cannot be derived) or the
	// chapter is unknown.
	int32 GetBeatIndexFromSave(const FEchoCampaignChapterSpec& Spec) const;

	// The current chapter, derived from the save's
	// CompletedBeats (the chapter of the first unfinished
	// campaign beat), or NAME_None when the campaign is
	// complete or no save is loaded. GetCurrentChapter is
	// the public face of this; UpdateActiveChapterFromSave
	// is the writer that keeps ActiveChapterId in step.
	FName GetCurrentChapterFromSave() const;

	// Bring ActiveChapterId in step with the derived current
	// chapter after a beat completion: when the derived
	// chapter differs from the stored one, broadcast
	// OnCampaignChapterChanged (old, new) and store the new
	// one. No-op when the chapter did not move. Called by
	// NotifyBeatCompleted only — the chapter directors never
	// call it, and it never writes the save.
	void UpdateActiveChapterFromSave();

	// Resume the first started-but-unfinished chapter, in
	// campaign order (the chapter directors' BeginPlay
	// resume, applied to the campaign order). Called in
	// BeginPlay; a no-op when nothing was started, the
	// campaign is complete, or no save is loaded.
	void ResumeStartedCampaign();

	// Broadcast the current progress (active chapter,
	// current beat index in the 214-beat order, total beats)
	// — called after every start / resume / leave / beat /
	// chapter change, so the widget never polls.
	void BroadcastProgressChanged();
};
