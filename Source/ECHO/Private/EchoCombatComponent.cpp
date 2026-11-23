// Combat component — implementation.

#include "EchoCombatComponent.h"
#include "EchoCharacter.h"
#include "EchoEncounterDirector.h"
#include "EchoInteractionComponent.h"
#include "EchoWeapon.h"
#include "Camera/CameraComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/Character.h"
#include "GameFramework/DamageType.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "TimerManager.h"

UEchoCombatComponent::UEchoCombatComponent()
{
	// The component ticks only so a running lockpick hold can
	// watch for movement (code sprint 15, ECHO-CODE-15):
	// TickComponent returns immediately unless bLockpicking,
	// so there is no per-frame cost when no hold is running.
	PrimaryComponentTick.bCanEverTick = true;
	WeaponClass = AEchoWeapon::StaticClass();
}

void UEchoCombatComponent::BeginPlay()
{
	Super::BeginPlay();
}

void UEchoCombatComponent::TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);
	if (!bLockpicking)
	{
		return;
	}
	(void)DeltaTime;
	(void)TickType;

	// Movement cancellation (code sprint 15, ECHO-CODE-15):
	// a lockpick is a still, two-handed job. Any of these ends
	// the hold before its 3 s are up — the door never opens on
	// a cancel, and the HUD hears why via OnLockpickCancelled.
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		CancelLockpickWithReason(FName(TEXT("cancelled")));
		return;
	}

	// A vault moves the player by definition (and the mantle
	// guard in CanMantle refuses a vault while lockpicking is
	// not a thing — the check here is the backstop, so a vault
	// started the same frame as the hold still cancels it).
	if (AEchoCharacter* Character = Cast<AEchoCharacter>(Owner))
	{
		if (Character->bIsMantling)
		{
			CancelLockpickWithReason(FName(TEXT("mantle")));
			return;
		}
	}

	// Moved: further than LockpickCancelDistanceCm from where
	// the hold started. The distance is 3D (a drop off a ledge
	// counts as moving) and the threshold is a shuffle, not a
	// step, so a breath or a camera turn does not cancel.
	if (FVector::Dist(Owner->GetActorLocation(), LockpickStartLocation) > LockpickCancelDistanceCm)
	{
		CancelLockpickWithReason(FName(TEXT("moved")));
		return;
	}

	// Unfocused: the target stopped being the interaction
	// focus (the player looked away, or the door was opened
	// by something else). The hold is on a door the player is
	// no longer facing.
	if (UEchoInteractionComponent* Interaction = Owner->FindComponentByClass<UEchoInteractionComponent>())
	{
		if (Interaction->GetFocusedInteractable() != LockpickTarget)
		{
			CancelLockpickWithReason(FName(TEXT("unfocused")));
			return;
		}
	}
}

bool UEchoCombatComponent::EquipWeapon(FName WeaponId)
{
	FEchoWeaponData Data;
	if (!AEchoWeapon::FindWeaponData(WeaponId, Data))
	{
		return false;
	}
	UWorld* World = GetWorld();
	if (!World || !WeaponClass)
	{
		return false;
	}

	UnequipWeapon();

	FActorSpawnParameters Params;
	Params.Owner = GetOwner();
	Params.Instigator = Cast<APawn>(GetOwner());
	Params.SpawnCollisionHandlingOverride =
		ESpawnActorCollisionHandlingMethod::AlwaysSpawn;
	AEchoWeapon* Weapon = World->SpawnActor<AEchoWeapon>(WeaponClass,
		FVector::ZeroVector, FRotator::ZeroRotator, Params);
	if (!Weapon)
	{
		return false;
	}
	Weapon->InitializeFromData(Data);

	// Attach to the hand socket when it exists; the template
	// mannequin has "hand_r", a custom mesh may not.
	if (ACharacter* Character = Cast<ACharacter>(GetOwner()))
	{
		if (USkeletalMeshComponent* Mesh = Character->GetMesh())
		{
			if (Mesh->DoesSocketExist(TEXT("hand_r")))
			{
				Weapon->AttachToComponent(Mesh,
					FAttachmentTransformRules::SnapToTargetNotIncludingScale,
					TEXT("hand_r"));
			}
			else
			{
				Weapon->AttachToComponent(Mesh,
					FAttachmentTransformRules::SnapToTargetNotIncludingScale);
			}
		}
	}

	EquippedWeapon = Weapon;
	if (bNonLethalMode)
	{
		// Apply the stored preference; a firearm refuses it and the
		// component flag follows the weapon (see SetNonLethalMode).
		bNonLethalMode = Weapon->SetNonLethalMode(true);
	}
	OnWeaponEquipped.Broadcast(WeaponId);
	return true;
}

