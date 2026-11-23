// Hub data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_hub_data.py
// The Python directors are the source of truth
// (josh_beats.py CHAPTERS / BEATS / TRIGGERS / DIALOGUE /
// CHECKLIST for chapters 7-19 + E, rivers_beats.py CHAPTERS /
// BEATS / TRIGGERS / DIALOGUE / BEAT_EFFECTS / UNLOCKS /
// RETURN_TO / RETURN_MAP for RV1-RV7, dialogue.py
// CHOICE_EFFECTS after deepen/deepen3/deepen4.register(),
// epilogue.py ENDING_LENSES / HISTORIC_SAVE_FLAGS / ending_for,
// josh_runtime.py _complete for the two hardcoded Josh beat
// effects and the four story-beat notes — 25 chapters, 207
// beats, 129 choice effects, 8 beat effects, 4 beat notes, 24
// ending lenses). This file mirrors every hub chapter, so the
// C++ hub director (code sprint 30) walks the same chapters
// the offline validators check. Plain member assignment is
// used throughout, not aggregate initialisation, so nothing
// here depends on USTRUCT aggregate rules.
//
// A chapter's beats ARE its stages, in order: the Python
// directors have no separate stage list (josh_beats.next_beat
// / rivers_beats.next_beat return the first beat not in
// completed_beats). The director derives the current beat from
// the save's CompletedBeats, so no new save field is needed to
// remember where a chapter stands — a reload resumes at the
// first uncompleted beat of the chapter.
//
// The Josh chapters (7-19 + E) are the main path: entering one
// sets the save's CurrentChapter (josh_runtime._activate_chapter
// calls gs.set_chapter), and finishing one hands to the next
// Josh chapter in CHAPTER_ORDER — except after 11, 11b, 13b and
// 14, where the live game detours into Trials 4-7 (the trials
// director's returns land on 11b, 12, 13c and 15). The table
// carries the next Josh chapter as ReturnChapter / ReturnMap;
// level code checks the trials director first at those four
// joints. The Rivers chapters (RV1-RV7) are memory interludes:
// they never set the chapter and never move the timeline state
// (rivers_runtime.py says so plainly), they unlock once Josh
// has reached their unlock chapter AND the field rig exists,
// and they return to that unlock chapter on its map. The
// Rivers open / complete flags (rivers_<id>_open /
// rivers_<id>_complete) are written by the hub director
// itself, the way rivers_runtime.py writes them directly —
// unlike the anchor chapters, whose flags the anchor director
// owns.
//
// The entry state in CHAPTERS (S1 for ch. 7, S2 for ch. 8-11b,
// S3 for ch. 12-13b, S3a for ch. 14-15, S4 for ch. 16-17, S5
// for ch. 18-19 + E; S2/S3/S0/S5/S4/S4/S4 for RV1-RV7) is the
// state the chapter is SET in. The director refuses a Josh
// chapter when the live state is BEHIND its entry state (the
// trials director's rule, ECHO-CODE-27: arrive through the
// handoff) and keeps the live state when it is ahead (the
// Trials 2-3 detour arrives at ch. 7 in S1b, ahead of S1).
// A Rivers chapter is gated on its unlock, never on its entry
// state: RV3 is set in S0 and is entered from ch. 15 in S3a.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// One beat of a hub chapter (josh_beats.py / rivers_beats.py
// BEATS entry). A plain struct, not a USTRUCT: the hub
// director exposes the beat's fields as its own properties
// and takes the spec by const reference.
struct FEchoHubBeatSpec
{
	// Beat id, e.g. "J07.3a" / "RV1B.3" / "JE.2" — the suffixed
	// beats (J07.1a, J13B.2a, RV-style none) sort after the beat
	// they deepen, in BEATS order.
	FName BeatId;

	// Chapter id, e.g. "7" / "RV1" / "E".
	FName ChapterId;

	// Beat name, e.g. "The Neighbour".
	FString Name;

	// The objective text, as printed on screen. The HUD
	// hub-progress panel shows this for the current beat.
	FString Objective;

	// Trigger name, e.g. "TRG_J07_Wake" — level code uses it
	// to find the trigger volume that completes the beat.
	FName Trigger;

