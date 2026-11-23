"""Optional anchor chapters Play-In-Editor director — A2, A3, A4.

Runs as an editor Slate tick callback while you Play-In-Editor on any
Anchor map (L_Anchor_Bodega2010 / L_Anchor_RobberyNight /
L_Anchor_Chicago1900s). It reads the pawn's position against the
trigger volumes in anchors_beats.py, exactly like the Trials director,
and walks one chapter at a time, in order.

    import echo_kit.anchors_runtime as D; D.start()   # init_unreal.py arms it
    D.status()                    # current anchor / beat / state
    D.start_chapter("A2")         # jump to an anchor (its map must be loaded)
    D.choose(1) / D.choose("warn")
    D.link("flicker_door", "cased") / D.pick("capone_file")
    D.skip()

Beat kinds (data in anchors_beats.py, logic in the shared systems):
    objective / hold / checklist / dialogue / sight / collectible
        as in quest_runtime.py
    shift        a RETURN, not a ripple: anchors are observation, not
                 edits, so the director does NOT play a timeline
                 ripple and does NOT advance the S-ladder. It
                 teleports the player to the return point and hands
                 back to ch. 13b on L_Josh_FAR — load that map to
                 continue. The trigger extra {"return": True} marks it.
    stealth      a Detection zone (combat.py): suspicion rises while a
                 guard can see you; 100% = the beat resets to its
                 checkpoint (a retry, never a death).
    puzzle       a PuzzleSession (puzzles.py): D.link / D.pick.

Chapter order and returns (anchors_beats.RETURN_TO):
    A2 The Robbery Day -> 13b (the field rig, L_Josh_FAR)
    A3 The Crowded Night -> 13b
    A4 Capone's Chicago -> 13b
All three are optional, unlocked when Josh builds the field rig in
ch. 13b. They do not set gs.chapter — Josh stays on 13b — and they
never change the timeline state: the entry state in
anchors_beats.CHAPTERS is the era the anchor is set in, not a state
the player arrives in. The one exception is A3B.7: trying to warn
Isabella touches a fixed point (time_travel.FIXED_POINTS) and snaps
Josh back with +25 headache, by design — that is the chapter's point.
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
from . import anchors_beats as AB
from . import deepen4 as D4

# The Sprint 4 registrations (choice effects, the A2B.7b puzzle, new
# patrols, beat lights, micro-ripples) live in deepen4.py — the shared
# systems are owned by the parallel reconciling tranche right now.
# Merged here, at import time, so the sessions below see them.
D4.register()

ANCHORS_DIRECTOR_AUTOSTART = os.environ.get("ECHO_ANCHORS_DIRECTOR", "1") != "0"

CHAPTER_ORDER = ["A2", "A3", "A4"]
ANCHOR_MAPS = (AB.MAP_A2, AB.MAP_A3, AB.MAP_A4)

AMBIENT_PATROLS = {
    AB.MAP_A2: {"Dad": "anchors_dad", "YoungerJosh": "anchors_young_josh",
                "Regular": "anchors_regular"},
    AB.MAP_A3: {"Robber1": "anchors_robber1", "Robber2": "anchors_robber2",
                "SquadLeader": "anchors_squad", "Medic": "anchors_medic"},
    AB.MAP_A4: {"NeighbourBoy": "anchors_boy", "SquadAgent": "anchors_agent",
                "Landlady": "anchors_landlady"},
}

# Guards the stealth beats watch for, in order — first one found wins.
STEALTH_GUARDS = ("Robber1", "Robber2", "SquadAgent", "NeighbourBoy", "Dad")

STATE = {"cb": None, "world": None, "chapter": None, "beat": None,
         "hold": {}, "checklist_done": set(), "inside": set(),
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
    if not any(m in name or m in path for m in ANCHOR_MAPS):
        return None
    return w


def _map_of(w):
    try:
        name = w.get_name()
    except Exception:
        return None
    for m in ANCHOR_MAPS:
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
            unreal.log("[ECHO ANCHORS] " + text)
    unreal.log("[ECHO ANCHORS] " + text)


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
def _activate_chapter(w, chapter, announce=True):
    gs = GS.get_state()
    if chapter not in AB.CHAPTERS:
        return False
    _map, _sid, _who = AB.CHAPTERS[chapter]
    # Anchors do NOT set gs.chapter and do NOT move the timeline state:
    # Josh stays on ch. 13b, and the anchor is observation, not an edit.
    gs.flags.add("anchor_%s_open" % chapter.lower())
    STATE["chapter"] = chapter
    STATE["map"] = _map
    b = AB.next_beat(chapter, gs.completed_beats)
    if b is None:
        return _advance_chapter(w)
    STATE["beat"] = b["id"]
    STATE["checklist_done"] = set()
    STATE["hold"] = {}
    if announce:
        _say(w, "ANCHOR — chapter %s, %s. Play as %s. Observation only: nothing here changes the timeline." % (
            chapter, _map, _who), 8.0, (0.9, 0.95, 1.0))
    _start_beat(w)
    return True


def _advance_chapter(w):
    gs = GS.get_state()
    cur = STATE["chapter"]
    nxt = AB.RETURN_TO.get(cur)
    if cur is not None:
        gs.flags.add("anchor_%s_complete" % cur.lower())
    if nxt is None:
        STATE["chapter"] = None
        STATE["beat"] = None
        _say(w, "Anchors complete.", 8.0, (0.65, 0.95, 0.65))
        GS.save_shared()
        return False
    _say(w, "%s complete. Back to chapter %s on %s — load that map to continue." % (
        cur, nxt, AB.RETURN_MAP), 8.0, (0.65, 0.95, 0.65))
    STATE["chapter"] = None
    STATE["beat"] = None
    GS.save_shared()
    return True


def _start_beat(w):
    b = AB.beat(STATE["beat"])
    if b is None:
        return
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["detection"] = None
    trig = AB.TRIGGERS.get(b["trigger"])
    if trig and trig[0] == "stealth":
        STATE["detection"] = CB.Detection()
    try:
        from . import anchors_levels as ALv
        LT.apply_beat(w, b["map"], b["id"], ALv.LIGHTS.get(b["map"], []))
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
    # Beat effects (anchors_beats.BEAT_EFFECTS): micro-ripples, flags,
    # and the A3B.7 fixed-point snap-back.
    fx = AB.BEAT_EFFECTS.get(b["id"], {})
    if fx.get("fixed_point"):
        _ok, msg = TT.touch_fixed_point(gs, fx["fixed_point"])
        _say(w, msg, 6.0, (1.0, 0.5, 0.45))
    if fx.get("micro_ripple"):
        aid, action = fx["micro_ripple"]
        _ok, msg = TT.micro_ripple(gs, aid, action)
        _say(w, msg, 6.0, (0.65, 0.95, 0.65))
    if fx.get("flag"):
        gs.flags.add(fx["flag"])
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.65, 0.95, 0.65))
    GS.save_shared()
    nxt = AB.next_beat(b["chapter"], gs.completed_beats)
    if nxt is None:
        _advance_chapter(w)
    else:
        STATE["beat"] = nxt["id"]
        STATE["checklist_done"] = set()
        STATE["hold"] = {}
        _start_beat(w)


# ----------------------------------------------------------------------------------- tick
def _reset(w):
    GS.load_shared()
    gs = GS.get_state()
    STATE.update({"world": w, "hold": {}, "checklist_done": set(), "inside": set(),
                  "msgs": {}, "choice": None, "puzzle": None,
                  "detection": None, "ambient": {},
                  "map": _map_of(w)})
    chapter = None
    for aid in CHAPTER_ORDER:
        if not AB.next_beat(aid, gs.completed_beats) is None:
            chapter = aid
            break
    for qid in gs.erased_quests():
        _say(w, "ERASED: %s — its timeline is gone." % qid, 6.0, (1.0, 0.5, 0.45))
    _say(w, "Anchors, %s. Headache %.0f." % (gs.timeline_sid, gs.headache), 6.0, (0.9, 0.95, 1.0))
    if chapter is None:
        _say(w, "All three anchors are done. Back to ch. 13b on %s." % AB.RETURN_MAP, 6.0, key="obj")
        return
    _activate_chapter(w, chapter, announce=False)
    _say(w, "ANCHOR chapter %s — %s" % (chapter, AB.CHAPTERS[chapter][0]), 6.0, key="obj")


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
    b = AB.beat(STATE["beat"])
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in AB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    entries = AB.CHECKLIST.get(b["id"], [])
    if entries:
        for tid, label in entries:
            if tid in entered:
                STATE["checklist_done"].add(tid)
                _say(w, "%s  (%d/%d)" % (label, len(STATE["checklist_done"]), len(entries)),
                     3.0, (0.65, 0.95, 0.65))
        if len(STATE["checklist_done"]) >= len(entries):
            _complete(w, b)
        return

    trig = AB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    kind = trig[0]
    if kind == "dialogue":
        if b["trigger"] in entered and STATE["choice"] is None:
            raw = AB.DIALOGUE.get(b["id"], [])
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
            # Anchor return: no ripple, no state change — just the
            # teleport and the hand-back to ch. 13b.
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
            unreal.log_warning("[ECHO ANCHORS] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO ANCHORS] anchors director armed (Play-In-Editor on the Anchor maps)")
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO ANCHORS] could not arm the director: %s" % exc)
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
    b = AB.beat(STATE["beat"])
    s = "anchors ch %s | beat %s (%s) | state %s | headache %.0f | choice %s | puzzle %s" % (
        STATE["chapter"] or "-", b["id"] if b else "-",
        b["name"] if b else "none", gs.timeline_sid, gs.headache,
        STATE["choice"].beat_id if STATE["choice"] else "-",
        STATE["puzzle"].beat_id if STATE["puzzle"] else "-")
    unreal.log("[ECHO ANCHORS] " + s)
    return s


def choose(which):
    w = _world()
    b = AB.beat(STATE["beat"])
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
    b = AB.beat(STATE["beat"])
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


def pick(file_id):
    w = _world()
    session = STATE["puzzle"]
    b = AB.beat(STATE["beat"])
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
        unreal.log_warning("[ECHO ANCHORS] start Play-In-Editor on an Anchor map first")
        return False
    return _activate_chapter(w, chapter)


def skip():
    w = _world()
    b = AB.beat(STATE["beat"])
    if w is not None and b is not None:
        _complete(w, b)
    return status()
