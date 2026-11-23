"""Rivers director — Play-In-Editor for the Rivers interludes (Nov 21, 2026).

Runs as an editor Slate tick callback while you Play-In-Editor on a
Rivers map (L_Rivers_Office / L_Anchor_RobberyNight / L_Intro_Lab).
It reads the pawn's position against the trigger volumes in
rivers_beats.py, exactly like the Anchors director, and walks one
interlude at a time, in order.

    import echo_kit.rivers_runtime as D; D.start()   # init_unreal.py arms it
    D.status()                    # current interlude / beat / state
    D.start_chapter("RV1")        # jump to an interlude (its map must be loaded)
    D.choose(1) / D.choose("give_order")
    D.link("unit_alpha", "flank_west") / D.place(2) / D.pick("signal_window")
    D.skip()

Beat kinds (data in rivers_beats.py, logic in the shared systems):
    objective / hold / dialogue / sight / collectible
        as in anchors_runtime.py
    shift        a RETURN, not a ripple: Rivers interludes are memories,
                 not edits, so the director does NOT play a timeline
                 ripple and does NOT advance the S-ladder. It teleports
                 the player to the return point and hands back to the
                 Josh chapter that unlocked the interlude — load that
                 map to continue. The trigger extra {"return": True}
                 marks it.
    stealth      a Detection zone (combat.py): suspicion rises while a
                 guard can see you; 100% = the beat resets to its
                 checkpoint (a retry, never a death).
    puzzle       a PuzzleSession (puzzles.py): D.link / D.place / D.pick.

Chapter order, unlocks, and returns (rivers_beats.UNLOCKS / RETURN_TO):
    RV1 The Founder -> Josh ch. 8   -> back to 8 on L_Josh_Riverside
    RV2 The City    -> Josh ch. 12  -> back to 12 on L_Josh_FAR
    RV3 The Ambush  -> Josh ch. 15  -> back to 15 on L_Josh_Campus
    RV4 The Letter  -> Josh ch. 19  -> back to 19 on L_Miami1989
    RV5 The Crackdown -> Josh ch. 16 -> back to 16 on L_Josh_Campus
    RV6 The Last Order -> Josh ch. 17 -> back to 17 on L_Josh_Campus
    RV7 The Ledger -> Josh ch. 18 -> back to 18 on L_Miami1989
All five are memory interludes, watched from the lab archive — so
they also need the field rig (ch. 13b, time_travel.travel_unlocked).
They do not set gs.chapter — Josh stays on the chapter that unlocked
them — and they never change the timeline state: the entry state in
rivers_beats.CHAPTERS is the era the memory is set in, not a state
the player arrives in. RV3B.6 reports the shot; nothing here touches
the isabella_death fixed point.
"""
import os
import time

import unreal

from . import combat as CB
from . import dialogue as DLG
from . import game_state as GS
from . import hud as HUD
from . import lighting as LT
from . import patrols as PT
from . import puzzles as PZ
from . import time_travel as TT
from . import rivers_beats as RB
from . import rivers_levels as RLv

RIVERS_DIRECTOR_AUTOSTART = os.environ.get("ECHO_RIVERS_DIRECTOR", "1") != "0"

CHAPTER_ORDER = ["RV1", "RV2", "RV3", "RV4", "RV5", "RV6", "RV7"]
RIVER_MAPS = (RB.MAP_OFFICE, RB.MAP_RV3, RB.MAP_RV4)

CHAPTER_NAMES = {"RV1": "The Founder", "RV2": "The City",
                 "RV3": "The Ambush", "RV4": "The Letter",
                 "RV5": "The Crackdown", "RV6": "The Last Order",
                 "RV7": "The Ledger"}

AMBIENT_PATROLS = {
    RB.MAP_OFFICE: {"Aide": "rivers_aide", "Guard": "rivers_guard",
                    "Assistant": "rivers_assistant"},
    # RV3 reuses the robbery-night ambient patrols (the robbers, the squad).
    RB.MAP_RV3: {"Robber1": "anchors_robber1", "Robber2": "anchors_robber2",
                 "SquadLeader": "anchors_squad", "Medic": "anchors_medic"},
    # RV4, the lab: no ambient patrols — the lab is empty at the end.
    RB.MAP_RV4: {},
}

