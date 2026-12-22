"""Chapter 1 Play-In-Editor director - 'The Ride Home' without a single Blueprint.

Runs as an editor Slate tick callback while you Play-In-Editor on L_Ch1_LakeHouse (it ignores every
other map). The level carries tagged actors (chapter1.py); the beats, rooms and patrols are data
(ch1_beats.py). The pure logic (sight, patrol timing, beat rules) is plain Python, so the offline
tests drive it with fake actors.

    import echo_kit.ch1_runtime as D; D.start()     # Content/Python/init_unreal.py does this
    D.status()     D.skip()     D.stop()

Mechanics (settings.py, CH1_*):
    C00 the ride          plays LS_Ch1_Ride (the limo along Lakeshore Drive, subtitles from RIDE_LINES), keeps
                          Isabella hidden in the car, then hands control over at the limo door. skip() ends it;
                          CH1_PLAY_RIDE = False or env ECHO_CH1_SKIP_RIDE=1 starts at the door
    objective / hold      as in Trial 1 (the pills take CH1_HOLD_SECONDS['medicine'])
    the break-in (C03)    the patio glass shatters, a lightning strike, two robbers with torches walk in
    hide spots            inside one, keep still: they can't see you (moving fast next to one gives you away)
    sight                 a robber sees you in his room (or a room open to it, ROOM_SIGHT), inside his torch
                          cone (CH1_SIGHT_HALF_ANGLE) and range, or anywhere closer than CH1_SIGHT_NEAR.
                          Suspicion fills (closer = faster), the danger grade rises; at 100 -> checkpoint
    C04                   stay hidden CH1_HIDE_SECONDS while they search the kitchen around you
    C06 the heel          hold inside the ambush zone while Robber 2 has you
    C07                   'She saw us. KILL HER.' - a scripted loss: fade, one shot, the chapter card
    C08                   (CH1_PLAY_HOMECOMING) Chapter 2 opens here: the fade lifts on Rivers at the limo door,
                          11 PM, the door open, her shoe by it. Entering the foyer fades to black for good;
                          the lines never show her. Ends on the Chapter 2 card.
    storm                 lightning every CH1_LIGHTNING_EVERY s (two strikes and a decay), thunder after it;
                          a flash stretches their sight (CH1_FLASH_SIGHT_BONUS);
                          the fireplace flickers
"""
import math
import os
import random
import time

import unreal

from . import ch1_beats as CB
from . import play_assets as PA
from . import settings as S
from . import trial1_runtime as TR

MAP_KEY = "L_Ch1"
STATE = {"cb": None, "world": None, "errors": 0}
_rng = random.Random(7)
ROOM_SIGHT = {   # a robber standing in key sees into these rooms (open-plan sightlines)
    "great": {"great", "kitchen", "foyer"}, "kitchen": {"kitchen", "great"}, "foyer": {"foyer", "great"},
    "terrace": {"terrace", "great"}, "hall": {"hall", "great"}, "bedroom": {"bedroom"}, "study": {"study"},
    "closet": {"closet", "foyer"}, "pantry": {"pantry", "kitchen"}, "drive": {"drive"},
}
FLASH = [(0.0, 1.0), (0.06, 0.12), (0.13, 0.85), (0.22, 0.25), (0.4, 0.08), (0.75, 0.0)]


