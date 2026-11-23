# ECHO C++ — the Python-side scrip purchases field (ECHO-CODE-43)

Code sprint 43, Nov 23, 2026. The Python-side scrip purchases
field — the follow-up sprint 42 named in `Docs/cpp-scrip-shop.md`
§2.5: the shop's `ScripPurchases` round-tripped in the UE JSON
sidecar only, the Python-format export wrote no purchases field,
and a re-import re-derived earned scrip — refunding spends. This
sprint closes that gap: the purchases field exists in the Python
save, the derived balance subtracts what was spent, the converter
carries the field both ways, the C++ Python-save writer writes
it, and the C++ loader derives the balance when a loaded file
carries no `scrip` field — so a Python export and re-import keeps
the purchases and the balance.

**Status: written and validator-checked, NOT compiled.** There is
no Unreal toolchain on this VM, so nothing here has been through
UBT/UHT. The first compile happens on Hunter's laptop — see
"Lines to check first" below (§5).

**Current state:** 124 total commits (123 Cooper + Hunter's
initial repo commit), tree clean, `Source/ECHO/` 73 headers / 73 sources. No gameplay counts changed (a save-format + wiring
sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers,
97 quests (57 hub + 40 historic), 634 quest beats, 72 encounters,
14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors,
258 dialogue beats, 520 QA cases all NOT RUN. The shop catalog
is still 6 items; lifetime scrip payout is still 200; the most
expensive item is still 120.

## 1. Files

| File | What it is |
|---|---|
| `Content/Python/echo_kit/game_state.py` | `scrip_purchases` on `GameState` — `to_dict` / `from_dict` / `validate_save_dict` — plus the `scrip_balance` property |
| `Content/Python/echo_kit/hub_economy.py` | `spent_scrip(purchases)` — price x count per item |
| `Content/Python/echo_kit/save_convert.py` | `derive_scrip` is now earned minus spent; `UE_KEYS` gains `scrip_purchases`; `python_to_ue` / `round_trip` / `write_python_save_mirror` carry the field; the sample save buys two bandages |
| `Source/ECHO/Private/EchoSaveLoader.cpp` | `BuildPythonSaveObject` writes `scrip_purchases`; `DeriveScripBalance` + the derive-when-absent in `LoadFromJsonString`; the `PythonIntObjectFields` serializer rule for nested integer values |
| `Source/ECHO/Public/EchoSaveGame.h` | `ScripPurchases` comment corrected (the field is no longer sidecar-only) |
| `Source/ECHO/Public/EchoScripShop.h` | Stale "Python has no purchases field / refunding spends" comment corrected |
| `Source/ECHO/Public/EchoSaveLoader.h` | Header comment: `scrip_purchases` is stored in both formats; the loader derives `scrip` when absent |
| `Content/Python/echo_kit/cpp_validate.py` | New `validate_scrip_purchases_roundtrip_classes()` section + the test hooks |
| `Docs/cpp-scrip-shop.md` | §2.5 / §6 gap marked closed (the sprint-42 record itself untouched) |
| `Docs/cpp-save-converter.md` | Field map + derived-field table + round-trip pin updated for the new field |
| `Docs/cpp-pause-savewriter.md` | Payload key list gains `scrip_purchases` |
| `Docs/cpp-module.md` | Ticket ECHO-CODE-43 marked done |

No new placed actor, no new class, no new generated table: the
shop, the save, and the loader already existed — this sprint
wires the field through them.

## 2. The field rules, exactly

### 2.1 The Python save owns the purchases now

`GameState.scrip_purchases` is a plain dict, item id -> times
bought, the same shape as the C++ `Save->ScripPurchases`
(`TMap<FName, int32>`):

- **`to_dict` writes it.** `"scrip_purchases":
  dict(self.scrip_purchases)` sits in the payload between
  `dialogue_log` and `ngplus`, so the checksum covers it
  automatically — `_save_checksum` hashes the whole payload
  without the checksum field, and the new field is part of
  that payload. A file whose purchases were tampered with
  fails the checksum the same way a tampered chapter would.
- **`from_dict` reads it tolerantly.** A missing field is a
  legacy (pre-sprint-43) save and loads as zero purchases —
  the tolerant-load contract, the same as the rest of save v6
  (no version bump: `SAVE_VERSION` stays 6). A present field
  is read the way the C++ loader's `GetIntMap` reads it:
  integer / float counts are kept (coerced to `int`, clamped
  at 0), non-numeric counts are dropped, and a `NaN` / `inf`
  count is dropped instead of raising — tolerant load never
  crashes on a hand-edited file. Unknown item ids are KEPT:
  the shop refuses them as `UnknownItem`, so a round-trip
  never loses a record this build does not recognise.
- **`validate_save_dict` validates it strictly.** A present
  field must be an object of non-negative integers (booleans
  excluded — `True` is an `int` in Python and must not pass
  as a count of 1); an unknown item id is tolerated, only the
  counts are checked. The rule matches
  `save_convert.validate_ue_dict`'s trial / anchor progress
  check. A missing field is not an error — legacy saves
  validate clean.
- **`GameState.scrip_balance`** is the Python-side read of the
  balance: `derive_scrip(self.quests_done,
  self.scrip_purchases)`, a lazy import of `save_convert`
  (which imports `game_state`, so a top-level import would be
  circular). The Python directors have no shop, so nothing
  here spends — the balance is derived, not stored.

### 2.2 The balance is earned minus spent, never below zero

`derive_scrip(quests_done, scrip_purchases=None)` in
`save_convert.py` is now the balance, not the earned total:

```
earned = sum(PAYOUTS[q] for q in quests_done)        # 200 max
spent  = spent_scrip(scrip_purchases)                # price x count
balance = max(0, earned - spent)
```

`hub_economy.spent_scrip` sums price x count over the
purchases; unknown ids are ignored (a purchase this build
does not know cannot be priced), negative counts clamp at 0,
non-integer counts are dropped — the same tolerant rules the
C++ loader applies. The second argument is optional: a caller
with no purchase record (a legacy save, or a pre-sprint-43
call site) gets the earned total, exactly what the old
one-argument `derive_scrip` returned — no call site breaks.

The clamp is the same rule as the C++ side's
`SpendScrip` backstop (`Max(0, ...)`): a save whose purchases
somehow cost more than its quests ever paid reads a balance
of 0, never a negative one. Overspending cannot happen through
the shop (the buy refuses first), so a clamped balance only
ever appears on a hand-edited or cross-version save — and it
loads instead of crashing.

### 2.3 The converter carries the field both ways

- `UE_KEYS` gains `"scrip_purchases"`. It is a Python key too,
  so it sits in `UE_KEYS` but NOT in `DERIVED_FIELDS` — the
  four derived fields are still only `ending_lenses_earned`,
  `trial_progress`, `anchor_progress`, and `scrip`.
- `python_to_ue` puts `"scrip_purchases":
  dict(gs.scrip_purchases)` in the UE payload and derives
  `scrip` as `derive_scrip(gs.quests_done,
  gs.scrip_purchases)` — earned minus spent.
- `ue_to_python` needs no change: it strips the checksum, the
  slot name, and the four derived fields, and
  `scrip_purchases` is none of those, so it passes through to
  `from_dict` and `to_dict` writes a clean Python save.
- `round_trip` compares `"scrip_purchases"` as a core field
  now: Python -> UE -> Python must preserve the map exactly.
- `validate_ue_dict` checks `scrip_purchases` in the same
  progress-fields loop as `trial_progress` /
  `anchor_progress`: an object of non-negative integers.
- `write_python_save_mirror` (the Python mirror of
  `WritePythonSave`) builds the field into its payload, so
  the writer-mirror checks cover it — including the bare-int
  rule in §2.4.

The sample save (`build_sample_save`) now buys two bandages
(`{"item_bandage": 2}`, 30 spent) against 70 earned, so the
round-trip pin reads **scrip 40 (70 earned − 30 spent)** and
**`scrip_purchases == {"item_bandage": 2}`** — the old pin
(scrip 70 = 40 + 30) was the earned-only number, and is gone.

### 2.4 The checksum covers the new field — and the counts are bare integers

The checksum rule is unchanged: SHA-256, first 16 hex, over
the canonical JSON of the payload without the checksum field
(`json.dumps(payload, sort_keys=True, separators=(",", ":"))`
on the Python side). The new field is inside that payload, so
a file written by `WritePythonSave` verifies in
`game_state.validate_save_dict` with zero errors — the
existing checksum tests prove it, because the sample save now
carries purchases and `validate_cpp_writer_mirror` checks (c)
canonical byte-equality, (e) zero validation errors, and (g)
a `from_dict` load of the mirror-written file.

The one real trap this sprint found is in the C++ writer.
`FJsonValueNumber` stores doubles, so the C++ canonical
serializer writes a nested number through `FormatPythonFloat`
— `2.0` for the value 2 — while Python's `json.dumps` writes
the int `2`. Before this sprint there was no nested number in
the Python payload to trip on (choices are strings, dialogue
entries are strings + a bool), and the old comment in
`AppendCanonicalValue` said so. `scrip_purchases` is the
first nested integer, so the serializers gain the
`PythonIntObjectFields` rule: an object field named in that
set (`scrip_purchases`) has its numeric values written with
`FString::FromInt(RoundToInt(Number))` — the same rule as
`PythonIntFields` at the root, extended one level down.
`AppendCanonicalObject` / `AppendPrettyObject` take a
`bIntValues` flag (default `false`); the object loop decides
by field name and recurses with the flag set. The Python
mirror already wrote nested ints correctly (`str(2)`), so
`validate_cpp_writer_mirror` check (h) pins the rule on the
mirror side: the canonical JSON must contain
`"item_bandage":2`, never `2.0`.

`VerifySaveChecksum` benefits from the same rule in reverse:
a Python-written file's `"item_bandage":2` parses to the
double 2.0 and canonicalizes back to `2`, so the stored
checksum verifies.

### 2.5 The C++ loader derives the balance when the field is absent

`LoadFromJsonString` already read `scrip_purchases` (sprint
42). What it did not do was the balance: a Python-format save
carries no `scrip` field, so `Save->Scrip` loaded as 0 — the
refund, in C++ form. Now the load records whether the `scrip`
field was present (`bHasScripField`) and, when it was not,
derives the balance after `scrip_purchases` is read:

```cpp
if (!bHasScripField)
{
    Save->Scrip = DeriveScripBalance(Save);
}
```

`DeriveScripBalance` (file-local in `EchoSaveLoader.cpp`)
mirrors `derive_scrip` exactly: earned is the quest table's
`ScripPayout` summed over `QuestsDone`
(`FEchoQuestData::FindQuest` — null for an unknown quest,
which pays 0); spent is the shop catalog's `Price` times the
count (`FEchoScripShopData::FindItem` — null for an unknown
item, which prices at 0); the result is `Max(0, Earned -
Spent)`. A UE JSON always carries `scrip`
(`SaveToJsonString` writes it), so the derivation only ever
runs on Python-format files — the sidecar load is untouched,
and the save menu's `LoadSlot` path (which loads the slot's
JSON file, whichever format was last written to it) now
restores the right balance either way.

