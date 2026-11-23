# Code sprint 17: the 4 referenced sequences + music / lighting / sound wiring (ECHO-CODE-17, Nov 22, 2026)

**NOT compiled.** No Unreal toolchain on this VM — nothing here has been
through UBT/UHT. The 12 lines to check first are in §6; the laptop steps
are in §7.

This sprint closes the two cinematic / audio items the earlier sprints left
open: the 4 referenced sequences, which sprint 10 refused with a log line
because they need ULevelSequencePlayer wiring, and the music / lighting /
sound wiring for the broadcast hooks, which sprint 10 left as "the laptop
wires it". Both are code-only: no `.uasset` is created here — the C++ holds
the data and drives what the engine already has, and names the assets
Hunter must create or assign on his laptop.

## 1. The 4 referenced sequences — `AEchoCinematicDirector::PlayReferencedSequence`

Sprint 10's refusal is gone. `PlaySequence` now routes: a shot-interpolated
sequence (the 29 in `SEQUENCES`) plays through the shot clock exactly as
before; one of the 4 referenced sequences (`cinematics.py` EXISTING) routes
to `PlayReferencedSequence` and plays as a LevelSequence asset through a
`ULevelSequencePlayer`. An unknown id still logs an error and returns false.

| Sequence | Map | Frames | Built by |
|---|---|---|---|
| LS_Prologue_Unveiling | L_Prologue_Gala | 768 | sequence.py |
| LS_Trial1_Shift | L_Trial1_Riverside2008 | 264 | trial1_sequence.py |
| LS_Trial1_Flythrough | L_Trial1_Riverside2008 | 480 | trial1_sequence.py |
| LS_Ripple_Demo | L_Riverside_Ripple | 480 | ripple.py |

- `ReferencedSequenceAssets` (`TMap<FName, TObjectPtr<ULevelSequence>>`,
  `EditDefaultsOnly`) is the asset per id, assigned on the director in the
  editor. With no asset assigned the call logs and returns false — there is
  no data-only fallback for a referenced sequence, because the asset IS the
  sequence (its tracks carry the camera, the dialogue, and the music).
- `ULevelSequencePlayer::CreateLevelSequencePlayer` creates the player
  (auto-play, normal rate, no loop) and its `ALevelSequenceActor`; the
  player's `OnFinished` is bound to `HandleReferencedSequenceFinished`.
  The player drives the playback — `Tick` returns early while a referenced
  sequence is playing, so the shot clock never advances it.
- The director still takes and restores the view target and player input
  exactly the way it does for a shot-interpolated sequence
  (`SetIgnoreMoveInput` / `SetIgnoreLookInput`, saved view target), and
  still broadcasts start / finish / skip. `SkipSequence` broadcasts the
  referenced id (not `CurrentSpec.SequenceId`, which a referenced sequence
  never sets). A sequence already playing is stopped first, whichever kind
  it is.
- The asset's own tracks carry the dialogue, so there is no per-shot
  subtitle — the Python directors carry no subtitle beat for a referenced
  sequence (no CINE_META entry for one). `ReferencedSubtitleBeats`
  (`TMap<FName, FName>`, `EditDefaultsOnly`, empty by default) is the
  optional hook: when a designer assigns a narration beat for a sequence,
  `PlayReferencedSequence` broadcasts `OnCinematicSubtitle` once, at the
  start, with the beat and `NAME_None` for the focus actor. The same goes
  for music: there is no CINE_META music cue for a referenced sequence, so
  the director starts no cue — the asset's audio tracks are the music.
- The finish ordering matters and is the point of the two teardown paths.
  On a natural finish the player has already finished, so the handler
  stops the player first, then calls `RestoreGameplay` — which destroys
  the sequence actor after the player stops (the documented order) — and
  then broadcasts `OnCinematicFinished`. The handler does NOT unbind
  `OnFinished` inside its own broadcast (removing a binding during its own
  broadcast is unsafe); the player is dropped and garbage-collected either
  way. On a stop or a skip, `RestoreGameplay` unbinds, stops the player,
  and destroys the actor, then the skip broadcasts `OnCinematicSkipped`.
