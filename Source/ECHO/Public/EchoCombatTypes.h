// Shared combat types for ECHO (Unreal 5.8).
//
// This header is the C++ mirror of the Python directors' shared combat
// data:
//   - combat.py       : detection constants, ALERT_LEVELS, ENEMY_HEALTH,
//                       COVER_POINTS shape, SHOOTERS profiles
//   - difficulty.py   : MODES, DIFFICULTY_MODES multipliers, the ammo
//                       floor, ENCOUNTER_BALANCE / WEAPON_BALANCE notes
//   - weapons.py      : WEAPONS registry (kind / damage / range / ammo)
//   - combat_fairness.py: FAIRNESS entries (cue / warning / escape)
//
// Rule for this file: it may only restate what the Python directors
// already say. If the design changes a weapon, a multiplier, or a
// detection constant, change the Python first, then mirror it here,
// then re-run Content/Python/echo_kit/cpp_validate.py.
//
// What is deliberately NOT in here: fire rates. The Python directors
// have no swing/fire rate per weapon, so AEchoWeapon carries a
// per-kind default (melee 0.6 s, firearm 0.25 s, tool 1.0 s) as an
// editable property — a design value, not a mirror. It is flagged
// in Docs/cpp-combat.md.

#pragma once

#include "CoreMinimal.h"
#include "EchoCombatTypes.generated.h"

// Detection + combat constants (combat.py, verbatim).
namespace EchoCombat
{
	// Suspicion gained per second while seen (Trial 1, settings T1_*).
	constexpr float SuspicionRate = 45.0f;
	// Suspicion lost per second while hidden.
	constexpr float SuspicionDecay = 6.0f;
	// Alert lost per second while calm.
	constexpr float AlertDecay = 6.0f;
	// Noise magnitudes: stepping on glass, Charlie tripping, a shot.
	constexpr float NoiseGlass = 40.0f;
	constexpr float NoiseTrip = 25.0f;
	constexpr float NoiseGunshot = 100.0f;
	// A guard's sight range in the open, in cm.
	constexpr float DetectionRange = 2000.0f;
	// Half-angle of a guard's sight cone, in degrees.
	constexpr float DetectionHalfAngle = 55.0f;
	// Base enemy health (difficulty.py scales it per mode).
	constexpr float EnemyHealth = 100.0f;
	// Alert run speed, in cm/s (settings.py T1_RUN_SPEED — the
	// template default, restored outside the blend-in zone). The
	// enemy runs at this speed when chasing the player; the patrol
	// walk speed comes from the route data, not from here.
	constexpr float AlertRunSpeed = 500.0f;
	// Fairness floor (combat_fairness.py): a warning under 2.0 s means
	// the player is seen before they can react, which is never fair.
	// At 45 %/s a player standing in the open is fully seen in ~2.2 s.
	constexpr float MinFairWarningSeconds = 2.0f;
	// Approximate capsule half-height used only when spawning a
	// director enemy whose pawn class is not set yet — the real value
	// comes from the enemy pawn class (AEchoEnemy, code sprint 3)
	// when EnemyClass is set.
	constexpr float ApproxCapsuleHalfHeight = 88.0f;

	// --- Tool effects (weapons.py, verbatim unless flagged) ----------
	// Smoke: popping a canister drops every sight line in the room
	// to 800 cm (weapons.py smoke_canister note). The radius the
	// cloud covers is the tool's own range, also 800 cm.
	constexpr float SmokeSightRangeCm = 800.0f;
	constexpr float SmokeRadiusCm = 800.0f;
	// How long one smoke cloud lasts. DESIGN VALUE — the Python
	// directors give no duration; the fiction is "for the
	// crossing", so 20 s covers a crossing with margin and then
	// clears. Flagged in Docs/cpp-tools-companions.md.
	constexpr float SmokeDurationSeconds = 20.0f;
	// Flare: firing one pulls a patrol toward the light
	// (weapons.py flare_gun note). The flare lands as far as the
	// tool's range, 1500 cm, and pulls enemies inside that range.
	constexpr float FlareRangeCm = 1500.0f;
	// How long one flare burns. DESIGN VALUE — the Python
	// directors give no duration; the fiction is "for one
	// crossing" (weapons.py flare_gun note), so 30 s covers a
	// crossing with margin and then the light goes out. The
	// flare visual (UEchoToolEffects, code sprint 14) decays
	// its light over this time. Flagged in
	// Docs/cpp-visuals-gameinstance.md.
	constexpr float FlareDurationSeconds = 30.0f;
	// A flare raises an enemy's suspicion to at least the
	// Suspicious threshold (30), so the AI controller walks to
	// the light to investigate. It never lowers suspicion.
	constexpr float FlareSuspicionFloor = 30.0f;
	// Binoculars: read a patrol route from 30 m out (weapons.py
	// binoculars note — range 3000 cm).
	constexpr float BinocularRangeCm = 3000.0f;
	// Lockpick: a locked door is a 3 s hold instead of a dead end
	// (weapons.py lockpick_set note).
	constexpr float LockpickSeconds = 3.0f;

