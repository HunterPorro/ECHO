"""LS_Ch1_Arrival (24 fps, 408 frames = 17 s, the MRQ render target) - chapter 1's establishing shots:
    S1 drive    0-144  low on the wet forecourt beside the limo's rear wheel, the house glowing behind the
                       rain haze; a slow push as the headlights wash the steps (where the player goes)
    S2 lake   144-288  from the lakeside terrace, looking back through the glass wall into the dark great
                       room; lightning strikes twice (f190, f236) and the whole house flashes white-blue
    S3 foyer  288-408  inside: Isabella under the foyer pendant, a slow push in at 85 mm, the dark great
                       room behind her
Lightning is keyed on the Lightning directional (the same light the PIE director flashes).
"""
import unreal

from . import ch1_beats as CB
from . import chapter1 as C
from . import sequence as SQ
from . import settings as S
from .util import component, log, save_asset, set_prop, spawn, step, warn

INFO = {"cameras": 0, "lightning_keys": 0}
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


def _lightning(seq, end):
    lt = C.ACTORS.get("lightning")
    if lt is None:
        warn("ch1 sequence: no Lightning light in this session")
        return
    keys = [(0, 0.0)]
    for strike in (190, 236):
        for df, k in ((0, 0.0), (1, 1.0), (2, 0.15), (4, 0.85), (6, 0.25), (10, 0.08), (18, 0.0)):
            keys.append((strike + df, S.CH1_LIGHTNING_LUX * k))
    keys.append((end, 0.0))
    _float(seq, lt, unreal.DirectionalLightComponent, "Intensity", keys, end, interp="LINEAR")
    INFO["lightning_keys"] = len(keys)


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
          [(120, 80, fl + 150), (80, 140, fl + 152), (50, 190, fl + 154)],
          [(0, 420, fl + 150), (0, 420, fl + 152), (0, 420, fl + 154)], (75.0, 85.0), 1.8, ease=0.7,
          focus=[(sh["foyer"][0], 360.0), (sh["foyer"][1], 240.0)], ev=S.CH1_LOOK["cam_ev"] - 0.3)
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


def build(actors=None):
    with step("chapter 1: LS_Ch1_Arrival"):
        return build_arrival()
