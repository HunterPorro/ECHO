// Campaign data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_campaign_data.py
// The Python directors are the source of truth
// (campaign_walk.py CAMPAIGN_BEATS / CAMPAIGN_CHAPTERS — the
// 214-beat direct-path walk, P -> E; game_state.py CHAPTERS /
// CHAPTER_MAP / DETOUR_ARRIVALS / the handoff methods +
// constants — the 31-chapter full order with the six Trials
// detours; intro_beats.py / trial1_beats.py / trials_beats.py /
// josh_beats.py / epilogue.py for the beat tables; timeline.py
// ORDER; state_diffs.py FULL_LADDER — 31 chapters, 363 beats,
// 214 campaign beats, 13 shift beats, 11 ripples, 2 silent
// entry moves). This file mirrors every campaign chapter, so
// the C++ campaign director (code sprint 31) strings the
// chapter directors together into the full campaign. Plain
// member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate
// rules.
//
// A chapter's beats ARE its stages, in order — the same rule
// every chapter director uses (the current beat is the first
// uncompleted beat of the chain, derived from the save's
// CompletedBeats). The campaign director never walks a beat
// itself: it owns the ORDER (the 214-beat direct path) and the
// TRANSITIONS (which director owns each chapter, and the
// handoff between them), and the chapter directors own the
// walking. A reload resumes at the first unfinished campaign
// beat, and a beat completed by another director is picked up
// the next time the order is read.
//
// The two chapter orders: CHAPTERS (game_state.py, 31 — the
// full order, detours included: P, 1-5, 6, 6b, 6c, 7-11, T4,
// 11b, T5, 12-13b, T6, 13c, 14, T7, 15-19, E) and the campaign
// order (campaign_walk.py, 25 — the direct path, no detours).
// NextChapter follows the full order (chapter 6 -> 6b, chapter
// 11 -> T4); NextDirectChapter follows the direct path
// (chapter 6 -> 7, chapter 11 -> 11b). The handoff method is
// the game_state.py method that performs the transition, or
// NAME_None when it is a plain chapter activation. Chapter 6
// has two exits: the detour (handoff_trial1_to_trials2, to 6b
// on L_Trial2_Riverside1978) and the direct one
// (handoff_trial1_to_s1, to 7 via L_Hub_Lakemont — the hub map
// — then handoff_hub_to_josh to ch. 7 on L_Josh_Riverside).
//
// The timeline-state progression: EntryState is the
// CHAPTER_MAP state (the state the chapter is SET in);
// ArriveState is the state the direct path arrives in before
// the entry move; SilentEntryMoveFrom is set only when the
// entry state is ahead of the arrive state (GAP-6: ch. 12
// S2a->S3, ch. 16 S3a->S4 — the chapter activation moves the
// world forward with no ripple wave and no headache, and the
// Trials detours T5 / T7 DO play those moves as ripples);
// ShiftBeat is the chapter's shift-trigger beat and RippleFrom
// / RippleTo its timeline move (S04 and J19.4 carry NO ripple:
// S04 is the portal into Trial 1, J19.4 is the UNRESOLVED
// final ripple — design doc Q1; B11's S0->S1 ripple is the
// handoff's, not its trigger's). DetourEntryState / DetourBeat
// are the DETOUR_ARRIVALS for chapters reached through a
// trial (7: S1b via T3B.12, 11b: S2a via T4B.7, 13c: S3a via
// T6B.7, 15: S4 via T7B.7) — the live state is AHEAD of the
// entry state there, and is kept, never reset backwards.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// Which chapter director owns a campaign chapter.
UENUM(BlueprintType)
enum class ECampaignChapterOwner : uint8
{
	// The intro chapters (P, 1-5): no C++ chapter director
	// walks them yet. The campaign director names the owner
	// so level code knows that; it never walks the beats
	// itself, and the intro beats complete through the game
	// mode's OnBeatCompleted (dialogue beats through the
	// dialogue director).
	Intro UMETA(DisplayName = "Intro (no C++ director)"),
	// The trials chapters (6, 6b, 6c, T4-T7): the trials
	// director (AEchoTrialsDirector), TrialId T1..T7.
	Trials UMETA(DisplayName = "Trials director"),
	// The hub chapters (7-19 + E): the hub director
	// (AEchoHubDirector) — the Josh arc, Rivers interludes
	// excluded (RV1-RV7 are not campaign chapters).
	Hub UMETA(DisplayName = "Hub director")
};

