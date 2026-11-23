// Encounter director — implementation.

#include "EchoEncounterDirector.h"
#include "EchoCharacter.h"
#include "EchoEncounterData.h"
#include "EchoEnemy.h"
#include "EchoGameMode.h"
#include "EchoSetPieceDirector.h"
#include "EchoToolEffects.h"
#include "EngineUtils.h"
#include "Engine/World.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Math/UnrealMathUtility.h"

AEchoEncounterDirector::AEchoEncounterDirector()
{
	PrimaryActorTick.bCanEverTick = true;

	// The tool visuals (code sprint 14): the flare light + smoke
	// emitter. Owned by the director, ticked from its Tick — the
	// same CreateDefaultSubobject shape as the set-piece
	// director's convoy chase and the manager's level loader.
	ToolEffects = CreateDefaultSubobject<UEchoToolEffects>(TEXT("ToolEffects"));
}

void AEchoEncounterDirector::BeginPlay()
{
	Super::BeginPlay();
	ResolvePlayer();
}

void AEchoEncounterDirector::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Smoke clouds expire on their own clock, even when the
	// encounter is not active — a cloud popped just before the
	// encounter cleared does not linger into the next one.
	for (int32 i = ActiveSmokeClouds.Num() - 1; i >= 0; --i)
	{
		ActiveSmokeClouds[i].RemainingSeconds -= DeltaTime;
		if (ActiveSmokeClouds[i].RemainingSeconds <= 0.0f)
		{
			ActiveSmokeClouds.RemoveAt(i);
		}
	}

	// The tool visuals (code sprint 14) tick on their own clock
	// too: a flare light decays and goes out, a smoke emitter
	// clears when its cloud's time is up — even when the
	// encounter is not active any more.
	if (ToolEffects)
	{
		ToolEffects->Tick(DeltaTime);
	}

	if (EncounterState != EEchoEncounterState::Active)
	{
		return;
	}
	if (!PlayerCharacter)
	{
		return;
	}

	// Sprinting is loud: 25/s of noise to enemies in range (the trip
	// magnitude — a design value, not in the Python data). Crouching
	// and walking are quiet; glass and gunshots are discrete events
	// via ReportNoise.
	const bool bPlayerSprinting = PlayerCharacter->bIsSprinting;
	const FVector PlayerLocation = GetPlayerLocation();

	for (int32 Index = 0; Index < Enemies.Num(); ++Index)
	{
		FEchoEnemyState& Enemy = Enemies[Index];
		if (!Enemy.bAlive || Enemy.WaveIndex != ActiveWave)
		{
			continue;
		}
		if (bPlayerSprinting && Enemy.bPositionKnown)
		{
			const float Range = FEchoDifficulty::GetEffectiveDetectionRange(
				Difficulty, CurrentSpec.DetectionRangeCm);
			if (FVector::Dist(Enemy.Location, PlayerLocation) <= Range)
			{
				ApplyNoiseToEnemy(Index, EchoCombat::NoiseTrip * DeltaTime, PlayerLocation);
			}
		}
		UpdateEnemyDetection(Index, DeltaTime);
		if (EncounterState != EEchoEncounterState::Active)
		{
			// Detection hit 100 and failed the encounter mid-loop.
			return;
		}
	}
}

bool AEchoEncounterDirector::BeginEncounter()
{
	return BeginEncounterById(EncounterId);
}

