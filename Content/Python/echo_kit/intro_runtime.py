"""Intro Play-In-Editor director (chapters P, 1-5) - v0.1.

    import echo_kit.intro_runtime as D; D.start()     # Content/Python/init_unreal.py does this

Mirrors trial1_runtime.py: a Slate post-tick callback that only acts while
Play-In-Editor is running on one of the intro maps (gala + the new intro
maps). It walks INTRO beats in order, gated by the current map: a beat whose
map is not loaded is skipped with a warning, never crashed on. That is how
the intro is playable TODAY on the gala map (P01-P05) while the home /
funeral / killers-house / lab maps are still greybox (intro_levels.py).

Overlap is tested against the trigger data in intro_beats.py (centre/size),
exactly like Trial 1's _inside() - not against actor bounds, so the director
still works if a level was built by hand and the TriggerBox is missing.

What it does:
    - shows the current objective on screen (print_string, same as Trial 1)
    - completes objective / hold beats when the player is inside the trigger
    - dialogue beats: a ChoiceSession (dialogue.py) opens and WAITS.
      The options are printed on screen; the player picks with
      D.choose(1) / D.choose("ambush") in the Output Log Python console.
      Timed beats (P02, T03) auto-pick option 1 on deadline and record
      timed_out=True. The pick is recorded in the shared GameState
      (choices + dialogue_log) and any effect (convoy branch flag) is
      applied. No more first-option auto-pick.
    - deduction beats (R03 board, T02 formula, S03 target): a
      PuzzleSession (puzzles.py) opens and WAITS. D.link() / D.place() /
      D.pick() answer it; wrong answers are rejected with feedback, never
      a fail. D.hint() after 2 wrong tries.
    - companions walk to their beat marks (patrols.py Follow, 220 cm/s)
      instead of warping; the robbers patrol their rooms during the
      stealth beats (I03, A02) instead of standing still, the press
      works the pit (P01a) and the lab crew works the desks (S01a).
    - beat lighting (lighting.py): _start_beat retunes the map's spawned
      lights for the beat (board brightest in R03, portal up in S01...).
    - A01 night drive (vehicles.py): if an actor tagged ECHO.Vehicle.A01
      exists, the beat drives it (DriveSession, D.drive() / D.brake());
      if not — no vehicle asset exists yet — the beat falls back to the
      walk objective and says so plainly.
    - stealth beats (I03, A02): entering the trigger starts the beat; the
      beat completes on hold, and for I03 the "completion" IS the scripted
      loss (Isabella is shot) - the director says so plainly, it does not
      pretend the player won.
    - checklist beats (A04, S01): one item completes per entry into the
      trigger; re-entering finishes the list.
    - shift beat (S04): writes the handoff into the shared campaign state
      (game_state.py) — chapter 6, portal crossed — saves it to
      Saved/ECHO_game_state.json, prints the handoff line and stops the
      director. Trial 1's director reads that state on start, so the
      intro -> Trial 1 handoff is a real handoff, not a printed line.
    - checkpoints: D.skip() jumps to the next beat; a failed hold restarts
      the current beat (teleport to its checkpoint, like Trial 1).
    - D.status() logs the current beat / objective / choices.

Tunables live here (v0.1), not in settings.py, so the intro does not touch
Trial 1's tuned numbers.
"""
import os

try:
    import unreal
except ImportError:  # offline syntax check / docs tooling
    unreal = None

from . import dialogue as DLG
from . import deepen as DP
from . import game_state as GS
from . import intro_beats as IB
from . import lighting as LT
from . import patrols as PT
from . import puzzles as PZ
from . import vehicles as VH

# The deepen registrations (choice effects, new puzzles, beat lights)
# live in deepen.py — dialogue.py / puzzles.py / lighting.py are owned
# by the parallel historic-quests tranche right now. Merged here, at
# import time, so the sessions below see them.
DP.register()

