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

- **1072 campaign beats** (1124 in the data with 52 Rivers
  interludes), 1,282 triggers, 97 quests (57 hub + 40 historic),
  298 subtitled, 263 VO beats / 527 lines (scripted, no recording).
- **Story**: intro (33 beats) → Trial 1 (20) → Trials 2–7 (149) →
  Josh arc (155) → hub quests (302) → anchors (64) → historic
  H1–H40 (332) → rescue anchors (11) → epilogue (6). Full-campaign
  walk: 214 beats, P → E, one save (`Docs/campaign-walk.md`).
- **Three vertical slices**: slice 1 (first ~30 min, 53 beats),
  slice 2 (Josh first hour, 67 beats), slice 3 (Miami finale +
  epilogue, 35 beats). Specs in `Docs/vertical-slice*.md`.
- **Systems**: timeline ripple S0→S5 (10 states, `FULL_LADDER`),
  save/load v6 (atomic, `.bak` fallback, checksum guard, chapter
  select, NG+ carry-over, autosave checkpoints, named save slots,
  backup rotation, playtime tracking, Rivers autosave checkpoints,
  slot labels, quick slot, integrity report), dialogue choices
  with real flags (258 dialogue beats, 520 options), puzzles (79),
  patrols (98), combat (72 encounters), traversal (16 routes),
  weapons (14), difficulty (Story / Normal / Hard), set pieces (16),
  cinematics (29 sequences, MRQ specs for all 29), time-travel
  anchors + field rig, New Game+ (24 ending lenses, deterministic
  `ending_for()`), original HUD (no GTA/RDR HUD, fictional brands
  only), accessibility (subtitles, 4 colour-blind modes, difficulty
  multipliers, high contrast, photosensitivity strict mode).
- **Assets**: 108 sourced Poly Haven CC0 assets on disk (33 models,
  15 HDRIs, ~428 MB in `Content/ECHO/Imported/`), catalogue 23/24,
  lighting rigs across the maps (`graphics_detail` 1/3/4/5/6/7/8/9/10),
  34 public-domain OGG/OGA files, 77 SFX events, 41 music cues. Import checklist:
  `Docs/ASSETS-SOURCED.md` §4.
- **Unreal-ready pack**: `Docs/UNREAL-BUILD-GUIDE.md` (the
  step-by-step laptop guide — start there), `unreal_ready.py`
  (`UR.report()`, `UR.missing_material_instances()`,
  `UR.write_checklist()`), `Docs/qa-audit-15.md` (the QA audit:
  what was checked, what is NOT RUN, top 10 in-engine risks),
  and this file.
- **Validators**: `echo_validate.py`, `intro_validate.py`,
  `deepen3_validate.py`, `audit6.py`, `Kit/tools/mock_run.py` —
  all pass. Every QA case (567 in `Docs/qa-playtest.md`) is
  **NOT RUN**.

## What is NOT done (your actual job)

1. **Nothing has run in Unreal.** No PIE, no lighting bake, no
   in-engine screenshot, no `.uasset` edits. The greybox maps,
   directors, and dressing exist as Python data and greybox level
   builders only.
2. **108 Material Instances do not exist yet.** Create them per
   `Docs/UNREAL-BUILD-GUIDE.md` §4, then uncomment the matching
   lines in `settings.py` `SOURCED_MATERIAL_OVERRIDES` (all 108
   lines are present now).
3. **UMG widgets** (7 checklists in `menus.py`), **NPC Blueprints**
   (6 specs in `npc_ai.py`), **weapon Blueprint + anim, spider mesh
   + laser, elevator car, `BP_Convoy`, `BP_RiversCar`,
   `BP_GetawayCar`** — specs/scaffolds only.
4. **MetaHuman cast, Echo car mesh, Fab downloads, MRQ presets**
   for the 29 cinematics, **VO recording**.
5. **Playtests**: run every QA case in `Docs/qa-playtest.md` in PIE
   and fix what fails. The validators are the arbiter offline; PIE
   is the arbiter in-engine.

## Task order (slice 1 first — do not start anywhere else)