The game mode's dual-format save is the other half of the
wire-up and needed no change: `SaveToSlot` writes the USaveGame
slot + the UE JSON sidecar (balance + purchases), and
`WritePythonSaveToSlot` writes the Python format to the same
slot path (purchases + derived balance on re-import). The
shop's `BuyItem` path already writes `ScripPurchases` on the
C++ save; after this sprint a Python export and re-import
keeps the purchases and the balance.

## 3. Wiring

| Piece | Call |
|---|---|
| Python save | `GameState.scrip_purchases` — `to_dict` writes it, `from_dict` reads it tolerantly, `validate_save_dict` checks it, `scrip_balance` derives the balance |
| Python economy | `hub_economy.spent_scrip(purchases)` — the spend half of the balance |
| Converter | `derive_scrip(quests_done, scrip_purchases)` — earned minus spent, never below zero; `UE_KEYS` gains the field; `python_to_ue` / `round_trip` / `write_python_save_mirror` carry it |
| C++ writer | `BuildPythonSaveObject` writes `scrip_purchases` via `NameIntMap` (sorted keys, like the sidecar) |
| C++ serializers | `PythonIntObjectFields` (`scrip_purchases`) + the `bIntValues` flag — nested counts write as bare integers in both the canonical (checksum) and pretty (file) forms |
| C++ loader | `LoadFromJsonString` derives `Save->Scrip` via `DeriveScripBalance` when the file carries no `scrip` field (Python-format files only) |
| C++ validation | `ValidateJsonString` already validated `scrip_purchases` (sprint 42 — the field was in its progress-fields list); no change needed there |

