"""Josh arc Play-In-Editor director — chapters 7-19 + E.

Runs as an editor Slate tick callback while you Play-In-Editor on any
Josh map (L_Josh_* / L_Miami1989 / L_Prologue_Gala for ch. E). It reads
the pawn's position against the trigger volumes in josh_beats.py,
exactly like the intro / Trial 1 / quest directors, and walks one
chapter at a time, in order.

    import echo_kit.josh_runtime as D; D.start()     # init_unreal.py arms it
    D.status()                    # current chapter / beat / state
    D.start_chapter("15")         # jump to a chapter (its map must be loaded)
    D.choose(1) / D.choose("kill_him")
    D.link("chalk_bodega", "rivers") / D.place(1) / D.pick("1992")
    D.fire(True) / D.duck() / D.breath(True)
    D.climb() / D.ram() / D.defib() / D.heli()   # traversal + convoy
    D.skip()

Beat kinds (data in josh_beats.py, logic in the shared systems):
    objective / hold / checklist / dialogue / sight / collectible
        as in quest_runtime.py
    shift        a ripple trigger: the director plays the ripple
                 (timeline_runtime.begin_ripple) for the (from, to) in
                 the trigger extra, teleports the player, and advances
                 the shared state via state_diffs.apply_diff()
    combat       a staged Firefight (combat.py): D.fire(True/False) with
                 the director's hit_chance() roll in the editor; offline
                 the caller passes the outcome. Ammo 0 = duck / run.
    stealth      a Detection zone (combat.py): suspicion rises while a
                 guard can see you; 100% = the beat resets to its
                 checkpoint (a retry, never a death).
    spider       the mech spider (combat.SpiderScan): D.breath(True) to
                 hold your breath while the beam is on you.
    elevator     the glass elevator (combat.ElevatorShootout): D.duck()
                 through the waves, then D.pick_floor("Lab 5 (the lab)").
    puzzle       a PuzzleSession (puzzles.py): D.link / D.place / D.pick.
    vehicle      the ch. 10 convoy chase (vehicles.DriveSession):
                 SCAFFOLDING — no BP_Convoy asset exists yet, so the
                 beat falls back to a walk objective and says so. The
                 chase state itself is setpieces.ConvoyChase, driven
                 with D.ram() / D.defib() / D.heli().
    flash        a Timeline Sight VISION (ch. 8 Khan): a sight hold with
                 no player input. Shown, never played — the director
                 says so when it fires.
    traversal    a TraversalRun (traversal.py): climb / grab / jump /
                 slide / balance along a route. Checklist triggers
                 advance it; D.climb() does the same from the console.
                 A slip resets to the last checkpoint, never a death.
    setpiece     a SetPiece (setpieces.py): scripted destruction, chase
                 camera, slow motion, played as a timed event list
                 while the beat's hold runs.

Fixed points (the director says so, plainly, when they fire):
    J08.4 the Khan flash is shown, not played — no kill input exists.
    J08.8 Isabella lives in this timeline now (the ambush is the fixed
          point that saves her).
    J15.4 Ava's death is scripted — no save branch exists.
    J17.2 Rivers' suicide is a cutscene beat — the player does not act.
    J19.4 the final library shot is UNRESOLVED (design doc Q1) — the
    beat ends on black and says Hunter has not decided who fires.
"""
import os
import time

import unreal

from . import combat as CB
from . import deepen3 as D3
from . import dialogue as DLG
from . import game_state as GS
from . import josh_beats as JB
from . import lighting as LT
from . import patrols as PT
from . import puzzles as PZ
from . import setpieces as SP
from . import state_diffs as SD
from . import timeline as TL
from . import timeline_runtime as TR
from . import traversal as TRV
from . import vehicles as VH

# The Sprint 3 deepening registrations (choice effects, new puzzles,
# patrols, beat lights) live in deepen3.py — dialogue.py / puzzles.py /
# patrols.py / lighting.py are owned by the parallel tranches, so this
# director merges them at import time, same as intro_runtime does for
# deepen.py. Idempotent; safe to re-import.
D3.register()

JOSH_DIRECTOR_AUTOSTART = os.environ.get("ECHO_JOSH_DIRECTOR", "1") != "0"

CHAPTER_ORDER = ["7", "8", "9", "9b", "10", "11", "11b", "12", "13", "13b",
                 "13c", "14", "15", "16", "17", "18", "19", "E"]
