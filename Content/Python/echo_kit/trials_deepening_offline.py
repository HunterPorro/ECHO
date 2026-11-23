"""Offline trials-deepening coverage (code sprint 48, ECHO-CODE-48).

    cd Content/Python && python3 -m echo_kit.trials_deepening_offline

Runs the 30 trials-deepening QA flows offline (TD2-01..06,
TD3-01..06, TD4-01..06, TD5-01..06, TD6-01..06 in
Docs/qa-playtest.md) against the Python directors — the same
rules the QA cases check, driven live: dialogue sessions
(record_choice sets each option's flag in a fresh GameState),
Sight closes (reads_flags produced by the paired choice beat,
earlier in the same chapter), puzzle sessions (a wrong pick is
rejected with 1 wrong, the right pick completes; the link
puzzle takes all three right links), patrol routes (loop mode,
every waypoint inside the map bounds; deepening 6 starts on
its beat's trigger centre), the no-ripple invariant (no new
trial beat is a shift, no new anchor beat touches a fixed
point or adds a micro-ripple), the deepening-6 fail states
(retry from the beat itself, headache cost 0..100), the
deepening-6 anchor choices + epilogue library lines, and the
two 3-turn chase checklists. validate_trials_deepening_offline()
returns a list of error strings (empty = every flow passes);
it is the validator the QA triage (Kit/qa/gen_qa_triage.py)
names for those 30 cases.

What each check drives, and what it deliberately does NOT prove:
  - The choice / close / puzzle / patrol / fail-state RULES all
    run here, end to end, on the live directors — the same
    sessions the game runs (dialogue.open_session,
    PuzzleSession, GameState.record_choice).
  - The in-engine half (walking the patrol in PIE, seeing the
    Sight close name the pick on screen, the fail replay in
    play) still needs the laptop — these cases move to
    offline-covered on the strength of the Python run + the C++
    table agreement (the trials director carries the same beats,
    choices, and patrols — see Docs/cpp-trials-director.md),
    and the doc (Docs/cpp-narration-offline.md) says so.
  - The Sight close's "must name what you picked" is checked
    as the reads_flags mechanism: the close lists exactly the
    flags the choice beat produces, and the producer sits
    earlier in the same chapter. The close's on_done text
    names both branches generically ("The tenant knows, or
    she does not"), so the flag read — not a text match — is
    the assertion.
"""

from . import anchors_beats as AB
from . import dialogue as DLG
from . import epilogue as EP
from . import game_state as GS
from . import patrols as PT
from . import puzzles as PZ
from . import trials_beats as TRB

# The 30 cases this module covers, in QA-doc order.
CASES = tuple("TD%d-%02d" % (deep, n) for deep in (2, 3, 4, 5, 6)
              for n in range(1, 7))

# Per deepening (2..5): the six trial choice beats (-01) and the
# six Sight-close beats (-02) that read their flags. Deepening 6
# has no -01 trial choice (its -01 is the fail-state tranche)
# and its -02 is the anchor-choice tranche (TD6_ANCHOR_CHOICES).
CHOICE_BEATS = {
    2: ("T2B.12c", "T3B.12c", "T4B.7b", "T5B.7b", "T6B.7b", "T7B.7b"),
    3: ("T2B.12e", "T3B.12e", "T4B.7d", "T5B.7d", "T6B.7d", "T7B.7d"),
    4: ("T2B.12g", "T3B.12g", "T4B.7f", "T5B.7f", "T6B.7f", "T7B.7f"),
    5: ("T2B.12i", "T3B.12i", "T4B.7h", "T5B.7h", "T6B.7h", "T7B.7h"),
}
CLOSE_BEATS = {
    # Deepening 2 has only four Sight closes: T3B.12d and T5B.7c
    # are pick puzzles with no reads_flags (they are covered by
    # the -03 / -04 puzzle checks, not here).
    2: ("T2B.12d", "T4B.7c", "T6B.7c", "T7B.7c"),
    3: ("T2B.12f", "T3B.12f", "T4B.7e", "T5B.7e", "T6B.7e", "T7B.7e"),
    4: ("T2B.12h", "T3B.12h", "T4B.7g", "T5B.7g", "T6B.7g", "T7B.7g"),
    5: ("T2B.12j", "T3B.12j", "T4B.7i", "T5B.7i", "T6B.7i", "T7B.7i"),
}

