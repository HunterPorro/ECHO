"""Offline validation for the whole playable game — runs WITHOUT Unreal.

    python3 echo_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.echo_validate   # from Content/Python/

Checks (all data, no editor):
    1. the intro still passes (intro_validate.main)
    2. Trial 1: 12 beats, every trigger exists, B09/B10 stages are staged
       with positive holds and in-bounds stage positions, B12 closes the
       slice, ROUTE waypoints are in bounds (ROUTE_AFTERMATH is the
       post-snap-back walk from SnapBackView to the Lucky Star)
    3. the campaign handoffs: intro S04 -> Trial 1 (chapter 6), Trial 1
       B11 snap-back -> S1, B12 -> chapter 7 / L_Hub_Lakemont
    4. the ripple: ripple_plan S0->S1, layers_for, erased quests on
       S1->S1b, FAR trust gate for S3a reachable
    5. quests: every quest in quests.py has playable beats, every beat's
       trigger exists, every trigger / checkpoint / mark sits inside the
       hub bounds, checklist entries and dialogue keys exist, shift
       triggers have an in-bounds destination
    6. hub geometry (parsed from hub_levels.py with ast — it imports
       unreal, so it is NOT imported here): districts cover every mark,
       props sit inside their district, roof stairs rise <= 45 cm each
       and end at the roof, the wall tops out at the roof

Exit code 0 = all checks pass. Run this before every push.
"""
import ast
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import combat as CB
from echo_kit import dialogue as DLG
from echo_kit import game_state as GS
from echo_kit import josh_beats as JB
from echo_kit import state_diffs as SD
from echo_kit import time_travel as TT
from echo_kit import intro_beats as IB
from echo_kit import intro_validate as IV
from echo_kit import lighting as LT
from echo_kit import patrols as PT
from echo_kit import puzzles as PZ
from echo_kit import quest_beats as QB
from echo_kit import quests as Q
from echo_kit import timeline as TL
from echo_kit import timeline_runtime as TR
from echo_kit import trial1_beats as TB
from echo_kit import vehicles as VH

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


# Trial 1 map bounds (trial1.py: alley x -2850..-2250, Cortaz x 1150..2250,
# Lucky Star x 1150..2350, y -1500..4200).
T1_BOUNDS = (-2850.0, 2350.0, -1500.0, 4200.0, 0.0, 900.0)
PARKED = (-5000.0, -5000.0, -4000.0, 0.0)


def _trial1():
    print("-- trial1: 12 beats, staged B09/B10, B12 aftermath --")
    check(len(TB.BEATS) == 12, "trial1 has %d beats, expected 12" % len(TB.BEATS))
    check([b["id"] for b in TB.BEATS] == ["B%02d" % i for i in range(1, 13)],
          "trial1 beat ids are not B01..B12 in order")
    check(TB.BEATS[-1]["id"] == "B12", "last trial1 beat is not B12")
    for b in TB.BEATS:
        trig = TB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], T1_BOUNDS, "%s trigger %s" % (b["id"], b["trigger"]))
        cp = b["checkpoint"]
        inside2(cp, T1_BOUNDS, "%s checkpoint" % b["id"])
        for name, pos in b.get("companions", {}).items():
            if tuple(pos) != PARKED:
                inside2(pos, T1_BOUNDS, "%s companion %s" % (b["id"], name))
    for bid in ("B09", "B10"):
        b = TB.beat(bid)
        check(bool(b.get("stages")), "%s has no stages (still a stub)" % bid)
        check(all(h > 0 for _l, h in b["stages"]), "%s stage hold <= 0" % bid)
        check(b.get("stage_actor") in ("Tyler", "John"), "%s stage_actor wrong" % bid)
        inside2(b["stage_to"], T1_BOUNDS, "%s stage_to" % bid)
    check(TB.beat("B09").get("stage_hide") == "T1.NPC.Cortaz", "B09 does not hide Cortaz")
    check(TB.beat("B10").get("stage_show") == "T1.Candle", "B10 does not show the candle")
    check(TB.beat("B12")["trigger"] == "TRG_B12_Aftermath", "B12 trigger wrong")
    check("Lucky Star" in TB.beat("B12")["objective"], "B12 does not send the player to the Lucky Star")
    # ROUTE: every waypoint in bounds; it ends in the kitchen, before the
    # snap-back. The B12 walk after the teleport lives in ROUTE_AFTERMATH.
    for i, (x, y) in enumerate(TB.ROUTE):
        inside2((x, y), T1_BOUNDS, "ROUTE[%d]" % i)
    check(TB.ROUTE[-1] == (1960, -1080), "ROUTE does not end in the kitchen")
    for i, (x, y) in enumerate(TB.ROUTE_AFTERMATH):
        inside2((x, y), T1_BOUNDS, "ROUTE_AFTERMATH[%d]" % i)
    check(TB.ROUTE_AFTERMATH[0] == (1900, 560), "ROUTE_AFTERMATH does not start at SnapBackView")
    check(TB.ROUTE_AFTERMATH[-1] == (980, 760), "ROUTE_AFTERMATH does not end at the Lucky Star")
    for name, (x, y, _z, _yaw) in TB.MARKS.items():
        inside2((x, y), T1_BOUNDS, "MARK %s" % name)


