# ECHO C++ Enemy AI — Code Sprint 3 (Nov 22, 2026)

The third real C++ in the project. Code sprint 1 built the core
module (character, interaction, game mode, save v6, time-travel
manager); code sprint 2 built combat (weapons, the encounter
director, the combat component). This sprint builds enemy AI in
C++: the enemy pawn, the patrol component, and the AI controller —
the runtime mirror of the Python patrol and combat directors
(`patrols.py`, `combat.py`, `combat_fairness.py`).

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact
lines the author is least sure about. The same applies to code
sprints 1–2 (see `Docs/cpp-module.md` and `Docs/cpp-combat.md`);
compile all three together.

## Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoEnemy.h` + `Private/EchoEnemy.cpp` | `AEchoEnemy` — the enemy pawn (health, speeds, perception values, damage reporting to the director) |
| `Source/ECHO/Public/EchoPatrolComponent.h` + `Private/EchoPatrolComponent.cpp` | `UEchoPatrolComponent` — route following: waypoints, pause, loop / pingpong / once, investigate detours, return to route |
| `Source/ECHO/Public/EchoEnemyAIController.h` + `Private/EchoEnemyAIController.cpp` | `AEchoEnemyAIController` — the pure C++ state machine: Patrol / Investigate / Chase / Return |
| `Source/ECHO/Public/EchoPatrolData.h` + `Private/EchoPatrolData.cpp` | **Generated** patrol table (all 98 routes) — see below |
| `Source/ECHO/Public/EchoCombatTypes.h` (extended) | `EEchoPatrolMode` (loop / pingpong / once) and `EchoCombat::AlertRunSpeed` (500 cm/s, settings.py T1_RUN_SPEED) |
| `Source/ECHO/Public/EchoEncounterDirector.h` + `Private/EchoEncounterDirector.cpp` (wired) | Director gains `PatrolRouteId`, the per-enemy stimulus record, and the four per-enemy getters the controller reads |
| `Kit/tools/gen_patrol_data.py` | Generator for the patrol data table |
| `Content/Python/echo_kit/cpp_validate.py` | Validator extended with an AI section (sprint 3) |

## The generated patrol table

`EchoPatrolData.h/.cpp` is NOT hand-written. It is generated
from the Python directors by `Kit/tools/gen_patrol_data.py`,
which imports `patrols.PATROLS` and runs the deepen3 / deepen4
`register()` calls — the same calls the game runs at import —
and emits plain member assignment (not aggregate initialisation,
so nothing depends on USTRUCT aggregate rules). Re-run it after
any patrol director change:

```bash
python3 Kit/tools/gen_patrol_data.py   # from the repo root
python3 Content/Python/echo_kit/cpp_validate.py
```

Two things the generator had to know, because the directors are
not uniform:

- **The table is 85 bare, 98 registered.** `patrols.PATROLS`
  holds 85 routes; deepen3 adds 7 and deepen4 adds 6 at import.
  The generated table holds the registered 98, and the validator
  checks every route id against the Python table after running
  both `register()` calls.
- **Modes are loop (48) and pingpong (50) only.** No Python
  route uses "once" — the courier's once-route lives in
  `CourierWalk`, not in `PATROLS` — but the component supports
  all three modes, because a level designer may hand one a
  once-route in the editor.

## What each class owns

### AEchoEnemy
- Health: 100 base (`EchoCombat::EnemyHealth`), difficulty-scaled
  by the director at spawn and copied here in
  `SetupForEncounter`. The director owns the health — this pawn
  mirrors it. `TakeDamage` forwards to the director
  (`ApplyDamageToEnemy`), so waves advance and the fail state
  stays consistent, then syncs the local mirror from the
  director's state. An enemy with no director (placed in the
  world, hit outside an encounter) tracks health locally and
  destroys itself at 0 — the only death this class owns.
- Movement speeds: patrol walk comes from the route data
  (Python routes: 60..150 cm/s); `PatrolWalkSpeed` (120) is the
  fallback for an enemy with no route. `AlertRunSpeed` is 500
  (settings.py `T1_RUN_SPEED`). The controller sets
  `MaxWalkSpeed` per state; this class only holds the values.
- Perception values: `DetectionRangeCm` / `DetectionConeDeg`,
  copied from the encounter spec at spawn (2000 cm / 55 deg
  unless the spec says otherwise). The pawn does NOT run its own
  perception — the director computes sight every tick and the
  controller reads the director's suspicion. These values are
  exposed so the editor and the HUD can read what this enemy
  sees with.
