"""ECHO doctor: checks this machine and this project for everything the kit relies on, and says how to fix
what's missing. Runs at the end of every build (Saved/ECHO_doctor.txt) and on its own as the 'doctor'
stage (setup.ps1 -Doctor). It changes nothing.

Each check is (area, name, fn) where fn returns (status, detail, fix): status PASS, WARN or FAIL.
FAIL means a part of ECHO won't work; WARN means it works with less (placeholders, silence, no scans).
The checks that only need the `unreal` module's API names are what make a first run on a new engine
version safe: a renamed function shows up here as one line, not as a director that silently does nothing.
"""
import os
import shutil

import unreal

from . import settings as S

PASS, WARN, FAIL = "PASS", "WARN", "FAIL"
RESULTS = []


def _has(path):
    """True if a dotted name exists on the unreal module (classes, enums, members)."""
    obj = unreal
    for part in path.split("."):
        if not hasattr(obj, part):
            return False
        obj = getattr(obj, part)
    return True


def _exists(asset_path):
    try:
        return bool(unreal.EditorAssetLibrary.does_asset_exist(asset_path))
    except Exception:
        return False


def _find(name):
    try:
        from .util import find_asset_by_name
        return find_asset_by_name(name)
    except Exception:
        return None


# ------------------------------------------------------------------------------------------ the API
# Every engine call the PIE directors and the build make that a new engine version could rename.
API = [
    ("directors", "register_slate_post_tick_callback", "Python editor scripting (PythonScriptPlugin)"),
    ("directors", "UnrealEditorSubsystem", "EditorScriptingUtilities plugin"),
    ("directors", "GameplayStatics.get_all_actors_with_tag", ""),
    ("directors", "GameplayStatics.get_player_pawn", ""),
    ("directors", "GameplayStatics.get_player_controller", ""),
    ("directors", "GameplayStatics.open_level", "the chapters can't hand over to the next level"),
    ("directors", "GameplayStatics.play_sound2d", "sound cues stay silent"),
    ("directors", "PlayerController.is_input_key_down", "choices fall back to their defaults after 9 s"),
    ("directors", "Key", "choices fall back to their defaults after 9 s"),
    ("directors", "MovieSceneSequencePlaybackParams", "the Prologue reveal plays from the top"),
    ("directors", "MovieScenePositionType.TIME", "the Prologue reveal plays from the top"),
    ("directors", "MovieSceneSequencePlayer.go_to_end_and_stop", "skipping the ride leaves the camera on it"),
    ("directors", "MovieSceneSequencePlayer.play", ""),
    ("directors", "LevelSequenceActor", "SequencerScripting / LevelSequence"),
    ("build", "EditorAssetLibrary", "EditorScriptingUtilities plugin"),
    ("build", "EditorActorSubsystem", "EditorScriptingUtilities plugin"),
    ("build", "LevelEditorSubsystem", "EditorScriptingUtilities plugin"),
    ("build", "MaterialEditingLibrary", "EditorScriptingUtilities plugin"),
    ("build", "MovieSceneSequenceExtensions", "SequencerScripting plugin"),
    ("build", "MovieScene3DTransformTrack", "SequencerScripting plugin"),
    ("build", "LevelSequenceFactoryNew", "LevelSequence editor"),
    ("build", "AssetImportTask", ""),
    ("build", "SubobjectDataSubsystem", "instanced dressing falls back to single actors (slower)"),
    ("render", "MoviePipelinePrimaryConfig", "MovieRenderPipeline plugin"),
    ("render", "MoviePipelineDeferredPass_PathTracer", "no PathTraced preset (Draft/Final still work)"),
    ("render", "MoviePipelinePIEExecutor", "MovieRenderPipeline plugin (-RenderInEditor)"),
]


def _api_check(path, consequence):
    def fn():
        if _has(path):
            return PASS, "unreal.%s" % path, ""
        fix = "update the kit for this engine version (the call was renamed)"
        if "plugin" in consequence or "Plugin" in consequence:
            fix = "enable the plugin in Edit > Plugins, restart the editor"
        sev = FAIL if not consequence or "plugin" in consequence.lower() or "Python" in consequence else WARN
        return sev, "unreal.%s missing%s" % (path, (" - " + consequence) if consequence else ""), fix
    return fn


# ------------------------------------------------------------------------------------------ the project
def _engine():
    try:
        v = unreal.SystemLibrary.get_engine_version()
    except Exception:
        return WARN, "engine version unknown", ""
    try:
        major, minor = [int(x) for x in v.split(".")[:2]]
    except Exception:
        return WARN, "engine %s" % v, ""
    if (major, minor) < (5, 5):
        return FAIL, "engine %s" % v, "install UE 5.5 or newer (5.6+ for MetaHuman Creator)"
    return PASS, "engine %s" % v, ""


def _template():
    gm = _find("BP_ThirdPersonGameMode")
    if not gm:
        return FAIL, "Third Person template not in the project: Play gives a flying camera and no character", \
            "run setup.ps1 without -SkipTemplate once (it copies the template content)"
    return PASS, gm, ""


def _mannequins():
    have = [p for p in list(S.MANNY_MESH_PATHS) + list(S.QUINN_MESH_PATHS) if _exists(p)]
    if not have:
        return WARN, "no Manny/Quinn meshes: guests, robbers and the cast are capsules", \
            "run setup.ps1 without -SkipTemplate once"
    return PASS, "%d mannequin meshes" % len(have), ""