def _handoffs():
    print("-- campaign handoffs: intro -> trial1 -> S1 -> hub --")
    gs = GS.GameState()
    check(gs.handoff_intro_to_trial1() == "L_Trial1_Riverside2008",
          "intro handoff does not lead to Trial 1")
    check(gs.chapter == "6" and "intro_complete" in gs.flags, "intro handoff state wrong")
    check(gs.did_beat("S04"), "intro handoff did not complete S04")
    plan = gs.advance_timeline("S1")
    check(any("Lucky Star" in r for r in plan["new_ripples"]),
          "S0->S1 ripple does not mention the Lucky Star")
    check(gs.timeline_sid == "S1", "timeline did not advance to S1")
    check(gs.handoff_trial1_to_s1() == "L_Hub_Lakemont", "trial1 handoff does not lead to the hub")
    check(gs.chapter == "7" and "trial1_complete" in gs.flags, "trial1 handoff state wrong")
    # round trip through JSON
    gs2 = GS.GameState.from_dict(gs.to_dict())
    check(gs2.chapter == "7" and gs2.timeline_sid == "S1" and "B11" in gs2.completed_beats,
          "game_state JSON round trip lost data")
    # replay safety: advancing S1->S1 is a no-op diff
    check(gs2.advance_timeline("S1")["erased_quests"] == [], "S1->S1 erased quests")


def _ripple():
    print("-- timeline ripple: plan, layers, erasure --")
    plan = TR.ripple_plan("S0", "S1")
    check(plan["from"] == "S0" and plan["to"] == "S1", "ripple plan endpoints wrong")
    check("DL_Base" in plan["layers_on"] and any(l.endswith("_S1") for l in plan["layers_on"]),
          "ripple plan layers do not include an S1 layer")
    check(TR.ripple_log_lines(plan), "ripple log lines empty")
    try:
        TR.layers_for("S9")
        check(False, "layers_for did not raise on unknown state")
    except ValueError:
        pass
    check(TR.apply_state(None, "S1") == TR.layers_for("S1"), "apply_state offline path wrong")
    erased = Q.quests_erased_when_moving("S1", "S1b")
    check(any(q["id"] == "Q_FAR_POSTERS" for q in erased),
          "S1->S1b does not erase the posters quest")
    check(GS.GameState().can_enter_s3a() is False, "S3a gate open with 0 trust")
    gs = GS.GameState()
    for qid in ("Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_FAR_WALL"):
        gs.complete_quest(qid)
    check(gs.far_trust >= Q.FAR_TRUST_FOR_S3A and gs.can_enter_s3a(),
          "FAR trust gate unreachable (posters+radio+wall = %d)" % gs.far_trust)


