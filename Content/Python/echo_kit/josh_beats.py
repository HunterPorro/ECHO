"""Josh arc beat charts — chapters 7-19 + E (design doc ch. 8).

Pure data, no `unreal` import, in the same shape as quest_beats.py /
intro_beats.py so josh_runtime.py can run them with the same trigger
kinds, plus the new kinds combat.py adds:

    objective    walk into the trigger
    hold         stand in the trigger for `hold` seconds
    checklist    enter each listed trigger once (see CHECKLIST)
    dialogue     a ChoiceSession (dialogue.py) opens and WAITS — the
                 player picks with D.choose(1) / D.choose("tag")
    sight        Timeline Sight: hold, +headache
    collectible  pick up the object
    shift        the seam / portal opens; the player is teleported
    combat       a staged Firefight (combat.py): waves, ammo, ducking
    stealth      a Detection zone (combat.py): suspicion + alert, noise
    spider       the mech spider's laser sweep (combat.SpiderScan)
    elevator     the glass-elevator shootout (combat.ElevatorShootout)
    puzzle       a PuzzleSession (puzzles.py): D.link / D.place / D.pick
    vehicle      a DriveSession (vehicles.py): the ch. 10 convoy chase.
                 SCAFFOLDING until BP_Convoy exists on the laptop —
                 the beat falls back to a walk objective and says so.

Maps (josh_levels.py builds them, greybox):
    L_Josh_Riverside   ch. 7, 8, 9, 9b, 11b, 13c — S2 Riverside, the
                       school, the Elevated, Josh's street
    L_Josh_Sewers      ch. 11 (rehearsal), 14 — the planning room + sewers
    L_Josh_FAR         ch. 12, 13, 13b — snowy bridge, warehouse, yard
    L_Josh_Campus      ch. 15, 16, 17 — Rivers Industries fortress,
                       guard room, spider hall, lab, glass elevator
    L_Miami1989        ch. 18, 19 — 1989 Miami street + Miami High
    L_Prologue_Gala    ch. E only — the epilogue mirrors the prologue

Fixed points, stated plainly in the beats that touch them:
    - Ava's death (J15.4) is SCRIPTED. She is killed on comms; the
      player cannot save her — not yet. That is a fixed point
      (time_travel.FIXED_POINTS). No branch is built for it here.
    - Rivers' suicide (J17.2) happens in a cutscene beat. The player
      does not kill him.
    - The final library shot (J19.4) is UNRESOLVED (design doc Q1):
      the beat ends on black after one gunshot, and the director says
      Hunter has not decided who fires or whether young Rivers is
      killed. The J19.2 choice is recorded only; it changes no outcome
      until Hunter decides. Do not "resolve" it in a later pass without
      him.
    - The school gunfight (ch. 19) is kept to the hallway escape and
      the library finale as written; the sensitive-content question
      (design doc Q3 — move the action out of the school interior) is
      still open for Hunter. The beats do not add a classroom shootout.
    - The 1992 / 1989 date mismatch (design doc Q10) is kept as the
      script has it: Josh sets the portal to "1992 Jan 1" (J17.3) and
      arrives Jan 3, 1989. The beat flags the mismatch; it does not
      reconcile it.
"""
GROUND = 120.0
ROOF = 420.0

MAP_RIVERSIDE = "L_Josh_Riverside"
MAP_SEWERS = "L_Josh_Sewers"
MAP_FAR = "L_Josh_FAR"
MAP_CAMPUS = "L_Josh_Campus"
MAP_MIAMI = "L_Miami1989"
MAP_GALA = "L_Prologue_Gala"

MAP_BOUNDS = {
    MAP_RIVERSIDE: (-3000.0, 3000.0, -3000.0, 3000.0, 0.0, 900.0),
    MAP_SEWERS: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_FAR: (-2000.0, 2000.0, -1500.0, 1500.0, 0.0, 900.0),
    MAP_CAMPUS: (-3000.0, 3000.0, -3000.0, 3000.0, 0.0, 900.0),
    MAP_MIAMI: (-3000.0, 3000.0, -2000.0, 2000.0, 0.0, 900.0),
    MAP_GALA: (-2800.0, 6000.0, -2000.0, 2000.0, 0.0, 900.0),
}

# chapter -> (map, timeline state on entry, play as)
CHAPTERS = {
    "7": (MAP_RIVERSIDE, "S1", "Josh"),
    "8": (MAP_RIVERSIDE, "S2", "Death Squad operative (Unit 14)"),
    "9": (MAP_RIVERSIDE, "S2", "Josh"),
    "9b": (MAP_RIVERSIDE, "S2", "Josh (+Dylan, Charlie, Ava)"),
    "10": (MAP_RIVERSIDE, "S2", "Death Squad driver (Unit 14)"),
    "11": (MAP_SEWERS, "S2", "Josh & friends"),
    "11b": (MAP_RIVERSIDE, "S2", "Josh (+Dylan)"),
    "12": (MAP_FAR, "S3", "Josh"),
    "13": (MAP_FAR, "S3", "Josh"),
    "13b": (MAP_FAR, "S3", "Josh"),
    "13c": (MAP_RIVERSIDE, "S3", "Josh"),
    "14": (MAP_SEWERS, "S3a", "Josh"),
    "15": (MAP_CAMPUS, "S3a", "Josh (+Ava on comms)"),
    "16": (MAP_CAMPUS, "S4", "Josh"),
    "17": (MAP_CAMPUS, "S4", "Josh"),
    "18": (MAP_MIAMI, "S5", "Josh, Charlie, Dylan"),
    "19": (MAP_MIAMI, "S5", "Josh"),
    "E": (MAP_GALA, "S5", "Josh (Dr. Joshua)"),
}

