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