def _quests():
    print("-- quests: every quest playable, every trigger in the hub --")
    bounds = QB.MAP_BOUNDS[QB.MAP_HUB]
    ids = [b["id"] for b in QB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate quest beat ids")
    for q in Q.QUESTS:
        beats = QB.quest_beats(q["id"])
        check(len(beats) >= 1, "%s has no playable beats" % q["id"])
        check(QB.next_beat(q["id"], set()) == beats[0], "%s first beat mismatch" % q["id"])
        check(all(s in TL.STATES for s in q["available_in"]),
              "%s available_in names an unknown state" % q["id"])
    for b in QB.BEATS:
        check(QB.beat(b["id"]) is b, "quest beat lookup broken for %s" % b["id"])
        trig = QB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
        inside2(b["checkpoint"], bounds, "%s checkpoint" % b["id"])
        if b["id"] in QB.CHECKLIST:
            for tid, _label in QB.CHECKLIST[b["id"]]:
                check(tid in QB.TRIGGERS, "%s checklist entry %s missing" % (b["id"], tid))
                check(QB.TRIGGERS[tid][3] == b["id"], "%s checklist entry %s names the wrong beat" % (b["id"], tid))
        if b["mechanic"].startswith("dialogue"):
            check(b["id"] in QB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % b["id"])
    for tid, (kind, c, size, beat, _text, extra) in QB.TRIGGERS.items():
        inside2(c, bounds, "trigger %s" % tid)
        if kind == "shift":
            check("to" in extra, "shift trigger %s has no destination" % tid)
            inside2(extra["to"], bounds, "shift %s destination" % tid)
        if kind == "collectible":
            check(extra.get("mesh"), "collectible %s has no mesh" % tid)
        if kind in ("hold", "sight"):
            check(float(extra.get("hold", 0)) > 0, "%s %s has no hold time" % (kind, tid))
    for name, (x, y, _z, _yaw) in QB.MARKS.items():
        inside2((x, y), bounds, "hub mark %s" % name)
    # availability: the S1 hub offers the courier and the posters
    s1 = {b["quest"] for b in QB.beats_available_in("S1")}
    check("Q_LAB_COURIER" in s1 and "Q_FAR_POSTERS" in s1, "S1 hub missing courier/posters")


def _lights_from_source(path, name):
    """LIGHTS parsed from a level builder with ast (those modules import
    unreal, so they are NOT imported here). Returns the literal value.
    Map keys are module constants (MAP_HOME etc.), so names are resolved
    against the intro_beats map names."""
    names = {"MAP_HOME": IB.MAP_HOME, "MAP_FUNERAL": IB.MAP_FUNERAL,
             "MAP_KILLERS": IB.MAP_KILLERS, "MAP_LAB": IB.MAP_LAB,
             "MAP_HUB": QB.MAP_HUB,
             "MAP_RIVERSIDE": JB.MAP_RIVERSIDE, "MAP_SEWERS": JB.MAP_SEWERS,
             "MAP_FAR": JB.MAP_FAR, "MAP_CAMPUS": JB.MAP_CAMPUS,
             "MAP_MIAMI": JB.MAP_MIAMI}

    def ev(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            return names[node.id]
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "JB":
            return getattr(JB, node.attr)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand)
        if isinstance(node, (ast.List, ast.Tuple)):
            return tuple(ev(e) for e in node.elts)
        if isinstance(node, ast.Dict):
            return {ev(k): ev(v) for k, v in zip(node.keys, node.values)}
        raise ValueError("cannot evaluate %r in %s" % (ast.dump(node), path))

    src = open(os.path.join(_HERE, path), encoding="utf-8").read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == name:
            return ev(node.value)
    raise ValueError("%s has no %s" % (path, name))


def _dialogue():
    print("-- dialogue: real choices, timed auto-pick, effects --")
    errors = DLG.validate_dialogue(IB.DIALOGUE, QB.DIALOGUE, JB.DIALOGUE)
    FAILURES.extend(errors)
    # every dialogue beat in the beat data has a DIALOGUE entry
    for b in IB.BEATS:
        trig = IB.TRIGGERS.get(b["trigger"])
        if trig and trig[0] == "dialogue":
            check(b["id"] in IB.DIALOGUE, "intro dialogue beat %s has no DIALOGUE entry" % b["id"])
    # a real pick: P05, option 2, recorded with its tone tag
    s = DLG.open_session("P05", IB.DIALOGUE["P05"], "text_response_tag")
    check(s.timed_seconds is None, "P05 should not be timed")
    check([l for l in s.present_lines() if l.startswith("  2.")], "P05 present_lines missing option 2")
    choice = s.pick(2)
    check(choice["id"] == "P05.2" and choice["tag"] == "tender",
          "P05 option 2 is %s/%s, expected P05.2/tender" % (choice["id"], choice["tag"]))
    gs = GS.GameState()
    effect = DLG.record_choice(gs, "P05", choice)
    check(gs.choices.get("P05") == "P05.2", "P05 pick not recorded in game state")
    check(effect == {}, "tone-only P05 pick should have no effect")
    check(len(gs.dialogue_log) == 1 and gs.dialogue_log[0]["timed_out"] is False,
          "dialogue log missing the P05 pick")
    # timed beat: P02 auto-picks option 1 on deadline
    now = [0.0]
    s = DLG.open_session("P02", IB.DIALOGUE["P02"], "text_response_tag", now_fn=lambda: now[0])
    check(s.timed_seconds == 10.0, "P02 timed seconds are %s, expected 10" % s.timed_seconds)
    check(s.tick() is None, "P02 timed out immediately")
    now[0] = 11.0
    auto = s.tick()
    check(auto is not None and auto["index"] == 1 and s.timed_out, "P02 did not auto-pick on deadline")
    # bad picks raise, they do not silently record option 1
    s = DLG.open_session("Q_FAR_CONVOY.B2", QB.DIALOGUE["Q_FAR_CONVOY.B2"], "tag_text_response")
    try:
        s.pick(9)
        check(False, "dialogue pick(9) did not raise")
    except ValueError:
        pass
    choice = s.pick("sabotage")
    effect = DLG.record_choice(gs, "Q_FAR_CONVOY.B2", choice)
    check(effect.get("flag") == "convoy_sabotage", "convoy sabotage pick set no flag")
    check("convoy_sabotage" in gs.flags, "convoy sabotage flag not in game state")
    # dialogue log survives a JSON round trip
    gs2 = GS.GameState.from_dict(gs.to_dict())
    check(len(gs2.dialogue_log) == 2 and gs2.dialogue_log[1]["tag"] == "sabotage",
          "dialogue log lost in JSON round trip")


def _puzzles():
    print("-- deduction puzzles: board / formula / target --")
    FAILURES.extend(PZ.validate_puzzles())
    for bid in ("R03", "T02", "S03"):
        b = IB.beat(bid)
        check(b is not None, "puzzle beat %s missing from intro beats" % bid)
        trig = IB.TRIGGERS.get(b["trigger"]) if b else None
        check(trig is not None and (trig[5] or {}).get("puzzle"),
              "%s trigger does not name its puzzle" % bid)


def _patrols():
    print("-- NPC patrols: routes, courier wait, medic escort --")
    FAILURES.extend(PT.validate_patrols())
    # patrol waypoints sit on the beats they serve: the courier route
    # IS the Q_LAB_COURIER.B1 checklist, the medic route IS B2's.
    check([QB.TRIGGERS[t][1] for t, _l in QB.CHECKLIST["Q_LAB_COURIER.B1"]] == PT.COURIER_ROUTE,
          "courier route drifted from the Q_LAB_COURIER.B1 checklist")
    check([QB.TRIGGERS[t][1] for t, _l in QB.CHECKLIST["Q_LAB_MEDIC.B2"]] == PT.MEDIC_ROUTE,
          "medic route drifted from the Q_LAB_MEDIC.B2 checklist")
    # robber patrols stay inside their maps
    for name in ("killers_robber1", "killers_robber2"):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), IB.MAP_BOUNDS[IB.MAP_KILLERS][:4], "patrol %s waypoint" % name)
    for name in ("home_robber1", "home_robber2"):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), IB.MAP_BOUNDS[IB.MAP_HOME][:4], "patrol %s waypoint" % name)


