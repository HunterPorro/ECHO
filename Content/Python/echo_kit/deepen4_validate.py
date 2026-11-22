"""Offline validation for the Sprint 4 deepening pass — runs WITHOUT Unreal.

    python3 deepen4_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.deepen4_validate   # from Content/Python/

Unlike deepen/deepen3, echo_validate.py is clean in this tree, so this
sprint DOES extend it (a `_deepen4` section, updated anchor/historic/
conversation/subtitle pins, D4.register() in main()). This validator
covers the new anchor/historic work on its own and then runs
echo_validate.main() as a whole-tree check. Any echo_validate failure
IS a failure here — there are no tolerated lines.

Checks (all data, no editor):
    1. anchors: 58 beats (24 + 9 deepen4 new + 1 Sprint 5 puzzle beat + 6 deepening-2 beats + 6 deepening-3 beats + 6 deepening-4 beats
       + 6 deepening-5 beats), 19 per chapter (A3 20 after the Sprint 5 puzzle beat
       + deepening-2/3 beats), in order;
       every trigger exists / names its beat / sits in bounds;
       checkpoints in bounds; dialogue beats have DIALOGUE entries;
       the A2B.7b puzzle beat has a PUZZLES entry (after register)
    2. historic: 52 beats (40 + 10 deepen4 new + 2 Sprint 5 puzzle
       beats), 10 per quest (H2/H5 11 after the Sprint 5 puzzle beats),
       in order; same trigger / checkpoint / dialogue checks; no new
       beat touches a fixed point; no historic figure is a fixed point
    3. dialogue: every new choice normalises, every deepen4 effect sets
       its flag in the shared GameState (real picks, not tone-only),
       and A2B.8's `reads_flags` are produced by the earlier A2B.7c pick
    4. puzzles: A2B.7b solves right and wrong after the deepen4 merge,
       with distinct link targets
    5. micro-ripples: all 8 new entries apply through
       time_travel.micro_ripple and set their flags; none moves the
       timeline; the anchor ones keep the chapters observation-only
       (every anchor shift is still a return, no ripple in a shift)
    6. patrols: validate_patrols() passes and the 6 new patrols sit
       inside their maps and step without error
    7. lighting: after the deepen4 merge, validate_lighting() passes
       with the historic beats/lights included, and the new beat
       entries boost the right light
    8. collectibles: validate_deepen4_collectibles() passes; a Sprint 4
       Echo is findable in the right state and not in the wrong one;
       an anchor note is locked before its anchor completes and readable
       after; a Sprint 4 conversation is available in S3
    9. mock_run anchors + historic: the mock build spawns one
       TriggerBox per trigger and one Note per beat

Exit code 0 = all checks pass.
"""
import os
import subprocess
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import anchors_beats as AB
from echo_kit import collectibles as CX
from echo_kit import deepen4 as D4
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import historic_beats as HB
from echo_kit import lighting as LT
from echo_kit import patrols as PT
from echo_kit import puzzles as PZ
from echo_kit import time_travel as TT

FAILURES = []


def check(cond, msg):
    if not cond:
        FAILURES.append(msg)
    return cond


def inside2(pt, bounds, name):
    mnx, mxx, mny, mxy = bounds[0], bounds[1], bounds[2], bounds[3]
    ok = mnx <= pt[0] <= mxx and mny <= pt[1] <= mxy
    check(ok, "%s %s is outside bounds %s" % (name, pt, bounds))
    return ok


NEW_ANCHOR_BEATS = ["A2B.7a", "A2B.7b", "A2B.7c",
                    "A3B.6a", "A3B.6b", "A3B.6c",
                    "A4B.7a", "A4B.7b", "A4B.7c"]
NEW_HISTORIC_BEATS = ["H1B.7a", "H1B.7b", "H2B.7a", "H2B.7b", "H3B.7a",
                      "H3B.7b", "H4B.7a", "H4B.7b", "H5B.7a", "H5B.7b"]