void UEchoCombatComponent::UnequipWeapon()
{
	if (EquippedWeapon)
	{
		EquippedWeapon->Destroy();
		EquippedWeapon = nullptr;
	}
}

FName UEchoCombatComponent::GetEquippedWeaponId() const
{
	if (!EquippedWeapon)
	{
		return NAME_None;
	}
	return EquippedWeapon->WeaponData.WeaponId;
}

bool UEchoCombatComponent::Attack()
{
	if (bAttackOnCooldown || !EquippedWeapon)
	{
		return false;
	}
	if (!EquippedWeapon->CanFire())
	{
		// No ammo: the fight is unwinnable by shooting, and the
		// director offers duck / run / hide instead (combat.py
		// Firefight rule). This component does not decide that.
		UE_LOG(LogTemp, Log, TEXT("UEchoCombatComponent: no ammo — duck, run, or hide."));
		return false;
	}

	if (EquippedWeapon->IsTool())
	{
		return UseTool();
	}

	// Non-lethal mode (melee only — firearms refuse it at equip):
	// a hit within range is a takedown, not damage.
	if (bNonLethalMode && EquippedWeapon->SupportsNonLethal() && EquippedWeapon->IsMelee())
	{
		if (AActor* Target = MeleeSweep())
		{
			bAttackOnCooldown = true;
			GetWorld()->GetTimerManager().SetTimer(AttackCooldownHandle, this,
				&UEchoCombatComponent::ClearCooldown,
				EquippedWeapon->FireIntervalSeconds, false);
			return TryNonLethalTakedown(Target);
		}
		return false;
	}

	bool bAttempted = false;
	if (EquippedWeapon->IsMelee())
	{
		if (AActor* Target = MeleeSweep())
		{
			ApplyDamageToTarget(Target, EquippedWeapon->WeaponData.Damage, false);
		}
		EquippedWeapon->Fire();
		bAttempted = true;
	}
	else
	{
		// Firearm: the shot is spent whether it hits or not.
		if (AActor* Target = RangedTrace())
		{
			ApplyDamageToTarget(Target, EquippedWeapon->WeaponData.Damage, false);
		}
		EquippedWeapon->Fire();
		// A shot is heard by everyone in the room.
		ReportNoiseToDirector(EchoCombat::NoiseGunshot);
		bAttempted = true;
	}

	if (bAttempted)
	{
		bAttackOnCooldown = true;
		GetWorld()->GetTimerManager().SetTimer(AttackCooldownHandle, this,
			&UEchoCombatComponent::ClearCooldown,
			EquippedWeapon->FireIntervalSeconds, false);
		OnWeaponFired.Broadcast(EquippedWeapon->WeaponData.WeaponId);
	}
	return bAttempted;
}

void UEchoCombatComponent::Reload()
{
	if (EquippedWeapon)
	{
		EquippedWeapon->Reload(DifficultyMode);
	}
}

bool UEchoCombatComponent::SetNonLethalMode(bool bEnabled)
{
	bNonLethalMode = bEnabled;
	if (EquippedWeapon)
	{
		// A firearm refuses: the flag follows the weapon.
		bNonLethalMode = EquippedWeapon->SetNonLethalMode(bEnabled);
		return bNonLethalMode == bEnabled;
	}
	// No weapon yet: the preference is stored and applied on equip.
	return true;
}

