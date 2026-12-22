# ECHO: Unreal Engine project kit (Prologue, "The Unveiling")

This kit builds the ECHO project and the opening gala level automatically, with no clicking in the editor. The target machine is Hunter's laptop: Windows 11, Ryzen AI 9 365, **Radeon 880M** integrated graphics, 32 GB RAM.

## What you get

Once `setup.ps1` finishes:

| | |
|---|---|
| **Project** | `C:\UnrealProjects\ECHO\ECHO.uproject` (Blueprint-only). Uses Lumen GI and reflections, Virtual Shadow Maps, DX12/SM6, and fully dynamic lighting. |
| **Level** | `/Game/ECHO/Maps/L_Prologue_Gala`:<br>• **Outside:** a wet blue-hour plaza with a red carpet, sodium street lamps and a skyline.<br>• **Facade:** a glass front with a walkable doorway.<br>• **Hall:** a black-marble hall with white-marble columns, walnut walls, ceiling coffers and 3 crystal chandeliers.<br>• **Stage:** a stage with an LED wall, a podium and the covered **Echo** on a turntable.<br>• **Atmosphere:** volumetric fog with spotlight beams and a cinematic post-process grade.<br>• **People:** about 60 black-tie mannequins plus a press pit, and **Dr. Rivers**, **Isabella** and the assistant as placeholders.<br>• **Flashes:** camera flashes in the crowd.<br>• **Play:** a PlayerStart on the red carpet. Press Play and you walk in as the Third Person character. |
| **Cinematic** | `/Game/ECHO/Cinematics/LS_Prologue_Unveiling`. 32 s at 24 fps, in 4 shots with CineCameras and depth of field:<br>1. **Oner:** exterior, through the glass, over the crowd, to the podium.<br>2. **Speech:** an 85mm MCU on Rivers.<br>3. **Point:** a pan to the car as the follow spot swings over.<br>4. **Reveal:** a low hero shot as the cover lifts away, the car spots ramp up and the turntable turns. |
| **Render presets** | `MRQ_Gala_1080p_Draft` (fast) and `MRQ_Gala_1080p_Final` (8 temporal samples). Output is 1080p PNGs, plus an MP4 if ffmpeg is installed. |

## Requirements

1. Install the **Epic Games Launcher**, sign in, and use **Unreal Engine > Library > +** to install **5.5 or newer**. 5.6+ is recommended because the MetaHuman Creator now lives inside the engine (see ASSETS.md). Leave the default "Templates and Feature Packs" option checked, since the kit copies the Third Person template from it.
2. Install the latest **AMD Adrenalin driver** for the Radeon 880M.
3. Optional: run `winget install Gyan.FFmpeg` to get MP4s from renders.

## Run it

Clone the repo (or copy it) to the laptop, then in PowerShell from the repo's `Kit` folder:

```powershell
cd C:\ECHO\Kit                                                              # wherever you cloned HunterPorro/ECHO
powershell -ExecutionPolicy Bypass -File .\setup.ps1                       # create + build (first run: 30-90 min of shader compiling)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -FetchAssets -Stages real   # real-world scans (see below)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipBuild -Render    # render the Draft cinematic (1080p PNG [+ MP4])
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipBuild -Render -Preset Final        # final quality (slow on the iGPU)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipBuild -Render -Preset PathTraced   # path-traced, hyper-real (slowest)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipBuild -Open      # open the editor on the gala
```

After every build, setup.ps1 prints a **doctor** report (also `Saved\ECHO_doctor.txt`): what this machine and
project still need, failures first, each with its fix. It checks the engine version, the plugins and every engine
call the chapter directors use, the Third Person template, which levels are built, the scans and sounds, the
MetaHumans, ray tracing and free disk. Run it on its own with `setup.ps1 -Doctor`. If the first build stops
short, send that report and `Saved\Logs\ECHO_build.log`.

The repo root *is* the Unreal project (`ECHO.uproject`). setup.ps1 copies just `ECHO.uproject`, `Config` and
`Content` to `-ProjectDir` (default `C:\UnrealProjects\ECHO`); pass `-ProjectDir` = the repo root to build in place.

