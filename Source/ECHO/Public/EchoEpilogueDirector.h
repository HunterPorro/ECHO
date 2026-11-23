// Epilogue director for ECHO (Unreal 5.8).
//
// ECHO-CODE-35. The first C++ epilogue director — the gap audit 4
// named: the campaign director (sprint 31) strings the chapter
// directors together and carries all 11 ch. E beats in its table,
// and the hub director (sprint 30) owns ch. E up to JE.3, but the
// walk JE.4–JE.9 had no C++ director at all — its beats completed
// only through the game mode's OnBeatCompleted, with no walk, no
// JE.8 choice handling, no face-variant / library-line hook, and
// no progress hook. This director drives the walk: enter the
// epilogue on L_Josh_Riverside in S5 (after JE.3), walk JE.4→JE.9
// beat by beat (the restored bodega, the library, the wall coming
// down, the memorial, the known face, the unveiling again), take
// the JE.8 choice (tone-only — it sets no flag), and finish at
// JE.9 — the campaign's last beat. The table is generated
// (Kit/tools/gen_epilogue_data.py — the same 6 beats, 6 triggers,
// 2 dialogue options, 2 face variants, 40 library lines, 6 anchor
// lines, and 40 historic-save flags the Python directors hold).
//
// What this class owns:
//   - the walk: EnterEpilogue / LeaveEpilogue / AdvanceBeat /
//     NotifyBeatCompleted — the C++ mirror of
//     epilogue_runtime.py _start_walk / _complete and
//     epilogue.py EpilogueWalk.advance. The walk IS one chapter
//     ("E"): the current beat is the first uncompleted beat of
//     the 6-beat chain, derived from the save's CompletedBeats
//     every time it is read, so no new save field remembers
//     where the walk stands — a reload resumes at the first
//     uncompleted beat, and a beat completed by another director
//     is picked up the next time the beat is read.
//   - the gate: the walk unlocks after JE.3
//     (epilogue_runtime._start_walk): the save must be at
//     chapter E with JE.3 complete. It never sets
//     Save->CurrentChapter — the save is already E — and it never
//     moves the timeline state (the walk is S5, the state JE.3
//     already left the world in).
//   - the choice: RecordEpilogueChoice — the C++ mirror of the
//     JE.8 dialogue (epilogue.py DIALOGUE["JE.8"], two options:
//     say_hello / keep_walking). JE.8 is tone-only: there is no
//     CHOICE_EFFECTS entry for it anywhere, so the pick sets NO
//     flag — the variant is in the line the director prints (the
//     face variant), not in a flag. The pick completes the beat
//     (record → report → broadcast → finish check, exactly once).
//     The dialogue director owns the session itself (timing, VO,
//     the save record) — this is the path for level code driving
//     the choice WITHOUT the dialogue director.
//   - the variants: GetFaceVariantLine — the JE.8 stranger line
//     for this save (the squad_knows_josh line when the Squad saw
//     Josh intervene in a historic quest, the default line when
//     they never did); GetLibraryLines — the JE.5 lines for the
//     figures this save actually saved, in quest order (a figure
//     Josh did not save has no line); GetAnchorLines — the JE.5
//     lines for the anchor choices this save actually made, in
//     anchor order. All three are READ-only: the walk reads the
//     save, it never changes the ending.
//   - the ending: GetEarnedEndingLenses / GetPrimaryEndingLens /
//     GetEndingLensTitle / GetEndingLensSummary / GetEndingSummary
//     consult the placed hub director's derivation (epilogue.py
//     ending_for, in ENDING_LENSES order — the live rule,
//     mirrored there, not re-gated here). The ending-lens gating
//     question stays open and undecided. This director never
//     re-derives a lens and never lists one.
//   - the final ripple: GetFinalRippleBeatId / GetFinalRippleFlag
//     / IsFinalRippleResolved — J19.4 (handoff_miami_to_epilogue)
//     is the final ripple and it is UNRESOLVED (design doc Q1).
//     This director never plays it: no ripple, no +25 headache,
//     no teleport. It exposes the beat, the flag
//     (final_ripple_unresolved), and that it is unresolved, so
//     level code never has to guess where the ripple lives.
//   - completion DETECTION: IsEpilogueComplete reads the
//     save's CompletedBeats (every walk beat marked), never a
//     flag — so a walk completed by another director is detected
//     here the next time it is read. When the last beat (JE.9)
//     completes, FinishWalk clears the walk — and the campaign
//     completes through the campaign director: JE.9 is the
//     campaign's last beat (campaign_walk.py CAMPAIGN_BEATS), so
//     the game mode's forward to the campaign director fires
//     OnCampaignCompleted with the primary lens. There is NO
//     second completion event here — this director deliberately
//     has no OnEpilogueCompleted delegate.
//   - the progress hook: the HUD epilogue-progress panel reads
//     the current beat's progress text ("Beat 3 of 6 — The Wall
//     Comes Down"), its objective, the completed / total beat
//     counts, and the primary ending lens off this director, and
//     the OnEpilogueProgressChanged event fires on every beat or
//     walk change. No widget layout — the layout is a designer
//     step.
//
// The hub / campaign split (read this before touching either
// file):
//   - This director never walks a hub beat (JE.1–JE.3 are the
//     hub director's — ch. E's hub table ends at JE.3) and the
//     hub director never walks an epilogue beat (its table has
//     no JE.4–JE.9). The two walks share the chapter id "E" and
//     nothing else: the hub director's EnterChapter("E") walks
//     JE.1–JE.3, this director's EnterEpilogue walks JE.4–JE.9,
//     and the gate between them is JE.3.
//   - The campaign director owns the 214-beat order — this
//     director owns the epilogue beats and the ending, and never
//     duplicates the campaign order. A beat is completed by this
//     director (or the dialogue director, for JE.8) and the
//     campaign director picks the completion up through
//     NotifyBeatCompleted — the game mode's eighth forward, after
//     this director's own — and advances the campaign order
//     without re-reporting the beat (it is already marked).
//   - The ending lenses are earned on main-path dialogue picks
//     and side-quest flags — which picks set which flags is the
//     hub director's choice table and the quest director's
//     chains, not a separate gate here. This director only READS
//     the earned set, from the hub director, when the walk ends
//     (and exposes it live for the HUD).
//
// What it deliberately does NOT own:
//   - the beat gameplay itself: a beat is completed by level
//     code calling AdvanceBeat (or RecordEpilogueChoice for
//     JE.8), or by another director completing the beat, which
//     the game mode forwards here through NotifyBeatCompleted.
//     This director does not spawn triggers, run patrols, play
//     dialogue, or drive the gala — the encounter / dialogue /
//     cinematic directors own their beats, and this one owns the
//     walk around them. A JE.8 session played through the
//     dialogue director is the normal case.
//   - the jump to the walk's map: level code loads
//     L_Josh_Riverside itself (GetWalkMap). This director never
//     calls JumpToAnchor and never loads a map.
//   - any state change at all: no epilogue beat sets a flag,
//     adds headache, touches a fixed point, or plays a ripple —
//     the walk READS the save. There is no BEAT_EFFECTS table
//     for the walk, and this director writes nothing to the save
//     except the beat marks the game mode makes on the report.
//     The validator enforces all of it by source inspection.
//   - the widget layout itself (the WBP_HUD epilogue-progress
//     panel and the ending screen) — a designer / laptop step,
//     like WBP_DialogueChoice. The HUD exposes the progress
//     (beat text + counts + primary lens) and forwards this
//     director's events; the widget binds to those.
//   - a save-Ava / save-Isabella branch: the fixed points stay
//     fixed (design doc Q2, still Hunter's call). J19.4 takes
//     the final shot question with it (design doc Q1), and no
//     epilogue beat saves anyone. The time-travel manager's
//     TouchFixedPoint is deliberately NOT called for any
//     epilogue beat.

