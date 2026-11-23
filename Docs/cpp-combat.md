# ECHO C++ Combat — Code Sprint 2 (Nov 22, 2026)

The second real C++ in the project. Code sprint 1 built the core
module (character, interaction, game mode, save v6, time-travel
manager). This sprint builds combat in C++: weapons, the encounter
director, and the combat component — the runtime mirror of the
Python combat directors (`combat.py`, `combat_deep*.py`,
`combat_fairness.py`, `weapons.py`, `difficulty.py`).

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact
lines the author is least sure about. The same applies to code
sprint 1 (see `Docs/cpp-module.md`); compile both together.

## Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoCombatTypes.h` + `Private/EchoCombatTypes.cpp` | Shared types: difficulty / weapon / encounter / alert enums, `FEchoWeaponData`, `FEchoCoverPoint`, `FEchoEncounterFairness`, `FEchoEncounterSpec`, detection constants, and the difficulty multipliers + effective-ammo/health/range/rate helpers mirroring `difficulty.py` |
| `Source/ECHO/Public/EchoWeapon.h` + `Private/EchoWeapon.cpp` | `AEchoWeapon` — weapon actor + the 14-weapon registry from `weapons.py` |
| `Source/ECHO/Public/EchoEncounterData.h` + `Private/EchoEncounterData.cpp` | **Generated** encounter + cover tables (all 72 encounters, 72 cover points, 28 maps) — see below |
| `Source/ECHO/Public/EchoEncounterDirector.h` + `Private/EchoEncounterDirector.cpp` | `AEchoEncounterDirector` — encounter state machine, waves, detection, fail state, fairness |
| `Source/ECHO/Public/EchoCombatComponent.h` + `Private/EchoCombatComponent.cpp` | `UEchoCombatComponent` — attack input, equip/unequip, hit detection, damage, non-lethal takedowns |
| `Kit/tools/gen_encounter_data.py` | Generator for the encounter data table |
| `Content/Python/echo_kit/cpp_validate.py` | Validator extended with a combat section (sprint 2) |

## The generated encounter table

`EchoEncounterData.h/.cpp` is NOT hand-written. It is generated
from the Python directors by `Kit/tools/gen_encounter_data.py`,
which imports the eight `ENCOUNTERS` tables, `combat_fairness.py`
`FAIRNESS`, and `combat.py` `COVER_POINTS`, and emits plain member
assignment (not aggregate initialisation, so nothing depends on
USTRUCT aggregate rules). Re-run it after any combat director
change:

```bash
python3 Kit/tools/gen_encounter_data.py   # from the repo root
python3 Content/Python/echo_kit/cpp_validate.py
```

Two things the generator had to know, because the directors are
not uniform:

- **27 encounters key the middle difficulty "standard", not
  "normal".** `difficulty.py` keeps "standard" as an alias for
  "normal" only; the generator reads `waves["normal"]` with a
  fallback to `waves["standard"]`.
- **The 10 oldest encounters (systems_deep) predate per-encounter
  detection data**: `detection` is `None`, and `checkpoint` /
  `cover` are missing entirely. The generator falls back to the
  `combat.py` globals (range 2000 cm, half-angle 55 deg) and
  `NAME_None` / empty cover. The director treats those enemies as
  position-unknown (see below).

## What each class owns

