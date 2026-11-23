// Trials data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_trials_data.py
// The Python directors are the source of truth
// (trial1_beats.py BEATS / TRIGGERS / DIALOGUE for Trial 1,
// trials_beats.py CHAPTERS / BEATS / TRIGGERS / DIALOGUE /
// CHECKLIST / FAIL_STATES / RETURN_TO for Trials 2-7,
// dialogue.py CHOICE_EFFECTS after deepen/deepen3/deepen4.
// register(), trials_difficulty.py DIFFICULTY, and
// game_state.py CHAPTER_MAP + the trial handoff dicts — 7
// trials, 169 beats, 68 choice effects, 8 fail states). This
// file mirrors every trial, so the C++ trials director (code
// sprint 27) walks the same trials the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on
// USTRUCT aggregate rules.
//
// A trial's beats ARE its stages, in order: the Python
// directors have no separate stage list (trials_beats.
// next_beat / trial1_beats.beat_index return the first beat
// not in completed_beats). The director derives the current
// beat from the save's CompletedBeats, so no new save field
// is needed to remember where a trial stands — a reload
// resumes at the first uncompleted beat of the trial.
//
// Trial progress (the save's TrialProgress map, trial id ->
// beats completed) is DERIVED from CompletedBeats, live, by
// save_convert.py derive_trial_progress: Trial 1 counts only
// the base beats (^B\\d{2}$ — B01..B12, twelve at most; the
// suffixed beats B01a / B12a do NOT count), Trials 2-7 count
// every beat with their prefix (^TnB\\.). IsBeatOfTrial
// below is that rule, in C++; the director owns the live
// count, the save converter owns the conversion-time
// derivation, and the two must never disagree —
// cpp_validate.py checks the rule against the Python
// prefixes.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// One beat of a trial (trial1_beats.py / trials_beats.py
// BEATS entry). A plain struct, not a USTRUCT: the trials
// director exposes the beat's fields as its own properties
// and takes the spec by const reference.
struct FEchoTrialBeatSpec
{
	// Beat id, e.g. "B03a" (Trial 1) or "T2B.6" (Trial 2).
	// The .5-style choice beats and the suffixed reflection
	// beats sort after the beat they deepen, in BEATS order.
	FName BeatId;

	// Trial id, e.g. "T2".
	FName TrialId;

	// Chapter id, e.g. "6b" — the chapter the beat is played
	// in (game_state.py CHAPTERS).
	FName ChapterId;

	// Beat name, e.g. "Stop the Ignition".
	FString Name;

	// The objective text, as printed on screen ("Stop him
	// lighting it. Choose: save the child first, or the
	// building?"). The HUD trials-progress panel shows this
	// for the current beat.
	FString Objective;

	// Trigger name, e.g. "TRG_T2_Choose" — level code uses it
	// to find the trigger volume that completes the beat.
	FName Trigger;

	// The beat kind the Python directors run for this beat
	// ("hold (1.5 s) at the dumpster", "stealth: ...",
	// "dialogue: ...", "puzzle: ...", "shift: ...", "vehicle:
	// ..."). Level code reads it to decide what completes
	// the beat; the director itself only checks the beat id.
	// Trial 1's mechanics are free-form strings (trial1_beats
	// predates the trials' mechanic vocabulary); Trials 2-7
	// use the shared kinds (objective / hold / checklist /
	// dialogue / sight / collectible / shift / combat /
	// stealth / puzzle / vehicle).
	FString Mechanic;

	// The line printed when the beat opens (on_start), and the
	// line printed when it completes (on_done). The HUD shows
	// these with the objective; the director never prints
	// them itself.
	FString OnStart;
	FString OnDone;

	// The script reference, e.g. "p.10 'walk to the address'"
	// — Trial 1 only (trial1_beats.py "script"); empty for
	// Trials 2-7, whose beats carry no script page.
	FString ScriptRef;

	// Where a failed beat restarts the player (the beat's
	// "checkpoint" tuple: x, y, z, yaw). The fail-state
	// listener replays the checkpoint beat; level code
	// teleports the player here. A fail is a retry, never a
	// death.
	FVector CheckpointLocation;
	float CheckpointYaw = 0.0f;

	// Flags this beat reads — set by an earlier beat's
	// dialogue choice (trials_beats.py "reads_flags", e.g.
	// T2B.12a reads saved_child_1978 / saved_building_1978).
	// The Sight close / objective text changes with them;
	// the trial outcome never does.
	TArray<FName> ReadsFlags;

	// Checklist items for a checklist beat (trials_beats.py
	// CHECKLIST): the trigger ids, in order, and their
	// labels ("rooftop 1: the tenement roof"). Empty for
	// every other beat. Level code advances the checklist as
	// the triggers fire; the director completes the beat
	// when level code calls AdvanceBeat.
	TArray<FName> ChecklistTriggers;
	TArray<FString> ChecklistLabels;
};