	// The beat kind the Python directors run for this beat
	// ("objective", "sight", "checklist", "puzzle",
	// "dialogue", "stealth", "combat", "hold", "collectible",
	// "shift", "spider", "elevator", "vehicle", "traversal",
	// "setpiece", "flash", "walk"). Level code reads it to
	// decide what completes the beat; the director itself
	// only checks the beat id. The "shift" beat is a live
	// ripple (J07.5, J11B.2, J13C.2), the portal jump
	// (J17.4), the final ripple (J19.4, UNRESOLVED Q1), or a
	// Rivers return home (RVnB.7 / RVnB.8) — the timeline
	// move for a Josh shift is the time-travel manager's
	// job, never this director's, and a Rivers shift moves
	// nothing at all.
	FString Mechanic;

	// The line printed when the beat opens (on_start), and the
	// line printed when it completes (on_done). The HUD shows
	// these with the objective; the director never prints
	// them itself.
	FString OnStart;
	FString OnDone;

	// Where a failed beat restarts the player (the beat's
	// "checkpoint" tuple: x, y, z, yaw). The fail-state
	// listener replays the checkpoint beat; level code
	// teleports the player here. A fail is a retry, never a
	// death (100% suspicion resets the stealth beats to
	// their checkpoint).
	FVector CheckpointLocation;
	float CheckpointYaw = 0.0f;

	// Flags this beat reads — set by an earlier beat's
	// dialogue choice (josh_beats.py / rivers_beats.py
	// "reads_flags", e.g. J11.2a reads sided_dylan_ch9 /
	// backed_charlie_ch9, RV2B.2 reads rivers_order_given).
	// The objective text changes with them; the chapter
	// outcome never does.
	TArray<FName> ReadsFlags;

	// Checklist items for a checklist beat
	// (josh_beats.py CHECKLIST): the trigger ids, in order,
	// and their labels. Empty for every other beat — no
	// Rivers beat has a checklist. Level code advances the
	// checklist as the triggers fire; the director completes
	// the beat when level code calls AdvanceBeat.
	TArray<FName> ChecklistTriggers;
	TArray<FString> ChecklistLabels;
};

// One hub chapter (josh_beats.py / rivers_beats.py CHAPTERS
// + its beat chain). The Josh chapters and the Rivers
// chapters share this spec; IsRivers tells them apart.
struct FEchoHubChapterSpec
{
	// Chapter id, e.g. "7" / "13b" / "E" / "RV1".
	FName ChapterId;

	// Display name, e.g. "Two Worlds" (ch. 7) / "The Founder"
	// (RV1) — from the Docs/josh-arc-plan.md beat map (Josh)
	// or rivers_runtime.py CHAPTER_NAMES (Rivers). A
	// descriptive label from those files, not a
	// Hunter-approved title; flagged as such in
	// Docs/cpp-hub-director.md.
	FString Name;

	// The chapter's map, e.g. "L_Josh_Riverside".
	FName Map;

	// The timeline state the chapter is SET in
	// (CHAPTERS), e.g. S1 for ch. 7, S2 for ch. 8, S5 for
	// ch. 18-19 + E. The era, and for a Josh chapter also
	// the enter gate (the live state must be at or ahead of
	// it — see the header note). For a Rivers chapter it is
	// data for the HUD only: the unlock gate, never the
	// entry state, decides entry.
	ETimelineState EntryState = ETimelineState::Invalid;

	// Who the player plays as — "Josh" for most Josh
	// chapters ("Death Squad operative (Unit 14)" for ch. 8
	// and "Death Squad driver (Unit 14)" for ch. 10,
	// "Josh (Dr. Joshua)" for ch. E), "Rivers" for all
	// seven Rivers chapters.
	FString PlayAs;

	// True for a Rivers interlude (RV1-RV7), false for a
	// Josh chapter (7-19 + E). The two families differ in
	// exactly the ways this spec records: a Rivers chapter
	// has an unlock chapter and open / complete flags, and
	// never sets the save's chapter; a Josh chapter has
	// neither flag and sets the chapter on entry.
	bool bIsRivers = false;