### AEchoWeapon
- The 14-weapon registry, exact values from `weapons.py`: Josh's
  pistol 34 / squad rifle 50 / Rivers' pistol 50 are the
  `combat.py` shooter profiles, unchanged; the 11 new weapons
  (FAR rifle, flare gun, crowbar, smoke canister, squad pistol,
  flashlight, squad knife, binoculars, FAR shotgun, lockpick set,
  fireman's axe) carry their registry damage / range / ammo /
  unlock beat.
- Ammo: magazine size from the registry, scaled by difficulty
  (Story x2, Hard x0.75 floored at 1, infinite stays infinite).
  `Fire()` spends one round; `Reload()` refills to the effective
  magazine.
- Non-lethal mode: firearms never support it (enabling it logs a
  warning and stays lethal); melee and tools do. A tool still
  deals 0 damage — non-lethal for a tool means distraction /
  light, never a kill.
- Fire rate: the Python directors have **no** swing/fire rate per
  weapon, so the class carries a per-kind default (melee 0.6 s,
  firearm 0.25 s, tool 1.0 s) as an editable property. That is a
  design value, not a mirror.
- The mesh is a `UStaticMeshComponent` assigned in the editor.
  Null is fine — the weapon still functions, it is just
  invisible. No firing animation, muzzle / tracer / impact
  effects, or sound yet (laptop steps).

### AEchoEncounterDirector
- The encounter state machine: Inactive -> Active -> Cleared, or
  Active -> Failed. **Being seen resets the beat, never a death.**
  The fail state broadcasts `OnEncounterFailed` with the
  checkpoint beat; the fail-state listener owned by the game mode
  (`UEchoFailStateListener`, code sprint 5, ECHO-CODE-7) replays
  the checkpoint — see `Docs/cpp-failstate.md`.
- Waves: firefights spawn the first wave at cover and the next
  wave when the previous one is cleared. Stealth encounters have
  empty waves and spawn **one** patrolling agent — the fiction's
  single agent. Spider / elevator kinds spawn no enemies: the
  spider is a hide and the elevator is timed waves, and both stay
  set-piece logic in the directors until the set-piece code
  sprint.
- Detection, mirroring `combat.py` `Detection` exactly:
  suspicion 45 %/s while seen (scaled by difficulty), 6 %/s decay
  while hidden, thresholds 30 / 60 / 100 -> suspicious / alerted /
  hunting. Sight is range + cone + a line trace (the Python takes
  `los_blocked` from the director; here the trace IS the line of
  sight). Cover hides the player. Noise is discrete events (glass
  40, trip 25, gunshot 100) plus one design value: sprinting is
  25/s of noise to enemies in range (the trip magnitude).
- Fairness: the spec's own VisibleCue / WarningSeconds /
  EscapeRoute, exposed for the HUD. Warnings are design-time
  values; the QA cases (CF7-01, CD7 family) verify them in PIE.
- Enemies: spawned at the spec's cover points (cycling when a
  wave has more enemies than points), facing the player at spawn.
  When `EnemyClass` is unset, enemies are tracked as data-only
  entries at their cover points and detection still runs from
  those positions. Set `EnemyClass` to `AEchoEnemy` (code sprint
  3) and the director spawns real enemies with the patrol
  component and the AI controller. The 10 oldest encounters have
  no cover data: those enemies are position-unknown and cannot
  see the player until the level design places them — a level
  step, not a code ticket.
- Enemy health is the difficulty-scaled value (100 base, Story 75,
  Hard 125, rounded as `difficulty.py` does). Enemy damage to the
  player is NOT applied: there is no player health system yet,
  and the fail state is a reset, never a death.

### UEchoCombatComponent
- Equip / unequip: spawns an `AEchoWeapon` from the registry and
  attaches it to the character's `hand_r` socket, falling back to
  the mesh root when the socket does not exist (the template
  mannequin has it; a custom mesh may not).
- Attack, rate-limited by the weapon's `FireIntervalSeconds`.
  Melee is a sphere sweep in front of the character (radius half
  the weapon's range, centred half a range ahead — so every hit
  is within range for the takedown check). Ranged is a line trace
  from the camera along its forward vector, out to the weapon's
  range. A shot reports noise 100 to the active director.
- Damage: when the hit actor is an enemy of an active encounter
  director, the damage goes through the director (so waves
  advance and the fail state stays consistent); otherwise it goes
  through `UGameplayStatics::ApplyDamage`.
- Non-lethal takedowns: when non-lethal mode is on and the weapon
  supports it (melee only in practice — firearms refuse it), a
  melee hit within range calls the takedown path instead of dealing
  damage. The takedown knocks the enemy out in place (code sprint
  5, ECHO-CODE-6 — see `Docs/cpp-failstate.md`): the body stays in
  the world, stops patrolling and detecting, and counts as cleared
  for its wave.
- Tools: using a tool consumes one charge and broadcasts
  `OnToolUsed`, then applies the tool's fiction effect through
  the director (code sprint 8, ECHO-CODE-5 remainder — see
  `Docs/cpp-tools-companions.md`): a flare pulls a patrol
  toward the light, smoke drops sight lines to 800 cm, the
  flashlight reveals patrol routes to the HUD, binoculars spot
  the nearest patrol route, and the lockpick opens a locked
  door after a 3 s hold.

### AEchoCharacter wiring (sprint 2)
- `CombatComponent` created in the constructor; `AttackAction`
  (a seventh `Input Action`, same pattern as the other six)
  bound in `SetupPlayerInputComponent` to `AttackPressed()`,
  null-guarded like every other binding.
- `StartingWeaponId` (default: none) + `EquipDefaultWeapon()`,
  called in `BeginPlay`. Nothing hard-equips a weapon before its
  unlock beat: `josh_pistol` unlocks at J08.1, and the unlock
  system equips weapons at their beats through the component.
  A Blueprint child can set a starting weapon for a later chapter.

## How an encounter flows at runtime