JOSH_MAPS = (JB.MAP_RIVERSIDE, JB.MAP_SEWERS, JB.MAP_FAR, JB.MAP_CAMPUS,
             JB.MAP_MIAMI, JB.MAP_GALA)

# Companion patrols per map (patrols.PATROLS): Dylan / Charlie / Ava
# follow Josh in the school chapters; guards patrol the campus.
AMBIENT_PATROLS = {
    JB.MAP_RIVERSIDE: {"Dylan": "josh_dylan", "Charlie": "josh_charlie",
                       "Ava": "josh_ava", "SquadGuard1": "josh_squad_riverside"},
    JB.MAP_CAMPUS: {"Guard1": "josh_guard_campus", "Guard2": "josh_guard_campus"},
    JB.MAP_FAR: {"FARLeader": "josh_far_leader"},
}

STATE = {"cb": None, "world": None, "chapter": None, "beat": None,
         "hold": {}, "checklist_done": set(), "inside": set(),
         "msgs": {}, "errors": 0, "choice": None, "puzzle": None,
         "fight": None, "detection": None, "spider": None,
         "spider_t": 0.0, "elevator": None, "drive": None,
         "traversal": None, "convoy": None, "setpiece": None,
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
    if not any(m in name or m in path for m in JOSH_MAPS):
        return None
    return w


def _map_of(w):
    try:
        name = w.get_name()
    except Exception:
        return None
    for m in JOSH_MAPS:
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
            unreal.log("[ECHO JOSH] " + text)
    unreal.log("[ECHO JOSH] " + text)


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
        actors = list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name("J.NPC." + name)) or [])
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
    if chapter not in JB.CHAPTERS:
        return False
    _map, sid, _who = JB.CHAPTERS[chapter]
    if gs.timeline_sid != sid:
        # Move the world state forward through the diff (never backwards,
        # never resetting FAR trust — state_diffs.apply_diff). If the
        # player arrived via a detour (Trials 2-3: live state S1b, ch. 7
        # entry S1), the live state is AHEAD of the chapter entry — keep
        # it, never silently reset it backwards.
        try:
            if TL.ORDER.index(sid) > TL.ORDER.index(gs.timeline_sid):
                SD.apply_diff(gs, sid)
            # else: live state is ahead of (or equal to) the entry state — keep it.
        except Exception:
            gs.timeline_sid = sid
    gs.set_chapter(chapter)
    STATE["chapter"] = chapter
    STATE["map"] = _map
    b = JB.next_beat(chapter, gs.completed_beats)
    if b is None:
        return _advance_chapter(w)
    STATE["beat"] = b["id"]
    STATE["checklist_done"] = set()
    STATE["hold"] = {}
    if announce:
        _say(w, "CHAPTER %s — %s. Play as %s." % (chapter, _map, _who), 8.0, (0.9, 0.95, 1.0))
    _start_beat(w)
    return True


def _advance_chapter(w):
    gs = GS.get_state()
    idx = CHAPTER_ORDER.index(STATE["chapter"]) if STATE["chapter"] in CHAPTER_ORDER else -1
    if idx < 0 or idx + 1 >= len(CHAPTER_ORDER):
        STATE["chapter"] = None
        STATE["beat"] = None
        _say(w, "THE END. The campaign is complete — the epilogue is yours.", 8.0, (0.65, 0.95, 0.65))
        GS.save_shared()
        return False
    nxt = CHAPTER_ORDER[idx + 1]
    _map, _sid, _who = JB.CHAPTERS[nxt]
    # GAP-3 (slice 2, Nov 21): this used to set STATE["chapter"] = nxt
    # and STATE["beat"] = None and stop. Two things were wrong with
    # that. First, gs.chapter was never updated, so the save still said
    # the OLD chapter — on the next map load _reset() re-activated the
    # old chapter, found all its beats done, and advanced again into
    # the same stall. Second, nothing ever activated the next chapter,
    # so the director sat with beat None after the last beat of EVERY
    # chapter (same-map 7 -> 8 as well as cross-map 10 -> 11 and
    # 11 -> 11b) until the player typed D.start_chapter() in the
    # console. Now the save moves to the next chapter and the chapter
    # activates at once: on the same map the next beat starts
    # immediately; on another map the player loads it and _reset()
    # re-activates from the saved chapter, which is now correct.
    if _map == STATE.get("map"):
        _say(w, "CHAPTER %s complete. Next: chapter %s." % (
            STATE["chapter"], nxt), 8.0, (0.65, 0.95, 0.65))
    else:
        _say(w, "CHAPTER %s complete. Next: chapter %s on %s — load that map to continue." % (
            STATE["chapter"], nxt, _map), 8.0, (0.65, 0.95, 0.65))
    gs.set_chapter(nxt)
    GS.save_shared()
    return _activate_chapter(w, nxt)


