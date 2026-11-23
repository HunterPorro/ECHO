// Player character — implementation.

#include "EchoCharacter.h"
#include "EchoCombatComponent.h"
#include "EchoGameMode.h"
#include "EchoInteractionComponent.h"
#include "EchoSaveGame.h"
#include "EchoTimelineSightEffect.h"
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

	// The sight visual (code sprint 14): grade + focused
	// interactable highlight + outline material. It ticks itself.
	TimelineSightEffect = CreateDefaultSubobject<UEchoTimelineSightEffect>(TEXT("TimelineSightEffect"));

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

	// A vault owns the tick: no sprint bookkeeping, no movement
	// input, no headache drain while the character is mid-vault.
	if (bIsMantling)
	{
		UpdateMantle(DeltaTime);
		return;
	}

	UpdateSprint(DeltaTime);
	UpdateTimelineSight(DeltaTime);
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
	if (TimelineSightAction)
	{
		// Hold action: Started turns the sight on, Completed (key
		// released, or the action cancelled) turns it off.
		EnhancedInput->BindAction(TimelineSightAction, ETriggerEvent::Started, this, &AEchoCharacter::StartTimelineSight);
		EnhancedInput->BindAction(TimelineSightAction, ETriggerEvent::Completed, this, &AEchoCharacter::StopTimelineSight);
	}
	if (PauseAction)
	{
		EnhancedInput->BindAction(PauseAction, ETriggerEvent::Started, this, &AEchoCharacter::PausePressed);
	}
}

