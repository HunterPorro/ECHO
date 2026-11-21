"""Offline validation for the Sprint 1 deepening pass — runs WITHOUT Unreal.

    python3 deepen_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.deepen_validate   # from Content/Python/

Why this file exists instead of a new section in echo_validate.py:
echo_validate.py is owned by the parallel historic-quests tranche right
now, so this sprint does NOT edit it. This validator covers the new
intro / Trial 1 work and then runs echo_validate.main() as a whole-tree
check, with one KNOWN exception it reports instead of failing on:
echo_validate._trial1 still expects 12 Trial 1 beats (B01..B12); this
pass makes it 20 (B01..B12a). That is a 3-line update to _trial1 once
the sibling tranche lands — the exact fix is printed by this validator
and in the sprint report. Any other echo_validate failure IS a failure
here.

Checks (all data, no editor):
    1. the intro still passes (intro_validate.main) — 33 beats, 39 triggers
    2. Trial 1: 20 beats in order, every trigger exists / names its beat /
       sits in bounds, checkpoints + companions in bounds, B09/B10 still
       staged, B12a (not B12) closes the slice and hands off to chapter 7
    3. dialogue: every new choice normalises, every deepen effect sets its
       flag in the shared GameState (real picks, not tone-only), and every
       `reads_flags` entry is produced by an earlier beat's effect
    4. puzzles: R03a / T02a / B08a solve right and wrong after the deepen
       merge, with distinct link targets and exactly one right pick
    5. patrols: validate_patrols() passes and the 10 new patrols sit
       inside their maps (gala / home / funeral / lab / Trial 1)
    6. lighting: after the deepen merge, validate_lighting() passes and
       the new beat entries boost the right light
    7. subtitles + VO cover the new dialogue beats, B03a included
    8. dressing: validate_visual_design() passes (88 items after the rescue pass)

The whole-tree check (echo_validate.main()) runs FIRST, before any
deepen registration mutates the shared globals. Its failures are
sorted into three buckets: this sprint's 3 known-stale _trial1 lines
(tolerated, fix printed), the sibling tranches' in-progress lines
(tolerated, listed), and anything else (a real failure here).

Exit code 0 = all checks pass (modulo the tolerated lines above, which
are listed, not hidden).
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import accessibility as AC
from echo_kit import audio as AU
from echo_kit import deepen as DP
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import intro_beats as IB
from echo_kit import intro_validate as IV
from echo_kit import lighting as LT
from echo_kit import patrols as PT
from echo_kit import puzzles as PZ
from echo_kit import trial1_beats as TB
from echo_kit import visual_design as VD

FAILURES = []

# The known-stale echo_validate._trial1 lines (see module docstring).
# These are the ONLY echo_validate failures this validator tolerates
# from this sprint.
KNOWN_STALE = {
    "trial1 has 20 beats, expected 12",
    "trial1 beat ids are not B01..B12 in order",
    "last trial1 beat is not B12",
}

# echo_validate failures from the sibling tranches' in-progress work,
# verified not to be caused by this sprint (they fail on a clean checkout
# of this sprint's files too — see the sprint report). Listed, not hidden;
# they do not fail this validator, and they belong to the sibling tranches.
SIBLING_KNOWN = {
    "anchor R1 names unknown map L_Anchor_Changan",
    "anchor R2 names unknown map L_Anchor_Steppe",
}
# The subtitled-beats count in echo_validate._accessibility is a stale
# hard-code (40) that both sibling tranches keep outgrowing as they add
# dialogue beats — the number itself moves between runs, so match it by
# prefix, not by exact string.
SIBLING_KNOWN_PREFIXES = ("subtitled beats are ",)

# Trial 1 map bounds (trial1.py) and the parked-companion sentinel.
T1_BOUNDS = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)
PARKED = (-5000.0, -5000.0, -4000.0, 0.0)

EXPECTED_INTRO_BEATS = ["P01", "P01a", "P02", "P02a", "P03", "P04", "P05",
                        "I01", "I01a", "I02", "I02a", "I03",
                        "R01", "R01a", "R02", "R02a", "R03", "R03a",
                        "A01", "A02", "A02a", "A03", "A04",
                        "T01", "T02", "T02a", "T03", "T03a",
                        "S01", "S01a", "S02", "S03", "S04"]
EXPECTED_T1_BEATS = ["B01", "B01a", "B02", "B02a", "B03", "B03a", "B04", "B04a",
                     "B05", "B05a", "B06", "B07", "B07a", "B08", "B08a",
                     "B09", "B10", "B11", "B12", "B12a"]


def check(cond, msg):
    if not cond:
        FAILURES.append(msg)
    return cond


def inside2(pt, bounds, name):
    mnx, mxx, mny, mxy = bounds[0], bounds[1], bounds[2], bounds[3]
    ok = mnx <= pt[0] <= mxx and mny <= pt[1] <= mxy
    check(ok, "%s %s is outside bounds %s" % (name, pt, bounds))
    return ok


def _intro():
    print("-- deepen intro: 33 beats, 39 triggers, new dialogue + puzzles --")
    check([b["id"] for b in IB.BEATS] == EXPECTED_INTRO_BEATS,
          "intro beat order is %s" % [b["id"] for b in IB.BEATS])
    check(len(IB.TRIGGERS) == 39, "intro triggers are %d, expected 39" % len(IB.TRIGGERS))
    for bid in ("P01a", "P02a", "I01a", "I02a", "R01a", "R02a", "R03a",
                "A02a", "T02a", "T03a", "S01a"):
        b = IB.beat(bid)
        check(b is not None, "new intro beat %s missing" % bid)
        if b is None:
            continue
        trig = IB.TRIGGERS.get(b["trigger"])
        check(trig is not None and trig[3] == bid, "%s trigger %s wrong" % (bid, b["trigger"]))
    # the new dialogue beats are dialogue beats with real entries
    for bid in ("P02a", "I01a", "R01a", "R02a", "S01a"):
        trig = IB.TRIGGERS[IB.beat(bid)["trigger"]]
        check(trig[0] == "dialogue", "%s trigger is %s, expected dialogue" % (bid, trig[0]))
        check(bid in IB.DIALOGUE, "%s has no DIALOGUE entry" % bid)
    # the new puzzle beats name their puzzle in the trigger
    for bid in ("R03a", "T02a"):
        trig = IB.TRIGGERS[IB.beat(bid)["trigger"]]
        check((trig[5] or {}).get("puzzle"), "%s trigger does not name its puzzle" % bid)


def _trial1():
    print("-- deepen trial1: 20 beats, B12a closes the slice --")
    check([b["id"] for b in TB.BEATS] == EXPECTED_T1_BEATS,
          "trial1 beat order is %s" % [b["id"] for b in TB.BEATS])
    check(len(TB.TRIGGERS) == 29, "trial1 triggers are %d, expected 29" % len(TB.TRIGGERS))
    for b in TB.BEATS:
        trig = TB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], T1_BOUNDS, "%s trigger %s" % (b["id"], b["trigger"]))
        inside2(b["checkpoint"], T1_BOUNDS, "%s checkpoint" % b["id"])
        for name, pos in b.get("companions", {}).items():
            if tuple(pos) != PARKED:
                inside2(pos, T1_BOUNDS, "%s companion %s" % (b["id"], name))
    # B12a, not B12, closes the slice and hands off to chapter 7
    check(TB.BEATS[-1]["id"] == "B12a", "last trial1 beat is not B12a")
    check("TRIAL 1 - COMPLETE" in TB.beat("B12a")["on_done"],
          "B12a does not carry the TRIAL 1 - COMPLETE line")
    check("TRIAL 1 - COMPLETE" not in TB.beat("B12")["on_done"],
          "B12 still carries the TRIAL 1 - COMPLETE line")
    check(TB.beat("B12")["trigger"] == "TRG_B12_Aftermath", "B12 trigger wrong")
    check(TB.beat("B12a")["trigger"] == "TRG_B12a_Ledger", "B12a trigger wrong")
    # B09/B10 are still staged, and the critical path is unchanged
    for bid in ("B09", "B10"):
        check(bool(TB.beat(bid).get("stages")), "%s lost its stages" % bid)
    check(TB.ROUTE[-1] == (1960, -1080), "ROUTE no longer ends in the kitchen")
    check(TB.ROUTE_AFTERMATH[-1] == (980, 760), "ROUTE_AFTERMATH no longer ends at the Lucky Star")
    # the new dialogue / puzzle beats
    check(TB.TRIGGERS[TB.beat("B03a")["trigger"]][0] == "dialogue",
          "B03a trigger is not a dialogue trigger")
    check("B03a" in TB.DIALOGUE, "B03a has no DIALOGUE entry")
    check((TB.TRIGGERS[TB.beat("B08a")["trigger"]][5] or {}).get("puzzle") == "photo",
          "B08a trigger does not name the photo puzzle")


def _dialogue():
    print("-- deepen dialogue: real picks, flags, reads_flags chain --")
    DP.register()
    try:
        from echo_kit import historic_beats as HB
        historic = HB.DIALOGUE
    except Exception:
        historic = {}
    from echo_kit import anchors_beats as AB
    from echo_kit import josh_beats as JB
    from echo_kit import quest_beats as QB
    from echo_kit import trials_beats as TRB
    errors = DLG.validate_dialogue(IB.DIALOGUE, QB.DIALOGUE, JB.DIALOGUE,
                                   TRB.DIALOGUE, AB.DIALOGUE,
                                   trial1_dialogue=TB.DIALOGUE,
                                   historic_dialogue=historic)
    # The sibling tranches are editing dialogue.py concurrently: an
    # effect can land before its dialogue entry (R1B.2/R2B.2 did, mid-run).
    # Drop "unknown beat" errors for beats that exist in NO dialogue
    # table this validator knows — those are sibling mid-edit artifacts,
    # not this sprint's. Errors naming a beat in a known table are kept:
    # a deepen effect whose dialogue entry was missing would fail here.
    known_beats = (set(IB.DIALOGUE) | set(QB.DIALOGUE) | set(JB.DIALOGUE)
                   | set(TRB.DIALOGUE) | set(AB.DIALOGUE) | set(TB.DIALOGUE)
                   | set(historic) | {b["id"] for b in IB.BEATS}
                   | {b["id"] for b in TB.BEATS})
    kept = []
    for e in errors:
        if e.startswith("CHOICE_EFFECTS names unknown beat "):
            bid = e.rsplit(" ", 1)[-1]
            if bid not in known_beats:
                print("   (sibling in-progress, ignored: %s — its dialogue entry has not landed yet)" % e)
                continue
        kept.append(e)
    FAILURES.extend(kept)
    # every deepen effect fires on a real pick and lands in the save
    picks = [("P02a", "announce", "board_announce_now"),
             ("P02a", "hold", "board_hold_release"),
             ("I01a", "warn", "driver_warned"),
             ("I01a", "dismiss", "driver_dismissed"),
             ("R01a", "open", "police_told"),
             ("R01a", "guarded", "police_held_back"),
             ("R02a", "vow", "promise_justice"),
             ("R02a", "remember", "promise_remember"),
             ("S01a", "honest", "crew_told_truth"),
             ("S01a", "cover", "crew_told_cover"),
             ("B03a", "nod", "cop_nodded"),
             ("B03a", "look_away", "cop_wary")]
    for bid, tag, flag in picks:
        gs = GS.GameState()
        raw = IB.DIALOGUE.get(bid) or TB.DIALOGUE.get(bid)
        order = "text_response_tag" if bid in IB.DIALOGUE else "tag_text_response"
        s = DLG.open_session(bid, raw, order)
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set flag %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    # reads_flags: every flag a beat reads is produced by an EARLIER beat
    flag_producer = {}
    for (bid, _tag), eff in DLG.CHOICE_EFFECTS.items():
        if eff.get("flag"):
            flag_producer.setdefault(eff["flag"], []).append(bid)
    for beats, label in ((IB.BEATS, "intro"), (TB.BEATS, "trial1")):
        order = {b["id"]: i for i, b in enumerate(beats)}
        for b in beats:
            for flag in b.get("reads_flags", []):
                producers = flag_producer.get(flag, [])
                check(bool(producers), "%s reads flag %s, produced by no choice"
                      % (b["id"], flag))
                check(any(p in order and order[p] < order[b["id"]] for p in producers),
                      "%s reads flag %s, but no producer comes before it" % (b["id"], flag))


def _puzzles():
    print("-- deepen puzzles: R03a / T02a / B08a solve right and wrong --")
    DP.register()
    for bid in ("R03a", "T02a", "B08a"):
        check(bid in PZ.PUZZLES, "deepen puzzle %s not registered" % bid)
    # link puzzles: distinct targets, wrong links rejected, right links complete
    for bid, items in (("R03a", DP.TIP_CALLS), ("B08a", DP.PHOTO_ITEMS)):
        targets = [c for _l, c in items.values()]
        check(len(set(targets)) == len(targets), "%s links do not map to distinct targets" % bid)
        s = PZ.open_session(bid)
        first = next(iter(items))
        ok, _m = s.link(first, "coincidence" if bid == "R03a" else "stranger")
        check(not ok and s.wrong == 1, "%s accepted a wrong link" % bid)
        for sid, (_l, c) in items.items():
            ok, _m = s.link(sid, c)
            check(ok, "%s rejected the right link for %s" % (bid, sid))
        check(s.done, "%s did not complete after 3 right links" % bid)
    # pick puzzle: wrong file rejected, right file completes
    s = PZ.open_session("T02a")
    ok, _m = s.pick("newspaper")
    check(not ok and s.wrong == 1, "T02a accepted the wrong drawer item")
    ok, _m = s.pick("torn_edge")
    check(ok and s.done, "T02a did not complete on torn_edge")
    check([f for f, (_l, ok) in DP.DRAWER_ITEMS.items() if ok] == ["torn_edge"],
          "T02a has the wrong correct item")


def _patrols():
    print("-- deepen patrols: routes run, new patrols in bounds --")
    FAILURES.extend(PT.validate_patrols())
    for name, map_name in (("gala_press", IB.MAP_GALA), ("gala_guest1", IB.MAP_GALA),
                           ("gala_guest2", IB.MAP_GALA),
                           ("home_driver", IB.MAP_HOME),
                           ("funeral_mourner", IB.MAP_FUNERAL),
                           ("lab_crew_priya", IB.MAP_LAB), ("lab_crew_owen", IB.MAP_LAB)):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), IB.MAP_BOUNDS[map_name][:4], "patrol %s waypoint" % name)
    for name in ("t1_officer", "t1_owner", "t1_son"):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), T1_BOUNDS[:4], "patrol %s waypoint" % name)
    # new patrols sit on the beats they serve (waypoints reuse trigger centres)
    check(PT.PATROLS["gala_press"]["waypoints"][0][:2] == IB.TRIGGERS["TRG_P01a_PressPit"][1][:2],
          "gala_press does not start on the P01a trigger")
    check(PT.PATROLS["lab_crew_priya"]["waypoints"][0][:2] == IB.TRIGGERS["TRG_S01a_Crew"][1][:2],
          "lab_crew_priya does not start on the S01a trigger")
    check(PT.PATROLS["t1_officer"]["waypoints"][1][:2] == TB.TRIGGERS["TRG_B03a_Cop"][1][:2],
          "t1_officer does not pass the B03a trigger")


def _lighting():
    print("-- deepen lighting: merged beat entries, right light boosted --")
    DP.register()
    from echo_kit import echo_validate as EV
    intro_lights = EV._lights_from_source("intro_levels.py", "LIGHTS")
    hub_lights = EV._lights_from_source("hub_levels.py", "LIGHTS")
    josh_lights = EV._lights_from_source("josh_levels.py", "LIGHTS")
    trials_lights = EV._lights_from_source("trials_levels.py", "LIGHTS")
    anchors_lights = EV._lights_from_source("anchors_levels.py", "LIGHTS")
    historic_lights = EV._lights_from_source("historic_levels.py", "LIGHTS")
    rivers_lights = EV._lights_from_source("rivers_levels.py", "LIGHTS")
    from echo_kit import anchors_beats as AB
    from echo_kit import historic_beats as HB
    from echo_kit import josh_beats as JB
    from echo_kit import quest_beats as QB
    from echo_kit import rivers_beats as RB
    from echo_kit import trials_beats as TRB
    FAILURES.extend(LT.validate_lighting(intro_lights, hub_lights, IB.BEATS, QB.BEATS,
                                         JB.BEATS, josh_lights, TRB.BEATS, trials_lights,
                                         AB.BEATS, anchors_lights, HB.BEATS, historic_lights,
                                         RB.BEATS, rivers_lights))
    plan = dict((label, new) for label, _base, _m, new in
                LT.beat_light_plan(IB.MAP_HOME, "R03a", intro_lights[IB.MAP_HOME]))
    check(plan["GarageWorkLamp"] > plan["HallLamp"], "R03a did not boost the board lamp over the hall lamp")
    # S01a: the control room is boosted relative to the portal (the
    # portal's base is brighter in absolute terms, so compare multipliers).
    mults = dict((label, m) for label, _base, m, _new in
                 LT.beat_light_plan(IB.MAP_LAB, "S01a", intro_lights[IB.MAP_LAB]))
    check(mults["ControlRoom"] > mults["PortalCore"],
          "S01a did not boost the control room over the portal")


def _subs_vo():
    print("-- deepen subtitles + VO: new dialogue beats covered, B03a included --")
    FAILURES.extend(AC.validate_accessibility())
    FAILURES.extend(AU.validate_audio())
    for bid in ("P02a", "I01a", "R01a", "R02a", "S01a", "B03a"):
        caps = AC.subtitle_for(bid)
        check(bool(caps), "no subtitles for %s" % bid)
        check(bid in AU.vo_lines(), "no VO lines for %s" % bid)
    check(AC.subtitle_for("P02a")[0]["speaker"] == "Marlow", "P02a speaker is not Marlow")
    check(AC.subtitle_for("B03a")[0]["speaker"] == "Officer", "B03a speaker is not Officer")


def _dressing():
    print("-- deepen dressing: 88 items, all in bounds --")
    FAILURES.extend(VD.validate_visual_design())
    total = sum(len(v) for v in VD.DRESSING.values())
    check(total == 88, "dressing has %d items, expected 88" % total)


def main():
    print("== deepen_validate: Sprint 1 intro + Trial 1 deepening ==")
    # Whole-tree check FIRST, before any deepen registration: register()
    # mutates the shared dialogue/puzzle globals, and echo_validate's
    # own checks expect the un-merged sets (its _dialogue does not pass
    # trial1_dialogue, its _puzzles expects the base PUZZLES keys).
    print("-- whole tree: echo_validate (known-stale + sibling lines tolerated) --")
    try:
        from echo_kit import echo_validate as EV
        EV.FAILURES.clear()
        EV.main()
        def _is_sibling(f):
            return f in SIBLING_KNOWN or any(f.startswith(p) for p in SIBLING_KNOWN_PREFIXES)
        extra = [f for f in EV.FAILURES if f not in KNOWN_STALE and not _is_sibling(f)]
        if extra:
            FAILURES.extend("echo_validate: " + f for f in extra)
        else:
            stale = [f for f in EV.FAILURES if f in KNOWN_STALE]
            sib = [f for f in EV.FAILURES if _is_sibling(f)]
            print("   echo_validate: %d known-stale _trial1 line(s) tolerated (this sprint):" % len(stale))
            for f in stale:
                print("     - " + f)
            print("   FIX once the sibling tranche lands: echo_validate._trial1 —")
            print("     expect 20 beats %s, last beat B12a, B12a closes the slice."
                  % EXPECTED_T1_BEATS)
            if sib:
                print("   echo_validate: %d sibling in-progress line(s) tolerated (not this sprint):" % len(sib))
                for f in sib:
                    print("     - " + f)
    except Exception as exc:
        FAILURES.append("echo_validate could not run: %s" % exc)
    IV.main()
    FAILURES.extend(IV.FAILURES)
    _intro()
    _trial1()
    _dialogue()
    _puzzles()
    _patrols()
    _lighting()
    _subs_vo()
    _dressing()
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("PASSED: deepen intro (33 beats) + trial1 (20 beats) + dialogue flags + "
          "puzzles + patrols + lighting + subtitles/VO + dressing (echo_validate "
          "clean apart from the tolerated _trial1 / sibling lines above)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
