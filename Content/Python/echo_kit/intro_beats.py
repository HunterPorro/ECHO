"""Intro (chapters P, 1-5, script pp. 1-10) - the playable beat chart as DATA.

No `unreal` import: the intro level builders (intro_levels.py), the
Play-In-Editor director (intro_runtime.py), the offline tools and
Docs/intro-plan.md all read this. It mirrors trial1_beats.py on purpose, so
the same director patterns apply.

Structure (design doc ch. 8, Hunter's Nov 20 call: intro FIRST, story-first,
Uncharted-style, not cutscene-only):
    P  The Unveiling   Rivers, L_Prologue_Gala (already built, gala.py)
    1  The Ride Home   Isabella, L_Intro_RiversHome (greybox v0.1)
    2  Rain            Rivers, L_Intro_RiversHome + L_Intro_Funeral (greybox v0.1)
    3  The Algorithm   Rivers, L_Intro_KillersHouse (greybox v0.1)
    4  Paper           Rivers, L_Intro_RiversHome (garage) + Harvard (dialogue room)
    5  Project Isabella Rivers, L_Intro_Lab (greybox v0.1) -> hands off to Trial 1 (ch. 6)

Fixed outcomes (script): Isabella cannot be saved in ch. 1, the assistant is
caged in ch. 5, Rivers kills the robbers in ch. 3. Dialogue choices change
tone / crowd reaction / what Rivers says - never those outcomes. That is the
same "fixed points" rule as the timeline system (timeline.py).

Map grids (cm, v0.1 greybox - see Docs/intro-plan.md for the room layouts).
All new maps are small, wide-linear rooms, not open worlds. Floor z = 0.
    L_Intro_RiversHome:   house X -400..2000, Y -1000..1000.
                          front door (0,0), hallway (400,0), living room (900,0),
                          kitchen (900,650), garage/board (1600,-650),
                          bedroom (900,-650), Harvard dialogue room (1600,650).
    L_Intro_Funeral:      cemetery X -2000..1600, Y -1200..1200.
                          chapel (-1800,0), casket (0,0), path / PlayerStart (1200,0).
    L_Intro_KillersHouse: street X -600..2400, Y -1000..1000.
                          front (1200,0), living room / TV (1600,0),
                          kitchen (1900,500), back door (1200,-700).
    L_Intro_Lab:          lab X -200..2600, Y -1200..1200.
                          control desk (500,900), ring / portal (1200,0),
                          glass cage (1900,900), file wall / big screen (2100,0).
    L_Prologue_Gala:      gala.py grid (+X street -> facade X=0 -> hall
                          0..6000 -> stage 4700..6000, Y -2000..2000).

Trigger kinds (same as Trial 1, plus two intro ones):
    hold        stand inside for HOLD seconds -> completes the beat
    objective   enter -> completes the beat (only when it is the current beat)
    lore        optional read; any time
    collectible optional pickup; any time, once
    dialogue    timed choice prompt; any option completes the beat, the choice
                is recorded in STATE["choices"] and changes the next line
    stealth     noise / hide zones, as in Trial 1 (ch. 1 and ch. 3)
    shift       a small ripple / portal test (ch. 5 only, cinematic stub)
"""

# Maps
MAP_GALA = "L_Prologue_Gala"
MAP_HOME = "L_Intro_RiversHome"
MAP_FUNERAL = "L_Intro_Funeral"
MAP_KILLERS = "L_Intro_KillersHouse"
MAP_LAB = "L_Intro_Lab"

CAPSULE_Z = 97.0

# Map bounds (min_x, max_x, min_y, max_y, floor_z) - the offline walk test
# and intro_levels.py both read these; a trigger outside its map's bounds
# is a data bug, not a level bug.
MAP_BOUNDS = {
    MAP_GALA: (-2600, 6200, -2000, 2000, 0),
    MAP_HOME: (-400, 2000, -1000, 1000, 0),
    MAP_FUNERAL: (-2000, 1600, -1200, 1200, 0),
    MAP_KILLERS: (-600, 2400, -1000, 1000, 0),
    MAP_LAB: (-200, 2600, -1200, 1200, 0),
}

# Named marks (TargetPoints) per map: (x, y, floor z, yaw).
MARKS = {
    MAP_HOME: {
        "FrontDoor": (0, 0, 0, 90),
        "Hallway": (400, 0, 0, 90),
        "LivingRoom": (900, 0, 0, 180),
        "Kitchen": (900, 650, 0, 180),
        "GarageBoard": (1600, -650, 0, 0),
        "Bedroom": (900, -650, 0, 0),
        "HarvardRoom": (1600, 650, 0, 180),
        "PlayerStart": (-300, 0, 0, 90),
    },
    MAP_FUNERAL: {
        "Chapel": (-1800, 0, 0, 90),
        "Casket": (0, 0, 0, 180),
        "Mourners": (300, 400, 0, 180),
        "PlayerStart": (1200, 0, 0, 180),
    },
    MAP_KILLERS: {
        "Street": (0, 0, 0, 90),
        "FrontDoor": (1200, 0, 0, 90),
        "LivingRoomTV": (1600, 0, 0, 90),
        "Kitchen": (1900, 500, 0, 180),
        "BackDoor": (1200, -700, 0, -90),
        "PlayerStart": (-400, 0, 0, 90),
    },
    MAP_LAB: {
        "ControlDesk": (500, 900, 0, 0),
        "Ring": (1200, 0, 0, 90),
        "GlassCage": (1900, 900, 0, 180),
        "FileWall": (2100, 0, 0, 180),
        "Portal": (1200, 0, 0, 90),
        "PlayerStart": (-100, 900, 0, 0),
    },
}

