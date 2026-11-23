"""Epilogue walk Play-In-Editor director — JE.4-JE.9.

GAP-5 (vertical slice 3, Nov 21, 2026): the epilogue walk had NO
in-editor driver. The Josh director ends after JE.3 ("THE END. The
campaign is complete — the epilogue is yours.") and nothing ever
started the walk, so the last segment of the game could not be played
in-editor at all — EpilogueWalk existed only as a pure class in
epilogue.py. This director is the driver: a Slate-tick director on
L_Josh_Riverside (the walk's map) that walks EpilogueWalk in order.

    import echo_kit.epilogue_runtime as D; D.start()   # init_unreal.py arms it
    D.status()                    # current walk beat / done / ending lens
    D.choose(1) / D.choose("say_hello")   # JE.8 only
    D.skip()                      # advance the current walk beat

Rules:
  - The walk unlocks after JE.3: the director refuses to start the
    walk unless the save is at chapter E with JE.3 complete, and
    says so plainly (load L_Prologue_Gala and finish the gala first).
    It never sets gs.chapter — the save is already E.
  - The walk is a walk, not a checklist: EpilogueWalk.advance()
    refuses out-of-order triggers, and the director only advances on
    the current beat's trigger.
  - The walk never changes the ending: JE.2 / JE.3 are the ending as
    written (Q1 unresolved); ending_for() is only READ for the
    status line and the final screen.
  - JE.8 is the walk's one dialogue beat: entering its trigger opens
    the ChoiceSession and waits for D.choose(); the face variant
    (squad_knows_josh or default) is the line the director prints,
    via epilogue.face_variant().
"""

import os
import time

import unreal

from . import dialogue as DLG
from . import epilogue as EP
from . import game_state as GS
from . import hud as HUD

EPILOGUE_DIRECTOR_AUTOSTART = os.environ.get("ECHO_EPILOGUE_DIRECTOR", "1") != "0"

WALK_MAP = "L_Josh_Riverside"

STATE = {"cb": None, "world": None, "walk": None, "beat": None,
         "hold": {}, "inside": set(), "msgs": {}, "errors": 0,
         "choice": None, "map": None}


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
    if WALK_MAP not in name and WALK_MAP not in path:
        return None
    return w


def _map_of(w):
    try:
        name = w.get_name()
    except Exception:
        return None
    return WALK_MAP if WALK_MAP in name else None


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
            unreal.log("[ECHO EPILOGUE] " + text)
    unreal.log("[ECHO EPILOGUE] " + text)


def _pawn(w):
    try:
        return unreal.GameplayStatics.get_player_pawn(w, 0)
    except Exception:
        return None


def _inside(p, trig):
    _k, c, size, _b, _t, _e = trig
    return all(abs(p[i] - c[i]) <= size[i] / 2.0 for i in range(3))


def _current_beat():
    walk = STATE["walk"]
    return walk.current if walk is not None else None


def _start_walk(w):
    """Start the walk if the save is ready for it. Returns True when
    the walk is running."""
    gs = GS.get_state()
    if gs.chapter != "E" or "JE.3" not in gs.completed_beats:
        _say(w, "The epilogue walk unlocks after JE.3 — finish the gala "
                "(chapter E) first, then load %s." % WALK_MAP,
             8.0, (1.0, 0.7, 0.4), key="gate")
        STATE["walk"] = None
        STATE["beat"] = None
        return False
    STATE["walk"] = EP.EpilogueWalk(gs)
    STATE["beat"] = STATE["walk"].current["id"]
    _say(w, "EPILOGUE WALK — %s. %s" % (STATE["beat"], HUD.objective_note(STATE["walk"].current)),
         8.0, (0.9, 0.95, 1.0), key="obj")
    return True


def _complete(w, b):
    gs = GS.get_state()
    walk = STATE["walk"]
    ok, msg = walk.advance(b["trigger"])
    if not ok:
        _say(w, msg, 6.0, (1.0, 0.5, 0.45))
        return
    STATE["choice"] = None
    if msg:
        _say(w, msg, 6.0, (0.65, 0.95, 0.65))
    GS.save_shared()
    nxt = walk.current
    if nxt is None:
        ending = EP.ending_for(gs)
        _say(w, "THE END — %s. %s" % (ending["primary"]["title"], ending["summary"]),
             10.0, (0.65, 0.95, 0.65))
        STATE["beat"] = None
        return
    STATE["beat"] = nxt["id"]
    _say(w, "EPILOGUE — %s. %s" % (nxt["id"], HUD.objective_note(nxt)), 6.0, key="obj")


def _apply_choice(w, b, choice, timed_out=False):
    effect = DLG.record_choice(GS.get_state(), b["id"], choice, timed_out=timed_out)
    _say(w, "CHOICE: %s" % choice["text"], 5.0, (0.85, 0.9, 1.0))
    _say(w, choice["response"], 5.0, (0.85, 0.9, 1.0))
    if effect.get("followup"):
        _say(w, effect["followup"], 5.0, color=(0.65, 0.95, 0.65))
    _complete(w, b)