INTRO_MAPS = (IB.MAP_GALA, IB.MAP_HOME, IB.MAP_FUNERAL, IB.MAP_KILLERS, IB.MAP_LAB)
INTRO_DIRECTOR_AUTOSTART = os.environ.get("ECHO_INTRO_DIRECTOR", "1") != "0"

HOLD_SECONDS = {"speech": 2.0, "reveal": 2.0, "put_down": 1.0, "shoot": 2.0, "tear": 2.0,
                "heels": 2.0}
DEFAULT_HOLD = 1.5
STEALTH_HOLD = 3.0        # A02: stay in the room 3 s to be "inside"
I03_SURVIVE = 8.0         # I03: survive 8 s of hiding; then the scripted loss plays

# Stealth / ambient beats where NPCs patrol instead of standing still.
# (spec name, actor name): the actor is looked up by INTRO.NPC.<name>.
# P01a's Press1 has no actor yet — the gala mannequins need the
# INTRO.NPC.Press1 tag on the laptop; until then the patrol is a no-op.
PATROL_BEATS = {"I03": (("home_robber1", "Robber1"), ("home_robber2", "Robber2")),
                "A02": (("killers_robber1", "Robber1"), ("killers_robber2", "Robber2")),
                "P01a": (("gala_press", "Press1"),),
                "S01a": (("lab_crew_priya", "Priya"), ("lab_crew_owen", "Owen"))}

STATE = {"cb": None, "idx": 0, "map": None, "hold_t": 0.0, "checklist": [],
         "choices": {}, "started": False, "done": False,
         "last_beat": None, "stealth_t": 0.0, "announced_missing": set(),
         "seen_free": set(), "collected": set(), "was_inside": False,
         "choice": None, "puzzle": None, "npc_targets": {}, "patrols": {},
         "drive": None, "drive_throttle": 0.7, "drive_noted": False,
         # GAP-1 (vertical slice): the map the next beat lives on, while the
         # director waits for the player to load it. Before this, _complete()
         # skipped every beat on the next map and ended the whole intro at
         # the end of the gala (P05) — INTRO COMPLETE with 26 beats unplayed.
         "waiting": None}


def _world():
    if unreal is None:
        return None
    try:
        return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    except Exception:
        return None


def _map_name(w):
    try:
        return str(w.get_name())
    except Exception:
        return ""


def _tagged(w, tag):
    try:
        return list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name(tag)) or [])
    except Exception:
        return []


def _say(w, text, seconds=4.0, color=(1.0, 0.86, 0.55), key=None):
    try:
        if w is not None:
            unreal.SystemLibrary.print_string(w, text, True, False,
                                              unreal.LinearColor(*color, 1.0), float(seconds))
        else:
            unreal.SystemLibrary.print_string(w, text)
    except Exception:
        pass
    try:
        unreal.log("[ECHO INTRO] " + text)
    except Exception:
        pass


def _pawn(w):
    try:
        return unreal.GameplayStatics.get_player_pawn(w, 0)
    except Exception:
        return None


def _place(actor, x, y, z, yaw):
    try:
        r = unreal.Rotator()
        r.yaw = float(yaw)
        actor.set_actor_location_and_rotation(unreal.Vector(x, y, z), r, False, True)
    except Exception:
        pass


def _teleport(w, pawn, xyzyaw):
    try:
        x, y, z, yaw = xyzyaw
        r = unreal.Rotator()
        r.yaw = float(yaw)
        pawn.set_actor_location_and_rotation(unreal.Vector(x, y, z + IB.CAPSULE_Z), r, False, True)
        ctrl = unreal.GameplayStatics.get_player_controller(w, 0)
        if ctrl is not None:
            ctrl.set_control_rotation(r)
    except Exception as exc:
        try:
            unreal.log_warning("[ECHO INTRO] teleport: %s" % exc)
        except Exception:
            pass


def _inside(p, trig):
    # trig is a TRIGGERS entry: (kind, centre, size, beat, text, extra)
    _k, c, size, _b, _t, _e = trig
    return all(abs(p[i] - c[i]) <= size[i] / 2.0 for i in range(3))