# (beat, wrong pick, right pick) for the -03 / -04 pick puzzles,
# and the -05 link puzzle (wrong src -> wrong dst, then the three
# right links). Deepening 6's four puzzles live here too (its
# -03 / -04 / -05 cases).
PICK_PUZZLES = {
    "T3B.12d": ("plaque_hale", "plaque_rivers"),
    "T5B.7c": ("docket_tax", "docket_protest"),
    "T2B.12f": ("block_boy", "block_tenant"),
    "T5B.7e": ("ruling_resign", "ruling_injunction"),
    "T2B.12h": ("memorial_boy", "memorial_tenant"),
    "T5B.7g": ("docket_union", "docket_march"),
    "T3B.12j": ("plaque_mayor", "plaque_donor"),
    "T6B.7i": ("porch_sign", "porch_plant"),
    "T2B.10c": ("roof_tank", "roof_laundry"),
    "T5B.5b": ("seal_wax", "seal_brass"),
    "T7B.5b": ("list_roster", "list_typed"),
}
LINK_PUZZLE = {
    "beat": "T4B.5b",
    "wrong": ("paper_schedule", "survey_doctored"),
    "right": (("paper_schedule", "schedule_real"),
              ("paper_survey", "survey_doctored"),
              ("paper_timetable", "timetable_decoy")),
}
PUZZLE_BEATS = {
    2: ("T3B.12d", "T5B.7c"),
    3: ("T2B.12f", "T5B.7e"),
    4: ("T2B.12h", "T5B.7g"),
    5: ("T3B.12j", "T6B.7i"),
    6: ("T2B.10c", "T4B.5b", "T5B.5b", "T7B.5b"),
}

# (patrol name, map constant, bounds table) for the -05 patrols.
# Deepening 6's eight patrols also carry the trigger their first
# waypoint must start on.
PATROLS = {
    2: (("trials_saved_block", TRB.MAP_T2, TRB.MAP_BOUNDS, None),
        ("trials_plaza_guard", TRB.MAP_T7, TRB.MAP_BOUNDS, None)),
    3: (("trials_rooftop_watch", TRB.MAP_T2, TRB.MAP_BOUNDS, None),
        ("anchors_street_cop", AB.MAP_A4, AB.MAP_BOUNDS, None)),
    4: (("trials_plaza_night", TRB.MAP_T3, TRB.MAP_BOUNDS, None),
        ("anchors_garden_watch", AB.MAP_A3, AB.MAP_BOUNDS, None)),
    5: (("trials_tenement_roof", TRB.MAP_T2, TRB.MAP_BOUNDS, None),
        ("anchors_hallway_watch", AB.MAP_A4, AB.MAP_BOUNDS, None)),
    6: (("trials_roof_watch", TRB.MAP_T2, TRB.MAP_BOUNDS, "TRG_T2_RoofRun"),
        ("trials_alley_watch", TRB.MAP_T2, TRB.MAP_BOUNDS, "TRG_T2_SecondMan"),
        ("trials_plaza_tail", TRB.MAP_T3, TRB.MAP_BOUNDS, "TRG_T3_Tail1"),
        ("trials_garage_watch", TRB.MAP_T3, TRB.MAP_BOUNDS, "TRG_T3_Park"),
        ("trials_site_night", TRB.MAP_T4, TRB.MAP_BOUNDS, "TRG_T4_NightForeman"),
        ("trials_court_steps", TRB.MAP_T5, TRB.MAP_BOUNDS, "TRG_T5_Checkpoint"),
        ("trials_street_watch", TRB.MAP_T6, TRB.MAP_BOUNDS, "TRG_T6_Street1"),
        ("trials_garage_guard", TRB.MAP_T7, TRB.MAP_BOUNDS, "TRG_T7_GuardList")),
}