def _start_beat(w):
    b = JB.beat(STATE["beat"])
    if b is None:
        return
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["fight"] = None
    STATE["detection"] = None
    STATE["spider"] = None
    STATE["spider_t"] = 0.0
    STATE["elevator"] = None
    STATE["drive"] = None
    STATE["traversal"] = None
    STATE["convoy"] = None
    STATE["setpiece"] = None
    trig = JB.TRIGGERS.get(b["trigger"])
    if trig and trig[0] == "combat":
        STATE["fight"] = CB.Firefight(trig[5].get("shooter", "josh"), trig[5].get("waves", [1]))
    if trig and trig[0] == "stealth":
        STATE["detection"] = CB.Detection()
    if trig and trig[0] == "spider":
        STATE["spider"] = CB.SpiderScan()
    if trig and trig[0] == "elevator":
        STATE["elevator"] = CB.ElevatorShootout()
    if trig and trig[0] == "vehicle":
        STATE["drive"] = VH.DriveSession()
        if b["chapter"] == "10":
            STATE["convoy"] = SP.ConvoyChase()
            _say(w, "CONVOY: " + STATE["convoy"].status(), 5.0, (0.85, 0.9, 1.0))
    if b["mechanic"].startswith("traversal:"):
        rid = TRV.route_for_beat(b["id"])
        if rid is not None:
            STATE["traversal"] = TRV.TraversalRun(rid)
            _say(w, "TRAVERSE: " + STATE["traversal"].status(), 5.0, (0.85, 0.9, 1.0))
    if b["mechanic"].startswith("setpiece:"):
        STATE["setpiece"] = SP.piece_for_beat(b["id"])
        if STATE["setpiece"] is not None:
            _say(w, "SET PIECE: " + STATE["setpiece"].spec["note"], 6.0, (0.9, 0.95, 1.0))
    try:
        from . import josh_levels as JL
        LT.apply_beat(w, b["map"], b["id"], JL.LIGHTS.get(b["map"], []))
    except Exception:
        pass
    if b["id"] == "J13B.2":
        pass  # the rig unlock lands on completion, in _complete()
    if b.get("on_start"):
        _say(w, b["on_start"], 5.0, (0.85, 0.9, 1.0))
    _say(w, "OBJECTIVE: " + b["objective"], 6.0, key="obj")


