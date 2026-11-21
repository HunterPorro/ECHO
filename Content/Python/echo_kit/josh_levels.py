"""Josh arc level builders — greybox v0.1 for the five new maps.

Same pattern as hub_levels.py / intro_levels.py: generated geometry +
TriggerBoxes + PlayerStarts + Notes, all tagged ECHO_GEN so a re-run
deletes them first. No binary .uasset is edited. Triggers, marks and
checkpoints come from josh_beats.py (one source of truth — the
validator fails the build if a trigger leaves its map's bounds).

Maps:
    L_Josh_Riverside   ch. 7, 8, 9, 9b, 11b, 13c — S2 Riverside, the
                       school, the Elevated, Josh's street, the
                       Chicago flat (ch. 8 anchor, one room)
    L_Josh_Sewers      ch. 11 (rehearsal), 14 — planning room + sewers
    L_Josh_FAR         ch. 12, 13, 13b — snowy bridge, warehouse, yard
    L_Josh_Campus      ch. 15, 16, 17 — guard room, spider hall, glass
                       elevator shaft, lab, camera room
    L_Miami1989        ch. 18, 19 — 1989 Miami street, clothing store,
                       Miami High, the library

State tagging (timeline_runtime.py): props that only exist in some
states get ECHO.StateActor + ECHO.State.<sid> per state; everything
else is Base. The S2 ruined school, the S3 wall/checkpoint and the
S3a vacant lot are the state-tagged props here — the hub's wall is
already tagged in hub_levels.py, this is the Josh-map half of it.

LIGHTS are applied by lighting.py at the end of build_map(), tagged
ECHO.Light.<map>.<label>, retuned per beat by josh_runtime.py.

Run from the editor (Hunter's laptop):  ECHO_STAGES=josh python echo_build_all.py
or in the Output Log Python console:  from echo_kit import josh_levels; josh_levels.build_all()
Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import josh_beats as JB
from . import lighting as LT

GROUND = JB.GROUND
CEIL = 340.0
WALL = 20.0

# map -> [(label, min xyz, max xyz)] — floor + ceiling + outer walls.
DISTRICTS = {
    JB.MAP_RIVERSIDE: [
        ("Riverside", (-3000, 0, 0), (0, 3000, CEIL)),
        ("Downtown", (0, 0, 0), (3000, 3000, CEIL)),
        ("Harbor", (-3000, -3000, 0), (0, 0, CEIL)),
        ("South", (0, -3000, 0), (3000, 0, CEIL)),
    ],
    JB.MAP_SEWERS: [
        ("PlanningRoom", (-2000, -1500, 0), (-1000, 1500, CEIL)),
        ("SewerTunnel", (-1000, -500, 0), (1000, 500, CEIL)),
        ("ManholeShaft", (1000, -500, 0), (2000, 500, CEIL)),
    ],
    JB.MAP_FAR: [
        ("Bridge", (-2000, -1500, 0), (-1000, 1500, CEIL)),
        ("Warehouse", (-1000, -1500, 0), (1000, 1500, CEIL)),
        ("Yard", (1000, -1500, 0), (2000, 1500, CEIL)),
    ],
    JB.MAP_CAMPUS: [
        ("GuardRoom", (-3000, 0, 0), (0, 3000, CEIL)),
        ("SpiderHall", (0, -1500, 0), (1500, 1500, CEIL)),
        ("ElevatorShaft", (1000, -500, 0), (2000, 500, CEIL)),
        ("Lab", (2000, -1500, 0), (3000, 1500, CEIL)),
        ("CameraRoom", (-3000, -3000, 0), (0, 0, CEIL)),
    ],
    JB.MAP_MIAMI: [
        ("Street", (-3000, -2000, 0), (1000, 2000, CEIL)),
        ("ClothingStore", (-1000, 0, 0), (1000, 1000, CEIL)),
        ("MiamiHigh", (1000, -2000, 0), (3000, 2000, CEIL)),
        ("Library", (2000, -1000, 0), (3000, 0, CEIL)),
    ],
}

# map -> [(label, centre, size, district, state tags or None for Base)]
# State tags are timeline states the prop exists in; None = every state.
PROPS = {
    JB.MAP_RIVERSIDE: [
        ("BodegaCounter", (-1500, 1000, 60), (300, 120, 120), "Riverside", ["S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5"]),
        ("RuinedSchool", (1500, 1500, 100), (600, 400, 200), "Downtown", ["S2", "S2a", "S3", "S3a", "S4"]),
        ("SchoolDesks", (1500, 1500, 60), (400, 200, 120), "Downtown", ["S2", "S2a", "S3", "S3a", "S4", "S5"]),
        ("Billboard", (-500, 2000, 200), (400, 20, 300), "Riverside", None),
        ("Sandbags", (0, 1500, 50), (300, 100, 100), "Riverside", ["S2", "S2a", "S3"]),
        ("CheckpointBooth", (1500, 500, 110), (200, 200, 220), "Downtown", ["S3", "S3a"]),
        ("JoshsHouse", (-2500, -1500, 150), (400, 300, 300), "Harbor", ["S0", "S1", "S1a", "S1b", "S2", "S3"]),
        ("VacantLot", (-2500, -1500, 20), (400, 300, 40), "Harbor", ["S2a", "S3a"]),
        ("ElevatedTrack", (0, -2000, 300), (2000, 100, 60), "South", None),
        ("ChicagoFlatWall", (2500, -2500, 160), (400, 20, 320), "South", None),
        ("ChicagoFlatInterior", (2500, -2500, 160), (400, 300, 320), "South", None),
        ("ConvoyTruck", (500, -1000, 100), (400, 200, 200), "South", ["S2", "S3"]),
        ("Ambulance", (0, -1000, 100), (400, 200, 200), "South", ["S2", "S3"]),
        ("RamCar", (500, -1000, 80), (300, 150, 160), "South", ["S2", "S3"]),
        ("GirderWalk", (1250, -2000, 300), (800, 100, 60), "South", None),
        ("StationPlatform", (2000, -2000, 60), (400, 300, 120), "South", None),
        ("FireEscape", (-1000, 1500, 200), (200, 60, 400), "Riverside", None),
    ],
    JB.MAP_SEWERS: [
        ("PlanningTable", (-1500, 0, 90), (300, 150, 180), "PlanningRoom", None),
        ("SewerPipe", (0, 0, 100), (2000, 200, 200), "SewerTunnel", None),
        ("SewerPipeClimb", (1000, 0, 150), (200, 200, 300), "SewerTunnel", None),
        ("ManholeLadder", (1500, 0, 150), (100, 100, 300), "ManholeShaft", None),
        ("FloodWater", (750, 0, 20), (1500, 400, 40), "SewerTunnel", None),
    ],
    JB.MAP_FAR: [
        ("BridgeRail", (-1500, -1000, 100), (400, 20, 100), "Bridge", None),
        ("WarehouseShelves", (0, 0, 150), (600, 100, 300), "Warehouse", None),
        ("Hatch", (500, 500, 10), (150, 150, 20), "Warehouse", None),
        ("ScavengerCar", (1500, -1000, 80), (300, 150, 160), "Yard", None),
        ("SnowDrift", (-1500, -1000, 30), (500, 300, 60), "Bridge", ["S3", "S3a"]),
    ],
    JB.MAP_CAMPUS: [
        ("GuardDesk", (-1000, 500, 90), (300, 150, 180), "GuardRoom", None),
        ("CameraWall", (-1000, -1000, 150), (400, 20, 300), "CameraRoom", None),
        ("SpiderNest", (0, 0, 150), (200, 200, 300), "SpiderHall", ["S4"]),
        ("ElevatorCar", (1000, 0, 150), (200, 200, 300), "ElevatorShaft", None),
        ("Scaffold", (750, 0, 200), (600, 100, 400), "SpiderHall", None),
        ("LabBench", (2500, 0, 90), (400, 150, 180), "Lab", None),
        ("PortalRing", (2500, 0, 200), (100, 100, 400), "Lab", None),
        ("Wall", (-2500, 0, 210), (60, 800, 420), "GuardRoom", ["S3", "S3a", "S4"]),
    ],
    JB.MAP_MIAMI: [
        ("StoreCounter", (-500, 500, 90), (300, 100, 180), "ClothingStore", None),
        ("ClothesRack", (-500, 700, 100), (200, 60, 200), "ClothingStore", None),
        ("SchoolLockers", (2000, 0, 100), (400, 60, 200), "MiamiHigh", None),
        ("LibraryShelves", (2500, -500, 120), (300, 100, 240), "Library", None),
        ("PalmTree", (-2000, 0, 200), (60, 60, 400), "Street", None),
        ("PeriodCar", (-1000, -1000, 80), (300, 150, 160), "Street", None),
    ],
}

# map -> [(label, location, yaw)] — mannequin placeholders.
NPCS = {
    JB.MAP_RIVERSIDE: [
        ("Dylan", (1400, 1400, GROUND), 180),
        ("Charlie", (1600, 1400, GROUND), 180),
        ("Ava", (1500, 1600, GROUND), 180),
        ("SquadGuard1", (0, -2000, GROUND), 0),
        ("SquadGuard2", (500, -2000, GROUND), 0),
        ("YoungCapone", (2500, -2500, GROUND), 0),
        ("SquadMedic", (500, -1000, GROUND), 0),
        ("ConvoyDriver", (0, -1000, GROUND), 0),
    ],
    JB.MAP_SEWERS: [
        ("SewerGuide", (0, 0, GROUND), 0),
        ("Dylan", (-1400, 100, GROUND), 0),
        ("Charlie", (-1400, -100, GROUND), 0),
    ],
    JB.MAP_FAR: [
        ("FARLeader", (0, 0, GROUND), 90),
        ("Dylan", (-200, 0, GROUND), 90),
        ("SquadRaider", (800, 800, GROUND), 180),
    ],
    JB.MAP_CAMPUS: [
        ("Guard1", (-1000, 500, GROUND), 0),
        ("Guard2", (0, 0, GROUND), 90),
        ("Rivers", (2500, 0, GROUND), 180),
        ("AvaVoice", (-1000, -1000, GROUND), 0),
    ],
    JB.MAP_MIAMI: [
        ("YoungRivers", (2500, -500, GROUND), 180),
        ("Cashier", (-500, 500, GROUND), 180),
        ("Commander", (-1000, 500, GROUND), 0),
        ("Dylan", (-1800, 100, GROUND), 0),
        ("Charlie", (-1800, -100, GROUND), 0),
    ],
}

# map -> [(label, location, kelvin, intensity cd, radius)]
LIGHTS = {
    JB.MAP_RIVERSIDE: [
        ("StreetMoon", (0, 0, 3000), 6500, 800, 6000),
        ("BodegaNeon", (-1500, 1000, 300), 4500, 600, 1500),
        ("SchoolFlicker", (1500, 1500, 300), 4000, 300, 1200),
        ("BillboardGlow", (-500, 2000, 400), 5000, 700, 2000),
        ("ChicagoFlatLamp", (2500, -2500, 300), 2700, 400, 1200),
        ("HousePorchLamp", (-2500, -1500, 300), 2700, 400, 1200),
        ("ConvoyHeadlights", (0, -1000, 200), 5000, 800, 2000),
        ("HelicopterSpot", (1500, -1000, 3000), 6500, 900, 4000),
        ("TrainSparks", (0, -2000, 300), 4500, 500, 1500),
        ("GirderWorkLamp", (1250, -2000, 300), 4000, 400, 1200),
    ],
    JB.MAP_SEWERS: [
        ("SewerLamp", (0, 0, 300), 2700, 400, 1200),
        ("PlanningLamp", (-1500, 0, 300), 2700, 500, 1200),
        ("ManholeLight", (1500, 0, 300), 6500, 600, 1500),
    ],
    JB.MAP_FAR: [
        ("WarehouseLamp", (0, 0, 300), 2700, 500, 1500),
        ("BridgeMoon", (-1500, -1000, 3000), 6500, 700, 4000),
        ("YardFlood", (1500, -1000, 400), 5000, 600, 2000),
    ],
    JB.MAP_CAMPUS: [
        ("LabGlow", (2500, 0, 300), 9000, 700, 2000),
        ("PortalCore", (2500, 0, 400), 9000, 900, 2000),
        ("SpiderLaser", (0, 0, 300), 6500, 500, 1500),
        ("ElevatorGlow", (1000, 0, 300), 4000, 400, 1200),
        ("GuardRoomLamp", (-1000, 500, 300), 2700, 400, 1200),
    ],
    JB.MAP_MIAMI: [
        ("MiamiSun", (0, 0, 3000), 4500, 900, 6000),
        ("StoreNeon", (-500, 500, 300), 5000, 500, 1500),
        ("LibraryLamp", (2500, -500, 300), 2700, 400, 1200),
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
        warn("josh tagging: %s" % exc)


def _state_tags(states):
    if states is None:
        return ["ECHO.StateActor", "ECHO.State.Base"]
    return ["ECHO.StateActor"] + ["ECHO.State." + s for s in states]


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Josh/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["J", "J.Trigger", "J.Id.%s" % tid, "J.Kind.%s" % kind]
    if beat:
        tags.append("J.Beat.%s" % beat)
    _add_tags(a, tags)
    return a


def _shell(map_name):
    for label, mn, mx in DISTRICTS[map_name]:
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Josh_%s_Floor" % label, folder="Josh/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Josh_%s_Ceiling" % label, folder="Josh/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Josh_%s_Wall" % label, folder="Josh/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Josh_%s_Wall" % label, folder="Josh/Environment")


def _props(map_name):
    for label, centre, size, _district, states in PROPS[map_name]:
        a = box(centre, size, None, label="Josh_%s" % label, folder="Josh/Props")
        _add_tags(a, _state_tags(states))


def _gameplay(map_name):
    marks = JB.MARKS[map_name]
    ps = marks["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + 90.0), (0, ps[3], 0),
          "PlayerStart_Josh_%s" % map_name, "Josh/Gameplay")
    beats = [b for b in JB.BEATS if b["map"] == map_name]
    for tid, (kind, c, size, beat, text, extra) in JB.TRIGGERS.items():
        b = JB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for tid, (kind, c, size, beat, text, extra) in JB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        b = JB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Josh_%s" % extra["mesh"], folder="Josh/Collectibles", movable=True)
        _add_tags(a, ["J", "J.Collectible", "J.Id.%s" % tid])
    for name, (x, y, z, yaw) in marks.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "MARK_%s" % name, "Josh/Gameplay/Marks")
        _add_tags(tp, ["J", "J.Mark", "J.Mark.%s" % name])
    for b in beats:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Josh/Gameplay/Checkpoints")
        _add_tags(tp, ["J", "J.Checkpoint", "J.Checkpoint.%s" % b["id"]])
    for name, loc, yaw in NPCS.get(map_name, []):
        a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), "J_NPC_%s" % name, "Josh/Cast")
        _add_tags(a, ["J", "J.NPC", "J.NPC.%s" % name])
    for b in beats:
        k = JB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Josh/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"]), quiet=True)
        except Exception:
            pass
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - josh maps use the default GameMode")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("josh GameMode override: " + gm_path)
    except Exception as exc:
        warn("josh game mode override: %s" % exc)


def build_map(map_name):
    with U.step("josh level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("josh shell %s" % map_name):
        _shell(map_name)
    with U.step("josh props %s" % map_name):
        _props(map_name)
    with U.step("josh gameplay %s" % map_name):
        _gameplay(map_name)
    with U.step("josh lights %s" % map_name):
        LT.apply_lights(U.editor_world(), map_name, LIGHTS[map_name])
    with U.step("save josh level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("josh level built: %s (lights applied — see LIGHTS in josh_levels.py)" % map_name)
    return map_name


def build_all():
    for map_name in (JB.MAP_RIVERSIDE, JB.MAP_SEWERS, JB.MAP_FAR, JB.MAP_CAMPUS, JB.MAP_MIAMI):
        build_map(map_name)
    log("josh levels done: %s" % ", ".join(
        (JB.MAP_RIVERSIDE, JB.MAP_SEWERS, JB.MAP_FAR, JB.MAP_CAMPUS, JB.MAP_MIAMI)))


def export_layout():
    data = {"districts": DISTRICTS, "props": PROPS, "lights": LIGHTS,
            "marks": JB.MARKS, "bounds": JB.MAP_BOUNDS, "npcs": NPCS,
            "triggers": {k: [v[0], list(v[1]), list(v[2]), v[3], v[4]] for k, v in JB.TRIGGERS.items()}}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_josh_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("josh layout -> %s" % p)
    except Exception as exc:
        warn("josh layout export: %s" % exc)
