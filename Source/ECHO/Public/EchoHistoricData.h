// Historic data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_historic_data.py
// The Python directors are the source of truth
// (historic_beats.py BEATS / CHAPTERS / FIGURES / RETURN_TO /
// RETURN_MAP / BEAT_EFFECTS / HISTORIC_QUESTS, and dialogue.py
// CHOICE_EFFECTS for the historic choice beats, after
// deepen.py / deepen3.py / deepen4.py register() — 40 chapters,
// 332 beats, 90 choice effects, 45 beat effects). This file
// mirrors every historic chapter, so the C++ historic director
// (code sprint 26) walks the same chapters the offline
// validators check. Plain member assignment is used throughout,
// not aggregate initialisation, so nothing here depends on
// USTRUCT aggregate rules.
//
// A chapter's beats ARE its stages, in order: the Python
// directors have no separate stage list
// (historic_beats.next_beat returns the first beat not in
// completed_beats). The director derives the current beat from
// the save's CompletedBeats, so no new save field is needed to
// remember where a chapter stands — a reload resumes at the
// first uncompleted beat of the chapter.

#pragma once

#include "CoreMinimal.h"

// One beat of a historic chapter (historic_beats.py BEATS
// entry). A plain struct, not a USTRUCT: the historic director
// exposes the beat's fields as its own properties and takes the
// spec by const reference.
struct FEchoHistoricBeatSpec
{
	// Beat id, e.g. "H1B.5" — the .5 beat of every chapter is
	// the intervene-vs-distract choice; the last beat of a
	// chapter is the shift home (mechanic "shift").
	FName BeatId;

	// Chapter id, e.g. "H1".
	FName ChapterId;

	// Beat name, e.g. "Intervene or Distract".
	FString Name;

	// The objective text, as printed on screen ("The Squad's
	// man moves toward Cai Lun. Stop him — directly, or by
	// distraction."). The HUD historic-progress panel shows
	// this for the current beat.
	FString Objective;

	// Trigger name, e.g. "TRG_H1_Choice" — level code uses it
	// to find the trigger volume that completes the beat.
	FName Trigger;

	// The beat kind the Python directors run for this beat
	// ("objective", "sight", "checklist", "puzzle", "dialogue",
	// "stealth", "hold", "collectible", "shift"). Level code
	// reads it to decide what completes the beat; the director
	// itself only checks the beat id.
	FString Mechanic;

	// The line printed when the beat opens (historic_beats.py
	// on_start), and the line printed when it completes
	// (on_done). The HUD shows these with the objective; the
	// director never prints them itself.
	FString OnStart;
	FString OnDone;
};

// One historic chapter (historic_beats.py CHAPTERS / FIGURES /
// HISTORIC_QUESTS entry + its beat chain).
struct FEchoHistoricChapterSpec
{
	// Chapter id, e.g. "H1".
	FName ChapterId;

	// The historic quest id for this chapter, e.g.
	// "Q_HIST_CHINA" (historic_beats.HISTORIC_QUESTS, joined
	// by the quest -> chapter map — see gen_historic_data.py).
	FName QuestId;

	// The figure Josh saves, e.g. "Cai Lun".
	FString Figure;

	// The year, e.g. "105 CE".
	FString Year;

	// The place, e.g. "Luoyang, Han China".
	FString Place;

	// What the Squad is trying to erase, e.g. "paper — the
	// Squad wants the presentation to Emperor He to never
	// happen".
	FString Threat;

	// The chapter's map, e.g. "L_Historic_China105".
	FName Map;

	// The beat chain, in order (historic_beats.py BEATS).
	// The last beat is the shift home: when it is marked
	// complete, the chapter is done.
	TArray<FEchoHistoricBeatSpec> Beats;

	// The chapter's first beat ("H1B.1"), or NAME_None when
	// the chapter has no beats (never for the 40).
	FName GetArrivalBeatId() const
	{
		return Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
	}

	// The chapter's last beat (the shift home), or NAME_None.
	FName GetCompletionBeatId() const
	{
		return Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
	}

	// One beat of this chapter, or nullptr when the id is not
	// in this chapter's chain.
	const FEchoHistoricBeatSpec* FindBeat(FName BeatId) const
	{
		for (const FEchoHistoricBeatSpec& Beat : Beats)
		{
			if (Beat.BeatId == BeatId)
			{
				return &Beat;
			}
		}
		return nullptr;
	}

