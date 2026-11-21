# NPC AI deepening — trust, state variants, formations, ripple crowds, coordination (Nov 21)

`npc_ai.py`, validated by `validate_npc_ai_deep()` and the `_npc_ai_deep`
section of `echo_validate.py`. No beats added, no maps added, no assets
added. Everything here is pure Python behaviour the directors can run
offline; the Blueprints are specs for the laptop (see the bottom).

## 1. GAP-8 — the historic patrol bug (fixed here)

`historic_runtime.AMBIENT_PATROLS` named three patrol specs —
`historic_h1_courtier` (CourtOfficial, H1), `historic_h3_search`
(SquadSearch, H3), `historic_h5_guard` (RomanGuard, H5) — that did
not exist in `historic_beats.HISTORIC_PATROLS`. They lived only in
`deepen4.PATROLS`. `historic_runtime._tick_patrols` did a bare
`HB.HISTORIC_PATROLS[spec_name]`, so the first tick on the H1, H3,
or H5 map raised `KeyError` and killed the director. Reproduced
offline before the fix with a stubbed `unreal` module:
`KeyError: 'historic_h1_courtier'`.

Fix, two parts:
- The three specs now live in `HISTORIC_PATROLS` (canonical home),
  with `deepen4`'s waypoints — courtier loops the court
  (1200,-200) / (800,0) / (1000,300); the search ping-pongs the
  street (-200,0) / (800,0); the guard ping-pongs (800,-300) /
  (-200,0).
- `_tick_patrols` now uses `.get()`: a missing spec logs, counts
  `STATE["errors"] += 1`, and skips that NPC instead of crashing
  the tick.

Regression guards (in `_historic`): the validator parses
`historic_runtime.py`'s `AMBIENT_PATROLS` literal and checks every
referenced spec exists in `HISTORIC_PATROLS`, and checks every
`deepen4.PATROLS` `historic_*` entry equals its canonical spec.
The old patrol check only iterated the table itself, so it could
never catch a missing reference — that is why the bug survived.

## 2. The six new behaviours

### (a) Companion trust (`CompanionTrust`, 0–3)

Trust is earned by standing with a companion in the story, and the
context actions are gated on it:

| Action | Gate | Who |
|---|---|---|
| Dylan's foot in the door | 1 | Dylan |
| Ava on overwatch | 1 | Ava |
| Charlie's distraction | 2 | Charlie |
| F.A.R. leader covers the door | 2 | F.A.R. leader |

Gains come only from flags the game actually sets (validator-enforced):
`sided_dylan_ch9` / `distraction_protest_now` → Dylan +1,
`backed_charlie_ch9` → Charlie +1, `convoy_ambush` /
`caravan_took_supplies` / `distraction_far_first` → F.A.R. leader +1,
and any `saved_*` historic flag → Ava +1 (she keeps the library; every
save Josh brings back is one more reason to believe him). Trust caps
at 3. `line_for(who)` returns the highest trust line earned (0/1/2
lines per companion in `COMPANION_LINES`).

The gates are opt-in: a `CompanionBrain` built without a
`CompanionTrust` behaves exactly as before, so existing directors and
tests do not change. A gated companion who is asked to do something
above their trust says so plainly ("won't do that yet — earn their
trust first") instead of silently doing it.

### (b) Guard variants per timeline state (`GUARD_STATE_VARIANTS`)

The same guard archetype behaves differently as the world tears.
Multipliers (speed, sight range, suspicion rate) on the profile:

| State | Variant | Meaning |
|---|---|---|
| S0, S1 | (1.0, 1.0, 1.0) | Untorn city, baseline |
| S1a, S1b | (1.0–1.05, 1.05, 1.0–1.05) | First cracks |
| S2, S2a | (1.1, 1.0–1.05, 1.1) | Fracture |
| S3, S3a | (1.15, 1.1, 1.15–1.2) | Martial law |
| S4 | (1.2, 1.1, 1.25) | Lockdown at its worst |
| S5 | (0.9, 0.9, 0.8) | Restored city, stood down |

`GuardBrain(..., state_sid="S4")` applies its variant; the default
is S0, so directors that never pass a state behave exactly as before.
An unknown state raises `ValueError`.

### (c) Three new archetypes

| Archetype | Sight / suspicion | Used by |
|---|---|---|
| `squad_veteran` | 2700 cm / 70%/s, search 40 s | `josh_squad_riverside`, `squad_chicago` |
| `wall_guard` | 1600 cm / 55%/s, 40° cone, search 30 s | `hub_wall_patrol` |
| `historic_agent` | 1500 cm / 40%/s, search 15 s | `anchors_agent` |

The veteran has hunted Josh before. The wall guard's narrow cone is
a perception setting, not a new brain. The historic agent is easy to
lose — the past is not yet a police state.

### (d) Companion formations (`FORMATIONS`)

Wedge (default walk), line (shoulder to shoulder on the street),
single file (the sewer). Slots are indexed: slot 0 is the point
companion, slots 1–2 flank or trail, all within 600 cm of the
player. `CompanionBrain.update(..., formation="wedge", slot=1)`
follows the slot offset, not the player's feet.

### (e) Ripple crowds (`Crowd.react_to_ripple`)

A live ripple passes over a crowd and changes it:

| Transition | Mood | Size |
|---|---|---|
| S0→S1, S1→S2, S2→S2a | scared | −100 / −500 / −200 |
| S2a→S3, S3→S3a | sheltering | −300 |
| S3a→S4 | scared | −400 |
| S4→S5 | cheering | +200 |

S4→S5 is the only transition that grows the crowd — the world coming
back. An unlisted transition leaves the crowd exactly as it was (the
director still calls it, so a silent transition is a choice).
`CivilianBrain` also reacts to a ripple event directly: shelter in
S3/S4, cheer in S5.

### (f) Squad coordination (`SquadTactics.coordinate` / `callout`)

A flank needs a second operative to do the flanking: one operative
alone holds and says so instead of walking into a crossfire. With
two or more alive, `coordinate()` is exactly `update()`. `callout()`
is what the squad says out loud — "flanking. Keep him pinned." —
so the player hears the flank coming. That is the point.

## 3. Blueprints (laptop)

Two new specs, six total: `BP_NPC_WallGuard`
(`ST_NPC_WallGuard`, Sight + Hearing) and `BP_NPC_HistoricAgent`
(`ST_NPC_HistoricAgent`, Sight). The historic agent's Blueprint
must read its patrol specs from `historic_beats.HISTORIC_PATROLS`
— never from `deepen4.PATROLS` (see GAP-8).

## 4. What the audit now counts

`audit6.py` `_dialogue` counts `CompanionTrust` as a reader: the six
`TRUST_GAINS` flags and every `saved_*` flag are read by trust, not
just produced. The unread-flags note shrank accordingly (the convoy /
caravan / distraction / siding flags and all historic save flags are
no longer listed as unread).

## 5. Still needs the laptop

Build the 6 NPC Blueprints (State Trees / Behaviour Trees per
`npc_ai.NPC_AI_BLUEPRINTS`), wire perception (AISense_Sight +
AISense_Hearing) to feed `GuardBrain.step(seen=...)`, and run the
NPC2 QA cases in PIE (all NOT RUN). The trust gates, variants, and
ripple crowds are data-only until a playtest sees a guard get faster
in S4, a companion refuse at trust 0, and a crowd cheer in S5.
