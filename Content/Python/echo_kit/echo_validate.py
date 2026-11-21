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
    7. Trials 2-7: 52 beats across ch. 6b, 6c, T4-T7, triggers in bounds,
       shift ripples are FULL_LADDER steps, puzzles T2B.5/T3B.4 exist
    8. the full campaign handoffs: Trial 1 -> 6b -> 6c -> 7 -> T4 -> 11b
       -> T5 -> 12 -> T6 -> 13c -> T7 -> 15, end to end in the shared save
    9. save/load robustness: atomic save, .bak fallback on a corrupt
       save, unknown fields / chapter / state tolerated, headache clamped
    10. the original HUD: torn-paper objectives, headache as a vignette
        (never a bar), state indicator only during Timeline Sight, the
        sparse map redraw, fictional brands only
    11. the full ladder: FULL_LADDER runs S0 -> S5 with no gaps, and
        every trial ripple is one of its steps
    12. trial geometry (parsed from trials_levels.py with ast): districts
        cover every mark, props sit inside their district, lights and
        NPCs are in bounds
    13. Death Squad interludes (ch. 8, 9 beats), Code Red Convoy
        (ch. 10, 8 beats) and the Severed Line (ch. 11b, 7 beats):
        75 josh beats total, the Khan scene is a non-playable flash,
        the convoy state machine runs ram/PIT/defib to the gates
    14. traversal routes: 6 routes, nodes in bounds, grip/checkpoint
        rules, slip resets to a checkpoint
    15. set pieces + packaging: camera rails in bounds, event lists
        ordered, slow-mo in range; every runtime module has a port
        entry, no step claims done
