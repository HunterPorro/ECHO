# Hub Deepening 6 — Design Note

Sprint 3 of the sixth 10, Nov 22, 2026. Six new hub quests, six beats each,
one per timeline era (S0, S1a, S2, S3, S4, S5), each with a fictional
Lakemont giver and a consequence that shows in the present. Plus a small
hub-economy ledger (FAR scrip): the six new quests pay it, older quests
pay story only, and what it buys is recovery and safe-house upkeep —
no pay-to-win. No trial content, no fixed points, no rescues — Timeline
Sight is not used in this sprint at all.

## The six quests

| Quest | Era | Giver | The ask | The close (B6, present) |
|---|---|---|---|---|
| Q_S0_UNDERTAKER | S0 | Undertaker (Downtown) | Record the names | The ledger is still kept in S1 — the dead are still named |
| Q_S1A_CLOCKMAKER | S1a | Harbour Clockmaker (Harbor) | Wind the clock | The clock still ticks in S2 — the ferry still leaves on time |
| Q_S2_CAPTAIN | S2 | Ferry Captain (Harbor) | Cross the river | The crossing still runs in S3 |
| Q_S3_APPRENTICE | S3 | Print-Shop Apprentice (Downtown) | Set the type | The press still prints in S3a |
| Q_S4_ICEHOUSE | S4 | Icehouse Keeper (Riverside) | Cut the ice | The icehouse still cuts ice in S5 |
| Q_S5_DAUGHTER | S5 | Lighthouse Keeper's Daughter (Harbor) | Trim the wick | The log is still kept in S5 |

## Beat structure (same shape as deepening 5)

- **B1** — walk to the giver (objective trigger).
- **B2** — gather two items (checklist trigger, two objective triggers).
- **B3** — hold a quiet task (hold trigger, 5s).
- **B4** — wait out the patrol / ferry / van / boat (hold 5s).
- **B5** — talk to the giver (dialogue trigger, two options).
- **B6** — walk to the close (objective trigger, hub consequence).

## Choice rules

Every B5 dialogue option sets a real flag (like deepening 3, 4 and 5, NOT
tone-only): `undertaker_asked_dead`, `undertaker_asked_ledger`,
`clockmaker_asked_clock`, `clockmaker_asked_ferry`, `captain_asked_river`,
`captain_asked_curfew`, `apprentice_asked_type`, `apprentice_asked_paper`,
`icehouse_asked_ice`, `icehouse_asked_cold`, `daughter_asked_lamp`,
`daughter_asked_father`. Each flag is a memory the present carries; none
changes a trial outcome, a ripple, or a fixed point.

## Trust

Only one new chain is a FAR chain: the captain's (Q_S2_CAPTAIN, "FAR").
Max FAR trust rises by exactly 1, 22 → 23. All other new chains are
neutral. Trust-gated thresholds are unchanged.

## The two clockmakers (and the two ferrymen)

The harbour clockmaker (ferry office, S1a) is a different man from the
square clockmaker of Q_S5_CLOCK (S5): different clock, different era,
different voice ("Harbour Clockmaker" in the VO cast and the subtitle
speakers). The ferry captain is likewise a different man from the
ferryman of Q_S1_FERRY. The lighthouse keeper's daughter is the
daughter of the keeper of Q_S2_LIGHTHOUSE, not the keeper himself.

## Ambient and collectibles

- **8 new ambient encounters**, one per state (S0, S1, S1a, S2, S3, S3a,
  S4, S5), once per state, no quest, no timeline move, no FAR trust:
  Mourner, Ice Carter, Ferry Clerk, River Pilot, Print Runner, Safe House
  Nurse, Cold Store Clerk, Harbour Widow.
- **12 new collectibles**: 4 Echoes (undertaker's ledger, clockmaker's
  key, captain's manifest, daughter's logbook), 4 field notes (chapters
  P, 7, 12, E), 4 walk-and-talks (Dylan on the undertaker, Charlie on
  the clockmaker, Ava on the captain, FAR leader on the daughter).

## Economy ledger (`hub_economy.py`)

- Currency: FAR scrip, paper chits the safe house honours. Data-level
  only — no shop UI exists yet.
- Payouts: undertaker 40, clockmaker 30, captain 50, apprentice 20,
  icehouse 35, daughter 25 — **200 scrip total**. Every older hub quest
  pays 0 (story only), stated in the module so the total is auditable.
- What scrip buys (6 items, all within the 200 total): Bandage 15,
  Painkillers 25, Canned food 20 (recovery, used at the safe house);
  Extra cot 80, Blackout curtains 60, Radio battery 120 (safe-house
  upgrades). Most expensive item is 120, under the 200 total.
- No pay-to-win, validator-enforced: no item's effect promises trust,
  a timeline move, a ripple, a fixed point, or trial help; every item
  is kind "recovery" or "safehouse".

## VO

Six new B5 dialogues scripted in `vo_script.py` (12 lines, status
SCRIPTED, no recording). New cast speakers: Undertaker, Harbour
Clockmaker, Ferry Captain, Print Apprentice, Icehouse Keeper,
Keeper's Daughter.

## QA

Seven new cases, HD6-01 through HD6-07 (one per quest set, one per
era/FAR rule, one for choice effects, one for encounters, one for
collectibles, one for VO, one for the economy ledger), in
`Docs/qa-playtest.md` (473 cases total, all NOT RUN).

## Budget

Hub stage mock 1014 → 1128 actors (+42 quest triggers, +36 beat notes,
+36 checkpoint TargetPoints). Budget raised 1100 → 1250 on the
established precedent (1128/1100 left no headroom for the next sprint).

## What is NOT in this sprint

No 1939 Germany content. No rescues. No fixed-point touches. No new
trials, no new ending lenses, no save-system change, no shop UI.
No Timeline Sight beat (all six B3s are holds).