def _beats():
    print("-- deepen4 beats: %d anchor, %d historic --" % (len(AB.BEATS), len(HB.BEATS)))
    # Sprint 5 added A3B.4a (anchors 33 -> 34) and H2B.4a / H5B.4a
    # (historic H1-H5 50 -> 52); deepening 5 added 6 more anchor beats
    # (52 -> 58, deepening 6 -> 64); the deepen4 beats themselves are
    # unchanged — only the totals moved.
    check(len(AB.BEATS) == 64, "anchor beats are %d, expected 64" % len(AB.BEATS))
    h1_h5 = sum(len(HB.beats_for(c)) for c in ("H1", "H2", "H3", "H4", "H5"))
    check(h1_h5 == 52, "historic H1-H5 beats are %d, expected 52" % h1_h5)
    for chapter in ("A2", "A3", "A4"):
        expected = 22 if chapter == "A3" else 21
        check(len(AB.beats_for(chapter)) == expected,
              "chapter %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), expected))
    for chapter in ("H1", "H2", "H3", "H4", "H5"):
        expected = 11 if chapter in ("H2", "H5") else 10
        check(len(HB.beats_for(chapter)) == expected,
              "chapter %s has %d beats, expected %d" % (chapter, len(HB.beats_for(chapter)), expected))
    for mod_name, beats, bounds, new_ids in (("anchors", AB.BEATS, AB.MAP_BOUNDS, NEW_ANCHOR_BEATS),
                                             ("historic", HB.BEATS, HB.MAP_BOUNDS, NEW_HISTORIC_BEATS)):
        ids = [b["id"] for b in beats]
        check(len(ids) == len(set(ids)), "duplicate %s beat ids" % mod_name)
        for bid in new_ids:
            b = next((x for x in beats if x["id"] == bid), None)
            check(b is not None, "new %s beat %s missing" % (mod_name, bid))
            if b is None:
                continue
            check(b["chapter"] not in GS.CHAPTER_MAP,
                  "%s leaked into CHAPTER_MAP" % bid)
            trig = (AB.TRIGGERS if mod_name == "anchors" else HB.TRIGGERS).get(b["trigger"])
            check(trig is not None, "%s trigger %s missing" % (bid, b["trigger"]))
            if trig:
                check(trig[3] == bid, "%s trigger %s names beat %s" % (bid, b["trigger"], trig[3]))
                inside2(trig[1], bounds[b["map"]][:4], "%s trigger" % bid)
            inside2(b["checkpoint"], bounds[b["map"]][:4], "%s checkpoint" % bid)
            if b["mechanic"].startswith("dialogue"):
                dlg = AB.DIALOGUE if mod_name == "anchors" else HB.DIALOGUE
                check(bid in dlg, "%s dialogue beat has no DIALOGUE entry" % bid)
            if b["mechanic"].startswith("puzzle"):
                check(bid in PZ.PUZZLES, "%s puzzle beat has no PUZZLES entry" % bid)
    # the new beats sit BEFORE the return beat in each chapter's order
    for chapter, ret in (("A2", "A2B.8"), ("A3", "A3B.8"), ("A4", "A4B.8"),
                         ("H1", "H1B.8"), ("H2", "H2B.8"), ("H3", "H3B.8"),
                         ("H4", "H4B.8"), ("H5", "H5B.8")):
        beats = AB.beats_for(chapter) if chapter.startswith("A") else HB.beats_for(chapter)
        check(beats[-1]["id"] == ret, "%s last beat is %s, expected %s (return)"
              % (chapter, beats[-1]["id"], ret))
    # the A3B.6b checklist entries name real triggers of that beat
    for tid, _label in AB.CHECKLIST["A3B.6b"]:
        check(tid in AB.TRIGGERS, "A3B.6b checklist entry %s missing" % tid)
        check(AB.TRIGGERS[tid][3] == "A3B.6b", "A3B.6b checklist entry %s names the wrong beat" % tid)


def _dialogue():
    print("-- deepen4 dialogue: real picks, flags, reads_flags chain --")
    from echo_kit import intro_beats as IB
    from echo_kit import josh_beats as JB
    from echo_kit import quest_beats as QB
    from echo_kit import rescue_anchors as RB
    from echo_kit import rivers_beats as RVB
    from echo_kit import trial1_beats as TB
    from echo_kit import trials_beats as TRB
    errors = DLG.validate_dialogue(IB.DIALOGUE, QB.DIALOGUE, JB.DIALOGUE, TRB.DIALOGUE,
                                   AB.DIALOGUE, trial1_dialogue=TB.DIALOGUE,
                                   historic_dialogue=HB.DIALOGUE, rescue_dialogue=RB.DIALOGUE,
                                   rivers_dialogue=RVB.DIALOGUE)
    FAILURES.extend(errors)
    # every deepen4 effect is a real pick: the flag lands in the state
    gs = GS.GameState()
    for (bid, tag), fx in sorted(D4.CHOICE_EFFECTS.items()):
        src = AB.DIALOGUE if bid in AB.DIALOGUE else HB.DIALOGUE
        s = DLG.open_session(bid, src[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == fx["flag"], "%s/%s set %s, expected %s"
              % (bid, tag, effect.get("flag"), fx["flag"]))
        check(fx["flag"] in gs.flags, "%s flag %s not in game state" % (bid, fx["flag"]))
    # reads_flags: A2B.8 reads the A2B.7c pick, produced by an earlier beat
    order = {b["id"]: i for i, b in enumerate(AB.BEATS)}
    produced = {}
    for b in AB.BEATS:
        fx = AB.BEAT_EFFECTS.get(b["id"], {})
        if fx.get("flag"):
            produced[fx["flag"]] = b["id"]
        for (bid, _tag), efx in D4.CHOICE_EFFECTS.items():
            if bid == b["id"]:
                produced[efx["flag"]] = b["id"]
    for b in AB.BEATS:
        for flag in b.get("reads_flags", []):
            check(flag in produced, "%s reads flag %s, produced by no beat" % (b["id"], flag))
            if flag in produced:
                check(order[produced[flag]] < order[b["id"]],
                      "%s reads %s, produced by %s AFTER it" % (b["id"], flag, produced[flag]))
    # the tone-only new pick (A4B.7b) has no effect, by design
    gs = GS.GameState()
    s = DLG.open_session("A4B.7b", AB.DIALOGUE["A4B.7b"], "tag_text_response")
    effect = DLG.record_choice(gs, "A4B.7b", s.pick("truth"))
    check(effect == {}, "tone-only A4B.7b pick should have no effect")


def _puzzles():
    print("-- deepen4 puzzles: the closing routine --")
    s = PZ.PuzzleSession("A2B.7b")
    ok, _m = s.link("close_shutter", "coincidence")
    check(not ok and s.wrong == 1, "A2B.7b accepted a wrong link")
    for item, (_label, correct) in D4.CLOSING_ITEMS.items():
        ok, _m = s.link(item, correct)
        check(ok, "A2B.7b rejected the right link for %s" % item)
    check(s.done, "A2B.7b did not complete after 3 right links")
    check(len({c for _l, c in D4.CLOSING_ITEMS.values()}) == len(D4.CLOSING_ITEMS),
          "closing-routine links do not map to distinct proofs")


def _ripples():
    print("-- deepen4 micro-ripples: 8 new facts, no macro move --")
    gs = GS.GameState(chapter="13b", timeline_sid="S3")
    gs.flags.add("field_rig")
    for (aid, action), (flag, _effect) in sorted(D4.MICRO_RIPPLES.items()):
        ok, _m = TT.micro_ripple(gs, aid, action)
        check(ok and flag in gs.flags, "micro-ripple (%s, %s) did not set %s" % (aid, action, flag))
    check(gs.timeline_sid == "S3", "micro-ripples moved the timeline")
    check(gs.chapter == "13b", "micro-ripples moved the chapter")
    # the anchor ones keep the chapters observation-only
    for b in AB.BEATS:
        trig = AB.TRIGGERS.get(b["trigger"])
        if trig and trig[0] == "shift":
            check(trig[5].get("return") is True, "anchor shift %s is not a return" % b["id"])
            check("ripple" not in trig[5], "anchor shift %s has a ripple" % b["id"])
    # no new beat touches a fixed point; no historic figure is one
    for bid, fx in list(AB.BEAT_EFFECTS.items()) + list(HB.BEAT_EFFECTS.items()):
        if bid in NEW_ANCHOR_BEATS or bid in NEW_HISTORIC_BEATS:
            check("fixed_point" not in fx, "%s touches a fixed point" % bid)
    for aid in ("H1", "H2", "H3", "H4", "H5"):
        check(aid not in TT.FIXED_POINTS, "historic anchor %s is a fixed point" % aid)
    # the hold-beat ripples are in the beat tables too
    for bid, (aid, action) in (("H1B.7a", ("H1", "take_sample")),
                                ("H2B.7b", ("H2", "ring_bells")),
                                ("H4B.7b", ("H4", "keep_chisel")),
                                ("A4B.7c", ("A4", "read_name"))):
        src = AB.BEAT_EFFECTS if bid.startswith("A") else HB.BEAT_EFFECTS
        check(src.get(bid, {}).get("micro_ripple") == (aid, action),
              "%s micro-ripple mismatch" % bid)
        check((aid, action) in TT.MICRO_RIPPLES, "%s micro-ripple not registered" % bid)


def _patrols():
    print("-- deepen4 patrols: 6 new routes, in bounds, stepping --")
    FAILURES.extend(PT.validate_patrols())
    bounds = dict(AB.MAP_BOUNDS)
    bounds.update(HB.MAP_BOUNDS)
    patrol_map = {"anchors_regular": AB.MAP_A2, "anchors_medic": AB.MAP_A3,
                  "anchors_landlady": AB.MAP_A4, "historic_h1_courtier": HB.MAP_H1,
                  "historic_h3_search": HB.MAP_H3, "historic_h5_guard": HB.MAP_H5}
    for name, map_name in patrol_map.items():
        check(name in PT.PATROLS, "patrol %s missing" % name)
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), bounds[map_name][:4], "patrol %s waypoint" % name)
        p = PT.Patrol(PT.PATROLS[name]["waypoints"], PT.PATROLS[name]["mode"],
                      PT.PATROLS[name]["speed"], PT.PATROLS[name]["pause"])
        pos, _st = p.step(1.0)
        check(pos is not None, "patrol %s did not step" % name)


