"""Generate the C++ trials data table from the Python directors.

    python3 Kit/tools/gen_trials_data.py

The Python directors are the source of truth for the trials
(trial1_beats.py BEATS / TRIGGERS / DIALOGUE for Trial 1, ch. 6;
trials_beats.py CHAPTERS / BEATS / TRIGGERS / DIALOGUE /
CHECKLIST / FAIL_STATES / RETURN_TO for Trials 2-7, ch. 6b,
6c, T4, T5, T6, T7; dialogue.py CHOICE_EFFECTS for the trial
choice beats — after deepen.py / deepen3.py / deepen4.py
register(), which merge the sprint-3/4/5 choice effects;
trials_difficulty.py DIFFICULTY for the per-trial difficulty
notes; game_state.py CHAPTER_MAP + the trial handoff dicts for
entry / return chapters, states, and maps). This script mirrors
them into Source/ECHO/Public/EchoTrialsData.h and
Source/ECHO/Private/EchoTrialsData.cpp, so the C++ trials
director (code sprint 27) walks the same 7 trials and 169 beats
the offline validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any trials director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every trial / beat / choice / fail state
field-for-field against the Python tables.

Trial display names: T2 / T3 / T5 / T6 / T7 come from the
trials_beats.py section headers ("The Fire of '78", "The
Councilman", "The Judge", "The Family", "The Mayor"); T1 has no
subtitle anywhere in the data (trial1-plan.md is just "Trial 1"),
so it is "Trial 1"; T4 has no short title anywhere either, so
its name is the descriptive label "The Elevated Extension",
taken from trials-plan.md ("erase the 1960s Elevated
extension") and flagged as such in Docs/cpp-trials-director.md.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import trial1_beats as T1B
from echo_kit import trials_beats as TB
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import state_diffs as SD
from echo_kit import timeline_runtime as TR
from echo_kit import trials_difficulty as TD
from echo_kit import settings as ST
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Trial id -> chapter id (trials_difficulty.CHAPTER_FOR_TRIAL).
# The generator asserts this copy matches that dict.
CHAPTER_FOR_TRIAL = {"T1": "6", "T2": "6b", "T3": "6c", "T4": "T4",
                     "T5": "T5", "T6": "T6", "T7": "T7"}

# Trial id -> display name. See the module docstring for where
# each name comes from; T4's is a descriptive label, not a
# Python name, and is flagged in Docs/cpp-trials-director.md.
TRIAL_NAMES = {"T1": "Trial 1",
               "T2": "The Fire of '78",
               "T3": "The Councilman",
               "T4": "The Elevated Extension",
               "T5": "The Judge",
               "T6": "The Family",
               "T7": "The Mayor"}

# Trial id -> (open flag, completion flag, extra completion
# flags). The flags are the game_state.py handoff methods'
# writes (handoff_trial1_to_trials2, handoff_trials2_to_trials3,
# handoff_trials3_to_josh, handoff_josh_to_trial4,
# handoff_trial4_to_11b, handoff_11b_to_trial5,
# handoff_trial5_to_12, handoff_13b_to_trial6,
# handoff_trial6_to_13c, handoff_14_to_trial7,
# handoff_trial7_to_15) — the generator asserts each flag
# string appears in game_state.py. T1 has no open flag (the
# intro handoff adds intro_complete); T3 has none either (T2's
# completion opens it — no trial3_open exists anywhere). T2's
# open flag is trials_2_3_open, set when B12 completes (the
# detour branch), not when T2 is entered.
TRIAL_FLAGS = {
    "T1": ("", "trial1_complete", []),
    "T2": ("trials_2_3_open", "trial2_complete", []),
    "T3": ("", "trial3_complete", ["trials_2_3_complete"]),
    "T4": ("trial4_open", "trial4_complete", []),
    "T5": ("trial5_open", "trial5_complete", []),
    "T6": ("trial6_open", "trial6_complete", []),
    "T7": ("trial7_open", "trial7_complete", []),
}

# Trial id -> the game_state.py handoff dict that completes it
# (from_beat, to_chapter, to_state, to_map). T1's completion is
# B12a in the runtime (trial1_runtime._finish_beat sets ch. 7 +
# trial1_complete); its handoff dict is the B11 snap-back one,
# which the runtime does NOT call — the chapter / state move at
# B11 is the shift's job, and the flag lands at B12a. The
# generator asserts the handoff's to_chapter / to_state / to_map
# against the trial's return, and its from_beat is in the chain.
HANDOFFS = {
    "T1": GS.TRIAL1_TO_S1,
    "T2": GS.TRIALS2_TO_TRIALS3,
    "T3": GS.TRIALS3_TO_JOSH,
    "T4": GS.TRIAL4_TO_11B,
    "T5": GS.TRIAL5_TO_12,
    "T6": GS.TRIAL6_TO_13C,
    "T7": GS.TRIAL7_TO_15,
}

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a trial, beat, choice, fail state,
# checklist item, or difficulty note — the generator fails loudly
# instead of silently writing a short table.
EXPECTED_TRIALS = 7
EXPECTED_BEATS = 169
EXPECTED_CHOICE_EFFECTS = 68
EXPECTED_FAIL_STATES = 8
EXPECTED_CHECKLIST_BEATS = 7
EXPECTED_CHECKLIST_ITEMS = 18

# Dialogue beats with NO choice effect (tone-only picks,
# recorded but with no flag). T4B.4 is the only one with three
# options; the rest have two. Trial 1 has none — B03a has
# effects. The generator asserts this exact set.
TONE_ONLY_BEATS = {"T2B.10a", "T3B.12", "T3B.3", "T3B.7", "T3B.7a",
                   "T3B.9a", "T4B.2a", "T4B.4", "T5B.2a", "T5B.4",
                   "T6B.2a", "T6B.4", "T7B.2a", "T7B.3"}


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the trial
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


def is_trial_beat(beat_id):
    return (re.match(r"^T[1-7]B\.", beat_id) is not None
            or re.match(r"^B\d+[a-z]?$", beat_id) is not None)


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen3 merges the sprint-3 trial choice
    # effects into dialogue.CHOICE_EFFECTS, deepen4 the
    # deepening-2/4/5 ones. Call the register()s FIRST, then
    # read the tables.
    _D1.register()
    _D3.register()
    _D4.register()

    assert TD.CHAPTER_FOR_TRIAL == CHAPTER_FOR_TRIAL, \
        "CHAPTER_FOR_TRIAL drifted from trials_difficulty.py: %r" % TD.CHAPTER_FOR_TRIAL
    _diff_errors = TD.validate_trials_difficulty()
    assert not _diff_errors, \
        "trials_difficulty.validate_trials_difficulty failed: %s" % _diff_errors

    _gs_source = open(os.path.join(KIT, "echo_kit", "game_state.py"),
                      encoding="utf-8").read()
    for _trial, (_open, _complete, _extra) in TRIAL_FLAGS.items():
        for _flag in [_open, _complete] + list(_extra):
            if _flag:
                assert '"%s"' % _flag in _gs_source, \
                    "trial %s flag %s is not written by any game_state.py handoff" % (_trial, _flag)

    # The ladder steps the trial shifts must be (state_diffs.
    # FULL_LADDER, consecutive pairs): no trial may jump the
    # ladder, and no trial touches a fixed point — the figures
    # are not in FIXED_POINTS (echo_validate enforces the fixed
    # points; the generator enforces the ladder here).
    # (from, to, chapter, label) — the step set is the (from, to)
    # pairs.
    _ladder = SD.FULL_LADDER
    _steps = {(step[0], step[1]) for step in _ladder}

    trials = {}  # trial id -> spec dict
    for trial in ("T1", "T2", "T3", "T4", "T5", "T6", "T7"):
        chapter = CHAPTER_FOR_TRIAL[trial]
        _map, _entry = GS.CHAPTER_MAP[chapter]
        if trial == "T1":
            _beats_src = T1B.BEATS
            _triggers = T1B.TRIGGERS
            _who = "Rivers (+Tyler, John)"
            _handoff = HANDOFFS["T1"]
            _detour = GS.TRIAL1_TO_TRIALS2
        else:
            _beats_src = TB.chapter_beats(chapter)
            _triggers = TB.TRIGGERS
            _map2, _sid, _who = TB.CHAPTERS[chapter]
            assert _map2 == _map and _sid == _entry, \
                "trial %s map/entry mismatch: trials_beats %r vs CHAPTER_MAP %r" % (trial, (_map2, _sid), (_map, _entry))
            _handoff = HANDOFFS[trial]
            _detour = None
        assert TB.RETURN_TO.get(chapter) == _handoff["to_chapter"] if trial != "T1" else True, \
            "trial %s RETURN_TO %r disagrees with its handoff %r" % (trial, TB.RETURN_TO.get(chapter), _handoff["to_chapter"])
        if trial == "T1":
            assert _handoff["to_chapter"] == "7", \
                "Trial 1 handoff must return to chapter 7 (got %r)" % _handoff["to_chapter"]
            assert _detour["to_chapter"] == "6b" and _detour["from_beat"] == "B12", \
                "Trial 1 detour must be B12 -> 6b (got %r)" % _detour
        beats = []
        shift_beats = []
        for b in _beats_src:
            _bid = b["id"]
            assert b["trigger"] in _triggers, \
                "trial %s beat %s names unknown trigger %s" % (trial, _bid, b["trigger"])
            _cp = b.get("checkpoint", (0.0, 0.0, 0.0, 0))
            assert len(_cp) == 4, \
                "trial beat %s checkpoint is not (x, y, z, yaw)" % _bid
            _reads = list(b.get("reads_flags", ()))
            _checklist = TB.CHECKLIST.get(_bid, []) if trial != "T1" else []
            for _tid, _label in _checklist:
                assert _tid in _triggers, \
                    "trial beat %s checklist trigger %s does not exist" % (_bid, _tid)
            _mech = b["mechanic"]
            if _mech.startswith("shift") or _mech.startswith("SHIFT"):
                shift_beats.append(_bid)
            beats.append({"id": _bid,
                          "name": b["name"],
                          "objective": b["objective"],
                          "trigger": b["trigger"],
                          "mechanic": _mech,
                          "on_start": b.get("on_start", ""),
                          "on_done": b.get("on_done", ""),
                          "script": b.get("script", ""),
                          "checkpoint": _cp,
                          "reads_flags": _reads,
                          "checklist": _checklist})
        assert len(shift_beats) == 1, \
            "trial %s must have exactly one shift beat, found %s" % (trial, shift_beats)
        _shift = shift_beats[0]
        # The shift ripple: T2-T7 read it off the shift trigger's
        # extra ({"ripple": (from, to)}); T1's trigger carries
        # only a delay — its ripple is S0 -> S1, from
        # trial1_runtime._tick_shift's advance_timeline("S1").
        if trial == "T1":
            _ripple = ("S0", "S1")
            assert _shift == "B11", \
                "Trial 1 shift beat must be B11 (got %s)" % _shift
        else:
            _ripple = _triggers[beats[[b["id"] for b in beats].index(_shift)]["trigger"]][5].get("ripple")
            assert _ripple is not None, \
                "trial %s shift beat %s has no ripple tuple" % (trial, _shift)
        assert _ripple[0] == _entry, \
            "trial %s shift starts in %s, not its entry state %s" % (trial, _ripple[0], _entry)
        assert _ripple in _steps, \
            "trial %s shift %s -> %s is not a FULL_LADDER step" % ((trial,) + _ripple)
        assert _ripple[1] == _handoff["to_state"], \
            "trial %s shift lands in %s, but its handoff says %s" % (trial, _ripple[1], _handoff["to_state"])
        assert _handoff["from_beat"] in [b["id"] for b in beats], \
            "trial %s handoff from_beat %s is not in its chain" % (trial, _handoff["from_beat"])
        assert _handoff["to_chapter"] == (TB.RETURN_TO.get(chapter) if trial != "T1" else "7"), \
            "trial %s return chapter %s disagrees with RETURN_TO/handoff" % (trial, _handoff["to_chapter"])
        _first = "B01" if trial == "T1" else "%sB.1" % trial
        assert beats[0]["id"] == _first, \
            "trial %s first beat is %s, not %s" % (trial, beats[0]["id"], _first)
        assert not (beats[-1]["mechanic"].startswith("shift") or beats[-1]["mechanic"].startswith("SHIFT")), \
            "trial %s last beat %s is the shift — the reflection beats come after it" % (trial, beats[-1]["id"])
        _open, _complete, _extra = TRIAL_FLAGS[trial]
        _diff = TD.DIFFICULTY[trial]
        trials[trial] = {
            "chapter": chapter,
            "name": TRIAL_NAMES[trial],
            "map": _map,
            "entry": _entry,
            "who": _who,
            "return_chapter": _handoff["to_chapter"],
            "return_map": _handoff["to_map"],
            "return_state": _handoff["to_state"],
            "open_flag": _open,
            "complete_flag": _complete,
            "extra_flags": _extra,
            "detour_chapter": _detour["to_chapter"] if _detour else "",
            "detour_map": _detour["to_map"] if _detour else "",
            "detour_from_beat": _detour["from_beat"] if _detour else "",
            "shift_beat": _shift,
            "shift_from": _ripple[0],
            "shift_to": _ripple[1],
            "shift_seconds": (float(ST.T1_SHIFT_FRAMES) / float(ST.FPS)
                              if trial == "T1" else float(TR.RIPPLE_SECONDS)),
            "shift_headache": float(TR.RIPPLE_HEADACHE),
            "difficulty": _diff,
            "beats": beats,
        }
    if abs(trials["T1"]["shift_seconds"] - 11.0) > 0.001:
        raise AssertionError("Trial 1 shift seconds must be 11.0 (T1_SHIFT_FRAMES / FPS), got %r"
                             % trials["T1"]["shift_seconds"])
    for _trial in ("T2", "T3", "T4", "T5", "T6", "T7"):
        assert abs(trials[_trial]["shift_seconds"] - 12.0) < 0.001, \
            "trial %s shift seconds must be RIPPLE_SECONDS (12.0)" % _trial

    total_beats = sum(len(spec["beats"]) for spec in trials.values())
    all_beat_ids = [b["id"] for spec in trials.values() for b in spec["beats"]]
    assert len(set(all_beat_ids)) == len(all_beat_ids), "trial beats have duplicate ids"

    # Choice effects: the trial entries of the MERGED
    # dialogue.CHOICE_EFFECTS (dialogue.py + deepen/deepen3/
    # deepen4.register()). Every choice beat must be a
    # dialogue-mechanic trial beat, and every entry's beat must
    # exist in the trial tables. T4B.4 is the one dialogue beat
    # with three options and NO entries: tone-only.
    choice_effects = []
    for (bid, tag), fx in sorted(DLG.CHOICE_EFFECTS.items()):
        if not is_trial_beat(bid):
            continue
        assert bid in all_beat_ids, \
            "trial choice effect names unknown beat %s" % bid
        choice_effects.append({"beat": bid, "tag": tag,
                               "flag": fx.get("flag", ""),
                               "followup": fx.get("followup", "")})
    _dialogue_beats = sorted(b["id"] for spec in trials.values()
                             for b in spec["beats"] if b["mechanic"].startswith("dialogue"))
    _choice_beats = sorted({e["beat"] for e in choice_effects})
    assert sorted(set(_dialogue_beats) - set(_choice_beats)) == sorted(TONE_ONLY_BEATS), \
        "dialogue beats without choice entries changed: %s" % sorted(set(_dialogue_beats) - set(_choice_beats))
    for _bid in _choice_beats:
        assert len([e for e in choice_effects if e["beat"] == _bid]) == 2, \
            "trial choice beat %s must have exactly 2 tags" % _bid
    _t4b4 = [b for b in TB.DIALOGUE.get("T4B.4", [])]
    assert len(_t4b4) == 3, \
        "T4B.4 must offer 3 dialogue options (got %d)" % len(_t4b4)
    # Every reads_flags flag must be a flag some choice sets.
    _all_flags = {fx.get("flag", "") for fx in DLG.CHOICE_EFFECTS.values()} - {""}
    for _spec in trials.values():
        for _b in _spec["beats"]:
            for _flag in _b["reads_flags"]:
                assert _flag in _all_flags, \
                    "trial beat %s reads flag %s, which no choice sets" % (_b["id"], _flag)

    # Fail states: trials_beats.FAIL_STATES — a retry, never a
    # death. retry_from is always the beat itself, and the cost
    # is always ("headache", 5).
    fail_states = []
    for bid, fs in sorted(TB.FAIL_STATES.items()):
        assert bid in all_beat_ids, \
            "fail state names unknown beat %s" % bid
        assert fs["retry_from"] == bid, \
            "fail state %s retries from %s, not itself" % (bid, fs["retry_from"])
        assert fs["cost"] == ("headache", 5), \
            "fail state %s cost changed: %r" % (bid, fs["cost"])
        fail_states.append({"beat": bid, "fail": fs["fail"],
                            "retry_from": fs["retry_from"],
                            "consequence": fs["consequence"],
                            "headache": 5.0})

    checklist_beats = sum(1 for spec in trials.values() for b in spec["beats"] if b["checklist"])
    checklist_items = sum(len(b["checklist"]) for spec in trials.values() for b in spec["beats"])

    assert len(trials) == EXPECTED_TRIALS, \
        "expected %d trials, found %d — bump EXPECTED_TRIALS if the Python directors added one" % (EXPECTED_TRIALS, len(trials))
    assert total_beats == EXPECTED_BEATS, \
        "expected %d trial beats, found %d" % (EXPECTED_BEATS, total_beats)
    assert len(choice_effects) == EXPECTED_CHOICE_EFFECTS, \
        "expected %d trial choice effects, found %d" % (EXPECTED_CHOICE_EFFECTS, len(choice_effects))
    assert len(fail_states) == EXPECTED_FAIL_STATES, \
        "expected %d trial fail states, found %d" % (EXPECTED_FAIL_STATES, len(fail_states))
    assert checklist_beats == EXPECTED_CHECKLIST_BEATS, \
        "expected %d checklist beats, found %d" % (EXPECTED_CHECKLIST_BEATS, checklist_beats)
    assert checklist_items == EXPECTED_CHECKLIST_ITEMS, \
        "expected %d checklist items, found %d" % (EXPECTED_CHECKLIST_ITEMS, checklist_items)

    header = """// Trials data for ECHO (Unreal 5.8).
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
// the base beats (^B\\\\d{2}$ — B01..B12, twelve at most; the
// suffixed beats B01a / B12a do NOT count), Trials 2-7 count
// every beat with their prefix (^TnB\\\\.). IsBeatOfTrial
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
\t// Beat id, e.g. "B03a" (Trial 1) or "T2B.6" (Trial 2).
\t// The .5-style choice beats and the suffixed reflection
\t// beats sort after the beat they deepen, in BEATS order.
\tFName BeatId;

