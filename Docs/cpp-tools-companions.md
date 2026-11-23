# ECHO — tool effects + companion behaviours in C++ (code sprint 8, ECHO-CODE-5 remainder)

Closes the ECHO-CODE-5 remainder: the tools the Python directors
define now act on encounters through the director, and the
follow / escort / courier behaviours from `patrols.py` now run
as a real component. The enemy AI pawn + patrol movement half
of ECHO-CODE-5 was code sprint 3 (`Docs/cpp-ai.md`).

**NOT compiled.** There is no Unreal toolchain on this VM, so
nothing here has been through UBT/UHT. The 12 lines least sure
to compile are at the bottom — check those first on Hunter's
laptop.

## What was built

### Tool effects — `AEchoEncounterDirector` + `UEchoCombatComponent`

The five tools in the `weapons.py` registry (kind `"tool"`,
damage 0 — they cannot kill) now do their fiction, all through
the director, never around it. `UEchoCombatComponent::UseTool`
dispatches by registry id; a tool that cannot act spends no
charge and starts no cooldown, and an unknown tool id logs a
warning instead of silently doing nothing.

| Tool | Effect (director path) | Charge |
|---|---|---|
| `flare_gun` (range 1500, 3) | `Director->ApplyFlare` at a point a full range ahead of the player. Every living enemy within 1500 cm has suspicion raised to at least 30 (Suspicious) and its last stimulus set to the flare — the AI controller walks there to investigate, away from Josh, "for one crossing". Never lowers suspicion, never pushes an enemy to Hunting on its own (30 is Suspicious, not 100). | 1 flare |
| `smoke_canister` (range 800, 2) | `Director->ApplySmoke` at the player's feet. Adds a smoke cloud (radius 800 cm, lasts 20 s). While it lasts, any sight line starting or ending inside a cloud is capped at 800 cm (`GetEffectiveSightRange`, used by `CanEnemySeePlayer`). Smoke never touches hearing — the noise range checks use the plain difficulty range. | 1 canister |
| `flashlight` (range 1000, infinite) | Toggles `bFlashlightOn` and broadcasts `OnFlashlightToggled`. The beam itself is a HUD / Blueprint effect — the flag is the hook it reads to reveal patrol routes. It never runs out and never deals damage. | none |
| `binoculars` (range 3000, infinite) | `UseBinoculars` finds the nearest living enemy within 3000 cm through the active director and broadcasts `OnRouteSpotted` with that encounter's `PatrolRouteId` and the enemy's location — "read a patrol route from 30 m out". No patrol in range means no read: the tool does not act and spends nothing. | none |
| `lockpick_set` (range 800, infinite) | A 3 s hold on whatever the interaction component is focused on (`GetFocusedInteractable`). On completion it broadcasts `OnLockpickComplete` with the captured target — the quest / interaction director opens the door, this component never opens anything itself. `CancelLockpick` stops a running hold. No focused interactable means no pick. | none |

Constants live in `EchoCombat` (`EchoCombatTypes.h`): smoke
sight 800 / radius 800, flare range 1500, flare suspicion floor
30, binocular range 3000, lockpick 3 s — all `weapons.py`
verbatim. Two design values, flagged here because the Python
directors do not define them:

- **Smoke duration 20 s.** The Python gives no duration; the
  fiction is "for the crossing", so 20 s covers a crossing with
  margin and then clears. Clouds expire in the director's Tick
  (which runs even when the encounter is not active) and clear
  in `ResetEncounter`.
- **Flare suspicion floor 30.** The Python says the flare "pulls
  a patrol toward the light"; 30 is the Suspicious threshold, so
  the existing controller investigates. Anything higher would
  risk a chase; anything lower would do nothing.

One discrepancy found while reading the Python: the smoke
canister's own note (`weapons.py`) says sight drops to **800
cm**, but the J13.2 smoke-waypoint notes (`combat_deep2.py`,
`combat_deep3.py`) say **1800 cm**. The director uses 800 cm —
the tool's own definition wins, and the deepening notes read as
stale design notes for that beat's smoke (which predates the
canister). Reconcile in the Python if the beat is meant to be
thicker smoke; the C++ follows the tool.

### Companion behaviours — `UEchoCompanionComponent`

