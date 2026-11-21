# ECHO — Anchor chapters + exploration layer (Nov 20, 2026)

Optional anchor chapters (design doc ch. 5 / ch. 8), the exploration /
collectibles / companion layer, and the four design-doc-seeded side
quests — all playable in data + directors, validated offline, not yet
playtested in the editor.

## The anchor chapters — A2, A3, A4

Unlocked when Josh builds the field rig in ch. 13b. All three return
to ch. 13b on `L_Josh_FAR`. They are **observation, not edits**: the
director never plays a timeline ripple, never advances the S-ladder,
never sets `gs.chapter` (Josh stays on 13b), and the return shift
teleports the player back and says to load `L_Josh_FAR`. That is the
whole point of anchors — Rivers could watch, and so can Josh.

- **A2 The Robbery Day (2010, `L_Anchor_Bodega2010`)** — 8 beats.
  Josh watches the bodega, alive, on the day of the robbery: three
  Timeline Sight flickers (checklist), a link puzzle (the robbery was
  planned — `D.link("flicker_door", "cased")`), a real choice (warn
  Dad or stay silent — warn sets the `warned_shopkeeper`
  micro-ripple), a note in the wall (micro-ripple `note_in_wall`),
  and the 2010 keycard (collectible, micro-ripple `keycard_2010`).
- **A3 The Crowded Night (`L_Anchor_RobberyNight`)** — 8 beats.
  The night Isabella died: two robbers (stealth), Rivers' squad
  arriving the same night (Timeline Sight), the door, the shot — and
  then A3B.7, trying to warn her anyway. It touches the
  `isabella_death` fixed point and snaps Josh back with +25 headache,
  by design. Nothing in A3 sticks. That is the chapter's point.
- **A4 Capone's Chicago (early-1900s, `L_Anchor_Chicago1900s`)** —
  8 beats. The Death Squad raid, after: slip past the neighbours
  (stealth), Timeline Sight the raid, take the photograph (an Echo —
  flag `echo_chicago_photo`), pick the right file (the names ledger,
  `D.pick("names")`), answer the neighbour boy, copy the ledger page
  (micro-ripple `ledger_1900s` — the page ends up in Josh's bag in
  the present).

**NOT built, on purpose:** Mongolia 1100s and Germany 1939 are
visions only in the design doc — no maps, no beats for them. The
anchor list in `time_travel.ANCHORS` still names A2/A3/A4 on their
new maps (the old placeholders `L_Josh_Riverside` /
`L_Intro_RiversHome` are gone).

## Sprint 4 deepening (Nov 21, 2026) — anchors 24 → 33 beats

Full record: `Docs/deepen-sprint4.md`. Three new beats per anchor,
inserted before the return beat, in the same tables and directors:

- **A2 The Robbery Day — 11 beats.** A2B.7a The Afternoon, Again
  (Timeline Sight, one more long look at the shop alive); A2B.7b The
  Closing Routine (the sprint's anchor puzzle — link Dad's three
  closing habits to what they prove: the robbers knew his routine);
  A2B.7c The Spare Key (a real choice — take the key from under the
  mat, flag `spare_key_2010`, or leave it, flag `left_spare_key` —
  the return beat A2B.8 reads the pick through `reads_flags`). Two
  new micro-ripples: the spare key, and A4B.7c's glowing name.
- **A3 The Crowded Night — 11 beats.** A3B.6a The Garden, After
  (Timeline Sight: Rivers leaving, not looking back); A3B.6b Two More
  Flickers (a 2-item checklist: the squad's open radio channel, the
  getaway car left running); A3B.6c The Ambulance (hold — it arrives
  too late; it was always going to). Nothing in A3 sticks — A3B.7 is
  still the only beat that touches the fixed point.
- **A4 Capone's Chicago — 11 beats.** A4B.7a The Street, After the
  Raid (Timeline Sight: shutters lifting, one by one); A4B.7b The
  Landlady (tone-only dialogue — what the men in black took); A4B.7c
  The Name That Glows (Timeline Sight: on the copied ledger page, one
  name glows — the neighbour boy's father, tying the anchor to the R3
  rescue quest; micro-ripple `ledger_father_name`).

Observation-only, unchanged: no new beat plays a macro ripple, sets
`gs.chapter`, or moves the timeline. The two new anchor micro-ripples
are facts in the present (a key, a name on a page), the same mechanism
A2B.6/A2B.7/A4B.7 already used. The validator enforces it: every
anchor shift is still a return, and no shift carries a ripple.

## The exploration / collectibles / companion layer

`collectibles.py` — pure data + pure sessions, no `unreal` import.
All four layers are optional and found by playing, not by following
the main objective line. Console use on the laptop:

```
from echo_kit import collectibles as CX
CX.find_echo(gs, "echo_bodega_menu")     # (True, text) or (False, reason)
CX.read_ledger(gs, "S1a")
CX.read_journal(gs, "rivers_journal_2")
CX.conversations_for(gs)                 # what is available right now
s = CX.open_conversation("dylan_bodega"); s.next_line(); s.finish(gs)
```

- **Echoes (12):** objects from erased timelines, Timeline Sight
  only (hold 3 s). Two per anchor map, three on `L_Josh_Riverside`,
  three in 1989 Miami. Finding one records `echo_<id>`. The hub's
  own echoes are the `Q_WORLD_ECHO` quest — this layer is the rest
  of the world, not a duplicate.