// One trial's difficulty note (trials_difficulty.py
// DIFFICULTY). A fail is a retry, never a death: the beat
// restarts from RetryFrom, and quitting without a quick-save
// resumes at WorstCaseResume — the last autosave checkpoint
// already passed when the trial starts.
struct FEchoTrialDifficulty
{
	// What makes the trial hard, in one line.
	FString HardPart;

	// The player skill it tests.
	FString Skill;

	// The beat a fail restarts from (always a beat of this
	// trial's chapter).
	FName RetryFrom;

	// The last autosave checkpoint already passed when the
	// trial starts (game_state.py AUTOSAVE_CHECKPOINTS) — the
	// honest worst case for quitting without a quick-save.
	FName WorstCaseResume;

	// The retry cost, in prose (names only beats of this
	// trial's chapter or real autosave checkpoints).
	FString RetryCost;
};

// One trial fail state (trials_beats.py FAIL_STATES, the
// deepening-6 gameplay beats). The beat restarts from
// itself; the world reacts (Consequence); the cost is
// headache, never a checkpoint — no trial promises one
// mid-beat.
struct FEchoTrialFailState
{
	// Beat id, e.g. "T2B.10d".
	FName BeatId;

	// What went wrong ("Seen twice on the rooftops and the
	// second man raises the alarm.").
	FString Fail;

	// The beat the fail restarts from — always the beat
	// itself (a retry, never a death).
	FName RetryFrom;

	// How the world reacts ("The alley is watched when you
	// leave — Tyler has to carry the arsonist out the front,
	// past the neighbours.").
	FString Consequence;

	// The headache cost of the fail (5.0 — trials_beats.py
	// FAIL_STATES cost ("headache", 5), every entry).
	float HeadacheCost = 5.0f;
};

// One trial choice effect (dialogue.py CHOICE_EFFECTS entry
// for a trial beat, after deepen/deepen3/deepen4.register()).
// A choice sets a flag the present remembers; it never
// changes the trial outcome. The fourteen tone-only dialogue
// beats (T2B.10a, T3B.3, T3B.7, T3B.7a, T3B.9a, T4B.2a,
// T4B.4 — the only three-option beat — T5B.2a, T5B.4,
// T6B.2a, T6B.4, T7B.2a, T7B.3, T3B.12) have NO entries:
// any tag for them refuses in RecordTrialChoice, and level
// code completes them with AdvanceBeat instead.
struct FEchoTrialChoiceEffect
{
	// Choice beat id, e.g. "T2B.6".
	FName BeatId;

	// Choice tag, e.g. "save_child" / "save_building".
	FName Tag;

	// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
	// e.g. "saved_child_1978" — or NAME_None when the pick
	// sets no flag (never for a trial choice beat: every
	// entry here sets one; tone-only beats have no entries
	// at all).
	FName Flag;

	// The follow-up line printed after the pick.
	FString Followup;
};

// One trial (trial1_beats.py / trials_beats.py CHAPTERS +
// game_state.py CHAPTER_MAP + the trial handoff dicts).
struct FEchoTrialSpec
{
	// Trial id, e.g. "T2" — the save's TrialProgress key.
	FName TrialId;

	// Chapter id, e.g. "6b" (trials_difficulty.py
	// CHAPTER_FOR_TRIAL).
	FName ChapterId;

	// Display name, e.g. "The Fire of '78" — from the
	// trials_beats.py section headers (T4's "The Elevated
	// Extension" is a descriptive label from trials-plan.md;
	// Trial 1 has no subtitle, so it is "Trial 1").
	FString Name;

	// The trial's map, e.g. "L_Trial2_Riverside1978".
	FName Map;

	// The timeline state on entry (game_state.py
	// CHAPTER_MAP), e.g. S1 for Trial 2.
	ETimelineState EntryState = ETimelineState::Invalid;

	// Who the player plays as, e.g. "Rivers (+Tyler, John)"
	// or "Death Squad operative (Unit 14)".
	FString PlayAs;

	// Where the trial hands back (game_state.py handoff
	// dicts): the chapter, the map, and the state the trial
	// leaves the player in — e.g. Trial 2 returns to
	// chapter "6c" on L_Trial3_Midtown1990s in S1a.
	FName ReturnChapter;
	FName ReturnMap;
	ETimelineState ReturnState = ETimelineState::Invalid;

	// The open flag (game_state.py handoff methods), e.g.
	// "trial4_open" — or NAME_None when the trial has none
	// (Trial 1: the intro handoff adds intro_complete;
	// Trial 3: T2's completion opens it; Trial 2's
	// trials_2_3_open is the detour flag, set when B12
	// completes — see DetourFromBeat).
	FName OpenFlag;

	// The completion flag (game_state.py handoff methods),
	// e.g. "trial4_complete" — written by the trials
	// director's FinishTrial. There is NO quest link: no
	// quest chain holds a trial beat (verified: zero overlap
	// between the 634 quest-stage beats and the 169 trial
	// beats), so the quest director never touches a trial,
	// and this director owns the flag itself — the deliberate
	// difference from the historic director, whose flag the
	// quest director writes.
	FName CompleteFlag;

