// Weapon actor for ECHO (Unreal 5.8).
//
// One weapon: its data (from the weapons.py registry) plus its
// behaviour at runtime — fire / swing / use, ammo, reload, and the
// non-lethal mode. The weapon is an actor so the combat component
// can spawn it, attach it to the character's hand, and drop it.
//
// What this class owns:
//   - the 14-weapon registry (3 registry firearms + 11 new), with
//     the exact damage / range / ammo / unlock values from
//     weapons.py. A weapon never silently re-tunes a shooter
//     profile: Josh's pistol 34 / squad rifle 50 / Rivers' pistol
//     50 are the combat.py shooter profiles, unchanged.
//   - ammo: magazine size from the registry, scaled by difficulty
//     (Story x2, Hard x0.75 floored at 1, per difficulty.py).
//     MagazineSize -1 means infinite (melee and some tools).
//   - non-lethal mode: firearms never support it; melee and tools
//     do. A tool still deals 0 damage — non-lethal for a tool means
//     distraction / light, never a kill. The fireman's axe is the
//     clearest case: a tool that doubles as a weapon, made to open
//     doors, not to fight.
//   - fire rate: the Python directors have NO swing/fire rate per
//     weapon, so this class carries a per-kind default (melee 0.6 s,
//     firearm 0.25 s, tool 1.0 s) as an editable property. That is a
//     design value, not a mirror — flagged in Docs/cpp-combat.md.
//
// What it deliberately does NOT own: the mesh, the firing animation,
// the muzzle / tracer / impact effects, and the sound. The mesh is
// a UStaticMeshComponent assigned in the editor (null is fine — the
// weapon still functions, it is just invisible). Effects and audio
// are laptop steps. Enemy health / damage numbers are owned by
// AEchoEncounterDirector, not here.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoCombatTypes.h"
#include "EchoWeapon.generated.h"

class UStaticMeshComponent;

UCLASS()
class ECHO_API AEchoWeapon : public AActor
{
	GENERATED_BODY()

public:
	AEchoWeapon();

	// -- Registry (weapons.py, mirrored) --------------------------------
	// All 14 weapons, keyed by registry id. Unknown ids fail loudly:
	// FindWeaponData returns false and logs, instead of silently
	// handing out a default weapon.
	static const TMap<FName, FEchoWeaponData>& GetWeaponRegistry();
	static bool FindWeaponData(FName WeaponId, FEchoWeaponData& OutData);

	// -- Data -------------------------------------------------------------
	// The registry entry this actor was spawned from.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	FEchoWeaponData WeaponData;

	// Optional mesh, assigned in the editor. Null is fine.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<UStaticMeshComponent> WeaponMesh = nullptr;

	// Seconds between attacks. Set from the weapon kind by
	// InitializeFromData (melee 0.6, firearm 0.25, tool 1.0);
	// editable afterwards for tuning.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Combat")
	float FireIntervalSeconds = 0.25f;

	// -- Live state ---------------------------------------------------------
	// Rounds left in the current magazine. -1 = infinite.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	int32 CurrentAmmo = -1;

	// Non-lethal mode (takedown instead of a kill). Refused for
	// firearms — SetNonLethalMode logs a warning and stays lethal.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	bool bNonLethalMode = false;

	// -- Setup ---------------------------------------------------------------
	// Fill this actor from a registry entry (damage, range, ammo,
	// fire interval). Called by UEchoCombatComponent::EquipWeapon.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void InitializeFromData(const FEchoWeaponData& Data);

	// -- Behaviour -------------------------------------------------------------
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool IsMelee() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool IsTool() const;

	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool IsFirearm() const;

	// True when the weapon can be used right now: tools and melee
	// always (infinite or unused), firearms only with ammo left.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool CanFire() const;

	// Spend one round / one swing. Returns false when there is
	// nothing to spend (firearm with 0 ammo). Does NOT decide
	// whether the shot hits — hit detection lives in
	// UEchoCombatComponent.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool Fire();

	// Refill to the effective magazine for the given difficulty
	// (Story x2, Hard x0.75 floored at 1; infinite stays infinite).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void Reload(EEchoDifficultyMode Difficulty = EEchoDifficultyMode::Normal);

	// Effective magazine size on a difficulty (-1 = infinite).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	int32 GetEffectiveMagazine(EEchoDifficultyMode Difficulty) const;

	// Enable / disable non-lethal mode. Returns false and stays
	// lethal when the weapon does not support it (firearms).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	bool SetNonLethalMode(bool bEnabled);

	// True when this weapon can be used non-lethally at all.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Combat")
	bool SupportsNonLethal() const;

private:
	// The registry itself (built once, plain member assignment).
	static TMap<FName, FEchoWeaponData> BuildWeaponRegistry();
};
