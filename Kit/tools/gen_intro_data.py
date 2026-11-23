"""Generate the C++ intro data table from the Python directors.

    python3 Kit/tools/gen_intro_data.py

The Python directors are the source of truth for the intro
(intro_beats.py BEATS / TRIGGERS / DIALOGUE / CHECKLISTS for
chapters P, 1-5; dialogue.py CHOICE_EFFECTS after
deepen/deepen3/deepen4.register() for the five real intro
choices; puzzles.py PUZZLES after register() for the five
deduction beats; dialogue.py TIMED_SECONDS for P02 / T03;
game_state.py CHAPTER_MAP / INTRO_TO_TRIAL1 / the
handoff_intro_to_trial1 method — the portal into Trial 1).
This script mirrors them into
Source/ECHO/Public/EchoIntroData.h and
Source/ECHO/Private/EchoIntroData.cpp, so the C++ intro
director (code sprint 32) walks the same chapters the offline
validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any intro director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every chapter / beat field-for-field against the
Python tables.

Chapter display names: the intro names ("The Unveiling", "The
Ride Home", "Rain", "The Algorithm", "Paper", "Project
Isabella") come from the Docs/intro-plan.md beat map. They are
descriptive labels from that file, not Hunter-approved titles,
and are flagged as such in Docs/cpp-intro-director.md.

What the table carries, per chapter (6 chapters, P, 1-5):
  - the beat chain (33 beats: P 7 + ch. 1 5 + ch. 2 6 + ch. 3 5
    + ch. 4 5 + ch. 5 5), in intro_beats.py BEATS order — the
    same order campaign_walk.py CAMPAIGN_BEATS walks them in.
  - the chapter's map (game_state.py CHAPTER_MAP) and its entry
    state (S0 for all six — the intro is set before the first
    timeline move), who the player plays as (Rivers, except
    ch. 1, which is Isabella), and the return (the next chapter
    in order, on its CHAPTER_MAP map — except ch. 5, whose
    return is ch. 6 on L_Trial1_Riverside2008 via
    handoff_intro_to_trial1).
  - per beat: the trigger name and kind, the beat's own map
    (ch. 2 spans two maps — R01 / R01a / R03 / R03a play at
    home, R02 / R02a at the funeral — so the beat map is
    carried, not just the chapter map), the on-start / on-done
    lines, the checkpoint, the flags it reads (reads_flags),
    the checklist key + labels (A04 cover_up, S01 build_lab),
    and the puzzle key (R03 board, R03a tipline, T02 formula,
    T02a drawer, S03 target — the datasets stay in puzzles.py;
    the key tells level code which puzzle to open).
  - the choice effects (10: the five real intro choices —
    P02a, I01a, R01a, R02a, S01a — two tags each, after
    deepen.register()). The six tone-only dialogue beats (P02,
    P04, P05, R02, T03, S02) have NO entries: their tags repeat
    (both P05 options are "tender"), so the dialogue director
    records them as "<beat>.<n>" ids (P05.1 / P05.2) and no flag
    is set — the pick is recorded only, and the fixed outcome
    never changes.
  - the beat notes (2: I03, the scripted loss — Isabella is
    shot after 8 s of hiding and it cannot be changed, not yet;
    S04, the portal into Trial 1). Notes are messages only, no
    state change — the director broadcasts them, level code and
    the widget show them.

What the table deliberately does NOT carry:
  - the timed dialogue seconds (P02 10 s, T03 15 s): the
    dialogue director owns the session timing (sprint 23,
    EchoDialogueData TimedSeconds) — the intro director never
    opens a session itself.
  - the puzzle datasets (link / order / pick items): puzzles.py
    owns them; the intro director carries only the puzzle key.
  - the companion marks (intro_beats companions) and the free
    lore / collectible triggers (TRG_L01_News, TRG_C01_Photo,
    ...): level content, owned by intro_levels.py / the intro
    runtime's free-trigger tick — the director walks beats.
  - any beat effect: the intro has no BEAT_EFFECTS table. The
    only state change on an intro beat is the ch. 5 handoff
    (the intro_complete flag), and the director writes that in
    FinishChapter, not per beat.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import intro_beats as IB
from echo_kit import puzzles as PZ
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Chapter id -> display name, from the Docs/intro-plan.md beat
# map. Descriptive labels, not Hunter-approved titles.
INTRO_CHAPTER_NAMES = {
    "P": "The Unveiling",
    "1": "The Ride Home",
    "2": "Rain",
    "3": "The Algorithm",
    "4": "Paper",
    "5": "Project Isabella",
}

# Chapter id -> who the player plays as (intro_beats.py module
# docstring: P Rivers, 1 Isabella, 2-5 Rivers).
CHAPTER_PLAY_AS = {
    "P": "Rivers",
    "1": "Isabella",
    "2": "Rivers",
    "3": "Rivers",
    "4": "Rivers",
    "5": "Rivers",
}

# The intro chapter order (intro_beats.py BEATS order).
CHAPTER_ORDER = ["P", "1", "2", "3", "4", "5"]

# The story-beat notes (intro_runtime.py _complete / the beat
# on_done lines, stated plainly): I03 is the scripted loss,
# S04 is the portal into Trial 1. Messages only — no state
# change, no fixed point touched, no teleport.
BEAT_NOTES = {
    "I03": "Scripted loss: Isabella is shot after 8 s of hiding. "
           "This cannot be changed \u2014 not yet.",
    "S04": "The portal opens. Trial 1 begins \u2014 "
           "January 22, 2008.",
}

# Pinned counts (measured Nov 22, 2026). Bump them when the
# Python directors add or remove an intro chapter, beat, choice,
# note, puzzle, checklist, or shift beat — the generator fails
# loudly instead of silently writing a short table.
EXPECTED_CHAPTERS = 6
EXPECTED_BEATS = 33
EXPECTED_CHOICE_EFFECTS = 10
EXPECTED_BEAT_NOTES = 2
EXPECTED_PUZZLE_BEATS = 5
EXPECTED_CHECKLIST_BEATS = 2
EXPECTED_SHIFT_BEATS = 1
EXPECTED_TONE_ONLY_DIALOGUE_BEATS = 6
EXPECTED_TIMED_BEATS = 2


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the intro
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


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen registers the 10 intro choice
    # effects and the R03a / T02a puzzle datasets. Call the
    # register()s FIRST, then read the tables.
    _D1.register()
    _D3.register()
    _D4.register()

    _intro_plan = open(os.path.join(REPO, "Docs", "intro-plan.md"),
                       encoding="utf-8").read()
    for _name in INTRO_CHAPTER_NAMES.values():
        assert _name in _intro_plan, \
            "intro chapter name %r is not in Docs/intro-plan.md" % _name

    # The chapters: exactly the six, in BEATS order, all S0,
    # each chapter's beats in BEATS order.
    assert len(IB.BEATS) == EXPECTED_BEATS, \
        "expected %d intro beats, found %d" \
        % (EXPECTED_BEATS, len(IB.BEATS))
    _beats_by_chapter = {}
    for _b in IB.BEATS:
        _beats_by_chapter.setdefault(_b["chapter"], []).append(_b)
    assert list(_beats_by_chapter) == CHAPTER_ORDER, \
        "intro chapters are %r, expected %r" \
        % (list(_beats_by_chapter), CHAPTER_ORDER)
    assert set(_beats_by_chapter) == set(INTRO_CHAPTER_NAMES), \
        "intro chapter names do not cover exactly the 6 chapters"
    assert set(_beats_by_chapter) == set(CHAPTER_PLAY_AS), \
        "intro play-as does not cover exactly the 6 chapters"
    _counts = {c: len(v) for c, v in _beats_by_chapter.items()}
    assert _counts == {"P": 7, "1": 5, "2": 6, "3": 5, "4": 5, "5": 5}, \
        "intro beat counts per chapter are %r" % _counts
    _all_ids = [b["id"] for b in IB.BEATS]
    assert len(set(_all_ids)) == len(_all_ids), \
        "intro beats have duplicate ids"

    # The chapter maps + entry states (game_state.py
    # CHAPTER_MAP): every intro chapter is S0, and the map is
    # one of the chapter's beat maps (ch. 2 spans two maps —
    # R01 / R01a / R03 / R03a at home, R02 / R02a at the
    # funeral — and CHAPTER_MAP files it under the funeral).
    for _ch in CHAPTER_ORDER:
        assert _ch in GS.CHAPTER_MAP, \
            "intro chapter %s is not in game_state.CHAPTER_MAP" % _ch
        _map, _entry = GS.CHAPTER_MAP[_ch]
        assert _entry == "S0", \
            "intro chapter %s entry state is %s, expected S0" % (_ch, _entry)
        _maps = {b["map"] for b in _beats_by_chapter[_ch]}
        assert _map in _maps, \
            "intro chapter %s CHAPTER_MAP map %s is not among its beat maps %s" \
            % (_ch, _map, sorted(_maps))

    # The triggers: every beat's trigger exists, names the beat,
    # and its kind is one the director knows. Exactly one shift
    # beat (S04, the portal), and its trigger carries no ripple
    # (the state stays S0 until B11's snap-back).
    _shift = {}
    _puzzle_beats = {}
    _checklist_beats = {}
    for _b in IB.BEATS:
        _t = IB.TRIGGERS.get(_b["trigger"])
        assert _t is not None, \
            "intro beat %s names unknown trigger %s" % (_b["id"], _b["trigger"])
        assert _t[3] == _b["id"], \
            "trigger %s names beat %s, used by %s" % (_b["trigger"], _t[3], _b["id"])
        assert _t[0] in ("objective", "hold", "dialogue", "stealth", "shift"), \
            "intro beat %s trigger kind %s is not one the director walks" \
            % (_b["id"], _t[0])
        _extra = _t[5] if len(_t) > 5 else {}
        if _t[0] == "shift":
            assert _b["chapter"] not in _shift, \
                "intro chapter %s has two shift beats" % _b["chapter"]
            _shift[_b["chapter"]] = _b["id"]
            assert not _extra.get("ripple"), \
                "shift beat %s carries a ripple — the portal moves no state" % _b["id"]
        if "puzzle" in _extra:
            _puzzle_beats[_b["id"]] = _extra["puzzle"]
        if "checklist" in _extra:
            _checklist_beats[_b["id"]] = _extra["checklist"]
    assert _shift == {"5": "S04"}, \
        "intro shift beats are %r, expected only S04 in ch. 5" % _shift
    assert len(_shift) == EXPECTED_SHIFT_BEATS, \
        "expected %d intro shift beat, found %d" \
        % (EXPECTED_SHIFT_BEATS, len(_shift))
    assert _puzzle_beats == {"R03": "board", "R03a": "tipline",
                             "T02": "formula", "T02a": "drawer",
                             "S03": "target"}, \
        "intro puzzle beats are %r" % _puzzle_beats
    assert len(_puzzle_beats) == EXPECTED_PUZZLE_BEATS, \
        "expected %d intro puzzle beats, found %d" \
        % (EXPECTED_PUZZLE_BEATS, len(_puzzle_beats))
    for _bid, _key in _puzzle_beats.items():
        assert _bid in PZ.PUZZLES, \
            "intro puzzle beat %s has no puzzles.py PUZZLES entry" % _bid
        assert PZ.PUZZLES[_bid]["beat"] == _bid, \
            "puzzles.py PUZZLES[%s] names beat %s" % (_bid, PZ.PUZZLES[_bid]["beat"])
    assert _checklist_beats == {"A04": "cover_up", "S01": "build_lab"}, \
        "intro checklist beats are %r" % _checklist_beats
    assert len(_checklist_beats) == EXPECTED_CHECKLIST_BEATS, \
        "expected %d intro checklist beats, found %d" \
        % (EXPECTED_CHECKLIST_BEATS, len(_checklist_beats))
    for _bid, _key in _checklist_beats.items():
        assert _key in IB.CHECKLISTS, \
            "intro checklist beat %s names unknown checklist %s" % (_bid, _key)
    _checklist_labels = {k: list(v) for k, v in IB.CHECKLISTS.items()}
    assert _checklist_labels == {
        "cover_up": ["Pocket the casings", "Pour the gasoline",
                     "Turn on the gas stove", "Light the candle"],
        "build_lab": ["Seat the ring component", "Run the cables",
                      "Calibrate the portal"]}, \
        "intro checklist labels drifted: %r" % _checklist_labels

    # The choices: exactly the 10 real intro choice effects
    # (5 beats x 2 tags), after deepen.register() — and the 6
    # tone-only dialogue beats have NO entries (their tags
    # repeat, so the dialogue director records "<beat>.<n>"
    # ids and no flag is set).
    _intro_ids = set(_all_ids)
    _effects = {k: v for k, v in DLG.CHOICE_EFFECTS.items()
                if k[0] in _intro_ids}
    assert len(_effects) == EXPECTED_CHOICE_EFFECTS, \
        "expected %d intro choice effects, found %d" \
        % (EXPECTED_CHOICE_EFFECTS, len(_effects))
    assert sorted(_effects) == sorted([
        ("P02a", "announce"), ("P02a", "hold"),
        ("I01a", "warn"), ("I01a", "dismiss"),
        ("R01a", "open"), ("R01a", "guarded"),
        ("R02a", "vow"), ("R02a", "remember"),
        ("S01a", "honest"), ("S01a", "cover")]), \
        "intro choice effects drifted: %r" % sorted(_effects)
    for (_bid, _tag), _fx in _effects.items():
        assert _fx.get("flag") and _fx.get("followup"), \
            "intro choice effect (%s, %s) is missing its flag or followup" \
            % (_bid, _tag)
    _dialogue_beats = sorted(IB.DIALOGUE)
    assert len(_dialogue_beats) == 11, \
        "expected 11 intro dialogue beats, found %d" % len(_dialogue_beats)
    _tone_only = [b for b in _dialogue_beats
                  if b not in {k[0] for k in _effects}]
    assert _tone_only == ["P02", "P04", "P05", "R02", "S02", "T03"], \
        "tone-only intro dialogue beats are %r" % _tone_only
    assert len(_tone_only) == EXPECTED_TONE_ONLY_DIALOGUE_BEATS, \
        "expected %d tone-only intro dialogue beats, found %d" \
        % (EXPECTED_TONE_ONLY_DIALOGUE_BEATS, len(_tone_only))
    for _bid in _tone_only:
        _tags = [entry[2] for entry in IB.DIALOGUE[_bid]]
        assert len(set(_tags)) != len(_tags), \
            "tone-only beat %s has unique tags — it should have a choice effect" % _bid
    _timed = {k: v for k, v in DLG.TIMED_SECONDS.items() if k in _intro_ids}
    assert _timed == {"P02": 10.0, "T03": 15.0}, \
        "intro timed beats are %r, expected P02 10 s / T03 15 s" % _timed
    assert len(_timed) == EXPECTED_TIMED_BEATS, \
        "expected %d intro timed beats, found %d" \
        % (EXPECTED_TIMED_BEATS, len(_timed))

    # The reads_flags: every flag a beat reads is set by an
    # earlier beat's choice (the producer comes before the
    # reader, in BEATS order).
    _flag_producer = {}
    for (_bid, _tag), _fx in _effects.items():
        _flag_producer[_fx["flag"]] = _bid
    _beat_order = {b["id"]: i for i, b in enumerate(IB.BEATS)}
    for _b in IB.BEATS:
        for _flag in _b.get("reads_flags", []):
            assert _flag in _flag_producer, \
                "intro beat %s reads flag %s, which no intro choice sets" \
                % (_b["id"], _flag)
            assert _beat_order[_flag_producer[_flag]] < _beat_order[_b["id"]], \
                "intro beat %s reads flag %s before %s sets it" \
                % (_b["id"], _flag, _flag_producer[_flag])

    # The notes: exactly I03 (the scripted loss) and S04 (the
    # portal), and the note text carries the Python on_done
    # line's key phrase.
    assert set(BEAT_NOTES) == {"I03", "S04"}, \
        "intro beat notes are %r, expected I03 / S04" % sorted(BEAT_NOTES)
    assert len(BEAT_NOTES) == EXPECTED_BEAT_NOTES, \
        "expected %d intro beat notes, found %d" \
        % (EXPECTED_BEAT_NOTES, len(BEAT_NOTES))
    assert "cannot be changed" in IB.beat("I03")["on_done"], \
        "I03's on_done no longer says it cannot be changed"
    assert "cannot be changed" in BEAT_NOTES["I03"], \
        "the I03 note must say it cannot be changed"
    assert "January 22, 2008" in IB.beat("S04")["on_done"], \
        "S04's on_done no longer names January 22, 2008"
    assert "January 22, 2008" in BEAT_NOTES["S04"], \
        "the S04 note must name January 22, 2008"

    # The handoff: ch. 5's return is ch. 6 on
    # L_Trial1_Riverside2008 via handoff_intro_to_trial1
    # (INTRO_TO_TRIAL1), which completes S04, sets chapter 6,
    # and adds the intro_complete flag. The other chapters
    # return to the next chapter on its CHAPTER_MAP map, with
    # no handoff method (a plain chapter activation).
    assert GS.INTRO_TO_TRIAL1 == {"from_chapter": "5", "to_chapter": "6",
                                  "from_beat": "S04",
                                  "to_map": "L_Trial1_Riverside2008"}, \
        "INTRO_TO_TRIAL1 drifted: %r" % GS.INTRO_TO_TRIAL1
    assert hasattr(GS.GameState, "handoff_intro_to_trial1"), \
        "GameState has no handoff_intro_to_trial1"
    _gs_src = open(os.path.join(KIT, "echo_kit", "game_state.py"),
                   encoding="utf-8").read()
    _m = re.search(r"    def handoff_intro_to_trial1\(self[^)]*\):\n(.*?)(?=\n    def |\Z)",
                   _gs_src, re.S)
    assert _m, "could not find handoff_intro_to_trial1 in game_state.py"
    assert 'flags.add("intro_complete")' in _m.group(1), \
        "handoff_intro_to_trial1 no longer adds the intro_complete flag"
    assert 'set_chapter("6")' in _m.group(1), \
        "handoff_intro_to_trial1 no longer sets chapter 6"

    # The expected chapter specs, for the writer and the
    # validator's field-for-field check.
    chapters = {}
    for _idx, _ch in enumerate(CHAPTER_ORDER):
        _map, _entry = GS.CHAPTER_MAP[_ch]
        if _ch == "5":
            _next = "6"
            _next_map = GS.INTRO_TO_TRIAL1["to_map"]
            _handoff = "handoff_intro_to_trial1"
        else:
            _next = CHAPTER_ORDER[_idx + 1]
            _next_map = GS.CHAPTER_MAP[_next][0]
            _handoff = ""
        chapters[_ch] = {
            "name": INTRO_CHAPTER_NAMES[_ch],
            "map": _map, "entry": _entry,
            "play_as": CHAPTER_PLAY_AS[_ch],
            "beats": [b["id"] for b in _beats_by_chapter[_ch]],
            "next": _next, "next_map": _next_map,
            "handoff": _handoff,
            "shift_beat": _shift.get(_ch, ""),
        }
    choice_effects = []
    for (_bid, _tag) in sorted(_effects):
        _fx = _effects[(_bid, _tag)]
        choice_effects.append({"beat": _bid, "tag": _tag,
                               "flag": _fx["flag"],
                               "followup": _fx["followup"]})
    beat_notes = [{"beat": bid, "note": BEAT_NOTES[bid]}
                  for bid in sorted(BEAT_NOTES)]

    header = """// Intro data for ECHO (Unreal 5.8).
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
\t// Beat id, e.g. "P01" / "I03" / "S04" — in BEATS order.
\tFName BeatId;