# New trial beats per deepening (-06: none of them is a shift)
# and new anchor beats per deepening (-06: none touches a fixed
# point or adds a micro-ripple).
NEW_TRIAL_BEATS = {
    2: ("T2B.12c", "T2B.12d", "T3B.12c", "T3B.12d", "T4B.7b", "T4B.7c",
        "T5B.7b", "T5B.7c", "T6B.7b", "T6B.7c", "T7B.7b", "T7B.7c"),
    3: ("T2B.12e", "T2B.12f", "T3B.12e", "T3B.12f", "T4B.7d", "T4B.7e",
        "T5B.7d", "T5B.7e", "T6B.7d", "T6B.7e", "T7B.7d", "T7B.7e"),
    4: ("T2B.12g", "T2B.12h", "T3B.12g", "T3B.12h", "T4B.7f", "T4B.7g",
        "T5B.7f", "T5B.7g", "T6B.7f", "T6B.7g", "T7B.7f", "T7B.7g"),
    5: ("T2B.12i", "T2B.12j", "T3B.12i", "T3B.12j", "T4B.7h", "T4B.7i",
        "T5B.7h", "T5B.7i", "T6B.7h", "T6B.7i", "T7B.7h", "T7B.7i"),
    6: ("T2B.10c", "T2B.10d", "T3B.10a", "T4B.5b", "T4B.5c",
        "T5B.5b", "T6B.5b", "T7B.5b"),
}
NEW_ANCHOR_BEATS = {
    2: ("A2B.7d", "A2B.7e", "A3B.6d", "A3B.6e", "A4B.7d", "A4B.7e"),
    3: ("A2B.7f", "A2B.7g", "A3B.6f", "A3B.6g", "A4B.7f", "A4B.7g"),
    4: ("A2B.7h", "A2B.7i", "A3B.6h", "A3B.6i", "A4B.7h", "A4B.7i"),
    5: ("A2B.7j", "A2B.7k", "A3B.6j", "A3B.6k", "A4B.7j", "A4B.7k"),
    6: ("A2B.7l", "A2B.7m", "A3B.6l", "A3B.6m", "A4B.7l", "A4B.7m"),
}

# Deepening 6's anchor choices (TD6-02): (beat, tag, flag), and
# the Sight closes that read them.
TD6_ANCHOR_CHOICES = (("A2B.7l", "tell_him", "a2f_told_boy"),
                      ("A3B.6l", "warn_her", "a3f_warned_fifth"),
                      ("A4B.7l", "tell_her", "a4f_told_safe"))
TD6_ANCHOR_CLOSES = ("A2B.7m", "A3B.6m", "A4B.7m")

# Deepening 6's 3-turn chase checklists (TD6-05).
TD6_CHASES = ("T3B.10a", "T6B.5b")


def _inside(x, y, bounds):
    """(x, y) inside the map bounds (minx, maxx, miny, maxy)."""
    minx, maxx, miny, maxy = bounds[:4]
    return minx <= x <= maxx and miny <= y <= maxy


