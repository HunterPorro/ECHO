"""Orchestrates the build. Stages (env ECHO_STAGES, comma list, default 'all'):
    perf       - editor scalability tuned for the Radeon 880M
    materials  - master materials + instances
    level      - the gala level (implies materials if they don't exist yet)
    sequence   - Level Sequences (needs the level actors from this run or a rebuild)
    render     - Movie Render Queue presets
  Timeline Ripple tech demo (never part of 'all'):
    ripple            - = ripple_materials,ripple_level,ripple_sequence,ripple_render
    ripple_materials  - MPC_Ripple + ripple masters + Riverside instances (needs gala masters; builds them if missing)
    ripple_level      - L_Riverside_Ripple (State A + State B + base dressing)
    ripple_sequence   - LS_Ripple_Demo + LS_Ripple_Live (rebuilds the level if this run didn't)
    ripple_render     - MRQ_Ripple_1080p_Draft / _Final presets
  Trial 1 vertical slice (never part of 'all'):
    trial1            - = trial1_materials,trial1_level,trial1_sequence,trial1_render
    trial1_materials  - MIT1_* instances (needs the gala masters + ripple masters; builds them if missing)
    trial1_level      - L_Trial1_Riverside2008 (route, Lucky Star, Cortaz building A + B, triggers, cast)
    trial1_sequence   - LS_Trial1_Flythrough (render target) + LS_Trial1_Shift (the history edit)
    trial1_render     - MRQ_Trial1_1080p_Draft / _Final presets
  Vertical slice (the first ~30 minutes, never part of 'all'):
    slice             - = intro_level,trial1 (the gala already exists; this
                        builds the 4 intro maps + Trial 1, the 53 beats of
                        vertical_slice.py, in play order. Play it first.)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Vertical slice 2 (the Josh arc first hour, never part of 'all'):
    slice2            - = josh_level (the 5 Josh maps; this slice plays
                        ch. 7-11b, the 46 beats of vertical_slice_2.py,
                        on L_Josh_Riverside + L_Josh_Sewers. Play it
                        second, after slice 1.)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Vertical slice 3 (the Miami 1989 finale + epilogue walk, never part of 'all'):
    slice3            - = josh_level (the 5 Josh maps; this slice plays
                        ch. 17-19 + E, the 24 beats of
                        vertical_slice_3.py, on L_Josh_Campus +
                        L_Miami1989 + L_Prologue_Gala (gala exists) +
                        L_Josh_Riverside. Play it third, via chapter
                        select from ch. 17 — ch. 12-16 are a separate
                        playtest, not this slice.)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Intro (chapters P, 1-5, never part of 'all'):
    intro             - = intro_level (greybox v0.1: the four new intro maps,
                        lights applied by lighting.py; the intro director
                        runs in PIE, see intro_runtime.py)
    intro_level       - L_Intro_RiversHome, L_Intro_Funeral, L_Intro_KillersHouse, L_Intro_Lab
                        (gala already exists; the intro director runs in PIE, see intro_runtime.py)
    Validate first, offline:  python3 Content/Python/echo_kit/intro_validate.py
  Hub (chapters 7+, never part of 'all'):
    hub               - = hub_level (greybox v0.1: L_Hub_Lakemont, the side-quest hub,
                        lights applied by lighting.py)
    hub_level         - L_Hub_Lakemont (districts, wall + roof, ghost lab, quest triggers;
                        the quest director runs in PIE, see quest_runtime.py)
  Josh arc (chapters 7-19 + E, never part of 'all'):
    josh              - = josh_level (greybox v0.1: the five Josh maps,
                        lights applied by lighting.py)
    josh_level        - L_Josh_Riverside, L_Josh_Sewers, L_Josh_FAR,
                        L_Josh_Campus, L_Miami1989 (beats in josh_beats.py;
                        the josh director runs in PIE, see josh_runtime.py)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Visual design (never part of 'all'):
    design            - = design_dress + design_cine (dressing + palette
                        notes on every existing map + the three new
                        cinematics; never rebuilds a level)
    design_dress      - dressing only (visual_design.apply_dressing)
    design_cine       - the three new cinematics only (cinematics.py)
    Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
    Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Trials 2-7 (chapters 6b, 6c, T4-T7, never part of 'all'):
    trials            - = trials_level (greybox v0.1: the six trial maps,
                        lights applied by lighting.py)
    trials_level      - L_Trial2_Riverside1978, L_Trial3_Midtown1990s,
                        L_Trial4_Elevated1960s, L_Trial5_Courthouse1980s,
                        L_Trial6_Family1990s, L_Trial7_CityHall
                        (beats in trials_beats.py; the trials director
                        runs in PIE, see trials_runtime.py)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Anchors (A2, A3, A4, never part of 'all'):
    anchors           - = anchors_level (greybox v0.1: the three anchor maps,
                        lights applied by lighting.py)
    anchors_level     - L_Anchor_Bodega2010, L_Anchor_RobberyNight,
                        L_Anchor_Chicago1900s
                        (beats in anchors_beats.py; the anchors director
                        runs in PIE, see anchors_runtime.py)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Historic quests (H1-H5, never part of 'all'):
    historic          - = historic_level (greybox v0.1: the fifteen historic maps,
                        lights applied by lighting.py)
    historic_level    - L_Historic_China105, L_Historic_Florence1478,
                        L_Historic_Kyoto1867, L_Historic_Egypt2650,
                        L_Historic_Syracuse212, L_Historic_Alexandria415,
                        L_Historic_Florence1503, L_Historic_London1843,
                        L_Historic_Paris1898, L_Historic_Cambridge1936
                        (beats in historic_beats.py; the historic director
                        runs in PIE, see historic_runtime.py)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
  Rivers interludes (RV1-RV5, never part of 'all'):
    rivers            - = rivers_level (greybox v0.1: the one new map,
                        lights applied by lighting.py)
    rivers_level      - L_Rivers_Office (RV3 reuses L_Anchor_RobberyNight,
                        RV4 reuses L_Intro_Lab, RV5 reuses the office)
                        (beats in rivers_beats.py; the rivers director
                        runs in PIE, see rivers_runtime.py)
                        Validate first, offline:  python3 Content/Python/echo_kit/echo_validate.py
Env:
    ECHO_QUIT=1           quit the editor when finished (default 1)
    ECHO_RENDER=editor    after building, render the Draft preset inside the editor (PIE executor)
    ECHO_RENDER_PRESET    preset for ECHO_RENDER=editor (default MRQ_Gala_1080p_Draft / MRQ_Ripple_1080p_Draft)
    ECHO_RENDER_TARGET    gala (default) | ripple | trial1
"""
import os
import time

