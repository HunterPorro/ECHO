# ECHO — C++ fail state + non-lethal takedown (code sprint 5, ECHO-CODE-6 + ECHO-CODE-7)

**Status (Nov 22, 2026): written and validator-checked, NOT compiled.**
There is no Unreal toolchain on the build VM, so nothing here has been
through UBT/UHT. The lines least sure to compile are listed at the
bottom — start there on Hunter's laptop.

## What this sprint closes

Two open tickets from the combat and AI sprints:

- **ECHO-CODE-6 — the non-lethal takedown target state.** Until now
  `ApplyNonLethalToEnemy` destroyed the spawned actor: the enemy was
  "out of the fight" by vanishing. Now the enemy is knocked out and
  stays in the world.
- **ECHO-CODE-7 — the fail-state listener.** Until now
  `OnEncounterFailed` broadcast to nobody: the encounter sat in
  Failed state until something else re-armed it. Now a listener
  owned by the game mode hears it and replays the checkpoint beat.

## ECHO-CODE-6: the incapacitated enemy

### The state

An incapacitated enemy is out of the fight but not dead:

- `FEchoEnemyState.bIncapacitated = true`, `bAlive = false`. Every
  loop the director runs — Tick, detection, wave-clear — skips
  `!bAlive`, so the enemy stops detecting, stops counting toward
  the wave, and counts as cleared for it.
- `Health` is left as it was. The enemy was not hurt, it was knocked
  out — zeroing health would have lied about what happened, and the
  pawn's `IsAlive()` would have read dead.
- `Suspicion` is reset to 0 and the alert level to Calm, so nothing
  downstream (the AI controller, the HUD) reads a knocked-out enemy
  as still hunting.
- The actor is **not** destroyed. It stays where it fell.

### The pawn side — `AEchoEnemy::SetIncapacitated()`

- Sets `bIncapacitated`, stops the patrol component
  (`StopPatrol()`), stops any in-progress movement
  (`Controller->StopMovement()` + `StopMovementImmediately()`), and
  logs. Idempotent — calling it twice is safe.
- `IsAlive()` now returns `Health > 0.0f && !bIncapacitated`, so the
  AI controller's Tick (which returns early for a non-alive pawn)
  leaves the knocked-out enemy alone without any controller change.
- `TakeDamage` returns 0 for an incapacitated enemy: a knocked-out
  enemy takes no further damage — it is out of the fight, not a
  target to finish off.
- The fall-down pose / ragdoll is in C++ since code sprint 15:
  `SetIncapacitated` ragdolls the mesh when it has a physics
  asset and pitches it flat by code when it does not (see
  `Docs/cpp-polish-sprint15.md`). A proper fall animation /
  montage is still a laptop step.

### The combat path — `UEchoCombatComponent::TryNonLethalTakedown`