# Guards the stealth beats watch for, in order — first one found wins.
STEALTH_GUARDS = ("Guard", "Assistant", "Robber1", "Robber2",
                  "SquadAgent", "NeighbourBoy", "Dad")

STATE = {"cb": None, "world": None, "chapter": None, "beat": None,
         "hold": {}, "inside": set(),
         "msgs": {}, "errors": 0, "choice": None, "puzzle": None,
         "detection": None, "ambient": {}, "map": None}


def _world():
    try:
        w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    except Exception:
        return None
    if w is None:
        return None
    try:
        name = w.get_name()
        path = str(w.get_path_name())
    except Exception:
        return None
    if not any(m in name or m in path for m in RIVER_MAPS):
        return None
    return w


def _map_of(w):
    try:
        name = w.get_name()
    except Exception:
        return None
    for m in RIVER_MAPS:
        if m in name:
            return m
    return None


def _say(w, text, seconds=4.0, color=(1.0, 0.86, 0.55), key=None):
    if not text:
        return
    now = time.time()
    k = key or text
    if STATE["msgs"].get(k, 0) > now:
        return
    STATE["msgs"][k] = now + min(seconds, 2.0)
    try:
        unreal.SystemLibrary.print_string(w, text, True, False, unreal.LinearColor(*color, 1.0), float(seconds))
    except Exception:
        try:
            unreal.SystemLibrary.print_string(w, text)
        except Exception:
            unreal.log("[ECHO RIVERS] " + text)
    unreal.log("[ECHO RIVERS] " + text)


def _pawn(w):
    try:
        return unreal.GameplayStatics.get_player_pawn(w, 0)
    except Exception:
        return None


def _teleport(w, pawn, xyz):
    x, y, z = xyz
    try:
        pawn.set_actor_location(unreal.Vector(x, y, z + 90.0), False, True)
    except Exception:
        pass


def _inside(p, trig):
    _k, c, size, _b, _t, _e = trig
    return all(abs(p[i] - c[i]) <= size[i] / 2.0 for i in range(3))


def _npc_actor(w, name):
    try:
        actors = list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name("A.NPC." + name)) or [])
    except Exception:
        return None
    return actors[0] if actors else None


def _set_pos(actor, pos):
    try:
        actor.set_actor_location(unreal.Vector(*pos), False, True)
    except Exception:
        pass


def _tick_patrols(w, pawn, dt):
    specs = AMBIENT_PATROLS.get(STATE["map"], {})
    for name, spec_name in specs.items():
        patrol = STATE["ambient"].get(name)
        if patrol is None:
            spec = PT.PATROLS[spec_name]
            patrol = STATE["ambient"][name] = PT.Patrol(spec["waypoints"], spec["mode"],
                                                        spec["speed"], spec["pause"])
        actor = _npc_actor(w, name)
        if actor is None:
            continue
        try:
            v = actor.get_actor_location()
            patrol.pos = (v.x, v.y, v.z)
        except Exception:
            pass
        pos, _status = patrol.step(dt)
        _set_pos(actor, pos)


# ----------------------------------------------------------------------------------- chapters
def _unlocked(gs, chapter):
    """Is this interlude open? Josh must have reached its unlock
    chapter, and the field rig (the archive) must exist."""
    if not GS.chapter_reached(gs.chapter, RB.UNLOCKS[chapter]):
        return False, "finish Josh chapter %s first" % RB.UNLOCKS[chapter]
    if not TT.travel_unlocked(gs):
        return False, "build the field rig (ch. 13b) first — the archive is where Josh watches these"
    return True, ""


