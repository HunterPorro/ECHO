# Sprint 3 deepening — Trials 2–7 + the Josh arc (Nov 20, 2026)

Sprint 3 of the coordinated ECHO deepening pass. 40 new beats total:
Trials 2–7 go 52 → 74 beats, the Josh arc (ch. 7–19 + E) goes 75 → 93
beats. All new beats are suffixed `"a"` and slot in after the beat
they deepen, inside the existing chapters, maps, ripples and states —
no new chapters, no new targets, no new states, no fixed-point
touches, no design-doc decisions. All new figures are fictional
Lakemont residents.

## What was built

| File | Change |
|---|---|
| `Content/Python/echo_kit/trials_beats.py` | 22 new beats (6b/6c: 5 each, T4–T7: 3 each), 22 new triggers, 9 new DIALOGUE entries; `_b()` takes an optional `reads_flags` |
| `Content/Python/echo_kit/josh_beats.py` | 18 new beats across ch. 7–19 + E, 22 new triggers, 2 new CHECKLIST entries, 9 new DIALOGUE entries; `_b()` takes an optional `reads_flags` |
| `Content/Python/echo_kit/traversal.py` | New route `spider_scaffold` (ch. 16, J16.1a) — 5 nodes, checkpoints [0, 2], not under fire |
| `Content/Python/echo_kit/deepen3.py` | NEW: registrations merged into the shared systems (see below) |
| `Content/Python/echo_kit/deepen3_validate.py` | NEW: standalone validator for this sprint |
| `Content/Python/echo_kit/trials_runtime.py` | `deepen3.register()` at import time (file was clean) |
| `Content/Python/echo_kit/josh_runtime.py` | `deepen3.register()` at import time (file was clean) |
| `Docs/trials-plan.md` | Beat counts 12→17 / 7→10, Sprint 3 section, mock_run note |
| `Docs/josh-arc-plan.md` | Beat count 75→93, per-chapter Sprint 3 notes, Sprint 3 section, traversal 6→7 routes |
| `Docs/deepen-sprint3.md` | This file |

No `.uasset` touched, no C++, no Unreal Editor run (cannot run here).
`combat.py` needed no edits — the new combat/stealth beats use its
Firefight / Detection patterns through trigger extras. `state_diffs.py`
needed no edits — no new states or ripples (see State-diff notes).

### Trials 2–3 (ch. 6b/6c): 5 new beats each

| Beat | Kind | What it adds |
|---|---|---|
| T2B.3a The Tenant on the Roof | dialogue, REAL choice | Ask about the man (`tenant_named_landlord`) or warn her (`tenant_warned`) — read by T2B.12a |
| T2B.5a The Matchbook | puzzle (pick) | The Golden Lantern matchbook proves who paid the arsonist |
| T2B.6a The Hall, in Smoke | stealth | The arsonist is still inside with a second can |
| T2B.10a The Arsonist's Plea | dialogue, tone-only | What to tell the 1978 police |
| T2B.12a The Boy on the Corner | sight | Timeline Sight close; reads T2B.6 + T2B.3a flags |
| T3B.2a The Waiter | dialogue, REAL choice | Pump him (`waiter_schedule`) or deflect (`waiter_deflected`) — read by T3B.5a |
| T3B.4a The Ledger's Second Page | puzzle (link) | Donor / amount / date to what each proves |
| T3B.5a The Service Corridor | stealth | Wait for eleven; reads the waiter flags |
| T3B.7a The Assistant's Silence | dialogue, tone-only | Apologise or double down, after the timed doubt |
| T3B.9a The Garage Attendant | dialogue, tone-only | Talk him past the car |

### Trials 4–7 (Unit 14 interludes): 3 new beats each

Each trial gains (a) a dialogue beat with a person the edit hurts
— T4B.2a the night watchman, T5B.2a the judge herself, T6B.2a the
postman, T7B.2a the protester (all tone-only); (b) a second-sabotage
beat that makes the edit total — T4B.3a The Fault Line (Timeline Sight
of the extension as the rebels' supply route), T5B.3a The Second Copy
(stealth, the chambers), T6B.4a The Van's Cargo (a crib, a lamp, a box
marked "Josh's room"), T7B.4a The Aide's Copy (stealth, her bag); and
(c) a post-snap-back handoff beat naming the Josh chapter that
experiences the ripple — T4B.6a The Report → ch. 11b, T5B.6a The
Decree, Read Aloud → ch. 12, T6B.6a The Stranger's Porch Light →
ch. 13c, T7B.6a The Crowd, Boxed In → ch. 15. No one new is killed in
any of them; the cost is the point.

### Josh arc (ch. 7–19 + E): 18 new beats

