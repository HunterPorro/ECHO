"""Trial 1 Play-In-Editor director - the slice's gameplay without a single Blueprint.

Runs as an editor Slate tick callback while you Play-In-Editor on L_Trial1_Riverside2008 (it ignores
every other map). Everything it needs is in the level as tagged actors (trial1.py) and as data
(trial1_beats.py): it reads the pawn's position against the trigger volumes itself.

    import echo_kit.trial1_runtime as D; D.start()     # Content/Python/init_unreal.py does this
    D.status()        # current beat, alert, suspicion
    D.force_shift()   # jump straight to the snap-back (State A -> B)
    D.skip()          # complete the current beat
    D.stop()

Mechanics (all tunable in settings.py, T1_*):
    hold triggers      stand inside for T1_HOLD_SECONDS[...] (hide the suits 1.5 s, pick the lock 3 s)
    objective triggers complete the current beat when entered
    blend-in zones     forced walk (max walk speed T1_WALK_SPEED); with T1_FORCE_WALK off, moving faster
                       than T1_SUSPICION_SPEED inside the officer's view raises suspicion -> checkpoint
    noise hazards      broken glass / a loose floorboard add alert (half if you walk); 100 -> checkpoint
    hiding spots       alert decays 3x faster, 'Hidden'
    companions         Tyler + John walk to their marks for each beat (patrols.Follow,
                       220 cm/s) instead of warping; staged beats place their actor
    the lock           DOOR_Cortaz hides + stops colliding, the open leaf appears
    B09                Tyler's shot plays as a staged NPC action (he slips in, one suppressed
                       shot, CLEAR; Cortaz is hidden) instead of an on-screen line
    B10                John's candle plays as a staged NPC action (gas, match, candle lights)
    B03a               the beat cop: a real dialogue choice (D.choose(1) / D.choose(2)) —
                       nod, or look away; the pick sets a flag B04 reads
    B08a               the photograph: a deduction puzzle (D.link(...)) — link what
                       Cortaz kept to what it proves
    the shift          T1_SHIFT_DELAY s after B10: plays LSA_Trial1_Shift (MPC Center set to the stove),
                       snaps the player across Cutler to watch the building go up, advances the
                       shared campaign state S0 -> S1 (timeline.py), then B12 Aftermath walks the
                       player to the Lucky Star to see what changed. Completing B12a ends Trial 1
                       and hands off to chapter 7 / L_Hub_Lakemont (game_state.py).
"""
import math
import time

import unreal

from . import dialogue as DLG
from . import deepen as DP
from . import game_state as GS
from . import patrols as PT
from . import puzzles as PZ
from . import settings as S
from . import timeline_runtime as TR
from . import trial1_beats as TB

# The deepen registrations (B03a's choice effect, the B08a puzzle)
# live in deepen.py — dialogue.py / puzzles.py are owned by the
# parallel historic-quests tranche right now. Merged here, at import
# time, so the sessions below see them.
DP.register()

STATE = {"cb": None, "world": None, "beat": 0, "alert": 0.0, "susp": 0.0, "inside": set(), "hold": {},
         "done": set(), "shift_at": None, "shift_t0": None, "snapped": False, "complete": False,
         "collected": set(), "portal_t0": None, "msgs": {}, "errors": 0, "last_speed": None,
         "staging": None, "stage_t": 0.0, "stage_idx": 0, "npc_targets": {},
         "choice": None, "puzzle": None}
MAP_KEY = "L_Trial1"


# ----------------------------------------------------------------------------------- engine access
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
            unreal.log("[ECHO T1] " + text)
    unreal.log("[ECHO T1] " + text)


def _pawn(w):
    try:
        return unreal.GameplayStatics.get_player_pawn(w, 0)
    except Exception:
        return None


def _move_comp(pawn):
    for n in ("character_movement", "get_movement_component"):
        try:
            c = getattr(pawn, n)
            c = c() if callable(c) else c
            if c is not None:
                return c
        except Exception:
            continue
    return None