\t// Trial id, e.g. "T2".
\tFName TrialId;

\t// Chapter id, e.g. "6b" — the chapter the beat is played
\t// in (game_state.py CHAPTERS).
\tFName ChapterId;

\t// Beat name, e.g. "Stop the Ignition".
\tFString Name;

\t// The objective text, as printed on screen ("Stop him
\t// lighting it. Choose: save the child first, or the
\t// building?"). The HUD trials-progress panel shows this
\t// for the current beat.
\tFString Objective;

\t// Trigger name, e.g. "TRG_T2_Choose" — level code uses it
\t// to find the trigger volume that completes the beat.
\tFName Trigger;

\t// The beat kind the Python directors run for this beat
\t// ("hold (1.5 s) at the dumpster", "stealth: ...",
\t// "dialogue: ...", "puzzle: ...", "shift: ...", "vehicle:
\t// ..."). Level code reads it to decide what completes
\t// the beat; the director itself only checks the beat id.
\t// Trial 1's mechanics are free-form strings (trial1_beats
\t// predates the trials' mechanic vocabulary); Trials 2-7
\t// use the shared kinds (objective / hold / checklist /
\t// dialogue / sight / collectible / shift / combat /
\t// stealth / puzzle / vehicle).
\tFString Mechanic;

\t// The line printed when the beat opens (on_start), and the
\t// line printed when it completes (on_done). The HUD shows
\t// these with the objective; the director never prints
\t// them itself.
\tFString OnStart;
\tFString OnDone;