# =========================================================================== pure logic (offline-tested)
def sees(robber_xy, robber_yaw, player_xy, player_hidden, player_speed, rng=None, half=None, near=None, flash=0.0):
    """Can this robber see the player? Returns 0 (no) or a 0..1 strength (1 = point blank).
    flash (0..1, the lightning) lights the whole house: longer range and a wider look."""
    flash = max(0.0, min(1.0, float(flash or 0.0)))
    rng = float(rng if rng is not None else S.CH1_SIGHT_RANGE) * (1.0 + S.CH1_FLASH_SIGHT_BONUS * flash)
    half = min(170.0, float(half if half is not None else S.CH1_SIGHT_HALF_ANGLE) * (1.0 + S.CH1_FLASH_SIGHT_BONUS * flash))
    near = float(near if near is not None else S.CH1_SIGHT_NEAR)
    dx, dy = player_xy[0] - robber_xy[0], player_xy[1] - robber_xy[1]
    d = math.hypot(dx, dy)
    if player_hidden:
        # still in a hiding place: invisible, unless you move fast right next to him
        return 1.0 if (d < near * 0.5 and player_speed > S.CH1_HIDDEN_MOVE_SPEED) else 0.0
    if d < near:
        return 1.0
    if d > rng:
        return 0.0
    rr, pr = CB.room_at(*robber_xy), CB.room_at(*player_xy)
    if rr is None or pr is None or pr not in ROOM_SIGHT.get(rr, {rr}):
        return 0.0
    ang = math.degrees(math.atan2(dy, dx))
    diff = abs((ang - robber_yaw + 180.0) % 360.0 - 180.0)
    if diff > half:
        return 0.0
    return max(0.15, 1.0 - d / rng)


def flash_level(t):
    """Lightning intensity 0..1, t seconds after a strike (piecewise-linear over FLASH)."""
    if t < 0 or t >= FLASH[-1][0]:
        return 0.0
    for (t0, a), (t1, b) in zip(FLASH, FLASH[1:]):
        if t0 <= t < t1:
            return a + (b - a) * (t - t0) / (t1 - t0)
    return 0.0


def robber_pos(st, speed=None):
    """(x, y, yaw, finished) for a robber state {'points', 't', 'loops'}."""
    speed = float(speed or S.CH1_ROBBER_SPEED)
    pts = st["points"]
    dur = CB.patrol_duration(pts, speed)
    t = st["t"]
    if st["loops"] and dur > 0:
        t = t % dur
    x, y, yaw, _moving, fin = CB.path_point(pts, t, speed)
    return x, y, yaw, (fin and not st["loops"])


def in_hide(p):
    return any(_inside(p, CB.TRIGGERS[h]) for h in CB.HIDE_IDS)


def _inside(p, trig):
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


def _set_intensity(actor, value):
    try:
        actor.light_component.set_intensity(float(value))
    except Exception:
        try:
            actor.get_component_by_class(unreal.LightComponent).set_intensity(float(value))
        except Exception:
            pass


def _ppv_weight(w, tag, value):
    a = _first(w, tag)
    if a is not None:
        try:
            a.set_editor_property("blend_weight", float(max(0.0, min(1.0, value))))
        except Exception:
            pass


def _cue(w, name, volume=1.0, once=True):
    """Same cue table as Trial 1 (catalog sounds with a 'cue'); silent if not fetched."""
    played = STATE.setdefault("cues", set())
    if once and name in played:
        return
    played.add(name)
    snd = TR._cue_sound(name)
    if snd is None:
        return
    try:
        unreal.GameplayStatics.play_sound2d(w, snd, float(volume))
    except Exception as exc:
        unreal.log_warning("[ECHO C1] play %s: %s" % (name, exc))


def _dress_pawn(pawn):
    """In play, Isabella: her scanned avatar if imported, else Quinn in the red gown."""
    TR.frame_player(pawn, *S.CH1_CAMERA)
    if not getattr(S, "CH1_ISABELLA_MESH", True):
        return
    from . import people_real as PR                  # here, not at the top: it pulls in the asset modules
    PR.forget_pawns()
    STATE["cast"] = ("Isabella", True)
    if PR.drive_pawn(pawn, "Isabella", True):
        return
    try:
        comp = pawn.get_component_by_class(unreal.SkeletalMeshComponent)
        mesh = None
        for p in getattr(S, "QUINN_MESH_PATHS", []):
            if PA.exists(p):
                mesh = PA.load(p)
                break
        if mesh is not None:
            try:
                comp.set_skeletal_mesh_asset(mesh)
            except Exception:
                comp.set_skeletal_mesh(mesh)
        gown = S.MAT_DIR + "/MI_Gown_Red"
        if PA.exists(gown):
            g = PA.load(gown)
            for i in range(max(1, int(comp.get_num_materials()))):
                comp.set_material(i, g)
    except Exception as exc:
        unreal.log_warning("[ECHO C1] dressing Isabella: %s" % exc)


