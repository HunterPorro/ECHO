// Anchor-chapter data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_chapter_data.py
// The Python directors are the source of truth
// (anchors_beats.py CHAPTERS / BEATS / TRIGGERS / DIALOGUE /
// CHECKLIST / BEAT_EFFECTS / RETURN_TO / RETURN_MAP,
// dialogue.py CHOICE_EFFECTS after deepen/deepen3/deepen4.
// register(), time_travel.py MICRO_RIPPLES / FIXED_POINTS,
// game_state.py handoff_to_anchor /
// handoff_anchor_to_present — 3 chapters, 64 beats, 34
// choice effects, 6 beat effects). This file mirrors every
// anchor chapter, so the C++ anchor-chapter director (code
// sprint 28) walks the same chapters the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on
// USTRUCT aggregate rules.
//
// A chapter's beats ARE its stages, in order: the Python
// directors have no separate stage list (anchors_beats.
// next_beat returns the first beat not in completed_beats).
// The director derives the current beat from the save's
// CompletedBeats, so no new save field is needed to remember
// where a chapter stands — a reload resumes at the first
// uncompleted beat of the chapter.
//
// The entry state in anchors_beats.CHAPTERS (S1 for A2 / A4,
// S0 for A3) is the ERA the anchor is set in, not a state the
// player arrives in — anchors_runtime.py says so plainly, and
// the chapter never moves the timeline state. The enter gate
// is the field rig (game_state.py handoff_to_anchor: chapter
// 13b..19/E, or the field_rig flag), never the entry state —
// so EntryState below is data for the HUD, not a gate, and
// the director must not refuse a chapter for being in the
// "wrong" era state.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// One beat of an anchor chapter (anchors_beats.py BEATS
// entry). A plain struct, not a USTRUCT: the anchor-chapter
// director exposes the beat's fields as its own properties
// and takes the spec by const reference.
struct FEchoAnchorChapterBeatSpec
{
	// Beat id, e.g. "A2B.5" — the warn-the-shopkeeper choice.
	// The suffixed beats (A2B.7a..A2B.7m, A3B.6a..A3B.6m,
	// A4B.7a..A4B.7m) sort after the beat they deepen, in
	// BEATS order. The last beat of every chapter is the
	// return shift (A2B.8 / A3B.8 / A4B.8).
	FName BeatId;

	// Chapter id, e.g. "A2".
	FName ChapterId;

	// Beat name, e.g. "Warn the Shopkeeper".
	FString Name;

	// The objective text, as printed on screen ("Your dad is
	// right there. Warn him, or say nothing."). The HUD
	// anchor-chapter-progress panel shows this for the
	// current beat.
	FString Objective;

	// Trigger name, e.g. "TRG_A2_Warn" — level code uses it
	// to find the trigger volume that completes the beat.
	FName Trigger;

	// The beat kind the Python directors run for this beat
	// ("objective", "sight", "checklist", "puzzle",
	// "dialogue", "stealth", "hold", "collectible",
	// "shift"). Level code reads it to decide what completes
	// the beat; the director itself only checks the beat id.
	// The "shift" beat is the RETURN home ({"return": True}
	// on its trigger) — no ripple, no state move.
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
	// death (the two stealth beats, A3B.2 / A4B.2, reset to
	// their checkpoint on 100% suspicion).
	FVector CheckpointLocation;
	float CheckpointYaw = 0.0f;

	// Flags this beat reads — set by an earlier beat's
	// dialogue choice (anchors_beats.py "reads_flags", e.g.
	// A2B.7e reads a2b_told_neighbour / a2b_lied_neighbour,
	// A2B.8 reads spare_key_2010 / left_spare_key). The
	// Sight close / objective text changes with them; the
	// chapter outcome never does.
	TArray<FName> ReadsFlags;

	// Checklist items for a checklist beat
	// (anchors_beats.py CHECKLIST): the trigger ids, in
	// order, and their labels ("The door, later tonight").
	// Empty for every other beat. Level code advances the
	// checklist as the triggers fire; the director completes
	// the beat when level code calls AdvanceBeat.
	TArray<FName> ChecklistTriggers;
	TArray<FString> ChecklistLabels;
};

// One anchor chapter (anchors_beats.py CHAPTERS + RETURN_TO /
// RETURN_MAP + its beat chain).
struct FEchoAnchorChapterSpec
{
	// Chapter id, e.g. "A2" — the save's anchor_<id>_open /
	// anchor_<id>_complete flag suffix, lower-cased.
	FName ChapterId;