bool AEchoEncounterDirector::BeginEncounterById(FName InEncounterId)
{
	const FEchoEncounterSpec* Spec = FEchoEncounterData::FindEncounterSpec(InEncounterId);
	if (!Spec)
	{
		UE_LOG(LogTemp, Error,
			TEXT("AEchoEncounterDirector: unknown encounter id '%s' — check the generated data table."),
			*InEncounterId.ToString());
		return false;
	}

	ResetEncounter();
	EncounterId = InEncounterId;
	CurrentSpec = *Spec;
	EncounterState = EEchoEncounterState::Active;
	ActiveWave = 0;

	// The checkpoint for this run (ECHO-CODE-7): where the player
	// is standing right now. The fail-state listener teleports
	// them back here if the encounter fails. Recorded before the
	// first wave spawns, so the player is never restored into the
	// middle of a fight that already started.
	if (PlayerCharacter)
	{
		CheckpointPlayerLocation = PlayerCharacter->GetActorLocation();
		CheckpointPlayerRotation = PlayerCharacter->GetActorRotation();
	}
	else
	{
		CheckpointPlayerLocation = FVector::ZeroVector;
		CheckpointPlayerRotation = FRotator::ZeroRotator;
	}

	// Spider and elevator kinds spawn no enemies: the spider is a
	// hide and the elevator is timed waves, and both are set pieces
	// now (ECHO-CODE-10): hand the encounter to the placed
	// set-piece director. A level can pin a piece on SetPieceId;
	// otherwise the director plays the piece staged for this
	// encounter's checkpoint beat. No piece staged for the beat
	// means the encounter runs as a data-only set piece and still
	// completes through MarkBeatComplete.
	if (CurrentSpec.Kind == EEchoEncounterKind::Spider ||
		CurrentSpec.Kind == EEchoEncounterKind::Elevator)
	{
		if (AEchoSetPieceDirector* SetPieceDirector = FindSetPieceDirector())
		{
			if (SetPieceId != NAME_None)
			{
				SetPieceDirector->PlayPiece(SetPieceId);
			}
			else if (!SetPieceDirector->TriggerForBeat(CurrentSpec.CheckpointBeat))
			{
				UE_LOG(LogTemp, Log,
					TEXT("AEchoEncounterDirector: encounter '%s' is a %s set piece with no piece staged for beat '%s' — running as a data-only set piece."),
					*EncounterId.ToString(),
					CurrentSpec.Kind == EEchoEncounterKind::Spider ? TEXT("spider") : TEXT("elevator"),
					*CurrentSpec.CheckpointBeat.ToString());
			}
		}
		else
		{
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoEncounterDirector: encounter '%s' is a %s set piece but no set-piece director is placed in the level — nothing staged."),
				*EncounterId.ToString(),
				CurrentSpec.Kind == EEchoEncounterKind::Spider ? TEXT("spider") : TEXT("elevator"));
		}
	}
	else
	{
		SpawnWave(0);
	}

	OnEncounterStarted.Broadcast(EncounterId);
	return true;
}

void AEchoEncounterDirector::EndEncounter()
{
	EncounterState = EEchoEncounterState::Inactive;
	for (FEchoEnemyState& Enemy : Enemies)
	{
		if (Enemy.SpawnedActor)
		{
			Enemy.SpawnedActor->Destroy();
			Enemy.SpawnedActor = nullptr;
		}
	}
	Enemies.Empty();
}

void AEchoEncounterDirector::ResetEncounter()
{
	EndEncounter();
	CurrentSpec = FEchoEncounterSpec();
	ActiveWave = 0;
	// The smoke clears with the encounter; the next
	// BeginEncounterById starts with clean air.
	ActiveSmokeClouds.Empty();
	// The checkpoint belongs to the run that just ended; the next
	// BeginEncounterById records a fresh one.
	CheckpointPlayerLocation = FVector::ZeroVector;
	CheckpointPlayerRotation = FRotator::ZeroRotator;
}

void AEchoEncounterDirector::MarkBeatComplete()
{
	if (EncounterState != EEchoEncounterState::Active)
	{
		return;
	}
	EncounterState = EEchoEncounterState::Cleared;
	OnEncounterCleared.Broadcast(EncounterId);
	// The beat is complete on the save too (ECHO-CODE-22): the
	// game mode marks the checkpoint beat and fires the
	// autosave check for it. Before this sprint the encounter
	// only cleared its own state and a beat completed through
	// the encounter director alone never autosaved.
	ReportBeatCompleted(CurrentSpec.CheckpointBeat);
}

void AEchoEncounterDirector::ReportBeatCompleted(FName BeatId) const
{
	if (BeatId.IsNone())
	{
		return;
	}
	UWorld* World = GetWorld();
	if (!World)
	{
		return;
	}
	if (AEchoGameMode* GameMode = Cast<AEchoGameMode>(World->GetAuthGameMode()))
	{
		GameMode->OnBeatCompleted(BeatId);
	}
}

FEchoEncounterFairness AEchoEncounterDirector::GetFairness() const
{
	return CurrentSpec.Fairness;
}

