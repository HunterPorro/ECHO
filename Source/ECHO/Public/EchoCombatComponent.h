// Combat component for ECHO (Unreal 5.8).
//
// Attached to the character: attack input, weapon equip / unequip,
// hit detection, damage application, and the non-lethal takedown
// path. The game is story-first, not a shooter — this component
// exists to make the fights the directors already describe
// playable, not to turn the game into one.
//
// What this class owns:
//   - equip / unequip: spawns an AEchoWeapon from the registry and
//     attaches it to the character's "hand_r" socket (falls back to
//     the mesh root when the socket does not exist — the template
//     mannequin has it, a custom mesh may not).
//   - attack: rate-limited by the weapon's FireIntervalSeconds.
//     Melee is a sphere sweep in front of the character (radius =
//     the weapon's range); ranged is a line trace from the camera
//     along its forward vector, out to the weapon's range. A shot
//     reports noise 100 to the active encounter director (a shot is
//     heard by everyone in the room — combat.py NOISE_GUNSHOT).
//   - damage: when the hit actor is an enemy of an active encounter
//     director, the damage goes through the director (so waves
//     advance and the fail state stays consistent); otherwise it
//     goes through UGameplayStatics::ApplyDamage.
//   - non-lethal takedowns: when non-lethal mode is on and the
//     weapon supports it (melee and tools — never firearms), a melee
//     hit within range calls the takedown path instead of dealing
//     damage. The takedown knocks the enemy out (ECHO-CODE-6):
//     it stays in the world, stops patrolling and detecting, and
//     counts as cleared for its wave — never a death.
//   - tools: using a tool consumes one charge and broadcasts
//     OnToolUsed, then applies the tool's fiction effect through
//     the encounter director (code sprint 8, ECHO-CODE-5): a flare
//     pulls a patrol toward the light, smoke drops sight lines to
//     800 cm, the flashlight reveals patrol routes to the HUD,
//     binoculars spot the nearest patrol route, and the lockpick
//     opens a locked door after a 3 s hold. See
//     Docs/cpp-tools-companions.md. A tool still deals 0 damage.
//
// What it deliberately does NOT own: the firing animation, muzzle /
// tracer / impact effects, and sound (laptop steps); enemy AI
// movement and patrols (code sprint 3 — AEchoEnemy /
// AEchoEnemyAIController / UEchoPatrolComponent); the player health
// system (there is none yet — the encounter fail state is a reset,
// never a death).

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoCombatTypes.h"
#include "EchoCombatComponent.generated.h"

class AEchoWeapon;
class AEchoEncounterDirector;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnWeaponEquipped, FName, WeaponId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnWeaponFired, FName, WeaponId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnToolUsed, FName, WeaponId);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnNonLethalTakedown, AActor*, Target);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnFlashlightToggled, bool, bOn);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnRouteSpotted, FName, RouteId, FVector, EnemyLocation);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnLockpickComplete, AActor*, Target);

// A running lockpick hold was cancelled before its 3 s finished.
// Reason is one of "moved" (the player moved further than
// LockpickCancelDistanceCm from where the hold started), "mantle"
// (the player vaulted), "unfocused" (the target stopped being the
// interaction focus), or "cancelled" (CancelLockpick called
// directly). The HUD reads this to show the cancelled state; the
// quest / interaction director never opens the door on a cancel.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(FOnLockpickCancelled, FName, Reason, AActor*, Target);

UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
class ECHO_API UEchoCombatComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	UEchoCombatComponent();

	// -- Setup ---------------------------------------------------------------
	// Weapon actor class to spawn. Defaults to AEchoWeapon.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	TSubclassOf<AEchoWeapon> WeaponClass;

	// Difficulty the ammo scaling uses (Story x2, Hard x0.75 floored
	// at 1). Set by the game mode / director; defaults to Normal.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	EEchoDifficultyMode DifficultyMode = EEchoDifficultyMode::Normal;

	// Non-lethal preference: applied to the weapon on equip. Refused
	// for firearms (SetNonLethalMode returns false there).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	bool bNonLethalMode = false;

	// -- Live state ------------------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<AEchoWeapon> EquippedWeapon = nullptr;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bAttackOnCooldown = false;

	// Flashlight state (code sprint 8): true while the beam is on.
	// The light itself is a HUD / Blueprint effect — the flag is
	// the hook it reads to reveal patrol routes.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bFlashlightOn = false;

	// True while a lockpick channel is running (3 s hold).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bLockpicking = false;

	// How far the player may move from where the lockpick hold
	// started before the hold cancels (code sprint 15,
	// ECHO-CODE-15). A design value — the Python directors do
	// not define one: 25 cm is a shuffle, not a step, so any
	// real movement cancels while a breath or a camera turn
	// does not.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Combat")
	float LockpickCancelDistanceCm = 25.0f;

	// -- Events ------------------------------------------------------------------
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnWeaponEquipped OnWeaponEquipped;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnWeaponFired OnWeaponFired;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnToolUsed OnToolUsed;

	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnNonLethalTakedown OnNonLethalTakedown;

	// The flashlight was switched on or off (the beam reveals
	// patrol routes to the HUD while it is on).
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnFlashlightToggled OnFlashlightToggled;

	// Binoculars read a patrol route from 30 m out: the route id
	// of the nearest patrolling enemy's encounter, and where that
	// enemy is. NAME_None / ZeroVector when no patrol is in range.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnRouteSpotted OnRouteSpotted;

	// A 3 s lockpick hold finished on a locked door. The quest /
	// interaction director listens to this and opens the door —
	// this component never opens anything itself.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnLockpickComplete OnLockpickComplete;

	// A running lockpick hold was cancelled (moved / mantle /
	// unfocused / cancelled — see the delegate). The HUD reads
	// this to show the cancelled state.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Combat")
	FOnLockpickCancelled OnLockpickCancelled;

	// -- Equip ---------------------------------------------------------------------
	// Spawn and attach a weapon from the registry. Returns false for
	// an unknown weapon id. Replaces the currently equipped weapon.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool EquipWeapon(FName WeaponId);

	// Destroy the equipped weapon, if any.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void UnequipWeapon();

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	FName GetEquippedWeaponId() const;

	// -- Attack -----------------------------------------------------------------------
	// The attack input handler (bound by AEchoCharacter). Rate-limited
	// by the weapon's FireIntervalSeconds; does nothing with no
	// weapon equipped. Returns true when an attack was attempted.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool Attack();

	// Refill the equipped weapon to its effective magazine.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void Reload();

	// Enable / disable non-lethal mode. Returns false when the
	// equipped weapon does not support it (firearms), or when no
	// weapon is equipped yet (the preference is stored and applied
	// on equip).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool SetNonLethalMode(bool bEnabled);

	// True while the flashlight beam is on.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool IsFlashlightOn() const { return bFlashlightOn; }

	// Cancel a running lockpick channel (the player moved, or the
	// target stopped being focused). No-op when not lockpicking.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void CancelLockpick();

	// -- Noise ---------------------------------------------------------------------------
	// Report a noise event to the active encounter director, if any.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void ReportNoiseToDirector(float Amount);

protected:
	virtual void BeginPlay() override;
	virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction) override;

	// Melee: sphere sweep in front of the character. Ranged: line
	// trace from the camera. Both return the first pawn hit, if any.
	AActor* MeleeSweep() const;
	AActor* RangedTrace() const;

	// Apply damage (or a takedown) to one hit target.
	bool ApplyDamageToTarget(AActor* Target, float Damage, bool bNonLethal);

	// Non-lethal takedown on a target within melee range. Returns
	// false when there is no valid target or the weapon cannot do it.
	bool TryNonLethalTakedown(AActor* Target);

	// Use the equipped tool (consume one charge, broadcast, apply
	// the tool's effect through the encounter director).
	bool UseTool();

	// One tool's effect, dispatched from UseTool by registry id.
	// Each goes through the encounter director (or a HUD delegate)
	// — never around it. Returns false when the tool cannot act
	// (no flare target in range, no patrol in binocular range, no
	// locked door focused, or a lockpick already running).
	bool UseFlare();
	bool UseSmoke();
	bool UseFlashlight();
	bool UseBinoculars();
	bool UseLockpick();

	// The lockpick channel finished: broadcast the captured target.
	void CompleteLockpick();

	// Cancel a running lockpick with a reason the HUD can show
	// ("moved" / "mantle" / "unfocused" / "cancelled"). The
	// public CancelLockpick() is this with "cancelled".
	// No-op when not lockpicking.
	void CancelLockpickWithReason(FName Reason);

	// The active encounter director in this world, if any.
	AEchoEncounterDirector* FindActiveDirector() const;

	void ClearCooldown();

	FTimerHandle AttackCooldownHandle;

	// The lockpick channel's timer, and the door it will open.
	FTimerHandle LockpickTimerHandle;
	TObjectPtr<AActor> LockpickTarget = nullptr;

	// Where the player stood when the lockpick hold started:
	// moving further than LockpickCancelDistanceCm from here
	// cancels the hold (checked in TickComponent).
	FVector LockpickStartLocation = FVector::ZeroVector;
};
