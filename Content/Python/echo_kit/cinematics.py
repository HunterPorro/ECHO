"""Cinematics — shot lists for the set-piece sequences, as data.

The gala reveal and the Trial 1 shift already exist (sequence.py /
trial1_sequence.py own them — this module references them, it does
not rebuild them).

Each sequence is pure data: shots with frame ranges, camera start/end
positions and targets, focal length, f-stop, move type, focus actor
and the lighting cue the shot needs. The editor builder turns a shot
list into a real LevelSequence with sequence.make_camera /
sequence.add_transform (the same helpers sequence.build_main uses),
plus a camera-cut track. Nothing here renders anything — MRQ presets
for these sequences are a laptop step (render.build_presets only
knows gala / ripple / trial1 targets today; see editor_tools.py).

The five sequences here are NEW, and they are the ones Hunter's
mockups point at (plus the two set-piece boards added later):

    LS_Intro_Funeral     ch. 2, R02 — the rainy funeral (mockup 01)
    LS_Josh_Elevator     ch. 16 — the glass elevator under fire (mockup 05)
    LS_Miami_Finale      ch. 19 + E — Miami High library, ending on
                         black, then the epilogue gala mirror (mockup 06)
    LS_Josh_Convoy       ch. 10 — the Code Red Convoy chase (mockup 04)
    LS_Severed_Line      ch. 11b — the L-train erasure set piece

Shot rules the validator enforces: shots are contiguous from frame 0
(no gaps, no overlaps), every camera and target sits inside the
map's bounds, focal 14-200 mm, f-stop 1.2-16, and the last shot of
the Miami finale ends on black (the final-shot outcome is design-doc
Q1 — UNRESOLVED, Hunter's call, not decided here).
"""
try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

FPS = 24

# Existing sequences — referenced, not rebuilt here.
EXISTING = {
    "LS_Prologue_Unveiling": {"map": "L_Prologue_Gala", "built_by": "sequence.py",
                              "frames": 768, "note": "Gala reveal, 6 shots (settings.GALA_SHOTS)."},
    "LS_Trial1_Shift": {"map": "L_Trial1_Riverside2008", "built_by": "trial1_sequence.py",
                        "frames": 264, "note": "History-edit swap A -> B, 11 s."},
    "LS_Trial1_Flythrough": {"map": "L_Trial1_Riverside2008", "built_by": "trial1_sequence.py",
                             "frames": 480, "note": "Establishing flythrough, 4 shots."},
    "LS_Ripple_Demo": {"map": "L_Riverside_Ripple", "built_by": "ripple.py",
                       "frames": 480, "note": "Ripple tech demo."},
}

