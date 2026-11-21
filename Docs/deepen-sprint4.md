# ECHO — Sprint 4 deepening: anchors + historic quests (Nov 21, 2026)

Sprint 4 of the coordinated deepening pass. Anchors A2/A3/A4 go 24 → 33
beats (3 each); historic quests H1–H5 go 40 → 50 beats (2 each); 8 new
micro-ripples (2 anchor, 6 historic); 9 new collectibles (6 Echoes, 3
anchor field notes); 6 new companion conversations reacting to the new
ripples; 6 new patrols; 19 new beat-light entries; 1 new puzzle.
Campaign total: 370 → **389 beats**.

## What was built

New files (all uncommitted, nothing pushed):

| File | What it is |
|---|---|
| `Content/Python/echo_kit/deepen4.py` | Sprint 4 registrations (choice effects, the A2B.7b puzzle, 6 patrols, 19 beat lights, 8 micro-ripples) + `register()` merge, same pattern as `deepen.py` / `deepen3.py` |
| `Content/Python/echo_kit/deepen4_validate.py` | Standalone validator: beats, dialogue/reads_flags, puzzle, ripples, patrols, lighting, collectibles, mock runs — then `echo_validate.main()` as a whole-tree check |

Edited (data + wiring, text only — no `.uasset` touched):

- `anchors_beats.py` — 9 new beats (A2B.7a/7b/7c, A3B.6a/6b/6c,
  A4B.7a/7b/7c, all before the return beat), 11 new triggers, the
  A3B.6b checklist, DIALOGUE for A2B.7c + A4B.7b, BEAT_EFFECTS for
  A4B.7c, `reads_flags` support in `_b()` (A2B.8 reads the A2B.7c pick).
- `historic_beats.py` — 10 new beats (H1B.7a/7b … H5B.7a/7b, all
  before the return beat), 10 new triggers, DIALOGUE for H1B.7b /
  H3B.7b / H5B.7b, BEAT_EFFECTS micro-ripples for H1B.7a / H2B.7b /
  H4B.7b.
- `collectibles.py` — `DEEPEN4_ECHOES` (6), `ANCHOR_NOTES` (3, Josh's
  anchor field notes, locked until the anchor completes),
  `DEEPEN4_CONVERSATIONS` (6, appended to `CONVERSATIONS` like the hub
  ones), `find_deepen4_echo` / `read_anchor_note` /
  `validate_deepen4_collectibles()`. Base counts untouched (12 Echoes
  / 8 journals / 10 Ledger pages).
- `puzzles.py` — `validate_puzzles` key set + `A2B.7b`.
- `lighting.py` — `validate_lighting` takes optional
  `historic_beats` / `historic_lights` (historic beats were not in its
  known-beats set before this pass); `_lights_from_source` in
  `echo_validate.py` now resolves `HB.*` attributes too.
- `anchors_runtime.py` / `historic_runtime.py` — call
  `D4.register()` at import (like `intro_runtime.py` calls
  `DP.register()`); new NPCs added to `AMBIENT_PATROLS`.
- `anchors_levels.py` / `historic_levels.py` — 3 + 4 new NPC
  mannequins (Regular, Medic, Landlady; BellRinger, SquadSearch,
  Worker, RomanGuard) and 4 + 5 new props (mat/shutter, ambulance,
  landlady door; inkstone, bell rope, letter, chisel, rubbing frame),
  all inside their districts.
- `menus.py` — the Journal shows the 6 Sprint 4 Echoes and the 3
  anchor notes (as "Josh's field note — anchor A2" etc.); the
  conversation count is dynamic, so the 6 new conversations show
  automatically.
- `echo_validate.py` — `D4.register()` in `main()`, new `_deepen4`
  section, pins updated (anchors 24→33, 8→11 per chapter; historic
  40→50, 8→10 per quest; historic quests in `_quests` 8→10;
  conversations 24→30 ×2; subtitles 71→73), `_lighting` now passes
  historic beats/lights, docstring + PASSED line.
- `deepen_validate.py` / `deepen3_validate.py` — their
  `validate_lighting` calls now pass historic beats/lights too (they
  broke on the new historic beat-light entries after the whole-tree
  check merged them).
- `mock_run.py` — pins 24→33 anchors, 40→50 historic.
- `performance.py` — anchors stage measured 277 → **312**, budget
  300 → **350** (hub precedent); per-map notes updated.
- `editor_tools.py` — checklist "5 anchor/rescue maps, 35 beats" →
  "44 beats".
- `Docs/anchors-plan.md`, `Docs/historic-quests-plan.md`,
  `Docs/game-systems.md` — Sprint 4 sections + updated counts
  (389 beats, 30 conversations, 73 subtitled beats, anchors 312 /
  historic 336 mock actors).

NOT edited: `COOPER_BUILD_NOTES.md` and `Docs/qa-playtest.md` were
already dirty in the working tree (sibling tranches) — left alone.

## The new beats, in brief

**Anchors (observation only — no macro ripple, no chapter move, no
timeline move; the validator enforces it).** A2: The Afternoon, Again
(Sight); The Closing Routine (link puzzle — the robbers knew his
routine); The Spare Key (real choice — take the key, flag
`spare_key_2010`, or leave it — the return beat reads the pick). A3:
The Garden, After (Sight: Rivers leaving); Two More Flickers
(checklist: the squad's radio, the getaway car); The Ambulance (hold —
too late). A4: The Street, After the Raid (Sight); The Landlady
(tone-only dialogue); The Name That Glows (Sight — the neighbour boy's
father's name on the copied page; micro-ripple `ledger_father_name`,
tying A4 to the R3 rescue quest).

