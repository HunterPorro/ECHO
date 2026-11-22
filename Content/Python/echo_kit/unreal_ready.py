"""Unreal-ready pack — the checklist that makes the laptop work a list
instead of a hunt.

Hunter's instruction (Nov 21): do everything to make it as easy as
possible to make the game in Unreal. This module is the machine-readable
half of that: it answers, offline and in the editor, "what is ready, what
is missing, and what do I do next?"

What it gives, in the editor Output Log Python console:

    from echo_kit import unreal_ready as UR
    UR.report()                  # one printed report: assets, materials, maps, stages
    UR.missing_material_instances()   # the 108 MI paths, and which exist yet
    UR.stage_readiness("slice")  # beats / maps / mock actors for one stage
    UR.write_checklist("Saved/ECHO_unreal_checklist.txt")

Every function is either pure (works offline, in the validator) or an
editor function that returns the plan offline and only touches the
project when `unreal` is really there. Nothing here claims an editor
run happened on this VM — it did not, and cannot.

The honest state it reports today: all 108 sourced textures/models/
HDRIs are on disk, coverage is 23/24 (only MI_Ripple_Paper is left,
a torn-paper edge effect, not a surface), and ZERO Material Instances
exist yet — they are created on the laptop, one per key, at the path
this module prints. `materials.get()` falls back to the generated
material when an instance is missing, so a half-finished set degrades
gracefully instead of breaking the build.
"""
import os
import re

try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

from . import assets_sourced as AS
from . import settings as S

_HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))

MI_DIR = "/Game/ECHO/Imported/PolyHaven/Materials"
MAP_DIR = "/Game/ECHO/Maps"

# Stage -> (build command, maps, beat module count source). Beat counts
# are read live from the modules, never hardcoded, so a deepening pass
# cannot leave this report stale.
STAGE_BEATS = {
    "slice": ("vertical_slice", "SLICE_BEATS"),
    "slice2": ("vertical_slice_2", "SLICE2_BEATS"),
    "slice3": ("vertical_slice_3", "SLICE3_BEATS"),
}


def mi_path(key):
    """Where the Material Instance for a sourced key lives once created."""
    return "%s/%s" % (MI_DIR, key)


def material_instance_plan():
    """Pure: one entry per sourced key — the MI path, its texture paths,
    and whether the source files are on disk. Sorted by key, so the
    laptop list is stable between runs."""
    plan = []
    for key in sorted(S.SOURCED_TEXTURES):
        rec = S.SOURCED_TEXTURES[key]
        on_disk = True
        for rel in (AS.SOURCED_ASSETS.get(key, {}).get("files", {}) or {}).values():
            if not os.path.exists(os.path.join(REPO, rel)):
                on_disk = False
        plan.append({"key": key, "mi_path": mi_path(key),
                     "textures": dict(rec), "on_disk": on_disk})
    return plan


def commented_override_keys():
    """Pure: the keys named by the commented-out SOURCED_MATERIAL_OVERRIDES
    block in settings.py — the list the laptop step uncomments, one line
    at a time, as each Material Instance is created. Parsed from the
    source file, not from the live dict (the live dict is empty until
    the instances exist)."""
    path = os.path.join(_HERE, "settings.py")
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return set()
    return set(re.findall(r'#\s*"(MI_[A-Za-z0-9_]+)":', text))


def missing_material_instances():
    """Editor: the MI paths that do not exist in the project yet.
    Offline: the full plan (all 108 are "to create" — nothing here has
    ever been imported, so that is the honest answer, not a guess)."""
    if unreal is None:
        return [mi_path(k) for k in sorted(S.SOURCED_TEXTURES)]
    missing = []
    for key in sorted(S.SOURCED_TEXTURES):
        try:
            if not unreal.EditorAssetLibrary.does_asset_exist(mi_path(key)):
                missing.append(mi_path(key))
        except Exception:
            missing.append(mi_path(key))
    return missing


def existing_maps():
    """Editor: which maps in the build actually exist in the project.
    Offline: the map list from the stage data (the plan, not a claim)."""
    from . import editor_tools as ET
    maps = []
    for stage in ET.stage_plan():
        for m in stage["maps"]:
            if m not in maps:
                maps.append(m)
    if unreal is None:
        return maps
    out = []
    for m in maps:
        try:
            if unreal.EditorAssetLibrary.does_asset_exist(MAP_DIR + "/" + m):
                out.append(m)
        except Exception:
            pass
    return out


def stage_readiness(stage):
    """Pure: beats / maps / build command for one stage, counts read
    live from the slice modules (trials reads trials_beats)."""
    from . import editor_tools as ET
    plan = {s["stage"]: s for s in ET.stage_plan()}
    if stage not in plan:
        return {"stage": stage, "error": "unknown stage %s" % stage}
    entry = dict(plan[stage])
    if stage in STAGE_BEATS:
        mod_name, attr = STAGE_BEATS[stage]
        import importlib
        mod = importlib.import_module("echo_kit." + mod_name)
        entry["beats"] = len(getattr(mod, attr))
    elif stage == "trials":
        from . import trials_beats as TRB
        entry["beats"] = len(TRB.BEATS)
    elif stage == "all":
        entry["beats"] = None  # the gala + ripple demo, not a beat path
    return entry


def asset_readiness():
    """Pure: the sourced-asset state, in one dict."""
    errs = AS.validate_sourced_assets()
    got, total = AS.coverage()
    return {"textures": len(AS.SOURCED_ASSETS), "models": len(AS.SOURCED_MODELS),
            "hdris": len(AS.SOURCED_HDRIS), "coverage": (got, total),
            "sourced_texture_keys": len(S.SOURCED_TEXTURES),
            "override_lines": len(commented_override_keys()),
            "on_disk_errors": errs}