\t// Chapter id, e.g. "P" / "1" / "5".
\tFName ChapterId;

\t// Beat name, e.g. "The Reveal" / "Glass" / "Into Trial 1".
\tFString Name;

\t// The objective text, as printed on screen. The HUD
\t// intro-progress panel shows this for the current beat.
\tFString Objective;

\t// Trigger name, e.g. "TRG_P03_Reveal" — level code uses it
\t// to find the trigger volume that completes the beat.
\tFName Trigger;

\t// The beat kind the Python directors run for this beat
\t// ("objective", "hold", "dialogue", "stealth", "shift").
\t// Level code reads it to decide what completes the beat;
\t// the director itself only checks the beat id. The one
\t// "shift" beat is S04 — the portal into Trial 1, which
\t// moves no timeline state (the state stays S0 until B11's
\t// snap-back). The stealth beats are I03 (the scripted
\t// loss — survive 8 s of hiding, then the scene plays) and
\t// A02 (stay in the room 3 s to be "inside").
\tFString Mechanic;

\t// The beat's map (intro_beats.py BEATS "map"). Ch. 2
\t// spans two maps — R01 / R01a / R03 / R03a play at home
\t// (L_Intro_RiversHome), R02 / R02a at the funeral
\t// (L_Intro_Funeral) — so the beat map is carried here,
\t// not just the chapter map.
\tFName Map;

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
\t// death (100% detection resets the stealth beats to
\t// their checkpoint — and I03's "completion" IS the
\t// scripted loss, never a win).
\tFVector CheckpointLocation;
\tfloat CheckpointYaw = 0.0f;

