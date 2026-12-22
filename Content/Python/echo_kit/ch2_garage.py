"""Builds L_Ch2_Garage: Rivers' garage at night, three weeks after the break-in (Chapter 2 'Rain').

A concrete box with a roll-up door (rain behind it), his car under a work light, a walnut workbench with
the TV and a laptop, and the investigation board on the east wall: cork, six cards (TextRender on white
card stock), red string that appears as you make each link. Layout and clues are data in ch2_beats.py.
Materials reuse the chapter 1 instances (MIC1_*), so the scan pass ('real') upgrades this room too.
Every actor is tagged ECHO_GEN (rebuilds are idempotent) and the gameplay pieces carry G2.* tags for the
director (ch2_runtime.py).
"""
import math

import unreal

from . import ch1_materials as CM
from . import ch2_beats as GB
from . import gala as G
from . import settings as S
from .util import (V4, box_from_min_max, clear_generated_actors, component, editor_world, find_asset_by_name,
                   level_sub, log, set_prop, spawn, spawn_mesh, step, warn)

ACTORS = {}
SOLIDS = []                            # (mn, mx, label) collidable boxes (offline checks)
STRINGS = {}                           # deduction index -> string actor
CARDS = {}                             # card id -> card actor
F0 = "Ch2"
X0, X1, Y0, Y1 = GB.GARAGE
H, WT = GB.HEIGHT, GB.WALL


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


def box(mn, mx, m, label=None, folder="Room", collision=True, shadows=True):
    a = box_from_min_max(mn, mx, mat(m) if isinstance(m, str) else m, label=label, folder=F0 + "/" + folder,
                         collision=collision, shadows=shadows)
    if collision:
        SOLIDS.append((tuple(mn), tuple(mx), label or m))
    return a


def light(kind, label, loc, cd, kelvin_temp=3200, radius=900.0, target=None, inner=20, outer=45, shadows=False):
    if kind == "spot":
        return G.spot(label, loc, target or (loc[0], loc[1], 0), float(cd), kelvin_temp=kelvin_temp, inner=inner,
                      outer=outer, shadows=shadows, volumetric=0.2, radius=radius, folder=F0 + "/Lights")
    return G.point(label, loc, float(cd), kelvin_temp=kelvin_temp, radius=radius, shadows=shadows, volumetric=0.2,
                   source_radius=8.0, folder=F0 + "/Lights")


def text(s, loc, size, color, label, yaw=180.0, folder="Board"):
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
            warn("ch2 text %s: %s" % (label, exc))
        set_prop(c, "cast_shadow", False, quiet=True)
    return a


# =========================================================================== level
def open_or_create_level():
    path = S.CH2_MAP_PATH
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


def build_room():
    box((X0 - WT, Y0 - WT, -20), (X1 + WT, Y1 + WT, 0), "MIC1_Concrete_Polished", "Floor")
    box((X0 - WT, Y0 - WT, H), (X1 + WT, Y1 + WT, H + 20), "MIC1_Plaster_Ceiling", "Ceiling")
    box((X0 - WT, Y0 - WT, 0), (X1 + WT, Y0, H), "MIC1_Plaster_White", "Wall_S")
    box((X0 - WT, Y1, 0), (X1 + WT, Y1 + WT, H), "MIC1_Plaster_White", "Wall_N")
    box((X1, Y0, 0), (X1 + WT, Y1, H), "MIC1_Plaster_White", "Wall_E")
    # west wall: the roll-up door (closed, ribbed steel), rain light leaking under it
    box((X0 - WT, Y0, 0), (X0, Y1, H), "MIC1_Steel_Black", "Wall_W_Door")
    for i in range(12):
        z = 20 + i * 24
        box((X0 + 1, 60, z), (X0 + 4, Y1 - 60, z + 3), "MIC1_Chrome", folder="Door", collision=False, shadows=False)
    box((X0 + 1, 60, 0), (X0 + 3, Y1 - 60, 3), "MIC1_E_Strip", "Door_RainLight", collision=False, shadows=False)
    light("point", "Door_Leak", (X0 + 40, Y1 / 2, 10), 40.0, kelvin_temp=7000, radius=500)
    # oil stain under the car, tyre marks: a slightly darker, glossier rectangle
    box((GB.CAR[0] + 60, GB.CAR[2] + 20, 0), (GB.CAR[1] - 60, GB.CAR[3] - 20, 0.6), "MIC1_Asphalt_Drive",
        "OilStain", collision=False, shadows=False)
    # overhead fluorescent tubes (one dead), the work light on the car
    for i, (x, on) in enumerate(((300, True), (620, False))):
        box((x - 60, Y1 / 2 - 4, H - 14), (x + 60, Y1 / 2 + 4, H - 6), "MIC1_E_Strip" if on else "MIC1_Steel_Black",
            "Tube_%d" % i, collision=False, shadows=False)
        if on:
            light("point", "Tube_Light_%d" % i, (x, Y1 / 2, H - 30), S.CH2_TUBE_CD, kelvin_temp=4600, radius=1100)