# =========================================================================== beats
def _beat():
    i = STATE.get("beat", 0)
    return CB.BEATS[i] if 0 <= i < len(CB.BEATS) else None


def _robber_actor(w, name):
    return _first(w, "C1.Robber." + name)


def _show_robbers(w, visible):
    for name in ("Robber1", "Robber2"):
        TR._show(TR._tagged(w, "C1.Robber." + name), visible, collide=False)
        TR._show(TR._tagged(w, "C1.Torch." + name), visible)


def _break_glass(w):
    if STATE.get("broken"):
        return
    STATE["broken"] = True
    TR._show(TR._tagged(w, "C1.PatioGlass"), False, collide=False)
    TR._show(TR._tagged(w, "C1.Shards"), True)
    _cue(w, "glass", 1.0)
    STATE["flash_t0"] = time.time()
    STATE["thunder_at"] = time.time() + 0.6


def _set_patrols(w, b, from_start=False):
    for name, key in b["robbers"].items():
        st = STATE["robbers"].setdefault(name, {"points": [], "t": 0.0, "loops": False, "key": None, "pos": None})
        if key is None:
            st.update({"key": None, "points": [], "t": 0.0, "loops": False})
            continue
        pts = list(CB.PATROLS[key])
        if key.startswith("grab_") or from_start or st.get("pos") is None:
            pass                                   # teleport to the patrol's first point
        else:
            x, y = st["pos"][0], st["pos"][1]
            pts = [(x, y, 0.0)] + pts              # walk on from where he is (no popping)
        st.update({"key": key, "points": pts, "t": 0.0, "loops": CB.loops(key)})


# --------------------------------------------------------------------------- C00 the ride home
def ride_enabled():
    return bool(getattr(S, "CH1_PLAY_RIDE", True)) and os.environ.get("ECHO_CH1_SKIP_RIDE", "") not in ("1", "true")


def ride_seconds():
    return float(S.CH1_RIDE_FRAMES) / float(getattr(S, "FPS", 24))


def call_lines(pick, at):
    """(seconds, line) pairs for the rest of the phone call, answered with option `pick` at `at` seconds."""
    said, reply = CB.RIDE_CALL["options"][pick]
    gap = CB.RIDE_CALL["spacing"]
    return [(at, "Isabella: \"%s\"" % said), (at + gap, reply), (at + 2 * gap, CB.RIDE_CALL["closing"])]


def ride_line(t, extra=()):
    """The subtitle showing t seconds into the ride (None before the first)."""
    line = None
    for t0, text in sorted(list(CB.RIDE_LINES) + list(extra), key=lambda e: e[0]):
        if t >= t0:
            line = text
    return line


def _ride_player(w):
    lsa = _first(w, "C1.Ride")
    if lsa is None:
        return None
    try:
        return lsa.sequence_player
    except Exception:
        try:
            return lsa.get_sequence_player()
        except Exception:
            return None


def _start_ride(w):
    if not ride_enabled():
        return False
    pl = _ride_player(w)
    if pl is None:
        _say(w, "LSA_Ch1_Ride not found - rebuild with -Stages ch1 (starting at the limo door)", 5.0, (1, 0.5, 0.4))
        return False
    try:
        pl.play()
    except Exception as exc:
        _say(w, "could not play the ride: %s" % exc, 5.0, (1, 0.5, 0.4))
        return False
    STATE["ride_t0"] = time.time()
    STATE["ride_line"] = None
    STATE["ride_hidden"] = False
    STATE["call"] = []
    STATE.pop("forced_pick", None)
    return True


