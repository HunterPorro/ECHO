"""Generate the C++ scrip shop catalog from the Python directors.

    python3 Kit/tools/gen_scrip_shop_data.py

The Python directors are the source of truth for what scrip buys
(hub_economy.py ITEMS — 6 items, recovery + safehouse, prices
15 / 25 / 20 / 80 / 60 / 120). This script mirrors them into
Source/ECHO/Public/EchoScripShopData.h and
Source/ECHO/Private/EchoScripShopData.cpp, so the C++ scrip shop
(code sprint 42, UEchoScripShop) sells the same items at the same
prices the offline validators check — no hand transcription,
no drift.

The catalog DOES exist in Python — this is not the empty-table
case. What does NOT exist in Python is a buy function: there is
no buy() / spend() anywhere in the directors, and game_state.py
carries no purchases field (its "scrip" is derived — see
save_convert.py derive_scrip: PAYOUTS summed over QuestsDone,
scrip EARNED, not the current balance). The C++ buy flow
(UEchoScripShop::BuyItem -> UEchoSaveGame::SpendScrip, the
purchase record in Save->ScripPurchases) is new C++-side
behaviour built on the Python catalog, and the generator pins
the catalog so a Python reprice fails loudly instead of silently
selling at a stale price.

The item effects are prose only in Python ("Restore a little
health at the safe house.") — no health numbers, no system hook.
The generated table carries the prose verbatim (the widget shows
it); nothing here invents a mechanical effect, because there is
no player-health system in Python or C++ to apply one to, and no
safehouse-upgrade system either. See Docs/cpp-scrip-shop.md.

The deepening register()s (deepen / deepen3 / deepen4 /
systems_deep) are called first, before any table is read:
they merge data at import time, and a table read before
them would silently miss merged entries (the sprint-23/25/26
lesson). None of the four touches hub_economy.ITEMS today —
the call is insurance, and the pinned counts below fail loudly
if a merge ever does add one.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import deepen as _DP
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4
from echo_kit import systems_deep as _SD5

_DP.register()
_D3.register()
_D4.register()
_SD5.register()

from echo_kit import hub_economy as HE

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add, remove, or reprice a shop item — the generator
# fails loudly instead of silently writing a short or stale table.
EXPECTED_ITEM_COUNT = 6
EXPECTED_TOTAL_PAYOUTS = 200
EXPECTED_MAX_PRICE = 120

# Item id -> (kind, price). Pinned so a Python reprice or kind
# change fails loudly here, with the item named, instead of
# silently changing what the shop sells. Names and effect prose
# are NOT pinned here — the validator parses the generated table
# back and checks every field against the live Python table.
EXPECTED_ITEMS = {
    "item_bandage": ("recovery", 15),
    "item_painkillers": ("recovery", 25),
    "item_canned_food": ("recovery", 20),
    "item_extra_cot": ("safehouse", 80),
    "item_blackout_curtains": ("safehouse", 60),
    "item_radio_battery": ("safehouse", 120),
}


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal (copied from
    gen_collectibles_data.py so the generators escape
    identically)."""
    out = []
    for ch in text:
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ord(ch) > 127:
            out.append("\\u%04x" % ord(ch))
        else:
            out.append(ch)
    return "".join(out)