	// Display name, e.g. "The Robbery Day" — from the
	// anchors_beats.py section headers (A2's is "The Robbery
	// Day (2010)"). A descriptive label from the data file,
	// not a Hunter-approved title; flagged as such in
	// Docs/cpp-anchor-chapter-director.md. The anchor table
	// (FEchoAnchorData) carries different display names for
	// the HUD anchor list.
	FString Name;

	// The chapter's map, e.g. "L_Anchor_Bodega2010".
	FName Map;

	// The timeline state the anchor is SET in
	// (anchors_beats.py CHAPTERS), e.g. S1 for A2 / A4, S0
	// for A3. The era, not a gate: the chapter never moves
	// the timeline state, and EnterChapter never refuses a
	// chapter for its entry state (see the header note).
	ETimelineState EntryState = ETimelineState::Invalid;

	// Who the player plays as — "Josh (observer)" for all
	// three chapters. Anchors are observation, not edits.
	FString PlayAs;

	// Where the chapter hands back (anchors_beats.py
	// RETURN_TO / RETURN_MAP): chapter "13b" on
	// "L_Josh_FAR", for all three chapters.
	FName ReturnChapter;
	FName ReturnMap;

	// The open flag (game_state.py handoff_to_anchor), e.g.
	// "anchor_a2_open" — written by the anchor director's
	// MarkAnchorOpen, never by this director.
	FName OpenFlag;

	// The completion flag (game_state.py
	// handoff_anchor_to_present), e.g. "anchor_a2_complete"
	// — written by the anchor director's MarkAnchorComplete,
	// called best-effort by this director's FinishChapter.
	// There is NO quest link: no quest chain holds an anchor
	// beat (verified: zero overlap between the quest / historic
	// stage beats and the 64 anchor beats), so the quest
	// director never touches an anchor chapter.
	FName CompleteFlag;

	// The beat chain, in order (anchors_beats.py BEATS). The
	// last beat is the return shift (A2B.8 / A3B.8 / A4B.8):
	// when it is marked complete, the chapter is done.
	TArray<FEchoAnchorChapterBeatSpec> Beats;

	// The chapter's first beat ("A2B.1"), or NAME_None when
	// the chapter has no beats (never for the 3). The anchor
	// director's GetArrivalBeat answers the same beat — the
	// arrival report is the anchor director's job, not this
	// director's, so this is a read helper only.
	FName GetArrivalBeatId() const
	{
		return Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
	}

	// The chapter's last beat (the return shift), or NAME_None.
	FName GetCompletionBeatId() const
	{
		return Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
	}

	// One beat of this chapter, or nullptr when the id is not
	// in this chapter's chain.
	const FEchoAnchorChapterBeatSpec* FindBeat(FName BeatId) const
	{
		for (const FEchoAnchorChapterBeatSpec& Beat : Beats)
		{
			if (Beat.BeatId == BeatId)
			{
				return &Beat;
			}
		}
		return nullptr;
	}

	// The open flag anchors_runtime._activate_chapter sets on
	// entry: "anchor_a2_open" for chapter A2, lower-cased. A
	// READ helper only — the anchor director writes this flag
	// (MarkAnchorOpen); this director never writes it.
	FName GetAnchorOpenFlag() const
	{
		return FName(*FString::Printf(TEXT("anchor_%s_open"),
			*ChapterId.ToString().ToLower()));
	}

	// The completion flag anchors_runtime._advance_chapter
	// records: "anchor_a2_complete" for chapter A2,
	// lower-cased. A READ helper only — the anchor director
	// writes this flag (MarkAnchorComplete, called
	// best-effort by this director's FinishChapter); this
	// director never writes it directly, and never touches
	// QuestsDone.
	FName GetAnchorCompleteFlag() const
	{
		return FName(*FString::Printf(TEXT("anchor_%s_complete"),
			*ChapterId.ToString().ToLower()));
	}
};

// One anchor-chapter choice effect (dialogue.py
// CHOICE_EFFECTS entry for an anchor beat, after
// deepen/deepen3/deepen4.register()). A choice sets a flag
// the present remembers; it never changes the chapter — the
// chapter stays observation-only. The three tone-only
// dialogue beats (A3B.4, A4B.6, A4B.7b) have NO entries: any
// tag for them refuses in RecordAnchorChoice, and level code
// completes them with AdvanceBeat instead.
struct FEchoAnchorChapterChoiceEffect
{
	// Choice beat id, e.g. "A2B.5".
	FName BeatId;

