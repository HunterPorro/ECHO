"""Builds L_Ch1_LakeHouse: chapter 1 'The Ride Home' as a playable, art-directed blockout.

    Lakeshore Heights, Lakemont, the night of the gala. You are Isabella Rivers (the Third Person
    template character, re-dressed by the director as Quinn in the red gown). The limo leaves you at
    the lake house; a storm sits over the water. Beats are ch1_beats.BEATS:

      C01 the drive, into the house            C02 the pills in the kitchen
      C03 the patio door shatters: hide        C04 stay still while two torches search the kitchen
      C05 along the dark south wall to the foyer, past a torch sweeping the great room
      C06 the heel                             C07 'She saw us. KILL HER.' - a scripted loss

Art direction: a glass-walled modern house that should feel safe and doesn't. Cold storm light from
the lake through the glass; the only warmth is where Isabella is meant to go (the entry sconces, the
foyer pendant, the kitchen strip, the fire). Once the robbers are in, the warm light becomes exposure:
the torches are the brightest things in the house. Lightning (director-keyed) floods the great room
for a frame or two - nowhere is safe then.

Reuse: gala.People for the cast, gala.spot/point for lights, riverside.Buckets for instancing, the
gala sky master and tower materials for the skyline across the lake.
Offline: SOLIDS (every collidable axis-aligned box) feeds tools/route_check.py ch1.
"""
import math
import random

import unreal

from . import ch1_beats as CB
from . import ch1_materials as CM
from . import gala as G
from . import dressing as DR
from . import vehicles as VH
from . import people_real as PR
from . import riverside as RV
from . import settings as S
from .util import (LC, V, V4, attach, box_from_min_max, clear_generated_actors, component, editor_world,
                   enable_volumetric_fog, find_asset_by_name, instanced, level_sub, log, pivot, set_prop, spawn,
                   spawn_mesh, step, warn)

ACTORS = {}
SOLIDS = []                            # (mn, mx, label, kind) kind: solid | glass | bounds
TRIGGERS = {}
LIGHTS = []                            # (actor, label, cd)
ROBBERS = {}                           # name -> actor
ROADS = []                             # (x0, y0, x1, y1) drivable asphalt (the ride's offline check)
DRESS = []                             # (mn, mx, label) Lakeshore Drive dressing boxes (ride camera check)
_rng = random.Random(S.CH1_SEED)
F0 = "Ch1"
FL, CEIL, WT = CB.FLOOR, CB.CEIL, CB.WALL
HX0, HX1, HY0, HY1 = CB.HOUSE


def mat(name):
    return CM.get(name)


def reg(mn, mx, label, kind="solid"):
    a = tuple(min(mn[i], mx[i]) for i in range(3))
    b = tuple(max(mn[i], mx[i]) for i in range(3))
    SOLIDS.append((a, b, label, kind))


class C1Buckets(RV.Buckets):
    """riverside's instancer; collidable cubes are registered for the offline route check and the
    materials resolve through ch1_materials."""

    def add(self, shape_name, center, scale, mat_name, rot=(0, 0, 0), shadows=True, collision=False, core=False,
            kind="solid"):
        if collision and not any(rot):
            h = (50.0 * scale[0], 50.0 * scale[1], 50.0 * scale[2])
            reg((center[0] - h[0], center[1] - h[1], center[2] - h[2]),
                (center[0] + h[0], center[1] + h[1], center[2] + h[2]), "BK_" + str(mat_name), kind)
        RV.Buckets.add(self, shape_name, center, scale, mat_name, rot=rot, shadows=shadows, collision=collision,
                       core=core)

    def flush(self):
        total = self.count()
        n = 0
        for (shape_name, mat_name, shadows, collision, core), items in sorted(self.items.items()):
            cap = None if core else max(12, int(1200 * len(items) / max(1, total)))
            instanced(shape_name, items, mat(mat_name), label="ISM_C1_%s_%s" % (shape_name, mat_name),
                      folder=F0 + "/Base/Instanced", movable=False, shadows=shadows, collision=collision,
                      fallback_cap=cap)
            n += 1
        log("chapter 1 dressing: %d primitives in %d instanced batches" % (total, n))
        self.items.clear()
        return total, n


BK = C1Buckets()


def solid(mn, mx, m, shadows=True):
    BK.box(mn, mx, m, collision=True, core=True, shadows=shadows)


def deco(mn, mx, m, shadows=True):
    BK.box(mn, mx, m, shadows=shadows)


def cyl(base, dia, h, m, collision=False, shadows=True):
    BK.add("cylinder", (base[0], base[1], base[2] + h / 2.0), (dia / 100.0, dia / 100.0, h / 100.0), m,
           collision=collision, core=collision, shadows=shadows)


def ball(c, d, m, shadows=True):
    BK.add("sphere", c, (d[0] / 100.0, d[1] / 100.0, d[2] / 100.0), m, shadows=shadows)


def _tags(actor, extra):
    try:
        t = list(actor.get_editor_property("tags") or [])
        for e in extra:
            t.append(unreal.Name(e))
        actor.set_editor_property("tags", t)
    except Exception as exc:
        warn("tags on %s: %s" % (actor, exc))
    return actor


def rect_minus(r, holes):
    """2D rectangle r=(a0,a1,b0,b1) minus holes -> rectangles (same as trial1.rects_minus)."""
    parts = [r]
    for h in holes:
        nxt = []
        for (a0, a1, b0, b1) in parts:
            h0, h1, k0, k1 = max(h[0], a0), min(h[1], a1), max(h[2], b0), min(h[3], b1)
            if h0 >= h1 or k0 >= k1:
                nxt.append((a0, a1, b0, b1))
                continue
            if h0 > a0:
                nxt.append((a0, h0, b0, b1))
            if h1 < a1:
                nxt.append((h1, a1, b0, b1))
            if k0 > b0:
                nxt.append((h0, h1, b0, k0))
            if k1 < b1:
                nxt.append((h0, h1, k1, b1))
        parts = nxt
    return [p for p in parts if p[1] - p[0] > 0.5 and p[3] - p[2] > 0.5]


def wall_x(x, y0, y1, openings, m, z0=FL, z1=CEIL):
    """Wall on the plane x (thickness WT, centred) spanning y0..y1 with openings [(y0, y1, z0, z1)]."""
    for (a0, a1, b0, b1) in rect_minus((y0, y1, z0, z1), openings):
        solid((x - WT / 2, a0, b0), (x + WT / 2, a1, b1), m)


def wall_y(y, x0, x1, openings, m, z0=FL, z1=CEIL):
    for (a0, a1, b0, b1) in rect_minus((x0, x1, z0, z1), openings):
        solid((a0, y - WT / 2, b0), (a1, y + WT / 2, b1), m)


def glass_x(x, y0, y1, z0, z1, label, tags=()):
    """A collidable glass pane (its own actor so the director can break it)."""
    mn, mx = (x - 2, y0, z0), (x + 2, y1, z1)
    a = box_from_min_max(mn, mx, mat("MIC1_Glass_Clear"), label=label, folder=F0 + "/House/Glass", shadows=False)
    reg(mn, mx, label, "glass")
    return _tags(a, ["C1", "C1.Glass"] + list(tags))


