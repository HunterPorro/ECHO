// Intro data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_intro_data.py
// The Python directors are the source of truth
// (intro_beats.py BEATS / TRIGGERS / DIALOGUE / CHECKLISTS —
// 6 chapters, 33 beats; dialogue.py CHOICE_EFFECTS after
// deepen/deepen3/deepen4.register() — 10 choice effects;
// puzzles.py PUZZLES after register() — 5 deduction beats;
// game_state.py CHAPTER_MAP / INTRO_TO_TRIAL1 — the portal
// into Trial 1). This file mirrors every intro chapter, so
// the C++ intro director (code sprint 32) walks the same
// chapters the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// A chapter's beats ARE its stages, in order — the same rule
// every chapter director uses (the current beat is the first
// uncompleted beat of the chain, derived from the save's
// CompletedBeats). The director derives the current beat from
// the save's CompletedBeats, so no new save field is needed to
// remember where a chapter stands — a reload resumes at the
// first uncompleted beat of the chapter.
//
// The six chapters (P, 1-5) are all set in S0 — the intro is
// before the first timeline move — and the chapter map is the
// game_state.py CHAPTER_MAP map. Ch. 2 spans two maps (R01 /
// R01a / R03 / R03a play at home, R02 / R02a at the funeral),
// so each beat carries its own map too. Ch. 5's return is ch.
// 6 on L_Trial1_Riverside2008 via handoff_intro_to_trial1
// (the portal — the trials director owns Trial 1, this
// director ends where Trial 1 begins); every other chapter
// returns to the next chapter on its CHAPTER_MAP map, with no
// handoff method (a plain chapter activation).
//
// The choice effects are the five real intro choices (P02a,
// I01a, R01a, R02a, S01a — two tags each). A choice sets a
// flag a later beat reads (P04 reads board_announce_now /
// board_hold_release, R03 reads driver_warned /
// driver_dismissed, A02 reads police_told / police_held_back,
// S02 reads promise_justice / promise_remember /
// crew_told_truth / crew_told_cover); it never changes a fixed
// outcome — Isabella cannot be saved in ch. 1, the assistant
// is caged in ch. 5 whatever is picked, Rivers kills the
// robbers in ch. 3. The six tone-only dialogue beats (P02,
// P04, P05, R02, T03, S02) have NO entries here: their tags
// repeat (both P05 options are "tender"), so the dialogue
// director records them as "<beat>.<n>" ids and no flag is
// set — the pick is recorded only.
//
// The beat notes are the two story beats (I03, the scripted
// loss; S04, the portal). Notes are messages only — no state
// change, no fixed point touched, no teleport. The timed
// dialogue seconds (P02 10 s, T03 15 s) are NOT here: the
// dialogue director owns the session timing (sprint 23). The
// puzzle datasets are NOT here either: puzzles.py owns them,
// and the beat carries only the puzzle key (board / tipline /
// formula / drawer / target).

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// One beat of an intro chapter (intro_beats.py BEATS entry).
// A plain struct, not a USTRUCT: the intro director exposes
// the beat's fields as its own properties and takes the spec
// by const reference.
struct FEchoIntroBeatSpec
{
	// Beat id, e.g. "P01" / "I03" / "S04" — in BEATS order.
	FName BeatId;

	// Chapter id, e.g. "P" / "1" / "5".
	FName ChapterId;

	// Beat name, e.g. "The Reveal" / "Glass" / "Into Trial 1".
	FString Name;

	// The objective text, as printed on screen. The HUD
	// intro-progress panel shows this for the current beat.
	FString Objective;

	// Trigger name, e.g. "TRG_P03_Reveal" — level code uses it
	// to find the trigger volume that completes the beat.
	FName Trigger;

	// The beat kind the Python directors run for this beat
	// ("objective", "hold", "dialogue", "stealth", "shift").
	// Level code reads it to decide what completes the beat;
	// the director itself only checks the beat id. The one
	// "shift" beat is S04 — the portal into Trial 1, which
	// moves no timeline state (the state stays S0 until B11's
	// snap-back). The stealth beats are I03 (the scripted
	// loss — survive 8 s of hiding, then the scene plays) and
	// A02 (stay in the room 3 s to be "inside").
	FString Mechanic;

