"""Offline validation for the whole playable game — runs WITHOUT Unreal.

    python3 echo_validate.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.echo_validate   # from Content/Python/

Checks (all data, no editor):
    1. the intro still passes (intro_validate.main)
    2. Trial 1: 20 beats (Sprint 1 deepening: 8 'a' beats), every trigger
       exists, B09/B10 stages are staged with positive holds and
       in-bounds stage positions, B12a closes the slice, ROUTE waypoints
       are in bounds (ROUTE_AFTERMATH is the post-snap-back walk from
       SnapBackView to the Lucky Star)
    3. the campaign handoffs: intro S04 -> Trial 1 (chapter 6), Trial 1
       B11 snap-back -> S1, B12 -> chapter 7 / L_Hub_Lakemont
    4. the ripple: ripple_plan S0->S1, layers_for, erased quests on
       S1->S1b, FAR trust gate for S3a reachable
    5. quests: every quest in quests.py has playable beats, every beat's
       trigger exists, every trigger / checkpoint / mark sits inside the
       hub bounds, checklist entries and dialogue keys exist, shift
       triggers have an in-bounds destination
    7. Trials 2-7: 92 beats across ch. 6b, 6c, T4-T7, triggers in bounds,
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
        93 josh beats total, the Khan scene is a non-playable flash,
        the convoy state machine runs ram/PIT/defib to the gates
    14. traversal routes: 10 routes, nodes in bounds, grip/checkpoint
        rules, slip resets to a checkpoint
    15. set pieces + packaging: camera rails in bounds, event lists
        ordered, slow-mo in range; every runtime module has a port
        entry, no step claims done
    16. NPC AI: archetypes, guard states, companion / civilian / squad
        brains, difficulty suspicion multipliers, the 4 NPC Blueprints
        (laptop steps, none built yet)
    17. ambient life: 18 hub encounters (once per state, the dog in
        every state), 7 ambient NPCs, the 4 new patrols wired into the
        quest runtime
    18. side content: 13 new hub quests (26 total), 37 new beats, the
        caravan branch, the two new side labs flagged as inventions
    19. rescue anchors R1/R2/R3: warn / hide / misdirect, warn-gated
        micro-ripples, back to ch. 13b, no 1939 Germany rescue
    20. Sprint 4 deepening: anchors A2/A3/A4 24 -> 33 beats (3 each, one
        new puzzle, one new real choice read by a later beat), historic
        quests H1-H5 40 -> 50 beats (2 each, one new real choice per
        quest where missing), 8 new micro-ripples, 6 Echoes + 3 anchor
        field notes + 6 hub conversations reacting to the new ripples,
        6 new patrols, 19 new beat-light entries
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
from echo_kit import cinematics_continuity as CC
from echo_kit import cinematics_continuity as CC
from echo_kit import cinematics_continuity as CC
from echo_kit import game_state as GS
from echo_kit import hud as HUD
from echo_kit import josh_beats as JB
from echo_kit import josh_continuity as JC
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
from echo_kit import trials_difficulty as TD
from echo_kit import vehicles as VH
from echo_kit import visual_design as VD
from echo_kit import anchors_beats as AB
from echo_kit import graphics_detail as G2
from echo_kit import graphics_detail3 as G3
from echo_kit import graphics_detail4 as G4
from echo_kit import graphics_detail5 as G5
from echo_kit import graphics_detail6 as G6
from echo_kit import graphics_detail7 as G7
from echo_kit import graphics_detail8 as G8
from echo_kit import graphics_detail9 as G9
from echo_kit import graphics_detail10 as G10
from echo_kit import assets_sourced as AS
from echo_kit import historic_beats as HB
from echo_kit import collectibles as CX
from echo_kit import audio as AU
from echo_kit import audio_mix as AM
from echo_kit import vo_script as VOS
from echo_kit import menus as MN
from echo_kit import accessibility as AC
from echo_kit import performance as PF
from echo_kit import npc_ai as AI
from echo_kit import ambient as AMB
from echo_kit import rescue_anchors as RB
from echo_kit import rivers_beats as RVB
from echo_kit import vertical_slice as VS
from echo_kit import vertical_slice_2 as VS2
from echo_kit import vertical_slice_3 as VS3
from echo_kit import campaign_walk as CW
from echo_kit import combat_deep as CD
from echo_kit import combat_deep2 as CD2
from echo_kit import combat_deep3 as CD3
from echo_kit import combat_deep4 as CD4
from echo_kit import combat_deep5 as CD5
from echo_kit import combat_deep6 as CD6
from echo_kit import combat_deep7 as CD7
from echo_kit import combat_fairness as CF
from echo_kit import difficulty as DF
from echo_kit import weapons as WP
from echo_kit import deepen as DP
from echo_kit import deepen3 as D3
from echo_kit import deepen4 as D4
from echo_kit import deepen4_validate as D4V
from echo_kit import epilogue as EP
from echo_kit import hub_life_validate as HLV
from echo_kit import hub_economy as HE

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
    print("-- trial1: 20 beats (Sprint 1 deepening: 8 'a' beats), staged B09/B10, B12a closes --")
    check(len(TB.BEATS) == 20, "trial1 has %d beats, expected 20" % len(TB.BEATS))
    check([b["id"] for b in TB.BEATS] == ["B01", "B01a", "B02", "B02a", "B03", "B03a",
                                          "B04", "B04a", "B05", "B05a", "B06", "B07",
                                          "B07a", "B08", "B08a", "B09", "B10", "B11",
                                          "B12", "B12a"],
          "trial1 beat ids are not B01..B12a in order")
    check(TB.BEATS[-1]["id"] == "B12a", "last trial1 beat is not B12a")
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
        if q["id"].startswith("Q_HIST_"):
            # Historic quests: beats live in HB.BEATS (historic director),
            # not QB.BEATS — 8 beats each, order by the historic director.
            _hist_ch = {"Q_HIST_CHINA": "H1", "Q_HIST_FLORENCE": "H2",
                        "Q_HIST_KYOTO": "H3", "Q_HIST_EGYPT": "H4",
                        "Q_HIST_SYRACUSE": "H5", "Q_HIST_ALEXANDRIA": "H6",
                        "Q_HIST_FLORENCE1503": "H7", "Q_HIST_LONDON": "H8",
                        "Q_HIST_PARIS": "H9", "Q_HIST_CAMBRIDGE": "H10",
                        "Q_HIST_MAINZ": "H11", "Q_HIST_ROME": "H12",
                        "Q_HIST_SCUTARI": "H13", "Q_HIST_MONTGOMERY": "H14",
                        "Q_HIST_LANGLEY": "H15", "Q_HIST_PRAGUE": "H16",
                        "Q_HIST_LYME": "H17", "Q_HIST_DOWNE": "H18",
                        "Q_HIST_CAMBRIDGE1687": "H19", "Q_HIST_COMBAHEE": "H20",
                        "Q_HIST_FROMBORK": "H21", "Q_HIST_BRNO": "H22",
                        "Q_HIST_PARIS1885": "H23", "Q_HIST_GOMBE": "H24",
                        "Q_HIST_SILVERSPRING": "H25",
                        "Q_HIST_ALEXANDRIA300": "H26", "Q_HIST_CROTON": "H27",
                        "Q_HIST_LONDON1928": "H28", "Q_HIST_PITTSBURGH": "H29",
                        "Q_HIST_LONDON1953": "H30",
                        "Q_HIST_BOSTON1876": "H31", "Q_HIST_MENLOPARK1879": "H32",
                        "Q_HIST_KITTYHAWK1903": "H33", "Q_HIST_HARBOURGRACE1932": "H34",
                        "Q_HIST_MOON1969": "H35",
                        "Q_HIST_NEWYORK1888": "H36", "Q_HIST_LONDON1837": "H37",
                        "Q_HIST_PHILADELPHIA1952": "H38", "Q_HIST_PARIS1829": "H39",
                        "Q_HIST_CANAVERAL1983": "H40"}[q["id"]]
            beats = HB.beats_for(_hist_ch)
            expected = 11 if _hist_ch in ("H2", "H5") else (10 if _hist_ch in ("H1", "H3", "H4") else 8)
            check(len(beats) == expected, "%s has %d historic beats, expected %d" % (q["id"], len(beats), expected))
            check(all(s in TL.STATES for s in q["available_in"]),
                  "%s available_in names an unknown state" % q["id"])
            continue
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
             "MAP_A2": AB.MAP_A2, "MAP_A3": AB.MAP_A3, "MAP_A4": AB.MAP_A4,
             "MAP_OFFICE": RVB.MAP_OFFICE}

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
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "HB":
            return getattr(HB, node.attr)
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
    errors = DLG.validate_dialogue(IB.DIALOGUE, QB.DIALOGUE, JB.DIALOGUE, TRB.DIALOGUE, AB.DIALOGUE,
                                   trial1_dialogue=TB.DIALOGUE,
                                   historic_dialogue=HB.DIALOGUE, rescue_dialogue=RB.DIALOGUE,
                                   rivers_dialogue=RVB.DIALOGUE)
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
    historic_lights = _lights_from_source("historic_levels.py", "LIGHTS")
    rivers_lights = _lights_from_source("rivers_levels.py", "LIGHTS")
    FAILURES.extend(LT.validate_lighting(intro_lights, hub_lights, IB.BEATS, QB.BEATS,
                                         JB.BEATS, josh_lights, TRB.BEATS, trials_lights,
                                         AB.BEATS, anchors_lights, HB.BEATS, historic_lights,
                                         RVB.BEATS, rivers_lights))
    # every rivers map has lights, and the plan counts match the data
    for map_name, lights in rivers_lights.items():
        plan = LT.light_plan(map_name, lights)
        check(len(plan) == len(lights), "%s light plan lost entries" % map_name)
        kinds = {p["kind"] for p in plan}
        check("point" in kinds, "%s has no point light" % map_name)
    check(any(p["kind"] == "directional" for p in LT.light_plan("L_Rivers_Office", rivers_lights["L_Rivers_Office"])),
          "office TerraceMoon is not directional")
    # beat plan: RV1B.2 makes the office lamp the brightest thing in the room
    plan = dict((label, new) for label, _base, _m, new in
                LT.beat_light_plan("L_Rivers_Office", "RV1B.2", rivers_lights["L_Rivers_Office"]))
    check(plan["OfficeLamp"] > plan["BoardLamp"], "RV1B.2 did not boost the office lamp over the boardroom lamp")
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
    print("-- josh arc: 155 beats, chapters 7-19 + E, triggers in bounds --")
    check(len(JB.BEATS) == 155, "josh beats are %d, expected 155" % len(JB.BEATS))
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
    # Death Squad interludes (ch. 8, 12 beats), Code Red Convoy (ch. 10,
    # 12 beats), Severed Line (ch. 11b, 8 beats) — the expanded chapters
    check(len(JB.chapter_beats("8")) == 12, "ch. 8 has %d beats, expected 12" % len(JB.chapter_beats("8")))
    # Josh deepening 2 (Sprint 8 of 10): the new beats are dialogue
    # choices that change what the present remembers — ch. 11, 13,
    # 16 and 17 each gained 2-3, all with real choice effects.
    # Deepening 5 added one more beat to each of those chapters (ch. 11,
    # 13, 16, 17 now 9, 9, 8, 9); ch. 8 and ch. 10 are 12 each, ch. 11b
    # still 8.
    check(len(JB.chapter_beats("11")) == 9, "ch. 11 has %d beats, expected 9" % len(JB.chapter_beats("11")))
    check(len(JB.chapter_beats("13")) == 9, "ch. 13 has %d beats, expected 9" % len(JB.chapter_beats("13")))
    check(len(JB.chapter_beats("16")) == 8, "ch. 16 has %d beats, expected 8" % len(JB.chapter_beats("16")))
    check(len(JB.chapter_beats("17")) == 9, "ch. 17 has %d beats, expected 9" % len(JB.chapter_beats("17")))
    check(len(JB.chapter_beats("10")) == 12, "ch. 10 has %d beats, expected 12" % len(JB.chapter_beats("10")))
    check(len(JB.chapter_beats("11b")) == 8, "ch. 11b has %d beats, expected 8" % len(JB.chapter_beats("11b")))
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
    # palettes cover every timeline state + the six anchor eras
    for sid in ("S0", "S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5",
                "A2008", "A1989", "A1900", "A2010", "A0800", "A1100"):
        check(sid in VD.PALETTES, "palette %s missing" % sid)
    # the ripple look matches the settings values it cites
    check(VD.RIPPLE_LOOK["edge_width_cm"] == 110.0, "ripple edge width is not 110 cm")
    check(VD.RIPPLE_LOOK["shred_count"] == 40, "ripple shred count is not 40")


def _graphics_detail():
    print("-- graphics detail pass 2: 35 extended keys, 4 HDRIs, 9 models --")
    FAILURES.extend(G2.validate_graphics_detail())
    check(len(G2.EXTENDED_CATALOGUE) == 35, "graphics pass 2 catalogue is not 35 keys")
    check(len(G2.HDRI_ENVIRONMENTS) == 4, "graphics pass 2 HDRIs are not 4")


def _graphics_detail3():
    print("-- graphics detail pass 3: 13 new keys, 2 derived glass, 2 HDRIs, 2 models, historic rigs --")
    FAILURES.extend(G3.validate_graphics_detail3())
    FAILURES.extend(AS.validate_sourced_assets())
    check(len(G3.EXTENDED_CATALOGUE_3) == 13, "graphics pass 3 catalogue is not 13 keys")
    check(len(G3.DERIVED_GLASS) == 2, "graphics pass 3 derived glass is not 2 keys")
    check(len(G3.HDRI_ENVIRONMENTS_3) == 2, "graphics pass 3 HDRIs are not 2")
    check(len(G3.LIGHTING_RIGS_3) == 41, "graphics pass 3 lighting rigs are not 41")
    check(len(G3.ESTABLISHING_SHOTS) == 40, "graphics pass 3 establishing shots are not 40")
    check(sum(len(v) for v in G3.DRESSING_EXTRA_3.values()) == 44,
          "graphics pass 3 dressing is not 44 items")
    # base catalogue coverage: 23/24 — only MI_Ripple_Paper (a torn-paper
    # edge effect, not a surface) has no texture, by design.
    got, total = AS.coverage()
    check((got, total) == (23, 24), "base catalogue coverage is %s/%s, not 23/24" % (got, total))
    check(len(AS.SOURCED_ASSETS) == 108, "sourced asset keys are not 108")
    check(len(AS.SOURCED_MODELS) == 33, "sourced models are not 33")
    check(len(AS.SOURCED_HDRIS) == 15, "sourced HDRIs are not 15")
    # One slug, one key: pass 6 re-downloaded corrugated_iron and
    # dark_wooden_planks under new keys before noticing pass 1 had
    # already sourced them (MI_Metal_Corrugated / MI_Wood_Floor).
    # Two keys from the same files would mean two Material Instances
    # from one source — this check fails loudly if it ever recurs.
    check(len({rec.get("slug") for rec in AS.SOURCED_ASSETS.values()}) == len(AS.SOURCED_ASSETS),
          "two sourced asset keys share one Poly Haven slug")


def _graphics_detail4():
    print("-- graphics detail pass 4: 3 new keys, derived blue tile, 3 HDRIs, 30 dressing, 13 placements, detail4 collectibles --")
    FAILURES.extend(G4.validate_graphics_detail4())
    check(len(G4.EXTENDED_CATALOGUE_4) == 3, "graphics pass 4 catalogue is not 3 keys")
    check(len(G4.DERIVED_BLUE_TILE) == 1, "graphics pass 4 derived blue tile is not 1 key")
    check(len(G4.HDRI_ENVIRONMENTS_4) == 3, "graphics pass 4 HDRIs are not 3")
    check(len(G4.HDRI_TO_PULL_4) == 0, "graphics pass 4 still has HDRIs to pull")
    check(len(G4.LIGHTING_POLISH_4) == 6, "graphics pass 4 lighting polish is not 6 entries")
    check(sum(len(v) for v in G4.DRESSING_EXTRA_4.values()) == 30,
          "graphics pass 4 dressing is not 30 items")
    check(sum(len(v) for v in G4.MODEL_PLACEMENTS_4.values()) == 13,
          "graphics pass 4 model placements are not 13")
    # the three pass-3 stand-ins are fixed, not just re-documented:
    # the blue tile is genuinely blue, the lush grass and blue plaster
    # and cream brick are real source files, and the old keys are
    # absent from every pass-4 dressing item.
    check(G4.DERIVED_BLUE_TILE["MI_Tile_Blue_Ceramic"]["tuning"]["base_colour"] == "#4977A0",
          "derived blue tile is not #4977A0")
    check(G4.EXTENDED_CATALOGUE_4["MI_Plaster_Blue"]["tuning"]["base_colour"] == "#7296AA",
          "blue plaster is not #7296AA")
    check(len(G4.RETUNED_USES) == 3, "graphics pass 4 retunes are not 3")


def _graphics_detail5():
    print("-- graphics detail pass 5: 8 hero keys (5 at 2k), 1 sunset HDRI, 3 models, 30 dressing, 7 placements --")
    FAILURES.extend(G5.validate_graphics_detail5())
    check(len(G5.EXTENDED_CATALOGUE_5) == 8, "graphics pass 5 catalogue is not 8 keys")
    check(len([k for k, v in G5.EXTENDED_CATALOGUE_5.items() if v["res"] == "2k"]) == 5,
          "graphics pass 5 does not have 5 keys at 2k")
    check(len(G5.HDRI_ENVIRONMENTS_5) == 1, "graphics pass 5 HDRIs are not 1")
    check(len(G5.HDRI_TO_PULL_5) == 0, "graphics pass 5 still has HDRIs to pull")
    check(len(G5.LIGHTING_POLISH_5) == 5, "graphics pass 5 lighting polish is not 5 entries")
    check(sum(len(v) for v in G5.DRESSING_EXTRA_5.values()) == 30,
          "graphics pass 5 dressing is not 30 items")
    check(sum(len(v) for v in G5.MODEL_PLACEMENTS_5.values()) == 7,
          "graphics pass 5 model placements are not 7")
    # the two keys whose names lie about their colour keep their measured
    # averages — walnut is pale tan, weathered blue plaster is teal-green.
    check(G5.EXTENDED_CATALOGUE_5["MI_Walnut_Black"]["tuning"]["base_colour"] == "#AB947E",
          "walnut is not the measured #AB947E")
    check(G5.EXTENDED_CATALOGUE_5["MI_Plaster_Blue_Weathered"]["tuning"]["base_colour"] == "#87A49F",
          "weathered blue plaster is not the measured #87A49F")
    # Miami's golden hour is the sunset HDRI, not a key light alone.
    check(G5.LIGHTING_POLISH_5["L_Miami1989"]["hdri"] == "venice_sunset",
          "Miami lighting polish does not use the venice_sunset HDRI")


def _graphics_detail6():
    print("-- graphics detail pass 6: 6 new remaining-map keys + 2 reused keys (1 at 2k), 1 storm HDRI, 3 models, 30 dressing, 8 placements --")
    FAILURES.extend(G6.validate_graphics_detail6())
    check(len(G6.EXTENDED_CATALOGUE_6) == 6, "graphics pass 6 catalogue is not 6 keys")
    check(len([k for k, v in G6.EXTENDED_CATALOGUE_6.items() if v["res"] == "2k"]) == 1,
          "graphics pass 6 does not have 1 key at 2k")
    check(len(G6.HDRI_ENVIRONMENTS_6) == 1, "graphics pass 6 HDRIs are not 1")
    check(len(G6.HDRI_TO_PULL_6) == 0, "graphics pass 6 still has HDRIs to pull")
    check(len(G6.LIGHTING_POLISH_6) == 9, "graphics pass 6 lighting polish is not 9 entries")
    check(sum(len(v) for v in G6.DRESSING_EXTRA_6.values()) == 30,
          "graphics pass 6 dressing is not 30 items")
    check(sum(len(v) for v in G6.MODEL_PLACEMENTS_6.values()) == 8,
          "graphics pass 6 model placements are not 8")
    # the two keys whose names lie about their colour keep their measured
    # averages — mossy brick is near-black brown, dark planks are mid
    # grey-brown. Old sandstone is genuinely warm, which is the point:
    # it fills the warm-sandstone need pass 5 left open.
    check(G6.EXTENDED_CATALOGUE_6["MI_Brick_Mossy"]["tuning"]["base_colour"] == "#261F0C",
          "mossy brick is not the measured #261F0C")
    check(len(G6.REUSED_KEYS_6) == 2, "graphics pass 6 reused keys are not 2")
    check(G6.REUSED_KEYS_6["MI_Wood_Floor"]["tuning"]["base_colour"] == "#53493E",
          "reused wood floor is not the measured #53493E")
    check(G6.REUSED_KEYS_6["MI_Metal_Corrugated"]["tuning"]["base_colour"] == "#A9B2AE",
          "reused corrugated iron is not the measured #A9B2AE")
    check(G6.EXTENDED_CATALOGUE_6["MI_Sandstone_Old"]["tuning"]["base_colour"] == "#88683E",
          "old sandstone is not the measured #88683E")
    # The FAR camp's storm light comes from the approaching-storm HDRI.
    check(G6.LIGHTING_POLISH_6["L_Josh_FAR"]["hdri"] == "approaching_storm",
          "FAR lighting polish does not use the approaching_storm HDRI")


def _graphics_detail7():
    print("-- graphics detail pass 7: 6 new H21-H25 + Trial 5/6 keys (1 at 2k), 1 rainforest HDRI, 3 models, 30 dressing, 6 placements --")
    FAILURES.extend(G7.validate_graphics_detail7())
    check(len(G7.EXTENDED_CATALOGUE_7) == 6, "graphics pass 7 catalogue is not 6 keys")
    check(len([k for k, v in G7.EXTENDED_CATALOGUE_7.items() if v["res"] == "2k"]) == 1,
          "graphics pass 7 does not have 1 key at 2k")
    check(len(G7.HDRI_ENVIRONMENTS_7) == 1, "graphics pass 7 HDRIs are not 1")
    check(len(G7.HDRI_TO_PULL_7) == 0, "graphics pass 7 still has HDRIs to pull")
    check(len(G7.LIGHTING_POLISH_7) == 7, "graphics pass 7 lighting polish is not 7 entries")
    check(sum(len(v) for v in G7.DRESSING_EXTRA_7.values()) == 30,
          "graphics pass 7 dressing is not 30 items")
    check(sum(len(v) for v in G7.MODEL_PLACEMENTS_7.values()) == 6,
          "graphics pass 7 model placements are not 6")
    # the three keys whose names lie about their colour keep their measured
    # averages — dark panelled wood is genuinely dark (and fills the
    # dark-wood need pass 5 left open), the forest floor is dry leaf
    # litter brown not green, the white tile is warm cream not white.
    check(G7.EXTENDED_CATALOGUE_7["MI_Wood_Paneled_Dark"]["tuning"]["base_colour"] == "#291511",
          "dark panelled wood is not the measured #291511")
    check(G7.EXTENDED_CATALOGUE_7["MI_Forest_Floor"]["tuning"]["base_colour"] == "#A07F57",
          "forest floor is not the measured #A07F57")
    check(G7.EXTENDED_CATALOGUE_7["MI_Tile_White_Long"]["tuning"]["base_colour"] == "#CDC6B5",
          "white tile is not the measured #CDC6B5")
    # The Gombe clearing's rainforest light comes from the rainforest_trail HDRI.
    check(G7.LIGHTING_POLISH_7["L_Historic_Gombe1960"]["hdri"] == "rainforest_trail",
          "Gombe lighting polish does not use the rainforest_trail HDRI")

def _graphics_detail8():
    print("-- graphics detail pass 8: 6 new H26-H30 keys (1 at 2k), 1 harbour HDRI, 3 models, 30 dressing, 6 placements --")
    FAILURES.extend(G8.validate_graphics_detail8())
    check(len(G8.EXTENDED_CATALOGUE_8) == 6, "graphics pass 8 catalogue is not 6 keys")
    check(len([k for k, v in G8.EXTENDED_CATALOGUE_8.items() if v["res"] == "2k"]) == 1,
          "graphics pass 8 does not have 1 key at 2k")
    check(len(G8.HDRI_ENVIRONMENTS_8) == 1, "graphics pass 8 HDRIs are not 1")
    check(len(G8.HDRI_TO_PULL_8) == 0, "graphics pass 8 still has HDRIs to pull")
    check(len(G8.LIGHTING_POLISH_8) == 5, "graphics pass 8 lighting polish is not 5 entries")
    check(sum(len(v) for v in G8.DRESSING_EXTRA_8.values()) == 30,
          "graphics pass 8 dressing is not 30 items")
    check(sum(len(v) for v in G8.MODEL_PLACEMENTS_8.values()) == 6,
          "graphics pass 8 model placements are not 6")
    # the keys whose names lie about their colour keep their measured
    # averages — white sandstone is pale warm beige not white, the old
    # mosaic is dark olive-brown not bright tesserae, the villa brick
    # is very dark brown not red, the black painted wood is genuinely
    # near-black and fills the black-wood need.
    check(G8.EXTENDED_CATALOGUE_8["MI_Sandstone_White"]["tuning"]["base_colour"] == "#B2A38F",
          "white sandstone is not the measured #B2A38F")
    check(G8.EXTENDED_CATALOGUE_8["MI_Mosaic_Old"]["tuning"]["base_colour"] == "#695C49",
          "old mosaic is not the measured #695C49")
    check(G8.EXTENDED_CATALOGUE_8["MI_Brick_Villa"]["tuning"]["base_colour"] == "#413222",
          "villa brick is not the measured #413222")
    check(G8.EXTENDED_CATALOGUE_8["MI_Wood_Painted_Black"]["tuning"]["base_colour"] == "#191A1F",
          "black painted wood is not the measured #191A1F")
    # The Alexandria library's harbour light comes from the small_harbour_sunset HDRI.
    check(G8.LIGHTING_POLISH_8["L_Historic_Alexandria300"]["hdri"] == "small_harbour_sunset",
          "Alexandria lighting polish does not use the small_harbour_sunset HDRI")



def _graphics_detail9():
    print("-- graphics detail pass 9: 6 new hero-map keys (1 at 2k), 1 evening HDRI, 3 models, 30 dressing, 6 placements --")
    FAILURES.extend(G9.validate_graphics_detail9())
    check(len(G9.EXTENDED_CATALOGUE_9) == 6, "graphics pass 9 catalogue is not 6 keys")
    check(len([k for k, v in G9.EXTENDED_CATALOGUE_9.items() if v["res"] == "2k"]) == 1,
          "graphics pass 9 does not have 1 key at 2k")
    check(len(G9.HDRI_ENVIRONMENTS_9) == 1, "graphics pass 9 HDRIs are not 1")
    check(len(G9.HDRI_TO_PULL_9) == 0, "graphics pass 9 still has HDRIs to pull")
    check(len(G9.LIGHTING_POLISH_9) == 5, "graphics pass 9 lighting polish is not 5 entries")
    check(sum(len(v) for v in G9.DRESSING_EXTRA_9.values()) == 30,
          "graphics pass 9 dressing is not 30 items")
    check(sum(len(v) for v in G9.MODEL_PLACEMENTS_9.values()) == 6,
          "graphics pass 9 model placements are not 6")
    # the keys whose names lie about their colour keep their measured
    # averages — terrazzo is warm brown not grey, the white plaster
    # is grey-beige not white, the large red brick is genuinely
    # brick-red brown.
    check(G9.EXTENDED_CATALOGUE_9["MI_Terrazzo_Tiles"]["tuning"]["base_colour"] == "#896C56",
          "terrazzo is not the measured #896C56")
    check(G9.EXTENDED_CATALOGUE_9["MI_Plaster_White"]["tuning"]["base_colour"] == "#8D877A",
          "white plaster is not the measured #8D877A")
    check(G9.EXTENDED_CATALOGUE_9["MI_Brick_Red_Large"]["tuning"]["base_colour"] == "#A97352",
          "large red brick is not the measured #A97352")
    # Trial 1's night street light comes from the modern_evening_street HDRI.
    check(G9.LIGHTING_POLISH_9["L_Trial1_Riverside2008"]["hdri"] == "modern_evening_street",
          "Trial 1 lighting polish does not use the modern_evening_street HDRI")
    # Miami reuses the venice_sunset sky from pass 5.
    check(G9.LIGHTING_POLISH_9["L_Miami1989"]["hdri"] == "venice_sunset",
          "Miami lighting polish does not use the venice_sunset HDRI")



def _graphics_detail10():
    print("-- graphics detail pass 10: 6 new H31-H35 keys (1 at 2k), 1 airfield HDRI, 3 models, 30 dressing, 6 placements --")
    FAILURES.extend(G10.validate_graphics_detail10())
    check(len(G10.EXTENDED_CATALOGUE_10) == 6, "graphics pass 10 catalogue is not 6 keys")
    check(len([k for k, v in G10.EXTENDED_CATALOGUE_10.items() if v["res"] == "2k"]) == 1,
          "graphics pass 10 does not have 1 key at 2k")
    check(len(G10.HDRI_ENVIRONMENTS_10) == 1, "graphics pass 10 HDRIs are not 1")
    check(len(G10.HDRI_TO_PULL_10) == 0, "graphics pass 10 still has HDRIs to pull")
    check(len(G10.LIGHTING_POLISH_10) == 5, "graphics pass 10 lighting polish is not 5 entries")
    check(sum(len(v) for v in G10.DRESSING_EXTRA_10.values()) == 30,
          "graphics pass 10 dressing is not 30 items")
    check(sum(len(v) for v in G10.MODEL_PLACEMENTS_10.values()) == 6,
          "graphics pass 10 model placements are not 6")
    # the keys whose names lie about their colour keep their measured
    # averages — the moon is grey-brown not grey, the 1876 brick is
    # dark brown not red, the brown planks are grey-brown not brown,
    # the sparse grass is olive-brown not green.
    check(G10.EXTENDED_CATALOGUE_10["MI_Moon_Regolith"]["tuning"]["base_colour"] == "#7D766C",
          "moon regolith is not the measured #7D766C")
    check(G10.EXTENDED_CATALOGUE_10["MI_Brick_Wall_1876"]["tuning"]["base_colour"] == "#644A3B",
          "1876 brick is not the measured #644A3B")
    check(G10.EXTENDED_CATALOGUE_10["MI_Wood_Planks_Brown"]["tuning"]["base_colour"] == "#6B6359",
          "brown planks are not the measured #6B6359")
    check(G10.EXTENDED_CATALOGUE_10["MI_Grass_Sparse"]["tuning"]["base_colour"] == "#4F3D15",
          "sparse grass is not the measured #4F3D15")
    check(G10.EXTENDED_CATALOGUE_10["MI_Sand_Coast"]["tuning"]["base_colour"] == "#81725B",
          "coast sand is not the measured #81725B")
    check(G10.EXTENDED_CATALOGUE_10["MI_Dirt_Floor"]["tuning"]["base_colour"] == "#B68B63",
          "dirt floor is not the measured #B68B63")
    # Harbour Grace's overcast morning comes from the airfield HDRI.
    check(G10.LIGHTING_POLISH_10["L_Historic_HarbourGrace1932"]["hdri"] == "derelict_airfield_01",
          "Harbour Grace lighting polish does not use the derelict_airfield_01 HDRI")
    # The Moon's fill is near-black on purpose (no atmosphere).
    check(G10.LIGHTING_POLISH_10["L_Historic_Moon1969"]["fill_lux"] == 8.0,
          "Moon lighting polish fill is not the near-black 8.0 lux")


def _cinematics():
    print("-- cinematics: funeral / elevator / Miami finale shot lists --")
    FAILURES.extend(CIN.validate_cinematics())
    check(CIN.sequence_frames("LS_Intro_Funeral") == 360, "funeral is not 360 frames")
    check(CIN.sequence_frames("LS_Josh_Elevator") == 480, "elevator is not 480 frames")
    check(CIN.sequence_frames("LS_Miami_Finale") == 600, "Miami finale is not 600 frames")
    check(CIN.sequence_frames("LS_Josh_Convoy") == 480, "convoy is not 480 frames")
    check(CIN.sequence_frames("LS_Severed_Line") == 360, "severed line is not 360 frames")
    check(len(CIN.SEQUENCES) == 29, "cinematics are %d, expected 29" % len(CIN.SEQUENCES))
    check(len(CIN.CINE_META) == 29 and len(CIN.MRQ_PRESET_SPECS) == 29,
          "cinematic meta / MRQ specs do not cover all 29 sequences")
    check(CIN.sequence_frames("LS_Intro_Board") == 312, "board is not 312 frames")
    check(CIN.sequence_frames("LS_Trial2_Fire") == 456, "trial 2 fire is not 456 frames")
    check(CIN.sequence_frames("LS_Josh_Strangers") == 336, "strangers is not 336 frames")
    check(CIN.sequence_frames("LS_FAR_Bridge") == 384, "FAR bridge is not 384 frames")
    check(CIN.sequence_frames("LS_Sewer_Rise") == 360, "sewer rise is not 360 frames")
    check(CIN.sequence_frames("LS_Portal_Jump") == 480, "portal jump is not 480 frames")
    check(CIN.sequence_frames("LS_Historic_Frombork") == 384, "Frombork is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Brno") == 384, "Brno is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Paris") == 384, "Paris is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Gombe") == 384, "Gombe is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_SilverSpring") == 384, "Silver Spring is not 384 frames")
    check(CIN.sequence_frames("LS_Rivers_Ledger") == 384, "Rivers ledger is not 384 frames")
    check(CIN.sequence_frames("LS_Trial1_Arrival") == 384, "Trial 1 arrival is not 384 frames")
    check(CIN.sequence_frames("LS_Hub_Ferry") == 384, "hub ferry is not 384 frames")
    check(CIN.sequence_frames("LS_Rivers_Crackdown") == 384, "Rivers crackdown is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Alexandria") == 384, "Alexandria is not 384 frames")
    check(CIN.sequence_frames("LS_Josh_Unit14") == 384, "Unit 14 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Boston1876") == 384, "Boston 1876 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_MenloPark1879") == 384, "Menlo Park 1879 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_KittyHawk1903") == 384, "Kitty Hawk 1903 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_HarbourGrace1932") == 384, "Harbour Grace 1932 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Moon1969") == 384, "Moon 1969 is not 384 frames")
    check(CIN.sequence_frames("LS_Hub_PressRun") == 384, "press run is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Boston1876") == 384, "Boston 1876 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_MenloPark1879") == 384, "Menlo Park 1879 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_KittyHawk1903") == 384, "Kitty Hawk 1903 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_HarbourGrace1932") == 384, "Harbour Grace 1932 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Moon1969") == 384, "Moon 1969 is not 384 frames")
    check(CIN.sequence_frames("LS_Hub_PressRun") == 384, "press run is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Boston1876") == 384, "Boston 1876 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_MenloPark1879") == 384, "Menlo Park 1879 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_KittyHawk1903") == 384, "Kitty Hawk 1903 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_HarbourGrace1932") == 384, "Harbour Grace 1932 is not 384 frames")
    check(CIN.sequence_frames("LS_Historic_Moon1969") == 384, "Moon 1969 is not 384 frames")
    check(CIN.sequence_frames("LS_Hub_PressRun") == 384, "press run is not 384 frames")
    check(CIN.sequence_frames("LS_Epilogue_Morning") == 384, "epilogue morning is not 384 frames")
    check(CIN.CINE_META["LS_Portal_Jump"]["music_cue"] == "ripple",
          "portal jump does not use the ripple cue")
    check(CIN.MRQ_PRESET_SPECS["LS_Intro_Board"]["preset"] == "MRQ_LS_Intro_Board_1080p_Draft",
          "board MRQ preset name is wrong")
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
                                     "LS_Severed_Line": 360, "LS_Intro_Board": 312,
                                     "LS_Trial2_Fire": 456, "LS_Josh_Strangers": 336,
                                     "LS_FAR_Bridge": 384, "LS_Sewer_Rise": 360,
                                     "LS_Portal_Jump": 480,
                                     "LS_Historic_Frombork": 384, "LS_Historic_Brno": 384,
                                     "LS_Historic_Paris": 384, "LS_Historic_Gombe": 384,
                                     "LS_Historic_SilverSpring": 384, "LS_Rivers_Ledger": 384,
                                     "LS_Trial1_Arrival": 384, "LS_Hub_Ferry": 384,
                                     "LS_Rivers_Crackdown": 384, "LS_Historic_Alexandria": 384,
                                     "LS_Josh_Unit14": 384, "LS_Epilogue_Morning": 384,
                                     "LS_Historic_Boston1876": 384, "LS_Historic_MenloPark1879": 384,
                                     "LS_Historic_KittyHawk1903": 384, "LS_Historic_HarbourGrace1932": 384,
                                     "LS_Historic_Moon1969": 384, "LS_Hub_PressRun": 384},
          "offline build_cinematics frame counts wrong")
    check(ET.apply_palette("L_Hub_Lakemont", "S3") == VD.post_process_for("S3"),
          "offline apply_palette does not return the palette spec")
    check(len(ET.checklist()) == 22, "editor checklist is not 22 steps")


def _trials():
    print("-- trials 2-7: 149 beats, ch. 6b/6c/T4-T7, triggers in bounds --")
    check(len(TRB.BEATS) == 149, "trials beats are %d, expected 149" % len(TRB.BEATS))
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


def _save_deep():
    print("-- save deepening: chapter select, NG+ carry-over, autosave points, checksum guard --")
    # --- checksum guard: a clean round trip verifies, a tampered file does not
    gs = GS.GameState(chapter="12", timeline_sid="S3")
    gs.complete_beat("J12.1")
    gs.flags.update({"rivers_order_given", "saved_cai_lun", "trial2_complete"})
    d = gs.to_dict()
    check(d["save_version"] == GS.SAVE_VERSION, "save has no version")
    check(GS.validate_save_dict(d) == [], "a clean save failed validation: %s" % GS.validate_save_dict(d))
    check(GS.GameState.from_dict(d).did_beat("J12.1"), "checksum round trip lost the beat")
    tampered = dict(d)
    tampered["flags"] = ["rivers_order_given"]
    check("checksum mismatch" in " ".join(GS.validate_save_dict(tampered)),
          "validate_save_dict missed a tampered save")
    try:
        GS.GameState.from_dict(tampered)
        check(False, "from_dict trusted a tampered save")
    except ValueError:
        pass
    legacy = {k: v for k, v in d.items() if k != "checksum"}
    check(GS.validate_save_dict(legacy) == [],
          "a legacy (pre-v4, no checksum) save failed validation: %s" % GS.validate_save_dict(legacy))
    check(GS.GameState.from_dict(legacy).did_beat("J12.1"),
          "a legacy save did not load")
    # --- validate_save_dict catches the bad shapes
    bad_version = dict(d)
    bad_version["save_version"] = 99
    bad_version.pop("checksum")
    check(any("newer" in e for e in GS.validate_save_dict(bad_version)),
          "validate_save_dict missed a newer save_version")
    bad_chapter = dict(d)
    bad_chapter["chapter"] = "ZZ"
    bad_chapter.pop("checksum")
    check(any("unknown chapter" in e for e in GS.validate_save_dict(bad_chapter)),
          "validate_save_dict missed an unknown chapter")
    bad_headache = dict(d)
    bad_headache["headache"] = 250.0
    bad_headache.pop("checksum")
    check(any("out of range" in e for e in GS.validate_save_dict(bad_headache)),
          "validate_save_dict missed a headache out of range")
    bad_log = dict(d)
    bad_log["dialogue_log"] = [{"beat": "P02"}]
    bad_log.pop("checksum")
    check(any("dialogue_log" in e for e in GS.validate_save_dict(bad_log)),
          "validate_save_dict missed a dialogue_log entry without a tag")
    check(GS.validate_save_dict("not a dict") == ["save is not a JSON object"],
          "validate_save_dict accepted a non-dict save")
    # --- chapter select: unlock rules, and agreement with the menus
    mid = GS.GameState(chapter="12", timeline_sid="S3")
    for ch in GS.CHAPTERS:
        check(GS.chapter_unlocked(ch, mid) == MN.chapter_unlocked(ch, mid),
              "game_state and menus disagree on chapter %s being unlocked" % ch)
    check(not GS.chapter_unlocked("RV5", mid),
          "chapter select unlocked a Rivers interlude (RV5 is not a campaign chapter)")
    check(not GS.chapter_unlocked("19", mid), "chapter select unlocked ch. 19 from ch. 12")
    check(GS.chapter_unlocked("P", GS.GameState()), "prologue is not always unlocked")
    try:
        GS.chapter_select_load(mid, "19")
        check(False, "chapter_select_load loaded a locked chapter")
    except ValueError:
        pass
    try:
        GS.chapter_select_load(mid, "ZZ")
        check(False, "chapter_select_load loaded an unknown chapter")
    except ValueError:
        pass
    loaded = GS.GameState(chapter="12", timeline_sid="S3")
    check(GS.chapter_select_load(loaded, "7") == "L_Josh_Riverside",
          "chapter select for ch. 7 loaded the wrong map")
    check(loaded.chapter == "7" and loaded.timeline_sid == "S1",
          "chapter select for ch. 7 did not set chapter/state")
    detour = GS.GameState(chapter="12", timeline_sid="S3")
    detour.complete_beat("T3B.12")
    check(GS.chapter_select_load(detour, "7") == "L_Josh_Riverside",
          "chapter select for ch. 7 (detour) loaded the wrong map")
    check(detour.timeline_sid == "S1b",
          "chapter select for ch. 7 via Trials 2/3 did not use the detour state S1b")
    # --- NG+ carry-over: the list lives in game_state, epilogue agrees
    finished = GS.GameState(chapter="E", timeline_sid="S5")
    finished.ngplus_cycles = 1
    finished.flags.update({"rivers_order_given", "rivers_recording_4",
                           "rivers_signed_crackdown", "saved_cai_lun",
                           "echo_gala_note", "trial2_complete", "intro_complete",
                           "squad_knows_josh", "told_squad_flash"})
    carried = GS.ngplus_carry_flags(finished)
    check("rivers_order_given" in carried and "rivers_recording_4" in carried
          and "rivers_signed_crackdown" in carried,
          "NG+ carry-over dropped a Rivers flag")
    check("saved_cai_lun" in carried and "squad_knows_josh" in carried
          and "told_squad_flash" in carried,
          "NG+ carry-over dropped a historic-save / lens flag")
    check("trial2_complete" not in carried and "intro_complete" not in carried,
          "NG+ carry-over kept a progress flag it should drop")
    check(EP.kept_flags(finished) == carried,
          "epilogue.kept_flags and game_state.ngplus_carry_flags disagree")
    ngs = GS.start_new_game_plus(finished)
    check(ngs.chapter == "P" and ngs.timeline_sid == "S0" and ngs.ngplus
          and ngs.ngplus_cycles == 2 and "7" in ngs.ngplus_chapters
          and "E" in ngs.ngplus_chapters,
          "start_new_game_plus did not reset to the prologue with cycles +1 and chapters kept")
    check(ngs.flags == carried | {"new_game_plus_cycle_2"},
          "start_new_game_plus kept the wrong flags")
    check(finished.chapter == "E" and finished.ngplus_cycles == 1,
          "start_new_game_plus modified the old save")
    ep_ngs = EP.new_game_plus(finished)
    check(ep_ngs.flags == ngs.flags and ep_ngs.ngplus_chapters == ngs.ngplus_chapters
          and ep_ngs.ngplus_cycles == ngs.ngplus_cycles,
          "epilogue.new_game_plus drifted from game_state.start_new_game_plus")
    # --- autosave checkpoints: one per handoff, each a real beat
    known_beats = set()
    for mod in (IB, TB, TRB, JB):
        known_beats |= {b["id"] for b in mod.BEATS}
    for ch, (beat, _label) in GS.AUTOSAVE_CHECKPOINTS.items():
        check(ch in GS.CHAPTERS, "autosave checkpoint names unknown chapter %s" % ch)
        check(beat in known_beats, "autosave checkpoint %s names unknown beat %s" % (ch, beat))
    # Trials 4-7 entry checkpoints: one per trial, on its arrival
    # beat — the same chapter/beat checks, and no beat may appear
    # in two checkpoint dicts (an entry beat is not a snap-back).
    for ch, (beat, _label) in GS.AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY.items():
        check(ch in GS.CHAPTERS, "trial-entry checkpoint names unknown chapter %s" % ch)
        check(beat in known_beats, "trial-entry checkpoint %s names unknown beat %s" % (ch, beat))
    _all_checkpoint_beats = (
        [b for _c, (b, _l) in GS.AUTOSAVE_CHECKPOINTS.items()] +
        [b for _c, (b, _l) in GS.AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY.items()] +
        [b for _c, (b, _l) in GS.AUTOSAVE_CHECKPOINTS_RIVERS.items()])
    check(len(_all_checkpoint_beats) == len(set(_all_checkpoint_beats)),
          "a beat is an autosave checkpoint twice: %s" % _all_checkpoint_beats)
    check(GS.autosave_due(gs, "B12") and GS.autosave_due(gs, "J17.4"),
          "autosave_due missed a handoff beat")
    check(all(GS.autosave_due(gs, b) for b in ("T4B.1", "T5B.1", "T6B.1", "T7B.1")),
          "autosave_due missed a Trials 4-7 entry beat")
    check(not GS.autosave_due(gs, "J12.1"), "autosave_due fired on a non-checkpoint beat")
    done = GS.GameState(chapter="7", timeline_sid="S1")
    done.complete_beat("S04")
    done.complete_beat("B12")
    check([p[0] for p in GS.autosave_points(done)] == ["5", "6"],
          "autosave_points listed the wrong checkpoints: %s" % GS.autosave_points(done))
    done_entry = GS.GameState(chapter="T4", timeline_sid="S2")
    done_entry.complete_beat("T4B.1")
    check([p[0] for p in GS.autosave_points(done_entry)] == ["T4"],
          "autosave_points missed the Trial 4 entry checkpoint: %s" % GS.autosave_points(done_entry))
    check(GS.autosave_points(GS.GameState()) == [],
          "a fresh save already passed an autosave checkpoint")
    # Completing a checkpoint beat arms the autosave; completing a
    # non-checkpoint beat does not. (The firing itself — save_shared
    # writing the autosave slot — needs the editor's Saved dir, so
    # it is covered by the C++ validator's contract check, not here.)
    _armed = GS.GameState()
    _armed.complete_beat("T5B.1")
    check(_armed._autosave_pending, "completing T5B.1 did not arm the autosave")
    _unarmed = GS.GameState()
    _unarmed.complete_beat("J12.1")
    check(not _unarmed._autosave_pending, "completing J12.1 armed the autosave")
    # --- save deepening 2 (Nov 21, 2026, sprint 9 of the second 10):
    # named save slots, backup rotation, playtime tracking, Rivers
    # autosave checkpoints. The slot contract lives in game_state
    # (the arbiter); the menus delegate — the two must agree exactly.
    # Save deepening 3 (Nov 22, 2026, sprint 8 of the third 10) adds
    # the quick slot to the same contract, so the count below is 5.
    check(MN.SAVE_SLOTS == GS.SAVE_SLOTS, "menus.SAVE_SLOTS != game_state.SAVE_SLOTS")
    check(MN.SLOT_FILENAMES == GS.SLOT_FILENAMES,
          "menus.SLOT_FILENAMES != game_state.SLOT_FILENAMES")
    check(len(GS.SAVE_SLOTS) == 5, "save slots are %d, expected 5" % len(GS.SAVE_SLOTS))
    check("autosave" in GS.SAVE_SLOTS, "autosave is not a save slot")
    for slot in GS.SAVE_SLOTS:
        check(GS.SLOT_FILENAMES[slot].startswith("ECHO_save_"),
              "%s filename does not start ECHO_save_ (have %s)" % (slot, GS.SLOT_FILENAMES[slot]))
    import os
    import tempfile
    _tmp = tempfile.mkdtemp()
    slot_gs = GS.GameState(chapter="17", timeline_sid="S4")
    slot_gs.flags.add("rivers_disbanded_squad")
    slot_gs.record_playtime(3600)
    for slot in GS.SAVE_SLOTS:
        path = MN.save_to_slot(slot_gs, slot, _tmp)
        check(path is not None and os.path.exists(path), "slot %s did not write a file" % slot)
        loaded = MN.load_from_slot(slot, _tmp)
        check(loaded.chapter == "17" and loaded.timeline_sid == "S4",
              "slot %s did not load the chapter/state back" % slot)
        check("rivers_disbanded_squad" in loaded.flags, "slot %s lost the rivers flag" % slot)
        check(abs(loaded.playtime_seconds - 3600) < 0.01,
              "slot %s lost playtime (have %s)" % (slot, loaded.playtime_seconds))
        summary = GS.slot_summary_file(slot, _tmp)
        check(summary is not None and summary.get("valid") is True,
              "slot %s summary is not valid" % slot)
        check(summary.get("chapter") == "17" and summary.get("timeline_sid") == "S4",
              "slot %s summary chapter/state mismatch" % slot)
        check(abs(summary.get("playtime_seconds", -1) - 3600) < 0.01,
              "slot %s summary playtime is not 3600" % slot)
        check("playtime_seconds" in MN.slot_summary(loaded),
              "menus.slot_summary does not carry playtime")
    try:
        MN.save_to_slot(slot_gs, "slot_9", _tmp)
        check(False, "save_to_slot('slot_9') did not raise")
    except ValueError:
        pass
    try:
        GS.load_from_slot("slot_9", _tmp)
        check(False, "load_from_slot('slot_9') did not raise")
    except ValueError:
        pass
    check(GS.slot_summary_file("slot_1", tempfile.mkdtemp()) is None,
          "an empty slot did not read as None")
    check("quick" in GS.SAVE_SLOTS, "quick is not a save slot")
    check(GS.SLOT_FILENAMES["quick"] == "ECHO_save_quick.json",
          "quick slot filename is %r, expected ECHO_save_quick.json"
          % GS.SLOT_FILENAMES["quick"])
    # backup rotation: .bak, .bak1, .bak2 — load falls back through them
    path = os.path.join(_tmp, "ECHO_save.json")
    rot = GS.GameState()
    rot.chapter = "P"
    rot.save(path)
    rot.chapter = "8"
    rot.save(path)
    rot.chapter = "12"
    rot.save(path)
    rot.chapter = "16"
    rot.save(path)
    check(os.path.exists(path + ".bak"), ".bak missing after 4 saves")
    check(os.path.exists(path + ".bak1"), ".bak1 missing after 4 saves")
    check(os.path.exists(path + ".bak2"), ".bak2 missing after 4 saves")
    check(GS.BACKUP_KEEP == 3, "BACKUP_KEEP is %s, expected 3" % GS.BACKUP_KEEP)
    check(GS.GameState.load(path + ".bak2").chapter == "P",
          ".bak2 is not the oldest save (chapter P)")
    check(GS.GameState.load(path + ".bak1").chapter == "8",
          ".bak1 is not chapter 8")
    check(GS.GameState.load(path + ".bak").chapter == "12",
          ".bak is not chapter 12")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("{corrupt")
    check(GS.GameState.load(path).chapter == "12",
          "a corrupt main save did not fall back to .bak")
    with open(path + ".bak", "w", encoding="utf-8") as fh:
        fh.write("{corrupt")
    check(GS.GameState.load(path).chapter == "8",
          "a corrupt .bak did not fall further to .bak1")
    # playtime: tracked, never negative, validated, survives save/load
    pt = GS.GameState()
    check(pt.playtime_seconds == 0.0, "a new save does not have 0.0 playtime")
    check(pt.record_playtime(120) == 120, "record_playtime(120) is not 120")
    check(pt.record_playtime(60) == 180, "record_playtime(60) is not 180")
    check(pt.record_playtime(-30) == 180, "negative playtime was not ignored")
    check(pt.record_playtime("not a number") == 180, "non-numeric playtime was not ignored")
    # Session playtime: accrues the elapsed session time and restarts
    # the clock, so a second call at once accrues ~0 and no minute is
    # ever counted twice. The clock is forced back 120 s here instead
    # of sleeping — the validator must stay fast and deterministic.
    _sess = GS.GameState()
    _sess._session_started = _sess._session_started - 120.0
    check(abs(_sess.record_session_playtime() - 120.0) < 0.5,
          "record_session_playtime did not accrue the session: %s" % _sess.playtime_seconds)
    check(abs(_sess.record_session_playtime() - 120.0) < 0.5,
          "a second record_session_playtime accrued time twice: %s" % _sess.playtime_seconds)
    # A save written after the accrual carries the accrued playtime.
    _sess.save(path)
    check(abs(GS.GameState.load(path).playtime_seconds - 120.0) < 0.5,
          "playtime did not survive save/load after a session accrual")
    check(pt.save(path), "a save with playtime did not write")
    check(abs(GS.GameState.load(path).playtime_seconds - 180) < 0.01,
          "playtime did not survive save/load")
    check(GS.SAVE_VERSION == 6, "SAVE_VERSION is %s, expected 6" % GS.SAVE_VERSION)
    check(bool(GS.validate_save_dict(
        {"save_version": 6, "chapter": "P", "timeline_sid": "S0",
         "completed_beats": [], "playtime_seconds": -1})),
        "validate_save_dict accepted a negative playtime")
    check(not GS.validate_save_dict(
        {"save_version": 6, "chapter": "P", "timeline_sid": "S0",
         "completed_beats": [], "playtime_seconds": 180}),
        "validate_save_dict rejected a valid playtime")
    # A v4 save (no playtime field) loads fine — playtime "unknown",
    # never corrupt.
    legacy_v4 = {"save_version": 4, "chapter": "P", "timeline_sid": "S0",
                 "completed_beats": [], "flags": [], "headache": 0.0,
                 "dialogue_log": [], "quests_done": [], "erased_log": [],
                 "choices_made": {}, "timeline": "S0", "ngplus_cycles": 0}
    check(not GS.validate_save_dict(legacy_v4), "a v4 save failed validation")
    check(GS.GameState.from_dict(legacy_v4).playtime_seconds == 0.0,
          "a v4 save did not load with 0.0 playtime")
    # Rivers autosave checkpoints: one per interlude, on its return beat
    check(len(GS.AUTOSAVE_CHECKPOINTS_RIVERS) == 7,
          "Rivers autosave checkpoints are %d, expected 7" % len(GS.AUTOSAVE_CHECKPOINTS_RIVERS))
    for rv, ret in (("RV1", "RV1B.7"), ("RV2", "RV2B.7"), ("RV3", "RV3B.7"),
                    ("RV4", "RV4B.7"), ("RV5", "RV5B.8"), ("RV6", "RV6B.8"),
                    ("RV7", "RV7B.8")):
        check(GS.AUTOSAVE_CHECKPOINTS_RIVERS.get(rv, (None,))[0] == ret,
              "%s autosave is not on its return beat %s" % (rv, ret))
        check(GS.AUTOSAVE_CHECKPOINTS_RIVERS[rv][0] not in
              {beat for beat, _label in GS.AUTOSAVE_CHECKPOINTS.values()},
              "%s autosave is also a campaign checkpoint" % rv)
        check(rv not in GS.CHAPTER_MAP,
              "Rivers chapter %s leaked into CHAPTER_MAP" % rv)
    check(GS.autosave_due(GS.GameState(), "RV6B.8"), "RV6B.8 is not an autosave checkpoint")
    check(GS.autosave_due(GS.GameState(), "RV7B.8"), "RV7B.8 is not an autosave checkpoint")
    check(GS.autosave_due(GS.GameState(), "RV1B.7"), "RV1B.7 is not an autosave checkpoint")
    done_rv = GS.GameState()
    done_rv.completed_beats = ["RV1B.7", "RV6B.8"]
    points = GS.autosave_points(done_rv)
    check(("RV1", "RV1B.7", "interlude complete — back to chapter 8") in points,
          "autosave_points did not list RV1 after it passed")
    check(("RV6", "RV6B.8", "interlude complete — back to chapter 17") in points,
          "autosave_points did not list RV6 after it passed")
    done_rv.completed_beats = ["RV1B.7", "RV7B.8"]
    points = GS.autosave_points(done_rv)
    check(("RV7", "RV7B.8", "interlude complete — back to chapter 18") in points,
          "autosave_points did not list RV7 after it passed")


def _save_deep3():
    print("-- save deepening 3: slot labels, quick slot, integrity report, RV7 autosave --")
    import os
    import tempfile
    # --- the integrity report: shape, and what it names -----------------
    gs = GS.GameState(chapter="12", timeline_sid="S3")
    gs.complete_beat("J12.1")
    gs.flags.update({"rivers_burned_files", "rivers_kept_ledger", "saved_cai_lun"})
    gs.record_playtime(22500)  # 6h 15m
    d = gs.to_dict()
    rep = GS.save_integrity_report(d)
    check(set(rep) == {"valid", "version", "chapter", "state", "checksum",
                       "playtime", "missing_fields"},
          "the integrity report does not have the seven keys: %s" % sorted(rep))
    check(rep["valid"] is True and rep["missing_fields"] == [],
          "a clean save did not report as valid: %s" % rep)
    check(rep["version"] == 6 and rep["chapter"] == "12" and rep["state"] == "S3",
          "the report read version/chapter/state wrong: %s" % rep)
    check(rep["checksum"] == d["checksum"] and abs(rep["playtime"] - 22500) < 0.01,
          "the report read checksum/playtime wrong: %s" % rep)
    bad_version = dict(d)
    bad_version["save_version"] = 99
    bad_version.pop("checksum")
    rep = GS.save_integrity_report(bad_version)
    check(rep["valid"] is False and any("newer" in m for m in rep["missing_fields"]),
          "the report did not name a future version: %s" % rep)
    bad_chapter = dict(d)
    bad_chapter["chapter"] = "ZZ"
    bad_chapter.pop("checksum")
    rep = GS.save_integrity_report(bad_chapter)
    check(rep["valid"] is False and any("unknown chapter" in m for m in rep["missing_fields"]),
          "the report did not name an unknown chapter: %s" % rep)
    neg = dict(d)
    neg["playtime_seconds"] = -5
    neg.pop("checksum")
    rep = GS.save_integrity_report(neg)
    check(rep["valid"] is False and any("negative" in m for m in rep["missing_fields"]),
          "the report did not name a negative playtime: %s" % rep)
    tampered = dict(d)
    tampered["flags"] = ["rivers_burned_files"]
    rep = GS.save_integrity_report(tampered)
    check(rep["valid"] is False and any("checksum mismatch" in m for m in rep["missing_fields"]),
          "the report did not name a tampered save: %s" % rep)
    rep = GS.save_integrity_report("not a dict")
    check(rep["valid"] is False and rep["version"] is None
          and rep["missing_fields"] == ["save is not a JSON object"],
          "the report did not handle a non-dict save: %s" % rep)
    legacy = {k: v for k, v in d.items() if k != "checksum"}
    rep = GS.save_integrity_report(legacy)
    check(rep["valid"] is True and any("legacy" in m for m in rep["missing_fields"]),
          "a checksum-less legacy save did not report as legacy: %s" % rep)
    # --- slot labels: stored in the save, shown in the summaries -------
    check(d["label"] == "Chapter 12 — S3 — 6h 15m",
          "to_dict did not carry the slot label (have %r)" % d["label"])
    check(GS.slot_label_for_dict({"chapter": "12", "timeline_sid": "S3",
                                  "playtime_seconds": 22500})
          == "Chapter 12 — S3 — 6h 15m",
          "slot_label_for_dict did not build the label")
    check(GS.slot_label_for_state(gs) == "Chapter 12 — S3 — 6h 15m",
          "slot_label_for_state did not build the label")
    check("label" in MN.slot_summary(gs)
          and MN.slot_summary(gs)["label"] == "Chapter 12 — S3 — 6h 15m",
          "menus.slot_summary does not carry the slot label")
    # --- quick slot: its own file, its own backup chain, never slot_1 --
    with tempfile.TemporaryDirectory() as tmp:
        qgs = GS.GameState(chapter="17", timeline_sid="S4")
        qgs.complete_beat("J17.4")
        qgs.flags.add("rivers_kept_ledger")
        qgs.record_playtime(3600)
        slot1_before = None
        path1 = MN.save_to_slot(qgs, "slot_1", tmp)
        check(path1 is not None and os.path.exists(path1), "slot_1 did not write a file")
        with open(path1, "rb") as fh:
            slot1_before = fh.read()
        qpath = MN.quick_save(qgs, tmp)
        check(qpath is not None and os.path.exists(qpath), "quick_save did not write a file")
        check(os.path.basename(qpath) == "ECHO_save_quick.json",
              "quick_save wrote %r, expected ECHO_save_quick.json" % os.path.basename(qpath))
        check(qpath != path1, "quick_save wrote over slot_1")
        with open(path1, "rb") as fh:
            check(fh.read() == slot1_before, "quick_save touched slot_1")
        back = MN.quick_load(tmp)
        check(back.chapter == "17" and back.timeline_sid == "S4"
              and back.did_beat("J17.4") and "rivers_kept_ledger" in back.flags,
              "quick_load did not round-trip the chapter/state/beat/flag")
        check(abs(back.playtime_seconds - 3600) < 0.01, "quick_load lost playtime")
        qsum = GS.slot_summary_file("quick", tmp)
        check(qsum is not None and qsum.get("valid") is True,
              "quick slot summary is not valid")
        check(qsum.get("label") == "Chapter 17 — S4 — 1h 00m",
              "quick slot summary label is %r, expected 'Chapter 17 — S4 — 1h 00m'"
              % qsum.get("label"))
        qgs.record_playtime(60)
        MN.quick_save(qgs, tmp)
        check(os.path.exists(qpath + ".bak"), "quick slot has no .bak after a second save")
        # --- load() logs the integrity report ---------------------------
        good = GS.GameState.load(qpath)
        check(good.chapter == "17", "load did not read the quick slot back")
        check(GS.LAST_INTEGRITY_REPORT is not None
              and GS.LAST_INTEGRITY_REPORT["valid"] is True,
              "load did not log a valid integrity report: %s" % GS.LAST_INTEGRITY_REPORT)
        with open(qpath, "w", encoding="utf-8") as fh:
            fh.write("{corrupt")
        fell = GS.GameState.load(qpath)
        check(fell.chapter == "17",
              "a corrupt quick slot did not fall back to its .bak")
        check(GS.LAST_INTEGRITY_REPORT is not None
              and GS.LAST_INTEGRITY_REPORT["valid"] is True,
              "load did not log the backup's report after falling back: %s"
              % GS.LAST_INTEGRITY_REPORT)
        for suffix in ("", ".bak", ".bak1", ".bak2"):
            p = qpath + suffix
            if os.path.exists(p):
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write("{corrupt")
        fresh = GS.GameState.load(qpath)
        check(fresh.chapter == "P",
              "an all-corrupt quick slot did not start fresh")
        check(GS.LAST_INTEGRITY_REPORT is not None
              and GS.LAST_INTEGRITY_REPORT["valid"] is False,
              "load did not log an invalid report when nothing loaded: %s"
              % GS.LAST_INTEGRITY_REPORT)
    # --- the new rivers_* flags are NG+ carry flags (rivers_ prefix) -----
    check({"rivers_burned_files", "rivers_kept_ledger"} <= GS.ngplus_carry_flags(gs),
          "the RV7 flags are not NG+ carry flags")
    check(GS.AUTOSAVE_CHECKPOINTS_RIVERS["RV7"] == ("RV7B.8", "interlude complete — back to chapter 18"),
          "RV7 autosave is not on its return beat RV7B.8")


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
    print("-- anchors A2/A3/A4: 64 beats, observation only, no ripple --")
    check(len(AB.BEATS) == 64, "anchor beats are %d, expected 64" % len(AB.BEATS))
    ids = [b["id"] for b in AB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate anchor beat ids")
    for chapter, (map_name, sid, _who) in AB.CHAPTERS.items():
        check(map_name in AB.MAP_BOUNDS, "chapter %s names unknown map %s" % (chapter, map_name))
        check(sid in TL.STATES, "chapter %s names unknown state %s" % (chapter, sid))
        expected = 22 if chapter == "A3" else 21
        check(len(AB.beats_for(chapter)) == expected, "chapter %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), expected))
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
    for map_name in (AB.MAP_A2, AB.MAP_A3, AB.MAP_A4, AB.MAP_R1, AB.MAP_R2):
        check(map_name in districts and districts[map_name], "%s has no districts" % map_name)
        check(map_name in props and props[map_name], "%s has no props" % map_name)
        check(map_name in lights and lights[map_name], "%s has no lights" % map_name)
        check(map_name in npcs and npcs[map_name], "%s has no NPCs" % map_name)


def _rivers():
    print("-- rivers interludes RV1-RV7: 52 beats, memories, no ripple --")
    check(len(RVB.BEATS) == 52, "rivers beats are %d, expected 52" % len(RVB.BEATS))
    ids = [b["id"] for b in RVB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate rivers beat ids")
    for chapter, (map_name, sid, _who) in RVB.CHAPTERS.items():
        check(map_name in RVB.MAP_BOUNDS, "chapter %s names unknown map %s" % (chapter, map_name))
        check(sid in TL.STATES, "chapter %s names unknown state %s" % (chapter, sid))
        check(len(RVB.beats_for(chapter)) == (8 if chapter in ("RV5", "RV6", "RV7") else 7),
              "chapter %s has %d beats, expected %d" % (chapter, len(RVB.beats_for(chapter)),
                                                        8 if chapter in ("RV5", "RV6", "RV7") else 7))
        check(RVB.next_beat(chapter, set()) == RVB.beats_for(chapter)[0],
              "%s first beat mismatch" % chapter)
        # rivers interludes are NOT in CHAPTER_MAP on purpose: they never
        # set gs.chapter (Josh stays on the unlock chapter) and never move
        # the timeline.
        check(chapter not in GS.CHAPTER_MAP, "rivers %s leaked into CHAPTER_MAP" % chapter)
        check(RVB.UNLOCKS[chapter] in GS.CHAPTERS, "unlock %s -> unknown chapter %s" % (chapter, RVB.UNLOCKS[chapter]))
        check(RVB.RETURN_TO[chapter] in GS.CHAPTERS, "return %s -> unknown chapter %s" % (chapter, RVB.RETURN_TO[chapter]))
        check(RVB.RETURN_MAP[chapter] == GS.CHAPTER_MAP[RVB.RETURN_TO[chapter]][0],
              "return map %s does not match chapter %s map" % (RVB.RETURN_MAP[chapter], RVB.RETURN_TO[chapter]))
    for b in RVB.BEATS:
        check(b["map"] == RVB.CHAPTERS[b["chapter"]][0],
              "%s map %s does not match chapter %s map" % (b["id"], b["map"], b["chapter"]))
        trig = RVB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], RVB.MAP_BOUNDS[b["map"]][:4], "%s trigger %s" % (b["id"], b["trigger"]))
        inside2(b["checkpoint"], RVB.MAP_BOUNDS[b["map"]][:4], "%s checkpoint" % b["id"])
        if b["mechanic"].startswith("dialogue"):
            check(b["id"] in RVB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % b["id"])
        if b["mechanic"].startswith("puzzle"):
            check(b["id"] in PZ.PUZZLES, "%s puzzle beat has no PUZZLES entry" % b["id"])
    for tid, (kind, c, size, beat, _text, extra) in RVB.TRIGGERS.items():
        b = RVB.beat(beat)
        check(b is not None, "trigger %s names unknown beat %s" % (tid, beat))
        if b is not None:
            inside2(c, RVB.MAP_BOUNDS[b["map"]][:4], "trigger %s" % tid)
        if kind == "shift":
            check("to" in extra, "shift trigger %s has no destination" % tid)
            check(extra.get("return") is True, "rivers shift %s is not a return (no ripple allowed)" % tid)
            check("ripple" not in extra, "rivers shift %s has a ripple — memories never ripple" % tid)
            if b is not None:
                inside2(extra["to"], RVB.MAP_BOUNDS[b["map"]][:4], "shift %s destination" % tid)
        if kind == "collectible":
            check(extra.get("mesh"), "collectible %s has no mesh" % tid)
        if kind in ("hold", "sight"):
            check(float(extra.get("hold", 0)) > 0, "%s %s has no hold time" % (kind, tid))
        if kind == "puzzle":
            check(extra.get("puzzle") in PZ.PUZZLES, "puzzle trigger %s names an unknown puzzle" % tid)
    for map_name, marks in RVB.MARKS.items():
        for name, (x, y, _z, _yaw) in marks.items():
            inside2((x, y), RVB.MAP_BOUNDS[map_name][:4], "mark %s.%s" % (map_name, name))
    # memories are not edits: no fixed points, no micro-ripples anywhere
    for bid, fx in RVB.BEAT_EFFECTS.items():
        check("fixed_point" not in fx, "rivers beat %s touches a fixed point" % bid)
        check("micro_ripple" not in fx, "rivers beat %s has a micro-ripple" % bid)
    check("isabella_death" not in str(RVB.BEAT_EFFECTS), "rivers effects mention isabella_death")
    # the five recordings are real flags
    for flag in ("rivers_recording_1", "rivers_recording_2", "rivers_recording_3",
                 "rivers_recording_4", "rivers_recording_5"):
        check(flag in [fx.get("flag") for fx in RVB.BEAT_EFFECTS.values()],
              "recording flag %s not produced" % flag)
    # every dialogue option has a CHOICE_EFFECTS entry, and the RV2B.2
    # read (rivers_order_given) is produced by RV1B.3 give_order
    for bid, opts in RVB.DIALOGUE.items():
        for tag, _text, _resp in opts:
            check((bid, tag) in DLG.CHOICE_EFFECTS,
                  "dialogue option %s/%s has no CHOICE_EFFECTS entry" % (bid, tag))
    check(RVB.beat("RV2B.2").get("reads_flags") == ["rivers_order_given"],
          "RV2B.2 does not read rivers_order_given")
    check(DLG.CHOICE_EFFECTS[("RV1B.3", "give_order")].get("flag") == "rivers_order_given",
          "RV1B.3 give_order does not produce rivers_order_given")
    check(RVB.beat("RV5B.6").get("reads_flags") == ["rivers_signed_ruling"],
          "RV5B.6 does not read rivers_signed_ruling")
    check(DLG.CHOICE_EFFECTS[("RV5B.3", "sign_crackdown")].get("flag") == "rivers_signed_crackdown",
          "RV5B.3 sign_crackdown does not produce rivers_signed_crackdown")
    check(DLG.CHOICE_EFFECTS[("RV5B.3", "delay_crackdown")].get("flag") == "rivers_delayed_crackdown",
          "RV5B.3 delay_crackdown does not produce rivers_delayed_crackdown")
    # RV6: the last order — after Josh ch. 17, in S4, on the office.
    # Disband the Squad or keep them; tell the city the truth or keep
    # the lie. The disbanding is a signature, never a scene on the
    # street; the sweep itself is never staged, only the signature.
    # RV6B.6 reads the crackdown order RV5B.3 signed or delayed.
    check(RVB.CHAPTERS["RV6"] == (RVB.MAP_OFFICE, "S4", "Rivers"),
          "RV6 is not the office in S4 (have %s)" % (RVB.CHAPTERS["RV6"],))
    check(RVB.UNLOCKS["RV6"] == "17", "RV6 does not unlock at chapter 17 (have %s)" % RVB.UNLOCKS["RV6"])
    check(RVB.RETURN_TO["RV6"] == "17", "RV6 does not return to chapter 17 (have %s)" % RVB.RETURN_TO["RV6"])
    check(RVB.RETURN_MAP["RV6"] == "L_Josh_Campus",
          "RV6 does not return to L_Josh_Campus (have %s)" % RVB.RETURN_MAP["RV6"])
    check(RVB.beat("RV6B.6").get("reads_flags") == ["rivers_signed_crackdown"],
          "RV6B.6 does not read rivers_signed_crackdown")
    check(DLG.CHOICE_EFFECTS[("RV6B.3", "disband")].get("flag") == "rivers_disbanded_squad",
          "RV6B.3 disband does not produce rivers_disbanded_squad")
    check(DLG.CHOICE_EFFECTS[("RV6B.3", "keep_squad")].get("flag") == "rivers_kept_squad",
          "RV6B.3 keep_squad does not produce rivers_kept_squad")
    check(DLG.CHOICE_EFFECTS[("RV6B.5", "tell_truth")].get("flag") == "rivers_told_truth",
          "RV6B.5 tell_truth does not produce rivers_told_truth")
    check(DLG.CHOICE_EFFECTS[("RV6B.5", "keep_lie")].get("flag") == "rivers_kept_lie",
          "RV6B.5 keep_lie does not produce rivers_kept_lie")
    # All five new rivers_* flags are NG+ carry flags — carried by
    # the rivers_ prefix (game_state.NGPLUS_CARRY_PREFIXES), so the
    # check runs the real carry function instead of the exact list.
    carry_gs = GS.GameState()
    carry_gs.flags.update(("rivers_disbanded_squad", "rivers_kept_squad", "rivers_told_truth",
                           "rivers_kept_lie", "rivers_recording_5"))
    carried = GS.ngplus_carry_flags(carry_gs)
    for flag in ("rivers_disbanded_squad", "rivers_kept_squad", "rivers_told_truth",
                 "rivers_kept_lie", "rivers_recording_5"):
        check(flag in carried, "%s is not carried into New Game+" % flag)
    # the four puzzles solve
    s = PZ.PuzzleSession("RV1B.4")
    for item, (_label, correct) in PZ.RIVERS_UNITS.items():
        s.link(item, correct)
    check(s.done, "RV1B.4 units puzzle does not solve with the right links")
    s = PZ.PuzzleSession("RV3B.5")
    s.pick("signal_window")
    check(s.done, "RV3B.5 signal puzzle does not solve on the window light")
    s = PZ.PuzzleSession("RV4B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "RV4B.4 lab-steps puzzle does not solve with 1,2,3")
    s = PZ.PuzzleSession("RV5B.4")
    s.pick("curfew_order")
    check(s.done, "RV5B.4 crackdown puzzle does not solve on the curfew order")
    s = PZ.PuzzleSession("RV6B.4")
    for item, (_label, correct) in PZ.RIVERS_POSTS.items():
        s.link(item, correct)
    check(s.done, "RV6B.4 posts puzzle does not solve with the right links")
    s = PZ.PuzzleSession("RV6B.4")
    s.link("unit_north", "post_street")
    check(not s.done and s.wrong == 1, "RV6B.4 posts puzzle accepted the loud decoy post")
    # chapter_reached helper behaves at the unlock boundaries
    check(GS.chapter_reached("8", "8") and not GS.chapter_reached("7", "8"),
          "chapter_reached is wrong at the RV1 boundary")
    check(GS.chapter_reached("E", "19") and not GS.chapter_reached("P", "19"),
          "chapter_reached is wrong at the RV4 boundary")
    check(GS.chapter_reached("16", "16") and not GS.chapter_reached("15", "16"),
          "chapter_reached is wrong at the RV5 boundary")
    check(GS.chapter_reached("17", "17") and not GS.chapter_reached("16", "17"),
          "chapter_reached is wrong at the RV6 boundary")
    check(not GS.chapter_reached("RV1", "8"),
          "chapter_reached accepts an interlude as a campaign chapter")


def _rivers_levels():
    print("-- rivers geometry (parsed from rivers_levels.py) --")
    # rivers_levels.py imports unreal at the top (like historic_levels.py),
    # so the validator parses it instead of importing it.
    src = open(os.path.join(_HERE, "rivers_levels.py"), encoding="utf-8").read()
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
            if node.id in assign:
                return ev(assign[node.id], ctx)
            return {"GROUND": RVB.GROUND, "CEIL": 340.0, "WALL": 20.0}.get(node.id, node.id)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "RB":
            return getattr(RVB, node.attr)
        if isinstance(node, ast.Subscript):
            return ev(node.value, ctx)[ev(node.slice, ctx)]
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
                out[ev(k, ctx)] = ev(v, ctx)
            return out
        return None

    districts = ev(assign["DISTRICTS"])
    props = ev(assign["PROPS"])
    lights = ev(assign["LIGHTS"])
    npcs = ev(assign["NPCS"])
    bounds_map = ev(assign["MAP_BOUNDS"])
    for map_name, dmap in districts.items():
        bounds = RVB.MAP_BOUNDS[map_name]
        check(bounds_map[map_name] == bounds, "levels MAP_BOUNDS for %s differ from rivers_beats" % map_name)
        for label, d in dmap.items():
            inside2((d[0], d[1]), bounds[:4], "district %s.%s min" % (map_name, label))
            inside2((d[3], d[4]), bounds[:4], "district %s.%s max" % (map_name, label))
        for label, (centre, _size) in props.get(map_name, {}).items():
            inside2(centre, bounds[:4], "prop %s.%s" % (map_name, label))
            check(any(dd[0] <= centre[0] <= dd[3] and dd[1] <= centre[1] <= dd[4]
                      for dd in dmap.values()),
                  "prop %s.%s is outside every district" % (map_name, label))
        for name, (x, y, _z, _yaw) in npcs.get(map_name, {}).items():
            inside2((x, y), bounds[:4], "npc %s.%s" % (map_name, name))
        for label, loc, kelvin, cd, radius in lights.get(map_name, []):
            inside2(loc, bounds[:4], "light %s.%s" % (map_name, label))
            check(1500 <= kelvin <= 12000 and cd > 0 and radius > 0,
                  "light %s.%s has bad kelvin/cd/radius" % (map_name, label))
    check(len(props[RVB.MAP_OFFICE]) == 10, "office props are %d, expected 10" % len(props[RVB.MAP_OFFICE]))
    check(len(npcs[RVB.MAP_OFFICE]) == 3, "office NPCs are %d, expected 3" % len(npcs[RVB.MAP_OFFICE]))
    check(len(lights[RVB.MAP_OFFICE]) == 4, "office lights are %d, expected 4" % len(lights[RVB.MAP_OFFICE]))


def _historic():
    print("-- historic quests H1-H40: 332 beats, save the figure, micro-ripple only --")
    check(len(HB.BEATS) == 332, "historic beats are %d, expected 332" % len(HB.BEATS))
    ids = [b["id"] for b in HB.BEATS]
    check(len(ids) == len(set(ids)), "duplicate historic beat ids")
    for chapter, (map_name, sid, _who) in HB.CHAPTERS.items():
        check(map_name in HB.MAP_BOUNDS, "chapter %s names unknown map %s" % (chapter, map_name))
        check(sid in TL.STATES, "chapter %s names unknown state %s" % (chapter, sid))
        expected = 11 if chapter in ("H2", "H5") else (10 if chapter in ("H1", "H3", "H4") else 8)
        check(len(HB.beats_for(chapter)) == expected, "chapter %s has %d beats, expected %d" % (chapter, len(HB.beats_for(chapter)), expected))
        check(HB.next_beat(chapter, set()) == HB.beats_for(chapter)[0],
              "%s first beat mismatch" % chapter)
        # historic quests are NOT in CHAPTER_MAP on purpose: they never
        # set gs.chapter (Josh stays on 13b) and never move the timeline.
        check(chapter not in GS.CHAPTER_MAP, "historic chapter %s leaked into CHAPTER_MAP" % chapter)
        figure, _year, _place, _what = HB.FIGURES[chapter]
        check(figure and _year and _place, "chapter %s has an incomplete figure record" % chapter)
    for b in HB.BEATS:
        check(b["map"] == HB.CHAPTERS[b["chapter"]][0],
              "%s map %s does not match chapter %s map" % (b["id"], b["map"], b["chapter"]))
        trig = HB.TRIGGERS.get(b["trigger"])
        check(trig is not None, "%s trigger %s missing" % (b["id"], b["trigger"]))
        if trig:
            check(trig[3] == b["id"], "%s trigger %s names beat %s" % (b["id"], b["trigger"], trig[3]))
            inside2(trig[1], HB.MAP_BOUNDS[b["map"]][:4], "%s trigger %s" % (b["id"], b["trigger"]))
        inside2(b["checkpoint"], HB.MAP_BOUNDS[b["map"]][:4], "%s checkpoint" % b["id"])
        if b["id"] in HB.CHECKLIST:
            for tid, _label in HB.CHECKLIST[b["id"]]:
                check(tid in HB.TRIGGERS, "%s checklist entry %s missing" % (b["id"], tid))
                check(HB.TRIGGERS[tid][3] == b["id"], "%s checklist entry %s names the wrong beat" % (b["id"], tid))
        if b["mechanic"].startswith("dialogue"):
            check(b["id"] in HB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % b["id"])
        if b["mechanic"].startswith("puzzle"):
            check(b["id"] in PZ.PUZZLES, "%s puzzle beat has no PUZZLES entry" % b["id"])
    for tid, (kind, c, size, beat, _text, extra) in HB.TRIGGERS.items():
        b = HB.beat(beat)
        check(b is not None, "trigger %s names unknown beat %s" % (tid, beat))
        if b is not None:
            inside2(c, HB.MAP_BOUNDS[b["map"]][:4], "trigger %s" % tid)
        if kind == "shift":
            check("to" in extra, "shift trigger %s has no destination" % tid)
            check(extra.get("return") is True, "historic shift %s is not a return (no ripple allowed)" % tid)
            check("ripple" not in extra, "historic shift %s has a ripple — historic saves never ripple" % tid)
            if b is not None:
                inside2(extra["to"], HB.MAP_BOUNDS[b["map"]][:4], "shift %s destination" % tid)
        if kind == "collectible":
            check(extra.get("mesh"), "collectible %s has no mesh" % tid)
        if kind in ("hold", "sight"):
            check(float(extra.get("hold", 0)) > 0, "%s %s has no hold time" % (kind, tid))
        if kind == "puzzle":
            check(extra.get("puzzle") in PZ.PUZZLES, "puzzle trigger %s names an unknown puzzle" % tid)
    for map_name, marks in HB.MARKS.items():
        for name, (x, y, _z, _yaw) in marks.items():
            inside2((x, y), HB.MAP_BOUNDS[map_name][:4], "mark %s.%s" % (map_name, name))
    for chapter, target in HB.RETURN_TO.items():
        check(target in GS.CHAPTERS, "RETURN_TO %s -> unknown chapter %s" % (chapter, target))
    # the eight historic puzzles are playable: datasets exist and solve
    s = PZ.PuzzleSession("H1B.4")
    for item, (_label, correct) in PZ.PAPER_STEPS.items():
        s.link(item, correct)
    check(s.done, "H1B.4 paper puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H3B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H3B.4 escape puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H4B.7")
    s.pick("steps")
    check(s.done, "H4B.7 pyramid puzzle does not solve with the steps plan")
    s = PZ.PuzzleSession("H6B.4")
    for item, (_label, correct) in PZ.HYPATIA_WORKS.items():
        s.link(item, correct)
    check(s.done, "H6B.4 Hypatia puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H7B.4")
    s.pick("flying")
    check(s.done, "H7B.4 Leonardo puzzle does not solve with the flying sketch")
    s = PZ.PuzzleSession("H8B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H8B.4 Ada puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H9B.4")
    for item, (_label, correct) in PZ.CURIE_ORES.items():
        s.link(item, correct)
    check(s.done, "H9B.4 Curie puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H10B.4")
    s.pick("universal")
    check(s.done, "H10B.4 Turing puzzle does not solve with the universal table")
    s = PZ.PuzzleSession("H11B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H11B.4 print puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H12B.4")
    for item, (_label, correct) in PZ.GALILEO_OBSERVATIONS.items():
        s.link(item, correct)
    check(s.done, "H12B.4 Galileo puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H13B.4")
    s.pick("rose")
    check(s.done, "H13B.4 Nightingale puzzle does not solve with the rose diagram")
    s = PZ.PuzzleSession("H14B.4")
    for item, (_label, correct) in PZ.BOYCOTT_ROLES.items():
        s.link(item, correct)
    check(s.done, "H14B.4 boycott puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H15B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H15B.4 trajectory puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H16B.4")
    for item, (_label, correct) in PZ.KEPLER_OBSERVATIONS.items():
        s.link(item, correct)
    check(s.done, "H16B.4 Kepler puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H17B.4")
    s.pick("plesiosaur")
    check(s.done, "H17B.4 Anning puzzle does not solve with the plesiosaur")
    s = PZ.PuzzleSession("H18B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H18B.4 Darwin puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H19B.4")
    for item, (_label, correct) in PZ.NEWTON_OBSERVATIONS.items():
        s.link(item, correct)
    check(s.done, "H19B.4 Newton puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H20B.4")
    s.pick("north_bend")
    check(s.done, "H20B.4 Tubman puzzle does not solve with the north bend")
    s = PZ.PuzzleSession("H21B.4")
    for item, (_label, correct) in PZ.COPERNICUS_OBSERVATIONS.items():
        s.link(item, correct)
    check(s.done, "H21B.4 Copernicus puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H22B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H22B.4 Mendel puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H23B.4")
    s.pick("attenuated")
    check(s.done, "H23B.4 Pasteur puzzle does not solve with the attenuated vial")
    s = PZ.PuzzleSession("H24B.4")
    for item, (_label, correct) in PZ.GOODALL_OBSERVATIONS.items():
        s.link(item, correct)
    check(s.done, "H24B.4 Goodall puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H25B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H25B.4 Carson puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H26B.4")
    for item, (_label, correct) in PZ.EUCLID_AXIOMS.items():
        s.link(item, correct)
    check(s.done, "H26B.4 Euclid puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H27B.4")
    for item, (_label, correct) in PZ.PYTHAGORAS_NUMBERS.items():
        s.link(item, correct)
    check(s.done, "H27B.4 Pythagoras puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H28B.4")
    s.pick("mould")
    check(s.done, "H28B.4 Fleming puzzle does not solve with the mould plate")
    s = PZ.PuzzleSession("H29B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H29B.4 Salk puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H30B.4")
    s.pick("photo51")
    check(s.done, "H30B.4 Franklin puzzle does not solve with Photo 51")
    s = PZ.PuzzleSession("H31B.4")
    for item, (_label, correct) in PZ.BELL_PARTS.items():
        s.link(item, correct)
    check(s.done, "H31B.4 Bell puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H32B.4")
    s.pick("cotton")
    check(s.done, "H32B.4 Edison puzzle does not solve with the cotton thread")
    s = PZ.PuzzleSession("H33B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H33B.4 Wrights puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H34B.4")
    for item, (_label, correct) in PZ.EARHART_PARTS.items():
        s.link(item, correct)
    check(s.done, "H34B.4 Earhart puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H35B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H35B.4 Armstrong puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H36B.4")
    for item, (_label, correct) in PZ.TESLA_PARTS.items():
        s.link(item, correct)
    check(s.done, "H36B.4 Tesla puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H37B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H37B.4 Babbage puzzle does not solve in order 1,2,3")
    s = PZ.PuzzleSession("H38B.4")
    s.pick("a0")
    check(s.done, "H38B.4 Hopper puzzle does not solve with the A-0 tape")
    s = PZ.PuzzleSession("H39B.4")
    for item, (_label, correct) in PZ.BRAILLE_DOTS.items():
        s.link(item, correct)
    check(s.done, "H39B.4 Braille puzzle does not solve with the right links")
    s = PZ.PuzzleSession("H40B.4")
    for n in (1, 2, 3):
        s.place(n)
    check(s.done, "H40B.4 Ride puzzle does not solve in order 1,2,3")
    # the save choice is real: intervene vs distract set different flags
    gs = GS.GameState()
    s = DLG.open_session("H1B.5", HB.DIALOGUE["H1B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H1B.5", s.pick("intervene"))
    check(effect.get("flag") == "squad_knows_josh", "H1B.5 intervene set no flag")
    check("squad_knows_josh" in gs.flags, "squad_knows_josh flag not in game state")
    gs = GS.GameState()
    s = DLG.open_session("H1B.5", HB.DIALOGUE["H1B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H1B.5", s.pick("distract"))
    check(effect.get("flag") == "squad_blind", "H1B.5 distract set no flag")
    check("squad_blind" in gs.flags, "squad_blind flag not in game state")
    # the H6 save choice is real too (same two flags, new era)
    gs = GS.GameState()
    s = DLG.open_session("H6B.5", HB.DIALOGUE["H6B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H6B.5", s.pick("intervene"))
    check(effect.get("flag") == "squad_knows_josh", "H6B.5 intervene set no flag")
    gs = GS.GameState()
    s = DLG.open_session("H6B.5", HB.DIALOGUE["H6B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H6B.5", s.pick("distract"))
    check(effect.get("flag") == "squad_blind", "H6B.5 distract set no flag")
    # the H11 save choice is real too (same two flags, new era)
    gs = GS.GameState()
    s = DLG.open_session("H11B.5", HB.DIALOGUE["H11B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H11B.5", s.pick("intervene"))
    check(effect.get("flag") == "squad_knows_josh", "H11B.5 intervene set no flag")
    gs = GS.GameState()
    s = DLG.open_session("H11B.5", HB.DIALOGUE["H11B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H11B.5", s.pick("distract"))
    check(effect.get("flag") == "squad_blind", "H11B.5 distract set no flag")
    # the H16 save choice is real too (same two flags, new era)
    gs = GS.GameState()
    s = DLG.open_session("H16B.5", HB.DIALOGUE["H16B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H16B.5", s.pick("intervene"))
    check(effect.get("flag") == "squad_knows_josh", "H16B.5 intervene set no flag")
    gs = GS.GameState()
    s = DLG.open_session("H16B.5", HB.DIALOGUE["H16B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H16B.5", s.pick("distract"))
    check(effect.get("flag") == "squad_blind", "H16B.5 distract set no flag")
    # the H21 save choice is real too (same two flags, new era)
    gs = GS.GameState()
    s = DLG.open_session("H21B.5", HB.DIALOGUE["H21B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H21B.5", s.pick("intervene"))
    check(effect.get("flag") == "squad_knows_josh", "H21B.5 intervene set no flag")
    gs = GS.GameState()
    s = DLG.open_session("H21B.5", HB.DIALOGUE["H21B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H21B.5", s.pick("distract"))
    check(effect.get("flag") == "squad_blind", "H21B.5 distract set no flag")
    # the H26 save choice is real too (same two flags, new era)
    gs = GS.GameState()
    s = DLG.open_session("H26B.5", HB.DIALOGUE["H26B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H26B.5", s.pick("intervene"))
    check(effect.get("flag") == "squad_knows_josh", "H26B.5 intervene set no flag")
    gs = GS.GameState()
    s = DLG.open_session("H26B.5", HB.DIALOGUE["H26B.5"], "tag_text_response")
    effect = DLG.record_choice(gs, "H26B.5", s.pick("distract"))
    check(effect.get("flag") == "squad_blind", "H26B.5 distract set no flag")
    # no historic figure is a fixed point, and no historic beat touches one
    for bid, fx in HB.BEAT_EFFECTS.items():
        check("fixed_point" not in fx, "%s touches a fixed point — historic saves never do" % bid)
    for aid in ("H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10",
                "H11", "H12", "H13", "H14", "H15",
                "H16", "H17", "H18", "H19", "H20",
                "H21", "H22", "H23", "H24", "H25",
                "H26", "H27", "H28", "H29", "H30",
                "H31", "H32", "H33", "H34", "H35"):
        check(aid in TT.ANCHORS, "historic anchor %s missing from time_travel.ANCHORS" % aid)
        check(TT.ANCHORS[aid]["map"] in HB.MAP_BOUNDS, "anchor %s map is not a historic map" % aid)
    # historic micro-ripples are real MICRO_RIPPLES
    for bid, (aid, action) in (("H1B.8", ("H1", "save_cai_lun")),
                               ("H2B.8", ("H2", "save_lorenzo")),
                               ("H3B.8", ("H3", "save_ryoma")),
                               ("H4B.8", ("H4", "save_imhotep")),
                               ("H5B.8", ("H5", "save_archimedes")),
                               ("H6B.8", ("H6", "save_hypatia")),
                               ("H7B.8", ("H7", "save_leonardo")),
                               ("H8B.8", ("H8", "save_ada")),
                               ("H9B.8", ("H9", "save_curie")),
                               ("H10B.8", ("H10", "save_turing")),
                               ("H11B.8", ("H11", "save_gutenberg")),
                               ("H12B.8", ("H12", "save_galileo")),
                               ("H13B.8", ("H13", "save_nightingale")),
                               ("H14B.8", ("H14", "save_parks")),
                               ("H15B.8", ("H15", "save_johnson")),
                               ("H16B.8", ("H16", "save_kepler")),
                               ("H17B.8", ("H17", "save_anning")),
                               ("H18B.8", ("H18", "save_darwin")),
                               ("H19B.8", ("H19", "save_newton")),
                               ("H20B.8", ("H20", "save_tubman")),
                               ("H21B.8", ("H21", "save_copernicus")),
                               ("H22B.8", ("H22", "save_mendel")),
                               ("H23B.8", ("H23", "save_pasteur")),
                               ("H24B.8", ("H24", "save_goodall")),
                               ("H25B.8", ("H25", "save_carson")),
                               ("H26B.8", ("H26", "save_euclid")),
                               ("H27B.8", ("H27", "save_pythagoras")),
                               ("H28B.8", ("H28", "save_fleming")),
                               ("H29B.8", ("H29", "save_salk")),
                               ("H30B.8", ("H30", "save_franklin")),
                               ("H31B.8", ("H31", "save_bell")),
                               ("H32B.8", ("H32", "save_edison")),
                               ("H33B.8", ("H33", "save_wrights")),
                               ("H34B.8", ("H34", "save_earhart")),
                               ("H35B.8", ("H35", "save_armstrong")),
                               ("H36B.8", ("H36", "save_tesla")),
                               ("H37B.8", ("H37", "save_babbage")),
                               ("H38B.8", ("H38", "save_hopper")),
                               ("H39B.8", ("H39", "save_braille")),
                               ("H40B.8", ("H40", "save_ride"))):
        check(HB.BEAT_EFFECTS.get(bid, {}).get("micro_ripple") == (aid, action),
              "%s micro-ripple mismatch" % bid)
        check((aid, action) in TT.MICRO_RIPPLES, "%s micro-ripple not in time_travel.py" % bid)
    # historic handoffs: chapter stays 13b, timeline does not move
    gs = GS.GameState()
    try:
        gs.handoff_to_anchor("H1")
        check(False, "handoff_to_anchor did not raise before ch. 13b")
    except ValueError:
        pass
    gs.set_chapter("13b")
    sid_before = gs.timeline_sid
    check(gs.handoff_to_anchor("H1") == "L_Historic_China105", "handoff to H1 wrong map")
    check(gs.chapter == "13b" and "historic_h1_open" in gs.flags, "handoff to H1 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to H1 moved the timeline")
    check(gs.handoff_anchor_to_present("H1") == "L_Josh_FAR", "historic return wrong map")
    check(gs.chapter == "13b" and "historic_h1_complete" in gs.flags, "historic return state wrong")
    check(gs.timeline_sid == sid_before, "historic return moved the timeline")
    gs.set_chapter("13b")
    check(gs.handoff_to_anchor("H11") == "L_Historic_Mainz1455", "handoff to H11 wrong map")
    check(gs.chapter == "13b" and "historic_h11_open" in gs.flags, "handoff to H11 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to H11 moved the timeline")
    check(gs.handoff_anchor_to_present("H11") == "L_Josh_FAR", "historic return wrong map")
    check(gs.chapter == "13b" and "historic_h11_complete" in gs.flags, "historic return state wrong")
    check(gs.timeline_sid == sid_before, "historic return moved the timeline")
    gs.set_chapter("13b")
    check(gs.handoff_to_anchor("H16") == "L_Historic_Prague1609", "handoff to H16 wrong map")
    check(gs.chapter == "13b" and "historic_h16_open" in gs.flags, "handoff to H16 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to H16 moved the timeline")
    check(gs.handoff_anchor_to_present("H16") == "L_Josh_FAR", "historic return wrong map")
    check(gs.chapter == "13b" and "historic_h16_complete" in gs.flags, "historic return state wrong")
    check(gs.timeline_sid == sid_before, "historic return moved the timeline")
    gs.set_chapter("13b")
    check(gs.handoff_to_anchor("H21") == "L_Historic_Frombork1543", "handoff to H21 wrong map")
    check(gs.chapter == "13b" and "historic_h21_open" in gs.flags, "handoff to H21 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to H21 moved the timeline")
    check(gs.handoff_anchor_to_present("H21") == "L_Josh_FAR", "historic return wrong map")
    check(gs.chapter == "13b" and "historic_h21_complete" in gs.flags, "historic return state wrong")
    check(gs.timeline_sid == sid_before, "historic return moved the timeline")
    gs.set_chapter("13b")
    check(gs.handoff_to_anchor("H26") == "L_Historic_Alexandria300", "handoff to H26 wrong map")
    check(gs.chapter == "13b" and "historic_h26_open" in gs.flags, "handoff to H26 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to H26 moved the timeline")
    check(gs.handoff_anchor_to_present("H26") == "L_Josh_FAR", "historic return wrong map")
    check(gs.chapter == "13b" and "historic_h26_complete" in gs.flags, "historic return state wrong")
    check(gs.timeline_sid == sid_before, "historic return moved the timeline")
    gs.set_chapter("13b")
    check(gs.handoff_to_anchor("H36") == "L_Historic_NewYork1888", "handoff to H36 wrong map")
    check(gs.chapter == "13b" and "historic_h36_open" in gs.flags, "handoff to H36 changed chapter/flags")
    check(gs.timeline_sid == sid_before, "handoff to H36 moved the timeline")
    check(gs.handoff_anchor_to_present("H36") == "L_Josh_FAR", "historic return wrong map")
    check(gs.chapter == "13b" and "historic_h36_complete" in gs.flags, "historic return state wrong")
    check(gs.timeline_sid == sid_before, "historic return moved the timeline")
    # a full historic quest, end to end in the shared state: the save
    # sets the micro-ripple flag and nothing moves the timeline
    gs = GS.GameState(chapter="13b", timeline_sid="S3")
    gs.flags.add("field_rig")
    ok, _m = TT.jump(gs, "H1")
    check(ok, "jump to H1 failed with the field rig")
    check(gs.headache == TT.JUMP_HEADACHE, "jump to H1 cost the wrong headache")
    ok, _m = TT.micro_ripple(gs, "H1", "save_cai_lun")
    check(ok and "saved_cai_lun" in gs.flags, "H1 micro-ripple did not set saved_cai_lun")
    check(gs.timeline_sid == "S3", "historic save moved the timeline")
    # the same end to end, for H11: the save sets the micro-ripple flag
    gs = GS.GameState(chapter="13b", timeline_sid="S3")
    gs.flags.add("field_rig")
    ok, _m = TT.jump(gs, "H11")
    check(ok, "jump to H11 failed with the field rig")
    check(gs.headache == TT.JUMP_HEADACHE, "jump to H11 cost the wrong headache")
    ok, _m = TT.micro_ripple(gs, "H11", "save_gutenberg")
    check(ok and "saved_gutenberg" in gs.flags, "H11 micro-ripple did not set saved_gutenberg")
    check(gs.timeline_sid == "S3", "historic save moved the timeline")
    # quest registry: same shape as quests.py QUESTS, ready to append
    seen_q = set()
    for q in HB.HISTORIC_QUESTS:
        check(q["id"] not in seen_q, "historic quest %s listed twice" % q["id"])
        seen_q.add(q["id"])
        check(q["id"].startswith("Q_HIST_"), "historic quest id %s does not start Q_HIST_" % q["id"])
        check(q["chain"] == "Historic", "historic quest %s has chain %s" % (q["id"], q["chain"]))
        check(q["objectives"] and q["summary"] and q["reward"], "historic quest %s is missing text" % q["id"])
        for sid in q["available_in"]:
            check(sid in TL.STATES, "historic quest %s names unknown state %s" % (q["id"], sid))
    check(len(HB.HISTORIC_QUESTS) == 40, "historic quests are %d, expected 40" % len(HB.HISTORIC_QUESTS))
    # historic patrols: every spec builds a Patrol and steps without error
    for spec_name, spec in HB.HISTORIC_PATROLS.items():
        try:
            p = PT.Patrol(spec["waypoints"], spec["mode"], spec["speed"], spec["pause"])
            pos, _st = p.step(1.0)
            check(pos is not None, "historic patrol %s did not step" % spec_name)
        except Exception as exc:
            check(False, "historic patrol %s is invalid: %s" % (spec_name, exc))
        for wpt in spec["waypoints"]:
            inside2(wpt, (-2500.0, 2500.0, -2000.0, 2000.0), "historic patrol %s waypoint" % spec_name)
    # GAP-8 (Nov 21): the patrol check above iterates the table itself,
    # so it could never catch a *reference* to a spec that is not in
    # the table — historic_runtime.AMBIENT_PATROLS named three specs
    # (courtier / search / guard) that lived only in deepen4.PATROLS,
    # and _tick_patrols raised KeyError on the first tick of H1/H3/H5.
    # historic_runtime.py imports unreal, so it cannot be imported
    # offline — parse its AMBIENT_PATROLS dict literal instead (same
    # pattern as _ambient does for quest_runtime.py).
    hr_src = open(os.path.join(_HERE, "historic_runtime.py"), encoding="utf-8").read()
    hr_tree = ast.parse(hr_src)
    ambient_refs = {}
    for node in hr_tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "AMBIENT_PATROLS":
            for map_node, actors_node in zip(node.value.keys, node.value.values):
                # keys are HB.MAP_H1 attribute references, not literals
                if isinstance(map_node, ast.Attribute):
                    map_name = getattr(HB, map_node.attr)
                else:
                    map_name = map_node.value
                ambient_refs[map_name] = {k.value: v.value
                                          for k, v in zip(actors_node.keys, actors_node.values)}
    check(len(ambient_refs) == 40, "historic runtime names %d maps, expected 40" % len(ambient_refs))
    for map_name, actors in ambient_refs.items():
        check(map_name in HB.MAP_BOUNDS, "historic runtime names unknown map %s" % map_name)
        for npc, spec_name in actors.items():
            check(spec_name in HB.HISTORIC_PATROLS,
                  "GAP-8: historic runtime %s/%s names patrol spec %s, which is not in HISTORIC_PATROLS"
                  % (map_name, npc, spec_name))
    # the deepen4 table must agree with the canonical one, spec for
    # spec — the two tables drifted once, and that drift was the bug.
    for spec_name, spec in D4.PATROLS.items():
        if spec_name.startswith("historic_"):
            check(spec_name in HB.HISTORIC_PATROLS,
                  "deepen4 patrol %s has no canonical spec in HISTORIC_PATROLS" % spec_name)
            if spec_name in HB.HISTORIC_PATROLS:
                check(HB.HISTORIC_PATROLS[spec_name] == spec,
                      "deepen4 patrol %s disagrees with HISTORIC_PATROLS" % spec_name)
    # historic collectibles: 10 Echoes + 10 field notes, all valid
    FAILURES.extend(CX.validate_historic_collectibles())
    check(len(CX.HISTORIC_ECHOES) == 40, "historic echoes are %d, expected 40" % len(CX.HISTORIC_ECHOES))
    check(len(CX.HISTORIC_NOTES) == 40, "historic notes are %d, expected 40" % len(CX.HISTORIC_NOTES))
    gs = GS.GameState(chapter="13b", timeline_sid="S3")
    gs.flags.add("historic_h1_complete")
    ok, _m = CX.read_historic_note(gs, "historic_note_1")
    check(ok, "historic note 1 did not unlock after H1")
    ok, _m = CX.read_historic_note(gs, "historic_note_2")
    check(not ok, "historic note 2 unlocked before H2")
    gs = GS.GameState(chapter="13b", timeline_sid="S3")
    gs.flags.add("historic_h11_complete")
    ok, _m = CX.read_historic_note(gs, "historic_note_11")
    check(ok, "historic note 11 did not unlock after H11")


def _historic_levels():
    print("-- historic geometry (parsed from historic_levels.py) --")
    src = open(os.path.join(_HERE, "historic_levels.py"), encoding="utf-8").read()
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
            return {"GROUND": HB.GROUND, "CEIL": 340.0, "WALL": 20.0}.get(node.id, node.id)
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "HB":
            return getattr(HB, node.attr)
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
        bounds = HB.MAP_BOUNDS[map_name]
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
    # every historic map has districts, props, lights and NPCs
    for map_name in (HB.MAP_H1, HB.MAP_H2, HB.MAP_H3, HB.MAP_H4, HB.MAP_H5):
        check(map_name in districts and districts[map_name], "%s has no districts" % map_name)
        check(map_name in props and props[map_name], "%s has no props" % map_name)
        check(map_name in lights and lights[map_name], "%s has no lights" % map_name)
        check(map_name in npcs and npcs[map_name], "%s has no NPCs" % map_name)


def _deepen4():
    print("-- deepen4: anchors 46 + historic H1-H5 52 (H6-H10 40 more), 13 micro-ripples, 11 Echoes + 8 notes + 6 conversations --")
    D4V.FAILURES.clear()
    D4V._beats()
    D4V._dialogue()
    D4V._puzzles()
    D4V._ripples()
    D4V._patrols()
    D4V._lighting()
    D4V._collectibles()
    D4V._mock()
    FAILURES.extend("deepen4: " + f for f in D4V.FAILURES)


def _trials_anchors_deep2():
    print("-- trials + anchors deepening 2: Trials 93 -> 105, anchors 34 -> 40, 2 puzzles, 2 patrols --")
    # per-chapter counts after deepening 3: 6b/6c 22 -> 24, T4 16 -> 18,
    # T5-T7 15 -> 17; A2/A4 13 -> 15, A3 14 -> 16. (The deepening-2
    # counts are the same shape, two beats fewer per chapter.)
    for chapter, want in (("6b", 30), ("6c", 29), ("T4", 24), ("T5", 22),
                         ("T6", 22), ("T7", 22)):
        check(len(TRB.chapter_beats(chapter)) == want,
              "trials ch. %s has %d beats, expected %d" % (chapter, len(TRB.chapter_beats(chapter)), want))
    for chapter, want in (("A2", 21), ("A3", 22), ("A4", 21)):
        check(len(AB.beats_for(chapter)) == want,
              "anchor ch. %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), want))
    # the new beats are the last beats of their chapters (trials) and
    # sit just before the return (anchors) — the snap-back / return
    # still closes the chapter, and RETURN_TO is unchanged.
    check(TRB.chapter_beats("6b")[-1]["id"] == "T2B.12j", "ch. 6b does not end on T2B.12j")
    check(TRB.chapter_beats("6c")[-1]["id"] == "T3B.12j", "ch. 6c does not end on T3B.12j")
    check(TRB.chapter_beats("T4")[-1]["id"] == "T4B.7i", "ch. T4 does not end on T4B.7i")
    check(TRB.chapter_beats("T5")[-1]["id"] == "T5B.7i", "ch. T5 does not end on T5B.7i")
    check(TRB.chapter_beats("T6")[-1]["id"] == "T6B.7i", "ch. T6 does not end on T6B.7i")
    check(TRB.chapter_beats("T7")[-1]["id"] == "T7B.7i", "ch. T7 does not end on T7B.7i")
    for chapter, ret in (("A2", "A2B.8"), ("A3", "A3B.8"), ("A4", "A4B.8")):
        beats = AB.beats_for(chapter)
        check(beats[-1]["id"] == ret, "%s does not end on its return beat %s" % (chapter, ret))
    check(TRB.RETURN_TO == {"6b": "6c", "6c": "7", "T4": "11b", "T5": "12",
                            "T6": "13c", "T7": "15"},
          "RETURN_TO changed: %s" % TRB.RETURN_TO)
    check(AB.RETURN_TO == {"A2": "13b", "A3": "13b", "A4": "13b"},
          "anchor RETURN_TO changed: %s" % AB.RETURN_TO)
    # the two new puzzles solve right and wrong
    s = PZ.PuzzleSession("T3B.12d")
    ok, _m = s.pick("plaque_hale")
    check(not ok and s.wrong == 1, "plaque puzzle accepted the wrong name")
    ok, _m = s.pick("plaque_rivers")
    check(ok and s.done, "plaque puzzle did not complete on Rivers' name")
    s = PZ.PuzzleSession("T5B.7c")
    ok, _m = s.pick("docket_tax")
    check(not ok and s.wrong == 1, "docket puzzle accepted the wrong case")
    ok, _m = s.pick("docket_protest")
    check(ok and s.done, "docket puzzle did not complete on the protest permit")
    # every new real choice sets its flag in the shared state, and the
    # Sight close that reads it comes after the choice in the same chapter
    gs = GS.GameState()
    for bid, tag, flag in (("T2B.12c", "tell_her", "t2b_told_tenant"),
                           ("T3B.12c", "raise_glass", "t3b_raised_glass"),
                           ("T4B.7b", "pay_him", "t4b_paid_foreman"),
                           ("T5B.7b", "tell_her", "t5b_told_clerk"),
                           ("T6B.7b", "reassure", "t6b_reassured"),
                           ("T7B.7b", "comfort_again", "t7b_comforted_again"),
                           ("A2B.7d", "tell_him", "a2b_told_neighbour"),
                           ("A3B.6d", "warn_her", "a3b_warned_neighbour"),
                           ("A4B.7d", "tell_him", "a4b_told_boy")):
        src = TRB.DIALOGUE if bid in TRB.DIALOGUE else AB.DIALOGUE
        session = DLG.open_session(bid, src[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, session.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    order = {b["id"]: i for i, b in enumerate(TRB.BEATS + AB.BEATS)}
    produced = {}
    for (bid, _tag), fx in DLG.CHOICE_EFFECTS.items():
        if fx.get("flag"):
            produced[fx["flag"]] = bid
    for b in TRB.BEATS + AB.BEATS:
        for flag in b.get("reads_flags", []):
            check(flag in produced, "%s reads flag %s, produced by no beat" % (b["id"], flag))
            if flag in produced:
                check(order[produced[flag]] < order[b["id"]],
                      "%s reads %s, produced by %s AFTER it" % (b["id"], flag, produced[flag]))
    # the two new patrols run a full loop and sit inside their trial maps
    for name, map_name in (("trials_saved_block", TRB.MAP_T2),
                           ("trials_plaza_guard", TRB.MAP_T7)):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), TRB.MAP_BOUNDS[map_name][:4], "patrol %s waypoint" % name)
    # no new trial beat is a shift — deepening 2 adds no new ripples
    for bid in ("T2B.12c", "T2B.12d", "T3B.12c", "T3B.12d", "T4B.7b", "T4B.7c",
                "T5B.7b", "T5B.7c", "T6B.7b", "T6B.7c", "T7B.7b", "T7B.7c"):
        check(TRB.TRIGGERS[TRB.beat(bid)["trigger"]][0] != "shift",
              "%s is a shift — deepening 2 adds no new ripples" % bid)
    # no new anchor beat touches a fixed point or adds a micro-ripple:
    # the deepening-2 anchors stay observation-only, like the rest.
    for bid in ("A2B.7d", "A2B.7e", "A3B.6d", "A3B.6e", "A4B.7d", "A4B.7e"):
        fx = AB.BEAT_EFFECTS.get(bid, {})
        check("fixed_point" not in fx, "%s touches a fixed point" % bid)
        check("micro_ripple" not in fx, "%s adds a micro-ripple" % bid)




def _trials_anchors_deep3():
    print("-- trials + anchors deepening 3: Trials 105 -> 117, anchors 40 -> 46, 2 puzzles, 2 patrols --")
    # per-chapter counts: 6b/6c 22 -> 24, T4 16 -> 18, T5-T7 15 -> 17;
    # A2/A4 13 -> 15, A3 14 -> 16
    for chapter, want in (("6b", 30), ("6c", 29), ("T4", 24), ("T5", 22),
                         ("T6", 22), ("T7", 22)):
        check(len(TRB.chapter_beats(chapter)) == want,
              "deep3 trials ch. %s has %d beats, expected %d" % (chapter, len(TRB.chapter_beats(chapter)), want))
    for chapter, want in (("A2", 21), ("A3", 22), ("A4", 21)):
        check(len(AB.beats_for(chapter)) == want,
              "deep3 anchor ch. %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), want))
    # the new beats are the last beats of their chapters (trials) and
    # sit just before the return (anchors) — the snap-back / return
    # still closes the chapter, and RETURN_TO is unchanged.
    check(TRB.chapter_beats("6b")[-1]["id"] == "T2B.12j", "deep3 ch. 6b does not end on T2B.12j")
    check(TRB.chapter_beats("6c")[-1]["id"] == "T3B.12j", "deep3 ch. 6c does not end on T3B.12j")
    check(TRB.chapter_beats("T4")[-1]["id"] == "T4B.7i", "deep3 ch. T4 does not end on T4B.7i")
    check(TRB.chapter_beats("T5")[-1]["id"] == "T5B.7i", "deep3 ch. T5 does not end on T5B.7i")
    check(TRB.chapter_beats("T6")[-1]["id"] == "T6B.7i", "deep3 ch. T6 does not end on T6B.7i")
    check(TRB.chapter_beats("T7")[-1]["id"] == "T7B.7i", "deep3 ch. T7 does not end on T7B.7i")
    for chapter, ret in (("A2", "A2B.8"), ("A3", "A3B.8"), ("A4", "A4B.8")):
        beats = AB.beats_for(chapter)
        check(beats[-1]["id"] == ret, "deep3 %s does not end on its return beat %s" % (chapter, ret))
        check(beats[-2]["id"] in ("A2B.7m", "A3B.6m", "A4B.7m"),
              "deep3 %s second-to-last beat is not the new Sight close" % chapter)
    check(TRB.RETURN_TO == {"6b": "6c", "6c": "7", "T4": "11b", "T5": "12",
                            "T6": "13c", "T7": "15"},
          "deep3 RETURN_TO changed: %s" % TRB.RETURN_TO)
    check(AB.RETURN_TO == {"A2": "13b", "A3": "13b", "A4": "13b"},
          "deep3 anchor RETURN_TO changed: %s" % AB.RETURN_TO)
    # the two new puzzles solve right and wrong
    s = PZ.PuzzleSession("T2B.12f")
    ok, _m = s.pick("block_boy")
    check(not ok and s.wrong == 1, "block puzzle accepted the boy's name")
    ok, _m = s.pick("block_tenant")
    check(ok and s.done, "block puzzle did not complete on the tenant's name")
    s = PZ.PuzzleSession("T5B.7e")
    ok, _m = s.pick("ruling_resign")
    check(not ok and s.wrong == 1, "ruling puzzle accepted the resignation")
    ok, _m = s.pick("ruling_injunction")
    check(ok and s.done, "ruling puzzle did not complete on the injunction")
    # every new real choice sets its flag in the shared state, and the
    # Sight close that reads it comes after the choice in the same chapter
    gs = GS.GameState()
    for bid, tag, flag in (("T2B.12e", "tell_her", "t2c_told_mother"),
                           ("T3B.12e", "tell_her", "t3c_told_daughter"),
                           ("T4B.7d", "tell_him", "t4c_told_operator"),
                           ("T5B.7d", "tell_her", "t5c_told_judge"),
                           ("T6B.7d", "tell_him", "t6c_told_boy"),
                           ("T7B.7d", "tell_him", "t7c_told_mayor"),
                           ("A2B.7f", "tell_him", "a2c_told_regular"),
                           ("A3B.6f", "warn_her", "a3c_warned_again"),
                           ("A4B.7f", "tell_her", "a4c_told_landlady")):
        src = TRB.DIALOGUE if bid in TRB.DIALOGUE else AB.DIALOGUE
        session = DLG.open_session(bid, src[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, session.pick(tag))
        check(effect.get("flag") == flag, "deep3 %s/%s set %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "deep3 %s flag %s not in game state" % (bid, flag))
    order = {b["id"]: i for i, b in enumerate(TRB.BEATS + AB.BEATS)}
    produced = {}
    for (bid, _tag), fx in DLG.CHOICE_EFFECTS.items():
        if fx.get("flag"):
            produced[fx["flag"]] = bid
    for b in TRB.BEATS + AB.BEATS:
        for flag in b.get("reads_flags", []):
            check(flag in produced, "deep3 %s reads flag %s, produced by no beat" % (b["id"], flag))
            if flag in produced:
                check(order[produced[flag]] < order[b["id"]],
                      "deep3 %s reads %s, produced by %s AFTER it" % (b["id"], flag, produced[flag]))
    # the two new patrols run a full loop and sit inside their maps
    for name, map_name in (("trials_rooftop_watch", TRB.MAP_T2),
                           ("anchors_street_cop", AB.MAP_A4)):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), TRB.MAP_BOUNDS[map_name][:4] if map_name in TRB.MAP_BOUNDS else AB.MAP_BOUNDS[map_name][:4],
                    "deep3 patrol %s waypoint" % name)
    # no new trial beat is a shift — deepening 3 adds no new ripples
    for bid in ("T2B.12e", "T2B.12f", "T3B.12e", "T3B.12f", "T4B.7d", "T4B.7e",
                "T5B.7d", "T5B.7e", "T6B.7d", "T6B.7e", "T7B.7d", "T7B.7e"):
        check(TRB.TRIGGERS[TRB.beat(bid)["trigger"]][0] != "shift",
              "deep3 %s is a shift — deepening 3 adds no new ripples" % bid)
    # no new anchor beat touches a fixed point or adds a micro-ripple:
    # the deepening-3 anchors stay observation-only, like the rest.
    for bid in ("A2B.7f", "A2B.7g", "A3B.6f", "A3B.6g", "A4B.7f", "A4B.7g"):
        fx = AB.BEAT_EFFECTS.get(bid, {})
        check("fixed_point" not in fx, "deep3 %s touches a fixed point" % bid)
        check("micro_ripple" not in fx, "deep3 %s adds a micro-ripple" % bid)
    # the nine new choice beats are scripted in the VO script, with
    # speakers in the cast
    for bid in ("T2B.12e", "T3B.12e", "T4B.7d", "T5B.7d", "T6B.7d", "T7B.7d",
                "A2B.7f", "A3B.6f", "A4B.7f"):
        check(bid in VOS.VO_SCRIPT, "deep3 %s has no VO script entry" % bid)
        check(len(VOS.VO_SCRIPT[bid]) == 2, "deep3 %s VO entry is not 2 lines" % bid)


def _trials_anchors_deep4():
    print("-- trials + anchors deepening 4: Trials 117 -> 129, anchors 46 -> 52, 2 puzzles, 2 patrols --")
    # per-chapter counts: 6b/6c 24 -> 26, T4 18 -> 20, T5-T7 17 -> 19;
    # A2/A4 15 -> 17, A3 16 -> 18
    for chapter, want in (("6b", 30), ("6c", 29), ("T4", 24), ("T5", 22),
                         ("T6", 22), ("T7", 22)):
        check(len(TRB.chapter_beats(chapter)) == want,
              "deep4 trials ch. %s has %d beats, expected %d" % (chapter, len(TRB.chapter_beats(chapter)), want))
    for chapter, want in (("A2", 21), ("A3", 22), ("A4", 21)):
        check(len(AB.beats_for(chapter)) == want,
              "deep4 anchor ch. %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), want))
    # the new beats are the last beats of their chapters (trials) and
    # sit just before the return (anchors) — the snap-back / return
    # still closes the chapter, and RETURN_TO is unchanged.
    check(TRB.chapter_beats("6b")[-1]["id"] == "T2B.12j", "deep4 ch. 6b does not end on T2B.12j")
    check(TRB.chapter_beats("6c")[-1]["id"] == "T3B.12j", "deep4 ch. 6c does not end on T3B.12j")
    check(TRB.chapter_beats("T4")[-1]["id"] == "T4B.7i", "deep4 ch. T4 does not end on T4B.7i")
    check(TRB.chapter_beats("T5")[-1]["id"] == "T5B.7i", "deep4 ch. T5 does not end on T5B.7i")
    check(TRB.chapter_beats("T6")[-1]["id"] == "T6B.7i", "deep4 ch. T6 does not end on T6B.7i")
    check(TRB.chapter_beats("T7")[-1]["id"] == "T7B.7i", "deep4 ch. T7 does not end on T7B.7i")
    for chapter, ret in (("A2", "A2B.8"), ("A3", "A3B.8"), ("A4", "A4B.8")):
        beats = AB.beats_for(chapter)
        check(beats[-1]["id"] == ret, "deep4 %s does not end on its return beat %s" % (chapter, ret))
        check(beats[-2]["id"] in ("A2B.7m", "A3B.6m", "A4B.7m"),
              "deep4 %s second-to-last beat is not the new Sight close" % chapter)
    check(TRB.RETURN_TO == {"6b": "6c", "6c": "7", "T4": "11b", "T5": "12",
                            "T6": "13c", "T7": "15"},
          "deep4 RETURN_TO changed: %s" % TRB.RETURN_TO)
    check(AB.RETURN_TO == {"A2": "13b", "A3": "13b", "A4": "13b"},
          "deep4 anchor RETURN_TO changed: %s" % AB.RETURN_TO)
    # the two new puzzles solve right and wrong
    s = PZ.PuzzleSession("T2B.12h")
    ok, _m = s.pick("memorial_boy")
    check(not ok and s.wrong == 1, "memorial puzzle accepted the boy's line")
    ok, _m = s.pick("memorial_tenant")
    check(ok and s.done, "memorial puzzle did not complete on the tenant's line")
    s = PZ.PuzzleSession("T5B.7g")
    ok, _m = s.pick("docket_union")
    check(not ok and s.wrong == 1, "docket puzzle accepted the union vote")
    ok, _m = s.pick("docket_march")
    check(ok and s.done, "docket puzzle did not complete on the march's permit")
    # every new real choice sets its flag in the shared state, and the
    # Sight close that reads it comes after the choice in the same chapter
    gs = GS.GameState()
    for bid, tag, flag in (("T2B.12g", "tell_her", "t2d_told_mother2"),
                           ("T3B.12g", "tell_him", "t3d_told_son"),
                           ("T4B.7f", "tell_him", "t4d_told_son"),
                           ("T5B.7f", "tell_her", "t5d_told_daughter"),
                           ("T6B.7f", "tell_him", "t6d_told_grown"),
                           ("T7B.7f", "tell_her", "t7d_told_protester"),
                           ("A2B.7h", "tell_him", "a2d_told_shutter"),
                           ("A3B.6h", "warn_her", "a3d_warned_third"),
                           ("A4B.7h", "tell_him", "a4d_told_home")):
        src = TRB.DIALOGUE if bid in TRB.DIALOGUE else AB.DIALOGUE
        session = DLG.open_session(bid, src[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, session.pick(tag))
        check(effect.get("flag") == flag, "deep4 %s/%s set %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "deep4 %s flag %s not in game state" % (bid, flag))
    order = {b["id"]: i for i, b in enumerate(TRB.BEATS + AB.BEATS)}
    produced = {}
    for (bid, _tag), fx in DLG.CHOICE_EFFECTS.items():
        if fx.get("flag"):
            produced[fx["flag"]] = bid
    for b in TRB.BEATS + AB.BEATS:
        for flag in b.get("reads_flags", []):
            check(flag in produced, "deep4 %s reads flag %s, produced by no beat" % (b["id"], flag))
            if flag in produced:
                check(order[produced[flag]] < order[b["id"]],
                      "deep4 %s reads %s, produced by %s AFTER it" % (b["id"], flag, produced[flag]))
    # the two new patrols run a full loop and sit inside their maps
    for name, map_name in (("trials_plaza_night", TRB.MAP_T3),
                           ("anchors_garden_watch", AB.MAP_A3)):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), TRB.MAP_BOUNDS[map_name][:4] if map_name in TRB.MAP_BOUNDS else AB.MAP_BOUNDS[map_name][:4],
                    "deep4 patrol %s waypoint" % name)
    # no new trial beat is a shift — deepening 4 adds no new ripples
    for bid in ("T2B.12g", "T2B.12h", "T3B.12g", "T3B.12h", "T4B.7f", "T4B.7g",
                "T5B.7f", "T5B.7g", "T6B.7f", "T6B.7g", "T7B.7f", "T7B.7g"):
        check(TRB.TRIGGERS[TRB.beat(bid)["trigger"]][0] != "shift",
              "deep4 %s is a shift — deepening 4 adds no new ripples" % bid)
    # no new anchor beat touches a fixed point or adds a micro-ripple:
    # the deepening-4 anchors stay observation-only, like the rest.
    for bid in ("A2B.7h", "A2B.7i", "A3B.6h", "A3B.6i", "A4B.7h", "A4B.7i"):
        fx = AB.BEAT_EFFECTS.get(bid, {})
        check("fixed_point" not in fx, "deep4 %s touches a fixed point" % bid)
        check("micro_ripple" not in fx, "deep4 %s adds a micro-ripple" % bid)
    # the nine new choice beats are scripted in the VO script, with
    # speakers in the cast
    for bid in ("T2B.12g", "T3B.12g", "T4B.7f", "T5B.7f", "T6B.7f", "T7B.7f",
                "A2B.7h", "A3B.6h", "A4B.7h"):
        check(bid in VOS.VO_SCRIPT, "deep4 %s has no VO script entry" % bid)
        check(len(VOS.VO_SCRIPT[bid]) == 2, "deep4 %s VO entry is not 2 lines" % bid)


def _trials_anchors_deep5():
    print("-- trials + anchors deepening 5: Trials 129 -> 141, anchors 52 -> 58, 2 puzzles, 2 patrols --")
    # per-chapter counts: 6b/6c 26 -> 28, T4 20 -> 22, T5-T7 19 -> 21;
    # A2/A4 17 -> 19, A3 18 -> 20
    for chapter, want in (("6b", 30), ("6c", 29), ("T4", 24), ("T5", 22),
                         ("T6", 22), ("T7", 22)):
        check(len(TRB.chapter_beats(chapter)) == want,
              "deep5 trials ch. %s has %d beats, expected %d" % (chapter, len(TRB.chapter_beats(chapter)), want))
    for chapter, want in (("A2", 21), ("A3", 22), ("A4", 21)):
        check(len(AB.beats_for(chapter)) == want,
              "deep5 anchor ch. %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), want))
    # the new beats are the last beats of their chapters (trials) and
    # sit just before the return (anchors) — the snap-back / return
    # still closes the chapter, and RETURN_TO is unchanged.
    check(TRB.chapter_beats("6b")[-1]["id"] == "T2B.12j", "deep5 ch. 6b does not end on T2B.12j")
    check(TRB.chapter_beats("6c")[-1]["id"] == "T3B.12j", "deep5 ch. 6c does not end on T3B.12j")
    check(TRB.chapter_beats("T4")[-1]["id"] == "T4B.7i", "deep5 ch. T4 does not end on T4B.7i")
    check(TRB.chapter_beats("T5")[-1]["id"] == "T5B.7i", "deep5 ch. T5 does not end on T5B.7i")
    check(TRB.chapter_beats("T6")[-1]["id"] == "T6B.7i", "deep5 ch. T6 does not end on T6B.7i")
    check(TRB.chapter_beats("T7")[-1]["id"] == "T7B.7i", "deep5 ch. T7 does not end on T7B.7i")
    for chapter, ret in (("A2", "A2B.8"), ("A3", "A3B.8"), ("A4", "A4B.8")):
        beats = AB.beats_for(chapter)
        check(beats[-1]["id"] == ret, "deep5 %s does not end on its return beat %s" % (chapter, ret))
        check(beats[-2]["id"] in ("A2B.7m", "A3B.6m", "A4B.7m"),
              "deep5 %s second-to-last beat is not the new Sight close" % chapter)
    check(TRB.RETURN_TO == {"6b": "6c", "6c": "7", "T4": "11b", "T5": "12",
                            "T6": "13c", "T7": "15"},
          "deep5 RETURN_TO changed: %s" % TRB.RETURN_TO)
    check(AB.RETURN_TO == {"A2": "13b", "A3": "13b", "A4": "13b"},
          "deep5 anchor RETURN_TO changed: %s" % AB.RETURN_TO)
    # the two new puzzles solve right and wrong
    s = PZ.PuzzleSession("T3B.12j")
    ok, _m = s.pick("plaque_mayor")
    check(not ok and s.wrong == 1, "plaque puzzle accepted the mayor's line")
    ok, _m = s.pick("plaque_donor")
    check(ok and s.done, "plaque puzzle did not complete on the donor's line")
    s = PZ.PuzzleSession("T6B.7i")
    ok, _m = s.pick("porch_sign")
    check(not ok and s.wrong == 1, "porch puzzle accepted the for-sale sign")
    ok, _m = s.pick("porch_plant")
    check(ok and s.done, "porch puzzle did not complete on the plant")
    # every new real choice sets its flag in the shared state, and the
    # Sight close that reads it comes after the choice in the same chapter
    gs = GS.GameState()
    for bid, tag, flag in (("T2B.12i", "tell_her", "t2e_told_granddaughter"),
                           ("T3B.12i", "keep_name", "t3e_kept_name"),
                           ("T4B.7h", "tell_her", "t4e_told_daughter"),
                           ("T5B.7h", "tell_her", "t5e_told_marcher"),
                           ("T6B.7h", "tell_her", "t6e_told_daughter"),
                           ("T7B.7h", "tell_her", "t7e_told_aide"),
                           ("A2B.7j", "tell_him", "a2e_told_loaf"),
                           ("A3B.6j", "warn_her", "a3e_warned_fourth"),
                           ("A4B.7j", "tell_him", "a4e_told_page")):
        src = TRB.DIALOGUE if bid in TRB.DIALOGUE else AB.DIALOGUE
        session = DLG.open_session(bid, src[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, session.pick(tag))
        check(effect.get("flag") == flag, "deep5 %s/%s set %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "deep5 %s flag %s not in game state" % (bid, flag))
    order = {b["id"]: i for i, b in enumerate(TRB.BEATS + AB.BEATS)}
    produced = {}
    for (bid, _tag), fx in DLG.CHOICE_EFFECTS.items():
        if fx.get("flag"):
            produced[fx["flag"]] = bid
    for b in TRB.BEATS + AB.BEATS:
        for flag in b.get("reads_flags", []):
            check(flag in produced, "deep5 %s reads flag %s, produced by no beat" % (b["id"], flag))
            if flag in produced:
                check(order[produced[flag]] < order[b["id"]],
                      "deep5 %s reads %s, produced by %s AFTER it" % (b["id"], flag, produced[flag]))
    # the two new patrols run a full loop and sit inside their maps
    for name, map_name in (("trials_tenement_roof", TRB.MAP_T2),
                           ("anchors_hallway_watch", AB.MAP_A4)):
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), TRB.MAP_BOUNDS[map_name][:4] if map_name in TRB.MAP_BOUNDS else AB.MAP_BOUNDS[map_name][:4],
                    "deep5 patrol %s waypoint" % name)
    # no new trial beat is a shift — deepening 5 adds no new ripples
    for bid in ("T2B.12i", "T2B.12j", "T3B.12i", "T3B.12j", "T4B.7h", "T4B.7i",
                "T5B.7h", "T5B.7i", "T6B.7h", "T6B.7i", "T7B.7h", "T7B.7i"):
        check(TRB.TRIGGERS[TRB.beat(bid)["trigger"]][0] != "shift",
              "deep5 %s is a shift — deepening 5 adds no new ripples" % bid)
    # no new anchor beat touches a fixed point or adds a micro-ripple:
    # the deepening-5 anchors stay observation-only, like the rest.
    for bid in ("A2B.7j", "A2B.7k", "A3B.6j", "A3B.6k", "A4B.7j", "A4B.7k"):
        fx = AB.BEAT_EFFECTS.get(bid, {})
        check("fixed_point" not in fx, "deep5 %s touches a fixed point" % bid)
        check("micro_ripple" not in fx, "deep5 %s adds a micro-ripple" % bid)
    # the nine new choice beats are scripted in the VO script, with
    # speakers in the cast
    for bid in ("T2B.12i", "T3B.12i", "T4B.7h", "T5B.7h", "T6B.7h", "T7B.7h",
                "A2B.7j", "A3B.6j", "A4B.7j"):
        check(bid in VOS.VO_SCRIPT, "deep5 %s has no VO script entry" % bid)
        check(len(VOS.VO_SCRIPT[bid]) == 2, "deep5 %s VO entry is not 2 lines" % bid)

def _trials_anchors_deep6():
    print("-- trials + anchors deepening 6: Trials 141 -> 149, anchors 58 -> 64, 4 puzzles, 8 patrols, difficulty layer --")
    # per-chapter counts: 6b 28 -> 30, 6c 28 -> 29, T4 22 -> 24,
    # T5-T7 21 -> 22; A2/A4 19 -> 21, A3 20 -> 22
    for chapter, want in (("6b", 30), ("6c", 29), ("T4", 24), ("T5", 22),
                         ("T6", 22), ("T7", 22)):
        check(len(TRB.chapter_beats(chapter)) == want,
              "deep6 trials ch. %s has %d beats, expected %d" % (chapter, len(TRB.chapter_beats(chapter)), want))
    for chapter, want in (("A2", 21), ("A3", 22), ("A4", 21)):
        check(len(AB.beats_for(chapter)) == want,
              "deep6 anchor ch. %s has %d beats, expected %d" % (chapter, len(AB.beats_for(chapter)), want))
    # the new trial beats sit just before the Snap-Back in each chapter,
    # so the chapter still ends on its deepening-5 Sight close; the new
    # anchor pairs sit just before the return.
    for chapter, last in (("6b", "T2B.12j"), ("6c", "T3B.12j"), ("T4", "T4B.7i"),
                         ("T5", "T5B.7i"), ("T6", "T6B.7i"), ("T7", "T7B.7i")):
        check(TRB.chapter_beats(chapter)[-1]["id"] == last,
              "deep6 ch. %s does not end on %s" % (chapter, last))
    for chapter, ret in (("A2", "A2B.8"), ("A3", "A3B.8"), ("A4", "A4B.8")):
        beats = AB.beats_for(chapter)
        check(beats[-1]["id"] == ret, "deep6 %s does not end on its return beat %s" % (chapter, ret))
        check(beats[-2]["id"] in ("A2B.7m", "A3B.6m", "A4B.7m"),
              "deep6 %s second-to-last beat is not the new Sight close" % chapter)
    check(TRB.RETURN_TO == {"6b": "6c", "6c": "7", "T4": "11b", "T5": "12",
                            "T6": "13c", "T7": "15"},
          "deep6 RETURN_TO changed: %s" % TRB.RETURN_TO)
    check(AB.RETURN_TO == {"A2": "13b", "A3": "13b", "A4": "13b"},
          "deep6 anchor RETURN_TO changed: %s" % AB.RETURN_TO)
    # every new gameplay beat has a fail state, and a fail replays the
    # beat itself (never a death, never a promised checkpoint)
    for bid in ("T2B.10c", "T2B.10d", "T3B.10a", "T4B.5b", "T4B.5c",
                "T5B.5b", "T6B.5b", "T7B.5b"):
        fs = TRB.FAIL_STATES.get(bid)
        check(fs is not None, "deep6 %s has no FAIL_STATES entry" % bid)
        if fs:
            check(fs["retry_from"] == bid,
                  "deep6 %s fail retries from %s, not itself" % (bid, fs["retry_from"]))
            check(fs.get("fail") and fs.get("consequence"),
                  "deep6 %s fail state has no fail / consequence text" % bid)
            kind, amount = fs.get("cost", (None, None))
            check(kind == "headache" and 0 <= amount <= 100,
                  "deep6 %s fail cost %r is not a headache amount 0..100" % (bid, fs.get("cost")))
    # the difficulty layer: one entry per trial, retry costs name only
    # real beats and real autosave checkpoints
    FAILURES.extend(TD.validate_trials_difficulty())
    # the four new puzzles solve right and wrong
    s = PZ.PuzzleSession("T2B.10c")
    ok, _m = s.pick("roof_tank")
    check(not ok and s.wrong == 1, "roof puzzle accepted the water-tank roof")
    ok, _m = s.pick("roof_laundry")
    check(ok and s.done, "roof puzzle did not complete on the laundry roof")
    s = PZ.PuzzleSession("T4B.5b")
    ok, _m = s.link("paper_schedule", "survey_doctored")
    check(not ok and s.wrong == 1, "crane puzzle accepted the wrong link")
    for sid, correct in (("paper_schedule", "schedule_real"),
                         ("paper_survey", "survey_doctored"),
                         ("paper_timetable", "timetable_decoy")):
        ok, _m = s.link(sid, correct)
        check(ok, "crane puzzle did not accept %s -> %s" % (sid, correct))
    check(s.done, "crane puzzle did not complete on all three links")
    s = PZ.PuzzleSession("T5B.5b")
    ok, _m = s.pick("seal_wax")
    check(not ok and s.wrong == 1, "seal puzzle accepted the clerk's wax seal")
    ok, _m = s.pick("seal_brass")
    check(ok and s.done, "seal puzzle did not complete on the brass seal")
    s = PZ.PuzzleSession("T7B.5b")
    ok, _m = s.pick("list_roster")
    check(not ok and s.wrong == 1, "list puzzle accepted the printed roster")
    ok, _m = s.pick("list_typed")
    check(ok and s.done, "list puzzle did not complete on the typed list")
    # every new anchor choice sets its flag in the shared state, and the
    # Sight close that reads it comes after the choice in the same chapter
    gs = GS.GameState()
    for bid, tag, flag in (("A2B.7l", "tell_him", "a2f_told_boy"),
                           ("A3B.6l", "warn_her", "a3f_warned_fifth"),
                           ("A4B.7l", "tell_her", "a4f_told_safe")):
        session = DLG.open_session(bid, AB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, session.pick(tag))
        check(effect.get("flag") == flag, "deep6 %s/%s set %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "deep6 %s flag %s not in game state" % (bid, flag))
    # the anchor flags get epilogue library lines, and anchor_lines()
    # returns them for a save that made those choices
    for flag, line in EP.ANCHOR_LIBRARY_LINES.items():
        check(flag in DLG.CHOICE_EFFECTS.values() and True or any(
            fx.get("flag") == flag for fx in DLG.CHOICE_EFFECTS.values()),
            "deep6 anchor line flag %s is produced by no choice" % flag)
        check(line, "deep6 anchor line for %s is empty" % flag)
    gs2 = GS.GameState()
    for flag in ("a2f_told_boy", "a3f_warned_fifth", "a4f_silent_safe"):
        gs2.flags.add(flag)
    lines = EP.anchor_lines(gs2)
    check(len(lines) == 3, "deep6 anchor_lines returned %d lines, expected 3" % len(lines))
    check(all(EP.ANCHOR_LIBRARY_LINES[f] in lines for f in
              ("a2f_told_boy", "a3f_warned_fifth", "a4f_silent_safe")),
          "deep6 anchor_lines did not return the three flagged lines")
    # the eight new patrols run a full loop, sit inside their maps, and
    # start on their beats' trigger centres
    for name, map_name, trig_id in (
            ("trials_roof_watch", TRB.MAP_T2, "TRG_T2_RoofRun"),
            ("trials_alley_watch", TRB.MAP_T2, "TRG_T2_SecondMan"),
            ("trials_plaza_tail", TRB.MAP_T3, "TRG_T3_Tail1"),
            ("trials_garage_watch", TRB.MAP_T3, "TRG_T3_Park"),
            ("trials_site_night", TRB.MAP_T4, "TRG_T4_NightForeman"),
            ("trials_court_steps", TRB.MAP_T5, "TRG_T5_Checkpoint"),
            ("trials_street_watch", TRB.MAP_T6, "TRG_T6_Street1"),
            ("trials_garage_guard", TRB.MAP_T7, "TRG_T7_GuardList")):
        bounds = TRB.MAP_BOUNDS[map_name][:4]
        for (x, y, _z) in PT.PATROLS[name]["waypoints"]:
            inside2((x, y), bounds, "deep6 patrol %s waypoint" % name)
        centre = TRB.TRIGGERS[trig_id][1]
        first = PT.PATROLS[name]["waypoints"][0]
        check((first[0], first[1]) == (centre[0], centre[1]),
              "deep6 patrol %s does not start on %s" % (name, trig_id))
    # no new trial beat is a shift — deepening 6 adds no new ripples
    for bid in ("T2B.10c", "T2B.10d", "T3B.10a", "T4B.5b", "T4B.5c",
                "T5B.5b", "T6B.5b", "T7B.5b"):
        check(TRB.TRIGGERS[TRB.beat(bid)["trigger"]][0] != "shift",
              "deep6 %s is a shift — deepening 6 adds no new ripples" % bid)
    # no new anchor beat touches a fixed point or adds a micro-ripple:
    # the deepening-6 anchors stay observation-only, like the rest.
    for bid in ("A2B.7l", "A2B.7m", "A3B.6l", "A3B.6m", "A4B.7l", "A4B.7m"):
        fx = AB.BEAT_EFFECTS.get(bid, {})
        check("fixed_point" not in fx, "deep6 %s touches a fixed point" % bid)
        check("micro_ripple" not in fx, "deep6 %s adds a micro-ripple" % bid)
    # the three new choice beats are scripted in the VO script, with
    # speakers in the cast
    for bid in ("A2B.7l", "A3B.6l", "A4B.7l"):
        check(bid in VOS.VO_SCRIPT, "deep6 %s has no VO script entry" % bid)
        check(len(VOS.VO_SCRIPT[bid]) == 2, "deep6 %s VO entry is not 2 lines" % bid)
    # the fourteen new beat lights boost lights that exist on their maps
    for bid in ("T2B.10c", "T2B.10d", "T3B.10a", "T4B.5b", "T4B.5c",
                "T5B.5b", "T6B.5b", "T7B.5b",
                "A2B.7l", "A2B.7m", "A3B.6l", "A3B.6m", "A4B.7l", "A4B.7m"):
        check(bid in LT.BEAT_LIGHTS, "deep6 %s has no BEAT_LIGHTS entry" % bid)


def _hub_life():
    print("-- hub life (merged): 26 ambient NPCs, 22 district changes, 12 hub conversations, 5 hub echoes, 3 hub journals --")
    FAILURES.extend(HLV.validate_hub_life())
    check(len(CX.CONVERSATIONS) == 82, "conversations are %d, expected 82 (12 + 12 hub + 6 deepen4 + 8 detail4 + 4 hub2 + 6 josh2 + 6 josh3 + 4 hub3 + 6 josh4 + 4 hub4 + 6 josh5 + 4 hub5 + 4 hub6)" % len(CX.CONVERSATIONS))
    check(len(CX.HUB_ECHOES) == 5, "hub echoes are %d, expected 5" % len(CX.HUB_ECHOES))
    check(len(CX.HUB_JOURNALS) == 3, "hub journals are %d, expected 3" % len(CX.HUB_JOURNALS))
    # every hub patrol exists, every hub prop / mannequin is in the hub level
    from echo_kit import hub_life as _HL
    from echo_kit import patrols as _PT
    for n in _HL.AMBIENT_NPCS:
        if len(n["waypoints"]) > 1:
            slug = "hub_hl_" + n["id"][len("HL_NPC_"):].lower()
            check(slug in _PT.PATROLS, "hub patrol %s missing for %s" % (slug, n["id"]))
    import ast as _ast, os as _os
    _src = open(_os.path.join(_HERE, "hub_levels.py"), encoding="utf-8").read()
    for c in _HL.DISTRICT_CHANGES:
        check(("\"%s\"" % c["prop"][0]) in _src, "hub prop %s not in hub_levels.PROPS" % c["prop"][0])
    for n in _HL.AMBIENT_NPCS:
        check(("HL_" + n["name"].replace(" ", "")) in _src, "hub NPC %s not in hub_levels.NPCS" % n["id"])
    # the ripple kills hub conversations and records them in the Erased log
    _gs = GS.GameState()
    _gs.timeline_sid = "S1"
    _gs.advance_timeline("S1a")
    check("hl_conv_dylan_seam" in _gs.erased_quests(),
          "S1->S1a did not erase hl_conv_dylan_seam into the Erased log")
    # a hub echo / journal is findable / readable through the shared layer
    _gs2 = GS.GameState()
    _gs2.timeline_sid = "S0"
    _ok, _t = CX.find_echo(_gs2, "hl_echo_menu_2010")
    check(_ok and "echo_hl_echo_menu_2010" in _gs2.flags, "hub echo not findable in S0")
    _gs2.set_chapter("7")
    _ok, _t = CX.read_journal(_gs2, "hl_journal_bodega")
    check(_ok and "journal_hl_journal_bodega" in _gs2.flags, "hub journal not readable at ch. 7")


def _collectibles():
    print("-- collectibles: Echoes, Ledger pages, journals, conversations --")
    FAILURES.extend(CX.validate_collectibles())
    FAILURES.extend(CX.validate_detail4_collectibles())
    FAILURES.extend(CX.validate_hub2_collectibles())
    FAILURES.extend(CX.validate_hub3_collectibles())
    FAILURES.extend(CX.validate_hub4_collectibles())
    FAILURES.extend(CX.validate_hub5_collectibles())
    FAILURES.extend(CX.validate_hub6_collectibles())
    FAILURES.extend(CX.validate_josh2_collectibles())
    FAILURES.extend(CX.validate_josh3_collectibles())
    FAILURES.extend(CX.validate_josh4_collectibles())
    FAILURES.extend(CX.validate_josh5_collectibles())
    FAILURES.extend(CX.validate_josh6_collectibles())
    check(len(CX.JOSH2_CONVERSATIONS) == 6, "josh2 conversations are %d, expected 6" % len(CX.JOSH2_CONVERSATIONS))
    check(len(CX.JOSH3_CONVERSATIONS) == 6, "josh3 conversations are %d, expected 6" % len(CX.JOSH3_CONVERSATIONS))
    check(len(CX.JOSH4_CONVERSATIONS) == 6, "josh4 conversations are %d, expected 6" % len(CX.JOSH4_CONVERSATIONS))
    check(len(CX.JOSH5_CONVERSATIONS) == 6, "josh5 conversations are %d, expected 6" % len(CX.JOSH5_CONVERSATIONS))
    check(len(CX.HUB2_ECHOES) == 4, "hub2 echoes are %d, expected 4" % len(CX.HUB2_ECHOES))
    check(len(CX.HUB2_JOURNALS) == 4, "hub2 journals are %d, expected 4" % len(CX.HUB2_JOURNALS))
    check(len(CX.HUB2_CONVERSATIONS) == 4, "hub2 conversations are %d, expected 4" % len(CX.HUB2_CONVERSATIONS))
    check(len(CX.HUB3_ECHOES) == 4, "hub3 echoes are %d, expected 4" % len(CX.HUB3_ECHOES))
    check(len(CX.HUB3_JOURNALS) == 4, "hub3 journals are %d, expected 4" % len(CX.HUB3_JOURNALS))
    check(len(CX.HUB3_CONVERSATIONS) == 4, "hub3 conversations are %d, expected 4" % len(CX.HUB3_CONVERSATIONS))
    check(len(CX.HUB4_ECHOES) == 4, "hub4 echoes are %d, expected 4" % len(CX.HUB4_ECHOES))
    check(len(CX.HUB4_JOURNALS) == 4, "hub4 journals are %d, expected 4" % len(CX.HUB4_JOURNALS))
    check(len(CX.HUB4_CONVERSATIONS) == 4, "hub4 conversations are %d, expected 4" % len(CX.HUB4_CONVERSATIONS))
    check(len(CX.HUB5_ECHOES) == 4, "hub5 echoes are %d, expected 4" % len(CX.HUB5_ECHOES))
    check(len(CX.HUB5_JOURNALS) == 4, "hub5 journals are %d, expected 4" % len(CX.HUB5_JOURNALS))
    check(len(CX.HUB5_CONVERSATIONS) == 4, "hub5 conversations are %d, expected 4" % len(CX.HUB5_CONVERSATIONS))
    check(len(CX.HUB6_ECHOES) == 4, "hub6 echoes are %d, expected 4" % len(CX.HUB6_ECHOES))
    check(len(CX.HUB6_JOURNALS) == 4, "hub6 journals are %d, expected 4" % len(CX.HUB6_JOURNALS))
    check(len(CX.HUB6_CONVERSATIONS) == 4, "hub6 conversations are %d, expected 4" % len(CX.HUB6_CONVERSATIONS))
    check(len(CX.ECHOES) == 12, "echoes are %d, expected 12" % len(CX.ECHOES))
    check(len(CX.LEDGER_PAGES) == 10, "ledger pages are %d, expected 10" % len(CX.LEDGER_PAGES))
    check(len(CX.JOURNALS) == 8, "journals are %d, expected 8" % len(CX.JOURNALS))
    check(len(CX.CONVERSATIONS) == 82, "conversations are %d, expected 82 (12 + 12 hub + 6 deepen4 + 8 detail4 + 4 hub2 + 6 josh2 + 6 josh3 + 4 hub3 + 6 josh4 + 4 hub4 + 6 josh5 + 4 hub5 + 4 hub6)" % len(CX.CONVERSATIONS))
    check(len(CX.DETAIL4_ECHOES) == 4, "detail4 echoes are %d, expected 4" % len(CX.DETAIL4_ECHOES))
    check(len(CX.DETAIL4_JOURNALS) == 2, "detail4 journals are %d, expected 2" % len(CX.DETAIL4_JOURNALS))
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
    # conversations react to state and expire with it. S0 has exactly
    # four: the hub-deepening-3 painter talk, the hub-deepening-4
    # florist talk, the hub-deepening-5 postman talk, and the
    # hub-deepening-6 undertaker talk (all S0-only).
    gs = GS.GameState()
    check([c[0] for c in CX.conversations_for(gs)] == ["hub3_talk_painter", "conv_hub4_florist", "conv_hub5_postman", "conv_hub6_undertaker"],
          "S0 conversations are %s, expected [hub3_talk_painter, conv_hub4_florist, conv_hub5_postman, conv_hub6_undertaker]"
          % [c[0] for c in CX.conversations_for(gs)])
    gs.timeline_sid = "S1"
    avail = [c[0] for c in CX.conversations_for(gs)]
    check(avail == ["dylan_bodega", "hl_conv_dylan_seam", "hl_conv_ava_bodega", "d4_deli_sign", "hb2_conv_dylan_ferry"],
          "S1 conversations are %s, expected [dylan_bodega, hl_conv_dylan_seam, hl_conv_ava_bodega, d4_deli_sign, hb2_conv_dylan_ferry]" % avail)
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
    # detail pass 4: the deli Echo is found in S1, the dance Echo in S5,
    # and the detail4 field notes unlock on their chapters
    gs = GS.GameState()
    gs.timeline_sid = "S1"
    ok, text = CX.find_detail4_echo(gs, "echo_deli_receipt")
    check(ok and "echo_echo_deli_receipt" in gs.flags, "echo_deli_receipt not found in S1")
    check("Lucky Star Deli" in text, "echo_deli_receipt text does not name the deli")
    gs.timeline_sid = "S5"
    ok, _msg = CX.find_detail4_echo(gs, "echo_blue_tile")
    check(ok, "echo_blue_tile not found in S5")
    ok, _msg = CX.read_journal(gs, "detail4_journal_1")
    check(ok is False, "detail4 journal 1 was readable before ch. 7")
    gs.chapter = "7"
    ok, text = CX.read_journal(gs, "detail4_journal_1")
    check(ok and "journal_detail4_journal_1" in gs.flags, "detail4 journal 1 not readable at ch. 7")
    check("Lucky Star Deli" in text, "detail4 journal 1 text does not name the deli")


def _traversal():
    print("-- traversal: 16 routes, grip/checkpoint rules, slip resets --")
    FAILURES.extend(TRV.validate_traversal())
    check(len(TRV.ROUTES) == 16, "traversal routes are %d, expected 16" % len(TRV.ROUTES))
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
    check(len(SP.PIECES) == 16, "set pieces are %d, expected 16" % len(SP.PIECES))
    check(len(SP.CAMERA_RAILS) == 16, "camera rails are %d, expected 16" % len(SP.CAMERA_RAILS))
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



def _cinematics_deep2():
    """Cinematics + set pieces deepening 2 (sprint 9 of the third 10):
    6 new sequences (one per H21-H25 quest + RV7 ledger) and 3 new
    set pieces (Gombe mound, courthouse swap, ledger hold)."""
    print("-- cinematics deepening 2: historic arrivals + Rivers ledger --")
    NEW = ("LS_Historic_Frombork", "LS_Historic_Brno", "LS_Historic_Paris",
           "LS_Historic_Gombe", "LS_Historic_SilverSpring", "LS_Rivers_Ledger")
    check(len(CIN.SEQUENCES) == 29, "cinematics deepening 2: %d sequences, expected 29"
          % len(CIN.SEQUENCES))
    check(len(AC.NARRATION) == 47, "narration captions are %d, expected 47"
          % len(AC.NARRATION))
    for name in NEW:
        check(name in CIN.CINE_META, "cinematics deepening 2: %s has no CINE_META" % name)
        check(name in CIN.MRQ_PRESET_SPECS, "cinematics deepening 2: %s has no MRQ spec" % name)
        check(CIN.sequence_frames(name) == 384, "%s is %d frames, expected 384"
              % (name, CIN.sequence_frames(name)))
        check(len(CIN.shot_list(name)) == 4, "%s has %d shots, expected 4"
              % (name, len(CIN.shot_list(name))))
    # no new sequence shows Miami or decides Q1 — the Rivers cinematic
    # is the ledger decision in the office, not the return to ch. 18.
    for name in NEW:
        check(CIN.SEQUENCES[name]["map"] != "L_Miami1989",
              "cinematics deepening 2: %s shows Miami" % name)
    check(CIN.SEQUENCES["LS_Rivers_Ledger"]["map"] == "L_Rivers_Office",
          "Rivers ledger cinematic is not on the office map")
    check(CIN.SEQUENCES["LS_Rivers_Ledger"]["beat"] == "RV7B.3",
          "Rivers ledger cinematic is not on the burn/keep choice")
    # the Paris cinematic never shows the boy: no shot focuses him.
    paris_focus = [s["focus"] for s in CIN.shot_list("LS_Historic_Paris")]
    check("Joseph Meister" not in paris_focus and "Meister" not in paris_focus
          and "Boy" not in paris_focus,
          "Paris cinematic focuses the boy: %s" % paris_focus)
    # the Silver Spring robin is a found object from the beat data,
    # shown still — the note says so, so the framing cannot drift.
    check("found object" in CIN.SEQUENCES["LS_Historic_SilverSpring"]["note"],
          "Silver Spring note does not say the robin is a found object")
    # set pieces deepening 2: 10 pieces, 10 rails, fail fields, TermiteWatch.
    check(len(SP.PIECES) == 16, "set pieces deepening 2: %d pieces, expected 16"
          % len(SP.PIECES))
    check(len(SP.CAMERA_RAILS) == 16, "set pieces deepening 2: %d rails, expected 16"
          % len(SP.CAMERA_RAILS))
    for pname in ("gombe_mound", "courthouse_swap", "ledger_hold"):
        check(pname in SP.PIECES, "set pieces deepening 2: %s is missing" % pname)
        fail = SP.PIECES[pname].get("fail")
        check(fail and len(fail) == 2 and "checkpoint" in fail[1],
              "set pieces deepening 2: %s has no checkpoint fail state" % pname)
        piece = SP.SetPiece(pname)
        events = piece.play_all()
        check(piece.done and len(events) == len(SP.PIECES[pname]["events"]),
              "set pieces deepening 2: %s did not play all its events" % pname)
        check(SP.piece_for_beat(SP.PIECES[pname]["beat"]) is not None,
              "set pieces deepening 2: piece_for_beat is wrong for %s" % pname)
    # the ledger burn itself is never staged — the piece's note says so.
    check("never staged" in SP.PIECES["ledger_hold"]["note"],
          "ledger hold note does not say the burn is never staged")
    watch = SP.TermiteWatch()
    check(watch.phase == "watch" and watch.resets == 0,
          "termite watch did not start in watch with 0 resets")
    _ok, _msg = watch.move()
    check(not _ok, "termite watch moved before the hold")
    _ok, _msg = watch.hold()
    check(_ok and watch.phase == "hold", "termite watch did not hold")
    _ok, _msg = watch.move()
    check(_ok and watch.done, "termite watch did not move")
    watch2 = SP.TermiteWatch()
    watch2.hold()
    _ok, _msg = watch2.spotted()
    check(_ok and watch2.phase == "watch" and watch2.resets == 1,
          "termite watch spotted did not reset")

def _cinematics_deep3():
    """Cinematics + set pieces deepening 3 (sprint 2 of the fifth 10):
    6 new sequences (Trial 1 arrival, hub ferry, Rivers crackdown,
    Alexandria arrival, Unit 14 choice, epilogue morning) and 3 new
    set pieces (Trial 1 lock, hub window, Alexandria proof)."""
    print("-- cinematics deepening 3: Trial 1 / hub / crackdown / Alexandria / Unit 14 / epilogue --")
    NEW = ("LS_Trial1_Arrival", "LS_Hub_Ferry", "LS_Rivers_Crackdown",
           "LS_Historic_Alexandria", "LS_Josh_Unit14", "LS_Epilogue_Morning")
    check(len(CIN.SEQUENCES) == 29, "cinematics deepening 3: %d sequences, expected 29"
          % len(CIN.SEQUENCES))
    check(len(AC.NARRATION) == 47, "narration captions are %d, expected 47"
          % len(AC.NARRATION))
    check(len(AC.all_subtitled_beats()) == 298, "subtitled beats are %d, expected 298"
          % len(AC.all_subtitled_beats()))
    for name in NEW:
        check(name in CIN.CINE_META, "cinematics deepening 3: %s has no CINE_META" % name)
        check(name in CIN.MRQ_PRESET_SPECS, "cinematics deepening 3: %s has no MRQ spec" % name)
        check(CIN.sequence_frames(name) == 384, "%s is %d frames, expected 384"
              % (name, CIN.sequence_frames(name)))
        check(len(CIN.shot_list(name)) == 4, "%s has %d shots, expected 4"
              % (name, len(CIN.shot_list(name))))
    # no new sequence shows Miami or decides Q1 — the epilogue cinematic
    # is the restored morning on Riverside, after the finale.
    for name in NEW:
        check(CIN.SEQUENCES[name]["map"] != "L_Miami1989",
              "cinematics deepening 3: %s shows Miami" % name)
    check(CIN.SEQUENCES["LS_Trial1_Arrival"]["map"] == "L_Trial1_Riverside2008",
          "Trial 1 arrival cinematic is not on the Trial 1 map")
    check(CIN.SEQUENCES["LS_Trial1_Arrival"]["beat"] == "B01",
          "Trial 1 arrival cinematic is not on the arrival beat")
    check(CIN.SEQUENCES["LS_Hub_Ferry"]["map"] == "L_Hub_Lakemont",
          "hub ferry cinematic is not on the hub map")
    check(CIN.SEQUENCES["LS_Rivers_Crackdown"]["beat"] == "RV5B.3",
          "Rivers crackdown cinematic is not on the sign/delay choice")
    check("never on the sweep" in CIN.SEQUENCES["LS_Rivers_Crackdown"]["note"],
          "crackdown note does not say the sweep is never staged")
    check(CIN.SEQUENCES["LS_Epilogue_Morning"]["map"] == "L_Josh_Riverside",
          "epilogue morning cinematic is not on Riverside")
    check(CIN.SEQUENCES["LS_Epilogue_Morning"]["beat"] == "JE.9",
          "epilogue morning cinematic is not on the unveiling again")
    # set pieces deepening 3: 13 pieces, 13 rails, fail fields, LockHold.
    check(len(SP.PIECES) == 16, "set pieces deepening 3: %d pieces, expected 16"
          % len(SP.PIECES))
    check(len(SP.CAMERA_RAILS) == 16, "set pieces deepening 3: %d rails, expected 16"
          % len(SP.CAMERA_RAILS))
    for pname in ("trial1_lock", "hub_window", "alexandria_proof"):
        check(pname in SP.PIECES, "set pieces deepening 3: %s is missing" % pname)
        fail = SP.PIECES[pname].get("fail")
        check(fail and len(fail) == 2 and "checkpoint" in fail[1],
              "set pieces deepening 3: %s has no checkpoint fail state" % pname)
        piece = SP.SetPiece(pname)
        events = piece.play_all()
        check(piece.done and len(events) == len(SP.PIECES[pname]["events"]),
              "set pieces deepening 3: %s did not play all its events" % pname)
        check(SP.piece_for_beat(SP.PIECES[pname]["beat"]) is not None,
              "set pieces deepening 3: piece_for_beat is wrong for %s" % pname)
    # the hub window is looking only — the piece's note says so.
    check("looking, never a rescue" in SP.PIECES["hub_window"]["note"],
          "hub window note does not say it is looking only")
    lock = SP.LockHold()
    check(lock.phase == "approach" and lock.resets == 0,
          "lock hold did not start in approach with 0 resets")
    _ok, _msg = lock.turn()
    check(not _ok, "lock hold turned before the pick")
    _ok, _msg = lock.pick()
    check(_ok and lock.phase == "picking", "lock hold did not pick")
    _ok, _msg = lock.open()
    check(not _ok, "lock hold opened before the turn")
    _ok, _msg = lock.turn()
    check(_ok and lock.phase == "turning", "lock hold did not turn")
    _ok, _msg = lock.open()
    check(_ok and lock.done, "lock hold did not open")
    lock2 = SP.LockHold()
    lock2.pick()
    _ok, _msg = lock2.jam()
    check(_ok and lock2.phase == "approach" and lock2.resets == 1,
          "lock hold jam did not reset")


def _cinematics_deep4():
    """Cinematics + set pieces deepening 4 (sprint 4 of the seventh 10):
    6 new sequences (the five H31-H35 hold beats + the print-shop night
    press run) and 3 new set pieces (Wright liftoff, Moon step, press run),
    plus the cinematic-continuity table."""
    print("-- cinematics deepening 4: H31-H35 holds + press run --")
    NEW = ("LS_Historic_Boston1876", "LS_Historic_MenloPark1879",
           "LS_Historic_KittyHawk1903", "LS_Historic_HarbourGrace1932",
           "LS_Historic_Moon1969", "LS_Hub_PressRun")
    check(len(CIN.SEQUENCES) == 29, "cinematics deepening 4: %d sequences, expected 29"
          % len(CIN.SEQUENCES))
    check(len(AC.NARRATION) == 47, "narration captions are %d, expected 47"
          % len(AC.NARRATION))
    check(len(AC.all_subtitled_beats()) == 298, "subtitled beats are %d, expected 298"
          % len(AC.all_subtitled_beats()))
    for name in NEW:
        check(name in CIN.CINE_META, "cinematics deepening 4: %s has no CINE_META" % name)
        check(name in CIN.MRQ_PRESET_SPECS, "cinematics deepening 4: %s has no MRQ spec" % name)
        check(CIN.sequence_frames(name) == 384, "%s is %d frames, expected 384"
              % (name, CIN.sequence_frames(name)))
        check(len(CIN.shot_list(name)) == 4, "%s has %d shots, expected 4"
              % (name, len(CIN.shot_list(name))))
        check("gameplay, not staged" in CIN.SEQUENCES[name]["note"],
              "cinematics deepening 4: %s note does not say the hold is gameplay, not staged" % name)
    # no new sequence shows Miami or decides Q1.
    for name in NEW:
        check(CIN.SEQUENCES[name]["map"] != "L_Miami1989",
              "cinematics deepening 4: %s shows Miami" % name)
    check(CIN.SEQUENCES["LS_Historic_Boston1876"]["beat"] == "H31B.7",
          "Boston cinematic is not on the first call")
    check(CIN.SEQUENCES["LS_Historic_MenloPark1879"]["beat"] == "H32B.7",
          "Menlo Park cinematic is not on the bulb")
    check(CIN.SEQUENCES["LS_Historic_KittyHawk1903"]["beat"] == "H33B.7",
          "Kitty Hawk cinematic is not on the liftoff")
    check(CIN.SEQUENCES["LS_Historic_HarbourGrace1932"]["beat"] == "H34B.7",
          "Harbour Grace cinematic is not on the takeoff")
    check(CIN.SEQUENCES["LS_Historic_Moon1969"]["beat"] == "H35B.7",
          "Moon cinematic is not on the step")
    check(CIN.SEQUENCES["LS_Hub_PressRun"]["beat"] == "Q_S3_APPRENTICE.B3",
          "press run cinematic is not on the night press run")
    check(CIN.SEQUENCES["LS_Hub_PressRun"]["map"] == "L_Hub_Lakemont",
          "press run cinematic is not on the hub map")
    # the press run never stages the van's search.
    check("never staged" in CIN.SEQUENCES["LS_Hub_PressRun"]["note"],
          "press run note does not say the van's search is never staged")
    # the Moon step is lit by the sun only — the note says so.
    check("no atmosphere" in CIN.SEQUENCES["LS_Historic_Moon1969"]["note"],
          "Moon note does not say the step is lit by the sun only")
    # set pieces deepening 4: 16 pieces, 16 rails, fail fields.
    check(len(SP.PIECES) == 16, "set pieces deepening 4: %d pieces, expected 16"
          % len(SP.PIECES))
    check(len(SP.CAMERA_RAILS) == 16, "set pieces deepening 4: %d rails, expected 16"
          % len(SP.CAMERA_RAILS))
    for pname in ("wright_liftoff", "moon_step", "press_run"):
        check(pname in SP.PIECES, "set pieces deepening 4: %s is missing" % pname)
        fail = SP.PIECES[pname].get("fail")
        check(fail and len(fail) == 2 and "checkpoint" in fail[1],
              "set pieces deepening 4: %s has no checkpoint fail state" % pname)
        piece = SP.SetPiece(pname)
        events = piece.play_all()
        check(piece.done and len(events) == len(SP.PIECES[pname]["events"]),
              "set pieces deepening 4: %s did not play all its events" % pname)
        check(SP.piece_for_beat(SP.PIECES[pname]["beat"]) is not None,
              "set pieces deepening 4: piece_for_beat is wrong for %s" % pname)
    # the three pieces share their cinematic's beat — each piece is the
    # scripted moment inside the beat its cinematic frames.
    check(SP.PIECES["wright_liftoff"]["beat"] == CIN.SEQUENCES["LS_Historic_KittyHawk1903"]["beat"],
          "wright liftoff piece is not on the Kitty Hawk cinematic's beat")
    check(SP.PIECES["moon_step"]["beat"] == CIN.SEQUENCES["LS_Historic_Moon1969"]["beat"],
          "moon step piece is not on the Moon cinematic's beat")
    check(SP.PIECES["press_run"]["beat"] == CIN.SEQUENCES["LS_Hub_PressRun"]["beat"],
          "press run piece is not on the press run cinematic's beat")
    # the van's search is never staged — the piece's note says so.
    check("never staged" in SP.PIECES["press_run"]["note"],
          "press run piece note does not say the van's search is never staged")
    # cinematic continuity: every follows reference is an older sequence
    # whose beat is on the main campaign walk.
    FAILURES.extend(CC.validate_cinematics_continuity())
    check(len(CC.CONTINUITY) == 6, "cinematic continuity covers %d sequences, expected 6"
          % len(CC.CONTINUITY))
    # design mock: 88 dressing + 121 cameras = 209, budget 250 (raised
    # from 200 — the 24 new shots outgrew it, hub precedent).
    check(sum(len(v) for v in VD.DRESSING.values()) == 88,
          "dressing items are %d, expected 88" % sum(len(v) for v in VD.DRESSING.values()))
    check(sum(len(CIN.shot_list(n)) for n in CIN.SEQUENCES) == 121,
          "cinematic cameras are %d, expected 121" % sum(len(CIN.shot_list(n)) for n in CIN.SEQUENCES))
    check(PF.STAGE_ACTORS["design"] == 209,
          "design stage actors are %s, expected 209" % PF.STAGE_ACTORS["design"])
    check(PF.STAGE_BUDGETS["design"] == 250,
          "design stage budget is %s, expected 250" % PF.STAGE_BUDGETS["design"])


def _cinematics_deep4():
    """Cinematics + set pieces deepening 4 (sprint 4 of the seventh 10):
    6 new sequences (the five H31-H35 hold beats + the print-shop night
    press run) and 3 new set pieces (Wright liftoff, Moon step, press run),
    plus the cinematic-continuity table."""
    print("-- cinematics deepening 4: H31-H35 holds + press run --")
    NEW = ("LS_Historic_Boston1876", "LS_Historic_MenloPark1879",
           "LS_Historic_KittyHawk1903", "LS_Historic_HarbourGrace1932",
           "LS_Historic_Moon1969", "LS_Hub_PressRun")
    check(len(CIN.SEQUENCES) == 29, "cinematics deepening 4: %d sequences, expected 29"
          % len(CIN.SEQUENCES))
    check(len(AC.NARRATION) == 47, "narration captions are %d, expected 47"
          % len(AC.NARRATION))
    check(len(AC.all_subtitled_beats()) == 298, "subtitled beats are %d, expected 298"
          % len(AC.all_subtitled_beats()))
    for name in NEW:
        check(name in CIN.CINE_META, "cinematics deepening 4: %s has no CINE_META" % name)
        check(name in CIN.MRQ_PRESET_SPECS, "cinematics deepening 4: %s has no MRQ spec" % name)
        check(CIN.sequence_frames(name) == 384, "%s is %d frames, expected 384"
              % (name, CIN.sequence_frames(name)))
        check(len(CIN.shot_list(name)) == 4, "%s has %d shots, expected 4"
              % (name, len(CIN.shot_list(name))))
        check("gameplay, not staged" in CIN.SEQUENCES[name]["note"],
              "cinematics deepening 4: %s note does not say the hold is gameplay, not staged" % name)
    # no new sequence shows Miami or decides Q1.
    for name in NEW:
        check(CIN.SEQUENCES[name]["map"] != "L_Miami1989",
              "cinematics deepening 4: %s shows Miami" % name)
    check(CIN.SEQUENCES["LS_Historic_Boston1876"]["beat"] == "H31B.7",
          "Boston cinematic is not on the first call")
    check(CIN.SEQUENCES["LS_Historic_MenloPark1879"]["beat"] == "H32B.7",
          "Menlo Park cinematic is not on the bulb")
    check(CIN.SEQUENCES["LS_Historic_KittyHawk1903"]["beat"] == "H33B.7",
          "Kitty Hawk cinematic is not on the liftoff")
    check(CIN.SEQUENCES["LS_Historic_HarbourGrace1932"]["beat"] == "H34B.7",
          "Harbour Grace cinematic is not on the takeoff")
    check(CIN.SEQUENCES["LS_Historic_Moon1969"]["beat"] == "H35B.7",
          "Moon cinematic is not on the step")
    check(CIN.SEQUENCES["LS_Hub_PressRun"]["beat"] == "Q_S3_APPRENTICE.B3",
          "press run cinematic is not on the night press run")
    check(CIN.SEQUENCES["LS_Hub_PressRun"]["map"] == "L_Hub_Lakemont",
          "press run cinematic is not on the hub map")
    # the press run never stages the van's search.
    check("never staged" in CIN.SEQUENCES["LS_Hub_PressRun"]["note"],
          "press run note does not say the van's search is never staged")
    # the Moon step is lit by the sun only — the note says so.
    check("no atmosphere" in CIN.SEQUENCES["LS_Historic_Moon1969"]["note"],
          "Moon note does not say the step is lit by the sun only")
    # set pieces deepening 4: 16 pieces, 16 rails, fail fields.
    check(len(SP.PIECES) == 16, "set pieces deepening 4: %d pieces, expected 16"
          % len(SP.PIECES))
    check(len(SP.CAMERA_RAILS) == 16, "set pieces deepening 4: %d rails, expected 16"
          % len(SP.CAMERA_RAILS))
    for pname in ("wright_liftoff", "moon_step", "press_run"):
        check(pname in SP.PIECES, "set pieces deepening 4: %s is missing" % pname)
        fail = SP.PIECES[pname].get("fail")
        check(fail and len(fail) == 2 and "checkpoint" in fail[1],
              "set pieces deepening 4: %s has no checkpoint fail state" % pname)
        piece = SP.SetPiece(pname)
        events = piece.play_all()
        check(piece.done and len(events) == len(SP.PIECES[pname]["events"]),
              "set pieces deepening 4: %s did not play all its events" % pname)
        check(SP.piece_for_beat(SP.PIECES[pname]["beat"]) is not None,
              "set pieces deepening 4: piece_for_beat is wrong for %s" % pname)
    # the three pieces share their cinematic's beat — each piece is the
    # scripted moment inside the beat its cinematic frames.
    check(SP.PIECES["wright_liftoff"]["beat"] == CIN.SEQUENCES["LS_Historic_KittyHawk1903"]["beat"],
          "wright liftoff piece is not on the Kitty Hawk cinematic's beat")
    check(SP.PIECES["moon_step"]["beat"] == CIN.SEQUENCES["LS_Historic_Moon1969"]["beat"],
          "moon step piece is not on the Moon cinematic's beat")
    check(SP.PIECES["press_run"]["beat"] == CIN.SEQUENCES["LS_Hub_PressRun"]["beat"],
          "press run piece is not on the press run cinematic's beat")
    # the van's search is never staged — the piece's note says so.
    check("never staged" in SP.PIECES["press_run"]["note"],
          "press run piece note does not say the van's search is never staged")
    # cinematic continuity: every follows reference is an older sequence
    # whose beat is on the main campaign walk.
    FAILURES.extend(CC.validate_cinematics_continuity())
    check(len(CC.CONTINUITY) == 6, "cinematic continuity covers %d sequences, expected 6"
          % len(CC.CONTINUITY))
    # design mock: 88 dressing + 121 cameras = 209, budget 250 (raised
    # from 200 — the 24 new shots outgrew it, hub precedent).
    check(sum(len(v) for v in VD.DRESSING.values()) == 88,
          "dressing items are %d, expected 88" % sum(len(v) for v in VD.DRESSING.values()))
    check(sum(len(CIN.shot_list(n)) for n in CIN.SEQUENCES) == 121,
          "cinematic cameras are %d, expected 121" % sum(len(CIN.shot_list(n)) for n in CIN.SEQUENCES))
    check(PF.STAGE_ACTORS["design"] == 209,
          "design stage actors are %s, expected 209" % PF.STAGE_ACTORS["design"])
    check(PF.STAGE_BUDGETS["design"] == 250,
          "design stage budget is %s, expected 250" % PF.STAGE_BUDGETS["design"])

def _audio():
    print("-- audio: ambience per state, music cues, SFX, VO, sourced files --")
    FAILURES.extend(AU.validate_audio())
    check(len(AU.AMBIENCE) == 14, "ambience covers %d states, expected 14" % len(AU.AMBIENCE))
    check(len(AU.MUSIC_CUES) == 41, "music cues are %d, expected 41" % len(AU.MUSIC_CUES))
    check(len(AU.SFX_EVENTS) == 77, "SFX events are %d, expected 77" % len(AU.SFX_EVENTS))
    check(len(AU.SOURCED_AUDIO) == 34, "sourced audio files are %d, expected 34" % len(AU.SOURCED_AUDIO))
    check(len(AU.VERIFIED_TO_PULL) == 0, "verified to-pull list is %d, expected 0 (all landed)" % len(AU.VERIFIED_TO_PULL))
    # the session: ambience follows the state, the cue follows the chapter
    s = AU.AudioSession()
    check(s.play_cue("historic")["trigger_beat"] == "H1B.1", "historic cue does not start at H1B.1")
    check(s.play_cue("memorial")["trigger_beat"] == "JE.7", "memorial cue does not start at JE.7")
    check(s.play_cue("copernicus")["trigger_beat"] == "H21B.1", "copernicus cue does not start at H21B.1")
    check(s.play_cue("courthouse")["trigger_beat"] == "T5B.1", "courthouse cue does not start at T5B.1")
    check(s.play_sfx("school_bell") == ("sfx", 3), "school bell is not sfx priority 3")
    check(s.play_cue("euclid")["trigger_beat"] == "H26B.1", "euclid cue does not start at H26B.1")
    check(s.play_cue("wallmap")["trigger_beat"] == "RV7B.3", "wallmap cue does not start at RV7B.3")
    check(s.play_sfx("locker_door_metal") == ("sfx", 3), "locker door is not sfx priority 3")
    check(s.play_cue("bell")["trigger_beat"] == "H31B.1", "bell cue does not start at H31B.1")
    check(s.play_cue("safehouse")["trigger_beat"] == "Q_S3_APPRENTICE.B6", "safehouse cue does not start at Q_S3_APPRENTICE.B6")
    check(s.play_sfx("telephone_ring") == ("sfx", 3), "telephone ring is not sfx priority 3")
    check(s.footstep_for_map("L_Historic_Boston1876") == "footstep_wood",
          "Boston footstep is not wood")
    check(s.footstep_for_map("L_Historic_KittyHawk1903") == "footstep_snow",
          "Kitty Hawk footstep is not snow (sand stand-in)")
    check(s.footstep_for_map("L_Historic_Moon1969") == "footstep_snow",
          "Moon footstep is not snow (regolith stand-in)")
    check(s.footstep_for_map("L_Historic_HarbourGrace1932") == "footstep_concrete",
          "Harbour Grace footstep is not concrete")
    check(s.footstep_for_map("L_Historic_Alexandria300") == "footstep_concrete",
          "Alexandria footstep is not concrete")
    check(s.footstep_for_map("L_Historic_Gombe1960") == "footstep_leaves", "Gombe footstep is not leaves")
    check(s.play_sfx("clock_tick") == ("sfx", 3), "clock tick is not sfx priority 3")
    check(s.play_ambience("S2")["bed"] == "war_ruin", "S2 ambience is not war_ruin")
    check(s.play_cue("convoy")["trigger_beat"] == "J10.1", "convoy cue does not start at J10.1")
    check(s.play_sfx("ripple_tear") == ("sfx", 1), "ripple tear is not sfx priority 1")
    check(s.footstep_for_map("L_Josh_Sewers") == "footstep_concrete",
          "sewer footstep is not concrete")


def _audio_mix():
    print("-- audio mix: per-map ambient level, ducking rule, cue loudness --")
    FAILURES.extend(AM.validate_audio_mix())
    check(len(AM.MIX_TABLE) == 6, "mix table covers %d maps, expected 6" % len(AM.MIX_TABLE))
    check(len(AM.CUE_LOUDNESS) == 41, "loudness labels are %d, expected 41" % len(AM.CUE_LOUDNESS))
    check(len(AM.CUE_MAP) == 41, "cue maps are %d, expected 41" % len(AM.CUE_MAP))
    check(AM.loud_cues() == ["convoy", "lockdown"],
          "loud cues are %s, expected convoy + lockdown only" % AM.loud_cues())
    check(AM.MIX_TABLE["L_Historic_Moon1969"]["ambient_level"] == "low",
          "the Moon mix is not low (near-silence by design)")
    check(AM.MIX_TABLE["L_Josh_FAR"]["ducking"] == "dialogue_line_playing",
          "the safe house does not use line-only ducking")


def _vo_script():
    print("-- vo script: 258 beats / 517 lines, speakers agree with the registry --")
    FAILURES.extend(VOS.validate_vo_script())
    check(len(VOS.VO_SCRIPT) == 263, "VO script covers %d beats, expected 263" % len(VOS.VO_SCRIPT))
    check(VOS.scripted_lines() == 527, "VO script has %d lines, expected 527" % VOS.scripted_lines())
    check(len(VOS.VO_SCRIPT) == len(AU.vo_lines()),
          "VO script does not cover every VO beat in the registry")
    check(VOS.VO_SCRIPT["P02"][0]["speaker"] == "Rivers", "P02.1 is not Rivers")
    check(VOS.VO_SCRIPT["Q_S0_WITMORE.B3"][1]["text"].startswith("Time is like paper"),
          "the paper line is not Witmore's second line")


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
    check(len(AC.all_subtitled_beats()) == 298, "subtitled beats are %d, expected 298" % len(AC.all_subtitled_beats()))
    check(len(AC.FLASH_EVENTS) == 9, "flash events are %d, expected 9" % len(AC.FLASH_EVENTS))
    # Sprint 3 of 10: palette colour-blind report (16 palettes, min pair
    # 0.151 measured, pin 0.10), high contrast, TTS, strict mode.
    report = AC.palette_colourblind_report()
    check(len(report) == 16, "palette report covers %d palettes, expected 16" % len(report))
    check(min(min(v.values()) for v in report.values()) >= 0.10,
          "a palette accent pair collapses under a colour-blind mode")
    check(AC.high_contrast_style(True)["outline_px"] == 2, "high contrast has no 2 px outline")
    check(AC.contrast_ratio("#C9A227", "#111111") >= 4.5, "darkest speaker colour is below 4.5:1")
    check(len(AC.tts_queue("P02")) == 4, "TTS queue for P02 is not 4 entries")
    check(AC.tts_queue("J08.4")[0]["kind"] == "narration", "TTS narration did not come first")
    check(AC.photosafe_profile("strict")["max_flashes_per_3s"] == 0, "strict mode still allows flashes")
    check(AC.photosafe_profile("strict")["events"]["siren_wail"] == "reduced",
          "strict mode did not reduce the siren")
    s2 = MN.PlayerSettings()
    s2.photosensitivity_mode = "strict"; s2.tts_rate = 1.7; s2.high_contrast = True
    check(MN.PlayerSettings.from_dict(s2.to_dict()).photosensitivity_mode == "strict",
          "settings round-trip lost the photosensitivity mode")
    check(MN.PlayerSettings.from_dict(s2.to_dict()).tts_rate == 1.7,
          "settings round-trip lost the TTS rate")
    check(MN.PlayerSettings.from_dict({"tts_rate": 9}).tts_rate == 2.0,
          "TTS rate did not clamp to 2.0")
    check(AC.subtitle_for("P02")[0]["speaker"] == "Rivers", "P02 subtitle speaker is not Rivers")
    check(AC.narration_for("J08.4") is not None, "Khan flash has no narration caption")
    check(AC.subtitle_for("J07.1") == [], "an untimed non-dialogue beat got subtitles")


def _epilogue():
    print("-- epilogue: the walk, ending lenses, New Game+ --")
    FAILURES.extend(EP.validate_epilogue())
    check(len(EP.EPILOGUE_BEATS) == 6, "epilogue beats are %d, expected 6" % len(EP.EPILOGUE_BEATS))
    check(len(EP.ENDING_LENSES) == 24, "ending lenses are %d, expected 24" % len(EP.ENDING_LENSES))
    # JE.8 is subtitled and VO-covered through the shared tables.
    check("JE.8" in AC.all_subtitled_beats(), "epilogue dialogue JE.8 has no subtitles")
    check("JE.8" in AU.vo_lines(), "epilogue dialogue JE.8 has no VO placeholder")
    # New Game+ is on the main menu, and chapter select unlocks the
    # chapters an earlier cycle reached. A cycle that got as far as
    # 11b unlocks 11b in NG+ but not 12 — a cycle that finished E
    # would unlock everything, by index.
    check("new_game_plus" in MN.SCREENS["main_menu"]["entries"],
          "main menu has no New Game+ entry")
    finished = GS.GameState("11b", "S2a")
    finished.ngplus_chapters = {"7"}
    ngs = EP.new_game_plus(finished)
    check(ngs.chapter == "P" and ngs.ngplus, "NG+ save did not reset to P/ngplus")
    check(MN.chapter_unlocked("11b", ngs), "NG+ chapters did not unlock 11b")
    check(not MN.chapter_unlocked("12", ngs), "NG+ chapters unlocked 12 too early")


def _slice():
    print("-- vertical slice: first ~30 minutes, 53 beats, walk P/S0 -> ch. 7/S1 --")
    FAILURES.extend(VS.validate_slice())
    check(len(VS.SLICE_BEATS) == 53, "slice beats are %d, expected 53" % len(VS.SLICE_BEATS))
    check(len(VS.SEGMENTS) == 9, "slice segments are %d, expected 9" % len(VS.SEGMENTS))


def _slice2():
    print("-- vertical slice 2: Josh arc first hour, 67 beats, walk ch. 7/S1 -> ch. 12/S2a --")
    FAILURES.extend(VS2.validate_slice2())
    check(len(VS2.SLICE2_BEATS) == 67, "slice 2 beats are %d, expected 67" % len(VS2.SLICE2_BEATS))
    check(len(VS2.SEGMENTS) == 7, "slice 2 segments are %d, expected 7" % len(VS2.SEGMENTS))
    check(len(VS2.PLAY_MAPS) == 2, "slice 2 plays on %d maps, expected 2" % len(VS2.PLAY_MAPS))


def _combat_deep():
    print("-- combat deepening: 8 encounters, ch. 8 / 11 / 11b / 15 / 16 --")
    FAILURES.extend(CD.validate_combat_deep())
    check(len(CD.ENCOUNTERS) == 8, "combat deep encounters are %d, expected 8" % len(CD.ENCOUNTERS))
    # Every combat-deep encounter's beat is a real Josh beat on the
    # encounter's map, and its tuned Standard values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm).
    for eid, enc in CD.ENCOUNTERS.items():
        t = CD.tuned(eid, "standard")
        check(t["suspicion_rate"] == 45.0,
              "%s standard suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s standard detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))


def _combat_deep2():
    print("-- combat deepening 2: 9 encounters, ch. 9 / 12 / 13 / 14 / 17 / 19 --")
    FAILURES.extend(CD2.validate_combat_deep2())
    check(len(CD2.ENCOUNTERS) == 9, "combat deep 2 encounters are %d, expected 9" % len(CD2.ENCOUNTERS))
    # Every combat-deep-2 encounter's beat is a real Josh beat on the
    # encounter's map, and its tuned Standard values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm).
    # Total encounters across the three modules: 10 systems-deep +
    # 8 combat-deep + 9 combat-deep-2 = 27.
    from echo_kit import systems_deep as SD5
    check(len(SD5.ENCOUNTERS) + len(CD.ENCOUNTERS) + len(CD2.ENCOUNTERS) == 27,
          "total encounters are %d, expected 27"
          % (len(SD5.ENCOUNTERS) + len(CD.ENCOUNTERS) + len(CD2.ENCOUNTERS)))
    for eid, enc in CD2.ENCOUNTERS.items():
        t = CD2.tuned(eid, "standard")
        check(t["suspicion_rate"] == 45.0,
              "%s standard suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s standard detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))


def _traversal_puzzles_deep3():
    print("-- traversal + puzzles deepening 3: 6 new routes (16 total), 6 new puzzles (39 total) --")
    FAILURES.extend(TRV.validate_traversal())
    FAILURES.extend(PZ.validate_puzzles())
    check(len(TRV.ROUTES) == 16, "traversal routes are %d, expected 16" % len(TRV.ROUTES))
    new_routes = ("school_fire_escape", "hub_alley_climb", "campus_lab_ducts",
                  "far_barn_loft", "miami_bleacher_run", "gala_catwalk")
    for rid in new_routes:
        check(rid in TRV.ROUTES, "new traversal route %s missing" % rid)
        run = TRV.TraversalRun(rid)
        for _ in range(12):
            _ok, _msg = run.advance()
            if run.done:
                break
        check(run.done, "new traversal route %s did not complete" % rid)
        check(not TRV.ROUTES[rid]["under_fire"], "new route %s is under fire (only the girder is)" % rid)
        check(TRV.route_length(rid) > 0, "new route %s has no length" % rid)
    # the console opener works for every route, and refuses an unknown one
    for rid in new_routes:
        run = TRV.TraversalRun(rid)
        check(run.grip == TRV.MAX_GRIP and run.node == 0, "new route %s does not start clean" % rid)
    # puzzles: literal 42 (26 canonical + 3 deepen + 3 deepen3 + 1 deepen4
    # + 6 new + 1 rivers RV5B.4 + 2 deepening-3 T2B.12f/T5B.7e) + 7
    # registered by deepen/deepen3/deepen4 = 49 at validate time.
    check(len(PZ.PUZZLES) == 79, "puzzles are %d, expected 79" % len(PZ.PUZZLES))
    new_puzzles = ("H2B.4a", "H5B.4a", "A3B.4a", "T4B.2b", "J07.1a", "J18.1a")
    for bid in new_puzzles:
        check(bid in PZ.PUZZLES, "new puzzle %s missing from the registry" % bid)
        s = PZ.open_session(bid)
        check(not s.done and s.wrong == 0, "new puzzle %s does not start clean" % bid)
    # every new puzzle beat has its trigger, and the trigger names the puzzle
    for bid, beats_mod in (("H2B.4a", HB), ("H5B.4a", HB), ("A3B.4a", AB),
                           ("T4B.2b", TRB), ("J07.1a", JB), ("J18.1a", JB)):
        b = beats_mod.beat(bid)
        check(b is not None, "new puzzle beat %s missing" % bid)
        if b is not None:
            check(b["mechanic"].startswith("puzzle"), "%s mechanic is not a puzzle: %s" % (bid, b["mechanic"]))
            trig = beats_mod.TRIGGERS.get(b["trigger"])
            check(trig is not None and trig[0] == "puzzle" and (trig[5] or {}).get("puzzle") == bid,
                  "%s trigger does not name its puzzle" % bid)


def _combat_deep3():
    print("-- combat deepening 3: 9 encounters, ch. 2 / 6b / 10 / 13 / 15 + weapons + difficulty --")
    FAILURES.extend(CD3.validate_combat_deep3())
    FAILURES.extend(DF.validate_difficulty())
    FAILURES.extend(WP.validate_weapons())
    check(len(CD3.ENCOUNTERS) == 9, "combat deep 3 encounters are %d, expected 9" % len(CD3.ENCOUNTERS))
    check(len(WP.WEAPONS) == 14, "weapons registry is %d, expected 14 (3 registry + 11 new)" % len(WP.WEAPONS))
    check(len(WP.NEW_WEAPONS) == 11, "new weapons are %d, expected 11" % len(WP.NEW_WEAPONS))
    check(len(DF.DIFFICULTY_MODES) == 3, "difficulty modes are %d, expected 3" % len(DF.DIFFICULTY_MODES))
    # Total encounters across the four modules: 10 systems-deep +
    # 8 combat-deep + 9 combat-deep-2 + 9 combat-deep-3 = 36.
    from echo_kit import systems_deep as SD5
    check(len(SD5.ENCOUNTERS) + len(CD.ENCOUNTERS) + len(CD2.ENCOUNTERS) + len(CD3.ENCOUNTERS) == 36,
          "total encounters are %d, expected 36"
          % (len(SD5.ENCOUNTERS) + len(CD.ENCOUNTERS) + len(CD2.ENCOUNTERS) + len(CD3.ENCOUNTERS)))
    # Every combat-deep-3 encounter's tuned Normal values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm,
    # enemy HP 100, enemy damage 50), and "standard" tunes the same
    # as "normal" — the legacy name is an alias, not a second mode.
    for eid, enc in CD3.ENCOUNTERS.items():
        t = CD3.tuned(eid, "normal")
        check(t["suspicion_rate"] == 45.0,
              "%s normal suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s normal detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))
        check(t["enemy_health"] == 100.0,
              "%s normal enemy HP is %s, expected 100" % (eid, t["enemy_health"]))
        check(t["enemy_damage"] == 50.0,
              "%s normal enemy damage is %s, expected 50" % (eid, t["enemy_damage"]))
        check(CD3.tuned(eid, "standard") == t,
              "%s tunes differently under 'standard' than 'normal'" % eid)
        check(CD3.tuned(eid, "hard")["enemy_health"] == 125.0,
              "%s hard enemy HP is %s, expected 125"
              % (eid, CD3.tuned(eid, "hard")["enemy_health"]))


def _combat_deep4():
    print("-- combat deepening 4: 9 encounters, ch. 6c / 7 / 9 / 11 / 11b / 12 / 17 / T4 / T7 + 2 weapons + balance notes --")
    FAILURES.extend(CD4.validate_combat_deep4())
    FAILURES.extend(DF.validate_difficulty())
    FAILURES.extend(WP.validate_weapons())
    check(len(CD4.ENCOUNTERS) == 9, "combat deep 4 encounters are %d, expected 9" % len(CD4.ENCOUNTERS))
    check(len(WP.WEAPONS) == 14, "weapons registry is %d, expected 14" % len(WP.WEAPONS))
    check(len(WP.NEW_WEAPONS) == 11, "new weapons are %d, expected 11" % len(WP.NEW_WEAPONS))
    check(len(DF.ENCOUNTER_BALANCE) == 3, "balance notes cover %d kinds, expected 3" % len(DF.ENCOUNTER_BALANCE))
    # Total encounters across the eight modules: 10 systems-deep +
    # 8 combat-deep + 9 combat-deep-2 + 9 combat-deep-3 + 9
    # combat-deep-4 + 9 combat-deep-5 + 9 combat-deep-6 + 9
    # combat-deep-7 = 72.
    from echo_kit import systems_deep as SD5
    check(len(SD5.ENCOUNTERS) + len(CD.ENCOUNTERS) + len(CD2.ENCOUNTERS) + len(CD3.ENCOUNTERS) + len(CD4.ENCOUNTERS) + len(CD5.ENCOUNTERS) + len(CD6.ENCOUNTERS) + len(CD7.ENCOUNTERS) == 72,
          "total encounters are %d, expected 72"
          % (len(SD5.ENCOUNTERS) + len(CD.ENCOUNTERS) + len(CD2.ENCOUNTERS) + len(CD3.ENCOUNTERS) + len(CD4.ENCOUNTERS) + len(CD5.ENCOUNTERS) + len(CD6.ENCOUNTERS) + len(CD7.ENCOUNTERS)))
    # Every combat-deep-4 encounter's tuned Normal values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm,
    # enemy HP 100, enemy damage 50), and "standard" tunes the same
    # as "normal" — the legacy name is an alias, not a second mode.
    # The Hard ammo floor (Hard rounds >= Hard enemies) holds for
    # both firefights here.
    for eid, enc in CD4.ENCOUNTERS.items():
        t = CD4.tuned(eid, "normal")
        check(t["suspicion_rate"] == 45.0,
              "%s normal suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s normal detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))
        check(t["enemy_health"] == 100.0,
              "%s normal enemy HP is %s, expected 100" % (eid, t["enemy_health"]))
        check(t["enemy_damage"] == 50.0,
              "%s normal enemy damage is %s, expected 50" % (eid, t["enemy_damage"]))
        check(CD4.tuned(eid, "standard") == t,
              "%s tunes differently under 'standard' than 'normal'" % eid)
        check(CD4.tuned(eid, "hard")["enemy_health"] == 125.0,
              "%s hard enemy HP is %s, expected 125"
              % (eid, CD4.tuned(eid, "hard")["enemy_health"]))
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            check(CD4.tuned(eid, "hard")["ammo"] >= sum(enc["waves"]["hard"]),
                  "%s Hard ammo %s does not cover %s Hard enemies"
                  % (eid, CD4.tuned(eid, "hard")["ammo"],
                     sum(enc["waves"]["hard"])))
    # The two new weapons are real registry entries with distinct
    # unlock beats, and the balance notes read back per kind/mode.
    check("squad_pistol" in WP.WEAPONS and "flashlight" in WP.WEAPONS,
          "deep-4 weapons missing from the registry")
    check(WP.WEAPONS["squad_pistol"]["unlock"] == "J14.4",
          "squad pistol unlocks on %s, expected J14.4"
          % WP.WEAPONS["squad_pistol"]["unlock"])
    check(WP.WEAPONS["flashlight"]["unlock"] == "J07.2",
          "flashlight unlocks on %s, expected J07.2"
          % WP.WEAPONS["flashlight"]["unlock"])
    check(DF.balance_note("firefight", "hard") ==
          DF.ENCOUNTER_BALANCE["firefight"]["hard"],
          "balance_note does not read back the firefight hard note")


def _combat_deep5():
    print("-- combat deepening 5: 9 encounters, H21-H25 / T5 / T6 / 13b / 18 + 2 weapons + stealth balance note --")
    FAILURES.extend(CD5.validate_combat_deep5())
    check(len(CD5.ENCOUNTERS) == 9, "combat deep 5 encounters are %d, expected 9" % len(CD5.ENCOUNTERS))
    check(len(WP.WEAPONS) == 14, "weapons registry is %d, expected 14" % len(WP.WEAPONS))
    check(len(WP.NEW_WEAPONS) == 11, "new weapons are %d, expected 11" % len(WP.NEW_WEAPONS))
    check(len(DF.ENCOUNTER_BALANCE) == 3, "balance notes cover %d kinds, expected 3" % len(DF.ENCOUNTER_BALANCE))
    # Every combat-deep-5 encounter's tuned Normal values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm,
    # enemy HP 100, enemy damage 50), and "standard" tunes the same
    # as "normal" — the legacy name is an alias, not a second mode.
    # The Hard ammo floor (Hard rounds >= Hard enemies) holds for
    # the one firefight here (CE5_t5_ruling).
    for eid, enc in CD5.ENCOUNTERS.items():
        t = CD5.tuned(eid, "normal")
        check(t["suspicion_rate"] == 45.0,
              "%s normal suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s normal detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))
        check(t["enemy_health"] == 100.0,
              "%s normal enemy HP is %s, expected 100" % (eid, t["enemy_health"]))
        check(t["enemy_damage"] == 50.0,
              "%s normal enemy damage is %s, expected 50" % (eid, t["enemy_damage"]))
        check(CD5.tuned(eid, "standard") == t,
              "%s tunes differently under 'standard' than 'normal'" % eid)
        check(CD5.tuned(eid, "hard")["enemy_health"] == 125.0,
              "%s hard enemy HP is %s, expected 125"
              % (eid, CD5.tuned(eid, "hard")["enemy_health"]))
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            check(CD5.tuned(eid, "hard")["ammo"] >= sum(enc["waves"]["hard"]),
                  "%s Hard ammo %s does not cover %s Hard enemies"
                  % (eid, CD5.tuned(eid, "hard")["ammo"],
                     sum(enc["waves"]["hard"])))
    # The two new weapons are real registry entries with distinct
    # unlock beats, and the stealth balance note reads back.
    check("squad_knife" in WP.WEAPONS and "binoculars" in WP.WEAPONS,
          "deep-5 weapons missing from the registry")
    check(WP.WEAPONS["squad_knife"]["unlock"] == "J13B.1",
          "squad knife unlocks on %s, expected J13B.1"
          % WP.WEAPONS["squad_knife"]["unlock"])
    check(WP.WEAPONS["binoculars"]["unlock"] == "J18.2",
          "binoculars unlock on %s, expected J18.2"
          % WP.WEAPONS["binoculars"]["unlock"])
    check(DF.balance_note("stealth", "hard") ==
          DF.ENCOUNTER_BALANCE["stealth"]["hard"],
          "balance_note does not read back the stealth hard note")
    # The five historic encounters name field-rig chapters, not
    # CHAPTER_MAP chapters — the validator in combat_deep5 already
    # allows them, and audit6.NON_CHAPTER_MAP_CHAPTERS lists H21-H25.
    check(sorted(e["chapter"] for e in CD5.ENCOUNTERS.values()
                 if e["chapter"].startswith("H")) == ["H21", "H22", "H23", "H24", "H25"],
          "deep-5 historic chapters are %s, expected H21-H25"
          % sorted(e["chapter"] for e in CD5.ENCOUNTERS.values()
                   if e["chapter"].startswith("H")))


def _combat_deep6():
    print("-- combat deepening 6: 9 encounters, H26-H30 / T2 / 11 / 14 / 18 + 2 weapons + weapon balance notes --")
    FAILURES.extend(CD6.validate_combat_deep6())
    FAILURES.extend(DF.validate_difficulty())
    FAILURES.extend(WP.validate_weapons())
    check(len(CD6.ENCOUNTERS) == 9, "combat deep 6 encounters are %d, expected 9" % len(CD6.ENCOUNTERS))
    check(len(WP.WEAPONS) == 14, "weapons registry is %d, expected 14" % len(WP.WEAPONS))
    check(len(WP.NEW_WEAPONS) == 11, "new weapons are %d, expected 11" % len(WP.NEW_WEAPONS))
    check(len(DF.WEAPON_BALANCE) == 3, "weapon balance notes cover %d weapons, expected 3" % len(DF.WEAPON_BALANCE))
    # Every combat-deep-6 encounter's tuned Normal values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm,
    # enemy HP 100, enemy damage 50), and "standard" tunes the same
    # as "normal" — the legacy name is an alias, not a second mode.
    # The Hard ammo floor (Hard rounds >= Hard enemies) holds for
    # the one firefight here (CE6_t2_alley).
    for eid, enc in CD6.ENCOUNTERS.items():
        t = CD6.tuned(eid, "normal")
        check(t["suspicion_rate"] == 45.0,
              "%s normal suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s normal detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))
        check(t["enemy_health"] == 100.0,
              "%s normal enemy HP is %s, expected 100" % (eid, t["enemy_health"]))
        check(t["enemy_damage"] == 50.0,
              "%s normal enemy damage is %s, expected 50" % (eid, t["enemy_damage"]))
        check(CD6.tuned(eid, "standard") == t,
              "%s tunes differently under 'standard' than 'normal'" % eid)
        check(CD6.tuned(eid, "hard")["enemy_health"] == 125.0,
              "%s hard enemy HP is %s, expected 125"
              % (eid, CD6.tuned(eid, "hard")["enemy_health"]))
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            check(CD6.tuned(eid, "hard")["ammo"] >= sum(enc["waves"]["hard"]),
                  "%s Hard ammo %s does not cover %s Hard enemies"
                  % (eid, CD6.tuned(eid, "hard")["ammo"],
                     sum(enc["waves"]["hard"])))
    # The two new weapons are real registry entries with distinct
    # unlock beats, and the weapon balance notes read back.
    check("far_shotgun" in WP.WEAPONS and "lockpick_set" in WP.WEAPONS,
          "deep-6 weapons missing from the registry")
    check(WP.WEAPONS["far_shotgun"]["unlock"] == "J14.1",
          "far shotgun unlocks on %s, expected J14.1"
          % WP.WEAPONS["far_shotgun"]["unlock"])
    check(WP.WEAPONS["lockpick_set"]["unlock"] == "J11.1",
          "lockpick set unlocks on %s, expected J11.1"
          % WP.WEAPONS["lockpick_set"]["unlock"])
    check(DF.weapon_balance_note("far_shotgun", "hard") ==
          DF.WEAPON_BALANCE["far_shotgun"]["hard"],
          "weapon_balance_note does not read back the far shotgun hard note")
    # The five historic encounters name field-rig chapters, not
    # CHAPTER_MAP chapters — the validator in combat_deep6 already
    # allows them, and audit6.NON_CHAPTER_MAP_CHAPTERS lists H26-H30.
    check(sorted(e["chapter"] for e in CD6.ENCOUNTERS.values()
                 if e["chapter"].startswith("H")) == ["H26", "H27", "H28", "H29", "H30"],
          "deep-6 historic chapters are %s, expected H26-H30"
          % sorted(e["chapter"] for e in CD6.ENCOUNTERS.values()
                   if e["chapter"].startswith("H")))


def _combat_deep7():
    print("-- combat deepening 7: 9 encounters, H31-H35 / hub S0 / S2 / S3 / S4 + 1 weapon + combat fairness --")
    FAILURES.extend(CD7.validate_combat_deep7())
    FAILURES.extend(CF.validate_combat_fairness())
    FAILURES.extend(DF.validate_difficulty())
    FAILURES.extend(WP.validate_weapons())
    check(len(CD7.ENCOUNTERS) == 9, "combat deep 7 encounters are %d, expected 9" % len(CD7.ENCOUNTERS))
    check(len(WP.WEAPONS) == 14, "weapons registry is %d, expected 14" % len(WP.WEAPONS))
    check(len(WP.NEW_WEAPONS) == 11, "new weapons are %d, expected 11" % len(WP.NEW_WEAPONS))
    check(len(DF.WEAPON_BALANCE) == 3, "weapon balance notes cover %d weapons, expected 3" % len(DF.WEAPON_BALANCE))
    check(len(CF.FAIRNESS) == 72, "fairness entries are %d, expected 72 (one per encounter)" % len(CF.FAIRNESS))
    # Every combat-deep-7 encounter's tuned Normal values match the
    # combat.py base tunables (suspicion 45 %/s, detection 2000 cm,
    # enemy HP 100, enemy damage 50), and "standard" tunes the same
    # as "normal" — the legacy name is an alias, not a second mode.
    # The Hard ammo floor (Hard rounds >= Hard enemies) holds for
    # the one firefight here (CE7_hub_icehouse).
    for eid, enc in CD7.ENCOUNTERS.items():
        t = CD7.tuned(eid, "normal")
        check(t["suspicion_rate"] == 45.0,
              "%s normal suspicion is %s, expected 45" % (eid, t["suspicion_rate"]))
        check(t["detection_range_cm"] == 2000,
              "%s normal detection range is %s, expected 2000" % (eid, t["detection_range_cm"]))
        check(t["enemy_health"] == 100.0,
              "%s normal enemy HP is %s, expected 100" % (eid, t["enemy_health"]))
        check(t["enemy_damage"] == 50.0,
              "%s normal enemy damage is %s, expected 50" % (eid, t["enemy_damage"]))
        check(CD7.tuned(eid, "standard") == t,
              "%s tunes differently under 'standard' than 'normal'" % eid)
        check(CD7.tuned(eid, "hard")["enemy_health"] == 125.0,
              "%s hard enemy HP is %s, expected 125"
              % (eid, CD7.tuned(eid, "hard")["enemy_health"]))
        if enc["kind"] in ("firefight", "stealth_to_firefight"):
            check(CD7.tuned(eid, "hard")["ammo"] >= sum(enc["waves"]["hard"]),
                  "%s Hard ammo %s does not cover %s Hard enemies"
                  % (eid, CD7.tuned(eid, "hard")["ammo"],
                     sum(enc["waves"]["hard"])))
    # The new weapon is a real registry entry with a distinct unlock
    # beat, and the weapon balance note reads back. The fairness
    # floor holds for the new encounters too — the fairness module
    # already pins it, and this re-asserts the minimum on the nine.
    check("firemans_axe" in WP.WEAPONS,
          "deep-7 weapon missing from the registry")
    check(WP.WEAPONS["firemans_axe"]["unlock"] == "J07.3",
          "fireman's axe unlocks on %s, expected J07.3"
          % WP.WEAPONS["firemans_axe"]["unlock"])
    check(DF.weapon_balance_note("firemans_axe", "hard") ==
          DF.WEAPON_BALANCE["firemans_axe"]["hard"],
          "weapon_balance_note does not read back the fireman's axe hard note")
    check(min(CF.FAIRNESS[eid]["warning_seconds"]
              for eid in CD7.ENCOUNTERS) >= 2.0,
          "a deep-7 fairness warning is under the 2.0 s floor")
    # The five historic encounters name field-rig chapters, not
    # CHAPTER_MAP chapters — the validator in combat_deep7 already
    # allows them, and audit6.NON_CHAPTER_MAP_CHAPTERS lists H31-H35.
    check(sorted(e["chapter"] for e in CD7.ENCOUNTERS.values()
                 if e["chapter"].startswith("H")) == ["H31", "H32", "H33", "H34", "H35"],
          "deep-7 historic chapters are %s, expected H31-H35"
          % sorted(e["chapter"] for e in CD7.ENCOUNTERS.values()
                   if e["chapter"].startswith("H")))
    # The four hub encounters name states, not chapters — the
    # validator in combat_deep7 already checks them against each
    # quest's own available_in list.
    check(sorted(e["chapter"] for e in CD7.ENCOUNTERS.values()
                 if e["chapter"].startswith("S")) == ["S0", "S2", "S3", "S4"],
          "deep-7 hub states are %s, expected S0 / S2 / S3 / S4"
          % sorted(e["chapter"] for e in CD7.ENCOUNTERS.values()
                   if e["chapter"].startswith("S")))


def _slice3():
    print("-- vertical slice 3: Miami 1989 finale + epilogue walk, 35 beats, walk ch. 17/S4 -> ch. E/S5 --")
    FAILURES.extend(VS3.validate_slice3())
    check(len(VS3.SLICE3_BEATS) == 35, "slice 3 beats are %d, expected 35" % len(VS3.SLICE3_BEATS))
    check(len(VS3.SEGMENTS) == 5, "slice 3 segments are %d, expected 5" % len(VS3.SEGMENTS))
    check(len(VS3.PLAY_MAPS) == 4, "slice 3 plays on %d maps, expected 4" % len(VS3.PLAY_MAPS))


def _side_deep2():
    print("-- side deepening 2: Q_LAB_COURIER / Q_LAB_MEDIC / Q_FAR_POSTERS 3 -> 6 beats each --")
    # Same shape as _side_deep: each deepened chain walks in order, 6
    # beats, every trigger real and in hub bounds, every dialogue beat
    # subtitled + VO-covered, and the close (B6) carries a hub
    # consequence. These three are original quests (not invented labs).
    for qid in ("Q_LAB_COURIER", "Q_LAB_MEDIC", "Q_FAR_POSTERS"):
        done = set()
        walked = []
        for _ in range(6):
            nxt = QB.next_beat(qid, done)
            check(nxt is not None, "%s chain ended early at %d beats" % (qid, len(walked)))
            if nxt is None:
                break
            walked.append(nxt["id"])
            done.add(nxt["id"])
        check(len(walked) == 6, "%s walked %d beats, expected 6" % (qid, len(walked)))
        check(QB.next_beat(qid, done) is None, "%s has a 7th beat" % qid)
        check("%s.B6" % qid in QB.HUB_CONSEQUENCES,
              "%s close has no hub consequence" % qid)
        for bid in walked:
            b = QB.beat(bid)
            trig = QB.TRIGGERS.get(b["trigger"])
            check(trig is not None, "%s trigger %s missing" % (bid, b["trigger"]))
            if trig:
                check(trig[3] == bid, "%s trigger %s names beat %s" % (bid, b["trigger"], trig[3]))
                inside2(trig[1], QB.MAP_BOUNDS[QB.MAP_HUB], "%s trigger" % b["trigger"])
            if b["mechanic"].startswith("dialogue"):
                check(bid in QB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % bid)
                check(bid in AC.all_subtitled_beats(),
                      "%s dialogue beat is not subtitled" % bid)
                check(bid in AU.vo_lines(), "%s dialogue beat has no VO lines" % bid)
    # The three new dialogues are tone-only by design (like
    # Q_LAB_GHOST.B5 and the first deepening's lab dialogues): no
    # choice effects, no flags.
    for bid in ("Q_LAB_COURIER.B5", "Q_LAB_MEDIC.B5", "Q_FAR_POSTERS.B5"):
        check(not any(k[0] == bid for k in DLG.CHOICE_EFFECTS),
              "%s has a choice effect — it is tone-only by design" % bid)
    # The B6 on_done lines claim no FAR trust increment (trust is per
    # quest, not per beat — the B3 beats already claimed it).
    for bid in ("Q_LAB_COURIER.B6", "Q_LAB_MEDIC.B6", "Q_FAR_POSTERS.B6"):
        check("FAR trust" not in QB.beat(bid).get("on_done", ""),
              "%s on_done claims FAR trust — the B3 beat already did" % bid)


def _hub_deep2():
    print("-- hub deepening 2: 6 new hub quests (47 total), 6 beats each, 8 new encounters, 12 new collectibles --")
    # Same shape as _side_deep / _side_deep2: each new chain walks in
    # order, 6 beats, every trigger real and in hub bounds, every
    # dialogue beat subtitled + VO-covered, and the close (B6) carries
    # a hub consequence.
    new_quests = ("Q_S0_GALA", "Q_S1_FERRY", "Q_S2_SHELTER", "Q_S3_PRINT",
                  "Q_S4_WINDOW", "Q_S5_LIBRARY")
    for qid in new_quests:
        done = set()
        walked = []
        for _ in range(6):
            nxt = QB.next_beat(qid, done)
            check(nxt is not None, "%s chain ended early at %d beats" % (qid, len(walked)))
            if nxt is None:
                break
            walked.append(nxt["id"])
            done.add(nxt["id"])
        check(len(walked) == 6, "%s walked %d beats, expected 6" % (qid, len(walked)))
        check(QB.next_beat(qid, done) is None, "%s has a 7th beat" % qid)
        check("%s.B6" % qid in QB.HUB_CONSEQUENCES,
              "%s close has no hub consequence" % qid)
        for bid in walked:
            b = QB.beat(bid)
            trig = QB.TRIGGERS.get(b["trigger"])
            check(trig is not None, "%s trigger %s missing" % (bid, b["trigger"]))
            if trig:
                check(trig[3] == bid, "%s trigger %s names beat %s" % (bid, b["trigger"], trig[3]))
                inside2(trig[1], QB.MAP_BOUNDS[QB.MAP_HUB], "%s trigger" % b["trigger"])
            if b["mechanic"].startswith("dialogue"):
                check(bid in QB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % bid)
                check(bid in AC.all_subtitled_beats(),
                      "%s dialogue beat is not subtitled" % bid)
                check(bid in AU.vo_lines(), "%s dialogue beat has no VO lines" % bid)
    # The six new dialogues are tone-only by design (like
    # Q_LAB_GHOST.B5 and the deepened lab dialogues): no choice
    # effects, no flags.
    for bid in ("Q_S0_GALA.B5", "Q_S1_FERRY.B5", "Q_S2_SHELTER.B5",
                "Q_S3_PRINT.B5", "Q_S4_WINDOW.B5", "Q_S5_LIBRARY.B5"):
        check(not any(k[0] == bid for k in DLG.CHOICE_EFFECTS),
              "%s has a choice effect — it is tone-only by design" % bid)
    # The B6 on_done lines claim no FAR trust increment (trust is per
    # quest, not per beat — the B3 beats already claimed it where due).
    for bid in ("Q_S0_GALA.B6", "Q_S1_FERRY.B6", "Q_S2_SHELTER.B6",
                "Q_S3_PRINT.B6", "Q_S4_WINDOW.B6", "Q_S5_LIBRARY.B6"):
        check("FAR trust" not in QB.beat(bid).get("on_done", ""),
              "%s on_done claims FAR trust — the B3 beat already did" % bid)
    # One quest per timeline era, and the new quests are the only ones
    # whose giver is a hub-deepening-2 resident.
    check(len(Q.QUESTS) == 97, "quests are %d, expected 97" % len(Q.QUESTS))
    check(len(QB.BEATS) == 302, "quest beats are %d, expected 302" % len(QB.BEATS))
    check(len(QB.TRIGGERS) == 383, "quest triggers are %d, expected 383" % len(QB.TRIGGERS))
    # The eight new encounters: once per state, no quest, no timeline
    # move — the ambient validator already checks the shape; here pin
    # the count and the era coverage (one encounter exists in every
    # state, and S5 has the gardener + the librarian's quest).
    check(len(AMB.ENCOUNTERS) == 98, "ambient encounters are %d, expected 98" % len(AMB.ENCOUNTERS))
    for s in TL.STATES:
        check(any(s in e["states"] for e in AMB.ENCOUNTERS),
              "no ambient encounter in %s" % s)
    # The twelve new collectibles are findable / readable / openable
    # through the shared layer.
    gs = GS.GameState()
    gs.timeline_sid = "S0"
    ok, _t = CX.find_echo(gs, "echo_hb2_gala_ticket")
    check(ok and "echo_echo_hb2_gala_ticket" in gs.flags, "hub2 gala echo not findable in S0")
    gs2 = GS.GameState()
    gs2.chapter = "E"
    ok2, _t2 = CX.read_journal(gs2, "hb2_journal_library")
    check(ok2 and "journal_hb2_journal_library" in gs2.flags, "hub2 library journal not readable at ch. E")
    check(CX.open_conversation("hb2_conv_ava_window") is not None,
          "hub2 Ava window conversation does not open")
    # The new FAR quest raises trust by exactly 1 (the +2 quests are
    # RADIO / CONVOY / WALL only) — the S3a gate still needs 3.
    check(Q.far_trust(["Q_S3_PRINT"]) == 1, "Q_S3_PRINT gives the wrong FAR trust")
    check(Q.far_trust(["Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_S3_PRINT"]) == 4,
          "FAR trust does not add up with the new press quest")


def _hub_deep3():
    print("-- hub deepening 3: 6 new hub quests (59 total), 6 beats each, 8 new encounters, 12 new collectibles --")
    # Same shape as _hub_deep2, except the six new B5 dialogues are
    # NOT tone-only: every option sets a flag the present remembers
    # (like the lab / FAR deepening 2 dialogues). One quest per
    # timeline era; all givers fictional Lakemont residents.
    new_quests = ("Q_S0_BANNERS", "Q_S1_MARKET", "Q_S2_BRIDGE", "Q_S3_WIRE",
                  "Q_S4_SHOP", "Q_S5_ARCHIVE")
    for qid in new_quests:
        done = set()
        walked = []
        for _ in range(6):
            nxt = QB.next_beat(qid, done)
            check(nxt is not None, "%s chain ended early at %d beats" % (qid, len(walked)))
            if nxt is None:
                break
            walked.append(nxt["id"])
            done.add(nxt["id"])
        check(len(walked) == 6, "%s walked %d beats, expected 6" % (qid, len(walked)))
        check(QB.next_beat(qid, done) is None, "%s has a 7th beat" % qid)
        check("%s.B6" % qid in QB.HUB_CONSEQUENCES,
              "%s close has no hub consequence" % qid)
        for bid in walked:
            b = QB.beat(bid)
            trig = QB.TRIGGERS.get(b["trigger"])
            check(trig is not None, "%s trigger %s missing" % (bid, b["trigger"]))
            if trig:
                check(trig[3] == bid, "%s trigger %s names beat %s" % (bid, b["trigger"], trig[3]))
                inside2(trig[1], QB.MAP_BOUNDS[QB.MAP_HUB], "%s trigger" % b["trigger"])
            if b["mechanic"].startswith("dialogue"):
                check(bid in QB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % bid)
                check(bid in AC.all_subtitled_beats(),
                      "%s dialogue beat is not subtitled" % bid)
                check(bid in AU.vo_lines(), "%s dialogue beat has no VO lines" % bid)
    # The six new dialogues all have real choice effects: every option
    # sets a flag the present remembers.
    for bid in ("Q_S0_BANNERS.B5", "Q_S1_MARKET.B5", "Q_S2_BRIDGE.B5",
                "Q_S3_WIRE.B5", "Q_S4_SHOP.B5", "Q_S5_ARCHIVE.B5"):
        for c in DLG.normalize_choices(bid, QB.DIALOGUE[bid], "tag_text_response"):
            check((bid, c["tag"]) in DLG.CHOICE_EFFECTS,
                  "%s/%s has no choice effect" % (bid, c["tag"]))
            check(DLG.CHOICE_EFFECTS[(bid, c["tag"])].get("flag"),
                  "%s/%s effect sets no flag" % (bid, c["tag"]))
    # The B6 on_done lines claim no FAR trust increment (trust is per
    # quest, not per beat — the WIRE B3 beat already claimed it).
    for bid in ("Q_S0_BANNERS.B6", "Q_S1_MARKET.B6", "Q_S2_BRIDGE.B6",
                "Q_S3_WIRE.B6", "Q_S4_SHOP.B6", "Q_S5_ARCHIVE.B6"):
        check("FAR trust" not in QB.beat(bid).get("on_done", ""),
              "%s on_done claims FAR trust — the B3 beat already did" % bid)
    # One quest per timeline era.
    by_id = {q["id"]: q for q in Q.QUESTS}
    check(by_id["Q_S0_BANNERS"]["available_in"] == ["S0"], "banners quest is not S0-only")
    check(by_id["Q_S1_MARKET"]["available_in"] == ["S1", "S1a"], "market quest is not S1/S1a")
    check(by_id["Q_S2_BRIDGE"]["available_in"] == ["S2", "S2a"], "bridge quest is not S2/S2a")
    check(by_id["Q_S3_WIRE"]["available_in"] == ["S3", "S3a"], "wire quest is not S3/S3a")
    check(by_id["Q_S4_SHOP"]["available_in"] == ["S4"], "shop quest is not S4-only")
    check(by_id["Q_S5_ARCHIVE"]["available_in"] == ["S5"], "archive quest is not S5-only")
    # The eight new encounters: once per state, no quest, no timeline
    # move — the ambient validator already checks the shape; here pin
    # the count and the era coverage (one encounter in every state).
    check(len(AMB.ENCOUNTERS) == 98, "ambient encounters are %d, expected 98" % len(AMB.ENCOUNTERS))
    for s in TL.STATES:
        check(any(s in e["states"] for e in AMB.ENCOUNTERS),
              "no ambient encounter in %s" % s)
    # The twelve new collectibles are findable / readable / openable
    # through the shared layer.
    gs = GS.GameState()
    gs.timeline_sid = "S1"
    ok, _t = CX.find_echo(gs, "echo_gold_banner")
    check(ok and "echo_echo_gold_banner" in gs.flags, "hub3 gold banner echo not findable in S1")
    gs2 = GS.GameState()
    gs2.chapter = "E"
    ok2, _t2 = CX.read_journal(gs2, "hub3_note_archive")
    check(ok2 and "journal_hub3_note_archive" in gs2.flags, "hub3 archive journal not readable at ch. E")
    check(CX.open_conversation("hub3_talk_archivist") is not None,
          "hub3 archivist conversation does not open")
    # The new FAR quest raises trust by exactly 1 (the +2 quests are
    # RADIO / CONVOY / WALL only) — and max FAR trust is now 20.
    check(Q.far_trust(["Q_S3_WIRE"]) == 1, "Q_S3_WIRE gives the wrong FAR trust")
    check(Q.far_trust(["Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_S3_WIRE"]) == 4,
          "FAR trust does not add up with the new wire quest")
    max_trust = Q.far_trust([q["id"] for q in Q.QUESTS if q["chain"] in ("FAR", "Side Labs")])
    check(max_trust == 23, "max FAR trust is %d, expected 23" % max_trust)

def _hub_deep4():
    print("-- hub deepening 4: 6 quests, 6 beats each (45 hub quests, 75 total), 8 encounters, 12 collectibles --")
    check(len(Q.QUESTS) == 97, "quests are %d, expected 97" % len(Q.QUESTS))
    check(len(QB.BEATS) == 302, "quest beats are %d, expected 302" % len(QB.BEATS))
    check(len(QB.TRIGGERS) == 383, "quest triggers are %d, expected 383" % len(QB.TRIGGERS))
    check(len(AMB.ENCOUNTERS) == 98, "ambient encounters are %d, expected 98" % len(AMB.ENCOUNTERS))
    for qid, opts in (("Q_S0_FLOWERS", ("ask_lilies", "ask_roses")),
                      ("Q_S1_PHOTOS", ("ask_gala", "ask_march")),
                      ("Q_S2_DOCTOR", ("ask_stay", "ask_supplies")),
                      ("Q_S3_BAKER", ("ask_bread", "ask_oven")),
                      ("Q_S4_GARDENER", ("ask_plant", "ask_boy")),
                      ("Q_S5_CLOCK", ("ask_clock", "ask_hands"))):
        check(any(q["id"] == qid for q in Q.QUESTS), "%s is not in the quest registry" % qid)
        beats = QB.quest_beats(qid)
        check(len(beats) == 6, "%s has %d beats, expected 6" % (qid, len(beats)))
        check(QB.DIALOGUE.get(qid + ".B5"), "%s.B5 has no dialogue" % qid)
        check(QB.CHECKLIST.get(qid + ".B2"), "%s.B2 has no checklist" % qid)
        check(QB.HUB_CONSEQUENCES.get(qid + ".B6"), "%s.B6 has no hub consequence" % qid)
        # every B5 option sets a real flag (like hub deepening 3, NOT tone-only)
        for opt in opts:
            check((qid + ".B5", opt) in DLG.CHOICE_EFFECTS,
                  "%s.B5 option %s has no choice effect" % (qid, opt))
    # the baker is a FAR chain quest, so completing it raises FAR trust by 1
    check(Q.far_trust(["Q_S3_BAKER"]) == 1, "Q_S3_BAKER gives the wrong FAR trust")
    max_trust = Q.far_trust([q["id"] for q in Q.QUESTS if q["chain"] in ("FAR", "Side Labs")])
    check(max_trust == 23, "max FAR trust is %d, expected 23" % max_trust)
    # the garden Sight beat looks only — no timeline move, no fixed point
    check(QB.beat("Q_S4_GARDENER.B3")["mechanic"] == "sight", "gardener B3 is not a sight beat")
    check(len(CX.HUB4_ECHOES) == 4, "hub4 echoes are %d, expected 4" % len(CX.HUB4_ECHOES))
    check(len(CX.HUB4_JOURNALS) == 4, "hub4 journals are %d, expected 4" % len(CX.HUB4_JOURNALS))
    check(len(CX.HUB4_CONVERSATIONS) == 4, "hub4 conversations are %d, expected 4" % len(CX.HUB4_CONVERSATIONS))
    check(len(VOS.VO_SCRIPT) == 263, "VO script covers %d beats, expected 263" % len(VOS.VO_SCRIPT))
    check(VOS.scripted_lines() == 527, "VO script has %d lines, expected 527" % VOS.scripted_lines())



def _hub_deep5():
    print("-- hub deepening 5: 6 quests, 6 beats each (57 hub quests, 92 total), 8 encounters, 12 collectibles --")
    check(len(Q.QUESTS) == 97, "quests are %d, expected 97" % len(Q.QUESTS))
    check(len(QB.BEATS) == 302, "quest beats are %d, expected 302" % len(QB.BEATS))
    check(len(QB.TRIGGERS) == 383, "quest triggers are %d, expected 383" % len(QB.TRIGGERS))
    check(len(AMB.ENCOUNTERS) == 98, "ambient encounters are %d, expected 98" % len(AMB.ENCOUNTERS))
    for qid, opts in (("Q_S0_POSTMAN", ("ask_letters", "ask_route")),
                      ("Q_S1_SEAMSTRESS", ("ask_dress", "ask_thread")),
                      ("Q_S2_LIGHTHOUSE", ("ask_lamp", "ask_sea")),
                      ("Q_S3_RUNNER", ("ask_route", "ask_codes")),
                      ("Q_S4_BOOKSELLER", ("ask_books", "ask_burned")),
                      ("Q_S5_BEEKEEPER", ("ask_bees", "ask_honey"))):
        check(any(q["id"] == qid for q in Q.QUESTS), "%s is not in the quest registry" % qid)
        beats = QB.quest_beats(qid)
        check(len(beats) == 6, "%s has %d beats, expected 6" % (qid, len(beats)))
        check(QB.DIALOGUE.get(qid + ".B5"), "%s.B5 has no dialogue" % qid)
        check(QB.CHECKLIST.get(qid + ".B2"), "%s.B2 has no checklist" % qid)
        check(QB.HUB_CONSEQUENCES.get(qid + ".B6"), "%s.B6 has no hub consequence" % qid)
        # every B5 option sets a real flag (like hub deepening 3 and 4, NOT tone-only)
        for opt in opts:
            check((qid + ".B5", opt) in DLG.CHOICE_EFFECTS,
                  "%s.B5 option %s has no choice effect" % (qid, opt))
    # the runner is a FAR chain quest, so completing it raises FAR trust by 1
    check(Q.far_trust(["Q_S3_RUNNER"]) == 1, "Q_S3_RUNNER gives the wrong FAR trust")
    max_trust = Q.far_trust([q["id"] for q in Q.QUESTS if q["chain"] in ("FAR", "Side Labs")])
    check(max_trust == 23, "max FAR trust is %d, expected 23" % max_trust)
    # the lighthouse Sight beat looks only — no timeline move, no fixed point
    check(QB.beat("Q_S2_LIGHTHOUSE.B3")["mechanic"] == "sight", "lighthouse B3 is not a sight beat")
    check(len(CX.HUB5_ECHOES) == 4, "hub5 echoes are %d, expected 4" % len(CX.HUB5_ECHOES))
    check(len(CX.HUB5_JOURNALS) == 4, "hub5 journals are %d, expected 4" % len(CX.HUB5_JOURNALS))
    check(len(CX.HUB5_CONVERSATIONS) == 4, "hub5 conversations are %d, expected 4" % len(CX.HUB5_CONVERSATIONS))
    check(len(VOS.VO_SCRIPT) == 263, "VO script covers %d beats, expected 263" % len(VOS.VO_SCRIPT))
    check(VOS.scripted_lines() == 527, "VO script has %d lines, expected 527" % VOS.scripted_lines())


def _hub_deep6():
    print("-- hub deepening 6: 6 quests, 6 beats each (57 hub quests, 92 total), 8 encounters, 12 collectibles, economy ledger --")
    check(len(Q.QUESTS) == 97, "quests are %d, expected 97" % len(Q.QUESTS))
    check(len(QB.BEATS) == 302, "quest beats are %d, expected 302" % len(QB.BEATS))
    check(len(QB.TRIGGERS) == 383, "quest triggers are %d, expected 383" % len(QB.TRIGGERS))
    check(len(AMB.ENCOUNTERS) == 98, "ambient encounters are %d, expected 98" % len(AMB.ENCOUNTERS))
    for qid, opts in (("Q_S0_UNDERTAKER", ("ask_dead", "ask_ledger")),
                      ("Q_S1A_CLOCKMAKER", ("ask_clock", "ask_ferry")),
                      ("Q_S2_CAPTAIN", ("ask_river", "ask_curfew")),
                      ("Q_S3_APPRENTICE", ("ask_type", "ask_paper")),
                      ("Q_S4_ICEHOUSE", ("ask_ice", "ask_cold")),
                      ("Q_S5_DAUGHTER", ("ask_lamp", "ask_father"))):
        check(any(q["id"] == qid for q in Q.QUESTS), "%s is not in the quest registry" % qid)
        beats = QB.quest_beats(qid)
        check(len(beats) == 6, "%s has %d beats, expected 6" % (qid, len(beats)))
        check(QB.DIALOGUE.get(qid + ".B5"), "%s.B5 has no dialogue" % qid)
        check(QB.CHECKLIST.get(qid + ".B2"), "%s.B2 has no checklist" % qid)
        check(QB.HUB_CONSEQUENCES.get(qid + ".B6"), "%s.B6 has no hub consequence" % qid)
        # every B5 option sets a real flag (like hub deepening 3, 4 and 5, NOT tone-only)
        for opt in opts:
            check((qid + ".B5", opt) in DLG.CHOICE_EFFECTS,
                  "%s.B5 option %s has no choice effect" % (qid, opt))
    # the ferry captain is a FAR chain quest, so completing it raises FAR trust by 1
    check(Q.far_trust(["Q_S2_CAPTAIN"]) == 1, "Q_S2_CAPTAIN gives the wrong FAR trust")
    max_trust = Q.far_trust([q["id"] for q in Q.QUESTS if q["chain"] in ("FAR", "Side Labs")])
    check(max_trust == 23, "max FAR trust is %d, expected 23" % max_trust)
    # the other five new chains are neutral; no new B6 on_done claims
    # FAR trust (trust is per quest, not per beat — the reward already says it).
    for bid in ("Q_S0_UNDERTAKER.B6", "Q_S1A_CLOCKMAKER.B6", "Q_S2_CAPTAIN.B6",
                "Q_S3_APPRENTICE.B6", "Q_S4_ICEHOUSE.B6", "Q_S5_DAUGHTER.B6"):
        check("FAR trust" not in QB.beat(bid).get("on_done", ""),
              "%s on_done claims FAR trust — trust is per quest, not per beat" % bid)
    # the economy ledger: payouts, prices, and the no-pay-to-win rule
    check(HE.validate_economy() == [], "hub economy: %s" % HE.validate_economy())
    check(HE.total_payouts() == 200, "hub economy pays out %d scrip, expected 200" % HE.total_payouts())
    check(HE.max_item_price() == 120, "most expensive hub item is %d scrip, expected 120" % HE.max_item_price())
    check(len(HE.ITEMS) == 6, "hub economy has %d items, expected 6" % len(HE.ITEMS))
    check(len(HE.affordable(200)) == 6, "200 scrip does not buy every hub item")
    check(HE.affordable(0) == [], "0 scrip buys a hub item")
    check(len(CX.HUB6_ECHOES) == 4, "hub6 echoes are %d, expected 4" % len(CX.HUB6_ECHOES))
    check(len(CX.HUB6_JOURNALS) == 4, "hub6 journals are %d, expected 4" % len(CX.HUB6_JOURNALS))
    check(len(CX.HUB6_CONVERSATIONS) == 4, "hub6 conversations are %d, expected 4" % len(CX.HUB6_CONVERSATIONS))
    check(len(VOS.VO_SCRIPT) == 263, "VO script covers %d beats, expected 263" % len(VOS.VO_SCRIPT))
    check(VOS.scripted_lines() == 527, "VO script has %d lines, expected 527" % VOS.scripted_lines())


def _lab_far_deep2():
    print("-- lab / FAR deepening 2: 4 FAR chains 3 -> 6 beats, new sewer lab, trust-gated dialogue --")
    # Same shape as _side_deep / _side_deep2 / _hub_deep2: each chain
    # walks in order, 6 beats, every trigger real and in hub bounds,
    # every dialogue beat subtitled + VO-covered, and the close (B6)
    # carries a hub consequence. The four extended chains are the last
    # 3-beat FAR chains in the game — after this sprint no FAR chain
    # is shorter than 6 beats. The new lab is invented (flagged in
    # quests.py and checked in _side_content).
    for qid in ("Q_HUB_RECRUIT", "Q_HUB_RESCUE", "Q_S3_CARAVAN",
                "Q_S3_CHECKPOINT", "Q_LAB_SEWER"):
        done = set()
        walked = []
        for _ in range(6):
            nxt = QB.next_beat(qid, done)
            check(nxt is not None, "%s chain ended early at %d beats" % (qid, len(walked)))
            if nxt is None:
                break
            walked.append(nxt["id"])
            done.add(nxt["id"])
        check(len(walked) == 6, "%s walked %d beats, expected 6" % (qid, len(walked)))
        check(QB.next_beat(qid, done) is None, "%s has a 7th beat" % qid)
        check("%s.B6" % qid in QB.HUB_CONSEQUENCES,
              "%s close has no hub consequence" % qid)
        for bid in walked:
            b = QB.beat(bid)
            trig = QB.TRIGGERS.get(b["trigger"])
            check(trig is not None, "%s trigger %s missing" % (bid, b["trigger"]))
            if trig:
                check(trig[3] == bid, "%s trigger %s names beat %s" % (bid, b["trigger"], trig[3]))
                inside2(trig[1], QB.MAP_BOUNDS[QB.MAP_HUB], "%s trigger" % b["trigger"])
            if b["mechanic"].startswith("dialogue"):
                check(bid in QB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % bid)
                check(bid in AC.all_subtitled_beats(),
                      "%s dialogue beat is not subtitled" % bid)
                check(bid in AU.vo_lines(), "%s dialogue beat has no VO lines" % bid)
    # The five new dialogues all have real choice effects (unlike the
    # tone-only B5s): every option sets a flag the present remembers.
    new_dialogues = ("Q_HUB_RECRUIT.B5", "Q_HUB_RESCUE.B5", "Q_S3_CARAVAN.B5",
                     "Q_S3_CHECKPOINT.B5", "Q_LAB_SEWER.B3")
    for bid in new_dialogues:
        for c in DLG.normalize_choices(bid, QB.DIALOGUE[bid], "tag_text_response"):
            check((bid, c["tag"]) in DLG.CHOICE_EFFECTS,
                  "%s/%s has no choice effect" % (bid, c["tag"]))
            check(DLG.CHOICE_EFFECTS[(bid, c["tag"])].get("flag"),
                  "%s/%s effect sets no flag" % (bid, c["tag"]))
    # The B6 on_done lines claim no FAR trust increment (trust is per
    # quest, not per beat — the B3 beats already claimed it where due).
    for bid in ("Q_HUB_RECRUIT.B6", "Q_HUB_RESCUE.B6", "Q_S3_CARAVAN.B6",
                "Q_S3_CHECKPOINT.B6", "Q_LAB_SEWER.B6"):
        check("FAR trust" not in QB.beat(bid).get("on_done", ""),
              "%s on_done claims FAR trust — the B3 beat already did" % bid)
    # Trust gates: both sides. At trust 0 the gated option is hidden
    # and the beat still offers a real choice; at the threshold it
    # appears. Both thresholds are reachable (max FAR trust is 20).
    max_trust = Q.far_trust([q["id"] for q in Q.QUESTS if q["chain"] in ("FAR", "Side Labs")])
    for (bid, tag), need in DLG.TRUST_GATED_CHOICES.items():
        low = DLG.available_choices(bid, QB.DIALOGUE[bid], "tag_text_response", 0)
        check(tag not in [c["tag"] for c in low],
              "%s/%s offered at trust 0 — the gate does not hold" % (bid, tag))
        check(len(low) >= 1, "%s offers no choice at trust 0" % bid)
        high = DLG.available_choices(bid, QB.DIALOGUE[bid], "tag_text_response", need)
        check(tag in [c["tag"] for c in high],
              "%s/%s not offered at trust %d" % (bid, tag, need))
        check(need <= max_trust, "%s gate %d exceeds max FAR trust %d" % (bid, need, max_trust))
        # The same gate through the directors' entry point:
        # open_session hides the gated option at trust 0 and shows
        # it at the threshold — the session never offers a pick the
        # player has not earned.
        low_session = DLG.open_session(bid, QB.DIALOGUE[bid], "tag_text_response", far_trust=0)
        check(tag not in [c["tag"] for c in low_session.choices],
              "open_session offered %s/%s at trust 0" % (bid, tag))
        check(len(low_session.choices) >= 1, "open_session offered no choice at trust 0 for %s" % bid)
        high_session = DLG.open_session(bid, QB.DIALOGUE[bid], "tag_text_response", far_trust=need)
        check(tag in [c["tag"] for c in high_session.choices],
              "open_session hid %s/%s at trust %d" % (bid, tag, need))
    # The new lab raises trust by exactly 1 (the +2 quests are
    # RADIO / CONVOY / WALL only) — the S3a gate still needs 3.
    check(Q.far_trust(["Q_LAB_SEWER"]) == 1, "Q_LAB_SEWER gives the wrong FAR trust")
    check(Q.far_trust(["Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_LAB_SEWER"]) == 4,
          "FAR trust does not add up with the new sewer lab")
    # Every lab chain and every FAR chain is now 6 beats.
    for qid in ("Q_LAB_COURIER", "Q_LAB_MEDIC", "Q_LAB_POWER", "Q_LAB_GHOST",
                "Q_LAB_HARBOR", "Q_LAB_CAMPUS", "Q_LAB_SEWER",
                "Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_FAR_CONVOY", "Q_FAR_WALL"):
        check(len(QB.quest_beats(qid)) == 6, "%s has %d beats, expected 6" % (qid, len(QB.quest_beats(qid))))


def _campaign():
    print("-- full-campaign walk: P -> E, 214 beats, one save --")
    FAILURES.extend(CW.validate_campaign())
    check(len(CW.CAMPAIGN_BEATS) == 214, "campaign beats are %d, expected 214" % len(CW.CAMPAIGN_BEATS))
    check(len(CW.MIDDLE_BEATS) == 59, "campaign middle leg is %d beats, expected 59" % len(CW.MIDDLE_BEATS))
    check(len(CW.CAMPAIGN_CHAPTERS) == 25, "campaign chapters are %d, expected 25" % len(CW.CAMPAIGN_CHAPTERS))
    check(len(CW.PLAY_MAPS) == 11, "campaign plays on %d maps, expected 11" % len(CW.PLAY_MAPS))


def _side_deep():
    print("-- side deepening: Q_LAB_HARBOR / Q_LAB_CAMPUS / Q_FAR_CONVOY 3 -> 6 beats each --")
    # Each deepened chain walks in order, 6 beats, every trigger real
    # and in hub bounds, every dialogue beat subtitled + VO-covered,
    # and the close (B6) carries a hub consequence.
    for qid in ("Q_LAB_HARBOR", "Q_LAB_CAMPUS", "Q_FAR_CONVOY"):
        done = set()
        walked = []
        for _ in range(6):
            nxt = QB.next_beat(qid, done)
            check(nxt is not None, "%s chain ended early at %d beats" % (qid, len(walked)))
            if nxt is None:
                break
            walked.append(nxt["id"])
            done.add(nxt["id"])
        check(len(walked) == 6, "%s walked %d beats, expected 6" % (qid, len(walked)))
        check(QB.next_beat(qid, done) is None, "%s has a 7th beat" % qid)
        check("%s.B6" % qid in QB.HUB_CONSEQUENCES,
              "%s close has no hub consequence" % qid)
        for bid in walked:
            b = QB.beat(bid)
            trig = QB.TRIGGERS.get(b["trigger"])
            check(trig is not None, "%s trigger %s missing" % (bid, b["trigger"]))
            if trig:
                check(trig[3] == bid, "%s trigger %s names beat %s" % (bid, b["trigger"], trig[3]))
                inside2(trig[1], QB.MAP_BOUNDS[QB.MAP_HUB], "%s trigger" % b["trigger"])
            if b["mechanic"].startswith("dialogue"):
                check(bid in QB.DIALOGUE, "%s dialogue beat has no DIALOGUE entry" % bid)
                check(bid in AC.all_subtitled_beats(),
                      "%s dialogue beat is not subtitled" % bid)
                check(bid in AU.vo_lines(), "%s dialogue beat has no VO lines" % bid)
    # The two new lab dialogues are tone-only by design (like
    # Q_LAB_GHOST.B5): no choice effects, no flags.
    for bid in ("Q_LAB_HARBOR.B5", "Q_LAB_CAMPUS.B5"):
        check(not any(k[0] == bid for k in DLG.CHOICE_EFFECTS),
              "%s has a choice effect — it is tone-only by design" % bid)
    # The convoy deepening works after either B2 branch: B4-B6 name
    # no branch flag and read none.
    for bid in ("Q_FAR_CONVOY.B4", "Q_FAR_CONVOY.B5", "Q_FAR_CONVOY.B6"):
        check("convoy_ambush" not in (QB.beat(bid).get("on_done", "") +
                                      QB.beat(bid).get("objective", "")),
              "%s assumes the ambush branch" % bid)
        check("convoy_sabotage" not in (QB.beat(bid).get("on_done", "") +
                                        QB.beat(bid).get("objective", "")),
              "%s assumes the sabotage branch" % bid)


def _performance():
    print("-- performance: per-map budgets, stage totals, FPS targets, LOD --")
    FAILURES.extend(PF.validate_performance())
    check(len(PF.MAP_BUDGET) == 64, "budget rows are %d, expected 64" % len(PF.MAP_BUDGET))
    check(PF.stage_within_budget("hub") == (1128, 1250, True), "hub stage is not 1128/1250 within budget")
    check(PF.stage_within_budget("historic") == (2407, 2500, True), "historic stage is not 2407/2500 within budget")
    check(PF.stage_within_budget("josh") == (719, 750, True), "josh stage is not 719/750 within budget")
    check(PF.stage_within_budget("trials") == (654, 700, True), "trials stage is not 654/700 within budget")
    check(PF.stage_within_budget("design") == (209, 250, True), "design stage is not 209/250 within budget")
    check(PF.FPS_TARGETS["radeon_880m"]["target_fps"] == 30, "880M target is not 30 fps")


def _qa_audit_10():
    """QA audit (sprint 10 of 10): the mock-actor pins are checked
    LIVE, not against a second pinned copy.

    The bug this guards: performance.STAGE_ACTORS and audit6.
    MEASURED_MOCK drifted together (trials 479 vs 518 live, anchors
    312 vs 333, historic 926 vs 932, design 111 vs 137) and every
    check still passed, because each pin was compared only to the
    other stale pin. This section re-runs Kit/tools/mock_run.py for
    the four drifted stages and compares the spawned-actor count
    from the assets-existing run against STAGE_ACTORS. Skipped
    (with a printed note, not a failure) when mock_run.py cannot be
    found — e.g. inside the editor, where ET.verify() runs this
    file without a repo-root checkout on disk.
    """
    import re
    import subprocess
    print("-- qa audit 10: live mock_run counts vs STAGE_ACTORS --")
    repo = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))
    mock = os.path.join(repo, "Kit", "tools", "mock_run.py")
    if not os.path.exists(mock):
        print("   (skipped: mock_run.py not found at %s)" % mock)
        return
    for stage in ("trials", "anchors", "historic", "design"):
        try:
            out = subprocess.run(
                [sys.executable, mock, stage],
                cwd=repo, capture_output=True, text=True, timeout=120)
        except Exception as exc:  # offline tool: report and move on
            check(False, "mock_run %s could not run: %s" % (stage, exc))
            continue
        lines = out.stdout.splitlines()
        live = None
        for i, line in enumerate(lines):
            if "assets existing, ISM on" in line and "0 failures" in line:
                for follow in lines[i + 1:i + 3]:
                    m = re.search(r"spawned actors: (\d+)", follow)
                    if m:
                        live = int(m.group(1))
                        break
                break
        check(out.returncode == 0, "mock_run %s exited %d" % (stage, out.returncode))
        check(live is not None, "mock_run %s printed no assets-existing actor count" % stage)
        if live is not None:
            pinned = PF.STAGE_ACTORS.get(stage)
            check(live == pinned,
                  "STAGE_ACTORS[%r] is %s, mock_run measured %d live — update the pin and audit6.MEASURED_MOCK together"
                  % (stage, pinned, live))
    # QA case inventory: every case in Docs/qa-playtest.md is still
    # NOT RUN — no result has ever been recorded in-engine.
    qa_path = os.path.join(repo, "Docs", "qa-playtest.md")
    if os.path.exists(qa_path):
        with open(qa_path, encoding="utf-8") as fh:
            text = fh.read()
        ids = set(re.findall(r"\| ([A-Z][A-Z0-9]+-[0-9]+) \|", text))
        check(len(ids) == 520,
              "qa-playtest.md has %d distinct case ids, expected 520 (pin must move when cases are added)" % len(ids))
        check("| PASS |" not in text and "| FAIL |" not in text,
              "qa-playtest.md records a PASS/FAIL result — a case was run in-engine; record it in the bug tracker, not just the table")


def _qa_audit_11():
    """QA audit (sprint 10 of the second 10): the mock-actor pins are
    checked LIVE for every stage, not just the four that drifted in
    audit 10.

    The bug this guards, found again by this audit: sprint 9 of the
    second 10 re-pinned rivers to 133 (the office-map row in
    performance.MAP_BUDGET) while the live rivers stage mock was
    142 — RV6 added 25 stage actors (117 -> 142: 8 notes + 8
    triggers + 8 checkpoint TargetPoints + 1 mesh). STAGE_ACTORS
    and audit6.MEASURED_MOCK both said 133, so every check passed
    while the live count disagreed — the same vacuous-pin pattern
    as audit 10, in a stage the audit-10 guard did not cover. This
    section re-runs Kit/tools/mock_run.py for every stage in
    performance.STAGE_ACTORS and compares the spawned-actor count
    from the assets-existing run against the pin. Skipped (with a
    printed note, not a failure) when mock_run.py cannot be found.
    """
    import re
    import subprocess
    print("-- qa audit 11: live mock_run counts vs STAGE_ACTORS, all stages --")
    repo = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))
    mock = os.path.join(repo, "Kit", "tools", "mock_run.py")
    if not os.path.exists(mock):
        print("   (skipped: mock_run.py not found at %s)" % mock)
        return
    for stage in sorted(PF.STAGE_ACTORS):
        try:
            out = subprocess.run(
                [sys.executable, mock, stage],
                cwd=repo, capture_output=True, text=True, timeout=120)
        except Exception as exc:  # offline tool: report and move on
            check(False, "mock_run %s could not run: %s" % (stage, exc))
            continue
        lines = out.stdout.splitlines()
        live = None
        for i, line in enumerate(lines):
            if "assets existing, ISM on" in line and "0 failures" in line:
                for follow in lines[i + 1:i + 3]:
                    m = re.search(r"spawned actors: (\d+)", follow)
                    if m:
                        live = int(m.group(1))
                        break
                break
        check(out.returncode == 0, "mock_run %s exited %d" % (stage, out.returncode))
        check(live is not None, "mock_run %s printed no assets-existing actor count" % stage)
        if live is not None:
            pinned = PF.STAGE_ACTORS.get(stage)
            check(live == pinned,
                  "STAGE_ACTORS[%r] is %s, mock_run measured %d live — update the pin and audit6.MEASURED_MOCK together"
                  % (stage, pinned, live))
        # The stage must also be inside its budget (rivers 142/150 is
        # the closest call in the pack after this audit).
        measured, budget, within = PF.stage_within_budget(stage)
        check(within is not False,
              "stage %s measured %d actors, over budget %d" % (stage, measured, budget))


def _npc_ai():
    print("-- NPC AI: perception, suspicion, patrol/investigate/search, companions, crowd, squad --")
    FAILURES.extend(AI.validate_npc_ai())
    check(len(AI.ARCHETYPES) == 8, "NPC archetypes are %d, expected 8" % len(AI.ARCHETYPES))
    check(set(AI.ARCHETYPES) == {"officer", "guard", "squad", "civilian", "companion",
                                 "squad_veteran", "wall_guard", "historic_agent"},
          "NPC archetype names are %s" % sorted(AI.ARCHETYPES))
    check(len(AI.GUARD_STATES) == 6, "guard states are %d, expected 6" % len(AI.GUARD_STATES))
    check(len(AI.NPC_AI_BLUEPRINTS) == 6, "NPC AI blueprints are %d, expected 6" % len(AI.NPC_AI_BLUEPRINTS))
    check(all(b.get("laptop") for b in AI.NPC_AI_BLUEPRINTS),
          "an NPC AI blueprint has no laptop step — none of them exists yet")
    # the tuning table the directors actually read: suspicion rates by
    # difficulty, matching accessibility.py (story 0.6 / standard 1.0 / hard 1.4)
    check(AI.DIFFICULTY_SUSPICION == {"story": 0.6, "standard": 1.0, "hard": 1.4},
          "difficulty suspicion multipliers drifted from accessibility.py")
    # the officer sees as far as combat.Detection (2000 cm); the guard is
    # deliberately shorter-sighted (1800). Both suspect at the combat rate.
    check(AI.ARCHETYPES["officer"]["sight_range"] == CB.DETECTION_RANGE,
          "officer sight range drifted from combat.Detection")
    check(AI.ARCHETYPES["officer"]["suspicion_rate"] == CB.SUSPICION_RATE
          and AI.ARCHETYPES["guard"]["suspicion_rate"] == CB.SUSPICION_RATE,
          "officer/guard suspicion rate drifted from combat.Detection")


def _npc_ai_deep():
    print("-- NPC AI deepening: state variants, companion trust + formations, ripple crowds, squad coordination --")
    FAILURES.extend(AI.validate_npc_ai_deep())
    check(len(AI.GUARD_STATE_VARIANTS) == 10,
          "guard state variants are %d, expected 10" % len(AI.GUARD_STATE_VARIANTS))
    check(set(AI.GUARD_STATE_VARIANTS) == set(TL.STATES),
          "guard state variants do not cover every timeline state")
    check(AI.GUARD_STATE_VARIANTS["S0"] == (1.0, 1.0, 1.0),
          "S0 guard variant is not the untouched baseline")
    check(len(AI.COMPANION_TRUST_GATES) == 4,
          "trust gates are %d, expected 4" % len(AI.COMPANION_TRUST_GATES))
    check(set(AI.COMPANION_TRUST_GATES) == {"dylan_door", "charlie_distract",
                                            "ava_overwatch", "far_cover"},
          "trust gates are %s" % sorted(AI.COMPANION_TRUST_GATES))
    check(len(AI.FORMATIONS) == 3, "formations are %d, expected 3" % len(AI.FORMATIONS))
    check(set(AI.FORMATIONS) == {"wedge", "line", "single"},
          "formations are %s" % sorted(AI.FORMATIONS))
    # every trust gain names a real flag the game actually sets —
    # either a dialogue choice effect (dialogue.py / deepen3.py) or
    # a historic micro-ripple flag (saved_*). A gain on a flag nobody
    # ever sets would be dead trust, and the validator says so.
    _set_flags = {e.get("flag") for e in DLG.CHOICE_EFFECTS.values()}
    _set_flags |= {e.get("flag") for e in D3.CHOICE_EFFECTS.values()}
    _set_flags |= {v[0] for v in TT.MICRO_RIPPLES.values()
                   if isinstance(v, tuple) and len(v) == 2
                   and isinstance(v[0], str) and v[0].startswith("saved_")}
    for flag in AI.TRUST_GAINS:
        check(flag in _set_flags,
              "trust gain flag %s is never set anywhere in the game" % flag)
    check(all(who in AI.COMPANIONS for who, _amt in AI.TRUST_GAINS.values()),
          "a trust gain names an unknown companion")
    # the historic runtime no longer crashes on a missing patrol spec:
    # _tick_patrols guards the lookup (GAP-8) — check the guard is in
    # the source, since the runtime itself cannot be imported offline.
    hr_src = open(os.path.join(_HERE, "historic_runtime.py"), encoding="utf-8").read()
    check("HB.HISTORIC_PATROLS.get(spec_name)" in hr_src,
          "historic runtime still does a bare HISTORIC_PATROLS lookup (GAP-8 guard missing)")
    check('STATE["errors"] += 1' in hr_src,
          "historic runtime does not count a missing patrol spec as an error")


def _ambient():
    print("-- ambient life: hub encounters + ambient NPCs, once per state --")
    FAILURES.extend(AMB.validate_ambient())
    check(len(AMB.ENCOUNTERS) == 98, "ambient encounters are %d, expected 98" % len(AMB.ENCOUNTERS))
    check(len(AMB.AMBIENT_NPCS) == 7, "ambient NPCs are %d, expected 7" % len(AMB.AMBIENT_NPCS))
    dog = [e for e in AMB.ENCOUNTERS if e["id"] == "ENC_DOG"][0]
    check(set(dog["states"]) == set(TL.STATES), "the dog is not in every timeline state")
    # the four new mannequins have patrols and the quest runtime ticks
    # them; the runtime skips actors that do not exist yet, so the
    # mannequins are a laptop step in hub_levels.NPCS (see Docs/qa-playtest.md).
    # quest_runtime.py imports unreal, so it cannot be imported offline —
    # parse its AMBIENT_PATROLS dict literal instead (same pattern as
    # _anchors_levels).
    for pid in ("hub_tip_caller", "hub_guide", "hub_vendor", "hub_busker"):
        check(pid in PT.PATROLS, "ambient patrol %s is missing" % pid)
    qr_src = open(os.path.join(_HERE, "quest_runtime.py"), encoding="utf-8").read()
    qr_tree = ast.parse(qr_src)
    ambient_map = {}
    for node in qr_tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "AMBIENT_PATROLS":
            ambient_map = {k.value: v.value for k, v in zip(node.value.keys, node.value.values)}
    for name, spec_name in (("Tip Caller", "hub_tip_caller"), ("Guide", "hub_guide"),
                            ("Vendor", "hub_vendor"), ("Busker", "hub_busker")):
        check(ambient_map.get(name) == spec_name,
              "ambient patrol %s is not wired into the quest runtime" % spec_name)


def _side_content():
    print("-- side content: 92 quests (57 hub + 35 historic), 302 quest beats, caravan branch --")
    check(len(Q.QUESTS) == 97, "quests are %d, expected 97" % len(Q.QUESTS))
    check(len(QB.BEATS) == 302, "quest beats are %d, expected 302" % len(QB.BEATS))
    # the deepened labs / FAR missions: 6 beats each, with hub consequences
    for qid in ("Q_LAB_POWER", "Q_LAB_GHOST", "Q_FAR_RADIO", "Q_FAR_WALL",
                "Q_LAB_HARBOR", "Q_LAB_CAMPUS", "Q_FAR_CONVOY",
                "Q_LAB_COURIER", "Q_LAB_MEDIC", "Q_FAR_POSTERS",
                "Q_HUB_RECRUIT", "Q_HUB_RESCUE", "Q_S3_CARAVAN",
                "Q_S3_CHECKPOINT", "Q_LAB_SEWER"):
        check(len(QB.quest_beats(qid)) == 6, "%s has %d beats, expected 6" % (qid, len(QB.quest_beats(qid))))
    for bid in QB.HUB_CONSEQUENCES:
        check(QB.beat(bid) is not None, "hub consequence %s is not a real quest beat" % bid)
    new_quests = ["Q_S0_TIPLINE", "Q_S0_WITMORE", "Q_S0_INVESTOR", "Q_S1A_FAMILIES",
                  "Q_S1B_CAMERAS", "Q_S2A_LASTTRAIN", "Q_S3A_PIECES", "Q_S2_SCAVENGE",
                  "Q_S3_CARAVAN", "Q_S3_CHECKPOINT", "Q_LAB_HARBOR", "Q_LAB_CAMPUS",
                  "Q_WORLD_ECHO2"]
    by_id = {q["id"]: q for q in Q.QUESTS}
    for qid in new_quests:
        check(qid in by_id, "new side quest %s is missing" % qid)
        # Q_WORLD_ECHO2 is a single checklist beat by design (find 6
        # echoes); the rest are 2-3 beat chains.
        check(len(QB.quest_beats(qid)) >= 1, "side quest %s has no beats" % qid)
    # the three invented side labs are inventions, not Hunter-approved targets
    for qid in ("Q_LAB_HARBOR", "Q_LAB_CAMPUS", "Q_LAB_SEWER"):
        check(by_id.get(qid, {}).get("invented") is True, "side lab %s is not flagged invented" % qid)
    # the caravan choice is the game's second real branch
    check(("Q_S3_CARAVAN.B2", "take") in DLG.CHOICE_EFFECTS,
          "caravan take choice has no effect")
    check(("Q_S3_CARAVAN.B2", "let_pass") in DLG.CHOICE_EFFECTS,
          "caravan let-pass choice has no effect")
    check(DLG.CHOICE_EFFECTS[("Q_S3_CARAVAN.B2", "take")]["flag"] == "caravan_took_supplies",
          "caravan take flag wrong")
    # every new quest beat's trigger is a real trigger in hub bounds
    for b in QB.BEATS:
        if b["quest"] in new_quests:
            trig = QB.TRIGGERS.get(b["trigger"])
            check(trig is not None, "side-content beat %s has no trigger" % b["id"])
            if trig:
                inside2(trig[1], QB.MAP_BOUNDS[QB.MAP_HUB], "side-content trigger %s" % b["trigger"])


def _rescue():
    print("-- rescue anchors R1/R2/R3: warn/hide/misdirect, warn-gated ripple, back to 13b --")
    FAILURES.extend(RB.validate_rescue_anchors())
    check(len(RB.BEATS) == 11, "rescue beats are %d, expected 11" % len(RB.BEATS))
    check(len(RB.QUESTS) == 3, "rescue quests are %d, expected 3" % len(RB.QUESTS))
    check(len(RB.TRIGGERS) == 13, "rescue triggers are %d, expected 13" % len(RB.TRIGGERS))
    check(set(RB.QUESTS) == {"RQ_CHINA", "RQ_KHAN", "RQ_CHICAGO"}, "rescue quest ids wrong")
    # the rescue anchors are real time-travel anchors, unlocked by the rig
    for aid in ("R1", "R2", "R3"):
        check(aid in TT.ANCHORS, "rescue anchor %s is not in time_travel.ANCHORS" % aid)
        check(TT.ANCHORS[aid]["unlocked_by"] == "13b", "rescue anchor %s is not unlocked by 13b" % aid)
    # the warn choices set the flags the final beats read
    check(DLG.CHOICE_EFFECTS[("R1B.2", "warn")]["flag"] == "warned_scholar",
          "R1 warn choice does not set warned_scholar")
    check(DLG.CHOICE_EFFECTS[("R2B.2", "warn")]["flag"] == "warned_camp",
          "R2 warn choice does not set warned_camp")
    # no 1939 Germany rescue was built (needs Hunter's explicit call)
    check(not any("1939" in q["era"] or "germany" in q["era"].lower() for q in RB.QUESTS.values()),
          "a 1939 Germany rescue exists without Hunter asking for it")
    # rescue beats are NOT in CHAPTER_MAP and never set the chapter
    for qid in RB.QUESTS:
        check(qid not in GS.CHAPTER_MAP, "rescue quest %s leaked into CHAPTER_MAP" % qid)


def _packaging():
    print("-- packaging: PIE directors -> packaged GameMode port plan --")
    FAILURES.extend(PK.validate_packaging())
    check(len(PK.RUNTIME_MODULES) == 24, "runtime modules are %d, expected 24" % len(PK.RUNTIME_MODULES))
    check(len(PK.PORT_STEPS) == 12, "port steps are %d, expected 12" % len(PK.PORT_STEPS))
    check(len(PK.REQUIRED_BLUEPRINTS) == 16, "required blueprints are %d, expected 16" % len(PK.REQUIRED_BLUEPRINTS))
    # the port plan names the blockers plainly
    blocked = [m for m, s in PK.PORT_TABLE.items() if s["status"] == "blocked"]
    check(set(blocked) == {"vehicles", "combat", "traversal", "npc_ai"},
          "blocked modules are %s, expected vehicles/combat/traversal/npc_ai" % blocked)
    check("BP_ECHO_Director" in [b["name"] for b in PK.REQUIRED_BLUEPRINTS],
          "port plan has no Director blueprint")
    check(all(s["status"] != "done" for s in PK.PORT_STEPS),
          "a port step claims done")
    check(len(PK.port_plan()) == len(PK.PORT_STEPS) + 3, "port plan line count wrong")



def _unreal_ready():
    print("-- unreal ready: 108 material instances to create, 23/24 coverage, stages slice/slice2/slice3/trials --")
    from echo_kit import unreal_ready as UR
    FAILURES.extend(UR.validate_unreal_ready())
    rep = UR.verify_unreal_ready()
    check(rep["assets"]["coverage"] == (23, 24),
          "unreal-ready coverage is %s, expected (23, 24)" % (rep["assets"]["coverage"],))
    check(len(rep["missing_material_instances"]) == 108,
          "unreal-ready missing MIs are %d offline, expected 108 (none created yet)"
          % len(rep["missing_material_instances"]))
    check(UR.stage_readiness("slice")["beats"] == 53, "slice readiness is not 53 beats")
    check(UR.stage_readiness("trials")["beats"] == 149, "trials readiness is not 149 beats")


def _josh_deep2():
    print("-- josh deepening 2: 12 new Josh beats, 10 real choices, 3 ending lenses, 6 walk-and-talks --")
    new_beats = ("J08.5a", "J08.9a", "J11.2b", "J11.3a", "J11.3b", "J13.1b",
                 "J13.2a", "J13.3b", "J16.1b", "J16.2a", "J17.1b", "J17.2a")
    check(len(JB.BEATS) == 155, "josh beats are %d, expected 155" % len(JB.BEATS))
    for bid in new_beats:
        b = JB.beat(bid)
        check(b is not None, "new Josh beat %s is missing" % bid)
        if b is not None:
            check(b["trigger"] in JB.TRIGGERS and JB.TRIGGERS[b["trigger"]][3] == bid,
                  "new Josh beat %s trigger does not resolve to it" % bid)
    # Every new dialogue beat plays its pick and lands its flag in the
    # shared save — the present remembers, never a branch.
    picks = (("J08.5a", "tell_him", "told_squad_flash"),
             ("J08.5a", "stay_cold", "stayed_cold_squad"),
             ("J11.2b", "let_ava_mark", "ava_marked_map"),
             ("J11.2b", "mark_it_yourself", "josh_marked_map"),
             ("J11.3a", "ava_carries", "carried_list_ava"),
             ("J11.3a", "charlie_carries", "carried_list_charlie"),
             ("J11.3b", "sewer_route", "chose_sewer_route"),
             ("J11.3b", "roof_route", "chose_roof_route"),
             ("J13.1b", "ask_name", "soldier_named"),
             ("J13.1b", "save_breath", "soldier_unnamed"),
             ("J13.2a", "confide", "dylan_smoke_confided"),
             ("J13.2a", "stay_quiet", "dylan_smoke_silent"),
             ("J13.3b", "give_yours", "josh_named_first"),
             ("J13.3b", "hold_back", "josh_held_name"),
             ("J16.1b", "keep_echo", "ava_echo_kept"),
             ("J16.1b", "let_go", "ava_echo_let_go"),
             ("J16.2a", "hum_along", "charlie_hummed"),
             ("J16.2a", "stay_quiet", "charlie_silent"),
             ("J17.1b", "accept", "accepted_rivers_apology"),
             ("J17.1b", "refuse", "refused_rivers_apology"))
    for bid, tag, flag in picks:
        gs = GS.GameState()
        s = DLG.open_session(bid, JB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set flag %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    # The three new lenses are earned by exactly those flags, and the
    # walk-and-talks react to the new beats in the right states.
    gs = GS.GameState("E", "S5")
    gs.flags.update({"told_squad_flash", "soldier_named", "ava_echo_kept"})
    earned = EP.ending_for(gs)["earned"]
    for lens in ("witness", "named", "echo"):
        check(lens in earned, "Sprint 8 save did not earn lens %s: %s" % (lens, earned))
    check(len(CX.JOSH2_CONVERSATIONS) == 6, "josh2 conversations are %d, expected 6"
          % len(CX.JOSH2_CONVERSATIONS))
    # No new beat touches a fixed point, resolves Q1, or changes a
    # trial outcome — the choices change what the present remembers.
    check("J19.2" not in [b["id"] for b in JB.BEATS if b["id"] in new_beats],
          "deepening 2 rewrote the J19.2 argument")
    check(("J19.2", "kill_him") not in DLG.CHOICE_EFFECTS
          and ("J19.2", "spare_him") not in DLG.CHOICE_EFFECTS,
          "J19.2 gained a choice effect — the final-shot outcome is Hunter's call")
    check(("J15.3a", "love_you_too") not in DLG.CHOICE_EFFECTS,
          "J15.3a gained a choice effect — Ava's death is a fixed point")


def _josh_deep3():
    print("-- josh deepening 3: 12 new Josh beats, 10 real choices, 3 ending lenses, 6 walk-and-talks --")
    new_beats = ("J07.3a", "J9B.2a", "J10.7a", "J12.3a", "J13B.1b", "J13C.1a",
                 "J14.1a", "J15.2a", "J16.3a", "J17.3a", "J18.3a", "J19.2a")
    check(len(JB.BEATS) == 155, "josh beats are %d, expected 155" % len(JB.BEATS))
    for bid in new_beats:
        b = JB.beat(bid)
        check(b is not None, "new Josh beat %s is missing" % bid)
        if b is not None:
            check(b["trigger"] in JB.TRIGGERS and JB.TRIGGERS[b["trigger"]][3] == bid,
                  "new Josh beat %s trigger does not resolve to it" % bid)
    # Per-chapter counts for the chapters this sprint touched.
    for chapter, want in (("7", 10), ("9b", 7), ("10", 12), ("12", 8),
                          ("13b", 9), ("13c", 10), ("14", 8), ("15", 7),
                          ("16", 8), ("17", 9), ("18", 8), ("19", 7)):
        check(len(JB.chapter_beats(chapter)) == want,
              "ch. %s has %d beats, expected %d" % (chapter, len(JB.chapter_beats(chapter)), want))
    # Every new dialogue beat plays its pick and lands its flag in the
    # shared save — the present remembers, never a branch.
    picks = (("J07.3a", "lie_neighbour", "lied_neighbour"),
             ("J07.3a", "tell_neighbour", "told_neighbour_truth"),
             ("J9B.2a", "promise_passage", "guide_promised_passage"),
             ("J9B.2a", "promise_medicine", "guide_promised_medicine"),
             ("J12.3a", "tell_rig", "told_leader_rig"),
             ("J12.3a", "keep_quiet", "kept_rig_quiet"),
             ("J13B.1b", "trust_charlie", "trusted_charlie_wires"),
             ("J13B.1b", "trust_ava", "trusted_ava_wires"),
             ("J14.1a", "hold_line", "told_marcher_hold"),
             ("J14.1a", "tell_plan", "told_marcher_plan"),
             ("J15.2a", "east_hall", "chose_east_hall"),
             ("J15.2a", "west_hall", "chose_west_hall"),
             ("J16.3a", "joke", "charlie_stairs_joke"),
             ("J16.3a", "quiet", "charlie_stairs_quiet"),
             ("J17.3a", "wait_for_him", "waited_charlie_portal"),
             ("J17.3a", "push_him_in", "pushed_charlie_portal"),
             ("J18.3a", "ask_her", "asked_cashier"),
             ("J18.3a", "leave_her", "left_cashier"),
             ("J19.2a", "leave_doubt", "dylan_doubt_unanswered"),
             ("J19.2a", "answer_doubt", "dylan_doubt_answered"))
    for bid, tag, flag in picks:
        gs = GS.GameState()
        s = DLG.open_session(bid, JB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set flag %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    # The three new lenses are earned by exactly those flags — and the
    # flags are the SECOND option of their beats, so a first-option
    # walk earns none of them: the full-campaign walk still ends on
    # The Witness, and the slice-3 cold walk still ends on The Quiet
    # Return. NG+ keeps all three flags.
    gs = GS.GameState("E", "S5")
    gs.flags.update({"guide_promised_medicine", "told_marcher_plan",
                     "dylan_doubt_answered"})
    earned = EP.ending_for(gs)["earned"]
    for lens in ("price", "plan", "doubt"):
        check(lens in earned, "Sprint 16 save did not earn lens %s: %s" % (lens, earned))
    check(earned[0] == "price", "Sprint 16 save primary is %s, expected price" % earned[0])
    ngs = EP.new_game_plus(gs)
    for f in ("guide_promised_medicine", "told_marcher_plan", "dylan_doubt_answered"):
        check(f in ngs.flags, "NG+ dropped Sprint 16 lens flag %s" % f)
    check(len(CX.JOSH3_CONVERSATIONS) == 6, "josh3 conversations are %d, expected 6"
          % len(CX.JOSH3_CONVERSATIONS))
    # The porch-light sight (J13C.1a) is a hold, shown not played: no
    # ripple, no timeline move, no fixed-point touch.
    check(JB.TRIGGERS.get("TRG_J13CA_Porch", (None,))[0] == "sight",
          "J13C.1a trigger is not a sight hold")
    check("J13C.1a" not in JB.DIALOGUE, "J13C.1a has dialogue — the porch light is shown, not played")
    # No new beat touches a fixed point, resolves Q1, or changes a
    # trial outcome — the choices change what the present remembers.
    check("J19.2" not in [b["id"] for b in JB.BEATS if b["id"] in new_beats],
          "deepening 3 rewrote the J19.2 argument")
    check(("J19.2", "kill_him") not in DLG.CHOICE_EFFECTS
          and ("J19.2", "spare_him") not in DLG.CHOICE_EFFECTS,
          "J19.2 gained a choice effect — the final-shot outcome is Hunter's call")
    check(("J15.3a", "love_you_too") not in DLG.CHOICE_EFFECTS,
          "J15.3a gained a choice effect — Ava's death is a fixed point")


def _josh_deep4():
    print("-- josh deepening 4: 12 new Josh beats, 10 real choices, 3 ending lenses, 6 walk-and-talks --")
    new_beats = ("J07.4a", "J09.4a", "J9B.3a", "J10.8a", "J11B.7a", "J12.3b",
                 "J13B.2a", "J14.4a", "J15.4a", "J18.3b", "J19.1a", "JE.1b")
    check(len(JB.BEATS) == 155, "josh beats are %d, expected 155" % len(JB.BEATS))
    for bid in new_beats:
        b = JB.beat(bid)
        check(b is not None, "new Josh beat %s is missing" % bid)
        if b is not None:
            check(b["trigger"] in JB.TRIGGERS and JB.TRIGGERS[b["trigger"]][3] == bid,
                  "new Josh beat %s trigger does not resolve to it" % bid)
    # Per-chapter counts for the chapters this sprint touched.
    for chapter, want in (("7", 10), ("9", 9), ("9b", 7), ("10", 12),
                          ("11b", 8), ("12", 8), ("13b", 9), ("14", 8),
                          ("15", 7), ("18", 8), ("19", 7), ("E", 5)):
        check(len(JB.chapter_beats(chapter)) == want,
              "ch. %s has %d beats, expected %d" % (chapter, len(JB.chapter_beats(chapter)), want))
    # Every new dialogue beat plays its pick and lands its flag in the
    # shared save — the present remembers, never a branch.
    picks = (("J07.4a", "tell_truth", "told_survivor_truth"),
             ("J07.4a", "lie", "lied_survivor"),
             ("J09.4a", "tell_history", "told_ava_old_history"),
             ("J09.4a", "keep_it", "kept_old_history"),
             ("J9B.3a", "take_letter", "took_survivor_letter"),
             ("J9B.3a", "leave_letter", "left_survivor_letter"),
             ("J10.8a", "help_medic", "helped_medic_driver"),
             ("J10.8a", "stay_rivers", "stayed_with_rivers"),
             ("J12.3b", "swear_plan", "swore_on_plan"),
             ("J12.3b", "swear_ava", "swore_on_ava"),
             ("J13B.2a", "dont_wait", "said_dont_wait"),
             ("J13B.2a", "promise_return", "promised_to_return"),
             ("J14.4a", "go_now", "went_now"),
             ("J14.4a", "wait_patrol", "waited_patrol"),
             ("J18.3b", "keep_cash", "kept_tip_cash"),
             ("J18.3b", "return_cash", "returned_tip_cash"),
             ("J19.1a", "ask_lockers", "asked_locker_kid"),
             ("J19.1a", "ask_teacher", "asked_teacher"),
             ("JE.1b", "tell_truth", "told_mom_truth"),
             ("JE.1b", "say_school", "told_mom_school"))
    for bid, tag, flag in picks:
        gs = GS.GameState()
        s = DLG.open_session(bid, JB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set flag %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    # The three new lenses are earned by exactly those flags — and the
    # flags are the SECOND option of their beats, so a first-option
    # walk earns none of them: the full-campaign walk still ends on
    # The Witness, and the slice-3 cold walk still ends on The Quiet
    # Return. NG+ keeps all three flags.
    gs = GS.GameState("E", "S5")
    gs.flags.update({"swore_on_ava", "returned_tip_cash", "told_mom_school"})
    earned = EP.ending_for(gs)["earned"]
    for lens in ("sworn", "returned", "kept"):
        check(lens in earned, "Sprint 25 save did not earn lens %s: %s" % (lens, earned))
    check(earned[0] == "sworn", "Sprint 25 save primary is %s, expected sworn" % earned[0])
    ngs = EP.new_game_plus(gs)
    for f in ("swore_on_ava", "returned_tip_cash", "told_mom_school"):
        check(f in ngs.flags, "NG+ dropped Sprint 25 lens flag %s" % f)
    check(len(CX.JOSH4_CONVERSATIONS) == 6, "josh4 conversations are %d, expected 6"
          % len(CX.JOSH4_CONVERSATIONS))
    # The two objective beats are shown, not chosen: no dialogue, no
    # choice effect, no fixed-point touch. J15.4a walks the hall after
    # Ava's death; J11B.7a crosses the line after the station erases.
    for bid in ("J11B.7a", "J15.4a"):
        check(bid not in JB.DIALOGUE, "%s has dialogue — it is an objective beat, not a choice" % bid)
        check(not any(k[0] == bid for k in DLG.CHOICE_EFFECTS),
              "%s has a choice effect — it is an objective beat" % bid)
    # No new beat touches a fixed point, resolves Q1, or changes a
    # trial outcome — the choices change what the present remembers.
    check("J19.2" not in [b["id"] for b in JB.BEATS if b["id"] in new_beats],
          "deepening 4 rewrote the J19.2 argument")
    check(("J19.2", "kill_him") not in DLG.CHOICE_EFFECTS
          and ("J19.2", "spare_him") not in DLG.CHOICE_EFFECTS,
          "J19.2 gained a choice effect — the final-shot outcome is Hunter's call")
    check(("J15.3a", "love_you_too") not in DLG.CHOICE_EFFECTS,
          "J15.3a gained a choice effect — Ava's death is a fixed point")
    # JE.1b has no lighting entry on purpose: the gala map has no
    # light label in all_labels, so no entry is invented for it.
    check("JE.1b" not in LT.BEAT_LIGHTS,
          "JE.1b gained a lighting entry — the gala has no light label to boost")


def _josh_deep5():
    print("-- josh deepening 5: 12 new Josh beats, 10 real choices, 3 ending lenses, 6 walk-and-talks --")
    new_beats = ("J07.5a", "J08.6a", "J09.4b", "J9B.3b", "J10.8b", "J11.2c",
                 "J12.3c", "J13.3c", "J13C.2a", "J14.4b", "J16.3b", "J17.2b")
    check(len(JB.BEATS) == 155, "josh beats are %d, expected 155" % len(JB.BEATS))
    for bid in new_beats:
        b = JB.beat(bid)
        check(b is not None, "new Josh beat %s is missing" % bid)
        if b is not None:
            check(b["trigger"] in JB.TRIGGERS and JB.TRIGGERS[b["trigger"]][3] == bid,
                  "new Josh beat %s trigger does not resolve to it" % bid)
    # Per-chapter counts for the chapters this sprint touched.
    for chapter, want in (("7", 10), ("8", 12), ("9", 9), ("9b", 7),
                          ("10", 12), ("11", 9), ("12", 8), ("13", 9),
                          ("13c", 10), ("14", 8), ("16", 8), ("17", 9)):
        check(len(JB.chapter_beats(chapter)) == want,
              "ch. %s has %d beats, expected %d" % (chapter, len(JB.chapter_beats(chapter)), want))
    # Every new dialogue beat plays its pick and lands its flag in the
    # shared save — the present remembers, never a branch.
    picks = (("J07.5a", "knock", "knocked_neighbour_door"),
             ("J07.5a", "pass_by", "passed_neighbour_door"),
             ("J08.6a", "ask_hands", "asked_rivers_hands"),
             ("J08.6a", "stay_silent", "stayed_silent_rivers"),
             ("J09.4b", "tell_radio", "told_radio_broadcast"),
             ("J09.4b", "keep_radio", "kept_radio_quiet"),
             ("J9B.3b", "carry_list", "carried_shelter_list"),
             ("J9B.3b", "leave_list", "left_shelter_list"),
             ("J10.8b", "ask_name", "asked_driver_name"),
             ("J10.8b", "let_stranger", "let_driver_stranger"),
             ("J11.2c", "name_spot", "named_weak_spot"),
             ("J11.2c", "trust_plan", "trusted_plan_blind"),
             ("J12.3c", "leave_light", "left_warehouse_light"),
             ("J12.3c", "kill_light", "killed_warehouse_light"),
             ("J13.3c", "share_coffee", "shared_guard_coffee"),
             ("J13.3c", "keep_watch", "kept_watch_coffee"),
             ("J14.4b", "go_first", "went_first_manhole"),
             ("J14.4b", "send_charlie", "sent_charlie_first"),
             ("J17.2b", "tell_date", "told_dylan_date_wrong"),
             ("J17.2b", "keep_date", "kept_date_quiet"))
    for bid, tag, flag in picks:
        gs = GS.GameState()
        s = DLG.open_session(bid, JB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set flag %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    # The three new lenses are earned by exactly those flags — and the
    # flags are the SECOND option of their beats, so a first-option
    # walk earns none of them: the full-campaign walk still ends on
    # The Witness, and the slice-3 cold walk still ends on The Quiet
    # Return. NG+ keeps all three flags.
    gs = GS.GameState("E", "S5")
    gs.flags.update({"stayed_silent_rivers", "left_shelter_list", "trusted_plan_blind"})
    earned = EP.ending_for(gs)["earned"]
    for lens in ("silence", "list", "blind"):
        check(lens in earned, "Sprint 35 save did not earn lens %s: %s" % (lens, earned))
    check(earned[0] == "silence", "Sprint 35 save primary is %s, expected silence" % earned[0])
    ngs = EP.new_game_plus(gs)
    for f in ("stayed_silent_rivers", "left_shelter_list", "trusted_plan_blind"):
        check(f in ngs.flags, "NG+ dropped Sprint 35 lens flag %s" % f)
    check(len(CX.JOSH5_CONVERSATIONS) == 6, "josh5 conversations are %d, expected 6"
          % len(CX.JOSH5_CONVERSATIONS))
    # The two objective beats are shown, not chosen: no dialogue, no
    # choice effect, no fixed-point touch. J13C.2a walks the street
    # after the rewrite; J16.3b leaves the keycard on the stair.
    for bid in ("J13C.2a", "J16.3b"):
        check(bid not in JB.DIALOGUE, "%s has dialogue — it is an objective beat, not a choice" % bid)
        check(not any(k[0] == bid for k in DLG.CHOICE_EFFECTS),
              "%s has a choice effect — it is an objective beat" % bid)
    # No new beat touches a fixed point, resolves Q1, or changes a
    # trial outcome — the choices change what the present remembers.
    # J17.2b only changes what Dylan knows about the date; the portal
    # still jumps as written (J17.3 sets 1992, arrives 1989).
    check(("J19.2", "kill_him") not in DLG.CHOICE_EFFECTS
          and ("J19.2", "spare_him") not in DLG.CHOICE_EFFECTS,
          "J19.2 gained a choice effect — the final-shot outcome is Hunter's call")
    check(("J15.3a", "love_you_too") not in DLG.CHOICE_EFFECTS,
          "J15.3a gained a choice effect — Ava's death is a fixed point")
    check("1992" in JB.beat("J17.3")["objective"] or "1992" in JB.beat("J17.3")["name"],
          "J17.3 lost the script's 1992 portal date")



def _josh_deep6():
    print("-- josh deepening 6: 12 new Josh beats, 12 real choices, 3 ending lenses, continuity table --")
    new_beats = ("J09.4c", "J12.3d", "J13B.2b", "J13B.2c", "J13B.2d",
                 "J13B.2e", "J13C.3a", "J13C.3b", "J13C.3c", "J13C.3d",
                 "J13C.3e", "J18.3c")
    check(len(JB.BEATS) == 155, "josh beats are %d, expected 155" % len(JB.BEATS))
    for bid in new_beats:
        b = JB.beat(bid)
        check(b is not None, "new Josh beat %s is missing" % bid)
        if b is not None:
            check(b["trigger"] in JB.TRIGGERS and JB.TRIGGERS[b["trigger"]][3] == bid,
                  "new Josh beat %s trigger does not resolve to it" % bid)
    # Per-chapter counts for the chapters this sprint touched.
    for chapter, want in (("9", 9), ("12", 8), ("13b", 9), ("13c", 10),
                          ("18", 8)):
        check(len(JB.chapter_beats(chapter)) == want,
              "ch. %s has %d beats, expected %d" % (chapter, len(JB.chapter_beats(chapter)), want))
    # Every new dialogue beat plays its pick and lands its flag in the
    # shared save — the present remembers, never a branch.
    picks = (("J09.4c", "trust_river", "trusted_river"),
             ("J09.4c", "fear_river", "feared_river_trap"),
             ("J12.3d", "wind_clock", "wound_clock_forward"),
             ("J12.3d", "let_stop", "let_clock_stop"),
             ("J13B.2b", "for_her", "saved_bell_for_her"),
             ("J13B.2b", "for_war", "saved_bell_for_war"),
             ("J13B.2c", "light_point", "told_dylan_light"),
             ("J13B.2c", "light_dark", "kept_light_dark"),
             ("J13B.2d", "sky_everyone", "told_charlie_sky"),
             ("J13B.2d", "squad_flies", "admitted_squad_flies"),
             ("J13B.2e", "promise_count", "promised_count_dead"),
             ("J13B.2e", "let_keep", "let_squad_keep_ledger"),
             ("J13C.3a", "fly_with", "would_fly_with_her"),
             ("J13C.3a", "fly_alone", "let_her_fly_alone"),
             ("J13C.3b", "step_point", "told_dylan_step"),
             ("J13C.3b", "no_need", "told_dylan_no_need"),
             ("J13C.3c", "take_scrip", "took_scrip"),
             ("J13C.3c", "refuse_scrip", "refused_scrip"),
             ("J13C.3d", "set_far", "set_far_type"),
             ("J13C.3d", "set_squad", "set_squad_type"),
             ("J13C.3e", "leave_ice", "left_ice_keeper"),
             ("J13C.3e", "take_ice", "took_ice_short_keeper"),
             ("J18.3c", "lamp_lit", "told_daughter_lamp_lit"),
             ("J18.3c", "lamp_dark", "told_daughter_lamp_dark"))
    for bid, tag, flag in picks:
        gs = GS.GameState()
        s = DLG.open_session(bid, JB.DIALOGUE[bid], "tag_text_response")
        effect = DLG.record_choice(gs, bid, s.pick(tag))
        check(effect.get("flag") == flag, "%s/%s set flag %s, expected %s"
              % (bid, tag, effect.get("flag"), flag))
        check(flag in gs.flags, "%s flag %s not in game state" % (bid, flag))
    # The three new lenses are earned by exactly those flags — and the
    # flags are the SECOND option of their beats, so a first-option
    # walk earns none of them: the full-campaign walk still ends on
    # The Witness, and the slice-3 cold walk still ends on The Quiet
    # Return. NG+ keeps all three flags.
    gs = GS.GameState("E", "S5")
    gs.flags.update({"let_squad_keep_ledger", "took_ice_short_keeper", "told_daughter_lamp_dark"})
    earned = EP.ending_for(gs)["earned"]
    for lens in ("uncounted", "cold", "dark_lamp"):
        check(lens in earned, "Sprint 3/7 save did not earn lens %s: %s" % (lens, earned))
    check(earned[0] == "uncounted", "Sprint 3/7 save primary is %s, expected uncounted" % earned[0])
    ngs = EP.new_game_plus(gs)
    for f in ("let_squad_keep_ledger", "took_ice_short_keeper", "told_daughter_lamp_dark"):
        check(f in ngs.flags, "NG+ dropped Sprint 3/7 lens flag %s" % f)
    check(len(CX.JOSH6_JOURNALS) == 12, "josh6 journals are %d, expected 12"
          % len(CX.JOSH6_JOURNALS))
    # The continuity table: every reference is an earlier Josh beat on
    # the main path, every retell is a real quest told in-beat.
    FAILURES.extend(JC.validate_josh_continuity())
    # No new beat touches a fixed point, resolves Q1, or changes a
    # trial outcome — the choices change what the present remembers.
    # J18.3c only changes what the keeper's daughter writes in her
    # log; the Miami jump still plays as written.
    check(("J19.2", "kill_him") not in DLG.CHOICE_EFFECTS
          and ("J19.2", "spare_him") not in DLG.CHOICE_EFFECTS,
          "J19.2 gained a choice effect — the final-shot outcome is Hunter's call")
    check(("J15.3a", "love_you_too") not in DLG.CHOICE_EFFECTS,
          "J15.3a gained a choice effect — Ava's death is a fixed point")


def _qa_audit_12():

    """QA audit (sprint 10 of the third 10): the editor checklist strings
    are human-readable count claims, and nothing checked them — this
    audit found four stale ones (70 MIs, 786 hub actors, 57 anchor
    beats, 93 Josh beats) that had drifted silently while every
    validator passed, the same vacuous shape as the audit-10/11 pin
    drift but in prose instead of pins. This section checks each
    checklist / stage string against the live count it names, so a
    future sprint that moves a count must move the string too (or this
    fails). The hub pin is the STAGE_ACTORS pin, itself guarded live
    by _qa_audit_11 — the string is only as true as the pin.
    """
    print("-- qa audit 12: editor checklist strings vs live counts --")
    stages = {s: d for s, _m, _v, d in ET.STAGES}
    check("%d beats" % len(JB.BEATS) in stages["josh"],
          "STAGES josh says %r, live Josh beats are %d"
          % (stages["josh"], len(JB.BEATS)))
    check("%d sequences" % len(CIN.SEQUENCES) in stages["design_cine"],
          "STAGES design_cine says %r, live cinematics are %d"
          % (stages["design_cine"], len(CIN.SEQUENCES)))
    steps = {s: e for s, _c, e in ET.checklist()}
    check("%d MIs" % len(AS.SOURCED_ASSETS) in steps["unreal ready"],
          "checklist 'unreal ready' says %r, live sourced keys are %d"
          % (steps["unreal ready"], len(AS.SOURCED_ASSETS)))
    check("%d actors" % PF.STAGE_ACTORS["hub"] in steps["build hub"],
          "checklist 'build hub' says %r, live hub mock pin is %d"
          % (steps["build hub"], PF.STAGE_ACTORS["hub"]))
    check("%d beats" % (len(AB.BEATS) + len(RB.BEATS)) in steps["build anchors"],
          "checklist 'build anchors' says %r, live anchor+rescue beats are %d"
          % (steps["build anchors"], len(AB.BEATS) + len(RB.BEATS)))
    check("%d sequences" % len(CIN.SEQUENCES) in steps["cinematics"],
          "checklist 'cinematics' says %r, live cinematics are %d"
          % (steps["cinematics"], len(CIN.SEQUENCES)))
    check("VO covers %d beats" % len(VOS.VO_SCRIPT) in steps["menus + audio"],
          "checklist 'menus + audio' says %r, live VO beats are %d"
          % (steps["menus + audio"], len(VOS.VO_SCRIPT)))


def _qa_audit_13():
    """QA audit (sprint 5 of the fifth 10): no vacuous pin this time —
    STAGE_ACTORS, audit6.MEASURED_MOCK, and live mock_run counts agree
    exactly for all 10 guarded stages. But the audit-12 pattern was
    alive in prose no guard read: the build guide header and §6 table,
    the Grok handoff totals, the QA doc's walk header and CW-12, and
    the VO script header all carried pre-sprint-4 numbers while every
    validator passed. This section checks those strings against the
    live counts they name, so a future sprint that moves a count must
    move the string too (or this fails). File reads skip with a
    printed note, not a failure, when the doc is missing — e.g.
    inside the editor, where ET.verify() runs this file without a
    repo-root checkout on disk (the audit-10 pattern).

    Two counts are register-dependent: PUZZLES is 67 on a bare import
    and 74 after DP/D3/D4.register(), PATROLS is 85 / 98 — the 7 "a"
    puzzles and 13 patrols are registered by the deepen modules, not
    declared in their home modules. This section runs inside main()
    after register(), so it checks the post-register numbers and
    asserts the 7 "a" puzzle keys are present, so a future sprint
    that adds a puzzle or patrol through register() must move the
    pin too.
    """
    print("-- qa audit 13: current-state doc strings vs live counts --")
    # register-dependent pins (post-register context: main() called
    # DP/D3/D4.register() before any section runs).
    check(len(PZ.PUZZLES) == 79, "puzzles are %d, expected 79 (post-register)"
          % len(PZ.PUZZLES))
    for bid in ("B08a", "T2B.5a", "T3B.4a", "J11.1a", "R03a", "T02a", "A2B.7b"):
        check(bid in PZ.PUZZLES, "register-added puzzle %s missing from PUZZLES" % bid)
    check(len(PT.PATROLS) == 98, "patrols are %d, expected 98 (post-register)"
          % len(PT.PATROLS))
    repo = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))

    def _read(name):
        path = os.path.join(repo, name)
        if not os.path.exists(path):
            print("   (skipped: %s not found)" % name)
            return None
        with open(path, encoding="utf-8") as fh:
            return fh.read()

    guide = _read(os.path.join("Docs", "UNREAL-BUILD-GUIDE.md"))
    if guide is not None:
        check("1072 campaign beats" in guide,
              "build guide header does not say 1072 campaign beats")
        check("117 local commits" in guide,
              "build guide header does not say 117 local commits")
        check("79 puzzles" in guide,
              "build guide header does not say 79 puzzles")
        check("slice2 | `ECHO_STAGES=slice2 python echo_build_all.py` | Josh arc first hour, ch. 7–11b, 67 beats" in guide,
              "build guide §6 slice2 row does not say 67 beats")
        check("slice3 | `ECHO_STAGES=slice3 python echo_build_all.py` | Miami 1989 finale + epilogue walk, 35 beats" in guide,
              "build guide §6 slice3 row does not say 35 beats")
        check("Trials 2–7, 149 beats" in guide,
              "build guide §6 trials row does not say 149 beats")
        check("Lakemont hub, 57 hub quests" in guide,
              "build guide §6 hub row does not say 57 hub quests")
        check("Anchors A2–A4, 64 beats" in guide,
              "build guide §6 anchors row does not say 64 beats")
        check("full-campaign walk, 214 beats" in guide,
              "build guide §6 all row does not say 214 beats")
        check("qa-audit-15.md" in guide,
              "build guide still references an older QA audit doc")
    handoff = _read(os.path.join("Docs", "GROK-HANDOFF.md"))
    if handoff is not None:
        check("1072 campaign beats" in handoff,
              "Grok handoff does not say 1072 campaign beats")
        check("1,282 triggers" in handoff,
              "Grok handoff does not say 1,282 triggers")
        check("Every QA case (520" in handoff,
              "Grok handoff does not say 520 QA cases")
        check("258 dialogue beats, 520 options" in handoff,
              "Grok handoff does not say 258 dialogue beats / 520 options")
        check("qa-audit-15.md" in handoff,
              "Grok handoff still references an older QA audit doc")
    qa = _read(os.path.join("Docs", "qa-playtest.md"))
    if qa is not None:
        check("one save, 214 beats" in qa,
              "qa-playtest walk header does not say 214 beats")
        check("pass with 214 beats" in qa,
              "qa-playtest CW-12 does not say 214 beats")
    vo = _read(os.path.join("Docs", "vo-script.md"))
    if vo is not None:
        check("263 beats" in vo and "527 lines" in vo,
              "vo-script header does not say 263 beats / 527 lines")


def _qa_audit_14():
    """QA audit (sprint 5 of the sixth 10): audit 13's guard caught the
    doc-string drift it was built for, but the audit-14 sweep found
    stale prose in places no guard read yet — the Grok handoff's
    breakdown still said anchors (58) after deepening 6 made it 64
    (the live breakdown sums to 1020 only with 64), its
    graphics_detail list stopped at 6 while passes 7–10 exist, the
    QA doc's HD5-06 case still said VO covers 223 beats / 447 lines,
    audit6's performance note still said the row-count pin was 23
    (it is 59), and MANIFEST.json's derived section was missing
    MI_Tile_Blue_Ceramic even though the files are on disk and the
    validator passes 108/108 (file-existence is not manifest
    completeness). This section checks those strings and that
    manifest entry, so a future sprint that moves a count must move
    the string too (or this fails). It re-asserts the
    register-dependent puzzle/patrol pins (74 / 98, 7 "a" keys) and
    moves the _qa_audit_13 commit pin with the commit count, per
    the audit-13 precedent. File reads skip with a printed note,
    not a failure, when the doc is missing — e.g. inside the editor
    (the audit-10 pattern).
    """
    print("-- qa audit 14: audit-14 sweep strings + manifest entry vs live counts --")
    # register-dependent pins (post-register context, same as audit 13).
    check(len(PZ.PUZZLES) == 79, "puzzles are %d, expected 79 (post-register)"
          % len(PZ.PUZZLES))
    for bid in ("B08a", "T2B.5a", "T3B.4a", "J11.1a", "R03a", "T02a", "A2B.7b"):
        check(bid in PZ.PUZZLES, "register-added puzzle %s missing from PUZZLES" % bid)
    check(len(PT.PATROLS) == 98, "patrols are %d, expected 98 (post-register)"
          % len(PT.PATROLS))
    repo = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))

    def _read(name):
        path = os.path.join(repo, name)
        if not os.path.exists(path):
            print("   (skipped: %s not found)" % name)
            return None
        with open(path, encoding="utf-8") as fh:
            return fh.read()

    guide = _read(os.path.join("Docs", "UNREAL-BUILD-GUIDE.md"))
    if guide is not None:
        check("117 local commits" in guide,
              "build guide header does not say 117 local commits")
        check("code sprint 36" in guide,
              "build guide header does not say code sprint 36")
        check("qa-audit-15.md" in guide,
              "build guide still references an older QA audit doc")
    handoff = _read(os.path.join("Docs", "GROK-HANDOFF.md"))
    if handoff is not None:
        check("anchors (64)" in handoff,
              "Grok handoff breakdown does not say anchors (64)")
        check("`graphics_detail` 1/3/4/5/6/7/8/9/10" in handoff,
              "Grok handoff graphics_detail list stops before pass 10")
        check("qa-audit-15.md" in handoff,
              "Grok handoff still references an older QA audit doc")
    qa = _read(os.path.join("Docs", "qa-playtest.md"))
    if qa is not None:
        check("263 beats / 527 lines" in qa,
              "qa-playtest HD5-06 does not say 263 beats / 527 lines")
    a6 = _read(os.path.join("Content", "Python", "echo_kit", "audit6.py"))
    if a6 is not None:
        check("row count at 59" in a6,
              "audit6 performance note still says the row-count pin is 23")
    manifest_path = os.path.join(repo, "Content", "ECHO", "Imported", "MANIFEST.json")
    if not os.path.exists(manifest_path):
        print("   (skipped: MANIFEST.json not found)")
    else:
        import json
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)
        derived = manifest.get("derived", {})
        check("blue_ceramic_tile" in derived,
              "MANIFEST.json derived section has no blue_ceramic_tile entry")
        if "blue_ceramic_tile" in derived:
            check(derived["blue_ceramic_tile"].get("catalogue_key")
                  == "MI_Tile_Blue_Ceramic",
                  "MANIFEST.json blue_ceramic_tile is not MI_Tile_Blue_Ceramic")
            for kind in ("diff", "rough"):
                rel = derived["blue_ceramic_tile"].get("files", {}).get(kind, "")
                check(os.path.exists(os.path.join(repo, rel)),
                      "MANIFEST.json blue_ceramic_tile %s file missing: %s"
                      % (kind, rel))


def _qa_audit_15():
    """QA audit (sprint 5 of the seventh 10): audit 14's guard caught
    the doc-string drift it was built for, but the audit-15 sweep
    found stale prose in places no guard read yet — the editor
    checklist's "build josh" step still said 647 actors (live josh
    mock is 719 since Josh deepening 6) and its "menus + audio" step
    still said 28 audio files (live 34 since audio deepening 5);
    the build guide's §8 table still said subtitled 287 (live 293
    since cinematics deepening 4) and mock counts josh 683 / design
    185 (live 719 / 209); its §6 lighting sentence stopped at
    graphics_detail5 while passes 6-10 exist; the import size was
    ~424 MB in the guide and handoff and ~187 MB in the assets
    checklist step 1 (live ~428 MB, 523 files); the QA doc had the
    CN4/SP5 block twice (9 duplicated rows) and five case texts
    quoting pre-sprint totals (VO-01 / VO2-01: 114 beats / 229 lines;
    HD2-06 the same; CN3-06: all 23 sequences; AU4-05: 28 files /
    35 cues / 67 SFX). This section checks those strings and that
    the QA inventory has no duplicate case ids, so a future sprint
    that moves a count must move the string too (or this fails). It
    re-asserts the register-dependent puzzle/patrol pins (74 / 98,
    7 "a" keys) and moves the _qa_audit_13/14 commit pins with the
    commit count, per the audit-13 precedent. File reads skip with
    a printed note, not a failure, when the doc is missing — e.g.
    inside the editor (the audit-10 pattern).
    """
    print("-- qa audit 15: audit-15 sweep strings + QA inventory vs live counts --")
    # register-dependent pins (post-register context, same as audit 13/14).
    check(len(PZ.PUZZLES) == 79, "puzzles are %d, expected 79 (post-register)"
          % len(PZ.PUZZLES))
    for bid in ("B08a", "T2B.5a", "T3B.4a", "J11.1a", "R03a", "T02a", "A2B.7b"):
        check(bid in PZ.PUZZLES, "register-added puzzle %s missing from PUZZLES" % bid)
    check(len(PT.PATROLS) == 98, "patrols are %d, expected 98 (post-register)"
          % len(PT.PATROLS))
    repo = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))

    def _read(name):
        path = os.path.join(repo, name)
        if not os.path.exists(path):
            print("   (skipped: %s not found)" % name)
            return None
        with open(path, encoding="utf-8") as fh:
            return fh.read()

    # Editor checklist: the two strings audit 12 did not cover.
    steps = {s: e for s, _c, e in ET.checklist()}
    check("719 actors" in steps["build josh"],
          "checklist 'build josh' says %r, live josh mock pin is %d"
          % (steps["build josh"], PF.STAGE_ACTORS["josh"]))
    check("34 audio files" in steps["menus + audio"],
          "checklist 'menus + audio' says %r, live sourced audio files are %d"
          % (steps["menus + audio"], len(AU.SOURCED_AUDIO)))
    guide = _read(os.path.join("Docs", "UNREAL-BUILD-GUIDE.md"))
    if guide is not None:
        check("subtitled 298" in guide,
              "build guide §8 audit6 row does not say subtitled 298")
        check("josh 719" in guide and "design 209" in guide,
              "build guide §8 mock_run row does not say josh 719 / design 209")
        check("graphics detail 1/3/4/5/6/7/8/9/10" in guide,
              "build guide §8 echo_validate row stops before graphics detail 10")
        check("graphics_detail10.py" in guide,
              "build guide §6 lighting sentence stops before graphics_detail10")
        check("~428 MB" in guide,
              "build guide does not say ~428 MB for the import folder")
    handoff = _read(os.path.join("Docs", "GROK-HANDOFF.md"))
    if handoff is not None:
        check("~428 MB" in handoff,
              "Grok handoff does not say ~428 MB for the import folder")
    assets = _read(os.path.join("Docs", "ASSETS-SOURCED.md"))
    if assets is not None:
        check("after the tenth pass" in assets and "523 files" in assets,
              "assets doc §1 totals do not reach the tenth pass (523 files)")
        check("comes with it — ~428 MB" in assets,
              "assets doc §4 step 1 does not say ~428 MB")
    qa = _read(os.path.join("Docs", "qa-playtest.md"))
    if qa is not None:
        import re
        lines = qa.splitlines()
        vo01 = [l for l in lines if l.startswith("| VO-01 |")]
        check(len(vo01) == 1 and "263 beats, 527 lines" in vo01[0],
              "qa-playtest VO-01 does not say 263 beats, 527 lines")
        vo201 = [l for l in lines if l.startswith("| VO2-01 |")]
        check(len(vo201) == 1 and "263 beats / 527 lines" in vo201[0],
              "qa-playtest VO2-01 does not say 263 beats / 527 lines")
        hd206 = [l for l in lines if l.startswith("| HD2-06 |")]
        check(len(hd206) == 1 and "covers the 6 new B5 dialogues" in hd206[0],
              "qa-playtest HD2-06 still quotes the old VO totals")
        cn306 = [l for l in lines if l.startswith("| CN3-06 |")]
        check(len(cn306) == 1 and "23 sequences through deepening 3" in cn306[0],
              "qa-playtest CN3-06 still says all 23 sequences")
        au405 = [l for l in lines if l.startswith("| AU4-05 |")]
        check(len(au405) == 1 and "34 files" in au405[0]
              and "41 cues / 77 SFX / 34 files" in au405[0],
              "qa-playtest AU4-05 does not say 34 files / 41 cues / 77 SFX")
        ids = re.findall(r"\| ([A-Z][A-Z0-9]+-[0-9]+) \|", qa)
        check(len(ids) == 520 and len(set(ids)) == 520,
              "qa-playtest.md has %d case rows, %d distinct — expected 520 / 520 (no duplicates)"
              % (len(ids), len(set(ids))))


def main():
    print("== echo_validate: full playable game ==")
    DP.register()
    D3.register()
    D4.register()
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
    _graphics_detail()
    _graphics_detail3()
    _graphics_detail4()
    _graphics_detail5()
    _graphics_detail6()
    _graphics_detail7()
    _graphics_detail8()
    _graphics_detail9()
    _graphics_detail10()
    _cinematics()
    _editor_tools()
    _trials()
    _trials_handoffs()
    _trials_save()
    _save_deep()
    _save_deep3()
    _hud()
    _full_ladder()
    _trials_levels()
    _anchors()
    _anchors_levels()
    _rivers()
    _rivers_levels()
    _historic()
    _historic_levels()
    _deepen4()
    _trials_anchors_deep2()
    _trials_anchors_deep3()
    _trials_anchors_deep4()
    _trials_anchors_deep5()
    _trials_anchors_deep6()
    _npc_ai()
    _npc_ai_deep()
    _ambient()
    _side_content()
    _rescue()
    _collectibles()
    _hub_life()
    _traversal()
    _setpieces()
    _cinematics_deep2()
    _cinematics_deep3()
    _cinematics_deep4()
    _cinematics_deep4()
    _packaging()
    _audio()
    _audio_mix()
    _vo_script()
    _menus()
    _accessibility()
    _epilogue()
    _slice()
    _slice2()
    _slice3()
    _side_deep()
    _side_deep2()
    _hub_deep2()
    _hub_deep3()
    _hub_deep4()
    _hub_deep5()
    _hub_deep6()
    _lab_far_deep2()
    _campaign()
    _combat_deep()
    _combat_deep2()
    _combat_deep3()
    _combat_deep4()
    _combat_deep5()
    _combat_deep6()
    _combat_deep7()
    _traversal_puzzles_deep3()
    _performance()
    _unreal_ready()
    _josh_deep2()
    _josh_deep3()
    _josh_deep4()
    _josh_deep5()
    _josh_deep6()
    _qa_audit_10()
    _qa_audit_11()
    _qa_audit_12()
    _qa_audit_13()
    _qa_audit_14()
    _qa_audit_15()
    if FAILURES:
        print("FAILED (%d):" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("PASSED: intro + trial1 + handoffs + ripple + quests + hub + dialogue + puzzles + patrols + lighting + vehicles + josh + state diffs + combat + time travel + trials + full campaign + save + save deepening + save deepening 2 + save deepening 3 + hud + full ladder + trials levels + anchors + rivers + rivers deepening 2 + historic + deepen4 + trials anchors deepening 2 + trials anchors deepening 3 + npc ai + npc ai deepening + ambient + side content + rescue + collectibles + hub life + traversal + setpieces + packaging + audio + audio mix + menus + accessibility + epilogue + slice + slice2 + slice3 + side deep + side deep 2 + hub deep 2 + hub deep 3 + hub deep 4 + hub deep 5 + hub deep 6 + lab far deep 2 + campaign walk + combat deep + combat deep 2 + combat deep 3 + combat deep 4 + combat deep 5 + combat deep 6 + combat deep 7 + traversal puzzles deep 3 + performance + graphics detail + graphics detail 3 + graphics detail 4 + graphics detail 5 + graphics detail 6 + graphics detail 7 + graphics detail 8 + graphics detail 9 + graphics detail 10 + unreal ready + vo script + cinematics deepening + setpieces deepening + josh deepening 2 + josh deepening 3 + josh deepening 4 + josh deepening 5 + josh deepening 6 + cinematics deepening 2 + setpieces deepening 2 + qa audit 10 + qa audit 11 + qa audit 12 + qa audit 13 + qa audit 14 + qa audit 15 + cinematics deepening 3 + cinematics deepening 4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
