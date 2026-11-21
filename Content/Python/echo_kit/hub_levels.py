"""Hub level builder — L_Hub_Lakemont, greybox v0.1.

The wide-linear hub between chapters (design doc ch. 2): Lakemont's
Riverside / Downtown / Harbor districts as one open map, where the side
quests live (quest_beats.py). Same pattern as intro_levels.py: generated
geometry + TriggerBoxes + PlayerStarts + Notes, all tagged ECHO_GEN so a
re-run deletes them first. No binary .uasset is edited.

Districts (shells only — the streets between them are open, the hub is
wide-linear, not a corridor):
    Riverside   x -3000..0,   y 0..3000      bodega, lab door, seam alley
    Downtown    x 0..3000,    y 0..3000      the wall, protest, substation
    Harbor      x -3000..0,   y -3000..0     FAR basement, the pier
    South       x 0..3000,    y -3000..0     safe house, convoy road
    GhostLab    x -2950..-2650, y -2650..-2350  the lab that is not there
    WallRoof    a roof platform at z 420 over the wall, reached by a
                10-step stair (42 cm rise each — walkable, capsule step 45)

State tagging (timeline_runtime.py): the wall, the checkpoint and the
protest barriers exist only in S3/S3a (they go up when the wall goes up);
the bodega counter is alive in S1-S5; the ghost lab is tagged for no
state at all — it is outside the timeline, so the ripple never touches it.
Everything else is Base.

LIGHTS are applied by lighting.py (lighting.apply_lights) at the end of
build_map() — point/spot/directional actors, tagged ECHO.Light.<map>,
retuned per beat by the quest director (lighting.apply_beat).

Run from the editor (Hunter's laptop):  ECHO_STAGES=hub python echo_build_all.py
or in the Output Log Python console:  from echo_kit import hub_levels; hub_levels.build_all()
Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
"""
import unreal

from . import settings as S
from . import util as U
from .util import (box, box_from_min_max, clear_generated_actors, component, log, set_prop,
                   spawn, tag, warn)
from . import quest_beats as QB

MAP_HUB = QB.MAP_HUB
GROUND = QB.GROUND
ROOF = QB.ROOF

CEIL = 340.0
WALL = 20.0
ROOF_Z = 420.0

# districts: (label, min xyz, max xyz) — floor + ceiling + outer walls.
DISTRICTS = [
    ("Riverside", (-3000, 0, 0), (0, 3000, CEIL)),
    ("Downtown", (0, 0, 0), (3000, 3000, CEIL)),
    ("Harbor", (-3000, -3000, 0), (0, 0, CEIL)),
    ("South", (0, -3000, 0), (3000, 0, CEIL)),
    ("GhostLab", (-2950, -2650, 0), (-2650, -2350, CEIL)),
]