def _tick_call(w, t):
    """The one choice on the ride: show it for its window, take 1 / 2 or the default."""
    c = CB.RIDE_CALL
    if STATE.get("call") or t < c["at"]:
        return
    from . import prologue_runtime as P              # its key reading; imported here to keep modules acyclic
    pick = STATE.pop("forced_pick", None)
    if pick is None:
        for i, names in enumerate(P.KEYS[:len(c["options"])]):
            if P._key_down(w, names):
                pick = i
                break
    if pick is None and t >= c["at"] + c["window"]:
        pick = c["default"]
    if pick is None:
        text = "  ".join("[%d] %s" % (i + 1, o[0]) for i, o in enumerate(c["options"]))
        _say(w, text, 0.5, (1.0, 0.95, 0.6), key="choice")
    else:
        STATE["call"] = call_lines(pick, t)


def _stop_ride(w):
    if STATE.get("ride_t0") is None:
        return
    STATE["ride_t0"] = None
    pl = _ride_player(w)
    if pl is not None:
        try:
            pl.go_to_end_and_stop()
        except Exception:
            try:
                pl.stop()
            except Exception:
                pass
    p = TR._pawn(w)
    TR._show([p], True)
    if p is not None:
        TR._teleport(w, p, CB.beat("C00")["checkpoint"])


def _tick_ride(w, b):
    t = time.time() - STATE["ride_t0"]
    _tick_call(w, t)
    line = ride_line(t, STATE.get("call") or ())
    if line and line != STATE.get("ride_line"):
        STATE["ride_line"] = line
        _say(w, line, 5.0, (0.9, 0.92, 1.0), key="ride")
    p = TR._pawn(w)
    if p is not None:
        if not STATE.get("ride_hidden"):
            TR._show([p], False)                    # the pawn may spawn a tick after the ride starts
            STATE["ride_hidden"] = True
        TR._teleport(w, p, b["checkpoint"])         # keep her in the car until it stops
    if t >= ride_seconds() + 0.25:
        _complete(w, b)


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    STATE["hold"] = 0.0
    STATE["hidden_t"] = 0.0
    STATE["beat_t0"] = time.time()
    if b["id"] == "C00":
        if not _start_ride(w):
            _complete(w, b)
        return
    if b["id"] == "C03":
        _break_glass(w)
        _show_robbers(w, True)
    _set_patrols(w, b)
    if b.get("on_start"):
        _say(w, b["on_start"], 6.0, (0.85, 0.9, 1.0))
    _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")


def _complete(w, b):
    STATE.setdefault("done", set()).add(b["id"])
    if b["id"] == "C00":
        _stop_ride(w)
    if b.get("on_done") and b["id"] != "C07":
        _say(w, b["on_done"], 6.0, (0.85, 0.9, 1.0))
    if b["id"] == "C06":
        _cue(w, "hit", 1.0)
        st = STATE["robbers"].get("Robber2")
        if st is not None:
            st["pos"] = (-470.0, 330.0, 0.0)
            a = _robber_actor(w, "Robber2")
            if a is not None:
                TR._place(a, -470.0, 330.0, CB.FLOOR, 0.0)
    if b["id"] == "C07":
        _end(w)
        return
    STATE["beat"] += 1
    _start_beat(w)


def _fail(w, why):
    b = _beat()
    if b is None:
        return
    _say(w, why + "  (checkpoint)", 4.0, (1.0, 0.45, 0.35))
    STATE["susp"] = 0.0
    p = TR._pawn(w)
    if p is not None:
        TR._teleport(w, p, b["checkpoint"])
    _set_patrols(w, b, from_start=True)


def _end(w):
    if STATE.get("end_t0") is None:
        STATE["end_t0"] = time.time()
        _say(w, CB.beat("C07")["on_start"], 3.0, (1.0, 0.5, 0.45), key="killher")
        mc = TR._move_comp(TR._pawn(w))
        if mc is not None:
            try:
                STATE["walk_speed"] = mc.get_editor_property("max_walk_speed")
                mc.set_editor_property("max_walk_speed", 0.0)
            except Exception:
                pass