def _lighting():
    print("-- lighting: plan, bounds, beat multipliers --")
    intro_lights = _lights_from_source("intro_levels.py", "LIGHTS")
    hub_lights = _lights_from_source("hub_levels.py", "LIGHTS")
    josh_lights = _lights_from_source("josh_levels.py", "LIGHTS")
    FAILURES.extend(LT.validate_lighting(intro_lights, hub_lights, IB.BEATS, QB.BEATS,
                                         JB.BEATS, josh_lights))
    # every intro map has lights, and the plan counts match the data
    for map_name, lights in intro_lights.items():
        plan = LT.light_plan(map_name, lights)
        check(len(plan) == len(lights), "%s light plan lost entries" % map_name)
        kinds = {p["kind"] for p in plan}
        check("point" in kinds, "%s has no point light" % map_name)
    check(any(p["kind"] == "directional" for p in LT.light_plan("L_Intro_Funeral", intro_lights[IB.MAP_FUNERAL])),
          "funeral Overcast is not directional")
    check(any(p["kind"] == "spot" for p in LT.light_plan("L_Intro_Lab", intro_lights[IB.MAP_LAB])),
          "lab PortalCore is not a spot")
    # beat plan: R03 makes the board lamp the brightest thing in the garage
    plan = dict((label, new) for label, _base, _m, new in
                LT.beat_light_plan(IB.MAP_HOME, "R03", intro_lights[IB.MAP_HOME]))
    check(plan["GarageWorkLamp"] > plan["HallLamp"], "R03 did not boost the board lamp over the hall lamp")


