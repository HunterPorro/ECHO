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
//   - a mantle/vault hook (TryMantle). The full mantle — a real
//     vault over the ledge — is done in code sprint 6
//     (ECHO-CODE-2): detection finds the ledge, then the character
//     is interpolated up and over it in ~0.45 s. No animation
//     montage exists yet — the vault is a code-driven move, and the
//     root-motion montage is a laptop/animation step.
//   - Timeline Sight (code sprint 6): a hold-breath input that
//     slows movement and drains the headache meter while held. The
//     visual highlight is a HUD hook (OnTimelineSightChanged /
//     bIsTimelineSightActive), not a finished post-process effect.
//
// What it deliberately does NOT own yet: noise propagation,
// cover/lean. Combat and weapons live in UEchoCombatComponent
// (code sprint 2) — this class owns the component and the attack
// input binding, not the combat logic itself.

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
class UEchoTimelineSightEffect;
struct FInputActionValue;

// Fired when Timeline Sight starts (true) or stops (false). The HUD
// listens here to turn the timeline-state highlight on and off.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTimelineSightChanged, bool, bActive);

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

	// Sprint needs stamina, forward motion, not crouched, and Timeline
	// Sight must not be active (holding your breath is not sprinting).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Movement")
	bool CanSprint() const;

	// -- Crouch ---------------------------------------------------------
	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	void ToggleCrouch();

	// -- Mantle / vault (code sprint 6: ECHO-CODE-2 done) --------------
	// Full vault: TryMantle starts it, FindMantleTarget is the pure
	// detection (forward trace at chest height, down trace to the
	// ledge top, capsule overlap for standing room). Max mantle
	// height 130 cm. The vault interpolates the character up and
	// over the ledge in MantleDuration seconds — a code-driven move,
	// not a root-motion montage (no montage asset exists yet; the
	// animation step is a laptop job).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float MantleDuration = 0.45f;

	// Extra height of the vault arc above the straight line from
	// feet to ledge top, in cm. The character rises over the ledge
	// instead of sliding through it.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Movement")
	float MantleArcHeight = 40.0f;

	// True while a vault is running. Movement input is ignored and
	// sprint bookkeeping is skipped until it finishes or cancels.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Movement")
	bool bIsMantling = false;

	// Start the vault when a mantleable ledge is in front. Returns
	// true when the vault started, false when there is no ledge or
	// the vault is refused (sprinting, already mantling, movement
	// disabled).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	bool TryMantle();

	// Detection only: find the ledge in front and report where the
	// character would stand on it. Returns false when there is no
	// mantleable ledge.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Movement")
	bool FindMantleTarget(FVector& OutStandLocation, float& OutLedgeHeight);

	// True when a vault may start: not already mantling, not
	// sprinting, movement enabled. The player has no incapacitated
	// state in C++ (that is an enemy concept — see AEchoEnemy);
	// MOVE_None (movement disabled, e.g. during a fail-state
	// replay) is the proxy here.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Movement")
	bool CanMantle() const;

	// -- Timeline Sight (code sprint 6) ---------------------------------
	// Hold-breath input: while held, movement slows and the headache
	// meter drains (the fiction's cost — headache 0..100, shared
	// with time travel; see game_state.py add_headache). The visual
	// is in C++ now (code sprint 14, ECHO-CODE-14):
	// UEchoTimelineSightEffect owns the grade (camera
	// PostProcessSettings, no asset needed), the focused
	// interactable's custom-depth highlight, and the outline
	// material when one is assigned. OnTimelineSightChanged and
	// bIsTimelineSightActive are still the HUD hook — the HUD
	// also reads the ramped intensity (GetTimelineSightIntensity).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float TimelineSightSpeedMultiplier = 0.5f;

	// Headache drained per second while Timeline Sight is held.
	// A design value — the Python directors have no rate (the sight
	// is fiction there, not a meter). 2/s means ~50 s of continuous
	// sight from a fresh meter; a time-travel shift costs +10.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	float TimelineSightHeadacheDrainRate = 2.0f;

	// True while Timeline Sight is held. Read this from the HUD to
	// show the highlight.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	bool bIsTimelineSightActive = false;

	// Fired when Timeline Sight starts/stops. The HUD listens here
	// to turn the highlight on and off.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|TimelineSight")
	FOnTimelineSightChanged OnTimelineSightChanged;

	// Start / stop Timeline Sight. Start is a no-op when already
	// active; stop is a no-op when inactive. Sight also stops
	// itself when the headache meter hits 100.
	UFUNCTION(BlueprintCallable, Category = "ECHO|TimelineSight")
	void StartTimelineSight();

	UFUNCTION(BlueprintCallable, Category = "ECHO|TimelineSight")
	void StopTimelineSight();

	// The sight effect's ramped intensity, 0..1 (0 when the sight
	// is off, 1 when it has been on for SightRampSeconds or more).
	// The HUD reads this to fade its own highlight with the ramp.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	float GetTimelineSightIntensity() const;

	// The Echo reveal-hold progress, 0..1 (code sprint 41,
	// ECHO-CODE-41): 0 when no hold is running, 1 when the hold
	// has run SightRevealHoldSeconds on one Echo. The HUD polls
	// this for its hold ring.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	float GetSightRevealHoldProgress() const;

	// The Echo the running reveal hold is on, or NAME_None when
	// no hold is running. The HUD reads the journal row off this
	// id to name the Echo under the hold ring.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|TimelineSight")
	FName GetSightRevealHoldCollectibleId() const;

	// The sight visual (code sprint 14): grade + focused
	// interactable highlight + outline material. Created with the
	// character, so it exists before BeginPlay.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	TObjectPtr<UEchoTimelineSightEffect> TimelineSightEffect = nullptr;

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

	// Hold-breath Timeline Sight (code sprint 6). A hold action:
	// Started -> StartTimelineSight, Completed -> StopTimelineSight.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> TimelineSightAction = nullptr;

	// Pause (code sprint 13). A press action: Started ->
	// PausePressed, which toggles the game mode's pause menu.
	// Null-guarded like the rest: an unassigned action simply
	// does nothing. While a menu is open the input mode is
	// UI-only, so this binding cannot fire then — Escape closes
	// the menu instead (UEchoPauseMenu::NativeOnKeyDown).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Input")
	TObjectPtr<UInputAction> PauseAction = nullptr;