| Flag | Meaning |
|---|---|
| `-ProjectDir` | Where to create the project. The default `C:\UnrealProjects\ECHO` has no spaces on purpose. |
| `-EngineDir` | Force an engine, e.g. `"C:\Program Files\Epic Games\UE_5.6"`. |
| `-Stages` | `all` (default), or a comma list of `perf`, `materials`, `level`, `sequence` and `render`. |
| `-Render` / `-Preset Draft\|Final` | Renders through the documented MRQ command line (`-game -LevelSequence -MoviePipelineConfig`). |
| `-RenderInEditor` | Renders with the in-editor PIE executor instead. |
| `-NullRHI` | Builds without the GPU (faster and fully headless). Rendering still needs the GPU. |
| `-Force` | Recopies the kit over an existing project. Content assets are kept. |
| `-SkipTemplate`, `-SkipEditorScalability` | Skip those steps. |
| `-TimeoutMinutes` | Default 240. |
| `-FetchAssets` | Download the CC0 scans (surfaces, props, HDRI skies, ambience) into `<ProjectDir>\RawAssets` first. With no `-Stages`, it then runs `real` (or `all,real` on a fresh project). |
| `-AssetResolution 1k\|2k\|4k` | Texture size for `-FetchAssets` (default 2k; hero surfaces like the gala marble and Riverside brick get 4k). |
| `-Preset PathTraced` | Path-traced Movie Render Queue preset (hardware ray tracing, 128 samples per pixel + denoiser). |

These are what the headless step actually runs:

```text
UnrealEditor-Cmd.exe "C:\UnrealProjects\ECHO\ECHO.uproject" -ExecutePythonScript="C:/UnrealProjects/ECHO/Content/Python/echo_build_all.py" -unattended -nosplash -nopause -stdout -FullStdOutLogOutput -NoSound
UnrealEditor.exe "...\ECHO.uproject" /Game/ECHO/Maps/L_Prologue_Gala -game -LevelSequence="/Game/ECHO/Cinematics/LS_Prologue_Unveiling.LS_Prologue_Unveiling" -MoviePipelineConfig="/Game/ECHO/Cinematics/MRQ_Gala_1080p_Draft.MRQ_Gala_1080p_Draft" -windowed -resx=1280 -resy=720 -log -unattended -nosplash -NoTextureStreaming
```

You can also rebuild from inside a running editor. Open the Output Log, switch it to **Python**, and type `import os; os.environ["ECHO_QUIT"]="0"`, then use **Tools > Execute Python Script > Content/Python/echo_build_all.py**. Re-runs are idempotent: every generated actor is tagged `ECHO_GEN` and deleted first, and the materials and sequences are rebuilt in place.

## Outputs and logs

- **Frames:** `C:\UnrealProjects\ECHO\Saved\MovieRenders\Prologue_Unveiling\LS_Prologue_Unveiling.0000.png …`, plus `ECHO_Prologue_Unveiling_<Preset>.mp4`.
- **Build log:** `Saved\Logs\ECHO_build.log` covers every step, each one wrapped in try/except, and failures don't stop later steps. The full editor log is `Saved\Logs\ECHO.log`.
- **Status:** `Saved\ECHO_build_status.txt` is `OK` or `PARTIAL`, followed by the failed steps. setup.ps1 prints it.

## Tuning without code

All numbers live in `Content/Python/echo_kit/settings.py`: light levels in candelas, exposure clamps, fog density, crowd size, shot timings, render cvars and the iGPU scalability.

- **If the editor crawls:** set `GUESTS_PER_TABLE = 2`, or `CROWD_ENABLED = False`.
- **To get MetaHumans, real materials or a real car in:** see **ASSETS.md**.

## Files

