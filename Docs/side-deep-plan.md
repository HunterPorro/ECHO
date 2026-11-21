# ECHO — Side deepening: Q_LAB_HARBOR, Q_LAB_CAMPUS, Q_FAR_CONVOY (Nov 21, 2026)

Three hub quests deepened from 3 beats to 6 each (+9 beats, 95 quest
beats total). Same pattern as the H6–H10 labs/FAR deepening
(Q_LAB_POWER, Q_LAB_GHOST, Q_FAR_RADIO, Q_FAR_WALL): the new beats
extend the existing chain in `quest_beats.py` (in order — the quest
director only offers the next beat), every new trigger is a real
trigger in hub bounds, every new dialogue beat is subtitled and
VO-covered through the shared tables, and each close (B6) carries a
hub consequence in `HUB_CONSEQUENCES` (7 total now). Nothing here
has been played in Unreal — validators only.

> Follow-up: the last three 3-beat chains (Q_LAB_COURIER,
> Q_LAB_MEDIC, Q_FAR_POSTERS) were deepened the same way in
> `Docs/side-deep-2-plan.md` (Nov 21, 2026): 3 → 6 beats each,
> 104 quest beats total, 10 hub consequences. No 3-beat hub quest
> chain remains.

## Q_LAB_HARBOR — the pier lab (S3/S3a, invented)

Still flagged `"invented": True` in `quests.py` — an invented
Rivers side lab, NOT a Hunter-approved target (fictional Lakemont
only, same as Q_LAB_CAMPUS).

| Beat | What | Mechanic |
|---|---|---|
| B1 | Reach the pier lab | walk (existing) |
| B2 | Cut the lock | hold 5 s (existing) |
| B3 | Take the samples | collectible (existing) |
| B4 | The Pier Watch | stealth: hold 5 s while the patrol passes |
| B5 | The Harbor Contact | dialogue: pay the dockworker / warn him (tone-only) |
| B6 | Out in the Dark | walk |

Hub consequence (B6): "Harbor lab dark in S4: the pier warehouse
stays shut in the hub."

## Q_LAB_CAMPUS — the sealed lab (S4, invented)

Still flagged `"invented": True` — same rule as above.

| Beat | What | Mechanic |
|---|---|---|
| B1 | Reach the campus gate | walk (existing) |
| B2 | Take 2 record samples | checklist (existing) |
| B3 | Burn the records | hold 5 s (existing) |
| B4 | Past the Spiders | stealth: hold 5 s while the spider sweeps |
| B5 | The Archivist | dialogue: ask what the records were for / ask her to leave (tone-only) |
| B6 | The Archive, Empty | walk |

Hub consequence (B6): "Campus records gone in S5: the archive shelf
is empty in the reset library."

## Q_FAR_CONVOY — the convoy route (S3/S3a)

An original FAR quest (not invented). The deepening is branch-safe
by design: B4–B6 name no branch flag and read none, so the chain
plays the same after EITHER B2 branch (ambush or sabotage — the
game's first real branch, unchanged).

| Beat | What | Mechanic |
|---|---|---|
| B1 | Scout the route | checklist, 3 checkpoints (existing) |
| B2 | Ambush or Sabotage | dialogue: the choice is the beat (existing) |
| B3 | The Supplies | walk (existing) |
| B4 | The Second Run | hold 10 s: watch the road one more night |
| B5 | The Manifest | collectible (mesh `Q_ConvoyManifest`) |
| B6 | The Report | walk |

Hub consequence (B6): "Convoy route quiet in S3a: the north road
stays empty in the hub."

## What is NOT in this pass

- No new quests, no new maps, no new assets. The two new lab
  dialogues are tone-only by design (like Q_LAB_GHOST.B5): no choice
  effects, no flags — the validator enforces that.
- No change to FAR trust math (trust is per quest, not per beat —
  the B6 on_done lines claim no trust increment).
- Q_LAB_COURIER and Q_LAB_MEDIC are still 3-beat chains; Q_FAR_POSTERS
  is still 3 beats. The next deepening pass, if Hunter wants one,
  takes those three.
- The other two invented labs stay invented: nothing here asks Hunter
  to approve them, and nothing in the deepening presents them as his.