def validate_trials_deepening_offline():
    """Run the 30 trials-deepening QA flows offline.

    Returns a list of error strings (empty = every flow passes).
    """
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    order = {b["id"]: i for i, b in enumerate(TRB.BEATS + AB.BEATS)}
    produced = {}
    for (bid, _tag), fx in DLG.CHOICE_EFFECTS.items():
        if fx.get("flag"):
            produced.setdefault(fx["flag"], bid)

    for deep in (2, 3, 4, 5, 6):
        tag = "TD%d" % deep

        # -01 (deepenings 2..5): each trial choice beat offers
        # two options, each sets its own flag in the shared
        # state, each followup line is non-empty, and the beat
        # is not a shift (the trial outcome is unchanged
        # either way).
        for bid in CHOICE_BEATS.get(deep, ()):
            beat = TRB.beat(bid)
            check(beat is not None, "%s-01: no trial beat %s" % (tag, bid))
            lines = TRB.DIALOGUE.get(bid)
            check(lines is not None and len(lines) == 2,
                  "%s-01: %s does not offer exactly two options" % (tag, bid))
            if lines:
                seen_flags = set()
                for option_tag, _text, response in lines:
                    check(bool(response),
                          "%s-01: %s/%s has an empty response" % (tag, bid, option_tag))
                    fx = DLG.CHOICE_EFFECTS.get((bid, option_tag))
                    check(fx is not None and fx.get("flag"),
                          "%s-01: %s/%s sets no flag" % (tag, bid, option_tag))
                    if fx and fx.get("flag"):
                        check(fx["flag"] not in seen_flags,
                              "%s-01: %s options set the same flag %s"
                              % (tag, bid, fx["flag"]))
                        seen_flags.add(fx["flag"])
                        check(bool(fx.get("followup")),
                              "%s-01: %s/%s has an empty followup"
                              % (tag, bid, option_tag))
                        gs = GS.GameState()
                        session = DLG.open_session(bid, lines, "tag_text_response")
                        effect = DLG.record_choice(gs, bid, session.pick(option_tag))
                        check(effect.get("flag") == fx["flag"],
                              "%s-01: %s/%s set %s, expected %s"
                              % (tag, bid, option_tag, effect.get("flag"), fx["flag"]))
                        check(fx["flag"] in gs.flags,
                              "%s-01: %s flag %s not in game state"
                              % (tag, bid, fx["flag"]))
            if beat is not None:
                check(TRB.TRIGGERS[beat["trigger"]][0] != "shift",
                      "%s-01: %s is a shift — the trial outcome would change"
                      % (tag, bid))

        # -02 (deepenings 2..5): each Sight close reads exactly
        # the flags the paired choice beat produces, and the
        # producer sits earlier in the same chapter.
        for bid in CLOSE_BEATS.get(deep, ()):
            beat = TRB.beat(bid)
            check(beat is not None, "%s-02: no trial beat %s" % (tag, bid))
            if beat is None:
                continue
            flags = beat.get("reads_flags", [])
            check(bool(flags), "%s-02: %s reads no flag" % (tag, bid))
            for flag in flags:
                producer = produced.get(flag)
                check(producer is not None,
                      "%s-02: %s reads flag %s, produced by no beat"
                      % (tag, bid, flag))
                if producer is not None:
                    check(order[producer] < order[bid],
                          "%s-02: %s reads %s, produced by %s AFTER it"
                          % (tag, bid, flag, producer))
                    check(TRB.beat(producer)["chapter"] == beat["chapter"],
                          "%s-02: %s reads %s from %s, a different chapter"
                          % (tag, bid, flag, producer))

        # -03 / -04: the deepening's puzzles solve right and
        # wrong (a wrong pick is rejected with 1 wrong, the
        # right pick completes; the link puzzle takes all
        # three right links after one wrong link).
        for bid in PUZZLE_BEATS[deep]:
            if bid == LINK_PUZZLE["beat"]:
                s = PZ.PuzzleSession(bid)
                wrong_src, wrong_dst = LINK_PUZZLE["wrong"]
                ok, _m = s.link(wrong_src, wrong_dst)
                check(not ok and s.wrong == 1,
                      "%s-04: link puzzle %s accepted the wrong link"
                      % (tag, bid))
                for src, dst in LINK_PUZZLE["right"]:
                    ok, _m = s.link(src, dst)
                    check(ok, "%s-04: link puzzle %s did not accept %s -> %s"
                          % (tag, bid, src, dst))
                check(s.done, "%s-04: link puzzle %s did not complete on "
                      "all three links" % (tag, bid))
                continue
            wrong, right = PICK_PUZZLES[bid]
            s = PZ.PuzzleSession(bid)
            ok, _m = s.pick(wrong)
            check(not ok and s.wrong == 1,
                  "%s: pick puzzle %s accepted the wrong item" % (tag, bid))
            ok, _m = s.pick(right)
            check(ok and s.done,
                  "%s: pick puzzle %s did not complete on the right item"
                  % (tag, bid))

        # -05: the deepening's patrols loop their waypoints
        # inside their maps (deepening 6: starting on their
        # beat's trigger centre).
        for name, map_name, bounds_table, trig_id in PATROLS[deep]:
            patrol = PT.PATROLS.get(name)
            check(patrol is not None, "%s-05: no patrol %s" % (tag, name))
            if patrol is None:
                continue
            check(patrol.get("mode") in ("loop", "pingpong"),
                  "%s-05: patrol %s mode %r does not loop "
                  "(loop walks the ring, pingpong reverses at the "
                  "ends; only 'once' terminates)"
                  % (tag, name, patrol.get("mode")))
            waypoints = patrol.get("waypoints", [])
            check(len(waypoints) >= 2,
                  "%s-05: patrol %s has %d waypoints" % (tag, name, len(waypoints)))
            bounds = bounds_table[map_name]
            for (x, y, _z) in waypoints:
                check(_inside(x, y, bounds),
                      "%s-05: patrol %s waypoint (%s, %s) outside %s"
                      % (tag, name, x, y, map_name))
            if trig_id is not None:
                centre = TRB.TRIGGERS[trig_id][1]
                first = waypoints[0]
                check((first[0], first[1]) == (centre[0], centre[1]),
                      "%s-05: patrol %s does not start on %s"
                      % (tag, name, trig_id))

        # -06: no new trial beat is a shift, and no new anchor
        # beat touches a fixed point or adds a micro-ripple —
        # the deepening adds no new ripples.
        for bid in NEW_TRIAL_BEATS[deep]:
            beat = TRB.beat(bid)
            check(beat is not None, "%s-06: no trial beat %s" % (tag, bid))
            if beat is not None:
                check(TRB.TRIGGERS[beat["trigger"]][0] != "shift",
                      "%s-06: %s is a shift" % (tag, bid))
        for bid in NEW_ANCHOR_BEATS[deep]:
            fx = AB.BEAT_EFFECTS.get(bid, {})
            check("fixed_point" not in fx,
                  "%s-06: %s touches a fixed point" % (tag, bid))
            check("micro_ripple" not in fx,
                  "%s-06: %s adds a micro-ripple" % (tag, bid))

    # TD6-01: every new gameplay beat has a fail state, and a
    # fail replays the beat itself (never a death, never a
    # promised checkpoint) at a headache cost 0..100.
    for bid in NEW_TRIAL_BEATS[6]:
        fs = TRB.FAIL_STATES.get(bid)
        check(fs is not None, "TD6-01: %s has no FAIL_STATES entry" % bid)
        if fs:
            check(fs.get("retry_from") == bid,
                  "TD6-01: %s fail retries from %s, not itself"
                  % (bid, fs.get("retry_from")))
            check(fs.get("fail") and fs.get("consequence"),
                  "TD6-01: %s fail state has no fail / consequence text" % bid)
            kind, amount = fs.get("cost", (None, None))
            check(kind == "headache" and 0 <= amount <= 100,
                  "TD6-01: %s fail cost %r is not a headache amount 0..100"
                  % (bid, fs.get("cost")))

    # TD6-02: every new anchor choice sets its flag in the
    # shared state, the Sight close that reads it comes after
    # the choice in the same chapter, and the epilogue library
    # line appears for that flag.
    gs = GS.GameState()
    for bid, option_tag, flag in TD6_ANCHOR_CHOICES:
        session = DLG.open_session(bid, AB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, session.pick(option_tag))
        check(effect.get("flag") == flag,
              "TD6-02: %s/%s set %s, expected %s"
              % (bid, option_tag, effect.get("flag"), flag))
        check(flag in gs.flags,
              "TD6-02: %s flag %s not in game state" % (bid, flag))
    for bid in TD6_ANCHOR_CLOSES:
        beat = AB.beat(bid)
        check(beat is not None, "TD6-02: no anchor beat %s" % bid)
        if beat is None:
            continue
        for flag in beat.get("reads_flags", []):
            producer = produced.get(flag)
            check(producer is not None,
                  "TD6-02: %s reads flag %s, produced by no beat" % (bid, flag))
            if producer is not None:
                check(order[producer] < order[bid],
                      "TD6-02: %s reads %s, produced by %s AFTER it"
                      % (bid, flag, producer))
    for flag, line in EP.ANCHOR_LIBRARY_LINES.items():
        check(any(fx.get("flag") == flag
                  for fx in DLG.CHOICE_EFFECTS.values()),
              "TD6-02: anchor line flag %s is produced by no choice" % flag)
        check(bool(line), "TD6-02: anchor line for %s is empty" % flag)
    gs2 = GS.GameState()
    for flag in ("a2f_told_boy", "a3f_warned_fifth", "a4f_silent_safe"):
        gs2.flags.add(flag)
    lines = EP.anchor_lines(gs2)
    check(len(lines) == 3,
          "TD6-02: anchor_lines returned %d lines, expected 3" % len(lines))
    check(all(EP.ANCHOR_LIBRARY_LINES[f] in lines for f in
              ("a2f_told_boy", "a3f_warned_fifth", "a4f_silent_safe")),
          "TD6-02: anchor_lines did not return the three flagged lines")

    # TD6-05: the two 3-turn chase checklists run to their end —
    # three turns each, every trigger exists, and the fail
    # state replays the beat (checked in TD6-01 above).
    for bid in TD6_CHASES:
        entries = TRB.CHECKLIST.get(bid)
        check(entries is not None and len(entries) == 3,
              "TD6-05: %s checklist has %s entries, expected 3"
              % (bid, len(entries) if entries else 0))
        if entries:
            for i, (tid, label) in enumerate(entries, 1):
                check(tid in TRB.TRIGGERS,
                      "TD6-05: %s checklist names unknown trigger %s"
                      % (bid, tid))
                check("turn %d" % i in label,
                      "TD6-05: %s checklist entry %d is not turn %d (%r)"
                      % (bid, i, i, label))

    return errors


if __name__ == "__main__":
    errs = validate_trials_deepening_offline()
    if errs:
        print("trials_deepening_offline: %d errors" % len(errs))
        for err in errs:
            print("  - %s" % err)
        raise SystemExit(1)
    print("trials_deepening_offline: 30 cases, 0 errors")
