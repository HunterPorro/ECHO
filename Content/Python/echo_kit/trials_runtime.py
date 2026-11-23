"""Trials 2-7 Play-In-Editor director — chapters 6b, 6c, T4, T5, T6, T7.

Runs as an editor Slate tick callback while you Play-In-Editor on any
Trials map (L_Trial2_* / L_Trial3_* / L_Trial4_* / L_Trial5_* /
L_Trial6_* / L_Trial7_*). It reads the pawn's position against the
trigger volumes in trials_beats.py, exactly like the Josh director,
and walks one chapter at a time, in order.

    import echo_kit.trials_runtime as D; D.start()   # init_unreal.py arms it
    D.status()                    # current chapter / beat / state
    D.start_chapter("6b")         # jump to a chapter (its map must be loaded)
    D.choose(1) / D.choose("save_child")
    D.link("clue_gas", "arsonist") / D.pick("councilman")
    D.fire(True)                  # combat beats
    D.drive(0.5) / D.brake()      # the ch. 6c getaway car (scaffolded)
    D.skip()

Beat kinds (data in trials_beats.py, logic in the shared systems):
    objective / hold / checklist / dialogue / sight / collectible
        as in quest_runtime.py
    shift        a ripple trigger: the director plays the ripple
                 (timeline_runtime.begin_ripple) from the CURRENT
                 shared state to the trigger's `to` state, teleports
                 the player, and advances the shared state via
                 state_diffs.apply_diff() — so a player who reaches
                 ch. 7 from S1b (Trials 2/3 played) ripples S1b -> S2,
                 not S1 -> S2. The trigger's `ripple` tuple names the
                 intended move; the director uses the live state as
                 the `from`, and the validator checks the intended
                 move is a ladder step.
    combat       a staged Firefight (combat.py): D.fire(True/False)
    stealth      a Detection zone (combat.py): suspicion rises while a
                 guard can see you; 100% = the beat resets to its
                 checkpoint (a retry, never a death).
    puzzle       a PuzzleSession (puzzles.py): D.link / D.pick.
    vehicle      a DriveSession (vehicles.py): the ch. 6c getaway.
                 SCAFFOLDING — no BP_GetawayCar asset exists yet, so
                 the beat falls back to a walk objective and says so.

Chapter order and returns (trials_beats.RETURN_TO):
    6b Trial 2 -> 6c Trial 3 -> 7 (Josh arc, L_Josh_Riverside)
    T4 -> 11b (the Severed Line, Josh)   T5 -> 12 (Recruited)
    T6 -> 13c (No Place Like Home)       T7 -> 15 (Eyes in the Sky)
T4-T7 are interludes: they are unlocked when Josh reaches the chapter
that experiences their ripple, and they hand the player back there.
No trial touches a fixed point (time_travel.FIXED_POINTS) — Isabella,
Cortaz, Capone, Khan, Ava and Rivers are never targets here.
"""
import os
import time

import unreal

from . import combat as CB
from . import deepen3 as D3
from . import dialogue as DLG
from . import game_state as GS
from . import hud as HUD
from . import lighting as LT
from . import patrols as PT
from . import puzzles as PZ
from . import state_diffs as SD
from . import timeline as TL
from . import timeline_runtime as TR
from . import trials_beats as TB
from . import vehicles as VH

# The Sprint 3 deepening registrations (choice effects, new puzzles,
# patrols, beat lights) live in deepen3.py — dialogue.py / puzzles.py /
# patrols.py / lighting.py are owned by the parallel tranches, so this
# director merges them at import time, same as intro_runtime does for
# deepen.py. Idempotent; safe to re-import.
D3.register()

TRIALS_DIRECTOR_AUTOSTART = os.environ.get("ECHO_TRIALS_DIRECTOR", "1") != "0"

CHAPTER_ORDER = ["6b", "6c", "T4", "T5", "T6", "T7"]
TRIALS_MAPS = (TB.MAP_T2, TB.MAP_T3, TB.MAP_T4, TB.MAP_T5, TB.MAP_T6, TB.MAP_T7)

AMBIENT_PATROLS = {
    TB.MAP_T2: {"Tyler": "trials_tyler", "John": "trials_john"},
    TB.MAP_T3: {"Assistant": "trials_assistant"},
    TB.MAP_T7: {"Aide": "trials_aide"},
}

STATE = {"cb": None, "world": None, "chapter": None, "beat": None,
         "hold": {}, "checklist_done": set(), "inside": set(),
         "msgs": {}, "errors": 0, "choice": None, "puzzle": None,
         "fight": None, "detection": None, "drive": None,
         "ambient": {}, "map": None}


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
    if not any(m in name or m in path for m in TRIALS_MAPS):
        return None
    return w