# Critical-path waypoints per map, for the offline capsule walk test.
ROUTES = {
    MAP_HOME: [(-300, 0), (0, 0), (400, 0), (900, 0), (900, 650),
               (900, 0), (1600, -650), (1600, 650)],
    MAP_FUNERAL: [(1200, 0), (600, 0), (0, 0), (-1800, 0)],
    MAP_KILLERS: [(-400, 0), (0, 0), (1200, 0), (1600, 0), (1900, 500)],
    MAP_LAB: [(-100, 900), (500, 900), (1200, 0), (1900, 900), (2100, 0), (1200, 0)],
}

# ----------------------------------------------------------------------------------------- beats
# checkpoint: where a failed beat restarts (x, y, floor z, yaw).
# companions: where named NPCs stand while the beat is current.
BEATS = [
    # ---- P. The Unveiling (Rivers, gala) ----
    {"id": "P01", "chapter": "P", "map": MAP_GALA, "name": "Red Carpet",
     "script": "p.1 'walks down a red carpet waving to the guests'",
     "objective": "Walk the red carpet into the hall.",
     "trigger": "TRG_P01_EnterHall", "mechanic": "walk; cameras flash as you pass the press pit",
     "light_guide": "sodium street lamps outside, warm canopy glow at the door",
     "on_start": "Gala Hall, Rivers Industries, 7 PM. Three million people are about to watch you.",
     "on_done": "The hall goes quiet as you reach the stage.",
     "checkpoint": (-2000, 0, 0, 90),
     "companions": {"Assistant": (600, -800, 0, 180)}},
    {"id": "P01a", "chapter": "P", "map": MAP_GALA, "name": "The Press Pit",
     "script": "p.1 the gala crowd, press and board (expanded)",
     "objective": "Walk past the press pit. They are already shouting questions.",
     "trigger": "TRG_P01a_PressPit", "mechanic": "walk; overheard press / board talk",
     "light_guide": "camera flashes in the pit; the hall glow behind you",
     "on_start": "Mara Voss, Lakemont Ledger: \"Dr. Rivers — is it safe?\" Ellis Marlow, board chair, steps in before you can answer.",
     "on_done": "Marlow: \"Save it for the stage.\" The cameras keep flashing.",
     "checkpoint": (1200, 1200, 0, 90),
     "companions": {"Press": (1200, 1400, 0, 180), "BoardChair": (1400, 1200, 0, 180)}},
    {"id": "P02", "chapter": "P", "map": MAP_GALA, "name": "The Speech",
     "script": "p.1 'Throughout the existence of man, we have strived to become better...'",
     "objective": "Give the speech. Hit the beats when the crowd is with you.",
     "trigger": "TRG_P02_Podium", "mechanic": "dialogue: timed prompts (hold to deliver each line)",
     "light_guide": "Rivers key + rim, follow spot; the hall falls dark around the stage",
     "on_start": "Rivers: \"Throughout the existence of man, we have strived to become better...\"",
     "on_done": "Rivers: \"...saving 1.35 million lives.\" The hall erupts.",
     "checkpoint": (5050, -500, 110, 90),
     "companions": {"Isabella": (4200, -1180, 0, 90)}},
    {"id": "P02a", "chapter": "P", "map": MAP_GALA, "name": "The Board Table",
     "script": "p.1-2 the board wants the release date (expanded)",
     "objective": "Marlow corners you off-stage. Give him an answer.",
     "trigger": "TRG_P02a_Board", "mechanic": "dialogue: announce the release now, or hold for review (sets a flag the board meeting reads)",
     "light_guide": "warm practicals off-stage; the stage glow behind you",
     "on_start": "Marlow, low: \"The orders are in. Tell me we announce the full release tomorrow.\"",
     "on_done": "Marlow nods. The board will remember what you said.",
     "checkpoint": (4500, 800, 0, 90),
     "companions": {"BoardChair": (4500, 1000, 0, 180)}},
    {"id": "P03", "chapter": "P", "map": MAP_GALA, "name": "The Reveal",
     "script": "p.1 'I introduce to you the world's first fully automated car, the Echo'",
     "objective": "Point at the car. Unveil the Echo.",
     "trigger": "TRG_P03_Reveal", "mechanic": "hold (2 s) to point; the cover lifts (LS_Prologue_Unveiling)",
     "light_guide": "car spots ramp up; the turntable turns; the LED wall reads ECHO",
     "on_start": "Rivers: \"I introduce to you... the Echo.\"",
     "on_done": "Three million orders in less than an hour. (The assistant will tell you that next.)",
     "checkpoint": (5135, -500, 110, 90),
     "companions": {"Isabella": (4200, -1180, 0, 90)}},
    {"id": "P04", "chapter": "P", "map": MAP_GALA, "name": "Backstage",
     "script": "p.2 'Great job out there, we already have three million orders in less than an hour.'",
     "objective": "Walk the red carpet with the assistant. Set the board meeting.",
     "trigger": "TRG_P04_Backstage", "mechanic": "walk-and-talk; dialogue choice: announce tomorrow, or wait",
     "light_guide": "warm practicals backstage; the hall glow behind you",
     "on_start": "Assistant: \"Great job out there. Three million orders in less than an hour.\"",
     "on_done": "Assistant: \"Board meeting tomorrow, to announce the full release. Done.\"",
     "checkpoint": (1200, -800, 0, -90),
     "companions": {"Assistant": (1200, -700, 0, -90)},
     # P02a's pick is read here: if Rivers already promised the release,
     # this walk-and-talk is the follow-through, not the decision.
     "reads_flags": ["board_announce_now", "board_hold_release"]},
    {"id": "P05", "chapter": "P", "map": MAP_GALA, "name": "Isabella",
     "script": "p.2 'So what did you think about my speech, I wrote it myself' / 'I could tell' (coughs)",
     "objective": "Talk to Isabella. She is sick. She wants you to stay.",
     "trigger": "TRG_P05_Isabella", "mechanic": "dialogue: two choices, both end with her taking the limo alone",
     "light_guide": "Isabella key, warm; the crowd bokeh behind her",
     "on_start": "Isabella (coughing): \"I could tell.\"",
     "on_done": "Isabella: \"Go out there and show the world the man I fell in love with.\"",
     "checkpoint": (4200, -1180, 0, 90),
     "companions": {"Isabella": (4200, -1180, 0, 90)}},
    # ---- 1. The Ride Home (Isabella) ----
    {"id": "I01", "chapter": "1", "map": MAP_HOME, "name": "The Limo",
     "script": "p.3 'Goes into a limo... looking out the window'",
     "objective": "Ride home. Look out at Lakemont.",
     "trigger": "TRG_I01_Limo", "mechanic": "passenger: look around (camera), no driving",
     "light_guide": "city lights through the window; the limo interior is warm and dim",
     "on_start": "Isabella rides home alone. The gala glows behind her.",
     "on_done": "The limo pulls up. The house is dark.",
     "checkpoint": (-300, 0, 0, 90),
     "companions": {}},
    {"id": "I01a", "chapter": "1", "map": MAP_HOME, "name": "The Driver's Warning",
     "script": "p.3 the ride home (expanded): someone followed the limo",
     "objective": "Eddie the driver saw something. Decide what to do with it.",
     "trigger": "TRG_I01a_Driver", "mechanic": "dialogue: tell Rivers, or dismiss it (sets a flag the investigation reads)",
     "light_guide": "city lights through the window; the limo interior is warm and dim",
     "on_start": "Eddie, eyes on the mirror: \"Ma'am — a grey sedan. Two blocks back, since the gala.\"",
     "on_done": "Isabella looks back. The street behind them is empty.",
     "checkpoint": (100, 0, 0, 90),
     "companions": {"Driver": (-200, 200, 0, 90)}},
    {"id": "I02", "chapter": "1", "map": MAP_HOME, "name": "Home Alone",
     "script": "p.3 'She puts her earrings and purses down and hears glass shattering'",
     "objective": "Put your things down. Then listen.",
     "trigger": "TRG_I02_Hallway", "mechanic": "walk; put-down interaction (hold 1 s)",
     "light_guide": "one hallway lamp; the rest of the house is dark",
     "on_start": "Earrings down. Purse down. Then - glass, from the other room.",
     "on_done": "",
     "checkpoint": (400, 0, 0, 90),
     "companions": {}},
    {"id": "I02a", "chapter": "1", "map": MAP_HOME, "name": "The Heels",
     "script": "p.3 'takes off her heels, uses one as a weapon' (expanded)",
     "objective": "Take your heels off. Keep one in your hand.",
     "trigger": "TRG_I02a_Heels", "mechanic": "hold (2 s) to slip the heels off by the door",
     "light_guide": "one hallway lamp; the heels catch it",
     "on_start": "Heels off by the door. One stays in her hand.",
     "on_done": "A heel is a weapon, if it has to be.",
     "checkpoint": (600, 200, 0, 90),
     "companions": {}},
    {"id": "I03", "chapter": "1", "map": MAP_HOME, "name": "Glass",
     "script": "p.3-4 'takes off her heels, uses one as a weapon... She saw us. KILL HER.'",
     "objective": "Hide. Survive as long as you can.",
     "trigger": "TRG_I03_Ambush", "mechanic": "stealth: hide spots, heel strike (hold); scripted loss - you cannot win this",
     "light_guide": "cold window light; the robbers' torch beams sweep the hall",
     "on_start": "Hide. Do not let them see you.",
     "on_done": "Isabella is shot. The house goes quiet. (This cannot be changed. Not yet.)",
     "checkpoint": (900, 0, 0, 180),
     "companions": {"Robber1": (1200, 300, 0, 180), "Robber2": (1200, -300, 0, 180)}},
    # ---- 2. Rain (Rivers) ----
    {"id": "R01", "chapter": "2", "map": MAP_HOME, "name": "11 PM",
     "script": "p.4 'Honey, I wish you were there... (looks down and sees her on the ground)'",
     "objective": "Come home. Open the door.",
     "trigger": "TRG_R01_Door", "mechanic": "walk; the door opens on a fixed beat",
     "light_guide": "rain on the windows; the hallway lamp is still on",
     "on_start": "11 PM. Rivers: \"Honey, I wish you were there, the rest of the night was amazing.\"",
     "on_done": "He finds her. He goes to his knees.",
     "checkpoint": (-300, 0, 0, 90),
     "companions": {}},
    {"id": "R01a", "chapter": "2", "map": MAP_HOME, "name": "The Call",
     "script": "p.4-5 the police, that night (expanded)",
     "objective": "Call Detective Okafor. Decide how much to tell him.",
     "trigger": "TRG_R01a_Phone", "mechanic": "dialogue: tell him everything, or just the basics (sets a flag the killers' house reads)",
     "light_guide": "the hallway lamp; rain on the windows",
     "on_start": "Rivers, on the hallway phone: \"Detective Okafor? It's Rivers. She's — she's gone.\"",
     "on_done": "Okafor: \"Don't touch anything. I'm sending a car.\"",
     "checkpoint": (400, 300, 0, 90),
     "companions": {}},
    {"id": "R02", "chapter": "2", "map": MAP_FUNERAL, "name": "Rainy Funeral",
     "script": "p.4-5 eulogy: 'My wife was my world... Isabella, may you rest in heavenly peace'",
     "objective": "Give the eulogy. Choose what you say about her.",
     "trigger": "TRG_R02_Casket", "mechanic": "dialogue: eulogy choices (tone only)",
     "light_guide": "overcast diffuse light, black umbrellas, white lilies at the casket",
     "on_start": "Rain. Black umbrellas. The chapel in the fog.",
     "on_done": "Rivers: \"I should have been there. I should have never let her convince me to stay.\"",
     "checkpoint": (600, 0, 0, 180),
     "companions": {"Friend": (300, 400, 0, 180)}},
    {"id": "R02a", "chapter": "2", "map": MAP_FUNERAL, "name": "The Mourners",
     "script": "p.4-5 the funeral crowd (expanded)",
     "objective": "Walk the cemetery path. Aunt Celia is waiting.",
     "trigger": "TRG_R02a_Mourners", "mechanic": "dialogue: promise justice, or promise to remember her (sets a flag the assistant's objection reads)",
     "light_guide": "overcast diffuse light, black umbrellas, white lilies",
     "on_start": "Aunt Celia, holding an umbrella over both of you: \"She loved you, you know. Even when you worked too much.\"",
     "on_done": "Celia: \"Then do what you have to. But come back to us.\"",
     "checkpoint": (600, 400, 0, 180),
     "companions": {"AuntCelia": (600, 600, 0, 180)}},
    {"id": "R03", "chapter": "2", "map": MAP_HOME, "name": "The Board",
     "script": "p.5-6 investigation board, CCTV on the news, 'tip-444-5214'",
     "objective": "Link the evidence. Find who did this.",
     "trigger": "TRG_R03_Board", "mechanic": "deduction: connect CCTV stills to suspects (3 links, any order)",
     "light_guide": "garage work-lamp; the board is the brightest thing in the room",
     "on_start": "News 11: two men, armed and dangerous. No leads. Yet.",
     "on_done": "The algorithm has them. An address. Tonight.",
     "checkpoint": (1600, -650, 0, 0),
     "companions": {},
     # I01a's pick is read here: if Eddie's warning was passed on, the
     # grey sedan is one more thread on the board.
     "reads_flags": ["driver_warned", "driver_dismissed"]},
    {"id": "R03a", "chapter": "2", "map": MAP_HOME, "name": "The Tip Line",
     "script": "p.5-6 'tip-444-5214' (expanded): the calls come in",
     "objective": "Link each tip-line caller to what they saw.",
     "trigger": "TRG_R03a_TipLine", "mechanic": "deduction: connect 3 callers to what they saw (3 links, any order)",
     "light_guide": "garage work-lamp; the board is the brightest thing in the room",
     "on_start": "The tip line rang all night. Three callers. Three pieces that fit.",
     "on_done": "The sedan, the gloves, the propped gate. They cased her. It was never random.",
     "checkpoint": (1700, -650, 0, 0),
     "companions": {}},
    # ---- 3. The Algorithm (Rivers) ----
    {"id": "A01", "chapter": "3", "map": MAP_KILLERS, "name": "Night Drive",
     "script": "p.6 'he takes the same gun... puts on plastic gloves'",
     "objective": "Drive to their house. Do not be seen.",
     "trigger": "TRG_A01_Street", "mechanic": "drive (chapter-specific, like the convoy); park down the street",
     "light_guide": "headlights in the rain; the house is dark except for the TV",
     "on_start": "Gloves on. Gun in the glove box. Drive.",
     "on_done": "Parked. The TV is on inside.",
     "checkpoint": (-400, 0, 0, 90),
     "companions": {}},
    {"id": "A02", "chapter": "3", "map": MAP_KILLERS, "name": "Sneak In",
     "script": "p.6-7 'sneaks into the house through the driveway... through a partially ajar door'",
     "objective": "Get inside without being heard.",
     "trigger": "TRG_A02_LivingRoom", "mechanic": "stealth: noise / hide, as in Trial 1",
     "light_guide": "TV-blue flicker; the hallway is dark",
     "on_start": "Around the side. The back door is ajar.",
     "on_done": "Inside. They are watching TV.",
     "checkpoint": (1200, 0, 0, 90),
     "companions": {"Robber1": (1700, 300, 0, 180), "Robber2": (1700, -300, 0, 180)},
     # R01a's pick is read here: if Rivers told Okafor everything, a
     # patrol car passes the house while he is inside.
     "reads_flags": ["police_told", "police_held_back"]},
    {"id": "A02a", "chapter": "3", "map": MAP_KILLERS, "name": "The Back Window",
     "script": "p.6-7 the house, seen first (expanded)",
     "objective": "Look through the back window before you go in.",
     "trigger": "TRG_A02a_Window", "mechanic": "walk; the stash is on the table (collectible nearby)",
     "light_guide": "TV-blue flicker; the window frames the cash on the table",
     "on_start": "Through the back window: cash on the table, a gun on the couch. They are not afraid of anyone.",
     "on_done": "Now you know what they are.",
     "checkpoint": (1300, -700, 0, -90),
     "companions": {}},
    {"id": "A03", "chapter": "3", "map": MAP_KILLERS, "name": "The Shooting",
     "script": "p.7 'he walks over, aims his gun, shaking, and shoots them three times'",
     "objective": "Do it.",
     "trigger": "TRG_A03_Shot", "mechanic": "forced, shaky aim (hold); fixed outcome",
     "light_guide": "TV light on shaking hands",
     "on_start": "Rivers' hands shake. Three shots.",
     "on_done": "It did not fulfil his grief. It did nothing.",
     "checkpoint": (1600, 0, 0, 90),
     "companions": {}},
    {"id": "A04", "chapter": "3", "map": MAP_KILLERS, "name": "Cover-Up",
     "script": "p.7 'pockets the casings, pours gasoline, turns on the gas stove, lights a candle'",
     "objective": "Leave nothing. Casings, gasoline, stove, candle.",
     "trigger": "TRG_A04_Candle", "mechanic": "checklist: 4 interactions, any order (mirrors Trial 1 B10)",
     "light_guide": "the candle, then the gas hiss",
     "on_start": "Casings in the pocket. Gasoline on the bodies.",
     "on_done": "The candle is lit. Walk out. Do not look back.",
     "checkpoint": (1900, 500, 0, 180),
     "companions": {}},
    # ---- 4. Paper (Rivers) ----
    {"id": "T01", "chapter": "4", "map": MAP_HOME, "name": "Time Is Like Paper",
     "script": "p.7-8 'he tears the picture of the killer and realizes that time is like paper'",
     "objective": "Tear the photo. See it.",
     "trigger": "TRG_T01_Tear", "mechanic": "hold (2 s); the tear effect (paper-tear ripple, first use)",
     "light_guide": "the work-lamp; the torn edge glows",
     "on_start": "Rivers: \"Holy SHIT. I DID IT.\"",
     "on_done": "Time can be torn. And changed.",
     "checkpoint": (1600, -650, 0, 0),
     "companions": {}},
    {"id": "T02", "chapter": "4", "map": MAP_HOME, "name": "The Formula",
     "script": "p.8 whiteboard, frantic formula",
     "objective": "Work the formula. Fill the whiteboard.",
     "trigger": "TRG_T02_Whiteboard", "mechanic": "puzzle: place 3 equations in order (deduction, as in R03)",
     "light_guide": "whiteboard glow in the dark garage",
     "on_start": "The whiteboard fills, fast and frantic.",
     "on_done": "A theory. It needs one person to believe it.",
     "checkpoint": (1600, -650, 0, 0),
     "companions": {}},
    {"id": "T02a", "chapter": "4", "map": MAP_HOME, "name": "The Drawer",
     "script": "p.7-8 the tear, proved (expanded)",
     "objective": "Open the drawer. Pick the thing that proves the tear worked.",
     "trigger": "TRG_T02a_Drawer", "mechanic": "deduction: pick the right item from the drawer (one is the proof)",
     "light_guide": "whiteboard glow in the dark garage",
     "on_start": "The drawer holds three things. Only one of them changed when the photo tore.",
     "on_done": "The torn edge glows, faintly, along the tear. It worked. It really worked.",
     "checkpoint": (1500, -500, 0, 0),
     "companions": {}},
    {"id": "T03", "chapter": "4", "map": MAP_HOME, "name": "Harvard",
     "script": "p.8 Professor Witmore: 'This might work... you got to give yourself time to heal'",
     "objective": "Convince Professor Witmore.",
     "trigger": "TRG_T03_Witmore", "mechanic": "dialogue: timed choices; he agrees, with a warning",
     "light_guide": "lecture-hall windows; the theory on the table between them",
     "on_start": "Professor Witmore: \"I am surprised to see you after so long. I am sorry about your wife.\"",
     "on_done": "Witmore: \"This could work. But tread carefully.\"",
     "checkpoint": (1600, 650, 0, 180),
     "companions": {"Witmore": (1500, 650, 0, 0)}},
    {"id": "T03a", "chapter": "4", "map": MAP_HOME, "name": "The Walk to Harvard",
     "script": "p.8 Witmore, after the theory (expanded)",
     "objective": "Walk with Witmore to the window. Hear the cost.",
     "trigger": "TRG_T03a_Walk", "mechanic": "walk-and-talk; Witmore names what the machine will take",
     "light_guide": "lecture-hall windows; the theory on the table between them",
     "on_start": "Witmore walks with you to the window. \"If this works, Rivers — you will not be the same man who comes back.\"",
     "on_done": "Witmore: \"Then build it. And tread carefully.\"",
     "checkpoint": (1900, 650, 0, 180),
     "companions": {"Witmore": (1900, 800, 0, 180)}},
    # ---- 5. Project Isabella (Rivers) ----
    {"id": "S01", "chapter": "5", "map": MAP_LAB, "name": "The Lab",
     "script": "p.8-9 lab, no windows, the first time-travel portal, half-built ring",
     "objective": "Build the machine. No mistakes.",
     "trigger": "TRG_S01_Ring", "mechanic": "walk the lab; 3 build interactions (component, cable, calibration)",
     "light_guide": "blue-white portal core; cranes and server racks in the haze",
     "on_start": "A laboratory with no windows. A ring, half built. Project Isabella.",
     "on_done": "The ring spins. It holds.",
     "checkpoint": (500, 900, 0, 0),
     "companions": {"Assistant": (800, 900, 0, 180)}},
    {"id": "S01a", "chapter": "5", "map": MAP_LAB, "name": "The Crew",
     "script": "p.8-9 the lab crew, before the objection (expanded)",
     "objective": "Brief the crew. Decide what they get to know.",
     "trigger": "TRG_S01a_Crew", "mechanic": "dialogue: tell them the truth, or give them a cover story (sets a flag the objection reads)",
     "light_guide": "blue-white portal core; the crew in its light",
     "on_start": "Priya, at the control desk: \"Boss. What is this machine actually for?\"",
     "on_done": "Owen: \"...Right. Whatever you say, boss.\" The crew goes back to work.",
     "checkpoint": (800, 900, 0, 180),
     "companions": {"Priya": (800, 700, 0, 180), "Owen": (800, 1100, 0, 180)}},
    {"id": "S02", "chapter": "5", "map": MAP_LAB, "name": "The Objection",
     "script": "p.9 assistant: 'Your wife wouldn't want this... you are not judge, jury, and executioner.'",
     "objective": "Hear her out. Then decide.",
     "trigger": "TRG_S02_Cage", "mechanic": "dialogue: fixed outcome - she is caged, whatever you pick",
     "light_guide": "the glass cage; the crew watches in fear",
     "on_start": "Assistant: \"I will not allow you to do this. I quit.\"",
     "on_done": "Rivers: \"Guards. Detain her.\" No more objections.",
     "checkpoint": (1900, 900, 0, 180),
     "companions": {"Assistant": (1900, 900, 0, 180)},
     # R02a's promise and S01a's briefing are read here: the assistant
     # answers the man Rivers has become, not just the plan.
     "reads_flags": ["promise_justice", "promise_remember",
                     "crew_told_truth", "crew_told_cover"]},
    {"id": "S03", "chapter": "5", "map": MAP_LAB, "name": "Choose the Target",
     "script": "p.9-10 'find me someone who was murdered... find me his killer' / John Cortaz, Jan 22, 2010",
     "objective": "Pick the test target. John Cortaz.",
     "trigger": "TRG_S03_File", "mechanic": "deduction: pick the right file (Cortaz) from three",
     "light_guide": "the big screen / hologram TV; the robbery plays on it",
     "on_start": "A low-life criminal named John Cortaz robbed a bodega on January 22, 2010, and killed the owner.",
     "on_done": "Rivers: \"Perfect. We shall initiate Trial 1 tomorrow.\"",
     "checkpoint": (2100, 0, 0, 180),
     "companions": {"Employee": (2000, 300, 0, 180)}},
    {"id": "S04", "chapter": "5", "map": MAP_LAB, "name": "Into Trial 1",
     "script": "p.10 'We shall initiate Trial 1 tomorrow' -> ch. 6, Trial 1",
     "objective": "Suit up. Walk into the portal.",
     "trigger": "TRG_S04_Portal", "mechanic": "shift: the portal opens; walk in to load Trial 1",
     "light_guide": "the portal, blue-white, filling the lab",
     "on_start": "Suits on. Suppressed pistols. Hidden cameras on the caps.",
     "on_done": "TRIAL 1 BEGINS. January 22, 2008.",
     "checkpoint": (1200, 0, 0, 90),
     "companions": {"Tyler": (1000, 300, 0, 90), "John": (1000, -300, 0, 90)}},
]

