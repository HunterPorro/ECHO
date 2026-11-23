# Code sprint 20: the SoundMix + the paper-tear ripple material hook + the rotor Niagara hook (ECHO-CODE-20, Nov 22, 2026)

**NOT compiled.** No Unreal toolchain on this VM — nothing here has been
through UBT/UHT. The 12 lines to check first are in §6; the laptop steps
are in §7.

This sprint closes the last three small hooks the earlier sprints left
open as laptop steps: the SoundMix asset behind the audio director's
ducking, the paper-tear ripple material behind the destruction
fallback, and the rotor Niagara behind the helicopter's spin. All
three are code-only: no `.uasset` is created here — the C++ holds the
spec and drives what the engine already has, and names the assets
Hunter must create or assign on his laptop.

**Current state:** 101 total commits (100 Cooper + Hunter's initial repo
commit), tree clean, `Source/ECHO/` 43 headers / 43 sources (41 + the
two new pairs this sprint). No gameplay counts changed (hook sprint,
not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests,
72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces,
54 anchors, 41 music cues, 77 SFX events, 14 ambience beds, 5 ducking
contexts, 520 QA cases all NOT RUN.

## 1. The SoundMix — `UEchoSoundMix`

Sprint 17 left the SoundMix asset as a laptop step, and the audio
director applied ducking volumes directly to its own music component
(`UpdateMusicVolume`, set from the base volume each time, never
compounded). The director could only duck its own component — the
rest of the mix, and the crowd bus the `gala_speech` context ducks
-9 dB, were out of its reach. The C++ side is now done.

`UEchoSoundMix` (owned by the audio director, created in its
constructor like the fail-state listener on the game mode) holds the
mix spec from the Python audio data (`audio.py` MIX_DUCKING — 5
ducking contexts, mirrored by `Kit/tools/gen_audio_data.py` into
`EchoAudioData` as `FEchoDuckingContext`: music / ambience / crowd dB
per context) and drives the assigned `USoundMix` through
`PushSoundMixModifier` / `PopSoundMixModifier`:

| Context | Music dB | Ambience dB | Crowd dB |
|---|---|---|---|
| dialogue_choice_open | -12 | -3 | 0 |
| dialogue_line_playing | -6 | 0 | 0 |
| gala_speech | 0 | 0 | -9 |
| ripple_playing | -6 | -6 | 0 |
| convoy_chase | 0 | -3 | 0 |

- `ApplyDuckingContext(ContextId)` looks the context up in the
  generated table (an unknown id logs and returns false), writes
  the dB map into the mix's `SoundClassEffects` — one
  `FSoundClassAdjuster` per assigned sound class (music,
  ambience, crowd), set from the table each time, never compounded
  — and pushes the mix. A context change re-pushes (pop, then
  push) so the edited adjusters take effect. A bus with no sound
  class assigned is simply not ducked by the mix, and the log
  says which class is missing (only when that bus's duck is
  non-zero, so clearing the mix stays quiet).
- `ClearDucking()` restores the adjusters to 1.0 (so the mix asset
  is left exactly as the designer made it) and pops the mix.
- `PushMix()` / `PopMix()` are the raw push / pop, for Blueprint
  callers that drive the mix outside a ducking context (a menu
  that wants the mix up while the game is paused). Pushing twice
  is a no-op; popping when not pushed is a no-op.
- `OnDuckingChanged` broadcasts the context id (NAME_None on
  clear) and all three dB values — the crowd dB the audio
  director's own broadcast does not carry.

The audio director's routing changed with it (`ApplyDucking` /
`ClearDucking`): when a SoundMix asset is assigned on the
director's `SoundMix`, the duck is driven through the mix and the
direct volume path is NOT also applied — the two never stack, so a
ducked bus is ducked once, by whichever path owns it. When the mix
path fails (no mix assigned, or no world to push into), the call
falls through to the direct path, which is unchanged: the music
component's volume is set from the base and the ducking dB, and
`OnDuckingChanged` still broadcasts. `ClearDucking` pops the mix
when the mix owns the current duck, then restores the component
volume. The `gala_speech` context is the one that proves the mix
matters: it ducks only the crowd bus, so with no mix assigned the
direct path ducks nothing at all for it (the log used to say the
broadcast was "for the mix" — now the mix is real).

