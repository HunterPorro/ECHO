"""Historic time-travel side quests Play-In-Editor director — H1-H40.

Runs as an editor Slate tick callback while you Play-In-Editor on any
Historic map (L_Historic_China105 / L_Historic_Florence1478 /
L_Historic_Kyoto1867 / L_Historic_Egypt2650 / L_Historic_Syracuse212 /
L_Historic_Alexandria415 / L_Historic_Florence1503 /
L_Historic_London1843 / L_Historic_Paris1898 / L_Historic_Cambridge1936).
It reads the pawn's position against the trigger volumes in
historic_beats.py, exactly like the Anchors director, and walks one
quest at a time, in order.

    import echo_kit.historic_runtime as D; D.start()   # init_unreal.py arms it
    D.status()                    # current quest / beat / state
    D.start_chapter("H1")         # jump to a quest (its map must be loaded)
    D.choose(1) / D.choose("intervene")
    D.link("bark", "soak") / D.place(1) / D.pick("steps")
    D.skip()

Beat kinds (data in historic_beats.py, logic in the shared systems):
    objective / hold / checklist / dialogue / sight / collectible
        as in quest_runtime.py
    shift        a RETURN, not a ripple: a historic save makes a
                 MICRO-RIPPLE (a fact in the present), never a macro
                 state move, so the director does NOT play a timeline
                 ripple and does NOT advance the S-ladder. It teleports
                 the player to the return point and hands back to
                 ch. 13b on L_Josh_FAR — load that map to continue.
                 The trigger extra {"return": True} marks it.
    stealth      a Detection zone (combat.py): suspicion rises while a
                 guard can see you; 100% = the beat resets to its
                 checkpoint (a retry, never a death).
    puzzle       a PuzzleSession (puzzles.py): D.link / D.place / D.pick.

Chapter order and returns (historic_beats.RETURN_TO):
    H1 Cai Lun, 105 CE -> 13b (the field rig, L_Josh_FAR)
    H2 Lorenzo, 1478 -> 13b
    H3 Ryoma, 1867 -> 13b
    H4 Imhotep, c. 2650 BCE -> 13b
    H5 Archimedes, 212 BCE -> 13b
    H6 Hypatia, 415 CE -> 13b
    H7 Leonardo, 1503 -> 13b
    H8 Ada, 1843 -> 13b
    H9 Curie, 1898 -> 13b
    H10 Turing, 1936 -> 13b
    H11 Gutenberg, 1455 -> 13b
    H12 Galileo, 1633 -> 13b
    H13 Nightingale, 1854 -> 13b
    H14 Parks, 1955 -> 13b
    H15 Johnson, 1962 -> 13b
    H16 Kepler, 1609 -> 13b
    H17 Anning, 1823 -> 13b
    H18 Darwin, 1859 -> 13b
    H19 Newton, 1687 -> 13b
    H20 Tubman, 1863 -> 13b
    H21 Copernicus, 1543 -> 13b
    H22 Mendel, 1865 -> 13b
    H23 Pasteur, 1885 -> 13b
    H24 Goodall, 1960 -> 13b
    H25 Carson, 1962 -> 13b
    H26 Euclid, c. 300 BCE -> 13b
    H27 Pythagoras, c. 530 BCE -> 13b
    H28 Fleming, 1928 -> 13b
    H29 Salk, 1955 -> 13b
    H30 Franklin, 1953 -> 13b
    H31 Bell, 1876 -> 13b
    H32 Edison, 1879 -> 13b
    H33 Wright Brothers, 1903 -> 13b
    H34 Earhart, 1932 -> 13b
    H35 Armstrong, 1969 -> 13b
    H36 Tesla, 1888 -> 13b
    H37 Babbage, 1837 -> 13b
    H38 Hopper, 1952 -> 13b
    H39 Braille, 1829 -> 13b
    H40 Ride, 1983 -> 13b
All forty are optional, unlocked when Josh builds the field rig in
ch. 13b. They do not set gs.chapter — Josh stays on 13b — and they
never change the timeline state: the entry state in
historic_beats.CHAPTERS is S3, the present Josh travels FROM. The
figures are NOT fixed points (time_travel.FIXED_POINTS) — saving one
is the point of the quest, and the micro-ripple is the consequence.
The Khan child killing stays a non-playable flash (J08.4); no historic
quest touches it, and no quest targets a child.
"""
import os
import time