- A takedown on an already-incapacitated enemy is refused (the
  director's `IsEnemyIncapacitated` check): an enemy cannot be
  taken down twice, and the `OnNonLethalTakedown` broadcast stays
  silent for the refused attempt.
- A takedown on a target that is not a director enemy keeps the old
  behaviour (broadcast only) — a director-less enemy has no
  director state to update.

### The director side — `AEchoEncounterDirector::ApplyNonLethalToEnemy`

- Refuses a target that is not an enemy, already dead, or already
  incapacitated (returns false).
- Marks the state, calls `SetIncapacitated()` on an `AEchoEnemy`
  pawn, and runs `CheckWaveCleared()` — a stealth encounter's single
  agent being knocked out clears it, and a firefight wave advances
  when its last enemy is out.
- A data-only enemy (no spawned actor — `EnemyClass` unset) is
  marked the same way. The state is the record; the actor is only
  its body.

## ECHO-CODE-7: the fail-state listener

### Ownership

`UEchoFailStateListener` is a component, owned by the game mode
(`AEchoGameMode::FailStateListener`, created in the game mode
constructor with `CreateDefaultSubobject`). The game mode is the
right owner because the listener is session-scoped — it outlives
any one encounter and any one level — and because the game mode
exists before any level's BeginPlay, so the listener can bind to
every placed director in its own BeginPlay.

### Binding

- `BeginPlay` scans the world for placed `AEchoEncounterDirector`
  actors and binds `OnEncounterFailed` via `AddDynamic`. Placed
  directors exist as actors by the time the game mode's BeginPlay
  runs, even though their own BeginPlay may not have run yet — the
  binding only needs the actor to exist. That ordering is an
  assumption; see "Lines to check first".
- `BindDirector(Director)` is public for a director spawned at
  runtime, after BeginPlay — a level script that spawns a director
  must call it, or the fail state broadcasts to nobody and the
  encounter sits Failed until something else re-arms it.
- Binding the same director twice is harmless: the handler ignores
  a director that is not in Failed state.

### The replay — `ReplayCheckpoint(EncounterId, CheckpointBeat)`

When an encounter fails (suspicion hit 100 — the director's
`TriggerFailState`):

1. **Guard.** A second broadcast for the same failure (a second
   enemy hitting 100 in the same tick, or the same failure
   broadcast twice) is a no-op: `bReplaying` blocks a replay
   already running, and the handler returns false when the
   director is no longer in Failed state.
2. **Restore the player first.** The player is teleported to the
   checkpoint the director recorded at encounter start
   (`CheckpointPlayerLocation` / `CheckpointPlayerRotation`),
   velocity zeroed first so they do not keep sliding in the
   direction they were sprinting when seen. Restoring first means
   the freshly re-armed encounter never sees the player standing
   where they were caught.
3. **Reset and re-arm.** `BeginEncounterById(EncounterId)` — which
   calls `ResetEncounter` itself — destroys the old enemies and
   spawns a fresh wave 0 at the cover points, suspicion back to
   zero. The re-arm records a **new** checkpoint from the player's
   restored position, so a second failure replays from the same
   place, not from wherever the player ran to.
4. **Count and broadcast.** `FailCount` increments,
   `LastFailedEncounterId` / `LastCheckpointBeat` update, and
   `OnCheckpointReplayed` fires for the HUD ("Seen — back to the
   checkpoint"). The count is a failure count, not a death
   counter: there are no deaths in this game.

### What the checkpoint is

The player's position and rotation at the moment the encounter
began, recorded by the director in `BeginEncounterById` — before
the first wave spawns, so the player is never restored into the
middle of a fight that already started. It is **not** the beat's
trigger centre: the Python directors do not carry a per-beat player
start in the C++ data, so encounter-start position is the honest,
available checkpoint. If the encounter began with no player
character, the checkpoint is zero and the listener re-arms the
encounter without moving the player (and logs that it did).

### The data-only path

When `EnemyClass` is unset there are no spawned actors to destroy
or re-spawn — but the state machine is the same. The fail state
still broadcasts, the listener still resets the encounter state
and teleports the player, and `BeginEncounterById` re-records the
data-only enemies at their cover points. The replay works with no
visible enemies at all.

### What the listener does NOT do

- No autosave on failure. The checkpoint is the encounter start,
  not a save slot — failing does not write a save.
- No damage, no death, no player health. The replay is a reset.
- No HUD itself — `OnCheckpointReplayed` is the hook.

## How a failed encounter flows now (end to end)

1. An enemy's suspicion hits 100 (seen, or noise).
2. The director sets `EncounterState = Failed` and broadcasts
   `OnEncounterFailed(EncounterId, CheckpointBeat)`.
3. The listener (bound since BeginPlay) replays the checkpoint:
   player teleported to the encounter-start position, encounter
   reset and re-armed with the same id, fresh wave 0.
4. The player tries the approach again — with the warning the
   fairness data already gave them (min 3.0 s, design-time).

And a non-lethal takedown:

1. Non-lethal mode on, melee weapon, target in range.
2. The combat component calls `ApplyNonLethalToEnemy`.
3. The enemy is knocked out in place: patrol stopped, movement
   stopped, suspicion zeroed, wave cleared if it was the last
   one. The body stays in the world.

## First compile (on Hunter's laptop)

1. Pull the commit (local only — no push from this VM).
2. Open `ECHO.uproject` in Unreal 5.8; build the `ECHOEditor`
   target.
3. In a level with an encounter director, set `EnemyClass` to a
   Blueprint child of `AEchoEnemy` and `PatrolRouteId` to a route.
4. PIE: walk into the enemy's sight cone until suspicion hits 100
   — the player should teleport back to where the encounter began
   and the encounter should re-arm. Then take an enemy down
   non-lethally — the body should stay where it fell and the wave
   should clear.
5. Sanity check anytime without Unreal:
   `python3 Content/Python/echo_kit/cpp_validate.py`.

## Lines to check first

1. `EchoFailStateListener.h` — the bound handler is `void
   HandleEncounterFailed(FName, FName)` while the replay work
   lives in `bool ReplayCheckpoint(FName, FName)`: a dynamic
   multicast delegate returns void, so the bound function must
   too. If UHT still complains about the split, make
   `ReplayCheckpoint` internal (non-UFUNCTION) instead.
2. `EchoFailStateListener.cpp` — `Player->TeleportTo(Location,
   Rotation)` with two arguments (the `bIsATest` / `bNoCheck`
   defaults). If the overload does not exist in 5.8, use
   `SetActorLocation(..., ETeleportType::TeleportPhysics)` +
   `SetActorRotation` (the fallback already in the function).
3. `EchoFailStateListener.cpp` — `SetActorLocation(Location,
   false, nullptr, ETeleportType::TeleportPhysics)` argument
   order in 5.8.
4. `EchoFailStateListener.cpp` — the BeginPlay binding
   assumption: placed directors must exist as actors when the
   game mode's component BeginPlay runs. If the first PIE run
   shows failures broadcasting to nobody, bind in the game
   mode's `BeginPlay` after a one-frame delay instead (or call
   `BindDirector` from the level Blueprint).
5. `EchoGameMode.cpp` — `CreateDefaultSubobject<UEchoFailStateListener>`
   in an `AGameModeBase` constructor (a component on the game
   mode, not on a pawn). Confirm the component ticks/registers
   and its BeginPlay fires.
6. `EchoEnemy.cpp` — `GetController()->StopMovement()` on a
   pawn whose controller is an `AAIController` (the
   `AController::StopMovement` virtual). If it does not stop the
   path, call `StopMovement()` on the AI controller cast
   instead.
7. `EchoEnemy.cpp` — `UCharacterMovementComponent::StopMovementImmediately()`
   name in 5.8.
8. `EchoEncounterDirector.cpp` — `Cast<AEchoEnemy>(Enemy)` where
   `Enemy` is an `APawn*` and the include is `EchoEnemy.h`
   (already included for `SetupForEncounter`).
9. `EchoEncounterDirector.h` — the new `CheckpointPlayerLocation`
   / `CheckpointPlayerRotation` `UPROPERTY` members on the
   director (plain `FVector` / `FRotator`, no struct).
10. `EchoCombatComponent.cpp` — `Director->IsEnemyIncapacitated(EnemyPawn)`
    called before `ApplyNonLethalToEnemy`: both take `APawn*`,
    so the order is a logic check, not a type check.
11. `EchoEnemy.h` — `IsAlive()` now returns
    `Health > 0.0f && !bIncapacitated`: confirm no other caller
    relied on `IsAlive()` meaning "health above zero" for a
    knocked-out enemy (the AI controller Tick is the only
    caller, and it is the behaviour wanted here).
12. `EchoFailStateListener.cpp` — `FindDirectorById` preferring a
    director in Failed state when two placements share an
    encounter id. Two placements should not share an id; the
    preference is a safety net, not a design.

## What is NOT in C++ yet

- Full mantle vault (ECHO-CODE-2) is done in code sprint 6 (see
  `Docs/cpp-movement.md`): detection + code-driven vault
  interpolation over the ledge.
- Tool effects on the director (ECHO-CODE-5 remainder) — flare
  pulling a patrol, smoke dropping sight lines; done in code
  sprint 8 (see `Docs/cpp-tools-companions.md`): the component
  dispatches by tool id and the director applies the effect.
- Follow / escort / courier behaviours — in C++ since code
  sprint 8: `UEchoCompanionComponent` (see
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
  `Docs/cpp-movement.md`). Noise propagation, cover/lean —
  still not in C++.
- The incapacitated fall-down pose / ragdoll — in C++ since code
  sprint 15: `SetIncapacitated` ragdolls the mesh when it has a
  physics asset, pitches it flat by code when it does not (see
  `Docs/cpp-polish-sprint15.md`). A proper fall animation /
  montage is still a laptop step.
- A beat-level time-travel gate (ECHO-CODE-3) — done in code
  sprint 7: the manager gates on `CompletedBeats`, not chapters
  (see `Docs/cpp-timetravel.md`).
