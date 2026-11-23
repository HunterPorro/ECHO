# Code sprint 15: incapacitated fall-down, lockpick cancellation, wider Timeline Sight highlights, flare/smoke audio (ECHO-CODE-15, Nov 22, 2026)

**NOT compiled.** No Unreal toolchain on this VM — nothing here has been
through UBT/UHT. The 12 lines to check first are in §7; the laptop steps
are in §8.

This sprint closes the four polish items sprint 14 left open in
`Docs/cpp-visuals-gameinstance.md` §6 (fall-down pose, lockpick
movement cancellation, wider sight highlight set, flare/smoke audio).
All four are code-only: no `.uasset`, no animation asset, no sound
asset is created here — the C++ drives what the engine already has
and names the assets Hunter must assign on his laptop.

## 1. Incapacitated fall-down — `AEchoEnemy::SetIncapacitated`

Sprint 5 knocked the enemy out in place but left the body standing
where it was knocked out, "until the animation step". This sprint is
the animation step, in code: on incapacitation the body falls down
and stays lying in the world, still counting toward wave clears
(the director's state is untouched — `bIncapacitated` / `bAlive`
mean what they meant in sprint 5).

Two paths, chosen at runtime by what the mesh already has:

- **Ragdoll.** When the skeletal mesh has a physics asset (the
  template mannequin does — `SK_Mannequin_PhysicsAsset` — and a
  MetaHuman mesh does too), the movement mode goes to `MOVE_None`
  first (so the movement component never fights the simulation
  for the capsule), the capsule stops colliding
  (`ECollisionEnabled::NoCollision` — a lying body must not block
  the corridor it fell in), the mesh takes the `"Ragdoll"`
  collision profile, and `SetSimulatePhysics(true)` + `WakeAllRigidBodies()`
  lets it crumple where it stood. `bRagdolled` reads true.
- **Lying pose fallback.** When the mesh has *no* physics asset,
  `SetSimulatePhysics` would do nothing visible (and log a
  warning), so the mesh is pitched flat by code instead:
  `SetRelativeRotation(FRotator(-90, 0, 0))` — a felled-tree fall,
  rotating about the mesh origin at the feet, so the head ends at
  ground level in front of the body. It reads as knocked out, not
  standing, and needs no asset at all. `bLyingPose` reads true.

Either way the AI controller already leaves an incapacitated pawn
alone (its Tick returns early), the patrol component is already
stopped, and `TakeDamage` already returns 0 for a knocked-out
enemy — the fall is purely the body, not a new state. A proper fall
animation / montage is still a laptop step; this is the honest
placeholder for a mesh with no physics asset, and the ragdoll is
the real thing for a mesh that has one. The laptop step is only
that the enemy Blueprint child must carry a mesh with a physics
asset for the ragdoll path — nothing is authored here.

## 2. Lockpick movement cancellation — `UEchoCombatComponent`

Sprint 8's lockpick is a 3 s hold on the focused interactable, and
its doc already said the hold ends when "the player moved, or the
target stopped being focused" — but only `CancelLockpick` existed;
nothing called it. This sprint wires the watch: the combat
component now ticks (it did not before), and while a hold is
running `TickComponent` checks three things, in order:

1. **Mantle.** The player vaulted (`AEchoCharacter::bIsMantling`) —
   reason `"mantle"`. A vault moves the player by definition, and
   this is the backstop for a vault started the same frame as the
   hold.
2. **Moved.** The player is further than `LockpickCancelDistanceCm`
   = **25 cm** from where the hold started (3D distance — a drop
   off a ledge counts as moving). A design value: the Python
   directors define no cancel distance; 25 cm is a shuffle, not a
   step, so any real movement cancels while a breath or a camera
   turn does not. Sprinting cancels through this check too — a
   sprint is movement, and it covers the distance in a tick.
3. **Unfocused.** The target stopped being the interaction focus
   (the player looked away, or the door was opened by something
   else) — reason `"unfocused"`.

A cancel clears the timer, drops the target, and broadcasts
`OnLockpickCancelled(Reason, Target)` — the HUD reads this to show
the cancelled state. The door never opens on a cancel; only
`OnLockpickComplete` opens it, and a completed hold is unaffected.
`CancelLockpick()` (the public, no-arg call from sprint 8) now
routes through `CancelLockpickWithReason("cancelled")`, so a direct
cancel reports the same way. The tick returns immediately when no
hold is running, so there is no per-frame cost outside a hold.

## 3. Wider Timeline Sight highlight set — `UEchoTimelineSightEffect`

