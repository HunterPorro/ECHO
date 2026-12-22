"""LS_Ch1_Arrival (24 fps, 408 frames = 17 s, the MRQ render target) - chapter 1's establishing shots:
    S1 drive    0-144  low on the wet forecourt beside the limo's rear wheel, the house glowing behind the
                       rain haze; a slow push as the headlights wash the steps (where the player goes)
    S2 lake   144-288  from the lakeside terrace, looking back through the glass wall into the dark great
                       room; lightning strikes twice (f190, f236) and the whole house flashes white-blue
    S3 foyer  288-408  inside: Isabella under the foyer pendant, a slow push in at 85 mm, the dark great
                       room behind her
Lightning is keyed on the Lightning directional (the same light the PIE director flashes).

LS_Ch1_Ride (864 frames = 36 s, -Target Ch1Ride, and the first thing Play shows: beat C00) - the ride home.
The limo (Limo_Pivot, tag C1.Limo) is keyed along ch1_beats.RIDE and ends parked where the level built it.
    S1 seawall     0-168  on the seawall, headlights far down Lakeshore Drive, the city across the water
    S2 window    168-408  from the back seat: the lake and the skyline sliding past the window
    S3 alongside 408-552  tracking from the land side, the limo against the lake and the towers
    S4 junction  552-696  under the trees at the turn: it comes down off the drive and swings past
    S5 arrival   696-864  from the front steps: it rolls up the forecourt and stops at the door
"""
import math

import unreal

from . import ch1_beats as CB
from . import chapter1 as C
from . import sequence as SQ
from . import settings as S
from .util import component, log, save_asset, set_prop, spawn, step, warn

INFO = {"cameras": 0, "lightning_keys": 0, "ride_cameras": 0, "ride_limo_keys": 0}
CAM_PATHS = {}


def _camera_grade(cam, ev):
    try:
        cc = cam.get_cine_camera_component()
        s = cc.get_editor_property("post_process_settings")
        g = dict(C.GRADES.get("base", {}))
        g["auto_exposure_min_brightness"] = float(ev)
        g["auto_exposure_max_brightness"] = float(ev)
        for k, v in g.items():
            try:
                s.set_editor_property(k, v)
                s.set_editor_property("override_" + k, True)
            except Exception:
                pass
        cc.set_editor_property("post_process_settings", s)
        cc.set_editor_property("post_process_blend_weight", 1.0)
    except Exception as exc:
        warn("ch1 camera grade: %s" % exc)


def _float(seq, actor, comp_cls, prop, keys, end, binding=None, path=None, interp="AUTO"):
    try:
        ab = binding or seq.add_possessable(actor)
        cb = SQ.bind_component(seq, ab, component(actor, comp_cls))
        SQ.add_float_property(seq, cb, prop, path or prop, 0, end + 1, keys, interp=interp)
        return ab
    except Exception as exc:
        warn("ch1 float track %s: %s" % (prop, exc))
        return binding


def _shot(seq, cut, label, frames, locs, targets, focal, fstop, ease=0.6, focus=None, ev=None):
    s0, s1 = frames
    keys = SQ.sample_move(s0, s1, locs, targets, ease=ease, every=2)
    cam = SQ.make_camera(label, keys[0][1], targets[0], focal[0], fstop, None)
    b = seq.add_possessable(cam)
    SQ.add_transform(seq, b, s0, s1 + 1, keys)
    CAM_PATHS[label] = [(k[0], k[1]) for k in keys]
    _float(seq, cam, unreal.CineCameraComponent, "CurrentFocalLength", [(s0, focal[0]), (s1, focal[1])], s1, binding=b)
    if focus:
        _float(seq, cam, unreal.CineCameraComponent, "ManualFocusDistance", focus, s1, binding=b,
               path="FocusSettings.ManualFocusDistance")
    sec = cut.add_section()
    sec.set_range(int(s0), int(s1))
    sec.set_camera_binding_id(SQ._binding_id(seq, b))
    _camera_grade(cam, ev if ev is not None else S.CH1_LOOK["cam_ev"])
    C._tags(cam, ["C1", "C1.Camera"])
    INFO["cameras"] += 1
    return cam


def _lightning(seq, end, strikes=(190, 236), info_key="lightning_keys"):
    lt = C.ACTORS.get("lightning")
    if lt is None:
        warn("ch1 sequence: no Lightning light in this session")
        return
    keys = [(0, 0.0)]
    for strike in strikes:
        for df, k in ((0, 0.0), (1, 1.0), (2, 0.15), (4, 0.85), (6, 0.25), (10, 0.08), (18, 0.0)):
            keys.append((strike + df, S.CH1_LIGHTNING_LUX * k))
    keys.append((end, 0.0))
    _float(seq, lt, unreal.DirectionalLightComponent, "Intensity", keys, end, interp="LINEAR")
    INFO[info_key] = len(keys)