def _activate_chapter(w, chapter, announce=True):
    gs = GS.get_state()
    if chapter not in RB.CHAPTERS:
        return False
    ok, why = _unlocked(gs, chapter)
    if not ok:
        _say(w, "%s is locked — %s." % (chapter, why), 6.0, (1.0, 0.7, 0.4))
        return False
    _map, _sid, _who = RB.CHAPTERS[chapter]
    # Rivers interludes do NOT set gs.chapter and do NOT move the
    # timeline state: Josh stays on the chapter that unlocked them,
    # and a memory is observation, not an edit.
    gs.flags.add("rivers_%s_open" % chapter.lower())
    STATE["chapter"] = chapter
    STATE["map"] = _map
    b = RB.next_beat(chapter, gs.completed_beats)
    if b is None:
        return _advance_chapter(w)
    STATE["beat"] = b["id"]
    STATE["hold"] = {}
    if announce:
        _say(w, "RIVERS — %s, %s. Play as %s. A memory: you cannot change it."
              % (chapter, CHAPTER_NAMES[chapter], _who), 8.0, (0.9, 0.95, 1.0))
    _start_beat(w)
    return True


def _advance_chapter(w):
    gs = GS.get_state()
    cur = STATE["chapter"]
    nxt = RB.RETURN_TO.get(cur)
    if cur is not None:
        gs.flags.add("rivers_%s_complete" % cur.lower())
    if nxt is None:
        STATE["chapter"] = None
        STATE["beat"] = None
        _say(w, "Rivers interludes complete.", 8.0, (0.65, 0.95, 0.65))
        GS.save_shared()
        return False
    _say(w, "%s complete. Back to chapter %s on %s — load that map to continue."
          % (cur, nxt, RB.RETURN_MAP[cur]), 8.0, (0.65, 0.95, 0.65))
    STATE["chapter"] = None
    STATE["beat"] = None
    GS.save_shared()
    return True


def _lights_for(map_name):
    """Beat lights for a Rivers map: the office has its own, RV3 reuses
    the robbery-night lights, RV4 reuses the lab lights."""
    if map_name == RB.MAP_OFFICE:
        return RLv.LIGHTS.get(map_name, [])
    if map_name == RB.MAP_RV3:
        from . import anchors_levels as ALv
        return ALv.LIGHTS.get(map_name, [])
    from . import intro_levels as ILv
    return ILv.LIGHTS.get(map_name, [])


def _start_beat(w):
    b = RB.beat(STATE["beat"])
    if b is None:
        return
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["detection"] = None
    trig = RB.TRIGGERS.get(b["trigger"])
    if trig and trig[0] == "stealth":
        STATE["detection"] = CB.Detection()
    try:
        LT.apply_beat(w, b["map"], b["id"], _lights_for(b["map"]))
    except Exception:
        pass
    if b.get("on_start"):
        _say(w, b["on_start"], 5.0, (0.85, 0.9, 1.0))
    _say(w, HUD.objective_note(b), 6.0, key="obj")


def _complete(w, b):
    gs = GS.get_state()
    gs.complete_beat(b["id"])
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["detection"] = None
    # Beat effects (rivers_beats.BEAT_EFFECTS): recording flags only.
    # No micro-ripples, no fixed points — memories are not edits.
    fx = RB.BEAT_EFFECTS.get(b["id"], {})
    if fx.get("flag"):
        gs.flags.add(fx["flag"])
        if b["id"] in ("RV1B.6", "RV2B.6", "RV4B.6", "RV5B.7", "RV6B.7", "RV7B.7"):
            _say(w, "Recording kept: %s" % fx["flag"], 5.0, (0.65, 0.95, 0.65))
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.65, 0.95, 0.65))
    GS.save_shared()
    nxt = RB.next_beat(b["chapter"], gs.completed_beats)
    if nxt is None:
        _advance_chapter(w)
    else:
        STATE["beat"] = nxt["id"]
        STATE["hold"] = {}
        _start_beat(w)