	// The Josh chapter that unlocks a Rivers interlude
	// (rivers_beats.py UNLOCKS: RV1 -> "8", RV2 -> "12",
	// RV3 -> "15", RV4 -> "19", RV5 -> "16", RV6 -> "17",
	// RV7 -> "18") — or NAME_None for a Josh chapter. The
	// interlude returns to this chapter (ReturnChapter).
	FName UnlockChapter;

	// The open flag (rivers_runtime.py _activate_chapter),
	// e.g. "rivers_rv1_open" — written by the hub director
	// itself on entry. NAME_None for a Josh chapter: Josh
	// chapters have no open flag in Python.
	FName OpenFlag;

	// The completion flag (rivers_runtime.py _advance_chapter),
	// e.g. "rivers_rv1_complete" — written by the hub director
	// itself on completion. NAME_None for a Josh chapter: Josh
	// chapters have no completion flag in Python, and there is
	// NO quest link — zero overlap between the hub beats and
	// the quest / historic stage beats — so the quest director
	// never touches a hub chapter.
	FName CompleteFlag;

	// Where the chapter hands back. For a Josh chapter: the
	// next Josh chapter in CHAPTER_ORDER (ch. 7 -> "8", ...,
	// ch. 19 -> "E") on its map — or NAME_None for ch. E,
	// where the campaign is complete. For a Rivers chapter:
	// the unlock chapter (rivers_beats.py RETURN_TO) on its
	// map (RETURN_MAP). Level code drives the move (game mode
	// SetChapter + the loader); the director never loads a
	// map and never sets the chapter on completion — it only
	// sets it on ENTRY, for a Josh chapter.
	FName ReturnChapter;
	FName ReturnMap;

	// The beat chain, in order (BEATS). The last beat of a
	// Rivers chapter is the return shift (RVnB.7 / RVnB.8);
	// a Josh chapter's last beat is its final beat (J19.4
	// is the shift home for ch. 19, JE.3 ends ch. E).
	TArray<FEchoHubBeatSpec> Beats;

	// The chapter's first beat ("J07.1" / "RV1B.1" / "JE.1"),
	// or NAME_None when the chapter has no beats (never for
	// the 25).
	FName GetArrivalBeatId() const
	{
		return Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
	}

	// The chapter's last beat, or NAME_None.
	FName GetCompletionBeatId() const
	{
		return Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
	}

	// One beat of this chapter, or nullptr when the id is not
	// in this chapter's chain.
	const FEchoHubBeatSpec* FindBeat(FName BeatId) const
	{
		for (const FEchoHubBeatSpec& Beat : Beats)
		{
			if (Beat.BeatId == BeatId)
			{
				return &Beat;
			}
		}
		return nullptr;
	}

	// The open flag rivers_runtime._activate_chapter sets on
	// entry: "rivers_rv1_open" for chapter RV1, lower-cased.
	// A READ helper only for a Rivers chapter (the hub
	// director writes it); NAME_None for a Josh chapter.
	FName GetRiversOpenFlag() const
	{
		return FName(*FString::Printf(TEXT("rivers_%s_open"),
			*ChapterId.ToString().ToLower()));
	}

	// The completion flag rivers_runtime._advance_chapter
	// records: "rivers_rv1_complete" for chapter RV1,
	// lower-cased. A READ helper only for a Rivers chapter
	// (the hub director writes it); NAME_None for a Josh
	// chapter.
	FName GetRiversCompleteFlag() const
	{
		return FName(*FString::Printf(TEXT("rivers_%s_complete"),
			*ChapterId.ToString().ToLower()));
	}
};

// One hub choice effect (dialogue.py CHOICE_EFFECTS entry for
// a hub beat, after deepen/deepen3/deepen4.register()). A
// choice sets a flag the present remembers; it never changes
// the chapter outcome — the Josh arc's fixed points stay
// fixed (J15.4 takes Ava whatever is picked; J19.2 is
// recorded only, design doc Q1, and has NO entries here).
// The sixteen tone-only dialogue beats (J08.5, J09.1, J09.3,
// J10.3a, J10.8, J12.3, J13.3a, J14.2a, J15.3a, J17.1,
// J17.1a, J18.2a, J19.2, J19.3a, JE.2, JE.3) have NO entries:
// any tag for them refuses in RecordHubChoice, and level
// code completes them with AdvanceBeat instead. J13.3 is the
// one three-tag beat — the_truth / the_plan / dylan, all
// setting knife_standoff_survived.
struct FEchoHubChoiceEffect
{
	// Choice beat id, e.g. "J09.1a".
	FName BeatId;

