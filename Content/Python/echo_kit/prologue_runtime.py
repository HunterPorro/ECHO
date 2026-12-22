"""Prologue Play-In-Editor director - 'The Unveiling' as a playable chapter, without a single Blueprint.

Runs as an editor Slate tick callback while you Play-In-Editor on L_Prologue_Gala (it ignores every other
map). The beats, the assistant's path and every line are data (prologue_beats.py); the pure logic (the walk,
the crowd score, the line schedules) is plain Python so the offline tests drive it.

    import echo_kit.prologue_runtime as D; D.start()     # Content/Python/init_unreal.py does this
    D.status()     D.skip()     D.pick(0)     D.stop()

You are Dr. Rivers (the template character in his suit). The cast Rivers at the lectern is hidden while you
play and comes back for the reveal cinematic.
    P01 red carpet     stand on the photo mark (hold)
    P02 walk and talk  your assistant walks you in; she waits whenever you fall behind (FOLLOW_NEAR)
    (any time on P02/P03: stand beside a guest for an optional conversation)
    P03 Isabella       talk to her: one choice (keys 1 / 2); she insists you stay either way
    P04 the speech     at the lectern: three timed choices (keys 1 / 2) that move the crowd
    P05 the reveal     LSA_Prologue_Unveiling from its reveal shot, the orders counter, Isabella leaves,
                       then Chapter 1 opens (L_Ch1_LakeHouse) if it's built (P_OPEN_CH1)
Choices: press 1 or 2. If the editor can't read the keys, or you wait PB.CHOICE_SECONDS, the default is taken.
From the console, D.pick(0) / D.pick(1) answers the open choice.
"""
import math
import time

import unreal

from . import prologue_beats as PB
from . import play_assets as PA
from . import settings as S
from . import trial1_runtime as TR

MAP_KEY = "L_Prologue_Gala"
STATE = {"cb": None, "world": None, "errors": 0}
KEYS = (("One", "NumPadOne"), ("Two", "NumPadTwo"))


# =========================================================================== pure logic (offline-tested)
def speech_score(picks):
    """Crowd points for the speech choices made (index per prompt)."""
    total = 0
    for (_prompt, options, _default), pick in zip(PB.SPEECH, picks):
        total += options[pick][2]
    return total


def conversation_script(name, pick):
    """Every line of a conversation for a choice, in order (Rivers' own line included)."""
    conv = PB.CONVERSATIONS[name]
    _prompt, options, _default = conv["choice"]
    said, reply = options[pick]
    return list(conv["opening"]) + ["Rivers: \"%s\"" % said, reply] + list(conv["closing"])


def assistant_step(d, player_xy, dt, near=None, speed=None):
    """New distance along the assistant's path: she walks while you're close, waits when you aren't."""
    near = float(near if near is not None else PB.FOLLOW_NEAR)
    speed = float(speed if speed is not None else PB.ASSISTANT_SPEED)
    x, y, _i, fin = PB.walk_along(PB.ASSISTANT_PATH, d)
    if fin:
        return d
    if math.hypot(player_xy[0] - x, player_xy[1] - y) <= near:
        return min(d + speed * dt, PB.path_length(PB.ASSISTANT_PATH))
    return d


def reveal_seconds():
    end = max(v[1] for v in getattr(S, "GALA_SHOTS", {"wide": (696, 768)}).values())
    return max(0.0, (end - PB.REVEAL_FROM_FRAME) / float(S.FPS))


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


def _say(w, text, seconds=4.0, color=(1.0, 0.86, 0.55), key=None):
    TR._say(w, text, seconds, color, key)


def _first(w, tag):
    got = TR._tagged(w, tag)
    return got[0] if got else None


def _key_down(w, names):
    try:
        pc = unreal.GameplayStatics.get_player_controller(w, 0)
    except Exception:
        return False
    for n in names:
        try:
            k = unreal.Key()
            k.set_editor_property("key_name", unreal.Name(n))
            if pc.is_input_key_down(k):
                return True
        except Exception:
            STATE["keys_ok"] = False
            return False
    return False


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


def drive_cast(pawn):
    """Idle / walk / run for the player's avatar, by speed (a no-op without one)."""
    if STATE.get("cast"):
        from . import people_real as PE
        PE.drive_pawn(pawn, *STATE["cast"])