void UEchoCombatComponent::ReportNoiseToDirector(float Amount)
{
	if (AEchoEncounterDirector* Director = FindActiveDirector())
	{
		Director->ReportNoise(Amount, GetOwner()->GetActorLocation());
	}
}

AActor* UEchoCombatComponent::MeleeSweep() const
{
	AActor* Owner = GetOwner();
	UWorld* World = GetWorld();
	if (!Owner || !World || !EquippedWeapon)
	{
		return nullptr;
	}
	const float Range = EquippedWeapon->WeaponData.RangeCm;
	const FVector Origin = Owner->GetActorLocation();
	const FVector Forward = Owner->GetActorForwardVector();
	// The sphere is centred half a range ahead with half a range of
	// radius, so the sweep covers the arc in front of the character
	// out to exactly the weapon's range — and every hit it returns
	// is within range for TryNonLethalTakedown's check.
	const FVector Centre = Origin + Forward * (Range * 0.5f);

	TArray<FHitResult> Hits;
	FCollisionQueryParams QueryParams;
	QueryParams.AddIgnoredActor(Owner);
	QueryParams.AddIgnoredActor(EquippedWeapon);
	// A zero-length sweep is an overlap test at the centre.
	World->SweepMultiByChannel(Hits, Centre, Centre, FQuat::Identity,
		ECC_Pawn, FCollisionShape::MakeSphere(Range * 0.5f), QueryParams);
	for (const FHitResult& Hit : Hits)
	{
		if (AActor* HitActor = Hit.GetActor())
		{
			if (HitActor != Owner && HitActor != EquippedWeapon)
			{
				return HitActor;
			}
		}
	}
	return nullptr;
}

AActor* UEchoCombatComponent::RangedTrace() const
{
	AActor* Owner = GetOwner();
	UWorld* World = GetWorld();
	if (!Owner || !World || !EquippedWeapon)
	{
		return nullptr;
	}
	// From the camera when there is one (aim where the player looks),
	// otherwise from the character, facing forward.
	FVector Start = Owner->GetActorLocation() + FVector(0.0f, 0.0f, 150.0f);
	FVector Direction = Owner->GetActorForwardVector();
	if (AEchoCharacter* Character = Cast<AEchoCharacter>(Owner))
	{
		if (Character->FollowCamera)
		{
			Start = Character->FollowCamera->GetComponentLocation();
			Direction = Character->FollowCamera->GetForwardVector();
		}
	}
	const float Range = EquippedWeapon->WeaponData.RangeCm;
	const FVector End = Start + Direction * Range;

	FHitResult Hit;
	FCollisionQueryParams QueryParams;
	QueryParams.AddIgnoredActor(Owner);
	QueryParams.AddIgnoredActor(EquippedWeapon);
	if (!World->LineTraceSingleByChannel(Hit, Start, End, ECC_Pawn, QueryParams))
	{
		return nullptr;
	}
	return Hit.GetActor();
}

bool UEchoCombatComponent::ApplyDamageToTarget(AActor* Target, float Damage, bool bNonLethal)
{
	if (!Target)
	{
		return false;
	}
	if (bNonLethal)
	{
		return TryNonLethalTakedown(Target);
	}
	if (AEchoEncounterDirector* Director = FindActiveDirector())
	{
		if (APawn* EnemyPawn = Cast<APawn>(Target))
		{
			if (Director->HasEnemy(EnemyPawn))
			{
				return Director->ApplyDamageToEnemy(EnemyPawn, Damage);
			}
		}
	}
	// Not a director enemy: standard damage. The instigator is the
	// character, so kill credit (if anything ever reads it) is theirs.
	AController* Instigator = GetOwner() ? GetOwner()->GetInstigatorController() : nullptr;
	UGameplayStatics::ApplyDamage(Target, Damage, Instigator, GetOwner(),
		UDamageType::StaticClass());
	return true;
}