float AEchoEncounterDirector::GetWarningSeconds() const
{
	return CurrentSpec.Fairness.WarningSeconds;
}

// -- Tool visuals (code sprint 14, ECHO-CODE-14) ------------------------
TArray<FEchoFlareVisual> AEchoEncounterDirector::GetActiveFlareVisuals() const
{
	return ToolEffects ? ToolEffects->GetActiveFlareVisuals() : TArray<FEchoFlareVisual>();
}

TArray<FEchoSmokeVisual> AEchoEncounterDirector::GetActiveSmokeVisuals() const
{
	return ToolEffects ? ToolEffects->GetActiveSmokeVisuals() : TArray<FEchoSmokeVisual>();
}

bool AEchoEncounterDirector::ReportNoise(float Amount, FVector Location)
{
	if (EncounterState != EEchoEncounterState::Active)
	{
		return false;
	}
	bool bHeard = false;
	for (int32 Index = 0; Index < Enemies.Num(); ++Index)
	{
		const FEchoEnemyState& Enemy = Enemies[Index];
		if (!Enemy.bAlive || Enemy.WaveIndex != ActiveWave || !Enemy.bPositionKnown)
		{
			continue;
		}
		const float Range = FEchoDifficulty::GetEffectiveDetectionRange(
			Difficulty, CurrentSpec.DetectionRangeCm);
		if (FVector::Dist(Enemy.Location, Location) <= Range)
		{
			ApplyNoiseToEnemy(Index, Amount, Location);
			bHeard = true;
		}
		if (EncounterState != EEchoEncounterState::Active)
		{
			// A noise event pushed an enemy to hunting.
			return bHeard;
		}
	}
	return bHeard;
}

// -- Tool effects (code sprint 8, ECHO-CODE-5) ---------------------------
int32 AEchoEncounterDirector::ApplyFlare(FVector Location)
{
	// The visual first (code sprint 14): the flare burns even
	// when the encounter is not active — UseFlare spends the
	// charge either way, and a fired flare is a light in the
	// room whether or not a patrol is there to see it. The
	// MECHANICAL effect below still needs an active encounter.
	if (ToolEffects)
	{
		ToolEffects->SpawnFlareVisual(Location);
	}
	if (EncounterState != EEchoEncounterState::Active)
	{
		return 0;
	}
	int32 Pulled = 0;
	for (int32 Index = 0; Index < Enemies.Num(); ++Index)
	{
		FEchoEnemyState& Enemy = Enemies[Index];
		if (!Enemy.bAlive || Enemy.WaveIndex != ActiveWave || !Enemy.bPositionKnown)
		{
			continue;
		}
		// The flare only pulls a patrol that can see the light:
		// inside the tool's own range (1500 cm).
		if (FVector::Dist(Enemy.Location, Location) > EchoCombat::FlareRangeCm)
		{
			continue;
		}
		// Raise suspicion to the Suspicious floor (30) and no
		// further — the patrol walks to the light to investigate,
		// it does not go hunting. ApplyNoiseToEnemy sets the
		// stimulus location and recomputes the level without ever
		// lowering it; a zero amount still sets the stimulus, so
		// an already-suspicious enemy is still pulled.
		const float Raise = FMath::Max(0.0f, EchoCombat::FlareSuspicionFloor - Enemy.Suspicion);
		ApplyNoiseToEnemy(Index, Raise, Location);
		++Pulled;
		if (EncounterState != EEchoEncounterState::Active)
		{
			// A flare never reaches Hunting on its own (the floor
			// is 30), but stop the loop if the encounter failed
			// for another reason mid-call.
			break;
		}
	}
	return Pulled;
}

bool AEchoEncounterDirector::ApplySmoke(FVector Location, float DurationSeconds)
{
	// The visual first (code sprint 14), same rule as the flare:
	// the canister pops even when the encounter is not active —
	// UseSmoke spends the charge either way. The MECHANICAL cloud
	// below still needs an active encounter.
	if (ToolEffects)
	{
		ToolEffects->SpawnSmokeVisual(Location, DurationSeconds);
	}
	if (EncounterState != EEchoEncounterState::Active)
	{
		return false;
	}
	FEchoSmokeCloud Cloud;
	Cloud.Location = Location;
	Cloud.RadiusCm = EchoCombat::SmokeRadiusCm;
	Cloud.SightRangeCm = EchoCombat::SmokeSightRangeCm;
	Cloud.RemainingSeconds = FMath::Max(0.0f, DurationSeconds);
	ActiveSmokeClouds.Add(Cloud);
	return true;
}

