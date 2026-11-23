// Player character — implementation.

#include "EchoCharacter.h"
#include "EchoCombatComponent.h"
#include "EchoInteractionComponent.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/SpringArmComponent.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "InputAction.h"
#include "InputActionValue.h"
#include "InputMappingContext.h"
#include "Engine/World.h"

AEchoCharacter::AEchoCharacter()
{
	PrimaryActorTick.bCanEverTick = true;

	// Third-person setup, mirroring the template Blueprint's feel:
	// the character turns toward movement, the camera orbits on the
	// controller, the boom keeps the camera off the walls.
	bUseControllerRotationYaw = false;
	bUseControllerRotationPitch = false;
	bUseControllerRotationRoll = false;

	GetCharacterMovement()->bOrientRotationToMovement = true;
	GetCharacterMovement()->RotationRate = FRotator(0.0f, 540.0f, 0.0f);
	GetCharacterMovement()->MaxWalkSpeed = WalkSpeed;
	GetCharacterMovement()->MaxWalkSpeedCrouched = CrouchSpeed;
	GetCharacterMovement()->JumpZVelocity = 600.0f;
	GetCharacterMovement()->AirControl = 0.35f;

	CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));
	CameraBoom->SetupAttachment(RootComponent);
	CameraBoom->TargetArmLength = 400.0f;
	CameraBoom->bUsePawnControlRotation = true;
	CameraBoom->SocketOffset = FVector(0.0f, 0.0f, 60.0f);

	FollowCamera = CreateDefaultSubobject<UCameraComponent>(TEXT("FollowCamera"));
	FollowCamera->SetupAttachment(CameraBoom, USpringArmComponent::SocketName);
	FollowCamera->bUsePawnControlRotation = false;

	InteractionComponent = CreateDefaultSubobject<UEchoInteractionComponent>(TEXT("InteractionComponent"));

	CombatComponent = CreateDefaultSubobject<UEchoCombatComponent>(TEXT("CombatComponent"));

	CurrentStamina = MaxStamina;
}

void AEchoCharacter::BeginPlay()
{
	Super::BeginPlay();

	// Register the input mapping context on the local player, so the
	// actions below actually fire. Guarded: no controller, no context,
	// no crash — the character just stands there until input exists.
	if (APlayerController* PlayerController = Cast<APlayerController>(GetController()))
	{
		if (UEnhancedInputLocalPlayerSubsystem* Subsystem =
			ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PlayerController->GetLocalPlayer()))
		{
			if (DefaultMappingContext)
			{
				Subsystem->AddMappingContext(DefaultMappingContext, 0);
			}
		}
	}

	// Equip the starting weapon, if the Blueprint child sets one.
	// StartingWeaponId defaults to none: unlock beats equip weapons
	// through the combat component, not here.
	EquipDefaultWeapon();
}

void AEchoCharacter::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
	UpdateSprint(DeltaTime);
}

void AEchoCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	UEnhancedInputComponent* EnhancedInput = Cast<UEnhancedInputComponent>(PlayerInputComponent);
	if (!EnhancedInput)
	{
		// Not an Enhanced Input component (e.g. a test harness using
		// the legacy input component). Movement still works through
		// Blueprint calls; nothing here crashes.
		return;
	}

	// Every binding is null-guarded: an action that was never assigned
	// in the editor simply stays unbound.
	if (MoveAction)
	{
		EnhancedInput->BindAction(MoveAction, ETriggerEvent::Triggered, this, &AEchoCharacter::Move);
	}
	if (LookAction)
	{
		EnhancedInput->BindAction(LookAction, ETriggerEvent::Triggered, this, &AEchoCharacter::Look);
	}
	if (SprintAction)
	{
		EnhancedInput->BindAction(SprintAction, ETriggerEvent::Started, this, &AEchoCharacter::StartSprint);
		EnhancedInput->BindAction(SprintAction, ETriggerEvent::Completed, this, &AEchoCharacter::StopSprint);
	}
	if (CrouchAction)
	{
		EnhancedInput->BindAction(CrouchAction, ETriggerEvent::Started, this, &AEchoCharacter::ToggleCrouch);
	}
	if (InteractAction)
	{
		EnhancedInput->BindAction(InteractAction, ETriggerEvent::Started, this, &AEchoCharacter::InteractPressed);
	}
	if (MantleAction)
	{
		EnhancedInput->BindAction(MantleAction, ETriggerEvent::Started, this, &AEchoCharacter::MantlePressed);
	}
	if (AttackAction)
	{
		EnhancedInput->BindAction(AttackAction, ETriggerEvent::Started, this, &AEchoCharacter::AttackPressed);
	}
}

void AEchoCharacter::Move(const FInputActionValue& Value)
{
	const FVector2D MoveValue = Value.Get<FVector2D>();
	if (!Controller)
	{
		return;
	}

	// Camera-relative movement on the ground plane.
	const FRotator YawRotation(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
	const FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
	const FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);

	AddMovementInput(ForwardDirection, MoveValue.Y);
	AddMovementInput(RightDirection, MoveValue.X);
}