import unreal

from . import combat as CB
from . import dialogue as DLG
from . import game_state as GS
from . import hud as HUD
from . import lighting as LT
from . import patrols as PT
from . import puzzles as PZ
from . import time_travel as TT
from . import historic_beats as HB
from . import deepen4 as D4

# The Sprint 4 registrations (choice effects, new patrols, beat lights,
# micro-ripples) live in deepen4.py — the shared systems are owned by
# the parallel reconciling tranche right now. Merged here, at import
# time, so the sessions below see them.
D4.register()

HISTORIC_DIRECTOR_AUTOSTART = os.environ.get("ECHO_HISTORIC_DIRECTOR", "1") != "0"

CHAPTER_ORDER = ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10",
                 "H11", "H12", "H13", "H14", "H15",
                 "H16", "H17", "H18", "H19", "H20",
                 "H21", "H22", "H23", "H24", "H25",
                 "H26", "H27", "H28", "H29", "H30",
                 "H31", "H32", "H33", "H34", "H35",
                 "H36", "H37", "H38", "H39", "H40"]
HISTORIC_MAPS = (HB.MAP_H1, HB.MAP_H2, HB.MAP_H3, HB.MAP_H4, HB.MAP_H5,
                 HB.MAP_H6, HB.MAP_H7, HB.MAP_H8, HB.MAP_H9, HB.MAP_H10,
                 HB.MAP_H11, HB.MAP_H12, HB.MAP_H13, HB.MAP_H14, HB.MAP_H15,
                 HB.MAP_H16, HB.MAP_H17, HB.MAP_H18, HB.MAP_H19, HB.MAP_H20,
                 HB.MAP_H21, HB.MAP_H22, HB.MAP_H23, HB.MAP_H24, HB.MAP_H25,
                 HB.MAP_H26, HB.MAP_H27, HB.MAP_H28, HB.MAP_H29, HB.MAP_H30,
                 HB.MAP_H31, HB.MAP_H32, HB.MAP_H33, HB.MAP_H34, HB.MAP_H35,
                 HB.MAP_H36, HB.MAP_H37, HB.MAP_H38, HB.MAP_H39, HB.MAP_H40)