```text
ECHO/                         (repo root = the Unreal project)
  ECHO.uproject               plugins: PythonScriptPlugin, EditorScriptingUtilities, SequencerScripting,
                              MovieRenderPipeline, Niagara, ChaosVehiclesPlugin, EnhancedInput, ModelingToolsEditorMode
  Config/DefaultEngine.ini    Lumen, VSM, DX12 SM6, HW ray tracing (path tracer only), iGPU editor tuning
  Content/Python/echo_build_all.py   entry point for -ExecutePythonScript
  Content/Python/echo_kit/    settings, util, materials, gala, sequence, render, main
                              + ripple_materials, riverside, ripple            (Timeline Ripple tech demo)
                              + trial1_*                                      (Trial 1 vertical slice)
                              + chapter1, ch1_*                               (Chapter 1, the lake house)
                              + ch2_funeral, ch2f_*, ch2_garage, ch2_*        (Chapter 2: the funeral, the garage board)
                              + doctor                                        (first-run checks, after every build)
                              + real_assets                                   (scanned assets: the AAA pass)
                              + prologue_beats, prologue_runtime              (the gala, playable)
  Docs/                       design doc, Trial 1 plan
  Kit/
    README.md                 this file
    ASSETS.md                 what is automatic, and the upgrades that need your Epic/Fab account
    setup.ps1                 engine discovery, project + template copy, scalability, asset fetch, build, render
    assets/catalog.json       which scan goes on which material / placeholder (edit freely)
    tools/fetch_assets.py     downloads the CC0 scans (Poly Haven, ambientCG, Freesound) + lock + credits
    tools/mock_run.py         offline smoke test of the Python against a fake `unreal` module
    tools/camera_clearance*.py  offline checks that cameras and the walk never pass through geometry
    tools/route_check_ch1.py  the same for Chapter 1, plus the robbers' patrols and the hiding places
    tools/level_maps.py       top-down maps of every level -> Docs/maps/ (needs Pillow)
    tests/                    python -m unittest discover -s Kit/tests   (fetcher, real assets, Prologue + chapter 1 playthroughs)
```

## Play the Prologue (the gala, as Rivers)

The gala is also the game's opening chapter. Open `L_Prologue_Gala` (`setup.ps1 -SkipBuild -Open`) and
press **Play**. The director in `echo_kit/prologue_runtime.py` runs it; the beats and every line are data in
`prologue_beats.py`. No build step is needed beyond the usual gala build.

1. **Red carpet:** stop on the photographers' mark.
2. **Walk and talk:** your assistant walks you in. She waits whenever you fall behind.
3. **Isabella:** front of the hall, stage left. One choice (press **1** or **2**). She insists you stay either way.
4. **The speech:** step up to the lectern. Three timed choices (**1** or **2**) move the crowd.
5. **The reveal:** the unveiling cinematic from the reveal shot, the orders counter, and Isabella slipping
   out to the limo. Then Chapter 1 opens (`L_Ch1_LakeHouse`), if you've built it, starting with her ride home.

If a choice isn't answered (or the editor can't read the keys), the default is taken after 9 seconds.
From the Python console: `import echo_kit.prologue_runtime as D; D.status(); D.pick(1); D.skip()`.
You play the template character in Rivers' suit; a MetaHuman named **Rivers** (ASSETS.md) replaces the cast
Rivers you see in the reveal. `P_DIRECTOR_AUTOSTART`, `P_OPEN_CH1` and `P_RIVERS_SUIT` in settings.py turn
the pieces off. The assistant has no name yet (an open question in the design doc), so the lines call her that.

## Timeline Ripple tech demo (Riverside, Lakemont)

A second, separate map: `/Game/ECHO/Maps/L_Riverside_Ripple` with `/Game/ECHO/Cinematics/LS_Ripple_Demo`
(20 s, 24 fps, 480 frames) and `LS_Ripple_Live` (the same world tracks with no cameras, for PIE). The
default `setup.ps1` run (`-Stages all`) never touches it, and the gala works exactly as before.

```powershell
# build (materials + level + sequences + MRQ presets), skipping the template copy you already did
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -Stages ripple
# render the Draft (1080p PNG -> Saved\MovieRenders\Ripple_Demo\, plus an MP4 if ffmpeg is on PATH)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Render -Preset Draft -Target Ripple
# Final quality (8 temporal samples; much slower)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Render -Preset Final -Target Ripple
# rebuild only the level + sequence after tweaking settings.py, then open the map
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -Stages "ripple_level,ripple_sequence" -Open
```

Stages: `ripple` = `ripple_materials,ripple_level,ripple_sequence,ripple_render`. `-Target` defaults to
Gala, and it is inferred as Ripple when `-Stages` mentions ripple. All the tunables are the `RIPPLE_*` /
`A_*` / `B_*` keys at the bottom of `settings.py`: wave speed, edge width, density, light levels and
the per-state sun and fog.

**How the ripple works.**
- `MPC_Ripple` holds Center, Radius, Enable and the edge look.
- Every Riverside surface uses `M_ECHO_RippleSurface` or `M_ECHO_RippleEmissive`. These are masked
  by a world-space sphere: State A parts (Side −1) are visible outside it, State B parts (Side +1)
  inside it.
