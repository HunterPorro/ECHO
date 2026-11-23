"""Validator for the ECHO C++ module (code sprint 1, Nov 22, 2026).

Checks the C++ side of the project WITHOUT compiling it (there is no
Unreal toolchain on this VM). Run from the repo root:

    python3 Content/Python/echo_kit/cpp_validate.py

What it checks:
  1. ECHO.uproject lists the ECHO module (Runtime, Default phase) and
     targets Unreal 5.8.
  2. Source/ECHO.Target.cs and Source/ECHOEditor.Target.cs exist and
     name the ECHO module with the right target types.
  3. ECHO.Build.cs lists every dependency module the code uses.
  4. Every .h under Source/ECHO has a matching .cpp (same basename).
  5. Every .cpp includes its matching header.
  6. The module class is declared and IMPLEMENT_MODULE is present.
  7. No banned pattern in Source/: hard-coded absolute paths, or a
     TODO that does not carry an ECHO-CODE ticket reference.
  8. (Code sprint 2) The combat classes exist and mirror the Python
     directors: AEchoWeapon's registry holds all 14 weapons, the
     generated encounter table holds all 72 specs / 72 cover points
     / 28 maps, the character is wired to the combat component, and
     Docs/cpp-combat.md documents the three classes.

This validator is deliberately standalone: it does NOT touch
echo_validate.py, so it can run while another sprint edits the Python
directors. Exit 0 = pass, 1 = fail.
"""

import json
import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SOURCE_DIR = os.path.join(REPO_ROOT, "Source", "ECHO")
UPROJECT = os.path.join(REPO_ROOT, "ECHO.uproject")

# Modules the C++ code actually #includes from (Build.cs must list them).
REQUIRED_MODULES = ["Core", "CoreUObject", "Engine", "InputCore",
                    "EnhancedInput", "GameplayTasks", "AIModule", "UMG"]

# A TODO without a ticket reference is a promise nobody can find again.
TODO_RE = re.compile(r"TODO(?!\s*\(ECHO-CODE-\d+\))")
ABSOLUTE_PATH_RE = re.compile(r"(/Users/|/home/|C:\\|D:\\|E:\\)")

# The 14 weapons in weapons.py WEAPONS (3 registry + 11 new).
WEAPON_IDS = ("josh_pistol", "squad_rifle", "rivers_pistol",
              "far_rifle", "flare_gun", "crowbar", "smoke_canister",
              "squad_pistol", "flashlight", "squad_knife", "binoculars",
              "far_shotgun", "lockpick_set", "firemans_axe")

# The generated encounter table must mirror the Python directors:
# 72 encounter specs, 72 cover points, 28 maps.
EXPECTED_ENCOUNTER_SPECS = 72
EXPECTED_COVER_POINTS = 72
EXPECTED_COVER_MAPS = 28

ERRORS = []


def check(cond, msg):
    if not cond:
        ERRORS.append(msg)


def read_text(path):
    with open(path, encoding="utf-8-sig") as fh:
        return fh.read()


def validate_uproject():
    try:
        data = json.loads(read_text(UPROJECT))
    except Exception as exc:
        check(False, ".uproject is not valid JSON: %s" % exc)
        return
    check(data.get("EngineAssociation") == "5.8",
          ".uproject EngineAssociation is %r, expected '5.8'" % data.get("EngineAssociation"))
    modules = data.get("Modules") or []
    echo = [m for m in modules if isinstance(m, dict) and m.get("Name") == "ECHO"]
    check(len(echo) == 1, ".uproject must list exactly one ECHO module, found %d" % len(echo))
    if echo:
        check(echo[0].get("Type") == "Runtime",
              "ECHO module Type is %r, expected 'Runtime'" % echo[0].get("Type"))
        check(echo[0].get("LoadingPhase") == "Default",
              "ECHO module LoadingPhase is %r, expected 'Default'" % echo[0].get("LoadingPhase"))