One transition case is handled, not left: if a cue is already
playing under a direct duck and the next `ApplyDucking` takes the
mix path, the component is restored to its base volume first
(`UpdateMusicVolume` with a 0 dB duck), so the old direct duck
does not linger under the mix duck.

What the designer must build (on the game mode's audio director,
field `SoundMix`):
- **M_ECHO_Mix** — one `USoundMix` asset. Its `SoundClassEffects`
  are written by this class at runtime, so the asset needs no
  per-context setup in the editor: create the mix, leave its
  adjusters at 1.0, assign it.
- **The three sound classes** — `MusicSoundClass`,
  `AmbienceSoundClass`, `CrowdSoundClass` on the same object:
  the sound classes the game's music, ambience, and crowd sounds
  are already routed through (or new ones, if the sounds are not
  classed yet — the classes are the point: a bus the sounds do
  not use cannot be ducked). Until a class is assigned, its bus
  is not ducked by the mix.
- The player settings' volumes still scale the components (music
  70 / master 80 defaults) — the mix ducks on top of them, it
  does not replace them.

## 2. The paper-tear ripple material hook — `UEchoPaperTearRipple`

Sprint 18's destruction fallback fired `OnDestructionFallback` and
said the level applies the paper-tear ripple material or hides the
prop. The C++ hook behind that broadcast is now done.

`UEchoPaperTearRipple` (owned by the destruction hook, created in
its constructor) drives the ripple on a prop actor:

- `PlayRipple(Prop, PieceId, Label)` creates a
  `UMaterialInstanceDynamic` from the assigned ripple material and
  sets it on every material slot of every mesh on the prop, then
  ramps the scalar parameter `RippleProgress` 0 -> 1 over
  `RippleDurationSeconds` (1.0 s by default — a design value, the
  Python directors give no duration; the ripple is the "time is
  like paper" tear, `settings.py` RIPPLE_LOOK) on a ~30 Hz timer.
  `OnRippleFinished` broadcasts when the ramp completes, and the
  material stays at 1.0 — torn. A tear does not untorn.
- The hide fallback is in C++ now, not the level: when no ripple
  material is assigned, or the prop has no mesh with a material
  slot, the prop is hidden (`SetActorHiddenInGame`) and
  `OnRippleHidden` broadcasts. The piece still plays either way.
- One ripple at a time: a second `PlayRipple` while one is running
  snaps the old one to torn (1.0, its finish broadcasts) and
  starts the new one. Destruction events in a piece fire seconds
  apart and the ramp is 1 s, so in practice they never overlap —
  the rule is there so a replayed piece cannot leave two ramps
  fighting over the timer.

The destruction hook runs it on the fallback path — with a guard
that matters. `ApplyDestruction` still fractures the per-label
collection first, then the tag fallback; only when neither finds
geometry does it reach the ripple, and only for the labels in
`RippleLabels` (the two paper-tear events in the Python directors):

| Label | Piece | Why it ripples |
|---|---|---|
| paper tears around the ring | lab_portal | the air tears, RIPPLE_LOOK — a material, not a collection |
| the tear reaches the station | severed_line | the track tears ahead of the platform, paper-tear ripple |

The other fallback labels are deliberately NOT rippled, and the
doc says so on the header itself so a designer does not add one
by mistake:
- **"the escort flips"** (convoy_ram) — the flip itself is the
  chase's `Pit()`; rippling the RamCar would hide the car the
  flip needs.
- **"the doors open"** (bridge_van) — the van doors slide; the van
  must stay visible.

For those two, the fallback broadcast is the whole fallback, as
before. A designer adds a label to `RippleLabels` to ripple any
other fallback event. The prop the hook drives is the first actor
tagged `Destruction_<PieceId>` — so the lab ring must be tagged
`Destruction_lab_portal` (or the level calls `PlayRipple` directly
with the ring actor through `Destruction->GetPaperTearRipple()`).
`OnDestructionFallback` still broadcasts after the hook runs, so a
level that already acts on the hook keeps working.

What the designer must build (on the set-piece director, field
`Destruction -> PaperTearRipple -> RippleMaterial`):
- **M_RippleTear** — a material with a scalar parameter named
  `RippleProgress` (the parameter name is editable on the hook):
  0 is the intact prop, 1 is fully torn (torn edges, ash, the
  tear spreading from the ring / the track). It is applied to
  every slot of every mesh on the prop, so build it as a full
  replacement, not an overlay. Until it exists, the prop is
  hidden instead — the piece still plays.

## 3. The rotor Niagara hook — `AEchoHelicopter::RotorNiagaraSystem`

Sprint 18 left the rotor Niagara as a laptop step (the helicopter
rotor spins in code at 1440 deg/s). The hook is now C++.

- `RotorNiagaraSystem` (`UNiagaraSystem*`, null until assigned) is
  the rotor wash / dust slot on the helicopter. `BeginPlay` spawns
  it attached to the root at the origin when assigned
  (`SpawnSystemAttached`, not auto-activated); `UpdateRotorNiagara`
  activates it while the rotor spins and deactivates it when the
  rotor stops, so a parked helicopter kicks up no dust.
- It is driven with the rotor speed, live: while spinning, the
  component's float user parameter `RotorSpeed` (degrees per
  second) is set from the rotor speed on every `StartRotor` /
  `StopRotor` / `SetRotorSpeed`, so a system whose parameter
  scales its emission strengthens as the rotor spins up — no
  respawn to retune it. A system with no parameter of that name
  ignores the set and plays at its authored rate.
