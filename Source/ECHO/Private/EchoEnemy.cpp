// Enemy pawn — implementation.

#include "EchoEnemy.h"
#include "EchoEnemyAIController.h"
#include "EchoEncounterDirector.h"
#include "EchoPatrolComponent.h"
#include "EchoPatrolData.h"
#include "Animation/AnimInstance.h"
#include "Animation/AnimMontage.h"
#include "Components/CapsuleComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "GameFramework/CharacterMovementComponent.h"

AEchoEnemy::AEchoEnemy()
{
	PatrolComponent = CreateDefaultSubobject<UEchoPatrolComponent>(TEXT("PatrolComponent"));

	// The engine auto-possesses with the AI controller, so a
	// director-spawned enemy starts thinking without the level
	// wiring a controller by hand.
	AIControllerClass = AEchoEnemyAIController::StaticClass();
	AutoPossessAI = EAutoPossessAI::PlacedInWorldOrSpawned;
}

void AEchoEnemy::BeginPlay()
{
	Super::BeginPlay();
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->MaxWalkSpeed = PatrolWalkSpeed;
	}
	if (!OwningDirector)
	{
		OwningDirector = AEchoEncounterDirector::FindOwningDirector(GetWorld(), this);
		if (OwningDirector)
		{
			EnemyIndex = OwningDirector->FindEnemyIndex(this);
		}
	}
}

float AEchoEnemy::TakeDamage(float DamageAmount, FDamageEvent const& DamageEvent,
	AController* EventInstigator, AActor* DamageCauser)
{
	const float Applied = Super::TakeDamage(DamageAmount, DamageEvent, EventInstigator, DamageCauser);
	if (Applied <= 0.0f || Health <= 0.0f || bIncapacitated)
	{
		// A knocked-out enemy takes no further damage: it is out
		// of the fight, not a target to finish off.
		return 0.0f;
	}

	AEchoEncounterDirector* Director = OwningDirector;
	if (!Director)
	{
		Director = AEchoEncounterDirector::FindOwningDirector(GetWorld(), this);
	}
	if (Director)
	{
		// The director owns the enemy's health and the waves: a hit
		// goes through it, and it destroys the actor when health
		// reaches 0. Sync the local mirror from the director's
		// state afterwards (it may have scaled or clamped it).
		Director->ApplyDamageToEnemy(this, Applied);
		Health = Director->GetEnemyHealth(this);
		return Applied;
	}

	// No director (placed in the world, hit outside an encounter):
	// track health locally and die standing up.
	Health = FMath::Max(0.0f, Health - Applied);
	if (Health <= 0.0f)
	{
		HandleDeathWithoutDirector();
	}
	return Applied;
}

void AEchoEnemy::SetupForEncounter(AEchoEncounterDirector* Director, int32 InEnemyIndex)
{
	if (!Director)
	{
		return;
	}
	OwningDirector = Director;
	EnemyIndex = InEnemyIndex;

	if (Director->Enemies.IsValidIndex(InEnemyIndex))
	{
		Health = Director->Enemies[InEnemyIndex].Health;
		MaxHealth = Health;
	}
	DetectionRangeCm = Director->CurrentSpec.DetectionRangeCm;
	DetectionConeDeg = Director->CurrentSpec.DetectionConeDeg;

	if (Director->PatrolRouteId != NAME_None)
	{
		if (const FEchoPatrolRoute* Route =
			FEchoPatrolData::FindPatrolRoute(Director->PatrolRouteId))
		{
			if (PatrolComponent && PatrolComponent->SetRoute(*Route))
			{
				PatrolComponent->StartPatrol();
			}
		}
		else
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoEnemy: patrol route '%s' not in the generated table — the enemy stands at its cover point."),
				*Director->PatrolRouteId.ToString());
		}
	}
	// PatrolRouteId unset = the sprint-2 behaviour: the enemy stands
	// at its cover point and the director turns its facing toward
	// the player when suspicious or worse.
}

void AEchoEnemy::SetIncapacitated()
{
	if (bIncapacitated)
	{
		return;
	}
	bIncapacitated = true;

	// Stop the body: no more patrol, no more pathfinding. The
	// controller's Tick already returns early for an incapacitated
	// pawn, so nothing will re-issue a move.
	if (PatrolComponent)
	{
		PatrolComponent->StopPatrol();
	}
	if (AController* Controller = GetController())
	{
		Controller->StopMovement();
	}
	if (UCharacterMovementComponent* Movement = GetCharacterMovement())
	{
		Movement->StopMovementImmediately();
	}

	// The fall-down (code sprint 15, ECHO-CODE-15; the montage
	// first, since code sprint 16, ECHO-CODE-16): a proper fall
	// animation plays first when one is assigned (FallMontage),
	// and the body lies down when it ends. With no montage the
	// body falls down immediately — the sprint-15 behaviour.
	// Either way the body ends up lying in the world, still
	// counting toward wave clears.
	if (!PlayFallMontage())
	{
		ApplyFallDown();
	}
	// Health is deliberately left as it was — the enemy was not
	// hurt, it was knocked out.
	UE_LOG(LogTemp, Log, TEXT("AEchoEnemy: '%s' incapacitated (non-lethal takedown)."), *GetName());
}