	// --- Companion behaviours (patrols.py, verbatim) ------------------
	// Trial 1 companions walking to a beat mark.
	constexpr float CompanionFollowSpeed = 220.0f;
	// The medic follows the player; faster than walk, slower than run.
	constexpr float CompanionEscortSpeed = 180.0f;
	// The courier walks his route; the player walks at 165, so they
	// can keep up.
	constexpr float CompanionCourierSpeed = 120.0f;
	// Follow stops this far from the leader (FOLLOW_STOP_DIST).
	constexpr float CompanionFollowStopDistance = 300.0f;
	// Escort stops this close to the player (Escort default).
	constexpr float CompanionEscortStopDistance = 250.0f;
	// Further than this, the escort stops and waits (ESCORT_MAX_DIST).
	constexpr float CompanionEscortMaxDistance = 1200.0f;
	// Further than this behind, the courier waits at the next
	// waypoint (COURIER_WAIT_DIST).
	constexpr float CompanionCourierWaitDistance = 1500.0f;
}

// Difficulty modes (difficulty.py MODES). "standard" is an alias for
// Normal in the Python and is not a mode here.
UENUM(BlueprintType)
enum class EEchoDifficultyMode : uint8
{
	Story UMETA(DisplayName = "Story"),
	Normal UMETA(DisplayName = "Normal"),
	Hard UMETA(DisplayName = "Hard")
};

// Weapon kinds (weapons.py WEAPON_KINDS).
UENUM(BlueprintType)
enum class EEchoWeaponKind : uint8
{
	Firearm UMETA(DisplayName = "Firearm"),
	Melee UMETA(DisplayName = "Melee"),
	Tool UMETA(DisplayName = "Tool")
};

// Patrol route modes (patrols.py Patrol: "loop" | "pingpong" | "once").
// Loop wraps to the first waypoint; pingpong reverses direction at
// the ends; once stops at the last waypoint. The generated patrol
// table only contains loop and pingpong routes (the Python PATROLS
// table has no "once" route — the courier's once-route lives in
// CourierWalk), but the component supports all three.
UENUM(BlueprintType)
enum class EEchoPatrolMode : uint8
{
	Loop UMETA(DisplayName = "Loop"),
	PingPong UMETA(DisplayName = "Ping-pong"),
	Once UMETA(DisplayName = "Once")
};

// Companion modes (patrols.py: Follow / Escort / CourierWalk).
// Follow walks toward a moving leader and stops inside stop_dist
// (Trial 1 companions Tyler/John walking to their beat marks).
// Escort follows the player and waits when the player gets too
// far away (the medic). Courier walks a route in order and waits
// at the next waypoint when the player falls too far behind (the
// courier's bodega -> yard -> service door run).
UENUM(BlueprintType)
enum class EEchoCompanionMode : uint8
{
	Follow UMETA(DisplayName = "Follow"),
	Escort UMETA(DisplayName = "Escort"),
	Courier UMETA(DisplayName = "Courier")
};

// Companion runtime status, read by the HUD and the quest
// director. Waiting means the companion stopped for the player
// (escort past max_dist, courier past wait_dist); WithYou means
// the escort is close beside the player; Finished means a courier
// reached the last waypoint of its route.
UENUM(BlueprintType)
enum class EEchoCompanionStatus : uint8
{
	Idle UMETA(DisplayName = "Idle"),
	Following UMETA(DisplayName = "Following"),
	Waiting UMETA(DisplayName = "Waiting"),
	WithYou UMETA(DisplayName = "With you"),
	Finished UMETA(DisplayName = "Finished")
};

// Encounter kinds (the "kind" field of every ENCOUNTERS entry).
UENUM(BlueprintType)
enum class EEchoEncounterKind : uint8
{
	Stealth UMETA(DisplayName = "Stealth"),
	StealthToFirefight UMETA(DisplayName = "Stealth to Firefight"),
	Firefight UMETA(DisplayName = "Firefight"),
	Spider UMETA(DisplayName = "Spider"),
	Elevator UMETA(DisplayName = "Elevator")
};

// Encounter state, as driven by AEchoEncounterDirector.
UENUM(BlueprintType)
enum class EEchoEncounterState : uint8
{
	Inactive UMETA(DisplayName = "Inactive"),
	Active UMETA(DisplayName = "Active"),
	Failed UMETA(DisplayName = "Failed"),
	Cleared UMETA(DisplayName = "Cleared")
};

// Alert levels (combat.py ALERT_LEVELS).
UENUM(BlueprintType)
enum class EEchoAlertLevel : uint8
{
	Calm UMETA(DisplayName = "Calm"),
	Suspicious UMETA(DisplayName = "Suspicious"),
	Alerted UMETA(DisplayName = "Alerted"),
	Hunting UMETA(DisplayName = "Hunting")
};