def _tick_end(w):
    t = time.time() - STATE["end_t0"]
    _ppv_weight(w, "C1.Fade", t / max(0.1, float(S.CH1_END_FADE)))
    if t >= S.CH1_END_FADE:
        _cue(w, "shot", 1.0)
    if t >= S.CH1_END_FADE + 1.4 and not STATE.get("complete"):
        STATE["complete"] = True
        _say(w, CB.beat("C07")["on_done"], 14.0, (1.0, 0.9, 0.75))
    if STATE.get("complete") and homecoming_enabled() and \
            t >= S.CH1_END_FADE + 1.4 + float(getattr(S, "CH1_HOMECOMING_DELAY", 7.0)):
        _start_homecoming(w)


# --------------------------------------------------------------------------- C08 Rivers comes home (Chapter 2 opens)
def homecoming_enabled():
    return bool(getattr(S, "CH1_PLAY_HOMECOMING", True)) and CB.beat("C08") is not None


def homecoming_line(t):
    line = None
    for t0, text in CB.HOMECOMING_LINES:
        if t >= t0:
            line = text
    return line


def _dress_rivers(pawn):
    TR.frame_player(pawn, *S.CH1_CAMERA)
    from . import people_real as PR
    STATE["cast"] = ("C1_Rivers", False)
    if PR.drive_pawn(pawn, "C1_Rivers", False):
        return
    try:
        comp = pawn.get_component_by_class(unreal.SkeletalMeshComponent)
        for p in getattr(S, "MANNY_MESH_PATHS", []):
            if PA.exists(p):
                mesh = PA.load(p)
                try:
                    comp.set_skeletal_mesh_asset(mesh)
                except Exception:
                    comp.set_skeletal_mesh(mesh)
                break
        for name in ("MI_Fabric_RiversSuit", "MI_Fabric_Charcoal"):
            path = S.MAT_DIR + "/" + name
            if PA.exists(path):
                m = PA.load(path)
                for i in range(max(1, int(comp.get_num_materials()))):
                    comp.set_material(i, m)
                break
    except Exception as exc:
        unreal.log_warning("[ECHO C1] dressing Rivers: %s" % exc)


def _start_homecoming(w):
    """Chapter 2 opens where Chapter 1 ended: the robbers are gone, the glass is still on the floor, and
    you are Rivers at the limo door. The fade lifts over CH1_END_FADE seconds."""
    STATE["end_t0"] = None
    STATE["fadein_t0"] = time.time()
    STATE["home_t0"] = None
    STATE["susp"] = 0.0
    _show_robbers(w, False)
    for st in STATE.get("robbers", {}).values():
        st.update({"points": [], "key": None})
    TR._show(TR._tagged(w, "C1.Shoe"), True)
    pawn = TR._pawn(w)
    if pawn is not None:
        _dress_rivers(pawn)
        mc = TR._move_comp(pawn)
        if mc is not None:
            try:
                mc.set_editor_property("max_walk_speed", float(STATE.get("walk_speed") or 500.0))
            except Exception:
                pass
    STATE["beat"] = CB.beat_index("C08")
    _start_beat(w)
    p = TR._pawn(w)
    if p is not None:
        TR._teleport(w, p, CB.beat("C08")["checkpoint"])


def _tick_homecoming(w):
    t = time.time() - STATE["home_t0"]
    _ppv_weight(w, "C1.Fade", min(1.0, t / 2.5))
    line = homecoming_line(t)
    if line and line != STATE.get("home_line"):
        STATE["home_line"] = line
        _say(w, line, 6.0, (1.0, 0.92, 0.8), key="home")
    if t >= CB.HOMECOMING_SECONDS and not STATE.get("home_done"):
        STATE["home_done"] = True
        STATE.setdefault("done", set()).add("C08")
        _open_chapter2(w)


def _open_chapter2(w):
    """Chapter 2 starts at the funeral (then the garage); if only the garage is built, go there."""
    if not getattr(S, "CH1_OPEN_CH2", True):
        return
    try:
        for path, name in ((S.CH2F_MAP_PATH, S.CH2F_MAP_NAME), (S.CH2_MAP_PATH, S.CH2_MAP_NAME)):
            if PA.exists(path):
                unreal.GameplayStatics.open_level(w, unreal.Name(name))
                return
        _say(w, "Chapter 2 isn't built yet (setup.ps1 -Stages ch2).", 8.0, (1, 0.8, 0.5))
    except Exception as exc:
        _say(w, "could not open Chapter 2: %s" % exc, 6.0, (1, 0.5, 0.4))