bool AEchoEncounterDirector::IsLocationInSmoke(FVector Location) const
{
	for (const FEchoSmokeCloud& Cloud : ActiveSmokeClouds)
	{
		if (FVector::Dist2D(Cloud.Location, Location) <= Cloud.RadiusCm)
		{
			return true;
		}
	}
	return false;
}

float AEchoEncounterDirector::GetEffectiveSightRange(const FEchoEnemyState& Enemy) const
{
	const float Range = FEchoDifficulty::GetEffectiveDetectionRange(
		Difficulty, CurrentSpec.DetectionRangeCm);
	// Smoke caps sight lines that start or end inside a cloud.
	// The player hiding in smoke, or an enemy standing in it,
	// can only be seen out to 800 cm. Hearing is untouched —
	// the noise checks use the plain difficulty range.
	if (IsLocationInSmoke(GetPlayerLocation()) || IsLocationInSmoke(Enemy.Location))
	{
		return FMath::Min(Range, EchoCombat::SmokeSightRangeCm);
	}
	return Range;
}

bool AEchoEncounterDirector::ApplyDamageToEnemy(APawn* Enemy, float Damage)
{
	const int32 Index = FindEnemyIndex(Enemy);
	if (Index == INDEX_NONE)
	{
		return false;
	}
	FEchoEnemyState& State = Enemies[Index];
	if (!State.bAlive)
	{
		return false;
	}
	State.Health = FMath::Max(0.0f, State.Health - Damage);
	if (State.Health <= 0.0f)
	{
		State.bAlive = false;
		if (State.SpawnedActor)
		{
			State.SpawnedActor->Destroy();
			State.SpawnedActor = nullptr;
		}
		CheckWaveCleared();
	}
	return true;
}

bool AEchoEncounterDirector::ApplyNonLethalToEnemy(APawn* Enemy)
{
	const int32 Index = FindEnemyIndex(Enemy);
	if (Index == INDEX_NONE)
	{
		return false;
	}
	FEchoEnemyState& State = Enemies[Index];
	if (!State.bAlive || State.bIncapacitated)
	{
		return false;
	}
	// ECHO-CODE-6: knocked out, not destroyed. The enemy stays in
	// the world — SetIncapacitated stops its patrol and its
	// movement, and the director's own loops already skip it
	// (bAlive is false, so detection, the tick, and the wave-clear
	// check all pass it over). Health is left as it was: the
	// enemy was not hurt, it was knocked out. A data-only enemy
	// (no spawned actor) is marked the same way — the state is
	// the record, and the actor is only its body.
	State.bAlive = false;
	State.bIncapacitated = true;
	State.Suspicion = 0.0f;
	State.AlertLevel = EEchoAlertLevel::Calm;
	if (AEchoEnemy* EnemyPawn = Cast<AEchoEnemy>(Enemy))
	{
		EnemyPawn->SetIncapacitated();
	}
	CheckWaveCleared();
	return true;
}

bool AEchoEncounterDirector::IsEnemyIncapacitated(APawn* Enemy) const
{
	const int32 Index = FindEnemyIndex(Enemy);
	return Index != INDEX_NONE && Enemies[Index].bIncapacitated;
}

bool AEchoEncounterDirector::HasEnemy(AActor* Actor) const
{
	if (!Actor)
	{
		return false;
	}
	for (const FEchoEnemyState& Enemy : Enemies)
	{
		if (Enemy.SpawnedActor == Actor)
		{
			return true;
		}
	}
	return false;
}

AEchoEncounterDirector* AEchoEncounterDirector::FindOwningDirector(UWorld* World, AActor* Actor)
{
	if (!World || !Actor)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoEncounterDirector> It(World); It; ++It)
	{
		if (It->HasEnemy(Actor))
		{
			return *It;
		}
	}
	return nullptr;
}

int32 AEchoEncounterDirector::GetEnemiesAlive() const
{
	int32 Count = 0;
	for (const FEchoEnemyState& Enemy : Enemies)
	{
		if (Enemy.bAlive)
		{
			++Count;
		}
	}
	return Count;
}

