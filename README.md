# ECHO
Story-first action game (Unreal Engine 5.8.4), adapted from the Dr. Rivers screenplay. Set in Lakemont.

- `ECHO.uproject`, `Config/`, `Content/` - the Unreal project. Open the .uproject in UE 5.8.
- `Content/Python/echo_kit/` - Python build scripts that generate the levels, materials and sequences.
- `Kit/` - setup.ps1, tools (mock_run, camera_clearance) and kit README. Run `Kit\setup.ps1` to rebuild levels or render.
- `Docs/` - design doc, Trial 1 plan, intro plan (`Docs/intro-plan.md`), and concept art (`Docs/concept-art/` - Hunter's 6 mockup frames, visual direction for the whole game).

Levels: Prologue_Unveiling (gala), Ripple_Demo, L_Trial1_Riverside2008 (playable; press Play), plus the intro maps (greybox v0.1, build with `ECHO_STAGES=intro`): L_Intro_RiversHome, L_Intro_Funeral, L_Intro_KillersHouse, L_Intro_Lab. The intro director (`intro_runtime.py`, armed on editor start) walks chapters P, 1-5 and hands off to Trial 1. Trial 1 is a complete 12-beat sequence ending in B12 Aftermath (S0 → S1), and the hub map L_Hub_Lakemont (greybox v0.1, build with `ECHO_STAGES=hub`) runs the 9 side quests via the quest director (`quest_runtime.py`). Validate everything offline first: `python3 Content/Python/echo_kit/echo_validate.py`. See `Docs/game-systems.md` for how the game plays.
Movement uses the stock Third Person template: `Content/ThirdPerson/Blueprints/BP_ThirdPersonCharacter` with Enhanced Input in `Content/Input`. No C++ module yet.