Sprint 14 highlighted only the focused interactable. The sight now
reads the room the way the fiction says it does — "the room, before
the night it ends" — in three more sets, all bounded by a budget:

- **Living enemies.** Every placed encounter director's enemies
  that are alive, not incapacitated, have a spawned actor, and are
  within `SightEnemyRangeCm` = **2000 cm** of the player get the
  same custom-depth stencil 1 as the focused interactable
  (nearest first, up to `MaxSightEnemyHighlights` = **8**).
  2000 cm is a design value with a real anchor: it is the
  detection range (`combat.py` Detection), so the sight shows
  exactly the enemies that could see the player. Incapacitated
  enemies are never highlighted — a knocked-out body is not a
  threat the sight needs to show.
- **Patrol waypoints the player has seen.** The binoculars read a
  patrol route (`OnRouteSpotted`, sprint 8); the sight effect
  remembers every route id it hears and shows that route's
  waypoints as sight points while the sight is on. A route the
  player has never read stays unread — the sight shows what Josh
  knows, not the whole map. Waypoints are in the same map frame
  as the patrol routes the component already walks.
- **Timeline flickers.** The 125 generated flicker points
  (`EchoFlickerData`, see §4) of the anchor the player is in
  (the time-travel manager's `CurrentAnchorId`; the present has
  none — the present has not leaked yet), within
  `SightHighlightRangeCm` = **2500 cm**.

Flickers and waypoints are *points*, not actors — there is nothing
to stencil — so the sight exposes them as data:
`GetVisibleSightPoints()` returns the list (nearest first, up to
`MaxSightHighlights` = **12** total across both kinds), and
`OnSightPointsChanged` fires only when the list actually changes
(same ids, same order, same count = same list). The HUD draws the
markers from that list; the sight effect owns the list, the widget
owns the markers. Enemies, by contrast, are actors and get the
stencil directly, like the focused interactable — one outline
material, one stencil value, no new material needed.

The budget is the point: a room full of flickers would be noise,
not information. 2500 cm is a room and a half past the enemy
range, so a flicker across the bodega still reads; 12 points and
8 enemies keep the sight readable.

## 4. Flicker data — `EchoFlickerData` (generated)