int32 AEchoEncounterDirector::GetTotalEnemyCount() const
{
	if (CurrentSpec.Kind == EEchoEncounterKind::Stealth)
	{
		// Stealth encounters have empty waves and spawn one patrolling
		// agent — the fiction's single agent.
		return CurrentSpec.CoverPoints.Num() > 0 ? 1 : 0;
	}
	int32 Total = 0;
	for (int32 Count : GetWavesForDifficulty())
	{
		Total += Count;
	}
	return Total;
}

TArray<int32> AEchoEncounterDirector::GetWavesForDifficulty() const
{
	switch (Difficulty)
	{
	case EEchoDifficultyMode::Story:
		return CurrentSpec.StoryWaves;
	case EEchoDifficultyMode::Hard:
		return CurrentSpec.HardWaves;
	case EEchoDifficultyMode::Normal:
	default:
		return CurrentSpec.NormalWaves;
	}
}

float AEchoEncounterDirector::GetEnemyHealth(APawn* Enemy) const
{
	const int32 Index = FindEnemyIndex(Enemy);
	return Index != INDEX_NONE ? Enemies[Index].Health : -1.0f;
}

float AEchoEncounterDirector::GetEnemySuspicion(APawn* Enemy) const
{
	const int32 Index = FindEnemyIndex(Enemy);
	return Index != INDEX_NONE ? Enemies[Index].Suspicion : -1.0f;
}

EEchoAlertLevel AEchoEncounterDirector::GetEnemyAlertLevel(APawn* Enemy) const
{
	const int32 Index = FindEnemyIndex(Enemy);
	return Index != INDEX_NONE ? Enemies[Index].AlertLevel : EEchoAlertLevel::Calm;
}

FVector AEchoEncounterDirector::GetEnemyLastStimulusLocation(APawn* Enemy) const
{
	const int32 Index = FindEnemyIndex(Enemy);
	return Index != INDEX_NONE ? Enemies[Index].LastStimulusLocation : FVector::ZeroVector;
}

AEchoSetPieceDirector* AEchoEncounterDirector::FindSetPieceDirector() const
{
	UWorld* World = GetWorld();
	if (!World)
	{
		return nullptr;
	}
	for (TActorIterator<AEchoSetPieceDirector> It(World); It; ++It)
	{
		return *It;
	}
	return nullptr;
}

void AEchoEncounterDirector::ResolvePlayer()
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