- The code spin is the fallback, and it is untouched: `Tick`
  still rotates the rotor mesh at `RotorSpeed`, so with no
  Niagara system assigned the helicopter still flies and the
  blades still spin — the wash is simply absent, and the log says
  so once in `BeginPlay`. The Niagara hook adds the wash; it does
  not replace the mesh spin.

What the designer must build (on the helicopter Blueprint child,
field `RotorNiagaraSystem`):
- **NS_RotorWash** — a Niagara system for the rotor wash / dust
  kicked up under the helicopter, with a float user parameter
  named `RotorSpeed` (degrees per second). The system itself
  shapes the wash (it spawns at the helicopter's origin — a
  designer offsets the component's relative location on the
  Blueprint child if the wash should sit lower).

## 4. What changed in the docs

- `Docs/cpp-sequences-audio.md`: the SoundMix asset is no longer a
  laptop step — the C++ side is this sprint; the M_ECHO_Mix asset
  and the three sound-class slots are the remaining step.
- `Docs/cpp-destruction-vehicles.md`: the paper-tear ripple
  material and the rotor Niagara are no longer laptop steps — the
  hooks are C++; the M_RippleTear material and the NS_RotorWash
  system are the remaining steps.
- `Docs/cpp-compile-readiness.md` §6: the SoundMix asset, the
  ripple material, and the rotor Niagara are no longer on the
  laptop asset list as unwired hooks — the hooks are C++, the
  assets are the step. (The doc's §3 first-compile list is
  unchanged: nothing in this sprint changes the ranked items.)
- Build guide + Grok handoff + `echo_validate` pins moved
  100 -> 101 / sprint 19 -> sprint 20. (The older design docs
  still quote their own counts as of their writing, left alone.)

## 5. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`, the loading screen) — designer/laptop steps;
  the C++ code-behind is done (sprints 11, 13).
- **M_ECHO_Mix** (the SoundMix asset) and the three sound-class
  assignments — the mix C++ is this sprint; the asset is the step.
- **M_RippleTear** (the paper-tear ripple material, scalar
  `RippleProgress`) — the hook is this sprint; the material is
  the step.
- **NS_RotorWash** (the rotor wash Niagara system, float parameter
  `RotorSpeed`) — the hook is this sprint; the system is the step.
- **M_SightOutline** (the post-process outline material) and
  **P_Smoke** (the Cascade smoke particle system) — the two assets
  sprint 14 named.
- **NS_Smoke** (the Niagara smoke system), **M_EnemyFall** (the
  fall montage), and the 29 **MRQ_\<SequenceId\>_1080p_Draft**
  preset assets — the assets sprint 16 named.