# =========================================================================== tick
def _reset(w):
    STATE.update({"world": w, "beat": 0, "susp": 0.0, "hold": 0.0, "hidden_t": 0.0, "done": set(), "robbers": {},
                  "broken": False, "flash_t0": None, "thunder_at": None, "end_t0": None, "complete": False,
                  "next_flash": time.time() + _rng.uniform(*S.CH1_LIGHTNING_EVERY), "cues": set(), "t": 0.0,
                  "ride_t0": None, "ride_line": None, "fadein_t0": None, "home_t0": None, "home_line": None,
                  "home_done": False})
    TR.STATE.setdefault("msgs", {})
    _show_robbers(w, False)
    TR._show(TR._tagged(w, "C1.Cine"), False, collide=False)
    TR._show(TR._tagged(w, "C1.Shards"), False)
    TR._show(TR._tagged(w, "C1.Shoe"), False)
    TR._show(TR._tagged(w, "C1.PatioGlass"), True, collide=True)
    _ppv_weight(w, "C1.Fade", 0.0)
    _ppv_weight(w, "C1.Danger", 0.0)
    pawn = TR._pawn(w)
    if pawn is not None:
        _dress_pawn(pawn)
    _start_beat(w)


def _storm(w, dt):
    now = time.time()
    STATE["t"] = STATE.get("t", 0.0) + dt
    if now >= STATE["next_flash"]:
        STATE["flash_t0"] = now
        STATE["thunder_at"] = now + _rng.uniform(*S.CH1_THUNDER_DELAY)
        STATE["next_flash"] = now + _rng.uniform(*S.CH1_LIGHTNING_EVERY)
    lt = _first(w, "C1.Lightning")
    if lt is not None:
        k = flash_level(now - STATE["flash_t0"]) if STATE.get("flash_t0") else 0.0
        _set_intensity(lt, S.CH1_LIGHTNING_LUX * k)
    if STATE.get("thunder_at") and now >= STATE["thunder_at"]:
        STATE["thunder_at"] = None
        _cue(w, "thunder", _rng.uniform(0.6, 1.0), once=False)
    fire = _first(w, "C1.Fire")
    if fire is not None:
        t = STATE["t"]
        _set_intensity(fire, S.CH1_FIRE_CD * (0.82 + 0.16 * math.sin(t * 7.3) + 0.08 * math.sin(t * 17.1 + 1.3)))


