# Hub Deepening 4 — plan (Nov 22, 2026, sprint 7 of the third 10)

Six more hub quests, one per timeline era, in the deepened-lab shape
(walk → checklist of 2 → hold/sight → stealth hold → dialogue → walk
close with a hub consequence). Same shape as hub deepening 3: every B5
dialogue option sets a real flag (NOT tone-only), and the six new B5
dialogues are scripted in `vo_script.py` (12 lines, no recording).

## The six quests

| Quest | Era | Giver | Where | Chain | Consequence (B6) |
|---|---|---|---|---|---|
| Q_S0_FLOWERS "The Flowers" | S0 | Florist | Plaza stall (1500, 2200) | World | Bouquet on the gala table in S0; a white lily is still pressed in the book in S1 |
| Q_S1_PHOTOS "The Photographs" | S1 | Photographer | Darkroom (-500, 2500) | World | Print pinned at the market stall in S1; a copy still hangs in the darkroom in S1a |
| Q_S2_DOCTOR "The Doctor" | S2 | Doctor | Harbour clinic (-1000, -1500) | World | Clinic door open in S2; the lamp is still lit in the window in S3 |
| Q_S3_BAKER "The Baker" | S3 | Baker | Riverside bakery (2200, 0) | FAR | Loaves at the safe house in S3; the bakery's oven is still warm in S3a. FAR trust +1 on completion |
| Q_S4_GARDENER "The Gardener" | S4 | Gardener | Riverside garden (-2500, 1500) | World | Garden gate open in S4; a seedling still grows in the window box in S5. B3 is Timeline Sight on the garden — looking only, like Q_S4_SHOP B3 |
| Q_S5_CLOCK "The Clock" | S5 | Clockmaker | Downtown tower (-1600, 2200) | World | Clock face lit in S5; the city keeps its time again |

All givers are fictional Lakemont residents. No quest touches a fixed
point, moves the timeline, or changes a trial outcome. The baker is
the only FAR chain quest of the six, so completing it raises max FAR
trust 20 → 21 (a FAR-chain quest grants +1 on completion; the +2
quests are RADIO / CONVOY / WALL only). Trust-gated thresholds are
unchanged.

## Ambient encounters (8 new, 50 → 58)

One per era, once per state, no quest, no timeline move, no FAR trust:

- Flower Seller (S0, Downtown plaza), Darkroom Boy (S1, Downtown),
  Ferryman's Wife (S1a, Harbor), Clinic Nurse (S2, Harbor),
  Baker's Boy (S3, Riverside), Wall Watcher (S3a, Downtown),
  Rooftop Lookout (S4, Downtown), Clockmaker's Apprentice (S5, Downtown).

## Collectibles (12 new, `HUB4_`)

- 4 Echoes: white lily (S1), gala photo (S1a), clinic bandage (S3),
  clock key (S5).
- 4 field notes, unlocking per chapter P / 7 / 12 / E, like the HUB3
  notes.
- 4 walk-and-talks: Dylan/florist (S0), Charlie/photographer (S1a),
  Ava/doctor (S2a), FAR leader/clockmaker (S5). S1 avoided — the S1
  conversation list is pinned exactly.

## Counts after this sprint (all re-measured, not added)

824 campaign beats (868 in the data with 44 Rivers), 988 triggers,
70 quests (45 hub + 25 historic), 230 quest beats, 299 quest
triggers, 196 dialogue beats / 396 options, 213 subtitled, 201 VO
beats / 403 lines, 58 ambient encounters, journal 64 Echoes /
10 Ledger / 53 journals / 68 conversations, hub mock 900 actors
(budget 950; live `mock_run.py hub`: 299 TriggerBox + 242 TargetPoint
+ 230 Note + 122 StaticMeshActor + 4 PointLight + 1 PlayerStart +
1 SpotLight + 1 DirectionalLight, 0 failures). Full-campaign walk
190 beats, ending The Witness (unchanged — no new Josh beats, no new
lenses). QA cases HD4-01–HD4-06 added, all NOT RUN — 367 distinct QA
cases, all NOT RUN.

## What was NOT built here

- No new maps, no new lighting entries (hub quest beats have no
  `lighting.py` BEAT_LIGHTS entries, same as deepening 2 and 3).
- No new combat, traversal, puzzles, cinematics, or ending lenses.
- No 1939 Germany content. No save-Ava / save-Isabella branching.
- No VO recorded (scripted only, as always).