def build_car():
    """His own car, parked: blockout body (a real car mesh drops in later, like the Echo)."""
    x0, x1, y0, y1 = GB.CAR
    box((x0, y0, 30), (x1, y1, 95), "MIC1_Limo_Paint", "Car_Body")
    box((x0 + 110, y0 + 8, 95), (x1 - 140, y1 - 8, 140), "MIC1_Glass_Car", "Car_Glass", collision=False)
    box((x0 + 105, y0 + 6, 140), (x1 - 135, y1 - 6, 146), "MIC1_Limo_Paint", "Car_Roof", collision=False)
    for (wx, wy) in ((x0 + 80, y0), (x0 + 80, y1), (x1 - 80, y0), (x1 - 80, y1)):
        spawn_mesh("cylinder", (wx, wy, 34), (0.68, 0.68, 0.24), mat("MIC1_Tire"), rot=(0, 0, 90),
                   folder=F0 + "/Car", collision=False)
    light("spot", "Car_WorkLight", ((x0 + x1) / 2, (y0 + y1) / 2, H - 20), S.CH2_WORK_CD,
          target=((x0 + x1) / 2, (y0 + y1) / 2, 60), kelvin_temp=3000, inner=25, outer=55, radius=700, shadows=True)


def build_bench():
    x0, x1, y0, y1 = GB.BENCH
    box((x0, y0, 85), (x1, y1, 92), "MIC1_Walnut", "Bench_Top")
    for x in (x0 + 10, x1 - 16):
        box((x, y0 + 8, 0), (x + 6, y1 - 8, 85), "MIC1_Steel_Black", "Bench_Leg")
    # pegboard and tools on the wall above
    box((x0, Y1 - 2, 110), (x1, Y1, 220), "MIC1_Wood_Deck", "Pegboard", collision=False)
    for i in range(9):
        x = x0 + 30 + i * 45
        box((x, Y1 - 6, 150 + (i % 3) * 18), (x + 8, Y1 - 2, 200 + (i % 3) * 10), "MIC1_Steel_Black",
            "Tool_%d" % i, collision=False)
    # the TV (dark until the news) and the laptop
    tx, tw = GB.TV
    box((tx - tw / 2, y1 - 30, 92), (tx + tw / 2, y1 - 22, 190), "MIC1_Steel_Black", "TV")
    scr = box((tx - tw / 2 + 6, y1 - 31, 98), (tx + tw / 2 - 6, y1 - 30, 184), "MIC1_E_TV_Standby", "TV_Screen",
              collision=False, shadows=False)
    _tags(scr, ["G2", "G2.TVScreen"])
    news = text("CHANNEL 6  -  BREAKING", (tx, y1 - 32, 150), 9, unreal.Color(r=235, g=235, b=240, a=255),
                "TV_News", yaw=-90.0, folder="Bench")
    _tags(news, ["G2", "G2.News"])
    try:
        news.set_actor_hidden_in_game(True)
    except Exception:
        pass
    tv_glow = light("point", "TV_Glow", (tx, y1 - 80, 140), 0.0, kelvin_temp=8000, radius=500)
    _tags(tv_glow, ["G2", "G2.TVLight"])
    box((x1 - 160, y0 + 20, 92), (x1 - 120, y0 + 50, 94), "MIC1_Steel_Black", "Laptop_Base", collision=False)
    box((x1 - 160, y0 + 48, 94), (x1 - 120, y0 + 50, 120), "MIC1_E_TV_Standby", "Laptop_Screen", collision=False)
    light("point", "Bench_Lamp", (x1 - 80, y0 + 40, 160), S.CH2_LAMP_CD, kelvin_temp=2700, radius=450)


def build_board():
    y0, y1, z0, z1 = GB.BOARD
    bx = GB.BOARD_X
    box((bx - 4, y0, z0), (bx, y1, z1), "MIC1_Wood_Deck", "Board_Cork")
    box((bx - 5, y0 - 6, z0 - 6), (bx - 1, y1 + 6, z0), "MIC1_Steel_Black", "Board_Frame_B", collision=False)
    box((bx - 5, y0 - 6, z1), (bx - 1, y1 + 6, z1 + 6), "MIC1_Steel_Black", "Board_Frame_T", collision=False)
    ink = unreal.Color(r=24, g=24, b=26, a=255)
    for cid, (y, z, title, body) in GB.CARDS.items():
        card = box((bx - 6, y - 62, z - 38), (bx - 4, y + 62, z + 38), "MIC1_Ceramic_White", "Card_" + cid,
                   collision=False, shadows=False)
        _tags(card, ["G2", "G2.Card", "G2.Card." + cid])
        CARDS[cid] = card
        text(title, (bx - 7, y, z + 24), 6.0, ink, "CardTitle_" + cid)
        text(body, (bx - 7, y, z - 6), 5.0, ink, "CardBody_" + cid)
        box((bx - 8, y - 2, z + 34), (bx - 6, y + 2, z + 38), "MIC1_Shoe_Red", "Pin_" + cid, collision=False,
            shadows=False)
    # one red string per deduction, saved hidden; the director shows each as you make the link
    for i, (_q, _opts, _ok, (a, b), _line) in enumerate(GB.DEDUCTIONS):
        ay, az = GB.CARDS[a][0], GB.CARDS[a][1] + 34
        by, bz = GB.CARDS[b][0], GB.CARDS[b][1] + 34
        length = math.hypot(by - ay, bz - az)
        pitch = math.degrees(math.atan2(bz - az, by - ay))
        s = spawn_mesh("cube", (bx - 9, (ay + by) / 2.0, (az + bz) / 2.0), (0.006, length / 100.0, 0.006),
                       mat("MIC1_Shoe_Red"), rot=(0, 0, pitch), label="String_%d" % i, folder=F0 + "/Board",
                       collision=False, shadows=False)
        _tags(s, ["G2", "G2.String", "G2.String.%d" % i])
        try:
            s.set_actor_hidden_in_game(True)
        except Exception:
            pass
        STRINGS[i] = s
    light("spot", "Board_Lamp", (bx - 260, (y0 + y1) / 2, H - 30), S.CH2_BOARD_CD,
          target=(bx, (y0 + y1) / 2, (z0 + z1) / 2), kelvin_temp=3400, inner=28, outer=50, radius=700)


