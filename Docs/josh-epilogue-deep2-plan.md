# Josh arc deepening 2 — Sprint 8 of 10: dialogue + epilogue + ending lenses

Nov 21, 2026. Josh 95 → 107 beats (+12), triggers 126 → 138 in the
Josh module, campaign 582 → 594 beats (622 in the data with the 28
Rivers interludes), triggers 710 → 722, dialogue beats 118 → 128,
subtitled 135 → 145, VO beats 123 → 133 / 247 → 267 lines, ending
lenses 9 → 12, conversations 42 → 48, Josh mock 536 → 578 actors,
campaign walk 154 → 166 beats (slice 2: 47 → 52, middle leg: 29 → 34,
slice 3: 25 → 27).

## What was built

Twelve new Josh beats, all inside the existing chapters and states —
no new chapters, no new maps, no new ripples, no fixed-point touches:

- **Ch. 8 (9 → 11):** J08.5a What You Saw, Again — the first real
  choice played as Unit 14 (tell him what you saw, or stay cold;
  flags `told_squad_flash` / `stayed_cold_squad`). J08.9a The Other
  Timeline — a 3 s Timeline Sight hold, shown, never played, no input.
- **Ch. 11 (5 → 8):** J11.2b Ava's Map (whose marks go on the map),
  J11.3a The Protesters' Names (who carries the list), J11.3b
  Charlie's Route (sewer or roof).
- **Ch. 13 (5 → 8):** J13.1b The Soldier's Name (ask, and the fallen
  soldier is Marek, fictional — or save your breath), J13.2a Smoke
  Talk (reads `sided_dylan_ch9` / `backed_charlie_ch9` from ch. 9),
  J13.3b The Leader's Name (give yours, or hold it back — no invented
  leader name).
- **Ch. 16 (4 → 6):** J16.1b Ava on Comms (keep her echo, or let it
  go), J16.2a The Elevator Song (hum along with Charlie, or stay
  quiet).
- **Ch. 17 (5 → 7):** J17.1b Rivers' Apology (accept, or refuse),
  J17.2a The Lab, After (objective, quiet, fixed point untouched).

Every new dialogue beat is a real choice: 10 dialogue beats, 20
picks, 20 `CHOICE_EFFECTS` entries. The choices change what the
present remembers, never the trial outcome, never a fixed point —
J19.2 still has no effect, J15.3a still has no save-Ava option.

## Three new ending lenses (9 → 12)

- **the_witness** — `told_squad_flash` (J08.5a). "You told him what
  you saw. The Squad remembers you told the truth."
- **the_named** — `soldier_named` (J13.1b). "You asked his name.
  Marek. The memorial remembers it because you did."
- **the_echo** — `ava_echo_kept` (J16.1b). "You kept her voice on
  the comms. Some part of her is still on the line."

Wired into `epilogue.py` (`ENDING_LENSES`, `ending_for()`, NG+
`KEPT_FLAGS_EXACT`), validated by `validate_epilogue()` and by the
new `_josh_deep2()` section in `echo_validate.py`, which plays all
20 picks and checks each flag lands in the shared save.

## Six new walk-and-talks (`JOSH2_CONVERSATIONS`)

Ava in the sewers, Charlie on the roof, Dylan in the smoke, the FAR
leader at the hatch, Charlie in the elevator, Dylan in the lab.
Ava's two are offered before ch. 15 only (she is gone after the
fixed point). Dylan's smoke talk reads the ch. 9 side flags. Journal
now shows 46 Echoes / 10 Ledger / 35 journals / 48 conversations.

## The default ending changed — Hunter's call

The full-campaign walk (first option at every dialogue beat) used to
end on **The Erased** (main path only: the five live ripples erase
the side quests the player never did). It now ends on **The
Witness**: the new Josh choices give the main-path player a witness,
a name and an echo even without side quests, and witness outranks
erased in `LENS_ORDER`. The erased lens is still earned — a
main-path run now earns witness + named + erased + echo +
quiet_return. A cold chapter-select slice-3 run still earns only
The Quiet Return.

