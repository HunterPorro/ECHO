# ECHO — Lab / FAR deepening 2: the last 3-beat FAR chains + the sewer lab (Nov 21, 2026)

The last four 3-beat FAR chains deepened from 3 beats to 6 each
(+12 beats), plus one new 6-beat side-lab raid chain (+6 beats) —
18 new quest beats, 158 quest beats total, 652 campaign beats.
Same pattern as the first side deepening
(`Docs/side-deep-plan.md`: Q_LAB_HARBOR, Q_LAB_CAMPUS,
Q_FAR_CONVOY) and side deepening 2
(`Docs/side-deep-2-plan.md`: Q_LAB_COURIER, Q_LAB_MEDIC,
Q_FAR_POSTERS): the new beats extend the existing chain in
`quest_beats.py` (in order — the quest director only offers the
next beat), every new trigger is a real trigger in hub bounds,
every new dialogue beat is subtitled and VO-covered through the
shared tables, and each close (B6) carries a hub consequence in
`HUB_CONSEQUENCES` (21 total now). Nothing here has been played in
Unreal — validators only.

One thing is different from the earlier deepenings: the five new
dialogues are NOT tone-only. Each option sets a flag the present
remembers (`dialogue.CHOICE_EFFECTS`), like the caravan and convoy
choices — the beat still ends the same way, the flag is what the
present remembers. Two of the options are trust-gated
(`dialogue.TRUST_GATED_CHOICES`, offered through
`dialogue.available_choices(beat, raw, order, gs.far_trust)`):
the gated option is always the second one, never the only one, so
a low-trust player still gets a real choice.

The four extended chains are the last 3-beat FAR chains in the
game. After this sprint, every lab chain and every FAR chain is 6
beats. The remaining 3-beat chains are World chains
(Q_HUB_TWODADS, Q_HUB_SURVIVORS, Q_S0_TIPLINE, Q_S0_WITMORE,
Q_S0_INVESTOR, Q_S1A_FAMILIES, Q_S1B_CAMERAS, Q_S2A_LASTTRAIN,
Q_S3A_PIECES, Q_S2_SCAVENGE) — short by design, one afternoon each.

## Q_HUB_RECRUIT — the march, continued (S3/S3a)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Recruit 3 marchers from the streets | checklist (existing) |
| B2 | Give the speech at the plaza | dialogue (existing) |
| B3 | Meet the crowd at the wall | walk (existing) |
| B4 | The Second Plaza | checklist: recruit 2 more marchers |
| B5 | The Commander's Test | dialogue: carry the banner / speak for the march — "speak" is trust-gated (FAR trust >= 2) |
| B6 | The March Moves | hold 5 s: the march moves off |

Hub consequence (B6): "March moving in S3a: the crowd at the wall is bigger in the hub."

## Q_HUB_RESCUE — the boxed-in, continued (S4)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Reach the boxed-in protesters at the plaza | walk (existing) |
| B2 | Get 2 injured protesters out | checklist (existing) |
| B3 | Hold the line at the plaza | hold 5 s (existing) |
| B4 | The Second Pair | checklist: get 2 more injured protesters out |
| B5 | The Medic's Call | dialogue: stay with the medic / lead the line — "lead" is trust-gated (FAR trust >= 3) |
| B6 | The Plaza Remembers | hold 5 s: hold the line until the plaza is empty |

Hub consequence (B6): "Rescue remembered in S5: the plaza carries the names of the carried in the hub."

## Q_S3_CARAVAN — the caravan runs again (S3/S3a)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Scout the caravan route, 3 checkpoints | checklist (existing) |
| B2 | Choose: take the supplies, or let it pass | dialogue, the game's second real branch (existing) |
| B3 | Get the supplies (or the word) to the safe house | walk (existing) |
| B4 | The Second Run | hold 10 s: watch the road for the second run |
| B5 | The Quartermaster | dialogue: take the second run / report the route |
| B6 | The Caravan, Counted | walk: report the second run to the safe house |

Hub consequence (B6): "Caravan counted in S3a: the south road stays watched in the hub."

## Q_S3_CHECKPOINT — the checkpoint, again (S3/S3a)

| Beat | What | Mechanic |
|---|---|---|
| B1 | Find the papers | collectible (existing) |
| B2 | Pass the checkpoint | hold 5 s: walk through, do not run (existing) |
| B3 | Reach the safe house | walk (existing) |
| B4 | The Other Side | sight 3 s: Timeline Sight, the checkpoint before the wall |
| B5 | The Guard | dialogue: bribe the guard / talk to him |
| B6 | The Papers, Kept | walk: reach the safe house with the papers still in hand |

Hub consequence (B6): "Papers kept in S3a: the safe house keeps its door open in the hub."

## Q_LAB_SEWER — the sewer lab (S2a/S3, invented)

A Rivers lab under Riverside, down the storm drain. Invented,
like Q_LAB_HARBOR and Q_LAB_CAMPUS — flagged `"invented": True`
in `quests.py`, not a Hunter-approved target. The chemist is
fictional. No fixed point, no timeline move, no real person.

| Beat | What | Mechanic |
|---|---|---|
| B1 | Down the Drain | walk: reach the storm drain under Riverside |
| B2 | The Patrol Below | stealth: hold 5 s while the patrol passes below |
| B3 | The Chemist | dialogue: ask what the lab makes / warn him |
| B4 | Three Valves | checklist: open the 3 valves that feed the lab |
| B5 | The Sample | collectible: the sample (`Q_SewerSample`) |
| B6 | Out, and Sealed | walk: report to the FAR contact and seal the drain |

Hub consequence (B6): "Sewer lab sealed in S3a: the storm drain stays shut in the hub."

## Trust gates

`dialogue.TRUST_GATED_CHOICES`: `("Q_HUB_RECRUIT.B5", "speak"): 2`,
`("Q_HUB_RESCUE.B5", "lead"): 3`. Max FAR trust is 19 (all FAR /
Side Labs quests done), so both gates are reachable; the S3a gate
itself needs 3. The validator checks both sides of each gate: at
trust 0 the gated option is hidden and the beat still offers a
choice; at the threshold it appears. The in-editor director is
expected to offer `available_choices(beat, raw, order,
gs.far_trust)` instead of `normalize_choices` when the beat is
gated — that wiring is a laptop step, QA cases LF2-03 in
`Docs/qa-playtest.md`.

## Counts after this tranche

652 campaign beats (688 in the data with the 36 Rivers
interludes), 794 triggers, 53 quests (33 hub + 20 historic), 158
quest beats, 215 quest triggers, 156 subtitled, 144 VO beats /
289 lines (scripted, no recording). Hub mock is 672 actors
(budget raised 650 -> 750 on the established precedent — 672/650
left no headroom for the next sprint). **242 distinct QA cases,
all NOT RUN** — no PASS / FAIL result has ever been recorded.