| Beat | Kind | What it adds |
|---|---|---|
| J07.2a Dad's Chair | sight | Grief — Dad's chair, in both versions |
| J09.1a Charlie's Joke Falls Flat | dialogue, REAL choice | Side with Dylan (`sided_dylan_ch9`) or back Charlie (`backed_charlie_ch9`) — read by J11.2a |
| J09.3a Ava's Headache | sight | Hold Ava's hand through the half-memory |
| J9B.1a The Market Stall | stealth | Death Squad foot patrol in the market (Detection) |
| J10.3a Rivers' Hand | dialogue, tone-only | Rivers grabs Josh's wrist in the ambulance |
| J11.1a The Second Map | puzzle (link) | Sewer landmarks to exits — a way out, not just a way in |
| J11.2a The Rehearsal, Again | checklist | With the distraction in; reads the ch. 9 flags |
| J12.1a Dylan's Whisper | dialogue, REAL choice | Ask now (`dylan_opened_up`) or save it (`dylan_saved_it`) — read by J18.2a |
| J13.1a The Last Stand | combat | One-wave Josh firefight, covering the soldier |
| J13.3a The Knife Lowers | dialogue, tone-only | Why trust a kid who remembers a world that never was |
| J13B.1a Ava's Hands | hold | Steady her shaking hands on the rig |
| J14.2a The Guide's Story | dialogue, tone-only | FAR / sewer life — why he stays under the city |
| J15.3a Ava's Last Call | dialogue, tone-only | The goodbye before the fixed point — NO choice effect, J15.4 still takes her |
| J16.1a Above the Spider | traversal | New `spider_scaffold` route, above the sweep |
| J17.1a Rivers Remembers Isabella | dialogue, tone-only | Rivers' grief — the cough, the speech she wrote |
| J18.2a Dylan Tells It | dialogue | "After" arrives; reads the ch. 12 flags |
| J19.3a Charlie's Last Joke | dialogue, tone-only | Hope, not fear, in the hallway |
| JE.1a Mom's Cooking | objective | The epilogue's quiet beat |

### Registrations (`deepen3.py` — merge path, same as Sprint 1's `deepen.py`)

`dialogue.py`, `puzzles.py`, `patrols.py` and `lighting.py` are owned
by the parallel tranches, so this sprint does NOT edit them. The
registrations live in `deepen3.py` and merge at import time via the
two directors (`trials_runtime.py`, `josh_runtime.py` — both were
clean, so the one-line `D3.register()` call went in directly):

