"""ECHO vertical slice — the first ~30 minutes, playable end to end.

The slice is the one path Hunter plays first on his laptop: gala ->
robbery -> funeral -> lab -> Trial 1 start -> Trial 1 snap-back. It is
53 beats, 33 intro + 20 Trial 1, across 6 maps, and it is the only part
of the campaign that is meant to be judged as a demo before anything
else is built.

    python3 -m echo_kit.vertical_slice   # dry-run the walk, print the summary

Rules, same as every other tranche:
  - This module REFERENCES beats, it never duplicates them. Every beat
    id in SLICE_BEATS comes from intro_beats.BEATS or
    trial1_beats.BEATS, in order. If a beat is renamed or cut upstream,
    validate_slice() fails here first.
  - walk_slice() is a pure logic simulation: it runs the dialogue
    sessions, the six deduction puzzles, the S04 handoff, the B11
    snap-back and the B12a close against a fresh GameState, with no
    disk writes (no save_shared — the real directors still own saving).
    It proves the path is walkable in data. It is NOT a playtest: no
    Unreal Editor runs on this VM, no PIE, no in-engine screenshot.
  - The slice ends at B12a (chapter 7, S1, trial1_complete). The hub
    is deliberately NOT in the slice: after B12a the player loads
    L_Hub_Lakemont, which is a separate playtest (see qa-playtest.md).

Gaps this slice found and fixed (see COOPER_BUILD_NOTES.md §24):
  GAP-1: the intro director ENDED the whole intro at the end of the
    gala. _complete() skipped every beat whose map was not the current
    map, so after P05 it walked past all home / funeral / killers /
    lab beats and printed INTRO COMPLETE. The director now WAITS
    (STATE["waiting"]) and resumes on the next map when the player
    loads it.
  GAP-2: Trial 1's B11 snap-back advanced the timeline S0 -> S1 but
    never added the +25 headache the ripple contract (and QA case
    T1-11) promises. trial1_runtime._tick_shift now calls
    gs.add_headache(TR.RIPPLE_HEADACHE), mirroring
    timeline_runtime.begin_ripple().
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import deepen as DP
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import intro_beats as IB
from echo_kit import puzzles as PZ
from echo_kit import timeline_runtime as TR
from echo_kit import trial1_beats as TB

# -- the path ---------------------------------------------------------------
# Intro beats, then Trial 1 beats, in play order. No beat is duplicated
# anywhere else in this file: SEGMENTS below slices this list.
SLICE_BEATS = [b["id"] for b in IB.BEATS] + [b["id"] for b in TB.BEATS]

PLAY_MAPS = ["L_Prologue_Gala", "L_Intro_RiversHome", "L_Intro_Funeral",
             "L_Intro_KillersHouse", "L_Intro_Lab", "L_Trial1_Riverside2008"]

# Build order on the laptop. One command builds the whole slice:
#   ECHO_STAGES=slice python echo_build_all.py
# (main.py expands "slice" to intro_level + trial1; the gala is built by
# the "all" stage and already exists in the project.)
BUILD_STAGES = ["gala (all)", "intro_level", "trial1"]

# -- segments ----------------------------------------------------------------
# est_minutes is a brisk first-play pace (a player who reads everything
# and explores will take ~35-40 minutes; the slice is "the first 30
# minutes" at the pace a demo is judged at, not a speedrun).
SEGMENTS = [
    {"id": "gala", "title": "The Unveiling (ch. P)", "map": "L_Prologue_Gala",
     "beats": ["P01", "P01a", "P02", "P02a", "P03", "P04", "P05"],
     "est_minutes": 4,
     "judge": "Does the gala feel like a real event — crowd, applause, "
              "the Echo reveal — or a grey room with a car in it? "
              "P02 is the first timed choice (10 s): does the default "
              "pick feel fair when the timer expires?",
     "cut": "No press-conference Q&A beyond the pit; no backstage free roam."},
    {"id": "ride_home", "title": "The Ride Home (ch. 1)", "map": "L_Intro_RiversHome",
     "beats": ["I01", "I01a", "I02", "I02a", "I03"],
     "est_minutes": 4,
     "judge": "The limo ride and the driver's warning (I01a) set the "
              "dread. I03 is a scripted loss — Isabella's death is a "
              "fixed point, no choice is offered. Does that land as "
              "story, or does it feel like the game took the controls away?",
     "cut": "No driving: A01 is a walk fallback until BP_RiversCar exists."},
    {"id": "rain", "title": "The Funeral and the Board (ch. 2)",
     "map": "L_Intro_Funeral",
     "beats": ["R01", "R01a", "R02", "R02a", "R03", "R03a"],
     "est_minutes": 5,
     "judge": "The rainy funeral (11 AM, LS_Intro_Funeral) and the "
              "investigation board (R03, link 3 CCTV stills to suspects). "
              "Is the board readable, and do wrong links teach rather "
              "than punish?",
     "cut": "The funeral cinematic is a Draft MRQ render, not a real-time cutscene."},
    {"id": "algorithm", "title": "The Algorithm (ch. 3)", "map": "L_Intro_KillersHouse",
     "beats": ["A01", "A02", "A02a", "A03", "A04"],
     "est_minutes": 4,
     "judge": "The night drive (walk fallback — see 'cut') and the "
              "killers' house. Does the player understand what Rivers is "
              "becoming before he does it?",
     "cut": "A01 driving is scaffolded only: no WheeledVehicle asset, "
              "no BP_RiversCar. The director says so in game."},
    {"id": "paper", "title": "Paper (ch. 4)", "map": "L_Intro_RiversHome",
     "beats": ["T01", "T02", "T02a", "T03", "T03a"],
     "est_minutes": 4,
     "judge": "The formula puzzle (T02, place 3 equations in order) and "
              "the Witmore conversation (T03, timed 15 s). Is the puzzle "
              "solvable from the whiteboard alone, without the hint?",
     "cut": "Harvard / Witmore is a dialogue room, not a campus map."},
    {"id": "project_isabella", "title": "Project Isabella (ch. 5)", "map": "L_Intro_Lab",
     "beats": ["S01", "S01a", "S02", "S03", "S04"],
     "est_minutes": 4,
     "judge": "Building the lab and picking the test target (S03, one "
              "file is right). S04 is the portal: does the handoff to "
              "Trial 1 feel like stepping through, and does the shared "
              "save survive the map load?",
     "cut": "No lab free-roam beyond the build beats; the portal is a "
              "single walk-in trigger, not a puzzle."},
    {"id": "trial1_arrival", "title": "Trial 1 — Arrival (ch. 6)",
     "map": "L_Trial1_Riverside2008",
     "beats": ["B01", "B01a", "B02", "B02a", "B03", "B03a", "B04", "B04a",
               "B05", "B05a"],
     "est_minutes": 3,
     "judge": "2008 Riverside at night: the El overhead, the beat cop "
              "(B03a, nod or look away — the Lucky Star reads the flag), "
              "the boy waving (B04a). Does the street feel lived-in, or "
              "like a corridor?",
     "cut": "T1_LOOK is 'night'; the script says 11 AM. Hunter's call, "
              "not a playtest fix (QA case T1-13)."},
    {"id": "trial1_apartment", "title": "Trial 1 — The Apartment (ch. 6)",
     "map": "L_Trial1_Riverside2008",
     "beats": ["B06", "B07", "B07a", "B08", "B08a", "B09", "B10"],
     "est_minutes": 3,
     "judge": "Lockpick (B06, hold 3 s), the stairwell (B07a, no running), "
              "the photograph deduction (B08a, link 3 kept objects), then "
              "the two staged beats: B09 Tyler slips in, one suppressed "
              "shot, 'CLEAR.'; B10 John opens the gas, match, candle. "
              "Do the staged beats read as a plan, not a cutscene?",
     "cut": "B09/B10 are staged NPC actions, not player combat — there "
              "is no weapon Blueprint yet."},
    {"id": "trial1_snapback", "title": "Trial 1 — Snap-back (ch. 6 -> 7)",
     "map": "L_Trial1_Riverside2008",
     "beats": ["B11", "B12", "B12a"],
     "est_minutes": 2,
     "judge": "B11 is the whole game in one beat: the snap-back, the "
              "ripple log, headache +25, S0 -> S1. B12 walks to the "
              "Lucky Star and B12a reads the changed front page. Does "
              "the player FEEL the world change, or only read about it?",
     "cut": "The ripple is a material-parameter wave + log lines, not a "
              "rebuilt street: the S1 street is the same greybox with "
              "different props / front page (state_diffs)."},
]

# What is intentionally NOT in the slice (judge the slice without these).
CUT = [
    "Hub / L_Hub_Lakemont and all 32 hub quests (playtest after the slice).",
    "Trials 2-7, Josh arc, anchors, historic quests, rescue anchors, Rivers interludes.",
    "Side labs and FAR missions beyond what the slice teaches.",
    "Voice acting: VO is placeholders only (134 beats scripted, nothing recorded).",
    "A01 / getaway driving: walk fallback until BP_RiversCar / BP_GetawayCar exist.",
    "Real NPC faces: mannequin placeholders with tags, no MetaHumans.",
    "Real brands: fictional only (Lakemont Ledger, Lucky Star Deli) — the "
    "mockups' Budweiser / Chicago Tribune signage must not ship.",
    "GTA / RDR-style HUD: the slice uses the original torn-paper HUD only.",
]

# QA case ids in Docs/qa-playtest.md that belong to the slice.
QA_CASES = ["VS-%02d" % n for n in range(1, 13)]


def _beat_source(beat_id):
    """(source, beat dict): source is 'intro' or 'trial1'."""
    b = IB.beat(beat_id)
    if b is not None:
        return "intro", b
    b = TB.beat(beat_id)
    if b is not None:
        return "trial1", b
    return None, None


def _beat_map(source, beat):
    """A beat's map. Trial 1 beats carry no 'map' key — the whole
    chapter is one map (L_Trial1_Riverside2008)."""
    if source == "trial1":
        return "L_Trial1_Riverside2008"
    return beat["map"]


def _solve_puzzle(beat_id):
    """Solve one slice puzzle from its dataset. Returns the session (done)."""
    session = PZ.open_session(beat_id)
    kind = session.kind
    if kind == "link":
        items, _options = PZ.LINK_DATASETS[beat_id]
        for still_id, (_label, correct) in items.items():
            ok, _msg = session.link(still_id, correct)
            assert ok, "slice puzzle %s: link %s -> %s rejected" % (beat_id, still_id, correct)
    elif kind == "order":
        items = PZ.ORDER_DATASETS[beat_id]
        for i in range(1, len(items) + 1):
            ok, _msg = session.place(i)
            assert ok, "slice puzzle %s: place(%d) rejected" % (beat_id, i)
    elif kind == "pick":
        items = PZ.PICK_DATASETS[beat_id]
        for fid, (_label, correct) in items.items():
            if correct:
                ok, _msg = session.pick(fid)
                assert ok, "slice puzzle %s: pick %s rejected" % (beat_id, fid)
                break
    else:
        raise ValueError("slice puzzle %s has unknown kind %r" % (beat_id, kind))
    assert session.done, "slice puzzle %s did not finish" % beat_id
    return session


def walk_slice(choices=None, gs=None):
    """Walk the whole slice in data, in order, on a fresh GameState.

    `choices`: optional {beat_id: tag or 1-based index} — the picks to
    make at the 12 dialogue beats. Default is the first option at every
    beat (the same default the timed beats fall back to).

    Mirrors what the two directors do, beat for beat:
      - dialogue beats: open a ChoiceSession, pick, record via
        dialogue.record_choice (completes the beat, applies the flag).
      - puzzle beats (R03, R03a, T02, T02a, S03, B08a): solve from the dataset.
      - S04: handoff_intro_to_trial1() (chapter 6, intro_complete).
      - B11: complete + advance_timeline("S1") + headache +25.
      - B12a: complete + chapter 7 + trial1_complete.
      - everything else: complete_beat.
    No disk writes: the real directors own save_shared().
    Returns a summary dict.
    """
    choices = choices or {}
    gs = gs if gs is not None else GS.GameState()
    DP.register()  # B08a's dataset lives in deepen.py (see validate_slice)
    assert gs.chapter == "P" and gs.timeline_sid == "S0", \
        "walk_slice needs a fresh save (chapter P, S0), got %s / %s" % (gs.chapter, gs.timeline_sid)
    summary = {"beats": [], "maps": [], "chapters": ["P"],
               "dialogue_picks": {}, "puzzles_solved": [],
               "flags": set(), "headache": 0.0}
    for beat_id in SLICE_BEATS:
        source, beat = _beat_source(beat_id)
        assert beat is not None, "slice beat %s has no data" % beat_id
        # Every slice beat needs a trigger the director can stand on.
        triggers = IB.TRIGGERS if source == "intro" else TB.TRIGGERS
        assert beat["trigger"] in triggers, \
            "slice beat %s trigger %s is missing" % (beat_id, beat["trigger"])
        if _beat_map(source, beat) not in summary["maps"]:
            summary["maps"].append(_beat_map(source, beat))
        dialogue = (IB.DIALOGUE if source == "intro" else TB.DIALOGUE).get(beat_id)
        if dialogue is not None:
            order = "text_response_tag" if source == "intro" else "tag_text_response"
            session = DLG.open_session(beat_id, dialogue, order)
            which = choices.get(beat_id, 1)
            picked = session.pick(which)
            effect = DLG.record_choice(gs, beat_id, picked)
            summary["dialogue_picks"][beat_id] = picked["tag"]
            if effect.get("flag"):
                summary["flags"].add(effect["flag"])
        elif beat_id in PZ.PUZZLES:
            _solve_puzzle(beat_id)
            gs.complete_beat(beat_id)
            summary["puzzles_solved"].append(beat_id)
        elif beat_id == "S04":
            next_map = gs.handoff_intro_to_trial1()
            assert next_map == "L_Trial1_Riverside2008", \
                "S04 handoff goes to %s, expected L_Trial1_Riverside2008" % next_map
        elif beat_id == "B11":
            gs.complete_beat("B11")
            plan = gs.advance_timeline("S1")
            assert plan, "B11 advance_timeline returned no ripple plan"
            gs.add_headache(TR.RIPPLE_HEADACHE)
        elif beat_id == "B12a":
            gs.complete_beat("B12a")
            gs.set_chapter("7")
            gs.flags.add("trial1_complete")
        else:
            gs.complete_beat(beat_id)
        summary["beats"].append(beat_id)
        if gs.chapter not in summary["chapters"]:
            summary["chapters"].append(gs.chapter)
    summary["flags"] = sorted(set(summary["flags"]) | set(gs.flags))
    summary["headache"] = gs.headache
    summary["timeline_sid"] = gs.timeline_sid
    summary["chapter"] = gs.chapter
    summary["completed"] = sorted(gs.completed_beats)
    return summary


def summary_lines(summary):
    """Printable lines for the walk (used by __main__ and the validator)."""
    lines = ["VERTICAL SLICE: %d beats, %d maps, chapters %s, %s -> %s" % (
        len(summary["beats"]), len(summary["maps"]),
        " / ".join(summary["chapters"]), "P", summary["chapter"]),
             "  maps, in play order: %s" % " -> ".join(summary["maps"]),
             "  dialogue picks (%d): %s" % (
                 len(summary["dialogue_picks"]),
                 ", ".join("%s=%s" % kv for kv in sorted(summary["dialogue_picks"].items()))),
             "  puzzles solved (%d): %s" % (len(summary["puzzles_solved"]),
                                            ", ".join(summary["puzzles_solved"])),
             "  end state: chapter %s, timeline %s, headache %.0f, flags %s" % (
                 summary["chapter"], summary["timeline_sid"], summary["headache"],
                 ", ".join(summary["flags"])),
             "  segments: %s" % ", ".join(
                 "%s (%d beats, ~%d min)" % (s["id"], len(s["beats"]), s["est_minutes"])
                 for s in SEGMENTS)]
    return lines


def validate_slice():
    """Offline checks for the slice. Returns a list of error strings."""
    # The B08a puzzle dataset lives in deepen.py and is only registered
    # when DP.register() runs (echo_validate does this in main(); the
    # directors do it at import). Register here so the module also works
    # standalone. Idempotent — re-registering the same keys is a no-op.
    DP.register()
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    # 1. The slice is exactly the intro beats + the Trial 1 beats, in order.
    want = [b["id"] for b in IB.BEATS] + [b["id"] for b in TB.BEATS]
    check(SLICE_BEATS == want, "SLICE_BEATS is not intro + trial1 in order")
    check(len(SLICE_BEATS) == 53, "slice is %d beats, expected 53" % len(SLICE_BEATS))
    check(len(set(SLICE_BEATS)) == len(SLICE_BEATS), "slice has duplicate beat ids")

    # 2. Every slice beat has a trigger, a map on the play path, and its
    #    dialogue / puzzle data if it is a dialogue / puzzle beat.
    for beat_id in SLICE_BEATS:
        source, beat = _beat_source(beat_id)
        if not check(beat is not None, "slice beat %s has no data" % beat_id):
            continue
        triggers = IB.TRIGGERS if source == "intro" else TB.TRIGGERS
        check(beat["trigger"] in triggers,
              "slice beat %s trigger %s is missing" % (beat_id, beat["trigger"]))
        check(_beat_map(source, beat) in PLAY_MAPS,
              "slice beat %s map %s is not on the slice play path"
              % (beat_id, _beat_map(source, beat)))
        dialogue = (IB.DIALOGUE if source == "intro" else TB.DIALOGUE).get(beat_id)
        if beat.get("mechanic", "").startswith("dialogue"):
            check(dialogue is not None,
                  "slice beat %s looks like dialogue but has no DIALOGUE entry" % beat_id)
        if beat_id in PZ.PUZZLES:
            check(beat_id in ("R03", "R03a", "T02", "T02a", "S03", "B08a"),
                  "slice puzzle %s is not one of the six slice puzzles" % beat_id)

    # 3. Segments cover the slice exactly once, in order, with sane times.
    flat = [b for s in SEGMENTS for b in s["beats"]]
    check(flat == SLICE_BEATS, "segments do not cover the slice exactly once, in order")
    total_min = sum(s["est_minutes"] for s in SEGMENTS)
    check(25 <= total_min <= 45,
          "slice estimate is %d minutes, expected 25-45" % total_min)
    for s in SEGMENTS:
        check(s["map"] in PLAY_MAPS,
              "segment %s map %s is not on the slice play path" % (s["id"], s["map"]))
        check(s["beats"], "segment %s has no beats" % s["id"])

    # 4. The handoff chain exists: S04 -> Trial 1, B11 -> S1, B12a -> ch. 7.
    check(hasattr(GS.GameState, "handoff_intro_to_trial1"),
          "GameState has no handoff_intro_to_trial1 (S04)")
    check(hasattr(GS.GameState, "handoff_trial1_to_s1"),
          "GameState has no handoff_trial1_to_s1 (B11)")
    check(GS.INTRO_TO_TRIAL1.get("to_map") == "L_Trial1_Riverside2008",
          "INTRO_TO_TRIAL1 goes to %s" % GS.INTRO_TO_TRIAL1.get("to_map"))

    # 5. The build path exists: main.py expands "slice", and the editor
    #    checklist lists it, so ECHO_STAGES=slice is a real command.
    main_path = os.path.join(os.path.dirname(_HERE), "echo_kit", "main.py")
    try:
        with open(main_path) as fh:
            main_src = fh.read()
        check('"slice" in want' in main_src,
              "main.py does not expand a 'slice' stage")
        # The slice expansion must come BEFORE the trial1 expansion in
        # run(): if it comes after, "trial1" never expands into its four
        # sub-stages and ECHO_STAGES=slice builds intro only (caught by
        # mock_run.py slice, Nov 21).
        check(main_src.index('"slice" in want') < main_src.index('"trial1" in want'),
              "main.py expands 'slice' after 'trial1' — slice would build intro only")
    except OSError as exc:
        errors.append("cannot read main.py: %s" % exc)
    try:
        from echo_kit import editor_tools as ET
        check(any(s[0] == "slice" for s in ET.STAGES),
              "editor_tools.STAGES has no 'slice' entry")
        check(any(step[0] == "build slice" for step in ET.checklist()),
              "editor_tools.checklist() has no 'build slice' step")
    except ImportError as exc:
        errors.append("cannot import editor_tools: %s" % exc)

    # 6. The slice QA cases exist in Docs/qa-playtest.md.
    qa_path = os.path.join(os.path.dirname(_HERE), "..", "..", "Docs", "qa-playtest.md")
    try:
        with open(qa_path) as fh:
            qa_src = fh.read()
        for case in QA_CASES:
            check(case in qa_src, "qa-playtest.md is missing slice case %s" % case)
    except OSError as exc:
        errors.append("cannot read qa-playtest.md: %s" % exc)

    # 7. The walk itself: fresh save -> 53 beats -> chapter 7, S1,
    #    headache +25, both handoff flags set, all dialogue + puzzles done.
    try:
        summary = walk_slice()
        check(len(summary["beats"]) == 53,
              "walk finished %d beats, expected 53" % len(summary["beats"]))
        check(summary["chapter"] == "7",
              "walk ends at chapter %s, expected 7" % summary["chapter"])
        check(summary["timeline_sid"] == "S1",
              "walk ends at timeline %s, expected S1" % summary["timeline_sid"])
        check(summary["headache"] == TR.RIPPLE_HEADACHE,
              "walk ends with headache %.0f, expected %.0f (B11 snap-back)"
              % (summary["headache"], TR.RIPPLE_HEADACHE))
        check("intro_complete" in summary["flags"],
              "walk is missing the intro_complete flag (S04)")
        check("trial1_complete" in summary["flags"],
              "walk is missing the trial1_complete flag (B12a)")
        check(len(summary["dialogue_picks"]) == 12,
              "walk made %d dialogue picks, expected 12" % len(summary["dialogue_picks"]))
        check(summary["puzzles_solved"] == ["R03", "R03a", "T02", "T02a", "S03", "B08a"],
              "walk solved puzzles %s, expected R03/R03a/T02/T02a/S03/B08a"
              % summary["puzzles_solved"])
        check(summary["completed"] == sorted(SLICE_BEATS),
              "walk completed beats do not match SLICE_BEATS")
    except AssertionError as exc:
        errors.append("walk_slice failed: %s" % exc)
    return errors


def main():
    print("== vertical slice: first ~30 minutes ==")
    errors = validate_slice()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    summary = walk_slice()
    for line in summary_lines(summary):
        print(line)
    print("PASSED: 53 beats, 9 segments, walk P/S0 -> ch. 7/S1, headache +25")
    return 0


if __name__ == "__main__":
    sys.exit(main())
