// Scrip shop catalog for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_scrip_shop_data.py
// The Python directors are the source of truth
// (hub_economy.py ITEMS - 6 items, recovery + safehouse).
// This file mirrors every shop item, so the C++ scrip shop
// (code sprint 42, UEchoScripShop) sells the same items at
// the same prices the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// The table order is hub_economy.py ITEMS order (bandage,
// painkillers, canned food, extra cot, blackout curtains,
// radio battery). The shop lists that order; it never
// re-sorts.
//
// Kind is "recovery" (heal / eat, used at the safe house) or
// "safehouse" (a one-time upgrade to the safe house).
// Nothing here is a weapon, a key, a trust grant, or a
// timeline move (hub_economy.py BANNED_WORDS - the generator
// fails if an effect ever promises one).
//
// Effect is the Python prose verbatim ("Restore a little
// health at the safe house."). It is display text, not a
// mechanic: there is no player-health system in Python or
// C++ to apply a health number to, and no safehouse-upgrade
// system either - so no mechanical effect is invented here.
// The purchase itself (the deduction + the record in
// Save->ScripPurchases) is the effect the shop owns today;
// the widget shows the prose. See Docs/cpp-scrip-shop.md.

#pragma once

#include "CoreMinimal.h"
#include "EchoScripShopData.generated.h"

// One shop item (one hub_economy.py ITEMS entry).
USTRUCT(BlueprintType)
struct FEchoScripShopItem
{
	GENERATED_BODY()

	// Item id, e.g. "item_bandage".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
	FName ItemId;

	// Display name, e.g. "Bandage".
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
	FString Name;

	// "recovery" or "safehouse" (hub_economy.py kind). A
	// safehouse item is a one-time upgrade - the shop refuses
	// a second purchase; a recovery item is consumable and
	// may be bought again.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
	FName Kind;

	// Price in scrip (hub_economy.py price). Every price is
	// within what the quests pay out (200 total).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
	int32 Price = 0;

	// The effect prose, verbatim from Python - display text,
	// not a mechanic (see the file header).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
	FString Effect;

	// True when this item is a one-time safehouse upgrade.
	bool IsOneTime() const { return Kind == TEXT("safehouse"); }
};

// Static access to the generated shop catalog.
struct FEchoScripShopData
{
	// All 6 shop items, in hub_economy.py ITEMS order.
	static const TArray<FEchoScripShopItem>& GetShopItems();

	// One shop item, or nullptr when the id is unknown.
	static const FEchoScripShopItem* FindItem(FName ItemId);

	// How many items the catalog holds (6).
	static int32 GetShopItemCount();

private:
	// Builder for the table above (plain member assignment).
	static TArray<FEchoScripShopItem> BuildShopItems();
};
