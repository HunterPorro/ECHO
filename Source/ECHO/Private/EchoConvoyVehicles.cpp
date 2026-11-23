// Convoy vehicles — implementation.

#include "EchoConvoyVehicles.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "NiagaraComponent.h"
#include "NiagaraFunctionLibrary.h"
#include "NiagaraSystem.h"

// -- AEchoConvoyCar ----------------------------------------------------------

AEchoConvoyCar::AEchoConvoyCar()
{
	PrimaryActorTick.bCanEverTick = true;

	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	Mesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Mesh"));
	Mesh->SetupAttachment(RootComponent);
}

void AEchoConvoyCar::BeginPlay()
{
	Super::BeginPlay();
	if (MeshAsset)
	{
		Mesh->SetStaticMesh(MeshAsset);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoConvoyCar '%s': no mesh assigned — the car drives invisibly. Assign MeshAsset on the BP_Convoy / BP_RamCar Blueprint child."),
			*GetName());
	}
}

void AEchoConvoyCar::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
	if (!bDriving || bFlipped || Speed <= 0.0f)
	{
		return;
	}
	SetActorLocation(GetActorLocation() + RouteDirection * Speed * DeltaTime);
}

void AEchoConvoyCar::StartDriving()
{
	if (bFlipped)
	{
		return;
	}
	bDriving = true;
}

void AEchoConvoyCar::StopDriving()
{
	bDriving = false;
}

void AEchoConvoyCar::SetSpeed(float NewSpeed)
{
	Speed = FMath::Max(NewSpeed, 0.0f);
}

void AEchoConvoyCar::SetRouteDirection(FVector NewDirection)
{
	if (!NewDirection.IsNearlyZero())
	{
		RouteDirection = NewDirection.GetSafeNormal();
	}
}

void AEchoConvoyCar::Ram()
{
	if (bFlipped)
	{
		return;
	}
	// A ram hit drops the speed 300 (the chase's number — the
	// chase's Ram() already dropped the chase speed by the
	// same 300; this is the car showing it).
	Speed = FMath::Max(Speed - 300.0f, 0.0f);
	OnRamHit.Broadcast();
}

void AEchoConvoyCar::Pit()
{
	if (bFlipped)
	{
		return;
	}
	bFlipped = true;
	bDriving = false;
	// The flip: the mesh rolls 180 degrees around its forward
	// axis and the car stops. The body stays where it was
	// PIT-flipped, in the world, while the convoy keeps moving.
	Mesh->SetRelativeRotation(FRotator(0.0f, 0.0f, 180.0f));
	OnPitted.Broadcast();
}

// -- AEchoHelicopter ---------------------------------------------------------

AEchoHelicopter::AEchoHelicopter()
{
	PrimaryActorTick.bCanEverTick = true;

	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	Mesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Mesh"));
	Mesh->SetupAttachment(RootComponent);
	RotorMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("RotorMesh"));
	RotorMesh->SetupAttachment(RootComponent);
}

void AEchoHelicopter::BeginPlay()
{
	Super::BeginPlay();
	if (MeshAsset)
	{
		Mesh->SetStaticMesh(MeshAsset);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHelicopter '%s': no mesh assigned — the helicopter flies invisibly. Assign MeshAsset on the helicopter Blueprint child."),
			*GetName());
	}
	if (RotorMeshAsset)
	{
		RotorMesh->SetStaticMesh(RotorMeshAsset);
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHelicopter '%s': no rotor mesh assigned — the helicopter flies, the rotor just does not show. Assign RotorMeshAsset on the helicopter Blueprint child."),
			*GetName());
	}
	// The rotor wash (code sprint 20, ECHO-CODE-20): spawned
	// when a system is assigned, driven with the rotor speed.
	// With no system the helicopter still flies and the rotor
	// still spins in code — the wash is simply absent.
	SpawnRotorNiagara();
	UpdateRotorNiagara();
}

void AEchoHelicopter::SpawnRotorNiagara()
{
	if (!RotorNiagaraSystem)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHelicopter '%s': no rotor Niagara system assigned — the helicopter flies and the rotor spins, but there is no rotor wash. Assign NS_RotorWash on the helicopter Blueprint child (RotorNiagaraSystem)."),
			*GetName());
		return;
	}
	// Attached to the root at the origin, under the
	// helicopter — the system itself shapes the wash. Not
	// auto-activated here: UpdateRotorNiagara activates it
	// when the rotor spins and deactivates it when the rotor
	// stops, so a parked helicopter kicks up no dust.
	RotorNiagara = UNiagaraFunctionLibrary::SpawnSystemAttached(
		RotorNiagaraSystem, RootComponent, NAME_None, FVector::ZeroVector,
		FRotator::ZeroRotator, EAttachLocation::KeepRelativeOffset, true, false);
	if (!RotorNiagara)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoHelicopter '%s': failed to spawn the rotor Niagara system — the rotor still spins in code, the wash is absent."),
			*GetName());
	}
}

void AEchoHelicopter::UpdateRotorNiagara()
{
	if (!RotorNiagara)
	{
		return;
	}
	if (bRotorSpinning)
	{
		// The wash is driven with the rotor speed, live: a
		// system whose "RotorSpeed" user parameter scales
		// its emission strengthens as the rotor spins up, and
		// SetRotorSpeed retunes it without a respawn. A
		// system with no parameter of that name ignores the
		// set — the wash still plays at its authored rate.
		RotorNiagara->Activate(true);
		RotorNiagara->SetFloatParameter(FName(TEXT("RotorSpeed")), RotorSpeed);
	}
	else
	{
		RotorNiagara->Deactivate();
	}
}

void AEchoHelicopter::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// The rotor spins around the vertical axis (yaw) while it
	// is spinning.
	if (bRotorSpinning && RotorMesh)
	{
		RotorMesh->AddLocalRotation(FRotator(0.0f, RotorSpeed * DeltaTime, 0.0f));
	}

	if (!bMoving)
	{
		return;
	}
	const FVector ToTarget = MoveTarget - GetActorLocation();
	const float Distance = ToTarget.Size();
	if (Distance <= 10.0f)
	{
		// Arrived (within 10 cm — the helicopter never orbits
		// the point).
		bMoving = false;
		OnArrived.Broadcast();
		return;
	}
	const FVector Step = ToTarget.GetSafeNormal() * MoveSpeed * DeltaTime;
	if (Step.Size() >= Distance)
	{
		SetActorLocation(MoveTarget);
		bMoving = false;
		OnArrived.Broadcast();
		return;
	}
	SetActorLocation(GetActorLocation() + Step);
}

void AEchoHelicopter::StartRotor()
{
	bRotorSpinning = true;
	UpdateRotorNiagara();
}

void AEchoHelicopter::StopRotor()
{
	bRotorSpinning = false;
	UpdateRotorNiagara();
}

void AEchoHelicopter::SetRotorSpeed(float NewSpeed)
{
	RotorSpeed = FMath::Max(NewSpeed, 0.0f);
	UpdateRotorNiagara();
}

void AEchoHelicopter::MoveTo(FVector Target, float Speed)
{
	MoveTarget = Target;
	MoveSpeed = FMath::Max(Speed, 0.0f);
	bMoving = true;
	if (!bRotorSpinning)
	{
		// The rotor starts with the flight.
		StartRotor();
	}
}

void AEchoHelicopter::HoverAt(FVector Target)
{
	MoveTo(Target, MoveSpeed);
}

void AEchoHelicopter::StopMoving()
{
	bMoving = false;
}
