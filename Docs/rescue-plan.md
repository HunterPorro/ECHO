# ECHO — Rescue anchors R1/R2/R3 (Nov 21, 2026)

Hunter, on a voice call Nov 21, 2026, asked for the game to be longer
than the ~8–12 hour estimate, with more time-travel side quests in the
past where the main character can save historic figures the Death Squad
is trying to kill (e.g. ancient China), with ripples back in the present.
He approved building that, told Cooper to go in depth on all current
sections, choose his own sprints, and keep building.

These three quests are the short rescue counterpart to the five historic
quests H1–H5 (`Docs/historic-quests-plan.md`). The difference, kept
deliberately:

| | Historic H1–H5 | Rescue R1–R3 |
|---|---|---|
| Length | 8 beats each (40 total) | 3–4 beats each (11 total) |
| Method | puzzles + a save choice (intervene / distract) | warn / hide / misdirect |
| Ripple | always applies on the final beat | only sticks if Josh **warned** the figure first (R1/R2); R3 always |
| Figures | real historical adults | a Tang astronomer, young Temujin, a Chicago neighbour boy |

R1 (Tang Chang'an, 8th century) and H1 (Luoyang, 105 CE) are both
China-era anchors — different eras, different figures, different
concepts. Keep them distinct: H1 is about saving the inventor of
paper; R1 is about warning a court astronomer and walking him to the
city gate.

## The three quests

- **RQ_CHINA — "The Scholar of Chang'an"** (R1, new map
  `L_Anchor_Changan`): warn the court astronomer, leave 2 false
  trails for the squad, walk him to the city gate. Warn choice sets
  `warned_scholar`; the final beat applies micro-ripple
  `saved_scholar_changan` only if that flag is set.
- **RQ_KHAN — "The Boy on the Steppe"** (R2, new map
  `L_Anchor_Steppe`): warn the camp, hide young Temujin in the felt
  tents (hold 3 s), lead the squad away with 2 false trails. Warn
  choice sets `warned_camp`; the final beat applies `saved_temujin`
  only if that flag is set. **The squad never reaches the boy. No
  child is harmed, no killing is playable, no combat against a child
  exists anywhere in this module — the validator enforces it** (it
  rejects any beat or dialogue line containing "kill the boy",
  "shoot the boy", "harm the boy", and the same for Temujin / the
  child).
- **RQ_CHICAGO — "The Neighbour Boy"** (R3, existing map
  `L_Anchor_Chicago1900s`, the A4 map): find the boy in the alley,
  hide him (hold 3 s), walk him to the streetcar. No warn gate — the
  final beat always applies `saved_chicago_boy`.

All three unlock after ch. 13b (the field rig), are listed as anchors
`R1`/`R2`/`R3` in `time_travel.py`, and return to ch. 13b on
`L_Josh_FAR`. Josh stays on 13b throughout — rescue quests never set
`gs.chapter`, exactly like the observation anchors. A rescue always
succeeds as a rescue (the figure lives). Whether the present
*remembers* it is the separate micro-ripple, and only sticks if Josh
warned the figure first (R1/R2). If he stayed silent, the rescue
still works, but nobody remembers — the final beat says so plainly.

## The Khan exception, stated plainly

The main-story fixed points (Isabella's death, Cortaz's death, Ava's
death, the Capone erasure, Rivers' suicide) stay fixed and are still
enforced by `time_travel.touch_fixed_point`. The Khan erasure is the
ONE exception Hunter approved on Nov 21: the Death Squad is trying
to kill young Temujin and Josh can save him. The rescue works by
misdirection — warn, hide, lead away — never by fighting the Squad
at the target. The design doc's "Mongolia 1100s and Germany 1939 are
visions only" rule is superseded for the Khan rescue only. **A 1939
Germany rescue was deliberately NOT built** (sensitive territory;
Hunter did not ask for that one specifically; it needs his explicit
call on who and where). The validator checks that no 1939/Germany
rescue exists.

## Implementation

- `rescue_anchors.py` (new): `QUESTS` (3), `BEATS` (11), `DIALOGUE`
  (R1B.2, R2B.2), `CHECKLIST` (R1B.3, R2B.4), `TRIGGERS` (13),
  `RescueDirector` (pure: `start()` / `next_beat()` /
  `complete_beat()`, in-order only, applies the micro-ripple on the
  final beat, hands back to 13b), `validate_rescue_anchors()` (beat /
  trigger / checklist / dialogue consistency, bounds, ripple
  existence, the banned-phrase safety check, and a pure simulation of
  all three quests end to end — warn path, silent path, out-of-order
  rejection, pre-rig rejection).
- `anchors_beats.py`: `MAP_R1` / `MAP_R2` constants, `MAP_BOUNDS` and
  `MARKS` for the two new maps. Rescue chapters are NOT in
  `AB.CHAPTERS` (that table requires exactly 8 beats per chapter; the
  rescue beats live in `rescue_anchors.py`).
- `anchors_levels.py`: districts / props / NPCs / lights for both new
  maps; `_gameplay()` places rescue triggers, checkpoints and notes
  alongside the anchor ones (R3's triggers land on the A4 map);
  `build_all()` now builds 5 maps.
- `time_travel.py`: anchors `R1`/`R2`/`R3` (unlocked by 13b) +
  3 `(Rn, save_*)` entries in `MICRO_RIPPLES` + the two new maps in
  the validator's allowlist + a comment on the Khan exception at
  `FIXED_POINTS`.
- `dialogue.py`: `CHOICE_EFFECTS` for the two warn picks
  (`warned_scholar`, `warned_camp`); `validate_dialogue` takes an
  8th `rescue_dialogue` dict.
- `accessibility.py`: the two rescue dialogue beats have subtitles
  (default speaker Josh); `audio.py` VO covers them (44 dialogue
  beats total now).
- `visual_design.py`: palettes `A0800` (Chang'an: lantern-lit dusk,
  ink and lacquer) and `A1100` (steppe: cold clear night, felt and
  firelight), 4 dressing items per new map, `MAP_PALETTE` entries.
- `lighting.py`: `SteppeMoon` added to `DIRECTIONAL_LABELS`.
- `packaging.py`: `rescue_anchors` added to `RUNTIME_MODULES` +
  `PORT_TABLE` (beat tables port as DataTables with the director).
- `mock_run.py`: the `anchors` target now expects 35 beats, 39
  triggers, 35 notes, 5 PlayerStarts, 277 actors.

## Validation

`echo_validate.py` `_rescue` section: `validate_rescue_anchors()`
plus the counts (11 beats, 3 quests, 13 triggers), the anchor
wiring (R1/R2/R3 in `time_travel.ANCHORS`, unlocked by 13b), the warn
flags, the no-1939 check, and the CHAPTER_MAP check. `mock_run.py
anchors`: 277 actors, 0 failures.

## Still needs the laptop

Build the two new maps (`ECHO_STAGES=anchors`), PIE on each, play
the three quests through the rescue director (there is no Unreal
director wrapper yet — `RescueDirector` is pure Python; the laptop
step is a thin PIE wrapper like `anchors_runtime.py`, or the quests
can be driven from the anchors director). The Khan scene's sensitivity
call is Hunter's: the rescue is built warn/hide/misdirect only, and
nothing in it stages a child in danger on screen beyond hiding.
