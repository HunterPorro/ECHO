# ECHO — Cooper build notes (overnight, Nov 20, 2026)

Hunter's instruction: work independently overnight, intro first, then Trial 1,
the timeline-change world system, side labs and FAR missions, as detailed as
possible. Mockups are labelled mockups — this VM cannot run Unreal Editor, so
nothing here is an in-editor screenshot.

## 1. Repo inventory (verified Nov 20)

- Clone: `~/workspace/ECHO`, depth-1, 563 files, ~205 MB, `main` branch,
  remote `https://github.com/HunterPorro/ECHO.git` (public since Nov 20).
- `.uproject`: `ECHO.uproject`, EngineAssociation 5.8, "ECHO - cinematic
  third-person action game (Prologue look-dev: The Unveiling)". Plugins:
  PythonScriptPlugin, EditorScriptingUtilities, SequencerScripting,
  MovieRenderPipeline, Niagara, ChaosVehiclesPlugin, EnhancedInput,
  ModelingToolsEditorMode (Editor only).
- **No C++ confirmed: 0 `.cpp` / `.h` files. 525 `.uasset` files. Movement is
  still the stock Third Person template Blueprint**
  (`Content/ThirdPerson/Blueprints/BP_ThirdPersonCharacter.uasset`); there is
  no custom movement code. The only custom gameplay code is the Python
  director `Content/Python/echo_kit/trial1_runtime.py`.
- Maps: `Content/ECHO/Maps/` — `L_Prologue_Gala.umap`,
  `L_Riverside_Ripple.umap`, `L_Trial1_Riverside2008.umap`, plus the template
  `Content/ThirdPerson/Lvl_ThirdPerson.umap`.
- Docs: `Docs/design-doc.md` (v0.3, 460 lines), `Docs/trial1-plan.md`,
  and new `Docs/intro-plan.md` (this pass).
- Python kit: `Content/Python/echo_kit/` — `gala.py` (1,352 lines),
  `trial1.py` (1,443 lines), `trial1_runtime.py` (413 lines), `settings.py`
  (430 lines), `trial1_beats.py`, `sequence.py`, `materials.py`, `render.py`,
  `ripple.py`, `riverside.py`, `util.py`, `main.py`, plus the new intro files.
- Kit: `Kit/README.md`, `Kit/ASSETS.md`, `Kit/setup.ps1`, `Kit/tools/`.
  Target machine: Hunter's laptop, Windows 11, Ryzen AI 9 365, Radeon 880M,
  32 GB RAM. Editor ~15–30 fps at High/75% in the gala on the 880M.
- Design doc (v0.3): narrative-first, linear-leaning campaign, placeholder
  city **Lakemont**, wide-linear hub between/within chapters (Uncharted 4
  Madagascar / Lost Legacy / TLOU2 Seattle models), ~28 chapters, 15–20 h
  story. Timeline states S0–S5 + sub-states (10 total). Mechanics: Timeline
  Sight, headache meter, investigation/chalkboard deduction, timed
  dialogue/memory persuasion, expiring side quests ("Erased" log),
  micro-ripples, fixed points, no rollback, `MPC_Ripple` paper-tear wave.
- Gala already built: `L_Prologue_Gala` (plaza → glass facade → marble hall
  0..6000 → stage 4700..6000, Rivers at podium, draped Echo on turntable,
  ~60 black-tie mannequins + press pit, 6 shadow lights, fog, cinematic
  grade) + `LS_Prologue_Unveiling` (24 fps, 768 frames = 32 s, 6 shots,
  2.39:1) + MRQ presets Draft/Final. It had **no playable director** until
  this pass.

## 2. Trial 1 playable loop (mapped from trial1-plan.md + trial1_runtime.py)

- Map `L_Trial1_Riverside2008`, sequences `LS_Trial1_Flythrough` (20 s) and
  `LS_Trial1_Shift`. Beats B01–B11 (~150 m critical path, 6–8 min):
  B01 Arrival (hide suits, hold 1.5 s) → B02 The Alley → B03 Blend In (forced
  walk 165 cm/s, officer watch, suspicion 45%/s) → B04 The Lucky Star (cross
  Delancey past owner and son) → B05 The Address → B06 The Lock (hold 3 s,
  door opens) → B07 Split Up → B08 Downstairs (noise/glass, hide
  pantry/couch) → B09 Upstairs (TV, Tyler's shot — stub) → B10 Gas and a
  Candle (John — stub, mirrors intro A04) → B11 Snap-Back (shift, headache /
  nosebleed, building explodes, "TRIAL 1 - COMPLETE").
- Director: editor-only PIE (`D.start() / D.status() / D.skip() /
  D.force_shift() / D.stop()`); port to GameMode/Blueprint required for a
  packaged build. AI: officer and Cortaz do not perceive; suspicion/alert are
  zone-based. No rain audio, no Niagara rain/fire yet; characters are
  mannequins with tinted fabrics and caps.
- Tunables in `settings.py` `T1_*`: forced walk 165, run 500, suspicion speed
  260, suspicion rate 45%/s, noise alert 40%, alert decay 6%/s (x3 hidden),
  shift delay 3.0 s, shift centre (1930, −870, 470) kitchen stove, radius 3200.
- Look decision OPEN: night (cold rainy 2008, concept 01, current
  `T1_LOOK = "night"`) vs. script slug "11 AM" morning.

## 3. Intro (chapters P, 1–5) — what this pass built

Design: story-first, Uncharted-style, playable not cutscene-only. Stock
third-person movement kept; the work is sequence, objectives, dialogue,
atmosphere, handoff to Trial 1. Full detail in `Docs/intro-plan.md`.

New files (all uncommitted, nothing pushed yet):

| File | What it is |
|---|---|
| `Content/Python/echo_kit/intro_beats.py` | Beat chart as DATA: 22 beats, 26 triggers (incl. 2 lore, 2 collectibles), dialogue choices, checklists, `MAP_BOUNDS`, `MARKS`, `ROUTES`. No `unreal` import. |
| `Content/Python/echo_kit/intro_runtime.py` | PIE director mirroring `trial1_runtime.py`. Objectives, holds, timed dialogue (v0.1 records the first option — no choice UI yet), stealth, checklists (one item per ENTRY — v0.2 fix: per-tick completed the whole list in ~4 frames), lore/collectibles (once per run, collectible actor hides), shift handoff at S04. Armed by `init_unreal.py` (env `ECHO_INTRO_DIRECTOR=0` to disable). |
| `Content/Python/echo_kit/intro_levels.py` | Greybox builders for `L_Intro_RiversHome`, `L_Intro_Funeral`, `L_Intro_KillersHouse`, `L_Intro_Lab`. Floors/walls/props as boxes, PlayerStart, triggers, marks, checkpoints, NPC placeholders, Notes. Lights are DATA only — laptop pass applies them with `trial1.light()`. |
| `Content/Python/echo_kit/intro_validate.py` | Offline validator, no Unreal. Run before every push: `python3 intro_validate.py`. **Currently passing: 22 beats, 26 triggers, 9 quests, 10 timeline states, 0 failures.** It caught 4 real bugs (home PlayerStart + I01/R01 checkpoints at x=−800, outside the −400 map bound — moved to −300, next to the limo). |
| `Content/Python/echo_kit/timeline.py` | World-state system: states S0–S5, tone/weather/ripples/fixed points per state, `ripples_between()`, `WorldState` machine. A state is a diff on Riverside/Downtown/Harbor, applied like the Ripple demo's State A/B swap. |
| `Content/Python/echo_kit/quests.py` | 9 side quests: 4 side-lab raids (Courier, Medic, Cut the Power, Ghost Lab), 4 FAR missions (Paper Walls, Radio, Convoy, Wall), 1 echo hunt. Each lists `available_in` states; leaving the window ERASES the quest. FAR trust gates S3a (needs 3; max achievable 11). |
| `Docs/intro-plan.md` | Intro design doc: beat map, grids, lighting notes, Hunter's mockups, what still needs the laptop. |
| `Docs/mockups/*.webp` (4) | AI concept mockups for the intro (see §5). NOT in-editor screenshots. |

Edited (wiring, text only — no `.uasset` touched):
- `Content/Python/init_unreal.py` — arms the intro director alongside Trial 1.
- `Content/Python/echo_build_all.py` — imports the intro modules (intro_runtime
  excluded from reload, like trial1_runtime — a live director keeps its tick).
- `Content/Python/echo_kit/main.py` — new stage `intro` (`ECHO_STAGES=intro`
  builds the 4 new maps; never part of `all`).

Beat map (22 beats): P01 Red Carpet → P02 Speech → P03 Reveal → P04 Backstage
→ P05 Isabella → I01 Limo → I02 Home Alone → I03 Glass (**scripted loss:
Isabella is shot after 8 s of hiding; the director says so plainly — she
cannot be saved, not yet**) → R01 11 PM → R02 Rainy Funeral (eulogy choices,
tone only) → R03 The Board (deduction: link 3 CCTV stills) → A01 Night Drive
→ A02 Sneak In → A03 The Shooting (forced shaky aim, fixed outcome) → A04
Cover-Up (casings, gasoline, stove, candle) → T01 Time Is Like Paper (first
paper-tear ripple) → T02 The Formula → T03 Harvard (Witmore) → S01 The Lab
→ S02 The Objection (assistant is caged, whatever you pick) → S03 Choose the
Target (Cortaz) → S04 Into Trial 1 (portal → Trial 1, Jan 22, 2008).

## 4. How to build / test on Hunter's laptop

```powershell
# from the ECHO project folder (Windows, Unreal Editor 5.8)
python3 Content/Python/echo_kit/intro_validate.py   # offline, must pass first
$env:ECHO_STAGES = "intro"
UnrealEditor-Cmd.exe ECHO.uproject -ExecutePythonScript="Content/Python/echo_build_all.py"
# then in the editor: Play-In-Editor on L_Prologue_Gala (P01-P05) and on each
# L_Intro_* map. In the Output Log Python console:
#   import echo_kit.intro_runtime as D; D.status()   # D.skip() to jump a beat
```
Then: lighting pass (`intro_levels.LIGHTS` via `trial1.light()`), MRQ renders
(intro presets are TODO), asset swaps per `Kit/ASSETS.md` (MetaHuman cast,
Echo car mesh, Megascans surfaces — all free, check licence on the listing).

## 5. Mockups (AI concept art, NOT in-editor screenshots)

Hunter's own 6 mockups (Nov 20, in his media library) set the look: rainy
funeral, FAR protest vs Death Squad at Rivers Industries, time-portal lab,
Death Squad convoy, glass-elevator shootout, Miami High 1989. Two warnings
about his: the baked-in GTA/RDR-style HUD (minimap, health bars, "Objective
prompt") and real brands (Budweiser signage) must NOT ship — use an original
HUD and fictional brands (Lakemont Ledger, Lucky Star Deli).

New mockups in `Docs/mockups/` (generated this pass, no HUD, no real brands):
- `media-generation-intro-mockup-01-gala-unveiling-*.webp` — P03, Rivers at
  the podium pointing at the covered Echo, ECHO LED wall, press pit.
- `media-generation-intro-mockup-02-home-robbery-*.webp` — I03, Isabella
  hiding with a heel, masked intruders with torches, broken glass.
- `media-generation-intro-mockup-03-investigation-*.webp` — R03, Rivers at
  the board, red string, CCTV stills, TV, rain on the window.
- `media-generation-intro-mockup-04-harvard-witmor-*.webp` — T03, Witmore
  and Rivers at the time-travel whiteboard, torn photo on the desk.

## 6. Push readiness (NOT pushed yet)

- Uncommitted: 6 new Python files, `Docs/intro-plan.md`,
  `COOPER_BUILD_NOTES.md` (this file), 4 mockups in `Docs/mockups/`,
  Hunter's 6 frames in `Docs/concept-art/` (+ its README), `README.md`,
  plus edits to `init_unreal.py`, `echo_build_all.py`, `main.py`,
  `intro_beats.py` (4 coordinate fixes — see §3 validator note),
  `intro_runtime.py` (checklist entry-gating fix — see §3).
- No binary `.uasset` files were edited. Nothing was committed.
- Push commands (from `~/workspace/ECHO`, on a machine with push auth):
  `git add Content/Python/echo_kit/intro_beats.py Content/Python/echo_kit/intro_runtime.py Content/Python/echo_kit/intro_levels.py Content/Python/echo_kit/intro_validate.py Content/Python/echo_kit/timeline.py Content/Python/echo_kit/quests.py Content/Python/init_unreal.py Content/Python/echo_build_all.py Content/Python/echo_kit/main.py Docs/intro-plan.md Docs/mockups Docs/concept-art COOPER_BUILD_NOTES.md README.md`
  then `git commit -m "Intro (ch. P, 1-5): playable beats, PIE director, greybox levels, timeline + quests"` and `git push origin main`.
- Push auth on THIS VM: remote is HTTPS (`https://github.com/HunterPorro/ECHO.git`).
  No git user.name/email is configured here and no credential helper is set
  up, so a push from this VM would need Hunter's GitHub credentials configured
  first (or a token via the secure flow — never pasted in chat). Push from
  Hunter's laptop, where the repo already lives and git is configured, is the
  clean path. See the parent agent's report for the dry-run result.

## 7. Blockers / open questions

- Nothing here has run in Unreal Editor — no level build, no PIE session,
  no MRQ render has been executed. All Python compiles and the offline
  validator passes, but the greybox builders and the director are untested
  until Hunter's laptop runs §4.
- Dialogue choice UI (widget) — v0.1 records the first option only.
- Deduction puzzles (R03 board, T02 formula, S03 target file) — data is in
  the beats; the interaction UI is TODO.
- A01 night drive — no vehicle system yet (ChaosVehiclesPlugin is enabled).
- Trial 1 look open (night vs. script's "11 AM"); `T1_LOOK = "night"`.
- Design-doc Q1–Q10 open (see `Docs/intro-plan.md`): branching/saving
  Ava/Isabella, sensitive content, new chapters, set-pieces, anchor eras,
  Miami High name, hardware/budget, goal (portfolio/pitch/Steam), lore gaps.
- Note: two workers edited `intro_beats.py` / `intro_runtime.py` concurrently
  overnight; the files were reconciled (sibling's richer beat data kept, my
  level builders + validator aligned to it, duplicate lore handling removed,
  checklist entry-gating fix kept). If anything looks inconsistent, run
  `python3 intro_validate.py` — it is the arbiter.

---

## 8. Actual game build — Trial 1 finished, hub + quests playable (Nov 20, 2026, commit TBD)

Hunter: "start building the actual game." This pass moves past the intro
plan into playable systems. Full detail in `Docs/game-systems.md`.

- **Trial 1 is now a complete 12-beat sequence** (`trial1_beats.py`:
  B12 Aftermath added, `ROUTE_AFTERMATH` for the post-snap-back walk).
  B09 Tyler's shot and B10 John's candle are staged NPC actions with
  timed lines and real side effects (Cortaz hidden, candle + light on),
  played by `trial1_runtime.py` (`_complete` starts a stage,
  `_tick_staging` advances it, `_finish_beat` applies it). The B11
  snap-back no longer ends the slice: it advances the shared state S0→S1
  and starts B12; completing B12 ends Trial 1 (chapter 7, hub next).
  `force_shift()` now targets B11; `_play_shift` parks companions at
  B11's positions.
- **Shared campaign state** (`game_state.py`, new, pure): chapter,
  timeline state, beats, choices, quests, Erased log, flags, headache.
  Intro S04 writes it and saves `Saved/ECHO_game_state.json`;
  Trial 1 reads it on start (and loads the JSON in a fresh session);
  B12 and every quest completion save it. `handoff_intro_to_trial1()`
  → ch. 6 / Trial 1 map; `handoff_trial1_to_s1()` → ch. 7 / hub map.
- **Playable timeline ripple** (`timeline_runtime.py`, new): pure
  `ripple_plan()` + Unreal `begin_ripple()` / `apply_state()`, with the
  `ECHO.StateActor` + `ECHO.State.<sid>` / `ECHO.State.Base` tagging
  convention (read per actor, so multi-state actors stay visible) and
  `layers_for()` Data Layers. +25 headache per ripple.
- **Side quests are playable beats** (`quest_beats.py`, new: 26 beats for
  all 9 quests) with a PIE director (`quest_runtime.py`, new: objective /
  hold / checklist / dialogue / sight / collectible / shift, one active
  chain, auto-advance, expiry + Erased log, FAR trust, `D.quests()` /
  `D.start_quest()` / `D.status()` / `D.skip()`).
- **Hub level** (`hub_levels.py`, new, greybox v0.1, `ECHO_STAGES=hub`):
  `L_Hub_Lakemont` — 4 districts + ghost lab + wall roof (10-step stair,
  42 cm rises), 45 quest triggers, 26 beat notes, 12 marks, 8 NPC
  mannequins, prototype collectible. Wall/checkpoint/barriers exist only
  in S3/S3a; the ghost lab is outside the timeline (untagged).
- **New validator** (`echo_validate.py`): intro + trial1 + handoffs +
  ripple + quests + hub, all data, no editor. **PASSED** (exit 0).
  `intro_validate.py` still passes. `Kit/tools/mock_run.py hub` builds
  the hub under a fake Unreal: 178 actors, 0 failures. (Fixed the mock
  tool's KIT path: it pointed at `Kit/ECHO/Content/Python`, which does
  not exist in this layout; now `Content/Python`.)
- **Wiring:** `main.py` gains the `hub`/`hub_level` stage;
  `echo_build_all.py` imports + reloads the new modules;
  `init_unreal.py` arms the quest director (env `ECHO_QUEST_DIRECTOR`).
- Nothing pushed (same auth blocker as §6). Commit locally only; Hunter
  pushes from his laptop.
- Still not done / not verified here: no Unreal Editor run (API names,
  sequence playback, stair climbability, play feel), dialogue is still
  first-option-only in all three directors, courier follow / medic
  escort are waypoint checklists not NPC patrols, no vehicle system,
  no deduction-puzzle UI, hub/intro lights are data only, Trial 1 look
  (night vs 11 AM) still open.

---

## 9. Dialogue, puzzles, patrols, lighting, drive scaffold (Nov 20, 2026, commit TBD)

Hunter: "Keep building." This pass closes the five known gaps from §8,
in this order. Full detail in `Docs/game-systems.md` (updated).

- **Dialogue is real now** (`dialogue.py`, new, pure): a ChoiceSession
  opens on every dialogue beat in all three directors and WAITS. Options
  are printed on screen; the player picks with `D.choose(1)` /
  `D.choose("ambush")` in the Output Log Python console. Timed beats
  (P02 speech 10 s, T03 Witmore 15 s) auto-pick option 1 on deadline and
  record `timed_out=True`. Picks are recorded in the shared GameState
  (`choices` + new `dialogue_log`, JSON round-trip safe). The convoy
  choice is the game's first real branch: ambush / sabotage sets a flag
  (`convoy_ambush` / `convoy_sabotage`) later chapters read. Intro
  choices stay tone-only. **Validator caught a real bug here**: intro
  options share a tone tag (both P05 options are "tender"), so tone
  cannot be the choice id — ids are now the tag when unique, else
  `<beat>.<n>` (P05.2). A clickable UMG widget is still a laptop
  Blueprint step (spec in game-systems.md); the console path is the
  usable PIE path today.
- **Deduction puzzles are playable** (`puzzles.py`, new, pure): R03
  board (link 3 CCTV stills to suspects, any order), T02 formula
  (place 3 equations in order), S03 target (pick Cortaz from 3 files).
  The beat opens a PuzzleSession and waits for `D.link()` / `D.place()`
  / `D.pick()`; wrong answers are rejected with feedback, never a fail;
  `D.hint()` after 2 wrong tries, answer shape after 5.
- **NPCs actually move** (`patrols.py`, new, pure + one actor helper):
  Patrol (loop/pingpong/once), Follow, Escort, CourierWalk. Trial 1
  companions Tyler/John walk to beat marks (220 cm/s) instead of
  warping; intro robbers patrol during I03/A02; the courier walks his
  route and WAITS if the player falls behind; the medic follows the
  player and waits if the player gets too far ahead; 6 hub NPCs patrol
  their posts. Routes reuse the checklist trigger centres, so patrols
  and beats cannot drift (validator checks this).
- **Lighting is applied** (`lighting.py`, new): `light_plan()` (pure:
  kind inferred — Overcast/StreetMoon directional, PortalCore/WallFlood
  spot, rest point), `apply_lights()` spawns the actors tagged
  `ECHO.Light.<map>.<label>` at the end of `intro_levels.build_map()`
  and `hub_levels.build_map()`, and `apply_beat()` retunes them per
  beat from the directors (board lamp brightest in R03, portal up in
  S01...). Mock builds now spawn the lights: hub 184 actors (was 178),
  intro 239 (11 lights).
- **A01 drive is scaffolded** (`vehicles.py`, new, pure + hooks):
  DriveSession (idle -> driving -> parked, rain-speed warning, brake),
  route PlayerStart -> park point (200, 0). Status is honestly
  SCAFFOLDING: no WheeledVehicle Blueprint / car mesh exists yet, so
  the intro director falls back to the walk objective and says so when
  no actor tagged `ECHO.Vehicle.A01` exists; when the Blueprint lands
  (laptop step, spec in vehicles.py), A01 drives it (`D.drive()` /
  `D.brake()`).
- **Validation:** `echo_validate.py` gained 5 sections (dialogue,
  puzzles, patrols, lighting, vehicles) and now PASSES end to end;
  `intro_validate.py` still passes; `mock_run.py hub` 0 failures
  (184 actors), `mock_run.py intro` 0 failures (239 actors); the three
  directors import and `status()` cleanly under the fake Unreal.
- Nothing pushed (same auth blocker). Commit locally only; Hunter
  pushes from his laptop.
- Still not done: no Unreal Editor run (API names, sequence playback,
  play feel), no UMG dialogue widget (console picks only), no vehicle
  asset, Trial 1 look (night vs 11 AM) still open — T1_LOOK untouched.

## §10 — Josh arc (ch. 7–19 + E), states S1b–S5, combat/stealth/time travel (Nov 20, late)

- **Josh arc built** (`josh_beats.py`, new, pure data): 61 beats J07.1–JE.3,
  84 triggers, 18 chapters (7, 8, 9, 9b, 10, 11, 11b, 12, 13, 13b, 13c,
  14, 15, 16, 17, 18, 19, E). Josh remembers the original timeline,
  the F.A.R. recruits him, sewer infiltration of Rivers Industries,
  Ava's death (scripted fixed point — no save branch), spider + glass
  elevator, Rivers' suicide (cutscene — the player does not kill him),
  1989 Miami finale ending on black, UNRESOLVED (design doc Q1 — who
  fires, is young Rivers killed). J19.2's choice is recorded only, no
  effect, by design. The 1992/1989 date mismatch is used as written
  and flagged, not reconciled.
- **josh_runtime.py** (new): PIE director mirroring quest_runtime.py —
  chapter walk gated by map, shift ripples, dialogue, puzzles, combat,
  spider, elevator, vehicle fallback (J10.1 walks until BP_Convoy
  exists). Armed by init_unreal.py (env ECHO_JOSH_DIRECTOR=0 disables).
- **josh_levels.py** (new): 5 greybox maps — L_Josh_Riverside,
  L_Josh_Sewers, L_Josh_FAR, L_Josh_Campus, L_Miami1989. Mock build:
  410 actors, 0 failures. Stage: ECHO_STAGES=josh.
- **combat.py** (new, pure): Detection (sight cone, suspicion 45%/s,
  noise), Cover, Firefight (waves/ammo/shaky aim), SpiderScan (8 s
  sweep, hold-breath 5 s), ElevatorShootout (duck the waves, pick a
  floor). 100% detection resets the beat to its checkpoint — never a
  death. Still needs the laptop: weapon Blueprint + firing animation,
  enemy perception AI, spider mesh + laser Niagara, elevator car.
- **time_travel.py** (new, pure): field rig unlock (ch. 13b), anchors
  A1–A7 (A5 Miami locked until J17.4), +30 headache per jump, fixed
  points snap back +25, micro-ripples change facts not states.
- **state_diffs.py** (new, pure): S1b–S5 diffs per hub district,
  built ladder S0→S1→S2→S2a→S3→S3a→S4→S5 (live ripples in ch. 7,
  11b, 13c, 19; chapter-entry moves in 12, 15/16). S1a/S1b are
  OPTIONAL detours (Trials 2/3, ch. 6b/6c) — not built, need Hunter's
  sign-off; diffs kept as design. Quest expiry from quests.py
  (arbiter); FAR trust never reset; protest crowd 2,000 + 1,500
  posters + 500 convoy, cap 5,000.
- **Wiring edits:** puzzles.py generalised (chalkboard J09.2, sewer
  plan J11.1, portal date J17.3); dialogue.py timed J13.3/JE.2 (10 s)
  + effects for J11.3/J13.3; patrols.py Josh companions + campus
  guards + F.A.R. leader; lighting.py BEAT_LIGHTS for Josh beats and
  DIRECTIONAL_LABELS +BridgeMoon/+MiamiSun (a validator run caught
  them spawning as point lights); game_state.py CHAPTER_MAP 7–19+E
  + 3 handoffs + Erased-log dedupe per quest id; timeline.py S2
  erased list fixed (courier is available in S2 per quests.py);
  main.py/echo_build_all.py/init_unreal.py josh stage + arming.
- **Validator fixes found by running it (12 failures → 0):** ladder
  S1→S2 direct (S1a/S1b are detours, not steps); CHAPTER_MAP 7/9b
  are the Josh Riverside map (hub is the between-chapters space);
  CameraWall is a prop, not a light; JE.3 needed a second option;
  validate_dialogue now takes the Josh dict too.
- **Validation:** echo_validate.py PASSES (7 new sections: josh, josh
  handoffs, state diffs, combat, time travel, josh dialogue, josh
  geometry); intro_validate.py passes; mock_run.py hub 184 / intro
  239 / josh 410 actors, 0 failures each. A pure-logic campaign
  simulation of the whole arc (all 61 beats, ripples, dialogue picks,
  chalkboard puzzle, a firefight, a time jump) passes — and it caught
  the Erased-log duplicate, fixed by the per-quest dedupe.
- **Docs:** Docs/josh-arc-plan.md (new); Docs/game-systems.md gained
  the Josh arc + state diffs + combat sections and the josh test
  commands.
- Nothing pushed (same auth blocker). Commit locally only; Hunter
  pushes from his laptop.
- Still not done: no Unreal Editor run (API names, play feel, lighting
  judgment), no UMG dialogue widget (console picks only), no vehicle/
  weapon/spider/elevator assets, Trials 2/3 not built, Trial 1 look
  (night vs 11 AM) still open — T1_LOOK untouched. Q1/Q2/Q3/Q4/Q7/Q10
  still open for Hunter.

## §11 — Visual design + Unreal Editor tools (Nov 20, late; UNCOMMITTED — see below)

Hunter: "Keep building but also want to develop unreal editor feature
and actual design fully beautifully made." This pass is the editor
side + the look, as far as text/Python can go on this VM. Full plan:
`Docs/visual-design.md`.

- **Visual design** (`visual_design.py`, new, pure + editor apply):
  13 palettes (S0–S5 + anchors A2008 / A1989 / A1900) derived from
  settings.py tunables and design-doc ch. 10.1 — bright states warm
  gold, torn states desaturated ash + orange fire / smoke / snow,
  1989 Miami golden-hour pastels, 2008 cold rainy night; post-process
  spec per palette (saturation / grain / vignette / bloom / temp /
  EV / fog). 24-material Fab / Megascans catalogue from Kit/ASSETS.md
  (Fab search, MATERIAL_OVERRIDES hook, licence, priority 1–3).
  56 dressing items across all 12 maps, centres reusing the level
  builders' own prop centres, tagged ECHO.Dress.<map>.<label> (+
  ECHO.State.<sid>). Ripple look ("time is like paper") cites the
  settings.py RIPPLE_* values. Validator enforces the two
  never-ship rules from Hunter's mockups: no GTA/RDR-style HUD, no
  real brands (Budweiser / Chicago Tribune / Dolphins) — fictional
  brands only.
- **Cinematics** (`cinematics.py`, new): three new shot lists that
  build real LevelSequences in the editor (sequence.make_camera /
  add_transform, same helpers as the gala): LS_Intro_Funeral
  (360 frames, 4 shots), LS_Josh_Elevator (480, 5), LS_Miami_Finale
  (600, 5, ends on black — Q1 unresolved, by design). The gala /
  Trial 1 / ripple sequences are referenced, not rebuilt. No MRQ
  preset exists for the three new ones yet (render_shot prints the
  exact laptop command once the preset is created).
- **Editor tools** (`editor_tools.py`, new): one-click build/verify/
  dress/render — 15-step checklist, ET.verify() (in-process
  validators; fixed a real path bug: intro_validate does a top-level
  `import intro_beats`, so verify() puts the echo_kit dir on
  sys.path first), ET.dress_all(), ET.apply_palette(map, state)
  (writes the palette spec as a Note actor on the map),
  ET.build_cinematics(), ET.render_shot(), ET.build_all().
  main.py gains a `design` stage (never part of `all`, never rebuilds
  a level — only dresses existing maps + builds cinematics);
  echo_build_all.py imports + reloads the three new modules.
- **Validation:** visual_design / cinematics / editor_tools validators
  all pass standalone. echo_validate.py gained three sections
  (_visual_design / _cinematics / _editor_tools) — they add 0
  failures. The full echo_validate run currently FAILS with 42
  failures, ALL from the Trials 2–7 tranche running concurrently
  in the same working tree (T2B–T7B dialogue effects / puzzles /
  BEAT_LIGHTS entries naming beats and lights not yet wired, plus
  CHAPTER_MAP 15 S4 vs josh S3a) — none of them are from this pass,
  and none were touched here. intro_validate.py still passes.
  mock_run.py design: 0 failures — assets new: 14 cameras; assets
  existing: 56 dressing actors + 14 cameras. mock_run.py all:
  0 failures, gala checks ok.
- **NOT committed, NOT pushed (deliberate):** the working tree also
  holds the Trials agent's uncommitted work (modified dialogue.py,
  game_state.py, josh_runtime.py, lighting.py, patrols.py,
  puzzles.py, state_diffs.py, time_travel.py, timeline.py,
  init_unreal.py + new hud.py / trials_beats.py / trials_levels.py /
  trials_runtime.py, plus its main.py / echo_build_all.py wiring).
  Committing now would sweep that in-progress work into my commit,
  so this pass is left UNCOMMITTED: new files visual_design.py,
  cinematics.py, editor_tools.py, Docs/visual-design.md; edited
  echo_validate.py, main.py, echo_build_all.py, Docs/game-systems.md,
  COOPER_BUILD_NOTES.md (this file). Hunter / the parent agent
  decides when the Trials tranche lands, then this pass commits
  cleanly on top.
- Still not done / not verified here: no Unreal Editor run (API
  names, dressing / palette judgment in play, shot-list framing),
  no Fab downloads (licences to check on each listing), no
  MetaHuman / Echo car / weapon / spider / elevator assets, no MRQ
  presets or renders for the three new cinematics, Trial 1 look
  (night vs 11 AM) still open — T1_LOOK untouched. Q1–Q10 still
  open for Hunter.

## §12 — Trials 2–7 built, full campaign walkable (Nov 20, late; commit TBD)

Full plan: `Docs/trials-plan.md`.

- **Trials 2 and 3 — complete playable sequences** (`trials_beats.py`,
  `trials_runtime.py`, `trials_levels.py`, 12 beats each): Trial 2
  ch. 6b "The Fire of '78" (1978 Riverside, S1 → S1a — stealth,
  T2B.5 arson-clue link puzzle, T2B.6 save-child/building choice,
  combat, live snap-back shift, aftermath) and Trial 3 ch. 6c "The
  Councilman" (1990s Midtown, S1a → S1b — fundraiser stealth, T3B.4
  ledger pick puzzle, T3B.7 timed 10 s doubt dialogue, T3B.6 getaway
  drive scaffold, snap-back, aftermath).
- **Trials 4–7 — playable beat charts** (7 beats each, Unit 14
  interludes): T4 → 11b (S2 → S2a, Elevated extension sabotage, no
  one killed), T5 → 12 (S2a → S3, swapped ruling), T6 → 13c
  (S3 → S3a, the family edit, no one hurt), T7 → 15 (S3a → S4, the
  burned peace deal). Full ladder `state_diffs.FULL_LADDER`
  (S0 → S1 → S1a → S1b → S2 → S2a → S3 → S3a → S4 → S5) is now
  walkable end to end in data + directors; `STATE_LADDER` stays the
  Josh main path (S1 → S2 direct). `game_state.py` has a handoff
  method for every step.
- **HUD** (`hud.py`, new): the original HUD — torn-paper objective
  notes, headache as a vignette/pulse (never a bar), state indicator
  only during Timeline Sight, sparse map redraw, fictional brands
  only (validator rejects Budweiser / Chicago Tribune / RDR / GTA /
  Dolphins in HUD strings).
- **Save/load robustness** (`game_state.py`): `SAVE_VERSION = 2`,
  atomic save (tmp + `os.replace`), previous save kept as `.bak`,
  load falls back to `.bak` on a corrupt main file and to a fresh
  game if both are corrupt, tolerant load (unknown fields ignored,
  unknown chapter/state → prologue, headache clamped 0–100).
- **Supporting systems**: `puzzles.py` T2B.5/T3B.4 datasets;
  `dialogue.py` T2B.6 effects (`saved_child_1978` /
  `saved_building_1978`) + T3B.7 10 s timer (also fixed a real bug:
  `validate_dialogue` used the wrong choice order for trials beats,
  so the new effects were flagged as unknown choices);
  `time_travel.py` anchors A6/A7 now point at the real Trial 2/3
  maps, A8–A11 cover Trials 4–7; `timeline.py` `requires` now name
  the built trials; `patrols.py` four trial patrols; `lighting.py`
  12 trial beat-light entries; `josh_runtime.py` no longer resets
  S1b → S1 on ch. 7 activation and the J07.5 shift ripples from the
  live state; `trials_runtime.py` drive/brake fixed to the real
  `DriveSession.update()` API. Wiring: `main.py` `trials` stage,
  `echo_build_all.py` imports/reloads, `init_unreal.py` arms the
  trials director.
- **Bugs found by the validator while wiring this in (all fixed,
  all in the trials data, none in Hunter's script):** T4B.3/T5B.3
  named checklist triggers that did not exist (now the first
  checklist trigger); the MovingVan prop sat outside its district;
  `validate_puzzles` expected the old 6-puzzle key set;
  `CHAPTER_MAP` 15 had been set to S4 (reverted to S3a — the direct
  path's entry state; the Trial 7 path arrives already in S4).
- **Validation (this pass, all passing):** `echo_validate.py`
  PASSED (new sections: trials, full-campaign handoffs, save/load,
  HUD, full ladder, trials geometry) — this supersedes the §11 note
  that said it FAILED with 42 failures: those were the unwired
  Trials pieces, now wired. `intro_validate.py` passes (22 beats,
  26 triggers, 9 quests, 10 states). `mock_run.py trials` 359
  actors, 0 failures (new + existing assets); hub 184 / intro 239 /
  josh 410 unchanged, 0 failures.
- **NOT decided here:** Trial 2/3 and Trials 4–7 targets are
  inventions from the ladder steps, flagged in `Docs/trials-plan.md`
  as NOT Hunter-approved (fictional Lakemont figures only, never
  real people); no trial touches a fixed point. T1_LOOK untouched
  ("night"). Q1–Q10 still open for Hunter.
- **Still needs the laptop:** in-editor verification of the six
  trial maps, `BP_GetawayCar` / `BP_RiversCar` (T3B.6 drive is a
  scaffold that falls back to walking), push + playtest (all
  commits local only).

## §13 — Anchor chapters A2/A3/A4 + exploration layer + 4 seeded side quests (Nov 20, late; commit TBD)

- **New modules:** `anchors_beats.py` (24 beats, 26 triggers, 3 maps, 8 beats/chapter), `anchors_levels.py` (greybox: 3 districts A2 / 3 A3 / 4 A4, 11 props, 8 NPCs, 9 lights), `anchors_runtime.py` (PIE director, armed on editor start, `D.start_chapter("A2")` / `D.choose("warn")` / `D.link("flicker_door", "cased")` / `D.pick("names")` / `D.skip()`), `collectibles.py` (12 Echoes, 10 Ledger pages, 8 Rivers journals, 12 companion walk-and-talks). Plan doc: `Docs/anchors-plan.md`.
- **The rule that matters:** anchors are observation, not edits. The director never plays a ripple, never sets `gs.chapter` (Josh stays on 13b — anchors are deliberately NOT in `CHAPTER_MAP`), never moves the timeline. Return shifts are `{"return": True}` and hand back to ch. 13b on `L_Josh_FAR`. The validator enforces all of it. A3B.7 is the one exception, by design: trying to warn Isabella touches the `isabella_death` fixed point and snaps back +25 headache.
- **Micro-ripples:** A2 warn/note/keycard (already in `time_travel.MICRO_RIPPLES`) + new `(A4, copy_ledger)` -> `ledger_1900s`. A2B.5 warn is a real dialogue choice with a `CHOICE_EFFECTS` flag; A3 has none (fixed point). A4B.4 photograph is an Echo (flag `echo_chicago_photo`).
- **NOT built, on purpose:** Mongolia 1100s and Germany 1939 — visions only in the design doc, no maps, no beats.
- **Side quests (hub, existing quest system):** Q_HUB_TWODADS "Two Dads" (S1/S1a), Q_HUB_SURVIVORS "Survivors" (S2/S2a, Dylan's parents), Q_HUB_RECRUIT "Recruit the March" (S3/S3a, FAR +1), Q_HUB_RESCUE "The Boxed-In" (S4, FAR +1). 12 new quest beats, 2 new dialogue beats, 4 new checklist beats. FAR trust gate still reachable (posters+radio+wall = 3).
- **Shared-system wiring:** `time_travel.py` A2/A3/A4 now point at the real anchor maps (old placeholders `L_Josh_Riverside` / `L_Intro_RiversHome` gone); `puzzles.py` +2 (A2B.4 link, A4B.5 pick); `dialogue.py` validate_dialogue takes a 5th (anchors) dict; `patrols.py` +7 anchor patrols; `lighting.py` +7 BEAT_LIGHTS entries and anchor bounds in validate_lighting; `visual_design.py` new palette A2010, 3 map palettes, 12 dressing items (68 total, 15 maps); `game_state.py` handoff_to_anchor / handoff_anchor_to_present (raise before ch. 13b); `main.py` `anchors` stage; `init_unreal.py` arms the anchors director; `editor_tools.py` anchors stage + checklist now 16 steps; `mock_run.py` `anchors` target.
- **Bugs found by the validator while wiring this in (all fixed):** my DIALOGUE entries used the wrong tuple shape (speaker/line/nested choices — must be flat (tag, text, response) like trials); `_lights_from_source` did not resolve `AB.*` attributes; A2B.3's trigger named a non-existent `TRG_A2_Flicker` (now the first checklist trigger); WallNote and AlleyCrates props sat outside their districts; `touch_fixed_point` / `micro_ripple` return (ok, message) tuples, not plan dicts (the runtime now says the message directly).
- **Validation (this pass, all passing):** `echo_validate.py` PASSED (new sections: anchors, anchor geometry, collectibles). `intro_validate.py` passes. `mock_run.py anchors` 183 actors, 0 failures (new + existing assets); default (all + ripple) 0 failures; `mock_run.py trials` still 52 beats / 59 triggers, 0 failures.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open for Hunter. No new targets invented: A2/A3 are the script's own events, A4's Capone is the design doc's own anchor.
- **Still needs the laptop:** in-editor verification of the three anchor maps + the four new hub quests, the A3B.7 snap-back and stealth beats in play, push + playtest (all commits local only).

## §14 — Death Squad interludes (ch. 8), Code Red Convoy (ch. 10), traversal, set pieces, packaging prep (Nov 21, early; commit TBD)

- **New modules:** `traversal.py` (6 routes: fire_escape_riverside, scaffold_campus, train_outside, girder_severed_line [under fire], sewer_pipe, rooftop_downtown; TraversalRun grip meter, slip resets to last checkpoint, never a death), `setpieces.py` (4 pieces: severed_line [9 events], chicago_raid, robbery_ambush, convoy_ram; 4 camera rails; ConvoyChase state machine: route x 0 → 1500, speed 1500 → 600 cm/s, ram/PIT/defib 5 beats vision 0.2 → 1.0/heli/gates), `packaging.py` (21 runtime modules → packaged equivalents, 9 data modules → DataTables, 12 Blueprints, 12 ordered port steps; blocked: vehicles/combat/traversal; nothing claims done). Plan doc: `Docs/setpieces-plan.md`.
- **Beats:** `josh_beats.py` 61 → 75 beats, 84 → 102 triggers. Ch. 8: 3 → 9 (Breach, Capone, Robbery Night, **Khan flash J08.4**, Debrief, Rivers Waits, Ambush, Isabella Lives, Collapse). Ch. 10: 3 → 8 (Wheel, Rammed, Gates, PIT Flip, Defib, Second Ram, Helicopter Cover, Revived). Ch. 11b: 4 → 7 (Train, Ripple, Jump Cars, Leap, Climb Outside, Girder Walk, Station Collapse). New dialogue J08.5, J10.8 (tone only, no effects).
- **The Khan rule (enforced by the validator):** J08.4 is a Timeline Sight flash — shown, never played. Mechanic says NON-PLAYABLE, trigger is a sight hold, no DIALOGUE entry, no combat trigger names it. No child killing is playable, staged, or choosable anywhere in the game.
- **Runtime:** `josh_runtime.py` — TraversalRun / ConvoyChase / SetPiece state on the director; new console commands `D.climb()` / `D.ram()` / `D.pit()` / `D.defib()` / `D.heli()` / `D.traversal_status()` / `D.convoy_status()` / `D.setpiece_status()`; flash + fixed-point messages on J08.4 / J08.8. Checklist triggers advance the traversal run; set-piece events play during the beat's hold.
- **Shared-system wiring:** `combat.py` +1 shooter (`rivers`, ambush only — hit-chance check still passes: 0.60 > Josh 0.44 at 500 cm); `patrols.py` +3 (`squad_chicago`, `squad_robbery`, `convoy_escort`); `lighting.py` +10 BEAT_LIGHTS entries; `cinematics.py` +2 sequences (`LS_Josh_Convoy` 480f, `LS_Severed_Line` 360f); `editor_tools.py` checklist 16 → 17 steps (packaging prep); `josh_levels.py` +7 props, +3 NPCs (YoungCapone, SquadMedic, ConvoyDriver), +6 lights.
- **Bugs found by the validator while wiring this in (all fixed):** my girder under-fire test ticked 60 s, which drains 120 grip and triggers a slip reset to full — the test now ticks 10 s (20 grip drained, no slip). Nothing else failed on the first full run.
- **Validation (this pass, all passing):** `echo_validate.py` PASSED (new sections: traversal, setpieces, packaging; josh 75 beats). `intro_validate.py` passes. `mock_run.py josh` 481 actors (was 410), 0 failures (new + existing assets); `mock_run.py all/trial1/trials/anchors` 0 failures; trials still 359, anchors 183.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open for Hunter. Miami High name, save-Ava/Isabella branching untouched. No new chapters invented — ch. 8/10/11b are the script's and design doc's own chapters, expanded.
- **Still needs the laptop:** in-editor verification of the expanded chapters (flash, ambush, convoy chase, girder under fire, station collapse), `BP_Convoy` / `BP_RamCar` / `BP_RiversCar` / `BP_GetawayCar`, climb/grab/balance/slide animations + ledge volumes, Chaos destruction geometry, the 12-step packaging port (Director/GameMode/SaveGame/widgets), push + playtest (all commits local only).
- **Note:** a separate assets-sourcing pass (Nov 21, Poly Haven textures — `settings.py`, `visual_design.py`, `assets_sourced.py`, `Docs/ASSETS-SOURCED.md`, `Content/ECHO/Imported/`) was in flight in the same working tree while this tranche was built. It is NOT part of this commit; its files were left untouched and uncommitted by this tranche.

## §15 — Audio, menus, accessibility & performance (Nov 21; commit TBD)

Full plan: `Docs/audio-menus-accessibility.md`.

- **Audio** (`audio.py`, new): 14 ambience beds (one per timeline state + anchor era), 17 music cues (gala → epilogue, elevator diegetic, spider = silence + one note), 42 SFX events (7 footstep surfaces, combat noise matching combat.py values, ripple tear, portal hum, snap-back, headache ring, defib 5 beats, helicopter, ram/PIT, spider scan, train collapse, crowd, rain, thunder, applause, door creak, gas hiss, match strike, keycard beep, checkpoint, quest complete/expired, Echo found, UI), mix ducking (dialogue −12 dB choice / −6 dB line, gala speech ducks crowd −9 dB), VO placeholders for all 31 dialogue beats (built from the dialogue tables — no recording exists), 6 audio Blueprints (MetaSounds / Sound Cues), `AudioSession`.
- **Actually sourced audio — 3 files, on disk, public domain, SHA-1 verified** (`Content/ECHO/Imported/Audio/Wikimedia/` + `MANIFEST.json`): `rain_and_thunder.ogg` (60.08 s, the rain bed), `applause.ogg` (17.29 s, gala reveal P03), `slow_applause.ogg` (37.41 s, gala speech P02). Downloaded from Wikimedia Commons without a login. One file first came down as an HTML error page — deleted and re-fetched clean; the manifest SHA-1 is the verified one. Everything else is to-pull in `SOUND_CATALOGUE` (BBC SFX, freesound.org login-gated — no login attempted, Sonniss, OpenGameArt, Zapsplat), licence named per entry.
- **Menus** (`menus.py`, new): 8 screens, `MenuState` state machine mirroring the UMG flow, chapter select (unlocked once reached; locked chapters show their number only), 3 save slots + autosave (slot round-trip tested; missing slot starts fresh), `PlayerSettings` (volumes, subtitles, difficulty, colour-blind, photosensitivity, shake, head bob, reduce motion — saved to `ECHO_settings.json`, separate from the campaign save), journal viewer (Echoes 12 / Ledger 10 / journals 8 / conversations 12 / Erased), 7 concrete widget build checklists (WBP_MainMenu, WBP_PauseMenu, WBP_ChapterSelect, WBP_Settings, WBP_Journal, WBP_DialogueChoice, WBP_HUD), `DialogueWidgetState` (pure-Python mirror of the dialogue widget — opens on a ChoiceSession, closes on pick/timeout, does not change what a pick does), how-to-play (8 entries).
- **Accessibility** (`accessibility.py`, new): subtitles for 40 beats (31 dialogue + 10 narration; JE.3 is both, so 40 not 41), 4 colour-blind HUD modes with text twins for every colour (suspicion is a number AND a word), 7 flash events each with a reduced version (fade, max 1–3 per 3 s, nothing strobes), difficulty Story/Standard/Hard as multipliers on the existing tunables (suspicion 27/45/63 %/s, grip drain 0.6x/1x/1.4x, timed dialogue 1.5x/1x/0.75x floored at 5 s, spider sweep 12/8/6 s, ammo 2x/1x/0.75x floored at 1).
- **Performance** (`performance.py`, new): budget rows for all 21 maps, stage totals, FPS targets (1080p Medium 30 fps on the Radeon 880M, 1080p High 60 fps discrete RTX, 1280x800 30 fps Steam Deck aspirational), light budget (40 point / 12 spot / 2 directional), ripple budget (12 s, 1.5x actors), memory budget (16 GB RAM, 1024 MB streaming pool), LOD guidance for all 8 sourced Poly Haven models.
- **Corrected this pass (measured, not claimed):** the hub mock now spawns 226 actors (was 184 before the anchor side quests added triggers) and the design stage spawns 91 (68 dressing + 23 cameras, was recorded as 70). Both still within budget (226/300, 91/100). The gala and Trial 1 maps are honestly "Unmeasured offline" — no mock target of their own.
- **Wiring:** `echo_validate.py` +4 sections (audio, menus, accessibility, performance); `editor_tools.py` checklist 17 → 18 steps (menus + audio), hub count 184 → 226, josh 410 → 481.
- **Bugs found by the validator while wiring this in (all fixed):** elevator music cue named J16.5, which does not exist (the glass elevator is J16.2); the journal viewer used the wrong flag names (Echoes are `echo_<id>`, journals `journal_<id>`, Ledger pages `ledger_<state>`); two flash-event reduced versions were flagged by a too-strict check ("no white flash" contains the word "flash" — the check now looks for "no " first); the performance table carried the stale hub 184 / design 70 counts.
- **Validation (this pass, all passing):** `echo_validate.py` PASSED (new sections: audio, menus, accessibility, performance). `intro_validate.py` passes. `mock_run.py hub` 226 / `intro` 239 / `josh` 481 / `trials` 359 / `anchors` 183 / `design` 91 / `all` 492 actors, 0 failures each.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open for Hunter. No VO was recorded (placeholders only). No audio was downloaded for anything login-gated. The dialogue widget is a spec + state machine, not a `.uasset`.
- **Still needs the laptop:** import the 3 OGG files and build the 6 audio Blueprints, pull the 8 catalogue entries (freesound login for footsteps/paper), build the 7 UMG widgets (test the dialogue widget on P02 first), measure the gala + Trial 1 actor counts in the editor, record VO, push + playtest (all commits local only).

## §16 — Historic time-travel side quests H1–H5 (Nov 21; UNCOMMITTED — see note below)

Hunter, on a voice call Nov 21, 2026, asked for the game to be longer than the ~8–12 hour estimate, with more time travel into the past where the main character can save historic figures the Death Squad is trying to kill (e.g. ancient China), with ripples back in the present. He approved it explicitly: "Yeah, no, I definitely want to do it. Go right ahead with that. Build, build, build." He also said to go in depth on all current sections, choose his own sprints, and keep building. Full plan: `Docs/historic-quests-plan.md`.

- **The override, stated plainly:** the design doc (v0.3, ch. 5) said Mongolia 1100s / Germany 1939 were visions only. Hunter's call supersedes the *scope* half — playable historic past quests are now in. It does NOT supersede the *sensitivity* half: the Khan child killing stays a non-playable flash (J08.4), no quest targets a child, no school gunfight is playable, and no quest is set in Germany 1939.
- **New modules:** `historic_beats.py` (40 beats, 5 chapters × 8, 50 triggers, 10 patrol specs in `HISTORIC_PATROLS`, registry `HISTORIC_QUESTS` in `quests.py` shape), `historic_levels.py` (5 greybox maps: `L_Historic_China105`, `L_Historic_Florence1478`, `L_Historic_Kyoto1867`, `L_Historic_Egypt2650`, `L_Historic_Syracuse212`; 22 districts, 60 props, 15 lights, 15 NPCs), `historic_runtime.py` (PIE director mirroring `anchors_runtime.py`: `D.start()/status()/start_chapter()/choose()/link()/place()/pick()/hint()/skip()`; chapters return to ch. 13b on `L_Josh_FAR`, no `gs.chapter` set, no macro ripple).
- **The five quests:** H1 Paper 105 CE — save **Cai Lun** (link puzzle, paper recipe) → `saved_cai_lun` (library's oldest paper dated 105 CE). H2 The Duomo 1478 — save **Lorenzo de' Medici** (warn Lorenzo or Giuliano; Giuliano dies anyway — history, not the Squad, reported never staged) → `saved_lorenzo` (Medici wing). H3 The Inn 1867 — save **Sakamoto Ryoma** (escape-route order puzzle) → `saved_ryoma` (Ryoma letter in the archive). H4 The First Pyramid c. 2650 BCE — save **Imhotep** (steps-plan pick puzzle) → `saved_imhotep` (plan in the museum). H5 The Circles 212 BCE — save **Archimedes** → `saved_archimedes` (circle diagram in the library). Figures are real historical adults, depicted respectfully; the Squad's involvement and Josh's presence are invented and flagged as such in the plan doc, never presented as history.
- **The save choice (one real branch per quest, `.5` beat):** `intervene` — step in front of the figure, flag `squad_knows_josh` (the Squad sees his face; nothing reads the flag yet) — or `distract` — flag `squad_blind`. Both save the figure; the choice is how, and what the Squad learns. Final `.8` beat applies the micro-ripple either way. Smaller choices: H2B.4 warn Lorenzo (`warned_lorenzo`) vs Giuliano; H4B.4 speak to Imhotep (`met_imhotep`) vs warn the overseer; H5B.4 tone-only.
- **Fixed-point rule intact (validator-enforced):** no historic figure is in `time_travel.FIXED_POINTS`, no historic beat touches a fixed point, every historic shift is a return (`"return": True`, no ripple). A save is a micro-ripple — a fact in the present — never a macro state move.
- **Shared-system wiring:** `time_travel.py` anchors `H1`–`H5` (unlocked by 13b) + 5 `(Hn, save_*)` entries in `MICRO_RIPPLES`; `game_state.py` `handoff_to_anchor` / `handoff_anchor_to_present` accept `H1`–`H5` (flags `historic_<chapter>_open/complete`, chapter stays 13b, timeline does not move); `dialogue.py` `CHOICE_EFFECTS` for the five save choices + H2B.4/H4B.4, `validate_dialogue` takes a 7th `historic_dialogue` dict; `puzzles.py` +3 datasets (`PAPER_STEPS`, `ESCAPE_STEPS`, `PYRAMID_PLANS`) and 3 PUZZLES entries; `collectibles.py` + `HISTORIC_ECHOES` (5) + `HISTORIC_NOTES` (5, locked until their quest completes) + `validate_historic_collectibles()` — base counts (12 Echoes / 8 journals) untouched; `lighting.py` `DIRECTIONAL_LABELS` + `CourtyardSun`/`SiteSun`/`PiazzaSun`/`AlleyMoon`; `main.py` new stage `historic` (`ECHO_STAGES=historic`); `echo_build_all.py` imports the three new modules; `init_unreal.py` arms the historic director; `mock_run.py` new `historic` target.
- **Bugs found by the validator while wiring this in (all fixed):** my own first `time_travel.py` edit put the H1–H5 entries *after* the ANCHORS dict's closing brace (IndentationError at import) — the entries now sit inside the dict; `historic_runtime` returned a full GameState summary dict instead of the bare `(True, msg)` tuple the base director returns (fixed to match); the level builder's `apply_lights` call passed `map_name` where the anchor pattern passes `lights` first — caught by a TypeError on the first mock run (fixed, and the argument order is now documented); the `validate_puzzles` PUZZLES set was one short because the historic datasets were added before the count was updated (fixed); `dialogue.py` `validate_dialogue` did not know the historic dict, so the new CHOICE_EFFECTS entries failed as "unknown beat" until the 7th parameter was added.
- **Validation (this pass):** `echo_validate.py` runs its two new sections (`_historic`, `_historic_levels`) clean — verified in isolation with 0 failures. `intro_validate.py` PASSES (33 beats, 39 triggers, 26 quests, 10 states). `mock_run.py historic` 0 failures (297 actors: 127 StaticMesh, 60 TargetPoint, 50 TriggerBox, 40 Note, 10 PointLight, 5 PlayerStart, 5 DirectionalLight). **The full `echo_validate.py` run reports FAILED (7) — none of them are historic.** All 7 are the concurrent NPC-AI / "deepen" tranche's in-flight, uncommitted work in the same tree: trial1 now has 20 beats (expected 12) with ids not B01..B12 and last beat not B12 (`trial1_beats.py` +90 lines, theirs); anchors R1 `L_Anchor_Changan` and R2 `L_Anchor_Steppe` name maps that do not exist yet (their R1/R2/R3 rescue-quest anchors in `time_travel.py`, added by them, not by this pass); speaker FAR has no subtitle colour and subtitled beats are 51 (expected 40) (their new dialogue in `intro_beats.py` / `quest_beats.py`). Do not "fix" those from this pass — they belong to that tranche.
- **Registration pending (one step, deliberately deferred):** `HISTORIC_QUESTS` was NOT appended to `quests.py` — the NPC-AI tranche is editing `quests.py` (+122 lines at last check) in the same tree, and appending now would collide. Once that tranche lands: `from .historic_beats import HISTORIC_QUESTS; QUESTS.extend(HISTORIC_QUESTS)`. The registry is shape-checked by the validator (unique `Q_HIST_*` ids, chain `Historic`, valid states, non-empty text). The quests are playable through the historic director today without the append.
- **UNCOMMITTED — do not commit on top of the other tranche:** at the end of this pass the working tree contains the NPC-AI tranche's extensive uncommitted work (modified: `accessibility.py`, `anchors_beats.py`, `audio.py`, `intro_beats.py`, `intro_levels.py`, `intro_runtime.py`, `intro_validate.py`, `patrols.py`, `quest_beats.py`, `quest_runtime.py`, `quests.py`, `settings.py`, `trial1_beats.py`, `trial1_runtime.py`, `visual_design.py`; new: `ambient.py`, `deepen.py`) alongside this pass's files. Committing now would sweep in their unfinished, validator-failing changes. This pass's files are: new `historic_beats.py`, `historic_levels.py`, `historic_runtime.py`, `Docs/historic-quests-plan.md`; modified `time_travel.py`, `game_state.py`, `dialogue.py`, `puzzles.py`, `collectibles.py`, `lighting.py`, `main.py`, `echo_build_all.py`, `init_unreal.py`, `echo_validate.py`, `mock_run.py`, `COOPER_BUILD_NOTES.md`, `Docs/game-systems.md`. **Also note:** the other tranche added R1/R2/R3 anchors to `time_travel.py` — R1 is Tang-dynasty Chang'an, a second China-era anchor alongside H1 (105 CE Luoyang). Different era, different concept (rescue quest vs save-the-inventor), no direct conflict, but the two China anchors should be kept distinct when R1's level is built.
- **Playtime estimate:** 5 quests × ~30–45 min + Echoes / field notes + return trips ≈ **+2.5–3.5 h** of optional play (~3–4 h with exploration). Campaign estimate moves from ~15–20 h story + 5–10 h hub to ~15–20 h story + 8–13 h optional, roughly 23–33 h for a completionist first playthrough. Estimate from beat counts, not a playtest — nothing here has run in Unreal.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name, save-Ava/Isabella branching untouched. Whether `squad_knows_josh` should have consequences in a later chapter (flag exists, nothing reads it yet). Whether to add more historic quests (Hunter named ancient China as the example — H1 is that; H2–H5 are the next four, chosen for the same pattern: a public assassination the Squad could plausibly join).
- **Still needs the laptop:** build the five historic maps (`ECHO_STAGES=historic`), PIE on each, the historic director console commands, the five micro-ripples in the present-day hub, the historic Echoes / field notes, the one-step `quests.py` append above, push + playtest (all commits local only).

## §17 — NPC AI + ambient life + side content + rescue anchors + QA docs (Nov 21; my tranche — §18 reconciles it with the sibling tranches, §19 lands the hub-life merge)

Hunter, on a voice call Nov 21, 2026: "continue developing? Just build, build, build." This section lands the tranche assigned by that call — and, because the working tree is shared, it consolidates three sibling tranches that were in flight at the same time. **Why one commit:** the tranches share files (`time_travel.py`, `dialogue.py`, `echo_validate.py`, `quests.py`, `game-systems.md`, this file). A partial commit of only one tranche's files would commit the shared files' other tranches' edits without their new modules and leave the committed tree broken. §16's "do not commit on top of the other tranche" note was written when this tranche was validator-failing; that condition no longer holds — every validator in the tree passes now (see below).

- **NPC AI (`npc_ai.py`, new):** 5 archetypes (officer sight 2000 / suspicion 45, guard 1800/45, squad 2500/60, civilian 1200/0, companion 1500/0), 6 guard states (patrol / suspicious / alerted / hunting / searching / returning), `GuardBrain` (difficulty suspicion multipliers Story 0.6 / Standard 1.0 / Hard 1.4, matching `accessibility.py`; a hunt that catches the player resets the beat to checkpoint — never death, per `combat.py`), `CompanionBrain` (follow / wait / hide / distract / door; Dylan foot-in-door 10 s, Charlie distraction 15 s, Ava overwatch, FAR cover), `CivilianBrain` + `Crowd` (gunfire → flee/hide by state, alarm → hide/flee, ripple → shelter, protest → march, curfew → queue, celebration → cheer), `SquadTactics` (3–4 fireteam, point / flank / suppress / cover, flank after 5 s in cover, fixed `BREACH_STEPS`), 4 NPC Blueprint specs (`BP_NPC_Guard`, `BP_NPC_Squad`, `BP_NPC_Civilian`, `BP_NPC_Companion`, each with State Tree / Behaviour Tree, senses, laptop step). **Bug fixed:** `Crowd.flee_from` did nothing when the threat was exactly at the crowd centre (dx=dy=0); it now runs in a fixed +x direction.
- **Ambient life (`ambient.py`, new):** 10 encounters (vendor, busker, newsboy, ration line, protester, survivor, guard chat, recruiter, the dog, chaplain), each once per timeline state, reset on ripple; 7 ambient NPCs; encounters never give FAR trust and never touch a fixed point. The dog is in every state. 4 new patrols in `patrols.py` (Tip Caller, Guide, Vendor, Busker) + 4 entries in `quest_runtime.py` `AMBIENT_PATROLS`; their 4 mannequins are a laptop step in `hub_levels.NPCS` (the runtime skips actors that do not exist yet). **Bad edit caught and reverted mid-session:** a list-format insert into the `PATROLS` dict broke the file; re-added in dict format, parses clean.
- **Side content — 13 new hub quests (26 total, 75 quest beats):** Q_S0_TIPLINE, Q_S0_WITMORE, Q_S0_INVESTOR, Q_S1A_FAMILIES, Q_S1B_CAMERAS, Q_S2A_LASTTRAIN, Q_S3A_PIECES, Q_S2_SCAVENGE, Q_S3_CARAVAN (the game's second real branch: take the supplies vs let it pass, flags `caravan_took_supplies` / `caravan_let_pass`), Q_S3_CHECKPOINT, Q_LAB_HARBOR, Q_LAB_CAMPUS, Q_WORLD_ECHO2 (6 more echoes, single checklist beat by design). The two new side labs are flagged `"invented": True` — inventions, NOT Hunter-approved targets (fictional Lakemont labs only). 5 new dialogue beats (Tip Caller, Witmore, Investor, Survivor, FAR Commander) are subtitled and VO-covered. **Fixes while wiring:** the missing `"invented"` flags were added to both lab quests; the Q_WORLD_ECHO2 single-beat check was relaxed to ≥1 (the multi-echo pattern is one checklist beat by design).
- **Rescue anchors (`rescue_anchors.py`, new, full plan `Docs/rescue-plan.md`):** 3 quests, 11 beats, 13 triggers, pure `RescueDirector` (in-order only, out-of-order and pre-rig starts raise). RQ_CHINA "The Scholar of Chang'an" (Tang dynasty, new map `L_Anchor_Changan`, 4 beats: reach observatory, warn-or-silent dialogue, 2 false trails, walk to gate); RQ_KHAN "The Boy on the Steppe" (Mongolia 1100s, new map `L_Anchor_Steppe`, 4 beats: reach camp, warn-or-silent dialogue, hide the boy 3 s, 2 false trails); RQ_CHICAGO "The Neighbour Boy" (early-1900s Chicago, existing A4 map, 3 beats: find, hide 3 s, walk to streetcar). Unlocked after ch. 13b, return to ch. 13b, never set `gs.chapter`; the rescue always succeeds; the micro-ripple only sticks if Josh warned first (warn flags `warned_scholar` / `warned_camp` in `dialogue.py` CHOICE_EFFECTS; R3 has no warn gate). **The Khan exception, stated plainly:** Hunter's Nov 21 approval supersedes the design doc's "Mongolia 1100s visions only" rule for the rescue only — warn/hide/misdirect, the squad never reaches the boy, no child is harmed, no killing is playable, enforced by the validator's banned-phrase check. **No 1939 Germany rescue was built** (sensitive territory, Hunter did not ask for that one; needs his explicit call). Wiring: anchors R1/R2/R3 + MICRO_RIPPLES in `time_travel.py` (allowlist updated; FIXED_POINTS comment notes the Khan exception); MAP_R1/MAP_R2, MAP_BOUNDS, MARKS in `anchors_beats.py` (CHAPTERS/RETURN_TO additions were reverted — the `_anchors` validator requires exactly 8 beats per chapter); greybox + triggers + checkpoints + notes in `anchors_levels.py` (`build_all()` now builds 5 maps); palettes A0800/A1100 + 8 dressing items in `visual_design.py`; `SteppeMoon` in `lighting.py` DIRECTIONAL_LABELS. **Fix found while wiring:** the rescue mechanic parser did not strip "(3 s)" parameters — fixed.
- **Subtitles/VO:** subtitled beats 40 → **71** (5 new quest dialogue beats; rescue dialogue via the anchors default speaker Josh; Sprint 3 added 18 more dialogue beats, all covered the same way — `all_subtitled_beats()` unions the dialogue tables); VO beats **62** (rescue dialogue added to `audio.py` `vo_lines()`; Sprint 3's new dialogue beats are auto-covered because `vo_lines()` is built from the dialogue tables — 128 VO lines total). Historic dialogue is still the exception (see known gaps).
- **Validators (`echo_validate.py`):** new sections `_npc_ai`, `_ambient`, `_side_content`, `_rescue`; `_trial1` updated to 20 beats (B01..B12a, B12a last); `_accessibility` count 40 → 53; `_anchors_levels` completeness loop extended to MAP_R1/MAP_R2; `_performance` budget rows 21 → 23, hub check (361, 400, True); `_packaging` counts 24 runtime modules / 16 blueprints, blocked set now {vehicles, combat, traversal, npc_ai}; `_visual_design` palette list now 6 anchor eras; `_dialogue` passes `rescue_dialogue`; docstring checks 16–19 added. `packaging.py`: RUNTIME_MODULES 24 (+npc_ai, ambient, rescue_anchors; npc_ai "blocked" on the 4 NPC Blueprints + perception), PORT_TABLE entries for the three, REQUIRED_BLUEPRINTS 16 (+4 NPC Blueprints, depends_on BP_ECHO_Director). `editor_tools.py`: anchors stage lists 5 maps + rescue note; hub 361 actors; anchors 5 maps/35 beats; trial1 20 beats; VO 44 beats; josh 75 beats.
- **Performance corrections (measured, not claimed):** hub mock now spawns **361 actors** (was 226 at `ba6118d`; growth is the 13 new side quests' 37 beats plus the historic quests' 12 beats) — over the old 300 budget, so hub budget raised 300 → 400 and STAGE_ACTORS hub 226 → 361; intro mock **288** (was 239); design mock **111** (88 dressing + 23 cameras), budget 100 → 120. Dressing is now 88 items across 17 maps. MAP_BUDGET has 23 rows.
- **Baseline failures at session start (7) and how they cleared:** trial1 12 → 20 drift (3) — validator updated to the deepened 20; anchor R1/R2 unknown maps in the `time_travel.py` allowlist (2) — allowlist updated; speaker FAR colour (cleared on its own — FAR was already in the colour table); subtitles 51 vs 40 (1) — count updated to 53. The `_ambient` runtime-wiring check parses `quest_runtime.py` with ast instead of importing it (it imports `unreal` at top level and cannot be imported offline); a nonsense ambient-ids check was removed.
- **QA docs (new):** `Docs/qa-playtest.md` (per-chapter test cases, per-system regression checks, known-gaps list, bug-tracker template — pure data, no invented playtest results; every case NOT RUN) and `Docs/rescue-plan.md` (R vs H distinction, Khan exception, no-1939 rule).
- **Polish pass:** dialogue `on_start`/`on_done` lines added where the anchor pattern has them (R1B.2/R2B.2 warn beats; Q_S3_CARAVAN.B2/B3). The empty-`on_start` audit found it is an established pattern (12 pre-existing quest beats, 10 Trial 1 beats, 1 intro `on_done`) — no other polish edits were made. No `on_start` was invented for beats whose mechanic prints its own line (dialogue/choice beats).
- **Docs updated:** `Docs/game-systems.md` — new section "NPC AI + ambient life + side content + rescue quests" and stale counts fixed (Trial 1 12 → 20 beats, anchors mock 183 → 277, intro 239 → 288, hub 226 → 361, design 91 → 111, VO 44 → 62, subtitles 53 → 71, budget rows 21 → 23). Total: **370 beats** (intro 33, Trial 1 20, Trials 2–7 74, Josh 93, hub quests 75, anchors 24, historic 40, rescue 11).
- **Consolidated sibling tranches in this commit:** §16 historic H1–H5 (40 beats, 5 maps, `historic_runtime.py`, plan doc) — validated by its own `_historic` / `_historic_levels` sections; and the deepening Sprints 1–3 (`deepen.py` + `deepen_validate.py`, intro 22 → 33 / Trial 1 12 → 20, doc `Docs/deepen-sprint1.md`; `hub_life.py` + `hub_life_validate.py`, 26 ambient NPCs / 22 district changes / 12 companion conversations / 8 collectibles, doc `Docs/hub-life-plan.md`; `deepen3.py` + `deepen3_validate.py`, Trials 2–7 52 → 74 beats / Josh arc 75 → 93 beats, 3 new deduction puzzles, 7 new patrols, the `spider_scaffold` traversal route, ch. 10 now 9 beats). Sprint 3 landed mid-commit: its beats/triggers/data arrived first and its validator integration (echo_validate count updates, `DP.register()` + `D3.register()` in `main()`, the `quests.py` historic append, the `validate_puzzles` 19-key set) landed minutes later from the same sibling pass; the final landing step applied here was the `mock_run.py` `_trials_checks` 52 → 74 fix its validator named, plus the matching `_mock_trials` update in `deepen3_validate.py` and the two stale section headers in `echo_validate.py`. **The historic registration is DONE:** `HISTORIC_QUESTS` is now appended to `quests.py` (31 quests total) with the `_quests` validator adjustment the historic tranche predicted — the quests are in the hub quest list, playable through both directors.
- **Known gaps carried forward (also in `Docs/qa-playtest.md`):** historic dialogue has no subtitle/VO coverage; historic maps have no performance budget rows; `historic_runtime` missing from the packaging table; `deepen.py` / `deepen3.py` registrations should eventually move into `dialogue.py` / `puzzles.py` / `patrols.py` / `lighting.py` proper (both modules say so in their docstrings; `deepen_validate.py` / `deepen3_validate.py` check every entry has a matching beat, so the move is verifiable); hub-life merge (`register()` + a `_hub_life` section in `echo_validate.py`) still pending; the 4 ambient mannequins are a laptop step; gala + Trial 1 actor counts unmeasured offline.
- **Validation (this pass, all passing):** `echo_validate.py` PASSED (new sections npc ai, ambient, side content, rescue, hub life). `intro_validate.py` OK (33 beats, 39 triggers, 31 quests, 10 states). `mock_run.py` 0 failures on every target: all 492, ripple 729 / 728 / 3627, intro 288, hub 409, josh 536, trials 425 (74 beats, 81 triggers, 74 notes, 20 lights, 6 maps), anchors 277 (35 beats, 39 triggers, 35 notes, 15 lights, 5 maps), historic 297, design 23 / 111. `deepen_validate.py` PASSED. `deepen3_validate.py` PASSED (exit 0). `hub_life_validate.py` PASSED (exit 0).
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name, save-Ava/Isabella branching untouched. No 1939 Germany rescue. No VO recorded. No audio downloaded for anything login-gated. No `.uasset` built.
- **Still needs the laptop:** push all local commits from his laptop; `ECHO_STAGES=intro/hub/josh/trials/anchors/design/historic` builds + PIE playtests in Unreal 5.8 (run `Docs/qa-playtest.md` — every case is NOT RUN); build the 4 NPC Blueprints (AI Controller + State/Behaviour Tree + AISense_Sight/Hearing) before any guard/companion/crowd moves in-editor; build the 4 hub mannequins (Tip Caller, Guide, Vendor, Busker); write the thin PIE wrapper for `RescueDirector` (or drive rescues from the anchors director); Fab downloads + `MATERIAL_OVERRIDES`; MetaHuman/Echo car/weapon/spider/elevator/`BP_RiversCar`/`BP_GetawayCar`/`BP_Convoy` assets; MRQ presets; UMG dialogue widget; import the 3 OGG audio files + build 6 audio Blueprints; pull the 8 sound-catalogue entries; build the 7 UMG widgets; record VO; measure gala + Trial 1 actor counts; greybox geometry for the 22 hub-life district changes + patrol specs for the 26 hub-life NPCs.

## §18 — Reconciliation: NPC AI + historic + deepening sprints 1–3 landed, validator green (Nov 21)

Hunter: "keep building." First job was reconciling the shared tree, which
had three uncommitted sibling tranches on top of `ba6118d` and a failing
validator (11 failures). Nothing was reverted — every tranche's work was
coherent, the failures were stale validator pins and missing registrations.

- **What the tree held:** §17 (NPC AI, ambient life, 13 side quests, rescue
  anchors, historic H1–H5, deepen Sprints 1–2) plus Sprint 3 (`deepen3.py`,
  18 new Josh beats + 22 new Trials beats + spider-scaffold traversal
  route). Total at reconcile time: 56 changed/untracked files.
- **The 11 failures and their fixes (all in the validator / wiring, none
  in the beat data):**
  1. Josh 75 → 93, Trials 52 → 74, ch. 10 8 → 9, traversal 6 → 7,
     subtitles 53 → 71 — Sprint 3 added the beats; the pins were stale.
     Updated in `echo_validate.py` (and the docstring / print lines).
  2. The three Sprint 3 puzzles (T2B.5a pick, T3B.4a link, J11.1a link)
     had no PUZZLES entry at validate time: the directors call
     `deepen3.register()` at import, but `echo_validate.py` never did.
     `main()` now calls `DP.register()` and `D3.register()` first —
     same idempotent-merge pattern the runtimes use.
  3. `validate_dialogue` flagged B03a (deepen's Trial 1 beat-cop choice)
     as unknown: `_dialogue()` never passed `trial1_dialogue=TB.DIALOGUE`
     (the dialogue entry is in `trial1_beats.py`). It does now.
  4. `validate_puzzles()` had a hard-coded key set — extended with
     B08a, T2B.5a, T3B.4a, J11.1a, R03a, T02a (the deepen / deepen3
     puzzles).
  5. `deepen_validate.py` dressing pin 80 → 88 (rescue pass added 8).
- **Historic quests wired in (the one-step append §16 deferred):**
  `quests.py` now appends `HISTORIC_QUESTS` (try/except import so both
  package and bare imports work — `intro_validate.py` imports quests
  bare). Registry is 31 quests (26 + 5 historic). `_quests()` looks
  historic quests up in `HB.BEATS` via `beats_for()` (8 beats each),
  not `QB.BEATS`. Historic quests never erase (their `available_in`
  is S3/S3a/S4 and `far_trust` ignores the Historic chain).
- **Kept, not reverted:** all Sprint 3 content — the 8 deepen3 choice
  effects (T2B.3a, T3B.2a, J09.1a, J12.1a, two picks each, read by
  later beats via `reads_flags`), the 7 new patrols, the 39 beat-light
  entries, the spider-scaffold route. No fixed outcome changed
  (J15.3a still has no choice effect; Ava's death stays a fixed point).
- **Validation (reconciled, all passing):** `echo_validate.py` PASSED
  (intro 33 beats / 39 triggers / 31 quests / 10 states; josh 93;
  trials 74; subtitles 71). `intro_validate.py` PASSED.
  `deepen_validate.py` PASSED. `hub_life_validate.py` PASSED.
  Mock runs, 0 failures each: all 492, hub 361, intro 288, josh 536
  (was 481 — Sprint 3 beats added triggers/notes), trials 425 (was
  359), anchors 277, historic 297, design 23, trial1 617.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open.
  Miami High name, save-Ava/Isabella branching untouched.
- **Still pending (carried forward):** the hub-life merge
  (`HL.register()` payload — conversations/echoes/journals into
  `collectibles.py`, ambient-NPC patrols, district-change props and
  26 mannequins into `hub_levels.py`, journal-viewer counts) — that
  is the next sprint, below. No `.uasset` built, no Unreal run, no
  push (same auth blocker).

## §19 — Hub-life merge (Sprint: deepen the hub, Nov 21)

The pending item from §17/§18, done now that the tree is clean: the
hub-life module (`hub_life.py`, 26 ambient NPCs, 22 district changes,
12 conversations, 5 Echoes, 3 journals) is merged into the shared
systems instead of sitting alongside them. `hub_life.py` itself is
unchanged as data (only its MERGE docstring now says merged); the
merge lives in the shared files.

- **Collectibles (`collectibles.py`):** the 12 hub conversations are
  appended to `CONVERSATIONS` (24 total); `HUB_ECHOES` (5) and
  `HUB_JOURNALS` (3) are exposed from the same module. `find_echo`
  and `journal()` search the hub lists too, so a hub Echo / field
  note works through the shared layer (verified: `hl_echo_menu_2010`
  findable in S0, `hl_journal_bodega` readable at ch. 7). The base
  counts are untouched (12 Echoes / 8 Rivers journals / 10 Ledger
  pages); the journal viewer shows 17 Echoes / 11 journals.
- **Patrols (`patrols.py`):** 20 `hub_hl_*` routes, one per
  multi-waypoint ambient NPC (2 waypoints → pingpong, 3 → loop,
  80 cm/s, 2 s pause). `hub_hl_` prefix so they can never collide
  with the ambient.py `hub_<name>` patrols. `validate_patrols()`
  passes with no errors.
- **Hub level (`hub_levels.py`):** all 22 district-change props in
  `PROPS`, state-tagged with the states the change exists in
  (BodegaShutters S0, RiversBillboard S1b, WallGraffiti S3 …); all 26
  ambient-NPC mannequins in `NPCS` as `HL_<Name>` (e.g.
  `HL_CornerVendor`), so they cannot collide with the existing
  `FARContact` / `Protester1` labels.
- **Erased log (`game_state.py`):** `advance_timeline()` now also
  records hub conversations a ripple kills, via
  `hub_life.hub_erased_on_ripple()` (lazy import — hub_life imports
  game_state, so a top-level import would be circular). Verified:
  S1 → S1a erases `hl_conv_dylan_seam` and `hl_conv_ava_bodega`
  into the same Erased log the quests use, and the Journal's Erased
  page shows them. The quest director exposes the same rule through
  `quest_runtime.hub_conversations_for()` /
  `hub_erased_on_ripple()`.
- **Validator (`echo_validate.py`):** new `_hub_life` section —
  runs `hub_life_validate.validate_hub_life()`, checks the 24
  conversations / 5 hub Echoes / 3 hub journals, every hub patrol
  and prop / mannequin present, the ripple-erasure live test, and
  the hub echo / journal live tests. `hub_life_validate.py`'s
  pre-merge collision guards were inverted, not deleted: props must
  now BE in `hub_levels.PROPS`, hub conversation ids must now BE in
  collectibles (they are the same lists after the merge); the
  state_diffs no-collision rule is unchanged. `menus.py` journal
  pins updated (17 Echoes, 11 journals).
- **Performance (measured):** hub mock 361 → **409 actors**
  (0 failures); budget raised 400 → 450. Josh 536 and trials 425
  (Sprint 3 growth) are now pinned in `STAGE_ACTORS` too
  (536/700, 425/500). Editor checklist hub count updated to 409.
- **Validation (this pass, all passing):** `echo_validate.py`
  PASSED (incl. the new hub-life section). `intro_validate.py`
  PASSED (33 beats, 39 triggers, 31 quests). `deepen_validate.py`
  PASSED. `hub_life_validate.py` PASSED. Mock runs, 0 failures
  each: all, hub 409, intro 288, josh 536, trials 425, anchors
  277, historic 297, design 23, trial1 617.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
  open. No save-Ava/Isabella branch (hub conversations were
  re-checked by the validator: none promises one). No new chapter,
  target, or real person.
- **Still needs the laptop:** in-editor verification of the hub
  with 26 more mannequins and 22 state-tagged props (does the
  district read as alive, not crowded?), the hub conversations in
  play, the Erased page showing erased conversations, push +
  playtest (all commits local only).

## §20 — Deepening Sprints 4–5 + QA audit, Sprint 6 (Nov 21)

This section was missing from the dated log (audit N-18); it is
written now, at reconcile time, from `Docs/deepen-sprint4.md`,
`Docs/systems-deep-plan.md`, and `Docs/qa-audit-sprint6.md`.
Campaign total after these sprints: **389 beats** (intro 33,
Trial 1 20, Trials 2–7 74, Josh 93, hub quests 75, anchors 33,
historic 50, rescue 11), 490 triggers, 31 quests, 20 puzzles,
73 subtitled beats, 64 VO beats / 132 lines (all placeholders).

- **Sprint 4 — anchors + historic deepening** (`deepen4.py`,
  `deepen4_validate.py`, `Docs/deepen-sprint4.md`): anchors
  A2/A3/A4 24 → 33 beats (3 each), historic H1–H5 40 → 50
  (2 each), 8 new micro-ripples (2 anchor, 6 historic), 9 new
  collectibles (6 Echoes, 3 anchor field notes), 6 companion
  conversations reacting to the new ripples, 6 patrols, 19
  beat-light entries, 1 new puzzle (A2B.7b). `deepen4.register()`
  merges idempotently; the anchors/historic runtimes call it at
  import. The Journal already shows the 6 Sprint 4 Echoes and
  the 3 anchor notes.
- **Sprint 5 — systems deepening** (`systems_deep.py`,
  `systems_deep_validate.py`, `Docs/systems-deep-plan.md`):
  10 combat encounters (difficulty-tuned suspicion / ammo /
  waves / spider sweep), 7 traversal routes (incl. the squeeze
  kind + smoke drain), 5 set pieces + 2 camera rails, 5 music
  cues + 5 SFX + 3 ambience beds, 5 VO_DEEP beats (7 bark lines),
  10 chapter-select replay rules, 6 JOURNAL_DEEP field notes,
  7 SUBTITLES_DEEP lines, 2 FLASH_DEEP events with reduced
  versions. `systems_deep.register()` merges the data tables
  idempotently — but three one-line merges into the shared files
  were still pending at audit time: VO_DEEP into `audio.vo_lines()`,
  JOURNAL_DEEP into `menus.journal_pages()`, CHAPTER_SELECT_DEEP
  into chapter select. Those are the next sprint's fixes (audit
  F-11–F-13), not done here.
- **Sprint 6 — QA audit** (`audit6.py`, `Docs/qa-audit-sprint6.md`):
  read-only checker over the whole campaign. Verified: 389 unique
  beats / 490 unique triggers / 0 duplicate collectible ids;
  every trigger and checklist entry resolves; every read flag is
  produced; all 20 puzzles solvable; the full handoff chain walks
  end to end (P → 6 → 7 → 6b → 6c → 7 → T4 → 11b → T5 → 12 →
  T6 → 13c → T7 → 15 → 18 → E); FULL_LADDER contiguous; anchors
  never move the chapter; 0 banned-brand hits in 2,131
  player-facing strings. **40 findings: 22 FIX, 18 NOTE, 0 BLOCKER.**
  Top fixes carried to the next sprint: historic collectibles
  invisible in the Journal (F-01/F-02), historic dialogue with no
  subtitles or VO (F-03/F-04), the three Sprint 5 merges (F-11–
  F-13), performance bookkeeping (F-05–F-10: historic/trial1 stage
  entries, design 111-vs-23 definition, historic MAP_BUDGET rows,
  Trial 1 617 actors vs 300 budget), stale doc numbers (F-14–F-22).
  Notes carried forward: 24 produced-but-never-read flags (the
  convoy/caravan branch flags and `squad_knows_josh` /
  `squad_blind` are recorded for later chapters, read by nothing
  yet — the next sprint's Epilogue reads them); chapter-select
  entry states vs detour arrivals (ch. 7 / 11b / 13c / 15, plus
  the T4 chain artefact); the two shift triggers with no `'to'`
  (by design).
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
  open. Miami High name, save-Ava/Isabella branching untouched.
  No 1939 Germany content. No VO recorded.
- **Still needs the laptop:** everything in `Docs/qa-playtest.md`
  (every case NOT RUN), push + playtest (all commits local only).

## §21 — QA fixes F-01–F-22 + Epilogue / New Game+ (Nov 21; this tranche)

Reconcile first: the tree at the start of this tranche was the
§20 reconcile commit 567a107 plus the uncommitted QA-fix pass and
epilogue module described in the handoff. Nothing was stale — git
status showed the same uncommitted files, no conflicts, no sibling
tranche in flight. This tranche finished that work and committed
it (see below).

- **QA fixes F-01–F-22 applied** (audit now 0 FIX / 18 notes):
  - F-01/F-02: `menus.journal_pages()` includes
    `CX.HISTORIC_ECHOES` (flag `echo_<id>`) and
    `CX.HISTORIC_NOTES` (flag `note_<id>`). Journal now shows
    28 Echoes / 10 Ledger / 19 journals / 30 conversations.
  - F-03/F-04: historic dialogue (11 beats) is now subtitled and
    VO-covered — `accessibility` and `audio` union
    `HB.DIALOGUE` like every other dialogue table.
  - F-11–F-13: the three Sprint 5 merges landed — `audio.vo_lines()`
    loops `VO_DEEP` (lazy import; bark lines extend the beat, response
    `""`), `menus.journal_pages()` has a 6th `field_notes` section
    reading `JOURNAL_DEEP`, `menus.chapter_replay_encounters()`
    consults `CHAPTER_SELECT_DEEP` (chapter unlocked AND unlock beat
    in `gs.completed_beats`; H3/A4 rules excluded — not in
    `CHAPTER_MAP`, they unlock in their own directors).
  - F-05–F-10: performance bookkeeping — `STAGE_ACTORS` /
    `STAGE_BUDGETS` gained `historic: 336/400`, `trial1: 617/700`;
    5 historic `MAP_BUDGET` rows with mock-measured counts
    (66/68/67/67/68 = 336, budgets 100 each); Trial 1 budget
    300 → 700; design spawned actors defined as 111 (88 dressing
    + 23 cameras), `MEASURED_MOCK["design"]` corrected 23 → 111.
  - F-14–F-22: doc numbers re-pinned to the measured values
    (`game-systems.md`, `qa-playtest.md`,
    `audio-menus-accessibility.md`, `editor_tools.py:122`).
- **Epilogue + New Game+** (`epilogue.py`, `epilogue_validate.py`,
  `Docs/epilogue-plan.md`, § in `Docs/game-systems.md`): the walk
  JE.4–JE.9 (ch. E, S5, `L_Josh_Riverside`), 9 ending lenses in
  priority order (`ending_for(gs)` deterministic; empty save earns
  only `quiet_return`), NG+ (`kept_flags()` /
  `new_game_plus(gs)` / `ngplus_summary(gs)`), save version 3
  (v2 loads fine, NG+ off), detour entry states
  (`chapter_entry_state()`; T4 deliberately not special-cased —
  its S1b bare-chain arrival is a chain artefact). The walk never
  changes the ending; JE.2/JE.3 untouched; Q1 unresolved by design.
- **JE.8 is a real dialogue beat in the shared systems**: `EP.DIALOGUE`
  is unioned into `accessibility` (subtitles) and `audio` (VO) as a
  9th source, and `audit6.py` includes `("epilogue", EP)` in
  `BEAT_MODULES` (with `BEATS = EPILOGUE_BEATS` alias in
  `epilogue.py`). Campaign total is now **395 beats / 496 triggers**;
  subtitled 85 beats (76 dialogue + 10 narration, JE.3 both), VO
  81 beats / 163 lines.
- **Audit fix of a checker bug, not the game**: `_dialogue()`'s
  produced-flag set now includes micro-ripple receipt flags
  (`{v[0] for v in TT.MICRO_RIPPLES.values()}`) — the epilogue
  walk reads the historic save flags, which are produced by
  `time_travel.micro_ripple`, not by a choice effect. Without this
  the audit would BLOCKER-flag JE.5's reads. The 18 remaining notes
  include the produced-but-never-read flags the epilogue still does
  not read through a beat: `squad_knows_josh` is now read by JE.8
  (its `reads_flags`), the 5 historic save flags are read by JE.5,
  but the branch/lens flags (caravan, convoy, `saved_child_1978`,
  FAR trust, Erased log) are read by `ending_for()` / the memorial,
  not by a beat's `reads_flags`, so the audit still lists them —
  a checker-scope gap, not a game gap.
- **Validator bug caught by the run**: the first `_epilogue` check
  in `echo_validate.py` tested NG+ unlocks against a save at ch. E,
  where every chapter is unlocked by index — the test was wrong,
  not the code. It now uses a cycle that reached 11b (11b unlocked,
  12 not).
- **Validators**: `echo_validate.py` PASSED (new `_epilogue`
  section: 6 beats / 9 lenses, JE.8 subtitles + VO, main-menu NG+
  entry, NG+ chapter unlocks); `intro_validate.py` PASSED;
  `epilogue_validate.py` PASSED (walk + lenses + NG+ + JE.8
  subtitles/VO, then the full tree); `audit6.py` 18 findings
  (0 fix-needed, 18 notes); `py_compile` clean; `mock_run.py all /
  intro / hub / josh / trials / anchors / historic / design`
  0 failures.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
  open. Miami High name, save-Ava/Isabella branching untouched.
  No 1939 Germany content. No VO recorded.
- **Still needs the laptop:** drive the epilogue walk from the
  josh director after JE.3 on `L_Josh_Riverside` in S5; build the
  NG+ menu entry + summary screen in the UMG MainMenu widget; play
  the walk once per ending lens; everything in
  `Docs/qa-playtest.md` (every case NOT RUN); push + playtest
  (all commits local only).

## §22 — Historic quests H6–H10 + labs/FAR deepening (Nov 21; this tranche)

Hunter: "keep improving next sprint" (Nov 21). Five new historic
time-travel quests + 2 side labs and 2 FAR missions deepened to 6
playable beats each. Full plan: `Docs/historic-h6-h10-plan.md`.

- **H6–H10 (40 new beats, 50 new triggers, 5 new maps, 5 new
  quests):** Hypatia of Alexandria 415 CE (commentaries link puzzle),
  Leonardo da Vinci Florence 1503 (flying-machine sketch pick),
  Ada Lovelace London 1843 (Bernoulli program order), Marie Curie
  Paris 1898 (ore→element link), Alan Turing Cambridge 1936
  (universal-machine table pick). Same shape as H1–H5: arrive →
  Timeline Sight → flickers → puzzle → real save choice (.5,
  intervene `squad_knows_josh` vs distract `squad_blind`) → stealth
  → save (Return beat B.8 carries the micro-ripple, same as H1–H5)
  → return to ch. 13b. No 1939 Germany, no child target, no
  fixed-point touch (validator-enforced).
- **Labs / FAR (11 new beats, 12 new triggers):** Q_LAB_POWER 3→6
  (Backup hold, Server Room collectible, Out in the Dark),
  Q_LAB_GHOST 4→6 (Prototype's Voice dialogue with Witmore, Seam
  Closes hold), Q_FAR_RADIO 3→6 (Broadcast Live, Patrol, City
  Hears), Q_FAR_WALL 3→6 (Medics checklist, Megaphone dialogue,
  Wall Holds). Hub consequences in `quest_beats.HUB_CONSEQUENCES`
  (validator-checked) and each beat's `on_done`.
- **Shared systems:** `time_travel.py` anchors A6–A10 + 5
  micro-ripples; `game_state.py` handoffs; `dialogue.py` 10 new
  CHOICE_EFFECTS; `puzzles.py` 5 new puzzles (all solve);
  `collectibles.py` 10 Echoes + 10 notes; `lighting.py` 5 new sun
  labels; `epilogue.py` save flags/names/library lines 5→10 (JE.5
  reads all ten).
- **Bugs the validators caught (all fixed):**
  - `historic_levels.build_all()` only built H1–H5 — the mock was
    silently spawning 336 actors / 5 PlayerStarts for a 10-map
    stage. Now builds all 10; mock historic is 631 actors.
  - My first micro-ripple check pinned B.7; the ripple lives on
    the Return beat B.8 (H1–H5 pattern). Validator corrected to B.8.
  - `time_travel.validate_time_travel()` had a hardcoded map
    allowlist without the 5 new maps. Extended.
  - Hub mock moved 409→444 (+35: 12 triggers, 11 notes, 11
    checkpoint TargetPoints, 1 collectible box). Recorded numbers
    updated everywhere; hub budget raised 450→500 on the
    established precedent (trial1 300→700, hub 400→450) — 444/450
    left no headroom for the next sprint.
  - The two new lab/FAR dialogue beats (Q_LAB_GHOST.B5,
    Q_FAR_WALL.B5) are tone-only by design (audit lists them as
    such); their consequences live in `on_done` / HUB_CONSEQUENCES.
- **Totals now:** 446 beats / 558 triggers, 36 quests (26 hub +
  10 historic), 92 subtitled (83 dialogue + 10 narration, JE.3
  both), 88 VO beats / 177 lines (placeholders only), journal 33
  Echoes / 10 Ledger / 24 journals / 30 conversations. Playtime
  estimate (beat-count reasoning, not playtest): main ~12–15 h,
  completionist ~20–25 h.
- **Concurrent work in the tree (NOT this tranche):** a second
  graphics pass is running in parallel — it added 45 Poly Haven
  textures, a 9th FBX model (`cardboard_box_01`), 4 HDRIs and 6
  derived textures (uncommitted: `Content/ECHO/Imported/…`,
  `assets_sourced.py`, `MANIFEST.json`, `Derived/_generate.py`,
  new `graphics_detail.py`). It left `validate_performance`
  failing on the missing MODEL_LOD row for `cardboard_box_01`, so
  this tranche added the one 4-line LOD row (same shape as
  `wooden_crate_01`) to keep the validators green. That row is the
  only edit of mine outside this sprint's own files; the rest of
  the graphics pass is untouched and NOT committed here.
- **Validators:** `echo_validate.py` PASSED; `intro_validate.py`
  PASSED; `audit6.py` 18 findings (0 fix-needed, 18 notes — same
  shape as §21); `deepen4_validate.py` PASSED; `py_compile` clean;
  `mock_run.py all / intro / hub / josh / trials / anchors /
  historic / design / trial1` 0 failures (historic 631, hub 444,
  all 492, ripple 729/728/3627).
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
  open. Miami High name, save-Ava/Isabella branching untouched.
  No 1939 Germany content. No VO recorded. The other two side labs
  (Q_LAB_HARBOR, Q_LAB_CAMPUS) are still 2–3 beat chains, still
  flagged invented / not Hunter-approved.
- **Still needs the laptop:** push all local commits from his
  laptop; build every map stage in Unreal 5.8 + PIE playtests
  (`Docs/qa-playtest.md` — every case NOT RUN, including new
  HS-06); Fab downloads + `MATERIAL_OVERRIDES`; MetaHuman / Echo
  car / weapon / spider / elevator / `BP_RiversCar` /
  `BP_GetawayCar` / `BP_Convoy` assets; MRQ presets for
  `LS_Intro_Funeral` / `LS_Josh_Elevator` / `LS_Miami_Finale`;
  UMG dialogue widget.

## §23 — Rivers interludes RV1–RV4 + graphics pass 2 reconciled (Nov 21; this tranche)

- **Reconcile first, as instructed.** Tree at start: HEAD `69522f9`
  (historic H6–H10 + labs/FAR), 113 files changed / uncommitted —
  the graphics / assets pass 2 from the parallel tranche
  (`graphics_detail.py`, 30 new Poly Haven textures, 4 HDRIs,
  cardboard box, 4 derived materials, 51 sourced assets, coverage
  21/24, `Content/ECHO/Imported/` 154 MB / 210 files). Reviewed the
  files, ran the validators on the uncommitted tree (all green —
  graphics_detail 0 errors, assets_sourced PASSED, visual_design
  `[]`, intro passes, `echo_validate.py` PASSED), then committed
  them as `2128ed8` ("Graphics detail pass 2…", local only, not
  pushed). Tree clean after that commit. Nothing broken was swept
  in; no file from the graphics pass was modified by this tranche.
- **Sprint choice: (a) playable Rivers interludes** — the Death
  Squad / Rivers side, the perspective the game never plays.
  `rivers_beats.py` (28 beats, 28 triggers, 7 per chapter),
  `rivers_levels.py` (new `L_Rivers_Office` greybox, historic
  pattern: shell + triggers + notes + lights + GameMode),
  `rivers_runtime.py` (PIE Slate-tick director mirroring
  `anchors_runtime.py`). RV1 The Founder (ch. 8, S2, office), RV2
  The City (ch. 12, S3, office), RV3 The Ambush (ch. 15, S0,
  robbery-night map), RV4 The Letter (ch. 19, S5, lab). Unlocks:
  Josh chapter (`game_state.chapter_reached`, new helper) + field
  rig (ch. 13b). Returns hand back to the unlock chapter on its
  map. Memories, not edits: no ripple, no micro-ripple, no fixed
  point, no `gs.chapter` set — validator-enforced, including an
  explicit `isabella_death` absence check. RV3B.6 reports the shot,
  never stages it. 4 real dialogue choices (8 CHOICE_EFFECTS
  entries; RV2B.2 reads `rivers_order_given`), 3 puzzles (units
  link, signal pick, lab-steps order), 3 recordings as collectibles
  in-module. Office: 4 districts, 10 props, 3 mannequins, 4 lights
  (TerraceMoon directional).
- **Wiring (same pattern as the rescue beats):** `dialogue.py`
  (effects + `rivers_dialogue` validator param),
  `puzzles.py` (3 datasets + PUZZLES entries + solve checks),
  `patrols.py` (3 office patrols), `lighting.py` (10 BEAT_LIGHTS +
  TerraceMoon directional + validator params), `audio.py` (VO for
  the 4 dialogue beats + office footstep surface),
  `accessibility.py` (subtitles for the 4 dialogue beats + RV3B.6
  narration), `performance.py` (office budget row + rivers stage
  92/150), `main.py` / `echo_build_all.py` / `init_unreal.py`
  (`rivers` stage + director arming), `mock_run.py` (`rivers`
  target + `_rivers_checks`), `echo_validate.py` (`_rivers` +
  `_rivers_levels` + MAP_OFFICE in `_lights_from_source`),
  `deepen4_validate.py` (rivers args to its dialogue/lighting
  re-checks), `audit6.py` (rivers in ALL_BEATS / ALL_DIALOGUE,
  RV1–RV4 in NON_CHAPTER_MAP_CHAPTERS, rivers NOTE count check,
  MEASURED_MOCK rivers 92).
- **Bugs the validators caught (all fixed in-tranche):**
  (1) first `rivers_runtime.py` draft was console-only with the
  wrong session APIs (`GS.load()` at import, `session.choose`,
  2-arg `PZ.open_session`, a bogus `field_rig_unlocked` attribute)
  — rewrote it on the anchors tick-director pattern;
  (2) `chapter_reached` did not exist — added it to `game_state.py`;
  (3) `_lights_from_source` did not know MAP_OFFICE;
  (4) `validate_dialogue` CHOICE_EFFECTS lookup did not cover
  rivers beats; (5) `TerraceMoon` was not in DIRECTIONAL_LABELS;
  (6) `deepen4_validate` re-ran dialogue/lighting without rivers
  args; (7) accessibility narration check did not cover rivers
  beats; (8) subtitled/VO pins (92/88) were stale — updated to
  97/92 in the validator, the audit's doc-count claims, and the
  docs (`game-systems.md`, `qa-playtest.md`,
  `audio-menus-accessibility.md`, `historic-h6-h10-plan.md`,
  `editor_tools.py`).
- **Validators:** `echo_validate.py` PASSED (new `_rivers` +
  `_rivers_levels` sections); `intro_validate.py` PASSED (33 beats,
  39 triggers, 36 quests); `audit6.py` 18 findings (0 fix-needed,
  18 notes — same shape as §21); `deepen4_validate.py` PASSED
  (via echo_validate); `py_compile` clean; `mock_run.py trial1 /
  trials / anchors / historic / rivers / all / ripple` 0 failures
  (trial1 617, trials 425, anchors 312, historic 631, rivers 92,
  all 492, ripple 729 — all counts unchanged). Offline Rivers sim
  (`/tmp/rivers_sim.py`, not committed): 28 beats, 4 dialogue
  picks, 3 puzzles, 8 flags, 4 returns, no fixed point — OK.
- **Counts now:** 474 beats in the data (446 campaign + 28 rivers
  interludes; the audit's pinned 446 is the campaign total without
  the interludes); 97 subtitled (87 dialogue + 10 narration, JE.3
  both); 92 VO beats / 185 lines (87 dialogue + 5 barks,
  placeholders only). Playtime unchanged as an estimate (interludes
  are ~30–45 min total, inside the existing optional budget).
- **Docs:** new `Docs/rivers-plan.md`; Rivers section in
  `Docs/game-systems.md` (+ 446-line note that rivers sit outside
  the pinned count); RV-01–RV-05 cases in `Docs/qa-playtest.md`.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
  open. Miami High name, save-Ava/Isabella branching untouched.
  No 1939 Germany content. No VO recorded. Rivers flags other
  than `rivers_order_given` are produced but not yet read — the
  epilogue-lens read is a future decision, not built here.
- **Still needs the laptop:** push all local commits from his
  laptop (now 18: `485b675` … this commit); build the `rivers`
  stage in Unreal 5.8 + PIE playtests (`Docs/qa-playtest.md` —
  every case NOT RUN, including new RV-01–RV-05); Fab downloads +
  `MATERIAL_OVERRIDES`; MetaHuman / Echo car / weapon / spider /
  elevator / `BP_RiversCar` / `BP_GetawayCar` / `BP_Convoy` assets;
  MRQ presets for `LS_Intro_Funeral` / `LS_Josh_Elevator` /
  `LS_Miami_Finale`; UMG dialogue widget.

## §24 — Vertical slice: first ~30 minutes, playable path + 2 real gaps fixed (Nov 21; this tranche)

**Task:** Hunter said "continue" — build the vertical-slice sprint: a
documented, validator-checked first-30-minutes path he can play first
on his laptop (gala → robbery → funeral → lab → Trial 1 start).

**Tree found:** clean at `419b461` (18 local commits), as briefed.
No sibling tranches were running; nothing to reconcile.

**What I built (new):**
- `Content/Python/echo_kit/vertical_slice.py` — `SLICE_BEATS` (53,
  intro + Trial 1 in order, referenced never duplicated), 9 `SEGMENTS`
  with per-segment "what to judge" + "cut" notes, `CUT` list,
  `walk_slice()` (pure simulation: 12 dialogue picks via
  `dialogue.record_choice`, 6 puzzles solved from their datasets,
  S04 handoff, B11 snap-back + headache, B12a close — no disk writes),
  `validate_slice()` (7 checks), `main()` dry-run printer.
- `Docs/vertical-slice.md` — the plan: build command, play order,
  segment table, cut list, the two gaps, what the slice does NOT prove.
- `Docs/qa-playtest.md` — 12 new slice cases VS-01–VS-12, all NOT RUN.

**Gaps the slice found (both fixed in this tranche, both real):**
- GAP-1, `intro_runtime.py`: the intro director ENDED the whole intro
  at the end of the gala. `_complete()` skipped every beat whose map
  was not the current map, so after P05 it walked past all 26 home /
  funeral / killers / lab beats and printed INTRO COMPLETE. The slice
  could not be played past the gala without re-arming the director by
  hand on each map. Fix: `_complete()` now sets `STATE["waiting"]` to
  the next beat's map and returns; `_tick()` resumes on that map
  (`_start_beat`) and idles on any other map; `start()` resets the
  flag; `status()` reports "waiting for <map>". Verified by reading
  the code path — no editor run exists to play it on.
- GAP-2, `trial1_runtime.py`: B11's snap-back advanced S0 → S1 but
  never added the +25 headache the ripple contract (and QA case T1-11)
  promises. Fix: `_tick_shift` now calls
  `gs.add_headache(TR.RIPPLE_HEADACHE)` after `advance_timeline("S1")`,
  mirroring `timeline_runtime.begin_ripple()`.

**Wiring (edited):**
- `main.py` — new `slice` stage (expands to `intro_level` + `trial1`;
  gala already exists) + docstring entry.
- `editor_tools.py` — `STAGES` gains a `slice` entry; `checklist()`
  gains a "build slice" step.
- `echo_validate.py` — new `_slice()` section (calls
  `VS.validate_slice()` + count checks), wired into `main()`, PASSED
  string updated.
- `Kit/tools/mock_run.py` — new `_slice_checks()` (≥ 53 trigger
  volumes, ≥ 53 notes, exactly 5 PlayerStarts) + hook for target
  `slice`.

**Estimates corrected during the tranche:** the 9 segment estimates
first summed to 43 minutes, not ~30. Trimmed to 4/4/5/4/4/4/3/3/2 =
33 minutes brisk (first play with reading/exploring will be longer;
VS-10 times a real playthrough). The validator's 25–45 minute band
still holds.

**Validators (all run Nov 21, all green):**
- `python3 -m echo_kit.vertical_slice` — PASSED: 53 beats, 9 segments,
  walk P/S0 → ch. 7/S1, headache +25, 12 dialogue picks, 6 puzzles solved.
- `python3 Content/Python/echo_kit/echo_validate.py` — PASSED (full
  suite, incl. the new `_slice` section).
- `python3 Content/Python/echo_kit/intro_validate.py` — OK (33 beats,
  39 triggers).
- `python3 Kit/tools/mock_run.py slice` — 0 failures both runs: 905
  actors, 78 TriggerBox, 46 Notes, 5 PlayerStarts.
- `python3 Kit/tools/mock_run.py all` — 0 failures, 492 actors, gala
  checks ok (39 Echo parts, animated roots scale-1).

**Bugs the validators caught while building this tranche:**
- The slice walk first failed on Trial 1 beats having no `"map"` key
  (single-map chapter) — fixed with a `_beat_map()` helper.
- The walk first solved 3 puzzles, not 6: R03a / T02a / B08a only
  exist after `deepen.register()` — `walk_slice()` and
  `validate_slice()` now register first (idempotent).
- `mock_run.py slice` built intro only (288 actors): the `slice`
  expansion in `main.run()` came AFTER the `trial1` expansion, so
  `"trial1"` never expanded into its four sub-stages. Moved the slice
  expansion before it, and `validate_slice()` now asserts the source
  order so it cannot silently regress.
- The same mock run then failed on Notes (46 vs 53): not a bug — the
  7 gala beats live on `L_Prologue_Gala`, built by the `all` stage,
  so a slice build spawns 53 − 7 = 46 notes. `_slice_checks()` now
  computes that instead of assuming 53.

**Counts after this tranche:** 474 beats in data (unchanged — the
slice references beats, it adds none), 53 slice beats, 9 segments,
12 slice dialogue picks, 6 slice puzzles, 12 new QA cases (VS-01–VS-12).
No new maps, assets, or beats.

**Still needs the laptop:** push all local commits from his laptop
(now 19); `ECHO_STAGES=slice` build in Unreal 5.8 + PIE playthrough
of VS-01–VS-12 (every case NOT RUN); the cross-map wait (GAP-1) and
the B11 headache (GAP-2) are both fixed in data only — VS-02/VS-03/
VS-04 and VS-08 are the in-editor proof. Everything in "Still needs
the laptop" from §23 still stands.

## §25 — Vertical slice 2 (Josh arc first hour) + combat deepening, 2 more real gaps fixed (Nov 21; this tranche)

**Task:** Hunter said "continue" — next sprint: a second vertical
slice (Josh arc first hour, ch. 7–11) plus combat deepening (6+
encounters across ch. 8, 11, 15, 16), same pattern as slice 1.

**Tree found:** clean at `3bc2f50` (19 local commits), as briefed.
No sibling tranches were running; nothing to reconcile.

**What I built (new):**
- `Content/Python/echo_kit/vertical_slice_2.py` — `SLICE2_BEATS`
  (46, Josh ch. 7–11b in order, referenced never duplicated), 7
  `SEGMENTS` with per-segment "what to judge" + "cut" notes, `CUT`
  list, `walk_slice2()` (pure simulation from slice 1's end state:
  ch. 7 / S1 / headache 25 — 7 dialogue picks via
  `dialogue.record_choice`, 3 puzzles solved from their datasets
  including J11.1a from `deepen3`, two live ripples J07.5 S1 → S2
  and J11B.2 S2 → S2a via `state_diffs.apply_diff` + headache,
  J08.9 collapse +25, J11B.7 close into chapter 12 — no disk
  writes), `validate_slice2()` (9 checks, incl. GAP-3/GAP-4
  regression guards and a build-path check), `main()` dry-run
  printer.
- `Content/Python/echo_kit/combat_deep.py` — 8 encounters, all on
  Josh-arc beats: CE_ch8_breach_clear (J08.1, squad), CE_ch8_ambush_
  rivers (J08.7, rivers), CE_ch11_sewer_guard (J11.2, stealth),
  CE_ch11_girder_fire (J11B.6, stealth_to_firefight, josh),
  CE_ch15_tail_guard (J15.1, stealth), CE_ch15_hall_overwatch
  (J15.3, stealth), CE_ch16_stairwell_breach (J16.3, josh),
  CE_ch16_spider_nest (J16.1, spider, 8 s sweep). Each carries
  cover labels, a detection zone (stealth kinds), and an own-beat
  checkpoint; `tuned()` mirrors `systems_deep.tuned()` on the same
  `accessibility.DIFFICULTY` multipliers. `validate_combat_deep()`
  enforces: shooter matches the beat's own trigger where the beat
  is a combat beat, waves non-decreasing across difficulties,
  spider only with a sweep, stealth kinds need a detection zone,
  cover labels real on the map, and no encounter on J15.4 / J08.4
  (fixed points, never fights). The convoy beats (J10.2/J10.4/J10.6)
  deliberately have no encounter — they are `setpieces.ConvoyChase`,
  not Firefight.
- `Docs/vertical-slice-2.md` — the plan: build command, play order,
  segment table, cut list, the two gaps, the headache-cap note, what
  the slice does NOT prove.
- `Docs/combat-deep.md` — the encounter table, tuning, per-encounter
  notes, the validator rules, and the Blueprint / animation gaps
  (weapon Blueprint, NPC perception AI, spider mesh, cover geometry).
- `Docs/qa-playtest.md` — 20 new cases appended at the end of the
  file (so the line numbers audit6 pins — :18, :104, :113, :193 —
  do not move): VS2-01–VS2-12 (slice 2) and CE-01–CE-08 (combat
  deep). All NOT RUN.

**What I changed (existing files):**
- `Content/Python/echo_kit/josh_runtime.py` — GAP-3 + GAP-4 (below).
- `Content/Python/echo_kit/combat.py` — 3 new cover points on
  `L_Josh_Sewers` (Cover_Pipe / Cover_Junction / Cover_Grate, inside
  the Sewers bounds) for the rehearsal-guard encounter.
- `Content/Python/echo_kit/main.py` — `ECHO_STAGES=slice2` expands
  to `josh_level` (all 5 Josh maps; the slice plays on 2), plus the
  docstring entry.
- `Content/Python/echo_kit/editor_tools.py` — `STAGES` gains a
  `slice2` entry; checklist gains a "build slice2" step (now 20
  steps — the validator's pinned count was updated 19 → 20).
- `Kit/tools/mock_run.py` — `slice2` dispatch + `_slice2_checks()`
  (46 beats, >= 46 trigger volumes, >= 46 notes, 5 PlayerStarts).
- `Content/Python/echo_kit/echo_validate.py` — `_slice2()` and
  `_combat_deep()` sections, wired into `main()` and the PASSED line.

**Gaps this slice found (fixed in this tranche):**
- **GAP-3 — the Josh director stalled after every chapter.**
  `_advance_chapter()` set `STATE["chapter"]` to the next chapter
  and `STATE["beat"]` to `None`, but never updated `gs.chapter` —
  so the save still said the OLD chapter, and on the next map load
  `_reset()` re-activated the old chapter, found all its beats done,
  and advanced into the same stall. Nothing ever activated the next
  chapter, so the director sat idle after the last beat of every
  chapter (same-map 7 → 8 as well as cross-map 10 → 11 and
  11 → 11b) until the player typed `D.start_chapter()` in the
  console. Fixed: `_advance_chapter()` now calls
  `gs.set_chapter(nxt)` and returns `_activate_chapter(w, nxt)`.
  The "load that map" message is kept for cross-map moves only.
  Regression-guarded in `validate_slice2()` step 8 (source check)
  and by QA cases VS2-02/VS2-03/VS2-04.
- **GAP-4 — J08.9 never added the headache.** The beat's mechanic
  says "headache +25, you collapse (3 s)", but a plain "hold" beat
  adds no headache in the director — only "sight" holds do. The
  collapse was free. Fixed: `_complete()` now calls
  `gs.add_headache(TR.RIPPLE_HEADACHE)` for J08.9.
  Regression-guarded in `validate_slice2()` step 8 and by QA case
  VS2-07.

**Walk result:** 46 beats, 7 dialogue picks (J08.5=say_nothing,
J09.1=dylan_birthday, J09.1a=side_dylan, J09.3=she_remembers,
J10.3a=the_car, J10.8=the_truth, J11.3=protest_now — both J11.3
options funnel to chapter 12, Dylan redirects the protest pick),
3 puzzles solved (J09.2, J11.1, J11.1a), ripples S1 → S2 then
S2 → S2a, end state chapter 12 / S2a / headache 100 (the meter
caps: 25 start + 20 sight holds + 25 + 25 ripples + 25 collapse =
120, clamped to 100), flags `intro_complete` + `trial1_complete`
kept, plus `sided_dylan_ch9` and `distraction_protest_now`.

**Headache-cap note:** nothing in the code reacts to headache 100
(the meter only clamps), so reaching the cap by J11B.7 has no
gameplay consequence today. If Hunter wants hitting 100 to mean
something (blackout, forced rest, a new sight), that is his design
call — recorded in `Docs/vertical-slice-2.md` and QA case VS2-11,
not built here.

**Validators (all green after this tranche):**
- `python3 -m echo_kit.vertical_slice_2` — PASSED (46 beats, 7
  segments, walk ch. 7/S1 → ch. 12/S2a, headache 100 capped).
- `python3 -m echo_kit.combat_deep` — PASSED (8 encounters, waves
  non-decreasing, checkpoints own-beat, no forbidden beats).
- `echo_validate.py` — PASSED (new `_slice2` + `_combat_deep`
  sections; one fix during the run: the checklist count pin 19 →
  20 after adding the "build slice2" step).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py slice2` — 0 failures (536 actors, 120 trigger
  volumes, 89 notes, 5 PlayerStarts).
- `mock_run.py slice` — 0 failures (905 actors, 53 beats).
- `mock_run.py all josh` — 0 failures.
- `audit6.py` — exit 0, only pre-existing NOTEs (the Sprints 4–5
  doc-counts note predates this tranche).

**Counts after this tranche:** 474 beats in data (unchanged — the
slice references beats, it adds none; the 8 encounters reference
existing beats), 46 slice-2 beats, 7 segments, 8 new combat
encounters (18 total: 10 systems-deep + 8 combat-deep), 20 new QA
cases (VS2-01–VS2-12, CE-01–CE-08). No new maps, assets, or beats.
Sewers cover points added to `combat.COVER_POINTS` (3).

**Still needs the laptop:** push all local commits from his laptop
(now 20); `ECHO_STAGES=slice2` build in Unreal 5.8 + PIE
playthrough of VS2-01–VS2-12 and CE-01–CE-08 (every case NOT RUN);
the GAP-3 chapter flow and GAP-4 headache are fixed in data only —
VS2-02/VS2-03/VS2-04 and VS2-07 are the in-editor proof. Weapon
Blueprint + firing animation, NPC perception AI, spider mesh +
laser, and cover geometry for the 8 encounters (see
`Docs/combat-deep.md`). Everything in "Still needs the laptop"
from §24 still stands.

## §26 — Vertical slice 3 (Miami 1989 finale + epilogue walk) + side deepening, 1 more real gap fixed (Nov 21; this tranche)

**Task:** Hunter said "next sprint" — build a third vertical slice
(the Miami 1989 finale + epilogue walk, ch. 18–19 + E) plus side
content (side labs + FAR missions deepened), same pattern as slices
1–2.

**Tree found:** clean at `310113e` (20 local commits), as briefed.
No sibling tranches running; nothing to reconcile.

**What I built (new):**
- `Content/Python/echo_kit/vertical_slice_3.py` — `SLICE3_BEATS`
  (24, Josh ch. 17–19 + E plus the epilogue walk JE.4–JE.9,
  referenced never duplicated), 5 `SEGMENTS` with per-segment "what
  to judge" + "cut" notes, `CUT` list, `walk_slice3()` (pure
  simulation from a cold chapter-select start: ch. 17 / S4 / headache
  0 — 8 dialogue picks via `dialogue.record_choice`, J17.3 puzzle
  solved from its dataset, J17.4 ripple S4 → S5 +25 headache,
  J19.4 close with no ripple, JE.1–JE.3 on the gala, JE.4–JE.9
  through `EpilogueWalk`, ending via `epilogue.ending_for` — no disk
  writes), `validate_slice3()` (9 checks, incl. the Q1 guard and the
  GAP-5 regression guard), `main()` dry-run printer.
- `Content/Python/echo_kit/epilogue_runtime.py` — the GAP-5 fix (below):
  PIE Slate-tick director on `L_Josh_Riverside` driving
  `EpilogueWalk` in order (objective beats on trigger entry, JE.8
  via `D.choose()`), with `D.start()` / `stop()` / `status()` /
  `choose()` / `skip()` and an offline `validate_epilogue_runtime()`
  (runs in-editor only — the module imports `unreal`, like every
  other director; the offline guard is the source check in
  `validate_slice3()` step 7).
- `Docs/vertical-slice-3.md` — the plan: build command, play order,
  segment table, cut list, the cold-save note, the gap, what the
  slice does NOT prove.
- `Docs/side-deep-plan.md` — the three deepened quests, beat by beat.
- `Docs/qa-playtest.md` — 15 new cases appended at the end of the
  file (so the line numbers audit6 pins do not move): VS3-01–VS3-12
  (slice 3) and SC-01–SC-03 (side deepening). All NOT RUN.

**Side deepening — 9 new beats (95 quest beats total):**
- `quest_beats.py`: Q_LAB_HARBOR 3 → 6 (B4 pier-watch stealth hold
  5 s, B5 dockworker dialogue pay/warn, B6 walk out), Q_LAB_CAMPUS
  3 → 6 (B4 spider-sweep stealth hold 5 s, B5 archivist dialogue
  ask/plead, B6 walk out), Q_FAR_CONVOY 3 → 6 (B4 road-watch hold
  10 s, B5 manifest collectible, B6 report walk). 9 new triggers, 2
  new DIALOGUE entries (tone-only by design, like Q_LAB_GHOST.B5 —
  no choice effects, validator-enforced), 3 new HUB_CONSEQUENCES
  (7 total). The convoy deepening is branch-safe: B4–B6 name no
  branch flag and read none, so the chain plays the same after
  either B2 branch (ambush or sabotage). Both labs stay flagged
  `"invented": True` — inventions, NOT Hunter-approved targets.

**What I changed (existing files):**
- `Content/Python/echo_kit/main.py` — `ECHO_STAGES=slice3` expands
  to `josh_level` (all 5 Josh maps; the slice plays on 3 + the gala,
  which already exists), plus the docstring entry.
- `Content/Python/echo_kit/editor_tools.py` — `STAGES` gains a
  `slice3` entry; checklist gains a "build slice3" step (now 21
  steps — the validator's pinned count was updated 20 → 21); hub
  count 444 → 472; VO covers 92 → 94 beats.
- `Content/Python/echo_build_all.py` — imports `epilogue`,
  `epilogue_runtime`, `vertical_slice_3` (runtime excluded from
  reload, like the other directors).
- `Content/Python/init_unreal.py` — arms the epilogue director (env
  `ECHO_EPILOGUE_DIRECTOR=0` to disable).
- `Kit/tools/mock_run.py` — `slice3` dispatch + `_slice3_checks()`
  (24 beats, ≥ 24 trigger volumes, ≥ 24 notes, 5 PlayerStarts).
- `Content/Python/echo_kit/echo_validate.py` — `_slice3()` and
  `_side_deep()` sections, wired into `main()` and the PASSED line;
  pins updated: quest beats 86 → 95, deepened-6 list +3 quests,
  subtitled 97 → 99, hub stage (444, 500) → (472, 500), checklist
  20 → 21.
- `Content/Python/echo_kit/performance.py` — hub stage 444 → 472
  (budget stays 500 — 472/500 leaves headroom); note updated with
  the +28 breakdown (9 triggers + 9 notes + 9 checkpoints +
  1 collectible).
- `Content/Python/echo_kit/audit6.py` — campaign total 446 → 455
  (hub quests 86 → 95), MEASURED_MOCK hub 444 → 472, all doc-count
  claims re-pinned (99 subtitled / 94 VO, 89 dialogue beats,
  449 pre-epilogue).
- `Docs/game-systems.md` — counts re-pinned in place (483 beats in
  the data, 455 campaign + 28 rivers; 99 subtitled / 94 VO /
  189 lines; hub 472) + new §25–26 section (slice 2 + combat deep,
  which had no game-systems section yet, and slice 3 + side deep).
- `Docs/historic-h6-h10-plan.md` — totals block re-pinned (455 /
  95 / 99 / 94 / 189; hub mock 472).
- `Docs/audio-menus-accessibility.md` — subtitles 97 → 99, dialogue
  87 → 89.
- `Docs/qa-playtest.md` — counts line 455 / hub quests 95,
  subtitles line 99 / 94 VO.

**Gaps this slice found (fixed in this tranche):**
- **GAP-5 — the epilogue walk JE.4–JE.9 had no in-editor driver.**
  The Josh director ends after JE.3 ("THE END. The campaign is
  complete — the epilogue is yours.") and nothing ever started the
  walk, so the last segment of the game could not be played
  in-editor at all — `EpilogueWalk` existed only as a pure class in
  `epilogue.py`. Fixed: `epilogue_runtime.py` (above). It refuses to
  start the walk unless the save is at chapter E with JE.3 complete
  and says so plainly. Regression-guarded in `validate_slice3()`
  step 7 (source check) and by QA case VS3-10.
- **No other gap found:** the J17.4 ripple already adds its +25
  headache through `timeline_runtime.begin_ripple()` (checked, not
  assumed — the GAP-2 class of bug does not recur in the Josh
  director's shift beats), and J19.4 correctly carries no ripple.

**Walk result:** 24 beats, 8 dialogue picks (J17.1=the_bodega,
J17.1a=the_cough, J18.2a=listen, J19.2=talk_to_him, J19.3a=laugh,
JE.2=the_speech, JE.3=i_could_tell, JE.8=say_hello), 1 puzzle solved
(J17.3, pick '1992'), ripple S4 → S5, end state chapter E / S5 /
headache 25, ending The Quiet Return (cold save: 0 saved, 0 library
lines). Seeded walk (all ten historic saves + squad_knows_josh +
saved_child_1978 + caravan + convoy): saved 10, library lines 10,
primary lens The Known Face, earned known_face / remembered /
family / caravan / convoy.

**Validators (all green after this tranche):**
- `python3 -m echo_kit.vertical_slice_3` — PASSED (24 beats, 5
  segments, walk ch. 17/S4 → ch. E/S5, headache 25, ending The
  Quiet Return cold; seeded walk The Known Face).
- `python3 -m echo_kit.vertical_slice_2` — PASSED (46 beats).
- `python3 -m echo_kit.vertical_slice` — PASSED (53 beats).
- `echo_validate.py` — PASSED (new `_slice3` + `_side_deep`
  sections).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `audit6.py` — exit 0, 0 FIX, 18 notes (same shape as before).
- `deepen4_validate.py` — PASSED. `epilogue_validate.py` — PASSED
  (via `python3 -m`, which is how it must be run — as a script it
  fails on a relative import, pre-existing, not this tranche).
- `mock_run.py` — 0 failures on every target: all, slice, slice2,
  slice3 (536 actors, 120 trigger volumes, 89 notes, 5 PlayerStarts),
  hub 472, josh 536, trial1 617, trials 425, anchors 312, historic
  631, rivers 92, design 111.

**Counts after this tranche:** 455 campaign beats (483 in the data
with the 28 Rivers interludes), 95 quest beats / 142 quest triggers,
36 quests, 99 subtitled, 94 VO beats / 189 lines, 24 slice-3 beats,
5 segments, 9 new side beats, 15 new QA cases (VS3-01–VS3-12,
SC-01–SC-03). No new maps, assets, or chapters.

**Still needs the laptop:** push all local commits from his laptop
(now 21); `ECHO_STAGES=slice3` build in Unreal 5.8 + PIE
playthrough of VS3-01–VS3-12 and SC-01–SC-03 (every case NOT RUN);
the GAP-5 epilogue driver is fixed in data only — VS3-10 is the
in-editor proof (walk starts itself after JE.3, JE.8 face variant
matches the save). Q_LAB_COURIER / Q_LAB_MEDIC / Q_FAR_POSTERS are
still 3-beat chains — the next deepening pass, if Hunter wants one,
takes those three. Everything in "Still needs the laptop" from §25
still stands.

## §27 — Side deepening 2 + full-campaign walk, 2 more findings (Nov 21; this tranche)

Deepened the last three 3-beat hub quests to 6 beats each, same
pattern as §26: Q_LAB_COURIER (second-courier hold, doorman
dialogue, route burned), Q_LAB_MEDIC (ward hold, nurse dialogue,
records read), Q_FAR_POSTERS (plaza-poster hold, printer's-boy
dialogue, bodega-wall check). Each close (B6) carries a hub
consequence (`HUB_CONSEQUENCES` now 10 total). All three new
dialogues are tone-only by design, like Q_LAB_GHOST.B5 — no choice
effects. No 3-beat hub quest chain remains. Plan doc:
`Docs/side-deep-2-plan.md`; QA cases SC-04–SC-06, all NOT RUN.

New `campaign_walk.py` (`Docs/campaign-walk.md`): the whole story
P → E on one fresh save — 152 beats (slice 1's 53 + slice 2's 46
+ the middle leg's 29 + slice 3's 24), 25 chapters, 11 maps, 33
dialogue picks, 10 puzzles, 5 live ripples (S0→S1, S1→S2, S2→S2a,
S3→S3a, S4→S5), ending at chapter E / S5 / headache 100 (capped).
The middle leg (ch. 12–16) is the part no slice covered: FAR
recruitment, the knife, the field rig (J13B.2 sets `field_rig`),
the live ripple at J13C.2 (S3→S3a, +25 headache), the sewer run,
the campus fight. `walk_slice3()` gained an `allow_chained`
parameter so the campaign walk can chain in at ch. 17 / S4 /
headache 100 without tripping the cold-start headache-0 assert;
the cold walk contract is unchanged. QA cases CW-01–CW-12, all
NOT RUN.

Two findings from the walk. GAP-6 is a design note, not a code
fix: on the direct path the S2a→S3 and S3a→S4 transitions are
silent entry moves — chapter activation moves the world to the
chapter's entry state with no ripple wave and no headache, so the
player never experiences those two transitions. The Trials
detours T5/T7 DO play them as ripples; whether the direct path
should stage them is Hunter's call. GAP-7, fixed here in
`josh_runtime.py`: the Josh director's shift branch called
`begin_ripple()` (+25 headache) even when the live state was
already the ripple's target, so a T6-detour player would pay +25
again at J13C.2 for a transition that already happened. The
branch now skips the ripple when `_from == _to`; the beat still
completes and the player still teleports. Also fixed in this
tranche: the campaign walk's chapter count is 25, not 24 (the
module's own print and the plan doc said 24 — miscounted; the
validator checks the list, so it never failed).

One more fact the walk surfaced: a main-path-only run earns The
Erased, not The Quiet Return — the five live ripples erase the
side quests the player never did (`erased_log` >= 5), so the
erased lens outranks the quiet return in `ending_for`. A cold
chapter-select slice-3 run earns only The Quiet Return, because
it plays no ripples and erases nothing. That is the system
working as designed, not a walk bug — but it means the default
ending for a player who skips every side quest is the Erased
one, which Hunter should know before he judges the ending.

Validator wiring: `echo_validate.py` gained `_side_deep2()` and
`_campaign()` sections (the campaign section runs
`campaign_walk.validate_campaign()` plus pins: 152 beats, 29
middle-leg beats, 25 chapters, 11 maps). Pins re-pinned in place:
quest beats 95 → 104, subtitled 99 → 102, VO 94 → 97 beats /
189 → 195 lines, dialogue beats 89 → 92, hub mock 472 → 499,
hub budget 500 → 550 (raised on the established precedent —
499/500 left no headroom for the next sprint), hub mock notes
104 (was 95). `Docs/game-systems.md` gained a §27 section;
`Docs/historic-h6-h10-plan.md` totals block re-pinned;
`Docs/side-deep-plan.md` gained a pointer to the new plan doc.

Validation this tranche (all after the changes):
- `python3 -m py_compile Content/Python/echo_kit/*.py` — OK.
- `python3 -m echo_kit.campaign_walk` — PASSED (152 beats, 25
  chapters, P/S0 → ch. E/S5, headache 100, ending The Erased).
- `python3 -m echo_kit.vertical_slice_3` — PASSED (24 beats,
  cold, Quiet Return). `vertical_slice_2` — PASSED (46 beats).
  `vertical_slice` — PASSED (53 beats).
- `echo_validate.py` — PASSED (new `_side_deep2` + `_campaign`
  sections).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `audit6.py` — exit 0, 0 FIX, 18 notes (same shape as before).
- `mock_run.py` — 0 failures on every target: all, slice,
  slice2, slice3, hub 499, josh 536, intro 288, trials 425,
  anchors 312, historic 631, design 111, trial1 617, rivers 92.

**Counts after this tranche:** 464 campaign beats (492 in the data
with the 28 Rivers interludes), 104 quest beats / 151 quest
triggers, 36 quests, 102 subtitled, 97 VO beats / 195 lines, 152
campaign-walk beats, 18 new QA cases (CW-01–CW-12, SC-04–SC-06).
No new maps, assets, or chapters.

**Still needs the laptop:** push all local commits from his laptop
(now 22); `ECHO_STAGES=slice` / `slice2` / `slice3` builds in
Unreal 5.8 + PIE playthroughs of VS-01–VS-12, VS2-01–VS2-12,
CE-01–CE-08, VS3-01–VS3-12, SC-01–SC-06 and the new CW-01–CW-12
(every case NOT RUN); the GAP-7 fix and the GAP-6 note are data
only — CW-09 is the in-editor proof that the S3→S3a ripple fires
exactly once on the direct path. GAP-6 (whether to stage the
S2a→S3 / S3a→S4 transitions on the direct path) and the
Erased-as-default-ending fact are Hunter's calls. Everything in
"Still needs the laptop" from §26 still stands.

## §28 — Design / realism pass 3 (Nov 21; this tranche)

Hunter: "keep improving the design and make it more realistic."
No beats, chapters, or decisions changed. T1_LOOK stays "night",
Q1–Q10 open, no 1939 Germany content. Plan doc:
`Docs/design-realism.md`.

**Sourced (Poly Haven CC0, md5/sha256-verified, `/tmp/download_graphics3.py`):**
13 new textures (39 files), 2 HDRIs (`dikhololo_night`,
`preller_drive`), 2 FBX models (`Barrel_01` oxide_grey variant,
`SchoolDesk_01`) — 55 files, ~33 MB. `Content/ECHO/Imported/`
is now ~187 MB, 269 files (174 texture + 68 model + 6 HDRI +
16 derived + 4 audio + MANIFEST). This time the Poly Haven API
was up, so slugs came from the real asset list; the first run
failed on the model `/files` API structure (map keys are variant
keys for Barrel_01, map-type keys for SchoolDesk_01) — fixed, and
a fix-up script (`/tmp/fix_models3.py`) swapped Barrel_01 from
the alphabetically-first 'explosive' hazard variant to oxide_grey
and fetched SchoolDesk_01's textures.

**Derived glass (`Derived/_generate.py`, +2 functions):**
`dark_glass` (MI_CarGlass_Dark) and `frosted_glass`
(MI_Glass_Frosted), made from scratch like chrome/gold. Base
catalogue coverage is now **23/24** — the only key left is
`MI_Ripple_Paper`, a torn-paper edge effect, not a surface.
`assets_sourced.coverage()` now counts the base-catalogue
intersection honestly (it used to return the raw sourced-key
count, 51, against 24).

**New module `graphics_detail3.py`:** 13-key extended catalogue
(base colours are measured avg RGB of the 1k diffs), 2 derived
glass records, 2 HDRIs (3 still to pull), lighting rigs for the
10 historic maps + the Rivers office (the two map groups pass 2
never covered), time-of-day rigs (dawn/day/dusk/night) for the
hub / Riverside / Miami, 3 more volumetric specs, establishing
shots for all 10 historic maps, 44 dressing items across 18 maps
(including the historic maps and the office, which had no dressing
before), model placements for the 2 new models.
`validate_graphics_detail3()` passes (0 errors).

**Honest stand-ins:** `blue_floor_tiles_01` averages beige
(#958B71) — blue pattern on cream, not a blue floor;
`grass_ground` averages dry brown (#6D603D) — neglected lawn,
not lush green; `painted_brick` averages blue-grey (#779EAA).

**Wiring:** `assets_sourced.py` now 66 keys / 11 models / 6 HDRIs
(`validate_sourced_assets()` 0 errors); `settings.py`
`SOURCED_TEXTURES` 66 keys; `visual_design.py` "sourced" records
added for the two glass keys (23/24 now carry one);
`performance.py` LOD guidance for Barrel_01 (2) + SchoolDesk_01
(3); `echo_validate.py` gained `_graphics_detail()` and
`_graphics_detail3()` sections — pass 2's validator was never
wired in, this pass wires both and pins 23/24, 66, 11, 6.

**Bugs found by the validator while wiring this in (all fixed):**
the HDRI state check rejected `A1100` — anchor eras are not
timeline states (same as pass 2's A2008), so the check now accepts
the palette-era set; `GravelDriveway` sat outside the KillersHouse
bounds (y 1500 > 1000) — moved in-bounds; the performance LOD
table had no rows for the 2 new models.

**Validation (all after the changes):**
- `python3 -m py_compile Content/Python/echo_kit/*.py` — OK.
- `python3 -m echo_kit.graphics_detail3` — 0 errors.
- `python3 -m echo_kit.assets_sourced` — PASSED, 23/24.
- `echo_validate.py` — PASSED (new graphics sections).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `audit6.py` — exit 0, 0 FIX, 18 notes (same shape as before).
- `mock_run.py` — 0 failures on every target: all, slice,
  slice2, slice3, hub 499, josh 536, intro 288, trials 425,
  anchors 312, historic 631, rivers 92, design 111, trial1 617.

**Counts after this tranche:** 464 campaign beats (492 in the data
with the 28 Rivers interludes) — unchanged, no beats added;
66 sourced asset keys / 11 models / 6 HDRIs; base catalogue
23/24; 44 new dressing items; 11 new lighting rigs; 10
establishing shots; 3 time-of-day rig sets.

**Still needs the laptop:** push all local commits from his laptop
(now 23); import per `Docs/ASSETS-SOURCED.md` §4 (sRGB off on
rough/normal, DirectX normals, "Flip Green Channel" off); create
the 66 Material Instances and uncomment `settings.py`
`MATERIAL_OVERRIDES`; apply the pass-3 dressing + lighting rigs +
HDRI sky lights; bake lighting; first real screenshot. Everything
in "Still needs the laptop" from §27 still stands.

## §29 — Detail / graphics pass 4: stand-in fixes, HDRI list closed, dressing + ambient (Nov 21; this tranche)

Hunter: "next detail and graphics improve." Same night as pass 3.
This pass fixes the three stand-ins pass 3 measured honestly instead
of re-documenting them, closes the HDRI to-pull list, and dresses
the thinnest maps.

**Downloads (Poly Haven CC0, md5-checked, no login):** 61 files,
35.3 MB, via `/tmp/download_graphics4.py` — 3 textures
(`leafy_grass`, `blue_plaster_wall`, `painted_worn_brick`), 3 HDRIs
(`st_peters_square_night`, `zwinger_night`,
`cobblestone_parish_road` — the last 3 on the to-pull list), 4 models
(`potted_plant_01`, `wooden_bookshelf_worn`,
`vintage_radio_transceiver`, `wall_clock`). Poly Haven API was down
(HTTP 522) again; slugs found by web search and HEAD-probed.
Plus 1 derived texture (`blue_ceramic_tile`, diff + rough) from
`Derived/_generate.py`. Pass 4 added 63 files total.
`Content/ECHO/Imported/` now **~223 MB, 332 files** (183 texture +
117 model + 9 HDRI + 18 derived incl. `_generate.py` + 3 audio +
2 manifests).

**Stand-in fixes (measured, not just re-documented):**
- `MI_Tile_Blue` averages beige (#958B71) → the blue floor is now
  derived `MI_Tile_Blue_Ceramic`, avg **#4977A0**, tile centre
  (56,99,154). No Poly Haven floor tile is actually blue
  (floor_tiles_02/04/06/08/09 probed, all beige/brown stone), so
  it is derived from scratch like chrome/glass. Old key retuned to
  pattern accent only.
- `MI_Grass` averages dry brown (#6D603D) → the lush lawn is now
  real CC0 `MI_Grass_Lush` (`leafy_grass`, avg #978359, visually
  verified greener). Old key retuned to dry / neglected ground only.
- `MI_Brick_Painted` averages blue-grey (#779EAA) → split into real
  CC0 `MI_Plaster_Blue` (`blue_plaster_wall`, avg **#7296AA** — an
  earlier #F4F4F4 reading was a wrong file pick) and
  `MI_Brick_Painted_Cream` (`painted_worn_brick`, avg #AA9D77).
  Old key retuned to blue-grey painted wall only.
- The retunes are enforced: `graphics_detail4.RETUNED_USES` +
  `validate_graphics_detail4()` fails if any old key appears in a
  pass-4 dressing item.

**New module `graphics_detail4.py`:** 3-key extended catalogue +
derived blue tile, `RETUNED_USES`, 3 HDRIs (`HDRI_TO_PULL_4` empty
— list closed), 6 lighting-polish entries (map-keyed lux values,
not invented colour temperatures), **30 dressing items** across 10
maps (gala 4, home 4, lab 3, hub 6, sewers 3, Miami 4, Riverside 2,
office 2, FAR 1, campus 1), **13 model placements** (plant 4,
bookshelf 3, radio 2, clock 4). `validate_graphics_detail4()` —
0 errors on first run.

**Ambient (`collectibles.py`):** 4 Echoes (`echo_deli_receipt` S1,
`echo_dance_ticket` S5, `echo_radio_dial` S3, `echo_blue_tile` S5),
2 Josh field-note journals (`detail4_journal_1` unlock ch. 7,
`detail4_journal_2` unlock ch. 18), 8 walk-and-talks
(`d4_deli_sign`, `d4_payphone`, `d4_far_poster`, `d4_sewer_arrow`,
`d4_radio_far`, `d4_dance_poster`, `d4_library_books`,
`d4_park_regrowth`). Journal totals now **37 Echoes / 10 Ledger /
26 journals / 38 conversations** (was 33 / 10 / 24 / 30).

**Wiring:** `assets_sourced.py` 70 assets / 15 models / 9 HDRIs
(coverage still 23/24 — only `MI_Ripple_Paper` left, a torn-paper
edge effect); `settings.py` `SOURCED_TEXTURES` 66 → 70;
`performance.py` `MODEL_LOD` rows for the 4 new models;
`menus.py` journal viewer + `audit6.py` include the DETAIL4 lists;
`echo_validate.py` new `_graphics_detail4()` section + `_collectibles`
pins (conversations 30 → 38, S1 list gains `d4_deli_sign`, detail4
Echo/journal behaviour). `Docs/design-realism-4.md` (new),
`Docs/ASSETS-SOURCED.md` updated (pass-4 tables, counts, wiring §5),
D4 QA cases appended to `Docs/qa-playtest.md` (D4-01–D4-10, NOT RUN),
`Docs/game-systems.md` journal totals noted as then-vs-now.

**Wiring repair (worth remembering):** two registry inserts into
`assets_sourced.py` landed after their dicts' closing braces
(the anchor line's `}}` closed both the last entry and the dict),
which broke the file with IndentationError, then a trailing comma
after the HDRI dict close made `SOURCED_HDRIS` a 1-tuple. Fixed by
moving both blocks inside their dicts and removing the stray comma;
file now parses and `validate_sourced_assets()` passes with 0 errors.
Lesson: when inserting into a pprint dict, anchor on the entry's
single closing brace, not on a line that also closes the dict.

**Validators after this pass:** `py_compile` OK;
`echo_validate.py` **PASSED**; `intro_validate.py` OK (33 beats, 39
triggers, 36 quests, 10 timeline states); `Kit/tools/mock_run.py`
all targets (all, intro, hub, josh, trials, anchors, trial1,
historic, design, slice, slice2, slice3, ripple) — **25 runs,
0 failures**; `audit6.py` — **18 findings, 0 FIX, 18 notes** (the
one FIX it flagged mid-pass was a stale journal-totals line in
`Docs/game-systems.md`, fixed in this pass).

**Counts after this tranche:** 464 campaign beats (492 in the data
with the 28 Rivers interludes) — unchanged, no beats added;
70 sourced asset keys / 15 models / 9 HDRIs; base catalogue
23/24; 30 new dressing items; 6 lighting-polish entries; 8 new
walk-and-talks; 6 new collectibles.

**Still needs the laptop:** push all local commits from his laptop
(now 24 after this commit); import per `Docs/ASSETS-SOURCED.md` §4
(sRGB off on rough/normal, DirectX normals, "Flip Green Channel"
off); create the 70 Material Instances and uncomment `settings.py`
`MATERIAL_OVERRIDES`; apply the pass-4 dressing + lighting rigs +
HDRI sky lights; bake lighting; first real screenshot. Whether the
blue tile reads blue under the gala chandeliers, whether the grass
reads lush under the Riverside sun, and whether the deli sign
backlight works at night are all laptop questions. Everything in
"Still needs the laptop" from §28 still stands.

## §30 — Unreal-ready pack + Trials 2–7 deepening (Nov 21; this tranche)

Hunter (Nov 21, 02:26 ET): "not yet your job is to do everything to
get it to make it easy as possible to make the game in unreal so keep
building and coding" — no Grok handoff yet. This tranche does both
halves: the pack that makes the laptop work a list instead of a hunt,
then more game.

**Unreal-ready pack**

- `Docs/UNREAL-BUILD-GUIDE.md` — single step-by-step laptop guide:
  clone/pull, open in UE 5.8, import the 70 assets per
  ASSETS-SOURCED §4, create the 70 Material Instances + uncomment
  MATERIAL_OVERRIDES, build each slice stage (slice/slice2/slice3),
  bake lighting, PIE playthrough checklists, and what to do when
  each validator / QA case fails. States the honest position up
  front: nothing has run in Unreal, every QA case is NOT RUN.
- `Content/Python/echo_kit/unreal_ready.py` — editor automation:
  `UR.report()` (assets, coverage, MI progress, per-stage beats/maps),
  `UR.missing_material_instances()` (exact MI paths to create),
  `UR.stage_readiness(stage)`, `UR.write_checklist(path)`.
  Pure Unreal Python via the `unreal` module, guarded so importing
  offline does not crash (offline it prints the plan; in the editor
  it prints the measured state). `validate_unreal_ready()` is
  enforced by a new `_unreal_ready` section in `echo_validate.py`.
- `Docs/GROK-HANDOFF.md` — the exact handoff for a local Grok/Claude
  agent later: what the repo is, what is done, what is NOT done, task
  order (slice 1 first), decisions only Hunter can make (Q1–Q10,
  T1_LOOK night, Trials 2–7 targets unapproved, Miami High name,
  1939 Germany, GAP-6, Erased default ending), hard rules (no child
  killing playable, fictional brands only, original HUD only), files
  to read first. Marked NOT YET IN EFFECT — Hunter has not said go.
- `editor_tools.py`: new `unreal_ready()` function + a 22nd checklist
  step ("unreal ready"); `echo_validate.py` pins the checklist at 22.

**Gap found by the pack:** only 51 of the 70 sourced keys had a
commented override line in `settings.py` SOURCED_MATERIAL_OVERRIDES
— the doc claim that the list covered all 70 was wrong. The 19
missing lines (pass 3/4 keys) were added in this commit, and
`validate_unreal_ready()` now enforces override-lines ==
sourced-keys (70/70), so the list cannot silently go incomplete
again. (The regex in `commented_override_keys()` first had a stray
space after the quote and matched 0 keys — fixed, now matches 70.)

**Trials 2–7 deepening (+3 beats each, 74 → 92)**

- 18 new beats, 18 triggers, 6 new DIALOGUE entries, 12 new choice
  flags: one real choice per trial (T2B.10b, T3B.7b, T4B.4a, T5B.5a,
  T6B.4b, T7B.5a) in `dialogue.CHOICE_EFFECTS`, each read by a
  post-ripple consequence beat (T2B.12b, T3B.12b, T4B.7a, T5B.7a,
  T6B.7a, T7B.7a). The choice changes what the present remembers,
  never the trial's outcome — the snap-back still happens. Full
  table in `Docs/trials-deep-plan.md`.
- 18 new BEAT_LIGHTS entries, all reusing lights already on the
  trial's map (no new light actors). No new maps. No trial touches
  a fixed point; no real-person target.
- Subtitles/VO move with the dialogue tables: subtitled 102 → 108,
  VO beats 97 → 103, VO lines 195 → 207, dialogue beats 92 → 98.

**Pins updated (validators were failing until these moved):**
`echo_validate.py` (trials 92, subtitled 108, checklist 22);
`mock_run.py` (trials condition was still `!= 74` while the message
already said 92 — fixed the condition, not the message);
`deepen3_validate.py` (expected beat lists, chapter counts
17/17/10/10/10/10 → 20/20/13/13/13/13, end beats T2B.12b/T3B.12b,
mock text 81/74 → 99/92); `performance.py` (STAGE_ACTORS trials
425 → 479 — measured, not 461: the mock spawns +18 notes, +18
trigger boxes, +18 target points); `audit6.py` (campaign total
464 → 482, MEASURED_MOCK trials 425 → 479, all doc-count claims);
`settings.py` (19 override lines); docs counts in game-systems.md,
qa-playtest.md, audio-menus-accessibility.md,
historic-h6-h10-plan.md (triggers 567 → 594).
`deepen3_validate.py`'s lighting check also never looked up Rivers
beats/lights — 13 BEAT_LIGHTS entries (RV1B.2 etc.) failed as
"unknown beat" until the lookup was extended to `rivers_beats` /
`rivers_levels` and the Rivers args were passed to
`validate_lighting()`. Pre-existing gap from the Rivers tranche,
not caused by this one.

**Validators after this pass:** `py_compile` OK;
`echo_validate.py` **PASSED**; `intro_validate.py` OK (33 beats, 39
triggers, 36 quests, 10 timeline states);
`deepen3_validate.py` **PASSED** (92 beats);
`Kit/tools/mock_run.py` all targets — **0 failures** (trials:
92 beats, 99 triggers, 92 notes, 20 lights, 6 maps; spawned 479);
`audit6.py` — **18 findings, 0 FIX, 18 notes** (back to the HEAD
baseline after the count pins moved).

**Counts after this tranche:** 482 campaign beats (510 in the data
with the 28 Rivers interludes), 594 triggers, 36 quests,
108 subtitled, 103 VO beats / 207 lines (placeholders). Trials
92 beats (20/20/13/13/13/13). 70 sourced asset keys / 15 models /
9 HDRIs; base catalogue 23/24.

**Still needs the laptop:** push all local commits from his laptop
(now 25 after this commit); follow `Docs/UNREAL-BUILD-GUIDE.md`
§1–§4 (import, 70 Material Instances, uncomment overrides); build
slice 1 first and run VS-01–VS-12 in PIE — the first real
screenshot. Everything in "Still needs the laptop" from §28/§29
still stands. Do NOT hand off to Grok until Hunter says go
(`Docs/GROK-HANDOFF.md` is written for later, not in effect).

## §31 — Gameplay deepening 2: combat + traversal for the thin chapters (Nov 21; this tranche)

Hunter (Nov 21, 02:37 ET): "now next sprint" — gameplay deepening.
The chapters with the least combat were ch. 9, 12, 13, 14, 17 and 19,
and traversal had 7 routes.

**New module `combat_deep2.py`** — 9 encounters, same shape as
`combat_deep.py` (cover, detection, checkpoint, `tuned()`,
`validate_combat_deep2()`): CE2_ch9_textbook_sight (J09.4, stealth
overlay on a sight hold), CE2_ch12_yard_stealth (J12.1),
CE2_ch13_last_stand (J13.1a, firefight, shooter josh, waves
[1]/[1,1]/[2,1] — winnable on Hard, unlike J16.3), CE2_ch13_smoke_waypoints
(J13.2, sight 1800 cm in smoke), CE2_ch14_manhole_route (J14.2),
CE2_ch14_sewer_water (J14.3), CE2_ch17_confrontation_patrol (J17.1,
stealth overlay on a dialogue beat), CE2_ch19_social_stealth (J19.1),
CE2_ch19_hallway_run (J19.3 — run, do not fight, never offers a shot
back). Total encounters across the three modules: **27** (10
systems-deep + 8 combat-deep + 9 combat-deep-2).

**New Miami cover points in `combat.py`** — `Cover_Locker`,
`Cover_Bench`, `Cover_Column` on `L_Miami1989`, inside the Miami
bounds. Miami was the only Josh map with no cover points at all.

**3 new traversal routes in `traversal.py`** — `far_yard_wall`
(ch. 12, 5 nodes, 961 cm), `miami_roof_run` (ch. 19, 5 nodes,
1104 cm), `campus_roof_escape` (ch. 17, 5 nodes, 1104 cm).
**10 routes total.** None is under fire (only the girder is, by
validator rule); every route completes in a `TraversalRun` with
grip to spare.

**Rules added in this pass (validator-enforced):** no duplicate beats
across modules — `TAKEN_BEATS` refuses the 9 beats already covered
by systems-deep / combat-deep, which is why ch. 13 uses J13.1a /
J13.2 (J13.1 is `CE_far_yard_holdout`) and ch. 17 uses J17.1 (J15.3
is `CE_campus_hall_clear`); no encounter on J19.2 (the kill / spare /
talk choice, recorded, changes nothing yet) or J19.4 (the final
ripple, Q1 unresolved); overlays are labelled as overlays (J09.4
sight hold, J17.1 dialogue — the encounter is pressure on top of
the beat, not a rewrite).

**Wiring:** `echo_validate.py` new `_combat_deep2()` section (pins
9 encounters, 27 total, Standard suspicion 45 / detection 2000)
and `_traversal()` count 7 → 10; `Docs/combat-deep.md` extended
with the full table + new rules; new `Docs/gameplay-deep-2.md`;
12 new QA cases CD2-01–CD2-09 + TR2-01–TR2-03 appended to
`Docs/qa-playtest.md` (all NOT RUN); count pins updated in
`Docs/game-systems.md`, `Docs/GROK-HANDOFF.md`,
`Docs/josh-arc-plan.md`. No beats added (482 campaign beats,
unchanged); no maps, no assets.

**Validators after this pass:** `py_compile` OK;
`python3 -m echo_kit.combat_deep2` PASSED (9 encounters);
`echo_validate.py` **PASSED** (new `_combat_deep2` section);
`intro_validate.py` PASSED (33 beats, 39 triggers);
`Kit/tools/mock_run.py` all targets — **0 failures** (all, intro,
hub, josh, trials, anchors, trial1, historic, design, slice,
slice2, slice3, ripple); `audit6.py` — **18 findings, 0 FIX,
18 notes** (same shape as before).

**Counts after this tranche:** 482 campaign beats (510 in the data
with the 28 Rivers interludes) — unchanged; 27 encounters
(10 + 8 + 9); 10 traversal routes; 3 new Miami cover points.

**Still needs the laptop:** push all local commits from his laptop
(now 26 after this commit); build the encounters in PIE and run
CD2-01–CD2-09 and TR2-01–TR2-03 (all NOT RUN); weapon Blueprint +
firing animation, NPC perception AI, spider mesh / laser, and cover
geometry for the 9 encounters (the Miami locker / bench / column
need real meshes at the cover coordinates). Everything in "Still
needs the laptop" from §30 still stands.

## §32 — Historic quests H11–H15 + ambient life (Nov 21; this tranche)

Hunter: "Next sprint." Same shape as H1–H10, per his Nov 20 voice
call approval to keep expanding the historic quests. Five new quests,
8 beats each, field rig ch. 13b, Josh, intervene `squad_knows_josh`
vs distract `squad_blind`, micro-ripple on the `.8` Return beat, never
a macro state move, never a fixed point, no child target, no 1939
Germany (not built, per his rule).

**The five:** H11 Gutenberg, Mainz 1455 (print order puzzle);
H12 Galileo, Rome 1633 (observations link puzzle); H13 Nightingale,
Scutari 1854 (rose diagram pick); H14 Rosa Parks, Montgomery 1955
(boycott link puzzle — the refusal is Parks', written into the
objective, dialogue, and field note, never Josh's); H15 Katherine
Johnson, Langley 1962 (trajectory order puzzle). Dates/facts checked
Nov 21: Gutenberg Bible ~1455; Dialogue 1632, trial + conviction
June 22, 1633; Nightingale arrived Scutari Nov 1854 with 38 nurses;
Parks Dec 1, 1955, 42, seamstress, 381-day boycott; Johnson's
hand-checked figures for Glenn's Friendship 7, Feb 20, 1962.

**Built:** 40 beats / 50 triggers / 5 maps / 5 quests
(Q_HIST_MAINZ / ROME / SCUTARI / MONTGOMERY / LANGLEY) / 10 patrols;
5 puzzles + datasets; 5 Echoes + 5 field notes; 5 epilogue save
flags / names / JE.5 library lines; 5 lighting rigs + 5 establishing
shots; 5 directional light labels. Ambient: 8 new hub encounters
(Librarian, Archivist, Ferryman, Student, Nurse, Smith, Teacher,
Radio Listener), each reacting to a historic save in the present —
18 encounters total. Wired into time_travel anchors + micro-ripples,
game_state handoffs, dialogue CHOICE_EFFECTS, epilogue, and the
quest registry (41 quests: 26 hub + 15 historic).

**Counts after this tranche:** 522 campaign beats (550 in the data
with the 28 Rivers interludes), 644 triggers, 41 quests, 113
subtitled, 108 VO beats / 217 lines (placeholders only), journal
42 Echoes / 10 Ledger / 31 journals / 38 conversations. Mock
historic 926 actors (5 maps × 59); historic stage budget raised
700 → 1000 (926/1000). New QA cases HS-07 + H-10 update (NOT RUN).

**Validators after this pass:** `py_compile` OK;
`echo_validate.py` **PASSED**; `intro_validate.py` PASSED (33
beats, 39 triggers); `Kit/tools/mock_run.py` all targets —
**0 failures**; `audit6.py` — **18 findings, 0 FIX, 18 notes**
(same 18 pre-existing notes as before).

**Found, not fixed:** `historic_runtime.AMBIENT_PATROLS`
references three patrol specs that do not exist in
`historic_beats.HISTORIC_PATROLS` (`historic_h1_courtier`,
`historic_h3_search`, `historic_h5_guard`) — a latent in-editor
KeyError if those NPC actors ever exist; offline nothing checks it.
H11–H15 patrols deliberately only reference specs that exist.
Fix = add the three missing specs or drop the entries; see
`Docs/historic-h11-h15-plan.md`.

**Still needs the laptop:** push all local commits from his laptop
(now 27 after this commit); build the 5 new maps in PIE and run
HS-07 + the H-10 ambient cases (all NOT RUN); MetaHuman/mannequin
NPCs for the five figures + Squad agents; VO recording for the 5 new
dialogue beats. Everything in "Still needs the laptop" from §31
still stands.

## §33 — NPC AI + companion deepening, GAP-8 historic patrol fix (Nov 21; this tranche)

**The bug (GAP-8, found by the brief, reproduced before fixing):**
`historic_runtime.AMBIENT_PATROLS` named three patrol specs —
`historic_h1_courtier`, `historic_h3_search`, `historic_h5_guard` —
that did not exist in `historic_beats.HISTORIC_PATROLS`. They lived
only in `deepen4.PATROLS`. `_tick_patrols` did a bare
`HB.HISTORIC_PATROLS[spec_name]`, so the first tick on the H1, H3,
or H5 map raised `KeyError` and killed the director. Reproduced
offline with a stubbed `unreal` module (`KeyError:
'historic_h1_courtier'`) before any fix was written. The existing
validator check only iterated the patrol table itself, so it could
never catch a missing *reference* — that is why the bug survived.

**Fix (two parts):** the three specs now live in `HISTORIC_PATROLS`
(canonical home, deepen4's waypoints), and `_tick_patrols` uses
`.get()`: a missing spec logs, counts `STATE["errors"] += 1`, and
skips that NPC instead of crashing the tick. Regression guards in
`_historic`: the validator parses `historic_runtime.py`'s
`AMBIENT_PATROLS` literal (keys are `HB.MAP_H1` attribute references,
resolved via `getattr`) and checks every referenced spec exists, and
checks every `deepen4.PATROLS` `historic_*` entry equals its
canonical spec. After the fix the stubbed H1 tick runs with 0 errors
and no missing specs remain (33 ambient refs, all resolved).

**The deepening (6 behaviours, `npc_ai.py`, full plan in
`Docs/npc-ai-deep-plan.md`):**
- Companion trust (`CompanionTrust`, 0–3): context actions gated —
  Dylan door 1, Ava overwatch 1, Charlie distract 2, FAR cover 2.
  Gains only from flags the game actually sets (validator-enforced):
  `sided_dylan_ch9` / `distraction_protest_now` → Dylan,
  `backed_charlie_ch9` → Charlie, convoy/caravan/distraction →
  F.A.R. leader, any `saved_*` historic flag → Ava. Gates are
  opt-in — a brain built without a trust object behaves exactly as
  before. Trust lines per companion at 0/1/2.
- Guard variants per timeline state (`GUARD_STATE_VARIANTS`, all 10
  states): S4 fastest/quickest to suspect (1.2 / 1.1 / 1.25), S5
  stood down (0.9 / 0.9 / 0.8), S0 untouched baseline.
  `GuardBrain(..., state_sid=...)`; default S0, unknown state raises.
- Three new archetypes (8 total): `squad_veteran` (2700 cm / 70%/s,
  40 s search), `wall_guard` (1600 cm / 55%/s, 40° cone),
  `historic_agent` (1500 cm / 40%/s, 15 s search).
- Formations: wedge / line / single file, 3 slots, all within
  600 cm of the player.
- Ripple crowds: `Crowd.react_to_ripple()` — torn transitions shrink
  and scare the crowd, S4→S5 is the only one that grows it (+200,
  cheering); unlisted transitions leave the crowd as it was.
  `CivilianBrain` also reacts to a ripple event (shelter S3/S4,
  cheer S5).
- Squad coordination: `coordinate()` — one operative alone holds
  instead of flanking; `callout()` — the squad says the flank out
  loud so the player hears it coming.
- Blueprints: 6 total (`BP_NPC_WallGuard`, `BP_NPC_HistoricAgent`
  added). The historic agent's Blueprint must read patrol specs
  from `HISTORIC_PATROLS`, never from `deepen4.PATROLS`.

**Audit change:** `audit6.py` `_dialogue` now counts
`CompanionTrust` as a reader — the six `TRUST_GAINS` flags and every
`saved_*` flag are read by trust. The unread-flags note shrank
accordingly (convoy/caravan/distraction/siding flags and all
historic save flags are no longer listed as unread).

**Validators (all green after this tranche):**
- `validate_npc_ai()` — PASSED (base, 0 errors); `validate_npc_ai_deep()` — PASSED (0 errors).
- `echo_validate.py` — PASSED (new `_npc_ai_deep` section; the PASSED
  summary line now names "npc ai deepening"; pins: 8 archetypes, 6
  blueprints, 10 state variants, 4 trust gates, 3 formations).
  Three of my own bugs caught while wiring: the AST parse read
  `HB.MAP_H1` keys as nodes (resolved via `getattr`), a trust
  check was vacuous (`or True` — replaced with a real check against
  the flags the game sets), and a `MICRO_RIPPLES` unpack had flag
  and effect backwards.
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py all` — 0 failures (492 actors); `historic` — 0 failures
  (926 actors, 130 beats, 160 triggers).
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape).

**Counts after this tranche:** 522 campaign beats (unchanged — no
beats added), 550 in the data with the 28 Rivers interludes; 8 NPC
archetypes, 6 Blueprints, 10 NPC2 QA cases (all NOT RUN). No new
maps, assets, or chapters.

**Still needs the laptop:** push all local commits from his laptop
(now 28 after this commit); build the 6 NPC Blueprints with
perception wired to `GuardBrain.step(seen=...)`; run NPC2-01–NPC2-10
in PIE (every case NOT RUN); the GAP-8 fix is proven offline only
until NPC2-01 runs in-editor. Everything in "Still needs the laptop"
from §32 still stands.

## §34 — Audio + menus + VO scripting (Nov 21; this tranche)

**Audio (a):** 7 more public-domain files on disk, all Wikimedia
Commons, SHA-1 verified against the Commons API (`audio.SOURCED_AUDIO`
now 10, `Content/ECHO/Imported/Audio/MANIFEST.json` now 10 files):
rain_1.ogg (44.96 s), rain_veranda.ogg (29.99 s), squeaky_door.ogg
(8.49 s), book_paper_pages.ogg (77.95 s), clapping_hurray.ogg
(11.62 s), civil_defense_siren.ogg (75.63 s), binging_glass.ogg
(65.62 s). 6 new SFX events for them (`audio.SFX_EVENTS` now 48):
rain_roof (funeral R02 / veranda A2010), paper_pages (journal /
Ledger / UI paper), siren_wail (lockdown S4, J15.1), glass_ring
(gala toast P01), door_squeak (killers' house A02 / sewer door ch. 11),
crowd_cheer (gala P03 / protest Q_HUB_RECRUIT.B2). Each names its
beat / map.

**How the 6 were fetched:** `upload.wikimedia.org` rate-limited the
shared egress IP (HTTP 429, message id daab851) — one file got
through, then every later GET 429'd for over an hour, even though
HEAD returned 200. The fix was the Wayback Machine mirror of the
same Commons files (`web.archive.org/web/2025id_/...`); the SHA-1s
match the Commons API exactly, so the bytes are the same files.
`audio.VERIFIED_TO_PULL` is now empty by design (validator-enforced:
it errors if a listed file is already on disk, so a downloaded file
belongs in SOURCED_AUDIO). The 429 is a shared-egress-IP penalty,
not a per-file problem; if it recurs on the laptop, the laptop's IP
is different and the direct Commons URLs in `SOURCED_AUDIO` work.

**VO script (b):** new `vo_script.py` — 40 dialogue beats, 84
scripted lines (`Docs/vo-script.md`): the whole intro, the Josh
arc's load-bearing choices, one line per trial, the anchor / historic
save choices. Rules: line_ids exactly the registry's (validator
fails if a dialogue choice is added without a scripted line),
speaker from the response name or the beat speaker, 5–70 words, no
em dashes, direction one staging line, status always
"scripted — no recording yet". Two real bugs fixed while scripting:
`accessibility.SPEAKERS["Q_HUB_SURVIVORS.B2"]` was "Dylan" and is
now "Survivor" (the survivor answers; Dylan is the subject), and
T4B.4.1/.2 are Unit 14 narrating, not the foreman speaking. The
other 68 dialogue beats (108 VO beats total) still have only the
registry placeholders — the next VO pass scripts them in the same
shape.

**Menus (c):** 4 new behaviours in `menus.py`, all pure and
console-verifiable: `ngplus_display(gs)` (locked until ch. E, then
cycle count + carried chapters in campaign order),
`journal_filter(gs, state)` (Ledger + Erased filter by timeline
state; Echoes / journals / conversations are state-free and return
whole), `apply_settings_to_audio(settings)` (PlayerSettings volumes
→ fresh AudioSession) + `preview_mix(settings, context)` (volumes +
ducking dB map), `subtitle_preview(settings, beat_id)` ([] when
subtitles off, else speaker / text / size / background / colour).
All wired into `validate_menus()`.

**Docs:** `Docs/vo-script.md` (new), `Docs/audio-menus-accessibility.md`
(sourced table 3 → 10 files; VO line corrected 31 beats → 108 beats /
217 lines, script covers 40 / 84), `Docs/game-systems.md` (48 SFX,
10 files on disk), `Docs/qa-playtest.md` (VO-01–VO-06, AM-01–AM-04,
all NOT RUN), `Content/ECHO/Imported/Audio/MANIFEST.json` (10 files).

**Validators (all green after this tranche):**
- `echo_validate.py` — PASSED (new `_vo_script` section; pins:
  SOURCED_AUDIO 10, SFX 48, VERIFIED_TO_PULL 0, VO script 40 beats /
  84 lines, P02.1 is Rivers, Witmore's paper line).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py all` — 0 failures.
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape;
  the §17-notes-file note is now stale: this §34 is the latest
  section and the totals below are current).
- `deepen4_validate.py` — PASSED.
- `py_compile` on the whole kit — OK.

**Counts after this tranche:** 522 campaign beats (unchanged — no
beats added), 550 in the data with the 28 Rivers interludes; 48 SFX
events, 10 sourced audio files on disk, 40 scripted VO beats / 84
lines (68 dialogue beats still placeholders), 10 new QA cases
(VO-01–VO-06, AM-01–AM-04, all NOT RUN). No new maps, chapters,
or assets beyond the 7 audio files.

**Still needs the laptop:** push all local commits from his laptop
(now 29 after this commit); import the 7 new OGG files as
SoundWaves and wire the 6 new SFX events to their beats / maps
(VO-05); build the 7 UMG widgets (the 4 new menu behaviours are
console state only until the widgets call them); run VO-01–VO-06
and AM-01–AM-04 in PIE (every case NOT RUN); record VO — the
script is ready to record from, starting at P02 (VO-06). The 429
does not block the laptop: the files are already on disk in the
repo. Everything in "Still needs the laptop" from §33 still stands.

## §35 — Cinematics deepening + set pieces deepening (Nov 21; this tranche)

Hunter: "Run 10 more sprints" — sprint 1 of 10.

**Cinematics (6 new, 11 total):** `LS_Intro_Board` (ch. 2 / R03,
312f, 4 shots), `LS_Trial2_Fire` (6b / T2B.6, 456f, 5),
`LS_Josh_Strangers` (9 / J09.1, 336f, 4), `LS_FAR_Bridge`
(12 / J12.1, 384f, 4), `LS_Sewer_Rise` (14 / J14.2, 360f, 4),
`LS_Portal_Jump` (17 / J17.4, 480f, 5). Each has a `CINE_META`
entry (music cue from `audio.MUSIC_CUES`, narration subtitle beat)
and an MRQ preset spec in `cinematics.MRQ_PRESET_SPECS`
(`MRQ_<name>_1080p_Draft`, 1920×1080, 24 fps, EXR, burn-in — specs,
not existing presets; `editor_tools.render_shot()` already prints
the exact command once created). Portal Jump ends on white portal
light — it never shows Miami and never decides Q1. Trial 2 Fire
shows the asleep child, never in danger on camera; the save choice
is gameplay (T2B.6), not staged. 10 new narration captions in
`accessibility.NARRATION` (21 total); subtitled beats 113 → 120
(four new narration beats are also dialogue beats: R02, T2B.6,
J09.1, plus JE.3 which was already both — my first pin said 123,
the validator measured 120, and the pins were corrected to the
measured number). Full shot tables in `Docs/cinematics-plan.md`.

**Set pieces (3 new, 7 total; rails 4 → 7):** `lab_portal` (S01 /
`L_Intro_Lab`), `bridge_van` (J12.1 / `L_Josh_FAR`), `campus_siege`
(J17.1 / `L_Josh_Campus`), each with a `fail` field (condition +
checkpoint reset, validator-required) and a new camera rail.
Two new state machines, same shape as `ConvoyChase`:
`PortalSurge` (charge to 100% → surge → stabilise; overload resets
to the S01 checkpoint) and `BreachRun` (approach → breach → hold →
escape; caught resets to the J17.1 checkpoint). A fail never kills
the player. The validator now checks rails and set-piece beats
against the intro + Josh + trials bounds/beat tables (previously
Josh only — a Trial 2 cinematic or an intro-lab set piece would
have failed as "unknown map"), and plays all three new pieces plus
both state machines offline. New QA cases CN-01–CN-06 / SP2-01–
SP2-03, all NOT RUN.

**Validators (all green after this tranche):**
- `py_compile` on the whole kit — OK.
- `echo_validate.py` — PASSED (new sections named in the PASSED
  summary: cinematics deepening + setpieces deepening; pins: 11
  sequences, 11 meta + 11 MRQ specs, 7 pieces, 7 rails, 120 subtitled).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `mock_run.py` — 0 failures on every target (all 492, slice 905,
  slice2 536, slice3 536, historic 926, josh 536, trials 479,
  anchors 312, trial1 617, hub 499, design 137, ripple).
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape;
  doc-count claims re-pinned to 120 subtitled).

**Counts after this tranche:** 522 campaign beats (unchanged — no
beats added), 550 in the data with the 28 Rivers interludes; 11
cinematics, 7 set pieces, 7 camera rails, 120 subtitled, 108 VO
beats / 217 lines (placeholders only). No new maps, chapters, or
assets.

**Still needs the laptop:** push all local commits from his laptop
(now 30 after this commit); build the 11 sequences in the editor,
create the 11 MRQ presets from the specs, render each Draft, and
judge framing in the renders (CN-01–CN-06); build the 3 new pieces
in PIE with their camera rails and Chaos destruction geometry
(SP2-01–SP2-03). Everything in "Still needs the laptop" from §34
still stands.

## §36 — Graphics pass 5: hero maps, higher-res (Nov 21; this tranche)

Hunter: "Run 10 more sprints" — sprint 2 of 10. Prompt: "also keep
adding graphics detail and actual assets from online we need to
really build this thing out needs to look incredibly realistic and
beutiful."

**Sourced (Poly Haven CC0, API up this pass, md5/sha256-checked,
`/tmp/download_graphics5.py` kept outside the repo):** 8 textures,
24 files — 5 at 2k for the hero maps (`black_walnut_veneer_01`,
`brown_leather`, `checkered_pavement_tiles`,
`concrete_floor_painted`, `blue_plaster_weathered`) and 3 at 1k
(`brick_pavement_02`, `metal_plate_02`, `clay_plaster`); 3 models,
9 files (`Chandelier_01`, `Sofa_01`, `WoodenTable_01` — FBX 1k +
diff + roughness each); 1 HDRI (`venice_sunset`, Miami golden
hour). 34 files, 47.3 MB. `Content/ECHO/Imported/` is now 373
files, ~273 MB. HDRI to-pull list stays empty (10 on disk).

**Honest measurements (64x64 avg RGB):** `MI_Walnut_Black`
#AB947E — pale tan, NOT dark walnut despite the name (pale trim
only; no dark walnut veneer on Poly Haven is actually dark at
2k, so the dark-wood need stays open); `MI_Plaster_Blue_Weathered`
#87A49F — teal-grey-green, not blue (weathered wall only;
`MI_Plaster_Blue` is the blue wall). The other six measure as
advertised (leather #502D0F genuinely dark brown, checker
#564B3E, painted concrete #504A3F, brick pavement #4F4841, warm
dark metal #54483D, clay plaster #72593B). Both lying keys are
pinned in the validator so a later pass cannot re-tint them.

**Built:** `graphics_detail5.py` (new, 8-key extended catalogue,
1 HDRI env, 5 lighting-polish entries for the 5 hero maps, 30
dressing items — 6 per hero map — 7 model placements: 2
chandeliers gala, 2 sofas home, 3 tables home/Miami library/hub
kiosk). Wired into `assets_sourced.py` (78 keys / 18 models /
10 HDRIs), `settings.py` (`SOURCED_TEXTURES` 78 keys, override
lines 78/78), `performance.py` (LOD for the 3 new models),
`unreal_ready.py` (78 MIs to create), `echo_validate.py` (new
`_graphics_detail5()` section; pins updated 70 → 78). Docs:
`Docs/design-realism-5.md` (new), `Docs/ASSETS-SOURCED.md`
(pass-5 tables, model rows for the 3 pass-4 models that were
missing plus the 3 new ones, counts 78/18/10),
`Docs/UNREAL-BUILD-GUIDE.md` + `Docs/GROK-HANDOFF.md` (78 MIs),
`Docs/qa-playtest.md` (D5-01–D5-08, NOT RUN; Known-gaps asset
line updated from the stale pass-1 "100 CC0 files"), and a
one-line fix in `Docs/game-systems.md` (LOD guidance, 8 → 18
sourced models).

**Validators:** `echo_validate.py` PASSED (incl. the new
graphics-detail-5 section), `intro_validate.py` OK,
`Kit/tools/mock_run.py` 5 targets 0 failures, audit 18 findings
/ 0 FIX / 18 notes (unchanged). No beats added: still 522
campaign beats (550 with Rivers), 644 triggers, 41 quests, 120
subtitled, 108 VO beats / 217 lines. Catalogue still 23/24
(`MI_Ripple_Paper` is a torn-paper effect, not a surface).

**Still needs the laptop:** push all local commits from his laptop
(now 31 after this commit); import the 78 keys per
`Docs/ASSETS-SOURCED.md` §4, create the 78 Material Instances
and uncomment the 78 override lines, then run the D5 QA cases
in PIE — the hero maps are more dressed in data, not more proven
in the editor. Everything in "Still needs the laptop" from §35
still stands.

## §37 — VO script completion + accessibility deepening (Nov 21; this tranche)

Hunter: "Run 10 more sprints" then "After 10 do another 10" — sprint 3 of
the first 10.

**VO script complete: 108 beats / 217 lines.** The 68 beats that still
had only registry placeholders are scripted now (133 lines), in the
same shape as the first 40: full spoken lines, in character voice, no
em dashes, one direction line per line, status always "scripted — no
recording yet". Groups: intro 22, Trial 1 2, Josh arc + epilogue 51,
Trials 2–7 48, anchors 10, side quests 30, historic 42, rescue 4,
Rivers interludes 8. The validator now enforces coverage — any beat
`audio.vo_lines()` knows that `VO_SCRIPT` does not is an error, so a
dialogue beat added later fails validation until its lines are
scripted. Cast is 41 names (8 one-line parts added: Arsonist, Tenant,
Waiter, Watchman, Judge, Postman, Neighbour, Protester).

**Three real bugs fixed while scripting (not hidden):**
1. `_response_speaker` misread `(Flag: ...)` suffixes: the first colon
   it saw was inside the flag metadata, so J09.1a.1 ("Dylan exhales.
   ... (Flag: sided_dylan_ch9)") was read as Dylan speaking a Josh
   line. The parser now strips the flag suffix before parsing.
2. "Witmore, quiet: ..." (Q_LAB_GHOST.B5.1) resolved to the speaker
   "quiet", and bare "FAR: ..." (Q_S3_CARAVAN.B2) to "FAR" — neither
   is in the cast. The parser now strips a trailing comma from the
   first word and maps a bare "FAR" to the FAR Commander.
3. Two beats had no speaker entry, so their true speakers were not
   allowed: `J12.1a` is Dylan (he says "After."), `J13.3a` is the
   Squad Leader — both added to `accessibility.SPEAKERS` (which also
   corrects their subtitle speakers).

**Accessibility deepening (4 features, `accessibility.py`):**
1. **High-contrast mode** (`high_contrast_style`): opaque black
   subtitle backing (60% → 100%), 2 px outline, filled icons with
   words. Speaker colours unchanged — every one measures at least
   7.8:1 against the dark backing (darkest #C9A227, 7.81:1 vs
   #111111), so they already pass the 7:1 bar; the mode changes the
   backing and outline, not the colours.
2. **Colour-blind-safe palette checks** (`palette_colourblind_report`):
   all 16 visual-design palettes (the older "13 palettes" count was
   stale — rescue anchors added three), three accents each, simulated
   under protan / deutan / tritan (Machado 2009). Measured minimum
   accent-pair distance 0.151 (tritan); validator pins 0.10. HUD
   information colours stay at least 0.20 apart under every simulation
   (measured minimum 0.266, deutan objective/state) and keep their
   text twins.
3. **Text-to-speech narration hook** (`tts_queue`, `tts_say`): reads
   captions in play order (narration first, then "Speaker: line",
   then the response). Em dashes are spoken as pauses, `(Flag: ...)`
   metadata is stripped and never spoken. Rate 0.5–2.0, system voice.
4. **Photosensitivity modes** (off / reduce / strict): two new flash
   events (portal_surge, siren_wail — 9 total); strict has a 0 flash
   cap and no camera shake, so portal and siren sequences play as
   fades. The old boolean maps to reduce; strict is chosen explicitly.
   `PlayerSettings` gains `photosensitivity_mode`, `high_contrast`,
   `tts_enabled`, `tts_rate`, all round-tripped with clamping.

**Validators (all green after this tranche):**
- `py_compile` on the whole kit — OK.
- `echo_validate.py` — PASSED (pins: VO script 108 beats / 217 lines
  with full registry coverage; flash events 9; palette report 16;
  min accent pair ≥ 0.10; high-contrast 2 px outline; TTS queue
  P02 = 4 entries, J08.4 narration first; strict cap 0; settings
  round-trip incl. TTS rate clamp to 2.0).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `Kit/tools/mock_run.py` — 0 failures (all 492, historic 926).
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape).

**Counts after this tranche:** 522 campaign beats (unchanged — no
beats added), 550 in the data with the 28 Rivers interludes; 644
triggers, 41 quests, 120 subtitled, 108 VO beats / 217 lines (all
scripted, no recording); 9 flash events, 16 palettes in the
colour-blind report. No new maps, chapters, or assets.

**Still needs the laptop:** push all local commits from his laptop
(now 32 after this commit); record VO from `Docs/vo-script.md`
(one take per line plus a safety, file named by line_id, VO bus 90,
music ducked −12 dB on a choice); run VO2-01–VO2-06 and
AC2-01–AC2-06 in PIE (all NOT RUN); build the Settings screen rows
for the new modes. Everything in "Still needs the laptop" from §36
still stands.

## §38 — Gameplay deepening 3: combat + weapons + difficulty (Nov 21; this tranche)

Hunter: "Run 10 more sprints" then "After 10 do another 10" — sprint 4 of
the first 10.

**9 new encounters, 36 total.** `combat_deep3.py` covers the chapters
that were still thin on combat: ch. 2 (the intro had no combat at
all — R01 home dark, R01a the call, both stealth), ch. 6b Trial 2
(T2B.3 rooftop chase, stealth to firefight; T2B.6b second can,
stealth), ch. 10 (J10.4 PIT flip firefight as squad; J10.7 helicopter
cover stealth), ch. 13 (J13.3 knife talk, stealth overlay on the
timed dialogue), ch. 15 (J15.2 keycard lift, J15.3a Ava's last call,
both stealth overlays). Three of the nine are overlays on
non-combat beats — the encounter is the patrol the player must not
attract while the beat runs; being seen resets the beat, never a
death. **Ch. 16 is not in this pass on purpose:** J16.1, J16.1a,
J16.2 and J16.3 are all already covered, so there is no free beat
left there. The ch. 2 encounters never stage Isabella's death (the
fixed point, held off-screen by the R01 beat's own text), and
J15.3a never touches J15.4.

**Weapons registry (`weapons.py`, 7 total, 4 new).** 3 registry
firearms the directors already hand out (Josh's pistol 34/6, squad
rifle 50/30, Rivers' pistol 50/6 — damage and ammo unchanged from
the shooter profiles) plus 4 new: FAR rifle (40 dmg, 2400 cm, 12
rounds, unlock J13.1a), flare gun (tool, 0 dmg, 3 flares, unlock
J09.4), crowbar (melee, 30 dmg, 150 cm, infinite, unlock J11.2),
smoke canister (tool, 0 dmg, 2 canisters, unlock J13.2). Tools
cannot kill; melee is arm's reach and never runs out. A firearm's
damage matches its shooter profile where it has one, so no weapon
silently re-tunes a profile. Difficulty changes what the player
faces, not what the player carries — weapon damage never scales.

**Difficulty module (`difficulty.py`, Story / Normal / Hard).**
There was no difficulty.py before: the multipliers lived in
`accessibility.DIFFICULTY` as story / standard / hard. "Normal"
here is the same mode the rest of the code calls "standard"
(`mode_for("standard") == "normal"`), and the shared multipliers
are pinned equal to `accessibility.DIFFICULTY` by the validator.
New modifiers: enemy HP 75 / 100 / 125, enemy damage 30 / 50 / 70.
Timed beats never go below 5 s. Two of my own bugs caught while
wiring: an extra closing brace in the table, and a `%`-format bug
in the mode check.

**New cover points in `combat.py`:** Rivers home (sofa, doorframe,
kitchen counter) and Trial 2 tenement (chimney, water tank, parapet
at z=600 roof height, stairwell, tenant door). Ch. 2 and ch. 6b had
no cover points at all before this pass.

**Validators (all green after this tranche):**
- `python3 -m echo_kit.difficulty` — PASSED (3 modes, shared
  multipliers pinned, ordering strict, timed floor 5 s).
- `python3 -m echo_kit.weapons` — PASSED (7 weapons, tools 0,
  melee infinite, unlocks real, ammo scales).
- `python3 -m echo_kit.combat_deep3` — PASSED (9 encounters).
- `echo_validate.py` — PASSED (new `_combat_deep3` section, pins
  36 total encounters, 7 weapons, 4 new, 3 modes; "standard"
  tunes identically to "normal").
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `Kit/tools/mock_run.py` — 0 failures on all targets.
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape).

**Counts after this tranche:** 522 campaign beats (unchanged — no
beats added), 550 in the data with the 28 Rivers interludes; 644
triggers, 41 quests, 120 subtitled, 108 VO beats / 217 lines
(all scripted, no recording); **36 combat encounters**, 7 weapons
(4 new), 3 difficulty modes, 10 traversal routes, 78 texture keys /
18 models / 10 HDRIs. No new maps, chapters, or assets.

**Still needs the laptop:** push all local commits from his laptop
(now 33 after this commit); build the 9 encounters in PIE and run
CD3-01–CD3-09, WP-01–WP-04 and DF-01–DF-03 (all NOT RUN); weapon
Blueprints + firing animations for the 4 new weapons, NPC
perception AI, and cover geometry for the 9 encounters (the
Rivers-home sofa / doorframe / kitchen counter and the Trial 2
chimney / water tank / parapet / stairwell / tenant door need real
meshes at the cover coordinates for the cover to read as cover
in-engine). Everything in "Still needs the laptop" from §37 still
stands.

## §39 — Gameplay deepening 3 (continued): traversal + puzzles for the thin chapters (Nov 21; this tranche)

Sprint 5 of 10. 6 new traversal routes (10 → 16) in `traversal.py`:
school_fire_escape (ch. 7, 800 cm), hub_alley_climb (ch. 9b, 683 cm),
campus_lab_ducts (ch. 15, 883 cm), far_barn_loft (ch. 13, 883 cm),
miami_bleacher_run (ch. 18, 966 cm), gala_catwalk (ch. E, 1300 cm).
None under fire; slip resets to checkpoint, never a death. New
`D.open_route(route_id)` in `josh_runtime.py` opens any route from
the console (the 3 beat-named routes still open themselves); unknown
ids are refused plainly. Deliberately NOT built: intro-Lab and
historic-map routes — their runtimes have no traversal opener yet
(future sprint, flagged in Docs/gameplay-deep-3.md).

6 new puzzles (33 → 39) in `puzzles.py`, each with a new "a" variant
beat (deepen pattern, no existing mechanic changed): H2B.4a
conspiracy link, H5B.4a machines link, A3B.4a night-sounds order,
T4B.2b desk-drawer pick, J07.1a textbook link, J18.1a outfits pick.
Puzzle types now 18 link / 8 order / 13 pick.

Beat-count changes (pins updated everywhere — echo_validate,
deepen4_validate, audit6, mock_run, campaign_walk, vertical_slice_2/3,
and the live docs): campaign 522 → **528** (intro 33, Trial 1 20,
Trials 93, Josh 95, hub 104, anchors 34, historic 132, rescue 11,
epilogue 6; 556 in the data with the 28 Rivers interludes), triggers
644 → **650**; full-campaign walk 152 → **154** (slice 2: 46 → 47,
slice 3: 24 → 25; middle leg unchanged at 29). 12 new QA cases
TR3-01–TR3-07 / PZ3-01–PZ3-06, all NOT RUN.

**Validators (all green after this tranche):**
- `python3 -m echo_kit.puzzles` / `traversal` — PASSED (39 puzzles, 16 routes).
- `python3 -m echo_kit.vertical_slice_2` — PASSED (47 beats, 4 puzzles solved).
- `python3 -m echo_kit.vertical_slice_3` — PASSED (25 beats, 2 puzzles solved).
- `python3 -m echo_kit.campaign_walk` — PASSED (154 beats).
- `python3 -m echo_kit.deepen4_validate` — PASSED (anchors 34, H1–H5 52).
- `echo_validate.py` — PASSED (new `_traversal_puzzles_deep3` section).
- `intro_validate.py` — PASSED (33 beats, 39 triggers).
- `Kit/tools/mock_run.py` — 0 failures on all targets.
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape).

**Counts after this tranche:** 528 campaign beats (556 in the data),
650 triggers, 41 quests, 120 subtitled, 108 VO beats / 217 lines
(all scripted, no recording); 16 traversal routes, 39 puzzles,
36 combat encounters, 7 weapons, 3 difficulty modes, 78 texture keys /
18 models / 10 HDRIs. No new maps, chapters, or assets.

**Still needs the laptop:** push all local commits from his laptop
(now 34 after this commit); build the 6 new routes in PIE and run
TR3-01–TR3-07; build the 6 new puzzle beats in PIE and run
PZ3-01–PZ3-06 (all NOT RUN); intro-Lab / historic traversal openers
need a runtime extension. Everything in "Still needs the laptop"
from §38 still stands.

## §40 — Hub deepening 2: 6 new hub quests + 8 encounters + 12 collectibles (Nov 21; this tranche)

Hunter: "Run 10 more sprints" then "After 10 do another 10" — sprint 6
of the first 10.

**6 new hub quests, 6 beats each (36 beats, 41 → 47 quests).**
`quests.py` + `quest_beats.py`: Q_S0_GALA "After the Gala" (S0, press
officer), Q_S1_FERRY "The Ferryman's Fare" (S1/S1a), Q_S2_SHELTER
"The Shelter" (S2/S2a, Chaplain), Q_S3_PRINT "The Underground Press"
(S3/S3a, FAR printer, trust +1), Q_S4_WINDOW "The Window" (S4, found
in the world — the woman at the window from ENC_SURVIVOR), Q_S5_LIBRARY
"The Library Card" (S5, Librarian). Same shape as the deepened labs:
walk → checklist (2) → hold/sight → stealth hold → dialogue
(tone-only) → walk close with a hub consequence. 42 new triggers (7
per quest), 6 new DIALOGUE entries, 6 new CHECKLIST entries, 6 new
HUB_CONSEQUENCES. No fixed point touched (the Window quest only
*looks* at the window in S2 through Timeline Sight — nobody is
rescued, nobody is saved); no new real person; all givers fictional
Lakemont residents.

**8 new ambient encounters (18 → 26).** Baker, Fisher, Sweeper,
Doctor, Pressman, Elder, Gardener, Driver — one per era, each
reacting to what the new quests put in the present. Once per state,
no quest, no timeline move, no FAR trust. The dog is still in every
state; the busker still gone in the torn states. No roster entries
and no mannequins yet (same as the H11–H15 encounters — laptop step).

**12 new collectibles (HUB2_ in `collectibles.py`).** 4 Echoes
(gala ticket S0, ferry coin S1, press plate S3, library book S5),
4 field notes (ferry ch. 7, shelter ch. 12, window ch. 13b,
library ch. E), 4 walk-and-talks (Dylan/ferry S1, Charlie/press S3,
Ava/window S4, FAR leader/library S5). `find_echo` and `journal()`
now search the HUB2 lists; the Journal shows them (46 Echoes /
35 journals / 42 conversations). New `validate_hub2_collectibles()`
mirrors the deepen4/detail4 validators.

**VO script.** The 6 new B5 dialogues are scripted in `vo_script.py`
(12 lines, Josh narrating the pick) — the validator fails on an
unscripted dialogue beat, so this was required, not optional. VO
script now covers 114 beats / 229 lines.

**Bugs the validators caught while wiring (all fixed):** the
`_collectibles` S1 conversation pin listed 4 ids — the new Dylan
ferry conversation is a 5th; the `_vo_script` pins were 108 beats /
217 lines — now 114 / 229.

**Performance (measured):** hub mock 499 → **613 actors**
(+42 quest triggers + 36 beat notes + 36 checkpoint TargetPoints,
TriggerBox count 193 = QB.TRIGGERS exactly). Hub budget raised
550 → 650 on the established precedent — 613/550 left no headroom.

**Validators (all green after this tranche):**
- `echo_validate.py` — PASSED (new `_hub_deep2` section; pins:
  47 quests, 140 quest beats, 193 triggers, 26 encounters,
  126 subtitled, 114 VO beats / 229 lines, hub 613/650).
- `intro_validate.py` — PASSED (33 beats, 39 triggers, 47 quests).
- `Kit/tools/mock_run.py` — 0 failures on all targets (hub 613,
  all 492).
- `audit6.py` — exit 0, 18 findings, 0 FIX, 18 notes (same shape).

**Counts after this tranche:** 564 campaign beats (592 in the data
with the 28 Rivers interludes), 692 triggers, 47 quests (32 hub +
15 historic), 126 subtitled, 114 VO beats / 229 lines; 16 traversal
routes, 39 puzzles, 36 combat encounters, 7 weapons, 3 difficulty
modes, 78 texture keys / 18 models / 10 HDRIs. No new maps,
chapters, or assets. Playtime: +~1.5–2 h optional (inside the
existing completionist estimate).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(now 35 after this commit); build the 6 new quest chains in PIE and
run HD2-01–HD2-06 (all NOT RUN); mannequins for the 8 new encounter
NPCs in `hub_levels.NPCS`; in-world collectible props for the 4 new
Echoes / 4 field notes at the HUB2 centres. Everything in "Still
needs the laptop" from §39 still stands.

## §41 — Sprint 7 of 10: Trials 2–7 + anchors deepening 2 (Nov 21, 2026)

Trials 93 → 105 beats (+12, 2 per trial), anchors 34 → 40 (+6,
2 per anchor). Every trial/anchor gains a post-close reflection: a
real-choice dialogue beat, then a Sight close that reads the flag the
choice set. Choices change what the present remembers, never the trial
outcome; no new ripples/shifts, no fixed-point touches, no new
micro-ripples. Trials chapters now 6b 22, 6c 22, T4 16, T5 15, T6 15,
T7 15; anchors A2 13, A3 14, A4 13. RETURN_TO unchanged on both.
New beats: T2B.12c/d, T3B.12c/d (pick puzzle, plaque names),
T4B.7b/c, T5B.7b/c (pick puzzle, docket cases), T6B.7b/c, T7B.7b/c;
A2B.7d/e, A3B.6d/e (warning cannot stick — fixed point holds),
A4B.7d/e. Systems: dialogue CHOICE_EFFECTS +18, puzzles +2 (41
total), patrols +2 (71 total, trials_saved_block + trials_plaza_guard),
lighting BEAT_LIGHTS +18, accessibility SPEAKERS +9, VO script +9
entries / 18 lines (123 beats / 247 lines). deepen4.py CHOICE_EFFECTS
also gained the 3 anchor choices verbatim (14 total) so its merge
cannot collide. New validator section `_trials_anchors_deep2` in
echo_validate.py; pins updated in audit6, mock_run, deepen4_validate,
deepen3_validate. Side fix: deepen_validate.py `_lighting` never
passed Rivers beats/lights to validate_lighting — it failed 13 lines
on the clean tree (pre-existing, from the Rivers commit); fixed, now
passes. deepen3_validate now passes for the first time (also gained
the previously-missing T4B.2b, J07.1a, J18.1a in its expected orders).
Docs: deepening-2 section in Docs/trials-plan.md, new
Docs/trials-anchors-deep2-plan.md, counts updated in game-systems.md,
qa-playtest.md (new cases TD2-01–TD2-06, AD2-01–AD2-06, all NOT RUN),
audio-menus-accessibility.md, historic-h11-h15-plan.md,
UNREAL-BUILD-GUIDE.md.

- `echo_validate.py` — PASSED (incl. new trials anchors deepening 2 section).
- `intro_validate.py` — PASSED (33 beats, 39 triggers, 47 quests).
- `Kit/tools/mock_run.py` — 0 failures on all targets (trials 518
  actors / 112 triggers / 105 notes; anchors 333 actors / 56 triggers /
  51 notes).
- `audit6.py` — exit 0, notes only (same shape as before; the
  COOPER_BUILD_NOTES note about missing Sprints 4–5 sections is now
  stale — this section covers sprint 7).
- `deepen_validate.py` / `deepen3_validate.py` / `deepen4_validate.py`
  / `hub_life_validate.py` / `epilogue_validate.py` /
  `systems_deep_validate.py` — all PASSED.

**Counts after this tranche:** 582 campaign beats (610 in the data
with the 28 Rivers interludes), 710 triggers, 47 quests (32 hub +
15 historic), 135 subtitled, 123 VO beats / 247 lines; 16 traversal
routes, 41 puzzles, 36 combat encounters, 7 weapons, 3 difficulty
modes, 78 texture keys / 18 models / 10 HDRIs. No new maps,
chapters, or assets. Playtime: +~20–30 min optional (inside the
existing completionist estimate).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
Trial 2–7 targets still inventions, NOT Hunter-approved.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(now 36 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); build the
trial/anchor maps in PIE and run TD2-01–TD2-06 / AD2-01–AD2-06
(all NOT RUN); mannequins for patrol NPCs on the T2/T7 maps.
Everything in "Still needs the laptop" from §40 still stands.

## §42 — Sprint 8 of 10: Josh arc deepening 2 — dialogue + epilogue + ending lenses (Nov 21, 2026)

12 new Josh beats (ch. 8: 9→11, ch. 11: 5→8, ch. 13: 5→8, ch. 16:
4→6, ch. 17: 5→7), 10 of them real dialogue choices (20 picks, 20
CHOICE_EFFECTS) that change what the present remembers — J08.5a
tell him / stay cold as Unit 14, J11.2b Ava's map, J11.3a the
protesters' names, J11.3b sewer or roof, J13.1b the soldier's name
(Marek, fictional), J13.2a smoke talk (reads ch. 9 side flags),
J13.3b the leader's name (no invented name), J16.1b Ava's echo,
J16.2a the elevator song, J17.1b Rivers' apology, J17.2a the lab
after, plus J08.9a the other timeline held on screen 3 s, shown
never played. 3 new ending lenses (9→12): the_witness
(told_squad_flash), the_named (soldier_named), the_echo
(ava_echo_kept), wired into epilogue.py with NG+ keeping all three
flags. 6 new walk-and-talks (JOSH2_CONVERSATIONS; Ava's two before
ch. 15 only). VO script +10 beats / 20 lines (133 beats / 267
lines), subtitles 145, Charlie subtitle colour #E8C8A0 (passes
both contrast bars), lighting +12 entries, josh2 collectible
validator added.

**The default ending changed in this sprint — flag for Hunter:**
the full-campaign walk (first option at every dialogue beat) used
to end on The Erased; it now ends on The Witness, because the new
Josh choices earn witness/named/echo on the main path and witness
outranks erased in LENS_ORDER. The erased lens is still earned
(main-path run: witness + named + erased + echo + quiet_return).
A cold slice-3 run still earns only The Quiet Return. Whether the
new lenses should need side-quest flags instead of main-path picks
is Hunter's call — do not re-order lenses or gate them without him.
Recorded in `Docs/josh-epilogue-deep2-plan.md`, `Docs/campaign-walk.md`,
and QA cases CW-10 / EL2-05.

Slices grew because their beat lists are dynamic (Josh chapters):
slice 2: 47→52 beats, 7→11 dialogue picks (segments squad 11,
sewers 8); slice 3: 25→27 beats, 8→9 picks (segment confront 7);
middle leg 29→34; campaign walk 154→166 beats, 33→43 picks,
boundaries [0, 53, 105, 109, 117, 120, 123, 128, 133, 139, 166].
Josh mock 536→578 actors (4 gala-map JE beats don't spawn in the
Josh stage — consistent, not a bug). New `_josh_deep2()` section in
`echo_validate.py` plays all 20 picks end to end and guards J19.2
(no effect) and J15.3a (no save-Ava option).

Validators (all offline, no Unreal):
- `echo_validate.py` — PASSED (incl. new `_josh_deep2` section).
- `intro_validate.py` — PASSED. `deepen3_validate.py` — PASSED.
- `audit6.py` — 0 FIX (notes only, pre-existing).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).
- `vertical_slice_2.py` — PASSED (52 beats, 11 picks).
- `vertical_slice_3.py` — PASSED (27 beats, 9 picks).
- `Kit/tools/mock_run.py all` — 0 failures (josh 578 actors).
- `py_compile` on every touched module — clean.

QA cases JD2-01–JD2-06 / EL2-01–EL2-06 added to
`Docs/qa-playtest.md`, all NOT RUN.

**Counts after this tranche:** 594 campaign beats (622 in the data
with the 28 Rivers interludes), 722 triggers, 47 quests (32 hub +
15 historic), 145 subtitled, 133 VO beats / 267 lines, 128 dialogue
beats, 12 ending lenses, 48 conversations; 16 traversal routes,
41 puzzles, 36 combat encounters, 7 weapons, 3 difficulty modes,
78 texture keys / 18 models / 10 HDRIs. No new maps, chapters,
ripples, or assets. Playtime: +~10–15 min optional dialogue
(inside the existing completionist estimate).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(now 37 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); build the
Josh maps in PIE and run JD2-01–JD2-06 / EL2-01–EL2-06 (all NOT
RUN) plus VS2/VS3/CW cases; MetaHumans, Echo car, Material
Instances, lighting bake, first real screenshot. Everything in
"Still needs the laptop" from §41 still stands.

## §43 — Sprint 9 of 10: Rivers interlude RV5 "The Crackdown" + save system deepening (Nov 21, 2026)

**RV5 "The Crackdown" — 8 new Rivers beats (28 → 36 total).** After Josh
ch. 16, S4, on `L_Rivers_Office` (no new map): Rivers reviews the
crackdown orders. RV5B.1 arrival, RV5B.2 wall-map Sight, RV5B.3 dialogue
(sign the crackdown / delay it → `rivers_signed_crackdown` /
`rivers_delayed_crackdown`), RV5B.4 pick puzzle (the curfew order; the
sweep is a war, not an order), RV5B.5 broadcast hold, RV5B.6 Sight
reading `rivers_signed_ruling` (the ruling RV2B.2 signed or refused),
RV5B.7 Recording Four (`rivers_recording_4`), RV5B.8 return shift to
ch. 16 / `L_Josh_Campus`. Same rules as RV1–RV4: a board-room decision,
never a playable killing; the sweep itself is never staged, only the
signature; no timeline move, no micro-ripple, no fixed-point touch
(validator-enforced, incl. `isabella_death` absence). Wiring: dialogue
CHOICE_EFFECTS +2, puzzles +1 (42 total), lighting BEAT_LIGHTS +3,
VO script +1 beat / 2 lines (134 beats / 269 lines), subtitles 146,
dialogue beats 129. Mock rivers 92 → 117 actors (22 TriggerBoxes,
22 Notes, 1 PlayerStart, 3 point + 1 directional light), still within
the 120 per-map budget and the 150 stage budget. New validator checks
in `_rivers` (RV5 8 beats, RV5B.6 read, RV5B.3 effects, RV5B.4 solve,
chapter_reached at the ch. 16 boundary). QA cases RV2-01–RV2-06 in
`Docs/qa-playtest.md`, all NOT RUN.

**Save system deepening — 4 features, all in `game_state.py`**
(the save system lives there; there is no separate `save_system.py`):
1. **Chapter-select unlock rules** (`chapter_unlocked` /
   `chapter_select_load`): unlocked when reached, or reached in an
   earlier NG+ cycle; the prologue is always unlocked; Rivers
   interludes / anchors / historic quests are never unlocked here.
   `chapter_select_load` sets the chapter and the detour entry state
   (`chapter_entry_state`) and raises on a locked/unknown chapter.
   The menus mirror these rules — `_save_deep` checks the two agree
   for every chapter on a mid-game save.
2. **NG+ carry-over list** (`NGPLUS_CARRY_PREFIXES` /
   `NGPLUS_CARRY_FLAGS_EXACT` / `ngplus_carry_flags` /
   `start_new_game_plus`): everything found (collectibles) and
   everything the world remembers doing — historic saves, Rivers'
   orders/rulings/crackdown/recordings (`rivers_*`, `saved_*`), the
   Squad knowing Josh, caravan/convoy choices, the 1978 choice, the
   three lens flags. Progress flags (`trial2_complete`,
   `intro_complete`) drop. `epilogue.new_game_plus()` now delegates
   to `start_new_game_plus()` so the two can never drift; the
   validator checks `epilogue.kept_flags` equals the new list, and
   that NG+ keeps `rivers_*` (previously dropped — a behaviour
   change, documented in `Docs/epilogue-plan.md`).
3. **Autosave checkpoints** (`AUTOSAVE_CHECKPOINTS`, one per handoff:
   S04, B12, T2B.12, T3B.12, T4B.7, T5B.7, T6B.7, T7B.7, J17.4,
   J19.4) with `autosave_points(gs)` and `autosave_due(gs, beat)`; a
   checkpoint is a beat id, so a renamed beat fails validation
   instead of silently never firing.
4. **Save-slot validation / corruption guard**: every save now
   carries a checksum (`SAVE_VERSION` 3 → 4; a missing checksum
   means a legacy save, never corrupt). `validate_save_dict()` flags
   a newer version, unknown chapter/state, out-of-range headache,
   malformed dialogue log, and a present-but-wrong checksum.
   `from_dict()` raises on a bad checksum, so `load()` falls back to
   the .bak exactly like a corrupt file. QA cases SV-01–SV-04, all
   NOT RUN.

**Side fix (pre-existing, found while running the full mock suite):**
`mock_run.py` slice 2/3 checks still pinned the pre-sprint-8 counts
(47/25 beats, 95 Josh beats) while the slices themselves grew to
52/27 in sprint 8 — both targets failed on the clean tree. Pins
updated to 52/27 and 107 Josh beats; no slice data changed.

**Validators (all offline, no Unreal):**
- `echo_validate.py` — PASSED (incl. new `_save_deep` section).
- `intro_validate.py` — PASSED. `deepen_validate.py` / `deepen3_validate.py` /
  `deepen4_validate.py` — PASSED. `epilogue_validate.py` /
  `systems_deep_validate.py` / `hub_life_validate.py` — PASSED as
  modules (running them as scripts fails on a relative import, a
  pre-existing invocation quirk, not a regression).
- `Kit/tools/mock_run.py` — 0 failures on all targets (all, rivers,
  slice, slice2, slice3, historic, josh, trials, anchors, hub, intro,
  design, ripple, trial1).
- `audit6.py` — exit 0, **18 findings, 0 FIX, 18 notes** (same shape
  as before).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).
  Slices 1/2/3 — PASSED (53 / 52 / 27 beats).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** 594 campaign beats (unchanged — the
Rivers interludes sit outside it), **630 in the data with the 36
Rivers interludes**, 722 triggers, 47 quests, 129 dialogue beats,
**146 subtitled, 134 VO beats / 269 lines**, 42 puzzles, 16
traversal routes, 36 combat encounters, 7 weapons, 3 difficulty
modes, 78 texture keys / 18 models / 10 HDRIs. No new maps,
chapters, ripples, or assets. Playtime: +~5–10 min optional (inside
the existing completionist estimate).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 38 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); build the
office map in PIE and run RV2-01–RV2-06 / SV-01–SV-04 (all NOT RUN);
MetaHumans, Echo car, Material Instances, lighting bake, first real
screenshot. Everything in "Still needs the laptop" from §42 still
stands.

## §44 — Sprint 10 of 10: QA audit + Unreal-ready pack refresh (Nov 21, 2026)

Full audit in `Docs/qa-audit-10.md`. No new beats, maps, chapters,
ripples, or assets — this sprint fixes drift and re-pins the pack.

**The vacuous-pin bug (real, found by running the mocks, fixed
here).** `performance.STAGE_ACTORS` and `audit6.MEASURED_MOCK`
had drifted together and every check still passed, because each pin
was compared only to the other stale pin: trials 479 vs 518 live,
anchors 312 vs 333, historic 926 vs 932, design 111 vs 137 (88
dressing + 49 cameras; cameras grew 23 → 49 with the cinematics
deepening). Both pins corrected. Consequences: trials was over its
500 budget at 518 (raised 500 → 550, hub precedent) and design was
over its 120 budget at 137 (raised 120 → 150). Guard added:
`echo_validate._qa_audit_10` re-runs `Kit/tools/mock_run.py` live
for those four stages and compares the assets-existing spawned
count against `STAGE_ACTORS`; it skips with a printed note (not a
failure) when `mock_run.py` cannot be found, e.g. inside the
editor. `_performance` pins updated (historic 932/1000, new trials
518/550 and design 137/150 pins). A first version of the new QA-case
pin counted 237; the true count is 235 — `GAP-7` / `GAP-8` are gap
references in a "How" column, not case IDs.

**Stale current-state claims fixed (pin or doc, whichever was
wrong).** `Docs/UNREAL-BUILD-GUIDE.md` header / §0 / §6 / §7 / §8
(was 25 commits / 482 beats / 36 quests / 108 subtitled / 103 VO /
207 lines / 152-beat walk / 18 combat; now 38 commits / 594 beats
(630 with 36 Rivers) / 47 quests / 146 subtitled / 134 VO / 269
lines / 166-beat walk / 36 combat; hub 613 actors / budget 650;
historic H1–H15 132 beats; rivers RV1–RV5 36 beats; NPC Blueprints
6 specs; MRQ specs for all 11 cinematics, named correctly).
`Docs/GROK-HANDOFF.md` "What is done" (was 528 beats / 556 with 28
Rivers / 650 triggers / 41 quests / 120 subtitled / 108 VO / save
v3 / 10 routes / 3 OGG / 9 lenses / default ending The Erased; now
594 / 630 with 36 Rivers / 722 / 47 quests (32 hub + 15 historic)
/ 146 / 134 VO / 269 lines / save v4 / 16 routes / 10 OGG / 48 SFX
/ 12 lenses / default ending The Witness, erased still earned
alongside). `Docs/game-systems.md` walk line (152 → 166 beats,
53 + 52 + 34 + 27; 33 → 43 picks; 10 → 12 puzzles; ending The
Witness). Slice code + docs ("26 hub quests" → 32; "92 beats
spec'd" → "134 beats scripted, nothing recorded").
`audit6.py` doc-counts note (notes file now has §38 sprint 4 and
§39 sprint 5; latest §43, 594 beats — the old note claiming no
Sprints 4–5 sections and a 370-beat latest total was stale).

**Deliberately NOT fixed:** dated plan docs
(`historic-h6-h10-plan.md`, `gameplay-deep-3.md`,
`josh-arc-plan.md`, `gameplay-deep-2.md`,
`historic-h11-h15-plan.md`) still carry their at-the-time totals.
They are dated logs, not the state of record; the audit doc §3c
says so explicitly so a future audit does not "fix" them by
rewriting history.

**Validators (all offline, no Unreal):**
- `echo_validate.py` — PASSED (incl. new `_qa_audit_10` section).
- `intro_validate.py` — PASSED. `deepen_validate.py` /
  `deepen3_validate.py` / `deepen4_validate.py` — PASSED.
  `hub_life_validate.py` / `systems_deep_validate.py` — PASSED.
- `audit6.py` — exit 0, **18 findings, 0 FIX, 18 notes** (same shape).
- `Kit/tools/mock_run.py` — 0 failures on every target (all 492,
  intro 288, hub 613, josh 578, trials 518, anchors 333, historic
  932, rivers 117, design 137, slice 905, slice2 578, slice3 578,
  trial1 617, ripple 729/728).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).
  Slices 1/2/3 — PASSED (53 / 52 / 27 beats).
- `py_compile` on every touched module — clean.
- `unreal_ready.validate_unreal_ready()` — `[]` (no errors).

**Counts after this tranche:** unchanged — 594 campaign beats
(630 in the data with the 36 Rivers interludes), 722 triggers,
47 quests, 129 dialogue beats, 146 subtitled, 134 VO beats / 269
lines, 42 puzzles, 16 traversal routes, 36 combat encounters,
7 weapons, 3 difficulty modes, 78 texture keys / 18 models / 10
HDRIs. No new maps, chapters, ripples, or assets. **235 distinct
QA cases, all NOT RUN** — no PASS / FAIL result has ever been
recorded. Top 10 in-engine risks are in `Docs/qa-audit-10.md` §7.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 39 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); import the
78 assets, create the 78 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §43 still stands.

## §45 — Sprint 1 of the second 10: historic quests H16–H20 (Nov 21, 2026)

Kepler (Prague 1609), Anning (Lyme Regis 1823), Darwin (Down House
1859), Newton (Cambridge 1687), Tubman (Combahee River 1863) — same
shape as H1–H15: field rig ch. 13b, Josh, 8 beats each, intervene
`squad_knows_josh` vs distract `squad_blind`, micro-ripple on the
`.8` Return beat, never macro/fixed point, no child target (Anning
is 24 in 1823), no 1939 Germany. H20: Josh stops the Squad's agent
only; the raid is Tubman's. Dates/facts verified by web search Nov 21
before use (see `Docs/historic-h16-h20-plan.md`).

**Built:** 40 beats, 50 triggers, 5 maps/quests, 5 puzzles (Kepler
link, Anning pick, Darwin order, Newton link, Tubman pick), 5 Echoes
+ 5 field notes, 5 epilogue save flags/library lines, 5 lighting rigs
+ 5 establishing shots, 8 hub encounters (26 → 34), 5 VO beats / 10
lines, 5 time-travel anchors + micro-ripples, game-state handoffs,
dialogue effects. 5 new directional labels in `lighting.py`
(PragueSun, LymeMoon, DowneSun, CambridgeSun1687, CombaheeMoon) —
without them the new suns/moons would have counted as point lights
in the mock. Two real bugs caught by validation while wiring: the
H18 PigeonCote prop sat outside its Garden district bounds and the
SandwalkBench named a "Sandwalk" district that does not exist —
both fixed in `historic_levels.py` (bench re-districted to Garden).

**Validators:** `echo_validate.py` PASSED (all sections);
`intro_validate.py` OK; `mock_run.py` 0 failures on all + ripple,
and `mock_run.py historic` 0 failures (1227 actors, 172 beats, 212
triggers, 20 PlayerStarts, 20 DirectionalLights); `audit6.py` exit 0,
0 FIX (18 NOTE findings, same as before); `py_compile` clean on every
touched module.

**Counts after this tranche:** 634 campaign beats (670 in the data
with the 36 Rivers interludes), 772 triggers, 52 quests (32 hub +
20 historic), 134 dialogue beats, 151 subtitled, 139 VO beats / 279
lines, 47 puzzles, 16 traversal routes, 36 combat encounters,
7 weapons, 3 difficulty modes, 78 texture keys / 18 models / 10
HDRIs. Journal now shows 51 Echoes / 10 Ledger / 40 journals /
48 conversations. Historic stage mock is 1227 actors (budget 1300).
**236 distinct QA cases, all NOT RUN** — no PASS / FAIL result has
ever been recorded. Top 10 in-engine risks are in `Docs/qa-audit-10.md` §7.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 40 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); import the
78 assets, create the 78 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §43 still stands.

## §46 — Sprint 2 of the second 10: lab / FAR deepening 2 (Nov 21, 2026)

The last four 3-beat FAR chains deepened 3 → 6 beats each, plus
one new 6-beat side-lab raid chain (+18 beats): Q_HUB_RECRUIT
(two more marchers, the commander's test, the march moves),
Q_HUB_RESCUE (two more injured out, the medic's call, the plaza
remembers), Q_S3_CARAVAN (second run: road watch, the
quartermaster, counted), Q_S3_CHECKPOINT (Timeline Sight, the
guard, the papers kept), and Q_LAB_SEWER (storm drain, patrol
below, the chemist, three valves, the sample, sealed).

Correction to the brief while building: the six lab chains and
the four main FAR chains were already 6 beats each — the
genuinely short FAR chains were the four 3-beat ones above, and
the lab contribution is the new sewer chain, flagged invented
like Harbor and Campus. The remaining 3-beat chains are World
chains, short by design (one afternoon each).

**Built:** 18 beats, 22 triggers, 5 dialogue beats / 10 choice
options, 3 new checklists, 5 hub consequences (21 total), 5 VO
script entries (10 lines), 4 new subtitle speakers (FAR Medic,
FAR Quartermaster, Checkpoint Guard, Chemist) with colours.
Unlike the earlier deepenings, the five new dialogues are NOT
tone-only: every option sets a flag the present remembers. Two
options are trust-gated (`dialogue.TRUST_GATED_CHOICES`, offered
through `dialogue.available_choices(beat, raw, order,
gs.far_trust)`): RECRUIT B5 "speak" at FAR trust >= 2, RESCUE B5
"lead" at FAR trust >= 3. The gated option is always the second
one, never the only one, so a low-trust player still gets a real
choice; the validator checks both sides of each gate, and both
thresholds are reachable (max FAR trust is 19). The in-editor
director must call `available_choices` with `gs.far_trust` when
the beat is gated — that wiring is a laptop step (QA LF2-03).

**Validators:** `echo_validate.py` PASSED (incl. new
`_lab_far_deep2` section); `intro_validate.py` OK; `mock_run.py`
0 failures on all targets (all 492, hub 672); `audit6.py` exit 0,
0 FIX (18 NOTE findings, same as before); `py_compile` clean on
every touched module.

**Counts after this tranche:** 652 campaign beats (688 in the data
with the 36 Rivers interludes), 794 triggers, 53 quests (33 hub +
20 historic), 158 quest beats, 215 quest triggers, 156 subtitled,
144 VO beats / 289 lines, 47 puzzles, 16 traversal routes, 36
combat encounters, 7 weapons, 3 difficulty modes, 78 texture keys
/ 18 models / 10 HDRIs. Hub mock is 672 actors (budget raised
650 -> 750 on the established precedent — 672/650 left no
headroom for the next sprint). **242 distinct QA cases, all NOT
RUN** — no PASS / FAIL result has ever been recorded. Top 10
in-engine risks are in `Docs/qa-audit-10.md` §7.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 41 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); import the
78 assets, create the 78 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §45 still stands.

## §47 — Sprint 3 of the second 10: graphics pass 6, remaining maps (Nov 21, 2026)

Pass 5 dressed the five hero maps; this pass dresses the maps it
never touched — Trial 2, Trial 3, Trial 4, Trial 7, historic China
105 CE and Egypt c. 2650 BCE, and the FAR camp, sewers, and campus
— with 6 new textures, 2 reused materials, 3 real prop models, a
storm HDRI, and 30 more dressing items. Full detail in
`Docs/design-realism-6.md`.

**Built:** 6 new texture keys (mossy brick 2k; moss concrete,
green rusted metal, old sandstone, fresh snow, mossy stone wall
1k), 3 models (Lantern_01, WoodenChair_01,
concrete_road_barrier), 1 HDRI (approaching_storm, FAR camp),
9 lighting-polish entries, 30 dressing items across 9 maps,
8 model placements. Totals now: **84 texture keys, 21 models,
11 HDRIs** on disk in `Content/ECHO/Imported/` — 398 files,
~297 MB. `settings.SOURCED_TEXTURES` has 84 keys and the
commented `MATERIAL_OVERRIDES` lines cover all 84 — the laptop
step is now 84 Material Instances to create (was 78). LOD
guidance added for the 3 new models (lantern 2, chair 2,
barrier 1).

**The duplicate-slug find (real, fixed before commit).** Two of
the eight slugs this pass picked were already on disk since the
first assets pass (commit a975ad4) — `corrugated_iron`
(`MI_Metal_Corrugated`) and `dark_wooden_planks`
(`MI_Wood_Floor`), both base-catalogue keys. The re-downloaded
bytes were md5-identical to the tracked files, so nothing on
disk changed for those slugs; the manifest entries were restored
to their pass-1 records and the duplicate keys
(`MI_Metal_Corrugated_Iron`, `MI_Planks_Dark`) were deleted
before they ever reached a commit. They are recorded as
`graphics_detail6.REUSED_KEYS_6` instead, with measured colours
(#A9B2AE, #53493E) pinned. The validator now has a one-slug-
one-key check in `echo_validate._sourced` so this fails loudly
if it ever recurs, and `validate_graphics_detail6()` checks each
reused key is a real base-catalogue key whose assets record names
the same slug.

**Honest measurements:** mossy brick #261F0C (near-black brown,
NOT green — the moss is in the normal/rough variation);
dark planks #53493E (mid grey-brown, not very dark); old
sandstone #88683E (genuinely warm brown — fills the
warm-sandstone need pass 5 left open; the pass-3 blocks are
grey #55534A). Trial 5 and Trial 6 maps have no pass-6 dressing
of their own — they reuse the same Trial material story; a later
pass can dress them from the same catalogue.

**Validators (all offline, no Unreal):**
- `graphics_detail6.py` — 0 errors (6 keys + 2 reused, 1 HDRI,
  9 polish, 30 dressing, 8 placements).
- `echo_validate.py` — PASSED (incl. new `_graphics_detail6`
  section; `_sourced` pins 84 / 21 / 11 + unique slugs;
  `_unreal_ready` pins 84 MIs).
- `intro_validate.py` — PASSED. `assets_sourced.py` /
  `unreal_ready.py` — PASSED (84 keys, 84 missing MIs, coverage
  23/24 unchanged).
- `Kit/tools/mock_run.py` — 0 failures on all targets (all,
  intro 288, hub 672, josh 578, trials 518, anchors 333,
  historic 1227, rivers 117, design 137, slice 905, slice2 578,
  slice3 578, trial1 617, ripple).
- `audit6.py` — exit 0, **18 findings, 0 FIX, 18 notes** (same shape).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).
- `py_compile` on every touched module — clean.

**Counts after this tranche:** unchanged — 652 campaign beats
(688 in the data with the 36 Rivers interludes), 794 triggers,
53 quests, 156 subtitled, 144 VO beats / 289 lines, 47 puzzles,
16 traversal routes, 36 combat encounters, 7 weapons, 3
difficulty modes, **84 texture keys / 21 models / 11 HDRIs**.
No new beats, maps, chapters, ripples, or gameplay. **250
distinct QA cases, all NOT RUN** (242 + D6-01–D6-08) — no PASS /
FAIL result has ever been recorded.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (now 42 after this commit — the Nov 21 bundle covers
only through 80ef2d3, and its part links expire Nov 23, 07:26
UTC); import the 84 assets, create the 84 Material Instances,
build the Trial / historic / FAR / sewer / campus maps in PIE
and run D6-01–D6-08 (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §46 still stands.

## §48 — Sprint 4 of the second 10: audio deepening 2 (Nov 21, 2026)

Six more public-domain audio files on disk, six more music cues,
six more SFX events. Full detail in
`Docs/audio-menus-accessibility.md` §1 (sourced table now 16 files)
and `Docs/game-systems.md` §Audio.

**Built:** 6 new files in `Content/ECHO/Imported/Audio/Wikimedia/`,
all SHA-1 verified against the Commons API, durations measured
with ffprobe: `clock_ticking.ogg` (18.05 s, 504,069 B),
`fireworks.ogg` (102.87 s, 5,565,483 B),
`church_bells.oga` (48.20 s, 1,187,871 B — the Commons file is
.oga, kept as .oga), `rain_thunder_2.ogg` (18.90 s, 226,945 B),
`waves.ogg` (287.00 s, 17,407,459 B — lake-shore water recorded
on Lake Ontario; the largest audio file in the repo),
`rain_against_window.ogg` (81.66 s, 1,208,332 B). Totals now:
**16 sourced audio files, 23 music cues, 54 SFX events**.
`Content/ECHO/Imported/` is now ~322 MB (was ~297 MB).

**Fetch story (same as the first audio sprint, worse).** The
upload host rate-limited the shared egress IP again: one file
(`clock_ticking.ogg`) came down direct, then three direct
downloads returned 3.4 KB Wikimedia Error pages — deleted, never
committed. Five of the six came down through the Wayback Machine
mirror of the same Commons files; every SHA-1 matches the Commons
API exactly, so the bytes are the same files. No login-gated
source was attempted.

**Two files found and REJECTED, on the record.** `File:Train.ogg`
is a harmonica blues performance titled "Train", not a train
sound; `File:Siren.ogg` is a bird call mimicking a siren. Both
are public domain, neither is what its name says — neither was
downloaded. The Commons search also surfaced CC BY-SA files
(Thunder 01, church bells from Fahrafeld/Cologne/Oberlaa) that
were not used: this sprint kept the established public-domain-only
rule for sourced audio, so no attribution table was needed.

**Music cues (6):** historic (H1B.1), Rivers (RV1B.1), Trial 2
(T2B.1), march (J14.1), confrontation (J17.1), memorial (JE.7) —
each wired to its trigger beat; the validator's trigger-beat
allowlist was extended with those six real beats. **SFX (6):**
clock_tick, fireworks_burst, church_bells, storm_bed,
waves_shore, rain_window — one per new file, each naming its
beat/map. The module docstring's stale "Three audio files ARE on
disk" was corrected to sixteen. QA cases AU2-01–AU2-06 added
(256 distinct cases total now), all NOT RUN.

**Two of my own bugs caught while wiring:** the three new
`_audio` checks were first placed before `s = AU.AudioSession()`
(`UnboundLocalError` — moved below it), and the QA-case pin in
`echo_validate.py` was still 250 (moved to the measured 256).

**Validators (all offline, no Unreal):**
- `audio.validate_audio()` — 0 errors (23 cues, 54 SFX, 16 files,
  all SHA-1s match, all trigger beats real).
- `echo_validate.py` — PASSED (incl. `_audio` pins 23 / 54 / 16
  and the new session checks).
- `intro_validate.py` — PASSED. `Kit/tools/mock_run.py all` —
  **0 failures**. `audit6.py` — exit 0, **18 findings, 0 FIX,
  18 notes** (same shape).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).

**Counts after this tranche:** unchanged — 652 campaign beats
(688 in the data with the 36 Rivers interludes), 794 triggers,
53 quests, 156 subtitled, 144 VO beats / 289 lines, 47 puzzles,
16 traversal routes, 36 combat encounters, 7 weapons, 3
difficulty modes, 84 texture keys / 21 models / 11 HDRIs.
No new beats, maps, chapters, ripples, or gameplay.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The 17 MB `waves.ogg`
is the first file to trim or loop-cut if the packaged build's
audio budget bites — not a file to re-source.

**Still needs the laptop:** push all local commits from his laptop
(now 43 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); import the
6 new OGG/OGA files as SoundWaves and wire the 6 new SFX events
and 6 new music cues to their beats/maps; run AU2-01–AU2-06 in
PIE (all NOT RUN); MetaHumans, Echo car, Material Instances,
lighting bake, first real screenshot. Everything in "Still needs
the laptop" from §47 still stands.

## §49 — Sprint 5 of the second 10: combat + weapons deepening 4 (Nov 21, 2026)

Nine more combat encounters on the chapters that were still thin
(ch. 7 none, ch. 9 / 11 / 11b / 12 one each, ch. 6c Trial 3 one,
T4 / T7 none, ch. 17 one), 2 new weapons, and balance notes. Full
detail in `Docs/gameplay-deep-4.md`.

**Built:** new `combat_deep4.py` (9 encounters, same shape as
deep 3, plus a Hard ammo floor); 6 new cover points in
`combat.py` (Trial 3 banquette / podium, Trial 4 girder /
scaffold, Trial 7 desk / column — those three maps had no cover
at all); 2 new weapons in `weapons.py` (Death Squad pistol 45
dmg / 1500 cm / 8 rounds, unlock J14.4; flashlight, tool, 0 dmg
/ 1000 cm / infinite, unlock J07.2); `ENCOUNTER_BALANCE` +
`balance_note()` in `difficulty.py` (firefight and
stealth-to-firefight, 3 modes each — the firefight Hard note
states the ammo floor). QA cases CD4-01–CD4-09, WP2-01–WP2-02,
DF2-01–DF2-02 added (269 distinct cases total now), all NOT RUN.

**Two beats considered and rejected, on the record:** J12.2
("Bagged", scripted, "you cannot fight it") and J17.2 (Rivers'
suicide, a cutscene with no player action) get no encounter;
J12.1a (Dylan's whisper) and J17.2a (the lab, after the shot)
are the free beats around them, and the J17.2a encounter starts
after the shot. Both beats are in `FORBIDDEN_BEATS`, enforced
by the validator. `TAKEN_BEATS` is the union of the four earlier
modules' 35 beats, cross-checked against those modules so it
cannot drift silently.

**The Hard ammo floor is a floor, not a shooting-only win:**
4 Hard rounds vs 2 enemies (jump cars), 4 vs 3 (the deal).
With 34 dmg a pistol needs 3 hits to drop a 100 HP enemy, so a
Hard firefight is not won by shooting alone — combat.py's
Firefight rule still stands (duck / run / hide when ammo runs
out). The deep-3 "winnable on every difficulty" wording is not
repeated here, because it overstated what the ammo counts prove.

**One of my own bugs caught while wiring:** an edit swallowed
the `def mode_for(name):` line in `difficulty.py` (the
`ENCOUNTER_BALANCE` block replaced the def line, leaving its
body orphaned) — caught by `NameError: mode_for is not
defined` on the first run, the def line restored, all three
module validators green after.

**Validators (all offline, no Unreal):**
- `combat_deep4.validate_combat_deep4()` — 0 errors (9
  encounters, chapters 6c / 7 / 9 / 11 / 11b / 12 / 17 / T4 /
  T7, Hard ammo floor holds for both firefights).
- `weapons.validate_weapons()` — 0 errors (9 weapons, 6 new).
- `difficulty.validate_difficulty()` — 0 errors (3 modes,
  balance notes read back).
- `echo_validate.py` — PASSED (new `_combat_deep4` section;
  pins 45 total encounters, 9 weapons, 6 new, 2 balance-note
  kinds; QA pin 256 → 269).
- `intro_validate.py` — PASSED. `Kit/tools/mock_run.py all` —
  **0 failures**. `audit6.py` — exit 0, **18 findings, 0 FIX,
  18 notes** (same shape).
- `campaign_walk.py` — PASSED (166 beats, ending The Witness).

**Counts after this tranche:** unchanged — 652 campaign beats
(688 in the data with the 36 Rivers interludes), 794 triggers,
53 quests, 156 subtitled, 144 VO beats / 289 lines, 47 puzzles,
16 traversal routes, **45 combat encounters**, **9 weapons**,
3 difficulty modes, 84 texture keys / 21 models / 11 HDRIs.
No new beats, maps, chapters, or assets.

**Live-doc fixes along the way:** `Docs/UNREAL-BUILD-GUIDE.md`
header still said 41 commits / 237 QA cases / 36 encounters /
42 puzzles (stale since sprint 2 of the second 10) — now 44
commits / 269 cases / 45 encounters / 47 puzzles.
`Docs/GROK-HANDOFF.md` said combat 36 / weapons 7 / puzzles
42 / dialogue 129 beats / 262 options — now 45 / 9 / 47 /
139 / 282 (the dialogue counts measured by audit6 this run).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (now 44 after this commit — the Nov 21 bundle covers
only through `80ef2d3`, and its part links expire Nov 23, 07:26
UTC); build the 9 encounters in PIE and run CD4-01–CD4-09,
WP2-01–WP2-02 and DF2-01–DF2-02 (all NOT RUN); weapon
Blueprints + firing animations for the squad pistol and
flashlight, NPC perception AI, cover geometry for the 9
encounters. Everything in "Still needs the laptop" from §48
still stands.

## §50 — Sprint 6 of the second 10: Josh arc deepening 3 + epilogue lenses (Nov 21, 2026)

Twelve new Josh beats (107 → 119), 10 real dialogue choices, 3 new
ending lenses (12 → 15), 6 new walk-and-talks. Full detail in
`Docs/josh-epilogue-deep3-plan.md`.

**Built:** 12 beats in `josh_beats.py` (J07.3a, J9B.2a, J10.7a, J12.3a,
J13B.1b, J13C.1a, J14.1a, J15.2a, J16.3a, J17.3a, J18.3a, J19.2a), all
inside existing chapters/states, no new maps/ripples/fixed-point
touches; 20 `CHOICE_EFFECTS` in `dialogue.py`; 3 lenses in
`epilogue.py` (the_price / `guide_promised_medicine`, the_plan /
`told_marcher_plan`, the_doubt / `dylan_doubt_answered`), all kept by
NG+; 6 `JOSH3_` walk-and-talks in `collectibles.py`; VO script +10
beats / 20 lines (cast 44 names); subtitles +10 (166 total, 149
dialogue + 21 narration − 4 both). J13C.1a is a 3 s sight hold only —
the porch light is shown, never played.

**The ending does NOT change in this sprint — deliberate.** All three
new lens flags sit on the SECOND option of their beats, so the
full-campaign walk (first options only) keeps primary The Witness with
earned [witness, named, erased, echo, quiet_return], and the slice-3
cold walk keeps The Quiet Return with [quiet_return] only. Sprint 8
changed the default ending to The Witness; whether the sprint-8 lenses
should be gated on side-quest flags instead of main-path dialogue
picks is still Hunter's call — Cooper did not re-order or gate any
lens.

**Validators:** py_compile clean on all edited files.
`echo_validate.py` PASSED (incl. the new `_josh_deep3` section).
`intro_validate.py` OK. `deepen3_validate.py` PASSED after fixing a
second chapter-pin set in `_josh()` (ch. 16: 6→7, 17: 7→8, 10: 9→10)
that the first pass missed — the failure caught it. `campaign_walk.py`
PASSED (178 beats, ending The Witness). `mock_run.py` all targets:
0 failures (josh 614 actors). `audit6.py` PASSED with 0 FIX (18
notes, all pre-existing).

**Bugs caught while wiring:** the `echo_validate` `_performance`
check still pinned josh at (578, 700) — updated to (614, 700, True)
alongside `performance.py` / `audit6.py` (sprint-10 vacuous-pin
lesson: the three pins must move together). The QA-case pin in
`echo_validate` failed at 269 until the 12 JD3/EL3 cases were added
to `Docs/qa-playtest.md` — that is the pin working as designed.

**Counts after this tranche:** **664 campaign beats** (700 in the
data with the 36 Rivers interludes), **806 triggers**, 53 quests,
**166 subtitled, 154 VO beats / 309 lines**, **149 dialogue beats
(302 options)**, 15 ending lenses, 54 conversations, Josh 119 beats,
slice 2: 55 beats, slice 3: 30 beats, middle leg 40 beats,
full-campaign walk 178 beats, josh mock 614 actors (budget 700),
**281 QA cases, all NOT RUN**.

**Live-doc fixes along the way:** `Docs/game-systems.md` (Josh arc
119, counts 700/664/166/154/309, walk 178, VO 149+5), `Docs/campaign-walk.md`
(178 beats, picks 43→53, boundaries), `Docs/vertical-slice-2.md`
(55 beats, 13 picks, ~51 min), `Docs/vertical-slice-3.md` (30 beats,
12 picks, ~34 min), `Docs/vo-script.md` (154/309, cast 44),
`Docs/josh-arc-plan.md` (119 beats, 150 triggers), `Docs/audio-menus-accessibility.md`
(subtitles 166, narration 21 with the 4-beats-both arithmetic),
`Docs/UNREAL-BUILD-GUIDE.md` (45 commits, 664/700, walk 178, josh
614 actors), `Docs/GROK-HANDOFF.md` (664/700, 806 triggers, 149
dialogue / 302 options). Dated sections (e.g. the 634-beat block in
game-systems.md, the Sprint 3 note in qa-playtest.md) keep their
at-the-time totals per the sprint-10 rule.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. No traversal routes on
intro-Lab or historic maps (only the Josh runtime opens
`TraversalRun`s — known limitation, same as sprint 5).

**Still needs the laptop:** push all local commits from his
laptop (now 45 after this commit — the Nov 21 bundle covers
only through `80ef2d3`, and its part links expire Nov 23, 07:26
UTC); build the 12 new Josh beats in PIE and run JD3-01–JD3-06 and
EL3-01–EL3-06 (all NOT RUN); play the full-campaign walk in-engine
to confirm the ending is still The Witness on the main path and
The Quiet Return on the cold slice-3 walk; VO recording for the 10
new beats. Everything in "Still needs the laptop" from §49
still stands.

## §51 — Sprint 7 of the second 10: Trials 2–7 + anchors deepening 3 (Nov 21, 2026)

**What was built:** 12 new Trial beats (Trials 105 → 117) and 6 new
anchor beats (anchors 40 → 46), same shape as deepening 2 — a
real-choice dialogue beat, then a Sight close that reads the flag
the choice set. One pair per trial / anchor, appended after each
chapter's aftermath close (trials) or inserted just before each
return beat (anchors). Campaign 664 → **682 beats** (718 in the
data with the 36 Rivers interludes), 806 → **824 triggers**, 166 →
**175 subtitled**, 154 → **163 VO beats / 327 lines** (cast 48 →
55: Mother, Daughter, Operator, Boy, Mayor, Regular, Landlady),
149 → **158 dialogue beats / 320 options**, 47 → **49 puzzles**,
71 → 86 patrols in `patrols.py`, **293 QA cases, all NOT RUN**.

**The beats:** T2B.12e The Boy's Mother / T2B.12f The Block's New
Name (pick puzzle: the tenant, not the boy or the landlord);
T3B.12e The Donor's Daughter / T3B.12f The Plaza, at Night; T4B.7d
The Crane Operator, Again / T4B.7e The Site, After the Men Leave;
T5B.7d The Judge, Again / T5B.7e The Judge's Next Ruling (pick
puzzle: the injunction, not the appeal or the resignation); T6B.7d
The New Family's Boy / T6B.7e The House, at Dusk; T7B.7d The Mayor,
Again / T7B.7e The Podium, at Night. Anchors: A2B.7f The Regular,
Again / A2B.7g The Counter, in the Present; A3B.6f The Neighbour's
Light / A3B.6g The House, in the Present (the warning cannot stick
— fixed point proved twice over); A4B.7f The Landlady, Again /
A4B.7g The Street, in the Present. New patrols:
`trials_rooftop_watch` (T2 map), `anchors_street_cop` (A4 map).
Choices change what the present remembers, never the trial
outcome; no new ripples, shifts, micro-ripples, or fixed-point
touches; anchors stay observation-only. Trial targets remain
inventions, NOT Hunter-approved.

**Validators:** new `echo_validate._trials_anchors_deep3` section
(counts, chapter-end beats, anchor second-to-last Sight closes,
RETURN_TO unchanged, both puzzles solve right/wrong, all 9 new
choices set their flags, reads_flags produced before read, patrols
in bounds, no new shift, no anchor fixed-point/micro-ripple, all 9
new beats VO-scripted). Pins updated in echo_validate, audit6,
mock_run, deepen3_validate, deepen4_validate, performance,
puzzles (expected-keys set), editor_tools. **All green:**
echo_validate PASSED, intro_validate OK, deepen3_validate PASSED
(117 beats), deepen4_validate PASSED (46 beats), mock_run all
0 failures, audit6 0 FIX / 18 notes, campaign_walk 178 beats,
ending The Witness (unchanged — the new beats are not on the
walk's path).

**Two real budget moves, measured live:** trials mock 518 → 554
actors (budget 550 → 600), anchors 333 → 351 (budget 350 → 400).
`_qa_audit_10`'s live re-run caught both — the pins had not
drifted, the stages had outgrown them. Budget follows the measured
count (hub precedent). **Two script fixes while building:** the
`/tmp/deep3_edits.py` T3 anchor assumed T3B.12d had a
`reads_flags` line it does not have (anchor is the beat block's
end instead), and the VO cast was 48 names, not 44 — the sprint-7
plan's "44 → 51" was stale; the true move is 48 → 55.

**Live-doc fixes along the way:** `Docs/game-systems.md` (682/718,
824 triggers, 175/163/327, 158 dialogue + 5 barks), `Docs/qa-playtest.md`
(682, Trials 117, Anchors 46, TD3/AD3 cases), `Docs/UNREAL-BUILD-GUIDE.md`
(46 commits, 682/718, 49 puzzles, Trials 117, VO 163/327),
`Docs/GROK-HANDOFF.md` (682/718, 824 triggers, 158 dialogue /
320 options), `Docs/vo-script.md` (cast 55), `Docs/josh-epilogue-deep3-plan.md`
(682/718, 824 triggers, 175/163/327), `Docs/audio-menus-accessibility.md`
(subtitles 175, 158 dialogue beats). New `Docs/trials-anchors-deep3-plan.md`.
Dated sections keep their at-the-time totals per the sprint-10
rule — notably the deepening-2 section in `Docs/trials-plan.md`
still says "71 patrols"; the live total is 86.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (now 46 after this commit — the Nov 21 bundle covers
only through `80ef2d3`, and its part links expire Nov 23, 07:26
UTC); build the 18 new beats in PIE and run TD3-01–TD3-06 and
AD3-01–AD3-06 (all NOT RUN); VO recording for the 9 new beats.
Everything in "Still needs the laptop" from §50 still stands.

## §52 — Sprint 8 of the second 10: hub deepening 3 (Nov 21, 2026)

Six new hub quests, one per timeline era, each 6 beats in the
deepened-lab shape (walk → checklist of 2 → hold/sight → stealth
hold → dialogue → walk close with a hub consequence):
Q_S0_BANNERS (sign painter, Downtown plaza), Q_S1_MARKET
(stallholder, Riverside market), Q_S2_BRIDGE (bridge keeper,
Harbor bridge), Q_S3_WIRE (FAR wire-runner, Riverside wall, FAR
trust +1), Q_S4_SHOP (shopkeeper, Riverside corner shop, Timeline
Sight on the shop in S2 — looking only), Q_S5_ARCHIVE (archivist,
Riverside archive). 42 new triggers, 6 new dialogue beats, 6 new
hub consequences. All givers fictional Lakemont residents; no
fixed point, no new real person, no timeline move.

**Deliberate difference from hub deepening 2:** the six new B5
dialogues are NOT tone-only — every option sets a flag the present
remembers (12 `CHOICE_EFFECTS` entries with follow-up lines), like
the lab / FAR deepening 2 dialogues. Max FAR trust is now 20
(Q_S3_WIRE, chain FAR, +1); the trust-gated thresholds (RECRUIT
2, RESCUE 3) are unchanged and still reachable.

Eight new ambient encounters, one per era (painter S0, market
crier S1, ferry singer S1a, bridge lamp S2, radio listener S3,
night watch S3a, reader S4, returner S5); 42 total, once per
state, no quest, no timeline move, no FAR trust. No new
AMBIENT_NPCS roster entries (roster stays 7, same as hub2).
Twelve new collectibles (`HUB3_`): 4 Echoes, 4 field notes
(chapter unlocks P / 7 / 12 / E), 4 walk-and-talks; conversation
states avoid S1 (the `_collectibles` S1 list is pinned exactly).

**Counts after this sprint:** campaign **718 beats** (754 in the
data with the 36 Rivers interludes), **866 triggers**, **59
quests** (39 hub + 20 historic), **194 quest beats**, **257 quest
triggers**, **164 dialogue beats / 332 options**, **181
subtitled**, **169 VO beats / 339 lines** (all scripted, none
recorded; cast 55 → 61), **42 ambient encounters**, journal **55
Echoes / 10 Ledger / 44 journals / 58 conversations**. Hub mock
**786 actors** (measured live with `mock_run.py hub`, 0 failures;
672 + 42 triggers + 36 beat notes + 36 checkpoint TargetPoints),
budget 750 → 850. QA cases HD3-01–HD3-06, all NOT RUN; 299
distinct QA cases total, all NOT RUN. Full-campaign walk still
178 beats, ending The Witness (hub quests are not on the main
path).

**Real bugs caught while building (all fixed before commit):**
(1) The build script's BEATS anchor consumed the
Q_S5_LIBRARY.B6 checkpoint line and re-appended it after the new
block — py_compile failed; the checkpoint line was put back where
it belongs. (2) `collectibles.py` HUB3 lists used a bare
`HUB_MAP` that does not exist in that module — the file uses
`QB.MAP_HUB`. (3) HUB3 journal unlocks were quest ids, which
`read_journal` treats as chapters and locks forever — changed to
chapter unlocks P / 7 / 12 / E, like the HUB2 notes. (4) The
ambient encounters were first written in a made-up schema
(`state` / `location` / `text`); the real schema is
`district` / `states` / `npc` / `centre` (z=120) / `lines` (≥2)
 / `outcome` / `once_per_state` / `note` — rewritten. (5) The
VO entries were first written as tuples; `VO_SCRIPT` entries are
dicts with `line_id` / `speaker` / `text` / `direction` /
`status`, and the six new speakers had to join `VO_SPEAKERS` —
rewritten. (6) `echo_validate._collectibles` assumed no
conversation is available in S0; the new S0-only painter talk
breaks that — the check now pins exactly
`["hub3_talk_painter"]` in S0. (7) The CONVERSATIONS pin lives
in two sections (`_hub_life` and `_collectibles`); both moved
54 → 58. (8) `menus.journal_pages()` and its `validate_menus`
counts built the Journal from the HUB2 lists but not the HUB3
lists — audit6 caught it (51 Echoes / 40 journals instead of
55 / 44); both now include `HUB3_ECHOES` / `HUB3_JOURNALS`.

**Live-doc fixes along the way:** `Docs/game-systems.md`
(718/754, 866 triggers, 181/169/339, 164 dialogue + 5 barks,
journal 55/44/58, max FAR trust 20, both "Campaign total is now"
blocks), `Docs/qa-playtest.md` (718, 59 quests, 194 quest beats,
H-10 encounters 42, HD3 cases), `Docs/UNREAL-BUILD-GUIDE.md`
(47 commits, 718/754, VO 169/339, hub mock 786),
`Docs/GROK-HANDOFF.md` (718/754, 866 triggers, 164 dialogue /
332 options, hub quests 194, anchors 46),
`Docs/vo-script.md` (169 beats / 339 lines, Side quests row 32
beats / 64 lines), `Docs/audio-menus-accessibility.md`
(subtitles 181, 164 dialogue beats). New
`Docs/hub-deep-3-plan.md`. Dated plan docs keep their
at-the-time totals per the sprint-10 rule — notably
`Docs/josh-epilogue-deep3-plan.md` still says 682 (its own
sprint), and `Docs/UNREAL-BUILD-GUIDE.md`'s mock_run line still
says trials 518 / anchors 333 (live 554 / 351) — a known
doc-drift item for a later audit pass.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (now 47 after this commit — the Nov 21 bundle covers
only through `80ef2d3`, and its part links expire Nov 23, 07:26
UTC); build the 36 new beats in PIE on `L_Hub_Lakemont` and run
HD3-01–HD3-06 (all NOT RUN); VO recording for the 6 new beats.
Everything in "Still needs the laptop" from §51 still stands.

## §53 — Sprint 9 of the second 10: Rivers interludes + save deepening 2 (Nov 21, 2026)

RV6 "The Last Order" (8 beats, Rivers 36 → 44) + 4 new save-system
features (SAVE_VERSION 4 → 5). No new map, no new assets.

**RV6** (after Josh ch. 17, S4, `L_Rivers_Office`): RV6B.1 arrival
(objective), RV6B.2 wall map (Sight, 3 s hold), RV6B.3 disband the
Squad / keep them (dialogue, real choice →
`rivers_disbanded_squad` / `rivers_kept_squad`), RV6B.4 The Posts
(link puzzle, new `RIVERS_POSTS` / `RIVERS_POST_TASKS` — the decoy
is the loud main-street post, the plan is quiet like RV1B.4),
RV6B.5 tell the truth / keep the lie (dialogue, real choice →
`rivers_told_truth` / `rivers_kept_lie`), RV6B.6 crackdown order on
the wall (Sight, reads `rivers_signed_crackdown`), RV6B.7 Recording
Five (`rivers_recording_5`), RV6B.8 return to ch. 17 on
`L_Josh_Campus`. Same rules as RV1–RV5, validator-enforced: board-
room decision only, the disbanding is a signature never a scene,
the sweep never staged, no timeline move, no micro-ripple, no
fixed-point touch, `isabella_death` absent. Wiring: `rivers_beats`
(beats/triggers/DIALOGUE/BEAT_EFFECTS/RECORDINGS/CHAPTERS/UNLOCKS/
RETURN_MAP), `dialogue.py` CHOICE_EFFECTS +4, `puzzles.py` (RV6B.4
+ the `RIVERS_POSTS` datasets), `lighting.py` BEAT_LIGHTS +3 (same
intensities as the RV5 set), `vo_script.py` +2 beats / 4 lines
(Rivers), `rivers_runtime.py` (CHAPTER_ORDER + RV6, CHAPTER_NAMES
+ "The Last Order", recording list + RV6B.7). All five new
`rivers_*` flags are NG+ carry flags via the `rivers_` prefix.

**Save deepening 2** (all in `game_state.py`, menus delegate):
(1) Named save slots — `SAVE_SLOTS` (slot_1/2/3 + autosave),
`SLOT_FILENAMES`, `save_to_slot` / `load_from_slot` /
`slot_summary_file`; an unknown slot raises ValueError on both
sides; an empty slot reads as None; a corrupt slot file reports
`valid: False` with its validation errors and never loads.
`menus.py`'s old local slot copies are gone — it delegates.
(2) Backup rotation — `BACKUP_KEEP = 3`, `rotate_backups(path)`
(.bak1 → .bak2, .bak → .bak1, old save → .bak) on every `save()`;
`load()` falls back through .bak, .bak1, .bak2. A failed rotation
never raises. (3) Playtime tracking — `playtime_seconds` (0.0 new,
"unknown" on a v4 save), `record_playtime(seconds)` ignores
negative/non-numeric input, round-tripped in to_dict/from_dict,
validated (negative fails), shown in the slot summary.
(4) Rivers autosave checkpoints — `AUTOSAVE_CHECKPOINTS_RIVERS`,
one per interlude on its return beat (RV1B.7 … RV6B.8); a separate
dict because interlude chapters are never campaign chapters and
must never reach CHAPTER_MAP or chapter select; `autosave_due()`
checks both dicts, `autosave_points()` lists campaign first, then
interludes in order.

**Real bugs caught while building (all fixed before commit):**
(1) My first validator draft checked the new flags against
`NGPLUS_CARRY_FLAGS_EXACT` — rivers flags are carried by the
`rivers_` prefix, not the exact list, so the check would have
failed for every rivers flag, old and new. Rewrote it to run the
real `ngplus_carry_flags()` on a GameState holding the five flags.
(2) The `puzzles.py` self-check set literal was missing `RV6B.4`
(the error-message string had it, the set did not) — added it.
(3) `echo_validate._puzzles` pinned 49 puzzles — now 50.
(4) `audit6._doc_counts` verifies doc claims against measured
values, so the 181/169/164 claims in game-systems.md,
qa-playtest.md (HD3-06 row), audio-menus-accessibility.md and
editor_tools.py all had to move to 183/171/166 together with the
docs themselves — six claim entries in audit6, plus the
editor_tools string.

**Pins moved:** echo_validate `_rivers` (44 beats, RV6 chapter/
unlock/return/reads/choices/puzzle/recording/NG+ checks, RV6B.4
solve + decoy-reject, chapter_reached RV6 boundary),
`_save_deep` (slot agreement + round-trip for all 4 slots,
unknown-slot raises, empty slot None, backup rotation + fallback
chain, playtime record/validate/round-trip, v4 legacy load,
6 Rivers autosave checkpoints), `_vo_script` 169/339 → 171/343,
`_accessibility` 181 → 183 subtitled, `_qa_audit_10` 299 → 309
QA cases. audit6 MEASURED_MOCK rivers 117 → 133, rivers NOTE
36/36 → 44/44, doc-count claims 181/169/164 → 183/171/166.
performance `L_Rivers_Office` 117 → 133 actors, budget 120 → 150
(hub precedent; stage budget was already 150). mock_run
`_rivers_checks` 36 → 44 beats, 22 → 30 office beats
(RV1+RV2+RV5+RV6).

**Live-doc fixes along the way:** `Docs/game-systems.md`
(762 in the data with 44 Rivers, 874 triggers, 183/171/343, 166
dialogue + 5 barks, save v5 + slots/rotation/playtime/Rivers
autosaves, both "Campaign total is now" blocks),
`Docs/rivers-plan.md` (six interludes, 44/44, 7 dialogue, 5
puzzles, new deepening-2 section), `Docs/vo-script.md` (171 beats
/ 343 lines, Rivers row 7 beats / 14 lines, +2 Rivers beats in the
scripted-in paragraph), `Docs/audio-menus-accessibility.md`
(subtitles 183, 166 dialogue beats), `Docs/qa-playtest.md`
(RV3-01–RV3-06, SV2-01–SV2-04, save header v5, HD3-06 row
171/343). New `Docs/rivers-save-deep2-plan.md`. Dated plan docs
keep their at-the-time totals per the sprint-10 rule — notably
`Docs/UNREAL-BUILD-GUIDE.md` and `Docs/GROK-HANDOFF.md` still
carry the pre-sprint totals (718/754, 866 triggers, 181/169/339,
164 dialogue, 49 puzzles, save v4); a refresh pass is due in
sprint 10 (QA audit), same as the first 10.

**Totals now:** 762 beats in the data (718 campaign + 44 Rivers),
874 triggers, 59 quests, 166 dialogue beats / 336 options, 183
subtitled, 171 VO beats / 343 lines (scripted, none recorded),
50 puzzles, 309 distinct QA cases (all NOT RUN), save v5, office
mock 133 actors (budget 150).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (now 48 after this commit — the Nov 21 bundle covers only
through `80ef2d3`, and its part links expire Nov 23, 07:26 UTC);
build the `rivers` stage in PIE on `L_Rivers_Office` and run
RV3-01–RV3-06 + SV2-01–SV2-04 (all NOT RUN); the directors must
call `record_playtime()` on save and the slot screens are not
built as UMG widgets yet (the slot contract is code); VO
recording for the 2 new beats. Everything in "Still needs the
laptop" from §52 still stands.

## §54 — Sprint 10 of the second 10: QA audit + Unreal-ready pack refresh (Nov 21, 2026)

Full audit in `Docs/qa-audit-11.md`. No new beats, maps, chapters,
ripples, or assets — this sprint fixes drift and re-pins the pack,
same shape as sprint 10 of the first 10 (§44).

**Two real findings on the first run of this audit, both from
sprint 9 (RV6 + save deepening 2) moving numbers without moving
every pin that names them:**
1. **Rivers stage mock drift — the vacuous-pin pattern again.**
   Live `mock_run.py rivers` measured **142 actors**, but
   `performance.STAGE_ACTORS["rivers"]` and
   `audit6.MEASURED_MOCK["rivers"]` both said **133**, so every
   check passed while the live count disagreed. The 133 was the
   office-*map* row in `performance.MAP_BUDGET`, not the stage
   count — sprint 9 pinned the wrong number. Verified against the
   sprint-8 tree in a throwaway worktree (`git worktree add
   /tmp/echo-sprint8 1015d1d`, removed after): rivers stage mock
   was 117 at `1015d1d`, matching the then-pin; RV6 added 25 stage
   actors (117 → 142: 8 notes + 8 triggers + 8 checkpoint
   TargetPoints + 1 mesh). Fixed: `STAGE_ACTORS["rivers"]`,
   `MEASURED_MOCK["rivers"]`, and the `L_Rivers_Office` budget row
   all re-pinned to **142** (budget 150 still holds; rivers is now
   the closest call in the pack at 142/150). Lesson recorded in the
   audit doc §8: the rivers stage builds exactly one map
   (`L_Rivers_Office`), so its stage count and its map row must
   agree; sprint 9 pinned the map row to a number that was
   neither.
2. **audit6 reported 1 FIX** (19 findings, 1 fix-needed, 18
   notes): `NON_CHAPTER_MAP_CHAPTERS` listed RV1–RV5 but not
   **RV6**, so the handoffs check flagged every anchor / historic
   / rivers chapter as "outside CHAPTER_MAP". Fixed: RV6 added to
   the set. Audit6 is back to **18 findings, 0 FIX, 18 notes**.

**Guard added:** `echo_validate._qa_audit_11` re-runs
`Kit/tools/mock_run.py` live for **every** stage in
`performance.STAGE_ACTORS` (intro, hub, josh, trials, anchors,
design, all, historic, trial1, rivers) and compares the
assets-existing spawned-actor count against the pin, plus a
within-budget check per stage. Audit 10's guard covered only the
four stages that had drifted then — rivers drifted in a stage it
did not cover, so the guard is now all-stages. Skips with a
printed note (not a failure) when `mock_run.py` cannot be found.

**Stale current-state claims fixed:** `Docs/UNREAL-BUILD-GUIDE.md`
(header / §0 / §6 / §7 / §8: 47 commits → 48, 754 with 36 Rivers
→ 762 with 44 Rivers, 181/169/339 → 183/171/343, 49 puzzles →
50, 269 QA cases → 309, hub 672/750 → 786/850, trials 518 →
554, anchors 333 → 351, rivers 117 → 142, hub "heaviest map
(499 actors, budget 550)" → 786/850, rivers row RV1–RV5 36 beats
→ RV1–RV6 44 beats, hub row 32 → 39 hub quests, anchors row 40
→ 46 beats, audit reference qa-audit-10 → qa-audit-11);
`Docs/GROK-HANDOFF.md` "What is done" (866 triggers → 874, save
v4 → v5 with named slots / backup rotation / playtime / Rivers
autosaves, 164 dialogue / 332 options → 166/336, 49 puzzles →
50, 71 patrols → 86, 12 lenses → 15, 10 OGG / 48 SFX → 16 files
/ 54 SFX / 23 music cues, 237 QA cases → 309, qa-audit-10 →
qa-audit-11); `editor_tools.py` checklist strings (anchors step
"44 beats" → **57 beats**: 46 anchor + 11 rescue beats on the 5
anchor/rescue maps — the 44 was 33 + 11 from before the
deepening passes; menus+audio step "3 audio files on disk" →
**16 audio files on disk**); `audit6.py` doc-counts note
(latest section §52 → §54). QA-case pin verified, not moved:
the validator's regex count of `Docs/qa-playtest.md` is **309
distinct case ids**, matching the pin.

**Deliberately NOT fixed:** dated plan docs still carry their
at-the-time totals (see audit doc §3c for the list). They are
dated logs, not the state of record; the audit doc says so
explicitly so a future audit does not "fix" them by rewriting
history.

**Validators (all offline, no Unreal):**
- `echo_validate.py` — PASSED (incl. new `_qa_audit_11` section).
- `intro_validate.py` — PASSED. `deepen_validate.py` /
  `deepen3_validate.py` / `deepen4_validate.py` — PASSED.
  `hub_life_validate.py` / `systems_deep_validate.py` — PASSED.
- `audit6.py` — exit 0, **18 findings, 0 FIX, 18 notes** (same shape as before, after the RV6 fix).
- `Kit/tools/mock_run.py` — 0 failures on every target (all 492,
  intro 288, hub 786, josh 614, trials 554, anchors 351, historic
  1227, rivers 142, design 137, slice 905, slice2 614, slice3 614,
  trial1 617, ripple 729/728).
- `campaign_walk.py` — PASSED (178 beats, 53 picks, 12 puzzles, ending The Witness).
  Slices 1/2/3 — PASSED (53 / 55 / 30 beats).
- `py_compile` on every touched module — clean.
- `unreal_ready.validate_unreal_ready()` — `[]` (no errors).

**Counts after this tranche:** unchanged — 718 campaign beats
(762 in the data with the 44 Rivers interludes), 874 triggers,
59 quests, 166 dialogue beats / 336 options, 183 subtitled, 171
VO beats / 343 lines, 50 puzzles, 16 traversal routes, 45 combat
encounters, 9 weapons, 3 difficulty modes, 84 texture keys / 21
models / 11 HDRIs. No new maps, chapters, ripples, or assets.
**309 distinct QA cases, all NOT RUN** — no PASS / FAIL result
has ever been recorded. Top 10 in-engine risks are in
`Docs/qa-audit-11.md` §7.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 49 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC); import the
84 assets, create the 84 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §53 still stands.

## §55 — Sprint 1 of the third 10: historic quests H21–H25 (Nov 22, 2026)

Copernicus (Frombork 1543), Mendel (Brno 1865), Pasteur (Paris
1885), Goodall (Gombe 1960), Carson (Silver Spring 1962). Same shape
as H1–H20: field rig ch. 13b, Josh, 8 beats each, intervene
`squad_knows_josh` vs distract `squad_blind`, micro-ripple only,
never macro/fixed point, no child target (Meister is 9 and is never
a target, never in danger on screen), no 1939 Germany. Dates/facts
checked by web search before use; full plan in
`Docs/historic-h21-h25-plan.md`. 5 greybox maps, 5 quests, 40 beats,
50 triggers, 5 puzzles (link/order/pick/link/order), 5 Echoes + 5
field notes, 5 epilogue save flags (seeded walk now earns 25 library
lines), 8 new hub ambient encounters (42 → 50), 5 VO beats / 10 lines.

Bugs found and fixed before commit (all caught by the validators or
by `py_compile`, none shipped): the build script's `ins` helper was
not idempotent — the anchor survives insertion, so re-running it
duplicated blocks; recovered by resetting the tree to `f0c438e` and
re-running a fixed script once (`/tmp/build_final.py`, which now
checks text presence first and is reproducible from a clean tree).
`epilogue.py` names landed after the dict's closing `}`; the
`historic_levels.py` PROPS anchor split the H20 block (anchor was
only its first line). `Q_HIST_PARIS` collided with H9's quest id →
`Q_HIST_PARIS1885`. H23's hold trigger `TRG_H23_Vial` collided with
its puzzle trigger — a dict dedupe swallowed one, hiding a
TriggerBox; renamed `TRG_H23_Hold`, live historic mock 1521 → 1522,
pin follows the live count (audit 11 guard). H24/H25 prop districts
were swapped against their coordinates. `echo_validate._quests`
`_hist_ch`, `audit6._HIST_MAP`, and `time_travel`'s anchor-map
allowlist all needed the five new entries.

Validator results (all green): `echo_validate.py` PASSED (all
sections, campaign walk 178 beats ending The Witness, slices 1/2/3);
`intro_validate.py` OK (33 beats, 39 triggers, 64 quests);
`Kit/tools/mock_run.py` 0 failures on every target (historic 1522
actors: 636 StaticMesh, 312 TargetPoint, 262 TriggerBox, 212 Note,
50 PointLight, 25 PlayerStart, 25 DirectionalLight; 212 beats, 262
triggers, 25 maps); `audit6.py` exit 0, 0 FIX / 18 notes;
`py_compile` clean.

**Counts after this tranche:** 758 campaign beats (802 in the data
with the 44 Rivers interludes), 924 triggers, 64 quests (39 hub +
25 historic), 171 dialogue beats / 346 options, 188 subtitled, 176
VO beats / 353 lines, 55 puzzles, 16 traversal routes, 45 combat
encounters, 9 weapons, 3 difficulty modes, 84 texture keys / 21
models / 11 HDRIs. Journal 60 Echoes / 10 Ledger / 49 journals /
58 conversations. Historic stage mock 1522 actors (budget 1600).
**310 distinct QA cases, all NOT RUN** — no PASS / FAIL result has
ever been recorded. Top 10 in-engine risks are in
`Docs/qa-audit-11.md` §7 (a fresh audit is due after the third batch).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. The default ending is
unchanged (The Witness, per §42 — no lenses re-ordered or gated).

**Still needs the laptop:** push all local commits from his laptop
(now 50 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle
is due after the third batch, per Hunter Nov 22); import the
84 assets, create the 84 Material Instances, build slice 1 first
and run VS-01–VS-12 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §54 still stands.

## §56 — Sprint 2 of the third 10: graphics pass 7, H21–H25 + Trial 5/6 (Nov 22, 2026)

Pass 5 dressed the five hero maps; pass 6 dressed Trial 2/3/4/7,
China 105, Egypt 2650, FAR, sewers, campus. This pass dresses the
maps neither touched — the five new H21–H25 historic maps (Frombork
1543, Brno 1865, Paris 1885, Gombe 1960, Silver Spring 1962) plus
Trial 5 (courthouse) and Trial 6 (family home), which still reused
the same Trial material story with no dressing of their own. Full
detail in `Docs/design-realism-7.md`.

**Built:** 6 new texture keys (castle brick 2k; farm soil, long
white tiles, forest floor, dark panelled wood, old linoleum 1k),
3 models (vintage_microscope, seadogs_compass, Television_01),
1 HDRI (rainforest_trail, Gombe), 7 lighting-polish entries,
30 dressing items across 7 maps, 6 model placements. Totals now:
**90 texture keys, 24 models, 12 HDRIs** on disk in
`Content/ECHO/Imported/` — 430 files, ~345 MB. `settings.SOURCED_TEXTURES`
has 90 keys and the commented `MATERIAL_OVERRIDES` lines cover all
90 — the laptop step is now 90 Material Instances to create (was
84). LOD guidance added for the 3 new models (microscope 2,
compass 2, television 2).

**No reused keys this pass.** All six slugs were checked against
the on-disk catalogue before download and none was already sourced
— the one-slug-one-key check in `echo_validate._sourced` still
guards it (90 keys, 90 slugs).

**Honest measurements:** dark panelled wood #291511 — genuinely
very dark brown, and it **fills the dark-wood need pass 5 left
open** (`MI_Walnut_Black` is pale tan #AB947E); forest floor
#A07F57 — dry leaf-litter brown, NOT green (the green jungle floor
need stays open); long white tiles #CDC6B5 — warm cream, NOT
clinical white. Castle brick #87785D is genuinely warm mid-brown;
farm soil #573F27 dark brown; old linoleum #B0834F warm ochre.

**Validators (all offline, no Unreal):**
- `graphics_detail7.py` — 0 errors (6 keys + 1 HDRI, 7 polish,
  30 dressing, 6 placements).
- `echo_validate.py` — PASSED (incl. new `_graphics_detail7`
  section; `_sourced` pins 90 / 24 / 12; `_unreal_ready` pins 90
  MIs; QA pin moved 310 → 318).
- `intro_validate.py` — PASSED. `assets_sourced.py` /
  `unreal_ready.py` — PASSED (90 keys, 90 missing MIs, coverage
  23/24 unchanged).
- `Kit/tools/mock_run.py` — 0 failures on all targets.
- `audit6.py` — exit 0, **18 findings, 0 FIX, 18 notes** (same shape).
- `campaign_walk.py` — PASSED (178 beats, ending The Witness).
- `deepen_validate` / `deepen3_validate` / `deepen4_validate` —
  all PASSED. `py_compile` on every touched module — clean.

**Counts after this tranche:** unchanged — 758 campaign beats
(802 in the data with the 44 Rivers interludes), 924 triggers,
64 quests, 188 subtitled, 176 VO beats / 353 lines, 55 puzzles,
16 traversal routes, 45 combat encounters, 9 weapons, 3
difficulty modes, **90 texture keys / 24 models / 12 HDRIs**.
No new beats, maps, chapters, ripples, or gameplay. **318
distinct QA cases, all NOT RUN** (310 + D7-01–D7-08) — no PASS /
FAIL result has ever been recorded.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (now 51 after this commit — the Nov 21 bundle covers
only through 80ef2d3, and its part links expire Nov 23, 07:26
UTC; a fresh bundle is due after the third batch, per Hunter
Nov 22); import the 90 assets, create the 90 Material
Instances, build the seven newly dressed maps in PIE and run
D7-01–D7-08 (all NOT RUN); MetaHumans, Echo car, Material
Instances, lighting bake, first real screenshot. Everything in
"Still needs the laptop" from §55 still stands.

## §57 — Sprint 3 of the third 10: audio deepening 3 (Nov 22, 2026)

The H21–H25 historic maps had no sound of their own, the sewers had
no water, Miami High had no bell, Rivers' office had no typing, and
the hub had no night bed. This pass fills those six gaps with six
new public-domain files, six new SFX events, and six new music cues.

**Built:** 6 new files on disk in `Content/ECHO/Imported/Audio/Wikimedia/`
(all Wikimedia Commons, public domain, SHA-1 verified against the
Commons API, durations ffprobe-measured):
- `water_trickling.ogg` (4.77 MB, 96.29 s) — File:Water flowing
  pouring trickling.ogg (stephan, PDSounds) — sewer trickle, J11.3 /
  Q_LAB_SEWER. The longest water bed after waves.
- `school_bell.ogg` (338 KB, 20.40 s) — File:Old school bell 1.ogg
  (ezwa, PDSounds 688) — Miami High hallway, J18.1.
- `keyboard_typing.ogg` (1.62 MB, 83.72 s) — File:Computer keyboard.ogg
  (russiandoll, PDSounds 555) — fast copy-typing, Rivers' office RV1B.1.
- `rainforest_walk.ogg` (460 KB, 30.51 s) — File:Walk in the rainforest.ogg
  (ezwa, PDSounds 703) — rainforest walk with birdsong, Gombe H24B.1.
- `forest_ambience.ogg` (3.47 MB, 123.43 s) — File:20090610 0 ambience.ogg
  (nille, PDSounds 707) — forest ambience, birds / crow / wind,
  Frombork H21B.1 + Brno H22B.1. The longest historic bed.
- `country_night.ogg` (415 KB, 33.83 s) — File:Country night noise.ogg
  (hc, PDSounds 561) — night village ambience, hub after dark + S3a
  candlelit room (J13C.1).

Fetch story, same as the first two audio sprints: upload.wikimedia.org
rate-limited the shared egress IP, so all six came down through the
Wayback Machine mirror of the same Commons files — the SHA-1s match
the Commons API exactly, so the bytes are the same files. Durations
are ffprobe on the files as downloaded; the PDSounds mp3 metadata
disagrees by a few seconds on two of them (the ogg on Commons is the
file here). **One file found and REJECTED, on the record:**
File:Bones breaking wood fire ice crackling.ogg is a composite of
bone-breaking, wood, fire and ice sounds — using it as a "fire
crackle" would put bone-breaking sounds in the game. Public domain,
not in the repo (QA AU3-06 guards it). Two more near-misses, also
not used: File:En-us-birdsong.oga is a spoken pronunciation of the
word "birdsong", not birdsong; the CC0 `Howling wind.ogg` was passed
over because the repo's sourced-audio rule is public-domain-only and
the validator pins the licence string.

**Systems:** 6 new SFX events in `audio.py` (sewer_trickle,
school_bell, keyboard_typing, rainforest_birds, forest_wind,
night_village), each naming its beat / map; 6 new music cues
(copernicus H21B.1, mendel H22B.1, pasteur H23B.1, goodall H24B.1,
carson H25B.1, courthouse T5B.1) — one per H21–H25 quest plus Trial 5.
**Plus one extra event, on the record:** `footstep_leaves` (SFX
events 54 → 61, not 60) — the five new historic maps needed
footstep surfaces and no existing event fit a forest floor, so Gombe
and Silver Spring get a leaf-litter event with no file sourced yet
(to-pull in SOUND_CATALOGUE). Frombork + Brno are concrete (stone
tower, monastery paths), Paris lab is metal. Totals now: **29 music
cues, 61 SFX events, 22 sourced audio files, 45.3 MB total audio**
(largest single file still waves.ogg, 17.4 MB; largest new file 4.8 MB
— no new file over the 15 MB trim flag).

**Validators (all offline, no Unreal):**
- `echo_validate.py` — PASSED (pins moved 23 → 29 cues, 54 → 61 SFX,
  16 → 22 files, QA 318 → 324; new session checks: copernicus starts
  at H21B.1, courthouse at T5B.1, school_bell is sfx priority 3,
  Gombe footstep is leaves).
- `audio.validate_audio()` — no errors (22 files on disk, every SHA-1
  matching the Commons API).
- `intro_validate.py` — PASSED. `Kit/tools/mock_run.py` — 0 failures
  on all targets. `audit6.py` — exit 0, **18 findings, 0 FIX,
  18 notes** (same shape). `campaign_walk.py` — PASSED (178 beats,
  ending The Witness). `deepen_validate` / `deepen3_validate` /
  `deepen4_validate` — all PASSED. `py_compile` clean.
- QA cases AU3-01–AU3-06 added, all NOT RUN — **324 distinct QA
  cases, all NOT RUN**.

**Counts after this tranche:** unchanged gameplay — 758 campaign beats
(802 in the data with the 44 Rivers interludes), 924 triggers,
64 quests, 188 subtitled, 176 VO beats / 353 lines, 55 puzzles,
16 traversal routes, 45 combat encounters, 9 weapons, 3 difficulty
modes, 90 texture keys / 24 models / 12 HDRIs, `Imported/` ~355 MB.
No new beats, maps, chapters, ripples, or gameplay.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(now 52 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle
is due after the third batch, per Hunter Nov 22); import the 22 audio
files as SoundWaves, build the 6 audio Blueprints per
`audio.AUDIO_BLUEPRINTS`, and run AU3-01–AU3-06 in PIE (all NOT RUN);
MetaHumans, Echo car, Material Instances, lighting bake, first real
screenshot. Everything in "Still needs the laptop" from §56 still
stands.

## §58 — Sprint 4 of the third 10: combat + weapons deepening 5 (Nov 22, 2026)

The five new historic quests had no combat at all, Trial 5 and Trial 6
had none, and ch. 13b and ch. 18 were still thin. This pass adds 9
encounters, 2 weapons, a stealth balance kind, and 14 cover points.

**Built:** new `Content/Python/echo_kit/combat_deep5.py` — 9 encounters
(5 historic .4 puzzle-beat stealth overlays, T5B.3 stealth-to-firefight
with Rivers' pistol, T6B.3 hold overlay, J13B.1 rig theft, J18.2
shoplift), same shape as combat_deep4 (`cover`, `detection`,
`checkpoint`, `tuned()`, `validate_combat_deep5()`). First combat
module to index the historic beat table — historic chapters H21–H25
are not in CHAPTER_MAP (field-rig chapters, like the anchors;
`audit6.NON_CHAPTER_MAP_CHAPTERS` already lists them), so the
validator allows a chapter in CHAPTER_MAP or in the historic
registry. `STEALTH_BEATS` guards the H21–H25 .6 beats (already
stealth — an overlay would double the mechanic); the .4 puzzle beats
are the targets instead. H23: the boy is never a target, never in
danger on screen — the agent is after the vial. T5B.3a (the second
copy) untouched. J18.2 has no patrols — the "guard" is one
shopkeeper's attention. `TAKEN_BEATS` is the 44-beat union of the
five earlier modules, cross-checked by the validator.

**Cover:** 14 new points in `combat.py`, two per map, on the seven
maps that had no cover at all (Frombork, Brno, Paris, Gombe, Silver
Spring, Trial 5 courthouse, Trial 6 family home). The brief said 6 —
14 is what seven newly-fought maps actually needed, one pair each;
the deviation is on the record in `Docs/gameplay-deep-5.md`, not
hidden in the counts.

**Weapons:** squad knife (melee, 25 dmg, 150 cm, infinite, unlock
J13B.1) and binoculars (tool, 0 dmg, 3000 cm, infinite, unlock
J18.2) in `weapons.py` — registry now 11 (3 registry + 8 new).
**Difficulty:** `ENCOUNTER_BALANCE` gains a third kind, `stealth`,
whose Hard note states the ammo floor does NOT apply (no firefight);
`balance_note("spider", ...)` still raises.

**Validators (all offline, no Unreal):**
- `python3 -m echo_kit.combat_deep5` — PASSED (9 encounters, Hard
  ammo floor holds: 4 Hard rounds vs 3 Hard enemies on CE5_t5_ruling).
- `python3 -m echo_kit.weapons` — PASSED (11 weapons). `python3 -m
  echo_kit.difficulty` — PASSED (3 modes, 3 balance kinds).
- `echo_validate.py` — PASSED (new `_combat_deep5` section; total
  encounters 45 → 54, weapons 9 → 11, new weapons 6 → 8, balance
  kinds 2 → 3, QA pin 324 → 337; the `_combat_deep4` total check
  now includes CD5).
- `intro_validate.py` — PASSED. `Kit/tools/mock_run.py` — 0 failures
  on all targets. `audit6.py` — exit 0, **18 findings, 0 FIX,
  18 notes** (same shape; audit6 only checks systems-deep
  encounters). `campaign_walk.py` — PASSED (178 beats, ending The
  Witness). `deepen_validate` / `deepen3_validate` /
  `deepen4_validate` — all PASSED. `py_compile` clean.
- QA cases CD5-01–CD5-09, WP3-01–WP3-02, DF3-01–DF3-02 added, all
  NOT RUN — **337 distinct QA cases, all NOT RUN**.

**Counts after this tranche:** 758 campaign beats (802 in the data
with the 44 Rivers interludes), 924 triggers, 64 quests, 188
subtitled, 176 VO beats / 353 lines, 55 puzzles, 16 traversal
routes, **54 combat encounters, 11 weapons**, 3 difficulty modes,
90 texture keys / 24 models / 12 HDRIs, `Imported/` ~355 MB. No new
beats, maps, chapters, ripples, or gameplay — the encounters are
overlays on existing beats.

**Also fixed while here:** `Docs/UNREAL-BUILD-GUIDE.md` said 51
local commits (stale since sprint 3 of the third batch) and 318 QA
cases (stale since sprint 3) — re-pinned to 53 commits and 337 QA
cases with the combat re-pin.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(now 53 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle
is due after the third batch, per Hunter Nov 22); play CD5-01–CD5-09,
WP3-01–WP3-02 and DF3-01–DF3-02 in PIE (all NOT RUN); weapon
Blueprints + firing animations + NPC perception AI. Everything in
"Still needs the laptop" from §57 still stands.

## §59 — Sprint 5 of the third 10: Josh arc deepening 4, dialogue + epilogue + ending lenses (Nov 22, 2026)

The Josh arc's dialogue was still thin in the middle chapters, and the
ending-lens set stopped at 15. This pass adds 12 beats, 3 lenses, and 6
walk-and-talks — same shape as deepening 3, same deliberate safeguard:
all three new lens flags sit on the SECOND option of their beats, so
the full-campaign walk still ends The Witness and the slice-3 cold
walk still ends The Quiet Return.

**Built:** 12 new Josh beats in `josh_beats.py` (J07.4a The Survivor,
J09.4a The Changed Page, J9B.3a The Letter, J10.8a The Driver, J11B.7a
The Line Behind You, J12.3b The Leader's Question, J13B.2a The First
Jump, J14.4a The Door, J15.4a The Hall After, J18.3b The Tip Jar,
J19.1a Ask Dylan, JE.1b Mom's Question), all inside existing
chapters/states on existing maps. 10 are dialogue beats with real
choices — 20 new `CHOICE_EFFECTS` in `dialogue.py`, flags the present
remembers, never a trial outcome, ripple, or fixed point. J11B.7a and
J15.4a are objective-only: the first closes the slice-2 walk (cross
the line after the station erases), the second walks the hall after
Ava's death — the fixed point stands, no save-Ava branch, that
decision is Hunter's. 12 new triggers, 10 new `BEAT_LIGHTS` entries —
JE.1b deliberately has none, because no gala-map light label exists
yet; the validator guards that explicitly. 3 new ending lenses in
`epilogue.py` (sworn on `swore_on_ava`, returned on
`returned_tip_cash`, kept on `told_mom_school`), all kept by NG+
(`KEPT_FLAGS_EXACT` + `NGPLUS_CARRY_FLAGS_EXACT`). 6 new
walk-and-talks in `collectibles.py` (`JOSH4_CONVERSATIONS`,
conversations 58 → 64). 20 new VO lines in `vo_script.py` (scripted,
none recorded); new speaker Mom (#E8A0A0), cast now 62 names.

**Two bugs caught by failing runs, not the first pass:** (1) the
slice-2 walk's chapter-12 unlock branch keyed on J11B.7, which is no
longer the last beat — moved to J11B.7a, or the walk ends at chapter
11b and `walk_middle` refuses the save. (2) `vertical_slice_3.py`
has TWO `len(SLICE3_BEATS)` checks; the first pass updated one and
left the section-1 pin at 30. (3) `deepen3_validate.py` has a second
chapter-pin set in `_josh()` (ch. 10: 10→11, ch. 11b: 7→8), same
lesson as deepening 3. (4) the conversations pin in `echo_validate.py`
appears twice — both moved to 64.

**Validators (all offline, no Unreal):**
- `python3 -m py_compile Content/Python/echo_kit/*.py Kit/tools/mock_run.py` — clean.
- `echo_validate.py` — PASSED (new `_josh_deep4` section; Josh 119 → 131,
  lenses 15 → 18, conversations 58 → 64, QA pin 337 → 349).
- `intro_validate.py` — PASSED. `deepen3_validate.py` — PASSED.
  `epilogue.py` (as module) — PASSED (18 lenses). `campaign_walk.py` —
  PASSED (190 beats, ending The Witness). `vertical_slice_2.py` —
  PASSED (60 beats, 17 picks, ch. 12/S2a). `vertical_slice_3.py` —
  PASSED (33 beats, 15 picks, ending The Quiet Return cold).
  `Kit/tools/mock_run.py` — 0 failures on all targets (same known
  warnings: Manny/Quinn placeholders, no walk/idle animations,
  MPC_Ripple missing). `audit6.py` — exit 0, **18 findings, 0 FIX,
  18 notes** (same shape).
- QA cases JD4-01–JD4-06 / EL4-01–EL4-06 added, all NOT RUN —
  **349 distinct QA cases, all NOT RUN**.

**Counts after this tranche:** 770 campaign beats (814 in the data
with the 44 Rivers interludes), 936 triggers, 64 quests, 198
subtitled, 186 VO beats / 373 lines, 181 dialogue beats / 366 options,
55 puzzles, 16 traversal routes, **131 Josh beats, 18 ending lenses,
64 conversations**, josh mock 647 actors (budget 700). No new beats
outside the Josh arc, no new maps, chapters, ripples, or gameplay.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No re-order or gating of ending lenses.
No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(54 commits, HEAD will be the deepening-4 commit; no push has ever
succeeded from this VM, and the old bundle only covers through
80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle
is due after the third batch, per Hunter Nov 22); play JD4-01–JD4-06
and EL4-01–EL4-06 in PIE (all NOT RUN); add a gala-map light label
for JE.1b; MetaHuman cast, Echo car mesh, weapon meshes, NPC
Blueprints, UMG save-slot screens, MRQ presets, VO recording.
Everything in "Still needs the laptop" from §58 still stands.

## §60 — Sprint 6 of the third 10: Trials 2–7 + anchors deepening 4 (Nov 22, 2026)

- One more morning-after pair per trial and per anchor — a
  real-choice dialogue beat, then a Sight close that reads the
  flag the choice set. Trials 117 → 129, anchors 46 → 52.
  Chapters 6b 26, 6c 26, T4 20, T5 19, T6 19, T7 19; A2 17,
  A3 18, A4 17. `RETURN_TO` unchanged. Choices change what the
  present remembers, never the trial outcome; no new ripples,
  shifts, micro-ripples, or fixed-point touches; anchors stay
  observation-only; trial targets remain inventions, NOT
  Hunter-approved.
- New beats: T2B.12g/h The Cornerstone, Read Aloud / The Block,
  Years Later; T3B.12g/h The Donor's Son / The Plaza, in the
  Present; T4B.7f/g The Foreman's Son / The Site, in the
  Present; T5B.7f/g The Clerk's Daughter / The Docket's Third
  Case; T6B.7f/g The Boy, Grown / The House, in the Present;
  T7B.7f/g The Protester, Again / The Podium, in the Present;
  A2B.7h/i The Shutter, Down / The Bodega, in the Present;
  A3B.6h/i The Neighbour's Porch Light / The Garden, in the
  Present; A4B.7h/i The Boy, Again / The Hallway, in the Present.
- New pick puzzles: T2B.12h (`MEMORIAL_LINES` — the tenant's
  line is correct, the boy / the landlord are the traps);
  T5B.7g (`DOCKET_THIRD` — the march's permit renewal is
  correct, the union vote / the newspaper's licence are the
  traps). New patrols: `trials_plaza_night` (T3 map),
  `anchors_garden_watch` (A3 map).
- Wiring: CHOICE_EFFECTS +18 in `dialogue.py` (185 total) and
  +6 in `deepen4.py`; lighting +18 (existing map lights);
  SPEAKERS +9; VO script +9 beats / 18 lines (195 beats /
  391 lines, all scripted, none recorded), new speaker "Son",
  cast 62 → 63, `_MAP` gains `"son"`.
- Validators: new `_trials_anchors_deep4()` section in
  `echo_validate.py`; deep2/deep3 sections re-pinned to the new
  chapter counts and ends; `deepen3_validate.py` chapter-end
  checks .12f → .12h; QA pin 349 → 361; puzzles pin 55 → 57.
  `echo_validate.py`, `intro_validate.py`,
  `deepen3_validate.py`, `deepen4_validate.py`,
  `deepen_validate.py` all PASSED; `audit6.py` exit 0, 0 FIX
  (18 notes); `mock_run.py` 0 failures on every target (same
  known warnings: Manny/Quinn placeholders, no walk/idle
  animations, MPC_Ripple missing).
- Live mock counts re-measured: trials 590 actors (budget 600),
  anchors 369 actors (budget 400) — no budget raise needed.
  Pins updated in `performance.STAGE_ACTORS`,
  `audit6.MEASURED_MOCK`, the `UNREAL-BUILD-GUIDE.md` mock line,
  and the `_performance` (554, 600) → (590, 600) check in
  `echo_validate.py` — that last pin was the one failure left
  after the first re-run (the vacuous-pin pattern again: the
  `_performance` section pins stage counts separately from
  `_qa_audit_11`).
- **Trigger-count correction:** sprint 5's docs claimed 936
  triggers; measured the way audit6 counts them, the true total
  at 6891fb8 was 928. This sprint adds 18, so the true total is
  now 946 (GROK-HANDOFF.md corrected). A first draft wrote 954
  by adding 18 to the stale 936 — caught by re-measuring before
  commit. Lesson: never add to a doc total; re-measure.
- Real findings while building: (1) the build script's `rep`
  helper only replaced the first occurrence while asserting the
  count — deep3's two count blocks were missed and re-pinned
  directly; (2) VO speaker rule forced all nine new line-1
  responses into the `Name: '...'` form and `"son"` into
  `_MAP`; (3) `TRG_T7_Protester` already existed — the new beat
  uses `TRG_T7_Protester2`; (4) three `ins` anchors ended
  mid-line and swallowed line endings — repaired before any
  validator ran; (5) `Docs/vo-script.md` Trials/Anchors coverage
  rows were stale since deepening 2 — re-measured (Trials 42
  beats / 84 lines, Anchors 14 beats / 28 lines); the table's
  other rows are still stale, a full rebuild is a separate audit
  task; (6) `/tmp` is 512 MB — a full `git archive` extract of
  the old tree ran out of disk; use a Python-only pathspec for
  old-tree measurements.
- QA cases TD4-01–TD4-06 / AD4-01–AD4-06 added, all NOT RUN —
  **361 distinct QA cases, all NOT RUN**.

**Counts after this tranche:** 788 campaign beats (832 in the
data with the 44 Rivers interludes), 946 triggers, 64 quests,
207 subtitled, 195 VO beats / 391 lines, 190 dialogue beats /
384 options, 57 puzzles, 88 patrols, 16 traversal routes,
129 trials beats, 52 anchors beats, 45 combat encounters
(unchanged this sprint), 131 Josh beats, 18 ending lenses,
64 conversations, trials mock 590 actors (budget 600),
anchors mock 369 actors (budget 400). Full-campaign walk
190 beats, ending The Witness (unchanged — no new Josh beats,
no new lenses).

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10
still open. Miami High name, save-Ava/Isabella branching
untouched. No 1939 Germany content. No re-order or gating of
ending lenses. No VO recorded.

**Still needs the laptop:** push all local commits from his
laptop (55 commits after this one, HEAD will be the deepening-4
commit; no push has ever succeeded from this VM, and the old
bundle only covers through 80ef2d3, and its part links expire
Nov 23, 07:26 UTC; a fresh bundle is due after the third
batch, per Hunter Nov 22); play TD4-01–TD4-06 and AD4-01–
AD4-06 in PIE (all NOT RUN); MetaHuman cast, Echo car mesh,
weapon meshes, NPC Blueprints, UMG save-slot screens, MRQ
presets, VO recording. Everything in "Still needs the laptop"
from §59 still stands.


## §61 — Hub deepening 4 (Nov 22, 2026, sprint 7 of the third 10)

**What changed:** 6 new hub quests, 6 beats each (36 beats) — Q_S0_FLOWERS (florist, plaza), Q_S1_PHOTOS (press photographer, darkroom), Q_S2_DOCTOR (doctor, harbour clinic), Q_S3_BAKER (FAR baker, Riverside bakery — FAR chain, +1 trust on completion), Q_S4_GARDENER (gardener, Riverside garden — B3 is Timeline Sight, looking only, like Q_S4_SHOP B3), Q_S5_CLOCK (clockmaker, Downtown tower). One per era, fictional Lakemont givers, hub consequences. Every B5 dialogue option sets a real flag (12 CHOICE_EFFECTS, like hub deepening 3, NOT tone-only). 8 new ambient encounters (50 → 58), once per state, no quest, no timeline move, no FAR trust. 12 new collectibles (4 Echoes, 4 field notes, 4 walk-and-talks). 6 new B5 dialogues scripted in vo_script.py (12 lines, no recording). Max FAR trust 20 → 21 (baker completes a FAR chain quest); trust-gated thresholds unchanged.

**Counts after this tranche:** 824 campaign beats (868 in the data with the 44 Rivers interludes), 988 triggers, 70 quests (45 hub + 25 historic), 230 quest beats, 299 quest triggers, 213 subtitled, 201 VO beats / 403 lines, 196 dialogue beats / 396 options, 57 puzzles (unchanged), 88 patrols (unchanged), 58 ambient encounters, 64 Echoes / 10 Ledger / 53 journals / 68 conversations, hub mock 900 actors (budget 950; live mock_run hub: 299 TriggerBox + 242 TargetPoint + 230 Note + 122 StaticMeshActor + 4 PointLight + 1 PlayerStart + 1 SpotLight + 1 DirectionalLight, 0 failures). Full-campaign walk 190 beats, ending The Witness (unchanged — no new Josh beats, no new lenses). QA cases HD4-01–HD4-06 added, all NOT RUN — **367 distinct QA cases, all NOT RUN**.

**Real bugs found while building (all fixed before commit):**
1. Build script wrote the ambient encounters in a made-up schema (state/where, no npc/centre) — `validate_ambient` needs district/states/npc/centre. Rewrote all 8 in the real schema. Lesson: read the module's own validator before inventing a shape.
2. HUB4_CONVERSATIONS used a 6-field shape; the shared layer unpacks 8 (id, companion, map, centre, states, expires, prompt, lines). Rewrote all 4 in the 8-field shape.
3. HUB4_ECHOES / HUB4_JOURNALS used map "hub" — not in KNOWN_MAPS / MAP_BOUNDS. The hub map is QB.MAP_HUB ("L_Hub_Lakemont"). Fixed.
4. validate_hub4_collectibles used KNOWN_MAPS (not defined in collectibles.py) and a one-arg _in_bounds — rewrote it as a mirror of validate_hub3_collectibles (MAP_BOUNDS, COMPANIONS, expiry, banned brands).
5. Six new speakers had no subtitle colour — added Florist/Photographer/Doctor/Baker/Gardener/Clockmaker to accessibility.py, reusing existing values per the deepening-3 precedent.
6. Two stale pins the content moved past: echo_validate._performance hub pin (786, 850) → (900, 950), and the S0 conversations pin (now two S0 talks: hub3_talk_painter + conv_hub4_florist). Both moved with the content, not around it.
7. The build script's `\"` escapes inside a non-raw triple-quoted string were consumed, producing a SyntaxError in ambient.py — the encounters block is now a raw string. Lesson: any generated Python containing escaped quotes must be written as a raw string.
8. Audit6 claim strings were re-typed from the summary, not read from the file — four reps failed on wrong anchors. Lesson: read the claim block before re-pinning it; the line numbers in the claims are approximate labels, the conditions are what matter.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name, save-Ava/Isabella branching untouched. No 1939 Germany content. No re-order or gating of ending lenses. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop (56 commits after this one, HEAD will be the deepening-4 commit; no push has ever succeeded from this VM, and the old bundle only covers through 80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle is due after the third batch, per Hunter Nov 22); play HD4-01–HD4-06 in PIE (all NOT RUN); MetaHuman cast, Echo car mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, MRQ presets, VO recording. Everything in "Still needs the laptop" from §60 still stands.

## §62 — Rivers + save deepening 3 (Nov 22, 2026, sprint 8 of the third 10)

**What changed:** RV7 "The Ledger" — 8 new Rivers beats (44 → 52), after Josh ch. 18, S4, on `L_Rivers_Office` (no new map): RV7B.1 arrival, RV7B.2 wall-map Sight, RV7B.3 burn the files / keep the ledger (real choice → `rivers_burned_files` / `rivers_kept_ledger`), RV7B.4 The Names pick puzzle (new `RIVERS_FILES` dataset — the Squad roster is the file that must not survive; gala guest list and Echo press release are the traps), RV7B.5 window hold, RV7B.6 Squad-on-the-wall Sight reading `rivers_disbanded_squad`, RV7B.7 Recording Six (`rivers_recording_6`), RV7B.8 return shift to ch. 18 on `L_Miami1989`. Same rules as RV1–RV6, validator-enforced. Save deepening 3, all in `game_state.py` (SAVE_VERSION 5 → 6, menus delegate): (1) slot labels — every save stores "Chapter 12 — S3 — 6h 15m" (chapter + state + playtime), shown in both slot summaries; v5 saves derive one instead; (2) quick slot — dedicated `ECHO_save_quick.json`, own backup chain, never touches slot_1/2/3; (3) integrity report — `save_integrity_report()` returns the seven-key dict (valid, version, chapter, state, checksum, playtime, missing_fields), `load()` logs it as `LAST_INTEGRITY_REPORT` and only trusts a candidate whose report is valid, so the backup chain still works; `validate_save_dict()` still returns the plain error list; (4) Rivers autosave for RV7B.8, in the separate dict. Both new `rivers_*` flags are NG+ carry flags via the `rivers_` prefix.

**Counts after this tranche:** 824 campaign beats (876 in the data with the 52 Rivers interludes), 988 triggers (audit6 BEAT_MODULES sum — rivers triggers are counted separately, 52), 70 quests (unchanged), 214 subtitled, 202 VO beats / 405 lines, 197 dialogue beats / 398 options, 58 puzzles, 88 patrols (unchanged), 16 traversal routes (unchanged), 54 combat encounters (unchanged), 131 Josh beats (unchanged), 18 ending lenses (unchanged), rivers mock 167 actors (budget 150 → 200; live mock_run rivers: 44 TargetPoint + 42 StaticMeshActor + 38 TriggerBox + 38 Note + 3 PointLight + 1 PlayerStart + 1 DirectionalLight, 0 failures). Full-campaign walk 190 beats, ending The Witness (unchanged — RV7 is not on the walk, no new Josh beats, no new lenses). QA cases RV3-07–RV3-12 / SV3-01–SV3-06 added, all NOT RUN — **379 distinct QA cases, all NOT RUN**.

**Real bugs found while building (all fixed before commit):**
1. The first build script was written against the summary's paraphrase of the save API (validate_save_dict returning a bool, fields version/chapter/state/playtime, module-level save/load) — the real contract is a list of error strings with save_version/timeline_sid/playtime_seconds, a GameState class with to_dict/from_dict, slots in SAVE_SLOTS + SLOT_FILENAMES, GameState.load(path) as the backup-chain classmethod. Rewrote part 2 against the real API after reading game_state.py and echo_validate.py's _save_deep. Lesson: read the module and its validator before writing the build script, not the summary's paraphrase.
2. Five `ins` anchors ended with the container's closing bracket, so the new entries landed outside their dict/list (IndentationError, then unmatched ']'). Fixed by anchoring on the last entry and letting the original closer stay. Lesson: an `ins` anchor must never include the closing bracket; append after the last entry, before the closer. The same build script also had a first-draft `load()` that would have broken backup fallback for a corrupt primary — the final version iterates the chain and only trusts a candidate whose report is valid.
3. The _save_deep3 NG+ check tested `rivers_kept_ledger` without ever setting it on the test save — a test bug, not a code bug. Fixed by setting both flags.
4. audit6 found 7 FIX items on first run: NON_CHAPTER_MAP_CHAPTERS missing RV7 (the same vacuous-pin shape as sprint 10's RV6 find) + 6 doc-count claims. All fixed by re-measuring live. One measurement trap: summing `len(v)` over ALL_DIALOGUE values counts tuple lengths (2 per beat, 394) — the real option count is `sum(len(raw) ...)` = 398.
5. The rivers mock outgrew its budget (167 vs 150) — budget raised to 200, hub precedent. The "988 triggers" figure does NOT include rivers triggers (audit6's BEAT_MODULES sum) — left unchanged; rivers triggers are 52, counted separately. The sprint-6 lesson stands: never add to a doc total; re-measure — and know what the total counts.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still open. Miami High name, save-Ava/Isabella branching untouched. No 1939 Germany content. No re-order or gating of ending lenses. No VO recorded. The epilogue does not read the RV7 flags yet (same as RV1–RV6 — a future decision, not built here). No key binding for quick-save is specified — the UMG save screen owns the binding.

**Still needs the laptop:** push all local commits from his laptop (57 commits after this one, HEAD will be the RV7/save-deepening-3 commit; no push has ever succeeded from this VM, and the old bundle only covers through 80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle is due after the third batch, per Hunter Nov 22); play RV3-07–RV3-12 and SV3-01–SV3-06 in PIE (all NOT RUN); MetaHuman cast, Echo car mesh, weapon meshes, NPC Blueprints, UMG save-slot screens (including the quick slot + slot labels), MRQ presets, VO recording. Everything in "Still needs the laptop" from §61 still stands.

## §63 — Cinematics + set pieces deepening 2 (Nov 22, 2026, sprint 9 of the third 10)

- **6 new cinematics (11 → 17 sequences, 49 → 73 cameras):** one field-arrival
  establishing shot per H21–H25 quest (Frombork / Brno / Paris / Gombe /
  Silver Spring, each 384 frames / 4 shots, music cues copernicus / mendel /
  pasteur / goodall / carson, subtitle beats H21B.1–H25B.1) plus
  `LS_Rivers_Ledger` (RV7B.3, office, rivers cue, 384/4). Each has a
  `CINE_META` entry and an MRQ preset spec (MRQ_<name>_1080p_Draft,
  1920×1080, 24 fps, EXR, burn-in — specs, not existing presets).
  `validate_cinematics` now checks historic + rivers map bounds too
  (previously intro + Josh + trials only).
- **Rules kept, validator-enforced:** no new sequence shows Miami or decides
  Q1 — the Rivers cinematic is the ledger decision in the office, not the
  RV7B.8 return to ch. 18 (the return stays gameplay; that is the deliberate
  reading of the brief's "one cinematic for RV7's return"). The Paris
  cinematic never shows Joseph Meister (9) and no shot focuses him; the
  Silver Spring robin is a found object from H25B.3, shown still, never a
  staged killing.
- **10 new narration captions (21 → 31):** H21B.1–H25B.1, RV7B.3, H24B.4,
  T5B.3, RV7B.4, RV7B.6. Subtitled beats 214 → 223 (RV7B.3 is the fifth
  beat carrying both a dialogue line and a narration caption:
  197 + 31 − 5 = 223, re-measured live).
- **3 new set pieces (7 → 10) + 3 camera rails (7 → 10):** `gombe_mound`
  (H24B.4), `courthouse_swap` (T5B.3), `ledger_hold` (RV7B.4) — each with
  a `fail` field (checkpoint reset, never a death). One new state machine,
  `TermiteWatch` (watch → hold → move, spotted resets), same shape as
  PortalSurge / BreachRun; the other two are pure event lists like
  `bridge_van`. The ledger burn itself is never staged (signature, never a
  scene — the piece's note says so). `validate_setpieces` now checks
  historic + rivers bounds/beat tables too.
- **Design-stage consequence, measured live:** 6 sequences × 4 shots = 24
  new cameras, so the design mock grows 137 → 161 actors (88 dressing +
  73 cameras), which outgrew the 150 budget — budget raised to 200 (hub
  precedent). Pins moved together per the audit-11 guard:
  `performance.STAGE_ACTORS` / `STAGE_BUDGETS`, `audit6.MEASURED_MOCK`
  (also fixed its stale "88 dressing + 23 cameras = 111" message), and
  `echo_validate._performance` (161, 200, True). Re-measured, not added.
- **QA cases 379 → 388:** CN2-01–CN2-06 + SP3-01–SP3-03, all NOT RUN.
  CN-06 re-pinned to 17 presets.
- **Totals now:** 17 cinematics, 10 set pieces, 10 camera rails, 3 state
  machines (ConvoyChase, PortalSurge, BreachRun, TermiteWatch — four
  machines total), 31 narration captions, 223 subtitled beats. No beats,
  maps, chapters, ripples, or gameplay added; campaign still 824 beats
  (876 in data), full-campaign walk still 190 beats ending The Witness.
- **NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
  name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany
  content. No Unreal run, PIE, MRQ render, or in-engine screenshot.

## §64 — Sprint 10 of the third 10: QA audit + Unreal-ready pack refresh (Nov 22, 2026)

- **No vacuous pin this time.** `performance.STAGE_ACTORS`,
  `audit6.MEASURED_MOCK`, and live `mock_run.py` agree exactly for
  all 10 guarded stages (all 492, intro 288, hub 900, josh 647,
  trials 590, anchors 369, design 161 = 88 dressing + 73 cameras,
  historic 1522, trial1 617, rivers 167), and the map budget rows
  agree too (hub 900/950, rivers office 167/200). The audit-11
  all-stages guard worked. `echo_validate` PASSED on the first run;
  audit6 18 findings, 0 FIX, 18 notes.
- **But the same drift pattern was alive in prose no validator
  reads.** `editor_tools.py` checklist / stage strings had drifted
  silently: "70 MIs to create" (pack is 90 since graphics pass 7),
  "L_Hub_Lakemont, 786 actors" (live hub mock is 900 since hub
  deepening 4), "5 anchor/rescue maps, 57 beats" (52 + 11 = 63),
  "Josh arc maps (93 beats, 5 maps)" (Josh is 131 since deepening
  4), plus design_cine still saying "The three new cinematics" and
  the cinematics step naming 5 of 17 sequences. All fixed to the
  live numbers: 90 MIs, 900 actors, 63 beats, 131 beats,
  17 sequences / MRQ specs for all 17.
- **Guard added:** `echo_validate._qa_audit_12` checks each of those
  strings against the live count it names (Josh beats, anchor+rescue
  beats, hub pin, sourced-key count, cinematic count, VO beats). A
  future sprint that moves a count must move the string too. The hub
  check reads the `STAGE_ACTORS` pin, itself guarded live by
  `_qa_audit_11` — the string is only as true as the pin.
- **Stale current-state claims fixed:** UNREAL-BUILD-GUIDE header
  (sprint 9, 58 commits), §6 slice 2 55 → 60 beats, slice 3 30 → 33,
  full walk 178 → 190, §7 VO 195/391 → 202/405, §8 audit6 subtitled
  214 → 223, audit ref → qa-audit-12. GROK-HANDOFF QA cases 318 →
  388, MRQ presets "11 cinematics" → 17, audit ref → qa-audit-12
  (two places). audit6 doc-counts label editor_tools :147 → :149
  (the string sits on line 149; pre-existing 2-line label drift,
  the check never read the file).
- **QA-case pin verified, not moved:** the validator's regex count
  of `Docs/qa-playtest.md` is **388 distinct case ids**, matching
  the pin; no PASS/FAIL recorded anywhere. New families since
  audit 11: CD5 9, D7 8, CN2 6, JD4 6, TD4 6, AD4 6, EL4 6, SV3 6,
  HD4 6, AU3 6, SP3 3, DF3 2, WP3 2.
- **Walk re-measured:** 190 beats, 25 chapters, **63 dialogue
  picks** (not 53 — sprint 5's choices moved it; audit 11's number
  was stale), 12 puzzles, 5 live ripples, ending The Witness.
  Slices 53 / 60 / 33. Ripple mock 728 existing / 729 new (same
  1-actor ISM variant as audit 11).
- **New doc `Docs/qa-audit-12.md`:** what was checked, what passed,
  what is NOT RUN, what still needs Hunter's laptop, top 10
  in-engine risks — #1 still nothing ever run in Unreal, #2 the 90
  missing Material Instances, #3 no MetaHuman cast/animations, #9
  the undecided finale (Q1 open, Trials 2–7 targets unapproved,
  18 lenses, newest three on second options), #10 save v6's
  untested slot / quick-save / integrity-report edges.
- **Totals now:** 824 campaign beats (876 in data with 52 Rivers),
  988 triggers, 70 quests, 197 dialogue / 398 options, 223
  subtitled, 202 VO / 405 lines, 58 puzzles, 88 patrols,
  54 combat encounters, 11 weapons, 17 cinematics, 10 set pieces,
  10 camera rails, 18 lenses, 31 narration captions, 90 texture
  keys / 24 models / 12 HDRIs (~355 MB, 436 files), 22 audio files
  / 61 SFX / 29 music cues, save v6, 388 QA cases all NOT RUN.
- **NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
  High name, save-Ava/Isabella branching, ending-lens gating, no
  1939 Germany content. No Unreal run, PIE, MRQ render, or
  in-engine screenshot. Fresh bundle due right after this sprint,
  per Hunter's Nov 22 instruction — handled by the parent, not here.

## §65 — Sprint 1 of the fourth 10: historic quests H26–H30 (Nov 22, 2026)

- **Euclid, Pythagoras, Fleming, Salk, Franklin.** Same shape as
  H1–H25: field rig ch. 13b, Josh, 8 beats each, intervene
  `squad_knows_josh` vs distract `squad_blind`, micro-ripple on the
  `.8` Return beat, never macro/fixed point, no child target, no
  1939 Germany. Facts verified by web search before use (Elements
  13 books / 5 postulates / 465 propositions; 3-4-5; St Mary's
  Sept 3, 1928, Nobel 1945 with Florey/Chain; Pittsburgh field
  trial April 1954, 1.8M children, results April 12, 1955; Photo 51
  May 2, 1952 with Gosling, shown to Watson Jan 1953, Nature
  April 25, 1953). Salk's trial children are participants only —
  the Squad's agent goes after the vials, never a child. New quest
  ids carry the year (`Q_HIST_ALEXANDRIA300`, `Q_HIST_CROTON`,
  `Q_HIST_LONDON1928`, `Q_HIST_PITTSBURGH`, `Q_HIST_LONDON1953`)
  because `Q_HIST_ALEXANDRIA` / `Q_HIST_LONDON` belong to H6/H8.
- **Build method:** transform script `/tmp/make_h26.py` rewrites the
  H21–H25 build script `/tmp/build_final.py` into
  `/tmp/build_h26.py` (all replacements count-asserted); the
  transform itself needed three fixes before it ran clean (a
  backslash-n where the template has a real newline in the QA-pin
  rep; the hub-deepening-4 print rep targeting repo text instead of
  build-script text). Data files `/tmp/qs_h26.txt`,
  `/tmp/pz_h26.txt`, `/tmp/amb_h26.txt` fed it. 5 greybox maps,
  dialogue/puzzles/collectibles, time_travel / game_state /
  epilogue wiring, plus 8 new hub ambient encounters (Geometer,
  Lyre Player, Mould Watcher, Trial Nurse, Darkroom Assistant,
  Proof Reader, Vaccine Clerk, Helix Reader).
- **Bugs caught by the validators, all before commit.** H28/H30
  hold triggers collided with their puzzle triggers (dict dedupe
  swallowed one each — same class as H23 last sprint); renamed
  `TRG_H28_PlateHold` / `TRG_H30_PhotoHold`. The dedupe had hidden
  a TriggerBox each, so the live historic mock moved 1815 → 1817
  after the rename; the pin was briefly set to 1815 on the first
  run's word, then moved back to 1817 — the collision, not the pin,
  was wrong. The HS-10 QA rep never made it into the transform, so
  the first build added no QA case; the 389 pin caught it (HS-10
  + HS-03 ripples + header counts added by hand). The audio
  doc-count claim had its text moved to 228 but its condition left
  at `subtitled == 223` — caught by audit6. `audit6`
  NON_CHAPTER_MAP_CHAPTERS lacked H26–H30 — caught by audit6.
- **Drive-by text fix:** H23B.1 read "The the laboratory is ahead."
  and H24B.1 "The the clearing is ahead." (same class as the H25B.1
  fix last sprint). Both fixed; repo-wide grep for `"The the [a-z]`
  now finds nothing.
- **Validators:** `echo_validate.py` PASSED (all sections, campaign
  walk 190 beats ending The Witness); `intro_validate.py` OK (33
  beats, 39 triggers, 75 quests, 10 states); `mock_run.py` all +
  ripple 0 failures; `mock_run.py historic` 0 failures: 1817 actors
  (761 StaticMesh, 372 TargetPoint, 312 TriggerBox, 252 Note, 60
  PointLight, 30 PlayerStart, 30 DirectionalLight), 252 beats, 312
  triggers, 30 maps; `audit6.py` exit 0, 0 FIX, 18 notes;
  `py_compile` clean.
- **Totals now:** 864 campaign beats (916 in data with 52 Rivers),
  1038 triggers, 75 quests (45 hub + 30 historic), 202 dialogue /
  408 options, 228 subtitled, 207 VO / 415 lines, 63 puzzles, 88
  patrols, 54 combat encounters, 11 weapons, 17 cinematics, 10 set
  pieces, 10 camera rails, 18 lenses, 31 narration captions, 90
  texture keys / 24 models / 12 HDRIs, 22 audio files / 61 SFX /
  29 music cues, save v6, 389 QA cases all NOT RUN. Historic stage
  1817 actors against a 2000 budget (1600 outgrown; budget follows
  the measured count, hub precedent). Journal: 69 Echoes / 10 Ledger
  / 58 journals / 68 conversations. Seeded walk earns 30 library
  lines.
- **NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
  High name, save-Ava/Isabella branching, ending-lens gating, no
  1939 Germany content. No Unreal run, PIE, MRQ render, or
  in-engine screenshot. No push (no git auth on this VM). The fresh
  439 MB bundle covers through `d764d00` only — this commit is not
  in it; re-bundle after the fourth batch. Full plan in
  `Docs/historic-h26-h30-plan.md`.

## §66 — Graphics pass 8: H26-H30 maps + Blender props (Nov 22, 2026, sprint 2 of the fourth 10)

- **6 new textures, all Poly Haven CC0, md5/sha256-checked, no login,
  no reused keys** (download script `/tmp/download_graphics8.py`):
  white_sandstone_blocks_02 2k, old_mosaic_floor / brick_villa_floor /
  dirty_tiles / brown_floor_tiles / black_painted_planks 1k. **3 new
  models** (book_encyclopedia_set_01, antique_ceramic_vase_01,
  Camera_01 — the vase ships 2 include JPGs, the other two ship no
  include textures at 1k) and **1 HDRI** (small_harbour_sunset).
  Totals now: **96 texture keys / 27 models / 13 HDRIs**,
  `Content/ECHO/Imported/` 460 files, ~378 MB (+24 files, ~23 MB).
- **Honest measurements (pinned in the validator):** white sandstone
  #B2A38F pale warm beige NOT white; old mosaic #695C49 dark
  olive-brown NOT bright tesserae; villa brick #413222 very dark
  brown NOT red; dirty tile #43220F grime (the dirt is the point);
  brown floor tile #886E54 as advertised; black painted wood #191A1F
  genuinely near-black — **FILLS the black-wood need pass 5 left
  open** (MI_Wood_Paneled_Dark #291511 is very dark brown, this is
  darker).
- **30 dressing items (6 per H26-H30 map) + 6 model placements**
  (2 encyclopedia sets, 2 vases, 2 cameras) + 5 lighting-polish
  entries in new `graphics_detail8.py` (validator 0 errors). The
  H26-H30 lighting rigs and establishing shots already live in
  `graphics_detail3.py` since sprint 1 of this batch (31 rigs /
  30 shots) — no rig/shot work was needed here. **Trial 1 was
  checked and NOT re-dressed:** it already has dressing in the base
  `graphics_detail.py` pass; re-dressing would duplicate labels.
- **Blender props (new):** 4 self-contained bpy scripts under
  `Kit/blender/` + README — locker_row (Miami High 1989, 6 lockers),
  echo_dashboard (Echo car dash/console, steering wheel torus),
  wall_map_frame (Rivers office map, 8 Squad-post pins),
  classroom_desk_1989 (desk + attached chair). Each runs headless
  (`blender --background --python <script>.py`), exports FBX to
  `Content/ECHO/Imported/Blender/` with global_scale=100 (metres to
  cm). **Never run in Blender: no Blender is installed on this VM,**
  so they are syntax-checked only (`py_compile`) and the README says
  so plainly — the first run on Hunter's machine is the real test.
  One real fix while writing them: the steering wheel was first
  tilted only 0.35 rad (nearly flat, like a plate); it is now 1.22
  rad near-vertical with full-diameter spoke bars, matching the hub
  cylinder's tilt.
- **Wiring (build script `/tmp/build_graphics8.py`, all anchors
  count-asserted):** assets_sourced.py +6/+3/+1, settings.py
  SOURCED_TEXTURES 90 → 96 + 6 commented MATERIAL_OVERRIDES (the
  pass-7 "(90/90)" comment now says it was complete at 90 then),
  performance.py +3 LOD rows, unreal_ready.py 90 → 96 MIs (7 spots),
  editor_tools.py checklist 90 → 96 MIs, echo_validate.py new
  `_graphics_detail8()` + `_sourced` pins 96/27/13 + QA pin
  389 → 397 (D8-01–D8-08 added, all NOT RUN), UNREAL-BUILD-GUIDE /
  GROK-HANDOFF / ASSETS-SOURCED counts re-pinned (96/27/13, 96 MIs,
  ~378 MB). Full plan in `Docs/design-realism-8.md`.
- **Validators:** `echo_validate.py` PASSED (incl. graphics detail
  8 — the PASSED summary string is hardcoded and needed "graphics
  detail 8" added to it; the section itself ran and passed); one
  real miss caught on the first run: `_unreal_ready()` pinned
  missing MIs at 90 while `unreal_ready.py` itself had moved to 96
  — fixed in echo_validate, not by moving the pin around the data.
  `intro_validate.py` OK; `mock_run.py` all / historic / ripple 0
  failures; `audit6.py` 0 FIX, 18 notes (unchanged);
  `assets_sourced.py` standalone PASSED (123 sourced
  textures/models on disk). `unreal_ready.py` still fails as a
  script on a relative import (pre-existing, passes as a module).
- **Counts after this tranche:** 864 campaign beats (916 in data
  with 52 Rivers) — unchanged, graphics only; 1038 triggers;
  75 quests; 96 texture keys / 27 models / 13 HDRIs; 397 QA cases,
  all NOT RUN. Full-campaign walk still 190 beats ending The
  Witness.
- **NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10
  still open. Miami High name, save-Ava/Isabella branching
  untouched. No 1939 Germany content. No VO recorded. No Unreal
  run, PIE, MRQ render, or in-engine screenshot. No push (no git
  auth on this VM). The fresh 439 MB bundle covers through
  `d764d00` only — this commit is not in it; re-bundle after the
  fourth batch.
- **Still needs the laptop:** push all local commits from his
  laptop (61 commits after this one, HEAD will be the graphics-8
  commit); import the 96 assets / create 96 Material Instances;
  run the 4 Blender scripts and import the 4 FBX props; play
  D8-01–D8-08 in PIE (all NOT RUN); MetaHuman cast, Echo car mesh,
  weapon meshes, NPC Blueprints, UMG save-slot screens, MRQ
  presets, VO recording. Everything in "Still needs the laptop"
  from §65 still stands.

## §67 — Sprint 3 of the fourth 10: audio deepening 4 (Nov 22, 2026)

The five new H26–H30 historic maps had no sound of their own, and
the Miami High lockers (the new Blender locker_row prop) had no
door sound. This pass fills those six gaps with six new
public-domain files, six new SFX events, and six new music cues.

**Built:** 6 new files on disk in `Content/ECHO/Imported/Audio/Wikimedia/`
(all Wikimedia Commons, public domain, SHA-1 verified against the
Commons API, durations ffprobe-measured):
- `inkpen_scratch.ogg` (556 KB, 19.96 s) — File:Writing with inkpen.ogg
  (stephan, PDSounds) — an ink pen scratching, Alexandria library H26B.2.
- `harp_harmonics.oga` (166 KB, 9.92 s) — File:String harmonic overtones
  on a harp.oga — harp harmonics, Croton school H27B.2. The Commons file
  is .oga, kept as .oga on disk (same as church_bells.oga).
- `lab_bubbling.ogg` (1.66 MB, 51.36 s) — File:Water bubbles chortling.ogg
  (stephan, PDSounds) — water bubbling, the cultures in Fleming's lab
  H28B.2. Largest new file this pass.
- `playground_kids.ogg` (1.25 MB, 48.85 s) — File:Douzen kids on
  playground.ogg (stephan, PDSounds) — a dozen children at play, the
  Pittsburgh trial hall H29B.2. The children are participants, never
  a target, never in danger on screen.
- `darkroom_pour.ogg` (620 KB, 22.23 s) — File:Pouring water in mug in
  sink.ogg (earthcalling, PDSounds) — liquid poured, the darkroom
  trays H30B.2. The sound is pouring liquid; the fiction is darkroom
  chemicals into the tray.
- `locker_door_metal.ogg` (334 KB, 12.80 s) — File:Metal cabinet door
  jarring.ogg (stephan, PDSounds) — a metal cabinet door jarring, the
  Miami High lockers (L_Miami1989, J18.1/J18.2), the Blender
  locker_row prop.

Fetch story, same as the first three audio sprints:
upload.wikimedia.org rate-limited the shared egress IP (HTTP 429),
so all six came down through the Wayback Machine mirror of the same
Commons files — the SHA-1s match the Commons API exactly, so the
bytes are the same files. **Five files found and REJECTED, on the
record:** File:WWS Typewriter.ogg (CC BY 4.0), File:1997AccordSE
enginestart.ogg (CC0), File:Slam closet door (Gravity Sound).wav
(CC BY 4.0), File:Chalkboard-writing.ogg (CC0), and File:Ambient
sound children playing in a park 2026-05-19.oga (CC BY-SA 4.0) —
none is public domain, so none was downloaded, per the repo's
public-domain-only rule for sourced audio. (QA AU4-06 guards all
five.) Two more public-domain files were verified and left for a
later sprint, not downloaded: File:Starting a car and driving.ogg
(the Echo dashboard) and File:Boat by a wharf 1.ogg (the Alexandria
harbour).

**Systems:** 6 new SFX events in `audio.py` (inkpen_scratch,
harp_harmonics, lab_bubbling, playground_kids, darkroom_pour,
locker_door_metal), each naming its beat / map; 6 new music cues
(euclid H26B.1, pythagoras H27B.1, fleming H28B.1, salk H29B.1,
franklin H30B.1, wallmap RV7B.3) — one per H26–H30 quest plus the
wall map, on the ledger decision. 5 new footstep surfaces for the
H26–H30 maps (Alexandria and Croton: concrete; London 1928 lab:
metal, like the Paris lab; Pittsburgh trial hall: wood; London 1953
darkroom: concrete). Totals now: **35 music cues, 67 SFX events,
28 sourced audio files, 49.9 MB total audio** (largest single file
still waves.ogg, 17.4 MB; largest new file 1.7 MB — no new file
over the 15 MB trim flag).

**Validators (all offline, no Unreal):**
- `echo_validate.py` — PASSED (pins moved 29 → 35 cues, 61 → 67 SFX,
  22 → 28 files, QA 397 → 403; new session checks: euclid starts
  at H26B.1, wallmap starts at RV7B.3, locker_door_metal is sfx
  priority 3, Alexandria footstep is concrete).
- `audio.validate_audio()` — no errors (28 files on disk, every SHA-1
  matching the Commons API).
- `intro_validate.py` — PASSED. `Kit/tools/mock_run.py` — 0 failures
  on all targets; historic still 1817 actors. `audit6.py` — exit 0,
  18 findings, 0 FIX, 18 notes (same shape). `campaign_walk.py` —
  PASSED (190 beats, ending The Witness). `deepen_validate` /
  `deepen3_validate` / `deepen4_validate` / `hub_life_validate` — all
  PASSED. `py_compile` clean. `MANIFEST.json` parses, 28 entries.
- QA cases AU4-01–AU4-06 added, all NOT RUN — **403 distinct QA
  cases, all NOT RUN**.

**Counts after this tranche:** unchanged gameplay — 864 campaign beats
(916 in the data with the 52 Rivers interludes), 1038 triggers,
75 quests, 228 subtitled, 207 VO beats / 415 lines, 63 puzzles,
16 traversal routes, 54 combat encounters, 11 weapons, 3 difficulty
modes, 96 texture keys / 27 models / 13 HDRIs, `Imported/` ~383 MB.
No new beats, maps, chapters, ripples, or gameplay.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(now 62 after this commit — the Nov 21 bundle covers only through
80ef2d3, and its part links expire Nov 23, 07:26 UTC; a fresh bundle
is due after the fourth batch, per Hunter Nov 22); import the 28 audio
files as SoundWaves, build the 6 audio Blueprints per
`audio.AUDIO_BLUEPRINTS`, and run AU4-01–AU4-06 in PIE (all NOT RUN);
MetaHumans, Echo car, Material Instances, lighting bake, first real
screenshot. Everything in "Still needs the laptop" from §66 still
stands.

## §68 — Sprint 4 of the fourth 10: combat + weapons deepening 6 (Nov 22, 2026)

- **9 new encounters in new `combat_deep6.py`** (63 total across the
  seven modules): five historic stealth overlays on the H26–H30 .4
  puzzle beats (Alexandria axioms link, Croton numbers link, London
  1928 plate pick, Pittsburgh order grow/kill/test, London 1953
  photograph pick), one Trial 2 stealth-to-firefight on T2B.5 (the
  clue link — the landlord's watcher patrols the alley; if seen,
  firefight with Rivers' pistol, 6 rounds, 3 Hard enemies vs 4 Hard
  rounds), and three Josh stealth overlays (J11.1 sewer plan place,
  J14.4 manhole peek hold, J18.1a outfit pick). Being seen resets
  the beat, never a death. The T2 firefight is against the watchman,
  never the arsonist — the T2B.6 choice is untouched, no child in
  danger on screen. The H29 agent goes after the vials; the trial
  children are participants only, never a target, never in danger.
  J14.4 is the beat the squad pistol unlocks on, but the encounter
  never fires it.
- **10 new cover points in `combat.py`** (2 per H26–H30 map, all
  inside -2500..2500 / -2000..2000): scroll shelf + column
  (Alexandria), sand table + colonnade (Croton), lab bench + cabinet
  (London 1928), trial bench + vial rack (Pittsburgh), darkroom tray
  + shelf (London 1953). The Trial 2 / Josh maps already had cover
  from earlier passes and needed none.
- **2 new weapons in `weapons.py`** (13 total, 3 registry + 10 new):
  FAR shotgun (firearm, 55 dmg, 600 cm, 4 shells, unlock J14.1 —
  8 on Story, 3 on Hard, one Hard enemy's worth) and lockpick set
  (tool, 0 dmg, 800 cm, infinite, unlock J11.1 — locked grates and
  service doors become a 3 s hold instead of a dead end). Tools
  cannot kill; damage never scales with difficulty.
- **Weapon balance notes in `difficulty.py`:** new `WEAPON_BALANCE`
  table + `weapon_balance_note()` accessor (raises on unknown weapon
  or mode). The shotgun Hard note states the ammo floor binds (3
  shells = one 125 HP enemy's worth); the lockpick note states the
  floor does not apply (a tool, not a weapon). `ENCOUNTER_BALANCE`
  unchanged — the ammo floor applies to firefights only, not stealth.
- **Bugs caught by the validators, all before commit.** Trial 2's
  chapter is 6b, not T2 (Trials 2/3 live in 6b/6c; only T4–T7 use
  T-chapters) — the first run failed 2 lines on it; fixed in the
  module, not by moving the pin. Three stale weapons pins in
  `echo_validate.py` (`_combat_deep3`, `_combat_deep4`,
  `_combat_deep5` each pinned 11 weapons / 8 new) — all moved to
  13 / 10 with the content, per the audit-11 lesson; `_combat_deep4`'s
  total-encounter check moved 54 → 63 (now sums all seven modules).
  QA pin moved 403 → 416 (CD6-01–CD6-09, WP4-01–WP4-02, DF4-01–DF4-02
  added, all NOT RUN). `UNREAL-BUILD-GUIDE.md`'s "every QA case (388)"
  line was stale since audit 12 — fixed to 416 while re-pinning its
  encounter count (54 → 63); `GROK-HANDOFF.md` combat 54 → 63,
  weapons 11 → 13.
- **Validators:** `combat_deep6` / `weapons` / `difficulty` standalone
  PASSED; `echo_validate.py` PASSED (incl. new `_combat_deep6`);
  `intro_validate.py` OK; `mock_run.py` all / historic / ripple 0
  failures (historic still 1817 actors); `audit6.py` 0 FIX, 18 notes;
  `campaign_walk.py` PASSED (190 beats, ending The Witness);
  `deepen_validate` / `deepen3_validate` / `deepen4_validate` /
  `hub_life_validate` all PASSED; `py_compile` clean.
- **Totals now:** 864 campaign beats (916 in data with 52 Rivers),
  1038 triggers, 75 quests, 202 dialogue / 408 options, 228
  subtitled, 207 VO / 415 lines, 63 puzzles, 88 patrols, **63 combat
  encounters, 13 weapons**, 17 cinematics, 10 set pieces, 10 camera
  rails, 18 lenses, 96 texture keys / 27 models / 13 HDRIs, 28 audio
  files / 67 SFX / 35 music cues, save v6, **416 QA cases all NOT
  RUN**. No new beats, maps, chapters, ripples, or gameplay.
- **NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
  High name, save-Ava/Isabella branching, ending-lens gating, no
  1939 Germany content. No Unreal run, PIE, MRQ render, or
  in-engine screenshot. No push (no git auth on this VM). Full plan
  in `Docs/gameplay-deep-6.md`.

## §69 — Sprint 5 of the fourth 10: Josh arc deepening 5, dialogue + epilogue + ending lenses (Nov 22, 2026)

The last of the 5 sprints Hunter asked for on Nov 22 ("Keep building 5
more sprints please") — this completes the fourth batch of 10. Same
shape as deepenings 2–4: 12 beats, 3 lenses, 6 walk-and-talks, same
deliberate safeguard: all three new lens flags sit on the SECOND option
of their beats, so the full-campaign walk still ends The Witness and
the slice-3 cold walk still ends The Quiet Return.

**Built:** 12 new Josh beats in `josh_beats.py` (J07.5a The Neighbour's
Door, J08.6a Rivers' Hands, J09.4b The Radio, J9B.3b The Shelter List,
J10.8b The Driver's Name, J11.2c The Plan's Weak Spot, J12.3c The
Warehouse Light, J13.3c The Guard's Coffee, J13C.2a The Street After,
J14.4b The Manhole Again, J16.3b The Keycard on the Stair, J17.2b The
Date Is Wrong), all inside existing chapters/states on existing maps.
10 are dialogue beats with real choices — 20 new `CHOICE_EFFECTS` in
`dialogue.py`, flags the present remembers, never a trial outcome,
ripple, or fixed point. J17.2b only changes what Dylan knows about the
date — the portal still jumps as written (J17.3 sets 1992, arrives
1989). J13C.2a and J16.3b are objective-only. 12 new triggers, 12 new
`BEAT_LIGHTS` entries (every new beat sits on a map with a light label
already). 3 new ending lenses in `epilogue.py` (silence on
`stayed_silent_rivers`, list on `left_shelter_list`, blind on
`trusted_plan_blind`), all kept by NG+ (`KEPT_FLAGS_EXACT` +
`NGPLUS_CARRY_FLAGS_EXACT`). 6 new walk-and-talks in
`collectibles.py` (`JOSH5_CONVERSATIONS`, conversations 68 → 74). 20
new VO lines in `vo_script.py` (scripted, none recorded); no new
speaker, cast stays 62 names.

**Bugs caught by failing runs, not the first pass:** (1) the build
script's `insert_after_block` helper inserted new beats between a
`_b(...)` call's closing paren and its trailing comma — the comment
said "include a following comma if present" but the code did not do
it, so all 12 beat inserts (and the dialogue/VO bracket inserts)
landed with a stray comma line and `josh_beats.py` would not compile.
Fixed the helper to swallow the comma, reset the tree, re-ran.
(2) the `campaign_walk.py` docstring anchor for the deepening-4 lenses
note matched 0 times — "The" is mid-sentence there, not line-start, so
the anchor's leading spaces were wrong. Fixed the anchor. (3) the
`echo_validate.py` conversations pin appears twice — both moved to 74
(same lesson as deepening 4, at 68). (4) a stray duplicate fragment
from an earlier edit made one `audit6.py` rep call pass 4 arguments
instead of 3, so `count` was a string and the assert message itself
raised a `TypeError` instead of an `AssertionError` — the assert
helper now builds its message with concatenation, not `%` formatting,
so a bad anchor can never hide behind a formatting error again.
(5) the earlier deepening sections in `echo_validate.py`
(`_josh_deep2`, `_josh_deep3`, `_josh_deep4`, and the `_josh_arc`
chapter pins) pin the totals as of their sprint — all had to move to
143, plus the second chapter-pin set in `deepen3_validate.py`
`_josh()` (ch. 10: 11→12, ch. 16: 7→8, ch. 17: 8→9) and the VO pins
in the hub4 section (207/415 → 217/435). (6) the josh mock is 683
live, not 647 + 12 = 659 — each beat spawns more than one actor, so
`performance.py` STAGE_ACTORS and `audit6.py` MEASURED_MOCK were
updated together to the measured 683 (vacuous-pin lesson).

**Validators (all offline, no Unreal):**
- `python3 -m py_compile Content/Python/echo_kit/*.py Kit/tools/mock_run.py` — clean.
- `echo_validate.py` — PASSED (new `_josh_deep5` section; Josh 131 → 143,
  lenses 18 → 21, conversations 68 → 74, QA pin 416 → 428).
- `intro_validate.py` — PASSED. `deepen3_validate.py` — PASSED.
  `epilogue.py` (as module) — PASSED (21 lenses). `campaign_walk.py` —
  PASSED (202 beats, ending The Witness). `vertical_slice_2.py` —
  PASSED (66 beats, 23 picks, ch. 12/S2a). `vertical_slice_3.py` —
  PASSED (34 beats, 16 picks, ending The Quiet Return cold).
  `Kit/tools/mock_run.py` — 0 failures on all targets (same known
  warnings: Manny/Quinn placeholders, no walk/idle animations,
  MPC_Ripple missing). `audit6.py` — exit 0, **0 FIX, 18 notes** (same shape).
- QA cases JD5-01–JD5-06 / EL5-01–EL5-06 added, all NOT RUN —
  **428 distinct QA cases, all NOT RUN**.

**Counts after this tranche:** 876 campaign beats (928 in the data
with the 52 Rivers interludes), 1050 triggers, 75 quests, 212 dialogue
beats / 428 options, 238 subtitled, 217 VO beats / 435 lines, 143 Josh
beats, 21 ending lenses, 74 conversations, josh mock 683 actors
(budget 700). No new beats outside the Josh arc, no new maps,
chapters, ripples, or gameplay. **The fourth batch is complete (5 of 5
sprints); no further batch is queued unless Hunter says so.**

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No re-order or gating of ending lenses.
No VO recorded.

**Still needs the laptop:** push all local commits from his laptop
(64 commits, HEAD will be the deepening-5 commit; no push has ever
succeeded from this VM, and the fresh bundle is stale — it covers only
through d764d00, before the fourth batch — so a fresh bundle is due
now that the batch is complete, on Hunter's go); play JD5-01–JD5-06
and EL5-01–EL5-06 in PIE (all NOT RUN); MetaHuman cast, Echo car
mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, MRQ
presets, VO recording. Everything in "Still needs the laptop" from §68
still stands.

## §70 — Sprint 1 of the fifth 10: graphics pass 9, hero maps second layer (Nov 22, 2026)

The first of the 5 more sprints Hunter asked for on Nov 22 ("do 5
more", "next sprint focus on detail and visuals"). Passes 2–8
dressed the base maps, the historic maps, and the H21–H30 maps. This
pass goes back to the maps that carry the first impression — the
vertical-slice-1 hero maps (gala, Rivers home, lab, Trial 1
Riverside 2008) plus Miami High 1989 — and gives them a second
material layer. Trial 1 IS dressed again here, unlike pass 8: pass 8
skipped it to avoid duplicate labels, but pass 9 adds new material
labels (brick bodega wall, tile sidewalk, worn tile floor, hardwood
flat floor, plaster alley wall, terrazzo step), not duplicates.

**Built:** 6 new Poly Haven CC0 textures (terrazzo_tiles 2k, the rest
1k: wood_floor, large_red_bricks, white_plaster_02, worn_tile_floor,
concrete_tiles — 18 files, md5/sha256-checked, no login, no reused
keys), 3 models (covered_car, vintage_grandfather_clock_01,
wooden_display_shelves_01 — 7 files), 1 HDRI (modern_evening_street
— Trial 1 night sky), all in `Content/ECHO/Imported/` (492 files,
~420 MB). `graphics_detail9.py`: 6-key extended catalogue with
measured base colours (terrazzo #896C56 warm brown NOT grey, white
plaster #8D877A grey-beige NOT white, large red brick #A97352
genuinely redder than villa brick #413222 — pinned in the validator),
5 lighting-polish entries, 30 dressing items across the 5 hero maps,
6 model placements (2 covered cars, 2 clocks, 2 shelves). 4 new
Blender bpy scripts in `Kit/blender/` (echo_car_body 4.60 x 1.90 x
1.35 m coupe, convoy_truck 7.00 x 2.50 x 3.20 m, trophy_case 1.80 x
0.50 x 2.00 m, gala_podium 0.70 x 0.55 x 1.20 m — all face +Y,
headless, global_scale=100, syntax-checked only, never run in
Blender). `Docs/design-realism-9.md`. Wiring: assets_sourced 96 →
102 keys / 27 → 30 models / 13 → 14 HDRIs, settings
SOURCED_TEXTURES 96 → 102, unreal_ready and _unreal_ready pins 96 →
102 MIs, performance LOD rows for the 3 new models, QA 428 → 436
(D9-01–D9-08, all NOT RUN).

**Bugs caught by failing runs, not the first pass:** (1) the wiring
script's `pformat_entry` could not reproduce the file's texture
entries — the dicts are pass-grouped, not sorted, and the
continuation columns are fixed per pass (31/20/37 for pass 7/8),
not plain pprint. The file was built per-pass with a template
validated against the `MI_Sandstone_White` block, and new entries
append at the end of each dict. (2) the settings append anchored on
the first `}\n` after the dict start — but the last entry has no
trailing comma, so that was the last entry's value close, and the
new Terrazzo line got glued onto the Wood_Painted_Black line;
`settings.py` would not compile. Anchor is now the dict's closing
`}` on its own line. (3) the wiring script updated the `_sourced`
pins but not the `_unreal_ready` pins in `echo_validate.py` (missing
MIs still expected 96) and not the hardcoded PASSED string (missing
"graphics detail 9") — both fixed by hand; the _graphics_detail9
section itself was running the whole time, it just was not named in
the PASSED line.

**Validators (all offline, no Unreal):**
- `python3 -m py_compile Content/Python/echo_kit/*.py Kit/blender/*.py` — clean.
- `echo_validate.py` — PASSED (new `_graphics_detail9` section; sourced 102 / 30 / 14, unreal-ready 102 MIs).
- `intro_validate.py` — OK (33 beats, 39 triggers, 75 quests, 10 timeline states).
- `Kit/tools/mock_run.py` — 0 failures on all 5 targets.
- `graphics_detail9.validate_graphics_detail9()` — 0 errors.

**Still needs the laptop:** push all local commits from his laptop
(65 commits after this one; no push has ever succeeded from this VM,
and the fresh bundle is stale — it covers only through d764d00,
before the fourth batch — so a fresh bundle is due now that the
fifth batch is underway, on Hunter's go); import the 102 assets,
create the 102 Material Instances, run the 4 new Blender scripts
and import their FBXs, play D9-01–D9-08 in PIE (all NOT RUN);
MetaHuman cast, Echo car mesh, weapon meshes, NPC Blueprints, UMG
save-slot screens, MRQ presets, VO recording. Everything in "Still
needs the laptop" from §69 still stands.

## §71 — Sprint 2 of the fifth 10: cinematics + set pieces deepening 3 (Nov 22, 2026)

Keeps the detail/visuals focus Hunter asked for. Same shape as
deepenings 1–2: 6 sequences, 10 narration captions, 3 set pieces,
1 state machine.

**Built:** 6 new cinematics in `cinematics.py` (17 → 23 sequences,
each 384 frames / 4 shots, each with a `CINE_META` entry and an MRQ
preset spec — the specs are auto-generated from `SEQUENCES`, so no
manual MRQ edit): `LS_Trial1_Arrival` (ch. 6 / B01, the portal dying
behind the trio), `LS_Hub_Ferry` (ch. 7 / Q_S1_FERRY.B1, the hub after
the first ripple), `LS_Rivers_Crackdown` (ch. 16 / RV5B.3, the
sign-or-delay choice — the sequence holds on the order, never on the
sweep, which is never staged, only signed), `LS_Historic_Alexandria`
(ch. 13b / H26B.1, Euclid's proof), `LS_Josh_Unit14` (ch. 8 / J08.5,
the first real choice as Unit 14), `LS_Epilogue_Morning` (ch. E /
JE.9, the restored morning — on `L_Josh_Riverside`, the epilogue
walk map, not the gala map; never shows Miami, never decides Q1).
10 new narration captions in `accessibility.NARRATION` (31 → 41);
subtitled beats 238 → 246 (212 dialogue + 41 narration, 7 beats
both — J08.5 and RV5B.3 are the sixth and seventh). **3 new set
pieces + 3 camera rails** in `setpieces.py` (10 → 13): `trial1_lock`
(B06, the lock jams → B06 checkpoint), `hub_window`
(Q_S4_WINDOW.B3, the light goes out → checkpoint; looking only,
never a rescue, never a fixed point), `alexandria_proof` (H26B.4,
spotted → checkpoint). **One new state machine, `LockHold`**
(approach → pick → turn → open; jam resets to approach).

**Validators extended to reach two new maps:** `validate_cinematics`
and `validate_setpieces` now merge the hub bounds
(`quest_beats.MAP_BOUNDS`) and the Trial 1 bounds — Trial 1 has no
`MAP_BOUNDS` table of its own, so the validators carry its measured
extent (triggers/checkpoints x -2640..2150, y -1440..3650, rounded
out to (-2700, 2200, -1500, 3700)) — and `setpieces._beat` now
resolves hub quest and Trial 1 beats. Design mock measured live:
161 → 185 actors (88 dressing + 97 cameras), still inside the 200
budget; `performance.STAGE_ACTORS` and `audit6.MEASURED_MOCK` moved
together, per the audit-11 lesson. The `_qa_audit_12` sequence
checks are now dynamic (`"%d sequences" % len(CIN.SEQUENCES)`) so a
"17 sequences" literal can never drift silently again. QA pin
436 → 445 (CN3-01–CN3-06 / SP4-01–SP4-03, all NOT RUN).

**Bugs caught by failing runs, not the first pass:** (1) the
`_qa_audit_11` stage-budget check in `echo_validate.py` still
pinned design at (161, 200) — moved to (185, 200) after the live
mock measured 185. (2) the build scripts' anchors for the
`_cinematics_deep2` tail ("termite watch did not reset" is really
"termite watch spotted did not reset") and the `main()` call order
(`_packaging()` sits between `_cinematics_deep2()` and `_audio()`)
were wrong — fixed by hand, and the audio-menus doc paragraph
already carried a stale sum ("202 + 31 − 5 = 228") that this pass
corrected to "212 + 41 − 7 = 246".

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (new `_cinematics_deep3` section);
`intro_validate.py` OK (33 beats, 39 triggers, 75 quests, 10
states); `campaign_walk.py` PASSED (202 beats, ending The Witness);
`Kit/tools/mock_run.py` all / design 0 failures (design 185 live:
97 cameras + 88 dressing); `audit6.py` 0 FIX, 18 notes;
`deepen_validate` / `deepen3_validate` / `deepen4_validate` /
`hub_life_validate` all PASSED.

**Counts after this tranche:** 876 campaign beats (928 in the data
with the 52 Rivers interludes), 1050 triggers, 75 quests, 212
dialogue beats / 428 options, 246 subtitled, 217 VO beats / 435
lines, 143 Josh beats, 21 ending lenses, 74 conversations, 23
cinematics, 13 set pieces, 13 camera rails, 4 state machines,
102 texture keys / 30 models / 14 HDRIs, 28 audio files / 67 SFX /
35 music cues, save v6, **445 QA cases all NOT RUN**. No new beats,
maps, chapters, ripples, or gameplay.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). Full plan
in `Docs/cinematics-plan.md` (deepening-3 section).

**Still needs the laptop:** push all local commits from his laptop
(66 commits after this one; no push has ever succeeded from this VM,
and the fresh bundle is stale — it covers only through d764d00,
before the fourth batch — so a fresh bundle is due now that the
fifth batch is underway, on Hunter's go); build all 23 sequences
and create the 23 MRQ presets, run CN3-01–CN3-06 and SP4-01–SP4-03
in PIE (all NOT RUN); MetaHumans, Echo car mesh, weapon meshes,
NPC Blueprints, UMG save-slot screens, VO recording. Everything in
"Still needs the laptop" from §70 still stands.

## §72 — Sprint 3 of the fifth 10: hub deepening 5 (Nov 22, 2026)

Same shape as deepening 4: 6 new hub quests, 6 beats each, one per
timeline era, fictional Lakemont givers, hub consequences.

**Built:** 6 new hub quests in `quests.py` / `quest_beats.py` (45 → 51
hub quests, 75 → 81 total; 36 new beats, 42 new triggers):
`Q_S0_POSTMAN` (postman, Downtown), `Q_S1_SEAMSTRESS` (seamstress,
Riverside), `Q_S2_LIGHTHOUSE` (lighthouse keeper, Harbor; B3 is
Timeline Sight, looking only), `Q_S3_RUNNER` (runner, Riverside; the
only FAR chain, +1 trust), `Q_S4_BOOKSELLER` (bookseller, Downtown),
`Q_S5_BEEKEEPER` (beekeeper, Riverside). Every B5 dialogue option
sets a real flag (12 new `CHOICE_EFFECTS`, like deepening 3 and 4,
NOT tone-only). **8 new ambient encounters** (66 → 74, one per state,
once per state, no quest, no timeline move, no FAR trust): post office
clerk, tailor's apprentice, ferry passenger, lighthouse watcher, wall
runner, safe house cook, bookshop reader, rooftop gardener. **12 new
collectibles** (4 Echoes, 4 field notes, 4 walk-and-talks): postman's
letter, tailor's thimble, lighthouse lens, honey jar. **6 new B5
dialogues** scripted in `vo_script.py` (12 lines, no recording); new
cast speakers Seamstress, Lighthouse Keeper, Runner, Bookseller,
Beekeeper (Postman was already in the cast).

**Validators:** new `_hub_deep5` section in `echo_validate.py`
(quests 81, quest beats 266, quest triggers 341, encounters 74, max
FAR trust 22, VO 223/447); pins moved with the content in
`_hub_deep2`, `_hub_deep4`, `_side_content`, `_collectibles`,
`_hub_life` (S0 conversations now three), `_performance` (hub
1014/1100), `_qa_audit_10` (451 cases), `_qa_audit_12` (the `build
hub` checklist string in `editor_tools.py` now says 1014 actors),
`_vo_script`. `performance.STAGE_ACTORS` / `STAGE_BUDGETS` and
`audit6.MEASURED_MOCK` moved together (hub 900 → 1014, budget 950 →
1100; +114 = 42 quest triggers + 36 beat notes + 36 checkpoint
TargetPoints, same shape as deepening 4 — mock_run hub measured 1014
live, 0 failures). `audit6.py` counts + doc-count claims moved to
912/252/223/218, journal 73/62/78; the current-totals docs
(`game-systems.md`, `qa-playtest.md`, `vo-script.md`,
`audio-menus-accessibility.md`, `GROK-HANDOFF.md`,
`UNREAL-BUILD-GUIDE.md`, `editor_tools.py`) moved with them. Full plan
in `Docs/hub-deep-5-plan.md`.

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (new `_hub_deep5` section);
`intro_validate.py` OK (33 beats, 39 triggers, 81 quests, 10
states); `campaign_walk.py` PASSED (202 beats, ending The Witness);
`Kit/tools/mock_run.py` all / hub 0 failures (hub 1014 live: 341
TriggerBoxes + 278 TargetPoints + 266 Notes + 122 StaticMeshActors +
7 lights/starts); `audit6.py` 0 FIX, 18 notes; `deepen_validate` /
`deepen3_validate` / `deepen4_validate` / `hub_life_validate` all
PASSED.

**Counts after this tranche:** 912 campaign beats (964 in the data
with the 52 Rivers interludes), 1092 triggers, 81 quests, 218 dialogue
beats / 440 options, 252 subtitled, 223 VO beats / 447 lines, 143 Josh
beats, 21 ending lenses, 78 conversations, 23 cinematics, 13 set
pieces, 13 camera rails, 4 state machines, 102 texture keys / 30
models / 14 HDRIs, 28 audio files / 67 SFX / 35 music cues, save v6,
**451 QA cases all NOT RUN**. 36 new quest beats, no new maps,
chapters, ripples, or gameplay beyond the six quests.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). Full plan
in `Docs/hub-deep-5-plan.md`.

**Still needs the laptop:** push all local commits from his laptop
(67 commits after this one; no push has ever succeeded from this VM,
and the fresh bundle is stale — it covers only through d764d00,
before the fourth batch — so a fresh bundle is due now that the
fifth batch is underway, on Hunter's go); play HD5-01–HD5-06 in PIE
(all NOT RUN); MetaHumans, Echo car mesh, weapon meshes, NPC
Blueprints, UMG save-slot screens, VO recording. Everything in
"Still needs the laptop" from §71 still stands.

## §73 — Sprint 4 of the fifth 10: trials 2–7 + anchors deepening 5 (Nov 22, 2026)

Same shape as deepenings 2–4: one more morning-after pair per
trial and per anchor — a real-choice dialogue beat, then a Sight
close that reads the flag the choice set. Choices change what the
present remembers, never the trial outcome. No new ripples, no new
shifts, no fixed-point touches, no new micro-ripples.

**Built:** 12 new trial beats (T2B.12i/j, T3B.12i/j, T4B.7h/i,
T5B.7h/i, T6B.7h/i, T7B.7h/i) and 6 new anchor beats (A2B.7j/k,
A3B.6j/k, A4B.7j/k), 18 new triggers, 18 new `CHOICE_EFFECTS`
(12 trials + 6 anchors; the anchor flags are mirrored in
`deepen4.py`), 2 new pick puzzles (`T3B.12j` the plaza's second
line, `T6B.7i` the porch), 2 new patrols
(`trials_tenement_roof`, `anchors_hallway_watch`, each starting on
its beat's trigger centre), 18 new beat lights, 9 new SPEAKERS,
9 new VO beats / 18 lines (new cast speaker Granddaughter;
`_MAP` gains `granddaughter` and `marcher`). New validator
`deepen5_validate.py` (trials 141 + anchors 58 in exact order,
dialogue flags, puzzles, patrols, lighting, combat/traversal
regression, mock_run trials).

**Validators:** new `_trials_anchors_deep5` section in
`echo_validate.py` (trials 141, anchors 58, per-chapter 28/28/22/
21/21/21 and 19/20/19, VO 232/465, subtitled 261, puzzles 65, QA
pin 457, trials stage 626/700); deep2/3/4 sections re-pinned to
the new chapter counts and ends; `deepen3_validate.py` (141
beats) and `deepen4_validate.py` (anchors 58) re-pinned;
`mock_run.py` trials 141 / anchors 58; `performance.py` /
`audit6.py` STAGE_ACTORS / MEASURED_MOCK trials 590 → 626,
anchors 369 → 387 (live re-measured); trials budget 600 → 700
(626 measured exceeds the old 600 — qa audit 11 enforces it);
`editor_tools.py` checklist strings moved (anchors 69 beats, VO
232 beats); `audit6.py` count pins + doc-count claims moved to
930/982/261/232/227; `Docs/qa-playtest.md` TD5-01–TD5-06 added;
`Docs/game-systems.md` and `Docs/audio-menus-accessibility.md`
counts moved with them. Full plan in
`Docs/trials-anchors-deep5-plan.md`.

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (new `_trials_anchors_deep5` section);
`intro_validate.py` OK (33 beats, 39 triggers, 81 quests, 10
states); `campaign_walk.py` PASSED (202 beats, ending The
Witness); `Kit/tools/mock_run.py` all targets 0 failures (trials
626 live: 148 TriggerBoxes + 141 Notes; anchors 387 live: 74
TriggerBoxes + 69 Notes); `audit6.py` 0 FIX, 18 notes;
`deepen3_validate` / `deepen4_validate` / `deepen5_validate`
all PASSED.

**Counts after this tranche:** 930 campaign beats (982 in the data
with the 52 Rivers interludes), 1,110 triggers, 81 quests, 227
dialogue beats / 458 options, 261 subtitled, 232 VO beats / 465
lines, 143 Josh beats, 21 ending lenses, 78 conversations, 23
cinematics, 13 set pieces, 13 camera rails, 4 state machines, 102
texture keys / 30 models / 14 HDRIs, 28 audio files / 67 SFX / 35
music cues, save v6, **457 QA cases all NOT RUN**. 12 new trial
beats + 6 new anchor beats, no new maps, chapters, ripples, or
gameplay beyond the pairs.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). Full plan
in `Docs/trials-anchors-deep5-plan.md`.

**Still needs the laptop:** push all local commits from his laptop
(68 commits after this one; no push has ever succeeded from this VM,
and the fresh bundle is stale — it covers only through d764d00,
before the fourth batch — so a fresh bundle is due now that the
fifth batch is underway, on Hunter's go); play TD5-01–TD5-06 in PIE
(all NOT RUN); MetaHumans, Echo car mesh, weapon meshes, NPC
Blueprints, UMG save-slot screens, VO recording. Everything in
"Still needs the laptop" from §72 still stands.

## §74 — Sprint 5 of the fifth 10: QA audit 13 + Unreal-ready pack refresh (Nov 22, 2026)

Full QA / readiness pass on HEAD `7deea1f` (69 local commits, nothing
pushed). Everything below was checked offline on this VM — no Unreal
Editor here, so nothing in this audit is a playtest result.

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (new `_qa_audit_13` section);
`intro_validate.py` OK (33 beats, 39 triggers, 81 quests, 10
states); `campaign_walk.py` PASSED (202 beats, 25 chapters, 73
dialogue picks, 12 puzzles, 5 live ripples, ending The Witness);
slices PASSED (53 / 66 / 34 beats); `Kit/tools/mock_run.py` all 14
targets 0 failures; `audit6.py` 0 FIX, 18 notes;
`deepen_validate` / `deepen3_validate` / `deepen4_validate` /
`deepen5_validate` / `hub_life_validate` / `systems_deep_validate`
all PASSED; `unreal_ready.validate_unreal_ready()` as a module `[]`
— no errors, 102/102 override lines, 0/102 MIs created (expected,
laptop step).

**The one real find — no vacuous pin this time, but the audit-12
drift pattern in prose no guard read:** `performance.STAGE_ACTORS`,
`audit6.MEASURED_MOCK`, and live `mock_run.py` counts agree exactly
for all 10 guarded stages (all 492, intro 288, hub 1014, josh 683,
trials 626, anchors 387, design 185, historic 1817, trial1 617,
rivers 167). But four current-state docs carried pre-sprint-4
numbers while every validator passed: `Docs/UNREAL-BUILD-GUIDE.md`
(header 67 commits / 912 beats / 964 in data / 252 subtitled /
223 VO / 447 lines / 58 puzzles / 445 QA; §0 hub 900/950 and ~345
MB; §3 "96 sourced assets"; §4 "96 lines"; §6 table slice2 60 /
slice3 33 / trials 129 / hub 45 quests / anchors 52 / walk 190;
§7 VO 223/447; §8 deepen3 129, audit6 912/252/223; audit ref
qa-audit-12), `Docs/GROK-HANDOFF.md` (912/964, 1092 triggers, 252 /
223/447, Trials 129, anchors 52, dialogue 212/428, puzzles 58,
patrols 88, QA 388, audit refs, "96 keys"), `Docs/qa-playtest.md`
(walk header + CW-12 "166 beats" — already stale at audit 12),
`Docs/vo-script.md` header (223 beats / 447 lines). All re-pinned
to live counts: 69 commits, 930 beats (982 in data), 1,110
triggers, 261 subtitled, 232 VO / 465 lines, 65 puzzles, 90
patrols, 227 dialogue / 458 options, 457 QA cases, slices 53/66/34,
walk 202 beats, hub 1014/1100, ~402 MB, 102 assets / 102 lines /
102 keys, trials 141, anchors 58, hub 51 quests.

**Guard added:** new `echo_validate._qa_audit_13` checks each of
those doc strings against the live count it names (guide header
beats/commits/puzzles, §6 slice/trials/hub/anchors/walk rows,
handoff beats/triggers/dialogue/QA, QA-doc walk header + CW-12, VO
script header), and asserts the register-dependent puzzle/patrol
pins (65 / 90) in the post-register context, including the 7 "a"
puzzle keys. File reads skip with a printed note, not a failure,
when the doc is missing (audit-10 pattern, e.g. inside the editor).

**Register-dependent counts — fragility, not a bug, recorded:**
`puzzles.PUZZLES` is 58 on a bare import and 65 after
DP/D3/D4.register() (the 7 "a" puzzles are registered by the deepen
modules); `patrols.PATROLS` is 77 bare / 90 after register. A
standalone import sees the smaller number, and `validate_puzzles()`
on a bare import fails with the expected-65 list — the full
validator sees 65 only because `main()` registers first. The
long-term fix (declare them in their home modules) is a refactor,
not this sprint.

**Headline "90 patrols" is one registry:** `historic_beats.
HISTORIC_PATROLS` holds 63 more specs (2 per historic quest + 3),
zero overlap — the repo holds 153 patrol specs total. Do not "fix"
90 to 153; 90 is the `PATROLS` pin.

**Budget headroom shrinking (watch, not a breach):** josh 683/700,
design 185/200, anchors 387/400 — the next Josh, cinematics, or
anchors deepening must raise its budget first (hub precedent). Hub
1014/1100, trials 626/700, rivers 167/200, historic 1817/2000.

**Walk picks grew 63 → 73** (Josh deepening 5's main-path choices);
walk still ends The Witness, slice-3 cold walk still ends The Quiet
Return. Lens-gating question still Hunter's.

**Counts after this tranche:** 930 campaign beats (982 in the data
with the 52 Rivers interludes), 1,110 triggers, 81 quests, 227
dialogue beats / 458 options (333 with an effect), 261 subtitled,
232 VO beats / 465 lines, 143 Josh beats, 21 ending lenses, 78
conversations, 65 puzzles, 90 patrols, 63 combat encounters, 13
weapons, 23 cinematics, 13 set pieces, 13 camera rails, 4 state
machines, 102 texture keys / 30 models / 14 HDRIs, 28 audio files /
67 SFX / 35 music cues, save v6, **457 QA cases all NOT RUN**.
Journal 73 Echoes / 10 Ledger / 62 journals / 78 conversations.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). Full audit
in `Docs/qa-audit-13.md`. This completes the fifth batch of 10.

**Still needs the laptop:** push all 70 local commits from his laptop
(69 at the audited HEAD plus this audit commit; no push has ever succeeded from this
VM, and the fresh bundle is stale — it covers only through d764d00,
before the fourth batch — so a fresh bundle is due now that the
fifth batch is complete, on Hunter's go); play the QA cases in PIE
(all NOT RUN); MetaHumans, Echo car mesh, weapon meshes, NPC
Blueprints, UMG save-slot screens, VO recording. Everything in
"Still needs the laptop" from §73 still stands.

## §75 — Sprint 1 of the sixth 10: historic quests H31–H35 — Bell, Edison, Wrights, Earhart, Armstrong (Nov 22, 2026)

Same shape as H1–H30: field rig ch. 13b, Josh, 8 beats each,
intervene `squad_knows_josh` vs distract `squad_blind`, micro-ripple
only. Bell 1876 Boston (telephone, link BELL_PARTS → BELL_PROOFS,
Hold the Receiver, Watson); Edison 1879 Menlo Park (light bulb,
pick EDISON_FILAMENTS — cotton correct, platinum/paper wrong, Hold
the Bulb, Batchelor); Wrights 1903 Kitty Hawk (first flight, order
WRIGHT_STEPS launch/control/land, Hold the Propeller, Daniels);
Earhart 1932 Harbour Grace (solo Atlantic, link EARHART_PARTS →
EARHART_PROOFS, Hold the Logbook, Balchen); Armstrong 1969 Moon
(order MOON_STEPS descend/land/step, Hold the Flight Plan, Aldrin).
All five dates/facts web-checked before use (Bell patent Mar 7
1876, first call Mar 10; Edison cotton 13.5 h Oct 21 1879; Wrights
Dec 17 1903, Orville 12 s/120 ft, Wilbur 59 s/852 ft; Earhart
May 20–21 1932, 2,026 mi, ~14h56m; Armstrong Jul 20 1969, Eagle
4:17 PM EDT, first step 10:56 PM EDT). Full plan in
`Docs/historic-h31-h35-plan.md`.

Built: 40 beats, 60 triggers, 5 maps (3 districts / 4 props / 3 NPCs
/ 3 lights each), 5 puzzles, 5 checklists, 5 dialogue entries, 5
beat effects, 5 quest registry entries, 10 patrols, 5 Echoes + 5
field notes, 5 save flags, 5 lighting rigs + 5 establishing shots,
8 hub ambient encounters, 5 VO beats (2 lines each), 5 MAP_BUDGET
rows. Build script `/tmp/make_h31.py` (+ fix-up `/tmp/fix_h31.py`).

Bugs found and fixed before commit: build-script anchors — the
time_travel allowlist split, two subtitled checks with different
shapes, and quest-count/stage checks misattributed to audit6.py
(they live in echo_validate.py). echo_validate's first run caught
9 missed pins (PUZZLES key set, historic quests/echoes/notes at
30, two VO pins at 232/465) — fixed, re-ran green. audit6 caught
the journals count: live Journal is 67, not 62, because the 5 new
HISTORIC_NOTES feed rivers_journals — fixed the claim condition
(label updated, `== 62` condition left behind), game-systems.md,
and the HD5-05 case text. No hold-trigger collisions this sprint
(holds named differently from puzzle triggers).

Validators: echo_validate PASSED (all sections); intro_validate OK
(33 beats, 39 triggers, 86 quests); campaign_walk PASSED 202 beats
ending The Witness; mock_run historic + all 0 failures (2112 actors:
886 StaticMesh, 432 TargetPoint, 362 TriggerBox, 292 Note, 70
PointLight, 35 PlayerStart, 35 DirectionalLight); vertical_slice_3
PASSED (cold walk The Quiet Return; seeded walk saved 35 / library
35); audit6 0 FIX (18 NOTEs). py_compile clean.

**Budget headroom (watch, not a breach):** historic 2112/2200 —
the stage outgrew 2000, budget follows the measured count (hub
precedent). Josh 683/700, design 185/200, anchors 387/400 unchanged.

**Counts after this tranche:** 970 campaign beats (1022 in the data
with the 52 Rivers interludes), 1,160 triggers, 86 quests (51 hub +
35 historic), 232 dialogue beats / 468 options (343 with an effect,
was 333), 266 subtitled, 237 VO beats / 475 lines, 70 puzzles, 90
patrols, 63 combat encounters, 13 weapons, 23 cinematics, 13 set
pieces, 13 camera rails, 4 state machines, 102 texture keys / 30
models / 14 HDRIs, 28 audio files / 67 SFX / 35 music cues, save v6,
**458 QA cases all NOT RUN**. Journal 78 Echoes / 10 Ledger / 67
journals / 78 conversations. Historic stage mock 2112 actors.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM).

**Still needs the laptop:** push all 71 local commits from his laptop
(the Nov 22 487 MB bundle covers only through 831bb2b — a fresh
bundle is due after the sixth batch, on Hunter's go); play the QA
cases in PIE (all NOT RUN); MetaHumans, Echo car mesh, weapon
meshes, NPC Blueprints, UMG save-slot screens, VO recording.
Everything in "Still needs the laptop" from §74 still stands.

## §76 — Sprint 2 of the sixth batch of 10: graphics pass 10, detail/visuals (Nov 22, 2026)

Dressed the five H31–H35 maps (Boston 1876, Menlo Park 1879, Kitty
Hawk 1903, Harbour Grace 1932, Moon 1969). The Trial maps were NOT
re-dressed — passes 6–7 already covered them and none was thin
enough to need it; all 30 dressing items went to the five new
historic maps.

**Sourced (all Poly Haven CC0, md5/sha256-checked, no login, no
reused keys):** 6 textures, 18 files (1 at 2k — coast sand; 5 at
1k): `coast_sand_01` → `MI_Sand_Coast`, `moon_01` →
`MI_Moon_Regolith`, `brick_wall_001` → `MI_Brick_Wall_1876`,
`brown_planks_03` → `MI_Wood_Planks_Brown`, `sparse_grass` →
`MI_Grass_Sparse`, `dirt_floor` → `MI_Dirt_Floor`. 3 models, 6
files: `vintage_telephone_wall_clock`, `lightbulb_01`,
`binoculars`. 1 HDRI: `derelict_airfield_01` (Harbour Grace
overcast morning). Near-misses avoided: `sand_01`,
`grass_ground`, `metal_plate` were already on disk since asset
pass 1 — different slugs used instead; the one-slug-one-key check
in `_sourced` passes.

**Honest measured colours (64x64 downsample avg of the diff),
pinned in the validator:** coast sand #81725B warm mid-brown
grey (not pale sand); moon regolith #7D766C mid grey-BROWN (not
grey); 1876 brick #644A3B dark warm brown (not red); brown planks
#6B6359 mid grey-brown (not brown); sparse grass #4F3D15 dark
olive-brown (not green); dirt floor #B68B63 warm tan (honest).
Open needs left: pale sand, cold grey moon, warm brown planks,
green field.

**New module `graphics_detail10.py`:** 6-key catalogue, 1 HDRI
env, 5 lighting-polish entries (Moon fill is near-black 8.0 lux
on purpose — no atmosphere), 30 dressing items across the 5
maps, 6 model placements (2 telephones, 2 bulbs, 2 binoculars).
Validates clean, 0 errors, on first run.

**Blender — 4 new scripts (12 total), `Kit/blender/`:** 
`wright_flyer.py` (simplified biplane, 6.00 m span — the real
Flyer spanned 12.3 m, noted in the script), `telephone_box.py`
(0.50 x 0.28 x 0.75 m wall telephone), `edison_lab_bench.py`
(2.00 x 0.80 x 0.90 m bench + bulb rig + battery jars),
`lunar_module_leg.py` (2.20 m LM leg section, 30-degree leg
angle). Syntax-checked only, never run in Blender — no Blender
on this VM, said plainly in the README and the plan doc. One
geometry bug caught by hand before commit: the first draft put
the leg's lower end below the floor (z = -0.086); the leg top
was raised to z = 1.45 so the lower end lands at z = 0.064, the
footpad centre.

**Wiring:** settings.py SOURCED_TEXTURES 102 → 108 keys,
commented MATERIAL_OVERRIDES 102 → 108 lines; assets_sourced.py
108 / 33 / 15; performance.py LOD rows for the 3 new models;
echo_validate.py new `_graphics_detail10()` section, `_sourced`
pins 108 / 33 / 15, `_unreal_ready` pins 108 MIs, QA pin 458 →
466, `_qa_audit_13` guard pins moved the same way (71 local
commits, 466 QA cases — per the guard's own docstring, a sprint
that moves a count must move the string too; the H31 sprint did
the same 69 → 70); editor_tools.py "unreal ready" step 108 MIs;
Docs re-pinned (UNREAL-BUILD-GUIDE, GROK-HANDOFF,
ASSETS-SOURCED — including ~402 MB → ~424 MB). D10-01–D10-08
added to qa-playtest.md, all NOT RUN.

**Wiring-script notes (for the next sprint):** the wiring script
at /tmp/wire_graphics10.py is idempotent (skips steps whose new
text is already present) but the first run tripped on three
anchors that did not match the file: settings.py
SOURCED_TEXTURES entries are single-line, not multi-line;
SOURCED_MATERIAL_OVERRIDES is not in the same order as
SOURCED_TEXTURES and ends at MI_Wood_Painted_Black, not
MI_Concrete_Tiles; assets_sourced.py's last texture entry ends
with '}}}' and no comma. The `_qa_audit_13` guide/handoff
checks use 8-space indent, not 4. Check anchors with grep
before writing the script, not after.

Validators: echo_validate PASSED (all sections, incl.
_graphics_detail10 and _qa_audit_13); intro_validate OK (33
beats, 39 triggers, 86 quests); campaign_walk PASSED 202 beats
ending The Witness; mock_run all targets 0 failures; audit6 0
FIX (18 NOTEs). py_compile clean (all kit modules + the 4 new
Blender scripts).

**Counts after this tranche:** 970 campaign beats (1022 in the
data with the 52 Rivers interludes), 1,160 triggers, 86 quests
(51 hub + 35 historic), 232 dialogue beats / 468 options, 266
subtitled, 237 VO beats / 475 lines, 70 puzzles, 90 patrols, 63
combat encounters, 13 weapons, 23 cinematics, 13 set pieces, 13
camera rails, 4 state machines, **108 texture keys / 33 models /
15 HDRIs**, `Imported/` 517 files ~424 MB, 28 audio files / 67
SFX / 35 music cues, save v6, **466 QA cases all NOT RUN**.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM).

**Still needs the laptop:** push all local commits from his
laptop (the Nov 22 487 MB bundle covers only through 831bb2b —
a fresh bundle is due after the sixth batch, on Hunter's go);
play the QA cases in PIE (all NOT RUN); import the 108 sourced
assets and create the 108 Material Instances; run the 12
Blender scripts and import the FBX props; MetaHumans, Echo car
mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, VO
recording. Everything in "Still needs the laptop" from §74
still stands.

## §77 — Sprint 3 of the sixth batch of 10: hub deepening 6 + hub-economy ledger (Nov 22, 2026)

Six new hub quests, 6 beats each, one per era (S0, S1a, S2, S3,
S4, S5), new fictional Lakemont givers only — no reuse of earlier
givers. The clockmaker here is the HARBOUR clockmaker (ferry
office, S1a), a different man from the square clockmaker of
Q_S5_CLOCK; the ferry captain is likewise a different man from
the ferryman of Q_S1_FERRY. Only the captain's chain is FAR (+1
trust, max 22 -> 23). Each quest ties into the Death Squad's grip,
FAR's quiet network, or the Echo car's legend — none is a bare
fetch. 8 new ambient encounters (one per state), 12 new
collectibles (4 Echoes, 4 field notes ch. P/7/12/E, 4
walk-and-talks), 6 new VO dialogues (12 lines). B3 is a 5s hold
except the lighthouse keeper's daughter (Timeline Sight 3s, same
as the deepening-5 lighthouse B3).

**Quests:** Q_S0_UNDERTAKER "The Undertaker's Ledger" (S0,
Downtown, World — the Squad wants the burial ledger so the dead
can be uncounted; B5 ask about the dead / the ledger, 40 scrip);
Q_S1A_CLOCKMAKER "The Clockmaker's Key" (S1a, Harbor, World —
the harbour clock is the ferry's clock; B5 ask about the clock /
the ferry, 30 scrip); Q_S2_CAPTAIN "The Captain's Manifest"
(S2, Harbor, FAR — the river is not on the Squad's map; B5 ask
about the river / the curfew, 50 scrip, +1 FAR trust);
Q_S3_APPRENTICE "The Apprentice's Type" (S3, Downtown, World —
the print shop sets the Squad's posters by day and FAR's by
night; B5 ask about the type / the paper, 20 scrip);
Q_S4_ICEHOUSE "The Icehouse Keeper's Cold" (S4, Riverside,
World — ice is the only cold the Squad cannot ration; B5 ask
about the ice / the cold, 35 scrip); Q_S5_DAUGHTER "The
Keeper's Daughter's Log" (S5, Harbor, World — daughter of the
Q_S2_LIGHTHOUSE keeper; the log proves the lamp was lit; B5 ask
about the lamp / her father, 25 scrip). All six B5s are real
choices with CHOICE_EFFECTS flags and hub consequences; all six
B6s close by walking the giver's ground.

**Encounters:** Mourner S0, Ice Carter S1, Ferry Clerk S1a,
River Pilot S2, Print Runner S3, Safe House Nurse S3a, Cold
Store Clerk S4, Harbour Widow S5 — once per state, no quest, no
timeline move, no FAR trust.

**Hub economy (new module `hub_economy.py`, data-level only, no
shop UI, no currency grind):** FAR scrip. Payouts undertaker 40,
clockmaker 30, captain 50, apprentice 20, icehouse 35, daughter
25 = **200 scrip total**. Items: Bandage 15, Painkillers 25,
Canned food 20 (recovery); Extra cot 80, Blackout curtains 60,
Radio battery 120 (safe-house upgrades). Max price 120 <= 200
total payout, validator-enforced in `validate_economy()` (also
pinned in `echo_validate.py` `_hub_deep6`); no item promises
trust, timeline, trial, ripple, or fixed-point effects
(validator-enforced). Scrip is a reward currency only — it
cannot be earned by grinding; only these six quests pay it.

**Validator work:** new `_hub_deep6()` section in
`echo_validate.py` (quests, beats, triggers, encounters, max
trust, VO, subtitles, QA ids, hub budget, conversations, economy
ledger, collectible counts, per-quest/encounter/economy pins);
new `validate_hub6_collectibles()` in `collectibles.py`; pins
moved in `performance.py` (hub 1014 -> 1128 actors, budget
1100 -> 1250, hub precedent), `audit6.py` (MEASURED_MOCK hub,
totals, doc-count labels, §76 -> §77 note), `editor_tools.py`
(hub actors, VO 237 -> 243), `menus.py` (journal pages + journal
sums for HUB6 echoes/journals); docs re-pinned
(`UNREAL-BUILD-GUIDE.md`, `GROK-HANDOFF.md`, `qa-playtest.md`
header + HD5-05 journal totals 78/67/78 -> 82/71/82 + HD6-01–
HD6-07, `vo-script.md`, `game-systems.md`, `audio-menus-
accessibility.md`); new `Docs/hub-deep-6-plan.md`.

**Bugs found and fixed during the run (all pins/anchors, no
content):** the build script's first run failed partway on an
echoes-loop anchor appearing twice in `collectibles.py`; the
tree was reset and the script fixed (echoes rep count=2,
journals rep targets the `journal(jid)` lookup only — the
`validate_collectibles` journals loop must NOT take HUB6, same
as HUB3/4/5). Three more split-dict anchor bugs surfaced at
compile/validate time and were repaired in place (and the
script's anchors fixed to match): the `ambient.py` ENCOUNTERS
insert split the rooftop gardener entry; the `quests.py`
QUESTS insert split the beekeeper entry; the HUB6 validator
insert orphaned `validate_hub5_collectibles`'s return (its
tail lines became dead code inside the new function). The
`echo_validate` run then failed on 3 pins: the S0 conversation
list (fixed by moving the HUB6 `CONVERSATIONS.extend` to AFTER
the HUB5 extend, so journal order stays chronological — S0 now
has exactly four talks: painter, florist, postman, undertaker)
and two `menus.py` journal sums that did not yet include HUB6.
The `audit6.py` performance row-count note and the
`echo_validate.py` line-4467 print label from sprint 1 remain
stale prose, left as-is (only their conditions matter and those
pass). HD5-06's case text ("223 beats / 447 lines") is still
stale historical text, left as-is.

**Measured live totals (not added to doc totals): 1006 campaign
beats (1058 in data with 52 Rivers), 1202 triggers, 92 quests
(57 hub + 35 historic), 302 quest beats, 383 quest triggers, 238
dialogue beats / 480 options, 327 choice effects, 272
subtitled, 243 VO beats / 487 lines, 90 ambient encounters,
82 Echoes / 10 Ledger / 71 journals / 82 conversations, hub
mock 1128 actors (383 TriggerBox, 314 TargetPoint, 302 Note, 122
StaticMeshActor), 73 total commits, 473 QA cases all NOT RUN.**

**Validators:** `py_compile` clean; `echo_validate.py` PASSED
(incl. hub deep 6); `intro_validate.py` OK (92 quests);
`campaign_walk.py` PASSED 202 beats ending The Witness;
`mock_run.py --all` 0 failures, `mock_run.py hub` 0 failures
(1128 actors); `audit6.py` 0 FIX / 18 notes;
`deepen/deepen3/deepen4/deepen5_validate.py` PASSED;
`unreal_ready.validate_unreal_ready()` no errors; economy
validator no errors.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM).

**Still needs the laptop:** push all local commits from his
laptop (the Nov 22 487 MB bundle covers only through 831bb2b —
a fresh bundle is due after the sixth batch, on Hunter's go);
play the QA cases in PIE (all NOT RUN); import the 108 sourced
assets and create the 108 Material Instances; run the 12
Blender scripts and import the FBX props; MetaHumans, Echo car
mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, VO
recording. Everything in "Still needs the laptop" from §74
still stands.

## §78 — Sprint 4 of the sixth batch of 10: trials/anchors deepening 6 + trial-difficulty layer (Nov 22, 2026)

Eight new trial beats, one more gameplay beat per trial before its
Snap-Back — puzzle, stealth, or chase flavour, each with a fail
state that replays the beat itself (never a death, never a promised
checkpoint) and a consequence in prose: T2B.10c The Second Man
(pick — the laundry roof; the water-tank roof is the trap) and
T2B.10d The Roof Run (stealth); T3B.10a The Second Tail (chase,
3-turn checklist); T4B.5b The Crane Schedule (link — schedule →
real, survey → doctored, timetable → decoy) and T4B.5c The Night
Foreman (stealth); T5B.5b The Judge's Seal (pick — the brass seal;
the clerk's wax seal is the trap); T6B.5b The Car, Coming Back
(chase, 3-turn checklist); T7B.5b The Guard's List (pick — the
typed list; the printed roster is the trap). Six new anchor beats:
one more real-choice dialogue per anchor plus a Sight close that
reads the flag — A2B.7l The Boy at the Counter (tell him yes / say
nothing) + A2B.7m The Question, on the Counter; A3B.6l The Fifth
Warning (warn her a fifth time / stay silent) + A3B.6m The Door, in
the Present; A4B.7l The Ledger's Last Page (tell her yes / say
nothing) + A4B.7m The Name, in the Present. Each flag gets a line
in the epilogue library (`ANCHOR_LIBRARY_LINES`, read by
`anchor_lines()` for the JE.5 walk). 8 new patrol routes, each
starting on its served beat's trigger centre. 4 new trial puzzles
(ROOF_WATCH, CRANE_PAPERS/CRANE_PROOFS, JUDGE_SEALS, GUARD_LISTS),
all solving right and wrong. New `trials_difficulty.py`: one honest
note per trial (hard part, skill tested, retry cost) with
`validate_trials_difficulty()` pinning one entry per trial and
retry costs that name only real beats and real autosave checkpoints
— worst-case resumes T1→S04, T2→B12, T3→T2B.12, T4→T3B.12,
T5→T4B.7, T6→T5B.7, T7→T6B.7. Honest gap recorded there: the Josh
arc has no autosave checkpoints between ch. 6c (T3B.12) and ch. 17
(J17.4), so Trials 4–7 resume a long way back. Difficulty modes and
save-system behaviour unchanged. No new trial targets, no new anchor
eras, no 1939 Germany content, no new ripples/shifts/fixed-point
touches/micro-ripples.

**Bugs found while building:** the new A2B.7m trigger first reused
`TRG_A2_CounterPresent`, which already belonged to A2B.7g — the new
entry silently overwrote it; renamed to `TRG_A2_CounterGone`, and
the beat renamed from "The Counter, in the Present" (a duplicate of
A2B.7g's name) to "The Question, on the Counter". The part-3 build
script's `replace` sentinels were note strings, not substrings of
the inserted text — re-running it duplicated the TD import (4×),
the whole `_trials_anchors_deep6` function (2×), and the main()
call (2×); cleaned up by hand, sentinels fixed, script now re-runs
clean. The anchors mock includes rescue (75 beats / 80 triggers /
405 actors live, not the 404 in the handoff); anchors budget raised
400 → 450 on that measurement. The guide's mock row was stale in
two places (historic 1817 → 2112 live; design's first printed line
is the assets-new run, 97, not assets-existing, 185). The first
`echo_validate` run failed 57 times, all pins, no data bugs:
`echo_validate`'s own deep2/3/4/5 sections pin the same per-chapter
counts, `deepen4_validate` runs inside it and only knows
`D4.CHOICE_EFFECTS` (so the 6 deep6 anchor effects are mirrored
into `deepen4.py`, the deepening-5 shape), and the puzzles /
performance / QA / unreal-ready pins all had to move too.

**Totals (all re-measured live, not added): 1,020 campaign beats
(1,072 in data with 52 Rivers), 1,220 triggers, 92 quests (57 hub +
35 historic), 149 trial beats / 160 triggers, 64 anchor beats / 67
triggers, 241 dialogue beats / 486 options, 333 choice effects raw
(361 merged), 275 subtitled, 246 VO beats / 493 lines, 74 puzzles
(67 bare), 98 patrols (85 bare), trials mock 654 actors (budget
700), anchors mock 405 actors (budget 450), 480 QA cases all NOT
RUN, 74 total commits.**

**Validators:** `py_compile` clean; `echo_validate.py` PASSED
(incl. the new `_trials_anchors_deep6`); `intro_validate.py` OK (92
quests); `campaign_walk.py` PASSED 202 beats ending The Witness;
`mock_run.py --all` 0 failures (trials 654, anchors 405, intro 288,
hub 1128, josh 683, trial1 617, rivers 167, historic 2112, design
185, all 492); `audit6.py` 0 FIX / 18 notes;
`deepen/deepen3/deepen4/deepen5/deepen6_validate.py` PASSED;
`trials_difficulty.py` PASSED (7 trials, one entry each);
`unreal_ready.validate_unreal_ready()` no errors.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM).

**Still needs the laptop:** push all local commits from his
laptop (the Nov 22 487 MB bundle covers only through 831bb2b —
a fresh bundle is due after the sixth batch, on Hunter's go);
play the QA cases in PIE (all NOT RUN); import the 108 sourced
assets and create the 108 Material Instances; run the 12
Blender scripts and import the FBX props; MetaHumans, Echo car
mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, VO
recording. Everything in "Still needs the laptop" from §74
still stands.

## §79 — Sprint 5 of the sixth batch of 10: QA audit 14 + Unreal-ready pack refresh (Nov 22, 2026)

Full QA / readiness pass on HEAD `bc34a24` (74 local commits, nothing
pushed). Everything below was checked offline on this VM — no Unreal
Editor here, so nothing in this audit is a playtest result.

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (new `_qa_audit_14` section);
`intro_validate.py` OK (33 beats, 39 triggers, 92 quests, 10
states); `campaign_walk.py` PASSED (202 beats, 25 chapters, 73
dialogue picks, 12 puzzles, 5 live ripples, ending The Witness);
slices PASSED (53 / 66 / 34 beats); `Kit/tools/mock_run.py` all 14
targets 0 failures; `audit6.py` 0 FIX, 18 notes;
`deepen_validate` / `deepen3_validate` / `deepen4_validate` /
`deepen5_validate` / `deepen6_validate` / `hub_life_validate` /
`systems_deep_validate` all PASSED; `trials_difficulty.
validate_trials_difficulty()` `[]` and `hub_economy.
validate_economy()` `[]` when imported as `echo_kit.*` modules;
`unreal_ready.validate_unreal_ready()` as a module `[]` — no
errors, 108/108 override lines, 0/108 MIs created (expected,
laptop step).

**The drift this time — stale prose in places no guard read:**
(1) The Grok handoff's breakdown still said anchors (58) after
deepening 6 made it 64 — it summed to 1,014, not the live 1,020.
Now 64; the breakdown sums to 1,020. (2) The same doc's
`graphics_detail` list stopped at 6 while passes 7–10 exist. Now
1/3/4/5/6/7/8/9/10. (3) The QA doc's HD5-06 case still said VO
covers "223 beats / 447 lines". Now 246/493. (4) `audit6.py`'s
performance note still said the row-count pin was 23; the live
pin is 59 (`len(PF.MAP_BUDGET) == 59`). (5) `echo_validate.py`'s
side-content print label still said "20 new hub quests (75 total
incl. 30 historic), 102 new beats" while the checks beside it
pinned 92 quests / 302 quest beats. Now the label names what the
checks pin. (6) `MANIFEST.json`'s `derived` section was missing
`MI_Tile_Blue_Ceramic` even though the files are on disk (diff
157,986 B, rough 95,042 B, md5/sha256 verified this session), the
key is in `assets_sourced.py`, and the file-existence validator
passes 108/108 — file-existence is not manifest completeness.
Entry added in the `_generate.py` shape; the guard parses the
manifest and checks the entry and both files.

**Guard added:** new `echo_validate._qa_audit_14` checks the
handoff breakdown (anchors 64), the handoff graphics_detail list,
the HD5-06 case text (246/493), the audit6 row-count note (59),
and the manifest entry (key + both files on disk), and re-asserts
the register-dependent puzzle/patrol pins (74 / 98, 7 "a" keys).
The `_qa_audit_13` commit pin moved 74 → 75 with the commit
count, per the audit-13 precedent, and its audit-doc references
moved to `qa-audit-14.md`. The build guide header moved to 75
commits / sprint 5 of the sixth batch, its §8 audit reference to
`qa-audit-14.md`.

**A seventh stale-prose find, same class:** `audit6.py`'s own
doc-counts note hardcoded "its latest section is §78". It is now
computed live from `COOPER_BUILD_NOTES.md` (latest `## §N`
header), so the next sprint cannot stale it. It currently reads
§79.

**Register-dependent counts — re-verified, unchanged in shape:**
`puzzles.PUZZLES` is 67 on a bare import and 74 after
DP/D3/D4.register(); `patrols.PATROLS` is 85 / 98. Headline "98
patrols" is one registry: `historic_beats.HISTORIC_PATROLS`
holds 73 more specs, zero overlap — 171 patrol specs total in
the repo. Do not "fix" 98 to 171; 98 is the `PATROLS` pin.

**Save / difficulty / economy — no contradictions found:**
`SAVE_VERSION` 6; every trials-difficulty `worst_case_resume`
is a real autosave checkpoint (T1→S04, T2→B12, T3→T2B.12,
T4→T3B.12, T5→T4B.7, T6→T5B.7, T7→T6B.7) and every `retry_from`
is a real beat of its trial's chapter. Hub economy: payouts
40+30+50+20+35+25 = 200 scrip, max item 120 <= 200, no item
promises trust/timeline/trial/ripple/fixed point. The honest gap
stands: no autosave checkpoints between ch. 6c (T3B.12) and ch.
17 (J17.4), so Trials 4–7 resume a long way back — the
difficulty notes say so, not this sprint's to fix.

**QA inventory verified by parsing the table:** 480 case-id
cells, 480 distinct, 0 duplicates, 0 cases with any other status
(all NOT RUN). Every case range the build guide references
(VS/VS2/CE/VS3/SC/AD2/HS/RV/RV2/RV3/CW) exists with the right
counts. Largest families: T1 13, CW/RV3/VS/VS2/VS3 12, HS 11,
D4/NPC2 10. New families since audit 13: D10 8, HD6 7, TD6 7.

**Budget headroom (watch, not a breach):** josh 683/700,
design 185/200 unchanged since audit 13; anchors 405/450 (budget
raised 400 → 450 in deepening 6, headroom back); historic
2112/2200 — the next historic pass must raise it first. Hub
1128/1250, trials 654/700, rivers 167/200, intro 288/400,
trial1 617/700, all 492/600.

**Counts after this tranche (no new content — audit + docs +
pack refresh only):** 1,020 campaign beats (1,072 in the data
with the 52 Rivers interludes), 1,220 triggers, 92 quests (57 hub
+ 35 historic), 241 dialogue beats / 486 options (333 choice
effects raw, 361 merged), 275 subtitled, 246 VO beats / 493
lines, 143 Josh beats, 21 ending lenses, 82 conversations, 74
puzzles, 98 patrols, 63 combat encounters, 13 weapons, 23
cinematics, 13 set pieces, 13 camera rails, 4 state machines,
108 texture keys / 33 models / 15 HDRIs, `Imported/` 517 files
~424 MB, 28 audio files / 67 SFX / 35 music cues, save v6,
**480 QA cases all NOT RUN**. Journal 82 Echoes / 10 Ledger / 71
journals / 82 conversations. Full audit in `Docs/qa-audit-14.md`.
This completes the sixth batch of 10.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami
High name, save-Ava/Isabella branching, ending-lens gating, no
1939 Germany content. No Unreal run, PIE, MRQ render, or
in-engine screenshot. No push (no git auth on this VM). No bundle
built or uploaded — that needs Hunter's go.

**Still needs the laptop:** push all 75 local commits from his
laptop (the Nov 22 487 MB bundle covers only through 831bb2b — a
fresh bundle is due now that the sixth batch is complete, on
Hunter's go); play the QA cases in PIE (all NOT RUN); import the
108 sourced assets and create the 108 Material Instances; run
the 12 Blender scripts and import the FBX props; MetaHumans, Echo
car mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, VO
recording. Everything in "Still needs the laptop" from §74
still stands.

## §80 — Sprint 1 of the seventh batch of 10: audio deepening 5 (Nov 22, 2026)

The five new H31–H35 historic maps had no sound of their own, and
the hub's new economy layer (scrip, safe house) had none either.
This pass fills those six gaps with six new public-domain files,
six new SFX events, and six new music cues — plus the first mix
table, so the mix can never drift from the sound design.

**Built:** 6 new files on disk in `Content/ECHO/Imported/Audio/Wikimedia/`
(all Wikimedia Commons, public domain, SHA-1 verified against the
Commons API, durations ffprobe-measured):
- `telephone_ring.ogg` (2.11 MB, 40.12 s) — File:Telephone.ogg
  (Dsw4) — a touch-tone telephone being dialed, and the ring from
  the earpiece. Bell's workshop H31B.7. Honest catch: the file is
  a MODERN touch-tone dial — the dial tones are a known
  anachronism for 1876; the game uses the earpiece ring only, and
  the laptop trims to the ring.
- `steam_engine.ogg` (900 KB, 45.40 s) — File:Steam engine.ogg
  (aradlaw, PDSounds 632) — a steam engine. The Menlo Park steam
  plant driving the dynamo, H32B.2.
- `dune_breeze.ogg` (423 KB, 32.55 s) — File:Gentle breeze and
  birds singing.ogg (ezwa) — a gentle breeze with a blackcap and a
  chaffinch. The Kitty Hawk dunes, H33B.1.
- `airplane_cabin.ogg` (281 KB, 20.01 s) — File:Sound in air plane
  2.ogg (ezwa, PDSounds 460) — the cabin drone of a propeller
  airplane, microphone away from the computer. The Vega, H34B.2.
- `morse_beeps.ogg` (17.6 KB, 6.33 s) — File:Morse code.ogg
  (Koen Timmermans) — beeps spelling "morse code". The lunar
  module's radio, H35B.2. Used as radio beeps, not as a message.
- `fireplace_burning.ogg` (511 KB, 25.50 s) — File:Dry grass
  burning in open fireplace.ogg (ezwa) — dry grass burning in an
  open fireplace. The safe-house hearth (L_Josh_FAR). The fuel is
  dry grass, not logs; the crackle is the point.

Fetch story, same as the first four audio sprints:
upload.wikimedia.org rate-limited the shared egress IP (HTTP 429,
Wikimedia Error pages), so five of the six came down through the
Wayback Machine mirror of the same Commons files — steam_engine
needed the dated Wayback snapshot 20260831171029 (the `2id_` form
failed for it; the direct 429 page and the failed mirror attempt
were deleted, never committed); fireplace_burning came down direct.
The SHA-1s match the Commons API exactly, so the bytes are the same
files, whatever host served them. **Fifteen files found and
REJECTED, on the record:** File:Quindar tones.ogg (CC BY-SA 3.0),
File:Quindar Opening.ogg (CC BY-SA 4.0), File:Fire burning.ogg
(CC BY-SA 4.0), File:Dynamo.ogg (CC BY-SA 4.0), File:Motor.ogg
(CC BY-SA 4.0), File:Tatra RT6N1 Engine Sound.ogg (CC BY-SA 4.0),
File:Wind in Swedish pine forest at 25 mps.ogg (CC BY-SA 4.0),
File:20221229 - Abisko Turiststation at night - Wind and snow.wav
(CC BY-SA 4.0), File:Rain and wind in London 2026 08 28.wav
(CC BY-SA 4.0), File:Larus argentatus - European Herring Gull
XC436943.mp3 (CC BY-SA 4.0), File:FlightBeem.ogg (CC BY 4.0),
File:Kettle whistle.ogg (CC BY-SA 3.0), File:Tea kettle
whistle.ogg (CC BY-SA 4.0), File:Can opener.ogg (CC BY-SA 3.0),
File:Match.ogg (CC BY-SA 4.0) — none is public domain, so none was
downloaded, per the repo's public-domain-only rule for sourced
audio. File:Radio.ogg is public domain but is a spoken
pronunciation of the word "radio", not a sound effect — also not
in the repo. Four more public-domain files were verified and left
for a later sprint: File:Gull 1.ogg and File:Gull 2.ogg (herring
gulls, the Kitty Hawk beach layer), File:Sound in air plane 1.ogg
(the cabin drone with a computer hum in the recording — take 2 is
the clean one), File:Sputnik.ogg (a beep signal whose Commons
description is blank and whose provenance is hedged as "possible
... labeled as Sputnik", so it is not used); plus the two from
deepening 4 still waiting: File:Starting a car and driving.ogg
(the Echo dashboard) and File:Boat by a wharf 1.ogg (the
Alexandria harbour). (QA AU5-06 guards the fifteen rejections.)

**Systems:** 6 new SFX events in `audio.py` (telephone_ring,
steam_engine, dune_breeze, airplane_cabin, morse_beeps,
fireplace_burning), each naming its beat / map; 6 new music cues
(bell H31B.1, edison H32B.1, wrights H33B.1, earhart H34B.1,
armstrong H35B.1, safehouse Q_S3_APPRENTICE.B6 — the print-shop
quest's last beat, when the FAR paper exists to be read aloud by
the fire). 5 new footstep surfaces for the H31–H35 maps (Boston
and Menlo Park: wood; Harbour Grace quay: concrete; Kitty Hawk
dunes and the Moon: the snow-crunch event stands in for dune sand
and regolith until a file is sourced — flagged as a stand-in, not
a match). Totals now: **41 music cues, 73 SFX events, 34 sourced
audio files, 54.1 MB total audio** (largest single file still
waves.ogg, 17.4 MB; largest new file 2.1 MB — no new file over the
15 MB trim flag).

**Mix table (new `audio_mix.py`):** per-map ambient level (low /
medium / high — a relative design value, NOT a dB number; nothing
was measured in a room and no dB figure is claimed) and a ducking
rule per map (a key of `audio.MIX_DUCKING`): the five H31–H35 maps
plus the safe house (L_Josh_FAR, low, line-only ducking — no
choice is open there). Plus a loudness label per music cue
(quiet / moderate / loud — design intent, not a measured peak,
since the cues are library music to be sourced, not files on
disk). The validator pins that every label is one of the three and
that no map carries two loud cues at once; the only loud cues are
the convoy chase and lockdown, on different maps (L_Josh_Riverside
vs L_Josh_Campus). The Moon row is low by design — no air, no
ambience bed, only the beeps.

**Validators (all offline, no Unreal):**
- `audio.validate_audio()` — no errors (34 files on disk, every
  SHA-1 matching the Commons API; safehouse trigger verified as a
  real quest beat).
- `audio_mix.validate_audio_mix()` — no errors (41 labels, 41 cue
  maps, 6 mix rows, loud cues exactly [convoy, lockdown]).
- `echo_validate.py` — PASSED (pins moved 35 → 41 cues, 67 → 73
  SFX, 28 → 34 files, QA 480 → 486; new `_audio_mix` section;
  audit-13/14 commit pins moved 75 → 76 with the commit count,
  per the audit-13 precedent, and audit-14's sprint string moved
  to "sprint 1 of the seventh batch" with the guide header).
- `intro_validate.py` — OK (33 beats, 39 triggers, 92 quests).
  `campaign_walk.py` — PASSED (202 beats, ending The Witness).
  `mock_run.py --all` — 0 failures. `audit6.py` — exit 0, 0 FIX /
  18 notes. `deepen` / `deepen3` / `deepen4` / `deepen5` /
  `deepen6` — all PASSED. `py_compile` clean.
- QA cases AU5-01–AU5-06 added, all NOT RUN — **486 distinct QA
  cases, all NOT RUN**.

**Pre-existing drift fixed while editing the audio doc:** its §1
still said 29 music cues / 61 SFX / 114 VO beats / 229 lines from
Nov 21 (deepening 4 never moved those lines) — now 41 / 73 /
246 / 493, the live values.

**Counts after this tranche:** unchanged gameplay — 1,020 campaign
beats (1,072 in the data with the 52 Rivers interludes), 1,220
triggers, 92 quests, 241 dialogue beats / 486 options, 275
subtitled, 246 VO beats / 493 lines, 74 puzzles, 98 patrols, 63
combat encounters, 13 weapons, 23 cinematics, 13 set pieces, 13
camera rails, 4 state machines, 108 texture keys / 33 models / 15
HDRIs, `Imported/` 517 files ~424 MB, 34 audio files / 73 SFX /
41 music cues, save v6, **486 QA cases all NOT RUN**. No new beats,
maps, chapters, ripples, or gameplay.

**NOT decided here:** T1_LOOK untouched ("night"). Q1–Q10 still
open. Miami High name, save-Ava/Isabella branching untouched.
No 1939 Germany content. No VO recorded. No audio was played or
heard here — the mix table is a table, not a mix session.

**Still needs the laptop:** push all local commits from his laptop
(now 76 after this commit — the Nov 22 487 MB bundle covers only
through 831bb2b, and a fresh bundle is due after the seventh batch,
per Hunter Nov 22); import the 34 audio files as SoundWaves, build
the 6 audio Blueprints per `audio.AUDIO_BLUEPRINTS`, wire the mix
table into MS_ECHO_Music, trim telephone_ring.ogg to the ring, and
run AU5-01–AU5-06 in PIE (all NOT RUN); MetaHumans, Echo car,
Material Instances, lighting bake, first real screenshot.
Everything in "Still needs the laptop" from §79 still stands.

## §81 — Sprint 2 of the seventh batch of 10: combat/weapons deepening 7 + combat fairness (Nov 22, 2026)

Full plan: `Docs/gameplay-deep-7.md`.

**Built:** 9 new encounters in `Content/Python/echo_kit/combat_deep7.py`
(same shape as combat_deep6 — `cover`, `detection`, `checkpoint`,
`tuned()`, `validate_combat_deep7()`), 18 new cover points in
`combat.py`, 1 new weapon in `weapons.py` (fireman's axe, melee, 35
dmg, 150 cm, infinite, unlock J07.3), a `WEAPON_BALANCE` entry for it
in `difficulty.py`, and the combat-fairness layer in new
`Content/Python/echo_kit/combat_fairness.py` (72 entries, one per
encounter across all eight modules; generator kept at
`/tmp/gen_fairness.py`).
- Historic: CE7_h31_boston (H31B.4, stealth), CE7_h32_menlo (H32B.4,
  stealth), CE7_h33_kittyhawk (H33B.4, stealth), CE7_h34_harbour
  (H34B.4, stealth), CE7_h35_moon (H35B.4, stealth) — stealth
  overlays on the .4 puzzle beats, same as deepening 5/6. No
  firefight in the field: a gun in the room with the figure being
  saved is not the pressure this game wants.
- Hub (first combat pass to reach the hub quests): CE7_hub_undertaker
  (Q_S0_UNDERTAKER.B3, stealth), CE7_hub_captain (Q_S2_CAPTAIN.B3,
  stealth), CE7_hub_apprentice (Q_S3_APPRENTICE.B3, stealth),
  CE7_hub_icehouse (Q_S4_ICEHOUSE.B3, stealth_to_firefight, Josh's
  pistol, waves story [1] / normal [1,1] / hard [2,1], 4 Hard rounds
  vs 3 Hard enemies — the floor holds). A hub encounter's "chapter"
  is its state (S0 / S2 / S3 / S4), checked against the quest's own
  `available_in` — no quest was re-chaptered to fit the combat
  shape. The icehouse fight is avoidable entirely by staying behind
  the ice block, and ducking ends it; the keeper is never the
  fight's target and is never in danger on screen.
- Fairness: the 9 new entries are hand-written from each encounter's
  own fiction; the 63 earlier entries were derived from each
  encounter's own data by a fixed per-kind rule (detection-note
  first sentence or first bark; warning stealth 4.0 / stealth-to-
  firefight 3.0 / firefight 3.0 / spider 8.0 / elevator 6.0 s;
  escape route names the encounter's own first cover point and
  checkpoint). Every warning is a DESIGN-TIME value, not measured —
  nothing has been played in Unreal. The validator pins the floor:
  2.0 s. Minimum warning in the table is 3.0 s.

**Validators (all offline, no Unreal):** `py_compile` clean;
`combat_deep7` PASSED (9 encounters, TAKEN_BEATS cross-checked
against the seven earlier modules — 62 entries, J15.3 counted once);
`combat_fairness` PASSED (72 entries, min warning 3.0 s);
`weapons` PASSED (14 weapons); `difficulty` PASSED;
`echo_validate.py` PASSED (new `_combat_deep7` section);
`intro_validate.py` OK (33 beats, 39 triggers, 92 quests);
`campaign_walk.py` PASSED (202 beats, ending The Witness);
`mock_run.py --all` — 0 failures; `audit6.py` — exit 0, 0 FIX / 18
notes.
- QA cases CD7-01–CD7-09, WP5-01, DF5-01, CF7-01 added, all NOT RUN
  — **498 distinct QA cases, all NOT RUN**.

**Bugs caught by the validators, all before commit:** the first
fairness run failed 10 entries — escape routes name cover points by
their short names ("the workbench", not "Cover_Workbench"), so the
check now matches the short name with spaces removed, and the spider
encounter's escape now names its hide spot. Four stale weapons pins
in `echo_validate.py` (`_combat_deep3/4/5/6` at 13 / 10) moved to
14 / 11 with the content; `_combat_deep4`'s total-encounter check
moved 63 → 72; `_combat_deep6`'s weapon-balance pin moved 2 → 3 and
`difficulty.py`'s own balance-notes pin moved to the three weapons.
The QA inventory pin moved 486 → 498, the Grok handoff's "Every QA
case (486" → 498, and the audit-13/14 commit pins moved 76 → 77 with
the commit count, per the audit-13 precedent (audit-14's sprint
string moved to "sprint 2 of the seventh batch" with the guide
header). The build guide header moved to 77 commits / sprint 2 of
the seventh batch, its combat count 63 → 72 and its QA count
480 → 498 (the 480 was itself stale since the audio sprint).

**Counts after this tranche:** 1,020 campaign beats (1,072 in the data
with the 52 Rivers interludes), 1,220 triggers, 92 quests (57 hub +
35 historic), 241 dialogue beats / 486 options, 275 subtitled, 246 VO
beats / 493 lines, 143 Josh beats, 21 ending lenses, 82 conversations,
74 puzzles, 98 patrols, **72 combat encounters, 14 weapons**, 23
cinematics, 13 set pieces, 13 camera rails, 4 state machines, 108
texture keys / 33 models / 15 HDRIs, `Imported/` 517 files ~424 MB,
34 audio files / 73 SFX / 41 music cues, save v6, **498 QA cases all
NOT RUN**. No new beats, quests, maps, chapters, ripples, or gameplay
— combat pressure on nine existing beats, one new weapon, and a
fairness layer over all 72 encounters.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** push all 77 local commits from his laptop
(the Nov 22 487 MB bundle covers only through 831bb2b — a fresh
bundle is due after the seventh batch, on Hunter's go); play the QA
cases in PIE (all NOT RUN, including the 12 new ones); import the 108
sourced assets and create the 108 Material Instances; run the 12
Blender scripts and import the FBX props; MetaHumans, Echo car mesh,
weapon meshes (including the fireman's axe), NPC Blueprints, UMG
save-slot screens, VO recording. The fairness warnings are design-time
values — the CD7 and CF7 cases are the in-engine check that they hold.
Everything in "Still needs the laptop" from §80 still stands.


## §82 — Sprint 3 of the seventh 10: Josh deepening 6 (Nov 22, 2026)

12 new Josh beats, all dialogue beats with a player choice (24
CHOICE_EFFECTS), each with a save flag and a field-note journal.
Focus: Josh's relationships with Ava, Dylan and Charlie after the
H31–H35 quests (what saving a historic figure does to a teenager
who remembers the original timeline), and Josh's first reactions
to the hub-economy scrip system and the new hub quests
(undertaker, clockmaker, ferry captain, print-shop apprentice,
icehouse keeper, lighthouse keeper's daughter). 3 new ending
lenses, all on SECOND options so the walk still ends The Witness:
the_uncounted (let_squad_keep_ledger), the_cold
(took_ice_short_keeper), the_dark_lamp (told_daughter_lamp_dark).
New continuity layer: Content/Python/echo_kit/josh_continuity.py
(CONTINUITY + validate_josh_continuity()) — every reference is an
earlier Josh beat on the main path, every retell is a real quest
told in-beat (name check on the beat's own text). Wired into
echo_validate.py as _josh_deep6().

Files touched: josh_beats.py (BEATS, DIALOGUE, TRIGGERS),
dialogue.py (24 CHOICE_EFFECTS), vo_script.py (12 beats / 24
lines), lighting.py (12 BEAT_LIGHTS, labels already on-map),
accessibility.py (12 SPEAKERS), collectibles.py
(JOSH6_JOURNALS + validate_josh6_collectibles() + journal()
wiring), menus.py (Journal tab + expected-sum check),
epilogue.py (3 lenses, ending_for(), KEPT_FLAGS_EXACT,
validate_epilogue deepening-6 block), game_state.py
(NGPLUS_CARRY_FLAGS_EXACT), campaign_walk.py (214 beats, middle
59, picks 85, boundaries [0, 53, 120, 128, 137, 146, 156, 164,
171, 179, 214]), vertical_slice_2.py (67 beats, 24 picks),
vertical_slice_3.py (35 beats, 17 picks),
deepen3_validate.py (155 Josh beats in order, per-chapter pins),
Kit/tools/mock_run.py (slice pins 67 / 35), editor_tools.py
(docstring pins), echo_validate.py (_josh_deep6 + 143→155 pins in
_josh / deep2–5 + per-chapter pins in deep3/4/5 + VO 258/517 +
subtitled 287 + lenses 24 + slices 67/35 + campaign 214/59 + QA
inventory 510 + audit-13/14 doc-string pins),
performance.py + audit6.py (josh mock count, re-measured live),
Docs/josh-epilogue-deep6-plan.md (new), Docs/UNREAL-BUILD-GUIDE.md,
Docs/GROK-HANDOFF.md, Docs/campaign-walk.md, Docs/qa-playtest.md
(JD6/EL6 rows, header counts), Docs/vo-script.md,
Docs/vertical-slice-2.md, Docs/vertical-slice-3.md.

New totals (live): 155 Josh beats; 1032 campaign beats (1084 in
data); 1232 triggers; 253 dialogue beats / 510 options; 287
subtitled; VO 258 beats / 517 lines; 24 ending lenses; 83
journals; 510 QA cases, all NOT RUN. Full walk 214 beats ending
The Witness; slice 3 cold walk 35 beats ending The Quiet Return.
Josh mock actor count: 719 (measured live with Kit/tools/mock_run.py
josh, 0 failures: 181 TriggerBox, 180 TargetPoint, 179 StaticMeshActor,
150 Note, 20 PointLight, 5 PlayerStart, 3 DirectionalLight, 1 SpotLight).
Was 683; +36 = 12 triggers + 12 checkpoint TargetPoints + 12 beat
notes. Budget raised 700 -> 750 on the hub/historic precedent.

Honest gaps, same as before: no Unreal run, no PIE, no screenshot;
all QA NOT RUN; the 12 Blender scripts are syntax-checked only;
the ending-lens gating question is still Hunter's call.


## §83 — Sprint 4 of the seventh 10: cinematics + set pieces deepening 4 (Nov 22, 2026)

6 new cinematic sequences + 3 new set pieces + a cinematic-continuity
table, all on the moments the game still showed only in text: the five
H31–H35 hold beats (Bell's first call, Edison's bulb, the Wright
Flyer lifting off, Earhart's takeoff, Armstrong's first step) and the
print-shop apprentice's night press run.

**Built:** 6 sequences in `cinematics.py` (23 → 29, each 384 frames /
4 shots, each with a `CINE_META` entry and an MRQ preset spec — the
specs are auto-generated from `SEQUENCES`, so no manual MRQ edit):
`LS_Historic_Boston1876` (ch. 13b / H31B.7, cue bell), `LS_Historic_MenloPark1879`
(H32B.7, edison), `LS_Historic_KittyHawk1903` (H33B.7, wrights),
`LS_Historic_HarbourGrace1932` (H34B.7, earhart), `LS_Historic_Moon1969`
(H35B.7, armstrong), `LS_Hub_PressRun` (ch. 7 / Q_S3_APPRENTICE.B3,
surveillance). 6 new narration captions in `accessibility.NARRATION`
(41 → 47); subtitled beats 287 → 293 (none of the six is a dialogue
beat, so the overlap stays 7). **3 new set pieces + 3 camera rails**
in `setpieces.py` (13 → 16): `wright_liftoff` (H33B.7, the wind drops
→ checkpoint), `moon_step` (H35B.7, spotted → checkpoint), `press_run`
(Q_S3_APPRENTICE.B3, the Squad van passes → checkpoint). **New
`cinematics_continuity.py`**: for each new sequence, the earlier
sequence it follows, what it assumes, and its quest — the validator
proves every follows reference is an older sequence whose beat is on
the 214-beat campaign walk (B01 for all five historic arrivals, J12.1
for the press run), so no sequence assumes the player has seen a side
quest they may not have played. No new state machine — all three
pieces are pure event lists.

**Shape decisions worth knowing:** (1) each sequence's note says the
moment is the hold itself — gameplay, not staged — and the validator
pins that phrase on all six; (2) the three pieces SHARE their
cinematic's beat (unlike deepening 3, where pieces sat on different
beats), because the piece is the scripted moment inside the beat the
cinematic frames — the validator pins the sharing; (3) the Moon step
is lit by the sun only, no atmosphere, shadows black (graphics pass
10), pinned in the note; (4) the press run never stages the van's
search, in the cinematic or the piece — pinned in both notes.

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (new `_cinematics_deep4` section);
`intro_validate.py` OK (33 beats, 39 triggers, 92 quests);
`campaign_walk.py` PASSED (214 beats, ending The Witness);
`Kit/tools/mock_run.py --all` 0 failures; `audit6.py` main() exit 0,
0 FIX / 18 notes; `cinematics_continuity.py` standalone PASSED (6
sequences, all follows on the main path).

**Pins that had to move (all caught by failing runs, no content bugs):**
the `_cinematics` / `_cinematics_deep2` / `_cinematics_deep3`
sequence pins 23 → 29; NARRATION pins 41 → 47 (deep2 + deep3, and
the second subtitled pin lives in `_accessibility`, not deep3 — the
build script failed once on that, fixed with count=2); subtitled pins
287 → 293 (deep3 + `_accessibility`); pieces/rails pins 13 → 16
(`_setpieces`, deep2, deep3); the `_editor_tools` build_cinematics
frame-count dict (6 new 384 entries); QA inventory pin 510 → 519
(CN4-01–CN4-06 / SP5-01–SP5-03, all NOT RUN); audit-13/14 commit pins
78 → 79 and QA pins 510 → 519, sprint string to "sprint 4 of the
seventh batch" (audit-13 precedent); **design mock 185 → 209 (88
dressing + 121 cameras) and budget 200 → 250** — the 24 new shots
outgrew the 200 budget, hub precedent, pinned live in `_performance`
and `_cinematics_deep4`; audit6 found 4 more FIXes after the first
green run, all subtitled drift in the audit's own claims table and
two doc strings (`Docs/game-systems.md`, `Docs/audio-menus-accessibility.md`
— narration 41 → 47, "6 more with cinematics deepening 4") — fixed,
audit6 now 0 FIX. The build guide header also carried a stale QA
count (498, stale since the audio sprint) — corrected to 519 with the
header move. **Pre-existing drift found, not fixed:** the editor
checklist "build josh" step still says "647 actors" (live josh mock
is 719 since Josh deepening 6) — no validator reads that string; it
belongs to the next audit sweep, not this sprint.

**Counts after this tranche:** 1,032 campaign beats (1,084 in the data
with the 52 Rivers interludes), 1,232 triggers, 92 quests (57 hub +
35 historic), 253 dialogue beats / 510 options, 293 subtitled, 258 VO
beats / 517 lines, 155 Josh beats, 24 ending lenses, 83 journals, 74
puzzles, 98 patrols, 72 combat encounters, 14 weapons, **29 cinematics,
16 set pieces, 16 camera rails**, 4 state machines, 108 texture keys /
33 models / 15 HDRIs, 34 audio files / 73 SFX / 41 music cues, save v6,
**519 QA cases all NOT RUN**. No new beats, quests, maps, chapters,
ripples, or gameplay.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** push all 79 local commits from his laptop
(the Nov 22 487 MB bundle covers only through 831bb2b — a fresh
bundle is due after the seventh batch, on Hunter's go); play the QA
cases in PIE (all NOT RUN, including the 9 new ones); import the 108
sourced assets and create the 108 Material Instances; run the 12
Blender scripts and import the FBX props; MetaHumans, Echo car mesh,
weapon meshes, NPC Blueprints, UMG save-slot screens, VO recording.
Everything in "Still needs the laptop" from §82 still stands.


## §84 — Sprint 5 of the seventh 10: QA audit 15 + Unreal-ready pack refresh (Nov 22, 2026)

Audit + docs + pack refresh only — no new beats, quests, maps, or assets.
8 stale claims fixed, all in places no guard read, plus a duplicated QA
block and two stale failure messages inside the guards themselves.

**Drift found and fixed:**
1. `editor_tools.py` checklist "build josh" still said "647 actors"
   (live josh mock 719 since Josh deepening 6) — now "5 Josh maps,
   719 actors". Audit 12 checked the checklist's hub actors, anchor
   beats, cinematics and VO beats, but not the josh step or the audio
   file count.
2. Same checklist "menus + audio" still said "28 audio files on disk"
   (live 34 since audio deepening 5) — now "34 audio files on disk".
3. Build guide §8 table: audit6 row "subtitled 287" → 293 (cinematics
   deepening 4 added 6 narration captions); mock_run row "josh 683,
   design 185" → 719 / 209. §8 echo_validate row "graphics detail
   1/3/4" → 1/3/4/5/6/7/8/9/10. §6 lighting sentence stopped at
   graphics_detail5 — now names passes 6–10 (9 + 7 + 5 + 5 + 5
   lighting-polish entries, 30 dressing items each, measured live).
4. Import-folder size: "~424 MB" in the guide header + §0 and the
   handoff, "~187 MB" in the assets checklist step 1 — live `du -sh`
   is ~428 MB, 523 files (297 texture + 157 model + 15 HDRI + 34
   audio + 18 derived + 2 manifests). Assets doc §1 totals paragraph
   stopped at the seventh pass (~345 MB, 430 files); it now carries
   the tenth-pass total too. The §1 per-pass lines are dated logs and
   were left alone.
5. `Docs/qa-playtest.md` had the CN4/SP5 block twice (lines 691–699
   and 700–708): 528 case rows, 519 distinct ids. The validator's pin
   counts distinct ids, so it passed with the duplication in place.
   Second copy deleted; now 519 rows / 519 distinct, 0 duplicates.
6. QA case texts quoting pre-sprint totals: VO-01 and VO2-01 "114
   beats, 229 lines" → 258 / 517; HD2-06 re-scoped to "covers the 6
   new B5 dialogues"; CN3-06 re-scoped to "the 23 sequences through
   deepening 3"; AU4-05 "28 files ... 35 cues / 67 SFX / 28 files" →
   "34 files ... 41 cues / 73 SFX / 34 files". The SHA-1 claim in
   AU4-05 is untouched (still true).
7. Guard messages themselves: `_qa_audit_13` checked "79 local
   commits" but its message said 78, and its handoff message said
   "510 QA cases" while checking 519. Both now name the count the
   check pins.

**Guard added:** `echo_validate._qa_audit_15` checks the checklist
strings (josh 719, 34 audio files), the guide §8 rows (subtitled 293,
josh 719 / design 209, graphics detail list to 10), the guide §6
lighting list (reaches graphics_detail10), ~428 MB in the guide /
handoff / assets checklist, the assets §1 tenth-pass totals (523
files), the QA case texts (VO-01, VO2-01, HD2-06, CN3-06, AU4-05),
and 519 QA rows with 519 distinct ids. It re-asserts the
register-dependent puzzle/patrol pins (74 / 98, 7 "a" keys). The
`_qa_audit_13` / `_qa_audit_14` commit pins moved 79 → 80, the sprint
string to "sprint 5 of the seventh batch", and all "qa-audit-14.md"
references in the guards and the pack to qa-audit-15.md. New
`Docs/qa-audit-15.md` (supersedes audit 14 as the state of record).

**Validators (all offline, no Unreal):** `py_compile` clean;
`echo_validate.py` PASSED (incl. new `_qa_audit_15`);
`intro_validate.py` OK (33 beats, 39 triggers, 92 quests);
`campaign_walk.py` PASSED (214 beats, ending The Witness);
`Kit/tools/mock_run.py --all` 0 failures (per-stage: intro 288, hub
1128, josh 719, trials 654, anchors 405, historic 2112, trial1 617,
rivers 167, design 209 assets-existing / 121 assets-new, slice 905,
slice2 719, slice3 719, ripple 728/729);
`audit6.py` main() exit 0, 0 FIX / 18 notes; `deepen` / `deepen3` /
`deepen4` / `deepen5` / `deepen6` / `hub_life` / `systems_deep`
validators all PASSED; slices PASSED (53 / 67 / 35); combat fairness,
audio mix, Josh continuity, cinematics continuity, trials difficulty,
hub economy, unreal_ready all `[]` — no errors.

**Counts after this tranche (all re-measured live, unchanged — audit
sprint):** 1,032 campaign beats (1,084 in the data with the 52 Rivers
interludes), 1,232 triggers, 92 quests (57 hub + 35 historic), 253
dialogue beats / 510 options, 293 subtitled, 258 VO beats / 517
lines, 155 Josh beats, 24 ending lenses, 83 journals, 74 puzzles,
98 patrols, 72 combat encounters, 14 weapons, 29 cinematics, 16 set
pieces, 16 camera rails, 4 state machines, 108 texture keys / 33
models / 15 HDRIs, 34 audio files / 73 SFX / 41 music cues, save v6,
**519 QA cases all NOT RUN** (except 2 BLOCKED open-decision rows).
Budgets: josh 719/750, design 209/250, anchors 405/450, historic
2112/2200, hub 1128/1250.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** push all 80 local commits from his laptop
(the Nov 22 487 MB bundle covers only through 831bb2b — a fresh
bundle is due after the seventh batch, on Hunter's go); play the QA
cases in PIE (all NOT RUN, including the 9 new CN4/SP5 rows now
deduplicated); import the 108 sourced assets and create the 108
Material Instances; run the 12 Blender scripts and import the FBX
props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, UMG
save-slot screens, VO recording. Everything in "Still needs the
laptop" from §82 still stands.

## §85 — Sprint 1 of the eighth 10: historic quests H36–H40 (Nov 22, 2026)

Tesla (1888 New York), Babbage (1837 London), Hopper (1952
Philadelphia), Braille (1829 Paris), Ride (1983 Cape Canaveral) —
same shape as H1–H35, all five figures' dates/facts web-verified
before use. 40 beats, 50 triggers (10 per quest), 5 quests, 5
greybox maps, 5 puzzles (Tesla link, Babbage order, Hopper pick
A-0, Braille link, Ride order), 5 Echoes + 5 notes, 5 save flags,
5 lighting rigs + 5 establishing shots, 8 hub ambient encounters,
5 VO beats (10 lines). Full plan doc: `Docs/historic-h36-h40-plan.md`.

**Drift found and fixed:**
1. Trigger headline corrected by live measurement: the handoff first
   said 1,292 triggers (1,232 + 60 assumed), but the audit-15
   convention counts 10 triggers per historic quest, not 12, so the
   real delta is +50 and the headline is 1,282. Same miscount sits
   in `Docs/historic-h31-h35-plan.md` ("60 triggers (12 per quest)")
   while listing the same 10 items — left as the at-the-time record
   in that dated doc, noted here.
2. `echo_validate.py` `_quests` `_hist_ch` map missed the five new
   quest ids (KeyError on Q_HIST_NEWYORK1888 on the first run).
3. Five `len(Q.QUESTS) == 92` checks across echo_validate's dialogue /
   epilogue / menus / accessibility / audit sections (92 → 97).
4. `collectibles.validate_collectibles` pins historic echoes/notes
   twice — the `!= 35` comparison AND the message string; fixing
   only the message left a "40, expected 40" failure (35 → 40 both).
5. Hold triggers live in HB.TRIGGERS as the B.7 beat triggers
   (kind "hold"), exactly like H1–H35 — quest_beats.py was not
   touched; the handoff's "5 hold triggers in QB.TRIGGERS" line was
   a mis-plan, not a missing edit.

**Counts after this tranche (all re-measured live):** 1,072 campaign beats (1,124 in the data with the 52 Rivers
interludes), 1,282 triggers, 97 quests (57 hub + 40 historic), 258
dialogue beats / 520 options, 298 subtitled, 263 VO beats / 527
lines, 155 Josh beats, 24 ending lenses, 88 journals, 79 puzzles,
98 patrols, 72 combat encounters, 14 weapons, 29 cinematics, 16 set
pieces, 16 camera rails, 4 state machines, 108 texture keys / 33
models / 15 HDRIs, 34 audio files / 73 SFX / 41 music cues, save v6,
**520 QA cases all NOT RUN** (except 2 BLOCKED open-decision rows).
Budgets: josh 719/750, design 209/250, anchors 405/450, historic
2407/2500, hub 1128/1250.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** push all 82 local commits from his laptop
(the Nov 22 487 MB bundle covers only through 831bb2b — a fresh
bundle is due after the eighth batch, on Hunter's go); play the QA
cases in PIE (all NOT RUN, including the new HS-12 case); import the 108 sourced assets and create the 108
Material Instances; run the 12 Blender scripts and import the FBX
props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, UMG
save-slot screens, VO recording. Everything in "Still needs the
laptop" from §84 still stands.

## §86 — Code sprint 2: combat in C++ (Nov 22, 2026)

Hunter asked for more real code, not scripting. Sprint 1 built the
core module; this sprint builds combat in C++: weapons, the
encounter director, and the combat component — the runtime mirror
of combat.py / combat_deep*.py / combat_fairness.py / weapons.py /
difficulty.py. Written and validator-checked, NOT compiled (no
Unreal toolchain on this VM). Full doc: `Docs/cpp-combat.md`.

**New files:**
- `Source/ECHO/Public/EchoCombatTypes.h` + `Private/EchoCombatTypes.cpp`
  — shared types: difficulty / weapon / encounter / alert enums,
  FEchoWeaponData / FEchoCoverPoint / FEchoEncounterFairness /
  FEchoEncounterSpec, detection constants (45 %/s, 6 %/s decay,
  2000 cm, 55 deg, enemy HP 100), difficulty multipliers + effective
  ammo/health/range/rate helpers mirroring difficulty.py exactly
  (Story x2 ammo, Hard x0.75 floored at 1, round() for health).
- `Source/ECHO/Public/EchoWeapon.h` + `Private/EchoWeapon.cpp` —
  AEchoWeapon actor + the 14-weapon registry, exact values from
  weapons.py (josh_pistol 34, squad_rifle 50, rivers_pistol 50 are
  the combat.py shooter profiles, unchanged; fireman's axe melee
  35 dmg / 150 cm). Firearms never support non-lethal mode; melee
  and tools do. Fire rate is a per-kind default (melee 0.6 s,
  firearm 0.25 s, tool 1.0 s) — a design value, NOT in the Python
  data, flagged in the doc.
- `Source/ECHO/Public/EchoEncounterData.h` + `Private/EchoEncounterData.cpp`
  — GENERATED (Kit/tools/gen_encounter_data.py): all 72 encounter
  specs, 72 cover points, 28 maps, one fairness entry each.
- `Source/ECHO/Public/EchoEncounterDirector.h` + `Private/EchoEncounterDirector.cpp`
  — AEchoEncounterDirector: state machine (Inactive -> Active ->
  Cleared / Failed), waves (firefights spawn wave 0 then advance;
  stealth spawns ONE patrolling agent; spider/elevator spawn none),
  detection mirroring combat.py Detection exactly (range + cone +
  line trace; cover hides; sprinting is 25/s noise, a design value),
  fail state broadcasts OnEncounterFailed with the checkpoint beat
  (being seen resets the beat, never a death; the listener that
  replays the checkpoint does not exist yet — TODO (ECHO-CODE-7)).
- `Source/ECHO/Public/EchoCombatComponent.h` + `Private/EchoCombatComponent.cpp`
  — UEchoCombatComponent: equip/unequip (hand_r socket, mesh-root
  fallback), attack rate-limited by FireIntervalSeconds, melee
  sphere sweep (radius half the range, centred half a range ahead,
  so every hit is within takedown range), ranged line trace from
  the camera, damage via the director when the target is a director
  enemy else UGameplayStatics::ApplyDamage, non-lethal takedown
  path, tool use broadcasts OnToolUsed.
- `Kit/tools/gen_encounter_data.py` — generator, committed so the
  table is reproducible. Two director quirks it handles: 27
  encounters key the middle difficulty "standard" (alias for
  "normal"), and the 10 oldest encounters (systems_deep) have
  detection None + no checkpoint/cover — they fall back to the
  combat.py globals (2000 cm / 55 deg) and NAME_None / empty cover,
  and the director treats those enemies as position-unknown.
- `Docs/cpp-combat.md` — class docs, encounter runtime flow, first
  compile steps, 12 lines to check first.

**Character wiring:** AEchoCharacter gains CombatComponent,
AttackAction (seventh Input Action, null-guarded like the other
six), StartingWeaponId (default none — nothing hard-equips before
its unlock beat; josh_pistol unlocks at J08.1), and
EquipDefaultWeapon() called in BeginPlay.

**Validator:** cpp_validate.py gains validate_combat_classes()
(14 weapon ids + 14 Registry.Add, 72 Specs.Add, 72 Points.Add,
28 Cover.Add, class declarations, character wiring, cpp-combat.md
exists and says NOT compiled). One failure on first run: a TODO
whose ticket wrapped to the next line in EchoCombatTypes.h — fixed
by putting the ticket on the same line.

**Pins moved with the commit count (audit-13/14 precedent):**
echo_validate _qa_audit_13/_qa_audit_14 "82 local commits" → 83,
and the audit-14 sprint string "sprint 1 of the eighth batch" →
"code sprint 2". Build guide header now says 83 local commits /
code sprint 2, §1's stale "no custom C++ and no Source/ directory"
fixed, §2 now lists cpp_validate.py. GROK-HANDOFF.md's stale "No
C++ unless you add it deliberately — the project has none" fixed.
Docs/cpp-module.md "What is NOT in C++ yet" combat line updated;
tickets ECHO-CODE-5 (enemy AI pawn + patrols + tool effects),
ECHO-CODE-6 (non-lethal takedown target state), ECHO-CODE-7
(fail-state listener) added.

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 combat
encounters, 14 weapons, 520 QA cases all NOT RUN (except 2 BLOCKED
open-decision rows). C++ module now 13 headers / 13 sources
(8 sprint 1 + 5 sprint 2, incl. the generated data pair).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new combat section); echo_validate
PASSED; intro_validate OK (33 beats, 39 triggers, 97 quests);
campaign_walk PASSED (214 beats ending The Witness); mock_run 0
failures; audit6 0 FIX / 18 notes. Brace/paren balance checked
on all 10 new C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
Docs/cpp-combat.md; create the Attack Input Action and assign it
on a Blueprint child of AEchoCharacter; place encounter directors
(EnemyClass unset until the AI sprint); push all 83 local commits
from his laptop (the Nov 22 487 MB bundle covers only through
831bb2b — a fresh bundle is due after the eighth batch, on his go);
play the QA cases in PIE (all NOT RUN); import the 108 sourced
assets and create the 108 Material Instances; run the 12 Blender
scripts and import the FBX props; MetaHumans, Echo car mesh, weapon
meshes, NPC Blueprints, UMG save-slot screens, VO recording.
Everything in "Still needs the laptop" from §85 still stands.

## §87 — Code sprint 3: enemy AI in C++ (Nov 22, 2026)

**Files:** `Source/ECHO/Public/EchoEnemy.h` + `Private/EchoEnemy.cpp`
(`AEchoEnemy` — health 100, patrol/alert speeds, perception values,
`TakeDamage` forwarding to the director); `Public/EchoPatrolComponent.h`
+ `Private/EchoPatrolComponent.cpp` (`UEchoPatrolComponent` — route
following, investigate detours, return to route); `Public/EchoEnemyAIController.h`
+ `Private/EchoEnemyAIController.cpp` (`AEchoEnemyAIController` — pure
C++ state machine Patrol / Investigate / Chase / Return, no Behaviour
Tree); `Public/EchoPatrolData.h` + `Private/EchoPatrolData.cpp`
(**generated** — all 98 patrol routes, see below);
`Kit/tools/gen_patrol_data.py` (the generator);
`Docs/cpp-ai.md` — class docs, AI runtime flow, first compile steps,
12 lines to check first. `EchoCombatTypes.h` gains `EEchoPatrolMode`
(loop / pingpong / once) and `EchoCombat::AlertRunSpeed` (500 cm/s,
settings.py T1_RUN_SPEED).

**Generated patrol table:** `gen_patrol_data.py` imports
`patrols.PATROLS` and runs the deepen3 / deepen4 `register()` calls —
85 bare, 98 registered (48 loop / 50 pingpong, speeds 60..150 cm/s,
pauses 1..10 s). No route uses "once" (the courier's once-route
lives in `CourierWalk`), but the component supports it. Plain member
assignment, same shape as the generated encounter table.

**Director wiring:** `PatrolRouteId` (new, `EditAnywhere`, NAME_None
= stand at cover, as in sprint 2); `FEchoEnemyState` gains
`LastStimulusLocation` / `LastStimulusTime`, written on sight
(`UpdateEnemyDetection`) and on noise (`ApplyNoiseToEnemy`, which
takes an optional `NoiseLocation` — the sprint-noise call in `Tick`
passes the player location, `ReportNoise` passes the event
location); four public per-enemy getters the controller reads
(`GetEnemyHealth` / `GetEnemySuspicion` / `GetEnemyAlertLevel` /
`GetEnemyLastStimulusLocation`, each -1 / Calm / ZeroVector when the
pawn is not one of the encounter's enemies); `FindEnemyIndex` moved
from protected to public (the enemy needs it in `BeginPlay`);
`SpawnWave` calls `SetupForEncounter` on a spawned `AEchoEnemy`
once it is in the `Enemies` array. A pawn of another class, or
`EnemyClass` unset, keeps the sprint-2 data-only behaviour.

**State machine (controller reads the director every tick):**
Calm -> Patrol (via Return when off-route); Suspicious (30) ->
Investigate the last stimulus; Alerted (60) / Hunting (100) ->
Chase at `AlertRunSpeed`, re-pathed every 0.5 s; Chase never steps
down to Investigate. Speeds per state: Patrol = route speed,
Investigate / Return = walk (`PatrolWalkSpeed`), Chase = run.
The controller never computes sight — the director is the single
source of truth for detection, so the C++ and the Python directors
cannot disagree about whether the player was seen.

**Deliberate divergences from the Python, flagged in the code:**
the patrol component starts at the *nearest* waypoint, not
`waypoints[0]` (the enemy spawns at a cover point, not on the
route); arrival is polled each tick by distance plus the
controller's move status going idle (0.25 s grace), not a
move-finished delegate; a failed `MoveToLocation` is treated as
arrived on the next tick rather than standing still forever.

**Bugs found and fixed before commit:**
- The investigate-wait logic re-armed itself: after the wait
  expired the arrival check fired again and set the wait a second
  time, looping forever. Fixed with a `bInvestigateWaiting` flag
  (`EchoPatrolComponent`).
- `SetRoute` did not reset `bInvestigateWaiting` — fixed with the
  other runtime flags.
- The validator's patrol-table check pointed at the director
  (`FindPatrolRoute` lives in `EchoEnemy.cpp`, where the enemy
  resolves its own route) — moved the check to the enemy file.
- My first `cpp_validate.py` edit clobbered the
  `EXPECTED_ENCOUNTER_SPECS` constants — restored; the validator
  now checks both tables.

**Validator:** cpp_validate.py gains `validate_ai_classes()`
(class declarations, 98 `Routes.Add`, every Python route id
present in the generated table, enemy health / speed / damage
mirror, controller states + director reads, component API,
director wiring, cpp-ai.md exists and says NOT compiled).
Brace/paren/bracket balance checked on all 11 touched C++ files
(all 0).

**Pins moved with the commit count (audit-13/14 precedent):**
echo_validate `_qa_audit_13` / `_qa_audit_14` "83 local commits"
→ 84 (checks and failure messages), and the audit-14 sprint
string "code sprint 2" → "code sprint 3". Build guide header now
says 84 local commits / code sprint 3 (enemy AI in C++), §1's
C++ line lists sprints 1–3. GROK-HANDOFF.md's C++ line lists
sprints 1–3. `Docs/cpp-module.md` "What is NOT in C++ yet" AI
lines updated; ECHO-CODE-5 ticket now reads pawn + patrols done
in sprint 3, tool effects still open. `Docs/cpp-combat.md` AI
bullets updated the same way (the "AI sprint's job" phrasing for
CODE-6 is now "a later sprint's job" in the component, director,
and combat doc).

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 combat
encounters, 14 weapons, 98 patrol routes in the generated C++
table, 520 QA cases all NOT RUN (except 2 BLOCKED open-decision
rows). C++ module now 17 headers / 17 sources (13 sprint 1–2 + 4
sprint 3, incl. the two generated data pairs).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new AI section); echo_validate
PASSED; intro_validate OK (33 beats, 39 triggers, 97 quests);
campaign_walk PASSED (214 beats ending The Witness); mock_run 0
failures; audit6 0 FIX / 18 notes. Brace/paren balance checked
on all new C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
`Docs/cpp-ai.md`; create a Blueprint child of `AEchoEnemy`
(assign a mesh — the template mannequin until a MetaHuman exists)
and set it as `EnemyClass` on an encounter director with a
`PatrolRouteId` from the generated table, in a level with a
NavMeshBoundsVolume covering the route; push all 84 local commits
from his laptop (the Nov 22 487 MB bundle covers only through
831bb2b — a fresh bundle is due after the eighth batch, on his go);
play the QA cases in PIE (all NOT RUN); import the 108 sourced
assets and create the 108 Material Instances; run the 12 Blender
scripts and import the FBX props; MetaHumans, Echo car mesh, weapon
meshes, NPC Blueprints, UMG save-slot screens, VO recording.
Everything in "Still needs the laptop" from §85 still stands.

## §88 — Code sprint 4: save converter (ECHO-CODE-4, Nov 22, 2026)

Hunter asked for more real code, not scripting. Sprints 1–3 built
the core module, combat, and enemy AI; this sprint bridges the two
save worlds: the Python directors' JSON save (save v6) and the C++
USaveGame. Written and validator-checked, NOT compiled (no Unreal
toolchain on this VM). Full doc: `Docs/cpp-save-converter.md`.

**New files:**
- `Content/Python/echo_kit/save_convert.py` — the converter:
  `python_to_ue(d, slot)` / `ue_to_python(d)` / `round_trip(d)` /
  `validate_ue_dict(d)` / `build_sample_save()` /
  `validate_round_trip()` / `convert_file()` + CLI (`--to-ue`,
  `--to-python`, `--round-trip`, `--sample`, `--slot`).
- `Source/ECHO/Public/EchoSaveLoader.h` +
  `Private/EchoSaveLoader.cpp` — `UEchoSaveLoader`, a UObject with
  static functions only: `LoadFromJsonString` / `SaveToJsonString` /
  `LoadFromFile` / `SaveToFile` / `ValidateJsonString` /
  `IsValidSlotName`.
- `Docs/cpp-save-converter.md` — the field map, both directions,
  the round-trip test, and what each side ignores.

**Edited:** `Source/ECHO/ECHO.Build.cs` (adds the `Json` module —
FJsonObject / FJsonSerializer — and updates the module comment),
`Content/Python/echo_kit/cpp_validate.py` (new
`validate_save_converter()` + round-trip hook, `REQUIRED_MODULES`
gains `Json`), `Docs/cpp-module.md` (ECHO-CODE-4 done; the "No
converter exists yet" note updated), `Docs/UNREAL-BUILD-GUIDE.md`
(header: 85 local commits / code sprint 4),
`Docs/GROK-HANDOFF.md` (C++ line lists all four sprints),
`Content/Python/echo_kit/echo_validate.py` (audit-13/14 pins:
"84 local commits" → 85, "code sprint 3" → "code sprint 4").

**The two formats:** the Python save (`game_state.to_dict`) and
the UE JSON use the SAME keys (save_version, chapter, timeline_sid,
completed_beats, choices, quests_done, erased_log, flags, headache,
playtime_seconds, dialogue_log, ngplus, ngplus_cycles,
ngplus_chapters, label, checksum) plus `slot_name` on the UE side.
Four UE-only fields are DERIVED on the Python side, so the
converter computes them going Python -> UE and drops them going
back (the directors re-derive them on demand):
ending_lenses_earned (`epilogue.ending_for`), trial_progress
(beats counted per trial: T1 = B01..B12, T2..T7 = T2B..T7B),
anchor_progress (A2 = A2B., A3 = A3B., A4 = A4B.), scrip
(`hub_economy.PAYOUTS` summed over completed quests — scrip
EARNED, not the current balance, because the Python save records
no spending).

**Honest correction to the sprint brief, found by reading the
code:** the brief said the Python save includes lenses, trial /
anchor progress, and scrip. It does not — `GameState.to_dict()`
serialises none of those (lenses are derived by `epilogue.py`,
trial/anchor progress is not stored anywhere in Python, scrip has
no stored balance in `game_state.py`). The converter derives all
four from the stored fields instead, and the doc says so plainly.
There is no `save_system.py` in the kit (the brief named it); the
save logic lives in `game_state.py`.

**Rules both directions share (tolerant load):** a save NEWER than
version 6 is REFUSED, never a crash (same rule as
`AEchoGameMode::LoadSaveFromSlot`); a bad checksum on the Python
side is refused the same way; unknown chapters / states fall back
to the prologue (P / S0); headache is clamped 0..100; missing
fields get defaults. The label is a derived field, not
round-tripped (Python "Chapter 12 — S3 — 6h 12m" vs C++ "Ch. 12 —
S3 — 6h 12m"); the checksum is per-format, recomputed on every
conversion.

**The checksum asymmetry, stated plainly:** the Python checksum is
SHA-256, which is not in UE's public crypto API, so the C++ loader
reads the checksum but does NOT verify it — the Python converter
verifies it before writing UE JSON, and the loader validates
structure instead (version, chapter, state, ranges, types). A UE
JSON written by the loader carries NO checksum field; the
converter adds one when converting back.

**Bugs found and fixed before commit:**
- The `--sample` CLI flag took its output path as `src`, not
  `dst` — the sample branch read `args.dst` (None) and died.
  Fixed to use `args.src`.
- My first `ValidateJsonString` had a dead block calling
  `TryGetStringField` with a `TArray<FString>&` out parameter,
  which cannot compile, and list-field checks that could not fire
  (a non-array field made `TryGetArrayField` return false instead
  of raising the error). Rewrote the section: `HasField` + failed
  `TryGetArrayField` = error, plus per-element string checks.
- `Save->Choices[Key]` and `Map[Key]` on const TMaps do not
  compile (`operator[]` is non-const) — switched to `Find()`.
- `TJsonReaderFactory<>::Create` / `TJsonWriterFactory<>::Create`
  need the explicit `TCHAR` template argument.

**Validator:** cpp_validate.py gains `validate_save_converter()`
(loader declarations, FJsonSerializer use, newer-version refusal,
`StateFromString` mapping, `GetTransientPackage`, FFileHelper
file functions, no-checksum note, `Json` in Build.cs, the
converter doc) plus the round-trip hook
(`save_convert.validate_round_trip` — zero diffs, UE dict valid,
T1 = 12, T2 = 5, A2 = 3, scrip = 70, eight lenses incl.
`quiet_return`). Brace/paren balance checked on both new C++ files
(all 0). The round-trip was also run by hand on a sample save
(`--sample` / `--to-ue` / `--round-trip`): PASSED; the refusal
paths were tested live (v7 refused, bad checksum refused,
unknown chapter -> P, UE -> Python drops the derived fields and
recomputes a valid label + checksum).

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 combat
encounters, 14 weapons, 98 patrol routes, 520 QA cases all NOT RUN
(except 2 BLOCKED open-decision rows). C++ module now 18 headers /
18 sources (17 sprint 1–3 + EchoSaveLoader).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new save-converter section);
echo_validate PASSED; intro_validate OK (33 beats, 39 triggers,
97 quests); campaign_walk PASSED (214 beats ending The Witness);
mock_run 0 failures; audit6 0 FIX / 18 notes. Brace/paren balance
checked on all new C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 10 lines in
`Docs/cpp-save-converter.md`; try the round-trip in the editor
(convert a Python save, `UEchoSaveLoader::LoadFromFile`, adopt as
`CurrentSave`, check chapter / state / beats / trial progress in
the Output Log); push all 85 local commits from his laptop (the
Nov 22 487 MB bundle covers only through 831bb2b — a fresh bundle
is due after the eighth batch, on his go); play the QA cases in PIE
(all NOT RUN); import the 108 sourced assets and create the 108
Material Instances; run the 12 Blender scripts and import the FBX
props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints,
UMG save-slot screens, VO recording. Everything in "Still needs
the laptop" from §87 still stands.

## §89 — Code sprint 5: fail-state listener + non-lethal takedown state (ECHO-CODE-6 + ECHO-CODE-7, Nov 22, 2026)

Hunter asked for the next coding sprint. Sprints 1–4 built the core
module, combat, enemy AI, and the save converter; this sprint closes
the combat loop: a takedown now knocks the enemy out in place
instead of deleting it, and a failed encounter now replays its
checkpoint instead of sitting in Failed state. Written and
validator-checked, NOT compiled (no Unreal toolchain on this VM).
Full doc: `Docs/cpp-failstate.md`.

**New files:**
- `Source/ECHO/Public/EchoFailStateListener.h` +
  `Private/EchoFailStateListener.cpp` — `UEchoFailStateListener`, a
  component owned by the game mode: binds every placed director's
  `OnEncounterFailed` in BeginPlay (`BindDirector` covers a
  runtime-spawned director), replays the checkpoint on failure
  (`ReplayCheckpoint`: teleport the player to the encounter-start
  position with velocity zeroed, reset + re-arm with the same
  encounter id, count the failure, broadcast
  `OnCheckpointReplayed`), guarded against re-entrancy
  (`bReplaying`) and against a director that already recovered
  (only acts while it is in Failed state). The bound handler is
  void (the dynamic multicast delegate returns void); the bool
  result lives in `ReplayCheckpoint`.
- `Docs/cpp-failstate.md` — both pieces, the end-to-end flows, the
  checkpoint semantics (encounter-start position, not the beat's
  trigger centre), the first-compile steps, and the 12 lines to
  check first.

**Changed files:**
- `Source/ECHO/Public/EchoEncounterDirector.h` + `Private/…cpp` —
  checkpoint fields `CheckpointPlayerLocation` /
  `CheckpointPlayerRotation`, recorded in `BeginEncounterById`
  before the first wave spawns and cleared in `ResetEncounter`;
  `ApplyNonLethalToEnemy` now knocks the enemy out (calls
  `SetIncapacitated`, leaves Health as it was, zeroes suspicion,
  still runs `CheckWaveCleared`) instead of destroying the actor;
  new `IsEnemyIncapacitated(APawn*)` getter; `TriggerFailState`
  comment updated (the listener exists now).
- `Source/ECHO/Public/EchoEnemy.h` + `Private/EchoEnemy.cpp` —
  `bIncapacitated`, `SetIncapacitated()` (stops the patrol
  component and all movement, idempotent), `IsIncapacitated()`,
  `IsAlive()` now false once knocked out (the AI controller Tick
  already returns early for a non-alive pawn, so no controller
  change was needed), `TakeDamage` returns 0 for an incapacitated
  enemy. The fall-down pose / ragdoll is NOT in this sprint: the
  body stands where it was knocked out until the animation step.
- `Source/ECHO/Public/EchoCombatComponent.h` + `Private/…cpp` —
  `TryNonLethalTakedown` refuses an already-incapacitated target
  (no double takedown, no broadcast) and returns false when the
  director refuses; TODO (ECHO-CODE-6) comments removed.
- `Source/ECHO/Public/EchoEnemyAIController.h` — comment updated
  (incapacitated is handled by the pawn, not the controller).
- `Source/ECHO/Public/EchoGameMode.h` + `Private/EchoGameMode.cpp`
  — owns `FailStateListener`, created with
  `CreateDefaultSubobject` in the constructor so it exists before
  any level's BeginPlay.
- `Content/Python/echo_kit/cpp_validate.py` — new
  `validate_failstate_classes()` (listener declarations, binding,
  replay, re-entrancy guard, player restore; director checkpoint
  + non-lethal path with no Destroy and Health untouched;
  enemy incapacitated API; combat-component refusal; game-mode
  ownership; the fail-state doc; and a closed-ticket check — no
  TODO (ECHO-CODE-6) / (ECHO-CODE-7) may remain in Source or in
  the combat / AI docs), wired into `main()`.
- `Content/Python/echo_kit/echo_validate.py` — audit-13/14 pins
  moved per precedent (85 → 86 local commits, "code sprint 4" →
  "code sprint 5").
- `Docs/UNREAL-BUILD-GUIDE.md` — header now 86 commits / code
  sprint 5.
- `Docs/cpp-module.md` — ticket list: ECHO-CODE-6 and ECHO-CODE-7
  marked done in code sprint 5; "What is NOT in C++ yet" updated.
- `Docs/cpp-combat.md`, `Docs/cpp-ai.md` — TODO (ECHO-CODE-6) /
  (ECHO-CODE-7) references replaced with the done-in-sprint-5
  pointers to `Docs/cpp-failstate.md`.
- `Docs/cpp-save-converter.md` — "What is NOT in C++ yet" updated
  (fail-state listener + takedown state done; only the
  incapacitated pose / ragdoll remains open on that ticket).
- `Docs/GROK-HANDOFF.md` — C++ paragraph now lists all five code
  sprints and `Docs/cpp-failstate.md`.

**Design notes worth remembering:**
- The listener restores the player BEFORE re-arming the encounter,
  and the re-arm records a NEW checkpoint from the restored
  position — so a second failure replays from the same place, not
  from wherever the player ran to.
- The data-only path still works: with `EnemyClass` unset there
  are no actors to destroy or re-spawn, but the state machine is
  the same — the fail state broadcasts, the listener resets the
  encounter and teleports the player, and the re-arm re-records
  the data-only enemies at their cover points.
- The bound handler returning void while `ReplayCheckpoint`
  returns bool is deliberate (dynamic multicast delegates return
  void); if UHT complains, make `ReplayCheckpoint` internal
  instead — flagged as check-first line 1 in the doc.

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 combat
encounters, 14 weapons, 98 patrol routes, 520 QA cases all NOT RUN
(except 2 BLOCKED open-decision rows). C++ module now 19 headers /
19 sources (18 sprint 1–4 + EchoFailStateListener).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new failstate section);
echo_validate PASSED; intro_validate OK (33 beats, 39 triggers,
97 quests); campaign_walk PASSED (214 beats ending The Witness);
mock_run --all 0 failures; audit6 0 FIX / 18 notes. Brace/paren/
bracket balance checked on all 11 touched C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
`Docs/cpp-failstate.md`; PIE the two flows (walk into a sight cone
until suspicion hits 100 — the player should teleport back to the
encounter start and the encounter should re-arm; take an enemy down
non-lethally — the body should stay where it fell and the wave
should clear); push all 86 local commits from his laptop (the
Nov 22 487 MB bundle covers only through 831bb2b — a fresh bundle
is due after the eighth batch, on his go); play the QA cases in PIE
(all NOT RUN); import the 108 sourced assets and create the 108
Material Instances; run the 12 Blender scripts and import the FBX
props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints,
UMG save-slot screens, VO recording. Everything in "Still needs
the laptop" from §88 still stands.

## §90 — Code sprint 6: full mantle vault + Timeline Sight (ECHO-CODE-2, Nov 22, 2026)

**Tree state found:** clean at HEAD `7123098`, 86 total commits,
exactly as briefed. No work in progress.

**What was built (no new classes — both pieces live on
`AEchoCharacter`):**
- Full mantle vault (ECHO-CODE-2, done): `FindMantleTarget()` is
  the pure detection from sprint 1 (forward trace at chest height,
  down trace to the ledge top, capsule overlap for standing room;
  max 130 cm), and `TryMantle()` now starts a real vault instead
  of just detecting. `UpdateMantle` interpolates feet-to-ledge-top
  in 0.45 s (`MantleDuration`, editable) with a 40 cm sine arc
  (`MantleArcHeight`), in `MOVE_Flying` so gravity does not fight
  the move; landing restores `MOVE_Walking` and does a final
  swept placement so the character never ends inside geometry.
  Guards: no vault while sprinting, while already mantling, or
  with movement disabled (`MOVE_None` — the player-side proxy for
  "incapacitated", since the player has no incapacitated state in
  C++); no ledge found means no vault, standing or falling. The
  ledge is re-checked mid-vault and a failed check cancels cleanly
  (`CancelMantle`, back to Walking at the current spot). Movement
  input is ignored and sprint/headache bookkeeping is skipped
  while mantling. No root-motion montage exists yet — the vault is
  code-driven; the montage is a laptop/animation step.
- Timeline Sight hold-breath input: new `TimelineSightAction`
  (hold — Started starts, Completed stops), null-guarded like the
  others. While held, movement slows to walk/crouch speed x0.5
  (`TimelineSightSpeedMultiplier`, design value), stamina still
  regens, sprint is refused, and the headache meter drains 2/s
  (`TimelineSightHeadacheDrainRate`, design value — the Python
  directors have no rate; ~50 s of continuous sight from a fresh
  meter, vs +10 per time-travel shift) via the game mode's
  `CurrentSave->AddHeadache`, cutting out on its own at headache
  100. No game mode / no save means no drain, but the sight still
  works. The visual highlight is a HUD hook only:
  `bIsTimelineSightActive` + `OnTimelineSightChanged` delegate;
  no post-process setup was invented.
- `Docs/cpp-movement.md` — class docs, vault flow, sight costs,
  first-compile steps, 12 lines to check first.
- `cpp_validate.py` gains `validate_movement_classes()` (vault
  API, sight API, ticket closed).
- `Docs/cpp-module.md` — ticket ECHO-CODE-2 marked done; "What is
  NOT in C++ yet" updated (mantle + sight done); first-compile
  input-asset list now eight actions (Move, Look, Sprint, Crouch,
  Interact, Mantle, Attack, Timeline Sight).
- Stale TODO (ECHO-CODE-2) references cleaned in
  `Docs/cpp-combat.md`, `Docs/cpp-ai.md`,
  `Docs/cpp-save-converter.md`, `Docs/cpp-failstate.md` (same
  precedent as sprint 5).
- `Docs/GROK-HANDOFF.md` — C++ paragraph now lists all six code
  sprints and `Docs/cpp-movement.md`.
- Audit pins moved per precedent (86 -> 87 local commits,
  "code sprint 5" -> "code sprint 6" in the build-guide header
  checks); `Docs/UNREAL-BUILD-GUIDE.md` header now 87 commits /
  code sprint 6.

**Design notes worth remembering:**
- The vault uses `SetActorLocation` with NO sweep during the
  interpolation (the path was validated by the traces, and
  sweeping would snag on the ledge face being vaulted over) and
  WITH sweep only for the final placement.
- Headache recovery is still undefined: nothing in C++ lowers the
  meter, and the Python directors define no recovery rate either.
  A meter at 100 stays at 100 and Timeline Sight stays cut out
  until Hunter decides how it recovers (over time, at safe
  houses, on chapter change — his call).
- The sight drain reads the save through the game mode every tick
  (`GetAuthGameMode<AEchoGameMode>()`); a test level with no game
  mode still shows the highlight because the bool/delegate fire
  regardless.

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 combat
encounters, 14 weapons, 98 patrol routes, 520 QA cases all NOT RUN
(except 2 BLOCKED open-decision rows). C++ module still 19 headers
/ 19 sources (no new classes this sprint).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new movement section);
echo_validate PASSED; intro_validate OK (33 beats, 39 triggers,
97 quests); campaign_walk PASSED (214 beats ending The Witness);
mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing
notes only). Brace/paren/bracket balance checked on both touched
C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
`Docs/cpp-movement.md`; create the Timeline Sight Input Action
(hold — suggested hold Q or hold right mouse) and assign it on a
Blueprint child of `AEchoCharacter`; PIE the vault (desk-height
ledge ~75 cm vaults in ~0.45 s and lands standing on top; a
~200 cm wall does nothing; no vault while sprinting) and the
sight (movement halves, headache climbs, cuts out at 100; read
`bIsTimelineSightActive` on the HUD to wire the highlight); push
all 87 local commits from his laptop (the Nov 22 487 MB bundle
covers only through 831bb2b — a fresh bundle is due after the
eighth batch, on his go); play the QA cases in PIE (all NOT RUN);
import the 108 sourced assets and create the 108 Material
Instances; run the 12 Blender scripts and import the FBX props;
MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, UMG
save-slot screens, VO recording. Everything in "Still needs the
laptop" from §89 still stands.

## §91 — Code sprint 7: beat-level time-travel gate + headache recovery (ECHO-CODE-3, Nov 22, 2026)

**Tree state found:** clean at HEAD `1aaa409` (87 total commits), exactly
as briefed. No work in progress.

**What was built (commit `4ba566b`, 88 total commits, local only, no push):**
the beat-level time-travel gate (ECHO-CODE-3) + headache recovery, in
real C++:

- **`FEchoTimelineData::GetBeatRequirementsForState`** (`EchoTimelineTypes.h/.cpp`)
  — the per-state beat-requirement table, copied from `timeline.py`
  `STATES[].requires` + the directors' handoff beats (`game_state.py`
  `TRIAL*_TO_*` / `DETOUR_ARRIVALS`), nothing invented: S1 B12, S1a
  T2B.12, S1b T3B.12, S2 T3B.12 + J07.5, S2a T4B.7, S3 T5B.7, S3a
  T6B.7, S4 T7B.7, S5 J17.4; S0 none. J07.5 is the ch. 7 ripple beat
  (`josh_beats.py` TRG_J07_Ripple, ripple S1 -> S2) — the "ch. 7
  ripple" in S2's requires is a beat, not a chapter number. Also
  `StateRequiresFarTrust` (S3a only) and `GetFarTrustThreshold` (3,
  `quests.py` FAR_TRUST_FOR_S3A).
- **`UEchoSaveGame::GetFarTrust()` / `CanEnterS3a()`** (`EchoSaveGame.h/.cpp`)
  — mirrors `game_state.py` far_trust -> `quests.py` far_trust: +2
  for Q_FAR_RADIO, Q_FAR_CONVOY, Q_FAR_WALL, +1 for the other 17
  quests in the FAR / Side Labs chains (all 20 ids listed in the
  .cpp, copied from `quests.py` QUESTS).
- **`ATimeTravelManager` gate rework** (`TimeTravelManager.h/.cpp`) —
  new `ETimelineShiftResult::BeatGate` and `FarTrustGate`; a private
  `CheckShift` runs all five gates in order (known state, forward
  only, beat gate, FAR-trust gate, chapter gate) and names the first
  missing beat; `CanShiftTo` and the new HUD-readable
  `GetShiftBlockReason` (FText — "The timeline is not ready yet —
  finish B12 first.", "The F.A.R. does not trust you enough yet —
  trust 1 of 3. Help them first.") both call `CheckShift`, so the
  check and the reason can never drift apart. `RequestTimelineShift`
  now logs the reason on a refusal. For S5 the beat must already be
  complete when the shift is requested — the level code marks J17.4
  complete and then requests the shift, the same order the Python
  director plays the trigger.
- **Headache recovery** (`EchoGameMode.h/.cpp`) — `HeadacheRecoveryRate`
  (default 1.0/s, EditDefaultsOnly so Hunter can tune it), recovery
  in `Tick` via `AddHeadache(-Rate * DeltaTime)` (clamps at 0),
  paused while Timeline Sight is held (`IsTimelineSightActive`,
  read off the character's `bIsTimelineSightActive`) and while any
  placed encounter director is Active (`IsInDanger`, via
  `TActorIterator<AEchoEncounterDirector>`). `SetChapter` resets the
  meter to 0 on a real chapter change; setting the same chapter
  again does not reset it.
- **`Docs/cpp-timetravel.md`** — the requirement table with sources,
  the block reason, the FAR-trust list, the recovery rule, first-
  compile steps, 12 lines to check first.
- **`cpp_validate.py`** gains `validate_timetravel_classes()`: the
  table declares the three functions, every one of the 9 required
  beats is in the table AND exists in the Python beat data (the C++
  may only restate what the directors say), the save lists all 20
  FAR / Side Labs quests + the 3 double-trust ids + reads the
  threshold from the timeline data, the manager has both new
  results + `CheckShift` + the localised reason, the game mode has
  the rate + both pause checks + the reset, and the ticket is
  closed (no TODO (ECHO-CODE-3) in Source or `cpp-module.md`).
- **Docs updated:** `cpp-module.md` (ECHO-CODE-3 marked done; the
  `ATimeTravelManager` section now documents the beat gate instead
  of carrying the TODO), `UNREAL-BUILD-GUIDE.md` header (88 commits
  / code sprint 7), `Docs/GROK-HANDOFF.md` (all seven code sprints).
  Audit pins moved per precedent (87 -> 88, "code sprint 6" ->
  "code sprint 7").

**Design notes worth remembering:**
- The beat gate is checked BEFORE the chapter gate on purpose: a
  shift blocked on story progress says "finish B12 first", not
  "chapter 6b", so the player is never told to grind a chapter
  when the missing thing is a beat.
- The recovery rate (1.0/s) is a design call, not a Python mirror:
  the Python directors define no recovery rate, and sprint 6 left
  the meter with no way down at all. Timeline Sight drains at 2/s
  and a shift costs +10, so the meter still bites when used hard —
  a full meter takes 100 s of calm play to clear.
- `IsInDanger` runs a `TActorIterator` every tick, but only while
  the meter is above 0 — at 0 the check is skipped entirely, so
  the steady state costs nothing.
- The S2 beat gate (T3B.12 + J07.5) is the one future sprints are
  most likely to get wrong: J07.5 is a beat in ch. 7, while the
  chapter gate for S2 is ch. 8. Both must be met.

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 combat
encounters, 14 weapons, 98 patrol routes, 520 QA cases all NOT RUN
(except 2 BLOCKED open-decision rows). C++ module still 19 headers
/ 19 sources (no new classes this sprint).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new timetravel section);
echo_validate PASSED; intro_validate OK (33 beats, 39 triggers,
97 quests); campaign_walk PASSED (214 beats ending The Witness);
mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing
notes only). Brace/paren/bracket balance checked on all 8 touched
C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
`Docs/cpp-timetravel.md`; PIE the gate (fresh save refuses S1 with
"finish B12 first"; B12 + ch. 6b lets it through; T6B.7 without
FAR quests refuses S3a with the trust line) and the recovery
(meter falls ~1/s out of combat, holds still in an encounter,
resets to 0 on a chapter change); push all 88 local commits from
his laptop (the Nov 22 487 MB bundle covers only through `831bb2b`
— a fresh bundle is due after the eighth batch, on his go); play
the QA cases in PIE (all NOT RUN); import the 108 sourced assets
and create the 108 Material Instances; run the 12 Blender scripts
and import the FBX props; MetaHumans, Echo car mesh, weapon meshes,
NPC Blueprints, UMG save-slot screens, VO recording. Everything in
"Still needs the laptop" from §90 still stands.

## §92 — Code sprint 8: tool effects + companion behaviours (ECHO-CODE-5 remainder, Nov 22, 2026)

**Tree state found:** clean at HEAD `a8d5382` (88 total commits), exactly
as briefed. No work in progress.

**What was built (commit `8560d52`, 89 total commits, local only, no push):**
the ECHO-CODE-5 remainder in real C++ — the five tools now act on
encounters through the director, and the follow / escort / courier
behaviours from `patrols.py` now run as a real component:

- **Tool effects on the director** (`EchoEncounterDirector.h/.cpp`) —
  `FEchoSmokeCloud` (location, radius 800, sight cap 800,
  remaining seconds); `ApplyFlare(Location)` raises every living
  enemy within 1500 cm to at least suspicion 30 (Suspicious) and
  sets its last stimulus to the flare, so the AI controller walks
  to the light to investigate — never lowers suspicion, never
  pushes to Hunting on its own; `ApplySmoke(Location,
  DurationSeconds = 20 s)` adds a cloud; `IsLocationInSmoke`
  and `GetEffectiveSightRange` cap sight at 800 cm when the
  player or the enemy is inside a cloud, wired into
  `CanEnemySeePlayer`. Smoke never touches hearing — the noise
  range checks keep the plain difficulty range. Clouds expire
  in Tick (which runs even when the encounter is not active)
  and clear in `ResetEncounter`.
- **Tool dispatch** (`EchoCombatComponent.h/.cpp`) — `UseTool`
  dispatches by registry id: flare_gun (lands a full 1500 cm
  ahead), smoke_canister (pops at the player's feet),
  flashlight (toggles `bFlashlightOn`, `OnFlashlightToggled` —
  the beam is a HUD hook), binoculars (nearest living enemy
  within 3000 cm through the active director,
  `OnRouteSpotted` with the encounter's `PatrolRouteId` and
  the enemy's location; no patrol in range = no act, no
  charge), lockpick_set (3 s hold on the interaction
  component's focused interactable, `OnLockpickComplete` with
  the captured target; `CancelLockpick` stops a running hold).
  A tool that cannot act spends no charge and starts no
  cooldown; an unknown tool id logs a warning. Includes the
  new `EchoInteractionComponent.h` include for the lockpick
  target.
- **`UEchoCompanionComponent`** (`EchoCompanionComponent.h/.cpp`)
  — one component, three modes, mirroring `patrols.py`
  Follow / Escort / CourierWalk: Follow walks to a moving
  leader and stops inside 300 cm; Escort follows the player
  and waits past 1200 cm (`OnCompanionWaiting` — the quest
  director warns the player), WithYou inside 250 cm; Courier
  walks `COURIER_ROUTE` (bodega -> yard -> service door) in
  "once" mode and waits at the next waypoint when the player
  falls more than 1500 cm behind, `OnRouteFinished` at the
  last waypoint. Speeds 220 / 180 / 120 cm/s, applied to the
  owner's movement component on start. `GetCourierRoute()` /
  `GetMedicRoute()` return the two patrols.py routes verbatim.
  Movement through the owner's AI controller (MoveToLocation,
  re-path every 0.5 s for a moving leader), arrival polled by
  distance + idle status after a 0.25 s grace — the patrol
  component's choice. Leader defaults to the player pawn.
- **Shared types** (`EchoCombatTypes.h`) — tool constants
  (smoke sight/radius 800, smoke duration 20 s, flare range
  1500, flare suspicion floor 30, binocular range 3000,
  lockpick 3 s) and companion constants (speeds / distances,
  all patrols.py verbatim) in the `EchoCombat` namespace, plus
  `EEchoCompanionMode` (Follow / Escort / Courier) and
  `EEchoCompanionStatus` (Idle / Following / Waiting / WithYou
  / Finished).
- **Docs:** `Docs/cpp-tools-companions.md` (both pieces, the
  end-to-end flows, 12 lines to check first);
  `Docs/cpp-module.md` (ECHO-CODE-5 marked done);
  `Docs/cpp-combat.md` and `Docs/cpp-ai.md` (tool /
  companion TODOs replaced with done notes);
  `Docs/UNREAL-BUILD-GUIDE.md` header (89 commits / code
  sprint 8) and `Docs/GROK-HANDOFF.md` (all eight code
  sprints). Audit pins moved per precedent (88 -> 89, "code
  sprint 7" -> "code sprint 8").
- **`cpp_validate.py`** gains `validate_tools_companions_classes()`
  (constants, director smoke/flare, combat dispatch + delegates
  + lockpick target, companion modes/routes/status delegates,
  the doc, and the closed-ticket check — no TODO
  (ECHO-CODE-5) may remain in Source or the combat / AI docs).

**Design notes worth remembering:**
- The flare reuses `ApplyNoiseToEnemy` with a raise of
  `max(0, 30 - suspicion)`: the stimulus location and the
  never-lower level rule come free, and a zero raise still sets
  the stimulus, so an already-suspicious enemy is still pulled
  to the light.
- Smoke duration 20 s is a design value, not a Python mirror:
  the Python directors give no duration, and the fiction is
  "for the crossing". Twenty seconds covers a crossing with
  margin and then clears; the number is a tuning call, flagged
  in the doc.
- Discrepancy found while reading the Python: the smoke
  canister's own note (`weapons.py`) says sight drops to
  **800 cm**, but the J13.2 smoke-waypoint notes
  (`combat_deep2.py`, `combat_deep3.py`) say **1800 cm**. The
  director uses 800 cm — the tool's own definition wins, and
  the deepening notes read as stale design notes for that
  beat's smoke. Reconcile in the Python if the beat is meant
  to be thicker smoke; the C++ follows the tool.
- The lockpick's target is captured at the start of the hold
  and broadcast at the end: if the player walks away the hold
  still completes on the captured door unless something calls
  `CancelLockpick` — movement cancellation is a later polish,
  flagged in the doc.
- Binoculars need an active director with a living enemy in
  range; outside an encounter they do nothing, by design —
  "read a patrol route" needs a patrol.

**Counts after this tranche (all re-measured live):** no gameplay
counts change — this sprint is code, not content. Campaign 1,072
beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters,
14 weapons, 98 patrol routes, 520 QA cases all NOT RUN (except 2
BLOCKED open-decision rows). C++ module now 20 headers / 20
sources (one new component).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new tools-companions section);
echo_validate PASSED; intro_validate OK (33 beats, 39 triggers,
97 quests); campaign_walk PASSED (214 beats ending The Witness);
mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing
notes only). Brace/paren/bracket balance checked on all touched
C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
`Docs/cpp-tools-companions.md`; PIE the tool flows (flare pulls a
patrol to the light; smoke caps sight at 800 cm; binoculars spot
a route id; lockpick completes after 3 s on a focused door) and
the companion flows (courier walks bodega -> yard -> service
door and waits past 1500 cm; escort waits past 1200 cm and the
quest director warns); push all 89 local commits from his laptop
(the Nov 22 487 MB bundle covers only through `831bb2b` — a
fresh bundle is due after the eighth batch, on his go); play the
QA cases in PIE (all NOT RUN); import the 108 sourced assets
and create the 108 Material Instances; run the 12 Blender scripts
and import the FBX props; MetaHumans, Echo car mesh, weapon meshes,
NPC Blueprints, UMG save-slot screens, VO recording. Everything in
"Still needs the laptop" from §91 still stands.

## §93 — Code sprint 9: field-rig anchor jump (ECHO-CODE-9, Nov 22, 2026)

**Tree state found:** clean at HEAD `f8af75e` (89 total commits), exactly
as briefed. No work in progress.

**What was built (commit `9f87f2f`, 90 total commits, local only, no push):**
the field-rig anchor jump from `time_travel.py` `jump`, in real C++ on
the existing `ATimeTravelManager` — no new actor or component class:

- **Generated anchor table** (`Kit/tools/gen_anchor_data.py` →
  `EchoAnchorData.h/.cpp`) — all **54 anchors** (A1–A11, R1–R3,
  H1–H40) + all **6 fixed points**, generated from the Python
  directors, same pattern as the encounter (sprint 2) and patrol
  (sprint 3) tables. Correction to the brief: the brief said 64
  anchors, but `time_travel.ANCHORS` holds 54 — the generator
  asserts 54. (The 64 in the Grok handoff is anchor *beats* in the
  campaign walk, not eras, and is still correct as beats.)
- **Jump gates** (`TimeTravelManager.h/.cpp`) — `JumpToAnchor` runs
  the Python gates in order: known anchor, game mode/save, field
  rig (`field_rig` flag or ch. 13b..19/E, list copied verbatim),
  blackout at headache 100 (fires `OnAnchorJumpBlackout` for the
  HUD), A5 locked until the J17.4 beat, then the beat / FAR-trust /
  chapter gates of the anchor's entry state (chapter field with the
  trailing "+" stripped, looked up in the chapter map; R1–R3 have
  no map entry and no state gate). Forward-only does NOT apply —
  anchors are revisits by design.
- **Shared gates** — `CheckStateGates` (beat, trust, chapter) was
  refactored out of `CheckShift`, so the shift and the jump cannot
  drift apart. `CanJumpToAnchor` / `GetJumpBlockReason` share
  `CheckAnchorJump`, same as the shift pair.
- **What a jump does** — +30 headache (`HeadachePerJump`), the
  `travelled_<anchor>` flag on the save, `LastStableAnchorId` /
  `CurrentAnchorId` updated, `OnAnchorJumped` fires. What it does
  NOT do: erase quests or move the macro state. The brief's
  parenthetical suggested erased quests on a jump, but
  `time_travel.py` `jump()` erases nothing — anchors are side
  visits, and the macro state moves only through
  `RequestTimelineShift`. Level code loads the anchor's `MapName`;
  no C++ loads a level yet.
- **Paradox snap-back** — `TouchFixedPoint` mirrors
  `touch_fixed_point`: a known fixed point always snaps back, +25
  headache, back to `LastStableAnchorId` (NAME_None = the present),
  `OnParadoxSnapBack` fires. Arriving at an anchor never snaps on
  its own — only interference does. The R2 / khan-erasure bend
  lives in the quest, not here: all six fixed points are enforced.
- **Doc** — `Docs/cpp-anchor-jump.md` (anchor list, cost, blackout,
  snap-back, first-compile steps, 12 lines to check first).
  `Docs/cpp-module.md` gains ECHO-CODE-9 (ECHO-CODE-8 was never
  assigned anywhere in the repo); `Docs/cpp-timetravel.md` "NOT in
  C++ yet" drops the field-rig jump bullet; build guide + Grok
  handoff + echo_validate pins moved 89 → 90 / sprint 8 → sprint 9.
- **`cpp_validate.py`** gains `validate_anchor_jump_classes()`:
  54 anchors + 6 fixed points in the generated table, every Python
  anchor id present, the manager's jump API and constants, the
  closed-ticket check (no TODO (ECHO-CODE-9) in Source or the
  time-travel / anchor-jump docs).

**Validators (all on the committed tree):** py_compile clean;
cpp_validate PASSED (incl. new anchor-jump section);
echo_validate PASSED; intro_validate OK (33 beats, 39 triggers,
97 quests); campaign_walk PASSED (214 beats ending The Witness);
mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing
notes only). Brace/paren/bracket balance checked on all touched
C++ files (all 0).

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High
name, save-Ava/Isabella branching, ending-lens gating, no 1939
Germany content. No Unreal run, PIE, MRQ render, or in-engine
screenshot. No push (no git auth on this VM). No bundle built or
uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8
and fix whatever UBT/UHT reports, starting with the 12 lines in
`Docs/cpp-anchor-jump.md`; PIE the jump flows (A2 jump +30 headache
and travelled flag; A5 refused before J17.4; blackout at 100 fires
the delegate; snap-back returns to the last stable anchor) and the
no-rig case (fresh save refuses with the "No field rig yet" line);
push all 90 local commits from his laptop (the Nov 22 487 MB bundle
covers only through `831bb2b` — a fresh bundle is due after the
eighth batch, on his go); play the QA cases in PIE (all NOT RUN);
import the 108 sourced assets and create the 108 Material Instances;
run the 12 Blender scripts and import the FBX props; MetaHumans,
Echo car mesh, weapon meshes, NPC Blueprints, UMG save-slot screens,
VO recording. Everything in "Still needs the laptop" from §92 still
stands.

## §94 — Code sprint 10: cinematics + set pieces director in C++ (ECHO-CODE-10, Nov 22, 2026)

**Tree state found:** clean at HEAD `bfa41d8` (90 total commits), exactly as briefed. No work in progress. One discrepancy found while verifying: §93 records the sprint-9 commit as `9f87f2f`, but HEAD's sprint-9 commit is `bfa41d8` — `9f87f2f` is a dangling commit with the same message, and the two trees differ only in one line of COOPER_BUILD_NOTES.md (the recorded hash itself). The sprint-9 commit was evidently amended/recreated after §93 was written; HEAD is the real sprint-9 commit, and the §93 hash is stale. No content is missing.

**What was built (91 total commits, local only, no push):** cinematics + set pieces in real C++, on two new directors that read generated tables from the Python directors:

- **Generated data tables** (`Kit/tools/gen_cinematic_data.py` → `EchoCinematicData.h/.cpp` + `EchoSetPieceData.h/.cpp`) — all **29 cinematic sequences with 121 shots** + the **4 referenced sequences** (`cinematics.py` SEQUENCES + EXISTING + CINE_META), and all **16 set pieces with 97 events** + **16 camera rails** + the convoy route/phases (`setpieces.py` PIECES + CAMERA_RAILS + CONVOY_*). Live counts re-measured before generating; the generator asserts them (29 / 121 / 4 / 16 / 97 / 16) and refuses to run on a mismatch.
- **AEchoCinematicDirector** — plays one sequence at a time: spawns an `ACineCameraActor`, takes the view target, ignores player movement + look input while it plays, interpolates the camera along the shots (linear for static, smoothstep for dolly / crane / arc, handheld adds a 3 cm sine wobble at ~7 Hz — a design value, the Python directors carry no handheld amplitude), resolves the focus actor by tag (missing → warning + the shot plays on its camera move alone), broadcasts shot changes + the narration subtitle beat for the HUD, and restores camera + input on finish (`OnCinematicFinished`) or skip (`OnCinematicSkipped`) through the same restore path. The 4 referenced sequences are refused with a log line (they play as LevelSequence assets via ULevelSequencePlayer — a laptop step).
- **AEchoSetPieceDirector** — plays one piece at a time: fires the staged events in time order from Tick, dollies a spawned camera along the rail until the next event (the Python data carries no per-event duration, so the window is the gap to the next staged event), sets global time dilation for slowmo events and restores it on a REAL-time timer (`GetRealTimeSeconds` — a dilated-clock timer would have stretched a 2 s slowmo at 0.25 to 8 real seconds), broadcasts destruction / light / sound / dialogue events and shake strength as hooks for the level (no Chaos geometry or audio is spawned — those assets do not exist yet), ends 2 s after the last event (a design value — the Python directors carry no tail), and `FailPiece` uses the spec's fail field to broadcast the checkpoint reset text (a fail never kills the player; the four original pieces predate the fail field, so for them a fail logs the reason and stops). Unknown rails / unknown kinds / a camera actor that cannot spawn all log a warning and the piece continues — never a crash. Unlike a cinematic, a set piece does NOT disable player input.
- **UEchoConvoyChase** (owned by the set-piece director) — the ch. 10 state machine, mirroring `setpieces.py` ConvoyChase exactly: route west to east (x 0 to x 1500), phases approach / ram / pit / heli / defib / gates, speed 1500 cm/s dropping 300 per ram and never below 600, 5 defib beats clearing Rivers' vision from 0.2 to 1.0. Driven by level / quest code (`Advance` / `Ram` / `Pit` / `Defib` / `Heli`); no vehicle asset is needed to drive it.
- **Wiring** — the game mode is the entry point level code calls (`PlayCinematic` / `SkipCinematic` / `PlaySetPiece` / `PlaySetPieceForBeat`, via TActorIterator; false + a log line when no director is placed). The encounter director's spider / elevator encounters now hand themselves to the placed set-piece director: a level can pin a piece on the new `SetPieceId`, otherwise the director plays the piece staged for the encounter's checkpoint beat; no piece staged means a data-only set piece that still completes through `MarkBeatComplete`. The header comment that said set pieces stay in the directors 'until the set-piece code sprint' is updated — that sprint is this one.
- **Docs** — `Docs/cpp-cinematics.md` (both directors, data tables, wiring, first-compile steps, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-10 (ECHO-CODE-8 was never assigned); build guide + Grok handoff + echo_validate pins moved 90 → 91 / sprint 9 → sprint 10.
- **`cpp_validate.py`** gains `validate_cinematic_classes()`: generated counts (29 / 121 / 4 / 16 / 97 / 16), every Python sequence / piece / rail id present, convoy route points + phases, both directors' APIs and delegates, the game-mode entry points, the encounter director's handoff, and the closed-ticket check (no TODO (ECHO-CODE-10) in Source or the cinematics / module docs). The validator caught 3 doc-string misses before commit (two were line-breaks, one a missing 'NOT compiled' statement) — all fixed in the doc, not by weakening the checks.

**Validators (all on the committed tree):** py_compile clean; cpp_validate PASSED (incl. new cinematic section); echo_validate PASSED; intro_validate OK (33 beats, 39 triggers, 97 quests); campaign_walk PASSED (214 beats ending The Witness); mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance checked on all 12 touched C++ files (all 0). No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 520 QA cases all NOT RUN. C++ module now 22 headers / 22 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-cinematics.md`; PIE the cinematic flows (play LS_Intro_Funeral, watch the camera crane over the funeral, skip mid-sequence and confirm view + input return immediately) and the set-piece flows (severed_line timed events + rail dolly + slowmo restore, FailPiece carrying the checkpoint reset text), drive the convoy chase to the gates, and wire the music / lighting / sound hooks to real assets; push all 91 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due after the eighth batch, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, UMG save-slot screens, VO recording. Everything in "Still needs the laptop" from §93 still stands.

## §95 — Code sprint 11: HUD + save/load menus in C++ (ECHO-CODE-11, Nov 22, 2026)

**Tree state found:** clean at HEAD `5f09aa5` (91 total commits), exactly as briefed. No work in progress. One count correction found while verifying: §94 records the C++ module as 22 headers / 22 sources, but the live count at sprint-10 HEAD was already 25 / 25 — the §94 number was stale (it likely counted before the generated data tables landed). Live count after this sprint is 27 headers / 27 sources; use that from here on.

**What was built (92 total commits, local only, no push):** HUD + save/load menus as UMG code-behind — the C++ owns the data and the events, the widget Blueprints own the look. No `.uasset` files, no widget layouts, no canvas drawing.

- **AEchoHUD** (`Source/ECHO/Public/EchoHUD.h` + `Private/EchoHUD.cpp`) — `AHUD` subclass: polls stamina (character) and headache (save game) every tick and fires `OnStaminaChanged` / `OnHeadacheChanged` only on a real change (0.01 epsilon); interaction prompt from the interaction component's focus delegate; Timeline Sight indicator from the character's `OnTimelineSightChanged`; encounter readout (highest suspicion across the active director's living enemies, mapped to the director's own 30 / 60 / 100 thresholds, plus warning seconds, visible cue, escape route); cinematic subtitle beat + focus actor from the cinematic director's `OnCinematicSubtitle` (the caption text stays in `accessibility.NARRATION` — the HUD hands the widget the beat id); checkpoint-replay notice from the fail-state listener; cinematic started / finished / skipped so the widget can hide the gameplay HUD mid-sequence. Creates its widget from `HUDWidgetClass` (WBP_HUD) in `BeginPlay`. **No health meter — deliberate:** there is no player health system in ECHO (ECHO-CODE-7 design: being seen resets the beat, never a death), so the HUD exposes stamina + headache and invents no health value; the header and `Docs/cpp-hud-menus.md` both say so.
- **UEchoSaveMenu** (`Source/ECHO/Public/EchoSaveMenu.h` + `Private/EchoSaveMenu.cpp`) — `UUserWidget` subclass: lists the five slots (`slot_1/2/3/autosave/quick`) from their JSON files in the Saved dir (`ECHO_save_slot1.json` etc., the same `SLOT_FILENAMES` the Python directors use); one `FEchoSaveSlotInfo` per row (label from `BuildSlotLabel` — "Ch. 12 — S3 — 6h 12m", validity mirroring `save_integrity_report`, chapter/state, beats/quests/erased counts, headache, playtime, first validation error). A corrupt slot is shown as corrupt and never loaded. `LoadSlot` reads the JSON through `UEchoSaveLoader` and adopts it via the game mode, falling back to the USaveGame slot of the same name when no JSON file exists; `SaveSlot` goes through the game mode. Unknown slot ids are refused with a log line. Events: `OnSlotListRefreshed`, `OnSlotLoaded`, `OnSlotSaved`.
- **Game-mode wiring** (`EchoGameMode.h/.cpp`) — `HUDClass = AEchoHUD::StaticClass()` in the constructor; `SaveMenuClass` (EditDefaultsOnly, a `WBP_SaveMenu` Blueprint child of `UEchoSaveMenu`) + `ShowSaveMenu` / `HideSaveMenu` (UI-only input, mouse cursor, game paused while open — the save menu IS the pause behaviour for now; no separate pause screen); `AdoptLoadedSave` (adopts a loader-loaded save, persists it through `SaveToSlot`); and the dual-format decision: `SaveToSlot` now writes BOTH the USaveGame slot (authoritative for the C++ game — a JSON failure is a warning, not a failed save) and the JSON sidecar, so the two formats cannot drift. `SaveToSlot` is the one place every save goes through (QuickSave, menu, adopt).
- **Docs** — `Docs/cpp-hud-menus.md` (both classes, the event tables the widgets must bind, slot-row building, the dual-format decision, first-compile steps, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-11; build guide + Grok handoff + echo_validate pins moved 91 → 92 / sprint 10 → sprint 11.
- **`cpp_validate.py`** gains `validate_hud_menu_classes()`: both classes' APIs, the HUD's bind-once flags, the menu's five slot names / filenames, the game-mode wiring, the dual-format write, the doc, and the closed-ticket check (no TODO (ECHO-CODE-11) in Source or the HUD/menus + module docs).

**Bug found and fixed before commit:** the first draft of `BindWorldActors` ran every tick and called `AddDynamic` on the character delegates unconditionally — `AddDynamic` does not dedupe, so the handlers would have fired twice (then three times, …). Reworked to per-source bind-once flags, with the encounter-director list growing as new directors appear.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; cpp_validate PASSED (incl. new HUD/menu section); echo_validate PASSED; intro_validate OK (33 beats, 39 triggers, 97 quests); campaign_walk PASSED (214 beats ending The Witness); mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance checked on all 6 touched C++ files (all 0). No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 520 QA cases all NOT RUN. C++ module now 27 headers / 27 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-hud-menus.md`; build WBP_HUD + WBP_SaveMenu in the editor and bind the events in §§2–3 of the doc (assign `HUDWidgetClass` on a HUD Blueprint child and `SaveMenuClass` on a game-mode Blueprint child — `ShowSaveMenu` returns false until one is assigned); PIE the HUD flows (stamina/headache meters, Timeline Sight indicator, alert readout, cinematic hide + subtitle, checkpoint notice) and the save-menu flows (open pauses + mouse appears, save to slot_1 shows the label, load it back, hand-corrupt the JSON and confirm "Corrupt save" refuses to load); push all 92 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due after the eighth batch, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §94 still stands.

## §96 — Code sprint 12: level loading for anchor maps + the four state machines in C++ (ECHO-CODE-12, Nov 22, 2026)

**Tree state found:** clean at HEAD `ee46fd8` (92 total commits), exactly as briefed. No work in progress.

**What was built (93 total commits, local only, no push):** level loading + the four Python-only state machines as real C++.

- **UEchoLevelLoader** (`Source/ECHO/Public/EchoLevelLoader.h` + `Private/EchoLevelLoader.cpp`) — a UObject the time-travel manager owns. `LoadAnchorMap` is the guarded jump + load entry: it runs the manager's `CanJumpToAnchor` gates (unknown anchor / no rig / blackout / A5 lock / state gates), then the jump, then the map load. `LoadMapForAnchor` loads the anchor's `MapName` after a successful jump and does NOT re-run the gates (the jump already added +30 headache — re-gating would refuse a jump that landed at 100 as a blackout; the gates run once, before the headache is added — the one ordering trap in this sprint, documented in the header and the doc). It records the return anchor (the manager's `LastStableAnchorId`, or the present map from the save's chapter entry), broadcasts `OnLevelLoadStarted`, and calls `UGameplayStatics::OpenLevel`. `ReturnToPreviousAnchor` loads the return map (a level load, not a jump: no headache, no gates); the anchor just left becomes the new return anchor. `NotifyLevelLoaded` fires `OnLevelLoadFinished` when the loaded map matches the pending load (EndsWith — PIE prefixes the map name). Cross-level state is process-lifetime statics (`PendingLoadMapName`, `ReturnAnchorId`, `ReturnMapName`) because a hard OpenLevel destroys the manager and the loader; a custom GameInstance subclass is the proper long-term home.
- **Manager wiring** — `ATimeTravelManager` owns `LevelLoader` (CreateDefaultSubobject) and the `bLoadLevelOnJump` flag (default true); `JumpToAnchor` calls `LoadMapForAnchor` after a successful jump. A load failure does not undo the jump.
- **Game-mode wiring** — `TravelToAnchor` (jump + load in one call), `GetTimeTravelManager` / `GetSetPieceDirector` (placed-director finders, same TActorIterator pattern as PlayCinematic), and BeginPlay reports a finished load via the placed manager's loader.
- **Four state machines** (`EchoStateMachines.h/.cpp`) — `UEchoStateMachine` base (phase, Resets, `OnMachineReset`, machine id, checkpoint beat) + `UEchoPortalSurge` (lab_portal / S01: idle, charging, surge, stable; ChargeRing / Surge / Stabilise / Overload), `UEchoBreachRun` (campus_siege / J17.1: approach, breach, hold, escape; Breach / Hold / Escape / Caught), `UEchoTermiteWatch` (gombe_mound / H24B.4: watch, hold, move; Hold / Move / Spotted), `UEchoLockHold` (trial1_lock / B06: approach, picking, turning, open; Pick / Turn / Open / Jam). Mirrors `setpieces.py` exactly — same phases, transitions, messages (the Python's own words), reset-to-checkpoint rule. Methods return false + a message when the phase does not allow the transition; resets always succeed and fire `OnMachineReset`.
- **Director wiring** — the set-piece director owns all four (CreateDefaultSubobject, like the convoy chase), exposes them via getters + `FindMachineForPiece`, resets the machine in `PlayPiece`, and binds each `OnMachineReset` once in BeginPlay to `HandleMachineReset`, which fails the playing piece through `FailPiece` (spec's checkpoint reset text) only when the reset machine's piece is the one playing.
- **Docs** — `Docs/cpp-levels-statemachines.md` (both pieces, the no-re-gate ordering trap, the statics-vs-GameInstance note, first-compile steps, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-12 and the ECHO-CODE-10 line no longer calls the four machines Python-only; `Docs/cpp-cinematics.md` and `Docs/cpp-anchor-jump.md` NOT-in-C++ lists updated the same way; build guide + Grok handoff + echo_validate pins moved 92 → 93 / sprint 11 → sprint 12.
- **`cpp_validate.py`** gains `validate_levels_statemachines_classes()`: loader API + delegates + statics, gate reuse, OpenLevel, EndsWith match, manager + game-mode wiring, the four machines' phases / transitions / checkpoint beats / verbatim reset messages, exactly four `OnMachineReset.Broadcast` calls, director ownership + reset binding + FailPiece, the doc, and the closed-ticket check (no TODO (ECHO-CODE-12) in Source or the new doc). One validator bug found and fixed before commit: the phase literals live in the .cpp (the transitions set them), not the header — the check reads the .cpp now.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; cpp_validate PASSED (incl. new levels/statemachines section); echo_validate PASSED; intro_validate OK (33 beats, 39 triggers, 97 quests); campaign_walk PASSED (214 beats ending The Witness); mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance checked on all 10 touched C++ files (all 0). No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 29 headers / 29 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-levels-statemachines.md`; PIE the level-load flows (TravelToAnchor("A2") jumps +30 headache and loads L_Anchor_Bodega2010 with the started/finished delegates, ReturnToPreviousAnchor loads the hub back with no headache, bLoadLevelOnJump off jumps without loading) and the machine flows (lab_portal surge at full charge, surge refused below 100, overload fails the piece with the S01 reset text, lock Turn before Pick refused); push all 93 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due after the eighth batch, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §95 still stands.

## §98 — Code sprint 14: Timeline Sight + flare/smoke visuals, GameInstance, load-side checksum verification (ECHO-CODE-14, Nov 22, 2026)

**Tree state found:** clean at HEAD `885268a` (94 total commits), exactly as briefed. No work in progress — and no leftover uncommitted sprint-13 files this time (the §97 scare did not repeat).

**What was built (95 total commits, local only, no push):** the four pieces the HUD hooks and the loader have been waiting for.

- **Timeline Sight visual** (`Source/ECHO/Public/EchoTimelineSightEffect.h` + `Private/EchoTimelineSightEffect.cpp`) — a `UActorComponent` owned by the character. `SetSightActive` (called from `Start/StopTimelineSight`) ramps `CurrentIntensity` 0..1 over `SightRampSeconds` = **0.3 s** (design value); the grade is driven on the follow camera's own `PostProcessSettings` (saturation → 0.7, grain → 0.15, vignette → 0.5, white temp → 8000 K — design values, lerped from the camera's captured base values and restored exactly at intensity 0, so a level's own palette grade is not clobbered) — **no asset needed** for the grade shift. The focused interactable gets custom-depth stencil 1 while the sight is on; the outline itself needs the **M_SightOutline** post-process material (laptop asset, spec in the doc: reads stencil 1, scalar parameter `"SightIntensity"`, passes the scene through at 0 — the blendable is added once and never removed, so no one-frame pop). The HUD reads the ramped intensity (`GetTimelineSightIntensity` on the character + HUD, polled in `UpdateMeters` with the 0.01 epsilon, firing `OnTimelineSightIntensityChanged`).
- **Flare / smoke visuals** (`EchoToolEffects.h/.cpp`) — a `UObject` owned by the encounter director (same `CreateDefaultSubobject` shape as the convoy chase / level loader), called from `ApplyFlare` / `ApplySmoke` and ticked from the director's `Tick`. Flare: a real `APointLight` spawned 1500 cm ahead, red-orange, intensity 5000 decaying linearly over `FlareDurationSeconds` = **30 s** (new design-value constant in `EchoCombatTypes.h` — the Python gives no duration), then destroyed. Smoke: a particle emitter from `SmokeParticleTemplate` for the cloud's 20 s — **null until assigned** (the cloud still caps sight; the log says the visual is missing, once per cloud); the designer must build **P_Smoke** (Cascade `UParticleSystem`, ~20 s, ~800 cm). The visuals spawn *before* the active-encounter gate (the flare burns / the smoke pops even with no active encounter — the charge was spent), but the mechanical effect still needs one; with no director placed at all there is no visual (documented edge).
- **GameInstance** (`EchoGameInstance.h/.cpp`) — the loader's cross-level state (`PendingLoadMapName` / `ReturnAnchorId` / `ReturnMapName`) now lives on `UEchoGameInstance`, wired in `Config/DefaultEngine.ini` (`GameMapsSettings GameInstanceClass=/Script/ECHO.EchoGameInstance` — the `.uproject` has no GameInstance key; the engine setting is the place). The loader reads/writes through `GetStored*` / `SetStored*`, which prefer the GameInstance and fall back to the process-lifetime statics only when a world runs the default GameInstance. Behaviour unchanged, only the home moved.
- **Load-side checksum verification** (`EchoSaveLoader.cpp`) — `VerifySaveChecksum` (anonymous namespace, reusing the writer's canonical serializer + `PythonIntFields`) is called in `LoadFromJsonString` (after the version check, before any field is read) and in `ValidateJsonString`. Rule verbatim from `game_state.py validate_save_dict`: no checksum field = legacy save, loads; present-but-wrong = refused with the Python's own words (`"checksum mismatch — file may be corrupt or tampered with"`). A UE JSON sidecar carries no checksum, so verification only bites on Python-format saves. Stated as a behaviour change in the doc and the header.
- **Docs** — `Docs/cpp-visuals-gameinstance.md` (both pieces + the two asset specs, first-compile steps, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-14; `Docs/cpp-levels-statemachines.md`, `Docs/cpp-save-converter.md`, `Docs/cpp-hud-menus.md`, `Docs/cpp-movement.md`, `Docs/cpp-tools-companions.md` updated the same way; build guide + Grok handoff + echo_validate pins moved 94 → 95 / sprint 13 → sprint 14.
- **`cpp_validate.py`** gains `validate_visuals_gameinstance_classes()`: the sight effect, tool effects, GameInstance + `.ini`, loader state access, checksum verification, the doc, and the closed-ticket check (no TODO (ECHO-CODE-14)) — plus a test hook (mirror-written save validates clean, tampered copy fails with the checksum error, checksum-less copy loads as legacy). **Two stale checks in older sprint validators were caught by this run and fixed:** sprint 4's save-converter check asserted the header says the checksum is *not* verified, and sprint 6's movement check asserted the doc says the sight visual is a hook — both were the pre-sprint-14 truth and are updated to the new one. A third pin in `echo_validate.py` (line ~5633, the audit-13 section) still said "94 local commits" alongside the one I had updated — fixed too.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; cpp_validate PASSED (incl. new visuals/game-instance section + checksum hook); echo_validate PASSED; intro_validate OK (33 beats, 39 triggers, 97 quests); campaign_walk PASSED (214 beats ending The Witness); mock_run --all 0 failures; audit6 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance checked on all 18 touched C++ files with a proper scanner (strings/comments handled) — all 0. (A first crude regex pass flagged EchoSaveLoader.cpp at -2 parens; the proper scanner shows it balanced — the regex stripped `//` before strings. Do not trust the regex version.) No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 35 headers / 35 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-visuals-gameinstance.md`; PIE the sight flows (grade ramps over ~0.3 s and restores, stencil 1 on the focused interactable, HUD intensity event through the ramp), the tool flows (flare light 1500 cm ahead decaying over 30 s; smoke emitter once P_Smoke is assigned, sight cap working without it), and the GameInstance flow (TravelToAnchor loads, return loads back, Project Settings confirms EchoGameInstance); export a Python save from C++ and load it back (checksum verifies), hand-edit one character and confirm refusal, load a pre-v4 checksum-less save and confirm it still loads; build M_SightOutline + P_Smoke; push all 95 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §97 still stands.

## §97 — Code sprint 13: pause menu + the C++ Python-save writer (ECHO-CODE-13, Nov 22, 2026)

**Tree state found:** clean at HEAD `249c154` (93 total commits), exactly as briefed. No work in progress.

**What was built (94 total commits, local only, no push):** the dedicated pause menu the save menu had been standing in for, plus the way back from C++ to Python saves — a self-contained SHA-256 and a writer that produces a Python save-v6 file the Python directors accept.

- **UEchoPauseMenu** (`Source/ECHO/Public/EchoPauseMenu.h` + `Private/EchoPauseMenu.cpp`) — `UUserWidget` code-behind only, no layout. Resume (fires `OnPauseMenuClosed`, closes through the game mode), OpenSaveMenu (fires closed, opens the save menu through the game mode — the two menus never stack; closing the save menu returns to gameplay, not to the pause menu), settings (audio volumes + difficulty + subtitles, all through the one `ApplySettingsChange` write path: mutate `GameMode->PlayerSettings`, persist, fire `OnSettingsChanged`), pure getters for the widget's sliders (`GetMasterVolume` … `GetPlayerSettings`), `ResetSettingsToDefaults`, QuitToTitle (autosaves via `SaveToSlot("autosave")` best-effort, fires closed, `HidePauseMenu` to unpause, then `OpenLevel(TitleMapName)` — with no title map assigned, broadcasts `OnQuitToTitleRequested` and returns true, since no title level exists yet), and Escape to close in `NativeOnKeyDown` (the character's Pause binding cannot fire while input mode is UI-only). `OnPauseMenuClosed` fires explicitly from the three actions, never from `RemoveFromParent` (no double-fire).
- **FEchoPlayerSettings** (`EchoSettings.h/.cpp`) — a `USTRUCT` (no `ECHO_API`, module-local) mirroring `menus.py` `PlayerSettings` field for field: volumes master 80 / music 70 / sfx 80 / vo 90 / ambience 70 (0..100), `bSubtitles` true, `SubtitleSize` 100 (75..150), `bSubtitleBackground` true, difficulty Story / Normal / Hard (Python `"story"` / `"standard"` / `"hard"`, `standard` maps to Normal), `ColourblindMode` `FName` `"none"` / `"protan"` / `"deutan"` / `"tritan"`, `bPhotosensitivity` false, mode `"reduce"` (`"off"` / `"reduce"` / `"strict"`), `bHighContrast` false, `bTextToSpeech` false (`tts_enabled`), `TtsRate` 1.0 (0.5..2.0), `CameraShake` 100, `bHeadBob` true, `HeadacheVignette` 100, `bReduceMotion` false, `SettingsVersion` 1. Defaults live in the header as member initializers; `ToJson` writes the Python field names (difficulty as the Python string); `FromJson` is tolerant (missing / wrong-typed fields keep the current value, only known difficulty / colour-blind / photosensitivity names accepted), clamps on load, defaults when the file is missing or corrupt, `ECHO_settings.json` in the Saved dir, separate from campaign saves (the Python rule). Volumes are stored and persisted only — no C++ audio session to apply them to yet.
- **FEchoSha256** (`EchoSha256.h/.cpp`) — self-contained FIPS 180-4 SHA-256, ~200 lines including the tables, no external library: `HashString` (UTF-8 via `FTCHARToUTF8`), `HashBytes`, `ShortHash` (takes a full 64-char hex, returns `Left(16)` — it does NOT hash; the loader calls `ShortHash(HashString(Canonical))`). Helpers `RotRight` / `HashBlock` in an anonymous namespace; NIST test vectors in the header comment. Lengths above 2^32 bits are not supported (structural — `int32` length).
- **Python-save writer** (`EchoSaveLoader.h/.cpp` extended) — `WritePythonSave` / `WritePythonSaveToFile`: `BuildPythonSaveObject` builds the Python payload (Python keys only, no `slot_name`, none of the four derived fields `ending_lenses_earned` / `trial_progress` / `anchor_progress` / `scrip`, Python-format label via `PythonSlotLabel`, playtime rounded to 1 decimal in double), then the canonical form is checksummed as `ShortHash(HashString(Canonical))` and the file is pretty-printed. Root integers stay integers via the `PythonIntFields` set (`save_version`, `ngplus_cycles`). Hand-built canonical + pretty serializers (`AppendCanonicalObject` / `AppendPrettyObject`, sorted keys) and a hand-built `FormatPythonFloat` (shortest round-tripping digits via `FCStringAnsi::Snprintf` `"%.*e"` at precisions 1..17 + `Atof` round-trip check, `%.17g` fallback, `-0.0` kept) plus `EscapePythonString` (manual UTF-8 decode, the `json.dumps(ensure_ascii=True)` rules). Non-finite headache / playtime refuses the save. The loader still does NOT verify checksums on load — only the writer computes them now. `SaveToSlot` is unchanged (UE JSON sidecar, no checksum, by design); the writer is an explicit export.
- **Game-mode + character wiring** — `ShowPauseMenu` / `HidePauseMenu` / `TogglePauseMenu` / `IsPauseMenuOpen` / `IsAnyMenuOpen`, `PauseMenuClass`, `ActivePauseMenu`, `TitleMapName`, `PlayerSettings` + `LoadPlayerSettings` (BeginPlay) / `SavePlayerSettings`, `GetDifficulty` / `SetDifficulty`, `WritePythonSaveToSlot` (writes the current save to the slot's JSON path, the one the Python directors read), and `UpdateMenuPauseState` — the one shared pause rule: paused exactly while a menu is open. `ShowSaveMenu` / `HideSaveMenu` were refactored onto it; opening either menu closes the other first. `AEchoCharacter::PauseAction` + `PausePressed` (null-guarded, `Started` binding) toggles the pause menu.
- **Python mirror + validator** — `save_convert.py` gains `cpp_float_repr`, `cpp_escape_string`, `cpp_canonical_json`, `cpp_pretty_json`, `write_python_save_mirror`, `validate_cpp_writer_mirror`; `cpp_validate.py` gains `validate_pause_savewriter_classes()` + the mirror hook. The mirror test caught one real spec bug before commit: Python's `json.dumps` DOES escape DEL (0x7F) as `\u007f` (CPython's ASCII escape regex is `[^ -~]`), so the C++ escaper and its comment were fixed from `>= 0x80` to `>= 0x7F`.
- **Docs** — `Docs/cpp-pause-savewriter.md` (both pieces, pause/settings flow, SHA-256 + canonical-JSON rules, 12 lines to check first, NOT-yet-in-C++ list); `Docs/cpp-module.md` gains ECHO-CODE-13 and the ECHO-CODE-11 line no longer calls the pause menu a laptop step; `Docs/cpp-hud-menus.md` §6 pause-menu item + the pause-behaviour paragraph updated the same way; `Docs/cpp-save-converter.md` checksum note updated (SHA-256 now exists in C++, load still does not verify); build guide + Grok handoff + echo_validate pins moved 93 → 94 / sprint 12 → sprint 13.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; cpp_validate PASSED (incl. new pause/save-writer section + writer mirror hook, 0 errors: 22-float battery, 14-string battery, canonical and file byte-identical to `json.dumps`, written save validates clean, checksum `d582fb0df78bea6f` matches Python's own); echo_validate PASSED; intro_validate OK; campaign_walk PASSED (214 beats ending The Witness); mock_run --all 0 failures. Brace/paren/bracket balance checked on all touched C++ files (all 0). No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 32 headers / 32 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-pause-savewriter.md`; PIE the pause flows (Escape opens the menu, game pauses, Resume unpauses, Save opens the save menu without stacking, Quit autosaves then opens the title map — or fires the quit event with no map assigned) and the settings flows (volumes/difficulty/subtitles persist to `ECHO_settings.json` and survive a restart); export a Python save from C++ (`WritePythonSaveToSlot`) and load it with the Python directors (`validate_save_dict` clean); push all 94 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due after the eighth batch, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §96 still stands.

## §99 — Code sprint 15: incapacitated fall-down, lockpick cancellation, wider Timeline Sight highlights, flare/smoke audio (ECHO-CODE-15, Nov 22, 2026)

**Tree state found:** clean at HEAD `f4936bc` (95 total commits), exactly as briefed. No work in progress — and no leftover uncommitted sprint-14 files (the §97 scare did not repeat).

**What was built (96 total commits, local only, no push):** the four polish items sprint 14 left open in `Docs/cpp-visuals-gameinstance.md` §6.

- **Incapacitated fall-down** (`AEchoEnemy::SetIncapacitated` + `bRagdolled` / `bLyingPose`) — the body falls down where it was knocked out instead of standing there. Two paths, chosen at runtime: ragdoll (`SetSimulatePhysics(true)` + `WakeAllRigidBodies()`, capsule collision off, movement mode `MOVE_None` first, `"Ragdoll"` collision profile) when the mesh has a physics asset — the template mannequin does — and a code-driven lying pose (`SetRelativeRotation(FRotator(-90, 0, 0))`, a felled-tree fall about the mesh origin at the feet) when it does not. The director's state is untouched: the body still counts toward wave clears. A proper fall animation / montage is still a laptop step.
- **Lockpick movement cancellation** (`UEchoCombatComponent`) — the component now ticks (it did not before; the tick returns immediately unless a hold is running, so no per-frame cost outside a hold) and cancels a running 3 s hold on mantle (`bIsMantling`), on moving further than `LockpickCancelDistanceCm` = **25 cm** (design value — a shuffle, not a step; sprinting cancels through this check), or on losing focus — with `OnLockpickCancelled(Reason, Target)` for the HUD. `CancelLockpick()` routes through `CancelLockpickWithReason("cancelled")`. The door never opens on a cancel.
- **Wider Timeline Sight highlight set** (`UEchoTimelineSightEffect`) — living enemies within `SightEnemyRangeCm` = **2000 cm** (the detection range, so the sight shows exactly the enemies that could see the player) get stencil 1, nearest first, up to `MaxSightEnemyHighlights` = **8**; incapacitated enemies are never highlighted. Patrol waypoints of routes the player has read with the binoculars (`OnRouteSpotted` bound in `BeginPlay`, remembered in `SpottedRouteIds`) and the current anchor's flickers within `SightHighlightRangeCm` = **2500 cm** are exposed as HUD points via `GetVisibleSightPoints()` + `OnSightPointsChanged` (fires only on a real change), nearest first, up to `MaxSightHighlights` = **12**. The current anchor comes from the time-travel manager's `CurrentAnchorId`; the present has no flickers.
- **Flicker data** (`EchoFlickerData`, generated by `Kit/tools/gen_flicker_data.py`) — **125 points: 5 anchor (A2: 3, A3: 2) + 120 historic (H1–H40 × 3)**, each with trigger id, anchor, beat, map-frame location, and checklist label, mirrored from `anchors_beats.py` / `historic_beats.py` TRIGGERS / CHECKLIST. The generator asserts the counts and every beat's anchor; the validator's test hook checks all 125 points against the Python tables field for field. Locations are in the same map frame the patrol routes use.
- **Flare / smoke audio** (`UEchoToolEffects`) — four `USoundBase` slots, null until assigned: `FlareIgnitionSound` (one-shot, S_FlareIgnition), `FlareBurnLoopSound` (loop attached to the light, S_FlareBurnLoop, 30 s), `SmokePopSound` (one-shot, S_SmokePop), `SmokeHissLoopSound` (loop attached to the emitter, S_SmokeHiss, 20 s). Loops attach with `bStopWhenAttachedToDestroyed = true` and are stopped explicitly in `Tick` when their visual expires. **Honest gap, stated in the doc:** `audio.py` has no matching `SFX_EVENTS` entries for flare or smoke (closest are the `fire_crackle` bed and the `gas_hiss` event) — the four C++ names are the spec the audio pass must add, with the `.ogg` files.
- **Docs** — `Docs/cpp-polish-sprint15.md` (all four pieces, asset specs, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-15; `Docs/cpp-visuals-gameinstance.md` §6, `Docs/cpp-failstate.md`, and `Docs/cpp-tools-companions.md` updated the same way (the four items are no longer open); one stale pin fixed in `Docs/cpp-module.md` (ECHO-CODE-12 still called the GameInstance a laptop step — it was built in sprint 14); build guide + Grok handoff + `echo_validate` pins moved 95 → 96 / sprint 14 → sprint 15.
- **`cpp_validate.py`** gains `validate_polish_sprint15_classes()`: the ragdoll / lying pose, the lockpick tick-cancel (tick, start location, three reasons, the delegate), the wider sight set (ranges, budgets, enemy stencil, spotted routes, flicker points, the point list + change event), the generated flicker table (count + the 125-point field-for-field hook against the Python directors), the four audio slots (one-shots + loops, stop on expiry), the doc, and the closed-ticket check (no TODO (ECHO-CODE-15)). One scanner lesson, same as sprint 14: a crude regex balance check (strip `//` before strings) false-flags these files — the proper scanner (block comments, then line comments, then strings, then char literals) shows all 10 touched C++ files balanced at 0. `cpp_validate.py` itself parses clean (`ast.parse`); its crude-scanner +5 parens is the same regex artifact.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; `cpp_validate` PASSED (incl. new polish section + flicker hook); `echo_validate` PASSED; `intro_validate` OK (33 beats, 39 triggers, 97 quests); `campaign_walk` PASSED (214 beats ending The Witness); `mock_run --all` 0 failures; `audit6` 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance 0 on all 10 touched C++ files with the proper scanner. No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 36 headers / 36 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-polish-sprint15.md`; PIE the fall-down (ragdoll vs lying pose — check `bRagdolled` / `bLyingPose` to see which path ran; wave still clears), the lockpick flows (move → `"moved"`, vault → `"mantle"`, look away → `"unfocused"`, stand still 3 s → complete and the door opens), and the sight flows (enemies outlined in range, A2's three flickers as HUD markers, binocular-read route waypoints appearing, list emptying out of range); assign the four sound assets (S_FlareIgnition, S_FlareBurnLoop, S_SmokePop, S_SmokeHiss) and add the matching `audio.py` `SFX_EVENTS` entries + `.ogg` files; build M_SightOutline + P_Smoke; push all 96 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §98 still stands.

## §100 — Code sprint 16: MRQ presets, fall montage, Niagara smoke (ECHO-CODE-16, Nov 22, 2026)

**Tree state found:** clean at HEAD `c851514` (96 total commits), exactly as briefed. No work in progress — and no leftover uncommitted sprint-15 files (the §97 scare did not repeat).

**What was built (97 total commits, local only, no push):** the three cinematic / asset-hook items the earlier sprints left open.

- **MRQ presets** (`FEchoMRQData`, generated by `Kit/tools/gen_mrq_data.py`) — **29 presets**, one per sequence, mirrored from `cinematics.py MRQ_PRESET_SPECS`: preset `MRQ_<SequenceId>_1080p_Draft`, 1920×1080, 24 fps, EXR, burn-in on, copied from `MRQ_Gala_1080p_Draft` and pointed at `/Game/ECHO/Cinematics/<SequenceId>`. The generator asserts all of it (29 specs, exactly the 29 sequences, the preset name, 1920×1080, 24 fps, EXR, burn-in on, the sequence path); the validator's test hook checks every preset field against the Python table. `AEchoCinematicDirector::ApplyMRQPreset` applies the spec at play time (called from `PlaySequence`), remembers it as `ActiveMRQPreset`, and broadcasts `OnMRQPresetApplied(SequenceId, PresetName)`; `RestoreGameplay` resets the active preset to default with the sequence. Honest limit, stated in the doc: an MRQ preset is an editor asset (`UMoviePipelineMasterConfig`) — the C++ holds the spec and hands the name to the render pipeline, it does not create the asset. The 29 preset assets are still a laptop step. A missing preset only logs; the sequence still plays.
- **Fall montage** (`AEchoEnemy::FallMontage`, `UAnimMontage*`, null until assigned) — `SetIncapacitated` now tries the montage first: `PlayFallMontage()` plays it on the mesh's anim instance (`Montage_Play`, a return of 0 means it could not start) and binds `HandleFallMontageEnded` to the anim instance's `OnMontageEnded`; when the montage ends — or is interrupted — the handler unbinds and calls `ApplyFallDown()`, so the body ends up lying down either way. A montage that is not the fall montage is ignored. The fall-down itself is unchanged, refactored into `ApplyFallDown()` (idempotent — a body already lying down does not fall twice) so the montage end and the no-montage path share it; `bFallMontagePlayed` reads whether the montage ran. The montage is the animation, the fall-down is the resting state: the capsule was already stopped and the patrol already stopped before the montage plays, so nothing re-drives the body while it folds. The montage asset (M_EnemyFall, ~0.6 s, root motion off, ending in a lying pose) is still a laptop step; with no montage assigned, takedowns fall exactly as in sprint 15.
- **Niagara smoke** (`UEchoToolEffects::SmokeNiagaraSystem`, `UNiagaraSystem*`, null until assigned) — the smoke hook is Niagara-first now: when assigned, `SpawnSmokeVisual` spawns a `UNiagaraComponent` from it (`UNiagaraFunctionLibrary::SpawnSystemAtLocation`) and never touches the Cascade template; when not assigned, the Cascade path runs exactly as before (P_Smoke); when neither is assigned, the cloud still caps sight and the log says the visual is missing, once per cloud. `FEchoSmokeVisual` carries both emitters now (`Emitter` / `NiagaraEmitter`); exactly one is set for a cloud with a visual. The hiss loop attaches to whichever emitter the cloud has (both are scene components). `Tick` deactivates and destroys the Niagara emitter (`Deactivate()` + `DestroyComponent()`) or the Cascade emitter (`DeactivateSystem()` + `DestroyComponent()`) when the cloud clears, and stops the hiss loop either way. A Niagara spawn that fails falls back to the Cascade template, with a log line. `Source/ECHO/ECHO.Build.cs` adds `"Niagara"` to the public dependencies (the plugin must be enabled — on by default in UE 5.8 template projects).
- **Docs** — `Docs/cpp-mrq-montage-niagara.md` (all three pieces, asset specs, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-16; `Docs/cpp-cinematics.md` (MRQ presets no longer a laptop step — the 29 preset assets are), `Docs/cpp-polish-sprint15.md` §9, and `Docs/cpp-visuals-gameinstance.md` §2 + §6 updated the same way (the fall montage and the Niagara hook are no longer open); build guide + Grok handoff + `echo_validate` pins moved 96 → 97 / sprint 15 → sprint 16.
- **`cpp_validate.py`** gains `validate_mrq_montage_niagara_classes()`: the generated MRQ table (29 presets + the field-for-field hook against the Python directors), the director apply step (method, delegate, active preset, the `PlaySequence` call, the reset in `RestoreGameplay`), the fall montage (slot, play, end handler, `ApplyFallDown`, `bFallMontagePlayed`, the ragdoll / lying pose still in the fall-down), the Niagara smoke (system slot, `SpawnSystemAtLocation`, the Cascade fallback, `NiagaraEmitter` on the visual, the Tick deactivate / destroy, the `Niagara` module in `ECHO.Build.cs`), the doc, and the closed-ticket check (no TODO (ECHO-CODE-16)). One validator bug found and fixed before commit: the doc quoted the literal ticket marker in its §9, so the closed-ticket check failed on the doc itself — rephrased to avoid the literal string, the same shape as sprint 15's doc.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; `cpp_validate` PASSED (incl. new MRQ/montage/Niagara section + MRQ hook); `echo_validate` PASSED; `intro_validate` OK (33 beats, 39 triggers, 97 quests); `campaign_walk` PASSED (214 beats ending The Witness); `mock_run --all` 0 failures; `audit6` 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance 0 on all 8 touched C++ files with the proper scanner. No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 37 headers / 37 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the ECHOEditor target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-mrq-montage-niagara.md`; PIE the MRQ flow (`PlaySequence("LS_Intro_Funeral")` — `OnMRQPresetApplied` fires with `MRQ_LS_Intro_Funeral_1080p_Draft`, `GetActiveMRQPreset` reads 1920×1080 / 24 fps / EXR / burn-in on while it plays and default when it finishes; create the 29 preset assets and render one sequence through MRQ), the fall (montage plays ~0.6 s, then ragdoll or lying pose, `bFallMontagePlayed` true, wave still clears; no montage = the sprint-15 fall), and the smoke (Niagara cloud appears and clears after 20 s with the hiss stopping; Cascade fallback when the Niagara system is removed; both removed = the cloud still caps sight with the log line); build M_EnemyFall, NS_Smoke, the 29 MRQ preset assets, M_SightOutline + P_Smoke; push all 97 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §99 still stands.

## §101 — Code sprint 17: the 4 referenced sequences + music / lighting / sound wiring (ECHO-CODE-17, Nov 22, 2026)

**Tree state found:** clean at HEAD `bd0e9a5` (97 total commits), exactly as briefed. No work in progress — and no leftover uncommitted sprint-16 files (the §97 scare did not repeat).

**What was built (98 total commits, local only, no push):** the two cinematic / audio items the earlier sprints left open.

- **Referenced sequences** (`AEchoCinematicDirector::PlayReferencedSequence`) — sprint 10's refusal is gone. `PlaySequence` routes EXISTING ids (LS_Prologue_Unveiling 768f, LS_Trial1_Shift 264f, LS_Trial1_Flythrough 480f, LS_Ripple_Demo 480f) to a `ULevelSequencePlayer` (`CreateLevelSequencePlayer`, auto-play, normal rate, no loop); the player drives playback and `Tick` returns early while one is playing. The director still takes/restores the view target and input and still broadcasts start / finish / skip; `SkipSequence` broadcasts the referenced id, not `CurrentSpec.SequenceId`. `ReferencedSequenceAssets` (per-id `ULevelSequence`, null until assigned — no data-only fallback, the asset IS the sequence) and `ReferencedSubtitleBeats` (optional narration beat per id, empty by default — the Python directors carry no subtitle beat or music cue for a referenced sequence, so the asset's own tracks carry the dialogue and music). The finish ordering is the point: on a natural finish the handler stops the player first, then `RestoreGameplay` destroys the sequence actor after the player stops; the handler does NOT unbind `OnFinished` inside its own broadcast (unsafe — the player is dropped and GC'd either way), while the stop/skip path unbinds in `RestoreGameplay`. `RestoreGameplay` also stops the sequence's music cue. `"LevelSequence"` + `"MovieScene"` added to `ECHO.Build.cs` (LevelSequence plugin must be enabled — on by default in UE 5.8 template projects).
- **Audio director** (`UEchoAudioDirector`, owned by the game mode via `CreateDefaultSubobject`, found through `GetAudioDirector()`) — the one place that plays music, SFX, and ambience and drives the lighting rig. Generated data (`Kit/tools/gen_audio_data.py` → `EchoAudioData`): **41 music cues, 73 SFX events, 14 ambience beds, 5 ducking contexts**, mirrored from `audio.py` and checked field-for-field by the validator's test hook. Music: one cue at a time, settings volumes (music 70 × master 80, Python defaults when no game mode), unassigned cue still "plays" and broadcasts `OnMusicCueRequested`. SFX: diegetic at a location, UI 2D, unassigned broadcasts `OnSfxRequested` and still returns true. Ambience: starts the bed's `music_key` cue and broadcasts bed + layers; replaying the current bed is a no-op. Ducking: dB applied to the director's own music component from the base volume each time (never compounded) and broadcast `OnDuckingChanged`. Lighting: `ApplyLightCue` scales every light on every actor tagged with the light name from its own base intensity (14 tags in the Python directors), returns the count scaled, broadcasts; `RestoreLights` puts them back — never automatic, a light cue is scene state. Set-piece sound: exact SFX key match plays at the player, otherwise logs + broadcasts `OnSetPieceSoundUnresolved` — checked live, **0 of the 13 sound events match a key exactly**, so the broadcast is the normal case. One real datum the generator had to learn: the "spider" cue has `tempo_bpm` 0 (silence is the music), so the tempo assert is `>= 0`.
- **Wiring** — `PlaySequence` plays the spec's `MusicCue` through the audio director (null-guarded; no director = the cue simply does not play) and `RestoreGameplay` stops it; `FireEvent` routes light events to `ApplyLightCue` (detail = tag, `LightMultiplier`) and sound events to `PlaySetPieceSound`, and `OnSetPieceEvent` still broadcasts for every kind (a level that already acts on the hook keeps working). Destruction and dialogue are unchanged (Chaos / VO still laptop steps).
- **Docs** — `Docs/cpp-sequences-audio.md` (both pieces, asset specs, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-17 and the ECHO-CODE-10 line no longer calls the referenced sequences a laptop step; `Docs/cpp-cinematics.md` (referenced sequences + music/lighting/sound wiring no longer laptop steps — the 4 assets, the per-id sounds, and the light tags are); build guide + Grok handoff + `echo_validate` pins moved 97 → 98 / sprint 16 → sprint 17.
- **`cpp_validate.py`** gains `validate_sequences_audio_classes()`: the generated audio table (counts + the field-for-field hook against the Python directors, including the 0-of-13 set-piece sound rule), the audio director (six entry points, three sound maps, delegates, light state, volume factors from the player settings), the game-mode ownership, the referenced sequences (asset map, subtitle map, `CreateLevelSequencePlayer`, `OnFinished` binding, dispatch, skip/stop/restore, music call, `StopMusic` in `RestoreGameplay`), the set-piece wiring, the Build.cs modules, the doc, and the closed-ticket check (no TODO (ECHO-CODE-17)).

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; `cpp_validate` PASSED (incl. new sequences/audio section + audio hook); `echo_validate` PASSED; `intro_validate` OK (33 beats, 39 triggers, 97 quests); `campaign_walk` PASSED (214 beats ending The Witness); `mock_run --all` 0 failures; `audit6` 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance 0 on all 11 touched C++ files with the proper scanner. No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 39 headers / 39 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-sequences-audio.md`; PIE the referenced sequences (assign the 4 assets, `PlayCinematic("LS_Trial1_Shift")` drives 264 frames / 11 s, finish + skip restore input, no asset = log + false), the music (funeral cue starts/stops with LS_Intro_Funeral; unassigned cue logs + broadcasts and the sequence still plays), the set-piece wiring (severed_line's "light drops" scales TrainSparks-tagged lights by 0.3; sound events broadcast unresolved), and the ducking (dialogue_choice_open −12 dB music, clear restores); assign the per-id sounds (41 cues, 73 events, 14 beds) and the 14 light tags; build the 4 LevelSequence assets; push all 98 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §100 still stands.

## §102 — Code sprint 18: Chaos destruction + convoy vehicles + the four tool sounds (ECHO-CODE-18, Nov 22, 2026)

**Tree state found:** clean at HEAD `dcf9e6e` (98 total commits), exactly as briefed. No work in progress — and no leftover uncommitted sprint-17 files (the §97 scare did not repeat).

**What was built (99 total commits, local only, no push):** the three remaining destruction / vehicle / audio items the earlier sprints left open.

- **Chaos destruction** (`UEchoDestruction`, owned by the set-piece director via `CreateDefaultSubobject`) — `FireEvent`'s destruction branch calls `ApplyDestruction(PieceId, Label, Detail)` and still broadcasts `OnSetPieceEvent` for every event. One event finds its geometry three ways, in order: the per-label `DestructionCollections` map (designer-assigned, by event label), the tag fallback (every actor tagged `Destruction_<PieceId>`), and the Python fallback (`OnDestructionFallback` — the level applies the paper-tear ripple material or hides the prop; the piece still plays). `FractureCollection` does `SetSimulatePhysics(true)` + `CrumbleActiveClusters()`; already-fractured collections are remembered and not re-fractured. Test hook: the 9 destruction events in the Python directors, labels checked against the doc. Three of the nine are NOT collections and the header/doc say so: "the escort flips" (the flip is the chase's `Pit()`), "paper tears around the ring" (a material), "the doors open" (the doors slide). `"GeometryCollectionEngine"` added to `ECHO.Build.cs` (Chaos / Geometry Collection plugin must be enabled).
- **Convoy vehicles** (`AEchoConvoyCar` / `AEchoHelicopter`, new `EchoConvoyVehicles.h/.cpp`) — mesh slots null until assigned (BP_Convoy / BP_RamCar / helicopter body + rotor), best-effort (a car with no mesh still drives, invisibly). The chase drives them when the level assigns them through `UEchoConvoyChase::SetVehicles` (any of the three may be null): `Advance` moves the lead car to the next waypoint and drives it at the chase speed (reaching the gates stops it), `Ram` drops the ram car's speed 300, `Pit` flips it (mesh rolls 180 degrees, stops for good) while the convoy keeps moving, `Heli` flies the helicopter 500 cm ahead and 300 cm up and hovers it, rotor spinning at 1440 deg/s (design value). With no vehicles assigned the chase works exactly as before.
- **The four tool sounds** — `S_FlareIgnition` / `S_FlareBurnLoop` / `S_SmokePop` / `S_SmokeHiss` added to `audio.py` `SFX_EVENTS` in the existing shape (bus sfx, priorities 2/3/2/3, diegetic, notes naming the tool), closing the sprint-15 gap. Counts move: **41 music cues, 77 SFX events, 14 ambience beds, 5 ducking contexts**; `gen_audio_data.py` regenerated `EchoAudioData` (77 events); pins moved in `echo_validate.py` (SFX count check, AU4-05 QA pin) and `Docs/qa-playtest.md` AU4-05/AU5-05 (41 cues / 77 SFX / 34 files). The older design docs still quote 73 — historical counts as of their writing, not live pins, left alone. The `.ogg` files are still to-pull (no `SOUND_CATALOGUE` entry invented). The audio director gains `PlaySfxLoopAttached` (loop attached to a component, settings SFX volume, stops when the component is destroyed) and `HasSfxSound`; `UEchoToolEffects` plays each tool sound through the director when it has a sound for the event and falls back to its four slots when the level runs the template game mode or the director has no sound — so a director with no sound does not swallow the slot fallback.
- **Docs** — `Docs/cpp-destruction-vehicles.md` (all three pieces, asset specs, 12 lines to check first); `Docs/cpp-module.md` gains ECHO-CODE-18 and the ECHO-CODE-15/17 lines no longer say 73 SFX / no matching entries; `Docs/cpp-cinematics.md`, `Docs/cpp-sequences-audio.md` (73 -> 77), `Docs/cpp-polish-sprint15.md` §5, `Docs/cpp-mrq-montage-niagara.md`, `Docs/cpp-tools-companions.md`, `Docs/cpp-visuals-gameinstance.md` updated the same way; build guide + Grok handoff + `echo_validate` pins moved 98 -> 99 / sprint 17 -> sprint 18 (the Grok handoff's sprint list also fixed a pre-existing typo: MRQ presets were sprint 16, not 17).
- **`cpp_validate.py`** gains `validate_destruction_vehicles_classes()`: the destruction hook (map, tag fallback, fracture call, two delegates, director ownership, `FireEvent` branch, the 9-event test hook), the vehicle actors (mesh slots, drive / flip / fly entry points, the chase wiring), the four tool sound events (the `audio.py` shape, the regenerated 77-event table, the generator assert, the director's loop-attached play + `HasSfxSound`, the tool effects' director-first wiring with the slot fallback), the Build.cs module, the doc, and the closed-ticket check (no TODO (ECHO-CODE-18)). The sprint-17 validator's counts moved 73 -> 77 with it.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; `cpp_validate` PASSED (incl. new destruction/vehicles section + destruction + tool-audio hooks); `echo_validate` PASSED; `intro_validate` OK (33 beats, 39 triggers, 97 quests); `campaign_walk` PASSED (214 beats ending The Witness); `mock_run --all` 0 failures; `audit6` 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance 0 on all 12 touched C++ files with the proper scanner. No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module now 41 headers / 41 sources.

**NOT decided here:** T1_LOOK stays "night", Q1-Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-destruction-vehicles.md` (enable the Geometry Collection plugin if the editor reports the `GeometryCollectionEngine` module missing); PIE the destruction (assign a collection for "the platform shreds", run `severed_line` — the platform shreds at 2.0 s, `OnDestructionFractured` fires with 1; remove it and confirm the fallback broadcast fires and the piece still plays; tag an actor `Destruction_severed_line` and confirm the tag path fractures it; replay and confirm no re-fracture), the vehicles (place BP_Convoy / BP_RamCar / the helicopter, `SetVehicles`, Advance moves the lead car, Ram drops the ram car's speed 300, Pit flips it while the convoy keeps moving, Heli flies the helicopter 500 cm ahead and 300 cm up, rotor spinning; no vehicles = the chase exactly as before), and the tool sounds (assign the four sounds on the director's `SfxSounds` map — ignition plays through the director at the settings' SFX volume, the burn loop stops when the light goes out; remove the director's sound and confirm the ToolEffects slot plays instead; assign neither and confirm the flare still burns, silently, with the log line); build the geometry-collection assets (StationPlatform 40 pieces, the station roof, the ElevatedTrack, the Chicago flat door panel, the lab door panel), the BP_Convoy / BP_RamCar / helicopter meshes, the rotor Niagara, and the four tool `.ogg` files; assign the per-id sounds (41 cues, 77 events, 14 beds); push all 99 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go); play the QA cases in PIE (all NOT RUN); import the 108 sourced assets and create the 108 Material Instances; run the 12 Blender scripts and import the FBX props; MetaHumans, Echo car mesh, weapon meshes, NPC Blueprints, VO recording. Everything in "Still needs the laptop" from §101 still stands.

## §103 — Code sprint 19: full-module compile-readiness audit (ECHO-CODE-19, Nov 22, 2026)

**Tree state found:** clean at HEAD `c2af58a` (99 total commits), exactly as briefed. No work in progress.

**What was done (100 total commits, local only, no push):** three passes over the whole C++ module — a mechanical scan of all 41 header/source pairs (pairs, first-include, GENERATED_BODY, forward-declared UPROPERTY use, UFUNCTION decl/definition matching, delegate Broadcast arg counts, AddDynamic bindings, unused includes, brace balance), a manual re-check of every "lines to check first" entry from sprints 1–18 against the current code, and a cross-file API grep + doc-pin sweep.

**Two real compile bugs found and fixed:**
- `EchoAudioDirector.cpp:151` — `UGameplayStatics::PlaySoundAtLocation(World, Sound, Location, GetSfxVolumeFactor())` passed a float where UE 5.8 expects a `FRotator` (no such overload; float does not convert to FRotator). Fixed by inserting `FRotator::ZeroRotator` before the volume. The two 3-argument sibling calls in `EchoToolEffects.cpp` were already correct. Closes sprint 17 #12.
- `EchoCombatComponent.cpp:360` — `UDamageType::StaticClass()` with no `DamageType.h` include. Fixed by adding `#include "GameFramework/DamageType.h"`. Closes sprint 2 #9.

**One unused include removed:** `EchoEncounterDirector.cpp` included `EchoPatrolData.h` but uses no symbol from it (only a comment mentions a patrol route). Every other scanner-flagged include was a false positive (member access on a forward-declared type needs the complete type; engine symbols the header name does not spell; the file's own header).

**Five stale doc pins fixed:** `cpp-visuals-gameinstance.md` 95 → 99 commits, `cpp-polish-sprint15.md` 96 → 99, `cpp-mrq-montage-niagara.md` 97 → 99, `cpp-sequences-audio.md` 98 → 99, `GROK-HANDOFF.md` 73 → 77 SFX. Build guide + `echo_validate` pins moved 99 → 100 / sprint 18 → sprint 19 (including two stale error messages that said "89 local commits"), Grok handoff gains sprint 19 ("all nineteen").

**Scanner false positives documented in the doc (§2.4):** the interface's 1-decl-vs-2-GENERATED_BODY (a UINTERFACE + UCLASS pair), interface UFUNCTIONs with no definition (correct — implementers define them), `X::StaticClass` call sites mistaken for definitions, and the EchoSaveLoader paren imbalance (char-aware scan ends at depth 0).

**Flagged-line status (per sprint, §5 of the doc):** resolved by reading code or by this sprint's fixes — e.g. `OverlapMultiByObjectType` signature, `GetInstigatorController`, `MoveToLocation`/`MoveToActor` defaults, `TakeDamage` signature, generated headers with no U-macros (UHT skips them), `NSLOCTEXT` key uniqueness (8 keys, each once), SHA-256 tables (K 64, H0 8, counted), `bIsMantling` public, `SpawnSystemAtLocation` 9-arg order, `SpawnSoundAttached` arg order (both call sites), GeometryCollection include path, Niagara plugin enabled in the `.uproject`. Still open (need UBT/UHT): the consolidated 12-item list in `Docs/cpp-compile-readiness.md` §3 — led by `FString(1, ANSICHAR)` in `FormatPythonFloat`, `Payload->Values.Add`, the `TMap<FName, TObjectPtr<...>>` UPROPERTYs with forward-declared value types, the sight post-process member names, and the `CreateLevelSequencePlayer` call.

**Docs** — `Docs/cpp-compile-readiness.md` (method, fixes, consolidated ranked 12, per-file findings table for all 41 pairs, per-sprint flagged-line status for sprints 1–18, NOT-yet-in-C++ list, first-compile steps); `Docs/cpp-module.md` gains ECHO-CODE-19.

**`cpp_validate.py`** gains `validate_compile_readiness_audit()`: pair completeness, own-header-first, no forward-declared type used by value in a header, no TODO without a ticket, the two fixed bugs (and the removed include), and a check that the doc covers every sprint's flagged lines plus the twelve ranked items.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; `cpp_validate` PASSED (incl. new compile-readiness section); `echo_validate` PASSED; `intro_validate` OK (33 beats, 39 triggers, 97 quests); `campaign_walk` PASSED (214 beats ending The Witness); `mock_run --all` 0 failures; `audit6` 0 FIX / 18 notes (pre-existing notes only). Brace/paren/bracket balance 0 on all touched C++ files with the proper scanner. No gameplay counts changed (audit sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 520 QA cases all NOT RUN. C++ module still 41 headers / 41 sources.

**NOT decided here:** T1_LOOK stays "night", Q1-Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT reports, starting with the consolidated 12 lines in `Docs/cpp-compile-readiness.md` §3 (the two fixed bugs should already compile — if they do not, the fix itself is the first thing to re-check); PIE-test every flow in the sprint docs' "Still needs the laptop" sections and all 520 QA cases in `Docs/qa-playtest.md` (all NOT RUN); build the asset list in §6 of the new doc (M_SightOutline, P_Smoke, NS_Smoke, M_EnemyFall, 29 MRQ preset assets, 4 LevelSequence assets, SoundMix, geometry collections, BP_Convoy/BP_RamCar/helicopter, four tool `.ogg` files, 108 sourced assets + Material Instances); push all 100 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go). Everything in "Still needs the laptop" from §102 still stands.

## §104 — Code sprint 48: NARRATION table mirror + trials-deepening offline tranche (ECHO-CODE-48, Nov 23, 2026)

**Tree state found:** clean at HEAD `ac39de8` (128 total commits), exactly as briefed. Code sprints 1–47 done; nothing in progress. (Note: this log's sections stop at §103 / sprint 19 — sprints 20–47 were recorded in their per-sprint `Docs/cpp-*.md` files and in `cpp_validate.py`, not appended here. This section resumes the log at the next free number, §104.)

**What was done (129 total commits, local only, no push):** the NARRATION table mirror + the next offline tranche.
- **NARRATION mirror** — `Kit/tools/gen_narration_data.py` (same generator pattern as `gen_rescue_data.py`: plain structs, plain member assignment, `cpp_escape` with `\u` escapes) writes `Source/ECHO/Public/EchoNarrationData.h` + `Source/ECHO/Private/EchoNarrationData.cpp` with **47 captions**, field-for-field against `accessibility.py` NARRATION (every caption names a real beat, every caption a bracketed stage direction, no `(Flag:` suffix). `UEchoTTSEngine::EnqueueNarration` (header + cpp, includes `EchoNarrationData.h`): looks the caption up, strips the brackets (mirror of Python `n.strip("[]")` via `RemoveFromStart("[")` / `RemoveFromEnd("]")` after `TrimStartAndEndInline`), then `EnqueueLine("narration", ...)` through the same sanitise + gate; false when no caption / TTS disabled / empty. `AEchoCinematicDirector::FindTTSEngine` (mirrors `FindAudioDirector`, game mode `GetTTSEngine()`, null-guarded) + `EnqueueNarrationForSubtitle` called at all three subtitle-broadcast sites (Tick shot change, `PlaySequence` first shot, `PlayReferencedSequence` assigned narration beat); no-caption and no-engine are no-ops. `AEchoHUD::GetNarrationCaption` (static `BlueprintPure`): returns the caption text, brackets included, or empty when the beat has no narration caption. This closes the sprint-47 follow-up (narration captions are now enqueued); the platform synth is still unbound, so the queue is heard in PIE, not here.
- **Offline tranche: trials deepenings TD2–TD6 (30 cases)** — `Content/Python/echo_kit/trials_deepening_offline.py` (`validate_trials_deepening_offline()`, 30 cases, 0 errors). The detail-pass D4–D10 tranche (58 cases) was examined first and rejected: every case's How says "In PIE" and the assertion is a visual read, so only ~5 (the no-duplicate-MI cases, whose How text itself cites the offline one-slug-one-key check) are genuinely offline-checkable. The TD tranche was chosen because the Python directors already simulate exactly what those cases check (dialogue sessions, PuzzleSession picks, patrol routes, fail states, no-shift invariant). Two real findings fixed during the run, not assumed: (1) deepening 2 has only **four** Sight closes — T3B.12d and T5B.7c are pick puzzles with no `reads_flags` (CLOSE_BEATS[2] corrected to T2B.12d, T4B.7c, T6B.7c, T7B.7c); (2) four deepening-6 patrols (`trials_alley_watch`, `trials_garage_watch`, `trials_court_steps`, `trials_garage_guard`) are mode **"pingpong"**, not "loop" — verified in `patrols.py` `Patrol.step`: pingpong reverses at the ends and walks forever (only "once" terminates), so the mode check accepts "loop" or "pingpong".
- **Triage** — 30 OFFLINE entries added to `Kit/qa/gen_qa_triage.py` (validator `trials_deepening_offline.validate_trials_deepening_offline`); generator re-run; `Kit/qa/qa-triage.json` now reads **counts: total 567, offline-covered 83, pie-only 431, blocked 53**; all 31 TD-prefixed cases offline-covered (30 new + TD6-07, already offline via `trials_difficulty`); trials PIE step now 7 cases (TR-01–07 only). Blocked clusters unchanged (53).

**Docs** — `Docs/cpp-narration-offline.md` (both pieces, the tranche picked and why, the honest limit, the 12 lines to check first, what is NOT yet in C++); `Docs/qa-triage.md` (§1 state line, §3 coverage table 53/461/53 → 83/431/53, §3.1 adds the trials_deepening_offline row, §4 Step 0 53 → 83 cases, Step 1 461 → 431 PIE cases, Step 6 trials 37 → 7 cases, §5 461 → 431, §11 added); `Docs/cpp-module.md` gains ECHO-CODE-48 (and the ECHO-CODE-47 entry notes narration is now mirrored); build guide + Grok handoff + audit-3/4/5 + packaging docs pins refreshed to 129 commits / 79 headers / 79 sources (126 delegates, 160 Broadcasts).

**`cpp_validate.py`** gains `validate_narration_offline_classes()`: the generated narration table field-for-field vs Python NARRATION (count 47, order, every caption byte-identical after the `cpp_escape` round-trip — the first draft of the check used the wrong extraction shape, `Out.Add(FEchoNarrationCaption(TEXT(...)))`, and failed 0/47; the generator actually writes the rescue-data member-assignment shape, `Spec.BeatId = FName(TEXT(...)); Spec.Caption = TEXT(...);`, and a second real bug in the first draft was one `\)` too many in the caption regex — `TEXT("...")` closes with one paren, not two; both fixed, check now passes), the TTS `EnqueueNarration` lookup/bracket-strip/sanitise/gate, the cinematic director wiring at the three broadcast sites, the HUD caption accessor, the trials_deepening_offline run live with 0 errors, the triage counts 83/431/53, the sprint doc, and the closed-ticket check (no TODO (ECHO-CODE-48)). The audit-3/4/5 + packaging validators' pin checks move 128 → 129 / 78 → 79; `validate_qa_triage_classes` and `validate_offline_coverage_classes` move their triage-counts pins 53/461/53 → 83/431/53 (the sprint-47 doc's own "53"/"461" pins stay — it is a historical record). `echo_validate.py` build-guide pins move 128 → 129 / sprint 47 → sprint 48.

**Validators (all on the committed tree — run before commit, results recorded here):** py_compile clean; `cpp_validate` PASSED (incl. the new narration / offline section + the trials-deepening run live, 30 cases, 0 errors); `echo_validate` PASSED; `intro_validate` OK (33 beats, 39 triggers, 97 quests); `campaign_walk` PASSED (214 beats ending The Witness); `mock_run --all` 0 failures; `audit6` exit 0 (notes only, pre-existing). Brace/paren/bracket balance 0 on all 8 touched C++ files with the proper scanner. No gameplay counts changed (code sprint, not content): 1,072 beats (1,124 in data), 1,282 triggers, 97 quests, 72 encounters, 14 weapons, 98 patrols, 29 cinematics, 16 set pieces, 54 anchors, 567 QA cases (83 offline-covered / 431 pie-only / 53 blocked). C++ module now 79 headers / 79 sources.

**NOT decided here:** T1_LOOK stays "night", Q1–Q10 open, Miami High name, save-Ava/Isabella branching, ending-lens gating, no 1939 Germany content. No Unreal run, PIE, MRQ render, or in-engine screenshot. No push (no git auth on this VM). No bundle built or uploaded — that needs Hunter's go.

**Still needs the laptop:** compile the `ECHOEditor` target in UE 5.8 and fix whatever UBT/UHT reports, starting with the 12 lines in `Docs/cpp-narration-offline.md` §5 (the least-sure ones: `EchoTTSEngine.cpp` `RemoveFromStart`/`RemoveFromEnd`, `EchoHUD.h/.cpp` static `UFUNCTION(BlueprintCallable, BlueprintPure)` returning FString on an AHUD subclass, `EchoCinematicDirector.cpp` `FindTTSEngine` cast + `EnqueueNarrationForSubtitle` call sites, generated `EchoNarrationData.cpp` `\u` escapes in TEXT() literals); PIE the narration flows (a cinematic with a narration subtitle beat — caption queued ahead of the beat's subtitles, HUD resolves it through `GetNarrationCaption`, a dialogue beat's subtitle enqueues nothing extra; TTS off = nothing queued; no synth bound = line stays queued) and the trials deepening flows in Step 6's remaining 7 cases (TR-01–07); push all 129 local commits from his laptop (the Nov 22 487 MB bundle covers only through `831bb2b` — a fresh bundle is due, on his go); play the QA cases in PIE (431 left, all NOT RUN); build the asset list in `Docs/cpp-compile-readiness-5.md` §6. Everything in "Still needs the laptop" from §6 of `Docs/cpp-offline-coverage.md` still stands.
