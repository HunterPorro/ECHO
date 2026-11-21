"""Packaging prep — what it takes to port the PIE directors to a
packaged game.

The directors today are EDITOR-ONLY: they run as Slate tick callbacks
in Play-In-Editor (josh_runtime.start() arms one with
unreal.register_slate_post_tick_callback), they read the pawn through
the editor subsystem, and they print to the Output Log. None of that
exists in a packaged build. This module is the port plan, as data, so
the laptop pass has a checklist instead of a blank page.

What ports, and how:
    - Every `*_runtime.py` director (intro / trial1 / quest / josh /
      trials / anchors) becomes ONE Blueprint actor, BP_ECHO_Director,
      spawned by the GameMode. Its Tick is the Slate callback, its
      trigger checks are the same data (the `*_beats.py` tables), and
      its console commands (D.choose / D.fire / D.climb / D.ram)
      become Enhanced Input actions + UMG buttons.
    - Every `*_beats.py` data table becomes a DataTable / DataAsset
      (one row per beat, one row per trigger). The Python stays the
      single source of truth until the tables are built — the port
      is a copy, not a rewrite, and the validator still runs on the
      Python side.
    - game_state.py (JSON in Saved/) becomes a USaveGame object
      (BP_ECHO_SaveGame) with the same fields — chapter, timeline
      state, completed beats, flags, choices, dialogue log, headache,
      FAR trust. SAVE_VERSION 2 carries over; a packaged save with
      an unknown version loads tolerantly, same as today.
    - timeline_runtime.py (the ripple) becomes a Blueprint function
      library on the Director: same begin_ripple plan, same
      state_diffs.apply_diff, driven by the ripple material instead
      of the editor-only group swap.
    - hud.py (torn-paper objectives, headache vignette, sparse map)
      becomes WBP_ECHO_HUD. The headache is STILL a vignette, never
      a bar — that rule survives the port.
    - dialogue.py becomes WBP_ECHO_Dialogue: clickable choices, the
      same timed auto-pick (10 s), the same recorded-only rule for
      J19.2 (no effect — design doc Q1, Hunter's call).
    - cinematics.py shot lists become Level Sequences built by the
      same data (already the case in the editor) — in a packaged
      build they play through a Level Sequence Player on the
      Director, not MRQ.
    - vehicles.py / combat.py / traversal.py / setpieces.py stay
      pure logic: they become Blueprint function libraries or
      components on the Director, with the same state machines
      (DriveSession, Firefight, TraversalRun, ConvoyChase).
    - editor_tools.py does NOT port: it is the build/checklist tool
      and stays editor-only. echo_validate.py does not port either —
      it keeps running offline on the Python side as the arbiter.

Nothing here claims any of it is done. Every step is "planned" or
"blocked" until the laptop pass does it and the validator + a packaged
smoke test say otherwise. The steps are ordered: freeze the data
contracts first, then the save, then the Director, then input/UI,
then the sequences, then the package.
"""

# Runtime modules that need a packaged equivalent. Data modules
# (*_beats.py, quests.py, timeline.py, visual_design.py) port as
# DataTables / DataAssets — see DATA_MODULES.
RUNTIME_MODULES = [
    "intro_runtime", "trial1_runtime", "quest_runtime", "josh_runtime",
    "trials_runtime", "anchors_runtime", "timeline_runtime", "game_state",
    "dialogue", "puzzles", "patrols", "lighting", "vehicles", "combat",
    "time_travel", "traversal", "setpieces", "hud", "cinematics",
    "collectibles", "state_diffs", "npc_ai", "ambient", "rescue_anchors",
]
DATA_MODULES = [
    "intro_beats", "trial1_beats", "quest_beats", "josh_beats",
    "trials_beats", "anchors_beats", "quests", "timeline", "visual_design",
]

