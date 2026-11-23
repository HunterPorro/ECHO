// Interaction component for ECHO (Unreal 5.8).
//
// Lives on the player character. Every ScanInterval seconds it sphere
// -overlaps around the character, keeps the nearest actor that
// implements IEchoInteractable and reports CanInteract() == true, and
// exposes it as the focused interactable (prompt text for the HUD).
// TryInteract() calls Interact() on the focused actor.
//
// The scan uses a plain object overlap (all object types) and filters
// by interface, so interactables need no special collision channel
// configured in DefaultEngine.ini — they only need collision enabled
// and the interface implemented.

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "EchoInteractionComponent.generated.h"

class AEchoCharacter;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnFocusedInteractableChanged, AActor*, NewFocusedInteractable);

UCLASS(ClassGroup = (Custom), meta = (BlueprintSpawnableComponent))
class ECHO_API UEchoInteractionComponent : public UActorComponent
{
	GENERATED_BODY()

public:
	UEchoInteractionComponent();

	virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction) override;

	// Interact with the focused actor, if there is one.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Interaction")
	void TryInteract();

	// The interactable currently in focus, or nullptr.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Interaction")
	AActor* GetFocusedInteractable() const { return FocusedInteractable; }

	// Prompt text for the focused interactable, or empty when none.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Interaction")
	FText GetFocusedPrompt() const;

	// How far the player can reach, in cm. 220 covers a desk, a door,
	// or a person standing close — it is a reach, not a room scan.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Interaction")
	float InteractionRadius = 220.0f;

	// Seconds between scans. The scan is cheap (one sphere overlap),
	// but there is no reason to run it every frame.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Interaction")
	float ScanInterval = 0.15f;

	// Fired when the focused interactable changes (including to none),
	// so the HUD can show or hide the prompt.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Interaction")
	FOnFocusedInteractableChanged OnFocusedInteractableChanged;

protected:
	virtual void BeginPlay() override;

	// One scan pass: nearest CanInteract() implementer wins.
	void ScanForInteractables();

	UPROPERTY()
	TObjectPtr<AActor> FocusedInteractable = nullptr;

	float TimeSinceScan = 0.0f;
};