- The MRQ preset is untouched: the 4 referenced sequences have no preset
  (sprint 16) and `ApplyMRQPreset` is never called for one.

What the designer must build (on the cinematic director, fields
`ReferencedSequenceAssets` and, optionally, `ReferencedSubtitleBeats`):
- **LS_Prologue_Unveiling, LS_Trial1_Shift, LS_Trial1_Flythrough,
  LS_Ripple_Demo** — the 4 `ULevelSequence` assets at
  `/Game/ECHO/Cinematics/<SequenceId>`, built by the module
  `cinematics.py` EXISTING names (sequence.py, trial1_sequence.py,
  ripple.py). Until one exists, its id logs and returns false — the
  shot-interpolated sequences still play.

## 2. The audio director — `UEchoAudioDirector`

The one place that plays music, SFX, and ambience, and drives the lighting
rig for the set-piece hooks. The game mode owns it
(`CreateDefaultSubobject`, like the fail-state listener), so it exists
before any level's `BeginPlay` runs; the cinematic and set-piece directors
find it through `GetAudioDirector()`. With the template game mode there is
no audio director, and the cues simply do not play — the sequence or piece
still plays.

The data is generated, not hand-transcribed:
`Kit/tools/gen_audio_data.py` mirrors `audio.py` into
`Source/ECHO/Public/EchoAudioData.h` + `Private/EchoAudioData.cpp` —
**41 music cues** (MUSIC_CUES), **77 SFX events** (SFX_EVENTS), **14
ambience beds** (AMBIENCE), **5 ducking contexts** (MIX_DUCKING). The
generator asserts the counts and the structure (every bed's `music_key` is
a real cue, every event's bus is one of music / sfx / vo / ambience / ui,
every priority is 1..5, every ducking key is a real bus). One real datum
the generator had to learn: the "spider" cue has `tempo_bpm` 0 — silence
is the music ("silence is the music. One note per sweep"), so the tempo
assert is `>= 0`, not `> 0`.

### Music — `PlayMusicCue` / `StopMusic`

One cue at a time; a new cue stops the old one. The volume is the player
settings' music volume times the master volume (menus.py PlayerSettings
defaults 70 / 80); with no game mode the Python defaults are used, so the
mix matches the directors either way. A cue with no sound assigned is
still "playing" (`CurrentMusicCue` is set) and broadcasts
`OnMusicCueRequested`, so a MetaSound / Sound Cue can be wired in Blueprint
— the sequence still plays, because the sound is a wiring step, not a
playback gate. The cinematic director calls this from `PlaySequence`
with the spec's `MusicCue` (CINE_META's `music_cue`), and
`RestoreGameplay` stops the music with the sequence — a skipped or
finished cinematic does not leave its music playing over gameplay.

### SFX — `PlaySfx` / `PlaySfx2D`

Diegetic events play at a location (`PlaySoundAtLocation`); UI events play
2D (`SpawnSound2D`, the location ignored). The volume is the settings' SFX
volume times master. An unknown id logs an error and returns false; an
event with no sound assigned logs, broadcasts `OnSfxRequested`, and still
returns true — the event fired, the asset is the missing piece, not the
call.

### Ambience — `PlayAmbience` / `StopAmbience`

A bed is the room tone for a timeline state: the director starts the bed's
music cue (the bed's `music_key`, through `PlayMusicCue`, so the cue rules
all apply) and broadcasts `OnAmbienceStarted` with the bed name and
layers, so a MetaSound can layer the room tone on top. The bed sound itself
is designer-assigned per state id (`AmbienceSounds`); a state with no sound
still starts its music cue and still broadcasts. Replaying the bed already
playing is a no-op (the music cue would cut out and start over).
`StopAmbience` stops the bed's music cue with it.

### Ducking — `ApplyDucking` / `ClearDucking`

The dB map from MIX_DUCKING is applied to this director's own music
component — set from the base music volume each time, never compounded, so
a new context and a clear both land exactly where the table says — and
broadcast as `OnDuckingChanged` (context id, music dB, ambience dB), so a
SoundMix asset can apply the same map to the rest of the mix on the laptop.
`ClearDucking` restores the base volume and broadcasts `NAME_None` with
0 dB. A missing bus key in a context means 0 dB for that bus (no duck).