- **The 4 LevelSequence assets** (LS_Prologue_Unveiling,
  LS_Trial1_Shift, LS_Trial1_Flythrough, LS_Ripple_Demo) — the
  assets sprint 17 named.
- **The geometry-collection assets** — one per destructible prop
  (StationPlatform 40 pieces, the station roof, the
  ElevatedTrack, the Chicago flat door panel, the lab door
  panel); the hook fractures what the designer assigns.
- **BP_Convoy / BP_RamCar meshes and the helicopter mesh +
  rotor mesh** — the actors drive what the designer assigns.
- **The four tool `.ogg` files** — the events and the wiring are
  sprint 18; no file sourced yet, to-pull.
- **The per-id sound assets** — a `USoundBase` per music cue (41),
  per SFX event (77), and per ambience state (14), assigned in
  the `MusicCueSounds` / `SfxSounds` / `AmbienceSounds` maps on
  the game mode's audio director.
- **The 108 sourced Poly Haven assets + their Material Instances.**

## 6. Lines to check first on compile

1. `EchoSoundMix.cpp` — `SoundMix->SoundClassEffects` (the
   `TArray<FSoundClassAdjuster>` member on `USoundMix` in 5.8 —
   confirm it is public and writable at runtime, and that the
   pushed mix hears edits made after the asset was created).
2. `EchoSoundMix.cpp` — the `FSoundClassAdjuster` fields set here
   (`SoundClass`, `VolumeAdjuster`, `PitchAdjuster` — confirm the
   field names in 5.8, and whether the struct needs
   `VoiceCenterChannelVolumeAdjuster` / `bApplyToChildren` set
   explicitly or defaults hold).
3. `EchoSoundMix.cpp` — `UGameplayStatics::PushSoundMixModifier(World, SoundMix)`
   and `PopSoundMixModifier(World, SoundMix)` (confirm the 5.8
   signatures take the world context object first, and that
   popping then re-pushing the same mix is the way to re-apply
   edited adjusters — if the engine ignores a re-push of an
   already-pushed mix, the pop-then-push in
   `ApplyDuckingContext` is load-bearing).
4. `EchoAudioDirector.cpp` — `CreateDefaultSubobject<UEchoSoundMix>(TEXT("SoundMix"))`
   in the audio director's constructor (a plain `UObject`
   subobject of a `UObject` — the same shape as sprint 12's
   level loader and sprint 14's tool effects on actors; confirm
   the nested-subobject shape compiles, as flagged in the
   compile-readiness audit's also-watch cluster).
5. `EchoDestruction.cpp` — `CreateDefaultSubobject<UEchoPaperTearRipple>(TEXT("PaperTearRipple"))`
   in the destruction hook's constructor (same nested-subobject
   shape as #4).
6. `EchoDestruction.h` — the `TArray<FName> RippleLabels` member
   with an initializer list in the header (`= { FName(TEXT(...)),
   FName(TEXT(...)) }` — confirm the default member init holds
   for a `UPROPERTY` array).
7. `EchoPaperTearRipple.cpp` — `World->GetTimerManager().SetTimer(RippleTimerHandle, this, &UEchoPaperTearRipple::AdvanceRipple, RippleStepSeconds, true)`
   (confirm the timer binding accepts the `UFUNCTION`
   `AdvanceRipple` member-function pointer on a `UObject`).
8. `EchoPaperTearRipple.cpp` — `Mesh->GetNumMaterials()` on a
   `UPrimitiveComponent` (confirm the method exists on the
   primitive component itself, not only on mesh components —
   the Timeline Sight effect's `GetComponents<UPrimitiveComponent>`
   is the same shape, flagged in sprint 14).
9. `EchoPaperTearRipple.cpp` — `UMaterialInstanceDynamic::Create(RippleMaterial, this)`
   (the same call as the Timeline Sight effect's outline
   instance — confirm it accepts a `UMaterialInterface`).