import unreal

from . import settings as S
from . import util as U


def apply_editor_perf():
    for k, v in S.EDITOR_SCALABILITY.items():
        U.console("%s %s" % (k, v))
    # keep Lumen alive in the editor even on a modest preset
    U.console("r.DynamicGlobalIlluminationMethod 1")
    U.console("r.ReflectionMethod 1")


def _wait_for_assets():
    try:
        ar = unreal.AssetRegistryHelpers.get_asset_registry()
        ar.search_all_assets(True)
        ar.wait_for_completion()
    except Exception as exc:
        U.warn("asset registry wait: %s" % exc)


def run(stages=None, quit_editor=None):
    t0 = time.time()
    stages = (stages or os.environ.get("ECHO_STAGES", "all")).lower()
    want = set(s.strip() for s in stages.split(",")) if stages != "all" else {
        "perf", "materials", "level", "sequence", "render"}
    if "slice2" in want:
        # Vertical slice 2 (vertical_slice_2.py): the Josh arc first
        # hour, ch. 7-11b. It plays on L_Josh_Riverside +
        # L_Josh_Sewers, both built by the josh stage — so slice2 is
        # just josh_level, and the josh expansion below handles it.
        # (Unlike slice 1, there is no sub-stage ordering trap here:
        # josh_level is a single stage.)
        want |= {"josh_level"}
    if "slice3" in want:
        # Vertical slice 3 (vertical_slice_3.py): the Miami 1989
        # finale + epilogue walk, ch. 17-19 + E. It plays on
        # L_Josh_Campus + L_Miami1989 + L_Josh_Riverside (all built
        # by josh_level) and L_Prologue_Gala (already exists), so
        # slice3 is just josh_level too.
        want |= {"josh_level"}
    if "slice" in want:
        # Vertical slice (vertical_slice.py): the gala already exists, so
        # this builds the 4 intro maps + the whole Trial 1 set. This
        # expansion MUST come before the "trial1" expansion below, or
        # "trial1" never expands into its four sub-stages (caught by
        # `mock_run.py slice`, which built intro only until this moved).
        want |= {"intro_level", "trial1"}
    if "ripple" in want:
        want |= {"ripple_materials", "ripple_level", "ripple_sequence", "ripple_render"}
    if "trial1" in want:
        want |= {"trial1_materials", "trial1_level", "trial1_sequence", "trial1_render"}
    if "intro" in want:
        want |= {"intro_level"}
    if "hub" in want:
        want |= {"hub_level"}
    if "josh" in want:
        want |= {"josh_level"}
    if "design" in want:
        want |= {"design_dress", "design_cine"}
    if "trials" in want:
        want |= {"trials_level"}
    if "anchors" in want:
        want |= {"anchors_level"}
    if "historic" in want:
        want |= {"historic_level"}
    if "rivers" in want:
        want |= {"rivers_level"}
    if quit_editor is None:
        quit_editor = os.environ.get("ECHO_QUIT", "1") == "1"
    render_mode = os.environ.get("ECHO_RENDER", "").lower()
    U.log("==== ECHO build start: stages=%s, UE %s ====" % (sorted(want), unreal.SystemLibrary.get_engine_version()))
    _wait_for_assets()
    for d in (S.ROOT, S.MAT_DIR, S.MAT_DIR + "/Masters", S.MAP_DIR, S.CINE_DIR):
        U.ensure_dir(d)

    if "perf" in want:
        with U.step("editor scalability for integrated GPU"):
            apply_editor_perf()

    from . import materials, gala, sequence, render

    if "materials" in want or ("level" in want and not unreal.EditorAssetLibrary.does_asset_exist(
            S.MAT_DIR + "/MI_Floor_BlackMarble")):
        with U.step("materials"):
            materials.build_all()

    actors = {}
    if "level" in want:
        actors = gala.build()
    if "sequence" in want:
        if not actors:
            U.warn("sequence stage needs the level actors - rebuilding the level first")
            actors = gala.build()
        sequence.build(actors)
        with U.step("save level (sequence actors)"):
            gala.save_level()
    if "render" in want:
        with U.step("Movie Render Queue presets"):
            render.build_presets()
            U.log("command-line render: " + render.command_line())

    # ---------------------------------------------------------------- Timeline Ripple tech demo
    if want & {"ripple_materials", "ripple_level", "ripple_sequence", "ripple_render"}:
        from . import ripple_materials, riverside, ripple
        U.ensure_dir(S.RIPPLE_MAT_DIR)
        need_mats = "ripple_materials" in want or (
            ("ripple_level" in want or "ripple_sequence" in want)
            and not unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/MIR_B_Neon_Red"))
        if need_mats:
            if not unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/Masters/M_ECHO_Surface"):
                with U.step("gala master materials (ripple needs M_ECHO_Surface)"):
                    materials.build_all()
            with U.step("ripple materials"):
                ripple_materials.build_all()
        rv_actors = {}
        if "ripple_level" in want:
            rv_actors = riverside.build()
        if "ripple_sequence" in want:
            if not rv_actors:
                U.warn("ripple_sequence needs the riverside actors - rebuilding the level first")
                rv_actors = riverside.build()
            ripple.build(rv_actors)
            with U.step("save riverside level (sequence actors)"):
                gala.save_level()
        if "ripple_render" in want:
            with U.step("Movie Render Queue presets (ripple)"):
                render.build_presets("ripple")
                U.log("command-line render: " + render.command_line(target="ripple"))

    # ---------------------------------------------------------------- Trial 1 vertical slice
    if want & {"trial1_materials", "trial1_level", "trial1_sequence", "trial1_render"}:
        from . import ripple_materials, trial1_materials, trial1, trial1_sequence
        U.ensure_dir(S.RIPPLE_MAT_DIR)
        need_t1 = "trial1_materials" in want or (
            ("trial1_level" in want or "trial1_sequence" in want)
            and not unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/MIT1_Dumpster_Green"))
        if need_t1:
            if not unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/Masters/M_ECHO_Surface"):
                with U.step("gala master materials (trial1 needs M_ECHO_Surface)"):
                    materials.build_all()
            if not unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/MI_Brick_Red") or \
                    not unreal.EditorAssetLibrary.does_asset_exist(S.MAT_DIR + "/Masters/M_ECHO_RippleSurface"):
                with U.step("ripple materials (trial1 reuses Riverside's brick/street + the ripple masters)"):
                    ripple_materials.build_all()
            with U.step("trial1 materials"):
                trial1_materials.build_all()
        t1_actors = {}
        if "trial1_level" in want:
            t1_actors = trial1.build()
        if "trial1_sequence" in want:
            if not t1_actors:
                U.warn("trial1_sequence needs the trial1 actors - rebuilding the level first")
                t1_actors = trial1.build()
            trial1_sequence.build(t1_actors)
            with U.step("save trial1 level (sequence actors)"):
                gala.save_level()
        if "trial1_render" in want:
            with U.step("Movie Render Queue presets (trial1)"):
                render.build_presets("trial1")
                U.log("command-line render: " + render.command_line(target="trial1"))

    # ---------------------------------------------------------------- Intro (chapters P, 1-5)
    if "intro_level" in want:
        from . import intro_levels
        with U.step("intro levels (greybox v0.1)"):
            intro_levels.build_all()

    # ---------------------------------------------------------------- Hub (chapters 7+)
    if "hub_level" in want:
        from . import hub_levels
        with U.step("hub level (greybox v0.1)"):
            hub_levels.build_all()

    # ---------------------------------------------------------------- Josh arc (chapters 7-19 + E)
    if "josh_level" in want:
        from . import josh_levels
        with U.step("josh levels (greybox v0.1)"):
            josh_levels.build_all()

    # ---------------------------------------------------------------- Trials 2-7 (chapters 6b, 6c, T4-T7)
    if "trials_level" in want:
        from . import trials_levels
        with U.step("trials levels (greybox v0.1)"):
            trials_levels.build_all()

    if "anchors_level" in want:
        from . import anchors_levels
        with U.step("anchors levels (greybox v0.1)"):
            anchors_levels.build_all()

    if "historic_level" in want:
        from . import historic_levels
        with U.step("historic levels (greybox v0.1)"):
            historic_levels.build_all()

    if "rivers_level" in want:
        from . import rivers_levels
        with U.step("rivers levels (greybox v0.1)"):
            rivers_levels.build_all()

    # ---------------------------------------------------------------- Visual design (never part of 'all')
    # Dressing + cinematics only. This stage never rebuilds a level, so
    # it cannot wipe a director's live actors; it only dresses maps
    # that already exist (editor_tools._existing_maps).
    if want & {"design_dress", "design_cine"}:
        from . import editor_tools as ET
        if "design_cine" in want:
            with U.step("design cinematics"):
                ET.build_cinematics()
        if "design_dress" in want:
            with U.step("design dressing"):
                ET.dress_all()

    with U.step("save all ECHO assets"):
        unreal.EditorAssetLibrary.save_directory(S.ROOT, only_if_is_dirty=True, recursive=True)

    U.log("==== ECHO build done in %.0fs - %d step(s) failed ====" % (time.time() - t0, len(U.FAILURES)))
    for name, msg in U.FAILURES:
        U.warn("FAILED: %s -> %s" % (name, msg))
    # machine-readable status for setup.ps1
    try:
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
        with open(os.path.join(saved, "ECHO_build_status.txt"), "w", encoding="utf-8") as fh:
            fh.write("OK\n" if not U.FAILURES else "PARTIAL\n")
            for name, msg in U.FAILURES:
                fh.write("%s :: %s\n" % (name, msg))
    except Exception:
        pass

    if render_mode == "editor":
        with U.step("in-editor render", critical=False):
            tgt = os.environ.get("ECHO_RENDER_TARGET", "gala").lower()
            default = {"ripple": "MRQ_Ripple_1080p_Draft",
                       "trial1": "MRQ_Trial1_1080p_Draft"}.get(tgt, "MRQ_Gala_1080p_Draft")
            render.render_in_editor(os.environ.get("ECHO_RENDER_PRESET", default),
                                    quit_when_done=quit_editor, target=tgt)
            return   # the MRQ finished-callback quits the editor
    if quit_editor:
        U.log("quitting editor")
        unreal.SystemLibrary.quit_editor()
