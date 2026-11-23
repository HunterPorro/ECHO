# ECHO — Unreal Build Guide

**The one document for opening this project on a laptop and turning it
into a playable game.** Read it top to bottom, in order. Nothing in
this guide was done on the build VM — there is no Unreal Editor there,
no Play-In-Editor run has ever happened, and no in-game screenshot
exists yet. The first real screenshot comes from §6.

**Current state (Nov 23, 2026, after code sprint 47 (the
offline QA coverage expansion + the small blocked items):**
128 local commits, nothing pushed via git. 1072 campaign beats (1124 in
the data with the 52 Rivers interludes), 97 quests, 298 subtitled,
263 VO beats / 527 lines (scripted only — no recording exists).
108 sourced assets / 33 models / 15 HDRIs on disk under
`Content/ECHO/Imported/` (~428 MB), catalogue 23/24. Three vertical
slices, a full-campaign walk (214 beats), 72 combat encounters,
16 traversal routes, 79 puzzles, 29 cinematics, 16 set pieces.
All offline validators pass; every QA case (567) is NOT RUN.
The C++ module (`Source/ECHO/`, code sprints 1–47: core + combat +
enemy AI + save converter + fail-state listener + full mantle +
time-travel gate + tool effects + companions + anchor jump +
cinematics + set pieces + HUD + save/load menus + level loading +
state machines + pause menu + Python-save writer + visuals +
GameInstance + polish + MRQ + sequences + audio + destruction +
vehicles + compile audit + SoundMix + ripple + rotor + director
hooks + beat hook + second audit + dialogue director + quest
director + anchor director + historic director + trials director +
anchor-chapter director + third audit + hub director + campaign
director + intro director + save-slot delete + fourth audit +
epilogue director + quest journal viewer + collectibles journal
viewer + collection path + conversation session + ripple
erasure + sight reveal hook + scrip shop + scrip purchases
round-trip + fifth audit + packaging + staging config) is
written and
validator-checked, NOT compiled — see
`Docs/cpp-module.md`, `Docs/cpp-beat-hook-audit2.md`,
`Docs/cpp-compile-readiness.md`, and
`Docs/cpp-compile-readiness-3.md`
for the first-compile steps.

---

## 0. What you need

- **Unreal Engine 5.8** (the `.uproject` targets 5.8; do not open it
  in 5.9+ and convert — the Python directors and the sequencer work
  were written against 5.8).
- A Windows or Mac laptop with a GPU. The project is ~428 MB of
imported assets plus the repo; a full lighting bake of the hub
  (`L_Hub_Lakemont`, 1128 mock actors, budget 1250) is the heaviest
  single step.
- Git. Python 3 (for the offline validators only — the editor runs
  its own Python).
- The plugins the project already enables: PythonScriptPlugin,
  EditorScriptingUtilities, SequencerScripting, MovieRenderPipeline,
  Niagara, ChaosVehiclesPlugin, EnhancedInput, ModelingToolsEditorMode.

## 1. Get the code

```bash
git clone https://github.com/HunterPorro/ECHO.git
cd ECHO
git log --oneline -5        # confirm you are on the latest HEAD
```

If you already have a clone, `git pull` instead. The repo is public.
**Do not** copy the project by zipping the folder — the `.uproject`,
`Config/`, and `Content/Python/` must come from git, or the Python
path setup in `Content/Python/echo_build_all.py` will not match.

Open `ECHO.uproject` in UE 5.8. On first open, let it compile the
shaders and copy the Third Person template content in (the stock
`BP_ThirdPersonCharacter` is the fallback for movement until the
C++ character is proven in PIE — see `Docs/cpp-module.md`;
`Kit/setup.ps1` does the template copy). If the editor warns that Manny/Quinn are missing,
that is the template copy, not a project error — see §8.

## 2. Check readiness first (5 minutes, before importing anything)

Offline, from the repo root:

```bash
python3 Content/Python/echo_kit/echo_validate.py     # must print PASSED
python3 Content/Python/echo_kit/intro_validate.py    # must print OK
python3 Content/Python/echo_kit/cpp_validate.py      # C++ module, must print PASSED
python3 Content/Python/echo_kit/deepen3_validate.py  # trials + josh pins
python3 Content/Python/echo_kit/audit6.py            # expect 18 findings, 0 FIX, 18 notes
python3 Kit/tools/mock_run.py                        # 0 failures on every target
```

Then in the editor, Output Log → Python console:

```python
from echo_kit import unreal_ready as UR
UR.report()
```

`UR.report()` is the machine-readable version of this guide's
checklist: sourced assets (108 textures / 33 models / 15 HDRIs),
catalogue coverage (23/24 — only `MI_Ripple_Paper` is left, a
torn-paper edge effect, not a surface), and how many of the 108
Material Instances exist yet (expect **0/96** on first open — that
is normal, §4 creates them). To get a writable checklist:

```python
UR.write_checklist("Saved/ECHO_unreal_checklist.txt")
```

`UR.missing_material_instances()` lists the exact MI paths to create.
`UR.stage_readiness("slice")` gives beats / maps / build command per
stage. All of it works offline too — offline it prints the plan,
in the editor it prints the measured state.

## 3. Import the 108 sourced assets

Full procedure: **`Docs/ASSETS-SOURCED.md` §4**. Do not improvise
the import settings — the three rules that matter:

1. **Textures** (`Content/ECHO/Imported/PolyHaven/Textures/<slug>/`):
   the editor picks up files already on disk under `Content/` on
   project open / rescan. For each set confirm: diffuse → sRGB **on**;
   roughness → sRGB **off**; normal (`*_normal_1k.jpg`) → sRGB **off**,
   **Compression: Normalmap**, "Flip Green Channel" **off** (DirectX
   normals). Getting a normal map wrong here is the single most
   common way the game ends up looking wrong.
2. **Models** (`Content/ECHO/Imported/PolyHaven/Models/<slug>/`):
   drag each `.fbx` into the Content Browser. Import at 1k, do not
   generate LODs by hand. Place them where the dressing / level
   builders expect them (street lamps on Delancey and the gala plaza,
   hydrant + trash can in the Trial 1 alley, crates in the FAR
   warehouse / sewers, planters on the gala plaza, manhole cover at
   the sewer entry, school chairs in Miami High). The greybox
   dressing boxes they replace are tagged
   `ECHO.Dress.<map>.<label>` — delete the box when the mesh lands.
3. **HDRIs** (`Content/ECHO/Imported/PolyHaven/HDRI/`): import each
   `.hdr` (sRGB off), then set the sky / HDRI backdrop per map from
   `graphics_detail.HDRI_ENVIRONMENTS` (night rain for Trial 1,
   golden hour for Miami, overcast for the funeral). Add the
   volumetric / weather specs from
   `graphics_detail.WEATHER_VOLUMETRICS` and the per-state
   post-process volumes from `graphics_detail` /
   `visual_design.post_process_for(state)`.

Verify after import: `UR.report()` again — on-disk errors must stay
0. `ET.verify()` in the editor console (see `editor_tools.py`) runs
the offline validators from inside the editor.

## 4. Create the 108 Material Instances (the big manual step)

For each catalogue key in `settings.SOURCED_TEXTURES` (108 keys):

1. Create a Material Instance named `MI_<key>` under
   `/Game/ECHO/Imported/PolyHaven/Materials/` (e.g.
   `MI_Floor_BlackMarble`), parented to the project's master
   material, and plug in Diffuse / Roughness / Normal from the
   texture paths in `SOURCED_TEXTURES[key]`.
2. Uncomment the matching line in `settings.py`
   `SOURCED_MATERIAL_OVERRIDES`. **All 108 lines are present now**
   (the 19 pass-3/4 keys that had no line were added in the
   Unreal-ready pack, and the 8 pass-5 keys were added in the hero
   pass — do not re-add them, just uncomment).
3. Tick it off in `Saved/ECHO_unreal_checklist.txt` (or re-run
   `UR.missing_material_instances()` — the list shrinks as you go).

`materials.get()` warns and falls back to the generated material if
a path is missing, so a half-finished set degrades gracefully
instead of breaking the build. Do the gala + Trial 1 keys first
(the slice-1 maps, §5), the rest after.

The two keys that are **not** real surfaces and have no source
texture: `MI_CarGlass_Dark` and `MI_Glass_Frosted` are derived
glass textures made from scratch (in `Derived/`), and
`MI_Ripple_Paper` is procedural only — do not hunt for a Poly Haven
file for it.

## 5. Build slice 1 — the first ~30 minutes (do this first)

Slice 1 is the gala → robbery → funeral → lab → Trial 1 start,
53 beats, 6 maps (`L_Prologue_Gala`, `L_Intro_RiversHome`,
`L_Intro_Funeral`, `L_Intro_KillersHouse`, `L_Intro_Lab`,
`L_Trial1_Riverside2008`). Full spec: `Docs/vertical-slice.md`.

From the editor, run the build (or from a command line with
`UnrealEditor-Cmd.exe`):

```
ECHO_STAGES=slice python echo_build_all.py
```

That is the entry point in `Content/Python/echo_build_all.py`
(run it in the editor via Tools → Execute Python Script, or
`import echo_build_all` in the Output Log console with
`ECHO_QUIT=0` to keep the editor open). It builds the maps, arms
the PIE directors (`intro_runtime.py`, `trial1_runtime.py`), and
runs the slice simulation. The simulation must print PASSED
(53 beats, ch. 7 / S1, headache 25, 12 dialogue picks, 6 puzzles).

Then **bake lighting** per map (Build → Build Lighting Only) and
run Play-In-Editor through the QA cases **VS-01–VS-12** in
`Docs/qa-playtest.md`. VS-01–VS-12 are all NOT RUN — you are the
first person to run them. Record pass/fail per case; a failed case
is a real bug to fix in the beat data or the director, not a
validator problem (see §8).

## 6. Slice 2, slice 3, then the rest

In this order — each slice is a self-contained playtest, and each
one unblocks the next:

| Stage | Command | What it is | QA cases |
|---|---|---|---|
| slice2 | `ECHO_STAGES=slice2 python echo_build_all.py` | Josh arc first hour, ch. 7–11b, 67 beats, 2 maps | VS2-01–VS2-12, CE-01–CE-08 (combat) |
| slice3 | `ECHO_STAGES=slice3 python echo_build_all.py` | Miami 1989 finale + epilogue walk, 35 beats, 4 maps | VS3-01–VS3-12 |
| trials | `ECHO_STAGES=trials python echo_build_all.py` | Trials 2–7, 149 beats, 6 maps | deepen3_validate pins + mock_run trials |
| hub | `ECHO_STAGES=hub python echo_build_all.py` | Lakemont hub, 57 hub quests | SC-01–SC-06 (side chains) |
| anchors | `ECHO_STAGES=anchors python echo_build_all.py` | Anchors A2–A4, 64 beats | AD2-01–AD2-06 |
| historic | `ECHO_STAGES=historic python echo_build_all.py` | H1–H40, 332 beats | HS-01–HS-12 |
| rivers | `ECHO_STAGES=rivers python echo_build_all.py` | Rivers interludes RV1–RV7, 52 beats | RV-01–RV-05, RV2-01–RV2-06, RV3-01–RV3-12 |
| all | `ECHO_STAGES=all python echo_build_all.py` | Gala + ripple demo | CW-01–CW-12 (full-campaign walk, 214 beats) |

Full-campaign walk spec: `Docs/campaign-walk.md`. Combat deepening:
`Docs/combat-deep.md`. Lighting rigs per map:
`graphics_detail.py` / `graphics_detail3.py` /
`graphics_detail4.py` / `graphics_detail5.py` (lighting rigs for
17 + 10 + 10 maps plus the hero-map pass, time-of-day rigs, 30 + 44
dressing items) and `graphics_detail6.py` / `graphics_detail7.py` /
`graphics_detail8.py` / `graphics_detail9.py` /
`graphics_detail10.py` (9 + 7 + 5 + 5 + 5 lighting-polish entries,
30 dressing items each). Dressing placement:
`visual_design.py` catalogue (23/24 materials) and the
`ECHO.Dress.<map>.<label>` tags. QA audit for this pack:
`Docs/qa-audit-15.md` (top 10 in-engine risks, what was checked,
what is NOT RUN).

## 7. What is NOT built yet (do not expect these to work)

- **UMG widgets** — 7 widget build checklists exist in `menus.py`;
  no widget is built in-editor. Dialogue still runs on console
  picks (`D.choose()`) until the widgets land.
- **NPC Blueprints** — 6 specs exist in `npc_ai.py`; no Blueprint
  is built, and there is no real in-engine perception AI yet
  (guard suspicion / patrol / investigate / search are data + a
  mock brain).
- **Weapon Blueprint + animations, spider mesh + laser, elevator
  car, `BP_Convoy`, `BP_RiversCar`, `BP_GetawayCar`** — scaffolds
  and state machines only (`combat.py`, `setpieces.py`).
- **MetaHuman cast, Echo car mesh, Fab downloads** — the cast is
  placeholder mannequins; the Echo is primitives (turntable +
  car parts in `gala.py`); Fab assets were never downloaded.
  cinematics — the 6 from deepening 3 are `LS_Trial1_Arrival`,
  `LS_Hub_Ferry`, `LS_Rivers_Crackdown`, `LS_Historic_Alexandria`,
  `LS_Josh_Unit14`, `LS_Epilogue_Morning` (all 384 frames, 4 shots), plus the 6 from
  cinematics deepening 4 — `LS_Historic_Boston1876`, `LS_Historic_MenloPark1879`,
  `LS_Historic_KittyHawk1903`, `LS_Historic_HarbourGrace1932`, `LS_Historic_Moon1969`,
  `LS_Hub_PressRun`.
- **MRQ presets** for the 29 cinematics (`cinematics.py`:
  `LS_Intro_Funeral`, `LS_Josh_Elevator`, `LS_Miami_Finale`,
  `LS_Josh_Convoy`, `LS_Severed_Line`, plus the 6 from the
  cinematics deepening — `LS_Intro_Board`, `LS_Trial2_Fire`,
  `LS_Josh_Strangers`, `LS_FAR_Bridge`, `LS_Sewer_Rise`,
  `LS_Portal_Jump` — plus the 6 from cinematics deepening 2 —
  `LS_Historic_Frombork`, `LS_Historic_Brno`, `LS_Historic_Paris`,
  `LS_Historic_Gombe`, `LS_Historic_SilverSpring`, `LS_Rivers_Ledger`.
  Specs exist in `cinematics.MRQ_PRESET_SPECS`,
  no preset is built. The gala / Trial 1 sequences
  (`LS_Prologue_Unveiling`, `LS_Trial1_Flythrough`,
  `LS_Trial1_Shift`) already have MRQ presets from the original
  build.)
- **VO recording** — all 232 VO beats / 465 lines are scripted,
  none recorded.
- **Trial 1 look**: `T1_LOOK` is `"night"` in the data; the script
  says 11 AM. That is Hunter's call, not yours (see
  `Docs/GROK-HANDOFF.md`).

