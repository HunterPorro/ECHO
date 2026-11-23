// Tool visuals — implementation.

#include "EchoToolEffects.h"
#include "EchoCombatTypes.h"
#include "Components/AudioComponent.h"
#include "Components/PointLightComponent.h"
#include "Engine/PointLight.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"
#include "NiagaraComponent.h"
#include "NiagaraFunctionLibrary.h"
#include "NiagaraSystem.h"
#include "Particles/ParticleSystem.h"
#include "Particles/ParticleSystemComponent.h"
#include "Sound/SoundBase.h"

bool UEchoToolEffects::SpawnFlareVisual(FVector Location)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no world — cannot spawn the flare light."));
		return false;
	}

	// A real point light, spawned from code — no asset needed.
	// The light burns at the flare's location (1500 cm ahead of
	// the player, where UseFlare put it) and lights the patrols
	// it pulls in.
	APointLight* Light = World->SpawnActor<APointLight>(
		APointLight::StaticClass(), Location, FRotator::ZeroRotator);
	if (!Light)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: failed to spawn the flare light at %s."),
			*Location.ToString());
		return false;
	}
	if (UPointLightComponent* LightComponent =
		Light->GetComponentByClass<UPointLightComponent>())
	{
		LightComponent->SetIntensity(FlareLightIntensity);
		LightComponent->SetLightColor(FlareLightColor);
		LightComponent->SetAttenuationRadius(EchoCombat::FlareRangeCm);
	}

	FEchoFlareVisual Visual;
	Visual.Light = Light;
	Visual.RemainingSeconds = FlareDurationSeconds;
	Visual.DurationSeconds = FlareDurationSeconds;

	// Audio (code sprint 15): the ignition one-shot, then the
	// burn loop attached to the light — it burns with the light
	// and stops when the light goes out (Tick). A missing slot
	// is best-effort, like the smoke template: the flare still
	// burns, silently, and the log says so once per flare.
	if (FlareIgnitionSound)
	{
		UGameplayStatics::PlaySoundAtLocation(World, FlareIgnitionSound, Location);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no flare ignition sound assigned — the flare burns silently. Assign S_FlareIgnition on the director's ToolEffects."));
	}
	if (FlareBurnLoopSound)
	{
		if (USceneComponent* Root = Light->GetRootComponent())
		{
			Visual.BurnAudio = UGameplayStatics::SpawnSoundAttached(
				FlareBurnLoopSound, Root, NAME_None, FVector::ZeroVector,
				EAttachLocation::KeepRelativeOffset, true);
		}
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no flare burn loop assigned — the flare burns silently after ignition. Assign S_FlareBurnLoop on the director's ToolEffects."));
	}

	ActiveFlareVisuals.Add(Visual);
	return true;
}

