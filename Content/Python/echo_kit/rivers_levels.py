"""Rivers' office — L_Rivers_Office, greybox (Nov 21, 2026).

Same pattern as historic_levels.py: generated geometry + TriggerBoxes +
PlayerStarts + Notes, all tagged ECHO_GEN so a re-run deletes them
first. No binary .uasset is edited. Triggers, marks and checkpoints
come from rivers_beats.py (one source of truth — the validator fails
the build if a trigger leaves its map's bounds).

Only the office is built here. RV3 reuses L_Anchor_RobberyNight
(built by anchors_levels.py) and RV4 reuses L_Intro_Lab (built by
intro_levels.py) — the Rivers director reads their trigger volumes
from rivers_beats.py, and their own stages own the geometry.

The office: Rivers Industries, the top floor, the room where the
Death Squad was founded and where the wall became law. The wall map
is the room's heart — every place the timeline tore, marked in red
(RV1B.2 / RV2B.5 are Timeline Sight beats on it).

LIGHTS are applied by lighting.py at the end of build_map(), tagged
ECHO.Light.<map>.<label>, retuned per beat by rivers_runtime.py.

Run from the editor (Hunter's laptop):  ECHO_STAGES=rivers python echo_build_all.py
or in the Output Log Python console:  from echo_kit import rivers_levels; rivers_levels.build_all()
Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import rivers_beats as RB
from . import lighting as LT

MAP_OFFICE = "L_Rivers_Office"
GROUND = RB.GROUND
CEIL = 340.0
WALL = 20.0

MAP_BOUNDS = {MAP_OFFICE: RB.MAP_BOUNDS[MAP_OFFICE]}

# District rectangles: (min_x, min_y, min_z, max_x, max_y, max_z).
DISTRICTS = {
    MAP_OFFICE: {
        "Office": (-1400, -700, 0, 1400, 700, CEIL),
        "Boardroom": (-2000, -1500, 0, -1400, 1500, CEIL),
        "Terrace": (1400, -700, 0, 2000, 700, CEIL),
        "Hallway": (-1400, 700, 0, 1400, 1500, CEIL),
    },
}

MARKS = {
    MAP_OFFICE: RB.MARKS[MAP_OFFICE],
}

# (label, centre, full size in cm) — box() takes full sizes.
PROPS = {
    MAP_OFFICE: {
        "OfficeFloor": ((0, 0, 0), (4000, 3000, 10)),
        "DeskBox": ((800, 0, 0), (200, 100, 80)),
        "WallMap": ((1200, 400, 0), (10, 300, 200)),
        "WindowFrame": ((-1000, 600, 0), (10, 400, 200)),
        "BoardTable": ((-1700, 0, 0), (150, 300, 80)),
        "BoardChairs": ((-1700, 400, 0), (100, 100, 60)),
        "TerraceRail": ((1700, 0, 0), (20, 400, 120)),
        "Planters": ((1700, -400, 0), (80, 80, 60)),
        "HallDoor": ((0, 1000, 0), (120, 40, 200)),
        "Ceiling": ((0, 0, CEIL), (4000, 3000, 10)),
    },
}

# Mannequins only: the aide who takes the order, the guard on the
# boardroom door, the assistant who runs the broadcast.
NPCS = {
    MAP_OFFICE: {
        "Aide": (-600, 100, GROUND, 0),
        "Guard": (-1700, -400, GROUND, 0),
        "Assistant": (1700, 300, GROUND, 0),
    },
}

# (label, location, temp_k, intensity, distance)
LIGHTS = {
    MAP_OFFICE: [
        ("OfficeLamp", (800, 0, 300), 2700, 1200, 2200),
        ("BoardLamp", (-1700, 0, 300), 2700, 1200, 2200),
        ("TerraceMoon", (1700, 0, 3000), 6500, 800, 6000),
        ("HallLamp", (0, 1000, 300), 2700, 900, 1800),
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
        warn("rivers tagging: %s" % exc)


def _state_tags(states):
    if states is None:
        return ["ECHO.StateActor", "ECHO.State.Base"]
    return ["ECHO.StateActor"] + ["ECHO.State." + s for s in states]


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Rivers/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["RV", "RV.Trigger", "RV.Id.%s" % tid, "RV.Kind.%s" % kind]
    if beat:
        tags.append("RV.Beat.%s" % beat)
    _add_tags(a, tags)
    return a


def _shell(map_name):
    for label, d in DISTRICTS[map_name].items():
        mn = (d[0], d[1], d[2])
        mx = (d[3], d[4], d[5])
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Rivers_%s_Floor" % label, folder="Rivers/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Rivers_%s_Ceiling" % label, folder="Rivers/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Rivers_%s_Wall" % label, folder="Rivers/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Rivers_%s_Wall" % label, folder="Rivers/Environment")


def _props(map_name):
    for label, (centre, size) in PROPS[map_name].items():
        a = box(centre, size, None, label="Rivers_%s" % label, folder="Rivers/Props")
        _add_tags(a, _state_tags(None))


def _gameplay(map_name):
    marks = RB.MARKS[map_name]
    ps = marks["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + 90.0), (0, ps[3], 0),
          "PlayerStart_Rivers_%s" % map_name, "Rivers/Gameplay")
    beats = [b for b in RB.BEATS if b["map"] == map_name]
    for tid, (kind, c, size, beat, text, extra) in RB.TRIGGERS.items():
        b = RB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for tid, (kind, c, size, beat, text, extra) in RB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        b = RB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Rivers_%s" % extra["mesh"], folder="Rivers/Collectibles", movable=True)
        _add_tags(a, ["RV", "RV.Collectible", "RV.Id.%s" % tid])
    for name, (x, y, z, yaw) in marks.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "MARK_%s" % name, "Rivers/Gameplay/Marks")
        _add_tags(tp, ["RV", "RV.Mark", "RV.Mark.%s" % name])
    for b in beats:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Rivers/Gameplay/Checkpoints")
        _add_tags(tp, ["RV", "RV.Checkpoint", "RV.Checkpoint.%s" % b["id"]])
    for name, (x, y, z, yaw) in NPCS.get(map_name, {}).items():
        a = spawn(unreal.StaticMeshActor, (x, y, z), (0, yaw, 0), "RV_NPC_%s" % name, "Rivers/Cast")
        _add_tags(a, ["RV", "RV.NPC", "RV.NPC.%s" % name])
    for b in beats:
        k = RB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Rivers/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"]), quiet=True)
        except Exception:
            pass
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - rivers maps use the default GameMode")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("rivers GameMode override: " + gm_path)
    except Exception as exc:
        warn("rivers game mode override: %s" % exc)


def build_map(map_name):
    with U.step("rivers level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("rivers shell %s" % map_name):
        _shell(map_name)
    with U.step("rivers props %s" % map_name):
        _props(map_name)
    with U.step("rivers gameplay %s" % map_name):
        _gameplay(map_name)
    with U.step("rivers lights %s" % map_name):
        LT.apply_lights(U.editor_world(), map_name, LIGHTS[map_name])
    with U.step("save rivers level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("rivers level built: %s (lights applied — see LIGHTS in rivers_levels.py)" % map_name)
    return map_name


def build_all():
    for map_name in (MAP_OFFICE,):
        build_map(map_name)
    log("rivers levels done: %s" % MAP_OFFICE)