def build_arrival():
    end = int(S.CH1_FLY_FRAMES)
    sh = S.CH1_FLY_SHOTS
    CAM_PATHS.clear()
    INFO["cameras"] = 0
    seq = SQ._new_sequence(S.CH1_SEQ_NAME)
    SQ._setup_range(seq, end)
    cut = SQ._add_track(seq, unreal.MovieSceneCameraCutTrack)
    lx, ly, _ = C.ACTORS.get("limo", (150.0, -880.0, 0.0))
    fl = CB.FLOOR
    _shot(seq, cut, "CAM_C1_S1_Drive", sh["drive"],
          [(lx - 420, ly - 260, 32), (lx - 380, ly - 180, 40), (lx - 330, ly - 110, 52)],
          [(0, 120, fl + 180), (0, 60, fl + 170), (0, -40, fl + 150)], (24.0, 28.0), 2.2, ease=0.5,
          focus=[(sh["drive"][0], 1100.0), (sh["drive"][1], 950.0)])
    _shot(seq, cut, "CAM_C1_S2_Lake", sh["lake"],
          [(-500, 2450, fl + 120), (-250, 2380, fl + 140), (0, 2300, fl + 165)],
          [(200, 900, fl + 140), (300, 900, fl + 150), (400, 950, fl + 150)], (28.0, 32.0), 2.8, ease=0.6)
    _shot(seq, cut, "CAM_C1_S3_Foyer", sh["foyer"],
          [(30, 90, fl + 150), (24, 140, fl + 152), (20, 190, fl + 154)],
          [(0, 420, fl + 150), (0, 420, fl + 152), (0, 420, fl + 154)], (75.0, 85.0), 1.8, ease=0.7,
          focus=[(sh["foyer"][0], 360.0), (sh["foyer"][1], 240.0)], ev=S.CH1_LOOK["cam_ev"] + 2.0)
    _lightning(seq, end)
    save_asset(seq)
    lsa = spawn(unreal.LevelSequenceActor, (0, 0, 260), (0, 0, 0), "LSA_Ch1_Arrival", "Ch1/Cinematics")
    try:
        lsa.set_sequence(seq)
    except Exception:
        set_prop(lsa, "level_sequence_asset", seq)
    try:
        ps = lsa.get_editor_property("playback_settings")
        ps.set_editor_property("auto_play", False)
        lsa.set_editor_property("playback_settings", ps)
    except Exception as exc:
        warn("LSA_Ch1_Arrival playback settings: %s" % exc)
    C._tags(lsa, ["C1", "C1.Arrival"])
    log("chapter 1 arrival: %d cameras, %d lightning keys, %d frames" % (INFO["cameras"], INFO["lightning_keys"], end))
    return seq


# =========================================================================== the ride home (C00)
def _rel(f, off, z=0.0):
    """A point fixed to the limo at ride frame f: off = (forward, left, up) in cm."""
    x, y, yaw = CB.limo_at(f)
    c, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return (x + off[0] * c - off[1] * s_, y + off[0] * s_ + off[1] * c, off[2] + z)


def _follow(seq, cut, label, frames, loc_fn, tgt_fn, focal, fstop, every=2, focus=None):
    """A camera whose every key is computed (it rides with, or tracks, the moving limo)."""
    s0, s1 = frames
    keys = []
    for f in list(range(int(s0), int(s1), int(every))) + [int(s1)]:
        loc, tgt = loc_fn(f), tgt_fn(f)
        keys.append((f, loc, SQ.look_rot(loc, tgt), None))
    cam = SQ.make_camera(label, keys[0][1], tgt_fn(s0), focal[0], fstop, None)
    b = seq.add_possessable(cam)
    SQ.add_transform(seq, b, s0, s1 + 1, keys)
    CAM_PATHS[label] = [(k[0], k[1]) for k in keys]
    _float(seq, cam, unreal.CineCameraComponent, "CurrentFocalLength", [(s0, focal[0]), (s1, focal[1])], s1, binding=b)
    if focus:
        _float(seq, cam, unreal.CineCameraComponent, "ManualFocusDistance", focus, s1, binding=b,
               path="FocusSettings.ManualFocusDistance")
    sec = cut.add_section()
    sec.set_range(int(s0), int(s1))
    sec.set_camera_binding_id(SQ._binding_id(seq, b))
    _camera_grade(cam, S.CH1_LOOK["ride_ev"])
    C._tags(cam, ["C1", "C1.Camera", "C1.RideCamera"])
    INFO["ride_cameras"] += 1
    return cam