### Lighting — `ApplyLightCue` / `RestoreLights`

A light cue names an actor by tag and a multiplier. Every light component
on every actor with that tag is scaled by the multiplier from its own base
intensity — remembered on first application, so a second cue multiplies
from the base, never from the last cue. The call returns the number of
light components scaled (0 when no actor carries the tag — the cue logs
and the piece still plays) and broadcasts `OnLightCueApplied`. The 14
light tags in the Python directors:

TrainSparks, HousePorchLamp, PortalCore, VanHeadlights, LabGlow,
ForestDusk, CourthouseLamp, OfficeNight, AlleyMoon, WindowLamp,
LibraryLamp, DuneSun, MoonSun, PressLamp.

`RestoreLights` puts every touched light back to its base. The director
never restores on its own — a light cue is scene state ("porch lamp on"
stays on until the level says otherwise), so level code calls this when a
piece ends or the rig should reset.

### Set-piece sound — `PlaySetPieceSound`

A set-piece sound event's detail is free text ("floorboard creak, then
nothing") — it is NOT an SFX_EVENTS key. Checked against the Python
directors: **0 of the 13 sound events match a key exactly**, so the normal
case is the broadcast. When the detail does match a key exactly, the event
plays through `PlaySfx` at the player's location and the call returns
true. Otherwise the director logs once and broadcasts
`OnSetPieceSoundUnresolved` with the detail, and returns false — the level
acts on it, and the piece still plays.

## 3. Wiring summary

| Piece | Owner | Entry point |
|---|---|---|
| Audio data | Generated (`EchoAudioData`) | `FindMusicCue` / `FindSfxEvent` / `FindAmbienceBed` / `FindDuckingContext` |
| Audio director | Game mode (`AudioDirector`) | `GetAudioDirector()`; `PlayMusicCue` / `PlaySfx` / `PlayAmbience` / `ApplyDucking` / `ApplyLightCue` / `PlaySetPieceSound` |
| Referenced sequences | `AEchoCinematicDirector` | `PlaySequence` routes EXISTING ids → `PlayReferencedSequence` → `ULevelSequencePlayer`; `HandleReferencedSequenceFinished` |
| Cinematic music | `AEchoCinematicDirector` | `PlaySequence` → `FindAudioDirector` → `PlayMusicCue(MusicCue)`; `RestoreGameplay` → `StopMusic` |
| Set-piece light/sound | `AEchoSetPieceDirector` | `FireEvent` → `FindAudioDirector` → `ApplyLightCue` / `PlaySetPieceSound`; `OnSetPieceEvent` still broadcasts for the level |

The `OnSetPieceEvent` broadcast still fires for every event kind, including
light and sound — a level that already acts on the hook keeps working; the
audio director is the engine-side wiring, not a replacement for the hook.
Destruction and dialogue events are unchanged (Chaos geometry and VO are
still laptop steps; the director never spawns destruction or plays VO).

## 4. What changed in the docs

- `Docs/cpp-cinematics.md`: the 4 referenced sequences and the music /
  lighting / sound wiring are no longer laptop steps — the player path and
  the audio director are C++; the 4 LevelSequence assets, the per-id sound
  assets, and the light actors' tags are still the laptop step.
- `Docs/cpp-module.md`: ECHO-CODE-17, and the ECHO-CODE-10 line no longer
  calls the referenced sequences or the broadcast wiring a laptop step.
- Build guide + Grok handoff + `echo_validate` pins moved 97 → 98 /
  sprint 16 → sprint 17.

## 5. What is NOT yet in C++

- The UMG widget layouts themselves (`WBP_HUD`, `WBP_SaveMenu`,
  `WBP_PauseMenu`) — designer/laptop step.
- **The 4 LevelSequence assets** (LS_Prologue_Unveiling, LS_Trial1_Shift,
  LS_Trial1_Flythrough, LS_Ripple_Demo) — the assets this sprint names;
  the C++ is the player and the hook.
