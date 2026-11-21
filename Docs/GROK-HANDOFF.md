# ECHO — Handoff for a local Grok / Claude agent

**Status: NOT YET IN EFFECT.** Hunter said (Nov 21, 2026): do not
hand off yet — Cooper's job is to make the Unreal build as easy as
possible first, and keep building. This file exists so that when
Hunter does say go, the local agent starts from a complete brief
instead of a chat thread. Do not act on this file until Hunter says
so.

## What this repo is

ECHO is a story-first Unreal Engine 5.8 game built from Hunter's
screenplay `Script_27.docx.pdf` (in `workspace/user/files/`, not in
this repo). Dr. Rivers, CEO of Rivers Industries, unveils the Echo
AI car; his wife Isabella is murdered in a home robbery; he builds
a time machine (Project Isabella), kills the 2010 murderer in a 2008
trial, and creates an altered timeline with a Death Squad, WW3, and
teen Josh (with Ava, Dylan, Charlie) who remembers the original
timeline and tries to fix it, ending in 1989 Miami High with young
Rivers. The design target is **between Uncharted and GTA 6**:
very story-based, side quests, open-world aspects, the world changes
as time travel happens, very realistic and detailed. **This is a
student/indie prototype, not a AAA build** — one person (Cooper, a
remote agent) built the data; no team, no budget, no Unreal Editor
run has happened yet.

## What is done (all local, all validated offline, none run in Unreal)

- **528 campaign beats** (556 in the data with 28 Rivers
  interludes), 650 triggers, 41 quests (26 hub + 15 historic),
  120 subtitled, 108 VO beats / 217 lines (scripted, no recording).
- **Story**: intro (33 beats) → Trial 1 (20) → Trials 2–7 (93) →
  Josh arc (95) → hub quests (104) → anchors (34) → historic
  H1–H10 (92) → rescue anchors (11) → epilogue (6). Full-campaign
  walk: 166 beats, P → E, one save (`Docs/campaign-walk.md`).
- **Three vertical slices**: slice 1 (first ~30 min, 53 beats),
  slice 2 (Josh first hour, 52 beats), slice 3 (Miami finale +
  epilogue, 27 beats). Specs in `Docs/vertical-slice*.md`.
- **Systems**: timeline ripple S0→S5 (10 states, `FULL_LADDER`),
  save/load v3 (atomic, `.bak` fallback), dialogue choices with
  real flags, puzzles, patrols, combat (36 encounters), traversal
  (10 routes), weapons (7, 4 new), difficulty (Story / Normal /
  Hard), set pieces, time-travel anchors + field rig, New
  Game+ (9 ending lenses, deterministic `ending_for()`), original
  HUD (no GTA/RDR HUD, fictional brands only), accessibility
  (subtitles, 4 colour-blind modes, difficulty multipliers).
- **Assets**: 78 sourced Poly Haven CC0 assets on disk (18 models,
  10 HDRIs, ~273 MB in `Content/ECHO/Imported/`), catalogue 23/24,
  lighting rigs for 37 maps, 74+ dressing items, 3 public-domain
  OGG files. Import checklist: `Docs/ASSETS-SOURCED.md` §4.
- **Unreal-ready pack**: `Docs/UNREAL-BUILD-GUIDE.md` (the
  step-by-step laptop guide — start there), `unreal_ready.py`
  (`UR.report()`, `UR.missing_material_instances()`,
  `UR.write_checklist()`), and this file.
- **Validators**: `echo_validate.py`, `intro_validate.py`,
  `deepen3_validate.py`, `audit6.py`, `Kit/tools/mock_run.py` —
  all pass. Every QA case (VS-01–VS3-12, CE-01–CE-08, SC-01–SC-06,
  CW-01–CW-12, D4-01–D4-10, RV-01–RV-05) is **NOT RUN**.

## What is NOT done (your actual job)

1. **Nothing has run in Unreal.** No PIE, no lighting bake, no
   in-engine screenshot, no `.uasset` edits. The greybox maps,
   directors, and dressing exist as Python data and greybox level
   builders only.
2. **78 Material Instances do not exist yet.** Create them per
   `Docs/UNREAL-BUILD-GUIDE.md` §4, then uncomment the matching
   lines in `settings.py` `SOURCED_MATERIAL_OVERRIDES` (all 78
   lines are present now).
3. **UMG widgets** (7 checklists in `menus.py`), **NPC Blueprints**
   (6 specs in `npc_ai.py`), **weapon Blueprint + anim, spider mesh
   + laser, elevator car, `BP_Convoy`, `BP_RiversCar`,
   `BP_GetawayCar`** — specs/scaffolds only.