def validate_targets():
    for target_file, target_type in (("ECHO.Target.cs", "TargetType.Game"),
                                     ("ECHOEditor.Target.cs", "TargetType.Editor")):
        path = os.path.join(REPO_ROOT, "Source", target_file)
        check(os.path.exists(path), "missing %s" % target_file)
        if not os.path.exists(path):
            continue
        text = read_text(path)
        check(target_type in text,
              "%s must set Type = %s" % (target_file, target_type))
        check('"ECHO"' in text,
              "%s must add the ECHO module in ExtraModuleNames" % target_file)


def validate_build_cs():
    path = os.path.join(SOURCE_DIR, "ECHO.Build.cs")
    check(os.path.exists(path), "missing Source/ECHO/ECHO.Build.cs")
    if not os.path.exists(path):
        return
    text = read_text(path)
    for module in REQUIRED_MODULES:
        check('"%s"' % module in text,
              "ECHO.Build.cs must list dependency module %s" % module)
    check("class ECHO : ModuleRules" in text,
          "ECHO.Build.cs must declare 'class ECHO : ModuleRules'")


def validate_headers_and_sources():
    headers = []
    sources = []
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith(".h"):
                headers.append(os.path.join(dirpath, name))
            elif name.endswith(".cpp"):
                sources.append(os.path.join(dirpath, name))
    check(len(headers) >= 8, "expected at least 8 C++ headers, found %d" % len(headers))
    check(len(sources) >= 8, "expected at least 8 C++ sources, found %d" % len(sources))

    source_basenames = {os.path.splitext(os.path.basename(p))[0] for p in sources}
    for header in headers:
        base = os.path.splitext(os.path.basename(header))[0]
        check(base in source_basenames,
              "header %s has no matching .cpp" % os.path.basename(header))

    # Every .cpp includes its own header (first #include is the match).
    for source in sources:
        base = os.path.splitext(os.path.basename(source))[0]
        text = read_text(source)
        includes = re.findall(r'#include\s+"([^"]+)"', text)
        check(includes and base in includes[0],
              "%s should #include its own header first, found %s"
              % (os.path.basename(source), includes[:1]))


def validate_module_registration():
    header = os.path.join(SOURCE_DIR, "Public", "ECHO.h")
    impl = os.path.join(SOURCE_DIR, "Private", "ECHO.cpp")
    check(os.path.exists(header), "missing Public/ECHO.h")
    check(os.path.exists(impl), "missing Private/ECHO.cpp")
    if os.path.exists(header):
        check("class FEchoModule" in read_text(header),
              "ECHO.h must declare FEchoModule")
    if os.path.exists(impl):
        text = read_text(impl)
        check("IMPLEMENT_MODULE(FEchoModule, ECHO)" in text,
              "ECHO.cpp must call IMPLEMENT_MODULE(FEchoModule, ECHO)")