- **The per-id sound assets** — a `USoundBase` per music cue (41),
  per SFX event (77), and per ambience state (14), assigned in the
  `MusicCueSounds` / `SfxSounds` / `AmbienceSounds` maps on the game
  mode's audio director. Until one is assigned, its cue or event logs
  and broadcasts its request delegate — the sequence or piece still plays.
- **The light actors' tags** — the 14 light tags above, on the actors in
  the levels. Until an actor carries the tag, its cue logs, scales 0
  lights, and the piece still plays.
- **The SoundMix asset** for the rest of the mix — the C++ side
  is code sprint 20 (`UEchoSoundMix`, see
  `Docs/cpp-mix-ripple-rotor.md`); the M_ECHO_Mix asset and the
  three sound-class slots are the remaining laptop step.
- The four tool sound assets (S_FlareIgnition / S_FlareBurnLoop /
  S_SmokePop / S_SmokeHiss) — the `audio.py` `SFX_EVENTS`
  entries and the audio-director wiring are in since code
  sprint 18 (see `Docs/cpp-destruction-vehicles.md` §3); the
  `.ogg` files are still to-pull.
- **M_SightOutline** (the post-process outline material) and **P_Smoke**
  (the Cascade smoke particle system) — the two assets sprint 14 named.
- **NS_Smoke** (the Niagara smoke system), **M_EnemyFall** (the fall
  montage), and the 29 **MRQ_\<SequenceId\>_1080p_Draft** preset assets —
  the assets sprint 16 named.
- Chaos destruction geometry, BP_Convoy / BP_RamCar and the
  helicopter mesh — in C++ since code sprint 18 (see
  `Docs/cpp-destruction-vehicles.md`); the geometry-collection
  assets and the meshes themselves are still laptop steps.

## 6. Lines to check first on compile

1. `EchoCinematicDirector.cpp` — `ULevelSequencePlayer::CreateLevelSequencePlayer(this, SequenceAsset, Settings, SequenceActor)`
   (the 5.8 signature: world context object, LevelSequence, playback
   settings, out actor — confirm the argument order and that `this`
   (an AActor) is a valid world context object).
2. `EchoCinematicDirector.cpp` — the `FMovieSceneSequencePlaybackSettings`
   fields set in `PlayReferencedSequence` (`bAutoPlay`, `PlayRate`,
   `bDisableMovementInput`, `bDisableLookAtInput`, `bHidePlayer`,
   `bHideHud` — confirm the field names exist in 5.8).
3. `EchoCinematicDirector.cpp` — `ReferencedPlayer->OnFinished.AddDynamic(this, &AEchoCinematicDirector::HandleReferencedSequenceFinished)`
   (the `OnFinished` delegate type on `UMovieSceneSequencePlayer` and
   its signature — the handler takes no parameters; confirm the
   delegate is the no-parameter `FOnMovieSceneSequencePlayerEvent` in 5.8).
4. `EchoCinematicDirector.cpp` — `ReferencedPlayer->Stop()` inside
   `HandleReferencedSequenceFinished` (stopping a player from inside its
   own `OnFinished` broadcast — confirm it does not re-fire `OnFinished`).
5. `EchoCinematicDirector.cpp` — `ReferencedSequenceActor->Destroy()`
   in `RestoreGameplay` after the player stops (the documented order:
   stop the player, then destroy the actor it spawned).
6. `EchoCinematicDirector.h` — `TMap<FName, TObjectPtr<ULevelSequence>> ReferencedSequenceAssets`
   with only a forward declaration of `ULevelSequence` in the header
   (same shape as the forward-declared `TObjectPtr` members elsewhere —
   confirm UHT accepts it).
7. `EchoCinematicDirector.cpp` — the C++17 if-with-initializer
   `if (FName SubtitleBeat = ReferencedSubtitleBeats.FindRef(SequenceId); SubtitleBeat != NAME_None)`
   (confirm the module compiles as C++17 or later in 5.8).
8. `EchoAudioDirector.h` — the `TMap<FName, TObjectPtr<USoundBase>>`
   `MusicCueSounds` / `SfxSounds` / `AmbienceSounds` (`EditDefaultsOnly`
   maps of `TObjectPtr` — confirm UHT accepts a map value that is a
   `TObjectPtr`).