#pragma once

#include "CoreMinimal.h"
#include "EchoEpilogueData.h"
#include "EchoTimelineTypes.h"
#include "GameFramework/Actor.h"
#include "EchoEpilogueDirector.generated.h"

class AEchoGameMode;
class AEchoHubDirector;
class UEchoSaveGame;

DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnEpilogueStarted);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnEpilogueBeatCompleted, FName, BeatId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_FourParams(FOnEpilogueChoiceMade, FName, BeatId, FName, Tag, FName, Flag, FString, Followup);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnEpilogueProgressChanged, int32, BeatIndex, int32, BeatCount);

UCLASS()
class ECHO_API AEchoEpilogueDirector : public AActor
{
	GENERATED_BODY()

public:
	AEchoEpilogueDirector();

	// Enter the epilogue walk (epilogue_runtime.py
	// _start_walk): the save must be at chapter E with JE.3
	// complete (the gala finale, which ends on black), and the
	// walk must not be complete already. Sets the walk active
	// and broadcasts OnEpilogueStarted and
	// OnEpilogueProgressChanged. False when any check fails —
	// the log says which. This never sets Save->CurrentChapter
	// (the save is already E) and never moves the timeline
	// state (the walk is S5, the state JE.3 already left the
	// world in). The jump to the walk's map
	// (L_Josh_Riverside) is NOT done here: level code loads
	// it itself (GetWalkMap). No quest is accepted on entry —
	// the data gives no quest link (this director never calls
	// StartQuest).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Epilogue")
	bool EnterEpilogue();