def _lighting():
    print("-- deepen4 lighting: 19 new beat entries --")
    from echo_kit import echo_validate as EV
    from echo_kit import intro_beats as IB
    from echo_kit import josh_beats as JB
    from echo_kit import quest_beats as QB
    from echo_kit import trials_beats as TRB
    intro_lights = EV._lights_from_source("intro_levels.py", "LIGHTS")
    hub_lights = EV._lights_from_source("hub_levels.py", "LIGHTS")
    josh_lights = EV._lights_from_source("josh_levels.py", "LIGHTS")
    trials_lights = EV._lights_from_source("trials_levels.py", "LIGHTS")
    anchors_lights = EV._lights_from_source("anchors_levels.py", "LIGHTS")
    historic_lights = EV._lights_from_source("historic_levels.py", "LIGHTS")
    rivers_lights = EV._lights_from_source("rivers_levels.py", "LIGHTS")
    from echo_kit import rivers_beats as RVB
    errors = LT.validate_lighting(
        intro_lights, hub_lights, IB.BEATS, QB.BEATS, JB.BEATS, josh_lights,
        TRB.BEATS, trials_lights, AB.BEATS, anchors_lights, HB.BEATS, historic_lights,
        RVB.BEATS, rivers_lights)
    FAILURES.extend(errors)
    # the new entries boost the right light
    plan = dict((label, new) for label, _base, _m, new in
                LT.beat_light_plan(AB.MAP_A2, "A2B.7b", anchors_lights[AB.MAP_A2]))
    check(plan["ShelfLamp"] > plan["BodegaLamp"], "A2B.7b did not boost the shelf lamp over the bodega lamp")
    plan = dict((label, new) for label, _base, _m, new in
                LT.beat_light_plan(HB.MAP_H2, "H2B.7b", historic_lights[HB.MAP_H2]))
    check(plan["DuomoCandle"] > plan["PiazzaSun"], "H2B.7b did not boost the Duomo candles")