One component, three modes, mirroring `patrols.py` Follow /
Escort / CourierWalk exactly. The modes share the movement
plumbing (an AI controller `MoveToLocation`, arrival polled by
distance plus the controller's idle status after a 0.25 s grace
— the patrol component's choice) and differ only in what they
follow and when they wait.

| Mode | Python mirror | Behaviour |
|---|---|---|
| Follow | `Follow` | Walk toward the leader, re-pathing every 0.5 s as the leader moves; stop inside `StopDistance` (300 cm) and wait. Trial 1 companions Tyler/John walking to their beat marks. |
| Escort | `Escort` | Follow the player; if the player gets further than `MaxDistance` (1200 cm) away, stop and wait instead of teleporting after them — `OnCompanionWaiting` fires and the quest director warns the player. Inside `StopDistance` (250 cm) the status is WithYou. The medic. |
| Courier | `CourierWalk` | Walk the waypoints in order ("once" mode, `COURIER_ROUTE`: bodega -> yard -> service door). If the player falls further than `WaitDistance` (1500 cm) behind, wait at the next waypoint — he will not outrun the player and vanish. Last waypoint fires `OnRouteFinished` and the status becomes Finished. |

Defaults are `patrols.py` verbatim (`EchoCombat` constants):
Follow 220 cm/s, Escort 180 cm/s, Courier 120 cm/s;
`SetMode` applies them and loads `COURIER_ROUTE` for a courier
with no waypoints yet. `GetCourierRoute()` /
`GetMedicRoute()` return the two routes as statics — the medic
route is the Q_LAB_MEDIC.B2 checklist, exposed for the quest
director to use when the medic leads instead of following (the
Escort mode itself follows its leader, not the route). Speed is
applied to the owner's movement component on start, the way the
AI controller sets patrol / chase speeds for enemies.

The leader defaults to the player pawn (`ResolveLeader`, the
director's pattern) when unset. The component owns movement
only: the quest director sets Leader and Mode and calls
`StartCompanion`. Status (`Idle / Following / Waiting /
WithYou / Finished`) is readable for the HUD, and the status
delegates fire only on change.

Setup the laptop needs: attach the component to an NPC pawn
(an `ACharacter` with an AI controller — `AutoPossessAI`, as
`AEchoEnemy` has), set Mode + Leader, and put a
NavMeshBoundsVolume over the route. Without an AI controller
the companion stands still and logs, exactly like the patrol
component — it never teleports.

## What is NOT yet in C++

- Cinematics / set pieces — in C++ since code sprint 10: the
  cinematic + set-piece directors (see
  `Docs/cpp-cinematics.md`). The spider and elevator encounter
  kinds are set-piece logic in the set-piece director.
- Menus / UMG — the save/load menu + HUD code-behind are in C++
  since code sprint 11 (see `Docs/cpp-hud-menus.md`); the HUD
  reads the flashlight flag and the `OnRouteSpotted` broadcast.
  The widget layouts themselves are still a designer step.
- The Timeline Sight visual effect — in C++ since code sprint 14
  (`UEchoTimelineSightEffect` on the character: grade + focused
  interactable highlight + outline material hook).
- The field-rig anchor jump — in C++ since code sprint 9: the
  time-travel manager's `JumpToAnchor` (see
  `Docs/cpp-anchor-jump.md`).
- Movement cancellation for a running lockpick — in C++ since code
  sprint 15: the combat component ticks while a hold runs and
  cancels on mantle / moved 25 cm / unfocused, with
  `OnLockpickCancelled` (see `Docs/cpp-polish-sprint15.md`).
- A flare's light or a smoke cloud's visuals — in C++ since code
  sprint 14 (`UEchoToolEffects` on the director: the flare light
  is spawned from code, the smoke emitter from an assigned
  particle template — see `Docs/cpp-visuals-gameinstance.md`).
  Their audio is in C++ since code sprint 15 (four `USoundBase`
  slots on the director's `ToolEffects` — see
  `Docs/cpp-polish-sprint15.md`) and wired through the audio
  director since code sprint 18 (the four events are
  `SFX_EVENTS` keys now — see
  `Docs/cpp-destruction-vehicles.md` §3); the four sound assets
  and the `.ogg` files behind them are still laptop / audio-pass
  steps.

## First-compile steps (on Hunter's laptop)

1. Pull the commit, open `ECHO.uproject` in Unreal 5.8,
   build the `ECHOEditor` target.
2. Fix whatever UBT/UHT reports, starting with the 12 lines
   below.
3. PIE the flows: equip `flare_gun` and fire it in a stealth
   encounter — the patrolling enemy should turn and walk to
   the flare; pop `smoke_canister` and walk at an enemy inside
   the cloud — it should not see the player past 800 cm;
   equip `binoculars` and use them — the HUD should get a
   route id; focus a locked door, use `lockpick_set`, wait
   3 s — `OnLockpickComplete` should fire with the door.
   Attach `UEchoCompanionComponent` to an NPC pawn in
   Courier mode with a NavMesh over the route — it should
   walk bodega -> yard -> service door and wait when the
   player lags more than 1500 cm behind.
4. Sanity check anytime without Unreal:
   `python3 Content/Python/echo_kit/cpp_validate.py`.

## Lines to check first

1. `EchoEncounterDirector.cpp` — mutating `ActiveSmokeClouds[i].RemainingSeconds` through `operator[]` on the member array in Tick.
2. `EchoEncounterDirector.cpp` — `FVector::Dist2D` in `IsLocationInSmoke` (same call already used in `IsPlayerInCover`).
3. `EchoCombatComponent.cpp` — `ToolId == FName(TEXT("flare_gun"))` and the other four id comparisons.
4. `EchoCombatComponent.cpp` — `Owner->FindComponentByClass<UEchoInteractionComponent>()` in `UseLockpick` (needs the `EchoInteractionComponent.h` include, added).
5. `EchoCombatComponent.cpp` — `SetTimer(LockpickTimerHandle, this, &UEchoCombatComponent::CompleteLockpick, ...)` member-function timer binding (same shape as the `ClearCooldown` binding, proven in earlier sprints).
6. `EchoCompanionComponent.cpp` — `Cast<AAIController>(Owner->GetInstigatorController())` (same shape as the patrol component, flagged the same way in sprint 3).
7. `EchoCompanionComponent.cpp` — `Controller->GetMoveStatus()` returning `EPathFollowingStatus::Idle` (same as the patrol component).
8. `EchoCompanionComponent.cpp` — `Controller->MoveToLocation(Target, AcceptanceRadius)` with two arguments (same as the patrol component).
9. `EchoCompanionComponent.cpp` — `UGameplayStatics::GetPlayerController(GetWorld(), 0)` inside a component (`GetWorld()` on a component).
10. `EchoCompanionComponent.h` — `TObjectPtr<AActor> Leader` as an `EditAnywhere` UPROPERTY.
11. `EchoCombatTypes.h` — the new `constexpr float` blocks in the `EchoCombat` namespace inside a UHT header (the established pattern from earlier sprints, but the new block is larger).
12. `EchoCompanionComponent.h` — static functions returning `TArray<FVector>` by value (`GetCourierRoute` / `GetMedicRoute`); they are not UFUNCTIONs, but confirm UHT is happy with them in the header.