## 4. Validation

`cpp_validate.py` gains `validate_scrip_purchases_roundtrip_classes()`,
hooked into `main()` after `validate_scrip_shop_classes()`
and before `validate_banned_patterns()`. It checks:

- The Python files: `scrip_purchases` in `game_state.py`
  (`to_dict` / `from_dict` / `validate_save_dict` / the
  `scrip_balance` property), `spent_scrip` in
  `hub_economy.py`, `derive_scrip`'s two-argument form and
  the `max(0, earned - spent)` rule in `save_convert.py`,
  `scrip_purchases` in `UE_KEYS` and outside
  `DERIVED_FIELDS`, `python_to_ue` carrying the field,
  `round_trip` comparing it, the sample's two bandages, and
  `write_python_save_mirror` carrying it.
- The C++ files: `BuildPythonSaveObject` writing the field,
  the `PythonIntObjectFields` set + the `bIntValues` threading
  in both serializers, the `DeriveScripBalance` helper +
  the derive-when-absent in `LoadFromJsonString`, and the
  corrected comments in `EchoSaveGame.h` /
  `EchoScripShop.h` / `EchoSaveLoader.h` (no stale "Python has
  no purchases field" / "sidecar only" / "refunding spends"
  wording remains in the source).
- **Test hook 1 — the round-trip, executed.** The sample save
  (70 earned, two bandages) round-trips Python -> UE ->
  Python with zero diffs including `scrip_purchases`, the UE
  `scrip` reads 40, and the UE dict validates clean.