def _teleport(w, pawn, xyzyaw):
    x, y, z, yaw = xyzyaw
    try:
        pawn.set_actor_location_and_rotation(unreal.Vector(x, y, z + TB.CAPSULE_Z), unreal.Rotator(0, 0, yaw),
                                             False, True)
    except Exception:
        try:
            pawn.set_actor_location(unreal.Vector(x, y, z + TB.CAPSULE_Z), False, True)
        except Exception:
            pass
    try:
        ctrl = unreal.GameplayStatics.get_player_controller(w, 0)
        r = unreal.Rotator()
        r.yaw = float(yaw)
        ctrl.set_control_rotation(r)
    except Exception:
        pass


def _place(actor, x, y, z, yaw):
    try:
        r = unreal.Rotator()
        r.yaw = float(yaw) - 90.0          # mannequins face +Y
        actor.set_actor_location_and_rotation(unreal.Vector(x, y, z), r, False, True)
    except Exception:
        pass


def _show(actors, visible, collide=None):
    for a in actors:
        try:
            a.set_actor_hidden_in_game(not visible)
            if collide is not None:
                a.set_actor_enable_collision(bool(collide))
        except Exception:
            pass


def _inside(p, trig):
    _k, c, size, _b, _t, _e = trig
    return all(abs(p[i] - c[i]) <= size[i] / 2.0 for i in range(3))


# ----------------------------------------------------------------------------------- beats
def _beat():
    i = STATE["beat"]
    return TB.BEATS[i] if 0 <= i < len(TB.BEATS) else None


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    # Companions WALK to their marks (patrols.Follow, 220 cm/s) instead
    # of warping — the tick moves them each frame (_tick_npcs). Staged
    # beats (B09/B10) still place their actor at stage time (_complete).
    STATE["npc_targets"] = {name: pos for name, pos in b.get("companions", {}).items()}
    STATE["choice"] = None
    STATE["puzzle"] = None
    if b.get("on_start"):
        _say(w, b["on_start"], 6.0, (0.85, 0.9, 1.0))
    _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")


def _tick_npcs(w, dt):
    """Walk Tyler/John toward their beat marks. Never runs while a stage
    or the shift is playing — those place the actors themselves."""
    for name, target in STATE["npc_targets"].items():
        for a in _tagged(w, "T1.NPC." + name):
            PT.move_actor(a, target, dt, PT.FOLLOW_SPEED)


def _complete(w, b):
    """Enter the beat's trigger: if it has staged NPC action, play the
    stages first (Tyler's shot, John's candle); otherwise finish at once."""
    stages = b.get("stages")
    if stages and STATE["staging"] is None:
        STATE["staging"] = b
        STATE["stage_idx"] = 0
        STATE["stage_t"] = 0.0
        actor = b.get("stage_actor")
        if actor and b.get("stage_to"):
            for a in _tagged(w, "T1.NPC." + actor):
                _place(a, *b["stage_to"])
        _say(w, stages[0][0], stages[0][1] + 1.0, (0.85, 0.9, 1.0))
        return
    _finish_beat(w, b)


def _finish_beat(w, b):
    STATE["done"].add(b["id"])
    GS.get_state().complete_beat(b["id"])
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.85, 0.9, 1.0))
    trig = TB.TRIGGERS.get(b["trigger"])
    extra = trig[5] if trig else {}
    if extra.get("opens"):
        _show(_tagged(w, "T1.Door.Cortaz"), False, collide=False)
        _show(_tagged(w, "T1.DoorOpen.Cortaz"), True)
    if extra.get("tyler_to"):
        for a in _tagged(w, "T1.NPC.Tyler"):
            _place(a, *extra["tyler_to"])
    # staged side effects, now that the stage has played out
    if b.get("stage_hide"):
        _show(_tagged(w, b["stage_hide"]), False, collide=False)
    if b.get("stage_show"):
        _show(_tagged(w, b["stage_show"]), True)
        if b["stage_show"] == "T1.Candle":
            for a in _tagged(w, "T1.CandleLight"):
                try:
                    a.light_component.set_intensity(S.T1_INTERIOR_CD * 0.6)
                except Exception:
                    pass
    if b["id"] == "B12a":
        # Trial 1 is over. The campaign moves to chapter 7 / L_Hub_Lakemont.
        gs = GS.get_state()
        gs.set_chapter("7")
        gs.flags.add("trial1_complete")
        GS.save_shared()
        STATE["complete"] = True
        _say(w, "Next: L_Hub_Lakemont (chapter 7, S1). Load it from the editor.", 12.0,
             (1.0, 0.9, 0.7))
    STATE["beat"] += 1
    _start_beat(w)