void AEchoCharacter::Look(const FInputActionValue& Value)
{
	const FVector2D LookValue = Value.Get<FVector2D>();
	AddControllerYawInput(LookValue.X);
	AddControllerPitchInput(LookValue.Y);
}

void AEchoCharacter::InteractPressed()
{
	if (InteractionComponent)
	{
		InteractionComponent->TryInteract();
	}
}

void AEchoCharacter::AttackPressed()
{
	if (CombatComponent)
	{
		CombatComponent->Attack();
	}
}

void AEchoCharacter::EquipDefaultWeapon()
{
	if (StartingWeaponId.IsNone() || !CombatComponent)
	{
		return;
	}
	CombatComponent->EquipWeapon(StartingWeaponId);
}

void AEchoCharacter::MantlePressed()
{
	// Detection only in sprint 1: the result is logged by TryMantle.
	// The vault itself is TODO (ECHO-CODE-2).
	TryMantle();
}

bool AEchoCharacter::IsMoving() const
{
	return GetVelocity().SizeSquared2D() > 1.0f;
}

bool AEchoCharacter::CanSprint() const
{
	return CurrentStamina > 0.0f && !bIsCrouched && IsMoving();
}

void AEchoCharacter::StartSprint()
{
	bWantsSprint = true;
}

void AEchoCharacter::StopSprint()
{
	bWantsSprint = false;
}

void AEchoCharacter::UpdateSprint(float DeltaTime)
{
	const bool bShouldSprint = bWantsSprint && CanSprint();

	if (bShouldSprint)
	{
		bIsSprinting = true;
		CurrentStamina = FMath::Max(0.0f, CurrentStamina - StaminaDrainRate * DeltaTime);
		GetCharacterMovement()->MaxWalkSpeed = SprintSpeed;
	}
	else
	{
		bIsSprinting = false;
		// Regen only when not sprinting; crouching still regens.
		CurrentStamina = FMath::Min(MaxStamina, CurrentStamina + StaminaRegenRate * DeltaTime);
		GetCharacterMovement()->MaxWalkSpeed = bIsCrouched ? CrouchSpeed : WalkSpeed;
	}
}

void AEchoCharacter::ToggleCrouch()
{
	if (bIsCrouched)
	{
		UnCrouch();
	}
	else
	{
		Crouch();
	}
	// Speed follows the crouch state on the next tick (UpdateSprint).
}

bool AEchoCharacter::TryMantle()
{
	// Detection only (TODO (ECHO-CODE-2): the actual vault).
	// 1. Forward trace at chest height: is there something in front?
	// 2. Downward trace from above that something: where is its top?
	// 3. Capsule overlap at the top: is there room to stand there?
	// All three must pass, and the top must be within MaxMantleHeight
	// of the character's feet. Nothing moves the character yet.
	UWorld* World = GetWorld();
	if (!World)
	{
		return false;
	}

	const FVector FeetLocation = GetActorLocation();
	const FVector Forward = GetActorForwardVector();
	const float ChestHeight = 110.0f;
	const FVector TraceStart = FeetLocation + FVector(0.0f, 0.0f, ChestHeight);
	const FVector TraceEnd = TraceStart + Forward * 100.0f;

	FHitResult ForwardHit;
	FCollisionQueryParams QueryParams;
	QueryParams.AddIgnoredActor(this);
	if (!World->LineTraceSingleByChannel(ForwardHit, TraceStart, TraceEnd, ECC_WorldStatic, QueryParams))
	{
		return false;
	}

	// Top of the obstacle: trace down from above it.
	const FVector AboveObstacle = ForwardHit.Location + FVector(0.0f, 0.0f, MaxMantleHeight + 40.0f);
	const FVector BelowObstacle = ForwardHit.Location - FVector(0.0f, 0.0f, 40.0f);
	FHitResult TopHit;
	if (!World->LineTraceSingleByChannel(TopHit, AboveObstacle, BelowObstacle, ECC_WorldStatic, QueryParams))
	{
		return false;
	}

	const float LedgeHeight = TopHit.Location.Z - FeetLocation.Z;
	if (LedgeHeight <= 0.0f || LedgeHeight > MaxMantleHeight)
	{
		return false;
	}

	// Room to stand: the capsule must fit on the ledge top.
	const FVector StandLocation = TopHit.Location + FVector(0.0f, 0.0f, GetCapsuleComponent()->GetScaledCapsuleHalfHeight());
	const FCollisionShape CapsuleShape = FCollisionShape::MakeCapsule(
		GetCapsuleComponent()->GetScaledCapsuleRadius(),
		GetCapsuleComponent()->GetScaledCapsuleHalfHeight());
	if (World->OverlapAnyTestByChannel(StandLocation, FQuat::Identity, ECC_WorldStatic, CapsuleShape, QueryParams))
	{
		return false;
	}

	UE_LOG(LogTemp, Log, TEXT("Mantle detected: ledge %.0f cm ahead (max %.0f). Vault not yet implemented (ECHO-CODE-2)."),
		LedgeHeight, MaxMantleHeight);
	return true;
}