- **8 choice effects:** T2B.3a ×2, T3B.2a ×2, J09.1a ×2, J12.1a ×2.
  Every other new dialogue beat is tone-only on purpose — including
  J15.3a (Ava's death stays a fixed point) and, untouched, J19.2.
- **3 puzzles:** T2B.5a (pick — Golden Lantern matchbook), T3B.4a
  (link — ledger entries), J11.1a (link — sewer landmarks).
- **7 patrols:** `t2_arsonist`, `t3_corridor_guard`, `t4_watchman`,
  `t5_chambers_clerk`, `t7_aide`, `j9b_market_patrol`,
  `j16_spider_guard` — each starts on its beat's trigger centre.
- **39 beat-light entries:** every new beat except JE.1a (the gala
  owns its own lights, same as the Sprint 1 gala beats).

Once the sibling tranches land and the shared files are stable, move
these entries into `dialogue.py` / `puzzles.py` / `patrols.py` /
`lighting.py` proper and delete `deepen3.py` — `deepen3_validate.py`
checks every entry has a matching beat / puzzle / patrol / light, so
the move can be verified mechanically.

## State-diff notes

No `state_diffs.py` changes: the new beats add no states and no
ripples — every new beat sits inside an existing state, and every
shift trigger still names an existing FULL_LADDER step (checked by
the validator). What the new beats do change, and where it is read:

- **S1a (Saved Block):** T2B.12a reads `saved_child_1978` /
  `saved_building_1978` (T2B.6) and `tenant_warned` /
  `tenant_named_landlord` (T2B.3a). The flags are micro-ripple
  texture on the S1a aftermath, not a new diff — the saved block's
  diff in `state_diffs.py` is unchanged.
- **S1a (pre-ripple):** T3B.5a reads `waiter_schedule` /
  `waiter_deflected` (T3B.2a) inside S1a, before the S1a→S1b shift.
- **Trust flags, not state flags:** `sided_dylan_ch9` /
  `backed_charlie_ch9` and `dylan_opened_up` / `dylan_saved_it` are
  relationship flags read by later Josh beats (J11.2a, J18.2a). They
  never touch the timeline state, and FAR trust is never reset by a
  ripple — unchanged.
- **Handoff beats** (T4B.6a, T5B.6a, T6B.6a, T7B.6a) name the Josh
  chapter that experiences each ripple in their `on_done` text only;
  the handoffs themselves (`RETURN_TO`, `game_state.py`) are unchanged.

## Validator results

Run from `Content/Python/echo_kit/` (Nov 20, 2026, evening):

```
python3 -m py_compile echo_kit/trials_beats.py echo_kit/josh_beats.py \
    echo_kit/traversal.py echo_kit/deepen3.py \
    echo_kit/trials_runtime.py echo_kit/josh_runtime.py \
    echo_kit/deepen3_validate.py
    # clean, no output

python3 intro_validate.py
    # OK - all intro checks pass (33 beats, 39 triggers, 31 quests)

python3 echo_validate.py
    # PASSED: all sections (see note below — a sibling pass updated it
    # to expect 93 / 74 / 9 / 7 and to call D3.register() itself)

python3 deepen3_validate.py
    # PASSED: deepen3 trials (74 beats) + josh (93 beats) + dialogue
    # flags + puzzles + patrols + lighting + combat/traversal +
    # mock_run trials

python3 deepen_validate.py        # Sprint 1's validator, regression check
    # PASSED: deepen intro (33 beats) + trial1 (20 beats) + ...

python3 Kit/tools/mock_run.py     # default stages (all + ripple)
    # 0 failures

python3 Kit/tools/mock_run.py trials
    # 425 actors, 81 TriggerBoxes, 74 Notes, 6 PlayerStarts, 20 lights
    # exactly 1 failure, twice (both ISM passes):
    #   FAIL trials: 74 trial beats (want 52)
```

### Note on the mid-run tree change

While this sprint was running, a sibling/coordinator pass updated
`echo_validate.py` to expect the Sprint 3 counts (93 Josh beats,
74 trial beats, ch. 10 = 9, 7 traversal routes) and to call
`D3.register()` itself. The first `echo_validate.py` run in this
sprint (before that update) failed on exactly those 10 lines plus
the sibling `subtitled beats` hardcode; the run after the update
passes clean. `deepen3_validate.py` keeps those 10 lines as a
tolerated fallback for a stale checkout and prints the merge note.
One intermediate `deepen3_validate.py` run also showed `B03a`
unknown-beat lines, a PUZZLES-keys line and a `quests 26 vs 31`
line from `echo_validate` — those were the sibling tranches
mid-edit on `dialogue.py` / `quest_beats.py` / `echo_validate.py`
(the FAR-missions tranche landing its quests: 26 → 31); they do
not appear on the current tree and are not this sprint's.

### Known stale line (one-line fix, not mine to make)

`Kit/tools/mock_run.py`, `_trials_checks`: `if len(TB.BEATS) != 52`
→ change `52` to `74`. `mock_run.py` is owned by the Sprint 1 work
(dirty in the tree); the mock build itself already handles the new
beats — 81 TriggerBoxes for 81 triggers, 74 Notes for 74 beats.

## What is now playable in theory

- All 74 trial beats and all 93 Josh beats are walkable end-to-end
  in data + directors: every beat has a trigger, a checkpoint in
  bounds, and a working mechanic (dialogue sessions open and record
  real picks; the 3 new puzzles solve right and wrong; the new
  Firefight is winnable in 3 hits; the `spider_scaffold` run
  completes with full grip; patrols loop; beat lights boost the
  right lamp). The mock build spawns every new trigger volume and
  beat Note.
- The full ladder is unchanged and still validates end to end
  (S0→S1→S1a→S1b→S2→S2a→S3→S3a→S4→S5).

## What still needs Hunter's laptop / Unreal Editor

- Play-In-Editor on the six trial maps and five Josh maps with the
  directors, to feel the new beats: the T2B.6a hall stealth, the
  T3B.5a corridor wait, the J9B.1a market patrol, the J13.1a last
  stand, the J16.1a scaffold climb above the spider, and the new
  dialogue choices (console `D.choose` works; the clickable UMG
  widget is still a laptop Blueprint step).
- The `mock_run.py` 52 → 74 one-line fix (above).
- The `deepen3.py` → shared-files merge once the sibling tranches
  land (above).
- Everything from the earlier passes that is still laptop-only:
  `BP_GetawayCar` / `BP_RiversCar` / `BP_Convoy`, MetaHuman cast,
  weapon Blueprint, spider mesh + laser, elevator car, climb/grab/
  balance animations + ledge volumes, and the push + playtest.

## What I could NOT do

- **Commit.** Left UNCOMMITTED on purpose: the tree holds
  Sprint 1's uncommitted work, Sprint 2's new files, and two sibling
  tranches still running (NPC AI / FAR missions / QA, historic
  time-travel quests). See the report for the final `git status`.
- **Edit the shared systems directly.** `dialogue.py`, `puzzles.py`,
  `patrols.py`, `lighting.py`, `echo_validate.py` and `mock_run.py`
  were dirty / owned by parallel work, so registrations and the
  count fixes live in `deepen3.py` / `deepen3_validate.py` plus the
  note above. `COOPER_BUILD_NOTES.md` was also dirty, so this sprint
  is documented here and in the two plan docs instead of there.
- **Decide anything for Hunter.** No design-doc Q1–Q10 decision, no
  Trial 1 look change, no save-Ava/Isabella branch (J15.3a is
  deliberately effect-free), no new real-person targets — every new
  figure is a fictional Lakemont resident (tenant, waiter, watchman,
  judge, postman, protester, aide, clerk, attendant, guide).
- **Verify in-engine.** No Unreal Editor, Play-In-Editor, or
  in-engine screenshots exist for this pass — validators are the
  arbiter, as instructed.
