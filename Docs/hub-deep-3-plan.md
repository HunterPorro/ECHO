# Hub deepening 3 (Nov 21, 2026 — sprint 8 of the second 10)

Six more hub quests, one per timeline era, each 6 beats in the
deepened-lab shape (walk → checklist of 2 → hold/sight → stealth
hold → dialogue → walk close with a hub consequence). Same shape as
hub deepening 2, with one deliberate difference: **the six new B5
dialogues are NOT tone-only** — every option sets a flag the present
remembers, like the lab / FAR deepening 2 dialogues.

## The six quests

| Quest | Era | Giver | Close (B6) — the present remembers |
|---|---|---|---|
| Q_S0_BANNERS "The Banners" | S0 | Sign painter, Downtown plaza | The plaza still carries the gold banners in S1 |
| Q_S1_MARKET "The Morning Market" | S1/S1a | Stallholder, Riverside market | The stalls stay up in S1a |
| Q_S2_BRIDGE "The Bridge Keeper" | S2/S2a | Bridge keeper, Harbor bridge | The bridge lamp still burns in S3 |
| Q_S3_WIRE "The Wire" | S3/S3a | FAR wire-runner, Riverside wall | The wire still runs along the wall in S3a; FAR trust +1 |
| Q_S4_SHOP "The Corner Shop" | S4 | Shopkeeper, Riverside corner shop | The shop door stays unlocked in S5 |
| Q_S5_ARCHIVE "The Archive" | S5 | Archivist, Riverside archive | The files stay on the shelf in the reset hub |

All six givers are fictional Lakemont residents. No quest touches a
fixed point, saves Isabella, or rewrites the timeline. Q_S4_SHOP.B3
uses Timeline Sight on the shop (the shop, whole, in S2) — looking
only, like the Q_S4_WINDOW sight in hub deepening 2.

## Dialogue choices (real flags, not tone-only)

Every B5 dialogue has 2 options, each with a `CHOICE_EFFECTS`
entry and a follow-up line:

- Q_S0_BANNERS.B5: `ask_colour` → `banners_asked_colour`, `thank` → `banners_thanked_painter`
- Q_S1_MARKET.B5: `haggle` → `market_haggled`, `pay_full` → `market_paid_full`
- Q_S2_BRIDGE.B5: `ask_lamp` → `bridge_asked_lamp`, `help` → `bridge_carried_oil`
- Q_S3_WIRE.B5: `run_it` → `wire_ran_it`, `watch` → `wire_watched_street`
- Q_S4_SHOP.B5: `buy` → `shop_bought_candles`, `promise` → `shop_promised_return`
- Q_S5_ARCHIVE.B5: `ask_ledger` → `archive_asked_ledger`, `ask_file` → `archive_asked_file`

The WIRE B3 beat claims FAR trust +1 (trust is per quest, not per
beat), so the B5 effects are story flags only — no double trust.
Max FAR trust is now **20** (was 19). The trust-gated dialogue
thresholds (RECRUIT 2, RESCUE 3) are unchanged and still reachable.

## Eight new ambient encounters (42 total)

One per era, once per state, no quest, no timeline move, no FAR
trust, two lines each: the Sign Painter (S0), the Market Crier
(S1), the Ferry Singer (S1a), the Bridge Lamp (S2), the Radio
Listener (S3), the Night Watch (S3a), the Reader (S4), the
Returner (S5). No new AMBIENT_NPCS roster entries (same as hub
deepening 2 — the roster stays at 7).

## Twelve new collectibles (`HUB3_` in `collectibles.py`)

4 Echoes (gold banner scrap, market coin, bridge lamp wick, shop
candle stub), 4 field notes (sign, market, bridge, archive — chapter
unlocks P / 7 / 12 / E, like the HUB2 notes), 4 walk-and-talks
(Dylan/plaza S0, Charlie/market S1a, Ava/bridge S2a, FAR leader/
archive S5). Conversation states avoid S1 — the `_collectibles`
S1 conversation list is pinned exactly, and the new S0-only painter
talk is now the only conversation available in S0 (the validator
pins that explicitly instead of assuming S0 is empty).

## Counts after this sprint

- Campaign **718 beats** (754 in the data with the 36 Rivers
  interludes), **866 triggers**, **59 quests** (39 hub + 20
  historic), **194 quest beats**, **257 quest triggers**
- **164 dialogue beats / 332 options**, **181 subtitled**, **169 VO
  beats / 339 lines** (all scripted, none recorded), cast 61 names
- **42 ambient encounters**, journal **55 Echoes / 10 Ledger /
  44 journals / 58 conversations**
- Hub mock **786 actors** (672 at `e29f74a`; +114: 42 triggers +
  36 beat notes + 36 checkpoint TargetPoints), budget 750 → 850
- QA cases HD3-01–HD3-06 in `Docs/qa-playtest.md`, all NOT RUN;
  299 distinct QA cases total, all NOT RUN

## What still needs the laptop

Everything in this sprint is data + Python, like the rest of the
build: no Unreal run, no PIE, no in-engine screenshot. The new
quests, encounters, and collectibles need PIE on `L_Hub_Lakemont`
(HD3-01–HD3-06), and the hub mock's 786 actors need a real editor
load to confirm the budget holds in-engine.
