// Tool visuals for ECHO (Unreal 5.8).
//
// ECHO-CODE-14. The encounter director owns the tools' FICTION
// (sprint 8: ApplyFlare pulls patrols to the light, ApplySmoke
// caps sight at 800 cm for 20 s) but until now there was nothing
// to SEE. This object is the visual, owned by the director (the
// same CreateDefaultSubobject shape as the set-piece director's
// convoy chase and the manager's level loader): the director calls
// it from ApplyFlare / ApplySmoke, and ticks it from its own Tick.
//
//   - Flare: a real APointLight spawned at the flare location,
//     red-orange, intensity decaying linearly to 0 over
//     FlareDurationSeconds, then destroyed. The light is spawned
//     from code — no asset needed.
//   - Smoke: a particle emitter spawned at the cloud location for
//     the cloud's lifetime — a Niagara component from
//     SmokeNiagaraSystem when one is assigned (code sprint 16,
//     NS_Smoke), the Cascade emitter from SmokeParticleTemplate
//     otherwise (P_Smoke, see the doc). Null until assigned:
//     the cloud still works mechanically (the sight cap is the
//     contract) and the log says the visual is missing, once per
//     cloud. The emitter is deactivated and destroyed when the
//     cloud expires.
//
//   - Audio (code sprint 15, ECHO-CODE-15; wired through the
//     audio director in code sprint 18, ECHO-CODE-18): the same
//     two calls play the tools' sounds — a flare ignition
//     one-shot plus a burn loop attached to the light, a smoke
//     pop one-shot plus a hiss loop attached to the emitter.
//     The four events are SFX_EVENTS keys now (audio.py,
//     code sprint 18 — S_FlareIgnition / S_FlareBurnLoop /
//     S_SmokePop / S_SmokeHiss), so the sounds play through
//     the game mode's audio director (UEchoAudioDirector) when
//     it has a sound assigned for the event — at the settings'
//     SFX volume — and the four USoundBase slots below are the
//     fallback when the level runs the template game mode (no
//     audio director) or the director has no sound for the
//     event. A tool with no sound anywhere still does its
//     fiction, silently.
//
// The visuals are best-effort, never the contract: a flare with
// no light still pulls patrols, smoke with no emitter still caps
// sight. And they only exist while an encounter director exists —
// UseFlare / UseSmoke with no active encounter still spend the
// charge (the fiction effect has no patrol to pull), but spawn no
// visual, because there is no director to own it. That edge is
// documented in Docs/cpp-visuals-gameinstance.md, not hidden.

#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "EchoCombatTypes.h"
#include "EchoToolEffects.generated.h"

class APointLight;
class UAudioComponent;
class UEchoAudioDirector;
class UParticleSystem;
class UParticleSystemComponent;
class UNiagaraSystem;
class UNiagaraComponent;
class USoundBase;

// One burning flare: the spawned light and how long it has left.
// The intensity is FlareLightIntensity * (Remaining / Duration).
USTRUCT(BlueprintType)
struct FEchoFlareVisual
{
	GENERATED_BODY()

	// The spawned point light, or nullptr after it is destroyed.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<APointLight> Light = nullptr;

	// Seconds until the light goes out.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	float RemainingSeconds = 0.0f;

	// The flare's full lifetime (EchoCombat::FlareDurationSeconds).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	float DurationSeconds = 0.0f;

	// The burn-loop audio, or nullptr when no loop sound was
	// assigned (the flare still burns silently then). Stopped
	// when the light goes out.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<UAudioComponent> BurnAudio = nullptr;
};

// One smoke cloud's visual: the spawned emitter and how long it
// has left. The mechanical cloud (FEchoSmokeCloud, the sight cap)
// lives on the director; this is only its picture.
USTRUCT(BlueprintType)
struct FEchoSmokeVisual
{
	GENERATED_BODY()

	// The spawned emitter, or nullptr when no template was
	// assigned (the cloud still works mechanically then).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<UParticleSystemComponent> Emitter = nullptr;

	// The spawned Niagara component, or nullptr when the cloud
	// runs on the Cascade emitter instead (code sprint 16:
	// the Niagara system is the first choice, the Cascade
	// template the fallback — exactly one of Emitter /
	// NiagaraEmitter is set for a cloud with a visual).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<UNiagaraComponent> NiagaraEmitter = nullptr;

	// Seconds until the cloud clears.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	float RemainingSeconds = 0.0f;

	// The cloud's full lifetime (EchoCombat::SmokeDurationSeconds).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	float DurationSeconds = 0.0f;

	// The hiss-loop audio, or nullptr when no loop sound was
	// assigned (the cloud still caps sight silently then).
	// Stopped when the emitter clears.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<UAudioComponent> HissAudio = nullptr;
};

UCLASS(BlueprintType)
class ECHO_API UEchoToolEffects : public UObject
{
	GENERATED_BODY()

public:
	// Spawn the flare's light at Location: a point light,
	// FlareLightColor, FlareLightIntensity, attenuation radius
	// FlareRangeCm (1500 — the tool's own range, weapons.py
	// flare_gun). Returns false when there is no world to spawn
	// in; the fiction effect (ApplyFlare) is unaffected.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Tools")
	bool SpawnFlareVisual(FVector Location);

	// Spawn the smoke emitter at Location for DurationSeconds
	// (EchoCombat::SmokeDurationSeconds, 20 s). The Niagara
	// system is the first choice when assigned (code sprint
	// 16 — NS_Smoke, see SmokeNiagaraSystem); the Cascade
	// template is the fallback. Returns false when there is no
	// world, or when neither system is assigned — the mechanical
	// cloud still works then (the sight cap is the contract,
	// the emitter is the picture).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Tools")
	bool SpawnSmokeVisual(FVector Location, float DurationSeconds = 20.0f);