protected:
	virtual void BeginPlay() override;

	// Enhanced Input handlers.
	void Move(const FInputActionValue& Value);
	void Look(const FInputActionValue& Value);
	void InteractPressed();
	void AttackPressed();

	// Pause: toggle the game mode's pause menu (code sprint 13).
	void PausePressed();

	// Input wrapper for the mantle: Enhanced Input bindings need a
	// void handler, and TryMantle() returns a bool, so the binding
	// goes here and the detection stays in TryMantle().
	void MantlePressed();

	// Sprint state + stamina bookkeeping, run every tick.
	void UpdateSprint(float DeltaTime);

	// Advance the mantle vault one tick (interpolation + ledge
	// re-check). Called from Tick while bIsMantling.
	void UpdateMantle(float DeltaTime);

	// Abort the vault and restore normal movement at the current
	// location (ledge check failed mid-vault).
	void CancelMantle();

	// Drain the headache meter while Timeline Sight is held; stop
	// the sight when the meter hits 100. Called from Tick.
	void UpdateTimelineSight(float DeltaTime);

	// True when the character is actually moving (any horizontal speed).
	bool IsMoving() const;

	bool bWantsSprint = false;

	// Mantle vault state: where the vault started, where it lands,
	// how far through it we are.
	FVector MantleStartLocation = FVector::ZeroVector;
	FVector MantleTargetLocation = FVector::ZeroVector;
	float MantleElapsed = 0.0f;
};