// One weapon (weapons.py WEAPONS). MagazineSize -1 means infinite
// (melee and some tools never run out).
USTRUCT(BlueprintType)
struct FEchoWeaponData
{
	GENERATED_BODY()

	// Registry id, e.g. "josh_pistol".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName WeaponId;

	// Display label, e.g. "Josh's pistol".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FString Label;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	EEchoWeaponKind Kind = EEchoWeaponKind::Tool;

	// Damage per hit. Tools deal 0 — they cannot kill.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	float Damage = 0.0f;

	// Effective range in cm (melee <= 300).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	float RangeCm = 0.0f;

	// Rounds per magazine, -1 = infinite.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	int32 MagazineSize = -1;

	// combat.py SHOOTERS key, or NAME_None for a tool nobody aims.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName ShooterProfile;

	// Beat where the player gets this weapon, e.g. "J08.1".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName UnlockBeat;

	// True when the weapon can be used non-lethally (a takedown
	// instead of a kill). Firearms never support it; melee and tools
	// do. A tool still deals 0 damage — non-lethal for a tool means
	// distraction / light, never a kill.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	bool bSupportsNonLethal = true;
};

// One cover point (combat.py COVER_POINTS: label, centre, kind).
USTRUCT(BlueprintType)
struct FEchoCoverPoint
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName Label;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FVector Location = FVector::ZeroVector;

	// True for "high" cover (stand), false for "low" (crouch).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	bool bHigh = false;
};

// One fairness entry (combat_fairness.py FAIRNESS). WarningSeconds is
// a DESIGN-TIME value, not a measured one — no encounter has been
// played in Unreal yet. The QA cases (CF7-01, CD7 family) verify
// them in PIE.
USTRUCT(BlueprintType)
struct FEchoEncounterFairness
{
	GENERATED_BODY()

	// What the player can see before the fight starts.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FString VisibleCue;

	// Seconds of warning. Never under EchoCombat::MinFairWarningSeconds.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	float WarningSeconds = 4.0f;

	// Where to run.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FString EscapeRoute;
};

// One encounter spec (the ENCOUNTERS tables, generated — see
// Kit/tools/gen_encounter_data.py). Waves are enemy counts per wave;
// stealth encounters have empty waves and spawn one patrolling agent
// instead (see AEchoEncounterDirector).
USTRUCT(BlueprintType)
struct FEchoEncounterSpec
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName EncounterId;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName BeatId;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName MapName;

	// Chapter id, or a timeline state (S0/S2/S3/S4) for hub quests,
	// which have no chapter.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName Chapter;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	EEchoEncounterKind Kind = EEchoEncounterKind::Stealth;

	// combat.py SHOOTERS key, or NAME_None when nobody shoots.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName ShooterProfile;

	// weapons.py id, or NAME_None for a stealth overlay with no weapon.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName WeaponId;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TArray<int32> StoryWaves;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TArray<int32> NormalWaves;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TArray<int32> HardWaves;

	// Cover point labels on the encounter's map.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TArray<FName> CoverPoints;

	// Per-encounter detection, or the combat.py globals (2000 cm /
	// 55 deg) for the 10 oldest encounters, which predate this data.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	float DetectionRangeCm = EchoCombat::DetectionRange;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	float DetectionConeDeg = EchoCombat::DetectionHalfAngle;

	// Beat the encounter resets to when the player is seen, or
	// NAME_None for the 10 oldest encounters (no checkpoint data).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FName CheckpointBeat;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	FEchoEncounterFairness Fairness;
};

// Per-mode multipliers (difficulty.py DIFFICULTY_MODES).
struct FEchoDifficultyMultipliers
{
	float EnemyHealth = 1.0f;
	float EnemyDamage = 1.0f;
	float DetectionRange = 1.0f;
	float DetectionRate = 1.0f;
	float Ammo = 1.0f;
	float TimedSeconds = 1.0f;
};

// Static helpers mirroring difficulty.py exactly. EffectiveAmmo
// keeps the Python floor: at least 1 round on Hard, and -1
// (infinite) stays infinite. Enemy health/damage use round(), as
// the Python does.
struct FEchoDifficulty
{
	static FEchoDifficultyMultipliers GetMultipliers(EEchoDifficultyMode Mode);
	static int32 GetEffectiveAmmo(EEchoDifficultyMode Mode, int32 BaseAmmo);
	static float GetEffectiveEnemyHealth(EEchoDifficultyMode Mode, float BaseHealth = EchoCombat::EnemyHealth);
	static float GetEffectiveDetectionRange(EEchoDifficultyMode Mode, float BaseRange = EchoCombat::DetectionRange);
	static float GetEffectiveSuspicionRate(EEchoDifficultyMode Mode, float BaseRate = EchoCombat::SuspicionRate);
};
