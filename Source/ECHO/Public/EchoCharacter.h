// Player character for ECHO (Unreal 5.8).
//
// This replaces reliance on the stock Third Person template Blueprint
// (Content/ThirdPerson/Blueprints/BP_ThirdPersonCharacter) for
// movement. The template stays in the project as a fallback until
// this class is proven in PIE; the switch is a laptop step (see
// Docs/cpp-module.md) and is NOT made by this sprint.
//
// Movement, from the design doc (ch. 5): third-person, cover and
// stealth, crouch, sight cones, noise. What this class owns in
// sprint 1:
//   - walk / sprint with a stamina meter (sprint drains, regen when not)
//   - crouch (ACharacter's built-in crouch, slower speed while crouched)
//   - Enhanced Input bindings (move / look / sprint / crouch / interact
//     / mantle), with the input actions as editable properties so the
//     IA assets are made in the editor, not hard-coded here
//   - a camera boom + follow camera, so the character is usable
//     without the template Blueprint
//   - the interaction component (see EchoInteractionComponent)
//   - a mantle/vault DETECTION hook (TryMantle). The full mantle —
//     root-motion vault over the ledge — is a later sprint
//     TODO (ECHO-CODE-2); sprint 1 only answers "is there a
//     mantleable ledge in front of me".
//
// What it deliberately does NOT own yet: Timeline Sight
// (hold-breath input), noise propagation, cover/lean. Combat and
// weapons live in UEchoCombatComponent (code sprint 2) — this class
// owns the component and the attack input binding, not the combat
// logic itself.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "EchoCharacter.generated.h"

class UCameraComponent;
class USpringArmComponent;
class UInputAction;
class UInputMappingContext;
class UEchoCombatComponent;
class UEchoInteractionComponent;
struct FInputActionValue;

UCLASS()
class ECHO_API AEchoCharacter : public ACharacter
{
	GENERATED_BODY()

public:
	AEchoCharacter();

	virtual void Tick(float DeltaTime) override;
	virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;

	// -- Movement tuning (design values, editable per character) ------
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float WalkSpeed = 300.0f;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float SprintSpeed = 600.0f;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float CrouchSpeed = 150.0f;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float MaxStamina = 100.0f;

	// Stamina drained per second while sprinting and moving.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float StaminaDrainRate = 20.0f;

	// Stamina regained per second while not sprinting.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float StaminaRegenRate = 30.0f;

	// Highest ledge the mantle detection will call mantleable, in cm.
	// A standard desk is ~75 cm; a fence ~120 cm. Anything taller is
	// a wall, not a vault.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float MaxMantleHeight = 130.0f;

	// -- Live movement state ------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Movement")
	float CurrentStamina = 100.0f;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Movement")
	bool bIsSprinting = false;

	// -- Sprint ---------------------------------------------------------
	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	void StartSprint();

	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	void StopSprint();

	// Sprint needs stamina, forward motion, and to not be crouched.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Movement")
	bool CanSprint() const;

	// -- Crouch ---------------------------------------------------------
	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	void ToggleCrouch();

	// -- Mantle / vault ---------------------------------------------------
	// Detection only (see the header comment): returns true when a
	// mantleable ledge is directly in front of the character. It does
	// NOT move the character yet.
	// TODO (ECHO-CODE-2): full mantle — root-motion vault montage and
	// capsule move onto the ledge once the animation exists.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	bool TryMantle();

	// -- Interaction ------------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Interaction")
	TObjectPtr<UEchoInteractionComponent> InteractionComponent = nullptr;

	// -- Combat (code sprint 2) -------------------------------------------
	// The combat component owns weapons, hit detection, and damage.
	// This class owns the component and the attack input binding.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Combat")
	TObjectPtr<UEchoCombatComponent> CombatComponent = nullptr;

	// Weapon equipped on spawn, by registry id (weapons.py). Defaults
	// to none: the unlock system equips weapons at their unlock beats
	// (josh_pistol at J08.1), and a Blueprint child can set a
	// starting weapon here for a later chapter. Nothing here
	// hard-equips a weapon before its unlock beat.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Combat")
	FName StartingWeaponId;

	// Equip StartingWeaponId, if one is set. Called in BeginPlay; the
	// game mode / director calls EquipWeapon for unlock beats.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Combat")
	void EquipDefaultWeapon();

	// -- Camera -----------------------------------------------------------
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Camera")
	TObjectPtr<USpringArmComponent> CameraBoom = nullptr;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Camera")
	TObjectPtr<UCameraComponent> FollowCamera = nullptr;

	// -- Enhanced Input ---------------------------------------------------
	// Assign these in the editor (or a Blueprint child). They are
	// null-guarded everywhere: an unassigned action simply does
	// nothing instead of crashing.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputMappingContext> DefaultMappingContext = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> MoveAction = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> LookAction = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> SprintAction = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> CrouchAction = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> InteractAction = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> MantleAction = nullptr;

	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> AttackAction = nullptr;

protected:
	virtual void BeginPlay() override;

	// Enhanced Input handlers.
	void Move(const FInputActionValue& Value);
	void Look(const FInputActionValue& Value);
	void InteractPressed();
	void AttackPressed();

	// Input wrapper for the mantle: Enhanced Input bindings need a
	// void handler, and TryMantle() returns a bool, so the binding
	// goes here and the detection stays in TryMantle().
	void MantlePressed();

	// Sprint state + stamina bookkeeping, run every tick.
	void UpdateSprint(float DeltaTime);

	// True when the character is actually moving (any horizontal speed).
	bool IsMoving() const;

	bool bWantsSprint = false;
};
