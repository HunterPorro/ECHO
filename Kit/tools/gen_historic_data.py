"""Generate the C++ historic data table from the Python directors.

    python3 Kit/tools/gen_historic_data.py

The Python directors are the source of truth for historic chapters
(historic_beats.py BEATS / CHAPTERS / FIGURES / RETURN_TO /
RETURN_MAP / BEAT_EFFECTS / HISTORIC_QUESTS, and dialogue.py
CHOICE_EFFECTS for the historic choice beats — after
deepen.py / deepen3.py / deepen4.py register(), which merge
the sprint-4 choice effects for H1B.7b / H3B.7b / H5B.7b into
dialogue.CHOICE_EFFECTS). This script mirrors them into
Source/ECHO/Public/EchoHistoricData.h and
Source/ECHO/Private/EchoHistoricData.cpp, so the C++ historic
director (code sprint 26) walks the same 40 chapters and 332
beats the offline validators check — no hand transcription,
no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any historic director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every chapter / beat / choice / effect field-for-field
against the Python tables.

The historic quest -> chapter map lives in exactly one place in
Python — echo_validate.py _quests — and is copied here, with
that citation, because historic_beats.HISTORIC_QUESTS carries
no chapter field and historic_beats.BEATS carries no quest
field; the two are joined only by that map. It is the same copy
gen_quest_data.py carries. If a historic quest is added, add it
to the map here AND in echo_validate.py AND in
gen_quest_data.py, or the generators fail loudly.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import historic_beats as HB
from echo_kit import dialogue as DLG
from echo_kit import time_travel as TT
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Quest id -> historic chapter (H1..H40). The ONLY place in
# Python that joins a historic quest id to its beat chapter is
# echo_validate.py _quests; this is a copy of that map (the
# same copy gen_quest_data.py carries). The order is the
# registry order (H1 first), so index i of HISTORIC_QUESTS is
# chapter H(i+1) — the generator asserts the pairing below
# instead of trusting it.
HISTORIC_QUEST_CHAPTERS = {
    "Q_HIST_CHINA": "H1", "Q_HIST_FLORENCE": "H2",
    "Q_HIST_KYOTO": "H3", "Q_HIST_EGYPT": "H4",
    "Q_HIST_SYRACUSE": "H5", "Q_HIST_ALEXANDRIA": "H6",
    "Q_HIST_FLORENCE1503": "H7", "Q_HIST_LONDON": "H8",
    "Q_HIST_PARIS": "H9", "Q_HIST_CAMBRIDGE": "H10",
    "Q_HIST_MAINZ": "H11", "Q_HIST_ROME": "H12",
    "Q_HIST_SCUTARI": "H13", "Q_HIST_MONTGOMERY": "H14",
    "Q_HIST_LANGLEY": "H15", "Q_HIST_PRAGUE": "H16",
    "Q_HIST_LYME": "H17", "Q_HIST_DOWNE": "H18",
    "Q_HIST_CAMBRIDGE1687": "H19", "Q_HIST_COMBAHEE": "H20",
    "Q_HIST_FROMBORK": "H21", "Q_HIST_BRNO": "H22",
    "Q_HIST_PARIS1885": "H23", "Q_HIST_GOMBE": "H24",
    "Q_HIST_SILVERSPRING": "H25",
    "Q_HIST_ALEXANDRIA300": "H26", "Q_HIST_CROTON": "H27",
    "Q_HIST_LONDON1928": "H28", "Q_HIST_PITTSBURGH": "H29",
    "Q_HIST_LONDON1953": "H30",
    "Q_HIST_BOSTON1876": "H31", "Q_HIST_MENLOPARK1879": "H32",
    "Q_HIST_KITTYHAWK1903": "H33", "Q_HIST_HARBOURGRACE1932": "H34",
    "Q_HIST_MOON1969": "H35",
    "Q_HIST_NEWYORK1888": "H36", "Q_HIST_LONDON1837": "H37",
    "Q_HIST_PHILADELPHIA1952": "H38", "Q_HIST_PARIS1829": "H39",
    "Q_HIST_CANAVERAL1983": "H40",
}

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a historic chapter, beat, choice, or
# beat effect — the generator fails loudly instead of silently
# writing a short table.
EXPECTED_CHAPTERS = 40
EXPECTED_BEATS = 332
EXPECTED_CHOICE_EFFECTS = 90
EXPECTED_BEAT_EFFECTS = 45
EXPECTED_RIPPLE_EFFECTS = 43


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the
    historic tables are em dashes (U+2014) and curly quotes /
    apostrophes, which become \\u escapes — valid in a TEXT()
    literal on every platform UE 5.8 targets (wide on Windows,
    UTF-8 elsewhere)."""
    out = []
    for ch in text:
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ord(ch) > 127:
            out.append("\\u%04x" % ord(ch))
        else:
            out.append(ch)
    return "".join(out)