def _dress_pawn(pawn):
    """In play, Rivers: his scanned avatar if imported, else the template character in his suit."""
    TR.frame_player(pawn, *S.P_CAMERA)
    if not getattr(S, "P_RIVERS_SUIT", True):
        return
    from . import people_real as PE                  # here, not at the top: it pulls in the asset modules
    PE.forget_pawns()
    STATE["cast"] = ("DrRivers", False)
    if PE.drive_pawn(pawn, *STATE["cast"]):
        return
    STATE["cast"] = None
    try:
        comp = pawn.get_component_by_class(unreal.SkeletalMeshComponent)
        for name in ("MI_Fabric_RiversSuit", "MI_Fabric_Charcoal"):
            path = S.MAT_DIR + "/" + name
            if PA.exists(path):
                m = PA.load(path)
                for i in range(max(1, int(comp.get_num_materials()))):
                    comp.set_material(i, m)
                break
    except Exception as exc:
        unreal.log_warning("[ECHO P] dressing Rivers: %s" % exc)


def _unveiling_player(w):
    lsa = _first(w, "P.Unveiling")
    if lsa is None:
        return None
    try:
        return lsa.sequence_player
    except Exception:
        try:
            return lsa.get_sequence_player()
        except Exception:
            return None


# =========================================================================== lines and choices
def _queue(lines, delay=0.0, spacing=3.6):
    now = time.time()
    q = STATE.setdefault("queue", [])
    start = max([t for t, _ in q] + [now]) if q else now
    for i, line in enumerate(lines):
        q.append((start + delay + i * spacing, line))


def _tick_queue(w):
    q = STATE.get("queue") or []
    now = time.time()
    while q and q[0][0] <= now:
        _t, line = q.pop(0)
        if line:                                   # None is a pause
            _say(w, line, 5.0, (0.92, 0.92, 1.0), key="line")
    return not q


def _ask(prompt, options, default, on_pick):
    STATE["choice"] = {"prompt": prompt, "options": options, "default": default, "on_pick": on_pick,
                       "t0": time.time()}


def _tick_choice(w):
    ch = STATE.get("choice")
    if ch is None:
        return
    text = "  ".join("[%d] %s" % (i + 1, o) for i, o in enumerate(ch["options"]))
    _say(w, text, 2.5, (1.0, 0.95, 0.6), key="choice")
    pick = STATE.pop("forced_pick", None)
    if pick is None:
        for i, names in enumerate(KEYS[:len(ch["options"])]):
            if _key_down(w, names):
                pick = i
                break
    if pick is None and time.time() - ch["t0"] >= PB.CHOICE_SECONDS:
        pick = ch["default"]
    if pick is not None:
        STATE["choice"] = None
        STATE.setdefault("picks", []).append(pick)
        ch["on_pick"](w, pick)


# =========================================================================== optional guests
def nearest_side_talk(p, done):
    """The guest conversation the player is standing beside and hasn't had yet, or None."""
    for t in PB.SIDE_TALKS:
        if t["id"] not in done and math.hypot(p[0] - t["pos"][0], p[1] - t["pos"][1]) <= PB.SIDE_RADIUS:
            return t
    return None


def _start_side(w, t):
    STATE["side"] = "opening"
    STATE.setdefault("side_done", set()).add(t["id"])
    _freeze(w, True)
    _queue(t["opening"])

    def picked(w2, i):
        _prompt, options, _d = t["choice"]
        _queue(["Rivers: \"%s\"" % options[i][0], options[i][1]] + list(t["closing"]) + [None], delay=0.3)
        STATE["side"] = "closing"
    prompt, options, default = t["choice"]
    STATE["pending_ask"] = (prompt, [o[0] for o in options], default, picked)


def _tick_side(w, b, p, dt):
    """True while a guest conversation owns the frame (the main beat waits)."""
    if STATE.get("side") is None:
        if b["id"] not in PB.SIDE_BEATS or STATE.get("phase") is not None:
            return False
        t = nearest_side_talk(p, STATE.get("side_done", ()))
        if t is None:
            STATE["side_hold"] = 0.0
            return False
        STATE["side_hold"] = STATE.get("side_hold", 0.0) + dt
        _say(w, "%s..." % t["name"], 0.3, key="hold")
        if STATE["side_hold"] < PB.SIDE_HOLD:
            return False
        STATE["side_hold"] = 0.0
        _start_side(w, t)
        return True
    if STATE["side"] == "opening" and _tick_queue(w) and STATE.get("pending_ask"):
        STATE["side"] = "choosing"
        _ask(*STATE.pop("pending_ask"))
    elif STATE["side"] == "closing" and _tick_queue(w):
        STATE["side"] = None
        _freeze(w, False)
    return True


# =========================================================================== beats
def _beat():
    i = STATE.get("beat", 0)
    return PB.BEATS[i] if 0 <= i < len(PB.BEATS) else None


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    STATE["hold"] = 0.0
    STATE["beat_t0"] = time.time()
    STATE["phase"] = None
    if b.get("on_start"):
        _say(w, b["on_start"], 6.0, (0.85, 0.9, 1.0))
    if b.get("objective"):
        _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")
    if b["id"] == "P02":
        STATE["assist_d"] = 0.0
        STATE["assist_line"] = 0