	// Leave the walk without completing it (epilogue_runtime
	// _reset clears STATE on the map change): clears the
	// active walk and broadcasts OnEpilogueProgressChanged.
	// The completed beats stand in CompletedBeats, so
	// re-entering resumes at the first uncompleted beat.
	// False when the walk is not active. Writes nothing to
	// the save.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Epilogue")
	bool LeaveEpilogue();

	// Complete the walk's current beat (epilogue_runtime.py
	// _complete / epilogue.py EpilogueWalk.advance): BeatId
	// must be the current beat — the first uncompleted beat
	// of the 6-beat chain. The beat reports to the game mode's
	// OnBeatCompleted (mark + autosave check, and the campaign
	// director's NotifyBeatCompleted picks it up after this
	// director's own — JE.9 is the campaign's last beat, so
	// the campaign director fires OnCampaignCompleted with the
	// primary lens), OnEpilogueBeatCompleted fires, and when
	// the beat was the chain's last, the walk finishes
	// (FinishWalk: the walk clears — there is no second
	// completion event here, the campaign's
	// OnCampaignCompleted IS the completion event). False
	// when the walk is not active or BeatId is not the current
	// beat — the log says which. This director plays no ripple
	// for any beat: the final ripple (J19.4) is UNRESOLVED
	// (design doc Q1) and belongs to the time-travel manager /
	// campaign director.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Epilogue")
	bool AdvanceBeat(FName BeatId);

	// Record the JE.8 choice and complete the beat
	// (epilogue.py DIALOGUE["JE.8"]): BeatId must be the
	// current beat and JE.8, and Tag must be one of its two
	// options ("say_hello" / "keep_walking"). JE.8 is
	// tone-only — the pick sets NO flag (there is no
	// CHOICE_EFFECTS entry for it anywhere), so
	// OnEpilogueChoiceMade fires with Flag NAME_None and the
	// follow-up is the option's response line, and the beat
	// completes through AdvanceBeat (report + broadcast +
	// finish check). False when the beat is not the current
	// dialogue beat or the tag is unknown — the log says
	// which. This is the path for level code driving the
	// choice WITHOUT the dialogue director; a JE.8 session
	// played through the dialogue director already recorded
	// the pick and reported the beat, and this director picks
	// it up through NotifyBeatCompleted instead. The face
	// variant line (GetFaceVariantLine) is the line the
	// director prints for the stranger — read it, do not
	// branch on it.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Epilogue")
	bool RecordEpilogueChoice(FName BeatId, FName Tag);

	// A beat finished by ANOTHER director (the game mode's
	// OnBeatCompleted forwards every completed beat here,
	// after the quest, historic, trials, anchor-chapter, hub,
	// and intro directors): when the beat is the walk's
	// current beat, the walk advances WITHOUT re-reporting
	// the beat (it is already marked — that is why this was
	// called). A JE.8 session played through the dialogue
	// director is the normal case. No-op for any other beat.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Epilogue")
	void NotifyBeatCompleted(FName BeatId);

	// True when the walk is active (entered, or resumed in
	// BeginPlay).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	bool IsEpilogueActive() const { return bEpilogueActive; }

	// True when the walk is unlocked on the save: chapter E
	// with JE.3 complete (epilogue_runtime._start_walk's
	// gate). False with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	bool IsEpilogueUnlocked() const;

	// The walk's current beat — the first uncompleted beat of
	// its chain — or NAME_None when the walk is not active or
	// the chain is finished (the walk is done; FinishWalk
	// clears the walk the moment the last beat completes, so
	// this is a just-finished edge).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetCurrentBeat() const;

	// The current beat's objective text (the HUD
	// epilogue-progress panel shows this), or empty when the
	// walk is not active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetCurrentBeatObjective() const;

	// The current beat's 0-based index in the chain, or -1
	// when the walk is not active or the chain is finished.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	int32 GetCurrentBeatIndex() const;

	// "Beat 3 of 6 — The Wall Comes Down": the HUD
	// epilogue-progress panel's line for the walk (index is
	// 1-based here, the way the widget shows it). Empty when
	// the walk is not active.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetCurrentBeatProgressText() const;

	// The walk's chapter id ("E") — the chapter the walk
	// shares with the hub director's JE.1–JE.3.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetWalkChapterId() const;