\t// The script reference, e.g. "p.10 'walk to the address'"
\t// — Trial 1 only (trial1_beats.py "script"); empty for
\t// Trials 2-7, whose beats carry no script page.
\tFString ScriptRef;

\t// Where a failed beat restarts the player (the beat's
\t// "checkpoint" tuple: x, y, z, yaw). The fail-state
\t// listener replays the checkpoint beat; level code
\t// teleports the player here. A fail is a retry, never a
\t// death.
\tFVector CheckpointLocation;
\tfloat CheckpointYaw = 0.0f;

\t// Flags this beat reads — set by an earlier beat's
\t// dialogue choice (trials_beats.py "reads_flags", e.g.
\t// T2B.12a reads saved_child_1978 / saved_building_1978).
\t// The Sight close / objective text changes with them;
\t// the trial outcome never does.
\tTArray<FName> ReadsFlags;

\t// Checklist items for a checklist beat (trials_beats.py
\t// CHECKLIST): the trigger ids, in order, and their
\t// labels ("rooftop 1: the tenement roof"). Empty for
\t// every other beat. Level code advances the checklist as
\t// the triggers fire; the director completes the beat
\t// when level code calls AdvanceBeat.
\tTArray<FName> ChecklistTriggers;
\tTArray<FString> ChecklistLabels;
};