# module -> {pie, packaged, notes, owner, status}
# owner: "cooper" (Python-side, can be done here) or "hunter" (needs
# the laptop / Unreal Editor). status: "planned" or "blocked".
PORT_TABLE = {
    "intro_runtime": {"pie": "Slate tick callback on the intro maps",
                      "packaged": "BP_ECHO_Director (chapter P, 1-5)",
                      "notes": "Same beat tables; gala + funeral + lab + home + killers house.",
                      "owner": "hunter", "status": "planned"},
    "trial1_runtime": {"pie": "Slate tick callback, Trial 1 slice",
                       "packaged": "BP_ECHO_Director (chapter 6)",
                       "notes": "Snap-back S0->S1 stays a Director event, not an editor shift.",
                       "owner": "hunter", "status": "planned"},
    "quest_runtime": {"pie": "Slate tick callback on L_Hub_Lakemont",
                      "packaged": "BP_ECHO_Director (hub quests)",
                      "notes": "Quest chains + FAR trust gate, same data.",
                      "owner": "hunter", "status": "planned"},
    "josh_runtime": {"pie": "Slate tick callback on the Josh maps",
                     "packaged": "BP_ECHO_Director (chapters 7-19 + E)",
                     "notes": "Biggest director: combat, stealth, spider, elevator, "
                              "vehicle, traversal, convoy, set pieces.",
                     "owner": "hunter", "status": "planned"},
    "trials_runtime": {"pie": "Slate tick callback on the trial maps",
                       "packaged": "BP_ECHO_Director (chapters 6b, 6c, T4-T7)",
                       "notes": "Same beat tables; save-child / building choices recorded.",
                       "owner": "hunter", "status": "planned"},
    "anchors_runtime": {"pie": "Slate tick callback on the anchor maps",
                        "packaged": "BP_ECHO_Director (anchors A2-A4)",
                        "notes": "Observation-only rule must survive the port: no ripple, "
                                 "no chapter set, no timeline move.",
                        "owner": "hunter", "status": "planned"},
    "timeline_runtime": {"pie": "Editor group swap + ripple material",
                         "packaged": "BP_ECHO_Director ripple functions",
                         "notes": "begin_ripple plan drives the ripple material in-game; "
                                  "state_diffs.apply_diff updates the save.",
                         "owner": "hunter", "status": "planned"},
    "game_state": {"pie": "JSON in Saved/ECHO_game_state.json",
                   "packaged": "BP_ECHO_SaveGame (USaveGame)",
                   "notes": "Same fields, SAVE_VERSION 2 carries over; unknown versions "
                            "load tolerantly, .bak fallback becomes a second save slot.",
                   "owner": "hunter", "status": "planned"},
    "dialogue": {"pie": "Output Log console picks (D.choose)",
                 "packaged": "WBP_ECHO_Dialogue (UMG)",
                 "notes": "Clickable choices, same timed auto-pick (10 s). J19.2 "
                          "stays recorded-only — no effect, design doc Q1.",
                 "owner": "hunter", "status": "planned"},
    "puzzles": {"pie": "Console sessions (D.link / D.place / D.pick)",
                "packaged": "WBP_ECHO_Puzzle (UMG) + Director state",
                "notes": "Board / formula / target puzzles, same data.",
                "owner": "hunter", "status": "planned"},
    "patrols": {"pie": "Pure step() applied to actors by the director",
                "packaged": "AI Controller + Behavior Tree (or Director-applied)",
                "notes": "Patrol/Follow/Escort routes are data; the packaged AI "
                         "can read the same waypoint lists.",
                "owner": "hunter", "status": "planned"},
    "lighting": {"pie": "Builder spawns lights, director retunes per beat",
                 "packaged": "Level lights + Director retune (same multipliers)",
                 "notes": "BEAT_LIGHTS multipliers are data; the retune is a "
                          "Director call on beat start.",
                 "owner": "hunter", "status": "planned"},
    "vehicles": {"pie": "DriveSession scaffold (walk fallback)",
                 "packaged": "BP_RiversCar / BP_Convoy (Chaos Vehicles)",
                 "notes": "BLOCKED on the vehicle assets — no BP_Convoy exists yet. "
                          "DriveSession is the timing/state logic, not the art.",
                 "owner": "hunter", "status": "blocked"},
    "combat": {"pie": "Pure Firefight / Detection / SpiderScan / ElevatorShootout",
               "packaged": "Director combat state + weapon Blueprint",
               "notes": "BLOCKED on the weapon Blueprint + firing animation. "
                        "Hit chances and wave timing are already data.",
               "owner": "hunter", "status": "blocked"},
    "time_travel": {"pie": "Console jump (D.jump) + field rig flag",
                    "packaged": "BP_ECHO_TimeTravel component + portal VFX",
                    "notes": "Anchors + fixed points are data; the rig is a "
                             "player component, not a console command.",
                    "owner": "hunter", "status": "planned"},
    "traversal": {"pie": "TraversalRun + checklist triggers (D.climb)",
                  "packaged": "Climb component + mantling Anim Montages",
                  "notes": "BLOCKED on climb/grab/balance animations + ledge "
                           "volumes on the greybox props.",
                  "owner": "hunter", "status": "blocked"},
    "setpieces": {"pie": "SetPiece event lists + ConvoyChase state machine",
                  "packaged": "Director set-piece events + Sequencer",
                  "notes": "Destruction needs Chaos geometry or the paper-tear "
                           "ripple material; cameras need CineCameraActors on the rails.",
                  "owner": "hunter", "status": "planned"},
    "hud": {"pie": "Console / log output (no widget)",
            "packaged": "WBP_ECHO_HUD (UMG)",
            "notes": "Torn-paper objectives, headache as a vignette (NEVER a bar), "
                     "sparse map redraw, fictional brands only.",
            "owner": "hunter", "status": "planned"},
    "cinematics": {"pie": "LevelSequence builders (editor) + MRQ Draft",
                   "packaged": "Level Sequence Player on the Director",
                   "notes": "Same shot lists; MRQ is editor-only and does not ship. "
                            "LS_Josh_Convoy + LS_Severed_Line included.",
                   "owner": "hunter", "status": "planned"},
    "collectibles": {"pie": "Console find/read (find_echo / read_ledger)",
                     "packaged": "Interact prompt + WBP_ECHO_Collectible",
                     "notes": "Echoes / Ledger pages / journals / conversations, same data.",
                     "owner": "hunter", "status": "planned"},
    "state_diffs": {"pie": "apply_diff on the shared save",
                    "packaged": "Director apply_diff (same ladder)",
                    "notes": "FULL_LADDER S0->S5 is data; the port must not add steps.",
                    "owner": "hunter", "status": "planned"},
    "npc_ai": {"pie": "Pure GuardBrain / CompanionBrain / CivilianBrain / SquadTactics",
               "packaged": "BP_NPC_Guard / BP_NPC_Squad / BP_NPC_Civilian / BP_NPC_Companion (AI Controller + Behavior Tree + senses)",
               "notes": "Guard states, suspicion, squad flank/suppress/retreat are pure data + step(); the packaged AI reads the same archetype tables. BLOCKED on the 4 NPC Blueprints + perception setup.",
               "owner": "hunter", "status": "blocked"},
    "ambient": {"pie": "EncounterSession + ambient patrols on the hub",
               "packaged": "Director ambient encounters (same once-per-state rule)",
               "notes": "Encounters never give FAR trust and never touch a fixed point; the port must keep both rules.",
               "owner": "hunter", "status": "planned"},
    "rescue_anchors": {"pie": "Pure RescueDirector + beat tables (R1/R2/R3)",
                       "packaged": "BP_ECHO_Director (rescue quests R1-R3)",
                       "notes": "Beat tables port as DataTables with the director; the warn-gated micro-ripple and the Khan-exception rule must survive the port. R1/R2 maps are greybox in anchors_levels.",
                       "owner": "hunter", "status": "planned"},
}