# props: (label, centre, size, district, state tags or None for Base)
# state tags are timeline states the prop exists in; None = every state.
PROPS = [
    ("BodegaCounter", (-1500, 1000, 60), (300, 120, 120), "Riverside", ["S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5"]),
    ("BodegaShelves", (-1500, 1200, 90), (400, 60, 180), "Riverside", None),
    ("LabDoor", (-2200, 1500, 160), (20, 200, 320), "Riverside", None),
    ("LabWall", (-2200, 1700, 160), (400, 20, 320), "Riverside", None),
    ("SeamDoor", (-1500, 500, 160), (20, 160, 320), "Riverside", None),
    ("FARBasementStairs", (-2000, -500, 60), (200, 120, 120), "Harbor", None),
    ("PrinterTable", (-2100, -600, 90), (200, 100, 180), "Harbor", None),
    ("Substation", (2000, 2000, 110), (300, 300, 220), "Downtown", None),
    ("SubstationFence", (2000, 2200, 100), (400, 20, 200), "Downtown", None),
    ("Wall", (2500, 0, 210), (60, 800, 420), "Downtown", ["S3", "S3a"]),
    ("WallGate", (2500, 400, 200), (60, 200, 400), "Downtown", ["S3", "S3a"]),
    ("CheckpointBooth", (1500, 500, 110), (200, 200, 220), "Downtown", ["S3", "S3a"]),
    ("ProtestBarrier1", (2200, 300, 60), (200, 20, 120), "Downtown", ["S3", "S3a"]),
    ("ProtestBarrier2", (2200, 700, 60), (200, 20, 120), "Downtown", ["S3", "S3a"]),
    ("SafeHouseTable", (1500, -2000, 90), (240, 120, 180), "South", None),
    ("GhostLabTable", (-2800, -2500, 90), (200, 100, 180), "GhostLab", None),
    ("GhostLabRacks", (-2900, -2600, 150), (100, 400, 300), "GhostLab", None),
    ("Pier", (0, -2500, 40), (400, 120, 80), "Harbor", None),
    # Hub life (hub_life.py, merged Nov 21): 22 district-change props,
    # state-tagged with the states the change exists in.
    ("BodegaShutters", (-1500, 1000, 60), (300, 120, 120), "Riverside", ['S0']),
    ("BodegaOpenSign", (-1500, 900, 180), (120, 20, 60), "Riverside", ['S1', 'S1a', 'S1b']),
    ("ChalkDrawings", (-1200, 2200, 10), (200, 200, 10), "Riverside", ['S1a']),
    ("RiversBillboard", (-800, 2500, 200), (400, 20, 200), "Riverside", ['S1b']),
    ("SchoolSandbags", (-2500, 2500, 50), (300, 100, 100), "Riverside", ['S2']),
    ("VacantLotFence", (-1800, 1800, 60), (400, 20, 120), "Riverside", ['S2a']),
    ("CurfewPosters", (-1000, 1500, 200), (200, 20, 150), "Riverside", ['S3']),
    ("FARChalkMark", (-1500, 500, 10), (60, 60, 10), "Riverside", ['S3a']),
    ("BurnedLotScorch", (-2000, 1000, 10), (400, 300, 10), "Riverside", ['S4']),
    ("StreetBunting", (-1500, 1500, 300), (600, 20, 80), "Riverside", ['S5']),
    ("GalaPosters", (500, 1000, 200), (200, 20, 150), "Downtown", ['S0']),
    ("RiversPlazaBanner", (1500, 1500, 300), (300, 20, 120), "Downtown", ['S1b']),
    ("PropagandaScreenFlicker", (2500, 2000, 200), (300, 20, 200), "Downtown", ['S2']),
    ("WallGraffiti", (2500, 200, 200), (20, 300, 150), "Downtown", ['S3']),
    ("ProtestFlyers", (2400, 400, 200), (20, 200, 120), "Downtown", ['S3a']),
    ("CampusSealTape", (2800, 2500, 150), (300, 20, 100), "Downtown", ['S4']),
    ("JoshuaGalaBanner", (1500, 1500, 300), (300, 20, 120), "Downtown", ['S5']),
    ("ShelterCots", (-1000, -2000, 30), (400, 300, 60), "Harbor", ['S2']),
    ("HarborClosedSign", (-200, -2500, 150), (200, 20, 120), "Harbor", ['S3', 'S3a']),
    ("PierBoats", (-500, -2500, 40), (300, 200, 80), "Harbor", ['S5']),
    ("SafeHouseCandle", (1500, -2000, 100), (40, 40, 60), "South", ['S3a']),
    ("ConvoyTracks", (1500, -1500, 10), (600, 300, 10), "South", ['S4']),
]

# Wall roof platform + its stair (10 steps, 42 cm rise, 30 cm run).
ROOF_PLATFORM = ((2400, -400), (2600, 100), ROOF_Z)
ROOF_STAIRS = [(2200 + i * 30, -200, 42 * (i + 1)) for i in range(10)]