def _maps():
    maps = [("gala", S.MAP_PATH), ("ripple", S.RIPPLE_MAP_PATH), ("trial1", S.T1_MAP_PATH),
            ("ch1", S.CH1_MAP_PATH), ("ch2 garage", S.CH2_MAP_PATH)]
    if hasattr(S, "CH2F_MAP_PATH"):
        maps.insert(4, ("ch2 funeral", S.CH2F_MAP_PATH))
    missing = [k for k, p in maps if not _exists(p)]
    if missing:
        return WARN, "not built yet: %s" % ", ".join(missing), \
            "setup.ps1 -SkipTemplate -Stages all,ripple,trial1,ch1,ch2"
    return PASS, "all %d levels built" % len(maps), ""


def _masters():
    if not _exists(S.MAT_DIR + "/Masters/M_ECHO_Surface"):
        return WARN, "M_ECHO_Surface not built", "setup.ps1 -SkipTemplate (the 'materials' stage)"
    return PASS, "material masters built", ""


def _scans():
    try:
        from . import real_assets as RA
        if RA.have_lock():
            lock = RA.load_lock()
            n = sum(len(lock.get(k, {})) for k in ("surfaces", "hdris", "models", "sounds"))
            snd = len(lock.get("sounds", {}))
            if not snd:
                return WARN, "%d scans fetched, no sounds" % n, \
                    "free key from freesound.org/apiv2/apply, set FREESOUND_API_KEY, re-run -FetchAssets"
            return PASS, "%d scans fetched (%d sounds)" % (n, snd), ""
    except Exception:
        pass
    return WARN, "no scanned assets yet: levels use procedural materials", \
        "setup.ps1 -SkipTemplate -FetchAssets -Stages real"


def _metahumans():
    names = sorted(set(S.CAST_ALIASES.values())) if hasattr(S, "CAST_ALIASES") else []
    have = [n for n in names if _exists("/Game/MetaHumans/%s/BP_%s" % (n, n))]
    if not have:
        return WARN, "no MetaHumans: the cast are mannequins", "Kit/ASSETS.md section 4 (names: %s)" % ", ".join(names)
    return PASS, "MetaHumans: %s (missing: %s)" % (", ".join(have), ", ".join(n for n in names if n not in have) or
                                                    "none"), ""


def _ray_tracing():
    try:
        rt = unreal.SystemLibrary.get_console_variable_bool_value("r.RayTracing")
    except Exception:
        return WARN, "couldn't read r.RayTracing", ""
    if not rt:
        return WARN, "hardware ray tracing off: the PathTraced preset won't render", \
            "Config/DefaultEngine.ini has r.RayTracing=True; it needs DX12 SM6 and a restart"
    return PASS, "ray tracing on (PathTraced preset available)", ""


def _disk():
    try:
        saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
        free = shutil.disk_usage(saved).free / 1e9
    except Exception:
        return WARN, "free disk unknown", ""
    if free < 15:
        return FAIL, "%.0f GB free on the project drive" % free, "free 30+ GB (shaders, scans and renders)"
    if free < 40:
        return WARN, "%.0f GB free on the project drive" % free, "renders at Final/PathTraced want 40+ GB"
    return PASS, "%.0f GB free" % free, ""


PROJECT = [("project", "engine", _engine), ("project", "Third Person template", _template),
           ("project", "mannequins", _mannequins), ("project", "levels", _maps),
           ("project", "materials", _masters), ("project", "scanned assets", _scans),
           ("project", "MetaHumans", _metahumans), ("render", "ray tracing", _ray_tracing),
           ("machine", "disk", _disk)]


def checks():
    out = [(a, p.split(".")[-1] if "." in p else p, _api_check(p, c)) for a, p, c in API]
    return out + PROJECT


def run(write=True):
    del RESULTS[:]
    for area, name, fn in checks():
        try:
            status, detail, fix = fn()
        except Exception as exc:
            status, detail, fix = WARN, "check failed: %s" % exc, ""
        RESULTS.append((status, area, name, detail, fix))
    lines = report_lines(RESULTS)
    for ln in lines:
        (unreal.log_warning if ln.startswith(("FAIL", "WARN")) else unreal.log)("[ECHO doctor] " + ln)
    if write:
        try:
            saved = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir())
            with open(os.path.join(saved, "ECHO_doctor.txt"), "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines) + "\n")
        except Exception as exc:
            unreal.log_warning("[ECHO doctor] could not write the report: %s" % exc)
    return RESULTS


def report_lines(results):
    """FAILs first, then WARNs, then a one-line count of the passes."""
    order = {FAIL: 0, WARN: 1, PASS: 2}
    lines = []
    for status, area, name, detail, fix in sorted(results, key=lambda r: order[r[0]]):
        if status == PASS:
            continue
        lines.append("%s  %-9s %-22s %s%s" % (status, area, name, detail, ("   -> " + fix) if fix else ""))
    n = {k: sum(1 for r in results if r[0] == k) for k in (PASS, WARN, FAIL)}
    lines.append("%d passed, %d warnings, %d failures" % (n[PASS], n[WARN], n[FAIL]))
    return lines