- The edge chars to black, burns as an ember band, and tears along a noise field. The noise comes
  from `materials.noise3`, which falls back to a math field on 5.8.4.
- Sequencer keys `Radius` with R(f) = 3000·((f−168)/50)^3.6: slow when it is born at the bodega door,
  then exponential, so it overtakes the camera at about frame 212 and swallows the sky by frame ~370.
- Per-group transform keys clean up what a mask can't hide (text, B props before the wave). If the
  MPC track can't be built, the kit sets `Enable=0` and every prop tears or pops on the frame the
  front crosses it instead (log: `mode=swap`).
- Lights strike on or die by intensity keys. Sun angle, sun intensity and temperature, sky light,
  fog density and extinction, and the PPV blend weights cross over while the wave is on the lens.
  A third PPV adds the "hit" (chromatic split, flash, vignette).

**Shots.**
1. **S1 (0–150):** crane down the dead block onto the boarded door (24→30 mm, f/4).
2. **S2 (150–350):** the camera waits low on Delancey facing the door (40→32 mm, f/2). The wave is
   born there, the street tears from grey to gold toward us, and it passes through the lens with a
   handheld jolt. Then the camera cranes up and back to watch the sky tear while the first train
   rolls in on the El.
3. **S3 (350–480):** a slow push past Josh's shoulder to his father behind the counter (45→60 mm, f/2).

All three use a 2.39:1 filmback for the anamorphic feel.

### Art direction (environment / lighting)

- **One corner, two lives.** The story is told by what *changes*, so everything shared is base: the
  street, the row houses, the El, the skyline, Josh. It is dense, layered and instanced. That includes
  cornices with dentils, stone lintels, stoops with iron rails, NYC fire escapes with stairs and drop
  ladders, Chicago water towers, AC units, catenary wires (and the sneakers on a wire), cobra-head
  lamps, newspaper boxes (*Lakemont Ledger*, *The Daily Circuit*), hydrants, curb granite, sidewalk
  joints, zebra crossings, manholes with steam, and 38 mirror-black puddles that catch the neon.
- **State A, Vacant: grief as a palette.**
  - High, weak, 8200 K sun behind overcast, heavy volumetric haze, lifted cyan blacks, 0.72 saturation
    and heavy grain.
  - The only practical is one fluorescent tube buzzing under the El.
  - Rolled-down shutters, tags (*NO HOPE ON CUTLER*), the faded "LUCKY ST R DELI" sign, a memorial of
    dead candles at the door, a car on cinder blocks, and trash.
- **Exposure is locked per state.** EV 5.8 for Vacant and EV 6.4 for Busy (histogram min = max).
  Sky domes are graded three-band gradients (horizon, mid band, zenith) with a cloud field: blue-grey
  overcast in A, amber to magenta to indigo twilight in B. Height fog cuts off at 1 km so the domes
  read as sky rather than a wall of fog. Downtown's windows switch on as the wave reaches them.
- **The rewrite line.** A thin, shimmering blue-white rim sits exactly on the wave radius in every
  ripple material, with its width growing with distance so the ring reads across the sky. Behind it
  is the charring ember band, and the wavefront bubble is a translucent refracting Fresnel rim.
  Paper scraps (5–20 cm, burnt-edged) and 1–3 cm orange embers ride the front as motion streaks.
  None is spawned within 4.5 m of the lens.
- **State B, Busy: the corner if Dad lived.**
  - A low, raking 3300 K golden-hour sun from down Cutler that throws the El's tie-comb shadow across
    the street, with thinner fog so the light shafts read.
  - Teal shadows and warm highlights, neon bloom and a touch of flare.
  - Sodium lamps, the LUCKY STAR DELI lightbox sign, OPEN and 24 HRS neon, a striped awning, produce stands, flower
    buckets, string lights over Cutler, neighbour neon (LAUNDROMAT, PIZZA, NAILS), a cab where the
    wreck was, ~22 people, and a train overhead.
  - "Nothing changed... except": the Cortaz house across Cutler is a burned lot behind chain-link.
- **Budget for the Radeon 880M.**
  - Only the sun casts shadows. ~16 non-shadow local lights are faded in by Sequencer.
  - Base dressing is ~7.8k instances in ~60 ISM draw calls.
  - State props are ~57 movable groups. FX are 86 small keyed meshes (Niagara stand-ins).
  - Lumen runs in software RT with VSM, and fog runs at the iGPU grid size in Draft.