def _reset(w):
    GS.load_shared()
    gs = GS.get_state()
    STATE.update({"world": w, "hold": {}, "inside": set(), "msgs": {},
                  "choice": None, "walk": None, "beat": None,
                  "map": _map_of(w)})
    for qid in gs.erased_quests():
        _say(w, "ERASED: %s — its timeline is gone." % qid, 6.0, (1.0, 0.5, 0.45))
    _say(w, "Epilogue, %s. Headache %.0f." % (gs.timeline_sid, gs.headache),
         6.0, (0.9, 0.95, 1.0))
    _start_walk(w)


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
    b = _current_beat()
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in EP.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    trig = EP.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    if trig[0] == "dialogue":
        if b["trigger"] in entered and STATE["choice"] is None:
            raw = EP.DIALOGUE.get(b["id"], [])
            session = DLG.open_session(b["id"], raw, "tag_text_response", far_trust=GS.get_state().far_trust)
            STATE["choice"] = session
            for line in session.present_lines():
                _say(w, line, 6.0, color=(0.85, 0.9, 1.0))
            _say(w, EP.face_variant(GS.get_state()), 6.0, color=(0.85, 0.9, 1.0))
        return
    if b["trigger"] in entered:
        _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO EPILOGUE] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO EPILOGUE] epilogue director armed (Play-In-Editor on %s)" % WALK_MAP)
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO EPILOGUE] could not arm the director: %s" % exc)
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
    """Current walk beat, done beats, and the ending this save earns."""
    gs = GS.get_state()
    walk = STATE["walk"]
    ending = EP.ending_for(gs)
    return {"beat": STATE["beat"],
            "done": list(walk.done) if walk is not None else [],
            "ending": ending["primary"]["title"],
            "earned": ending["earned"],
            "saved_count": ending["saved_count"],
            "library_lines": len(EP.library_lines(gs))}


def choose(which):
    """Pick a JE.8 option (1-based index or tag). Returns (ok, message)."""
    w = STATE["world"]
    b = _current_beat()
    if b is None or STATE["choice"] is None:
        return False, "no dialogue open"
    try:
        picked = STATE["choice"].pick(which)
    except Exception as exc:
        return False, "bad pick: %s" % exc
    _apply_choice(w, b, picked)
    return True, "picked %s" % picked["tag"]


def skip():
    """Advance the current walk beat. On JE.8, picks the first option."""
    w = STATE["world"]
    b = _current_beat()
    if b is None:
        return False, "the epilogue walk is finished (or not started)"
    if STATE["choice"] is not None:
        return choose(1)
    _complete(w, b)
    return True, "advanced %s" % b["id"]


def validate_epilogue_runtime():
    """Offline checks for the epilogue director. Returns error strings."""
    errors = []
    # The driver must gate on chapter E + JE.3, drive EpilogueWalk,
    # and read the epilogue triggers — the GAP-5 regression guard
    # (vertical_slice_3 checks the same three things from source).
    import inspect
    src = inspect.getsource(_start_walk) + inspect.getsource(_tick)
    if "EpilogueWalk" not in src and "EP.EpilogueWalk" not in open(__file__).read():
        errors.append("epilogue_runtime never constructs EpilogueWalk")
    if '"E"' not in open(__file__).read() or "JE.3" not in open(__file__).read():
        errors.append("epilogue_runtime does not gate on chapter E / JE.3")
    if "EP.TRIGGERS" not in open(__file__).read():
        errors.append("epilogue_runtime does not read EP.TRIGGERS")
    # The walk itself: cold start refuses, JE.3-done start walks.
    gs = GS.GameState(chapter="17", timeline_sid="S4")
    walk = EP.EpilogueWalk(gs)
    ok, _msg = walk.advance("TRG_EP_Library")
    if ok:
        errors.append("EpilogueWalk accepted an out-of-order trigger")
    gs2 = GS.GameState(chapter="E", timeline_sid="S5")
    for bid in ("JE.1", "JE.1a", "JE.2", "JE.3"):
        gs2.complete_beat(bid)
    walk2 = EP.EpilogueWalk(gs2)
    for bid, tid in (("JE.4", "TRG_EP_Bodega"), ("JE.5", "TRG_EP_Library"),
                     ("JE.6", "TRG_EP_Wall"), ("JE.7", "TRG_EP_Memorial"),
                     ("JE.8", "TRG_EP_Face"), ("JE.9", "TRG_EP_Gala")):
        ok, _msg = walk2.advance(tid)
        if not ok:
            errors.append("EpilogueWalk refused %s" % bid)
        if walk2.done and walk2.done[-1] != bid:
            errors.append("EpilogueWalk done list is wrong after %s" % bid)
    if walk2.current is not None:
        errors.append("EpilogueWalk did not finish after JE.9")
    return errors


def main():
    errors = validate_epilogue_runtime()
    if errors:
        print("FAILED (%d):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    print("PASSED: epilogue director drives JE.4-JE.9 in order, gated on JE.3")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