def glass_y(y, x0, x1, z0, z1, label, tags=()):
    mn, mx = (x0, y - 2, z0), (x1, y + 2, z1)
    a = box_from_min_max(mn, mx, mat("MIC1_Glass_Clear"), label=label, folder=F0 + "/House/Glass", shadows=False)
    reg(mn, mx, label, "glass")
    return _tags(a, ["C1", "C1.Glass"] + list(tags))


def light(kind, label, loc, cd, kelvin_temp=2700, radius=1400.0, target=None, inner=20, outer=40, shadows=False,
          volumetric=0.4, source_radius=6.0, tags=(), folder=F0 + "/Lights"):
    if kind == "spot":
        a = G.spot(label, loc, target or (loc[0], loc[1], 0), float(cd), kelvin_temp=kelvin_temp, inner=inner,
                   outer=outer, shadows=shadows, volumetric=volumetric, radius=radius, folder=folder)
    else:
        a = G.point(label, loc, float(cd), kelvin_temp=kelvin_temp, radius=radius, shadows=shadows,
                    volumetric=volumetric, source_radius=source_radius, folder=folder)
    _tags(a, ["C1", "C1.Light"] + list(tags))
    LIGHTS.append((a, label, float(cd)))
    return a


# =========================================================================== level
def open_or_create_level():
    path = S.CH1_MAP_PATH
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
    F = F0 + "/Environment"
    lk = S.CH1_LOOK
    ACTORS["photo_sky"] = DR.sky("lake_city", S.CH1_PHOTO_SKY_STRENGTH, S.CH1_PHOTO_SKY_YAW)
    d = spawn_mesh("sphere", (0, 0, 0), (6000.0, 6000.0, 6000.0), ACTORS["photo_sky"] or mat("MIC1_SkyDome"),
                   label="SkyDome_Storm",
                   folder=F, shadows=False, collision=False)
    for prop in ("affect_distance_field_lighting", "affect_dynamic_indirect_lighting", "cast_shadow"):
        set_prop(d.static_mesh_component, prop, False, quiet=True)
    moon = spawn(unreal.DirectionalLight, (0, 0, 4000), (lk["moon_rot"][0], lk["moon_rot"][1], 0), "Moon_Storm", F)
    mc = component(moon, unreal.DirectionalLightComponent)
    mc.set_mobility(unreal.ComponentMobility.MOVABLE)
    set_prop(mc, "intensity", float(lk["moon_lux"]))
    set_prop(mc, "use_temperature", True)
    set_prop(mc, "temperature", float(lk["moon_k"]))
    set_prop(mc, "light_source_angle", float(lk["moon_angle"]), quiet=True)
    set_prop(mc, "atmosphere_sun_light", False, quiet=True)
    # lightning: a second directional from over the lake, saved dark; the director and the arrival
    # cinematic flash it (two quick strikes and a decay)
    lt = spawn(unreal.DirectionalLight, (0, 3000, 5000), (-48.0, -100.0, 0), "Lightning", F)
    lc = component(lt, unreal.DirectionalLightComponent)
    lc.set_mobility(unreal.ComponentMobility.MOVABLE)
    set_prop(lc, "intensity", 0.0)
    set_prop(lc, "use_temperature", True)
    set_prop(lc, "temperature", 9500.0)
    set_prop(lc, "atmosphere_sun_light", False, quiet=True)
    set_prop(lc, "cast_shadows", True, quiet=True)
    set_prop(lc, "volumetric_scattering_intensity", 2.0, quiet=True)
    _tags(lt, ["C1", "C1.Lightning"])
    ACTORS["lightning"] = lt
    sky = spawn(unreal.SkyLight, (0, 0, 2500), (0, 0, 0), "SkyLight_Storm", F)
    kc = component(sky, unreal.SkyLightComponent)
    kc.set_mobility(unreal.ComponentMobility.MOVABLE)
    set_prop(kc, "real_time_capture", True, quiet=True)
    set_prop(kc, "intensity", float(lk["skylight"]))
    set_prop(kc, "lower_hemisphere_is_black", False, quiet=True)
    ACTORS["skylight"] = sky
    fog = spawn(unreal.ExponentialHeightFog, (0, 0, -50), (0, 0, 0), "HeightFog_Storm", F)
    fc = component(fog, unreal.ExponentialHeightFogComponent)
    set_prop(fc, "fog_density", float(lk["fog_density"]))
    set_prop(fc, "fog_height_falloff", float(lk["fog_falloff"]))
    set_prop(fc, ["fog_inscattering_luminance", "fog_inscattering_color"], LC(*lk["fog_color"]))
    set_prop(fc, "fog_max_opacity", 0.75)
    set_prop(fc, "start_distance", 300.0, quiet=True)
    enable_volumetric_fog(fc, True)
    set_prop(fc, ["volumetric_fog_scattering_distribution", "VolumetricFogScatteringDistribution"], 0.6)
    set_prop(fc, ["volumetric_fog_extinction_scale", "VolumetricFogExtinctionScale"], float(lk["fog_extinction"]))
    set_prop(fc, ["volumetric_fog_distance", "VolumetricFogDistance"], 6000.0)
    ACTORS["fog"] = fog


GRADES = {}


def _ppv(label, priority, weight, grade, tags=()):
    ppv = spawn(unreal.PostProcessVolume, (0, 0, 500), (0, 0, 0), label, F0 + "/Environment/Grade")
    set_prop(ppv, "unbound", True)
    set_prop(ppv, "priority", float(priority), quiet=True)
    set_prop(ppv, "blend_weight", float(weight), quiet=True)
    s = ppv.get_editor_property("settings")
    bad = []
    for k, v in grade.items():
        try:
            s.set_editor_property(k, v)
            s.set_editor_property("override_" + k, True)
        except Exception:
            bad.append(k)
    ppv.set_editor_property("settings", s)
    _tags(ppv, ["C1"] + list(tags))
    if bad:
        warn("grade %s skipped %s" % (label, ", ".join(bad)))
    return ppv