bool UEchoCombatComponent::TryNonLethalTakedown(AActor* Target)
{
	if (!Target || !EquippedWeapon || !EquippedWeapon->SupportsNonLethal())
	{
		return false;
	}
	// Range check: a takedown is arm's reach, not a ranged trick.
	const float Distance = FVector::Dist(Target->GetActorLocation(),
		GetOwner()->GetActorLocation());
	if (Distance > EquippedWeapon->WeaponData.RangeCm)
	{
		return false;
	}
	if (AEchoEncounterDirector* Director = FindActiveDirector())
	{
		if (APawn* EnemyPawn = Cast<APawn>(Target))
		{
			if (Director->HasEnemy(EnemyPawn))
			{
				// An enemy already knocked out cannot be taken
				// down twice — the director refuses it, and the
				// broadcast below stays silent.
				if (Director->IsEnemyIncapacitated(EnemyPawn))
				{
					return false;
				}
				if (!Director->ApplyNonLethalToEnemy(EnemyPawn))
				{
					return false;
				}
			}
		}
	}
	// ECHO-CODE-6: the director knocked the enemy out (it stays in
	// the world, out of the fight). This broadcast is the hook the
	// HUD / audio listens to.
	OnNonLethalTakedown.Broadcast(Target);
	return true;
}

bool UEchoCombatComponent::UseTool()
{
	if (!EquippedWeapon || !EquippedWeapon->IsTool())
	{
		return false;
	}
	const FName ToolId = EquippedWeapon->WeaponData.WeaponId;

	// Dispatch by registry id (weapons.py kind "tool": five tools).
	// The effect runs first: a tool that cannot act (no patrol in
	// binocular range, no locked door focused, a lockpick already
	// running) spends no charge and starts no cooldown.
	bool bActed = false;
	if (ToolId == FName(TEXT("flare_gun")))
	{
		bActed = UseFlare();
	}
	else if (ToolId == FName(TEXT("smoke_canister")))
	{
		bActed = UseSmoke();
	}
	else if (ToolId == FName(TEXT("flashlight")))
	{
		bActed = UseFlashlight();
	}
	else if (ToolId == FName(TEXT("binoculars")))
	{
		bActed = UseBinoculars();
	}
	else if (ToolId == FName(TEXT("lockpick_set")))
	{
		bActed = UseLockpick();
	}
	else
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoCombatComponent: tool '%s' has no effect — add it to UseTool, do not silently ignore it."),
			*ToolId.ToString());
		return false;
	}
	if (!bActed)
	{
		return false;
	}
	// Spend one charge (infinite tools spend nothing — Fire()
	// returns true and leaves the count alone) and broadcast.
	if (!EquippedWeapon->Fire())
	{
		return false;
	}
	OnToolUsed.Broadcast(ToolId);
	bAttackOnCooldown = true;
	GetWorld()->GetTimerManager().SetTimer(AttackCooldownHandle, this,
		&UEchoCombatComponent::ClearCooldown,
		EquippedWeapon->FireIntervalSeconds, false);
	return true;
}

bool UEchoCombatComponent::UseFlare()
{
	// The flare lands a full tool's range ahead of the player
	// (weapons.py flare_gun range 1500 cm) and pulls every patrol
	// in range toward the light, through the director. With no
	// active encounter the flare still burns — the charge is
	// spent, there is just no patrol to pull.
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return false;
	}
	const FVector FlareLocation = Owner->GetActorLocation()
		+ Owner->GetActorForwardVector() * EchoCombat::FlareRangeCm;
	if (AEchoEncounterDirector* Director = FindActiveDirector())
	{
		Director->ApplyFlare(FlareLocation);
	}
	return true;
}

bool UEchoCombatComponent::UseSmoke()
{
	// The canister pops at the player's feet and drops every
	// sight line in the room to 800 cm for the crossing
	// (weapons.py smoke_canister). With no active encounter the
	// smoke still pops — the charge is spent, there is just no
	// sight line to shorten.
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return false;
	}
	if (AEchoEncounterDirector* Director = FindActiveDirector())
	{
		Director->ApplySmoke(Owner->GetActorLocation());
	}
	return true;
}