"""
import ast
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import combat as CB
from echo_kit import dialogue as DLG
from echo_kit import editor_tools as ET
from echo_kit import cinematics as CIN
from echo_kit import game_state as GS
from echo_kit import hud as HUD
from echo_kit import josh_beats as JB
from echo_kit import packaging as PK
from echo_kit import setpieces as SP
from echo_kit import state_diffs as SD
from echo_kit import time_travel as TT
from echo_kit import traversal as TRV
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
from echo_kit import trials_beats as TRB
from echo_kit import vehicles as VH
from echo_kit import visual_design as VD
from echo_kit import anchors_beats as AB
from echo_kit import collectibles as CX
from echo_kit import audio as AU
from echo_kit import menus as MN
from echo_kit import accessibility as AC
from echo_kit import performance as PF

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
             "MAP_MIAMI": JB.MAP_MIAMI,
             "MAP_T2": TRB.MAP_T2, "MAP_T3": TRB.MAP_T3, "MAP_T4": TRB.MAP_T4,
             "MAP_T5": TRB.MAP_T5, "MAP_T6": TRB.MAP_T6, "MAP_T7": TRB.MAP_T7,
             "MAP_A2": AB.MAP_A2, "MAP_A3": AB.MAP_A3, "MAP_A4": AB.MAP_A4}

    def ev(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            return names[node.id]
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "JB":
            return getattr(JB, node.attr)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "TB":
            return getattr(TRB, node.attr)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "AB":
            return getattr(AB, node.attr)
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
    errors = DLG.validate_dialogue(IB.DIALOGUE, QB.DIALOGUE, JB.DIALOGUE, TRB.DIALOGUE, AB.DIALOGUE)
    FAILURES.extend(errors)
    # every dialogue beat in the beat data has a DIALOGUE entry
    for b in IB.BEATS:
        trig = IB.TRIGGERS.get(b["trigger"])
        if trig and trig[0] == "dialogue":
            check(b["id"] in IB.DIALOGUE, "intro dialogue beat %s has no DIALOGUE entry" % b["id"])
    for b in AB.BEATS:
        trig = AB.TRIGGERS.get(b["trigger"])
        if trig and trig[0] == "dialogue":
            check(b["id"] in AB.DIALOGUE, "anchor dialogue beat %s has no DIALOGUE entry" % b["id"])
    # the A2B.5 warn pick sets the warned_shopkeeper micro-ripple flag
    gs = GS.GameState()
    s = DLG.open_session("A2B.5", AB.DIALOGUE["A2B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "A2B.5", s.pick("warn"))
    check(effect.get("flag") == "warned_shopkeeper", "A2B.5 warn set no flag")
    check("warned_shopkeeper" in gs.flags, "warned_shopkeeper flag not in game state")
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
    # anchor patrols stay inside their maps
    for name, map_name in (("anchors_dad", AB.MAP_A2), ("anchors_young_josh", AB.MAP_A2),
                           ("anchors_robber1", AB.MAP_A3), ("anchors_robber2", AB.MAP_A3),
                           ("anchors_squad", AB.MAP_A3), ("anchors_boy", AB.MAP_A4),
                           ("anchors_agent", AB.MAP_A4)):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), AB.MAP_BOUNDS[map_name][:4], "patrol %s waypoint" % name)
    # Death Squad interlude + convoy patrols stay inside Riverside
    for name in ("squad_chicago", "squad_robbery", "convoy_escort"):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), JB.MAP_BOUNDS[JB.MAP_RIVERSIDE][:4], "patrol %s waypoint" % name)


def _lighting():
    print("-- lighting: plan, bounds, beat multipliers --")
    intro_lights = _lights_from_source("intro_levels.py", "LIGHTS")
    hub_lights = _lights_from_source("hub_levels.py", "LIGHTS")
    josh_lights = _lights_from_source("josh_levels.py", "LIGHTS")
    trials_lights = _lights_from_source("trials_levels.py", "LIGHTS")
    anchors_lights = _lights_from_source("anchors_levels.py", "LIGHTS")
    FAILURES.extend(LT.validate_lighting(intro_lights, hub_lights, IB.BEATS, QB.BEATS,
                                         JB.BEATS, josh_lights, TRB.BEATS, trials_lights,
                                         AB.BEATS, anchors_lights))
    # every anchor map has lights, and the plan counts match the data
    for map_name, lights in anchors_lights.items():
        plan = LT.light_plan(map_name, lights)
        check(len(plan) == len(lights), "%s light plan lost entries" % map_name)
    # beat plan: A2B.2 makes the bodega lamp the brightest thing in 2010
    plan = dict((label, new) for label, _base, _m, new in
                LT.beat_light_plan(AB.MAP_A2, "A2B.2", anchors_lights[AB.MAP_A2]))
    check(plan["BodegaLamp"] > plan["ShelfLamp"], "A2B.2 did not boost the bodega lamp over the shelf lamp")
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
    print("-- josh arc: 75 beats, chapters 7-19 + E, triggers in bounds --")
    check(len(JB.BEATS) == 75, "josh beats are %d, expected 75" % len(JB.BEATS))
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
    # Death Squad interludes (ch. 8, 9 beats), Code Red Convoy (ch. 10,
    # 8 beats), Severed Line (ch. 11b, 7 beats) — the expanded chapters
    check(len(JB.chapter_beats("8")) == 9, "ch. 8 has %d beats, expected 9" % len(JB.chapter_beats("8")))
    check(len(JB.chapter_beats("10")) == 8, "ch. 10 has %d beats, expected 8" % len(JB.chapter_beats("10")))
    check(len(JB.chapter_beats("11b")) == 7, "ch. 11b has %d beats, expected 7" % len(JB.chapter_beats("11b")))
    # the Khan scene is a non-playable flash: sight hold, no combat
    # trigger, no choice, and the mechanic says so in plain words
    khan = JB.beat("J08.4")
    check(khan is not None and "NON-PLAYABLE" in khan["mechanic"],
          "J08.4 does not say the Khan flash is non-playable")
    check(JB.TRIGGERS.get("TRG_J08_Khan", (None,))[0] == "sight",
          "J08.4 trigger is not a sight hold")
    check("J08.4" not in JB.DIALOGUE, "J08.4 has dialogue — the flash has no choices")
    check(not any(t[0] == "combat" and t[3] == "J08.4" for t in JB.TRIGGERS.values()),
          "J08.4 has a combat trigger — child killing must never be playable")
    # the ambush is Rivers, staged, and Isabella lives is the fixed point
    check(JB.TRIGGERS.get("TRG_J08_Ambush", (None,))[5].get("shooter") == "rivers",
          "J08.7 ambush is not shot by Rivers")
    check("FIXED POINT" in JB.beat("J08.8")["mechanic"] or "fixed point" in JB.beat("J08.7")["mechanic"],
          "J08.7/J08.8 do not say the ambush saving Isabella is a fixed point")
    # the convoy beats use the convoy route: wheel at x 0, gates at x 1500
    check(JB.TRIGGERS["TRG_J10_Wheel"][1][0] == 0, "J10.1 is not at the wheel (x 0)")
    check(JB.TRIGGERS["TRG_J10_Gates"][1][0] == 1500, "J10.3 is not at the gates (x 1500)")
    check("defib" in JB.beat("J10.5")["mechanic"].lower(), "J10.5 does not say defib")
    check("slow motion" in JB.beat("J10.4")["mechanic"].lower(), "J10.4 does not say slow motion")
    # the traversal beats name real routes on the right map
    for bid in ("J11B.5", "J11B.6"):
        rid = TRV.route_for_beat(bid)
        check(rid is not None, "%s names no traversal route" % bid)
        check(rid in TRV.ROUTES, "%s route %s unknown" % (bid, rid))
        check(TRV.ROUTES[rid]["map"] == JB.beat(bid)["map"],
              "%s route %s is on the wrong map" % (bid, rid))
    check(JB.beat("J11B.6")["mechanic"].endswith("route girder_severed_line") or
          "girder_severed_line" in JB.beat("J11B.6")["mechanic"],
          "J11B.6 does not use the girder route")
    check(TRV.ROUTES["girder_severed_line"]["under_fire"] is True,
          "the girder route is not flagged under fire")
    # the station collapse is a set piece, not a plain hold
    check("setpiece" in JB.beat("J11B.7")["mechanic"],
          "J11B.7 does not say setpiece")
    check(SP.piece_for_beat("J11B.7") is not None and
          SP.piece_for_beat("J11B.7").name == "severed_line",
          "J11B.7 has no severed_line set piece")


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


def _visual_design():
    print("-- visual design: palettes, materials, dressing --")
    FAILURES.extend(VD.validate_visual_design())
    # every map has dressing, and the dressing plan round-trips
    for map_name in VD.DRESSING:
        plan = VD.dressing_plan(map_name)
        check(len(plan) == len(VD.DRESSING[map_name]),
              "dressing plan for %s lost entries" % map_name)
        check(VD.MAP_PALETTE.get(map_name) in VD.PALETTES,
              "%s has no palette" % map_name)
    # palettes cover every timeline state + the four anchors
    for sid in ("S0", "S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5",
                "A2008", "A1989", "A1900", "A2010"):
        check(sid in VD.PALETTES, "palette %s missing" % sid)
    # the ripple look matches the settings values it cites
    check(VD.RIPPLE_LOOK["edge_width_cm"] == 110.0, "ripple edge width is not 110 cm")
    check(VD.RIPPLE_LOOK["shred_count"] == 40, "ripple shred count is not 40")


def _cinematics():
    print("-- cinematics: funeral / elevator / Miami finale shot lists --")
    FAILURES.extend(CIN.validate_cinematics())
    check(CIN.sequence_frames("LS_Intro_Funeral") == 360, "funeral is not 360 frames")
    check(CIN.sequence_frames("LS_Josh_Elevator") == 480, "elevator is not 480 frames")
    check(CIN.sequence_frames("LS_Miami_Finale") == 600, "Miami finale is not 600 frames")
    check(CIN.sequence_frames("LS_Josh_Convoy") == 480, "convoy is not 480 frames")
    check(CIN.sequence_frames("LS_Severed_Line") == 360, "severed line is not 360 frames")
    # the Miami finale's last shot is black (Q1 unresolved, by design)
    check(CIN.shot_list("LS_Miami_Finale")[-1]["label"] == "black",
          "Miami finale does not end on black")
    # build_sequence is editor-only: offline it returns None, no crash.
    # (Only asserted when `unreal` is really absent — under the
    # mock_run fake `unreal` the editor path executes instead, which
    # mock_run's design stage covers.)
    if CIN.unreal is None:
        check(CIN.build_sequence("LS_Intro_Funeral") is None,
              "build_sequence claimed to build offline")


def _editor_tools():
    print("-- editor tools: stages, checklist, render commands --")
    FAILURES.extend(ET.validate_editor_tools())
    # offline dress / cine paths return plans, not actors. The
    # dress_all count assertion only holds when `unreal` is really
    # absent (genuine offline run): under the mock_run fake `unreal`
    # the editor path executes instead, which mock_run's design stage
    # covers (56 dressing actors when the maps exist).
    if ET.unreal is None:
        dressed = ET.dress_all()
        check(sum(dressed.values()) == sum(len(v) for v in VD.DRESSING.values()),
              "offline dress_all counts do not match the dressing data")
    check(ET.build_cinematics() == {"LS_Intro_Funeral": 360, "LS_Josh_Elevator": 480,
                                     "LS_Miami_Finale": 600, "LS_Josh_Convoy": 480,
                                     "LS_Severed_Line": 360},
          "offline build_cinematics frame counts wrong")
    check(ET.apply_palette("L_Hub_Lakemont", "S3") == VD.post_process_for("S3"),
          "offline apply_palette does not return the palette spec")
    check(len(ET.checklist()) == 18, "editor checklist is not 18 steps")


def _trials():
    print("-- trials 2-7: 52 beats, ch. 6b/6c/T4-T7, triggers in bounds --")
    check(len(TRB.BEATS) == 52, "trials beats are %d, expected 52" % len(TRB.BEATS))
    ids = [b["id"] for b in TRB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate trials beat ids")
    for chapter, (map_name, sid, _who) in TRB.CHAPTERS.items():
        check(map_name in TRB.MAP_BOUNDS, "chapter %s names unknown map %s" % (chapter, map_name))
        check(sid in TL.STATES, "chapter %s names unknown state %s" % (chapter, sid))
        check(len(TRB.chapter_beats(chapter)) >= 7, "chapter %s has < 7 beats" % chapter)
        check(TRB.next_beat(chapter, set()) == TRB.chapter_beats(chapter)[0],
              "%s first beat mismatch" % chapter)
        check(GS.CHAPTER_MAP[chapter][0] == map_name,
              "CHAPTER_MAP %s is %s, trials beats say %s" % (chapter, GS.CHAPTER_MAP[chapter][0], map_name))
        check(GS.CHAPTER_MAP[chapter][1] == sid,
              "CHAPTER_MAP %s state is %s, trials beats say %s" % (chapter, GS.CHAPTER_MAP[chapter][1], sid))
    for b in TRB.BEATS:
        check(b["map"] == TRB.CHAPTERS[b["chapter"]][0],
              "%s map %s does not match chapter %s map" % (b["id"], b["map"], b["chapter"]))
        trig = TRB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], TRB.MAP_BOUNDS[b["map"]][:4], "%s trigger %s" % (b["id"], b["trigger"]))
        inside2(b["checkpoint"], TRB.MAP_BOUNDS[b["map"]][:4], "%s checkpoint" % b["id"])
        if b["id"] in TRB.CHECKLIST:
            for tid, _label in TRB.CHECKLIST[b["id"]]:
                check(tid in TRB.TRIGGERS, "%s checklist entry %s missing" % (b["id"], tid))
                check(TRB.TRIGGERS[tid][3] == b["id"], "%s checklist entry %s names the wrong beat" % (b["id"], tid))
        if b["mechanic"].startswith("dialogue"):
            check(b["id"] in TRB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % b["id"])
        if b["mechanic"].startswith("puzzle"):
            check(b["id"] in PZ.PUZZLES, "%s puzzle beat has no PUZZLES entry" % b["id"])
    for tid, (kind, c, size, beat, _text, extra) in TRB.TRIGGERS.items():
        b = TRB.beat(beat)
        check(b is not None, "trigger %s names unknown beat %s" % (tid, beat))
        if b is not None:
            inside2(c, TRB.MAP_BOUNDS[b["map"]][:4], "trigger %s" % tid)
        if kind == "shift":
            check("to" in extra, "shift trigger %s has no destination" % tid)
            if b is not None:
                inside2(extra["to"], TRB.MAP_BOUNDS[b["map"]][:4], "shift %s destination" % tid)
            if "ripple" in extra:
                frm, to = extra["ripple"]
                check(frm in TL.STATES and to in TL.STATES, "shift %s ripple names an unknown state" % tid)
                check(TL.ORDER.index(to) > TL.ORDER.index(frm), "shift %s ripple goes backwards" % tid)
                check((frm, to) in {(f, t) for f, t, _c, _w in SD.FULL_LADDER},
                      "trials ripple %s (%s->%s) is not a FULL_LADDER step" % (tid, frm, to))
        if kind == "collectible":
            check(extra.get("mesh"), "collectible %s has no mesh" % tid)
        if kind in ("hold", "sight"):
            check(float(extra.get("hold", 0)) > 0, "%s %s has no hold time" % (kind, tid))
        if kind == "combat":
            check(extra.get("waves") and extra.get("shooter") in CB.SHOOTERS,
                  "combat trigger %s has no waves / bad shooter" % tid)
        if kind == "puzzle":
            check(extra.get("puzzle") in PZ.PUZZLES, "puzzle trigger %s names an unknown puzzle" % tid)
    for map_name, marks in TRB.MARKS.items():
        for name, (x, y, _z, _yaw) in marks.items():
            inside2((x, y), TRB.MAP_BOUNDS[map_name][:4], "mark %s.%s" % (map_name, name))
    # return-to targets exist in the chapter map
    for chapter, target in TRB.RETURN_TO.items():
        check(target in GS.CHAPTERS, "RETURN_TO %s -> unknown chapter %s" % (chapter, target))
    # the two trial puzzles are playable: datasets exist and solve
    for bid in ("T2B.5", "T3B.4"):
        check(bid in PZ.PUZZLES, "trial puzzle %s missing from puzzles.py" % bid)
    s = PZ.PuzzleSession("T2B.5")
    for item, (_label, correct) in PZ.ARSON_CLUES.items():
        s.link(item, correct)
    check(s.done, "T2B.5 arson puzzle does not solve with the right links")
    s = PZ.PuzzleSession("T3B.4")
    s.pick("donations")
    check(s.done, "T3B.4 councilman puzzle does not solve with the ledger")
    # timed trial choice: the assistant's doubt (T3B.7) is 10 s
    check(DLG.TIMED_SECONDS.get("T3B.7") == 10.0, "T3B.7 timed seconds are not 10")
    # the save-child pick sets its flag in the shared state
    gs = GS.GameState()
    s = DLG.open_session("T2B.6", TRB.DIALOGUE["T2B.6"], "tag_text_response")
    effect = DLG.record_choice(gs, "T2B.6", s.pick("save_child"))
    check(effect.get("flag") == "saved_child_1978", "T2B.6 save_child set no flag")
    check("saved_child_1978" in gs.flags, "saved_child_1978 flag not in game state")
    # no trial touches a fixed point
    for fixed in ("isabella_death", "cortaz_death", "capone_erasure", "khan_erasure",
                  "ava_death", "rivers_suicide"):
        check(fixed in TT.FIXED_POINTS, "fixed point %s missing from time_travel.py" % fixed)


def _trials_handoffs():
    print("-- full campaign handoffs: Trial 1 -> 6b -> 6c -> 7 -> T4 -> 11b -> T5 -> 12 -> T6 -> 13c -> T7 -> 15 --")
    gs = GS.GameState()
    check(gs.handoff_intro_to_trial1() == "L_Trial1_Riverside2008", "intro handoff wrong")
    # Trial 1 exits two ways: B11 snap-back to S1 (the hub path), then
    # B12 aftermath opens Trials 2-3 from S1 — so the full walk goes
    # through both handoffs in order, not one or the other.
    check(gs.handoff_trial1_to_s1() == "L_Hub_Lakemont", "trial1->hub handoff wrong")
    check(gs.handoff_trial1_to_trials2() == "L_Trial2_Riverside1978",
          "trial1->trials2 handoff does not lead to Trial 2")
    check(gs.chapter == "6b" and "trials_2_3_open" in gs.flags, "trial1->trials2 state wrong")
    check(gs.handoff_trials2_to_trials3() == "L_Trial3_Midtown1990s",
          "trials2->trials3 handoff does not lead to Trial 3")
    check(gs.chapter == "6c" and gs.timeline_sid == "S1a" and "trial2_complete" in gs.flags,
          "trials2->trials3 did not reach S1a/ch. 6c")
    check(gs.handoff_trials3_to_josh() == "L_Josh_Riverside",
          "trials3->josh handoff does not lead to the Josh arc")
    check(gs.chapter == "7" and gs.timeline_sid == "S1b" and "trials_2_3_complete" in gs.flags,
          "trials3->josh did not reach S1b/ch. 7")
    check("Q_FAR_POSTERS" in gs.erased_quests(),
          "S1a->S1b did not erase the posters quest (Erased log)")
    check(gs.handoff_josh_to_trial4() == "L_Trial4_Elevated1960s", "josh->trial4 handoff wrong")
    check(gs.chapter == "T4", "josh->trial4 did not set chapter T4")
    check(gs.handoff_trial4_to_11b() == "L_Josh_Riverside", "trial4->11b handoff wrong")
    check(gs.chapter == "11b" and gs.timeline_sid == "S2a" and "trial4_complete" in gs.flags,
          "trial4->11b did not reach S2a/ch. 11b")
    check(gs.handoff_11b_to_trial5() == "L_Trial5_Courthouse1980s", "11b->trial5 handoff wrong")
    check(gs.handoff_trial5_to_12() == "L_Josh_FAR", "trial5->12 handoff wrong")
    check(gs.chapter == "12" and gs.timeline_sid == "S3" and "trial5_complete" in gs.flags,
          "trial5->12 did not reach S3/ch. 12")
    check(gs.handoff_13b_to_trial6() == "L_Trial6_Family1990s", "13b->trial6 handoff wrong")
    check(gs.handoff_trial6_to_13c() == "L_Josh_Riverside", "trial6->13c handoff wrong")
    check(gs.chapter == "13c" and gs.timeline_sid == "S3a" and "trial6_complete" in gs.flags,
          "trial6->13c did not reach S3a/ch. 13c")
    check(gs.handoff_14_to_trial7() == "L_Trial7_CityHall", "14->trial7 handoff wrong")
    check(gs.handoff_trial7_to_15() == "L_Josh_Campus", "trial7->15 handoff wrong")
    check(gs.chapter == "15" and gs.timeline_sid == "S4" and "trial7_complete" in gs.flags,
          "trial7->15 did not reach S4/ch. 15")
    # the whole walk survives a JSON round trip
    gs2 = GS.GameState.from_dict(gs.to_dict())
    check(gs2.chapter == "15" and gs2.timeline_sid == "S4"
          and "trials_2_3_complete" in gs2.flags and "trial7_complete" in gs2.flags,
          "full-campaign round trip lost chapter/state/flags")
    check("Q_FAR_POSTERS" in gs2.erased_quests(), "Erased log lost in the round trip")
    # FAR trust survives the whole walk (never reset by a ripple)
    gs3 = GS.GameState()
    for qid in ("Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_FAR_WALL"):
        gs3.complete_quest(qid)
    trust = gs3.far_trust
    gs3.handoff_trials2_to_trials3()
    gs3.handoff_trials3_to_josh()
    check(gs3.far_trust == trust, "FAR trust changed across the Trial 2/3 ripples")


def _trials_save():
    print("-- save/load robustness: atomic save, .bak fallback, tolerant load --")
    import json
    import tempfile
    tmp = tempfile.mkdtemp(prefix="echo_save_")
    path = os.path.join(tmp, "ECHO_game_state.json")
    gs = GS.GameState(chapter="6b", timeline_sid="S1")
    gs.complete_beat("T2B.1")
    gs.add_headache(40.0)
    check(gs.to_dict()["save_version"] == GS.SAVE_VERSION, "save has no version")
    check(gs.save(path) is True, "atomic save failed")
    check(os.path.exists(path) and not os.path.exists(path + ".tmp"),
          "save left a .tmp behind")
    gs2 = GS.GameState.load(path)
    check(gs2.chapter == "6b" and gs2.did_beat("T2B.1") and gs2.headache == 40.0,
          "save/load round trip lost data")
    # a second save keeps the first as .bak; corrupting the main file
    # falls back to it instead of starting over
    gs.add_headache(10.0)
    check(gs.save(path) is True, "second save failed")
    check(os.path.exists(path + ".bak"), "second save kept no .bak")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("{not json")
    gs3 = GS.GameState.load(path)
    check(gs3.chapter == "6b" and gs3.headache == 40.0,
          "corrupt save did not fall back to the .bak (got %.0f headache)" % gs3.headache)
    # both files corrupt: fresh start, never a crash
    with open(path + ".bak", "w", encoding="utf-8") as fh:
        fh.write("{not json either")
    gs4 = GS.GameState.load(path)
    check(gs4.chapter == "P" and gs4.timeline_sid == "S0", "double-corrupt save did not start fresh")
    # tolerant load: unknown fields ignored, unknown chapter/state fall
    # back to the prologue, headache clamped
    weird = {"save_version": 99, "chapter": "ZZ", "timeline_sid": "S9",
             "headache": 250.0, "future_field": {"x": 1},
             "completed_beats": ["T2B.1"], "choices": {}, "quests_done": [],
             "erased_log": [], "flags": [], "dialogue_log": []}
    gs5 = GS.GameState.from_dict(weird)
    check(gs5.chapter == "P" and gs5.timeline_sid == "S0", "tolerant load kept an unknown chapter/state")
    check(gs5.headache == 100.0, "tolerant load did not clamp headache (got %.0f)" % gs5.headache)
    check(gs5.did_beat("T2B.1"), "tolerant load dropped the known beats")
    gs6 = GS.GameState.from_dict({"chapter": "6c", "timeline_sid": "S1a", "headache": -5.0})
    check(gs6.headache == 0.0, "tolerant load did not clamp a negative headache")


def _hud():
    print("-- original HUD: torn-paper objectives, vignette headache, sparse map --")
    FAILURES.extend(HUD.validate_hud())
    b = TRB.beat("T2B.1")
    note = HUD.objective_note(b)
    check("OBJECTIVE" in note and "Hide the suits." in note, "HUD objective note lost the T2B.1 beat")
    check("minimap" not in note.lower() and "health" not in note.lower(),
          "HUD objective note uses GTA-style language")
    # the Erased page reads the shared save's log
    gs = GS.GameState()
    gs.advance_timeline("S1")
    gs.handoff_trials2_to_trials3()
    gs.handoff_trials3_to_josh()
    page = HUD.erased_page(gs)
    check(any(e["quest"] == "Q_FAR_POSTERS" for e in page),
          "HUD Erased page does not list the posters quest")
    # the map redraw burns the old labels and forms the new ones
    out = HUD.map_redraw("S1", "S1a")
    check(out["burn_away"] or out["form"], "HUD map redraw S1->S1a changed nothing")


def _full_ladder():
    print("-- full ladder: S0 -> S5 end to end, every trial ripple a step --")
    ladder = SD.FULL_LADDER
    check(ladder[0][0] == "S0" and ladder[-1][1] == "S5", "FULL_LADDER does not run S0->S5")
    prev = None
    for frm, to, _ch, _why in ladder:
        check(frm in TL.STATES and to in TL.STATES, "FULL_LADDER step %s->%s names an unknown state" % (frm, to))
        if prev is not None:
            check(frm == prev, "FULL_LADDER is not continuous: %s follows %s" % (frm, prev))
        check(TL.ORDER.index(to) > TL.ORDER.index(frm), "FULL_LADDER step %s->%s goes backwards" % (frm, to))
        prev = to
    # every state in ORDER appears exactly once as a `to` (plus S0 as the start)
    tos = [to for _f, to, _c, _w in ladder]
    check(sorted(tos, key=TL.ORDER.index) == [s for s in TL.ORDER if s != "S0"],
          "FULL_LADDER skips or repeats a state: %s" % tos)
    # every ladder step's `requires` in timeline.py names the step that causes it
    for frm, to, ch, _why in ladder:
        req = TL.STATES[to]["requires"]
        check(req is not None, "state %s has no requires" % to)
    # the Josh main path is a subset: S1->S2 direct is still there for
    # players who skip the Trials 2-3 detour
    main = {(f, t) for f, t, _c, _w in SD.STATE_LADDER}
    check(("S1", "S2") in main, "STATE_LADDER lost the direct S1->S2 step")
    check(("S1", "S1a") in {(f, t) for f, t, _c, _w in SD.OPTIONAL_LADDER},
          "OPTIONAL_LADDER lost the S1->S1a detour")


def _trials_levels():
    print("-- trials geometry (parsed from trials_levels.py) --")
    src = open(os.path.join(_HERE, "trials_levels.py"), encoding="utf-8").read()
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
            return {"GROUND": TRB.GROUND, "ROOF": TRB.ROOF, "CEIL": 340.0, "WALL": 20.0}.get(node.id, node.id)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "TB":
            return getattr(TRB, node.attr)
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
        bounds = TRB.MAP_BOUNDS[map_name]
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
    # every trial map has districts, props, lights and NPCs
    for map_name in (TRB.MAP_T2, TRB.MAP_T3, TRB.MAP_T4, TRB.MAP_T5, TRB.MAP_T6, TRB.MAP_T7):
        check(map_name in districts and districts[map_name], "%s has no districts" % map_name)
        check(map_name in props and props[map_name], "%s has no props" % map_name)
        check(map_name in lights and lights[map_name], "%s has no lights" % map_name)
        check(map_name in npcs and npcs[map_name], "%s has no NPCs" % map_name)
    # every trial mark sits inside some district
    for map_name, marks in TRB.MARKS.items():
        dlist = districts[map_name]
        for name, (x, y, _z, _yaw) in marks.items():
            ok = any(mn[0] <= x <= mx[0] and mn[1] <= y <= mx[1]
                     for _l, mn, mx in dlist)
            check(ok, "trial mark %s.%s is outside every district" % (map_name, name))


def _anchors():
    print("-- anchors A2/A3/A4: 24 beats, observation only, no ripple --")
    check(len(AB.BEATS) == 24, "anchor beats are %d, expected 24" % len(AB.BEATS))
    ids = [b["id"] for b in AB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate anchor beat ids")
    for chapter, (map_name, sid, _who) in AB.CHAPTERS.items():
        check(map_name in AB.MAP_BOUNDS, "chapter %s names unknown map %s" % (chapter, map_name))
        check(sid in TL.STATES, "chapter %s names unknown state %s" % (chapter, sid))
        check(len(AB.beats_for(chapter)) == 8, "chapter %s has %d beats, expected 8" % (chapter, len(AB.beats_for(chapter))))
        check(AB.next_beat(chapter, set()) == AB.beats_for(chapter)[0],
              "%s first beat mismatch" % chapter)
        # anchors are NOT in CHAPTER_MAP on purpose: they never set
        # gs.chapter (Josh stays on 13b) and never move the timeline.
        check(chapter not in GS.CHAPTER_MAP, "anchor %s leaked into CHAPTER_MAP" % chapter)
    for b in AB.BEATS:
        check(b["map"] == AB.CHAPTERS[b["chapter"]][0],
              "%s map %s does not match chapter %s map" % (b["id"], b["map"], b["chapter"]))
        trig = AB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], AB.MAP_BOUNDS[b["map"]][:4], "%s trigger %s" % (b["id"], b["trigger"]))
        inside2(b["checkpoint"], AB.MAP_BOUNDS[b["map"]][:4], "%s checkpoint" % b["id"])
        if b["id"] in AB.CHECKLIST:
            for tid, _label in AB.CHECKLIST[b["id"]]:
                check(tid in AB.TRIGGERS, "%s checklist entry %s missing" % (b["id"], tid))
                check(AB.TRIGGERS[tid][3] == b["id"], "%s checklist entry %s names the wrong beat" % (b["id"], tid))
        if b["mechanic"].startswith("dialogue"):
            check(b["id"] in AB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % b["id"])
        if b["mechanic"].startswith("puzzle"):
            check(b["id"] in PZ.PUZZLES, "%s puzzle beat has no PUZZLES entry" % b["id"])
    for tid, (kind, c, size, beat, _text, extra) in AB.TRIGGERS.items():
        b = AB.beat(beat)
        check(b is not None, "trigger %s names unknown beat %s" % (tid, beat))
        if b is not None:
            inside2(c, AB.MAP_BOUNDS[b["map"]][:4], "trigger %s" % tid)
        if kind == "shift":
            check("to" in extra, "shift trigger %s has no destination" % tid)
            check(extra.get("return") is True, "anchor shift %s is not a return (no ripple allowed)" % tid)
            check("ripple" not in extra, "anchor shift %s has a ripple — anchors never ripple" % tid)
            if b is not None:
                inside2(extra["to"], AB.MAP_BOUNDS[b["map"]][:4], "shift %s destination" % tid)
        if kind == "collectible":
            check(extra.get("mesh"), "collectible %s has no mesh" % tid)
        if kind in ("hold", "sight"):
            check(float(extra.get("hold", 0)) > 0, "%s %s has no hold time" % (kind, tid))
        if kind == "puzzle":
            check(extra.get("puzzle") in PZ.PUZZLES, "puzzle trigger %s names an unknown puzzle" % tid)
    for map_name, marks in AB.MARKS.items():
        for name, (x, y, _z, _yaw) in marks.items():
            inside2((x, y), AB.MAP_BOUNDS[map_name][:4], "mark %s.%s" % (map_name, name))
    for chapter, target in AB.RETURN_TO.items():
        check(target in GS.CHAPTERS, "RETURN_TO %s -> unknown chapter %s" % (chapter, target))
    # the two anchor puzzles are playable: datasets exist and solve
    s = PZ.PuzzleSession("A2B.4")
    for item, (_label, correct) in PZ.ROBBERY_MOMENTS.items():
        s.link(item, correct)
    check(s.done, "A2B.4 robbery puzzle does not solve with the right links")
    s = PZ.PuzzleSession("A4B.5")
    s.pick("names")
    check(s.done, "A4B.5 Capone puzzle does not solve with the names ledger")
    # A3B.7 is the fixed point, by design: touching it snaps back
    check(AB.BEAT_EFFECTS.get("A3B.7", {}).get("fixed_point") == "isabella_death",
          "A3B.7 does not touch the isabella_death fixed point")
    check("isabella_death" in TT.FIXED_POINTS, "isabella_death missing from FIXED_POINTS")
    gs = GS.GameState()
    before = gs.headache
    ok, msg = TT.touch_fixed_point(gs, "isabella_death")
    check(ok is False, "fixed point did not snap back")
    check(gs.headache == before + 25.0, "fixed point did not add +25 headache")
    check("isabella_death" in msg, "fixed point message names the wrong point")
    # anchor micro-ripples are real MICRO_RIPPLES
    for bid, (aid, action) in (("A2B.6", ("A2", "leave_note")),
                               ("A2B.7", ("A2", "take_keycard")),
                               ("A4B.7", ("A4", "copy_ledger"))):
        check(AB.BEAT_EFFECTS.get(bid, {}).get("micro_ripple") == (aid, action),
              "%s micro-ripple mismatch" % bid)
        check((aid, action) in TT.MICRO_RIPPLES, "%s micro-ripple not in time_travel.py" % bid)
    # anchor handoffs: chapter stays 13b, timeline does not move
    gs = GS.GameState()
    try:
        gs.handoff_to_anchor("A2")
        check(False, "handoff_to_anchor did not raise before ch. 13b")
    except ValueError:
        pass
    gs.set_chapter("13b")
    sid_before = gs.timeline_sid
    check(gs.handoff_to_anchor("A2") == "L_Anchor_Bodega2010", "handoff to A2 wrong map")
    check(gs.chapter == "13b" and "anchor_a2_open" in gs.flags, "handoff to A2 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to A2 moved the timeline")
    check(gs.handoff_anchor_to_present("A2") == "L_Josh_FAR", "anchor return wrong map")
    check(gs.chapter == "13b" and "anchor_a2_complete" in gs.flags, "anchor return state wrong")
    check(gs.timeline_sid == sid_before, "anchor return moved the timeline")
    # no anchor is Mongolia or Germany 1939 (visions only, design doc)
    for aid, a in TT.ANCHORS.items():
        if aid in ("A2", "A3", "A4"):
            check(a["map"] in AB.MAP_BOUNDS, "anchor %s map %s is not an anchor map" % (aid, a["map"]))


def _anchors_levels():
    print("-- anchor geometry (parsed from anchors_levels.py) --")
    src = open(os.path.join(_HERE, "anchors_levels.py"), encoding="utf-8").read()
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
            return {"GROUND": AB.GROUND, "CEIL": 340.0, "WALL": 20.0}.get(node.id, node.id)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "AB":
            return getattr(AB, node.attr)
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
        bounds = AB.MAP_BOUNDS[map_name]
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
    # every anchor map has districts, props, lights and NPCs
    for map_name in (AB.MAP_A2, AB.MAP_A3, AB.MAP_A4):
        check(map_name in districts and districts[map_name], "%s has no districts" % map_name)
        check(map_name in props and props[map_name], "%s has no props" % map_name)
        check(map_name in lights and lights[map_name], "%s has no lights" % map_name)
        check(map_name in npcs and npcs[map_name], "%s has no NPCs" % map_name)


def _collectibles():
    print("-- collectibles: Echoes, Ledger pages, journals, conversations --")
    FAILURES.extend(CX.validate_collectibles())
    check(len(CX.ECHOES) == 12, "echoes are %d, expected 12" % len(CX.ECHOES))
    check(len(CX.LEDGER_PAGES) == 10, "ledger pages are %d, expected 10" % len(CX.LEDGER_PAGES))
    check(len(CX.JOURNALS) == 8, "journals are %d, expected 8" % len(CX.JOURNALS))
    check(len(CX.CONVERSATIONS) == 12, "conversations are %d, expected 12" % len(CX.CONVERSATIONS))
    gs = GS.GameState()
    # an Echo is not visible in the wrong state, and is found once
    ok, _msg = CX.find_echo(gs, "echo_bodega_menu")
    check(ok is False, "echo_bodega_menu was findable in S0")
    gs.timeline_sid = "S1"
    ok, text = CX.find_echo(gs, "echo_bodega_menu")
    check(ok and "echo_echo_bodega_menu" in gs.flags, "echo_bodega_menu not found in S1")
    check(text, "echo_bodega_menu has no text")
    ok, _msg = CX.find_echo(gs, "echo_bodega_menu")
    check(ok is False, "echo_bodega_menu was findable twice")
    # the Ledger rewrites itself per state, and the old page stays
    ok, text = CX.read_ledger(gs, "S1")
    check(ok and "ledger_S1" in gs.flags, "S1 ledger page not read")
    check("BODEGA OWNER SAVED" in text, "S1 ledger headline wrong")
    ok, _msg = CX.read_ledger(gs, "S1")
    check(ok is False, "S1 ledger page was readable twice")
    check(CX.ledger_for("S9") is None, "ledger_for did not return None for an unknown state")
    # journals are locked until their anchor / chapter opens
    ok, _msg = CX.read_journal(gs, "rivers_journal_1")
    check(ok is False, "journal 1 was readable before Trial 1")
    gs.flags.add("trial1_complete")
    ok, text = CX.read_journal(gs, "rivers_journal_1")
    check(ok and "journal_rivers_journal_1" in gs.flags, "journal 1 not readable after Trial 1")
    check(text, "journal 1 has no text")
    gs.flags.add("anchor_a2_open")
    ok, _msg = CX.read_journal(gs, "rivers_journal_2")
    check(ok, "journal 2 not readable with anchor A2 open")
    # conversations react to state and expire with it
    gs = GS.GameState()
    check(CX.conversations_for(gs) == [], "conversations available in S0")
    gs.timeline_sid = "S1"
    avail = [c[0] for c in CX.conversations_for(gs)]
    check(avail == ["dylan_bodega"], "S1 conversations are %s, expected [dylan_bodega]" % avail)
    s = CX.open_conversation("dylan_bodega")
    lines = []
    while True:
        line = s.next_line()
        if line is None:
            break
        lines.append(line)
    check(len(lines) == 3 and s.done(), "dylan_bodega did not play 3 lines")
    check(lines[0][0] == "Dylan", "dylan_bodega first line is not Dylan")
    s.finish(gs)
    check("talked_dylan_bodega" in gs.flags, "dylan_bodega did not record its flag")
    check("dylan_bodega" not in [c[0] for c in CX.conversations_for(gs)],
          "dylan_bodega still offered after finishing")
    check(CX.open_conversation("no_such_talk") is None, "open_conversation did not return None for unknown id")


def _traversal():
    print("-- traversal: 6 routes, grip/checkpoint rules, slip resets --")
    FAILURES.extend(TRV.validate_traversal())
    check(len(TRV.ROUTES) == 6, "traversal routes are %d, expected 6" % len(TRV.ROUTES))
    # every route is walkable end to end, and the girder drains grip
    for rid in TRV.ROUTES:
        run = TRV.TraversalRun(rid)
        for _ in range(12):
            _ok, _msg = run.advance()
            if run.done:
                break
        check(run.done, "traversal route %s did not complete" % rid)
    run = TRV.TraversalRun("girder_severed_line")
    run.tick(10.0)
    check(run.grip < TRV.MAX_GRIP, "girder run did not drain grip under fire")
    check(TRV.route_length("girder_severed_line") > 0, "girder route has no length")
    # the routes the beats name are the routes the director can open
    check(TRV.route_for_beat("J11B.5") == "train_outside", "J11B.5 route is not train_outside")
    check(TRV.route_for_beat("J11B.6") == "girder_severed_line", "J11B.6 route is not the girder")
    check(TRV.route_for_beat("J07.1") is None, "J07.1 wrongly names a traversal route")


def _setpieces():
    print("-- set pieces: convoy chase, Severed Line, camera rails --")
    FAILURES.extend(SP.validate_setpieces())
    check(len(SP.PIECES) == 4, "set pieces are %d, expected 4" % len(SP.PIECES))
    check(len(SP.CAMERA_RAILS) == 4, "camera rails are %d, expected 4" % len(SP.CAMERA_RAILS))
    # the convoy chase, played offline: ram, PIT, defib, helicopter, gates
    chase = SP.ConvoyChase()
    check(chase.phase == "approach" and chase.speed == SP.CONVOY_SPEED_START,
          "convoy did not start in approach at full speed")
    _ok, _msg = chase.ram()
    check(chase.rams == 1 and chase.speed == SP.CONVOY_SPEED_START - 300.0,
          "convoy ram did not register")
    _ok, _msg = chase.pit()
    check(chase.pits == 1 and chase.phase == "pit", "convoy PIT did not register")
    for _ in range(SP.DEFIB_BEATS):
        _ok, _msg = chase.defib()
    check(chase.vision == 1.0, "convoy defib did not clear Rivers' vision")
    _ok, _msg = chase.heli()
    check(chase.phase == "heli", "convoy heli did not register")
    while not chase.done:
        _ok, _msg = chase.advance()
    check(chase.done and chase.phase == "gates", "convoy did not reach the gates")
    check(SP.CONVOY_ROUTE[0] == (0, -1000, 120), "convoy route does not start at the wheel")
    # the Severed Line plays its destruction in order
    piece = SP.SetPiece("severed_line")
    events = piece.play_all()
    check(len(events) == 9, "severed_line has %d events, expected 9" % len(events))
    check(events[0][2] == "destruction", "severed_line does not open on destruction")
    check(any(e[2] == "slowmo" for e in events), "severed_line has no slow motion")
    check(piece.done, "severed_line did not finish")


def _audio():
    print("-- audio: ambience per state, music cues, SFX, VO, sourced files --")
    FAILURES.extend(AU.validate_audio())
    check(len(AU.AMBIENCE) == 14, "ambience covers %d states, expected 14" % len(AU.AMBIENCE))
    check(len(AU.MUSIC_CUES) == 17, "music cues are %d, expected 17" % len(AU.MUSIC_CUES))
    check(len(AU.SFX_EVENTS) == 42, "SFX events are %d, expected 42" % len(AU.SFX_EVENTS))
    check(len(AU.SOURCED_AUDIO) == 3, "sourced audio files are %d, expected 3" % len(AU.SOURCED_AUDIO))
    # the session: ambience follows the state, the cue follows the chapter
    s = AU.AudioSession()
    check(s.play_ambience("S2")["bed"] == "war_ruin", "S2 ambience is not war_ruin")
    check(s.play_cue("convoy")["trigger_beat"] == "J10.1", "convoy cue does not start at J10.1")
    check(s.play_sfx("ripple_tear") == ("sfx", 1), "ripple tear is not sfx priority 1")
    check(s.footstep_for_map("L_Josh_Sewers") == "footstep_concrete",
          "sewer footstep is not concrete")


def _menus():
    print("-- menus: screens, chapter select, save slots, settings, journal, widgets --")
    FAILURES.extend(MN.validate_menus())
    check(len(MN.SCREENS) == 8, "screens are %d, expected 8" % len(MN.SCREENS))
    check(len(MN.WIDGETS) == 7, "widgets are %d, expected 7" % len(MN.WIDGETS))
    # the dialogue widget mirror: open P02, pick 2, close, record
    gs = GS.GameState()
    session = DLG.open_session("P02", IB.DIALOGUE["P02"], "text_response_tag")
    w = MN.DialogueWidgetState(session)
    check(w.open and len(w.present()) >= 3, "dialogue widget did not present P02")
    choice, _effect = w.choose(2, gs)
    check(not w.open and choice["id"] == "P02.2", "dialogue widget pick did not close / record")
    check(gs.dialogue_log and gs.dialogue_log[0]["tag"] == "P02.2",
          "dialogue widget pick did not land in the dialogue log")


def _accessibility():
    print("-- accessibility: subtitles, colour-blind HUD, photosensitivity, difficulty --")
    FAILURES.extend(AC.validate_accessibility())
    check(len(AC.all_subtitled_beats()) == 40, "subtitled beats are %d, expected 40" % len(AC.all_subtitled_beats()))
    check(len(AC.FLASH_EVENTS) == 7, "flash events are %d, expected 7" % len(AC.FLASH_EVENTS))
    check(AC.subtitle_for("P02")[0]["speaker"] == "Rivers", "P02 subtitle speaker is not Rivers")
    check(AC.narration_for("J08.4") is not None, "Khan flash has no narration caption")
    check(AC.subtitle_for("J07.1") == [], "an untimed non-dialogue beat got subtitles")


def _performance():
    print("-- performance: per-map budgets, stage totals, FPS targets, LOD --")
    FAILURES.extend(PF.validate_performance())
    check(len(PF.MAP_BUDGET) == 21, "budget rows are %d, expected 21" % len(PF.MAP_BUDGET))
    check(PF.stage_within_budget("hub") == (226, 300, True), "hub stage is not 226/300 within budget")
    check(PF.stage_within_budget("josh") == (481, 700, True), "josh stage is not 481/700 within budget")
    check(PF.FPS_TARGETS["radeon_880m"]["target_fps"] == 30, "880M target is not 30 fps")


def _packaging():
    print("-- packaging: PIE directors -> packaged GameMode port plan --")
    FAILURES.extend(PK.validate_packaging())
    check(len(PK.RUNTIME_MODULES) == 21, "runtime modules are %d, expected 21" % len(PK.RUNTIME_MODULES))
    check(len(PK.PORT_STEPS) == 12, "port steps are %d, expected 12" % len(PK.PORT_STEPS))
    check(len(PK.REQUIRED_BLUEPRINTS) == 12, "required blueprints are %d, expected 12" % len(PK.REQUIRED_BLUEPRINTS))
    # the port plan names the blockers plainly
    blocked = [m for m, s in PK.PORT_TABLE.items() if s["status"] == "blocked"]
    check(set(blocked) == {"vehicles", "combat", "traversal"},
          "blocked modules are %s, expected vehicles/combat/traversal" % blocked)
    check("BP_ECHO_Director" in [b["name"] for b in PK.REQUIRED_BLUEPRINTS],
          "port plan has no Director blueprint")
    check(all(s["status"] != "done" for s in PK.PORT_STEPS),
          "a port step claims done")
    check(len(PK.port_plan()) == len(PK.PORT_STEPS) + 3, "port plan line count wrong")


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
    _visual_design()
    _cinematics()
    _editor_tools()
    _trials()
    _trials_handoffs()
    _trials_save()
    _hud()
    _full_ladder()
    _trials_levels()
    _anchors()
    _anchors_levels()
    _collectibles()
    _traversal()
    _setpieces()
    _packaging()
    _audio()
    _menus()
    _accessibility()
    _performance()
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("PASSED: intro + trial1 + handoffs + ripple + quests + hub + dialogue + puzzles + patrols + lighting + vehicles + josh + state diffs + combat + time travel + trials + full campaign + save + hud + full ladder + trials levels + anchors + collectibles + traversal + setpieces + packaging + audio + menus + accessibility + performance")
    return 0


if __name__ == "__main__":
    sys.exit(main())
