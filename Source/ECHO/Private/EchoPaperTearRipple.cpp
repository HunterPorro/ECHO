// The paper-tear ripple material hook — implementation.

#include "EchoPaperTearRipple.h"
#include "Components/PrimitiveComponent.h"
#include "Engine/World.h"
#include "GameFramework/Actor.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "TimerManager.h"

// The ramp steps at ~30 Hz (a design value — smooth enough
// for a 1 s tear, cheap enough to run on a timer instead of a
// ticking component).
static const float RippleStepSeconds = 1.0f / 30.0f;

bool UEchoPaperTearRipple::PlayRipple(AActor* Prop, FName PieceId, FName Label)
{
	if (!Prop || !IsValid(Prop))
	{
		return false;
	}
	// One ripple at a time: a running ripple is snapped to
	// torn first, so two ramps never fight over the timer.
	if (bRippling)
	{
		FinishRipple();
	}
	if (!RippleMaterial)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoPaperTearRipple: no ripple material assigned for set piece '%s' event '%s' — hiding the prop instead. Assign M_RippleTear on the set-piece director (Destruction -> PaperTearRipple -> RippleMaterial)."),
			*PieceId.ToString(), *Label.ToString());
		HideProp(Prop);
		OnRippleHidden.Broadcast(PieceId, Label);
		return false;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		HideProp(Prop);
		OnRippleHidden.Broadcast(PieceId, Label);
		return false;
	}

	// The ripple material goes on every material slot of
	// every mesh on the prop, one dynamic instance per mesh
	// component (all driven together by the ramp below).
	TArray<UPrimitiveComponent*> Meshes;
	Prop->GetComponents<UPrimitiveComponent>(Meshes);
	for (UPrimitiveComponent* Mesh : Meshes)
	{
		if (!Mesh)
		{
			continue;
		}
		const int32 NumMaterials = Mesh->GetNumMaterials();
		if (NumMaterials <= 0)
		{
			continue;
		}
		UMaterialInstanceDynamic* Instance =
			UMaterialInstanceDynamic::Create(RippleMaterial, this);
		if (!Instance)
		{
			continue;
		}
		for (int32 Index = 0; Index < NumMaterials; ++Index)
		{
			Mesh->SetMaterial(Index, Instance);
		}
		RippleInstances.Add(Instance);
	}
	if (RippleInstances.Num() == 0)
	{
		// The prop has no mesh to put the material on — the
		// hide fallback again, not a crash.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoPaperTearRipple: prop '%s' for set piece '%s' event '%s' has no mesh with a material slot — hiding it instead."),
			*Prop->GetName(), *PieceId.ToString(), *Label.ToString());
		HideProp(Prop);
		OnRippleHidden.Broadcast(PieceId, Label);
		return false;
	}

	RipplePieceId = PieceId;
	RippleLabel = Label;
	RippleElapsedSeconds = 0.0f;
	bRippling = true;
	for (UMaterialInstanceDynamic* Instance : RippleInstances)
	{
		if (Instance)
		{
			Instance->SetScalarParameterValue(RippleParameterName, 0.0f);
		}
	}
	World->GetTimerManager().SetTimer(
		RippleTimerHandle, this, &UEchoPaperTearRipple::AdvanceRipple,
		RippleStepSeconds, true);
	return true;
}

void UEchoPaperTearRipple::AdvanceRipple()
{
	if (!bRippling)
	{
		return;
	}
	RippleElapsedSeconds += RippleStepSeconds;
	const float Duration = FMath::Max(RippleDurationSeconds, 0.01f);
	const float Alpha = FMath::Clamp(RippleElapsedSeconds / Duration, 0.0f, 1.0f);
	for (UMaterialInstanceDynamic* Instance : RippleInstances)
	{
		if (Instance)
		{
			Instance->SetScalarParameterValue(RippleParameterName, Alpha);
		}
	}
	if (Alpha >= 1.0f)
	{
		FinishRipple();
	}
}

void UEchoPaperTearRipple::FinishRipple()
{
	if (UWorld* World = GetWorld())
	{
		World->GetTimerManager().ClearTimer(RippleTimerHandle);
	}
	for (UMaterialInstanceDynamic* Instance : RippleInstances)
	{
		if (Instance)
		{
			// Torn, exactly — the ramp never stops at 0.97.
			Instance->SetScalarParameterValue(RippleParameterName, 1.0f);
		}
	}
	const FName FinishedPiece = RipplePieceId;
	const FName FinishedLabel = RippleLabel;
	bRippling = false;
	RippleElapsedSeconds = 0.0f;
	RipplePieceId = NAME_None;
	RippleLabel = NAME_None;
	RippleInstances.Empty();
	OnRippleFinished.Broadcast(FinishedPiece, FinishedLabel);
}

void UEchoPaperTearRipple::HideProp(AActor* Prop)
{
	if (Prop)
	{
		Prop->SetActorHiddenInGame(true);
	}
}