def is_historic_beat(beat_id):
    return re.match(r"^H\d+B\.", beat_id) is not None


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen4 merges the H1B.7b / H3B.7b /
    # H5B.7b choice effects into dialogue.CHOICE_EFFECTS and
    # its 8 ripples into time_travel.MICRO_RIPPLES. Call the
    # register()s FIRST, then read the tables.
    _D1.register()
    _D3.register()
    _D4.register()

    chapters = {}  # chapter id -> {quest, figure, year, place, threat, map, beats}
    for chapter in HB.CHAPTERS:
        _map, _sid, _who = HB.CHAPTERS[chapter]
        assert _sid == "S3" and _who == "Josh", \
            "historic chapter %s entry state / actor changed (%r, %r)" % (chapter, _sid, _who)
        assert HB.RETURN_TO.get(chapter) == "13b", \
            "historic chapter %s does not return to 13b" % chapter
        figure, year, place, threat = HB.FIGURES[chapter]
        beats = HB.beats_for(chapter)
        assert len(beats) >= 1, "historic chapter %s has no beats" % chapter
        assert beats[0]["id"] == "%sB.1" % chapter, \
            "historic chapter %s first beat is %s, not %sB.1" % (chapter, beats[0]["id"], chapter)
        assert beats[-1]["mechanic"] == "shift", \
            "historic chapter %s last beat %s is not the shift home" % (chapter, beats[-1]["id"])
        chapters[chapter] = {
            "quest": None,
            "figure": figure,
            "year": year,
            "place": place,
            "threat": threat,
            "map": _map,
            "beats": [{"id": b["id"], "name": b["name"],
                       "objective": b["objective"],
                       "trigger": b["trigger"],
                       "mechanic": b["mechanic"],
                       "on_start": b.get("on_start", ""),
                       "on_done": b.get("on_done", "")} for b in beats],
        }
    assert HB.RETURN_MAP == "L_Josh_FAR", \
        "historic RETURN_MAP changed (%r)" % HB.RETURN_MAP
    # Quest -> chapter pairing (registry order check, like
    # gen_quest_data.py).
    quest_by_chapter = {}
    for q in HB.HISTORIC_QUESTS:
        qid = q["id"]
        chapter = HISTORIC_QUEST_CHAPTERS.get(qid)
        assert chapter, "historic quest %s has no chapter in HISTORIC_QUEST_CHAPTERS" % qid
        idx = HB.HISTORIC_QUESTS.index(q)
        assert chapter == "H%d" % (idx + 1), \
            "historic quest %s maps to %s but sits at registry index %d" % (qid, chapter, idx)
        assert chapter in chapters, "historic quest %s maps to unknown chapter %s" % (qid, chapter)
        quest_by_chapter[chapter] = qid
    assert len(quest_by_chapter) == len(chapters), \
        "historic chapters without a quest: %s" % sorted(set(chapters) - set(quest_by_chapter))
    for chapter, qid in quest_by_chapter.items():
        chapters[chapter]["quest"] = qid

    total_beats = sum(len(spec["beats"]) for spec in chapters.values())
    all_beat_ids = [b["id"] for spec in chapters.values() for b in spec["beats"]]
    assert len(set(all_beat_ids)) == len(all_beat_ids), "historic beats have duplicate ids"

    # Choice effects: the historic entries of the MERGED
    # dialogue.CHOICE_EFFECTS (dialogue.py + deepen4's
    # H1B.7b / H3B.7b / H5B.7b). Every choice beat must be a
    # dialogue-mechanic historic beat, and every entry's beat
    # must exist in the chapter tables.
    choice_effects = []
    for (bid, tag), fx in sorted(DLG.CHOICE_EFFECTS.items()):
        if not is_historic_beat(bid):
            continue
        assert bid in all_beat_ids, \
            "historic choice effect names unknown beat %s" % bid
        choice_effects.append({"beat": bid, "tag": tag,
                               "flag": fx.get("flag", ""),
                               "followup": fx.get("followup", "")})
    # Beat effects: historic_beats.BEAT_EFFECTS — micro-ripples
    # (which must exist in the merged MICRO_RIPPLES) and plain
    # flags. No historic beat touches a fixed point: the
    # figures are not in FIXED_POINTS.
    beat_effects = []
    for bid, fx in sorted(HB.BEAT_EFFECTS.items()):
        assert bid in all_beat_ids, \
            "historic beat effect names unknown beat %s" % bid
        assert "fixed_point" not in fx, \
            "historic beat %s touches a fixed point — the figures are not fixed points" % bid
        ripple = fx.get("micro_ripple")
        if ripple is not None:
            assert ripple in TT.MICRO_RIPPLES, \
                "historic beat %s ripples (%s, %s), which no MICRO_RIPPLES entry covers" % ((bid,) + ripple)
        beat_effects.append({"beat": bid,
                             "ripple_anchor": ripple[0] if ripple else "",
                             "ripple_act": ripple[1] if ripple else "",
                             "flag": fx.get("flag", "")})
    ripple_effects = sum(1 for e in beat_effects if e["ripple_anchor"])

    assert len(chapters) == EXPECTED_CHAPTERS, \
        "expected %d historic chapters, found %d — bump EXPECTED_CHAPTERS if the Python directors added one" % (EXPECTED_CHAPTERS, len(chapters))
    assert total_beats == EXPECTED_BEATS, \
        "expected %d historic beats, found %d" % (EXPECTED_BEATS, total_beats)
    assert len(choice_effects) == EXPECTED_CHOICE_EFFECTS, \
        "expected %d historic choice effects, found %d" % (EXPECTED_CHOICE_EFFECTS, len(choice_effects))
    assert len(beat_effects) == EXPECTED_BEAT_EFFECTS, \
        "expected %d historic beat effects, found %d" % (EXPECTED_BEAT_EFFECTS, len(beat_effects))
    assert ripple_effects == EXPECTED_RIPPLE_EFFECTS, \
        "expected %d historic micro-ripple effects, found %d" % (EXPECTED_RIPPLE_EFFECTS, ripple_effects)
    # Every .5 choice beat has exactly the two tags (intervene
    # / distract); the other dialogue beats have exactly two
    # tags as well (their own pair). H5B.4 is the one
    # dialogue-mechanic historic beat with NO choice entries:
    # a tone-only pick, recorded but with no flag.
    choice_beats = sorted({e["beat"] for e in choice_effects})
    assert len(choice_beats) == 45, \
        "expected 45 historic choice beats, found %d" % len(choice_beats)
    for bid in choice_beats:
        assert len([e for e in choice_effects if e["beat"] == bid]) == 2, \
            "historic choice beat %s must have exactly 2 tags" % bid
    dialogue_beats = sorted(b["id"] for spec in chapters.values()
                            for b in spec["beats"] if b["mechanic"] == "dialogue")
    assert sorted(set(dialogue_beats) - set(choice_beats)) == ["H5B.4"], \
        "dialogue beats without choice entries changed: %s" % sorted(set(dialogue_beats) - set(choice_beats))

    header = """// Historic data for ECHO (Unreal 5.8).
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
\t// Beat id, e.g. "H1B.5" — the .5 beat of every chapter is
\t// the intervene-vs-distract choice; the last beat of a
\t// chapter is the shift home (mechanic "shift").
\tFName BeatId;

\t// Chapter id, e.g. "H1".
\tFName ChapterId;

\t// Beat name, e.g. "Intervene or Distract".
\tFString Name;

\t// The objective text, as printed on screen ("The Squad's
\t// man moves toward Cai Lun. Stop him — directly, or by
\t// distraction."). The HUD historic-progress panel shows
\t// this for the current beat.
\tFString Objective;

\t// Trigger name, e.g. "TRG_H1_Choice" — level code uses it
\t// to find the trigger volume that completes the beat.
\tFName Trigger;

\t// The beat kind the Python directors run for this beat
\t// ("objective", "sight", "checklist", "puzzle", "dialogue",
\t// "stealth", "hold", "collectible", "shift"). Level code
\t// reads it to decide what completes the beat; the director
\t// itself only checks the beat id.
\tFString Mechanic;

\t// The line printed when the beat opens (historic_beats.py
\t// on_start), and the line printed when it completes
\t// (on_done). The HUD shows these with the objective; the
\t// director never prints them itself.
\tFString OnStart;
\tFString OnDone;
};

// One historic chapter (historic_beats.py CHAPTERS / FIGURES /
// HISTORIC_QUESTS entry + its beat chain).
struct FEchoHistoricChapterSpec
{
\t// Chapter id, e.g. "H1".
\tFName ChapterId;

\t// The historic quest id for this chapter, e.g.
\t// "Q_HIST_CHINA" (historic_beats.HISTORIC_QUESTS, joined
\t// by the quest -> chapter map — see gen_historic_data.py).
\tFName QuestId;

\t// The figure Josh saves, e.g. "Cai Lun".
\tFString Figure;

\t// The year, e.g. "105 CE".
\tFString Year;

\t// The place, e.g. "Luoyang, Han China".
\tFString Place;

\t// What the Squad is trying to erase, e.g. "paper — the
\t// Squad wants the presentation to Emperor He to never
\t// happen".
\tFString Threat;

\t// The chapter's map, e.g. "L_Historic_China105".
\tFName Map;

\t// The beat chain, in order (historic_beats.py BEATS).
\t// The last beat is the shift home: when it is marked
\t// complete, the chapter is done.
\tTArray<FEchoHistoricBeatSpec> Beats;

\t// The chapter's first beat ("H1B.1"), or NAME_None when
\t// the chapter has no beats (never for the 40).
\tFName GetArrivalBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
\t}

\t// The chapter's last beat (the shift home), or NAME_None.
\tFName GetCompletionBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
\t}

\t// One beat of this chapter, or nullptr when the id is not
\t// in this chapter's chain.
\tconst FEchoHistoricBeatSpec* FindBeat(FName BeatId) const
\t{
\t\tfor (const FEchoHistoricBeatSpec& Beat : Beats)
\t\t{
\t\t\tif (Beat.BeatId == BeatId)
\t\t\t{
\t\t\t\treturn &Beat;
\t\t\t}
\t\t}
\t\treturn nullptr;
\t}

\t// The open flag historic_runtime._activate_chapter sets on
\t// entry: "historic_h1_open" for chapter H1, lower-cased.
\t// A READ helper only — the anchor director writes this
\t// flag (MarkAnchorOpen); this director never writes it.
\tFName GetHistoricOpenFlag() const
\t{
\t\treturn FName(*FString::Printf(TEXT("historic_%s_open"),
\t\t\t*ChapterId.ToString().ToLower()));
\t}

\t// The completion flag historic_runtime._advance_chapter
\t// records: "historic_h1_complete" for chapter H1,
\t// lower-cased. A READ helper only — the quest director
\t// writes this flag (FinishQuest on the historic quest);
\t// this director never writes it, and never touches
\t// QuestsDone.
\tFName GetHistoricCompleteFlag() const
\t{
\t\treturn FName(*FString::Printf(TEXT("historic_%s_complete"),
\t\t\t*ChapterId.ToString().ToLower()));
\t}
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
\t// Choice beat id, e.g. "H1B.5".
\tFName BeatId;

\t// Choice tag, e.g. "intervene" / "distract".
\tFName Tag;

\t// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
\t// e.g. "squad_knows_josh" for intervene, "squad_blind"
\t// for distract — or NAME_None when the pick sets no flag
\t// (a tone-only pick, e.g. H2B.4 "warn_giuliano").
\tFName Flag;

\t// The follow-up line printed after the pick.
\tFString Followup;
};

// One historic beat effect (historic_beats.py BEAT_EFFECTS
// entry): the micro-ripple or plain flag a beat applies on
// completion. No historic beat touches a fixed point — the
// figures are not in FIXED_POINTS, and the generator asserts
// that.
struct FEchoHistoricBeatEffect
{
\t// Beat id, e.g. "H1B.8".
\tFName BeatId;

\t// The micro-ripple's anchor and act, e.g. ("H1",
\t// "save_cai_lun") — or NAME_None when the beat applies no
\t// ripple (the two flag-only beats, H2B.7 and H5B.7).
\tFName MicroRippleAnchor;
\tFName MicroRippleAct;

\t// A plain shared-state flag to set, e.g.
\t// "echo_medici_coin" (H2B.7) — or NAME_None when the beat
\t// sets no flag (the 43 ripple beats).
\tFName Flag;
};

// Static access to the generated historic table.
struct FEchoHistoricData
{
\t// All 40 chapters, keyed by chapter id.
\tstatic const TMap<FName, FEchoHistoricChapterSpec>& GetChapters();

\t// Chapter ids in historic_beats.py CHAPTERS order
\t// (H1..H40). The director's resume walk and the HUD
\t// progress list use this order, never alphabetical.
\tstatic const TArray<FName>& GetChapterOrder();

\t// One chapter spec, or nullptr when the id is unknown.
\tstatic const FEchoHistoricChapterSpec* FindChapter(FName ChapterId);

\t// The chapter a beat belongs to, or nullptr when no
\t// chapter's chain holds that beat id.
\tstatic const FEchoHistoricChapterSpec* FindChapterForBeat(FName BeatId);

\t// The chapter every historic visit returns to ("13b" —
\t// historic_beats.py RETURN_TO, the same for all 40).
\tstatic FName GetReturnChapter();

\t// The map every historic visit returns to ("L_Josh_FAR" —
\t// historic_beats.py RETURN_MAP).
\tstatic FName GetReturnMap();

\t// All 90 historic choice effects, in (beat, tag) order.
\tstatic const TArray<FEchoHistoricChoiceEffect>& GetChoiceEffects();

\t// One choice effect, or nullptr when the (beat, tag) pair
\t// has none (an unknown tag, or a tone-only beat like
\t// H5B.4, which has no CHOICE_EFFECTS entries at all).
\tstatic const FEchoHistoricChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

\t// The choice tags for a beat, in table order ("intervene",
\t// "distract" for a .5 beat). Empty for a beat with no
\t// choices.
\tstatic TArray<FName> GetChoiceTags(FName BeatId);

\t// All 45 historic beat effects, in beat-id order.
\tstatic const TArray<FEchoHistoricBeatEffect>& GetBeatEffects();

\t// One beat effect, or nullptr when the beat applies none.
\tstatic const FEchoHistoricBeatEffect* FindBeatEffect(FName BeatId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoHistoricChapterSpec> BuildChapters();
\tstatic TArray<FEchoHistoricChoiceEffect> BuildChoiceEffects();
\tstatic TArray<FEchoHistoricBeatEffect> BuildBeatEffects();
};
"""

    lines = []
    lines.append("// Historic data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_historic_data.py")
    lines.append("// Mirrors the Python directors: %d chapters, %d beats, %d choice effects, %d beat effects"
                 % (len(chapters), total_beats, len(choice_effects), len(beat_effects)))
    lines.append("// (historic_beats.py BEATS / CHAPTERS / FIGURES /")
    lines.append("// BEAT_EFFECTS / HISTORIC_QUESTS + dialogue.py")
    lines.append("// CHOICE_EFFECTS after deepen/deepen3/deepen4.register()).")
    lines.append("")
    lines.append('#include "EchoHistoricData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoHistoricChapterSpec>& FEchoHistoricData::GetChapters()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoHistoricChapterSpec> Chapters = BuildChapters();")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoHistoricData::GetChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in chapters:
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHistoricChapterSpec* FEchoHistoricData::FindChapter(FName ChapterId)")
    lines.append("{")
    lines.append("\treturn GetChapters().Find(ChapterId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHistoricChapterSpec* FEchoHistoricData::FindChapterForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoHistoricChapterSpec>& Pair : GetChapters())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.FindBeat(BeatId))")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Pair.Value;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoHistoricData::GetReturnChapter()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("13b"));')
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoHistoricData::GetReturnMap()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("L_Josh_FAR"));')
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoHistoricChoiceEffect>& FEchoHistoricData::GetChoiceEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoHistoricChoiceEffect> Effects = BuildChoiceEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHistoricChoiceEffect* FEchoHistoricData::FindChoiceEffect(FName BeatId, FName Tag)")
    lines.append("{")
    lines.append("\tfor (const FEchoHistoricChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId && Effect.Tag == Tag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoHistoricData::GetChoiceTags(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FName> Tags;")
    lines.append("\tfor (const FEchoHistoricChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tTags.Add(Effect.Tag);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Tags;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoHistoricBeatEffect>& FEchoHistoricData::GetBeatEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoHistoricBeatEffect> Effects = BuildBeatEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHistoricBeatEffect* FEchoHistoricData::FindBeatEffect(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoHistoricBeatEffect& Effect : GetBeatEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoHistoricChapterSpec> FEchoHistoricData::BuildChapters()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoHistoricChapterSpec> Chapters;")
    for chapter in chapters:
        spec = chapters[chapter]
        lines.append("\t{")
        lines.append("\t\tFEchoHistoricChapterSpec Chapter;")
        lines.append('\t\tChapter.ChapterId = FName(TEXT("%s"));' % chapter)
        lines.append('\t\tChapter.QuestId = FName(TEXT("%s"));' % spec["quest"])
        lines.append('\t\tChapter.Figure = FString(TEXT("%s"));' % cpp_escape(spec["figure"]))
        lines.append('\t\tChapter.Year = FString(TEXT("%s"));' % cpp_escape(spec["year"]))
        lines.append('\t\tChapter.Place = FString(TEXT("%s"));' % cpp_escape(spec["place"]))
        lines.append('\t\tChapter.Threat = FString(TEXT("%s"));' % cpp_escape(spec["threat"]))
        lines.append('\t\tChapter.Map = FName(TEXT("%s"));' % spec["map"])
        for beat in spec["beats"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoHistoricBeatSpec Beat;")
            lines.append('\t\t\tBeat.BeatId = FName(TEXT("%s"));' % cpp_escape(beat["id"]))
            lines.append('\t\t\tBeat.ChapterId = FName(TEXT("%s"));' % chapter)
            lines.append('\t\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(beat["name"]))
            lines.append('\t\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
            lines.append('\t\t\tBeat.Trigger = FName(TEXT("%s"));' % cpp_escape(beat["trigger"]))
            lines.append('\t\t\tBeat.Mechanic = FString(TEXT("%s"));' % cpp_escape(beat["mechanic"]))
            lines.append('\t\t\tBeat.OnStart = FString(TEXT("%s"));' % cpp_escape(beat["on_start"]))
            lines.append('\t\t\tBeat.OnDone = FString(TEXT("%s"));' % cpp_escape(beat["on_done"]))
            lines.append("\t\t\tChapter.Beats.Add(Beat);")
            lines.append("\t\t}")
        lines.append("\t\tChapters.Add(Chapter.ChapterId, Chapter);")
        lines.append("\t}")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoHistoricChoiceEffect> FEchoHistoricData::BuildChoiceEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoHistoricChoiceEffect> Effects;")
    for fx in choice_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoHistoricChoiceEffect Choice;")
        lines.append('\t\tChoice.BeatId = FName(TEXT("%s"));' % fx["beat"])
        lines.append('\t\tChoice.Tag = FName(TEXT("%s"));' % fx["tag"])
        if fx["flag"]:
            lines.append('\t\tChoice.Flag = FName(TEXT("%s"));' % fx["flag"])
        else:
            lines.append("\t\tChoice.Flag = NAME_None;")
        lines.append('\t\tChoice.Followup = FString(TEXT("%s"));' % cpp_escape(fx["followup"]))
        lines.append("\t\tEffects.Add(Choice);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoHistoricBeatEffect> FEchoHistoricData::BuildBeatEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoHistoricBeatEffect> Effects;")
    for fx in beat_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoHistoricBeatEffect Effect;")
        lines.append('\t\tEffect.BeatId = FName(TEXT("%s"));' % fx["beat"])
        if fx["ripple_anchor"]:
            lines.append('\t\tEffect.MicroRippleAnchor = FName(TEXT("%s"));' % fx["ripple_anchor"])
            lines.append('\t\tEffect.MicroRippleAct = FName(TEXT("%s"));' % fx["ripple_act"])
        else:
            lines.append("\t\tEffect.MicroRippleAnchor = NAME_None;")
            lines.append("\t\tEffect.MicroRippleAct = NAME_None;")
        if fx["flag"]:
            lines.append('\t\tEffect.Flag = FName(TEXT("%s"));' % fx["flag"])
        else:
            lines.append("\t\tEffect.Flag = NAME_None;")
        lines.append("\t\tEffects.Add(Effect);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoHistoricData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoHistoricData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_historic_data: wrote %s and %s (%d chapters, %d beats, %d choice effects, %d beat effects)"
          % (header_path, source_path, len(chapters), total_beats,
             len(choice_effects), len(beat_effects)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
