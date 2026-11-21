# Trials 2–7 — plan (Nov 20, 2026, built this pass)

The campaign ladder's missing rungs are now built as playable data +
directors, not just planned. Nothing here changes `T1_LOOK` ("night"),
and none of the design-doc open questions (Q1–Q10) are decided here.

## What was built

- **Trials 2 and 3 — complete playable sequences** (`trials_beats.py`,
  `trials_runtime.py`, `trials_levels.py`, 22 beats each after the
  deepening 2 (Nov 21), mirroring Trial 1 / the Josh arc: beats as pure
  data, a PIE director, greybox level builder, validator section).
  - Trial 2, ch. 6b, "The Fire of '78" — 1978 Riverside, S1 → S1a.
    Rivers, Tyler and John stop the arson that burned a tenement and
    killed 30 people. Objectives, stealth (T2B.4), a link puzzle
    (T2B.5, arson clues), a real dialogue choice (T2B.6, save the
    child or the building — sets `saved_child_1978` /
    `saved_building_1978`), combat (T2B.10, one wave, the arsonist),
    a snap-back shift (T2B.11, live ripple) and an aftermath beat
    (T2B.12, walk the saved block).
  - Trial 3, ch. 6c, "The Councilman" — 1990s Midtown, S1a → S1b.
    Rivers erases a corrupt 1990s Lakemont councilman at a fundraiser
    (a dark mirror of the gala). Stealth (T3B.2), a pick puzzle
    (T3B.4, the donation ledger), a timed dialogue beat (T3B.7, 10 s,
    the assistant's doubt), a vehicle beat (T3B.6, the getaway —
    scaffolded, see below), a snap-back shift (T3B.10) and an
    aftermath beat (T3B.12, tone-only dialogue — the cost, recorded
    not decided).
- **Trials 4–7 — playable beat charts** (15 beats each after the
  deepening 2, Nov 21 — T4 has 16; same pattern, shorter than Trial 1). They are interludes, played as Death Squad
  operative Unit 14, unlocked when Josh reaches the chapter that
  experiences their ripple, and they hand back there:
  - T4, ch. T4 → 11b, S2 → S2a — erase the 1960s Elevated extension
    (sabotage: steal the survey, swap the plans). No one is killed.
  - T5, ch. T5 → 12, S2a → S3 — erase a fictional 1980s judge who
    would have blocked martial law (swap the ruling).
  - T6, ch. T6 → 13c, S3 → S3a — edit Josh's own family history
    (intercept the job letter, redirect the moving van). No one hurt.
  - T7, ch. T7 → 15, S3a → S4 — burn a fictional mayor's peace deal.
- **Full campaign walkable end to end** in data + directors:
  P → Trial 1 → hub → Trials 2–3 → Josh arc → Trials 4–7 (interludes)
  → S5 finale. `state_diffs.FULL_LADDER` is the complete ladder
  (S0 → S1 → S1a → S1b → S2 → S2a → S3 → S3a → S4 → S5);
  `STATE_LADDER` stays the Josh main path (S1 → S2 direct) for
  players who skip the Trials 2–3 detour. `game_state.py` has a
  handoff method for every step, and `echo_validate.py` simulates
  the whole walk in the shared save (chapter, state and flags at
  every step, Erased log accumulates, FAR trust never resets).
- **HUD** (`hud.py`): the original HUD from design doc ch. 10.3, as
  data. Torn-paper objective notes, headache as a vignette + pulse
  (never a bar or a number), the timeline-state indicator only
  during Timeline Sight, the sparse map that redraws per state
  (old labels burn away, new ones form — no minimap), fictional
  brands only. The validator rejects any banned brand (Budweiser,
  Chicago Tribune, Red Dead Redemption, GTA, Dolphins) in a HUD
  string. The Erased page (`hud.erased_page`) reads the shared
  save's log.
- **Save/load robustness** (`game_state.py`): save format version
  (`SAVE_VERSION = 2`), atomic save (temp file + `os.replace`, so a
  crash mid-write never leaves a half-written file), the previous
  save kept as `.bak`, load falls back to the `.bak` on a corrupt
  main file and to a fresh game if both are corrupt, tolerant load
  (unknown fields ignored, unknown chapter/state fall back to the
  prologue, headache clamped to 0–100).