def _apply_choice(w, b, choice, timed_out=False):
    """Record a real pick, print its response + effect, finish the beat."""
    effect = DLG.record_choice(GS.get_state(), b["id"], choice, timed_out=timed_out)
    if timed_out:
        _say(w, "No pick in time — defaulted to: %s" % choice["text"], 4.0, (1.0, 0.7, 0.4))
    _say(w, "Choice: %s" % choice["text"], 4.0)
    _say(w, choice["response"], 5.0)
    if effect.get("followup"):
        _say(w, effect["followup"], 5.0, (0.65, 0.95, 0.65))
    _finish_beat(w, b)


def _apply_puzzle_answer(w, b, ok, message):
    _say(w, message, 5.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if ok and STATE["puzzle"] is not None and STATE["puzzle"].done:
        _finish_beat(w, b)


def _tick_staging(w, dt):
    """Advance one staged NPC action. Returns True while staging runs."""
    b = STATE["staging"]
    if b is None:
        return False
    stages = b["stages"]
    STATE["stage_t"] += dt
    idx = STATE["stage_idx"]
    if STATE["stage_t"] >= stages[idx][1]:
        STATE["stage_idx"] += 1
        STATE["stage_t"] = 0.0
        if STATE["stage_idx"] >= len(stages):
            STATE["staging"] = None
            _finish_beat(w, b)
            return False
        line, hold = stages[STATE["stage_idx"]]
        _say(w, line, hold + 1.0, (0.85, 0.9, 1.0))
    return True


def _fail(w, why):
    b = _beat()
    if b is None:
        return
    _say(w, why + "  (checkpoint)", 4.0, (1.0, 0.45, 0.35))
    STATE["alert"] = STATE["susp"] = 0.0
    STATE["hold"].clear()
    p = _pawn(w)
    if p is not None:
        _teleport(w, p, b["checkpoint"])


# ----------------------------------------------------------------------------------- the shift
def _play_shift(w):
    lsa = (_tagged(w, "T1.Shift") or [None])[0]
    try:
        mpc = unreal.EditorAssetLibrary.load_asset(S.RIPPLE_MAT_DIR + "/" + S.RIPPLE_MPC_NAME)
        c = S.T1_SHIFT_CENTER
        unreal.KismetMaterialLibrary.set_vector_parameter_value(w, mpc, unreal.Name("Center"),
                                                                unreal.LinearColor(c[0], c[1], c[2], 0.0))
    except Exception as exc:
        unreal.log_warning("[ECHO T1] MPC Center at runtime: %s" % exc)
    if lsa is None:
        _say(w, "LSA_Trial1_Shift not found - rebuild with -Stages trial1", 6.0, (1, 0.4, 0.3))
        return
    try:
        lsa.sequence_player.play()
    except Exception:
        try:
            lsa.get_sequence_player().play()
        except Exception as exc:
            _say(w, "could not play the shift: %s" % exc, 6.0, (1, 0.4, 0.3))
    STATE["shift_t0"] = time.time()
    # Tyler and John are off-map during the blast (B11's companions are the
    # parked positions; B12's are the SnapBackView watch positions).
    for name in ("Tyler", "John"):
        for a in _tagged(w, "T1.NPC." + name):
            _place(a, *TB.beat("B11")["companions"][name])


def _tick_shift(w, pawn):
    t = time.time() - STATE["shift_t0"]
    if t > 0.3:
        _say(w, "Rivers: \"Ahh-\"  (the headache. A nosebleed.)", 3.0, (1.0, 0.5, 0.45), key="headache")
    if t > 1.5 and not STATE["snapped"]:
        STATE["snapped"] = True
        _teleport(w, pawn, TB.MARKS["SnapBackView"])
    if t > S.T1_SHIFT_FRAMES / float(S.FPS) and not STATE["complete"]:
        # The shift is done: the world is now S1. Advance the shared
        # campaign state (this is where the bodega owner comes back alive)
        # and hand the player B12 Aftermath instead of ending the slice.
        STATE["complete"] = False
        gs = GS.get_state()
        gs.complete_beat("B11")
        plan = gs.advance_timeline("S1")
        # GAP-2 (vertical slice): the snap-back is a ripple, and the
        # ripple contract is headache +25 (timeline_runtime.RIPPLE_HEADACHE,
        # QA case T1-11). The shift never added it — now it does.
        gs.add_headache(TR.RIPPLE_HEADACHE)
        for line in TR.ripple_log_lines(plan):
            unreal.log("[ECHO T1] " + line)
        _say(w, TB.beat("B11")["on_done"], 6.0, (1.0, 0.9, 0.7))
        STATE["shift_t0"] = None
        STATE["beat"] = TB.beat_index("B12")
        _start_beat(w)


# ----------------------------------------------------------------------------------- tick
def _reset(w):
    GS.load_shared()   # pick up the intro's save if this is a fresh session
    STATE.update({"world": w, "beat": 0, "alert": 0.0, "susp": 0.0, "inside": set(), "hold": {}, "done": set(),
                  "shift_at": None, "shift_t0": None, "snapped": False, "complete": False, "collected": set(),
                  "portal_t0": time.time(), "msgs": {}, "staging": None, "stage_t": 0.0, "stage_idx": 0,
                  "npc_targets": {}, "choice": None, "puzzle": None})
    gs = GS.get_state()
    if "intro_complete" in gs.flags:
        # The intro handoff landed: the player walked through the S04
        # portal and this is where they came out. Say so, once.
        _say(w, "The portal brought you here. January 22, 2008.", 6.0, (0.85, 0.9, 1.0))
    elif gs.did_beat("B12"):
        _say(w, "Trial 1 replay — the bodega already lives.", 4.0, (0.85, 0.9, 1.0))
    _start_beat(w)


def _portal(w):
    t0 = STATE.get("portal_t0")
    if t0 is None:
        return
    k = (time.time() - t0) / 2.2
    s = max(0.001, 1.0 - k * k)
    for a in _tagged(w, "T1.Portal"):
        try:
            a.set_actor_scale3d(unreal.Vector(s, s, s))
        except Exception:
            pass
    if k >= 1.0:
        STATE["portal_t0"] = None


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
    _portal(w)
    if STATE["staging"] is not None:
        _tick_staging(w, dt)
        return
    if STATE["shift_t0"] is not None:
        _tick_shift(w, pawn)
        return
    _tick_npcs(w, dt)
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    try:
        vel = pawn.get_velocity()
        speed = math.hypot(vel.x, vel.y)
    except Exception:
        speed = 0.0
    now_in = set(tid for tid, trig in TB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in
    kinds = {tid: TB.TRIGGERS[tid][0] for tid in now_in}
    b = _beat()
    # forced walk / suspicion
    blend = any(k == "blend" for k in kinds.values())
    mc = _move_comp(pawn)
    if mc is not None and S.T1_FORCE_WALK:
        want = S.T1_WALK_SPEED if blend else S.T1_RUN_SPEED
        if STATE["last_speed"] != want:
            try:
                mc.set_editor_property("max_walk_speed", float(want))
                STATE["last_speed"] = want
            except Exception:
                pass
    watched = any(k == "watch" for k in kinds.values())
    if watched and blend and speed > S.T1_SUSPICION_SPEED:
        STATE["susp"] += S.T1_SUSPICION_RATE * dt
        _say(w, "The officer looks your way...  (suspicion %d%%)" % STATE["susp"], 1.0, (1, 0.7, 0.4), key="susp")
        if STATE["susp"] >= 100.0:
            _fail(w, "\"Hey! You three!\"")
            return
    else:
        STATE["susp"] = max(0.0, STATE["susp"] - 10.0 * dt)
    # noise / hiding
    hidden = any(k == "hide" for k in kinds.values())
    for tid in entered:
        kind, _c, _s, _bt, text, _e = TB.TRIGGERS[tid]
        if kind == "noise":
            STATE["alert"] += S.T1_NOISE_ALERT * (1.0 if speed > 250 else 0.5)
            _say(w, "%s  (alert %d%%)" % (text, STATE["alert"]), 3.0, (1, 0.6, 0.35))
        elif kind == "hide":
            _say(w, text, 2.0, (0.6, 0.9, 0.7))
        elif kind == "lore":
            _say(w, text, 7.0, (0.9, 0.9, 0.8))
        elif kind == "collectible" and tid not in STATE["collected"]:
            STATE["collected"].add(tid)
            _show(_tagged(w, "T1.Collectible"), False, collide=False)
            _say(w, "COLLECTED: " + text, 8.0, (1.0, 0.85, 0.4))
        elif kind == "blend":
            _say(w, text, 2.0, (0.8, 0.85, 1.0), key="blend")
    STATE["alert"] = max(0.0, STATE["alert"] - S.T1_ALERT_DECAY * (3.0 if hidden else 1.0) * dt)
    if STATE["alert"] >= 100.0:
        _fail(w, "Cortaz: \"...who's there?\"")
        return
    if b is None:
        return
    # the current beat
    trig_id = b["trigger"]
    trig = TB.TRIGGERS.get(trig_id)
    if trig is None:
        return
    kind = trig[0]
    if kind == "shift":
        if STATE["shift_at"] is None:
            STATE["shift_at"] = time.time() + S.T1_SHIFT_DELAY
        elif time.time() >= STATE["shift_at"]:
            _play_shift(w)
        return
    extra = trig[5] or {}
    if kind == "dialogue" or extra.get("puzzle"):
        # B03a (dialogue) / B08a (puzzle): open the session and WAIT
        # for D.choose() / D.link(), like the intro director.
        if trig_id not in now_in:
            return
        if extra.get("puzzle"):
            session = STATE["puzzle"]
            if session is None:
                session = STATE["puzzle"] = PZ.open_session(b["id"])
                for line in session.present_lines():
                    _say(w, line, 6.0, (0.85, 0.9, 1.0))
            return
        session = STATE["choice"]
        if session is None:
            raw = TB.DIALOGUE.get(b["id"], [])
            session = STATE["choice"] = DLG.open_session(b["id"], raw, "tag_text_response", far_trust=GS.get_state().far_trust)
            for line in session.present_lines():
                _say(w, line, 6.0, (0.85, 0.9, 1.0))
            return
        auto = session.tick()
        if auto is not None:
            _apply_choice(w, b, auto, timed_out=True)
        return
    if trig_id not in now_in:
        STATE["hold"].pop(trig_id, None)
        return
    if kind == "hold":
        need = S.T1_HOLD_SECONDS.get(trig[5].get("hold", ""), 2.0)
        h = STATE["hold"].get(trig_id, 0.0) + dt
        STATE["hold"][trig_id] = h
        _say(w, "%s...  %d%%" % (trig[4], min(100, int(100 * h / need))), 0.3, key="hold")
        if h >= need:
            STATE["hold"].pop(trig_id, None)
            _complete(w, b)
    else:
        _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO T1] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO T1] Trial 1 director armed (Play-In-Editor on %s)" % S.T1_MAP_NAME)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO T1] could not arm the director: %s" % exc)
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
    s = "beat %s (%s) | alert %.0f%% | suspicion %.0f%% | done %s | shift %s | choice %s | puzzle %s" % (
        b["id"] if b else "-", b["name"] if b else "complete", STATE["alert"], STATE["susp"],
        ",".join(sorted(STATE["done"])) or "-", "playing" if STATE["shift_t0"] else "armed" if STATE["shift_at"] else "no",
        STATE["choice"].beat_id if STATE["choice"] else "-",
        STATE["puzzle"].beat_id if STATE["puzzle"] else "-")
    unreal.log("[ECHO T1] " + s)
    return s