AMBIENT_PATROLS = {
    HB.MAP_H1: {"CaiLun": "historic_h1_cailun", "SquadAgent": "historic_h1_agent",
                "CourtOfficial": "historic_h1_courtier"},
    HB.MAP_H2: {"Lorenzo": "historic_h2_lorenzo", "PazziAssassin": "historic_h2_assassin"},
    HB.MAP_H3: {"Ryoma": "historic_h3_ryoma", "Assassin": "historic_h3_assassin",
                "SquadSearch": "historic_h3_search"},
    HB.MAP_H4: {"Imhotep": "historic_h4_imhotep", "SquadAgent": "historic_h4_agent"},
    HB.MAP_H5: {"Archimedes": "historic_h5_archimedes", "RomanSoldier": "historic_h5_soldier",
                "RomanGuard": "historic_h5_guard"},
    HB.MAP_H6: {"Hypatia": "historic_h6_hypatia", "SquadAgent": "historic_h6_agent"},
    HB.MAP_H7: {"Leonardo": "historic_h7_leonardo", "PatronsMan": "historic_h7_agent"},
    HB.MAP_H8: {"Ada": "historic_h8_ada", "SquadAgent": "historic_h8_agent"},
    HB.MAP_H9: {"Marie": "historic_h9_curie", "SquadAgent": "historic_h9_agent"},
    HB.MAP_H10: {"Turing": "historic_h10_turing", "SquadAgent": "historic_h10_agent"},
    HB.MAP_H11: {"Gutenberg": "historic_h11_gutenberg", "SquadAgent": "historic_h11_agent"},
    HB.MAP_H12: {"Galileo": "historic_h12_galileo", "SquadAgent": "historic_h12_agent"},
    HB.MAP_H13: {"Nightingale": "historic_h13_nightingale", "SquadAgent": "historic_h13_agent"},
    HB.MAP_H14: {"Rosa": "historic_h14_rosa", "SquadAgent": "historic_h14_agent"},
    HB.MAP_H15: {"Katherine": "historic_h15_katherine", "SquadAgent": "historic_h15_agent"},
    HB.MAP_H16: {"Kepler": "historic_h16_kepler", "SquadAgent": "historic_h16_agent"},
    HB.MAP_H17: {"Mary": "historic_h17_anning", "SquadAgent": "historic_h17_agent"},
    HB.MAP_H18: {"Darwin": "historic_h18_darwin", "SquadAgent": "historic_h18_agent"},
    HB.MAP_H19: {"Newton": "historic_h19_newton", "SquadAgent": "historic_h19_agent"},
    HB.MAP_H20: {"Harriet": "historic_h20_tubman", "SquadAgent": "historic_h20_agent"},
    HB.MAP_H21: {"Copernicus": "historic_h21_copernicus", "SquadAgent": "historic_h21_agent"},
    HB.MAP_H22: {"Mendel": "historic_h22_mendel", "SquadAgent": "historic_h22_agent"},
    HB.MAP_H23: {"Pasteur": "historic_h23_pasteur", "SquadAgent": "historic_h23_agent"},
    HB.MAP_H24: {"Jane": "historic_h24_goodall", "SquadAgent": "historic_h24_agent"},
    HB.MAP_H25: {"Rachel": "historic_h25_carson", "SquadAgent": "historic_h25_agent"},
    HB.MAP_H26: {"Euclid": "historic_h26_euclid", "SquadAgent": "historic_h26_agent"},
    HB.MAP_H27: {"Pythagoras": "historic_h27_pythagoras", "SquadAgent": "historic_h27_agent"},
    HB.MAP_H28: {"Fleming": "historic_h28_fleming", "SquadAgent": "historic_h28_agent"},
    HB.MAP_H29: {"Salk": "historic_h29_salk", "SquadAgent": "historic_h29_agent"},
    HB.MAP_H30: {"Franklin": "historic_h30_franklin", "SquadAgent": "historic_h30_agent"},
    HB.MAP_H31: {"Bell": "historic_h31_bell", "SquadAgent": "historic_h31_agent"},
    HB.MAP_H32: {"Edison": "historic_h32_edison", "SquadAgent": "historic_h32_agent"},
    HB.MAP_H33: {"Wrights": "historic_h33_wrights", "SquadAgent": "historic_h33_agent"},
    HB.MAP_H34: {"Earhart": "historic_h34_earhart", "SquadAgent": "historic_h34_agent"},
    HB.MAP_H35: {"Armstrong": "historic_h35_armstrong", "SquadAgent": "historic_h35_agent"},
    HB.MAP_H36: {"Tesla": "historic_h36_tesla", "SquadAgent": "historic_h36_agent"},
    HB.MAP_H37: {"Babbage": "historic_h37_babbage", "SquadAgent": "historic_h37_agent"},
    HB.MAP_H38: {"Hopper": "historic_h38_hopper", "SquadAgent": "historic_h38_agent"},
    HB.MAP_H39: {"Braille": "historic_h39_braille", "SquadAgent": "historic_h39_agent"},
    HB.MAP_H40: {"Ride": "historic_h40_ride", "SquadAgent": "historic_h40_agent"},
}

# Guards the stealth beats watch for, in order — first one found wins.
STEALTH_GUARDS = ("SquadAgent", "PazziAssassin", "Assassin", "RomanSoldier", "PatronsMan")

STATE = {"cb": None, "world": None, "chapter": None, "beat": None,
         "hold": {}, "checklist_done": set(), "inside": set(),
         "msgs": {}, "errors": 0, "choice": None, "puzzle": None,
         "detection": None, "ambient": {}, "map": None}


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
    if not any(m in name or m in path for m in HISTORIC_MAPS):
        return None
    return w