def build_post_process():
    lk = S.CH1_LOOK
    base = {
        "dynamic_global_illumination_method": unreal.DynamicGlobalIlluminationMethod.LUMEN,
        "reflection_method": unreal.ReflectionMethod.LUMEN,
        "auto_exposure_method": unreal.AutoExposureMethod.AEM_HISTOGRAM,
        "auto_exposure_min_brightness": float(lk["ev"][0]), "auto_exposure_max_brightness": float(lk["ev"][1]),
        "film_slope": 0.84, "film_toe": 0.58, "film_shoulder": 0.24, "film_white_clip": 0.04,
        # storm night: steel-blue shadows, warm practicals kept warm, low saturation, soft bloom
        "white_temp": float(lk["white_temp"]), "color_saturation": V4(1.0, 1.0, 1.0, float(lk["saturation"])),
        "color_contrast": V4(1.0, 1.0, 1.0, 1.1),
        "color_gain_shadows": V4(0.86, 0.95, 1.1, 1.0), "color_gain_highlights": V4(1.06, 1.0, 0.9, 1.0),
        # keep detail in the lamps and in the dark corners of the same frame
        "local_exposure_highlight_contrast_scale": 0.68, "local_exposure_shadow_contrast_scale": 0.72,
        "bloom_intensity": 0.35, "vignette_intensity": 0.5, "film_grain_intensity": float(S.CH1_GRAIN),
        "scene_fringe_intensity": 0.12, "ambient_occlusion_intensity": 0.7, "motion_blur_amount": 0.4,
    }
    danger = {"vignette_intensity": 1.2, "color_saturation": V4(1.0, 1.0, 1.0, 0.45),
              "color_gain": V4(1.12, 0.9, 0.88, 1.0), "scene_fringe_intensity": 1.6}
    fade = {"color_gain": V4(0.0, 0.0, 0.0, 1.0), "bloom_intensity": 0.0, "vignette_intensity": 2.0}
    GRADES.update({"base": base, "danger": danger, "fade": fade})
    ACTORS["ppv"] = _ppv("PPV_C1_Storm", 1.0, 1.0, base)
    ACTORS["ppv_danger"] = _ppv("PPV_C1_Danger", 3.0, 0.0, danger, ["C1.Danger"])
    ACTORS["ppv_fade"] = _ppv("PPV_C1_Fade", 5.0, 0.0, fade, ["C1.Fade"])


# =========================================================================== grounds
def build_grounds():
    # lawn, the forecourt and the road out, the plinth and the front steps
    deco((-9000, -7000, -4), (9000, 2560, 0), "MIC1_Grass_Wet", shadows=False)
    solid((-1600, -1500, -2), (1600, -230, 1), "MIC1_Asphalt_Drive")              # forecourt (meets the first step)
    solid((-9000, -1250, -2), (-1600, -650, 1), "MIC1_Asphalt_Drive")            # the road west
    ROADS.extend([(-1600, -1500, 1600, -230), (-9000, -1250, -1600, -650)])
    for (y_out, top) in CB.STEPS:
        solid((-320, y_out, 0), (320, 0, top), "MIC1_Stone_Plinth")
    solid((HX0 - 120, 0, 0), (HX1 + 120, HY1, FL - 1), "MIC1_Stone_Plinth")      # house plinth
    solid((HX0 - 200, HY1, 0), (HX1 + 200, 2600, FL), "MIC1_Stone_Terrace")       # lakeside terrace
    deco((HX0 - 200, 2560, -80), (HX1 + 200, 2600, FL), "MIC1_Stone_Plinth")      # the terrace edge, a drop to the lake
    # the lake: black glass under the storm, and the city across it
    deco((-40000, 2600, -82), (40000, 60000, -78), "MIC1_Water_Lake", shadows=False)
    towers = []
    for i in range(0 if ACTORS.get("photo_sky") else 46):     # the photographed city replaces the boxes
        x = -26000 + i * 1150 + _rng.uniform(-300, 300)
        h = _rng.choice((1800, 2600, 3400, 5200, 7600, 11000)) * _rng.uniform(0.7, 1.15)
        w = _rng.uniform(500, 1100)
        y = 30000 + _rng.uniform(-1200, 1500)
        towers.append(((x, y, h / 2.0 - 80), (w / 100.0, w / 100.0, h / 100.0), (0, 0, 0)))
    for k, name in enumerate(("MI_Tower_A", "MI_Tower_B")):
        instanced("cube", towers[k::2], CM.get(name) or mat("MIC1_E_City"), label="Ch1_Skyline_%d" % k,
                  folder=F0 + "/Skyline", movable=False, shadows=False)
    lights = [] if ACTORS.get("photo_sky") else [((-28000 + i * 520 + _rng.uniform(-150, 150), 28600 + _rng.uniform(-80, 80), 30), (0.6, 0.6, 0.25), (0, 0, 0))
              for i in range(110)]
    instanced("sphere", lights, mat("MIC1_E_City"), label="Ch1_ShoreLights", folder=F0 + "/Skyline", shadows=False)
    # dark tree masses framing the drive (silhouettes against the storm)
    for (x, y, s) in ((-1900, -400, 1.0), (-2300, 300, 1.3), (1900, -500, 1.1), (2250, 500, 1.4), (-2100, 1500, 1.2),
                      (2200, 1700, 1.0), (-3200, -1900, 1.5), (3100, -1800, 1.3)):
        crown = [(x + _rng.uniform(-90, 90) * s, y + _rng.uniform(-90, 90) * s, (520 + j * 160) * s) for j in range(3)]
        if DR.place("tree", (x, y, 0.0), 520.0 * s, yaw=(x * 7.0 + y) % 360.0, folder=F0 + "/Planting"):
            trunk = spawn_mesh("cylinder", (x, y, 120.0), (0.3 * s, 0.3 * s, 2.4), mat("MIC1_Wood_Deck"),
                               folder=F0 + "/Planting", collision=True)          # invisible: the walkable blocker
            trunk.set_actor_hidden_in_game(True)
            reg((x - 15 * s, y - 15 * s, 0), (x + 15 * s, y + 15 * s, 240), "Tree", "solid")
            continue
        cyl((x, y, 0), 45 * s, 520 * s, "MIC1_Wood_Deck", collision=True)
        for c in crown:
            ball(c, (420 * s, 420 * s, 360 * s), "MIC1_Leaf")
    # bollards along the forecourt (warm breadcrumbs to the door)
    for i, x in enumerate((-1200, -700, 700, 1200)):
        cyl((x, -300, 0), 22, 80, "MIC1_Steel_Black", collision=True)
        cyl((x, -300, 80), 22, 6, "MIC1_E_Bollard", shadows=False)
        light("point", "Bollard_%d" % i, (x, -300, 90), 160.0, kelvin_temp=2700, radius=520, volumetric=0.2)


