"""Quest Play-In-Editor director — the hub's open-world layer.

Runs as an editor Slate tick callback while you Play-In-Editor on
L_Hub_Lakemont (it ignores every other map). It reads the pawn's position
against the trigger volumes in quest_beats.py, exactly like Trial 1's
director, and walks one quest chain at a time.

    import echo_kit.quest_runtime as D; D.start()     # init_unreal.py arms it
    D.quests()                    # list what is available in this state
    D.start_quest("Q_FAR_POSTERS")# run that chain
    D.status()                    # current quest / beat / FAR trust
    D.stop()

One quest is active at a time (the hub is open-world, but a quest chain
is linear). When a chain finishes, the director picks the next unfinished
quest available in the current timeline state and announces it. A quest
whose state has passed is expired: the director says so plainly and the
quest lands in the Erased log (game_state.py / quests.py).

Mechanics (all data in quest_beats.py):
    objective    walk into the trigger
    hold         stand in the trigger for the listed seconds
    checklist    enter each listed trigger once (posters, scouts, echoes)
    dialogue     prints the choices, records the FIRST option as the v0.1
                 pick (same placeholder as intro_runtime.py) — a real
                 choice widget is a laptop task
    sight        Timeline Sight: hold, +headache (1 per second held)
    collectible  pick up the object (the prototype)
    shift        the seam opens; the player is teleported to the ghost lab

FAR trust is derived from completed quests (quests.far_trust); S3a needs
>= 3. Completing a quest writes the shared campaign state
(game_state.py) and saves it to Saved/ECHO_game_state.json.
"""
import os
import time

import unreal

from . import game_state as GS
from . import quest_beats as QB
from . import quests as Q
from . import settings as S

QUEST_DIRECTOR_AUTOSTART = os.environ.get("ECHO_QUEST_DIRECTOR", "1") != "0"

STATE = {"cb": None, "world": None, "active": None, "beat": None,
         "hold": {}, "checklist_done": set(), "inside": set(),
         "msgs": {}, "errors": 0}
MAP_KEY = "L_Hub"


def _world():
    try:
        w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    except Exception:
        return None
    if w is None:
        return None
    try:
        if MAP_KEY not in w.get_name() and MAP_KEY not in str(w.get_path_name()):
            return None
    except Exception:
        return None
    return w


def _tagged(w, tag):
    try:
        return list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name(tag)) or [])
    except Exception:
        return []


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
            unreal.log("[ECHO QUEST] " + text)
    unreal.log("[ECHO QUEST] " + text)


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


# ----------------------------------------------------------------------------------- quests
def available_quests():
    """Unfinished quests available in the current timeline state."""
    gs = GS.get_state()
    done = gs.quests_done
    return [q for q in Q.quests_available_in(gs.timeline_sid) if q["id"] not in done]


def _activate(w, qid, announce=True):
    gs = GS.get_state()
    q = next((x for x in Q.QUESTS if x["id"] == qid), None)
    if q is None:
        return False
    if gs.timeline_sid not in q["available_in"]:
        _say(w, "QUEST EXPIRED: %s is gone in %s. It is in the Erased log." % (q["name"], gs.timeline_sid),
             6.0, (1.0, 0.5, 0.45))
        return False
    b = QB.next_beat(qid, gs.completed_beats)
    if b is None:
        return False
    STATE["active"] = qid
    STATE["beat"] = b["id"]
    STATE["checklist_done"] = set()
    STATE["hold"] = {}
    if announce:
        _say(w, "QUEST: %s — %s" % (q["name"], q["summary"]), 8.0, (0.9, 0.95, 1.0))
    _start_beat(w)
    return True


def _auto_activate(w):
    for q in available_quests():
        if _activate(w, q["id"]):
            return True
    STATE["active"] = None
    STATE["beat"] = None
    _say(w, "No quests left in this timeline state. The story continues in the next chapter.",
         6.0, (0.9, 0.95, 1.0))
    return False


def _start_beat(w):
    b = QB.beat(STATE["beat"])
    if b is None:
        return
    if b.get("on_start"):
        _say(w, b["on_start"], 5.0, (0.85, 0.9, 1.0))
    _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")