MARKS = {
    MAP_RIVERSIDE: {
        "PlayerStart": (-1500, 1000, GROUND, 0),
        "Bodega": (-1500, 1000, GROUND, 0),
        "School": (1500, 1500, GROUND, 180),
        "Billboard": (-500, 2000, GROUND, 0),
        "Elevated": (0, -2000, GROUND, 0),
        "JoshsHouse": (-2500, -1500, GROUND, 90),
        "ChicagoFlat": (2500, -2500, GROUND, 0),
        "ConvoyRoad": (0, -1000, GROUND, 0),
    },
    MAP_SEWERS: {
        "PlayerStart": (-1500, 0, GROUND, 0),
        "PlanningRoom": (-1500, 0, GROUND, 0),
        "Manhole": (1500, 0, GROUND, 0),
        "SewerJunction": (0, 0, GROUND, 0),
    },
    MAP_FAR: {
        "PlayerStart": (-1500, -1000, GROUND, 0),
        "SnowyBridge": (-1500, -1000, GROUND, 0),
        "Warehouse": (0, 0, GROUND, 0),
        "Hatch": (500, 500, GROUND, 0),
        "ScavengerYard": (1500, -1000, GROUND, 180),
    },
    MAP_CAMPUS: {
        "PlayerStart": (-2500, 0, GROUND, 0),
        "GuardRoom": (-1000, 500, GROUND, 0),
        "SpiderHall": (0, 0, GROUND, 0),
        "Elevator": (1000, 0, GROUND, 0),
        "Lab": (2500, 0, GROUND, 0),
        "CameraRoom": (-1000, -1000, GROUND, 0),
    },
    MAP_MIAMI: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "ClothingStore": (-500, 500, GROUND, 0),
        "MiamiHigh": (2000, 0, GROUND, 180),
        "Library": (2500, -500, GROUND, 180),
    },
    MAP_GALA: {
        "PlayerStart": (-2000, 0, GROUND, 0),
        "Stage": (5000, 0, GROUND, 0),
    },
}


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint):
    return {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
            "name": name, "objective": objective, "trigger": trigger,
            "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
            "checkpoint": checkpoint}


BEATS = [
    # ---- ch. 7 Two Worlds (S1 -> live ripple to S2) ----
    _b("J07.1", "7", "Wake Up",
       "Wake up. First person. The room is wrong.",
       "TRG_J07_Wake", "sight: hold (3 s) — Timeline Sight, first time",
       "You wake up. Your room. Your photos. One of them has no dad in it.",
       "The photos flicker. Dad is there. Dad is not there.",
       (-1500, 1000, GROUND, 0)),
    _b("J07.2", "7", "Two Photos",
       "Look at the photos. Both versions are true.",
       "TRG_J07_Photos", "sight: hold (3 s), +3 headache",
       "", "You remember a dad who died. You remember a dad who lived.",
       (-1500, 1000, GROUND, 0)),
    _b("J07.3", "7", "The Billboard",
       "Run to the corner. The billboard is Rivers.",
       "TRG_J07_Billboard", "walk: the street flickers between peace and war",
       "Outside: a billboard of Dr. Rivers. Then a vision of him in the bodega, years ago.",
       "The city is wrong. You can feel it in your teeth.",
       (-500, 2000, GROUND, 0)),
    _b("J07.4", "7", "Run",
       "Run to the ruined school. Bombs are falling.",
       "TRG_J07_Run1", "checklist: sprint the alley as the street flickers",
       "Bombs. Tanks. Run.", "The school is a ruin. You pass out inside.",
       (1500, 1500, GROUND, 180)),
    _b("J07.5", "7", "The Ripple",
       "The world changes around you. S1 -> S2, live.",
       "TRG_J07_Ripple", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The city rewrites itself while you watch.",
       "S2 Fracture. The war is real now.",
       (1500, 1500, GROUND, 180)),
    # ---- ch. 8 Interlude: The Squad ----
    _b("J08.1", "8", "Breach",
       "Breach the apartment. Early-1900s Chicago.",
       "TRG_J08_Breach", "combat: breach-and-clear, staged (Unit 14)",
       "Chicago, early 1900s. The squad stacks on the door.",
       "The door is down. The apartment is quiet.",
       (2500, -2500, GROUND, 0)),
    _b("J08.2", "8", "Capone",
       "A young Al Capone. The squad does what it came to do.",
       "TRG_J08_Capone", "combat: staged — a fixed point, not a choice",
       "", "It is done. History just changed, and nobody in 1900 knows it yet.",
       (2500, -2500, GROUND, 0)),
    _b("J08.3", "8", "The Robbery Night",
       "Rivers ambushes the burglars at his own house. Isabella lives.",
       "TRG_J08_RobberyNight", "stealth: watch from the side of the house",
       "The same night, from the other side. Rivers is waiting in the dark.",
       "Isabella comes home, takes her medicine, and lives.",
       (-2500, -1500, GROUND, 90)),
    # ---- ch. 9 Strangers ----
    _b("J09.1", "9", "Strangers",
       "They do not know you. Prove you know them.",
       "TRG_J09_Persuade", "dialogue: memory persuasion — pick the right personal fact",
       "Dylan, Charlie and Ava. None of them know you. In this timeline Ava is not your girlfriend.",
       "They believe you. Or they believe you enough to listen.",
       (1500, 1500, GROUND, 180)),
    _b("J09.2", "9", "The Chalkboard",
       "Work it out on the chalkboard. Link the bodega, the fire, and Rivers.",
       "TRG_J09_Chalk", "puzzle: link 3 pieces of evidence (D.link)",
       "The textbook flickers: '50 colonies' becomes 'History of America'.",
       "Rivers caused this. The chalkboard says so, in your handwriting.",
       (1500, 1500, GROUND, 180)),
    _b("J09.3", "9", "Ava Remembers",
       "Ava half-remembers you. She passes out.",
       "TRG_J09_Ava", "dialogue: tone only — she remembers, and it hurts",
       "", "She saw it too. Whatever it was, she saw it.",
       (1500, 1500, GROUND, 180)),
    _b("J09.4", "9", "The Textbook",
       "The textbook changes in your hands. Timeline Sight, again.",
       "TRG_J09_Textbook", "sight: hold (3 s), +3 headache",
       "", "Two histories, one book. You are the only one who can see both.",
       (1500, 1500, GROUND, 180)),
    # ---- ch. 9b Ruins of Riverside (wide-linear hub, S2) ----
    _b("J9B.1", "9b", "Cross Riverside",
       "Cross war-torn Riverside to find Charlie's sewer guide.",
       "TRG_J9B_Survivor1", "checklist: 3 survivors / optional buildings",
       "The district is wide open. Patrols can be avoided or fought.",
       "Three survivors. The guide is close.",
       (0, 0, GROUND, 0)),
    _b("J9B.2", "9b", "The Guide",
       "Find Charlie's friend, the sewer guide.",
       "TRG_J9B_Guide", "objective: the guide knows the way under the campus",
       "", "He knows the sewers. He has been down there since the war started.",
       (-1000, -1000, GROUND, 0)),
    _b("J9B.3", "9b", "Echoes of War",
       "Find 3 echoes in the ruins (Timeline Sight).",
       "TRG_J9B_Echo1", "checklist: 3 echoes, Sight on entry",
       "", "Three moments from the timeline that was, frozen in the rubble.",
       (0, 0, GROUND, 0)),
    # ---- ch. 10 Code Red Convoy ----
    _b("J10.1", "10", "Take the Wheel",
       "The driver is hit. Take the wheel of the armored ambulance.",
       "TRG_J10_Wheel", "vehicle: convoy chase — drive, or walk the route until BP_Convoy exists",
       "Rivers is in the back, seizing. The convoy is under fire from Germans.",
       "You are driving. The ambulance is armored. The road is not.",
       (0, -1000, GROUND, 0)),
    _b("J10.2", "10", "Rammed",
       "A German car rams you. PIT it — slow motion.",
       "TRG_J10_Ram", "combat: staged ram, then a firefight wave (2 enemies)",
       "", "The car flips, slow motion. The convoy keeps moving.",
       (500, -1000, GROUND, 0)),
    _b("J10.3", "10", "The Gates",
       "Helicopter cover to the Rivers Industries gates. Defib beats.",
       "TRG_J10_Gates", "objective: reach the gates under helicopter cover",
       "Helicopters overhead. The gates are open. Rivers is still breathing.",
       "He is alive. The defibrillator says so. For now.",
       (1500, -1000, GROUND, 0)),
    # ---- ch. 11 The Plan ----
    _b("J11.1", "11", "The Map",
       "Plan the heist on the school map. Order the sewer steps.",
       "TRG_J11_Map", "puzzle: place the 3 sewer steps in order (D.place)",
       "75+ guards, tanks, anti-air. One way in: the sewers.",
       "The plan is on the map. It looks possible. It is not.",
       (-1500, 0, GROUND, 0)),
    _b("J11.2", "11", "The Rehearsal",
       "Run the sewer plan as a what-if. It ends when Dylan says it.",
       "TRG_J11_Rehearse1", "checklist: the simulated sewer run, 3 waypoints",
       "A playable rehearsal — the plan, as you imagine it.",
       "\"We forgot the guns.\" The rehearsal ends. The plan needs a distraction.",
       (0, 0, GROUND, 0)),
    _b("J11.3", "11", "The Distraction",
       "Choose the distraction. A protest needs the F.A.R.",
       "TRG_J11_Choose", "dialogue: protest now, or go to the F.A.R. first",
       "", "Choice made. The F.A.R. is the way in.",
       (-1500, 0, GROUND, 0)),
    # ---- ch. 11b The Severed Line (S2 -> S2a, live) ----
    _b("J11B.1", "11b", "The Elevated",
       "Ride the Elevated to the F.A.R. contact.",
       "TRG_J11B_Train", "objective: board the train, ride with Dylan",
       "The L train, full of people who do not know it is about to be erased.",
       "The track ahead starts to tear.",
       (0, -2000, GROUND, 0)),
    _b("J11B.2", "11b", "The Track Dissolves",
       "The Death Squad erases the line under you. S2 -> S2a, live.",
       "TRG_J11B_Ripple", "shift: the paper-tear wave runs ahead of the train, 12 s, +25 headache",
       "", "The line is gone behind you. The city has one less way through.",
       (0, -2000, GROUND, 0)),
    _b("J11B.3", "11b", "Jump Cars",
       "Jump cars. Climb along the outside of the train.",
       "TRG_J11B_Jump1", "checklist: 3 cars, outside, while the line collapses",
       "", "Three cars. Your hands are on the outside of a moving train.",
       (500, -2000, GROUND, 0)),
    _b("J11B.4", "11b", "Leap to the Station",
       "Leap to the collapsing station as the L line is erased behind you.",
       "TRG_J11B_Leap", "objective: the jump — miss it and you fall with the line",
       "", "You land on a station that is falling apart. You are alive. The line is not.",
       (1000, -2000, GROUND, 0)),
]