def main():
    errors = HE.validate_economy()
    assert errors == [], "hub economy invalid: %s" % errors
    assert HE.total_payouts() == EXPECTED_TOTAL_PAYOUTS, \
        "hub economy pays out %d scrip, expected %d" % (
            HE.total_payouts(), EXPECTED_TOTAL_PAYOUTS)
    assert HE.max_item_price() == EXPECTED_MAX_PRICE, \
        "most expensive hub item is %d scrip, expected %d" % (
            HE.max_item_price(), EXPECTED_MAX_PRICE)
    assert len(HE.ITEMS) == EXPECTED_ITEM_COUNT, \
        "hub economy has %d items, expected %d" % (
            len(HE.ITEMS), EXPECTED_ITEM_COUNT)
    for item in HE.ITEMS:
        expected = EXPECTED_ITEMS.get(item["id"])
        assert expected is not None, \
            "hub economy has an unpinned item %s — add it to " \
            "EXPECTED_ITEMS" % item["id"]
        assert (item["kind"], item["price"]) == expected, \
            "item %s is (%s, %d), expected %s" % (
                item["id"], item["kind"], item["price"], expected)
    assert set(EXPECTED_ITEMS) == {i["id"] for i in HE.ITEMS}, \
        "EXPECTED_ITEMS names an item hub_economy.py no longer has"

    header = """// Scrip shop catalog for ECHO (Unreal 5.8).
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
\tGENERATED_BODY()

\t// Item id, e.g. "item_bandage".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
\tFName ItemId;

\t// Display name, e.g. "Bandage".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
\tFString Name;

\t// "recovery" or "safehouse" (hub_economy.py kind). A
\t// safehouse item is a one-time upgrade - the shop refuses
\t// a second purchase; a recovery item is consumable and
\t// may be bought again.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
\tFName Kind;

\t// Price in scrip (hub_economy.py price). Every price is
\t// within what the quests pay out (200 total).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
\tint32 Price = 0;

\t// The effect prose, verbatim from Python - display text,
\t// not a mechanic (see the file header).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Shop")
\tFString Effect;

\t// True when this item is a one-time safehouse upgrade.
\tbool IsOneTime() const { return Kind == TEXT("safehouse"); }
};

// Static access to the generated shop catalog.
struct FEchoScripShopData
{
\t// All 6 shop items, in hub_economy.py ITEMS order.
\tstatic const TArray<FEchoScripShopItem>& GetShopItems();

\t// One shop item, or nullptr when the id is unknown.
\tstatic const FEchoScripShopItem* FindItem(FName ItemId);

\t// How many items the catalog holds (6).
\tstatic int32 GetShopItemCount();

private:
\t// Builder for the table above (plain member assignment).
\tstatic TArray<FEchoScripShopItem> BuildShopItems();
};
"""

    lines = []
    lines.append("// Scrip shop catalog for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_scrip_shop_data.py")
    lines.append("// Mirrors the Python directors: %d shop items "
                 "(hub_economy.py ITEMS)." % len(HE.ITEMS))
    lines.append("")
    lines.append('#include "EchoScripShopData.h"')
    lines.append("")
    lines.append("const TArray<FEchoScripShopItem>& FEchoScripShopData::GetShopItems()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoScripShopItem> ShopItems = BuildShopItems();")
    lines.append("\treturn ShopItems;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoScripShopItem* FEchoScripShopData::FindItem(FName ItemId)")
    lines.append("{")
    lines.append("\tfor (const FEchoScripShopItem& Item : GetShopItems())")
    lines.append("\t{")
    lines.append("\t\tif (Item.ItemId == ItemId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Item;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("int32 FEchoScripShopData::GetShopItemCount()")
    lines.append("{")
    lines.append("\treturn GetShopItems().Num();")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoScripShopItem> FEchoScripShopData::BuildShopItems()")
    lines.append("{")
    lines.append("\tTArray<FEchoScripShopItem> ShopItems;")
    for item in HE.ITEMS:
        lines.append("\t{")
        lines.append("\t\tFEchoScripShopItem ShopItem;")
        lines.append('\t\tShopItem.ItemId = FName(TEXT("%s"));'
                     % cpp_escape(item["id"]))
        lines.append('\t\tShopItem.Name = FString(TEXT("%s"));'
                     % cpp_escape(item["name"]))
        lines.append('\t\tShopItem.Kind = FName(TEXT("%s"));'
                     % cpp_escape(item["kind"]))
        lines.append("\t\tShopItem.Price = %d;" % item["price"])
        lines.append('\t\tShopItem.Effect = FString(TEXT("%s"));'
                     % cpp_escape(item["effect"]))
        lines.append("\t\tShopItems.Add(ShopItem);")
        lines.append("\t}")
    lines.append("\treturn ShopItems;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public",
                               "EchoScripShopData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private",
                               "EchoScripShopData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_scrip_shop_data: wrote %s and %s "
          "(%d shop item(s), %d scrip paid out, max price %d)"
          % (header_path, source_path, len(HE.ITEMS),
             HE.total_payouts(), HE.max_item_price()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
