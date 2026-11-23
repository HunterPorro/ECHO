# Code sprint 14: Timeline Sight + flare/smoke visuals, GameInstance, load-side checksum verification (ECHO-CODE-14, Nov 22, 2026)

**NOT compiled.** No Unreal toolchain on this VM — nothing here has been
through UBT/UHT. The 12 lines to check first are in §7; the laptop steps
are in §8.

## 1. Timeline Sight visual — `UEchoTimelineSightEffect`

The character has owned the sight's *state* since sprint 6 (hold input,
movement halved, headache drains 2/s, `bIsTimelineSightActive` +
`OnTimelineSightChanged`) and the HUD has shown an indicator — but there
was no visual. This sprint is the visual, as a `UActorComponent` owned
by the character (`TimelineSightEffect`, created in the constructor, so
it exists before `BeginPlay`).

- **Ramp.** `SetSightActive(true/false)` is called from
  `AEchoCharacter::StartTimelineSight` / `StopTimelineSight`. The
  component ramps `CurrentIntensity` 0 → 1 (and back) over
  `SightRampSeconds` = **0.3 s** (a design value — the Python
  directors have no ramp; 0.3 s reads as a breath held, not a switch
  flipped). `GetIntensity()` is the ramped value; the character
  exposes it as `GetTimelineSightIntensity()`, and the HUD reads it
  (`AEchoHUD::GetTimelineSightIntensity`, polled in `UpdateMeters`
  with the same 0.01 epsilon as the meters, firing
  `OnTimelineSightIntensityChanged` on a real change) so the widget
  fades its own highlight with the ramp instead of snapping on the
  on/off event.
- **Grade.** The follow camera's own `PostProcessSettings` are driven
  from the intensity: saturation → **0.7**, film grain → **0.15**,
  vignette → **0.5**, white temperature → **8000 K** (design values —
  the Python directors define no sight grade; the palettes in
  `visual_design.py` sit around saturation 0.65..1.2 and grain
  0.05..0.30, and the sight is the cold, held-breath end of that
  range). This needs **no asset**: `UCameraComponent::PostProcessSettings`
  is applied by the renderer on that camera, so the grade shift is
  visible the moment this compiles. The camera's base values are
  captured in `BeginPlay` and restored exactly (overrides cleared)
  when the intensity returns to 0, so a level that already grades
  its camera is not clobbered.
