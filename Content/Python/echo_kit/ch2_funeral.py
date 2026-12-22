"""Builds L_Ch2_Funeral: Lakeshore Cemetery in the rain (Chapter 2 'Rain', the funeral).

Overcast and wet: a gravel path from the gate between rows of old headstones, an oak by the path where the
friend waits, the grave under a black canopy at the end with chairs, the casket, white flowers, the lectern,
mourners under umbrellas, and the grey lake beyond. Layout and lines are data in ch2f_beats.py; the director
is ch2f_runtime.py. Materials reuse the chapter 1 instances (MIC1_*), so the scan pass upgrades it too.
"""
import math
import random

import unreal

from . import ch1_materials as CM
from . import ch2f_beats as FB
from . import gala as G
from . import settings as S
from .util import (LC, V4, box_from_min_max, clear_generated_actors, component, editor_world, enable_volumetric_fog,
                   find_asset_by_name, instanced, level_sub, log, set_prop, spawn, spawn_mesh, step, warn)

ACTORS = {}
SOLIDS = []
MOURNERS = []
F0 = "Ch2F"
_rng = random.Random(2042)


def mat(name):
    return CM.get(name)


def _tags(actor, extra):
    try:
        t = list(actor.get_editor_property("tags") or [])
        t += [unreal.Name(e) for e in extra]
        actor.set_editor_property("tags", t)
    except Exception as exc:
        warn("tags on %s: %s" % (actor, exc))
    return actor


def box(mn, mx, m, label=None, folder="Grounds", collision=True, shadows=True):
    a = box_from_min_max(mn, mx, mat(m), label=label, folder=F0 + "/" + folder, collision=collision,
                         shadows=shadows)
    if collision:
        SOLIDS.append((tuple(mn), tuple(mx), label or m))
    return a


def text(s, loc, size, color, label, yaw=180.0, folder="Grave"):
    a = spawn(unreal.TextRenderActor, loc, (0, yaw, 0), label, F0 + "/" + folder)
    c = component(a, unreal.TextRenderComponent)
    if c:
        try:
            c.set_text(s)
            c.set_world_size(float(size))
            c.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
            c.set_vertical_alignment(unreal.VerticalTextAligment.EVRTA_TEXT_CENTER)
            c.set_text_render_color(color)
        except Exception as exc:
            warn("ch2f text %s: %s" % (label, exc))
    return a


# =========================================================================== level
def open_or_create_level():
    path = S.CH2F_MAP_PATH
    ls = level_sub()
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