	// Choice tag, e.g. "warn" / "stay_silent".
	FName Tag;

	// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
	// e.g. "warned_shopkeeper" for warn — or NAME_None when
	// the pick sets no flag (A2B.5 "stay_silent" — the only
	// no-flag entry among the 34). Two flags ARE ripple
	// flags too (warned_shopkeeper is the (A2,
	// warn_shopkeeper) ripple flag; spare_key_2010 is the
	// (A2, take_spare_key) ripple flag) — but the choice sets
	// them directly, the way dialogue.py record_choice does,
	// NOT through ApplyMicroRipple: no BEAT_EFFECTS entry
	// covers A2B.5 or A2B.7c, so no OnMicroRippleApplied
	// fires for a choice pick.
	FName Flag;

	// The follow-up line printed after the pick.
	FString Followup;
};

// One anchor-chapter beat effect (anchors_beats.py
// BEAT_EFFECTS entry): the micro-ripple, plain flag, or fixed
// point a beat applies on completion. A3B.7 is the ONLY beat
// that touches a fixed point (isabella_death) — by design,
// the chapter's point: trying to warn Isabella snaps Josh
// back with +25 headache, and the beat still completes.
struct FEchoAnchorChapterBeatEffect
{
	// Beat id, e.g. "A2B.6".
	FName BeatId;

	// The micro-ripple's anchor and act, e.g. ("A2",
	// "leave_note") — or NAME_None when the beat applies no
	// ripple (A3B.7, A4B.4).
	FName MicroRippleAnchor;
	FName MicroRippleAct;

	// A plain shared-state flag to set, e.g. "keycard_2010"
	// (A2B.7, which applies its ripple AND its flag) or
	// "echo_chicago_photo" (A4B.4) — or NAME_None when the
	// beat sets no flag (A2B.6, A3B.7, A4B.7, A4B.7c).
	FName Flag;

	// The fixed point the beat touches, e.g.
	// "isabella_death" (A3B.7) — or NAME_None for every other
	// beat. Touching it adds +25 headache and broadcasts the
	// snap-back message; the beat still completes and the
	// chapter continues — the Python's touch_fixed_point adds
	// the spike and returns a message, it never teleports the
	// player out of the chapter.
	FName FixedPoint;
};

// Static access to the generated anchor-chapter table.
struct FEchoAnchorChapterData
{
	// All 3 chapters, keyed by chapter id.
	static const TMap<FName, FEchoAnchorChapterSpec>& GetChapters();

	// Chapter ids in anchors_beats.py CHAPTERS order
	// (A2..A4). The director's resume walk and the HUD
	// progress list use this order, never alphabetical.
	static const TArray<FName>& GetChapterOrder();

	// One chapter spec, or nullptr when the id is unknown.
	static const FEchoAnchorChapterSpec* FindChapter(FName ChapterId);

	// The chapter a beat belongs to, or nullptr when no
	// chapter's chain holds that beat id.
	static const FEchoAnchorChapterSpec* FindChapterForBeat(FName BeatId);

	// The chapter every anchor visit returns to ("13b" —
	// anchors_beats.py RETURN_TO, the same for all three).
	static FName GetReturnChapter();

	// The map every anchor visit returns to ("L_Josh_FAR" —
	// anchors_beats.py RETURN_MAP).
	static FName GetReturnMap();

	// All 34 anchor choice effects, in (beat, tag) order.
	static const TArray<FEchoAnchorChapterChoiceEffect>& GetChoiceEffects();

	// One choice effect, or nullptr when the (beat, tag) pair
	// has none (an unknown tag, or a tone-only beat like
	// A3B.4, which has no CHOICE_EFFECTS entries at all).
	static const FEchoAnchorChapterChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

	// The choice tags for a beat, in table order ("warn",
	// "stay_silent" for A2B.5). Empty for a beat with no
	// choices.
	static TArray<FName> GetChoiceTags(FName BeatId);

	// All 6 anchor beat effects, in beat-id order.
	static const TArray<FEchoAnchorChapterBeatEffect>& GetBeatEffects();

	// One beat effect, or nullptr when the beat applies none.
	static const FEchoAnchorChapterBeatEffect* FindBeatEffect(FName BeatId);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoAnchorChapterSpec> BuildChapters();
	static TArray<FEchoAnchorChapterChoiceEffect> BuildChoiceEffects();
	static TArray<FEchoAnchorChapterBeatEffect> BuildBeatEffects();
};