# New sequences. A shot is:
#   (label, (f0, f1), cam_start, cam_end, target_start, target_end,
#    focal_mm, fstop, move, focus_actor, lighting_cue)
# cam/target are (x, y, z) in the map's coordinates. move is one of
# static / dolly / crane / arc / handheld.
SEQUENCES = {
    "LS_Intro_Funeral": {
        "map": "L_Intro_Funeral", "chapter": "2", "beat": "R02",
        "mockup": "01-rainy-funeral.png",
        "note": "Rainy funeral, 11:00 AM. Overcast diffuse light, black "
                "umbrellas, white lilies, chapel in fog. No dialogue in "
                "the sequence — the eulogy choices are gameplay (R02).",
        "shots": [
            ("wide", (0, 96), (-1800, -900, 400), (-1200, -600, 300),
             (0, 0, 100), (0, 0, 100), 24, 2.8, "crane", None, "Overcast 1.0"),
            ("procession", (96, 192), (1200, 600, 220), (600, 300, 180),
             (0, 0, 100), (0, 0, 100), 35, 2.8, "dolly", None, "Overcast 1.0"),
            ("casket", (192, 288), (400, -300, 220), (200, -150, 180),
             (0, 0, 80), (0, 0, 80), 50, 1.8, "static", None, "ChapelGlow 1.3"),
            ("rivers", (288, 360), (-400, 300, 220), (-200, 150, 190),
             (0, 0, 160), (0, 0, 160), 50, 2.0, "static", "Rivers", "Overcast 0.8"),
        ]},
    "LS_Josh_Elevator": {
        "map": "L_Josh_Campus", "chapter": "16", "beat": "J16.2",
        "mockup": "05-glass-elevator-shootout.png",
        "note": "Glass elevator under fire, elevator music only. Three "
                "kids low and moving; duck the waves, pick a floor — "
                "Lab 5 only advances (combat.py ElevatorShootout).",
        "shots": [
            ("doors", (0, 72), (1000, -400, 200), (1100, -200, 220),
             (1000, 0, 150), (1000, 0, 150), 35, 2.8, "static", None, "ElevatorGlow 1.0"),
            ("duck", (72, 192), (900, 300, 250), (1100, 200, 200),
             (1000, 0, 120), (1000, 0, 120), 24, 2.8, "handheld", "Josh", "ElevatorGlow 1.6"),
            ("muzzle", (192, 312), (1300, -300, 300), (1200, 100, 250),
             (1000, 0, 150), (1000, 0, 150), 50, 2.0, "static", None, "ElevatorGlow 2.0"),
            ("floor", (312, 408), (1100, 400, 220), (1000, 200, 200),
             (1000, 0, 300), (1000, 0, 300), 35, 2.8, "crane", "Josh", "ElevatorGlow 1.2"),
            ("out", (408, 480), (800, -200, 220), (1000, 0, 200),
             (1500, 0, 150), (1500, 0, 150), 24, 2.8, "dolly", None, "LabGlow 1.0"),
        ]},
    "LS_Miami_Finale": {
        "map": "L_Miami1989", "chapter": "19 + E", "beat": "J19.4",
        "mockup": "06-miami-high-1989.png",
        "note": "Miami High library, slow motion, ending on black. "
                "UNRESOLVED (design-doc Q1): who fires the final shot, "
                "and is young Rivers killed or spared, is Hunter's call. "
                "The last shot is black by design — no outcome is staged.",
        "shots": [
            ("street", (0, 120), (-2000, 1000, 300), (-1200, 600, 250),
             (-1000, -1000, 100), (-1000, -1000, 100), 24, 2.8, "dolly", None, "MiamiSun 1.2"),
            ("hallway", (120, 264), (1500, 800, 250), (2000, 400, 220),
             (2500, -500, 160), (2500, -500, 160), 35, 2.8, "dolly", "Josh", "MiamiSun 1.0"),
            ("library", (264, 408), (2000, -800, 280), (2400, -600, 250),
             (2500, -500, 160), (2500, -500, 160), 50, 2.0, "static", "YoungRivers", "LibraryLamp 0.5"),
            ("slowmo", (408, 552), (2200, -700, 260), (2300, -600, 240),
             (2500, -500, 160), (2500, -500, 160), 85, 2.0, "static", "Josh", "MiamiSun 0.6"),
            ("black", (552, 600), (2300, -600, 240), (2300, -600, 240),
             (2500, -500, 160), (2500, -500, 160), 50, 2.0, "static", None, "MiamiSun 0.0"),
        ]},
    "LS_Josh_Convoy": {
        "map": "L_Josh_Riverside", "chapter": "10", "beat": "J10.1",
        "mockup": "04-death-squad-convoy.png",
        "note": "Code Red Convoy, ch. 10: the armored ambulance down the "
                "convoy road, the ram, the PIT flip in slow motion, the "
                "defib in Rivers' blurry first-person view, the gates.",
        "shots": [
            ("wheel", (0, 96), (0, -1400, 300), (0, -1200, 250),
             (0, -1000, 120), (0, -1000, 120), 35, 2.8, "dolly", "Josh", "ConvoyHeadlights 1.0"),
            ("ram", (96, 192), (200, -1400, 300), (500, -1200, 250),
             (500, -1000, 120), (500, -1000, 120), 50, 2.0, "handheld", None, "ConvoyHeadlights 1.5"),
            ("flip", (192, 288), (500, -1400, 350), (750, -1200, 300),
             (750, -1000, 150), (750, -1000, 150), 35, 2.8, "crane", None, "HelicopterSpot 1.0"),
            ("defib", (288, 384), (1000, -1200, 250), (1000, -1100, 200),
             (1000, -1000, 120), (1000, -1000, 120), 50, 1.8, "static", "Rivers", "HelicopterSpot 1.8"),
            ("gates", (384, 480), (1200, -1400, 300), (1500, -1200, 250),
             (1500, -1000, 120), (1500, -1000, 120), 24, 2.8, "dolly", None, "HelicopterSpot 1.6"),
        ]},
    "LS_Severed_Line": {
        "map": "L_Josh_Riverside", "chapter": "11b", "beat": "J11B.7",
        "mockup": "11b-severed-line.png (no mockup yet — set-piece board)",
        "note": "The Severed Line, ch. 11b: the L train rides while the "
                "track tears ahead of it, Josh climbs outside, walks the "
                "girder under fire, and the station erases behind him.",
        "shots": [
            ("train", (0, 96), (0, -2400, 400), (500, -2400, 350),
             (0, -2000, 200), (500, -2000, 200), 35, 2.8, "dolly", "Josh", "TrainSparks 1.0"),
            ("tear", (96, 192), (500, -2400, 400), (1000, -2400, 350),
             (1000, -2000, 200), (1000, -2000, 200), 50, 2.0, "crane", None, "TrainSparks 1.6"),
            ("girder", (192, 288), (1250, -2400, 400), (1500, -2400, 350),
             (1500, -2000, 300), (1500, -2000, 300), 35, 2.8, "handheld", "Josh", "GirderWorkLamp 1.5"),
            ("collapse", (288, 360), (1750, -2400, 400), (2000, -2400, 350),
             (2000, -2000, 120), (2000, -2000, 120), 24, 2.8, "crane", None, "TrainSparks 0.3"),
        ]},
}

MOVES = {"static", "dolly", "crane", "arc", "handheld"}


