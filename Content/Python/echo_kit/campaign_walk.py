"""ECHO full-campaign walk — the whole story, P -> E, in data.

The walk Hunter's laptop playtest follows once the slices pass: it
chains the three vertical slices and the middle of the Josh arc that
no slice covers (ch. 12-16), in order, on one shared save, from a
fresh start to the ending screen.

    python3 -m echo_kit.campaign_walk   # dry-run the walk, print the summary

Rules, same as the slices:
  - This module REFERENCES beats, it never duplicates them. Every
    beat id in CAMPAIGN_BEATS comes from intro_beats / trial1_beats /
    trials_beats / josh_beats / epilogue, in order. If a beat is
    renamed or cut upstream, validate_campaign() fails here first.
  - walk_campaign() is a pure logic simulation: it runs the three
    slice walks on one shared GameState, then the middle leg
    (ch. 12-16), then the finale, with no disk writes (no
    save_shared — the real directors still own saving). It proves
    the campaign is walkable end to end in data. It is NOT a
    playtest: no Unreal Editor runs on this VM, no PIE, no
    in-engine screenshot.
  - The Trials detours (6b/6c, T4-T7) are NOT walked: the slices
    already skip them, and this walk follows the direct Josh path.
    validate_campaign() checks the detour handoffs exist and their
    ripples match the ladder (T5B.6 S2a->S3, T6B.6 S3->S3a,
    T7B.6 S3a->S4) without walking them — walking T6 would double
    J13C.2's S3->S3a ripple.
  - Q1 is NOT resolved here. J19.4 ends on black exactly as the
    design doc leaves it (see vertical_slice_3).
  - The ending a main-path-only run earns is The Witness, not The
    Erased: the Josh-deepening-2 dialogue choices give the main-path
    player a witness, a name and an echo even without side quests
    (told_squad_flash at J08.5a, soldier_named at J13.1b,
    ava_echo_kept at J16.1b), and witness outranks erased in
    epilogue.ending_for. The erased lens is still earned (the five
    live ripples erase the side quests the player never did), so a
    main-path run earns witness + named + erased + echo +
    quiet_return. A cold chapter-select slice-3 run earns only The
    Quiet Return, because it plays no ripples and erases nothing.
    The "default" ending is no longer the Erased one — that changed
    in Sprint 8, and whether the new lenses should need side-quest
    flags instead of main-path dialogue picks is Hunter's call.
    The Josh-deepening-3 lenses (price, plan, doubt) sit on the
    SECOND option of their beats, so the walk — which takes the
    first option at every dialogue beat — earns none of them, and
    the ending is unchanged by this sprint. The Josh-deepening-4
    lenses (sworn, returned, kept) sit on the SECOND option of
    their beats too, so the walk earns none of them either, and
    the ending is still The Witness. The Josh-deepening-5 lenses
    (silence, list, blind) sit on the SECOND option of their beats
    too, so the walk earns none of them either, and the ending is
    still The Witness. The Josh-deepening-6 lenses (uncounted,
    cold, dark_lamp) sit on the SECOND option of their beats too,
    so the walk earns none of them either, and the ending is
    still The Witness.

Gaps this walk found (see COOPER_BUILD_NOTES.md §27):
  GAP-6 (design note, not a code fix): on the direct path the
    S2a->S3 and S3a->S4 transitions are SILENT entry moves — the
    chapter activation (josh_runtime._activate_chapter) moves the
    world forward to the chapter's entry state with no ripple wave
    and no headache, so the player never experiences those two
    transitions. The Trials detours T5/T7 DO play them as ripples.
    Whether the direct path should stage them is Hunter's call.
  GAP-7 (fixed here): the Josh director's shift branch called
    begin_ripple() — which adds +25 headache — even when the live
    state was already the ripple's target (a player arriving via
    the T6 detour, already in S3a, would pay +25 again at J13C.2
    for a transition that already happened). The branch now skips
    the ripple when _from == _to.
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
from echo_kit import timeline as TL
from echo_kit import timeline_runtime as TR
from echo_kit import trials_beats as TB
from echo_kit import vertical_slice as VS1
from echo_kit import vertical_slice_2 as VS2
from echo_kit import vertical_slice_3 as VS3
from echo_kit.vertical_slice import _solve_puzzle

# -- the path -----------------------------------------------------------------
# Slices 1-3 in order, with the middle leg (Josh ch. 12-16) between
# slices 2 and 3. No beat is duplicated anywhere else in this file.
MIDDLE_CHAPTERS = ("12", "13", "13b", "13c", "14", "15", "16")

MIDDLE_BEATS = [b["id"] for b in JB.BEATS if b["chapter"] in MIDDLE_CHAPTERS]

CAMPAIGN_BEATS = (list(VS1.SLICE_BEATS) + list(VS2.SLICE2_BEATS)
                  + MIDDLE_BEATS + list(VS3.SLICE3_BEATS))

# Chapters in play order, P -> E (24). Trials detours (6b/6c, T4-T7)
# are not walked, so they are not in this list.
CAMPAIGN_CHAPTERS = ["P", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                     "9b", "10", "11", "11b", "12", "13", "13b", "13c",
                     "14", "15", "16", "17", "18", "19", "E"]

# Maps in play order (first appearance).
PLAY_MAPS = ["L_Prologue_Gala", "L_Intro_RiversHome", "L_Intro_Funeral",
             "L_Intro_KillersHouse", "L_Intro_Lab", "L_Trial1_Riverside2008",
             "L_Josh_Riverside", "L_Josh_Sewers", "L_Josh_FAR",
             "L_Josh_Campus", "L_Miami1989"]

# Build order on the laptop: everything. One command builds it all:
#   ECHO_STAGES=all python echo_build_all.py
BUILD_STAGES = ["all"]

# Sight beats in the middle leg: the director adds the hold seconds
# as headache (josh_runtime._tick, kind "sight"), as in slice 2.
_SIGHT_HOLDS = {"J13C.1a": 3.0, "J14.4": 3.0}

# Beats the walk stages rather than simulates (the director fights /
# drives / traverses them in-editor): combat, spider, traversal,
# elevator, and J16.3's checklist-plus-firefight wave.
_STAGED_EXTRA = {"J16.3": "checklist + firefight wave (2 enemies)"}

# QA case ids in Docs/qa-playtest.md that belong to the walk.
QA_CASES = ["CW-%02d" % n for n in range(1, 13)]


def _entry_move(gs, chapter):
    """Mirror josh_runtime._activate_chapter's state move: if the
    chapter's entry state is ahead of the live state in TL.ORDER,
    apply the diff. No ripple wave, no headache — that is the
    GAP-6 fact, not a bug in this function. Returns the move as a
    string ("S2a->S3") or None when no move was needed."""
    _map, sid, _who = JB.CHAPTERS[chapter]
    if TL.ORDER.index(sid) > TL.ORDER.index(gs.timeline_sid):
        _from = gs.timeline_sid
        diff = SD.apply_diff(gs, sid)
        assert diff["diff"], "entry move %s -> %s returned no diff" % (_from, sid)
        return "%s->%s (ch. %s activation)" % (_from, sid, chapter)
    return None


def walk_middle(choices=None, gs=None):
    """Walk the middle leg — Josh ch. 12-16 — in data, in order.

    `gs` must be slice 2's end state (chapter 12, S2a, headache
    100 capped). Mirrors what the Josh director does, beat for
    beat:
      - chapter entry moves (ch. 12: S2a -> S3; ch. 16: S3a -> S4)
        via _entry_move — silent, no headache (GAP-6).
      - dialogue beats: open a ChoiceSession, pick, record via
        dialogue.record_choice (J13.3 is timed 10 s; the walk takes
        the first option, the timeout default).
      - shift beat (J13C.2): state_diffs.apply_diff() to S3a, +25
        headache (the ripple value).
      - sight beats (J13C.1a, J14.4): +3 headache each, as the director adds.
      - J13B.2: the field rig flag, as the director sets it.
      - combat / spider / traversal / elevator beats: staged in
        the director; the walk completes them and records the kind.
    Ends with chapter 17 set (the director's advance from ch. 16),
    S4, ready for slice 3. No disk writes.
    Returns a summary dict with a per-chapter boundary table.
    """
    choices = choices or {}
    assert gs is not None, "walk_middle needs slice 2's end state as gs"
    assert gs.chapter == "12" and gs.timeline_sid == "S2a", \
        "walk_middle needs chapter 12 / S2a, got %s / %s" % (gs.chapter, gs.timeline_sid)
    summary = {"beats": [], "maps": [], "chapters": [],
               "dialogue_picks": {}, "puzzles_solved": [],
               "flags": set(), "ripples": [], "entry_moves": [],
               "staged": [], "boundaries": []}
    # The ch. 12 activation itself is the first entry move: slice 2
    # ends at ch. 12 / S2a, but ch. 12's entry state is S3.
    move = _entry_move(gs, "12")
    if move:
        summary["entry_moves"].append(move)
    for beat_id in MIDDLE_BEATS:
        beat = JB.beat(beat_id)
        assert beat is not None, "middle beat %s has no data" % beat_id
        assert beat["trigger"] in JB.TRIGGERS, \
            "middle beat %s trigger %s is missing" % (beat_id, beat["trigger"])
        if beat["map"] not in summary["maps"]:
            summary["maps"].append(beat["map"])
        if beat["chapter"] != gs.chapter:
            # A new chapter: run its entry move first, as the
            # director does on activation (ch. 16: S3a -> S4).
            move = _entry_move(gs, beat["chapter"])
            if move:
                summary["entry_moves"].append(move)
            gs.set_chapter(beat["chapter"])
            summary["boundaries"].append(
                {"chapter": beat["chapter"], "timeline_sid": gs.timeline_sid,
                 "headache": gs.headache, "beats_so_far": len(summary["beats"])})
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
        elif beat_id == "J13B.2":
            gs.complete_beat(beat_id)
            gs.flags.add("field_rig")
        elif trig[0] in ("combat", "vehicle", "spider", "elevator") or beat.get("mechanic", "").startswith(("traversal:", "setpiece:")) \
                or beat_id in _STAGED_EXTRA:
            gs.complete_beat(beat_id)
            summary["staged"].append("%s (%s)" % (beat_id, _STAGED_EXTRA.get(beat_id, trig[0])))
        else:
            gs.complete_beat(beat_id)
        summary["beats"].append(beat_id)
        if gs.chapter not in summary["chapters"]:
            summary["chapters"].append(gs.chapter)
    # The director's advance from ch. 16: chapter 17, entry S4 —
    # already the live state, so no entry move.
    move = _entry_move(gs, "17")
    assert move is None, "ch. 17 entry moved the timeline: %s" % move
    gs.set_chapter("17")
    summary["boundaries"].append(
        {"chapter": "17", "timeline_sid": gs.timeline_sid,
         "headache": gs.headache, "beats_so_far": len(summary["beats"])})
    summary["flags"] = sorted(set(summary["flags"]) | set(gs.flags))
    summary["headache"] = gs.headache
    summary["timeline_sid"] = gs.timeline_sid
    summary["chapter"] = gs.chapter
    summary["completed"] = sorted(gs.completed_beats)
    return summary


def walk_campaign(choices=None):
    """Walk the whole campaign, P -> E, on one fresh save.

    Chains walk_slice (slice 1) -> walk_slice2 (slice 2) ->
    walk_middle (ch. 12-16) -> walk_slice3 (slice 3, chained — its
    cold-start headache assert is relaxed by allow_chained=True,
    since the save arrives at ch. 17 / S4 with headache 100 capped).
    No disk writes. Returns a merged summary dict with a boundary
    table: the start, each leg's end state, and the middle leg's
    per-chapter boundaries.
    """
    choices = choices or {}
    gs = GS.GameState(chapter="P", timeline_sid="S0")
    boundaries = [{"chapter": "P", "timeline_sid": "S0", "headache": 0.0,
                   "beats_so_far": 0, "note": "fresh save"}]
    s1 = VS1.walk_slice(choices=choices, gs=gs)
    boundaries.append({"chapter": s1["chapter"], "timeline_sid": s1["timeline_sid"],
                       "headache": s1["headache"], "beats_so_far": len(s1["beats"]),
                       "note": "slice 1 end (gala -> Trial 1)"})
    s2 = VS2.walk_slice2(choices=choices, gs=gs)
    boundaries.append({"chapter": s2["chapter"], "timeline_sid": s2["timeline_sid"],
                       "headache": s2["headache"], "beats_so_far": len(s1["beats"]) + len(s2["beats"]),
                       "note": "slice 2 end (Josh ch. 7-11b)"})
    mid = walk_middle(choices=choices, gs=gs)
    done = len(s1["beats"]) + len(s2["beats"])
    for b in mid["boundaries"]:
        boundaries.append({"chapter": b["chapter"], "timeline_sid": b["timeline_sid"],
                           "headache": b["headache"],
                           "beats_so_far": done + b["beats_so_far"],
                           "note": "middle leg (ch. 12-16)"})
    s3 = VS3.walk_slice3(choices=choices, gs=gs, allow_chained=True)
    boundaries.append({"chapter": s3["chapter"], "timeline_sid": s3["timeline_sid"],
                       "headache": s3["headache"],
                       "beats_so_far": len(s1["beats"]) + len(s2["beats"]) + len(mid["beats"]) + len(s3["beats"]),
                       "note": "slice 3 end (Miami + epilogue)"})
    summary = {
        "beats": s1["beats"] + s2["beats"] + mid["beats"] + s3["beats"],
        "maps": [], "chapters": CAMPAIGN_CHAPTERS,
        "dialogue_picks": {},
        "puzzles_solved": s1["puzzles_solved"] + s2["puzzles_solved"]
                          + mid["puzzles_solved"] + s3["puzzles_solved"],
        "ripples": s1.get("ripples", ["S0->S1"]) + s2["ripples"] + mid["ripples"] + s3["ripples"],
        "entry_moves": mid["entry_moves"],
        "staged": s1.get("staged", []) + s2["staged"] + mid["staged"] + s3["staged"],
        "flags": sorted(set(gs.flags)),
        "headache": gs.headache, "timeline_sid": gs.timeline_sid,
        "chapter": gs.chapter, "completed": sorted(gs.completed_beats),
        "boundaries": boundaries,
        "legs": {"slice1": s1, "slice2": s2, "middle": mid, "slice3": s3},
        "ending_primary": s3["ending_primary"],
        "ending_earned": s3["ending_earned"],
        "saved_count": s3["saved_count"],
        "library_lines": s3["library_lines"],
    }
    for leg in (s1, s2, mid, s3):
        summary["dialogue_picks"].update(leg["dialogue_picks"])
        for m in leg["maps"]:
            if m not in summary["maps"]:
                summary["maps"].append(m)
    return summary


def summary_lines(summary):
    """Printable lines for the walk (used by __main__ and the validator)."""
    lines = ["FULL CAMPAIGN: %d beats, %d maps, %d chapters, P -> %s" % (
        len(summary["beats"]), len(summary["maps"]), len(summary["chapters"]),
        summary["chapter"]),
             "  maps, in play order: %s" % " -> ".join(summary["maps"]),
             "  dialogue picks (%d): %s" % (
                 len(summary["dialogue_picks"]),
                 ", ".join("%s=%s" % kv for kv in sorted(summary["dialogue_picks"].items()))),
             "  puzzles solved (%d): %s" % (len(summary["puzzles_solved"]),
                                            ", ".join(summary["puzzles_solved"])),
             "  live ripples: %s" % ", ".join(summary["ripples"]),
             "  silent entry moves (GAP-6): %s" % "; ".join(summary["entry_moves"]),
             "  staged beats (%d): %s" % (len(summary["staged"]),
                                          ", ".join(summary["staged"])),
             "  end state: chapter %s, timeline %s, headache %.0f" % (
                 summary["chapter"], summary["timeline_sid"], summary["headache"]),
             "  ending: %s (earned %s, saved %d, library lines %d)" % (
                 summary["ending_primary"], ", ".join(summary["ending_earned"]),
                 summary["saved_count"], summary["library_lines"]),
             "  chapter boundaries:"]
    for b in summary["boundaries"]:
        lines.append("    ch. %-4s %-3s headache %-5.0f beats %3d  (%s)" % (
            b["chapter"], b["timeline_sid"], b["headache"], b["beats_so_far"], b["note"]))
    return lines


def validate_campaign():
    """Offline checks for the campaign walk. Returns a list of error strings."""
    errors = []

    def check(cond, msg):
        if not cond:
            errors.append(msg)
        return cond

    # 1. The campaign is exactly slice 1 + slice 2 + middle + slice 3,
    #    in order: 214 beats, no duplicates.
    want = (list(VS1.SLICE_BEATS) + list(VS2.SLICE2_BEATS)
            + MIDDLE_BEATS + list(VS3.SLICE3_BEATS))
    check(CAMPAIGN_BEATS == want, "CAMPAIGN_BEATS is not slice1 + slice2 + middle + slice3, in order")
    check(len(CAMPAIGN_BEATS) == 214, "campaign is %d beats, expected 214" % len(CAMPAIGN_BEATS))
    check(len(set(CAMPAIGN_BEATS)) == len(CAMPAIGN_BEATS), "campaign has duplicate beat ids")
    check(len(MIDDLE_BEATS) == 59, "middle leg is %d beats, expected 59" % len(MIDDLE_BEATS))
    check(MIDDLE_BEATS == [b["id"] for b in JB.BEATS if b["chapter"] in MIDDLE_CHAPTERS],
          "middle leg is not the Josh ch. 12-16 beats, in order")
    check(CAMPAIGN_CHAPTERS == ["P", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                                "9b", "10", "11", "11b", "12", "13", "13b", "13c",
                                "14", "15", "16", "17", "18", "19", "E"],
          "campaign chapter list drifted from P -> E")

    # 2. The three slice validators still pass on their own legs
    #    (this also proves every slice beat still has its trigger,
    #    map, dialogue and puzzle data).
    for name, fn in (("slice 1", VS1.validate_slice),
                     ("slice 2", VS2.validate_slice2),
                     ("slice 3", VS3.validate_slice3)):
        errs = fn()
        check(not errs, "%s validator fails inside the campaign walk: %s" % (name, "; ".join(errs)))

    # 3. Every middle beat has a trigger, a map on the play path, and
    #    its dialogue data if it is a dialogue beat.
    for beat_id in MIDDLE_BEATS:
        beat = JB.beat(beat_id)
        if not check(beat is not None, "middle beat %s has no data" % beat_id):
            continue
        check(beat["trigger"] in JB.TRIGGERS,
              "middle beat %s trigger %s is missing" % (beat_id, beat["trigger"]))
        check(beat["map"] in PLAY_MAPS,
              "middle beat %s map %s is not on the campaign play path"
              % (beat_id, beat["map"]))
        if beat.get("mechanic", "").startswith("dialogue"):
            check(beat_id in JB.DIALOGUE,
                  "middle beat %s looks like dialogue but has no DIALOGUE entry" % beat_id)

    # 4. The entry moves exist in the chapter table: ch. 12 enters in
    #    S3 (ahead of slice 2's S2a end) and ch. 16 enters in S4
    #    (ahead of the S3a the middle leg reaches at J13C.2). The
    #    only live ripple in the middle leg is J13C.2, S3 -> S3a.
    check(JB.CHAPTERS["12"][1] == "S3", "ch. 12 entry state is %s, expected S3" % JB.CHAPTERS["12"][1])
    check(JB.CHAPTERS["16"][1] == "S4", "ch. 16 entry state is %s, expected S4" % JB.CHAPTERS["16"][1])
    check(TL.ORDER.index("S3") > TL.ORDER.index("S2a"),
          "ch. 12 entry S3 is not ahead of S2a in TL.ORDER")
    check(TL.ORDER.index("S4") > TL.ORDER.index("S3a"),
          "ch. 16 entry S4 is not ahead of S3a in TL.ORDER")
    middle_shifts = [b for b in MIDDLE_BEATS
                     if JB.TRIGGERS[JB.beat(b)["trigger"]][0] == "shift"]
    check(middle_shifts == ["J13C.2"],
          "middle-leg shift beats are %s, expected only J13C.2" % middle_shifts)
    trig = JB.TRIGGERS[JB.beat("J13C.2")["trigger"]]
    check(tuple(trig[5].get("ripple", ())) == ("S3", "S3a"),
          "J13C.2 ripple is not S3 -> S3a")

    # 5. GAP-6, recorded as a fact: no shift beat exists in ch. 12 or
    #    ch. 16, so the S2a->S3 and S3a->S4 transitions on the direct
    #    path are silent entry moves. If Hunter wants them staged,
    #    that is a content decision, not a validator fix.
    for ch in ("12", "16"):
        shifts = [b["id"] for b in JB.BEATS if b["chapter"] == ch
                  and JB.TRIGGERS[b["trigger"]][0] == "shift"]
        check(not shifts, "ch. %s gained a shift beat %s — GAP-6 note is stale" % (ch, shifts))

    # 6. The Trials detour handoffs exist and match the ladder
    #    (checked, not walked — walking T6 would double J13C.2).
    for beat_id, ripple in (("T5B.6", ("S2a", "S3")), ("T6B.6", ("S3", "S3a")),
                            ("T7B.6", ("S3a", "S4"))):
        beat = TB.beat(beat_id)
        check(beat is not None, "detour beat %s is missing" % beat_id)
        if beat is None:
            continue
        t = TB.TRIGGERS[beat["trigger"]]
        check(t[0] == "shift" and tuple(t[5].get("ripple", ())) == ripple,
              "%s ripple is not %s -> %s" % (beat_id, ripple[0], ripple[1]))

    # 7. GAP-7 regression guard: the Josh director's shift branch
    #    skips the ripple when the live state is already the target.
    rt_path = os.path.join(os.path.dirname(_HERE), "echo_kit", "josh_runtime.py")
    try:
        with open(rt_path) as fh:
            rt_src = fh.read()
        check("_from != _to" in rt_src,
              "josh_runtime.py shift branch has no _from != _to guard (GAP-7)")
    except OSError as exc:
        errors.append("cannot read josh_runtime.py: %s" % exc)

    # 8. The campaign QA cases exist in Docs/qa-playtest.md.
    qa_path = os.path.join(os.path.dirname(_HERE), "..", "..", "Docs", "qa-playtest.md")
    try:
        with open(qa_path) as fh:
            qa_src = fh.read()
        for case in QA_CASES:
            check(case in qa_src, "qa-playtest.md is missing campaign case %s" % case)
    except OSError as exc:
        errors.append("cannot read qa-playtest.md: %s" % exc)

    # 9. The full walk: 214 beats, chapter E, S5, headache 100
    #    (capped), 85 dialogue picks, 12 puzzles, 5 live ripples,
    #    2 silent entry moves, ending The Witness (main path only —
    #    the new Josh choices earn witness/named/echo; the erased
    #    lens is still earned), 25 chapters in order, timeline never
    #    moving backwards across boundaries.
    try:
        summary = walk_campaign()
        check(len(summary["beats"]) == 214,
              "full walk finished %d beats, expected 214" % len(summary["beats"]))
        check(summary["completed"] == sorted(CAMPAIGN_BEATS),
              "full walk completed beats do not match CAMPAIGN_BEATS")
        check(summary["chapter"] == "E",
              "full walk ends at chapter %s, expected E" % summary["chapter"])
        check(summary["timeline_sid"] == "S5",
              "full walk ends at timeline %s, expected S5" % summary["timeline_sid"])
        check(summary["headache"] == 100.0,
              "full walk ends with headache %.0f, expected 100 (capped)" % summary["headache"])
        check(len(summary["dialogue_picks"]) == 85,
              "full walk made %d dialogue picks, expected 85" % len(summary["dialogue_picks"]))
        check(summary["dialogue_picks"].get("J13.3") == "the_truth",
              "full walk J13.3 pick is %s, expected the_truth (timed default)"
              % summary["dialogue_picks"].get("J13.3"))
        check(summary["dialogue_picks"].get("J19.2") == "talk_to_him",
              "full walk J19.2 pick is %s, expected talk_to_him" % summary["dialogue_picks"].get("J19.2"))
        check(len(summary["puzzles_solved"]) == 12,
              "full walk solved %d puzzles, expected 12" % len(summary["puzzles_solved"]))
        check(summary["ripples"] == ["S0->S1", "S1->S2", "S2->S2a", "S3->S3a", "S4->S5"],
              "full walk live ripples are %s" % summary["ripples"])
        check(summary["entry_moves"] == ["S2a->S3 (ch. 12 activation)",
                                         "S3a->S4 (ch. 16 activation)"],
              "full walk entry moves are %s" % summary["entry_moves"])
        check(summary["ending_primary"] == "The Witness",
              "full walk ending is %s, expected The Witness (main path only: "
              "the new Josh choices earn witness/named/echo, and witness "
              "outranks erased in LENS_ORDER)"
              % summary["ending_primary"])
        check(summary["ending_earned"] == ["witness", "named", "erased", "echo", "quiet_return"],
              "full walk earned %s, expected witness + named + erased + echo + quiet_return" % summary["ending_earned"])
        check(summary["saved_count"] == 0 and summary["library_lines"] == 0,
              "full walk saved %d / library %d, expected 0 / 0 (main path only)"
              % (summary["saved_count"], summary["library_lines"]))
        check("field_rig" in summary["flags"],
              "full walk never set the field_rig flag (J13B.2)")
        seen = [b["chapter"] for b in summary["boundaries"]]
        check(seen == ["P", "7", "12", "13", "13b", "13c", "14", "15", "16", "17", "E"],
              "boundary chapters are %s" % seen)
        order = TL.ORDER
        seq = [b["timeline_sid"] for b in summary["boundaries"]]
        check(all(order.index(seq[i]) <= order.index(seq[i + 1]) for i in range(len(seq) - 1)),
              "timeline moves backwards across boundaries: %s" % seq)
        check([b["beats_so_far"] for b in summary["boundaries"]] ==
              [0, 53, 120, 128, 137, 146, 156, 164, 171, 179, 214],
              "boundary beat counts are %s"
              % [b["beats_so_far"] for b in summary["boundaries"]])
    except AssertionError as exc:
        errors.append("walk_campaign failed: %s" % exc)
    return errors


def main():
    print("== full campaign walk: P -> E, 214 beats, one save ==")
    errors = validate_campaign()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    summary = walk_campaign()
    for line in summary_lines(summary):
        print(line)
    print("PASSED: 214 beats, 25 chapters, walk P/S0 -> ch. E/S5, headache 100 (capped), ending The Witness (main path only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
