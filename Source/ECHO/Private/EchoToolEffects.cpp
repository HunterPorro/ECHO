// Tool visuals — implementation.

#include "EchoToolEffects.h"
#include "EchoCombatTypes.h"
#include "Components/PointLightComponent.h"
#include "Engine/PointLight.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"
#include "Particles/ParticleSystem.h"
#include "Particles/ParticleSystemComponent.h"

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
	if (!SmokeParticleTemplate)
	{
		// No template assigned yet: the cloud still works
		// mechanically (the director's FEchoSmokeCloud caps sight
		// at 800 cm either way) — it just has no picture. Say so
		// once per cloud, not once per tick.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: no smoke particle template assigned — the cloud caps sight but has no visual. Assign P_Smoke on the director's ToolEffects."));
		return false;
	}

	UParticleSystemComponent* Emitter = UGameplayStatics::SpawnEmitterAtLocation(
		World, SmokeParticleTemplate, Location, FRotator::ZeroRotator, true);
	if (!Emitter)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoToolEffects: failed to spawn the smoke emitter at %s."),
			*Location.ToString());
		return false;
	}

	FEchoSmokeVisual Visual;
	Visual.Emitter = Emitter;
	Visual.RemainingSeconds = DurationSeconds;
	Visual.DurationSeconds = DurationSeconds;
	ActiveSmokeVisuals.Add(Visual);
	return true;
}

void UEchoToolEffects::Tick(float DeltaTime)
{
	// Flares: decay the light linearly to 0 over the lifetime,
	// then destroy it. A light destroyed from outside (level
	// travel, a designer deleting it) is dropped, never touched.
	for (int32 i = ActiveFlareVisuals.Num() - 1; i >= 0; --i)
	{
		FEchoFlareVisual& Visual = ActiveFlareVisuals[i];
		Visual.RemainingSeconds -= DeltaTime;
		if (!IsValid(Visual.Light) || Visual.RemainingSeconds <= 0.0f)
		{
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
	// is dropped, never touched.
	for (int32 i = ActiveSmokeVisuals.Num() - 1; i >= 0; --i)
	{
		FEchoSmokeVisual& Visual = ActiveSmokeVisuals[i];
		Visual.RemainingSeconds -= DeltaTime;
		if (!IsValid(Visual.Emitter) || Visual.RemainingSeconds <= 0.0f)
		{
			if (IsValid(Visual.Emitter))
			{
				Visual.Emitter->DeactivateSystem();
				Visual.Emitter->DestroyComponent();
			}
			ActiveSmokeVisuals.RemoveAt(i);
		}
	}
}