- **Future path.** Data Layers (World Partition) per state for gameplay, Niagara shreds instead of
  keyed meshes, and Megascans brick and asphalt (ASSETS.md) on the same masters.

## Trial 1 vertical slice (Riverside, January 22, 2008)

A third map, separate from the others: `/Game/ECHO/Maps/L_Trial1_Riverside2008`. It is chapter 6's first
history edit, built as a playable, art-directed blockout on the ripple demo's corner two years earlier.
The Lucky Star is open, and the Cortaz building at the SE corner is lived in. Neither `-Stages all` nor
the ripple stages touch it. The beat chart, mechanics and stubs are in `../trial1-plan.md`.

```powershell
# build (MIT1_* materials + level + both sequences + MRQ presets)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -Stages trial1
# render the establishing flythrough (Draft, 1080p PNG -> Saved\MovieRenders\Trial1_Flythrough\ + MP4)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Render -Preset Draft -Target Trial1
# open the map and press Play: the director (Content/Python/init_unreal.py) runs the beats
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Open -Target Trial1
```

- **Stages.** `trial1` expands to `trial1_materials,trial1_level,trial1_sequence,trial1_render`. If the
  gala and ripple masters are missing, it builds them first.
- **Modules.**
  - `trial1_beats.py` holds the beats B01–B11, triggers, marks, the route and the climb stack, as pure data.
  - `trial1_materials.py` makes the `MIT1_*` / `MIRT1_*` instances.
  - `trial1.py` is the level.
  - `trial1_sequence.py` builds `LS_Trial1_Flythrough` and `LS_Trial1_Shift`.
  - `trial1_runtime.py` is the Play-In-Editor director. It has no Blueprints.
- **Gameplay hooks.**
  - Every beat is a `TriggerBox` tagged `T1.Trigger`, `T1.Id.<id>`, `T1.Kind.<hold|objective|lore|collectible|blend|watch|noise|hide|shift>`
    and `T1.Beat.<Bxx>`.
  - Checkpoints, marks, cover and climb spots are `TargetPoint`s tagged `T1.Checkpoint.*`, `T1.Mark.*`, `T1.Cover.*` and `T1.Climb.*`.
  - Each beat also has a `Note` actor describing it.
  - In PIE, the director handles hold-to-complete, forced walk in the blend-in zones, suspicion, noise and alert, hiding, checkpoints, companion marks, the lockpicked door and John's candle.
  - It then plays `LSA_Trial1_Shift`.
  - From the Python console: `import echo_kit.trial1_runtime as D; D.status(); D.skip(); D.force_shift()`.
- **The shift.** It reuses the ripple A/B approach.
  - State A ("Before": glass, curtains, plants, the couch and bed, TV, lamps, candle) is saved visible.
  - State B ("Burning": window fires, room fires, smoke, charred furniture, plus a blast group of glass, the door and debris) is saved parked under the world.
  - `LS_Trial1_Shift` keys `MPC_Ripple` from the stove with `Center` (Radius 0→350→1400→3200, RimStrength 0). A tears and B burns in pixel by pixel. At f132 the explosion fires: glass out, debris in, the blast light and the blast PPV.
  - The headache PPV runs from f0 to f60. If the ripple masters are missing, it falls back to transform swaps (log: `mode=swap`).
- **Offline checks.**
  - `python3 tools/mock_run.py trial1` builds everything against a fake `unreal`.
  - `python3 tools/camera_clearance.py trial1` runs:
    - the cameras and the walking trio against every primitive;
    - a 34 cm / 45 cm-step capsule walk along the critical path;
    - the climb hops.

## Chapter 1 "The Ride Home" (the lake house, playable)

A fourth map: `/Game/ECHO/Maps/L_Ch1_LakeHouse`. It's the design doc's chapter 1 (Isabella, the
break-in, a scripted loss) as a playable, art-directed blockout: a glass-walled modern house on
Lakeshore Heights in a thunderstorm, the limo on the drive, the Lakemont skyline across the water.
`-Stages all` doesn't touch it.