def verify_unreal_ready():
    """Editor + offline: the readiness report. Offline it is the plan
    (108 MIs to create, maps per the stage data); in the editor it is
    the measured state (which MIs / maps actually exist). Returns a
    dict — the report text is written by report() / write_checklist()."""
    readiness = asset_readiness()
    missing_mi = missing_material_instances()
    maps = existing_maps()
    return {"assets": readiness, "missing_material_instances": missing_mi,
            "material_instances_done": len(S.SOURCED_TEXTURES) - len(missing_mi),
            "maps": maps, "in_editor": unreal is not None}


def report():
    """Print the readiness report (editor console or offline stdout)
    and return the report dict."""
    rep = verify_unreal_ready()
    a = rep["assets"]
    lines = [
        "ECHO Unreal-ready report (%s)" % ("in editor" if rep["in_editor"] else "offline plan"),
        "  sourced assets: %d textures, %d models, %d HDRIs" % (a["textures"], a["models"], a["hdris"]),
        "  catalogue coverage: %d/%d (only MI_Ripple_Paper left — a torn-paper effect, not a surface)" % a["coverage"],
        "  override lines in settings.py: %d/%d sourced keys" % (a["override_lines"], a["sourced_texture_keys"]),
        "  on-disk errors: %d" % len(a["on_disk_errors"]),
        "  material instances: %d/%d created, %d to go" % (
            rep["material_instances_done"], len(S.SOURCED_TEXTURES), len(rep["missing_material_instances"])),
        "  maps: %d in the build plan" % len(rep["maps"]),
    ]
    for stage in ("slice", "slice2", "slice3", "trials"):
        entry = stage_readiness(stage)
        lines.append("  stage %-7s: %s beats, %d maps — %s" % (
            stage, entry.get("beats"), len(entry.get("maps", [])),
            entry.get("validate", "")))
    text = "\n".join(lines)
    if unreal is not None:
        try:
            unreal.log("[ECHO] " + text.replace("\n", " | "))
        except Exception:
            pass
    print(text)
    return rep


def write_checklist(path):
    """Write the laptop checklist to a file (Saved/ in the editor).
    Returns the path. One line per Material Instance to create, then
    the stage build order."""
    rep = verify_unreal_ready()
    lines = ["ECHO — Unreal laptop checklist (Docs/UNREAL-BUILD-GUIDE.md is the full guide)",
             "",
             "1. Material Instances to create (parent = project master material,",
             "   plug Diffuse / Roughness / Normal from settings.SOURCED_TEXTURES):"]
    for key in sorted(S.SOURCED_TEXTURES):
        done = mi_path(key) not in rep["missing_material_instances"]
        lines.append("   [%s] %s  ->  %s" % ("x" if done else " ", key, mi_path(key)))
    lines += ["",
              "2. Uncomment the matching line in settings.py SOURCED_MATERIAL_OVERRIDES",
              "   as each instance is created (all %d lines are present now)." % len(S.SOURCED_TEXTURES),
              "",
              "3. Build in this order (Docs/UNREAL-BUILD-GUIDE.md §2):",
              "   slice -> slice2 -> slice3 -> trials -> hub -> anchors -> historic -> rivers",
              "",
              "4. Bake lighting per map, then PIE playthrough per slice (QA cases VS-01..VS3-12).",
              "   Nothing here has run in Unreal yet — the first real screenshot comes from this step."]
    text = "\n".join(lines) + "\n"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def validate_unreal_ready():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    a = asset_readiness()
    errors.extend(a["on_disk_errors"])
    if a["coverage"] != (23, 24):
        errors.append("catalogue coverage is %s, expected (23, 24)" % (a["coverage"],))
    if a["sourced_texture_keys"] != 108:
        errors.append("sourced texture keys are %d, expected 108" % a["sourced_texture_keys"])
    if a["override_lines"] != a["sourced_texture_keys"]:
        errors.append("commented override lines are %d, sourced keys are %d — the laptop list is incomplete"
                      % (a["override_lines"], a["sourced_texture_keys"]))
    missing = set(S.SOURCED_TEXTURES) - commented_override_keys()
    if missing:
        errors.append("sourced keys with no override line: %s" % sorted(missing))
    plan = material_instance_plan()
    if len(plan) != 108 or len({p["mi_path"] for p in plan}) != 108:
        errors.append("material instance plan is %d entries, expected 108 unique" % len(plan))
    if any(not p["on_disk"] for p in plan):
        errors.append("material plan has keys whose source files are not on disk: %s"
                      % [p["key"] for p in plan if not p["on_disk"]])
    for stage in ("slice", "slice2", "slice3", "trials"):
        entry = stage_readiness(stage)
        if entry.get("error"):
            errors.append(entry["error"])
        elif not entry.get("beats"):
            errors.append("stage %s has no beats" % stage)
        elif not entry.get("maps"):
            errors.append("stage %s has no maps" % stage)
    return errors


if __name__ == "__main__":
    errs = validate_unreal_ready()
    rep = report()
    if errs:
        print("FAILED (%d):" % len(errs))
        for e in errs:
            print("  - " + e)
        raise SystemExit(1)
    print("PASSED: Unreal-ready pack — %d MIs to create, %d/%d coverage, stages %s"
          % (len(rep["missing_material_instances"]), rep["assets"]["coverage"][0],
             rep["assets"]["coverage"][1], "slice/slice2/slice3/trials"))