void AEchoEncounterDirector::SpawnWave(int32 WaveIndex)
{
	// Enemy count for this wave: stealth spawns one patrolling agent
	// (waves are empty by design); firefights spawn the wave's count.
	int32 Count = 0;
	if (CurrentSpec.Kind == EEchoEncounterKind::Stealth)
	{
		Count = CurrentSpec.CoverPoints.Num() > 0 ? 1 : 0;
	}
	else
	{
		const TArray<int32> Waves = GetWavesForDifficulty();
		if (!Waves.IsValidIndex(WaveIndex))
		{
			return;
		}
		Count = Waves[WaveIndex];
	}
	if (Count <= 0)
	{
		return;
	}

	const TArray<FEchoCoverPoint>* Cover =
		FEchoEncounterData::FindCoverPoints(CurrentSpec.MapName);
	const float Health = FEchoDifficulty::GetEffectiveEnemyHealth(Difficulty);
	const FVector PlayerLocation = GetPlayerLocation();

	for (int32 i = 0; i < Count; ++i)
	{
		FEchoEnemyState Enemy;
		Enemy.WaveIndex = WaveIndex;
		Enemy.Health = Health;
		Enemy.bAlive = true;

		// Cover points cycle: two points and three enemies means the
		// third takes the first point again.
		const FEchoCoverPoint* Point = nullptr;
		if (Cover && Cover->Num() > 0 && CurrentSpec.CoverPoints.Num() > 0)
		{
			const FName Label = CurrentSpec.CoverPoints[i % CurrentSpec.CoverPoints.Num()];
			for (const FEchoCoverPoint& Candidate : *Cover)
			{
				if (Candidate.Label == Label)
				{
					Point = &Candidate;
					break;
				}
			}
		}

		if (Point)
		{
			// The Python cover centre is the object's centre height
			// (z = 120), not the ground: spawn at the XY with the
			// capsule half-height so the feet are on the floor.
			Enemy.Location = FVector(Point->Location.X, Point->Location.Y,
				EchoCombat::ApproxCapsuleHalfHeight);
			Enemy.CoverPointLabel = Point->Label;
			Enemy.bPositionKnown = true;
		}
		else
		{
			// The 10 oldest encounters have no cover data: the enemy
			// has no known position and cannot see the player until
			// the level design places it. That placement is a level
			// step, not a code ticket — the enemy pawn class now
			// exists (code sprint 3), so a placed AEchoEnemy with a
			// patrol route works as soon as the level gives it one.
			Enemy.Location = FVector::ZeroVector;
			Enemy.bPositionKnown = false;
			UE_LOG(LogTemp, Warning,
				TEXT("AEchoEncounterDirector: encounter '%s' has no cover point for enemy %d — position unknown."),
				*EncounterId.ToString(), i);
		}

		// Face the player at spawn; a patrolling AEchoEnemy faces
		// along its route while it walks (code sprint 3).
		if (Enemy.bPositionKnown)
		{
			const FVector ToPlayer = PlayerLocation - Enemy.Location;
			Enemy.FacingYaw = FMath::RadiansToDegrees(FMath::Atan2(ToPlayer.Y, ToPlayer.X));
		}

		if (EnemyClass && Enemy.bPositionKnown)
		{
			FActorSpawnParameters Params;
			Params.SpawnCollisionHandlingOverride =
				ESpawnActorCollisionHandlingMethod::AdjustIfPossibleButDontSpawnIfColliding;
			APawn* Spawned = GetWorld()->SpawnActor<APawn>(EnemyClass, Enemy.Location,
				FRotator(0.0f, Enemy.FacingYaw, 0.0f), Params);
			Enemy.SpawnedActor = Spawned;
			if (Spawned)
			{
				Enemy.Location = Spawned->GetActorLocation();
			}
		}
		// EnemyClass unset = data-only tracking: the enemy is recorded
		// at its cover point and detection still runs from there.

		const int32 AddedIndex = Enemies.Add(Enemy);
		// A spawned AEchoEnemy gets its encounter wiring now that it
		// is in the Enemies array: health, detection values, and
		// the patrol route (when PatrolRouteId is set). A pawn of
		// another class keeps the sprint-2 behaviour — it stands
		// at its cover point and the director tracks it as data.
		if (Enemy.SpawnedActor)
		{
			if (AEchoEnemy* EnemyPawn = Cast<AEchoEnemy>(Enemy.SpawnedActor))
			{
				EnemyPawn->SetupForEncounter(this, AddedIndex);
			}
		}
	}
}

void AEchoEncounterDirector::UpdateEnemyDetection(int32 Index, float DeltaTime)
{
	FEchoEnemyState& Enemy = Enemies[Index];
	const bool bSeen = CanEnemySeePlayer(Enemy);
	const float Rate = FEchoDifficulty::GetEffectiveSuspicionRate(Difficulty);

	if (bSeen)
	{
		Enemy.Suspicion = FMath::Min(100.0f, Enemy.Suspicion + Rate * DeltaTime);
		Enemy.SeenTotal += DeltaTime;
		// The AI controller investigates here when suspicion
		// crosses 30: the last place the player was seen.
		Enemy.LastStimulusLocation = GetPlayerLocation();
		if (UWorld* World = GetWorld())
		{
			Enemy.LastStimulusTime = World->GetTimeSeconds();
		}
	}
	else
	{
		Enemy.Suspicion = FMath::Max(0.0f, Enemy.Suspicion - EchoCombat::SuspicionDecay * DeltaTime);
	}

	EEchoAlertLevel NewLevel = EEchoAlertLevel::Calm;
	if (Enemy.Suspicion >= 100.0f)
	{
		NewLevel = EEchoAlertLevel::Hunting;
	}
	else if (Enemy.Suspicion >= 60.0f)
	{
		NewLevel = EEchoAlertLevel::Alerted;
	}
	else if (Enemy.Suspicion >= 30.0f)
	{
		NewLevel = EEchoAlertLevel::Suspicious;
	}

	if (NewLevel != Enemy.AlertLevel)
	{
		Enemy.AlertLevel = NewLevel;
		OnEnemyAlertChanged.Broadcast(Index, NewLevel);
		// Turn toward the player once suspicious or worse.
		if (NewLevel != EEchoAlertLevel::Calm && Enemy.bPositionKnown)
		{
			const FVector ToPlayer = GetPlayerLocation() - Enemy.Location;
			Enemy.FacingYaw = FMath::RadiansToDegrees(FMath::Atan2(ToPlayer.Y, ToPlayer.X));
		}
	}

	if (NewLevel == EEchoAlertLevel::Hunting)
	{
		TriggerFailState();
	}
}

