# ECHO C++ — the scrip shop spend path (ECHO-CODE-42)

Code sprint 42, Nov 23, 2026. The scrip shop spend path — the
last functional gap named in every audit: the balance was shown
only (the quest journal's `GetScripBalance`, the HUD's
`GetQuestJournalScripBalance`), `AddScrip` paid scrip in on quest
completion, and there was no way to spend it. This sprint builds
the spend side: the shop catalog mirrored from Python, the buy
flow (balance check, deduct, purchase record), the refusal when
the balance is insufficient or a one-time item is already owned,
and the HUD's scrip-balance hook (balance + last purchase).

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 123 total commits (122 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 73 headers / 73 sources. No gameplay counts changed (a spend-path + wiring
sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers,
97 quests (57 hub + 40 historic), 634 quest beats, 72 encounters,
14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors,
258 dialogue beats, 520 QA cases all NOT RUN. The shop catalog
is 6 items; lifetime scrip payout is 200; the most expensive item
is 120.

## 1. Files

| File | What it is |
|---|---|
| `Kit/tools/gen_scrip_shop_data.py` | Generator: reads `hub_economy.py` ITEMS (+ `validate_economy`, `total_payouts`, `max_item_price`), writes the C++ catalog |
| `Source/ECHO/Public/EchoScripShopData.h` + `Private/EchoScripShopData.cpp` | GENERATED catalog: 6 items in ITEMS order (plain member assignment, like the quest / collectibles tables) |
| `Source/ECHO/Public/EchoScripShop.h` + `Private/EchoScripShop.cpp` | `UEchoScripShop`: the catalog rows, the buy flow, the purchase result enum, the last purchase, the purchase event |
| `Source/ECHO/Public/EchoSaveGame.h` + `Private/EchoSaveGame.cpp` | `SpendScrip` — the one writer of scrip going out — and the `ScripPurchases` record (item id → times bought) |
| `Source/ECHO/Private/EchoSaveLoader.cpp` | `scrip_purchases` round-trips in the UE JSON sidecar (read / write / validate), the Python-format export untouched |
| `Source/ECHO/Public/EchoQuestDirector.h` + `Private/EchoQuestDirector.cpp` | The director creates the shop in `BeginPlay` (right after the journal) and exposes `GetScripShop()` |
| `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp` | `GetScripShop()` (the `TActorIterator` finder, same pattern as `GetQuestJournal`) + `BuyScripItem` |
| `Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp` | The shop hook: `GetScripShop()`, open / close, `BuyScripItem`, the rows, the balance + last purchase, the four events |
| `Source/ECHO/Public/EchoSaveGame.h` / `EchoQuestJournal.h` / `EchoCollectibleAward.h` / `EchoCollectiblesJournal.h` | Stale "no spend path / no shop UI" comments corrected to point at the shop |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_scrip_shop_classes()` section + the two test hooks |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-42 marked done |

No new placed actor: the shop lives ON the quest director (see
§3), the same ownership shape as the quest journal.

## 2. The Python rules mirrored, exactly

### 2.1 The catalog exists — and it is mirrored, not invented

The task's first branch is the one that holds: a shop catalog
DOES exist in the Python data. `hub_economy.py` ITEMS is 6 items,
and the generator mirrors them field-for-field (the validator
parses the generated `.cpp` back and checks every field against
the live Python table):

| Item | Kind | Price | Effect (verbatim prose) |
|---|---|---|---|
| `item_bandage` — Bandage | recovery | 15 | Restore a little health at the safe house. |
| `item_painkillers` — Painkillers | recovery | 25 | Restore health at the safe house; the medic keeps them behind the counter. |
| `item_canned_food` — Canned food | recovery | 20 | A meal at the safe house; the cook stretches it further than it should go. |
| `item_extra_cot` — Extra cot | safehouse | 80 | One more bed in the safe house; one more person sleeps inside tonight. |
| `item_blackout_curtains` — Blackout curtains | safehouse | 60 | The safe house windows go dark; the patrol sees nothing from the street. |
| `item_radio_battery` — Radio battery | safehouse | 120 | The safe house radio runs all night; the FAR paper is read aloud, once. |

The generator pins the counts (6 items, 200 total payout, 120
max price), the (kind, price) pair per item, and
`validate_economy() == []` (the no-pay-to-win rule: no effect
promises trust, a timeline move, a trial, a ripple, or a fixed
point), and fails loudly if Python adds, removes, or reprices
an item. Adding a seventh item to `hub_economy.py` and
re-running the generator is the whole change — the shop never
hard-codes an item, a price, or a kind.

The six items cost 320 scrip together against 200 lifetime
payout: the player can never buy the whole catalog in one
campaign. That is the Python data's own arithmetic (the
validator's `affordable(200) == 6` checks each price against
200, not the sum), not a C++ restriction — the shop sells what
the balance covers, and the widget shows what it does not.

### 2.2 The buy flow — and what Python does NOT have

Python has NO buy function: no `buy()` / `spend()` anywhere in
the directors, no purchases field in `game_state.py`, and its
"scrip" is derived, not a balance (`save_convert.py`
`derive_scrip`: PAYOUTS summed over `QuestsDone` — scrip
EARNED, not the current balance). So the buy flow has no Python
counterpart to mirror line-for-line. The mirrored parts are the
catalog, the prices, the kinds, the one-time safehouse rule
("a one-time upgrade to the safe house", `hub_economy.py`), and
the no-pay-to-win rule. The spend itself is new C++ behaviour
built on them:

- **Check order, first failure wins** (`BuyItem`): unknown item
  (`UnknownItem`) → no save loaded (`NoSave`) → a safehouse
  item already owned (`AlreadyOwned`) → balance below the price
  (`InsufficientBalance`) → deduct, record, set the last
  purchase, broadcast. Success is the only result that moves
  scrip; every refusal leaves the balance and the purchase
  record exactly as they were.
- **Safehouse = once, recovery = repeatable.** The kind IS the
  rule: a safehouse item's second buy is refused
  (`AlreadyOwned` — idempotent, never double-charges), a
  recovery item's second buy deducts again (a consumable's
  repeat buy is the point). The shop reads the kind off the
  spec (`IsOneTime()` — `Kind == "safehouse"`), never a
  hard-coded id list, so a future kind change in Python flows
  through the generator.
- **The deduction is `SpendScrip`, the one writer out.**
  `AddScrip` stays the one writer of scrip coming in (the quest
  director pays it on completion, sprint 24); `SpendScrip`
  is the one writer of scrip going out, and the shop's `BuyItem`
  is its only caller — the same one-writer shape as the
  collectible award path (sprint 38). `SpendScrip` takes the
  amount and an out reason string: `Amount <= 0` ("Cannot spend
  … — the amount must be positive.") and `Scrip < Amount`
  ("Not enough scrip — … needed, … held.") both return false
  with the balance untouched; true only when the deduction
  happened, and the balance never goes negative (the deduction
  runs only after the balance check, with a `Max(0, …)` belt
  on top). The shop pre-checks the balance so the refusal names
  the reason; `SpendScrip`'s guard is the backstop — if it ever
  refuses after the pre-check passed, the buy logs an error and
  records nothing.
- **The record is the save's memory.** `ScripPurchases`
  (item id → times bought) is written by the buy, and only by
  the buy: a safehouse item reads 0 / 1, a recovery item counts
  repeat buys. A reload still refuses the second extra cot,
  because the count survives the save — that is what makes the
  refusal a record, not a session flag.
- **No beat, no autosave.** A purchase is not a campaign beat:
  `BuyItem` reports nothing to `OnBeatCompleted` and fires no
  autosave. The purchase persists on the next save; a crash
  before then loses it the way a crash loses any unsaved
  progress.

### 2.3 The effect that is NOT applied — stated plainly

The Python effects are prose only — no health numbers, no
system hook — and there is no player-health system in Python or
C++ to apply one to (the HUD bans health-bar language; combat
has no player health; the only "health" in `combat.py` is the
elevator set piece's duck-or-retry). There is no
safehouse-upgrade system either. So a buy applies no health, no
upgrade, and no flag: **the deduction + the purchase record IS
the effect the shop owns today**, and the row carries the prose
(`Effect`) for the widget to show. When a player-health or
safehouse system exists, it plugs into `BuyItem` after the
record — that is a design decision for Hunter, not a line hidden
here. Nothing in this class pretends a bandage healed anyone.

### 2.4 The corner shop quest is NOT this shop

`Q_S4_SHOP` ("The Corner Shop") is a STORY quest, not the scrip
shop: its B5 dialogue "buy" choice sets the story flag
`shop_bought_candles` (candles, no price, no scrip —
`dialogue.py` CHOICE_EFFECTS), and its reward is story only
("Story. The corner shop, and the keeper who will not leave
it."). Nothing here touches it, and completing it neither pays
nor spends scrip. The two shops share a word, not a system.

### 2.5 The purchase record's round-trip — and its known gap

`ScripPurchases` round-trips in the UE JSON sidecar only
(`EchoSaveLoader`: read via `GetIntMap`, write via `NameIntMap`,
validate as an object of non-negative integers — the same three
spots as `trial_progress` / `anchor_progress`). A UE JSON
without it loads with no purchases (the pre-shop saves), and a
negative count is clamped on read.

The Python-format export (`WritePythonSave` /
`BuildPythonSaveObject`) writes NO purchases field — and no
scrip field at all, because Python re-derives scrip from
`QuestsDone`. So a Python export loses the purchase record, and
a re-import re-derives earned scrip — refunding spends. That is
a known gap, not a silent one: the Python side needs a purchases
field (`game_state.py` `to_dict` + `derive_scrip`, plus a
`save_convert.py` key) before a round-trip can preserve a spend.
Until then, spends persist in C++ saves and the UE JSON sidecar
only.

**Update, code sprint 43:** the gap above is closed — see
`Docs/cpp-scrip-purchases-roundtrip.md`. `game_state.py` now
carries `scrip_purchases` (`to_dict` / `from_dict` /
`validate_save_dict`), `derive_scrip` returns earned minus
spent (never below zero), `save_convert.py` carries the field
both ways, `WritePythonSave` writes it, and the loader derives
the balance when a loaded file carries no `scrip` field. The
paragraph above is the sprint-42 record, left as written.

## 3. Wiring

| Piece | Call |
|---|---|
| Quest director | Creates the shop in `BeginPlay` (`NewObject<UEchoScripShop>(this, TEXT("ScripShop"))`, then `Initialize(this)`), right after the journal and before `AutoActivate()` — so the HUD's shop binding can already read rows during the `OnQuestAccepted` broadcast auto-activation fires. The shop lives ON the director (not as a separate placed actor), because it spends the scrip this director pays in, reads everything through it (the catalog table + `GetSaveGame()`), and there is exactly one quest director per level. |
| Game mode | `GetScripShop()` — finds the placed quest director (`TActorIterator`, the same pattern as `GetQuestJournal`) and returns its shop; null when no director is placed or before the director's `BeginPlay` creates it. `BuyScripItem(ItemId)` forwards to the shop, or returns `NoShop` when there is no shop. |
| HUD | Binds the shop's `OnScripItemPurchased` in `BindWorldActors` (re-tried in `Tick` while unbound, like the collectibles journal — the shop is a `UObject` on the director, not a placed actor, so there is no `TActorIterator` scan; the HUD reads it off the cached quest director). `GetScripShop()` / `OpenScripShop()` / `CloseScripShop()` / `IsScripShopOpen()` + the row getters, the balance + last-purchase getters, `BuyScripItem`, and four `BlueprintImplementableEvent`s (`OnScripShopOpened` / `OnScripShopClosed` / `OnScripItemPurchased` / `OnScripShopChanged`); `OnScripShopChanged` fires at the end of `HandleScripItemPurchased`, so the widget re-reads the getters on every buy. |
| Widget | `WBP_Shop` (no `menus.py` checklist exists for a shop screen — the shop was "Data-level only" in Python) reads the rows off the HUD getters and re-reads them on `OnScripShopChanged`; it calls `BuyScripItem` on the HUD and shows the refusal reason off the result (`AlreadyOwned` vs `InsufficientBalance`). The layout is the designer's — this sprint is data + events only. The balance + last purchase is the HUD's scrip-balance hook: `GetScripShopBalance()` + `GetLastPurchasedScripItemId()` / `GetLastScripPurchasePrice()`. |
| Save | `SpendScrip` deducts; `ScripPurchases` records. `AddScrip` is untouched (still the only way scrip comes in). |

The shop's last purchase is runtime only (`LastPurchasedItemId`
/ `LastPurchasePrice`, like the quest director's active quest
id — session state, never saved): a reload reads `NAME_None` /
0 until the next buy.

## 4. Validation

`cpp_validate.py` gains `validate_scrip_shop_classes()`,
hooked into `main()` after `validate_sight_reveal_hook_classes()`
and before `validate_banned_patterns()`. It checks:

- The files, the class / struct / enum / delegate
  declarations, and the director / game-mode / HUD additions.
- The shop's behaviour by source inspection: the buy check
  order (unknown → no save → already-owned → insufficient →
  `SpendScrip` → record → broadcast), the safehouse-only
  already-owned arm (`IsOneTime()` before `SpendScrip`), the
  recovery repeat-buy (no already-owned arm for a recovery
  item), the record-before-broadcast order (`ScripPurchases`
  before `OnScripItemPurchased.Broadcast`), the last purchase
  set on success only, the row derivation (count off
  `ScripPurchases`, already-owned off kind + count, can-buy off
  balance), `SpendScrip`'s guards (non-positive amount, balance
  below amount, never-negative), the loader round-trip (read /
  write / validate of `scrip_purchases`), the director's shop
  creation in `BeginPlay` after the journal, the game-mode
  finder (`TActorIterator<AEchoQuestDirector>` →
  `GetScripShop()`), and the HUD (open / close / the forwards /
  the four events / the binding in `BindWorldActors` /
  `OnScripShopChanged` in `HandleScripItemPurchased`).
- **Test hook 1 — the generated catalog matches the Python
  directors field-for-field.** The generated `.cpp` is parsed
  back (one block per item) and every field is compared against
  the live `hub_economy.ITEMS`: id, name, kind, price, effect.
  6 items. Plus the economy pins: `validate_economy() == []`,
  total payouts 200, max price 120.
- **Test hook 2 — the buy rules, simulated against the Python
  catalog.** There is no Python buy function to simulate
  through (see §2.2), so the hook implements the C++ rules in
  Python over `HE.ITEMS` and checks them: balance 40 buying
  `item_radio_battery` (120) is refused `InsufficientBalance`
  and the balance stays 40; balance 200 buying `item_extra_cot`
  (80) succeeds and the balance reads 120, and buying it again
  is refused `AlreadyOwned` and the balance stays 120 (never
  double-charged); balance 120 buying `item_bandage` (15) twice
  succeeds both times and the balance reads 90 (recovery is
  repeatable); an unknown id is refused; and the C++ side by
  source inspection (the already-owned check before
  `SpendScrip`, the record after it, the `NoSave` arm).
- The doc pins (6, 200, 120, `ECHO-CODE-42`, the method names,
  `item_radio_battery`, `item_extra_cot`, `item_bandage`,
  `Q_S4_SHOP`, `shop_bought_candles`, `WBP_Shop`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-42)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The campaign
walk is unaffected: it completes quest beats through the Python
directors, and no C++ shop state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 123 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-42 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the shop: place an `AEchoQuestDirector` in the hub
   level, load a save at S1 with 40 scrip (complete
   `Q_S0_UNDERTAKER`). `GetScripShop()` on the game mode must
   return the shop (not null — the director's `BeginPlay`
   created it); `GetShopRows()` must return 6 rows in ITEMS
   order; the `item_radio_battery` row must read price 120,
   `bCanBuy` false; the `item_bandage` row must read price 15,
   `bCanBuy` true. Call `BuyScripItem("item_bandage")` — the
   result must read Success, the save's `Scrip` must read 25,
   `ScripPurchases["item_bandage"]` must read 1, and
   `OnScripItemPurchased` must fire with (item_bandage, 15,
   25). Call it again — Success again, balance 10, count 2
   (recovery is repeatable). Call
   `BuyScripItem("item_radio_battery")` — the result must read
   InsufficientBalance and the balance must stay 10. Complete
   the other five payout quests (170 held: 10 + 160 more — or
   load a save with 200), buy `item_extra_cot` — Success,
   balance 90, count 1 — then buy it again — AlreadyOwned,
   balance still 90 (never double-charged). Save and reload — `ScripPurchases` must
   still hold the counts and the second extra cot must still
   be refused. Call `BuyScripItem("item_nope")` — UnknownItem,
   balance untouched. Open the shop on the HUD —
   `OnScripShopOpened` must fire and `IsScripShopOpen()` must
   read true; `GetScripShopBalance()` must read the save's
   scrip and `GetLastPurchasedScripItemId()` the last buy.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoScripShopData.h` — `bool IsOneTime() const { return
   Kind == TEXT("safehouse"); }` as an inline method on a
   `USTRUCT`.** An `FName` compared directly with a `TEXT()`
   literal — the quest journal already does `Spec.Chain !=
   TEXT("FAR")` (sprint 36 #7, still open) — plus an inline
   method body on a generated-table struct (the quest spec's
   `IsHistoric()` / `GetHistoricCompleteFlag()` are the
   in-module precedent, sprint 24 #1, still open). If UHT
   rejects either, move the check into the shop (`Item.Kind ==
   TEXT("safehouse")` in the `.cpp`).
2. **`EchoScripShopData.cpp` — `static TArray<
   FEchoScripShopItem> ShopItems = BuildShopItems();` in
   `GetShopItems()`.** A static local `TArray` built from a
   builder call — the same shape as the quest table's static
   `TMap` (`EchoQuestData.cpp`, sprint 24 #2, still open). If
   UBT rejects it, build the array with `Add(...)` calls.
3. **`EchoScripShop.h` — `DECLARE_DYNAMIC_MULTICAST_DELEGATE_
   ThreeParams` with two `int32` parameters
   (`FOnScripItemPurchased`).** Dynamic delegates with int
   params are standard (the quest director's `FOnQuestCompleted`
   carries two, sprint 24 #3, still open) — confirm UHT accepts
   the three-param form with the `FName` first.
4. **`EchoScripShop.h` — `TArray<FEchoScripShopRow>` returned by
   value from `UFUNCTION(BlueprintCallable, BlueprintPure)`
   (`GetShopRows`).** A `TArray<USTRUCT>` return by value — the
   quest journal already returns one (sprint 36 #1, still open);
   the row carries only scalars + `FString`s (no nested arrays),
   so it should be the easier case, but confirm it.
5. **`EchoScripShop.cpp` — `Save->ScripPurchases.FindOrAdd(
   ItemId) += 1;`.** `FindOrAdd` returning a reference to the
   map value, incremented in place — confirm the `TMap<FName,
   int32>::FindOrAdd` form resolves and the `+= 1` on the
   returned reference compiles.
6. **`EchoSaveGame.h` — `bool SpendScrip(int32 Amount, FString&
   OutReason);` as a `UFUNCTION(BlueprintCallable)`.** A
   non-const reference out-parameter — the standard Blueprint
   out-pin shape — but confirm UHT accepts the `FString&`
   without an explicit `UPARAM(ref)` annotation.
7. **`EchoGameMode.h` — `#include "EchoScripShop.h"` (which
   includes `EchoScripShopData.h`).** The game-mode header
   previously only forward-declared the shop's neighbours; the
   `EEchoScripPurchaseResult` return type must be a complete
   type for the `BuyScripItem` declaration. Confirm no include
   cycle: the shop header includes the data header only, and
   neither includes the game mode header, so the chain
   terminates.
8. **`EchoQuestDirector.h` — `UPROPERTY() TObjectPtr<
   UEchoScripShop> ScripShop` with only a forward declaration
   of `UEchoScripShop`.** The journal already does this for its
   `UObject` (sprint 36 #3, still open) — confirm UHT accepts
   the second forward-declared `UObject` the same way.
9. **`EchoQuestDirector.cpp` — `NewObject<UEchoScripShop>(
   this, TEXT("ScripShop"))` in `BeginPlay`.** `NewObject` with
   an explicit `FName` — the journal's creation is the
   in-module precedent (sprint 36 #5, still open); confirm the
   two-argument form (Outer, Name) is right for the second
   `UObject` created on the same actor.
10. **`EchoHUD.cpp` — `if (UEchoScripShop* Shop =
    GetScripShop())` in every shop getter.** An
    `if`-initializer with a pointer declaration — the journal
    getters already do this (sprint 36 #10, still open) — but
    confirm the `GetScripShop()` const call inside the const
    getter resolves (the HUD's `GetScripShop` is const, the
    director's is const).
11. **`EchoSaveLoader.cpp` — `Progress.Empty();` then a second
    `GetIntMap` into the same `TMap<FString, int32> Progress`
    for `scrip_purchases`.** Reusing the trial/anchor progress
    map variable for a third read — confirm the reuse compiles
    in the same function scope and the `Empty()` between reads
    is not flagged as dead code.
12. **`EchoHUD.h` — `EEchoScripPurchaseResult BuyScripItem(FName
    ItemId)` as a `UFUNCTION(BlueprintCallable)` returning a
    `UENUM` by value.** An enum return by value — the quest
    journal already returns `EEchoQuestStatus` by value from a
    `UFUNCTION` (sprint 36, the status getters) — confirm the
    shop's enum passes UHT the same way.

## 6. What is NOT yet in C++

- The UMG shop widget layout itself (`WBP_Shop` — no
  `menus.py` checklist exists for a shop screen) — a designer /
  laptop step. The hook is here: the open flag, the rows, the
  buy call with its refusal reasons, the balance, the last
  purchase, the counts, and all four events.
- Any mechanical item effect: no player-health system and no
  safehouse-upgrade system exist in Python or C++, so a
  bandage heals nothing and an extra cot upgrades nothing —
  the purchase + the record is the effect today (§2.3). When
  Hunter designs either system, it plugs into `BuyItem` after
  the record.
- The Python-side purchases field: **closed in code sprint 43**
  (`Docs/cpp-scrip-purchases-roundtrip.md`) — `game_state.py`
  now has the purchases field and `derive_scrip` returns earned
  minus spent, so a Python-format export keeps the record and a
  re-import keeps the balance. (Sprint-42 record, left as
  written: `game_state.py` had no purchases field and
  `derive_scrip` re-derived earned scrip, so a Python-format
  export lost the record and a re-import refunded spends.)
- The VO audio files — 263 beats / 527 lines scripted, none
  recorded (unchanged).
- The `M_SightOutline` material; the `P_Smoke` particle
  system; the `NS_Smoke` Niagara system; `M_EnemyFall`; the
  29 MRQ preset assets; the 4 LevelSequence assets; the
  geometry-collection assets; the `BP_Convoy` / `BP_RamCar` /
  helicopter meshes; the four tool `.ogg` files; the
  `M_ECHO_Mix` SoundMix asset; `M_RippleTear`;
  `NS_RotorWash`.
- The `WBP_HUD`, `WBP_SaveMenu`, `WBP_DialogueChoice`, and
  `WBP_PauseMenu` layouts (unchanged — still designer / laptop
  steps).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No
bundle built or uploaded — that needs Hunter's go.
