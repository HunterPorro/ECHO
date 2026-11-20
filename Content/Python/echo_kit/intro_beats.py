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
    {"id": "P02", "chapter": "P", "map": MAP_GALA, "name": "The Speech",
     "script": "p.1 'Throughout the existence of man, we have strived to become better...'",
     "objective": "Give the speech. Hit the beats when the crowd is with you.",
     "trigger": "TRG_P02_Podium", "mechanic": "dialogue: timed prompts (hold to deliver each line)",
     "light_guide": "Rivers key + rim, follow spot; the hall falls dark around the stage",
     "on_start": "Rivers: \"Throughout the existence of man, we have strived to become better...\"",
     "on_done": "Rivers: \"...saving 1.35 million lives.\" The hall erupts.",
     "checkpoint": (5050, -500, 110, 90),
     "companions": {"Isabella": (4200, -1180, 0, 90)}},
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
     "companions": {"Assistant": (1200, -700, 0, -90)}},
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
    {"id": "I02", "chapter": "1", "map": MAP_HOME, "name": "Home Alone",
     "script": "p.3 'She puts her earrings and purses down and hears glass shattering'",
     "objective": "Put your things down. Then listen.",
     "trigger": "TRG_I02_Hallway", "mechanic": "walk; put-down interaction (hold 1 s)",
     "light_guide": "one hallway lamp; the rest of the house is dark",
     "on_start": "Earrings down. Purse down. Then - glass, from the other room.",
     "on_done": "",
     "checkpoint": (400, 0, 0, 90),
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
    {"id": "R02", "chapter": "2", "map": MAP_FUNERAL, "name": "Rainy Funeral",
     "script": "p.4-5 eulogy: 'My wife was my world... Isabella, may you rest in heavenly peace'",
     "objective": "Give the eulogy. Choose what you say about her.",
     "trigger": "TRG_R02_Casket", "mechanic": "dialogue: eulogy choices (tone only)",
     "light_guide": "overcast diffuse light, black umbrellas, white lilies at the casket",
     "on_start": "Rain. Black umbrellas. The chapel in the fog.",
     "on_done": "Rivers: \"I should have been there. I should have never let her convince me to stay.\"",
     "checkpoint": (600, 0, 0, 180),
     "companions": {"Friend": (300, 400, 0, 180)}},
    {"id": "R03", "chapter": "2", "map": MAP_HOME, "name": "The Board",
     "script": "p.5-6 investigation board, CCTV on the news, 'tip-444-5214'",
     "objective": "Link the evidence. Find who did this.",
     "trigger": "TRG_R03_Board", "mechanic": "deduction: connect CCTV stills to suspects (3 links, any order)",
     "light_guide": "garage work-lamp; the board is the brightest thing in the room",
     "on_start": "News 11: two men, armed and dangerous. No leads. Yet.",
     "on_done": "The algorithm has them. An address. Tonight.",
     "checkpoint": (1600, -650, 0, 0),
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
     "companions": {"Robber1": (1700, 300, 0, 180), "Robber2": (1700, -300, 0, 180)}},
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
    {"id": "T03", "chapter": "4", "map": MAP_HOME, "name": "Harvard",
     "script": "p.8 Professor Witmore: 'This might work... you got to give yourself time to heal'",
     "objective": "Convince Professor Witmore.",
     "trigger": "TRG_T03_Witmore", "mechanic": "dialogue: timed choices; he agrees, with a warning",
     "light_guide": "lecture-hall windows; the theory on the table between them",
     "on_start": "Professor Witmore: \"I am surprised to see you after so long. I am sorry about your wife.\"",
     "on_done": "Witmore: \"This could work. But tread carefully.\"",
     "checkpoint": (1600, 650, 0, 180),
     "companions": {"Witmore": (1500, 650, 0, 0)}},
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
    {"id": "S02", "chapter": "5", "map": MAP_LAB, "name": "The Objection",
     "script": "p.9 assistant: 'Your wife wouldn't want this... you are not judge, jury, and executioner.'",
     "objective": "Hear her out. Then decide.",
     "trigger": "TRG_S02_Cage", "mechanic": "dialogue: fixed outcome - she is caged, whatever you pick",
     "light_guide": "the glass cage; the crew watches in fear",
     "on_start": "Assistant: \"I will not allow you to do this. I quit.\"",
     "on_done": "Rivers: \"Guards. Detain her.\" No more objections.",
     "checkpoint": (1900, 900, 0, 180),
     "companions": {"Assistant": (1900, 900, 0, 180)}},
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
    "TRG_P02_Podium": ("dialogue", (5050, -500, 210), (300, 300, 240), "P02",
                       "Deliver the speech.", {"hold": "speech"}),
    "TRG_P03_Reveal": ("hold", (5135, -500, 210), (300, 300, 240), "P03",
                      "Pointing at the Echo", {"hold": "reveal"}),
    "TRG_P04_Backstage": ("objective", (1200, -800, 120), (400, 400, 240), "P04", "", {}),
    "TRG_P05_Isabella": ("dialogue", (4200, -1180, 120), (300, 300, 240), "P05",
                        "Talk to Isabella.", {}),
    # Home (ch. 1, 2, 4)
    "TRG_I01_Limo": ("objective", (-200, 0, 120), (600, 400, 240), "I01", "", {}),
    "TRG_I02_Hallway": ("hold", (400, 0, 120), (400, 300, 240), "I02",
                       "Putting your things down", {"hold": "put_down"}),
    "TRG_I03_Ambush": ("stealth", (900, 0, 120), (800, 700, 240), "I03", "Hide.", {}),
    "TRG_R01_Door": ("objective", (0, 0, 120), (300, 300, 240), "R01", "", {}),
    "TRG_R03_Board": ("objective", (1600, -650, 120), (500, 400, 240), "R03",
                     "Link the evidence.", {"puzzle": "board"}),
    "TRG_T01_Tear": ("hold", (1600, -650, 120), (400, 300, 240), "T01",
                    "Tearing the photo", {"hold": "tear"}),
    "TRG_T02_Whiteboard": ("objective", (1700, -650, 120), (400, 300, 240), "T02",
                          "Work the formula.", {"puzzle": "formula"}),
    "TRG_T03_Witmore": ("dialogue", (1600, 650, 120), (400, 300, 240), "T03",
                       "Convince Witmore.", {}),
    "TRG_L01_News": ("lore", (900, 650, 120), (300, 300, 240), None,
                    "News 11: 'Billionaire Isabella Rivers is now confirmed to have been killed "
                    "by two perpetrators... tip-444-5214.'", {}),
    "TRG_C01_Photo": ("collectible", (1500, -650, 150), (150, 150, 200), None,
                     "ECHO: a photo of Isabella and Rivers, from before the gala. "
                     "Only Josh can see what this used to mean.", {"mesh": "Intro_Photo"}),
    # Funeral (ch. 2)
    "TRG_R02_Casket": ("dialogue", (0, 0, 120), (400, 400, 240), "R02",
                      "Give the eulogy.", {}),
    "TRG_L02_Ledger": ("lore", (600, -400, 120), (300, 300, 240), None,
                      "LAKEMONT LEDGER: the funeral notice. 'Isabella Rivers, beloved wife, "
                      "taken too soon.'", {}),
    "TRG_C02_Lilies": ("collectible", (0, 0, 150), (150, 150, 200), None,
                      "ECHO: white lilies from the casket. They were her favourite.", {"mesh": "Intro_Lilies"}),
    # Killers' house (ch. 3)
    "TRG_A01_Street": ("objective", (200, 0, 120), (400, 300, 240), "A01", "", {}),
    "TRG_A02_LivingRoom": ("stealth", (1600, 0, 120), (600, 600, 240), "A02", "Stay quiet.", {}),
    "TRG_A03_Shot": ("hold", (1600, 0, 120), (300, 300, 240), "A03",
                    "Aiming...", {"hold": "shoot"}),
    "TRG_A04_Candle": ("objective", (1900, 500, 120), (400, 400, 240), "A04",
                      "Casings. Gasoline. Stove. Candle.", {"checklist": "cover_up"}),
    # Lab (ch. 5)
    "TRG_S01_Ring": ("objective", (1200, 0, 120), (800, 800, 240), "S01",
                    "Build the machine.", {"checklist": "build_lab"}),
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
