"""Playable timeline ripple — the world changing on screen.

The data half lives in timeline.py (states, ripples_between, WorldState).
This module is the playable half, split in two so the offline validator
can test the logic without Unreal:

    ripple_plan(from_sid, to_sid)   pure: what changes, what is erased,
                                    which Data Layers swap, in what order
    begin_ripple(w, from_sid, to_sid, center)   Unreal: warns the player,
                                    sets the ripple MPC centre, swaps the
                                    actor groups tagged ECHO.State.<sid>,
                                    and returns the plan

Actor tagging convention (level builders follow it; see hub_levels.py):
    ECHO.StateActor     every actor whose visibility depends on the state
    ECHO.State.S1        actor belongs to state S1 (and any other state it
                         is also tagged with) — shown in those states,
                         hidden in the rest
    ECHO.State.Base      actor is in every state — never touched
    ECHO.State.S1.Blast  actor appears only during the ripple itself
Actors with no ECHO.StateActor tag are left alone, so the Trial 1 shift
(T1Group A/B + LS_Trial1_Shift) is untouched by this module — Trial 1
calls ripple_plan() for its log lines, not begin_ripple().

Headache: every ripple costs the player. begin_ripple() adds 25 to the
shared GameState headache meter (design doc ch. 5: headaches, nosebleeds,
seizures). Timeline Sight holds add 1/s in quest_runtime.py.
"""
import time

try:
    import unreal
except ImportError:  # offline syntax check / validator
    unreal = None

from . import game_state as GS
from . import timeline as TL

RIPPLE_HEADACHE = 25.0
RIPPLE_SECONDS = 12.0   # the live wave, design doc §4.3: about 10-20 s


def ripple_plan(from_sid, to_sid):
    """Pure plan for a ripple. No Unreal. Raises on unknown states."""
    if from_sid not in TL.STATES:
        raise ValueError("unknown timeline state %s" % from_sid)
    if to_sid not in TL.STATES:
        raise ValueError("unknown timeline state %s" % to_sid)
    diff = TL.ripples_between(from_sid, to_sid)
    return {"from": from_sid, "to": to_sid,
            "tone": diff["tone"], "weather": diff["weather"],
            "new_ripples": diff["new_ripples"],
            "erased_quests": diff["erased_quests"],
            "layers_off": layers_for(from_sid),
            "layers_on": layers_for(to_sid),
            "seconds": RIPPLE_SECONDS, "headache": RIPPLE_HEADACHE}


def layers_for(sid):
    """Data Layer names for a state (design doc §11.2).

    One runtime Data Layer per timeline state, per district; only changed
    content lives in a state layer, unchanged geometry stays in DL_Base.
    """
    if sid not in TL.STATES:
        raise ValueError("unknown timeline state %s" % sid)
    districts = TL.STATES[sid]["districts"]
    layers = ["DL_Base"]
    for d in districts:
        # "Riverside (Bodega Alive)" -> DL_Riverside_S1, etc.
        name = d.split(" (")[0].replace(" ", "")
        layers.append("DL_%s_%s" % (name, sid))
    return layers


def _tagged(w, tag):
    if unreal is None:
        return []
    try:
        return list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name(tag)) or [])
    except Exception:
        return []


def _show(actors, visible):
    for a in actors:
        try:
            a.set_actor_hidden_in_game(not visible)
        except Exception:
            pass


def _apply_state_tags(w, sid):
    """Show each ECHO.StateActor whose tags include this state (or Base).

    Read per actor, not per tag: an actor tagged for two states (e.g. the
    bodega, alive S1-S5) must stay visible in both, and a per-tag loop
    would hide it again when it processed the other tag.
    """
    shown = hidden = 0
    for a in _tagged(w, "ECHO.StateActor"):
        try:
            tags = [str(t) for t in (a.get_editor_property("tags") or [])]
        except Exception:
            tags = []
        visible = ("ECHO.State.Base" in tags) or ("ECHO.State." + sid in tags)
        try:
            a.set_actor_hidden_in_game(not visible)
            shown += int(visible)
            hidden += int(not visible)
        except Exception:
            pass
    return shown, hidden


def begin_ripple(w, from_sid, to_sid, center=(0.0, 0.0, 0.0)):
    """Play a ripple in the editor. Returns the plan, or None if no Unreal."""
    plan = ripple_plan(from_sid, to_sid)
    gs = GS.get_state()
    gs.add_headache(RIPPLE_HEADACHE)
    if unreal is None or w is None:
        return plan
    # 1. warn: headache audio / screen-edge tear is a laptop art task; the
    #    director says it plainly so the player is never surprised.
    try:
        unreal.SystemLibrary.print_string(
            w, "RIPPLE: %s -> %s. The world is about to change." % (from_sid, to_sid),
            True, False, unreal.LinearColor(1.0, 0.5, 0.45, 1.0), 6.0)
        unreal.log("[ECHO RIPPLE] %s -> %s, erased: %s" % (from_sid, to_sid, plan["erased_quests"]))
    except Exception:
        pass
    # 2. MPC centre at the point of change (same material as Trial 1's shift).
    try:
        from . import settings as S
        mpc = unreal.EditorAssetLibrary.load_asset(S.RIPPLE_MAT_DIR + "/" + S.RIPPLE_MPC_NAME)
        unreal.KismetMaterialLibrary.set_vector_parameter_value(
            w, mpc, unreal.Name("Center"), unreal.LinearColor(center[0], center[1], center[2], 0.0))
    except Exception as exc:
        try:
            unreal.log_warning("[ECHO RIPPLE] MPC centre: %s" % exc)
        except Exception:
            pass
    # 3. swap the state-tagged actor groups. Base actors are untouched.
    shown, hidden = _apply_state_tags(w, to_sid)
    _show(_tagged(w, "ECHO.State." + to_sid + ".Blast"), True)
    try:
        unreal.log("[ECHO RIPPLE] state actors: %d shown, %d hidden in %s" % (shown, hidden, to_sid))
    except Exception:
        pass
    return plan


def apply_state(w, sid):
    """Snap a level to a state with no wave (level load / chapter start)."""
    if sid not in TL.STATES:
        raise ValueError("unknown timeline state %s" % sid)
    if unreal is None or w is None:
        return layers_for(sid)
    _apply_state_tags(w, sid)
    return layers_for(sid)


def ripple_log_lines(plan):
    """One-line-per-change text for the Journal / Erased page."""
    lines = ["RIPPLE %s -> %s (%s, %s)" % (plan["from"], plan["to"],
                                            plan["tone"][1], plan["weather"][1])]
    for r in plan["new_ripples"]:
        lines.append("  changed: " + r)
    for q in plan["erased_quests"]:
        lines.append("  ERASED: %s (its timeline is gone)" % q)
    return lines