bool AEchoEnemy::PlayFallMontage()
{
	if (!FallMontage)
	{
		return false;
	}
	USkeletalMeshComponent* Mesh = GetMesh();
	if (!Mesh)
	{
		return false;
	}
	UAnimInstance* AnimInstance = Mesh->GetAnimInstance();
	if (!AnimInstance)
	{
		return false;
	}

	// The montage plays on the mesh that is about to fall.
	// Montage_Play returns the length played (0 when it could
	// not start — a montage with no slots, or an anim instance
	// that refused it), so a 0 is a failed play, not a play.
	const float PlayedLength = AnimInstance->Montage_Play(FallMontage);
	if (PlayedLength <= 0.0f)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoEnemy: '%s' fall montage '%s' failed to play — falling down without it."),
			*GetName(), *FallMontage->GetName());
		return false;
	}
	AnimInstance->OnMontageEnded.AddDynamic(this, &AEchoEnemy::HandleFallMontageEnded);
	bFallMontagePlayed = true;
	UE_LOG(LogTemp, Log,
		TEXT("AEchoEnemy: '%s' playing fall montage '%s' (%.2fs) — the body lies down when it ends."),
		*GetName(), *FallMontage->GetName(), PlayedLength);
	return true;
}

void AEchoEnemy::HandleFallMontageEnded(UAnimMontage* Montage, bool bInterrupted)
{
	if (Montage != FallMontage)
	{
		// Another montage ended (a patrol animation, a hit
		// reaction) — not the fall. The body is not ours to
		// drop on that event.
		return;
	}
	if (USkeletalMeshComponent* Mesh = GetMesh())
	{
		if (UAnimInstance* AnimInstance = Mesh->GetAnimInstance())
		{
			AnimInstance->OnMontageEnded.RemoveDynamic(this, &AEchoEnemy::HandleFallMontageEnded);
		}
	}
	if (bInterrupted)
	{
		UE_LOG(LogTemp, Log,
			TEXT("AEchoEnemy: '%s' fall montage interrupted — the body still lies down."),
			*GetName());
	}
	// The montage is over either way: the body ends up lying
	// down, by ragdoll or by the code-driven pose.
	ApplyFallDown();
}

void AEchoEnemy::ApplyFallDown()
{
	// Idempotent: a body already lying down does not fall
	// twice (the montage end and a second SetIncapacitated
	// both route here, and the second call is a no-op).
	if (bRagdolled || bLyingPose)
	{
		return;
	}
	// The fall-down (code sprint 15, ECHO-CODE-15): the body
	// lies down where it was knocked out, instead of standing
	// there until the animation step. Two paths, both
	// asset-free — no animation asset, no ragdoll asset is
	// created here; the code drives what the mesh already has.
	//
	// Ragdoll first: when the skeletal mesh has a physics asset
	// (the template mannequin does — SK_Mannequin_PhysicsAsset —
	// and a MetaHuman mesh does too), the capsule stops
	// colliding and stops being driven, and the mesh simulates
	// physics, so the body crumples where it stood. The
	// movement mode goes to MOVE_None first, so the movement
	// component never fights the simulation for the capsule.
	// A physics asset is a LAPTOP step only in the sense that
	// the enemy Blueprint child must carry a mesh that has one;
	// nothing is authored here.
	//
	// Lying pose fallback: when the mesh has no physics asset,
	// SetSimulatePhysics would do nothing visible (and log a
	// warning), so the mesh is pitched flat by code instead —
	// a felled-tree fall, rotating about the mesh origin at
	// the feet, so the head ends at ground level in front of
	// the body. It reads as knocked out, not standing, and it
	// needs no asset at all. The fall montage (code sprint 16)
	// is the animation on top of this: it plays first, and
	// this is the resting state it hands over to.
	if (USkeletalMeshComponent* Mesh = GetMesh())
	{
		if (Mesh->GetPhysicsAsset())
		{
			if (UCharacterMovementComponent* Movement = GetCharacterMovement())
			{
				Movement->SetMovementMode(MOVE_None);
			}
			if (UCapsuleComponent* Capsule = GetCapsuleComponent())
			{
				Capsule->SetCollisionEnabled(ECollisionEnabled::NoCollision);
			}
			Mesh->SetCollisionProfileName(TEXT("Ragdoll"));
			Mesh->SetSimulatePhysics(true);
			Mesh->WakeAllRigidBodies();
			bRagdolled = true;
			UE_LOG(LogTemp, Log,
				TEXT("AEchoEnemy: '%s' ragdolled (physics asset present)."),
				*GetName());
		}
		else
		{
			Mesh->SetRelativeRotation(FRotator(-90.0f, 0.0f, 0.0f));
			bLyingPose = true;
			UE_LOG(LogTemp, Log,
				TEXT("AEchoEnemy: '%s' lying pose (no physics asset — code-driven fall)."),
				*GetName());
		}
	}
}

void AEchoEnemy::HandleDeathWithoutDirector()
{
	UE_LOG(LogTemp, Log,
		TEXT("AEchoEnemy: '%s' died outside an encounter — destroying."),
		*GetName());
	Destroy();
}