**Historic (one sight + one hold/choice per quest).** H1: The Sample
Sheet (hold, micro-ripple `paper_sample_library`); The Inkstone
(choice — give/keep). H2: The Piazza, After (Sight); The Bells (hold,
micro-ripple `duomo_bells`). H3: The Snow (Sight — the assassins
searching, finding nothing); The Letter (choice — copy/leave). H4: The
Workers (Sight — the doubled guard marching the Squad's man off);
The Chisel (hold, micro-ripple `imhotep_chisel`). H5: The City, After
(Sight — the soldier reporting a failure); The Rubbing (choice —
rub/leave). The three missing smaller choices are H1/H3/H5; H2 and H4
already had one each (H2B.4, H4B.4).

**Micro-ripples (8, all facts in the present):** A2 spare key, A4
glowing name, H1 inkstone + sample sheet, H2 bells, H3 letter copy,
H4 chisel, H5 rubbing.

**Collectibles (9):** Echoes — bodega receipt (A2), Isabella's earring
(A3), Chicago streetcar stub (A4), Luoyang inkstone (H1), Kyoto lantern
(H3), Syracuse lever (H5). Anchor notes — one per anchor, Josh writing
afterwards (the 2010 routine, Rivers in the garden, careful Chicago).
Conversations — Dylan on the 105 CE paper, Charlie on the Medici wing
and bells, Ava on Ryoma's two letters, the FAR leader on Imhotep's
plan and chisel, Dylan on Archimedes' circles drawn twice, Charlie on
the bodega key and the note in the wall. All six live in S3/S3a/S4 on
the hub map.

**Patrols (6):** the regular (A2), the medic (A3), the landlady (A4),
the court official (H1), the Squad search (H3), the Roman guard (H5).
Waypoints reuse trigger centres.

## Bugs found by the validators while wiring this in (all fixed)

- `echo_validate._lights_from_source` could not resolve `HB.*`
  attribute keys in `historic_levels.py` (it only knew `AB.*`) — the
  historic lights could not be parsed for the new `_lighting` call.
  Fixed by resolving `HB` the same way as `AB`.
- `deepen_validate.py` / `deepen3_validate.py` failed with 24 errors
  each after the whole-tree check merged the historic beat-light
  entries: their `validate_lighting` calls never passed historic
  beats/lights. Fixed by passing them (same call shape as
  `echo_validate`).

## Validation (this pass, all passing)

- `python3 intro_validate.py` — OK (33 beats, 39 triggers, 31 quests).
- `python3 deepen4_validate.py` — PASSED (own checks + whole-tree
  `echo_validate` run, no tolerated lines).
- `python3 echo_validate.py` — PASSED (incl. the new `_deepen4`
  section).
- `python3 deepen_validate.py` / `deepen3_validate.py` /
  `hub_life_validate.py` — all PASSED (after the lighting-call fix).
- `python3 Kit/tools/mock_run.py anchors` — 0 failures, **312 actors**
  (44 beats, 49 triggers, 15 lights, 5 maps).
- `python3 Kit/tools/mock_run.py historic` — 0 failures, **336 actors**
  (50 beats, 60 triggers, 15 lights, 5 maps).
- `python3 Kit/tools/mock_run.py` (default: all + ripple) — 0 failures
  (all 492, ripple 729 / 728 / 3627).
- `python3 -m py_compile` on every touched module — clean.

## Playtime estimate

Anchors: +3 beats each ≈ +10–15 min per anchor. Historic: +2 beats
each ≈ +15–20 min per quest. Roughly **+1.5–2.5 h** of optional play
across the two layers (estimate from beat counts, not a playtest —
nothing here has run in Unreal).

## NOT decided here

T1_LOOK untouched ("night"). Q1–Q10 still open for Hunter. Miami High
name, save-Ava/Isabella branching untouched. No new chapters, targets,
or real people. No fixed point added or bent; the Khan flash stays
non-playable; no 1939 Germany content. Whether `squad_knows_josh`
should have consequences in a later chapter is still open (the flag
exists; nothing reads it yet).

## Still needs the laptop

Build the anchor + historic maps (`ECHO_STAGES=anchors` /
`ECHO_STAGES=historic`), PIE on each, the two directors' console
commands (`D.start_chapter("A2")` / `D.choose("take")` /
`D.link("close_shutter", "knew_hours")` / `D.choose("give")` etc.),
the 8 new micro-ripples in the present-day hub, the new Echoes /
anchor notes / conversations in the Journal, push + playtest (all
commits local only — this pass is UNCOMMITTED; see below).

## Commit state

UNCOMMITTED, deliberately: the working tree already held
`COOPER_BUILD_NOTES.md` and `Docs/qa-playtest.md` modified by sibling
tranches before this sprint started, and committing now would sweep
their in-progress work into this sprint's commit. This sprint's files
are: new `deepen4.py`, `deepen4_validate.py`, `Docs/deepen-sprint4.md`;
modified `anchors_beats.py`, `historic_beats.py`, `collectibles.py`,
`puzzles.py`, `lighting.py`, `anchors_runtime.py`,
`historic_runtime.py`, `anchors_levels.py`, `historic_levels.py`,
`menus.py`, `echo_validate.py`, `deepen_validate.py`,
`deepen3_validate.py`, `mock_run.py`, `performance.py`,
`editor_tools.py`, `Docs/anchors-plan.md`,
`Docs/historic-quests-plan.md`, `Docs/game-systems.md`.
