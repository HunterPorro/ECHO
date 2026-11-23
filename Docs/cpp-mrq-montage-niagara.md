# Code sprint 16: MRQ presets, fall montage, Niagara smoke (ECHO-CODE-16, Nov 22, 2026)

**NOT compiled.** No Unreal toolchain on this VM — nothing here has been
through UBT/UHT. The 12 lines to check first are in §7; the laptop steps
are in §8.

This sprint closes the three cinematic / asset-hook items the earlier
sprints left open: MRQ presets for the 29 sequences (sprint 10),
a proper fall montage for the takedown (sprint 15), and the Niagara
version of the smoke spawn hook (sprint 14). All three are code-only:
no `.uasset` is created here — the C++ holds the data and drives
what the engine already has, and names the assets Hunter must
create or assign on his laptop.

## 1. MRQ presets — `FEchoMRQData` + `AEchoCinematicDirector::ApplyMRQPreset`

Sprint 10 left MRQ presets as a laptop step with the specs in
`MRQ_PRESET_SPECS`. The C++ side now holds those specs: the
generator `Kit/tools/gen_mrq_data.py` mirrors
`cinematics.py MRQ_PRESET_SPECS` into
`Source/ECHO/Public/EchoMRQData.h` +
`Source/ECHO/Private/EchoMRQData.cpp` — **29 presets**, one per
sequence, in sequence order:

| Field | Value (every sequence) |
|---|---|
| Preset name | `MRQ_<SequenceId>_1080p_Draft` |
| Resolution | 1920 × 1080 |
| Frame rate | 24 fps (`EchoCinematicFPS`) |
| Output format | EXR |
| Burn-in | on |
| Copied from | `MRQ_Gala_1080p_Draft` |
| Points at | `/Game/ECHO/Cinematics/<SequenceId>` |

The generator asserts all of it (29 specs, exactly the 29
sequences, the preset name, 1920×1080, 24 fps, EXR, burn-in on,
the sequence path). `FEchoMRQData::FindPresetForSequence` /
`FindPreset` / `GetAllPresets` read the table; the 4 referenced
sequences have no preset (they are LevelSequence assets, not
director-played).

**What "apply" means, honestly.** An MRQ preset is an editor
asset (`UMoviePipelineMasterConfig`): it is queued and rendered
from the editor, not played back at runtime. The C++ does not
create the asset and does not pretend to. What it does, when a
sequence starts, is apply the *spec*: `PlaySequence` calls
`ApplyMRQPreset(SequenceId)`, which looks the preset up in the
generated table, remembers it as `ActiveMRQPreset`, and
broadcasts `OnMRQPresetApplied(SequenceId, PresetName)` — the
render pipeline listens for the preset asset name here. The
spec is the render instruction (resolution, fps, format,
burn-in, source preset, sequence path); the asset is the thing
the instruction names. `RestoreGameplay` resets the active
preset to default with the sequence, so
`GetActiveMRQPreset` always reads the preset of the sequence
currently playing. A missing preset only logs — the sequence
still plays, because the preset is a render instruction, not
a playback gate.

What the designer must build (in the editor, once per sequence):
- **MRQ_\<SequenceId\>_1080p_Draft** — a Movie Render Queue
  preset asset, copied from **MRQ_Gala_1080p_Draft**, pointed at
  `/Game/ECHO/Cinematics/<SequenceId>`, 1920×1080, 24 fps, EXR
  output, burn-in on. 29 of them, one per sequence in
  `SEQUENCES`. `render_shot()` in `editor_tools` already prints
  the exact command once the preset is created.

## 2. Fall montage — `AEchoEnemy::FallMontage`

Sprint 15's fall-down is the resting state (ragdoll with a
physics asset, a code-driven lying pose without one) but the
body got there with no animation — "a proper fall animation /
montage is still a laptop step". This sprint is the animation
hook, in code: `SetIncapacitated` now tries the montage first.

- `FallMontage` (`UAnimMontage*`, `EditDefaultsOnly`, null
  until assigned) is the fall animation for the takedown.
- `PlayFallMontage()` plays it on the mesh's anim instance
  (`Montage_Play` — a return of 0 means it could not start)
  and binds `HandleFallMontageEnded` to the anim instance's
  `OnMontageEnded`. It returns false when there is no montage,
  no mesh, no anim instance, or the play failed.
