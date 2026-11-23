"""Generate the C++ anchor-chapter data table from the Python directors.

    python3 Kit/tools/gen_anchor_chapter_data.py

The Python directors are the source of truth for the anchor
chapters (anchors_beats.py CHAPTERS / BEATS / TRIGGERS /
DIALOGUE / CHECKLIST / BEAT_EFFECTS / RETURN_TO / RETURN_MAP
for A2 / A3 / A4; dialogue.py CHOICE_EFFECTS for the anchor
choice beats — after deepen.py / deepen3.py / deepen4.py
register(), which merge the deepening choice effects;
time_travel.py MICRO_RIPPLES / FIXED_POINTS for the beat
effects; game_state.py handoff_to_anchor /
handoff_anchor_to_present for the open / complete flags).
This script mirrors them into
Source/ECHO/Public/EchoAnchorChapterData.h and
Source/ECHO/Private/EchoAnchorChapterData.cpp, so the C++
anchor-chapter director (code sprint 28) walks the same 3
chapters and 64 beats the offline validators check — no hand
transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any anchor director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every chapter / beat / choice / beat effect
field-for-field against the Python tables.

Chapter display names: A2 "The Robbery Day", A3 "The Crowded
Night", A4 "Capone's Chicago" — from the anchors_beats.py
section headers ("A2: The Robbery Day (2010)", "A3: The
Crowded Night", "A4: Capone's Chicago"). They are descriptive
labels from the data file, not Hunter-approved titles, and are
flagged as such in Docs/cpp-anchor-chapter-director.md. The
anchor table (FEchoAnchorData) carries different display names
("2010, the bodega robbery day", "The night of Isabella's
robbery", "Early-1900s Chicago") for the HUD anchor list; this
table carries the chapter names the progress panel shows.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import anchors_beats as AB
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import time_travel as TT
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Chapter id -> display name. See the module docstring for where
# each name comes from; all three are descriptive labels from
# the anchors_beats.py section headers, not Hunter-approved
# titles, and are flagged in
# Docs/cpp-anchor-chapter-director.md.
CHAPTER_NAMES = {"A2": "The Robbery Day",
                 "A3": "The Crowded Night",
                 "A4": "Capone's Chicago"}

# Chapter id -> (open flag, completion flag). The flags are the
# game_state.py handoff methods' writes
# (handoff_to_anchor / handoff_anchor_to_present) — built with
# "anchor_%s_open" / "anchor_%s_complete" % aid.lower(), so the
# generator asserts the format strings appear in game_state.py
# rather than the literal flag names.
CHAPTER_FLAGS = {
    "A2": ("anchor_a2_open", "anchor_a2_complete"),
    "A3": ("anchor_a3_open", "anchor_a3_complete"),
    "A4": ("anchor_a4_open", "anchor_a4_complete"),
}

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove an anchor chapter, beat, choice, beat
# effect, or checklist item — the generator fails loudly instead
# of silently writing a short table.
EXPECTED_CHAPTERS = 3
EXPECTED_BEATS = 64
EXPECTED_CHOICE_EFFECTS = 34
EXPECTED_BEAT_EFFECTS = 6
EXPECTED_CHECKLIST_BEATS = 2
EXPECTED_CHECKLIST_ITEMS = 5

# Dialogue beats with NO choice effect (tone-only picks,
# recorded but with no flag). A3B.4 (watch / leave), A4B.6
# (truth / comfort), A4B.7b (truth / reassure) each offer two
# options and set nothing. The generator asserts this exact set.
TONE_ONLY_BEATS = {"A3B.4", "A4B.6", "A4B.7b"}


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the anchor
    tables are em dashes (U+2014) and curly quotes / apostrophes,
    which become \\u escapes — valid in a TEXT() literal on every
    platform UE 5.8 targets (wide on Windows, UTF-8 elsewhere)."""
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


def cpp_num(value):
    """A Python number as a C++ literal (repr keeps 120.0 a float
    and -2000 an int — both convert cleanly into FVector)."""
    return repr(float(value))