## 8. When something fails

**Offline validator fails** — run it again and read the failure
line; it names the module, the beat, and the expected value. The
validators are the arbiter: fix the data, do not relax the pin
without a note in `COOPER_BUILD_NOTES.md` saying why.

| Validator | What it guards |
|---|---|
| `echo_validate.py` | Everything: intro, Trial 1, handoffs, ripple, quests, hub, dialogue, puzzles, patrols, lighting, vehicles, Josh, trials, save, HUD, ladder, levels, anchors, Rivers, historic, NPC AI, ambient, side content, rescue, collectibles, traversal, set pieces, packaging, audio, menus, accessibility, epilogue, slices 1–3, side deepening, campaign walk, combat deep, performance, graphics detail 1/3/4/5/6/7/8/9/10, unreal ready |
| `intro_validate.py` | Intro: 33 beats, 39 triggers, 92 quests, 10 timeline states |
| `deepen3_validate.py` | Trials 2–7: 149 beats, chapter order, dialogue flags, puzzles, patrols, lighting, combat/traversal, mock_run trials |
| `audit6.py` | Counts vs docs (campaign 1072, subtitled 298, VO 263), performance budgets, doc-count claims |
| `mock_run.py` | Simulated spawns per stage: 0 failures, actor counts per stage (trials 654, hub 1128, josh 719, intro 288, design 209, trial1 617, all 492, anchors 405, historic 2407, rivers 167) |