# Blueprints to create on the laptop, in dependency order.
REQUIRED_BLUEPRINTS = [
    {"name": "BP_ECHO_GameMode", "purpose": "Spawns BP_ECHO_Director, sets the "
     "default pawn to the Third Person template, owns the chapter flow.",
     "depends_on": ["BP_ECHO_Director"], "owner": "hunter"},
    {"name": "BP_ECHO_Director", "purpose": "One actor that runs the beat tables: "
     "Tick checks triggers, starts/completes beats, plays ripples, set pieces, "
     "convoy and traversal state. Replaces every Slate tick callback.",
     "depends_on": ["BP_ECHO_SaveGame", "WBP_ECHO_HUD", "WBP_ECHO_Dialogue"],
     "owner": "hunter"},
    {"name": "BP_ECHO_PlayerController", "purpose": "Enhanced Input actions for "
     "move / look / interact / choose / fire / duck / breath / climb / ram / defib.",
     "depends_on": [], "owner": "hunter"},
    {"name": "BP_ECHO_SaveGame", "purpose": "USaveGame with the game_state.py fields: "
     "chapter, timeline state, completed beats, flags, choices, dialogue log, "
     "headache, FAR trust. SAVE_VERSION 2.",
     "depends_on": [], "owner": "hunter"},
    {"name": "WBP_ECHO_HUD", "purpose": "Torn-paper objectives, headache vignette, "
     "sparse map, state indicator during Timeline Sight only.",
     "depends_on": [], "owner": "hunter"},
    {"name": "WBP_ECHO_Dialogue", "purpose": "Clickable dialogue choices with the "
     "10 s timed auto-pick. J19.2 records only, no effect.",
     "depends_on": [], "owner": "hunter"},
    {"name": "WBP_ECHO_Puzzle", "purpose": "Board / formula / target puzzle UI "
     "(link / place / pick).",
     "depends_on": [], "owner": "hunter"},
    {"name": "BP_ECHO_TimeTravel", "purpose": "Player component: field rig, anchor "
     "list, fixed-point guard (a fixed point cannot be edited).",
     "depends_on": ["BP_ECHO_SaveGame"], "owner": "hunter"},
    {"name": "BP_RiversCar", "purpose": "Chaos vehicle for the A01 night drive. "
     "BLOCKED until a car mesh + vehicle setup exists.",
     "depends_on": [], "owner": "hunter"},
    {"name": "BP_Convoy", "purpose": "Armored ambulance for ch. 10 (ConvoyChase). "
     "BLOCKED until a vehicle mesh exists.",
     "depends_on": [], "owner": "hunter"},
    {"name": "BP_RamCar", "purpose": "Escort car for the ch. 10 PIT / flip. "
     "BLOCKED until a vehicle mesh exists.",
     "depends_on": [], "owner": "hunter"},
    {"name": "BP_GetawayCar", "purpose": "Trial 3 getaway drive scaffold. BLOCKED "
     "until a vehicle mesh exists.",
     "depends_on": [], "owner": "hunter"},
    {"name": "BP_NPC_Guard", "purpose": "Guard NPC: patrol / suspicious / alerted / "
     "hunting / searching / returning states from npc_ai.GuardBrain (sight cone + "
     "hearing + suspicion). BLOCKED until built + perception senses set up.",
     "depends_on": ["BP_ECHO_Director"], "owner": "hunter"},
    {"name": "BP_NPC_Squad", "purpose": "Death Squad fireteam NPC: point / flank / "
     "suppress / cover roles from npc_ai.SquadTactics. BLOCKED until built.",
     "depends_on": ["BP_ECHO_Director"], "owner": "hunter"},
    {"name": "BP_NPC_Civilian", "purpose": "Civilian / crowd NPC: flee / hide / "
     "protest / queue / shelter reactions from npc_ai.CivilianBrain + Crowd. "
     "BLOCKED until built.",
     "depends_on": ["BP_ECHO_Director"], "owner": "hunter"},
    {"name": "BP_NPC_Companion", "purpose": "Companion NPC (Dylan / Charlie / Ava / "
     "FAR): follow / wait / hide / distract / door from npc_ai.CompanionBrain. "
     "BLOCKED until built.",
     "depends_on": ["BP_ECHO_Director"], "owner": "hunter"},
]