- **Supporting systems**: `puzzles.py` gained T2B.5 (link arson
  clues) and T3B.4 (pick the councilman file); `dialogue.py` gained
  the T2B.6 effects and the T3B.7 10 s timer; `time_travel.py`
  anchors A6/A7 now point at the real Trial 2/3 maps and A8–A11
  cover Trials 4–7; `timeline.py` `requires` strings now name the
  built trials instead of "(planned)"; `patrols.py` gained the four
  trial patrols; `lighting.py` gained 12 trial beat-light entries;
  `josh_runtime.py` no longer resets S1b → S1 when ch. 7 activates
  (it keeps the live state) and the J07.5 shift ripples from the
  live state. Wiring: `main.py` `trials` stage, `echo_build_all.py`
  imports/reloads, `init_unreal.py` arms the trials director.

## What is NOT Hunter-approved (flagged, not decided)

- **Trial 2/3 targets.** The design doc approves Trials 2/3 in
  principle (ch. 4.1, 8) but their specifics need Hunter's sign-off.
  The 1978 tenement fire, the arsonist, and the 1990s councilman
  are inventions built as playable trials — they are NOT claimed as
  Hunter-signed-off. The targets are fictional Lakemont figures
  only, never real people.
- **Trials 4–7 targets.** These are inventions from the timeline
  ladder steps (`timeline.py` `requires`: Trial 4 → S2a, Trial 5 →
  S3, Trial 6 → S3a, Trial 7 → S4). Same status: built as playable,
  not signed off.
- **No trial touches a fixed point** (Isabella, Cortaz, Capone,
  Khan, Ava, Rivers) — those stay in `time_travel.FIXED_POINTS`.

## Still needs Hunter's laptop

- The T3B.6 getaway car: `vehicles.py` `DriveSession` only (the
  route is the street, the car follows it). A real drive needs
  `BP_GetawayCar` (Chaos WheeledVehicle) — same laptop step as
  `BP_RiversCar`. The beat falls back to a walk objective and says so.
- In-editor verification of all six trial maps (UE 5.8 API names,
  trigger volumes, patrol routes, light tuning, how the shifts feel).
- The `BP_RiversCar` / MetaHuman / Echo car assets, and the push +
  playtest (all commits are local only).

## Test commands (laptop)

```
ECHO_STAGES=trials python echo_build_all.py     # build the six trial maps
python3 Content/Python/echo_kit/echo_validate.py  # full validator, trials sections included
python3 Kit/tools/mock_run.py trials            # 518 actors, 112 triggers, 105 notes — 0 failures (mock_run pins updated to 105 in deepening 2)
```

In PIE on a trial map: `import echo_kit.trials_runtime as D;
D.start()` — `D.status()`, `D.choose(1)`, `D.link("clue_kerosene",
"accelerant")`, `D.pick("donations")`, `D.drive(0.5)`, `D.brake()`,
`D.hint()`, `D.skip()`.

## Sprint 3 deepening (Nov 20, 2026 — Trials 2–7, 52 → 74 beats)

22 new beats, all inside the existing chapters and ripples — no new
targets, no new states, no fixed-point touches. The new beats are
`suffixed "a"` and slot in after the beat they deepen, so the
directors, handoffs (`RETURN_TO`) and the full ladder are unchanged.

- **Trial 2 (6b, 12 → 17 beats).** T2B.3a The Tenant on the Roof
  (dialogue — a REAL choice: ask about the man, `tenant_named_landlord`,
  or warn her, `tenant_warned`); T2B.5a The Matchbook (pick puzzle —
  the Golden Lantern matchbook proves who paid him); T2B.6a The Hall,
  in Smoke (stealth — the arsonist is still inside with a second can);
  T2B.10a The Arsonist's Plea (dialogue, tone-only — what to tell the
  1978 police); T2B.12a The Boy on the Corner (Timeline Sight close —
  reads `saved_child_1978` / `saved_building_1978` and both T2B.3a
  flags: the block remembers what Rivers chose).