	// Choice tag, e.g. "sided_dylan" / "backed_charlie".
	FName Tag;

	// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
	// e.g. "sided_dylan_ch9" — every hub choice effect sets
	// exactly one flag (no no-flag entries, unlike the anchor
	// chapters' A2B.5 stay_silent).
	FName Flag;

	// The follow-up line printed after the pick.
	FString Followup;
};

// One hub beat effect: the flag and / or headache a beat
// applies on completion, and the line the Python director
// prints for it. The six Rivers entries are the recording
// flags (rivers_beats.py BEAT_EFFECTS — flag-only, no
// micro-ripple, no fixed point: memories are not edits).
// The two Josh entries are the hardcoded specials from
// josh_runtime.py _complete (Josh has no BEAT_EFFECTS table):
// J13B.2 sets field_rig (the field portal rig unlock), J08.9
// adds +25 headache (the ripple cost — the crossing).
struct FEchoHubBeatEffect
{
	// Beat id, e.g. "RV1B.6" / "J13B.2" / "J08.9".
	FName BeatId;

	// A shared-state flag to set, e.g. "rivers_recording_1"
	// (RV1B.6) or "field_rig" (J13B.2) — or NAME_None when
	// the beat sets no flag (J08.9).
	FName Flag;

	// Headache to add on completion (25.0 for J08.9 — the
	// ripple cost, timeline_runtime.RIPPLE_HEADACHE), or 0.0.
	// The shift beats' ripple headache is NOT here: the
	// time-travel manager charges it when it plays the
	// ripple (and skips it when the live state already is
	// the target — the GAP-7 rule), so it is never applied
	// twice.
	float HeadacheCost = 0.0f;

	// The line the Python director prints for this beat
	// (josh_runtime._complete), or empty for a Rivers
	// recording (the director builds "Recording kept: <flag>"
	// itself). The hub director broadcasts it with the beat
	// effect; it never prints it itself.
	FString Note;
};

// One hub story-beat note (josh_runtime.py _complete): a
// message with NO state change. J08.4 is the Khan flash
// (shown, never played — no kill input, no choice); J08.8
// is the Isabella-lives fixed point; J15.4 is Ava's scripted
// death (a fixed point in FIXED_POINTS, but _complete does
// NOT call touch_fixed_point for it — no +25, no teleport,
// just the line); J19.4 is the UNRESOLVED final shot
// (design doc Q1). The hub director broadcasts the note on
// OnHubStoryBeatNoted when the beat completes; level code
// and the widget show it.
struct FEchoHubBeatNote
{
	// Beat id, e.g. "J08.4".
	FName BeatId;

	// The note line, e.g. "FLASH: shown, not played. ...".
	FString Note;
};

// One ending lens (epilogue.py ENDING_LENSES + ending_for).
// A lens is what the epilogue walk and the ending screen say
// about how the player got there — a lens over the save, not
// a new branch: no lens changes JE.2 / JE.3 (Q1 unresolved).
// The rule fields below ARE ending_for, in table form: a lens
// is earned when its rule holds, and the primary is the first
// earned lens in ENDING_LENSES order. "quiet_return" is always
// earned, so every save earns at least one lens. Whether the
// lenses should need side-quest flags instead is Hunter's
// call — nothing here re-orders or re-gates them.
struct FEchoEndingLensSpec
{
	// Lens id, e.g. "known_face" / "quiet_return".
	FName LensId;

	// Title, e.g. "The Known Face".
	FString Title;

	// Summary line, e.g. "The Death Squad saw your face ...".
	FString Summary;

	// The flag that earns the lens (epilogue.py ending_for),
	// e.g. "squad_knows_josh" — or NAME_None when the lens
	// is earned by a count / trust rule instead (remembered,
	// trusted, ally, erased) or always (quiet_return).
	FName Flag;

	// A second flag that also earns the lens (caravan:
	// caravan_took_supplies OR caravan_let_pass; convoy:
	// convoy_ambush OR convoy_sabotage) — or NAME_None.
	FName AltFlag;