1. The level places one `AEchoEncounterDirector` per encounter
   (EncounterId set in the editor, e.g. `CE7_hub_icehouse`) and
   calls `BeginEncounter()` when the beat starts.
2. The director loads the spec from the generated table, spawns
   wave 0 at the spec's cover points, and broadcasts
   `OnEncounterStarted`.
3. Every tick, each living enemy of the active wave runs detection
   against the player (range + cone + line trace; cover hides;
   sprinting is loud). Suspicion crosses 30 / 60 / 100 and the
   alert level follows; at 100 the director broadcasts
   `OnEncounterFailed` with the checkpoint beat.
4. The player attacks through the combat component. A hit on a
   director enemy goes through `ApplyDamageToEnemy`; a dead wave
   spawns the next one (`OnWaveCleared`); the last wave cleared
   broadcasts `OnEncounterCleared`. A stealth encounter clears
   when its single agent is down — or when the beat director calls
   `MarkBeatComplete()` (the beat completes without a fight).
5. The HUD reads `GetFairness()` for the visible cue, the warning
   seconds, and the escape route.

## First compile (Hunter's laptop)

Same steps as code sprint 1 (`Docs/cpp-module.md`), plus:

1. Pull the repo (this commit is local-only on the VM until the
   next bundle/push).
2. Open `ECHO.uproject` in Unreal Engine 5.8 and build the
   `ECHOEditor` target. Fix whatever UBT/UHT reports, starting
   with "Lines to check first" below.
3. In the editor, create the seventh `Input Action` the character
   expects (Attack, boolean) and assign it on a Blueprint child
   of `AEchoCharacter` alongside the other six. Suggested binding:
   left mouse button — but pick what feels right and note it.
4. Place one `AEchoEncounterDirector` per encounter in the
   levels that have them (or one per level, calling
   `BeginEncounterById` per beat). Set `EnemyClass` only when the
   enemy pawn class exists — until the AI sprint, leave it unset
   and the director tracks enemies as data.
5. Run the validator: `python3 Content/Python/echo_kit/cpp_validate.py`
   (no Unreal needed; checks the module, the header/.cpp pairs,
   the 14-weapon registry, the 72-spec / 72-cover-point generated
   table, and the TODO ticket format).

## Lines to check first

These are the lines the author is least sure will compile as
written in UE 5.8 (no toolchain here to verify). Check them before
anything else if the first build fails:

1. `Source/ECHO/Public/EchoCombatTypes.h` — `UENUM` values
   `StealthToFirefight`, `Story` / `Normal` / `Hard` as enum member
   names, and the `namespace EchoCombat` with `constexpr float`
   members inside a header that also has UHT-generated code.
   Legal C++ identifiers; UHT should accept them, but confirm no
   name-mangling surprise (same class of risk as sprint 1's
   `S1a`/`S1b` enum members).
2. `Source/ECHO/Public/EchoCombatTypes.h` — `TArray<int32>` and
   `TArray<FName>` as `UPROPERTY` members of `FEchoEncounterSpec`,
   and `FEchoEncounterFairness` nested as a `UPROPERTY` struct
   member. TArray properties are supported, but confirm the
   generated code accepts the nested struct (if not, split the
   fairness fields out of the struct).
3. `Source/ECHO/Private/EchoEncounterData.cpp` — `Spec.StoryWaves
   = {};` and `Spec.CoverPoints = {};` (empty braced assignment
   to a `TArray`). Valid C++ for a TArray, but if UBT rejects it,
   assign `TArray<int32>()` / `TArray<FName>()` instead.
4. `Source/ECHO/Private/EchoEncounterData.cpp` — the generated
   file is 2,170 lines with 72 spec blocks; if UHT is slow on it,
   that is the file to split (one file per encounter family).
5. `Source/ECHO/Private/EchoEncounterDirector.cpp` —
   `TActorIterator<AEchoEncounterDirector>` in
   `FindOwningDirector` and `UEchoCombatComponent::FindActiveDirector`.
   The standard 5.x pattern with `EngineUtils.h` included; verify
   the include resolves (it comes via `EngineUtils.h`, not
   `Engine/World.h`).
6. `Source/ECHO/Private/EchoEncounterDirector.cpp` —
   `World->SpawnActor<APawn>(EnemyClass, Location, Rotator,
   Params)` with a `TSubclassOf<APawn>`. `SpawnActor` takes a
   `UClass*`; a `TSubclassOf` converts implicitly, but confirm
   the template deduction picks the `UClass*` overload and not
   the `TSubclassOf<AActor>` one.
