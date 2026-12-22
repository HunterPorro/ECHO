"""Chapter 2 funeral Play-In-Editor director (L_Ch2_Funeral), without a single Blueprint.

    import echo_kit.ch2f_runtime as D; D.start()     # Content/Python/init_unreal.py does this
    D.status()     D.pick(1)     D.skip()     D.stop()

    F01 the rain     walk from the gate to the grave
    F02 the eulogy   at the lectern: three choices (keys 1 / 2), then it breaks on the script's line,
                     "I let some stupid car unveiling kill my wife."
    F03 the friend   under the oak by the path: one choice; then "Three weeks later." and the garage opens
Lines and choices are data in ch2f_beats.py. Unanswered choices take their default after CHOICE_SECONDS.
"""
import time

import unreal

from . import ch2f_beats as FB
from . import prologue_runtime as PR
from . import play_assets as PA
from . import settings as S
from . import trial1_runtime as TR

MAP_KEY = "L_Ch2_Funeral"
STATE = {"cb": None, "world": None, "errors": 0}


def inside(p, trig):
    _k, c, size, _b, _t, _e = trig
    return all(abs(p[i] - c[i]) <= size[i] / 2.0 for i in range(3))


# =========================================================================== engine access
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


def _say(w, text, seconds=5.0, color=(0.92, 0.92, 1.0), key=None):
    if text:
        TR._say(w, text, seconds, color, key)


def _fade(w, k):
    for a in TR._tagged(w, "F2.Fade"):
        try:
            a.set_editor_property("blend_weight", float(max(0.0, min(1.0, k))))
        except Exception:
            pass


def _freeze(w, frozen):
    mc = TR._move_comp(TR._pawn(w))
    if mc is None:
        return
    try:
        if frozen:
            if STATE.get("walk_speed") is None:
                STATE["walk_speed"] = mc.get_editor_property("max_walk_speed")
            mc.set_editor_property("max_walk_speed", 0.0)
        elif STATE.get("walk_speed") is not None:
            mc.set_editor_property("max_walk_speed", STATE["walk_speed"])
    except Exception:
        pass


# =========================================================================== lines and choices
def _queue(lines, spacing=None):
    """Lines one after another, `spacing` seconds apart; None is a pause."""
    spacing = FB.LINE_SECONDS if spacing is None else spacing
    q = STATE.setdefault("queue", [])
    start = (q[-1][0] + spacing) if q else time.time()
    for i, line in enumerate(lines):
        q.append((start + i * spacing, line))


def _tick_queue(w):
    q = STATE.get("queue") or []
    now = time.time()
    while q and q[0][0] <= now:
        _t, line = q.pop(0)
        _say(w, line, 5.5, key="line")
    return not q


def _ask(options, default, on_pick):
    STATE["choice"] = {"options": options, "default": default, "on_pick": on_pick, "t0": time.time()}


def _tick_choice(w):
    ch = STATE.get("choice")
    if ch is None:
        return False
    _say(w, "  ".join("[%d] %s" % (i + 1, o) for i, o in enumerate(ch["options"])), 2.5, (1.0, 0.95, 0.6),
         key="choice")
    pick = STATE.pop("forced_pick", None)
    if pick is None:
        for i, names in enumerate(PR.KEYS[:len(ch["options"])]):
            if PR._key_down(w, names):
                pick = i
                break
    if pick is None and time.time() - ch["t0"] >= FB.CHOICE_SECONDS:
        pick = ch["default"]
    if pick is not None:
        STATE["choice"] = None
        STATE.setdefault("picks", []).append(pick)
        ch["on_pick"](w, pick)
    return True


# =========================================================================== beats
def _beat():
    i = STATE.get("beat", 0)
    return FB.BEATS[i] if 0 <= i < len(FB.BEATS) else None


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    STATE["phase"] = None
    _say(w, b.get("on_start"), 6.0, (0.85, 0.9, 1.0))
    if b.get("objective"):
        _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")


def _complete(w, b):
    STATE.setdefault("done", set()).add(b["id"])
    _freeze(w, False)
    STATE["beat"] += 1
    if STATE["beat"] >= len(FB.BEATS):
        STATE["end_t0"] = time.time()
        return
    _start_beat(w)


def _next_eulogy(w):
    i = STATE["eulogy_i"]
    _prompt, options, default = FB.EULOGY[i]

    def picked(w2, k):
        STATE["eulogy_picks"].append(k)
        STATE["eulogy_i"] += 1
        _queue(["Rivers: \"%s\"" % options[k][0], options[k][1], None])
        STATE["phase"] = "speaking"
    _ask([o[0] for o in options], default, picked)