- **Test hook 2 — C++ -> Python -> C++, simulated.** A UE
  dict with `scrip` 40 and `scrip_purchases`
  `{"item_bandage": 2}` converts to Python and back: the
  purchase map has zero diffs and the balance reads 40 both
  ways.
- **Test hook 3 — legacy + overspend + bad counts.** A save
  dict without the field loads as zero purchases with the
  balance equal to earned (70); purchases costing more than
  earned clamp the balance at 0, never negative; a negative
  count is clamped to 0 on load and flagged by validation; a
  non-object field is flagged; an unknown item id is ignored
  for spend but kept in the record.
- **Test hook 4 — the checksum.** The mirror-written file
  (sample save, purchases included) passes
  `validate_save_dict` with zero errors, its checksum equals
  Python's own `to_dict` checksum for the same payload, and
  its canonical JSON writes the count as the bare integer
  `"item_bandage":2`.
- The doc pins (6 items, 200, 120, `ECHO-CODE-43`,
  `scrip_purchases`, `derive_scrip`, `spent_scrip`,
  `DeriveScripBalance`, `PythonIntObjectFields`,
  `bHasScripField`, `BuildPythonSaveObject`, and the
  not-yet-in-C++ list), and the closed-ticket check (no TODO
  `(ECHO-CODE-43)` in `Source` or the doc).

`cpp_validate.py` passes, as do `echo_validate.py`,
`intro_validate.py`, `campaign_walk.py`, and `mock_run.py`
(`py_compile` on every touched Python file first). The campaign
walk is unaffected: it completes quest beats through the Python
directors, and no C++ shop state changes the walk.

## 5. First compile (Hunter's laptop)