def _map_of(w):
    try:
        name = w.get_name()
    except Exception:
        return None
    for m in TRIALS_MAPS:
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
            unreal.log("[ECHO TRIALS] " + text)
    unreal.log("[ECHO TRIALS] " + text)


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
        actors = list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name("T.NPC." + name)) or [])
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
    if chapter not in TB.CHAPTERS:
        return False
    _map, sid, _who = TB.CHAPTERS[chapter]
    if gs.timeline_sid != sid:
        # Forward through the diff only; never reset backwards — a
        # player arriving via a detour keeps the live state.
        try:
            if TL.ORDER.index(sid) > TL.ORDER.index(gs.timeline_sid):
                SD.apply_diff(gs, sid)
            # else: live state is ahead of the entry state — keep it.
        except Exception:
            gs.timeline_sid = sid
    gs.set_chapter(chapter)
    STATE["chapter"] = chapter
    STATE["map"] = _map
    b = TB.next_beat(chapter, gs.completed_beats)
    if b is None:
        return _advance_chapter(w)
    STATE["beat"] = b["id"]
    STATE["checklist_done"] = set()
    STATE["hold"] = {}
    if announce:
        _say(w, "TRIAL — chapter %s, %s. Play as %s." % (chapter, _map, _who), 8.0, (0.9, 0.95, 1.0))
    _start_beat(w)
    return True


def _advance_chapter(w):
    gs = GS.get_state()
    cur = STATE["chapter"]
    nxt = TB.RETURN_TO.get(cur)
    if nxt is None:
        STATE["chapter"] = None
        STATE["beat"] = None
        _say(w, "Trials complete.", 8.0, (0.65, 0.95, 0.65))
        GS.save_shared()
        return False
    # Interludes return to a Josh chapter; 6b -> 6c stays in the trials
    # director; 6c -> 7 hands off to the Josh arc.
    if cur == "6b":
        _map, _sid, _who = TB.CHAPTERS[nxt]
        _say(w, "TRIAL 2 complete. Next: Trial 3 on %s — load that map to continue." % _map,
             8.0, (0.65, 0.95, 0.65))
        gs.set_chapter(nxt)
        gs.flags.add("trial2_complete")
        STATE["chapter"] = nxt
        STATE["beat"] = None
        GS.save_shared()
        return True
    if cur == "6c":
        gs.set_chapter("7")
        gs.flags.add("trial3_complete")
        gs.flags.add("trials_2_3_complete")
        _say(w, "TRIAL 3 complete. S1b Rivers' City. Next: chapter 7 on L_Josh_Riverside — load that map to continue.",
             8.0, (0.65, 0.95, 0.65))
        STATE["chapter"] = None
        STATE["beat"] = None
        GS.save_shared()
        return True
    # T4-T7: hand back to the Josh chapter that experiences the ripple.
    from . import josh_beats as JB
    _map, _sid, _who = JB.CHAPTERS[nxt]
    gs.set_chapter(nxt)
    gs.flags.add("trial_%s_complete" % cur.lower())
    _say(w, "%s complete. Back to chapter %s on %s — load that map to continue." % (cur, nxt, _map),
         8.0, (0.65, 0.95, 0.65))
    STATE["chapter"] = None
    STATE["beat"] = None
    GS.save_shared()
    return True


