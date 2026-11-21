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