4. **MetaHuman cast, Echo car mesh, Fab downloads, MRQ presets**
   for the new cinematics, **VO recording**.
5. **Playtests**: run every QA case in `Docs/qa-playtest.md` in PIE
   and fix what fails. The validators are the arbiter offline; PIE
   is the arbiter in-engine.

## Task order (slice 1 first — do not start anywhere else)

1. `Docs/UNREAL-BUILD-GUIDE.md` §1–§4: clone/pull, open in UE 5.8,
   import the 78 assets, create the 78 Material Instances.
2. `ECHO_STAGES=slice python echo_build_all.py`, bake lighting,
   PIE through VS-01–VS-12. Fix failures, take the first real
   screenshots into `Docs/screenshots/`.
3. Slice 2 (VS2-01–VS2-12, CE-01–CE-08), then slice 3
   (VS3-01–VS3-12).
4. Trials → hub → anchors → historic → rivers → all
   (full-campaign walk CW-01–CW-12).
5. Then: MetaHumans, Echo car mesh, Fab gaps, UMG widgets, NPC
   Blueprints, MRQ presets, VO.

## Decisions only Hunter can make (do not decide these yourself)

- **Q1–Q10** in `Docs/design-doc.md` — including who fires in 1989
  (Q1; J19.4 currently ends on black, no ripple, validator asserts
  that), save-Ava / save-Isabella branching, and the sensitive
  content (school gunfight, child killing, suicide).
- **Trial 1 look**: `T1_LOOK` is `"night"` in the data; the script
  says 11 AM. Leave it as night until Hunter says otherwise.
- **Trials 2–7 targets**: invented fictional Lakemont figures, not
  Hunter-approved. Do not present them as his choices.
- **Miami High name**: a real school name is used in the script;
  the game uses a fictionalised name. Do not change it without him.
- **1939 Germany content**: none built, needs Hunter's explicit
  call. Do not build it.
- **GAP-6**: direct-path S2a→S3 and S3a→S4 transitions are silent
  entry moves (no ripple wave, no headache). Hunter's call whether
  to stage them.
- **Default ending**: a main-path-only run earns The Erased (five
  live ripples erase undone side quests), not The Quiet Return.
  Working as designed; Hunter's call whether to change it.

## Hard rules (from Hunter and from the build)

- **No child killing playable, staged, or choosable anywhere.**
  The Khan scene is a non-playable flash only (Timeline Sight, no
  dialogue/combat — the validator enforces this).
- **No 1939 Germany rescue.** No exceptions without Hunter.
- **Fictional brands only** (Lakemont Ledger, Lucky Star Deli).
  The real brands in Hunter's mockups (e.g. Budweiser, Chicago
  Tribune) must never ship.
- **Original HUD only** (`hud.py`). The GTA/RDR-style HUD in the
  mockups must never ship.
- **No C++ unless you add it deliberately** — the project has none;
  movement is the stock Third Person Blueprint. Blueprints are
  binary: edit them in the editor, do not hand-edit `.uasset` files.
- **Do not claim an editor run you did not do.** If you did not run
  PIE, say so. The validators are offline checks, not playtests.

## Files to read first (in this order)

1. `COOPER_BUILD_NOTES.md` — the build log; read the latest section
   first, it is the state of record.
2. `Docs/UNREAL-BUILD-GUIDE.md` — the laptop steps.
3. `Docs/game-systems.md` — systems, counts, and the current totals.
4. `Docs/ASSETS-SOURCED.md` (§4 import checklist, §5 the 78 keys).
5. `Docs/vertical-slice.md` — slice 1, your first target.
6. `Docs/design-doc.md` — the story, timeline states S0–S5, Q1–Q10.
7. `Docs/qa-playtest.md` — every QA case; all NOT RUN.
8. `Docs/design-realism.md` + `Docs/design-realism-4.md` — the
   visual bar (lighting, dressing, HDRI, measured stand-ins).

## Repo layout

- `Content/Python/echo_kit/` — all game logic (beats, directors,
  validators, `unreal_ready.py`, `editor_tools.py`).
- `Content/Python/echo_build_all.py` — the editor entry point
  (`ECHO_STAGES=<stage> python echo_build_all.py`).
- `Content/ECHO/Imported/` — sourced Poly Haven assets on disk.
- `Docs/` — design docs, plans, QA, this handoff, the build guide.
- `Kit/` — setup scripts and tools (`Kit/tools/mock_run.py`).
- `Content/ThirdPerson/` — stock template content (movement).
- `Content/Python/echo_kit/echo_validate.py` — run before every
  commit; it must print PASSED.