# ---------------------------------------------------------------------------------------- triggers
# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
TRIGGERS = {
    "TRG_P01_EnterHall": ("objective", (0, 0, 120), (600, 600, 240), "P01", "", {}),
    "TRG_P01a_PressPit": ("objective", (1200, 1200, 120), (400, 400, 240), "P01a",
                         "The press pit. Cameras flashing.", {}),
    "TRG_P02_Podium": ("dialogue", (5050, -500, 210), (300, 300, 240), "P02",
                       "Deliver the speech.", {"hold": "speech"}),
    "TRG_P02a_Board": ("dialogue", (4500, 800, 120), (300, 300, 240), "P02a",
                      "Marlow is waiting off-stage.", {}),
    "TRG_P03_Reveal": ("hold", (5135, -500, 210), (300, 300, 240), "P03",
                      "Pointing at the Echo", {"hold": "reveal"}),
    "TRG_P04_Backstage": ("objective", (1200, -800, 120), (400, 400, 240), "P04", "", {}),
    "TRG_P05_Isabella": ("dialogue", (4200, -1180, 120), (300, 300, 240), "P05",
                        "Talk to Isabella.", {}),
    # Home (ch. 1, 2, 4)
    "TRG_I01_Limo": ("objective", (-200, 0, 120), (600, 400, 240), "I01", "", {}),
    "TRG_I01a_Driver": ("dialogue", (100, 0, 120), (300, 300, 240), "I01a",
                       "Eddie has something to say.", {}),
    "TRG_I02_Hallway": ("hold", (400, 0, 120), (400, 300, 240), "I02",
                       "Putting your things down", {"hold": "put_down"}),
    "TRG_I02a_Heels": ("hold", (600, 200, 120), (300, 300, 240), "I02a",
                      "Slipping the heels off", {"hold": "heels"}),
    "TRG_I03_Ambush": ("stealth", (900, 0, 120), (800, 700, 240), "I03", "Hide.", {}),
    "TRG_R01_Door": ("objective", (0, 0, 120), (300, 300, 240), "R01", "", {}),
    "TRG_R01a_Phone": ("dialogue", (400, 300, 120), (300, 300, 240), "R01a",
                      "Call Detective Okafor.", {}),
    "TRG_R03_Board": ("objective", (1600, -650, 120), (500, 400, 240), "R03",
                     "Link the evidence.", {"puzzle": "board"}),
    "TRG_R03a_TipLine": ("objective", (1700, -650, 120), (400, 300, 240), "R03a",
                        "Link the tip-line callers.", {"puzzle": "tipline"}),
    "TRG_T01_Tear": ("hold", (1600, -650, 120), (400, 300, 240), "T01",
                    "Tearing the photo", {"hold": "tear"}),
    "TRG_T02_Whiteboard": ("objective", (1700, -650, 120), (400, 300, 240), "T02",
                          "Work the formula.", {"puzzle": "formula"}),
    "TRG_T02a_Drawer": ("objective", (1500, -500, 120), (300, 300, 240), "T02a",
                       "Open the drawer.", {"puzzle": "drawer"}),
    "TRG_T03_Witmore": ("dialogue", (1600, 650, 120), (400, 300, 240), "T03",
                       "Convince Witmore.", {}),
    "TRG_T03a_Walk": ("objective", (1900, 650, 120), (300, 300, 240), "T03a", "", {}),
    "TRG_L01_News": ("lore", (900, 650, 120), (300, 300, 240), None,
                    "News 11: 'Billionaire Isabella Rivers is now confirmed to have been killed "
                    "by two perpetrators... tip-444-5214.'", {}),
    "TRG_L03_Voicemail": ("lore", (900, -650, 120), (300, 300, 240), None,
                         "Voicemail, Isabella's voice: 'Call me when the speech is over. "
                         "I love you.'", {}),
    "TRG_C01_Photo": ("collectible", (1500, -650, 150), (150, 150, 200), None,
                     "ECHO: a photo of Isabella and Rivers, from before the gala. "
                     "Only Josh can see what this used to mean.", {"mesh": "Intro_Photo"}),
    # Funeral (ch. 2)
    "TRG_R02_Casket": ("dialogue", (0, 0, 120), (400, 400, 240), "R02",
                      "Give the eulogy.", {}),
    "TRG_R02a_Mourners": ("dialogue", (600, 400, 120), (300, 300, 240), "R02a",
                         "Aunt Celia is waiting.", {}),
    "TRG_L02_Ledger": ("lore", (600, -400, 120), (300, 300, 240), None,
                      "LAKEMONT LEDGER: the funeral notice. 'Isabella Rivers, beloved wife, "
                      "taken too soon.'", {}),
    "TRG_C02_Lilies": ("collectible", (0, 0, 150), (150, 150, 200), None,
                      "ECHO: white lilies from the casket. They were her favourite.", {"mesh": "Intro_Lilies"}),
    # Killers' house (ch. 3)
    "TRG_A01_Street": ("objective", (200, 0, 120), (400, 300, 240), "A01", "", {}),
    "TRG_A02_LivingRoom": ("stealth", (1600, 0, 120), (600, 600, 240), "A02", "Stay quiet.", {}),
    "TRG_A02a_Window": ("objective", (1300, -700, 120), (300, 300, 240), "A02a",
                       "Look through the back window.", {}),
    "TRG_C03_Stash": ("collectible", (1900, 700, 150), (150, 150, 200), None,
                     "ECHO: a roll of cash, banded — the bodega's till money. "
                     "It was never theirs.", {"mesh": "Intro_CashRoll"}),
    "TRG_A03_Shot": ("hold", (1600, 0, 120), (300, 300, 240), "A03",
                    "Aiming...", {"hold": "shoot"}),
    "TRG_A04_Candle": ("objective", (1900, 500, 120), (400, 400, 240), "A04",
                      "Casings. Gasoline. Stove. Candle.", {"checklist": "cover_up"}),
    # Lab (ch. 5)
    "TRG_S01_Ring": ("objective", (1200, 0, 120), (800, 800, 240), "S01",
                    "Build the machine.", {"checklist": "build_lab"}),
    "TRG_S01a_Crew": ("dialogue", (800, 900, 120), (400, 400, 240), "S01a",
                     "Brief the crew.", {}),
    "TRG_S02_Cage": ("dialogue", (1900, 900, 120), (300, 300, 240), "S02",
                    "Hear her out.", {}),
    "TRG_S03_File": ("objective", (2100, 0, 120), (400, 300, 240), "S03",
                    "Pick the target.", {"puzzle": "target"}),
    "TRG_S04_Portal": ("shift", (1200, 0, 120), (600, 600, 240), "S04", "", {}),
}