def _vehicles():
    print("-- vehicles: A01 drive scaffolding --")
    FAILURES.extend(VH.validate_vehicles())
    check(IB.beat("A01") is not None and "drive" in IB.beat("A01")["mechanic"],
          "A01 beat does not mention driving")
    check(VH.VEHICLE["tag"] == "ECHO.Vehicle.A01", "vehicle tag wrong")
    check(VH.drive_available(None) is False, "drive_available claimed a vehicle offline")


def _hub_levels():
    print("-- hub geometry (parsed from hub_levels.py) --")
    src = open(os.path.join(_HERE, "hub_levels.py"), encoding="utf-8").read()
    tree = ast.parse(src)
    assign = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            assign[node.targets[0].id] = node.value
    def ev(node, ctx=None):
        ctx = ctx or {}
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in ctx:
                return ctx[node.id]
            return {"GROUND": QB.GROUND, "ROOF": QB.ROOF, "CEIL": 340.0, "WALL": 20.0,
                    "ROOF_Z": QB.ROOF}.get(node.id, node.id)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand, ctx)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return ev(node.left, ctx) + ev(node.right, ctx)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
            return ev(node.left, ctx) * ev(node.right, ctx)
        if isinstance(node, (ast.List, ast.Tuple)):
            return tuple(ev(e, ctx) for e in node.elts)
        if isinstance(node, ast.ListComp):
            # only the ROOF_STAIRS shape: [expr for i in range(n)]
            gen = node.generators[0]
            n = ev(gen.iter.args[0], ctx)
            return [ev(node.elt, {gen.target.id: i}) for i in range(n)]
        if isinstance(node, ast.Dict):
            return None
        return None
    districts = [tuple(ev(e) for e in d.elts) for d in assign["DISTRICTS"].elts]
    props = [tuple(ev(e) for e in p.elts) for p in assign["PROPS"].elts]
    bounds = QB.MAP_BOUNDS[QB.MAP_HUB]
    for label, mn, mx in districts:
        inside2(mn, bounds, "district %s min" % label)
        inside2(mx, bounds, "district %s max" % label)
    # every mark sits inside some district (or on the roof platform)
    for name, (x, y, _z, _yaw) in QB.MARKS.items():
        ok = any(mn[0] <= x <= mx[0] and mn[1] <= y <= mx[1]
                 for _l, mn, mx in districts)
        check(ok, "hub mark %s is outside every district" % name)
    # every prop sits inside its district
    dmap = {label: (mn, mx) for label, mn, mx in districts}
    for label, centre, size, district, _states in props:
        mn, mx = dmap[district]
        check(mn[0] <= centre[0] <= mx[0] and mn[1] <= centre[1] <= mx[1],
              "prop %s is outside district %s" % (label, district))
    # roof stairs: each rise <= 45 cm, last step tops out at the roof
    stairs = [tuple(x) for x in ev(assign["ROOF_STAIRS"])]
    prev_top = 0.0
    for i, (_x, _y, top) in enumerate(stairs):
        check(0 < top - prev_top <= 45, "roof stair %d rises %.0f cm" % (i, top - prev_top))
        prev_top = top
    check(prev_top == QB.ROOF, "roof stairs top out at %.0f, roof is %.0f" % (prev_top, QB.ROOF))
    wall = next(p for p in props if p[0] == "Wall")
    check(wall[1][2] + wall[2][2] / 2.0 == QB.ROOF,
          "wall tops out at %.0f, roof is %.0f" % (wall[1][2] + wall[2][2] / 2.0, QB.ROOF))
    # state tags on props name real states
    for label, _c, _s, _d, states in props:
        if states:
            check(all(s in TL.STATES for s in states), "prop %s names an unknown state" % label)