- Wiring: `AIControllerClass` is set to
  `AEchoEnemyAIController` in the constructor and `AutoPossessAI`
  is `PlacedInWorldOrSpawned`, so a director-spawned enemy starts
  thinking without the level wiring a controller by hand.
  `SetupForEncounter` is called by the director right after
  spawning, once the enemy is in the director's `Enemies` array.
- The mesh is the `ACharacter` default (the template mannequin
  until a MetaHuman / custom mesh is assigned in the editor).
  No attack animation, no enemy weapon, and no enemy damage to
  the player yet — there is no player health system, and the
  fail state is a reset, never a death.

### UEchoPatrolComponent
- Route following, mirroring `patrols.py` `Patrol.step`
  exactly: walk to the next waypoint, pause there
  (`PauseSeconds`), advance per mode — loop wraps,
  pingpong reverses direction at the ends, once stops at the
  last waypoint and fires `OnPatrolFinished`.
- One deliberate divergence from the Python: the Python patrol
  starts at `waypoints[0]`; this component starts at the
  **nearest** waypoint, because the enemy spawns at a cover
  point, not on the route. Starting at `waypoints[0]` would walk
  the enemy across the map to the route's first point.
- Movement goes through the owner's AI controller
  (`MoveToLocation` with the arrival distance as the acceptance
  radius), so the engine's pathfinding steers around obstacles
  instead of the component pushing the pawn through walls.
  Arrival is polled each tick by distance, plus the controller's
  move status going idle (trusted only after a 0.25 s grace, so
  a request still starting up is not misread as finished). A
  failed move request is treated as arrived on the next tick,
  rather than standing still forever.
- Investigate detours: `InvestigateAt(Location)` leaves the
  route, walks to the location, waits `InvestigateWaitSeconds`
  (3 s), then fires `OnInvestigateComplete` and stops — the
  controller decides the next move. `ReturnToPatrol` walks to
  the nearest waypoint and resumes the route, firing
  `OnReturnedToPatrol` on arrival.
- `bAutoStartPatrol`: a placed enemy with editor waypoints
  starts patrolling from `BeginPlay`. A director-spawned enemy
  gets its route later, via `SetRoute` + `StartPatrol`, so the
  auto-start is a no-op for it at `BeginPlay`.
- What it does NOT own: the routes (generated data), the state
  machine (the controller), or detection (the director). The
  follow / escort / courier behaviours in `patrols.py`
  (`Follow`, `Escort`, `CourierWalk` — companions and the
  courier, not enemies) stay Python until a later code sprint.

### AEchoEnemyAIController
- The state machine: Patrol / Investigate / Chase / Return.
  Transitions are driven by the director's alert level, read
  every tick through the four per-enemy getters
  (`GetEnemyAlertLevel`, `GetEnemySuspicion`,
  `GetEnemyLastStimulusLocation`, `GetEnemyHealth`):
  - Calm -> Patrol (via Return when off-route).
  - Suspicious (30) -> Investigate: walk to the last stimulus
    (where the player was last seen, or the noise most recently
    heard) and look around. Chase never steps down to
    Investigate — an enemy that was running at the player does
    not slow to a walk because suspicion dipped under 60.
  - Alerted (60) / Hunting (100) -> Chase: run at the player
    (`AlertRunSpeed`), re-pathed every 0.5 s because the player
    moves. At 100 the director fires the fail state, so a Chase
    at Hunting is brief by design.
  - Calm again while off-route -> Return: walk to the nearest
    waypoint and resume the route.
- Speeds per state: Patrol uses the route speed, Investigate
  and Return walk (`PatrolWalkSpeed`), Chase runs
  (`AlertRunSpeed`). The controller sets `MaxWalkSpeed` on the
  enemy's movement component on each state entry.
- A Behaviour Tree can replace this later if Hunter prefers
  one: the states map 1:1 onto BT tasks (patrol / investigate /
  chase / return) and the director's alert level is the
  blackboard key. Nothing else in the game reads the
  controller's state — the HUD reads the director — so the swap
  is contained here.

### The director wiring (sprint 3)
- `PatrolRouteId` (new, `EditAnywhere`): a route id from the
  generated patrol table, set in the editor per encounter
  placement. `NAME_None` = no route: the enemy stands at its
  cover point, as in sprint 2. The encounter spec does not
  carry a route, because a route belongs to a place, not to a
  fight — the same encounter id can be placed on different
  maps with different routes.
- `FEchoEnemyState` gains `LastStimulusLocation` /
  `LastStimulusTime`: where the player was last seen, or the
  noise most recently heard, and when. Written by the director
  in `UpdateEnemyDetection` (seen) and `ApplyNoiseToEnemy`
  (heard); read by the controller when it investigates.