# ---- ch. 12 Recruited (S2 -> S3) ----
BEATS += [
    _b("J12.1", "12", "The Snowy Bridge",
       "Under the snowy bridge, with comms. The van is coming.",
       "TRG_J12_Bridge", "stealth: stay out of the patrol's sight cone",
       "Snow. A bridge. Comms crackle. Dylan whispers to Ava.",
       "The van stops. The doors open.",
       (-1500, -1000, GROUND, 0)),
    _b("J12.2", "12", "Bagged",
       "Bagged and zip-tied. Josh loses his comms.",
       "TRG_J12_Bagged", "hold (3 s): the abduction — scripted, you cannot fight it",
       "", "A bag over your head. Zip ties. You lose your comms.",
       (0, 0, GROUND, 0)),
    _b("J12.3", "12", "The DNA Test",
       "The F.A.R. warehouse. The DNA test — and the truth about Dylan's parents.",
       "TRG_J12_DNA", "dialogue: the F.A.R. leader, the test, the reveal",
       "The warehouse. The test. They know who you are before you do.",
       "Dylan's parents. Now you know what the war cost him.",
       (0, 0, GROUND, 0)),
    # ---- ch. 13 Breach (S3) ----
    _b("J13.1", "13", "Doors Blow",
       "The Death Squad blows the doors. Survive and escape.",
       "TRG_J13_Breach", "combat: cover + a firefight wave (3 enemies), smoke",
       "The doors blow in. Smoke. Gunfire. The warehouse is a shooting gallery.",
       "You are through the smoke. The hatch is ahead.",
       (0, 0, GROUND, 0)),
    _b("J13.2", "13", "Smoke Escape",
       "Follow the leader through the smoke to the hatch.",
       "TRG_J13_Smoke1", "checklist: 3 waypoints through the smoke, patrols moving",
       "A soldier makes a last stand behind you. Keep moving.",
       "The hatch. The leader is waiting.",
       (500, 500, GROUND, 0)),
    _b("J13.3", "13", "The Knife",
       "The F.A.R. leader holds a knife to your throat. Talk.",
       "TRG_J13_Knife", "dialogue: TIMED 10 s — a wrong answer means failure (retry, not death)",
       "A knife at your throat. One wrong answer and the plan dies here.",
       "He agrees. The plan is on.",
       (500, 500, GROUND, 0)),
    # ---- ch. 13b The Tether (player time travel unlocks) ----
    _b("J13B.1", "13b", "Steal the Rig",
       "Steal the field portal rig back from the scavenger yard.",
       "TRG_J13B_Yard1", "checklist: 3 waypoints, stealth — the yard is watched",
       "The overturned Death Squad car from the ch. 10 convoy. Inside it: a field portal rig.",
       "The rig is in your hands. It hums.",
       (1500, -1000, GROUND, 180)),
    _b("J13B.2", "13b", "Get It Working",
       "Ava and Charlie get the rig working. Player time travel unlocks.",
       "TRG_J13B_Rig", "hold (5 s): calibrate the rig — time travel unlocks on completion",
       "", "TIME TRAVEL UNLOCKED. Anchors A1-A4, A6-A7 are open. A5 (1989 Miami) stays locked until ch. 17.",
       (1500, -1000, GROUND, 180)),
    # ---- ch. 13c No Place Like Home (S3 -> S3a, live) ----
    _b("J13C.1", "13c", "Home",
       "Go home with the new portal rig.",
       "TRG_J13C_Home", "objective: your street, your house, your mom",
       "", "Home. It looks the same. It is not going to stay that way.",
       (-2500, -1500, GROUND, 90)),
    _b("J13C.2", "13c", "The Rewrite",
       "Watch your street, your house and your mother rewrite themselves. S3 -> S3a.",
       "TRG_J13C_Ripple", "shift: the live ripple, 12 s, +25 headache — your mom becomes a stranger",
       "The wave comes down your street. Your house belongs to someone else now.",
       "S3a No Home. Your room belongs to someone else. The collectibles from your life are Erased.",
       (-2500, -1500, GROUND, 90)),
    _b("J13C.3", "13c", "Rooftop Escape",
       "A Death Squad team homing in on the anomaly ambushes you. Escape over the rooftops.",
       "TRG_J13C_Roof1", "checklist: 3 rooftops, patrols below, while the block changes",
       "", "Over the roofs, across the changing block. They are still behind you.",
       (-2000, -1000, GROUND, 0)),
    # ---- ch. 14 March on Rivers (S3, sewers for real) ----
    _b("J14.1", "14", "The March",
       "The protest builds. 2,000 to 5,000 people, unarmed.",
       "TRG_J14_March", "hold (10 s): hold the line with the crowd",
       "Huge crowds. News choppers. Rivers' lab, watching on CT scans.",
       "The crowd is ready. Now go under.",
       (-1500, 0, GROUND, 0)),
    _b("J14.2", "14", "Down the Manhole",
       "Through the sewers, guided by Charlie's friend.",
       "TRG_J14_Manhole", "objective: the manhole, the sewer, the guide",
       "", "Down. The crowd is above you. The water is rising.",
       (1500, 0, GROUND, 0)),
    _b("J14.3", "14", "Sewer Infiltration",
       "The sewer infiltration for real. Flooding, patrols, the guide.",
       "TRG_J14_Sewer1", "checklist: 3 sewer waypoints, stealth, rising water",
       "", "The sewers are flooding. The guide knows the way. Trust him.",
       (0, 0, GROUND, 0)),
    _b("J14.4", "14", "Peek",
       "Peek out of the manhole. First person. The campus is right there.",
       "TRG_J14_Peek", "sight: hold (3 s) — first-person manhole peek",
       "", "The campus. 75+ guards, tanks, anti-air. And a door, with Dylan's foot in it.",
       (1500, 0, GROUND, 0)),
    # ---- ch. 15 Eyes in the Sky (S3 -> S4 crackdown) ----
    _b("J15.1", "15", "Tail the Guard",
       "Tail a guard. Block the door with Dylan's foot.",
       "TRG_J15_Tail1", "checklist: follow the guard, 2 waypoints, do not be seen",
       "Ava is on the cameras now. She sees everything you cannot.",
       "The guard is tailed. The door is blocked.",
       (-1000, 500, GROUND, 0)),
    _b("J15.2", "15", "The Keycard",
       "Guard room: grab the keycard. Ava guides you on comms.",
       "TRG_J15_Keycard", "collectible: the keycard — Ava calls 'now'",
       "", "Keycard in hand. Ava is guiding you through the halls.",
       (-1000, 500, GROUND, 0)),
    _b("J15.3", "15", "Overwatch",
       "Overwatch stealth: Ava spots on camera, the boys move.",
       "TRG_J15_Camera", "stealth: move only when Ava says the hall is clear",
       "On the monitors: the National Guard shooting. Charlie trips.",
       "You are through. Ava is still on comms. She is still guiding you.",
       (-1000, -1000, GROUND, 0)),
    _b("J15.4", "15", "Ava's Death",
       "Ava is found on comms. FIXED POINT — scripted. She cannot be saved.",
       "TRG_J15_Ava", "objective: walk the hall as her voice goes quiet — 'I love you'",
       "Ava, on comms: 'I love you.' Then the line goes quiet.",
       "Alarms. Ava is gone. The fixed point holds — no branch is built for this.",
       (-1000, -1000, GROUND, 0)),
    # ---- ch. 16 The Spider + the glass elevator (S4) ----
    _b("J16.1", "16", "The Spider",
       "Hide from the mech spider. Its lasers sweep the rooms.",
       "TRG_J16_Spider", "spider: hide under a desk or in a closet — hold your breath (D.breath)",
       "A giant mechanical spider, searching the rooms with laser scanners.",
       "The spider moves on. You are still breathing.",
       (0, 0, GROUND, 0)),
    _b("J16.2", "16", "The Glass Elevator",
       "Ride the glass elevator under fire. Elevator music. Hit the deck.",
       "TRG_J16_Elevator", "elevator: duck the waves (D.duck), then pick a floor",
       "Under fire, in silence, except for the elevator music.",
       "The car stops. The doors open. The lab is one floor up.",
       (1000, 0, GROUND, 0)),
    _b("J16.3", "16", "Stairwell Breach",
       "Take the stairs. Flank the guards. Breach the lab.",
       "TRG_J16_Stairs1", "checklist: 2 stairwell waypoints, then a firefight wave (2 enemies)",
       "", "The lab doors are ahead. Rivers is inside.",
       (2000, 0, GROUND, 0)),
    # ---- ch. 17 Remember (S4) ----
    _b("J17.1", "17", "Confrontation",
       "Confront Rivers. Timeline Sight forces his memories.",
       "TRG_J17_Confront", "dialogue: the confrontation — he remembers, finally",
       "Rivers, in his lab. Timeline Sight shows him what he did.",
       "He remembers. 'I caused all of this.'",
       (2500, 0, GROUND, 0)),
    _b("J17.2", "17", "Rivers' Choice",
       "Rivers shoots himself. A cutscene beat — the player does not kill him.",
       "TRG_J17_Suicide", "objective: watch — scripted, no player action, no branch",
       "", "A gunshot. Rivers falls. The lab is quiet, and the guards are coming.",
       (2500, 0, GROUND, 0)),
    _b("J17.3", "17", "Set the Portal",
       "Set the portal. The screen says 1992 Jan 1. (The script's dates do not reconcile — flagged, not fixed.)",
       "TRG_J17_Portal", "puzzle: pick the portal date (D.pick) — 1992 Jan 1, as written",
       "", "The portal spins up. 1992 Jan 1. That is what the screen says.",
       (2500, 0, GROUND, 0)),
    _b("J17.4", "17", "Push Them In",
       "Push Dylan in. Charlie hesitates. Jump.",
       "TRG_J17_Jump", "shift: the portal — S4 -> S5, to 1989 Miami",
       "The guards are coming. Push Dylan in. Charlie hesitates. Jump.",
       "Miami, 1989. The final ripple. A5 is unlocked.",
       (2500, 0, GROUND, 0)),
    # ---- ch. 18 Miami, 1989 (S5 anchor) ----
    _b("J18.1", "18", "Dirty Miami",
       "A dirty 1989 Miami. Golden hour, pastels, litter.",
       "TRG_J18_Street", "objective: walk the street — the trio, in 80s clothes they do not own yet",
       "", "Miami, 1989. It smells like salt and gasoline.",
       (-2000, 0, GROUND, 0)),
    _b("J18.2", "18", "Shoplifting",
       "Shoplift 80s clothes. Charlie distracts the cashier.",
       "TRG_J18_Shop1", "checklist: 2 grabs while Charlie distracts the cashier — light stealth",
       "Charlie distracts the cashier. You and Dylan grab the clothes and the tip-jar cash.",
       "Dressed like 1989. Charlie's mirror flashback: he has done this before, somewhere else.",
       (-500, 500, GROUND, 0)),
    _b("J18.3", "18", "The Commander Arrives",
       "The Death Squad Commander follows you through a portal. Hide.",
       "TRG_J18_Commander", "stealth: the Commander questions the cashier — do not be seen",
       "A cutaway: the Commander, questioning the cashier about three boys.",
       "He knows you were here. He does not know where you went.",
       (-500, 500, GROUND, 0)),
    # ---- ch. 19 Miami High (S5 -> final ripple) ----
    _b("J19.1", "19", "Blend In",
       "Blend in at school. Ask students where Rivers is.",
       "TRG_J19_Ask1", "checklist: ask 2 students — social stealth, do not stand out",
       "Miami High. A teenage, 'nerd' Rivers is in the library.",
       "The library. He is in there, reading. He has no idea.",
       (2000, 0, GROUND, 180)),
    _b("J19.2", "19", "The Argument",
       "Argue over what to do with young Rivers. Recorded only — Hunter has not decided the outcome.",
       "TRG_J19_Argue", "dialogue: kill him, spare him, or talk to him — the pick is recorded, it changes nothing yet",
       "Kill him? Spare him? Talk to him? The three of you cannot agree.",
       "Choice recorded. What it does is Hunter's decision (design doc Q1) — it is not resolved here.",
       (2000, 0, GROUND, 180)),
    _b("J19.3", "19", "The Storming",
       "The Death Squad storms the school. Hallway escape to the library.",
       "TRG_J19_Escape1", "checklist: 2 hallway waypoints, firing behind you — run, do not fight",
       "", "The school is a war zone. The library doors are ahead.",
       (2500, -500, GROUND, 180)),
    _b("J19.4", "19", "The Final Ripple",
       "Slow motion: bullets fly toward Josh. One gunshot. Black.",
       "TRG_J19_Library", "shift: the final ripple — UNRESOLVED who fires (design doc Q1)",
       "Slow motion. Bullets in the air. One gunshot. Black.",
       "Black. Hunter has not decided who fires, or whether young Rivers is killed. The beat ends here, on purpose.",
       (2500, -500, GROUND, 180)),
    # ---- ch. E Echo (epilogue, S5) ----
    _b("JE.1", "E", "Wake Up Home",
       "Wake up in your normal life. Hug your mom.",
       "TRG_JE_Home", "objective: home, mom, the same line — 'I am going to pick you up'",
       "", "Mom. Home. Normal. You hug her like you mean it.",
       (-2000, 0, GROUND, 0)),
    _b("JE.2", "E", "Ten Years Later",
       "Ten years later: the Joshua Industries gala. The same speech.",
       "TRG_JE_Speech", "dialogue: TIMED 10 s — Rivers' exact gala speech, as Dr. Joshua",
       "The gala hall, again. The same podium. The same words. Yours now.",
       "Three million orders. The Echo, unveiled — at Joshua Industries.",
       (5000, 0, GROUND, 0)),
    _b("JE.3", "E", "Ava",
       "Your wife is revealed to be Ava. 'I could tell.'",
       "TRG_JE_Ava", "dialogue: the epilogue — the reset world, whole",
       "", "Ava. Your wife. The reset kept what mattered. THE END.",
       (5000, 0, GROUND, 0)),
]