// One beat of the campaign order (campaign_walk.py
// CAMPAIGN_BEATS). The order entry carries the beat's name
// and objective so the HUD campaign-progress line can show
// them without asking another director; the trigger,
// mechanic, checkpoint and choice data stay with the owning
// director's table.
struct FEchoCampaignBeatSpec
{
	// Beat id, e.g. "P01" / "B11" / "J13C.2" / "JE.9" — in
	// campaign order, P -> E.
	FName BeatId;

	// Chapter id, e.g. "P" / "6" / "13c" / "E".
	FName ChapterId;

	// Beat name, e.g. "The Final Ripple".
	FString Name;

	// The objective text, as printed on screen.
	FString Objective;
};

// One campaign chapter (game_state.py CHAPTERS + CHAPTER_MAP +
// DETOUR_ARRIVALS + the handoff methods). The 31 chapters in
// full order; the 25 direct-path chapters are the campaign
// order, the 6 detour chapters (6b, 6c, T4-T7) are the Trials
// detours the direct path skips.
struct FEchoCampaignChapterSpec
{
	// Chapter id, e.g. "P" / "6b" / "13c" / "E".
	FName ChapterId;

	// Display name, e.g. "The Unveiling" (P) / "The Fire of
	// '78" (6b) / "The Tether" (13b) — from the
	// Docs/intro-plan.md beat map (intro), the trials
	// director's names (trials), or the Docs/josh-arc-plan.md
	// beat map (Josh). A descriptive label from those files,
	// not a Hunter-approved title; flagged as such in
	// Docs/cpp-campaign-director.md.
	FString Name;

	// Which chapter director owns this chapter's beats.
	ECampaignChapterOwner Owner = ECampaignChapterOwner::Intro;

	// The trial id ("T1".."T7") for a Trials chapter, or
	// NAME_None for an Intro / Hub chapter.
	FName TrialId;

	// The chapter's map (game_state.py CHAPTER_MAP), e.g.
	// "L_Prologue_Gala" for P and E, "L_Josh_Riverside" for
	// ch. 7. Ch. 2 spans two maps (R01 plays at home, R02/R03
	// at the funeral) and ch. E's epilogue beats play on
	// Riverside — the map here is the CHAPTER_MAP map, the one
	// the chapter files under.
	FName Map;

	// The timeline state the chapter is SET in (CHAPTER_MAP),
	// e.g. S0 for P, 1-6, S1 for ch. 7, S5 for ch. 18-19 + E.
	ETimelineState EntryState = ETimelineState::Invalid;

	// The timeline state a Trials detour arrives in
	// (DETOUR_ARRIVALS): S1b for ch. 7 (via T3B.12), S2a for
	// ch. 11b (via T4B.7), S3a for ch. 13c (via T6B.7), S4
	// for ch. 15 (via T7B.7). Invalid for every other chapter
	// — the live state is the entry state there, never ahead.
	ETimelineState DetourEntryState = ETimelineState::Invalid;

	// The beat whose completion marks the detour arrival
	// (T3B.12 for ch. 7, T4B.7 for ch. 11b, T6B.7 for ch.
	// 13c, T7B.7 for ch. 15), or NAME_None.
	FName DetourBeat;

	// The chapter's beats, in order (363 across the 31
	// chapters: intro 33 + Trial 1 20 + Trials 2-7 149 +
	// Josh 155 + epilogue 6). Ch. E is the Josh E beats
	// (JE.1-JE.3) plus the epilogue walk (JE.4-JE.9) — the
	// hub director's ch. E table ends at JE.3, this one does
	// not.
	TArray<FName> Beats;

	// True for a detour chapter (6b, 6c, T4-T7): it is in the
	// full CHAPTERS order but NOT in the campaign order.
	bool bIsDetour = false;

	// The next chapter in the full CHAPTERS order (via the
	// detour: 6 -> 6b, 11 -> T4, 11b -> T5, 13b -> T6, 14 ->
	// T7), or NAME_None for ch. E, where the campaign ends.
	FName NextChapter;

	// The next chapter on the direct path (campaign_walk.py
	// CAMPAIGN_CHAPTERS order: 6 -> 7, 11 -> 11b, 11b -> 12,
	// 13b -> 13c, 14 -> 15), or NAME_None for ch. E.
	FName NextDirectChapter;

	// The map the full-order transition lands on (the
	// handoff's return map, or the next chapter's CHAPTER_MAP
	// map for a plain activation). Ch. 6's is
	// L_Trial2_Riverside1978 (the detour); its direct map is
	// L_Hub_Lakemont.
	FName NextMap;

	// The map the direct-path transition lands on (the direct
	// handoff's return map, or the next direct chapter's
	// CHAPTER_MAP map for a plain activation).
	FName DirectNextMap;