def validate_combat_classes():
    """Code sprint 2: the combat classes mirror the Python directors.

    Checks the class declarations, the 14-weapon registry, the
    generated 72-spec / 72-cover-point encounter table, the
    character wiring, and the combat doc. It does NOT re-check the
    Python counts themselves (weapons.py / combat_fairness.py do
    that) — it checks the C++ mirror agrees with them.
    """
    types = os.path.join(SOURCE_DIR, "Public", "EchoCombatTypes.h")
    weapon_h = os.path.join(SOURCE_DIR, "Public", "EchoWeapon.h")
    weapon_cpp = os.path.join(SOURCE_DIR, "Private", "EchoWeapon.cpp")
    director_h = os.path.join(SOURCE_DIR, "Public", "EchoEncounterDirector.h")
    data_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEncounterData.cpp")
    component_h = os.path.join(SOURCE_DIR, "Public", "EchoCombatComponent.h")
    character_h = os.path.join(SOURCE_DIR, "Public", "EchoCharacter.h")

    for path in (types, weapon_h, weapon_cpp, director_h, data_cpp,
                 component_h):
        check(os.path.exists(path), "missing combat file %s" % path)

    if os.path.exists(types):
        text = read_text(types)
        for enum_name in ("EEchoDifficultyMode", "EEchoWeaponKind",
                          "EEchoEncounterKind", "EEchoEncounterState",
                          "EEchoAlertLevel"):
            check("enum class %s" % enum_name in text,
                  "EchoCombatTypes.h must declare enum class %s" % enum_name)
        for struct_name in ("FEchoWeaponData", "FEchoCoverPoint",
                            "FEchoEncounterFairness", "FEchoEncounterSpec"):
            check("struct %s" % struct_name in text,
                  "EchoCombatTypes.h must declare struct %s" % struct_name)

    if os.path.exists(weapon_h):
        check("class ECHO_API AEchoWeapon" in read_text(weapon_h),
              "EchoWeapon.h must declare 'class ECHO_API AEchoWeapon'")
    if os.path.exists(director_h):
        check("class ECHO_API AEchoEncounterDirector" in read_text(director_h),
              "EchoEncounterDirector.h must declare AEchoEncounterDirector")
        check("OnEncounterFailed" in read_text(director_h),
              "EchoEncounterDirector.h must expose the OnEncounterFailed delegate")
    if os.path.exists(component_h):
        check("class ECHO_API UEchoCombatComponent" in read_text(component_h),
              "EchoCombatComponent.h must declare UEchoCombatComponent")

    if os.path.exists(weapon_cpp):
        text = read_text(weapon_cpp)
        for wid in WEAPON_IDS:
            check('FName(TEXT("%s"))' % wid in text,
                  "EchoWeapon.cpp registry is missing weapon %s" % wid)
        check(text.count("Registry.Add(") == len(WEAPON_IDS),
              "EchoWeapon.cpp registry has %d entries, expected %d"
              % (text.count("Registry.Add("), len(WEAPON_IDS)))

    if os.path.exists(data_cpp):
        text = read_text(data_cpp)
        check(text.count("Specs.Add(") == EXPECTED_ENCOUNTER_SPECS,
              "EchoEncounterData.cpp has %d encounter specs, expected %d"
              % (text.count("Specs.Add("), EXPECTED_ENCOUNTER_SPECS))
        check(text.count("Points.Add(Point)") == EXPECTED_COVER_POINTS,
              "EchoEncounterData.cpp has %d cover points, expected %d"
              % (text.count("Points.Add(Point)"), EXPECTED_COVER_POINTS))
        check(text.count("Cover.Add(") == EXPECTED_COVER_MAPS,
              "EchoEncounterData.cpp covers %d maps, expected %d"
              % (text.count("Cover.Add("), EXPECTED_COVER_MAPS))
        check("GENERATED FILE" in text,
              "EchoEncounterData.cpp must say it is generated")

    if os.path.exists(character_h):
        text = read_text(character_h)
        check("CombatComponent" in text,
              "EchoCharacter.h must declare the CombatComponent")
        check("AttackAction" in text,
              "EchoCharacter.h must declare the AttackAction input")
        check("EquipDefaultWeapon" in text,
              "EchoCharacter.h must declare EquipDefaultWeapon")

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-combat.md")
    check(os.path.exists(doc), "missing Docs/cpp-combat.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("AEchoWeapon", "AEchoEncounterDirector",
                     "UEchoCombatComponent"):
            check(name in text,
                  "Docs/cpp-combat.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-combat.md must say the C++ is NOT compiled")


def validate_banned_patterns():
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if not (name.endswith(".h") or name.endswith(".cpp") or name.endswith(".cs")):
                continue
            path = os.path.join(dirpath, name)
            text = read_text(path)
            for lineno, line in enumerate(text.splitlines(), 1):
                if TODO_RE.search(line):
                    check(False, "%s:%d TODO without an ECHO-CODE ticket: %s"
                          % (name, lineno, line.strip()[:80]))
                if ABSOLUTE_PATH_RE.search(line):
                    check(False, "%s:%d hard-coded absolute path: %s"
                          % (name, lineno, line.strip()[:80]))


def main():
    validate_uproject()
    validate_targets()
    validate_build_cs()
    validate_headers_and_sources()
    validate_module_registration()
    validate_combat_classes()
    validate_banned_patterns()
    if ERRORS:
        print("cpp_validate: FAILED (%d error(s))" % len(ERRORS))
        for error in ERRORS:
            print("  - %s" % error)
        return 1
    print("cpp_validate: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