bool AEchoEncounterDirector::CanEnemySeePlayer(const FEchoEnemyState& Enemy) const
{
	// Mirrors combat.py can_see: in cover or line of sight blocked
	// means not seen; then range, then cone. The trace IS the line
	// of sight here (the Python takes los_blocked from the director).
	if (!Enemy.bAlive || !Enemy.bPositionKnown || !PlayerCharacter)
	{
		return false;
	}
	if (IsPlayerInCover())
	{
		return false;
	}

	const FVector PlayerLocation = GetPlayerLocation();
	// Smoke caps the sight range (code sprint 8): a sight line
	// starting or ending inside a cloud only reaches 800 cm.
	const float Range = GetEffectiveSightRange(Enemy);
	if (FVector::Dist(Enemy.Location, PlayerLocation) > Range)
	{
		return false;
	}

	const FVector ToPlayer = (PlayerLocation - Enemy.Location).GetSafeNormal2D();
	const FVector Facing = FVector(FMath::Cos(FMath::DegreesToRadians(Enemy.FacingYaw)),
		FMath::Sin(FMath::DegreesToRadians(Enemy.FacingYaw)), 0.0f);
	const float AngleDeg = FMath::RadiansToDegrees(FMath::Acos(
		FMath::Clamp(FVector::DotProduct(Facing, ToPlayer), -1.0f, 1.0f)));
	if (AngleDeg > CurrentSpec.DetectionConeDeg)
	{
		return false;
	}

	// Line trace from the enemy's eye to the player. A blocking hit
	// closer than the player means a wall or a desk is between them.
	UWorld* World = GetWorld();
	if (!World)
	{
		return true;
	}
	const FVector Eye = GetEnemyEyeLocation(Enemy);
	FHitResult Hit;
	FCollisionQueryParams QueryParams;
	QueryParams.AddIgnoredActor(this);
	if (Enemy.SpawnedActor)
	{
		QueryParams.AddIgnoredActor(Enemy.SpawnedActor);
	}
	QueryParams.AddIgnoredActor(PlayerCharacter);
	if (World->LineTraceSingleByChannel(Hit, Eye, PlayerLocation, ECC_Visibility, QueryParams))
	{
		const float DistanceToPlayer = FVector::Dist(Eye, PlayerLocation);
		if (Hit.Distance < DistanceToPlayer)
		{
			return false;
		}
	}
	return true;
}

bool AEchoEncounterDirector::IsPlayerInCover() const
{
	// combat.py in_cover: within 150 cm of a cover point on this map.
	const TArray<FEchoCoverPoint>* Cover =
		FEchoEncounterData::FindCoverPoints(CurrentSpec.MapName);
	if (!Cover)
	{
		return false;
	}
	const FVector PlayerLocation = GetPlayerLocation();
	for (const FEchoCoverPoint& Point : *Cover)
	{
		if (FVector::Dist2D(Point.Location, PlayerLocation) <= 150.0f)
		{
			return true;
		}
	}
	return false;
}