10. `EchoConvoyVehicles.cpp` — `UNiagaraFunctionLibrary::SpawnSystemAttached(RotorNiagaraSystem, RootComponent, NAME_None, FVector::ZeroVector, FRotator::ZeroRotator, EAttachLocation::KeepRelativeOffset, true, false)`
    (confirm the argument order in 5.8, and that `bAutoActivate
    = false` leaves the component spawned but inactive until
    `Activate(true)`).
11. `EchoConvoyVehicles.cpp` — `RotorNiagara->SetFloatParameter(FName(TEXT("RotorSpeed")), RotorSpeed)`
    (confirm `SetFloatParameter` exists on `UNiagaraComponent`
    and silently ignores a system with no parameter of that
    name, rather than logging an error per call).
12. `EchoConvoyVehicles.h` — the `TObjectPtr<UNiagaraSystem>` /
    `TObjectPtr<UNiagaraComponent>` `UPROPERTY` members with
    only forward declarations of the Niagara types in the header
    (the same `TObjectPtr` forward-declaration pattern as the
    rest of the module — confirm UHT accepts it for Niagara
    types).

## 7. Still needs the laptop

- Compile the `ECHOEditor` target in UE 5.8 and fix whatever
  UBT/UHT reports, starting with the 12 lines above.
- PIE the mix: assign M_ECHO_Mix and the three sound classes,
  then `ApplyDucking("dialogue_choice_open")` — the music should
  drop 12 dB and the ambience 3 dB through the mix, and
  `ClearDucking` should restore them. `ApplyDucking("gala_speech")`
  should duck the crowd 9 dB and nothing else. Remove the mix and
  confirm the direct path ducks the music component instead (and
  `gala_speech` ducks nothing, as before). Assign the mix but no
  crowd class and confirm the log names the missing class.
- PIE the ripple: tag a prop `Destruction_lab_portal`, assign
  M_RippleTear, run `lab_portal` — the ring should tear over ~1 s
  and `OnRippleFinished` should fire; the piece should still play.
  Remove the material and confirm the prop hides instead and
  `OnRippleHidden` fires. Run `convoy_ram` ("the escort flips")
  with the RamCar tagged and confirm the car is NOT hidden or
  rippled — the PIT flip is the only effect.
- PIE the rotor: assign NS_RotorWash, fly the helicopter — the
  wash should spawn under it, strengthen with the rotor speed,
  and stop when the rotor stops. Remove the system and confirm
  the helicopter still flies and the rotor still spins, with the
  log line and no wash.
- Build M_ECHO_Mix (+ the three sound classes), M_RippleTear
  (scalar `RippleProgress`), and NS_RotorWash (float parameter
  `RotorSpeed`); tag the lab ring `Destruction_lab_portal`.
- Push all 101 local commits from his laptop (the Nov 22 487 MB
  bundle covers only through `831bb2b` — a fresh bundle is due,
  on his go).
- Play the QA cases in PIE (all NOT RUN). Import the 108 sourced
  assets and create the 108 Material Instances; run the 12 Blender
  scripts and import the FBX props; MetaHumans, Echo car mesh,
  weapon meshes, NPC Blueprints, VO recording. Everything in
  "Still needs the laptop" from §100 still stands.

## 8. Validator

`cpp_validate.py` gains `validate_mix_ripple_rotor_classes()`:
the mix (the `USoundMix` slot, the three sound-class slots, the
Push/Pop modifier drive, the per-context adjusters written from
the MIX_DUCKING table — every context's dB values against
`audio.py`, the test hook — and the audio director's routing:
mix when assigned, direct volume ducking as the fallback, never
both), the ripple (the material slot, the `RippleProgress`
parameter, the 1.0 s ramp, the hide fallback, the delegates; the
destruction hook's `RippleLabels` — the two tear labels only —
and the fallback branch calling the hook while still
broadcasting), the rotor (the Niagara system slot, the spawn when
assigned, the `RotorSpeed` parameter driven with the rotor speed,
the deactivate on stop, the code spin still present as the
fallback), the doc, and the closed-ticket check (no leftover
ECHO-CODE-20 ticket marker in Source or the new doc).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No
push (no git auth on this VM). No bundle built or uploaded — that needs
Hunter's go.