def _josh():
    print("-- josh arc: 61 beats, chapters 7-19 + E, triggers in bounds --")
    check(len(JB.BEATS) == 61, "josh beats are %d, expected 61" % len(JB.BEATS))
    ids = [b["id"] for b in JB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate josh beat ids")
    for chapter, (map_name, sid, _who) in JB.CHAPTERS.items():
        check(map_name in JB.MAP_BOUNDS, "chapter %s names unknown map %s" % (chapter, map_name))
        check(sid in TL.STATES, "chapter %s names unknown state %s" % (chapter, sid))
        check(len(JB.chapter_beats(chapter)) >= 2, "chapter %s has < 2 beats" % chapter)
        check(JB.next_beat(chapter, set()) == JB.chapter_beats(chapter)[0],
              "%s first beat mismatch" % chapter)
    for b in JB.BEATS:
        check(b["map"] == JB.CHAPTERS[b["chapter"]][0],
              "%s map %s does not match chapter %s map" % (b["id"], b["map"], b["chapter"]))
        trig = JB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], JB.MAP_BOUNDS[b["map"]][:4], "%s trigger %s" % (b["id"], b["trigger"]))
        inside2(b["checkpoint"], JB.MAP_BOUNDS[b["map"]][:4], "%s checkpoint" % b["id"])
        if b["id"] in JB.CHECKLIST:
            for tid, _label in JB.CHECKLIST[b["id"]]:
                check(tid in JB.TRIGGERS, "%s checklist entry %s missing" % (b["id"], tid))
                check(JB.TRIGGERS[tid][3] == b["id"], "%s checklist entry %s names the wrong beat" % (b["id"], tid))
        if b["mechanic"].startswith("dialogue"):
            check(b["id"] in JB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % b["id"])
        if b["mechanic"].startswith("puzzle"):
            check(b["id"] in PZ.PUZZLES, "%s puzzle beat has no PUZZLES entry" % b["id"])
    for tid, (kind, c, size, beat, _text, extra) in JB.TRIGGERS.items():
        b = JB.beat(beat)
        check(b is not None, "trigger %s names unknown beat %s" % (tid, beat))
        if b is not None:
            inside2(c, JB.MAP_BOUNDS[b["map"]][:4], "trigger %s" % tid)
        if kind == "shift":
            check("to" in extra, "shift trigger %s has no destination" % tid)
            if b is not None:
                inside2(extra["to"], JB.MAP_BOUNDS[b["map"]][:4], "shift %s destination" % tid)
            if "ripple" in extra:
                frm, to = extra["ripple"]
                check(frm in TL.STATES and to in TL.STATES, "shift %s ripple names an unknown state" % tid)
                check(TL.ORDER.index(to) > TL.ORDER.index(frm), "shift %s ripple goes backwards" % tid)
        if kind == "collectible":
            check(extra.get("mesh"), "collectible %s has no mesh" % tid)
        if kind in ("hold", "sight"):
            check(float(extra.get("hold", 0)) > 0, "%s %s has no hold time" % (kind, tid))
        if kind == "combat":
            check(extra.get("waves") and extra.get("shooter") in CB.SHOOTERS,
                  "combat trigger %s has no waves / bad shooter" % tid)
        if kind == "puzzle":
            check(extra.get("puzzle") in PZ.PUZZLES, "puzzle trigger %s names an unknown puzzle" % tid)
    for map_name, marks in JB.MARKS.items():
        for name, (x, y, _z, _yaw) in marks.items():
            inside2((x, y), JB.MAP_BOUNDS[map_name][:4], "mark %s.%s" % (map_name, name))
    # fixed points are stated, not resolved: Ava's death, Rivers' suicide,
    # and the final library shot must say so in the beat data.
    check("FIXED POINT" in JB.beat("J15.4")["objective"] or "FIXED POINT" in JB.beat("J15.4")["mechanic"]
          or "fixed point" in JB.beat("J15.4")["on_done"].lower(),
          "J15.4 does not say Ava's death is a fixed point")
    check("UNRESOLVED" in JB.beat("J19.4")["mechanic"] or "UNRESOLVED" in JB.beat("J19.4")["on_done"],
          "J19.4 does not say the final shot is unresolved")
    check("1992" in JB.beat("J17.3")["objective"] or "1992" in JB.beat("J17.3")["name"],
          "J17.3 does not use the script's 1992 portal date")
    # the J19.2 choice is recorded only: dialogue.py must have NO effect for it
    check(("J19.2", "kill_him") not in DLG.CHOICE_EFFECTS
          and ("J19.2", "spare_him") not in DLG.CHOICE_EFFECTS,
          "J19.2 has a choice effect — the final-shot outcome is not Hunter's to decide here")


