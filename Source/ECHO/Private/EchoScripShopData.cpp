// Scrip shop catalog for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_scrip_shop_data.py
// Mirrors the Python directors: 6 shop items (hub_economy.py ITEMS).

#include "EchoScripShopData.h"

const TArray<FEchoScripShopItem>& FEchoScripShopData::GetShopItems()
{
	static TArray<FEchoScripShopItem> ShopItems = BuildShopItems();
	return ShopItems;
}

const FEchoScripShopItem* FEchoScripShopData::FindItem(FName ItemId)
{
	for (const FEchoScripShopItem& Item : GetShopItems())
	{
		if (Item.ItemId == ItemId)
		{
			return &Item;
		}
	}
	return nullptr;
}

int32 FEchoScripShopData::GetShopItemCount()
{
	return GetShopItems().Num();
}

TArray<FEchoScripShopItem> FEchoScripShopData::BuildShopItems()
{
	TArray<FEchoScripShopItem> ShopItems;
	{
		FEchoScripShopItem ShopItem;
		ShopItem.ItemId = FName(TEXT("item_bandage"));
		ShopItem.Name = FString(TEXT("Bandage"));
		ShopItem.Kind = FName(TEXT("recovery"));
		ShopItem.Price = 15;
		ShopItem.Effect = FString(TEXT("Restore a little health at the safe house."));
		ShopItems.Add(ShopItem);
	}
	{
		FEchoScripShopItem ShopItem;
		ShopItem.ItemId = FName(TEXT("item_painkillers"));
		ShopItem.Name = FString(TEXT("Painkillers"));
		ShopItem.Kind = FName(TEXT("recovery"));
		ShopItem.Price = 25;
		ShopItem.Effect = FString(TEXT("Restore health at the safe house; the medic keeps them behind the counter."));
		ShopItems.Add(ShopItem);
	}
	{
		FEchoScripShopItem ShopItem;
		ShopItem.ItemId = FName(TEXT("item_canned_food"));
		ShopItem.Name = FString(TEXT("Canned food"));
		ShopItem.Kind = FName(TEXT("recovery"));
		ShopItem.Price = 20;
		ShopItem.Effect = FString(TEXT("A meal at the safe house; the cook stretches it further than it should go."));
		ShopItems.Add(ShopItem);
	}
	{
		FEchoScripShopItem ShopItem;
		ShopItem.ItemId = FName(TEXT("item_extra_cot"));
		ShopItem.Name = FString(TEXT("Extra cot"));
		ShopItem.Kind = FName(TEXT("safehouse"));
		ShopItem.Price = 80;
		ShopItem.Effect = FString(TEXT("One more bed in the safe house; one more person sleeps inside tonight."));
		ShopItems.Add(ShopItem);
	}
	{
		FEchoScripShopItem ShopItem;
		ShopItem.ItemId = FName(TEXT("item_blackout_curtains"));
		ShopItem.Name = FString(TEXT("Blackout curtains"));
		ShopItem.Kind = FName(TEXT("safehouse"));
		ShopItem.Price = 60;
		ShopItem.Effect = FString(TEXT("The safe house windows go dark; the patrol sees nothing from the street."));
		ShopItems.Add(ShopItem);
	}
	{
		FEchoScripShopItem ShopItem;
		ShopItem.ItemId = FName(TEXT("item_radio_battery"));
		ShopItem.Name = FString(TEXT("Radio battery"));
		ShopItem.Kind = FName(TEXT("safehouse"));
		ShopItem.Price = 120;
		ShopItem.Effect = FString(TEXT("The safe house radio runs all night; the FAR paper is read aloud, once."));
		ShopItems.Add(ShopItem);
	}
	return ShopItems;
}