**A QA case fails in PIE** — first check the beat's trigger volume
exists on the right map (`mock_run.py <stage>` prints per-beat
trigger / note / light counts), then the director (`*_runtime.py`
for that chapter), then the save (`game_state.py` — chapter, state,
headache). Headache is capped at 100 and has no gameplay
consequence today — that is Hunter's design call (VS2-11), not a
bug.

**"Manny/Quinn not found" / mannequins in A-pose / walkers
gliding** — the Third Person template content was not copied, or
no idle/walk animation was found. Re-run `Kit/setup.ps1` and
confirm the template content is in the project. This is cosmetic
for the greybox stage, not a blocker.

**A Material Instance is missing** — `materials.get()` falls back
to the generated material and warns. Find the key in
`UR.missing_material_instances()` and create it (§4). Do not
uncomment its override line before the instance exists.

**The build is slow** — bake lighting per map, not all maps at
once; the hub is the heaviest map (1128 actors, budget 1250).

## 9. First real screenshot

Once slice 1 plays in PIE, take screenshots (gala unveiling,
robbery, funeral, lab, Trial 1 street) and save them under
`Docs/screenshots/` with the stage and QA case in the filename.
Those replace the AI concept mockups in `Docs/mockups/` and
`Docs/concept-art/` — the mockups are inspiration, not the game,
and the GTA/RDR-style HUD and real brands in them must never ship
(original HUD in `hud.py`, fictional brands only: Lakemont Ledger,
Lucky Star Deli).

Send back: which slices pass, which QA cases failed and why, the
first screenshots, and the `UR.report()` output. That is the
handoff that lets the next builder (Grok, Claude MCP, or a human)
start from a running game instead of a plan.