	// The game_state.py handoff method that performs the
	// full-order transition out of this chapter (e.g.
	// "handoff_josh_to_trial4" for ch. 11), or NAME_None
	// when the transition is a plain chapter activation (the
	// intro / Josh / trials runtime's _advance_chapter).
	FName HandoffMethod;

	// The game_state.py handoff method for the direct-path
	// transition (e.g. "handoff_trial1_to_s1" for ch. 6), or
	// NAME_None when it is a plain chapter activation — or
	// the same method as HandoffMethod when the two paths
	// share the transition (5->6, 17->18, 19->E).
	FName DirectHandoffMethod;

	// The chapter's shift-trigger beat (e.g. "J07.5" for ch.
	// 7, "B11" for ch. 6, "S04" for ch. 5, "J19.4" for ch.
	// 19), or NAME_None for a chapter with no shift beat.
	FName ShiftBeat;

	// The shift beat's timeline move (from its trigger's
	// ripple, or the handoff's to_state for B11): e.g.
	// S1->S2 for J07.5. Invalid / Invalid when the shift
	// beat carries no ripple (S04: the portal into Trial 1,
	// the state stays S0 until B11; J19.4: the UNRESOLVED
	// final ripple, design doc Q1 — no state move).
	ETimelineState RippleFrom = ETimelineState::Invalid;
	ETimelineState RippleTo = ETimelineState::Invalid;

	// The state a direct-path chapter activation silently
	// moves FROM (GAP-6): S2a for ch. 12 (entry S3), S3a for
	// ch. 16 (entry S4). Invalid for every other chapter —
	// the activation moves nothing there. The move has no
	// ripple wave and no headache; the Trials detours T5 / T7
	// DO play those moves as ripples.
	ETimelineState SilentEntryMoveFrom = ETimelineState::Invalid;

	// The state the direct path arrives in before the entry
	// move (S2a for ch. 12, S3a for ch. 16 — the arrive state
	// of every other chapter is its entry state).
	ETimelineState ArriveState = ETimelineState::Invalid;

	// The chapter's first beat ("P01" / "B01" / "J07.1" /
	// "JE.1"), or NAME_None when the chapter has no beats
	// (never for the 31).
	FName GetArrivalBeatId() const
	{
		return Beats.Num() > 0 ? Beats[0] : NAME_None;
	}

	// The chapter's last beat, or NAME_None.
	FName GetCompletionBeatId() const
	{
		return Beats.Num() > 0 ? Beats.Last() : NAME_None;
	}

	// True when the beat is in this chapter's chain.
	bool HasBeat(FName BeatId) const
	{
		return Beats.Contains(BeatId);
	}
};

// Static access to the generated campaign table.
struct FEchoCampaignData
{
	// All 31 chapters, keyed by chapter id.
	static const TMap<FName, FEchoCampaignChapterSpec>& GetChapters();

	// Chapter ids in full order (game_state.py CHAPTERS, 31 —
	// detours included). The director's resume walk uses this
	// order for the detour chapters and the campaign order for
	// the direct path, never alphabetical.
	static const TArray<FName>& GetChapterOrder();

	// Chapter ids on the direct path (campaign_walk.py
	// CAMPAIGN_CHAPTERS, 25 — P, 1-5, 6, 7-19, E, no detours).
	static const TArray<FName>& GetCampaignChapterOrder();

	// The 6 detour chapter ids (6b, 6c, T4-T7), in full order.
	static const TArray<FName>& GetDetourChapterOrder();

	// The 214-beat campaign order (campaign_walk.py
	// CAMPAIGN_BEATS, P -> E), in order.
	static const TArray<FEchoCampaignBeatSpec>& GetCampaignBeats();

	// One chapter spec, or nullptr when the id is unknown.
	static const FEchoCampaignChapterSpec* FindChapter(FName ChapterId);

	// The chapter a beat belongs to, or nullptr when no
	// chapter's chain holds that beat id.
	static const FEchoCampaignChapterSpec* FindChapterForBeat(FName BeatId);

	// One campaign-order beat, or nullptr when the id is not
	// in the 214-beat order (a detour beat, a Rivers beat, an
	// anchor / historic / quest beat).
	static const FEchoCampaignBeatSpec* FindCampaignBeat(FName BeatId);

	// The 0-based index of a beat in the 214-beat order, or -1
	// when the id is not in the order.
	static int32 GetCampaignBeatIndex(FName BeatId);

	// True when the beat is in the 214-beat campaign order.
	static bool IsCampaignBeat(FName BeatId);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoCampaignChapterSpec> BuildChapters();
	static TArray<FEchoCampaignBeatSpec> BuildCampaignBeats();
};