def _move_robbers(w, dt):
    for name, st in STATE["robbers"].items():
        if not st.get("points"):
            continue
        st["t"] += dt
        x, y, yaw, fin = robber_pos(st)
        st["pos"] = (x, y, yaw)
        a = _robber_actor(w, name)
        if a is not None:
            TR._place(a, x, y, CB.FLOOR, yaw)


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
        from . import people_real as PR
        PR.drive_pawn(pawn, *STATE["cast"])
    _storm(w, dt)
    if STATE.get("end_t0") is not None:
        _tick_end(w)
        return
    if STATE.get("home_t0") is not None:
        _tick_homecoming(w)
        return
    if STATE.get("fadein_t0") is not None:
        k = 1.0 - (time.time() - STATE["fadein_t0"]) / max(0.1, float(S.CH1_END_FADE))
        _ppv_weight(w, "C1.Fade", max(0.0, k))
        if k <= 0:
            STATE["fadein_t0"] = None
    _move_robbers(w, dt)
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    try:
        vel = pawn.get_velocity()
        speed = math.hypot(vel.x, vel.y)
    except Exception:
        speed = 0.0
    b = _beat()
    if b is None:
        return
    hidden = in_hide(p)
    for tid, trig in CB.TRIGGERS.items():
        if trig[0] == "lore" and _inside(p, trig) and tid not in STATE.setdefault("read", set()):
            STATE["read"].add(tid)
            _say(w, trig[4], 8.0, (0.9, 0.9, 0.8))
    # --- sight (only while they are inside and hunting)
    if b["id"] in ("C03", "C04", "C05"):
        best = 0.0
        flash = flash_level(time.time() - STATE["flash_t0"]) if STATE.get("flash_t0") else 0.0
        for name, st in STATE["robbers"].items():
            if st.get("pos") is None or not st.get("points"):
                continue
            best = max(best, sees(st["pos"][:2], st["pos"][2], p[:2], hidden, speed, flash=flash))
        if best > 0:
            STATE["susp"] += S.CH1_SPOT_RATE * best * dt
            _say(w, "He's turning this way...  %d%%" % min(100, STATE["susp"]), 0.3, (1.0, 0.55, 0.4), key="spot")
        else:
            STATE["susp"] = max(0.0, STATE["susp"] - 35.0 * dt)
        _ppv_weight(w, "C1.Danger", STATE["susp"] / 100.0)
        if hidden:
            _say(w, "Hidden.", 0.5, (0.6, 0.9, 0.7), key="hidden")
        if STATE["susp"] >= 100.0:
            _fail(w, "Robber 1: \"Hey - HEY! Someone's here!\"")
            return
    else:
        _ppv_weight(w, "C1.Danger", 0.0)
    # --- the current beat
    kind = CB.TRIGGERS[b["trigger"]][0]
    trig = CB.TRIGGERS[b["trigger"]]
    if kind == "ride":
        if STATE.get("ride_t0") is not None:
            _tick_ride(w, b)
        else:
            _complete(w, b)
    elif kind == "homecoming":
        if _inside(p, trig):
            STATE["home_t0"] = time.time()
            STATE["home_line"] = None
            mc = TR._move_comp(pawn)
            if mc is not None:
                try:
                    mc.set_editor_property("max_walk_speed", 0.0)
                except Exception:
                    pass
    elif kind == "objective":
        if _inside(p, trig):
            _complete(w, b)
        elif b["id"] == "C07" and time.time() - STATE["beat_t0"] > 4.5:
            _complete(w, b)
    elif kind == "hold":
        if _inside(p, trig):
            need = S.CH1_HOLD_SECONDS.get(trig[5].get("hold", ""), 2.0)
            STATE["hold"] += dt
            _say(w, "%s...  %d%%" % (trig[4], min(100, int(100 * STATE["hold"] / need))), 0.3, key="hold")
            if STATE["hold"] >= need:
                _complete(w, b)
        else:
            STATE["hold"] = 0.0
    elif kind == "hide_any":
        if hidden:
            _complete(w, b)
    elif kind == "timer":
        if hidden:
            STATE["hidden_t"] += dt
            if STATE["hidden_t"] >= S.CH1_HIDE_SECONDS:
                _complete(w, b)
    elif kind == "ambush":
        r2 = STATE["robbers"].get("Robber2", {}).get("pos")
        close = r2 is not None and math.hypot(r2[0] - p[0], r2[1] - p[1]) < 300.0
        if _inside(p, trig) and close:
            need = S.CH1_HOLD_SECONDS.get("heel", 1.2)
            STATE["hold"] += dt
            _say(w, "%s...  %d%%" % (trig[4], min(100, int(100 * STATE["hold"] / need))), 0.3, (1, 0.6, 0.4),
                 key="hold")
            if STATE["hold"] >= need:
                _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO C1] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# =========================================================================== API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO C1] Chapter 1 director armed (Play-In-Editor on %s)" % S.CH1_MAP_NAME)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO C1] could not arm the director: %s" % exc)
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
    s = "beat %s (%s) | suspicion %.0f%% | hidden %.1fs | done %s" % (
        b["id"] if b else "-", b["name"] if b else "complete", STATE.get("susp", 0.0), STATE.get("hidden_t", 0.0),
        ",".join(sorted(STATE.get("done", ()))) or "-")
    unreal.log("[ECHO C1] " + s)
    return s


def skip():
    w = _world()
    b = _beat()
    if w is not None and b is not None:
        _complete(w, b)
    return status()
