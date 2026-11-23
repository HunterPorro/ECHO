// Collectible interactable interface for ECHO (Unreal 5.8).
//
// ECHO-CODE-38. A collectible actor — an Echo, a Ledger page, a
// journal, a field note, a companion walk-and-talk start — is an
// ordinary interactable (IEchoInteractable: prompt + Interact +
// CanInteract) that ALSO carries its collectible id. The
// interaction component checks for this interface first: a
// focused actor that implements it is routed through the award
// path (UEchoCollectibleAward, via the game mode) instead of
// through Interact(), so the award — flag + found event —
// happens in exactly one place, and the actor's own Interact()
// never runs for a collectible. (If a Blueprint implements both
// and its Interact() ALSO awards, the award is idempotent — the
// second call refuses — but that is a bug in the Blueprint, not
// a second award path: Interact() on a collectible actor should
// be empty.)
//
// Blueprint classes implement it by adding the interface in the
// Blueprint editor and returning their collectible id from
// GetCollectibleId (e.g. "echo_bodega_menu", "S1" for a Ledger
// page, "rivers_journal_2", "dylan_bodega"). C++ classes inherit
// IEchoCollectibleInteractable and override the _Implementation
// function.
//
// CanInteract on a collectible actor must return false once the
// collectible is found, so the component stops focusing it —
// the interface's own "a spent interactable returns false
// forever" rule. The Blueprint reads that off the game mode's
// IsCollectibleFound (which agrees with the journal row's
// bFound, including the Ledger current-state rule).

#pragma once

#include "CoreMinimal.h"
#include "UObject/Interface.h"
#include "EchoCollectibleInteractable.generated.h"

UINTERFACE(MinimalAPI, BlueprintType)
class ECHO_API UEchoCollectibleInteractable : public UInterface
{
	GENERATED_BODY()
};

class ECHO_API IEchoCollectibleInteractable
{
	GENERATED_BODY()

public:
	// The collectible this actor awards, e.g.
	// "echo_bodega_menu", "S1" (a Ledger page is keyed by
	// its state), "rivers_journal_1", "fieldnote_market",
	// "dylan_bodega". NAME_None when the actor is not
	// carrying a collectible — the interaction component
	// treats that as not-a-collectible and falls through to
	// the ordinary Interact() path.
	UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category = "ECHO|Interaction")
	FName GetCollectibleId() const;
};