def _tick_eulogy(w, b, p):
    if STATE["phase"] is None:
        if inside(p, FB.TRIGGERS[b["trigger"]]):
            x, y, yaw = FB.MARKS["Lectern"]
            TR._teleport(w, TR._pawn(w), (x, y, 0.0, yaw))
            _freeze(w, True)
            STATE.update({"phase": "speaking", "eulogy_i": 0, "eulogy_picks": []})
            _next_eulogy(w)
        return
    if STATE["phase"] == "speaking" and _tick_queue(w):
        if STATE["eulogy_i"] < len(FB.EULOGY):
            _next_eulogy(w)
        else:
            STATE["phase"] = "break"
            _queue(list(FB.EULOGY_BREAK) + [None], spacing=5.0)
    elif STATE["phase"] == "break" and _tick_queue(w):
        _complete(w, b)


def _tick_friend(w, b, p):
    if STATE["phase"] is None:
        if inside(p, FB.TRIGGERS[b["trigger"]]):
            _freeze(w, True)
            STATE["phase"] = "opening"
            _queue(FB.FRIEND["opening"])
        return
    if STATE["phase"] == "opening" and _tick_queue(w):
        STATE["phase"] = "choosing"

        def picked(w2, k):
            said, reply = FB.FRIEND["choice"][k]
            _queue(["Rivers: \"%s\"" % said, reply] + list(FB.FRIEND["closing"]) + [None])
            STATE["phase"] = "closing"
        _ask([c[0] for c in FB.FRIEND["choice"]], FB.FRIEND["default"], picked)
    elif STATE["phase"] == "closing" and _tick_queue(w):
        _complete(w, b)


def _tick_end(w):
    t = time.time() - STATE["end_t0"]
    _fade(w, t / 2.0)
    line = None
    for t0, text in FB.END_LINES:
        if t >= t0:
            line = text
    if line and line != STATE.get("end_line"):
        STATE["end_line"] = line
        _say(w, line, 5.0, (1.0, 0.92, 0.8), key="end")
    if t >= FB.END_SECONDS and not STATE.get("complete"):
        STATE["complete"] = True
        _open_garage(w)


def _open_garage(w):
    if not getattr(S, "CH2F_OPEN_GARAGE", True):
        return
    try:
        if not PA.exists(S.CH2_MAP_PATH):
            _say(w, "The garage isn't built yet (setup.ps1 -Stages ch2).", 8.0, (1, 0.8, 0.5))
            return
        unreal.GameplayStatics.open_level(w, unreal.Name(S.CH2_MAP_NAME))
    except Exception as exc:
        _say(w, "could not open the garage: %s" % exc, 6.0, (1, 0.5, 0.4))


# =========================================================================== tick
def _reset(w):
    STATE.update({"world": w, "beat": 0, "done": set(), "queue": [], "choice": None, "picks": [], "phase": None,
                  "end_t0": None, "end_line": None, "complete": False, "walk_speed": None})
    TR.STATE.setdefault("msgs", {})
    _fade(w, 0.0)
    pawn = TR._pawn(w)
    if pawn is not None:
        PR._dress_pawn(pawn)
    _start_beat(w)


def _tick(dt):
    w = _world()
    if w is None:
        if STATE["world"] is not None:
            STATE["world"] = None
        return
    if STATE["world"] is None or STATE["world"] != w:
        _reset(w)
    pawn = TR._pawn(w)
    if pawn is None:
        return
    PR.drive_cast(pawn)
    if STATE.get("end_t0") is not None:
        _tick_end(w)
        return
    if _tick_choice(w):
        return
    b = _beat()
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    kind = FB.TRIGGERS[b["trigger"]][0]
    if kind == "objective":
        if inside(p, FB.TRIGGERS[b["trigger"]]):
            _complete(w, b)
    elif kind == "eulogy":
        _tick_eulogy(w, b, p)
    elif kind == "talk":
        _tick_friend(w, b, p)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO C2F] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# =========================================================================== API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO C2F] funeral director armed (Play-In-Editor on %s)" % S.CH2F_MAP_NAME)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO C2F] could not arm the director: %s" % exc)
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
    b = _beat()
    s = "beat %s (%s) | phase %s | picks %s | done %s" % (
        b["id"] if b else "-", b["name"] if b else "complete", STATE.get("phase"), STATE.get("picks"),
        sorted(STATE.get("done", [])))
    unreal.log("[ECHO C2F] " + s)
    return s


def pick(i):
    STATE["forced_pick"] = int(i)
    return status()


def skip():
    w = _world()
    b = _beat()
    if w is not None and b is not None:
        STATE["choice"] = None
        STATE["queue"] = []
        _complete(w, b)
    return status()
