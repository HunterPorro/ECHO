"""Intro level builders (chapters 1-5) - greybox v0.1.

Builds the four new intro maps as greybox shells (untextured boxes, real
dimensions, real trigger positions) using the same util helpers as gala.py
and trial1.py. No binary .uasset is edited: everything here is generated
geometry + TriggerBoxes + PlayerStarts + Notes, all tagged ECHO_GEN so a
re-run deletes them first (util.clear_generated_actors).

    L_Intro_RiversHome    ch. 1 (Isabella), ch. 2 (Rivers home / board), ch. 4
    L_Intro_Funeral       ch. 2, the rainy funeral
    L_Intro_KillersHouse  ch. 3, the robbers' house
    L_Intro_Lab           ch. 5, Project Isabella

The gala (ch. P) already exists - gala.py owns it, this module does not touch it.

Grids and marks come from intro_beats.py (MAP_BOUNDS, MARKS, ROUTES) so the
levels and the beat data can never drift apart: this module reads them, it
does not restate them. Rooms below are the shell geometry for those marks.

LIGHTS are applied by lighting.py (lighting.apply_lights) at the end of
build_map() — point/spot/directional actors, tagged ECHO.Light.<map>,
retuned per beat by the intro director (lighting.apply_beat).

Run from the editor (Hunter's laptop):  ECHO_STAGES=intro python echo_build_all.py
or in the Output Log Python console:  from echo_kit import intro_levels; intro_levels.build_all()
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import intro_beats as IB

MAP_HOME = IB.MAP_HOME
MAP_FUNERAL = IB.MAP_FUNERAL
MAP_KILLERS = IB.MAP_KILLERS
MAP_LAB = IB.MAP_LAB

CEIL = 340.0
WALL = 20.0

# ----------------------------------------------------------------------------------------- layouts
# rooms: (label, min xyz, max xyz) - floor + ceiling + outer walls are built
# from these. Interior walls / doorways are v0.2 (the routes in intro_beats
# ROUTES are the walkable spine the v0.2 walls must not block).
ROOMS = {
    MAP_HOME: [
        ("Entry", (-400, -300, 0), (400, 300, CEIL)),
        ("Hallway", (400, -300, 0), (900, 300, CEIL)),
        ("LivingRoom", (600, -300, 0), (1200, 300, CEIL)),
        ("Kitchen", (600, 300, 0), (1200, 1000, CEIL)),
        ("Bedroom", (600, -1000, 0), (1200, -300, CEIL)),
        ("GarageBoard", (1200, -1000, 0), (2000, -300, CEIL)),
        ("HarvardRoom", (1200, 300, 0), (2000, 1000, CEIL)),
    ],
    MAP_FUNERAL: [
        ("Cemetery", (-2000, -1200, 0), (1600, 1200, CEIL)),
        ("Chapel", (-2000, -600, 0), (-1400, 600, 500)),
    ],
    MAP_KILLERS: [
        ("Street", (-600, -1000, 0), (1200, 1000, CEIL)),
        ("House", (1200, -1000, 0), (2400, 1000, CEIL)),
        ("LivingRoom", (1400, -300, 0), (1900, 300, CEIL)),
        ("Kitchen", (1700, 300, 0), (2200, 800, CEIL)),
    ],
    MAP_LAB: [
        ("LabHall", (-200, -1200, 0), (2600, 1200, 600)),
        ("ControlRoom", (-200, 600, 0), (800, 1200, 400)),
    ],
}

# props: (label, centre, size, room) - story objects, greybox boxes for now.
PROPS = {
    MAP_HOME: [
        ("FrontDoor", (0, 0, 160), (WALL, 200, 320), "Entry"),
        ("Sofa", (900, -150, 60), (300, 120, 120), "LivingRoom"),
        ("TV", (1150, -150, 200), (20, 160, 100), "LivingRoom"),
        ("PurseTable", (400, 0, 90), (120, 80, 180), "Hallway"),
        ("KitchenCounter", (900, 800, 110), (400, 100, 220), "Kitchen"),
        ("InvestigationBoard", (1600, -650, 200), (20, 400, 260), "GarageBoard"),
        ("Whiteboard", (1700, -650, 200), (20, 300, 200), "GarageBoard"),
        ("WitmoreTable", (1600, 650, 90), (300, 150, 180), "HarvardRoom"),
        ("Bed", (900, -650, 70), (220, 180, 140), "Bedroom"),
        ("Limo", (-200, 0, 110), (500, 200, 220), "Entry"),
        # Sprint 1 deepening: the heels by the door (I02a), the hallway
        # phone (R01a), the drawer (T02a), the voicemail machine (L03).
        ("Heels", (600, 200, 20), (40, 30, 15), "Hallway"),
        ("Phone", (400, 300, 110), (30, 20, 15), "Hallway"),
        ("Drawer", (1500, -500, 90), (120, 60, 180), "GarageBoard"),
        ("VoicemailMachine", (900, -650, 110), (40, 30, 20), "Bedroom"),
    ],
    MAP_FUNERAL: [
        ("Casket", (0, 0, 80), (220, 80, 160), "Cemetery"),
        ("Lilies", (0, 150, 40), (120, 60, 80), "Cemetery"),
        ("ChapelDoor", (-1400, 0, 200), (WALL, 240, 400), "Chapel"),
        ("Headstone_01", (-800, -600, 80), (80, 30, 160), "Cemetery"),
        ("Headstone_02", (-800, 600, 80), (80, 30, 160), "Cemetery"),
        ("Headstone_03", (800, -800, 80), (80, 30, 160), "Cemetery"),
        ("Tent", (600, 600, 260), (400, 400, 40), "Cemetery"),
        ("MournerBench", (600, 400, 60), (200, 80, 120), "Cemetery"),
    ],
    MAP_KILLERS: [
        ("TV", (1850, -150, 200), (20, 160, 100), "LivingRoom"),
        ("Couch", (1600, 0, 60), (260, 120, 120), "LivingRoom"),
        ("BackDoor", (1200, -700, 160), (200, WALL, 320), "House"),
        ("FrontDoor", (1200, 0, 160), (200, WALL, 320), "House"),
        ("Stove", (1900, 700, 110), (120, 80, 220), "Kitchen"),
        ("Candle", (1900, 500, 110), (20, 20, 30), "Kitchen"),
        # Sprint 1 deepening: the cash roll (C03 collectible) and the
        # back window Rivers looks through (A02a).
        ("CashRoll", (1900, 700, 60), (30, 20, 15), "Kitchen"),
        ("BackWindow", (1300, -700, 200), (20, 200, 160), "House"),
    ],
    MAP_LAB: [
        ("PortalRing", (1200, 0, 320), (80, 800, 640), "LabHall"),
        ("ControlDesks", (500, 900, 110), (300, 600, 220), "ControlRoom"),
        ("GlassCage", (1900, 900, 180), (240, 240, 360), "LabHall"),
        ("BigScreen", (2100, 0, 300), (20, 600, 400), "LabHall"),
        ("ServerRacks", (0, -900, 150), (400, 100, 300), "LabHall"),
        ("Crane", (1200, 500, 550), (600, 40, 40), "LabHall"),
        # Sprint 1 deepening: the crew desks where Priya and Owen work (S01a).
        ("CrewDesks", (800, 900, 110), (300, 400, 220), "LabHall"),
    ],
}

# lights: (label, location, kelvin, intensity cd, radius) - DATA ONLY in v0.1.
# Laptop pass: apply with trial1.light() (same signature as the Trial 1 lights).
LIGHTS = {
    MAP_HOME: [
        ("HallLamp", (400, 0, 300), 2700, 400, 1200),
        ("LivingWindow", (900, -250, 250), 6500, 200, 1000),
        ("GarageWorkLamp", (1600, -650, 300), 3200, 600, 1500),
        ("HarvardLamp", (1600, 650, 300), 3000, 500, 1200),
    ],
    MAP_FUNERAL: [
        ("Overcast", (0, 0, 3000), 6500, 800, 6000),
        ("ChapelGlow", (-1400, 0, 300), 2800, 500, 1500),
    ],
    MAP_KILLERS: [
        ("TVGlow", (1850, -150, 200), 7000, 300, 900),
        ("StreetLamp", (0, 0, 400), 2700, 400, 1500),
    ],
    MAP_LAB: [
        ("PortalCore", (1200, 0, 320), 9000, 1500, 3000),
        ("ControlRoom", (500, 900, 350), 5000, 600, 1800),
        ("LabHaze", (600, 0, 500), 4500, 400, 3000),
    ],
}

# NPC spawn points: (label, location, yaw) - tagged INTRO.NPC.<name>, the
# intro director moves them to each beat's companions positions.
# Locations are the beats' companion positions (intro_beats.py), so an NPC
# is never spawned somewhere the director will not use.
NPCS = {
    MAP_HOME: [("Robber1", (1200, 300, 0), 180), ("Robber2", (1200, -300, 0), 180),
               ("Witmore", (1500, 650, 0), 0),
               ("Driver", (-200, 200, 0), 90)],
    MAP_FUNERAL: [("Friend", (300, 400, 0), 180),
                  ("AuntCelia", (600, 600, 0), 180)],
    MAP_KILLERS: [("Robber1", (1700, 300, 0), 180), ("Robber2", (1700, -300, 0), 180)],
    MAP_LAB: [("Assistant", (800, 900, 0), 180), ("Employee", (2000, 300, 0), 180),
              ("Tyler", (1000, 300, 0), 90), ("John", (1000, -300, 0), 90),
              ("Priya", (800, 700, 0), 180), ("Owen", (800, 1100, 0), 180)],
}


# ----------------------------------------------------------------------------------------- builders
def _open_or_create(map_name):
    path = S.MAP_DIR + "/" + map_name
    ls = U.level_sub()
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        log("loading existing level " + path)
        if not ls.load_level(path):
            raise RuntimeError("load_level failed: " + path)
        clear_generated_actors()
    else:
        log("creating level " + path)
        unreal.EditorAssetLibrary.make_directory(S.MAP_DIR)
        try:
            ok = ls.new_level(path, False)
        except TypeError:
            ok = ls.new_level(path)
        if not ok:
            raise RuntimeError("new_level failed: " + path)
    return path


def _add_tags(actor, tags):
    try:
        cur = list(actor.get_editor_property("tags") or [])
        cur += [unreal.Name(t) for t in tags]
        actor.set_editor_property("tags", cur)
    except Exception as exc:
        warn("intro tagging: %s" % exc)


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Intro/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["INTRO", "INTRO.Trigger", "INTRO.Id.%s" % tid, "INTRO.Kind.%s" % kind]
    if beat:
        tags.append("INTRO.Beat.%s" % beat)
    for k, v in (extra or {}).items():
        tags.append("INTRO.%s.%s" % (k.capitalize(), v if not isinstance(v, (tuple, list)) else "_".join(str(int(q)) for q in v)))
    _add_tags(a, tags)
    return a


def _shell(map_name):
    """Floor, ceiling and outer walls for every room. Interior walls are v0.2."""
    for label, mn, mx in ROOMS[map_name]:
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Intro_%s_Floor" % label, folder="Intro/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Intro_%s_Ceiling" % label, folder="Intro/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Intro_%s_Wall" % label, folder="Intro/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Intro_%s_Wall" % label, folder="Intro/Environment")


def _props(map_name):
    for label, centre, size, _room in PROPS[map_name]:
        box(centre, size, None, label="Intro_%s" % label, folder="Intro/Props")


def _gameplay(map_name):
    marks = IB.MARKS[map_name]
    ps = marks["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + IB.CAPSULE_Z), (0, ps[3], 0),
          "PlayerStart_Intro", "Intro/Gameplay")
    # beat triggers + free lore / collectible triggers (beat None)
    for tid, (kind, c, size, beat, text, extra) in IB.TRIGGERS.items():
        if beat:
            b = IB.beat(beat)
            if b is None or b["map"] != map_name:
                continue
        else:
            # free trigger: belongs to this map if its centre is inside the map bounds
            mnx, mxx, mny, mxy, _z = IB.MAP_BOUNDS[map_name]
            if not (mnx <= c[0] <= mxx and mny <= c[1] <= mxy):
                continue
        _trigger(tid, kind, c, size, beat, text, extra)
    # collectible meshes (small boxes until the real props exist)
    for tid, (kind, c, size, beat, text, extra) in IB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        mnx, mxx, mny, mxy, _z = IB.MAP_BOUNDS[map_name]
        if not (mnx <= c[0] <= mxx and mny <= c[1] <= mxy):
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Intro_%s" % extra["mesh"], folder="Intro/Collectibles", movable=True)
        _add_tags(a, ["INTRO", "INTRO.Collectible", "INTRO.Id.%s" % tid])
    # marks + checkpoints as TargetPoints
    for name, (x, y, z, yaw) in marks.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + IB.CAPSULE_Z), (0, yaw, 0),
                   "MARK_%s" % name, "Intro/Gameplay/Marks")
        _add_tags(tp, ["INTRO", "INTRO.Mark", "INTRO.Mark.%s" % name])
    for b in IB.BEATS:
        if b["map"] != map_name:
            continue
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + IB.CAPSULE_Z), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Intro/Gameplay/Checkpoints")
        _add_tags(tp, ["INTRO", "INTRO.Checkpoint", "INTRO.Checkpoint.%s" % b["id"]])
    for name, loc, yaw in NPCS.get(map_name, []):
        # mannequin placeholder, same as Trial 1's cast: no collision, tagged for the director
        a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), "INTRO_NPC_%s" % name, "Intro/Cast")
        _add_tags(a, ["INTRO", "INTRO.NPC", "INTRO.NPC.%s" % name])
    for b in IB.BEATS:
        if b["map"] != map_name:
            continue
        k = IB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Intro/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s\nLight: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"], b["light_guide"]), quiet=True)
        except Exception:
            pass
    # GameMode override + kill Z (same as the gala / Trial 1)
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - intro uses the default GameMode (fly-cam pawn)")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("intro GameMode override: " + gm_path)
    except Exception as exc:
        warn("intro game mode override: %s" % exc)


def build_map(map_name):
    with U.step("intro level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("intro shell %s" % map_name):
        _shell(map_name)
    with U.step("intro props %s" % map_name):
        _props(map_name)
    with U.step("intro gameplay %s" % map_name):
        _gameplay(map_name)
    with U.step("intro lights %s" % map_name):
        from . import lighting as LT
        LT.apply_lights(U.editor_world(), map_name, LIGHTS[map_name])
    with U.step("save intro level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("intro level built: %s (lights applied — see LIGHTS in intro_levels.py)" % map_name)
    return map_name


def build_all():
    for m in (MAP_HOME, MAP_FUNERAL, MAP_KILLERS, MAP_LAB):
        build_map(m)
    log("intro levels done: %s" % ", ".join((MAP_HOME, MAP_FUNERAL, MAP_KILLERS, MAP_LAB)))


def export_layout():
    data = {"rooms": ROOMS, "props": PROPS, "lights": LIGHTS,
            "marks": IB.MARKS, "routes": IB.ROUTES, "bounds": IB.MAP_BOUNDS,
            "npcs": NPCS,
            "triggers": {k: [v[0], list(v[1]), list(v[2]), v[3], v[4]] for k, v in IB.TRIGGERS.items()}}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_intro_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("intro layout -> %s" % p)
    except Exception as exc:
        warn("intro layout export: %s" % exc)
    return data