- **Trial 3 (6c, 12 → 17 beats).** T3B.2a The Waiter (dialogue — a REAL
  choice: pump him for the councilman's night, `waiter_schedule`, or
  deflect, `waiter_deflected`); T3B.4a The Ledger's Second Page (link
  puzzle — donor / amount / date to what each proves); T3B.5a The
  Service Corridor (stealth — wait for eleven, reads the waiter flags);
  T3B.7a The Assistant's Silence (dialogue, tone-only — apologise or
  double down, after the timed doubt); T3B.9a The Garage Attendant
  (dialogue, tone-only — talk him past the car).
- **Trials 4–7 (7 → 10 beats each).** Each gains a dialogue beat with
  a person the edit hurts (T4B.2a the night watchman, T5B.2a the judge
  herself, T6B.2a the postman, T7B.2a the protester — all tone-only),
  a second-sabotage stealth or Sight beat that makes the edit total
  (T4B.3a The Fault Line — Timeline Sight of the extension as the
  rebels' supply route; T5B.3a The Second Copy in the chambers;
  T6B.4a The Van's Cargo — a crib, a lamp, a box marked "Josh's room";
  T7B.4a The Aide's Copy in her bag), and a post-snap-back handoff
  beat that names the Josh chapter that experiences the ripple
  (T4B.6a The Report → ch. 11b; T5B.6a The Decree, Read Aloud → ch. 12;
  T6B.6a The Stranger's Porch Light → ch. 13c; T7B.6a The Crowd, Boxed
  In → ch. 15, where Ava dies on comms in the crackdown this edit caused).
  No one new is killed in any of them; the cost is the point.
- **Registrations** (`deepen3.py`, same pattern as Sprint 1's
  `deepen.py` — the shared files are owned by the parallel tranches):
  8 choice effects, 3 puzzles (T2B.5a pick, T3B.4a link, J11.1a link),
  7 patrols, 39 beat-light entries. The directors call
  `deepen3.register()` at import time. Once the sibling tranches land,
  move these into `dialogue.py` / `puzzles.py` / `patrols.py` /
  `lighting.py` proper and delete `deepen3.py` — `deepen3_validate.py`
  checks every entry has a matching beat / puzzle / patrol / light.
- **Validator** (`deepen3_validate.py`): trials 74 beats in exact
  order, triggers / checkpoints / checklists in bounds, shift ripples
  still FULL_LADDER steps, `RETURN_TO` unchanged, the 8 real picks set
  their flags, `reads_flags` producers come before readers. A sibling
  pass has since updated `echo_validate.py` to expect 105 and to
  call `D3.register()` itself, so the whole-tree check passes clean.
- **RESOLVED in deepening 2 (Nov 21):** `mock_run.py` `_trials_checks`
  updated to 105 trial beats / 112 triggers. The mock build: 518 actors
  spawned, 112 TriggerBoxes, 105 Notes, 6 PlayerStarts, 20 lights,
  0 failures.

## Deepening 2 (Nov 21, 2026) — Sprint 7 of 10

Trials 93 → 105 beats, anchors 34 → 40. Same shape as the Sprint 3
deepening, one more layer: every trial and anchor gains a post-close
reflection — a real-choice dialogue beat, then a Sight close that
reads the flag the choice set. Choices change what the present
remembers, never the trial outcome; no new ripples, no new shifts,
no fixed-point touches.

- **Trials (+12, 2 per trial), appended after each chapter's
  aftermath close, so each chapter still ends on its new beat:**
  - ch. 6b: T2B.12c The Tenant's Window (dialogue, tell her / say
    nothing — `t2b_told_tenant` / `t2b_kept_tenant`), T2B.12d The
    Block, in Both Versions (Sight, reads the flag).
  - ch. 6c: T3B.12c The Donor's Toast (dialogue, raise a glass /
    keep it down), T3B.12d The Plaque's Second Name (pick puzzle —
    Rivers' name vs Hale's vs the city's; the plaque shows both).
  - T4: T4B.7b The Foreman, Again (dialogue, pay him / walk past),
    T4B.7c The Site, in Both Versions (Sight).
  - T5: T5B.7b The Clerk, Again (dialogue, tell her / let her go),
    T5B.7c The Docket's Second Case (pick puzzle — the protest
    permit vs the tax case vs the injury claim).
  - T6: T6B.7b The Neighbour, Again (dialogue, reassure / say
    nothing), T6B.7c The Porch Light, in Both Versions (Sight).
  - T7: T7B.7b The Aide, Again (dialogue, comfort her again /
    let her go), T7B.7c The Podium, in Both Versions (Sight).
  - Per-chapter counts now: 6b 22, 6c 22, T4 16, T5 15, T6 15,
    T7 15. `RETURN_TO` unchanged (6b→6c, 6c→7, T4→11b, T5→12,
    T6→13c, T7→15).