- **Lakemont Ledger front pages (10):** one per timeline state, S0
  to S5. The paper rewrites itself when the timeline does, and the
  old front page stays in your bag. Reading one records
  `ledger_<state>`.
- **Rivers' journals (8):** one per era — A1 2008, A2 2010, A3 the
  night, A4 Chicago, A6 1978, A7 1990s, the hub ghost lab, 1989
  Miami. Each is locked until its anchor / chapter is open. Reading
  one records `journal_<id>`. The journals are Rivers' own words as
  the design doc seeds them; they do not decide any design-doc
  question.
- **Companion walk-and-talks (12):** Dylan, Charlie, Ava and the FAR
  leader, three each, that react to place and state — the same
  companion says different things in S1 and in S4. A conversation
  expires when its state passes: talk to them before the ripple, or
  the line is gone. Finishing one records `talked_<id>`, and an
  expired conversation goes in the Erased log with its state.

## The four seeded side quests (hub, playable beats)

The design doc seeded these as lists; this pass makes them playable
in the existing quest system (`quests.py` / `quest_beats.py`, hub map
only, no new director).

- **Q_HUB_TWODADS "Two Dads" (S1, S1a, World):** sit with Dad at the
  counter (hold 3 s), help him restock two shelves (checklist), take
  a photo together at the door (hold 2 s). Reward: story — a photo of
  two dads. Erased at S1b.
- **Q_HUB_SURVIVORS "Survivors" (S2, S2a, World):** find 3 survivors
  in the ruins (checklist), ask about Dylan's parents (dialogue —
  his parents stayed and hid three families), bring supplies back to
  the basement. Erased at S3.
- **Q_HUB_RECRUIT "Recruit the March" (S3, S3a, FAR, +1 trust):**
  recruit 3 marchers (checklist), give the speech at the plaza
  (dialogue), meet the crowd at the wall. Erased at S4.
- **Q_HUB_RESCUE "The Boxed-In" (S4, FAR, +1 trust):** reach the
  boxed-in protesters, get 2 injured protesters out (checklist),
  hold the line at the plaza (hold 5 s). Erased at S5.

## What changed in the shared systems

- `time_travel.py`: A2/A3/A4 now point at the real anchor maps; new
  micro-ripple `(A4, copy_ledger)` -> flag `ledger_1900s`.
- `puzzles.py`: `A2B.4` (link the robbery moments) and `A4B.5` (pick
  the Capone file) — both solve in the validator.
- `dialogue.py`: `A2B.5` warn -> flag `warned_shopkeeper`; stay
  silent is tone-only. `A3B.4` / `A4B.6` are tone-only picks.
- `patrols.py`: seven anchor patrols (Dad, younger Josh, two
  robbers, the squad, the neighbour boy, the squad agent).
- `lighting.py`: `BEAT_LIGHTS` for seven anchor beats; the validator
  now checks anchor lights against anchor bounds.
- `visual_design.py`: new palette `A2010` (clear 2010 afternoon);
  map palettes for the three anchor maps; 12 dressing items across
  them. The editor checklist is now 16 steps (added "build anchors").
- `game_state.py`: `handoff_to_anchor(aid)` / `handoff_anchor_to_present(aid)` —
  chapter stays 13b, timeline does not move, raises before ch. 13b.
- `main.py`: new stage `anchors` (`ECHO_STAGES=anchors`);
  `init_unreal.py` arms the anchors director; `echo_build_all.py`
  imports the three new modules + collectibles.
- `mock_run.py`: new `anchors` target — 24 beats, 26 triggers,
  24 notes, 9 lights (8 point + 1 directional StreetMoon), 3 maps,
  183 actors per run, 0 failures.

## What is verified offline vs what still needs the laptop

Verified: `echo_validate.py` PASSES (exit 0) including the three new
sections (anchors / anchor geometry / collectibles); `intro_validate.py`
passes; `mock_run.py anchors` 0 failures (both asset states);
`mock_run.py` default (all + ripple) 0 failures; `mock_run.py trials`
still 52 beats / 59 triggers, 0 failures.

Sprint 4 (Nov 21, 2026): `echo_validate.py` PASSES including the new
`_deepen4` section; `deepen4_validate.py` PASSES standalone;
`mock_run.py anchors` 0 failures (312 actors: 44 beats, 49 triggers,
15 lights, 5 maps — was 277 / 24 beats). The anchors stage budget went
300 → 350 in `performance.py` (312 measured).

Still laptop-only: build the three anchor maps in the editor
(`ECHO_STAGES=anchors`), Play-In-Editor on each, the anchors
director (`D.start()` / `D.status()` / `D.start_chapter("A2")` /
`D.choose("warn")` / `D.link("flicker_door", "cased")` /
`D.pick("names")` / `D.skip()`), the four new hub quests on
`L_Hub_Lakemont`, and the collectibles console calls above. The
A3B.7 snap-back, the stealth beats, and the return shifts are pure
Python logic until then — their feel is a laptop step.

## Open decisions (unchanged — still Hunter's)

Trial 1 look (night vs script 11 AM, `T1_LOOK` stays `"night"`);
design-doc Q1–Q10; Miami High name; save-Ava/Isabella branching;
Trial 2/3 and Trials 4–7 targets remain inventions flagged as NOT
Hunter-approved. The anchor chapters invent no new targets: A2/A3
are the script's own events, A4's Capone is the design doc's own
anchor, and no anchor touches a fixed point except A3B.7, which is
designed to fail.