- `SpawnWave` now calls `SetupForEncounter` on a spawned
  `AEchoEnemy` once it is in the `Enemies` array. A pawn of
  another class keeps the sprint-2 behaviour (data tracking
  only). `EnemyClass` unset still means data-only tracking.
- The 10 oldest encounters still have no cover data: those
  enemies are position-unknown and cannot see the player until
  the level design places them. That placement is a level step,
  not a code ticket — the enemy pawn class now exists, so a
  placed `AEchoEnemy` with a patrol route works as soon as the
  level gives it one.

## How an encounter flows at runtime (AI)

1. The level places one `AEchoEncounterDirector` per encounter
   and sets `EncounterId`, `EnemyClass` (`AEchoEnemy` or a
   Blueprint child of it), and `PatrolRouteId` (a route from
   the generated table, or none).
2. `BeginEncounter()` spawns wave 0. Each spawned enemy is an
   `AEchoEnemy`, auto-possessed by an
   `AEchoEnemyAIController`, with the patrol component loaded
   with the route and patrolling.
3. Every tick the director runs detection per enemy (range +
   cone + line trace; cover hides; sprinting is loud) and the
   controller reads the alert level: Calm patrols, Suspicious
   investigates the last stimulus, Alerted / Hunting chases.
   At 100 the director broadcasts `OnEncounterFailed` with the
   checkpoint beat — a reset, never a death.
4. The player attacks through the combat component. A hit on a
   director enemy goes through `ApplyDamageToEnemy`; the
   enemy's own `TakeDamage` forwards there too, so a hit that
   arrives by any path (line trace, sweep, radial damage)
   counts once, in the director. A dead wave spawns the next
   one; the last wave cleared broadcasts `OnEncounterCleared`.
5. The HUD reads `GetFairness()` for the visible cue, the
   warning seconds, and the escape route — unchanged from
   sprint 2.

## First compile (Hunter's laptop)

Same steps as code sprints 1–2 (`Docs/cpp-module.md`,
`Docs/cpp-combat.md`), plus:

1. Pull the repo (this commit is local-only on the VM until the
   next bundle/push).
2. Open `ECHO.uproject` in Unreal Engine 5.8 and build the
   `ECHOEditor` target. Fix whatever UBT/UHT reports, starting
   with "Lines to check first" below.
3. In the editor, create a Blueprint child of `AEchoEnemy`
   (assign a mesh — the template mannequin until a MetaHuman
   exists) and set it as `EnemyClass` on an encounter
   director, with a `PatrolRouteId` from the generated table
   (e.g. `hub_wall_patrol`). Place the director in a level
   that has a NavMeshBoundsVolume covering the patrol route —
   without nav data, `MoveToLocation` fails and the enemy
   treats each waypoint as arrived (it stands still and the
   patrol advances waypoint by waypoint without moving).
4. Run the validator: `python3 Content/Python/echo_kit/cpp_validate.py`
   (no Unreal needed; checks the module, the header/.cpp pairs,
   the 14-weapon registry, the 72-spec / 72-cover-point
   generated table, the 98-route generated patrol table, the
   AI class declarations and director wiring, and the TODO
   ticket format).

## Lines to check first

These are the lines the author is least sure will compile as
written in UE 5.8 (no toolchain here to verify). Check them before
anything else if the first build fails:

1. `Source/ECHO/Private/EchoPatrolComponent.cpp` —
   `Owner->GetInstigatorController()` on an `AActor` to get the
   `AAIController`. `GetInstigatorController` exists on `AActor`
   (it returns the controller of the instigator pawn); for a
   pawn it returns its own controller. If UBT complains,
   cast the owner to `APawn` first and call
   `GetController()` on it instead.
2. `Source/ECHO/Private/EchoPatrolComponent.cpp` —
   `Controller->GetMoveStatus()` returning
   `EPathFollowingStatus::Idle`. `GetMoveStatus` exists on
   `AAIController` (it forwards to the path following
   component); confirm the enum value name is `Idle` in 5.8
   and not `EPathFollowingStatus::Idle` under a different
   spelling.
3. `Source/ECHO/Private/EchoPatrolComponent.cpp` —
   `Controller->MoveToLocation(Target, ArriveDistance)` with
   only two arguments. The rest are defaults in 5.x; confirm
   the defaulted parameters (acceptance radius, stop on
   overlap, use pathfinding) still have defaults in 5.8 and
   the call is not ambiguous with the `FAIMoveRequest`
   overload.
4. `Source/ECHO/Private/EchoEnemyAIController.cpp` —
   `MoveToActor(Player, 150.0f)` with two arguments. Same
   default-parameter question as (3).