- When the montage ends — or is interrupted — the handler
  unbinds itself and calls `ApplyFallDown()`: the ragdoll /
  lying pose takes over, so the body ends up lying in the
  world either way. An interrupted montage still lies down;
  a montage that is not the fall montage (a patrol animation,
  a hit reaction) is ignored.
- The fall-down itself is unchanged, refactored into
  `ApplyFallDown()` so the montage end and the no-montage path
  share it. It is idempotent — a body already lying down does
  not fall twice (the montage end and a second
  `SetIncapacitated` both route there). `bFallMontagePlayed`
  reads whether the montage ran for this takedown.

The order matters and is the point: the montage is the
animation, the fall-down is the resting state. The capsule
was already stopped and the patrol already stopped by
`SetIncapacitated` before the montage plays, so nothing
re-drives the body while it folds; the ragdoll then takes the
mesh, or the lying pose pitches it flat, and the body stays
lying where it fell, still counting toward wave clears.

What the designer must build (on the enemy Blueprint child,
field `FallMontage`):
- **M_EnemyFall** — a `UAnimMontage` on the enemy's skeletal
  mesh: the body folding forward to the ground, ~0.6 s, root
  motion off (the body stays where it was knocked out),
  ending in a lying pose the ragdoll / lying pose then holds.
  Until it exists, takedowns fall exactly as in sprint 15 —
  the montage is the animation, not a gate.

## 3. Niagara smoke — `UEchoToolEffects::SmokeNiagaraSystem`