# Ordered port steps. status is "planned" or "blocked" — nothing here
# is "done" until the laptop pass does it and a packaged smoke test
# passes.
PORT_STEPS = [
    {"n": 1, "step": "Freeze the data contracts",
     "detail": "Beat tables (*_beats.py), triggers, FULL_LADDER and SAVE_VERSION 2 "
               "are frozen. Any later change goes through the Python validator first.",
     "owner": "cooper", "status": "planned"},
    {"n": 2, "step": "Port the save",
     "detail": "Build BP_ECHO_SaveGame with the game_state.py fields. Load the "
               "existing JSON save into it once, then save natively. Keep the "
               "tolerant load (unknown fields / chapters / states).",
     "owner": "hunter", "status": "planned"},
    {"n": 3, "step": "Build BP_ECHO_Director",
     "detail": "One actor, Tick-driven. Port the six runtime directors into it "
               "one chapter at a time, intro first. The Python directors stay "
               "as the reference implementation.",
     "owner": "hunter", "status": "planned"},
    {"n": 4, "step": "Replace the Slate tick with Tick + trigger volumes",
     "detail": "Trigger volumes become Blueprint actors (or the Director reads "
               "the pawn position against the same data). No editor subsystem calls.",
     "owner": "hunter", "status": "planned"},
    {"n": 5, "step": "Replace console commands with input + UI",
     "detail": "D.choose / D.fire / D.duck / D.breath / D.climb / D.ram / "
               "D.defib become Enhanced Input actions and UMG buttons via "
               "BP_ECHO_PlayerController.",
     "owner": "hunter", "status": "planned"},
    {"n": 6, "step": "Build the HUD + dialogue + puzzle widgets",
     "detail": "WBP_ECHO_HUD (headache vignette, never a bar), WBP_ECHO_Dialogue "
               "(timed auto-pick), WBP_ECHO_Puzzle.",
     "owner": "hunter", "status": "planned"},
    {"n": 7, "step": "Port the ripple",
     "detail": "begin_ripple + state_diffs.apply_diff as Director functions, "
               "driven by the ripple material in-game. No editor group swap.",
     "owner": "hunter", "status": "planned"},
    {"n": 8, "step": "Port set pieces, convoy and traversal",
     "detail": "SetPiece events + ConvoyChase + TraversalRun as Director state. "
               "Needs the Chaos / animation assets listed as blocked in PORT_TABLE.",
     "owner": "hunter", "status": "blocked"},
    {"n": 9, "step": "Port the cinematics",
     "detail": "Shot lists play through a Level Sequence Player on the Director. "
               "MRQ stays editor-only.",
     "owner": "hunter", "status": "planned"},
    {"n": 10, "step": "Wire the vehicle assets",
     "detail": "BP_RiversCar / BP_Convoy / BP_RamCar / BP_GetawayCar once meshes "
               "exist. Until then the drives stay walk objectives and say so.",
     "owner": "hunter", "status": "blocked"},
    {"n": 11, "step": "Package Win64 (Development first)",
     "detail": "File > Package Project > Windows. Fix the first packaging "
               "errors (usually missing DataTable / Sequence references), then re-run.",
     "owner": "hunter", "status": "planned"},
    {"n": 12, "step": "Packaged smoke test",
     "detail": "Launch the packaged build, play P01 through B12 (intro + Trial 1) "
               "end to end, then one Josh chapter. Compare against the validator: "
               "same beats, same ripples, same save.",
     "owner": "hunter", "status": "planned"},
]