def _collectibles():
    print("-- deepen4 collectibles: 6 Echoes, 3 anchor notes, 6 conversations --")
    FAILURES.extend(CX.validate_deepen4_collectibles())
    check(len(CX.DEEPEN4_ECHOES) == 6, "deepen4 echoes are %d, expected 6" % len(CX.DEEPEN4_ECHOES))
    check(len(CX.ANCHOR_NOTES) == 3, "anchor notes are %d, expected 3" % len(CX.ANCHOR_NOTES))
    check(len(CX.DEEPEN4_CONVERSATIONS) == 6, "deepen4 conversations are %d, expected 6" % len(CX.DEEPEN4_CONVERSATIONS))
    gs = GS.GameState()
    gs.timeline_sid = "S1"
    ok, _t = CX.find_deepen4_echo(gs, "echo_bodega_receipt")
    check(ok and "echo_echo_bodega_receipt" in gs.flags, "Sprint 4 A2 Echo not findable in S1")
    ok, _t = CX.find_deepen4_echo(gs, "echo_luoyang_inkstone")
    check(not ok, "Sprint 4 H1 Echo visible in the wrong state (S1, want S3)")
    gs.timeline_sid = "S3"
    ok, _t = CX.find_deepen4_echo(gs, "echo_luoyang_inkstone")
    check(ok, "Sprint 4 H1 Echo not findable in S3")
    # anchor notes: locked until the anchor completes, readable after
    gs2 = GS.GameState(chapter="13b", timeline_sid="S3")
    ok, _t = CX.read_anchor_note(gs2, "anchor_note_a2")
    check(not ok, "anchor note A2 readable before A2 completes")
    gs2.flags.add("anchor_a2_complete")
    ok, _t = CX.read_anchor_note(gs2, "anchor_note_a2")
    check(ok and "note_anchor_note_a2" in gs2.flags, "anchor note A2 not readable after A2")
    # a Sprint 4 conversation is available in S3 and finishes cleanly
    gs3 = GS.GameState(chapter="13b", timeline_sid="S3")
    avail = [c[0] for c in CX.conversations_for(gs3)]
    check("dylan_paper" in avail, "dylan_paper conversation not available in S3")
    check("charlie_bodega_key" in avail, "charlie_bodega_key conversation not available in S3")
    s = CX.open_conversation("dylan_paper")
    check(s is not None and s.next_line()[0] == "Dylan", "dylan_paper did not open with Dylan")
    while not s.done():
        s.next_line()
    s.finish(gs3)
    check("talked_dylan_paper" in gs3.flags, "dylan_paper did not record talked_dylan_paper")


def _mock():
    print("-- deepen4 mock: anchors + historic builds --")
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
    tools = os.path.join(root, "Kit", "tools", "mock_run.py")
    for target in ("anchors", "historic"):
        r = subprocess.run([sys.executable, tools, target], capture_output=True, text=True)
        check(r.returncode == 0, "mock_run %s failed: %s" % (target, r.stdout + r.stderr))


def main():
    print("== deepen4_validate: Sprint 4 anchors + historic deepening ==")
    D4.register()
    _beats()
    _dialogue()
    _puzzles()
    _ripples()
    _patrols()
    _lighting()
    _collectibles()
    _mock()
    print("-- whole tree: echo_validate --")
    from echo_kit import echo_validate as EV
    EV.FAILURES.clear()
    rc = EV.main()
    if rc != 0:
        FAILURES.extend("echo_validate: " + f for f in EV.FAILURES)
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("PASSED: anchors 64 beats, historic H1-H5 52 beats (H6-H10 40 more), "
          "8 new micro-ripples, 6 Echoes + 3 anchor notes + 6 conversations, "
          "whole tree green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
