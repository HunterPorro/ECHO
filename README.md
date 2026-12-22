# ECHO
Story-first action game (Unreal Engine 5.8.4), adapted from the Dr. Rivers screenplay. Set in Lakemont.

- `ECHO.uproject`, `Config/`, `Content/` - the Unreal project. Open the .uproject in UE 5.8.
- `Content/Python/echo_kit/` - Python build scripts that generate the levels, materials and sequences.
- `Kit/` - setup.ps1, tools (mock_run, camera_clearance) and kit README. Run `Kit\setup.ps1` to rebuild levels or render.
- `Docs/` - design doc, Trial 1 plan and Chapter 1 plan.

Levels: L_Prologue_Gala, Ripple_Demo, L_Trial1_Riverside2008, L_Ch1_LakeHouse, L_Ch2_Funeral and L_Ch2_Garage. All but the ripple demo are playable (press Play), and the story chains: the Prologue as Rivers opens Chapter 1 as Isabella, which ends with Rivers coming home and opens Chapter 2, the funeral and then the garage board (`-Stages ch2`). Top-down maps of every level are in `Docs/maps/`. After each build, `Saved\ECHO_doctor.txt` lists what the machine and project still need.
Build Chapter 1 "The Ride Home" with `Kit\setup.ps1 -SkipTemplate -Stages ch1`, then `-SkipBuild -Open -Target Ch1`. Play opens on the limo ride home along Lakeshore Drive; `-Render -Target Ch1Ride` renders it.
Movement uses the stock Third Person template: `Content/ThirdPerson/Blueprints/BP_ThirdPersonCharacter` with Enhanced Input in `Content/Input`. No C++ module yet.

## Real-world assets and hyper-real renders

- `Kit\setup.ps1 -SkipTemplate -FetchAssets -Stages real` swaps every level's greybox materials, clutter props and sky light for **photoscanned CC0 assets** (Poly Haven, ambientCG) and adds CC0 ambience (Freesound, optional key). The timeline ripple still burns through the scanned surfaces. See `Kit/README.md`.
- `-Render -Preset PathTraced` renders the cinematics with Unreal's hardware path tracer.
- MetaHumans named Rivers, Isabella, Tyler, John... and any car dropped into `Content/ECHO/Imported/EchoCar` are picked up automatically (`Kit/ASSETS.md`).
- Offline checks (no Unreal needed): `python Kit/tools/mock_run.py all ripple trial1 ch1 ch2`, `python Kit/tools/route_check_ch1.py` and `python -m unittest discover -s Kit/tests`.