def is_anchor_beat(beat_id):
    return re.match(r"^A[234]B\.", beat_id) is not None


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen3 / deepen4 merge the deepening
    # anchor choice effects into dialogue.CHOICE_EFFECTS.
    # Call the register()s FIRST, then read the tables.
    _D1.register()
    _D3.register()
    _D4.register()

    _gs_source = open(os.path.join(KIT, "echo_kit", "game_state.py"),
                      encoding="utf-8").read()
    for _fmt in ('"anchor_%s_open"', '"anchor_%s_complete"'):
        assert _fmt in _gs_source, \
            "handoff flag format %s is not in game_state.py" % _fmt

    assert AB.RETURN_TO == {"A2": "13b", "A3": "13b", "A4": "13b"}, \
        "anchors_beats.RETURN_TO drifted: %r" % AB.RETURN_TO
    assert AB.RETURN_MAP == "L_Josh_FAR", \
        "anchors_beats.RETURN_MAP drifted: %r" % AB.RETURN_MAP

    chapters = {}  # chapter id -> spec dict
    for chapter in ("A2", "A3", "A4"):
        _map, _entry, _who = AB.CHAPTERS[chapter]
        assert _who == "Josh (observer)", \
            "anchor chapter %s play-as drifted: %r" % (chapter, _who)
        _beats_src = AB.beats_for(chapter)
        beats = []
        shift_beats = []
        for b in _beats_src:
            _bid = b["id"]
            assert b["trigger"] in AB.TRIGGERS, \
                "anchor chapter %s beat %s names unknown trigger %s" % (chapter, _bid, b["trigger"])
            _cp = b.get("checkpoint", (0.0, 0.0, 0.0, 0))
            assert len(_cp) == 4, \
                "anchor beat %s checkpoint is not (x, y, z, yaw)" % _bid
            _reads = list(b.get("reads_flags", ()))
            _checklist = AB.CHECKLIST.get(_bid, [])
            for _tid, _label in _checklist:
                assert _tid in AB.TRIGGERS, \
                    "anchor beat %s checklist trigger %s does not exist" % (_bid, _tid)
            _mech = b["mechanic"]
            if _mech.startswith("shift"):
                shift_beats.append(_bid)
            beats.append({"id": _bid,
                          "name": b["name"],
                          "objective": b["objective"],
                          "trigger": b["trigger"],
                          "mechanic": _mech,
                          "on_start": b.get("on_start", ""),
                          "on_done": b.get("on_done", ""),
                          "checkpoint": _cp,
                          "reads_flags": _reads,
                          "checklist": _checklist})
        assert len(shift_beats) == 1, \
            "anchor chapter %s must have exactly one shift beat, found %s" % (chapter, shift_beats)
        assert shift_beats[0] == "%sB.8" % chapter, \
            "anchor chapter %s shift beat must be %sB.8 (got %s)" % (chapter, chapter, shift_beats[0])
        assert beats[0]["id"] == "%sB.1" % chapter, \
            "anchor chapter %s first beat is %s, not %sB.1" % (chapter, beats[0]["id"], chapter)
        assert beats[-1]["id"] == "%sB.8" % chapter, \
            "anchor chapter %s last beat is %s, not %sB.8 (the return shift)" % (chapter, beats[-1]["id"], chapter)
        _open, _complete = CHAPTER_FLAGS[chapter]
        chapters[chapter] = {
            "name": CHAPTER_NAMES[chapter],
            "map": _map,
            "entry": _entry,
            "who": _who,
            "return_chapter": AB.RETURN_TO[chapter],
            "return_map": AB.RETURN_MAP,
            "open_flag": _open,
            "complete_flag": _complete,
            "beats": beats,
        }

    total_beats = sum(len(spec["beats"]) for spec in chapters.values())
    all_beat_ids = [b["id"] for spec in chapters.values() for b in spec["beats"]]
    assert len(set(all_beat_ids)) == len(all_beat_ids), "anchor beats have duplicate ids"

    # Choice effects: the anchor entries of the MERGED
    # dialogue.CHOICE_EFFECTS (dialogue.py + deepen/deepen3/
    # deepen4.register()). Every choice beat must be a
    # dialogue-mechanic anchor beat, and every entry's beat must
    # exist in the anchor tables. A2B.5 stay_silent is the one
    # entry with NO flag (a tone-only pick inside a choice beat
    # — record_choice sets nothing for it); every other entry
    # sets exactly one flag.
    choice_effects = []
    for (bid, tag), fx in sorted(DLG.CHOICE_EFFECTS.items()):
        if not is_anchor_beat(bid):
            continue
        assert bid in all_beat_ids, \
            "anchor choice effect names unknown beat %s" % bid
        choice_effects.append({"beat": bid, "tag": tag,
                               "flag": fx.get("flag", ""),
                               "followup": fx.get("followup", "")})
    _dialogue_beats = sorted(b["id"] for spec in chapters.values()
                             for b in spec["beats"] if b["mechanic"].startswith("dialogue"))
    _choice_beats = sorted({e["beat"] for e in choice_effects})
    assert sorted(set(_dialogue_beats) - set(_choice_beats)) == sorted(TONE_ONLY_BEATS), \
        "dialogue beats without choice entries changed: %s" % sorted(set(_dialogue_beats) - set(_choice_beats))
    for _bid in _choice_beats:
        assert len([e for e in choice_effects if e["beat"] == _bid]) == 2, \
            "anchor choice beat %s must have exactly 2 tags" % _bid
    for _bid in _dialogue_beats:
        assert len(AB.DIALOGUE.get(_bid, [])) == 2, \
            "anchor dialogue beat %s must offer exactly 2 options (got %d)" % (_bid, len(AB.DIALOGUE.get(_bid, [])))
    # Every reads_flags flag must be a flag some choice sets.
    _all_flags = {fx.get("flag", "") for fx in DLG.CHOICE_EFFECTS.values()} - {""}
    for _spec in chapters.values():
        for _b in _spec["beats"]:
            for _flag in _b["reads_flags"]:
                assert _flag in _all_flags, \
                    "anchor beat %s reads flag %s, which no choice sets" % (_b["id"], _flag)

    # Beat effects: anchors_beats.BEAT_EFFECTS — a micro-ripple,
    # a plain flag, or the one fixed point (A3B.7 ->
    # isabella_death). Every ripple key must exist in the merged
    # MICRO_RIPPLES, every fixed point must be in FIXED_POINTS,
    # and A3B.7 is the ONLY fixed-point beat.
    beat_effects = []
    for bid, fx in sorted(AB.BEAT_EFFECTS.items()):
        assert bid in all_beat_ids, \
            "beat effect names unknown beat %s" % bid
        _ripple = fx.get("micro_ripple")
        _flag = fx.get("flag", "")
        _point = fx.get("fixed_point", "")
        if _ripple is not None:
            assert _ripple in TT.MICRO_RIPPLES, \
                "beat effect %s names unknown ripple %r" % (bid, _ripple)
        if _point:
            assert _point in TT.FIXED_POINTS, \
                "beat effect %s names unknown fixed point %r" % (bid, _point)
        beat_effects.append({"beat": bid,
                             "ripple_anchor": _ripple[0] if _ripple else "",
                             "ripple_act": _ripple[1] if _ripple else "",
                             "flag": _flag,
                             "fixed_point": _point})
    _fixed = [e for e in beat_effects if e["fixed_point"]]
    assert len(_fixed) == 1 and _fixed[0]["beat"] == "A3B.7" \
        and _fixed[0]["fixed_point"] == "isabella_death", \
        "the only fixed-point beat effect must be A3B.7 -> isabella_death (got %r)" % _fixed

    checklist_beats = sum(1 for spec in chapters.values() for b in spec["beats"] if b["checklist"])
    checklist_items = sum(len(b["checklist"]) for spec in chapters.values() for b in spec["beats"])

    assert len(chapters) == EXPECTED_CHAPTERS, \
        "expected %d anchor chapters, found %d — bump EXPECTED_CHAPTERS if the Python directors added one" % (EXPECTED_CHAPTERS, len(chapters))
    assert total_beats == EXPECTED_BEATS, \
        "expected %d anchor beats, found %d" % (EXPECTED_BEATS, total_beats)
    assert len(choice_effects) == EXPECTED_CHOICE_EFFECTS, \
        "expected %d anchor choice effects, found %d" % (EXPECTED_CHOICE_EFFECTS, len(choice_effects))
    assert len(beat_effects) == EXPECTED_BEAT_EFFECTS, \
        "expected %d anchor beat effects, found %d" % (EXPECTED_BEAT_EFFECTS, len(beat_effects))
    assert checklist_beats == EXPECTED_CHECKLIST_BEATS, \
        "expected %d checklist beats, found %d" % (EXPECTED_CHECKLIST_BEATS, checklist_beats)
    assert checklist_items == EXPECTED_CHECKLIST_ITEMS, \
        "expected %d checklist items, found %d" % (EXPECTED_CHECKLIST_ITEMS, checklist_items)

    header = """// Anchor-chapter data for ECHO (Unreal 5.8).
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
\t// Beat id, e.g. "A2B.5" — the warn-the-shopkeeper choice.
\t// The suffixed beats (A2B.7a..A2B.7m, A3B.6a..A3B.6m,
\t// A4B.7a..A4B.7m) sort after the beat they deepen, in
\t// BEATS order. The last beat of every chapter is the
\t// return shift (A2B.8 / A3B.8 / A4B.8).
\tFName BeatId;

\t// Chapter id, e.g. "A2".
\tFName ChapterId;

\t// Beat name, e.g. "Warn the Shopkeeper".
\tFString Name;

\t// The objective text, as printed on screen ("Your dad is
\t// right there. Warn him, or say nothing."). The HUD
\t// anchor-chapter-progress panel shows this for the
\t// current beat.
\tFString Objective;

\t// Trigger name, e.g. "TRG_A2_Warn" — level code uses it
\t// to find the trigger volume that completes the beat.
\tFName Trigger;

\t// The beat kind the Python directors run for this beat
\t// ("objective", "sight", "checklist", "puzzle",
\t// "dialogue", "stealth", "hold", "collectible",
\t// "shift"). Level code reads it to decide what completes
\t// the beat; the director itself only checks the beat id.
\t// The "shift" beat is the RETURN home ({"return": True}
\t// on its trigger) — no ripple, no state move.
\tFString Mechanic;

\t// The line printed when the beat opens (on_start), and the
\t// line printed when it completes (on_done). The HUD shows
\t// these with the objective; the director never prints
\t// them itself.
\tFString OnStart;
\tFString OnDone;

\t// Where a failed beat restarts the player (the beat's
\t// "checkpoint" tuple: x, y, z, yaw). The fail-state
\t// listener replays the checkpoint beat; level code
\t// teleports the player here. A fail is a retry, never a
\t// death (the two stealth beats, A3B.2 / A4B.2, reset to
\t// their checkpoint on 100% suspicion).
\tFVector CheckpointLocation;
\tfloat CheckpointYaw = 0.0f;

\t// Flags this beat reads — set by an earlier beat's
\t// dialogue choice (anchors_beats.py "reads_flags", e.g.
\t// A2B.7e reads a2b_told_neighbour / a2b_lied_neighbour,
\t// A2B.8 reads spare_key_2010 / left_spare_key). The
\t// Sight close / objective text changes with them; the
\t// chapter outcome never does.
\tTArray<FName> ReadsFlags;

\t// Checklist items for a checklist beat
\t// (anchors_beats.py CHECKLIST): the trigger ids, in
\t// order, and their labels ("The door, later tonight").
\t// Empty for every other beat. Level code advances the
\t// checklist as the triggers fire; the director completes
\t// the beat when level code calls AdvanceBeat.
\tTArray<FName> ChecklistTriggers;
\tTArray<FString> ChecklistLabels;
};

// One anchor chapter (anchors_beats.py CHAPTERS + RETURN_TO /
// RETURN_MAP + its beat chain).
struct FEchoAnchorChapterSpec
{
\t// Chapter id, e.g. "A2" — the save's anchor_<id>_open /
\t// anchor_<id>_complete flag suffix, lower-cased.
\tFName ChapterId;

\t// Display name, e.g. "The Robbery Day" — from the
\t// anchors_beats.py section headers (A2's is "The Robbery
\t// Day (2010)"). A descriptive label from the data file,
\t// not a Hunter-approved title; flagged as such in
\t// Docs/cpp-anchor-chapter-director.md. The anchor table
\t// (FEchoAnchorData) carries different display names for
\t// the HUD anchor list.
\tFString Name;

\t// The chapter's map, e.g. "L_Anchor_Bodega2010".
\tFName Map;

\t// The timeline state the anchor is SET in
\t// (anchors_beats.py CHAPTERS), e.g. S1 for A2 / A4, S0
\t// for A3. The era, not a gate: the chapter never moves
\t// the timeline state, and EnterChapter never refuses a
\t// chapter for its entry state (see the header note).
\tETimelineState EntryState = ETimelineState::Invalid;

\t// Who the player plays as — "Josh (observer)" for all
\t// three chapters. Anchors are observation, not edits.
\tFString PlayAs;

\t// Where the chapter hands back (anchors_beats.py
\t// RETURN_TO / RETURN_MAP): chapter "13b" on
\t// "L_Josh_FAR", for all three chapters.
\tFName ReturnChapter;
\tFName ReturnMap;

\t// The open flag (game_state.py handoff_to_anchor), e.g.
\t// "anchor_a2_open" — written by the anchor director's
\t// MarkAnchorOpen, never by this director.
\tFName OpenFlag;

\t// The completion flag (game_state.py
\t// handoff_anchor_to_present), e.g. "anchor_a2_complete"
\t// — written by the anchor director's MarkAnchorComplete,
\t// called best-effort by this director's FinishChapter.
\t// There is NO quest link: no quest chain holds an anchor
\t// beat (verified: zero overlap between the quest / historic
\t// stage beats and the 64 anchor beats), so the quest
\t// director never touches an anchor chapter.
\tFName CompleteFlag;

\t// The beat chain, in order (anchors_beats.py BEATS). The
\t// last beat is the return shift (A2B.8 / A3B.8 / A4B.8):
\t// when it is marked complete, the chapter is done.
\tTArray<FEchoAnchorChapterBeatSpec> Beats;

\t// The chapter's first beat ("A2B.1"), or NAME_None when
\t// the chapter has no beats (never for the 3). The anchor
\t// director's GetArrivalBeat answers the same beat — the
\t// arrival report is the anchor director's job, not this
\t// director's, so this is a read helper only.
\tFName GetArrivalBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
\t}

\t// The chapter's last beat (the return shift), or NAME_None.
\tFName GetCompletionBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
\t}

\t// One beat of this chapter, or nullptr when the id is not
\t// in this chapter's chain.
\tconst FEchoAnchorChapterBeatSpec* FindBeat(FName BeatId) const
\t{
\t\tfor (const FEchoAnchorChapterBeatSpec& Beat : Beats)
\t\t{
\t\t\tif (Beat.BeatId == BeatId)
\t\t\t{
\t\t\t\treturn &Beat;
\t\t\t}
\t\t}
\t\treturn nullptr;
\t}

\t// The open flag anchors_runtime._activate_chapter sets on
\t// entry: "anchor_a2_open" for chapter A2, lower-cased. A
\t// READ helper only — the anchor director writes this flag
\t// (MarkAnchorOpen); this director never writes it.
\tFName GetAnchorOpenFlag() const
\t{
\t\treturn FName(*FString::Printf(TEXT("anchor_%s_open"),
\t\t\t*ChapterId.ToString().ToLower()));
\t}

\t// The completion flag anchors_runtime._advance_chapter
\t// records: "anchor_a2_complete" for chapter A2,
\t// lower-cased. A READ helper only — the anchor director
\t// writes this flag (MarkAnchorComplete, called
\t// best-effort by this director's FinishChapter); this
\t// director never writes it directly, and never touches
\t// QuestsDone.
\tFName GetAnchorCompleteFlag() const
\t{
\t\treturn FName(*FString::Printf(TEXT("anchor_%s_complete"),
\t\t\t*ChapterId.ToString().ToLower()));
\t}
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
\t// Choice beat id, e.g. "A2B.5".
\tFName BeatId;

\t// Choice tag, e.g. "warn" / "stay_silent".
\tFName Tag;

\t// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
\t// e.g. "warned_shopkeeper" for warn — or NAME_None when
\t// the pick sets no flag (A2B.5 "stay_silent" — the only
\t// no-flag entry among the 34). Two flags ARE ripple
\t// flags too (warned_shopkeeper is the (A2,
\t// warn_shopkeeper) ripple flag; spare_key_2010 is the
\t// (A2, take_spare_key) ripple flag) — but the choice sets
\t// them directly, the way dialogue.py record_choice does,
\t// NOT through ApplyMicroRipple: no BEAT_EFFECTS entry
\t// covers A2B.5 or A2B.7c, so no OnMicroRippleApplied
\t// fires for a choice pick.
\tFName Flag;

\t// The follow-up line printed after the pick.
\tFString Followup;
};

// One anchor-chapter beat effect (anchors_beats.py
// BEAT_EFFECTS entry): the micro-ripple, plain flag, or fixed
// point a beat applies on completion. A3B.7 is the ONLY beat
// that touches a fixed point (isabella_death) — by design,
// the chapter's point: trying to warn Isabella snaps Josh
// back with +25 headache, and the beat still completes.
struct FEchoAnchorChapterBeatEffect
{
\t// Beat id, e.g. "A2B.6".
\tFName BeatId;

\t// The micro-ripple's anchor and act, e.g. ("A2",
\t// "leave_note") — or NAME_None when the beat applies no
\t// ripple (A3B.7, A4B.4).
\tFName MicroRippleAnchor;
\tFName MicroRippleAct;

\t// A plain shared-state flag to set, e.g. "keycard_2010"
\t// (A2B.7, which applies its ripple AND its flag) or
\t// "echo_chicago_photo" (A4B.4) — or NAME_None when the
\t// beat sets no flag (A2B.6, A3B.7, A4B.7, A4B.7c).
\tFName Flag;

\t// The fixed point the beat touches, e.g.
\t// "isabella_death" (A3B.7) — or NAME_None for every other
\t// beat. Touching it adds +25 headache and broadcasts the
\t// snap-back message; the beat still completes and the
\t// chapter continues — the Python's touch_fixed_point adds
\t// the spike and returns a message, it never teleports the
\t// player out of the chapter.
\tFName FixedPoint;
};

// Static access to the generated anchor-chapter table.
struct FEchoAnchorChapterData
{
\t// All 3 chapters, keyed by chapter id.
\tstatic const TMap<FName, FEchoAnchorChapterSpec>& GetChapters();

\t// Chapter ids in anchors_beats.py CHAPTERS order
\t// (A2..A4). The director's resume walk and the HUD
\t// progress list use this order, never alphabetical.
\tstatic const TArray<FName>& GetChapterOrder();

\t// One chapter spec, or nullptr when the id is unknown.
\tstatic const FEchoAnchorChapterSpec* FindChapter(FName ChapterId);

\t// The chapter a beat belongs to, or nullptr when no
\t// chapter's chain holds that beat id.
\tstatic const FEchoAnchorChapterSpec* FindChapterForBeat(FName BeatId);

\t// The chapter every anchor visit returns to ("13b" —
\t// anchors_beats.py RETURN_TO, the same for all three).
\tstatic FName GetReturnChapter();

\t// The map every anchor visit returns to ("L_Josh_FAR" —
\t// anchors_beats.py RETURN_MAP).
\tstatic FName GetReturnMap();

\t// All 34 anchor choice effects, in (beat, tag) order.
\tstatic const TArray<FEchoAnchorChapterChoiceEffect>& GetChoiceEffects();

\t// One choice effect, or nullptr when the (beat, tag) pair
\t// has none (an unknown tag, or a tone-only beat like
\t// A3B.4, which has no CHOICE_EFFECTS entries at all).
\tstatic const FEchoAnchorChapterChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

\t// The choice tags for a beat, in table order ("warn",
\t// "stay_silent" for A2B.5). Empty for a beat with no
\t// choices.
\tstatic TArray<FName> GetChoiceTags(FName BeatId);

\t// All 6 anchor beat effects, in beat-id order.
\tstatic const TArray<FEchoAnchorChapterBeatEffect>& GetBeatEffects();

\t// One beat effect, or nullptr when the beat applies none.
\tstatic const FEchoAnchorChapterBeatEffect* FindBeatEffect(FName BeatId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoAnchorChapterSpec> BuildChapters();
\tstatic TArray<FEchoAnchorChapterChoiceEffect> BuildChoiceEffects();
\tstatic TArray<FEchoAnchorChapterBeatEffect> BuildBeatEffects();
};
"""

    lines = []
    lines.append("// Anchor-chapter data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_anchor_chapter_data.py")
    lines.append("// Mirrors the Python directors: %d chapters, %d beats, %d choice effects, %d beat effects"
                 % (len(chapters), total_beats, len(choice_effects), len(beat_effects)))
    lines.append("// (anchors_beats.py CHAPTERS / BEATS / TRIGGERS /")
    lines.append("// DIALOGUE / CHECKLIST / BEAT_EFFECTS / RETURN_TO /")
    lines.append("// RETURN_MAP, dialogue.py CHOICE_EFFECTS after")
    lines.append("// deepen/deepen3/deepen4.register(), time_travel.py")
    lines.append("// MICRO_RIPPLES / FIXED_POINTS, game_state.py")
    lines.append("// handoff_to_anchor / handoff_anchor_to_present).")
    lines.append("")
    lines.append('#include "EchoAnchorChapterData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoAnchorChapterSpec>& FEchoAnchorChapterData::GetChapters()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoAnchorChapterSpec> Chapters = BuildChapters();")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoAnchorChapterData::GetChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in ("A2", "A3", "A4"):
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAnchorChapterSpec* FEchoAnchorChapterData::FindChapter(FName ChapterId)")
    lines.append("{")
    lines.append("\treturn GetChapters().Find(ChapterId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAnchorChapterSpec* FEchoAnchorChapterData::FindChapterForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoAnchorChapterSpec>& Pair : GetChapters())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.FindBeat(BeatId))")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Pair.Value;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoAnchorChapterData::GetReturnChapter()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("13b"));')
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoAnchorChapterData::GetReturnMap()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("L_Josh_FAR"));')
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoAnchorChapterChoiceEffect>& FEchoAnchorChapterData::GetChoiceEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoAnchorChapterChoiceEffect> Effects = BuildChoiceEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAnchorChapterChoiceEffect* FEchoAnchorChapterData::FindChoiceEffect(FName BeatId, FName Tag)")
    lines.append("{")
    lines.append("\tfor (const FEchoAnchorChapterChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId && Effect.Tag == Tag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoAnchorChapterData::GetChoiceTags(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FName> Tags;")
    lines.append("\tfor (const FEchoAnchorChapterChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tTags.Add(Effect.Tag);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Tags;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoAnchorChapterBeatEffect>& FEchoAnchorChapterData::GetBeatEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoAnchorChapterBeatEffect> Effects = BuildBeatEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAnchorChapterBeatEffect* FEchoAnchorChapterData::FindBeatEffect(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoAnchorChapterBeatEffect& Effect : GetBeatEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    def state_enum(state):
        return "ETimelineState::%s" % state

    lines.append("TMap<FName, FEchoAnchorChapterSpec> FEchoAnchorChapterData::BuildChapters()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoAnchorChapterSpec> Chapters;")
    for chapter in ("A2", "A3", "A4"):
        spec = chapters[chapter]
        lines.append("\t{")
        lines.append("\t\tFEchoAnchorChapterSpec Chapter;")
        lines.append('\t\tChapter.ChapterId = FName(TEXT("%s"));' % chapter)
        lines.append('\t\tChapter.Name = FString(TEXT("%s"));' % cpp_escape(spec["name"]))
        lines.append('\t\tChapter.Map = FName(TEXT("%s"));' % spec["map"])
        lines.append('\t\tChapter.EntryState = %s;' % state_enum(spec["entry"]))
        lines.append('\t\tChapter.PlayAs = FString(TEXT("%s"));' % cpp_escape(spec["who"]))
        lines.append('\t\tChapter.ReturnChapter = FName(TEXT("%s"));' % spec["return_chapter"])
        lines.append('\t\tChapter.ReturnMap = FName(TEXT("%s"));' % spec["return_map"])
        lines.append('\t\tChapter.OpenFlag = FName(TEXT("%s"));' % spec["open_flag"])
        lines.append('\t\tChapter.CompleteFlag = FName(TEXT("%s"));' % spec["complete_flag"])
        for beat in spec["beats"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoAnchorChapterBeatSpec Beat;")
            lines.append('\t\t\tBeat.BeatId = FName(TEXT("%s"));' % cpp_escape(beat["id"]))
            lines.append('\t\t\tBeat.ChapterId = FName(TEXT("%s"));' % chapter)
            lines.append('\t\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(beat["name"]))
            lines.append('\t\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
            lines.append('\t\t\tBeat.Trigger = FName(TEXT("%s"));' % cpp_escape(beat["trigger"]))
            lines.append('\t\t\tBeat.Mechanic = FString(TEXT("%s"));' % cpp_escape(beat["mechanic"]))
            lines.append('\t\t\tBeat.OnStart = FString(TEXT("%s"));' % cpp_escape(beat["on_start"]))
            lines.append('\t\t\tBeat.OnDone = FString(TEXT("%s"));' % cpp_escape(beat["on_done"]))
            _x, _y, _z, _yaw = beat["checkpoint"]
            lines.append('\t\t\tBeat.CheckpointLocation = FVector(%s, %s, %s);'
                         % (cpp_num(_x), cpp_num(_y), cpp_num(_z)))
            lines.append('\t\t\tBeat.CheckpointYaw = %sf;' % cpp_num(_yaw))
            for _flag in beat["reads_flags"]:
                lines.append('\t\t\tBeat.ReadsFlags.Add(FName(TEXT("%s")));' % _flag)
            for _tid, _label in beat["checklist"]:
                lines.append('\t\t\tBeat.ChecklistTriggers.Add(FName(TEXT("%s")));' % _tid)
                lines.append('\t\t\tBeat.ChecklistLabels.Add(FString(TEXT("%s")));' % cpp_escape(_label))
            lines.append("\t\t\tChapter.Beats.Add(Beat);")
            lines.append("\t\t}")
        lines.append("\t\tChapters.Add(Chapter.ChapterId, Chapter);")
        lines.append("\t}")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoAnchorChapterChoiceEffect> FEchoAnchorChapterData::BuildChoiceEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoAnchorChapterChoiceEffect> Effects;")
    for fx in choice_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoAnchorChapterChoiceEffect Choice;")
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
    lines.append("TArray<FEchoAnchorChapterBeatEffect> FEchoAnchorChapterData::BuildBeatEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoAnchorChapterBeatEffect> Effects;")
    for fx in beat_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoAnchorChapterBeatEffect Effect;")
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
        if fx["fixed_point"]:
            lines.append('\t\tEffect.FixedPoint = FName(TEXT("%s"));' % fx["fixed_point"])
        else:
            lines.append("\t\tEffect.FixedPoint = NAME_None;")
        lines.append("\t\tEffects.Add(Effect);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoAnchorChapterData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoAnchorChapterData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_anchor_chapter_data: wrote %s and %s (%d chapters, %d beats, %d choice effects, %d beat effects)"
          % (header_path, source_path, len(chapters), total_beats,
             len(choice_effects), len(beat_effects)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