	// Minimum FAR trust that earns the lens (trusted: 6,
	// ally: 3), or 0 when trust is not the rule.
	int32 MinFarTrust = 0;

	// Maximum FAR trust for the lens (ally: 5 — ending_for
	// is an if / elif, so trust >= 6 earns "trusted" and
	// NOT "ally"), or -1 for no maximum.
	int32 MaxFarTrust = -1;

	// Minimum erased quests that earns the lens (erased: 5),
	// or 0 when the Erased log is not the rule. The count is
	// DISTINCT quest ids (game_state.py dedupes the Erased
	// log per quest id).
	int32 MinErased = 0;

	// Minimum historic figures saved that earns the lens
	// (remembered: 3 — the count of HISTORIC_SAVE_FLAGS on
	// the save), or 0 when the saved count is not the rule.
	int32 MinSavedCount = 0;

	// True only for "quiet_return": always earned.
	bool bAlways = false;
};

// Static access to the generated hub table.
struct FEchoHubData
{
	// All 25 chapters, keyed by chapter id.
	static const TMap<FName, FEchoHubChapterSpec>& GetChapters();

	// Chapter ids in runtime order: the Josh chapters first
	// (7..E, josh_runtime.py CHAPTER_ORDER), then the Rivers
	// chapters (RV1..RV7, rivers_runtime.py CHAPTER_ORDER).
	// The director's resume walk uses this order, never
	// alphabetical.
	static const TArray<FName>& GetChapterOrder();

	// The 18 Josh chapter ids, in josh_runtime.py
	// CHAPTER_ORDER (7..E).
	static const TArray<FName>& GetJoshChapterOrder();

	// The 7 Rivers chapter ids, in rivers_runtime.py
	// CHAPTER_ORDER (RV1..RV7).
	static const TArray<FName>& GetRiversChapterOrder();

	// One chapter spec, or nullptr when the id is unknown.
	static const FEchoHubChapterSpec* FindChapter(FName ChapterId);

	// The chapter a beat belongs to, or nullptr when no
	// chapter's chain holds that beat id.
	static const FEchoHubChapterSpec* FindChapterForBeat(FName BeatId);

	// All 129 hub choice effects, in (beat, tag) order.
	static const TArray<FEchoHubChoiceEffect>& GetChoiceEffects();

	// One choice effect, or nullptr when the (beat, tag) pair
	// has none (an unknown tag, or a tone-only beat like
	// J19.2, which has no CHOICE_EFFECTS entries at all).
	static const FEchoHubChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

	// The choice tags for a beat, in table order ("the_truth",
	// "the_plan", "dylan" for J13.3). Empty for a beat with no
	// choices.
	static TArray<FName> GetChoiceTags(FName BeatId);

	// All 8 hub beat effects, in beat-id order.
	static const TArray<FEchoHubBeatEffect>& GetBeatEffects();

	// One beat effect, or nullptr when the beat applies none.
	static const FEchoHubBeatEffect* FindBeatEffect(FName BeatId);

	// All 4 hub story-beat notes, in beat-id order.
	static const TArray<FEchoHubBeatNote>& GetBeatNotes();

	// One story-beat note, or nullptr when the beat has none.
	static const FEchoHubBeatNote* FindBeatNote(FName BeatId);

	// All 24 ending lenses, in epilogue.py ENDING_LENSES
	// order — the primary is the first earned lens in this
	// order.
	static const TArray<FEchoEndingLensSpec>& GetEndingLenses();

	// One ending lens, or nullptr for an unknown lens id.
	static const FEchoEndingLensSpec* FindEndingLens(FName LensId);

	// The 40 historic-save flags (epilogue.py
	// HISTORIC_SAVE_FLAGS: saved_cai_lun .. saved_ride),
	// used to count how many historic figures the save
	// saved ("remembered" needs 3).
	static const TArray<FName>& GetHistoricSaveFlags();

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoHubChapterSpec> BuildChapters();
	static TArray<FEchoHubChoiceEffect> BuildChoiceEffects();
	static TArray<FEchoHubBeatEffect> BuildBeatEffects();
	static TArray<FEchoHubBeatNote> BuildBeatNotes();
	static TArray<FEchoEndingLensSpec> BuildEndingLenses();
	static TArray<FName> BuildHistoricSaveFlags();
};