// One trial's difficulty note (trials_difficulty.py
// DIFFICULTY). A fail is a retry, never a death: the beat
// restarts from RetryFrom, and quitting without a quick-save
// resumes at WorstCaseResume — the last autosave checkpoint
// already passed when the trial starts.
struct FEchoTrialDifficulty
{
\t// What makes the trial hard, in one line.
\tFString HardPart;

\t// The player skill it tests.
\tFString Skill;

\t// The beat a fail restarts from (always a beat of this
\t// trial's chapter).
\tFName RetryFrom;

\t// The last autosave checkpoint already passed when the
\t// trial starts (game_state.py AUTOSAVE_CHECKPOINTS) — the
\t// honest worst case for quitting without a quick-save.
\tFName WorstCaseResume;

\t// The retry cost, in prose (names only beats of this
\t// trial's chapter or real autosave checkpoints).
\tFString RetryCost;
};

// One trial fail state (trials_beats.py FAIL_STATES, the
// deepening-6 gameplay beats). The beat restarts from
// itself; the world reacts (Consequence); the cost is
// headache, never a checkpoint — no trial promises one
// mid-beat.
struct FEchoTrialFailState
{
\t// Beat id, e.g. "T2B.10d".
\tFName BeatId;

\t// What went wrong ("Seen twice on the rooftops and the
\t// second man raises the alarm.").
\tFString Fail;

\t// The beat the fail restarts from — always the beat
\t// itself (a retry, never a death).
\tFName RetryFrom;

\t// How the world reacts ("The alley is watched when you
\t// leave — Tyler has to carry the arsonist out the front,
\t// past the neighbours.").
\tFString Consequence;

\t// The headache cost of the fail (5.0 — trials_beats.py
\t// FAIL_STATES cost ("headache", 5), every entry).
\tfloat HeadacheCost = 5.0f;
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
\t// Choice beat id, e.g. "T2B.6".
\tFName BeatId;

\t// Choice tag, e.g. "save_child" / "save_building".
\tFName Tag;

\t// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
\t// e.g. "saved_child_1978" — or NAME_None when the pick
\t// sets no flag (never for a trial choice beat: every
\t// entry here sets one; tone-only beats have no entries
\t// at all).
\tFName Flag;

\t// The follow-up line printed after the pick.
\tFString Followup;
};