# =========================================================================== the house
def build_house():
    m_wall, m_ext = "MIC1_Plaster_White", "MIC1_Walnut"
    door_h = FL + 260.0
    # --- exterior walls
    # south facade: front door (open leaf), glass sidelights, kitchen + study windows
    side_l, side_r = (-300.0, -110.0), (110.0, 300.0)
    kit_win, study_win = (500.0, 950.0), (-1050.0, -750.0)
    wall_y(HY0 + WT / 2, HX0, HX1,
           [(CB.DOOR_FRONT[0], CB.DOOR_FRONT[1], FL, door_h),
            (side_l[0], side_l[1], FL + 20, CEIL - 40), (side_r[0], side_r[1], FL + 20, CEIL - 40),
            (kit_win[0], kit_win[1], FL + 110, FL + 260), (study_win[0], study_win[1], FL + 90, FL + 260)], m_ext)
    for i, (a, b) in enumerate((side_l, side_r)):
        glass_y(HY0 + WT / 2, a, b, FL + 20, CEIL - 40, "Glass_Sidelight_%d" % i)
    glass_y(HY0 + WT / 2, kit_win[0], kit_win[1], FL + 110, FL + 260, "Glass_KitchenWindow")
    glass_y(HY0 + WT / 2, study_win[0], study_win[1], FL + 90, FL + 260, "Glass_StudyWindow")
    deco((CB.DOOR_FRONT[1], HY0 - 10, FL), (CB.DOOR_FRONT[1] + 8, HY0 + 160, door_h), "MIC1_Walnut")   # the door, swung in
    # west + east facades (bedroom glass to the lake side; the fireplace breast on the east)
    bed_win = (1000.0, 1500.0)
    wall_x(HX0 + WT / 2, HY0, HY1, [(bed_win[0], bed_win[1], FL + 40, CEIL - 30)], m_ext)
    glass_x(HX0 + WT / 2, bed_win[0], bed_win[1], FL + 40, CEIL - 30, "Glass_BedroomWest")
    wall_x(HX1 - WT / 2, HY0, HY1, [], m_ext)
    solid((HX1 - 80, 1000, FL), (HX1 - WT, 1300, CEIL), "MIC1_Stone_Plinth")      # chimney breast
    # north: the lake wall. Glass from floor to ceiling in 300 cm bays, the patio door in one of them
    x = HX0
    bay = 0
    while x < HX1 - 1:
        x2 = min(HX1, x + 300.0)
        if x2 - x > 10:
            is_patio = abs((x + x2) / 2.0 - sum(CB.PATIO_DOOR) / 2.0) < 120
            label = "Glass_PatioDoor" if is_patio else "Glass_Lake_%d" % bay
            g = glass_y(HY1 - WT / 2, x + 4, x2 - 4, FL, CEIL, label,
                        ["C1.PatioGlass"] if is_patio else [])
            if is_patio:
                ACTORS["patio_glass"] = g
            solid((x - 4, HY1 - WT, FL), (x + 4, HY1, CEIL), "MIC1_Steel_Black")      # mullion
        x, bay = x2, bay + 1
    solid((HX1 - 4, HY1 - WT, FL), (HX1, HY1, CEIL), "MIC1_Steel_Black")
    # --- interior walls (see ch1_beats for the plan)
    wall_y(700, -400, 400, [(CB.GREAT_OPEN[0], CB.GREAT_OPEN[1], FL, door_h)], m_wall)
    wall_y(700, 400, HX1, [(CB.KITCHEN_OPEN[0], CB.KITCHEN_OPEN[1], FL, door_h)], m_wall)
    wall_x(400, 0, 700, [], m_wall)
    wall_x(1000, 0, 220, [], m_wall)
    wall_y(220, 1000, HX1, [(CB.PANTRY_DOOR[0], CB.PANTRY_DOOR[1], FL, FL + 215)], m_wall)
    wall_x(-400, 0, HY1, [(CB.CLOSET_DOOR[0], CB.CLOSET_DOOR[1], FL, FL + 215),
                          (CB.HALL_OPEN[0], CB.HALL_OPEN[1], FL, door_h)], m_wall)
    wall_x(-620, 100, 600, [], m_wall)
    wall_y(100, -620, -400, [], m_wall)
    wall_y(600, -620, -400, [], m_wall)
    wall_y(700, HX0, -400, [(CB.STUDY_DOOR[0], CB.STUDY_DOOR[1], FL, FL + 215)], m_wall)
    wall_y(900, HX0, -400, [(CB.BED_DOOR[0], CB.BED_DOOR[1], FL, FL + 215)], m_wall)
    # --- floors (finish over the plinth), ceiling, the roof slab with its entry canopy
    deco((HX0, HY0, FL - 1), (HX1, HY1, FL), "MIC1_Concrete_Polished", shadows=False)
    deco((HX0 + WT, 900 + WT / 2, FL), (-400 - WT / 2, HY1 - WT, FL + 0.5), "MIC1_Oak_Floor", shadows=False)
    deco((HX0 + WT, 0 + WT, FL), (-620 - WT / 2, 700 - WT / 2, FL + 0.5), "MIC1_Oak_Floor", shadows=False)
    solid((HX0, HY0, CEIL), (HX1, HY1, CEIL + 25), "MIC1_Plaster_Ceiling")
    deco((HX0 - 150, -320, CEIL + 25), (HX1 + 150, HY1 + 260, CEIL + 55), "MIC1_Stone_Plinth")
    deco((-360, -300, CEIL - 6), (360, -40, CEIL + 25), "MIC1_Walnut")           # canopy soffit
    # entry sconces + foyer pendant (the first warm things she walks toward)
    for i, sx in enumerate((-150, 150)):
        deco((sx - 10, -8, FL + 180), (sx + 10, 0, FL + 240), "MIC1_E_Sconce", shadows=False)
        light("point", "Sconce_%d" % i, (sx, -40, FL + 215), S.CH1_PRACTICAL_CD * 0.3, kelvin_temp=2500, radius=700)
    # the scan has its own cord, so it hangs from the ceiling; kept well above head height (she walks under it)
    if DR.place("pendant", (0, 380, CEIL - 75), 75.0, folder=F0 + "/Fixtures"):
        ball((0, 380, CEIL - 63), (16, 16, 12), "MIC1_E_Pendant", shadows=False)     # the lit bulb
    else:
        cyl((0, 380, CEIL - 60), 2, 60, "MIC1_Steel_Black", shadows=False)
        ball((0, 380, CEIL - 75), (55, 55, 40), "MIC1_E_Pendant", shadows=False)
    light("point", "Pendant_Foyer", (0, 380, CEIL - 95), S.CH1_PRACTICAL_CD, kelvin_temp=2600, radius=1100,
          shadows=True, tags=["C1.Practical"])


def piece(slot, footprint, top, yaw=0.0, blocker=True):
    """A scanned piece of furniture on the floor (x0, x1, y0, y1), with an invisible box `top` cm high to walk
    into. Returns its height, or 0.0 so the caller builds the boxes instead."""
    height = DR.furnish(slot, footprint, FL, yaw=yaw, folder=F0 + "/Furniture")
    if height and blocker:
        x0, x1, y0, y1 = footprint
        box = spawn_mesh("cube", ((x0 + x1) / 2.0, (y0 + y1) / 2.0, FL + top / 2.0),
                         ((x1 - x0) / 100.0, (y1 - y0) / 100.0, top / 100.0), mat("MIC1_Walnut"),
                         folder=F0 + "/Furniture", collision=True, shadows=False)
        box.set_actor_hidden_in_game(True)
        reg((x0, y0, FL), (x1, y1, FL + top), slot, "solid")
    return height


def prop(slot, base, height, yaw=0.0):
    """A small scanned object standing on `base` (no collision); False when it isn't imported."""
    return DR.place(slot, base, height, yaw, folder=F0 + "/Props")


def hang(slot, xy, z, height, yaw, mn, mx):
    """A framed picture on a wall, bottom edge at z; the flat canvas box stands in without the scan."""
    if not DR.place(slot, (xy[0], xy[1], z), height, yaw, folder=F0 + "/Art"):
        deco(mn, mx, "MIC1_Art_Canvas", shadows=False)