def build_environment():
    """Flat grey daylight under rain clouds: a dim, cool sun through overcast, a strong sky light, low fog."""
    F = F0 + "/Environment"
    lk = S.CH2F_LOOK
    d = spawn_mesh("sphere", (2500, 0, 0), (6000.0, 6000.0, 6000.0), mat("MIC1_SkyDome"), label="SkyDome_Overcast",
                   folder=F, shadows=False, collision=False)
    for prop in ("affect_distance_field_lighting", "affect_dynamic_indirect_lighting", "cast_shadow"):
        set_prop(d.static_mesh_component, prop, False, quiet=True)
    sun = spawn(unreal.DirectionalLight, (0, 0, 4000), (-55.0, 140.0, 0), "Sun_Overcast", F)
    sc = component(sun, unreal.DirectionalLightComponent)
    set_prop(sc, "intensity", float(lk["sun_lux"]))
    set_prop(sc, "use_temperature", True)
    set_prop(sc, "temperature", float(lk["sun_k"]))
    set_prop(sc, "light_source_angle", 12.0, quiet=True)        # overcast: very soft shadows
    sky = spawn(unreal.SkyLight, (2500, 0, 2500), (0, 0, 0), "SkyLight_Overcast", F)
    kc = component(sky, unreal.SkyLightComponent)
    set_prop(kc, "real_time_capture", True, quiet=True)
    set_prop(kc, "intensity", float(lk["skylight"]))
    set_prop(kc, "lower_hemisphere_is_black", False, quiet=True)
    fog = spawn(unreal.ExponentialHeightFog, (0, 0, -50), (0, 0, 0), "HeightFog_Rain", F)
    fc = component(fog, unreal.ExponentialHeightFogComponent)
    set_prop(fc, "fog_density", float(lk["fog_density"]))
    set_prop(fc, "fog_height_falloff", 0.2)
    set_prop(fc, ["fog_inscattering_luminance", "fog_inscattering_color"], LC(*lk["fog_color"]))
    set_prop(fc, "fog_max_opacity", 0.85)
    try:
        enable_volumetric_fog(fc, True)
    except Exception:
        pass
    ACTORS["fog"] = fog
    ppv = spawn(unreal.PostProcessVolume, (2500, 0, 300), (0, 0, 0), "PPV_Ch2F_Rain", F)
    set_prop(ppv, "unbound", True)
    s = ppv.get_editor_property("settings")
    grade = {"auto_exposure_method": unreal.AutoExposureMethod.AEM_HISTOGRAM,
             "auto_exposure_min_brightness": float(lk["ev"]), "auto_exposure_max_brightness": float(lk["ev"]),
             "dynamic_global_illumination_method": unreal.DynamicGlobalIlluminationMethod.LUMEN,
             "reflection_method": unreal.ReflectionMethod.LUMEN,
             "white_temp": 7000.0, "color_saturation": V4(1.0, 1.0, 1.0, 0.62),
             "color_contrast": V4(1.0, 1.0, 1.0, 0.95), "color_gain_shadows": V4(0.88, 0.96, 1.08, 1.0),
             "vignette_intensity": 0.45, "film_grain_intensity": 0.2, "bloom_intensity": 0.2}
    for k, v in grade.items():
        try:
            s.set_editor_property(k, v)
            s.set_editor_property("override_" + k, True)
        except Exception:
            warn("ch2f grade skipped %s" % k)
    ppv.set_editor_property("settings", s)
    fade = spawn(unreal.PostProcessVolume, (2500, 0, 310), (0, 0, 0), "PPV_Ch2F_Fade", F)
    set_prop(fade, "unbound", True)
    set_prop(fade, "priority", 5.0, quiet=True)
    set_prop(fade, "blend_weight", 0.0, quiet=True)
    try:
        fs = fade.get_editor_property("settings")
        fs.set_editor_property("color_gain", V4(0.0, 0.0, 0.0, 1.0))
        fs.set_editor_property("override_color_gain", True)
        fade.set_editor_property("settings", fs)
    except Exception as exc:
        warn("ch2f fade volume: %s" % exc)
    _tags(fade, ["F2", "F2.Fade"])
    ACTORS["ppv_fade"] = fade