9. `EchoAudioDirector.h` — `TMap<TObjectPtr<ULightComponent>, float> BaseLightIntensities`
   (a private, non-UPROPERTY member whose key is a `TObjectPtr` to a
   forward-declared class — confirm it compiles without the full type).
10. `EchoAudioDirector.cpp` — `GetWorld()` on a UObject whose outer is
    the game mode (the director's world comes from the outer chain —
    same shape as sprint 12's level loader, flagged there too).
11. `EchoAudioDirector.cpp` — `Actor->GetComponents<ULightComponent>(Lights)`
    (the templated `GetComponents` on `AActor`) and
    `Light->GetIntensity()` / `Light->SetIntensity(...)` on
    `ULightComponent`.
12. `EchoAudioDirector.cpp` — `UGameplayStatics::SpawnSound2D(World, Sound, Volume)`
    and `PlaySoundAtLocation(World, Sound, Location, Volume)` (the
    return is a `UAudioComponent*` for the 2D spawn; confirm the volume
    argument position in both calls in 5.8).

## 7. Still needs the laptop

- Compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT
  reports, starting with the 12 lines above.
- PIE the referenced sequences: assign the 4 LevelSequence assets and
  call `PlayCinematic("LS_Trial1_Shift")` — the player should drive it
  (264 frames, 11 s), the view target and input should be taken and
  restored, `OnCinematicFinished` should fire at the end, and a skip
  mid-play should restore input and fire `OnCinematicSkipped`. With no
  asset assigned, the call should log and return false. `PlayCinematic`
  on a shot-interpolated sequence should still play through the shot
  clock, unchanged.
- PIE the music: assign a sound for the "funeral" cue and play
  `LS_Intro_Funeral` — the cue should start with the sequence and stop
  when it finishes or is skipped. Remove the sound and confirm the cue
  logs, broadcasts `OnMusicCueRequested`, and the sequence still plays.
- PIE the set-piece wiring: run `severed_line` — the "light drops" event
  should scale the actors tagged `TrainSparks` by 0.3 (tag the light
  first; with no tag the event logs, scales 0, and the piece still
  plays). Run a piece with a sound event and confirm the unresolved
  broadcast fires (0 of the 13 match a key) — then assign a sound for an
  exact-key detail and confirm it plays at the player.
- PIE the ducking: `ApplyDucking("dialogue_choice_open")` should drop the
  music by 12 dB and broadcast; `ClearDucking` should restore it.
- Assign the per-id sounds (41 music cues, 77 SFX events, 14 ambience
  states) and the 14 light tags; build the 4 LevelSequence assets.
- Push all 99 local commits from his laptop (the Nov 22 487 MB bundle
  covers only through `831bb2b` — a fresh bundle is due, on his go).
- Play the QA cases in PIE (all NOT RUN). Import the 108 sourced
  assets and create the 108 Material Instances; run the 12 Blender
  scripts and import the FBX props; MetaHumans, Echo car mesh, weapon
  meshes, NPC Blueprints, VO recording. Everything in "Still needs the
  laptop" from §100 still stands.

## 8. Validator

`cpp_validate.py` gains `validate_sequences_audio_classes()`:
the generated audio table (41 cues, 77 events, 14 beds, 5 contexts,
every field against the Python directors — the test hook), the audio
director (music / SFX / ambience / ducking / lighting / set-piece
sound, the three sound maps, the game-mode ownership + getter, the
volume factors from the player settings), the referenced sequences
(the asset map, the subtitle-beat map, `CreateLevelSequencePlayer`,
the `OnFinished` binding, the dispatch from `PlaySequence`, the
skip / stop / restore handling, the music cue call in `PlaySequence`,
the `StopMusic` in `RestoreGameplay`), the set-piece wiring (the
light and sound branches in `FireEvent` calling into the audio
director, the broadcast still firing), the Build.cs modules
(`LevelSequence`, `MovieScene`), the doc, and the closed-ticket
check (no leftover ECHO-CODE-17 ticket marker in Source or the new
doc).