def skip():
    w = _world()
    b = _beat()
    if w is not None and b is not None:
        _complete(w, b)
    return status()


def force_shift():
    w = _world()
    if w is None:
        unreal.log_warning("[ECHO T1] start Play-In-Editor on %s first" % S.T1_MAP_NAME)
        return False
    STATE["beat"] = TB.beat_index("B11")
    _play_shift(w)
    return True


# ----------------------------------------------------------------------------------- player input
# Console API for the choice / puzzle prompts (Output Log Python console,
# Play-In-Editor). These are the player's buttons until a UMG widget
# exists — see dialogue.py / puzzles.py.
def choose(which):
    """Pick the open dialogue choice: D.choose(1) or D.choose("nod")."""
    w = _world()
    b = _beat()
    session = STATE["choice"]
    if session is None or b is None:
        _say(w, "No dialogue choice is open right now.", 3.0, (1.0, 0.7, 0.4))
        return None
    try:
        choice = session.pick(which)
    except ValueError as exc:
        _say(w, str(exc), 4.0, (1.0, 0.7, 0.4))
        return None
    _apply_choice(w, b, choice)
    return choice


def puzzle():
    """Re-print the open deduction puzzle (B08a)."""
    w = _world()
    session = STATE["puzzle"]
    if session is None:
        _say(w, "No puzzle is open right now.", 3.0, (1.0, 0.7, 0.4))
        return []
    lines = session.present_lines()
    for line in lines:
        _say(w, line, 6.0, (0.85, 0.9, 1.0))
    return lines