def build_grounds():
    x0, x1, y0, y1 = FB.PATH
    box((-2000, -3000, -10), (6200, 3000, 0), "MIC1_Grass_Wet", "Lawn")
    box((x0, y0, 0), (x1 + 900, y1, 1.5), "MIC1_Stone_Terrace", "Path", collision=False)
    box((6200, -6000, -90), (40000, 6000, -80), "MIC1_Water_Lake", "Lake", collision=False, shadows=False)
    box((6150, -3000, -90), (6200, 3000, 20), "MIC1_Stone_Plinth", "Shore", collision=False)
    # the gate: two stone piers and a low wall along x = 0
    for s in (-1, 1):
        box((-30, s * 170 - 30, 0), (30, s * 170 + 30, 240), "MIC1_Stone_Terrace", "Gate_Pier")
        box((-15, s * 200, 0), (15, s * 3000, 110), "MIC1_Stone_Plinth", "Boundary_Wall")
    # headstones: old, a little crooked, some leaning
    stones = []
    for x in FB.HEADSTONE_ROWS_X:
        for y in FB.HEADSTONE_COLS_Y:
            if _rng.random() < 0.12:
                continue
            h = _rng.uniform(70, 120)
            stones.append(((x + _rng.uniform(-12, 12), y + _rng.uniform(-14, 14), h / 2.0),
                           (0.2, _rng.uniform(0.5, 0.7), h / 100.0),
                           (_rng.uniform(-4, 4), _rng.uniform(-6, 6), _rng.uniform(-3, 3))))
            SOLIDS.append(((x - 12, y - 36, 0), (x + 12, y + 36, h), "Headstone"))
    instanced("cube", stones, mat("MIC1_Stone_Terrace"), label="Ch2F_Headstones", folder=F0 + "/Grounds",
              movable=False, shadows=True, collision=True)
    ACTORS["headstones"] = len(stones)
    # trees: the friend's oak by the path, and a dark line along the shore
    trees = [(3380.0, 760.0, 1.35)] + [(x, s * 2400.0, _rng.uniform(0.9, 1.3)) for x in range(400, 6000, 900)
                                        for s in (-1, 1)]
    for (tx, ty, sc) in trees:
        spawn_mesh("cylinder", (tx, ty, 260 * sc), (0.5 * sc, 0.5 * sc, 5.2 * sc), mat("MIC1_Wood_Deck"),
                   folder=F0 + "/Trees", collision=True)
        SOLIDS.append(((tx - 25 * sc, ty - 25 * sc, 0), (tx + 25 * sc, ty + 25 * sc, 520 * sc), "Tree"))
        for j in range(3):
            spawn_mesh("sphere", (tx + _rng.uniform(-90, 90) * sc, ty + _rng.uniform(-90, 90) * sc,
                                  (520 + j * 150) * sc), (4.4 * sc, 4.4 * sc, 3.6 * sc), mat("MIC1_Leaf"),
                       folder=F0 + "/Trees", collision=False)


def build_grave():
    tx0, tx1, ty0, ty1 = FB.TENT
    h = FB.TENT_H
    for (px, py) in ((tx0, ty0), (tx0, ty1), (tx1, ty0), (tx1, ty1)):
        spawn_mesh("cylinder", (px, py, h / 2.0), (0.08, 0.08, h / 100.0), mat("MIC1_Steel_Black"),
                   folder=F0 + "/Grave", collision=True)
    box((tx0 - 20, ty0 - 20, h), (tx1 + 20, ty1 + 20, h + 8), "MIC1_Cloth_Robber", "Canopy", collision=False)
    gx, gy = FB.GRAVE
    box((gx - 140, gy - 55, -40), (gx + 140, gy + 55, 2), "MIC1_Asphalt_Drive", "Grave_Pit", collision=False)
    box((gx - 160, gy - 70, 2), (gx + 160, gy - 55, 30), "MIC1_Chrome", "Lowering_Frame_L")
    box((gx - 160, gy + 55, 2), (gx + 160, gy + 70, 30), "MIC1_Chrome", "Lowering_Frame_R")
    box((gx - 110, gy - 36, 30), (gx + 110, gy + 36, 92), "MIC1_Walnut", "Casket")
    blooms = [((gx + _rng.uniform(-70, 70), gy + _rng.uniform(-26, 26), 98), (0.12, 0.12, 0.1), (0, 0, 0))
              for _ in range(40)]
    instanced("sphere", blooms, mat("MIC1_Ceramic_White"), label="Ch2F_Lilies", folder=F0 + "/Grave",
              movable=False, shadows=False)
    box((gx + 180, gy - 40, 0), (gx + 200, gy + 40, 110), "MIC1_Stone_Terrace", "Headstone_Isabella")
    text("ISABELLA RIVERS", (gx + 178, gy, 80), 12, unreal.Color(r=60, g=60, b=62, a=255), "Name_Isabella")
    text("WHO FOUND THE WAY OUT", (gx + 178, gy, 58), 6, unreal.Color(r=60, g=60, b=62, a=255), "Epitaph")
    for x in FB.CHAIR_ROWS_X:
        for y in FB.CHAIR_YS:
            box((x - 22, y - 22, 0), (x + 22, y + 22, 46), "MIC1_Steel_Black", "Chair")
            box((x + 18, y - 22, 46), (x + 22, y + 22, 92), "MIC1_Steel_Black", "Chair_Back", collision=False)
    lx, ly, _ = FB.MARKS["Lectern"]
    box((lx - 80, ly - 30, 0), (lx - 40, ly + 30, 105), "MIC1_Walnut", "Lectern")      # in front of him (he faces -X)


