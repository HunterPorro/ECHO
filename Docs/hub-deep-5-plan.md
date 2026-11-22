# Hub Deepening 5 — Design Note

Sprint 3 of the fifth 10, Nov 22, 2026. Six new hub quests, six beats each,
one per timeline era (S0, S1, S2, S3, S4, S5), each with a fictional
Lakemont giver and a consequence that shows in the present. No trial
content, no fixed points, no rescues — Timeline Sight is looking only.

## The six quests

| Quest | Era | Giver | The ask | The close (B6, present) |
|---|---|---|---|---|
| Q_S0_POSTMAN | S0 | Postman (Downtown) | Deliver the round | The round still runs in S1 — a letter still arrives |
| Q_S1_SEAMSTRESS | S1 | Seamstress (Riverside) | Mend the dress | The tailor shop's sign still hangs in S1a |
| Q_S2_LIGHTHOUSE | S2 | Lighthouse Keeper (Harbor) | Ready the lamp | The lamp still burns in S3 |
| Q_S3_RUNNER | S3 | Runner (Riverside) | Carry the messages | The route still runs in S3a |
| Q_S4_BOOKSELLER | S4 | Bookseller (Downtown) | Hide the books | The bookshop's door stays unlocked in S5 |
| Q_S5_BEEKEEPER | S5 | Beekeeper (Riverside) | Tend the hives | The hives stay on the roof in S5 |

## Beat structure (same shape as deepening 4)

- **B1** — walk to the giver (objective trigger).
- **B2** — gather two items (checklist trigger, two objective triggers).
- **B3** — hold a quiet task (hold trigger, 5s), except the lighthouse:
  its B3 is a **Timeline Sight** beat (hold 3s, looking only).
- **B4** — wait out the patrol / sweep / boat / van / bees (hold 5s).
- **B5** — talk to the giver (dialogue trigger, two options).
- **B6** — walk to the close (objective trigger, hub consequence).

## Choice rules

Every B5 dialogue option sets a real flag (like deepening 3 and 4, NOT
tone-only): `postman_asked_letters`, `postman_asked_route`,
`seamstress_asked_dress`, `seamstress_asked_thread`,
`lighthouse_asked_lamp`, `lighthouse_asked_sea`, `runner_asked_route`,
`runner_asked_codes`, `bookseller_asked_books`, `bookseller_asked_burned`,
`beekeeper_asked_bees`, `beekeeper_asked_honey`. Each flag is a memory
the present carries; none changes a trial outcome, a ripple, or a fixed
point.

## Trust

Only one new chain is a FAR chain: the runner's (Q_S3_RUNNER, "FAR").
Max FAR trust rises by exactly 1, 21 → 22. All other new chains are
neutral. Trust-gated thresholds are unchanged.

## Ambient and collectibles

- **8 new ambient encounters**, one per state (S0, S1, S1a, S2, S3, S3a,
  S4, S5), once per state, no quest, no timeline move, no FAR trust:
  Post Office Clerk, Tailor's Apprentice, Ferry Passenger, Lighthouse
  Watcher, Wall Runner, Safe House Cook, Bookshop Reader, Rooftop
  Gardener.
- **12 new collectibles**: 4 Echoes (postman's letter, tailor's
  thimble, lighthouse lens, honey jar), 4 field notes (chapters P, 7,
  12, E), 4 walk-and-talks (Dylan on the postman, Charlie on the
  seamstress, Ava on the lighthouse keeper, FAR leader on the
  beekeeper).

## VO

Six new B5 dialogues scripted in `vo_script.py` (12 lines, status
SCRIPTED, no recording). New cast speakers: Seamstress, Lighthouse
Keeper, Runner, Bookseller, Beekeeper (Postman was already in the cast).

## QA

Six new cases, HD5-01 through HD5-06, one per quest, in
`Docs/qa-playtest.md` (451 cases total, all NOT RUN).

## What is NOT in this sprint

No 1939 Germany content. No rescues. No fixed-point touches. No new
trials, no new ending lenses, no save-system change, no budget move
(hub stage stays inside its 1,100-actor budget: 1,014 actors).
