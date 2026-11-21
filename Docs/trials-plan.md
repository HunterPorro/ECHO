# Trials 2–7 — plan (Nov 20, 2026, built this pass)

The campaign ladder's missing rungs are now built as playable data +
directors, not just planned. Nothing here changes `T1_LOOK` ("night"),
and none of the design-doc open questions (Q1–Q10) are decided here.

## What was built

- **Trials 2 and 3 — complete playable sequences** (`trials_beats.py`,
  `trials_runtime.py`, `trials_levels.py`, 17 beats each after the
  Sprint 3 deepening, mirroring Trial 1 / the Josh arc: beats as pure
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
- **Trials 4–7 — playable beat charts** (10 beats each after the
  Sprint 3 deepening, same pattern, shorter than Trial 1). They are interludes, played as Death Squad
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
python3 Kit/tools/mock_run.py trials            # 425 actors, 81 triggers, 74 notes — 1 known failure: mock_run hardcodes 52 beats (fix: 52 -> 74)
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
  pass has since updated `echo_validate.py` to expect 74 / 93 and to
  call `D3.register()` itself, so the whole-tree check passes clean.
- **Still open (not fixed here):** `mock_run.py` `_trials_checks`
  still hardcodes 52 trial beats — one-line fix, 52 → 74. The mock
  build itself already handles the new beats: 425 actors spawned,
  81 TriggerBoxes, 74 Notes, 6 PlayerStarts, 20 lights, 0 other
  failures.