```powershell
# build (MIC1_* materials + level + LS_Ch1_Arrival + LS_Ch1_Ride + MRQ presets; scans too if you've fetched them)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -Stages ch1
# render the arrival cinematic (drive -> lake -> foyer, 17 s with lightning keyed in)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Render -Preset Draft -Target Ch1
# render the ride home (the limo along Lakeshore Drive, 36 s; -Preset PathTraced for the hero version)
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Render -Preset Draft -Target Ch1Ride
# open the map and press Play: the director runs the beats
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Open -Target Ch1
```

- **Beats** (`ch1_beats.py`, pure data):
  0. **C00 The Ride Home:** `LS_Ch1_Ride` plays before you take control. The limo comes along Lakeshore Drive by the seawall, the city lit across the lake, past the neighbours' houses, turns in and stops at the door. Subtitles carry the driver and a text from Rivers. Then control is yours at the limo door. `D.skip()` ends it early; `CH1_PLAY_RIDE = False` (or `ECHO_CH1_SKIP_RIDE=1`) starts at the door.
  1. **C01 Home:** out of the limo, up the steps, inside.
  2. **C02 Medicine:** take her pills in the kitchen (hold).
  3. **C03 Glass:** the patio glass shatters on a lightning strike, two robbers come in with torches. Hide.
  4. **C04 Don't Breathe:** stay hidden while they search the kitchen around you.
  5. **C05 Along the Wall:** reach the front door, out of their light.
  6. **C06 The Heel:** Robber 2 grabs her out of the coat closet. Hold to fight back.
  7. **C07 She Saw Us:** run. The loss is scripted: fade, one shot, the chapter card.
  8. **C08 Eleven O'Clock:** Chapter 2 opens in the same house. The fade lifts on Rivers at the limo door, the front door open, her shoe beside it. Walking into the foyer fades to black for good; the lines never show her. It ends on the "CHAPTER 2 - RAIN" card and opens the garage (below) if it's built. `CH1_PLAY_HOMECOMING = False` stops at the Chapter 1 card.
- **Stealth rules** (`ch1_runtime.py`, tuned in settings.py `CH1_*`):
  - A robber sees you inside his torch cone and range, in his own room or one open to it.
  - Hiding places: the pantry, behind the island, behind the sofa, the coat closet. Keep still inside one.
  - Being seen fills suspicion (faster up close) and raises a danger grade. At 100% you restart at the beat's checkpoint.
  - The storm: lightning every few seconds lights the whole house (they can see you better), thunder follows, the fire flickers.
- **Hooks.** Triggers are tagged `C1.Trigger`, `C1.Id.<id>`, `C1.Kind.<kind>`, `C1.Beat.<Cxx>`; the torches, patio glass, shards, lightning and grade volumes have their own `C1.*` tags. From the Python console: `import echo_kit.ch1_runtime as D; D.status(); D.skip()`.
- **Cast.** Isabella is the Third Person template's Quinn in the red gown until a MetaHuman named **Isabella** exists. The robbers become MetaHumans named **Robber1** and **Robber2** (ASSETS.md).
- **Sound.** With a Freesound key, the fetch adds rain on the windows and the lawn, and the thunder, glass, hit and shot cues. Without one, it's silent.
- **Offline checks.** `python3 tools/mock_run.py ch1` and `python3 tools/route_check_ch1.py`. The second walks a capsule along the critical path (drive, steps, kitchen, pantry, foyer), walks every robber patrol against the walls and furniture, checks each hiding place has room for her and that no camera sits inside the house. It also drives the
  ride: all four wheels stay on asphalt, the limo misses the house, steps and bollards and parks where the level
  builds it, the back-seat camera stays in the car and no other ride camera sits inside the roadside dressing.

## Chapter 2 "Rain" (the funeral, then the garage board)

Chapter 2 is two maps, built together by `-Stages ch2`. Chapter 1's homecoming opens the first.

**The funeral** (`/Game/ECHO/Maps/L_Ch2_Funeral`): Lakeshore Cemetery in the rain, the gravel path between old
headstones, the grave under a black canopy, mourners under umbrellas, the lake beyond. You're Rivers.
1. **The rain:** walk from the gate to the grave.
2. **The eulogy:** at the lectern, three choices (**1** or **2**). It breaks on the script's line,
   "I let some stupid car unveiling kill my wife," either way.
3. **The friend:** someone waits under the oak by the path. One choice, then "Three weeks later." and the garage opens.
The friend is unnamed in the script, so the lines call them "Friend"; their lines and the eulogy choices are new
(`ch2f_beats.py`). `-Open -Target Ch2` opens the funeral, `-Open -Target Ch2Garage` goes straight to the board.