def sequence_frames(name):
    """Total frames of a sequence (last shot's end)."""
    shots = SEQUENCES[name]["shots"]
    return max(f1 for _l, (f0, f1), *_r in shots)


def shot_list(name):
    """Pure: the shot list for a sequence, as dicts."""
    if name not in SEQUENCES:
        raise ValueError("unknown cinematic %s" % name)
    out = []
    for label, (f0, f1), cs, ce, ts, te, focal, fstop, move, focus, light in SEQUENCES[name]["shots"]:
        out.append({"label": label, "frames": (f0, f1), "cam_start": tuple(cs),
                    "cam_end": tuple(ce), "target_start": tuple(ts),
                    "target_end": tuple(te), "focal": focal, "fstop": fstop,
                    "move": move, "focus": focus, "lighting_cue": light,
                    "seconds": round((f1 - f0) / float(FPS), 2)})
    return out


def build_sequence(name):
    """Editor: build a LevelSequence from the shot list, with a camera
    per shot and a camera-cut track. Returns the sequence asset (None
    offline). Cameras are made with sequence.make_camera and keyed with
    sequence.add_transform / sequence.sample_move, the same helpers
    sequence.build_main uses for the gala."""
    if unreal is None:
        return None
    from . import sequence as SQ
    from . import util as U
    if name not in SEQUENCES:
        raise ValueError("unknown cinematic %s" % name)
    spec = SEQUENCES[name]
    seq = SQ._new_sequence(name)
    end = sequence_frames(name)
    SQ._setup_range(seq, end)
    cut_track = SQ._add_track(seq, unreal.MovieSceneCameraCutTrack)
    for shot in shot_list(name):
        f0, f1 = shot["frames"]
        cam = SQ.make_camera("CAM_%s_%s" % (name, shot["label"]),
                             shot["cam_start"], shot["target_start"],
                             shot["focal"], shot["fstop"])
        binding = seq.add_possessable(cam)
        keys = SQ.sample_move(f0, f1, [shot["cam_start"], shot["cam_end"]],
                              [shot["target_start"], shot["target_end"]],
                              ease=0.6 if shot["move"] != "static" else 0.0)
        SQ.add_transform(seq, binding, f0, f1 + 1, keys)
        sec = cut_track.add_section()
        sec.set_range(int(f0), int(f1))
        U.log("cinematic %s shot %s: frames %d-%d, %dmm f/%.1f, %s"
              % (name, shot["label"], f0, f1, shot["focal"], shot["fstop"], shot["move"]))
    try:
        unreal.EditorAssetLibrary.save_asset("/Game/ECHO/Cinematics/" + name)
    except Exception as exc:
        U.warn("cinematic save %s: %s" % (name, exc))
    U.log("cinematic built: %s (%d frames, %d shots)" % (name, end, len(spec["shots"])))
    return seq


def validate_cinematics():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    try:
        from . import intro_beats as IB
        from . import josh_beats as JB
        bounds = {}
        bounds.update(IB.MAP_BOUNDS)
        bounds.update(JB.MAP_BOUNDS)
    except Exception as exc:
        errors.append("cinematic bounds check failed: %s" % exc)
        bounds = {}
    for name, spec in SEQUENCES.items():
        if spec["map"] not in bounds:
            errors.append("cinematic %s names unknown map %s" % (name, spec["map"]))
            continue
        mnx, mxx, mny, mxy = bounds[spec["map"]][:4]
        prev_end = 0
        for shot in shot_list(name):
            f0, f1 = shot["frames"]
            if f0 != prev_end:
                errors.append("cinematic %s shot %s starts at %d, expected %d (gap/overlap)"
                              % (name, shot["label"], f0, prev_end))
            prev_end = f1
            if f1 <= f0:
                errors.append("cinematic %s shot %s has no frames" % (name, shot["label"]))
            if not (14 <= shot["focal"] <= 200):
                errors.append("cinematic %s shot %s focal %s out of range"
                              % (name, shot["label"], shot["focal"]))
            if not (1.2 <= shot["fstop"] <= 16.0):
                errors.append("cinematic %s shot %s f-stop %s out of range"
                              % (name, shot["label"], shot["fstop"]))
            if shot["move"] not in MOVES:
                errors.append("cinematic %s shot %s move %s unknown"
                              % (name, shot["label"], shot["move"]))
            for pt, what in ((shot["cam_start"], "camera start"), (shot["cam_end"], "camera end"),
                             (shot["target_start"], "target start"), (shot["target_end"], "target end")):
                if not (mnx <= pt[0] <= mxx and mny <= pt[1] <= mxy):
                    errors.append("cinematic %s shot %s %s %s outside %s bounds"
                                  % (name, shot["label"], what, pt, spec["map"]))
        if name == "LS_Miami_Finale":
            last = shot_list(name)[-1]
            if last["label"] != "black" or "0.0" not in last["lighting_cue"]:
                errors.append("Miami finale does not end on black")
    for name, spec in EXISTING.items():
        if spec["frames"] <= 0:
            errors.append("existing cinematic %s has no frames" % name)
    return errors