# Dialogue choices for the dialogue beats. Format (tag, line, response)
# — the quest_beats.DIALOGUE shape ("tag_text_response").
DIALOGUE = {
    "J09.1": [
        ("dylan_birthday", "Dylan — your birthday is the day the bodega burned in the other timeline.",
         "Dylan: 'How do you know that? Nobody knows that.'"),
        ("ava_ice_cream", "Ava — violet and mint ice cream. Our first date.",
         "Ava: 'I never told anyone about that. I never told ANYONE.'"),
        ("charlie_joke", "Charlie — you are the only one of us who would joke right now.",
         "Charlie: 'Okay. That is actually funny. Who are you?'"),
    ],
    "J09.3": [
        ("she_remembers", "Ava — you half-remember me. Say what you remember.",
         "Ava: 'A boy. A bodega. I do not know why I know that.'"),
        ("let_it_go", "Let it go. She will remember when she is ready.",
         "Ava looks at you for a long time. Then she passes out."),
    ],
    "J11.3": [
        ("protest_now", "March now, with whoever we have.",
         "Dylan: 'Two hundred people against a fortress? We need the F.A.R.'"),
        ("far_first", "Go to the F.A.R. first. We need the protest to be thousands.",
         "Charlie: 'The F.A.R. it is. They have the numbers.'"),
    ],
    "J12.3": [
        ("dylan_parents", "Ask about Dylan's parents.",
         "F.A.R. leader: 'The war took them. Dylan does not talk about it. Now you know why he fights.'"),
        ("the_plan", "Ask about the plan, not the past.",
         "F.A.R. leader: 'The plan is the protest. The protest is the plan.'"),
    ],
    "J13.3": [
        ("the_truth", "Tell him the truth: Rivers caused the war, and you can prove it.",
         "The knife lowers, a fraction. 'Prove it. One fact. Now.'"),
        ("the_plan", "Tell him the plan: the protest, the sewers, the lab.",
         "The knife lowers, a fraction. 'A protest? Against THAT? You are either brave or stupid.'"),
        ("dylan", "Say Dylan's name. He vouches for you.",
         "Dylan: 'He is with me.' The knife lowers."),
    ],
    "J17.1": [
        ("the_bodega", "Show him the bodega. Your dad, alive, because of what he did — and the war, because of what he did.",
         "Rivers: 'I... I remember the bodega. I remember all of it.'"),
        ("isabella", "Show him Isabella. The wife he saved, and the world he broke to do it.",
         "Rivers: 'Isabella... I did this for her. Look what I did for her.'"),
    ],
    "J19.2": [
        ("kill_him", "Kill him. He becomes the man who breaks the world.",
         "Dylan: 'Do it, then. If that is what we came for.' (Recorded — outcome not decided.)"),
        ("spare_him", "Spare him. Killing a kid makes us the Death Squad.",
         "Charlie: 'We are not them. We never were.' (Recorded — outcome not decided.)"),
        ("talk_to_him", "Talk to him. He is a nerd in a library, not a monster yet.",
         "Ava would have said: talk to him. (Recorded — outcome not decided.)"),
    ],
    "JE.2": [
        ("the_speech", "Give the speech. Word for word, as Rivers gave it.",
         "'We are here to save 1.35 million lives.' The crowd rises."),
        ("your_own", "Give your own speech. The same car, a different reason.",
         "'We are here because someone remembered.' The crowd rises."),
    ],
    "JE.3": [
        ("i_could_tell", "'I could tell.'",
         "Ava smiles. The credits roll."),
        ("say_nothing", "Say nothing. Just hold her hand.",
         "The credits roll."),
    ],
}