def _complete(w, b):
    gs = GS.get_state()
    gs.complete_beat(b["id"])
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.65, 0.95, 0.65))
    q = next((x for x in Q.QUESTS if x["id"] == b["quest"]), None)
    nxt = QB.next_beat(b["quest"], gs.completed_beats)
    if nxt is None and q is not None:
        gs.complete_quest(q["id"])
        GS.save_shared()
        _say(w, "QUEST COMPLETE: %s — %s (FAR trust %d)" % (q["name"], q["reward"], gs.far_trust),
             8.0, (0.65, 0.95, 0.65))
        _auto_activate(w)
    elif nxt is not None:
        STATE["beat"] = nxt["id"]
        STATE["checklist_done"] = set()
        STATE["hold"] = {}
        _start_beat(w)


# ----------------------------------------------------------------------------------- tick
def _reset(w):
    GS.load_shared()
    STATE.update({"world": w, "active": None, "beat": None, "hold": {},
                  "checklist_done": set(), "inside": set(), "msgs": {}})
    gs = GS.get_state()
    for qid in gs.erased_quests():
        q = next((x for x in Q.QUESTS if x["id"] == qid), None)
        if q is not None:
            _say(w, "ERASED: %s — its timeline is gone." % q["name"], 6.0, (1.0, 0.5, 0.45))
    _say(w, "Lakemont, %s. FAR trust %d. %d quest(s) available." % (
        gs.timeline_sid, gs.far_trust, len(available_quests())), 6.0, (0.9, 0.95, 1.0))
    _auto_activate(w)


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
    b = QB.beat(STATE["beat"])
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in QB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    # checklist entries: any entry of the current beat, in any order.
    # A checklist beat IS its entries — the single trigger is just the
    # first entry, so once the entries are handled we return.
    entries = QB.CHECKLIST.get(b["id"], [])
    if entries:
        for tid, label in entries:
            if tid in entered:
                STATE["checklist_done"].add(tid)
                _say(w, "%s  (%d/%d)" % (label, len(STATE["checklist_done"]), len(entries)),
                     3.0, (0.65, 0.95, 0.65))
        if len(STATE["checklist_done"]) >= len(entries):
            _complete(w, b)
        return

    trig = QB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    kind = trig[0]
    if kind == "dialogue":
        if b["trigger"] in entered:
            choices = QB.DIALOGUE.get(b["id"], [])
            if choices:
                pick = choices[0]
                _say(w, "CHOICE: %s" % pick[1], 5.0, (0.85, 0.9, 1.0))
                _say(w, pick[2], 5.0, (0.85, 0.9, 1.0))
                GS.get_state().complete_beat(b["id"], pick[0])
            _complete(w, b)
        return
    if kind == "shift":
        if b["trigger"] in now_in:
            _teleport(w, pawn, trig[5]["to"])
            _complete(w, b)
        return
    if kind == "collectible":
        if b["trigger"] in entered:
            for a in _tagged(w, "Q.Collectible"):
                try:
                    a.set_actor_hidden_in_game(True)
                except Exception:
                    pass
            _complete(w, b)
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


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO QUEST] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO QUEST] quest director armed (Play-In-Editor on %s)" % QB.MAP_HUB)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO QUEST] could not arm the director: %s" % exc)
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
    b = QB.beat(STATE["beat"])
    s = "quest %s | beat %s (%s) | FAR trust %d | state %s | available %s" % (
        STATE["active"] or "-", b["id"] if b else "-",
        b["name"] if b else "none", gs.far_trust, gs.timeline_sid,
        ", ".join(q["id"] for q in available_quests()) or "-")
    unreal.log("[ECHO QUEST] " + s)
    return s


def quests():
    gs = GS.get_state()
    for q in Q.quests_available_in(gs.timeline_sid):
        done = "DONE" if q["id"] in gs.quests_done else "open"
        unreal.log("[ECHO QUEST] %s %s — %s (%s)" % (done, q["id"], q["name"], q["summary"]))
    return available_quests()


def start_quest(qid):
    w = _world()
    if w is None:
        unreal.log_warning("[ECHO QUEST] start Play-In-Editor on %s first" % QB.MAP_HUB)
        return False
    return _activate(w, qid)


def skip():
    w = _world()
    b = QB.beat(STATE["beat"])
    if w is not None and b is not None:
        _complete(w, b)
    return status()