1. Pull all 124 local commits (the Nov 22 bundle covers only
   through the third batch — a fresh bundle is due, on
   Hunter's go).
2. Open `ECHO.uproject` in Unreal 5.8, generate project files,
   compile the `ECHOEditor` target.
3. Work the list below top-down — it is the sprint-43 addition
   to the consolidated first-compile list in
   `Docs/cpp-compile-readiness-4.md` §4 (that list still stands
   for everything before this sprint).
4. Only after a successful compile + PIE movement test, switch
   `Config/DefaultEngine.ini` `GlobalDefaultGameMode` to
   `/Script/ECHO.EchoGameMode` (the template Blueprint stays
   the fallback until then).
5. PIE-test the round-trip: place an `AEchoQuestDirector` in the
   hub level, load a save at S1 with 40 scrip (complete
   `Q_S0_UNDERTAKER`), buy two bandages (`BuyScripItem("item_bandage")`
   twice — balance 10, count 2). Call
   `WritePythonSaveToSlot("slot_1")` — the slot file must
   contain `"scrip_purchases": {"item_bandage": 2}` with the
   count as a bare integer (not `2.0`), and the file must pass
   `python3 -m echo_kit.save_convert --round-trip` on it with
   zero diffs. Load the slot back through the save menu —
   `ScripPurchases["item_bandage"]` must still read 2, and
   `Scrip` must read 10 (derived: 40 earned − 30 spent), not
   0 and not 40. Then delete the slot file's `scrip` line by
   hand (a Python-format file has none) and load it again —
   the balance must still derive to 10. Finally, convert the
   slot file with `python3 -m echo_kit.save_convert --to-ue`
   and check its `scrip` reads 10 and its `scrip_purchases`
   reads `{"item_bandage": 2}`.

### Lines to check first

The lines the author is least sure will compile in UE 5.8.
Check these first when UBT/UHT reports an error.

1. **`EchoSaveLoader.cpp` — the new includes
   (`EchoQuestData.h`, `EchoScripShopData.h`).** Both are
   data headers (no game-mode / loader includes), so the
   chain terminates — but confirm no include cycle: the
   loader is included by the game mode and the save menu,
   and neither data header may pull the loader back in.
2. **`EchoSaveLoader.cpp` — `const TSet<FString>
   PythonIntObjectFields = {TEXT("scrip_purchases")};` in
   the anonymous namespace, defined before the serializer
   functions that reference it.** A `TSet` with a braced
   initializer at namespace scope — confirm the initializer
   form resolves (the `PythonIntFields` set below it uses
   the same form, sprint 13 #2, still open).
3. **`EchoSaveLoader.cpp` — the new `bool bIntValues =
   false` default parameter on `AppendCanonicalObject` /
   `AppendPrettyObject`.** Default arguments on functions
   in an anonymous namespace — confirm UBT accepts them,
   and that the two existing call sites inside
   `AppendCanonicalValue` / `AppendPrettyValue` (which pass
   four / five arguments) still resolve to the default.
4. **`EchoSaveLoader.cpp` — the int-object branch calling
   `AppendCanonicalObject(Out, ChildObject ? *ChildObject :
   nullptr, TSet<FString>(), false, true)` with five
   arguments.** The explicit `TSet<FString>()` temporary
   for the root-int-fields parameter — the same shape the
   `EJson::Object` case in `AppendCanonicalValue` already
   uses with four arguments — confirm the five-argument
   form resolves.
5. **`EchoSaveLoader.cpp` — `Value->TryGetObject(
   ChildObject)` with `const TSharedPtr<FJsonObject>*
   ChildObject = nullptr`.** The const-pointer out-param
   spelling — the same call already exists in
   `AppendCanonicalValue`'s `EJson::Object` case (sprint 4
   #2, still open) — confirm the second use in the object
   loop compiles the same way.
6. **`EchoSaveLoader.cpp` — `DeriveScripBalance`: `const
   FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(
   QuestId);` and `const FEchoScripShopItem* Item =
   FEchoScripShopData::FindItem(Pair.Key);`.** Static
   accessors returning pointers into generated tables —
   confirm the `FindQuest` / `FindItem` names resolve from
   this translation unit (both are declared static in
   their headers) and that `TMap::Find` returning null for
   an unknown id is the behaviour (the quest table's
   `FindQuest` is `GetQuests().Find(QuestId)`).
7. **`EchoSaveLoader.cpp` — `for (const TPair<FName,
   int32>& Pair : Save->ScripPurchases)` ranging over the
   save's `TMap<FName, int32>`.** Range-for over a `TMap`
   with a `const TPair&` — the quest director already
   ranges `TMap`s this way; confirm the const iteration
   compiles in this function.
8. **`EchoSaveLoader.cpp` — `bool bHasScripField = false;`
   declared mid-function in `LoadFromJsonString`, set
   inside the `TryGetNumberField` arm, read after the
   purchases block.** A bool declared between two existing
   blocks — confirm no shadowing: there is no other
   `bHasScripField` in the function, and the derive call
   sits after `ScripPurchases` is populated.
9. **`EchoSaveLoader.cpp` — `Save->Scrip =
   DeriveScripBalance(Save);` calling a file-local
   (anonymous-namespace) helper from a member function
   defined later in the same translation unit.** The helper
   is defined before `LoadFromJsonString`, so the call
   resolves — confirm the anonymous-namespace lookup works
   from the `UEchoSaveLoader::` member-function scope.
10. **`EchoSaveGame.h` / `EchoScripShop.h` /
    `EchoSaveLoader.h` — comment-only changes.** No
    declarations moved; confirm nothing in the headers
    changed shape (the validator checks the new wording is
    present and the old "sidecar only" wording is gone).

## 6. What is NOT yet in C++

- The UMG shop widget layout itself (`WBP_Shop` — no
  `menus.py` checklist exists for a shop screen) — a designer /
  laptop step. The hook is here: the open flag, the rows, the
  buy call with its refusal reasons, the balance, the last
  purchase, the counts, and all four events.
- Any mechanical item effect: no player-health system and no
  safehouse-upgrade system exist in Python or C++, so a
  bandage heals nothing and an extra cot upgrades nothing —
  the purchase + the record is the effect today (§2.3 of
  `Docs/cpp-scrip-shop.md`). When Hunter designs either
  system, it plugs into `BuyItem` after the record.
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