def _complete(w, b):
    STATE.setdefault("done", set()).add(b["id"])
    if b.get("on_done"):
        _say(w, b["on_done"], 5.0, (0.85, 0.9, 1.0))
    STATE["beat"] += 1
    _start_beat(w)


def _place_assistant(w, x, y, yaw):
    a = _first(w, "P.Assistant")
    if a is not None:
        TR._place(a, x, y, 0.0, yaw)


def _tick_follow(w, b, p, dt):
    d0 = STATE.get("assist_d", 0.0)
    d = assistant_step(d0, p[:2], dt)
    STATE["assist_d"] = d
    x, y, idx, fin = PB.walk_along(PB.ASSISTANT_PATH, d)
    nxt = PB.ASSISTANT_PATH[min(idx + 1, len(PB.ASSISTANT_PATH) - 1)]
    yaw = math.degrees(math.atan2(nxt[1] - y, nxt[0] - x)) if not fin else math.degrees(math.atan2(p[1] - y, p[0] - x))
    _place_assistant(w, x, y, yaw)
    k = STATE.get("assist_line", 0)
    while k < len(PB.ASSISTANT_LINES) and idx >= PB.ASSISTANT_LINES[k][0]:
        _say(w, PB.ASSISTANT_LINES[k][1], 6.0, (0.9, 0.92, 1.0), key="assist")
        k += 1
    STATE["assist_line"] = k
    if fin and math.hypot(p[0] - x, p[1] - y) < 380.0:
        _complete(w, b)
    elif d == d0 and not fin:
        _say(w, "She's waiting for you.", 1.0, (0.7, 0.8, 0.9), key="wait")


def _tick_talk(w, b, p):
    trig = PB.TRIGGERS[b["trigger"]]
    if STATE["phase"] is None:
        if inside(p, trig):
            STATE["phase"] = "opening"
            _freeze(w, True)
            conv = PB.CONVERSATIONS[trig[5]["conversation"]]
            _queue(conv["opening"])

            def picked(w2, i):
                _prompt, options, _d = conv["choice"]
                _queue(["Rivers: \"%s\"" % options[i][0], options[i][1]] + list(conv["closing"]) + [None], delay=0.3)
                STATE["phase"] = "closing"
            STATE["pending_ask"] = (conv["choice"][0], [o[0] for o in conv["choice"][1]], conv["choice"][2], picked)
        return
    if STATE["phase"] == "opening" and _tick_queue(w) and STATE.get("pending_ask"):
        _ask(*STATE.pop("pending_ask"))
        STATE["phase"] = "choosing"
    elif STATE["phase"] == "closing" and _tick_queue(w):
        _freeze(w, False)
        _complete(w, b)


def _tick_speech(w, b, p):
    trig = PB.TRIGGERS[b["trigger"]]
    if STATE["phase"] is None:
        if inside(p, trig):
            STATE["phase"] = "speaking"
            STATE["speech_i"] = 0
            STATE["speech_picks"] = []
            TR._teleport(w, TR._pawn(w), (S.RIVERS_POS[0], S.RIVERS_POS[1], PB.STAGE_H, 180.0))
            _freeze(w, True)
            _next_speech_prompt(w)
        return
    if STATE["phase"] == "between" and _tick_queue(w):
        if STATE["speech_i"] >= len(PB.SPEECH):
            _say(w, PB.crowd_reaction(speech_score(STATE["speech_picks"])), 4.0, (1.0, 0.9, 0.6), key="crowd")
            STATE["phase"] = "done"
            STATE["speech_done_t"] = time.time()
        else:
            _next_speech_prompt(w)
    elif STATE["phase"] == "done" and time.time() - STATE["speech_done_t"] > 2.5:
        _complete(w, b)


def _next_speech_prompt(w):
    prompt, options, default = PB.SPEECH[STATE["speech_i"]]

    def picked(w2, i):
        said, reaction, _pts = options[i]
        STATE["speech_picks"].append(i)
        STATE["speech_i"] += 1
        _queue(["Rivers: \"%s\"" % said, reaction, None], spacing=PB.SPEECH_LINE_SECONDS)
        STATE["phase"] = "between"
    _ask(prompt, [o[0] for o in options], default, picked)
    STATE["phase"] = "choosing"