	// The walk's display name ("Echo" — the ch. E name from
	// Docs/josh-arc-plan.md, a descriptive label, not a
	// Hunter-approved title). The HUD epilogue-progress panel
	// shows this with the current beat text.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetWalkChapterName() const;

	// The walk's map (L_Josh_Riverside — the beat map; ch. E
	// files under the gala in game_state.py CHAPTER_MAP).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetWalkMap() const;

	// The timeline state the walk is set in (S5).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	ETimelineState GetWalkEntryState() const;

	// The beat that gates the walk (JE.3 — the gala finale).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetGateBeatId() const;

	// The number of beats in the walk (6).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	int32 GetEpilogueBeatCount() const;

	// How many of the walk's beats are complete on the save
	// (0 when no save is loaded).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	int32 GetCompletedBeatCount() const;

	// True when every beat of the walk is complete on the
	// save (the first uncompleted beat is none). This is the
	// completion DETECTION — it reads CompletedBeats, never
	// a flag, so a walk finished by another director is
	// detected here. False with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	bool IsEpilogueComplete() const;

	// The choice tags for a beat, in table order
	// ("say_hello", "keep_walking" for JE.8). Empty for a
	// beat with no choices (every beat but JE.8).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	TArray<FName> GetChoiceTags(FName BeatId) const;

	// The option line for a (beat, tag) pick, or empty for an
	// unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetChoiceLine(FName BeatId, FName Tag) const;

	// The response line for a (beat, tag) pick, or empty for
	// an unknown pair.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetChoiceResponse(FName BeatId, FName Tag) const;

	// The JE.8 face-variant line for this save (epilogue.py
	// face_variant): the squad_knows_josh line when the Squad
	// saw Josh intervene in a historic quest, the default line
	// when they never did. Empty with no save loaded. Read
	// only — the line never changes the ending.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetFaceVariantLine() const;

	// The JE.5 library lines for the figures this save
	// actually saved, in quest order (epilogue.py
	// library_lines). A figure Josh did not save has no line.
	// Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	TArray<FString> GetLibraryLines() const;

	// The JE.5 anchor lines for the anchor choices this save
	// actually made, in anchor order (epilogue.py
	// anchor_lines). Memories, not ripples — no flag here
	// moves a timeline state. Empty with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	TArray<FString> GetAnchorLines() const;

	// How many historic figures the save saved (the count of
	// HISTORIC_SAVE_FLAGS on the save — "remembered" needs
	// 3). 0 with no save loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	int32 GetHistoricSavedCount() const;

	// The beat's checkpoint — where a failed beat restarts
	// the player — and its facing yaw. (0, 0, 0) / 0.0 for
	// an unknown beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FVector GetBeatCheckpointLocation(FName BeatId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	float GetBeatCheckpointYaw(FName BeatId) const;

	// The beat's map (L_Josh_Riverside for all six), or
	// NAME_None for an unknown beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetBeatMap(FName BeatId) const;

	// The flags a beat reads (reads_flags), or empty for a
	// beat that reads none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	TArray<FName> GetBeatReadsFlags(FName BeatId) const;

	// The beat's trigger name (e.g. "TRG_EP_Bodega"), or
	// NAME_None for an unknown beat. Level code uses it to
	// find the trigger volume that completes the beat.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetBeatTrigger(FName BeatId) const;

	// True when the beat is the walk's dialogue beat (JE.8 —
	// mechanic "dialogue").
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	bool IsDialogueBeat(FName BeatId) const;

	// True when the beat is the walk's last beat (JE.9 — the
	// campaign's last beat). Completing it fires the
	// campaign's OnCampaignCompleted through the campaign
	// director, never a second event here.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	bool IsCampaignCompleteBeat(FName BeatId) const;

	// -- The final ripple (J19.4 — read only, never played) --
	// The final ripple's beat (J19.4 —
	// handoff_miami_to_epilogue). It is NOT an epilogue beat:
	// it belongs to the hub director / time-travel manager.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetFinalRippleBeatId() const;

	// The final ripple's flag (final_ripple_unresolved).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetFinalRippleFlag() const;

	// False — the final ripple is UNRESOLVED (design doc Q1,
	// still Hunter's call). When Hunter decides it, this is
	// the getter that changes; the walk never plays the
	// ripple either way.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	bool IsFinalRippleResolved() const { return false; }

	// -- Ending selection (the hub director's derivation, reused) --
	// The ending lenses this save earns right now, in
	// ENDING_LENSES order (the primary is the first) — read
	// off the placed hub director, never re-derived here.
	// Empty when no hub director is placed.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	TArray<FName> GetEarnedEndingLenses() const;