**The garage** (`/Game/ECHO/Maps/L_Ch2_Garage`): Rivers' garage three weeks later, rain on the roll-up door,
his car under a work light, the TV on the workbench and the investigation board on the east wall: three CCTV
stills, the van, the crown tattoo and a map of Riverside, as cards you can read.

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -Stages ch2
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -SkipBuild -Open -Target Ch2Garage   # then Play
```

1. **The board:** walk up to it.
2. **Links:** three questions, each answered with the card that fits (press **1**, **2** or **3**). A wrong card
   "doesn't fit" and the question stays. Each right answer pins a red string between two cards.
3. **The news:** the TV comes on and the CCTV airs, then his algorithm runs the clues and finds one address in
   Riverside. The chapter ends.

Everything on the board is new for play (the script has the board, the CCTV on the news and the algorithm);
the clues are data in `ch2_beats.py`, so they're easy to rewrite. From the console: `import echo_kit.ch2_runtime as D; D.pick(1); D.skip()`.
The level reuses the chapter 1 materials, so the scan pass upgrades it too.

## Level maps (top-down, without Unreal)

`python Kit/tools/level_maps.py` draws every level from above into `Docs/maps/`, from the same Python that builds
them: walls, floors, furniture and props coloured by material, with the gameplay on top (the critical path, the
robbers' patrols, hiding places, triggers, the assistant's walk, the limo's route, the board). It needs Pillow
(`pip install pillow`). The GitHub checks attach a fresh set to every push. These are layouts, not renders: use
them to review a level before a long editor build. The first set caught Lakeshore Drive running over no ground.

## Real-world assets: the AAA pass

Every surface in the three levels started as a procedural material on engine cubes. The `real` stage replaces
them with **photoscanned, CC0-licensed** assets, so there is nothing to buy and nothing to credit-check:

| Kind | Source | What it becomes |
|---|---|---|
| Surfaces | [Poly Haven](https://polyhaven.com) textures, [ambientCG](https://ambientcg.com) as fallback | Scanned colour, normal, roughness and AO on every wall, street, floor and prop material listed in `assets/catalog.json` (marble, walnut, brick, asphalt, concrete, plaster, rusted steel, fabric, wood ...) |
| Props | Poly Haven scanned models | Single-primitive placeholders (crates, cardboard boxes, fruit on the bodega stand, bottles, plants, pallets, cinder blocks, trash bags) swapped for the scanned mesh, fitted to the placeholder's size and position, Nanite on |
| Skies | Poly Haven HDRIs | The gala and Trial 1 sky lights lit by a real night-city HDRI (reflections and ambient) |
| Sound | [Freesound](https://freesound.org), CC0 only | Looping beds: rain on the gala plaza, the gala crowd, Riverside street, the El, Trial 1 night city and the bodega's fluorescent hum. Plus Trial 1 one-shots the director plays at its beats (lock, creaks, Tyler's shot, gas, ringing, explosion). Needs a free Freesound API key in `FREESOUND_API_KEY`; skipped without it |

```powershell
$env:FREESOUND_API_KEY = "<your key>"     # optional, for the ambience
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -SkipTemplate -FetchAssets -Stages real
```

- **How it fits the look.** `M_ECHO_Scan` projects the scans in world space (triplanar), so the scaled blockout
  cubes never stretch a texture. Each `MX_*` instance copies the art-directed values of the `MI_*` it replaces
  (metallic, specular, emissive, roughness) and, where `tint_from_source` is set, keeps the original colour
  and takes only the scan's detail. Riverside and Trial 1 use `M_ECHO_ScanRipple`, which carries the ripple
  mask, char, ember and rim, so **the timeline shift still burns through real brick and asphalt**.
- **Nothing destructive.** The procedural `MI_*` assets stay. Delete `/Game/ECHO/Real` and rebuild a level to
  go back to greybox. Rebuilding any level re-applies the scans automatically (`REAL_ASSETS_AUTO`).
- **Tuning.** Edit `assets/catalog.json` (keywords, `pin` an exact Poly Haven id, `tile_cm`, `roughness_scale`,
  `wetness`, `tint_from_source`) and re-run `-FetchAssets -Stages real`. `python tools/fetch_assets.py --dry-run
  --project <ProjectDir>` shows what each slot would pick without downloading. Set `REAL_REIMPORT = True` in
  `settings.py` after re-fetching to replace assets already in the project.
- **Credits.** The fetcher writes `RawAssets/CREDITS.md` (asset, author, link, licence). Everything is CC0, so
  credit is a courtesy, but ship that file with anything public.
- **What stays yours (needs your Epic / Fab account):** MetaHumans for the cast, a real car for the Echo, and
  optional Megascans upgrades. See ASSETS.md: the kit now picks MetaHumans and a dropped-in car up automatically.

## The cast and the Echo

`-FetchAssets` also downloads ten rigged, clothed humans and their idle clips from
[Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox) (**MIT**, about 850 MB, pinned to one commit;
the licence is saved beside them in `RawAssets/people/`, ship it with anything public). `people.json` says who wears
which avatar. The `people` stage (part of `real`) imports them, and every level built afterwards casts them in place
of the mannequins. Not covered yet: the player pawn and Chapter 1's walking robbers are still mannequins, and a
MetaHuman with a matching name still wins.

The Echo is Epic's concept car, copied from your engine install by `setup.ps1` (not stored in this repo), until you
drop your own into `Content/ECHO/Imported/EchoCar/`.

## Path-traced cinematics

`MRQ_Gala_1080p_PathTraced`, `MRQ_Ripple_1080p_PathTraced` and `MRQ_Trial1_1080p_PathTraced` render with
Unreal's hardware path tracer: 8 temporal x 16 spatial = 128 samples per pixel, 8 bounces, emissive lighting
and the denoiser. That is the physically based, offline-quality frame. `DefaultEngine.ini` now enables
`r.RayTracing` and `r.PathTracing` for it (the Radeon 880M supports DXR); Lumen stays on software tracing,
so the editor and game cost the same apart from a longer first shader compile. Expect **minutes per frame**
on the iGPU: render a still or a short range first (Sequencer playback range) before a whole shot.

## Known limits (honest)

- **Look:** without `-FetchAssets` this is a **look-dev greybox**: lighting, fog, grade, DOF and camera carry the frame. The `real` stage puts scanned surfaces, props, skies and sound in. The *shapes* of buildings, furniture and the car are still blockout geometry, and the people are mannequins until you add MetaHumans (ASSETS.md).
- **Real assets were built blind.** The Unreal side of the `real` stage was written and smoke-tested offline (the fake-`unreal` tests), never inside the editor. First run: read `Saved\Logs\ECHO_build.log` for `scan master` or `real assets` warnings. If a master fails to compile, the levels simply keep their procedural materials.
- **Speed:** the Radeon 880M gives an editor viewport of roughly 15–30 fps at "High / 75%" in this level. Draft renders take minutes per second of film, and Final renders take a lot longer. Close other apps and plug in the charger.
- **Ripple in the editor:** without the sequence playing, the MPC defaults (Radius 0, Enable 1) show
  only State A surfaces, but State B *text* and lights stay at their saved transforms and intensities
  (B lights are saved at 0). Scrub `LS_Ripple_Demo` in Sequencer to see the real states.
- **Trial 1:** the director runs in Play-In-Editor only (editor Python). A packaged build needs these
  hooks ported to a Blueprint or C++ GameMode. The tags and trial1_beats.py data are designed for that.
  Tyler's shot and John's gas and candle are text stubs (see trial1-plan.md).
- **Chapter 1:** the same: a Play-In-Editor director. The ride is a cinematic with subtitles, not yet a
  passenger seat you can look around from. The robbers walk on fixed patrols (no AI navigation),
  the grab and the shot are staged with text, a fade and sound, not animation. Isabella and the robbers
  need MetaHumans and a few Mixamo or Fab animations to look like the game.
- **Rivers' gestures:** he doesn't point or talk yet. Add the Mixamo clips described in ASSETS.md §5.

## Furniture, plants and the limo

`setup.ps1 -FetchAssets` also downloads scanned furniture and plants (Poly Haven, CC0; list in `Kit/assets/dressing.json`).
For the limo, download any car you are licensed to use as `.glb` and put it in `<project>/RawAssets/drops/limo/`,
then rebuild with `-Stages ch1,real`. It is sized automatically; add an empty `flip.txt` there if it drives backwards.
Credit the author if the licence asks for it. Without one, Epic's concept car stands in.