def port_plan():
    """The whole port plan as printable lines (editor checklist step)."""
    lines = ["ECHO PACKAGING PORT PLAN — PIE directors -> packaged GameMode"]
    lines.append("Runtime modules: %d, data modules: %d, blueprints: %d, steps: %d"
                 % (len(RUNTIME_MODULES), len(DATA_MODULES),
                    len(REQUIRED_BLUEPRINTS), len(PORT_STEPS)))
    for step in PORT_STEPS:
        lines.append("  %2d. [%s] %s (%s): %s" % (
            step["n"], step["status"], step["step"], step["owner"], step["detail"]))
    blocked = [m for m, spec in PORT_TABLE.items() if spec["status"] == "blocked"]
    lines.append("Blocked on assets: %s" % ", ".join(blocked))
    return lines


def validate_packaging():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    for module in RUNTIME_MODULES:
        if module not in PORT_TABLE:
            errors.append("packaging: runtime module %s has no port entry" % module)
    for module, spec in PORT_TABLE.items():
        if module not in RUNTIME_MODULES:
            errors.append("packaging: port entry %s is not a runtime module" % module)
        for key in ("pie", "packaged", "notes", "owner", "status"):
            if not spec.get(key):
                errors.append("packaging: %s missing %s" % (module, key))
        if spec.get("owner") not in ("cooper", "hunter"):
            errors.append("packaging: %s owner %s unknown" % (module, spec.get("owner")))
        if spec.get("status") not in ("planned", "blocked"):
            errors.append("packaging: %s status %s is not planned/blocked" % (module, spec.get("status")))
    for module in DATA_MODULES:
        if module in PORT_TABLE:
            errors.append("packaging: data module %s should not be in PORT_TABLE" % module)
    names = [b["name"] for b in REQUIRED_BLUEPRINTS]
    if len(names) != len(set(names)):
        errors.append("packaging: duplicate blueprint names")
    for bp in REQUIRED_BLUEPRINTS:
        if not bp.get("purpose"):
            errors.append("packaging: blueprint %s has no purpose" % bp["name"])
        for dep in bp.get("depends_on", []):
            if dep not in names:
                errors.append("packaging: blueprint %s depends on unknown %s" % (bp["name"], dep))
        if bp.get("owner") != "hunter":
            errors.append("packaging: blueprint %s owner is not hunter" % bp["name"])
    for i, step in enumerate(PORT_STEPS):
        if step["n"] != i + 1:
            errors.append("packaging: step %s out of order (want %d)" % (step["n"], i + 1))
        if step.get("status") == "done":
            errors.append("packaging: step %d claims done — nothing is done yet" % step["n"])
        if step.get("owner") not in ("cooper", "hunter"):
            errors.append("packaging: step %d owner unknown" % step["n"])
        if not step.get("detail"):
            errors.append("packaging: step %d has no detail" % step["n"])
    if "BP_ECHO_Director" not in names or "BP_ECHO_SaveGame" not in names:
        errors.append("packaging: Director / SaveGame blueprints missing")
    if "BP_ECHO_GameMode" not in names:
        errors.append("packaging: GameMode blueprint missing")
    blocked = [m for m, s in PORT_TABLE.items() if s["status"] == "blocked"]
    if not blocked:
        errors.append("packaging: no module is blocked — vehicles/combat/traversal need assets")
    lines = port_plan()
    if len(lines) != len(PORT_STEPS) + 3:
        errors.append("packaging: port_plan line count wrong")
    return errors