void AEchoCharacter::Move(const FInputActionValue& Value)
{
	// No steering mid-vault: the vault owns the character's position
	// until it lands or cancels.
	if (bIsMantling)
	{
		return;
	}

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

void AEchoCharacter::PausePressed()
{
	// Toggle the game mode's pause menu (code sprint 13). No game
	// mode, no menu — nothing happens. While a menu is open this
	// binding cannot fire (input mode is UI-only then); Escape
	// closes the menu instead.
	UWorld* World = GetWorld();
	AEchoGameMode* GameMode = World ? World->GetAuthGameMode<AEchoGameMode>() : nullptr;
	if (GameMode)
	{
		GameMode->TogglePauseMenu();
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
	// The vault itself lives in TryMantle (code sprint 6); this is
	// still the void wrapper the Enhanced Input binding needs.
	TryMantle();
}

bool AEchoCharacter::IsMoving() const
{
	return GetVelocity().SizeSquared2D() > 1.0f;
}

bool AEchoCharacter::CanSprint() const
{
	return CurrentStamina > 0.0f && !bIsCrouched && !bIsTimelineSightActive && IsMoving();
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
	// Timeline Sight slows the player: holding your breath is not
	// sprinting, and the speed is the walk (or crouch) speed times
	// the sight multiplier. Stamina still regens while sighted.
	if (bIsTimelineSightActive)
	{
		bIsSprinting = false;
		CurrentStamina = FMath::Min(MaxStamina, CurrentStamina + StaminaRegenRate * DeltaTime);
		const float BaseSpeed = bIsCrouched ? CrouchSpeed : WalkSpeed;
		GetCharacterMovement()->MaxWalkSpeed = BaseSpeed * TimelineSightSpeedMultiplier;
		return;
	}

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

bool AEchoCharacter::CanMantle() const
{
	if (bIsMantling)
	{
		return false;
	}
	// No vault while sprinting: the vault is a deliberate move, not
	// something you do at full speed.
	if (bIsSprinting)
	{
		return false;
	}
	UCharacterMovementComponent* Movement = GetCharacterMovement();
	if (!Movement)
	{
		return false;
	}
	// Movement disabled (MOVE_None, e.g. during a fail-state replay)
	// is the player-side proxy for "incapacitated": the player has
	// no incapacitated state in C++ (that is an enemy concept).
	if (Movement->MovementMode == MOVE_None)
	{
		return false;
	}
	return true;
}

bool AEchoCharacter::FindMantleTarget(FVector& OutStandLocation, float& OutLedgeHeight)
{
	// Detection (unchanged from sprint 1): three checks, all must pass.
	// 1. Forward trace at chest height: is there something in front?
	// 2. Downward trace from above that something: where is its top?
	// 3. Capsule overlap at the top: is there room to stand there?
	// The top must be within MaxMantleHeight of the character's feet.
	// Being in the air is covered here too: no ledge found means no
	// vault, whether the character is standing or falling.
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

	OutStandLocation = StandLocation;
	OutLedgeHeight = LedgeHeight;
	return true;
}

bool AEchoCharacter::TryMantle()
{
	// Full vault (ECHO-CODE-2, code sprint 6): detection finds the
	// ledge, then the character is interpolated up and over it in
	// MantleDuration seconds. Gravity is out of the picture during
	// the vault (movement mode Flying) so the interpolation is not
	// fighting a fall; UpdateMantle drives the move each tick and
	// restores Walking on landing.
	if (!CanMantle())
	{
		return false;
	}

	FVector StandLocation;
	float LedgeHeight = 0.0f;
	if (!FindMantleTarget(StandLocation, LedgeHeight))
	{
		return false;
	}

	MantleStartLocation = GetActorLocation();
	MantleTargetLocation = StandLocation;
	MantleElapsed = 0.0f;
	bIsMantling = true;
	GetCharacterMovement()->SetMovementMode(MOVE_Flying);

	UE_LOG(LogTemp, Log, TEXT("Mantle started: ledge %.0f cm ahead, vault %.2f s."),
		LedgeHeight, MantleDuration);
	return true;
}

void AEchoCharacter::UpdateMantle(float DeltaTime)
{
	if (!bIsMantling)
	{
		return;
	}

	MantleElapsed += DeltaTime;
	const float Alpha = FMath::Clamp(MantleElapsed / MantleDuration, 0.0f, 1.0f);

	// The ledge must still be there: re-run the down trace above the
	// target. If the world changed mid-vault (a moving platform, a
	// scripted collapse), cancel cleanly instead of landing in air.
	UWorld* World = GetWorld();
	if (World)
	{
		const FVector AboveTarget = MantleTargetLocation + FVector(0.0f, 0.0f, MaxMantleHeight + 40.0f);
		const FVector BelowTarget = MantleTargetLocation - FVector(0.0f, 0.0f, 40.0f);
		FHitResult RecheckHit;
		FCollisionQueryParams QueryParams;
		QueryParams.AddIgnoredActor(this);
		if (!World->LineTraceSingleByChannel(RecheckHit, AboveTarget, BelowTarget, ECC_WorldStatic, QueryParams))
		{
			CancelMantle();
			return;
		}
	}

	// Straight line from feet to ledge top, plus a sine arc so the
	// character rises over the ledge instead of sliding through it.
	// At Alpha == 1 the arc is zero and the position is exactly the
	// stand location. No sweep during the vault: the path was
	// validated by the traces, and sweeping would snag on the ledge
	// face the character is vaulting over.
	FVector NewLocation = FMath::Lerp(MantleStartLocation, MantleTargetLocation, Alpha);
	NewLocation.Z += FMath::Sin(Alpha * PI) * MantleArcHeight;
	SetActorLocation(NewLocation, false);

	if (Alpha >= 1.0f)
	{
		bIsMantling = false;
		GetCharacterMovement()->SetMovementMode(MOVE_Walking);
		// Final placement with a sweep so the character never ends
		// inside geometry. If the sweep fails, the character stays
		// at the last interpolated spot and the log says so.
		if (!SetActorLocation(MantleTargetLocation, true))
		{
			UE_LOG(LogTemp, Warning, TEXT("Mantle landed: final swept placement failed, staying at vault end."));
		}
	}
}

void AEchoCharacter::CancelMantle()
{
	// Clean abort: stop the vault, restore normal movement at the
	// current location, and let gravity sort out the rest (Walking
	// with no floor under the character falls normally).
	bIsMantling = false;
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->SetMovementMode(MOVE_Walking);
	}
	UE_LOG(LogTemp, Warning, TEXT("Mantle cancelled: ledge check failed mid-vault."));
}

void AEchoCharacter::StartTimelineSight()
{
	if (bIsTimelineSightActive)
	{
		return;
	}
	bIsTimelineSightActive = true;
	OnTimelineSightChanged.Broadcast(true);
	if (TimelineSightEffect)
	{
		TimelineSightEffect->SetSightActive(true);
	}
}

void AEchoCharacter::StopTimelineSight()
{
	if (!bIsTimelineSightActive)
	{
		return;
	}
	bIsTimelineSightActive = false;
	OnTimelineSightChanged.Broadcast(false);
	if (TimelineSightEffect)
	{
		TimelineSightEffect->SetSightActive(false);
	}
}

float AEchoCharacter::GetTimelineSightIntensity() const
{
	return TimelineSightEffect ? TimelineSightEffect->GetIntensity() : 0.0f;
}

float AEchoCharacter::GetSightRevealHoldProgress() const
{
	return TimelineSightEffect ? TimelineSightEffect->GetRevealHoldProgress() : 0.0f;
}

FName AEchoCharacter::GetSightRevealHoldCollectibleId() const
{
	return TimelineSightEffect ? TimelineSightEffect->GetRevealHoldCollectibleId() : NAME_None;
}

void AEchoCharacter::UpdateTimelineSight(float DeltaTime)
{
	if (!bIsTimelineSightActive)
	{
		return;
	}

	// The cost is the headache meter (game_state.py add_headache,
	// clamped 0..100, shared with time travel). The game mode owns
	// the save; without a game mode or a save there is nothing to
	// drain, and the sight still works — the HUD hook fires either
	// way, so a test level with no save still shows the highlight.
	UWorld* World = GetWorld();
	AEchoGameMode* GameMode = World ? World->GetAuthGameMode<AEchoGameMode>() : nullptr;
	if (GameMode && GameMode->CurrentSave)
	{
		GameMode->CurrentSave->AddHeadache(TimelineSightHeadacheDrainRate * DeltaTime);
		if (GameMode->CurrentSave->Headache >= 100.0f)
		{
			// The meter is full: the sight cuts out on its own.
			// The player has to let the meter recover (time travel
			// and the sight share it; nothing in C++ lowers it yet).
			StopTimelineSight();
			UE_LOG(LogTemp, Log, TEXT("Timeline Sight cut out: headache at 100."));
		}
	}
}
