// Fail-state listener — implementation.

#include "EchoFailStateListener.h"
#include "EchoCharacter.h"
#include "EchoEncounterDirector.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"

UEchoFailStateListener::UEchoFailStateListener()
{
	PrimaryComponentTick.bCanEverTick = false;
}

void UEchoFailStateListener::BeginPlay()
{
	Super::BeginPlay();
	ResolvePlayer();

	// Bind every director already in the world. Placed directors
	// exist as actors by the time the game mode's BeginPlay runs,
	// even though their own BeginPlay may not have run yet — the
	// binding only needs the actor to exist, not to have started.
	// A director spawned later (a level script) is not covered:
	// call BindDirector for it by hand.
	if (UWorld* World = GetWorld())
	{
		for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
		{
			BindDirector(*It);
		}
	}
}

void UEchoFailStateListener::BindDirector(AEchoEncounterDirector* Director)
{
	if (!Director)
	{
		return;
	}
	Director->OnEncounterFailed.AddDynamic(
		this, &UEchoFailStateListener::HandleEncounterFailed);
}

void UEchoFailStateListener::HandleEncounterFailed(FName EncounterId, FName CheckpointBeat)
{
	ReplayCheckpoint(EncounterId, CheckpointBeat);
}

bool UEchoFailStateListener::ReplayCheckpoint(FName EncounterId, FName CheckpointBeat)
{
	if (bReplaying)
	{
		// A second enemy hit 100 in the same tick, or the same
		// failure broadcast twice: the first replay is already
		// running, so this one is a no-op.
		return false;
	}

	AEchoEncounterDirector* Director = FindDirectorById(EncounterId);
	if (!Director)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoFailStateListener: encounter '%s' failed but no director in this world carries that id — nothing replayed."),
			*EncounterId.ToString());
		return false;
	}
	if (Director->EncounterState != EEchoEncounterState::Failed)
	{
		// The director already recovered (re-armed by something
		// else, or a duplicate broadcast after the replay): there
		// is nothing to replay.
		return false;
	}

	bReplaying = true;

	// Restore the player first, so the freshly re-armed encounter
	// never sees the player standing where they were caught.
	const bool bRestored = RestorePlayerToCheckpoint(Director);

	// Reset and re-arm with the same encounter id: fresh enemies
	// at their cover points, suspicion back to zero, wave 0.
	// BeginEncounterById calls ResetEncounter itself, so one call
	// is the whole re-arm.
	const bool bRearmed = Director->BeginEncounterById(EncounterId);

	++FailCount;
	LastFailedEncounterId = EncounterId;
	LastCheckpointBeat = CheckpointBeat;

	UE_LOG(LogTemp, Log,
		TEXT("UEchoFailStateListener: encounter '%s' failed at checkpoint '%s' — player restored: %s, encounter re-armed: %s (failure #%d)."),
		*EncounterId.ToString(), *CheckpointBeat.ToString(),
		bRestored ? TEXT("yes") : TEXT("no"),
		bRearmed ? TEXT("yes") : TEXT("no"), FailCount);

	bReplaying = false;
	OnCheckpointReplayed.Broadcast(EncounterId, CheckpointBeat);
	return bRearmed;
}

AEchoEncounterDirector* UEchoFailStateListener::FindDirectorById(FName EncounterId) const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	AEchoEncounterDirector* Fallback = nullptr;
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		if (It->EncounterId != EncounterId)
		{
			continue;
		}
		if (It->EncounterState == EEchoEncounterState::Failed)
		{
			// The one that actually failed — prefer it over any
			// other placement carrying the same id.
			return *It;
		}
		if (!Fallback)
		{
			Fallback = *It;
		}
	}
	return Fallback;
}

bool UEchoFailStateListener::RestorePlayerToCheckpoint(AEchoEncounterDirector* Director) const
{
	if (!Director)
	{
		return false;
	}
	AEchoCharacter* Player = PlayerCharacter;
	if (!Player)
	{
		if (APlayerController* Controller = UGameplayStatics::GetPlayerController(GetWorld(), 0))
		{
			Player = Cast<AEchoCharacter>(Controller->GetPawn());
		}
	}
	if (!Player)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoFailStateListener: no player character to restore — the encounter was re-armed in place."));
		return false;
	}
	if (Director->CheckpointPlayerLocation.IsZero())
	{
		// The encounter began with no player position recorded
		// (no player character at BeginEncounter): leave the
		// player where they are and re-arm around them.
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoFailStateListener: encounter '%s' has no checkpoint position — the player stays where they are."),
			*Director->EncounterId.ToString());
		return false;
	}

	// Teleport, don't walk: the replay is a reset, not a retreat.
	// Zero the velocity first, so the player does not keep
	// sliding in the direction they were sprinting when seen.
	if (UCharacterMovementComponent* Movement = Player->GetCharacterMovement())
	{
		Movement->Velocity = FVector::ZeroVector;
		Movement->StopMovementImmediately();
	}
	const bool bTeleported = Player->TeleportTo(
		Director->CheckpointPlayerLocation, Director->CheckpointPlayerRotation);
	if (!bTeleported)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("UEchoFailStateListener: teleport to the checkpoint failed — falling back to SetActorLocation."));
		Player->SetActorLocation(Director->CheckpointPlayerLocation, false, nullptr, ETeleportType::TeleportPhysics);
		Player->SetActorRotation(Director->CheckpointPlayerRotation);
	}
	return true;
}

void UEchoFailStateListener::ResolvePlayer()
{
	if (PlayerCharacter)
	{
		return;
	}
	if (APlayerController* Controller = UGameplayStatics::GetPlayerController(GetWorld(), 0))
	{
		PlayerCharacter = Cast<AEchoCharacter>(Controller->GetPawn());
	}
}