7. `Source/ECHO/Private/EchoCombatComponent.cpp` —
   `World->SweepMultiByChannel(Hits, Centre, Centre, FQuat::Identity,
   ECC_Pawn, FCollisionShape::MakeSphere(...), QueryParams)` with
   Start == End (a zero-length sweep = an overlap test). Valid as
   far as the author knows; if the engine asserts on a zero-length
   sweep, switch to `OverlapMultiByChannel`.
8. `Source/ECHO/Private/EchoCombatComponent.cpp` —
   `Mesh->DoesSocketExist(TEXT("hand_r"))` on a
   `USkeletalMeshComponent`. The method exists on
   `USkinnedMeshComponent`; confirm the name is not
   `DoesSocketExist` vs `HasSocket` in 5.8.
9. `Source/ECHO/Private/EchoCombatComponent.cpp` —
   `UGameplayStatics::ApplyDamage(Target, Damage, Instigator,
   GetOwner(), UDamageType::StaticClass())`. Standard; verify the
   `UDamageType` include resolves (it comes via
   `Kismet/GameplayStatics.h` / `Engine/DamageEvents.h` — if not,
   include `GameFramework/DamageType.h` explicitly).
10. `Source/ECHO/Public/EchoCharacter.h` — `FName
    StartingWeaponId` with no default value in the header (it
    defaults to `NAME_None` via FName's default constructor).
    Confirm no UHT complaint about an uninitialised `UPROPERTY`
    `FName` (sprint 1's `TObjectPtr` properties default to
    `nullptr` the same way).
11. `Source/ECHO/Private/EchoEncounterDirector.cpp` —
    `FMath::Acos(FMath::Clamp(...))` for the cone check and
    `FVector::GetSafeNormal2D()` on a possibly zero vector (when
    the player stands exactly on the enemy). `GetSafeNormal2D`
    returns zero for a zero vector, and `Acos(0)` is 90 deg — the
    check then fails safe (not seen), which is the intended
    behaviour, but confirm no NaN path.
12. `Source/ECHO/Public/EchoCombatComponent.h` —
    `TSubclassOf<AEchoWeapon> WeaponClass` initialised in the
    constructor to `AEchoWeapon::StaticClass()`. The header only
    forward-declares `AEchoWeapon`; the assignment lives in the
    .cpp (which includes `EchoWeapon.h`), so UHT never sees the
    incomplete type in the header — confirm that is enough.

## What is NOT in C++ yet

- Enemy AI movement / patrols — now in C++ (code sprint 3, see
  `Docs/cpp-ai.md`): `AEchoEnemy`, `UEchoPatrolComponent`,
  `AEchoEnemyAIController`, and the generated 98-route patrol
  table. The follow / escort / courier behaviours stay Python.
- The encounter fail-state listener — the game mode owns
  `UEchoFailStateListener`, which hears `OnEncounterFailed` and
  replays the checkpoint beat (code sprint 5, ECHO-CODE-7 — see
  `Docs/cpp-failstate.md`).
- The non-lethal takedown target state — the director knocks the
  enemy out in place; the incapacitated pose / ragdoll is still
  an animation step for the laptop (code sprint 5, ECHO-CODE-6 —
  see `Docs/cpp-failstate.md`).
- Tool effects on the director (flare pulling a patrol, smoke
  dropping sight lines) — done in code sprint 8 (ECHO-CODE-5
  remainder — see `Docs/cpp-tools-companions.md`): the
  component dispatches by tool id and the director applies
  the effect.
- Cinematics / set pieces / camera rails — in C++ since code
  sprint 10: the cinematic + set-piece directors (see
  `Docs/cpp-cinematics.md`).
- Menus / UMG save-slot screens — the save/load menu + HUD +
  pause menu code-behind are in C++ since code sprints 11 / 13
  (see `Docs/cpp-hud-menus.md`, `Docs/cpp-pause-savewriter.md`);
  the widget layouts themselves are still a designer step, and
  `menus.py` still holds the 8-screen spec.
- Timeline Sight (hold-breath input) — in C++ since code sprint
  6 (input, movement slow, headache drain — see
  `Docs/cpp-movement.md`). Noise propagation beyond the
  director's discrete events, cover/lean — still not in C++.
- The Python JSON save <-> C++ USaveGame converter — done in
  code sprint 4 (see `Docs/cpp-save-converter.md`).
- The full mantle vault is done in code sprint 6 (see
  `Docs/cpp-movement.md`): detection + code-driven vault
  interpolation over the ledge.

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Design-doc Q1–Q10, Miami High name,
save-Ava/Isabella branching, and ending-lens gating are still
Hunter's calls. No 1939 Germany content. No fixed point is touched
by any C++ here — the encounter director never stages a kill the
story forbids (the flare gun and smoke canister cannot kill, no
weapon is ever offered on a fixed-point beat, and the fail state
is a reset, never a death).