def build_post_process():
    ppv = spawn(unreal.PostProcessVolume, (450, 350, 160), (0, 0, 0), "PPV_Ch2_Garage", F0 + "/Grade")
    set_prop(ppv, "unbound", True)
    s = ppv.get_editor_property("settings")
    grade = {"auto_exposure_method": unreal.AutoExposureMethod.AEM_HISTOGRAM,
             "auto_exposure_min_brightness": -0.6, "auto_exposure_max_brightness": -0.6,
             "dynamic_global_illumination_method": unreal.DynamicGlobalIlluminationMethod.LUMEN,
             "reflection_method": unreal.ReflectionMethod.LUMEN,
             "white_temp": 5600.0, "color_saturation": V4(1.0, 1.0, 1.0, 0.82),
             "color_gain_shadows": V4(0.9, 0.97, 1.08, 1.0), "vignette_intensity": 0.55,
             "film_grain_intensity": 0.25, "bloom_intensity": 0.3}
    bad = []
    for k, v in grade.items():
        try:
            s.set_editor_property(k, v)
            s.set_editor_property("override_" + k, True)
        except Exception:
            bad.append(k)
    ppv.set_editor_property("settings", s)
    if bad:
        warn("ch2 grade skipped %s" % ", ".join(bad))
    ACTORS["ppv"] = ppv
    fade = spawn(unreal.PostProcessVolume, (450, 350, 170), (0, 0, 0), "PPV_Ch2_Fade", F0 + "/Grade")
    set_prop(fade, "unbound", True)
    set_prop(fade, "priority", 5.0, quiet=True)
    set_prop(fade, "blend_weight", 0.0, quiet=True)
    try:
        fs = fade.get_editor_property("settings")
        fs.set_editor_property("color_gain", V4(0.0, 0.0, 0.0, 1.0))
        fs.set_editor_property("override_color_gain", True)
        fade.set_editor_property("settings", fs)
    except Exception as exc:
        warn("ch2 fade volume: %s" % exc)
    _tags(fade, ["G2", "G2.Fade"])
    ACTORS["ppv_fade"] = fade


def build_gameplay():
    x, y, z, yaw = GB.beat("G01")["checkpoint"]
    ps = spawn(unreal.PlayerStart, (x, y, z + GB.CAPSULE_Z), (0, yaw, 0), "PlayerStart_Ch2", F0 + "/Gameplay")
    _tags(ps, ["G2", "G2.PlayerStart"])
    ACTORS["player_start"] = ps
    gm_path = find_asset_by_name("BP_ThirdPersonGameMode")
    if not gm_path:
        warn("BP_ThirdPersonGameMode not found - chapter 2 uses the default GameMode (fly-cam pawn)")
        return
    try:
        gm = unreal.EditorAssetLibrary.load_blueprint_class(gm_path.split(".")[0])
        set_prop(editor_world().get_world_settings(), "default_game_mode", gm)
    except Exception as exc:
        warn("chapter 2 game mode override: %s" % exc)


def _reset():
    ACTORS.clear()
    del SOLIDS[:]
    STRINGS.clear()
    CARDS.clear()


def build():
    _reset()
    with step("open/create chapter 2 level", critical=True):
        open_or_create_level()
    with step("chapter 2: the garage"):
        build_room()
    with step("chapter 2: his car"):
        build_car()
    with step("chapter 2: workbench, TV, laptop"):
        build_bench()
    with step("chapter 2: the investigation board"):
        build_board()
    with step("chapter 2: grade + fade"):
        build_post_process()
    with step("chapter 2: PlayerStart + game mode"):
        build_gameplay()
    log("chapter 2: %d solids, %d cards, %d strings" % (len(SOLIDS), len(CARDS), len(STRINGS)))
    with step("save chapter 2 level"):
        G.save_level()
    return ACTORS