// One trial (trial1_beats.py / trials_beats.py CHAPTERS +
// game_state.py CHAPTER_MAP + the trial handoff dicts).
struct FEchoTrialSpec
{
\t// Trial id, e.g. "T2" — the save's TrialProgress key.
\tFName TrialId;

\t// Chapter id, e.g. "6b" (trials_difficulty.py
\t// CHAPTER_FOR_TRIAL).
\tFName ChapterId;

\t// Display name, e.g. "The Fire of '78" — from the
\t// trials_beats.py section headers (T4's "The Elevated
\t// Extension" is a descriptive label from trials-plan.md;
\t// Trial 1 has no subtitle, so it is "Trial 1").
\tFString Name;

\t// The trial's map, e.g. "L_Trial2_Riverside1978".
\tFName Map;

\t// The timeline state on entry (game_state.py
\t// CHAPTER_MAP), e.g. S1 for Trial 2.
\tETimelineState EntryState = ETimelineState::Invalid;

\t// Who the player plays as, e.g. "Rivers (+Tyler, John)"
\t// or "Death Squad operative (Unit 14)".
\tFString PlayAs;

\t// Where the trial hands back (game_state.py handoff
\t// dicts): the chapter, the map, and the state the trial
\t// leaves the player in — e.g. Trial 2 returns to
\t// chapter "6c" on L_Trial3_Midtown1990s in S1a.
\tFName ReturnChapter;
\tFName ReturnMap;
\tETimelineState ReturnState = ETimelineState::Invalid;

\t// The open flag (game_state.py handoff methods), e.g.
\t// "trial4_open" — or NAME_None when the trial has none
\t// (Trial 1: the intro handoff adds intro_complete;
\t// Trial 3: T2's completion opens it; Trial 2's
\t// trials_2_3_open is the detour flag, set when B12
\t// completes — see DetourFromBeat).
\tFName OpenFlag;

\t// The completion flag (game_state.py handoff methods),
\t// e.g. "trial4_complete" — written by the trials
\t// director's FinishTrial. There is NO quest link: no
\t// quest chain holds a trial beat (verified: zero overlap
\t// between the 634 quest-stage beats and the 169 trial
\t// beats), so the quest director never touches a trial,
\t// and this director owns the flag itself — the deliberate
\t// difference from the historic director, whose flag the
\t// quest director writes.
\tFName CompleteFlag;

\t// Extra completion flags (Trial 3 only:
\t// "trials_2_3_complete").
\tTArray<FName> ExtraCompleteFlags;

\t// Trial 1's detour branch only (TRIAL1_TO_TRIALS2):
\t// completing DetourFromBeat ("B12") opens Trials 2-3
\t// (flag trials_2_3_open) and hands to DetourChapter
\t// ("6b") on DetourMap ("L_Trial2_Riverside1978").
\t// NAME_None / empty for Trials 2-7, which have a single
\t// return each.
\tFName DetourChapter;
\tFName DetourMap;
\tFName DetourFromBeat;

\t// The shift beat (one per trial — B11 for Trial 1,
\t// T2B.11 / T3B.10 / T4B.6 / T5B.6 / T6B.6 / T7B.6) and
\t// its live ripple (from -> to), the seconds the wave
\t// takes, and the headache it costs (timeline_runtime.py
\t// RIPPLE_SECONDS / RIPPLE_HEADACHE — 12 s / +25 for
\t// Trials 2-7; Trial 1's shift is 11 s, T1_SHIFT_FRAMES
\t// / FPS). The timeline move itself is the time-travel
\t// manager's job, never this director's; the shift beat
\t// only tells level code what to drive.
\tFName ShiftBeatId;
\tETimelineState ShiftFrom = ETimelineState::Invalid;
\tETimelineState ShiftTo = ETimelineState::Invalid;
\tfloat ShiftSeconds = 0.0f;
\tfloat ShiftHeadacheCost = 25.0f;

\t// The trial's difficulty note.
\tFEchoTrialDifficulty Difficulty;

\t// The beat chain, in order (trial1_beats.py /
\t// trials_beats.py BEATS). The shift beat sits mid-chain
\t// — the reflection beats come after it — and the last
\t// beat is the close (B12a, T2B.12j, T3B.12j, T4B.7i,
\t// T5B.7i, T6B.7i, T7B.7i). When it is marked complete,
\t// the trial is done.
\tTArray<FEchoTrialBeatSpec> Beats;

\t// The trial's first beat ("B01" for Trial 1, "T2B.1"
\t// for Trial 2), or NAME_None when the trial has no beats
\t// (never for the 7).
\tFName GetArrivalBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
\t}