- **Highlight.** While the sight is on, the focused interactable (the
  interaction component's focus — the thing the sight is *for*: "read
  the room") gets custom-depth stencil **1** on every primitive
  component (`SetRenderCustomDepth(true)` +
  `SetCustomDepthStencilValue(1)`); the stencil comes off when the
  sight stops, the focus changes, or the component ends play. The
  flags are the engine hook — the outline itself needs the material
  below. Enemies, patrol routes, and anchor flickers are NOT
  highlighted: the focused interactable is the concrete, defensible
  scope; a wider highlight set is a follow-up, not invented here.
- **Outline material (laptop asset).** `SightOutlineMaterial`
  (`EditDefaultsOnly`, `UMaterialInterface*`, null until assigned) is
  created into a dynamic instance once, added to the camera's
  blendables once (`AddOrUpdateBlendable`), and its scalar parameter
  **`"SightIntensity"`** is driven every tick. The blendable is never
  removed — at intensity 0 the material must pass the scene through
  unchanged, so removing it would only risk a one-frame pop. What the
  designer must build (on the character Blueprint child, field
  `TimelineSightEffect → SightOutlineMaterial`):
  - **M_SightOutline** — a post-process material (Material Domain:
    Post Process) that reads the scene's custom-depth stencil, draws
    an outline where the stencil is 1, scales it by the scalar
    parameter `SightIntensity`, and outputs the scene unchanged at
    `SightIntensity` = 0.
  - Until it exists, the grade shift still works; the outline just
    does not render.

## 2. Flare / smoke visuals — `UEchoToolEffects`

The director has owned the tools' *fiction* since sprint 8
(`ApplyFlare` pulls patrols to the light, `ApplySmoke` caps sight at
800 cm for 20 s) but there was nothing to see. `UEchoToolEffects` is
the visual: a `UObject` owned by the encounter director
(`CreateDefaultSubobject`, the same shape as the set-piece director's
convoy chase and the manager's level loader), called from
`ApplyFlare` / `ApplySmoke` and ticked from the director's `Tick`.

- **Flare.** `SpawnFlareVisual(Location)` spawns a real `APointLight`
  at the flare location (1500 cm ahead of the player, where
  `UseFlare` put it): red-orange (`FLinearColor(1.0, 0.35, 0.08)`),
  intensity `FlareLightIntensity` = **5000** (EditDefaultsOnly, tune
  in the editor), attenuation radius 1500 cm (the tool's own range,
  `EchoCombat::FlareRangeCm`). The light decays linearly to 0 over
  `FlareDurationSeconds` = **30 s** (a design value, now in
  `EchoCombatTypes.h` — the Python directors give no duration; the
  fiction is "for one crossing", `weapons.py` flare_gun note) and is
  then destroyed. No asset needed — the light is spawned from code.
- **Smoke.** `SpawnSmokeVisual(Location, DurationSeconds)` spawns a
  particle emitter at the cloud location for the cloud's lifetime
  (`SmokeDurationSeconds`, 20 s), from `SmokeParticleTemplate` — a
  `UParticleSystem` assigned in the editor. **Null until assigned:**
  the cloud still works mechanically (the sight cap is the contract)
  and the log says the visual is missing, once per cloud. When the
  time is up the emitter is deactivated and destroyed. What the
  designer must build (on the encounter director Blueprint child,
  field `ToolEffects → SmokeParticleTemplate`):
  - **P_Smoke** — a Cascade particle system (`UParticleSystem`):
    a smoke-puff sprite, lifetime ~20 s (the cloud duration),
    covering roughly the 800 cm cloud radius. This is the
    fallback when no Niagara system is assigned.
  - The Niagara version of the hook is in C++ since code sprint
    16 (`UEchoToolEffects::SmokeNiagaraSystem`, NS_Smoke —
    Niagara first, Cascade as fallback; see
    `Docs/cpp-mrq-montage-niagara.md`).
- **The visuals are best-effort, never the contract.** A flare with
  no light still pulls patrols; smoke with no emitter still caps
  sight. And the visuals are spawned *before* the active-encounter
  gate in `ApplyFlare` / `ApplySmoke`: the flare burns and the smoke
  pops even when the encounter is not active, because `UseFlare` /
  `UseSmoke` spend the charge either way — the mechanical effect
  (suspicion pull / sight cap) still needs an active encounter.
  The one edge this does NOT cover: `UseFlare` / `UseSmoke` with no
  encounter director at all (no director placed in the level) spawn
  no visual, because there is no director to own the effects object
  — the charge is still spent, there is just nothing to see. The
  director exposes the active visuals (`GetActiveFlareVisuals` /
  `GetActiveSmokeVisuals`, and `ToolEffects` itself) for the HUD and
  level code.

## 3. GameInstance — `UEchoGameInstance`

The proper long-term home for the loader's cross-level state, since
sprint 12 named it as "a laptop step" and this sprint builds it. A
hard `OpenLevel` destroys the time-travel manager and its loader
with the old level, so the pending load and the return anchor have to
live somewhere that survives level travel — the GameInstance lives
for the whole session, across every `OpenLevel`.

- **Fields.** `PendingLoadMapName`, `ReturnAnchorId`,
  `ReturnMapName` — the loader's whole cross-level state, nothing
  else. The campaign save (`CurrentSave`), the player settings
  (`PlayerSettings`), and the session difficulty still live on the
  game mode: the GameInstance is not a second save system, and
  nothing here is persisted to disk.
- **Wiring.** `Config/DefaultEngine.ini`,
  `[/Script/EngineSettings.GameMapsSettings]`,
  `GameInstanceClass=/Script/ECHO.EchoGameInstance`. (The `.uproject`
  has no GameInstance key — the engine setting is the place.)
- **Migration.** The loader reads and writes all three fields
  through `GetStored*` / `SetStored*`, which prefer the GameInstance
  (`GetEchoGameInstance`, via `UGameplayStatics::GetGameInstance`)
  and fall back to the process-lifetime statics only when the
  world's GameInstance is *not* an `UEchoGameInstance` (a test
  world, or a project that has not picked up the `.ini` yet). The
  statics are the fallback, not a second source of truth: the loader
  never reads both, and never writes one while reading the other.
  `LoadMapForAnchor`, `ReturnToPreviousAnchor`, `NotifyLevelLoaded`,
  the getters, and `ClearPendingLoad` all go through the helpers —
  their behaviour is unchanged, only the home moved.
- **Laptop check.** Confirm Project Settings shows
  `EchoGameInstance` as the GameInstance class after the first
  editor launch with the new `.ini` (a stale editor `.ini` cache
  would silently keep the default GameInstance, and the loader
  would silently use the statics — same behaviour, wrong home).

## 4. Load-side checksum verification — `UEchoSaveLoader`

Sprint 4 named the gap ("the checksum is read but NOT verified: the
Python checksum is SHA-256, which is not in UE's public crypto
API"); sprint 13 closed it part-way (`FEchoSha256` + the writer).
This sprint closes it: the loader now **verifies** the checksum on
load.

- **Rule, verbatim from `game_state.py validate_save_dict`.** A save
  with **no** checksum field is a legacy (pre-v4) save and loads. A
  save whose checksum is **present but wrong** is refused — null +
  error, never a crash — with the Python's own error words:
  `"checksum mismatch — file may be corrupt or tampered with"`. The
  checksum is SHA-256 over the canonical JSON of the payload
  *without* the checksum field, first 16 hex chars
  (`game_state.py _save_checksum`) — the same canonical form
  `WritePythonSave` signs with, so a file this loader wrote
  verifies here.
- **Where.** `VerifySaveChecksum` (anonymous namespace in
  `EchoSaveLoader.cpp`, reusing the writer's `AppendCanonicalObject`
  + `PythonIntFields`) is called in `LoadFromJsonString` right after
  the version check and before any field is read — so a tampered
  file never half-loads — and in `ValidateJsonString` after its
  version check, so validation matches `validate_save_dict`.
- **What it bites on.** A UE JSON sidecar written by `SaveToJsonString`
  carries **no** checksum field, so it loads as a legacy save, exactly
  as before. Verification bites on Python-format saves: the ones
  `WritePythonSave` writes, and any hand-edited file. The save menu
  already shows a refused slot as corrupt and never loads it.
- **Behaviour change, stated plainly.** Before this sprint the loader
  trusted whatever JSON it was handed (the Python converter was the
  only checksum check). Now the C++ loader refuses a tampered
  Python-format save itself. Nothing else about the tolerant load
  changed: newer-than-v6 is still refused, unknown chapters/states
  still fall back to the prologue, headache is still clamped.

## 5. Wiring summary

| Piece | Owner | Entry point |
|---|---|---|
| `UEchoTimelineSightEffect` | `AEchoCharacter` (`TimelineSightEffect`) | `Start/StopTimelineSight` → `SetSightActive`; `GetTimelineSightIntensity` |
| Sight intensity (HUD) | `AEchoHUD` | `GetTimelineSightIntensity` + `OnTimelineSightIntensityChanged`, polled in `UpdateMeters` |
| `UEchoToolEffects` | `AEchoEncounterDirector` (`ToolEffects`) | `ApplyFlare` / `ApplySmoke` spawn; director `Tick` advances |
| `UEchoGameInstance` | Project (`.ini`) | Loader's `GetStored*` / `SetStored*` |
| Checksum verification | `UEchoSaveLoader` | `LoadFromJsonString`, `ValidateJsonString` |

## 6. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`) — designer/laptop step; the HUD now exposes the
  sight intensity event the widget binds.
- **M_SightOutline** (the post-process outline material) and
  **P_Smoke** (the smoke particle system — the Cascade fallback
  when no Niagara system is assigned) — the two assets §1–§2 name.
- The 29 **MRQ_\<SequenceId\>_1080p_Draft** preset assets —
  in C++ since code sprint 16 (`FEchoMRQData` + the director's
  `ApplyMRQPreset`; see `Docs/cpp-mrq-montage-niagara.md`).
- The incapacitated fall-down pose / ragdoll — in C++ since code
  sprint 15 (`AEchoEnemy::SetIncapacitated` ragdolls the mesh
  when it has a physics asset, pitches it flat by code when it
  does not — see `Docs/cpp-polish-sprint15.md`). A proper fall
  animation / montage is in C++ since code sprint 16
  (`AEchoEnemy::FallMontage`, played first with the ragdoll /
  lying pose taking over when it ends — see
  `Docs/cpp-mrq-montage-niagara.md`).
- Lockpick movement cancellation — in C++ since code sprint 15
  (the combat component ticks while a hold runs and cancels on
  mantle / moved 25 cm / unfocused, with `OnLockpickCancelled` —
  see `Docs/cpp-polish-sprint15.md`).
- A wider Timeline Sight highlight set — in C++ since code sprint
  15 (living enemies on stencil 1 within 2000 cm, spotted-route
  waypoints and the 125 generated flicker points as HUD points,
  budget 12 points / 8 enemies — see
  `Docs/cpp-polish-sprint15.md`).
- Flare / smoke audio — in C++ since code sprint 15 (four
  `USoundBase` slots on the director's `ToolEffects`, one-shots +
  loops, stopped on expiry — see `Docs/cpp-polish-sprint15.md`)
  and wired through the audio director since code sprint 18
  (see `Docs/cpp-destruction-vehicles.md` §3). The four sound
  assets and the `.ogg` files behind them are still laptop /
  audio-pass steps.
- A Niagara version of the smoke spawn hook — in C++ since code
  sprint 16 (`UEchoToolEffects::SmokeNiagaraSystem`, Niagara
  first with the Cascade template as fallback — see
  `Docs/cpp-mrq-montage-niagara.md`).

## 7. Lines to check first on compile

1. `EchoTimelineSightEffect.cpp` — `SightCamera->PostProcessSettings.ColorSaturation` / `.FilmGrainIntensity` / `.VignetteIntensity` / `.WhiteTemp` and the `bOverride_*` flags (the `FPostProcessSettings` member names).
2. `EchoTimelineSightEffect.cpp` — `SightCamera->AddOrUpdateBlendable(SightOutlineInstance)` (the method on `UCameraComponent`; the blendable must be a `UMaterialInterface`).
3. `EchoTimelineSightEffect.cpp` — `UMaterialInstanceDynamic::Create(SightOutlineMaterial, this)` (a component as the outer).
4. `EchoTimelineSightEffect.cpp` — `Actor->GetComponents<UPrimitiveComponent>(Primitives)` (the templated `GetComponents` on `AActor`).
5. `EchoTimelineSightEffect.h` — `UPROPERTY() TObjectPtr<UMaterialInstanceDynamic> SightOutlineInstance` (a UObject member on a component class).
6. `EchoToolEffects.cpp` — `World->SpawnActor<APointLight>(APointLight::StaticClass(), Location, FRotator::ZeroRotator)` (APointLight spawnable; include `Engine/PointLight.h`).
7. `EchoToolEffects.cpp` — `Light->GetComponentByClass<UPointLightComponent>()` (the template method on `AActor`).
8. `EchoToolEffects.cpp` — `UGameplayStatics::SpawnEmitterAtLocation(World, SmokeParticleTemplate, Location, FRotator::ZeroRotator, true)` (signature and return type).
9. `EchoToolEffects.cpp` — `Visual.Emitter->DeactivateSystem()` + `DestroyComponent()` on a `UParticleSystemComponent`.
10. `EchoEncounterDirector.cpp` — `CreateDefaultSubobject<UEchoToolEffects>(TEXT("ToolEffects"))` for a plain `UObject` subobject of an actor (same shape as sprint 12's level loader — flagged there too).
11. `EchoLevelLoader.cpp` — `UGameplayStatics::GetGameInstance(this)` (the world-context argument; the cast to `UEchoGameInstance`).
12. `EchoSaveLoader.cpp` — `Payload->Values.Add(Pair.Key, Pair.Value)` (writing into an `FJsonObject`'s `Values` map directly) and `AppendCanonicalObject(Canonical, Payload, PythonIntFields, true)` with a `TSharedRef` argument.

## 8. Still needs the laptop

- Compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT
  reports, starting with the 12 lines above.
- PIE the sight flows: hold Timeline Sight, the grade desaturates /
  cools / grains / vignettes over ~0.3 s and restores on release;
  the focused interactable carries stencil 1 while the sight is on
  (visible only once M_SightOutline exists); the HUD's intensity
  event fires through the ramp.
- PIE the tool flows: fire a flare, the light appears 1500 cm ahead
  and decays over 30 s; pop smoke, the emitter appears (once P_Smoke
  is assigned) and clears after 20 s; with no template assigned the
  cloud still caps sight and the log says the visual is missing.
- PIE the GameInstance flow: `TravelToAnchor("A2")` jumps +30
  headache, loads the map, and `ReturnToPreviousAnchor` loads the
  hub back — with Project Settings confirming `EchoGameInstance` is
  the GameInstance class.
- Export a Python save from C++ and load it back through the loader
  (checksum verifies); hand-edit one character of the file and
  confirm the loader refuses it with the checksum error; load a
  pre-v4 save with no checksum field and confirm it still loads.
- Push all 95 local commits from his laptop (the Nov 22 487 MB bundle
  covers only through `831bb2b` — a fresh bundle is due, on his go).
- Play the QA cases in PIE (all NOT RUN). Import the 108 sourced
  assets and create the 108 Material Instances; run the 12 Blender
  scripts and import the FBX props; MetaHumans, Echo car mesh,
  weapon meshes, NPC Blueprints, VO recording. Everything in "Still
  needs the laptop" from §97 still stands.

## 9. Validator

`cpp_validate.py` gains `validate_visuals_gameinstance_classes()`:
the sight effect (class, ramp, grade, highlight, outline material,
character + HUD wiring), the tool effects (class, flare light,
smoke emitter, director ownership + spawn calls + tick, the
`FlareDurationSeconds` constant), the GameInstance (class, three
fields, the `.ini` line, the loader's `GetEchoGameInstance` +
statics fallback), the checksum verification (the verifier, the
error words, the calls in `LoadFromJsonString` +
`ValidateJsonString`), the doc, and the closed-ticket check (no
TODO (ECHO-CODE-14) in Source or the new doc). Plus a test hook:
the Python mirror writes a save, `validate_save_dict` passes it
clean, and a tampered copy fails with the checksum error — the
rule the C++ implements, proven on the Python side.