# Dialogue choices: beat id -> [(choice text, response line, tone tag)]
# Tone only. No choice changes a fixed outcome (see module docstring).
DIALOGUE = {
    "P02": [("Lead with the lives saved", "Rivers: \"...saving 1.35 million lives.\"", "hopeful"),
            ("Lead with the future", "Rivers: \"...a safer future for our children.\"", "hopeful")],
    "P02a": [("Announce the full release tomorrow", "Marlow: \"Tomorrow. The orders won't wait.\"", "announce"),
             ("Hold for a safety review first", "Marlow: \"A review? The market will eat us alive. But — noted.\"", "hold")],
    "I01a": [("\"Tell my husband. Tell him someone followed us.\"", "Eddie: \"I'll tell him myself. First thing.\"", "warn"),
             ("\"It's nothing. Just drive.\"", "Eddie: \"...If you say so, ma'am.\"", "dismiss")],
    "R01a": [("\"Tell them everything. The glass, the heel, all of it.\"", "Detective Okafor: \"We'll need a statement. Come in tomorrow.\"", "open"),
             ("\"Just the basics. I need to think.\"", "Okafor: \"The basics, then. Call me when you're ready.\"", "guarded")],
    "R02a": [("\"I will find who did this.\"", "Celia: \"Then find them. But don't lose yourself doing it.\"", "vow"),
             ("\"She would want me to remember her, not chase this.\"", "Celia: \"She would want you to live. Remember that too.\"", "remember")],
    "S01a": [("\"We are bringing her back. All of you need to know that.\"", "Priya: \"Then we build it right. No shortcuts.\"", "honest"),
             ("\"This is a propulsion test. Nothing more.\"", "Owen: \"...A propulsion test. Sure.\"", "cover")],
    "P04": [("Announce the board meeting tomorrow", "Assistant: \"Tomorrow, then. Full release.\"", "driven"),
            ("Wait a week", "Assistant: \"A week? The orders won't wait. Tomorrow.\"", "driven")],
    "P05": [("\"You look beautiful tonight.\"", "Isabella: \"Flattery. I could tell you wrote it yourself.\"", "tender"),
            ("\"Are you feeling okay? We can leave early.\"", "Isabella: \"Stay. Go show them the man I fell in love with.\"", "tender")],
    "R02": [("\"She was my world.\"", "Rivers: \"She was, and always will be, my inspiration.\"", "grief"),
            ("\"She had such a bright future.\"", "Rivers: \"...stripped away from me in an instant.\"", "grief")],
    "T03": [("Show him the formula", "Witmore: \"This might work... tread carefully.\"", "hope"),
            ("Tell him about Isabella", "Witmore: \"Go home and rest? No. Show me.\"", "hope")],
    "S02": [("Hear her out", "Assistant: \"Your wife wouldn't want this.\"", "cold"),
            ("Cut her off", "Rivers: \"You have NO idea what Isabella wants.\"", "cold")],
}

# Checklist interactions: trigger extra key -> list of interaction labels, any order.
CHECKLISTS = {
    "cover_up": ["Pocket the casings", "Pour the gasoline", "Turn on the gas stove", "Light the candle"],
    "build_lab": ["Seat the ring component", "Run the cables", "Calibrate the portal"],
}


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def beat_index(bid):
    for i, b in enumerate(BEATS):
        if b["id"] == bid:
            return i
    return -1


def beats_for_chapter(chapter):
    return [b for b in BEATS if b["chapter"] == chapter]