def _complete(w, b):
    gs = GS.get_state()
    gs.complete_beat(b["id"])
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["fight"] = None
    STATE["detection"] = None
    STATE["spider"] = None
    STATE["elevator"] = None
    STATE["drive"] = None
    STATE["traversal"] = None
    STATE["convoy"] = None
    STATE["setpiece"] = None
    if b["id"] == "J13B.2":
        gs.flags.add("field_rig")
        _say(w, "TIME TRAVEL UNLOCKED: the field portal rig. Anchors A1-A4, A6-A11 open (D.jump in time_travel).",
             8.0, (0.65, 0.95, 0.65))
    if b["id"] == "J08.4":
        _say(w, "FLASH: shown, not played. The Khan scene is a Timeline Sight "
                "vision — there is no kill input, no choice, and it is never "
                "playable.", 8.0, (1.0, 0.7, 0.4))
    if b["id"] == "J08.8":
        _say(w, "FIXED POINT: Isabella lives in this timeline now. The ambush "
                "is the point that saves her.", 6.0, (0.65, 0.95, 0.65))
    if b["id"] == "J08.9":
        # GAP-4 (slice 2, Nov 21): the beat's mechanic says "headache
        # +25, you collapse (3 s)", but a plain "hold" beat adds no
        # headache in _tick — only "sight" holds do (they add the hold
        # seconds). The collapse was free. It now costs the promised
        # +25, the same value as a ripple (timeline_runtime).
        gs.add_headache(TR.RIPPLE_HEADACHE)
        _say(w, "The crossing costs you: headache +25. You collapse.",
             6.0, (1.0, 0.5, 0.45))
    if b["id"] == "J15.4":
        _say(w, "FIXED POINT: Ava's death is in the timeline now. It cannot be undone in this playthrough.",
             6.0, (1.0, 0.5, 0.45))
    if b["id"] == "J19.4":
        _say(w, "UNRESOLVED (design doc Q1): Hunter has not decided who fires the final shot. The beat ends on black.",
             8.0, (1.0, 0.7, 0.4))
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.65, 0.95, 0.65))
    GS.save_shared()
    nxt = JB.next_beat(b["chapter"], gs.completed_beats)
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
                  "detection": None, "spider": None, "spider_t": 0.0,
                  "elevator": None, "drive": None, "traversal": None,
                  "convoy": None, "setpiece": None, "ambient": {},
                  "map": _map_of(w)})
    chapter = gs.chapter if gs.chapter in JB.CHAPTERS else "7"
    for qid in gs.erased_quests():
        _say(w, "ERASED: %s — its timeline is gone." % qid, 6.0, (1.0, 0.5, 0.45))
    _say(w, "Josh, %s. FAR trust %d. Headache %.0f." % (
        gs.timeline_sid, gs.far_trust, gs.headache), 6.0, (0.9, 0.95, 1.0))
    _activate_chapter(w, chapter, announce=False)
    _say(w, "CHAPTER %s — %s" % (chapter, JB.CHAPTERS[chapter][0]), 6.0, key="obj")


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
    if STATE.get("traversal") is not None:
        STATE["traversal"].tick(dt)
    b = JB.beat(STATE["beat"])
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in JB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    entries = JB.CHECKLIST.get(b["id"], [])
    if entries:
        for tid, label in entries:
            if tid in entered:
                STATE["checklist_done"].add(tid)
                if STATE.get("traversal") is not None:
                    _ok, tmsg = STATE["traversal"].advance()
                    _say(w, "TRAVERSE: " + tmsg, 3.0, (0.65, 0.95, 0.65))
                _say(w, "%s  (%d/%d)" % (label, len(STATE["checklist_done"]), len(entries)),
                     3.0, (0.65, 0.95, 0.65))
        if len(STATE["checklist_done"]) >= len(entries):
            _complete(w, b)
        return

    trig = JB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    kind = trig[0]
    if kind == "dialogue":
        if b["trigger"] in entered and STATE["choice"] is None:
            raw = JB.DIALOGUE.get(b["id"], [])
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
                # The ripple's `from` is the LIVE state, not the trigger's
                # hardcoded one: a player arriving from S1b (Trials 2-3)
                # ripples S1b -> S2, not S1 -> S2. The trigger data still
                # carries ("S1", "S2") for the direct path.
                _from = GS.get_state().timeline_sid
                _to = ripple[1]
                # GAP-7 (campaign walk, Nov 21): a player arriving via
                # a detour may already BE the ripple's target state
                # (T6 moves S3 -> S3a, then J13C.2's ripple is S3 ->
                # S3a again). Playing the ripple anyway would charge
                # +25 headache (begin_ripple) for a transition that
                # already happened. Skip the ripple when _from == _to;
                # the beat still completes and the player still
                # teleports, below.
                if _from != _to:
                    plan = TR.begin_ripple(w, _from, _to, trig[1])
                    SD.apply_diff(GS.get_state(), _to)
                    for line in TR.ripple_log_lines(plan):
                        _say(w, line, 6.0, color=(0.9, 0.95, 1.0))
            _teleport(w, pawn, trig[5]["to"])
            _complete(w, b)
        return
    if kind == "collectible":
        if b["trigger"] in entered:
            for a in _tagged(w, "J.Collectible"):
                try:
                    a.set_actor_hidden_in_game(True)
                except Exception:
                    pass
            _complete(w, b)
        return
    if kind == "combat":
        # The fight is fought with D.fire(True/False); standing in the
        # trigger starts it, and the beat completes when the waves clear.
        if STATE["fight"] is not None and STATE["fight"].done:
            _complete(w, b)
        return
    if kind == "vehicle":
        # Scaffolding: no BP_Convoy exists yet, so the beat is a walk.
        if STATE.get("convoy") is not None:
            _say(w, "CONVOY: " + STATE["convoy"].status(), 4.0, key="convoy")
        if b["trigger"] in entered:
            _say(w, "SCAFFOLDING: no convoy vehicle asset yet (BP_Convoy, laptop step). "
                    "The chase is a walk objective until it lands.", 6.0, color=(1.0, 0.7, 0.4))
            _complete(w, b)
        return
    if kind == "stealth":
        det = STATE["detection"]
        if det is not None and b["trigger"] in now_in:
            # A guard can see the player if they are close and in front;
            # the director uses the nearest guard NPC for the cone.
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
            # Stealth beats complete by reaching the far side: the
            # trigger's far edge is the exit — entering the trigger
            # starts the watch, and the beat completes on hold below.
            need = 3.0
            h = STATE["hold"].get(b["trigger"], 0.0) + dt
            STATE["hold"][b["trigger"]] = h
            if h >= need and det.suspicion < 100.0:
                STATE["hold"].pop(b["trigger"], None)
                _complete(w, b)
        else:
            STATE["hold"].pop(b["trigger"], None)
        return
    if kind == "spider":
        if b["trigger"] in now_in and STATE["spider"] is not None:
            STATE["spider_t"] += dt
            # The player is at angle 0 in the spider's frame for the
            # greybox (the room is small); D.breath() holds the breath.
            status = STATE["spider"].step(STATE["spider_t"], 0.0,
                                          holding_breath=STATE.get("breathing", False), dt=dt)
            _say(w, "SPIDER: %s" % status, 1.0, key="spider")
            if status == "spotted":
                _say(w, "The spider found you. Back to the desk — hide and try again.",
                     6.0, (1.0, 0.5, 0.45))
                STATE["spider"] = CB.SpiderScan()
                STATE["spider_t"] = 0.0
                _teleport(w, pawn, b["checkpoint"][:3])
            elif status.startswith("held"):
                _complete(w, b)
        return
    if kind == "elevator":
        if b["trigger"] in now_in and STATE["elevator"] is not None:
            status = STATE["elevator"].step(dt, STATE.get("ducked", False))
            STATE["ducked"] = False
            _say(w, "ELEVATOR: %s" % status, 1.0, key="elev")
            if STATE["elevator"].done:
                _say(w, "Waves over. Pick a floor: D.pick_floor('Lab 5 (the lab)')", 6.0, color=(0.85, 0.9, 1.0))
        return
    if b["trigger"] not in now_in:
        STATE["hold"].pop(b["trigger"], None)
        return
    if kind in ("hold", "sight"):
        need = float(trig[5].get("hold", 2.0))
        h = STATE["hold"].get(b["trigger"], 0.0) + dt
        STATE["hold"][b["trigger"]] = h
        if STATE.get("setpiece") is not None:
            for _t, label, _k, _d in STATE["setpiece"].play(h):
                _say(w, "SET PIECE: %s" % label, 3.0, (0.9, 0.95, 1.0), key="sp" + label)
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
    if b["id"] == "J19.2":
        _say(w, "Recorded only — Hunter has not decided what this choice does (design doc Q1).",
             6.0, color=(1.0, 0.7, 0.4))
    _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO JOSH] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO JOSH] josh director armed (Play-In-Editor on the Josh maps)")
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO JOSH] could not arm the director: %s" % exc)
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
    b = JB.beat(STATE["beat"])
    s = "josh ch %s | beat %s (%s) | state %s | headache %.0f | fight %s | choice %s | puzzle %s | traverse %s | convoy %s" % (
        STATE["chapter"] or "-", b["id"] if b else "-",
        b["name"] if b else "none", gs.timeline_sid, gs.headache,
        "wave %d" % STATE["fight"].wave if STATE["fight"] else "-",
        STATE["choice"].beat_id if STATE["choice"] else "-",
        STATE["puzzle"].beat_id if STATE["puzzle"] else "-",
        STATE["traversal"].status() if STATE.get("traversal") else "-",
        STATE["convoy"].status() if STATE.get("convoy") else "-")
    unreal.log("[ECHO JOSH] " + s)
    return s


