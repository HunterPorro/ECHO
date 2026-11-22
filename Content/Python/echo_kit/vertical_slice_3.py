"""ECHO vertical slice 3 — the Miami 1989 finale + the epilogue walk.

The third path Hunter plays on his laptop: it starts at chapter 17,
timeline S4 (played standalone, via chapter select — slices 1 and 2
cover ch. P-11b, and ch. 12-16 are a separate playtest, not this
slice) and runs ch. 17-19 + E — the confrontation with Rivers, the
portal jump to 1989 Miami, the library, the gala as Dr. Joshua, and
the epilogue walk — ending on the ending screen. It is 35 beats
across 4 maps, and it is the only part of the finale that is meant to
be judged as a demo before anything else in it is built.

    python3 -m echo_kit.vertical_slice_3   # dry-run the walk, print the summary

Rules, same as slices 1-2:
  - This module REFERENCES beats, it never duplicates them. Every
    beat id in SLICE3_BEATS comes from josh_beats.BEATS (ch. 17-19,
    E) or epilogue.EPILOGUE_BEATS (JE.4-JE.9), in order. If a beat
    is renamed or cut upstream, validate_slice3() fails here first.
  - walk_slice3() is a pure logic simulation: it runs the dialogue
    sessions, the J17.3 portal-date puzzle, the J17.4 live ripple
    (S4 -> S5), the J19.4 close, and the EpilogueWalk, against a
    GameState that starts at chapter 17 / S4, with no disk writes
    (no save_shared — the real directors still own saving). It
    proves the path is walkable in data. It is NOT a playtest: no
    Unreal Editor runs on this VM, no PIE, no in-engine screenshot.
  - Q1 is NOT resolved here. J19.4 ends on black exactly as the
    design doc leaves it: the pick at J19.2 is recorded and changes
    nothing, and the walk asserts the J19.4 trigger carries no
    ripple. Who fires is Hunter's decision, not a slice fix.
  - The walk plays COLD by default: chapter 17 / S4, headache 0, no
    flags. A cold save earns only the Quiet Return, and JE.5's
    library is empty — that is the honest outcome for a save that
    skipped the historic quests. validate_slice3() also runs a
    SEEDED walk (all thirty-five historic saves + squad_knows_josh + the
    1978 child + caravan + convoy) to prove JE.5 / JE.8 / ending_for
    read the save: thirty-five library lines, primary lens The Known Face.

Gaps this slice found and fixed (see COOPER_BUILD_NOTES.md §26):
  GAP-5: the epilogue walk JE.4-JE.9 had NO in-editor driver. The
    Josh director ends after JE.3 ("THE END. The campaign is
    complete — the epilogue is yours.") and nothing ever started
    the walk, so the last segment of the game could not be played
    in-editor at all. epilogue_runtime.py is now the driver: a PIE
    Slate-tick director on L_Josh_Riverside that walks
    EpilogueWalk in order and refuses to start until JE.3 is done
    (chapter E).
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import dialogue as DLG
from echo_kit import epilogue as EP
from echo_kit import game_state as GS
from echo_kit import josh_beats as JB
from echo_kit import puzzles as PZ
from echo_kit import state_diffs as SD
from echo_kit import timeline_runtime as TR
from echo_kit.vertical_slice import _solve_puzzle

# -- the path ---------------------------------------------------------------
# Josh beats ch. 17-19 + E (JE.1-JE.3), then the epilogue walk JE.4-JE.9.
# No beat is duplicated anywhere else in this file: SEGMENTS below
# slices this list.
SLICE_CHAPTERS = ("17", "18", "19", "E")

SLICE3_BEATS = ([b["id"] for b in JB.BEATS if b["chapter"] in SLICE_CHAPTERS]
                + [b["id"] for b in EP.EPILOGUE_BEATS])

PLAY_MAPS = ["L_Josh_Campus", "L_Miami1989", "L_Prologue_Gala",
             "L_Josh_Riverside"]

# Build order on the laptop. One command builds the Josh maps:
#   ECHO_STAGES=slice3 python echo_build_all.py
# (main.py expands "slice3" to josh_level, which builds all 5 Josh
# maps; the slice plays on Campus + Miami + Riverside, and JE.1-JE.3
# play on L_Prologue_Gala, which already exists.)
BUILD_STAGES = ["josh_level"]

# -- segments ----------------------------------------------------------------
SEGMENTS = [
    {"id": "confront", "title": "The Confrontation (ch. 17)", "map": "L_Josh_Campus",
     "beats": ["J17.1", "J17.1a", "J17.1b", "J17.2", "J17.2a", "J17.2b", "J17.3", "J17.3a", "J17.4"],
     "est_minutes": 9,
     "judge": "Rivers remembers — the bodega, Isabella, the cough, the "
              "speech she wrote. J17.2 is scripted (watch, no input) "
              "and J17.3 is the portal-date pick (1992 Jan 1, as "
              "written). J17.3a is Charlie hesitating at the portal — "
              "wait for him, or push him in. Does the confrontation land as the argument "
              "the whole game was building to, or as two dialogue "
              "menus in a row? J17.1b is Rivers' apology - accept it or "
              "refuse it, and the present remembers - and J17.2a is the "
              "lab after, quiet, before the portal date is picked. J17.2b is "
              "the date, wrong — tell Dylan, or say nothing. The portal still jumps as written.",
     "cut": "No fight with Rivers: the suicide is a cutscene, the player watches."},
    {"id": "miami", "title": "Miami 1989 (ch. 18)", "map": "L_Miami1989",
     "beats": ["J18.1", "J18.1a", "J18.2", "J18.2a", "J18.3", "J18.3a", "J18.3b", "J18.3c"],
     "est_minutes": 7,
     "judge": "No war, no patrols: the trio in 80s clothes they do not "
              "own yet, the outfits pick (J18.1a, pastels blend), two "
              "grabs while Charlie distracts the cashier, "
              "Dylan finally telling it, the Commander questioning the "
              "cashier, and J18.3a — the cashier alone after he leaves, "
              "ask her what she told him or leave her be. J18.3c is Charlie, on the street after, telling Josh about the lighthouse keeper's daughter and her log — believe the lamp was lit, or say it never was. Does the breather hold after the confrontation, "
              "or does it drag before the library?",
     "cut": "J18.2a reads the bridge choice (dylan_opened_up / "
            "dylan_saved_it) — a cold slice-3 start has neither flag, "
            "so the callback has nothing to read; play ch. 9b first "
            "for the full line."},
    {"id": "library", "title": "The Library (ch. 19)", "map": "L_Miami1989",
     "beats": ["J19.1", "J19.1a", "J19.2", "J19.2a", "J19.3", "J19.3a", "J19.4"],
     "est_minutes": 9,
     "judge": "Ask two students, argue over young Rivers, Dylan's doubt "
              "after the argument (J19.2a — leave it standing, or answer "
              "it), run while "
              "firing sounds behind you, Charlie's last joke — then "
              "slow motion, one gunshot, black. The J19.2 pick is "
              "recorded and changes nothing yet (Q1 unresolved). Does "
              "the argument feel like a real choice, or like a menu "
              "that already knows the answer?",
     "cut": "Q1 is unresolved by design: J19.4 carries no ripple and "
            "ends on black. Do not judge the slice for not answering it."},
    {"id": "home", "title": "Home (ch. E, JE.1-JE.3)", "map": "L_Prologue_Gala",
     "beats": ["JE.1", "JE.1a", "JE.1b", "JE.2", "JE.3"],
     "est_minutes": 5,
     "judge": "Home, mom, the same line — 'I am going to pick you up' "
              "— then the gala again, ten years later, the same speech "
              "as Dr. Joshua (JE.2, timed 10 s), and Ava: 'I could "
              "tell.' Does the reset feel earned, or like a victory lap?",
     "cut": "JE.2's timed pick falls back to the first option on timeout, as in the gala."},
    {"id": "walk", "title": "The Epilogue Walk (ch. E, JE.4-JE.9)", "map": "L_Josh_Riverside",
     "beats": ["JE.4", "JE.5", "JE.6", "JE.7", "JE.8", "JE.9"],
     "est_minutes": 8,
     "judge": "The bodega restored, the library remembering what you "
              "saved, the wall coming down, the memorial, the stranger "
              "who knows your face, the unveiling again. On a cold "
              "save the library is empty and the ending is only the "
              "Quiet Return — that is the honest outcome, not a bug. "
              "Does the walk feel like a homecoming, or like a checklist?",
     "cut": "The walk never changes the ending: JE.2 / JE.3 are the ending as written."},
]

# What is intentionally NOT in the slice (judge the slice without these).
CUT = [
    "Chapters 12-16 (FAR recruitment, anchors, historic quests, the sewer run, the campus fight) — the slice starts at ch. 17 via chapter select.",
    "Hub / L_Hub_Lakemont and its hub quests (separate playtest).",
    "Trials 2-7, anchors, historic quests, rescue anchors, Rivers interludes.",
    "Voice acting: VO is placeholders only (nothing recorded).",
    "Real NPC faces: mannequin placeholders with tags, no MetaHumans.",
    "Real brands: fictional only (Lakemont Ledger, Lucky Star Deli).",
    "GTA / RDR-style HUD: the slice uses the original torn-paper HUD only.",
    "Q1 (who fires in 1989) — unresolved by design, J19.4 ends on black.",
]

# QA case ids in Docs/qa-playtest.md that belong to the slice.
QA_CASES = ["VS3-%02d" % n for n in range(1, 13)]

# The walk starts at chapter 17 / S4, headache 0, no flags — a cold
# chapter-select start, not a continuation of slice 2 (which ends at
# ch. 12 / S2a). The J17.4 ripple adds +25.
START_HEADACHE = 0.0

# J19.2's default pick in the walk: talk to him. The pick is recorded
# and changes nothing yet (Q1 unresolved); the walk takes the
# Ava-consistent read rather than defaulting to "kill him".
DEFAULT_CHOICES = {"J19.2": "talk_to_him"}

# Flags for the seeded walk: everything the epilogue can read.
SEED_FLAGS = frozenset(EP.HISTORIC_SAVE_FLAGS) | {
    "squad_knows_josh", "saved_child_1978",
    "caravan_took_supplies", "convoy_ambush"}


def _josh_beat(beat_id):
    return JB.beat(beat_id)


def _dialogue_for(beat_id):
    """Dialogue options for a slice dialogue beat: Josh beats from
    JB.DIALOGUE, JE.8 from the epilogue table."""
    if beat_id == "JE.8":
        return EP.DIALOGUE.get(beat_id)
    return JB.DIALOGUE.get(beat_id)


def walk_slice3(choices=None, gs=None, seed=None, allow_chained=False):
    """Walk the whole slice in data, in order, from chapter 17 / S4.

    `choices`: optional {beat_id: tag or 1-based index} — the picks to
    make at the 8 dialogue beats. Default is the first option at every
    beat (the same default the timed beats fall back to), except
    J19.2, which defaults to "talk_to_him" (see DEFAULT_CHOICES).
    `seed`: optional flags to pre-seed on the save (the seeded walk
    in validate_slice3 passes SEED_FLAGS).
    `allow_chained`: when True, the walk is the last leg of the
    full-campaign walk (campaign_walk.py) — the save arrives at
    ch. 17 / S4 with headache 100 (capped), so only the chapter /
    timeline asserts apply, not the cold-start headache 0. The
    cold walk (allow_chained=False) is still the contract
    validate_slice3() tests.

    Mirrors what the Josh director + the epilogue director do, beat
    for beat:
      - dialogue beats: open a ChoiceSession, pick, record via
        dialogue.record_choice (completes the beat, applies the flag).
      - puzzle beat (J17.3): solve from the dataset (pick '1992').
      - shift beat (J17.4): state_diffs.apply_diff() to S5, +25
        headache (the ripple value, as the director's begin_ripple
        adds it).
      - J19.4: complete, chapter E — no ripple, no headache, ends on
        black (Q1 unresolved, by design).
      - JE.1-JE.3: Josh beats on L_Prologue_Gala, as the director
        plays them (JE.2 is timed 10 s; the walk takes the first
        option, the timeout default).
      - JE.4-JE.9: the EpilogueWalk, in order, on
        L_Josh_Riverside (JE.8 opens its dialogue session first,
        then the walk advances on its trigger).
      - ending: epilogue.ending_for(gs) after JE.9.
    No disk writes: the real directors own save_shared().
    Returns a summary dict.
    """
    choices = choices or {}
    if gs is None:
        gs = GS.GameState(chapter="17", timeline_sid="S4")
        gs.headache = START_HEADACHE
        if seed:
            gs.flags.update(seed)
    assert gs.chapter == "17" and gs.timeline_sid == "S4", \
        "walk_slice3 needs chapter 17 / S4, got %s / %s" % (gs.chapter, gs.timeline_sid)
    if not allow_chained:
        assert gs.headache == START_HEADACHE, \
            "walk_slice3 needs headache %.0f (cold chapter-select start), got %.0f" % (START_HEADACHE, gs.headache)
    summary = {"beats": [], "maps": [], "chapters": ["17"],
               "dialogue_picks": {}, "puzzles_solved": [],
               "flags": set(), "headache": 0.0, "ripples": [],
               "staged": []}
    walk = None
    for beat_id in SLICE3_BEATS:
        if beat_id.startswith("JE.") and beat_id >= "JE.4":
            # Epilogue walk beats (JE.4-JE.9) live in epilogue.py, not
            # in the Josh beat table.
            beat = next(b for b in EP.EPILOGUE_BEATS if b["id"] == beat_id)
            trig = EP.TRIGGERS[beat["trigger"]]
        else:
            beat = _josh_beat(beat_id)
            assert beat is not None, "slice beat %s has no data" % beat_id
            trig = JB.TRIGGERS[beat["trigger"]]
        assert trig is not None, "slice beat %s trigger is missing" % beat_id
        if beat["map"] not in summary["maps"]:
            summary["maps"].append(beat["map"])
        if beat["chapter"] != gs.chapter:
            gs.set_chapter(beat["chapter"])
        if gs.chapter not in summary["chapters"]:
            summary["chapters"].append(gs.chapter)
        dialogue = _dialogue_for(beat_id)
        if beat_id.startswith("JE.") and beat_id >= "JE.4":
            # Epilogue walk beats (JE.4-JE.9): JE.8 is a dialogue beat
            # too — open its session and pick first, then advance the
            # walk on its trigger. The walk, not the dialogue branch,
            # completes these beats.
            if dialogue is not None:
                session = DLG.open_session(beat_id, dialogue, "tag_text_response")
                which = choices.get(beat_id, DEFAULT_CHOICES.get(beat_id, 1))
                picked = session.pick(which)
                effect = DLG.record_choice(gs, beat_id, picked)
                summary["dialogue_picks"][beat_id] = picked["tag"]
                if effect.get("flag"):
                    summary["flags"].add(effect["flag"])
            if walk is None:
                walk = EP.EpilogueWalk(gs)
            ok, msg = walk.advance(beat["trigger"])
            assert ok, "epilogue walk refused %s: %s" % (beat_id, msg)
            summary["staged"].append("%s (epilogue walk)" % beat_id)
        elif dialogue is not None:
            session = DLG.open_session(beat_id, dialogue, "tag_text_response")
            which = choices.get(beat_id, DEFAULT_CHOICES.get(beat_id, 1))
            picked = session.pick(which)
            effect = DLG.record_choice(gs, beat_id, picked)
            summary["dialogue_picks"][beat_id] = picked["tag"]
            if effect.get("flag"):
                summary["flags"].add(effect["flag"])
        elif beat_id in PZ.PUZZLES:
            _solve_puzzle(beat_id)
            gs.complete_beat(beat_id)
            summary["puzzles_solved"].append(beat_id)
        elif trig[0] == "shift" and beat_id == "J17.4":
            _from = gs.timeline_sid
            _to = trig[5]["ripple"][1]
            gs.complete_beat(beat_id)
            diff = SD.apply_diff(gs, _to)
            assert diff["diff"], "ripple %s -> %s returned no diff" % (_from, _to)
            gs.add_headache(TR.RIPPLE_HEADACHE)
            summary["ripples"].append("%s->%s" % (_from, _to))
        elif beat_id == "J19.4":
            # The final ripple: no ripple in the trigger, no headache,
            # no chapter move in the walk beyond E. Ends on black.
            assert "ripple" not in (trig[5] or {}), \
                "J19.4 carries a ripple — Q1 must stay unresolved"
            gs.complete_beat(beat_id)
            summary["staged"].append("%s (ends on black, Q1 unresolved)" % beat_id)
            gs.set_chapter("E")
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
    ending = EP.ending_for(gs)
    summary["ending_primary"] = ending["primary"]["title"]
    summary["ending_earned"] = ending["earned"]
    summary["saved_count"] = ending["saved_count"]
    summary["library_lines"] = len(EP.library_lines(gs))
    summary["face_variant"] = EP.face_variant(gs)
    return summary


def summary_lines(summary):
    """Printable lines for the walk (used by __main__ and the validator)."""
    lines = ["VERTICAL SLICE 3: %d beats, %d maps, chapters %s, 17 -> %s" % (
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
             "  ending: %s (earned %s, saved %d, library lines %d)" % (
                 summary["ending_primary"], ", ".join(summary["ending_earned"]),
                 summary["saved_count"], summary["library_lines"]),
             "  segments: %s" % ", ".join(
                 "%s (%d beats, ~%d min)" % (s["id"], len(s["beats"]), s["est_minutes"])
                 for s in SEGMENTS)]
    return lines


def validate_slice3():
    """Offline checks for slice 3. Returns a list of error strings."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    # 1. The slice is exactly the Josh ch. 17-19 + E beats plus the
    #    epilogue walk, in order.
    want = ([b["id"] for b in JB.BEATS if b["chapter"] in SLICE_CHAPTERS]
            + [b["id"] for b in EP.EPILOGUE_BEATS])
    check(SLICE3_BEATS == want, "SLICE3_BEATS is not josh ch. 17-19+E + epilogue walk, in order")
    check(len(SLICE3_BEATS) == 35, "slice 3 is %d beats, expected 35" % len(SLICE3_BEATS))
    check(len(set(SLICE3_BEATS)) == len(SLICE3_BEATS), "slice 3 has duplicate beat ids")

    # 2. Every slice beat has a trigger, a map on the play path, and
    #    its dialogue / puzzle data if it is a dialogue / puzzle beat.
    for beat_id in SLICE3_BEATS:
        if beat_id.startswith("JE.") and beat_id >= "JE.4":
            beat = next(b for b in EP.EPILOGUE_BEATS if b["id"] == beat_id)
            trig = EP.TRIGGERS.get(beat["trigger"])
            check(trig is not None, "slice beat %s trigger %s is missing" % (beat_id, beat["trigger"]))
            check(beat["map"] in PLAY_MAPS,
                  "slice beat %s map %s is not on the slice play path" % (beat_id, beat["map"]))
            if beat.get("mechanic") == "dialogue":
                check(beat_id in EP.DIALOGUE,
                      "slice beat %s looks like dialogue but has no epilogue DIALOGUE entry" % beat_id)
            continue
        beat = _josh_beat(beat_id)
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
            check(beat_id in ("J17.3", "J18.1a"),
                  "slice puzzle %s is not one of the two slice puzzles (J17.3, J18.1a)" % beat_id)

    # 3. Segments cover the slice exactly once, in order, with sane times.
    flat = [b for s in SEGMENTS for b in s["beats"]]
    check(flat == SLICE3_BEATS, "segments do not cover slice 3 exactly once, in order")
    total_min = sum(s["est_minutes"] for s in SEGMENTS)
    check(20 <= total_min <= 45,
          "slice 3 estimate is %d minutes, expected 20-45" % total_min)
    for s in SEGMENTS:
        check(s["map"] in PLAY_MAPS,
              "segment %s map %s is not on the slice play path" % (s["id"], s["map"]))
        check(s["beats"], "segment %s has no beats" % s["id"])

    # 4. The ripple chain exists: J17.4 S4 -> S5 is a ladder step, and
    #    the next chapter (E) is a real chapter on the gala map. And
    #    Q1 stays unresolved: J19.4's trigger carries NO ripple and
    #    its on_done says the outcome is not decided.
    ladder = {(f, t) for f, t, _c, _w in SD.STATE_LADDER}
    trig174 = JB.TRIGGERS[JB.beat("J17.4")["trigger"]]
    check(trig174[0] == "shift" and tuple(trig174[5].get("ripple", ())) == ("S4", "S5"),
          "J17.4 ripple is not S4 -> S5")
    check(("S4", "S5") in ladder, "ripple S4 -> S5 is not a ladder step")
    check(GS.CHAPTER_MAP.get("E", (None,))[0] == "L_Prologue_Gala",
          "chapter E is not on L_Prologue_Gala")
    trig194 = JB.TRIGGERS[JB.beat("J19.4")["trigger"]]
    check("ripple" not in (trig194[5] or {}),
          "J19.4 carries a ripple — Q1 must stay unresolved")
    check("not decided" in JB.beat("J19.4")["on_done"],
          "J19.4 on_done no longer says the outcome is not decided (Q1)")

    # 5. The build path exists: main.py expands "slice3" to josh_level,
    #    and the editor checklist lists it, so ECHO_STAGES=slice3 is a
    #    real command.
    main_path = os.path.join(os.path.dirname(_HERE), "echo_kit", "main.py")
    try:
        with open(main_path) as fh:
            main_src = fh.read()
        check('"slice3" in want' in main_src,
              "main.py does not expand a 'slice3' stage")
        check('want |= {"josh_level"}' in main_src,
              "main.py does not expand slice3 to josh_level")
    except OSError as exc:
        errors.append("cannot read main.py: %s" % exc)
    try:
        from echo_kit import editor_tools as ET
        check(any(s[0] == "slice3" for s in ET.STAGES),
              "editor_tools.STAGES has no 'slice3' entry")
        check(any(step[0] == "build slice3" for step in ET.checklist()),
              "editor_tools.checklist() has no 'build slice3' step")
    except ImportError as exc:
        errors.append("cannot import editor_tools: %s" % exc)

    # 6. The slice QA cases exist in Docs/qa-playtest.md.
    qa_path = os.path.join(os.path.dirname(_HERE), "..", "..", "Docs", "qa-playtest.md")
    try:
        with open(qa_path) as fh:
            qa_src = fh.read()
        for case in QA_CASES:
            check(case in qa_src, "qa-playtest.md is missing slice 3 case %s" % case)
    except OSError as exc:
        errors.append("cannot read qa-playtest.md: %s" % exc)

    # 7. GAP-5 regression guard: the epilogue walk has an in-editor
    #    driver now (epilogue_runtime.py), and it refuses to start
    #    until JE.3 is done (chapter E).
    rt_path = os.path.join(os.path.dirname(_HERE), "echo_kit", "epilogue_runtime.py")
    try:
        with open(rt_path) as fh:
            rt_src = fh.read()
        check("EpilogueWalk" in rt_src,
              "epilogue_runtime.py does not drive EpilogueWalk (GAP-5)")
        check('gs.chapter' in rt_src and '"E"' in rt_src,
              "epilogue_runtime.py does not gate the walk on chapter E (GAP-5)")
        check("TRG_EP_" in rt_src or "EP.TRIGGERS" in rt_src,
              "epilogue_runtime.py does not read the epilogue triggers (GAP-5)")
    except OSError as exc:
        errors.append("cannot read epilogue_runtime.py: %s" % exc)

    # 8. The cold walk: 35 beats, chapter E, S5, headache 25 (J17.4
    #    only), 17 dialogue picks, 2 puzzles, one ripple, ending the
    #    Quiet Return with an empty library.
    try:
        summary = walk_slice3()
        check(len(summary["beats"]) == 35,
              "cold walk finished %d beats, expected 35" % len(summary["beats"]))
        check(summary["chapter"] == "E",
              "cold walk ends at chapter %s, expected E" % summary["chapter"])
        check(summary["timeline_sid"] == "S5",
              "cold walk ends at timeline %s, expected S5" % summary["timeline_sid"])
        check(summary["headache"] == 25.0,
              "cold walk ends with headache %.0f, expected 25 (J17.4 only)" % summary["headache"])
        check(summary["ripples"] == ["S4->S5"],
              "cold walk ripples are %s, expected S4->S5" % summary["ripples"])
        check(len(summary["dialogue_picks"]) == 17,
              "cold walk made %d dialogue picks, expected 17" % len(summary["dialogue_picks"]))
        check(summary["dialogue_picks"].get("J19.2") == "talk_to_him",
              "cold walk J19.2 pick is %s, expected talk_to_him" % summary["dialogue_picks"].get("J19.2"))
        check(summary["puzzles_solved"] == ["J17.3", "J18.1a"],
              "cold walk solved puzzles %s, expected J17.3/J18.1a" % summary["puzzles_solved"])
        check(summary["completed"] == sorted(SLICE3_BEATS),
              "cold walk completed beats do not match SLICE3_BEATS")
        check(summary["ending_primary"] == "The Quiet Return",
              "cold walk ending is %s, expected The Quiet Return" % summary["ending_primary"])
        check(summary["ending_earned"] == ["quiet_return"],
              "cold walk earned %s, expected only quiet_return" % summary["ending_earned"])
        check(summary["saved_count"] == 0 and summary["library_lines"] == 0,
              "cold walk saved %d / library %d, expected 0 / 0"
              % (summary["saved_count"], summary["library_lines"]))
    except AssertionError as exc:
        errors.append("walk_slice3 (cold) failed: %s" % exc)

    # 9. The seeded walk: every historic save + the Squad knowing Josh
    #    + the 1978 child + caravan + convoy — the epilogue reads the
    #    save: thirty-five library lines, primary lens The Known Face.
    try:
        seeded = walk_slice3(seed=SEED_FLAGS)
        check(seeded["saved_count"] == 35,
              "seeded walk saved %d, expected 35" % seeded["saved_count"])
        check(seeded["library_lines"] == 35,
              "seeded walk library lines are %d, expected 35" % seeded["library_lines"])
        check(seeded["ending_primary"] == "The Known Face",
              "seeded walk ending is %s, expected The Known Face" % seeded["ending_primary"])
        for lens in ("known_face", "remembered", "family", "caravan", "convoy"):
            check(lens in seeded["ending_earned"],
                  "seeded walk did not earn lens %s" % lens)
        check(seeded["face_variant"] != EP.face_variant(GS.GameState()),
              "seeded walk face variant is the default — squad_knows_josh was not read")
    except AssertionError as exc:
        errors.append("walk_slice3 (seeded) failed: %s" % exc)
    return errors


def main():
    print("== vertical slice 3: the Miami 1989 finale + epilogue walk, ch. 17-19 + E ==")
    errors = validate_slice3()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    summary = walk_slice3()
    for line in summary_lines(summary):
        print(line)
    print("PASSED: 35 beats, 5 segments, walk ch. 17/S4 -> ch. E/S5, headache 25, ending The Quiet Return (cold)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
