# Level Loading + Set-Piece State Machines — Code Sprint 12 (Nov 22, 2026)

Two pieces of real C++ that close two long-standing gaps: the anchor
jump finally loads its map, and the four Python-only state machines
in `setpieces.py` are now C++.

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact lines
the author is least sure about.

## Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoLevelLoader.h` + `Private/EchoLevelLoader.cpp` | `UEchoLevelLoader`: jump + load in one call, post-jump map load, return to the previous anchor, load-started / load-finished delegates |
| `Source/ECHO/Public/EchoStateMachines.h` + `Private/EchoStateMachines.cpp` | `UEchoStateMachine` base + `UEchoPortalSurge`, `UEchoBreachRun`, `UEchoTermiteWatch`, `UEchoLockHold` |
| `Source/ECHO/Public/TimeTravelManager.h` + `Private/TimeTravelManager.cpp` | Owns the loader (`LevelLoader`, `bLoadLevelOnJump`); `JumpToAnchor` calls the loader after a successful jump |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `TravelToAnchor`, `GetTimeTravelManager`, `GetSetPieceDirector`; BeginPlay reports a finished load |
| `Source/ECHO/Public/EchoSetPieceDirector.h` + `Private/EchoSetPieceDirector.cpp` | Owns the four machines; `PlayPiece` resets the machine, a machine reset fails its piece |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_levels_statemachines_classes()` section |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-12 marked done |

## Level loading for anchor maps

`UEchoLevelLoader` is a UObject the time-travel manager owns
(`CreateDefaultSubobject`, the same shape as the set-piece
director's convoy chase). The jump still owns the gates and the
headache; the loader only moves the player between levels.

### The flow

`LoadAnchorMap(AnchorId)` — jump AND load, the call level code
makes (or the game mode's `TravelToAnchor`, which finds the
placed manager and calls this):

1. **Gates, reused.** `CanJumpToAnchor` runs the jump gates —
   unknown anchor, no field rig, blackout at headache 100, the
   A5 lock, the entry-state gates. A refusal stops here: nothing
   is loaded, nothing changes. The gates live in exactly one
   place (the manager); the loader reuses them, it does not copy
   them. They run here, *before* the jump adds its +30 headache.
2. **Jump.** `JumpToAnchor` runs (headache +30, the
   `travelled_<anchor>` flag, `CurrentAnchorId` moves,
   `OnAnchorJumped` fires). When the manager's `bLoadLevelOnJump`
   flag is on (the default), the jump itself calls
   `LoadMapForAnchor` at the end — `LoadAnchorMap` then has
   nothing left to load. When the flag is off (a test harness
   that jumps without loading a level), `LoadAnchorMap` loads the
   map itself after the jump.
3. **Load.** `LoadMapForAnchor` records the return anchor (the
   anchor left behind — the manager's `LastStableAnchorId` — and
   its map, or the present map from the save's chapter entry when
   the player came from the present), broadcasts
   `OnLevelLoadStarted` for the HUD loading screen, and calls
   `UGameplayStatics::OpenLevel` with the anchor's `MapName`.

`LoadMapForAnchor` deliberately does **not** re-run the jump
gates: the jump already succeeded and already added +30 headache,
so a jump that landed at headache 100 would refuse its own load
as a blackout if `CanJumpToAnchor` ran again. The gates run once,
in `LoadAnchorMap` / `CanJumpToAnchor`, before the headache is
added. This is the one ordering trap in this sprint — it is
documented here and in the header because it is the easiest
thing to "fix" wrongly later.

A load failure does not undo the jump: the player is in the
anchor, just still standing in the old level, and the log says
so. `JumpToAnchor`'s return value is about the jump, not the
load.

### Coming back

`ReturnToPreviousAnchor()` loads the map the player came from
(the return anchor recorded by `LoadMapForAnchor`, or the present
map). A return is a level load, not a jump — no headache, no
gates (the player already earned the return by jumping there),
and no `travelled_` flag. After a return, the anchor just left
becomes the new return anchor, so the player can jump back again;
the snap-back target (`LastStableAnchorId`) follows the same
bookkeeping as a jump. False + a log line when no return was
recorded (the player never jumped, or already returned).

### The finished signal, and why it is a static

A hard `OpenLevel` destroys the manager and the loader with the
old level, so the pending load and the return anchor live in
process-lifetime statics on the loader class
(`PendingLoadMapName`, `ReturnAnchorId`, `ReturnMapName`). The
new level's game mode calls `NotifyLevelLoaded` from its
`BeginPlay` with the loaded map name; when it matches the pending
load, `OnLevelLoadFinished` fires and the pending load clears.
A non-matching map is a normal level start and does nothing.
The match uses `EndsWith`, because PIE prefixes the map name
(`UEDPIE_0_L_Anchor_Bodega2010`) and a cooked build carries the
package path.

`OpenLevel` returns after travel *starts*, not after the new
level is ready, so the loader never fires the finished delegate
itself — and nothing after the `OpenLevel` call may touch `this`,
because the old level (and the loader) is destroyed. The
cross-level state lives on the GameInstance now (code sprint 14,
`UEchoGameInstance`, wired in `Config/DefaultEngine.ini`); the
statics are only the fallback when a world runs the default
GameInstance — see `Docs/cpp-visuals-gameinstance.md`.
`ClearPendingLoad` clears a pending load without firing anything
(e.g. quit-to-menu mid-load); the return anchor is untouched by it.

Every anchor-map level must place an `ATimeTravelManager` (like
the directors): the new level's game mode finds it with a
`TActorIterator` to report the finished load, and the return
needs a manager in the anchor level to jump back from.

## The four state machines

`UEchoStateMachine` is the common base (phase, reset count, the
`OnMachineReset` delegate, the machine id and checkpoint beat);
each machine adds its own transitions. All four mirror
`setpieces.py` exactly — same phases, same transitions, same
messages (the Python's own words), same reset-to-checkpoint rule.
Methods return false + a message when the transition is not
allowed from the current phase; nothing changes then. A reset
always succeeds and fires `OnMachineReset`.

| Machine | Piece / beat | Phases | Reset |
|---|---|---|---|
| `UEchoPortalSurge` | `lab_portal` / S01 | idle, charging, surge, stable | `Overload()` — charge 0, back to idle |
| `UEchoBreachRun` | `campus_siege` / J17.1 | approach, breach, hold, escape | `Caught()` — back to approach |
| `UEchoTermiteWatch` | `gombe_mound` / H24B.4 | watch, hold, move | `Spotted()` — back to watch |
| `UEchoLockHold` | `trial1_lock` / B06 | approach, picking, turning, open | `Jam()` — back to approach |

The transitions, per machine:

- **PortalSurge:** `ChargeRing(amount)` adds charge (capped at
  100) and moves to charging; refused when already stable.
  `Surge()` needs full charge (below 100: "ring is only at N% —
  keep charging"). `Stabilise()` only from the surge.
  `Overload()` resets to idle with charge 0.
- **BreachRun:** `Breach()` only from approach, `Hold()` only
  from breach, `Escape()` only from hold (sets `bDone`).
  `Caught()` resets to approach.
- **TermiteWatch:** `Hold()` only from watch, `Move()` only from
  hold (sets `bDone`). `Spotted()` resets to watch.
- **LockHold:** `Pick()` only from approach, `Turn()` only from
  picking, `Open()` only from turning (sets `bDone`). `Jam()`
  resets to approach.

`Status()` is the one-line mirror of the Python's `status()`
("portal surge: charging, charge 60%, resets 0" and the like).
`Reset()` returns the machine to its first phase with extras
zeroed and `Resets` back to 0 — a fresh run of the piece starts
clean, and it does NOT fire `OnMachineReset` (a fresh run is not
a fail).

### Wiring

- The set-piece director owns all four (created in its
  constructor, like the convoy chase) and exposes them through
  `GetPortalSurge()` / `GetBreachRun()` / `GetTermiteWatch()` /
  `GetLockHold()`, plus `FindMachineForPiece(PieceId)` (the other
  twelve pieces have no machine — timed events only).
- `PlayPiece` resets the machine for the piece being played, so
  a replay starts clean.
- The director binds each machine's `OnMachineReset` once, in
  `BeginPlay`. A reset fails the piece that machine belongs to
  (`FailPiece` with the spec's fail condition — the broadcast
  carries the checkpoint reset text, e.g. "reset to the S01
  checkpoint, the ring cools"). A reset while no piece is
  playing, or while a different piece is playing, only logs —
  the machines can be driven outside their pieces, and that is
  not a fail.
- The game mode is the entry point level code calls:
  `GetSetPieceDirector()` returns the placed director (or
  nullptr), `TravelToAnchor(AnchorId)` jumps and loads.
- Hooks, not wiring: the combat component's `OnLockpickComplete`
  is the natural trigger for `LockHold->Pick()` (the lockpick is
  generic, the machine is Trial 1 specific, so the director
  does not call it itself), and the lab-ring interaction is the
  natural trigger for `PortalSurge->ChargeRing()`.

## What is NOT in C++ yet

- The UMG widget layouts themselves (WBP_HUD, WBP_SaveMenu)
  and the dedicated pause menu — the loading-screen widget binds
  to `OnLevelLoadStarted` / `OnLevelLoadFinished`, the layout is
  a designer step.
- The Timeline Sight visual effect, flare / smoke visuals, and
  the custom GameInstance subclass are in C++ now (code sprint 14,
  ECHO-CODE-14 — see `Docs/cpp-visuals-gameinstance.md`). What is
  still a laptop step there: the **M_SightOutline** post-process
  material and the **P_Smoke** particle system. MRQ presets for
  the 29 sequences are in C++ since code sprint 16
  (`FEchoMRQData` + the director's `ApplyMRQPreset` — see
  `Docs/cpp-mrq-montage-niagara.md`); the preset assets are still
  a laptop step.
- The save converter writes a Python save directly from C++ now
  (code sprint 13 — that needed the SHA-256 implementation, and
  it landed there).
- Micro-ripples (`micro_ripple` in the Python) are in C++ since
  code sprint 25: the anchor director's `ApplyMicroRipple` sets
  the per-act flags (`warned_shopkeeper`, `saved_tesla`, …) — the
  `travelled_<anchor>` flag is still set by the jump, and the
  chapter directors call `ApplyMicroRipple` with the act.

## First compile (Hunter's laptop)

1. Pull this commit (local-only until the next bundle/push).
2. Open `ECHO.uproject` in Unreal 5.8; build the `ECHOEditor`
   target (Development Editor); fix whatever UBT/UHT reports,
   starting with "Lines to check first" below.
3. PIE the level load: place an `ATimeTravelManager` in the hub
   level, give the save the `field_rig` flag (or reach ch. 13b),
   call `TravelToAnchor("A2")` — it must jump (+30 headache,
   `travelled_A2` flag), fire `OnLevelLoadStarted` with
   `L_Anchor_Bodega2010`, load that map, and fire
   `OnLevelLoadFinished` when the new level's game mode
   BeginPlay runs. Call `ReturnToPreviousAnchor()` from the
   anchor level — it must load the hub map back, with no
   headache added. Set `bLoadLevelOnJump` false and call
   `JumpToAnchor("A2")` — the jump must succeed and no level
   must load.
4. PIE the machines: place an `AEchoSetPieceDirector`, play
   `lab_portal`, drive the surge machine (`ChargeRing(60)` then
   `(40)`, `Surge()`, `Stabilise()`) — the status must read
   "portal surge: stable, charge 100%, resets 0". Call
   `Surge()` before full charge — it must refuse with "ring is
   only at N% — keep charging" and change nothing. Call
   `Overload()` mid-piece — the piece must fail with the S01
   checkpoint reset text. Drive the lock machine
   (`Pick()`, `Turn()`, `Open()`) and confirm `Turn()` before
   `Pick()` refuses with "nothing to turn yet".
5. Sanity check anytime without Unreal:
   `python3 Content/Python/echo_kit/cpp_validate.py`.

## Lines to check first

The 12 lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. `EchoLevelLoader.cpp` — `static FName` member definitions
   (`PendingLoadMapName`, `ReturnAnchorId`, `ReturnMapName`) at
   file scope (confirm the `FName UEchoLevelLoader::X = NAME_None;`
   spelling links).
2. `EchoLevelLoader.cpp` — `GetWorld()` on a UObject whose outer
   is an actor (the loader's world comes from the manager's
   outer chain — confirm it is non-null in PIE).
3. `EchoLevelLoader.cpp` — `UGameplayStatics::OpenLevel(this,
   Anchor->MapName)` with a UObject `this` as the world context
   (confirm the `FName` overload is picked).
4. `EchoLevelLoader.cpp` — `MapName.ToString().EndsWith(
   PendingLoadMapName.ToString())` in `NotifyLevelLoaded`
   (confirm `EndsWith` takes a const `FString&`).
5. `EchoLevelLoader.h` — `TObjectPtr<UEchoLevelLoader>` as a
   `UPROPERTY` on the manager with only a forward declaration
   in the header (same shape as sprint 2's `WeaponClass`,
   flagged the same way).
6. `TimeTravelManager.cpp` — `CreateDefaultSubobject<
   UEchoLevelLoader>(TEXT("LevelLoader"))` for a plain UObject
   subobject of an actor (same shape as the set-piece
   director's convoy chase, flagged the same way in sprint 10).
7. `EchoStateMachines.h` — `UFUNCTION` virtual methods
   (`GetMachineId`, `GetCheckpointBeat`, `GetInitialPhase`,
   `Reset`, `Status`) overridden in subclasses *without*
   re-marking `UFUNCTION` (the override inherits the spec —
   confirm UHT accepts it).
8. `EchoStateMachines.h` — `UFUNCTION(BlueprintCallable)` methods
   with a non-const `FString& OutMessage` out param (sprint 4
   used the same shape with `bool&`; confirm the `FString&`
   output pin generates).
9. `EchoStateMachines.h` — `UCLASS(Abstract, BlueprintType)` on
   the base with `UPROPERTY` members `Phase` / `Resets`
   (confirm an abstract UObject base with properties compiles).
10. `EchoSetPieceDirector.cpp` — `AddDynamic` bindings in
    `BeginPlay` for the four machines' `OnMachineReset`
    (confirm the one-param `FName` delegate binding shape).
11. `EchoSetPieceDirector.cpp` — `FindMachineForPiece` returning
    a `UEchoStateMachine*` base pointer to a subclass object
    (confirm no cast is needed for the `Reset()` call).
12. `EchoGameMode.cpp` — `FName(*GetWorld()->GetMapName())` in
    `BeginPlay` (confirm `GetMapName` returns the `FString` the
    `FName` constructor takes, and that `GetWorld()` is valid
    in `BeginPlay`).

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Q1–Q10 open. Miami High name. Save-Ava /
Isabella branching. Ending-lens gating. No 1939 Germany content.
No Unreal run, PIE, MRQ render, or in-engine screenshot. No push
(no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
