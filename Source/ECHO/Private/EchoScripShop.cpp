// Scrip shop — implementation.

#include "EchoScripShop.h"
#include "EchoQuestDirector.h"
#include "EchoSaveGame.h"

void UEchoScripShop::Initialize(AEchoQuestDirector* Director)
{
	QuestDirector = Director;
}

EEchoScripPurchaseResult UEchoScripShop::BuyItem(FName ItemId)
{
	// 1. Unknown item: no catalog entry, nothing to buy.
	const FEchoScripShopItem* Item = FEchoScripShopData::FindItem(ItemId);
	if (!Item)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("ECHO: cannot buy scrip item '%s' — no such item in the shop catalog."),
			*ItemId.ToString());
		return EEchoScripPurchaseResult::UnknownItem;
	}

	// 2. No save loaded: there is no balance to spend from.
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("ECHO: cannot buy scrip item '%s' — no save is loaded."),
			*ItemId.ToString());
		return EEchoScripPurchaseResult::NoSave;
	}

	// 3. A safehouse (one-time) item already owned: refuse,
	// never double-charge. The check runs BEFORE SpendScrip,
	// so the balance is untouched — and a recovery item never
	// reaches this arm (repeat buys are the point of a
	// consumable).
	const int32 OwnedCount = GetPurchaseCount(ItemId);
	if (Item->IsOneTime() && OwnedCount > 0)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("ECHO: cannot buy scrip item '%s' — already owned (a one-time safehouse upgrade)."),
			*ItemId.ToString());
		return EEchoScripPurchaseResult::AlreadyOwned;
	}

	// 4. Balance below the price: refuse, balance untouched.
	// SpendScrip would refuse this too (its own guard), but
	// the result here names the refusal — InsufficientBalance
	// — instead of SpendScrip's generic false.
	if (Save->Scrip < Item->Price)
	{
		UE_LOG(LogTemp, Warning,
			TEXT("ECHO: cannot buy scrip item '%s' — %d scrip needed, %d held."),
			*ItemId.ToString(), Item->Price, Save->Scrip);
		return EEchoScripPurchaseResult::InsufficientBalance;
	}

	// 5. Deduct through SpendScrip — the one writer of scrip
	// going out (AddScrip stays the one writer of scrip coming
	// in). SpendScrip's guard is the backstop: the balance was
	// just checked, so a false here means the save changed
	// under us, and nothing is recorded then.
	FString SpendReason;
	if (!Save->SpendScrip(Item->Price, SpendReason))
	{
		UE_LOG(LogTemp, Error,
			TEXT("ECHO: SpendScrip refused '%s' after the balance check passed (%s) — nothing recorded."),
			*ItemId.ToString(), *SpendReason);
		return EEchoScripPurchaseResult::InsufficientBalance;
	}

	// 6. Record the purchase FIRST (the save is the shop's
	// memory — a reload still refuses the second extra cot),
	// then set the last purchase and broadcast. No beat is
	// reported and no autosave fires: a purchase is not a
	// campaign beat.
	Save->ScripPurchases.FindOrAdd(ItemId) += 1;
	LastPurchasedItemId = ItemId;
	LastPurchasePrice = Item->Price;
	OnScripItemPurchased.Broadcast(ItemId, Item->Price, Save->Scrip);
	return EEchoScripPurchaseResult::Success;
}

TArray<FEchoScripShopRow> UEchoScripShop::GetShopRows() const
{
	TArray<FEchoScripShopRow> Rows;
	if (!QuestDirector)
	{
		return Rows;
	}
	for (const FEchoScripShopItem& Item : FEchoScripShopData::GetShopItems())
	{
		Rows.Add(BuildRow(Item));
	}
	return Rows;
}

FEchoScripShopRow UEchoScripShop::GetShopRow(FName ItemId) const
{
	if (!QuestDirector)
	{
		return FEchoScripShopRow();
	}
	const FEchoScripShopItem* Item = FEchoScripShopData::FindItem(ItemId);
	if (!Item)
	{
		return FEchoScripShopRow();
	}
	return BuildRow(*Item);
}

int32 UEchoScripShop::GetScripBalance() const
{
	UEchoSaveGame* Save = FindSaveGame();
	return Save ? Save->Scrip : 0;
}

int32 UEchoScripShop::GetPurchaseCount(FName ItemId) const
{
	UEchoSaveGame* Save = FindSaveGame();
	if (!Save)
	{
		return 0;
	}
	const int32* Count = Save->ScripPurchases.Find(ItemId);
	return Count ? *Count : 0;
}

bool UEchoScripShop::IsItemOwned(FName ItemId) const
{
	return GetPurchaseCount(ItemId) > 0;
}

int32 UEchoScripShop::GetShopItemCount() const
{
	return FEchoScripShopData::GetShopItemCount();
}

UEchoSaveGame* UEchoScripShop::FindSaveGame() const
{
	if (!QuestDirector)
	{
		return nullptr;
	}
	return QuestDirector->GetSaveGame();
}

FEchoScripShopRow UEchoScripShop::BuildRow(const FEchoScripShopItem& Item) const
{
	FEchoScripShopRow Row;
	Row.ItemId = Item.ItemId;
	Row.Name = Item.Name;
	Row.Kind = Item.Kind;
	Row.Price = Item.Price;
	Row.Effect = Item.Effect;
	Row.PurchaseCount = GetPurchaseCount(Item.ItemId);
	// Already-owned is a safehouse-only state: a recovery item
	// is never "already owned", however many times it was
	// bought — repeat buys are the point of a consumable.
	Row.bAlreadyOwned = Item.IsOneTime() && Row.PurchaseCount > 0;
	// Can-buy is the buy gate without the side effects: not
	// already owned, and the balance covers the price. False
	// with no save loaded (the balance reads 0 then, so the
	// price check alone would refuse a free item too — there
	// is no free item today, but the explicit no-save arm
	// keeps the row honest about why).
	Row.bCanBuy = !Row.bAlreadyOwned && FindSaveGame() != nullptr
		&& GetScripBalance() >= Item.Price;
	return Row;
}