# ----------------------------------------------------------------------------------- tick
def _reset(w):
    GS.load_shared()
    gs = GS.get_state()
    STATE.update({"world": w, "hold": {}, "inside": set(),
                  "msgs": {}, "choice": None, "puzzle": None,
                  "detection": None, "ambient": {},
                  "map": _map_of(w)})
    chapter = None
    for cid in CHAPTER_ORDER:
        if RB.next_beat(cid, gs.completed_beats) is not None:
            ok, _why = _unlocked(gs, cid)
            if ok:
                chapter = cid
                break
    for qid in gs.erased_quests():
        _say(w, "ERASED: %s — its timeline is gone." % qid, 6.0, (1.0, 0.5, 0.45))
    _say(w, "Rivers interludes, %s. Headache %.0f." % (gs.timeline_sid, gs.headache),
         6.0, (0.9, 0.95, 1.0))
    if chapter is None:
        _say(w, "No Rivers interlude is open yet — finish Josh chapter 8 and build the field rig (ch. 13b).",
             6.0, key="obj")
        return
    _activate_chapter(w, chapter, announce=False)
    _say(w, "RIVERS chapter %s — %s" % (chapter, CHAPTER_NAMES[chapter]), 6.0, key="obj")


def _tick(dt):
    w = _world()
    if w is None:
        if STATE["world"] is not None:
            STATE["world"] = None
        return
    if STATE["world"] is None or STATE["world"] != w:
        _reset(w)
    pawn = _pawn(w)
    if pawn is None:
        return
    dt = max(0.0, min(float(dt), 0.1))
    _tick_patrols(w, pawn, dt)
    b = RB.beat(STATE["beat"])
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in RB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    trig = RB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    kind = trig[0]
    if kind == "dialogue":
        if b["trigger"] in entered and STATE["choice"] is None:
            raw = RB.DIALOGUE.get(b["id"], [])
            timed = (trig[5] or {}).get("timed")
            session = DLG.open_session(b["id"], raw, "tag_text_response", far_trust=GS.get_state().far_trust)
            if timed:
                session.timed_seconds = float(timed)
            STATE["choice"] = session
            for line in session.present_lines():
                _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
        elif STATE["choice"] is not None:
            auto = STATE["choice"].tick()
            if auto is not None:
                _say(w, "Timed out — default pick: %s" % auto["text"], 5.0, color=(1.0, 0.7, 0.4))
                _apply_choice(w, b, auto, timed_out=True)
        return
    if kind == "puzzle":
        if b["trigger"] in entered and STATE["puzzle"] is None:
            STATE["puzzle"] = PZ.open_session((trig[5] or {}).get("puzzle", b["id"]))
            for line in STATE["puzzle"].present_lines():
                _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
        return
    if kind == "shift":
        if b["trigger"] in now_in:
            # Rivers return: no ripple, no state change — just the
            # teleport and the hand-back to the Josh chapter.
            _teleport(w, pawn, trig[5]["to"])
            _complete(w, b)
        return
    if kind == "collectible":
        if b["trigger"] in entered:
            for a in _tagged(w, "A.Collectible"):
                try:
                    a.set_actor_hidden_in_game(True)
                except Exception:
                    pass
            _complete(w, b)
        return
    if kind == "stealth":
        det = STATE["detection"]
        if det is not None and b["trigger"] in now_in:
            guard = None
            for name in STEALTH_GUARDS:
                guard = _npc_actor(w, name)
                if guard is not None:
                    break
            seen = False
            if guard is not None:
                try:
                    gv = guard.get_actor_location()
                    seen = CB.can_see((gv.x, gv.y, gv.z), 0.0, p,
                                      in_cover=CB.in_cover(b["map"], p))
                except Exception:
                    seen = False
            level = det.step(dt, seen)
            if det.suspicion >= 100.0:
                _say(w, "SPOTTED. The beat resets to its checkpoint — try again, quieter.",
                     6.0, (1.0, 0.5, 0.45))
                det.reset()
                _teleport(w, pawn, b["checkpoint"][:3])
            elif int(det.suspicion) % 20 == 0 and det.suspicion > 0:
                _say(w, "Suspicion %d%% (%s)" % (int(det.suspicion), level), 1.0, key="susp")
            need = 3.0
            h = STATE["hold"].get(b["trigger"], 0.0) + dt
            STATE["hold"][b["trigger"]] = h
            if h >= need and det.suspicion < 100.0:
                STATE["hold"].pop(b["trigger"], None)
                _complete(w, b)
        else:
            STATE["hold"].pop(b["trigger"], None)
        return
    if b["trigger"] not in now_in:
        STATE["hold"].pop(b["trigger"], None)
        return
    if kind in ("hold", "sight"):
        need = float(trig[5].get("hold", 2.0))
        h = STATE["hold"].get(b["trigger"], 0.0) + dt
        STATE["hold"][b["trigger"]] = h
        _say(w, "%s...  %d%%" % (trig[4], min(100, int(100 * h / need))), 0.3, key="hold")
        if h >= need:
            STATE["hold"].pop(b["trigger"], None)
            if kind == "sight":
                GS.get_state().add_headache(need)
            _complete(w, b)
    else:  # objective
        _complete(w, b)