def _map_of(w):
    try:
        name = w.get_name()
    except Exception:
        return None
    for m in HISTORIC_MAPS:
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
            unreal.log("[ECHO HISTORIC] " + text)
    unreal.log("[ECHO HISTORIC] " + text)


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
        actors = list(unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name("H.NPC." + name)) or [])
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
            # Patrol specs live in historic_beats.HISTORIC_PATROLS (not
            # in patrols.PATROLS — the NPC-AI tranche owns that file
            # right now). Same Patrol class, same step() API.
            # GAP-8: this used to be a bare dict lookup, so a missing
            # spec raised KeyError on the first tick of the map and
            # killed the director. A missing spec now logs, counts an
            # error, and skips that NPC instead of crashing the tick.
            spec = HB.HISTORIC_PATROLS.get(spec_name)
            if spec is None:
                STATE["errors"] += 1
                try:
                    unreal.log("[ECHO HISTORIC] missing patrol spec %s for %s"
                               % (spec_name, name))
                except Exception:
                    pass
                continue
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
    if chapter not in HB.CHAPTERS:
        return False
    _map, _sid, _who = HB.CHAPTERS[chapter]
    # Historic quests do NOT set gs.chapter and do NOT move the timeline
    # state: Josh stays on ch. 13b, and the save is a micro-ripple.
    gs.flags.add("historic_%s_open" % chapter.lower())
    STATE["chapter"] = chapter
    STATE["map"] = _map
    b = HB.next_beat(chapter, gs.completed_beats)
    if b is None:
        return _advance_chapter(w)
    STATE["beat"] = b["id"]
    STATE["checklist_done"] = set()
    STATE["hold"] = {}
    if announce:
        figure, year, place, _what = HB.FIGURES[chapter]
        _say(w, "HISTORIC — chapter %s, %s. Save %s (%s, %s). A micro-ripple, not a rewrite." % (
            chapter, _map, figure, year, place), 8.0, (0.9, 0.95, 1.0))
    _start_beat(w)
    return True


def _advance_chapter(w):
    gs = GS.get_state()
    cur = STATE["chapter"]
    nxt = HB.RETURN_TO.get(cur)
    if cur is not None:
        gs.flags.add("historic_%s_complete" % cur.lower())
    if nxt is None:
        STATE["chapter"] = None
        STATE["beat"] = None
        _say(w, "Historic quests complete.", 8.0, (0.65, 0.95, 0.65))
        GS.save_shared()
        return False
    _say(w, "%s complete. Back to chapter %s on %s — load that map to continue." % (
        cur, nxt, HB.RETURN_MAP), 8.0, (0.65, 0.95, 0.65))
    STATE["chapter"] = None
    STATE["beat"] = None
    GS.save_shared()
    return True


def _start_beat(w):
    b = HB.beat(STATE["beat"])
    if b is None:
        return
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["detection"] = None
    trig = HB.TRIGGERS.get(b["trigger"])
    if trig and trig[0] == "stealth":
        STATE["detection"] = CB.Detection()
    try:
        from . import historic_levels as HLv
        LT.apply_beat(w, b["map"], b["id"], HLv.LIGHTS.get(b["map"], []))
    except Exception:
        pass
    if b.get("on_start"):
        _say(w, b["on_start"], 5.0, (0.85, 0.9, 1.0))
    _say(w, HUD.objective_note(b), 6.0, key="obj")