def _tick_reveal(w, b):
    if STATE["phase"] is None:
        STATE["phase"] = "film"
        STATE["reveal_t0"] = time.time()
        TR._show([TR._pawn(w)], False)
        TR._show(TR._tagged(w, "P.Rivers"), True)
        pl = _unveiling_player(w)
        played = False
        if pl is not None:
            try:
                params = unreal.MovieSceneSequencePlaybackParams()
                params.set_editor_property("position_type", unreal.MovieScenePositionType.TIME)
                params.set_editor_property("time", PB.REVEAL_FROM_FRAME / float(S.FPS))
                pl.set_playback_position(params)
            except Exception:
                pass                                   # plays from the top instead
            try:
                pl.play()
                played = True
            except Exception as exc:
                _say(w, "could not play the reveal: %s" % exc, 5.0, (1, 0.5, 0.4))
        if not played:
            _say(w, "LSA_Prologue_Unveiling not found - rebuild the gala (-Stages all). The cover comes off...",
                 5.0, (1, 0.6, 0.4))
            STATE["reveal_t0"] = time.time() - reveal_seconds()
        return
    t = time.time() - STATE["reveal_t0"] - reveal_seconds()
    if t < 0:
        return
    if STATE["phase"] == "film":
        STATE["phase"] = "after"
        TR._show(TR._tagged(w, "P.Rivers"), False)
        TR._show([TR._pawn(w)], True)
    line = PB.line_at(PB.AFTER_REVEAL, t)
    if line and line != STATE.get("after_line"):
        STATE["after_line"] = line
        _say(w, line, 6.0, (1.0, 0.92, 0.7), key="after")
        if "slips out" in line:
            TR._show(TR._tagged(w, "P.Isabella"), False, collide=False)
    if t >= PB.END_SECONDS and not STATE.get("complete"):
        STATE["complete"] = True
        STATE.setdefault("done", set()).add(b["id"])
        _open_chapter1(w)


def _open_chapter1(w):
    if not getattr(S, "P_OPEN_CH1", True):
        return
    try:
        if not PA.exists(S.CH1_MAP_PATH):
            _say(w, "Chapter 1 isn't built yet (setup.ps1 -Stages ch1).", 8.0, (1, 0.8, 0.5))
            return
        unreal.GameplayStatics.open_level(w, unreal.Name(S.CH1_MAP_NAME))
    except Exception as exc:
        _say(w, "could not open Chapter 1: %s" % exc, 6.0, (1, 0.5, 0.4))


# =========================================================================== tick
def _reset(w):
    STATE.update({"world": w, "beat": 0, "hold": 0.0, "done": set(), "queue": [], "choice": None, "picks": [],
                  "phase": None, "complete": False, "assist_d": 0.0, "assist_line": 0, "after_line": None,
                  "walk_speed": None, "keys_ok": True, "pending_ask": None, "side": None, "side_hold": 0.0,
                  "side_done": set()})
    TR.STATE.setdefault("msgs", {})
    TR._show(TR._tagged(w, "P.Rivers"), False, collide=False)
    TR._show(TR._tagged(w, "P.Isabella"), True, collide=True)
    x, y = PB.ASSISTANT_START
    _place_assistant(w, x, y, 0.0)
    pawn = TR._pawn(w)
    if pawn is not None:
        _dress_pawn(pawn)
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
    dt = max(0.0, min(float(dt), 0.1))
    if STATE.get("cast"):
        drive_cast(pawn)
    _tick_choice(w)
    if STATE.get("choice") is not None:
        return
    b = _beat()
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    if _tick_side(w, b, p, dt):
        return
    kind = PB.TRIGGERS[b["trigger"]][0]
    trig = PB.TRIGGERS[b["trigger"]]
    if kind == "hold":
        if inside(p, trig):
            need = float(trig[5].get("hold", 1.5))
            STATE["hold"] += dt
            _say(w, "%s...  %d%%" % (trig[4], min(100, int(100 * STATE["hold"] / need))), 0.3, key="hold")
            if STATE["hold"] >= need:
                _complete(w, b)
        else:
            STATE["hold"] = 0.0
    elif kind == "follow":
        _tick_follow(w, b, p, dt)
    elif kind == "talk":
        _tick_talk(w, b, p)
    elif kind == "speech":
        _tick_speech(w, b, p)
    elif kind == "reveal":
        _tick_reveal(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO P] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# =========================================================================== API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO P] Prologue director armed (Play-In-Editor on %s)" % S.MAP_NAME)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO P] could not arm the director: %s" % exc)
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
    unreal.log("[ECHO P] " + s)
    return s


def pick(i):
    """Answer the open choice from the console (0 = first option)."""
    STATE["forced_pick"] = int(i)
    return status()


def skip():
    w = _world()
    b = _beat()
    if w is not None and b is not None:
        STATE["choice"] = None
        STATE["queue"] = []
        STATE["side"] = None
        _freeze(w, False)
        if b["id"] == "P05":
            STATE["phase"] = "after"
            STATE["reveal_t0"] = time.time() - reveal_seconds() - PB.END_SECONDS
        else:
            _complete(w, b)
    return status()