def _josh_handoffs():
    print("-- josh handoffs: hub -> josh, campus -> miami, miami -> epilogue --")
    gs = GS.GameState(chapter="7", timeline_sid="S1")
    check(gs.handoff_hub_to_josh() == "L_Josh_Riverside", "hub->josh handoff map wrong")
    check(gs.chapter == "7" and "josh_arc_start" in gs.flags, "hub->josh handoff state wrong")
    gs2 = GS.GameState(chapter="17", timeline_sid="S4")
    gs2.complete_beat("J17.4")
    check(gs2.handoff_campus_to_miami() == "L_Miami1989", "campus->miami handoff map wrong")
    check(gs2.chapter == "18" and gs2.timeline_sid == "S5", "campus->miami did not reach S5/ch. 18")
    check("miami_unlocked" in gs2.flags, "campus->miami flag missing")
    gs3 = GS.GameState(chapter="19", timeline_sid="S5")
    check(gs3.handoff_miami_to_epilogue() == "L_Prologue_Gala", "miami->epilogue handoff map wrong")
    check(gs3.chapter == "E" and "final_ripple_unresolved" in gs3.flags,
          "miami->epilogue did not flag the unresolved final shot")
    # chapter maps agree with the beat data
    for chapter, (map_name, sid, _who) in JB.CHAPTERS.items():
        check(GS.CHAPTER_MAP[chapter][0] == map_name,
              "CHAPTER_MAP %s is %s, josh beats say %s" % (chapter, GS.CHAPTER_MAP[chapter][0], map_name))
        check(GS.CHAPTER_MAP[chapter][1] == sid,
              "CHAPTER_MAP %s state is %s, josh beats say %s" % (chapter, GS.CHAPTER_MAP[chapter][1], sid))


def _state_diffs():
    print("-- timeline states S1b-S5 as playable diffs --")
    FAILURES.extend(SD.validate_state_diffs())
    # every ripple in the josh beats is a ladder step
    ladder = {(f, t) for f, t, _c, _w in SD.STATE_LADDER}
    for tid, (kind, _c, _s, _b, _t, extra) in JB.TRIGGERS.items():
        if kind == "shift" and "ripple" in extra:
            check(tuple(extra["ripple"]) in ladder,
                  "josh ripple %s (%s->%s) is not a ladder step" % (tid, extra["ripple"][0], extra["ripple"][1]))


def _combat():
    print("-- combat / stealth: detection, cover, firefights, spider, elevator --")
    FAILURES.extend(CB.validate_combat())
    # the josh combat beats use the Firefight the validator just ran
    for b in JB.BEATS:
        trig = JB.TRIGGERS.get(b["trigger"])
        if trig and trig[0] == "combat":
            f = CB.Firefight(trig[5]["shooter"], trig[5]["waves"])
            check(f.ammo == CB.SHOOTERS[trig[5]["shooter"]]["ammo"],
                  "%s firefight ammo wrong" % b["id"])
            check(CB.hit_chance(trig[5]["shooter"], 500.0) > CB.hit_chance("josh", 500.0) or trig[5]["shooter"] == "josh",
                  "%s: a squad shooter should out-shoot Josh at 500 cm" % b["id"])


def _time_travel():
    print("-- player time travel: field rig, anchors, fixed points --")
    FAILURES.extend(TT.validate_time_travel())
    # the J13B.2 beat is the rig unlock, and A5 stays locked until J17.4
    check(JB.beat("J13B.2") is not None and "UNLOCK" in JB.beat("J13B.2")["mechanic"].upper()
          or "unlock" in JB.beat("J13B.2")["on_done"].lower(),
          "J13B.2 does not say time travel unlocks")
    check(TT.ANCHORS["A5"]["unlocked_by"] == "17", "1989 Miami anchor unlock is not ch. 17")


def _josh_dialogue():
    print("-- josh dialogue: every dialogue beat has choices, J19.2 has no effect --")
    # Validate the Josh dialogue entries on their own: validate_dialogue()
    # checks every CHOICE_EFFECTS entry against the dicts passed, so it
    # cannot be called with JB alone (it would flag the intro/quest
    # effects as unknown). Check the JB entries and the JB effects here.
    for bid, raw in JB.DIALOGUE.items():
        try:
            DLG.normalize_choices(bid, raw, "tag_text_response")
        except ValueError as exc:
            FAILURES.append(str(exc))
    for (bid, tag) in DLG.CHOICE_EFFECTS:
        if bid not in JB.DIALOGUE:
            continue
        tags = [c["tag"] for c in DLG.normalize_choices(bid, JB.DIALOGUE[bid], "tag_text_response")]
        check(tag in tags, "CHOICE_EFFECTS %s/%s has no such choice" % (bid, tag))
    for bid, raw in JB.DIALOGUE.items():
        try:
            choices = DLG.normalize_choices(bid, raw, "tag_text_response")
            check(len(choices) >= 2, "%s has < 2 dialogue choices" % bid)
        except ValueError as exc:
            FAILURES.append(str(exc))
    # timed josh choices: the knife (10 s) and the epilogue speech (10 s)
    for bid in ("J13.3", "JE.2"):
        check(DLG.TIMED_SECONDS.get(bid) == 10.0, "%s timed seconds are not 10" % bid)