	// Extra completion flags (Trial 3 only:
	// "trials_2_3_complete").
	TArray<FName> ExtraCompleteFlags;

	// Trial 1's detour branch only (TRIAL1_TO_TRIALS2):
	// completing DetourFromBeat ("B12") opens Trials 2-3
	// (flag trials_2_3_open) and hands to DetourChapter
	// ("6b") on DetourMap ("L_Trial2_Riverside1978").
	// NAME_None / empty for Trials 2-7, which have a single
	// return each.
	FName DetourChapter;
	FName DetourMap;
	FName DetourFromBeat;

	// The shift beat (one per trial — B11 for Trial 1,
	// T2B.11 / T3B.10 / T4B.6 / T5B.6 / T6B.6 / T7B.6) and
	// its live ripple (from -> to), the seconds the wave
	// takes, and the headache it costs (timeline_runtime.py
	// RIPPLE_SECONDS / RIPPLE_HEADACHE — 12 s / +25 for
	// Trials 2-7; Trial 1's shift is 11 s, T1_SHIFT_FRAMES
	// / FPS). The timeline move itself is the time-travel
	// manager's job, never this director's; the shift beat
	// only tells level code what to drive.
	FName ShiftBeatId;
	ETimelineState ShiftFrom = ETimelineState::Invalid;
	ETimelineState ShiftTo = ETimelineState::Invalid;
	float ShiftSeconds = 0.0f;
	float ShiftHeadacheCost = 25.0f;

	// The trial's difficulty note.
	FEchoTrialDifficulty Difficulty;

	// The beat chain, in order (trial1_beats.py /
	// trials_beats.py BEATS). The shift beat sits mid-chain
	// — the reflection beats come after it — and the last
	// beat is the close (B12a, T2B.12j, T3B.12j, T4B.7i,
	// T5B.7i, T6B.7i, T7B.7i). When it is marked complete,
	// the trial is done.
	TArray<FEchoTrialBeatSpec> Beats;

	// The trial's first beat ("B01" for Trial 1, "T2B.1"
	// for Trial 2), or NAME_None when the trial has no beats
	// (never for the 7).
	FName GetArrivalBeatId() const
	{
		return Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
	}

	// The trial's last beat (the close), or NAME_None.
	FName GetCompletionBeatId() const
	{
		return Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
	}

	// One beat of this trial, or nullptr when the id is not
	// in this trial's chain.
	const FEchoTrialBeatSpec* FindBeat(FName BeatId) const
	{
		for (const FEchoTrialBeatSpec& Beat : Beats)
		{
			if (Beat.BeatId == BeatId)
			{
				return &Beat;
			}
		}
		return nullptr;
	}
};

// Static access to the generated trials table.
struct FEchoTrialsData
{
	// All 7 trials, keyed by trial id.
	static const TMap<FName, FEchoTrialSpec>& GetTrials();

	// Trial ids in trials_difficulty.py TRIALS order
	// (T1..T7). The director's resume walk and the HUD
	// progress list use this order, never alphabetical.
	static const TArray<FName>& GetTrialOrder();

	// One trial spec, or nullptr when the id is unknown.
	static const FEchoTrialSpec* FindTrial(FName TrialId);

	// The trial a beat belongs to, or nullptr when no
	// trial's chain holds that beat id.
	static const FEchoTrialSpec* FindTrialForBeat(FName BeatId);

	// The chapter id for a trial ("6" for T1, "6b" for T2),
	// or NAME_None for an unknown trial.
	static FName GetChapterForTrial(FName TrialId);

	// The trial id for a chapter, or NAME_None for an unknown
	// chapter.
	static FName GetTrialForChapter(FName ChapterId);

	// True when BeatId counts toward TrialId's live progress
	// (save_convert.py derive_trial_progress): Trial 1
	// counts only the base beats (^B\\d{2}$ — B01..B12;
	// the suffixed beats B01a / B12a do NOT count), Trials
	// 2-7 count every beat with their prefix (^TnB\\.).
	static bool IsBeatOfTrial(FName TrialId, FName BeatId);

	// All 68 trial choice effects, in (beat, tag) order.
	static const TArray<FEchoTrialChoiceEffect>& GetChoiceEffects();

	// One choice effect, or nullptr when the (beat, tag) pair
	// has none (an unknown tag, or a tone-only beat like
	// T4B.4, which has no CHOICE_EFFECTS entries at all).
	static const FEchoTrialChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

	// The choice tags for a beat, in table order
	// ("save_child", "save_building" for T2B.6). Empty for a
	// beat with no choices.
	static TArray<FName> GetChoiceTags(FName BeatId);

	// All 8 trial fail states, in beat-id order.
	static const TArray<FEchoTrialFailState>& GetFailStates();

	// One fail state, or nullptr when the beat has none
	// (only the eight deepening-6 gameplay beats do).
	static const FEchoTrialFailState* FindFailState(FName BeatId);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoTrialSpec> BuildTrials();
	static TArray<FEchoTrialChoiceEffect> BuildChoiceEffects();
	static TArray<FEchoTrialFailState> BuildFailStates();
};