	// The beat's map (intro_beats.py BEATS "map"). Ch. 2
	// spans two maps — R01 / R01a / R03 / R03a play at home
	// (L_Intro_RiversHome), R02 / R02a at the funeral
	// (L_Intro_Funeral) — so the beat map is carried here,
	// not just the chapter map.
	FName Map;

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
	// death (100% detection resets the stealth beats to
	// their checkpoint — and I03's "completion" IS the
	// scripted loss, never a win).
	FVector CheckpointLocation;
	float CheckpointYaw = 0.0f;

	// Flags this beat reads — set by an earlier beat's
	// dialogue choice (intro_beats.py "reads_flags", e.g.
	// P04 reads board_announce_now / board_hold_release,
	// S02 reads promise_justice / promise_remember /
	// crew_told_truth / crew_told_cover). The objective text
	// changes with them; the chapter outcome never does.
	TArray<FName> ReadsFlags;

	// The checklist key for a checklist beat
	// (intro_beats.py TRIGGERS extra "checklist": "cover_up"
	// for A04, "build_lab" for S01), or NAME_None. The
	// labels are the interaction list (CHECKLISTS), any
	// order, one per entry into the trigger — the v0.2 fix
	// (one per tick completed the whole list in ~4 frames).
	FName ChecklistKey;
	TArray<FString> ChecklistLabels;

	// The deduction-puzzle key for a puzzle beat
	// (intro_beats.py TRIGGERS extra "puzzle": "board" for
	// R03, "tipline" for R03a, "formula" for T02, "drawer"
	// for T02a, "target" for S03), or NAME_None. The datasets
	// stay in puzzles.py — the key tells level code which
	// puzzle to open, and the director completes the beat
	// when level code calls AdvanceBeat.
	FName PuzzleKey;
};

// One intro chapter (intro_beats.py BEATS + game_state.py
// CHAPTER_MAP / INTRO_TO_TRIAL1).
struct FEchoIntroChapterSpec
{
	// Chapter id, e.g. "P" / "1" / "5".
	FName ChapterId;

	// Display name, e.g. "The Unveiling" (P) / "Rain" (2) —
	// from the Docs/intro-plan.md beat map. A descriptive
	// label from that file, not a Hunter-approved title;
	// flagged as such in Docs/cpp-intro-director.md.
	FString Name;

	// The chapter's map (game_state.py CHAPTER_MAP), e.g.
	// "L_Prologue_Gala" for P, "L_Intro_Funeral" for ch. 2
	// (which spans two maps — the beat maps carry the rest).
	FName Map;

	// The timeline state the chapter is SET in (CHAPTER_MAP):
	// S0 for all six — the intro is before the first timeline
	// move. The enter gate is the same rule as the hub
	// director's (the live state at or ahead of the entry
	// state); with S0 first in timeline order it can never
	// refuse, and the director keeps the check anyway so the
	// rule stays in one shape across directors.
	ETimelineState EntryState = ETimelineState::Invalid;

	// Who the player plays as — "Rivers" for P and 2-5,
	// "Isabella" for ch. 1 (the ride home, the robbery).
	FString PlayAs;

	// The beat chain, in order (BEATS). The last beat of ch.
	// 5 is S04, the portal into Trial 1.
	TArray<FEchoIntroBeatSpec> Beats;

	// Where the chapter hands to when its last beat completes:
	// the next chapter in order ("1" after "P", ...,
	// "5" after "4") on its map — or ch. 6 for ch. 5, on
	// L_Trial1_Riverside2008 (the trials director owns Trial
	// 1). Level code drives the move (game mode SetChapter +
	// the loader, using GetNextChapter / GetNextChapterMap);
	// the director never loads a map and never sets the
	// chapter on completion — it only sets it on ENTRY.
	FName ReturnChapter;
	FName ReturnMap;