void AEchoEncounterDirector::ApplyNoiseToEnemy(int32 Index, float Amount, FVector NoiseLocation)
{
	// combat.py Detection.noise: suspicion += amount, then step(0, False)
	// — the level is recomputed from the thresholds, exactly as in
	// UpdateEnemyDetection (a noise event never lowers the level).
	FEchoEnemyState& Enemy = Enemies[Index];
	Enemy.Suspicion = FMath::Min(100.0f, Enemy.Suspicion + Amount);
	if (!NoiseLocation.IsZero())
	{
		// The AI controller investigates here when suspicion
		// crosses 30: where the noise came from.
		Enemy.LastStimulusLocation = NoiseLocation;
		if (UWorld* World = GetWorld())
		{
			Enemy.LastStimulusTime = World->GetTimeSeconds();
		}
	}
	EEchoAlertLevel NewLevel = EEchoAlertLevel::Calm;
	if (Enemy.Suspicion >= 100.0f)
	{
		NewLevel = EEchoAlertLevel::Hunting;
	}
	else if (Enemy.Suspicion >= 60.0f)
	{
		NewLevel = EEchoAlertLevel::Alerted;
	}
	else if (Enemy.Suspicion >= 30.0f)
	{
		NewLevel = EEchoAlertLevel::Suspicious;
	}
	// step(0, False) never lowers the level: suspicion only decays on
	// a real tick with dt > 0, so a noise event can only raise it.
	if (static_cast<int32>(NewLevel) < static_cast<int32>(Enemy.AlertLevel))
	{
		NewLevel = Enemy.AlertLevel;
	}
	if (NewLevel != Enemy.AlertLevel)
	{
		Enemy.AlertLevel = NewLevel;
		OnEnemyAlertChanged.Broadcast(Index, NewLevel);
	}
	if (NewLevel == EEchoAlertLevel::Hunting)
	{
		TriggerFailState();
	}
}

void AEchoEncounterDirector::TriggerFailState()
{
	if (EncounterState != EEchoEncounterState::Active)
	{
		return;
	}
	// Being seen resets the beat, never a death. This class does NOT
	// move the player: the fail-state listener (ECHO-CODE-7,
	// UEchoFailStateListener, owned by the game mode) listens to
	// OnEncounterFailed and replays the checkpoint beat.
	EncounterState = EEchoEncounterState::Failed;
	UE_LOG(LogTemp, Log,
		TEXT("AEchoEncounterDirector: encounter '%s' failed — seen. Reset to checkpoint '%s'."),
		*EncounterId.ToString(), *CurrentSpec.CheckpointBeat.ToString());
	OnEncounterFailed.Broadcast(EncounterId, CurrentSpec.CheckpointBeat);
}

void AEchoEncounterDirector::CheckWaveCleared()
{
	if (EncounterState != EEchoEncounterState::Active)
	{
		return;
	}
	for (const FEchoEnemyState& Enemy : Enemies)
	{
		if (Enemy.WaveIndex == ActiveWave && Enemy.bAlive)
		{
			return;
		}
	}
	const TArray<int32> Waves = GetWavesForDifficulty();
	const int32 ClearedWave = ActiveWave;
	if (CurrentSpec.Kind == EEchoEncounterKind::Stealth)
	{
		// One agent, one wave: clearing it clears the encounter.
		EncounterState = EEchoEncounterState::Cleared;
		OnEncounterCleared.Broadcast(EncounterId);
		ReportBeatCompleted(CurrentSpec.CheckpointBeat);
		return;
	}
	if (ActiveWave + 1 < Waves.Num())
	{
		++ActiveWave;
		SpawnWave(ActiveWave);
		OnWaveCleared.Broadcast(EncounterId, ClearedWave);
	}
	else
	{
		EncounterState = EEchoEncounterState::Cleared;
		OnEncounterCleared.Broadcast(EncounterId);
		ReportBeatCompleted(CurrentSpec.CheckpointBeat);
	}
}

FVector AEchoEncounterDirector::GetEnemyEyeLocation(const FEchoEnemyState& Enemy) const
{
	FVector Base = Enemy.Location;
	if (Enemy.SpawnedActor)
	{
		Base = Enemy.SpawnedActor->GetActorLocation();
	}
	// Eye height above the feet.
	return Base + FVector(0.0f, 0.0f, 150.0f);
}

FVector AEchoEncounterDirector::GetPlayerLocation() const
{
	if (PlayerCharacter)
	{
		return PlayerCharacter->GetActorLocation();
	}
	return FVector::ZeroVector;
}

int32 AEchoEncounterDirector::FindEnemyIndex(APawn* Enemy) const
{
	if (!Enemy)
	{
		return INDEX_NONE;
	}
	for (int32 i = 0; i < Enemies.Num(); ++i)
	{
		if (Enemies[i].SpawnedActor == Enemy)
		{
			return i;
		}
	}
	return INDEX_NONE;
}