bool UEchoCombatComponent::UseFlashlight()
{
	// The beam lights dark corners so Josh can read patrol routes
	// (weapons.py flashlight). The light itself is a HUD /
	// Blueprint effect — this toggles the flag it reads. It never
	// runs out and never deals damage.
	bFlashlightOn = !bFlashlightOn;
	OnFlashlightToggled.Broadcast(bFlashlightOn);
	return true;
}

bool UEchoCombatComponent::UseBinoculars()
{
	// The lenses let Josh read a patrol route from 30 m out
	// (weapons.py binoculars, range 3000 cm): the nearest living
	// enemy inside that range, and the route id its encounter is
	// running. No patrol in range means no read — the tool does
	// not act and spends nothing.
	AEchoEncounterDirector* Director = FindActiveDirector();
	if (!Director)
	{
		return false;
	}
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return false;
	}
	const FVector OwnerLocation = Owner->GetActorLocation();
	const FEchoEnemyState* Nearest = nullptr;
	float NearestDistSq = EchoCombat::BinocularRangeCm * EchoCombat::BinocularRangeCm;
	for (const FEchoEnemyState& Enemy : Director->Enemies)
	{
		if (!Enemy.bAlive || !Enemy.bPositionKnown)
		{
			continue;
		}
		const float DistSq = FVector::DistSquared(Enemy.Location, OwnerLocation);
		if (DistSq < NearestDistSq)
		{
			NearestDistSq = DistSq;
			Nearest = &Enemy;
		}
	}
	if (!Nearest)
	{
		return false;
	}
	OnRouteSpotted.Broadcast(Director->PatrolRouteId, Nearest->Location);
	return true;
}

bool UEchoCombatComponent::UseLockpick()
{
	// The picks open a locked sewer grate or service door, so a
	// locked door is a 3 s hold instead of a dead end (weapons.py
	// lockpick_set). The target is whatever the interaction
	// component is focused on right now; with nothing focused
	// there is nothing to pick. The door itself opens when the
	// hold finishes — the quest / interaction director listens
	// to OnLockpickComplete, this component never opens anything.
	if (bLockpicking)
	{
		return false;
	}
	AActor* Owner = GetOwner();
	if (!Owner)
	{
		return false;
	}
	UEchoInteractionComponent* Interaction = Owner->FindComponentByClass<UEchoInteractionComponent>();
	if (!Interaction)
	{
		return false;
	}
	AActor* Target = Interaction->GetFocusedInteractable();
	if (!Target)
	{
		return false;
	}
	LockpickTarget = Target;
	LockpickStartLocation = Owner->GetActorLocation();
	bLockpicking = true;
	GetWorld()->GetTimerManager().SetTimer(LockpickTimerHandle, this,
		&UEchoCombatComponent::CompleteLockpick,
		EchoCombat::LockpickSeconds, false);
	return true;
}

void UEchoCombatComponent::CompleteLockpick()
{
	bLockpicking = false;
	AActor* Target = LockpickTarget;
	LockpickTarget = nullptr;
	OnLockpickComplete.Broadcast(Target);
}

void UEchoCombatComponent::CancelLockpick()
{
	CancelLockpickWithReason(FName(TEXT("cancelled")));
}

void UEchoCombatComponent::CancelLockpickWithReason(FName Reason)
{
	if (!bLockpicking)
	{
		return;
	}
	bLockpicking = false;
	AActor* Target = LockpickTarget;
	LockpickTarget = nullptr;
	if (UWorld* World = GetWorld())
	{
		World->GetTimerManager().ClearTimer(LockpickTimerHandle);
	}
	OnLockpickCancelled.Broadcast(Reason, Target);
}

AEchoEncounterDirector* UEchoCombatComponent::FindActiveDirector() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		if (It->EncounterState == EEchoEncounterState::Active)
		{
			return *It;
		}
	}
	return nullptr;
}

void UEchoCombatComponent::ClearCooldown()
{
	bAttackOnCooldown = false;
}