5. `Source/ECHO/Private/EchoEnemyAIController.cpp` —
   `PatrolComponent->OnInvestigateComplete.AddDynamic(this,
   &AEchoEnemyAIController::HandleInvestigateComplete)` where
   the delegate is `DECLARE_DYNAMIC_MULTICAST_DELEGATE` with
   no parameters and the handler is a `UFUNCTION()` with no
   parameters. Confirm a no-parameter dynamic multicast
   delegate binds the same way as the director's one-parameter
   delegates (sprint 2 pattern).
6. `Source/ECHO/Public/EchoEnemy.h` — `AIControllerClass =
   AEchoEnemyAIController::StaticClass()` in the constructor,
   where the header only forward-declares
   `AEchoEnemyAIController` and the assignment lives in the
   .cpp (which includes `EchoEnemyAIController.h`), so UHT
   never sees the incomplete type in the header — the same
   shape as sprint 2's `WeaponClass` assignment (see
   `Docs/cpp-combat.md` line 12). Confirm that is enough.
7. `Source/ECHO/Public/EchoEnemy.h` —
   `virtual float TakeDamage(float, FDamageEvent const&,
   AController*, AActor*) override`. The signature must match
   `AActor::TakeDamage` exactly; confirm the parameter types
   (`FDamageEvent const&`, not `const FDamageEvent&` — same
   type, different spelling) and that the `override` is
   accepted.
8. `Source/ECHO/Public/EchoPatrolData.h` (generated) — the
   header declares a plain struct `FEchoPatrolRoute` and a
   plain struct `FEchoPatrolData` with static methods, and the
   .cpp defines them. Same shape as the generated
   `EchoEncounterData.h/.cpp` (sprint 2), but confirm UHT is
   happy with a generated header that has no `USTRUCT` /
   `UCLASS` in it at all.
9. `Source/ECHO/Private/EchoEnemy.cpp` —
   `Director->Enemies.IsValidIndex(InEnemyIndex)` and
   `Director->Enemies[InEnemyIndex].Health` — reading the
   director's public `UPROPERTY` `TArray<FEchoEnemyState>`
   from another class. `FEchoEnemyState` is declared in the
   director header, which the .cpp includes; confirm no
   incomplete-type complaint (the struct is fully declared
   there, not forward-declared).
10. `Source/ECHO/Private/EchoEncounterDirector.cpp` —
    `World->SpawnActor<APawn>(EnemyClass, ...)` followed by
    `Cast<AEchoEnemy>(Enemy.SpawnedActor)`: `SpawnActor`
    returns the spawned pawn; the cast is a normal
    `Cast<>` on an `APawn*`. Confirm no template-deduction
    surprise from the `TSubclassOf<APawn>` argument (same
    call as sprint 2, unchanged).
11. `Source/ECHO/Public/EchoEnemyAIController.h` —
    `DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(
    FOnAIStateChanged, EEchoAIState, NewState)` where
    `EEchoAIState` is a `UENUM(BlueprintType)` declared in the
    same header above the delegate. Confirm UHT accepts an
    enum type as a dynamic delegate parameter (the director's
    `FOnEnemyAlertChanged` does the same with
    `EEchoAlertLevel` in sprint 2).
12. `Source/ECHO/Private/EchoPatrolComponent.cpp` —
    `FVector::DistSquared2D` and `FVector::Dist2D` — standard
    `FVector` static helpers; confirm both exist in 5.8 (they
    do in 5.x, but the names are easy to mistype under no
    compiler).

## What is NOT in C++ yet

- The non-lethal takedown target state — the director knocks
  the enemy out in place; the incapacitated pose / ragdoll is
  still an animation step for the laptop (code sprint 5,
  ECHO-CODE-6 — see `Docs/cpp-failstate.md`).
- The encounter fail-state listener — the game mode owns
  `UEchoFailStateListener`, which hears `OnEncounterFailed` and
  replays the checkpoint beat (code sprint 5, ECHO-CODE-7 — see
  `Docs/cpp-failstate.md`).
- Tool effects on the director (a flare pulling a patrol
  toward the light, smoke dropping sight lines to 800 cm) —
  done in code sprint 8 (ECHO-CODE-5 remainder — see
  `Docs/cpp-tools-companions.md`).
- The follow / escort / courier behaviours (`Follow`,
  `Escort`, `CourierWalk` in patrols.py — companions and the
  courier, not enemies) — done in code sprint 8 as
  `UEchoCompanionComponent` (see
  `Docs/cpp-tools-companions.md`).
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
by any C++ here — the AI never stages a kill the story forbids
(the fail state is a reset, never a death, and the enemy never
damages the player).
