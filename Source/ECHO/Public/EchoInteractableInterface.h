// Interactable interface for ECHO (Unreal 5.8).
//
// Anything the player can interact with — a door, a ledger, a phone,
// a safe-house radio — implements this interface. The interaction
// component finds the nearest implementer and calls Interact() on it.
// Blueprint classes implement it by adding the interface in the
// Blueprint editor; C++ classes inherit IEchoInteractable and override
// the _Implementation functions.

#pragma once

#include "CoreMinimal.h"
#include "UObject/Interface.h"
#include "EchoInteractableInterface.generated.h"

class AEchoCharacter;

UINTERFACE(MinimalAPI, BlueprintType)
class ECHO_API UEchoInteractable : public UInterface
{
	GENERATED_BODY()
};

class ECHO_API IEchoInteractable
{
	GENERATED_BODY()

public:
	// Short prompt shown when this is the focused interactable,
	// e.g. "Read the ledger" or "Pick up the phone".
	UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category = "ECHO|Interaction")
	FText GetInteractionPrompt() const;

	// What happens when the player presses Interact.
	UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category = "ECHO|Interaction")
	void Interact(AEchoCharacter* InteractingCharacter);

	// Whether the player may interact right now. A locked door returns
	// false until its key flag is set; a spent interactable returns
	// false forever. The component only focuses interactables that
	// return true here.
	UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category = "ECHO|Interaction")
	bool CanInteract(AEchoCharacter* InteractingCharacter) const;
};