The flicker points are not hand-transcribed. `Kit/tools/gen_flicker_data.py`
reads the Python directors (`anchors_beats.py` + `historic_beats.py`
`TRIGGERS` / `CHECKLIST` — the "Three Flickers" checklist beats:
A2B.3, A3B.6b, and every historic quest's H<n>B.3) and generates
`Source/ECHO/Public/EchoFlickerData.h` +
`Source/ECHO/Private/EchoFlickerData.cpp`:

- **125 points: 5 anchor + 120 historic** (A2: 3, A3: 2, H1–H40:
  3 each). Each point carries its trigger id (`TRG_A2_Flicker1`),
  its anchor (`A2`, `A3`, `H1`..`H40` — the beat id's prefix),
  its beat (`A2B.3`, `H1B.3`), its location in the anchor map's
  frame, and its checklist label (`"The door, later tonight"`).
- The locations are in the **same map frame the patrol routes
  already use** (patrol coordinates are fed straight to
  `MoveToLocation` as world locations) — a level built to the
  Python frame puts the flickers where the directors say they
  are. A level built to a different origin shows them offset by
  exactly that origin; that is a level-authoring rule, not a
  data error.
- The generator asserts the counts (5 / 120 / 125), asserts every
  flicker is an `"objective"` trigger with a checklist label, and
  asserts every beat maps to a known anchor. Re-run it after any
  flicker-beat director change and re-run `cpp_validate.py` —
  the validator counts the generated entries and checks every
  trigger id against the Python tables.

## 5. Flare / smoke audio — `UEchoToolEffects`

Sprint 14 gave the tools a picture and no sound. The same two
calls now play the sounds, through four `USoundBase` slots on the
director's `ToolEffects` (null until assigned — the same
best-effort rule as the smoke template: a tool with no sound
still does its fiction, silently, and the log says the sound is
missing, once per use):

| Slot | Asset | Played |
|---|---|---|
| `FlareIgnitionSound` | **S_FlareIgnition** | One-shot at the flare location when the light spawns |
| `FlareBurnLoopSound` | **S_FlareBurnLoop** | Loop attached to the flare light, burning for the flare's 30 s, stopped when the light goes out |
| `SmokePopSound` | **S_SmokePop** | One-shot at the cloud location when the canister pops |
| `SmokeHissLoopSound` | **S_SmokeHiss** | Loop attached to the smoke emitter, hissing for the cloud's 20 s, stopped when the cloud clears |

The loops attach with `bStopWhenAttachedToDestroyed = true` *and*
are stopped explicitly in `Tick` when their visual expires, so a
loop never outlives its flare or cloud. The loop assets must be
looping assets (a `USoundWave` with looping enabled, or a Sound
Cue set to loop) — a one-shot asset in a loop slot would play
once and go quiet.

**One honest gap, stated plainly — now closed in code sprint
18:** there were **no matching `SFX_EVENTS` entries in `audio.py`
yet**. The Python table had no flare or smoke events — the
closest were the `fire_crackle` bed and the `gas_hiss` event —
so these four names were the spec the audio pass had to add, not
entries that already existed. Code sprint 18 added them
(`S_FlareIgnition` / `S_FlareBurnLoop` / `S_SmokePop` /
`S_SmokeHiss`, 77 SFX events now) and wired them through the
audio director — see `Docs/cpp-destruction-vehicles.md` §3. The
`.ogg` files are still to-pull. Volumes were the sounds' own
here: the player-settings SFX volume had no C++ audio session
to apply to yet (see `Docs/cpp-pause-savewriter.md`) — the
director path in sprint 18 applies it.

## 6. Wiring summary

| Piece | Owner | Entry point |
|---|---|---|
| Fall-down pose / ragdoll | `AEchoEnemy` (`SetIncapacitated`) | `bRagdolled` / `bLyingPose` read the path taken |
| Lockpick cancellation | `UEchoCombatComponent` (ticks only while a hold runs) | `TickComponent` → `CancelLockpickWithReason` → `OnLockpickCancelled` |
| Sight: enemies | `UEchoTimelineSightEffect` | `UpdateEnemyHighlights` (stencil 1, same material) |
| Sight: flickers + waypoints | `UEchoTimelineSightEffect` | `GetVisibleSightPoints` + `OnSightPointsChanged` (HUD draws markers) |
| Sight: spotted routes | `UEchoTimelineSightEffect` | `HandleRouteSpotted` (bound to `OnRouteSpotted` in `BeginPlay`) |
| Flicker table | Generated (`EchoFlickerData`) | `FindFlickersForAnchor` / `FindFlicker` / `GetAllFlickers` |
| Tool audio | `UEchoToolEffects` | `SpawnFlareVisual` / `SpawnSmokeVisual` play; `Tick` stops the loops |

## 7. Lines to check first on compile

1. `EchoEnemy.cpp` — `GetMesh()->GetPhysicsAsset()` (returns the
   `UPhysicsAsset*` or null; confirm the null case is the
   no-physics-asset case, not a getter that always returns null
   on a `USkeletalMeshComponent`).
2. `EchoEnemy.cpp` — `Mesh->SetCollisionProfileName(TEXT("Ragdoll"))`
   (the `"Ragdoll"` profile must exist in the project — the
   template project ships it; a project without it logs and
   keeps the old profile).
3. `EchoEnemy.cpp` — `Mesh->SetSimulatePhysics(true)` +
   `WakeAllRigidBodies()` on a character mesh while the movement
   mode is `MOVE_None` (the order matters: movement mode first,
   then physics, so the movement component never re-drives the
   capsule).
4. `EchoEnemy.cpp` — `GetCapsuleComponent()->SetCollisionEnabled(ECollisionEnabled::NoCollision)`
   (the capsule component include, and the enumerator spelling
   in 5.8).
5. `EchoEnemy.cpp` — `Mesh->SetRelativeRotation(FRotator(-90.0f, 0.0f, 0.0f))`
   (the fallback pitches the mesh about its origin at the feet;
   confirm the sign lays the body forward, not backward through
   the floor).
6. `EchoCombatComponent.cpp` — `PrimaryComponentTick.bCanEverTick = true`
   on a component that previously never ticked (confirm the
   component actually ticks on the player character — a component
   with tick enabled but no `TickComponent` override registered
   would silently never fire; the override is declared).
7. `EchoCombatComponent.cpp` — `Character->bIsMantling` (a public
   `UPROPERTY` on `AEchoCharacter`; confirm the combat component
   may read it — it already includes `EchoCharacter.h`).
8. `EchoCombatComponent.cpp` — `FVector::Dist(Owner->GetActorLocation(), LockpickStartLocation)`
   (3D distance; confirm it does not false-cancel on a level
   where the player stands on a moving platform).
9. `EchoTimelineSightEffect.cpp` — the local `struct FEnemyCandidate`
   inside `UpdateEnemyHighlights` (a local struct with a lambda
   `Sort` — confirm the compiler accepts a local type in the
   sort predicate in this module's C++ standard).
10. `EchoTimelineSightEffect.cpp` — `Wanted.Sort([&PlayerLocation](const FEchoSightPoint& A, const FEchoSightPoint& B) {...})`
    (a capturing lambda as the sort predicate on a `TArray` of
    USTRUCTs).
11. `EchoToolEffects.cpp` — `UGameplayStatics::SpawnSoundAttached(Sound, Root, NAME_None, FVector::ZeroVector, EAttachLocation::KeepRelativeOffset, true)`
    (the argument order — the bool after the attach type is
    `bStopWhenAttachedToDestroyed`; confirm the overload in 5.8
    takes the location as the fourth argument).
12. `EchoFlickerData.cpp` (generated) — the static-local
    `TArray<FEchoFlickerPoint>` built by a lambda in
    `GetAllFlickers()` (same shape as the generated anchor /
    patrol tables — confirm the lambda-initialised static
    compiles in this module).

## 8. Still needs the laptop

- Compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT
  reports, starting with the 12 lines above.
- PIE the fall-down: take an enemy down non-lethally — the body
  should crumple (ragdoll, when the mesh has a physics asset) or
  lie flat (lying pose, when it does not), stay lying in the world,
  and the wave should still clear. Confirm `bRagdolled` vs
  `bLyingPose` on the enemy to see which path ran.
- PIE the lockpick: focus a locked door, start the hold, then move —
  the hold should cancel and `OnLockpickCancelled` should fire with
  `"moved"`; vault mid-hold → `"mantle"`; look away mid-hold →
  `"unfocused"`; stand still 3 s → `OnLockpickComplete` fires and
  the door opens.
- PIE the sight: hold Timeline Sight in an encounter — living
  enemies in range should carry the outline (once M_SightOutline
  exists); jump to A2 and hold the sight near the bodega — the
  three A2 flickers should appear as HUD markers; read a patrol
  route with the binoculars, then hold the sight — its waypoints
  should appear; walk out of range and confirm the list empties.
- Assign the four sound assets (S_FlareIgnition, S_FlareBurnLoop,
  S_SmokePop, S_SmokeHiss) on the audio director's `SfxSounds`
  map (or the director's `ToolEffects` slots as the fallback),
  then PIE a flare and a smoke cloud: ignition + burn loop for
  30 s, pop + hiss loop for 20 s, both stopping when their
  visual ends. The four matching `SFX_EVENTS` entries are in
  since code sprint 18 — the `.ogg` files are still to-pull.
- Push all 99 local commits from his laptop (the Nov 22 487 MB bundle
  covers only through `831bb2b` — a fresh bundle is due, on his go).
- Play the QA cases in PIE (all NOT RUN). Import the 108 sourced
  assets and create the 108 Material Instances; run the 12 Blender
  scripts and import the FBX props; MetaHumans, Echo car mesh,
  weapon meshes, NPC Blueprints, VO recording. Everything in "Still
  needs the laptop" from §98 still stands.

## 9. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`) — designer/laptop step; the HUD now has the
  sight-point list and the lockpick-cancelled event to bind.
- **M_SightOutline** (the post-process outline material) and
  **P_Smoke** (the smoke particle system) — the two assets
  sprint 14 named. The wider highlight set reuses the same
  outline material (stencil 1) — no new material needed.
- The 29 **MRQ_\<SequenceId\>_1080p_Draft** preset assets —
  in C++ since code sprint 16 (`FEchoMRQData` + the director's
  `ApplyMRQPreset`; see `Docs/cpp-mrq-montage-niagara.md`).
- **M_EnemyFall** (the fall montage) — in C++ since code
  sprint 16 (`AEchoEnemy::FallMontage`, played first on
  incapacitation with the ragdoll / lying pose taking over
  when it ends; see `Docs/cpp-mrq-montage-niagara.md`).
- **NS_Smoke** (the Niagara smoke system) — in C++ since code
  sprint 16 (`UEchoToolEffects::SmokeNiagaraSystem`, Niagara
  first with the Cascade template as fallback; see
  `Docs/cpp-mrq-montage-niagara.md`).
- The four tool sound assets (S_FlareIgnition / S_FlareBurnLoop
  / S_SmokePop / S_SmokeHiss) — the `audio.py` `SFX_EVENTS`
  entries are in since code sprint 18 (see §5); the `.ogg`
  files behind them are still to-pull.
