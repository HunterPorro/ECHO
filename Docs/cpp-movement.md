# Movement Polish — Code Sprint 6 (Nov 22, 2026)

Full mantle vault (ECHO-CODE-2) + Timeline Sight hold-breath input,
both on `AEchoCharacter`. This is the movement-polish sprint: the
character can now climb over ledges and hold Timeline Sight, in real
C++.

**Status: written and validator-checked, NOT compiled.** There is no
Unreal toolchain on the VM that wrote this, so nothing here has been
through UBT/UHT. The first compile happens on Hunter's laptop — see
"First compile" below, and "Lines to check first" for the exact lines
the author is least sure about.

## Files

| File | What it is |
|---|---|
| `Source/ECHO/Public/EchoCharacter.h` + `Private/EchoCharacter.cpp` | The vault (detection + interpolation + cancel) and Timeline Sight (input, slow, headache drain, HUD hook) |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_movement_classes()` section |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-2 marked done; input-asset list now eight actions |

No new classes: both pieces live on `AEchoCharacter`, so no new
`.h` / `.cpp` files.

## Full mantle (ECHO-CODE-2)

### What it is

Sprint 1's `TryMantle()` only answered "is there a mantleable ledge
in front of me". This sprint finishes the ticket: `TryMantle()` now
starts a real vault. The detection is unchanged and lives in its own
function, `FindMantleTarget()`:

1. Forward trace at chest height (110 cm, 100 cm out): something in
   front?
2. Downward trace from above that something: where is its top?
3. Capsule overlap at the top: is there room to stand there?

The top must be above the character's feet and within
`MaxMantleHeight` (130 cm — a desk is ~75 cm, a fence ~120 cm).
All three checks must pass.

### How the vault flows

`TryMantle()` → `CanMantle()` (not already mantling, not sprinting,
movement enabled) → `FindMantleTarget()` → the vault starts:

- `MantleStartLocation` / `MantleTargetLocation` (the stand location
  on the ledge top) and `MantleElapsed = 0` are recorded;
  `bIsMantling = true`.
- The movement mode switches to `MOVE_Flying` for the vault, so
  gravity is not fighting the interpolation.
- Each tick (`UpdateMantle`, which owns the tick while mantling):
  - The ledge is re-verified with a down trace above the target.
    If the world changed mid-vault (a moving platform, a scripted
    collapse), the vault cancels cleanly — see below.
  - The position is a straight lerp from feet to ledge top plus a
    sine arc (`MantleArcHeight`, 40 cm) so the character rises over
    the ledge instead of sliding through it. At the end of the arc
    the sine term is zero and the position is exactly the stand
    location.
  - `SetActorLocation` runs with **no sweep** during the vault: the
    path was validated by the traces, and sweeping would snag on the
    ledge face the character is vaulting over.
  - Duration is `MantleDuration` (0.45 s, editable).
- On landing: `bIsMantling = false`, movement mode back to
  `MOVE_Walking`, and a final `SetActorLocation` **with** sweep, so
  the character never ends inside geometry. If the swept placement
  fails, the character stays at the last interpolated spot and the
  log says so.

### Guards

- **Sprinting:** `CanMantle()` refuses while sprinting. A vault is
  a deliberate move, not something you do at full speed.
- **In the air without a ledge:** covered by detection — no ledge
  found means no vault, whether the character is standing or
  falling. (A jump toward a ledge that *is* found still vaults:
  the traces run from the feet wherever they are.)
- **Incapacitated:** the player has no incapacitated state in C++
  (that is an enemy concept — see `AEchoEnemy`). The proxy is
  `MovementMode == MOVE_None` (movement disabled, e.g. during a
  fail-state replay): `CanMantle()` refuses.
- **Already mantling:** refused; `MantlePressed` during a vault does
  nothing.
- **Mid-vault cancel:** if the ledge re-check fails,
  `CancelMantle()` stops the vault, restores `MOVE_Walking` at the
  current location, and lets gravity sort out the rest (Walking with
  no floor under the character falls normally).

While mantling, `Move()` ignores input and `Tick` skips sprint
bookkeeping and the headache drain — the vault owns the character
until it lands or cancels.

### What it is NOT

- **No root-motion montage.** The vault is a code-driven move: the
  character slides up and over in 0.45 s with no animation. The
  montage (and the fall-down pose on a cancelled vault) is a
  laptop/animation step. When a montage exists, the interpolation
  should drive the capsule while the montage drives the mesh — the
  detection and the guards stay as they are.
- **No cover/lean.** Still open.

## Timeline Sight

### What it is

A hold-breath input. While held, the player moves slowly and the
headache meter drains — the fiction's cost for seeing across the
timeline states. The Python directors treat Timeline Sight as
fiction (anchor beats describe what it shows); the meter itself is
real (`game_state.py` `add_headache`, clamped 0..100, shared with
time travel). The drain rate is a **design value** — the Python has
no rate: `TimelineSightHeadacheDrainRate` is 2.0/s, so ~50 s of
continuous sight from a fresh meter. A time-travel shift costs +10
for comparison.

### How it flows

- New Enhanced Input action `TimelineSightAction` (hold): Started
  → `StartTimelineSight()`, Completed (key released, or the action
  cancelled) → `StopTimelineSight()`. Null-guarded like every other
  action.
- While active:
  - **Movement slows:** `UpdateSprint` sets `MaxWalkSpeed` to the
    walk (or crouch) speed times `TimelineSightSpeedMultiplier`
    (0.5, editable). Stamina still regens. Sprint is refused:
    `CanSprint()` returns false while the sight is active.
  - **Headache drains:** `UpdateTimelineSight` calls
    `AddHeadache(drain * dt)` on the game mode's `CurrentSave`
    (clamped 0..100 by `AddHeadache`). When the meter hits 100 the
    sight cuts out on its own (`StopTimelineSight()` + log line).
    Nothing in C++ lowers the meter yet — recovery is an open
    design call (see below).
  - **No save, no problem:** if there is no game mode or no save
    (a test level), the sight still works and the HUD hook still
    fires; there is just nothing to drain.
- **The visual is in C++ now (code sprint 14).**
  `UEchoTimelineSightEffect` (on the character, `TimelineSightEffect`)
  ramps an intensity 0..1 over 0.3 s and drives the follow camera's
  `PostProcessSettings` (desaturation, grain, vignette, cooler white
  temperature — no asset needed) plus a custom-depth stencil on the
  focused interactable. The outline itself still needs the
  **M_SightOutline** post-process material (see
  `Docs/cpp-visuals-gameinstance.md`). `bIsTimelineSightActive`
  (BlueprintReadOnly) and the `OnTimelineSightChanged` delegate
  (bool) are still what the HUD reads — plus the ramped intensity
  (`GetTimelineSightIntensity` /
  `OnTimelineSightIntensityChanged`).

### Design values (all editable on the character)

| Value | Default | Source |
|---|---|---|
| `TimelineSightSpeedMultiplier` | 0.5 | Design value — the Python has no slow value |
| `TimelineSightHeadacheDrainRate` | 2.0/s | Design value — the Python has no rate |
| `MantleDuration` | 0.45 s | Design value — the vault length |
| `MantleArcHeight` | 40 cm | Design value — how high the vault rises |

## First compile (Hunter's laptop)

1. Pull the repo (this commit is local-only on the VM until the next
   bundle/push — it is NOT in the bundle-70 parts).
2. Open `ECHO.uproject` in Unreal Engine 5.8; build the `ECHOEditor`
   target (Development Editor). Fix whatever UBT/UHT reports,
   starting with "Lines to check first" below.
3. In the editor, create the **Timeline Sight** Input Action (a
   hold action, e.g. hold Q or hold right mouse — pick what feels
   right and note it) and assign it on a Blueprint child of
   `AEchoCharacter`, alongside the seven actions from sprints 1–2
   (Move, Look, Sprint, Crouch, Interact, Mantle, Attack). See
   `Docs/cpp-module.md` for the full list.
4. PIE test: walk up to a desk-height ledge (~75 cm) and press
   Mantle — the character should rise over it in ~0.45 s and land
   standing on top. Try a wall (~200 cm): nothing should happen.
   Try mantling while sprinting: nothing should happen. Hold
   Timeline Sight: movement should halve and the headache meter
   should climb; at 100 the sight should cut out. Read
   `bIsTimelineSightActive` on the HUD to wire the highlight.
5. Run the validator: `python3 Content/Python/echo_kit/cpp_validate.py`
   (no Unreal needed).

## Lines to check first

These are the lines the author is least sure will compile as written
in UE 5.8 (no toolchain here to verify). Check them before anything
else if the first build fails:

1. `Source/ECHO/Public/EchoCharacter.h` — the
   `DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTimelineSightChanged, bool, bActive)`
   declaration before the class, and the `UPROPERTY(BlueprintAssignable)`
   `OnTimelineSightChanged` member. Same shape as the game mode's
   `FOnTimelineStateChanged` (two params), but unproven with one
   param on a character.
2. `Source/ECHO/Private/EchoCharacter.cpp` — `World->GetAuthGameMode<AEchoGameMode>()`.
   The templated getter exists on `UWorld` in 5.x as far as the
   author knows; if it does not resolve, use
   `Cast<AEchoGameMode>(World->GetAuthGameMode())` instead.
3. `Source/ECHO/Private/EchoCharacter.cpp` — `GetCharacterMovement()->SetMovementMode(MOVE_Flying)`
   and back to `MOVE_Walking`. `SetMovementMode` is public on
   `UCharacterMovementComponent`; confirm the `MOVE_Flying` /
   `MOVE_Walking` enumerators are spelled that way in 5.8.
4. `Source/ECHO/Private/EchoCharacter.cpp` — `FMath::Sin(Alpha * PI)`.
   `PI` is the `UnrealMathUtility.h` constant; confirm it is in
   scope via the existing includes (it comes with `CoreMinimal.h`).
5. `Source/ECHO/Private/EchoCharacter.cpp` — `SetActorLocation(NewLocation, false)`
   (no sweep) during the vault, then `SetActorLocation(MantleTargetLocation, true)`
   (sweep) on landing. Both overloads exist; confirm the bool
   parameter is the sweep flag in 5.8.
6. `Source/ECHO/Public/EchoCharacter.h` — `bool FindMantleTarget(FVector& OutStandLocation, float& OutLedgeHeight)`
   as a `UFUNCTION(BlueprintCallable)` with two `&` out params.
   UHT should generate them as Blueprint out pins; if it complains,
   mark the params `UPARAM(ref)` or drop the UFUNCTION.
7. `Source/ECHO/Private/EchoCharacter.cpp` — `GetCharacterMovement()`
   called from `CanMantle()`, which is `const`. `ACharacter::GetCharacterMovement()`
   has a const overload; confirm the compiler picks it (if not, make
   `CanMantle()` non-const).
8. `Source/ECHO/Private/EchoCharacter.cpp` — the `EnhancedInput->BindAction`
   calls for `TimelineSightAction` with `ETriggerEvent::Completed`.
   Same shape as the sprint binding, but `Completed` on a hold action
   is the release path — confirm it fires on key release in 5.8.
9. `Source/ECHO/Private/EchoCharacter.cpp` — `GameMode->CurrentSave->AddHeadache(...)`
   and reading `CurrentSave->Headache`. `CurrentSave` is a public
   `TObjectPtr<UEchoSaveGame>` on the game mode; confirm the
   `EchoGameMode.h` / `EchoSaveGame.h` includes resolve (they are
   included at the top of the .cpp).
10. `Source/ECHO/Public/EchoCharacter.h` — `FVector MantleStartLocation = FVector::ZeroVector;`
    as a default member initializer on a non-UPROPERTY private field.
    Plain C++, should be fine; flagged only because it sits next to
    UPROPERTY members.
11. `Source/ECHO/Private/EchoCharacter.cpp` — `FMath::Lerp(MantleStartLocation, MantleTargetLocation, Alpha)`
    on two `FVector`s. `FMath::Lerp` has a `FVector` overload; if it
    does not resolve, use `FMath::Lerp<FVector>` explicitly.
12. `Source/ECHO/Private/EchoCharacter.cpp` — the re-check down trace
    in `UpdateMantle` reuses `MaxMantleHeight + 40.0f` above the
    target and `40.0f` below it. Same numbers as detection; if the
    target is on a thin ledge the trace may hit the floor below —
    the check only needs *a* hit, so that is fine, but confirm the
    trace does not false-negative on a ledge thinner than 40 cm.

## What is NOT in C++ yet

- Tool effects on the encounter director (ECHO-CODE-5 remainder:
  flare / smoke) — done in code sprint 8 (see
  `Docs/cpp-tools-companions.md`); the flare / smoke visuals are
  in C++ since code sprint 14 (`UEchoToolEffects` — see
  `Docs/cpp-visuals-gameinstance.md`).
- Follow / escort / courier behaviours (`Follow`, `Escort`,
  `CourierWalk` in `patrols.py` — companions and the courier, not
  enemies) — in C++ since code sprint 8:
  `UEchoCompanionComponent` (see `Docs/cpp-tools-companions.md`).
- Cinematics / set pieces / camera rails — in C++ since code
  sprint 10: the cinematic + set-piece directors (see
  `Docs/cpp-cinematics.md`).
- Menus / UMG save-slot screens — the save/load menu + HUD +
  pause menu code-behind are in C++ since code sprints 11 / 13
  (see `Docs/cpp-hud-menus.md`, `Docs/cpp-pause-savewriter.md`);
  the widget layouts themselves are still a designer step, and
  `menus.py` still holds the 8-screen spec.
- The beat-level time-travel gate (ECHO-CODE-3): done in code
  sprint 7 — the manager gates on `CompletedBeats`, not chapters
  (see `Docs/cpp-timetravel.md`).
- **Headache recovery:** in C++ since code sprint 7 —
  `AEchoGameMode::HeadacheRecoveryRate` (1/s out of danger,
  paused while Timeline Sight is held or an encounter is active,
  reset on a chapter change — see `Docs/cpp-timetravel.md`).
  The Python directors define no recovery rate; the 1/s is a
  C++ design value, tunable in the editor.
- **The Timeline Sight visual effect** — in C++ since code sprint
  14 (`UEchoTimelineSightEffect`: grade + focused interactable
  highlight + outline material hook — see
  `Docs/cpp-visuals-gameinstance.md`). The mantle animation montage
  is still a laptop step.
- **The mantle animation montage** — code-driven vault only, see
  above.
- Noise propagation, cover/lean.

## Open decisions (unchanged by this sprint)

T1_LOOK stays "night". Design-doc Q1–Q10, Miami High name,
save-Ava/Isabella branching, and ending-lens gating are still
Hunter's calls. No 1939 Germany content. No fixed point is touched
by any C++ here — the mantle and Timeline Sight do not move the
player between timeline states; only `ATimeTravelManager` does that,
and it refuses shifts whose chapter gate is not met.