	// Advance the visuals one tick: decay the flare lights,
	// expire the smoke emitters. The director calls this from
	// its Tick — this object has no tick of its own.
	void Tick(float DeltaTime);

	// The flare lights / smoke emitters currently burning.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Tools")
	TArray<FEchoFlareVisual> GetActiveFlareVisuals() const { return ActiveFlareVisuals; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Tools")
	TArray<FEchoSmokeVisual> GetActiveSmokeVisuals() const { return ActiveSmokeVisuals; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Tools")
	bool IsFlareVisualActive() const { return ActiveFlareVisuals.Num() > 0; }

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Tools")
	bool IsSmokeVisualActive() const { return ActiveSmokeVisuals.Num() > 0; }

	// How long one flare burns (EchoCombat::FlareDurationSeconds,
	// 30 s — a DESIGN VALUE, the Python directors give no
	// duration; the fiction is "for one crossing", weapons.py
	// flare_gun note). The light decays linearly to 0 over this
	// time, then the light actor is destroyed. Flagged in
	// Docs/cpp-visuals-gameinstance.md.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools")
	float FlareDurationSeconds = EchoCombat::FlareDurationSeconds;

	// The flare light at full burn (candela-ish units — UE
	// point-light intensity; tune in the editor). Decays
	// linearly to 0 over the flare's lifetime.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools")
	float FlareLightIntensity = 5000.0f;

	// The flare's colour: red-orange, the colour of a road flare.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools")
	FLinearColor FlareLightColor = FLinearColor(1.0f, 0.35f, 0.08f);

	// The particle template for a smoke cloud, assigned in the
	// editor (P_Smoke — see the doc). Null until assigned: the
	// cloud still caps sight, it just has no picture. The
	// fallback when no Niagara system is assigned (code
	// sprint 16): a cloud with a Niagara system never spawns
	// this template.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<UParticleSystem> SmokeParticleTemplate = nullptr;

	// -- Niagara smoke (code sprint 16, ECHO-CODE-16) ------------------
	// The Niagara system for a smoke cloud, assigned in the
	// editor. First choice when assigned: the cloud spawns a
	// UNiagaraComponent from this system and never touches the
	// Cascade template. Null until assigned — the Cascade
	// template is the fallback, and a cloud with neither still
	// caps sight, it just has no picture.
	// What the designer must build (on the encounter director
	// Blueprint child, field ToolEffects → SmokeNiagaraSystem):
	//   NS_Smoke — a Niagara system: a smoke-puff emitter,
	//   lifetime ~20 s (the cloud duration), covering roughly
	//   the 800 cm cloud radius, looping for the cloud's life
	//   (the component is deactivated and destroyed when the
	//   cloud clears — the system itself does not need to
	//   self-terminate, but it must not keep emitting after
	//   deactivation).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools")
	TObjectPtr<UNiagaraSystem> SmokeNiagaraSystem = nullptr;

	// -- Audio (code sprint 15, ECHO-CODE-15) -------------------------
	// The four sound slots for the tools, assigned in the editor.
	// Since code sprint 18 (ECHO-CODE-18) these are the
	// FALLBACK: the sounds play through the game mode's audio
	// director (its SfxSounds map, at the settings' SFX volume)
	// whenever it has a sound assigned for the event — the four
	// events are SFX_EVENTS keys now (audio.py: S_FlareIgnition
	// / S_FlareBurnLoop / S_SmokePop / S_SmokeHiss). The slots
	// below play only when the level runs the template game mode
	// (no audio director) or the director has no sound for the
	// event. Null until assigned: a tool with no sound anywhere
	// still does its fiction (the light still burns, the cloud
	// still caps sight) and the log says the sound is missing,
	// once per use — the same best-effort rule as the smoke
	// template. The `.ogg` files themselves are still a laptop
	// step (no file sourced yet; see audio.py SOUND_CATALOGUE).
	//
	// Flare ignition: a one-shot strike, played at the flare
	// location when the light spawns.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools|Audio")
	TObjectPtr<USoundBase> FlareIgnitionSound = nullptr;

	// Flare burn: a loop, attached to the flare light, burning
	// for the flare's lifetime and stopped when the light goes
	// out. The loop must be a looping asset (a USoundWave with
	// looping enabled, or a Sound Cue set to loop) — a
	// one-shot asset here would play once and go quiet.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools|Audio")
	TObjectPtr<USoundBase> FlareBurnLoopSound = nullptr;

	// Smoke pop: a one-shot hiss-burst, played at the cloud
	// location when the canister pops.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools|Audio")
	TObjectPtr<USoundBase> SmokePopSound = nullptr;

	// Smoke hiss: a loop, attached to the smoke emitter,
	// hissing for the cloud's lifetime and stopped when the
	// cloud clears. Same looping-asset rule as the burn loop.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Tools|Audio")
	TObjectPtr<USoundBase> SmokeHissLoopSound = nullptr;

private:
	// The game mode's audio director (UEchoAudioDirector,
	// ECHO-CODE-17), or nullptr when the level runs the template
	// game mode (no audio director) — the tool sounds then play
	// through the slots below, and the tools still work.
	// Same shape as AEchoSetPieceDirector::FindAudioDirector.
	UEchoAudioDirector* FindAudioDirector() const;

	// The visuals currently burning / clearing.
	UPROPERTY()
	TArray<FEchoFlareVisual> ActiveFlareVisuals;

	UPROPERTY()
	TArray<FEchoSmokeVisual> ActiveSmokeVisuals;
};