	// The game_state.py handoff method that performs the
	// transition out of this chapter ("handoff_intro_to_trial1"
	// for ch. 5), or NAME_None when it is a plain chapter
	// activation (every other intro chapter).
	FName HandoffMethod;

	// The chapter's first beat ("P01" / "I01" / "S01"), or
	// NAME_None when the chapter has no beats (never for
	// the 6).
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
	const FEchoIntroBeatSpec* FindBeat(FName BeatId) const
	{
		for (const FEchoIntroBeatSpec& Beat : Beats)
		{
			if (Beat.BeatId == BeatId)
			{
				return &Beat;
			}
		}
		return nullptr;
	}
};

// One intro choice effect (dialogue.py CHOICE_EFFECTS entry
// for an intro beat, after deepen/deepen3/deepen4.register()).
// A choice sets a flag a later beat reads; it never changes a
// fixed outcome — Isabella cannot be saved in ch. 1, the
// assistant is caged in ch. 5 whatever is picked, Rivers
// kills the robbers in ch. 3. The six tone-only dialogue beats
// (P02, P04, P05, R02, T03, S02) have NO entries: any tag for
// them refuses in RecordIntroChoice, and level code completes
// them with AdvanceBeat instead.
struct FEchoIntroChoiceEffect
{
	// Choice beat id, e.g. "P02a".
	FName BeatId;

	// Choice tag, e.g. "announce" / "hold".
	FName Tag;

	// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
	// e.g. "board_announce_now" — every intro choice effect
	// sets exactly one flag (no no-flag entries).
	FName Flag;

	// The follow-up line printed after the pick.
	FString Followup;
};

// One intro story-beat note (intro_runtime.py _complete): a
// message with NO state change. I03 is the scripted loss
// (Isabella is shot after 8 s of hiding — the director says
// so plainly, it does not pretend the player won); S04 is
// the portal into Trial 1. The intro director broadcasts the
// note on OnIntroStoryBeatNoted when the beat completes;
// level code and the widget show it.
struct FEchoIntroBeatNote
{
	// Beat id, e.g. "I03".
	FName BeatId;

	// The note line.
	FString Note;
};

// Static access to the generated intro table.
struct FEchoIntroData
{
	// All 6 chapters, keyed by chapter id.
	static const TMap<FName, FEchoIntroChapterSpec>& GetChapters();

	// Chapter ids in runtime order (P, 1, 2, 3, 4, 5 — the
	// intro_beats.py BEATS order). The director's resume walk
	// uses this order, never alphabetical.
	static const TArray<FName>& GetChapterOrder();

	// One chapter spec, or nullptr when the id is unknown.
	static const FEchoIntroChapterSpec* FindChapter(FName ChapterId);

	// The chapter a beat belongs to, or nullptr when no
	// chapter's chain holds that beat id.
	static const FEchoIntroChapterSpec* FindChapterForBeat(FName BeatId);

	// All 10 intro choice effects, in (beat, tag) order.
	static const TArray<FEchoIntroChoiceEffect>& GetChoiceEffects();

	// One choice effect, or nullptr when the (beat, tag) pair
	// has none (an unknown tag, or a tone-only beat like P05,
	// which has no CHOICE_EFFECTS entries at all).
	static const FEchoIntroChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

	// The choice tags for a beat, in table order ("announce",
	// "hold" for P02a). Empty for a beat with no choices.
	static TArray<FName> GetChoiceTags(FName BeatId);

	// All 2 intro story-beat notes, in beat-id order.
	static const TArray<FEchoIntroBeatNote>& GetBeatNotes();

	// One story-beat note, or nullptr when the beat has none.
	static const FEchoIntroBeatNote* FindBeatNote(FName BeatId);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoIntroChapterSpec> BuildChapters();
	static TArray<FEchoIntroChoiceEffect> BuildChoiceEffects();
	static TArray<FEchoIntroBeatNote> BuildBeatNotes();
};
