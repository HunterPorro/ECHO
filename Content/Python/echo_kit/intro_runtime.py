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
    - dialogue beats: prints the choices, records the FIRST option as the
      v0.1 pick, and prints its response line. There is no choice UI yet -
      a real dialogue widget is a laptop task (see Docs/intro-plan.md).
      The pick is recorded in STATE["choices"] so a later widget can replay it.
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

from . import game_state as GS
from . import intro_beats as IB

INTRO_MAPS = (IB.MAP_GALA, IB.MAP_HOME, IB.MAP_FUNERAL, IB.MAP_KILLERS, IB.MAP_LAB)
INTRO_DIRECTOR_AUTOSTART = os.environ.get("ECHO_INTRO_DIRECTOR", "1") != "0"

HOLD_SECONDS = {"speech": 2.0, "reveal": 2.0, "put_down": 1.0, "shoot": 2.0, "tear": 2.0}
DEFAULT_HOLD = 1.5
STEALTH_HOLD = 3.0        # A02: stay in the room 3 s to be "inside"
I03_SURVIVE = 8.0         # I03: survive 8 s of hiding; then the scripted loss plays

STATE = {"cb": None, "idx": 0, "map": None, "hold_t": 0.0, "checklist": [],
         "choices": {}, "started": False, "done": False,
         "last_beat": None, "stealth_t": 0.0, "announced_missing": set(),
         "seen_free": set(), "collected": set(), "was_inside": False}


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


def _start_beat(w):
    b = _beat()
    if b is None:
        return
    for name, pos in b.get("companions", {}).items():
        for a in _tagged(w, "INTRO.NPC." + name):
            _place(a, *pos)
    STATE["hold_t"] = 0.0
    STATE["stealth_t"] = 0.0
    STATE["checklist"] = []
    STATE["last_beat"] = b["id"]
    if b["on_start"]:
        _say(w, "%s - %s" % (b["id"], b["on_start"]), 5.0)
    _say(w, "Objective: %s" % b["objective"], 6.0)


def _complete(w, b):
    if b["on_done"]:
        _say(w, b["on_done"], 5.0, color=(0.65, 0.95, 0.65))
    gs = GS.get_state()
    gs.complete_beat(b["id"], STATE["choices"].get(b["id"]))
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
    while True:
        nb = _beat()
        if nb is None:
            STATE["done"] = True
            _say(w, "INTRO COMPLETE.", 8.0, color=(0.65, 0.95, 0.65))
            stop()
            return
        if nb["map"] == STATE["map"]:
            break
        unreal.log("[ECHO INTRO] skipping %s (%s not loaded)" % (nb["id"], nb["map"]))
        STATE["idx"] += 1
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
    b = _beat()
    if b is None:
        return
    pawn = _pawn(w)
    if pawn is None:
        return
    _tick_free(w, pawn)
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
        choices = IB.DIALOGUE.get(b["id"], [])
        if choices:
            pick = choices[0]
            STATE["choices"][b["id"]] = pick[2]
            _say(w, "Choice: %s" % pick[0], 4.0)
            _say(w, pick[1], 5.0)
        _complete(w, b)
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
        STATE["announced_missing"] = set()
        STATE["seen_free"] = set()
        STATE["collected"] = set()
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
    s = "INTRO director: %s, beat %s (%s), choices %s" % (
        "done" if STATE["done"] else ("armed" if STATE["cb"] is not None else "off"),
        b["id"] if b else "-", b["name"] if b else "-", STATE["choices"])
    try:
        unreal.log("[ECHO INTRO] " + s)
    except Exception:
        pass
    return s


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
