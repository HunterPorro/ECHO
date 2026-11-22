"""Unreal Editor tools — one-click build / verify / dress / render.

The editor side Hunter asked for, as Python the editor runs. Every
function here is either pure (works offline, in the validator) or an
editor function that returns [] / None offline and only acts when
`unreal` is really there. Nothing here claims an editor run happened
on this VM — it did not, and cannot.

What it gives Hunter in the editor (Output Log Python console):

    from echo_kit import editor_tools as ET
    ET.checklist()                       # one-click build/verify list
    ET.build_all()                       # every stage, in order
    ET.verify()                          # offline validators + report
    ET.dress_all()                       # visual-design dressing, all maps
    ET.apply_palette("L_Hub_Lakemont", "S3")   # grade a level to a state
    ET.build_cinematics()                # the three new shot lists
    ET.render_shot("LS_Intro_Funeral")   # MRQ Draft command for a sequence

Stages (env ECHO_STAGES, comma list; "design" is new here and is
never part of "all" — it only dresses levels that already exist, so
a design pass never rebuilds a level out from under a director):
    design        - dressing + palette notes on every existing map
    design_dress  - dressing only
    design_cine   - the three new cinematics only
"""
import os

try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

from . import cinematics as CIN
from . import visual_design as VD

# stage -> (env value, maps, validator command, what it does)
STAGES = [
    ("all", [], "python3 Content/Python/echo_kit/echo_validate.py",
     "Gala materials + level + sequence + MRQ presets (existing)."),
    ("intro", ["L_Intro_RiversHome", "L_Intro_Funeral", "L_Intro_KillersHouse", "L_Intro_Lab"],
     "python3 Content/Python/echo_kit/intro_validate.py",
     "Intro greybox levels + lights (intro_levels.py)."),
    ("trial1", ["L_Trial1_Riverside2008"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Trial 1 slice + flythrough + shift sequence."),
    ("hub", ["L_Hub_Lakemont"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Hub level + side-quest triggers."),
    ("josh", ["L_Josh_Riverside", "L_Josh_Sewers", "L_Josh_FAR", "L_Josh_Campus", "L_Miami1989"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Josh arc maps (93 beats, 5 maps)."),
    ("trials", ["L_Trial2_1978", "L_Trial3_1990s", "L_Trial4_1960s", "L_Trial5_1980s",
                "L_Trial6_1990s", "L_Trial7_CityHall"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Trials 2-7 (separate tranche, trials_beats.py) — listed here, "
     "built by that tranche's stage, not by this module."),
    ("anchors", ["L_Anchor_Bodega2010", "L_Anchor_RobberyNight", "L_Anchor_Chicago1900s",
                "L_Anchor_Changan", "L_Anchor_Steppe"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Optional anchor chapters A2/A3/A4 (anchors_beats.py) — observation only, no ripple — "
     "plus rescue quests R1/R2/R3 (rescue_anchors.py), warn/hide/misdirect, back to 13b."),
    ("design", list(VD.DRESSING.keys()),
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Visual-design dressing + palette notes on every existing map."),
    ("design_cine", [], "python3 Content/Python/echo_kit/echo_validate.py",
     "The three new cinematics (funeral / elevator / Miami finale)."),
    ("slice", ["L_Prologue_Gala", "L_Intro_RiversHome", "L_Intro_Funeral",
               "L_Intro_KillersHouse", "L_Intro_Lab", "L_Trial1_Riverside2008"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Vertical slice: the first ~30 minutes, 53 beats (gala + intro + "
     "Trial 1, vertical_slice.py) — the path Hunter plays first. "
     "One build: ECHO_STAGES=slice python echo_build_all.py."),
    ("slice2", ["L_Josh_Riverside", "L_Josh_Sewers"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Vertical slice 2: the Josh arc first hour, 55 beats ch. 7-11b "
     "(vertical_slice_2.py) — the path Hunter plays second, after "
     "slice 1. One build: ECHO_STAGES=slice2 python echo_build_all.py "
     "(expands to josh_level, which builds all 5 Josh maps)."),
    ("slice3", ["L_Josh_Campus", "L_Miami1989", "L_Prologue_Gala", "L_Josh_Riverside"],
     "python3 Content/Python/echo_kit/echo_validate.py",
     "Vertical slice 3: the Miami 1989 finale + epilogue walk, 30 beats "
     "ch. 17-19 + E (vertical_slice_3.py) — the path Hunter plays third, "
     "via chapter select from ch. 17. One build: ECHO_STAGES=slice3 "
     "python echo_build_all.py (expands to josh_level, which builds all "
     "5 Josh maps; the gala already exists)."),
]

# MRQ presets that exist today (render.py targets). The new cinematics
# have no preset yet — render_shot() prints the exact command-line
# render for them, which is the laptop step.
MRQ_PRESETS = {"LS_Prologue_Unveiling": "MRQ_Gala_1080p_Draft",
               "LS_Trial1_Flythrough": "MRQ_Trial1_1080p_Draft",
               "LS_Ripple_Demo": "MRQ_Ripple_1080p_Draft"}


def stage_plan():
    """Pure: the ordered build plan, one dict per stage."""
    return [{"stage": s, "maps": list(m), "validate": v, "does": d}
            for s, m, v, d in STAGES]


def checklist():
    """Pure: the one-click editor checklist — (step, command, expected).
    Run the validators first (offline, must pass), then build in the
    editor in this order, then dress, then render a Draft."""
    steps = [
        ("validate offline", "python3 Content/Python/echo_kit/echo_validate.py",
         "PASSED, exit 0"),
        ("validate intro", "python3 Content/Python/echo_kit/intro_validate.py",
         "PASSED"),
        ("unreal ready", "from echo_kit import unreal_ready as UR; UR.report()",
         "70 MIs to create, 23/24 coverage, stages slice/slice2/slice3/trials"),
        ("build gala", "ECHO_STAGES=all python echo_build_all.py",
         "L_Prologue_Gala + LS_Prologue_Unveiling + MRQ presets"),
        ("build intro", "ECHO_STAGES=intro python echo_build_all.py",
         "4 intro maps, lights applied"),
        ("build trial1", "ECHO_STAGES=trial1 python echo_build_all.py",
         "L_Trial1_Riverside2008 + flythrough + shift"),
        ("build slice", "ECHO_STAGES=slice python echo_build_all.py",
         "gala + 4 intro maps + Trial 1, 53 beats in play order (vertical_slice.py)"),
        ("build hub", "ECHO_STAGES=hub python echo_build_all.py",
         "L_Hub_Lakemont, 786 actors"),
        ("build josh", "ECHO_STAGES=josh python echo_build_all.py",
         "5 Josh maps, 614 actors"),
        ("build slice2", "ECHO_STAGES=slice2 python echo_build_all.py",
         "5 Josh maps (slice 2 plays ch. 7-11b on Riverside + Sewers, 55 beats in play order, vertical_slice_2.py)"),
        ("build slice3", "ECHO_STAGES=slice3 python echo_build_all.py",
         "5 Josh maps + gala (slice 3 plays ch. 17-19 + E on Campus + Miami + Gala + Riverside, 30 beats in play order, vertical_slice_3.py)"),
        ("build trials", "ECHO_STAGES=trials python echo_build_all.py",
         "Trials 2-7 maps (separate tranche)"),
        ("build anchors", "ECHO_STAGES=anchors python echo_build_all.py",
         "5 anchor/rescue maps, 57 beats, lights applied"),
        ("dress + grade", "from echo_kit import editor_tools as ET; ET.dress_all()",
         "dressing on every existing map, palette notes written"),
        ("cinematics", "ET.build_cinematics()",
         "LS_Intro_Funeral, LS_Josh_Elevator, LS_Miami_Finale, LS_Josh_Convoy, LS_Severed_Line"),
        ("package prep", "from echo_kit import packaging as PK; PK.port_plan()",
         "12-step port plan, no step claims done, blocked items named"),
        ("playtest intro", "PIE on L_Prologue_Gala, then L_Intro_*",
         "intro director: D.status() / D.skip() in the console"),
        ("playtest trial1", "PIE on L_Trial1_Riverside2008",
         "20 beats, B11 snap-back S0->S1, B12a closes"),
        ("playtest hub", "PIE on L_Hub_Lakemont",
         "quest director: D.quests() / D.start_quest('Q_FAR_POSTERS')"),
        ("playtest josh", "PIE on L_Josh_Riverside",
         "josh director: D.start() / D.status()"),
        ("menus + audio", "from echo_kit import menus as MN, audio as AU; MN.validate_menus(); AU.validate_audio()",
         "7 widgets spec'd, 8 screens, 16 audio files on disk, VO covers 176 beats"),
        ("render draft", "ET.render_shot('LS_Intro_Funeral')",
         "MRQ Draft frames in Saved/MovieRenders/"),
    ]
    return steps


def _existing_maps():
    """Editor: which design maps actually exist in the project right now.
    Offline: every map in the dressing data (the plan, not a claim)."""
    if unreal is None:
        return list(VD.DRESSING.keys())
    from . import settings as S
    out = []
    for map_name in VD.DRESSING:
        try:
            if unreal.EditorAssetLibrary.does_asset_exist(S.MAP_DIR + "/" + map_name):
                out.append(map_name)
        except Exception:
            pass
    return out


def dress_all():
    """Editor: dressing on every map that exists. Returns
    {map: actor count}. Offline: the plan counts, no actors."""
    if unreal is None:
        return {m: len(VD.dressing_plan(m)) for m in VD.DRESSING}
    from . import util as U
    out = {}
    for map_name in _existing_maps():
        try:
            U.log("dressing %s (palette %s)" % (map_name, VD.MAP_PALETTE[map_name]))
            out[map_name] = len(VD.apply_dressing(U.editor_world(), map_name))
        except Exception as exc:
            U.warn("dress %s: %s" % (map_name, exc))
            out[map_name] = 0
    return out


def apply_palette(map_name, sid):
    """Editor: grade a level to a timeline state. The palette is a
    spec (visual_design.post_process_for) — the editor pass writes it
    as a Note actor on the map (\"PALETTE <sid>\" + the spec) so the
    lighting artist has the exact numbers in the level, and retunes
    the map's spawned lights by the palette's practical kelvin where
    a light actor already exists. Returns the spec (pure part works
    offline)."""
    spec = VD.post_process_for(sid)
    if unreal is None:
        return spec
    from . import util as U
    try:
        w = U.editor_world()
        n = U.spawn(unreal.Note, (0, 0, 300), (0, 0, 0),
                    "PALETTE_%s_%s" % (map_name, sid), "Design/Palettes")
        U.set_prop(n, "text", "PALETTE %s for %s\nsaturation %.2f, grain %.2f, "
                   "bloom %.2f, white temp %.0fK, ev %s, fog %.3f\nweather: %s\nmood: %s"
                   % (sid, map_name, spec["saturation"], spec["grain"], spec["bloom"],
                      spec["white_temp_kelvin"], spec["exposure_ev"], spec["fog_density"],
                      VD.palette_for(sid)["weather"], VD.palette_for(sid)["mood"]), quiet=True)
        U.log("palette note written: %s -> %s" % (map_name, sid))
    except Exception as exc:
        U.warn("palette note %s/%s: %s" % (map_name, sid, exc))
    return spec


def build_cinematics():
    """Editor: build the five new sequences. Returns {name: frames}.
    Offline: the frame counts, no assets."""
    if unreal is None:
        return {n: CIN.sequence_frames(n) for n in CIN.SEQUENCES}
    out = {}
    for name in CIN.SEQUENCES:
        try:
            CIN.build_sequence(name)
            out[name] = CIN.sequence_frames(name)
        except Exception as exc:
            from . import util as U
            U.warn("cinematic %s: %s" % (name, exc))
    return out


def render_shot(seq_name):
    """MRQ render for a sequence. Existing sequences have a Draft
    preset (render.py); the three new ones do not yet, so this
    returns the exact command-line render Hunter runs on the laptop
    once he creates the preset (same shape as render.command_line).
    Pure: returns the command string, renders nothing here."""
    preset = MRQ_PRESETS.get(seq_name)
    if preset:
        return ("UnrealEditor.exe ECHO.uproject -game "
                "-LevelSequence=/Game/ECHO/Cinematics/%s.%s "
                "-MoviePipelineConfig=/Game/ECHO/Cinematics/%s.%s "
                "-windowed -resx=1280 -resy=720 -log -unattended -nosplash"
                % (seq_name, seq_name, preset, preset))
    return ("# no MRQ preset yet for %s — create one in the editor "
            "(Movie Render Queue, copy MRQ_Gala_1080p_Draft, point it at "
            "/Game/ECHO/Cinematics/%s), then run:\n"
            "UnrealEditor.exe ECHO.uproject -game "
            "-LevelSequence=/Game/ECHO/Cinematics/%s.%s "
            "-MoviePipelineConfig=/Game/ECHO/Cinematics/MRQ_%s_1080p_Draft.MRQ_%s_1080p_Draft "
            "-windowed -resx=1280 -resy=720 -log -unattended -nosplash"
            % (seq_name, seq_name, seq_name, seq_name, seq_name, seq_name))


def unreal_ready():
    """Unreal-ready report (Docs/UNREAL-BUILD-GUIDE.md §1): what is
    sourced, which Material Instances exist yet, and the stage order.
    Offline it is the plan (70 MIs to create); in the editor it is the
    measured state. Returns the unreal_ready.verify_unreal_ready dict."""
    from . import unreal_ready as UR
    return UR.verify_unreal_ready()


def verify():
    """Run the offline validators and return a report dict. Offline
    this imports the validator modules and runs them in-process;
    in the editor it does the same (no Unreal needed). Returns
    {"passed": bool, "checks": [...]} — the report text is written
    by write_report()."""
    import sys
    # intro_validate.py does a top-level `import intro_beats`, so the
    # echo_kit directory itself must be on sys.path, not just its parent.
    _kit_dir = os.path.dirname(os.path.abspath(__file__))
    if _kit_dir not in sys.path:
        sys.path.insert(0, _kit_dir)
    results = {"passed": True, "checks": []}
    try:
        from . import echo_validate as EV
        rc = EV.main()
        results["checks"].append(("echo_validate", "PASSED" if rc == 0 else "FAILED"))
        if rc != 0:
            results["passed"] = False
    except Exception as exc:
        results["checks"].append(("echo_validate", "ERROR: %s" % exc))
        results["passed"] = False
    try:
        from . import intro_validate as IV
        rc = IV.main()
        results["checks"].append(("intro_validate", "PASSED" if rc == 0 else "FAILED"))
        if rc != 0:
            results["passed"] = False
    except Exception as exc:
        results["checks"].append(("intro_validate", "ERROR: %s" % exc))
        results["passed"] = False
    return results


def write_report(path, results):
    """Write a verification report to a file. Returns the path."""
    lines = ["ECHO editor verification report", "passed: %s" % results["passed"]]
    for name, status in results["checks"]:
        lines.append("- %s: %s" % (name, status))
    lines.append("stages: %s" % ", ".join(s["stage"] for s in stage_plan()))
    lines.append("cinematics: %s" % ", ".join(
        "%s (%d frames)" % (n, CIN.sequence_frames(n)) for n in CIN.SEQUENCES))
    lines.append("dressing items: %d across %d maps"
                 % (sum(len(v) for v in VD.DRESSING.values()), len(VD.DRESSING)))
    text = "\n".join(lines) + "\n"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def build_all():
    """Editor one-click: verify, then dress, then build cinematics.
    Level builds themselves stay in main.run() (ECHO_STAGES=...) —
    this function does not rebuild levels, so it cannot wipe a
    director's live actors. Returns the verify report dict."""
    results = verify()
    if results["passed"]:
        dress_all()
        build_cinematics()
    return results


def validate_editor_tools():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    stages = [s["stage"] for s in stage_plan()]
    if len(stages) != len(set(stages)):
        errors.append("duplicate stage names in editor_tools")
    if "design" not in stages or "design_cine" not in stages:
        errors.append("design stages missing from editor_tools")
    for s in stage_plan():
        if not s["validate"] or not s["does"]:
            errors.append("stage %s missing validate command / description" % s["stage"])
        for m in s["maps"]:
            if m.startswith("L_") and m not in VD.DRESSING and s["stage"] not in ("trials",):
                # gala / trial1 maps have no dressing data yet — they are
                # dressed by gala.py / trial1.py, not by this module.
                if m not in ("L_Prologue_Gala", "L_Trial1_Riverside2008"):
                    errors.append("stage %s map %s has no dressing" % (s["stage"], m))
    steps = checklist()
    if len(steps) < 10:
        errors.append("editor checklist has only %d steps" % len(steps))
    for step, cmd, expected in steps:
        if not cmd or not expected:
            errors.append("checklist step %s missing command / expected" % step)
    for name in CIN.SEQUENCES:
        cmd = render_shot(name)
        if name not in cmd:
            errors.append("render_shot(%s) does not name the sequence" % name)
    for name in MRQ_PRESETS:
        if name not in CIN.EXISTING and name not in CIN.SEQUENCES:
            errors.append("MRQ preset %s names an unknown sequence" % name)
    return errors