def _umbrella(x, y):
    spawn_mesh("cylinder", (x + 8, y, 150), (0.025, 0.025, 1.0), mat("MIC1_Steel_Black"), folder=F0 + "/Mourners",
               collision=False)
    spawn_mesh("sphere", (x + 8, y, 205), (1.15, 1.15, 0.28), mat("MIC1_Cloth_Robber"), folder=F0 + "/Mourners",
               collision=False)


def build_people():
    people = G.People()
    del MOURNERS[:]
    gx, gy = FB.GRAVE
    spots = []
    for x in FB.CHAIR_ROWS_X:
        for y in FB.CHAIR_YS:
            if _rng.random() < 0.6:
                spots.append((x - 70, y, False))           # standing behind the chairs, under umbrellas
    for i in range(10):                                 # at the sides of the canopy, never on the path in
        a = math.radians(_rng.uniform(112, 150) if i % 2 else _rng.uniform(210, 248))
        r = _rng.uniform(520, 700)
        spots.append((gx + r * math.cos(a), gy + r * math.sin(a), True))
    for i, (x, y, umb) in enumerate(spots):
        yaw = math.degrees(math.atan2(gy - y, gx - x))
        female = _rng.random() < 0.5
        a = people.place((x, y, 0), yaw, female, "MI_Gown_Black" if female else "MI_Fabric_Tux",
                         "Mourner_%02d" % i, F0 + "/Mourners")
        if a is not None:
            _tags(a, ["F2", "F2.Mourner"])
            MOURNERS.append(a)
        if umb:
            _umbrella(x, y)
    fx, fy, fyaw = FB.MARKS["Friend"]
    friend = people.place((fx, fy, 0), fyaw, False, "MI_Fabric_Charcoal", "Friend", F0 + "/Cast")
    if friend is not None:
        _tags(friend, ["F2", "F2.Friend"])
        ACTORS["friend"] = friend
    _umbrella(fx, fy)
    priest = people.place((gx + 120, gy + 160, 0), 180.0, False, "MI_Fabric_Tux", "Priest", F0 + "/Cast")
    if priest is not None:
        ACTORS["priest"] = priest


def build_gameplay():
    x, y, z, yaw = FB.beat("F01")["checkpoint"]
    ps = spawn(unreal.PlayerStart, (x, y, z + FB.CAPSULE_Z), (0, yaw, 0), "PlayerStart_Ch2F", F0 + "/Gameplay")
    _tags(ps, ["F2", "F2.PlayerStart"])
    ACTORS["player_start"] = ps
    gm_path = find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - the funeral uses the default GameMode (fly-cam pawn)")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        set_prop(editor_world().get_world_settings(), "default_game_mode", gm)
    except Exception as exc:
        warn("funeral game mode override: %s" % exc)


def _reset():
    ACTORS.clear()
    del SOLIDS[:]
    _rng.seed(2042)


def build():
    _reset()
    with step("open/create the funeral level", critical=True):
        open_or_create_level()
    with step("funeral: overcast light, rain grade, fog"):
        build_environment()
    with step("funeral: grounds, path, headstones, trees, the lake"):
        build_grounds()
    with step("funeral: the grave, the canopy, chairs, the lectern"):
        build_grave()
    with step("funeral: mourners, the friend"):
        build_people()
    with step("funeral: PlayerStart + game mode"):
        build_gameplay()
    log("funeral: %d solids, %s headstones, %d mourners" % (len(SOLIDS), ACTORS.get("headstones"), len(MOURNERS)))
    with step("save the funeral level"):
        G.save_level()
    return ACTORS