This is the system working as designed, not a walk bug — but whether
the new lenses should need side-quest flags instead of main-path
dialogue picks is Hunter's decision, not a validator fix. The walk,
`Docs/campaign-walk.md`, and QA case CW-10 / EL2-05 all record the
new ending. Do not change `LENS_ORDER` or the lens conditions
without his say-so.

## Files

- `Content/Python/echo_kit/josh_beats.py` — 12 beats, 12 triggers.
- `Content/Python/echo_kit/dialogue.py` — `CHOICE_EFFECTS` +20.
- `Content/Python/echo_kit/epilogue.py` — 3 lenses, NG+ flags,
  `validate_epilogue()` Sprint 8 test.
- `Content/Python/echo_kit/vo_script.py` — 10 beats × 2 lines (20
  lines), all scripted, no recording.
- `Content/Python/echo_kit/accessibility.py` — `SPEAKERS` +10,
  Charlie subtitle colour `#E8C8A0` (11.87:1 vs #111111, 13.2:1 vs
  #000000 — passes both bars).
- `Content/Python/echo_kit/lighting.py` — `BEAT_LIGHTS` +12, labels
  that exist on each beat's map.
- `Content/Python/echo_kit/collectibles.py` — `JOSH2_CONVERSATIONS`
  +6, `validate_josh2_collectibles()`.
- `Content/Python/echo_kit/echo_validate.py` — `_josh` 107 + ch.
  11/13/16/17 pins, `_accessibility` 145, `_epilogue` 12, `_vo_script`
  133/267, `_campaign_walk` 166, `_performance` josh 578, `_collectibles`
  48 + josh2 validation, new `_josh_deep2()` section (plays all 20
  picks, checks the 3 lenses, guards J19.2 / J15.3a).
- `Content/Python/echo_kit/deepen3_validate.py` — expected Josh order
  +12, chapter pins 8:11 / 11:8 / 13:8 / 16:6 / 17:7.
- `Content/Python/echo_kit/audit6.py` — totals 594 / 107 / 145 / 133 /
  128 dialogue / 48 conversations, josh mock 578.
- `Content/Python/echo_kit/campaign_walk.py` — 166 beats, middle leg
  34, 43 dialogue picks, ending The Witness, boundaries
  [0, 53, 105, 109, 117, 120, 123, 128, 133, 139, 166].
- `Content/Python/echo_kit/vertical_slice_2.py` — 52 beats, 11
  dialogue picks; segments squad (11 beats) and sewers (8 beats).
- `Content/Python/echo_kit/vertical_slice_3.py` — 27 beats, 9
  dialogue picks; segment confront (7 beats).
- `Content/Python/echo_kit/performance.py`, `editor_tools.py` —
  josh stage 578 actors, VO covers 133 beats.
- `Docs/game-systems.md`, `Docs/qa-playtest.md` (JD2-01–JD2-06 /
  EL2-01–EL2-06, all NOT RUN), `Docs/campaign-walk.md`,
  `Docs/vertical-slice-2.md`, `Docs/vertical-slice-3.md`,
  `Docs/vo-script.md`, `Docs/josh-arc-plan.md`,
  `Docs/historic-h11-h15-plan.md`, `Docs/audio-menus-accessibility.md`,
  `Docs/UNREAL-BUILD-GUIDE.md`, `Docs/trials-anchors-deep2-plan.md`
  (superseded note) — counts updated.

## Validation (all offline, no Unreal)

- `echo_validate.py` — PASSED (incl. the new `_josh_deep2` section).
- `intro_validate.py` — PASSED. `deepen3_validate.py` — PASSED.
- `audit6.py` — 0 FIX (notes only, pre-existing).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).
- `vertical_slice_2.py` — PASSED (52 beats, 11 picks).
- `vertical_slice_3.py` — PASSED (27 beats, 9 picks, cold ending
  still The Quiet Return).
- `Kit/tools/mock_run.py all` — 0 failures (josh 578 actors).
- `py_compile` on every touched module — clean.

## NOT decided here

T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name,
save-Ava/Isabella branching untouched. No 1939 Germany content. No
VO recorded. No new maps, chapters, ripples, or assets. The new
lenses changing the default ending is flagged for Hunter (above) —
do not re-order lenses or gate them behind side quests without him.
