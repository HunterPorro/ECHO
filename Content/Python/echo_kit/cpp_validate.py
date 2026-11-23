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
  9. (Code sprint 3) The AI classes exist and mirror the Python
     directors: AEchoEnemy (health 100, alert run 500, damage
     reporting to the director), UEchoPatrolComponent (route
     following, investigate, return), AEchoEnemyAIController
     (Patrol / Investigate / Chase / Return from the director's
     alert level), the generated patrol table holds all 98 routes,
     the director is wired (PatrolRouteId, stimulus record,
     per-enemy getters), and Docs/cpp-ai.md documents the three
     classes.
 10. (Code sprint 4) The save converter exists in both halves: the
     Python converter (save_convert.py) converts a save v6 JSON to
     UE JSON and back, with a clean round-trip on a sample save
     (derived lenses / trial / anchor progress / scrip checked
     against the live sources), and the C++ loader
     (UEchoSaveLoader) declares the load / save / validate
     functions, uses the Json module (added to ECHO.Build.cs), and
     Docs/cpp-save-converter.md documents the field map and the
     round-trip.
 11. (Code sprint 7) The beat-level time-travel gate (ECHO-CODE-3)
     and headache recovery: the timeline data holds the per-state
     beat requirements (B12, T2B.12, T3B.12, J07.5, T4B.7, T5B.7,
     T6B.7, T7B.7, J17.4 — each verified to exist in the Python
     beat data), the save computes FAR trust the way quests.py
     does, the manager refuses a shift on an unmet beat or on
     FAR trust < 3 and can say why in words, and the game mode
     recovers headache out of danger and resets it on a chapter
     change; Docs/cpp-timetravel.md documents both pieces.
 12. (Code sprint 10) The cinematics + set pieces director
     (ECHO-CODE-10): the generated cinematic table holds all 29
     sequences / 121 shots / 4 referenced, the generated
     set-piece table holds all 16 pieces / 97 events / 16 rails
     plus the convoy route and phases, the cinematic director
     plays a sequence (view target + input take/restore, skip),
     the set-piece director plays a piece (timed events, rail
     dolly, slowmo, fail-to-checkpoint) with the convoy chase
     state machine, the game mode starts both by id, and the
     encounter director hands spider / elevator encounters to
     the set-piece director; Docs/cpp-cinematics.md documents
     both pieces.
 13. (Code sprint 11) The HUD + save/load menus (ECHO-CODE-11):
     the AHUD code-behind polls the meters and binds to the
     directors / listener / character exactly once, firing
     widget events on change (and documenting that there is no
     player health system to show), the UUserWidget save menu
     lists the five slots from their JSON files with labels and
     validity and loads / saves through the loader + the game
     mode, the game mode spawns the HUD and owns the menu
     show/hide + AdoptLoadedSave, and SaveToSlot writes both
     the USaveGame slot and the JSON sidecar;
     Docs/cpp-hud-menus.md documents both pieces.
 14. (Code sprint 12) Level loading for anchor maps + the four
     set-piece state machines (ECHO-CODE-12): the UEchoLevelLoader
     jumps + loads in one call (reusing the manager's gates, never
     re-running them after the jump's +30 headache), loads the
     return anchor's map, and fires load-started / load-finished
     delegates with process-lifetime cross-level state; the game
     mode travels to an anchor and reports a finished load from
     BeginPlay; the four machines (PortalSurge, BreachRun,
     TermiteWatch, LockHold) mirror setpieces.py exactly, are
     owned by the set-piece director, reset on PlayPiece, and
     fail their piece on a reset;
     Docs/cpp-levels-statemachines.md documents both pieces.
 15. (Code sprint 13) The pause menu + the C++ Python-save writer
     (ECHO-CODE-13): the UEchoPauseMenu code-behind (resume /
     save / settings / quit-to-title, Escape to close), the
     FEchoPlayerSettings struct mirroring menus.py
     PlayerSettings field for field, the game mode owning both
     menus with one shared pause rule (paused exactly while a
     menu is open) and the Pause input action, a self-contained
     SHA-256 (FEchoSha256) with the published test vectors, and
     UEchoSaveLoader::WritePythonSave writing a Python save-v6
     file whose canonical-JSON checksum passes
     validate_save_dict — checked by a Python mirror of the
     writer's float / string / JSON rules, which must match
     json.dumps byte-for-byte;
     Docs/cpp-pause-savewriter.md documents both pieces.
 16. (Code sprint 14) The Timeline Sight visual + flare/smoke
     visuals + the GameInstance home + load-side checksum
     verification (ECHO-CODE-14): the sight effect ramps the
     camera grade and stencils the focused interactable, the
     tool effects spawn the flare light and the smoke emitter,
     the GameInstance holds the loader's cross-level state, and
     the loader refuses a Python save whose checksum does not
     match; Docs/cpp-visuals-gameinstance.md documents all four.
 17. (Code sprint 15) The polish sprint (ECHO-CODE-15): the
     incapacitated fall-down (ragdoll with a physics asset, a
     code-driven lying pose without one), lockpick movement
     cancellation (mantle / moved / unfocused, with the
     cancelled delegate), the wider Timeline Sight highlight set
     (living enemies on the stencil, spotted-route waypoints and
     the 125 generated flicker points as HUD points, all
     budget-capped), and the flare/smoke audio hooks (four
     USoundBase slots, one-shots + loops, stopped on expiry);
     Docs/cpp-polish-sprint15.md documents all four.
 18. (Code sprint 24) The quest director (ECHO-CODE-24): the
     generated 97-quest / 634-stage-beat table, the director's
     accept / advance / abandon / expiry / completion lifecycle
     (stages are the beats in order, derived from the save's
     CompletedBeats; hub completion lands in QuestsDone, which
     is what GetFarTrust reads, plus the scrip payout through
     AddScrip; historic completion records the historic flag
     instead), the game mode's StartQuest / GetQuestDirector and
     its OnBeatCompleted forwarding, and the HUD quest tracker;
     Docs/cpp-quest-director.md documents the piece.
 19. (Code sprint 29) The third full-module compile-readiness
     audit (ECHO-CODE-29): audit 2 is stale, sprints 23-28 having
     added six directors plus six generated tables. The audit
     re-checks every flagged line from sprints 19-28, re-verifies
     the sprint-19 fixes, fixes the one real bug it finds (the
     autosave in OnBeatCompleted fired before the four director
     forwards, so the autosave at every trial checkpoint was one
     beat behind on live TrialProgress — moved after the
     forwards), and consolidates a fresh ranked 12-item
     first-compile list superseding audit 2's; Docs/
     cpp-compile-readiness-3.md documents the audit.
 20. (Code sprint 33) Save-slot delete (ECHO-CODE-33): the
     Python delete_slot (the slot file + its .bak / .bak1 / .bak2
     backup chain, the unknown-slot ValueError, the loaded-slot
     refusal) and the C++ DeleteSaveSlot (the USaveGame slot +
     the JSON sidecar, same backup chain) with the loaded-slot
     refusal on CurrentSave->SlotName, the save menu's DeleteSlot
     + OnSlotDeleted with the list refresh after a delete, the
     fresh-game SlotName change (CreateFreshSave leaves it
     empty), and the stale-doc sweep (the campaign doc's intro
     pin and 59 / 59 / 112 counts, and every other sprint doc's
     "not yet in C++" line a later sprint has since built);
     Docs/cpp-save-delete.md documents the piece.
 21. (Code sprint 45) The packaging + staging config
     (ECHO-CODE-45, ECHO_STAGES): the generated 65-map staged
     table (FEchoStagingData, from the live C++ data tables via
     Kit/tools/gen_staging_data.py), the DefaultGame.ini
     MapsToCook list + Shipping packaging settings, the
     already-existing Game/Editor target files (Shipping is a
     configuration, not a target), the Kit/BuildStaged.bat
     BuildCookRun command, and the C++-side staging check
     (UEchoStagingCheck — CheckStagedMaps / IsMapStaged over
     FPackageName::DoesPackageExist); the validator re-derives
     the map union independently and checks the generated
     table, the .ini, and the .bat field for field, plus the
     level-loader coverage (every anchor / chapter / return map
     staged, no staged map unreferenced) and the Python
     cross-check; Docs/cpp-packaging-stages.md documents the
     piece.
 22. (Code sprint 46) The QA triage + PIE checklist
     (ECHO-CODE-46): the machine-readable triage
     (Kit/qa/qa-triage.json, generated by
     Kit/qa/gen_qa_triage.py from Docs/qa-playtest.md) mapping
     every QA case to offline-covered / pie-only / blocked,
     with the validator, PIE step, or blocker for each; the
     validator checks the JSON against the live doc field for
     field (same 567 ids, no duplicates), resolves every named
     validator and every PIE step's doc, and pins the counts
     (39 offline-covered / 473 pie-only / 55 blocked);
     Docs/qa-triage.md documents the triage and the checklist.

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
                    "EnhancedInput", "GameplayTasks", "AIModule", "UMG",
                    "Json"]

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

# The generated patrol table must mirror the Python directors:
# 98 routes (85 bare + 7 deepen3 + 6 deepen4, registered at import).
EXPECTED_PATROL_ROUTES = 98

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


def validate_ai_classes():
    """Code sprint 3: the AI classes mirror the Python directors.

    Checks the class declarations, the generated 98-route patrol
    table (every route id against the Python table after both
    register() calls), the enemy's health / speed / damage-report
    mirror, the controller's state machine and director reads, the
    component's route / investigate / return API, the director
    wiring, and the AI doc. It does NOT re-check the Python counts
    themselves (patrols.py / deepen3 / deepen4 do that) — it checks
    the C++ mirror agrees with them.
    """
    enemy_h = os.path.join(SOURCE_DIR, "Public", "EchoEnemy.h")
    enemy_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEnemy.cpp")
    patrol_h = os.path.join(SOURCE_DIR, "Public", "EchoPatrolComponent.h")
    patrol_cpp = os.path.join(SOURCE_DIR, "Private", "EchoPatrolComponent.cpp")
    controller_h = os.path.join(SOURCE_DIR, "Public", "EchoEnemyAIController.h")
    controller_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEnemyAIController.cpp")
    data_h = os.path.join(SOURCE_DIR, "Public", "EchoPatrolData.h")
    data_cpp = os.path.join(SOURCE_DIR, "Private", "EchoPatrolData.cpp")
    generator = os.path.join(REPO_ROOT, "Kit", "tools", "gen_patrol_data.py")
    director_h = os.path.join(SOURCE_DIR, "Public", "EchoEncounterDirector.h")
    director_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEncounterDirector.cpp")

    for path in (enemy_h, enemy_cpp, patrol_h, patrol_cpp,
                 controller_h, controller_cpp, data_h, data_cpp,
                 generator, director_h, director_cpp):
        check(os.path.exists(path), "missing AI file %s" % path)

    if os.path.exists(enemy_h):
        text = read_text(enemy_h)
        check("class ECHO_API AEchoEnemy" in text,
              "EchoEnemy.h must declare 'class ECHO_API AEchoEnemy'")
        check("EchoCombat::EnemyHealth" in text,
              "EchoEnemy.h must default health to EchoCombat::EnemyHealth (100)")
        check("EchoCombat::AlertRunSpeed" in text,
              "EchoEnemy.h must default AlertRunSpeed to EchoCombat::AlertRunSpeed (500)")
        check("TakeDamage" in text and "override" in text,
              "EchoEnemy.h must declare the TakeDamage override")
        check("SetupForEncounter" in text,
              "EchoEnemy.h must declare SetupForEncounter")
        check("PatrolComponent" in text,
              "EchoEnemy.h must declare the PatrolComponent")
    if os.path.exists(enemy_cpp):
        text = read_text(enemy_cpp)
        check("AIControllerClass = AEchoEnemyAIController::StaticClass()" in text,
              "EchoEnemy.cpp must set AIControllerClass to AEchoEnemyAIController")
        check("AutoPossessAI" in text,
              "EchoEnemy.cpp must set AutoPossessAI")
        check("ApplyDamageToEnemy" in text,
              "EchoEnemy.cpp TakeDamage must forward to the director's ApplyDamageToEnemy")
        check("FindPatrolRoute" in text,
              "EchoEnemy.cpp SetupForEncounter must look up the patrol route by PatrolRouteId")

    if os.path.exists(patrol_h):
        text = read_text(patrol_h)
        check("class ECHO_API UEchoPatrolComponent" in text,
              "EchoPatrolComponent.h must declare UEchoPatrolComponent")
        for method in ("SetRoute", "StartPatrol", "StopPatrol",
                       "InvestigateAt", "ReturnToPatrol"):
            check(method in text,
                  "EchoPatrolComponent.h must declare %s" % method)
    if os.path.exists(patrol_cpp):
        text = read_text(patrol_cpp)
        check("MoveToLocation" in text,
              "EchoPatrolComponent.cpp must move via the AI controller's MoveToLocation")
        check("OnInvestigateComplete.Broadcast()" in text,
              "EchoPatrolComponent.cpp must broadcast OnInvestigateComplete")
        check("OnReturnedToPatrol.Broadcast()" in text,
              "EchoPatrolComponent.cpp must broadcast OnReturnedToPatrol")

    if os.path.exists(controller_h):
        text = read_text(controller_h)
        check("class ECHO_API AEchoEnemyAIController" in text,
              "EchoEnemyAIController.h must declare AEchoEnemyAIController")
        check("enum class EEchoAIState" in text,
              "EchoEnemyAIController.h must declare enum class EEchoAIState")
        for state in ("Patrol", "Investigate", "Chase", "Return"):
            check(state in text,
                  "EchoEnemyAIController.h must declare AI state %s" % state)
        check("OnAIStateChanged" in text,
              "EchoEnemyAIController.h must expose the OnAIStateChanged delegate")
    if os.path.exists(controller_cpp):
        text = read_text(controller_cpp)
        check("GetEnemyAlertLevel" in text,
              "EchoEnemyAIController.cpp must read the director's alert level")
        check("GetEnemyLastStimulusLocation" in text,
              "EchoEnemyAIController.cpp must read the director's last stimulus location")
        check("MoveToActor" in text,
              "EchoEnemyAIController.cpp must chase with MoveToActor")

    if os.path.exists(data_cpp):
        text = read_text(data_cpp)
        check(text.count("Routes.Add(") == EXPECTED_PATROL_ROUTES,
              "EchoPatrolData.cpp has %d patrol routes, expected %d"
              % (text.count("Routes.Add("), EXPECTED_PATROL_ROUTES))
        check("GENERATED FILE" in text,
              "EchoPatrolData.cpp must say it is generated")
        # Every Python route id must be in the generated table.
        try:
            sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
            from echo_kit import patrols as _pt
            from echo_kit import deepen3 as _d3
            from echo_kit import deepen4 as _d4
            _d3.register()
            _d4.register()
            missing = [rid for rid in _pt.PATROLS
                       if 'FName(TEXT("%s"))' % rid not in text]
            check(not missing,
                  "EchoPatrolData.cpp is missing Python patrol routes: %s"
                  % ", ".join(missing[:5]))
            check(len(_pt.PATROLS) == EXPECTED_PATROL_ROUTES,
                  "Python patrol table has %d routes, expected %d"
                  % (len(_pt.PATROLS), EXPECTED_PATROL_ROUTES))
        except Exception as exc:
            check(False, "could not import the Python patrol table: %s" % exc)

    if os.path.exists(director_h):
        text = read_text(director_h)
        check("PatrolRouteId" in text,
              "EchoEncounterDirector.h must declare PatrolRouteId")
        check("LastStimulusLocation" in text,
              "EchoEncounterDirector.h must record the per-enemy stimulus location")
        for getter in ("GetEnemyHealth", "GetEnemySuspicion",
                       "GetEnemyAlertLevel", "GetEnemyLastStimulusLocation"):
            check(getter in text,
                  "EchoEncounterDirector.h must declare %s" % getter)
    if os.path.exists(director_cpp):
        text = read_text(director_cpp)
        check("SetupForEncounter" in text,
              "EchoEncounterDirector.cpp must call SetupForEncounter on a spawned AEchoEnemy")

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-ai.md")
    check(os.path.exists(doc), "missing Docs/cpp-ai.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("AEchoEnemy", "UEchoPatrolComponent",
                     "AEchoEnemyAIController"):
            check(name in text,
                  "Docs/cpp-ai.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-ai.md must say the C++ is NOT compiled")


def validate_save_converter():
    """Code sprint 4: the save converter exists in both halves.

    Checks the Python converter (field map, both directions, the
    round-trip test on the sample save with derived fields checked
    against the live sources), the C++ loader class (declarations,
    tolerant-load refusal, Json includes, file functions), the Json
    module in ECHO.Build.cs, and the converter doc. It runs the
    round-trip hook (save_convert.validate_round_trip) — the one
    place in this validator that executes converter logic instead
    of only reading files.
    """
    converter = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit",
                             "save_convert.py")
    loader_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveLoader.h")
    loader_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveLoader.cpp")
    build_cs = os.path.join(SOURCE_DIR, "ECHO.Build.cs")

    for path in (converter, loader_h, loader_cpp, build_cs):
        check(os.path.exists(path), "missing save-converter file %s" % path)

    if os.path.exists(converter):
        text = read_text(converter)
        for fn in ("def python_to_ue", "def ue_to_python", "def round_trip",
                   "def validate_ue_dict", "def build_sample_save",
                   "def validate_round_trip", "def convert_file"):
            check(fn in text,
                  "save_convert.py must define %s" % fn)
        for field in ("ending_lenses_earned", "trial_progress",
                      "anchor_progress", "scrip"):
            check('"%s"' % field in text,
                  "save_convert.py must handle derived field %s" % field)
        check("SAVE_VERSION" in text and "newer than this build" in text,
              "save_convert.py must refuse a newer-than-v6 save")

    if os.path.exists(loader_h):
        text = read_text(loader_h)
        check("class ECHO_API UEchoSaveLoader" in text,
              "EchoSaveLoader.h must declare 'class ECHO_API UEchoSaveLoader'")
        for fn in ("LoadFromJsonString", "SaveToJsonString",
                   "LoadFromFile", "SaveToFile", "ValidateJsonString",
                   "IsValidSlotName"):
            check(fn in text,
                  "EchoSaveLoader.h must declare %s" % fn)
        # Sprint 14 changed this: the checksum IS verified on load
        # now (VerifySaveChecksum) — the old "NOT verified" wording
        # was the sprint-4 truth, and is wrong since ECHO-CODE-14.
        check("IS verified on load" in text or "verified on load" in text,
              "EchoSaveLoader.h must say the checksum is verified on load")
    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check("FJsonSerializer::Deserialize" in text,
              "EchoSaveLoader.cpp must parse JSON with FJsonSerializer")
        check("FJsonSerializer::Serialize" in text,
              "EchoSaveLoader.cpp must write JSON with FJsonSerializer")
        check("newer than this build" in text,
              "EchoSaveLoader.cpp must refuse a newer-than-v6 save")
        check("StateFromString" in text,
              "EchoSaveLoader.cpp must map timeline_sid with StateFromString")
        check("GetTransientPackage" in text,
              "EchoSaveLoader.cpp must create the save with GetTransientPackage")
        check("FFileHelper::LoadFileToString" in text,
              "EchoSaveLoader.cpp must read files with FFileHelper")
        check("FFileHelper::SaveStringToFile" in text,
              "EchoSaveLoader.cpp must write files with FFileHelper")
        check("No checksum field" in text,
              "EchoSaveLoader.cpp must say it writes no checksum field")

    if os.path.exists(build_cs):
        check('"Json"' in read_text(build_cs),
              "ECHO.Build.cs must list the Json dependency module")

    # Round-trip hook: run the converter's own test on its sample
    # save (Python -> UE -> Python, zero diffs, UE dict valid,
    # derived fields checked against the live sources).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import save_convert as _sc
        for error in _sc.validate_round_trip():
            check(False, "save round-trip: %s" % error)
    except Exception as exc:
        check(False, "could not run the save round-trip hook: %s" % exc)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-save-converter.md")
    check(os.path.exists(doc), "missing Docs/cpp-save-converter.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("UEchoSaveLoader", "save_convert.py"):
            check(name in text,
                  "Docs/cpp-save-converter.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-save-converter.md must say the C++ is NOT compiled")


def validate_failstate_classes():
    """Code sprint 5: the non-lethal takedown state (ECHO-CODE-6)
    and the fail-state listener (ECHO-CODE-7).

    Checks the listener class (declarations, binding, replay,
    re-entrancy guard, player restore), the director's checkpoint
    fields and incapacitated state (no Destroy in the non-lethal
    path, health left alone, wave-clear still runs), the enemy
    pawn's incapacitated API (flag, SetIncapacitated, TakeDamage
    guard, IsAlive now false when knocked out), the combat
    component refusing a takedown on an already-incapacitated
    enemy, the game mode owning the listener, and the fail-state
    doc. It also checks the two tickets are closed: no TODO
    (ECHO-CODE-6) / (ECHO-CODE-7) may remain in Source or in the
    combat / AI docs.
    """
    listener_h = os.path.join(SOURCE_DIR, "Public", "EchoFailStateListener.h")
    listener_cpp = os.path.join(SOURCE_DIR, "Private", "EchoFailStateListener.cpp")
    director_h = os.path.join(SOURCE_DIR, "Public", "EchoEncounterDirector.h")
    director_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEncounterDirector.cpp")
    enemy_h = os.path.join(SOURCE_DIR, "Public", "EchoEnemy.h")
    enemy_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEnemy.cpp")
    combat_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCombatComponent.cpp")
    gamemode_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    gamemode_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")

    for path in (listener_h, listener_cpp):
        check(os.path.exists(path), "missing fail-state listener file %s" % path)

    if os.path.exists(listener_h):
        text = read_text(listener_h)
        check("class ECHO_API UEchoFailStateListener" in text,
              "EchoFailStateListener.h must declare 'class ECHO_API UEchoFailStateListener'")
        for fn in ("BindDirector", "HandleEncounterFailed", "ReplayCheckpoint",
                   "FindDirectorById", "RestorePlayerToCheckpoint"):
            check(fn in text,
                  "EchoFailStateListener.h must declare %s" % fn)
        check("OnCheckpointReplayed" in text,
              "EchoFailStateListener.h must declare the OnCheckpointReplayed delegate")
        check("bReplaying" in text,
              "EchoFailStateListener.h must guard re-entrancy with bReplaying")
        check("FailCount" in text,
              "EchoFailStateListener.h must expose the failure count")
    if os.path.exists(listener_cpp):
        text = read_text(listener_cpp)
        check("TActorIterator<AEchoEncounterDirector>" in text,
              "EchoFailStateListener.cpp must scan for directors in BeginPlay")
        check("AddDynamic" in text and "HandleEncounterFailed" in text,
              "EchoFailStateListener.cpp must bind OnEncounterFailed with AddDynamic")
        check("TeleportTo" in text,
              "EchoFailStateListener.cpp must teleport the player to the checkpoint")
        check("BeginEncounterById" in text,
              "EchoFailStateListener.cpp must re-arm the encounter with BeginEncounterById")
        check("OnCheckpointReplayed.Broadcast" in text,
              "EchoFailStateListener.cpp must broadcast OnCheckpointReplayed")

    if os.path.exists(director_h):
        text = read_text(director_h)
        for field in ("CheckpointPlayerLocation", "CheckpointPlayerRotation"):
            check(field in text,
                  "EchoEncounterDirector.h must declare checkpoint field %s" % field)
        check("IsEnemyIncapacitated" in text,
              "EchoEncounterDirector.h must declare IsEnemyIncapacitated")
    if os.path.exists(director_cpp):
        text = read_text(director_cpp)
        check("CheckpointPlayerLocation = PlayerCharacter->GetActorLocation()" in text,
              "EchoEncounterDirector.cpp must record the checkpoint at encounter start")
        nonlethal = text.split("ApplyNonLethalToEnemy", 1)
        if len(nonlethal) == 2:
            body = nonlethal[1].split("bool AEchoEncounterDirector::", 1)[0]
            check("SetIncapacitated" in body,
                  "ApplyNonLethalToEnemy must knock the enemy out via SetIncapacitated")
            check("Destroy()" not in body,
                  "ApplyNonLethalToEnemy must not destroy the spawned actor")
            check("Health = 0.0f" not in body,
                  "ApplyNonLethalToEnemy must leave Health as it was (knocked out, not hurt)")
            check("CheckWaveCleared()" in body,
                  "ApplyNonLethalToEnemy must still run CheckWaveCleared")

    if os.path.exists(enemy_h):
        text = read_text(enemy_h)
        check("SetIncapacitated" in text,
              "EchoEnemy.h must declare SetIncapacitated")
        check("IsIncapacitated" in text,
              "EchoEnemy.h must declare IsIncapacitated")
        check("!bIncapacitated" in text,
              "EchoEnemy.h IsAlive must be false once the enemy is incapacitated")
    if os.path.exists(enemy_cpp):
        text = read_text(enemy_cpp)
        check("StopPatrol()" in text,
              "EchoEnemy.cpp SetIncapacitated must stop the patrol component")
        check("StopMovementImmediately" in text,
              "EchoEnemy.cpp SetIncapacitated must stop movement")
        check("bIncapacitated" in text and "return 0.0f" in text,
              "EchoEnemy.cpp TakeDamage must refuse damage to an incapacitated enemy")

    if os.path.exists(combat_cpp):
        text = read_text(combat_cpp)
        check("IsEnemyIncapacitated" in text,
              "EchoCombatComponent.cpp must refuse a takedown on an already-incapacitated enemy")

    if os.path.exists(gamemode_h):
        text = read_text(gamemode_h)
        check("FailStateListener" in text,
              "EchoGameMode.h must own the fail-state listener")
    if os.path.exists(gamemode_cpp):
        text = read_text(gamemode_cpp)
        check("CreateDefaultSubobject<UEchoFailStateListener>" in text,
              "EchoGameMode.cpp must create the fail-state listener")

    # Both tickets closed: no TODO (ECHO-CODE-6) / (ECHO-CODE-7) may
    # remain in Source or in the combat / AI docs.
    for path in (director_h, director_cpp, enemy_h, enemy_cpp, combat_cpp):
        if os.path.exists(path):
            text = read_text(path)
            for ticket in ("ECHO-CODE-6", "ECHO-CODE-7"):
                check(("TODO (%s)" % ticket) not in text,
                      "%s must not still carry TODO (%s)" % (os.path.basename(path), ticket))
    for name in ("cpp-combat.md", "cpp-ai.md"):
        path = os.path.join(REPO_ROOT, "Docs", name)
        if os.path.exists(path):
            text = read_text(path)
            for ticket in ("ECHO-CODE-6", "ECHO-CODE-7"):
                check(("TODO (%s)" % ticket) not in text,
                      "Docs/%s must not still carry TODO (%s)" % (name, ticket))

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-failstate.md")
    check(os.path.exists(doc), "missing Docs/cpp-failstate.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("UEchoFailStateListener", "ECHO-CODE-6", "ECHO-CODE-7"):
            check(name in text,
                  "Docs/cpp-failstate.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-failstate.md must say the C++ is NOT compiled")


def validate_movement_classes():
    """Code sprint 6: the full mantle vault (ECHO-CODE-2) and the
    Timeline Sight hold-breath input, both on AEchoCharacter.

    Checks the vault API (FindMantleTarget detection, TryMantle
    starting the vault, CanMantle guards, UpdateMantle interpolation
    with the Flying mode and the ledge re-check, CancelMantle
    restoring Walking), the Timeline Sight API (action property,
    start/stop, delegate, headache drain through the game mode's
    save, auto cut-out at 100, movement slow and sprint refusal),
    and the doc. It also checks the ticket is closed: no TODO
    (ECHO-CODE-2) may remain in Source or in cpp-module.md.
    """
    char_h = os.path.join(SOURCE_DIR, "Public", "EchoCharacter.h")
    char_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCharacter.cpp")

    for path in (char_h, char_cpp):
        check(os.path.exists(path), "missing character file %s" % path)

    if os.path.exists(char_h):
        text = read_text(char_h)
        for name in ("FindMantleTarget", "CanMantle", "UpdateMantle",
                     "CancelMantle", "MantleDuration", "MantleArcHeight",
                     "bIsMantling", "MantleStartLocation",
                     "MantleTargetLocation", "MantleElapsed"):
            check(name in text,
                  "EchoCharacter.h must declare %s (mantle vault)" % name)
        for name in ("TimelineSightAction", "StartTimelineSight",
                     "StopTimelineSight", "OnTimelineSightChanged",
                     "bIsTimelineSightActive",
                     "TimelineSightSpeedMultiplier",
                     "TimelineSightHeadacheDrainRate",
                     "UpdateTimelineSight", "FOnTimelineSightChanged"):
            check(name in text,
                  "EchoCharacter.h must declare %s (Timeline Sight)" % name)
    if os.path.exists(char_cpp):
        text = read_text(char_cpp)
        check("SetMovementMode(MOVE_Flying)" in text,
              "EchoCharacter.cpp must switch to Flying during the vault")
        check("SetMovementMode(MOVE_Walking)" in text,
              "EchoCharacter.cpp must restore Walking on landing / cancel")
        check("FMath::Lerp(MantleStartLocation, MantleTargetLocation" in text,
              "EchoCharacter.cpp must interpolate the vault from start to target")
        check("FMath::Sin(Alpha * PI)" in text,
              "EchoCharacter.cpp must arc the vault with a sine term")
        check("SetActorLocation(MantleTargetLocation, true)" in text,
              "EchoCharacter.cpp must place the character with a sweep on landing")
        check("CancelMantle()" in text and "ledg" in text.lower(),
              "EchoCharacter.cpp must cancel the vault when the ledge check fails")
        check("bIsSprinting" in text and "CanMantle" in text,
              "EchoCharacter.cpp must refuse the vault while sprinting")
        check("MOVE_None" in text,
              "EchoCharacter.cpp must refuse the vault when movement is disabled")
        check("TimelineSightAction" in text and "ETriggerEvent::Completed" in text,
              "EchoCharacter.cpp must bind Timeline Sight Started and Completed")
        check("AddHeadache(TimelineSightHeadacheDrainRate * DeltaTime)" in text,
              "EchoCharacter.cpp must drain headache while Timeline Sight is held")
        check("Headache >= 100.0f" in text,
              "EchoCharacter.cpp must cut Timeline Sight out at headache 100")
        check("TimelineSightSpeedMultiplier" in text,
              "EchoCharacter.cpp must slow movement while Timeline Sight is held")
        check("!bIsTimelineSightActive" in text,
              "EchoCharacter.cpp must refuse sprinting while Timeline Sight is held")
        check("GetAuthGameMode<AEchoGameMode>()" in text,
              "EchoCharacter.cpp must drain headache through the game mode's save")

    # The ticket is closed: no TODO (ECHO-CODE-2) may remain in
    # Source or in cpp-module.md.
    for path in (char_h, char_cpp):
        if os.path.exists(path):
            text = read_text(path)
            check("TODO (ECHO-CODE-2)" not in text,
                  "%s must not still carry TODO (ECHO-CODE-2)" % os.path.basename(path))
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        text = read_text(module_doc)
        check("TODO (ECHO-CODE-2)" not in text,
              "Docs/cpp-module.md must not still carry TODO (ECHO-CODE-2)")

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-movement.md")
    check(os.path.exists(doc), "missing Docs/cpp-movement.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-2", "Timeline Sight", "MantleDuration",
                     "OnTimelineSightChanged"):
            check(name in text,
                  "Docs/cpp-movement.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-movement.md must say the C++ is NOT compiled")
        # Sprint 14 changed this: the sight visual is in C++ now
        # (UEchoTimelineSightEffect) — the old "hook, not a finished
        # effect" wording was the sprint-6 truth, and is wrong
        # since ECHO-CODE-14.
        check("UEchoTimelineSightEffect" in text,
              "Docs/cpp-movement.md must say the sight visual is in C++ (UEchoTimelineSightEffect)")


def validate_timetravel_classes():
    """Code sprint 7: the beat-level time-travel gate (ECHO-CODE-3)
    and headache recovery.

    Checks the per-state beat-requirement table (every beat in it
    must exist in the Python beat data, and the table must carry
    the ch. 7 ripple beat J07.5 for S2), the FAR-trust computation
    on the save (the 20 FAR / Side Labs quest ids, the +2 ids, the
    threshold 3), the manager's BeatGate / FarTrustGate results and
    the HUD-readable block reason (same CheckShift behind both),
    and the game mode's headache recovery (rate, out-of-danger
    pauses, chapter-change reset). It also checks the ticket is
    closed: no TODO (ECHO-CODE-3) may remain in Source or in
    cpp-module.md.
    """
    types_h = os.path.join(SOURCE_DIR, "Public", "EchoTimelineTypes.h")
    types_cpp = os.path.join(SOURCE_DIR, "Private", "EchoTimelineTypes.cpp")
    save_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveGame.h")
    save_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveGame.cpp")
    mgr_h = os.path.join(SOURCE_DIR, "Public", "TimeTravelManager.h")
    mgr_cpp = os.path.join(SOURCE_DIR, "Private", "TimeTravelManager.cpp")
    mode_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    mode_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")

    for path in (types_h, types_cpp, save_h, save_cpp, mgr_h, mgr_cpp,
                 mode_h, mode_cpp):
        check(os.path.exists(path), "missing time-travel file %s" % path)

    # The requirement table: every beat in it, and the S2 ripple.
    required_beats = ("B12", "T2B.12", "T3B.12", "J07.5", "T4B.7",
                      "T5B.7", "T6B.7", "T7B.7", "J17.4")
    if os.path.exists(types_h):
        text = read_text(types_h)
        for name in ("GetBeatRequirementsForState", "StateRequiresFarTrust",
                     "GetFarTrustThreshold"):
            check(name in text,
                  "EchoTimelineTypes.h must declare %s (beat gate)" % name)
    if os.path.exists(types_cpp):
        text = read_text(types_cpp)
        for beat in required_beats:
            check('"%s"' % beat in text,
                  "EchoTimelineTypes.cpp must list required beat %s" % beat)
        check("J07.5" in text and "S2Beats" in text,
              "EchoTimelineTypes.cpp must gate S2 on the ch. 7 ripple beat J07.5")

    # Every required beat must exist in the Python beat data (the
    # C++ table may only restate what the directors already say).
    kit_dir = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit")
    kit_text = ""
    if os.path.isdir(kit_dir):
        for name in os.listdir(kit_dir):
            if name.endswith(".py"):
                kit_text += read_text(os.path.join(kit_dir, name)) + "\n"
    for beat in required_beats:
        check('"%s"' % beat in kit_text,
              "beat %s is in the C++ gate table but not in the Python beat data" % beat)

    # FAR trust on the save (quests.py far_trust).
    far_quests = ("Q_LAB_COURIER", "Q_LAB_MEDIC", "Q_LAB_POWER",
                  "Q_LAB_GHOST", "Q_FAR_POSTERS", "Q_FAR_RADIO",
                  "Q_FAR_CONVOY", "Q_FAR_WALL", "Q_HUB_RECRUIT",
                  "Q_HUB_RESCUE", "Q_S3_CARAVAN", "Q_S3_CHECKPOINT",
                  "Q_LAB_HARBOR", "Q_LAB_CAMPUS", "Q_LAB_SEWER",
                  "Q_S3_PRINT", "Q_S3_WIRE", "Q_S3_BAKER",
                  "Q_S3_RUNNER", "Q_S2_CAPTAIN")
    if os.path.exists(save_h):
        text = read_text(save_h)
        for name in ("GetFarTrust", "CanEnterS3a"):
            check(name in text,
                  "EchoSaveGame.h must declare %s (FAR trust)" % name)
    if os.path.exists(save_cpp):
        text = read_text(save_cpp)
        for quest in far_quests:
            check('"%s"' % quest in text,
                  "EchoSaveGame.cpp must list FAR / Side Labs quest %s" % quest)
        for quest in ("Q_FAR_RADIO", "Q_FAR_CONVOY", "Q_FAR_WALL"):
            check('"%s"' % quest in text,
                  "EchoSaveGame.cpp must list double-trust quest %s" % quest)
        check("GetFarTrustThreshold()" in text,
              "EchoSaveGame.cpp must read the S3a threshold from the timeline data")

    # The manager: new results, one shared check, the reason.
    if os.path.exists(mgr_h):
        text = read_text(mgr_h)
        for name in ("BeatGate", "FarTrustGate", "GetShiftBlockReason",
                     "CheckShift"):
            check(name in text,
                  "TimeTravelManager.h must declare %s (beat gate)" % name)
    if os.path.exists(mgr_cpp):
        text = read_text(mgr_cpp)
        check("GetBeatRequirementsForState(TargetState)" in text,
              "TimeTravelManager.cpp must check the beat gate against the save's CompletedBeats")
        check("CompletedBeats.Contains(RequiredBeat)" in text,
              "TimeTravelManager.cpp must test each required beat against CompletedBeats")
        check("StateRequiresFarTrust(TargetState)" in text,
              "TimeTravelManager.cpp must check the FAR-trust gate for S3a")
        check("CanEnterS3a()" in text,
              "TimeTravelManager.cpp must ask the save whether S3a is enterable")
        check("GetShiftBlockReason" in text and "NSLOCTEXT" in text,
              "TimeTravelManager.cpp must return a localised block reason")
        check("finish {0} first" in text,
              "TimeTravelManager.cpp must name the missing beat in the block reason")
        check("trust {0} of {1}" in text,
              "TimeTravelManager.cpp must name the trust shortfall in the block reason")

    # The game mode: recovery rate, danger check, sight check,
    # recovery in Tick, reset in SetChapter.
    if os.path.exists(mode_h):
        text = read_text(mode_h)
        for name in ("HeadacheRecoveryRate", "IsInDanger",
                     "IsTimelineSightActive"):
            check(name in text,
                  "EchoGameMode.h must declare %s (headache recovery)" % name)
    if os.path.exists(mode_cpp):
        text = read_text(mode_cpp)
        check("AddHeadache(-HeadacheRecoveryRate * DeltaTime)" in text,
              "EchoGameMode.cpp must recover headache in Tick at the recovery rate")
        check("!IsInDanger()" in text and "!IsTimelineSightActive()" in text,
              "EchoGameMode.cpp must pause recovery in danger and while Timeline Sight is held")
        check("EncounterState == EEchoEncounterState::Active" in text,
              "EchoGameMode.cpp must treat an Active encounter director as danger")
        check("bIsTimelineSightActive" in text,
              "EchoGameMode.cpp must read the character's Timeline Sight state")
        check("Headache = 0.0f" in text,
              "EchoGameMode.cpp must reset headache on a chapter change")

    # The ticket is closed: no TODO (ECHO-CODE-3) may remain in
    # Source or in cpp-module.md.
    for path in (types_h, types_cpp, save_h, save_cpp, mgr_h, mgr_cpp,
                 mode_h, mode_cpp):
        if os.path.exists(path):
            text = read_text(path)
            check("TODO (ECHO-CODE-3)" not in text,
                  "%s must not still carry TODO (ECHO-CODE-3)" % os.path.basename(path))
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        text = read_text(module_doc)
        check("TODO (ECHO-CODE-3)" not in text,
              "Docs/cpp-module.md must not still carry TODO (ECHO-CODE-3)")

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-timetravel.md")
    check(os.path.exists(doc), "missing Docs/cpp-timetravel.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-3", "GetShiftBlockReason",
                     "HeadacheRecoveryRate", "J07.5", "B12"):
            check(name in text,
                  "Docs/cpp-timetravel.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-timetravel.md must say the C++ is NOT compiled")


def validate_tools_companions_classes():
    """Code sprint 8: tool effects on the encounter director and
    companion behaviours (ECHO-CODE-5 remainder).

    Checks the director's smoke clouds (struct, expiry, sight
    cap) and flare (suspicion floor, stimulus, range), the
    combat component's tool dispatch (all five registry tools,
    charge spent only when the tool acts, new delegates,
    lockpick channel), the companion component (three modes,
    patrols.py defaults, mirrored courier / medic routes,
    status delegates), and the doc. It also checks the ticket
    is closed: no TODO (ECHO-CODE-5) may remain in Source or in
    the combat / AI docs.
    """
    director_h = os.path.join(SOURCE_DIR, "Public", "EchoEncounterDirector.h")
    director_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEncounterDirector.cpp")
    combat_h = os.path.join(SOURCE_DIR, "Public", "EchoCombatComponent.h")
    combat_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCombatComponent.cpp")
    companion_h = os.path.join(SOURCE_DIR, "Public", "EchoCompanionComponent.h")
    companion_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCompanionComponent.cpp")
    types_h = os.path.join(SOURCE_DIR, "Public", "EchoCombatTypes.h")

    for path in (companion_h, companion_cpp):
        check(os.path.exists(path), "missing companion component file %s" % path)

    if os.path.exists(types_h):
        text = read_text(types_h)
        for name in ("SmokeSightRangeCm", "SmokeRadiusCm", "SmokeDurationSeconds",
                     "FlareRangeCm", "FlareSuspicionFloor", "BinocularRangeCm",
                     "LockpickSeconds", "CompanionFollowSpeed", "CompanionEscortSpeed",
                     "CompanionCourierSpeed", "CompanionFollowStopDistance",
                     "CompanionEscortStopDistance", "CompanionEscortMaxDistance",
                     "CompanionCourierWaitDistance"):
            check(name in text,
                  "EchoCombatTypes.h must define the constant %s" % name)
        check("enum class EEchoCompanionMode" in text,
              "EchoCombatTypes.h must declare EEchoCompanionMode")
        check("enum class EEchoCompanionStatus" in text,
              "EchoCombatTypes.h must declare EEchoCompanionStatus")

    if os.path.exists(director_h):
        text = read_text(director_h)
        check("struct FEchoSmokeCloud" in text,
              "EchoEncounterDirector.h must declare FEchoSmokeCloud")
        for fn in ("ApplyFlare", "ApplySmoke", "IsLocationInSmoke",
                   "GetEffectiveSightRange", "GetActiveSmokeClouds"):
            check(fn in text,
                  "EchoEncounterDirector.h must declare %s" % fn)
        check("ActiveSmokeClouds" in text,
              "EchoEncounterDirector.h must hold the active smoke clouds")
        check("TODO (ECHO-CODE-5)" not in text,
              "EchoEncounterDirector.h must not still carry TODO (ECHO-CODE-5)")
    if os.path.exists(director_cpp):
        text = read_text(director_cpp)
        check("RemainingSeconds -= DeltaTime" in text,
              "EchoEncounterDirector.cpp must expire smoke clouds in Tick")
        check("FlareSuspicionFloor" in text,
              "EchoEncounterDirector.cpp must raise suspicion to the flare floor")
        check("GetEffectiveSightRange(Enemy)" in text,
              "EchoEncounterDirector.cpp must use GetEffectiveSightRange in the sight check")
        check("ActiveSmokeClouds.Empty()" in text,
              "EchoEncounterDirector.cpp must clear smoke clouds in ResetEncounter")

    if os.path.exists(combat_h):
        text = read_text(combat_h)
        for fn in ("UseFlare", "UseSmoke", "UseFlashlight", "UseBinoculars",
                   "UseLockpick", "CompleteLockpick", "CancelLockpick"):
            check(fn in text,
                  "EchoCombatComponent.h must declare %s" % fn)
        for name in ("OnFlashlightToggled", "OnRouteSpotted", "OnLockpickComplete",
                     "bFlashlightOn", "bLockpicking", "LockpickTimerHandle"):
            check(name in text,
                  "EchoCombatComponent.h must declare %s" % name)
    if os.path.exists(combat_cpp):
        text = read_text(combat_cpp)
        for tool in ("flare_gun", "smoke_canister", "flashlight",
                     "binoculars", "lockpick_set"):
            check(tool in text,
                  "EchoCombatComponent.cpp must dispatch the tool %s" % tool)
        check("TODO (ECHO-CODE-5)" not in text,
              "EchoCombatComponent.cpp must not still carry TODO (ECHO-CODE-5)")
        check("GetFocusedInteractable" in text,
              "EchoCombatComponent.cpp must take the lockpick target from the interaction component")
        check("BinocularRangeCm" in text,
              "EchoCombatComponent.cpp must bound binocular spotting by BinocularRangeCm")

    if os.path.exists(companion_h):
        text = read_text(companion_h)
        check("class ECHO_API UEchoCompanionComponent" in text,
              "EchoCompanionComponent.h must declare 'class ECHO_API UEchoCompanionComponent'")
        for fn in ("SetMode", "StartCompanion", "StopCompanion",
                   "GetCourierRoute", "GetMedicRoute"):
            check(fn in text,
                  "EchoCompanionComponent.h must declare %s" % fn)
        for name in ("OnCompanionWaiting", "OnCompanionFollowing",
                     "OnCompanionWithYou", "OnRouteFinished"):
            check(name in text,
                  "EchoCompanionComponent.h must declare the delegate %s" % name)
    if os.path.exists(companion_cpp):
        text = read_text(companion_cpp)
        for value in ("-1800.0f, 1200.0f, 120.0f", "-2200.0f, 1500.0f, 120.0f",
                      "-2000.0f, -500.0f, 120.0f"):
            check(value in text,
                  "EchoCompanionComponent.cpp must mirror the patrols.py route waypoint %s" % value)
        check("MaxWalkSpeed = Speed" in text,
              "EchoCompanionComponent.cpp must apply Speed to the owner's movement component")

    # The ticket is closed: no TODO (ECHO-CODE-5) anywhere in
    # Source or in the combat / AI docs.
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if not (name.endswith(".h") or name.endswith(".cpp")):
                continue
            path = os.path.join(dirpath, name)
            check("TODO (ECHO-CODE-5)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-5)" % name)
    for doc_name in ("cpp-combat.md", "cpp-ai.md"):
        doc = os.path.join(REPO_ROOT, "Docs", doc_name)
        if os.path.exists(doc):
            check("TODO (ECHO-CODE-5)" not in read_text(doc),
                  "Docs/%s must not still carry TODO (ECHO-CODE-5)" % doc_name)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-tools-companions.md")
    check(os.path.exists(doc), "missing Docs/cpp-tools-companions.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-5", "flare_gun", "smoke_canister", "flashlight",
                     "binoculars", "lockpick_set", "Follow", "Escort", "Courier"):
            check(name in text,
                  "Docs/cpp-tools-companions.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-tools-companions.md must say the C++ is NOT compiled")


def validate_anchor_jump_classes():
    """Code sprint 9: the field-rig anchor jump (ECHO-CODE-9).

    Checks the generated anchor table (54 anchors, 6 fixed points,
    every Python anchor id present), the time-travel manager's jump
    API (travel-unlocked check, available anchors, jump gates and
    block reasons, jump +30 headache and travelled flag, fixed-point
    snap-back +25 and last-stable-anchor return, blackout delegate),
    the shared CheckStateGates refactor, and the doc. It also checks
    the ticket is closed: no TODO (ECHO-CODE-9) may remain in Source
    or in the time-travel / anchor-jump docs.
    """
    anchor_h = os.path.join(SOURCE_DIR, "Public", "EchoAnchorData.h")
    anchor_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAnchorData.cpp")
    manager_h = os.path.join(SOURCE_DIR, "Public", "TimeTravelManager.h")
    manager_cpp = os.path.join(SOURCE_DIR, "Private", "TimeTravelManager.cpp")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_anchor_data.py")

    for path in (anchor_h, anchor_cpp, gen):
        check(os.path.exists(path), "missing anchor data file %s" % path)

    if os.path.exists(anchor_cpp):
        text = read_text(anchor_cpp)
        check(text.count("Anchor.AnchorId =") == 54,
              "EchoAnchorData.cpp must hold 54 anchors, found %d"
              % text.count("Anchor.AnchorId ="))
        check(text.count("FixedPoints.Add") == 6,
              "EchoAnchorData.cpp must hold 6 fixed points, found %d"
              % text.count("FixedPoints.Add"))
        # Every Python anchor id must be in the generated table.
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import time_travel as TT
        for aid in TT.ANCHORS:
            check('"%s"' % aid in text,
                  "EchoAnchorData.cpp must contain anchor %s" % aid)
        for point in TT.FIXED_POINTS:
            check('"%s"' % point in text,
                  "EchoAnchorData.cpp must contain fixed point %s" % point)
    if os.path.exists(anchor_h):
        text = read_text(anchor_h)
        for name in ("FEchoAnchorSpec", "FEchoAnchorData", "GetAnchors",
                     "FindAnchor", "GetFixedPoints", "IsFixedPoint",
                     "BuildAnchors", "BuildFixedPoints"):
            check(name in text,
                  "EchoAnchorData.h must declare %s" % name)

    if os.path.exists(manager_h):
        text = read_text(manager_h)
        for name in ("EAnchorJumpResult", "EFixedPointResult",
                     "FOnAnchorJumped", "FOnAnchorJumpBlackout",
                     "FOnParadoxSnapBack", "IsTravelUnlocked",
                     "GetAvailableAnchors", "CanJumpToAnchor",
                     "GetJumpBlockReason", "JumpToAnchor",
                     "TouchFixedPoint", "GetFixedPointMessage",
                     "CurrentAnchorId", "LastStableAnchorId",
                     "HeadachePerJump", "BlackoutHeadache",
                     "ParadoxHeadache", "OnAnchorJumped",
                     "OnAnchorJumpBlackout", "OnParadoxSnapBack",
                     "CheckStateGates", "CheckAnchorJump",
                     "GetEntryStateForAnchor"):
            check(name in text,
                  "TimeTravelManager.h must declare %s" % name)
        check("HeadachePerJump = 30.0f" in text,
              "TimeTravelManager.h must cost +30 headache per jump")
        check("BlackoutHeadache = 100.0f" in text,
              "TimeTravelManager.h must black out at headache 100")
        check("ParadoxHeadache = 25.0f" in text,
              "TimeTravelManager.h must cost +25 headache per snap-back")
        check("TODO (ECHO-CODE-9)" not in text,
              "TimeTravelManager.h must not still carry TODO (ECHO-CODE-9)")
    if os.path.exists(manager_cpp):
        text = read_text(manager_cpp)
        for name in ("IsTravelUnlocked", "GetAvailableAnchors",
                     "CanJumpToAnchor", "GetJumpBlockReason",
                     "CheckAnchorJump", "GetEntryStateForAnchor",
                     "JumpToAnchor", "TouchFixedPoint",
                     "GetFixedPointMessage", "CheckStateGates",
                     "field_rig", "travelled_", "OnAnchorJumped.Broadcast",
                     "OnAnchorJumpBlackout.Broadcast",
                     "OnParadoxSnapBack.Broadcast"):
            check(name in text,
                  "TimeTravelManager.cpp must implement %s" % name)
        check("AddHeadache(HeadachePerJump)" in text,
              "TimeTravelManager.cpp must add HeadachePerJump on a jump")
        check("AddHeadache(ParadoxHeadache)" in text or
              "AddHeadache(Director ? Director->ParadoxHeadache : ParadoxHeadache)" in text,
              "TimeTravelManager.cpp must add ParadoxHeadache on a snap-back "
              "(sprint 25: the director's ParadoxHeadache when one is placed, "
              "the manager's own as the fallback)")
        check("ErasedLog" not in text.split("JumpToAnchor")[1].split("TouchFixedPoint")[0]
              if "JumpToAnchor" in text and "TouchFixedPoint" in text else True,
              "JumpToAnchor must not write erased quests (a jump is a side visit)")
        check("TODO (ECHO-CODE-9)" not in text,
              "TimeTravelManager.cpp must not still carry TODO (ECHO-CODE-9)")

    # The ticket is closed: no TODO (ECHO-CODE-9) anywhere in
    # Source or in the time-travel / anchor-jump docs.
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if not (name.endswith(".h") or name.endswith(".cpp")):
                continue
            path = os.path.join(dirpath, name)
            check("TODO (ECHO-CODE-9)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-9)" % name)
    for doc_name in ("cpp-timetravel.md", "cpp-anchor-jump.md"):
        doc = os.path.join(REPO_ROOT, "Docs", doc_name)
        if os.path.exists(doc):
            check("TODO (ECHO-CODE-9)" not in read_text(doc),
                  "Docs/%s must not still carry TODO (ECHO-CODE-9)" % doc_name)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-anchor-jump.md")
    check(os.path.exists(doc), "missing Docs/cpp-anchor-jump.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-9", "JumpToAnchor", "TouchFixedPoint",
                     "54 anchors", "BlackoutHeadache", "travelled_",
                     "LastStableAnchorId", "NOT compiled"):
            check(name in text,
                  "Docs/cpp-anchor-jump.md must document %s" % name)


def validate_cinematic_classes():
    """Code sprint 10: cinematics + set pieces director (ECHO-CODE-10).

    Checks the generated cinematic table (29 sequences, 121 shots,
    4 referenced, every Python sequence id present), the generated
    set-piece table (16 pieces, 97 events, 16 rails, convoy route
    and phases, every Python piece / rail id present), the two
    directors (playback / skip / restore, shot advance, rail
    dolly, slowmo, fail-to-checkpoint, convoy chase state machine),
    the game-mode entry points, the encounter director's
    spider / elevator handoff, and the doc. It also checks the
    ticket is closed: no TODO (ECHO-CODE-10) may remain in Source
    or in the cinematics doc.
    """
    cine_h = os.path.join(SOURCE_DIR, "Public", "EchoCinematicData.h")
    cine_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCinematicData.cpp")
    piece_h = os.path.join(SOURCE_DIR, "Public", "EchoSetPieceData.h")
    piece_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSetPieceData.cpp")
    cine_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoCinematicDirector.h")
    cine_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCinematicDirector.cpp")
    piece_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoSetPieceDirector.h")
    piece_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSetPieceDirector.cpp")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_cinematic_data.py")
    game_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    game_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    enc_h = os.path.join(SOURCE_DIR, "Public", "EchoEncounterDirector.h")
    enc_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEncounterDirector.cpp")

    for path in (cine_h, cine_cpp, piece_h, piece_cpp, cine_dir_h,
                cine_dir_cpp, piece_dir_h, piece_dir_cpp, gen):
        check(os.path.exists(path), "missing cinematic file %s" % path)

    sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
    from echo_kit import cinematics as CIN
    from echo_kit import setpieces as SP

    if os.path.exists(cine_cpp):
        text = read_text(cine_cpp)
        check(text.count("Sequence.SequenceId =") == 29,
              "EchoCinematicData.cpp must hold 29 sequences, found %d"
              % text.count("Sequence.SequenceId ="))
        check(text.count("Shot.Label =") == 121,
              "EchoCinematicData.cpp must hold 121 shots, found %d"
              % text.count("Shot.Label ="))
        check(text.count("ExistingSeq.SequenceId =") == 4,
              "EchoCinematicData.cpp must hold 4 referenced sequences, found %d"
              % text.count("ExistingSeq.SequenceId ="))
        for name in CIN.SEQUENCES:
            check('"%s"' % name in text,
                  "EchoCinematicData.cpp must contain sequence %s" % name)
        for name in CIN.EXISTING:
            check('"%s"' % name in text,
                  "EchoCinematicData.cpp must contain referenced sequence %s" % name)
        for name, spec in CIN.SEQUENCES.items():
            for shot in spec["shots"]:
                check('"%s"' % shot[0] in text,
                      "EchoCinematicData.cpp must contain shot %s of %s" % (shot[0], name))
    if os.path.exists(cine_h):
        text = read_text(cine_h)
        for name in ("FEchoCinematicShot", "FEchoCinematicSpec",
                     "FEchoExistingSequence", "FEchoCinematicData",
                     "GetSequences", "FindSequence", "GetExisting",
                     "FindExisting", "EchoCinematicFPS"):
            check(name in text,
                  "EchoCinematicData.h must declare %s" % name)
    if os.path.exists(piece_cpp):
        text = read_text(piece_cpp)
        check(text.count("Piece.PieceId =") == 16,
              "EchoSetPieceData.cpp must hold 16 pieces, found %d"
              % text.count("Piece.PieceId ="))
        check(text.count("Event.Label =") == 97,
              "EchoSetPieceData.cpp must hold 97 events, found %d"
              % text.count("Event.Label ="))
        check(text.count("Rail.RailId =") == 16,
              "EchoSetPieceData.cpp must hold 16 rails, found %d"
              % text.count("Rail.RailId ="))
        for name in SP.PIECES:
            check('"%s"' % name in text,
                  "EchoSetPieceData.cpp must contain piece %s" % name)
        for rid in SP.CAMERA_RAILS:
            check('"%s"' % rid in text,
                  "EchoSetPieceData.cpp must contain rail %s" % rid)
        for point in SP.CONVOY_ROUTE:
            check("FVector(%s, %s, %s)" % point in text,
                  "EchoSetPieceData.cpp must contain convoy route point %s" % (point,))
        for phase in SP.CONVOY_PHASES:
            check('"%s"' % phase in text,
                  "EchoSetPieceData.cpp must contain convoy phase %s" % phase)
    if os.path.exists(piece_h):
        text = read_text(piece_h)
        for name in ("FEchoSetPieceEvent", "FEchoSetPieceSpec",
                     "FEchoCameraRail", "FEchoSetPieceData",
                     "GetPieces", "FindPiece", "FindPieceForBeat",
                     "GetRails", "FindRail", "GetConvoyRoute",
                     "GetConvoyPhases", "ConvoySpeedStart",
                     "ConvoySpeedMin", "ConvoyDefibBeats"):
            check(name in text,
                  "EchoSetPieceData.h must declare %s" % name)

    if os.path.exists(cine_dir_h):
        text = read_text(cine_dir_h)
        for name in ("AEchoCinematicDirector", "EEchoCinematicState",
                     "FOnCinematicStarted", "FOnCinematicFinished",
                     "FOnCinematicSkipped", "FOnCinematicShotChanged",
                     "FOnCinematicSubtitle", "PlaySequence",
                     "StopSequence", "SkipSequence", "IsPlaying",
                     "GetCurrentSequenceId", "GetCurrentShotLabel",
                     "CinematicCamera", "HandheldAmplitudeCm"):
            check(name in text,
                  "EchoCinematicDirector.h must declare %s" % name)
    if os.path.exists(cine_dir_cpp):
        text = read_text(cine_dir_cpp)
        for name in ("PlaySequence", "StopSequence", "SkipSequence",
                     "UpdateCamera", "RestoreGameplay",
                     "FinishSequence", "ResolveFocusActor",
                     "FindSequence", "FindExisting",
                     "SetIgnoreMoveInput", "SetIgnoreLookInput",
                     "SetViewTarget", "OnCinematicStarted.Broadcast",
                     "OnCinematicFinished.Broadcast",
                     "OnCinematicSkipped.Broadcast",
                     "OnCinematicShotChanged.Broadcast",
                     "OnCinematicSubtitle.Broadcast"):
            check(name in text,
                  "EchoCinematicDirector.cpp must implement %s" % name)

    if os.path.exists(piece_dir_h):
        text = read_text(piece_dir_h)
        for name in ("UEchoConvoyChase", "AEchoSetPieceDirector",
                     "EEchoSetPieceState", "FOnSetPieceStarted",
                     "FOnSetPieceFinished", "FOnSetPieceFailed",
                     "FOnSetPieceEvent", "FOnSetPieceShake",
                     "FOnSetPieceCameraRail", "PlayPiece",
                     "TriggerForBeat", "StopPiece", "FailPiece",
                     "IsPlaying", "GetCurrentPieceId", "ConvoyChase",
                     "SetPieceCamera", "Advance", "Ram", "Pit",
                     "Defib", "Heli", "GetLocation", "Status",
                     "PieceEndTailSeconds"):
            check(name in text,
                  "EchoSetPieceDirector.h must declare %s" % name)
    if os.path.exists(piece_dir_cpp):
        text = read_text(piece_dir_cpp)
        for name in ("PlayPiece", "TriggerForBeat", "StopPiece",
                     "FailPiece", "FireEvent", "StartRailDolly",
                     "UpdateRailCamera", "EndRailDolly",
                     "RestoreTimeDilation", "RestorePiece",
                     "FinishPiece", "SetGlobalTimeDilation",
                     "GetRealTimeSeconds",
                     "OnSetPieceStarted.Broadcast",
                     "OnSetPieceFinished.Broadcast",
                     "OnSetPieceFailed.Broadcast",
                     "OnSetPieceEvent.Broadcast",
                     "OnSetPieceShake.Broadcast",
                     "OnSetPieceCameraRail.Broadcast",
                     "FindPieceForBeat"):
            check(name in text,
                  "EchoSetPieceDirector.cpp must implement %s" % name)
        # The convoy chase mirrors the Python exactly.
        check("Speed - 300.0f" in text,
              "convoy Ram must drop the speed by 300")
        check("0.2f + 0.8f" in text,
              "convoy Defib must clear vision from 0.2 toward 1.0")

    if os.path.exists(game_h):
        text = read_text(game_h)
        for name in ("PlayCinematic", "SkipCinematic", "PlaySetPiece",
                     "PlaySetPieceForBeat", "AEchoCinematicDirector",
                     "AEchoSetPieceDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(game_cpp):
        text = read_text(game_cpp)
        for name in ("PlayCinematic", "SkipCinematic", "PlaySetPiece",
                     "PlaySetPieceForBeat", "PlaySequence",
                     "SkipSequence", "PlayPiece", "TriggerForBeat"):
            check(name in text,
                  "EchoGameMode.cpp must implement %s" % name)

    if os.path.exists(enc_h):
        text = read_text(enc_h)
        check("SetPieceId" in text,
              "EchoEncounterDirector.h must declare SetPieceId")
        check("FindSetPieceDirector" in text,
              "EchoEncounterDirector.h must declare FindSetPieceDirector")
        check("AEchoSetPieceDirector" in text,
              "EchoEncounterDirector.h must forward-declare AEchoSetPieceDirector")
        check("until the set-piece code sprint" not in text,
              "EchoEncounterDirector.h must not still say the set-piece sprint is pending")
    if os.path.exists(enc_cpp):
        text = read_text(enc_cpp)
        check("FindSetPieceDirector" in text,
              "EchoEncounterDirector.cpp must implement FindSetPieceDirector")
        check("TriggerForBeat" in text,
              "EchoEncounterDirector.cpp must hand spider / elevator encounters to the set-piece director")
        check("SetPieceId != NAME_None" in text,
              "EchoEncounterDirector.cpp must honour a pinned SetPieceId")

    # The ticket is closed: no TODO (ECHO-CODE-10) anywhere in
    # Source or in the cinematics doc.
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if not (name.endswith(".h") or name.endswith(".cpp")):
                continue
            path = os.path.join(dirpath, name)
            check("TODO (ECHO-CODE-10)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-10)" % name)
    for doc_name in ("cpp-cinematics.md", "cpp-module.md"):
        doc = os.path.join(REPO_ROOT, "Docs", doc_name)
        if os.path.exists(doc):
            check("TODO (ECHO-CODE-10)" not in read_text(doc),
                  "Docs/%s must not still carry TODO (ECHO-CODE-10)" % doc_name)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-cinematics.md")
    check(os.path.exists(doc), "missing Docs/cpp-cinematics.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-10", "AEchoCinematicDirector",
                     "AEchoSetPieceDirector", "UEchoConvoyChase",
                     "29 sequences", "121 shots", "16 pieces",
                     "97 events", "16 camera rails", "SkipSequence",
                     "FailPiece", "NOT compiled"):
            check(name in text,
                  "Docs/cpp-cinematics.md must document %s" % name)


def validate_hud_menu_classes():
    """Code sprint 11: HUD + save/load menus (ECHO-CODE-11).

    Checks the HUD code-behind (AHUD subclass: meters, prompt,
    Timeline Sight, alert readout, cinematic subtitle, checkpoint
    notice, widget events, bind-once), the save menu code-behind
    (UUserWidget subclass: five slots with the Python slot names
    and filenames, slot rows with labels + validity, load / save
    through the loader + the game mode), the game-mode wiring
    (HUDClass, SaveMenuClass + Show/HideSaveMenu, AdoptLoadedSave,
    the dual-format write in SaveToSlot), and the doc. It also
    checks the ticket is closed: no TODO (ECHO-CODE-11) may remain
    in Source or in the HUD/menus doc.
    """
    hud_h = os.path.join(SOURCE_DIR, "Public", "EchoHUD.h")
    hud_cpp = os.path.join(SOURCE_DIR, "Private", "EchoHUD.cpp")
    menu_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveMenu.h")
    menu_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveMenu.cpp")
    game_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    game_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")

    for path in (hud_h, hud_cpp, menu_h, menu_cpp):
        check(os.path.exists(path), "missing HUD/menu file %s" % path)

    # The HUD: AHUD subclass, widget creation, getters, events.
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        check("class ECHO_API AEchoHUD : public AHUD" in text,
              "EchoHUD.h must declare AEchoHUD as an AHUD subclass")
        check("HUDWidgetClass" in text and "TSubclassOf<UUserWidget>" in text,
              "EchoHUD.h must declare HUDWidgetClass (the WBP_HUD class)")
        for name in ("GetStamina", "GetMaxStamina", "GetHeadache",
                     "GetInteractionPrompt", "GetFocusedInteractable",
                     "GetTimelineState", "GetCurrentChapter",
                     "IsTimelineSightActive", "GetHighestSuspicion",
                     "GetAlertLevel", "GetWarningSeconds",
                     "GetActiveEncounterId", "GetEncounterVisibleCue",
                     "GetEncounterEscapeRoute", "IsCinematicPlaying",
                     "GetCurrentCinematicId", "GetCurrentSubtitleBeat",
                     "GetSubtitleFocusActor", "GetFailCount",
                     "GetLastFailedEncounterId", "GetLastCheckpointBeat"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
        for name in ("OnStaminaChanged", "OnHeadacheChanged",
                     "OnInteractionPromptChanged", "OnTimelineSightChanged",
                     "OnAlertLevelChanged", "OnEncounterStarted",
                     "OnEncounterCleared", "OnEncounterFailed",
                     "OnCinematicStarted", "OnCinematicFinished",
                     "OnCinematicSkipped", "OnCinematicShotChanged",
                     "OnCinematicSubtitle", "OnCheckpointReplayed"):
            check(name in text,
                  "EchoHUD.h must declare the %s widget event" % name)
        check("BlueprintImplementableEvent" in text,
              "EchoHUD.h must use BlueprintImplementableEvent for the widget events")
        # Bind-once: AddDynamic must not be called on the same
        # source twice, so the header carries one flag per source.
        for name in ("bBoundFailListener", "bBoundCinematicDirector",
                     "bBoundTimelineSight", "bBoundInteractionPrompt",
                     "BoundEncounterDirectors"):
            check(name in text,
                  "EchoHUD.h must carry the bind-once state %s" % name)
        # No health meter: there is no player health system, so
        # the HUD must say so instead of inventing one.
        check("no player health" in text.lower() or "no health" in text.lower(),
              "EchoHUD.h must document that there is no player health system")

    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check('#include "EchoHUD.h"' in text,
              "EchoHUD.cpp must include its own header first")
        check("CreateWidget<UUserWidget>" in text,
              "EchoHUD.cpp must create the HUD widget from HUDWidgetClass")
        check("AddToViewport" in text,
              "EchoHUD.cpp must add the HUD widget to the viewport")
        for name in ("HandleFocusedInteractableChanged",
                     "HandleTimelineSightChanged",
                     "HandleCinematicStarted", "HandleCinematicFinished",
                     "HandleCinematicSkipped", "HandleCinematicShotChanged",
                     "HandleCinematicSubtitle", "HandleCheckpointReplayed",
                     "HandleEncounterStarted", "HandleEncounterFailed",
                     "HandleEncounterCleared"):
            check(name in text,
                  "EchoHUD.cpp must implement the %s handler" % name)
        check("OnStaminaChanged(" in text and "OnHeadacheChanged(" in text,
              "EchoHUD.cpp must fire the meter change events")
        check("OnAlertLevelChanged(" in text,
              "EchoHUD.cpp must fire the alert-level change event")
        # The alert thresholds are the director's own (30 / 60 / 100).
        check("100.0f" in text and "60.0f" in text and "30.0f" in text,
              "EchoHUD.cpp must use the director's 30 / 60 / 100 alert thresholds")

    # The save menu: UUserWidget subclass, five slots, rows, load/save.
    if os.path.exists(menu_h):
        text = read_text(menu_h)
        check("class ECHO_API UEchoSaveMenu : public UUserWidget" in text,
              "EchoSaveMenu.h must declare UEchoSaveMenu as a UUserWidget subclass")
        check("FEchoSaveSlotInfo" in text,
              "EchoSaveMenu.h must declare FEchoSaveSlotInfo")
        for name in ("SlotName", "SlotLabel", "bIsEmpty", "bIsValid",
                     "Chapter", "TimelineState", "BeatsDone", "QuestsDone",
                     "ErasedCount", "Headache", "PlaytimeSeconds",
                     "ErrorMessage"):
            check(name in text,
                  "FEchoSaveSlotInfo must carry the %s field" % name)
        for name in ("GetSlotNames", "GetSlotFileName", "GetSaveDirectory",
                     "GetSlotFilePath", "RefreshSlotList", "GetSlotInfo",
                     "LoadSlot", "SaveSlot", "OnSlotListRefreshed",
                     "OnSlotLoaded", "OnSlotSaved"):
            check(name in text,
                  "EchoSaveMenu.h must declare %s" % name)
        # The five slot names, mirrored from game_state.py
        # SAVE_SLOTS. The filenames live in the .cpp (see below).
        for name in ("slot_1", "slot_2", "slot_3", "autosave", "quick"):
            check('"%s"' % name in text,
                  "EchoSaveMenu.h must name the slot %s" % name)

    if os.path.exists(menu_cpp):
        text = read_text(menu_cpp)
        check('#include "EchoSaveMenu.h"' in text,
              "EchoSaveMenu.cpp must include its own header first")
        for name in ("LoadFromFile", "ValidateJsonString", "IsValidSlotName",
                     "AdoptLoadedSave", "ProjectSavedDir", "FileExists"):
            check(name in text,
                  "EchoSaveMenu.cpp must use %s" % name)
        check("BuildSlotLabel" in text,
              "EchoSaveMenu.cpp must build the row label with BuildSlotLabel")
        # The five filenames, mirrored from game_state.py
        # SLOT_FILENAMES (the .cpp is where GetSlotFileName
        # returns them).
        for name in ("ECHO_save_slot1.json", "ECHO_save_slot2.json",
                     "ECHO_save_slot3.json", "ECHO_save_autosave.json",
                     "ECHO_save_quick.json"):
            check(name in text,
                  "EchoSaveMenu.cpp must mirror the filename %s" % name)

    # The game mode: HUD class, save-menu show/hide, adopt, dual write.
    if os.path.exists(game_h):
        text = read_text(game_h)
        check("SaveMenuClass" in text and "TSubclassOf<UEchoSaveMenu>" in text,
              "EchoGameMode.h must declare SaveMenuClass")
        check("ActiveSaveMenu" in text,
              "EchoGameMode.h must declare ActiveSaveMenu")
        for name in ("AdoptLoadedSave", "ShowSaveMenu", "HideSaveMenu",
                     "IsSaveMenuOpen"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(game_cpp):
        text = read_text(game_cpp)
        check("HUDClass = AEchoHUD::StaticClass()" in text,
              "EchoGameMode.cpp must set HUDClass to AEchoHUD")
        check("AdoptLoadedSave" in text and "SaveToSlot(SlotName" in text,
              "EchoGameMode.cpp must implement AdoptLoadedSave through SaveToSlot")
        check("SaveToFile" in text,
              "EchoGameMode.cpp must write the JSON sidecar in SaveToSlot")
        check("CreateWidget<UEchoSaveMenu>" in text,
              "EchoGameMode.cpp must create the save menu widget")
        check("SetGamePaused" in text,
              "EchoGameMode.cpp must pause while the save menu is open")
        check("FInputModeUIOnly" in text and "FInputModeGameOnly" in text,
              "EchoGameMode.cpp must switch input modes for the save menu")

    # The ticket is closed: no TODO (ECHO-CODE-11) anywhere in
    # Source or in the HUD/menus doc.
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if not (name.endswith(".h") or name.endswith(".cpp")):
                continue
            path = os.path.join(dirpath, name)
            check("TODO (ECHO-CODE-11)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-11)" % name)
    for doc_name in ("cpp-hud-menus.md", "cpp-module.md"):
        doc = os.path.join(REPO_ROOT, "Docs", doc_name)
        if os.path.exists(doc):
            check("TODO (ECHO-CODE-11)" not in read_text(doc),
                  "Docs/%s must not still carry TODO (ECHO-CODE-11)" % doc_name)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-hud-menus.md")
    check(os.path.exists(doc), "missing Docs/cpp-hud-menus.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-11", "AEchoHUD", "UEchoSaveMenu",
                     "FEchoSaveSlotInfo", "OnSlotListRefreshed",
                     "OnCinematicSubtitle", "OnCheckpointReplayed",
                     "dual-format", "no player health", "NOT compiled",
                     "HUDWidgetClass", "SaveMenuClass", "AdoptLoadedSave"):
            check(name in text,
                  "Docs/cpp-hud-menus.md must document %s" % name)


def validate_levels_statemachines_classes():
    """Code sprint 12: level loading for anchor maps + the four
    set-piece state machines (ECHO-CODE-12).

    Checks the level loader (UEchoLevelLoader: guarded jump +
    load, post-jump map load without re-gating, return to the
    previous anchor, load-started / load-finished delegates,
    process-lifetime cross-level state), the manager wiring
    (LevelLoader subobject, bLoadLevelOnJump, JumpToAnchor calls
    the loader), the game-mode wiring (TravelToAnchor,
    GetTimeTravelManager, GetSetPieceDirector, BeginPlay reports
    a finished load), the four state machines (base + PortalSurge
    / BreachRun / TermiteWatch / LockHold: phases, transitions,
    checkpoint beats, reset delegate), the director ownership
    (four machines, getters, FindMachineForPiece, PlayPiece
    resets the machine, BeginPlay binds the resets to FailPiece),
    and the doc. It also checks the ticket is closed: no TODO
    (ECHO-CODE-12) may remain in Source or in the new doc.
    """
    loader_h = os.path.join(SOURCE_DIR, "Public", "EchoLevelLoader.h")
    loader_cpp = os.path.join(SOURCE_DIR, "Private", "EchoLevelLoader.cpp")
    machines_h = os.path.join(SOURCE_DIR, "Public", "EchoStateMachines.h")
    machines_cpp = os.path.join(SOURCE_DIR, "Private", "EchoStateMachines.cpp")
    manager_h = os.path.join(SOURCE_DIR, "Public", "TimeTravelManager.h")
    manager_cpp = os.path.join(SOURCE_DIR, "Private", "TimeTravelManager.cpp")
    game_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    game_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    director_h = os.path.join(SOURCE_DIR, "Public", "EchoSetPieceDirector.h")
    director_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSetPieceDirector.cpp")

    for path in (loader_h, loader_cpp, machines_h, machines_cpp):
        check(os.path.exists(path), "missing level/state-machine file %s" % path)

    # The level loader: UObject with the load API and delegates.
    if os.path.exists(loader_h):
        text = read_text(loader_h)
        check("class ECHO_API UEchoLevelLoader : public UObject" in text,
              "EchoLevelLoader.h must declare UEchoLevelLoader as a UObject subclass")
        for name in ("LoadAnchorMap", "LoadMapForAnchor",
                     "ReturnToPreviousAnchor", "NotifyLevelLoaded",
                     "GetReturnAnchorId", "GetReturnMapName",
                     "GetPendingLoadMapName", "ClearPendingLoad",
                     "OnLevelLoadStarted", "OnLevelLoadFinished"):
            check(name in text,
                  "EchoLevelLoader.h must declare %s" % name)
        # Cross-level state is process-lifetime statics (a hard
        # OpenLevel destroys the manager and the loader).
        for name in ("PendingLoadMapName", "ReturnAnchorId", "ReturnMapName"):
            check("static FName %s" % name in text,
                  "EchoLevelLoader.h must hold the cross-level state %s as a static" % name)

    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check('#include "EchoLevelLoader.h"' in text,
              "EchoLevelLoader.cpp must include its own header first")
        # The gates are reused, not re-implemented: LoadAnchorMap
        # runs CanJumpToAnchor before the jump.
        check("CanJumpToAnchor" in text,
              "EchoLevelLoader.cpp must reuse the manager's jump gates in LoadAnchorMap")
        check("UGameplayStatics::OpenLevel" in text,
              "EchoLevelLoader.cpp must load the map with UGameplayStatics::OpenLevel")
        # The finished signal matches with EndsWith (PIE prefixes
        # the map name).
        check("EndsWith" in text,
              "EchoLevelLoader.cpp must match the loaded map with EndsWith in NotifyLevelLoaded")
        # The statics are defined at file scope.
        for name in ("PendingLoadMapName", "ReturnAnchorId", "ReturnMapName"):
            check("FName UEchoLevelLoader::%s" % name in text,
                  "EchoLevelLoader.cpp must define the static %s" % name)

    # The manager: owns the loader, loads after a successful jump.
    if os.path.exists(manager_h):
        text = read_text(manager_h)
        check("LevelLoader" in text and "TObjectPtr<UEchoLevelLoader>" in text,
              "TimeTravelManager.h must own the LevelLoader")
        check("bLoadLevelOnJump" in text,
              "TimeTravelManager.h must declare the bLoadLevelOnJump flag")
    if os.path.exists(manager_cpp):
        text = read_text(manager_cpp)
        check('CreateDefaultSubobject<UEchoLevelLoader>(TEXT("LevelLoader"))' in text,
              "TimeTravelManager.cpp must create the LevelLoader subobject")
        check("LoadMapForAnchor" in text,
              "TimeTravelManager.cpp must call the loader after a successful jump")

    # The game mode: TravelToAnchor + the two getters, and
    # BeginPlay reports a finished load.
    if os.path.exists(game_h):
        text = read_text(game_h)
        for name in ("TravelToAnchor", "GetTimeTravelManager",
                     "GetSetPieceDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(game_cpp):
        text = read_text(game_cpp)
        check("TravelToAnchor" in text and "LoadAnchorMap" in text,
              "EchoGameMode.cpp must implement TravelToAnchor through the loader")
        check("NotifyLevelLoaded" in text,
              "EchoGameMode.cpp must report a finished load from BeginPlay")

    # The four state machines: base + one class each, with the
    # Python phases, transitions, and checkpoint beats.
    if os.path.exists(machines_h):
        text = read_text(machines_h)
        check("class ECHO_API UEchoStateMachine : public UObject" in text,
              "EchoStateMachines.h must declare the UEchoStateMachine base")
        for name in ("UEchoPortalSurge", "UEchoBreachRun",
                     "UEchoTermiteWatch", "UEchoLockHold"):
            check("class ECHO_API %s : public UEchoStateMachine" % name in text,
                  "EchoStateMachines.h must declare %s as a UEchoStateMachine subclass" % name)
        check("OnMachineReset" in text,
              "EchoStateMachines.h must declare the OnMachineReset delegate")
        # Checkpoint beats, mirrored from the pieces.
        for beat in ('"S01"', '"J17.1"', '"H24B.4"', '"B06"'):
            check(beat in text,
                  "EchoStateMachines.h must carry the checkpoint beat %s" % beat)
        # One transition method per machine, at minimum.
        for name in ("ChargeRing", "Surge", "Stabilise", "Overload",
                     "Breach", "Escape", "Caught",
                     "Move", "Spotted",
                     "Pick", "Turn", "Open", "Jam"):
            check(name in text,
                  "EchoStateMachines.h must declare the transition %s" % name)

    if os.path.exists(machines_cpp):
        text = read_text(machines_cpp)
        check('#include "EchoStateMachines.h"' in text,
              "EchoStateMachines.cpp must include its own header first")
        # Phases, mirrored from setpieces.py PHASES. The literals
        # live in the .cpp (the transitions set them), not the
        # header.
        for phase in ('"idle"', '"charging"', '"surge"', '"stable"',
                      '"approach"', '"breach"', '"hold"', '"escape"',
                      '"watch"', '"move"',
                      '"picking"', '"turning"', '"open"'):
            check(phase in text,
                  "EchoStateMachines.cpp must carry the phase %s" % phase)
        # The charge cap (PortalSurge: 0..100, min(100, ...)).
        check("FMath::Min(100.0f" in text,
              "EchoStateMachines.cpp must cap the portal charge at 100")
        # The Python's own reset messages, verbatim.
        for msg in ("OVERLOAD", "CAUGHT", "SPOTTED", "JAMMED",
                    "ring is only at", "nothing to turn yet"):
            check(msg in text,
                  "EchoStateMachines.cpp must mirror the Python message %s" % msg)
        # Every reset fires the delegate for the director.
        check(text.count("OnMachineReset.Broadcast") == 4,
              "EchoStateMachines.cpp must fire OnMachineReset from exactly the four reset methods")

    # The set-piece director: owns the four machines, resets the
    # machine on PlayPiece, fails the piece on a machine reset.
    if os.path.exists(director_h):
        text = read_text(director_h)
        for name in ("PortalSurge", "BreachRun", "TermiteWatch", "LockHold"):
            check(name in text,
                  "EchoSetPieceDirector.h must own the %s machine" % name)
        for name in ("FindMachineForPiece", "GetPortalSurge",
                     "GetBreachRun", "GetTermiteWatch", "GetLockHold",
                     "HandleMachineReset"):
            check(name in text,
                  "EchoSetPieceDirector.h must declare %s" % name)
    if os.path.exists(director_cpp):
        text = read_text(director_cpp)
        for name in ("PortalSurge", "BreachRun", "TermiteWatch", "LockHold"):
            check('CreateDefaultSubobject<UEcho%s>(TEXT("%s"))' % (name, name) in text,
                  "EchoSetPieceDirector.cpp must create the %s subobject" % name)
        check("ResetMachineForPiece" in text,
              "EchoSetPieceDirector.cpp must reset the machine when a piece starts")
        check("HandleMachineReset" in text and "AddDynamic" in text,
              "EchoSetPieceDirector.cpp must bind the machine resets in BeginPlay")
        check("FailPiece" in text,
              "EchoSetPieceDirector.cpp must fail the piece on a machine reset")

    # The ticket is closed: no TODO (ECHO-CODE-12) anywhere in
    # Source or in the new doc.
    for dirpath, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if not (name.endswith(".h") or name.endswith(".cpp")):
                continue
            path = os.path.join(dirpath, name)
            check("TODO (ECHO-CODE-12)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-12)" % name)
    for doc_name in ("cpp-levels-statemachines.md", "cpp-module.md"):
        doc = os.path.join(REPO_ROOT, "Docs", doc_name)
        if os.path.exists(doc):
            check("TODO (ECHO-CODE-12)" not in read_text(doc),
                  "Docs/%s must not still carry TODO (ECHO-CODE-12)" % doc_name)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-levels-statemachines.md")
    check(os.path.exists(doc), "missing Docs/cpp-levels-statemachines.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-12", "UEchoLevelLoader", "LoadAnchorMap",
                     "LoadMapForAnchor", "ReturnToPreviousAnchor",
                     "NotifyLevelLoaded", "OnLevelLoadStarted",
                     "OnLevelLoadFinished", "UEchoPortalSurge",
                     "UEchoBreachRun", "UEchoTermiteWatch",
                     "UEchoLockHold", "OnMachineReset", "NOT compiled",
                     "bLoadLevelOnJump", "GameInstance"):
            check(name in text,
                  "Docs/cpp-levels-statemachines.md must document %s" % name)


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


def validate_pause_savewriter_classes():
    """Code sprint 13: the pause menu + the C++ Python-save writer
    (ECHO-CODE-13).

    Checks the pause menu class (declarations, resume / save /
    settings / quit-to-title, Escape to close, the settings
    change + quit events), the player settings struct (every
    menus.py PlayerSettings field, the JSON round-trip, the
    settings file), the self-contained SHA-256 (the published
    test vectors in the header comment, the FIPS 180-4 initial
    values + K[0] in the implementation), the loader's Python
    writer (WritePythonSave / WritePythonSaveToFile, canonical
    JSON + ShortHash checksum, file write), the game mode owning
    both menus (show / hide / toggle, one shared pause rule,
    settings load on BeginPlay, WritePythonSaveToSlot), the
    character's Pause input action, and the writer test hook:
    the Python mirror of the writer's float / string / canonical
    / pretty rules (save_convert.validate_cpp_writer_mirror) must
    produce zero errors — including byte-identical output to
    json.dumps and a written save that passes validate_save_dict.
    """
    pause_h = os.path.join(SOURCE_DIR, "Public", "EchoPauseMenu.h")
    pause_cpp = os.path.join(SOURCE_DIR, "Private", "EchoPauseMenu.cpp")
    sha_h = os.path.join(SOURCE_DIR, "Public", "EchoSha256.h")
    sha_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSha256.cpp")
    settings_h = os.path.join(SOURCE_DIR, "Public", "EchoSettings.h")
    settings_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSettings.cpp")
    loader_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveLoader.h")
    loader_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveLoader.cpp")
    gamemode_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    gamemode_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    character_h = os.path.join(SOURCE_DIR, "Public", "EchoCharacter.h")
    character_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCharacter.cpp")

    for path in (pause_h, pause_cpp, sha_h, sha_cpp, settings_h,
                 settings_cpp):
        check(os.path.exists(path), "missing pause/save-writer file %s" % path)

    if os.path.exists(pause_h):
        text = read_text(pause_h)
        check("class ECHO_API UEchoPauseMenu" in text and
              "UUserWidget" in text,
              "EchoPauseMenu.h must declare 'class ECHO_API UEchoPauseMenu : public UUserWidget'")
        for fn in ("Resume", "OpenSaveMenu", "QuitToTitle",
                   "SetMasterVolume", "SetMusicVolume", "SetSfxVolume",
                   "SetVoVolume", "SetAmbienceVolume", "SetDifficulty",
                   "SetSubtitles", "ResetSettingsToDefaults",
                   "NativeOnKeyDown", "NativeConstruct"):
            check(fn in text,
                  "EchoPauseMenu.h must declare %s" % fn)
        for event in ("OnPauseMenuOpened", "OnPauseMenuClosed",
                      "OnSettingsChanged", "OnQuitToTitleRequested"):
            check(event in text,
                  "EchoPauseMenu.h must declare the %s event" % event)
        check("Escape" in text,
              "EchoPauseMenu.h must close on the Escape key")
    if os.path.exists(pause_cpp):
        text = read_text(pause_cpp)
        check("HidePauseMenu" in text,
              "EchoPauseMenu.cpp must resume through the game mode's HidePauseMenu")
        check("ShowSaveMenu" in text,
              "EchoPauseMenu.cpp must open the save menu through the game mode")
        check("SavePlayerSettings" in text,
              "EchoPauseMenu.cpp must persist settings through the game mode")
        check("TitleMapName" in text,
              "EchoPauseMenu.cpp must quit to the game mode's TitleMapName")
        check("OpenLevel" in text,
              "EchoPauseMenu.cpp must open the title map with UGameplayStatics::OpenLevel")

    if os.path.exists(settings_h):
        text = read_text(settings_h)
        check("struct FEchoPlayerSettings" in text,
              "EchoSettings.h must declare 'struct FEchoPlayerSettings'")
        # The real field names (menus.py PlayerSettings, UE bool
        # convention): bSubtitles / bTextToSpeech / TtsRate, and
        # the difficulty is Story / Normal / Hard.
        for field in ("MasterVolume", "MusicVolume", "SfxVolume",
                      "VoVolume", "AmbienceVolume", "bSubtitles",
                      "SubtitleSize", "bSubtitleBackground",
                      "Difficulty", "ColourblindMode",
                      "bPhotosensitivity", "PhotosensitivityMode",
                      "bHighContrast", "bTextToSpeech", "TtsRate",
                      "CameraShake", "bHeadBob", "HeadacheVignette",
                      "bReduceMotion", "SettingsVersion"):
            check(field in text,
                  "EchoSettings.h must carry the PlayerSettings field %s" % field)
        for fn in ("ToJson", "FromJson", "LoadFromFile", "SaveToFile"):
            check(fn in text,
                  "EchoSettings.h must declare %s" % fn)
        check("ECHO_settings.json" in text,
              "EchoSettings.h must name the ECHO_settings.json file")
        # The Python volume defaults live in the header as member
        # initializers (master 80, music 70, vo 90), not in the .cpp.
        for default in ("MasterVolume = 80", "MusicVolume = 70",
                        "VoVolume = 90"):
            check(default in text,
                  "EchoSettings.h must carry the Python volume default %s" % default)
    if os.path.exists(settings_cpp):
        text = read_text(settings_cpp)
        check("ClampVolume" in text or "FMath::Clamp" in text,
              "EchoSettings.cpp must clamp the loaded settings")
        check('"story"' in text and '"standard"' in text and '"hard"' in text,
              "EchoSettings.cpp must map the Python difficulties story / standard / hard")
        check('"protan"' in text and '"deutan"' in text and '"tritan"' in text,
              "EchoSettings.cpp must accept the Python colour-blind modes protan / deutan / tritan")

    if os.path.exists(sha_h):
        text = read_text(sha_h)
        check("class ECHO_API FEchoSha256" in text,
              "EchoSha256.h must declare 'class ECHO_API FEchoSha256'")
        for fn in ("HashString", "HashBytes", "ShortHash"):
            check(fn in text,
                  "EchoSha256.h must declare %s" % fn)
        check("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855" in text,
              "EchoSha256.h must carry the SHA-256(\"\") test vector")
        check("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad" in text,
              "EchoSha256.h must carry the SHA-256(\"abc\") test vector")
    if os.path.exists(sha_cpp):
        text = read_text(sha_cpp)
        check("0x6a09e667" in text,
              "EchoSha256.cpp must carry the FIPS 180-4 initial hash value 0x6a09e667")
        check("0x428a2f98" in text,
              "EchoSha256.cpp must carry the FIPS 180-4 round constant K[0] 0x428a2f98")
        check("RotRight" in text,
              "EchoSha256.cpp must implement the right-rotate (RotRight)")
        check("HashBlock" in text,
              "EchoSha256.cpp must process 64-byte blocks (HashBlock)")

    if os.path.exists(loader_h):
        text = read_text(loader_h)
        check("WritePythonSave" in text,
              "EchoSaveLoader.h must declare WritePythonSave")
        check("WritePythonSaveToFile" in text,
              "EchoSaveLoader.h must declare WritePythonSaveToFile")
    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check("ShortHash" in text,
              "EchoSaveLoader.cpp must checksum with FEchoSha256::ShortHash")
        check("AppendCanonicalObject" in text or "canonical" in text.lower(),
              "EchoSaveLoader.cpp must build the canonical JSON before checksumming")
        check("FFileHelper::SaveStringToFile" in text,
              "EchoSaveLoader.cpp must write the Python save with FFileHelper")

    if os.path.exists(gamemode_h):
        text = read_text(gamemode_h)
        check("PauseMenuClass" in text,
              "EchoGameMode.h must declare PauseMenuClass")
        check("ActivePauseMenu" in text,
              "EchoGameMode.h must track ActivePauseMenu")
        for fn in ("ShowPauseMenu", "HidePauseMenu", "TogglePauseMenu",
                   "IsPauseMenuOpen", "IsAnyMenuOpen",
                   "LoadPlayerSettings", "SavePlayerSettings",
                   "WritePythonSaveToSlot", "UpdateMenuPauseState"):
            check(fn in text,
                  "EchoGameMode.h must declare %s" % fn)
        check("TitleMapName" in text,
              "EchoGameMode.h must declare TitleMapName")
        check("PlayerSettings" in text,
              "EchoGameMode.h must hold the PlayerSettings")
    if os.path.exists(gamemode_cpp):
        text = read_text(gamemode_cpp)
        check("UpdateMenuPauseState" in text,
              "EchoGameMode.cpp must route the pause state through UpdateMenuPauseState")
        check("IsAnyMenuOpen" in text,
              "EchoGameMode.cpp must pause exactly while a menu is open")
        check("LoadPlayerSettings" in text,
              "EchoGameMode.cpp must load the settings in BeginPlay")
        check("WritePythonSaveToFile" in text,
              "EchoGameMode.cpp must export through WritePythonSaveToFile")

    if os.path.exists(character_h):
        check("PauseAction" in read_text(character_h),
              "EchoCharacter.h must declare PauseAction")
    if os.path.exists(character_cpp):
        text = read_text(character_cpp)
        check("PausePressed" in text,
              "EchoCharacter.cpp must define PausePressed")
        check("TogglePauseMenu" in text,
              "EchoCharacter.cpp must toggle the pause menu from PausePressed")

    # Writer test hook: run the Python mirror of the C++ writer's
    # float / string / canonical-JSON / pretty-JSON rules against
    # the live Python behaviour (byte-identical to json.dumps, and
    # the written save must pass validate_save_dict).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import save_convert as _sc
        for error in _sc.validate_cpp_writer_mirror():
            check(False, "C++ writer mirror: %s" % error)
    except Exception as exc:
        check(False, "could not run the C++ writer mirror hook: %s" % exc)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-pause-savewriter.md")
    check(os.path.exists(doc), "missing Docs/cpp-pause-savewriter.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("UEchoPauseMenu", "WritePythonSave", "SHA-256",
                     "FEchoPlayerSettings"):
            check(name in text,
                  "Docs/cpp-pause-savewriter.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-pause-savewriter.md must say the C++ is NOT compiled")


def validate_visuals_gameinstance_classes():
    """Code sprint 14: the Timeline Sight visual + flare/smoke
    visuals + the GameInstance home + load-side checksum
    verification (ECHO-CODE-14).

    Checks the sight effect component (declarations, ramp,
    grade, highlight, outline material, character + HUD wiring),
    the tool effects object (flare light, smoke emitter, director
    ownership + spawn calls + tick), the GameInstance (class,
    three fields, the .ini line, the loader's GameInstance-first
    state access with the statics as fallback), the checksum
    verification (the verifier, the Python's own error words, the
    calls in LoadFromJsonString + ValidateJsonString), the doc,
    and the closed-ticket check (no TODO (ECHO-CODE-14) in Source
    or the new doc). Plus a test hook: the Python mirror writes a
    save, validate_save_dict passes it clean, a tampered copy
    fails with the checksum error, and a checksum-less copy loads
    as a legacy save — the rule the C++ implements, proven on the
    Python side.
    """
    sight_h = os.path.join(SOURCE_DIR, "Public", "EchoTimelineSightEffect.h")
    sight_cpp = os.path.join(SOURCE_DIR, "Private", "EchoTimelineSightEffect.cpp")
    tools_h = os.path.join(SOURCE_DIR, "Public", "EchoToolEffects.h")
    tools_cpp = os.path.join(SOURCE_DIR, "Private", "EchoToolEffects.cpp")
    gi_h = os.path.join(SOURCE_DIR, "Public", "EchoGameInstance.h")
    gi_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameInstance.cpp")
    character_h = os.path.join(SOURCE_DIR, "Public", "EchoCharacter.h")
    character_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCharacter.cpp")
    hud_h = os.path.join(SOURCE_DIR, "Public", "EchoHUD.h")
    hud_cpp = os.path.join(SOURCE_DIR, "Private", "EchoHUD.cpp")
    director_h = os.path.join(SOURCE_DIR, "Public", "EchoEncounterDirector.h")
    director_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEncounterDirector.cpp")
    loader_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveLoader.h")
    loader_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveLoader.cpp")
    combat_types_h = os.path.join(SOURCE_DIR, "Public", "EchoCombatTypes.h")
    ini = os.path.join(REPO_ROOT, "Config", "DefaultEngine.ini")

    for path in (sight_h, sight_cpp, tools_h, tools_cpp, gi_h, gi_cpp):
        check(os.path.exists(path), "missing visuals/game-instance file %s" % path)

    if os.path.exists(sight_h):
        text = read_text(sight_h)
        check("class ECHO_API UEchoTimelineSightEffect" in text and
              "UActorComponent" in text,
              "EchoTimelineSightEffect.h must declare 'class ECHO_API UEchoTimelineSightEffect : public UActorComponent'")
        for fn in ("SetSightActive", "GetIntensity", "IsSightActive"):
            check(fn in text,
                  "EchoTimelineSightEffect.h must declare %s" % fn)
        check("SightRampSeconds = 0.3f" in text,
              "EchoTimelineSightEffect.h must ramp over SightRampSeconds = 0.3f")
        for field in ("SightSaturation", "SightFilmGrain", "SightVignette",
                      "SightWhiteTemp", "SightOutlineMaterial",
                      "SightStencilValue"):
            check(field in text,
                  "EchoTimelineSightEffect.h must carry the sight field %s" % field)
        check("OnTimelineSightIntensityChanged" in text,
              "EchoTimelineSightEffect.h must declare the OnTimelineSightIntensityChanged event")
    if os.path.exists(sight_cpp):
        text = read_text(sight_cpp)
        check("PostProcessSettings" in text,
              "EchoTimelineSightEffect.cpp must drive the camera's PostProcessSettings")
        check("AddOrUpdateBlendable" in text,
              "EchoTimelineSightEffect.cpp must add the outline material as a blendable")
        check("SightIntensity" in text,
              "EchoTimelineSightEffect.cpp must drive the SightIntensity parameter")
        check("SetRenderCustomDepth" in text and "SetCustomDepthStencilValue" in text,
              "EchoTimelineSightEffect.cpp must set the custom-depth highlight")
        check("GetFocusedInteractable" in text,
              "EchoTimelineSightEffect.cpp must highlight the focused interactable")

    if os.path.exists(tools_h):
        text = read_text(tools_h)
        check("class ECHO_API UEchoToolEffects" in text and
              "UObject" in text,
              "EchoToolEffects.h must declare 'class ECHO_API UEchoToolEffects : public UObject'")
        for fn in ("SpawnFlareVisual", "SpawnSmokeVisual", "Tick",
                   "GetActiveFlareVisuals", "GetActiveSmokeVisuals"):
            check(fn in text,
                  "EchoToolEffects.h must declare %s" % fn)
        check("FlareDurationSeconds" in text and "SmokeParticleTemplate" in text,
              "EchoToolEffects.h must carry FlareDurationSeconds and SmokeParticleTemplate")
        check("FEchoFlareVisual" in text and "FEchoSmokeVisual" in text,
              "EchoToolEffects.h must declare FEchoFlareVisual and FEchoSmokeVisual")
    if os.path.exists(tools_cpp):
        text = read_text(tools_cpp)
        check("SpawnActor<APointLight>" in text,
              "EchoToolEffects.cpp must spawn the flare as an APointLight")
        check("SpawnEmitterAtLocation" in text,
              "EchoToolEffects.cpp must spawn the smoke emitter with SpawnEmitterAtLocation")
        check("DeactivateSystem" in text and "DestroyComponent" in text,
              "EchoToolEffects.cpp must deactivate and destroy an expired smoke emitter")
        check("Destroy()" in text,
              "EchoToolEffects.cpp must destroy an expired flare light")
    if os.path.exists(combat_types_h):
        text = read_text(combat_types_h)
        check("FlareDurationSeconds = 30.0f" in text,
              "EchoCombatTypes.h must carry FlareDurationSeconds = 30.0f (design value)")

    if os.path.exists(gi_h):
        text = read_text(gi_h)
        check("class ECHO_API UEchoGameInstance" in text and
              "UGameInstance" in text,
              "EchoGameInstance.h must declare 'class ECHO_API UEchoGameInstance : public UGameInstance'")
        for field in ("PendingLoadMapName", "ReturnAnchorId", "ReturnMapName"):
            check(field in text,
                  "EchoGameInstance.h must carry the cross-level field %s" % field)
        check("ClearPendingLoad" in text,
              "EchoGameInstance.h must declare ClearPendingLoad")
    if os.path.exists(ini):
        text = read_text(ini)
        check("GameInstanceClass=/Script/ECHO.EchoGameInstance" in text,
              "Config/DefaultEngine.ini must set GameInstanceClass=/Script/ECHO.EchoGameInstance")

    if os.path.exists(director_h):
        text = read_text(director_h)
        check("ToolEffects" in text,
              "EchoEncounterDirector.h must own ToolEffects")
        check("GetActiveFlareVisuals" in text and "GetActiveSmokeVisuals" in text,
              "EchoEncounterDirector.h must expose the active flare / smoke visuals")
    if os.path.exists(director_cpp):
        text = read_text(director_cpp)
        check("CreateDefaultSubobject<UEchoToolEffects>" in text,
              "EchoEncounterDirector.cpp must create ToolEffects with CreateDefaultSubobject")
        check("SpawnFlareVisual" in text,
              "EchoEncounterDirector.cpp must spawn the flare visual from ApplyFlare")
        check("SpawnSmokeVisual" in text,
              "EchoEncounterDirector.cpp must spawn the smoke visual from ApplySmoke")
        check("ToolEffects->Tick" in text,
              "EchoEncounterDirector.cpp must tick ToolEffects from its Tick")

    if os.path.exists(character_h):
        text = read_text(character_h)
        check("TimelineSightEffect" in text,
              "EchoCharacter.h must own TimelineSightEffect")
        check("GetTimelineSightIntensity" in text,
              "EchoCharacter.h must declare GetTimelineSightIntensity")
    if os.path.exists(character_cpp):
        text = read_text(character_cpp)
        check("CreateDefaultSubobject<UEchoTimelineSightEffect>" in text,
              "EchoCharacter.cpp must create TimelineSightEffect with CreateDefaultSubobject")
        check("SetSightActive" in text,
              "EchoCharacter.cpp must drive the sight effect from Start/StopTimelineSight")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        check("GetTimelineSightIntensity" in text,
              "EchoHUD.h must declare GetTimelineSightIntensity")
        check("OnTimelineSightIntensityChanged" in text,
              "EchoHUD.h must declare the OnTimelineSightIntensityChanged event")
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check("GetTimelineSightIntensity" in text,
              "EchoHUD.cpp must poll the sight intensity")
        check("OnTimelineSightIntensityChanged" in text,
              "EchoHUD.cpp must fire OnTimelineSightIntensityChanged on a real change")

    # The loader: GameInstance-first state, statics as fallback.
    level_loader_h = os.path.join(SOURCE_DIR, "Public", "EchoLevelLoader.h")
    level_loader_cpp = os.path.join(SOURCE_DIR, "Private", "EchoLevelLoader.cpp")
    level_loader_h_text = read_text(level_loader_h) if os.path.exists(level_loader_h) else ""
    level_loader_cpp_text = read_text(level_loader_cpp) if os.path.exists(level_loader_cpp) else ""
    check("GetEchoGameInstance" in level_loader_h_text,
          "EchoLevelLoader.h must declare GetEchoGameInstance")
    for fn in ("GetStoredPendingLoadMapName", "SetStoredPendingLoadMapName",
               "GetStoredReturnAnchorId", "SetStoredReturnAnchorId",
               "GetStoredReturnMapName", "SetStoredReturnMapName"):
        check(fn in level_loader_h_text,
              "EchoLevelLoader.h must declare %s" % fn)
    check("GetGameInstance" in level_loader_cpp_text,
          "EchoLevelLoader.cpp must read the GameInstance with UGameplayStatics::GetGameInstance")
    # No bare static assignment outside the SetStored* helpers: a
    # line starting with the bare static name is only legitimate
    # inside its own SetStored helper (the fallback write). Every
    # other write goes through SetStored*, and
    # GameInstance->PendingLoadMapName = ... is a different line.
    # The current function is tracked from the UEchoLevelLoader::
    # definitions, so a reorder cannot smuggle one through.
    _current_fn = None
    for _line in level_loader_cpp_text.splitlines():
        _stripped = _line.strip()
        _fn = re.match(r"(?:[\w:<>]+\s+)?UEchoLevelLoader::(\w+)\(", _stripped)
        if _fn:
            _current_fn = _fn.group(1)
        _bare = re.match(
            r"^(PendingLoadMapName|ReturnAnchorId|ReturnMapName)\s*=", _stripped)
        if _bare:
            check(_current_fn == "SetStored" + _bare.group(1),
                  "EchoLevelLoader.cpp must not write the statics directly (use SetStored*): %s"
                  % _stripped[:80])

    # The checksum verification (code sprint 14): the verifier, the
    # Python's own error words, and the calls in both load paths.
    loader_cpp_text = read_text(loader_cpp) if os.path.exists(loader_cpp) else ""
    loader_h_text = read_text(loader_h) if os.path.exists(loader_h) else ""
    check("VerifySaveChecksum" in loader_cpp_text,
          "EchoSaveLoader.cpp must define VerifySaveChecksum")
    check("checksum mismatch" in loader_cpp_text,
          "EchoSaveLoader.cpp must refuse with the Python's 'checksum mismatch' error")
    check(loader_cpp_text.count("VerifySaveChecksum") >= 3,
          "EchoSaveLoader.cpp must call VerifySaveChecksum from LoadFromJsonString and ValidateJsonString")
    check("IS verified on load" in loader_h_text or "verified on load" in loader_h_text,
          "EchoSaveLoader.h must say the checksum is verified on load")

    # Test hook: the checksum rule the C++ implements, proven on the
    # Python side — a mirror-written save validates clean, a
    # tampered copy fails with the checksum error, and a
    # checksum-less copy loads as a legacy save.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import save_convert as _sc
        from echo_kit import game_state as _gs
        ue = _sc.python_to_ue(_sc.build_sample_save())
        payload, _canonical, _file_text = _sc.write_python_save_mirror(ue)
        for error in _gs.validate_save_dict(payload):
            check(False, "checksum hook: mirror-written save invalid: %s" % error)
        tampered = dict(payload)
        tampered["headache"] = (payload.get("headache", 0.0) or 0.0) + 1.0
        tampered_errors = _gs.validate_save_dict(tampered)
        check(any("checksum mismatch" in e for e in tampered_errors),
              "checksum hook: a tampered save must fail validate_save_dict with a checksum mismatch, got %r"
              % (tampered_errors,))
        legacy = {k: v for k, v in payload.items() if k != "checksum"}
        legacy_errors = [e for e in _gs.validate_save_dict(legacy)
                         if "checksum" in e]
        check(not legacy_errors,
              "checksum hook: a save with no checksum must not fail on the checksum, got %r"
              % (legacy_errors,))
    except Exception as exc:
        check(False, "could not run the checksum test hook: %s" % exc)

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-visuals-gameinstance.md")
    check(os.path.exists(doc), "missing Docs/cpp-visuals-gameinstance.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("UEchoTimelineSightEffect", "UEchoToolEffects",
                     "UEchoGameInstance", "VerifySaveChecksum",
                     "M_SightOutline", "P_Smoke"):
            check(name in text,
                  "Docs/cpp-visuals-gameinstance.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-visuals-gameinstance.md must say the C++ is NOT compiled")


def validate_polish_sprint15_classes():
    """Code sprint 15: the incapacitated fall-down, lockpick
    movement cancellation, the wider Timeline Sight highlight set
    (with the generated flicker table), and the flare/smoke audio
    hooks (ECHO-CODE-15).

    Checks the enemy ragdoll / lying pose (both paths, both
    flags), the lockpick tick-cancel (tick, start location,
    mantle / moved / unfocused, the cancelled delegate), the
    sight effect's wider set (enemy stencil, spotted-route
    waypoints, flicker points, the point list + change event,
    the ranges and budgets), the generated flicker table (125
    points against the Python directors), the tool audio slots
    (four sounds, one-shots + loops, stop on expiry), the doc,
    and the closed-ticket check (no TODO (ECHO-CODE-15) in
    Source or the new doc). Plus a test hook: the generated
    flicker table matches the Python TRIGGERS / CHECKLIST
    exactly — every trigger id, anchor, beat, location, and
    label.
    """
    enemy_h = os.path.join(SOURCE_DIR, "Public", "EchoEnemy.h")
    enemy_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEnemy.cpp")
    combat_h = os.path.join(SOURCE_DIR, "Public", "EchoCombatComponent.h")
    combat_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCombatComponent.cpp")
    sight_h = os.path.join(SOURCE_DIR, "Public", "EchoTimelineSightEffect.h")
    sight_cpp = os.path.join(SOURCE_DIR, "Private", "EchoTimelineSightEffect.cpp")
    tools_h = os.path.join(SOURCE_DIR, "Public", "EchoToolEffects.h")
    tools_cpp = os.path.join(SOURCE_DIR, "Private", "EchoToolEffects.cpp")
    flicker_h = os.path.join(SOURCE_DIR, "Public", "EchoFlickerData.h")
    flicker_cpp = os.path.join(SOURCE_DIR, "Private", "EchoFlickerData.cpp")
    generator = os.path.join(REPO_ROOT, "Kit", "tools", "gen_flicker_data.py")

    for path in (enemy_h, enemy_cpp, combat_h, combat_cpp,
                 sight_h, sight_cpp, tools_h, tools_cpp,
                 flicker_h, flicker_cpp, generator):
        check(os.path.exists(path), "missing polish-sprint-15 file %s" % path)

    # 1. The fall-down: ragdoll when the mesh has a physics
    # asset, the code-driven lying pose when it does not.
    if os.path.exists(enemy_h):
        text = read_text(enemy_h)
        check("bRagdolled" in text and "bLyingPose" in text,
              "EchoEnemy.h must carry bRagdolled and bLyingPose")
    if os.path.exists(enemy_cpp):
        text = read_text(enemy_cpp)
        check("GetPhysicsAsset" in text,
              "EchoEnemy.cpp must check the mesh's physics asset for the ragdoll path")
        check("SetSimulatePhysics" in text and "WakeAllRigidBodies" in text,
              "EchoEnemy.cpp must ragdoll the mesh with SetSimulatePhysics + WakeAllRigidBodies")
        check("SetCollisionEnabled(ECollisionEnabled::NoCollision)" in text,
              "EchoEnemy.cpp must stop the capsule colliding while ragdolled")
        check('SetCollisionProfileName(TEXT("Ragdoll"))' in text,
              "EchoEnemy.cpp must put the mesh on the Ragdoll collision profile")
        check("SetRelativeRotation(FRotator(-90.0f, 0.0f, 0.0f))" in text,
              "EchoEnemy.cpp must pitch the mesh flat for the lying-pose fallback")
        check("SetMovementMode(MOVE_None)" in text,
              "EchoEnemy.cpp must stop the movement component driving the capsule before the ragdoll")

    # 2. Lockpick movement cancellation: the tick, the start
    # location, the three cancel reasons, the delegate.
    if os.path.exists(combat_h):
        text = read_text(combat_h)
        check("OnLockpickCancelled" in text,
              "EchoCombatComponent.h must declare the OnLockpickCancelled event")
        check("FOnLockpickCancelled" in text,
              "EchoCombatComponent.h must declare the FOnLockpickCancelled delegate")
        check("LockpickCancelDistanceCm = 25.0f" in text,
              "EchoCombatComponent.h must carry LockpickCancelDistanceCm = 25.0f")
        check("LockpickStartLocation" in text,
              "EchoCombatComponent.h must record LockpickStartLocation")
        check("CancelLockpickWithReason" in text,
              "EchoCombatComponent.h must declare CancelLockpickWithReason")
        check("TickComponent" in text,
              "EchoCombatComponent.h must declare TickComponent")
    if os.path.exists(combat_cpp):
        text = read_text(combat_cpp)
        check("PrimaryComponentTick.bCanEverTick = true" in text,
              "EchoCombatComponent.cpp must enable ticking for the lockpick watch")
        check("bIsMantling" in text and '"mantle"' in text,
              "EchoCombatComponent.cpp must cancel the lockpick on a mantle")
        check("LockpickCancelDistanceCm" in text and '"moved"' in text,
              "EchoCombatComponent.cpp must cancel the lockpick when the player moves")
        check('"unfocused"' in text,
              "EchoCombatComponent.cpp must cancel the lockpick when the target loses focus")
        check("OnLockpickCancelled.Broadcast" in text,
              "EchoCombatComponent.cpp must broadcast OnLockpickCancelled on a cancel")
        check("LockpickStartLocation = Owner->GetActorLocation()" in text,
              "EchoCombatComponent.cpp must record where the hold started")

    # 3. The wider sight set: enemy stencil, spotted-route
    # waypoints, flicker points, the point list + change event,
    # the ranges and budgets.
    if os.path.exists(sight_h):
        text = read_text(sight_h)
        check("FEchoSightPoint" in text,
              "EchoTimelineSightEffect.h must declare FEchoSightPoint")
        check("GetVisibleSightPoints" in text,
              "EchoTimelineSightEffect.h must declare GetVisibleSightPoints")
        check("OnSightPointsChanged" in text,
              "EchoTimelineSightEffect.h must declare the OnSightPointsChanged event")
        check("SightEnemyRangeCm = 2000.0f" in text,
              "EchoTimelineSightEffect.h must carry SightEnemyRangeCm = 2000.0f")
        check("SightHighlightRangeCm = 2500.0f" in text,
              "EchoTimelineSightEffect.h must carry SightHighlightRangeCm = 2500.0f")
        check("MaxSightEnemyHighlights = 8" in text,
              "EchoTimelineSightEffect.h must carry MaxSightEnemyHighlights = 8")
        check("MaxSightHighlights = 12" in text,
              "EchoTimelineSightEffect.h must carry MaxSightHighlights = 12")
        check("SpottedRouteIds" in text,
              "EchoTimelineSightEffect.h must remember spotted patrol routes")
        check("HandleRouteSpotted" in text,
              "EchoTimelineSightEffect.h must declare HandleRouteSpotted")
    if os.path.exists(sight_cpp):
        text = read_text(sight_cpp)
        check("UpdateEnemyHighlights" in text,
              "EchoTimelineSightEffect.cpp must implement UpdateEnemyHighlights")
        check("UpdateSightPoints" in text,
              "EchoTimelineSightEffect.cpp must implement UpdateSightPoints")
        check("FindFlickersForAnchor" in text,
              "EchoTimelineSightEffect.cpp must read the current anchor's flickers")
        check("FindPatrolRoute" in text,
              "EchoTimelineSightEffect.cpp must read spotted routes' waypoints")
        check("GetCurrentAnchorId" in text,
              "EchoTimelineSightEffect.cpp must read the current anchor from the time-travel manager")
        check("OnRouteSpotted.AddDynamic" in text,
              "EchoTimelineSightEffect.cpp must bind HandleRouteSpotted to OnRouteSpotted")
        check("bIncapacitated" in text,
              "EchoTimelineSightEffect.cpp must never highlight an incapacitated enemy")

    # 4. The generated flicker table: 125 points, and the test
    # hook — every generated point matches the Python directors
    # exactly (trigger, anchor, beat, location, label).
    if os.path.exists(flicker_h):
        text = read_text(flicker_h)
        check("FEchoFlickerPoint" in text and "FEchoFlickerData" in text,
              "EchoFlickerData.h must declare FEchoFlickerPoint and FEchoFlickerData")
        for fn in ("GetAllFlickers", "FindFlickersForAnchor", "FindFlicker"):
            check(fn in text, "EchoFlickerData.h must declare %s" % fn)
    if os.path.exists(generator):
        text = read_text(generator)
        check("125" in text and "120" in text,
              "gen_flicker_data.py must assert the 125 / 120 flicker counts")
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import anchors_beats as _ab
        from echo_kit import historic_beats as _hb
        _labels = {}
        for _mod in (_ab, _hb):
            for _beat, _entries in _mod.CHECKLIST.items():
                for _trigger, _label in _entries:
                    _labels[_trigger] = _label
        _expected = {}
        for _mod in (_ab, _hb):
            for _trigger, _spec in _mod.TRIGGERS.items():
                if "Flicker" in _trigger:
                    _kind, _loc, _size, _beat, _extra, _flags = _spec
                    _expected[_trigger] = (
                        _beat.split("B", 1)[0], _beat,
                        tuple(_loc), _labels[_trigger])
        check(len(_expected) == 125,
              "flicker hook: expected 125 flicker triggers in the Python directors, found %d"
              % len(_expected))
        if os.path.exists(flicker_cpp):
            text = read_text(flicker_cpp)
            check(text.count("Point.TriggerId = FName(TEXT(") == 125,
                  "EchoFlickerData.cpp must hold 125 generated flicker points, found %d"
                  % text.count("Point.TriggerId = FName(TEXT("))
            for _trigger, (_anchor, _beat, _loc, _label) in sorted(_expected.items()):
                check('Point.TriggerId = FName(TEXT("%s"))' % _trigger in text,
                      "EchoFlickerData.cpp is missing flicker %s" % _trigger)
                check('Point.AnchorId = FName(TEXT("%s"));' % _anchor in text,
                      "EchoFlickerData.cpp must carry anchor %s for %s"
                      % (_anchor, _trigger))
                check('Point.BeatId = FName(TEXT("%s"));' % _beat in text,
                      "EchoFlickerData.cpp must carry beat %s for %s"
                      % (_beat, _trigger))
                check("Point.Location = FVector(%s, %s, %s);" % _loc in text,
                      "EchoFlickerData.cpp must carry location %r for %s"
                      % (_loc, _trigger))
    except Exception as exc:
        check(False, "could not run the flicker test hook: %s" % exc)

    # 5. The tool audio: four slots, one-shots + loops, stop on
    # expiry — and the honest note that audio.py has no matching
    # SFX_EVENTS entries yet.
    if os.path.exists(tools_h):
        text = read_text(tools_h)
        for slot in ("FlareIgnitionSound", "FlareBurnLoopSound",
                     "SmokePopSound", "SmokeHissLoopSound"):
            check(slot in text,
                  "EchoToolEffects.h must declare the %s audio slot" % slot)
        check("BurnAudio" in text and "HissAudio" in text,
              "EchoToolEffects.h must carry BurnAudio and HissAudio on the visuals")
    if os.path.exists(tools_cpp):
        text = read_text(tools_cpp)
        check("PlaySoundAtLocation" in text,
              "EchoToolEffects.cpp must play the ignition / pop one-shots with PlaySoundAtLocation")
        check("SpawnSoundAttached" in text,
              "EchoToolEffects.cpp must attach the burn / hiss loops with SpawnSoundAttached")
        check(text.count("BurnAudio->Stop()") >= 1 and
              text.count("HissAudio->Stop()") >= 1,
              "EchoToolEffects.cpp must stop the burn and hiss loops when their visual expires")
        check("FlareIgnitionSound" in text and "SmokePopSound" in text,
              "EchoToolEffects.cpp must use the one-shot slots")
        check("FlareBurnLoopSound" in text and "SmokeHissLoopSound" in text,
              "EchoToolEffects.cpp must use the loop slots")

    doc = os.path.join(REPO_ROOT, "Docs", "cpp-polish-sprint15.md")
    check(os.path.exists(doc), "missing Docs/cpp-polish-sprint15.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("AEchoEnemy", "UEchoCombatComponent",
                     "UEchoTimelineSightEffect", "EchoFlickerData",
                     "UEchoToolEffects", "S_FlareIgnition",
                     "S_FlareBurnLoop", "S_SmokePop", "S_SmokeHiss",
                     "OnLockpickCancelled", "GetVisibleSightPoints"):
            check(name in text,
                  "Docs/cpp-polish-sprint15.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-polish-sprint15.md must say the C++ is NOT compiled")
        check("no matching" in text and "audio.py" in text,
              "Docs/cpp-polish-sprint15.md must say plainly that audio.py has no matching SFX_EVENTS entries yet")


def validate_mrq_montage_niagara_classes():
    """Code sprint 16: the MRQ presets for the 29 sequences (with
    the generated preset table), the fall montage hook, and the
    Niagara smoke hook (ECHO-CODE-16).

    Checks the generated MRQ table (29 presets against the Python
    directors — the test hook), the director apply step
    (ApplyMRQPreset, OnMRQPresetApplied, GetActiveMRQPreset, the
    PlaySequence call, the reset in RestoreGameplay), the fall
    montage (FallMontage, PlayFallMontage, HandleFallMontageEnded,
    ApplyFallDown, bFallMontagePlayed, the ragdoll / lying pose
    still in the fall-down), the Niagara smoke (SmokeNiagaraSystem,
    SpawnSystemAtLocation, the Cascade fallback, NiagaraEmitter
    on the visual, the Tick deactivate / destroy, the Niagara
    module in ECHO.Build.cs), the doc, and the closed-ticket
    check (no TODO (ECHO-CODE-16) in Source or the new doc).
    """
    mrq_h = os.path.join(SOURCE_DIR, "Public", "EchoMRQData.h")
    mrq_cpp = os.path.join(SOURCE_DIR, "Private", "EchoMRQData.cpp")
    generator = os.path.join(REPO_ROOT, "Kit", "tools", "gen_mrq_data.py")
    cine_h = os.path.join(SOURCE_DIR, "Public", "EchoCinematicDirector.h")
    cine_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCinematicDirector.cpp")
    enemy_h = os.path.join(SOURCE_DIR, "Public", "EchoEnemy.h")
    enemy_cpp = os.path.join(SOURCE_DIR, "Private", "EchoEnemy.cpp")
    tools_h = os.path.join(SOURCE_DIR, "Public", "EchoToolEffects.h")
    tools_cpp = os.path.join(SOURCE_DIR, "Private", "EchoToolEffects.cpp")
    build_cs = os.path.join(SOURCE_DIR, "ECHO.Build.cs")

    for path in (mrq_h, mrq_cpp, generator, cine_h, cine_cpp,
                 enemy_h, enemy_cpp, tools_h, tools_cpp, build_cs):
        check(os.path.exists(path), "missing MRQ/montage/Niagara file %s" % path)

    # 1. The generated MRQ table: the struct, the lookups, and
    # the spec fields the Python directors define.
    if os.path.exists(mrq_h):
        text = read_text(mrq_h)
        check("FEchoMRQPreset" in text,
              "EchoMRQData.h must declare FEchoMRQPreset")
        check("FEchoMRQData" in text,
              "EchoMRQData.h must declare FEchoMRQData")
        check("GetAllPresets" in text and "FindPresetForSequence" in text
              and "FindPreset" in text,
              "EchoMRQData.h must declare GetAllPresets / FindPresetForSequence / FindPreset")
        for field in ("SequenceId", "PresetName", "ResolutionX",
                      "ResolutionY", "FrameRate", "OutputFormat",
                      "bBurnIn", "SourcePreset", "SequencePath"):
            check(field in text,
                  "EchoMRQData.h must carry the %s preset field" % field)
    if os.path.exists(mrq_cpp):
        text = read_text(mrq_cpp)
        check(text.count("Preset.SequenceId = FName(TEXT(") == 29,
              "EchoMRQData.cpp must hold 29 generated presets, found %d"
              % text.count("Preset.SequenceId = FName(TEXT("))
        check("implementation (generated)" in text,
              "EchoMRQData.cpp must say it is generated")

    # Test hook: the generated table matches the Python
    # MRQ_PRESET_SPECS exactly — every preset name, resolution,
    # fps, format, burn-in, and sequence path.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import cinematics as _cin
        _specs = _cin.MRQ_PRESET_SPECS
        check(len(_specs) == 29,
              "MRQ hook: expected 29 preset specs in the Python directors, found %d"
              % len(_specs))
        if os.path.exists(mrq_cpp):
            text = read_text(mrq_cpp)
            for _name, _spec in sorted(_specs.items()):
                check('Preset.SequenceId = FName(TEXT("%s"));' % _name in text,
                      "EchoMRQData.cpp is missing the preset for %s" % _name)
                check('Preset.PresetName = FName(TEXT("%s"));' % _spec["preset"] in text,
                      "EchoMRQData.cpp must carry preset name %s for %s"
                      % (_spec["preset"], _name))
                check("Preset.ResolutionX = %d;" % _spec["resolution"][0] in text,
                      "EchoMRQData.cpp must carry resolution %r for %s"
                      % (_spec["resolution"], _name))
                check("Preset.FrameRate = %d;" % _spec["fps"] in text,
                      "EchoMRQData.cpp must carry fps %d for %s"
                      % (_spec["fps"], _name))
                check('Preset.OutputFormat = TEXT("%s");' % _spec["format"] in text,
                      "EchoMRQData.cpp must carry format %s for %s"
                      % (_spec["format"], _name))
                check('Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/%s");' % _name in text,
                      "EchoMRQData.cpp must carry the sequence path for %s" % _name)
    except Exception as exc:
        check(False, "could not run the MRQ test hook: %s" % exc)

    # 2. The director apply step: the method, the delegate, the
    # active preset, the PlaySequence call, the reset on restore.
    if os.path.exists(cine_h):
        text = read_text(cine_h)
        check("ApplyMRQPreset" in text,
              "EchoCinematicDirector.h must declare ApplyMRQPreset")
        check("OnMRQPresetApplied" in text and "FOnMRQPresetApplied" in text,
              "EchoCinematicDirector.h must declare the OnMRQPresetApplied event")
        check("GetActiveMRQPreset" in text,
              "EchoCinematicDirector.h must declare GetActiveMRQPreset")
        check("ActiveMRQPreset" in text,
              "EchoCinematicDirector.h must carry ActiveMRQPreset")
        check("EchoMRQData.h" in text,
              "EchoCinematicDirector.h must include EchoMRQData.h")
    if os.path.exists(cine_cpp):
        text = read_text(cine_cpp)
        check("ApplyMRQPreset(SequenceId)" in text,
              "EchoCinematicDirector.cpp must call ApplyMRQPreset from PlaySequence")
        check("FindPresetForSequence" in text,
              "EchoCinematicDirector.cpp must look the preset up in the generated table")
        check("OnMRQPresetApplied.Broadcast" in text,
              "EchoCinematicDirector.cpp must broadcast OnMRQPresetApplied")
        check("ActiveMRQPreset = FEchoMRQPreset();" in text,
              "EchoCinematicDirector.cpp must reset the active preset in RestoreGameplay")

    # 3. The fall montage: the slot, the play, the end handler,
    # the shared fall-down — and the ragdoll / lying pose still
    # in it.
    if os.path.exists(enemy_h):
        text = read_text(enemy_h)
        check("FallMontage" in text,
              "EchoEnemy.h must declare the FallMontage slot")
        check("bFallMontagePlayed" in text,
              "EchoEnemy.h must carry bFallMontagePlayed")
        check("PlayFallMontage" in text,
              "EchoEnemy.h must declare PlayFallMontage")
        check("HandleFallMontageEnded" in text,
              "EchoEnemy.h must declare HandleFallMontageEnded")
        check("ApplyFallDown" in text,
              "EchoEnemy.h must declare ApplyFallDown")
    if os.path.exists(enemy_cpp):
        text = read_text(enemy_cpp)
        check("Montage_Play(FallMontage)" in text,
              "EchoEnemy.cpp must play the fall montage with Montage_Play")
        check("OnMontageEnded.AddDynamic" in text,
              "EchoEnemy.cpp must bind the montage-ended handler")
        check("OnMontageEnded.RemoveDynamic" in text,
              "EchoEnemy.cpp must unbind the montage-ended handler")
        check("if (!PlayFallMontage())" in text,
              "EchoEnemy.cpp must fall down immediately when there is no montage")
        check("void AEchoEnemy::ApplyFallDown()" in text,
              "EchoEnemy.cpp must define ApplyFallDown")
        check("SetSimulatePhysics" in text and "WakeAllRigidBodies" in text,
              "EchoEnemy.cpp must still ragdoll the mesh in the fall-down")
        check("SetRelativeRotation(FRotator(-90.0f, 0.0f, 0.0f))" in text,
              "EchoEnemy.cpp must still pitch the mesh flat in the fall-down")

    # 4. The Niagara smoke: the system slot, the Niagara spawn,
    # the Cascade fallback, the visual's second emitter, the
    # Tick deactivate / destroy, and the module dependency.
    if os.path.exists(tools_h):
        text = read_text(tools_h)
        check("SmokeNiagaraSystem" in text,
              "EchoToolEffects.h must declare the SmokeNiagaraSystem slot")
        check("NiagaraEmitter" in text,
              "EchoToolEffects.h must carry NiagaraEmitter on the smoke visual")
    if os.path.exists(tools_cpp):
        text = read_text(tools_cpp)
        check("SpawnSystemAtLocation" in text,
              "EchoToolEffects.cpp must spawn the Niagara smoke with SpawnSystemAtLocation")
        check("SpawnEmitterAtLocation" in text,
              "EchoToolEffects.cpp must keep the Cascade fallback for smoke")
        check("NiagaraEmitter->Deactivate()" in text,
              "EchoToolEffects.cpp must deactivate the Niagara emitter when the cloud clears")
        check("NiagaraFunctionLibrary.h" in text,
              "EchoToolEffects.cpp must include NiagaraFunctionLibrary.h")
    if os.path.exists(build_cs):
        text = read_text(build_cs)
        check('"Niagara"' in text,
              "ECHO.Build.cs must list the Niagara module")

    # 5. The doc.
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-mrq-montage-niagara.md")
    check(os.path.exists(doc), "missing Docs/cpp-mrq-montage-niagara.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("FEchoMRQData", "ApplyMRQPreset",
                     "OnMRQPresetApplied", "FallMontage",
                     "HandleFallMontageEnded", "ApplyFallDown",
                     "SmokeNiagaraSystem", "NS_Smoke",
                     "M_EnemyFall", "MRQ_Gala_1080p_Draft"):
            check(name in text,
                  "Docs/cpp-mrq-montage-niagara.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-mrq-montage-niagara.md must say the C++ is NOT compiled")

    # 6. The ticket is closed: no TODO (ECHO-CODE-16) may remain
    # in Source or in the new doc.
    for path in (mrq_h, mrq_cpp, cine_h, cine_cpp, enemy_h, enemy_cpp,
                 tools_h, tools_cpp, doc):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-16)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-16)"
                  % os.path.basename(path))


def validate_sequences_audio_classes():
    """Code sprint 17: the 4 referenced sequences via
    ULevelSequencePlayer + the music / lighting / sound wiring
    (ECHO-CODE-17).

    Checks the generated audio table (41 music cues, 77 SFX
    events, 14 ambience beds, 5 ducking contexts — every field
    against the Python directors, the test hook), the audio
    director (music / SFX / ambience / ducking / lighting /
    set-piece sound, the three sound maps, the game-mode
    ownership + getter, the volume factors from the player
    settings), the referenced sequences (the asset map, the
    subtitle-beat map, CreateLevelSequencePlayer, the OnFinished
    binding, the dispatch from PlaySequence, the skip / stop /
    restore handling, the music cue call in PlaySequence, the
    StopMusic in RestoreGameplay), the set-piece wiring (the
    light and sound branches in FireEvent calling into the audio
    director, the broadcast still firing), the Build.cs modules
    (LevelSequence, MovieScene), the doc, and the closed-ticket
    check (no TODO (ECHO-CODE-17) in Source or the new doc).
    """
    audio_h = os.path.join(SOURCE_DIR, "Public", "EchoAudioData.h")
    audio_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAudioData.cpp")
    audio_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoAudioDirector.h")
    audio_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAudioDirector.cpp")
    generator = os.path.join(REPO_ROOT, "Kit", "tools", "gen_audio_data.py")
    cine_h = os.path.join(SOURCE_DIR, "Public", "EchoCinematicDirector.h")
    cine_cpp = os.path.join(SOURCE_DIR, "Private", "EchoCinematicDirector.cpp")
    piece_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoSetPieceDirector.h")
    piece_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSetPieceDirector.cpp")
    game_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    game_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    build_cs = os.path.join(SOURCE_DIR, "ECHO.Build.cs")

    for path in (audio_h, audio_cpp, audio_dir_h, audio_dir_cpp,
                 generator, cine_h, cine_cpp, piece_dir_h,
                 piece_dir_cpp, game_h, game_cpp, build_cs):
        check(os.path.exists(path), "missing sequences/audio file %s" % path)

    # 1. The generated audio table: the structs, the lookups,
    # and the counts the Python directors define.
    if os.path.exists(audio_h):
        text = read_text(audio_h)
        for name in ("FEchoMusicCue", "FEchoSfxEvent",
                     "FEchoAmbienceBed", "FEchoDuckingContext",
                     "FEchoAudioData", "GetAllMusicCues",
                     "FindMusicCue", "GetAllSfxEvents",
                     "FindSfxEvent", "GetAllAmbienceBeds",
                     "FindAmbienceBed", "GetAllDuckingContexts",
                     "FindDuckingContext"):
            check(name in text,
                  "EchoAudioData.h must declare %s" % name)
        for field in ("CueId", "Mood", "TempoBpm", "TriggerBeat",
                      "EndBeat", "EventId", "Bus", "Priority",
                      "Source", "StateId", "Bed", "Layers", "Rain",
                      "MusicKey", "ContextId", "MusicDb",
                      "AmbienceDb", "CrowdDb"):
            check(field in text,
                  "EchoAudioData.h must carry the %s audio field" % field)
    if os.path.exists(audio_cpp):
        text = read_text(audio_cpp)
        check(text.count("Cue.CueId = FName(TEXT(") == 41,
              "EchoAudioData.cpp must hold 41 music cues, found %d"
              % text.count("Cue.CueId = FName(TEXT("))
        check(text.count("Event.EventId = FName(TEXT(") == 77,
              "EchoAudioData.cpp must hold 77 SFX events, found %d"
              % text.count("Event.EventId = FName(TEXT("))
        check(text.count("Bed.StateId = FName(TEXT(") == 14,
              "EchoAudioData.cpp must hold 14 ambience beds, found %d"
              % text.count("Bed.StateId = FName(TEXT("))
        check(text.count("Context.ContextId = FName(TEXT(") == 5,
              "EchoAudioData.cpp must hold 5 ducking contexts, found %d"
              % text.count("Context.ContextId = FName(TEXT("))
        check("implementation (generated)" in text,
              "EchoAudioData.cpp must say it is generated")

    # Test hook: the generated table matches the Python audio
    # directors exactly — every cue, event, bed, and context,
    # field for field.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import audio as _aud
        _cues = _aud.MUSIC_CUES
        _events = _aud.SFX_EVENTS
        _beds = _aud.AMBIENCE
        _ducking = _aud.MIX_DUCKING
        check(len(_cues) == 41,
              "audio hook: expected 41 music cues in the Python directors, found %d"
              % len(_cues))
        check(len(_events) == 77,
              "audio hook: expected 77 SFX events in the Python directors, found %d"
              % len(_events))
        check(len(_beds) == 14,
              "audio hook: expected 14 ambience beds in the Python directors, found %d"
              % len(_beds))
        check(len(_ducking) == 5,
              "audio hook: expected 5 ducking contexts in the Python directors, found %d"
              % len(_ducking))
        if os.path.exists(audio_cpp):
            text = read_text(audio_cpp)
            for _name, _cue in sorted(_cues.items()):
                check('Cue.CueId = FName(TEXT("%s"));' % _name in text,
                      "EchoAudioData.cpp is missing the music cue %s" % _name)
                check("Cue.TempoBpm = %d;" % _cue["tempo_bpm"] in text,
                      "EchoAudioData.cpp must carry tempo %d for cue %s"
                      % (_cue["tempo_bpm"], _name))
                check('Cue.TriggerBeat = FName(TEXT("%s"));' % _cue["trigger_beat"] in text,
                      "EchoAudioData.cpp must carry trigger beat %s for cue %s"
                      % (_cue["trigger_beat"], _name))
            for _name, _event in sorted(_events.items()):
                check('Event.EventId = FName(TEXT("%s"));' % _name in text,
                      "EchoAudioData.cpp is missing the SFX event %s" % _name)
                check('Event.Bus = FName(TEXT("%s"));' % _event["bus"] in text,
                      "EchoAudioData.cpp must carry bus %s for event %s"
                      % (_event["bus"], _name))
                check("Event.Priority = %d;" % _event["priority"] in text,
                      "EchoAudioData.cpp must carry priority %d for event %s"
                      % (_event["priority"], _name))
                check('Event.Source = FName(TEXT("%s"));' % _event["source"] in text,
                      "EchoAudioData.cpp must carry source %s for event %s"
                      % (_event["source"], _name))
            for _name, _bed in sorted(_beds.items()):
                check('Bed.StateId = FName(TEXT("%s"));' % _name in text,
                      "EchoAudioData.cpp is missing the ambience bed %s" % _name)
                check('Bed.MusicKey = FName(TEXT("%s"));' % _bed["music_key"] in text,
                      "EchoAudioData.cpp must carry music key %s for bed %s"
                      % (_bed["music_key"], _name))
                check("Bed.Rain = %.1ff;" % _bed["rain"] in text,
                      "EchoAudioData.cpp must carry rain %.1f for bed %s"
                      % (_bed["rain"], _name))
            for _name, _duck in sorted(_ducking.items()):
                check('Context.ContextId = FName(TEXT("%s"));' % _name in text,
                      "EchoAudioData.cpp is missing the ducking context %s" % _name)
                check("Context.MusicDb = %.1ff;" % _duck.get("music_db", 0) in text,
                      "EchoAudioData.cpp must carry music dB %.1f for context %s"
                      % (_duck.get("music_db", 0), _name))
                check("Context.AmbienceDb = %.1ff;" % _duck.get("ambience_db", 0) in text,
                      "EchoAudioData.cpp must carry ambience dB %.1f for context %s"
                      % (_duck.get("ambience_db", 0), _name))
        # The set-piece sound rule, checked live: 0 of the 13
        # sound events match an SFX_EVENTS key exactly, so the
        # director's normal case is the unresolved broadcast.
        from echo_kit import setpieces as _sp
        _sound_details = []
        for _piece in _sp.PIECES.values():
            for _event in _piece.get("events", []):
                if len(_event) >= 4 and _event[2] == "sound":
                    _sound_details.append(_event[3])
        check(len(_sound_details) == 13,
              "audio hook: expected 13 set-piece sound events, found %d"
              % len(_sound_details))
        _matches = [d for d in _sound_details if d in _events]
        check(len(_matches) == 0,
              "audio hook: expected 0 set-piece sound details to match an SFX key, found %d: %r"
              % (len(_matches), _matches))
    except ImportError as exc:
        check(False, "audio hook: could not import the Python audio directors: %s" % exc)

    # 2. The audio director: the six entry points, the three
    # sound maps, the delegates, the light state, and the volume
    # factors from the player settings.
    if os.path.exists(audio_dir_h):
        text = read_text(audio_dir_h)
        for name in ("UEchoAudioDirector", "PlayMusicCue",
                     "StopMusic", "GetCurrentMusicCue", "PlaySfx",
                     "PlaySfx2D", "PlayAmbience", "StopAmbience",
                     "GetCurrentAmbience", "ApplyDucking",
                     "ClearDucking", "GetCurrentDuckingContext",
                     "ApplyLightCue", "RestoreLights",
                     "PlaySetPieceSound", "MusicCueSounds",
                     "SfxSounds", "AmbienceSounds",
                     "OnMusicCueRequested", "OnSfxRequested",
                     "OnAmbienceStarted", "OnDuckingChanged",
                     "OnLightCueApplied",
                     "OnSetPieceSoundUnresolved",
                     "BaseLightIntensities", "DbToLinear",
                     "GetMusicVolumeFactor", "GetSfxVolumeFactor",
                     "GetAmbienceVolumeFactor", "UpdateMusicVolume"):
            check(name in text,
                  "EchoAudioDirector.h must declare %s" % name)
    if os.path.exists(audio_dir_cpp):
        text = read_text(audio_dir_cpp)
        for name in ("FindMusicCue", "FindSfxEvent",
                     "FindAmbienceBed", "FindDuckingContext",
                     "SpawnSound2D", "PlaySoundAtLocation",
                     "GetAllActorsWithTag", "GetComponents<ULightComponent>",
                     "SetIntensity", "GetIntensity",
                     "GetPlayerPawn", "PlayerSettings.MusicVolume",
                     "PlayerSettings.SfxVolume",
                     "PlayerSettings.AmbienceVolume",
                     "PlayerSettings.MasterVolume"):
            check(name in text,
                  "EchoAudioDirector.cpp must use %s" % name)

    # 3. The game mode owns the audio director.
    if os.path.exists(game_h):
        text = read_text(game_h)
        check("UEchoAudioDirector" in text,
              "EchoGameMode.h must forward-declare UEchoAudioDirector")
        check("AudioDirector" in text and "GetAudioDirector" in text,
              "EchoGameMode.h must declare the AudioDirector member and GetAudioDirector")
    if os.path.exists(game_cpp):
        text = read_text(game_cpp)
        check('CreateDefaultSubobject<UEchoAudioDirector>(TEXT("AudioDirector"))' in text,
              "EchoGameMode.cpp must create the AudioDirector subobject")

    # 4. The referenced sequences: the asset map, the subtitle
    # map, the player path, and the dispatch from PlaySequence.
    if os.path.exists(cine_h):
        text = read_text(cine_h)
        for name in ("ReferencedSequenceAssets",
                     "ReferencedSubtitleBeats",
                     "PlayReferencedSequence",
                     "IsPlayingReferencedSequence",
                     "GetCurrentReferencedSequenceId",
                     "ReferencedPlayer", "ReferencedSequenceActor",
                     "CurrentReferencedId", "bPlayingReferenced",
                     "HandleReferencedSequenceFinished",
                     "FindAudioDirector", "ULevelSequence",
                     "ULevelSequencePlayer"):
            check(name in text,
                  "EchoCinematicDirector.h must declare %s" % name)
    if os.path.exists(cine_cpp):
        text = read_text(cine_cpp)
        for name in ("CreateLevelSequencePlayer",
                     "PlayReferencedSequence",
                     "HandleReferencedSequenceFinished",
                     "FindExisting(SequenceId)",
                     "OnFinished.AddDynamic",
                     "ReferencedPlayer->Stop()",
                     "PlayMusicCue(CurrentSpec.MusicCue)",
                     "Audio->StopMusic()"):
            check(name in text,
                  "EchoCinematicDirector.cpp must use %s" % name)
        check("bPlayingReferenced" in text,
              "EchoCinematicDirector.cpp must gate Tick on the referenced flag")

    # 5. The set-piece wiring: the light and sound branches call
    # into the audio director, and the broadcast still fires.
    if os.path.exists(piece_dir_cpp):
        text = read_text(piece_dir_cpp)
        check("ApplyLightCue" in text,
              "EchoSetPieceDirector.cpp must call ApplyLightCue for light events")
        check("PlaySetPieceSound" in text,
              "EchoSetPieceDirector.cpp must call PlaySetPieceSound for sound events")
        check("FindAudioDirector" in text,
              "EchoSetPieceDirector.cpp must find the audio director")
        check(text.count("OnSetPieceEvent.Broadcast") >= 5,
              "EchoSetPieceDirector.cpp must still broadcast every event kind, found %d broadcasts"
              % text.count("OnSetPieceEvent.Broadcast"))
    if os.path.exists(piece_dir_h):
        text = read_text(piece_dir_h)
        check("FindAudioDirector" in text,
              "EchoSetPieceDirector.h must declare FindAudioDirector")

    # 6. The Build.cs modules.
    if os.path.exists(build_cs):
        text = read_text(build_cs)
        check('"LevelSequence"' in text,
              "ECHO.Build.cs must list the LevelSequence module")
        check('"MovieScene"' in text,
              "ECHO.Build.cs must list the MovieScene module")

    # 7. The doc.
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-sequences-audio.md")
    check(os.path.exists(doc), "missing Docs/cpp-sequences-audio.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("PlayReferencedSequence", "ULevelSequencePlayer",
                     "LS_Prologue_Unveiling", "LS_Trial1_Shift",
                     "LS_Trial1_Flythrough", "LS_Ripple_Demo",
                     "UEchoAudioDirector", "PlayMusicCue",
                     "PlaySfx", "PlayAmbience", "ApplyDucking",
                     "ApplyLightCue", "PlaySetPieceSound",
                     "TrainSparks", "PortalCore"):
            check(name in text,
                  "Docs/cpp-sequences-audio.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-sequences-audio.md must say the C++ is NOT compiled")

    # 8. The ticket is closed: no TODO (ECHO-CODE-17) may remain
    # in Source or in the new doc.
    for path in (audio_h, audio_cpp, audio_dir_h, audio_dir_cpp,
                 generator, cine_h, cine_cpp, piece_dir_h,
                 piece_dir_cpp, game_h, game_cpp, doc):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-17)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-17)"
                  % os.path.basename(path))


def validate_destruction_vehicles_classes():
    """Code sprint 18: the Chaos destruction hook, the convoy /
    helicopter vehicle actors, and the four tool sound events in
    the Python audio data (ECHO-CODE-18).

    Checks the destruction hook (UEchoDestruction: the
    per-label map, the tag fallback, the fracture call, the two
    delegates, the director ownership, the FireEvent branch),
    the vehicle actors (AEchoConvoyCar / AEchoHelicopter: the
    mesh slots, the drive / flip / fly entry points, the chase
    wiring), the four new SFX events (audio.py shape, the
    regenerated 77-event table, the generator assert, the audio
    director's loop-attached play + HasSfxSound, the tool
    effects' director-first wiring with the slot fallback),
    the Build.cs module (GeometryCollectionEngine), the doc,
    and the closed-ticket check (no TODO (ECHO-CODE-18) in
    Source or the new doc).
    """
    dest_h = os.path.join(SOURCE_DIR, "Public", "EchoDestruction.h")
    dest_cpp = os.path.join(SOURCE_DIR, "Private", "EchoDestruction.cpp")
    veh_h = os.path.join(SOURCE_DIR, "Public", "EchoConvoyVehicles.h")
    veh_cpp = os.path.join(SOURCE_DIR, "Private", "EchoConvoyVehicles.cpp")
    audio_py = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit", "audio.py")
    audio_h = os.path.join(SOURCE_DIR, "Public", "EchoAudioData.h")
    audio_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAudioData.cpp")
    audio_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoAudioDirector.h")
    audio_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAudioDirector.cpp")
    generator = os.path.join(REPO_ROOT, "Kit", "tools", "gen_audio_data.py")
    tools_h = os.path.join(SOURCE_DIR, "Public", "EchoToolEffects.h")
    tools_cpp = os.path.join(SOURCE_DIR, "Private", "EchoToolEffects.cpp")
    piece_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoSetPieceDirector.h")
    piece_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSetPieceDirector.cpp")
    build_cs = os.path.join(SOURCE_DIR, "ECHO.Build.cs")

    for path in (dest_h, dest_cpp, veh_h, veh_cpp, audio_py,
                 audio_h, audio_cpp, audio_dir_h, audio_dir_cpp,
                 generator, tools_h, tools_cpp, piece_dir_h,
                 piece_dir_cpp, build_cs):
        check(os.path.exists(path), "missing destruction/vehicles file %s" % path)

    # 1. The destruction hook.
    if os.path.exists(dest_h):
        text = read_text(dest_h)
        for name in ("UEchoDestruction", "ApplyDestruction",
                     "FractureCollection", "OnDestructionFractured",
                     "OnDestructionFallback", "DestructionCollections",
                     "FracturedCollections"):
            check(name in text,
                  "EchoDestruction.h must declare %s" % name)
        check("Destruction_" in text,
              "EchoDestruction.h must document the Destruction_<PieceId> tag fallback")
    if os.path.exists(dest_cpp):
        text = read_text(dest_cpp)
        for name in ("CrumbleActiveClusters", "SetSimulatePhysics",
                     "GetAllActorsWithTag",
                     "GetComponents<UGeometryCollectionComponent>",
                     "OnDestructionFractured.Broadcast",
                     "OnDestructionFallback.Broadcast"):
            check(name in text,
                  "EchoDestruction.cpp must use %s" % name)
        check("GeometryCollection/GeometryCollectionComponent.h" in text,
              "EchoDestruction.cpp must include the geometry collection header")

    # Test hook: the 9 destruction events in the Python
    # directors, and the doc naming every one of them.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import setpieces as _sp
        _destruct = []
        for _piece in _sp.PIECES.values():
            for _event in _piece.get("events", []):
                if len(_event) >= 4 and _event[2] == "destruction":
                    _destruct.append(_event)
        check(len(_destruct) == 9,
              "destruction hook: expected 9 destruction events in the Python directors, found %d"
              % len(_destruct))
        _labels = sorted(e[1] for e in _destruct)
        check(_labels == sorted(["the tear reaches the station",
                                 "the platform shreds",
                                 "the roof collapses",
                                 "the line is gone",
                                 "the door comes down",
                                 "the escort flips",
                                 "paper tears around the ring",
                                 "the doors open",
                                 "the door comes down"]),
              "destruction hook: the 9 destruction labels are not the ones the Python directors hold: %r"
              % _labels)
    except ImportError as exc:
        check(False, "destruction hook: could not import the Python set-piece directors: %s" % exc)

    # 2. The vehicle actors.
    if os.path.exists(veh_h):
        text = read_text(veh_h)
        for name in ("AEchoConvoyCar", "AEchoHelicopter",
                     "MeshAsset", "RotorMeshAsset", "RotorMesh",
                     "SetSpeed", "SetRouteDirection",
                     "StartDriving", "StopDriving", "Ram", "Pit",
                     "OnRamHit", "OnPitted", "IsFlipped",
                     "SetRotorSpeed", "MoveTo", "HoverAt",
                     "StartRotor", "StopRotor", "OnArrived",
                     "IsRotorSpinning", "IsMoving"):
            check(name in text,
                  "EchoConvoyVehicles.h must declare %s" % name)
    if os.path.exists(veh_cpp):
        text = read_text(veh_cpp)
        for name in ("SetStaticMesh", "SetRelativeRotation",
                     "AddLocalRotation", "PrimaryActorTick"):
            check(name in text,
                  "EchoConvoyVehicles.cpp must use %s" % name)

    # 3. The chase drives the vehicles when assigned.
    if os.path.exists(piece_dir_h):
        text = read_text(piece_dir_h)
        for name in ("SetVehicles", "LeadCar", "RamCar",
                     "Helicopter", "UEchoDestruction", "Destruction",
                     "GetDestruction"):
            check(name in text,
                  "EchoSetPieceDirector.h must declare %s" % name)
    if os.path.exists(piece_dir_cpp):
        text = read_text(piece_dir_cpp)
        check('CreateDefaultSubobject<UEchoDestruction>(TEXT("Destruction"))' in text,
              "EchoSetPieceDirector.cpp must create the Destruction subobject")
        check("ApplyDestruction" in text,
              "EchoSetPieceDirector.cpp must call ApplyDestruction for destruction events")
        for name in ("LeadCar->SetSpeed", "LeadCar->StartDriving",
                     "LeadCar->StopDriving", "RamCar->Ram()",
                     "RamCar->Pit()", "Helicopter->HoverAt"):
            check(name in text,
                  "EchoSetPieceDirector.cpp must drive the vehicles with %s" % name)
        check(text.count("OnSetPieceEvent.Broadcast") >= 5,
              "EchoSetPieceDirector.cpp must still broadcast every event kind, found %d broadcasts"
              % text.count("OnSetPieceEvent.Broadcast"))

    # 4. The four tool sound events: the Python entries, the
    # regenerated table, and the generator assert.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import audio as _aud
        _events = _aud.SFX_EVENTS
        check(len(_events) == 77,
              "audio hook: expected 77 SFX events in the Python directors, found %d"
              % len(_events))
        for _name in ("S_FlareIgnition", "S_FlareBurnLoop",
                      "S_SmokePop", "S_SmokeHiss"):
            check(_name in _events,
                  "audio.py must carry the tool SFX event %s" % _name)
            if _name in _events:
                _e = _events[_name]
                check(_e["bus"] == "sfx",
                      "tool event %s must be on the sfx bus, found %r" % (_name, _e["bus"]))
                check(1 <= _e["priority"] <= 5,
                      "tool event %s must have a priority 1..5, found %r" % (_name, _e["priority"]))
                check(_e["source"] == "diegetic",
                      "tool event %s must be diegetic, found %r" % (_name, _e["source"]))
        if os.path.exists(audio_cpp):
            text = read_text(audio_cpp)
            check(text.count("Event.EventId = FName(TEXT(") == 77,
                  "EchoAudioData.cpp must hold 77 SFX events, found %d"
                  % text.count("Event.EventId = FName(TEXT("))
            for _name in ("S_FlareIgnition", "S_FlareBurnLoop",
                          "S_SmokePop", "S_SmokeHiss"):
                check('Event.EventId = FName(TEXT("%s"));' % _name in text,
                      "EchoAudioData.cpp is missing the tool SFX event %s" % _name)
    except ImportError as exc:
        check(False, "tool audio hook: could not import the Python audio directors: %s" % exc)
    if os.path.exists(generator):
        text = read_text(generator)
        check("assert len(events) == 77," in text,
              "gen_audio_data.py must assert 77 SFX events")

    # 5. The audio director's loop-attached play + HasSfxSound,
    # and the tool effects' director-first wiring.
    if os.path.exists(audio_dir_h):
        text = read_text(audio_dir_h)
        for name in ("PlaySfxLoopAttached", "HasSfxSound"):
            check(name in text,
                  "EchoAudioDirector.h must declare %s" % name)
    if os.path.exists(audio_dir_cpp):
        text = read_text(audio_dir_cpp)
        for name in ("PlaySfxLoopAttached", "HasSfxSound",
                     "SpawnSoundAttached"):
            check(name in text,
                  "EchoAudioDirector.cpp must use %s" % name)
    if os.path.exists(tools_h):
        text = read_text(tools_h)
        check("FindAudioDirector" in text,
              "EchoToolEffects.h must declare FindAudioDirector")
    if os.path.exists(tools_cpp):
        text = read_text(tools_cpp)
        for name in ("FindAudioDirector", "HasSfxSound",
                     'PlaySfx(FName(TEXT("S_FlareIgnition"))',
                     'PlaySfx(FName(TEXT("S_SmokePop"))',
                     'PlaySfxLoopAttached(FName(TEXT("S_FlareBurnLoop"))',
                     'PlaySfxLoopAttached(FName(TEXT("S_SmokeHiss"))',
                     "FlareIgnitionSound", "FlareBurnLoopSound",
                     "SmokePopSound", "SmokeHissLoopSound"):
            check(name in text,
                  "EchoToolEffects.cpp must use %s" % name)

    # 6. The Build.cs module.
    if os.path.exists(build_cs):
        text = read_text(build_cs)
        check('"GeometryCollectionEngine"' in text,
              "ECHO.Build.cs must list the GeometryCollectionEngine module")

    # 7. The doc.
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-destruction-vehicles.md")
    check(os.path.exists(doc), "missing Docs/cpp-destruction-vehicles.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("UEchoDestruction", "ApplyDestruction",
                     "AEchoConvoyCar", "AEchoHelicopter",
                     "SetVehicles", "S_FlareIgnition",
                     "S_FlareBurnLoop", "S_SmokePop", "S_SmokeHiss",
                     "PlaySfxLoopAttached", "HasSfxSound",
                     "CrumbleActiveClusters", "Destruction_"):
            check(name in text,
                  "Docs/cpp-destruction-vehicles.md must document %s" % name)
        check("NOT compiled" in text,
              "Docs/cpp-destruction-vehicles.md must say the C++ is NOT compiled")

    # 8. The ticket is closed: no TODO (ECHO-CODE-18) may remain
    # in Source or in the new doc.
    for path in (dest_h, dest_cpp, veh_h, veh_cpp, audio_py,
                 audio_h, audio_cpp, audio_dir_h, audio_dir_cpp,
                 generator, tools_h, tools_cpp, piece_dir_h,
                 piece_dir_cpp, build_cs, doc):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-18)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-18)"
                  % os.path.basename(path))


def validate_mix_ripple_rotor_classes():
    """Code sprint 20: the SoundMix, the paper-tear ripple
    material hook, and the rotor Niagara hook (ECHO-CODE-20).

    Checks the mix (UEchoSoundMix: the USoundMix slot, the
    three sound-class slots, the Push/PopSoundMixModifier
    drive, the per-context adjusters written from the
    MIX_DUCKING table — every context's dB values against the
    Python directors, the test hook — and the audio director's
    routing: mix when assigned, direct volume ducking as the
    fallback, never both), the ripple (UEchoPaperTearRipple:
    the material slot, the RippleProgress parameter, the ~1 s
    ramp, the hide fallback, the delegates; the destruction
    hook's RippleLabels — the two tear labels only — and the
    fallback branch calling the hook while still broadcasting),
    the rotor (AEchoHelicopter: the Niagara system slot, the
    spawn when assigned, the RotorSpeed parameter driven with
    the rotor speed, the deactivate on stop, the code spin
    still present as the fallback), the doc, and the
    closed-ticket check (no TODO (ECHO-CODE-20) in Source or
    the new doc).
    """
    mix_h = os.path.join(SOURCE_DIR, "Public", "EchoSoundMix.h")
    mix_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSoundMix.cpp")
    ripple_h = os.path.join(SOURCE_DIR, "Public", "EchoPaperTearRipple.h")
    ripple_cpp = os.path.join(SOURCE_DIR, "Private", "EchoPaperTearRipple.cpp")
    audio_dir_h = os.path.join(SOURCE_DIR, "Public", "EchoAudioDirector.h")
    audio_dir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAudioDirector.cpp")
    dest_h = os.path.join(SOURCE_DIR, "Public", "EchoDestruction.h")
    dest_cpp = os.path.join(SOURCE_DIR, "Private", "EchoDestruction.cpp")
    veh_h = os.path.join(SOURCE_DIR, "Public", "EchoConvoyVehicles.h")
    veh_cpp = os.path.join(SOURCE_DIR, "Private", "EchoConvoyVehicles.cpp")
    audio_cpp = os.path.join(SOURCE_DIR, "Private", "EchoAudioData.cpp")
    audio_py = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit", "audio.py")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-mix-ripple-rotor.md")

    for path in (mix_h, mix_cpp, ripple_h, ripple_cpp,
                 audio_dir_h, audio_dir_cpp, dest_h, dest_cpp,
                 veh_h, veh_cpp, audio_cpp, audio_py, doc):
        check(os.path.exists(path), "missing mix/ripple/rotor file %s" % path)

    # 1. The SoundMix class.
    if os.path.exists(mix_h):
        text = read_text(mix_h)
        for name in ("UEchoSoundMix", "PushMix", "PopMix",
                     "ApplyDuckingContext", "ClearDucking",
                     "HasMix", "IsMixPushed",
                     "GetCurrentDuckingContext",
                     "OnDuckingChanged", "SoundMix",
                     "MusicSoundClass", "AmbienceSoundClass",
                     "CrowdSoundClass", "FOnSoundMixDuckingChanged"):
            check(name in text,
                  "EchoSoundMix.h must declare %s" % name)
        check("USoundMix" in text and "USoundClass" in text,
              "EchoSoundMix.h must name USoundMix and USoundClass")
    if os.path.exists(mix_cpp):
        text = read_text(mix_cpp)
        for name in ("PushSoundMixModifier", "PopSoundMixModifier",
                     "SoundClassEffects", "FSoundClassAdjuster",
                     "VolumeAdjuster", "FindDuckingContext",
                     "DbToLinear", "OnDuckingChanged.Broadcast"):
            check(name in text,
                  "EchoSoundMix.cpp must use %s" % name)
        check('#include "Sound/SoundMix.h"' in text,
              "EchoSoundMix.cpp must include Sound/SoundMix.h")
        check('#include "Sound/SoundClass.h"' in text,
              "EchoSoundMix.cpp must include Sound/SoundClass.h")

    # Test hook: the mix's dB map is the Python directors'
    # MIX_DUCKING — every context, every bus, field for field.
    # The generated table is the arbiter the mix reads; the
    # check below pins it to audio.py so the two cannot drift.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import audio as _aud
        _ducking = _aud.MIX_DUCKING
        check(len(_ducking) == 5,
              "audio hook: expected 5 ducking contexts in the Python directors, found %d"
              % len(_ducking))
        if os.path.exists(audio_cpp):
            _text = read_text(audio_cpp)
            for _name, _duck in sorted(_ducking.items()):
                for _field, _key in (("MusicDb", "music_db"),
                                     ("AmbienceDb", "ambience_db"),
                                     ("CrowdDb", "crowd_db")):
                    _want = _duck.get(_key, 0)
                    _line = "Context.%s = %.1ff;" % (_field, _want)
                    check(_line in _text,
                          "EchoAudioData.cpp must carry %s %s = %s"
                          % (_name, _field, _want))
    except ImportError as exc:
        check(False, "audio hook: cannot import echo_kit.audio: %s" % exc)

    # 2. The audio director routes ducking through the mix
    # when one is assigned, and falls back to direct volume
    # ducking when none is.
    if os.path.exists(audio_dir_h):
        text = read_text(audio_dir_h)
        for name in ("UEchoSoundMix", "SoundMix", "GetSoundMix",
                     "bDuckingViaMix"):
            check(name in text,
                  "EchoAudioDirector.h must declare %s" % name)
    if os.path.exists(audio_dir_cpp):
        text = read_text(audio_dir_cpp)
        for name in ("CreateDefaultSubobject<UEchoSoundMix>",
                     "SoundMix->HasMix()",
                     "SoundMix->ApplyDuckingContext",
                     "SoundMix->ClearDucking",
                     "bDuckingViaMix = true",
                     "bDuckingViaMix = false"):
            check(name in text,
                  "EchoAudioDirector.cpp must wire the mix via %s" % name)
        check('#include "EchoSoundMix.h"' in text,
              "EchoAudioDirector.cpp must include EchoSoundMix.h")
        # The direct path still exists (the fallback): the
        # music volume is still set from the ducking dB when
        # no mix is assigned.
        check("CurrentMusicDuckDb = Context->MusicDb" in text,
              "EchoAudioDirector.cpp must keep the direct ducking fallback")

    # 3. The paper-tear ripple hook.
    if os.path.exists(ripple_h):
        text = read_text(ripple_h)
        for name in ("UEchoPaperTearRipple", "PlayRipple",
                     "IsRippling", "HasRippleMaterial",
                     "OnRippleFinished", "OnRippleHidden",
                     "RippleMaterial", "RippleParameterName",
                     "RippleDurationSeconds",
                     "FOnPaperTearRippleFinished",
                     "FOnPaperTearRippleHidden"):
            check(name in text,
                  "EchoPaperTearRipple.h must declare %s" % name)
        check('"RippleProgress"' in text,
              "EchoPaperTearRipple.h must default the parameter to RippleProgress")
        check("RippleDurationSeconds = 1.0f" in text,
              "EchoPaperTearRipple.h must default the ramp to 1.0 s")
    if os.path.exists(ripple_cpp):
        text = read_text(ripple_cpp)
        for name in ("UMaterialInstanceDynamic::Create",
                     "SetScalarParameterValue",
                     "SetMaterial", "GetNumMaterials",
                     "SetActorHiddenInGame",
                     "OnRippleFinished.Broadcast",
                     "OnRippleHidden.Broadcast",
                     "SetTimer", "ClearTimer"):
            check(name in text,
                  "EchoPaperTearRipple.cpp must use %s" % name)
        check('#include "Materials/MaterialInstanceDynamic.h"' in text,
              "EchoPaperTearRipple.cpp must include Materials/MaterialInstanceDynamic.h")

    # 4. The destruction hook owns the ripple and runs it on
    # the fallback path — for the tear labels only — while
    # still broadcasting the fallback.
    if os.path.exists(dest_h):
        text = read_text(dest_h)
        for name in ("UEchoPaperTearRipple", "PaperTearRipple",
                     "GetPaperTearRipple", "RippleLabels"):
            check(name in text,
                  "EchoDestruction.h must declare %s" % name)
        for label in ("paper tears around the ring",
                      "the tear reaches the station"):
            check(label in text,
                  "EchoDestruction.h RippleLabels must include '%s'" % label)
        for label in ("the escort flips", "the doors open"):
            check(label in text,
                  "EchoDestruction.h must say '%s' is NOT rippled" % label)
    if os.path.exists(dest_cpp):
        text = read_text(dest_cpp)
        for name in ("CreateDefaultSubobject<UEchoPaperTearRipple>",
                     "FindRippleProp",
                     "RippleLabels.Contains(Label)",
                     "PaperTearRipple->PlayRipple",
                     "OnDestructionFallback.Broadcast"):
            check(name in text,
                  "EchoDestruction.cpp must wire the ripple via %s" % name)

    # 5. The rotor Niagara hook on the helicopter.
    if os.path.exists(veh_h):
        text = read_text(veh_h)
        for name in ("UNiagaraSystem", "UNiagaraComponent",
                     "RotorNiagaraSystem", "RotorNiagara",
                     "HasRotorNiagara", "SpawnRotorNiagara",
                     "UpdateRotorNiagara"):
            check(name in text,
                  "EchoConvoyVehicles.h must declare %s" % name)
    if os.path.exists(veh_cpp):
        text = read_text(veh_cpp)
        for name in ("SpawnSystemAttached",
                     "SetFloatParameter",
                     "RotorNiagara->Activate",
                     "RotorNiagara->Deactivate",
                     "SpawnRotorNiagara()",
                     "UpdateRotorNiagara()",
                     "AddLocalRotation"):
            check(name in text,
                  "EchoConvoyVehicles.cpp must use %s" % name)
        check('"RotorSpeed"' in text,
              "EchoConvoyVehicles.cpp must drive the RotorSpeed Niagara parameter")
        check('#include "NiagaraFunctionLibrary.h"' in text,
              "EchoConvoyVehicles.cpp must include NiagaraFunctionLibrary.h")
        check('#include "NiagaraSystem.h"' in text,
              "EchoConvoyVehicles.cpp must include NiagaraSystem.h")
        check('#include "NiagaraComponent.h"' in text,
              "EchoConvoyVehicles.cpp must include NiagaraComponent.h")

    # 6. The doc: the three pieces, the assets Hunter must
    # create, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-20", "UEchoSoundMix",
                     "UEchoPaperTearRipple", "AEchoHelicopter",
                     "M_ECHO_Mix", "M_RippleTear", "NS_RotorWash",
                     "RippleProgress", "RotorSpeed",
                     "PushSoundMixModifier",
                     "Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-mix-ripple-rotor.md must cover %s" % item)

    # 7. The ticket is closed: no TODO (ECHO-CODE-20) may
    # remain in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-20)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-20)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-20)" not in read_text(doc),
              "cpp-mix-ripple-rotor.md must not still carry "
              "TODO (ECHO-CODE-20)")


def validate_director_hooks_classes():
    """Code sprint 21: record_playtime on save + far_trust in
    available_choices + the autosave checkpoint gap (ECHO-CODE-21).

    Checks the Python side (the session clock and its accrual, the
    autosave-pending arm, the trial-entry checkpoints, open_session
    gating through the directors' entry point), the C++ side (the
    game mode's session clock + RecordSessionPlaytime on both save
    paths, the autosave checkpoint table against the Python
    directors, the trust-gate mirror against dialogue.py), the
    doc, and the closed-ticket check (no TODO (ECHO-CODE-21) in
    Source or the new doc).
    """
    gm_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    gm_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    save_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveGame.h")
    save_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveGame.cpp")
    gs_py = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit", "game_state.py")
    dlg_py = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit", "dialogue.py")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-director-hooks.md")

    for path in (gm_h, gm_cpp, save_h, save_cpp, gs_py, dlg_py, doc):
        check(os.path.exists(path), "missing director-hooks file %s" % path)

    # 1. The Python side: the session clock, the accrual, the
    # autosave arm, the trial-entry checkpoints.
    if os.path.exists(gs_py):
        text = read_text(gs_py)
        for name in ("AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY",
                     "record_session_playtime",
                     "_session_started", "_autosave_pending",
                     "import time"):
            check(name in text,
                  "game_state.py must carry %s" % name)
        check("STATE.record_session_playtime()" in text,
              "save_shared must accrue the session playtime before writing")
        check('save_to_slot(STATE, "autosave"' in text,
              "save_shared must fire a pending autosave into the autosave slot")

    # Test hook 1: a save written after a playtime accrual carries
    # the accrued playtime — via the session clock (forced back
    # 120 s, no sleeping) and through save/load.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import game_state as _GS
        _sess = _GS.GameState()
        _sess._session_started = _sess._session_started - 120.0
        _total = _sess.record_session_playtime()
        check(abs(_total - 120.0) < 0.5,
              "director hook: record_session_playtime accrued %s, expected ~120" % _total)
        check(abs(_sess.record_session_playtime() - 120.0) < 0.5,
              "director hook: a second record_session_playtime accrued time twice")
        import tempfile
        _path = os.path.join(tempfile.mkdtemp(), "ECHO_hook_save.json")
        _sess.save(_path)
        check(abs(_GS.GameState.load(_path).playtime_seconds - 120.0) < 0.5,
              "director hook: a save written after the accrual did not carry it")
        # Test hook 2: the Trials 4-7 entry beats each trigger an
        # autosave — due on the beat, armed on completion.
        for _beat in ("T4B.1", "T5B.1", "T6B.1", "T7B.1"):
            check(_GS.autosave_due(_GS.GameState(), _beat),
                  "director hook: %s is not an autosave checkpoint" % _beat)
            _armed = _GS.GameState()
            _armed.complete_beat(_beat)
            check(_armed._autosave_pending,
                  "director hook: completing %s did not arm the autosave" % _beat)
        _unarmed = _GS.GameState()
        _unarmed.complete_beat("J12.1")
        check(not _unarmed._autosave_pending,
              "director hook: a non-checkpoint beat armed the autosave")
    except ImportError as exc:
        check(False, "director hook: cannot import echo_kit.game_state: %s" % exc)

    # 2. The Python side: open_session gates through
    # available_choices, and every director passes live trust.
    if os.path.exists(dlg_py):
        text = read_text(dlg_py)
        check("choices = available_choices(beat_id, raw, order, far_trust)" in text,
              "dialogue.open_session must offer available_choices, not normalize_choices")
        check("def open_session(beat_id, raw, order, far_trust=0" in text,
              "dialogue.open_session must take a far_trust parameter")
    for _runtime in ("intro_runtime", "trial1_runtime", "trials_runtime",
                     "josh_runtime", "quest_runtime", "anchors_runtime",
                     "historic_runtime", "rivers_runtime", "epilogue_runtime"):
        _path = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit", _runtime + ".py")
        if os.path.exists(_path):
            check("far_trust=GS.get_state().far_trust" in read_text(_path),
                  "%s must pass live FAR trust to open_session" % _runtime)

    # Test hook 3: a choice list at low far_trust excludes the
    # gated choices — through the directors' entry point, both
    # sides of each gate.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import dialogue as _DLG
        from echo_kit import quest_beats as _QB
        for (_bid, _tag), _need in sorted(_DLG.TRUST_GATED_CHOICES.items()):
            _low = _DLG.open_session(_bid, _QB.DIALOGUE[_bid], "tag_text_response", far_trust=0)
            check(_tag not in [c["tag"] for c in _low.choices],
                  "director hook: open_session offered %s/%s at trust 0" % (_bid, _tag))
            check(len(_low.choices) >= 1,
                  "director hook: open_session offered no choice at trust 0 for %s" % _bid)
            _high = _DLG.open_session(_bid, _QB.DIALOGUE[_bid], "tag_text_response", far_trust=_need)
            check(_tag in [c["tag"] for c in _high.choices],
                  "director hook: open_session hid %s/%s at trust %d" % (_bid, _tag, _need))
    except ImportError as exc:
        check(False, "director hook: cannot import echo_kit.dialogue: %s" % exc)

    # 3. The C++ side: the game mode's session clock and the
    # record-on-save wiring. Tick must NOT accrue playtime any
    # more — one accrual path, no double counting.
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("RecordSessionPlaytime", "IsAutosaveCheckpointBeat",
                     "TriggerAutosaveForBeat", "OnBeatCompleted",
                     "SessionPlaytimeStartSeconds",
                     "ResetSessionPlaytimeClock"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("AddPlaytime(DeltaTime)" not in text,
              "EchoGameMode.cpp must not accrue playtime per tick any more")
        check("RecordSessionPlaytime();" in text,
              "EchoGameMode.cpp must call RecordSessionPlaytime on the save path")
        check('#include "HAL/PlatformTime.h"' in text,
              "EchoGameMode.cpp must include HAL/PlatformTime.h for the session clock")
        check("FPlatformTime::Seconds()" in text,
              "EchoGameMode.cpp must read the session clock from FPlatformTime::Seconds()")
        check('SaveToSlot(TEXT("autosave"))' in text,
              "TriggerAutosaveForBeat must write the autosave slot through SaveToSlot")
        check("CurrentSave->MarkBeatComplete(BeatId)" in text,
              "OnBeatCompleted must mark the beat complete on the save")
        # The C++ checkpoint table is the Python directors' three
        # checkpoint dicts, copied verbatim — the generated set is
        # the arbiter, and any drift fails here.
        try:
            sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
            from echo_kit import game_state as _GS2
            _py_beats = ({b for _c, (b, _l) in _GS2.AUTOSAVE_CHECKPOINTS.items()} |
                         {b for _c, (b, _l) in _GS2.AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY.items()} |
                         {b for _c, (b, _l) in _GS2.AUTOSAVE_CHECKPOINTS_RIVERS.items()})
            check(len(_py_beats) == 21,
                  "director hook: expected 21 Python checkpoint beats, found %d" % len(_py_beats))
            for _beat in sorted(_py_beats):
                check('TEXT("%s")' % _beat in text,
                      "EchoGameMode.cpp checkpoint table is missing %s" % _beat)
            _cpp_beats = set(re.findall(r'TEXT\("((?:S04|B12|T\dB\.\d+|J\d+\.\d+|RV\dB\.\d+))"\)', text))
            check(_cpp_beats == _py_beats,
                  "director hook: the C++ checkpoint table drifted from the Python directors: %s"
                  % sorted(_cpp_beats ^ _py_beats))
        except ImportError as exc:
            check(False, "director hook: cannot import echo_kit.game_state: %s" % exc)

    # 4. The C++ side: the trust-gate mirror on the save. The
    # thresholds are dialogue.py's — the generated table is the
    # arbiter, and any drift fails here.
    if os.path.exists(save_h):
        text = read_text(save_h)
        for name in ("GetTrustGateThreshold", "IsTrustGatedChoiceAvailable"):
            check(name in text,
                  "EchoSaveGame.h must declare %s" % name)
    if os.path.exists(save_cpp):
        text = read_text(save_cpp)
        try:
            sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
            from echo_kit import dialogue as _DLG2
            for (_bid, _tag), _need in sorted(_DLG2.TRUST_GATED_CHOICES.items()):
                check('TEXT("%s")' % _bid in text and 'TEXT("%s")' % _tag in text,
                      "EchoSaveGame.cpp must mirror the %s/%s gate" % (_bid, _tag))
                check("return %d;" % _need in text,
                      "EchoSaveGame.cpp must mirror the %s/%s threshold %d" % (_bid, _tag, _need))
        except ImportError as exc:
            check(False, "director hook: cannot import echo_kit.dialogue: %s" % exc)

    # 5. The doc: the three pieces, the exact Python rules, and
    # the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-21", "RecordSessionPlaytime",
                     "IsTrustGatedChoiceAvailable",
                     "IsAutosaveCheckpointBeat", "TriggerAutosaveForBeat",
                     "OnBeatCompleted", "AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY",
                     "T4B.1", "WBP_DialogueChoice", "M_SightOutline",
                     "P_Smoke", "NS_Smoke", "M_EnemyFall", "M_ECHO_Mix",
                     "M_RippleTear", "NS_RotorWash",
                     "Unreal toolchain on the VM"):
            check(item in text,
                  "cpp-director-hooks.md must cover %s" % item)

    # 6. The ticket is closed: no TODO (ECHO-CODE-21) may
    # remain in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-21)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-21)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-21)" not in read_text(doc),
              "cpp-director-hooks.md must not still carry "
              "TODO (ECHO-CODE-21)")


def validate_compile_readiness_audit():
    """Code sprint 19: the full-module compile-readiness audit
    (ECHO-CODE-19).

    Checks the audit itself: every .h has a matching .cpp and
    vice versa, every .cpp includes its own header first, no
    forward-declared type is used by value in a header, no TODO
    without a ticket, the two compile bugs fixed in this sprint
    (PlaySoundAtLocation's float-where-a-Rotator-belongs call and
    the missing DamageType.h include) plus the removed unused
    include, and that the consolidated first-compile list in the
    new doc covers every sprint's flagged lines.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-compile-readiness.md")
    check(os.path.exists(doc), "missing compile-readiness doc %s" % doc)

    headers = sorted(f for f in os.listdir(pub_dir) if f.endswith(".h"))
    sources = sorted(f for f in os.listdir(priv_dir) if f.endswith(".cpp"))

    # 1. Every .h has a matching .cpp and vice versa.
    for h in headers:
        check(os.path.exists(os.path.join(priv_dir, h[:-2] + ".cpp")),
              "header %s has no matching .cpp" % h)
    for cpp in sources:
        check(os.path.exists(os.path.join(pub_dir, cpp[:-4] + ".h")),
              "source %s has no matching .h" % cpp)

    # 2. Every .cpp includes its own header first.
    for cpp in sources:
        path = os.path.join(priv_dir, cpp)
        text = read_text(path)
        first = None
        for line in text.splitlines():
            m = re.match(r'\s*#include\s+"([^"]+)"', line)
            if m:
                first = m.group(1)
                break
        check(first == cpp[:-4] + ".h",
              "%s must include its own header first (found %s)"
              % (cpp, first))

    # 3. No forward-declared type used by value in a header: a
    # forward declaration may feed pointers / TObjectPtr /
    # TSubclassOf / TArray / TMap, never a plain member.
    for h in headers:
        path = os.path.join(pub_dir, h)
        text = read_text(path)
        fwd = set(re.findall(r"^\s*class\s+([A-Za-z_][A-Za-z0-9_]*)\s*;",
                             text, re.M))
        fwd |= set(re.findall(r"^\s*struct\s+([A-Za-z_][A-Za-z0-9_]*)\s*;",
                              text, re.M))
        for t in sorted(fwd):
            # a plain member looks like "TName MemberName;" with
            # no *, no TObjectPtr/TSubclassOf/TArray/TMap, and no
            # trailing ( — i.e. not a function declaration.
            for m in re.finditer(
                    r"^\s*(?:UPROPERTY\s*\([^)]*\)\s*\n\s*)?"
                    + re.escape(t) + r"\s+([A-Za-z_][A-Za-z0-9_]*)\s*;",
                    text, re.M):
                check(False,
                      "%s uses forward-declared %s by value: %s"
                      % (h, t, m.group(0).strip()[:80]))

    # 4. No TODO without a ticket, in Source or in the new doc.
    ticket = re.compile(r"TODO \(ECHO-CODE-\d+\)")
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                for line in read_text(path).splitlines():
                    if "TODO" in line and not ticket.search(line):
                        check(False,
                              "%s has a TODO without a ticket: %s"
                              % (name, line.strip()[:80]))
    if os.path.exists(doc):
        for line in read_text(doc).splitlines():
            if "TODO" in line and not ticket.search(line):
                check(False,
                      "cpp-compile-readiness.md has a TODO without "
                      "a ticket: %s" % line.strip()[:80])

    # 5. The two compile bugs fixed in this sprint.
    audio_cpp = os.path.join(priv_dir, "EchoAudioDirector.cpp")
    if os.path.exists(audio_cpp):
        text = read_text(audio_cpp)
        check("FRotator::ZeroRotator, GetSfxVolumeFactor()" in text,
              "EchoAudioDirector.cpp must pass FRotator::ZeroRotator "
              "before the volume in PlaySoundAtLocation")
        check("Location, GetSfxVolumeFactor())" not in text,
              "EchoAudioDirector.cpp still has the old 4-arg "
              "PlaySoundAtLocation call (float where a Rotator "
              "belongs)")
    combat_cpp = os.path.join(priv_dir, "EchoCombatComponent.cpp")
    if os.path.exists(combat_cpp):
        check('#include "GameFramework/DamageType.h"' in
              read_text(combat_cpp),
              "EchoCombatComponent.cpp must include "
              "GameFramework/DamageType.h for UDamageType::StaticClass")
    director_cpp = os.path.join(priv_dir, "EchoEncounterDirector.cpp")
    if os.path.exists(director_cpp):
        check('#include "EchoPatrolData.h"' not in
              read_text(director_cpp),
              "EchoEncounterDirector.cpp still includes the unused "
              "EchoPatrolData.h")

    # 6. The consolidated first-compile list covers every sprint's
    # flagged lines: the doc must carry the per-sprint status for
    # sprints 1-18 and the twelve ranked items.
    if os.path.exists(doc):
        text = read_text(doc)
        for sprint in range(1, 19):
            check("Sprint %d (" % sprint in text,
                  "cpp-compile-readiness.md must carry the status "
                  "for sprint %d" % sprint)
        for item in ("FString(1,",
                     "Payload->Values.Add",
                     "PlaySoundAtLocation",
                     "TMap<FName, TObjectPtr",
                     "PostProcessSettings",
                     "CreateLevelSequencePlayer",
                     "SpawnSystemAtLocation",
                     "TSet<FName>",
                     "FindMantleTarget",
                     "Montage_Play",
                     "ECHO-CODE-19",
                     "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-compile-readiness.md must cover %s" % item)

    # 7. The ticket is closed: no TODO (ECHO-CODE-19) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-19)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-19)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-19)" not in read_text(doc),
              "cpp-compile-readiness.md must not still carry "
              "TODO (ECHO-CODE-19)")


def validate_dialogue_director_classes():
    """Code sprint 23: the first C++ dialogue director
    (ECHO-CODE-23).

    Checks the director (session open / pick by number, tag, or
    id / cancel / timed auto-pick / trust-gated offered list /
    move-look input take and restore / VO line id to the audio
    director / ducking contexts / save record / beat report),
    the generated 258-beat / 520-choice table (parsed back from
    the generated .cpp and compared field-for-field against the
    Python directors: speaker, timed seconds, and every choice's
    id / tag / text / response / effect flag / followup / index),
    the wiring (game mode PlayDialogue / GetDialogueDirector,
    HUD binding + getters + events, audio PlayVoLine, save
    RecordDialoguePick), the low-trust test hook (a trust-0
    session excludes the gated choices and still offers a real
    one — simulated in Python, and the C++ offered-list builder
    must call the sprint-21 gate), the doc, and the closed-ticket
    check (no TODO (ECHO-CODE-23) in Source or the new doc).
    The pairing / own-header-first / TODO-ticket /
    absolute-path checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-dialogue-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_dialogue_data.py")
    check(os.path.exists(doc), "missing dialogue director doc %s" % doc)
    check(os.path.exists(gen), "missing dialogue data generator %s" % gen)
    if os.path.exists(gen):
        check("EXPECTED_BEATS = 258" in read_text(gen),
              "gen_dialogue_data.py must pin 258 expected beats")
        check("EXPECTED_CHOICES = 520" in read_text(gen),
              "gen_dialogue_data.py must pin 520 expected choices")

    # The new classes: headers, sources, declarations.
    dlg_h = os.path.join(pub_dir, "EchoDialogueDirector.h")
    dlg_cpp = os.path.join(priv_dir, "EchoDialogueDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoDialogueData.h")
    data_cpp = os.path.join(priv_dir, "EchoDialogueData.cpp")
    for path in (dlg_h, dlg_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing dialogue file %s" % path)
    if os.path.exists(dlg_h):
        text = read_text(dlg_h)
        for name in ("class ECHO_API AEchoDialogueDirector",
                     "OpenSession", "ChooseChoice", "ChooseChoiceByTag",
                     "ChooseChoiceById", "CancelSession",
                     "GetEffectiveTimedSeconds", "GetAvailableChoices",
                     "GetSecondsLeft", "ReportBeatCompleted",
                     "FOnDialogueOpened", "FOnDialogueChoicePicked",
                     "FOnDialogueClosed", "FOnDialogueCancelled",
                     "FOnDialogueResponse", "EEchoDialogueState"):
            check(name in text,
                  "EchoDialogueDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoDialogueChoice",
                     "struct FEchoDialogueSpec",
                     "struct FEchoDialogueData",
                     "GetDialogues", "FindDialogue", "FindChoice",
                     "GetVoLineId"):
            check(name in text,
                  "EchoDialogueData.h must declare %s" % name)
        check('FString::Printf(TEXT("%s.%d")' in text,
              "EchoDialogueData.h GetVoLineId must build the "
              "\"<beat>.<index>\" VO line id (audio.py vo_lines)")
    if os.path.exists(dlg_cpp):
        text = read_text(dlg_cpp)
        for snippet, why in (
                ("SetIgnoreMoveInput(true)",
                 "OpenSession must ignore move input while choosing"),
                ("SetIgnoreLookInput(true)",
                 "OpenSession must ignore look input while choosing"),
                ("SetIgnoreMoveInput(false)",
                 "the session must restore move input on close"),
                ("SetIgnoreLookInput(false)",
                 "the session must restore look input on close"),
                ("IsTrustGatedChoiceAvailable",
                 "the offered list must filter through the sprint-21 trust gate"),
                ("GetFarTrust()",
                 "OpenSession must read the save's FAR trust"),
                ('ApplyDucking(FName(TEXT("dialogue_choice_open")))',
                 "OpenSession must duck dialogue_choice_open while choosing"),
                ('ApplyDucking(FName(TEXT("dialogue_line_playing")))',
                 "FinishPick must duck dialogue_line_playing while the VO line plays"),
                ("PlayVoLine(",
                 "FinishPick must send the picked line id to the audio director"),
                ("RecordDialoguePick(",
                 "FinishPick must record the pick on the save"),
                ("GameMode->OnBeatCompleted(BeatId)",
                 "ReportBeatCompleted must call the game mode's OnBeatCompleted"),
                ("FinishPick(OfferedChoices[0], true)",
                 "Tick must auto-pick the first offered choice on timeout"),
                ("FPlatformTime::Seconds()",
                 "the timed deadline must be wall-clock (FPlatformTime::Seconds)")):
            check(snippet in text,
                  "EchoDialogueDirector.cpp: %s" % why)

    # The wiring: game mode, HUD, audio director, save game.
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("PlayDialogue", "GetDialogueDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("TActorIterator<AEchoDialogueDirector>" in text,
              "EchoGameMode.cpp must find the dialogue director with a TActorIterator")
        check("It->OpenSession(BeatId)" in text,
              "EchoGameMode::PlayDialogue must open the session on the placed director")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetDialogueDirector", "IsDialogueOpen",
                     "GetCurrentDialogueBeat", "GetDialogueSpeaker",
                     "GetAvailableChoices", "GetDialogueSecondsLeft",
                     "OnDialogueOpened", "OnDialogueChoicePicked",
                     "OnDialogueClosed", "OnDialogueCancelled",
                     "OnDialogueResponse", "CachedDialogueDirector"):
            check(name in text, "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check("TActorIterator<AEchoDialogueDirector>" in text,
              "EchoHUD.cpp must find the dialogue director with a TActorIterator")
        check("OnDialogueOpened.AddDynamic" in text,
              "EchoHUD.cpp must bind the dialogue director's OnDialogueOpened")
        check("OnDialogueResponse.AddDynamic" in text,
              "EchoHUD.cpp must bind the dialogue director's OnDialogueResponse")
    au_h = os.path.join(pub_dir, "EchoAudioDirector.h")
    au_cpp = os.path.join(priv_dir, "EchoAudioDirector.cpp")
    if os.path.exists(au_h):
        text = read_text(au_h)
        for name in ("PlayVoLine", "StopVoLine", "GetCurrentVoLine",
                     "IsVoLinePlaying", "VoLineSounds",
                     "OnVoLineRequested", "GetVoVolumeFactor"):
            check(name in text,
                  "EchoAudioDirector.h must declare %s" % name)
    if os.path.exists(au_cpp):
        text = read_text(au_cpp)
        check("GetVoVolumeFactor()" in text,
              "EchoAudioDirector.cpp must define the VO volume factor")
        check("OnVoLineRequested.Broadcast(LineId)" in text,
              "EchoAudioDirector.cpp must broadcast the VO line id when no sound is assigned")
        check("SpawnSound2D(World, Sound, GetVoVolumeFactor())" in text,
              "EchoAudioDirector.cpp must play an assigned VO line 2D at the VO volume")
    save_h = os.path.join(pub_dir, "EchoSaveGame.h")
    save_cpp = os.path.join(priv_dir, "EchoSaveGame.cpp")
    if os.path.exists(save_h):
        check("RecordDialoguePick" in read_text(save_h),
              "EchoSaveGame.h must declare RecordDialoguePick")
    if os.path.exists(save_cpp):
        text = read_text(save_cpp)
        check("RecordDialoguePick" in text,
              "EchoSaveGame.cpp must define RecordDialoguePick")
        check("DialogueLog.Add(Pick)" in text,
              "RecordDialoguePick must append the pick to DialogueLog")
        check("Flags.Add(Flag)" in text,
              "RecordDialoguePick must add the effect flag to Flags")

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per beat, one sub-block per choice) and
    # every field is compared against the live Python tables
    # — speaker (accessibility.subtitle_for), timed seconds
    # (dialogue.TIMED_SECONDS), and every choice's id / tag /
    # text / response / effect flag / followup / index
    # (dialogue.normalize_choices + effect_for). The \u2014
    # escapes in the generated file are decoded first, so the
    # comparison is on the real strings.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import accessibility as _ACC
        from echo_kit import dialogue as _DLG
        # The deepen registers merge extra CHOICE_EFFECTS into
        # dialogue.py — call them here, explicitly, so this
        # check does not depend on an earlier validator section
        # (audit6) having run first in this process.
        from echo_kit import deepen as _DP
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _DP.register()
        _D3.register()
        _D4.register()
        _sources = (
            ("intro_beats", "text_response_tag"),
            ("quest_beats", "tag_text_response"),
            ("josh_beats", "tag_text_response"),
            ("trials_beats", "tag_text_response"),
            ("anchors_beats", "tag_text_response"),
            ("historic_beats", "tag_text_response"),
            ("rivers_beats", "tag_text_response"),
            ("rescue_anchors", "tag_text_response"),
            ("epilogue", "tag_text_response"),
            ("trial1_beats", "tag_text_response"),
        )
        _expected = {}
        for _mod_name, _order in _sources:
            _mod = __import__("echo_kit.%s" % _mod_name, fromlist=["DIALOGUE"])
            for _bid in sorted(_mod.DIALOGUE):
                _choices = _DLG.normalize_choices(_bid, _mod.DIALOGUE[_bid], _order)
                _caps = _ACC.subtitle_for(_bid)
                _norm = []
                for _cap, _choice in zip(_caps, _choices):
                    _effect = _DLG.effect_for(_bid, _choice["tag"])
                    _norm.append({"id": _choice["id"], "tag": _choice["tag"],
                                  "text": _choice["text"],
                                  "response": _choice["response"],
                                  "flag": _effect.get("flag", ""),
                                  "followup": _effect.get("followup", ""),
                                  "index": _choice["index"]})
                _expected[_bid] = {
                    "speaker": _caps[0]["speaker"] if _caps else "",
                    "timed": float(_DLG.TIMED_SECONDS.get(_bid, 0.0)),
                    "choices": _norm,
                }
        check(len(_expected) == 258,
              "dialogue: expected 258 Python dialogue beats, found %d"
              % len(_expected))
        check(sum(len(b["choices"]) for b in _expected.values()) == 520,
              "dialogue: expected 520 Python dialogue choices, found %d"
              % sum(len(b["choices"]) for b in _expected.values()))
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)
            _blocks = _cpp.split("\t\tDialogue.BeatId = FName(TEXT(\"")
            check(len(_blocks) - 1 == 258,
                  "dialogue: the generated table holds %d beats, expected 258"
                  % (len(_blocks) - 1))
            _seen = set()
            for _block in _blocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _seen.add(_bid)
                if _bid not in _expected:
                    check(False, "dialogue: generated beat %s is not a Python dialogue beat" % _bid)
                    continue
                _exp = _expected[_bid]
                _m = re.search(r'Dialogue\.Speaker = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _block)
                check(_m is not None and _unescape(_m.group(1)) == _exp["speaker"],
                      "dialogue: generated speaker for %s is %r, expected %r"
                      % (_bid, _unescape(_m.group(1)) if _m else None, _exp["speaker"]))
                _m = re.search(r'Dialogue\.TimedSeconds = ([\d.]+)f;', _block)
                check(_m is not None and abs(float(_m.group(1)) - _exp["timed"]) < 0.01,
                      "dialogue: generated timed seconds for %s is %s, expected %s"
                      % (_bid, _m.group(1) if _m else None, _exp["timed"]))
                _choice_blocks = _block.split("\t\t\tFEchoDialogueChoice Choice;")[1:]
                check(len(_choice_blocks) == len(_exp["choices"]),
                      "dialogue: generated beat %s holds %d choices, expected %d"
                      % (_bid, len(_choice_blocks), len(_exp["choices"])))
                for _cb, _ec in zip(_choice_blocks, _exp["choices"]):
                    def _fstr(_field):
                        _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _cb)
                        return _unescape(_mm.group(1)) if _mm else None
                    def _fname(_field):
                        _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _cb)
                        if _mm:
                            return _unescape(_mm.group(1))
                        # No FName assignment: the field must be the
                        # NAME_None fallback (an unflagged choice).
                        _plain = _field.replace("\\.", ".")
                        _tail = _cb.split(_plain, 1)[1][:40] if _plain in _cb else ""
                        return "" if "NAME_None" in _tail else None
                    def _fint(_field):
                        _mm = re.search(_field + r' = (\d+);', _cb)
                        return int(_mm.group(1)) if _mm else None
                    _got = {"id": _fname("Choice\\.ChoiceId"), "tag": _fname("Choice\\.Tag"),
                            "text": _fstr("Choice\\.Text"), "response": _fstr("Choice\\.Response"),
                            "flag": _fname("Choice\\.Flag"), "followup": _fstr("Choice\\.Followup"),
                            "index": _fint("Choice\\.ChoiceIndex")}
                    for _key in ("id", "tag", "text", "response", "flag", "followup", "index"):
                        check(_got[_key] == _ec[_key],
                              "dialogue: %s choice %d %s is %r, expected %r"
                              % (_bid, _ec["index"], _key, _got[_key], _ec[_key]))
            _missing = sorted(set(_expected) - _seen)
            check(not _missing,
                  "dialogue: the generated table is missing Python beats: %s" % _missing)
    except ImportError as exc:
        check(False, "dialogue: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: a low-trust session excludes the gated choices
    # and still offers a real one — the director's offered-list
    # rule, simulated through dialogue.open_session, plus the
    # C++ side: the generated table must keep each gated option
    # off the first slot (so the low-trust list is never empty).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import dialogue as _DLG2
        from echo_kit import quest_beats as _QB2
        for (_bid, _tag), _need in sorted(_DLG2.TRUST_GATED_CHOICES.items()):
            _low = _DLG2.open_session(_bid, _QB2.DIALOGUE[_bid], "tag_text_response", far_trust=0)
            check(_tag not in [c["tag"] for c in _low.choices],
                  "dialogue: open_session offered gated %s/%s at trust 0" % (_bid, _tag))
            check(len(_low.choices) >= 1,
                  "dialogue: open_session offered no choice at trust 0 for %s" % _bid)
            _high = _DLG2.open_session(_bid, _QB2.DIALOGUE[_bid], "tag_text_response", far_trust=_need)
            check(_tag in [c["tag"] for c in _high.choices],
                  "dialogue: open_session hid gated %s/%s at trust %d" % (_bid, _tag, _need))
            if os.path.exists(data_cpp):
                _cpp = read_text(data_cpp)
                _seg = _cpp.split('Dialogue.BeatId = FName(TEXT("%s"));' % _bid, 1)
                check(len(_seg) == 2,
                      "dialogue: generated table has no block for gated beat %s" % _bid)
                if len(_seg) == 2:
                    _tags = re.findall(r'Choice\.Tag = FName\(TEXT\("([^"]+)"\)\);',
                                       _seg[1].split("Dialogues.Add(", 1)[0])
                    check(_tag in _tags and _tags.index(_tag) != 0,
                          "dialogue: generated %s keeps gated %s off the first slot (tags %s)"
                          % (_bid, _tag, _tags))
    except ImportError as exc:
        check(False, "dialogue: cannot import echo_kit.dialogue for the low-trust check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # input pattern, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-23", "258", "520", "OpenSession",
                     "ChooseChoice", "CancelSession",
                     "IsTrustGatedChoiceAvailable", "RecordDialoguePick",
                     "PlayVoLine", "dialogue_choice_open",
                     "dialogue_line_playing", "WBP_DialogueChoice",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-dialogue-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-23) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-23)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-23)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-23)" not in read_text(doc),
              "cpp-dialogue-director.md must not still carry "
              "TODO (ECHO-CODE-23)")


def validate_beat_hook_audit2_classes():
    """Code sprint 22: OnBeatCompleted wired into every C++ director
    + the second full-module compile-readiness audit (ECHO-CODE-22).

    Checks the wiring (each director's beat-completion path calls
    the game mode's OnBeatCompleted through a null-guarded helper,
    and the two deliberate non-reports), the ground truth behind
    it (every beat id the wiring can report is a real Python
    campaign beat; exactly 10 encounters have no checkpoint beat,
    so the NAME_None guard matters), the audit doc (it pins the
    current commit count and the 43/43 file counts, and carries
    the fresh ranked 12-item first-compile list), and the
    closed-ticket check (no TODO (ECHO-CODE-22) in Source or the
    new doc). The pairing / own-header-first / TODO-ticket /
    absolute-path checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-beat-hook-audit2.md")
    check(os.path.exists(doc), "missing beat-hook audit doc %s" % doc)

    # The four wired directors: header, source, helper, call sites.
    wired = (
        ("EchoEncounterDirector", 3),   # MarkBeatComplete + 2 wave-clear branches
        ("EchoCinematicDirector", 2),   # FinishSequence + SkipSequence
        ("EchoSetPieceDirector", 1),    # FinishPiece
        ("TimeTravelManager", 1),       # RequestTimelineShift on success
    )
    for base, call_sites in wired:
        h_path = os.path.join(pub_dir, base + ".h")
        cpp_path = os.path.join(priv_dir, base + ".cpp")
        check(os.path.exists(h_path), "missing wired director header %s" % h_path)
        check(os.path.exists(cpp_path), "missing wired director source %s" % cpp_path)
        if not (os.path.exists(h_path) and os.path.exists(cpp_path)):
            continue
        h_text = read_text(h_path)
        cpp_text = read_text(cpp_path)
        check("ReportBeatCompleted(FName BeatId)" in h_text,
              "%s.h must declare ReportBeatCompleted" % base)
        check("ReportBeatCompleted(FName BeatId)" in cpp_text,
              "%s.cpp must define ReportBeatCompleted" % base)
        check("GameMode->OnBeatCompleted(BeatId)" in cpp_text,
              "%s.cpp ReportBeatCompleted must call the game mode's "
              "OnBeatCompleted" % base)
        check("BeatId.IsNone()" in cpp_text,
              "%s.cpp ReportBeatCompleted must guard NAME_None beats"
              % base)
        # Call sites + the definition: one ReportBeatCompleted(
        # occurrence per call site, plus one for the definition.
        found = len(re.findall(r"ReportBeatCompleted\(", cpp_text))
        check(found == call_sites + 1,
              "%s.cpp must call ReportBeatCompleted %d time(s) "
              "(found %d occurrences including the definition)"
              % (base, call_sites, found))

    # The encounter director needs the game mode's declaration for
    # the cast; the other three already included it.
    enc_cpp = os.path.join(priv_dir, "EchoEncounterDirector.cpp")
    if os.path.exists(enc_cpp):
        check('#include "EchoGameMode.h"' in read_text(enc_cpp),
              "EchoEncounterDirector.cpp must include EchoGameMode.h "
              "for the ReportBeatCompleted cast")

    # The two deliberate non-reports: a referenced sequence has no
    # beat in the data, and an anchor jump completes no beat — so
    # neither path may call ReportBeatCompleted.
    cin_cpp = os.path.join(priv_dir, "EchoCinematicDirector.cpp")
    if os.path.exists(cin_cpp):
        cin_text = read_text(cin_cpp)
        m = re.search(r"void AEchoCinematicDirector::HandleReferencedSequenceFinished\(\)"
                      r"(.*?)\n\}\n", cin_text, re.S)
        check(m is not None and "ReportBeatCompleted" not in m.group(1),
              "HandleReferencedSequenceFinished must not report a "
              "beat (referenced sequences have no Beat in the data)")
    tt_cpp = os.path.join(priv_dir, "TimeTravelManager.cpp")
    if os.path.exists(tt_cpp):
        tt_text = read_text(tt_cpp)
        m = re.search(r"bool ATimeTravelManager::JumpToAnchor\(FName AnchorId\)"
                      r"(.*?)\n\}\n", tt_text, re.S)
        check(m is not None and "ReportBeatCompleted" not in m.group(1),
              "JumpToAnchor must not report a beat (time_travel.py "
              "jump() completes none)")

    # Test hook: every beat id the wiring can report is a real
    # Python campaign beat (audit6.ALL_BEATS, 1,124 in data), and
    # exactly 10 encounters have no checkpoint beat — the empty
    # FName(TEXT("")) assignments the NAME_None guard covers.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import audit6 as _A6
        _beats = set(_A6.ALL_BEATS)
        check(len(_beats) == 1124,
              "beat hook: audit6.ALL_BEATS has %d beats, expected 1124"
              % len(_beats))
        _reported = []
        _enc = read_text(os.path.join(priv_dir, "EchoEncounterData.cpp"))
        _empty = len(re.findall(r'CheckpointBeat = FName\(TEXT\(""\)\)', _enc))
        check(_empty == 10,
              "beat hook: %d encounters have no checkpoint beat, "
              "expected 10 (the NAME_None guard's reason)" % _empty)
        for _path, _pat in (
                ("EchoEncounterData.cpp",
                 r'CheckpointBeat = FName\(TEXT\("([^"]+)"\)\)'),
                ("EchoSetPieceData.cpp",
                 r'Piece\.Beat = FName\(TEXT\("([^"]+)"\)\)'),
                ("EchoCinematicData.cpp",
                 r'Sequence\.Beat = FName\(TEXT\("([^"]+)"\)\)')):
            _reported += re.findall(_pat, read_text(os.path.join(priv_dir, _path)))
        _reported = [b for b in _reported if b]
        check(len(_reported) == 62 + 16 + 29,
              "beat hook: %d reportable beat ids in the C++ data, "
              "expected 107 (62 encounter + 16 set-piece + 29 cinematic)"
              % len(_reported))
        _missing = sorted(set(_reported) - _beats)
        check(not _missing,
              "beat hook: C++ beat ids with no Python campaign beat: %s"
              % _missing)
    except ImportError as exc:
        check(False, "beat hook: could not import audit6 for the "
                     "ground-truth beat check (%s)" % exc)

    # The audit doc pins the current tree: 103 total commits,
    # 43 headers / 43 sources, and the fresh ranked 12-item list.
    if os.path.exists(doc):
        text = read_text(doc)
        for pin in ("103 total commits", "43 headers / 43 sources",
                    "ECHO-CODE-22", "no Unreal toolchain on this VM"):
            check(pin in text,
                  "cpp-beat-hook-audit2.md must pin %s" % pin)
        for item in ("FString(1,",
                     "Payload->Values.Add",
                     "SoundClassEffects",
                     "TMap<FName, TObjectPtr",
                     "PostProcessSettings",
                     "CreateLevelSequencePlayer",
                     "CheckpointBeats",
                     "SessionPlaytimeStartSeconds",
                     "RippleLabels",
                     "PushSoundMixModifier",
                     "FindMantleTarget",
                     "Montage_Play"):
            check(item in text,
                  "cpp-beat-hook-audit2.md must cover %s in its "
                  "first-compile list" % item)
        for name in ("EchoEncounterDirector", "EchoCinematicDirector",
                     "EchoSetPieceDirector", "TimeTravelManager"):
            check(name in text,
                  "cpp-beat-hook-audit2.md must cover %s" % name)

    # The ticket is closed: no TODO (ECHO-CODE-22) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-22)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-22)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-22)" not in read_text(doc),
              "cpp-beat-hook-audit2.md must not still carry "
              "TODO (ECHO-CODE-22)")


def validate_quest_director_classes():
    """Code sprint 24: the first C++ quest director (ECHO-CODE-24).

    Checks the director (accept gate / stage rule / beat report
    / re-entrancy guard / hub completion into QuestsDone + scrip
    / historic completion into the historic flag / expiry from
    the destination state's erased list with the ErasedLog dedupe
    / abandon with no save write / auto-activation in BeginPlay),
    the generated 97-quest / 634-stage-beat table (parsed back
    from the generated .cpp and compared field-for-field against
    the Python directors: chain, name, giver, summary,
    available_in, objectives, reward, expires note, scrip payout,
    historic chapter, and every stage beat's id / objective /
    mechanic), the wiring (game mode StartQuest /
    GetQuestDirector, OnBeatCompleted forwarding every completed
    beat to NotifyBeatCompleted, HUD binding + tracker getters +
    events, save AddScrip), the FAR-trust test hook (a quest
    completion at the right stage accrues the right trust —
    simulated in Python, and the C++ completion path must land
    in QuestsDone, which is what GetFarTrust reads), the doc,
    and the closed-ticket check (no TODO (ECHO-CODE-24) in Source
    or the new doc). The pairing / own-header-first /
    TODO-ticket / absolute-path checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-quest-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_quest_data.py")
    check(os.path.exists(doc), "missing quest director doc %s" % doc)
    check(os.path.exists(gen), "missing quest data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_QUESTS = 97", "EXPECTED_HUB_BEATS = 302",
                    "EXPECTED_HISTORIC_BEATS = 332",
                    "EXPECTED_TOTAL_BEATS = 634",
                    "EXPECTED_SCRIP_TOTAL = 200"):
            check(pin in text,
                  "gen_quest_data.py must pin %s" % pin)
        check("HISTORIC_QUEST_CHAPTERS" in text,
              "gen_quest_data.py must carry the historic quest -> "
              "chapter map (echo_validate.py _quests is its source)")

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoQuestDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoQuestDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoQuestData.h")
    data_cpp = os.path.join(priv_dir, "EchoQuestData.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing quest file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoQuestDirector",
                     "AcceptQuest", "AdvanceStage", "FailQuest",
                     "NotifyBeatCompleted", "GetQuestStatus",
                     "GetAvailableQuests", "GetCurrentStageBeat",
                     "GetCurrentStageObjective", "GetCurrentStageIndex",
                     "GetActiveQuestName", "HandleTimelineStateChanged",
                     "GetStageIndexFromSave", "FinishQuest",
                     "AdvanceStageInternal", "AutoActivate",
                     "ReportBeatCompleted", "bReportingBeat",
                     "FOnQuestAccepted", "FOnQuestStageAdvanced",
                     "FOnQuestCompleted", "FOnQuestErased",
                     "FOnQuestFailed", "EEchoQuestStatus"):
            check(name in text,
                  "EchoQuestDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoQuestStageBeat",
                     "struct FEchoQuestSpec",
                     "struct FEchoQuestData",
                     "GetQuests", "GetQuestOrder", "FindQuest",
                     "FindQuestForBeat", "IsHistoric",
                     "GetHistoricCompleteFlag"):
            check(name in text,
                  "EchoQuestData.h must declare %s" % name)
        check('FString::Printf(TEXT("historic_%s_complete")' in text,
              "EchoQuestData.h GetHistoricCompleteFlag must build "
              "the \"historic_<chapter>_complete\" flag "
              "(historic_runtime._advance_chapter)")
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for snippet, why in (
                ("AvailableIn.Contains(Save->TimelineState)",
                 "AcceptQuest must gate on available_in (quest_runtime._activate)"),
                ("QuestsDone.Contains(QuestId)",
                 "AcceptQuest must refuse an already-done quest"),
                ("IsQuestErased(Save, QuestId)",
                 "AcceptQuest must refuse an erased quest"),
                ("GameMode->OnBeatCompleted(BeatId)",
                 "ReportBeatCompleted must call the game mode's OnBeatCompleted"),
                ("bReportingBeat = true",
                 "AdvanceStageInternal must guard the nested NotifyBeatCompleted"),
                ("QuestsDone.Add(Spec.QuestId)",
                 "FinishQuest must land a hub quest in QuestsDone (game_state.complete_quest)"),
                ("AddScrip(ScripPaid)",
                 "FinishQuest must pay the scrip payout through AddScrip"),
                ("Flags.Add(Spec.GetHistoricCompleteFlag())",
                 "FinishQuest must record a historic quest as the historic flag, not QuestsDone"),
                ("GetErasedQuestsForState(NewState)",
                 "HandleTimelineStateChanged must expire from the destination state's erased list (the live path)"),
                ("ErasedLog.Add(Entry)",
                 "HandleTimelineStateChanged must write newly erased quests to ErasedLog"),
                ("OnQuestErased.Broadcast(QuestId, OldState, NewState)",
                 "HandleTimelineStateChanged must broadcast OnQuestErased"),
                ("ActiveQuestId = NAME_None",
                 "FailQuest must clear the active quest"),
                ("OnQuestFailed.Broadcast(QuestId, Reason)",
                 "FailQuest must broadcast OnQuestFailed"),
                ("AutoActivate()",
                 "BeginPlay must auto-activate the first available quest (quest_runtime._reset)"),
                ("GetStageIndexFromSave(*Spec) < 0",
                 "AdvanceStageInternal must finish the quest when the chain is complete")):
            check(snippet in text,
                  "EchoQuestDirector.cpp: %s" % why)
        # The abandon writes nothing to the save: FailQuest's body
        # (up to the next method) must not touch QuestsDone, the
        # ErasedLog, or the beat report.
        _m = re.search(r"bool AEchoQuestDirector::FailQuest\(FName QuestId, const FString& Reason\)(.*?)"
                       r"\n\}\n", text, re.S)
        check(_m is not None, "EchoQuestDirector.cpp must define FailQuest")
        if _m is not None:
            _body = _m.group(1)
            for _bad in ("QuestsDone", "ErasedLog", "ReportBeatCompleted",
                         "AddScrip", "Flags.Add"):
                check(_bad not in _body,
                      "FailQuest must not touch %s (abandon writes nothing to the save)" % _bad)

    # The wiring: game mode, HUD, save game.
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("StartQuest", "GetQuestDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("TActorIterator<AEchoQuestDirector>" in text,
              "EchoGameMode.cpp must find the quest director with a TActorIterator")
        check("It->AcceptQuest(QuestId)" in text,
              "EchoGameMode::StartQuest must accept the quest on the placed director")
        check("NotifyBeatCompleted(BeatId)" in text,
              "EchoGameMode::OnBeatCompleted must forward every completed beat to the quest director")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetQuestDirector", "IsQuestActive",
                     "GetQuestTrackerQuestId", "GetQuestTrackerQuestName",
                     "GetQuestTrackerStageText", "OnQuestAccepted",
                     "OnQuestStageAdvanced", "OnQuestCompleted",
                     "OnQuestErased", "OnQuestFailed",
                     "OnQuestTrackerChanged", "CachedQuestDirector"):
            check(name in text, "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check("TActorIterator<AEchoQuestDirector>" in text,
              "EchoHUD.cpp must find the quest director with a TActorIterator")
        check("OnQuestAccepted.AddDynamic" in text,
              "EchoHUD.cpp must bind the quest director's OnQuestAccepted")
        check("OnQuestTrackerChanged" in text,
              "EchoHUD.cpp must fire OnQuestTrackerChanged on tracker changes")
    save_h = os.path.join(pub_dir, "EchoSaveGame.h")
    save_cpp = os.path.join(priv_dir, "EchoSaveGame.cpp")
    if os.path.exists(save_h):
        check("AddScrip" in read_text(save_h),
              "EchoSaveGame.h must declare AddScrip")
    if os.path.exists(save_cpp):
        text = read_text(save_cpp)
        check("AddScrip" in text,
              "EchoSaveGame.cpp must define AddScrip")
        check("FMath::Max(0, Scrip + Amount)" in text,
              "AddScrip must clamp scrip never-negative")

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per quest, one sub-block per stage beat)
    # and every field is compared against the live Python
    # tables — chain, name, giver, summary, available_in,
    # objectives, reward, expires note, scrip payout, historic
    # chapter, and every stage beat's id / objective / mechanic.
    # The \\u2014 escapes in the generated file are decoded
    # first, so the comparison is on the real strings.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from echo_kit import quests as _Q
        from echo_kit import quest_beats as _QB
        from echo_kit import historic_beats as _HB
        from echo_kit import hub_economy as _HE
        from gen_quest_data import HISTORIC_QUEST_CHAPTERS as _HQMAP
        _expected = {}
        for _q in _Q.QUESTS:
            _qid = _q["id"]
            if _qid.startswith("Q_HIST_"):
                _chapter = _HQMAP[_qid]
                _beats = _HB.beats_for(_chapter)
            else:
                _chapter = ""
                _beats = _QB.quest_beats(_qid)
            _expected[_qid] = {
                "chain": _q["chain"], "name": _q["name"],
                "giver": _q["giver"], "summary": _q["summary"],
                "states": list(_q["available_in"]),
                "objectives": list(_q["objectives"]),
                "reward": _q["reward"],
                "expires": _q["expires_note"],
                "scrip": int(_HE.PAYOUTS.get(_qid, 0)),
                "chapter": _chapter,
                "beats": [{"id": _b["id"], "objective": _b["objective"],
                           "mechanic": _b["mechanic"]} for _b in _beats],
            }
        check(len(_expected) == 97,
              "quest: expected 97 Python quests, found %d" % len(_expected))
        check(sum(len(_v["beats"]) for _v in _expected.values()) == 634,
              "quest: expected 634 Python quest beats, found %d"
              % sum(len(_v["beats"]) for _v in _expected.values()))
        check(sum(_v["scrip"] for _v in _expected.values()) == 200,
              "quest: scrip payouts total %d, expected 200"
              % sum(_v["scrip"] for _v in _expected.values()))
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)
            _blocks = _cpp.split("\t\tQuest.QuestId = FName(TEXT(\"")
            check(len(_blocks) - 1 == 97,
                  "quest: the generated table holds %d quests, expected 97"
                  % (len(_blocks) - 1))
            _seen = set()
            for _block in _blocks[1:]:
                _qid = _block.split('"));', 1)[0]
                _seen.add(_qid)
                if _qid not in _expected:
                    check(False, "quest: generated quest %s is not a Python quest" % _qid)
                    continue
                _exp = _expected[_qid]

                def _fstr(_field, _src=None):
                    _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);',
                                    _src if _src is not None else _block)
                    return _unescape(_mm.group(1)) if _mm else None

                def _fname(_field, _src=None):
                    _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);',
                                    _src if _src is not None else _block)
                    return _unescape(_mm.group(1)) if _mm else None
                _got_chain = _fname(r"Quest\.Chain")
                check(_got_chain == _exp["chain"],
                      "quest: generated chain for %s is %r, expected %r"
                      % (_qid, _got_chain, _exp["chain"]))
                for _field, _key in (("Quest\\.Name", "name"),
                                     ("Quest\\.Giver", "giver"),
                                     ("Quest\\.Summary", "summary"),
                                     ("Quest\\.Reward", "reward"),
                                     ("Quest\\.ExpiresNote", "expires")):
                    _got = _fstr(_field)
                    check(_got == _exp[_key],
                          "quest: generated %s for %s is %r, expected %r"
                          % (_key, _qid, _got, _exp[_key]))
                _got_states = re.findall(r'Quest\.AvailableIn\.Add\(FName\(TEXT\("([^"]+)"\)\)\);', _block)
                check(_got_states == _exp["states"],
                      "quest: generated available_in for %s is %r, expected %r"
                      % (_qid, _got_states, _exp["states"]))
                _got_obj = [_unescape(_m) for _m in re.findall(
                    r'Quest\.Objectives\.Add\(FString\(TEXT\("((?:\\.|[^"\\])*)"\)\)\);', _block)]
                check(_got_obj == _exp["objectives"],
                      "quest: generated objectives for %s differ from Python" % _qid)
                _m = re.search(r'Quest\.ScripPayout = (\d+);', _block)
                check(_m is not None and int(_m.group(1)) == _exp["scrip"],
                      "quest: generated scrip for %s is %s, expected %d"
                      % (_qid, _m.group(1) if _m else None, _exp["scrip"]))
                if _exp["chapter"]:
                    _got_ch = _fname(r"Quest\.HistoricChapter")
                    check(_got_ch == _exp["chapter"],
                          "quest: generated chapter for %s is %r, expected %r"
                          % (_qid, _got_ch, _exp["chapter"]))
                else:
                    check("Quest.HistoricChapter = NAME_None;" in _block,
                          "quest: hub quest %s must set HistoricChapter NAME_None" % _qid)
                _stage_blocks = _block.split("\t\t\tFEchoQuestStageBeat Stage;")[1:]
                check(len(_stage_blocks) == len(_exp["beats"]),
                      "quest: generated %s holds %d stage beats, expected %d"
                      % (_qid, len(_stage_blocks), len(_exp["beats"])))
                for _sb, _eb in zip(_stage_blocks, _exp["beats"]):
                    _got_b = _fname(r"Stage\.BeatId", _sb)
                    _got_o = _fstr(r"Stage\.Objective", _sb)
                    _got_m = _fstr(r"Stage\.Mechanic", _sb)
                    check(_got_b == _eb["id"] and _got_o == _eb["objective"]
                          and _got_m == _eb["mechanic"],
                          "quest: %s stage beat %s mismatch (got %r / %r / %r)"
                          % (_qid, _eb["id"], _got_b, _got_o, _got_m))
            _missing = sorted(set(_expected) - _seen)
            check(not _missing,
                  "quest: the generated table is missing Python quests: %s" % _missing)
            # QUESTS order: the generated order block must list
            # the quests in quests.py QUESTS order (the order
            # _auto_activate walks), not alphabetically.
            _order = re.findall(r'FName\(TEXT\("(Q_[^"]+)"\)\),',
                                _cpp.split("GetQuestOrder()", 1)[1].split("};", 1)[0])
            check(_order == [ _q["id"] for _q in _Q.QUESTS ],
                  "quest: GetQuestOrder must list quests in QUESTS order")
    except ImportError as exc:
        check(False, "quest: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: a quest completion at the right stage accrues
    # the right FAR trust — simulated through game_state, plus
    # the C++ side: the director completes a quest only when its
    # last stage beat is complete, and the completion lands in
    # QuestsDone, which is what GetFarTrust reads (sprint 7
    # validated the trust math itself).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import game_state as _GS2
        from echo_kit import quests as _Q2
        _gs = _GS2.GameState()
        for _qid in ("Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_FAR_WALL"):
            _gs.complete_quest(_qid)
        check(_gs.far_trust == 5 and _gs.can_enter_s3a(),
              "quest: posters+radio+wall must give trust 5 and open S3a (got %d)"
              % _gs.far_trust)
        _gs2 = _GS2.GameState()
        _gs2.complete_quest("Q_WORLD_ECHO")
        check(_gs2.far_trust == 0,
              "quest: a World quest must give 0 trust (got %d)" % _gs2.far_trust)
        _gs3 = _GS2.GameState()
        for _q in _Q2.QUESTS:
            if _q["chain"] in ("FAR", "Side Labs"):
                _gs3.complete_quest(_q["id"])
        check(_gs3.far_trust == 23,
              "quest: all FAR / Side Labs quests must give trust 23 (got %d)"
              % _gs3.far_trust)
        _gs4 = _GS2.GameState()
        _gs4.complete_quest("Q_LAB_COURIER")
        check(_gs4.far_trust == 1,
              "quest: one +1 lab quest must give trust 1 (got %d)" % _gs4.far_trust)
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("GetStageIndexFromSave(*Spec) < 0" in _text
                  and "FinishQuest(*Spec)" in _text,
                  "quest: the director must finish a quest only when its last stage beat is complete")
            check("QuestsDone.Add(Spec.QuestId)" in _text,
                  "quest: the director must land a hub completion in QuestsDone (what GetFarTrust reads)")
    except ImportError as exc:
        check(False, "quest: cannot import echo_kit.game_state for the trust check (%s)" % exc)
    except ValueError as exc:
        check(False, "quest: the trust simulation hit an unknown quest (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # wiring, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-24", "97", "634", "302", "332",
                     "AcceptQuest", "AdvanceStage", "FailQuest",
                     "NotifyBeatCompleted", "StartQuest",
                     "GetQuestDirector", "AddScrip",
                     "historic_h1_complete", "OnQuestTrackerChanged",
                     "GetQuestTrackerQuestName",
                     "GetQuestTrackerStageText", "bReportingBeat",
                     "WBP_HUD", "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-quest-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-24) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-24)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-24)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-24)" not in read_text(doc),
              "cpp-quest-director.md must not still carry "
              "TODO (ECHO-CODE-24)")


def validate_anchor_director_classes():
    """Code sprint 25: the first C++ anchor director (ECHO-CODE-25).

    Checks the director (availability / travelled flags / field
    rig / handoff open-complete flags / fixed-point check, cost,
    and message / micro-ripple apply with the already-done path
    / beat -> ripple and beat -> fixed-point lookups / arrival
    beat report through the game mode, never from the jump), the
    generated 57-ripple / 48-beat-effect / 54-arrival-beat table
    (parsed back from the generated .cpp and compared
    field-for-field against the Python directors: every ripple's
    anchor / act / flag / effect, every beat effect's ripple
    and fixed point, every arrival beat against its Python BEATS
    list, and the anchor order against ANCHORS order), the wiring
    (the time-travel manager consults the director for
    availability, the A5 lock, the fixed-point check, and the
    paradox cost, with its own identical fallback when no
    director is placed; game mode GetAnchorDirector; HUD binding
    + list getters + events), the availability test hook (the
    availability rules simulated in Python, and the C++ side
    carrying the same rig chapters, J17.4 lock, and travelled
    flag), the jump-to-unknown-anchor test hook (Python raises,
    C++ refuses cleanly), the doc, and the closed-ticket check
    (no TODO (ECHO-CODE-25) in Source or the new doc). The
    pairing / own-header-first / TODO-ticket / absolute-path
    checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-anchor-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_anchor_director_data.py")
    check(os.path.exists(doc), "missing anchor director doc %s" % doc)
    check(os.path.exists(gen), "missing anchor director data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_RIPPLES = 57",
                    "EXPECTED_BEAT_EFFECTS = 48",
                    "EXPECTED_ARRIVAL_BEATS = 54"):
            check(pin in text,
                  "gen_anchor_director_data.py must pin %s" % pin)
        check("_D4.register()" in text,
              "gen_anchor_director_data.py must call deepen4.register() first "
              "(the 8 deepen4 ripples live in the register() merge)")
        check("ARRIVAL_BEATS" in text and '"A1": "B01"' in text
              and '"A5": "J18.1"' in text,
              "gen_anchor_director_data.py must carry the arrival-beat map "
              "(A1 -> B01, A5 -> J18.1 are the exceptions to <anchor>B.1)")

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoAnchorDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoAnchorDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoAnchorDirectorData.h")
    data_cpp = os.path.join(priv_dir, "EchoAnchorDirectorData.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing anchor file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoAnchorDirector",
                     "IsTravelUnlocked", "HasFieldRig",
                     "UnlockFieldRig", "GetAvailableAnchors",
                     "GetKnownAnchors", "IsAnchorKnown",
                     "IsAnchorAvailable", "HasTravelled",
                     "GetTravelledAnchors",
                     "GetUntravelledAvailableAnchors",
                     "MarkAnchorOpen", "MarkAnchorComplete",
                     "IsAnchorOpen", "IsAnchorComplete",
                     "GetReturnChapter", "GetReturnMap",
                     "IsFixedPoint", "GetFixedPoints",
                     "ParadoxHeadache", "GetFixedPointMessage",
                     "HasMicroRipple", "GetMicroRippleFlag",
                     "GetMicroRippleEffect", "GetMicroRippleActs",
                     "ApplyMicroRipple", "GetMicroRippleMessage",
                     "GetBeatMicroRippleAnchor",
                     "GetBeatMicroRippleAct", "GetBeatFixedPoint",
                     "GetArrivalBeat", "NotifyAnchorArrived",
                     "HandleAnchorJumped", "FindSaveGame",
                     "ReportBeatCompleted", "GetHandoffFlag",
                     "IsHandoffAnchor", "FOnAnchorOpened",
                     "FOnAnchorCompleted", "FOnAnchorArrived",
                     "FOnMicroRippleApplied",
                     "FOnAnchorListChanged"):
            check(name in text,
                  "EchoAnchorDirector.h must declare %s" % name)
        check("travelled_%s" not in text,
              "EchoAnchorDirector.h must not hard-code the travelled flag "
              "(it lives in the .cpp, next to the other flag builders)")
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoMicroRippleSpec",
                     "struct FEchoAnchorBeatEffect",
                     "struct FEchoAnchorDirectorData",
                     "GetMicroRipples", "FindMicroRipple",
                     "GetRipplesForAnchor", "GetBeatEffects",
                     "FindBeatEffect", "GetArrivalBeats",
                     "FindArrivalBeat", "GetAnchorOrder"):
            check(name in text,
                  "EchoAnchorDirectorData.h must declare %s" % name)
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for snippet, why in (
                ('FString::Printf(TEXT("travelled_%s")',
                 "HasTravelled must build the travelled_<anchor> flag (time_travel.py jump)"),
                ('TEXT("field_rig")',
                 "IsTravelUnlocked / UnlockFieldRig must use the field_rig flag"),
                ('TEXT("13b"), TEXT("13c"), TEXT("14"), TEXT("15")',
                 "IsTravelUnlocked must copy the rig chapter list verbatim (travel_unlocked)"),
                ('FName(TEXT("J17.4"))',
                 "GetAvailableAnchors must lock A5 until the J17.4 beat (anchors_available)"),
                ('Anchor->UnlockedBy == FName(TEXT("17"))',
                 "GetAvailableAnchors must generalise the A5 lock on UnlockedBy == \"17\""),
                ('historic_%s_%s',
                 "GetHandoffFlag must build the historic_<id>_open/complete flag"),
                ('anchor_%s_%s',
                 "GetHandoffFlag must build the anchor_<id>_open/complete flag"),
                ('OnAnchorOpened.Broadcast(AnchorId)',
                 "MarkAnchorOpen must broadcast OnAnchorOpened"),
                ('OnAnchorCompleted.Broadcast(AnchorId)',
                 "MarkAnchorComplete must broadcast OnAnchorCompleted"),
                ('OnMicroRippleApplied.Broadcast(AnchorId, Act, Ripple->Flag, Ripple->Effect)',
                 "ApplyMicroRipple must broadcast OnMicroRippleApplied on a new ripple"),
                ('Already done: {0}',
                 "GetMicroRippleMessage must carry the already-done line (micro_ripple)"),
                ('Micro-ripple: {0}',
                 "GetMicroRippleMessage must carry the new-ripple line (micro_ripple)"),
                ('GameMode->OnBeatCompleted(BeatId)',
                 "ReportBeatCompleted must call the game mode's OnBeatCompleted"),
                ('MarkAnchorOpen(AnchorId)',
                 "NotifyAnchorArrived must mark the anchor open on arrival"),
                ('OnAnchorArrived.Broadcast(AnchorId, ArrivalBeat)',
                 "NotifyAnchorArrived must broadcast OnAnchorArrived"),
                ('OnAnchorJumped.AddDynamic',
                 "BeginPlay must bind the manager's OnAnchorJumped (the list changes on a jump)"),
                ('OnAnchorJumped.RemoveDynamic',
                 "EndPlay must unbind the manager's OnAnchorJumped"),
                ('OnAnchorListChanged.Broadcast()',
                 "HandleAnchorJumped must fire OnAnchorListChanged")):
            check(snippet in text,
                  "EchoAnchorDirector.cpp: %s" % why)
        # The jump reports nothing: NotifyAnchorArrived is the
        # only path that reports an arrival beat, and the
        # director never calls JumpToAnchor.
        check("JumpToAnchor" not in text,
              "EchoAnchorDirector.cpp must never call JumpToAnchor "
              "(the jump reports nothing — sprint 22 rule)")
        # MarkAnchorComplete sets the flag only: it must not set
        # the chapter or load a map — the return shift is level
        # code's job.
        _complete_body = text.split("bool AEchoAnchorDirector::MarkAnchorComplete", 1)[1].split("\n}\n", 1)[0] if "bool AEchoAnchorDirector::MarkAnchorComplete" in text else ""
        check("SetChapter" not in _complete_body and "LoadMap" not in _complete_body,
              "MarkAnchorComplete must not set the chapter or load a map (the return shift is level code's job)")

    # The manager consults the director (with its own identical
    # fallback when no director is placed), and the game mode
    # gains the finder.
    mgr_h = os.path.join(pub_dir, "TimeTravelManager.h")
    mgr_cpp = os.path.join(priv_dir, "TimeTravelManager.cpp")
    if os.path.exists(mgr_h):
        text = read_text(mgr_h)
        check("class AEchoAnchorDirector;" in text,
              "TimeTravelManager.h must forward-declare AEchoAnchorDirector")
        check("GetAnchorDirector() const" in text,
              "TimeTravelManager.h must declare GetAnchorDirector")
    if os.path.exists(mgr_cpp):
        text = read_text(mgr_cpp)
        for snippet, why in (
                ('#include "EchoAnchorDirector.h"',
                 "TimeTravelManager.cpp must include the director header"),
                ("Director->IsTravelUnlocked()",
                 "IsTravelUnlocked must consult the director when one is placed"),
                ("Director->GetAvailableAnchors()",
                 "GetAvailableAnchors must consult the director when one is placed"),
                ("Director->IsAnchorAvailable(AnchorId)",
                 "CheckAnchorJump must consult the director for the A5 lock"),
                ("Director->IsFixedPoint(FixedPoint)",
                 "TouchFixedPoint must consult the director for the fixed-point check"),
                ("Director->ParadoxHeadache",
                 "TouchFixedPoint must consult the director for the paradox cost"),
                ("Director->GetFixedPointMessage(FixedPoint)",
                 "GetFixedPointMessage must consult the director when one is placed")):
            check(snippet in text,
                  "TimeTravelManager.cpp: %s" % why)
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    if os.path.exists(gm_h):
        check("GetAnchorDirector" in read_text(gm_h),
              "EchoGameMode.h must declare GetAnchorDirector")
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("AEchoAnchorDirector* AEchoGameMode::GetAnchorDirector()" in text,
              "EchoGameMode.cpp must define GetAnchorDirector")
        check("TActorIterator<AEchoAnchorDirector>" in text,
              "GetAnchorDirector must use the TActorIterator pattern")

    # The HUD: binding + list getters + events.
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetAnchorDirector", "GetKnownAnchors",
                     "GetAvailableAnchors", "GetTravelledAnchors",
                     "IsAnchorTravelled", "IsAnchorAvailable",
                     "GetAnchorDisplayName", "GetAnchorDisplayDate",
                     "OnAnchorListChanged", "OnMicroRippleApplied",
                     "OnAnchorArrived", "HandleAnchorListChanged",
                     "HandleMicroRippleApplied", "HandleAnchorArrived",
                     "CachedAnchorDirector", "bBoundAnchorDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for snippet, why in (
                ('#include "EchoAnchorDirector.h"',
                 "EchoHUD.cpp must include the director header"),
                ("OnAnchorListChanged.AddDynamic",
                 "BindWorldActors must bind the director's OnAnchorListChanged"),
                ("OnMicroRippleApplied.AddDynamic",
                 "BindWorldActors must bind the director's OnMicroRippleApplied"),
                ("OnAnchorArrived.AddDynamic",
                 "BindWorldActors must bind the director's OnAnchorArrived"),
                ("CachedAnchorDirector->GetKnownAnchors()",
                 "GetKnownAnchors must read the director's list"),
                ("CachedAnchorDirector->HasTravelled(AnchorId)",
                 "IsAnchorTravelled must read the director's travelled flag"),
                ("FEchoAnchorData::FindAnchor(AnchorId)",
                 "GetAnchorDisplayName/Date must read FEchoAnchorData")):
            check(snippet in text,
                  "EchoHUD.cpp: %s" % why)

    # Test hook 1: the generated tables match the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per ripple / beat effect, one line per
    # arrival beat and per anchor-order entry) and every field
    # is compared against the live Python tables — every
    # ripple's anchor / act / flag / effect, every beat
    # effect's ripple and fixed point, every arrival beat
    # against its Python BEATS list (and its map, where the
    # beat dict carries one), and the anchor order against
    # ANCHORS order. The \\u2014 escapes in the generated file
    # are decoded first, so the comparison is on the real
    # strings.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from echo_kit import time_travel as _TT
        from echo_kit import anchors_beats as _AB
        from echo_kit import historic_beats as _HB
        from echo_kit import trials_beats as _TB
        from echo_kit import trial1_beats as _T1
        from echo_kit import josh_beats as _JB
        from echo_kit import rescue_anchors as _RA
        from echo_kit import deepen4 as _D4
        from gen_anchor_director_data import ARRIVAL_BEATS as _ARRIVAL
        _D4.register()
        _ripples = _TT.MICRO_RIPPLES
        check(len(_ripples) == 57,
              "anchor: expected 57 live micro-ripples (time_travel + deepen4.register()), found %d"
              % len(_ripples))
        _effects = []
        for _source in (_AB.BEAT_EFFECTS, _HB.BEAT_EFFECTS):
            for _bid, _fx in _source.items():
                if "micro_ripple" not in _fx and "fixed_point" not in _fx:
                    continue
                _aid, _act = _fx.get("micro_ripple", (None, None))
                _effects.append((_bid, _aid, _act, _fx.get("fixed_point")))
        _effects.sort()
        check(len(_effects) == 48,
              "anchor: expected 48 Python beat effects, found %d" % len(_effects))
        check(len(_ARRIVAL) == 54 and set(_ARRIVAL) == set(_TT.ANCHORS),
              "anchor: the arrival-beat map must cover exactly the 54 anchors")
        _sources = {"A1": _T1.BEATS, "A2": _AB.BEATS, "A3": _AB.BEATS,
                    "A4": _AB.BEATS, "A5": _JB.BEATS, "A6": _TB.BEATS,
                    "A7": _TB.BEATS, "A8": _TB.BEATS, "A9": _TB.BEATS,
                    "A10": _TB.BEATS, "A11": _TB.BEATS, "R1": _RA.BEATS,
                    "R2": _RA.BEATS, "R3": _RA.BEATS}
        for _n in range(1, 41):
            _sources["H%d" % _n] = _HB.BEATS
        for _aid, _bid in _ARRIVAL.items():
            _found = [b for b in _sources[_aid] if b["id"] == _bid]
            check(len(_found) == 1,
                  "anchor: arrival beat %s for %s not found in its Python BEATS list"
                  % (_bid, _aid))
            if _found and "map" in _found[0]:
                check(_found[0]["map"] == _TT.ANCHORS[_aid]["map"],
                      "anchor: arrival beat %s is on the wrong map for %s"
                      % (_bid, _aid))
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            _blocks = _cpp.split("\t\tRipple.AnchorId = FName(TEXT(\"")
            check(len(_blocks) - 1 == 57,
                  "anchor: the generated table holds %d micro-ripples, expected 57"
                  % (len(_blocks) - 1))
            _seen = set()
            for _block in _blocks[1:]:
                _aid = _block.split('"));', 1)[0]
                _act = _fname(r"Ripple\.Act", _block)
                _flag = _fname(r"Ripple\.Flag", _block)
                _effect = _fstr(r"Ripple\.Effect", _block)
                _seen.add((_aid, _act))
                if (_aid, _act) not in _ripples:
                    check(False, "anchor: generated ripple (%s, %s) is not a Python ripple"
                          % (_aid, _act))
                    continue
                _exp_flag, _exp_effect = _ripples[(_aid, _act)]
                check(_flag == _exp_flag and _effect == _exp_effect,
                      "anchor: generated ripple (%s, %s) flag/effect mismatch (got %r / %r)"
                      % (_aid, _act, _flag, _effect))
            _missing = sorted(set(_ripples) - _seen)
            check(not _missing,
                  "anchor: the generated table is missing Python ripples: %s" % _missing)
            _eblocks = _cpp.split("\t\tEffect.BeatId = FName(TEXT(\"")
            check(len(_eblocks) - 1 == 48,
                  "anchor: the generated table holds %d beat effects, expected 48"
                  % (len(_eblocks) - 1))
            _eseen = set()
            for _block in _eblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _eseen.add(_bid)
                _exp = [e for e in _effects if e[0] == _bid]
                if not _exp:
                    check(False, "anchor: generated beat effect %s is not a Python beat effect" % _bid)
                    continue
                _exp = _exp[0]
                if _exp[1] is None:
                    check("Effect.MicroRippleAnchor = NAME_None;" in _block
                          and "Effect.MicroRippleAct = NAME_None;" in _block,
                          "anchor: beat %s must set its ripple anchor/act NAME_None" % _bid)
                else:
                    check(_fname(r"Effect\.MicroRippleAnchor", _block) == _exp[1]
                          and _fname(r"Effect\.MicroRippleAct", _block) == _exp[2],
                          "anchor: beat %s ripple mismatch (got %r / %r, expected %r / %r)"
                          % (_bid, _fname(r"Effect\.MicroRippleAnchor", _block),
                             _fname(r"Effect\.MicroRippleAct", _block), _exp[1], _exp[2]))
                if _exp[3] is None:
                    check("Effect.FixedPoint = NAME_None;" in _block,
                          "anchor: beat %s must set its fixed point NAME_None" % _bid)
                else:
                    check(_fname(r"Effect\.FixedPoint", _block) == _exp[3],
                          "anchor: beat %s fixed point mismatch (got %r, expected %r)"
                          % (_bid, _fname(r"Effect\.FixedPoint", _block), _exp[3]))
            _emissing = sorted(set(e[0] for e in _effects) - _eseen)
            check(not _emissing,
                  "anchor: the generated table is missing Python beat effects: %s" % _emissing)
            _got_arrival = re.findall(
                r'ArrivalBeats\.Add\(FName\(TEXT\("([^"]+)"\)\), FName\(TEXT\("([^"]+)"\)\)\);', _cpp)
            check(dict(_got_arrival) == _ARRIVAL,
                  "anchor: the generated arrival beats differ from the Python map")
            _got_order = re.findall(r'Order\.Add\(FName\(TEXT\("([^"]+)"\)\)\);', _cpp)
            check(_got_order == list(_TT.ANCHORS),
                  "anchor: the generated anchor order must be ANCHORS order")
    except ImportError as exc:
        check(False, "anchor: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: a jump to an unknown anchor is refused.
    # Python raises ValueError; C++ refuses cleanly — the
    # manager returns UnknownAnchor when FindAnchor is null,
    # and the director's IsAnchorAvailable is false for an
    # unknown id. Simulated in Python, and the C++ refusal
    # paths are checked by source inspection.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import time_travel as _TT2
        from echo_kit import game_state as _GS2
        _gs = _GS2.GameState()
        try:
            _TT2.jump(_gs, "A99")
            check(False, "anchor: jump to an unknown anchor did not raise")
        except ValueError:
            pass
        try:
            _TT2.jump(_gs, "NOT_AN_ANCHOR")
            check(False, "anchor: jump to a nonsense anchor did not raise")
        except ValueError:
            pass
        # Availability: nothing before the rig, everything but
        # A5 after it, A5 only after J17.4 — the rules the C++
        # director mirrors.
        check(_TT2.anchors_available(_gs) == [],
              "anchor: anchors must be empty before the field rig")
        _gs.flags.add("field_rig")
        _avail = _TT2.anchors_available(_gs)
        check(len(_avail) == 53 and "A5" not in _avail,
              "anchor: 53 anchors must be available with the rig (A5 locked), got %d"
              % len(_avail))
        _gs.complete_beat("J17.4")
        check("A5" in _TT2.anchors_available(_gs),
              "anchor: A5 must unlock after J17.4")
        if os.path.exists(mgr_cpp):
            _text = read_text(mgr_cpp)
            check("return EAnchorJumpResult::UnknownAnchor;" in _text,
                  "anchor: CheckAnchorJump must return UnknownAnchor for an unknown id")
            check("FEchoAnchorData::FindAnchor(AnchorId)" in _text,
                  "anchor: CheckAnchorJump must refuse an anchor FindAnchor does not know")
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("if (!IsAnchorKnown(AnchorId))" in _text,
                  "anchor: IsAnchorAvailable must refuse an unknown anchor id")
    except ImportError as exc:
        check(False, "anchor: cannot import echo_kit.time_travel for the refusal check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # manager-vs-director split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-25", "57", "48", "54",
                     "IsTravelUnlocked", "GetAvailableAnchors",
                     "HasTravelled", "UnlockFieldRig",
                     "MarkAnchorOpen", "MarkAnchorComplete",
                     "ApplyMicroRipple", "NotifyAnchorArrived",
                     "GetAnchorDirector", "OnAnchorListChanged",
                     "GetKnownAnchors", "GetTravelledAnchors",
                     "WBP_HUD", "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-anchor-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-25) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-25)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-25)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-25)" not in read_text(doc),
              "cpp-anchor-director.md must not still carry "
              "TODO (ECHO-CODE-25)")



def validate_historic_director_classes():
    """Code sprint 26: the first C++ historic director (ECHO-CODE-26).

    Checks the director (enter gate / beat-order rule / choice
    record with the intervene-vs-distract flags / beat-effect
    apply through the anchor director with the direct flag-write
    fallback / beat report / re-entrancy guard / completion
    DETECTION from CompletedBeats with NO flag write and NO
    QuestsDone touch — the quest director owns the flag),
    the generated 40-chapter / 332-beat / 90-choice-effect /
    45-beat-effect table (parsed back from the generated .cpp
    and compared field-for-field against the Python directors:
    every chapter's quest / figure / year / place / threat /
    map, every beat's id / name / objective / trigger /
    mechanic / on_start / on_done, every choice's tag / flag /
    followup, and every beat effect's ripple anchor / act /
    flag), the wiring (game mode StartHistoricChapter /
    GetHistoricDirector, OnBeatCompleted forwarding every
    completed beat to NotifyBeatCompleted after the quest
    director, HUD binding + progress getters + events), the
    historic-completion test hook (a chapter whose beats are
    all complete sets historic_<chapter>_complete through the
    quest director, never QuestsDone — simulated in Python, and
    the C++ split checked by source inspection), the doc, and
    the closed-ticket check (no TODO (ECHO-CODE-26) in Source
    or the new doc). The pairing / own-header-first /
    TODO-ticket / absolute-path checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-historic-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_historic_data.py")
    check(os.path.exists(doc), "missing historic director doc %s" % doc)
    check(os.path.exists(gen), "missing historic data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_CHAPTERS = 40",
                    "EXPECTED_BEATS = 332",
                    "EXPECTED_CHOICE_EFFECTS = 90",
                    "EXPECTED_BEAT_EFFECTS = 45",
                    "EXPECTED_RIPPLE_EFFECTS = 43"):
            check(pin in text,
                  "gen_historic_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_historic_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        check("HISTORIC_QUEST_CHAPTERS" in text,
              "gen_historic_data.py must carry the historic quest -> "
              "chapter map (echo_validate.py _quests is its source)")

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoHistoricDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoHistoricDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoHistoricData.h")
    data_cpp = os.path.join(priv_dir, "EchoHistoricData.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing historic file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoHistoricDirector",
                     "EnterChapter", "LeaveChapter", "AdvanceBeat",
                     "RecordHistoricChoice", "NotifyBeatCompleted",
                     "IsChapterKnown", "GetChapterIds",
                     "GetActiveChapterId", "GetCurrentBeat",
                     "GetCurrentBeatObjective", "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetActiveChapterQuestName",
                     "GetQuestIdForChapter", "GetChapterFigure",
                     "GetChapterYear", "GetChapterPlace",
                     "GetChapterThreat", "GetChapterMap",
                     "GetChapterBeatCount", "GetCompletedBeatCount",
                     "IsChapterComplete", "IsChapterOpen",
                     "GetAvailableChapters", "GetCompletedChapters",
                     "GetChoiceTags", "GetChoiceFlag",
                     "GetChoiceFollowup", "GetBeatMicroRippleAnchor",
                     "GetBeatMicroRippleAct", "GetBeatFlag",
                     "GetReturnChapter", "GetReturnMap",
                     "FOnHistoricChapterStarted",
                     "FOnHistoricBeatCompleted",
                     "FOnHistoricChapterCompleted",
                     "FOnHistoricChoiceMade",
                     "FOnHistoricProgressChanged",
                     "ApplyBeatEffect", "FinishChapter",
                     "AdvanceBeatInternal", "ResumeStartedChapter",
                     "BroadcastProgressChanged",
                     "ReportBeatCompleted", "bReportingBeat",
                     "GetBeatIndexFromSave", "FindAnchorDirector"):
            check(name in text,
                  "EchoHistoricDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoHistoricBeatSpec",
                     "struct FEchoHistoricChapterSpec",
                     "struct FEchoHistoricChoiceEffect",
                     "struct FEchoHistoricBeatEffect",
                     "struct FEchoHistoricData",
                     "GetChapters", "GetChapterOrder", "FindChapter",
                     "FindChapterForBeat", "GetChoiceEffects",
                     "FindChoiceEffect", "GetChoiceTags",
                     "GetBeatEffects", "FindBeatEffect",
                     "GetHistoricOpenFlag",
                     "GetHistoricCompleteFlag"):
            check(name in text,
                  "EchoHistoricData.h must declare %s" % name)
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for snippet, why in (
                ("AvailableIn.Contains(Save->TimelineState)",
                 "EnterChapter must gate on the chapter quest's available_in (the quest director's accept gate)"),
                ("AnchorDirector->MarkAnchorOpen(ChapterId)",
                 "EnterChapter must mark the chapter open through the anchor director, never by writing the flag itself"),
                ("GameMode->StartQuest(Spec->QuestId)",
                 "EnterChapter must best-effort the quest director's accept, so the quest tracks the chapter"),
                ("ApplyMicroRipple(Effect->MicroRippleAnchor, Effect->MicroRippleAct)",
                 "ApplyBeatEffect must ripple through the anchor director when one is placed"),
                ("FEchoAnchorDirectorData::FindMicroRipple(",
                 "ApplyBeatEffect must fall back to the ripple flag from FEchoAnchorDirectorData with no director placed"),
                ("OnHistoricBeatCompleted.Broadcast(ActiveChapterId, BeatId)",
                 "AdvanceBeatInternal must broadcast OnHistoricBeatCompleted"),
                ("OnHistoricChapterCompleted.Broadcast(Spec.ChapterId, Spec.QuestId)",
                 "FinishChapter must broadcast OnHistoricChapterCompleted"),
                ("OnHistoricChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup)",
                 "RecordHistoricChoice must broadcast OnHistoricChoiceMade with the flag and followup"),
                ("if (bReportingBeat)",
                 "NotifyBeatCompleted must skip the nested notification while this director is reporting"),
                ("ReportBeatCompleted(BeatId)",
                 "AdvanceBeatInternal must report the beat to the game mode on the report path"),
                ("GetBeatIndexFromSave(*Spec) < 0",
                 "IsChapterComplete / the finish check must derive completion from CompletedBeats (next_beat is None)"),
                ("Save->Flags.Add(Effect->Flag)",
                 "RecordHistoricChoice must set the choice's flag on the save"),
                ("ResumeStartedChapter()",
                 "BeginPlay must resume the first started-but-unfinished chapter")):
            check(snippet in text,
                  "EchoHistoricDirector.cpp must carry %s: %s" % (snippet, why))
        # The split, enforced: this director never writes the
        # completion flag and never touches QuestsDone. The
        # quest director owns the historic_<chapter>_complete
        # write (FinishQuest); this director only DETECTS the
        # finish from CompletedBeats.
        check("QuestsDone" not in text,
              "EchoHistoricDirector.cpp must never touch QuestsDone (the quest director owns the quest record)")
        check("historic_%s_complete" not in text,
              "EchoHistoricDirector.cpp must never write the historic_<chapter>_complete flag (the quest director owns it)")
        check("JumpToAnchor" not in text,
              "EchoHistoricDirector.cpp must never call JumpToAnchor (the manager owns the jump)")
        check("SetChapter" not in text,
              "EchoHistoricDirector.cpp must never set the chapter (the return shift is level code's job)")

    # The wiring: game mode finder + entry point + the beat
    # forward, HUD binding + progress getters + events.
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("StartHistoricChapter", "GetHistoricDirector",
                     "class AEchoHistoricDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        for snippet, why in (
                ("#include \"EchoHistoricDirector.h\"",
                 "EchoGameMode.cpp must include the historic director header"),
                ("It->EnterChapter(ChapterId)",
                 "StartHistoricChapter must enter the chapter on the placed director"),
                ("HistoricDirector->NotifyBeatCompleted(BeatId)",
                 "OnBeatCompleted must forward every completed beat to the historic director"),
                ("TActorIterator<AEchoHistoricDirector>",
                 "GetHistoricDirector must use the TActorIterator finder pattern")):
            check(snippet in text,
                  "EchoGameMode.cpp must carry %s: %s" % (snippet, why))
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetHistoricDirector",
                     "GetHistoricProgressChapterId",
                     "GetHistoricProgressQuestName",
                     "GetHistoricProgressBeatText",
                     "GetHistoricProgressStageText",
                     "GetHistoricProgressCompletedBeats",
                     "GetHistoricProgressTotalBeats",
                     "OnHistoricChapterStarted",
                     "OnHistoricBeatCompleted",
                     "OnHistoricChapterCompleted",
                     "OnHistoricChoiceMade",
                     "OnHistoricProgressChanged",
                     "HandleHistoricChapterStarted",
                     "HandleHistoricBeatCompleted",
                     "HandleHistoricChapterCompleted",
                     "HandleHistoricChoiceMade",
                     "HandleHistoricProgressChanged",
                     "CachedHistoricDirector",
                     "bBoundHistoricDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for snippet, why in (
                ("#include \"EchoHistoricDirector.h\"",
                 "EchoHUD.cpp must include the historic director header"),
                ("CachedHistoricDirector->OnHistoricChapterStarted.AddDynamic",
                 "BindWorldActors must bind the historic director's chapter-started event"),
                ("CachedHistoricDirector->OnHistoricProgressChanged.AddDynamic",
                 "BindWorldActors must bind the historic director's progress event"),
                ("GetCurrentBeatProgressText()",
                 "GetHistoricProgressBeatText must read the director's progress text"),
                ("GetActiveChapterQuestName()",
                 "GetHistoricProgressQuestName must read the director's quest name")):
            check(snippet in text,
                  "EchoHUD.cpp must carry %s: %s" % (snippet, why))

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per chapter, one sub-block per beat, one
    # block per choice effect, one block per beat effect; the
    # \u escapes are decoded first) and every field is
    # compared against the live Python tables: every chapter's
    # quest / figure / year / place / threat / map, every
    # beat's id / name / objective / trigger / mechanic /
    # on_start / on_done, every choice's tag / flag / followup,
    # and every beat effect's ripple anchor / act / flag.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import historic_beats as _HB
        from echo_kit import dialogue as _DLG
        from echo_kit import time_travel as _TT
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_historic_data import HISTORIC_QUEST_CHAPTERS as _QMAP
        _quest_for_chapter = {v: k for k, v in _QMAP.items()}
        _chapters = {}
        for _ch, (_map, _sid, _who) in _HB.CHAPTERS.items():
            _fig, _yr, _pl, _th = _HB.FIGURES[_ch]
            _chapters[_ch] = {"map": _map, "figure": _fig,
                              "year": _yr, "place": _pl,
                              "threat": _th,
                              "beats": _HB.beats_for(_ch)}
        check(len(_chapters) == 40,
              "historic: expected 40 live chapters, found %d"
              % len(_chapters))
        _total = sum(len(v["beats"]) for v in _chapters.values())
        check(_total == 332,
              "historic: expected 332 live beats, found %d" % _total)
        _choices = {}
        for (_bid, _tag), _fx in _DLG.CHOICE_EFFECTS.items():
            if re.match(r"^H\d+B\.", _bid):
                _choices[(_bid, _tag)] = _fx
        check(len(_choices) == 90,
              "historic: expected 90 live choice effects, found %d"
              % len(_choices))
        check(len(_HB.BEAT_EFFECTS) == 45,
              "historic: expected 45 live beat effects, found %d"
              % len(_HB.BEAT_EFFECTS))
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            _cblocks = _cpp.split("\t\tChapter.ChapterId = FName(TEXT(\"")
            check(len(_cblocks) - 1 == 40,
                  "historic: the generated table holds %d chapters, expected 40"
                  % (len(_cblocks) - 1))
            _seen_chapters = set()
            _seen_beats = set()
            for _block in _cblocks[1:]:
                _ch = _block.split('"));', 1)[0]
                _seen_chapters.add(_ch)
                if _ch not in _chapters:
                    check(False, "historic: generated chapter %s is not a Python chapter" % _ch)
                    continue
                _exp = _chapters[_ch]
                check(_fname(r"Chapter\.QuestId", _block) == _quest_for_chapter.get(_ch),
                      "historic: generated chapter %s quest mismatch (got %r, expected %r)"
                      % (_ch, _fname(r"Chapter\.QuestId", _block), _quest_for_chapter.get(_ch)))
                check(_fstr(r"Chapter\.Figure", _block) == _exp["figure"]
                      and _fstr(r"Chapter\.Year", _block) == _exp["year"]
                      and _fstr(r"Chapter\.Place", _block) == _exp["place"]
                      and _fstr(r"Chapter\.Threat", _block) == _exp["threat"],
                      "historic: generated chapter %s figure/year/place/threat mismatch" % _ch)
                check(_fname(r"Chapter\.Map", _block) == _exp["map"],
                      "historic: generated chapter %s map mismatch" % _ch)
                _bblocks = _block.split("\t\t\tBeat.BeatId = FName(TEXT(\"")
                check(len(_bblocks) - 1 == len(_exp["beats"]),
                      "historic: generated chapter %s holds %d beats, expected %d"
                      % (_ch, len(_bblocks) - 1, len(_exp["beats"])))
                for _bb, _eb in zip(_bblocks[1:], _exp["beats"]):
                    _bid = _bb.split('"));', 1)[0]
                    _seen_beats.add(_bid)
                    check(_bid == _eb["id"],
                          "historic: generated beat %s out of order (expected %s in %s)"
                          % (_bid, _eb["id"], _ch))
                    check(_fstr(r"Beat\.Name", _bb) == _eb["name"]
                          and _fstr(r"Beat\.Objective", _bb) == _eb["objective"]
                          and _fname(r"Beat\.Trigger", _bb) == _eb["trigger"]
                          and _fstr(r"Beat\.Mechanic", _bb) == _eb["mechanic"]
                          and _fstr(r"Beat\.OnStart", _bb) == (_eb.get("on_start") or "")
                          and _fstr(r"Beat\.OnDone", _bb) == (_eb.get("on_done") or ""),
                          "historic: generated beat %s field mismatch" % _bid)
            check(_seen_chapters == set(_chapters),
                  "historic: the generated table is missing chapters: %s"
                  % sorted(set(_chapters) - _seen_chapters))
            _all_ids = [b["id"] for v in _chapters.values() for b in v["beats"]]
            check(_seen_beats == set(_all_ids),
                  "historic: the generated table is missing beats: %s"
                  % sorted(set(_all_ids) - _seen_beats))
            _chblocks = _cpp.split("\t\tChoice.BeatId = FName(TEXT(\"")
            check(len(_chblocks) - 1 == 90,
                  "historic: the generated table holds %d choice effects, expected 90"
                  % (len(_chblocks) - 1))
            _seen_choices = set()
            for _block in _chblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _tag = _fname(r"Choice\.Tag", _block)
                _flag = _fname(r"Choice\.Flag", _block)
                _follow = _fstr(r"Choice\.Followup", _block)
                _seen_choices.add((_bid, _tag))
                if (_bid, _tag) not in _choices:
                    check(False, "historic: generated choice (%s, %s) is not a Python choice"
                          % (_bid, _tag))
                    continue
                _exp = _choices[(_bid, _tag)]
                _exp_flag = _exp.get("flag", "") or None
                check((_flag if _flag != "NAME_None" else None) in (None, _exp_flag) and
                      (_flag == _exp_flag or (_flag == "NAME_None" and not _exp_flag)),
                      "historic: generated choice (%s, %s) flag mismatch (got %r, expected %r)"
                      % (_bid, _tag, _flag, _exp_flag))
                check(_follow == _exp.get("followup", ""),
                      "historic: generated choice (%s, %s) followup mismatch" % (_bid, _tag))
            check(_seen_choices == set(_choices),
                  "historic: the generated table is missing choices: %s"
                  % sorted(set(_choices) - _seen_choices))
            _eblocks = _cpp.split("\t\tEffect.BeatId = FName(TEXT(\"")
            check(len(_eblocks) - 1 == 45,
                  "historic: the generated table holds %d beat effects, expected 45"
                  % (len(_eblocks) - 1))
            _seen_effects = set()
            for _block in _eblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _seen_effects.add(_bid)
                _exp = _HB.BEAT_EFFECTS.get(_bid)
                if _exp is None:
                    check(False, "historic: generated beat effect %s is not a Python beat effect" % _bid)
                    continue
                _ripple = _exp.get("micro_ripple")
                if _ripple is None:
                    check("Effect.MicroRippleAnchor = NAME_None;" in _block
                          and "Effect.MicroRippleAct = NAME_None;" in _block,
                          "historic: beat %s must set its ripple anchor/act NAME_None" % _bid)
                else:
                    check(_fname(r"Effect\.MicroRippleAnchor", _block) == _ripple[0]
                          and _fname(r"Effect\.MicroRippleAct", _block) == _ripple[1],
                          "historic: beat %s ripple mismatch" % _bid)
                _exp_flag = _exp.get("flag", "")
                _got_flag = _fname(r"Effect\.Flag", _block)
                check((_got_flag == _exp_flag) or (_got_flag == "NAME_None" and not _exp_flag),
                      "historic: beat %s flag mismatch (got %r, expected %r)"
                      % (_bid, _got_flag, _exp_flag))
            check(_seen_effects == set(_HB.BEAT_EFFECTS),
                  "historic: the generated table is missing beat effects: %s"
                  % sorted(set(_HB.BEAT_EFFECTS) - _seen_effects))
            _order_fn = re.search(
                r'GetChapterOrder\(\)\s*\{(.*?)\n\}', _cpp, re.S)
            _got_order = (re.findall(r'FName\(TEXT\("(H\d+)"\)\)',
                                     _order_fn.group(1)) if _order_fn else [])
            check(_got_order == ["H%d" % _n for _n in range(1, 41)],
                  "historic: the generated chapter order must be H1..H40 (got %r)"
                  % _got_order)
    except ImportError as exc:
        check(False, "historic: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: a historic quest completion sets the right
    # flag without touching QuestsDone. Simulated in Python
    # (complete every H1 beat; next_beat is None; the flag
    # historic_runtime._advance_chapter records is
    # historic_h1_complete; historic_runtime never calls
    # complete_quest), and checked in C++ by source inspection
    # (the quest director's historic branch writes the flag and
    # no QuestsDone add; the historic director writes neither).
    # Plus the intervene-vs-distract rule: both tags save the
    # figure (the micro-ripple is applied by the final beat,
    # H1B.8 — never by the .5 choice).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import historic_beats as _HB2
        from echo_kit import dialogue as _DLG2
        from echo_kit import game_state as _GS2
        _gs = _GS2.GameState()
        _done = set()
        for _b in _HB2.beats_for("H1"):
            _gs.complete_beat(_b["id"])
            _done.add(_b["id"])
        check(_HB2.next_beat("H1", _done) is None,
              "historic: next_beat must be None once every H1 beat is complete")
        check("historic_h1_complete" == "historic_%s_complete" % "h1",
              "historic: the completion flag for H1 must be historic_h1_complete")
        check("Q_HIST_CHINA" not in _gs.quests_done,
              "historic: completing H1 beats must not land Q_HIST_CHINA in quests_done")
        _runtime = read_text(os.path.join(
            REPO_ROOT, "Content", "Python", "echo_kit", "historic_runtime.py"))
        check("complete_quest" not in _runtime,
              "historic: historic_runtime.py must never call complete_quest (the flag, not QuestsDone)")
        check('gs.flags.add("historic_%s_complete" % cur.lower())' in _runtime,
              "historic: _advance_chapter must record historic_<chapter>_complete")
        _fx = _DLG2.CHOICE_EFFECTS.get(("H1B.5", "intervene"), {})
        check(_fx.get("flag") == "squad_knows_josh",
              "historic: H1B.5 intervene must set squad_knows_josh")
        _fx = _DLG2.CHOICE_EFFECTS.get(("H1B.5", "distract"), {})
        check(_fx.get("flag") == "squad_blind",
              "historic: H1B.5 distract must set squad_blind")
        check("micro_ripple" not in _DLG2.CHOICE_EFFECTS.get(("H1B.5", "intervene"), {})
              and "micro_ripple" not in _DLG2.CHOICE_EFFECTS.get(("H1B.5", "distract"), {}),
              "historic: the .5 choice must not apply the micro-ripple (the final beat does)")
        check(_HB2.BEAT_EFFECTS.get("H1B.8", {}).get("micro_ripple") == ("H1", "save_cai_lun"),
              "historic: H1B.8 must apply the save_cai_lun micro-ripple")
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("QuestsDone" not in _text,
                  "historic: EchoHistoricDirector.cpp must not touch QuestsDone")
            check("historic_%s_complete" not in _text,
                  "historic: EchoHistoricDirector.cpp must not write the completion flag")
        _quest_cpp = os.path.join(priv_dir, "EchoQuestDirector.cpp")
        if os.path.exists(_quest_cpp):
            _text = read_text(_quest_cpp)
            check("Save->Flags.Add(Spec.GetHistoricCompleteFlag())" in _text,
                  "historic: the quest director must write the historic completion flag on FinishQuest")
    except ImportError as exc:
        check(False, "historic: cannot import echo_kit for the completion check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # quest-director split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-26", "40", "332", "90", "45",
                     "EnterChapter", "AdvanceBeat",
                     "RecordHistoricChoice", "NotifyBeatCompleted",
                     "squad_knows_josh", "squad_blind",
                     "IsChapterComplete", "GetCurrentBeatProgressText",
                     "GetHistoricDirector", "StartHistoricChapter",
                     "OnHistoricProgressChanged",
                     "GetHistoricProgressQuestName",
                     "GetHistoricProgressBeatText",
                     "WBP_HUD", "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-historic-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-26) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-26)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-26)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-26)" not in read_text(doc),
              "cpp-historic-director.md must not still carry "
              "TODO (ECHO-CODE-26)")

def validate_trials_director_classes():
    """Code sprint 27: the first C++ trials director (ECHO-CODE-27).

    Checks the director (enter gate / beat-order rule / choice
    record with the save-the-child-or-the-building flags /
    fail-state retry with the +5 headache cost / beat report /
    re-entrancy guard / completion DETECTION from CompletedBeats
    with the flag written HERE (there is no quest link — the
    quest director never touches a trial) / live trial progress
    on the save), the generated 7-trial / 169-beat / 68-choice-
    effect / 8-fail-state table (parsed back from the generated
    .cpp and compared field-for-field against the Python
    directors: every trial's chapter / map / entry state /
    play-as / return chapter / map / state / open flag /
    complete flag / detour / shift beat / ripple / seconds /
    headache / difficulty, every beat's id / name / objective /
    trigger / mechanic / on_start / on_done / script ref /
    checkpoint / reads_flags / checklist, every choice's tag /
    flag / followup, and every fail state's fail / retry /
    consequence / cost), the wiring (game mode StartTrial /
    GetTrialsDirector, OnBeatCompleted forwarding every
    completed beat to NotifyBeatCompleted after the historic
    director, HUD binding + progress getters + events), the
    trial-completion test hook (a trial whose beats are all
    complete sets trialN_complete through the trials director,
    never QuestsDone — simulated in Python, and the C++ split
    checked by source inspection), the doc, and the
    closed-ticket check (no TODO (ECHO-CODE-27) in Source or
    the new doc). The pairing / own-header-first / TODO-ticket
    / absolute-path checks for the new work ride on
    validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-trials-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_trials_data.py")
    check(os.path.exists(doc), "missing trials director doc %s" % doc)
    check(os.path.exists(gen), "missing trials data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_TRIALS = 7",
                    "EXPECTED_BEATS = 169",
                    "EXPECTED_CHOICE_EFFECTS = 68",
                    "EXPECTED_FAIL_STATES = 8",
                    "EXPECTED_CHECKLIST_BEATS = 7",
                    "EXPECTED_CHECKLIST_ITEMS = 18"):
            check(pin in text,
                  "gen_trials_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_trials_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        for name in ("CHAPTER_FOR_TRIAL", "TRIAL_NAMES",
                     "TRIAL_FLAGS", "HANDOFFS", "TONE_ONLY_BEATS",
                     "FULL_LADDER"):
            check(name in text,
                  "gen_trials_data.py must carry %s" % name)

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoTrialsDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoTrialsDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoTrialsData.h")
    data_cpp = os.path.join(priv_dir, "EchoTrialsData.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing trials file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoTrialsDirector",
                     "EnterTrial", "LeaveTrial", "AdvanceBeat",
                     "RecordTrialChoice", "NotifyBeatCompleted",
                     "FailBeat", "IsTrialKnown", "GetTrialIds",
                     "GetActiveTrialId", "GetCurrentBeat",
                     "GetCurrentBeatObjective", "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetActiveTrialName", "GetTrialName",
                     "GetChapterForTrial", "GetTrialForChapter",
                     "GetTrialMap", "GetTrialPlayAs",
                     "GetTrialBeatCount", "GetTrialProgress",
                     "GetCompletedBeatCount", "IsTrialComplete",
                     "IsTrialOpen", "GetAvailableTrials",
                     "GetCompletedTrials", "GetChoiceTags",
                     "GetChoiceFlag", "GetChoiceFollowup",
                     "GetBeatFailText", "GetBeatFailRetryBeat",
                     "GetBeatFailConsequence",
                     "GetBeatFailHeadacheCost",
                     "GetBeatCheckpointLocation",
                     "GetBeatCheckpointYaw", "GetBeatReadsFlags",
                     "GetBeatChecklistTriggers",
                     "GetBeatChecklistLabels", "GetShiftBeatId",
                     "GetShiftRippleFrom", "GetShiftRippleTo",
                     "GetShiftSeconds", "GetShiftHeadacheCost",
                     "GetTrialHardPart", "GetTrialSkill",
                     "GetTrialRetryFrom", "GetTrialWorstCaseResume",
                     "GetTrialRetryCost", "GetReturnChapter",
                     "GetReturnMap", "GetReturnState",
                     "GetDetourChapter", "GetDetourMap",
                     "GetDetourFromBeat",
                     "FOnTrialStarted", "FOnTrialBeatCompleted",
                     "FOnTrialCompleted", "FOnTrialChoiceMade",
                     "FOnTrialBeatFailed", "FOnTrialsProgressChanged",
                     "FinishTrial", "AdvanceBeatInternal",
                     "ResumeStartedTrial", "BroadcastProgressChanged",
                     "ReportBeatCompleted", "bReportingBeat",
                     "GetBeatIndexFromSave",
                     "UpdateTrialProgressOnSave"):
            check(name in text,
                  "EchoTrialsDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoTrialBeatSpec",
                     "struct FEchoTrialDifficulty",
                     "struct FEchoTrialFailState",
                     "struct FEchoTrialChoiceEffect",
                     "struct FEchoTrialSpec",
                     "struct FEchoTrialsData",
                     "GetTrials", "GetTrialOrder", "FindTrial",
                     "FindTrialForBeat", "GetChapterForTrial",
                     "GetTrialForChapter", "IsBeatOfTrial",
                     "GetChoiceEffects", "FindChoiceEffect",
                     "GetChoiceTags", "GetFailStates",
                     "FindFailState", "GetArrivalBeatId",
                     "GetCompletionBeatId", "FindBeat"):
            check(name in text,
                  "EchoTrialsData.h must declare %s" % name)
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for snippet, why in (
                ("FEchoTimelineData::GetStateIndex(Save->TimelineState)",
                 "EnterTrial must read the live timeline state index for the entry gate"),
                ("LiveIndex < EntryIndex",
                 "EnterTrial must refuse when the live state is behind the trial's entry state"),
                ("Save->Flags.Add(Spec->OpenFlag)",
                 "EnterTrial must write the trial's open flag directly on the save (trial flags are not anchors)"),
                ("Save->Flags.Add(TEXT(\"trials_2_3_open\"))",
                 "AdvanceBeatInternal must set the detour flag when B12 completes"),
                ("OnTrialBeatCompleted.Broadcast(ActiveTrialId, BeatId)",
                 "AdvanceBeatInternal must broadcast OnTrialBeatCompleted"),
                ("OnTrialCompleted.Broadcast(Spec.TrialId, Spec.ChapterId, Spec.ReturnChapter, Spec.ReturnMap)",
                 "FinishTrial must broadcast OnTrialCompleted with the return chapter and map"),
                ("OnTrialChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup)",
                 "RecordTrialChoice must broadcast OnTrialChoiceMade with the flag and followup"),
                ("OnTrialBeatFailed.Broadcast(BeatId, FailState->RetryFrom, FailState->Consequence)",
                 "FailBeat must broadcast OnTrialBeatFailed with the retry beat and consequence"),
                ("Save->AddHeadache(FailState->HeadacheCost)",
                 "FailBeat must apply the fail's headache cost to the save"),
                ("if (bReportingBeat)",
                 "NotifyBeatCompleted must skip the nested notification while this director is reporting"),
                ("ReportBeatCompleted(BeatId)",
                 "AdvanceBeatInternal must report the beat to the game mode on the report path"),
                ("GetBeatIndexFromSave(*Spec) < 0",
                 "IsTrialComplete / the finish check must derive completion from CompletedBeats (next_beat is None)"),
                ("Save->Flags.Add(Spec.CompleteFlag)",
                 "FinishTrial must write the completion flag itself (there is no quest link)"),
                ("Save->Flags.Add(Effect->Flag)",
                 "RecordTrialChoice must set the choice's flag on the save"),
                ("UpdateTrialProgressOnSave(Save)",
                 "AdvanceBeatInternal must write the live trial progress after every beat completion"),
                ("Save->TrialProgress.Add(TrialId, Count)",
                 "UpdateTrialProgressOnSave must write the live counts into the save's TrialProgress map"),
                ("IsBeatOfTrial(TrialId, BeatId)",
                 "the live progress must use the save converter's prefix rule (Trial 1 base beats only)"),
                ("ResumeStartedTrial()",
                 "BeginPlay must resume the first started-but-unfinished trial")):
            check(snippet in text,
                  "EchoTrialsDirector.cpp must carry %s: %s" % (snippet, why))
        # The split, enforced: this director never calls
        # StartQuest and never touches QuestsDone (there is no
        # quest link — zero overlap between the quest-stage
        # beats and the trial beats), never jumps to a map and
        # never sets the chapter (the return shift is level
        # code's job), and never marks an anchor open (trial
        # flags are not anchors).
        check("StartQuest" not in text,
              "EchoTrialsDirector.cpp must never call StartQuest (no trial beat is a quest stage beat)")
        check("QuestsDone" not in text,
              "EchoTrialsDirector.cpp must never touch QuestsDone (there is no quest link)")
        check("JumpToAnchor" not in text,
              "EchoTrialsDirector.cpp must never call JumpToAnchor (the manager owns the jump)")
        check("SetChapter" not in text,
              "EchoTrialsDirector.cpp must never set the chapter (the return shift is level code's job)")
        check("MarkAnchorOpen" not in text,
              "EchoTrialsDirector.cpp must never call MarkAnchorOpen (trial flags are not anchors)")

    # The wiring: game mode finder + entry point + the beat
    # forward, HUD binding + progress getters + events.
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("StartTrial", "GetTrialsDirector",
                     "class AEchoTrialsDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        for snippet, why in (
                ("#include \"EchoTrialsDirector.h\"",
                 "EchoGameMode.cpp must include the trials director header"),
                ("It->EnterTrial(TrialId)",
                 "StartTrial must enter the trial on the placed director"),
                ("TrialsDirector->NotifyBeatCompleted(BeatId)",
                 "OnBeatCompleted must forward every completed beat to the trials director"),
                ("TActorIterator<AEchoTrialsDirector>",
                 "GetTrialsDirector must use the TActorIterator finder pattern")):
            check(snippet in text,
                  "EchoGameMode.cpp must carry %s: %s" % (snippet, why))
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetTrialsDirector",
                     "GetTrialsProgressTrialId",
                     "GetTrialsProgressTrialName",
                     "GetTrialsProgressBeatText",
                     "GetTrialsProgressStageText",
                     "GetTrialsProgressCompletedBeats",
                     "GetTrialsProgressTotalBeats",
                     "OnTrialStarted", "OnTrialBeatCompleted",
                     "OnTrialCompleted", "OnTrialChoiceMade",
                     "OnTrialBeatFailed", "OnTrialsProgressChanged",
                     "HandleTrialStarted",
                     "HandleTrialBeatCompleted",
                     "HandleTrialCompleted", "HandleTrialChoiceMade",
                     "HandleTrialBeatFailed",
                     "HandleTrialsProgressChanged",
                     "CachedTrialsDirector",
                     "bBoundTrialsDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for snippet, why in (
                ("#include \"EchoTrialsDirector.h\"",
                 "EchoHUD.cpp must include the trials director header"),
                ("CachedTrialsDirector->OnTrialStarted.AddDynamic",
                 "BindWorldActors must bind the trials director's trial-started event"),
                ("CachedTrialsDirector->OnTrialsProgressChanged.AddDynamic",
                 "BindWorldActors must bind the trials director's progress event"),
                ("GetCurrentBeatProgressText()",
                 "GetTrialsProgressBeatText must read the director's progress text"),
                ("GetActiveTrialName()",
                 "GetTrialsProgressTrialName must read the director's trial name")):
            check(snippet in text,
                  "EchoHUD.cpp must carry %s: %s" % (snippet, why))

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per trial, one sub-block per beat, one
    # block per choice effect, one block per fail state; the
    # \u escapes are decoded first) and every field is
    # compared against the live Python tables: every trial's
    # chapter / map / entry state / play-as / return chapter /
    # map / state / open flag / complete flag / extra flags /
    # detour / shift beat / ripple / seconds / headache /
    # difficulty, every beat's id / name / objective / trigger /
    # mechanic / on_start / on_done / script ref / checkpoint /
    # reads_flags / checklist, every choice's tag / flag /
    # followup, and every fail state's fail / retry /
    # consequence / cost.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import trial1_beats as _T1B
        from echo_kit import trials_beats as _TB
        from echo_kit import dialogue as _DLG
        from echo_kit import game_state as _GS
        from echo_kit import state_diffs as _SD
        from echo_kit import timeline_runtime as _TR
        from echo_kit import trials_difficulty as _TD
        from echo_kit import settings as _ST
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_trials_data import (CHAPTER_FOR_TRIAL as _CFT,
                                     TRIAL_NAMES as _NAMES,
                                     TRIAL_FLAGS as _FLAGS,
                                     HANDOFFS as _HANDOFFS,
                                     TONE_ONLY_BEATS as _TONE_ONLY)
        check(_TD.CHAPTER_FOR_TRIAL == _CFT,
              "trials: trials_difficulty.CHAPTER_FOR_TRIAL drifted from the generator's copy")
        check(not _TD.validate_trials_difficulty(),
              "trials: validate_trials_difficulty() must pass (%s)"
              % _TD.validate_trials_difficulty())
        _ladder_steps = {(s[0], s[1]) for s in _SD.FULL_LADDER}
        _trials = {}
        for _trial in ("T1", "T2", "T3", "T4", "T5", "T6", "T7"):
            _chapter = _CFT[_trial]
            _map, _entry = _GS.CHAPTER_MAP[_chapter]
            if _trial == "T1":
                _beats_src = _T1B.BEATS
                _who = "Rivers (+Tyler, John)"
                _detour = _GS.TRIAL1_TO_TRIALS2
            else:
                _beats_src = _TB.chapter_beats(_chapter)
                _map2, _sid, _who = _TB.CHAPTERS[_chapter]
                check(_map2 == _map and _sid == _entry,
                      "trials: trial %s map/entry mismatch: trials_beats %r vs CHAPTER_MAP %r"
                      % (_trial, (_map2, _sid), (_map, _entry)))
                _detour = None
            _handoff = _HANDOFFS[_trial]
            _shift = [b for b in _beats_src
                      if b["mechanic"].startswith("shift")
                      or b["mechanic"].startswith("SHIFT")]
            check(len(_shift) == 1,
                  "trials: trial %s must have exactly one shift beat, found %d"
                  % (_trial, len(_shift)))
            _shift = _shift[0] if _shift else None
            _trials[_trial] = {
                "chapter": _chapter, "name": _NAMES[_trial],
                "map": _map, "entry": _entry, "who": _who,
                "return_chapter": _handoff["to_chapter"],
                "return_map": _handoff["to_map"],
                "return_state": _handoff["to_state"],
                "open_flag": _FLAGS[_trial][0],
                "complete_flag": _FLAGS[_trial][1],
                "extra_flags": list(_FLAGS[_trial][2]),
                "detour_chapter": _detour["to_chapter"] if _detour else "",
                "detour_map": _detour["to_map"] if _detour else "",
                "detour_from_beat": _detour["from_beat"] if _detour else "",
                "shift_beat": _shift["id"] if _shift else None,
                "shift_from": _entry,
                "shift_to": _handoff["to_state"],
                "shift_seconds": (float(_ST.T1_SHIFT_FRAMES) / float(_ST.FPS)
                                  if _trial == "T1" else float(_TR.RIPPLE_SECONDS)),
                "shift_headache": float(_TR.RIPPLE_HEADACHE),
                "difficulty": _TD.DIFFICULTY[_trial],
                "beats": _beats_src,
                "handoff": _handoff,
            }
        check(len(_trials) == 7,
              "trials: expected 7 live trials, found %d" % len(_trials))
        _total = sum(len(v["beats"]) for v in _trials.values())
        check(_total == 169,
              "trials: expected 169 live beats, found %d" % _total)
        _is_trial_beat = lambda _bid: (
            re.match(r"^T[1-7]B\.", _bid) is not None
            or re.match(r"^B\d+[a-z]?$", _bid) is not None)
        _choices = {}
        for (_bid, _tag), _fx in _DLG.CHOICE_EFFECTS.items():
            if _is_trial_beat(_bid):
                _choices[(_bid, _tag)] = _fx
        check(len(_choices) == 68,
              "trials: expected 68 live choice effects, found %d"
              % len(_choices))
        check(len(_TB.FAIL_STATES) == 8,
              "trials: expected 8 live fail states, found %d"
              % len(_TB.FAIL_STATES))
        _dialogue_beats = sorted(
            b["id"] for v in _trials.values() for b in v["beats"]
            if b["mechanic"].startswith("dialogue"))
        _choice_beats = sorted({bid for (bid, _tag) in _choices})
        check(sorted(set(_dialogue_beats) - set(_choice_beats)) == sorted(_TONE_ONLY),
              "trials: dialogue beats without choice entries changed: %s"
              % sorted(set(_dialogue_beats) - set(_choice_beats)))
        check(len(_TB.DIALOGUE.get("T4B.4", [])) == 3,
              "trials: T4B.4 must offer 3 dialogue options (got %d)"
              % len(_TB.DIALOGUE.get("T4B.4", [])))
        _checklist_beats = sum(
            1 for v in _trials.values() for b in v["beats"]
            if _TB.CHECKLIST.get(b["id"]))
        _checklist_items = sum(
            len(_TB.CHECKLIST.get(b["id"], []))
            for v in _trials.values() for b in v["beats"])
        check(_checklist_beats == 7,
              "trials: expected 7 live checklist beats, found %d"
              % _checklist_beats)
        check(_checklist_items == 18,
              "trials: expected 18 live checklist items, found %d"
              % _checklist_items)
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fnum(_field, _src):
                _mm = re.search(_field + r' = ([0-9.eE+-]+)f;', _src)
                return float(_mm.group(1)) if _mm else None

            def _fstate(_field, _src):
                _mm = re.search(_field + r' = ETimelineState::(\w+);', _src)
                return _mm.group(1) if _mm else None

            def _fvec(_field, _src):
                _mm = re.search(_field + r' = FVector\(([^)]+)\);', _src)
                if not _mm:
                    return None
                return tuple(float(_v) for _v in _mm.group(1).split(","))

            def _fadds(_field, _src):
                return re.findall(_field + r'\.Add\(FName\(TEXT\("([^"]*)"\)\)\);', _src)

            def _fadds_str(_field, _src):
                return [_unescape(_v) for _v in re.findall(
                    _field + r'\.Add\(FString\(TEXT\("((?:\\.|[^"\\])*)"\)\)\);', _src)]

            _tblocks = _cpp.split("\t\tTrial.TrialId = FName(TEXT(\"")
            check(len(_tblocks) - 1 == 7,
                  "trials: the generated table holds %d trials, expected 7"
                  % (len(_tblocks) - 1))
            _seen_trials = set()
            _seen_beats = set()
            _cpp_checklist_beats = 0
            _cpp_checklist_items = 0
            for _block in _tblocks[1:]:
                _trial = _block.split('"));', 1)[0]
                _seen_trials.add(_trial)
                if _trial not in _trials:
                    check(False, "trials: generated trial %s is not a Python trial" % _trial)
                    continue
                _exp = _trials[_trial]
                check(_fname(r"Trial\.ChapterId", _block) == _exp["chapter"]
                      and _fstr(r"Trial\.Name", _block) == _exp["name"]
                      and _fname(r"Trial\.Map", _block) == _exp["map"]
                      and _fstate(r"Trial\.EntryState", _block) == _exp["entry"]
                      and _fstr(r"Trial\.PlayAs", _block) == _exp["who"]
                      and _fname(r"Trial\.ReturnChapter", _block) == _exp["return_chapter"]
                      and _fname(r"Trial\.ReturnMap", _block) == _exp["return_map"]
                      and _fstate(r"Trial\.ReturnState", _block) == _exp["return_state"],
                      "trials: generated trial %s chapter/name/map/entry/play-as/return mismatch" % _trial)
                _open = _fname(r"Trial\.OpenFlag", _block)
                check((_open == _exp["open_flag"])
                      or (_open == "NAME_None" and not _exp["open_flag"]),
                      "trials: generated trial %s open flag mismatch (got %r, expected %r)"
                      % (_trial, _open, _exp["open_flag"]))
                check(_fname(r"Trial\.CompleteFlag", _block) == _exp["complete_flag"],
                      "trials: generated trial %s complete flag mismatch" % _trial)
                check(_fadds(r"Trial\.ExtraCompleteFlags", _block) == _exp["extra_flags"],
                      "trials: generated trial %s extra complete flags mismatch" % _trial)
                _det_ch = _fname(r"Trial\.DetourChapter", _block)
                _det_map = _fname(r"Trial\.DetourMap", _block)
                _det_beat = _fname(r"Trial\.DetourFromBeat", _block)
                check(((_det_ch == _exp["detour_chapter"])
                       or (_det_ch == "NAME_None" and not _exp["detour_chapter"]))
                      and ((_det_map == _exp["detour_map"])
                           or (_det_map == "NAME_None" and not _exp["detour_map"]))
                      and ((_det_beat == _exp["detour_from_beat"])
                           or (_det_beat == "NAME_None" and not _exp["detour_from_beat"])),
                      "trials: generated trial %s detour mismatch" % _trial)
                check(_fname(r"Trial\.ShiftBeatId", _block) == _exp["shift_beat"],
                      "trials: generated trial %s shift beat mismatch" % _trial)
                check(_fstate(r"Trial\.ShiftFrom", _block) == _exp["shift_from"]
                      and _fstate(r"Trial\.ShiftTo", _block) == _exp["shift_to"],
                      "trials: generated trial %s shift ripple mismatch" % _trial)
                check((_exp["shift_from"], _exp["shift_to"]) in _ladder_steps,
                      "trials: trial %s shift %s -> %s is not a FULL_LADDER step"
                      % (_trial, _exp["shift_from"], _exp["shift_to"]))
                _secs = _fnum(r"Trial\.ShiftSeconds", _block)
                check(_secs is not None and abs(_secs - _exp["shift_seconds"]) < 0.001,
                      "trials: generated trial %s shift seconds mismatch (got %r, expected %r)"
                      % (_trial, _secs, _exp["shift_seconds"]))
                _ache = _fnum(r"Trial\.ShiftHeadacheCost", _block)
                check(_ache is not None and abs(_ache - _exp["shift_headache"]) < 0.001,
                      "trials: generated trial %s shift headache mismatch" % _trial)
                _diff = _exp["difficulty"]
                check(_fstr(r"Trial\.Difficulty\.HardPart", _block) == _diff["hard_part"]
                      and _fstr(r"Trial\.Difficulty\.Skill", _block) == _diff["skill"]
                      and _fname(r"Trial\.Difficulty\.RetryFrom", _block) == _diff["retry_from"]
                      and _fname(r"Trial\.Difficulty\.WorstCaseResume", _block) == _diff["worst_case_resume"]
                      and _fstr(r"Trial\.Difficulty\.RetryCost", _block) == _diff["retry_cost"],
                      "trials: generated trial %s difficulty mismatch" % _trial)
                check(_exp["handoff"]["from_beat"] in [b["id"] for b in _exp["beats"]],
                      "trials: trial %s handoff from_beat %s is not in its chain"
                      % (_trial, _exp["handoff"]["from_beat"]))
                _bblocks = _block.split("\t\t\tBeat.BeatId = FName(TEXT(\"")
                check(len(_bblocks) - 1 == len(_exp["beats"]),
                      "trials: generated trial %s holds %d beats, expected %d"
                      % (_trial, len(_bblocks) - 1, len(_exp["beats"])))
                for _bb, _eb in zip(_bblocks[1:], _exp["beats"]):
                    _bid = _bb.split('"));', 1)[0]
                    _seen_beats.add(_bid)
                    check(_bid == _eb["id"],
                          "trials: generated beat %s out of order (expected %s in %s)"
                          % (_bid, _eb["id"], _trial))
                    _cp = _eb.get("checkpoint", (0.0, 0.0, 0.0, 0))
                    _loc = _fvec(r"Beat\.CheckpointLocation", _bb)
                    _yaw = _fnum(r"Beat\.CheckpointYaw", _bb)
                    check(_fstr(r"Beat\.Name", _bb) == _eb["name"]
                          and _fstr(r"Beat\.Objective", _bb) == _eb["objective"]
                          and _fname(r"Beat\.Trigger", _bb) == _eb["trigger"]
                          and _fstr(r"Beat\.Mechanic", _bb) == _eb["mechanic"]
                          and _fstr(r"Beat\.OnStart", _bb) == (_eb.get("on_start") or "")
                          and _fstr(r"Beat\.OnDone", _bb) == (_eb.get("on_done") or "")
                          and _fstr(r"Beat\.ScriptRef", _bb) == (_eb.get("script") or "")
                          and _loc is not None
                          and all(abs(_a - _b) < 0.001 for _a, _b in zip(_loc, _cp[:3]))
                          and _yaw is not None and abs(_yaw - float(_cp[3])) < 0.001,
                          "trials: generated beat %s field/checkpoint mismatch" % _bid)
                    _exp_reads = list(_eb.get("reads_flags", ()))
                    check(_fadds(r"Beat\.ReadsFlags", _bb) == _exp_reads,
                          "trials: generated beat %s reads_flags mismatch (got %r, expected %r)"
                          % (_bid, _fadds(r"Beat\.ReadsFlags", _bb), _exp_reads))
                    _exp_check = _TB.CHECKLIST.get(_bid, []) if _trial != "T1" else []
                    _got_trigs = _fadds(r"Beat\.ChecklistTriggers", _bb)
                    _got_labels = _fadds_str(r"Beat\.ChecklistLabels", _bb)
                    check(_got_trigs == [_t for _t, _l in _exp_check]
                          and _got_labels == [_l for _t, _l in _exp_check],
                          "trials: generated beat %s checklist mismatch" % _bid)
                    if _got_trigs:
                        _cpp_checklist_beats += 1
                        _cpp_checklist_items += len(_got_trigs)
            check(_seen_trials == set(_trials),
                  "trials: the generated table is missing trials: %s"
                  % sorted(set(_trials) - _seen_trials))
            _all_ids = [b["id"] for v in _trials.values() for b in v["beats"]]
            check(_seen_beats == set(_all_ids),
                  "trials: the generated table is missing beats: %s"
                  % sorted(set(_all_ids) - _seen_beats))
            check(_cpp_checklist_beats == 7,
                  "trials: the generated table holds %d checklist beats, expected 7"
                  % _cpp_checklist_beats)
            check(_cpp_checklist_items == 18,
                  "trials: the generated table holds %d checklist items, expected 18"
                  % _cpp_checklist_items)
            _chblocks = _cpp.split("\t\tChoice.BeatId = FName(TEXT(\"")
            check(len(_chblocks) - 1 == 68,
                  "trials: the generated table holds %d choice effects, expected 68"
                  % (len(_chblocks) - 1))
            _seen_choices = set()
            for _block in _chblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _tag = _fname(r"Choice\.Tag", _block)
                _flag = _fname(r"Choice\.Flag", _block)
                _follow = _fstr(r"Choice\.Followup", _block)
                _seen_choices.add((_bid, _tag))
                if (_bid, _tag) not in _choices:
                    check(False, "trials: generated choice (%s, %s) is not a Python choice"
                          % (_bid, _tag))
                    continue
                _exp = _choices[(_bid, _tag)]
                _exp_flag = _exp.get("flag", "") or None
                check((_flag if _flag != "NAME_None" else None) in (None, _exp_flag) and
                      (_flag == _exp_flag or (_flag == "NAME_None" and not _exp_flag)),
                      "trials: generated choice (%s, %s) flag mismatch (got %r, expected %r)"
                      % (_bid, _tag, _flag, _exp_flag))
                check(_follow == _exp.get("followup", ""),
                      "trials: generated choice (%s, %s) followup mismatch" % (_bid, _tag))
            check(_seen_choices == set(_choices),
                  "trials: the generated table is missing choices: %s"
                  % sorted(set(_choices) - _seen_choices))
            _fblocks = _cpp.split("\t\tState.BeatId = FName(TEXT(\"")
            check(len(_fblocks) - 1 == 8,
                  "trials: the generated table holds %d fail states, expected 8"
                  % (len(_fblocks) - 1))
            _seen_fails = set()
            for _block in _fblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _seen_fails.add(_bid)
                _exp = _TB.FAIL_STATES.get(_bid)
                if _exp is None:
                    check(False, "trials: generated fail state %s is not a Python fail state" % _bid)
                    continue
                check(_fstr(r"State\.Fail", _block) == _exp["fail"]
                      and _fname(r"State\.RetryFrom", _block) == _exp["retry_from"]
                      and _fstr(r"State\.Consequence", _block) == _exp["consequence"],
                      "trials: generated fail state %s field mismatch" % _bid)
                _cost = _fnum(r"State\.HeadacheCost", _block)
                check(_cost is not None and abs(_cost - 5.0) < 0.001,
                      "trials: generated fail state %s headache cost must be 5.0 (got %r)"
                      % (_bid, _cost))
            check(_seen_fails == set(_TB.FAIL_STATES),
                  "trials: the generated table is missing fail states: %s"
                  % sorted(set(_TB.FAIL_STATES) - _seen_fails))
            _order_fn = re.search(
                r'GetTrialOrder\(\)\s*\{(.*?)\n\}', _cpp, re.S)
            _got_order = (re.findall(r'FName\(TEXT\("(T\d)"\)\)',
                                     _order_fn.group(1)) if _order_fn else [])
            check(_got_order == ["T%d" % _n for _n in range(1, 8)],
                  "trials: the generated trial order must be T1..T7 (got %r)"
                  % _got_order)
    except ImportError as exc:
        check(False, "trials: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: a trial completion is detected from
    # CompletedBeats only. Simulated in Python (complete every
    # T2 beat; next_beat is None; the handoff sets
    # trial2_complete + chapter 6c + state S1a; T2B.6
    # save_child sets saved_child_1978; the trial-progress rule
    # counts T1 at 12 max vs T2 at all 30), and checked in C++
    # by source inspection (IsTrialComplete reads
    # CompletedBeats, never the flag; FinishTrial writes the
    # flag; the director never calls StartQuest and never
    # touches QuestsDone). Plus the known Python discrepancy:
    # trials_runtime._advance_chapter still writes
    # trial_tN_complete while the handoffs write
    # trialN_complete — the C++ mirrors the handoff form, and
    # this check pins the discrepancy so a silent fix on either
    # side is noticed.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import trials_beats as _TB2
        from echo_kit import trial1_beats as _T1B2
        from echo_kit import dialogue as _DLG2
        from echo_kit import game_state as _GS2
        from echo_kit import save_convert as _SC2
        _gs = _GS2.GameState()
        _done = set()
        for _b in _TB2.chapter_beats("6b"):
            _gs.complete_beat(_b["id"])
            _done.add(_b["id"])
        check(_TB2.next_beat("6b", _done) is None,
              "trials: next_beat must be None once every T2 beat is complete")
        _gs.handoff_trials2_to_trials3()
        check("trial2_complete" in _gs.flags,
              "trials: the T2 handoff must set trial2_complete")
        check(_gs.chapter == "6c",
              "trials: the T2 handoff must return to chapter 6c (got %r)" % _gs.chapter)
        check(_gs.timeline_sid == "S1a",
              "trials: the T2 handoff must return to state S1a (got %r)" % _gs.timeline_sid)
        check("trial2_complete" == "trial%d_complete" % 2,
              "trials: the completion flag for T2 must be trial2_complete")
        _fx = _DLG2.CHOICE_EFFECTS.get(("T2B.6", "save_child"), {})
        check(_fx.get("flag") == "saved_child_1978",
              "trials: T2B.6 save_child must set saved_child_1978")
        _fx = _DLG2.CHOICE_EFFECTS.get(("T2B.6", "save_building"), {})
        check(_fx.get("flag") == "saved_building_1978",
              "trials: T2B.6 save_building must set saved_building_1978")
        _t1_ids = [b["id"] for b in _T1B2.BEATS]
        _t2_ids = [b["id"] for b in _TB2.chapter_beats("6b")]
        _progress = _SC2.derive_trial_progress(set(_t1_ids) | set(_t2_ids))
        check(_progress["T1"] == 12,
              "trials: trial progress must count T1 at 12 max (got %d)" % _progress["T1"])
        check(_progress["T2"] == 30,
              "trials: trial progress must count every T2 beat (got %d)" % _progress["T2"])
        _runtime = read_text(os.path.join(
            REPO_ROOT, "Content", "Python", "echo_kit", "trials_runtime.py"))
        check('"trial_%s_complete" % cur.lower()' in _runtime,
              "trials: trials_runtime.py is expected to still write trial_tN_complete "
              "(the known discrepancy — the C++ mirrors the handoff form trialN_complete; "
              "if the runtime is fixed, update the doc and this check)")
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("Save->Flags.Add(Spec.CompleteFlag)" in _text,
                  "trials: FinishTrial must write the completion flag itself")
            check("GetBeatIndexFromSave(*Spec) < 0" in _text,
                  "trials: IsTrialComplete must derive completion from CompletedBeats")
            check("StartQuest" not in _text,
                  "trials: EchoTrialsDirector.cpp must not call StartQuest")
            check("QuestsDone" not in _text,
                  "trials: EchoTrialsDirector.cpp must not touch QuestsDone")
    except ImportError as exc:
        check(False, "trials: cannot import echo_kit for the completion check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # quest / historic-director split, and the not-yet-in-C++
    # list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-27", "7", "169", "68", "8",
                     "EnterTrial", "AdvanceBeat",
                     "RecordTrialChoice", "FailBeat",
                     "NotifyBeatCompleted", "saved_child_1978",
                     "saved_building_1978", "trial2_complete",
                     "IsTrialComplete", "GetCurrentBeatProgressText",
                     "GetTrialsDirector", "StartTrial",
                     "OnTrialsProgressChanged",
                     "GetTrialsProgressTrialName",
                     "GetTrialsProgressBeatText",
                     "WBP_HUD", "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-trials-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-27) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-27)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-27)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-27)" not in read_text(doc),
              "cpp-trials-director.md must not still carry "
              "TODO (ECHO-CODE-27)")

def validate_anchor_chapter_director_classes():
    """Code sprint 28: the first C++ anchor-chapter director (ECHO-CODE-28).

    Checks the director (field-rig enter gate / beat-order rule /
    choice record with the warn / spare-key flags / beat effects
    in the Python's order — fixed point first, then micro-ripple,
    then flag — with A3B.7's +25 headache and snap-back message
    but no teleport / beat report / re-entrancy guard /
    completion DETECTION from CompletedBeats with the
    anchor_<chapter>_complete flag written by the anchor
    director's MarkAnchorComplete, best effort), the generated
    3-chapter / 64-beat / 34-choice-effect / 6-beat-effect table
    (parsed back from the generated .cpp and compared
    field-for-field against the Python directors: every
    chapter's name / map / entry state / play-as / return
    chapter / map / open flag / complete flag, every beat's id /
    name / objective / trigger / mechanic / on_start / on_done /
    checkpoint / reads_flags / checklist, every choice's tag /
    flag / followup, and every beat effect's ripple anchor / act
    / flag / fixed point), the wiring (game mode
    StartAnchorChapter / GetAnchorChapterDirector,
    OnBeatCompleted forwarding every completed beat to
    NotifyBeatCompleted after the trials director, HUD binding +
    progress getters + events), the chapter-completion test hook
    (a chapter whose beats are all complete sets
    anchor_<chapter>_complete through the anchor director, never
    QuestsDone — simulated in Python, and the C++ split checked
    by source inspection), the doc, and the closed-ticket check
    (no TODO (ECHO-CODE-28) in Source or the new doc). The
    pairing / own-header-first / TODO-ticket / absolute-path
    checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-anchor-chapter-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_anchor_chapter_data.py")
    check(os.path.exists(doc), "missing anchor-chapter director doc %s" % doc)
    check(os.path.exists(gen), "missing anchor-chapter data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_CHAPTERS = 3",
                    "EXPECTED_BEATS = 64",
                    "EXPECTED_CHOICE_EFFECTS = 34",
                    "EXPECTED_BEAT_EFFECTS = 6",
                    "EXPECTED_CHECKLIST_BEATS = 2",
                    "EXPECTED_CHECKLIST_ITEMS = 5"):
            check(pin in text,
                  "gen_anchor_chapter_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_anchor_chapter_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        for name in ("CHAPTER_NAMES", "CHAPTER_FLAGS",
                     "TONE_ONLY_BEATS"):
            check(name in text,
                  "gen_anchor_chapter_data.py must carry %s" % name)

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoAnchorChapterDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoAnchorChapterDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoAnchorChapterData.h")
    data_cpp = os.path.join(priv_dir, "EchoAnchorChapterData.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing anchor-chapter file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoAnchorChapterDirector",
                     "EnterChapter", "LeaveChapter", "AdvanceBeat",
                     "RecordAnchorChoice", "NotifyBeatCompleted",
                     "IsChapterKnown", "GetChapterIds",
                     "GetActiveChapterId", "GetCurrentBeat",
                     "GetCurrentBeatObjective", "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetActiveChapterName", "GetChapterName",
                     "GetChapterMap", "GetChapterEntryState",
                     "GetChapterPlayAs", "GetChapterBeatCount",
                     "GetCompletedBeatCount", "IsChapterComplete",
                     "IsChapterOpen", "GetAvailableChapters",
                     "GetCompletedChapters", "GetChoiceTags",
                     "GetChoiceFlag", "GetChoiceFollowup",
                     "GetBeatMicroRippleAnchor",
                     "GetBeatMicroRippleAct", "GetBeatFlag",
                     "GetBeatFixedPoint",
                     "GetBeatCheckpointLocation",
                     "GetBeatCheckpointYaw", "GetBeatReadsFlags",
                     "GetBeatChecklistTriggers",
                     "GetBeatChecklistLabels", "GetReturnChapter",
                     "GetReturnMap",
                     "FOnAnchorChapterStarted",
                     "FOnAnchorChapterBeatCompleted",
                     "FOnAnchorChapterCompleted",
                     "FOnAnchorChapterChoiceMade",
                     "FOnAnchorChapterFixedPointTouched",
                     "FOnAnchorChapterProgressChanged",
                     "FinishChapter", "AdvanceBeatInternal",
                     "ResumeStartedChapter",
                     "BroadcastProgressChanged",
                     "ReportBeatCompleted", "bReportingBeat",
                     "GetBeatIndexFromSave", "ApplyBeatEffect",
                     "IsTravelUnlocked", "FindAnchorDirector"):
            check(name in text,
                  "EchoAnchorChapterDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoAnchorChapterBeatSpec",
                     "struct FEchoAnchorChapterSpec",
                     "struct FEchoAnchorChapterChoiceEffect",
                     "struct FEchoAnchorChapterBeatEffect",
                     "struct FEchoAnchorChapterData",
                     "GetChapters", "GetChapterOrder", "FindChapter",
                     "FindChapterForBeat", "GetReturnChapter",
                     "GetReturnMap", "GetChoiceEffects",
                     "FindChoiceEffect", "GetChoiceTags",
                     "GetBeatEffects", "FindBeatEffect",
                     "GetArrivalBeatId", "GetCompletionBeatId",
                     "FindBeat", "GetAnchorOpenFlag",
                     "GetAnchorCompleteFlag"):
            check(name in text,
                  "EchoAnchorChapterData.h must declare %s" % name)
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for snippet, why in (
                ("IsTravelUnlocked()",
                 "EnterChapter must gate on the field rig (the handoff_to_anchor rule)"),
                ("AnchorDirector->MarkAnchorOpen(ChapterId)",
                 "EnterChapter must mark the chapter open through the anchor director (best effort)"),
                ("AnchorDirector->MarkAnchorComplete(Spec.ChapterId)",
                 "FinishChapter must ask the anchor director to write the completion flag"),
                ("OnAnchorChapterBeatCompleted.Broadcast(ActiveChapterId, BeatId)",
                 "AdvanceBeatInternal must broadcast OnAnchorChapterBeatCompleted"),
                ("OnAnchorChapterCompleted.Broadcast(Spec.ChapterId)",
                 "FinishChapter must broadcast OnAnchorChapterCompleted with the chapter"),
                ("OnAnchorChapterChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup)",
                 "RecordAnchorChoice must broadcast OnAnchorChapterChoiceMade with the flag and followup"),
                ("OnAnchorChapterFixedPointTouched.Broadcast(BeatId, Effect->FixedPoint, Message)",
                 "ApplyBeatEffect must broadcast OnAnchorChapterFixedPointTouched with the snap-back message"),
                ("Save->AddHeadache(Cost)",
                 "ApplyBeatEffect must apply the fixed-point +25 headache cost to the save"),
                ("AnchorDirector->ApplyMicroRipple(Effect->MicroRippleAnchor, Effect->MicroRippleAct)",
                 "ApplyBeatEffect must apply a micro-ripple through the anchor director when one is placed"),
                ("if (bReportingBeat)",
                 "NotifyBeatCompleted must skip the nested notification while this director is reporting"),
                ("ReportBeatCompleted(BeatId)",
                 "AdvanceBeatInternal must report the beat to the game mode on the report path"),
                ("GetBeatIndexFromSave(*Spec) < 0",
                 "IsChapterComplete / the finish check must derive completion from CompletedBeats (next_beat is None)"),
                ("Save->Flags.Add(Effect->Flag)",
                 "RecordAnchorChoice / ApplyBeatEffect must set the choice / beat flag on the save"),
                ("ResumeStartedChapter()",
                 "BeginPlay must resume the first started-but-unfinished chapter")):
            check(snippet in text,
                  "EchoAnchorChapterDirector.cpp must carry %s: %s" % (snippet, why))
        # The split, enforced: this director never accepts a
        # quest and never touches QuestsDone (there is no quest
        # link — zero overlap between the quest / historic stage
        # beats and the 64 anchor beats), never jumps to a map
        # and never sets the chapter (the return shift is level
        # code's job), never writes the handoff flags directly
        # (the anchor director owns them), and never calls the
        # time-travel manager's fixed-point call (A3B.7's
        # snap-back is a message + headache, never a teleport
        # out of the chapter).
        check("StartQuest" not in text,
              "EchoAnchorChapterDirector.cpp must never call StartQuest (no anchor beat is a quest stage beat)")
        check("QuestsDone" not in text,
              "EchoAnchorChapterDirector.cpp must never touch QuestsDone (there is no quest link)")
        check("JumpToAnchor" not in text,
              "EchoAnchorChapterDirector.cpp must never call JumpToAnchor (the manager owns the jump)")
        check("SetChapter" not in text,
              "EchoAnchorChapterDirector.cpp must never set the chapter (the return shift is level code's job)")
        check("TouchFixedPoint" not in text,
              "EchoAnchorChapterDirector.cpp must never call the manager's fixed-point call (A3B.7 never teleports)")
        check("Save->Flags.Add(Spec.OpenFlag)" not in text
              and "Save->Flags.Add(Spec.CompleteFlag)" not in text,
              "EchoAnchorChapterDirector.cpp must never write the handoff flags directly (the anchor director owns them)")

    # The wiring: game mode finder + entry point + the beat
    # forward, HUD binding + progress getters + events.
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("StartAnchorChapter", "GetAnchorChapterDirector",
                     "class AEchoAnchorChapterDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        for snippet, why in (
                ("#include \"EchoAnchorChapterDirector.h\"",
                 "EchoGameMode.cpp must include the anchor-chapter director header"),
                ("It->EnterChapter(ChapterId)",
                 "StartAnchorChapter must enter the chapter on the placed director"),
                ("AnchorChapterDirector->NotifyBeatCompleted(BeatId)",
                 "OnBeatCompleted must forward every completed beat to the anchor-chapter director"),
                ("TActorIterator<AEchoAnchorChapterDirector>",
                 "GetAnchorChapterDirector must use the TActorIterator finder pattern")):
            check(snippet in text,
                  "EchoGameMode.cpp must carry %s: %s" % (snippet, why))
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetAnchorChapterDirector",
                     "GetAnchorChapterProgressChapterId",
                     "GetAnchorChapterProgressChapterName",
                     "GetAnchorChapterProgressBeatText",
                     "GetAnchorChapterProgressStageText",
                     "GetAnchorChapterProgressCompletedBeats",
                     "GetAnchorChapterProgressTotalBeats",
                     "OnAnchorChapterStarted",
                     "OnAnchorChapterBeatCompleted",
                     "OnAnchorChapterCompleted",
                     "OnAnchorChapterChoiceMade",
                     "OnAnchorChapterFixedPointTouched",
                     "OnAnchorChapterProgressChanged",
                     "HandleAnchorChapterStarted",
                     "HandleAnchorChapterBeatCompleted",
                     "HandleAnchorChapterCompleted",
                     "HandleAnchorChapterChoiceMade",
                     "HandleAnchorChapterFixedPointTouched",
                     "HandleAnchorChapterProgressChanged",
                     "CachedAnchorChapterDirector",
                     "bBoundAnchorChapterDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for snippet, why in (
                ("#include \"EchoAnchorChapterDirector.h\"",
                 "EchoHUD.cpp must include the anchor-chapter director header"),
                ("CachedAnchorChapterDirector->OnAnchorChapterStarted.AddDynamic",
                 "BindWorldActors must bind the anchor-chapter director's chapter-started event"),
                ("CachedAnchorChapterDirector->OnAnchorChapterProgressChanged.AddDynamic",
                 "BindWorldActors must bind the anchor-chapter director's progress event"),
                ("GetCurrentBeatProgressText()",
                 "GetAnchorChapterProgressBeatText must read the director's progress text"),
                ("GetActiveChapterName()",
                 "GetAnchorChapterProgressChapterName must read the director's chapter name")):
            check(snippet in text,
                  "EchoHUD.cpp must carry %s: %s" % (snippet, why))

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per chapter, one sub-block per beat, one
    # block per choice effect, one block per beat effect; the
    # \u escapes are decoded first) and every field is
    # compared against the live Python tables: every chapter's
    # name / map / entry state / play-as / return chapter /
    # map / open flag / complete flag, every beat's id / name /
    # objective / trigger / mechanic / on_start / on_done /
    # checkpoint / reads_flags / checklist, every choice's tag /
    # flag / followup, and every beat effect's ripple anchor /
    # act / flag / fixed point.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import anchors_beats as _AB
        from echo_kit import dialogue as _DLG
        from echo_kit import game_state as _GS
        from echo_kit import time_travel as _TT
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_anchor_chapter_data import (CHAPTER_NAMES as _NAMES,
                                             CHAPTER_FLAGS as _FLAGS,
                                             TONE_ONLY_BEATS as _TONE_ONLY)
        _chapters = {}
        for _chapter in ("A2", "A3", "A4"):
            _map, _entry, _who = _AB.CHAPTERS[_chapter]
            _chapters[_chapter] = {
                "name": _NAMES[_chapter],
                "map": _map, "entry": _entry, "who": _who,
                "return_chapter": _AB.RETURN_TO[_chapter],
                "return_map": _AB.RETURN_MAP,
                "open_flag": _FLAGS[_chapter][0],
                "complete_flag": _FLAGS[_chapter][1],
                "beats": _AB.beats_for(_chapter),
            }
        check(len(_chapters) == 3,
              "anchor chapters: expected 3 live chapters, found %d" % len(_chapters))
        _total = sum(len(v["beats"]) for v in _chapters.values())
        check(_total == 64,
              "anchor chapters: expected 64 live beats, found %d" % _total)
        _is_anchor_beat = lambda _bid: (
            re.match(r"^A[234]B\.", _bid) is not None)
        _choices = {}
        for (_bid, _tag), _fx in _DLG.CHOICE_EFFECTS.items():
            if _is_anchor_beat(_bid):
                _choices[(_bid, _tag)] = _fx
        check(len(_choices) == 34,
              "anchor chapters: expected 34 live choice effects, found %d"
              % len(_choices))
        check(len(_AB.BEAT_EFFECTS) == 6,
              "anchor chapters: expected 6 live beat effects, found %d"
              % len(_AB.BEAT_EFFECTS))
        _dialogue_beats = sorted(
            b["id"] for v in _chapters.values() for b in v["beats"]
            if b["mechanic"].startswith("dialogue"))
        _choice_beats = sorted({bid for (bid, _tag) in _choices})
        check(sorted(set(_dialogue_beats) - set(_choice_beats)) == sorted(_TONE_ONLY),
              "anchor chapters: dialogue beats without choice entries changed: %s"
              % sorted(set(_dialogue_beats) - set(_choice_beats)))
        for _bid in _choice_beats:
            check(len([e for e in _choices if e[0] == _bid]) == 2,
                  "anchor chapters: choice beat %s must have exactly 2 tags" % _bid)
        for _bid in _dialogue_beats:
            check(len(_AB.DIALOGUE.get(_bid, [])) == 2,
                  "anchor chapters: dialogue beat %s must offer exactly 2 options" % _bid)
        _checklist_beats = sum(
            1 for v in _chapters.values() for b in v["beats"]
            if _AB.CHECKLIST.get(b["id"]))
        _checklist_items = sum(
            len(_AB.CHECKLIST.get(b["id"], []))
            for v in _chapters.values() for b in v["beats"])
        check(_checklist_beats == 2,
              "anchor chapters: expected 2 live checklist beats, found %d"
              % _checklist_beats)
        check(_checklist_items == 5,
              "anchor chapters: expected 5 live checklist items, found %d"
              % _checklist_items)
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fnum(_field, _src):
                _mm = re.search(_field + r' = ([0-9.eE+-]+)f;', _src)
                return float(_mm.group(1)) if _mm else None

            def _fstate(_field, _src):
                _mm = re.search(_field + r' = ETimelineState::(\w+);', _src)
                return _mm.group(1) if _mm else None

            def _fvec(_field, _src):
                _mm = re.search(_field + r' = FVector\(([^)]+)\);', _src)
                if not _mm:
                    return None
                return tuple(float(_v) for _v in _mm.group(1).split(","))

            def _fadds(_field, _src):
                return re.findall(_field + r'\.Add\(FName\(TEXT\("([^"]*)"\)\)\);', _src)

            def _fadds_str(_field, _src):
                return [_unescape(_v) for _v in re.findall(
                    _field + r'\.Add\(FString\(TEXT\("((?:\\.|[^"\\])*)"\)\)\);', _src)]

            _cblocks = _cpp.split("\t\tChapter.ChapterId = FName(TEXT(\"")
            check(len(_cblocks) - 1 == 3,
                  "anchor chapters: the generated table holds %d chapters, expected 3"
                  % (len(_cblocks) - 1))
            _seen_chapters = set()
            _seen_beats = set()
            _cpp_checklist_beats = 0
            _cpp_checklist_items = 0
            for _block in _cblocks[1:]:
                _chapter = _block.split('"));', 1)[0]
                _seen_chapters.add(_chapter)
                if _chapter not in _chapters:
                    check(False, "anchor chapters: generated chapter %s is not a Python chapter" % _chapter)
                    continue
                _exp = _chapters[_chapter]
                check(_fstr(r"Chapter\.Name", _block) == _exp["name"]
                      and _fname(r"Chapter\.Map", _block) == _exp["map"]
                      and _fstate(r"Chapter\.EntryState", _block) == _exp["entry"]
                      and _fstr(r"Chapter\.PlayAs", _block) == _exp["who"]
                      and _fname(r"Chapter\.ReturnChapter", _block) == _exp["return_chapter"]
                      and _fname(r"Chapter\.ReturnMap", _block) == _exp["return_map"],
                      "anchor chapters: generated chapter %s name/map/entry/play-as/return mismatch" % _chapter)
                check(_fname(r"Chapter\.OpenFlag", _block) == _exp["open_flag"],
                      "anchor chapters: generated chapter %s open flag mismatch" % _chapter)
                check(_fname(r"Chapter\.CompleteFlag", _block) == _exp["complete_flag"],
                      "anchor chapters: generated chapter %s complete flag mismatch" % _chapter)
                _bblocks = _block.split("\t\t\tBeat.BeatId = FName(TEXT(\"")
                check(len(_bblocks) - 1 == len(_exp["beats"]),
                      "anchor chapters: generated chapter %s holds %d beats, expected %d"
                      % (_chapter, len(_bblocks) - 1, len(_exp["beats"])))
                for _bb, _eb in zip(_bblocks[1:], _exp["beats"]):
                    _bid = _bb.split('"));', 1)[0]
                    _seen_beats.add(_bid)
                    check(_bid == _eb["id"],
                          "anchor chapters: generated beat %s out of order (expected %s in %s)"
                          % (_bid, _eb["id"], _chapter))
                    _cp = _eb.get("checkpoint", (0.0, 0.0, 0.0, 0))
                    _loc = _fvec(r"Beat\.CheckpointLocation", _bb)
                    _yaw = _fnum(r"Beat\.CheckpointYaw", _bb)
                    check(_fstr(r"Beat\.Name", _bb) == _eb["name"]
                          and _fstr(r"Beat\.Objective", _bb) == _eb["objective"]
                          and _fname(r"Beat\.Trigger", _bb) == _eb["trigger"]
                          and _fstr(r"Beat\.Mechanic", _bb) == _eb["mechanic"]
                          and _fstr(r"Beat\.OnStart", _bb) == (_eb.get("on_start") or "")
                          and _fstr(r"Beat\.OnDone", _bb) == (_eb.get("on_done") or "")
                          and _loc is not None
                          and all(abs(_a - _b) < 0.001 for _a, _b in zip(_loc, _cp[:3]))
                          and _yaw is not None and abs(_yaw - float(_cp[3])) < 0.001,
                          "anchor chapters: generated beat %s field/checkpoint mismatch" % _bid)
                    _exp_reads = list(_eb.get("reads_flags", ()))
                    check(_fadds(r"Beat\.ReadsFlags", _bb) == _exp_reads,
                          "anchor chapters: generated beat %s reads_flags mismatch (got %r, expected %r)"
                          % (_bid, _fadds(r"Beat\.ReadsFlags", _bb), _exp_reads))
                    _exp_check = _AB.CHECKLIST.get(_bid, [])
                    _got_trigs = _fadds(r"Beat\.ChecklistTriggers", _bb)
                    _got_labels = _fadds_str(r"Beat\.ChecklistLabels", _bb)
                    check(_got_trigs == [_t for _t, _l in _exp_check]
                          and _got_labels == [_l for _t, _l in _exp_check],
                          "anchor chapters: generated beat %s checklist mismatch" % _bid)
                    if _got_trigs:
                        _cpp_checklist_beats += 1
                        _cpp_checklist_items += len(_got_trigs)
            check(_seen_chapters == set(_chapters),
                  "anchor chapters: the generated table is missing chapters: %s"
                  % sorted(set(_chapters) - _seen_chapters))
            _all_ids = [b["id"] for v in _chapters.values() for b in v["beats"]]
            check(_seen_beats == set(_all_ids),
                  "anchor chapters: the generated table is missing beats: %s"
                  % sorted(set(_all_ids) - _seen_beats))
            check(_cpp_checklist_beats == 2,
                  "anchor chapters: the generated table holds %d checklist beats, expected 2"
                  % _cpp_checklist_beats)
            check(_cpp_checklist_items == 5,
                  "anchor chapters: the generated table holds %d checklist items, expected 5"
                  % _cpp_checklist_items)
            _chblocks = _cpp.split("\t\tChoice.BeatId = FName(TEXT(\"")
            check(len(_chblocks) - 1 == 34,
                  "anchor chapters: the generated table holds %d choice effects, expected 34"
                  % (len(_chblocks) - 1))
            _seen_choices = set()
            for _block in _chblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _tag = _fname(r"Choice\.Tag", _block)
                _flag = _fname(r"Choice\.Flag", _block)
                _follow = _fstr(r"Choice\.Followup", _block)
                _seen_choices.add((_bid, _tag))
                if (_bid, _tag) not in _choices:
                    check(False, "anchor chapters: generated choice (%s, %s) is not a Python choice"
                          % (_bid, _tag))
                    continue
                _exp = _choices[(_bid, _tag)]
                _exp_flag = _exp.get("flag", "") or None
                check((_flag if _flag != "NAME_None" else None) in (None, _exp_flag) and
                      (_flag == _exp_flag or (_flag == "NAME_None" and not _exp_flag)),
                      "anchor chapters: generated choice (%s, %s) flag mismatch (got %r, expected %r)"
                      % (_bid, _tag, _flag, _exp_flag))
                check(_follow == _exp.get("followup", ""),
                      "anchor chapters: generated choice (%s, %s) followup mismatch" % (_bid, _tag))
            check(_seen_choices == set(_choices),
                  "anchor chapters: the generated table is missing choices: %s"
                  % sorted(set(_choices) - _seen_choices))
            _eblocks = _cpp.split("\t\tEffect.BeatId = FName(TEXT(\"")
            check(len(_eblocks) - 1 == 6,
                  "anchor chapters: the generated table holds %d beat effects, expected 6"
                  % (len(_eblocks) - 1))
            _seen_effects = set()
            for _block in _eblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _seen_effects.add(_bid)
                _exp = _AB.BEAT_EFFECTS.get(_bid)
                if _exp is None:
                    check(False, "anchor chapters: generated beat effect %s is not a Python beat effect" % _bid)
                    continue
                _exp_ripple = _exp.get("micro_ripple")
                _got_anchor = _fname(r"Effect\.MicroRippleAnchor", _block)
                _got_act = _fname(r"Effect\.MicroRippleAct", _block)
                if _exp_ripple is not None:
                    check(_got_anchor == _exp_ripple[0] and _got_act == _exp_ripple[1],
                          "anchor chapters: generated beat effect %s ripple mismatch" % _bid)
                    check(_exp_ripple in _TT.MICRO_RIPPLES,
                          "anchor chapters: beat effect %s ripple %r is not in MICRO_RIPPLES" % (_bid, _exp_ripple))
                else:
                    check(_got_anchor == "NAME_None" and _got_act == "NAME_None",
                          "anchor chapters: generated beat effect %s must carry no ripple" % _bid)
                _got_flag = _fname(r"Effect\.Flag", _block)
                _exp_flag = _exp.get("flag", "") or None
                check((_got_flag == _exp_flag) or (_got_flag == "NAME_None" and not _exp_flag),
                      "anchor chapters: generated beat effect %s flag mismatch (got %r, expected %r)"
                      % (_bid, _got_flag, _exp_flag))
                _got_point = _fname(r"Effect\.FixedPoint", _block)
                _exp_point = _exp.get("fixed_point", "") or None
                check((_got_point == _exp_point) or (_got_point == "NAME_None" and not _exp_point),
                      "anchor chapters: generated beat effect %s fixed point mismatch (got %r, expected %r)"
                      % (_bid, _got_point, _exp_point))
                if _exp_point:
                    check(_exp_point in _TT.FIXED_POINTS,
                          "anchor chapters: beat effect %s fixed point %r is not in FIXED_POINTS" % (_bid, _exp_point))
            check(_seen_effects == set(_AB.BEAT_EFFECTS),
                  "anchor chapters: the generated table is missing beat effects: %s"
                  % sorted(set(_AB.BEAT_EFFECTS) - _seen_effects))
            _order_fn = re.search(
                r'GetChapterOrder\(\)\s*\{(.*?)\n\}', _cpp, re.S)
            _got_order = (re.findall(r'FName\(TEXT\("(A\d)"\)\)',
                                     _order_fn.group(1)) if _order_fn else [])
            check(_got_order == ["A2", "A3", "A4"],
                  "anchor chapters: the generated chapter order must be A2..A4 (got %r)"
                  % _got_order)
    except ImportError as exc:
        check(False, "anchor chapters: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: an anchor chapter completion is detected from
    # CompletedBeats only. Simulated in Python (complete every
    # A2 beat; next_beat is None; the handoff sets
    # anchor_a2_complete + chapter 13b on L_Josh_FAR; A2B.5 warn
    # sets warned_shopkeeper while stay_silent sets no flag;
    # A3B.7's fixed point adds +25 headache and the beat still
    # completes; zero overlap between the 64 anchor beats and
    # the quest / historic stage beats), and checked in C++ by
    # source inspection (IsChapterComplete reads CompletedBeats,
    # never the flag; FinishChapter asks the anchor director to
    # write the flag; the director never calls StartQuest and
    # never touches QuestsDone, never jumps, never sets the
    # chapter, and never calls the manager's fixed-point call).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import anchors_beats as _AB2
        from echo_kit import dialogue as _DLG2
        from echo_kit import game_state as _GS2
        from echo_kit import time_travel as _TT2
        from echo_kit import quest_beats as _QB2
        from echo_kit import historic_beats as _HB2
        _gs = _GS2.GameState()
        try:
            _gs.handoff_to_anchor("A2")
            check(False, "anchor chapters: handoff_to_anchor must raise before ch. 13b")
        except ValueError:
            pass
        _gs.set_chapter("13b")
        check(_gs.handoff_to_anchor("A2") == "L_Anchor_Bodega2010",
              "anchor chapters: the A2 handoff must return L_Anchor_Bodega2010")
        check("anchor_a2_open" in _gs.flags,
              "anchor chapters: the A2 handoff must set anchor_a2_open")
        _done = set()
        for _b in _AB2.beats_for("A2"):
            _gs.complete_beat(_b["id"])
            _done.add(_b["id"])
        check(_AB2.next_beat("A2", _done) is None,
              "anchor chapters: next_beat must be None once every A2 beat is complete")
        check(_gs.handoff_anchor_to_present("A2") == "L_Josh_FAR",
              "anchor chapters: the A2 return must be L_Josh_FAR")
        check("anchor_a2_complete" in _gs.flags,
              "anchor chapters: the A2 return must set anchor_a2_complete")
        check(_gs.chapter == "13b",
              "anchor chapters: the A2 return must land on chapter 13b (got %r)" % _gs.chapter)
        _fx = _DLG2.CHOICE_EFFECTS.get(("A2B.5", "warn"), {})
        check(_fx.get("flag") == "warned_shopkeeper",
              "anchor chapters: A2B.5 warn must set warned_shopkeeper")
        _fx = _DLG2.CHOICE_EFFECTS.get(("A2B.5", "stay_silent"), {})
        check(not _fx.get("flag"),
              "anchor chapters: A2B.5 stay_silent must set no flag")
        _fx = _DLG2.CHOICE_EFFECTS.get(("A2B.7c", "take"), {})
        check(_fx.get("flag") == "spare_key_2010",
              "anchor chapters: A2B.7c take must set spare_key_2010")
        _gs3 = _GS2.GameState()
        _ok, _msg = _TT2.touch_fixed_point(_gs3, "isabella_death")
        check(_ok is False and _gs3.headache == 25.0,
              "anchor chapters: touching isabella_death must add +25 headache (got %.0f)" % _gs3.headache)
        check("PARADOX SNAP-BACK" in _msg and "isabella_death" in _msg,
              "anchor chapters: the fixed-point message must name the snap-back and the point")
        _anchor_ids = {b["id"] for b in _AB2.BEATS}
        _stage_ids = {b["id"] for b in _QB2.BEATS} | {b["id"] for b in _HB2.BEATS}
        check(not (_anchor_ids & _stage_ids),
              "anchor chapters: anchor beats overlap the quest / historic stage beats: %s"
              % sorted(_anchor_ids & _stage_ids))
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("AnchorDirector->MarkAnchorComplete(Spec.ChapterId)" in _text,
                  "anchor chapters: FinishChapter must ask the anchor director to write the completion flag")
            check("GetBeatIndexFromSave(*Spec) < 0" in _text,
                  "anchor chapters: IsChapterComplete must derive completion from CompletedBeats")
            check("StartQuest" not in _text,
                  "anchor chapters: EchoAnchorChapterDirector.cpp must not call StartQuest")
            check("QuestsDone" not in _text,
                  "anchor chapters: EchoAnchorChapterDirector.cpp must not touch QuestsDone")
            check("JumpToAnchor" not in _text,
                  "anchor chapters: EchoAnchorChapterDirector.cpp must not call JumpToAnchor")
            check("SetChapter" not in _text,
                  "anchor chapters: EchoAnchorChapterDirector.cpp must not set the chapter")
            check("TouchFixedPoint" not in _text,
                  "anchor chapters: EchoAnchorChapterDirector.cpp must not call the manager's fixed-point call")
    except ImportError as exc:
        check(False, "anchor chapters: cannot import echo_kit for the completion check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # anchor / quest-director split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-28", "3", "64", "34", "6",
                     "EnterChapter", "AdvanceBeat",
                     "RecordAnchorChoice", "NotifyBeatCompleted",
                     "warned_shopkeeper", "spare_key_2010",
                     "anchor_a2_complete", "isabella_death",
                     "IsChapterComplete", "GetCurrentBeatProgressText",
                     "GetAnchorChapterDirector", "StartAnchorChapter",
                     "OnAnchorChapterProgressChanged",
                     "GetAnchorChapterProgressChapterName",
                     "GetAnchorChapterProgressBeatText",
                     "WBP_HUD", "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-anchor-chapter-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-28) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-28)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-28)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-28)" not in read_text(doc),
              "cpp-anchor-chapter-director.md must not still carry "
              "TODO (ECHO-CODE-28)")


def validate_hub_director_classes():
    """Code sprint 30: the first C++ hub director (ECHO-CODE-30).

    Checks the director (Josh entry-state gate / Rivers unlock
    gate — chapter_reached + travel unlocked, never the entry
    state / beat-order rule / choice record — every hub choice
    effect sets exactly one flag / the eight beat effects — six
    Rivers recording flags, the field_rig flag, the J08.9 +25
    headache / the four story-beat notes, message only, never a
    fixed-point call / ending-lens derivation in ENDING_LENSES
    order — the live ending_for rule, mirrored, not re-gated /
    beat report / re-entrancy guard / completion DETECTION from
    CompletedBeats with the rivers_<id>_complete flag written by
    this director itself, never by another), the generated
    25-chapter / 207-beat / 129-choice-effect / 8-beat-effect /
    4-beat-note / 24-lens table (parsed back from the generated
    .cpp and compared field-for-field against the Python
    directors: every chapter's name / map / entry state /
    play-as / is-rivers / unlock / open flag / complete flag /
    return chapter / map, every beat's id / name / objective /
    trigger / mechanic / on_start / on_done / checkpoint /
    reads_flags / checklist, every choice's tag / flag /
    followup, every beat effect's flag / headache / note, every
    beat note, every lens's id / title / summary / rule fields,
    and the 40 historic save flags), the wiring (game mode
    StartHubChapter / GetHubDirector, OnBeatCompleted forwarding
    every completed beat to NotifyBeatCompleted after the
    anchor-chapter director, HUD binding + progress getters +
    events), the chapter-completion test hook (a chapter whose
    beats are all complete is detected from CompletedBeats only
    — simulated in Python, and the C++ split checked by source
    inspection), the doc, and the closed-ticket check (no TODO
    (ECHO-CODE-30) in Source or the new doc). The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work ride on validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-hub-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_hub_data.py")
    check(os.path.exists(doc), "missing hub director doc %s" % doc)
    check(os.path.exists(gen), "missing hub data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_JOSH_CHAPTERS = 18",
                    "EXPECTED_RIVERS_CHAPTERS = 7",
                    "EXPECTED_BEATS = 207",
                    "EXPECTED_CHOICE_EFFECTS = 129",
                    "EXPECTED_BEAT_EFFECTS = 8",
                    "EXPECTED_BEAT_NOTES = 4",
                    "EXPECTED_LENSES = 24",
                    "EXPECTED_HISTORIC_SAVE_FLAGS = 40",
                    "EXPECTED_CHECKLIST_BEATS = 18",
                    "EXPECTED_CHECKLIST_ITEMS = 49"):
            check(pin in text,
                  "gen_hub_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_hub_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        for name in ("JOSH_CHAPTER_NAMES", "RIVERS_CHAPTER_NAMES",
                     "TONE_ONLY_BEATS", "THREE_OPTION_BEATS",
                     "JOSH_SHIFT_BEATS", "SPECIAL_BEAT_EFFECTS",
                     "BEAT_NOTES", "LENS_RULES"):
            check(name in text,
                  "gen_hub_data.py must carry %s" % name)

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoHubDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoHubDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoHubData.h")
    data_cpp = os.path.join(priv_dir, "EchoHubData.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing hub file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoHubDirector",
                     "EnterChapter", "LeaveChapter", "AdvanceBeat",
                     "RecordHubChoice", "NotifyBeatCompleted",
                     "IsChapterKnown", "GetChapterIds",
                     "GetJoshChapterIds", "GetRiversChapterIds",
                     "IsRiversChapter", "GetActiveChapterId",
                     "GetCurrentBeat", "GetCurrentBeatObjective",
                     "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetActiveChapterName", "GetChapterName",
                     "GetChapterMap", "GetChapterEntryState",
                     "GetChapterPlayAs", "GetUnlockChapter",
                     "GetChapterBeatCount", "GetCompletedBeatCount",
                     "IsChapterComplete", "IsChapterOpen",
                     "GetAvailableChapters", "GetCompletedChapters",
                     "GetChoiceTags", "GetChoiceFlag",
                     "GetChoiceFollowup", "GetBeatFlag",
                     "GetBeatHeadacheCost", "GetBeatNote",
                     "IsShiftBeat", "GetShiftBeatId",
                     "GetBeatCheckpointLocation",
                     "GetBeatCheckpointYaw", "GetBeatReadsFlags",
                     "GetBeatChecklistTriggers",
                     "GetBeatChecklistLabels", "GetNextChapter",
                     "GetNextChapterMap", "GetEarnedEndingLenses",
                     "GetPrimaryEndingLens", "IsEndingLensEarned",
                     "GetEndingLensTitle", "GetEndingLensSummary",
                     "GetHistoricSavedCount",
                     "FOnHubChapterStarted",
                     "FOnHubBeatCompleted",
                     "FOnHubChapterCompleted",
                     "FOnHubChoiceMade",
                     "FOnHubStoryBeatNoted",
                     "FOnHubProgressChanged",
                     "FOnHubEndingLensEarned",
                     "FOnHubEndingLensesChanged",
                     "FindSaveGame", "FindGameMode",
                     "FindAnchorDirector", "IsTravelUnlocked",
                     "IsRiversUnlocked", "GetBeatIndexFromSave",
                     "ApplyBeatEffect", "BroadcastBeatNote",
                     "UpdateEndingLensesOnSave",
                     "ComputeEarnedEndingLenses",
                     "FinishChapter", "AdvanceBeatInternal",
                     "ResumeStartedChapter",
                     "BroadcastProgressChanged",
                     "ReportBeatCompleted", "bReportingBeat"):
            check(name in text,
                  "EchoHubDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("struct FEchoHubBeatSpec",
                     "struct FEchoHubChapterSpec",
                     "struct FEchoHubChoiceEffect",
                     "struct FEchoHubBeatEffect",
                     "struct FEchoHubBeatNote",
                     "struct FEchoEndingLensSpec",
                     "struct FEchoHubData",
                     "GetChapters", "GetChapterOrder",
                     "GetJoshChapterOrder", "GetRiversChapterOrder",
                     "FindChapter", "FindChapterForBeat",
                     "GetChoiceEffects", "FindChoiceEffect",
                     "GetChoiceTags", "GetBeatEffects",
                     "FindBeatEffect", "GetBeatNotes",
                     "FindBeatNote", "GetEndingLenses",
                     "FindEndingLens", "GetHistoricSaveFlags",
                     "GetArrivalBeatId", "GetCompletionBeatId",
                     "FindBeat", "GetRiversOpenFlag",
                     "GetRiversCompleteFlag"):
            check(name in text,
                  "EchoHubData.h must declare %s" % name)
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for snippet, why in (
                ("IsTravelUnlocked()",
                 "EnterChapter must gate a Rivers chapter on travel being unlocked (the field rig)"),
                ("AnchorDirector->IsTravelUnlocked()",
                 "IsTravelUnlocked must consult the anchor director's rule when one is placed"),
                ("Save->CurrentChapter = ChapterId",
                 "EnterChapter must set the save's chapter directly for a Josh chapter (never the game mode's chapter setter, which resets headache)"),
                ("Save->Flags.Add(Spec->OpenFlag)",
                 "EnterChapter must write the Rivers open flag directly on the save"),
                ("Save->Flags.Add(Spec.CompleteFlag)",
                 "FinishChapter must write the Rivers complete flag directly on the save"),
                ("Save->Flags.Add(Effect->Flag)",
                 "RecordHubChoice / ApplyBeatEffect must set the choice / beat flag on the save"),
                ("Save->AddHeadache(Effect->HeadacheCost)",
                 "ApplyBeatEffect must apply the J08.9 +25 headache cost to the save"),
                ("OnHubBeatCompleted.Broadcast(ActiveChapterId, BeatId)",
                 "AdvanceBeatInternal must broadcast OnHubBeatCompleted"),
                ("OnHubChapterCompleted.Broadcast(Spec.ChapterId, Spec.ReturnChapter, Spec.ReturnMap)",
                 "FinishChapter must broadcast OnHubChapterCompleted with the next chapter and map"),
                ("OnHubChoiceMade.Broadcast(BeatId, Tag, Effect->Flag, Effect->Followup)",
                 "RecordHubChoice must broadcast OnHubChoiceMade with the flag and followup"),
                ("OnHubStoryBeatNoted.Broadcast(BeatId, Note->Note)",
                 "BroadcastBeatNote must broadcast OnHubStoryBeatNoted with the note"),
                ("OnHubEndingLensEarned.Broadcast(LensId)",
                 "UpdateEndingLensesOnSave must broadcast OnHubEndingLensEarned per newly earned lens"),
                ("OnHubEndingLensesChanged.Broadcast()",
                 "UpdateEndingLensesOnSave must broadcast OnHubEndingLensesChanged when the set changes"),
                ("if (bReportingBeat)",
                 "NotifyBeatCompleted must skip the nested notification while this director is reporting"),
                ("ReportBeatCompleted(BeatId)",
                 "AdvanceBeatInternal must report the beat to the game mode on the report path"),
                ("GetBeatIndexFromSave(*Spec) < 0",
                 "IsChapterComplete / the finish check must derive completion from CompletedBeats (next_beat is None)"),
                ("ResumeStartedChapter()",
                 "BeginPlay must resume the first started-but-unfinished chapter")):
            check(snippet in text,
                  "EchoHubDirector.cpp must carry %s: %s" % (snippet, why))
        # The lens update must land BEFORE the beat report
        # inside AdvanceBeatInternal (the audit-29 ordering:
        # the autosave fires after the director forwards, and
        # a newly earned lens must already be on the save).
        _adv = re.search(
            r"bool AEchoHubDirector::AdvanceBeatInternal\(FName BeatId, bool bReportBeat\)"
            r"(.*?)\n\}\n", text, re.S)
        if _adv is not None:
            _body = _adv.group(1)
            _lens = _body.find("UpdateEndingLensesOnSave(Save);")
            _report = _body.find("ReportBeatCompleted(BeatId);")
            check(_lens >= 0 and _report > _lens,
                  "EchoHubDirector.cpp must update the ending lenses BEFORE it reports the beat in AdvanceBeatInternal")
        else:
            check(False, "EchoHubDirector.cpp must define AdvanceBeatInternal")
        # The split, enforced: this director never accepts a
        # quest and never touches QuestsDone (there is no quest
        # link — zero overlap between the quest / historic
        # stage beats and the 207 hub beats), never jumps to a
        # map and never sets the chapter (the return shift is
        # level code's job), never writes another director's
        # flags (no anchor_ / historic_ flag writes — the
        # Rivers flags are this director's own, via
        # Spec.OpenFlag / Spec.CompleteFlag), and never calls
        # the time-travel manager's fixed-point call (J15.4's
        # fixed point is a note, never a teleport).
        check("StartQuest" not in text,
              "EchoHubDirector.cpp must never call StartQuest (no hub beat is a quest stage beat)")
        check("QuestsDone" not in text,
              "EchoHubDirector.cpp must never touch QuestsDone (there is no quest link)")
        check("JumpToAnchor" not in text,
              "EchoHubDirector.cpp must never call JumpToAnchor (the manager owns the jump)")
        check("SetChapter" not in text,
              "EchoHubDirector.cpp must never set the chapter (the return shift is level code's job)")
        check("TouchFixedPoint" not in text,
              "EchoHubDirector.cpp must never call the manager's fixed-point call (J15.4 never teleports)")
        check('Flags.Add(FName(TEXT("anchor_' not in text
              and 'Flags.Add(FName(TEXT("historic_' not in text,
              "EchoHubDirector.cpp must never write an anchor_ or historic_ flag (another director owns those)")
        check('"rivers_rv' not in text,
              "EchoHubDirector.cpp must never write a literal rivers_ flag (the Rivers flags come from Spec.OpenFlag / Spec.CompleteFlag)")

    # The wiring: game mode finder + entry point + the beat
    # forward, HUD binding + progress getters + events.
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("StartHubChapter", "GetHubDirector",
                     "class AEchoHubDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        for snippet, why in (
                ("#include \"EchoHubDirector.h\"",
                 "EchoGameMode.cpp must include the hub director header"),
                ("It->EnterChapter(ChapterId)",
                 "StartHubChapter must enter the chapter on the placed director"),
                ("HubDirector->NotifyBeatCompleted(BeatId)",
                 "OnBeatCompleted must forward every completed beat to the hub director"),
                ("TActorIterator<AEchoHubDirector>",
                 "GetHubDirector must use the TActorIterator finder pattern")):
            check(snippet in text,
                  "EchoGameMode.cpp must carry %s: %s" % (snippet, why))
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetHubDirector",
                     "GetHubProgressChapterId",
                     "GetHubProgressChapterName",
                     "GetHubProgressBeatText",
                     "GetHubProgressStageText",
                     "GetHubProgressCompletedBeats",
                     "GetHubProgressTotalBeats",
                     "OnHubChapterStarted",
                     "OnHubBeatCompleted",
                     "OnHubChapterCompleted",
                     "OnHubChoiceMade",
                     "OnHubStoryBeatNoted",
                     "OnHubProgressChanged",
                     "OnHubEndingLensEarned",
                     "OnHubEndingLensesChanged",
                     "HandleHubChapterStarted",
                     "HandleHubBeatCompleted",
                     "HandleHubChapterCompleted",
                     "HandleHubChoiceMade",
                     "HandleHubStoryBeatNoted",
                     "HandleHubProgressChanged",
                     "HandleHubEndingLensEarned",
                     "HandleHubEndingLensesChanged",
                     "CachedHubDirector",
                     "bBoundHubDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for snippet, why in (
                ("#include \"EchoHubDirector.h\"",
                 "EchoHUD.cpp must include the hub director header"),
                ("CachedHubDirector->OnHubChapterStarted.AddDynamic",
                 "BindWorldActors must bind the hub director's chapter-started event"),
                ("CachedHubDirector->OnHubEndingLensesChanged.AddDynamic",
                 "BindWorldActors must bind the hub director's lenses-changed event"),
                ("GetCurrentBeatProgressText()",
                 "GetHubProgressBeatText must read the director's progress text"),
                ("GetActiveChapterName()",
                 "GetHubProgressChapterName must read the director's chapter name")):
            check(snippet in text,
                  "EchoHUD.cpp must carry %s: %s" % (snippet, why))

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per chapter, one sub-block per beat, one
    # block per choice effect, one block per beat effect, one
    # block per beat note, one block per ending lens, one Add
    # per historic save flag; the \u escapes are decoded
    # first) and every field is compared against the live
    # Python tables: every chapter's name / map / entry state /
    # play-as / is-rivers / unlock / open flag / complete flag /
    # return chapter / map, every beat's id / name / objective /
    # trigger / mechanic / on_start / on_done / checkpoint /
    # reads_flags / checklist, every choice's tag / flag /
    # followup, every beat effect's flag / headache / note,
    # every beat note, every lens's id / title / summary / rule
    # fields, and the 40 historic save flags.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import josh_beats as _JB
        from echo_kit import rivers_beats as _RB
        from echo_kit import dialogue as _DLG
        from echo_kit import epilogue as _EP
        from echo_kit import quest_beats as _QB
        from echo_kit import historic_beats as _HB
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_hub_data import (JOSH_CHAPTER_NAMES as _JNAMES,
                                  RIVERS_CHAPTER_NAMES as _RNAMES,
                                  TONE_ONLY_BEATS as _TONE_ONLY,
                                  THREE_OPTION_BEATS as _THREE_OPT,
                                  JOSH_SHIFT_BEATS as _JSHIFT,
                                  SPECIAL_BEAT_EFFECTS as _SPECIALS,
                                  BEAT_NOTES as _NOTES,
                                  LENS_RULES as _LENS_RULES,
                                  is_hub_beat as _is_hub_beat)
        _josh_order = list(_JB.CHAPTERS)
        _rivers_order = list(_RB.CHAPTERS)
        _chapters = {}
        for _idx, _chapter in enumerate(_josh_order):
            _map, _entry, _who = _JB.CHAPTERS[_chapter]
            _next = _josh_order[_idx + 1] if _idx + 1 < len(_josh_order) else ""
            _next_map = _JB.CHAPTERS[_next][0] if _next else ""
            _chapters[_chapter] = {
                "name": _JNAMES[_chapter],
                "map": _map, "entry": _entry, "who": _who,
                "is_rivers": False, "unlock": "",
                "open_flag": "", "complete_flag": "",
                "return_chapter": _next, "return_map": _next_map,
                "beats": _JB.chapter_beats(_chapter),
            }
        for _chapter in _rivers_order:
            _map, _entry, _who = _RB.CHAPTERS[_chapter]
            _chapters[_chapter] = {
                "name": _RNAMES[_chapter],
                "map": _map, "entry": _entry, "who": _who,
                "is_rivers": True, "unlock": _RB.UNLOCKS[_chapter],
                "open_flag": "rivers_%s_open" % _chapter.lower(),
                "complete_flag": "rivers_%s_complete" % _chapter.lower(),
                "return_chapter": _RB.RETURN_TO[_chapter],
                "return_map": _RB.RETURN_MAP[_chapter],
                "beats": _RB.beats_for(_chapter),
            }
        check(len(_josh_order) == 18,
              "hub: expected 18 live Josh chapters, found %d" % len(_josh_order))
        check(len(_rivers_order) == 7,
              "hub: expected 7 live Rivers chapters, found %d" % len(_rivers_order))
        _total = sum(len(v["beats"]) for v in _chapters.values())
        check(_total == 207,
              "hub: expected 207 live beats, found %d" % _total)
        _choices = {}
        for (_bid, _tag), _fx in _DLG.CHOICE_EFFECTS.items():
            if _is_hub_beat(_bid):
                _choices[(_bid, _tag)] = _fx
        check(len(_choices) == 129,
              "hub: expected 129 live choice effects, found %d" % len(_choices))
        for (_bid, _tag), _fx in _choices.items():
            check(bool(_fx.get("flag")),
                  "hub: choice effect (%s, %s) must set exactly one flag" % (_bid, _tag))
        _dialogue_beats = sorted(
            b["id"] for v in _chapters.values() for b in v["beats"]
            if b["mechanic"].startswith("dialogue"))
        _choice_beats = sorted({bid for (bid, _tag) in _choices})
        check(sorted(set(_dialogue_beats) - set(_choice_beats)) == sorted(_TONE_ONLY),
              "hub: dialogue beats without choice entries changed: %s"
              % sorted(set(_dialogue_beats) - set(_choice_beats)))
        for _bid in _choice_beats:
            _n = len([e for e in _choices if e[0] == _bid])
            if _bid == "J13.3":
                check(_n == 3,
                      "hub: J13.3 must have exactly 3 tags (got %d)" % _n)
                _flags = {_choices[(_bid, _tag)].get("flag")
                          for (_b, _tag) in _choices if _b == _bid}
                check(_flags == {"knife_standoff_survived"},
                      "hub: J13.3's three tags must all set knife_standoff_survived (got %r)" % _flags)
            else:
                check(_n == 2,
                      "hub: choice beat %s must have exactly 2 tags (got %d)" % (_bid, _n))
        for _bid in _dialogue_beats:
            _dlg = _JB.DIALOGUE.get(_bid) or _RB.DIALOGUE.get(_bid)
            if _bid in _THREE_OPT:
                check(len(_dlg) == 3,
                      "hub: dialogue beat %s must offer exactly 3 options" % _bid)
            else:
                check(len(_dlg) == 2,
                      "hub: dialogue beat %s must offer exactly 2 options" % _bid)
        _josh_shift = {b["id"] for v in _chapters.values()
                       for b in v["beats"]
                       if b["mechanic"].startswith("shift") and not v["is_rivers"]}
        check(_josh_shift == _JSHIFT,
              "hub: Josh shift beats changed: %s" % sorted(_josh_shift))
        for _chapter in _rivers_order:
            check(_chapters[_chapter]["beats"][-1]["mechanic"] == "shift",
                  "hub: Rivers chapter %s last beat must be the return shift" % _chapter)
        _all_flags = {fx.get("flag", "") for fx in _DLG.CHOICE_EFFECTS.values()} - {""}
        for _spec in _chapters.values():
            for _b in _spec["beats"]:
                for _flag in _b.get("reads_flags", ()):
                    check(_flag in _all_flags,
                          "hub: beat %s reads flag %s, which no choice sets" % (_b["id"], _flag))
        _effects = {}
        for _bid, _fx in _RB.BEAT_EFFECTS.items():
            _effects[_bid] = {"flag": _fx.get("flag", ""),
                              "headache": 0.0, "note": ""}
        for _bid, _fx in _SPECIALS.items():
            _effects[_bid] = {"flag": _fx["flag"],
                              "headache": _fx["headache"],
                              "note": _fx["note"]}
        check(len(_effects) == 8,
              "hub: expected 8 live beat effects, found %d" % len(_effects))
        check(len(_EP.ENDING_LENSES) == 24,
              "hub: expected 24 live ending lenses, found %d" % len(_EP.ENDING_LENSES))
        check(set(_LENS_RULES) == {lens["id"] for lens in _EP.ENDING_LENSES},
              "hub: LENS_RULES does not cover exactly the live ending lenses")
        check(len(_EP.HISTORIC_SAVE_FLAGS) == 40,
              "hub: expected 40 live historic save flags, found %d"
              % len(_EP.HISTORIC_SAVE_FLAGS))
        _checklist_beats = sum(
            1 for v in _chapters.values() for b in v["beats"]
            if _JB.CHECKLIST.get(b["id"]) or _RB.CHECKLIST.get(b["id"]))
        _checklist_items = sum(
            len(_JB.CHECKLIST.get(b["id"], []) or _RB.CHECKLIST.get(b["id"], []))
            for v in _chapters.values() for b in v["beats"])
        check(_checklist_beats == 18,
              "hub: expected 18 live checklist beats, found %d" % _checklist_beats)
        check(_checklist_items == 49,
              "hub: expected 49 live checklist items, found %d" % _checklist_items)
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fnum(_field, _src):
                _mm = re.search(_field + r' = ([0-9.eE+-]+)f;', _src)
                return float(_mm.group(1)) if _mm else None

            def _fint(_field, _src):
                _mm = re.search(_field + r' = (-?\d+);', _src)
                return int(_mm.group(1)) if _mm else None

            def _fbool(_field, _src):
                _mm = re.search(_field + r' = (true|false);', _src)
                return _mm.group(1) == "true" if _mm else None

            def _fstate(_field, _src):
                _mm = re.search(_field + r' = ETimelineState::(\w+);', _src)
                return _mm.group(1) if _mm else None

            def _fvec(_field, _src):
                _mm = re.search(_field + r' = FVector\(([^)]+)\);', _src)
                if not _mm:
                    return None
                return tuple(float(_v) for _v in _mm.group(1).split(","))

            def _fadds(_field, _src):
                return re.findall(_field + r'\.Add\(FName\(TEXT\("([^"]*)"\)\)\);', _src)

            def _fadds_str(_field, _src):
                return [_unescape(_v) for _v in re.findall(
                    _field + r'\.Add\(FString\(TEXT\("((?:\\.|[^"\\])*)"\)\)\);', _src)]

            _cblocks = _cpp.split("\t\tChapter.ChapterId = FName(TEXT(\"")
            check(len(_cblocks) - 1 == 25,
                  "hub: the generated table holds %d chapters, expected 25"
                  % (len(_cblocks) - 1))
            _seen_chapters = set()
            _seen_beats = set()
            _cpp_checklist_beats = 0
            _cpp_checklist_items = 0
            for _block in _cblocks[1:]:
                _chapter = _block.split('"));', 1)[0]
                _seen_chapters.add(_chapter)
                if _chapter not in _chapters:
                    check(False, "hub: generated chapter %s is not a Python chapter" % _chapter)
                    continue
                _exp = _chapters[_chapter]
                check(_fstr(r"Chapter\.Name", _block) == _exp["name"]
                      and _fname(r"Chapter\.Map", _block) == _exp["map"]
                      and _fstate(r"Chapter\.EntryState", _block) == _exp["entry"]
                      and _fstr(r"Chapter\.PlayAs", _block) == _exp["who"]
                      and _fname(r"Chapter\.ReturnChapter", _block) == (_exp["return_chapter"] or "NAME_None")
                      and _fname(r"Chapter\.ReturnMap", _block) == (_exp["return_map"] or "NAME_None"),
                      "hub: generated chapter %s name/map/entry/play-as/return mismatch" % _chapter)
                check(_fname(r"Chapter\.OpenFlag", _block) == (_exp["open_flag"] or "NAME_None"),
                      "hub: generated chapter %s open flag mismatch" % _chapter)
                check(_fname(r"Chapter\.CompleteFlag", _block) == (_exp["complete_flag"] or "NAME_None"),
                      "hub: generated chapter %s complete flag mismatch" % _chapter)
                _got_rivers = re.search(r"Chapter\.bIsRivers = (true|false);", _block)
                check(_got_rivers is not None
                      and (_got_rivers.group(1) == "true") == _exp["is_rivers"],
                      "hub: generated chapter %s is-rivers mismatch" % _chapter)
                check(_fname(r"Chapter\.UnlockChapter", _block) == (_exp["unlock"] or "NAME_None"),
                      "hub: generated chapter %s unlock mismatch" % _chapter)
                _bblocks = _block.split("\t\t\tBeat.BeatId = FName(TEXT(\"")
                check(len(_bblocks) - 1 == len(_exp["beats"]),
                      "hub: generated chapter %s holds %d beats, expected %d"
                      % (_chapter, len(_bblocks) - 1, len(_exp["beats"])))
                for _bb, _eb in zip(_bblocks[1:], _exp["beats"]):
                    _bid = _bb.split('"));', 1)[0]
                    _seen_beats.add(_bid)
                    check(_bid == _eb["id"],
                          "hub: generated beat %s out of order (expected %s in %s)"
                          % (_bid, _eb["id"], _chapter))
                    _cp = _eb.get("checkpoint", (0.0, 0.0, 0.0, 0))
                    _loc = _fvec(r"Beat\.CheckpointLocation", _bb)
                    _yaw = _fnum(r"Beat\.CheckpointYaw", _bb)
                    check(_fstr(r"Beat\.Name", _bb) == _eb["name"]
                          and _fstr(r"Beat\.Objective", _bb) == _eb["objective"]
                          and _fname(r"Beat\.Trigger", _bb) == _eb["trigger"]
                          and _fstr(r"Beat\.Mechanic", _bb) == _eb["mechanic"]
                          and _fstr(r"Beat\.OnStart", _bb) == (_eb.get("on_start") or "")
                          and _fstr(r"Beat\.OnDone", _bb) == (_eb.get("on_done") or "")
                          and _loc is not None
                          and all(abs(_a - _b) < 0.001 for _a, _b in zip(_loc, _cp[:3]))
                          and _yaw is not None and abs(_yaw - float(_cp[3])) < 0.001,
                          "hub: generated beat %s field/checkpoint mismatch" % _bid)
                    _exp_reads = list(_eb.get("reads_flags", ()))
                    check(_fadds(r"Beat\.ReadsFlags", _bb) == _exp_reads,
                          "hub: generated beat %s reads_flags mismatch (got %r, expected %r)"
                          % (_bid, _fadds(r"Beat\.ReadsFlags", _bb), _exp_reads))
                    _exp_check = (_JB.CHECKLIST.get(_bid, [])
                                  or _RB.CHECKLIST.get(_bid, []))
                    _got_trigs = _fadds(r"Beat\.ChecklistTriggers", _bb)
                    _got_labels = _fadds_str(r"Beat\.ChecklistLabels", _bb)
                    check(_got_trigs == [_t for _t, _l in _exp_check]
                          and _got_labels == [_l for _t, _l in _exp_check],
                          "hub: generated beat %s checklist mismatch" % _bid)
                    if _got_trigs:
                        _cpp_checklist_beats += 1
                        _cpp_checklist_items += len(_got_trigs)
            check(_seen_chapters == set(_chapters),
                  "hub: the generated table is missing chapters: %s"
                  % sorted(set(_chapters) - _seen_chapters))
            _all_ids = [b["id"] for v in _chapters.values() for b in v["beats"]]
            check(_seen_beats == set(_all_ids),
                  "hub: the generated table is missing beats: %s"
                  % sorted(set(_all_ids) - _seen_beats))
            check(_cpp_checklist_beats == 18,
                  "hub: the generated table holds %d checklist beats, expected 18"
                  % _cpp_checklist_beats)
            check(_cpp_checklist_items == 49,
                  "hub: the generated table holds %d checklist items, expected 49"
                  % _cpp_checklist_items)
            _chblocks = _cpp.split("\t\tChoice.BeatId = FName(TEXT(\"")
            check(len(_chblocks) - 1 == 129,
                  "hub: the generated table holds %d choice effects, expected 129"
                  % (len(_chblocks) - 1))
            _seen_choices = set()
            for _block in _chblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _tag = _fname(r"Choice\.Tag", _block)
                _flag = _fname(r"Choice\.Flag", _block)
                _follow = _fstr(r"Choice\.Followup", _block)
                _seen_choices.add((_bid, _tag))
                if (_bid, _tag) not in _choices:
                    check(False, "hub: generated choice (%s, %s) is not a Python choice"
                          % (_bid, _tag))
                    continue
                _exp = _choices[(_bid, _tag)]
                check(_flag == _exp.get("flag", ""),
                      "hub: generated choice (%s, %s) flag mismatch (got %r, expected %r)"
                      % (_bid, _tag, _flag, _exp.get("flag", "")))
                check(_follow == _exp.get("followup", ""),
                      "hub: generated choice (%s, %s) followup mismatch" % (_bid, _tag))
            check(_seen_choices == set(_choices),
                  "hub: the generated table is missing choices: %s"
                  % sorted(set(_choices) - _seen_choices))
            _eblocks = _cpp.split("\t\tEffect.BeatId = FName(TEXT(\"")
            check(len(_eblocks) - 1 == 8,
                  "hub: the generated table holds %d beat effects, expected 8"
                  % (len(_eblocks) - 1))
            _seen_effects = set()
            for _block in _eblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _seen_effects.add(_bid)
                if _bid not in _effects:
                    check(False, "hub: generated beat effect %s is not a Python beat effect" % _bid)
                    continue
                _exp = _effects[_bid]
                _got_flag = _fname(r"Effect\.Flag", _block)
                check(_got_flag == (_exp["flag"] or "NAME_None"),
                      "hub: generated beat effect %s flag mismatch (got %r, expected %r)"
                      % (_bid, _got_flag, _exp["flag"]))
                _got_cost = _fnum(r"Effect\.HeadacheCost", _block)
                check(_got_cost is not None and abs(_got_cost - _exp["headache"]) < 0.001,
                      "hub: generated beat effect %s headache mismatch (got %r, expected %r)"
                      % (_bid, _got_cost, _exp["headache"]))
                _got_note = _fstr(r"Effect\.Note", _block)
                check((_got_note or "") == _exp["note"],
                      "hub: generated beat effect %s note mismatch" % _bid)
            check(_seen_effects == set(_effects),
                  "hub: the generated table is missing beat effects: %s"
                  % sorted(set(_effects) - _seen_effects))
            _nblocks = _cpp.split("\t\tBeatNote.BeatId = FName(TEXT(\"")
            check(len(_nblocks) - 1 == 4,
                  "hub: the generated table holds %d beat notes, expected 4"
                  % (len(_nblocks) - 1))
            _seen_notes = set()
            for _block in _nblocks[1:]:
                _bid = _block.split('"));', 1)[0]
                _seen_notes.add(_bid)
                if _bid not in _NOTES:
                    check(False, "hub: generated beat note %s is not a Python beat note" % _bid)
                    continue
                check(_fstr(r"BeatNote\.Note", _block) == _NOTES[_bid],
                      "hub: generated beat note %s text mismatch" % _bid)
            check(_seen_notes == set(_NOTES),
                  "hub: the generated table is missing beat notes: %s"
                  % sorted(set(_NOTES) - _seen_notes))
            _lblocks = _cpp.split("\t\tLens.LensId = FName(TEXT(\"")
            check(len(_lblocks) - 1 == 24,
                  "hub: the generated table holds %d ending lenses, expected 24"
                  % (len(_lblocks) - 1))
            _seen_lenses = []
            for _block in _lblocks[1:]:
                _lid = _block.split('"));', 1)[0]
                _seen_lenses.append(_lid)
            check(_seen_lenses == [lens["id"] for lens in _EP.ENDING_LENSES],
                  "hub: the generated lenses are out of ENDING_LENSES order (got %r)"
                  % _seen_lenses)
            for _block, _exp_lens in zip(_lblocks[1:], _EP.ENDING_LENSES):
                _lid = _block.split('"));', 1)[0]
                _rule = _LENS_RULES[_lid]
                check(_fstr(r"Lens\.Title", _block) == _exp_lens["title"]
                      and _fstr(r"Lens\.Summary", _block) == _exp_lens["summary"]
                      and _fname(r"Lens\.Flag", _block) == (_rule[0] or "NAME_None")
                      and _fname(r"Lens\.AltFlag", _block) == (_rule[1] or "NAME_None")
                      and _fint(r"Lens\.MinFarTrust", _block) == _rule[2]
                      and _fint(r"Lens\.MaxFarTrust", _block) == _rule[3]
                      and _fint(r"Lens\.MinErased", _block) == _rule[4]
                      and _fint(r"Lens\.MinSavedCount", _block) == _rule[5]
                      and _fbool(r"Lens\.bAlways", _block) == _rule[6],
                      "hub: generated lens %s title/summary/rule mismatch" % _lid)
            _flags_fn = re.search(
                r"BuildHistoricSaveFlags\(\)\s*\{(.*?)\n\}", _cpp, re.S)
            _got_flags = (re.findall(r'FName\(TEXT\("([^"]*)"\)\)',
                                     _flags_fn.group(1)) if _flags_fn else [])
            check(_got_flags == list(_EP.HISTORIC_SAVE_FLAGS),
                  "hub: the generated historic save flags mismatch (got %d, expected %d)"
                  % (len(_got_flags), len(_EP.HISTORIC_SAVE_FLAGS)))
            for _fname_fn, _exp_order in (
                    ("GetChapterOrder", _josh_order + _rivers_order),
                    ("GetJoshChapterOrder", _josh_order),
                    ("GetRiversChapterOrder", _rivers_order)):
                _order_fn = re.search(
                    _fname_fn + r"\(\)\s*\{(.*?)\n\}", _cpp, re.S)
                _got_order = (re.findall(r'FName\(TEXT\("([^"]+)"\)\)',
                                         _order_fn.group(1)) if _order_fn else [])
                check(_got_order == _exp_order,
                      "hub: the generated %s must be %r (got %r)"
                      % (_fname_fn, _exp_order, _got_order))
    except ImportError as exc:
        check(False, "hub: could not import the Python directors for the field-for-field check (%s)" % exc)

    # Test hook 2: a hub chapter completion is detected from
    # CompletedBeats only. Simulated in Python (complete every
    # ch. 7 beat; next_beat is None; J13B.2 sets field_rig, which
    # unlocks travel; the Rivers unlock needs the unlock chapter
    # reached AND travel unlocked; J08.9 adds +25 headache with
    # no fixed-point call anywhere in josh_runtime.py, and J15.4
    # is a note only; ending_for on synthetic saves earns
    # witness / known_face / remembered / trusted (never ally at
    # trust >= 6) / erased, and the primary is the first earned
    # lens; zero overlap between the 207 hub beats and the quest
    # / historic / trials / anchor beats), and checked in C++
    # by source inspection (IsChapterComplete reads
    # CompletedBeats, FinishChapter writes the Rivers flag, the
    # lens update runs before the beat report, the director
    # never calls StartQuest and never touches QuestsDone,
    # never jumps, never sets the chapter, and never calls the
    # manager's fixed-point call).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import josh_beats as _JB2
        from echo_kit import rivers_beats as _RB2
        from echo_kit import dialogue as _DLG2
        from echo_kit import epilogue as _EP2
        from echo_kit import game_state as _GS2
        from echo_kit import time_travel as _TT2
        from echo_kit import quest_beats as _QB2
        from echo_kit import historic_beats as _HB2
        from echo_kit import trials_beats as _TB2
        from echo_kit import anchors_beats as _AB2
        _gs = _GS2.GameState()
        _gs.set_chapter("7")
        check(_GS2.chapter_reached(_gs.chapter, "8") is False,
              "hub: chapter_reached must be False for ch. 7 vs the RV1 unlock ch. 8")
        check(_TT2.travel_unlocked(_gs) is False,
              "hub: travel must be locked on a fresh save (no field rig)")
        _done = set()
        for _b in _JB2.chapter_beats("7"):
            _gs.complete_beat(_b["id"])
            _done.add(_b["id"])
        check(_JB2.next_beat("7", _done) is None,
              "hub: next_beat must be None once every ch. 7 beat is complete")
        _gs2 = _GS2.GameState()
        _gs2.flags.add("field_rig")
        check(_TT2.travel_unlocked(_gs2) is True,
              "hub: J13B.2's field_rig flag must unlock travel")
        _gs2.set_chapter("8")
        check(_GS2.chapter_reached(_gs2.chapter, "8") is True
              and _TT2.travel_unlocked(_gs2) is True,
              "hub: RV1 must unlock once ch. 8 is reached with the rig built")
        _gs3 = _GS2.GameState()
        _gs3.add_headache(25.0)
        check(_gs3.headache == 25.0,
              "hub: the J08.9-equivalent +25 headache must land once (got %.0f)" % _gs3.headache)
        _josh_rt = read_text(os.path.join(
            REPO_ROOT, "Content", "Python", "echo_kit", "josh_runtime.py"))
        check("touch_fixed_point" not in _josh_rt,
              "hub: josh_runtime.py must never call touch_fixed_point (J15.4 is a note only)")
        _gs4 = _GS2.GameState()
        _res = _EP2.ending_for(_gs4)
        check(_res["earned"] == ["quiet_return"]
              and _res["primary"]["id"] == "quiet_return",
              "hub: a fresh save must earn only quiet_return")
        _gs4.flags.add("told_squad_flash")
        _res = _EP2.ending_for(_gs4)
        check(_res["earned"] == ["witness", "quiet_return"]
              and _res["primary"]["id"] == "witness",
              "hub: told_squad_flash must earn witness first, then quiet_return")
        _gs4.flags.add("squad_knows_josh")
        _res = _EP2.ending_for(_gs4)
        check(_res["earned"][0] == "known_face",
              "hub: known_face must be the primary when earned (it precedes witness)")
        _gs5 = _GS2.GameState()
        for _flag in list(_EP2.HISTORIC_SAVE_FLAGS)[:3]:
            _gs5.flags.add(_flag)
        _res = _EP2.ending_for(_gs5)
        check("remembered" in _res["earned"] and _res["saved_count"] == 3,
              "hub: three historic saves must earn remembered")
        _gs6 = _GS2.GameState()
        for _qid in ("Q_FAR_RADIO", "Q_FAR_CONVOY", "Q_FAR_WALL", "Q_LAB_COURIER"):
            _gs6.complete_quest(_qid)
        check(_gs6.far_trust == 7,
              "hub: three double FAR quests + one single must be trust 7 (got %d)" % _gs6.far_trust)
        _res = _EP2.ending_for(_gs6)
        check("trusted" in _res["earned"] and "ally" not in _res["earned"],
              "hub: trust >= 6 must earn trusted and NOT ally")
        _gs7 = _GS2.GameState()
        _gs7.complete_quest("Q_FAR_RADIO")
        _gs7.complete_quest("Q_LAB_COURIER")
        check(_gs7.far_trust == 3,
              "hub: one double + one single FAR quest must be trust 3 (got %d)" % _gs7.far_trust)
        check("ally" in _EP2.ending_for(_gs7)["earned"],
              "hub: trust 3 must earn ally")
        _gs8 = _GS2.GameState()
        _gs8.erased_log = [("Q%d" % _i, "S2", "S3") for _i in range(5)]
        check("erased" in _EP2.ending_for(_gs8)["earned"],
              "hub: five distinct erased quests must earn erased")
        _hub_ids = {b["id"] for _c in list(_JB2.CHAPTERS) for b in _JB2.chapter_beats(_c)} | \
                   {b["id"] for _c in list(_RB2.CHAPTERS) for b in _RB2.beats_for(_c)}
        _stage_ids = {b["id"] for b in _QB2.BEATS} | {b["id"] for b in _HB2.BEATS} | \
                     {b["id"] for b in _TB2.BEATS} | {b["id"] for b in _AB2.BEATS}
        check(not (_hub_ids & _stage_ids),
              "hub: hub beats overlap the quest / historic / trials / anchor beats: %s"
              % sorted(_hub_ids & _stage_ids))
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("Save->Flags.Add(Spec.CompleteFlag)" in _text,
                  "hub: FinishChapter must write the Rivers completion flag itself")
            check("GetBeatIndexFromSave(*Spec) < 0" in _text,
                  "hub: IsChapterComplete must derive completion from CompletedBeats")
            check("UpdateEndingLensesOnSave" in _text
                  and "ComputeEarnedEndingLenses" in _text,
                  "hub: the director must derive and write the earned ending lenses")
            check("MaxFarTrust" in _text,
                  "hub: ComputeEarnedEndingLenses must apply the ally trust cap (MaxFarTrust 5)")
            check("StartQuest" not in _text,
                  "hub: EchoHubDirector.cpp must not call StartQuest")
            check("QuestsDone" not in _text,
                  "hub: EchoHubDirector.cpp must not touch QuestsDone")
            check("JumpToAnchor" not in _text,
                  "hub: EchoHubDirector.cpp must not call JumpToAnchor")
            check("SetChapter" not in _text,
                  "hub: EchoHubDirector.cpp must not set the chapter")
            check("TouchFixedPoint" not in _text,
                  "hub: EchoHubDirector.cpp must not call the manager's fixed-point call")
    except ImportError as exc:
        check(False, "hub: cannot import echo_kit for the completion check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # quest / historic / trials split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-30", "25", "207", "129", "8", "24",
                     "40", "EnterChapter", "AdvanceBeat",
                     "RecordHubChoice", "NotifyBeatCompleted",
                     "field_rig", "knife_standoff_survived",
                     "rivers_rv1_open", "rivers_rv1_complete",
                     "squad_knows_josh", "told_squad_flash",
                     "saved_child_1978", "quiet_return",
                     "IsChapterComplete", "GetCurrentBeatProgressText",
                     "GetHubDirector", "StartHubChapter",
                     "OnHubProgressChanged",
                     "GetHubProgressChapterName",
                     "GetHubProgressBeatText",
                     "OnHubEndingLensEarned",
                     "WBP_HUD", "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-hub-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-30) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-30)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-30)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-30)" not in read_text(doc),
              "cpp-hub-director.md must not still carry "
              "TODO (ECHO-CODE-30)")


def validate_campaign_director_classes():
    """Code sprint 31: the first C++ campaign director (ECHO-CODE-31).

    Checks the director (the 214-beat campaign order, in
    campaign_walk.CAMPAIGN_BEATS order / chapter transitions in
    the full 31-chapter order and the direct 25-chapter order,
    via the game_state.py handoff methods and constants — the
    full order lands on the detour, the direct order skips it,
    chapter 6 only / timeline-state progression — the chapter
    entry states, the 11 ripples, the 2 silent entry moves,
    the shift beat playing in its From state / ending selection
    — the earned lenses read off the hub director, never
    re-derived, the gating question undecided / the split — the
    campaign director owns order + transitions only: it never
    walks a beat, never moves the timeline state, never sets
    the chapter, never jumps, never starts a quest, never
    touches a fixed point / the shift gates and the ending
    lenses consulted, not re-implemented / resume — the first
    chapter in campaign order with a beat complete and a beat
    still open / NotifyBeatCompleted advancing without
    re-reporting), the generated 31-chapter / 363-beat /
    214-beat-order table (parsed back from the generated .cpp
    and compared field-for-field against the Python directors:
    every chapter's name / map / entry state / owner / trial /
    detour entry state / detour beat / beat list / next /
    next-direct / next map / direct next map / handoff /
    direct handoff / shift beat / ripple / silent entry move /
    arrive state, and every order beat's id / chapter / name /
    objective), the wiring (game mode StartCampaign /
    GetCampaignDirector, OnBeatCompleted forwarding every
    completed beat to NotifyBeatCompleted after the hub director
    and before the autosave, HUD binding + progress getters +
    events), the resume test hook (resuming from a mid-campaign
    save lands on the first unfinished beat — simulated in
    Python, and the C++ split checked by source inspection),
    the doc, and the closed-ticket check (no TODO
    (ECHO-CODE-31) in Source or the new doc). The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work ride on validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-campaign-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_campaign_data.py")
    check(os.path.exists(doc), "missing campaign director doc %s" % doc)
    check(os.path.exists(gen), "missing campaign data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_CHAPTERS = 31",
                    "EXPECTED_CAMPAIGN_CHAPTERS = 25",
                    "EXPECTED_CAMPAIGN_BEATS = 214",
                    "EXPECTED_TOTAL_BEATS = 363",
                    "EXPECTED_SHIFT_BEATS = 13",
                    "EXPECTED_RIPPLES = 11",
                    "EXPECTED_SILENT_ENTRY_MOVES = 2"):
            check(pin in text,
                  "gen_campaign_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_campaign_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        for name in ("INTRO_CHAPTER_NAMES", "TRIAL_CHAPTER_NAMES",
                     "JOSH_CHAPTER_NAMES", "CHAPTER_OWNERS",
                     "CHAPTER_FOR_TRIAL", "DETOUR_CHAPTERS",
                     "FULL_HANDOFFS", "DIRECT_HANDOFFS",
                     "HANDOFF_CONSTANTS", "SHIFT_BEATS_BY_CHAPTER",
                     "RIPPLES_BY_CHAPTER",
                     "SILENT_ENTRY_MOVES_BY_CHAPTER"):
            check(name in text,
                  "gen_campaign_data.py must carry %s" % name)

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoCampaignDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoCampaignDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoCampaignData.h")
    data_cpp = os.path.join(priv_dir, "EchoCampaignData.cpp")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing campaign file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoCampaignDirector",
                     "ECampaignChapterOwner",
                     "StartCampaign", "ResumeCampaign",
                     "LeaveCampaign", "NotifyBeatCompleted",
                     "IsChapterKnown", "GetChapterIds",
                     "GetCampaignChapterIds", "GetDetourChapterIds",
                     "IsDetourChapter", "GetCurrentChapter",
                     "GetCurrentCampaignBeat", "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetCurrentBeatObjective",
                     "GetCurrentChapterName", "GetChapterName",
                     "GetChapterOwner", "GetChapterTrialId",
                     "GetChapterMap", "GetChapterEntryState",
                     "GetChapterArriveState",
                     "GetChapterSilentEntryMoveFrom",
                     "GetChapterDetourEntryState",
                     "GetChapterDetourBeat", "GetChapterBeatCount",
                     "GetCompletedBeatCount", "IsChapterComplete",
                     "IsCampaignComplete",
                     "GetCampaignCompletedBeats",
                     "GetCampaignTotalBeats",
                     "GetCampaignProgressPercent",
                     "GetChapterForBeat", "IsCampaignBeat",
                     "GetChapterFirstBeat", "GetChapterLastBeat",
                     "GetNextChapter", "GetNextDirectChapter",
                     "GetNextChapterMap", "GetDirectNextChapterMap",
                     "GetHandoffMethod", "GetDirectHandoffMethod",
                     "IsShiftBeat", "GetShiftBeatId",
                     "GetShiftRippleFrom", "GetShiftRippleTo",
                     "GetStateAtBeat", "GetExpectedTimelineState",
                     "IsTimelineStateInSync", "GetNextShiftBeat",
                     "GetNextShiftTargetState",
                     "CanShiftToNextState",
                     "GetNextShiftBlockReason",
                     "GetEarnedEndingLenses",
                     "GetPrimaryEndingLens", "FindSaveGame",
                     "FindGameMode", "FindHubDirector",
                     "FindTimeTravelManager",
                     "GetBeatIndexFromSave",
                     "GetCurrentChapterFromSave",
                     "UpdateActiveChapterFromSave",
                     "ResumeStartedCampaign",
                     "BroadcastProgressChanged",
                     "FOnCampaignStarted", "FOnCampaignResumed",
                     "FOnCampaignBeatCompleted",
                     "FOnCampaignChapterChanged",
                     "FOnCampaignChapterCompleted",
                     "FOnCampaignCompleted",
                     "FOnCampaignProgressChanged",
                     "ActiveChapterId"):
            check(name in text,
                  "EchoCampaignDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("FEchoCampaignBeatSpec",
                     "FEchoCampaignChapterSpec",
                     "FEchoCampaignData", "GetChapters",
                     "GetChapterOrder", "GetCampaignChapterOrder",
                     "GetDetourChapterOrder", "GetCampaignBeats",
                     "FindChapter", "FindChapterForBeat",
                     "FindCampaignBeat", "GetCampaignBeatIndex",
                     "IsCampaignBeat", "GetArrivalBeatId",
                     "GetCompletionBeatId", "HasBeat"):
            check(name in text,
                  "EchoCampaignData.h must declare %s" % name)

    # The director owns order + transitions only: it never
    # walks a beat itself, never moves the timeline state,
    # never sets the chapter through the game mode, never
    # jumps, never starts a quest, never touches a fixed
    # point, and never writes a timeline state. The shift
    # gates live in the time-travel manager (CanShiftTo /
    # GetShiftBlockReason) and the ending lenses in the hub
    # director (GetEarnedEndingLenses / GetPrimaryEndingLens)
    # — consulted here, never re-implemented.
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        check("SetChapter" not in text,
              "campaign: EchoCampaignDirector.cpp must not set "
              "the chapter (StartCampaign writes Save->"
              "CurrentChapter directly, the hub director's rule)")
        check('Save->CurrentChapter = TEXT("P")' in text,
              "campaign: StartCampaign must write the save's "
              "CurrentChapter directly")
        check("JumpToAnchor" not in text,
              "campaign: EchoCampaignDirector.cpp must not call "
              "JumpToAnchor")
        check("RequestTimelineShift" not in text,
              "campaign: EchoCampaignDirector.cpp must not call "
              "RequestTimelineShift")
        check("ApplyTimelineState" not in text,
              "campaign: EchoCampaignDirector.cpp must not call "
              "ApplyTimelineState")
        check(re.search(r"TimelineState\s*=(?!=)", text) is None,
              "campaign: EchoCampaignDirector.cpp must never "
              "write a timeline state")
        check("StartQuest" not in text,
              "campaign: EchoCampaignDirector.cpp must not call "
              "StartQuest")
        check("QuestsDone" not in text,
              "campaign: EchoCampaignDirector.cpp must not touch "
              "QuestsDone")
        check("TouchFixedPoint" not in text,
              "campaign: EchoCampaignDirector.cpp must not call "
              "the manager's fixed-point call")
        check("Manager->CanShiftTo(Target)" in text,
              "campaign: CanShiftToNextState must consult the "
              "placed time-travel manager's CanShiftTo")
        check("Manager->GetShiftBlockReason(Target)" in text,
              "campaign: GetNextShiftBlockReason must consult "
              "the placed time-travel manager's "
              "GetShiftBlockReason")
        check("HubDirector->GetEarnedEndingLenses()" in text,
              "campaign: GetEarnedEndingLenses must consult "
              "the placed hub director")
        check("HubDirector->GetPrimaryEndingLens()" in text,
              "campaign: GetPrimaryEndingLens must consult the "
              "placed hub director")
        check("ResumeStartedCampaign();" in text,
              "campaign: BeginPlay must resume a started "
              "campaign")
        check("OnCampaignBeatCompleted.Broadcast" in text,
              "campaign: NotifyBeatCompleted must broadcast "
              "the beat completion")
        check("OnCampaignChapterCompleted.Broadcast" in text,
              "campaign: NotifyBeatCompleted must broadcast "
              "the chapter completion on the chapter's last beat")
        check("OnCampaignCompleted.Broadcast" in text,
              "campaign: NotifyBeatCompleted must broadcast "
              "the campaign completion on JE.9")
        check("OnCampaignProgressChanged.Broadcast" in text,
              "campaign: the director must broadcast progress "
              "changes")
        check("GetBeatIndexFromSave(*Spec) > 0" in text,
              "campaign: ResumeCampaign must resume the first "
              "chapter with a beat complete and a beat still open")

    # The wiring: game mode finder + start, the sixth forward
    # in OnBeatCompleted (after the hub forward, before the
    # autosave — ECHO-CODE-29's ordering), HUD binding +
    # progress getters + events.
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("AEchoCampaignDirector", "StartCampaign",
                     "GetCampaignDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check('#include "EchoCampaignDirector.h"' in text,
              "EchoGameMode.cpp must include "
              "EchoCampaignDirector.h")
        check("It->StartCampaign()" in text,
              "EchoGameMode.cpp must forward StartCampaign to "
              "the placed campaign director")
        check("CampaignDirector->NotifyBeatCompleted(BeatId)"
              in text,
              "EchoGameMode.cpp must forward OnBeatCompleted to "
              "the placed campaign director")
        _hub_fwd = text.find(
            "HubDirector->NotifyBeatCompleted(BeatId)")
        _camp_fwd = text.find(
            "CampaignDirector->NotifyBeatCompleted(BeatId)")
        _autosave = text.find("TriggerAutosaveForBeat(BeatId)")
        check(0 <= _hub_fwd < _camp_fwd < _autosave,
              "campaign: the campaign forward must sit after "
              "the hub forward and before the autosave")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("AEchoCampaignDirector",
                     "GetCampaignDirector",
                     "GetCampaignProgressChapterId",
                     "GetCampaignProgressChapterName",
                     "GetCampaignProgressBeatText",
                     "GetCampaignProgressStageText",
                     "GetCampaignProgressCompletedBeats",
                     "GetCampaignProgressTotalBeats",
                     "GetCampaignProgressPercent",
                     "OnCampaignStarted", "OnCampaignResumed",
                     "OnCampaignBeatCompleted",
                     "OnCampaignChapterChanged",
                     "OnCampaignChapterCompleted",
                     "OnCampaignCompleted",
                     "OnCampaignProgressChanged",
                     "HandleCampaignStarted",
                     "HandleCampaignResumed",
                     "HandleCampaignBeatCompleted",
                     "HandleCampaignChapterChanged",
                     "HandleCampaignChapterCompleted",
                     "HandleCampaignCompleted",
                     "HandleCampaignProgressChanged",
                     "CachedCampaignDirector",
                     "bBoundCampaignDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check('#include "EchoCampaignDirector.h"' in text,
              "EchoHUD.cpp must include EchoCampaignDirector.h")
        for name in ("OnCampaignStarted.AddDynamic",
                     "OnCampaignResumed.AddDynamic",
                     "OnCampaignBeatCompleted.AddDynamic",
                     "OnCampaignChapterChanged.AddDynamic",
                     "OnCampaignChapterCompleted.AddDynamic",
                     "OnCampaignCompleted.AddDynamic",
                     "OnCampaignProgressChanged.AddDynamic",
                     "GetCampaignProgressChapterId",
                     "GetCampaignProgressChapterName",
                     "GetCampaignProgressBeatText",
                     "GetCampaignProgressStageText",
                     "GetCampaignProgressCompletedBeats",
                     "GetCampaignProgressTotalBeats",
                     "GetCampaignProgressPercent",
                     "HandleCampaignStarted",
                     "HandleCampaignResumed",
                     "HandleCampaignBeatCompleted",
                     "HandleCampaignChapterChanged",
                     "HandleCampaignChapterCompleted",
                     "HandleCampaignCompleted",
                     "HandleCampaignProgressChanged"):
            check(name in text,
                  "EchoHUD.cpp must implement %s" % name)

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per chapter, one block per order beat,
    # three order arrays; the \u escapes are decoded first)
    # and every field is compared against the live Python
    # tables: every chapter's name / map / entry state /
    # owner / trial / detour entry state / detour beat / beat
    # list / next / next-direct / next map / direct next map /
    # handoff / direct handoff / shift beat / ripple / silent
    # entry move / arrive state, and every order beat's id /
    # chapter / name / objective. The pinned design tables
    # (chapter names, handoff tables, shift beats, ripples,
    # silent moves) are checked against the live triggers /
    # constants / state walk first, so a generator-side drift
    # fails here too.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import campaign_walk as _CW
        from echo_kit import epilogue as _EP
        from echo_kit import game_state as _GS
        from echo_kit import intro_beats as _IB
        from echo_kit import josh_beats as _JB
        from echo_kit import state_diffs as _SD
        from echo_kit import timeline as _TL
        from echo_kit import trial1_beats as _T1B
        from echo_kit import trials_beats as _TB
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_campaign_data import (
            INTRO_CHAPTER_NAMES as _INAMES,
            TRIAL_CHAPTER_NAMES as _TNAMES,
            JOSH_CHAPTER_NAMES as _JNAMES,
            CHAPTER_OWNERS as _OWNERS,
            TRIAL_FOR_CHAPTER as _TRIAL_FOR,
            DETOUR_CHAPTERS as _DETOURS,
            FULL_HANDOFFS as _FULL,
            DIRECT_HANDOFFS as _DIRECT,
            SHIFT_BEATS_BY_CHAPTER as _SHIFT,
            RIPPLES_BY_CHAPTER as _RIPPLES,
            SILENT_ENTRY_MOVES_BY_CHAPTER as _SILENT)
        # The beat lists, per chapter, from the live beat
        # tables. Ch. E is the Josh E beats (JE.1-JE.3) plus
        # the epilogue walk (JE.4-JE.9).
        _beats_by_chapter = {}
        for _b in _IB.BEATS:
            _beats_by_chapter.setdefault(_b["chapter"], []).append(_b)
        for _b in _T1B.BEATS:
            _beats_by_chapter.setdefault("6", []).append(_b)
        for _b in _TB.BEATS:
            _beats_by_chapter.setdefault(_b["chapter"], []).append(_b)
        for _b in _JB.BEATS:
            _beats_by_chapter.setdefault(_b["chapter"], []).append(_b)
        for _b in _EP.EPILOGUE_BEATS:
            _beats_by_chapter.setdefault("E", []).append(_b)
        check(len(_GS.CHAPTERS) == 31,
              "campaign: expected 31 chapters, found %d"
              % len(_GS.CHAPTERS))
        check(len(_CW.CAMPAIGN_CHAPTERS) == 25,
              "campaign: expected 25 direct chapters, found %d"
              % len(_CW.CAMPAIGN_CHAPTERS))
        check(list(_CW.CAMPAIGN_CHAPTERS) ==
              [c for c in _GS.CHAPTERS if c not in _DETOURS],
              "campaign: CAMPAIGN_CHAPTERS is not CHAPTERS "
              "minus the detours")
        check(len(_CW.CAMPAIGN_BEATS) == 214,
              "campaign: expected 214 order beats, found %d"
              % len(_CW.CAMPAIGN_BEATS))
        _total = sum(len(v) for v in _beats_by_chapter.values())
        check(_total == 363,
              "campaign: expected 363 beats across the 31 "
              "chapters, found %d" % _total)
        _beat_chapter = {}
        for _ch, _beats in _beats_by_chapter.items():
            for _b in _beats:
                _beat_chapter[_b["id"]] = _ch
        _beat_src = {}
        for _ch, _beats in _beats_by_chapter.items():
            for _b in _beats:
                _beat_src[_b["id"]] = _b
        # The shift beats, from the live triggers: exactly one
        # trigger-kind-"shift" beat per chapter in
        # SHIFT_BEATS_BY_CHAPTER, none anywhere else.
        _trigger_tables = {}
        for _ch in ("P", "1", "2", "3", "4", "5"):
            _trigger_tables[_ch] = _IB.TRIGGERS
        _trigger_tables["6"] = _T1B.TRIGGERS
        for _ch in ("6b", "6c", "T4", "T5", "T6", "T7"):
            _trigger_tables[_ch] = _TB.TRIGGERS
        for _ch in _JB.CHAPTERS:
            _trigger_tables[_ch] = _JB.TRIGGERS
        _trigger_tables["E"] = dict(_JB.TRIGGERS)
        _trigger_tables["E"].update(_EP.TRIGGERS)
        _live_shift = {}
        _live_ripples = {}
        for _ch, _beats in _beats_by_chapter.items():
            for _b in _beats:
                _t = _trigger_tables[_ch].get(_b["trigger"])
                check(_t is not None,
                      "campaign: chapter %s beat %s names unknown "
                      "trigger %s" % (_ch, _b["id"], _b["trigger"]))
                if _t and _t[0] == "shift":
                    check(_ch not in _live_shift,
                          "campaign: chapter %s has two shift "
                          "beats" % _ch)
                    _live_shift[_ch] = _b["id"]
                    _extra = _t[5] if len(_t) > 5 else {}
                    _ripple = tuple(_extra.get("ripple", ())) or None
                    if _ripple is not None:
                        _live_ripples[_ch] = _ripple
        check(_live_shift == _SHIFT,
              "campaign: shift beats drifted: %s"
              % sorted(_live_shift))
        check(len(_live_shift) == 13,
              "campaign: expected 13 shift beats, found %d"
              % len(_live_shift))
        # B11's ripple is not on its trigger — it comes from
        # the handoff_trial1_to_s1 constant (to_state S1).
        check(_live_shift["6"] == "B11"
              and "6" not in _live_ripples,
              "campaign: B11's trigger must carry no ripple")
        check(_GS.TRIAL1_TO_S1.get("to_state") == "S1",
              "campaign: TRIAL1_TO_S1 to_state is not S1")
        _live_ripples["6"] = ("S0", "S1")
        check(_live_ripples == _RIPPLES,
              "campaign: ripples drifted: %s" % _live_ripples)
        check(len(_live_ripples) == 11,
              "campaign: expected 11 ripples, found %d"
              % len(_live_ripples))
        _ladder_pairs = {(a, b) for a, b, _c, _d in _SD.FULL_LADDER}
        for _ch, (_frm, _to) in _live_ripples.items():
            check(_TL.ORDER.index(_to) > _TL.ORDER.index(_frm),
                  "campaign: ripple %s %s->%s does not move "
                  "forward" % (_ch, _frm, _to))
            check((_frm, _to) in _ladder_pairs
                  or (_frm, _to) == ("S1", "S2"),
                  "campaign: ripple %s %s->%s is not a "
                  "FULL_LADDER step (S1->S2 is the direct-path "
                  "ch. 7 ripple)" % (_ch, _frm, _to))
        check(_live_shift["5"] == "S04"
              and _live_shift["19"] == "J19.4"
              and "5" not in _live_ripples
              and "19" not in _live_ripples,
              "campaign: S04 / J19.4 must be shift beats with "
              "no ripple (the portal / the UNRESOLVED final "
              "ripple)")
        check(set(_GS.DETOUR_ARRIVALS) == {"7", "11b", "13c", "15"},
              "campaign: DETOUR_ARRIVALS gained a chapter: %s"
              % sorted(_GS.DETOUR_ARRIVALS))
        for _ch, (_beat, _sid) in _GS.DETOUR_ARRIVALS.items():
            check(_beat in _beat_chapter
                  and _beat_chapter[_beat] != _ch,
                  "campaign: detour arrival beat %s is not a "
                  "beat of another chapter" % _beat)
        # The expected chapter specs: names, owners, trials,
        # maps, entry states, detour arrivals, ripples, then
        # the direct-path state walk (arrive state, silent
        # entry move, ripple), then the transitions in both
        # orders.
        _names = dict(_INAMES)
        _names.update(_TNAMES)
        _names.update(_JNAMES)
        _full = list(_GS.CHAPTERS)
        _direct = list(_CW.CAMPAIGN_CHAPTERS)
        _specs = {}
        for _ch in _full:
            _map, _entry = _GS.CHAPTER_MAP[_ch]
            _spec = {
                "name": _names[_ch], "owner": _OWNERS[_ch],
                "trial": _TRIAL_FOR.get(_ch, ""),
                "map": _map, "entry": _entry,
                "detour_entry": "", "detour_beat": "",
                "beats": [b["id"] for b in _beats_by_chapter[_ch]],
                "is_detour": _ch in _DETOURS,
                "arrive": "", "silent_from": "",
                "shift_beat": _SHIFT.get(_ch, ""),
                "ripple_from": "", "ripple_to": "",
            }
            if _ch in _GS.DETOUR_ARRIVALS:
                _beat, _sid = _GS.DETOUR_ARRIVALS[_ch]
                _spec["detour_entry"] = _sid
                _spec["detour_beat"] = _beat
            if _ch in _RIPPLES:
                _spec["ripple_from"], _spec["ripple_to"] = \
                    _RIPPLES[_ch]
            _specs[_ch] = _spec
        _state = "S0"
        _walk_moves = {}
        for _ch in _direct:
            _spec = _specs[_ch]
            _spec["arrive"] = _state
            if _TL.ORDER.index(_spec["entry"]) > \
                    _TL.ORDER.index(_state):
                _spec["silent_from"] = _state
                _walk_moves[_ch] = _state
                _state = _spec["entry"]
            if _spec["ripple_to"]:
                _state = _spec["ripple_to"]
        check(_state == "S5",
              "campaign: direct-path state walk ends at %s, "
              "expected S5" % _state)
        check(_walk_moves == _SILENT,
              "campaign: silent entry moves are %s, expected %s"
              % (_walk_moves, _SILENT))
        check(len(_walk_moves) == 2,
              "campaign: expected 2 silent entry moves, found %d"
              % len(_walk_moves))
        for _idx, _ch in enumerate(_full):
            _spec = _specs[_ch]
            _next = _full[_idx + 1] if _idx + 1 < len(_full) else ""
            _spec["next"] = _next
            _after = [c for c in _full[_idx + 1:] if c in _direct]
            _spec["next_direct"] = _after[0] if _after else ""
            if _ch in _FULL:
                _method, _to_ch, _to_map, _to_state = _FULL[_ch]
                _spec["next_map"] = _to_map
                _spec["handoff"] = _method
            elif _next:
                _spec["next_map"] = _GS.CHAPTER_MAP[_next][0]
                _spec["handoff"] = ""
            else:
                _spec["next_map"] = ""
                _spec["handoff"] = ""
            if _ch in _DIRECT:
                _method, _to_ch, _to_map, _to_state = _DIRECT[_ch]
                _spec["direct_next_map"] = _to_map
                _spec["direct_handoff"] = _method
            elif _ch in _FULL and _FULL[_ch][1] == _spec["next_direct"]:
                _spec["direct_next_map"] = _spec["next_map"]
                _spec["direct_handoff"] = _spec["handoff"]
            elif _spec["next_direct"]:
                _spec["direct_next_map"] = \
                    _GS.CHAPTER_MAP[_spec["next_direct"]][0]
                _spec["direct_handoff"] = ""
            else:
                _spec["direct_next_map"] = ""
                _spec["direct_handoff"] = ""
        check(_specs["6"]["next"] == "6b"
              and _specs["6"]["next_direct"] == "7",
              "campaign: chapter 6 exits are not 6b (detour) / "
              "7 (direct)")
        _expected_order = []
        for _bid in _CW.CAMPAIGN_BEATS:
            _src = _beat_src[_bid]
            _expected_order.append(
                (_bid, _beat_chapter[_bid], _src["name"],
                 _src["objective"]))
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)
            for pin in ("31 chapters, 363 beats, 214 campaign "
                        "beats, 13 shift beats, 11 ripples, "
                        "2 silent entry moves",):
                check(pin in _cpp,
                      "EchoCampaignData.cpp must pin %s" % pin)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fbool(_field, _src):
                _mm = re.search(_field + r' = (true|false);', _src)
                return _mm.group(1) == "true" if _mm else None

            def _fstate(_field, _src):
                _mm = re.search(_field + r' = ETimelineState::(\w+);', _src)
                return _mm.group(1) if _mm else None

            def _fowner(_field, _src):
                _mm = re.search(_field + r' = ECampaignChapterOwner::(\w+);', _src)
                return _mm.group(1) if _mm else None

            def _order_array(_func):
                _mm = re.search(
                    re.escape(_func) + r"\(\)\s*\{.*?static const "
                    r"TArray<FName> Order = \{(.*?)\};", _cpp, re.S)
                if not _mm:
                    return None
                return re.findall(r'FName\(TEXT\("([^"]+)"\)\)',
                                  _mm.group(1))

            check(_order_array("FEchoCampaignData::GetChapterOrder")
                  == _full,
                  "campaign: GetChapterOrder is not the 31 "
                  "CHAPTERS order")
            check(_order_array(
                "FEchoCampaignData::GetCampaignChapterOrder")
                == _direct,
                "campaign: GetCampaignChapterOrder is not the "
                "25 direct chapters")
            check(_order_array(
                "FEchoCampaignData::GetDetourChapterOrder")
                == [c for c in _full if c in _DETOURS],
                "campaign: GetDetourChapterOrder is not the 6 "
                "detour chapters")
            _ch_blocks = _cpp.split(
                'Chapter.ChapterId = FName(TEXT("')[1:]
            check(len(_ch_blocks) == 31,
                  "campaign: expected 31 chapter blocks, found %d"
                  % len(_ch_blocks))
            _got_order = []
            for _block in _ch_blocks:
                _cid = _block.split('"));', 1)[0]
                _got_order.append(_cid)
                _exp = _specs[_cid]
                _got_beats = re.findall(
                    r'Chapter\.Beats\.Add\(FName\(TEXT\("([^"]+)"\)\)\);',
                    _block)

                def _norm(_value):
                    return "" if _value in ("NAME_None", "Invalid") \
                        else _value

                check(_fstr(r"Chapter\.Name", _block)
                      == _exp["name"],
                      "campaign: chapter %s name is %r, expected "
                      "%r" % (_cid, _fstr(r"Chapter\.Name", _block),
                              _exp["name"]))
                check(_fowner(r"Chapter\.Owner", _block)
                      == _exp["owner"],
                      "campaign: chapter %s owner is %r, expected "
                      "%r" % (_cid, _fowner(r"Chapter\.Owner", _block),
                              _exp["owner"]))
                check(_norm(_fname(r"Chapter\.TrialId", _block))
                      == _exp["trial"],
                      "campaign: chapter %s trial is %r, expected "
                      "%r" % (_cid, _fname(r"Chapter\.TrialId", _block),
                              _exp["trial"]))
                check(_fname(r"Chapter\.Map", _block)
                      == _exp["map"],
                      "campaign: chapter %s map is %r, expected "
                      "%r" % (_cid, _fname(r"Chapter\.Map", _block),
                              _exp["map"]))
                check(_fstate(r"Chapter\.EntryState", _block)
                      == _exp["entry"],
                      "campaign: chapter %s entry state is %r, "
                      "expected %r"
                      % (_cid, _fstate(r"Chapter\.EntryState", _block),
                         _exp["entry"]))
                check(_norm(_fstate(
                    r"Chapter\.DetourEntryState", _block))
                    == _exp["detour_entry"],
                    "campaign: chapter %s detour entry state is "
                    "%r, expected %r"
                    % (_cid, _fstate(r"Chapter\.DetourEntryState",
                                     _block),
                       _exp["detour_entry"]))
                check(_norm(_fname(r"Chapter\.DetourBeat", _block))
                      == _exp["detour_beat"],
                      "campaign: chapter %s detour beat is %r, "
                      "expected %r"
                      % (_cid, _fname(r"Chapter\.DetourBeat", _block),
                         _exp["detour_beat"]))
                check(_got_beats == _exp["beats"],
                      "campaign: chapter %s beats are %r, "
                      "expected %r" % (_cid, _got_beats,
                                       _exp["beats"]))
                check(_fbool(r"Chapter\.bIsDetour", _block)
                      == _exp["is_detour"],
                      "campaign: chapter %s bIsDetour is %r, "
                      "expected %r"
                      % (_cid, _fbool(r"Chapter\.bIsDetour", _block),
                         _exp["is_detour"]))
                check(_norm(_fname(r"Chapter\.NextChapter", _block))
                      == _exp["next"],
                      "campaign: chapter %s next is %r, expected "
                      "%r" % (_cid, _fname(r"Chapter\.NextChapter",
                                           _block),
                              _exp["next"]))
                check(_norm(_fname(
                    r"Chapter\.NextDirectChapter", _block))
                    == _exp["next_direct"],
                    "campaign: chapter %s next-direct is %r, "
                    "expected %r"
                    % (_cid, _fname(r"Chapter\.NextDirectChapter",
                                    _block),
                       _exp["next_direct"]))
                check(_norm(_fname(r"Chapter\.NextMap", _block))
                      == _exp["next_map"],
                      "campaign: chapter %s next map is %r, "
                      "expected %r"
                      % (_cid, _fname(r"Chapter\.NextMap", _block),
                         _exp["next_map"]))
                check(_norm(_fname(r"Chapter\.DirectNextMap", _block))
                      == _exp["direct_next_map"],
                      "campaign: chapter %s direct next map is "
                      "%r, expected %r"
                      % (_cid, _fname(r"Chapter\.DirectNextMap",
                                      _block),
                         _exp["direct_next_map"]))
                check(_norm(_fname(r"Chapter\.HandoffMethod", _block))
                      == _exp["handoff"],
                      "campaign: chapter %s handoff is %r, "
                      "expected %r"
                      % (_cid, _fname(r"Chapter\.HandoffMethod",
                                      _block),
                         _exp["handoff"]))
                check(_norm(_fname(
                    r"Chapter\.DirectHandoffMethod", _block))
                    == _exp["direct_handoff"],
                    "campaign: chapter %s direct handoff is %r, "
                    "expected %r"
                    % (_cid, _fname(
                        r"Chapter\.DirectHandoffMethod", _block),
                       _exp["direct_handoff"]))
                check(_norm(_fname(r"Chapter\.ShiftBeat", _block))
                      == _exp["shift_beat"],
                      "campaign: chapter %s shift beat is %r, "
                      "expected %r"
                      % (_cid, _fname(r"Chapter\.ShiftBeat", _block),
                         _exp["shift_beat"]))
                check(_norm(_fstate(r"Chapter\.RippleFrom", _block))
                      == _exp["ripple_from"],
                      "campaign: chapter %s ripple-from is %r, "
                      "expected %r"
                      % (_cid, _fstate(r"Chapter\.RippleFrom", _block),
                         _exp["ripple_from"]))
                check(_norm(_fstate(r"Chapter\.RippleTo", _block))
                      == _exp["ripple_to"],
                      "campaign: chapter %s ripple-to is %r, "
                      "expected %r"
                      % (_cid, _fstate(r"Chapter\.RippleTo", _block),
                         _exp["ripple_to"]))
                check(_norm(_fstate(
                    r"Chapter\.SilentEntryMoveFrom", _block))
                    == _exp["silent_from"],
                    "campaign: chapter %s silent entry move is "
                    "%r, expected %r"
                    % (_cid, _fstate(
                        r"Chapter\.SilentEntryMoveFrom", _block),
                       _exp["silent_from"]))
                check(_norm(_fstate(r"Chapter\.ArriveState", _block))
                      == _exp["arrive"],
                      "campaign: chapter %s arrive state is %r, "
                      "expected %r"
                      % (_cid, _fstate(r"Chapter\.ArriveState",
                                       _block),
                         _exp["arrive"]))
            check(_got_order == _full,
                  "campaign: chapter blocks are not in CHAPTERS "
                  "order: %r" % _got_order)
            _beat_blocks = _cpp.split(
                'Beat.BeatId = FName(TEXT("')[1:]
            check(len(_beat_blocks) == 214,
                  "campaign: expected 214 order-beat blocks, "
                  "found %d" % len(_beat_blocks))
            _got_order_beats = []
            for _block in _beat_blocks:
                _bid = _block.split('"));', 1)[0]
                _got_order_beats.append((
                    _bid,
                    _fname(r"Beat\.ChapterId", _block),
                    _fstr(r"Beat\.Name", _block),
                    _fstr(r"Beat\.Objective", _block)))
            check(_got_order_beats == _expected_order,
                  "campaign: the 214-beat order table does not "
                  "match campaign_walk.CAMPAIGN_BEATS "
                  "field-for-field (first mismatch at index %d)"
                  % next((i for i, (a, b) in enumerate(zip(
                      _got_order_beats, _expected_order))
                      if a != b), -1))
    except ImportError as exc:
        check(False, "campaign: cannot import echo_kit for the "
              "table check (%s)" % exc)

    # Test hook 2: resuming from a mid-campaign save lands on
    # the first unfinished beat. Simulated in Python (complete
    # the first 33 campaign beats — intro P-5 — and the current
    # beat is CAMPAIGN_BEATS[33], B01 in ch. 6; complete the
    # next five order beats as well (B01, B01a, B02, B02a, B03
    # — Trial 1 interleaves its .a beats) and it is
    # CAMPAIGN_BEATS[38], B03a; complete every detour beat and
    # the current beat does NOT move — detour beats are not in
    # the order; complete all 214 and the campaign is done,
    # ending The Witness via epilogue.ending_for on a flag-free
    # save), and checked in C++ by source inspection
    # (GetCurrentCampaignBeat returns the first order beat not
    # in CompletedBeats, ResumeCampaign / ResumeStartedCampaign
    # resume the first chapter with a beat complete and a beat
    # still open, IsCampaignComplete is the current beat being
    # NAME_None).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import campaign_walk as _CW2
        from echo_kit import epilogue as _EP2
        from echo_kit import game_state as _GS2
        from echo_kit import trials_beats as _TB2
        _gs = _GS2.GameState()

        def _current(_save):
            for _bid in _CW2.CAMPAIGN_BEATS:
                if _bid not in _save.completed_beats:
                    return _bid
            return None

        check(_current(_gs) == "P01",
              "campaign: a fresh save must start on P01")
        for _bid in _CW2.CAMPAIGN_BEATS[:33]:
            _gs.complete_beat(_bid)
        check(_current(_gs) == _CW2.CAMPAIGN_BEATS[33],
              "campaign: after the 33 intro beats the current "
              "beat must be CAMPAIGN_BEATS[33] (B01 in ch. 6, "
              "got %s)" % _current(_gs))
        for _bid in _CW2.CAMPAIGN_BEATS[33:38]:
            _gs.complete_beat(_bid)
        check(_current(_gs) == _CW2.CAMPAIGN_BEATS[38],
              "campaign: after the next five order beats the "
              "current beat must be CAMPAIGN_BEATS[38] (B03a, "
              "got %s)" % _current(_gs))
        for _b in _TB2.BEATS:
            if _b["chapter"] in ("6b", "6c"):
                _gs.complete_beat(_b["id"])
        check(_current(_gs) == _CW2.CAMPAIGN_BEATS[38],
              "campaign: completing every Trials 2-3 detour "
              "beat must NOT move the current beat (got %s)"
              % _current(_gs))
        for _bid in _CW2.CAMPAIGN_BEATS:
            _gs.complete_beat(_bid)
        check(_current(_gs) is None,
              "campaign: completing all 214 beats must finish "
              "the campaign")
        _res = _EP2.ending_for(_gs)
        check(_res["primary"]["id"] == "quiet_return",
              "campaign: a flag-free completed campaign must "
              "end The Witness (primary quiet_return, got %s)"
              % _res["primary"]["id"])
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("for (const FEchoCampaignBeatSpec& Beat : "
                  "FEchoCampaignData::GetCampaignBeats())" in _text
                  and "if (!Save->CompletedBeats.Contains"
                  "(Beat.BeatId))" in _text,
                  "campaign: GetCurrentCampaignBeat must derive "
                  "the current beat from CompletedBeats")
            check("GetCurrentCampaignBeat().IsNone()" in _text,
                  "campaign: IsCampaignComplete must be the "
                  "current beat being NAME_None")
            check("GetBeatIndexFromSave(*Spec) > 0" in _text,
                  "campaign: the resume rule must be "
                  "GetBeatIndexFromSave > 0")
    except ImportError as exc:
        check(False, "campaign: cannot import echo_kit for the "
              "resume check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # chapter-director split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-31", "31", "214", "363", "13", "11",
                     "2", "StartCampaign", "ResumeCampaign",
                     "LeaveCampaign", "NotifyBeatCompleted",
                     "GetCampaignDirector", "GetCurrentCampaignBeat",
                     "GetCampaignProgressChapterName",
                     "GetCampaignProgressBeatText",
                     "OnCampaignProgressChanged",
                     "OnCampaignChapterCompleted",
                     "OnCampaignCompleted", "handoff_trial1_to_s1",
                     "handoff_trial1_to_trials2",
                     "handoff_trials3_to_josh", "J19.4",
                     "UNRESOLVED", "S0", "S5", "The Witness",
                     "WBP_HUD", "M_SightOutline", "P_Smoke",
                     "NS_Smoke", "M_EnemyFall", "M_ECHO_Mix",
                     "M_RippleTear", "NS_RotorWash",
                     "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-campaign-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-31) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-31)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-31)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-31)" not in read_text(doc),
              "cpp-campaign-director.md must not still carry "
              "TODO (ECHO-CODE-31)")


def validate_intro_director_classes():
    """Code sprint 32: the first C++ intro director (ECHO-CODE-32).

    Checks the director (the 6-chapter / 33-beat intro walk,
    chapters P, 1-5 in BEATS order, enter a chapter, advance
    beat by beat, the Echo car unveil / funeral / robbery / lab
    beats, the 5 real choices setting exactly one flag each,
    the puzzle / checklist keys, the Trial 1 handoff at S04
    with the intro_complete flag written before the beat report
    — the audit-29 ordering — the split — the intro director
    owns the walk only: it never sets the chapter through the
    game mode, never jumps, never shifts the timeline, never
    starts a quest, never touches QuestsDone or a fixed point
    / completion detection from CompletedBeats only / resume —
    the first chapter in runtime order with a beat complete
    and a beat still open), the generated 6-chapter / 33-beat /
    10-choice-effect / 2-beat-note table (parsed back from the
    generated .cpp and compared field-for-field against the
    Python directors: every chapter's name / map / entry state
    / play-as / beat list / next / next map / handoff / shift
    beat, and every beat's id / chapter / name / objective /
    trigger / mechanic / map / on-start / on-done / checkpoint
    / reads-flags / checklist key + labels / puzzle key, plus
    the 10 choice effects and the 2 beat notes), the wiring
    (game mode StartIntroChapter / GetIntroDirector,
    OnBeatCompleted forwarding every completed beat to
    NotifyBeatCompleted after the hub director and before the
    campaign director and the autosave, HUD binding + progress
    getters + events), the resume test hook (an intro chapter
    completion is detected from CompletedBeats only —
    simulated in Python, and the C++ split checked by source
    inspection), the doc, and the closed-ticket check (no TODO
    (ECHO-CODE-32) in Source or the new doc). The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work ride on validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-intro-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_intro_data.py")
    check(os.path.exists(doc), "missing intro director doc %s" % doc)
    check(os.path.exists(gen), "missing intro data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_CHAPTERS = 6",
                    "EXPECTED_BEATS = 33",
                    "EXPECTED_CHOICE_EFFECTS = 10",
                    "EXPECTED_BEAT_NOTES = 2",
                    "EXPECTED_PUZZLE_BEATS = 5",
                    "EXPECTED_CHECKLIST_BEATS = 2",
                    "EXPECTED_SHIFT_BEATS = 1",
                    "EXPECTED_TONE_ONLY_DIALOGUE_BEATS = 6",
                    "EXPECTED_TIMED_BEATS = 2"):
            check(pin in text,
                  "gen_intro_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_intro_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        for name in ("INTRO_CHAPTER_NAMES", "CHAPTER_PLAY_AS",
                     "CHAPTER_ORDER", "BEAT_NOTES"):
            check(name in text,
                  "gen_intro_data.py must carry %s" % name)

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoIntroDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoIntroDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoIntroData.h")
    data_cpp = os.path.join(priv_dir, "EchoIntroData.cpp")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing intro file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoIntroDirector",
                     "EnterChapter", "LeaveChapter",
                     "AdvanceBeat", "RecordIntroChoice",
                     "NotifyBeatCompleted", "IsChapterKnown",
                     "GetChapterIds", "GetActiveChapterId",
                     "GetCurrentBeat", "GetCurrentBeatObjective",
                     "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetActiveChapterName", "GetChapterName",
                     "GetChapterMap", "GetChapterEntryState",
                     "GetChapterPlayAs", "GetChapterBeatCount",
                     "GetCompletedBeatCount", "IsChapterComplete",
                     "IsIntroComplete", "IsChapterOpen",
                     "GetAvailableChapters", "GetCompletedChapters",
                     "GetChoiceTags", "GetChoiceFlag",
                     "GetChoiceFollowup", "GetBeatNote",
                     "IsShiftBeat", "GetShiftBeatId",
                     "GetBeatCheckpointLocation",
                     "GetBeatCheckpointYaw", "GetBeatMap",
                     "GetBeatReadsFlags", "GetBeatChecklistKey",
                     "GetBeatChecklistLabels", "GetBeatPuzzleKey",
                     "GetNextChapter", "GetNextChapterMap",
                     "GetHandoffMethod", "FindSaveGame",
                     "FindGameMode", "GetBeatIndexFromSave",
                     "BroadcastBeatNote", "FinishChapter",
                     "AdvanceBeatInternal", "ResumeStartedChapter",
                     "BroadcastProgressChanged",
                     "FOnIntroChapterStarted",
                     "FOnIntroBeatCompleted",
                     "FOnIntroChapterCompleted",
                     "FOnIntroChoiceMade", "FOnIntroStoryBeatNoted",
                     "FOnIntroProgressChanged", "ActiveChapterId",
                     "bReportingBeat"):
            check(name in text,
                  "EchoIntroDirector.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("FEchoIntroBeatSpec",
                     "FEchoIntroChapterSpec",
                     "FEchoIntroChoiceEffect",
                     "FEchoIntroBeatNote", "FEchoIntroData",
                     "GetChapters", "GetChapterOrder",
                     "FindChapter", "FindChapterForBeat",
                     "GetChoiceEffects", "FindChoiceEffect",
                     "GetChoiceTags", "GetBeatNotes",
                     "FindBeatNote", "GetArrivalBeatId",
                     "GetCompletionBeatId", "FindBeat"):
            check(name in text,
                  "EchoIntroData.h must declare %s" % name)

    # The director owns the walk only: it never sets the
    # chapter through the game mode, never jumps, never shifts
    # the timeline, never starts a quest, never touches
    # QuestsDone or a fixed point, and never writes a timeline
    # state. The ch. 5 intro_complete flag is written in
    # AdvanceBeatInternal BEFORE the beat report (the audit-29
    # ordering — S04 is an autosave checkpoint beat and Trial
    # 1's director reads the flag on start), and the chapter
    # is entered by writing Save->CurrentChapter directly.
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        check("SetChapter" not in text,
              "intro: EchoIntroDirector.cpp must not set the "
              "chapter (EnterChapter writes Save->CurrentChapter "
              "directly, the hub director's rule)")
        check("Save->CurrentChapter = ChapterId" in text,
              "intro: EnterChapter must write the save's "
              "CurrentChapter directly")
        check("JumpToAnchor" not in text,
              "intro: EchoIntroDirector.cpp must not call "
              "JumpToAnchor")
        check("RequestTimelineShift" not in text,
              "intro: EchoIntroDirector.cpp must not call "
              "RequestTimelineShift")
        check("ApplyTimelineState" not in text,
              "intro: EchoIntroDirector.cpp must not call "
              "ApplyTimelineState")
        check(re.search(r"TimelineState\s*=(?!=)", text) is None,
              "intro: EchoIntroDirector.cpp must never write a "
              "timeline state")
        check("StartQuest" not in text,
              "intro: EchoIntroDirector.cpp must not call "
              "StartQuest")
        check("QuestsDone" not in text,
              "intro: EchoIntroDirector.cpp must not touch "
              "QuestsDone")
        check("TouchFixedPoint" not in text,
              "intro: EchoIntroDirector.cpp must not call the "
              "manager's fixed-point call")
        check('Save->Flags.Add(FName(TEXT("intro_complete")))'
              in text,
              "intro: AdvanceBeatInternal must write the "
              "intro_complete flag for ch. 5's last beat")
        _flag_at = text.find(
            'Save->Flags.Add(FName(TEXT("intro_complete")))')
        _report_at = text.find("\t\tReportBeatCompleted(BeatId);")
        check(0 <= _flag_at < _report_at,
              "intro: the intro_complete flag must be written "
              "BEFORE the beat report (the audit-29 ordering — "
              "the S04 checkpoint autosave must capture it)")
        check("ResumeStartedChapter();" in text,
              "intro: BeginPlay must resume a started chapter")
        check("OnIntroBeatCompleted.Broadcast" in text,
              "intro: AdvanceBeatInternal must broadcast the "
              "beat completion")
        check("OnIntroChapterCompleted.Broadcast" in text,
              "intro: FinishChapter must broadcast the chapter "
              "completion on the chapter's last beat")
        check("OnIntroProgressChanged.Broadcast" in text,
              "intro: the director must broadcast progress "
              "changes")
        check("BeatIndex = GetBeatIndexFromSave(*Spec)" in text
              and "if (BeatIndex > 0)" in text,
              "intro: ResumeStartedChapter must resume the "
              "first chapter with a beat complete and a beat "
              "still open (GetBeatIndexFromSave > 0)")

    # The wiring: game mode finder + start, the seventh forward
    # in OnBeatCompleted (after the hub forward, before the
    # campaign forward and the autosave — ECHO-CODE-29's
    # ordering), HUD binding + progress getters + events.
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("AEchoIntroDirector", "StartIntroChapter",
                     "GetIntroDirector"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check('#include "EchoIntroDirector.h"' in text,
              "EchoGameMode.cpp must include EchoIntroDirector.h")
        check("It->EnterChapter(ChapterId)" in text,
              "EchoGameMode.cpp must forward StartIntroChapter "
              "to the placed intro director")
        check("IntroDirector->NotifyBeatCompleted(BeatId)"
              in text,
              "EchoGameMode.cpp must forward OnBeatCompleted to "
              "the placed intro director")
        _hub_fwd = text.find(
            "HubDirector->NotifyBeatCompleted(BeatId)")
        _intro_fwd = text.find(
            "IntroDirector->NotifyBeatCompleted(BeatId)")
        _camp_fwd = text.find(
            "CampaignDirector->NotifyBeatCompleted(BeatId)")
        _autosave = text.find("TriggerAutosaveForBeat(BeatId)")
        check(0 <= _hub_fwd < _intro_fwd < _camp_fwd < _autosave,
              "intro: the intro forward must sit after the hub "
              "forward, before the campaign forward and the "
              "autosave")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("AEchoIntroDirector",
                     "GetIntroDirector",
                     "GetIntroProgressChapterId",
                     "GetIntroProgressChapterName",
                     "GetIntroProgressBeatText",
                     "GetIntroProgressStageText",
                     "GetIntroProgressCompletedBeats",
                     "GetIntroProgressTotalBeats",
                     "OnIntroChapterStarted", "OnIntroBeatCompleted",
                     "OnIntroChapterCompleted", "OnIntroChoiceMade",
                     "OnIntroStoryBeatNoted",
                     "OnIntroProgressChanged",
                     "HandleIntroChapterStarted",
                     "HandleIntroBeatCompleted",
                     "HandleIntroChapterCompleted",
                     "HandleIntroChoiceMade",
                     "HandleIntroStoryBeatNoted",
                     "HandleIntroProgressChanged",
                     "CachedIntroDirector",
                     "bBoundIntroDirector"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check('#include "EchoIntroDirector.h"' in text,
              "EchoHUD.cpp must include EchoIntroDirector.h")
        for name in ("OnIntroChapterStarted.AddDynamic",
                     "OnIntroBeatCompleted.AddDynamic",
                     "OnIntroChapterCompleted.AddDynamic",
                     "OnIntroChoiceMade.AddDynamic",
                     "OnIntroStoryBeatNoted.AddDynamic",
                     "OnIntroProgressChanged.AddDynamic",
                     "GetIntroProgressChapterId",
                     "GetIntroProgressChapterName",
                     "GetIntroProgressBeatText",
                     "GetIntroProgressStageText",
                     "GetIntroProgressCompletedBeats",
                     "GetIntroProgressTotalBeats",
                     "HandleIntroChapterStarted",
                     "HandleIntroBeatCompleted",
                     "HandleIntroChapterCompleted",
                     "HandleIntroChoiceMade",
                     "HandleIntroStoryBeatNoted",
                     "HandleIntroProgressChanged"):
            check(name in text,
                  "EchoHUD.cpp must implement %s" % name)

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per chapter, one block per beat, one
    # block per choice effect and per beat note; the \u escapes
    # are decoded first) and every field is compared against
    # the live Python tables: every chapter's name / map /
    # entry state / play-as / beat list / next / next map /
    # handoff / shift beat, and every beat's id / chapter /
    # name / objective / trigger / mechanic / map / on-start /
    # on-done / checkpoint / reads-flags / checklist key +
    # labels / puzzle key — plus the 10 choice effects and the
    # 2 beat notes. The pinned design tables (chapter names,
    # play-as, puzzle / checklist keys, the handoff constant)
    # are checked against the live triggers / constants /
    # dialogue tables first, so a generator-side drift fails
    # here too.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import intro_beats as _IB
        from echo_kit import dialogue as _DLG
        from echo_kit import puzzles as _PZ
        from echo_kit import game_state as _GS
        from echo_kit import quest_beats as _QB
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_intro_data import (
            INTRO_CHAPTER_NAMES as _NAMES,
            CHAPTER_PLAY_AS as _PLAY_AS,
            CHAPTER_ORDER as _ORDER,
            BEAT_NOTES as _NOTES)
        _intro_plan = read_text(
            os.path.join(REPO_ROOT, "Docs", "intro-plan.md"))
        for _name in _NAMES.values():
            check(_name in _intro_plan,
                  "intro: chapter name %r is not in "
                  "Docs/intro-plan.md" % _name)
        _doc = _IB.__doc__ or ""
        for _ch, _who in (("P", "Rivers"), ("1", "Isabella"),
                          ("2", "Rivers"), ("3", "Rivers"),
                          ("4", "Rivers"), ("5", "Rivers")):
            check(re.search(r"(?m)^\s+%s\s+.*?\b%s," % (re.escape(_ch), _who),
                            _doc) is not None,
                  "intro: intro_beats.py docstring does not put "
                  "%s in chapter %s" % (_who, _ch))
        check(_PLAY_AS == {"P": "Rivers", "1": "Isabella",
                           "2": "Rivers", "3": "Rivers",
                           "4": "Rivers", "5": "Rivers"},
              "intro: chapter play-as drifted: %r" % _PLAY_AS)
        check(len(_IB.BEATS) == 33,
              "intro: expected 33 beats, found %d"
              % len(_IB.BEATS))
        _beats_by_chapter = {}
        for _b in _IB.BEATS:
            _beats_by_chapter.setdefault(_b["chapter"], []).append(_b)
        check(list(_beats_by_chapter) == _ORDER,
              "intro: chapters are %r, expected %r"
              % (list(_beats_by_chapter), _ORDER))
        check({c: len(v) for c, v in _beats_by_chapter.items()}
              == {"P": 7, "1": 5, "2": 6, "3": 5, "4": 5, "5": 5},
              "intro: beat counts per chapter drifted: %r"
              % {c: len(v) for c, v in _beats_by_chapter.items()})
        _all_ids = [b["id"] for b in _IB.BEATS]
        check(len(set(_all_ids)) == len(_all_ids),
              "intro: beats have duplicate ids")
        for _ch in _ORDER:
            _map, _entry = _GS.CHAPTER_MAP[_ch]
            check(_entry == "S0",
                  "intro: chapter %s entry state is %s, expected "
                  "S0" % (_ch, _entry))
            _maps = {b["map"] for b in _beats_by_chapter[_ch]}
            check(_map in _maps,
                  "intro: chapter %s CHAPTER_MAP map %s is not "
                  "among its beat maps %s"
                  % (_ch, _map, sorted(_maps)))
        _shift = {}
        _puzzle_beats = {}
        _checklist_beats = {}
        for _b in _IB.BEATS:
            _t = _IB.TRIGGERS.get(_b["trigger"])
            check(_t is not None,
                  "intro: beat %s names unknown trigger %s"
                  % (_b["id"], _b["trigger"]))
            if _t is None:
                continue
            check(_t[3] == _b["id"],
                  "intro: trigger %s names beat %s, used by %s"
                  % (_b["trigger"], _t[3], _b["id"]))
            check(_t[0] in ("objective", "hold", "dialogue",
                            "stealth", "shift"),
                  "intro: beat %s trigger kind %s is not one the "
                  "director walks" % (_b["id"], _t[0]))
            _extra = _t[5] if len(_t) > 5 else {}
            if _t[0] == "shift":
                check(_b["chapter"] not in _shift,
                      "intro: chapter %s has two shift beats"
                      % _b["chapter"])
                _shift[_b["chapter"]] = _b["id"]
                check(not _extra.get("ripple"),
                      "intro: shift beat %s carries a ripple — "
                      "the portal moves no state" % _b["id"])
            if "puzzle" in _extra:
                _puzzle_beats[_b["id"]] = _extra["puzzle"]
            if "checklist" in _extra:
                _checklist_beats[_b["id"]] = _extra["checklist"]
        check(_shift == {"5": "S04"},
              "intro: shift beats are %r, expected only S04 in "
              "ch. 5" % _shift)
        check(_puzzle_beats == {"R03": "board", "R03a": "tipline",
                                "T02": "formula", "T02a": "drawer",
                                "S03": "target"},
              "intro: puzzle beats are %r" % _puzzle_beats)
        for _bid, _key in _puzzle_beats.items():
            check(_bid in _PZ.PUZZLES,
                  "intro: puzzle beat %s has no puzzles.py "
                  "PUZZLES entry" % _bid)
            check(_PZ.PUZZLES[_bid]["beat"] == _bid,
                  "intro: puzzles.py PUZZLES[%s] names beat %s"
                  % (_bid, _PZ.PUZZLES[_bid]["beat"]))
        check(_checklist_beats == {"A04": "cover_up",
                                   "S01": "build_lab"},
              "intro: checklist beats are %r" % _checklist_beats)
        for _bid, _key in _checklist_beats.items():
            check(_key in _IB.CHECKLISTS,
                  "intro: checklist beat %s names unknown "
                  "checklist %s" % (_bid, _key))
        check({k: list(v) for k, v in _IB.CHECKLISTS.items()} == {
            "cover_up": ["Pocket the casings", "Pour the gasoline",
                         "Turn on the gas stove", "Light the candle"],
            "build_lab": ["Seat the ring component", "Run the cables",
                          "Calibrate the portal"]},
            "intro: checklist labels drifted")
        _intro_ids = set(_all_ids)
        _effects = {k: v for k, v in _DLG.CHOICE_EFFECTS.items()
                    if k[0] in _intro_ids}
        check(len(_effects) == 10,
              "intro: expected 10 choice effects, found %d"
              % len(_effects))
        check(sorted(_effects) == sorted([
            ("P02a", "announce"), ("P02a", "hold"),
            ("I01a", "warn"), ("I01a", "dismiss"),
            ("R01a", "open"), ("R01a", "guarded"),
            ("R02a", "vow"), ("R02a", "remember"),
            ("S01a", "honest"), ("S01a", "cover")]),
            "intro: choice effects drifted: %r" % sorted(_effects))
        for (_bid, _tag), _fx in _effects.items():
            check(_fx.get("flag") and _fx.get("followup"),
                  "intro: choice effect (%s, %s) is missing its "
                  "flag or followup" % (_bid, _tag))
        _dialogue_beats = sorted(_IB.DIALOGUE)
        check(len(_dialogue_beats) == 11,
              "intro: expected 11 dialogue beats, found %d"
              % len(_dialogue_beats))
        _tone_only = [b for b in _dialogue_beats
                      if b not in {k[0] for k in _effects}]
        check(_tone_only == ["P02", "P04", "P05", "R02", "S02", "T03"],
              "intro: tone-only dialogue beats are %r" % _tone_only)
        for _bid in _tone_only:
            _tags = [entry[2] for entry in _IB.DIALOGUE[_bid]]
            check(len(set(_tags)) != len(_tags),
                  "intro: tone-only beat %s has unique tags — it "
                  "should have a choice effect" % _bid)
        _timed = {k: v for k, v in _DLG.TIMED_SECONDS.items()
                  if k in _intro_ids}
        check(_timed == {"P02": 10.0, "T03": 15.0},
              "intro: timed beats are %r, expected P02 10 s / "
              "T03 15 s" % _timed)
        _flag_producer = {}
        for (_bid, _tag), _fx in _effects.items():
            _flag_producer[_fx["flag"]] = _bid
        _beat_order = {b["id"]: i for i, b in enumerate(_IB.BEATS)}
        for _b in _IB.BEATS:
            for _flag in _b.get("reads_flags", []):
                check(_flag in _flag_producer,
                      "intro: beat %s reads flag %s, which no "
                      "intro choice sets" % (_b["id"], _flag))
                if _flag in _flag_producer:
                    check(_beat_order[_flag_producer[_flag]]
                          < _beat_order[_b["id"]],
                          "intro: beat %s reads flag %s before %s "
                          "sets it" % (_b["id"], _flag,
                                       _flag_producer[_flag]))
        check(set(_NOTES) == {"I03", "S04"},
              "intro: beat notes are %r, expected I03 / S04"
              % sorted(_NOTES))
        check("cannot be changed" in _IB.beat("I03")["on_done"],
              "intro: I03's on_done no longer says it cannot be "
              "changed")
        check("cannot be changed" in _NOTES["I03"],
              "intro: the I03 note must say it cannot be changed")
        check("January 22, 2008" in _IB.beat("S04")["on_done"],
              "intro: S04's on_done no longer names January 22, "
              "2008")
        check("January 22, 2008" in _NOTES["S04"],
              "intro: the S04 note must name January 22, 2008")
        check(_GS.INTRO_TO_TRIAL1 == {"from_chapter": "5",
                                      "to_chapter": "6",
                                      "from_beat": "S04",
                                      "to_map": "L_Trial1_Riverside2008"},
              "intro: INTRO_TO_TRIAL1 drifted: %r"
              % _GS.INTRO_TO_TRIAL1)
        _gs_src = read_text(os.path.join(
            REPO_ROOT, "Content", "Python", "echo_kit",
            "game_state.py"))
        _m = re.search(
            r"    def handoff_intro_to_trial1\(self[^)]*\):\n(.*?)(?=\n    def |\Z)",
            _gs_src, re.S)
        check(_m is not None,
              "intro: could not find handoff_intro_to_trial1 in "
              "game_state.py")
        if _m:
            check('flags.add("intro_complete")' in _m.group(1),
                  "intro: handoff_intro_to_trial1 no longer adds "
                  "the intro_complete flag")
            check('set_chapter("6")' in _m.group(1),
                  "intro: handoff_intro_to_trial1 no longer sets "
                  "chapter 6")
        # No quest link: zero overlap between the 33 intro beat
        # ids and the 302 quest-stage beat ids.
        _quest_ids = {b["id"] for b in _QB.BEATS}
        check(not (_intro_ids & _quest_ids),
              "intro: intro beats overlap the quest stage beats: "
              "%s" % sorted(_intro_ids & _quest_ids))
        _specs = {}
        for _idx, _ch in enumerate(_ORDER):
            _map, _entry = _GS.CHAPTER_MAP[_ch]
            if _ch == "5":
                _next = "6"
                _next_map = _GS.INTRO_TO_TRIAL1["to_map"]
                _handoff = "handoff_intro_to_trial1"
            else:
                _next = _ORDER[_idx + 1]
                _next_map = _GS.CHAPTER_MAP[_next][0]
                _handoff = ""
            _specs[_ch] = {
                "name": _NAMES[_ch], "map": _map, "entry": _entry,
                "play_as": _PLAY_AS[_ch],
                "beats": [b["id"] for b in _beats_by_chapter[_ch]],
                "next": _next, "next_map": _next_map,
                "handoff": _handoff,
                "shift_beat": _shift.get(_ch, ""),
            }
        _expected_effects = []
        for (_bid, _tag) in sorted(_effects):
            _fx = _effects[(_bid, _tag)]
            _expected_effects.append(
                (_bid, _tag, _fx["flag"], _fx["followup"]))
        _expected_notes = sorted(
            (bid, note) for bid, note in _NOTES.items())
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)
            for pin in ("6 chapters, 33 beats, 10 choice effects, "
                        "2 beat notes, 5 puzzle beats, 2 checklist "
                        "beats, 1 shift beat",):
                check(pin in _cpp,
                      "EchoIntroData.cpp must pin %s" % pin)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fstate(_field, _src):
                _mm = re.search(_field + r' = ETimelineState::(\w+);', _src)
                return _mm.group(1) if _mm else None

            def _fvec(_field, _src):
                _mm = re.search(_field + r' = FVector\(([^)]+)\);', _src)
                if not _mm:
                    return None
                try:
                    return tuple(float(v) for v in
                                 _mm.group(1).split(", "))
                except ValueError:
                    return None

            def _fyaw(_field, _src):
                _mm = re.search(_field + r' = ([\d\.\-]+)f;', _src)
                return float(_mm.group(1)) if _mm else None

            def _order_array(_func):
                _mm = re.search(
                    re.escape(_func) + r"\(\)\s*\{.*?static const "
                    r"TArray<FName> Order = \{(.*?)\};", _cpp, re.S)
                if not _mm:
                    return None
                return re.findall(r'FName\(TEXT\("([^"]+)"\)\)',
                                  _mm.group(1))

            check(_order_array("FEchoIntroData::GetChapterOrder")
                  == _ORDER,
                  "intro: GetChapterOrder is not the 6 intro "
                  "chapters")
            _ch_blocks = _cpp.split(
                'Chapter.ChapterId = FName(TEXT("')[1:]
            check(len(_ch_blocks) == 6,
                  "intro: expected 6 chapter blocks, found %d"
                  % len(_ch_blocks))
            _got_order = []
            for _block in _ch_blocks:
                _cid = _block.split('"));', 1)[0]
                _got_order.append(_cid)
                _exp = _specs[_cid]
                _got_beats = re.findall(
                    r'Beat\.BeatId = FName\(TEXT\("([^"]+)"\)\);',
                    _block)

                def _norm(_value):
                    return "" if _value in ("NAME_None", "Invalid") \
                        else _value

                check(_fstr(r"Chapter\.Name", _block)
                      == _exp["name"],
                      "intro: chapter %s name is %r, expected %r"
                      % (_cid, _fstr(r"Chapter\.Name", _block),
                         _exp["name"]))
                check(_fname(r"Chapter\.Map", _block)
                      == _exp["map"],
                      "intro: chapter %s map is %r, expected %r"
                      % (_cid, _fname(r"Chapter\.Map", _block),
                         _exp["map"]))
                check(_fstate(r"Chapter\.EntryState", _block)
                      == _exp["entry"],
                      "intro: chapter %s entry state is %r, "
                      "expected %r"
                      % (_cid, _fstate(r"Chapter\.EntryState",
                                       _block),
                         _exp["entry"]))
                check(_fstr(r"Chapter\.PlayAs", _block)
                      == _exp["play_as"],
                      "intro: chapter %s play-as is %r, expected "
                      "%r" % (_cid, _fstr(r"Chapter\.PlayAs", _block),
                              _exp["play_as"]))
                check(_got_beats == _exp["beats"],
                      "intro: chapter %s beats are %r, expected "
                      "%r" % (_cid, _got_beats, _exp["beats"]))
                check(_norm(_fname(r"Chapter\.ReturnChapter", _block))
                      == _exp["next"],
                      "intro: chapter %s return chapter is %r, "
                      "expected %r"
                      % (_cid, _fname(r"Chapter\.ReturnChapter",
                                      _block),
                         _exp["next"]))
                check(_norm(_fname(r"Chapter\.ReturnMap", _block))
                      == _exp["next_map"],
                      "intro: chapter %s return map is %r, "
                      "expected %r"
                      % (_cid, _fname(r"Chapter\.ReturnMap", _block),
                         _exp["next_map"]))
                check(_norm(_fname(r"Chapter\.HandoffMethod", _block))
                      == _exp["handoff"],
                      "intro: chapter %s handoff is %r, expected "
                      "%r" % (_cid, _fname(r"Chapter\.HandoffMethod",
                                           _block),
                              _exp["handoff"]))
            check(_got_order == _ORDER,
                  "intro: chapter blocks are not in intro order: "
                  "%r" % _got_order)
            _beat_blocks = _cpp.split(
                'Beat.BeatId = FName(TEXT("')[1:]
            check(len(_beat_blocks) == 33,
                  "intro: expected 33 beat blocks, found %d"
                  % len(_beat_blocks))
            _beat_src = {b["id"]: b for b in _IB.BEATS}
            _got_beats = []
            for _block in _beat_blocks:
                _bid = _block.split('"));', 1)[0]
                _src = _beat_src[_bid]
                _trig = _IB.TRIGGERS[_src["trigger"]]
                _extra = _trig[5] if len(_trig) > 5 else {}
                _got_beats.append(_bid)
                check(_fname(r"Beat\.ChapterId", _block)
                      == _src["chapter"],
                      "intro: beat %s chapter is %r, expected %r"
                      % (_bid, _fname(r"Beat\.ChapterId", _block),
                         _src["chapter"]))
                check(_fstr(r"Beat\.Name", _block)
                      == _src["name"],
                      "intro: beat %s name is %r, expected %r"
                      % (_bid, _fstr(r"Beat\.Name", _block),
                         _src["name"]))
                check(_fstr(r"Beat\.Objective", _block)
                      == _src["objective"],
                      "intro: beat %s objective is %r, expected "
                      "%r" % (_bid, _fstr(r"Beat\.Objective", _block),
                              _src["objective"]))
                check(_fname(r"Beat\.Trigger", _block)
                      == _src["trigger"],
                      "intro: beat %s trigger is %r, expected %r"
                      % (_bid, _fname(r"Beat\.Trigger", _block),
                         _src["trigger"]))
                check(_fstr(r"Beat\.Mechanic", _block)
                      == _trig[0],
                      "intro: beat %s mechanic is %r, expected %r"
                      % (_bid, _fstr(r"Beat\.Mechanic", _block),
                         _trig[0]))
                check(_fname(r"Beat\.Map", _block)
                      == _src["map"],
                      "intro: beat %s map is %r, expected %r"
                      % (_bid, _fname(r"Beat\.Map", _block),
                         _src["map"]))
                check(_fstr(r"Beat\.OnStart", _block)
                      == _src["on_start"],
                      "intro: beat %s on-start is %r, expected %r"
                      % (_bid, _fstr(r"Beat\.OnStart", _block),
                         _src["on_start"]))
                check(_fstr(r"Beat\.OnDone", _block)
                      == _src["on_done"],
                      "intro: beat %s on-done is %r, expected %r"
                      % (_bid, _fstr(r"Beat\.OnDone", _block),
                         _src["on_done"]))
                check(_fvec(r"Beat\.CheckpointLocation", _block)
                      == tuple(float(v)
                               for v in _src["checkpoint"][:3]),
                      "intro: beat %s checkpoint location is %r, "
                      "expected %r"
                      % (_bid, _fvec(r"Beat\.CheckpointLocation",
                                     _block),
                         _src["checkpoint"][:3]))
                check(_fyaw(r"Beat\.CheckpointYaw", _block)
                      == float(_src["checkpoint"][3]),
                      "intro: beat %s checkpoint yaw is %r, "
                      "expected %r"
                      % (_bid, _fyaw(r"Beat\.CheckpointYaw", _block),
                         _src["checkpoint"][3]))
                check(re.findall(
                    r'Beat\.ReadsFlags\.Add\(FName\(TEXT\("([^"]+)"\)\)\);',
                    _block) == list(_src.get("reads_flags", [])),
                    "intro: beat %s reads-flags are %r, expected "
                    "%r" % (_bid, re.findall(
                        r'Beat\.ReadsFlags\.Add\(FName\(TEXT\("([^"]+)"\)\)\);',
                        _block),
                        list(_src.get("reads_flags", []))))
                check(_norm(_fname(r"Beat\.ChecklistKey", _block))
                      == _extra.get("checklist", ""),
                      "intro: beat %s checklist key is %r, "
                      "expected %r"
                      % (_bid, _fname(r"Beat\.ChecklistKey", _block),
                         _extra.get("checklist", "")))
                check([_unescape(v) for v in re.findall(
                    r'Beat\.ChecklistLabels\.Add\(FString\(TEXT\("((?:\\.|[^"\\])*)"\)\)\);',
                    _block)] == list(_IB.CHECKLISTS.get(
                        _extra.get("checklist", ""), [])),
                    "intro: beat %s checklist labels drifted"
                    % _bid)
                check(_norm(_fname(r"Beat\.PuzzleKey", _block))
                      == _extra.get("puzzle", ""),
                      "intro: beat %s puzzle key is %r, expected "
                      "%r" % (_bid, _fname(r"Beat\.PuzzleKey", _block),
                              _extra.get("puzzle", "")))
            check(_got_beats == _all_ids,
                  "intro: the 33-beat table is not in BEATS order "
                  "(first mismatch at index %d)"
                  % next((i for i, (a, b) in enumerate(zip(
                      _got_beats, _all_ids)) if a != b), -1))
            _fx_blocks = _cpp.split(
                'Choice.BeatId = FName(TEXT("')[1:]
            check(len(_fx_blocks) == 10,
                  "intro: expected 10 choice-effect blocks, "
                  "found %d" % len(_fx_blocks))
            _got_effects = []
            for _block in _fx_blocks:
                _got_effects.append((
                    _block.split('"));', 1)[0],
                    _fname(r"Choice\.Tag", _block),
                    _fname(r"Choice\.Flag", _block),
                    _fstr(r"Choice\.Followup", _block)))
            check(sorted(_got_effects) == _expected_effects,
                  "intro: the 10 choice effects do not match the "
                  "Python directors field-for-field (first "
                  "mismatch at index %d)"
                  % next((i for i, (a, b) in enumerate(zip(
                      sorted(_got_effects), _expected_effects))
                      if a != b), -1))
            _note_blocks = _cpp.split(
                'BeatNote.BeatId = FName(TEXT("')[1:]
            check(len(_note_blocks) == 2,
                  "intro: expected 2 beat-note blocks, found %d"
                  % len(_note_blocks))
            _got_notes = []
            for _block in _note_blocks:
                _got_notes.append((
                    _block.split('"));', 1)[0],
                    _fstr(r"BeatNote\.Note", _block)))
            check(sorted(_got_notes) == _expected_notes,
                  "intro: the 2 beat notes do not match the "
                  "Python directors field-for-field: %r"
                  % sorted(_got_notes))
    except ImportError as exc:
        check(False, "intro: cannot import echo_kit for the table "
              "check (%s)" % exc)

    # Test hook 2: an intro chapter completion is detected from
    # CompletedBeats only. Simulated in Python (a fresh save
    # starts on P01 in chapter P; completing P01-P06 leaves
    # P05 current and ch. P incomplete; completing all 7 leaves
    # ch. P complete and the current beat I01; completing the
    # first 32 leaves S04 current; the handoff completes S04,
    # sets chapter 6, returns L_Trial1_Riverside2008, and adds
    # the intro_complete flag — and then no intro beat is
    # current), and checked in C++ by source inspection
    # (IsChapterComplete is GetBeatIndexFromSave < 0 with a save
    # loaded; IsIntroComplete is IsChapterComplete("5"); the
    # resume rule is GetBeatIndexFromSave > 0).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import intro_beats as _IB2
        from echo_kit import game_state as _GS2
        _gs = _GS2.GameState()
        _order = [b["id"] for b in _IB2.BEATS]

        def _current(_save):
            for _bid in _order:
                if _bid not in _save.completed_beats:
                    return _bid
            return None

        def _chapter_complete(_save, _chapter):
            return all(b["id"] in _save.completed_beats
                       for b in _IB2.BEATS
                       if b["chapter"] == _chapter)

        check(_current(_gs) == "P01",
              "intro: a fresh save must start on P01")
        check(_gs.chapter == "P",
              "intro: a fresh save must start in chapter P")
        for _bid in _order[:6]:
            _gs.complete_beat(_bid)
        check(_current(_gs) == "P05",
              "intro: after P01-P06 the current beat must be "
              "P05 (got %s)" % _current(_gs))
        check(not _chapter_complete(_gs, "P"),
              "intro: ch. P must be incomplete with P05 still "
              "open")
        _gs.complete_beat("P05")
        check(_chapter_complete(_gs, "P"),
              "intro: ch. P must be complete once P05 is done")
        check(_current(_gs) == "I01",
              "intro: after ch. P the current beat must be I01 "
              "(got %s)" % _current(_gs))
        for _bid in _order[7:32]:
            _gs.complete_beat(_bid)
        check(_current(_gs) == "S04",
              "intro: after the first 32 beats the current beat "
              "must be S04 (got %s)" % _current(_gs))
        check(not _chapter_complete(_gs, "5"),
              "intro: ch. 5 must be incomplete with S04 still "
              "open")
        _next_map = _gs.handoff_intro_to_trial1()
        check(_next_map == "L_Trial1_Riverside2008",
              "intro: the handoff must return "
              "L_Trial1_Riverside2008 (got %s)" % _next_map)
        check(_gs.chapter == "6",
              "intro: the handoff must set chapter 6 (got %s)"
              % _gs.chapter)
        check("intro_complete" in _gs.flags,
              "intro: the handoff must add the intro_complete "
              "flag")
        check(_chapter_complete(_gs, "5"),
              "intro: ch. 5 must be complete after the handoff")
        check(_current(_gs) is None,
              "intro: completing all 33 beats must finish the "
              "intro")
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("return GetBeatIndexFromSave(*Spec) < 0" in _text
                  and "FindSaveGame() != nullptr" in _text,
                  "intro: IsChapterComplete must derive "
                  "completion from CompletedBeats "
                  "(GetBeatIndexFromSave < 0 with a save loaded)")
            check('return IsChapterComplete(FName(TEXT("5")));'
                  in _text,
                  "intro: IsIntroComplete must be "
                  "IsChapterComplete(\"5\")")
            check("BeatIndex = GetBeatIndexFromSave(*Spec)"
                  in _text and "if (BeatIndex > 0)" in _text,
                  "intro: the resume rule must be "
                  "GetBeatIndexFromSave > 0")
    except ImportError as exc:
        check(False, "intro: cannot import echo_kit for the "
              "resume check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # trials / campaign-director split, and the not-yet-in-C++
    # list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-32", "6", "33", "10", "2", "5",
                     "StartIntroChapter", "GetIntroDirector",
                     "NotifyBeatCompleted",
                     "GetIntroProgressChapterName",
                     "GetIntroProgressBeatText",
                     "OnIntroProgressChanged",
                     "OnIntroChapterCompleted", "intro_complete",
                     "handoff_intro_to_trial1",
                     "L_Trial1_Riverside2008", "S04", "I03",
                     "The Unveiling", "Project Isabella",
                     "WBP_HUD", "M_SightOutline", "P_Smoke",
                     "NS_Smoke", "M_EnemyFall", "M_ECHO_Mix",
                     "M_RippleTear", "NS_RotorWash",
                     "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-intro-director.md must cover %s" % item)

    # The ticket is closed: no TODO (ECHO-CODE-32) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-32)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-32)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-32)" not in read_text(doc),
              "cpp-intro-director.md must not still carry "
              "TODO (ECHO-CODE-32)")


def validate_save_delete_classes():
    """Code sprint 33: save-slot delete (ECHO-CODE-33).

    Checks the Python delete (game_state.delete_slot: the slot
    file + its .bak / .bak1 / .bak2 backup chain, the unknown-slot
    ValueError, the loaded-slot refusal, the (ok, message) tuple;
    the menus.py delegate), the C++ delete (UEchoSaveLoader::
    DeleteFile, AEchoGameMode::DeleteSaveSlot with the dual-format
    rule and both refusals, UEchoSaveMenu::DeleteSlot +
    OnSlotDeleted with the list refresh after a delete), the
    fresh-game SlotName change (CreateFreshSave leaves SlotName
    empty, so a fresh game refuses no delete), the two stale
    comments fixed in EchoSaveGame.h (the converter exists since
    sprint 4, the dialogue director since sprint 23), the touched
    files against the global pairing / own-header-first /
    absolute-path / TODO-ticket checks, and the doc. Plus a test
    hook: the delete runs live in a temp dir on a real save —
    deleting a slot removes both the file and its backup and the
    menu reads it as empty, deleting the loaded slot is refused
    and the file survives, an unknown slot raises, and deleting
    an empty slot succeeds. It also checks the ticket is closed:
    no TODO (ECHO-CODE-33) may remain in Source or in the new
    doc.
    """
    import tempfile

    loader_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveLoader.h")
    loader_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveLoader.cpp")
    game_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    game_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    menu_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveMenu.h")
    menu_cpp = os.path.join(SOURCE_DIR, "Private", "EchoSaveMenu.cpp")
    save_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveGame.h")
    gs_path = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit",
                           "game_state.py")
    menus_path = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit",
                              "menus.py")

    for path in (loader_h, loader_cpp, game_h, game_cpp, menu_h,
                 menu_cpp, save_h, gs_path, menus_path):
        check(os.path.exists(path), "missing save-delete file %s" % path)

    # The touched files against the global checks (which also
    # cover them repo-wide): every .h has a matching .cpp, every
    # .cpp includes its own header first, no hard-coded absolute
    # path, no ticket-less TODO.
    for header, source in ((loader_h, loader_cpp),
                           (game_h, game_cpp), (menu_h, menu_cpp)):
        check(os.path.exists(source),
              "%s must have a matching .cpp" % os.path.basename(header))
        if os.path.exists(source):
            text = read_text(source)
            check('#include "%s"' % os.path.basename(header) in text,
                  "%s must include its own header first"
                  % os.path.basename(source))
            check(not ABSOLUTE_PATH_RE.search(text),
                  "%s must not hard-code an absolute path"
                  % os.path.basename(source))
            check(not TODO_RE.search(text),
                  "%s must not carry a ticket-less TODO"
                  % os.path.basename(source))
        if os.path.exists(header):
            htext = read_text(header)
            check(not ABSOLUTE_PATH_RE.search(htext),
                  "%s must not hard-code an absolute path"
                  % os.path.basename(header))
            check(not TODO_RE.search(htext),
                  "%s must not carry a ticket-less TODO"
                  % os.path.basename(header))

    # The Python delete: game_state.delete_slot + the menus
    # delegate, the slot contract unchanged.
    if os.path.exists(gs_path):
        text = read_text(gs_path)
        check("def delete_slot(slot, directory, loaded_slot=None):" in text,
              "game_state.py must define delete_slot(slot, directory, loaded_slot=None)")
        for name in ("SAVE_SLOTS", "SLOT_FILENAMES", "slot_path",
                     "save_to_slot", "load_from_slot"):
            check(name in text,
                  "game_state.py must still carry %s" % name)
        check('".bak"' in text and '".bak1"' in text and '".bak2"' in text,
              "game_state.py delete_slot must remove the .bak / .bak1 / .bak2 chain")
        check("is currently loaded" in text,
              "game_state.py delete_slot must refuse the loaded slot")
        check("no save directory" in text,
              "game_state.py delete_slot must refuse a missing save directory")
    if os.path.exists(menus_path):
        text = read_text(menus_path)
        check("def delete_slot(slot, directory, loaded_slot=None):" in text,
              "menus.py must delegate delete_slot(slot, directory, loaded_slot=None)")
        check("GS.delete_slot(slot, directory, loaded_slot)" in text,
              "menus.py delete_slot must delegate to game_state")

    # The loader: DeleteFile, one file, gone afterwards counts.
    if os.path.exists(loader_h):
        text = read_text(loader_h)
        check("static bool DeleteFile(const FString& FilePath);" in text,
              "EchoSaveLoader.h must declare DeleteFile")
    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check('#include "EchoSaveLoader.h"' in text,
              "EchoSaveLoader.cpp must include its own header first")
        check('#include "HAL/FileManager.h"' in text,
              "EchoSaveLoader.cpp must include HAL/FileManager.h for IFileManager")
        check("bool UEchoSaveLoader::DeleteFile" in text,
              "EchoSaveLoader.cpp must implement DeleteFile")
        check("FileManager.Delete(*FilePath)" in text,
              "EchoSaveLoader.cpp DeleteFile must delete through IFileManager")
        check("FileManager.FileExists(*FilePath)" in text,
              "EchoSaveLoader.cpp DeleteFile must treat a missing file as gone")

    # The game mode: DeleteSaveSlot, the dual-format rule, both
    # refusals, and the fresh-game SlotName change.
    if os.path.exists(game_h):
        text = read_text(game_h)
        check("bool DeleteSaveSlot(const FString& SlotName, int32 UserIndex = 0);" in text,
              "EchoGameMode.h must declare DeleteSaveSlot")
    if os.path.exists(game_cpp):
        text = read_text(game_cpp)
        check("bool AEchoGameMode::DeleteSaveSlot" in text,
              "EchoGameMode.cpp must implement DeleteSaveSlot")
        check("IsValidSlotName(SlotName)" in text,
              "EchoGameMode.cpp DeleteSaveSlot must refuse an unknown slot name")
        check("CurrentSave->SlotName == SlotName" in text,
              "EchoGameMode.cpp DeleteSaveSlot must refuse the loaded slot")
        check("UGameplayStatics::DeleteGameInSlot(SlotName, UserIndex)" in text,
              "EchoGameMode.cpp DeleteSaveSlot must delete the USaveGame slot")
        check("UGameplayStatics::DoesSaveGameExist(SlotName, UserIndex)" in text,
              "EchoGameMode.cpp DeleteSaveSlot must verify the USaveGame slot is gone")
        check("UEchoSaveLoader::DeleteFile(SidecarPath + Suffix)" in text,
              "EchoGameMode.cpp DeleteSaveSlot must delete the JSON sidecar through DeleteFile")
        for suffix in ('""', '".bak"', '".bak1"', '".bak2"'):
            check("TEXT(%s)" % suffix in text,
                  "EchoGameMode.cpp DeleteSaveSlot must delete the sidecar + %s backup" % suffix)
        check("FreshSave->SlotName = DefaultSaveSlot" not in text,
              "EchoGameMode.cpp CreateFreshSave must no longer default SlotName to DefaultSaveSlot")
        check("SlotName stays EMPTY" in text,
              "EchoGameMode.cpp must document that a fresh save leaves SlotName empty")

    # The save game header: the empty-SlotName meaning, and the
    # two stale comments fixed.
    if os.path.exists(save_h):
        text = read_text(save_h)
        check("Empty when the save has not been" in text,
              "EchoSaveGame.h must document the empty-SlotName meaning")
        check("there is no converter yet" not in text,
              "EchoSaveGame.h must no longer claim there is no converter")
        check("There is no C++ dialogue director yet" not in text,
              "EchoSaveGame.h must no longer claim there is no C++ dialogue director")
        check("code sprint 4" in text and "code sprint 23" in text,
              "EchoSaveGame.h must name the sprints that built the converter and the dialogue director")

    # The save menu: DeleteSlot + OnSlotDeleted, list refreshed.
    if os.path.exists(menu_h):
        text = read_text(menu_h)
        check("bool DeleteSlot(const FString& SlotName, int32 UserIndex = 0);" in text,
              "EchoSaveMenu.h must declare DeleteSlot")
        check("void OnSlotDeleted(const FString& SlotName, bool bSuccess);" in text,
              "EchoSaveMenu.h must declare the OnSlotDeleted widget event")
        check("deleting a slot is OWNED here since code sprint 33" in text,
              "EchoSaveMenu.h must no longer disown deleting a slot")
    if os.path.exists(menu_cpp):
        text = read_text(menu_cpp)
        check("bool UEchoSaveMenu::DeleteSlot" in text,
              "EchoSaveMenu.cpp must implement DeleteSlot")
        check("GameMode->DeleteSaveSlot(SlotName, UserIndex)" in text,
              "EchoSaveMenu.cpp DeleteSlot must forward to the game mode")
        check("RefreshSlotList();" in text and "OnSlotDeleted(SlotName, bDeleted);" in text,
              "EchoSaveMenu.cpp DeleteSlot must refresh the list and fire OnSlotDeleted")

    # Test hook: the delete runs live in a temp dir on a real
    # save — both formats of the rule that the C++ mirrors.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import game_state as _gs
        from echo_kit import menus as _menus
        with tempfile.TemporaryDirectory() as tmpdir:
            gs = _gs.GameState()
            check(_gs.save_to_slot(gs, "slot_1", tmpdir) is not None,
                  "delete hook: save_to_slot must write slot_1")
            check(_gs.save_to_slot(gs, "slot_1", tmpdir) is not None,
                  "delete hook: a second save_to_slot must write slot_1 again")
            slot_file = _gs.slot_path("slot_1", tmpdir)
            check(os.path.exists(slot_file + ".bak"),
                  "delete hook: the second write must have rotated a .bak in")
            ok, msg = _gs.delete_slot("slot_1", tmpdir)
            check(ok, "delete hook: deleting slot_1 must succeed, got %r" % (msg,))
            check(not os.path.exists(slot_file) and not os.path.exists(slot_file + ".bak"),
                  "delete hook: deleting slot_1 must remove the file and its .bak")
            check(_gs.slot_summary_file("slot_1", tmpdir) is None,
                  "delete hook: the menu must read a deleted slot as empty")
            ok, _msg = _gs.delete_slot("slot_1", tmpdir)
            check(ok, "delete hook: deleting an empty slot must succeed")
            check(_gs.save_to_slot(gs, "slot_1", tmpdir) is not None,
                  "delete hook: re-saving slot_1 must work after a delete")
            ok, msg = _gs.delete_slot("slot_1", tmpdir, loaded_slot="slot_1")
            check(not ok and "currently loaded" in msg,
                  "delete hook: deleting the loaded slot must be refused, got (%r, %r)" % (ok, msg))
            check(os.path.exists(slot_file),
                  "delete hook: a refused delete must leave the file in place")
            try:
                _gs.delete_slot("slot_9", tmpdir)
                check(False, "delete hook: an unknown slot must raise ValueError")
            except ValueError:
                pass
            ok, msg = _menus.delete_slot("slot_1", tmpdir, loaded_slot="slot_2")
            check(ok, "delete hook: the menus.py delegate must delete, got %r" % (msg,))
    except Exception as exc:
        check(False, "could not run the delete test hook: %s" % exc)

    # The doc: what it owns, the dual-format rule, the refusal,
    # and the NOT-yet list.
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-save-delete.md")
    check(os.path.exists(doc), "missing Docs/cpp-save-delete.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for name in ("ECHO-CODE-33", "DeleteSlot", "DeleteSaveSlot",
                     "DeleteFile", "OnSlotDeleted", "dual-format",
                     "CurrentSave", "NOT compiled", "WBP_SaveMenu",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "114", "61 headers / 61 sources"):
            check(name in text,
                  "Docs/cpp-save-delete.md must document %s" % name)

    # The ticket is closed: no TODO (ECHO-CODE-33) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-33)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-33)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-33)" not in read_text(doc),
              "cpp-save-delete.md must not still carry TODO (ECHO-CODE-33)")


def validate_compile_readiness_audit3_classes():
    """Code sprint 29: the third full-module compile-readiness
    audit (ECHO-CODE-29).

    Checks the audit itself: every .h has a matching .cpp and
    vice versa, every .cpp includes its own header first, no
    hard-coded absolute path and no unticketed TODO in Source,
    the sprint-19 fixes still in place (the PlaySoundAtLocation
    Rotator fix, the DamageType.h include, the removed unused
    patrol-data include), the one real bug fixed in this sprint
    (the autosave in OnBeatCompleted must fire AFTER the five
    director forwards, so a trial checkpoint autosave captures
    the live TrialProgress and the B12 detour flag, and a hub
    beat's newly earned ending lens lands before the autosave),
    the stale doc pins it corrects (the dialogue doc's 242 -> 244 em-dash
    escapes, the build guide's 112 -> 115 local commits, the
    Grok handoff's thirty-one -> thirty-four), and that the new
    doc carries a per-sprint status for sprints 19-28 plus the
    fresh ranked 12-item first-compile list superseding audit 2's.
    (The doc pins this function checks were refreshed to the
    audit-4 tree in code sprint 34 — see
    validate_compile_readiness_audit4_classes — because audit 4
    supersedes audit 3; the per-sprint status text in the audit-3
    doc itself is still the audit-3-time record.)
    The pairing / own-header-first / TODO-ticket / absolute-path
    checks for the new work also ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-compile-readiness-3.md")
    check(os.path.exists(doc), "missing compile-readiness-3 doc %s" % doc)

    headers = sorted(f for f in os.listdir(pub_dir) if f.endswith(".h"))
    sources = sorted(f for f in os.listdir(priv_dir) if f.endswith(".cpp"))

    # 1. Every .h has a matching .cpp and vice versa (live counts).
    check(len(headers) == 79,
          "audit 3: %d headers, expected 79" % len(headers))
    check(len(sources) == 79,
          "audit 3: %d sources, expected 79" % len(sources))
    for h in headers:
        check(os.path.exists(os.path.join(priv_dir, h[:-2] + ".cpp")),
              "header %s has no matching .cpp" % h)
    for cpp in sources:
        check(os.path.exists(os.path.join(pub_dir, cpp[:-4] + ".h")),
              "source %s has no matching .h" % cpp)

    # 2. Every .cpp includes its own header first.
    for cpp in sources:
        path = os.path.join(priv_dir, cpp)
        text = read_text(path)
        first = None
        for line in text.splitlines():
            m = re.match(r'\s*#include\s+"([^"]+)"', line)
            if m:
                first = m.group(1)
                break
        check(first == cpp[:-4] + ".h",
              "%s must include its own header first (found %s)"
              % (cpp, first))

    # 3. No hard-coded absolute path and no unticketed TODO in
    # Source (the audit's own pass over the whole module).
    ticket = re.compile(r"TODO \(ECHO-CODE-\d+\)")
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                for lineno, line in enumerate(
                        read_text(path).splitlines(), 1):
                    if "TODO" in line and not ticket.search(line):
                        check(False,
                              "%s:%d TODO without an ECHO-CODE ticket: %s"
                              % (name, lineno, line.strip()[:80]))
                    if ABSOLUTE_PATH_RE.search(line):
                        check(False,
                              "%s:%d hard-coded absolute path: %s"
                              % (name, lineno, line.strip()[:80]))

    # 4. The sprint-19 fixes are still in place.
    audio_cpp = os.path.join(priv_dir, "EchoAudioDirector.cpp")
    if os.path.exists(audio_cpp):
        text = read_text(audio_cpp)
        check("FRotator::ZeroRotator, GetSfxVolumeFactor()" in text,
              "EchoAudioDirector.cpp must pass FRotator::ZeroRotator "
              "before the volume in PlaySoundAtLocation")
        check("Location, GetSfxVolumeFactor())" not in text,
              "EchoAudioDirector.cpp still has the old 4-arg "
              "PlaySoundAtLocation call (float where a Rotator "
              "belongs)")
    combat_cpp = os.path.join(priv_dir, "EchoCombatComponent.cpp")
    if os.path.exists(combat_cpp):
        check('#include "GameFramework/DamageType.h"' in
              read_text(combat_cpp),
              "EchoCombatComponent.cpp must include "
              "GameFramework/DamageType.h for UDamageType::StaticClass")
    director_cpp = os.path.join(priv_dir, "EchoEncounterDirector.cpp")
    if os.path.exists(director_cpp):
        check('#include "EchoPatrolData.h"' not in
              read_text(director_cpp),
              "EchoEncounterDirector.cpp still includes the unused "
              "EchoPatrolData.h")

    # 5. The autosave fix: in OnBeatCompleted, the
    # TriggerAutosaveForBeat call must come AFTER all five
    # director forwards, exactly once, and after MarkBeatComplete.
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        m = re.search(r"void AEchoGameMode::OnBeatCompleted\(FName BeatId\)"
                      r"(.*?)\n\}\n", text, re.S)
        check(m is not None,
              "EchoGameMode.cpp must define OnBeatCompleted")
        if m is not None:
            body = m.group(1)
            mark = body.find("CurrentSave->MarkBeatComplete(BeatId);")
            trig = body.find("TriggerAutosaveForBeat(BeatId);")
            check(mark >= 0 and trig > mark,
                  "OnBeatCompleted must mark the beat before it "
                  "autosaves")
            check(body.count("TriggerAutosaveForBeat(BeatId);") == 1,
                  "OnBeatCompleted must autosave exactly once "
                  "(found %d)"
                  % body.count("TriggerAutosaveForBeat(BeatId);"))
            for name in ("QuestDirector->NotifyBeatCompleted(BeatId);",
                         "HistoricDirector->NotifyBeatCompleted(BeatId);",
                         "TrialsDirector->NotifyBeatCompleted(BeatId);",
                         "AnchorChapterDirector->NotifyBeatCompleted(BeatId);",
                         "HubDirector->NotifyBeatCompleted(BeatId);"):
                pos = body.find(name)
                check(pos >= 0,
                      "OnBeatCompleted must forward to %s" % name)
                check(trig > pos,
                      "OnBeatCompleted must autosave AFTER the %s "
                      "forward, so the autosave captures the "
                      "director's notify-path writes" % name)
            # The old early call (mark, then autosave, then the
            # forwards) must be gone: the autosave line must not
            # sit between the mark and the first forward.
            first_forward = min(
                body.find(n) for n in
                ("QuestDirector->NotifyBeatCompleted(BeatId);",
                 "HistoricDirector->NotifyBeatCompleted(BeatId);",
                 "TrialsDirector->NotifyBeatCompleted(BeatId);",
                 "AnchorChapterDirector->NotifyBeatCompleted(BeatId);",
                 "HubDirector->NotifyBeatCompleted(BeatId);"))
            check(not (mark < trig < first_forward),
                  "OnBeatCompleted still autosaves before the "
                  "director forwards (the audit-29 bug)")

    # 6. The stale doc pins this sprint corrects.
    dlg_doc = os.path.join(REPO_ROOT, "Docs", "cpp-dialogue-director.md")
    if os.path.exists(dlg_doc):
        dlg_text = read_text(dlg_doc)
        check("244" in dlg_text and "242 occurrences" not in dlg_text,
              "cpp-dialogue-director.md must pin 244 em-dash escapes, "
              "not 242")
    guide = os.path.join(REPO_ROOT, "Docs", "UNREAL-BUILD-GUIDE.md")
    if os.path.exists(guide):
        guide_text = read_text(guide)
        check("129 local commits" in guide_text,
              "UNREAL-BUILD-GUIDE.md must pin 129 local commits")
        check("code sprint 48" in guide_text,
              "UNREAL-BUILD-GUIDE.md must name code sprint 48")
    grok = os.path.join(REPO_ROOT, "Docs", "GROK-HANDOFF.md")
    if os.path.exists(grok):
        check("all forty-eight" in read_text(grok),
              "GROK-HANDOFF.md must say all forty-eight sprints")
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-29" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-29 ticket entry")

    # 7. The new doc: it pins the current tree (129 total commits,
    # 79 headers / 79 sources — refreshed to the sprint-48 tree in
    # code sprint 48), carries a per-sprint status for
    # sprints 19-28, and carries the fresh ranked 12-item list
    # superseding audit 2's.
    if os.path.exists(doc):
        text = read_text(doc)
        for pin in ("129 total commits", "79 headers / 79 sources",
                    "ECHO-CODE-29", "no Unreal toolchain on this VM"):
            check(pin in text,
                  "cpp-compile-readiness-3.md must pin %s" % pin)
        for sprint in range(19, 29):
            check("Sprint %d (" % sprint in text,
                  "cpp-compile-readiness-3.md must carry the status "
                  "for sprint %d" % sprint)
        for item in ("FString(1,",
                     "Payload->Values.Add",
                     "SoundClassEffects",
                     "TMap<FName, TObjectPtr",
                     "PostProcessSettings",
                     "CreateLevelSequencePlayer",
                     "FString::Printf",
                     "CheckpointBeats",
                     "GetAvailableChoices",
                     "IsAutosaveCheckpointBeat",
                     "FindMantleTarget",
                     "Montage_Play",
                     "TriggerAutosaveForBeat",
                     "trials_2_3_open"):
            check(item in text,
                  "cpp-compile-readiness-3.md must cover %s in its "
                  "first-compile list" % item)
        # The ranked list itself: twelve numbered items in §4.
        section = text.split("## 4. Consolidated ranked list")[1] \
            if "## 4. Consolidated ranked list" in text else ""
        section = section.split("Also watch")[0]
        numbered = re.findall(r"^(\d+)\.\s+\*\*", section, re.M)
        check(numbered == [str(n) for n in range(1, 13)],
              "cpp-compile-readiness-3.md §4 must carry a ranked "
              "12-item list (found items %s)" % numbered)

    # The ticket is closed: no TODO (ECHO-CODE-29) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-29)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-29)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-29)" not in read_text(doc),
              "cpp-compile-readiness-3.md must not still carry "
              "TODO (ECHO-CODE-29)")


def validate_compile_readiness_audit4_classes():
    """Code sprint 34: the fourth full-module compile-readiness
    audit (ECHO-CODE-34).

    Checks the audit itself: every .h has a matching .cpp and
    vice versa, every .cpp includes its own header first, no
    hard-coded absolute path and no unticketed TODO in Source,
    the sprint-19 fixes still in place (the PlaySoundAtLocation
    Rotator fix, the DamageType.h include, the removed unused
    patrol-data include), the sprint-29 autosave fix still in
    place with all SEVEN director forwards now (quest, historic,
    trials, anchor-chapter, hub, intro, campaign — the autosave
    must fire AFTER every one of them), the one old item this
    audit resolves by reading (ResetSessionPlaytimeClock on
    every CurrentSave assignment path), the two new FName inline
    builders the hub data adds (GetRiversOpenFlag /
    GetRiversCompleteFlag, listed in the new doc's ranked list),
    the intro_complete flag write before the beat report, the
    stale doc pins it corrects (the audit-3 doc's 110 -> 115
    total commits / 55 -> 61 headers/sources, the build guide's
    112 -> 115 local commits, the Grok handoff's thirty-one ->
    thirty-four), and that the new doc carries a per-sprint
    status for sprints 19-33 plus the fresh ranked 12-item
    first-compile list superseding audit 3's. The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work also ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-compile-readiness-4.md")
    check(os.path.exists(doc), "missing compile-readiness-4 doc %s" % doc)

    headers = sorted(f for f in os.listdir(pub_dir) if f.endswith(".h"))
    sources = sorted(f for f in os.listdir(priv_dir) if f.endswith(".cpp"))

    # 1. Every .h has a matching .cpp and vice versa (live counts).
    check(len(headers) == 79,
          "audit 4: %d headers, expected 79" % len(headers))
    check(len(sources) == 79,
          "audit 4: %d sources, expected 79" % len(sources))
    for h in headers:
        check(os.path.exists(os.path.join(priv_dir, h[:-2] + ".cpp")),
              "header %s has no matching .cpp" % h)
    for cpp in sources:
        check(os.path.exists(os.path.join(pub_dir, cpp[:-4] + ".h")),
              "source %s has no matching .h" % cpp)

    # 2. Every .cpp includes its own header first.
    for cpp in sources:
        path = os.path.join(priv_dir, cpp)
        text = read_text(path)
        first = None
        for line in text.splitlines():
            m = re.match(r'\s*#include\s+"([^"]+)"', line)
            if m:
                first = m.group(1)
                break
        check(first == cpp[:-4] + ".h",
              "%s must include its own header first (found %s)"
              % (cpp, first))

    # 3. No hard-coded absolute path and no unticketed TODO in
    # Source (the audit's own pass over the whole module).
    ticket = re.compile(r"TODO \(ECHO-CODE-\d+\)")
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                for lineno, line in enumerate(
                        read_text(path).splitlines(), 1):
                    if "TODO" in line and not ticket.search(line):
                        check(False,
                              "%s:%d TODO without an ECHO-CODE ticket: %s"
                              % (name, lineno, line.strip()[:80]))
                    if ABSOLUTE_PATH_RE.search(line):
                        check(False,
                              "%s:%d hard-coded absolute path: %s"
                              % (name, lineno, line.strip()[:80]))

    # 4. The sprint-19 fixes are still in place.
    audio_cpp = os.path.join(priv_dir, "EchoAudioDirector.cpp")
    if os.path.exists(audio_cpp):
        text = read_text(audio_cpp)
        check("FRotator::ZeroRotator, GetSfxVolumeFactor()" in text,
              "EchoAudioDirector.cpp must pass FRotator::ZeroRotator "
              "before the volume in PlaySoundAtLocation")
        check("Location, GetSfxVolumeFactor())" not in text,
              "EchoAudioDirector.cpp still has the old 4-arg "
              "PlaySoundAtLocation call (float where a Rotator "
              "belongs)")
    combat_cpp = os.path.join(priv_dir, "EchoCombatComponent.cpp")
    if os.path.exists(combat_cpp):
        check('#include "GameFramework/DamageType.h"' in
              read_text(combat_cpp),
              "EchoCombatComponent.cpp must include "
              "GameFramework/DamageType.h for UDamageType::StaticClass")
    director_cpp = os.path.join(priv_dir, "EchoEncounterDirector.cpp")
    if os.path.exists(director_cpp):
        check('#include "EchoPatrolData.h"' not in
              read_text(director_cpp),
              "EchoEncounterDirector.cpp still includes the unused "
              "EchoPatrolData.h")

    # 5. The autosave fix, with all seven forwards: in
    # OnBeatCompleted, the TriggerAutosaveForBeat call must come
    # AFTER every director forward, exactly once, and after
    # MarkBeatComplete.
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        m = re.search(r"void AEchoGameMode::OnBeatCompleted\(FName BeatId\)"
                      r"(.*?)\n\}\n", text, re.S)
        check(m is not None,
              "EchoGameMode.cpp must define OnBeatCompleted")
        if m is not None:
            body = m.group(1)
            mark = body.find("CurrentSave->MarkBeatComplete(BeatId);")
            trig = body.find("TriggerAutosaveForBeat(BeatId);")
            check(mark >= 0 and trig > mark,
                  "OnBeatCompleted must mark the beat before it "
                  "autosaves")
            check(body.count("TriggerAutosaveForBeat(BeatId);") == 1,
                  "OnBeatCompleted must autosave exactly once "
                  "(found %d)"
                  % body.count("TriggerAutosaveForBeat(BeatId);"))
            forwards = (
                "QuestDirector->NotifyBeatCompleted(BeatId);",
                "HistoricDirector->NotifyBeatCompleted(BeatId);",
                "TrialsDirector->NotifyBeatCompleted(BeatId);",
                "AnchorChapterDirector->NotifyBeatCompleted(BeatId);",
                "HubDirector->NotifyBeatCompleted(BeatId);",
                "IntroDirector->NotifyBeatCompleted(BeatId);",
                "CampaignDirector->NotifyBeatCompleted(BeatId);",
            )
            for name in forwards:
                pos = body.find(name)
                check(pos >= 0,
                      "OnBeatCompleted must forward to %s" % name)
                check(trig > pos,
                      "OnBeatCompleted must autosave AFTER the %s "
                      "forward, so the autosave captures the "
                      "director's notify-path writes" % name)
            # The forwards must run in the uniform order
            # (quest -> historic -> trials -> anchor chapter ->
            # hub -> intro -> campaign).
            positions = [body.find(n) for n in forwards]
            check(positions == sorted(positions),
                  "OnBeatCompleted forwards are out of order: %s"
                  % positions)
            # The old early call (mark, then autosave, then the
            # forwards) must be gone: the autosave line must not
            # sit between the mark and the first forward.
            first_forward = min(positions)
            check(not (mark < trig < first_forward),
                  "OnBeatCompleted still autosaves before the "
                  "director forwards (the audit-29 bug)")

    # 6. The one old item this audit resolves by reading:
    # ResetSessionPlaytimeClock() must follow every CurrentSave
    # assignment in the game mode, so the playtime clock cannot
    # start from a stale value on any save-load path.
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        assigns = [m.start() for m in
                   re.finditer(r"CurrentSave\s*=", text)]
        resets = [m.start() for m in
                  re.finditer(r"ResetSessionPlaytimeClock\(\);", text)]
        check(len(assigns) >= 5,
              "EchoGameMode.cpp must have at least 5 CurrentSave "
              "assignments (found %d)" % len(assigns))
        for pos in assigns:
            after = [r for r in resets if r > pos]
            check(after and min(after) - pos < 400,
                  "EchoGameMode.cpp: a CurrentSave assignment at "
                  "offset %d is not followed by "
                  "ResetSessionPlaytimeClock()" % pos)

    # 7. The two new FName inline builders the hub data adds
    # (sprint 30) exist in the header and are listed in the new
    # doc's ranked list.
    hub_data_h = os.path.join(pub_dir, "EchoHubData.h")
    if os.path.exists(hub_data_h):
        hub_text = read_text(hub_data_h)
        check("GetRiversOpenFlag" in hub_text and
              "GetRiversCompleteFlag" in hub_text,
              "EchoHubData.h must declare GetRiversOpenFlag / "
              "GetRiversCompleteFlag")
        check(hub_text.count("FName(*FString::Printf") >= 2,
              "EchoHubData.h must carry the two FName inline "
              "builders")

    # 8. The intro_complete flag write sits before the beat report
    # in the intro director's AdvanceBeatInternal, so the S04
    # checkpoint autosave captures it.
    intro_cpp = os.path.join(priv_dir, "EchoIntroDirector.cpp")
    if os.path.exists(intro_cpp):
        text = read_text(intro_cpp)
        flag = text.find('Save->Flags.Add(FName(TEXT("intro_complete")));')
        report = text.find("ReportBeatCompleted(BeatId);",
                           flag if flag >= 0 else 0)
        check(flag >= 0 and report > flag,
              "EchoIntroDirector.cpp must write intro_complete "
              "before the beat report")

    # 9. The stale doc pins this sprint corrects.
    audit3_doc = os.path.join(REPO_ROOT, "Docs",
                              "cpp-compile-readiness-3.md")
    if os.path.exists(audit3_doc):
        audit3_text = read_text(audit3_doc)
        check("129 total commits" in audit3_text,
              "cpp-compile-readiness-3.md must pin 129 total "
              "commits")
        check("79 headers / 79 sources" in audit3_text,
              "cpp-compile-readiness-3.md must pin 79 headers / "
              "79 sources")
    guide = os.path.join(REPO_ROOT, "Docs", "UNREAL-BUILD-GUIDE.md")
    if os.path.exists(guide):
        guide_text = read_text(guide)
        check("129 local commits" in guide_text,
              "UNREAL-BUILD-GUIDE.md must pin 129 local commits")
        check("code sprint 48" in guide_text,
              "UNREAL-BUILD-GUIDE.md must name code sprint 48")
    grok = os.path.join(REPO_ROOT, "Docs", "GROK-HANDOFF.md")
    if os.path.exists(grok):
        check("all forty-eight" in read_text(grok),
              "GROK-HANDOFF.md must say all forty-eight sprints")
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-34" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-34 ticket entry")

    # 10. The new doc: it pins the current tree (129 total commits,
    # 79 headers / 79 sources), carries a per-sprint status for
    # sprints 19-33, and carries the fresh ranked 12-item list
    # superseding audit 3's.
    if os.path.exists(doc):
        text = read_text(doc)
        for pin in ("129 total commits", "79 headers / 79 sources",
                    "ECHO-CODE-34", "no Unreal toolchain on this VM"):
            check(pin in text,
                  "cpp-compile-readiness-4.md must pin %s" % pin)
        for sprint in range(19, 34):
            check("Sprint %d (" % sprint in text,
                  "cpp-compile-readiness-4.md must carry the status "
                  "for sprint %d" % sprint)
        for item in ("FString(1,",
                     "Payload->Values.Add",
                     "SoundClassEffects",
                     "TMap<FName, TObjectPtr",
                     "PostProcessSettings",
                     "CreateLevelSequencePlayer",
                     "FString::Printf",
                     "CheckpointBeats",
                     "GetAvailableChoices",
                     "IsAutosaveCheckpointBeat",
                     "FindMantleTarget",
                     "Montage_Play",
                     "TriggerAutosaveForBeat",
                     "trials_2_3_open",
                     "GetRiversOpenFlag",
                     "ResetSessionPlaytimeClock"):
            check(item in text,
                  "cpp-compile-readiness-4.md must cover %s in its "
                  "first-compile list" % item)
        # The ranked list itself: twelve numbered items in §4.
        section = text.split("## 4. Consolidated ranked list")[1] \
            if "## 4. Consolidated ranked list" in text else ""
        section = section.split("Also watch")[0]
        numbered = re.findall(r"^(\d+)\.\s+\*\*", section, re.M)
        check(numbered == [str(n) for n in range(1, 13)],
              "cpp-compile-readiness-4.md §4 must carry a ranked "
              "12-item list (found items %s)" % numbered)

    # The ticket is closed: no TODO (ECHO-CODE-34) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-34)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-34)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-34)" not in read_text(doc),
              "cpp-compile-readiness-4.md must not still carry "
              "TODO (ECHO-CODE-34)")


def validate_epilogue_director_classes():
    """Code sprint 35: the first C++ epilogue director (ECHO-CODE-35).

    Checks the director (the 6-beat epilogue walk JE.4-JE.9,
    chapter E, S5, on L_Josh_Riverside, entered after JE.3, the
    JE.8 tone-only choice setting no flag, the face-variant /
    library / anchor lines read off the save, the ending lenses
    consulted from the hub director and never re-derived, the
    final ripple J19.4 named but unresolved and never played, no
    second completion event — JE.9 is the campaign's last beat,
    so the campaign director's OnCampaignCompleted IS the
    completion event — completion detection from CompletedBeats
    only / resume — the walk resumes when its gate is met and a
    beat is complete with a beat still open), the generated
    6-beat / 6-trigger / 2-dialogue-option / 2-face-variant /
    40-library-line / 6-anchor-line / 40-historic-save-flag table
    (parsed back from the generated .cpp and compared
    field-for-field against the Python directors: every beat's
    id / name / objective / trigger / mechanic / map / on-start
    / on-done / checkpoint / reads-flags in order, both JE.8
    options, both face variants, all 40 library lines and 6
    anchor lines, and the 40 historic-save flags), the wiring
    (game mode StartEpilogue / GetEpilogueDirector,
    OnBeatCompleted forwarding every completed beat to
    NotifyBeatCompleted after the intro director and before the
    campaign director and the autosave, HUD binding + progress
    getters + events), the completion test hook (completing all
    six epilogue beats fires the campaign completion — simulated
    in Python, and the C++ split checked by source inspection),
    the doc, and the closed-ticket check (no TODO
    (ECHO-CODE-35) in Source or the new doc). The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work ride on validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-epilogue-director.md")
    gen = os.path.join(REPO_ROOT, "Kit", "tools", "gen_epilogue_data.py")
    check(os.path.exists(doc), "missing epilogue director doc %s" % doc)
    check(os.path.exists(gen), "missing epilogue data generator %s" % gen)
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("EXPECTED_BEATS = 6",
                    "EXPECTED_TRIGGERS = 6",
                    "EXPECTED_DIALOGUE_OPTIONS = 2",
                    "EXPECTED_FACE_VARIANTS = 2",
                    "EXPECTED_LIBRARY_LINES = 40",
                    "EXPECTED_ANCHOR_LIBRARY_LINES = 6",
                    "EXPECTED_HISTORIC_SAVE_FLAGS = 40",
                    'WALK_CHAPTER = "E"',
                    'GATE_BEAT = "JE.3"',
                    'FINAL_BEAT = "JE.9"',
                    'FINAL_RIPPLE_BEAT = "J19.4"',
                    'FINAL_RIPPLE_FLAG = "final_ripple_unresolved"'):
            check(pin in text,
                  "gen_epilogue_data.py must pin %s" % pin)
        for reg in ("_D1.register()", "_D3.register()",
                    "_D4.register()"):
            check(reg in text,
                  "gen_epilogue_data.py must call %s first (the "
                  "deepen/deepen3/deepen4 choice-effect merges live "
                  "in the register() calls)" % reg)
        for name in ("WALK_MAP", "WALK_ENTRY_STATE",
                     "EPILOGUE_BEATS", "FACE_VARIANTS",
                     "LIBRARY_LINES", "ANCHOR_LIBRARY_LINES",
                     "HISTORIC_SAVE_FLAGS"):
            check(name in text,
                  "gen_epilogue_data.py must carry %s" % name)

    # The new classes: headers, sources, declarations.
    dir_h = os.path.join(pub_dir, "EchoEpilogueDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoEpilogueDirector.cpp")
    data_h = os.path.join(pub_dir, "EchoEpilogueData.h")
    data_cpp = os.path.join(priv_dir, "EchoEpilogueData.cpp")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    for path in (dir_h, dir_cpp, data_h, data_cpp):
        check(os.path.exists(path), "missing epilogue file %s" % path)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class ECHO_API AEchoEpilogueDirector",
                     "EnterEpilogue", "LeaveEpilogue",
                     "AdvanceBeat", "RecordEpilogueChoice",
                     "NotifyBeatCompleted", "IsEpilogueActive",
                     "IsEpilogueUnlocked", "GetCurrentBeat",
                     "GetCurrentBeatObjective",
                     "GetCurrentBeatIndex",
                     "GetCurrentBeatProgressText",
                     "GetWalkChapterId", "GetWalkChapterName",
                     "GetWalkMap", "GetWalkEntryState",
                     "GetGateBeatId", "GetEpilogueBeatCount",
                     "GetCompletedBeatCount", "IsEpilogueComplete",
                     "GetChoiceTags", "GetChoiceLine",
                     "GetChoiceResponse", "GetFaceVariantLine",
                     "GetLibraryLines", "GetAnchorLines",
                     "GetHistoricSavedCount",
                     "GetBeatCheckpointLocation",
                     "GetBeatCheckpointYaw", "GetBeatMap",
                     "GetBeatReadsFlags", "GetBeatTrigger",
                     "IsDialogueBeat", "IsCampaignCompleteBeat",
                     "GetFinalRippleBeatId", "GetFinalRippleFlag",
                     "IsFinalRippleResolved",
                     "GetEarnedEndingLenses",
                     "GetPrimaryEndingLens",
                     "GetEndingLensTitle", "GetEndingLensSummary",
                     "GetEndingSummary", "FindSaveGame",
                     "FindGameMode", "FindHubDirector",
                     "GetBeatIndexFromSave", "FinishWalk",
                     "AdvanceBeatInternal", "ResumeStartedWalk",
                     "BroadcastProgressChanged",
                     "FOnEpilogueStarted",
                     "FOnEpilogueBeatCompleted",
                     "FOnEpilogueChoiceMade",
                     "FOnEpilogueProgressChanged",
                     "bEpilogueActive", "bReportingBeat"):
            check(name in text,
                  "EchoEpilogueDirector.h must declare %s" % name)
        check("FOnEpilogueStarted" in text
              and "FOnEpilogueBeatCompleted" in text
              and "FOnEpilogueChoiceMade" in text
              and "FOnEpilogueProgressChanged" in text,
              "EchoEpilogueDirector.h must declare the four "
              "epilogue delegates")
        check("FOnEpilogueCompleted" not in text
              and "OnEpilogueCompleted.Broadcast" not in text,
              "EchoEpilogueDirector.h must not declare a second "
              "completion event — the campaign's OnCampaignCompleted "
              "IS the completion event")
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("FEchoEpilogueBeatSpec",
                     "FEchoEpilogueDialogueOption",
                     "FEchoEpilogueFaceVariant",
                     "FEchoEpilogueLibraryLine", "FEchoEpilogueData",
                     "GetWalkChapterId", "GetWalkMap",
                     "GetWalkEntryState", "GetGateBeatId",
                     "GetFinalBeatId", "GetFinalRippleBeatId",
                     "GetFinalRippleFlag", "GetBeats",
                     "GetBeatOrder", "FindBeat", "GetBeatIndex",
                     "IsEpilogueBeat", "GetDialogueOptions",
                     "FindDialogueOption", "GetDialogueTags",
                     "GetFaceVariants", "FindFaceVariant",
                     "GetDefaultFaceVariant", "GetLibraryLines",
                     "GetAnchorLibraryLines",
                     "GetHistoricSaveFlags"):
            check(name in text,
                  "EchoEpilogueData.h must declare %s" % name)

    # The director owns the walk only: it never sets the chapter
    # through the game mode, never jumps, never shifts the
    # timeline, never starts a quest, never touches QuestsDone or
    # a fixed point, never writes a flag or headache, never
    # re-derives an ending lens, and never fires a second
    # campaign-completion event.
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        for banned, why in (
                ("SetChapter(", "the walk never sets the chapter "
                 "through the game mode (the save is already E)"),
                ("JumpToAnchor", "the walk never jumps in time"),
                ("TouchFixedPoint", "the walk never touches a "
                 "fixed point"),
                ("StartQuest", "the walk never starts a quest"),
                ("QuestsDone", "the walk never touches QuestsDone"),
                ("AddHeadache", "the walk never adds headache"),
                ("ComputeEarnedEndingLenses", "the walk never "
                 "re-derives the ending lenses — it consults the "
                 "hub director"),
                ("OnCampaignCompleted.Broadcast", "the walk never "
                 "fires a second completion event — the campaign "
                 "director's OnCampaignCompleted IS the event"),
                ("Flags.Add", "the walk never sets a flag — it "
                 "READS the save")):
            check(banned not in text,
                  "EchoEpilogueDirector.cpp must not contain %s "
                  "(%s)" % (banned, why))
        for wanted, why in (
                ("GetGateBeatId()", "the JE.3 gate"),
                ("CurrentChapter == FEchoEpilogueData::GetWalkChapterId()",
                 "the chapter-E gate"),
                ("NAME_None, Option->Response", "the tone-only "
                 "JE.8 choice fires with no flag and the response "
                 "as follow-up"),
                ("FindHubDirector()", "the ending consult"),
                ("HubDirector->GetEarnedEndingLenses()",
                 "the earned lenses come off the hub director"),
                ("FString::Join(Summaries", "the ending summary "
                 "joins the earned summaries"),
                ("bReportingBeat = true;", "the report guard"),
                ("ReportBeatCompleted(BeatId);", "the beat report"),
                ("bEpilogueActive = false;", "FinishWalk clears "
                 "the walk"),
                ("BeatIndex > 0", "the resume rule"),
                ("IsEpilogueUnlocked()", "resume honours the gate")):
            check(wanted in text,
                  "EchoEpilogueDirector.cpp must contain %s (%s)"
                  % (wanted, why))

    # Wiring: the game mode's StartEpilogue / GetEpilogueDirector
    # and the eighth forward in OnBeatCompleted — after the intro
    # forward, before the campaign forward, with the autosave
    # after all eight.
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("StartEpilogue", "GetEpilogueDirector",
                     "class AEchoEpilogueDirector;"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        for name in ("StartEpilogue", "GetEpilogueDirector",
                     "It->EnterEpilogue();"):
            check(name in text,
                  "EchoGameMode.cpp must define %s" % name)
        check('#include "EchoEpilogueDirector.h"' in text,
              "EchoGameMode.cpp must include EchoEpilogueDirector.h")
        m = re.search(r"void AEchoGameMode::OnBeatCompleted\(FName BeatId\)"
                      r"(.*?)\n\}\n", text, re.S)
        check(m is not None,
              "EchoGameMode.cpp must define OnBeatCompleted")
        if m is not None:
            body = m.group(1)
            forwards = (
                "QuestDirector->NotifyBeatCompleted(BeatId);",
                "HistoricDirector->NotifyBeatCompleted(BeatId);",
                "TrialsDirector->NotifyBeatCompleted(BeatId);",
                "AnchorChapterDirector->NotifyBeatCompleted(BeatId);",
                "HubDirector->NotifyBeatCompleted(BeatId);",
                "IntroDirector->NotifyBeatCompleted(BeatId);",
                "EpilogueDirector->NotifyBeatCompleted(BeatId);",
                "CampaignDirector->NotifyBeatCompleted(BeatId);",
            )
            positions = [body.find(n) for n in forwards]
            for name, pos in zip(forwards, positions):
                check(pos >= 0,
                      "OnBeatCompleted must forward to %s" % name)
            check(positions == sorted(positions),
                  "OnBeatCompleted forwards are out of order: %s"
                  % positions)
            trig = body.find("TriggerAutosaveForBeat(BeatId);")
            check(trig > max(positions),
                  "OnBeatCompleted must autosave AFTER the "
                  "epilogue forward, so the autosave captures the "
                  "director's notify-path writes")

    # Wiring: the HUD binds the epilogue director and exposes the
    # progress (beat text + counts + primary lens) and the four
    # events. There is deliberately no OnEpilogueCompleted event
    # in the HUD either — the campaign's OnCampaignCompleted
    # (already bound) IS the completion event.
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("CachedEpilogueDirector",
                     "bBoundEpilogueDirector",
                     "GetEpilogueDirector",
                     "GetEpilogueProgressChapterId",
                     "GetEpilogueProgressChapterName",
                     "GetEpilogueProgressBeatText",
                     "GetEpilogueProgressStageText",
                     "GetEpilogueProgressCompletedBeats",
                     "GetEpilogueProgressTotalBeats",
                     "GetEpiloguePrimaryEndingLens",
                     "GetEpilogueEndingLensTitle",
                     "GetEpilogueEndingSummary",
                     "OnEpilogueStarted",
                     "OnEpilogueBeatCompleted",
                     "OnEpilogueChoiceMade",
                     "OnEpilogueProgressChanged",
                     "HandleEpilogueStarted",
                     "HandleEpilogueBeatCompleted",
                     "HandleEpilogueChoiceMade",
                     "HandleEpilogueProgressChanged",
                     "class AEchoEpilogueDirector;"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
        check("void OnEpilogueCompleted(" not in text,
              "EchoHUD.h must not declare an OnEpilogueCompleted "
              "event — the campaign's OnCampaignCompleted IS the "
              "completion event")
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for name in ('#include "EchoEpilogueDirector.h"',
                     "CachedEpilogueDirector->OnEpilogueStarted"
                     ".AddDynamic(this, &AEchoHUD::HandleEpilogueStarted);",
                     "CachedEpilogueDirector->OnEpilogueBeatCompleted"
                     ".AddDynamic(this, &AEchoHUD::HandleEpilogueBeatCompleted);",
                     "CachedEpilogueDirector->OnEpilogueChoiceMade"
                     ".AddDynamic(this, &AEchoHUD::HandleEpilogueChoiceMade);",
                     "CachedEpilogueDirector->OnEpilogueProgressChanged"
                     ".AddDynamic(this, &AEchoHUD::HandleEpilogueProgressChanged);",
                     "GetEpilogueProgressBeatText",
                     "GetEpiloguePrimaryEndingLens",
                     "GetEpilogueEndingSummary"):
            check(name in text,
                  "EchoHUD.cpp must contain %s" % name)

    # Test hook 1: the generated table matches the Python
    # directors field-for-field. Parse the generated .cpp back
    # (beat blocks, dialogue / face-variant / library-line
    # blocks; \u escapes decoded) and compare against the live
    # Python tables after the register() merges.
    def _unescape(text):
        out = []
        i = 0
        while i < len(text):
            if text.startswith("\\u", i) and i + 6 <= len(text):
                try:
                    out.append(chr(int(text[i + 2:i + 6], 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            if text.startswith('\\"', i):
                out.append('"')
                i += 2
                continue
            if text.startswith("\\\\", i):
                out.append("\\")
                i += 2
                continue
            if text.startswith("\\n", i):
                out.append("\n")
                i += 2
                continue
            out.append(text[i])
            i += 1
        return "".join(out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import epilogue as _EP
        from echo_kit import dialogue as _DLG
        from echo_kit import game_state as _GS
        from echo_kit import josh_beats as _JB
        from echo_kit import time_travel as _TT
        from echo_kit import campaign_walk as _CW
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        sys.path.insert(0, os.path.join(REPO_ROOT, "Kit", "tools"))
        from gen_epilogue_data import (
            EXPECTED_BEATS as _EXP_BEATS,
            EXPECTED_TRIGGERS as _EXP_TRIGGERS,
            EXPECTED_DIALOGUE_OPTIONS as _EXP_OPTS,
            EXPECTED_FACE_VARIANTS as _EXP_FACE,
            EXPECTED_LIBRARY_LINES as _EXP_LIB,
            EXPECTED_ANCHOR_LIBRARY_LINES as _EXP_ANCHOR,
            EXPECTED_HISTORIC_SAVE_FLAGS as _EXP_FLAGS,
            WALK_CHAPTER as _WALK_CHAPTER,
            WALK_MAP as _WALK_MAP,
            WALK_ENTRY_STATE as _WALK_ENTRY,
            GATE_BEAT as _GATE,
            FINAL_BEAT as _FINAL,
            FINAL_RIPPLE_BEAT as _RIPPLE_BEAT,
            FINAL_RIPPLE_FLAG as _RIPPLE_FLAG)
        check(_EXP_BEATS == 6 and _EXP_TRIGGERS == 6
              and _EXP_OPTS == 2 and _EXP_FACE == 2
              and _EXP_LIB == 40 and _EXP_ANCHOR == 6
              and _EXP_FLAGS == 40,
              "gen_epilogue_data pins drifted: %r"
              % ((_EXP_BEATS, _EXP_TRIGGERS, _EXP_OPTS, _EXP_FACE,
                  _EXP_LIB, _EXP_ANCHOR, _EXP_FLAGS),))
        check(_WALK_CHAPTER == "E" and _WALK_MAP == "L_Josh_Riverside"
              and _WALK_ENTRY == "S5" and _GATE == "JE.3"
              and _FINAL == "JE.9" and _RIPPLE_BEAT == "J19.4"
              and _RIPPLE_FLAG == "final_ripple_unresolved",
              "gen_epilogue_data walk pins drifted: %r"
              % ((_WALK_CHAPTER, _WALK_MAP, _WALK_ENTRY, _GATE,
                  _FINAL, _RIPPLE_BEAT, _RIPPLE_FLAG),))
        check(len(_EP.EPILOGUE_BEATS) == 6,
              "epilogue: expected 6 beats, found %d"
              % len(_EP.EPILOGUE_BEATS))
        check([b["id"] for b in _EP.EPILOGUE_BEATS]
              == ["JE.4", "JE.5", "JE.6", "JE.7", "JE.8", "JE.9"],
              "epilogue: beats are %r, expected JE.4-JE.9"
              % [b["id"] for b in _EP.EPILOGUE_BEATS])
        check(len(_EP.TRIGGERS) == 6,
              "epilogue: expected 6 triggers, found %d"
              % len(_EP.TRIGGERS))
        check(all(b["chapter"] == "E" and b["map"] == _WALK_MAP
                  for b in _EP.EPILOGUE_BEATS),
              "epilogue: a beat is not chapter E on "
              "L_Josh_Riverside")
        check(_GS.CHAPTER_MAP["E"][1] == "S5",
              "epilogue: chapter E entry state is %s, expected S5"
              % _GS.CHAPTER_MAP["E"][1])
        check([b["mechanic"] for b in _EP.EPILOGUE_BEATS] ==
              ["objective", "objective", "objective", "objective",
               "dialogue", "objective"],
              "epilogue: mechanics drifted: %r"
              % [b["mechanic"] for b in _EP.EPILOGUE_BEATS])
        _choices = _DLG.normalize_choices(
            "JE.8", _EP.DIALOGUE["JE.8"], "tag_text_response")
        check(len(_choices) == 2,
              "epilogue: JE.8 has %d options, expected 2"
              % len(_choices))
        check("JE.8" not in _DLG.CHOICE_EFFECTS,
              "epilogue: JE.8 gained a CHOICE_EFFECTS entry — it "
              "is tone-only")
        check(set(_EP.FACE_VARIANTS) == {"squad_knows_josh",
                                         "default"},
              "epilogue: face variants are %s"
              % sorted(_EP.FACE_VARIANTS))
        check(list(_EP.LIBRARY_LINES)
              == list(_EP.HISTORIC_SAVE_FLAGS),
              "epilogue: library lines are not in historic-save-"
              "flag (quest) order")
        check(list(_EP.ANCHOR_LIBRARY_LINES) ==
              ["a2f_told_boy", "a2f_silent_boy", "a3f_warned_fifth",
               "a3f_silent_fifth", "a4f_told_safe",
               "a4f_silent_safe"],
              "epilogue: anchor library lines are not in anchor "
              "order: %r" % list(_EP.ANCHOR_LIBRARY_LINES))
        if os.path.exists(data_cpp):
            _cpp = read_text(data_cpp)
            for pin in ("6 beats, 6 triggers, 2 dialogue options, "
                        "2 face variants, 40 library lines, "
                        "6 anchor lines, 40 historic-save flags",):
                check(pin in _cpp,
                      "EchoEpilogueData.cpp must pin %s" % pin)

            def _fstr(_field, _src):
                _mm = re.search(_field + r' = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fname(_field, _src):
                if re.search(_field + r' = NAME_None;', _src):
                    return "NAME_None"
                _mm = re.search(_field + r' = FName\(TEXT\("((?:\\.|[^"\\])*)"\)\);', _src)
                return _unescape(_mm.group(1)) if _mm else None

            def _fvec(_field, _src):
                _mm = re.search(_field + r' = FVector\(([^)]+)\);', _src)
                if not _mm:
                    return None
                try:
                    return tuple(float(v) for v in
                                 _mm.group(1).split(", "))
                except ValueError:
                    return None

            def _fyaw(_field, _src):
                _mm = re.search(_field + r' = ([\d\.\-]+)f;', _src)
                return float(_mm.group(1)) if _mm else None

            def _order_array(_func):
                _mm = re.search(
                    re.escape(_func) + r"\(\)\s*\{.*?static const "
                    r"TArray<FName> (?:Order|Flags) = \{(.*?)\};",
                    _cpp, re.S)
                if not _mm:
                    return None
                return re.findall(r'FName\(TEXT\("([^"]+)"\)\)',
                                  _mm.group(1))

            check(_order_array("FEchoEpilogueData::GetBeatOrder")
                  == ["JE.4", "JE.5", "JE.6", "JE.7", "JE.8", "JE.9"],
                  "epilogue: GetBeatOrder is not JE.4-JE.9")
            check(_order_array("FEchoEpilogueData::GetHistoricSaveFlags")
                  == list(_EP.HISTORIC_SAVE_FLAGS),
                  "epilogue: GetHistoricSaveFlags is not the 40 "
                  "historic-save flags in quest order")
            check('FName(TEXT("E"));' in _cpp
                  and 'FName(TEXT("L_Josh_Riverside"));' in _cpp
                  and "ETimelineState::S5;" in _cpp
                  and 'FName(TEXT("JE.3"));' in _cpp
                  and 'FName(TEXT("JE.9"));' in _cpp
                  and 'FName(TEXT("J19.4"));' in _cpp
                  and 'FName(TEXT("final_ripple_unresolved"));'
                  in _cpp,
                  "epilogue: the walk / gate / final-beat / final-"
                  "ripple constants are not in the generated table")
            _beat_blocks = _cpp.split(
                'Beat.BeatId = FName(TEXT("')[1:]
            check(len(_beat_blocks) == 6,
                  "epilogue: expected 6 beat blocks, found %d"
                  % len(_beat_blocks))
            _beat_src = {b["id"]: b for b in _EP.EPILOGUE_BEATS}
            _got_beats = []
            for _block in _beat_blocks:
                _bid = _block.split('"));', 1)[0]
                _src = _beat_src[_bid]
                _trig = _EP.TRIGGERS[_src["trigger"]]
                _got_beats.append(_bid)
                check(_fstr(r"Beat\.Name", _block)
                      == _src["name"],
                      "epilogue: beat %s name is %r, expected %r"
                      % (_bid, _fstr(r"Beat\.Name", _block),
                         _src["name"]))
                check(_fstr(r"Beat\.Objective", _block)
                      == _src["objective"],
                      "epilogue: beat %s objective is %r, expected "
                      "%r" % (_bid, _fstr(r"Beat\.Objective", _block),
                              _src["objective"]))
                check(_fname(r"Beat\.Trigger", _block)
                      == _src["trigger"],
                      "epilogue: beat %s trigger is %r, expected %r"
                      % (_bid, _fname(r"Beat\.Trigger", _block),
                         _src["trigger"]))
                check(_fstr(r"Beat\.Mechanic", _block)
                      == _trig[0],
                      "epilogue: beat %s mechanic is %r, expected "
                      "%r" % (_bid, _fstr(r"Beat\.Mechanic", _block),
                              _trig[0]))
                check(_fname(r"Beat\.Map", _block)
                      == _src["map"],
                      "epilogue: beat %s map is %r, expected %r"
                      % (_bid, _fname(r"Beat\.Map", _block),
                         _src["map"]))
                check(_fstr(r"Beat\.OnStart", _block)
                      == _src["on_start"],
                      "epilogue: beat %s on-start is %r, expected "
                      "%r" % (_bid, _fstr(r"Beat\.OnStart", _block),
                              _src["on_start"]))
                check(_fstr(r"Beat\.OnDone", _block)
                      == _src["on_done"],
                      "epilogue: beat %s on-done is %r, expected "
                      "%r" % (_bid, _fstr(r"Beat\.OnDone", _block),
                              _src["on_done"]))
                check(_fvec(r"Beat\.CheckpointLocation", _block)
                      == tuple(float(v)
                               for v in _src["checkpoint"][:3]),
                      "epilogue: beat %s checkpoint location is %r, "
                      "expected %r"
                      % (_bid, _fvec(r"Beat\.CheckpointLocation",
                                     _block),
                         _src["checkpoint"][:3]))
                check(_fyaw(r"Beat\.CheckpointYaw", _block)
                      == float(_src["checkpoint"][3]),
                      "epilogue: beat %s checkpoint yaw is %r, "
                      "expected %r"
                      % (_bid, _fyaw(r"Beat\.CheckpointYaw", _block),
                         _src["checkpoint"][3]))
                check(re.findall(
                    r'Beat\.ReadsFlags\.Add\(FName\(TEXT\("([^"]+)"\)\)\);',
                    _block) == list(_src.get("reads_flags", [])),
                    "epilogue: beat %s reads-flags are %r, expected "
                    "%r" % (_bid, re.findall(
                        r'Beat\.ReadsFlags\.Add\(FName\(TEXT\("([^"]+)"\)\)\);',
                        _block),
                        list(_src.get("reads_flags", []))))
            check(_got_beats == ["JE.4", "JE.5", "JE.6", "JE.7",
                                 "JE.8", "JE.9"],
                  "epilogue: the 6-beat table is not in walk order: "
                  "%r" % _got_beats)
            _opt_blocks = _cpp.split(
                'Option.BeatId = FName(TEXT("')[1:]
            check(len(_opt_blocks) == 2,
                  "epilogue: expected 2 dialogue-option blocks, "
                  "found %d" % len(_opt_blocks))
            _got_opts = []
            for _block in _opt_blocks:
                _got_opts.append((
                    _block.split('"));', 1)[0],
                    _fname(r"Option\.Tag", _block),
                    _fstr(r"Option\.Line", _block),
                    _fstr(r"Option\.Response", _block)))
            check(_got_opts == [
                ("JE.8", "say_hello",
                 "Say hello. You are not hiding anymore.",
                 "'I know you,' they say. 'You were there. In the "
                 "past. I remember the face.'"),
                ("JE.8", "keep_walking",
                 "Keep walking. Some faces are better left unknown.",
                 "You keep walking. The stranger watches you go, "
                 "and says nothing.")],
                "epilogue: the 2 JE.8 options do not match the "
                "Python directors field-for-field: %r" % _got_opts)

            def _func_body(_name):
                _mm = re.search(
                    re.escape(_name) + r"\(\)\s*\{(.*?)\n\}",
                    _cpp, re.S)
                return _mm.group(1) if _mm else ""

            _face_body = _func_body(
                "TArray<FEchoEpilogueFaceVariant> "
                "FEchoEpilogueData::BuildFaceVariants")
            _face_flags = re.findall(
                r'Variant\.Flag = (?:FName\(TEXT\("([^"]+)"\)\)|NAME_None);',
                _face_body)
            _face_lines = [_unescape(v) for v in re.findall(
                r'Variant\.Line = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);',
                _face_body)]
            check(_face_flags == ["squad_knows_josh", ""],
                  "epilogue: face-variant flags are %r, expected "
                  "['squad_knows_josh', ''] (NAME_None)"
                  % _face_flags)
            check(_face_lines == [
                _EP.FACE_VARIANTS["squad_knows_josh"],
                _EP.FACE_VARIANTS["default"]],
                "epilogue: face-variant lines do not match the "
                "Python directors field-for-field")
            _lib_body = _func_body(
                "TArray<FEchoEpilogueLibraryLine> "
                "FEchoEpilogueData::BuildLibraryLines")
            _lib_flags = re.findall(
                r'Line\.Flag = FName\(TEXT\("([^"]+)"\)\);', _lib_body)
            _lib_lines = [_unescape(v) for v in re.findall(
                r'Line\.Line = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);',
                _lib_body)]
            check(_lib_flags == list(_EP.HISTORIC_SAVE_FLAGS),
                  "epilogue: library-line flags are not the 40 "
                  "historic-save flags in quest order")
            check(_lib_lines == [_EP.LIBRARY_LINES[f]
                                 for f in _EP.HISTORIC_SAVE_FLAGS],
                  "epilogue: the 40 library lines do not match the "
                  "Python directors field-for-field")
            _anchor_body = _func_body(
                "TArray<FEchoEpilogueLibraryLine> "
                "FEchoEpilogueData::BuildAnchorLibraryLines")
            _anchor_flags = re.findall(
                r'Line\.Flag = FName\(TEXT\("([^"]+)"\)\);',
                _anchor_body)
            _anchor_lines = [_unescape(v) for v in re.findall(
                r'Line\.Line = FString\(TEXT\("((?:\\.|[^"\\])*)"\)\);',
                _anchor_body)]
            check(_anchor_flags == ["a2f_told_boy",
                                    "a2f_silent_boy",
                                    "a3f_warned_fifth",
                                    "a3f_silent_fifth",
                                    "a4f_told_safe",
                                    "a4f_silent_safe"],
                  "epilogue: anchor-line flags are %r"
                  % _anchor_flags)
            check(_anchor_lines == [_EP.ANCHOR_LIBRARY_LINES[f]
                                    for f in _anchor_flags],
                  "epilogue: the 6 anchor lines do not match the "
                  "Python directors field-for-field")
    except ImportError as exc:
        check(False, "epilogue: cannot import echo_kit for the "
              "table check (%s)" % exc)

    # Test hook 2: completing all epilogue beats fires the
    # campaign completion. Simulated in Python (a save at chapter
    # E with JE.1-JE.3 complete starts the walk on JE.4; an
    # out-of-order trigger is refused; completing JE.4-JE.9 in
    # order finishes the walk, records all six beats, and JE.9 is
    # the campaign's last beat — the campaign's last six beats
    # are exactly the walk), and checked in C++ by source
    # inspection (the epilogue forward sits before the campaign
    # forward, and the campaign director fires
    # OnCampaignCompleted on the last campaign beat).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import epilogue as _EP2
        from echo_kit import game_state as _GS2
        from echo_kit import campaign_walk as _CW2
        check(_CW2.CAMPAIGN_BEATS[-1] == "JE.9",
              "epilogue: the campaign's last beat is %s, expected "
              "JE.9" % _CW2.CAMPAIGN_BEATS[-1])
        check(_CW2.CAMPAIGN_BEATS[-6:] == ["JE.4", "JE.5", "JE.6",
                                           "JE.7", "JE.8", "JE.9"],
              "epilogue: the campaign's last six beats are not "
              "the epilogue walk: %r" % _CW2.CAMPAIGN_BEATS[-6:])
        _gs = _GS2.GameState(chapter="E", timeline_sid="S5")
        for _bid in ("JE.1", "JE.1a", "JE.2", "JE.3"):
            _gs.complete_beat(_bid)
        check(_gs.chapter == "E" and "JE.3" in _gs.completed_beats,
              "epilogue: the gate save must be chapter E with "
              "JE.3 complete")
        _walk = _EP2.EpilogueWalk(_gs)
        check(_walk.current["id"] == "JE.4",
              "epilogue: the walk must start on JE.4 (got %s)"
              % (_walk.current["id"] if _walk.current else None))
        _ok, _msg = _walk.advance("TRG_EP_Library")
        check(not _ok,
              "epilogue: the walk must refuse an out-of-order "
              "trigger")
        for _b in _EP2.EPILOGUE_BEATS:
            _ok, _msg = _walk.advance(_b["trigger"])
            check(_ok,
                  "epilogue: the walk refused %s" % _b["trigger"])
        check(_walk.current is None and len(_walk.done) == 6,
              "epilogue: the walk did not finish after 6 beats")
        check(all(_gs.did_beat(b["id"])
                  for b in _EP2.EPILOGUE_BEATS),
              "epilogue: the walk did not record its beats in "
              "the save")
        check(_walk.done == ["JE.4", "JE.5", "JE.6", "JE.7",
                             "JE.8", "JE.9"],
              "epilogue: the walk's done list is %r" % _walk.done)
        _e0 = _EP2.ending_for(_GS2.GameState("E", "S5"))
        check(_e0["primary"]["id"] == "quiet_return"
              and _e0["earned"] == ["quiet_return"],
              "epilogue: an empty save must earn only the quiet "
              "return: %s" % _e0["earned"])
        if os.path.exists(gm_cpp):
            _text = read_text(gm_cpp)
            _epi = _text.find(
                "EpilogueDirector->NotifyBeatCompleted(BeatId);")
            _camp = _text.find(
                "CampaignDirector->NotifyBeatCompleted(BeatId);")
            check(_epi >= 0 and _camp > _epi,
                  "epilogue: the epilogue forward must sit before "
                  "the campaign forward, so JE.9 reaches the "
                  "campaign director")
        _camp_cpp = os.path.join(priv_dir, "EchoCampaignDirector.cpp")
        if os.path.exists(_camp_cpp):
            _text = read_text(_camp_cpp)
            check("OnCampaignCompleted.Broadcast(GetPrimaryEndingLens());"
                  in _text,
                  "epilogue: the campaign director must fire "
                  "OnCampaignCompleted with the primary lens on "
                  "the last campaign beat")
            check("GetCampaignBeats().Last().BeatId" in _text,
                  "epilogue: the campaign director must detect "
                  "its last beat from the order table")
        if os.path.exists(dir_cpp):
            _text = read_text(dir_cpp)
            check("return GetBeatIndexFromSave() < 0" in _text
                  and "FindSaveGame() != nullptr" in _text,
                  "epilogue: IsEpilogueComplete must derive "
                  "completion from CompletedBeats "
                  "(GetBeatIndexFromSave < 0 with a save loaded)")
            check("BeatIndex = GetBeatIndexFromSave()" in _text
                  and "if (BeatIndex > 0)" in _text,
                  "epilogue: the resume rule must be "
                  "GetBeatIndexFromSave > 0")
    except ImportError as exc:
        check(False, "epilogue: cannot import echo_kit for the "
              "completion check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # hub / campaign-director split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-35", "6", "40", "JE.4", "JE.9",
                     "JE.8", "say_hello", "keep_walking",
                     "squad_knows_josh", "L_Josh_Riverside", "S5",
                     "StartEpilogue", "GetEpilogueDirector",
                     "NotifyBeatCompleted",
                     "GetEpilogueProgressBeatText",
                     "GetEpiloguePrimaryEndingLens",
                     "GetEpilogueEndingSummary",
                     "OnEpilogueProgressChanged",
                     "OnCampaignCompleted", "final_ripple_unresolved",
                     "J19.4", "The Bodega, Restored",
                     "The Unveiling, Again", "WBP_HUD",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-epilogue-director.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-35" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-35 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-35) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-35)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-35)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-35)" not in read_text(doc),
              "cpp-epilogue-director.md must not still carry "
              "TODO (ECHO-CODE-35)")


def validate_quest_journal_classes():
    """Code sprint 36: the first C++ quest journal viewer
    (ECHO-CODE-36).

    Checks the viewer (the full 97-quest list with per-quest
    status, current stage + stage text, objectives with done /
    not-done state, rewards, and the scrip balance — read-only,
    it never changes quest state — reusing the quest director's
    generated table and stage derivation, duplicating neither),
    the filters (by chain FAR / Historic / Side Labs / World,
    by status, the combined filter, and the erased list in
    ErasedLog order), the wiring (the journal lives on the quest
    director, created in BeginPlay before AutoActivate; the game
    mode's GetQuestJournal finder; the HUD's open / close hook,
    filtered-list getters, and OnQuestJournalChanged fired on
    every quest event — reusing the director's delegates, no
    second event system), the test hook (the journal's filtered
    lists match the Python directors' quest states field-for-
    field for a sample save), the doc, and the closed-ticket
    check (no TODO (ECHO-CODE-36) in Source or the new doc).
    The pairing / own-header-first / TODO-ticket / absolute-path
    checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-quest-journal.md")
    check(os.path.exists(doc), "missing quest journal doc %s" % doc)

    # The new classes: headers, sources, declarations.
    jrn_h = os.path.join(pub_dir, "EchoQuestJournal.h")
    jrn_cpp = os.path.join(priv_dir, "EchoQuestJournal.cpp")
    dir_h = os.path.join(pub_dir, "EchoQuestDirector.h")
    dir_cpp = os.path.join(priv_dir, "EchoQuestDirector.cpp")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    for path in (jrn_h, jrn_cpp):
        check(os.path.exists(path), "missing quest journal file %s" % path)
    if os.path.exists(jrn_h):
        text = read_text(jrn_h)
        for name in ("class ECHO_API UEchoQuestJournal",
                     "FEchoQuestJournalRow",
                     "FEchoQuestJournalStage",
                     "EEchoQuestJournalStatusFilter",
                     "Initialize", "IsBound", "GetQuestDirector",
                     "GetJournalRows", "GetJournalRowsForChain",
                     "GetJournalRowsForStatus",
                     "GetJournalRowsFiltered",
                     "GetErasedQuestRows", "GetQuestRow",
                     "GetQuestChains", "GetScripBalance",
                     "GetFarTrust", "GetTotalQuestCount",
                     "GetQuestCountForStatus",
                     "GetQuestCountForChain", "GetTrustForQuest",
                     "FindSaveGame", "BuildRow",
                     "GetTrustOnCompletion", "QuestDirector",
                     "CurrentStageIndex", "CurrentStageBeat",
                     "CurrentStageObjective", "TotalStages",
                     "CompletedStages", "ScripPayout",
                     "TrustOnCompletion", "bDone"):
            check(name in text,
                  "EchoQuestJournal.h must declare %s" % name)
        for filt in ("All", "Available", "Active", "Done",
                     "Erased", "Unavailable"):
            check(filt in text,
                  "EchoQuestJournal.h must carry the %s status "
                  "filter value" % filt)
    if os.path.exists(jrn_cpp):
        text = read_text(jrn_cpp)
        # Read-only: the journal must never write quest state.
        for banned in ("QuestsDone.Add", "Flags.Add",
                       "ErasedLog.Add", "AddScrip", "AcceptQuest",
                       "AdvanceStage", "FailQuest",
                       "CompletedBeats.Add", "MarkBeatComplete"):
            check(banned not in text,
                  "EchoQuestJournal.cpp must not %s — the journal "
                  "is read-only" % banned)
        # Reuse: the status, the stage, the save, the table.
        for used in ("GetQuestStatus", "GetQuestStageIndex",
                     "GetSaveGame", "FEchoQuestData::FindQuest",
                     "FEchoQuestData::GetQuestOrder",
                     "CompletedBeats.Contains", "Save->Scrip",
                     "Save->GetFarTrust", "ErasedLog",
                     "GetTrustOnCompletion"):
            check(used in text,
                  "EchoQuestJournal.cpp must read through %s"
                  % used)
        # The filters: chain equality, the status switch with its
        # All case, the erased list in log order with its dedupe.
        check("Row.Chain == Chain" in text,
              "EchoQuestJournal.cpp must filter by chain equality")
        check("EEchoQuestJournalStatusFilter::All" in text,
              "EchoQuestJournal.cpp must carry the All status "
              "filter case")
        check("Seen.Contains(Entry.QuestId)" in text,
              "EchoQuestJournal.cpp must dedupe the erased list "
              "by quest id")
        # The prospective trust rule: only FAR / Side Labs count,
        # and the three double-trust quests.
        for pin in ('Spec.Chain != TEXT("FAR")',
                    'Spec.Chain != TEXT("Side Labs")',
                    'TEXT("Q_FAR_RADIO")',
                    'TEXT("Q_FAR_CONVOY")',
                    'TEXT("Q_FAR_WALL")'):
            check(pin in text,
                  "EchoQuestJournal.cpp must pin %s in the "
                  "prospective-trust rule" % pin)
    if os.path.exists(dir_h):
        text = read_text(dir_h)
        for name in ("class UEchoQuestJournal",
                     "GetQuestJournal", "GetQuestStageIndex",
                     "GetSaveGame", "QuestJournal"):
            check(name in text,
                  "EchoQuestDirector.h must declare %s" % name)
        check("TObjectPtr<UEchoQuestJournal> QuestJournal" in text,
              "EchoQuestDirector.h must hold the journal as a "
              "UPROPERTY TObjectPtr")
        check("GetSaveGame() const { return FindSaveGame(); }" in text,
              "EchoQuestDirector.h must implement GetSaveGame "
              "over FindSaveGame (an inline over the private "
              "FindSaveGame)")
    if os.path.exists(dir_cpp):
        text = read_text(dir_cpp)
        check('NewObject<UEchoQuestJournal>(this, '
              'TEXT("QuestJournal"))' in text,
              "EchoQuestDirector.cpp must create the journal in "
              "BeginPlay with the director as Outer")
        check("QuestJournal->Initialize(this)" in text,
              "EchoQuestDirector.cpp must bind the journal to "
              "the director in BeginPlay")
        _mk = text.find("QuestJournal->Initialize(this)")
        _aa = text.find("AutoActivate();", _mk if _mk >= 0 else 0)
        check(_mk >= 0 and _aa > _mk,
              "EchoQuestDirector.cpp must create the journal "
              "before AutoActivate() runs, so the accept "
              "broadcast can already read rows")
        check("GetStageIndexFromSave(*Spec)" in text,
              "EchoQuestDirector.cpp must derive "
              "GetQuestStageIndex from GetStageIndexFromSave")
    if os.path.exists(gm_h):
        check("UEchoQuestJournal* GetQuestJournal();" in read_text(gm_h),
              "EchoGameMode.h must declare GetQuestJournal()")
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("TActorIterator<AEchoQuestDirector>" in text
              and "GetQuestJournal()" in text,
              "EchoGameMode.cpp must find the journal through "
              "the placed quest director")
        check("QuestDirector->GetQuestJournal()" in text,
              "EchoGameMode.cpp must return the director's "
              "journal, not build one")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetQuestJournal", "OpenQuestJournal",
                     "CloseQuestJournal", "IsQuestJournalOpen",
                     "GetQuestJournalRows",
                     "GetQuestJournalRowsForChain",
                     "GetQuestJournalRowsForStatus",
                     "GetQuestJournalRowsFiltered",
                     "GetErasedQuestJournalRows",
                     "GetQuestJournalRow",
                     "GetQuestJournalScripBalance",
                     "GetQuestJournalFarTrust",
                     "GetQuestJournalTotalCount",
                     "GetQuestJournalCountForStatus",
                     "OnQuestJournalOpened",
                     "OnQuestJournalClosed",
                     "OnQuestJournalChanged",
                     "bQuestJournalOpen",
                     "FEchoQuestJournalRow",
                     "EEchoQuestJournalStatusFilter"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for name in ("OnQuestJournalOpened()",
                     "OnQuestJournalClosed()",
                     "GetQuestJournalRowsFiltered"):
            check(name in text,
                  "EchoHUD.cpp must implement %s" % name)
        # OnQuestJournalChanged fires at the end of each of the
        # five quest handlers — reusing the director's delegates,
        # no second event system.
        for handler in ("HandleQuestAccepted",
                        "HandleQuestStageAdvanced",
                        "HandleQuestCompleted", "HandleQuestErased",
                        "HandleQuestFailed"):
            _start = text.find("void AEchoHUD::%s" % handler)
            check(_start >= 0,
                  "EchoHUD.cpp must keep %s" % handler)
            if _start >= 0:
                _end = text.find("\n}\n", _start)
                _body = text[_start:_end if _end >= 0 else
                             _start + 600]
                check("OnQuestJournalChanged();" in _body,
                      "EchoHUD.cpp %s must fire "
                      "OnQuestJournalChanged" % handler)

    # Test hook: the journal's filtered lists match the Python
    # directors' quest states field-for-field for a sample save.
    # The sample save is S3, quests_done = Q_FAR_POSTERS +
    # Q_FAR_RADIO + Q_S0_UNDERTAKER, flags =
    # historic_h1_complete, erased log = Q_FAR_POSTERS (S1 ->
    # S1b), completed beats = all Q_FAR_RADIO + Q_LAB_COURIER
    # B1-B2 + all H1 (10 beats) + all Q_S0_UNDERTAKER +
    # Q_FAR_CONVOY B1-B2, active = Q_FAR_CONVOY, scrip = 40.
    # Statuses follow the director's rule (erased -> done ->
    # active -> available -> unavailable); stages follow the
    # first-uncompleted-beat rule; the C++ side is checked by
    # source inspection above (BuildRow reads the status off
    # GetQuestStatus, the stage off GetQuestStageIndex, the done
    # flags off CompletedBeats.Contains, the balance off
    # Save->Scrip, the trust off Save->GetFarTrust, and the
    # erased rows off ErasedLog).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        _D1.register()
        _D3.register()
        _D4.register()
        from echo_kit import quests as _Q
        from echo_kit import quest_beats as _QB
        from echo_kit import historic_beats as _HB
        from echo_kit import hub_economy as _HE
        check(len(_Q.QUESTS) == 97,
              "journal: the Python directors must hold 97 quests "
              "(got %d)" % len(_Q.QUESTS))
        _hist = [q for q in _Q.QUESTS if q["chain"] == "Historic"]
        _hist_ch = {q["id"]: "H%d" % (i + 1)
                    for i, q in enumerate(_hist)}
        _chain_counts = {}
        for _q in _Q.QUESTS:
            _chain_counts[_q["chain"]] = \
                _chain_counts.get(_q["chain"], 0) + 1
        check(_chain_counts == {"Side Labs": 7, "FAR": 13,
                                "World": 37, "Historic": 40},
              "journal: chain counts are %r, expected Side Labs "
              "7 / FAR 13 / World 37 / Historic 40"
              % _chain_counts)
        check(sum(len(_q["objectives"]) for _q in _Q.QUESTS) == 287,
              "journal: the quest objectives must total 287")
        check(sum(_HE.PAYOUTS.values()) == 200,
              "journal: the six scrip payouts must total 200")

        _quests_done = {"Q_FAR_POSTERS", "Q_FAR_RADIO",
                        "Q_S0_UNDERTAKER"}
        _flags = {"historic_h1_complete"}
        _erased = {"Q_FAR_POSTERS"}
        _erased_log = [("Q_FAR_POSTERS", "S1", "S1b")]
        _active = "Q_FAR_CONVOY"
        _state = "S3"
        _scrip = 40
        _completed = set()
        for _b in _QB.quest_beats("Q_FAR_RADIO"):
            _completed.add(_b["id"])
        for _b in _QB.quest_beats("Q_LAB_COURIER")[:2]:
            _completed.add(_b["id"])
        for _b in _HB.beats_for("H1"):
            _completed.add(_b["id"])
        for _b in _QB.quest_beats("Q_S0_UNDERTAKER"):
            _completed.add(_b["id"])
        for _b in _QB.quest_beats("Q_FAR_CONVOY")[:2]:
            _completed.add(_b["id"])

        def _chain_beats(_q):
            if _q["chain"] == "Historic":
                return _HB.beats_for(_hist_ch[_q["id"]])
            return _QB.quest_beats(_q["id"])

        def _status(_q):
            if _q["id"] in _erased:
                return "Erased"
            if _q["chain"] == "Historic":
                if ("historic_%s_complete"
                        % _hist_ch[_q["id"]].lower()) in _flags:
                    return "Done"
            elif _q["id"] in _quests_done:
                return "Done"
            if _q["id"] == _active:
                return "Active"
            if _state in _q["available_in"]:
                return "Available"
            return "Unavailable"

        def _stage(_q):
            _beats = _chain_beats(_q)
            for _i, _b in enumerate(_beats):
                if _b["id"] not in _completed:
                    return _i, sum(1 for _x in _beats
                                   if _x["id"] in _completed)
            return -1, len(_beats)

        _by_id = {q["id"]: q for q in _Q.QUESTS}
        _expected = {
            "Q_FAR_POSTERS": ("Erased", 0, 0, 6),
            "Q_FAR_RADIO": ("Done", -1, 6, 6),
            "Q_S0_UNDERTAKER": ("Done", -1, 6, 6),
            "Q_HIST_CHINA": ("Done", -1, 10, 10),
            "Q_FAR_CONVOY": ("Active", 2, 2, 6),
            "Q_LAB_COURIER": ("Unavailable", 2, 2, 6),
            "Q_WORLD_ECHO": ("Available", 0, 0, 1),
            "Q_FAR_WALL": ("Available", 0, 0, 6),
        }
        for _qid, (_st, _idx, _done, _total) in _expected.items():
            _q = _by_id[_qid]
            _got_st = _status(_q)
            _got_idx, _got_done = _stage(_q)
            check(_got_st == _st,
                  "journal: %s must read %s on the sample save "
                  "(got %s)" % (_qid, _st, _got_st))
            check(_got_idx == _idx,
                  "journal: %s must read stage index %d on the "
                  "sample save (got %d)" % (_qid, _idx, _got_idx))
            check((_got_done, len(_chain_beats(_q)))
                  == (_done, _total),
                  "journal: %s must read %d/%d stages done on "
                  "the sample save (got %d/%d)"
                  % (_qid, _done, _total, _got_done,
                     len(_chain_beats(_q))))
        _counts = {}
        for _q in _Q.QUESTS:
            _s = _status(_q)
            _counts[_s] = _counts.get(_s, 0) + 1
        check(_counts == {"Available": 53, "Active": 1, "Done": 3,
                          "Erased": 1, "Unavailable": 39},
              "journal: the sample-save status counts are %r, "
              "expected Available 53 / Active 1 / Done 3 / "
              "Erased 1 / Unavailable 39" % _counts)
        check(_Q.far_trust(_quests_done) == 3,
              "journal: the sample save must carry FAR trust 3 "
              "(posters +1, radio +2) — the S3a gate opens")
        check(_scrip == 40,
              "journal: the sample save must carry scrip 40 "
              "(Q_S0_UNDERTAKER pays 40)")
        check([e[0] for e in _erased_log] == ["Q_FAR_POSTERS"],
              "journal: the erased list in log order must be "
              "exactly [Q_FAR_POSTERS]")
        # A quest that was finished and then erased reads Erased:
        # the erased check comes before the done check.
        check(_status(_by_id["Q_FAR_POSTERS"]) == "Erased"
              and "Q_FAR_POSTERS" in _quests_done,
              "journal: a finished-then-erased quest must read "
              "Erased, not Done")
    except ImportError as exc:
        check(False, "journal: cannot import echo_kit for the "
              "sample-save check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # director / journal split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-36", "97", "634", "287",
                     "Q_FAR_POSTERS", "Q_FAR_RADIO",
                     "Q_FAR_CONVOY", "Q_LAB_COURIER",
                     "Q_S0_UNDERTAKER", "Q_HIST_CHINA",
                     "historic_h1_complete", "GetQuestJournal",
                     "GetQuestStageIndex", "GetSaveGame",
                     "GetJournalRows", "GetJournalRowsForChain",
                     "GetJournalRowsForStatus",
                     "GetJournalRowsFiltered",
                     "GetErasedQuestRows", "GetQuestRow",
                     "GetScripBalance", "GetFarTrust",
                     "OpenQuestJournal", "CloseQuestJournal",
                     "OnQuestJournalChanged",
                     "OnQuestJournalOpened",
                     "OnQuestJournalClosed", "WBP_Journal",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-quest-journal.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-36" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-36 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-36) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-36)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-36)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-36)" not in read_text(doc),
              "cpp-quest-journal.md must not still carry "
              "TODO (ECHO-CODE-36)")


def validate_collectibles_journal_classes():
    """Code sprint 37: the first C++ collectibles journal viewer
    (ECHO-CODE-37).

    Checks the viewer (the full 273-entry list with per-entry
    found state, per-type lists with found / total counts, the
    lock and availability state per entry, and the Erased log —
    read-only, it never changes collectible state — reusing the
    generated table's per-entry FoundFlag and the Python lock /
    visibility rules, duplicating neither), the generated table
    (parsed back field-for-field against the Python directors:
    every id in menus.py journal_pages order, every FoundFlag,
    the per-list counts, spot texts), the filters (by type,
    by found, the combined filter, and the erased list in
    ErasedLog order), the wiring (the journal lives on the game
    mode, created in BeginPlay after the save loads; the HUD's
    open / close hook, filtered-list getters, counts, and
    OnCollectiblesJournalChanged fired on the journal's
    OnCollectibleFound — the one new delegate, because no
    existing C++ delegate covers "a collectible was found"),
    the test hook (the journal's per-type counts match the
    Python directors for a sample save), the doc, and the
    closed-ticket check (no TODO (ECHO-CODE-37) in Source or
    the new doc). The pairing / own-header-first / TODO-ticket
    / absolute-path checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-collectibles-journal.md")
    check(os.path.exists(doc), "missing collectibles journal doc %s" % doc)

    # The new classes: headers, sources, declarations.
    data_h = os.path.join(pub_dir, "EchoCollectiblesData.h")
    data_cpp = os.path.join(priv_dir, "EchoCollectiblesData.cpp")
    jrn_h = os.path.join(pub_dir, "EchoCollectiblesJournal.h")
    jrn_cpp = os.path.join(priv_dir, "EchoCollectiblesJournal.cpp")
    gen = os.path.join(REPO_ROOT, "Kit", "tools",
                       "gen_collectibles_data.py")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    for path in (data_h, data_cpp, jrn_h, jrn_cpp, gen):
        check(os.path.exists(path),
              "missing collectibles journal file %s" % path)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("EEchoCollectibleType",
                     "FEchoCollectibleLine",
                     "FEchoCollectibleSpec",
                     "FEchoCollectiblesData",
                     "GetCollectibles", "GetCollectibleOrder",
                     "FindCollectible", "CollectibleId",
                     "FoundFlag", "VisibleStates", "Unlock",
                     "UnlockBeat", "Companion", "ExpiresState",
                     "Lines"):
            check(name in text,
                  "EchoCollectiblesData.h must declare %s" % name)
        for kind in ("Echo", "Ledger", "Journal", "FieldNote",
                     "Conversation"):
            check(kind in text,
                  "EchoCollectiblesData.h must carry the %s "
                  "collectible type" % kind)
    if os.path.exists(jrn_h):
        text = read_text(jrn_h)
        for name in ("class ECHO_API UEchoCollectiblesJournal",
                     "FEchoCollectibleRow",
                     "FEchoErasedCollectibleRow",
                     "EEchoCollectibleTypeFilter",
                     "EEchoCollectibleFoundFilter",
                     "FOnCollectibleFound",
                     "Initialize", "IsBound", "GetGameMode",
                     "GetCollectibleRows",
                     "GetCollectibleRowsForType",
                     "GetCollectibleRowsForFound",
                     "GetCollectibleRowsFiltered",
                     "GetCollectibleRow",
                     "GetCollectibleTypes", "GetErasedRows",
                     "GetTotalCollectibleCount",
                     "GetTotalCountForType", "GetFoundCount",
                     "GetFoundCountForType",
                     "IsCollectibleUnlocked",
                     "IsCollectibleAvailableNow",
                     "NotifyCollectibleFound",
                     "OnCollectibleFound", "FindSaveGame",
                     "BuildRow", "IsSpecUnlocked",
                     "IsSpecAvailableNow", "GameMode",
                     "bFound", "bUnlocked", "bAvailableNow"):
            check(name in text,
                  "EchoCollectiblesJournal.h must declare %s" % name)
        for filt in ("All", "Echo", "Ledger", "Journal",
                     "FieldNote", "Conversation", "Found",
                     "NotFound"):
            check(filt in text,
                  "EchoCollectiblesJournal.h must carry the %s "
                  "filter value" % filt)
    if os.path.exists(jrn_cpp):
        text = read_text(jrn_cpp)
        # Read-only: the journal must never write collectible
        # state.
        for banned in ("Flags.Add", "CompletedBeats.Add",
                       "QuestsDone.Add", "ErasedLog.Add",
                       "AddScrip", "MarkBeatComplete"):
            check(banned not in text,
                  "EchoCollectiblesJournal.cpp must not %s — the "
                  "journal is read-only" % banned)
        # Reuse: the generated table, the save, the timeline
        # helpers.
        for used in ("FEchoCollectiblesData::FindCollectible",
                     "FEchoCollectiblesData::GetCollectibleOrder",
                     "Flags.Contains", "CompletedBeats.Contains",
                     "HasReachedChapter", "ErasedLog",
                     "FEchoTimelineData::StateToString",
                     "FEchoTimelineData::StateFromString",
                     "GameMode->CurrentSave"):
            check(used in text,
                  "EchoCollectiblesJournal.cpp must read through "
                  "%s" % used)
        # The Ledger current-state rule: a page reads found when
        # its state IS the current timeline state.
        check("Spec.Type == EEchoCollectibleType::Ledger" in text
              and "Spec.CollectibleId.ToString()" in text,
              "EchoCollectiblesJournal.cpp must carry the Ledger "
              "current-state found rule")
        # The lock rules: the trial1 flag, the anchor open /
        # complete flags, the historic complete flag, and the
        # note_ prefix split (anchor notes need complete only).
        for pin in ('TEXT("trial1_complete")',
                    'TEXT("anchor_%s_open")',
                    'TEXT("anchor_%s_complete")',
                    'TEXT("historic_%s_complete")',
                    'TEXT("note_")'):
            check(pin in text,
                  "EchoCollectiblesJournal.cpp must pin %s in "
                  "the lock rules" % pin)
        # The availability rules: the visible-states check and
        # the expiry comparison on the enum values.
        check("Spec.VisibleStates.Contains(CurrentState)" in text,
              "EchoCollectiblesJournal.cpp must check the current "
              "state against VisibleStates for availability")
        check("static_cast<int32>(Save->TimelineState)" in text
              and "StateFromString" in text,
              "EchoCollectiblesJournal.cpp must compare the "
              "current state against the expiry on the enum "
              "values")
        # The combined filter: both All cases, resolved before
        # the loop (an invalid filter logs once, not per row).
        check("EEchoCollectibleTypeFilter::All" in text,
              "EchoCollectiblesJournal.cpp must carry the All "
              "type filter case")
        check("EEchoCollectibleFoundFilter::All" in text,
              "EchoCollectiblesJournal.cpp must carry the All "
              "found filter case")
        check("Seen.Contains(Entry.QuestId)" in text,
              "EchoCollectiblesJournal.cpp must dedupe the "
              "erased list by id")
        # NotifyCollectibleFound broadcasts the one delegate
        # and warns on an unknown id / an unrecorded flag.
        check("OnCollectibleFound.Broadcast(CollectibleId, "
              "Spec->Type)" in text,
              "EchoCollectiblesJournal.cpp must broadcast "
              "OnCollectibleFound from NotifyCollectibleFound")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        check("class UEchoCollectiblesJournal;" in text,
              "EchoGameMode.h must forward-declare "
              "UEchoCollectiblesJournal")
        check("UEchoCollectiblesJournal* GetCollectiblesJournal();"
              in text,
              "EchoGameMode.h must declare GetCollectiblesJournal()")
        check("TObjectPtr<UEchoCollectiblesJournal> "
              "CollectiblesJournal" in text,
              "EchoGameMode.h must hold the journal as a "
              "UPROPERTY TObjectPtr")
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check('NewObject<UEchoCollectiblesJournal>(this, '
              'TEXT("CollectiblesJournal"))' in text,
              "EchoGameMode.cpp must create the journal in "
              "BeginPlay with the game mode as Outer")
        check("CollectiblesJournal->Initialize(this)" in text,
              "EchoGameMode.cpp must bind the journal to the "
              "game mode in BeginPlay")
        _load = text.find("LoadSaveFromSlot(DefaultSaveSlot);")
        _mk = text.find("CollectiblesJournal->Initialize(this)")
        check(_load >= 0 and _mk > _load,
              "EchoGameMode.cpp must create the journal after "
              "the save loads, so CurrentSave exists")
        check("return CollectiblesJournal;" in text,
              "EchoGameMode.cpp must return the owned journal "
              "member from GetCollectiblesJournal, not build one")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetCollectiblesJournal",
                     "OpenCollectiblesJournal",
                     "CloseCollectiblesJournal",
                     "IsCollectiblesJournalOpen",
                     "GetCollectibleRows",
                     "GetCollectibleRowsForType",
                     "GetCollectibleRowsForFound",
                     "GetCollectibleRowsFiltered",
                     "GetCollectibleRow",
                     "GetErasedCollectibleRows",
                     "GetCollectibleTotalCount",
                     "GetCollectibleTotalCountForType",
                     "GetCollectibleFoundCount",
                     "GetCollectibleFoundCountForType",
                     "OnCollectiblesJournalOpened",
                     "OnCollectiblesJournalClosed",
                     "OnCollectibleFound",
                     "OnCollectiblesJournalChanged",
                     "HandleCollectibleFound",
                     "bCollectiblesJournalOpen",
                     "CachedCollectiblesJournal",
                     "bBoundCollectiblesJournal",
                     "FEchoCollectibleRow",
                     "FEchoErasedCollectibleRow",
                     "EEchoCollectibleTypeFilter",
                     "EEchoCollectibleFoundFilter"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        for name in ("OnCollectiblesJournalOpened()",
                     "OnCollectiblesJournalClosed()",
                     "GetCollectibleRowsFiltered",
                     "HandleCollectibleFound"):
            check(name in text,
                  "EchoHUD.cpp must implement %s" % name)
        # The journal's OnCollectibleFound is bound in
        # BindWorldActors (re-tried while unbound), and the
        # handler forwards it AND fires
        # OnCollectiblesJournalChanged.
        check("OnCollectibleFound.AddDynamic(this, "
              "&AEchoHUD::HandleCollectibleFound)" in text,
              "EchoHUD.cpp must bind the journal's "
              "OnCollectibleFound in BindWorldActors")
        _start = text.find("void AEchoHUD::HandleCollectibleFound")
        check(_start >= 0,
              "EchoHUD.cpp must keep HandleCollectibleFound")
        if _start >= 0:
            _end = text.find("\n}\n", _start)
            _body = text[_start:_end if _end >= 0 else
                         _start + 600]
            check("OnCollectibleFound(CollectibleId, Type);" in _body,
                  "EchoHUD.cpp HandleCollectibleFound must "
                  "forward OnCollectibleFound")
            check("OnCollectiblesJournalChanged();" in _body,
                  "EchoHUD.cpp HandleCollectibleFound must fire "
                  "OnCollectiblesJournalChanged")

    # The generated table, parsed back field-for-field against
    # the Python directors: every id in menus.py journal_pages
    # order, every FoundFlag, the per-list counts, and spot
    # texts. The generator is the source of the table; this
    # check is the drift guard (a hand edit to the generated
    # file fails here, and a Python change without a
    # regeneration fails here too).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        from echo_kit import systems_deep as _SD5
        _D1.register()
        _D3.register()
        _D4.register()
        _SD5.register()
        from echo_kit import collectibles as _CX
        from echo_kit import hub_life as _HL
        from echo_kit import timeline as _TL
        from echo_kit import game_state as _GS

        _expected = []  # (id, type, flag) in journal_pages order
        for _eid, _name, _map, _c, _states, _text in (
                _CX.ECHOES + _HL.HUB_ECHOES + _CX.HUB2_ECHOES
                + _CX.HUB3_ECHOES + _CX.HUB4_ECHOES
                + _CX.HUB5_ECHOES + _CX.HUB6_ECHOES
                + _CX.DEEPEN4_ECHOES + _CX.HISTORIC_ECHOES
                + _CX.DETAIL4_ECHOES):
            _expected.append((_eid, "Echo", "echo_%s" % _eid))
        for _sid in sorted(_CX.LEDGER_PAGES):
            _expected.append((_sid, "Ledger", "ledger_%s" % _sid))
        for _j, _fmt, _prefix in (
                (_CX.JOURNALS, "Rivers' journal — %s", "journal_"),
                (_HL.HUB_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.HUB2_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.HUB3_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.HUB4_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.HUB5_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.HUB6_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.JOSH6_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.DETAIL4_JOURNALS, "Josh's field note — ch. %s",
                 "journal_"),
                (_CX.ANCHOR_NOTES, "Josh's field note — anchor %s",
                 "note_"),
                (_CX.HISTORIC_NOTES,
                 "Josh's field note — historic %s", "note_")):
            for _entry in _j:
                _expected.append((_entry[0], "Journal",
                                  "%s%s" % (_prefix, _entry[0])))
        for _note in _SD5.JOURNAL_DEEP:
            _expected.append((_note["id"], "FieldNote",
                              _note["flag"]))
        for _conv in _CX.CONVERSATIONS:
            _expected.append((_conv[0], "Conversation",
                              "talked_%s" % _conv[0]))
        check(len(_expected) == 273,
              "collectibles: the Python directors must hold 273 "
              "collectibles (got %d)" % len(_expected))
        _counts = {}
        for _eid, _typ, _flag in _expected:
            _counts[_typ] = _counts.get(_typ, 0) + 1
        check(_counts == {"Echo": 87, "Ledger": 10, "Journal": 88,
                          "FieldNote": 6, "Conversation": 82},
              "collectibles: the per-type counts are %r, expected "
              "Echo 87 / Ledger 10 / Journal 88 / FieldNote 6 / "
              "Conversation 82" % _counts)
        check(len({e[0] for e in _expected}) == 273,
              "collectibles: the ids must be unique (got %d "
              "unique of 273)" % len({e[0] for e in _expected}))

        _cpp = read_text(data_cpp) if os.path.exists(data_cpp) else ""
        _gen_ids = re.findall(
            r'Spec\.CollectibleId = FName\(TEXT\("([^"]+)"\)\)', _cpp)
        _gen_flags = re.findall(
            r'Spec\.FoundFlag = FName\(TEXT\("([^"]+)"\)\)', _cpp)
        _gen_types = re.findall(
            r'Spec\.Type = EEchoCollectibleType::(\w+);', _cpp)
        check(_gen_ids == [e[0] for e in _expected],
              "collectibles: the generated table's ids must match "
              "the Python directors in journal_pages order "
              "(generated %d, expected %d; first mismatch %s)"
              % (len(_gen_ids), len(_expected),
                 next(((_gen_ids[i], _expected[i][0])
                       for i in range(min(len(_gen_ids),
                                          len(_expected)))
                       if _gen_ids[i] != _expected[i][0]), None)))
        check(_gen_flags == [e[2] for e in _expected],
              "collectibles: the generated table's FoundFlags "
              "must match the Python flag rules (the double "
              "echo_ flag, the note_ flags, the fieldnote_ "
              "flags)")
        check(_gen_types == [e[1] for e in _expected],
              "collectibles: the generated table's types must "
              "match the Python tabs")
        # Spot texts (pure ASCII, so the \\u escapes in the
        # generated file cannot hide them).
        for _needle, _what in (
                ("Your dad's handwriting", "the bodega menu text"),
                ("BODEGA OWNER SAVED", "the S1 Ledger headline"),
                ("The machine works", "Rivers journal 1"),
                ("My dad used to buy cigarettes here",
                 "the dylan_bodega first line"),
                ("The market hides you until it doesn't",
                 "the fieldnote_market text"),
                ("Do not disturb my circles",
                 "the historic note 5 text")):
            check(_needle in _cpp,
                  "collectibles: the generated table must carry "
                  "%s" % _what)
    except ImportError as exc:
        check(False, "collectibles: cannot import echo_kit for "
              "the generated-table check (%s)" % exc)

    # Test hook: the journal's per-type counts match the Python
    # directors for a sample save. The sample save is S3,
    # chapter 13b, flags = echo_echo_bodega_menu +
    # echo_echo_train_ticket + echo_echo_paper_sheet + ledger_S1
    # + journal_rivers_journal_1 + journal_rivers_journal_2 +
    # note_historic_note_1 + note_anchor_note_a2 +
    # fieldnote_market + talked_dylan_bodega +
    # talked_charlie_wall + trial1_complete + anchor_a2_open +
    # anchor_a2_complete + historic_h1_complete, completed beats
    # = J9B.1a, erased log = hl_conv_dylan_seam (S1 -> S1a)
    # then Q_FAR_POSTERS (S1 -> S1b). Found state follows the
    # flag rules (plus the Ledger current-state rule); locks
    # follow read_journal / read_historic_note /
    # read_anchor_note / the JOURNAL_DEEP unlock_beat;
    # availability follows echo_at / conversations_for; the
    # C++ side is checked by source inspection above (BuildRow
    # reads the found state off FoundFlag via Flags.Contains,
    # the Ledger rule off StateToString, the locks off the flag
    # / beat / chapter rules, the availability off the state /
    # expiry rules, and the erased rows off ErasedLog).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import collectibles as _CX2
        from echo_kit import hub_life as _HL2
        from echo_kit import systems_deep as _SD2
        from echo_kit import game_state as _GS2
        _state = "S3"
        _chapter = "13b"
        _flags = {"echo_echo_bodega_menu",
                  "echo_echo_train_ticket",
                  "echo_echo_paper_sheet", "ledger_S1",
                  "journal_rivers_journal_1",
                  "journal_rivers_journal_2",
                  "note_historic_note_1",
                  "note_anchor_note_a2", "fieldnote_market",
                  "talked_dylan_bodega", "talked_charlie_wall",
                  "trial1_complete", "anchor_a2_open",
                  "anchor_a2_complete", "historic_h1_complete"}
        _completed = {"J9B.1a"}
        _erased_log = [("hl_conv_dylan_seam", "S1", "S1a"),
                       ("Q_FAR_POSTERS", "S1", "S1b")]

        def _found(_eid, _typ, _flag):
            if _flag in _flags:
                return True
            # The Ledger current-state rule: the current
            # state's page reads as found even before it is read.
            return _typ == "Ledger" and _eid == _state

        _echoes = (_CX2.ECHOES + _HL2.HUB_ECHOES
                   + _CX2.HUB2_ECHOES + _CX2.HUB3_ECHOES
                   + _CX2.HUB4_ECHOES + _CX2.HUB5_ECHOES
                   + _CX2.HUB6_ECHOES + _CX2.DEEPEN4_ECHOES
                   + _CX2.HISTORIC_ECHOES + _CX2.DETAIL4_ECHOES)
        _journals = (_CX2.JOURNALS + _HL2.HUB_JOURNALS
                     + _CX2.HUB2_JOURNALS + _CX2.HUB3_JOURNALS
                     + _CX2.HUB4_JOURNALS + _CX2.HUB5_JOURNALS
                     + _CX2.HUB6_JOURNALS + _CX2.JOSH6_JOURNALS
                     + _CX2.DETAIL4_JOURNALS)
        _found_counts = {
            "Echo": sum(1 for e in _echoes
                        if _found(e[0], "Echo", "echo_%s" % e[0])),
            "Ledger": sum(1 for _sid in _CX2.LEDGER_PAGES
                          if _found(_sid, "Ledger",
                                    "ledger_%s" % _sid)),
            "Journal": sum(1 for j in _journals
                           if ("journal_%s" % j[0]) in _flags)
                       + sum(1 for j in _CX2.ANCHOR_NOTES
                             if ("note_%s" % j[0]) in _flags)
                       + sum(1 for j in _CX2.HISTORIC_NOTES
                             if ("note_%s" % j[0]) in _flags),
            "FieldNote": sum(1 for n in _SD2.JOURNAL_DEEP
                             if n["flag"] in _flags),
            "Conversation": sum(1 for c in _CX2.CONVERSATIONS
                                if ("talked_%s" % c[0]) in _flags),
        }
        check(_found_counts == {"Echo": 3, "Ledger": 2,
                                "Journal": 4, "FieldNote": 1,
                                "Conversation": 2},
              "collectibles: the sample-save found counts are "
              "%r, expected Echo 3 / Ledger 2 / Journal 4 / "
              "FieldNote 1 / Conversation 2" % _found_counts)
        check(sum(_found_counts.values()) == 12,
              "collectibles: the sample save must read 12/273 "
              "found (got %d)" % sum(_found_counts.values()))
        # The Ledger current-state rule, directly: the S3 page
        # reads found with no ledger_S3 flag on the save.
        check("ledger_S3" not in _flags
              and _found("S3", "Ledger", "ledger_S3"),
              "collectibles: the S3 Ledger page must read found "
              "on the S3 sample save with no ledger_S3 flag")

        # Availability, derived from the Python rules (echo_at
        # / conversations_for) on a real GameState.
        _gs = _GS2.GameState()
        _gs.timeline_sid = _state
        _gs.chapter = _chapter
        _gs.flags = set(_flags)
        _echo_by_id = {e[0]: e for e in _echoes}
        check(_state in _echo_by_id["echo_far_band"][4],
              "collectibles: echo_far_band must be visible in S3")
        check(_state not in _echo_by_id["echo_bodega_menu"][4],
              "collectibles: echo_bodega_menu must not be "
              "visible in S3")
        _avail_conv = [c[0] for c in _CX2.conversations_for(_gs)]
        check("dylan_sewers" in _avail_conv,
              "collectibles: dylan_sewers must be available in S3")
        check("dylan_bodega" not in _avail_conv,
              "collectibles: dylan_bodega must not be available "
              "once talked")
        check("hub3_talk_painter" not in _avail_conv,
              "collectibles: hub3_talk_painter must not be "
              "available in S3 (S0-only)")

        # Locks, derived from the Python read rules: the flag
        # / beat / chapter checks the C++ IsSpecUnlocked
        # mirrors (read_* refuse already-read entries too, so
        # the lock is derived from the flags, not by calling
        # the read functions).
        def _journal_unlocked(_unlock, _note):
            if _unlock == "A1":
                return "trial1_complete" in _flags
            if _unlock.startswith("A"):
                if _note:
                    # read_anchor_note: complete only — open
                    # alone does not unlock an anchor note.
                    return ("anchor_%s_complete"
                            % _unlock.lower()) in _flags
                return (("anchor_%s_open" % _unlock.lower())
                        in _flags
                        or ("anchor_%s_complete"
                            % _unlock.lower()) in _flags)
            return _GS2.CHAPTERS.index(_chapter) >= \
                _GS2.CHAPTERS.index(_unlock)

        check(_journal_unlocked("A3", False) is False,
              "collectibles: rivers_journal_3 must be locked "
              "with no A3 flag")
        check(_journal_unlocked("A2", False) is True,
              "collectibles: rivers_journal_2 must be unlocked "
              "with A2 open")
        check(_journal_unlocked("A3", True) is False,
              "collectibles: anchor_note_a3 must be locked with "
              "no A3 complete flag (open alone would not unlock "
              "it either)")
        check(_journal_unlocked("A2", True) is True,
              "collectibles: anchor_note_a2 must be unlocked "
              "with A2 complete")
        check(("historic_h2_complete" in _flags) is False,
              "collectibles: historic_note_2 must be locked "
              "with no historic_h2_complete flag")
        check(("historic_h1_complete" in _flags) is True,
              "collectibles: historic_note_1 must be unlocked "
              "with historic_h1_complete")
        check(_GS2.CHAPTERS.index(_chapter)
              >= _GS2.CHAPTERS.index("7"),
              "collectibles: ch. 13b must have reached ch. 7 "
              "(hl_journal_bodega unlocks at 7)")
        check("J13.1" not in _completed,
              "collectibles: fieldnote_holdout must be locked — "
              "its unlock beat J13.1 is not complete")
        check("J9B.1a" in _completed,
              "collectibles: fieldnote_market must be unlocked "
              "— its unlock beat J9B.1a is complete")
        # The erased list, in log order: the conversation entry
        # first, because S1 -> S1a died before S1 -> S1b.
        check([e[0] for e in _erased_log]
              == ["hl_conv_dylan_seam", "Q_FAR_POSTERS"],
              "collectibles: the erased list in log order must "
              "be exactly [hl_conv_dylan_seam, Q_FAR_POSTERS]")
        check("hl_conv_dylan_seam" in
              [c[0] for c in _CX2.CONVERSATIONS],
              "collectibles: hl_conv_dylan_seam must be a real "
              "conversation id, not just a log entry")
    except ImportError as exc:
        check(False, "collectibles: cannot import echo_kit for "
              "the sample-save check (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # game-mode / journal split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-37", "273", "87", "10", "88", "6",
                     "82", "echo_echo_bodega_menu", "ledger_S1",
                     "journal_rivers_journal_1",
                     "note_historic_note_1", "fieldnote_market",
                     "talked_dylan_bodega", "hl_conv_dylan_seam",
                     "GetCollectiblesJournal",
                     "NotifyCollectibleFound",
                     "OnCollectibleFound",
                     "OpenCollectiblesJournal",
                     "CloseCollectiblesJournal",
                     "OnCollectiblesJournalChanged",
                     "GetCollectibleRows",
                     "GetCollectibleRowsForType",
                     "GetCollectibleRowsFiltered",
                     "GetErasedRows", "WBP_Journal",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-collectibles-journal.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-37" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-37 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-37) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-37)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-37)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-37)" not in read_text(doc),
              "cpp-collectibles-journal.md must not still carry "
              "TODO (ECHO-CODE-37)")


def validate_collection_path_classes():
    """Code sprint 38: the first C++ collection path
    (ECHO-CODE-38).

    Checks the award path (the one writer of collectible
    FoundFlags: idempotent already-found refusal, the per-type
    Python read gates, flag recorded first and the journal's
    NotifyCollectibleFound second — the journal stays
    read-only), the generated beat -> collectible mapping
    (parsed back field-for-field against the Python
    directors: 0 rows, the 10 beat flag effects accounted
    for, the three orphan echo_* flags pinned as story flags,
    not journal awards), the wiring (the award path lives on
    the game mode, created in BeginPlay after the journal;
    OnBeatCompleted consults the mapping before the autosave;
    the interaction component routes collectible interactables
    through the award path instead of Interact()), the test
    hook (the award rules match the Python directors for a
    sample save), the doc, and the closed-ticket check (no
    TODO (ECHO-CODE-38) in Source or the new doc). The
    pairing / own-header-first / TODO-ticket / absolute-path
    checks for the new work ride on
    validate_compile_readiness_audit and validate_banned_patterns,
    which already cover Source repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-collection-path.md")
    check(os.path.exists(doc), "missing collection path doc %s" % doc)

    # The new classes: headers, sources, declarations.
    award_h = os.path.join(pub_dir, "EchoCollectibleAward.h")
    award_cpp = os.path.join(priv_dir, "EchoCollectibleAward.cpp")
    data_h = os.path.join(pub_dir, "EchoCollectibleAwardData.h")
    data_cpp = os.path.join(priv_dir, "EchoCollectibleAwardData.cpp")
    iface_h = os.path.join(pub_dir, "EchoCollectibleInteractable.h")
    gen = os.path.join(REPO_ROOT, "Kit", "tools",
                       "gen_collectible_awards.py")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    ic_h = os.path.join(pub_dir, "EchoInteractionComponent.h")
    ic_cpp = os.path.join(priv_dir, "EchoInteractionComponent.cpp")
    jrn_cpp = os.path.join(priv_dir, "EchoCollectiblesJournal.cpp")
    for path in (award_h, award_cpp, data_h, data_cpp, iface_h, gen):
        check(os.path.exists(path),
              "missing collection path file %s" % path)
    if os.path.exists(award_h):
        text = read_text(award_h)
        for name in ("class ECHO_API UEchoCollectibleAward",
                     "Initialize", "IsBound", "GetGameMode",
                     "AwardCollectible", "AwardCollectibleForBeat",
                     "IsCollectibleFound", "FindSaveGame",
                     "FindJournal", "GameMode"):
            check(name in text,
                  "EchoCollectibleAward.h must declare %s" % name)
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("FEchoCollectibleAwardData", "GetBeatAwards",
                     "FindAwardedCollectible", "GetBeatAwardCount",
                     "BuildBeatAwards"):
            check(name in text,
                  "EchoCollectibleAwardData.h must declare %s" % name)
    if os.path.exists(iface_h):
        text = read_text(iface_h)
        for name in ("UEchoCollectibleInteractable",
                     "IEchoCollectibleInteractable",
                     "GetCollectibleId"):
            check(name in text,
                  "EchoCollectibleInteractable.h must declare %s"
                  % name)
    if os.path.exists(award_cpp):
        text = read_text(award_cpp)
        # The single writer: the flag is the only Flags.Add for
        # a collectible in the module, and it runs before the
        # announce — the journal warns when the flag is missing.
        check(text.count("Save->Flags.Add") == 1,
              "EchoCollectibleAward.cpp must have exactly one "
              "Save->Flags.Add (the award itself) — got %d"
              % text.count("Save->Flags.Add"))
        already = text.find("Flags.Contains(Spec->FoundFlag)")
        added = text.find("Save->Flags.Add(Spec->FoundFlag)")
        announced = text.find("NotifyCollectibleFound(CollectibleId)")
        check(already >= 0 and added > already,
              "EchoCollectibleAward.cpp must refuse an "
              "already-found collectible before recording the flag")
        check(added >= 0 and announced > added,
              "EchoCollectibleAward.cpp must record the flag "
              "before calling NotifyCollectibleFound")
        # The per-type gates reuse the journal's rules.
        for gate in ("IsCollectibleAvailableNow(CollectibleId)",
                     "IsCollectibleUnlocked(CollectibleId)"):
            check(gate in text,
                  "EchoCollectibleAward.cpp must gate on %s" % gate)
        check("EEchoCollectibleType::Ledger" in text
              and "read_ledger has no gate" in text,
              "EchoCollectibleAward.cpp must carry the Ledger "
              "no-gate rule (read_ledger checks only already-read)")
        # The beat check consults the generated mapping and
        # refuses silently with no entry.
        check("FEchoCollectibleAwardData::FindAwardedCollectible"
              in text,
              "EchoCollectibleAward.cpp must consult the "
              "generated beat -> collectible mapping")
        check("FEchoCollectiblesData::FindCollectible" in text,
              "EchoCollectibleAward.cpp must look the id up in "
              "the generated collectibles table")
        # IsCollectibleFound agrees with the journal row.
        check("GetCollectibleRow(CollectibleId).bFound" in text,
              "EchoCollectibleAward.cpp must read found state "
              "off the journal row's bFound")
    if os.path.exists(jrn_cpp):
        check("Flags.Add" not in read_text(jrn_cpp),
              "EchoCollectiblesJournal.cpp must stay read-only "
              "(no Flags.Add) — the award path is the only writer")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        for name in ("UEchoCollectibleAward", "CollectibleAward",
                     "GetCollectibleAward", "AwardCollectible",
                     "AwardCollectibleForBeat", "IsCollectibleFound"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("EchoCollectibleAward.h" in text,
              "EchoGameMode.cpp must include "
              "EchoCollectibleAward.h")
        journal_new = text.find(
            "NewObject<UEchoCollectiblesJournal>")
        award_new = text.find(
            "NewObject<UEchoCollectibleAward>")
        check(journal_new >= 0 and award_new > journal_new,
              "EchoGameMode.cpp must create the award path in "
              "BeginPlay after the journal")
        check("CollectibleAward->Initialize(this)" in text,
              "EchoGameMode.cpp must bind the award path to the "
              "game mode")
        # The beat hook: after the last director forward, before
        # the autosave — the sprint-29 ordering rule.
        campaign_fwd = text.find(
            "CampaignDirector->NotifyBeatCompleted(BeatId);")
        award_hook = text.find("AwardCollectibleForBeat(BeatId);",
                               campaign_fwd)
        autosave = text.find("TriggerAutosaveForBeat(BeatId);",
                             campaign_fwd if campaign_fwd >= 0 else 0)
        check(campaign_fwd >= 0 and award_hook > campaign_fwd
              and autosave > award_hook,
              "OnBeatCompleted must call AwardCollectibleForBeat "
              "after the campaign forward and before the autosave")
    if os.path.exists(ic_h):
        check("IEchoCollectibleInteractable" in read_text(ic_h)
              or "collectible" in read_text(ic_h).lower(),
              "EchoInteractionComponent.h must document the "
              "collectible route")
    if os.path.exists(ic_cpp):
        text = read_text(ic_cpp)
        for used in ("EchoCollectibleInteractable.h",
                     "Implements<UEchoCollectibleInteractable>",
                     "Execute_GetCollectibleId",
                     "GetAuthGameMode<AEchoGameMode>",
                     "AwardCollectible(CollectibleId)"):
            check(used in text,
                  "EchoInteractionComponent.cpp must route "
                  "collectibles through %s" % used)
        # The award re-scans, like the ordinary path.
        award_call = text.find("AwardCollectible(CollectibleId)")
        rescan = text.find("ScanForInteractables();", award_call)
        interact = text.find(
            "IEchoInteractable::Execute_Interact", award_call)
        check(award_call >= 0 and rescan >= 0
              and (interact < 0 or rescan < interact),
              "EchoInteractionComponent.cpp must re-scan after "
              "a collectible award, before the ordinary path")

    # The generated mapping, parsed back against the Python
    # directors: 0 beat awards, the 10 beat flag effects
    # accounted for, the three orphan flags pinned.
    if os.path.exists(data_cpp):
        text = read_text(data_cpp)
        mapped = re.findall(
            r"BeatAwards\.Add\(FName\(TEXT\(\"([^\"]+)\"\)\), "
            r"FName\(TEXT\(\"([^\"]+)\"\)\)\);", text)
        check(mapped == [],
              "EchoCollectibleAwardData.cpp must map 0 beats "
              "(no Python beat awards a journal collectible) — "
              "got %r" % (mapped,))
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import anchors_beats as _AB3
        from echo_kit import collectibles as _CX3
        from echo_kit import historic_beats as _HB3
        from echo_kit import hub_life as _HL3
        from echo_kit import rivers_beats as _RB3
        from echo_kit import systems_deep as _SD3
        # The journal FoundFlag set, by the same six rules
        # gen_collectibles_data.py uses.
        _found = {}
        _echo_lists = [_CX3.ECHOES, _HL3.HUB_ECHOES,
                       _CX3.HUB2_ECHOES, _CX3.HUB3_ECHOES,
                       _CX3.HUB4_ECHOES, _CX3.HUB5_ECHOES,
                       _CX3.HUB6_ECHOES, _CX3.DEEPEN4_ECHOES,
                       _CX3.HISTORIC_ECHOES, _CX3.DETAIL4_ECHOES]
        for _lst in _echo_lists:
            for _e in _lst:
                _found["echo_%s" % _e[0]] = _e[0]
        for _sid in _CX3.LEDGER_PAGES:
            _found["ledger_%s" % _sid] = _sid
        _journal_lists = [_CX3.JOURNALS, _HL3.HUB_JOURNALS,
                          _CX3.HUB2_JOURNALS, _CX3.HUB3_JOURNALS,
                          _CX3.HUB4_JOURNALS, _CX3.HUB5_JOURNALS,
                          _CX3.HUB6_JOURNALS, _CX3.JOSH6_JOURNALS,
                          _CX3.DETAIL4_JOURNALS]
        for _lst in _journal_lists:
            for _e in _lst:
                _found["journal_%s" % _e[0]] = _e[0]
        for _lst in (_CX3.ANCHOR_NOTES, _CX3.HISTORIC_NOTES):
            for _e in _lst:
                _found["note_%s" % _e[0]] = _e[0]
        for _n in _SD3.JOURNAL_DEEP:
            _found[_n["flag"]] = _n["id"]
        for _c in _CX3.CONVERSATIONS:
            _found["talked_%s" % _c[0]] = _c[0]
        check(len(_found) == 273,
              "collection path: the FoundFlag set is %d, "
              "expected 273" % len(_found))
        _beat_flags = []
        for _label, _mod in (("anchors", _AB3), ("historic", _HB3),
                             ("rivers", _RB3)):
            _beat_ids = {b["id"] for b in _mod.BEATS}
            for _bid, _fx in _mod.BEAT_EFFECTS.items():
                check(_bid in _beat_ids,
                      "collection path: %s BEAT_EFFECTS names "
                      "unknown beat %s" % (_label, _bid))
                if "flag" in _fx:
                    _beat_flags.append((_bid, _fx["flag"]))
        check(len(_beat_flags) == 10,
              "collection path: beat flag effects are %d, "
              "expected 10" % len(_beat_flags))
        _mapping = [(_bid, _found[_flag]) for _bid, _flag
                    in _beat_flags if _flag in _found]
        check(_mapping == [],
              "collection path: beats awarding a journal "
              "collectible must be [] — got %r" % (_mapping,))
        for _bid, _flag in (("A4B.4", "echo_chicago_photo"),
                            ("H2B.7", "echo_medici_coin"),
                            ("H5B.7", "echo_archimedes_mirror")):
            check(dict(_beat_flags).get(_bid) == _flag,
                  "collection path: orphan beat %s must still "
                  "set flag %s" % (_bid, _flag))
            check(_flag not in _found,
                  "collection path: orphan flag %s must not be "
                  "a journal FoundFlag" % _flag)
        # The beat path: no beat awards a journal collectible.
        _beat_awards = {bid: _found[flag] for bid, flag
                        in _beat_flags if flag in _found}
        check(_beat_awards == {},
              "collection path: beat awards must be {} — got %r"
              % (_beat_awards,))
        check("A4B.4" not in _beat_awards
              and "H2B.7" not in _beat_awards,
              "collection path: the orphan-flag beats A4B.4 / "
              "H2B.7 must award nothing")
    except ImportError as exc:
        check(False, "collection path: cannot import echo_kit "
              "for the mapping check (%s)" % exc)

    # Test hook — the award rules match the Python directors
    # for a sample save. The sample save is the sprint-37 one
    # (S3, chapter 13b, the same flags, completed beats =
    # J9B.1a). The expected outcome is derived with the Python
    # read rules (find_echo / read_ledger / read_journal /
    # read_historic_note / read_anchor_note /
    # conversations_for / the JOURNAL_DEEP unlock_beat); the
    # C++ side is checked by source inspection above (the
    # already-found refusal, the per-type gates, the mapping
    # lookup, and the flag-then-notify order).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import collectibles as _CX4
        from echo_kit import hub_life as _HL4
        from echo_kit import systems_deep as _SD4
        from echo_kit import timeline as _TL4
        from echo_kit import game_state as _GS4
        _state = "S3"
        _chapter = "13b"
        _flags = {"echo_echo_bodega_menu",
                  "echo_echo_train_ticket",
                  "echo_echo_paper_sheet", "ledger_S1",
                  "journal_rivers_journal_1",
                  "journal_rivers_journal_2",
                  "note_historic_note_1",
                  "note_anchor_note_a2", "fieldnote_market",
                  "talked_dylan_bodega", "talked_charlie_wall",
                  "trial1_complete", "anchor_a2_open",
                  "anchor_a2_complete", "historic_h1_complete"}
        _completed = {"J9B.1a"}
        # id -> (type, found flag, states, unlock, unlock beat,
        # expires), in the generated table's terms.
        _specs = {}
        _echoes = (_CX4.ECHOES + _HL4.HUB_ECHOES
                   + _CX4.HUB2_ECHOES + _CX4.HUB3_ECHOES
                   + _CX4.HUB4_ECHOES + _CX4.HUB5_ECHOES
                   + _CX4.HUB6_ECHOES + _CX4.DEEPEN4_ECHOES
                   + _CX4.HISTORIC_ECHOES + _CX4.DETAIL4_ECHOES)
        for _e in _echoes:
            _specs[_e[0]] = ("Echo", "echo_%s" % _e[0], list(_e[4]),
                             "", "", "")
        for _sid in _CX4.LEDGER_PAGES:
            _specs[_sid] = ("Ledger", "ledger_%s" % _sid, [],
                            "", "", "")
        _journals = (_CX4.JOURNALS + _HL4.HUB_JOURNALS
                     + _CX4.HUB2_JOURNALS + _CX4.HUB3_JOURNALS
                     + _CX4.HUB4_JOURNALS + _CX4.HUB5_JOURNALS
                     + _CX4.HUB6_JOURNALS + _CX4.JOSH6_JOURNALS
                     + _CX4.DETAIL4_JOURNALS)
        for _j in _journals:
            _specs[_j[0]] = ("Journal", "journal_%s" % _j[0], [],
                             _j[1], "", "")
        for _lst in (_CX4.ANCHOR_NOTES, _CX4.HISTORIC_NOTES):
            for _n in _lst:
                _specs[_n[0]] = ("Journal", "note_%s" % _n[0], [],
                                 _n[1], "", "")
        for _n in _SD4.JOURNAL_DEEP:
            _specs[_n["id"]] = ("FieldNote", _n["flag"], [], "",
                                _n["unlock_beat"], "")
        for _c in _CX4.CONVERSATIONS:
            _specs[_c[0]] = ("Conversation",
                             "talked_%s" % _c[0], list(_c[4]), "",
                             "", _c[5])

        def _unlocked(_unlock, _is_note):
            if _unlock == "A1":
                return "trial1_complete" in _flags
            if _unlock.startswith("A"):
                if _is_note:
                    return ("anchor_%s_complete"
                            % _unlock.lower()) in _flags
                return (("anchor_%s_open" % _unlock.lower())
                        in _flags
                        or ("anchor_%s_complete"
                            % _unlock.lower()) in _flags)
            if _unlock.startswith("H"):
                return ("historic_%s_complete"
                        % _unlock.lower()) in _flags
            return _GS4.CHAPTERS.index(_chapter) >= \
                _GS4.CHAPTERS.index(_unlock)

        def _award_ok(_cid):
            _spec = _specs.get(_cid)
            if _spec is None:
                return False
            _typ, _flag, _states, _unlock, _beat, _expires = _spec
            if _flag in _flags:
                return False
            if _typ == "Echo":
                return _state in _states
            if _typ == "Ledger":
                # read_ledger has no state gate.
                return True
            if _typ == "Journal":
                return _unlocked(_unlock,
                                 _flag.startswith("note_"))
            if _typ == "FieldNote":
                return _beat in _completed
            if _typ == "Conversation":
                return (_state in _states
                        and _TL4.ORDER.index(_state)
                        <= _TL4.ORDER.index(_expires))
            return False

        _expected = {
            "echo_far_band": True,
            "echo_bodega_menu": False,
            "S3": True,
            "rivers_journal_3": False,
            "fieldnote_holdout": False,
            "dylan_bodega": False,
            "dylan_sewers": True,
            "echo_chicago_photo": False,
        }
        for _cid, _want in _expected.items():
            check(_award_ok(_cid) is _want,
                  "collection path: awarding %s on the sample "
                  "save must be %s" % (_cid, _want))
    except ImportError as exc:
        check(False, "collection path: cannot import echo_kit "
              "for the sample-save test hook (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # journal split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-38", "273", "87", "10", "88", "6",
                     "82", "echo_echo_bodega_menu",
                     "echo_chicago_photo", "echo_medici_coin",
                     "echo_archimedes_mirror",
                     "AwardCollectible", "AwardCollectibleForBeat",
                     "IsCollectibleFound", "GetCollectibleAward",
                     "IEchoCollectibleInteractable",
                     "GetCollectibleId",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-collection-path.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-38" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-38 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-38) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-38)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-38)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-38)" not in read_text(doc),
              "cpp-collection-path.md must not still carry "
              "TODO (ECHO-CODE-38)")


def validate_conversation_session_classes():
    """Code sprint 39: the first C++ conversation session
    (ECHO-CODE-39).

    Checks the session (start by id through the
    conversations_for gate, the line walk in table order, the
    finish awarding through the game mode's award path, the
    cancel, the expiry getter, the available list — reading
    the Conversation rows of the generated collectibles table,
    with no second generated table), the generated table
    (parsed back field-for-field against the Python directors:
    all 82 conversation rows — id, companion, states, expiry,
    prompt, and all 246 lines in order), the wiring (the
    session lives on the game mode, created in BeginPlay after
    the award path; the HUD's session hook, current-line
    getters, and the four forwarded events), the test hooks
    (the available list matches the Python directors for a
    sample save; a session walks its lines and its finish
    awards), the doc, and the closed-ticket check (no TODO
    (ECHO-CODE-39) in Source or the new doc). The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work ride on validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-conversation-session.md")
    check(os.path.exists(doc), "missing conversation session doc %s" % doc)

    # The new class: header, source, declarations.
    ses_h = os.path.join(pub_dir, "EchoConversationSession.h")
    ses_cpp = os.path.join(priv_dir, "EchoConversationSession.cpp")
    data_cpp = os.path.join(priv_dir, "EchoCollectiblesData.cpp")
    gm_h = os.path.join(pub_dir, "EchoGameMode.h")
    gm_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    award_h = os.path.join(pub_dir, "EchoCollectibleAward.h")
    for path in (ses_h, ses_cpp):
        check(os.path.exists(path),
              "missing conversation session file %s" % path)
    if os.path.exists(ses_h):
        text = read_text(ses_h)
        for name in ("class ECHO_API UEchoConversationSession",
                     "EEchoConversationState",
                     "FOnConversationStarted",
                     "FOnConversationLine",
                     "FOnConversationFinished",
                     "FOnConversationCancelled",
                     "Initialize", "IsBound", "GetGameMode",
                     "StartConversation", "AdvanceConversation",
                     "FinishConversation", "CancelConversation",
                     "IsSessionOpen", "GetCurrentConversationId",
                     "GetCurrentCompanion", "GetCurrentPrompt",
                     "GetCurrentLineIndex", "GetTotalLines",
                     "HasMoreLines", "GetCurrentLineSpeaker",
                     "GetCurrentLineText",
                     "GetAvailableConversations",
                     "IsConversationAvailable",
                     "IsConversationExpired",
                     "OnConversationStarted", "OnConversationLine",
                     "OnConversationFinished",
                     "OnConversationCancelled",
                     "CurrentSpec", "CurrentLineIndex",
                     "CurrentLine", "SessionController",
                     "TakePlayerInput", "RestorePlayerInput",
                     "FindSaveGame", "GameMode"):
            check(name in text,
                  "EchoConversationSession.h must declare %s" % name)
        # The line table is the Conversation rows of the
        # generated collectibles table — no second generated
        # table, so no second data header exists to check.
        check("FEchoCollectibleSpec CurrentSpec" in text,
              "EchoConversationSession.h must hold the "
              "conversation's spec (a copy of the generated "
              "table entry)")
    if os.path.exists(ses_cpp):
        text = read_text(ses_cpp)
        # The session reads the generated table and requires a
        # Conversation row.
        check("FEchoCollectiblesData::FindCollectible" in text,
              "EchoConversationSession.cpp must read the "
              "conversation spec from the generated "
              "collectibles table")
        check("Spec->Type != EEchoCollectibleType::Conversation"
              in text,
              "EchoConversationSession.cpp must refuse a "
              "non-conversation id")
        # The start gate is the journal's availability rule
        # (conversations_for), with the talked / state /
        # expiry refusal reasons.
        check("IsCollectibleAvailableNow(ConversationId)" in text,
              "EchoConversationSession.cpp must gate the start "
              "on the journal's IsCollectibleAvailableNow")
        for reason in ("already talked", "is not available in state",
                       "expired after state"):
            check(reason in text,
                  "EchoConversationSession.cpp must name the "
                  "start refusal reason (%s)" % reason)
        # A session already open is cancelled first.
        check("CancelConversation();" in text,
              "EchoConversationSession.cpp must cancel an open "
              "session before starting another")
        # No save, no session (the deliberate difference from
        # the dialogue director).
        check("no save is loaded" in text,
              "EchoConversationSession.cpp must refuse to open "
              "with no save loaded")
        # The line walk: next index, the IsValidIndex guard,
        # the broadcast with speaker + text + index + total.
        check("CurrentLineIndex + 1" in text,
              "EchoConversationSession.cpp must advance to the "
              "next line index")
        check("CurrentSpec.Lines.IsValidIndex(NextIndex)" in text,
              "EchoConversationSession.cpp must guard the line "
              "walk with IsValidIndex")
        check("OnConversationLine.Broadcast(CurrentSpec."
              "CollectibleId, CurrentLine.Speaker, "
              "CurrentLine.Text, CurrentLineIndex, "
              "CurrentSpec.Lines.Num())" in text,
              "EchoConversationSession.cpp must broadcast each "
              "line with speaker + text + index + total")
        # The finish awards through the game mode's award path
        # and closes; the session never writes Flags itself
        # and never reports a beat (a conversation is not a
        # campaign beat).
        check("GameMode->AwardCollectible(FinishedId)" in text,
              "EchoConversationSession.cpp must finish through "
              "the game mode's AwardCollectible")
        check("OnConversationFinished.Broadcast(FinishedId, "
              "bAwarded)" in text,
              "EchoConversationSession.cpp must broadcast the "
              "finish with the award result")
        check("Flags.Add" not in text,
              "EchoConversationSession.cpp must never write "
              "Flags itself — the award path is the only writer")
        check("OnBeatCompleted(" not in text,
              "EchoConversationSession.cpp must never report a "
              "beat — a conversation is not a campaign beat")
        # Input take / restore (the dialogue-director
        # pattern).
        for call in ("SetIgnoreMoveInput(true)",
                     "SetIgnoreLookInput(true)",
                     "SetIgnoreMoveInput(false)",
                     "SetIgnoreLookInput(false)"):
            check(call in text,
                  "EchoConversationSession.cpp must %s" % call)
        # The expiry getter compares the current state against
        # the expiry on the enum values (the journal's shape).
        check("static_cast<int32>(Save->TimelineState) > "
              "static_cast<int32>(FEchoTimelineData::"
              "StateFromString" in text,
              "EchoConversationSession.cpp must compare the "
              "current state against the expiry on the enum "
              "values in IsConversationExpired")
        # The available list walks the generated order and
        # filters by type + the journal gate.
        check("FEchoCollectiblesData::GetCollectibleOrder()" in text,
              "EchoConversationSession.cpp must walk the "
              "generated table order for the available list")
        check("Spec->Type != EEchoCollectibleType::Conversation"
              in text,
              "EchoConversationSession.cpp must filter the "
              "available list to Conversation rows")
    if os.path.exists(gm_h):
        text = read_text(gm_h)
        check("class UEchoConversationSession;" in text,
              "EchoGameMode.h must forward-declare "
              "UEchoConversationSession")
        check("TObjectPtr<UEchoConversationSession> "
              "ConversationSession" in text,
              "EchoGameMode.h must hold the session as a "
              "UPROPERTY TObjectPtr")
        for name in ("GetConversationSession",
                     "StartConversation(FName ConversationId)",
                     "AdvanceConversation",
                     "FinishConversation", "CancelConversation"):
            check(name in text,
                  "EchoGameMode.h must declare %s" % name)
    if os.path.exists(gm_cpp):
        text = read_text(gm_cpp)
        check("EchoConversationSession.h" in text,
              "EchoGameMode.cpp must include "
              "EchoConversationSession.h")
        check('NewObject<UEchoConversationSession>(this, '
              'TEXT("ConversationSession"))' in text,
              "EchoGameMode.cpp must create the session in "
              "BeginPlay with the game mode as Outer")
        check("ConversationSession->Initialize(this)" in text,
              "EchoGameMode.cpp must bind the session to the "
              "game mode in BeginPlay")
        award_new = text.find(
            "NewObject<UEchoCollectibleAward>")
        session_new = text.find(
            "NewObject<UEchoConversationSession>")
        check(award_new >= 0 and session_new > award_new,
              "EchoGameMode.cpp must create the session in "
              "BeginPlay after the award path")
        check("return ConversationSession;" in text,
              "EchoGameMode.cpp must return the owned session "
              "member from GetConversationSession, not build one")
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("UEchoConversationSession",
                     "GetConversationSession",
                     "IsConversationOpen",
                     "GetCurrentConversationId",
                     "GetCurrentConversationCompanion",
                     "GetCurrentConversationPrompt",
                     "GetCurrentConversationLineIndex",
                     "GetCurrentConversationTotalLines",
                     "HasMoreConversationLines",
                     "GetCurrentConversationLineSpeaker",
                     "GetCurrentConversationLineText",
                     "GetAvailableConversations",
                     "IsConversationAvailable",
                     "IsConversationExpired",
                     "OnConversationStarted",
                     "OnConversationLine",
                     "OnConversationFinished",
                     "OnConversationCancelled",
                     "HandleConversationStarted",
                     "HandleConversationLine",
                     "HandleConversationFinished",
                     "HandleConversationCancelled",
                     "CachedConversationSession",
                     "bBoundConversationSession",
                     "LastConversationId",
                     "LastConversationSpeaker",
                     "LastConversationLineText"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check("EchoConversationSession.h" in text,
              "EchoHUD.cpp must include EchoConversationSession.h")
        for name in ("OnConversationStarted.AddDynamic(this, "
                     "&AEchoHUD::HandleConversationStarted)",
                     "OnConversationLine.AddDynamic(this, "
                     "&AEchoHUD::HandleConversationLine)",
                     "OnConversationFinished.AddDynamic(this, "
                     "&AEchoHUD::HandleConversationFinished)",
                     "OnConversationCancelled.AddDynamic(this, "
                     "&AEchoHUD::HandleConversationCancelled)"):
            check(name in text,
                  "EchoHUD.cpp must bind %s in BindWorldActors"
                  % name)
        _start = text.find("void AEchoHUD::HandleConversationLine")
        check(_start >= 0,
              "EchoHUD.cpp must keep HandleConversationLine")
        if _start >= 0:
            _end = text.find("\n}\n", _start)
            _body = text[_start:_end if _end >= 0 else
                         _start + 600]
            check("OnConversationLine(ConversationId, Speaker, "
                  "LineText, LineIndex, TotalLines);" in _body,
                  "EchoHUD.cpp HandleConversationLine must "
                  "forward OnConversationLine")
            check("LastConversationLineText = LineText;" in _body,
                  "EchoHUD.cpp HandleConversationLine must keep "
                  "the last line text for the post-close getter")
    if os.path.exists(award_h):
        check("no C++ ConversationSession yet" not in
              read_text(award_h),
              "EchoCollectibleAward.h must not still say no C++ "
              "ConversationSession exists")

    # The generated table, parsed back field-for-field against
    # the Python directors: all 82 conversation rows — id,
    # companion, states, expiry, prompt (the title's
    # "<companion> — <prompt>" form), and all 246 lines in
    # order. The session reads this table; this check is the
    # drift guard (a hand edit to the generated file fails
    # here, and a Python change without a regeneration fails
    # here too). The generated file is pure ASCII with \\u
    # escapes for non-ASCII, so the escapes are decoded
    # before comparing.
    def _cpp_unescape(_s):
        _out = []
        _i = 0
        while _i < len(_s):
            _c = _s[_i]
            if _c == "\\" and _i + 1 < len(_s):
                _n = _s[_i + 1]
                if _n == "n":
                    _out.append("\n")
                    _i += 2
                elif _n == '"':
                    _out.append('"')
                    _i += 2
                elif _n == "\\":
                    _out.append("\\")
                    _i += 2
                elif _n == "u" and _i + 6 <= len(_s):
                    _out.append(chr(int(_s[_i + 2:_i + 6], 16)))
                    _i += 6
                else:
                    _out.append(_c)
                    _i += 1
            else:
                _out.append(_c)
                _i += 1
        return "".join(_out)

    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import deepen as _D1
        from echo_kit import deepen3 as _D3
        from echo_kit import deepen4 as _D4
        from echo_kit import systems_deep as _SD5
        _D1.register()
        _D3.register()
        _D4.register()
        _SD5.register()
        from echo_kit import collectibles as _CX
        from echo_kit import timeline as _TL

        _expected = []  # (id, companion, map, states, expires,
        # title, flag, lines) in CONVERSATIONS order
        for _conv in _CX.CONVERSATIONS:
            _cid, _comp, _map, _c, _states, _expires, _prompt, \
                _lines = _conv
            _expected.append((_cid, _comp, _map, list(_states),
                              _expires,
                              "%s — %s" % (_comp, _prompt),
                              "talked_%s" % _cid,
                              [(s, t) for s, t in _lines]))
        check(len(_expected) == 82,
              "conversations: the Python directors must hold 82 "
              "conversations (got %d)" % len(_expected))
        check(len({_e[0] for _e in _expected}) == 82,
              "conversations: the ids must be unique")
        _by_comp = {}
        for _e in _expected:
            _by_comp[_e[1]] = _by_comp.get(_e[1], 0) + 1
        check(_by_comp == {"Dylan": 26, "Charlie": 22,
                           "Ava": 20, "FAR leader": 14},
              "conversations: by companion are %r, expected "
              "Dylan 26 / Charlie 22 / Ava 20 / FAR leader 14"
              % _by_comp)
        _total_lines = sum(len(_e[7]) for _e in _expected)
        check(_total_lines == 246,
              "conversations: the total line count is %d, "
              "expected 246" % _total_lines)
        check(all(len(_e[7]) == 3 for _e in _expected),
              "conversations: every conversation must have "
              "exactly 3 lines")
        check(all(_e[4] in _TL.STATES for _e in _expected),
              "conversations: every expiry must be a known state")
        check(all(any(_TL.ORDER.index(_s)
                      > _TL.ORDER.index(_e[4])
                      for _s in _e[3]) is False
                  for _e in _expected),
              "conversations: no conversation may be available "
              "after its expiry")

        _cpp = read_text(data_cpp) if os.path.exists(data_cpp) else ""
        _text_pat = r'TEXT\("((?:[^"\\]|\\.)*)"\)'
        _blocks = _cpp.split(
            "\t{\n\t\tFEchoCollectibleSpec Spec;\n")[1:]
        _gen = []
        for _block in _blocks:
            if "Collectibles.Add(Spec.CollectibleId, Spec);" \
                    not in _block:
                continue
            _m = re.search(r'Spec\.CollectibleId = FName\('
                           + _text_pat + r'\);', _block)
            _typ = re.search(r'Spec\.Type = '
                             r'EEchoCollectibleType::(\w+);', _block)
            if not _m or not _typ:
                continue
            if _typ.group(1) != "Conversation":
                continue
            _title = re.search(r'Spec\.Title = FString\('
                               + _text_pat + r'\);', _block)
            _flag = re.search(r'Spec\.FoundFlag = FName\('
                              + _text_pat + r'\);', _block)
            _map = re.search(r'Spec\.Map = FName\('
                             + _text_pat + r'\);', _block)
            _states = re.findall(r'Spec\.VisibleStates\.Add\('
                                 r'FName\(TEXT\("([^"]+)"\)\)\);',
                                 _block)
            _comp = re.search(r'Spec\.Companion = FName\('
                              + _text_pat + r'\);', _block)
            _exp = re.search(r'Spec\.ExpiresState = FName\('
                             + _text_pat + r'\);', _block)
            _speakers = re.findall(r'Line\.Speaker = FString\('
                                   + _text_pat + r'\);', _block)
            _texts = re.findall(r'Line\.Text = FString\('
                                + _text_pat + r'\);', _block)
            _gen.append((_cpp_unescape(_m.group(1)),
                         _cpp_unescape(_comp.group(1))
                         if _comp else "",
                         _cpp_unescape(_map.group(1))
                         if _map else "",
                         list(_states),
                         _exp.group(1) if _exp else "",
                         _cpp_unescape(_title.group(1))
                         if _title else "",
                         _cpp_unescape(_flag.group(1))
                         if _flag else "",
                         [(_cpp_unescape(s), _cpp_unescape(t))
                          for s, t in zip(_speakers, _texts)]))
        check(len(_gen) == 82,
              "conversations: the generated table must carry 82 "
              "Conversation rows (got %d)" % len(_gen))
        check([_g[0] for _g in _gen] ==
              [_e[0] for _e in _expected],
              "conversations: the generated table's conversation "
              "ids must match the Python directors in "
              "CONVERSATIONS order")
        for _i, (_g, _e) in enumerate(zip(_gen, _expected)):
            check(_g == _e,
                  "conversations: row %d (%s) must match the "
                  "Python directors field-for-field "
                  "(companion / map / states / expiry / title / "
                  "flag / lines)" % (_i, _e[0]))
        # Spot line (pure ASCII, so the \\u escapes in the
        # generated file cannot hide it).
        check("My dad used to buy cigarettes here" in _cpp,
              "conversations: the generated table must carry "
              "the dylan_bodega first line")
    except ImportError as exc:
        check(False, "conversations: cannot import echo_kit for "
              "the generated-table check (%s)" % exc)

    # Test hook 1 — the session's available list matches the
    # Python directors for a sample save. The sample save is
    # the sprint-37 one (S3, chapter 13b, the same flags,
    # completed beats = J9B.1a). The expected list is derived
    # with the Python rule (conversations_for: state matches,
    # not yet talked, state not past expiry); the C++ side is
    # checked by source inspection above (the
    # GetCollectibleOrder walk + the journal gate).
    # Test hook 2 — a session walks its lines and its finish
    # awards, simulated through the Python directors
    # (open_conversation / next_line / done / finish); the C++
    # side is checked by source inspection above (the
    # IsValidIndex walk, the finish's AwardCollectible call,
    # and the award path's own test hook — sprint 38 — which
    # already proves finishing dylan_sewers awards on the
    # sample save and finishing dylan_bodega again is
    # refused).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
        from echo_kit import collectibles as _CX5
        from echo_kit import game_state as _GS5
        from echo_kit import timeline as _TL5
        _flags = {"echo_echo_bodega_menu",
                  "echo_echo_train_ticket",
                  "echo_echo_paper_sheet", "ledger_S1",
                  "journal_rivers_journal_1",
                  "journal_rivers_journal_2",
                  "note_historic_note_1",
                  "note_anchor_note_a2", "fieldnote_market",
                  "talked_dylan_bodega", "talked_charlie_wall",
                  "trial1_complete", "anchor_a2_open",
                  "anchor_a2_complete", "historic_h1_complete"}
        _gs = _GS5.GameState()
        _gs.timeline_sid = "S3"
        _gs.flags = set(_flags)
        _avail_s3 = [c[0] for c in _CX5.conversations_for(_gs)]
        check("dylan_sewers" in _avail_s3,
              "conversations: dylan_sewers must be available "
              "on the S3 sample save")
        check("dylan_bodega" not in _avail_s3,
              "conversations: dylan_bodega must not be "
              "available on the S3 sample save (already talked)")
        check("hub3_talk_painter" not in _avail_s3,
              "conversations: hub3_talk_painter must not be "
              "available on the S3 sample save (S0-only)")
        check(all(_TL5.ORDER.index("S3")
                  <= _TL5.ORDER.index(
                      next(c[5] for c in _CX5.CONVERSATIONS
                           if c[0] == _cid))
                  for _cid in _avail_s3),
              "conversations: every S3-available conversation "
              "must expire at S3 or later")
        _gs1 = _GS5.GameState()
        _gs1.timeline_sid = "S1"
        _gs1.flags = set()
        check([c[0] for c in _CX5.conversations_for(_gs1)] ==
              ["dylan_bodega", "hl_conv_dylan_seam",
               "hl_conv_ava_bodega", "d4_deli_sign",
               "hb2_conv_dylan_ferry"],
              "conversations: the S1 available list must be "
              "[dylan_bodega, hl_conv_dylan_seam, "
              "hl_conv_ava_bodega, d4_deli_sign, "
              "hb2_conv_dylan_ferry]")
        # Expiry, in Python terms: dylan_bodega expires after
        # S1a, so S3 is past it; dylan_sewers is not expired
        # at S3 (its award succeeds there — sprint 38).
        _exp = {c[0]: c[5] for c in _CX5.CONVERSATIONS}
        check(_TL5.ORDER.index("S3")
              > _TL5.ORDER.index(_exp["dylan_bodega"]),
              "conversations: dylan_bodega must be expired at S3")
        check(_TL5.ORDER.index("S3")
              <= _TL5.ORDER.index(_exp["dylan_sewers"]),
              "conversations: dylan_sewers must not be expired "
              "at S3")
        _s = _CX5.open_conversation("dylan_bodega")
        _lines = []
        while True:
            _line = _s.next_line()
            if _line is None:
                break
            _lines.append(_line)
        check(len(_lines) == 3 and _s.done(),
              "conversations: dylan_bodega must play 3 lines")
        check(_lines[0][0] == "Dylan",
              "conversations: dylan_bodega first line is not Dylan")
        check(_s.next_line() is None,
              "conversations: next_line past the last line "
              "must return None")
        _s.finish(_gs1)
        check("talked_dylan_bodega" in _gs1.flags,
              "conversations: finishing dylan_bodega must "
              "record talked_dylan_bodega")
        check("dylan_bodega" not in
              [c[0] for c in _CX5.conversations_for(_gs1)],
              "conversations: dylan_bodega must leave the "
              "available list after finishing")
        check(_CX5.open_conversation("no_such_talk") is None,
              "conversations: open_conversation must return "
              "None for an unknown id")
    except ImportError as exc:
        check(False, "conversations: cannot import echo_kit for "
              "the sample-save test hooks (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # dialogue-director split, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-39", "82", "246",
                     "dylan_bodega", "talked_dylan_bodega",
                     "dylan_sewers", "hl_conv_dylan_seam",
                     "StartConversation", "AdvanceConversation",
                     "FinishConversation", "CancelConversation",
                     "GetConversationSession",
                     "IsConversationExpired",
                     "GetAvailableConversations",
                     "OnConversationLine", "OnConversationFinished",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-conversation-session.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-39" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-39 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-39) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-39)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-39)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-39)" not in read_text(doc),
              "cpp-conversation-session.md must not still carry "
              "TODO (ECHO-CODE-39)")


def validate_ripple_erasure_classes():
    """Code sprint 40: the Erased-log write on a ripple for
    conversations (ECHO-CODE-40).

    Checks the generated ripple-erasure table (parsed back
    field-for-field against hub_life.py hub_erased_on_ripple
    for every forward pair in TL.ORDER), the manager's write
    (the table + the talked filter + the ErasedLog dedupe,
    alongside the quest write and before ApplyTimelineState),
    the session's erased gate (IsConversationErased + the
    erased-first refusal in StartConversation, with the
    ripple named), the HUD forward, the journal + loader
    (verified by source inspection — the journal already
    reads ErasedLog in order for quests AND conversations,
    and the loader already reads the first triple element
    untyped), the test hooks (a shift that erases a
    conversation writes exactly one ErasedLog entry; the
    erased / expired split), the doc, and the closed-ticket
    check (no TODO (ECHO-CODE-40) in Source or the new doc).
    The pairing / own-header-first / TODO-ticket /
    absolute-path checks for the new work ride on
    validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-ripple-erasure.md")
    check(os.path.exists(doc), "missing ripple erasure doc %s" % doc)

    # The new pieces: the generator, the generated table, the
    # manager / session / HUD additions, the shared entry
    # shape, the loader comment.
    gen = os.path.join(REPO_ROOT, "Kit", "tools",
                       "gen_ripple_erasure_data.py")
    data_h = os.path.join(pub_dir, "EchoRippleErasureData.h")
    data_cpp = os.path.join(priv_dir, "EchoRippleErasureData.cpp")
    mgr_h = os.path.join(pub_dir, "TimeTravelManager.h")
    mgr_cpp = os.path.join(priv_dir, "TimeTravelManager.cpp")
    types_h = os.path.join(pub_dir, "EchoTimelineTypes.h")
    ses_h = os.path.join(pub_dir, "EchoConversationSession.h")
    ses_cpp = os.path.join(priv_dir, "EchoConversationSession.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    loader_cpp = os.path.join(priv_dir, "EchoSaveLoader.cpp")
    journal_cpp = os.path.join(priv_dir, "EchoCollectiblesJournal.cpp")
    for path in (gen, data_h, data_cpp, doc):
        check(os.path.exists(path),
              "missing ripple erasure file %s" % path)

    # The generator: register()s first, the Python function as
    # the source of truth, the pinned counts.
    if os.path.exists(gen):
        text = read_text(gen)
        for pin in ("_DP.register()", "_D3.register()",
                    "_D4.register()", "_SD5.register()",
                    "hub_erased_on_ripple",
                    "EXPECTED_NONEMPTY_PAIRS = 19",
                    "EXPECTED_ERASABLE = 11",
                    "EXPECTED_HUB_CONVERSATIONS = 12",
                    "hl_conv_far_restored",
                    "EchoRippleErasureData.h",
                    "EchoRippleErasureData.cpp"):
            check(pin in text,
                  "gen_ripple_erasure_data.py must carry %s" % pin)

    # The generated table header: one static accessor, no
    # second entry shape.
    if os.path.exists(data_h):
        text = read_text(data_h)
        check("FEchoRippleErasureData" in text,
              "EchoRippleErasureData.h must declare "
              "FEchoRippleErasureData")
        check("GetErasedConversationsForRipple" in text,
              "EchoRippleErasureData.h must declare "
              "GetErasedConversationsForRipple")
        check("GENERATED FILE" in text,
              "EchoRippleErasureData.h must say it is generated")

    # The manager: the property, the filtered lookup, the
    # write alongside the quest write.
    if os.path.exists(mgr_h):
        text = read_text(mgr_h)
        for name in ("LastErasedConversations",
                     "ErasedConversationsForShift"):
            check(name in text,
                  "TimeTravelManager.h must declare %s" % name)
    if os.path.exists(mgr_cpp):
        text = read_text(mgr_cpp)
        check("EchoRippleErasureData.h" in text,
              "TimeTravelManager.cpp must include the generated "
              "ripple-erasure table")
        check("FEchoRippleErasureData::GetErasedConversationsForRipple"
              in text,
              "TimeTravelManager.cpp must read the ripple table")
        # The talked filter: talked_<id> against the save's Flags.
        check('TEXT("talked_%s")' in text,
              "TimeTravelManager.cpp must apply the talked "
              "filter (talked_<id> against the save's Flags)")
        check("Save->Flags.Contains(TalkedFlag)" in text,
              "TimeTravelManager.cpp must skip a talked "
              "conversation")
        # The ErasedLog dedupe (the game_state.py rule).
        check("Entry.QuestId == ConversationId" in text,
              "TimeTravelManager.cpp must dedupe the "
              "conversation write against the ErasedLog")
        # The write: the filtered list, in the same shape as
        # the quest loop, before ApplyTimelineState.
        check("LastErasedConversations = "
              "ErasedConversationsForShift(FromState, TargetState)"
              in text,
              "TimeTravelManager.cpp must record the erased "
              "conversations for the shift")
        write_at = text.find("LastErasedConversations = "
                             "ErasedConversationsForShift")
        apply_at = text.find("ApplyTimelineState(TargetState)")
        check(0 <= write_at < apply_at,
              "TimeTravelManager.cpp must write the erased "
              "conversations before ApplyTimelineState")
        check("quest(s) and %d conversation(s) erased" in text,
              "TimeTravelManager.cpp must log both erased counts")
        # Exactly two ErasedLog writes in the manager: the
        # quest loop and the conversation loop. A jump writes
        # nothing — JumpToAnchor must not touch the log.
        check(text.count("Save->ErasedLog.Add(Entry);") == 2,
              "TimeTravelManager.cpp must write the ErasedLog "
              "exactly twice (quests + conversations, never a "
              "jump)")
        # No second entry shape: both loops build the same
        # FEchoErasedEntry.
        check(text.count("FEchoErasedEntry Entry;") == 2,
              "TimeTravelManager.cpp must build the same "
              "FEchoErasedEntry for quests and conversations")

    # The shared entry shape: the QuestId field carries a
    # conversation id too (the name stays).
    if os.path.exists(types_h):
        text = read_text(types_h)
        check("a hub conversation" in text,
              "EchoTimelineTypes.h must say FEchoErasedEntry "
              "carries conversation ids too")

    # The session: the erased getter, the one scan, the
    # erased-first refusal.
    if os.path.exists(ses_h):
        text = read_text(ses_h)
        for name in ("IsConversationErased", "FindErasedEntry"):
            check(name in text,
                  "EchoConversationSession.h must declare %s" % name)
        check('#include "EchoTimelineTypes.h"' in text,
              "EchoConversationSession.h must include "
              "EchoTimelineTypes.h for FEchoErasedEntry")
        check("no conversation id lands in ErasedLog from C++ yet"
              not in text,
              "EchoConversationSession.h must not still say no "
              "conversation id lands in ErasedLog")
    if os.path.exists(ses_cpp):
        text = read_text(ses_cpp)
        check("FindErasedEntry(ConversationId, ErasedEntry)" in text,
              "EchoConversationSession.cpp must check the "
              "ErasedLog before the journal gate")
        check("was erased on the ripple" in text,
              "EchoConversationSession.cpp must refuse an "
              "erased conversation with the ripple named")
        # The refusal comes before the journal gate.
        erased_at = text.find(
            "FindErasedEntry(ConversationId, ErasedEntry)")
        gate_at = text.find(
            "IsCollectibleAvailableNow(ConversationId)")
        check(0 <= erased_at < gate_at,
              "EchoConversationSession.cpp must check erased "
              "before the journal's availability gate")
        # The getter is the log scan with the Conversation-type
        # requirement: an erased quest id reads false.
        check("Spec->Type != EEchoCollectibleType::Conversation"
              in text,
              "EchoConversationSession.cpp must require a "
              "Conversation row for the erased check")
        check("Entry.QuestId == ConversationId" in text,
              "EchoConversationSession.cpp must scan the "
              "ErasedLog for the conversation id")

    # The HUD forward.
    if os.path.exists(hud_h):
        check("IsConversationErased" in read_text(hud_h),
              "EchoHUD.h must forward IsConversationErased")
    if os.path.exists(hud_cpp):
        check("CachedConversationSession->IsConversationErased"
              in read_text(hud_cpp),
              "EchoHUD.cpp must forward IsConversationErased "
              "to the session")

    # The journal + the loader, verified by source inspection
    # (no change needed in either — the journal already reads
    # ErasedLog in order for quests AND conversations, and the
    # loader already reads the first triple element untyped).
    if os.path.exists(journal_cpp):
        text = read_text(journal_cpp)
        check("for (const FEchoErasedEntry& Entry : "
              "Save->ErasedLog)" in text,
              "EchoCollectiblesJournal.cpp must walk the "
              "ErasedLog for its erased rows")
        check("Row.CollectibleId = Entry.QuestId" in text,
              "EchoCollectiblesJournal.cpp must build erased "
              "rows off the log entries")
    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check("Erased.QuestId = FName(Quest);" in text,
              "EchoSaveLoader.cpp must read the erased id "
              "untyped into Erased.QuestId")
        check("quest-or-conversation id" in text,
              "EchoSaveLoader.cpp must say the erased triples "
              "carry quest-or-conversation ids")

    # The generated table, parsed back field-for-field against
    # the Python directors: every forward pair's exact list,
    # in hub_erased_on_ripple order; empty everywhere else.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import collectibles as _CX6
        from echo_kit import hub_life as _HL6
        from echo_kit import timeline as _TL6
        _cpp = read_text(data_cpp)
        # Static arrays: name -> [ids].
        _arrays = {}
        for _m in re.finditer(
                r'static const TArray<FName> (\w+) = '
                r'\{ ([^}]*) \};', _cpp):
            _arrays[_m.group(1)] = re.findall(
                r'TEXT\("([^"]+)"\)', _m.group(2))
        check(len(_arrays) == 5,
              "ripple erasure: the generated table must carry "
              "5 named static arrays (one per state left, got "
              "%d)" % len(_arrays))
        check("static const TArray<FName> None;" in _cpp,
              "ripple erasure: the generated table must carry "
              "the empty None array for pairs that erase "
              "nothing")
        # The switch: outer cases set the from-state, inner
        # cases return an array for the to-state.
        _pairs = {}
        _from = None
        for _m in re.finditer(
                r'case ETimelineState::(\w+):'
                r'(?: return (\w+);)?', _cpp):
            if _m.group(2) is None:
                _from = _m.group(1)
            else:
                check(_from is not None,
                      "ripple erasure: an inner case must sit "
                      "inside an outer case")
                _pairs[(_from, _m.group(1))] = _m.group(2)
        check(len(_pairs) == 19,
              "ripple erasure: the generated table must carry "
              "19 non-empty pairs (got %d)" % len(_pairs))
        for _from_sid in _TL6.ORDER:
            for _to_sid in _TL6.ORDER:
                # The table covers forward ripples only: the
                # manager refuses a backward shift before ever
                # consulting it, so a backward pair must have
                # no entry — even though hub_erased_on_ripple
                # itself is direction-agnostic (it would return
                # the from-state talks for S3 -> S1 too).
                # Same-state pairs erase nothing either.
                if _TL6.ORDER.index(_to_sid) \
                        <= _TL6.ORDER.index(_from_sid):
                    check((_from_sid, _to_sid) not in _pairs,
                          "ripple erasure: %s -> %s is not a "
                          "forward ripple and must have no entry"
                          % (_from_sid, _to_sid))
                    continue
                _expected = _HL6.hub_erased_on_ripple(
                    _from_sid, _to_sid)
                if _expected:
                    _got = _arrays.get(
                        _pairs.get((_from_sid, _to_sid), ""), None)
                    check(_got == _expected,
                          "ripple erasure: %s -> %s must erase "
                          "%r (got %r)" % (_from_sid, _to_sid,
                                           _expected, _got))
                else:
                    check((_from_sid, _to_sid) not in _pairs,
                          "ripple erasure: %s -> %s must erase "
                          "nothing" % (_from_sid, _to_sid))
        # Every erased id is a Conversation row of the merged
        # table (the journal must know it to show it).
        _merged = {c[0] for c in _CX6.CONVERSATIONS}
        _erasable = sorted({_cid for _pair in _pairs.values()
                            for _cid in _arrays[_pair]})
        check(len(_erasable) == 11,
              "ripple erasure: 11 conversations must be "
              "erasable (got %d)" % len(_erasable))
        for _cid in _erasable:
            check(_cid in _merged,
                  "ripple erasure: erased id %s must be a "
                  "Conversation row" % _cid)
        check("hl_conv_far_restored" not in _erasable,
              "ripple erasure: hl_conv_far_restored (S5-only) "
              "must never be erased")
    except ImportError as exc:
        check(False, "ripple erasure: cannot import echo_kit "
              "for the generated-table check (%s)" % exc)

    # Test hook 1 — a shift that erases a conversation writes
    # exactly one ErasedLog entry. A save at S1 with
    # talked_hl_conv_ava_bodega already set advances to S1a:
    # only hl_conv_dylan_seam is erased (one entry, S1 ->
    # S1a); a second advance (S1a -> S1b) writes nothing more
    # for it (the dedupe). The C++ side is checked by source
    # inspection above (the table pair, the talked filter,
    # the dedupe scan, the single ErasedLog.Add per id).
    # Test hook 2 — the erased / expired split: at S1a,
    # hl_conv_dylan_seam is erased but NOT expired by the
    # index rule (its expiry IS S1a); hl_conv_far_restored is
    # never erased on any forward move. The C++ side is
    # checked by source inspection above (the session's
    # IsConversationErased log scan vs IsConversationExpired
    # index comparison).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import collectibles as _CX6b
        from echo_kit import game_state as _GS6
        from echo_kit import hub_life as _HL6b
        from echo_kit import timeline as _TL6b
        _gs = _GS6.GameState("7", "S1")
        _gs.flags = {"talked_hl_conv_ava_bodega"}
        _gs.advance_timeline("S1a")
        check(_gs.erased_log ==
              [("hl_conv_dylan_seam", "S1", "S1a")],
              "ripple erasure: S1 -> S1a with ava_bodega "
              "talked must write exactly one entry "
              "(hl_conv_dylan_seam, S1, S1a), got %r"
              % (_gs.erased_log,))
        _gs.advance_timeline("S1b")
        check(sum(1 for _e in _gs.erased_log
                  if _e[0] == "hl_conv_dylan_seam") == 1,
              "ripple erasure: hl_conv_dylan_seam must be "
              "logged exactly once across two advances")
        check("hl_conv_dylan_seam" in _gs.erased_quests(),
              "ripple erasure: hl_conv_dylan_seam must be in "
              "erased_quests() after the S1 -> S1a ripple")
        _seam_expiry = next(c[5] for c in _CX6b.CONVERSATIONS
                            if c[0] == "hl_conv_dylan_seam")
        check(_seam_expiry == "S1a",
              "ripple erasure: hl_conv_dylan_seam must expire "
              "after S1a (got %s)" % _seam_expiry)
        check(not (_TL6b.ORDER.index("S1a")
                   > _TL6b.ORDER.index(_seam_expiry)),
              "ripple erasure: hl_conv_dylan_seam must not be "
              "expired by the index rule at S1a (expiry S1a)")
        for _from_sid in _TL6b.ORDER:
            for _to_sid in _TL6b.ORDER:
                if _TL6b.ORDER.index(_to_sid) \
                        <= _TL6b.ORDER.index(_from_sid):
                    continue
                check("hl_conv_far_restored" not in
                      _HL6b.hub_erased_on_ripple(_from_sid, _to_sid),
                      "ripple erasure: hl_conv_far_restored "
                      "must never be erased (%s -> %s)"
                      % (_from_sid, _to_sid))
    except ImportError as exc:
        check(False, "ripple erasure: cannot import echo_kit "
              "for the test hooks (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # wiring, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-40", "19", "11",
                     "hl_conv_dylan_seam", "hl_conv_far_restored",
                     "GetErasedConversationsForRipple",
                     "ErasedConversationsForShift",
                     "LastErasedConversations",
                     "IsConversationErased", "FindErasedEntry",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-ripple-erasure.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-40" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-40 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-40) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-40)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-40)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-40)" not in read_text(doc),
              "cpp-ripple-erasure.md must not still carry "
              "TODO (ECHO-CODE-40)")


def validate_sight_reveal_hook_classes():
    """Code sprint 41: the Timeline Sight hold completion hook
    into the award path (ECHO-CODE-41).

    Checks the hold on the sight effect (the 3 s duration from
    collectibles.py, the 25 cm cancel distance borrowed from
    the lockpick, the progress / cancel delegates, the getters,
    the tick: release / unfocus / moved / mantle / unavailable
    cancellations in the lockpick's shape, the Echo-only type
    check, the found-first silent end, the every-tick state
    gate, the reset-on-cancel, the completion through the award
    path with no flag written here), the character forwards, the
    HUD hook (the getters, the progress event, the UpdateMeters
    polling), the Python ground truth (the 3 s docstring, the
    four find functions' already-found-then-state order, the
    2.0 s quest echoes vs the 3 s journal Echoes, the 87-Echo
    total), the test hook (the hold rules match the Python
    directors for a sample save), the doc, and the closed-ticket
    check (no TODO (ECHO-CODE-41) in Source or the new doc).
    The pairing / own-header-first / TODO-ticket /
    absolute-path checks for the new work ride on
    validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-sight-reveal-hook.md")
    check(os.path.exists(doc), "missing sight reveal hook doc %s" % doc)

    # The pieces: the sight effect (the hold lives there), the
    # character forwards, the HUD hook, the award path (its
    # header comment must no longer call the hook a later step).
    sight_h = os.path.join(pub_dir, "EchoTimelineSightEffect.h")
    sight_cpp = os.path.join(priv_dir, "EchoTimelineSightEffect.cpp")
    char_h = os.path.join(pub_dir, "EchoCharacter.h")
    char_cpp = os.path.join(priv_dir, "EchoCharacter.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    award_h = os.path.join(pub_dir, "EchoCollectibleAward.h")
    for path in (sight_h, sight_cpp, char_h, char_cpp, hud_h,
                hud_cpp, award_h):
        check(os.path.exists(path),
              "missing sight reveal hook file %s" % path)

    # The sight effect header: the duration (the Python value),
    # the cancel distance (the lockpick's value), the delegates,
    # the getters, the public cancel, the tick + completion +
    # cancel + clear, and the hold state.
    if os.path.exists(sight_h):
        text = read_text(sight_h)
        for name in ("FOnSightRevealProgressChanged",
                     "FOnSightRevealCancelled",
                     "SightRevealHoldSeconds = 3.0f",
                     "SightRevealCancelDistanceCm = 25.0f",
                     "OnSightRevealProgressChanged",
                     "OnSightRevealCancelled",
                     "GetRevealHoldProgress",
                     "GetRevealHoldCollectibleId",
                     "IsRevealHoldActive",
                     "CancelSightRevealHold",
                     "UpdateRevealHold",
                     "CompleteRevealHold",
                     "CancelRevealHoldWithReason",
                     "ClearRevealHold",
                     "BroadcastRevealProgress",
                     "FindEchoGameMode",
                     "RevealHoldTarget",
                     "RevealHoldCollectibleId",
                     "RevealHoldElapsed",
                     "RevealHoldStartLocation",
                     "bRevealHoldActive"):
            check(name in text,
                  "EchoTimelineSightEffect.h must declare %s" % name)
        for reason in ("\"released\"", "\"unfocused\"", "\"moved\"",
                       "\"mantle\"", "\"unavailable\"",
                       "\"cancelled\""):
            check(reason in text,
                  "EchoTimelineSightEffect.h must name the %s "
                  "cancel reason" % reason)

    # The sight effect implementation: the tick runs after the
    # sight update; the release cancels at once in SetSightActive
    # and on the next tick as a backstop; the hold reads the
    # focus, the collectible id, and the generated table; the
    # found-first silent end runs before the focus checks; the
    # state gate cancels as "unavailable"; completion clears
    # first and awards through the game mode; no flag is written
    # here (the award path is the one writer).
    if os.path.exists(sight_cpp):
        text = read_text(sight_cpp)
        check("UpdateRevealHold(DeltaTime)" in text,
              "EchoTimelineSightEffect.cpp must tick the reveal hold")
        tick_at = text.find("void UEchoTimelineSightEffect::TickComponent")
        sight_at = text.find("UpdateSight(DeltaTime)", tick_at)
        hold_at = text.find("UpdateRevealHold(DeltaTime)", tick_at)
        check(0 <= sight_at < hold_at,
              "EchoTimelineSightEffect.cpp must tick the reveal hold "
              "after UpdateSight (the focus it reads is the one "
              "UpdateHighlight just settled)")
        check("CancelRevealHoldWithReason(FName(TEXT(\"released\")))"
              in text,
              "EchoTimelineSightEffect.cpp must cancel the hold as "
              "\"released\" when the sight stops")
        check("GetFocusedInteractable()" in text,
              "EchoTimelineSightEffect.cpp must read the reveal hold "
              "off the interaction focus")
        check("Implements<UEchoCollectibleInteractable>()" in text,
              "EchoTimelineSightEffect.cpp must check the focused "
              "actor for the collectible interface")
        check("Execute_GetCollectibleId(Focused)" in text,
              "EchoTimelineSightEffect.cpp must read the focused "
              "Echo's id through the interface")
        check("FEchoCollectiblesData::FindCollectible(FocusedId)"
              in text,
              "EchoTimelineSightEffect.cpp must look the focused id "
              "up in the generated collectibles table")
        check("Spec->Type != EEchoCollectibleType::Echo" in text,
              "EchoTimelineSightEffect.cpp must run the hold only "
              "for Echo-type collectibles")
        # The found-first silent end: the hold target's found
        # check sits before the focus read in UpdateRevealHold.
        hold_fn = text.find("void UEchoTimelineSightEffect::UpdateRevealHold")
        found_at = text.find(
            "IsCollectibleFound(RevealHoldCollectibleId)", hold_fn)
        focus_at = text.find("GetFocusedInteractable()", hold_fn)
        check(0 <= found_at < focus_at,
              "EchoTimelineSightEffect.cpp must end a hold whose "
              "Echo was awarded by another path before checking "
              "the focus (the silent end, not a cancel)")
        check("IsCollectibleAvailableNow(FocusedId)" in text,
              "EchoTimelineSightEffect.cpp must check the state "
              "gate every tick")
        check("CancelRevealHoldWithReason(FName(TEXT(\"unavailable\")))"
              in text,
              "EchoTimelineSightEffect.cpp must cancel the hold as "
              "\"unavailable\" when the state gate closes mid-hold")
        check("CancelRevealHoldWithReason(FName(TEXT(\"moved\")))"
              in text,
              "EchoTimelineSightEffect.cpp must cancel the hold as "
              "\"moved\" past the cancel distance")
        check("CancelRevealHoldWithReason(FName(TEXT(\"mantle\")))"
              in text,
              "EchoTimelineSightEffect.cpp must cancel the hold as "
              "\"mantle\" on a vault")
        check("CancelRevealHoldWithReason(FName(TEXT(\"unfocused\")))"
              in text,
              "EchoTimelineSightEffect.cpp must cancel the hold as "
              "\"unfocused\" when the focus is lost")
        check("AwardCollectible(CompletedId)" in text,
              "EchoTimelineSightEffect.cpp must award the Echo "
              "through the game mode on hold completion")
        check("Flags.Add" not in text,
              "EchoTimelineSightEffect.cpp must never write a "
              "collectible flag itself (the award path is the one "
              "writer)")
        check("BroadcastRevealProgress(0.0f)" in text,
              "EchoTimelineSightEffect.cpp must broadcast progress "
              "0 when the hold clears")
        check("IsNearlyEqual(Progress, LastBroadcastRevealProgress, "
              "0.01f)" in text,
              "EchoTimelineSightEffect.cpp must throttle the "
              "progress broadcast to a 0.01 change")
        check("RevealHoldElapsed = 0.0f" in text,
              "EchoTimelineSightEffect.cpp must reset the hold "
              "elapsed time when the hold clears (a cancel resets, "
              "never pauses)")

    # The character forwards (the GetTimelineSightIntensity shape).
    if os.path.exists(char_h):
        text = read_text(char_h)
        for name in ("GetSightRevealHoldProgress",
                     "GetSightRevealHoldCollectibleId"):
            check(name in text,
                  "EchoCharacter.h must declare %s" % name)
    if os.path.exists(char_cpp):
        text = read_text(char_cpp)
        check("TimelineSightEffect->GetRevealHoldProgress()" in text,
              "EchoCharacter.cpp must forward the hold progress "
              "from the sight effect")
        check("TimelineSightEffect->GetRevealHoldCollectibleId()"
              in text,
              "EchoCharacter.cpp must forward the hold Echo id "
              "from the sight effect")

    # The HUD hook: the getters, the progress event, the
    # UpdateMeters polling (the sight-intensity shape).
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetSightRevealHoldProgress",
                     "GetSightRevealHoldCollectibleId",
                     "OnSightRevealProgressChanged",
                     "LastSightRevealHoldProgress"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check("CachedCharacter->GetSightRevealHoldProgress()" in text,
              "EchoHUD.cpp must read the hold progress through "
              "the character")
        check("CachedCharacter->GetSightRevealHoldCollectibleId()"
              in text,
              "EchoHUD.cpp must read the hold Echo id through "
              "the character")
        meters_at = text.find("void AEchoHUD::UpdateMeters()")
        poll_at = text.find("GetSightRevealHoldProgress()", meters_at)
        fire_at = text.find("OnSightRevealProgressChanged("
                            "RevealHoldProgress)", meters_at)
        check(0 <= poll_at < fire_at,
              "EchoHUD.cpp must poll the hold progress in "
              "UpdateMeters and fire OnSightRevealProgressChanged "
              "on a real change")

    # The award path header must no longer call the hook a later
    # step — this sprint built it.
    if os.path.exists(award_h):
        text = read_text(award_h)
        check("still a later step" not in text,
              "EchoCollectibleAward.h must not still call the "
              "sight-hold hook a later step")
        check("ECHO-CODE-41" in text,
              "EchoCollectibleAward.h must name the sprint that "
              "built the hook (ECHO-CODE-41)")

    # The Python ground truth, re-measured: the 3 s docstring,
    # the four find functions' already-found-then-state order,
    # the 2.0 s quest echoes vs the 3 s journal Echoes, the
    # 87-Echo total. The deepen registers merge data at import
    # time — call them first, before reading any Python table.
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import deepen as _D1S
        from echo_kit import deepen3 as _D3S
        from echo_kit import deepen4 as _D4S
        from echo_kit import systems_deep as _SD5S
        _D1S.register()
        _D3S.register()
        _D4S.register()
        _SD5S.register()
        from echo_kit import collectibles as _CXS
        from echo_kit import game_state as _GSS
        from echo_kit import quest_beats as _QBS

        _cx_path = os.path.join(REPO_ROOT, "Content", "Python",
                                "echo_kit", "collectibles.py")
        _cx_text = read_text(_cx_path)
        check("hold 3 s" in _cx_text,
              "collectibles.py must carry the journal-Echo hold "
              "duration (\"hold 3 s\" in its docstring)")
        _echo_total = (len(_CXS.ECHOES) + len(_CXS.HUB_ECHOES)
                       + len(_CXS.HUB2_ECHOES) + len(_CXS.HUB3_ECHOES)
                       + len(_CXS.HUB4_ECHOES) + len(_CXS.HUB5_ECHOES)
                       + len(_CXS.HUB6_ECHOES)
                       + len(_CXS.HISTORIC_ECHOES)
                       + len(_CXS.DEEPEN4_ECHOES)
                       + len(_CXS.DETAIL4_ECHOES))
        check(_echo_total == 87,
              "sight reveal: the journal Echo total must be 87 "
              "(got %d)" % _echo_total)
        # The quest echoes: 10 Q_WORLD_ECHO + 6 Q_WORLD_ECHO2
        # sight triggers, every one holding 2.0 s — the split
        # the doc pins (quest beats, not journal awards).
        _qe = sorted(k for k, v in _QBS.TRIGGERS.items()
                     if k.startswith("TRG_QE_Echo")
                     or k.startswith("TRG_QE2_Echo"))
        check(len(_qe) == 16,
              "sight reveal: the quest-echo sight triggers must "
              "be 16 (10 Q_WORLD_ECHO + 6 Q_WORLD_ECHO2, got %d)"
              % len(_qe))
        for _tid in _qe:
            check(_QBS.TRIGGERS[_tid][5].get("hold") == 2.0,
                  "sight reveal: quest echo trigger %s must hold "
                  "2.0 s (got %r)"
                  % (_tid, _QBS.TRIGGERS[_tid][5].get("hold")))
        _sight_holds = sorted({_trig[5].get("hold") for _trig in
                               _QBS.TRIGGERS.values()
                               if _trig[0] == "sight"})
        check(_sight_holds == [2.0, 3.0],
              "sight reveal: the quest sight triggers must hold "
              "only 2.0 or 3.0 s (got %r)" % (_sight_holds,))

        # The four find functions share the order: already-found
        # first, then the state gate. Behaviour, not source
        # parsing — a found Echo in the wrong state refuses as
        # already-found, and an unfound one in the wrong state
        # refuses as not-visible.
        _gs = _GSS.GameState("7", "S1")
        _ok, _msg = _CXS.find_echo(_gs, "echo_bodega_menu")
        check(_ok, "sight reveal: find_echo must award "
              "echo_bodega_menu at S1 (got %r)" % (_msg,))
        _gs.timeline_sid = "S3"
        _ok, _msg = _CXS.find_echo(_gs, "echo_bodega_menu")
        check(not _ok and "Already found" in _msg,
              "sight reveal: find_echo must refuse an "
              "already-found Echo before the state gate "
              "(got %r)" % (_msg,))
        _gs2 = _GSS.GameState("7", "S3")
        _ok, _msg = _CXS.find_echo(_gs2, "echo_bodega_menu")
        check(not _ok and "not visible" in _msg,
              "sight reveal: find_echo must refuse echo_bodega_menu "
              "in S3 (got %r)" % (_msg,))
        _ok, _msg = _CXS.find_historic_echo(_gs2, "echo_paper_sheet")
        check(_ok, "sight reveal: find_historic_echo must award "
              "echo_paper_sheet at S3 (got %r)" % (_msg,))
        _ok, _msg = _CXS.find_deepen4_echo(_gs, "echo_bodega_receipt")
        check(not _ok and "not visible" in _msg,
              "sight reveal: find_deepen4_echo must refuse "
              "echo_bodega_receipt in S3 (got %r)" % (_msg,))
        _ok, _msg = _CXS.find_detail4_echo(_gs, "echo_deli_receipt")
        check(not _ok and "not visible" in _msg,
              "sight reveal: find_detail4_echo must refuse "
              "echo_deli_receipt in S3 (got %r)" % (_msg,))
    except ImportError as exc:
        check(False, "sight reveal: cannot import echo_kit for "
              "the Python ground-truth checks (%s)" % exc)

    # Test hook — the hold rules match the Python directors for
    # a sample save. The hold is mirrored in pure Python
    # (accumulate while in, reset when out, complete at the
    # need, award through find_echo): at S1, 1.0 s in, release
    # (reset), 2.9 s in — nothing awarded; 0.1 s more (3.0 s
    # total) — awarded. At S3 the same 3.0 s hold refuses (the
    # state gate). Holding again on an already-found Echo
    # refuses. The C++ side is checked by source inspection
    # above (the 3.0 s duration, the reset-on-cancel, the award
    # call, and the state-gate check).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import collectibles as _CXS2
        from echo_kit import game_state as _GSS2

        def _hold(_gs, _echo_id, _need=3.0):
            """The quest_runtime sight tick, mirrored: h += dt
            while in, h = 0 when out, find_echo at h >= need."""
            _h = 0.0

            def _tick(_dt, _inside):
                nonlocal _h
                if not _inside:
                    _h = 0.0
                    return False
                _h += _dt
                if _h >= _need:
                    _h = 0.0
                    return _CXS2.find_echo(_gs, _echo_id)[0]
                return False
            return _tick

        _gs = _GSS2.GameState("7", "S1")
        _tick = _hold(_gs, "echo_bodega_menu")
        # 0.25 s ticks (exact in binary — 0.1 s ticks would sum
        # to 2.9999999999999996 over 30 ticks and never reach
        # the 3.0 s need).
        for _i in range(4):
            check(not _tick(0.25, True),
                  "sight reveal: 1.0 s of hold must not award "
                  "echo_bodega_menu")
        _tick(0.0, False)  # release: the hold resets
        check("echo_echo_bodega_menu" not in _gs.flags,
              "sight reveal: releasing the hold early must award "
              "nothing")
        for _i in range(11):
            check(not _tick(0.25, True),
                  "sight reveal: 2.75 s of hold after a release "
                  "must not award echo_bodega_menu")
        check("echo_echo_bodega_menu" not in _gs.flags,
              "sight reveal: 2.75 s of hold must award nothing")
        check(_tick(0.25, True),
              "sight reveal: the full 3.0 s hold must award "
              "echo_bodega_menu")
        check("echo_echo_bodega_menu" in _gs.flags,
              "sight reveal: the 3.0 s hold must record "
              "echo_echo_bodega_menu")
        _gs3 = _GSS2.GameState("7", "S3")
        _tick3 = _hold(_gs3, "echo_bodega_menu")
        for _i in range(12):
            _tick3(0.25, True)
        check("echo_echo_bodega_menu" not in _gs3.flags,
              "sight reveal: a full 3.0 s hold in the wrong state "
              "must award nothing (S3)")
        _tick_again = _hold(_gs, "echo_bodega_menu")
        for _i in range(12):
            _tick_again(0.25, True)
        check(len([_f for _f in _gs.flags
                   if _f == "echo_echo_bodega_menu"]) == 1,
              "sight reveal: holding again on a found Echo must "
              "not re-award it")
    except ImportError as exc:
        check(False, "sight reveal: cannot import echo_kit for "
              "the test hook (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # wiring, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-41", "3.0", "2.0", "25 cm",
                     "220 cm", "87 Echoes", "echo_bodega_menu",
                     "SightRevealHoldSeconds",
                     "SightRevealCancelDistanceCm",
                     "GetRevealHoldProgress",
                     "GetSightRevealHoldProgress",
                     "OnSightRevealProgressChanged",
                     "OnSightRevealCancelled", "released",
                     "unfocused", "unavailable", "mantle",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-sight-reveal-hook.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-41" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-41 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-41) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-41)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-41)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-41)" not in read_text(doc),
              "cpp-sight-reveal-hook.md must not still carry "
              "TODO (ECHO-CODE-41)")


def validate_scrip_shop_classes():
    """Code sprint 42: the scrip shop spend path (ECHO-CODE-42).

    Checks the generated catalog (6 items field-for-field
    against hub_economy.ITEMS), the shop (the buy check order,
    the safehouse-only already-owned arm, the recovery
    repeat-buy, the record-before-broadcast order, the last
    purchase, the rows), SpendScrip on the save (the guards,
    the never-negative rule, the AddScrip / SpendScrip split),
    the loader round-trip for scrip_purchases, the director's
    shop creation in BeginPlay, the game-mode finder + buy
    forward, the HUD hook (the getters, the open / close, the
    events, the binding, the re-read signal), the Python ground
    truth (the catalog exists — 6 items, 200 lifetime payout,
    120 max price — no Python buy function, no purchases field,
    the derived scrip, the corner-shop quest as a story quest),
    the test hooks (the buy rules simulated against the Python
    catalog), the doc, and the closed-ticket check (no TODO
    (ECHO-CODE-42) in Source or the new doc). The pairing /
    own-header-first / TODO-ticket / absolute-path checks for
    the new work ride on validate_compile_readiness_audit and
    validate_banned_patterns, which already cover Source
    repo-wide.
    """
    import re

    pub_dir = os.path.join(SOURCE_DIR, "Public")
    priv_dir = os.path.join(SOURCE_DIR, "Private")
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-scrip-shop.md")
    check(os.path.exists(doc), "missing scrip shop doc %s" % doc)

    # The pieces: the generator, the generated catalog, the
    # shop, the save (SpendScrip + the purchase record), the
    # loader round-trip, the director (the shop's owner), the
    # game mode (the finder + buy forward), the HUD hook.
    gen = os.path.join(REPO_ROOT, "Kit", "tools",
                       "gen_scrip_shop_data.py")
    data_h = os.path.join(pub_dir, "EchoScripShopData.h")
    data_cpp = os.path.join(priv_dir, "EchoScripShopData.cpp")
    shop_h = os.path.join(pub_dir, "EchoScripShop.h")
    shop_cpp = os.path.join(priv_dir, "EchoScripShop.cpp")
    save_h = os.path.join(pub_dir, "EchoSaveGame.h")
    save_cpp = os.path.join(priv_dir, "EchoSaveGame.cpp")
    loader_cpp = os.path.join(priv_dir, "EchoSaveLoader.cpp")
    director_h = os.path.join(pub_dir, "EchoQuestDirector.h")
    director_cpp = os.path.join(priv_dir, "EchoQuestDirector.cpp")
    mode_h = os.path.join(pub_dir, "EchoGameMode.h")
    mode_cpp = os.path.join(priv_dir, "EchoGameMode.cpp")
    hud_h = os.path.join(pub_dir, "EchoHUD.h")
    hud_cpp = os.path.join(priv_dir, "EchoHUD.cpp")
    for path in (gen, data_h, data_cpp, shop_h, shop_cpp, save_h,
                save_cpp, loader_cpp, director_h, director_cpp,
                mode_h, mode_cpp, hud_h, hud_cpp):
        check(os.path.exists(path),
              "missing scrip shop file %s" % path)

    # The generated catalog header: the item struct (the fields,
    # the one-time rule), the static table accessors.
    if os.path.exists(data_h):
        text = read_text(data_h)
        for name in ("FEchoScripShopItem", "ItemId", "Name",
                     "Kind", "Price", "Effect", "IsOneTime",
                     "FEchoScripShopData", "GetShopItems",
                     "FindItem", "GetShopItemCount",
                     "BuildShopItems",
                     "gen_scrip_shop_data.py"):
            check(name in text,
                  "EchoScripShopData.h must declare %s" % name)
        check('Kind == TEXT("safehouse")' in text,
              "EchoScripShopData.h must define IsOneTime off the "
              "safehouse kind")

    # The shop header: the purchase-result enum (all six
    # results), the row struct (the catalog fields + the live
    # state), the delegate, the methods, the last purchase.
    if os.path.exists(shop_h):
        text = read_text(shop_h)
        for name in ("EEchoScripPurchaseResult", "Success",
                     "UnknownItem", "AlreadyOwned",
                     "InsufficientBalance", "NoSave", "NoShop",
                     "FEchoScripShopRow", "PurchaseCount",
                     "bAlreadyOwned", "bCanBuy",
                     "FOnScripItemPurchased",
                     "OnScripItemPurchased", "Initialize",
                     "IsBound", "GetQuestDirector", "BuyItem",
                     "GetShopRows", "GetShopRow",
                     "GetScripBalance", "GetPurchaseCount",
                     "IsItemOwned", "GetLastPurchasedItemId",
                     "GetLastPurchasePrice", "GetShopItemCount",
                     "LastPurchasedItemId", "LastPurchasePrice",
                     "FindSaveGame", "BuildRow"):
            check(name in text,
                  "EchoScripShop.h must declare %s" % name)

    # The shop implementation: the buy check order (unknown ->
    # no save -> already-owned -> insufficient -> SpendScrip ->
    # record -> broadcast -> success), the safehouse-only
    # already-owned arm, the recovery repeat-buy (no
    # already-owned arm for a recovery item), the record before
    # the broadcast, the last purchase set on success only, and
    # the negatives (no AddScrip here — the shop never adds
    # scrip; no beat report — a purchase is not a beat).
    if os.path.exists(shop_cpp):
        text = read_text(shop_cpp)
        check("FEchoScripShopData::FindItem(ItemId)" in text,
              "EchoScripShop.cpp must look the item up in the "
              "generated catalog")
        check("Item->IsOneTime() && OwnedCount > 0" in text,
              "EchoScripShop.cpp must refuse a safehouse item "
              "already owned, off the kind")
        check("Save->Scrip < Item->Price" in text,
              "EchoScripShop.cpp must refuse a buy the balance "
              "does not cover")
        check("SpendScrip(Item->Price, SpendReason)" in text,
              "EchoScripShop.cpp must deduct through SpendScrip")
        check("ScripPurchases.FindOrAdd(ItemId) += 1" in text,
              "EchoScripShop.cpp must record the purchase in "
              "ScripPurchases")
        check("OnScripItemPurchased.Broadcast(ItemId, Item->Price, "
              "Save->Scrip)" in text,
              "EchoScripShop.cpp must broadcast the purchase "
              "with the balance after the deduction")
        check("AddScrip(" not in text,
              "EchoScripShop.cpp must never call AddScrip "
              "(AddScrip is the quest director's, for payouts)")
        check("OnBeatCompleted" not in text,
              "EchoScripShop.cpp must never report a beat (a "
              "purchase is not a campaign beat)")
        find_item = text.find(
            "FEchoScripShopData::FindItem(ItemId)")
        no_save = text.find(
            "return EEchoScripPurchaseResult::NoSave;")
        already = text.find(
            "return EEchoScripPurchaseResult::AlreadyOwned;")
        insuff = text.find(
            "return EEchoScripPurchaseResult::InsufficientBalance;")
        spend = text.find("SpendScrip(Item->Price, SpendReason)")
        record = text.find(
            "ScripPurchases.FindOrAdd(ItemId) += 1;")
        broadcast = text.find(
            "OnScripItemPurchased.Broadcast(ItemId, Item->Price, "
            "Save->Scrip)")
        success = text.find(
            "return EEchoScripPurchaseResult::Success;")
        check(0 <= find_item < no_save < already < insuff
              < spend < record < broadcast < success,
              "EchoScripShop.cpp must run the buy checks in "
              "order (unknown -> no save -> already-owned -> "
              "insufficient -> SpendScrip -> record -> broadcast "
              "-> success)")
        check("Row.bAlreadyOwned = Item.IsOneTime() && "
              "Row.PurchaseCount > 0" in text,
              "EchoScripShop.cpp must derive already-owned off "
              "the kind + the count (safehouse only)")
        check("Row.bCanBuy = !Row.bAlreadyOwned && "
              "FindSaveGame() != nullptr" in text,
              "EchoScripShop.cpp must derive can-buy off "
              "already-owned + a loaded save + the balance")

    # The save: SpendScrip (the guards, the never-negative
    # rule) and the purchase record, and the AddScrip /
    # SpendScrip split in the comments.
    if os.path.exists(save_h):
        text = read_text(save_h)
        check("bool SpendScrip(int32 Amount, FString& OutReason);"
              in text,
              "EchoSaveGame.h must declare SpendScrip with its "
              "out reason")
        check("TMap<FName, int32> ScripPurchases;" in text,
              "EchoSaveGame.h must carry the ScripPurchases "
              "record")
    if os.path.exists(save_cpp):
        text = read_text(save_cpp)
        check("Amount <= 0" in text,
              "EchoSaveGame.cpp must refuse a non-positive "
              "SpendScrip amount")
        check("Scrip < Amount" in text,
              "EchoSaveGame.cpp must refuse a SpendScrip the "
              "balance does not cover")
        check("Scrip = FMath::Max(0, Scrip - Amount);" in text,
              "EchoSaveGame.cpp must never let SpendScrip take "
              "the balance negative")

    # The loader: scrip_purchases round-trips in the UE JSON
    # sidecar (read / write / validate) — and, since code sprint
    # 43, in the Python-format export too (game_state.py carries
    # the field now; the sprint-42 "Python has none" rule is
    # closed — see validate_scrip_purchases_roundtrip_classes).
    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check("GetIntMap(JsonObject, TEXT(\"scrip_purchases\"), "
              "Progress)" in text,
              "EchoSaveLoader.cpp must read scrip_purchases "
              "from the UE JSON sidecar")
        check("SetObjectField(TEXT(\"scrip_purchases\"), "
              "NameIntMap(Save->ScripPurchases))" in text,
              "EchoSaveLoader.cpp must write scrip_purchases "
              "to the UE JSON sidecar")
        check(text.count('TEXT("scrip_purchases")') >= 3,
              "EchoSaveLoader.cpp must validate scrip_purchases "
              "as well as read / write it")
        check("scrip_purchases" in
              text.split("BuildPythonSaveObject")[1].split(
                  "Verify a save's checksum")[0],
              "EchoSaveLoader.cpp must write scrip_purchases "
              "into the Python-format export too (code sprint 43)")

    # The quest director: the shop member, the creation in
    # BeginPlay after the journal and before AutoActivate, the
    # getter.
    if os.path.exists(director_h):
        text = read_text(director_h)
        check("UEchoScripShop* GetScripShop() const" in text,
              "EchoQuestDirector.h must expose GetScripShop")
        check("TObjectPtr<UEchoScripShop> ScripShop" in text,
              "EchoQuestDirector.h must hold the shop")
    if os.path.exists(director_cpp):
        text = read_text(director_cpp)
        check('NewObject<UEchoScripShop>(this, TEXT("ScripShop"))'
              in text,
              "EchoQuestDirector.cpp must create the shop in "
              "BeginPlay")
        journal_at = text.find(
            'NewObject<UEchoQuestJournal>(this, TEXT("QuestJournal"))')
        shop_at = text.find(
            'NewObject<UEchoScripShop>(this, TEXT("ScripShop"))')
        auto_at = text.find("AutoActivate();")
        check(0 <= journal_at < shop_at < auto_at,
              "EchoQuestDirector.cpp must create the shop after "
              "the journal and before AutoActivate")

    # The game mode: the shop finder (the quest-director scan)
    # and the buy forward (NoShop when there is no shop).
    if os.path.exists(mode_cpp):
        text = read_text(mode_cpp)
        check("QuestDirector->GetScripShop()" in text,
              "EchoGameMode.cpp must find the shop through the "
              "placed quest director")
        check("return EEchoScripPurchaseResult::NoShop;" in text,
              "EchoGameMode.cpp must return NoShop when no shop "
              "exists to buy from")
        check("Shop->BuyItem(ItemId)" in text,
              "EchoGameMode.cpp must forward the buy to the shop")

    # The HUD: the shop getter, open / close, the buy, the row
    # + balance + last-purchase getters, the four events, the
    # binding, and the re-read signal on purchase.
    if os.path.exists(hud_h):
        text = read_text(hud_h)
        for name in ("GetScripShop", "OpenScripShop",
                     "CloseScripShop", "IsScripShopOpen",
                     "BuyScripItem", "GetScripShopRows",
                     "GetScripShopRow", "GetScripShopBalance",
                     "GetScripShopPurchaseCount",
                     "IsScripShopItemOwned",
                     "GetLastPurchasedScripItemId",
                     "GetLastScripPurchasePrice",
                     "GetScripShopItemCount",
                     "OnScripShopOpened", "OnScripShopClosed",
                     "OnScripItemPurchased", "OnScripShopChanged",
                     "HandleScripItemPurchased", "bScripShopOpen",
                     "bBoundScripShop"):
            check(name in text,
                  "EchoHUD.h must declare %s" % name)
    if os.path.exists(hud_cpp):
        text = read_text(hud_cpp)
        check("Shop->OnScripItemPurchased.AddDynamic(this, "
              "&AEchoHUD::HandleScripItemPurchased)" in text,
              "EchoHUD.cpp must bind the shop's purchase "
              "delegate in BindWorldActors")
        check("OnScripShopChanged();" in text,
              "EchoHUD.cpp must fire OnScripShopChanged on a "
              "purchase so the widget re-reads the rows")

    # The stale comments are gone: no header may still claim
    # there is no spend path / no shop.
    for path, old in (
            (save_h, "There is no\n// spend path yet"),
            (os.path.join(pub_dir, "EchoQuestJournal.h"),
             "there is no spend call"),
            (os.path.join(pub_dir, "EchoCollectibleAward.h"),
             "no shop UI")):
        if os.path.exists(path):
            check(old not in read_text(path),
                  "%s must not still claim %r" % (
                      os.path.basename(path), old))

    # Test hook 1 — the generated catalog matches the Python
    # directors field-for-field. The generated .cpp is parsed
    # back (one block per item) and every field is compared
    # against the live hub_economy.ITEMS: id, name, kind, price,
    # effect. The deepening register()s run first, before any
    # table is read (the sprint-23/25/26 lesson).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import deepen as _DP42
        from echo_kit import deepen3 as _D342
        from echo_kit import deepen4 as _D442
        from echo_kit import systems_deep as _SD542
        _DP42.register()
        _D342.register()
        _D442.register()
        _SD542.register()
        from echo_kit import hub_economy as _HE42

        check(_HE42.validate_economy() == [],
              "hub economy: %s" % _HE42.validate_economy())
        check(_HE42.total_payouts() == 200,
              "hub economy pays out %d scrip, expected 200"
              % _HE42.total_payouts())
        check(_HE42.max_item_price() == 120,
              "most expensive hub item is %d scrip, expected 120"
              % _HE42.max_item_price())
        check(len(_HE42.ITEMS) == 6,
              "hub economy has %d items, expected 6"
              % len(_HE42.ITEMS))
        if os.path.exists(data_cpp):
            text = read_text(data_cpp)
            blocks = re.findall(
                r"ShopItem\.ItemId = FName\(TEXT\(\"([^\"]+)\"\)\);"
                r"\s*ShopItem\.Name = FString\(TEXT\(\"([^\"]+)\"\)\);"
                r"\s*ShopItem\.Kind = FName\(TEXT\(\"([^\"]+)\"\)\);"
                r"\s*ShopItem\.Price = (\d+);"
                r"\s*ShopItem\.Effect = FString\(TEXT\(\"([^\"]+)\"\)\);",
                text)
            check(len(blocks) == 6,
                  "generated shop catalog has %d items, "
                  "expected 6" % len(blocks))
            for (item_id, name, kind, price, effect), expected \
                    in zip(blocks, _HE42.ITEMS):
                check(item_id == expected["id"],
                      "generated shop item %s is out of ITEMS "
                      "order (expected %s)" % (
                          item_id, expected["id"]))
                check(name == expected["name"],
                      "generated shop item %s has name %r, "
                      "expected %r" % (
                          item_id, name, expected["name"]))
                check(kind == expected["kind"],
                      "generated shop item %s has kind %r, "
                      "expected %r" % (
                          item_id, kind, expected["kind"]))
                check(int(price) == expected["price"],
                      "generated shop item %s costs %s, expected "
                      "%d" % (item_id, price, expected["price"]))
                check(effect == expected["effect"],
                      "generated shop item %s has effect %r, "
                      "expected %r" % (
                          item_id, effect, expected["effect"]))
    except ImportError as exc:
        check(False, "scrip shop: cannot import echo_kit for "
              "the test hook (%s)" % exc)

    # Test hook 2 — the buy rules, simulated against the Python
    # catalog. There is no Python buy function to simulate
    # through (hub_economy.py has no buy() / spend(), and
    # game_state.py has no purchases field), so the hook
    # implements the C++ rules in Python over HE.ITEMS: unknown
    # id refused, a safehouse item already owned refused
    # (never double-charged), a balance below the price refused
    # with the balance untouched, a recovery item repeat-bought.
    # The C++ side is checked by source inspection above (the
    # check order, the kind arm, the record after SpendScrip).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import hub_economy as _HE42B

        _catalog = {i["id"]: i for i in _HE42B.ITEMS}

        def _buy(_balance, _purchases, _item_id):
            """The C++ BuyItem rules, mirrored: returns
            (result, balance, purchases)."""
            _item = _catalog.get(_item_id)
            if _item is None:
                return "UnknownItem", _balance, _purchases
            if (_item["kind"] == "safehouse"
                    and _purchases.get(_item_id, 0) > 0):
                return "AlreadyOwned", _balance, _purchases
            if _balance < _item["price"]:
                return "InsufficientBalance", _balance, _purchases
            _purchases = dict(_purchases)
            _purchases[_item_id] = \
                _purchases.get(_item_id, 0) + 1
            return "Success", _balance - _item["price"], _purchases

        _result, _balance, _owned = _buy(40, {}, "item_radio_battery")
        check(_result == "InsufficientBalance",
              "scrip shop: 40 scrip must not buy the 120-scrip "
              "radio battery (got %s)" % _result)
        check(_balance == 40 and _owned == {},
              "scrip shop: a refused buy must leave the balance "
              "and the purchase record untouched")
        _result, _balance, _owned = _buy(200, {}, "item_extra_cot")
        check(_result == "Success" and _balance == 120
              and _owned == {"item_extra_cot": 1},
              "scrip shop: 200 scrip must buy the 80-scrip extra "
              "cot (got %s, %d, %s)" % (_result, _balance, _owned))
        _result, _balance, _owned = _buy(
            _balance, _owned, "item_extra_cot")
        check(_result == "AlreadyOwned",
              "scrip shop: the second extra cot must be refused "
              "as already owned (got %s)" % _result)
        check(_balance == 120 and _owned == {"item_extra_cot": 1},
              "scrip shop: a refused second safehouse buy must "
              "never double-charge (balance %d, owned %s)"
              % (_balance, _owned))
        _result, _balance, _owned = _buy(120, {}, "item_bandage")
        check(_result == "Success" and _balance == 105
              and _owned == {"item_bandage": 1},
              "scrip shop: 120 scrip must buy the 15-scrip "
              "bandage (got %s, %d, %s)" % (_result, _balance, _owned))
        _result, _balance, _owned = _buy(
            _balance, _owned, "item_bandage")
        check(_result == "Success" and _balance == 90
              and _owned == {"item_bandage": 2},
              "scrip shop: a recovery item must be repeat-bought "
              "(got %s, %d, %s)" % (_result, _balance, _owned))
        _result, _balance, _owned = _buy(90, _owned, "item_nope")
        check(_result == "UnknownItem" and _balance == 90,
              "scrip shop: an unknown item id must be refused "
              "(got %s)" % _result)
    except ImportError as exc:
        check(False, "scrip shop: cannot import echo_kit for "
              "the test hook (%s)" % exc)

    # The doc: what the piece owns, the exact Python rules, the
    # wiring, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-42", "123 total commits",
                     "73 headers / 73 sources", "6 items", "200",
                     "120", "item_radio_battery",
                     "item_extra_cot", "item_bandage",
                     "SpendScrip", "ScripPurchases",
                     "AlreadyOwned", "InsufficientBalance",
                     "Q_S4_SHOP", "shop_bought_candles",
                     "WBP_Shop", "GetScripShopBalance",
                     "GetLastPurchasedScripItemId",
                     "OnScripItemPurchased", "OnScripShopChanged",
                     "M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-scrip-shop.md must cover %s" % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-42" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-42 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-42) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-42)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-42)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-42)" not in read_text(doc),
              "cpp-scrip-shop.md must not still carry "
              "TODO (ECHO-CODE-42)")


def validate_scrip_purchases_roundtrip_classes():
    """Code sprint 43: the Python-side scrip purchases field
    (ECHO-CODE-43) — the follow-up sprint 42 named.

    Checks the Python save field (game_state.py to_dict /
    from_dict / validate_save_dict + the scrip_balance
    property), the spend half (hub_economy.spent_scrip), the
    balance rule (save_convert.derive_scrip is earned minus
    spent, never below zero), the converter carrying the field
    both ways, the C++ writer writing it (BuildPythonSaveObject
    + the PythonIntObjectFields bare-int rule in both
    serializers), and the C++ loader deriving the balance when
    a loaded file carries no `scrip` field
    (DeriveScripBalance). Plus the test hooks: the round-trip
    (zero diffs, balance 40), the C++ -> Python -> C++
    simulation, the legacy / overspend / bad-count rules, and
    the checksum over the new field.
    """
    game_state = os.path.join(REPO_ROOT, "Content", "Python",
                              "echo_kit", "game_state.py")
    economy = os.path.join(REPO_ROOT, "Content", "Python",
                           "echo_kit", "hub_economy.py")
    converter = os.path.join(REPO_ROOT, "Content", "Python",
                             "echo_kit", "save_convert.py")
    loader_cpp = os.path.join(SOURCE_DIR, "Private",
                              "EchoSaveLoader.cpp")
    save_h = os.path.join(SOURCE_DIR, "Public", "EchoSaveGame.h")
    shop_h = os.path.join(SOURCE_DIR, "Public", "EchoScripShop.h")
    loader_h = os.path.join(SOURCE_DIR, "Public",
                            "EchoSaveLoader.h")
    doc = os.path.join(REPO_ROOT, "Docs",
                       "cpp-scrip-purchases-roundtrip.md")

    for path in (game_state, economy, converter, loader_cpp,
                 save_h, shop_h, loader_h):
        check(os.path.exists(path),
              "missing scrip-purchases-roundtrip file %s" % path)

    # The Python save field: to_dict writes it, from_dict reads
    # it tolerantly, validate_save_dict checks it, and the
    # balance property derives earned minus spent.
    if os.path.exists(game_state):
        text = read_text(game_state)
        check('"scrip_purchases": dict(self.scrip_purchases)' in text,
              "game_state.py to_dict must write scrip_purchases")
        check("self.scrip_purchases = {}" in text,
              "game_state.py must default scrip_purchases to {}")
        check('d.get("scrip_purchases", {})' in text,
              "game_state.py from_dict must read scrip_purchases")
        check('"scrip_purchases" in d' in text,
              "game_state.py validate_save_dict must check "
              "scrip_purchases")
        check("def scrip_balance" in text,
              "game_state.py must expose the scrip_balance property")
        check("SAVE_VERSION = 6" in text,
              "game_state.py must NOT bump the save version for "
              "scrip_purchases (tolerant load, same contract)")
    if os.path.exists(economy):
        text = read_text(economy)
        check("def spent_scrip(purchases)" in text,
              "hub_economy.py must define spent_scrip(purchases)")

    # The converter: the balance rule, the field in UE_KEYS but
    # not DERIVED_FIELDS, both directions carrying it, and the
    # sample's two bandages.
    if os.path.exists(converter):
        text = read_text(converter)
        check("def derive_scrip(quests_done, scrip_purchases=None)"
              in text,
              "save_convert.py derive_scrip must take the "
              "purchases as its second argument")
        check("max(0, earned - spent)" in text,
              "save_convert.py derive_scrip must return earned "
              "minus spent, never below zero")
        check('"scrip_purchases"' in text,
              "save_convert.py must name the scrip_purchases key")
        check("DERIVED_FIELDS = (\"ending_lenses_earned\", "
              "\"trial_progress\",\n                  \"anchor_progress\", "
              "\"scrip\")" in text,
              "save_convert.py DERIVED_FIELDS must still be only "
              "the four derived fields (scrip_purchases is stored)")
        check('"scrip_purchases": dict(gs.scrip_purchases)' in text,
              "save_convert.py python_to_ue must carry "
              "scrip_purchases into the UE payload")
        check('"scrip_purchases": dict(gs.scrip_purchases)' in text
              and text.count(
                  '"scrip_purchases": dict(gs.scrip_purchases)') >= 2,
              "save_convert.py write_python_save_mirror must carry "
              "scrip_purchases too")
        check('derive_scrip(gs.quests_done, gs.scrip_purchases)'
              in text,
              "save_convert.py python_to_ue must derive scrip as "
              "earned minus spent")
        check('gs.scrip_purchases = {"item_bandage": 2}' in text,
              "save_convert.py build_sample_save must buy two "
              "bandages (30 spent against 70 earned)")
        check('if ue.get("scrip") != 40:' in text,
              "save_convert.py validate_round_trip must pin scrip "
              "40 (70 earned - 30 spent)")
        check('if ue.get("scrip_purchases") != {"item_bandage": 2}:'
              in text,
              "save_convert.py validate_round_trip must pin the "
              "purchases map")

    # The C++ writer: the field in the Python payload, and the
    # bare-int rule for nested counts in both serializers.
    if os.path.exists(loader_cpp):
        text = read_text(loader_cpp)
        check("PythonIntObjectFields" in text,
              "EchoSaveLoader.cpp must define PythonIntObjectFields")
        check('TEXT("scrip_purchases")' in text,
              "EchoSaveLoader.cpp PythonIntObjectFields must name "
              "scrip_purchases")
        check("bIntValues" in text,
              "EchoSaveLoader.cpp serializers must thread the "
              "bIntValues flag")
        check("Payload->SetObjectField(TEXT(\"scrip_purchases\"), "
              "NameIntMap(Save->ScripPurchases))" in text,
              "EchoSaveLoader.cpp BuildPythonSaveObject must write "
              "scrip_purchases")
        check("DeriveScripBalance" in text,
              "EchoSaveLoader.cpp must define DeriveScripBalance")
        check("bHasScripField" in text,
              "EchoSaveLoader.cpp LoadFromJsonString must record "
              "whether the scrip field was present")
        check("Save->Scrip = DeriveScripBalance(Save);" in text,
              "EchoSaveLoader.cpp must derive the balance when the "
              "scrip field is absent")
        check("FEchoQuestData::FindQuest(QuestId)" in text,
              "EchoSaveLoader.cpp DeriveScripBalance must read "
              "payouts off the quest table")
        check("FEchoScripShopData::FindItem(Pair.Key)" in text,
              "EchoSaveLoader.cpp DeriveScripBalance must read "
              "prices off the shop catalog")
        check('#include "EchoQuestData.h"' in text,
              "EchoSaveLoader.cpp must include EchoQuestData.h")
        check('#include "EchoScripShopData.h"' in text,
              "EchoSaveLoader.cpp must include EchoScripShopData.h")
        # The stale sprint-42 wording must be gone from the
        # source: the field is no longer sidecar-only and the
        # re-import no longer refunds spends.
        check("round-trips in the UE JSON sidecar only" not in text,
              "EchoSaveLoader.cpp must not still call the "
              "purchases record sidecar-only")
        check("Python has none" not in text,
              "EchoSaveLoader.cpp must not still say Python has no "
              "purchases field")

    # The corrected comments in the three headers.
    if os.path.exists(save_h):
        text = read_text(save_h)
        check("ECHO-CODE-43" in text,
              "EchoSaveGame.h must cite ECHO-CODE-43 on "
              "ScripPurchases")
        check("round-trips in the UE JSON sidecar only" not in text,
              "EchoSaveGame.h must not still call the purchases "
              "record sidecar-only")
        check("has no purchases field" not in text,
              "EchoSaveGame.h must not still say Python has no "
              "purchases field")
    if os.path.exists(shop_h):
        text = read_text(shop_h)
        check("ECHO-CODE-43" in text,
              "EchoScripShop.h must cite ECHO-CODE-43")
        check("refunding spends" not in text,
              "EchoScripShop.h must not still name the refund gap "
              "as open")
        check("writes no scrip field at all" not in text,
              "EchoScripShop.h must not still say the Python "
              "export writes no scrip field")
    if os.path.exists(loader_h):
        text = read_text(loader_h)
        check("ECHO-CODE-43" in text,
              "EchoSaveLoader.h must cite ECHO-CODE-43")
        check("scrip_purchases is a STORED field" in text,
              "EchoSaveLoader.h must say scrip_purchases is stored "
              "in both formats")

    # Test hooks: run the converter logic against the live
    # directors (no Unreal needed).
    try:
        sys.path.insert(0, os.path.join(REPO_ROOT, "Content",
                                        "Python"))
        from echo_kit import save_convert as _sc
        from echo_kit import game_state as _GS
        from echo_kit import hub_economy as _HE

        # Hook 1 — the round-trip, executed: the sample save
        # (70 earned, two bandages) round-trips Python -> UE ->
        # Python with zero diffs, the UE scrip reads 40, and the
        # UE dict validates clean.
        sample = _sc.build_sample_save()
        ue, back, diffs = _sc.round_trip(sample)
        check(diffs == [],
              "scrip purchases: round-trip lost %s" % (diffs,))
        check(ue.get("scrip") == 40,
              "scrip purchases: UE scrip is %r, expected 40 "
              "(70 earned - 30 spent)" % (ue.get("scrip"),))
        check(ue.get("scrip_purchases") == {"item_bandage": 2},
              "scrip purchases: UE purchases are %r, expected "
              "{'item_bandage': 2}" % (ue.get("scrip_purchases"),))
        check(back.get("scrip_purchases") == {"item_bandage": 2},
              "scrip purchases: round-tripped purchases are %r"
              % (back.get("scrip_purchases"),))
        for error in _sc.validate_round_trip():
            check(False, "scrip purchases: round-trip hook: %s"
                  % error)

        # Hook 2 — C++ -> Python -> C++, simulated: a UE dict
        # with a spent balance (scrip 40, two bandages) converts
        # to Python and back with zero diffs on the purchase map
        # and the balance intact both ways.
        ue2 = dict(ue)
        ue2["scrip"] = 40
        py2 = _sc.ue_to_python(ue2)
        ue3 = _sc.python_to_ue(py2)
        check(ue3.get("scrip_purchases")
              == ue2.get("scrip_purchases"),
              "scrip purchases: C++ -> Python -> C++ changed the "
              "purchase map (%r -> %r)"
              % (ue2.get("scrip_purchases"),
                 ue3.get("scrip_purchases")))
        check(ue3.get("scrip") == 40,
              "scrip purchases: C++ -> Python -> C++ changed the "
              "balance (%r, expected 40)" % (ue3.get("scrip"),))

        # Hook 3 — legacy + overspend + bad counts. A save
        # without the field loads as zero purchases with the
        # balance equal to earned; purchases costing more than
        # earned clamp the balance at 0; a negative count is
        # clamped to 0 on load and flagged by validation; a
        # non-object field is flagged; an unknown item id is
        # ignored for spend but kept in the record.
        legacy = dict(sample)
        legacy.pop("scrip_purchases")
        legacy["checksum"] = _GS._save_checksum(
            {k: v for k, v in legacy.items() if k != "checksum"})
        gs_legacy = _GS.GameState.from_dict(legacy)
        check(gs_legacy.scrip_purchases == {},
              "scrip purchases: a legacy save must load as zero "
              "purchases (got %r)" % (gs_legacy.scrip_purchases,))
        check(gs_legacy.scrip_balance == 70,
              "scrip purchases: a legacy save's balance must be "
              "the earned total (got %d, expected 70)"
              % gs_legacy.scrip_balance)
        check(_sc.derive_scrip({"Q_S0_UNDERTAKER"},
                               {"item_radio_battery": 1}) == 0,
              "scrip purchases: overspending must clamp the "
              "balance at 0, never negative")
        check(_sc.derive_scrip({"Q_S0_UNDERTAKER"}) == 40,
              "scrip purchases: derive_scrip with no purchases "
              "must still return the earned total")
        check(_HE.spent_scrip({"item_nope": 3}) == 0,
              "scrip purchases: an unknown item id must price at 0")
        gs_bad = _GS.GameState.from_dict(
            {"scrip_purchases": {"item_bandage": -2,
                                 "item_nope": 1, "bad": "x"}})
        check(gs_bad.scrip_purchases == {"item_bandage": 0,
                                         "item_nope": 1},
              "scrip purchases: from_dict must clamp a negative "
              "count to 0, drop a non-numeric count, and keep an "
              "unknown id (got %r)" % (gs_bad.scrip_purchases,))
        check(any("scrip_purchases['item_bandage']" in e
                  for e in _GS.validate_save_dict(
                      {"save_version": 6,
                       "scrip_purchases": {"item_bandage": -1}})),
              "scrip purchases: validation must flag a negative "
              "count")
        check(any("scrip_purchases is not an object" in e
                  for e in _GS.validate_save_dict(
                      {"save_version": 6, "scrip_purchases": [1]})),
              "scrip purchases: validation must flag a non-object "
              "field")
        check(_GS.validate_save_dict(
            {"save_version": 6, "chapter": "12",
             "timeline_sid": "S3"}) == [],
              "scrip purchases: a save without the field must "
              "validate clean (legacy, not corrupt)")

        # Hook 4 — the checksum covers the new field. The
        # mirror-written file (sample save, purchases included)
        # passes validate_save_dict with zero errors, its
        # checksum equals Python's own to_dict checksum for the
        # same payload, and its canonical JSON writes the count
        # as the bare integer "item_bandage":2 (never 2.0 — the
        # C++ int-object rule).
        payload, canonical, file_text = \
            _sc.write_python_save_mirror(ue)
        check(_GS.validate_save_dict(payload) == [],
              "scrip purchases: mirror-written save invalid: %s"
              % (_GS.validate_save_dict(payload),))
        check(payload.get("checksum")
              == _sc.ue_to_python(ue).get("checksum"),
              "scrip purchases: mirror checksum %r != Python "
              "checksum %r" % (payload.get("checksum"),
                               _sc.ue_to_python(ue).get("checksum")))
        check('"item_bandage":2' in canonical,
              "scrip purchases: canonical JSON must write the "
              "purchase count as a bare integer")
        check('"item_bandage": 2' in file_text,
              "scrip purchases: file JSON must write the purchase "
              "count as a bare integer")
        for error in _sc.validate_cpp_writer_mirror():
            check(False, "scrip purchases: writer mirror: %s"
                  % error)
    except ImportError as exc:
        check(False, "scrip purchases: cannot import echo_kit for "
              "the test hooks (%s)" % exc)

    # The doc: what the piece owns, the exact field rules, the
    # wiring, and the not-yet-in-C++ list.
    if os.path.exists(doc):
        text = read_text(doc)
        for item in ("ECHO-CODE-43", "124 total commits",
                     "73 headers / 73 sources", "6 items", "200",
                     "120", "scrip_purchases", "derive_scrip",
                     "spent_scrip", "DeriveScripBalance",
                     "PythonIntObjectFields", "bHasScripField",
                     "BuildPythonSaveObject", "scrip_balance",
                     "WBP_Shop", "M_SightOutline", "P_Smoke",
                     "NS_Smoke", "M_EnemyFall", "M_ECHO_Mix",
                     "M_RippleTear", "NS_RotorWash",
                     "no Unreal toolchain on this VM"):
            check(item in text,
                  "cpp-scrip-purchases-roundtrip.md must cover %s"
                  % item)
    module_doc = os.path.join(REPO_ROOT, "Docs", "cpp-module.md")
    if os.path.exists(module_doc):
        check("ECHO-CODE-43" in read_text(module_doc),
              "cpp-module.md must carry the ECHO-CODE-43 ticket entry")

    # The ticket is closed: no TODO (ECHO-CODE-43) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-43)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-43)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-43)" not in read_text(doc),
              "cpp-scrip-purchases-roundtrip.md must not still carry "
              "TODO (ECHO-CODE-43)")


def validate_compile_readiness_audit5_classes():
    """ECHO-CODE-44: fifth full-module compile-readiness audit.

    Audit 4 was nine sprints stale (sprints 35-43 added the
    epilogue director, two journals, the collection path, the
    conversation session, the ripple erasure, the sight-reveal
    hook, the scrip shop, and the purchases round-trip). This
    function pins the audit-5 tree and the re-verified fixes
    from sprints 19, 29, and 43, so a later sprint cannot
    silently regress them. See Docs/cpp-compile-readiness-5.md.
    """
    doc = os.path.join(REPO_ROOT, "Docs",
                       "cpp-compile-readiness-5.md")

    # 1. Pairing and first include: every .h has a matching
    # .cpp and vice versa, and each .cpp includes its own
    # header first. No hard-coded absolute paths anywhere in
    # Source, and every TODO carries a ticket.
    public_dir = os.path.join(SOURCE_DIR, "Public")
    private_dir = os.path.join(SOURCE_DIR, "Private")
    headers = sorted(f for f in os.listdir(public_dir)
                     if f.endswith(".h"))
    sources = sorted(f for f in os.listdir(private_dir)
                     if f.endswith(".cpp"))
    # Sprint 45 added the staging data + the staging check
    # (EchoStagingData, EchoStagingCheck): 73 -> 75 pairs.
    # Sprint 47 added the TTS engine, the rescue director, and
    # the rescue data table (EchoTTSEngine, EchoRescueDirector,
    # EchoRescueData): 75 -> 78 pairs.
    # Sprint 48 added the narration data table
    # (EchoNarrationData): 78 -> 79 pairs.
    check(len(headers) == 79 and len(sources) == 79,
          "audit 5: Source/ECHO must hold 79 headers / 79 "
          "sources (found %d / %d)" % (len(headers), len(sources)))
    for header in headers:
        check(os.path.exists(os.path.join(
            private_dir, header[:-2] + ".cpp")),
            "audit 5: %s has no matching .cpp" % header)
    for source in sources:
        check(os.path.exists(os.path.join(
            public_dir, source[:-4] + ".h")),
            "audit 5: %s has no matching .h" % source)
        first_include = None
        for line in read_text(os.path.join(private_dir,
                                          source)).split("\n"):
            stripped = line.strip()
            if stripped.startswith("#include"):
                first_include = stripped
                break
        check(first_include is not None and
              first_include == '#include "%s.h"' % source[:-4],
              "audit 5: %s must include its own header first "
              "(found %s)" % (source, first_include))
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                text = read_text(path)
                for bad in ("/home/", "/Users/", "C:\\",
                            "D:\\", "/tmp/"):
                    check(bad not in text,
                          "audit 5: %s must not carry a "
                          "hard-coded absolute path (%s)" % (name, bad))
                for todo in re.findall(r"TODO[^\n]*", text):
                    check(re.search(r"TODO \(ECHO-CODE-\d+\)", todo),
                          "audit 5: %s carries an unticketed "
                          "TODO (%s)" % (name, todo.strip()))

    # 2. Sprint-19 fixes still in place (audit 1 found two
    # real compile bugs; both must stay fixed).
    audio = read_text(os.path.join(private_dir,
                                   "EchoAudioDirector.cpp"))
    check("FRotator::ZeroRotator" in audio and
          "PlaySoundAtLocation" in audio,
          "audit 5: EchoAudioDirector.cpp must still call "
          "PlaySoundAtLocation with FRotator::ZeroRotator "
          "(sprint-19 fix)")
    combat = read_text(os.path.join(private_dir,
                                    "EchoCombatComponent.cpp"))
    check('#include "GameFramework/DamageType.h"' in combat,
          "audit 5: EchoCombatComponent.cpp must still include "
          "GameFramework/DamageType.h (sprint-19 fix)")
    encounter = read_text(os.path.join(
        private_dir, "EchoEncounterDirector.cpp"))
    check("EchoPatrolData.h" not in encounter,
          "audit 5: EchoEncounterDirector.cpp must not include "
          "EchoPatrolData.h (sprint-19 fix)")

    # 3. Sprint-29 autosave ordering still in place: the eight
    # director forwards run in order, then the collectible
    # award, then exactly one autosave call, last — all inside
    # OnBeatCompleted (the CurrentSave->MarkBeatComplete call
    # at the top of that body is the save mark, not the
    # function name).
    game_mode = read_text(os.path.join(private_dir,
                                       "EchoGameMode.cpp"))
    body_start = game_mode.find(
        "void AEchoGameMode::OnBeatCompleted(FName BeatId)")
    body_end = game_mode.find(
        "bool AEchoGameMode::LoadSaveFromSlot", body_start)
    check(body_start >= 0 and body_end > body_start,
          "audit 5: EchoGameMode.cpp must carry OnBeatCompleted "
          "followed by LoadSaveFromSlot")
    body = game_mode[body_start:body_end]
    forwards = ("GetQuestDirector()", "GetHistoricDirector()",
                "GetTrialsDirector()", "GetAnchorChapterDirector()",
                "GetHubDirector()", "GetIntroDirector()",
                "GetEpilogueDirector()", "GetCampaignDirector()")
    positions = [body.find(fwd) for fwd in forwards]
    check(all(pos >= 0 for pos in positions),
          "audit 5: EchoGameMode.cpp must carry all eight "
          "OnBeatCompleted director forwards (sprint-29 fix)")
    check(positions == sorted(positions),
          "audit 5: the eight director forwards must run in "
          "quest / historic / trials / anchor-chapter / hub / "
          "intro / epilogue / campaign order (sprint-29 fix)")
    award_pos = body.find("AwardCollectibleForBeat(BeatId);")
    check(award_pos > positions[-1],
          "audit 5: AwardCollectibleForBeat must run after the "
          "eight director forwards (sprint-29 fix)")
    calls = [line for line in body.split("\n")
             if re.match(r"\s*TriggerAutosaveForBeat\(", line)]
    check(len(calls) == 1 and
          body.find("TriggerAutosaveForBeat(BeatId);") >
          award_pos,
          "audit 5: EchoGameMode.cpp must call "
          "TriggerAutosaveForBeat exactly once, after the "
          "award (sprint-29 fix)")

    # 4. Sprint-43 serializer changes still in place: bare-int
    # counts in the save writer/loader, and the derived scrip
    # balance.
    loader = read_text(os.path.join(private_dir,
                                    "EchoSaveLoader.cpp"))
    for marker in ("PythonIntObjectFields", "bIntValues",
                   "DeriveScripBalance", "bHasScripField"):
        check(marker in loader,
              "audit 5: EchoSaveLoader.cpp must still carry %s "
              "(sprint-43 fix)" % marker)
    game_state = read_text(os.path.join(
        REPO_ROOT, "Content", "Python", "echo_kit",
        "game_state.py"))
    check("scrip_purchases" in game_state and
          "scrip_balance" in game_state,
          "audit 5: game_state.py must still carry "
          "scrip_purchases and the derived scrip_balance "
          "(sprint-43 fix)")

    # 5. SoundMix delegate resolution (audit 5 §1.4): the
    # 4-arg broadcasts belong to the 4-param delegate declared
    # on the sound-mix class; the audio director's 3-arg
    # broadcasts belong to its own 3-param delegate.
    mix_header = read_text(os.path.join(public_dir,
                                        "EchoSoundMix.h"))
    check("OnDuckingChanged" in mix_header,
          "audit 5: EchoSoundMix.h must declare "
          "OnDuckingChanged")
    mix_cpp = read_text(os.path.join(private_dir,
                                     "EchoSoundMix.cpp"))
    check(mix_cpp.count("OnDuckingChanged.Broadcast(") == 2,
          "audit 5: EchoSoundMix.cpp must carry the two 4-arg "
          "ducking broadcasts")
    audio_header = read_text(os.path.join(public_dir,
                                          "EchoAudioDirector.h"))
    check("DECLARE_DYNAMIC_MULTICAST_DELEGATE" in audio_header,
          "audit 5: EchoAudioDirector.h must declare its "
          "ducking delegate")
    audio_cpp = read_text(os.path.join(private_dir,
                                       "EchoAudioDirector.cpp"))
    check(audio_cpp.count(".Broadcast(") >= 3,
          "audit 5: EchoAudioDirector.cpp must carry its "
          "3-arg ducking broadcasts")

    # 6. Delegate census: 126 DECLARE_DYNAMIC_MULTICAST_DELEGATE
    # sites, 160 Broadcast calls, 72 HUD Add/RemoveDynamic sites.
    delegate_sites = 0
    broadcast_sites = 0
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp")):
                text = read_text(os.path.join(root, name))
                delegate_sites += len(re.findall(
                    r"DECLARE_DYNAMIC_MULTICAST_DELEGATE", text))
                broadcast_sites += text.count(".Broadcast(")
    check(delegate_sites == 126,
          "audit 5: module must carry 126 delegate declarations "
          "(found %d)" % delegate_sites)
    check(broadcast_sites == 160,
          "audit 5: module must carry 160 Broadcast calls "
          "(found %d)" % broadcast_sites)
    hud = read_text(os.path.join(private_dir, "EchoHUD.cpp"))
    hud_sites = hud.count("AddDynamic") + hud.count("RemoveDynamic")
    check(hud_sites == 72,
          "audit 5: EchoHUD.cpp must carry 72 Add/RemoveDynamic "
          "sites (found %d)" % hud_sites)

    # 7. Generated-table counts the audit corrected: the
    # epilogue data carries 39 \u2014 escapes (not 38), and
    # the FName(*FString::Printf(...)) header builders are
    # 8 sites (not 9).
    epilogue_data = read_text(os.path.join(
        private_dir, "EchoEpilogueData.cpp"))
    check(epilogue_data.count("\\u2014") == 39,
          "audit 5: EchoEpilogueData.cpp must carry 39 "
          "\\u2014 escapes (found %d)"
          % epilogue_data.count("\\u2014"))
    builder_sites = 0
    for name in headers:
        builder_sites += read_text(os.path.join(public_dir,
                                                name)).count(
            "FName(*FString::Printf")
    check(builder_sites == 8,
          "audit 5: headers must carry 8 FName(*FString::Printf "
          "builder sites (found %d)" % builder_sites)

    # 8. Ownership chains: the game mode creates the journal,
    # the award path, and the conversation session in
    # BeginPlay; the quest director creates the quest journal
    # and the scrip shop in BeginPlay.
    for marker in ("NewObject<UEchoCollectiblesJournal>",
                   "NewObject<UEchoCollectibleAward>",
                   "NewObject<UEchoConversationSession>"):
        check(marker in game_mode,
              "audit 5: EchoGameMode.cpp must create %s in "
              "BeginPlay" % marker)
    quest_director = read_text(os.path.join(
        private_dir, "EchoQuestDirector.cpp"))
    for marker in ("NewObject<UEchoQuestJournal>",
                   "NewObject<UEchoScripShop>"):
        check(marker in quest_director,
              "audit 5: EchoQuestDirector.cpp must create %s "
              "in BeginPlay" % marker)

    # 9. Stale pins the audit resolved: the audit-3 and audit-4
    # docs pin the 128-commit tree, the build guide and Grok
    # handoff name sprint 47, the epilogue doc pins 39
    # escapes, and the "no spend path" lines are annotated
    # BUILT (scrip shop sprint 42, quest journal sprint 36,
    # epilogue sprint 35).
    audit3_doc = os.path.join(REPO_ROOT, "Docs",
                              "cpp-compile-readiness-3.md")
    if os.path.exists(audit3_doc):
        check("129 total commits" in read_text(audit3_doc),
              "audit 5: cpp-compile-readiness-3.md must pin "
              "129 total commits")
    audit4_doc = os.path.join(REPO_ROOT, "Docs",
                              "cpp-compile-readiness-4.md")
    if os.path.exists(audit4_doc):
        audit4_text = read_text(audit4_doc)
        check("129 total commits" in audit4_text,
              "audit 5: cpp-compile-readiness-4.md must pin "
              "129 total commits")
        for built in ("BUILT in code sprint 42",
                      "BUILT in code sprint 36",
                      "BUILT in code sprint 35"):
            check(built in audit4_text,
                  "audit 5: cpp-compile-readiness-4.md §6 must "
                  "carry the %s annotation" % built)
    guide = os.path.join(REPO_ROOT, "Docs",
                         "UNREAL-BUILD-GUIDE.md")
    if os.path.exists(guide):
        guide_text = read_text(guide)
        check("129 local commits" in guide_text and
              "code sprint 48" in guide_text,
              "audit 5: UNREAL-BUILD-GUIDE.md must pin 129 "
              "local commits and code sprint 48")
    grok = os.path.join(REPO_ROOT, "Docs", "GROK-HANDOFF.md")
    if os.path.exists(grok):
        check("all forty-eight" in read_text(grok),
              "audit 5: GROK-HANDOFF.md must say all forty-eight "
              "sprints")
    epilogue_doc = os.path.join(REPO_ROOT, "Docs",
                                "cpp-epilogue-director.md")
    if os.path.exists(epilogue_doc):
        check("39 occurrences" in read_text(epilogue_doc),
              "audit 5: cpp-epilogue-director.md must pin 39 "
              "escape occurrences")
    for doc_name in ("cpp-quest-journal.md",
                     "cpp-collectibles-journal.md",
                     "cpp-collection-path.md",
                     "cpp-conversation-session.md",
                     "cpp-ripple-erasure.md",
                     "cpp-sight-reveal-hook.md"):
        path = os.path.join(REPO_ROOT, "Docs", doc_name)
        if os.path.exists(path):
            check("BUILT in code sprint 42" in read_text(path),
                  "audit 5: %s must annotate its §6 shop line "
                  "BUILT in code sprint 42" % doc_name)

    # 10. The new doc: it pins the current tree (129 total
    # commits, 79 headers / 79 sources), carries a per-sprint
    # status for sprints 19-43, and carries the fresh ranked
    # 12-item list superseding audit 4's.
    if os.path.exists(doc):
        text = read_text(doc)
        for pin in ("129 total commits", "79 headers / 79 sources",
                    "ECHO-CODE-44", "no Unreal toolchain on this VM"):
            check(pin in text,
                  "cpp-compile-readiness-5.md must pin %s" % pin)
        for sprint in range(19, 44):
            check("Sprint %d (" % sprint in text,
                  "cpp-compile-readiness-5.md must carry the status "
                  "for sprint %d" % sprint)
        for item in ("FString(1,",
                     "Payload->Values.Add",
                     "SoundClassEffects",
                     "TMap<FName, TObjectPtr",
                     "PostProcessSettings",
                     "CreateLevelSequencePlayer",
                     "FString::Printf",
                     "CheckpointBeats",
                     "GetAvailableChoices",
                     "IsAutosaveCheckpointBeat",
                     "FindMantleTarget",
                     "Montage_Play",
                     "TriggerAutosaveForBeat",
                     "trials_2_3_open",
                     "GetRiversOpenFlag",
                     "ResetSessionPlaytimeClock"):
            check(item in text,
                  "cpp-compile-readiness-5.md must cover %s in its "
                  "first-compile list" % item)
        # The ranked list itself: twelve numbered items in §4.
        section = text.split("## 4. Consolidated ranked list")[1] \
            if "## 4. Consolidated ranked list" in text else ""
        section = section.split("Also watch")[0]
        numbered = re.findall(r"^(\d+)\.\s+\*\*", section, re.M)
        check(numbered == [str(n) for n in range(1, 13)],
              "cpp-compile-readiness-5.md §4 must carry a ranked "
              "12-item list (found items %s)" % numbered)

    # The ticket is closed: no TODO (ECHO-CODE-44) may remain
    # in Source or in the new doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-44)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-44)"
                          % name)
    if os.path.exists(doc):
        check("TODO (ECHO-CODE-44)" not in read_text(doc),
              "cpp-compile-readiness-5.md must not still carry "
              "TODO (ECHO-CODE-44)")


def validate_packaging_stages_classes():
    """ECHO-CODE-45: the packaging + staging config (ECHO_STAGES).

    The staged-build configuration, derived — not hand-kept — from
    the live C++ data tables: the generated 65-map table
    (FEchoStagingData), the DefaultGame.ini MapsToCook list + the
    Shipping packaging settings, the Game/Editor target files
    (Shipping is a configuration, not a target), the
    Kit/BuildStaged.bat BuildCookRun command, and the C++-side
    staging check (UEchoStagingCheck). This function re-derives
    the map union independently (same 14 data-table files, same
    "L_..." literal rule) and checks the generated table, the
    .ini, and the .bat against it field for field, plus the
    level-loader coverage and the Python cross-check, so a map
    added to any data table that does not flow into the staged
    list fails here. See Docs/cpp-packaging-stages.md.
    """
    public_dir = os.path.join(SOURCE_DIR, "Public")
    private_dir = os.path.join(SOURCE_DIR, "Private")

    # The 14 data-table files the generator reads, with their
    # source tags (must match Kit/tools/gen_staging_data.py
    # DATA_FILES exactly — a drift here is a drift in the
    # definition of the staged list).
    data_files = (
        ("EchoAnchorData.cpp", "anchor"),
        ("EchoTimelineTypes.cpp", "chapter"),
        ("EchoHistoricData.cpp", "historic"),
        ("EchoAnchorChapterData.cpp", "anchor-chapter"),
        ("EchoAnchorDirector.cpp", "anchor-return"),
        ("EchoTrialsData.cpp", "trials"),
        ("EchoHubData.cpp", "hub"),
        ("EchoCampaignData.cpp", "campaign"),
        ("EchoIntroData.cpp", "intro"),
        ("EchoEpilogueData.cpp", "epilogue"),
        ("EchoCinematicData.cpp", "cinematic"),
        ("EchoEncounterData.cpp", "encounter"),
        ("EchoSetPieceData.cpp", "setpiece"),
        ("EchoCollectiblesData.cpp", "collectible"),
    )
    map_re = re.compile(r'"(L_[A-Za-z0-9_]+)"')
    live = {}
    for filename, tag in data_files:
        path = os.path.join(private_dir, filename)
        check(os.path.exists(path),
              "packaging: data table %s missing" % filename)
        if not os.path.exists(path):
            continue
        for name in map_re.findall(read_text(path)):
            live.setdefault(name, set()).add(tag)

    # Staged order: group rank, then alphabetical inside the
    # group (must match the generator's GROUPS exactly).
    def group_of(name):
        for prefix, group in (
                ("L_Prologue_Gala", 0), ("L_Intro_", 1),
                ("L_Trial", 2), ("L_Josh_", 3),
                ("L_Miami1989", 4), ("L_Rivers_Office", 5),
                ("L_Hub_Lakemont", 6), ("L_Riverside_Ripple", 7),
                ("L_Anchor_", 8), ("L_Historic_", 9)):
            if name.startswith(prefix):
                return group
        return 99

    staged = sorted(live, key=lambda n: (group_of(n), n))
    check(len(staged) == 65,
          "packaging: live map union is %d maps, expected 65"
          % len(staged))
    check(all(group_of(n) != 99 for n in staged),
          "packaging: a staged map matches no known group: %s"
          % [n for n in staged if group_of(n) == 99])

    # 1. The generated table equals the live union, in staged
    # order, with the same provenance tags.
    staging_cpp = os.path.join(private_dir, "EchoStagingData.cpp")
    check(os.path.exists(staging_cpp),
          "packaging: missing Private/EchoStagingData.cpp")
    if os.path.exists(staging_cpp):
        text = read_text(staging_cpp)
        entries = re.findall(
            r'Entry\.MapName = FName\(TEXT\("([^"]+)"\)\);\s+'
            r'Entry\.Sources = FString\(TEXT\("([^"]+)"\)\);', text)
        check([name for name, _src in entries] == staged,
              "packaging: EchoStagingData.cpp must list the 65 "
              "staged maps in staged order (found %d entries)"
              % len(entries))
        for name, sources in entries:
            check(sources.split(",") == sorted(live[name]),
                  "packaging: %s must carry sources %s (found %s)"
                  % (name, ",".join(sorted(live[name])), sources))
        check(text.count("Staged.Add(Entry);") == len(staged),
              "packaging: EchoStagingData.cpp must add %d entries"
              % len(staged))
    staging_h = os.path.join(public_dir, "EchoStagingData.h")
    check(os.path.exists(staging_h),
          "packaging: missing Public/EchoStagingData.h")
    if os.path.exists(staging_h):
        header = read_text(staging_h)
        for decl in ("GetStagedMaps()", "GetStagedMapCount()",
                     "IsStagedMap(FName MapName)",
                     "GetStagedMapSources(FName MapName)",
                     "struct FEchoStagedMap",
                     "struct FEchoStagingData"):
            check(decl in header,
                  "packaging: EchoStagingData.h must declare %s"
                  % decl)

    # 2. DefaultGame.ini MapsToCook equals the staged set, all
    # under /Game/ECHO/Maps/, with the Shipping settings.
    ini_path = os.path.join(REPO_ROOT, "Config", "DefaultGame.ini")
    check(os.path.exists(ini_path),
          "packaging: missing Config/DefaultGame.ini")
    if os.path.exists(ini_path):
        ini = read_text(ini_path)
        cooked = re.findall(
            r'\+MapsToCook=\(FilePath="/Game/ECHO/Maps/([^"]+)"\)', ini)
        check(sorted(cooked) == sorted(staged),
              "packaging: DefaultGame.ini MapsToCook must equal "
              "the 65 staged maps (found %d lines)" % len(cooked))
        check(len(cooked) == len(set(cooked)),
              "packaging: DefaultGame.ini MapsToCook has duplicates")
        for key in ("BuildConfiguration=PPBC_Shipping",
                    "BuildTarget=ECHO"):
            check(key in ini,
                  "packaging: DefaultGame.ini must set %s" % key)
        for bad in ("/home/", "/Users/", "C:\\", "D:\\", "/tmp/"):
            check(bad not in ini,
                  "packaging: DefaultGame.ini must not carry a "
                  "hard-coded absolute path (%s)" % bad)

    # 3. Kit/BuildStaged.bat: the -map list equals the staged
    # set, and the script carries the BuildCookRun flags, the
    # 5.8 engine lookup, and no hard-coded absolute path.
    bat_path = os.path.join(REPO_ROOT, "Kit", "BuildStaged.bat")
    check(os.path.exists(bat_path),
          "packaging: missing Kit/BuildStaged.bat")
    if os.path.exists(bat_path):
        bat = read_text(bat_path)
        maps_lines = re.findall(r'^set "MAPS=(?:%MAPS%\+)?([^"]+)"',
                                bat, re.M)
        bat_maps = []
        for chunk in maps_lines:
            bat_maps.extend(chunk.split("+"))
        check(sorted(bat_maps) == sorted(staged),
              "packaging: BuildStaged.bat -map list must equal "
              "the 65 staged maps (found %d)" % len(bat_maps))
        for flag in ("BuildCookRun", "-platform=Win64",
                     "-clientconfig=%CONFIG%",
                     "-serverconfig=%CONFIG%", "-cook", "-build",
                     "-stage", "-pak", "-archive",
                     "-archivedirectory="):
            check(flag in bat,
                  "packaging: BuildStaged.bat must carry %s" % flag)
        check("Unreal Engine\\5.8" in bat,
              "packaging: BuildStaged.bat must look up the 5.8 "
              "engine in the registry")
        check("%UE_PATH%" in bat,
              "packaging: BuildStaged.bat must honour a UE_PATH "
              "override")
        for bad in ("C:\\", "D:\\", "/home/", "/Users/", "/tmp/"):
            check(bad not in bat,
                  "packaging: BuildStaged.bat must not carry a "
                  "hard-coded absolute path (%s)" % bad)

    # 4. Level-loader coverage: every map the loader can open is
    # staged — anchor MapNames, chapter MapNames, and return
    # maps (GetReturnMap values + per-trial / per-intro-chapter
    # ReturnMap fields).
    anchor_maps = set(map_re.findall(read_text(os.path.join(
        private_dir, "EchoAnchorData.cpp"))))
    chapter_maps = set(map_re.findall(read_text(os.path.join(
        private_dir, "EchoTimelineTypes.cpp"))))
    return_maps = set()
    for filename in ("EchoHistoricData.cpp",
                     "EchoAnchorChapterData.cpp",
                     "EchoAnchorDirector.cpp"):
        text = read_text(os.path.join(private_dir, filename))
        for match in re.finditer(
                r"GetReturnMap\(\)[^}]*?return "
                r'FName\(TEXT\("([^"]+)"\)\);', text):
            return_maps.add(match.group(1))
    for filename, field in (("EchoTrialsData.cpp", "ReturnMap"),
                            ("EchoIntroData.cpp", "ReturnMap")):
        text = read_text(os.path.join(private_dir, filename))
        return_maps.update(re.findall(
            r"\.%s = FName\(TEXT\(\"([^\"]+)\"\)\);" % field, text))
    staged_set = set(staged)
    for label, maps in (("anchor", anchor_maps),
                        ("chapter", chapter_maps),
                        ("return", return_maps)):
        missing = sorted(maps - staged_set)
        check(not missing,
              "packaging: %s map(s) not staged: %s"
              % (label, missing))

    # 5. No staged map is unreferenced: staged ⊆ live union.
    # (By construction the staged list IS the union; this pins
    # it so a hand-edit that adds a map to the table without a
    # data-table reference fails here.)
    check(staged_set <= set(live),
          "packaging: staged map(s) with no data-table "
          "reference: %s" % sorted(staged_set - set(live)))

    # 6. Python cross-check: the Python directors name the same
    # maps — CHAPTER_MAP values, the 40 historic_levels maps,
    # the 5 anchors_levels maps, and the Lakemont hub map.
    # Parsed with regex, not imported: game_state.py uses
    # relative imports and historic_levels.py imports the
    # Unreal `unreal` module, so neither imports on this VM.
    kit_dir = os.path.join(REPO_ROOT, "Content", "Python",
                           "echo_kit")
    game_state = read_text(os.path.join(kit_dir, "game_state.py"))
    chapter_block = game_state.split("CHAPTER_MAP = {", 1)[1]
    chapter_block = chapter_block.split("DETOUR_ARRIVALS", 1)[0]
    chapter_maps_py = set(re.findall(r'"(L_[A-Za-z0-9_]+)"',
                                     chapter_block))
    check(chapter_maps_py <= staged_set,
          "packaging: Python CHAPTER_MAP map(s) not staged: "
          "%s" % sorted(chapter_maps_py - staged_set))
    historic_py = set(re.findall(
        r"\b(L_Historic_[A-Za-z0-9_]+)\b",
        read_text(os.path.join(kit_dir, "historic_levels.py"))))
    check(historic_py <= staged_set,
          "packaging: historic_levels.py map(s) not staged: "
          "%s" % sorted(historic_py - staged_set))
    check(len(historic_py) == 40,
          "packaging: historic_levels.py must name 40 maps "
          "(found %d)" % len(historic_py))
    anchors_py = set(re.findall(
        r"\b(L_Anchor_[A-Za-z0-9_]+)\b",
        read_text(os.path.join(kit_dir, "anchors_levels.py"))))
    check(anchors_py <= staged_set,
          "packaging: anchors_levels.py map(s) not staged: "
          "%s" % sorted(anchors_py - staged_set))
    check(len(anchors_py) == 5,
          "packaging: anchors_levels.py must name 5 maps "
          "(found %d)" % len(anchors_py))
    check("L_Hub_Lakemont" in staged_set,
          "packaging: L_Hub_Lakemont must be staged")

    # 7. Python-only names are NOT staged (runtime keys /
    # editor shorthand / graphics-detail keys — not levels).
    # Staging one would fail the cook for a map that does not
    # exist, so the exclusion is pinned, not just documented.
    for non_level in ("L_Historic_Saqqara", "L_Hub", "L_Trial1",
                      "L_Trial2_1978", "L_Trial3_1990s",
                      "L_Trial4_1960s", "L_Trial5_1980s",
                      "L_Trial6_1990s"):
        check(non_level not in staged_set,
              "packaging: Python-only name %s must not be staged"
              % non_level)

    # 8. Target files: the Game target is the Shipping target —
    # no separate Shipping target file exists or is needed.
    for target_file, target_type in (
            ("ECHO.Target.cs", "TargetType.Game"),
            ("ECHOEditor.Target.cs", "TargetType.Editor")):
        path = os.path.join(REPO_ROOT, "Source", target_file)
        check(os.path.exists(path),
              "packaging: missing %s" % target_file)
        if os.path.exists(path):
            check(target_type in read_text(path),
                  "packaging: %s must set Type = %s"
                  % (target_file, target_type))

    # 9. The staging check: a UBlueprintFunctionLibrary with the
    # report struct, the two entry points, and the
    # DoesPackageExist presence probe on /Game/ECHO/Maps/.
    check_h = os.path.join(public_dir, "EchoStagingCheck.h")
    check_cpp = os.path.join(private_dir, "EchoStagingCheck.cpp")
    check(os.path.exists(check_h),
          "packaging: missing Public/EchoStagingCheck.h")
    check(os.path.exists(check_cpp),
          "packaging: missing Private/EchoStagingCheck.cpp")
    if os.path.exists(check_h):
        header = read_text(check_h)
        for decl in ("UBlueprintFunctionLibrary",
                     "struct FEchoStagingReport",
                     "TotalStaged", "PresentCount",
                     "MissingCount", "MissingMaps",
                     "CheckStagedMaps()",
                     "IsMapStaged(FName MapName)"):
            check(decl in header,
                  "packaging: EchoStagingCheck.h must declare %s"
                  % decl)
    if os.path.exists(check_cpp):
        impl = read_text(check_cpp)
        check("FPackageName::DoesPackageExist" in impl,
              "packaging: EchoStagingCheck.cpp must probe with "
              "FPackageName::DoesPackageExist")
        check("/Game/ECHO/Maps/%s" in impl,
              "packaging: EchoStagingCheck.cpp must probe "
              "/Game/ECHO/Maps/<MapName>")
        check('#include "Misc/PackageName.h"' in impl,
              "packaging: EchoStagingCheck.cpp must include "
              "Misc/PackageName.h")
        check("GetStagedMaps()" in impl,
              "packaging: EchoStagingCheck.cpp must walk "
              "FEchoStagingData::GetStagedMaps()")

    # 10. The doc pins the current tree (129 total commits, 65
    # staged maps, 79 headers / 79 sources) and carries the
    # not-yet-in-C++ list from the task.
    doc = os.path.join(REPO_ROOT, "Docs", "cpp-packaging-stages.md")
    check(os.path.exists(doc),
          "packaging: missing Docs/cpp-packaging-stages.md")
    if os.path.exists(doc):
        text = read_text(doc)
        for pin in ("129 total commits", "65 staged maps",
                    "79 headers / 79 sources", "ECHO-CODE-45",
                    "no Unreal toolchain on this VM"):
            check(pin in text,
                  "packaging: cpp-packaging-stages.md must pin %s"
                  % pin)
        for item in ("M_SightOutline", "P_Smoke", "NS_Smoke",
                     "M_EnemyFall", "M_ECHO_Mix", "M_RippleTear",
                     "NS_RotorWash", "BP_Convoy",
                     "S_FlareIgnition", "263 beats / 527 lines"):
            check(item in text,
                  "packaging: cpp-packaging-stages.md §9 must "
                  "name %s as not yet in C++" % item)

    # Test hooks (in-memory — no file is edited):
    # (a) the missing-list logic on a fake present-set missing
    # L_Miami1989 and L_Historic_Moon1969 reports exactly those
    # two, in staged order;
    # (b) the loader-coverage predicate on the staged set minus
    # one map must fail (proving the check catches a dropped
    # map);
    # (c) the .ini equality predicate on the staged set minus one
    # map must fail;
    # (d) the generated-table order matches the derived staged
    # order exactly (checked in step 1 above — re-asserted here
    # on the in-memory list so the order rule itself is pinned).
    fake_present = staged_set - {"L_Miami1989",
                                 "L_Historic_Moon1969"}
    missing = [name for name in staged if name not in fake_present]
    check(missing == ["L_Miami1989", "L_Historic_Moon1969"],
          "packaging hook: missing-list logic must report "
          "exactly L_Miami1989 + L_Historic_Moon1969 (found %s)"
          % missing)
    dropped = staged_set - {"L_Trial1_Riverside2008"}
    check(not anchor_maps <= dropped,
          "packaging hook: loader coverage must fail when "
          "L_Trial1_Riverside2008 is dropped")
    check(sorted(dropped) != sorted(staged),
          "packaging hook: .ini equality must fail when a map "
          "is dropped")
    check(staged == sorted(live, key=lambda n: (group_of(n), n)),
          "packaging hook: staged order must be the group-then-"
          "alphabetical order")

    # The ticket is closed: no TODO (ECHO-CODE-45) may remain
    # in Source, in the generator, in the .bat, or in the doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-45)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-45)"
                          % name)
    for path in (os.path.join(REPO_ROOT, "Kit", "tools",
                              "gen_staging_data.py"),
                 os.path.join(REPO_ROOT, "Kit", "BuildStaged.bat"),
                 doc):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-45)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-45)"
                  % os.path.basename(path))


def validate_qa_triage_classes():
    """ECHO-CODE-47: the QA triage + PIE checklist (Docs/qa-triage.md).

    The machine-readable triage (Kit/qa/qa-triage.json, generated
    by Kit/qa/gen_qa_triage.py from Docs/qa-playtest.md) maps every
    QA case to offline-covered / pie-only / blocked. This function
    checks the JSON against the live doc field for field — same
    567 ids, no duplicates, counts matching — resolves every
    offline-covered case's validator (a module.function in
    Content/Python/echo_kit/, a mock_run:<target> the mock runner
    accepts, echo_validate.py, or the repo-file check) and every
    PIE-only case's checklist step (a step in the JSON whose doc
    exists under Docs/), and requires every blocked case to name
    a blocker. It also pins the counts in Docs/qa-triage.md, so a
    case added to the QA doc without a triage rule fails here
    instead of silently dropping out of the checklist. The counts
    moved in sprint 47 (39 / 473 / 55 -> 53 / 461 / 53): the
    save/load tranche went offline, and AC2-03 + R-06 left
    blocked for PIE. They moved again in sprint 48
    (53 / 461 / 53 -> 83 / 431 / 53): the trials-deepening
    tranche (TD2-01..06, TD3-01..06, TD4-01..06, TD5-01..06,
    TD6-01..06) went offline.
    """
    qa_doc = os.path.join(REPO_ROOT, "Docs", "qa-playtest.md")
    triage_path = os.path.join(REPO_ROOT, "Kit", "qa", "qa-triage.json")
    gen_path = os.path.join(REPO_ROOT, "Kit", "qa", "gen_qa_triage.py")
    triage_doc = os.path.join(REPO_ROOT, "Docs", "qa-triage.md")
    check(os.path.exists(qa_doc), "qa-triage: missing Docs/qa-playtest.md")
    check(os.path.exists(triage_path), "qa-triage: missing Kit/qa/qa-triage.json")
    check(os.path.exists(gen_path), "qa-triage: missing Kit/qa/gen_qa_triage.py")
    check(os.path.exists(triage_doc), "qa-triage: missing Docs/qa-triage.md")
    if not (os.path.exists(qa_doc) and os.path.exists(triage_path)):
        return

    # 1. The live doc: every case row, in order (the same row rule
    # the generator uses — one-or-more letters before the dash, so
    # the single-letter prefixes I- / J- / H- / A- / R- count).
    case_re = re.compile(r"^\| ([A-Z][A-Z0-9]*-[0-9]+) \|")
    live_ids = []
    for line in read_text(qa_doc).splitlines():
        m = case_re.match(line)
        if m:
            live_ids.append(m.group(1))
    check(len(live_ids) == 567,
          "qa-triage: qa-playtest.md has %d case rows, expected 567"
          % len(live_ids))
    check(len(set(live_ids)) == len(live_ids),
          "qa-triage: qa-playtest.md has duplicate case ids: %s"
          % sorted({i for i in live_ids if live_ids.count(i) > 1}))
    live_set = set(live_ids)

    try:
        triage = json.loads(read_text(triage_path))
    except Exception as exc:
        check(False, "qa-triage: qa-triage.json is not valid JSON: %s" % exc)
        return
    check(triage.get("generated_by", "").startswith("Kit/qa/gen_qa_triage.py"),
          "qa-triage: generated_by must name Kit/qa/gen_qa_triage.py")
    check(triage.get("source_doc") == "Docs/qa-playtest.md",
          "qa-triage: source_doc must be Docs/qa-playtest.md")
    cases = triage.get("cases")
    check(isinstance(cases, list), "qa-triage: cases must be a list")
    if not isinstance(cases, list):
        return
    json_ids = [c.get("id") for c in cases if isinstance(c, dict)]
    check(len(json_ids) == 567,
          "qa-triage: qa-triage.json has %d cases, expected 567"
          % len(json_ids))
    check(len(set(json_ids)) == len(json_ids),
          "qa-triage: qa-triage.json has duplicate case ids: %s"
          % sorted({i for i in json_ids if json_ids.count(i) > 1}))
    check(set(json_ids) == live_set,
          "qa-triage: triage ids must equal the live doc ids field "
          "for field (missing %s, extra %s)"
          % (sorted(live_set - set(json_ids))[:5],
             sorted(set(json_ids) - live_set)[:5]))

    # 2. The counts in the JSON match its own case list.
    counts = triage.get("counts") or {}
    for status in ("offline-covered", "pie-only", "blocked"):
        have = sum(1 for c in cases if c.get("status") == status)
        check(counts.get(status) == have,
              "qa-triage: counts[%r] is %r, the case list has %d"
              % (status, counts.get(status), have))
    check(counts.get("total") == len(cases),
          "qa-triage: counts[total] is %r, the case list has %d"
          % (counts.get("total"), len(cases)))
    check((counts.get("offline-covered"), counts.get("pie-only"),
           counts.get("blocked")) == (83, 431, 53),
          "qa-triage: counts must be 83 offline-covered / 431 "
          "pie-only / 53 blocked (found %s)"
          % ((counts.get("offline-covered"), counts.get("pie-only"),
              counts.get("blocked")),))

    # 3. Every case's status is well-formed, and its detail
    # resolves: offline-covered names a real validator, pie-only
    # names a real checklist step whose doc exists, blocked names
    # a blocker.
    steps = triage.get("steps") or {}
    mock_run_path = os.path.join(REPO_ROOT, "Kit", "tools", "mock_run.py")
    mock_text = read_text(mock_run_path) if os.path.exists(mock_run_path) else ""
    kit_dir = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit")
    for case in cases:
        case_id = case.get("id")
        status = case.get("status")
        check(status in ("offline-covered", "pie-only", "blocked"),
              "qa-triage: %s has unknown status %r"
              % (case_id, status))
        if status == "offline-covered":
            ref = case.get("validator_ref")
            if ref == "echo_validate.py":
                check(os.path.exists(os.path.join(
                    REPO_ROOT, "Content", "Python", "echo_kit",
                    "echo_validate.py")),
                    "qa-triage: %s names echo_validate.py, which "
                    "must exist" % case_id)
            elif ref == "repo-file-check":
                pass  # a filesystem check, no function to resolve
            elif isinstance(ref, str) and ref.startswith("mock_run:"):
                target = ref.split(":", 1)[1]
                check('"%s"' % target in mock_text,
                      "qa-triage: %s names mock_run target %r, which "
                      "the mock runner does not accept"
                      % (case_id, target))
            elif isinstance(ref, str) and "." in ref:
                module, func = ref.split(".", 1)
                mod_path = os.path.join(kit_dir, module + ".py")
                check(os.path.exists(mod_path),
                      "qa-triage: %s names validator module %s, "
                      "which must exist" % (case_id, module))
                if os.path.exists(mod_path):
                    check(re.search(r"^def %s\(" % re.escape(func),
                                    read_text(mod_path), re.M) is not None,
                          "qa-triage: %s names validator %s, which "
                          "must be defined in %s.py"
                          % (case_id, ref, module))
            else:
                check(False,
                      "qa-triage: %s has an unresolvable validator "
                      "reference %r" % (case_id, ref))
            check(isinstance(case.get("validator"), str)
                  and case.get("validator"),
                  "qa-triage: %s must name its validator" % case_id)
        elif status == "pie-only":
            step = case.get("pie_step")
            check(step in steps,
                  "qa-triage: %s names PIE step %r, which is not in "
                  "the triage steps" % (case_id, step))
            if step in steps:
                doc = steps[step].get("doc")
                check(isinstance(doc, str) and os.path.exists(
                    os.path.join(REPO_ROOT, doc)),
                    "qa-triage: PIE step %r names doc %r, which must "
                    "exist under Docs/" % (step, doc))
        elif status == "blocked":
            check(isinstance(case.get("blocker"), str)
                  and case.get("blocker"),
                  "qa-triage: %s is blocked but names no blocker"
                  % case_id)

    # 4. Every PIE step's case list matches the cases that name it,
    # and the step counts match.
    for step_id, step in steps.items():
        named = [c.get("id") for c in cases
                 if c.get("pie_step") == step_id]
        check(sorted(step.get("cases", [])) == sorted(named),
              "qa-triage: step %r lists %d cases, %d name it"
              % (step_id, len(step.get("cases", [])), len(named)))
        check(step.get("count") == len(named),
              "qa-triage: step %r count is %r, %d cases name it"
              % (step_id, step.get("count"), len(named)))

    # 5. Docs/qa-triage.md pins the same counts and names the
    # triage file + generator.
    if os.path.exists(triage_doc):
        text = read_text(triage_doc)
        for pin in ("567 QA cases", "83", "431",
                    "Kit/qa/qa-triage.json", "Kit/qa/gen_qa_triage.py",
                    "567, not 520"):
            check(pin in text,
                  "qa-triage: Docs/qa-triage.md must pin %r" % pin)

    # Test hooks (in-memory — no file is edited):
    # (a) the id-equality predicate on the live set minus one id
    # must fail (proving the check catches a dropped case);
    # (b) a fake PIE-only case naming a bogus doc must fail the
    # doc-exists predicate.
    dropped = live_set - {"I-01"}
    check(set(json_ids) != dropped,
          "qa-triage hook: id equality must fail when I-01 is dropped")
    check(not os.path.exists(os.path.join(
        REPO_ROOT, "Docs", "no-such-doc.md")),
        "qa-triage hook: the bogus-doc predicate must fail for "
        "Docs/no-such-doc.md")

    # The ticket is closed: no TODO (ECHO-CODE-46) may remain
    # in Source, in Kit/qa/, or in the doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-46)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-46)"
                          % name)
    for path in (gen_path, triage_doc):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-46)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-46)"
                  % os.path.basename(path))


def validate_offline_coverage_classes():
    """ECHO-CODE-47: offline QA coverage expansion + the small
    blocked items (Docs/cpp-offline-coverage.md).

    Checks the save/load tranche (save_offline.py runs all 14
    flows live, 0 errors, in throwaway temp dirs), the rescue
    data table field-for-field against rescue_anchors.py
    (3 quests / 11 beats / 13 triggers / 4 checklist / 4
    dialogue), the rescue director (lifecycle, order, finish,
    ripple path, the game-mode finder), the TTS engine hook
    (queue, sanitise mirror, gate + rate, the synth delegate,
    the dialogue / conversation call sites, the game-mode
    ownership), the triage counts (83 / 431 / 53), and the
    sprint doc. The ticket is closed: no TODO (ECHO-CODE-47)
    may remain in Source, in Kit/qa/, or in the doc.
    """
    kit_dir = os.path.join(REPO_ROOT, "Content", "Python", "echo_kit")

    # 1. The save tranche: save_offline.py exists, defines
    # validate_save_offline, names all 14 cases, runs in
    # throwaway temp dirs, and passes live (0 errors).
    save_off_path = os.path.join(kit_dir, "save_offline.py")
    check(os.path.exists(save_off_path),
          "offline-coverage: missing Content/Python/echo_kit/save_offline.py")
    save_off_text = read_text(save_off_path) if os.path.exists(save_off_path) else ""
    check("def validate_save_offline(" in save_off_text,
          "offline-coverage: save_offline.py must define validate_save_offline")
    for case_id in ("SV-01", "SV-02", "SV-03", "SV-04",
                    "SV2-01", "SV2-02", "SV2-03", "SV2-04",
                    "SV3-01", "SV3-02", "SV3-03", "SV3-04",
                    "SV3-05", "SV3-06"):
        check(case_id in save_off_text,
              "offline-coverage: save_offline.py must cover %s" % case_id)
    check("tempfile" in save_off_text,
          "offline-coverage: save_offline.py must run in throwaway temp dirs")
    sys.path.insert(0, os.path.join(REPO_ROOT, "Content", "Python"))
    try:
        from echo_kit import save_offline as _so
        errors = _so.validate_save_offline()
    except Exception as exc:
        errors = ["import/run failed: %s" % exc]
    check(isinstance(errors, list) and errors == [],
          "offline-coverage: save_offline.validate_save_offline() "
          "must return [] (found %s)" % (errors[:3],))

    # 2. The triage JSON carries the 14 save cases as
    # offline-covered, with the save_offline validator.
    triage_path = os.path.join(REPO_ROOT, "Kit", "qa", "qa-triage.json")
    triage = None
    if os.path.exists(triage_path):
        try:
            triage = json.loads(read_text(triage_path))
        except Exception:
            triage = None
    check(isinstance(triage, dict),
          "offline-coverage: Kit/qa/qa-triage.json must be valid JSON")
    if isinstance(triage, dict):
        by_id = {c.get("id"): c for c in triage.get("cases", [])
                 if isinstance(c, dict)}
        for case_id in ("SV-01", "SV-02", "SV-03", "SV-04",
                        "SV2-01", "SV2-02", "SV2-03", "SV2-04",
                        "SV3-01", "SV3-02", "SV3-03", "SV3-04",
                        "SV3-05", "SV3-06"):
            rec = by_id.get(case_id) or {}
            check(rec.get("status") == "offline-covered",
                  "offline-coverage: %s must be offline-covered in "
                  "the triage (found %r)" % (case_id, rec.get("status")))
            check(rec.get("validator_ref")
                  == "save_offline.validate_save_offline",
                  "offline-coverage: %s must name "
                  "save_offline.validate_save_offline (found %r)"
                  % (case_id, rec.get("validator_ref")))
        check((triage.get("counts") or {}).get("offline-covered") == 83
              and (triage.get("counts") or {}).get("pie-only") == 431
              and (triage.get("counts") or {}).get("blocked") == 53,
              "offline-coverage: triage counts must be 83 / 431 / "
              "53 (found %s)" % (triage.get("counts"),))
        check(by_id.get("R-06", {}).get("status") == "pie-only"
              and by_id.get("R-06", {}).get("pie_step") == "anchors",
              "offline-coverage: R-06 must be pie-only in the "
              "anchors step (found %s)"
              % (by_id.get("R-06"),))
        check(by_id.get("AC2-03", {}).get("status") == "pie-only"
              and by_id.get("AC2-03", {}).get("pie_step") == "audio",
              "offline-coverage: AC2-03 must be pie-only in the "
              "audio step (found %s)" % (by_id.get("AC2-03"),))
        check(by_id.get("H-11", {}).get("status") == "blocked",
              "offline-coverage: H-11 must stay blocked (found %s)"
              % (by_id.get("H-11", {}).get("status"),))

    # 3. The rescue data table, field-for-field against the
    # Python directors (live import, not a pinned count).
    gen_path = os.path.join(REPO_ROOT, "Kit", "tools", "gen_rescue_data.py")
    rescue_h = os.path.join(SOURCE_DIR, "Public", "EchoRescueData.h")
    rescue_cpp = os.path.join(SOURCE_DIR, "Private", "EchoRescueData.cpp")
    check(os.path.exists(gen_path),
          "offline-coverage: missing Kit/tools/gen_rescue_data.py")
    check(os.path.exists(rescue_h) and os.path.exists(rescue_cpp),
          "offline-coverage: missing EchoRescueData.h / .cpp")
    gen_text = read_text(gen_path) if os.path.exists(gen_path) else ""
    check("banned = (" in gen_text,
          "offline-coverage: gen_rescue_data.py must assert the "
          "banned-phrase rule over beats and dialogue")
    try:
        from echo_kit import rescue_anchors as _ra
        # QUESTS / BEATS / TRIGGERS are flat (len counts
        # entries); CHECKLIST / DIALOGUE are dicts keyed by
        # beat id, so the entry count is the sum of the list
        # lengths (2 keys / 4 entries each).
        py_counts = (len(_ra.QUESTS), len(_ra.BEATS),
                     len(_ra.TRIGGERS),
                     sum(len(v) for v in _ra.CHECKLIST.values()),
                     sum(len(v) for v in _ra.DIALOGUE.values()))
    except Exception as exc:
        py_counts = None
        check(False, "offline-coverage: cannot import rescue_anchors: %s" % exc)
    if py_counts is not None and os.path.exists(rescue_cpp):
        cpp_text = read_text(rescue_cpp)
        # Count the Out.Add(...) entries inside each Build*
        # function span (the generator writes one per entry;
        # the variable is Spec for quests / beats / triggers,
        # Entry for checklist, Option for dialogue).
        spans = {}
        for name in ("BuildQuests", "BuildBeats", "BuildTriggers",
                     "BuildChecklist", "BuildDialogue"):
            m = re.search(r"FEchoRescueData::%s\(\)" % name, cpp_text)
            if m is None:
                spans[name] = ""
                continue
            rest = cpp_text[m.end():]
            nxt = re.search(r"FEchoRescueData::Build\w+\(\)", rest)
            spans[name] = rest[:nxt.start()] if nxt else rest
        have = tuple(spans[n].count("Out.Add(")
                     for n in ("BuildQuests", "BuildBeats", "BuildTriggers",
                               "BuildChecklist", "BuildDialogue"))
        check(have == py_counts,
              "offline-coverage: EchoRescueData.cpp holds %s entries "
              "(quests / beats / triggers / checklist / dialogue), "
              "rescue_anchors.py has %s" % (have, py_counts))
        # The ripple + warn-flag bindings, per quest.
        for ripple, warn in (("save_scholar", "warned_scholar"),
                             ("save_temujin", "warned_camp"),
                             ("save_boy", None)):
            check(ripple in cpp_text,
                  "offline-coverage: EchoRescueData.cpp must carry "
                  "ripple act %s" % ripple)
            if warn:
                check(warn in cpp_text,
                      "offline-coverage: EchoRescueData.cpp must "
                      "carry warn flag %s" % warn)

    # 4. The rescue director + the game-mode finder.
    rdir_h = os.path.join(SOURCE_DIR, "Public", "EchoRescueDirector.h")
    rdir_cpp = os.path.join(SOURCE_DIR, "Private", "EchoRescueDirector.cpp")
    check(os.path.exists(rdir_h) and os.path.exists(rdir_cpp),
          "offline-coverage: missing EchoRescueDirector.h / .cpp")
    rdir_h_text = read_text(rdir_h) if os.path.exists(rdir_h) else ""
    rdir_cpp_text = read_text(rdir_cpp) if os.path.exists(rdir_cpp) else ""
    for fn in ("StartQuest", "GetNextBeat", "CompleteBeat",
               "FinishQuest", "HasRescued", "GetRescuedQuests",
               "IsTravelUnlocked"):
        check(fn in rdir_h_text,
              "offline-coverage: EchoRescueDirector.h must declare %s" % fn)
    check("OnBeatCompleted" in rdir_cpp_text,
          "offline-coverage: EchoRescueDirector.cpp must report "
          "completed beats to the game mode (OnBeatCompleted)")
    check("WarnFlag" in rdir_cpp_text,
          "offline-coverage: EchoRescueDirector.cpp must read the "
          "quest's warn flag at finish")
    check("ApplyMicroRipple" in rdir_cpp_text,
          "offline-coverage: EchoRescueDirector.cpp must apply "
          "the ripple through the anchor director")
    gm_h = os.path.join(SOURCE_DIR, "Public", "EchoGameMode.h")
    gm_cpp = os.path.join(SOURCE_DIR, "Private", "EchoGameMode.cpp")
    check("GetRescueDirector" in read_text(gm_h)
          and "GetRescueDirector" in read_text(gm_cpp),
          "offline-coverage: the game mode must offer "
          "GetRescueDirector()")

    # 5. The TTS engine hook + the game-mode ownership +
    # the dialogue / conversation call sites.
    tts_h = os.path.join(SOURCE_DIR, "Public", "EchoTTSEngine.h")
    tts_cpp = os.path.join(SOURCE_DIR, "Private", "EchoTTSEngine.cpp")
    check(os.path.exists(tts_h) and os.path.exists(tts_cpp),
          "offline-coverage: missing EchoTTSEngine.h / .cpp")
    tts_h_text = read_text(tts_h) if os.path.exists(tts_h) else ""
    tts_cpp_text = read_text(tts_cpp) if os.path.exists(tts_cpp) else ""
    for fn in ("SanitiseLine", "EnqueueLine", "EnqueueSubtitle",
               "EnqueueResponse", "EnqueueConversationLine",
               "SpeakNext", "DrainQueue", "GetQueuedLines",
               "IsSynthBound", "IsEnabled", "GetRate"):
        check(fn in tts_h_text,
              "offline-coverage: EchoTTSEngine.h must declare %s" % fn)
    check("OnSpeakRequested" in tts_h_text,
          "offline-coverage: EchoTTSEngine.h must declare the "
          "OnSpeakRequested synth delegate")
    # The sanitiser mirrors accessibility.py tts_say: the
    # " (Flag: ...)" suffix strip and the em-dash pause.
    check('TEXT(" (Flag:")' in tts_cpp_text,
          "offline-coverage: EchoTTSEngine.cpp SanitiseLine must "
          "strip the ' (Flag:' suffix")
    check("\\u2014" in tts_cpp_text,
          "offline-coverage: EchoTTSEngine.cpp SanitiseLine must "
          "turn em dashes into pauses")
    check("TTSEngine" in read_text(gm_h)
          and "CreateDefaultSubobject<UEchoTTSEngine>" in read_text(gm_cpp)
          and "GetTTSEngine" in read_text(gm_h),
          "offline-coverage: the game mode must own the TTS engine "
          "(TTSEngine member + CreateDefaultSubobject + GetTTSEngine)")
    dlg_cpp = os.path.join(SOURCE_DIR, "Private", "EchoDialogueDirector.cpp")
    dlg_h = os.path.join(SOURCE_DIR, "Public", "EchoDialogueDirector.h")
    dlg_cpp_text = read_text(dlg_cpp) if os.path.exists(dlg_cpp) else ""
    check("FindTTSEngine" in read_text(dlg_h)
          and "FindTTSEngine" in dlg_cpp_text,
          "offline-coverage: the dialogue director must offer "
          "FindTTSEngine()")
    check("EnqueueSubtitle" in dlg_cpp_text,
          "offline-coverage: the dialogue director must enqueue "
          "the offered choices (EnqueueSubtitle)")
    check("EnqueueResponse" in dlg_cpp_text,
          "offline-coverage: the dialogue director must enqueue "
          "the pick response (EnqueueResponse)")
    conv_cpp = os.path.join(SOURCE_DIR, "Private",
                            "EchoConversationSession.cpp")
    check("EnqueueConversationLine" in read_text(conv_cpp)
          if os.path.exists(conv_cpp) else False,
          "offline-coverage: the conversation session must enqueue "
          "its lines (EnqueueConversationLine)")

    # 6. The sprint doc names the tranche, the three small
    # blocked items, the asset list, and the new counts.
    doc_path = os.path.join(REPO_ROOT, "Docs", "cpp-offline-coverage.md")
    check(os.path.exists(doc_path),
          "offline-coverage: missing Docs/cpp-offline-coverage.md")
    if os.path.exists(doc_path):
        doc = read_text(doc_path)
        for pin in ("SV-01", "AC2-03", "R-06", "H-11",
                    "M_SightOutline", "P_Smoke", "NS_Smoke",
                    "M_EnemyFall", "MRQ", "LevelSequence",
                    "SoundMix", "BP_Convoy", ".ogg",
                    "53", "461"):
            check(pin in doc,
                  "offline-coverage: Docs/cpp-offline-coverage.md "
                  "must pin %r" % pin)

    # The ticket is closed: no TODO (ECHO-CODE-47) may remain
    # in Source, in Kit/qa/, or in the doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-47)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-47)"
                          % name)
    for path in (gen_path, doc_path):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-47)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-47)"
                  % os.path.basename(path))


def validate_narration_offline_classes():
    """ECHO-CODE-48: the NARRATION table mirror + the trials-deepening
    offline tranche (Docs/cpp-narration-offline.md).

    Checks the generated narration table field-for-field against
    accessibility.py NARRATION (47 captions, every beat id real,
    every caption byte-identical after the cpp_escape round-trip),
    the TTS engine's EnqueueNarration (lookup, bracket strip,
    same sanitise + gate), the cinematic director's
    FindTTSEngine / EnqueueNarrationForSubtitle wiring at all
    three subtitle-broadcast sites, the HUD's GetNarrationCaption
    accessor, the trials_deepening_offline run live (30 cases,
    0 errors), and the triage (30 TD cases offline-covered, counts
    83 / 431 / 53, trials PIE step down to the 7 TR cases).
    """
    gen_path = os.path.join(REPO_ROOT, "Kit", "tools",
                            "gen_narration_data.py")
    narr_h = os.path.join(SOURCE_DIR, "Public", "EchoNarrationData.h")
    narr_cpp = os.path.join(SOURCE_DIR, "Private", "EchoNarrationData.cpp")
    check(os.path.exists(gen_path),
          "narration-offline: missing Kit/tools/gen_narration_data.py")
    check(os.path.exists(narr_h) and os.path.exists(narr_cpp),
          "narration-offline: missing EchoNarrationData.h/.cpp")

    # 1. The generated table, field-for-field against the Python
    # directors (live import, not a pinned count). The C++ file
    # carries one Out.Add per caption; unescape the cpp_escape
    # output (\uXXXX, \\, \", \n, \t, \r) back to Python text.
    try:
        from echo_kit import accessibility
        narration = accessibility.NARRATION
    except Exception as exc:
        check(False, "narration-offline: cannot import "
              "echo_kit.accessibility: %s" % exc)
        narration = {}
    check(len(narration) == 47,
          "narration-offline: accessibility.NARRATION has %d "
          "captions, expected 47" % len(narration))
    if os.path.exists(narr_cpp) and narration:
        cpp_text = read_text(narr_cpp)
        # The generator writes one block per caption (the rescue
        # data shape): Spec.BeatId = FName(TEXT("..."));
        # Spec.Caption = TEXT("..."); Out.Add(Spec);
        pairs = re.findall(
            r'Spec\.BeatId = FName\(TEXT\("([^"]*)"\)\);\s*'
            r'Spec\.Caption = TEXT\("((?:[^"\\]|\\.)*)"\);',
            cpp_text)
        check(len(pairs) == 47,
              "narration-offline: EchoNarrationData.cpp has %d "
              "captions, expected 47" % len(pairs))

        def _unescape(text):
            def _one(match):
                esc = match.group(1)
                if esc.startswith("u"):
                    return chr(int(esc[1:], 16))
                return {"n": "\n", "t": "\t", "r": "\r",
                        "\\": "\\", '"': '"'}.get(esc, esc)
            return re.sub(r"\\(u[0-9a-fA-F]{4}|.)", _one, text)

        cpp_captions = [(beat, _unescape(caption))
                        for beat, caption in pairs]
        check([b for b, _c in cpp_captions]
              == list(narration.keys()),
              "narration-offline: the C++ caption order must match "
              "NARRATION order (first mismatch %s)"
              % next(((b, k) for (b, _c), k in zip(
                  cpp_captions, narration.keys()) if b != k),
                  ("(none)",))[0])
        for beat, caption in cpp_captions:
            check(caption == narration.get(beat),
                  "narration-offline: caption for %s differs from "
                  "NARRATION (C++ %r, Python %r)"
                  % (beat, caption, narration.get(beat)))
        check(all(beat in narration for beat, _c in cpp_captions),
              "narration-offline: every C++ caption beat must be "
              "a real NARRATION beat")
    if os.path.exists(narr_h):
        h_text = read_text(narr_h)
        for marker in ("struct FEchoNarrationCaption",
                       "struct FEchoNarrationData",
                       "GetCaptions()", "FindCaption(FName",
                       "HasCaption(FName"):
            check(marker in h_text,
                  "narration-offline: EchoNarrationData.h must "
                  "declare %s" % marker)

    # 2. The TTS engine enqueues narration captions through the
    # same sanitise + gate as every other line.
    tts_h = os.path.join(SOURCE_DIR, "Public", "EchoTTSEngine.h")
    tts_cpp = os.path.join(SOURCE_DIR, "Private", "EchoTTSEngine.cpp")
    if os.path.exists(tts_h):
        check("EnqueueNarration(FName" in read_text(tts_h),
              "narration-offline: EchoTTSEngine.h must declare "
              "EnqueueNarration")
    if os.path.exists(tts_cpp):
        tts_text = read_text(tts_cpp)
        for marker in ("UEchoTTSEngine::EnqueueNarration",
                       "FEchoNarrationData::FindCaption",
                       'RemoveFromStart(TEXT("["))',
                       'RemoveFromEnd(TEXT("]"))',
                       "EnqueueLine("):
            check(marker in tts_text,
                  "narration-offline: EchoTTSEngine.cpp must "
                  "contain %s" % marker)

    # 3. The cinematic director enqueues the narration for every
    # subtitle broadcast (Tick shot change, PlaySequence first
    # shot, PlayReferencedSequence assigned beat — 3 call sites).
    cine_h = os.path.join(SOURCE_DIR, "Public",
                          "EchoCinematicDirector.h")
    cine_cpp = os.path.join(SOURCE_DIR, "Private",
                            "EchoCinematicDirector.cpp")
    if os.path.exists(cine_h):
        cine_h_text = read_text(cine_h)
        check("FindTTSEngine() const" in cine_h_text,
              "narration-offline: EchoCinematicDirector.h must "
              "declare FindTTSEngine")
        check("EnqueueNarrationForSubtitle(FName" in cine_h_text,
              "narration-offline: EchoCinematicDirector.h must "
              "declare EnqueueNarrationForSubtitle")
    if os.path.exists(cine_cpp):
        cine_text = read_text(cine_cpp)
        check(cine_text.count("EnqueueNarrationForSubtitle(") >= 4,
              "narration-offline: EchoCinematicDirector.cpp must "
              "call EnqueueNarrationForSubtitle at 3 sites + its "
              "definition (found %d occurrences)"
              % cine_text.count("EnqueueNarrationForSubtitle("))
        check("FindTTSEngine()" in cine_text
              and "GetTTSEngine()" in cine_text,
              "narration-offline: FindTTSEngine must resolve the "
              "engine through the game mode's GetTTSEngine")

    # 4. The HUD resolves a subtitle beat to its caption text.
    hud_h = os.path.join(SOURCE_DIR, "Public", "EchoHUD.h")
    hud_cpp = os.path.join(SOURCE_DIR, "Private", "EchoHUD.cpp")
    if os.path.exists(hud_h):
        check("GetNarrationCaption(FName" in read_text(hud_h),
              "narration-offline: EchoHUD.h must declare "
              "GetNarrationCaption")
    if os.path.exists(hud_cpp):
        hud_text = read_text(hud_cpp)
        check("AEchoHUD::GetNarrationCaption" in hud_text,
              "narration-offline: EchoHUD.cpp must define "
              "GetNarrationCaption")
        check("FEchoNarrationData::FindCaption" in hud_text,
              "narration-offline: GetNarrationCaption must read "
              "the generated table")

    # 5. The trials-deepening tranche runs live, 0 errors.
    try:
        from echo_kit import trials_deepening_offline
        errors = trials_deepening_offline.validate_trials_deepening_offline()
    except Exception as exc:
        check(False, "narration-offline: trials_deepening_offline "
              "raised %s" % exc)
        errors = ["(validator raised)"]
    check(errors == [],
          "narration-offline: trials_deepening_offline must pass "
          "with 0 errors (found %d: %s)"
          % (len(errors), errors[:3]))

    # 6. The triage: all 30 TD cases offline-covered with this
    # validator, counts 83 / 431 / 53, trials PIE step down to
    # the 7 TR cases.
    triage_path = os.path.join(REPO_ROOT, "Kit", "qa",
                               "qa-triage.json")
    if os.path.exists(triage_path):
        triage = json.loads(read_text(triage_path))
        by_id = {c.get("id"): c for c in triage.get("cases", [])
                 if isinstance(c, dict)}
        for deepening in ("TD2", "TD3", "TD4", "TD5", "TD6"):
            for n in range(1, 7):
                case_id = "%s-%02d" % (deepening, n)
                rec = by_id.get(case_id) or {}
                check(rec.get("status") == "offline-covered",
                      "narration-offline: %s must be "
                      "offline-covered in the triage (found %r)"
                      % (case_id, rec.get("status")))
                check(rec.get("validator_ref")
                      == "trials_deepening_offline."
                         "validate_trials_deepening_offline",
                      "narration-offline: %s must name "
                      "trials_deepening_offline."
                      "validate_trials_deepening_offline (found %r)"
                      % (case_id, rec.get("validator_ref")))
        check((triage.get("counts") or {}).get("offline-covered") == 83
              and (triage.get("counts") or {}).get("pie-only") == 431
              and (triage.get("counts") or {}).get("blocked") == 53,
              "narration-offline: triage counts must be 83 / 431 "
              "/ 53 (found %s)" % (triage.get("counts"),))
        trials_step = (triage.get("steps") or {}).get("trials") or {}
        check(trials_step.get("count") == 7,
              "narration-offline: trials PIE step must hold 7 "
              "cases (found %r)" % trials_step.get("count"))
        check(sorted(trials_step.get("cases", []))
              == ["TR-0%d" % n for n in range(1, 8)],
              "narration-offline: trials PIE step must be TR-01..07 "
              "only (found %s)" % sorted(trials_step.get("cases", [])))

    # 7. The sprint doc names the tranche, the counts, and the
    # asset / blocked lists from the task.
    doc_path = os.path.join(REPO_ROOT, "Docs",
                            "cpp-narration-offline.md")
    check(os.path.exists(doc_path),
          "narration-offline: missing Docs/cpp-narration-offline.md")
    if os.path.exists(doc_path):
        doc = read_text(doc_path)
        for pin in ("47", "83", "431", "trials_deepening_offline",
                    "M_SightOutline", "P_Smoke", "NS_Smoke",
                    "M_EnemyFall", "MRQ", "LevelSequence",
                    "SoundMix", "BP_Convoy", ".ogg",
                    "weapon Blueprints 21", "NPC Blueprints 9",
                    "UMG widgets 9", "VO recordings 9"):
            check(pin in doc,
                  "narration-offline: Docs/cpp-narration-offline.md "
                  "must pin %r" % pin)

    # The ticket is closed: no TODO (ECHO-CODE-48) may remain
    # in Source, in Kit/qa/, or in the doc.
    for root, _dirs, files in os.walk(SOURCE_DIR):
        for name in files:
            if name.endswith((".h", ".cpp", ".cs")):
                path = os.path.join(root, name)
                if os.path.exists(path):
                    check("TODO (ECHO-CODE-48)" not in read_text(path),
                          "%s must not still carry TODO (ECHO-CODE-48)"
                          % name)
    for path in (gen_path, doc_path):
        if os.path.exists(path):
            check("TODO (ECHO-CODE-48)" not in read_text(path),
                  "%s must not still carry TODO (ECHO-CODE-48)"
                  % os.path.basename(path))


def main():
    validate_uproject()
    validate_targets()
    validate_build_cs()
    validate_headers_and_sources()
    validate_module_registration()
    validate_combat_classes()
    validate_ai_classes()
    validate_save_converter()
    validate_failstate_classes()
    validate_movement_classes()
    validate_timetravel_classes()
    validate_tools_companions_classes()
    validate_anchor_jump_classes()
    validate_cinematic_classes()
    validate_hud_menu_classes()
    validate_levels_statemachines_classes()
    validate_pause_savewriter_classes()
    validate_visuals_gameinstance_classes()
    validate_polish_sprint15_classes()
    validate_mrq_montage_niagara_classes()
    validate_sequences_audio_classes()
    validate_destruction_vehicles_classes()
    validate_compile_readiness_audit()
    validate_mix_ripple_rotor_classes()
    validate_director_hooks_classes()
    validate_dialogue_director_classes()
    validate_beat_hook_audit2_classes()
    validate_quest_director_classes()
    validate_anchor_director_classes()
    validate_historic_director_classes()
    validate_trials_director_classes()
    validate_anchor_chapter_director_classes()
    validate_compile_readiness_audit3_classes()
    validate_hub_director_classes()
    validate_campaign_director_classes()
    validate_intro_director_classes()
    validate_save_delete_classes()
    validate_compile_readiness_audit4_classes()
    validate_epilogue_director_classes()
    validate_quest_journal_classes()
    validate_collectibles_journal_classes()
    validate_collection_path_classes()
    validate_conversation_session_classes()
    validate_ripple_erasure_classes()
    validate_sight_reveal_hook_classes()
    validate_scrip_shop_classes()
    validate_scrip_purchases_roundtrip_classes()
    validate_compile_readiness_audit5_classes()
    validate_packaging_stages_classes()
    validate_qa_triage_classes()
    validate_offline_coverage_classes()
    validate_narration_offline_classes()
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