def link(item_id, option_id):
    """B08a: D.link("photo_cortaz", "knew_victim")."""
    w = _world()
    b = _beat()
    session = STATE["puzzle"]
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, (1.0, 0.7, 0.4))
        return False
    try:
        ok, msg = session.link(item_id, option_id)
    except ValueError as exc:
        _say(w, str(exc), 4.0, (1.0, 0.7, 0.4))
        return False
    _apply_puzzle_answer(w, b, ok, msg)
    return ok


def place(number):
    """Order puzzle answer (no Trial 1 beat uses one yet; kept for parity)."""
    w = _world()
    b = _beat()
    session = STATE["puzzle"]
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, (1.0, 0.7, 0.4))
        return False
    try:
        ok, msg = session.place(number)
    except ValueError as exc:
        _say(w, str(exc), 4.0, (1.0, 0.7, 0.4))
        return False
    _apply_puzzle_answer(w, b, ok, msg)
    return ok


def pick(file_id):
    """Pick puzzle answer (no Trial 1 beat uses one yet; kept for parity)."""
    w = _world()
    b = _beat()
    session = STATE["puzzle"]
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, (1.0, 0.7, 0.4))
        return False
    try:
        ok, msg = session.pick(file_id)
    except ValueError as exc:
        _say(w, str(exc), 4.0, (1.0, 0.7, 0.4))
        return False
    _apply_puzzle_answer(w, b, ok, msg)
    return ok


def hint():
    """A hint for the open puzzle (free after 2 wrong tries)."""
    w = _world()
    session = STATE["puzzle"]
    if session is None:
        _say(w, "No puzzle is open right now.", 3.0, (1.0, 0.7, 0.4))
        return ""
    msg = session.hint()
    _say(w, msg, 6.0, (0.85, 0.9, 1.0))
    return msg