# NPC spawn points: (label, location, yaw) — mannequin placeholders.
NPCS = [
    ("FARContact", (-2000, -500, GROUND), 90),
    ("Printer", (-2100, -600, GROUND), 90),
    ("Courier", (-1800, 1200, GROUND), 180),
    ("Medic", (-2200, 1500, GROUND), 180),
    ("Commander", (1500, -2000, GROUND), 180),
    ("Protester1", (2150, 450, GROUND), -90),
    ("Protester2", (2250, 550, GROUND), -90),
    ("Protester3", (2200, 650, GROUND), -90),
    # Hub life (hub_life.py, merged Nov 21): 26 ambient-NPC mannequins.
    ("HL_CornerVendor", (-1500, 1300, 120.0), 0),
    ("HL_PaperBoy", (-1000, 2500, 120.0), 0),
    ("HL_BodegaOwner", (-1500, 1000, 120.0), 0),
    ("HL_BodegaSon", (-1450, 1100, 120.0), 0),
    ("HL_WomanattheWindow", (-2000, 2000, 120.0), 0),
    ("HL_MotherattheDoor", (-1200, 800, 120.0), 0),
    ("HL_StrayDog", (500, 1000, 120.0), 0),
    ("HL_LabTruckDriver", (-2200, 1500, 120.0), 0),
    ("HL_SeamWatcher", (-1500, 500, 120.0), 0),
    ("HL_Busker", (1000, 2500, 120.0), 0),
    ("HL_OldProtester", (2150, 450, 120.0), 0),
    ("HL_YoungProtester", (2250, 550, 120.0), 0),
    ("HL_ProtesterMother", (2200, 650, 120.0), 0),
    ("HL_RationClerk", (1500, 500, 120.0), 0),
    ("HL_CheckpointGuard", (1600, 600, 120.0), 0),
    ("HL_DeathSquadPatrol", (2000, 2000, 120.0), 0),
    ("HL_TiredGuard", (2000, 2500, 120.0), 0),
    ("HL_FARContact", (-2000, -500, 120.0), 0),
    ("HL_Printer", (-2100, -600, 120.0), 0),
    ("HL_Chaplain", (-1000, -2000, 120.0), 0),
    ("HL_Fisherman", (-500, -2500, 120.0), 0),
    ("HL_HarborGuard", (-200, -2500, 120.0), 0),
    ("HL_Safe-HouseKeeper", (1500, -2000, 120.0), 0),
    ("HL_ConvoyDriver", (1500, -1500, 120.0), 0),
    ("HL_TriageMedic", (1800, -1000, 120.0), 0),
    ("HL_KidonaBike", (1000, -1500, 120.0), 0),
]

# lights: (label, location, kelvin, intensity cd, radius) — DATA ONLY in v0.1.
LIGHTS = [
    ("BodegaNeon", (-1500, 1000, 300), 4500, 600, 1500),
    ("LabDoorBulb", (-2200, 1500, 300), 2700, 400, 1200),
    ("WallFlood", (2500, 0, 600), 5000, 900, 2500),
    ("SafeHouseLamp", (1500, -2000, 300), 2700, 400, 1200),
    ("GhostLabGlow", (-2800, -2500, 300), 9000, 500, 1500),
    ("StreetMoon", (0, 0, 3000), 6500, 800, 6000),
]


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
        warn("hub tagging: %s" % exc)


def _state_tags(states):
    """ECHO.StateActor + one ECHO.State.<sid> per state; None -> Base."""
    if states is None:
        return ["ECHO.StateActor", "ECHO.State.Base"]
    return ["ECHO.StateActor"] + ["ECHO.State." + s for s in states]


def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, "Hub/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", U.V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["Q", "Q.Trigger", "Q.Id.%s" % tid, "Q.Kind.%s" % kind]
    if beat:
        tags.append("Q.Beat.%s" % beat)
    _add_tags(a, tags)
    return a


def _shell():
    for label, mn, mx in DISTRICTS:
        box_from_min_max((mn[0], mn[1], -20), (mx[0], mx[1], 0), None,
                         label="Hub_%s_Floor" % label, folder="Hub/Environment")
        box_from_min_max((mn[0], mn[1], mx[2]), (mx[0], mx[1], mx[2] + WALL), None,
                         label="Hub_%s_Ceiling" % label, folder="Hub/Environment")
        for (a0, a1, b0, b1, axis) in ((mn[0], mn[0] + WALL, mn[1], mx[1], "x"),
                                       (mx[0] - WALL, mx[0], mn[1], mx[1], "x"),
                                       (mn[1], mn[1] + WALL, mn[0], mx[0], "y"),
                                       (mx[1] - WALL, mx[1], mn[0], mx[0], "y")):
            if axis == "x":
                box_from_min_max((a0, b0, 0), (a1, b1, mx[2]), None,
                                 label="Hub_%s_Wall" % label, folder="Hub/Environment")
            else:
                box_from_min_max((b0, a0, 0), (b1, a1, mx[2]), None,
                                 label="Hub_%s_Wall" % label, folder="Hub/Environment")
    # wall roof platform + stair (the radio climb). The wall tops out at
    # z 420, so the platform sits on it at 420-440; the stair's last step
    # tops out at 420 too.
    (x0, y0), (x1, y1), z = ROOF_PLATFORM
    box_from_min_max((x0, y0, z), (x1, y1, z + 20), None,
                     label="Hub_WallRoof", folder="Hub/Environment")
    for i, (x, y, top) in enumerate(ROOF_STAIRS):
        box((x, y, top - 21), (30, 120, 42), None,
            label="Hub_WallStair_%02d" % i, folder="Hub/Environment")


