// Combat component — implementation.

#include "EchoCombatComponent.h"
#include "EchoCharacter.h"
#include "EchoEncounterDirector.h"
#include "EchoWeapon.h"
#include "Camera/CameraComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/Character.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "TimerManager.h"

UEchoCombatComponent::UEchoCombatComponent()
{
	PrimaryComponentTick.bCanEverTick = false;
	WeaponClass = AEchoWeapon::StaticClass();
}

void UEchoCombatComponent::BeginPlay()
{
	Super::BeginPlay();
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
	if (!EquippedWeapon->Fire())
	{
		return false;
	}
	// The tool's fiction effect (a flare pulling a patrol toward the
	// light, smoke dropping sight lines to 800 cm) is director / AI
	// wiring, not implemented here — the broadcast is the hook.
	// TODO (ECHO-CODE-5): tool effects on the encounter director.
	OnToolUsed.Broadcast(EquippedWeapon->WeaponData.WeaponId);
	bAttackOnCooldown = true;
	GetWorld()->GetTimerManager().SetTimer(AttackCooldownHandle, this,
		&UEchoCombatComponent::ClearCooldown,
		EquippedWeapon->FireIntervalSeconds, false);
	return true;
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