def _lerp3(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def build_ride():
    end = int(S.CH1_RIDE_FRAMES)
    sh = S.CH1_RIDE_SHOTS
    INFO["ride_cameras"] = 0
    for k in [k for k in CAM_PATHS if k.startswith("CAM_C1_R")]:
        del CAM_PATHS[k]
    seq = SQ._new_sequence(S.CH1_RIDE_SEQ_NAME)
    SQ._setup_range(seq, end)
    cut = SQ._add_track(seq, unreal.MovieSceneCameraCutTrack)
    # the limo itself
    root = C.ACTORS.get("limo_pivot")
    if root is None:
        warn("ch1 ride: no Limo_Pivot in this session - the ride cameras will film an empty road")
    else:
        try:
            b = seq.add_possessable(root)
            keys = []
            for f in list(range(0, end, 4)) + [end]:
                x, y, yaw = CB.limo_at(f)
                keys.append((f, (x, y, 0.0), (0.0, yaw, 0.0), None))
            SQ.add_transform(seq, b, 0, end + 1, keys)
            INFO["ride_limo_keys"] = len(keys)
        except Exception as exc:
            warn("ch1 ride: limo track: %s" % exc)
    s0, s1 = sh["seawall"]
    _follow(seq, cut, "CAM_C1_R1_Seawall", sh["seawall"],
            lambda f: _lerp3((-19000.0, 2470.0, 110.0), (-18960.0, 2468.0, 116.0), (f - s0) / float(s1 - s0)),
            lambda f: _rel(f, (120.0, 0.0, 90.0)), (35.0, 50.0), 2.8, every=4)
    _follow(seq, cut, "CAM_C1_R2_Window", sh["window"],
            lambda f: _rel(f, (-80.0, 20.0, 118.0)),
            lambda f: _rel(f, (260.0, 1000.0, 150.0)), (24.0, 24.0), 2.0,
            focus=[(sh["window"][0], 2500.0), (sh["window"][1], 2500.0)])
    a0, a1 = sh["alongside"]
    _follow(seq, cut, "CAM_C1_R3_Alongside", sh["alongside"],
            lambda f: _rel(f, _lerp3((650.0, -480.0, 150.0), (250.0, -520.0, 130.0), (f - a0) / float(a1 - a0))),
            lambda f: _rel(f, (0.0, 0.0, 90.0)), (32.0, 40.0), 2.2)
    j0, j1 = sh["junction"]
    _follow(seq, cut, "CAM_C1_R4_Junction", sh["junction"],
            lambda f: _lerp3((-2200.0, -150.0, 150.0), (-2150.0, -180.0, 140.0), (f - j0) / float(j1 - j0)),
            lambda f: _rel(max(f, j0 + 60), (0.0, 0.0, 90.0)), (40.0, 30.0), 2.4, every=2)
    r0, r1 = sh["arrival"]
    _follow(seq, cut, "CAM_C1_R5_Arrival", sh["arrival"],
            lambda f: _lerp3((560.0, -430.0, 150.0), (520.0, -400.0, 145.0), (f - r0) / float(r1 - r0)),
            lambda f: _rel(f, (60.0, 0.0, 100.0)), (35.0, 45.0), 2.4)
    _lightning(seq, end, strikes=(120, 470, 650), info_key="ride_lightning_keys")
    save_asset(seq)
    lsa = spawn(unreal.LevelSequenceActor, (0, 0, 300), (0, 0, 0), "LSA_Ch1_Ride", "Ch1/Cinematics")
    try:
        lsa.set_sequence(seq)
    except Exception:
        set_prop(lsa, "level_sequence_asset", seq)
    try:
        ps = lsa.get_editor_property("playback_settings")
        ps.set_editor_property("auto_play", False)
        lsa.set_editor_property("playback_settings", ps)
    except Exception as exc:
        warn("LSA_Ch1_Ride playback settings: %s" % exc)
    C._tags(lsa, ["C1", "C1.Ride"])
    log("chapter 1 ride: %d cameras, %d limo keys, %d frames" % (INFO["ride_cameras"], INFO["ride_limo_keys"], end))
    return seq


def build(actors=None):
    with step("chapter 1: LS_Ch1_Arrival"):
        build_arrival()
    with step("chapter 1: LS_Ch1_Ride (the ride home)"):
        return build_ride()
