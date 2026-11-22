"""ECHO vertical slice 2 — the Josh arc first hour, playable end to end.

The slice is the second path Hunter plays on his laptop: it starts
where slice 1 ends (chapter 7, S1, headache +25 from the B11
snap-back) and runs ch. 7-11b — Josh wakes up remembering the
original timeline, the Death Squad interludes, recruiting his
friends, the Code Red Convoy, the sewer rehearsal, and the Severed
Line — ending with chapter 12 (FAR recruitment) unlocked, not
played. It is 67 beats across 2 maps, and it is the only part of the
Josh arc that is meant to be judged as a demo before anything else
in the arc is built.

    python3 -m echo_kit.vertical_slice_2   # dry-run the walk, print the summary

Rules, same as slice 1:
  - This module REFERENCES beats, it never duplicates them. Every
    beat id in SLICE2_BEATS comes from josh_beats.BEATS, in order.
    If a beat is renamed or cut upstream, validate_slice2() fails
    here first.
  - walk_slice2() is a pure logic simulation: it runs the dialogue
    sessions, the four textbook / sewer / chalkboard puzzles, the two live
    ripples (J07.5 S1 -> S2, J11B.2 S2 -> S2a) and the J11B.7a close
    against a GameState that starts where slice 1 ends, with no
    disk writes (no save_shared — the real directors still own
    saving). It proves the path is walkable in data. It is NOT a
    playtest: no Unreal Editor runs on this VM, no PIE, no
    in-engine screenshot.
  - The slice ends after J11B.7a with chapter 12 set: the FAR
    recruitment chapter is the next thing Hunter plays, not part of
    this slice. The J11.3 choice (protest now vs FAR first) does
    not fork the slice: picking "protest now" gets Dylan's redirect
    ("We need the F.A.R."), so both options funnel to chapter 12.

Gaps this slice found and fixed (see COOPER_BUILD_NOTES.md §25):
  GAP-3: the Josh director STALLED after the last beat of every
    chapter. _advance_chapter() set STATE["chapter"] to the next
    chapter and STATE["beat"] to None, but never updated
    gs.chapter — so the save still said the OLD chapter, and on the
    next map load _reset() re-activated the old chapter, found all
    its beats done, and advanced into the same stall. Nothing ever
    activated the next chapter, so the director sat idle until the
    player typed D.start_chapter() in the console. It now sets
    gs.chapter and activates the next chapter at once.
  GAP-4: J08.9's mechanic says "headache +25, you collapse (3 s)",
    but a plain "hold" beat adds no headache in the director — only
    "sight" holds do. The collapse was free. _complete() now adds
    the promised +25 (the ripple value).
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import combat_deep as CD
from echo_kit import deepen3 as D3
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import josh_beats as JB
from echo_kit import puzzles as PZ
from echo_kit import state_diffs as SD
from echo_kit import timeline_runtime as TR
from echo_kit.vertical_slice import _solve_puzzle

# -- the path ---------------------------------------------------------------
# Josh beats ch. 7-11b, in play order. No beat is duplicated anywhere
# else in this file: SEGMENTS below slices this list.
SLICE_CHAPTERS = ("7", "8", "9", "9b", "10", "11", "11b")

SLICE2_BEATS = [b["id"] for b in JB.BEATS if b["chapter"] in SLICE_CHAPTERS]

PLAY_MAPS = ["L_Josh_Riverside", "L_Josh_Sewers"]

# Build order on the laptop. One command builds the Josh maps:
#   ECHO_STAGES=slice2 python echo_build_all.py
# (main.py expands "slice2" to josh_level, which builds all 5 Josh
# maps; the slice plays on 2 of them.)
BUILD_STAGES = ["josh_level"]

# -- segments ----------------------------------------------------------------
# est_minutes is a brisk first-play pace (a player who reads everything
# and explores will take ~60-65 minutes; the slice is "the first hour"
# at the pace a demo is judged at, not a speedrun).
SEGMENTS = [
    {"id": "wake", "title": "Wake Up (ch. 7)", "map": "L_Josh_Riverside",
     "beats": ["J07.1", "J07.1a", "J07.2", "J07.2a", "J07.3", "J07.3a", "J07.4", "J07.4a", "J07.5", "J07.5a"],
     "est_minutes": 9,
     "judge": "Josh wakes up remembering a timeline nobody else does — "
              "Dad alive, the photos, the chair. J07.5a is the neighbour at "
              "the ruined school door, knock back or let her pass. J07.1a is the textbook "
              "deduction (link 3 changed things), a warm-up for the "
              "chalkboard in ch. 9. J07.3a is the neighbour on her step, "
              "the first voice that is not his since the reset — lie, or "
              "tell her the truth. J07.5 is the first "
              "LIVE ripple the player walks through (S1 -> S2, 12 s, "
              "+25 headache). Does the street changing around him feel "
              "like the world breaking, or like a lighting change?",
     "cut": "No hub free-roam before the ripple; the hub is a separate playtest."},
    {"id": "squad", "title": "Death Squad Interludes (ch. 8)", "map": "L_Josh_Riverside",
     "beats": ["J08.1", "J08.2", "J08.3", "J08.4", "J08.5", "J08.5a", "J08.6", "J08.6a",
               "J08.7", "J08.8", "J08.9", "J08.9a"],
     "est_minutes": 9,
     "judge": "Played as Unit 14: the breach, the Khan flash (shown, "
              "never played — no input exists), Rivers waiting in the "
              "dark, the ambush that saves Isabella, the collapse back. "
              "Does playing the other side land as dread, or does it "
              "feel like a cutscene with a gun in it? J08.5a is the first "
              "real choice in the squad's skin (tell him what you saw, or stay "
              "cold) and J08.9a is the other timeline held on screen for 3 s, "
              "shown, never played - the present remembers the pick. J08.6a is "
              "the leader, watching Rivers wait — ask what his hands did, or stay silent.",
     "cut": "J08.4 is a Timeline Sight vision only — no choice, no combat, no kill input, ever."},
    {"id": "friends", "title": "Recruiting Friends (ch. 9)", "map": "L_Josh_Riverside",
     "beats": ["J09.1", "J09.1a", "J09.2", "J09.3", "J09.3a", "J09.4", "J09.4a", "J09.4b", "J09.4c"],
     "est_minutes": 9,
     "judge": "Memory persuasion: the birthday, the ice cream, the "
              "chalkboard deduction (J09.2, link 3 pieces of evidence). "
              "J09.4b is the radio that still plays the old world — tell them, or keep it. "
              "J09.4c is the ferry captain's river, not on the Squad's map — trust the river, or call it a trap. "
              "Ava half-remembers and it hurts (J09.3a, J09.4). Do the "
              "personal facts convince, or do they read as trivia?",
     "cut": "No free-roam recruiting beyond the scripted beats; the hub conversations are separate."},
    {"id": "survivors", "title": "The Survivors (ch. 9b)", "map": "L_Josh_Riverside",
     "beats": ["J9B.1", "J9B.1a", "J9B.2", "J9B.2a", "J9B.3", "J9B.3a", "J9B.3b"],
     "est_minutes": 6,
     "judge": "Dylan's parents, the market crossing, the guide under "
              "the campus. J9B.2a is the guide's price — passage, or "
              "medicine — and the present remembers what was offered. "
              "A quiet chapter on purpose — does the "
              "breather hold, or does it drag after the convoy tease? "
              "J9B.3b is the shelter list — carry it across the district, or leave it with the survivors.",
     "cut": "Survivors is a side thread, not a quest chain: no quest log entry, no reward."},
    {"id": "convoy", "title": "Code Red Convoy (ch. 10)", "map": "L_Josh_Riverside",
     "beats": ["J10.1", "J10.2", "J10.3", "J10.3a", "J10.4", "J10.5",
               "J10.6", "J10.7", "J10.7a", "J10.8", "J10.8a", "J10.8b"],
     "est_minutes": 10,
     "judge": "The chase: drive (or walk the route until BP_Convoy "
              "exists), the ram, the PIT in slow motion, the defib "
              "blur, the helicopter, Rivers waking. J10.7a is the quiet "
              "beat after the fire — through the gates, under the smoke. "
              "J10.8b is the driver, barely breathing — ask his name, or let him stay a stranger. "
              "Does the set piece "
              "feel like a chase, or like a corridor with sirens?",
     "cut": "No BP_Convoy: J10.1 is a walk fallback and the director says so in game."},
    {"id": "sewers", "title": "The Sewer Rehearsal (ch. 11)", "map": "L_Josh_Sewers",
     "beats": ["J11.1", "J11.1a", "J11.2", "J11.2a", "J11.2b", "J11.2c", "J11.3",
               "J11.3a", "J11.3b"],
     "est_minutes": 9,
     "judge": "The plan: place the 3 sewer steps (J11.1), link the 3 "
              "landmarks to their exits (J11.1a), rehearse the run "
              "twice, then the choice — protest now or FAR first. Are "
              "the two puzzles solvable from the map alone? J11.2b is whose "
              "marks go on the map (Ava's, or Josh's), J11.3a is who carries "
              "the protesters' names, J11.3b is sewer or roof - three small "
              "choices the present will remember when the march happens. "
              "J11.2c is the plan's weak spot — name it, or trust the plan.",
     "cut": "The rehearsal is simulated, not the real infiltration: the real sewer run is ch. 14."},
    {"id": "severed", "title": "Severed Line (ch. 11b)", "map": "L_Josh_Riverside",
     "beats": ["J11B.1", "J11B.2", "J11B.3", "J11B.4", "J11B.5",
               "J11B.6", "J11B.7", "J11B.7a"],
     "est_minutes": 7,
     "judge": "The train, the second live ripple (S2 -> S2a, the "
              "paper-tear wave running ahead of the train), the "
              "outside climb, the girder under fire, the station "
              "erasing behind you. The slice ends here — does the "
              "player want chapter 12, or is the hour enough?",
     "cut": "The station collapse is a scripted set piece, not a physics demolition."},
]

# What is intentionally NOT in the slice (judge the slice without these).
CUT = [
    "Chapter 12 (FAR recruitment) and everything after it — the slice ends with ch. 12 unlocked.",
    "Hub / L_Hub_Lakemont and its 32 hub quests (separate playtest).",
    "Trials 2-7, anchors, historic quests, rescue anchors, Rivers interludes.",
    "Ch. 15-16 combat (the combat-deep encounters there are validated by combat_deep.py, not by this slice).",
    "Voice acting: VO is placeholders only (nothing recorded).",
    "J10.1 / convoy driving: walk fallback until BP_Convoy exists.",
    "Real NPC faces: mannequin placeholders with tags, no MetaHumans.",
    "Real brands: fictional only (Lakemont Ledger, Lucky Star Deli).",
    "GTA / RDR-style HUD: the slice uses the original torn-paper HUD only.",
]

# QA case ids in Docs/qa-playtest.md that belong to the slice.
QA_CASES = ["VS2-%02d" % n for n in range(1, 13)]

# The walk starts where slice 1 ends: chapter 7, S1, headache +25
# from the B11 snap-back, both handoff flags set.
START_HEADACHE = TR.RIPPLE_HEADACHE
START_FLAGS = ("intro_complete", "trial1_complete")

# Sight beats in the slice: the director adds the hold seconds as
# headache (josh_runtime._tick, kind "sight"). J08.9 is a plain hold
# and adds +25 via the GAP-4 fix in _complete().
_SIGHT_HOLDS = {"J07.1": 3.0, "J07.2": 3.0, "J07.2a": 3.0, "J08.4": 3.0,
                "J09.3a": 3.0, "J09.4": 3.0, "J9B.3": 2.0}


def walk_slice2(choices=None, gs=None):
    """Walk the whole slice in data, in order, from slice 1's end state.

    `choices`: optional {beat_id: tag or 1-based index} — the picks to
    make at the 23 dialogue beats. Default is the first option at every
    beat (the same default the timed beats fall back to).

    Mirrors what the Josh director does, beat for beat:
      - dialogue beats: open a ChoiceSession, pick, record via
        dialogue.record_choice (completes the beat, applies the flag).
      - puzzle beats (J09.2, J11.1, J11.1a): solve from the dataset
        (J11.1a lives in deepen3 — registered at the top of the walk,
        as the director does at import).
      - shift beats (J07.5, J11B.2): state_diffs.apply_diff() to the
        ripple's target state, +25 headache (the ripple value).
      - sight beats: +hold seconds headache, as the director adds.
      - J08.9: +25 headache (GAP-4: the collapse costs what the beat
        promises).
      - combat / vehicle / traversal / setpiece beats: staged in the
        director (Firefight / DriveSession / TraversalRun / SetPiece);
        the walk completes them and records the kind, it does not
        simulate the fight.
      - J11B.7a: complete + chapter 12 (FAR recruitment unlocked).
    No disk writes: the real directors own save_shared().
    Returns a summary dict.
    """
    choices = choices or {}
    D3.register()  # J11.1a's dataset lives in deepen3 (see validate_slice2)
    if gs is None:
        gs = GS.GameState(chapter="7", timeline_sid="S1")
        gs.headache = START_HEADACHE
        gs.flags.update(START_FLAGS)
    assert gs.chapter == "7" and gs.timeline_sid == "S1", \
        "walk_slice2 needs slice 1's end state (chapter 7, S1), got %s / %s" % (gs.chapter, gs.timeline_sid)
    assert gs.headache == START_HEADACHE, \
        "walk_slice2 needs headache %.0f (B11 snap-back), got %.0f" % (START_HEADACHE, gs.headache)
    summary = {"beats": [], "maps": [], "chapters": ["7"],
               "dialogue_picks": {}, "puzzles_solved": [],
               "flags": set(), "headache": 0.0, "ripples": [],
               "staged": []}
    for beat_id in SLICE2_BEATS:
        beat = JB.beat(beat_id)
        assert beat is not None, "slice beat %s has no data" % beat_id
        assert beat["trigger"] in JB.TRIGGERS, \
            "slice beat %s trigger %s is missing" % (beat_id, beat["trigger"])
        if beat["map"] not in summary["maps"]:
            summary["maps"].append(beat["map"])
        if beat["chapter"] != gs.chapter:
            gs.set_chapter(beat["chapter"])
        if gs.chapter not in summary["chapters"]:
            summary["chapters"].append(gs.chapter)
        trig = JB.TRIGGERS[beat["trigger"]]
        dialogue = JB.DIALOGUE.get(beat_id)
        if dialogue is not None:
            session = DLG.open_session(beat_id, dialogue, "tag_text_response")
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
        elif trig[0] == "shift":
            _from = gs.timeline_sid
            _to = trig[5]["ripple"][1]
            gs.complete_beat(beat_id)
            diff = SD.apply_diff(gs, _to)
            assert diff["diff"], "ripple %s -> %s returned no diff" % (_from, _to)
            gs.add_headache(TR.RIPPLE_HEADACHE)
            summary["ripples"].append("%s->%s" % (_from, _to))
        elif beat_id in _SIGHT_HOLDS:
            gs.complete_beat(beat_id)
            gs.add_headache(_SIGHT_HOLDS[beat_id])
        elif beat_id == "J08.9":
            gs.complete_beat(beat_id)
            gs.add_headache(TR.RIPPLE_HEADACHE)
        elif beat_id == "J11B.7a":
            # The close: the station erases behind you, you cross the
            # line, then chapter 12 (FAR recruitment) unlocks. This
            # branch is on the last beat of the slice, not J11B.7 —
            # deepening 4 added J11B.7a after the collapse, and the
            # walk must finish on it to reach chapter 12.
            gs.complete_beat(beat_id)
            gs.set_chapter("12")
        elif trig[0] in ("combat", "vehicle") or beat.get("mechanic", "").startswith(("traversal:", "setpiece:")):
            gs.complete_beat(beat_id)
            summary["staged"].append("%s (%s)" % (beat_id, trig[0]))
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
    lines = ["VERTICAL SLICE 2: %d beats, %d maps, chapters %s, 7 -> %s" % (
        len(summary["beats"]), len(summary["maps"]),
        " / ".join(summary["chapters"]), summary["chapter"]),
             "  maps, in play order: %s" % " -> ".join(summary["maps"]),
             "  dialogue picks (%d): %s" % (
                 len(summary["dialogue_picks"]),
                 ", ".join("%s=%s" % kv for kv in sorted(summary["dialogue_picks"].items()))),
             "  puzzles solved (%d): %s" % (len(summary["puzzles_solved"]),
                                            ", ".join(summary["puzzles_solved"])),
             "  ripples: %s" % ", ".join(summary["ripples"]),
             "  staged beats (%d): %s" % (len(summary["staged"]),
                                          ", ".join(summary["staged"])),
             "  end state: chapter %s, timeline %s, headache %.0f, flags %s" % (
                 summary["chapter"], summary["timeline_sid"], summary["headache"],
                 ", ".join(summary["flags"])),
             "  segments: %s" % ", ".join(
                 "%s (%d beats, ~%d min)" % (s["id"], len(s["beats"]), s["est_minutes"])
                 for s in SEGMENTS)]
    return lines


def validate_slice2():
    """Offline checks for slice 2. Returns a list of error strings."""
    # The J11.1a puzzle dataset lives in deepen3 and is only registered
    # when D3.register() runs (echo_validate does this in main(); the
    # directors do it at import). Register here so the module also works
    # standalone. Idempotent — re-registering the same keys is a no-op.
    D3.register()
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    # 1. The slice is exactly the Josh ch. 7-11b beats, in order.
    want = [b["id"] for b in JB.BEATS if b["chapter"] in SLICE_CHAPTERS]
    check(SLICE2_BEATS == want, "SLICE2_BEATS is not josh ch. 7-11b in order")
    check(len(SLICE2_BEATS) == 67, "slice 2 is %d beats, expected 67" % len(SLICE2_BEATS))
    check(len(set(SLICE2_BEATS)) == len(SLICE2_BEATS), "slice 2 has duplicate beat ids")

    # 2. Every slice beat has a trigger, a map on the play path, and its
    #    dialogue / puzzle data if it is a dialogue / puzzle beat.
    for beat_id in SLICE2_BEATS:
        beat = JB.beat(beat_id)
        if not check(beat is not None, "slice beat %s has no data" % beat_id):
            continue
        check(beat["trigger"] in JB.TRIGGERS,
              "slice beat %s trigger %s is missing" % (beat_id, beat["trigger"]))
        check(beat["map"] in PLAY_MAPS,
              "slice beat %s map %s is not on the slice play path"
              % (beat_id, beat["map"]))
        if beat.get("mechanic", "").startswith("dialogue"):
            check(beat_id in JB.DIALOGUE,
                  "slice beat %s looks like dialogue but has no DIALOGUE entry" % beat_id)
        if beat_id in PZ.PUZZLES:
            check(beat_id in ("J07.1a", "J09.2", "J11.1", "J11.1a"),
                  "slice puzzle %s is not one of the four slice puzzles" % beat_id)

    # 3. Segments cover the slice exactly once, in order, with sane times.
    flat = [b for s in SEGMENTS for b in s["beats"]]
    check(flat == SLICE2_BEATS, "segments do not cover slice 2 exactly once, in order")
    total_min = sum(s["est_minutes"] for s in SEGMENTS)
    check(30 <= total_min <= 60,
          "slice 2 estimate is %d minutes, expected 30-60" % total_min)
    for s in SEGMENTS:
        check(s["map"] in PLAY_MAPS,
              "segment %s map %s is not on the slice play path" % (s["id"], s["map"]))
        check(s["beats"], "segment %s has no beats" % s["id"])

    # 4. The ripple chain exists: J07.5 S1 -> S2 and J11B.2 S2 -> S2a
    #    are ladder steps, and the next chapter (12, FAR) is a real
    #    chapter on the FAR map.
    ladder = {(f, t) for f, t, _c, _w in SD.STATE_LADDER}
    for bid, frm, to in (("J07.5", "S1", "S2"), ("J11B.2", "S2", "S2a")):
        trig = JB.TRIGGERS[JB.beat(bid)["trigger"]]
        check(trig[0] == "shift" and tuple(trig[5].get("ripple", ())) == (frm, to),
              "%s ripple is not %s -> %s" % (bid, frm, to))
        check((frm, to) in ladder,
              "ripple %s -> %s is not a ladder step" % (frm, to))
    check(GS.CHAPTER_MAP.get("12", (None,))[0] == "L_Josh_FAR",
          "chapter 12 is not on L_Josh_FAR (FAR recruitment)")

    # 5. The build path exists: main.py expands "slice2" to josh_level,
    #    and the editor checklist lists it, so ECHO_STAGES=slice2 is a
    #    real command.
    main_path = os.path.join(os.path.dirname(_HERE), "echo_kit", "main.py")
    try:
        with open(main_path) as fh:
            main_src = fh.read()
        check('"slice2" in want' in main_src,
              "main.py does not expand a 'slice2' stage")
        check('want |= {"josh_level"}' in main_src,
              "main.py does not expand slice2 to josh_level")
    except OSError as exc:
        errors.append("cannot read main.py: %s" % exc)
    try:
        from echo_kit import editor_tools as ET
        check(any(s[0] == "slice2" for s in ET.STAGES),
              "editor_tools.STAGES has no 'slice2' entry")
        check(any(step[0] == "build slice2" for step in ET.checklist()),
              "editor_tools.checklist() has no 'build slice2' step")
    except ImportError as exc:
        errors.append("cannot import editor_tools: %s" % exc)

    # 6. The slice QA cases exist in Docs/qa-playtest.md.
    qa_path = os.path.join(os.path.dirname(_HERE), "..", "..", "Docs", "qa-playtest.md")
    try:
        with open(qa_path) as fh:
            qa_src = fh.read()
        for case in QA_CASES:
            check(case in qa_src, "qa-playtest.md is missing slice 2 case %s" % case)
    except OSError as exc:
        errors.append("cannot read qa-playtest.md: %s" % exc)

    # 7. The slice's fight / stealth beats have combat-deep encounters:
    #    the breach, the ambush, the rehearsal guard, the girder.
    #    (The convoy beats J10.2/J10.4/J10.6 are ConvoyChase, not
    #    Firefight — they are covered by setpieces, not encounters.)
    for bid in ("J08.1", "J08.7", "J11.2", "J11B.6"):
        check(CD.encounter_for_beat(bid),
              "slice beat %s has no combat-deep encounter" % bid)
    check(not CD.encounter_for_beat("J15.4") and not CD.encounter_for_beat("J08.4"),
          "a combat-deep encounter touches a forbidden beat")

    # 8. GAP-3 / GAP-4 regression guards: the director must move the
    #    save to the next chapter and activate it (not just set STATE),
    #    and J08.9 must cost +25 headache. Source-level checks, the
    #    same kind slice 1 uses for the main.py expansion order.
    rt_path = os.path.join(os.path.dirname(_HERE), "echo_kit", "josh_runtime.py")
    try:
        with open(rt_path) as fh:
            rt_src = fh.read()
        check("gs.set_chapter(nxt)" in rt_src,
              "josh_runtime._advance_chapter never sets gs.chapter (GAP-3)")
        check("_activate_chapter(w, nxt)" in rt_src,
              "josh_runtime._advance_chapter never activates the next chapter (GAP-3)")
        check('b["id"] == "J08.9"' in rt_src and "RIPPLE_HEADACHE" in rt_src,
              "josh_runtime._complete has no J08.9 headache (GAP-4)")
    except OSError as exc:
        errors.append("cannot read josh_runtime.py: %s" % exc)

    # 9. The walk itself: slice 1's end state -> 67 beats -> chapter
    #    12, S2a, headache 100 (the meter caps: 25 start + 20 sight
    #    holds + 25 + 25 ripples + 25 collapse = 120, clamped to 100),
    #    24 dialogue picks, 4 puzzles, both ripples played.
    try:
        summary = walk_slice2()
        check(len(summary["beats"]) == 67,
              "walk finished %d beats, expected 67" % len(summary["beats"]))
        check(summary["chapter"] == "12",
              "walk ends at chapter %s, expected 12" % summary["chapter"])
        check(summary["timeline_sid"] == "S2a",
              "walk ends at timeline %s, expected S2a" % summary["timeline_sid"])
        check(summary["headache"] == 100.0,
              "walk ends with headache %.0f, expected 100 (meter caps)" % summary["headache"])
        check(summary["ripples"] == ["S1->S2", "S2->S2a"],
              "walk ripples are %s, expected S1->S2 then S2->S2a" % summary["ripples"])
        check("intro_complete" in summary["flags"] and "trial1_complete" in summary["flags"],
              "walk lost the slice 1 handoff flags")
        check(len(summary["dialogue_picks"]) == 24,
              "walk made %d dialogue picks, expected 24" % len(summary["dialogue_picks"]))
        check(summary["puzzles_solved"] == ["J07.1a", "J09.2", "J11.1", "J11.1a"],
              "walk solved puzzles %s, expected J07.1a/J09.2/J11.1/J11.1a"
              % summary["puzzles_solved"])
        check(summary["completed"] == sorted(SLICE2_BEATS),
              "walk completed beats do not match SLICE2_BEATS")
    except AssertionError as exc:
        errors.append("walk_slice2 failed: %s" % exc)
    return errors


def main():
    print("== vertical slice 2: the Josh arc first hour, ch. 7-11b ==")
    errors = validate_slice2()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    summary = walk_slice2()
    for line in summary_lines(summary):
        print(line)
    print("PASSED: 67 beats, 7 segments, walk ch. 7/S1 -> ch. 12/S2a, headache 100 (capped)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