# Checklist beats: beat id -> [(trigger id, label), ...] in order.
CHECKLIST = {
    "J07.4": [("TRG_J07_Run1", "the alley mouth"),
              ("TRG_J07_Run2", "the corner, under the El"),
              ("TRG_J07_Run3", "the ruined school doors")],
    "J9B.1": [("TRG_J9B_Survivor1", "survivor 1: the market"),
              ("TRG_J9B_Survivor2", "survivor 2: the shelter"),
              ("TRG_J9B_Survivor3", "survivor 3: the school steps")],
    "J9B.3": [("TRG_J9B_Echo1", "echo 1: a wedding that never happened"),
              ("TRG_J9B_Echo2", "echo 2: a shopkeeper opening a shop that burned"),
              ("TRG_J9B_Echo3", "echo 3: a child learning to ride a bike")],
    "J11.2": [("TRG_J11_Rehearse1", "the manhole, in the plan"),
              ("TRG_J11_Rehearse2", "the junction, in the plan"),
              ("TRG_J11_Rehearse3", "the campus door, in the plan")],
    "J11B.3": [("TRG_J11B_Jump1", "car 1: the outside rail"),
               ("TRG_J11B_Jump2", "car 2: the roof edge"),
               ("TRG_J11B_Jump3", "car 3: the coupling")],
    "J13.2": [("TRG_J13_Smoke1", "through the smoke, waypoint 1"),
              ("TRG_J13_Smoke2", "through the smoke, waypoint 2"),
              ("TRG_J13_Smoke3", "the hatch")],
    "J13B.1": [("TRG_J13B_Yard1", "the yard gate"),
               ("TRG_J13B_Yard2", "the overturned car"),
               ("TRG_J13B_Yard3", "the rig, in the car")],
    "J13C.3": [("TRG_J13C_Roof1", "roof 1: your house"),
               ("TRG_J13C_Roof2", "roof 2: the neighbour's"),
               ("TRG_J13C_Roof3", "roof 3: the alley end")],
    "J14.3": [("TRG_J14_Sewer1", "the junction"),
              ("TRG_J14_Sewer2", "the flooded stretch"),
              ("TRG_J14_Sewer3", "the campus grate")],
    "J15.1": [("TRG_J15_Tail1", "the guard crosses the hall"),
              ("TRG_J15_Tail2", "the guard reaches the door")],
    "J16.3": [("TRG_J16_Stairs1", "the stairwell, floor 2"),
              ("TRG_J16_Stairs2", "the stairwell, floor 4")],
    "J18.2": [("TRG_J18_Shop1", "grab the clothes"),
              ("TRG_J18_Shop2", "grab the tip-jar cash")],
    "J19.1": [("TRG_J19_Ask1", "ask a student in the hall"),
              ("TRG_J19_Ask2", "ask a student by the lockers")],
    "J19.3": [("TRG_J19_Escape1", "the hallway, running"),
              ("TRG_J19_Escape2", "the library doors")],
}

# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
# extra: hold seconds for hold/sight, {"to": (x,y,z)} for shift,
# {"mesh": ...} for collectible, {"waves": [...]} for combat,
# {"puzzle": id} for puzzle, {"timed": s} for timed dialogue.
TRIGGERS = {
    "TRG_J07_Wake": ("sight", (-1500, 1000, GROUND), (300, 300, 240), "J07.1", "Timeline Sight: wake up", {"hold": 3.0}),
    "TRG_J07_Photos": ("sight", (-1500, 1000, GROUND), (300, 300, 240), "J07.2", "Timeline Sight: the photos", {"hold": 3.0}),
    "TRG_J07_Billboard": ("objective", (-500, 2000, GROUND), (300, 300, 240), "J07.3", "", {}),
    "TRG_J07_Run1": ("objective", (-1000, 1500, GROUND), (240, 240, 240), "J07.4", "", {}),
    "TRG_J07_Run2": ("objective", (0, 1500, GROUND), (240, 240, 240), "J07.4", "", {}),
    "TRG_J07_Run3": ("objective", (1500, 1500, GROUND), (300, 300, 240), "J07.4", "", {}),
    "TRG_J07_Ripple": ("shift", (1500, 1500, GROUND), (300, 300, 240), "J07.5", "", {"to": (1500, 1500, GROUND), "ripple": ("S1", "S2")}),
    "TRG_J08_Breach": ("combat", (2500, -2500, GROUND), (400, 400, 240), "J08.1", "", {"waves": [2], "shooter": "squad"}),
    "TRG_J08_Capone": ("objective", (2500, -2500, GROUND), (300, 300, 240), "J08.2", "", {}),
    "TRG_J08_RobberyNight": ("stealth", (-2500, -1500, GROUND), (400, 400, 240), "J08.3", "Watch from the side of the house", {}),
    "TRG_J09_Persuade": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.1", "", {}),
    "TRG_J09_Chalk": ("puzzle", (1500, 1500, GROUND), (300, 300, 240), "J09.2", "", {"puzzle": "J09.2"}),
    "TRG_J09_Ava": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.3", "", {}),
    "TRG_J09_Textbook": ("sight", (1500, 1500, GROUND), (300, 300, 240), "J09.4", "Timeline Sight: the textbook", {"hold": 3.0}),
    "TRG_J9B_Survivor1": ("objective", (-1000, 1000, GROUND), (240, 240, 240), "J9B.1", "", {}),
    "TRG_J9B_Survivor2": ("objective", (0, 0, GROUND), (240, 240, 240), "J9B.1", "", {}),
    "TRG_J9B_Survivor3": ("objective", (1000, 1000, GROUND), (240, 240, 240), "J9B.1", "", {}),
    "TRG_J9B_Guide": ("objective", (-1000, -1000, GROUND), (300, 300, 240), "J9B.2", "", {}),
    "TRG_J9B_Echo1": ("sight", (-2000, 2000, GROUND), (160, 160, 200), "J9B.3", "Echo 1", {"hold": 2.0}),
    "TRG_J9B_Echo2": ("sight", (1000, -1000, GROUND), (160, 160, 200), "J9B.3", "Echo 2", {"hold": 2.0}),
    "TRG_J9B_Echo3": ("sight", (2000, 2000, GROUND), (160, 160, 200), "J9B.3", "Echo 3", {"hold": 2.0}),
    "TRG_J10_Wheel": ("vehicle", (0, -1000, GROUND), (400, 400, 240), "J10.1", "", {"route": "convoy"}),
    "TRG_J10_Ram": ("combat", (500, -1000, GROUND), (400, 400, 240), "J10.2", "", {"waves": [2], "shooter": "squad"}),
    "TRG_J10_Gates": ("objective", (1500, -1000, GROUND), (300, 300, 240), "J10.3", "", {}),
    "TRG_J11_Map": ("puzzle", (-1500, 0, GROUND), (300, 300, 240), "J11.1", "", {"puzzle": "J11.1"}),
    "TRG_J11_Rehearse1": ("objective", (-1500, 0, GROUND), (240, 240, 240), "J11.2", "", {}),
    "TRG_J11_Rehearse2": ("objective", (0, 0, GROUND), (240, 240, 240), "J11.2", "", {}),
    "TRG_J11_Rehearse3": ("objective", (1500, 0, GROUND), (240, 240, 240), "J11.2", "", {}),
    "TRG_J11_Choose": ("dialogue", (-1500, 0, GROUND), (300, 300, 240), "J11.3", "", {}),
    "TRG_J11B_Train": ("objective", (0, -2000, GROUND), (300, 300, 240), "J11B.1", "", {}),
    "TRG_J11B_Ripple": ("shift", (0, -2000, GROUND), (300, 300, 240), "J11B.2", "", {"to": (0, -2000, GROUND), "ripple": ("S2", "S2a")}),
    "TRG_J11B_Jump1": ("objective", (250, -2000, GROUND), (200, 200, 240), "J11B.3", "", {}),
    "TRG_J11B_Jump2": ("objective", (500, -2000, GROUND), (200, 200, 240), "J11B.3", "", {}),
    "TRG_J11B_Jump3": ("objective", (750, -2000, GROUND), (200, 200, 240), "J11B.3", "", {}),
    "TRG_J11B_Leap": ("objective", (1000, -2000, GROUND), (300, 300, 240), "J11B.4", "", {}),
    "TRG_J12_Bridge": ("stealth", (-1500, -1000, GROUND), (400, 400, 240), "J12.1", "Stay out of the patrol's sight", {}),
    "TRG_J12_Bagged": ("hold", (0, 0, GROUND), (300, 300, 240), "J12.2", "Bagged", {"hold": 3.0}),
    "TRG_J12_DNA": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J12.3", "", {}),
    "TRG_J13_Breach": ("combat", (0, 0, GROUND), (500, 500, 240), "J13.1", "", {"waves": [3], "shooter": "josh"}),
    "TRG_J13_Smoke1": ("objective", (0, 0, GROUND), (240, 240, 240), "J13.2", "", {}),
    "TRG_J13_Smoke2": ("objective", (250, 250, GROUND), (240, 240, 240), "J13.2", "", {}),
    "TRG_J13_Smoke3": ("objective", (500, 500, GROUND), (240, 240, 240), "J13.2", "", {}),
    "TRG_J13_Knife": ("dialogue", (500, 500, GROUND), (300, 300, 240), "J13.3", "", {"timed": 10.0}),
    "TRG_J13B_Yard1": ("objective", (1000, -1000, GROUND), (240, 240, 240), "J13B.1", "", {}),
    "TRG_J13B_Yard2": ("objective", (1250, -1000, GROUND), (240, 240, 240), "J13B.1", "", {}),
    "TRG_J13B_Yard3": ("objective", (1500, -1000, GROUND), (240, 240, 240), "J13B.1", "", {}),
    "TRG_J13B_Rig": ("hold", (1500, -1000, GROUND), (300, 300, 240), "J13B.2", "Calibrating the rig", {"hold": 5.0}),
    "TRG_J13C_Home": ("objective", (-2500, -1500, GROUND), (300, 300, 240), "J13C.1", "", {}),
    "TRG_J13C_Ripple": ("shift", (-2500, -1500, GROUND), (300, 300, 240), "J13C.2", "", {"to": (-2500, -1500, GROUND), "ripple": ("S3", "S3a")}),
    "TRG_J13C_Roof1": ("objective", (-2500, -1500, GROUND), (200, 200, 240), "J13C.3", "", {}),
    "TRG_J13C_Roof2": ("objective", (-2250, -1250, GROUND), (200, 200, 240), "J13C.3", "", {}),
    "TRG_J13C_Roof3": ("objective", (-2000, -1000, GROUND), (200, 200, 240), "J13C.3", "", {}),
    "TRG_J14_March": ("hold", (-1500, 0, GROUND), (400, 400, 240), "J14.1", "Holding the line with the crowd", {"hold": 10.0}),
    "TRG_J14_Manhole": ("objective", (1500, 0, GROUND), (300, 300, 240), "J14.2", "", {}),
    "TRG_J14_Sewer1": ("objective", (0, 0, GROUND), (240, 240, 240), "J14.3", "", {}),
    "TRG_J14_Sewer2": ("objective", (750, 0, GROUND), (240, 240, 240), "J14.3", "", {}),
    "TRG_J14_Sewer3": ("objective", (1500, 0, GROUND), (240, 240, 240), "J14.3", "", {}),
    "TRG_J14_Peek": ("sight", (1500, 0, GROUND), (300, 300, 240), "J14.4", "Timeline Sight: the manhole peek", {"hold": 3.0}),
    "TRG_J15_Tail1": ("objective", (-1500, 500, GROUND), (240, 240, 240), "J15.1", "", {}),
    "TRG_J15_Tail2": ("objective", (-1000, 500, GROUND), (240, 240, 240), "J15.1", "", {}),
    "TRG_J15_Keycard": ("collectible", (-1000, 500, GROUND), (160, 160, 200), "J15.2", "The keycard.", {"mesh": "J_Keycard"}),
    "TRG_J15_Camera": ("stealth", (-1000, -1000, GROUND), (400, 400, 240), "J15.3", "Move only when Ava says the hall is clear", {}),
    "TRG_J15_Ava": ("objective", (-1000, -1000, GROUND), (300, 300, 240), "J15.4", "", {}),
    "TRG_J16_Spider": ("spider", (0, 0, GROUND), (600, 600, 240), "J16.1", "", {"hold": 5.0}),
    "TRG_J16_Elevator": ("elevator", (1000, 0, GROUND), (400, 400, 240), "J16.2", "", {}),
    "TRG_J16_Stairs1": ("objective", (1500, 0, GROUND), (240, 240, 240), "J16.3", "", {}),
    "TRG_J16_Stairs2": ("objective", (2000, 0, GROUND), (240, 240, 240), "J16.3", "", {}),
    "TRG_J17_Confront": ("dialogue", (2500, 0, GROUND), (300, 300, 240), "J17.1", "", {}),
    "TRG_J17_Suicide": ("objective", (2500, 0, GROUND), (300, 300, 240), "J17.2", "", {}),
    "TRG_J17_Portal": ("puzzle", (2500, 0, GROUND), (300, 300, 240), "J17.3", "", {"puzzle": "J17.3"}),
    "TRG_J17_Jump": ("shift", (2500, 0, GROUND), (300, 300, 240), "J17.4", "", {"to": (-2000, 0, GROUND), "ripple": ("S4", "S5")}),
    "TRG_J18_Street": ("objective", (-2000, 0, GROUND), (300, 300, 240), "J18.1", "", {}),
    "TRG_J18_Shop1": ("objective", (-500, 500, GROUND), (200, 200, 240), "J18.2", "", {}),
    "TRG_J18_Shop2": ("objective", (-250, 500, GROUND), (200, 200, 240), "J18.2", "", {}),
    "TRG_J18_Commander": ("stealth", (-500, 500, GROUND), (400, 400, 240), "J18.3", "The Commander questions the cashier", {}),
    "TRG_J19_Ask1": ("objective", (1500, 0, GROUND), (240, 240, 240), "J19.1", "", {}),
    "TRG_J19_Ask2": ("objective", (2000, 0, GROUND), (240, 240, 240), "J19.1", "", {}),
    "TRG_J19_Argue": ("dialogue", (2000, 0, GROUND), (300, 300, 240), "J19.2", "", {}),
    "TRG_J19_Escape1": ("objective", (2250, -250, GROUND), (240, 240, 240), "J19.3", "", {}),
    "TRG_J19_Escape2": ("objective", (2500, -500, GROUND), (240, 240, 240), "J19.3", "", {}),
    "TRG_J19_Library": ("shift", (2500, -500, GROUND), (300, 300, 240), "J19.4", "", {"to": (2500, -500, GROUND)}),
    "TRG_JE_Home": ("objective", (-2000, 0, GROUND), (300, 300, 240), "JE.1", "", {}),
    "TRG_JE_Speech": ("dialogue", (5000, 0, GROUND), (300, 300, 240), "JE.2", "", {"timed": 10.0}),
    "TRG_JE_Ava": ("dialogue", (5000, 0, GROUND), (300, 300, 240), "JE.3", "", {}),
}


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def chapter_beats(chapter):
    return [b for b in BEATS if b["chapter"] == chapter]


def next_beat(chapter, done_ids):
    for b in chapter_beats(chapter):
        if b["id"] not in done_ids:
            return b
    return None
