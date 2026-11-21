# ECHO — Side deepening 2: Q_LAB_COURIER, Q_LAB_MEDIC, Q_FAR_POSTERS (Nov 21, 2026)

The last three 3-beat hub quests deepened from 3 beats to 6 each
(+9 beats, 104 quest beats total). Same pattern as the first side
deepening (`Docs/side-deep-plan.md`: Q_LAB_HARBOR, Q_LAB_CAMPUS,
Q_FAR_CONVOY): the new beats extend the existing chain in
`quest_beats.py` (in order — the quest director only offers the
next beat), every new trigger is a real trigger in hub bounds,
every new dialogue beat is subtitled and VO-covered through the
shared tables, and each close (B6) carries a hub consequence in
`HUB_CONSEQUENCES` (10 total now). Nothing here has been played in
Unreal — validators only.

These three are original quests (from the §8 build), not invented
labs: no `"invented"` flag applies. The `objectives` lists in
`quests.py` stay at the original 3, as in the first deepening —
the beat chain is the playable truth, the objectives list is the
quest-giver's summary.

## Q_LAB_COURIER — the courier route (S1/S1a/S1b/S2)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Follow the courier from the bodega | follow checklist (existing) |
| B2 | Photograph the lab door | hold 2 s (existing) |
| B3 | Deliver the photos to the FAR contact | walk (existing) |
| B4 | The Second Courier | stealth: hold 5 s while the courier's replacement passes |
| B5 | The Doorman | dialogue: pay the doorman / warn him (tone-only) |
| B6 | The Route Is Burned | walk: report to the FAR contact |

Hub consequence (B6): "Courier route burned in S2a: the service
door stays shut in the hub."

## Q_LAB_MEDIC — the medic (S1b/S2/S2a)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Reach the lab service entrance at night | stealth hold 3 s (existing) |
| B2 | Escort the medic out | escort checklist (existing) |
| B3 | Deliver the trial records to the FAR | walk (existing) |
| B4 | The Ward | stealth: hold 5 s while the night nurse passes |
| B5 | The Nurse | dialogue: thank her / warn her (tone-only) |
| B6 | The Records, Read | walk: report to the FAR contact |

Hub consequence (B6): "Medic's records read in S3: the lab's own
words are on the FAR wall in the hub."

## Q_FAR_POSTERS — paper walls (S0/S1/S1a)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Collect the posters from the basement | walk (existing) |
| B2 | Put up 5 posters (Downtown, Riverside, Harbor) | checklist (existing) |
| B3 | Back to the basement | walk (existing) |
| B4 | The Sixth Wall | hold 5 s: stand at the plaza poster while the patrol passes |
| B5 | The Printer's Boy | dialogue: tell him the truth / tell him to keep printing (tone-only) |
| B6 | Paper Walls, Standing | walk: check the bodega wall poster |

Hub consequence (B6): "Posters standing in S1b: the bodega wall
still carries one in the hub."

## What is NOT in this pass

- No new quests, no new maps, no new assets. The three new
  dialogues are tone-only by design (like Q_LAB_GHOST.B5 and the
  first deepening's two lab dialogues): no choice effects, no
  flags — the validator enforces that.
- No change to FAR trust math (trust is per quest, not per beat —
  the B6 on_done lines claim no trust increment, as in the first
  deepening).
- Every side-lab / FAR chain is now 6 beats. No 3-beat hub quest
  chain remains.
- Nothing here asks Hunter to approve a target, and nothing in
  the deepening presents an invented lab as his.