def build_interior():
    f = FL
    # soft cool fill, as if off the lake through the glass, so the unlit rooms read instead of going black
    for i, (lx, ly, cd) in enumerate(((150, 1350, 90.0), (750, 450, 45.0), (-800, 1250, 45.0), (-800, 420, 30.0))):
        light("point", "MoonFill_%d" % i, (lx, ly, CEIL - 60), cd, kelvin_temp=8200, radius=900, volumetric=0.0,
              source_radius=120.0)
    # ---------------- foyer: console table with the invitation, a bench, art
    top = piece("console", (-392, -352, 450, 650), 80.0, yaw=-90.0)
    if not top:
        solid((-392, 450, f), (-352, 650, f + 80), "MIC1_Walnut")
        top = 80.0
    deco((-385, 520, f + top), (-365, 560, f + top + 1), "MIC1_Ceramic_White", shadows=False)    # the invitation
    hang("painting", (-394, 550), f + 135, 105.0, -90.0,
         (-392, 470, f + 140), (-388, 630, f + 250))
    prop("brass_vase", (-372, 610, f + top), 45.0)
    prop("bowl", (-372, 480, f + top), 9.0)
    if not piece("ottoman", (250, 380, 520, 660), 45.0):
        solid((250, 520, f), (380, 660, f + 45), "MIC1_Leather_Dark")
    deco((-120, 120, f), (120, 300, f + 1.2), "MIC1_Rug", shadows=False)
    # ---------------- kitchen: counter run + uppers, island, fridge, pantry shelves, the pills
    solid((420, 20, f), (1000, 85, f + 92), "MIC1_Walnut")
    deco((420, 20, f + 92), (1000, 88, f + 96), "MIC1_Marble_Island", shadows=False)
    solid((420, 20, f + 150), (1000, 55, f + 230), "MIC1_Walnut")
    deco((430, 50, f + 148), (990, 56, f + 150), "MIC1_E_Strip", shadows=False)
    light("point", "Kitchen_Strip", (720, 70, f + 130), S.CH1_PRACTICAL_CD * 0.45, kelvin_temp=3000, radius=650,
          tags=["C1.Practical"])
    x0, x1, y0, y1 = CB.ISLAND
    solid((x0, y0, f), (x1, y1, f + 91), "MIC1_Walnut")
    deco((x0 - 8, y0 - 8, f + 91), (x1 + 8, y1 + 8, f + 96), "MIC1_Marble_Island")
    for px in (720, 880):
        piece("stool", (px - 22, px + 22, y1 + 15, y1 + 59), 75.0, yaw=180.0, blocker=False)
    for i, px in enumerate((720, 880)):           # pendants over the island (off: the house is asleep)
        if not DR.place("pendant", (px, 425, CEIL - 75), 75.0, folder=F0 + "/Fixtures"):
            cyl((px, 425, CEIL - 90), 2, 90, "MIC1_Steel_Black", shadows=False)
            ball((px, 425, CEIL - 100), (30, 30, 24), "MIC1_Brass")
    solid((1120, 460, f), (1190, 620, f + 205), "MIC1_Steel_Black")               # fridge
    deco((1020, 22, f), (1180, 55, f + 210), "MIC1_Walnut")                         # pantry shelves
    for k in range(4):
        deco((1022, 24, f + 40 + k * 45), (1178, 58, f + 42 + k * 45), "MIC1_Oak_Floor", shadows=False)
    cyl((1000, 70, f + 96), 5, 10, "MIC1_Pill_Bottle", shadows=False)              # the pills
    prop("wine", (520, 55, f + 96), 33.0)
    prop("jar", (600, 52, f + 96), 28.0)
    prop("bowl", ((x0 + x1) / 2.0 - 70, (y0 + y1) / 2.0, f + 96), 12.0)
    prop("vase", ((x0 + x1) / 2.0 + 90, (y0 + y1) / 2.0, f + 96), 40.0)
    # ---------------- great room: rug, sofa (her hiding place), coffee table, armchairs, the fire, a lamp
    deco((80, 860, f), (720, 1300, f + 1.2), "MIC1_Rug", shadows=False)
    sx0, sx1, sy0, sy1 = CB.SOFA
    mid = (sx0 + sx1) / 2.0
    if piece("sofa", (sx0, mid, sy0, sy1), 80.0):                                  # two, end to end
        piece("sofa", (mid, sx1, sy0, sy1), 80.0)
    else:
        solid((sx0, sy0, f), (sx1, sy1, f + 42), "MIC1_Fabric_Sofa")
        solid((sx0, sy0, f + 42), (sx1, sy0 + 22, f + 85), "MIC1_Fabric_Sofa")       # back (south side)
        for ax in (sx0, sx1 - 25):
            solid((ax, sy0, f + 42), (ax + 25, sy1, f + 62), "MIC1_Fabric_Sofa")
    cx0, cx1, cy0, cy1 = CB.COFFEE_TABLE
    top = piece("coffee_table", CB.COFFEE_TABLE, 38.0)
    if not top:
        solid((cx0, cy0, f), (cx1, cy1, f + 38), "MIC1_Walnut")
        top = 38.0
    mid = (cx0 + cx1) / 2.0
    if not prop("jar", (mid, cy0 + 35, f + top), 26.0):
        deco((mid - 20, cy0 + 20, f + top), (mid + 20, cy0 + 50, f + top + 22), "MIC1_Ceramic_White")
    prop("paperbacks", (mid + 75, cy0 + 40, f + top), 14.0, yaw=8.0)
    for i, (ax, ay) in enumerate(((-260, 1250), (840, 1180))):
        if piece("armchair" if i == 0 else "lounge_chair", (ax - 45, ax + 45, ay - 45, ay + 45), 75.0):
            continue
        solid((ax - 45, ay - 45, f), (ax + 45, ay + 45, f + 40), "MIC1_Leather_Dark")
        solid((ax - 45, ay - 45, f + 40), (ax + 45, ay - 25, f + 80), "MIC1_Leather_Dark")
    # fireplace: the chimney breast's firebox, embers, the only fire in the house
    deco((HX1 - 82, 1080, f + 20), (HX1 - 78, 1220, f + 90), "MIC1_Steel_Black", shadows=False)
    deco((HX1 - 120, 1095, f + 20), (HX1 - 84, 1205, f + 32), "MIC1_E_FireCore", shadows=False)
    for k in range(5):
        ball((HX1 - 100, 1100 + k * 24, f + 42 + (k % 2) * 8), (18, 22, 36 + (k % 3) * 10), "MIC1_E_Fire", shadows=False)
    light("point", "Fireplace", (HX1 - 140, 1150, f + 55), S.CH1_FIRE_CD, kelvin_temp=1900, radius=1300,
          shadows=True, volumetric=0.2, tags=["C1.Fire"])
    cyl((-260, 1450, f), 30, 3, "MIC1_Brass")
    cyl((-260, 1450, f + 3), 3, 150, "MIC1_Brass", shadows=False)
    cyl((-260, 1450, f + 140), 40, 34, "MIC1_E_Sconce", shadows=False)
    light("point", "FloorLamp", (-260, 1450, f + 150), S.CH1_PRACTICAL_CD * 0.6, kelvin_temp=2500, radius=900,
          tags=["C1.Practical"])
    hang("painting", (HX1 - WT - 6, 450), f + 120, 150.0, 90.0,                    # (kitchen side)
         (HX1 - WT - 4, 300, f + 120), (HX1 - WT, 600, f + 280))
    hang("painting", (-383, 1200), f + 115, 160.0, -90.0, (-380, 1050, f + 120), (-376, 1350, f + 270))
    prop("clock", (HX1 - 70, 1035, f + 118), 26.0, yaw=90.0)
    for i, (px, py) in enumerate(((1100, 1500), (-330, 760))):
        if DR.place("potted", (px, py, f), 120.0, yaw=i * 140.0, folder=F0 + "/Planting"):
            reg((px - 25, py - 25, f), (px + 25, py + 25, f + 45), "Planter", "solid")
            continue
        cyl((px, py, f), 50, 45, "MIC1_Ceramic_White", collision=True)
        ball((px, py, f + 95), (90, 90, 110), "MIC1_Leaf")
    # ---------------- west wing: hall nightlight, the bedroom (bed, nightstands, the safe), the study
    deco((-1185, 790, f + 30), (-1180, 810, f + 44), "MIC1_E_Strip", shadows=False)
    if not piece("bed", (-1180, -850, 1180, 1420), 60.0, yaw=-90.0):
        solid((-1150, 1180, f), (-850, 1420, f + 48), "MIC1_Walnut")               # bed base
        deco((-1145, 1185, f + 48), (-855, 1415, f + 70), "MIC1_Fabric_Bedding")
        solid((-1180, 1180, f), (-1160, 1420, f + 120), "MIC1_Walnut")             # headboard
    for ny in (1130, 1440):
        if not piece("nightstand", (-1170, -1110, ny - 25, ny + 25), 55.0, yaw=-90.0):
            solid((-1170, ny - 25, f), (-1110, ny + 25, f + 55), "MIC1_Walnut")
    solid((-460, 1500, f), (-420, 1580, f + 110), "MIC1_Steel_Black")              # the safe (what they came for)
    light("point", "Bedside", (-1140, 1440, f + 75), 0.0, kelvin_temp=2400, radius=500, tags=["C1.Bedside"])
    solid((-1150, 200, f), (-950, 300, f + 76), "MIC1_Walnut")                     # study desk
    if piece("shelves", (-1150, -925, 25, 75), 200.0):                              # shelves, two bays
        piece("shelves", (-920, -700, 25, 75), 200.0)
        prop("books", (-1040, 50, f + 76), 26.0)
    else:
        deco((-1150, 30, f), (-700, 60, f + 260), "MIC1_Walnut")
    prop("books", (-1050, 250, f + 76), 24.0, yaw=12.0)
    # ---------------- the coat closet: coats on a rail (hide among them)
    deco((-605, 120, f + 180), (-598, 580, f + 184), "MIC1_Steel_Black", shadows=False)
    for k in range(7):
        y = 150 + k * 60 + _rng.uniform(-10, 10)
        deco((-600, y, f + 70), (-560, y + 40, f + 182), "MIC1_Cloth_Robber2" if k % 2 else "MIC1_Fabric_Sofa")