def _props():
    for label, centre, size, _district, states in PROPS:
        a = box(centre, size, None, label="Hub_%s" % label, folder="Hub/Props")
        _add_tags(a, _state_tags(states))


def _gameplay():
    ps = QB.MARKS["PlayerStart"]
    spawn(unreal.PlayerStart, (ps[0], ps[1], ps[2] + 90.0), (0, ps[3], 0),
          "PlayerStart_Hub", "Hub/Gameplay")
    for tid, (kind, c, size, beat, text, extra) in QB.TRIGGERS.items():
        _trigger(tid, kind, c, size, beat, text, extra)
    # collectible meshes (small boxes until the real props exist)
    for tid, (kind, c, size, beat, text, extra) in QB.TRIGGERS.items():
        if kind != "collectible" or not (extra or {}).get("mesh"):
            continue
        a = box((c[0], c[1], c[2]), (30, 30, 10), None,
                label="Hub_%s" % extra["mesh"], folder="Hub/Collectibles", movable=True)
        _add_tags(a, ["Q", "Q.Collectible", "Q.Id.%s" % tid])
    for name, (x, y, z, yaw) in QB.MARKS.items():
        if name == "PlayerStart":
            continue
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "MARK_%s" % name, "Hub/Gameplay/Marks")
        _add_tags(tp, ["Q", "Q.Mark", "Q.Mark.%s" % name])
    for b in QB.BEATS:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + 90.0), (0, yaw, 0),
                   "CHECKPOINT_%s" % b["id"], "Hub/Gameplay/Checkpoints")
        _add_tags(tp, ["Q", "Q.Checkpoint", "Q.Checkpoint.%s" % b["id"]])
    for name, loc, yaw in NPCS:
        a = spawn(unreal.StaticMeshActor, loc, (0, yaw, 0), "Q_NPC_%s" % name, "Hub/Cast")
        _add_tags(a, ["Q", "Q.NPC", "Q.NPC.%s" % name])
    for b in QB.BEATS:
        k = QB.TRIGGERS.get(b["trigger"])
        if not k:
            continue
        try:
            n = spawn(unreal.Note, (k[1][0], k[1][1], k[1][2] + 160), (0, 0, 0),
                      "NOTE_%s" % b["id"], "Hub/Gameplay/Notes")
            set_prop(n, "text", "%s %s\nObjective: %s\nMechanic: %s" % (
                b["id"], b["name"], b["objective"], b["mechanic"]), quiet=True)
        except Exception:
            pass
    gm_path = U.find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - hub uses the default GameMode (fly-cam pawn)")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = U.editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("hub GameMode override: " + gm_path)
    except Exception as exc:
        warn("hub game mode override: %s" % exc)


def build_map(map_name=MAP_HUB):
    with U.step("hub level %s" % map_name, critical=True):
        _open_or_create(map_name)
    with U.step("hub shell %s" % map_name):
        _shell()
    with U.step("hub props %s" % map_name):
        _props()
    with U.step("hub gameplay %s" % map_name):
        _gameplay()
    with U.step("hub lights %s" % map_name):
        from . import lighting as LT
        LT.apply_lights(U.editor_world(), map_name, LIGHTS)
    with U.step("save hub level %s" % map_name):
        unreal.EditorAssetLibrary.save_asset(S.MAP_DIR + "/" + map_name)
    log("hub level built: %s (lights applied — see LIGHTS in hub_levels.py)" % map_name)
    return map_name


def build_all():
    build_map()
    log("hub levels done: %s" % MAP_HUB)


def export_layout():
    data = {"districts": DISTRICTS, "props": PROPS, "lights": LIGHTS,
            "marks": QB.MARKS, "bounds": QB.MAP_BOUNDS, "npcs": NPCS,
            "roof_platform": ROOF_PLATFORM, "roof_stairs": ROOF_STAIRS,
            "triggers": {k: [v[0], list(v[1]), list(v[2]), v[3], v[4]] for k, v in QB.TRIGGERS.items()}}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_hub_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("hub layout -> %s" % p)
    except Exception as exc:
        warn("hub layout export: %s" % exc)