\t// Flags this beat reads — set by an earlier beat's
\t// dialogue choice (intro_beats.py "reads_flags", e.g.
\t// P04 reads board_announce_now / board_hold_release,
\t// S02 reads promise_justice / promise_remember /
\t// crew_told_truth / crew_told_cover). The objective text
\t// changes with them; the chapter outcome never does.
\tTArray<FName> ReadsFlags;

\t// The checklist key for a checklist beat
\t// (intro_beats.py TRIGGERS extra "checklist": "cover_up"
\t// for A04, "build_lab" for S01), or NAME_None. The
\t// labels are the interaction list (CHECKLISTS), any
\t// order, one per entry into the trigger — the v0.2 fix
\t// (one per tick completed the whole list in ~4 frames).
\tFName ChecklistKey;
\tTArray<FString> ChecklistLabels;

\t// The deduction-puzzle key for a puzzle beat
\t// (intro_beats.py TRIGGERS extra "puzzle": "board" for
\t// R03, "tipline" for R03a, "formula" for T02, "drawer"
\t// for T02a, "target" for S03), or NAME_None. The datasets
\t// stay in puzzles.py — the key tells level code which
\t// puzzle to open, and the director completes the beat
\t// when level code calls AdvanceBeat.
\tFName PuzzleKey;
};