	// The open flag historic_runtime._activate_chapter sets on
	// entry: "historic_h1_open" for chapter H1, lower-cased.
	// A READ helper only — the anchor director writes this
	// flag (MarkAnchorOpen); this director never writes it.
	FName GetHistoricOpenFlag() const
	{
		return FName(*FString::Printf(TEXT("historic_%s_open"),
			*ChapterId.ToString().ToLower()));
	}

	// The completion flag historic_runtime._advance_chapter
	// records: "historic_h1_complete" for chapter H1,
	// lower-cased. A READ helper only — the quest director
	// writes this flag (FinishQuest on the historic quest);
	// this director never writes it, and never touches
	// QuestsDone.
	FName GetHistoricCompleteFlag() const
	{
		return FName(*FString::Printf(TEXT("historic_%s_complete"),
			*ChapterId.ToString().ToLower()));
	}
};

// One historic choice effect (dialogue.py CHOICE_EFFECTS entry
// for a historic beat, after deepen/deepen3/deepen4.register()).
// The .5 beat of every chapter is the save choice — HOW, not
// whether: intervene (the Squad sees your face) or distract
// (the Squad never sees you). Both save the figure; the
// micro-ripple is applied by the chapter's final beat, never
// by the choice.
struct FEchoHistoricChoiceEffect
{
	// Choice beat id, e.g. "H1B.5".
	FName BeatId;

	// Choice tag, e.g. "intervene" / "distract".
	FName Tag;

	// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
	// e.g. "squad_knows_josh" for intervene, "squad_blind"
	// for distract — or NAME_None when the pick sets no flag
	// (a tone-only pick, e.g. H2B.4 "warn_giuliano").
	FName Flag;

	// The follow-up line printed after the pick.
	FString Followup;
};

// One historic beat effect (historic_beats.py BEAT_EFFECTS
// entry): the micro-ripple or plain flag a beat applies on
// completion. No historic beat touches a fixed point — the
// figures are not in FIXED_POINTS, and the generator asserts
// that.
struct FEchoHistoricBeatEffect
{
	// Beat id, e.g. "H1B.8".
	FName BeatId;

	// The micro-ripple's anchor and act, e.g. ("H1",
	// "save_cai_lun") — or NAME_None when the beat applies no
	// ripple (the two flag-only beats, H2B.7 and H5B.7).
	FName MicroRippleAnchor;
	FName MicroRippleAct;

	// A plain shared-state flag to set, e.g.
	// "echo_medici_coin" (H2B.7) — or NAME_None when the beat
	// sets no flag (the 43 ripple beats).
	FName Flag;
};

// Static access to the generated historic table.
struct FEchoHistoricData
{
	// All 40 chapters, keyed by chapter id.
	static const TMap<FName, FEchoHistoricChapterSpec>& GetChapters();

	// Chapter ids in historic_beats.py CHAPTERS order
	// (H1..H40). The director's resume walk and the HUD
	// progress list use this order, never alphabetical.
	static const TArray<FName>& GetChapterOrder();

	// One chapter spec, or nullptr when the id is unknown.
	static const FEchoHistoricChapterSpec* FindChapter(FName ChapterId);

	// The chapter a beat belongs to, or nullptr when no
	// chapter's chain holds that beat id.
	static const FEchoHistoricChapterSpec* FindChapterForBeat(FName BeatId);

	// The chapter every historic visit returns to ("13b" —
	// historic_beats.py RETURN_TO, the same for all 40).
	static FName GetReturnChapter();

	// The map every historic visit returns to ("L_Josh_FAR" —
	// historic_beats.py RETURN_MAP).
	static FName GetReturnMap();

	// All 90 historic choice effects, in (beat, tag) order.
	static const TArray<FEchoHistoricChoiceEffect>& GetChoiceEffects();

	// One choice effect, or nullptr when the (beat, tag) pair
	// has none (an unknown tag, or a tone-only beat like
	// H5B.4, which has no CHOICE_EFFECTS entries at all).
	static const FEchoHistoricChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

	// The choice tags for a beat, in table order ("intervene",
	// "distract" for a .5 beat). Empty for a beat with no
	// choices.
	static TArray<FName> GetChoiceTags(FName BeatId);

	// All 45 historic beat effects, in beat-id order.
	static const TArray<FEchoHistoricBeatEffect>& GetBeatEffects();

	// One beat effect, or nullptr when the beat applies none.
	static const FEchoHistoricBeatEffect* FindBeatEffect(FName BeatId);

private:
	// Builders for the tables above (plain member assignment).
	static TMap<FName, FEchoHistoricChapterSpec> BuildChapters();
	static TArray<FEchoHistoricChoiceEffect> BuildChoiceEffects();
	static TArray<FEchoHistoricBeatEffect> BuildBeatEffects();
};