def _movable(a):
    try:
        a.root_component.set_mobility(unreal.ComponentMobility.MOVABLE)
    except Exception:
        pass


def build_limo():
    """The limo at the door (primitives; any car mesh later). Faces +X along the forecourt. Everything is
    movable and parented to Limo_Pivot (tag C1.Limo), which LS_Ch1_Ride drives along Lakeshore Drive."""
    cx, cy, yaw = CB.LIMO_PARK
    F = F0 + "/Limo"
    root = pivot((cx, cy, 0), "Limo_Pivot", F, movable=True)
    if root is not None:
        _tags(root, ["C1.Limo"])
        ACTORS["limo_pivot"] = root

    def part(shape, c, size, m, rot=(0, 0, 0), collide=False):
        a = spawn_mesh(shape, (cx + c[0], cy + c[1], c[2]), (size[0] / 100.0, size[1] / 100.0, size[2] / 100.0),
                       mat(m), rot=rot, folder=F, shadows=True, collision=collide, movable=True)
        if root is not None:
            attach(a, root)
        if collide:
            h = (size[0] / 2.0, size[1] / 2.0, size[2] / 2.0)
            reg((cx + c[0] - h[0], cy + c[1] - h[1], c[2] - h[2]), (cx + c[0] + h[0], cy + c[1] + h[1], c[2] + h[2]),
                "Limo", "solid")
        return a

    got = VH.limo()                                         # a downloaded model, else Epic's concept car
    if got is not None:
        mesh, k, turn, off, stand_in = got
        body = spawn(unreal.StaticMeshActor, (cx + off[0], cy + off[1], off[2]), (0, turn, 0), "Limo_Body", F,
                     (k, k, k))
        body.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE)
        body.static_mesh_component.set_static_mesh(mesh)
        body.static_mesh_component.set_collision_profile_name("NoCollision")
        if stand_in:
            G._paint_car(body, mat("MIC1_Limo_Paint"))
        if root is not None:
            attach(body, root)
        part("cube", (0, 0, 72), (660, 200, 62), "MIC1_Limo_Paint", collide=True).set_actor_hidden_in_game(True)
    else:
        part("cube", (0, 0, 72), (660, 200, 62), "MIC1_Limo_Paint", collide=True)
        part("cube", (-20, 0, 128), (430, 188, 50), "MIC1_Glass_Car")
        part("cube", (-20, 0, 156), (420, 184, 6), "MIC1_Limo_Paint")
        part("cube", (0, 0, 44), (640, 196, 10), "MIC1_Chrome")
        for (wx, wy) in ((230, 96), (230, -96), (-240, 96), (-240, -96)):
            part("cylinder", (wx, wy, 38), (76, 76, 26), "MIC1_Tire", rot=(0, 0, 90))
        for wy in (62, -62):
            part("cube", (331, wy, 82), (4, 40, 10), "MIC1_E_Headlight")
            part("cube", (-331, wy, 86), (4, 34, 12), "MIC1_E_Taillight")
    for wy in (62, -62):
        hl = light("spot", "Limo_Headlight_%d" % (0 if wy > 0 else 1), (cx + 340, cy + wy, 82),
                   S.CH1_HEADLIGHT_CD, target=(cx + 2400, cy + wy * 3, 0), kelvin_temp=6000, inner=12, outer=28,
                   radius=4000, volumetric=0.15, folder=F)
        if hl is not None and root is not None:
            _movable(hl)
            attach(hl, root)
    tail = light("point", "Limo_Tail", (cx - 345, cy, 85), 120.0, kelvin_temp=1800, radius=500, folder=F)
    if tail is not None and root is not None:
        _movable(tail)
        attach(tail, root)
    # soft film lights that travel with the car, so its bodywork reads between the streetlamps
    for name, off, cd, k in (("Limo_Key", (150, -420, 300), 450.0, 6500), ("Limo_Rim", (-420, 330, 260), 600.0, 3200)):
        fill = light("point", name, (cx + off[0], cy + off[1], off[2]), cd, kelvin_temp=k, radius=1100, volumetric=0.0,
                     source_radius=60.0, folder=F)
        if fill is not None and root is not None:
            _movable(fill)
            attach(fill, root)
    ACTORS["limo"] = (cx, cy, yaw)