// One intro chapter (intro_beats.py BEATS + game_state.py
// CHAPTER_MAP / INTRO_TO_TRIAL1).
struct FEchoIntroChapterSpec
{
\t// Chapter id, e.g. "P" / "1" / "5".
\tFName ChapterId;

\t// Display name, e.g. "The Unveiling" (P) / "Rain" (2) —
\t// from the Docs/intro-plan.md beat map. A descriptive
\t// label from that file, not a Hunter-approved title;
\t// flagged as such in Docs/cpp-intro-director.md.
\tFString Name;

\t// The chapter's map (game_state.py CHAPTER_MAP), e.g.
\t// "L_Prologue_Gala" for P, "L_Intro_Funeral" for ch. 2
\t// (which spans two maps — the beat maps carry the rest).
\tFName Map;

\t// The timeline state the chapter is SET in (CHAPTER_MAP):
\t// S0 for all six — the intro is before the first timeline
\t// move. The enter gate is the same rule as the hub
\t// director's (the live state at or ahead of the entry
\t// state); with S0 first in timeline order it can never
\t// refuse, and the director keeps the check anyway so the
\t// rule stays in one shape across directors.
\tETimelineState EntryState = ETimelineState::Invalid;

\t// Who the player plays as — "Rivers" for P and 2-5,
\t// "Isabella" for ch. 1 (the ride home, the robbery).
\tFString PlayAs;

\t// The beat chain, in order (BEATS). The last beat of ch.
\t// 5 is S04, the portal into Trial 1.
\tTArray<FEchoIntroBeatSpec> Beats;

\t// Where the chapter hands to when its last beat completes:
\t// the next chapter in order ("1" after "P", ...,
\t// "5" after "4") on its map — or ch. 6 for ch. 5, on
\t// L_Trial1_Riverside2008 (the trials director owns Trial
\t// 1). Level code drives the move (game mode SetChapter +
\t// the loader, using GetNextChapter / GetNextChapterMap);
\t// the director never loads a map and never sets the
\t// chapter on completion — it only sets it on ENTRY.
\tFName ReturnChapter;
\tFName ReturnMap;

\t// The game_state.py handoff method that performs the
\t// transition out of this chapter ("handoff_intro_to_trial1"
\t// for ch. 5), or NAME_None when it is a plain chapter
\t// activation (every other intro chapter).
\tFName HandoffMethod;

\t// The chapter's first beat ("P01" / "I01" / "S01"), or
\t// NAME_None when the chapter has no beats (never for
\t// the 6).
\tFName GetArrivalBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
\t}