Sprint 14 named the gap ("Niagara is enabled in the project,
but this hook spawns a Cascade `UParticleSystemComponent`. If
the smoke is built in Niagara instead, the spawn hook needs a
`UNiagaraComponent` version — a follow-up, not done here").
This sprint is the follow-up.

- `SmokeNiagaraSystem` (`UNiagaraSystem*`, `EditDefaultsOnly`,
  null until assigned) is the first choice: when it is set,
  `SpawnSmokeVisual` spawns a `UNiagaraComponent` from it
  (`UNiagaraFunctionLibrary::SpawnSystemAtLocation`) and never
  touches the Cascade template.
- When it is not set, the Cascade path runs exactly as before
  (`SmokeParticleTemplate`, P_Smoke). When neither is set, the
  cloud still caps sight and the log says the visual is
  missing, once per cloud — the same best-effort rule as
  sprint 14.
- `FEchoSmokeVisual` carries both emitters now (`Emitter` /
  `NiagaraEmitter`); exactly one is set for a cloud with a
  visual. The hiss loop attaches to whichever emitter the
  cloud has (both are scene components). `Tick` deactivates
  and destroys the Niagara emitter (`Deactivate()` +
  `DestroyComponent()`) or the Cascade emitter
  (`DeactivateSystem()` + `DestroyComponent()`) when the cloud
  clears, and stops the hiss loop either way. A Niagara spawn
  that fails falls back to the Cascade template, with a log
  line — a broken Niagara system does not cost the cloud its
  picture.
- The module dependency: `Source/ECHO/ECHO.Build.cs` adds
  `"Niagara"` to the public dependencies. The Niagara plugin
  must be enabled in the project — it is on by default in UE
  5.8 template projects; if the editor reports the module
  missing, enable the Niagara plugin and regenerate project
  files.

What the designer must build (on the encounter director
Blueprint child, field `ToolEffects → SmokeNiagaraSystem`):
- **NS_Smoke** — a Niagara system: a smoke-puff emitter,
  lifetime ~20 s (the cloud duration), covering roughly the
  800 cm cloud radius, looping for the cloud's life. The
  component is deactivated and destroyed when the cloud
  clears, so the system does not need to self-terminate — but
  it must not keep emitting after deactivation. Until it
  exists, smoke runs on the Cascade template (P_Smoke) when
  one is assigned, exactly as in sprint 14.

## 4. Wiring summary

| Piece | Owner | Entry point |
|---|---|---|
| MRQ preset spec | Generated (`EchoMRQData`) | `FindPresetForSequence` / `FindPreset` / `GetAllPresets` |
| MRQ apply | `AEchoCinematicDirector` | `PlaySequence` → `ApplyMRQPreset` → `OnMRQPresetApplied`; `GetActiveMRQPreset` |
| Fall montage | `AEchoEnemy` (`SetIncapacitated`) | `PlayFallMontage` → `OnMontageEnded` → `HandleFallMontageEnded` → `ApplyFallDown` |
| Niagara smoke | `UEchoToolEffects` | `SpawnSmokeVisual` (Niagara first, Cascade fallback); `Tick` deactivates / destroys |

## 5. What changed in the docs

- `Docs/cpp-cinematics.md`: MRQ presets are no longer a
  laptop step — the spec table and the apply step are C++;
  the 29 preset *assets* are still the laptop step.
- `Docs/cpp-polish-sprint15.md` §9: the fall montage and the
  Niagara smoke hook are no longer open.
- `Docs/cpp-visuals-gameinstance.md` §2 and §6: the smoke
  hook is Niagara-first now, Cascade as fallback.
- `Docs/cpp-module.md`: ECHO-CODE-16, and the ECHO-CODE-10
  line no longer calls MRQ presets a laptop step.

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`) — designer/laptop step; the cinematic
  director now has the MRQ preset event a render widget can bind.
- **M_SightOutline** (the post-process outline material) and
  **P_Smoke** (the Cascade smoke particle system, the fallback
  when no Niagara system is assigned) — the two assets
  sprint 14 named.
- **NS_Smoke** (the Niagara smoke system) and the 29
  **MRQ_\<SequenceId\>_1080p_Draft** preset assets — the
  assets this sprint names; the C++ is the spec and the hook.
- **M_EnemyFall** (the fall montage) — the asset this sprint
  names; the C++ is the hook and the resting state.
- The four tool sound assets (S_FlareIgnition / S_FlareBurnLoop /
  S_SmokePop / S_SmokeHiss) — the `audio.py` `SFX_EVENTS`
  entries and the audio-director wiring are in since code
  sprint 18 (see `Docs/cpp-destruction-vehicles.md` §3); the
  `.ogg` files are still to-pull.
- Playing the 4 referenced sequences (ULevelSequencePlayer
  wiring), music / lighting / sound wiring for the broadcast
  hooks — in C++ since code sprint 17 (see
  `Docs/cpp-sequences-audio.md`). Chaos destruction geometry,
  BP_Convoy / BP_RamCar and the helicopter mesh — in C++ since
  code sprint 18 (see `Docs/cpp-destruction-vehicles.md`); the
  geometry-collection assets and the meshes themselves are still
  laptop steps.

## 7. Lines to check first on compile

1. `EchoCinematicDirector.h` — `FEchoMRQPreset ActiveMRQPreset`
   as a plain (non-UPROPERTY) member of an AActor holding a
   USTRUCT with UPROPERTY members (same shape as `CurrentSpec`
   — confirm no UHT complaint about a struct member without
   UPROPERTY).
2. `EchoCinematicDirector.cpp` — `ActiveMRQPreset = FEchoMRQPreset();`
   (default-constructing a USTRUCT with FName/FString members
   in an assignment).
3. `EchoCinematicDirector.cpp` — `ApplyMRQPreset` called inside
   `PlaySequence` before the camera spawn (confirm the delegate
   broadcast is safe while the director is mid-play setup).
4. `EchoMRQData.cpp` (generated) — the static-local
   `TArray<FEchoMRQPreset>` built by a lambda in
   `GetAllPresets()` (same shape as the flicker / anchor /
   patrol tables — confirm the lambda-initialised static
   compiles in this module).
5. `EchoEnemy.cpp` — `AnimInstance->Montage_Play(FallMontage)`
   (the return is the length played; confirm 0 is the
   could-not-start case in 5.8, not a valid 0-length play).
6. `EchoEnemy.cpp` — `AnimInstance->OnMontageEnded.AddDynamic(this, &AEchoEnemy::HandleFallMontageEnded)`
   (the `FOnMontageEnded` delegate signature
   `(UAnimMontage*, bool)` and the AddDynamic binding on a
   UFUNCTION with those exact params).
7. `EchoEnemy.cpp` — `AnimInstance->OnMontageEnded.RemoveDynamic(this, &AEchoEnemy::HandleFallMontageEnded)`
   (the matching remove call — confirm the delegate supports
   RemoveDynamic with a member-function pointer in 5.8).
8. `EchoEnemy.h` — `UPROPERTY() TObjectPtr<UAnimMontage> FallMontage`
   with only a forward declaration of `UAnimMontage` in the
   header (same shape as the forward-declared `TObjectPtr`
   members elsewhere — confirm UHT accepts it).
9. `EchoToolEffects.cpp` — `UNiagaraFunctionLibrary::SpawnSystemAtLocation(World, SmokeNiagaraSystem, Location, FRotator::ZeroRotator, FVector::OneVector, true, true, ENCPoolMethod::None, true)`
   (the full argument list — the two bools are
   `bAutoDestroy` / `bAutoActivate`, then the pool method,
   then `bPreCullCheck`; confirm the order in 5.8).
10. `EchoToolEffects.cpp` — `Visual.NiagaraEmitter->Deactivate()`
    on a `UNiagaraComponent` (the deactivate call on the
    component — confirm it stops emission without destroying
    the component, which `DestroyComponent()` then does).
11. `EchoToolEffects.cpp` — the `static_cast<USceneComponent*>`
    on the Niagara / Cascade emitter for `SpawnSoundAttached`
    (the cast from `UNiagaraComponent*` /
    `UParticleSystemComponent*` to their common base).
12. `ECHO.Build.cs` — `"Niagara"` in
    `PublicDependencyModuleNames` (confirm the Niagara plugin
    is enabled in the project, or the module will not resolve
    — see §3).

## 8. Still needs the laptop

- Compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT
  reports, starting with the 12 lines above.
- PIE the MRQ flow: `PlaySequence("LS_Intro_Funeral")` — the
  `OnMRQPresetApplied` delegate should fire with
  `MRQ_LS_Intro_Funeral_1080p_Draft`, and `GetActiveMRQPreset`
  should read 1920×1080 / 24 fps / EXR / burn-in on while it
  plays and default when it finishes. Create the 29 preset
  assets (copy MRQ_Gala_1080p_Draft, point each at its
  sequence) and render one sequence through MRQ to confirm
  the preset the C++ names is the one the queue uses.
- PIE the fall: take an enemy down non-lethally with
  `FallMontage` assigned — the montage should play (~0.6 s),
  then the body should ragdoll (physics asset) or lie flat
  (no physics asset), `bFallMontagePlayed` true, and the wave
  should still clear. With no montage assigned, the fall
  should be exactly the sprint-15 fall.
- PIE the smoke: pop smoke with `SmokeNiagaraSystem` assigned —
  the Niagara cloud should appear and clear after 20 s, the
  hiss loop stopping with it; remove the Niagara system and
  confirm the Cascade template runs instead; remove both and
  confirm the cloud still caps sight with the log line.
- Push all 99 local commits from his laptop (the Nov 22 487 MB bundle
  covers only through `831bb2b` — a fresh bundle is due, on his go).
- Play the QA cases in PIE (all NOT RUN). Import the 108 sourced
  assets and create the 108 Material Instances; run the 12 Blender
  scripts and import the FBX props; MetaHumans, Echo car mesh,
  weapon meshes, NPC Blueprints, VO recording. Everything in "Still
  needs the laptop" from §99 still stands.

## 9. Validator

`cpp_validate.py` gains `validate_mrq_montage_niagara_classes()`:
the generated MRQ table (29 presets, every field against the
Python directors — the test hook), the director apply step
(`ApplyMRQPreset`, `OnMRQPresetApplied`, `GetActiveMRQPreset`,
the `PlaySequence` call, the reset in `RestoreGameplay`), the
fall montage (`FallMontage`, `PlayFallMontage`,
`HandleFallMontageEnded`, `ApplyFallDown`, `bFallMontagePlayed`,
the ragdoll / lying pose still in the fall-down), the Niagara
smoke (`SmokeNiagaraSystem`, `SpawnSystemAtLocation`, the
Cascade fallback, `NiagaraEmitter` on the visual, the Tick
deactivate / destroy, the `Niagara` module in `ECHO.Build.cs`),
the doc, and the closed-ticket check (no leftover ECHO-CODE-16
ticket marker in Source or the new doc).