def _start_beat(w):
    b = TB.beat(STATE["beat"])
    if b is None:
        return
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["fight"] = None
    STATE["detection"] = None
    STATE["drive"] = None
    trig = TB.TRIGGERS.get(b["trigger"])
    if trig and trig[0] == "combat":
        STATE["fight"] = CB.Firefight(trig[5].get("shooter", "squad"), trig[5].get("waves", [1]))
    if trig and trig[0] == "stealth":
        STATE["detection"] = CB.Detection()
    if trig and trig[0] == "vehicle":
        STATE["drive"] = VH.DriveSession()
    try:
        from . import trials_levels as TLv
        LT.apply_beat(w, b["map"], b["id"], TLv.LIGHTS.get(b["map"], []))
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
    STATE["fight"] = None
    STATE["detection"] = None
    STATE["drive"] = None
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.65, 0.95, 0.65))
    GS.save_shared()
    nxt = TB.next_beat(b["chapter"], gs.completed_beats)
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
                  "msgs": {}, "choice": None, "puzzle": None, "fight": None,
                  "detection": None, "drive": None, "ambient": {},
                  "map": _map_of(w)})
    chapter = gs.chapter if gs.chapter in TB.CHAPTERS else "6b"
    for qid in gs.erased_quests():
        _say(w, "ERASED: %s — its timeline is gone." % qid, 6.0, (1.0, 0.5, 0.45))
    _say(w, "Trials, %s. FAR trust %d. Headache %.0f." % (
        gs.timeline_sid, gs.far_trust, gs.headache), 6.0, (0.9, 0.95, 1.0))
    _activate_chapter(w, chapter, announce=False)
    _say(w, "TRIAL chapter %s — %s" % (chapter, TB.CHAPTERS[chapter][0]), 6.0, key="obj")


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
    b = TB.beat(STATE["beat"])
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in TB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    entries = TB.CHECKLIST.get(b["id"], [])
    if entries:
        for tid, label in entries:
            if tid in entered:
                STATE["checklist_done"].add(tid)
                _say(w, "%s  (%d/%d)" % (label, len(STATE["checklist_done"]), len(entries)),
                     3.0, (0.65, 0.95, 0.65))
        if len(STATE["checklist_done"]) >= len(entries):
            _complete(w, b)
        return

    trig = TB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    kind = trig[0]
    if kind == "dialogue":
        if b["trigger"] in entered and STATE["choice"] is None:
            raw = TB.DIALOGUE.get(b["id"], [])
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
            ripple = (trig[5] or {}).get("ripple")
            if ripple:
                _from = GS.get_state().timeline_sid
                _to = ripple[1]
                plan = TR.begin_ripple(w, _from, _to, trig[1])
                SD.apply_diff(GS.get_state(), _to)
                for line in TR.ripple_log_lines(plan):
                    _say(w, line, 6.0, color=(0.9, 0.95, 1.0))
            _teleport(w, pawn, trig[5]["to"])
            _complete(w, b)
        return
    if kind == "collectible":
        if b["trigger"] in entered:
            for a in _tagged(w, "T.Collectible"):
                try:
                    a.set_actor_hidden_in_game(True)
                except Exception:
                    pass
            _complete(w, b)
        return
    if kind == "combat":
        if STATE["fight"] is not None and STATE["fight"].done:
            _complete(w, b)
        return
    if kind == "vehicle":
        if b["trigger"] in entered:
            _say(w, "SCAFFOLDING: no getaway vehicle asset yet (BP_GetawayCar, laptop step). "
                    "The chase is a walk objective until it lands.", 6.0, color=(1.0, 0.7, 0.4))
            _complete(w, b)
        return
    if kind == "stealth":
        det = STATE["detection"]
        if det is not None and b["trigger"] in now_in:
            guard = _npc_actor(w, "Guard1") or _npc_actor(w, "SquadGuard1")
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
            unreal.log_warning("[ECHO TRIALS] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO TRIALS] trials director armed (Play-In-Editor on the Trials maps)")
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO TRIALS] could not arm the director: %s" % exc)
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
    b = TB.beat(STATE["beat"])
    s = "trials ch %s | beat %s (%s) | state %s | headache %.0f | fight %s | choice %s | puzzle %s" % (
        STATE["chapter"] or "-", b["id"] if b else "-",
        b["name"] if b else "none", gs.timeline_sid, gs.headache,
        "wave %d" % STATE["fight"].wave if STATE["fight"] else "-",
        STATE["choice"].beat_id if STATE["choice"] else "-",
        STATE["puzzle"].beat_id if STATE["puzzle"] else "-")
    unreal.log("[ECHO TRIALS] " + s)
    return s


def choose(which):
    w = _world()
    b = TB.beat(STATE["beat"])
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
    b = TB.beat(STATE["beat"])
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
    b = TB.beat(STATE["beat"])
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


def fire(hit):
    w = _world()
    b = TB.beat(STATE["beat"])
    fight = STATE["fight"]
    if fight is None or b is None:
        _say(w, "No firefight is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = fight.fire(bool(hit))
    _say(w, msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if fight.done:
        _complete(w, b)
    return ok


def drive(throttle=0.5):
    """T3B.6: set the drive throttle (0..1). Only matters if the vehicle exists."""
    w = _world()
    d = STATE["drive"]
    if d is None:
        _say(w, "No drive is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    return d.update(0.1, throttle=max(0.0, min(1.0, float(throttle))))


def brake():
    """T3B.6: stop the car (throttle 0, brake on)."""
    w = _world()
    d = STATE["drive"]
    if d is None:
        _say(w, "No drive is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    return d.update(0.1, throttle=0.0, brake=True)


def start_chapter(chapter):
    w = _world()
    if w is None:
        unreal.log_warning("[ECHO TRIALS] start Play-In-Editor on a Trials map first")
        return False
    return _activate_chapter(w, chapter)


def skip():
    w = _world()
    b = TB.beat(STATE["beat"])
    if w is not None and b is not None:
        _complete(w, b)
    return status()