# =========================================================================== Lakeshore Drive (the ride, C00)
def build_shore_drive():
    """The road the limo takes home: east along the seawall (the lake and the city on the left), the
    neighbours' houses on the right, a turn south at the property and the road in. Seen only in the ride,
    so it is all instanced, collision-free dressing apart from the asphalt."""
    rng = random.Random(S.CH1_SEED + 7)
    x_far, x_turn = -31000.0, -2500.0

    def deco(mn, mx, m, shadows=True):                     # records the box for the ride's camera check
        BK.box(mn, mx, m, shadows=shadows)
        if mx[2] > 5:
            DRESS.append((tuple(mn), tuple(mx), m))

    def cyl(base, dia, h, m):
        BK.add("cylinder", (base[0], base[1], base[2] + h / 2.0), (dia / 100.0, dia / 100.0, h / 100.0), m,
               shadows=True)
        r = dia / 2.0
        DRESS.append(((base[0] - r, base[1] - r, base[2]), (base[0] + r, base[1] + r, base[2] + h), m))

    def ball(c, d, m):
        BK.add("sphere", c, (d[0] / 100.0, d[1] / 100.0, d[2] / 100.0), m, shadows=True)
        h = [v * 0.35 for v in d]                          # the solid core of a foliage mass
        DRESS.append(((c[0] - h[0], c[1] - h[1], c[2] - h[2]), (c[0] + h[0], c[1] + h[1], c[2] + h[2]), m))

    # the lawn under the neighbours (build_grounds' lawn stops at x -9000): ground all the way to the far end
    BK.box((x_far - 1000, -2400, -4), (-9000, 2560, 0), "MIC1_Grass_Wet", shadows=False)
    for r in ((x_far, 1900, x_turn, 2400), (-3700, -1250, x_turn, 1900), (-4300, 1500, -3700, 1900)):
        deco((r[0], r[1], -2), (r[2], r[3], 1), "MIC1_Asphalt_Drive", shadows=False)  # the drive, the turn in, the corner
        ROADS.append(r)
    deco((x_far, 2400, 0), (-3700, 2460, 70), "MIC1_Stone_Terrace")                        # seawall
    deco((x_far, 1860, 0), (-4300, 1900, 14), "MIC1_Stone_Plinth", shadows=False)          # kerb
    # sodium streetlights on the land side; real lights only on every other pole
    n = 0
    for i, x in enumerate(range(int(x_far) + 1000, -4300, 2400)):
        cyl((x, 1840, 0), 18, 720, "MIC1_Steel_Black")
        deco((x - 10, 1840, 700), (x + 10, 1990, 712), "MIC1_Steel_Black")
        deco((x - 22, 1960, 690), (x + 22, 2000, 702), "MIC1_E_Bollard", shadows=False)
        light("point", "Shore_Lamp_%02d" % n, (x, 1980, 660), S.CH1_SHORE_LAMP_CD, kelvin_temp=2100,
              radius=1700, volumetric=0.3, folder=F0 + "/Shore")
        n += 1
    # the neighbours: low modern villas behind walls, a few windows lit, trees between
    for k, x in enumerate(range(-25500, -5000, 3700)):
        x = x + rng.uniform(-500, 500)
        w, d, h = rng.uniform(1700, 2500), rng.uniform(800, 1100), rng.uniform(560, 760)
        y0 = rng.uniform(150, 350)
        deco((x - w / 2, y0, 0), (x + w / 2, y0 + d, h), "MIC1_Plaster_White")
        deco((x - w / 2 - 60, y0 - 40, h), (x + w / 2 + 60, y0 + d + 60, h + 24), "MIC1_Steel_Black")
        for j in range(int(w // 420)):
            if rng.random() < 0.45:
                wx = x - w / 2 + 160 + j * 420
                deco((wx, y0 + d, 150), (wx + 260, y0 + d + 6, h - 140), "MIC1_E_Strip", shadows=False)
        deco((x - w / 2 - 300, 1480, 0), (x + w / 2 + 300, 1520, 160), "MIC1_Stone_Plinth")   # boundary wall
        for gx in (x - 220, x + 220):
            deco((gx - 30, 1470, 0), (gx + 30, 1530, 220), "MIC1_Stone_Terrace")              # gate piers
            deco((gx - 14, 1530, 205), (gx + 14, 1542, 225), "MIC1_E_Sconce", shadows=False)
        for (tx, ty) in ((x - w / 2 - 700, 1200), (x + w / 2 + 650, 1050)):
            sc = rng.uniform(0.8, 1.25)
            crown = [(tx + rng.uniform(-80, 80) * sc, ty + rng.uniform(-80, 80) * sc, (480 + j * 150) * sc)
                     for j in range(3)]
            if DR.place("tree", (tx, ty, 0.0), 500.0 * sc, yaw=sc * 997.0 % 360.0, folder=F0 + "/Shore"):
                DRESS.append(((tx - 130 * sc, ty - 130 * sc, 260 * sc), (tx + 130 * sc, ty + 130 * sc, 470 * sc),
                              "MIC1_Leaf"))
                continue
            cyl((tx, ty, 0), 40 * sc, 480 * sc, "MIC1_Wood_Deck")
            for c in crown:
                ball(c, (380 * sc, 380 * sc, 320 * sc), "MIC1_Leaf")
    ACTORS["shore_lamps"] = n


# =========================================================================== cast
def build_people():
    people = G.People()
    ROBBERS.clear()
    for name, outfit in (("Robber1", "MIC1_Cloth_Robber"), ("Robber2", "MIC1_Cloth_Robber2")):
        x, y, z, yaw = CB.ROBBER_START[name]
        a = people.place((x, y, z), yaw, False, outfit, "C1_" + name, F0 + "/Cast")
        if a is None:
            continue
        try:
            a.root_component.set_mobility(unreal.ComponentMobility.MOVABLE)
            a.set_actor_enable_collision(False)
        except Exception:
            pass
        _tags(a, ["C1", "C1.Robber", "C1.Robber." + name])
        real = PR.walk_clip("C1_" + name)                   # a real man's own walk cycle, else the mannequin's
        RV._play(a, real or RV._find_walk(), 0.85)
        ROBBERS[name] = a
        # the torch: a shadow-casting spot carried at chest height, aimed where he faces
        fx, fy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        t = light("spot", "Torch_" + name, (x + fx * 30, y + fy * 30, z + 135), S.CH1_FLASHLIGHT_CD,
                  target=(x + fx * 700, y + fy * 700, z + 20), kelvin_temp=5600, inner=9, outer=22,
                  radius=float(S.CH1_SIGHT_RANGE) * 1.4, shadows=bool(S.CH1_FLASHLIGHT_SHADOWS), volumetric=1.6,
                  tags=["C1.Torch", "C1.Torch." + name], folder=F0 + "/Cast")
        try:
            t.root_component.set_mobility(unreal.ComponentMobility.MOVABLE)
        except Exception:
            pass
        attach(t, a)
        ACTORS["torch_" + name] = t
    # the cinematic Isabella (the PIE director hides her: in play, Isabella is you)
    x, y, z, yaw = CB.MARKS["IsabellaCine"]
    a = people.place((x, y, z), yaw, True, "MI_Gown_Red", "CINE_Isabella", F0 + "/Cinematic")
    if a is not None:
        _tags(a, ["C1", "C1.Cine"])
        ACTORS["cine_isabella"] = a
    # the shattered patio door (saved hidden in game; the director swaps it in for the intact glass)
    px0, px1 = CB.PATIO_DOOR
    shards = []
    for i in range(70):
        sx, sy = _rng.uniform(px0, px1), CB.HOUSE[3] - _rng.uniform(10, 420)
        shards.append(((sx, sy, FL + 0.6), (_rng.uniform(0.03, 0.14), _rng.uniform(0.03, 0.12), 0.006),
                       (0, _rng.uniform(0, 180), 0)))
    holder = instanced("cube", shards, mat("MIC1_Shard"), label="C1_PatioShards", folder=F0 + "/Gameplay",
                       movable=True, shadows=False)
    if holder is not None:
        _tags(holder, ["C1", "C1.Shards"])
        try:
            holder.set_actor_hidden_in_game(True)
        except Exception:
            pass
    # her shoe by the front door, seen only when Rivers comes home (C08); the heel she fought back with
    shoe = CM.get("MIC1_Shoe_Red") or G.M.get("MI_Gown_Red")
    parts = []
    for c, size, rot in (((70, 210, FL + 3), (24, 8, 6), (0, 28, 0)), ((79, 214, FL + 7), (6, 6, 8), (0, 28, 0))):
        a = spawn_mesh("cube", c, (size[0] / 100.0, size[1] / 100.0, size[2] / 100.0), shoe, rot=rot,
                       folder=F0 + "/Gameplay", shadows=True, collision=False)
        if a is not None:
            _tags(a, ["C1", "C1.Shoe"])
            try:
                a.set_actor_hidden_in_game(True)
            except Exception:
                pass
            parts.append(a)
    ACTORS["shoe"] = parts
    ACTORS["shards"] = holder


# =========================================================================== gameplay
def _trigger(tid, kind, c, size, beat, text, extra):
    a = spawn(unreal.TriggerBox, c, (0, 0, 0), tid, F0 + "/Gameplay/Triggers")
    comp = component(a, unreal.BoxComponent)
    try:
        comp.set_box_extent(V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), True)
    except Exception:
        set_prop(comp, "box_extent", V(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0), quiet=True)
    tags = ["C1", "C1.Trigger", "C1.Id.%s" % tid, "C1.Kind.%s" % kind]
    if beat:
        tags.append("C1.Beat.%s" % beat)
    _tags(a, tags)
    TRIGGERS[tid] = a
    return a


def build_gameplay():
    F = F0 + "/Gameplay"
    x, y, z, yaw = CB.MARKS["LimoDoor"]
    ps = spawn(unreal.PlayerStart, (x, y, z + CB.CAPSULE_Z), (0, yaw, 0), "PlayerStart_Ch1", F)
    _tags(ps, ["C1", "C1.PlayerStart"])
    ACTORS["player_start"] = ps
    for tid, (kind, c, size, beat, text, extra) in CB.TRIGGERS.items():
        if c[2] < -1000:        # data-only beats (timer / hide_any) need no volume
            continue
        _trigger(tid, kind, c, size, beat, text, extra)
    for b in CB.BEATS:
        x, y, z, yaw = b["checkpoint"]
        tp = spawn(unreal.TargetPoint, (x, y, z + CB.CAPSULE_Z), (0, yaw, 0), "CHECKPOINT_%s" % b["id"],
                   F + "/Checkpoints")
        _tags(tp, ["C1", "C1.Checkpoint", "C1.Checkpoint.%s" % b["id"]])
    # soft bounds: the forecourt, the lawn edges and the terrace edge above the lake
    for i, (mn, mx) in enumerate((((-1700, -1600, -50), (1700, -1560, 900)), ((-1700, 2540, -50), (1700, 2580, 900)),
                                  ((-1740, -1600, -50), (-1700, 2580, 900)), ((1700, -1600, -50), (1740, 2580, 900)))):
        w = box_from_min_max(mn, mx, None, label="C1_InvisibleWall_%d" % i, folder=F, shadows=False)
        try:
            w.set_actor_hidden_in_game(True)
            w.static_mesh_component.set_visibility(False, False)
        except Exception:
            pass
        reg(mn, mx, "C1_InvisibleWall_%d" % i, "bounds")
    gm_path = find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - chapter 1 uses the default GameMode (fly-cam pawn)")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        ws = editor_world().get_world_settings()
        set_prop(ws, "default_game_mode", gm)
        set_prop(ws, "kill_z", -1500.0, quiet=True)
        log("chapter 1 GameMode override: " + gm_path)
    except Exception as exc:
        warn("chapter 1 game mode override: %s" % exc)


def export_layout():
    data = {"solids": [[list(a), list(b), l, k] for (a, b, l, k) in SOLIDS], "triggers": sorted(TRIGGERS),
            "lights": [[l, cd] for (_a, l, cd) in LIGHTS]}
    try:
        import json
        import os
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        p = os.path.join(saved, "ECHO_ch1_layout.json")
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        log("chapter 1 layout -> %s" % p)
    except Exception as exc:
        warn("chapter 1 layout export: %s" % exc)
    return data


# =========================================================================== entry
def _reset():
    del SOLIDS[:]
    del LIGHTS[:]
    del ROADS[:]
    del DRESS[:]
    TRIGGERS.clear()
    ROBBERS.clear()
    ACTORS.clear()
    GRADES.clear()
    BK.items.clear()
    _rng.seed(S.CH1_SEED)


def build():
    _reset()
    with step("open/create chapter 1 level", critical=True):
        open_or_create_level()
    with step("chapter 1: storm sky, moon, lightning, fog"):
        build_environment()
    with step("chapter 1: grade + danger/fade volumes"):
        build_post_process()
    with step("chapter 1: grounds, lake, skyline"):
        build_grounds()
    with step("chapter 1: the lake house"):
        build_house()
    with step("chapter 1: interiors"):
        build_interior()
    with step("chapter 1: the limo"):
        build_limo()
    with step("chapter 1: Lakeshore Drive (the ride home)"):
        build_shore_drive()
    with step("chapter 1: flush instanced dressing"):
        BK.flush()
    with step("chapter 1: cast (robbers + torches, cinematic Isabella, the shattered door)"):
        build_people()
    with step("chapter 1: gameplay (PlayerStart, triggers, checkpoints, bounds, game mode)"):
        build_gameplay()
    export_layout()
    log("chapter 1: %d solids, %d lights, %d triggers, robbers %s" % (len(SOLIDS), len(LIGHTS), len(TRIGGERS),
                                                                    sorted(ROBBERS)))
    with step("save chapter 1 level"):
        G.save_level()
    return ACTORS