def _beat():
    if 0 <= STATE["idx"] < len(IB.BEATS):
        return IB.BEATS[STATE["idx"]]
    return None


def _npc_actor(w, name):
    actors = _tagged(w, "INTRO.NPC." + name)
    return actors[0] if actors else None


def _set_pos(actor, pos):
    try:
        actor.set_actor_location(unreal.Vector(*pos), False, True)
    except Exception:
        pass


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    # Companions WALK to their marks (patrols.Follow) instead of warping:
    # the tick moves them each frame; _tick_npcs() does the moving.
    STATE["npc_targets"] = {name: pos for name, pos in b.get("companions", {}).items()}
    STATE["patrols"] = {}
    for spec_name, name in PATROL_BEATS.get(b["id"], ()):
        spec = PT.PATROLS[spec_name]
        patrol = PT.Patrol(spec["waypoints"], spec["mode"], spec["speed"], spec["pause"])
        actor = _npc_actor(w, name)
        if actor is not None:
            try:
                v = actor.get_actor_location()
                patrol.pos = (v.x, v.y, v.z)
            except Exception:
                pass
        STATE["patrols"][name] = patrol
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["drive"] = None
    STATE["drive_noted"] = False
    # Beat lighting: retune the map's spawned lights for this beat.
    try:
        from . import intro_levels as IL
        LT.apply_beat(w, STATE["map"], b["id"], IL.LIGHTS.get(STATE["map"], []))
    except Exception:
        pass
    STATE["hold_t"] = 0.0
    STATE["stealth_t"] = 0.0
    STATE["checklist"] = []
    STATE["last_beat"] = b["id"]
    if b["on_start"]:
        _say(w, "%s - %s" % (b["id"], b["on_start"]), 5.0)
    _say(w, "Objective: %s" % b["objective"], 6.0)


def _tick_npcs(w, dt):
    """Walk companions to their beat marks; run the robber patrols."""
    for name, target in STATE["npc_targets"].items():
        actor = _npc_actor(w, name)
        if actor is not None:
            PT.move_actor(actor, target, dt, PT.FOLLOW_SPEED)
    for name, patrol in STATE["patrols"].items():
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


def _complete(w, b):
    if b["on_done"]:
        _say(w, b["on_done"], 5.0, color=(0.65, 0.95, 0.65))
    gs = GS.get_state()
    gs.complete_beat(b["id"], STATE["choices"].get(b["id"]))
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["drive"] = None
    STATE["patrols"] = {}
    if b["id"] == "S04":
        # The handoff: write it into the shared campaign state and save it,
        # so Trial 1's director knows the player came through the portal.
        next_map = gs.handoff_intro_to_trial1()
        GS.save_shared()
        _say(w, "TRIAL 1 BEGINS. January 22, 2008. (Load %s to continue.)" % next_map,
             8.0, color=(0.65, 0.95, 0.65))
        STATE["done"] = True
        stop()
        return
    STATE["idx"] += 1
    nb = _beat()
    if nb is None:
        STATE["done"] = True
        _say(w, "INTRO COMPLETE.", 8.0, color=(0.65, 0.95, 0.65))
        stop()
        return
    if nb["map"] != STATE["map"]:
        # GAP-1 (vertical slice): the next beat lives on another map.
        # WAIT for the player to load it instead of skipping past it —
        # the old loop walked past every beat on the next map and ended
        # the intro at the end of the gala. _tick() resumes when the
        # waited-for map loads.
        STATE["waiting"] = nb["map"]
        _say(w, "Load %s to continue the intro." % nb["map"], 8.0,
             color=(0.65, 0.95, 0.65))
        return
    _start_beat(w)


def _fail(w, why):
    b = _beat()
    _say(w, "Failed: %s - restarting %s" % (why, b["id"] if b else "?"), 4.0, color=(1.0, 0.45, 0.4))
    pawn = _pawn(w)
    if b is not None and pawn is not None:
        _teleport(w, pawn, b["checkpoint"])
    STATE["hold_t"] = 0.0
    STATE["stealth_t"] = 0.0
    STATE["checklist"] = []
    STATE["was_inside"] = False
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["drive"] = None