def choose(which):
    w = _world()
    b = JB.beat(STATE["beat"])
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
    b = JB.beat(STATE["beat"])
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


def place(number):
    w = _world()
    session = STATE["puzzle"]
    b = JB.beat(STATE["beat"])
    if session is None or b is None:
        _say(w, "No puzzle is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    try:
        ok, msg = session.place(number)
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
    b = JB.beat(STATE["beat"])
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
    """Fire one round in the open combat beat. `hit` is the rolled
    outcome (the director rolls CB.hit_chance() in the editor)."""
    w = _world()
    b = JB.beat(STATE["beat"])
    fight = STATE["fight"]
    if fight is None or b is None:
        _say(w, "No firefight is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = fight.fire(bool(hit))
    _say(w, msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if fight.done:
        _complete(w, b)
    return ok


def duck():
    """Hit the deck in the glass elevator (or a firefight)."""
    STATE["ducked"] = True
    w = _world()
    _say(w, "Down. The glass holds — for now.", 3.0, (0.85, 0.9, 1.0))
    return True


def breath(holding=True):
    """Hold your breath while the spider's beam is on you."""
    STATE["breathing"] = bool(holding)
    return STATE["breathing"]


def climb():
    """Advance one node on the open traversal route (J11B.5 / J11B.6
    and the other routes). A slip resets to the last checkpoint."""
    w = _world()
    run = STATE.get("traversal")
    if run is None:
        _say(w, "No traversal route is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = run.advance()
    _say(w, "TRAVERSE: " + msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    return ok


def open_route(route_id):
    """Open any traversal route by id, from the console (Sprint 5).

    The three routes the beats name (train_outside, girder_severed_line,
    spider_scaffold) open themselves when their beat starts; the other
    thirteen are data the laptop build wires to greybox props, and a
    playtester opens them here: D.open_route("hub_alley_climb"), then
    D.climb() node by node. Opening a route replaces an open one.
    """
    w = _world()
    if route_id not in TRV.ROUTES:
        _say(w, "No traversal route %s (try: %s)." % (route_id, ", ".join(sorted(TRV.ROUTES))),
             4.0, color=(1.0, 0.7, 0.4))
        return None
    STATE["traversal"] = TRV.TraversalRun(route_id)
    _say(w, "TRAVERSE: " + STATE["traversal"].status(), 5.0, (0.85, 0.9, 1.0))
    return STATE["traversal"]


def ram():
    """PIT / ram in the open convoy chase (ch. 10)."""
    w = _world()
    chase = STATE.get("convoy")
    if chase is None:
        _say(w, "No convoy chase is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = chase.ram()
    _say(w, "CONVOY: " + msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    return ok


def pit():
    """PIT the escort car in the open convoy chase (ch. 10)."""
    w = _world()
    chase = STATE.get("convoy")
    if chase is None:
        _say(w, "No convoy chase is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = chase.pit()
    _say(w, "CONVOY: " + msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    return ok


def defib():
    """One defib beat on Rivers in the back of the ambulance (ch. 10).
    His blurry first-person view clears a little each time."""
    w = _world()
    chase = STATE.get("convoy")
    if chase is None:
        _say(w, "No convoy chase is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = chase.defib()
    _say(w, "CONVOY: " + msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    return ok


def heli():
    """Helicopter support walks fire ahead of the convoy (ch. 10)."""
    w = _world()
    chase = STATE.get("convoy")
    if chase is None:
        _say(w, "No convoy chase is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    ok, msg = chase.heli()
    _say(w, "CONVOY: " + msg, 4.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    return ok


def traversal_status():
    """Current traversal run, or that none is open."""
    run = STATE.get("traversal")
    return run.status() if run is not None else "no traversal route open"


def convoy_status():
    """Current convoy chase, or that none is open."""
    chase = STATE.get("convoy")
    return chase.status() if chase is not None else "no convoy chase open"


def setpiece_status():
    """Current set piece, or that none is open."""
    piece = STATE.get("setpiece")
    return piece.status() if piece is not None else "no set piece open"



def pick_floor(floor):
    w = _world()
    b = JB.beat(STATE["beat"])
    el = STATE["elevator"]
    if el is None or b is None:
        _say(w, "No elevator ride is open right now.", 3.0, color=(1.0, 0.7, 0.4))
        return None
    try:
        ok, msg = el.pick_floor(floor)
    except ValueError as exc:
        _say(w, str(exc), 4.0, color=(1.0, 0.7, 0.4))
        return None
    _say(w, msg, 5.0, (0.65, 0.95, 0.65) if ok else (1.0, 0.7, 0.4))
    if ok:
        _complete(w, b)
    return ok


def start_chapter(chapter):
    w = _world()
    if w is None:
        unreal.log_warning("[ECHO JOSH] start Play-In-Editor on a Josh map first")
        return False
    return _activate_chapter(w, chapter)


def skip():
    w = _world()
    b = JB.beat(STATE["beat"])
    if w is not None and b is not None:
        _complete(w, b)
    return status()