\t// The trial's last beat (the close), or NAME_None.
\tFName GetCompletionBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
\t}

\t// One beat of this trial, or nullptr when the id is not
\t// in this trial's chain.
\tconst FEchoTrialBeatSpec* FindBeat(FName BeatId) const
\t{
\t\tfor (const FEchoTrialBeatSpec& Beat : Beats)
\t\t{
\t\t\tif (Beat.BeatId == BeatId)
\t\t\t{
\t\t\t\treturn &Beat;
\t\t\t}
\t\t}
\t\treturn nullptr;
\t}
};

// Static access to the generated trials table.
struct FEchoTrialsData
{
\t// All 7 trials, keyed by trial id.
\tstatic const TMap<FName, FEchoTrialSpec>& GetTrials();

\t// Trial ids in trials_difficulty.py TRIALS order
\t// (T1..T7). The director's resume walk and the HUD
\t// progress list use this order, never alphabetical.
\tstatic const TArray<FName>& GetTrialOrder();

\t// One trial spec, or nullptr when the id is unknown.
\tstatic const FEchoTrialSpec* FindTrial(FName TrialId);

\t// The trial a beat belongs to, or nullptr when no
\t// trial's chain holds that beat id.
\tstatic const FEchoTrialSpec* FindTrialForBeat(FName BeatId);

\t// The chapter id for a trial ("6" for T1, "6b" for T2),
\t// or NAME_None for an unknown trial.
\tstatic FName GetChapterForTrial(FName TrialId);

\t// The trial id for a chapter, or NAME_None for an unknown
\t// chapter.
\tstatic FName GetTrialForChapter(FName ChapterId);

\t// True when BeatId counts toward TrialId's live progress
\t// (save_convert.py derive_trial_progress): Trial 1
\t// counts only the base beats (^B\\\\d{2}$ — B01..B12;
\t// the suffixed beats B01a / B12a do NOT count), Trials
\t// 2-7 count every beat with their prefix (^TnB\\\\.).
\tstatic bool IsBeatOfTrial(FName TrialId, FName BeatId);

\t// All 68 trial choice effects, in (beat, tag) order.
\tstatic const TArray<FEchoTrialChoiceEffect>& GetChoiceEffects();

\t// One choice effect, or nullptr when the (beat, tag) pair
\t// has none (an unknown tag, or a tone-only beat like
\t// T4B.4, which has no CHOICE_EFFECTS entries at all).
\tstatic const FEchoTrialChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

\t// The choice tags for a beat, in table order
\t// ("save_child", "save_building" for T2B.6). Empty for a
\t// beat with no choices.
\tstatic TArray<FName> GetChoiceTags(FName BeatId);

\t// All 8 trial fail states, in beat-id order.
\tstatic const TArray<FEchoTrialFailState>& GetFailStates();

\t// One fail state, or nullptr when the beat has none
\t// (only the eight deepening-6 gameplay beats do).
\tstatic const FEchoTrialFailState* FindFailState(FName BeatId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoTrialSpec> BuildTrials();
\tstatic TArray<FEchoTrialChoiceEffect> BuildChoiceEffects();
\tstatic TArray<FEchoTrialFailState> BuildFailStates();
};
"""

    lines = []
    lines.append("// Trials data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_trials_data.py")
    lines.append("// Mirrors the Python directors: %d trials, %d beats, %d choice effects, %d fail states"
                 % (len(trials), total_beats, len(choice_effects), len(fail_states)))
    lines.append("// (trial1_beats.py BEATS / TRIGGERS / DIALOGUE,")
    lines.append("// trials_beats.py CHAPTERS / BEATS / TRIGGERS /")
    lines.append("// DIALOGUE / CHECKLIST / FAIL_STATES / RETURN_TO,")
    lines.append("// dialogue.py CHOICE_EFFECTS after deepen/deepen3/")
    lines.append("// deepen4.register(), trials_difficulty.py")
    lines.append("// DIFFICULTY, game_state.py CHAPTER_MAP + handoffs).")
    lines.append("")
    lines.append('#include "EchoTrialsData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoTrialSpec>& FEchoTrialsData::GetTrials()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoTrialSpec> Trials = BuildTrials();")
    lines.append("\treturn Trials;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoTrialsData::GetTrialOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for trial in ("T1", "T2", "T3", "T4", "T5", "T6", "T7"):
        lines.append('\t\tFName(TEXT("%s")),' % trial)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoTrialSpec* FEchoTrialsData::FindTrial(FName TrialId)")
    lines.append("{")
    lines.append("\treturn GetTrials().Find(TrialId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoTrialSpec* FEchoTrialsData::FindTrialForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoTrialSpec>& Pair : GetTrials())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.FindBeat(BeatId))")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Pair.Value;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoTrialsData::GetChapterForTrial(FName TrialId)")
    lines.append("{")
    lines.append("\tconst FEchoTrialSpec* Spec = FindTrial(TrialId);")
    lines.append("\treturn Spec ? Spec->ChapterId : NAME_None;")
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoTrialsData::GetTrialForChapter(FName ChapterId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoTrialSpec>& Pair : GetTrials())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.ChapterId == ChapterId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn Pair.Key;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn NAME_None;")
    lines.append("}")
    lines.append("")
    lines.append("bool FEchoTrialsData::IsBeatOfTrial(FName TrialId, FName BeatId)")
    lines.append("{")
    lines.append("\tconst FString Trial = TrialId.ToString();")
    lines.append("\tconst FString Beat = BeatId.ToString();")
    lines.append("\tif (Trial == TEXT(\"T1\"))")
    lines.append("\t{")
    lines.append("\t\t// save_convert.py TRIAL_PREFIXES: ^B\\d{2}$ —")
    lines.append("\t\t// B01..B12 only. The suffixed beats (B01a,")
    lines.append("\t\t// B12a) do NOT count toward Trial 1 progress.")
    lines.append("\t\treturn Beat.Len() == 3 && Beat.StartsWith(TEXT(\"B\"))")
    lines.append("\t\t\t&& FChar::IsDigit(Beat[1]) && FChar::IsDigit(Beat[2]);")
    lines.append("\t}")
    lines.append("\t// T2..T7: ^TnB\\. — every beat of the trial counts.")
    lines.append("\treturn Beat.StartsWith(Trial + TEXT(\"B.\"));")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoTrialChoiceEffect>& FEchoTrialsData::GetChoiceEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoTrialChoiceEffect> Effects = BuildChoiceEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoTrialChoiceEffect* FEchoTrialsData::FindChoiceEffect(FName BeatId, FName Tag)")
    lines.append("{")
    lines.append("\tfor (const FEchoTrialChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId && Effect.Tag == Tag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoTrialsData::GetChoiceTags(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FName> Tags;")
    lines.append("\tfor (const FEchoTrialChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tTags.Add(Effect.Tag);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Tags;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoTrialFailState>& FEchoTrialsData::GetFailStates()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoTrialFailState> States = BuildFailStates();")
    lines.append("\treturn States;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoTrialFailState* FEchoTrialsData::FindFailState(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoTrialFailState& State : GetFailStates())")
    lines.append("\t{")
    lines.append("\t\tif (State.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &State;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    def state_enum(state):
        return "ETimelineState::%s" % state

    lines.append("TMap<FName, FEchoTrialSpec> FEchoTrialsData::BuildTrials()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoTrialSpec> Trials;")
    for trial in ("T1", "T2", "T3", "T4", "T5", "T6", "T7"):
        spec = trials[trial]
        lines.append("\t{")
        lines.append("\t\tFEchoTrialSpec Trial;")
        lines.append('\t\tTrial.TrialId = FName(TEXT("%s"));' % trial)
        lines.append('\t\tTrial.ChapterId = FName(TEXT("%s"));' % spec["chapter"])
        lines.append('\t\tTrial.Name = FString(TEXT("%s"));' % cpp_escape(spec["name"]))
        lines.append('\t\tTrial.Map = FName(TEXT("%s"));' % spec["map"])
        lines.append('\t\tTrial.EntryState = %s;' % state_enum(spec["entry"]))
        lines.append('\t\tTrial.PlayAs = FString(TEXT("%s"));' % cpp_escape(spec["who"]))
        lines.append('\t\tTrial.ReturnChapter = FName(TEXT("%s"));' % spec["return_chapter"])
        lines.append('\t\tTrial.ReturnMap = FName(TEXT("%s"));' % spec["return_map"])
        lines.append('\t\tTrial.ReturnState = %s;' % state_enum(spec["return_state"]))
        if spec["open_flag"]:
            lines.append('\t\tTrial.OpenFlag = FName(TEXT("%s"));' % spec["open_flag"])
        else:
            lines.append("\t\tTrial.OpenFlag = NAME_None;")
        lines.append('\t\tTrial.CompleteFlag = FName(TEXT("%s"));' % spec["complete_flag"])
        for _flag in spec["extra_flags"]:
            lines.append('\t\tTrial.ExtraCompleteFlags.Add(FName(TEXT("%s")));' % _flag)
        if spec["detour_chapter"]:
            lines.append('\t\tTrial.DetourChapter = FName(TEXT("%s"));' % spec["detour_chapter"])
            lines.append('\t\tTrial.DetourMap = FName(TEXT("%s"));' % spec["detour_map"])
            lines.append('\t\tTrial.DetourFromBeat = FName(TEXT("%s"));' % spec["detour_from_beat"])
        else:
            lines.append("\t\tTrial.DetourChapter = NAME_None;")
            lines.append("\t\tTrial.DetourMap = NAME_None;")
            lines.append("\t\tTrial.DetourFromBeat = NAME_None;")
        lines.append('\t\tTrial.ShiftBeatId = FName(TEXT("%s"));' % spec["shift_beat"])
        lines.append('\t\tTrial.ShiftFrom = %s;' % state_enum(spec["shift_from"]))
        lines.append('\t\tTrial.ShiftTo = %s;' % state_enum(spec["shift_to"]))
        lines.append('\t\tTrial.ShiftSeconds = %sf;' % cpp_num(spec["shift_seconds"]))
        lines.append('\t\tTrial.ShiftHeadacheCost = %sf;' % cpp_num(spec["shift_headache"]))
        _diff = spec["difficulty"]
        lines.append('\t\tTrial.Difficulty.HardPart = FString(TEXT("%s"));' % cpp_escape(_diff["hard_part"]))
        lines.append('\t\tTrial.Difficulty.Skill = FString(TEXT("%s"));' % cpp_escape(_diff["skill"]))
        lines.append('\t\tTrial.Difficulty.RetryFrom = FName(TEXT("%s"));' % _diff["retry_from"])
        lines.append('\t\tTrial.Difficulty.WorstCaseResume = FName(TEXT("%s"));' % _diff["worst_case_resume"])
        lines.append('\t\tTrial.Difficulty.RetryCost = FString(TEXT("%s"));' % cpp_escape(_diff["retry_cost"]))
        for beat in spec["beats"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoTrialBeatSpec Beat;")
            lines.append('\t\t\tBeat.BeatId = FName(TEXT("%s"));' % cpp_escape(beat["id"]))
            lines.append('\t\t\tBeat.TrialId = FName(TEXT("%s"));' % trial)
            lines.append('\t\t\tBeat.ChapterId = FName(TEXT("%s"));' % spec["chapter"])
            lines.append('\t\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(beat["name"]))
            lines.append('\t\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
            lines.append('\t\t\tBeat.Trigger = FName(TEXT("%s"));' % cpp_escape(beat["trigger"]))
            lines.append('\t\t\tBeat.Mechanic = FString(TEXT("%s"));' % cpp_escape(beat["mechanic"]))
            lines.append('\t\t\tBeat.OnStart = FString(TEXT("%s"));' % cpp_escape(beat["on_start"]))
            lines.append('\t\t\tBeat.OnDone = FString(TEXT("%s"));' % cpp_escape(beat["on_done"]))
            lines.append('\t\t\tBeat.ScriptRef = FString(TEXT("%s"));' % cpp_escape(beat["script"]))
            _x, _y, _z, _yaw = beat["checkpoint"]
            lines.append('\t\t\tBeat.CheckpointLocation = FVector(%s, %s, %s);'
                         % (cpp_num(_x), cpp_num(_y), cpp_num(_z)))
            lines.append('\t\t\tBeat.CheckpointYaw = %sf;' % cpp_num(_yaw))
            for _flag in beat["reads_flags"]:
                lines.append('\t\t\tBeat.ReadsFlags.Add(FName(TEXT("%s")));' % _flag)
            for _tid, _label in beat["checklist"]:
                lines.append('\t\t\tBeat.ChecklistTriggers.Add(FName(TEXT("%s")));' % _tid)
                lines.append('\t\t\tBeat.ChecklistLabels.Add(FString(TEXT("%s")));' % cpp_escape(_label))
            lines.append("\t\t\tTrial.Beats.Add(Beat);")
            lines.append("\t\t}")
        lines.append("\t\tTrials.Add(Trial.TrialId, Trial);")
        lines.append("\t}")
    lines.append("\treturn Trials;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoTrialChoiceEffect> FEchoTrialsData::BuildChoiceEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoTrialChoiceEffect> Effects;")
    for fx in choice_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoTrialChoiceEffect Choice;")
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
    lines.append("TArray<FEchoTrialFailState> FEchoTrialsData::BuildFailStates()")
    lines.append("{")
    lines.append("\tTArray<FEchoTrialFailState> States;")
    for fs in fail_states:
        lines.append("\t{")
        lines.append("\t\tFEchoTrialFailState State;")
        lines.append('\t\tState.BeatId = FName(TEXT("%s"));' % fs["beat"])
        lines.append('\t\tState.Fail = FString(TEXT("%s"));' % cpp_escape(fs["fail"]))
        lines.append('\t\tState.RetryFrom = FName(TEXT("%s"));' % fs["retry_from"])
        lines.append('\t\tState.Consequence = FString(TEXT("%s"));' % cpp_escape(fs["consequence"]))
        lines.append('\t\tState.HeadacheCost = %sf;' % cpp_num(fs["headache"]))
        lines.append("\t\tStates.Add(State);")
        lines.append("\t}")
    lines.append("\treturn States;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoTrialsData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoTrialsData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    # The runtime writes a different T4-T7 completion flag than
    # the handoff methods do (trials_runtime._advance_chapter
    # records "trial_t4_complete"; game_state.
    # handoff_trial4_to_11b records "trial4_complete", which is
    # what echo_validate checks). The C++ mirrors the handoff
    # form, and Docs/cpp-trials-director.md flags the
    # discrepancy — say so here too, so a regeneration does not
    # silently re-open it.
    _runtime = open(os.path.join(KIT, "echo_kit", "trials_runtime.py"),
                    encoding="utf-8").read()
    if '"trial_%s_complete" % cur.lower()' in _runtime:
        print("gen_trials_data: NOTE — trials_runtime.py still writes "
              "trial_tN_complete (handoff form is trialN_complete); "
              "the C++ table uses the handoff form, see "
              "Docs/cpp-trials-director.md")
    print("gen_trials_data: wrote %s and %s (%d trials, %d beats, %d choice effects, %d fail states)"
          % (header_path, source_path, len(trials), total_beats,
             len(choice_effects), len(fail_states)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