	// The primary ending lens (the first earned lens), or
	// NAME_None when no hub director is placed or no save is
	// loaded. The ending-lens gating question is NOT decided
	// here — this mirrors the hub director's live rule.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FName GetPrimaryEndingLens() const;

	// The title / summary for a lens, or empty for an unknown
	// lens id — read off the placed hub director.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetEndingLensTitle(FName LensId) const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetEndingLensSummary(FName LensId) const;

	// The ending summary (epilogue.py ending_for's summary):
	// the earned lenses' summaries joined with " / ", in
	// ENDING_LENSES order. Empty when no hub director is
	// placed or no save is loaded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Epilogue")
	FString GetEndingSummary() const;

	// Fired when the walk is entered (EnterEpilogue). The HUD
	// forwards this as its own event.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Epilogue")
	FOnEpilogueStarted OnEpilogueStarted;

	// Fired when a walk beat completes: the beat.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Epilogue")
	FOnEpilogueBeatCompleted OnEpilogueBeatCompleted;

	// Fired when the JE.8 choice is recorded
	// (RecordEpilogueChoice): the beat, the tag, the flag set
	// (NAME_None — JE.8 is tone-only, it sets no flag), and
	// the follow-up line (the option's response). The HUD
	// forwards this so the widget can show the response.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Epilogue")
	FOnEpilogueChoiceMade OnEpilogueChoiceMade;

	// Fired whenever the epilogue progress changes (walk
	// entered / left, beat completed, choice made): the
	// current beat's 0-based index (-1 when none) and the
	// walk's beat count (6). The widget re-reads the progress
	// getters on this.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Epilogue")
	FOnEpilogueProgressChanged OnEpilogueProgressChanged;

protected:
	virtual void BeginPlay() override;

private:
	// True while the walk is active (entered, or resumed in
	// BeginPlay). Runtime state only — the Python
	// epilogue_runtime STATE["walk"] is runtime-only too; a
	// reload re-derives the beat from CompletedBeats, and
	// BeginPlay resumes the walk when at least one beat is
	// complete and at least one is still open (and JE.3 is
	// complete — the gate). A fresh save resumes nothing;
	// level code calls EnterEpilogue.
	bool bEpilogueActive = false;

	// The game mode's current save, or nullptr when the level
	// runs the template game mode (no save) — EnterEpilogue
	// and AdvanceBeat refuse then, and the progress getters
	// read empty / -1, the same way the hub director behaves
	// with no save.
	UEchoSaveGame* FindSaveGame() const;

	// The game mode, or nullptr with the template game mode.
	AEchoGameMode* FindGameMode() const;

	// The placed hub director, or nullptr when the level
	// placed none (the ending-lens consult falls back to
	// empty / NAME_None then).
	AEchoHubDirector* FindHubDirector() const;

	// The first uncompleted beat index of the walk's chain on
	// the save, or -1 when every beat is complete (the walk
	// is done) — the C++ mirror of
	// epilogue.py EpilogueWalk.current. -1 when there is no
	// save (the beat cannot be derived).
	int32 GetBeatIndexFromSave() const;

	// Finish the walk whose last beat just completed
	// (epilogue_runtime._complete, minus the campaign event):
	// clear the walk and broadcast
	// OnEpilogueProgressChanged. The campaign's
	// OnCampaignCompleted already fired by now — the game
	// mode's forward to the campaign director runs inside the
	// beat report, before this call returns — so a listener
	// reading the save on OnCampaignCompleted sees JE.9
	// marked. It does NOT set the chapter or load a map, and
	// it fires NO completion event of its own.
	void FinishWalk();

	// Advance one beat, with or without reporting the beat to
	// the game mode. AdvanceBeat reports (the beat was
	// completed HERE); NotifyBeatCompleted does not (the beat
	// was already reported by the director that completed
	// it). Both funnel here so the beat-completed broadcast,
	// the progress broadcast, and the last-beat -> FinishWalk
	// step happen exactly once per beat.
	bool AdvanceBeatInternal(FName BeatId, bool bReportBeat);

	// Resume a started-but-unfinished walk, in walk order (a
	// fresh save enters nothing here and level code calls
	// EnterEpilogue; a walk whose gate is not met — JE.3 not
	// complete — resumes nothing either). Called in BeginPlay;
	// a no-op when nothing was started or no save is loaded.
	void ResumeStartedWalk();

	// Broadcast the current progress (current beat index,
	// beat count) — called after every enter / leave / beat /
	// choice, so the widget never polls.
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