1. `Docs/UNREAL-BUILD-GUIDE.md` §1–§4: clone/pull, open in UE 5.8,
   import the 108 assets, create the 108 Material Instances.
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
- **Default ending**: a main-path-only run earns The Witness
  (witness outranks erased in `LENS_ORDER` since sprint 8 of 10;
  the erased lens is still earned on that run, alongside witness,
  named, echo, and quiet return). Working as designed; Hunter's
  call whether the lenses should need side-quest flags instead of
  main-path picks.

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
- **C++ is real code now, not a plan** — `Source/ECHO/` holds the
  core module (code sprint 1), combat (code sprint 2), enemy
  AI (code sprint 3), the save converter (code sprint 4), the
  fail-state listener + non-lethal takedown state (code sprint 5),
  the full mantle vault + Timeline Sight (code sprint 6), and the
  beat-level time-travel gate + headache recovery (code sprint 7),
  tool effects + companion behaviours (code sprint 8), and
  the field-rig anchor jump (code sprint 9), the cinematics
  + set pieces director (code sprint 10), and the HUD + save/load
  menu code-behind (code sprint 11), the level loading for
  anchor maps + the four set-piece state machines (code sprint 12),
  and the dedicated pause menu + the C++ Python-save writer
  (code sprint 13), and the Timeline Sight + flare/smoke visuals,
  the GameInstance home, and load-side checksum verification
  (code sprint 14), and the incapacitated fall-down, lockpick
  movement cancellation, the wider Timeline Sight highlight set,
  and the flare/smoke audio hooks (code sprint 15), and the MRQ
  presets, the fall montage, and the Niagara smoke hook
  (code sprint 16), and the 4 referenced sequences via
  `ULevelSequencePlayer` + the music / lighting / sound wiring
  (code sprint 17), and the Chaos destruction hook, the convoy
  vehicles, and the four tool sounds in the Python audio data
  (code sprint 18), and the full-module compile-readiness
  audit (code sprint 19), and the SoundMix, the paper-tear
  ripple material hook, and the rotor Niagara hook
  (code sprint 20), and the director hooks — record_playtime on
  save, far_trust in available_choices, and the Trials 4–7
  autosave checkpoint gap (code sprint 21), and the beat hook
  wired into every C++ director plus the second full-module
  compile-readiness audit (code sprint 22), and the first C++
  dialogue director (code sprint 23), and the first C++ quest
  director (code sprint 24), and the first C++ anchor director
  (code sprint 25), and the first C++ historic director (code
  sprint 26), and the first C++ trials director (code sprint
  27), and the first C++ anchor-chapter director (code sprint
  28), and the third full-module compile-readiness audit (code
  sprint 29), and the first C++ hub director (code sprint 30), and
  the first C++ campaign director (code sprint 31), and the first
  C++ intro director (code sprint 32), and the save-slot delete
  (code sprint 33), and the fourth full-module compile-readiness
  audit (code sprint 34), and the first C++ epilogue director
  (code sprint 35), and the first C++ quest journal viewer
  (code sprint 36), and the first C++ collectibles journal
  viewer (code sprint 37), and the first C++ collection
  path (code sprint 38), and the first C++ conversation
  session (code sprint 39), and the Erased-log ripple write
  for conversations (code sprint 40), and the Timeline Sight
  hold completion hook into the award path (code sprint 41),
  and the scrip shop spend path (code sprint 42), and the
  Python-side scrip purchases round-trip (code sprint 43),
  and the fifth full-module compile-readiness audit
  (code sprint 44), and the packaging + staging config
  (code sprint 45), and the QA triage + PIE checklist
  (code sprint 46), and the offline QA coverage expansion
  + the small blocked items (code sprint 47), and the
  NARRATION table mirror + the next offline tranche
  (code sprint 48);
  all forty-eight
  are written and validator-checked,
  NOT compiled. See `Docs/cpp-module.md`, `Docs/cpp-combat.md`,
  `Docs/cpp-ai.md`, `Docs/cpp-save-converter.md`,
  `Docs/cpp-failstate.md`, `Docs/cpp-movement.md`,
  `Docs/cpp-timetravel.md`, `Docs/cpp-tools-companions.md`,
  `Docs/cpp-anchor-jump.md`, `Docs/cpp-cinematics.md`,
  `Docs/cpp-hud-menus.md`,
  `Docs/cpp-levels-statemachines.md`,
  `Docs/cpp-pause-savewriter.md`,
  `Docs/cpp-visuals-gameinstance.md`,
  `Docs/cpp-polish-sprint15.md`,
  `Docs/cpp-mrq-montage-niagara.md`,
  `Docs/cpp-sequences-audio.md`, and
  `Docs/cpp-destruction-vehicles.md` before
  touching them. Blueprints are binary: edit them in the editor,
  do not hand-edit `.uasset` files.
- **Do not claim an editor run you did not do.** If you did not run
  PIE, say so. The validators are offline checks, not playtests.

## Files to read first (in this order)

1. `COOPER_BUILD_NOTES.md` — the build log; read the latest section
   first, it is the state of record.
2. `Docs/UNREAL-BUILD-GUIDE.md` — the laptop steps.
3. `Docs/game-systems.md` — systems, counts, and the current totals.
4. `Docs/ASSETS-SOURCED.md` (§4 import checklist, §5 the 108 keys).
5. `Docs/vertical-slice.md` — slice 1, your first target.
6. `Docs/design-doc.md` — the story, timeline states S0–S5, Q1–Q10.
7. `Docs/qa-playtest.md` — every QA case; all NOT RUN.
8. `Docs/qa-audit-14.md` — the QA audit: what was checked, what
   is NOT RUN, and the top 10 in-engine risks.
9. `Docs/design-realism.md` + `Docs/design-realism-4.md` — the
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