\t// The chapter's last beat, or NAME_None.
\tFName GetCompletionBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
\t}

\t// One beat of this chapter, or nullptr when the id is not
\t// in this chapter's chain.
\tconst FEchoIntroBeatSpec* FindBeat(FName BeatId) const
\t{
\t\tfor (const FEchoIntroBeatSpec& Beat : Beats)
\t\t{
\t\t\tif (Beat.BeatId == BeatId)
\t\t\t{
\t\t\t\treturn &Beat;
\t\t\t}
\t\t}
\t\treturn nullptr;
\t}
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
\t// Choice beat id, e.g. "P02a".
\tFName BeatId;

\t// Choice tag, e.g. "announce" / "hold".
\tFName Tag;

\t// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
\t// e.g. "board_announce_now" — every intro choice effect
\t// sets exactly one flag (no no-flag entries).
\tFName Flag;

\t// The follow-up line printed after the pick.
\tFString Followup;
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
\t// Beat id, e.g. "I03".
\tFName BeatId;

\t// The note line.
\tFString Note;
};

// Static access to the generated intro table.
struct FEchoIntroData
{
\t// All 6 chapters, keyed by chapter id.
\tstatic const TMap<FName, FEchoIntroChapterSpec>& GetChapters();

\t// Chapter ids in runtime order (P, 1, 2, 3, 4, 5 — the
\t// intro_beats.py BEATS order). The director's resume walk
\t// uses this order, never alphabetical.
\tstatic const TArray<FName>& GetChapterOrder();

\t// One chapter spec, or nullptr when the id is unknown.
\tstatic const FEchoIntroChapterSpec* FindChapter(FName ChapterId);

\t// The chapter a beat belongs to, or nullptr when no
\t// chapter's chain holds that beat id.
\tstatic const FEchoIntroChapterSpec* FindChapterForBeat(FName BeatId);

\t// All 10 intro choice effects, in (beat, tag) order.
\tstatic const TArray<FEchoIntroChoiceEffect>& GetChoiceEffects();

\t// One choice effect, or nullptr when the (beat, tag) pair
\t// has none (an unknown tag, or a tone-only beat like P05,
\t// which has no CHOICE_EFFECTS entries at all).
\tstatic const FEchoIntroChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

\t// The choice tags for a beat, in table order ("announce",
\t// "hold" for P02a). Empty for a beat with no choices.
\tstatic TArray<FName> GetChoiceTags(FName BeatId);

\t// All 2 intro story-beat notes, in beat-id order.
\tstatic const TArray<FEchoIntroBeatNote>& GetBeatNotes();

\t// One story-beat note, or nullptr when the beat has none.
\tstatic const FEchoIntroBeatNote* FindBeatNote(FName BeatId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoIntroChapterSpec> BuildChapters();
\tstatic TArray<FEchoIntroChoiceEffect> BuildChoiceEffects();
\tstatic TArray<FEchoIntroBeatNote> BuildBeatNotes();
};
"""

    lines = []
    lines.append("// Intro data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_intro_data.py")
    lines.append("// Mirrors the Python directors: %d chapters, %d beats, %d choice effects, %d beat notes, %d puzzle beats, %d checklist beats, %d shift beat"
                 % (len(chapters), len(IB.BEATS), len(choice_effects),
                    len(beat_notes), len(_puzzle_beats), len(_checklist_beats),
                    len(_shift)))
    lines.append("// (intro_beats.py BEATS / TRIGGERS / DIALOGUE /")
    lines.append("// CHECKLISTS, dialogue.py CHOICE_EFFECTS after")
    lines.append("// deepen/deepen3/deepen4.register(), puzzles.py")
    lines.append("// PUZZLES after register(), game_state.py")
    lines.append("// CHAPTER_MAP / INTRO_TO_TRIAL1).")
    lines.append("")
    lines.append('#include "EchoIntroData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoIntroChapterSpec>& FEchoIntroData::GetChapters()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoIntroChapterSpec> Chapters = BuildChapters();")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoIntroData::GetChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in CHAPTER_ORDER:
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoIntroChapterSpec* FEchoIntroData::FindChapter(FName ChapterId)")
    lines.append("{")
    lines.append("\treturn GetChapters().Find(ChapterId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoIntroChapterSpec* FEchoIntroData::FindChapterForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoIntroChapterSpec>& Pair : GetChapters())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.FindBeat(BeatId))")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Pair.Value;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoIntroChoiceEffect>& FEchoIntroData::GetChoiceEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoIntroChoiceEffect> Effects = BuildChoiceEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoIntroChoiceEffect* FEchoIntroData::FindChoiceEffect(FName BeatId, FName Tag)")
    lines.append("{")
    lines.append("\tfor (const FEchoIntroChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId && Effect.Tag == Tag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoIntroData::GetChoiceTags(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FName> Tags;")
    lines.append("\tfor (const FEchoIntroChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tTags.Add(Effect.Tag);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Tags;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoIntroBeatNote>& FEchoIntroData::GetBeatNotes()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoIntroBeatNote> Notes = BuildBeatNotes();")
    lines.append("\treturn Notes;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoIntroBeatNote* FEchoIntroData::FindBeatNote(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoIntroBeatNote& Note : GetBeatNotes())")
    lines.append("\t{")
    lines.append("\t\tif (Note.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Note;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoIntroChapterSpec> FEchoIntroData::BuildChapters()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoIntroChapterSpec> Chapters;")
    for chapter in CHAPTER_ORDER:
        _spec = chapters[chapter]
        lines.append("\t{")
        lines.append("\t\tFEchoIntroChapterSpec Chapter;")
        lines.append('\t\tChapter.ChapterId = FName(TEXT("%s"));' % chapter)
        lines.append('\t\tChapter.Name = FString(TEXT("%s"));' % cpp_escape(_spec["name"]))
        lines.append('\t\tChapter.Map = FName(TEXT("%s"));' % _spec["map"])
        lines.append('\t\tChapter.EntryState = ETimelineState::%s;' % _spec["entry"])
        lines.append('\t\tChapter.PlayAs = FString(TEXT("%s"));' % cpp_escape(_spec["play_as"]))
        lines.append('\t\tChapter.ReturnChapter = FName(TEXT("%s"));' % _spec["next"])
        lines.append('\t\tChapter.ReturnMap = FName(TEXT("%s"));' % _spec["next_map"])
        if _spec["handoff"]:
            lines.append('\t\tChapter.HandoffMethod = FName(TEXT("%s"));' % _spec["handoff"])
        else:
            lines.append("\t\tChapter.HandoffMethod = NAME_None;")
        for beat in _beats_by_chapter[chapter]:
            _trig = IB.TRIGGERS[beat["trigger"]]
            _extra = _trig[5] if len(_trig) > 5 else {}
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoIntroBeatSpec Beat;")
            lines.append('\t\t\tBeat.BeatId = FName(TEXT("%s"));' % beat["id"])
            lines.append('\t\t\tBeat.ChapterId = FName(TEXT("%s"));' % chapter)
            lines.append('\t\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(beat["name"]))
            lines.append('\t\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
            lines.append('\t\t\tBeat.Trigger = FName(TEXT("%s"));' % beat["trigger"])
            lines.append('\t\t\tBeat.Mechanic = FString(TEXT("%s"));' % _trig[0])
            lines.append('\t\t\tBeat.Map = FName(TEXT("%s"));' % beat["map"])
            lines.append('\t\t\tBeat.OnStart = FString(TEXT("%s"));' % cpp_escape(beat["on_start"]))
            lines.append('\t\t\tBeat.OnDone = FString(TEXT("%s"));' % cpp_escape(beat["on_done"]))
            _x, _y, _z, _yaw = beat["checkpoint"]
            lines.append('\t\t\tBeat.CheckpointLocation = FVector(%s, %s, %s);'
                         % (cpp_num(_x), cpp_num(_y), cpp_num(_z)))
            lines.append('\t\t\tBeat.CheckpointYaw = %sf;' % cpp_num(_yaw))
            for _flag in beat.get("reads_flags", []):
                lines.append('\t\t\tBeat.ReadsFlags.Add(FName(TEXT("%s")));' % _flag)
            if "checklist" in _extra:
                lines.append('\t\t\tBeat.ChecklistKey = FName(TEXT("%s"));' % _extra["checklist"])
                for _label in IB.CHECKLISTS[_extra["checklist"]]:
                    lines.append('\t\t\tBeat.ChecklistLabels.Add(FString(TEXT("%s")));'
                                 % cpp_escape(_label))
            else:
                lines.append("\t\t\tBeat.ChecklistKey = NAME_None;")
            if "puzzle" in _extra:
                lines.append('\t\t\tBeat.PuzzleKey = FName(TEXT("%s"));' % _extra["puzzle"])
            else:
                lines.append("\t\t\tBeat.PuzzleKey = NAME_None;")
            lines.append("\t\t\tChapter.Beats.Add(Beat);")
            lines.append("\t\t}")
        lines.append("\t\tChapters.Add(Chapter.ChapterId, Chapter);")
        lines.append("\t}")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoIntroChoiceEffect> FEchoIntroData::BuildChoiceEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoIntroChoiceEffect> Effects;")
    for fx in choice_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoIntroChoiceEffect Choice;")
        lines.append('\t\tChoice.BeatId = FName(TEXT("%s"));' % fx["beat"])
        lines.append('\t\tChoice.Tag = FName(TEXT("%s"));' % fx["tag"])
        lines.append('\t\tChoice.Flag = FName(TEXT("%s"));' % fx["flag"])
        lines.append('\t\tChoice.Followup = FString(TEXT("%s"));' % cpp_escape(fx["followup"]))
        lines.append("\t\tEffects.Add(Choice);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoIntroBeatNote> FEchoIntroData::BuildBeatNotes()")
    lines.append("{")
    lines.append("\tTArray<FEchoIntroBeatNote> Notes;")
    for note in beat_notes:
        lines.append("\t{")
        lines.append("\t\tFEchoIntroBeatNote BeatNote;")
        lines.append('\t\tBeatNote.BeatId = FName(TEXT("%s"));' % note["beat"])
        lines.append('\t\tBeatNote.Note = FString(TEXT("%s"));' % cpp_escape(note["note"]))
        lines.append("\t\tNotes.Add(BeatNote);")
        lines.append("\t}")
    lines.append("\treturn Notes;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoIntroData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoIntroData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_intro_data: wrote %s and %s (%d chapters, %d beats, %d choice effects, %d beat notes, %d puzzle beats, %d checklist beats)"
          % (header_path, source_path, len(chapters), len(IB.BEATS),
             len(choice_effects), len(beat_notes), len(_puzzle_beats),
             len(_checklist_beats)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
