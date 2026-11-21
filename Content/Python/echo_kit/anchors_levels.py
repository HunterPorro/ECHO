"""Anchor level builders — greybox v0.1 for the anchor maps.

Same pattern as trials_levels.py: generated geometry + TriggerBoxes +
PlayerStarts + Notes, all tagged ECHO_GEN so a re-run deletes them
first. No binary .uasset is edited. Triggers, marks and checkpoints
come from anchors_beats.py (one source of truth — the validator fails
the build if a trigger leaves its map's bounds); rescue-quest triggers
come from rescue_anchors.py the same way.

Maps:
    L_Anchor_Bodega2010    A2 — 2010 Delancey Street bodega, alive
    L_Anchor_RobberyNight  A3 — the night Isabella died, Rivers' house
    L_Anchor_Chicago1900s  A4 — early-1900s Chicago, raid aftermath
    L_Anchor_Changan       R1 — Tang dynasty Chang'an (rescue quest)
    L_Anchor_Steppe        R2 — Mongolia, 1100s (rescue quest)
    (R3 reuses L_Anchor_Chicago1900s.)

LIGHTS are applied by lighting.py at the end of build_map(), tagged
ECHO.Light.<map>.<label>, retuned per beat by anchors_runtime.py.

Run from the editor (Hunter's laptop):  ECHO_STAGES=anchors python echo_build_all.py
or in the Output Log Python console:  from echo_kit import anchors_levels; anchors_levels.build_all()
Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import anchors_beats as AB
from . import lighting as LT
from . import rescue_anchors as RB

GROUND = AB.GROUND
CEIL = 340.0
WALL = 20.0

DISTRICTS = {
    AB.MAP_A2: [
        ("Bodega", (-1400, -700, 0), (-400, 700, CEIL)),
        ("Street", (-2000, -1500, 0), (-1400, 1500, CEIL)),
        ("BackRoom", (-1400, -1500, 0), (-400, -700, CEIL)),
    ],
    AB.MAP_A3: [
        ("House", (200, -700, 0), (1400, 700, CEIL)),
        ("Garden", (-1800, -900, 0), (-600, 900, 300)),
        ("Street", (-1800, -1500, 0), (200, -900, CEIL)),
    ],
    AB.MAP_A4: [
        ("Apartment", (200, -700, 0), (1400, 700, CEIL)),
        ("Hallway", (-600, -500, 0), (200, 500, CEIL)),
        ("Street", (-2500, -2000, 0), (-600, 2000, CEIL)),
        ("Alley", (-2500, -2000, 0), (-600, -1200, CEIL)),
    ],
    AB.MAP_R1: [
        ("Observatory", (-1500, 0, 0), (-500, 1000, CEIL)),
        ("Street", (-2500, -2000, 0), (2500, -400, CEIL)),
        ("Gate", (1500, -500, 0), (2500, 500, CEIL)),
    ],
    AB.MAP_R2: [
        ("Camp", (-2000, -1000, 0), (-500, 1000, CEIL)),
        ("Steppe", (-500, -2000, 0), (2500, 2000, CEIL)),
    ],
}

PROPS = {
    AB.MAP_A2: [
        ("CounterBox", (-800, 0, 100), (300, 80, 200), "Bodega", None),
        ("ShelfRow", (-600, 400, 100), (400, 60, 200), "Bodega", None),
        ("WallNote", (-700, -400, 150), (40, 40, 80), "Bodega", None),
        ("DoorFrame", (-1400, 0, 150), (60, 200, 300), "Street", None),
        # Sprint 4: the mat the spare key hides under, the shutter at closing.
        ("MatKey", (-800, -300, 100), (40, 40, 20), "Bodega", None),
        ("ShutterBox", (-1200, 600, 100), (200, 60, 200), "Bodega", None),
    ],
    AB.MAP_A3: [
        ("HouseWall", (800, 0, 150), (400, 60, 300), "House", None),
        ("GardenFence", (-1500, -600, 80), (300, 20, 160), "Garden", None),
        ("SquadCar", (-600, -400, 100), (300, 150, 200), "Garden", None),
        # Sprint 4: the ambulance, arriving too late.
        ("AmbulanceBox", (-1000, -1200, 100), (300, 150, 200), "Street", None),
    ],
    AB.MAP_A4: [
        ("DeskBox", (1000, 300, 100), (200, 120, 160), "Apartment", None),
        ("HallDoor", (0, 0, 150), (60, 200, 300), "Hallway", None),
        ("StreetCart", (-1500, 0, 100), (200, 120, 160), "Street", None),
        ("AlleyCrates", (-1800, -1600, 90), (200, 200, 180), "Alley", None),
        # Sprint 4: the landlady's door, in the hallway.
        ("LandladyDoor", (0, 400, 150), (60, 200, 300), "Hallway", None),
    ],
    AB.MAP_R1: [
        ("ObservatoryTable", (-1000, 500, 100), (200, 120, 160), "Observatory", None),
        ("ScrollStack", (-600, 900, 90), (120, 80, 60), "Observatory", None),
        ("LanternPost", (500, -500, 120), (40, 40, 200), "Street", None),
        ("GateArch", (2000, 0, 150), (60, 200, 300), "Gate", None),
    ],
    AB.MAP_R2: [
        ("FeltTent", (-1000, 500, 100), (300, 200, 200), "Camp", None),
        ("CampFire", (-1500, 0, 60), (120, 120, 40), "Camp", None),
        ("TrailMarker", (1000, 1000, 90), (60, 60, 120), "Steppe", None),
        ("RidgeRock", (1500, -1000, 100), (200, 200, 150), "Steppe", None),
    ],
}

NPCS = {
    AB.MAP_A2: [
        ("Dad", (-800, 100, GROUND), 0),
        ("YoungerJosh", (-600, -200, GROUND), 0),
        # Sprint 4: the regular, browsing while the shop is alive.
        ("Regular", (-600, 300, GROUND), 0),
    ],
    AB.MAP_A3: [
        ("Robber1", (-1200, 100, GROUND), 180),
        ("Robber2", (-1200, -100, GROUND), 180),
        ("SquadLeader", (-600, -400, GROUND), 0),
        # Sprint 4: the medic, from the ambulance to the door.
        ("Medic", (-1000, -1000, GROUND), 0),
    ],
    AB.MAP_A4: [
        ("NeighbourBoy", (0, 100, GROUND), 0),
        ("SquadAgent", (800, -300, GROUND), 180),
        # Sprint 4: the landlady, in the hallway with her broom.
        ("Landlady", (0, 200, GROUND), 0),
    ],
    AB.MAP_R1: [
        ("Scholar", (-1000, 600, GROUND), 0),
        ("SquadAgent", (0, -1000, GROUND), 180),
    ],
    AB.MAP_R2: [
        ("Boy", (-1000, 400, GROUND), 0),
        ("Elder", (-1500, 100, GROUND), 0),
        ("SquadAgent", (500, 0, GROUND), 180),
    ],
}

LIGHTS = {
    AB.MAP_A2: [
        ("BodegaLamp", (-1000, 0, 300), 2700, 500, 1500),
        ("StreetLamp2010", (-1800, 0, 300), 4500, 500, 1500),
        ("ShelfLamp", (-600, 400, 300), 2700, 300, 1000),
    ],
    AB.MAP_A3: [
        ("HouseLamp", (800, 0, 300), 2700, 500, 1500),
        ("StreetMoon", (-1200, 0, 3000), 6500, 700, 4000),
        ("GardenLamp", (-1500, -600, 300), 2700, 300, 1000),
    ],
    AB.MAP_A4: [
        ("ApartmentLamp", (800, 0, 300), 2700, 500, 1500),
        ("HallLamp", (0, 0, 300), 2700, 400, 1200),
        ("StreetLamp1900", (-2200, 0, 300), 2700, 400, 1200),
    ],
    AB.MAP_R1: [
        ("ObservatoryLamp", (-1000, 500, 300), 2700, 500, 1500),
        ("StreetLampChangan", (0, -1000, 300), 4500, 400, 1200),
        ("GateLamp", (2000, 0, 300), 2700, 400, 1200),
    ],
    AB.MAP_R2: [
        ("CampFireLight", (-1500, 0, 200), 2200, 400, 1200),
        ("TentLamp", (-1000, 500, 300), 2700, 300, 1000),
        ("SteppeMoon", (1000, 0, 3000), 6500, 700, 4000),
    ],
}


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
        warn("anchors tagging: %s" % exc)


def _state_tags(states):
    if states is None:
        return ["ECHO.StateActor", "ECHO.State.Base"]
    return ["ECHO.StateActor"] + ["ECHO.State." + s for s in states]


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Anchors/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["A", "A.Trigger", "A.Id.%s" % tid, "A.Kind.%s" % kind]
    if beat:
        tags.append("A.Beat.%s" % beat)
    _add_tags(a, tags)
    return a


def _shell(map_name):
    for label, mn, mx in DISTRICTS[map_name]:
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Anchors_%s_Floor" % label, folder="Anchors/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Anchors_%s_Ceiling" % label, folder="Anchors/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Anchors_%s_Wall" % label, folder="Anchors/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Anchors_%s_Wall" % label, folder="Anchors/Environment")


def _props(map_name):
    for label, centre, size, _district, states in PROPS[map_name]:
        a = box(centre, size, None, label="Anchors_%s" % label, folder="Anchors/Props")
        _add_tags(a, _state_tags(states))


def _gameplay(map_name):
    marks = AB.MARKS[map_name]
    ps = marks["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + 90.0), (0, ps[3], 0),
          "PlayerStart_Anchors_%s" % map_name, "Anchors/Gameplay")
    beats = [b for b in AB.BEATS if b["map"] == map_name]
    # Rescue quests (rescue_anchors.py): their beats live in RB, not AB.
    # R3 plays on the A4 map, so its triggers land here alongside A4's.
    rbeats = [b for b in RB.BEATS if RB.QUESTS[b["quest"]]["map"] == map_name]
    for tid, (kind, c, size, beat, text, extra) in AB.TRIGGERS.items():
        b = AB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for tid, (kind, c, size, beat, text, extra) in RB.TRIGGERS.items():
        b = RB.beat(beat)
        if b is None or RB.QUESTS[b["quest"]]["map"] != map_name:
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for tid, (kind, c, size, beat, text, extra) in AB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        b = AB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Anchors_%s" % extra["mesh"], folder="Anchors/Collectibles", movable=True)
        _add_tags(a, ["A", "A.Collectible", "A.Id.%s" % tid])
    for name, (x, y, z, yaw) in marks.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "MARK_%s" % name, "Anchors/Gameplay/Marks")
        _add_tags(tp, ["A", "A.Mark", "A.Mark.%s" % name])
    for b in beats + rbeats:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Anchors/Gameplay/Checkpoints")
        _add_tags(tp, ["A", "A.Checkpoint", "A.Checkpoint.%s" % b["id"]])
    for name, loc, yaw in NPCS.get(map_name, []):
        a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), "A_NPC_%s" % name, "Anchors/Cast")
        _add_tags(a, ["A", "A.NPC", "A.NPC.%s" % name])
    for b in beats + rbeats:
        k = AB.TRIGGERS.get(b["trigger"]) or RB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Anchors/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"]), quiet=True)
        except Exception:
            pass
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - anchors maps use the default GameMode")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("anchors GameMode override: " + gm_path)
    except Exception as exc:
        warn("anchors game mode override: %s" % exc)


def build_map(map_name):
    with U.step("anchors level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("anchors shell %s" % map_name):
        _shell(map_name)
    with U.step("anchors props %s" % map_name):
        _props(map_name)
    with U.step("anchors gameplay %s" % map_name):
        _gameplay(map_name)
    with U.step("anchors lights %s" % map_name):
        LT.apply_lights(U.editor_world(), map_name, LIGHTS[map_name])
    with U.step("save anchors level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("anchors level built: %s (lights applied — see LIGHTS in anchors_levels.py)" % map_name)
    return map_name


def build_all():
    for map_name in (AB.MAP_A2, AB.MAP_A3, AB.MAP_A4, AB.MAP_R1, AB.MAP_R2):
        build_map(map_name)
    log("anchors levels done: %s" % ", ".join((AB.MAP_A2, AB.MAP_A3, AB.MAP_A4, AB.MAP_R1, AB.MAP_R2)))


def export_layout():
    data = {"districts": DISTRICTS, "props": PROPS, "lights": LIGHTS,
            "marks": AB.MARKS, "bounds": AB.MAP_BOUNDS, "npcs": NPCS,
            "triggers": {k: [v[0], list(v[1]), list(v[2]), v[3], v[4]] for k, v in AB.TRIGGERS.items()}}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_anchors_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("anchors layout -> %s" % p)
    except Exception as exc:
        warn("anchors layout export: %s" % exc)
