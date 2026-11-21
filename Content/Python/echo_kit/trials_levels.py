"""Trials 2-7 level builders — greybox v0.1 for the six new maps.

Same pattern as josh_levels.py: generated geometry + TriggerBoxes +
PlayerStarts + Notes, all tagged ECHO_GEN so a re-run deletes them
first. No binary .uasset is edited. Triggers, marks and checkpoints
come from trials_beats.py (one source of truth — the validator fails
the build if a trigger leaves its map's bounds).

Maps:
    L_Trial2_Riverside1978  ch. 6b — 1978 Riverside, the tenement
    L_Trial3_Midtown1990s   ch. 6c — 1990s Midtown, fundraiser hall
    L_Trial4_Elevated1960s  ch. T4 — 1960s construction site + track
    L_Trial5_Courthouse1980s ch. T5 — courthouse, archive, chambers
    L_Trial6_Family1990s    ch. T6 — post office, moving van, house
    L_Trial7_CityHall       ch. T7 — City Hall, plaza, garage

State tagging (timeline_runtime.py): props that only exist in some
states get ECHO.StateActor + ECHO.State.<sid> per state; everything
else is Base. The S1a saved block and the S1b Rivers Plaza are the
state-tagged props here — the hub's wall is already tagged in
hub_levels.py, this is the Trials-map half of it.

LIGHTS are applied by lighting.py at the end of build_map(), tagged
ECHO.Light.<map>.<label>, retuned per beat by trials_runtime.py.

Run from the editor (Hunter's laptop):  ECHO_STAGES=trials python echo_build_all.py
or in the Output Log Python console:  from echo_kit import trials_levels; trials_levels.build_all()
Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import trials_beats as TB
from . import lighting as LT

GROUND = TB.GROUND
CEIL = 340.0
WALL = 20.0

DISTRICTS = {
    TB.MAP_T2: [
        ("Tenement", (-2500, -2000, 0), (-1000, 2000, CEIL)),
        ("Rooftops", (-1000, -2000, 0), (1000, 2000, CEIL)),
        ("SavedBlock", (1000, -2000, 0), (2500, 2000, CEIL)),
    ],
    TB.MAP_T3: [
        ("Street", (-2500, -2000, 0), (0, 2000, CEIL)),
        ("FundraiserHall", (0, -2000, 0), (2500, 2000, CEIL)),
        ("Garage", (-2500, -2000, 0), (0, -1000, CEIL)),
    ],
    TB.MAP_T4: [
        ("Site", (-2000, -1500, 0), (1000, 1500, CEIL)),
        ("Office", (1000, -1500, 0), (2000, 1500, CEIL)),
        ("Track", (-2000, -1500, 0), (2000, -500, CEIL)),
    ],
    TB.MAP_T5: [
        ("Courthouse", (-2000, -1500, 0), (0, 1500, CEIL)),
        ("Archive", (0, -1500, 0), (2000, 1500, CEIL)),
        ("Chambers", (0, -1500, 0), (2000, -500, CEIL)),
    ],
    TB.MAP_T6: [
        ("PostOffice", (-2000, -1500, 0), (0, 1500, CEIL)),
        ("Street", (0, -1500, 0), (2000, 1500, CEIL)),
        ("FamilyHouse", (0, -1500, 0), (2000, 1500, CEIL)),
    ],
    TB.MAP_T7: [
        ("Plaza", (-2500, -2000, 0), (0, 2000, CEIL)),
        ("CityHall", (0, -2000, 0), (2500, 2000, CEIL)),
        ("Garage", (0, -2000, 0), (2500, -1000, CEIL)),
    ],
}

PROPS = {
    TB.MAP_T2: [
        ("TenementWall", (-1500, 0, 160), (400, 20, 320), "Tenement", None),
        ("RooftopRail", (-500, 0, 100), (400, 20, 100), "Rooftops", None),
        ("SavedBlockHouses", (1500, 0, 150), (600, 400, 300), "SavedBlock", ["S1a", "S1b", "S2", "S5"]),
        ("BurnedLot", (1500, 0, 20), (600, 400, 40), "SavedBlock", ["S0", "S1"]),
        ("ParkBench", (1800, 500, 50), (150, 60, 100), "SavedBlock", ["S1a", "S1b"]),
        ("ChildBed", (-1500, 500, 60), (200, 100, 120), "Tenement", None),
    ],
    TB.MAP_T3: [
        ("FundraiserTable", (1500, 0, 90), (400, 150, 180), "FundraiserHall", None),
        ("GetawayCar", (-2000, -1000, 80), (300, 150, 160), "Street", None),
        ("RiversPlaza", (1500, 1000, 50), (600, 400, 100), "FundraiserHall", ["S1b", "S2", "S3", "S4", "S5"]),
        ("SurveillanceCamera", (1500, 500, 300), (40, 40, 40), "FundraiserHall", ["S1b"]),
        ("LocalAds", (1500, -500, 200), (300, 20, 200), "FundraiserHall", ["S0", "S1", "S1a"]),
    ],
    TB.MAP_T4: [
        ("Scaffold", (0, 0, 150), (400, 200, 300), "Site", None),
        ("PlanTable", (1500, 0, 90), (300, 150, 180), "Office", None),
        ("ElevatedTrack", (0, -1000, 300), (2000, 100, 60), "Track", ["S0", "S1", "S1a", "S1b", "S2"]),
        ("Crane", (-1000, 500, 200), (100, 100, 400), "Site", None),
    ],
    TB.MAP_T5: [
        ("ArchiveShelves", (1000, 0, 150), (600, 100, 300), "Archive", None),
        ("RedBox", (1000, -500, 60), (100, 60, 120), "Archive", None),
        ("JudgeBench", (1000, -1000, 100), (400, 150, 200), "Chambers", None),
        ("CourthouseSteps", (-1000, 0, 50), (400, 200, 100), "Courthouse", None),
    ],
    TB.MAP_T6: [
        ("PostOfficeCounter", (0, -1000, 90), (300, 100, 180), "PostOffice", None),
        ("MovingVan", (500, 0, 80), (300, 150, 160), "Street", None),
        ("FamilyHousePorch", (1000, 0, 50), (400, 200, 100), "FamilyHouse", None),
        ("LetterBox", (0, -1000, 100), (60, 60, 200), "PostOffice", None),
    ],
    TB.MAP_T7: [
        ("MayorDesk", (0, 0, 90), (300, 150, 180), "CityHall", None),
        ("PlazaFountain", (-1500, 0, 50), (300, 300, 100), "Plaza", None),
        ("GarageDoor", (1500, -1000, 150), (400, 20, 300), "Garage", None),
        ("ProtestBarrier", (-1500, 500, 50), (300, 40, 100), "Plaza", ["S3", "S3a", "S4"]),
    ],
}

NPCS = {
    TB.MAP_T2: [
        ("Tyler", (-1900, 100, GROUND), 0),
        ("John", (-1900, -100, GROUND), 0),
        ("Arsonist", (-1000, 0, GROUND), 180),
        ("Child", (-1500, 500, GROUND), 0),
    ],
    TB.MAP_T3: [
        ("Assistant", (-1500, -1000, GROUND), 0),
        ("Donor", (1500, 500, GROUND), 180),
        ("Councilman", (1000, 0, GROUND), 180),
    ],
    TB.MAP_T4: [
        ("Foreman", (500, 0, GROUND), 180),
        ("Surveyor", (1500, 0, GROUND), 180),
    ],
    TB.MAP_T5: [
        ("Clerk", (500, 0, GROUND), 180),
        ("Judge", (1000, -1000, GROUND), 0),
    ],
    TB.MAP_T6: [
        ("Driver", (-1000, 0, GROUND), 180),
        ("Postmaster", (0, -1000, GROUND), 0),
    ],
    TB.MAP_T7: [
        ("Aide", (0, 500, GROUND), 180),
        ("Mayor", (0, 0, GROUND), 180),
        ("Guard1", (1500, -1000, GROUND), 0),
    ],
}

LIGHTS = {
    TB.MAP_T2: [
        ("TenementLamp", (-1500, 0, 300), 2700, 500, 1500),
        ("RooftopMoon", (0, 0, 3000), 6500, 700, 4000),
        ("FireGlow", (-1500, 0, 200), 1800, 800, 2000),
        ("SavedBlockLamp", (1500, 0, 300), 2700, 500, 1500),
    ],
    TB.MAP_T3: [
        ("HallChandelier", (1500, 0, 300), 2700, 700, 2000),
        ("StreetLamp1990s", (-2000, 0, 300), 4500, 500, 1500),
        ("PlazaGlow", (1500, 1000, 300), 5000, 600, 2000),
        ("GarageLamp", (-500, -1000, 300), 2700, 400, 1200),
    ],
    TB.MAP_T4: [
        ("SiteFlood", (0, 0, 400), 5000, 700, 2000),
        ("OfficeLamp", (1500, 0, 300), 2700, 400, 1200),
        ("TrackMoon", (0, -1000, 3000), 6500, 700, 4000),
    ],
    TB.MAP_T5: [
        ("ArchiveLamp", (1000, 0, 300), 2700, 400, 1200),
        ("CourthouseLamp", (-1000, 0, 300), 2700, 500, 1500),
        ("ChambersLamp", (1000, -1000, 300), 2700, 400, 1200),
    ],
    TB.MAP_T6: [
        ("PostOfficeLamp", (0, -1000, 300), 2700, 400, 1200),
        ("StreetLamp", (0, 0, 300), 4500, 500, 1500),
        ("HouseLamp", (1000, 0, 300), 2700, 400, 1200),
    ],
    TB.MAP_T7: [
        ("CityHallLamp", (0, 0, 300), 2700, 600, 2000),
        ("PlazaLamp", (-1500, 0, 300), 4500, 500, 1500),
        ("GarageLamp", (1500, -1000, 300), 2700, 400, 1200),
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
        warn("trials tagging: %s" % exc)


def _state_tags(states):
    if states is None:
        return ["ECHO.StateActor", "ECHO.State.Base"]
    return ["ECHO.StateActor"] + ["ECHO.State." + s for s in states]


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Trials/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["T", "T.Trigger", "T.Id.%s" % tid, "T.Kind.%s" % kind]
    if beat:
        tags.append("T.Beat.%s" % beat)
    _add_tags(a, tags)
    return a


def _shell(map_name):
    for label, mn, mx in DISTRICTS[map_name]:
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Trials_%s_Floor" % label, folder="Trials/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Trials_%s_Ceiling" % label, folder="Trials/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Trials_%s_Wall" % label, folder="Trials/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Trials_%s_Wall" % label, folder="Trials/Environment")


def _props(map_name):
    for label, centre, size, _district, states in PROPS[map_name]:
        a = box(centre, size, None, label="Trials_%s" % label, folder="Trials/Props")
        _add_tags(a, _state_tags(states))


def _gameplay(map_name):
    marks = TB.MARKS[map_name]
    ps = marks["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + 90.0), (0, ps[3], 0),
          "PlayerStart_Trials_%s" % map_name, "Trials/Gameplay")
    beats = [b for b in TB.BEATS if b["map"] == map_name]
    for tid, (kind, c, size, beat, text, extra) in TB.TRIGGERS.items():
        b = TB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for tid, (kind, c, size, beat, text, extra) in TB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        b = TB.beat(beat)
        if b is None or b["map"] != map_name:
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Trials_%s" % extra["mesh"], folder="Trials/Collectibles", movable=True)
        _add_tags(a, ["T", "T.Collectible", "T.Id.%s" % tid])
    for name, (x, y, z, yaw) in marks.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "MARK_%s" % name, "Trials/Gameplay/Marks")
        _add_tags(tp, ["T", "T.Mark", "T.Mark.%s" % name])
    for b in beats:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Trials/Gameplay/Checkpoints")
        _add_tags(tp, ["T", "T.Checkpoint", "T.Checkpoint.%s" % b["id"]])
    for name, loc, yaw in NPCS.get(map_name, []):
        a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), "T_NPC_%s" % name, "Trials/Cast")
        _add_tags(a, ["T", "T.NPC", "T.NPC.%s" % name])
    for b in beats:
        k = TB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Trials/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"]), quiet=True)
        except Exception:
            pass
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - trials maps use the default GameMode")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("trials GameMode override: " + gm_path)
    except Exception as exc:
        warn("trials game mode override: %s" % exc)


def build_map(map_name):
    with U.step("trials level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("trials shell %s" % map_name):
        _shell(map_name)
    with U.step("trials props %s" % map_name):
        _props(map_name)
    with U.step("trials gameplay %s" % map_name):
        _gameplay(map_name)
    with U.step("trials lights %s" % map_name):
        LT.apply_lights(U.editor_world(), map_name, LIGHTS[map_name])
    with U.step("save trials level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("trials level built: %s (lights applied — see LIGHTS in trials_levels.py)" % map_name)
    return map_name


def build_all():
    for map_name in (TB.MAP_T2, TB.MAP_T3, TB.MAP_T4, TB.MAP_T5, TB.MAP_T6, TB.MAP_T7):
        build_map(map_name)
    log("trials levels done: %s" % ", ".join(
        (TB.MAP_T2, TB.MAP_T3, TB.MAP_T4, TB.MAP_T5, TB.MAP_T6, TB.MAP_T7)))


def export_layout():
    data = {"districts": DISTRICTS, "props": PROPS, "lights": LIGHTS,
            "marks": TB.MARKS, "bounds": TB.MAP_BOUNDS, "npcs": NPCS,
            "triggers": {k: [v[0], list(v[1]), list(v[2]), v[3], v[4]] for k, v in TB.TRIGGERS.items()}}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_trials_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("trials layout -> %s" % p)
    except Exception as exc:
        warn("trials layout export: %s" % exc)