- **Anchors (+6, 2 per anchor), inserted just before each return
  beat, so each chapter still ends on its return (A2B.8 / A3B.8 /
  A4B.8):**
  - A2: A2B.7d The Neighbour at the Counter (dialogue, tell him /
    lie to him), A2B.7e The Shop, in the Present (Sight).
  - A3: A3B.6d The Neighbour at the Fence (dialogue, warn her /
    stay silent — the warning cannot stick, the fixed point holds
    by design), A3B.6e The Street, in the Present (Sight).
  - A4: A4B.7d The Boy's Father (dialogue, tell him / say nothing),
    A4B.7e The Page, in the Present (Sight).
  - Per-chapter counts now: A2 13, A3 14, A4 13. `RETURN_TO`
    unchanged (all → 13b). No new micro-ripples, no fixed-point
    touches — the anchors stay observation-only.
- **Systems:** `dialogue.py` CHOICE_EFFECTS +18 entries (9 new
  dialogue beats × 2 tags); `puzzles.py` +2 pick puzzles
  (PLAQUE_NAMES, DOCKET_CASES; 41 puzzles total); `patrols.py` +2
  (`trials_saved_block` on the T2 map, `trials_plaza_guard` on the
  T7 map; 71 patrols); `lighting.py` BEAT_LIGHTS +18 entries
  (existing map lights only); `accessibility.py` SPEAKERS +9;
  `vo_script.py` +9 entries / 18 lines (123 beats / 247 lines).
  `deepen4.py` CHOICE_EFFECTS also gained the 3 anchor choices
  verbatim, so its merge cannot collide with `dialogue.py`.
- **Validators:** new `echo_validate.py` section
  `_trials_anchors_deep2` (per-chapter counts, chapter-end beats,
  RETURN_TO unchanged, both new puzzles solve right and wrong,
  all 9 new choices set their flags and their Sight closes read
  them in order, new patrols in bounds, no new trial shift, no
  new anchor fixed-point/micro-ripple). Pins updated everywhere:
  echo_validate (trials 105, anchors 40, VO 123/247, subtitled
  135, puzzles 41), audit6 (campaign 582), mock_run (105/40),
  deepen4_validate (anchors 40), deepen3_validate (full 105-beat
  order incl. the previously-missing T4B.2b, J07.1a, J18.1a;
  chapters 22/22/16/15/15/15; mock 112/105). Also fixed a
  pre-existing gap found along the way: `deepen_validate.py`
  `_lighting` never passed the Rivers beats/lights to
  `validate_lighting`, so it failed 13 lines on the clean tree —
  now passes.
- **Mock:** trials 518 actors, 112 TriggerBoxes, 105 Notes,
  20 lights, 6 maps, 0 failures; anchors 333 actors, 56
  TriggerBoxes, 51 Notes (40 anchors + 11 rescue), 0 failures.
- **QA cases:** TD2-01–TD2-06, AD2-01–AD2-06 in
  `Docs/qa-playtest.md`, all NOT RUN.
- **Still open:** Trial 2–7 targets are inventions, NOT
  Hunter-approved (TR-08, BLOCKED — Hunter's call). `T1_LOOK`
  stays `"night"`. Q1–Q10 still open. No 1939 Germany content.