def _apply_choice(w, b, choice, timed_out=False):
    """Record a real pick, print its response + effect, complete the beat."""
    effect = DLG.record_choice(GS.get_state(), b["id"], choice, timed_out=timed_out)
    STATE["choices"][b["id"]] = choice["tag"]
    if timed_out:
        _say(w, "No pick in time — defaulted to: %s" % choice["text"], 4.0, color=(1.0, 0.7, 0.4))
    _say(w, "Choice: %s" % choice["text"], 4.0)
    _say(w, choice["response"], 5.0)
    if effect.get("followup"):
        _say(w, effect["followup"], 5.0, color=(0.65, 0.95, 0.65))
    _complete(w, b)


def _apply_puzzle_answer(w, b, ok, message):
    _say(w, message, 5.0, color=(0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if ok and STATE["puzzle"] is not None and STATE["puzzle"].done:
        _complete(w, b)


def _tick_drive(w, dt):
    """A01: drive the vehicle if one exists, else fall back to walking.
    Returns True when the drive owns the beat (vehicle present)."""
    if not VH.drive_available(w):
        if not STATE["drive_noted"]:
            STATE["drive_noted"] = True
            _say(w, VH.possess_note(), 6.0, color=(0.85, 0.9, 1.0))
        return False
    if STATE["drive"] is None:
        STATE["drive"] = VH.DriveSession()
        _say(w, "Driving. D.drive(0.5) to slow down, D.brake() to stop. Park down the street.",
             6.0, color=(0.85, 0.9, 1.0))
    pos, speed, status = STATE["drive"].update(dt, throttle=STATE["drive_throttle"])
    for a in _tagged(w, VH.VEHICLE_TAG):
        _set_pos(a, pos)
    if status == "too_fast":
        _say(w, "Too fast in the rain — ease off.", 3.0, color=(1.0, 0.7, 0.4))
    elif status == "parked":
        _complete(w, _beat())
    return True


def _tick_free(w, pawn):
    """Free lore / collectible triggers: any time, not tied to the current beat.
    This is the ONLY place free triggers are handled. Lore shows once per run;
    a collectible shows once and its actor is then hidden in game."""
    p = pawn.get_actor_location()
    for tid, trig in IB.TRIGGERS.items():
        kind, _c, _s, beat, text, _e = trig
        if beat is not None or kind not in ("lore", "collectible"):
            continue
        if tid in STATE["seen_free"]:
            continue
        if not _inside((p.x, p.y, p.z), trig):
            continue
        STATE["seen_free"].add(tid)
        if kind == "lore":
            _say(w, text, 8.0, color=(0.85, 0.9, 1.0))
        else:
            STATE["collected"].add(tid)
            _say(w, "ECHO collectible: " + text, 6.0, color=(0.65, 0.95, 0.65))
            for a in _tagged(w, "INTRO.Id.%s" % tid):
                try:
                    a.set_actor_hidden_in_game(True)
                except Exception:
                    pass


def _tick(dt):
    w = _world()
    if w is None:
        return
    m = _map_name(w)
    if m not in INTRO_MAPS:
        return
    if not STATE["started"]:
        STATE["started"] = True
        STATE["map"] = m
        STATE["idx"] = 0
        while True:
            b = _beat()
            if b is None:
                STATE["done"] = True
                return
            if b["map"] == m:
                break
            STATE["idx"] += 1
        _say(w, "ECHO - Intro: %s" % m, 5.0)
        _start_beat(w)
        return
    if STATE["done"]:
        return
    if STATE.get("waiting"):
        # GAP-1 (vertical slice): the next beat lives on another map.
        # Resume when the player loads it; idle on any other map.
        if m == STATE["waiting"]:
            STATE["map"] = m
            STATE["waiting"] = None
            _say(w, "ECHO - Intro: %s" % m, 5.0)
            _start_beat(w)
        return
    b = _beat()
    if b is None:
        return
    if b["map"] != m:
        # Safety: never test a beat's trigger on the wrong map.
        return
    pawn = _pawn(w)
    if pawn is None:
        return
    _tick_free(w, pawn)
    _tick_npcs(w, dt)
    if b["id"] == "A01" and _tick_drive(w, dt):
        return
    trig = IB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    p = pawn.get_actor_location()
    loc = (p.x, p.y, p.z)
    if not _inside(loc, trig):
        STATE["hold_t"] = 0.0
        STATE["stealth_t"] = 0.0
        STATE["was_inside"] = False
        return
    entered = not STATE["was_inside"]
    STATE["was_inside"] = True
    kind, _c, _s, _bid, text, extra = trig
    extra = extra or {}
    if extra.get("puzzle"):
        # Deduction beat: open the puzzle and WAIT for D.link/D.place/D.pick.
        session = STATE["puzzle"]
        if session is None:
            session = STATE["puzzle"] = PZ.open_session(b["id"])
            for line in session.present_lines():
                _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
        return
    if "checklist" in extra:
        # BUG FIX (v0.2): one item per ENTRY, not one per tick. Before this
        # fix the whole list completed in ~4 frames, before the player could
        # do anything - the checklist never gated the beat. Step out and
        # back in for the next item.
        if entered:
            items = IB.CHECKLISTS.get(extra["checklist"], [])
            if len(STATE["checklist"]) < len(items):
                STATE["checklist"].append(items[len(STATE["checklist"])])
                _say(w, "Done: %s (%d/%d)" % (STATE["checklist"][-1], len(STATE["checklist"]), len(items)), 3.0)
                if len(STATE["checklist"]) >= len(items):
                    _complete(w, b)
        return
    if kind in ("objective", "shift"):
        _complete(w, b)
    elif kind == "hold":
        hold = HOLD_SECONDS.get(extra.get("hold", ""), DEFAULT_HOLD)
        STATE["hold_t"] += dt
        if STATE["hold_t"] >= hold:
            _complete(w, b)
        elif int(STATE["hold_t"] * 2) != int((STATE["hold_t"] - dt) * 2):
            _say(w, text or b["name"], 1.0)
    elif kind == "dialogue":
        # Real choice: open the session and WAIT for D.choose(). Timed
        # beats auto-pick the default on deadline (recorded as timed_out).
        session = STATE["choice"]
        if session is None:
            raw = IB.DIALOGUE.get(b["id"], [])
            session = STATE["choice"] = DLG.open_session(b["id"], raw, "text_response_tag", far_trust=GS.get_state().far_trust)
            for line in session.present_lines():
                _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
            return
        auto = session.tick()
        if auto is not None:
            _apply_choice(w, b, auto, timed_out=True)
        return
    elif kind == "stealth":
        STATE["stealth_t"] += dt
        if b["id"] == "I03":
            # scripted loss: hold out, then the scene plays. Never a "win".
            if STATE["stealth_t"] >= I03_SURVIVE:
                _say(w, "Isabella is shot. The house goes quiet. (This cannot be changed. Not yet.)",
                     6.0, color=(1.0, 0.45, 0.4))
                _complete(w, b)
            elif int(STATE["stealth_t"]) != int(STATE["stealth_t"] - dt):
                _say(w, "Stay hidden. %ds" % int(STATE["stealth_t"]), 1.0)
        else:
            if STATE["stealth_t"] >= STEALTH_HOLD:
                _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        try:
            unreal.log_warning("[ECHO INTRO] director tick: %s" % exc)
        except Exception:
            pass


def start():
    if unreal is None:
        return
    if STATE["cb"] is not None:
        return
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        STATE["started"] = False
        STATE["idx"] = 0
        STATE["done"] = False
        STATE["choices"] = {}
        STATE["was_inside"] = False
        STATE["choice"] = None
        STATE["puzzle"] = None
        STATE["npc_targets"] = {}
        STATE["patrols"] = {}
        STATE["drive"] = None
        STATE["announced_missing"] = set()
        STATE["seen_free"] = set()
        STATE["collected"] = set()
        STATE["waiting"] = None
        unreal.log("[ECHO INTRO] Intro director armed (Play-In-Editor on %s)" % ", ".join(INTRO_MAPS))
    except Exception as exc:
        unreal.log_warning("[ECHO INTRO] could not arm the director: %s" % exc)


def stop():
    if unreal is None:
        return
    if STATE["cb"] is not None:
        try:
            unreal.unregister_slate_post_tick_callback(STATE["cb"])
        except Exception:
            pass
        STATE["cb"] = None
    STATE["started"] = False


def status():
    b = _beat()
    s = "INTRO director: %s, beat %s (%s), choices %s, puzzle %s, drive %s" % (
        "done" if STATE["done"] else ("waiting for %s" % STATE["waiting"]
                                      if STATE.get("waiting")
                                      else ("armed" if STATE["cb"] is not None else "off")),
        b["id"] if b else "-", b["name"] if b else "-",
        STATE["choices"],
        STATE["puzzle"].beat_id if STATE["puzzle"] else "-",
        "driving" if STATE["drive"] is not None else "-")
    try:
        unreal.log("[ECHO INTRO] " + s)
    except Exception:
        pass
    return s


# ----------------------------------------------------------------------------------- player input
# Console API for the choice / puzzle / drive prompts (Output Log Python
# console, Play-In-Editor). These are the player's buttons until a UMG
# widget exists — see dialogue.py / Docs/game-systems.md.
def choose(which):
    """Pick the open dialogue choice: D.choose(1) or D.choose("ambush")."""
    w = _world()
    b = _beat()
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


def puzzle():
    """Re-print the open deduction puzzle (R03 / T02 / S03)."""
    w = _world()
    session = STATE["puzzle"]
    if session is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return []
    lines = session.present_lines()
    for line in lines:
        _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
    return lines


def link(still_id, suspect_id):
    """R03: D.link("cctv_alley", "grey_coat")."""
    w = _world()
    b = _beat()
    session = STATE["puzzle"]
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return False
    try:
        ok, msg = session.link(still_id, suspect_id)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return False
    _apply_puzzle_answer(w, b, ok, msg)
    return ok


def place(number):
    """T02: D.place(1) / D.place(2) / D.place(3), in order."""
    w = _world()
    b = _beat()
    session = STATE["puzzle"]
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return False
    try:
        ok, msg = session.place(number)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return False
    _apply_puzzle_answer(w, b, ok, msg)
    return ok


def pick(file_id):
    """S03: D.pick("cortaz")."""
    w = _world()
    b = _beat()
    session = STATE["puzzle"]
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return False
    try:
        ok, msg = session.pick(file_id)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return False
    _apply_puzzle_answer(w, b, ok, msg)
    return ok


def hint():
    """A hint for the open puzzle (free after 2 wrong tries)."""
    w = _world()
    session = STATE["puzzle"]
    if session is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return ""
    msg = session.hint()
    _say(w, msg, 6.0, color=(0.85, 0.9, 1.0))
    return msg


def drive(throttle=0.7):
    """A01: set the drive throttle (0..1). Only matters if the vehicle exists."""
    STATE["drive_throttle"] = max(0.0, min(1.0, float(throttle)))
    return STATE["drive_throttle"]


def brake():
    """A01: stop the car (throttle 0)."""
    STATE["drive_throttle"] = 0.0
    if STATE["drive"] is not None:
        STATE["drive"].speed = 0.0
    return 0.0


def skip():
    w = _world()
    b = _beat()
    if b is not None and w is not None:
        _say(w, "Skipping %s" % b["id"], 3.0)
        _complete(w, b)
    else:
        try:
            unreal.log_warning("[ECHO INTRO] start Play-In-Editor on an intro map first")
        except Exception:
            pass