def _josh_levels():
    print("-- josh geometry (parsed from josh_levels.py) --")
    src = open(os.path.join(_HERE, "josh_levels.py"), encoding="utf-8").read()
    tree = ast.parse(src)
    assign = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            assign[node.targets[0].id] = node.value
    def ev(node, ctx=None):
        ctx = ctx or {}
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in ctx:
                return ctx[node.id]
            return {"GROUND": JB.GROUND, "ROOF": JB.ROOF, "CEIL": 340.0, "WALL": 20.0}.get(node.id, node.id)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "JB":
            return getattr(JB, node.attr)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand, ctx)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return ev(node.left, ctx) + ev(node.right, ctx)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
            return ev(node.left, ctx) * ev(node.right, ctx)
        if isinstance(node, (ast.List, ast.Tuple)):
            return tuple(ev(e, ctx) for e in node.elts)
        if isinstance(node, ast.Dict):
            out = {}
            for k, v in zip(node.keys, node.values):
                out[ev(k)] = ev(v)
            return out
        return None
    districts = ev(assign["DISTRICTS"])
    props = ev(assign["PROPS"])
    lights = ev(assign["LIGHTS"])
    npcs = ev(assign["NPCS"])
    for map_name, dlist in districts.items():
        bounds = JB.MAP_BOUNDS[map_name]
        for label, mn, mx in dlist:
            inside2(mn, bounds[:4], "district %s.%s min" % (map_name, label))
            inside2(mx, bounds[:4], "district %s.%s max" % (map_name, label))
        dmap = {label: (mn, mx) for label, mn, mx in dlist}
        for label, centre, _size, district, states in props.get(map_name, []):
            check(district in dmap, "prop %s names unknown district %s" % (label, district))
            if district in dmap:
                mn, mx = dmap[district]
                check(mn[0] <= centre[0] <= mx[0] and mn[1] <= centre[1] <= mx[1],
                      "prop %s is outside district %s" % (label, district))
            if states:
                check(all(s in TL.STATES for s in states), "prop %s names an unknown state" % label)
        for name, loc, _yaw in npcs.get(map_name, []):
            inside2(loc, bounds[:4], "npc %s.%s" % (map_name, name))
        for label, loc, kelvin, cd, radius in lights.get(map_name, []):
            inside2(loc, bounds[:4], "light %s.%s" % (map_name, label))
            check(1500 <= kelvin <= 12000 and cd > 0 and radius > 0,
                  "light %s.%s has bad kelvin/cd/radius" % (map_name, label))
    # every josh map has districts, props, lights and NPCs
    for map_name in (JB.MAP_RIVERSIDE, JB.MAP_SEWERS, JB.MAP_FAR, JB.MAP_CAMPUS, JB.MAP_MIAMI):
        check(map_name in districts and districts[map_name], "%s has no districts" % map_name)
        check(map_name in props and props[map_name], "%s has no props" % map_name)
        check(map_name in lights and lights[map_name], "%s has no lights" % map_name)
        check(map_name in npcs and npcs[map_name], "%s has no NPCs" % map_name)


def main():
    print("== echo_validate: full playable game ==")
    IV.main()
    FAILURES.extend(IV.FAILURES)
    _trial1()
    _handoffs()
    _ripple()
    _quests()
    _dialogue()
    _puzzles()
    _patrols()
    _lighting()
    _vehicles()
    _josh()
    _josh_handoffs()
    _state_diffs()
    _combat()
    _time_travel()
    _josh_dialogue()
    _josh_levels()
    _hub_levels()
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("PASSED: intro + trial1 + handoffs + ripple + quests + hub + dialogue + puzzles + patrols + lighting + vehicles + josh + state diffs + combat + time travel")
    return 0


if __name__ == "__main__":
    sys.exit(main())