def _tagged(w, tag):
    try:
        return list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name(tag)) or [])
    except Exception:
        return []


def _apply_choice(w, b, choice, timed_out=False):
    effect = DLG.record_choice(GS.get_state(), b["id"], choice, timed_out=timed_out)
    _say(w, "CHOICE: %s" % choice["text"], 5.0, (0.85, 0.9, 1.0))
    _say(w, choice["response"], 5.0, (0.85, 0.9, 1.0))
    if effect.get("followup"):
        _say(w, effect["followup"], 5.0, color=(0.65, 0.95, 0.65))
    _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO RIVERS] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO RIVERS] rivers director armed (Play-In-Editor on the Rivers maps)")
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO RIVERS] could not arm the director: %s" % exc)
        return False


def stop():
    if STATE["cb"] is not None:
        try:
            unreal.unregister_slate_post_tick_callback(STATE["cb"])
        except Exception:
            pass
    STATE["cb"] = None
    STATE["world"] = None


def status():
    gs = GS.get_state()
    b = RB.beat(STATE["beat"])
    s = ("rivers ch %s | beat %s (%s) | state %s | headache %.0f | choice %s | puzzle %s"
         % (STATE["chapter"] or "-", b["id"] if b else "-",
            b["name"] if b else "none", gs.timeline_sid, gs.headache,
            STATE["choice"].beat_id if STATE["choice"] else "-",
            STATE["puzzle"].beat_id if STATE["puzzle"] else "-"))
    unreal.log("[ECHO RIVERS] " + s)
    return s


def choose(which):
    w = _world()
    b = RB.beat(STATE["beat"])
    session = STATE["choice"]
    if session is None or b is None:
        _say(w, "No dialogue choice is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    try:
        choice = session.pick(which)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return None
    _apply_choice(w, b, choice)
    return choice


def link(still_id, suspect_id):
    w = _world()
    session = STATE["puzzle"]
    b = RB.beat(STATE["beat"])
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    try:
        ok, msg = session.link(still_id, suspect_id)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return None
    _say(w, msg, 5.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if session.done:
        _complete(w, b)
    return ok


def place(number):
    w = _world()
    session = STATE["puzzle"]
    b = RB.beat(STATE["beat"])
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    try:
        ok, msg = session.place(number)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return None
    _say(w, msg, 5.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if session.done:
        _complete(w, b)
    return ok


def pick(file_id):
    w = _world()
    session = STATE["puzzle"]
    b = RB.beat(STATE["beat"])
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    try:
        ok, msg = session.pick(file_id)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return None
    _say(w, msg, 5.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if session.done:
        _complete(w, b)
    return ok


def puzzle():
    session = STATE["puzzle"]
    w = _world()
    if session is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    for line in session.present_lines():
        _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
    return session


def hint():
    session = STATE["puzzle"]
    w = _world()
    if session is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    msg = session.hint()
    _say(w, msg, 5.0, (0.85, 0.9, 1.0))
    return msg


def start_chapter(chapter):
    w = _world()
    if w is None:
        unreal.log_warning("[ECHO RIVERS] start Play-In-Editor on a Rivers map first")
        return False
    return _activate_chapter(w, chapter)


def skip():
    w = _world()
    b = RB.beat(STATE["beat"])
    if w is not None and b is not None:
        _complete(w, b)
    return status()