bool UEchoToolEffects::SpawnSmokeVisual(FVector Location, float DurationSeconds)
{
	UWorld* World = GetWorld();
	if (!World)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no world — cannot spawn the smoke emitter."));
		return false;
	}

	// The visual, two paths (code sprint 16, ECHO-CODE-16):
	// the Niagara system is the first choice when assigned
	// (NS_Smoke), the Cascade template the fallback (P_Smoke).
	// Exactly one emitter is spawned; a cloud with neither
	// still caps sight, it just has no picture. Say so once
	// per cloud, not once per tick.
	UNiagaraComponent* NiagaraEmitter = nullptr;
	UParticleSystemComponent* CascadeEmitter = nullptr;
	if (SmokeNiagaraSystem)
	{
		NiagaraEmitter = UNiagaraFunctionLibrary::SpawnSystemAtLocation(
			World, SmokeNiagaraSystem, Location, FRotator::ZeroRotator,
			FVector::OneVector, true, true, ENCPoolMethod::None, true);
		if (!NiagaraEmitter)
		{
			UE_LOG(LogTemp, Warning,
				TEXT("UEchoToolEffects: failed to spawn the Niagara smoke emitter at %s — falling back to the Cascade template."),
				*Location.ToString());
		}
	}
	if (!NiagaraEmitter && SmokeParticleTemplate)
	{
		CascadeEmitter = UGameplayStatics::SpawnEmitterAtLocation(
			World, SmokeParticleTemplate, Location, FRotator::ZeroRotator, true);
		if (!CascadeEmitter)
		{
			UE_LOG(LogTemp, Warning,
				TEXT("UEchoToolEffects: failed to spawn the smoke emitter at %s."),
				*Location.ToString());
		}
	}
	if (!NiagaraEmitter && !CascadeEmitter)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no smoke system assigned — the cloud caps sight but has no visual. Assign NS_Smoke (Niagara) or P_Smoke (Cascade) on the director's ToolEffects."));
		return false;
	}

	FEchoSmokeVisual Visual;
	Visual.Emitter = CascadeEmitter;
	Visual.NiagaraEmitter = NiagaraEmitter;
	Visual.RemainingSeconds = DurationSeconds;
	Visual.DurationSeconds = DurationSeconds;

	// Audio (code sprint 15): the pop one-shot, then the hiss
	// loop attached to the emitter — it hisses with the cloud
	// and stops when the cloud clears (Tick). A missing slot is
	// best-effort, like the smoke template: the cloud still caps
	// sight, silently, and the log says so once per cloud.
	// The loop attaches to whichever emitter the cloud has
	// (Niagara or Cascade — both are scene components).
	if (SmokePopSound)
	{
		UGameplayStatics::PlaySoundAtLocation(World, SmokePopSound, Location);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no smoke pop sound assigned — the cloud pops silently. Assign S_SmokePop on the director's ToolEffects."));
	}
	if (SmokeHissLoopSound)
	{
		USceneComponent* AttachTarget = NiagaraEmitter
			? static_cast<USceneComponent*>(NiagaraEmitter)
			: static_cast<USceneComponent*>(CascadeEmitter);
		Visual.HissAudio = UGameplayStatics::SpawnSoundAttached(
			SmokeHissLoopSound, AttachTarget, NAME_None, FVector::ZeroVector,
			EAttachLocation::KeepRelativeOffset, true);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no smoke hiss loop assigned — the cloud hisses silently after the pop. Assign S_SmokeHiss on the director's ToolEffects."));
	}

	ActiveSmokeVisuals.Add(Visual);
	return true;
}

void UEchoToolEffects::Tick(float DeltaTime)
{
	// Flares: decay the light linearly to 0 over the lifetime,
	// then destroy it. A light destroyed from outside (level
	// travel, a designer deleting it) is dropped, never touched.
	// The burn loop stops with the light (code sprint 15).
	for (int32 i = ActiveFlareVisuals.Num() - 1; i >= 0; --i)
	{
		FEchoFlareVisual& Visual = ActiveFlareVisuals[i];
		Visual.RemainingSeconds -= DeltaTime;
		if (!IsValid(Visual.Light) || Visual.RemainingSeconds <= 0.0f)
		{
			if (IsValid(Visual.BurnAudio))
			{
				Visual.BurnAudio->Stop();
			}
			if (IsValid(Visual.Light))
			{
				Visual.Light->Destroy();
			}
			ActiveFlareVisuals.RemoveAt(i);
			continue;
		}
		if (UPointLightComponent* LightComponent =
			Visual.Light->GetComponentByClass<UPointLightComponent>())
		{
			const float Fraction = Visual.DurationSeconds > 0.0f
				? Visual.RemainingSeconds / Visual.DurationSeconds
				: 0.0f;
			LightComponent->SetIntensity(FlareLightIntensity * Fraction);
		}
	}

	// Smoke: when the cloud's time is up, stop the emitter and
	// destroy the component. An emitter destroyed from outside
	// is dropped, never touched. The hiss loop stops with the
	// cloud (code sprint 15). A Niagara emitter is deactivated
	// (UNiagaraComponent::Deactivate) and destroyed; a Cascade
	// emitter is deactivated through its own system call
	// (DeactivateSystem) and destroyed — same shape, different
	// API (code sprint 16).
	for (int32 i = ActiveSmokeVisuals.Num() - 1; i >= 0; --i)
	{
		FEchoSmokeVisual& Visual = ActiveSmokeVisuals[i];
		Visual.RemainingSeconds -= DeltaTime;
		if ((!IsValid(Visual.Emitter) && !IsValid(Visual.NiagaraEmitter)) ||
			Visual.RemainingSeconds <= 0.0f)
		{
			if (IsValid(Visual.HissAudio))
			{
				Visual.HissAudio->Stop();
			}
			if (IsValid(Visual.NiagaraEmitter))
			{
				Visual.NiagaraEmitter->Deactivate();
				Visual.NiagaraEmitter->DestroyComponent();
			}
			if (IsValid(Visual.Emitter))
			{
				Visual.Emitter->DeactivateSystem();
				Visual.Emitter->DestroyComponent();
			}
			ActiveSmokeVisuals.RemoveAt(i);
		}
	}
}