def _complete(w, b):
    gs = GS.get_state()
    gs.complete_beat(b["id"])
    STATE["choice"] = None
    STATE["puzzle"] = None
    STATE["detection"] = None
    # Beat effects (historic_beats.BEAT_EFFECTS): micro-ripples and flags.
    # No historic beat touches a fixed point — the figures are not in
    # FIXED_POINTS, and the validator enforces that.
    fx = HB.BEAT_EFFECTS.get(b["id"], {})
    if fx.get("fixed_point"):
        _ok, msg = TT.touch_fixed_point(gs, fx["fixed_point"])
        _say(w, msg, 6.0, (1.0, 0.5, 0.45))
    if fx.get("micro_ripple"):
        aid, action = fx["micro_ripple"]
        _ok, msg = TT.micro_ripple(gs, aid, action)
        _say(w, msg, 6.0, (0.65, 0.95, 0.65))
    if fx.get("flag"):
        gs.flags.add(fx["flag"])
    if b.get("on_done"):
        _say(w, b["on_done"], 6.0, (0.65, 0.95, 0.65))
    GS.save_shared()
    nxt = HB.next_beat(b["chapter"], gs.completed_beats)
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
                  "msgs": {}, "choice": None, "puzzle": None,
                  "detection": None, "ambient": {},
                  "map": _map_of(w)})
    chapter = None
    for aid in CHAPTER_ORDER:
        if not HB.next_beat(aid, gs.completed_beats) is None:
            chapter = aid
            break
    for qid in gs.erased_quests():
        _say(w, "ERASED: %s — its timeline is gone." % qid, 6.0, (1.0, 0.5, 0.45))
    _say(w, "Historic, %s. Headache %.0f." % (gs.timeline_sid, gs.headache), 6.0, (0.9, 0.95, 1.0))
    if chapter is None:
        _say(w, "All five historic quests are done. Back to ch. 13b on %s." % HB.RETURN_MAP, 6.0, key="obj")
        return
    _activate_chapter(w, chapter, announce=False)
    _say(w, "HISTORIC chapter %s — %s" % (chapter, HB.CHAPTERS[chapter][0]), 6.0, key="obj")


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
    b = HB.beat(STATE["beat"])
    if b is None:
        return
    v = pawn.get_actor_location()
    p = (v.x, v.y, v.z)
    now_in = set(tid for tid, trig in HB.TRIGGERS.items() if _inside(p, trig))
    entered = now_in - STATE["inside"]
    STATE["inside"] = now_in

    entries = HB.CHECKLIST.get(b["id"], [])
    if entries:
        for tid, label in entries:
            if tid in entered:
                STATE["checklist_done"].add(tid)
                _say(w, "%s  (%d/%d)" % (label, len(STATE["checklist_done"]), len(entries)),
                     3.0, (0.65, 0.95, 0.65))
        if len(STATE["checklist_done"]) >= len(entries):
            _complete(w, b)
        return

    trig = HB.TRIGGERS.get(b["trigger"])
    if trig is None:
        return
    kind = trig[0]
    if kind == "dialogue":
        if b["trigger"] in entered and STATE["choice"] is None:
            raw = HB.DIALOGUE.get(b["id"], [])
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
            # Historic return: a micro-ripple was already applied by the
            # final beat's effect — no macro ripple, no state change.
            _teleport(w, pawn, trig[5]["to"])
            _complete(w, b)
        return
    if kind == "collectible":
        if b["trigger"] in entered:
            for a in _tagged(w, "H.Collectible"):
                try:
                    a.set_actor_hidden_in_game(True)
                except Exception:
                    pass
            _complete(w, b)
        return
    if kind == "stealth":
        det = STATE["detection"]
        if det is not None and b["trigger"] in now_in:
            guard = None
            for name in STEALTH_GUARDS:
                guard = _npc_actor(w, name)
                if guard is not None:
                    break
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
            need = 3.0
            h = STATE["hold"].get(b["trigger"], 0.0) + dt
            STATE["hold"][b["trigger"]] = h
            if h >= need and det.suspicion < 100.0:
                STATE["hold"].pop(b["trigger"], None)
                _complete(w, b)
        else:
            STATE["hold"].pop(b["trigger"], None)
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
    _complete(w, b)


def _safe_tick(dt):
    try:
        _tick(dt)
    except Exception as exc:
        STATE["errors"] += 1
        if STATE["errors"] <= 5:
            unreal.log_warning("[ECHO HISTORIC] director tick: %s" % exc)
        if STATE["errors"] > 200:
            stop()


# ----------------------------------------------------------------------------------- API
def start():
    if STATE["cb"] is not None:
        return True
    try:
        STATE["cb"] = unreal.register_slate_post_tick_callback(_safe_tick)
        unreal.log("[ECHO HISTORIC] historic director armed (Play-In-Editor on the Historic maps)")
        return True
    except Exception as exc:
        unreal.log_warning("[ECHO HISTORIC] could not arm the director: %s" % exc)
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
    b = HB.beat(STATE["beat"])
    s = "historic ch %s | beat %s (%s) | state %s | headache %.0f | choice %s | puzzle %s" % (
        STATE["chapter"] or "-", b["id"] if b else "-",
        b["name"] if b else "none", gs.timeline_sid, gs.headache,
        STATE["choice"].beat_id if STATE["choice"] else "-",
        STATE["puzzle"].beat_id if STATE["puzzle"] else "-")
    unreal.log("[ECHO HISTORIC] " + s)
    return s


def choose(which):
    w = _world()
    b = HB.beat(STATE["beat"])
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
    b = HB.beat(STATE["beat"])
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
    b = HB.beat(STATE["beat"])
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
    b = HB.beat(STATE["beat"])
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


def start_chapter(chapter):
    w = _world()
    if w is None:
        unreal.log_warning("[ECHO HISTORIC] start Play-In-Editor on a Historic map first")
        return False
    return _activate_chapter(w, chapter)


def skip():
    w = _world()
    b = HB.beat(STATE["beat"])
    if w is not None and b is not None:
        _complete(w, b)
    return status()
