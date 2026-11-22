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
    flash        a Timeline Sight VISION, shown not played (setpieces.py
                 note, ch. 8 Khan): a sight hold with no player input
                 in it. The Khan scene is the only flash — a child
                 killing is never playable, staged, or choosable.
    traversal    a TraversalRun (traversal.py): climb / grab / jump /
                 slide / balance / shimmy / vault / drop along a route.
                 Checklist triggers advance it; a slip resets to the
                 last checkpoint, never a death.
    setpiece     a SetPiece (setpieces.py): scripted destruction, chase
                 camera, slow motion — played as a timed event list.

Ch. 8 (Unit 14) is 11 beats: the Chicago raid, the Khan flash, the
debrief, Rivers waiting, the ambush, Isabella living, the collapse,
plus the leader pressing again and the other timeline. Ch. 10 (Code
Red Convoy) is 11 beats: the wheel, the ram, the gates, the PIT flip,
the defib, the second ram, helicopter cover, revived, plus Rivers'
hand, through the gates and the hit driver. Ch. 11b (Severed Line)
is 8 beats: the
train, the track dissolving, jumping cars, the leap, climbing outside,
the girder walk, the station collapse. 143 beats total across chapters
7-19 + E (75 + 18 Sprint 3 'a' beats + 2 Sprint 5 'a' beats + 12
Sprint 8 'a' beats + 12 Sprint 16 'a' beats + 12 Sprint 25 'a' beats
+ 12 Sprint 35 'a' beats).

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
        "KhanFlat": (2500, -2500, GROUND, 0),
        "ConvoyRoad": (0, -1000, GROUND, 0),
        "Ambulance": (0, -1000, GROUND, 0),
        "Gates": (1500, -1000, GROUND, 0),
        "FireEscape": (-1000, 1500, GROUND, 0),
        "GirderStart": (1250, -2000, GROUND, 0),
        "StationPlatform": (2000, -2000, GROUND, 0),
    },
    MAP_SEWERS: {
        "PlayerStart": (-1500, 0, GROUND, 0),
        "PlanningRoom": (-1500, 0, GROUND, 0),
        "Manhole": (1500, 0, GROUND, 0),
        "SewerJunction": (0, 0, GROUND, 0),
        "SewerPipe": (0, 0, GROUND, 0),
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
        "Scaffold": (750, 0, GROUND, 0),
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


def _b(bid, chapter, name, objective, trigger, mechanic, on_start, on_done, checkpoint,
       reads_flags=()):
    d = {"id": bid, "chapter": chapter, "map": CHAPTERS[chapter][0],
         "name": name, "objective": objective, "trigger": trigger,
         "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
         "checkpoint": checkpoint}
    # A beat that reads a flag set by an earlier beat's dialogue choice
    # (Sprint 3 deepening, same shape as intro_beats / trial1_beats):
    # the flag must be produced by an earlier beat in the same arc —
    # deepen3_validate.py checks the order.
    if reads_flags:
        d["reads_flags"] = list(reads_flags)
    return d


BEATS = [
    # ---- ch. 7 Two Worlds (S1 -> live ripple to S2) ----
    _b("J07.1", "7", "Wake Up",
       "Wake up. First person. The room is wrong.",
       "TRG_J07_Wake", "sight: hold (3 s) — Timeline Sight, first time",
       "You wake up. Your room. Your photos. One of them has no dad in it.",
       "The photos flicker. Dad is there. Dad is not there.",
       (-1500, 1000, GROUND, 0)),
    # Sprint 5 (traversal + puzzles deepening): the textbook — a
    # warm-up for the chalkboard (J09.2). A photo, a textbook and a
    # newspaper, each changed overnight; link each to what it proves.
    _b("J07.1a", "7", "The Textbook",
       "Three things changed overnight — a photo, a textbook, a newspaper. Link each to what it proves.",
       "TRG_J07_Textbook", "puzzle: link 3 changed things to what they prove (D.link)",
       "The room is wrong in three ways. Name each one.",
       "Three links. Home changed, school changed, the day itself changed. You are not imagining it.",
       (-1500, 1000, GROUND, 0)),
    _b("J07.2", "7", "Two Photos",
       "Look at the photos. Both versions are true.",
       "TRG_J07_Photos", "sight: hold (3 s), +3 headache",
       "", "You remember a dad who died. You remember a dad who lived.",
       (-1500, 1000, GROUND, 0)),
    # Sprint 3: grief, in the room — Dad's chair, in both versions.
    _b("J07.2a", "7", "Dad's Chair",
       "Dad's chair. Empty, in one version. Occupied, in the other.",
       "TRG_J07A_Chair", "sight: hold (3 s) — Timeline Sight: Dad's chair, in both versions",
       "Dad's chair. Empty, in one version. Occupied, in the other.",
       "You remember him alive. You remember him dead. Both are true, and neither helps.",
       (-1250, 1000, GROUND, 0)),
    _b("J07.3", "7", "The Billboard",
       "Run to the corner. The billboard is Rivers.",
       "TRG_J07_Billboard", "walk: the street flickers between peace and war",
       "Outside: a billboard of Dr. Rivers. Then a vision of him in the bodega, years ago.",
       "The city is wrong. You can feel it in your teeth.",
       (-500, 2000, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): the first voice
    # that is not yours since the reset. The neighbour sees the same
    # street you do and calls it Tuesday. A real choice — lie, or tell
    # her the truth. The present remembers which one you said.
    _b("J07.3a", "7", "The Neighbour",
       "A neighbour on her step asks if you are all right. What do you tell her?",
       "TRG_J07A_Neighbour", "dialogue: the neighbour — lie, or tell her the truth",
       "A neighbour, on her step. 'You look like you have seen a ghost, honey.'",
       "She goes back inside. The street flickers behind her. You told her something, and the world kept it.",
       (-500, 2000, GROUND, 0)),
    _b("J07.4", "7", "Run",
       "Run to the ruined school. Bombs are falling.",
       "TRG_J07_Run1", "checklist: sprint the alley as the street flickers",
       "Bombs. Tanks. Run.", "The school is a ruin. You pass out inside.",
       (1500, 1500, GROUND, 180)),
    # Josh deepening 4: the survivor in the doorway. A real choice —
    # the truth, or a lie — and the present remembers which one.
    _b("J07.4a", "7", "The Survivor",
       "A man hides in the ruined school doorway. The bombs are still falling. What do you tell him?",
       "TRG_J07A_Survivor", "dialogue: the survivor in the doorway — tell him the truth, or lie",
       "A man, hiding in the school doorway. 'Are the bombs over? Tell me they are over.'",
       "He stays, or he goes. Whatever you told him, he believes it.",
       (1500, 1500, GROUND, 180)),
    _b("J07.5", "7", "The Ripple",
       "The world changes around you. S1 -> S2, live.",
       "TRG_J07_Ripple", "shift: the live ripple, 12 s, +25 headache",
       "The wave comes. The city rewrites itself while you watch.",
       "S2 Fracture. The war is real now.",
       (1500, 1500, GROUND, 180)),
    # Josh deepening 5: the neighbour's door. A real choice —
    # knock back, or let her pass — and the present remembers which.
    _b("J07.5a", "7", "The Neighbour's Door",
       "A neighbour knocks on the ruined school door, looking for her son. Knock back, or let her pass?",
       "TRG_J07B_Neighbour", "dialogue: the neighbour at the door — knock back, or let her pass",
       "A knock. A woman's voice, through the door. 'Is anyone in there? My boy ran this way.'",
       "She goes on, or she stays. Whatever you said, she heard it.",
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
    # The Khan scene is a FLASH, not a playable beat: Timeline Sight
    # shows the squad's worst act and the player has no input in it.
    # No child killing is ever playable, staged, or choosable here.
    _b("J08.4", "8", "Khan",
       "A flash. Another flat, another child. You did not choose this.",
       "TRG_J08_Khan", "flash: Timeline Sight vision only — NON-PLAYABLE. "
       "The squad's worst act is shown, never played. No kill input, no choice.",
       "A flash, not a memory you chose. The squad, another flat, another child.",
       "You did not do that. You watched it happen in a vision. It still happened.",
       (2500, -2500, GROUND, 0)),
    _b("J08.5", "8", "Debrief",
       "The squad leader asks what you saw in the flash.",
       "TRG_J08_Debrief", "dialogue: what do you tell the squad leader",
       "The leader watches you. 'You went pale. What did you see?'",
       "You answer. The squad moves on. The war does not wait for what you saw.",
       (2500, -2500, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): the leader presses again, alone.
    # A real choice — tell him about the child in the flash, or stay
    # cold. The present remembers it (ending lens "the_witness").
    _b("J08.5a", "8", "What You Saw, Again",
       "Alone with the leader: he asks again what the flash showed.",
       "TRG_J08A_Saw", "dialogue: the leader presses again — tell him about the child, or stay cold",
       "The leader waits until the others are gone. 'Tell me what you saw. The real version.'",
       "You answer. He does not argue. He just files it away, the way soldiers file things.",
       (2500, -2500, GROUND, 0)),
    _b("J08.6", "8", "Rivers Waits",
       "Rivers is in the dark of his own house, waiting for the burglars.",
       "TRG_J08_RiversWaits", "hold: Rivers waits in the dark (4 s)",
       "The same night, from the other side. Rivers is waiting in the dark.",
       "Footsteps. The door. He does not move yet.",
       (-2500, -1500, GROUND, 90)),
    # Josh deepening 5: Rivers' hands. A real choice — ask what
    # his hands did, or stay silent — and the present remembers which.
    _b("J08.6a", "8", "Rivers' Hands",
       "Rivers waits in the dark. The leader watches him. Ask what his hands did, or stay silent?",
       "TRG_J08B_Hands", "dialogue: the leader, watching Rivers wait — ask what his hands did, or stay silent",
       "The leader nods toward the dark house. 'He is in there, waiting. Ask me what his hands did.'",
       "The leader files your answer away, the way soldiers file things.",
       (-2500, -1500, GROUND, 90)),

    _b("J08.7", "8", "The Ambush",
       "Rivers takes the burglars. Isabella lives.",
       "TRG_J08_Ambush", "combat: staged ambush — Rivers takes the burglars; "
       "Isabella lives. A fixed point, not a choice",
       "", "It is over in seconds. The house is quiet. The timeline holds her this time.",
       (-2500, -1500, GROUND, 90)),
    _b("J08.8", "8", "Isabella Lives",
       "Isabella comes home, takes her medicine, and lives.",
       "TRG_J08_IsabellaLives", "objective: Isabella comes home, takes her medicine, and lives",
       "Headlights in the drive. She comes in, tired, alive.",
       "She is alive. The timeline holds her this time.",
       (-2500, -1500, GROUND, 90)),
    _b("J08.9", "8", "Collapse",
       "Crossing back costs you. The vision ends.",
       "TRG_J08_Collapse", "hold: crossing back costs you — headache +25, you collapse (3 s)",
       "The flat is gone. The house is gone. Your head is splitting.",
       "You wake up in the school. The interlude is over. The war is still real.",
       (-2500, -1500, GROUND, 90)),
    # Sprint 8 (Josh deepening 2): as the vision ends, one last sight —
    # the other version of the night, where Dad is alive and the house
    # is whole. Shown, never playable; the timeline does not move.
    _b("J08.9a", "8", "The Other Timeline",
       "One last sight as the vision ends: the house, whole, Dad alive.",
       "TRG_J08A_Other", "sight: hold (3 s) — the other version of the night, shown not played",
       "The house, whole. Dad, alive, reading in the chair. The other version of the night.",
       "Then it is gone. The school is a ruin again. You remember both versions, and that is the cost.",
       (-2500, -1500, GROUND, 90)),
    # ---- ch. 9 Strangers ----
    _b("J09.1", "9", "Strangers",
       "They do not know you. Prove you know them.",
       "TRG_J09_Persuade", "dialogue: memory persuasion — pick the right personal fact",
       "Dylan, Charlie and Ava. None of them know you. In this timeline Ava is not your girlfriend.",
       "They believe you. Or they believe you enough to listen.",
       (1500, 1500, GROUND, 180)),
    # Sprint 3: the first crack in the trio — Charlie jokes, Dylan
    # snaps, and Josh picks a side. A real choice: the flag is read by
    # the rehearsal beat J11.2a, where Dylan and Charlie remember it.
    _b("J09.1a", "9", "Charlie's Joke Falls Flat",
       "Charlie jokes. Dylan snaps. Whose side are you on?",
       "TRG_J09A_Joke", "dialogue: Charlie jokes, Dylan snaps — whose side are you on",
       "Charlie tries a joke. It falls flat. Dylan snaps at him.",
       "The three of them look at you differently now. You picked a side, and they noticed.",
       (1250, 1500, GROUND, 180)),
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
    # Sprint 3: Ava's half-memory gives her a headache, and Josh holds
    # her hand through it. Her hand remembers his, even if she does not.
    _b("J09.3a", "9", "Ava's Headache",
       "Ava's half-memory gives her a headache. Hold her hand through it.",
       "TRG_J09A_Headache", "sight: hold (3 s) — Ava's half-memory, and the headache it brings",
       "Ava's head splits. She half-remembers you, and it hurts her.",
       "You hold her hand until it passes. She does not remember you yet. But her hand remembers yours.",
       (1500, 1250, GROUND, 180)),
    _b("J09.4", "9", "The Textbook",
       "The textbook changes in your hands. Timeline Sight, again.",
       "TRG_J09_Textbook", "sight: hold (3 s), +3 headache",
       "", "Two histories, one book. You are the only one who can see both.",
       (1500, 1500, GROUND, 180)),
    # Josh deepening 4: Ava wants the old history. Tell her, or keep it.
    _b("J09.4a", "9", "The Changed Page",
       "Ava asks what the book said before it changed. Tell her, or keep it to yourself.",
       "TRG_J09A_Page", "dialogue: Ava and the changed page — tell her the old history, or keep it",
       "Ava, holding the textbook. 'What did it say before? You saw it. Tell me.'",
       "The book is closed. The old history is yours now, or it is shared.",
       (1500, 1500, GROUND, 180)),
    # Josh deepening 5: the radio. A real choice — tell them
    # what the old anthem means, or keep it to yourself.
    _b("J09.4b", "9", "The Radio",
       "Charlie finds a radio that still plays the old world. Tell them what it says, or keep it to yourself?",
       "TRG_J09B_Radio", "dialogue: the radio still plays the old world — tell them, or keep it",
       "Charlie turns the dial. Static, then a voice, then the old anthem, wrong and familiar.",
       "The radio stays on, or goes quiet. Either way, they heard it.",
       (1500, 1500, GROUND, 180)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Captain's Crossing.
    _b("J09.4c", "9", "The Captain's Crossing",
       "The ferry captain's river is not on the Squad's map. Trust the river, or fear it?",
       "TRG_J09C_Captain", "dialogue: the captain's river — trust the river, or call it a trap",
       "Charlie, by the river. 'The captain says the river is not on their map. Is that a way out, or a trap with better views?'",
       "The river keeps moving. You have decided what it is to you.",
       (1500, 1500, GROUND, 180)),

    # ---- ch. 9b Ruins of Riverside (wide-linear hub, S2) ----
    _b("J9B.1", "9b", "Cross Riverside",
       "Cross war-torn Riverside to find Charlie's sewer guide.",
       "TRG_J9B_Survivor1", "checklist: 3 survivors / optional buildings",
       "The district is wide open. Patrols can be avoided or fought.",
       "Three survivors. The guide is close.",
       (0, 0, GROUND, 0)),
    # Sprint 3: stealth variety in the hub — a Death Squad foot patrol
    # works the market, and the sight cone is the puzzle (combat.py
    # Detection, same pattern as the campus and bridge stealth beats).
    _b("J9B.1a", "9b", "The Market Stall",
       "A Death Squad foot patrol works the market. Cross it without being seen.",
       "TRG_J9B_Market", "stealth: cross the market — stay out of the foot patrol's sight cone",
       "A foot patrol, working the market. Stay out of the sight cone.",
       "Past them. The guide is close.",
       (-1000, 1000, GROUND, 0)),
    _b("J9B.2", "9b", "The Guide",
       "Find Charlie's friend, the sewer guide.",
       "TRG_J9B_Guide", "objective: the guide knows the way under the campus",
       "", "He knows the sewers. He has been down there since the war started.",
       (-1000, -1000, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): the guide names his
    # price before he names the way. A real choice — promise him
    # passage out of the city, or promise him medicine for his people.
    # The present remembers what you offered (ending lens "the_price"
    # on the medicine promise).
    _b("J9B.2a", "9b", "The Guide's Price",
       "The guide names his price before he names the way.",
       "TRG_J9BA_Price", "dialogue: the guide's price — promise him passage, or promise him medicine",
       "The guide: 'Everybody wants the sewers. Nobody pays for them. What are you paying with?'",
       "He takes the promise. The sewers are yours — and the promise is his.",
       (-1000, -1000, GROUND, 0)),
    _b("J9B.3", "9b", "Echoes of War",
       "Find 3 echoes in the ruins (Timeline Sight).",
       "TRG_J9B_Echo1", "checklist: 3 echoes, Sight on entry",
       "", "Three moments from the timeline that was, frozen in the rubble.",
       (0, 0, GROUND, 0)),
    # Josh deepening 4: a survivor's letter. Carry it across the
    # district, or leave it where it is.
    _b("J9B.3a", "9b", "The Letter",
       "A survivor asks you to carry a letter across the district. Take it, or leave it.",
       "TRG_J9BA_Letter", "dialogue: the survivor's letter — carry it, or leave it",
       "A survivor, holding a folded letter. 'My sister. Across the district. Will you carry it?'",
       "The letter is in your pocket, or it is not. The district is still ahead.",
       (0, 0, GROUND, 0)),
    # Josh deepening 5: the shelter list. A real choice — carry
    # it across the district, or leave it with the people who wrote it.
    _b("J9B.3b", "9b", "The Shelter List",
       "A survivor hands Dylan a list of names at the shelter. Carry it across the district, or leave it with them?",
       "TRG_J9BB_Shelter", "dialogue: the shelter list — carry it across the district, or leave it",
       "A folded list, shelter names in pencil. 'If you are going that way, carry it. If not, leave it.'",
       "The list travels, or it stays. Either way, the names are real.",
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
    # Sprint 3: in the ambulance, Rivers grabs Josh's wrist — the car,
    # or the man. What Josh promises is tone-only; the grip loosens
    # either way, and the defib keeps beating.
    _b("J10.3a", "10", "Rivers' Hand",
       "In the ambulance, Rivers grabs your wrist. What do you promise him?",
       "TRG_J10A_Hand", "dialogue: Rivers grabs your wrist — promise him the car, or promise him",
       "Rivers grabs your wrist. His grip is stronger than a dying man's should be.",
       "His hand falls away. The defib keeps beating.",
       (1500, -1000, GROUND, 0)),
    _b("J10.4", "10", "PIT Flip",
       "The escort car tries the same move. PIT it — slow motion.",
       "TRG_J10_PIT", "combat: the escort's gunner fires — clear him, then PIT, slow motion",
       "The escort pulls alongside, gunner up. You have one move.",
       "The car flips, slow motion. The convoy keeps moving.",
       (750, -1000, GROUND, 0)),
    _b("J10.5", "10", "Defib",
       "Rivers' eyes open. The ceiling of the ambulance is blurred.",
       "TRG_J10_Defib", "hold: Rivers' blurry first-person view — defib beats, vision 0.2 to 1.0 (5 s)",
       "Rivers' eyes open. The ceiling of the ambulance is blurred. The defib charges.",
       "Clear. His vision steadies. He is still here.",
       (1000, -1000, GROUND, 0)),
    _b("J10.6", "10", "Second Ram",
       "A second German car tries the same move. Clear the wave.",
       "TRG_J10_Ram2", "combat: a second German car tries the same move — clear the wave (2 enemies)",
       "", "The second car backs off. The road is open again.",
       (1250, -1000, GROUND, 0)),
    _b("J10.7", "10", "Helicopter Cover",
       "The helicopter walks fire ahead of you to the gates.",
       "TRG_J10_Heli", "objective: the helicopter walks fire ahead of you to the gates",
       "The helicopter drops low and walks fire up the road ahead.",
       "The road to the gates is open.",
       (1750, -1000, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): the gates, after
    # the fire — a quiet beat, not a choice. The road is open, the
    # convoy is through, and the driver who was hit is still in the
    # back. The war waits at the gates, not on the road.
    _b("J10.7a", "10", "Through the Gates",
       "The helicopter lifts off. The convoy rolls through the gates.",
       "TRG_J10A_Gates", "objective: drive through the gates, under the smoke",
       "The helicopter lifts off. The smoke clears. The gates are open.",
       "You are through. Rivers is alive, for now. The gates close behind the convoy.",
       (1750, -1000, GROUND, 0)),
    _b("J10.8", "10", "Revived",
       "Rivers wakes. What do you tell him?",
       "TRG_J10_Revived", "dialogue: Rivers wakes — what do you tell him",
       "His eyes open. He looks at you. 'Did we make it?'",
       "He is alive. For now, that is the whole plan.",
       (1500, -1000, GROUND, 0)),
    # Josh deepening 4: the hit driver, in the back. Help the medic,
    # or stay with Rivers.
    _b("J10.8a", "10", "The Driver",
       "The hit driver is in the back, and the medic is working on him. Help, or stay with Rivers.",
       "TRG_J10A_Driver", "dialogue: the hit driver — help the medic, or stay with Rivers",
       "The driver, in the back, bleeding. The medic is working on him, fast.",
       "The driver is still breathing. Rivers is awake. The convoy rolls on.",
       (1500, -1000, GROUND, 0)),
    # Josh deepening 5: the driver's name. A real choice — ask
    # his name, or let him stay a stranger.
    _b("J10.8b", "10", "The Driver's Name",
       "The driver is still breathing, barely. The medic works on him. Ask his name, or let him stay a stranger?",
       "TRG_J10B_Name", "dialogue: the driver, barely breathing — ask his name, or let him stay a stranger",
       "The medic's hands are steady. 'He has a name, kid. Everyone in this truck has a name.'",
       "The driver lives, or he does not. The name stays either way.",
       (1500, -1000, GROUND, 0)),

    # ---- ch. 11 The Plan ----
    _b("J11.1", "11", "The Map",
       "Plan the heist on the school map. Order the sewer steps.",
       "TRG_J11_Map", "puzzle: place the 3 sewer steps in order (D.place)",
       "75+ guards, tanks, anti-air. One way in: the sewers.",
       "The plan is on the map. It looks possible. It is not.",
       (-1500, 0, GROUND, 0)),
    # Sprint 3: the arc's new deduction puzzle — the plan needs a way
    # out, not just a way in. Link each sewer landmark to its exit.
    _b("J11.1a", "11", "The Second Map",
       "The plan needs a way out, not just a way in. Link each sewer landmark to its exit.",
       "TRG_J11A_Exits", "puzzle: link 3 sewer landmarks to their exits (D.link)",
       "Three landmarks. Three exits. The plan has no way out yet.",
       "Three landmarks, three exits. The plan has a way out now, not just a way in.",
       (-1250, 0, GROUND, 0)),
    _b("J11.2", "11", "The Rehearsal",
       "Run the sewer plan as a what-if. It ends when Dylan says it.",
       "TRG_J11_Rehearse1", "checklist: the simulated sewer run, 3 waypoints",
       "A playable rehearsal — the plan, as you imagine it.",
       "\"We forgot the guns.\" The rehearsal ends. The plan needs a distraction.",
       (0, 0, GROUND, 0)),
    # Sprint 3: the rehearsal, again — with the distraction in, and with
    # Dylan and Charlie remembering whose side Josh took in ch. 9
    # (reads sided_dylan_ch9 / backed_charlie_ch9).
    _b("J11.2a", "11", "The Rehearsal, Again",
       "Run it again, with the distraction in. Dylan and Charlie remember what you said on the roof.",
       "TRG_J11A_Rehearse1", "checklist: the rehearsal, again — the distraction, the route, the trust",
       "Again. This time with the distraction. Dylan and Charlie remember what you said on the roof.",
       "It works, this time. Mostly. The plan has a distraction, a route, and three people who trust each other — mostly.",
       (0, 0, GROUND, 0),
       reads_flags=("sided_dylan_ch9", "backed_charlie_ch9")),
    # Sprint 8 (Josh deepening 2): Ava marks the plan herself — the
    # map is hers now, not just Josh's. A real choice: let her mark
    # it, or mark it yourself. The present remembers whose hand held
    # the pencil (read by J16.1b, in the lab).
    _b("J11.2b", "11", "Ava's Map",
       "Ava takes the pencil. The plan is hers to mark now.",
       "TRG_J11A_Map", "dialogue: Ava marks the map — let her, or mark it yourself",
       "Ava takes the pencil from you. 'Move. I know this building better than you do.'",
       "The map is marked. Whose hand held the pencil, the plan remembers.",
       (-1250, 0, GROUND, 0)),
    # Josh deepening 5: the plan's weak spot. A real choice —
    # name it, or trust the plan — and the present remembers which.
    _b("J11.2c", "11", "The Plan's Weak Spot",
       "Ava studies the sewer map. There is a weak spot in the plan, and she knows it. Name it, or trust the plan?",
       "TRG_J11B_Weak", "dialogue: the weak spot in the sewer plan — name it, or trust the plan",
       "Ava taps the map, one junction. 'This is where it breaks. Say it, or do not.'",
       "The plan holds, or it bends. Either way, the map remembers what you said.",
       (-1250, 0, GROUND, 0)),

    _b("J11.3", "11", "The Distraction",
       "Choose the distraction. A protest needs the F.A.R.",
       "TRG_J11_Choose", "dialogue: protest now, or go to the F.A.R. first",
       "", "Choice made. The F.A.R. is the way in.",
       (-1500, 0, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): the march needs a list — every
    # name on it is a person the Squad could take. Who carries it?
    # A real choice; the present remembers whose pocket it was in.
    _b("J11.3a", "11", "The Protesters' Names",
       "The march needs a list of names. Who carries it into the crowd?",
       "TRG_J11A_Names", "dialogue: who carries the list — Ava, or Charlie",
       "A list of names. Every name on it is a person the Squad could take.",
       "The list is in someone's pocket now. The march has its names, and its keeper.",
       (-1500, 0, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): Charlie has a second route — over
    # the roofs, not through the sewers. A real choice; the present
    # remembers which way the crew went in.
    _b("J11.3b", "11", "Charlie's Route",
       "Charlie has a second way in: over the roofs, not through the sewers.",
       "TRG_J11A_Route", "dialogue: Charlie's roof route, or the sewer plan",
       "Charlie: 'The sewers flood. The roofs do not. Just saying.'",
       "The route is chosen. The plan has a way in, and a second way it did not take.",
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
    _b("J11B.5", "11b", "Climb Outside",
       "Climb along the outside of the car while the line collapses.",
       "TRG_J11B_Climb1", "traversal: climb the outside of the car — route train_outside",
       "The train is moving. Your hands are on the outside of it.",
       "Three cars climbed. The station is ahead.",
       (500, -1900, GROUND, 0)),
    _b("J11B.6", "11b", "Girder Walk",
       "The L-train girder. Balance, no handrail, under fire.",
       "TRG_J11B_Girder1", "traversal: the L-train girder — balance, no handrail, under fire — route girder_severed_line",
       "The girder is all that is left of the line. The squad is shooting at it.",
       "You are across. The girder holds. For now.",
       (1500, -2000, GROUND, 0)),
    _b("J11B.7", "11b", "Station Collapse",
       "The station erases behind you. Scripted destruction, chase camera.",
       "TRG_J11B_Collapse", "setpiece: the station erases behind you — scripted destruction, chase camera (4 s)",
       "You land. Behind you, the station starts to tear.",
       "The station is gone. You are on solid ground that was not there a minute ago. S2a.",
       (2000, -2000, GROUND, 0)),
    # Josh deepening 4: an objective beat, not a choice — solid ground
    # that was not there a minute ago.
    _b("J11B.7a", "11b", "The Line Behind You",
       "Cross the line. The station is gone behind you.",
       "TRG_J11BA_Ground", "objective: cross the line, after the station erases",
       "The station is gone behind you. The line is ahead, on the ground.",
       "You cross the line. The station is behind you. S2a is ahead.",
       (2000, -2000, GROUND, 0)),
]

# ---- ch. 12 Recruited (S2 -> S3) ----
BEATS += [
    _b("J12.1", "12", "The Snowy Bridge",
       "Under the snowy bridge, with comms. The van is coming.",
       "TRG_J12_Bridge", "stealth: stay out of the patrol's sight cone",
       "Snow. A bridge. Comms crackle. Dylan whispers to Ava.",
       "The van stops. The doors open.",
       (-1500, -1000, GROUND, 0)),
    # Sprint 3: under the bridge, Dylan whispers about his parents
    # before the van comes. A real choice — ask him to tell you now, or
    # tell him to save it for after — and the flag is read in Miami,
    # ch. 18 (J18.2a), where "after" finally arrives.
    _b("J12.1a", "12", "Dylan's Whisper",
       "Under the bridge, Dylan whispers about his parents. Ask him to tell you, or tell him to save it.",
       "TRG_J12A_Whisper", "dialogue: Dylan whispers about his parents — ask now, or save it for after",
       "Under the bridge. Dylan whispers. About his parents. About the war.",
       "The van stops. The doors open. Whatever he was going to say, it waits.",
       (-1250, -1000, GROUND, 0)),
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
    # Sprint 6 of the second 10 (Josh deepening 3): the warehouse,
    # after the test. A real choice — tell the leader about the rig
    # you stole, or keep it quiet. The present remembers what you
    # shared, and what you held back.
    _b("J12.3a", "12", "The Warehouse, After",
       "The test is done. The leader is watching you. What do you tell her?",
       "TRG_J12A_After", "dialogue: after the test — tell the leader about the rig, or keep it quiet",
       "The warehouse, after. The test is done. The leader is watching you.",
       "Whatever you told her, she files it away. The plan is on, and she knows more than she did.",
       (0, 0, GROUND, 0)),
    # Josh deepening 4: the leader tests your story. Swear on the plan,
    # or on Ava's name. The lens sits on the second option.
    _b("J12.3b", "12", "The Leader's Question",
       "The leader tests your story. Swear on the plan, or swear on Ava's name.",
       "TRG_J12A_Test", "dialogue: the leader's test — swear on the plan, or on Ava's name",
       "The leader: 'You ask me to trust you. Swear on something, kid. Something real.'",
       "You swore. On the plan, or on a person. The leader lets it stand.",
       (0, 0, GROUND, 0)),
    # Josh deepening 5: the warehouse light. A real choice —
    # leave it on, or kill it — and the present remembers which.
    _b("J12.3c", "12", "The Warehouse Light",
       "The warehouse lamp is on, and the snow makes it visible for a mile. Leave it on, or kill it?",
       "TRG_J12B_Light", "dialogue: the warehouse light, visible for a mile — leave it on, or kill it",
       "The leader looks at the lamp. 'Light is a signal, Josh. Ours, or theirs.'",
       "The lamp burns, or it goes dark. The snow keeps the secret either way.",
       (0, 0, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Harbour Clock.
    _b("J12.3d", "12", "The Harbour Clock",
       "The clockmaker sent his key. The harbour clock is the ferry's clock — wind it, or let it stop.",
       "TRG_J12C_Clock", "dialogue: the harbour clock — wind it, or let it stop",
       "The leader holds up a brass key. 'From the harbour clockmaker. His clock is the ferry's clock. Wind it, and the river runs on time.'",
       "The key is wound, or it is pocketed. The ferry leaves either way.",
       (0, 0, GROUND, 0)),

    # ---- ch. 13 Breach (S3) ----
    _b("J13.1", "13", "Doors Blow",
       "The Death Squad blows the doors. Survive and escape.",
       "TRG_J13_Breach", "combat: cover + a firefight wave (3 enemies), smoke",
       "The doors blow in. Smoke. Gunfire. The warehouse is a shooting gallery.",
       "You are through the smoke. The hatch is ahead.",
       (0, 0, GROUND, 0)),
    # Sprint 3: combat variety — a F.A.R. soldier's last stand covers
    # the retreat. Josh gives covering fire (combat.py Firefight, one
    # wave, Josh shooting) while the soldier holds the door.
    _b("J13.1a", "13", "The Last Stand",
       "A F.A.R. soldier holds the door so you can run. Cover him.",
       "TRG_J13A_Stand", "combat: the soldier's last stand — covering fire, one wave (combat.py Firefight)",
       "A soldier, behind a crate, holding the door. 'Go. I will hold them.'",
       "He holds them. You go. The hatch is ahead — and you do not look back.",
       (250, 0, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): a wounded FAR soldier, behind the
    # same crate. Dylan asks his name — because a name is what the
    # memorial will need. A real choice; the present remembers it
    # (ending lens "the_named").
    _b("J13.1b", "13", "The Soldier's Name",
       "A wounded soldier, behind the crate. Dylan asks his name.",
       "TRG_J13A_Name", "dialogue: ask the wounded soldier his name, or tell him to save his breath",
       "A soldier, behind a crate, bleeding. Dylan kneels beside him. 'What is your name?'",
       "He tells you, or he does not. Either way, somebody in this warehouse knows he was here.",
       (250, 0, GROUND, 0)),
    _b("J13.2", "13", "Smoke Escape",
       "Follow the leader through the smoke to the hatch.",
       "TRG_J13_Smoke1", "checklist: 3 waypoints through the smoke, patrols moving",
       "A soldier makes a last stand behind you. Keep moving.",
       "The hatch. The leader is waiting.",
       (500, 500, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): in the smoke, Dylan walks beside
    # you — and remembers what you said on the roof in ch. 9 (reads
    # sided_dylan_ch9 / backed_charlie_ch9, like J11.2a). A real
    # choice: confide in him, or keep it for after.
    _b("J13.2a", "13", "Smoke Talk",
       "In the smoke, Dylan walks beside you. What do you tell him?",
       "TRG_J13A_Smoke", "dialogue: in the smoke with Dylan — confide, or keep it for after",
       "Smoke, and Dylan beside you. He remembers what you said on the roof.",
       "The hatch is ahead. Whatever you said in the smoke, he carries it.",
       (500, 500, GROUND, 0),
       reads_flags=("sided_dylan_ch9", "backed_charlie_ch9")),
    _b("J13.3", "13", "The Knife",
       "The F.A.R. leader holds a knife to your throat. Talk.",
       "TRG_J13_Knife", "dialogue: TIMED 10 s — a wrong answer means failure (retry, not death)",
       "A knife at your throat. One wrong answer and the plan dies here.",
       "He agrees. The plan is on.",
       (500, 500, GROUND, 0)),
    # Sprint 3: after the standoff, the leader asks why he should trust
    # a kid who remembers a world that never was. Tone-only — the knife
    # is away either way, but the question hangs over the plan.
    _b("J13.3a", "13", "The Knife Lowers",
       "The leader asks why he should trust a kid who remembers a world that never was.",
       "TRG_J13A_Trust", "dialogue: the leader — proof, or the crew's trust",
       "The knife is away. The leader watches you. 'Why should I trust a kid who remembers a world that never was?'",
       "The knife is away. The plan is on — and the leader is watching you like a question he has not answered yet.",
       (500, 500, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): the leader gives his name — and
    # asks for yours. A real choice: give yours first, or take his.
    # The present remembers who named themselves first.
    _b("J13.3b", "13", "The Leader's Name",
       "The leader gives his name. He asks for yours.",
       "TRG_J13A_Leader", "dialogue: the leader's name — give yours first, or take his",
       "The leader: 'You know my name now. Fair is fair. What is yours?'",
       "Names, exchanged. The plan has two people in it now, not a kid and a knife.",
       (500, 500, GROUND, 0)),
    # Josh deepening 5: the guard's coffee. A real choice —
    # share it on the wall, or keep watch instead.
    _b("J13.3c", "13", "The Guard's Coffee",
       "Charlie has a stolen thermos of the guards' coffee. Share it on the wall, or keep watch instead?",
       "TRG_J13B_Coffee", "dialogue: the guards' coffee — share it on the wall, or keep watch",
       "Charlie holds up the thermos. 'Stolen from the guard room. Hot. Share it, or keep watch?'",
       "The coffee warms two people, or one person watches. Either way, the night is cold.",
       (500, 500, GROUND, 0)),

    # ---- ch. 13b The Tether (player time travel unlocks) ----
    _b("J13B.1", "13b", "Steal the Rig",
       "Steal the field portal rig back from the scavenger yard.",
       "TRG_J13B_Yard1", "checklist: 3 waypoints, stealth — the yard is watched",
       "The overturned Death Squad car from the ch. 10 convoy. Inside it: a field portal rig.",
       "The rig is in your hands. It hums.",
       (1500, -1000, GROUND, 180)),
    # Sprint 3: Ava and Charlie get the rig working — and Ava's hands
    # shake on the wires. Josh steadies them. Small, and the whole arc
    # is in it: she is the one who makes the impossible thing work.
    _b("J13B.1a", "13b", "Ava's Hands",
       "Ava's hands shake on the rig. Steady them.",
       "TRG_J13B_Hands", "hold (3 s): Ava's hands shake on the rig — steady them",
       "Ava's hands shake on the rig. The wires are small, and her hands will not stop shaking.",
       "You steady her hands. The rig hums. She does not say thank you. She does not have to.",
       (1500, -1000, GROUND, 180)),
    # Sprint 6 of the second 10 (Josh deepening 3): the rig works, but
    # the wires cross — and Ava and Charlie disagree about whose way
    # holds. A real choice — trust Charlie's wiring, or trust Ava's
    # rewire. The present remembers whose hands you trusted.
    _b("J13B.1b", "13b", "Charlie's Wires",
       "The rig hums, but the wires cross. Charlie and Ava disagree about whose way holds.",
       "TRG_J13BA_Wires", "dialogue: the crossed wires — trust Charlie's wiring, or trust Ava's rewire",
       "Charlie: 'My wires hold. They always hold.' Ava, already reaching for them: 'They cross. Let me fix it.'",
       "The wires are settled. The rig hums, steady now. Whose hands fixed it, the crew remembers.",
       (1500, -1000, GROUND, 180)),
    _b("J13B.2", "13b", "Get It Working",
       "Ava and Charlie get the rig working. Player time travel unlocks.",
       "TRG_J13B_Rig", "hold (5 s): calibrate the rig — time travel unlocks on completion",
       "", "TIME TRAVEL UNLOCKED. Anchors A1-A4, A6-A7 are open. A5 (1989 Miami) stays locked until ch. 17.",
       (1500, -1000, GROUND, 180)),
    # Josh deepening 4: before the first anchor jump. Promise to come
    # back, or tell them not to wait up.
    _b("J13B.2a", "13b", "The First Jump",
       "Before the first anchor jump: Ava and Charlie ask if you are sure. Promise to come back, or do not wait up.",
       "TRG_J13BA_Jump", "dialogue: before the first jump — promise to come back, or say do not wait up",
       "Ava and Charlie, by the rig. 'Are you sure? Once you jump, there is no calling back.'",
       "The rig hums. The past is open. You go, or you go with a promise.",
       (1500, -1000, GROUND, 180)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Voice in the Wire.
    _b("J13B.2b", "13b", "The Voice in the Wire",
       "Ava asks what saving Bell's telephone was for — her mother's voice, or the war's.",
       "TRG_J13B_Bell", "dialogue: Bell's telephone — save it for her mother's voice, or for the war",
       "Ava, by the rig. 'We saved the telephone. My mom used to call me on one, in the world I remember. Did we save it for her, or for the war?'",
       "The wire hums. Whatever you saved it for, it is saved.",
       (1500, -1000, GROUND, 180)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Light That Stayed.
    _b("J13B.2c", "13b", "The Light That Stayed",
       "Dylan asks if Edison's bulb matters when the Squad keeps the lights out anyway.",
       "TRG_J13B_Edison", "dialogue: Edison's bulb — the light is the point, or it only shows the dark",
       "Dylan, watching the rig's lamp. 'We saved the light bulb. The Squad still keeps the lights out. What did we actually save?'",
       "The lamp stays on. The dark is still out there, but so is the light.",
       (1500, -1000, GROUND, 180)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The First Flight.
    _b("J13B.2d", "13b", "The First Flight",
       "Charlie asks whether saving the Wright brothers' Flyer means the Squad gets planes sooner.",
       "TRG_J13B_Wright", "dialogue: the Wright Flyer — the sky belongs to everyone, or the Squad will fly too",
       "Charlie, sketching wings in the dust. 'We saved the first flight. The Squad will fly too, will they not? The sky is not ours alone.'",
       "The sketch stays in the dust. The sky belongs to whoever gets up there first.",
       (1500, -1000, GROUND, 180)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Ledger of the Dead.
    _b("J13B.2e", "13b", "The Ledger of the Dead",
       "Charlie brings word from Downtown: the undertaker keeps a ledger, and the Squad wants it.",
       "TRG_J13B_Ledger", "dialogue: the undertaker's ledger — promise the dead will be counted, or let the Squad keep it",
       "Charlie, quiet. 'Word from Downtown. The undertaker keeps a ledger — every name, every death. The Squad wants it, so the dead can be uncounted.'",
       "The ledger is counted, or it is not. The dead do not get a vote.",
       (1500, -1000, GROUND, 180)),
    # ---- ch. 13c No Place Like Home (S3 -> S3a, live) ----
    _b("J13C.1", "13c", "Home",
       "Go home with the new portal rig.",
       "TRG_J13C_Home", "objective: your street, your house, your mom",
       "", "Home. It looks the same. It is not going to stay that way.",
       (-2500, -1500, GROUND, 90)),
    # Sprint 6 of the second 10 (Josh deepening 3): the porch light is
    # still on. The wave is coming down your street, but for three
    # seconds the house is still yours. Shown, never played; the
    # timeline does not move, and nothing here touches the rewrite.
    _b("J13C.1a", "13c", "The Porch Light",
       "The porch light is still on. Your house, for three more seconds.",
       "TRG_J13CA_Porch", "sight: hold (3 s) — the porch light, still on, before the rewrite",
       "The porch light, still on. Your house, still yours, for three more seconds.",
       "Then the wave comes. The light stays on, but the house belongs to someone else now.",
       (-2500, -1500, GROUND, 90)),
    _b("J13C.2", "13c", "The Rewrite",
       "Watch your street, your house and your mother rewrite themselves. S3 -> S3a.",
       "TRG_J13C_Ripple", "shift: the live ripple, 12 s, +25 headache — your mom becomes a stranger",
       "The wave comes down your street. Your house belongs to someone else now.",
       "S3a No Home. Your room belongs to someone else. The collectibles from your life are Erased.",
       (-2500, -1500, GROUND, 90)),
    # Josh deepening 5: the street, after. An objective beat
    # only — walk the street after the rewrite; your mom is a
    # stranger now. No choice, no flag, the fixed point stands.
    _b("J13C.2a", "13c", "The Street, After",
       "Walk the street after the rewrite. Your mom is a stranger now. Keep walking.",
       "TRG_J13CB_Street", "objective: walk the street after the rewrite — your mom is a stranger, keep walking",
       "The street is the same street. The porch light is the same light. Your mom does not know you.",
       "You keep walking. The rewrite holds, and so do you.",
       (-2500, -1500, GROUND, 90)),

    _b("J13C.3", "13c", "Rooftop Escape",
       "A Death Squad team homing in on the anomaly ambushes you. Escape over the rooftops.",
       "TRG_J13C_Roof1", "checklist: 3 rooftops, patrols below, while the block changes",
       "", "Over the roofs, across the changing block. They are still behind you.",
       (-2000, -1000, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Solo Crossing.
    _b("J13C.3a", "13c", "The Solo Crossing",
       "Ava asks if you would have let Earhart fly alone across the Atlantic.",
       "TRG_J13C_Earhart", "dialogue: Earhart's crossing — fly with her, or let her fly alone",
       "Ava, on the roof, after the escape. 'Earhart flew alone across the Atlantic. We saved her. Would you have flown with her, or let her go alone?'",
       "The Atlantic is behind her now. Alone or not, she crossed it.",
       (-2000, -1000, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Small Step.
    _b("J13C.3b", "13c", "The Small Step",
       "Dylan asks what Armstrong's moon landing was, if one small step was all it took.",
       "TRG_J13C_Armstrong", "dialogue: Armstrong's step — the step was the point, or the landing never needed you",
       "Dylan, looking up from the rooftops. 'We saved the moon landing. One small step. Was that step the whole point, or did it never need us at all?'",
       "The moon is still up there. Whatever the step meant, it was taken.",
       (-2000, -1000, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Scrip.
    _b("J13C.3c", "13c", "The Scrip",
       "FAR pays in scrip now. Take it, or refuse it.",
       "TRG_J13C_Scrip", "dialogue: the scrip — take FAR's pay, or refuse it",
       "The leader holds out a fold of scrip. 'FAR pays in scrip now. It buys bandages, food, a cot that is not the floor. Take it, or refuse it — no one here will judge you.'",
       "The scrip is taken, or refused. The safe house eats either way.",
       (-2000, -1000, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Type.
    _b("J13C.3d", "13c", "The Type",
       "The print-shop apprentice sets Squad posters by day and FAR's by night. Which type would you set?",
       "TRG_J13C_Type", "dialogue: the apprentice's type — set FAR's, or set the Squad's and stay hidden",
       "Dylan, with a smudged proof sheet. 'The apprentice sets the Squad's posters by day and ours by night. If it were your hands on the type — which would you set?'",
       "The type is set. Someone, somewhere, will read what you chose.",
       (-2000, -1000, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Cold That Holds.
    _b("J13C.3e", "13c", "The Cold That Holds",
       "Charlie tells you about the icehouse keeper — ice is the only cold the Squad cannot ration.",
       "TRG_J13C_Ice", "dialogue: the icehouse keeper — leave the ice with him, or take it for the safe house",
       "Charlie, rubbing his hands. 'There is a man in Riverside who keeps the cold. Ice — the only cold the Squad cannot ration. He keeps it, and they want it.'",
       "The ice stays with the keeper, or it goes to the safe house. The cold does not care who holds it.",
       (-2000, -1000, GROUND, 0)),
    # ---- ch. 14 March on Rivers (S3, sewers for real) ----
    _b("J14.1", "14", "The March",
       "The protest builds. 2,000 to 5,000 people, unarmed.",
       "TRG_J14_March", "hold (10 s): hold the line with the crowd",
       "Huge crowds. News choppers. Rivers' lab, watching on CT scans.",
       "The crowd is ready. Now go under.",
       (-1500, 0, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): in the crowd, a
    # marcher grabs your sleeve — she wants to know what comes next.
    # A real choice — tell her to hold the line, or tell her the plan.
    # The present remembers what you told her (ending lens "the_plan"
    # on the plan).
    _b("J14.1a", "14", "The Crowd's Voice",
       "A marcher grabs your sleeve. She wants to know what comes next.",
       "TRG_J14A_Crowd", "dialogue: the marcher — tell her to hold the line, or tell her the plan",
       "A marcher, grabbing your sleeve. 'What comes next? Tell me what comes next.'",
       "She turns back to the crowd. Whatever you told her, she carries it.",
       (-1500, 0, GROUND, 0)),
    _b("J14.2", "14", "Down the Manhole",
       "Through the sewers, guided by Charlie's friend.",
       "TRG_J14_Manhole", "objective: the manhole, the sewer, the guide",
       "", "Down. The crowd is above you. The water is rising.",
       (1500, 0, GROUND, 0)),
    # Sprint 3: sewer / F.A.R. life — the guide tells Josh why he stays
    # under the city. The water remembers what the streets forget.
    _b("J14.2a", "14", "The Guide's Story",
       "The sewer guide tells you why he stays under the city.",
       "TRG_J14A_Guide", "dialogue: the guide — the wall, or the sewers",
       "The guide stops, in the dark. 'You want to know why I stay down here?'",
       "He goes quiet, and leads on. The water is rising, and the guide knows the way.",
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
    # Josh deepening 4: the door into the campus. Go now, or wait for
    # the patrol to pass.
    _b("J14.4a", "14", "The Door",
       "Dylan asks if the door is really the way in. Go now, or wait for the patrol.",
       "TRG_J14A_Door", "dialogue: the door — go now, or wait for the patrol to pass",
       "Dylan, at the manhole. 'That door. Is it really the way in, or are we guessing?'",
       "The door is ahead. Now, or after the patrol. Either way, you go through it.",
       (1500, 0, GROUND, 0)),
    # Josh deepening 5: the manhole, again. A real choice — go
    # first, or send Charlie first — and the present remembers which.
    _b("J14.4b", "14", "The Manhole, Again",
       "The manhole again, the patrol turning. Go first, or send Charlie first?",
       "TRG_J14B_First", "dialogue: the manhole, the patrol turning — go first, or send Charlie first",
       "Dylan checks the patrol. 'One minute, then it turns. Who goes first?'",
       "Someone goes first. The rest follow, the way they always do.",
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
    # Sprint 6 of the second 10 (Josh deepening 3): keycard in hand,
    # two halls ahead, and Ava counts the guards on the cameras. A
    # real choice — east hall or west hall. The present remembers
    # which way you went, and Ava's voice is the one that guides you.
    _b("J15.2a", "15", "Ava Counts",
       "Keycard in hand. Two halls ahead. Ava counts the guards on the cameras.",
       "TRG_J15A_Counts", "dialogue: Ava counts the guards — east hall, or west hall",
       "Ava, on comms. 'Two halls. East: two guards. West: one guard, one camera. Pick.'",
       "The hall is chosen. Ava walks you through it, one word at a time.",
       (-1000, 500, GROUND, 0)),
    _b("J15.3", "15", "Overwatch",
       "Overwatch stealth: Ava spots on camera, the boys move.",
       "TRG_J15_Camera", "stealth: move only when Ava says the hall is clear",
       "On the monitors: the National Guard shooting. Charlie trips.",
       "You are through. Ava is still on comms. She is still guiding you.",
       (-1000, -1000, GROUND, 0)),
    # Sprint 3: Ava's last call — the goodbye before the fixed point.
    # NOT a save branch: both picks end the same way, and J15.4 still
    # takes her. What Josh says back is the whole beat.
    _b("J15.3a", "15", "Ava's Last Call",
       "Ava, on comms: 'Josh. Listen. If this goes quiet —'",
       "TRG_J15A_LastCall", "dialogue: Ava's last call — what do you say back (no save branch: the fixed point stands, J15.4)",
       "Ava, on comms: 'Josh. Listen. If this goes quiet —'",
       "She is still on the line. For now. The hall is ahead.",
       (-1000, -1000, GROUND, 0)),
    _b("J15.4", "15", "Ava's Death",
       "Ava is found on comms. FIXED POINT — scripted. She cannot be saved.",
       "TRG_J15_Ava", "objective: walk the hall as her voice goes quiet — 'I love you'",
       "Ava, on comms: 'I love you.' Then the line goes quiet.",
       "Alarms. Ava is gone. The fixed point holds — no branch is built for this.",
       (-1000, -1000, GROUND, 0)),
    # Josh deepening 4: an objective beat, not a choice — the hall
    # after, while the fixed point stands. No save-Ava branch is
    # built here; that decision is Hunter's.
    _b("J15.4a", "15", "The Hall, After",
       "Walk the hall as the alarms rise. Ava's voice is gone. The fixed point stands.",
       "TRG_J15A_Hall", "objective: walk the hall after Ava's death — the fixed point stands, no branch",
       "The hall, after. The alarms are rising. Her voice is gone from the comms.",
       "You walk the hall. She is gone. The fixed point holds, and the lab is ahead.",
       (-1000, -1000, GROUND, 0)),
    # ---- ch. 16 The Spider + the glass elevator (S4) ----
    _b("J16.1", "16", "The Spider",
       "Hide from the mech spider. Its lasers sweep the rooms.",
       "TRG_J16_Spider", "spider: hide under a desk or in a closet — hold your breath (D.breath)",
       "A giant mechanical spider, searching the rooms with laser scanners.",
       "The spider moves on. You are still breathing.",
       (0, 0, GROUND, 0)),
    # Sprint 3: the arc's new traversal beat — climb the scaffold above
    # the spider's sweep, out of the beam. Uses traversal.py route
    # spider_scaffold (same pattern as J11B.5's train_outside climb).
    _b("J16.1a", "16", "Above the Spider",
       "The spider sweeps the floor. Above it, the scaffold. Climb, and stay out of the beam.",
       "TRG_J16A_Climb1", "traversal: climb the scaffold above the spider's sweep — route spider_scaffold",
       "The spider sweeps the floor. Above it, the scaffold. Climb.",
       "Above the sweep. The spider passes under you, blind to the ceiling.",
       (500, -200, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): above the spider, Charlie plays
    # Ava's last call back on the comms — her voice, in the dark, one
    # more time. A real choice: keep the echo, or let it go. The
    # present remembers it (ending lens "the_echo").
    _b("J16.1b", "16", "Ava on Comms",
       "Above the spider, Charlie plays Ava's last call back.",
       "TRG_J16A_Echo", "dialogue: Ava's last call, played back — keep the echo, or let it go",
       "Charlie, quiet: 'I saved it. Her last call. Do you want to hear it again?'",
       "Her voice, in the dark, one more time. Then the spider passes, and the hall is quiet.",
       (500, -200, GROUND, 0)),
    _b("J16.2", "16", "The Glass Elevator",
       "Ride the glass elevator under fire. Elevator music. Hit the deck.",
       "TRG_J16_Elevator", "elevator: duck the waves (D.duck), then pick a floor",
       "Under fire, in silence, except for the elevator music.",
       "The car stops. The doors open. The lab is one floor up.",
       (1000, 0, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): in the elevator, between waves,
    # Charlie hums the elevator music — the joke that keeps the crew
    # breathing. A real choice: hum along, or stay quiet.
    _b("J16.2a", "16", "The Elevator Song",
       "Between waves, Charlie hums the elevator music.",
       "TRG_J16A_Song", "dialogue: Charlie hums the elevator music — hum along, or stay quiet",
       "Charlie, humming, between the waves. The music is terrible. That is the point.",
       "The car stops. The doors open. The lab is one floor up, and the crew is still laughing.",
       (1000, 0, GROUND, 0)),
    _b("J16.3", "16", "Stairwell Breach",
       "Take the stairs. Flank the guards. Breach the lab.",
       "TRG_J16_Stairs1", "checklist: 2 stairwell waypoints, then a firefight wave (2 enemies)",
       "", "The lab doors are ahead. Rivers is inside.",
       (2000, 0, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): on the stairs,
    # Charlie is out of breath and out of jokes — until he is not. A
    # real choice — joke with him, or stay quiet and save the laugh
    # for later. The present remembers whether the crew laughed here.
    _b("J16.3a", "16", "The Stairwell",
       "On the stairs, Charlie is out of breath. The lab is one floor up.",
       "TRG_J16A_Stairs", "dialogue: Charlie, on the stairs — joke with him, or stay quiet",
       "Charlie, out of breath, on the stairs. 'Race you to the lab. Loser buys the victory dinner.'",
       "The stairs are climbed. The lab doors are ahead, and the crew is still breathing.",
       (2000, 0, GROUND, 0)),
    # Josh deepening 5: the keycard on the stair. An objective
    # beat only — a guard's keycard lies on the stair, and you
    # leave it where it fell. No choice, no flag.
    _b("J16.3b", "16", "The Keycard on the Stair",
       "A guard's keycard lies on the stair. You leave it where it fell, and open the door your own way.",
       "TRG_J16B_Key", "objective: the guard's keycard on the stair — leave it, open the door your own way",
       "Charlie points at the floor. 'A keycard. One swipe, and the door opens. Or we leave it.'",
       "The keycard stays on the stair. The door opens your own way, slower, and cleaner.",
       (2000, 0, GROUND, 0)),

    # ---- ch. 17 Remember (S4) ----
    _b("J17.1", "17", "Confrontation",
       "Confront Rivers. Timeline Sight forces his memories.",
       "TRG_J17_Confront", "dialogue: the confrontation — he remembers, finally",
       "Rivers, in his lab. Timeline Sight shows him what he did.",
       "He remembers. 'I caused all of this.'",
       (2500, 0, GROUND, 0)),
    # Sprint 3: Rivers' grief, before the gun — he remembers Isabella,
    # not the war. The cough, and the speech she wrote. Tone-only.
    _b("J17.1a", "17", "Rivers Remembers Isabella",
       "He remembers. Not the war, not the machine. Her.",
       "TRG_J17A_Isabella", "dialogue: Rivers remembers Isabella — the cough, or the speech she wrote",
       "He remembers. Not the war, not the machine. Her.",
       "He is crying. The man who broke the world is crying, in his own lab, about a cough.",
       (2500, 0, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): Rivers apologises — to Josh, to
    # the crew, to the world he broke. A real choice: accept it, or
    # refuse it. The present remembers what Josh said back.
    _b("J17.1b", "17", "Rivers' Apology",
       "Rivers apologises. To you, to the crew, to the world he broke.",
       "TRG_J17A_Apology", "dialogue: Rivers apologises — accept it, or refuse it",
       "Rivers: 'I am sorry. I know it does not fix anything. I am sorry anyway.'",
       "He waits for your answer. The lab is quiet. The guards are coming.",
       (2500, 0, GROUND, 0)),
    _b("J17.2", "17", "Rivers' Choice",
       "Rivers shoots himself. A cutscene beat — the player does not kill him.",
       "TRG_J17_Suicide", "objective: watch — scripted, no player action, no branch",
       "", "A gunshot. Rivers falls. The lab is quiet, and the guards are coming.",
       (2500, 0, GROUND, 0)),
    # Sprint 8 (Josh deepening 2): after the shot, the lab — what
    # stays in it, and what Josh takes with him. Shown, not a choice;
    # the fixed point stands, and nothing here touches it.
    _b("J17.2a", "17", "The Lab, After",
       "After the shot: the lab, and what stays in it.",
       "TRG_J17A_Lab", "objective: look at the lab after the shot — what stays, what you take",
       "The lab, after. The portal, still humming. His coat, on the chair.",
       "You take nothing but the date. The guards are coming. The portal is the way out.",
       (2500, 0, GROUND, 0)),
    # Josh deepening 5: the date is wrong. A real choice — tell
    # Dylan, or say nothing. The portal still jumps as written
    # (J17.3 sets 1992, arrives 1989); the choice only changes
    # what Dylan knows, never the jump.
    _b("J17.2b", "17", "The Date Is Wrong",
       "The portal is set, and the date is wrong. Tell Dylan, or say nothing and let him jump anyway?",
       "TRG_J17B_Date", "dialogue: the portal date is wrong — tell Dylan, or say nothing",
       "Dylan reads the dial. '1992. You set it to 1992, and the dial says 1989. Which is it, Josh?'",
       "The date stays wrong, whatever you said. The portal does not care what you know.",
       (2500, 0, GROUND, 0)),

    _b("J17.3", "17", "Set the Portal",
       "Set the portal. The screen says 1992 Jan 1. (The script's dates do not reconcile — flagged, not fixed.)",
       "TRG_J17_Portal", "puzzle: pick the portal date (D.pick) — 1992 Jan 1, as written",
       "", "The portal spins up. 1992 Jan 1. That is what the screen says.",
       (2500, 0, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): the portal is set,
    # and Charlie hesitates at the edge of it — not from fear, from
    # knowing there is no way back. A real choice — wait for him, or
    # push him through, gently. The present remembers how he went in.
    _b("J17.3a", "17", "Charlie Hesitates",
       "The portal is set. Charlie hesitates at the edge of it.",
       "TRG_J17A_Hesitates", "dialogue: Charlie hesitates — wait for him, or push him in",
       "Charlie, at the edge of the portal. 'There is no way back from this, is there?'",
       "He goes through. The portal takes him, and you are right behind him.",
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
    # Sprint 5 (traversal + puzzles deepening): the outfits — three
    # outfits on the rack, one that does not stand out. Pastels blend
    # at golden hour; the leather jacket and the suit both draw eyes.
    _b("J18.1a", "18", "The Outfits",
       "Three outfits on the rack — a pastel shirt, a leather jacket, a suit. Pick the one that does not stand out.",
       "TRG_J18_Outfits", "puzzle: pick the outfit that does not stand out (D.pick)",
       "The rack, in the shop window. Three outfits. One of them is invisible here.",
       "Pastels. In 1989 Miami, at golden hour, nobody looks twice.",
       (-2000, 0, GROUND, 0)),
    _b("J18.2", "18", "Shoplifting",
       "Shoplift 80s clothes. Charlie distracts the cashier.",
       "TRG_J18_Shop1", "checklist: 2 grabs while Charlie distracts the cashier — light stealth",
       "Charlie distracts the cashier. You and Dylan grab the clothes and the tip-jar cash.",
       "Dressed like 1989. Charlie's mirror flashback: he has done this before, somewhere else.",
       (-500, 500, GROUND, 0)),
    # Sprint 3: "after" finally arrives. In 1989 Miami, away from the
    # war, Dylan tells Josh about his parents — reading the bridge
    # choice J12.1a (dylan_opened_up / dylan_saved_it).
    _b("J18.2a", "18", "Dylan Tells It",
       "Miami, 1989. No war, no patrols. Dylan finally tells you about his parents.",
       "TRG_J18A_Dylan", "dialogue: Dylan tells it — just listen, or stay with him (reads the bridge choice)",
       "Miami, 1989. No war, no patrols. Dylan looks at the ocean, and starts talking.",
       "He told you. Whatever he said under the bridge — 'after' — this is after.",
       (0, 500, GROUND, 0),
       reads_flags=("dylan_opened_up", "dylan_saved_it")),
    _b("J18.3", "18", "The Commander Arrives",
       "The Death Squad Commander follows you through a portal. Hide.",
       "TRG_J18_Commander", "stealth: the Commander questions the cashier — do not be seen",
       "A cutaway: the Commander, questioning the cashier about three boys.",
       "He knows you were here. He does not know where you went.",
       (-500, 500, GROUND, 0)),
    # Sprint 6 of the second 10 (Josh deepening 3): after the Commander
    # leaves, the cashier is alone with what she saw. A real choice —
    # ask her what she told him, or leave her be. The present
    # remembers whether you asked, and what she said.
    _b("J18.3a", "18", "The Cashier's Answer",
       "After the Commander leaves, the cashier is alone with what she saw.",
       "TRG_J18A_Cashier", "dialogue: the cashier — ask her what she told him, or leave her be",
       "The cashier, alone, after the Commander leaves. She is still behind the counter.",
       "She keeps her shop, and her quiet. Whatever you asked, she answered — or you let her keep it.",
       (-500, 500, GROUND, 0)),
    # Josh deepening 4: the tip jar. The cash you took is still in
    # your pocket. Keep it, or put it back.
    _b("J18.3b", "18", "The Tip Jar",
       "The tip-jar cash you stole in the shop. Keep it, or put it back.",
       "TRG_J18A_Tip", "dialogue: the tip jar — keep the cash, or put it back",
       "The tip jar, on the counter. The cash you took is still in your pocket.",
       "The jar is full, or it is not. The shop keeps its quiet either way.",
       (-500, 500, GROUND, 0)),
    # Josh deepening 6 (sprint 3 of the seventh 10): The Lamp Was Lit.
    _b("J18.3c", "18", "The Lamp Was Lit",
       "Charlie tells you about the lighthouse keeper's daughter, and her log that proves the lamp was lit.",
       "TRG_J18C_Daughter", "dialogue: the keeper's daughter's log — say the lamp was lit, or say it never was",
       "Charlie, on the Miami street. 'The lighthouse keeper's daughter keeps a log. It proves the lamp was lit, every night, even when no one was watching. Was it?'",
       "The log says the lamp was lit. Whether you believe it is another matter.",
       (-500, 500, GROUND, 0)),
    # ---- ch. 19 Miami High (S5 -> final ripple) ----
    _b("J19.1", "19", "Blend In",
       "Blend in at school. Ask students where Rivers is.",
       "TRG_J19_Ask1", "checklist: ask 2 students — social stealth, do not stand out",
       "Miami High. A teenage, 'nerd' Rivers is in the library.",
       "The library. He is in there, reading. He has no idea.",
       (2000, 0, GROUND, 180)),
    # Josh deepening 4: Dylan knows this school. Who do you ask first —
    # the kid by the lockers, or the teacher at the desk?
    _b("J19.1a", "19", "Ask Dylan",
       "Dylan knows this school. Who do you ask about Rivers first?",
       "TRG_J19A_Ask", "dialogue: ask Dylan who to ask — the kid by the lockers, or the teacher",
       "Dylan, in the hall. 'I know this school. Tell me who you want to ask first.'",
       "The library is ahead. Someone in this school knows where Rivers hides.",
       (2000, 0, GROUND, 180)),
    _b("J19.2", "19", "The Argument",
       "Argue over what to do with young Rivers. Recorded only — Hunter has not decided the outcome.",
       "TRG_J19_Argue", "dialogue: kill him, spare him, or talk to him — the pick is recorded, it changes nothing yet",
       "Kill him? Spare him? Talk to him? The three of you cannot agree.",
       "Choice recorded. What it does is Hunter's decision (design doc Q1) — it is not resolved here.",
       (2000, 0, GROUND, 180)),
    # Sprint 6 of the second 10 (Josh deepening 3): after the argument,
    # Dylan doubts — not the plan, the crew. Are we the good guys, or
    # just the other side of the war? A real choice — leave the doubt
    # standing, or answer it. The present remembers what you said
    # (ending lens "the_doubt" on the answer).
    _b("J19.2a", "19", "Dylan's Doubt",
       "After the argument, Dylan doubts. Not the plan — the crew.",
       "TRG_J19A_Doubt", "dialogue: Dylan's doubt — leave it standing, or answer it",
       "Dylan, quiet, after the argument. 'Are we the good guys? Or just the other side of the war?'",
       "The library is ahead. Whatever you said, Dylan carries it in.",
       (2000, 0, GROUND, 180)),
    _b("J19.3", "19", "The Storming",
       "The Death Squad storms the school. Hallway escape to the library.",
       "TRG_J19_Escape1", "checklist: 2 hallway waypoints, firing behind you — run, do not fight",
       "", "The school is a war zone. The library doors are ahead.",
       (2500, -500, GROUND, 180)),
    # Sprint 3: hope, not fear — in the hallway, as the squad storms in,
    # Charlie cracks a joke. The last laugh before the library.
    _b("J19.3a", "19", "Charlie's Last Joke",
       "The squad is in the hall. Charlie grins. 'If this is the end —'",
       "TRG_J19A_Joke", "dialogue: Charlie's last joke — laugh, or 'not yet'",
       "The squad is in the hall. Charlie grins. 'If this is the end —'",
       "The library doors are ahead. Charlie is still grinning. Hope, not fear.",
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
    # Sprint 3: the epilogue's quiet beat — mom cooks, and the smell is
    # the same as before the war. Hope, served on a plate.
    _b("JE.1a", "E", "Mom's Cooking",
       "Mom cooks. The smell is the same as before the war.",
       "TRG_JEA_Cooking", "objective: mom cooks — the smell is the same as before the war",
       "Mom, cooking. The smell is the same as before the war. The same as always.",
       "You eat like a kid who has been gone for years. Because you have.",
       (-1750, 0, GROUND, 0)),
    # Josh deepening 4: mom's question. Tell her the truth about where
    # you have been, or say school.
    _b("JE.1b", "E", "Mom's Question",
       "Mom asks where you have been all these years. Tell her the truth, or say school.",
       "TRG_JEA_Mom", "dialogue: mom's question — tell her the truth, or say school",
       "Mom, looking at you. 'Where have you been, Josh? All these years. Where?'",
       "She believes you, or she believes school. Either way, she holds your hand.",
       (-1750, 0, GROUND, 0)),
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
    # Sprint 6 of the second 10 (Josh deepening 3): the neighbour on
    # her step. A real choice — lie, or tell her the truth. The
    # present remembers which one you said.
    "J07.3a": [
        ("lie_neighbour", "Lie. 'I am fine. Just tired. Long day.'",
         "The neighbour nods, unconvinced, and goes back inside. The street flickers behind her. (Flag: lied_neighbour)"),
        ("tell_neighbour", "Tell her the truth. 'The world changed. Can't you see it?'",
         "The neighbour stares at you, then at the billboard, then back at you. 'You need sleep, honey.' (Flag: told_neighbour_truth)"),
    ],
    "J08.5": [
        ("say_nothing", "Say nothing. You are Unit 14. You do what you are told.",
         "The leader nods. 'Good. Stay cold.'"),
        ("say_what_you_saw", "Say what you saw: a child, in the flash. It was wrong.",
         "The leader looks at you for a long time. 'It is war. Remember that.'"),
    ],
    # Sprint 8 (Josh deepening 2): the leader presses again, alone.
    # A real choice — the present remembers what Josh told him.
    "J08.5a": [
        ("tell_him", "Tell him: a child, in the flash. It was wrong.",
         "The leader listens, then nods once. 'Then we carry it. Together, or not at all.' (Flag: told_squad_flash)"),
        ("stay_cold", "Stay cold. 'I saw what I needed to see. Nothing more.'",
         "The leader nods. 'Good. Stay cold. That is the job.' (Flag: stayed_cold_squad)"),
    ],
    "J09.1": [
        ("dylan_birthday", "Dylan — your birthday is the day the bodega burned in the other timeline.",
         "Dylan: 'How do you know that? Nobody knows that.'"),
        ("ava_ice_cream", "Ava — violet and mint ice cream. Our first date.",
         "Ava: 'I never told anyone about that. I never told ANYONE.'"),
        ("charlie_joke", "Charlie — you are the only one of us who would joke right now.",
         "Charlie: 'Okay. That is actually funny. Who are you?'"),
    ],
    "J09.1a": [
        ("side_dylan", "Side with Dylan. 'Not now, Charlie. We are not okay yet.'",
         "Dylan exhales. 'Thank you.' Charlie goes quiet — and remembers you said it. (Flag: sided_dylan_ch9)"),
        ("back_charlie", "Back Charlie's joke. 'Let him joke. It is the only normal thing left.'",
         "Charlie grins, relieved. Dylan rolls his eyes — and remembers you said it. (Flag: backed_charlie_ch9)"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): the guide's price.
    # A real choice — passage, or medicine. The present remembers
    # what you offered (ending lens "the_price" on the medicine).
    "J9B.2a": [
        ("promise_passage", "Promise him passage. 'When this is over, you are out of the city. My word.'",
         "The guide studies you for a long moment, then nods. 'Passage. I will hold you to it.' (Flag: guide_promised_passage)"),
        ("promise_medicine", "Promise him medicine. 'My crew has a clinic. Your people get seen first.'",
         "The guide's shoulders drop. 'Medicine. Not promises. You are the first person to offer something real.' (Flag: guide_promised_medicine)"),
    ],
    "J09.3": [
        ("she_remembers", "Ava — you half-remember me. Say what you remember.",
         "Ava: 'A boy. A bodega. I do not know why I know that.'"),
        ("let_it_go", "Let it go. She will remember when she is ready.",
         "Ava looks at you for a long time. Then she passes out."),
    ],
    "J10.8": [
        ("the_truth", "Tell him the truth: you drove, he seized, the convoy held.",
         "Rivers: 'Then we are still in this. Good. Drive.'"),
        ("not_yet", "Tell him to rest. The gates are ahead, the helicopter is over us.",
         "Rivers closes his eyes. 'Wake me at the gates.'"),
    ],
    "J10.3a": [
        ("the_car", "Promise him the car: 'The Echo is safe. Nobody takes it.'",
         "Rivers: 'Good. The car matters. The car is the whole plan.' His grip loosens."),
        ("him", "Promise him: 'You are safe. We are getting you out.'",
         "Rivers: 'Then drive. Drive like the war depends on it.' His grip loosens."),
    ],
    "J11.3": [
        ("protest_now", "March now, with whoever we have.",
         "Dylan: 'Two hundred people against a fortress? We need the F.A.R.'"),
        ("far_first", "Go to the F.A.R. first. We need the protest to be thousands.",
         "Charlie: 'The F.A.R. it is. They have the numbers.'"),
    ],
    # Sprint 8 (Josh deepening 2): Ava marks the plan, the list needs
    # a keeper, Charlie has a second route. Three real choices — the
    # present remembers whose hand, whose pocket, whose route.
    "J11.2b": [
        ("let_ava_mark", "Let Ava mark it. 'Your map. Your pencil.'",
         "Ava: 'Good. Now it is a plan, not a guess.' (Flag: ava_marked_map)"),
        ("mark_it_yourself", "Mark it yourself. 'I have stared at this building for years.'",
         "Ava: 'Fine. But my mark was better.' (Flag: josh_marked_map)"),
    ],
    "J11.3a": [
        ("ava_carries", "Ava carries the list. 'She does not lose things.'",
         "Dylan: 'She never loses anything. That is why it is hers.' (Flag: carried_list_ava)"),
        ("charlie_carries", "Charlie carries the list. 'He will make it a joke, and keep it safe anyway.'",
         "Dylan: 'He will keep it safe. Jokes are how he carries things.' (Flag: carried_list_charlie)"),
    ],
    "J11.3b": [
        ("sewer_route", "Keep the sewer plan. 'The roofs are exposed. The sewers are ours.'",
         "Charlie: 'Fine. But when it floods, I get to say I told you so.' (Flag: chose_sewer_route)"),
        ("roof_route", "Take Charlie's roof route. 'He is right. The sewers flood.'",
         "Charlie: 'Yes! Roofs. I knew you would come around.' (Flag: chose_roof_route)"),
    ],
    "J12.3": [
        ("dylan_parents", "Ask about Dylan's parents.",
         "F.A.R. leader: 'The war took them. Dylan does not talk about it. Now you know why he fights.'"),
        ("the_plan", "Ask about the plan, not the past.",
         "F.A.R. leader: 'The plan is the protest. The protest is the plan.'"),
    ],
    "J12.1a": [
        ("ask_more", "Ask him to tell you. 'I want to know. Before the van comes.'",
         "Dylan: 'After. If there is an after.' He does not tell you — but he almost did. (Flag: dylan_opened_up)"),
        ("save_it", "Tell him to save it. 'After. Tell me after, when we are out.'",
         "Dylan nods. 'After.' He holds onto that word like a rope. (Flag: dylan_saved_it)"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): the warehouse,
    # after the test. A real choice — tell the leader about the rig,
    # or keep it quiet. The present remembers what you shared.
    "J12.3a": [
        ("tell_rig", "Tell her about the rig. 'In the car. In the yard. It hums.'",
         "The leader goes very still. 'Then the war just changed shape. Keep it close.' (Flag: told_leader_rig)"),
        ("keep_quiet", "Keep it quiet. 'Nothing you need to know yet.'",
         "The leader watches you for a long moment, then lets it go. 'Secrets keep, kid. For now.' (Flag: kept_rig_quiet)"),
    ],
    "J13.3": [
        ("the_truth", "Tell him the truth: Rivers caused the war, and you can prove it.",
         "The knife lowers, a fraction. 'Prove it. One fact. Now.'"),
        ("the_plan", "Tell him the plan: the protest, the sewers, the lab.",
         "The knife lowers, a fraction. 'A protest? Against THAT? You are either brave or stupid.'"),
        ("dylan", "Say Dylan's name. He vouches for you.",
         "Dylan: 'He is with me.' The knife lowers."),
    ],
    "J13.3a": [
        ("the_proof", "Give him proof: the bodega, the fire, the date the war started.",
         "The leader: 'Nobody knows that date. Nobody alive.' The knife is away."),
        ("the_crew", "Point at the crew: 'They trust me. That is the proof.'",
         "The leader looks at Dylan, at Charlie, at Ava. 'They do. That is strange.' The knife is away."),
    ],
    # Sprint 8 (Josh deepening 2): the soldier's name, the smoke talk
    # with Dylan, the leader's name. Three real choices — the present
    # remembers the name, the confidence, and who named themselves.
    "J13.1b": [
        ("ask_name", "Ask his name. 'Tell us. So somebody remembers.'",
         "Dylan: 'His name is Marek. Remember it. The memorial will need it.' (Flag: soldier_named)"),
        ("save_breath", "Tell him to save his breath. 'Rest. We will do the remembering.'",
         "Dylan: 'He nods. Somebody will remember anyway. That is what we are for.' (Flag: soldier_unnamed)"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): the crossed wires.
    # A real choice — trust Charlie's wiring, or trust Ava's rewire.
    # The present remembers whose hands you trusted.
    "J13B.1b": [
        ("trust_charlie", "Trust Charlie. 'He wired it. It holds.'",
         "Charlie grins. 'See? I told you. My wires never fail. Except that once.' (Flag: trusted_charlie_wires)"),
        ("trust_ava", "Trust Ava. 'Rewire it her way. She caught the cross.'",
         "Ava takes the wires without a word and redoes them in half the time. 'There. Now it holds.' (Flag: trusted_ava_wires)"),
    ],
    "J13.2a": [
        ("confide", "Confide in him. 'I am scared. There. I said it.'",
         "Dylan: 'Good. Scared is honest. Now we go.' (Flag: dylan_smoke_confided)"),
        ("stay_quiet", "Keep it for after. 'After. Tell me after, when we are out.'",
         "Dylan: 'After. He holds onto that word like a rope.' (Flag: dylan_smoke_silent)"),
    ],
    "J13.3b": [
        ("give_yours", "Give yours first. 'Josh. My name is Josh.'",
         "FAR Leader: 'Josh. Good. A name is a start.' (Flag: josh_named_first)"),
        ("hold_back", "Hold yours back. 'Names are earned here. I will keep mine for now.'",
         "FAR Leader: 'Fair. Names are earned here. Keep yours until you have earned mine.' (Flag: josh_held_name)"),
    ],
    "J14.2a": [
        ("the_wall", "Ask about the wall. Who did he lose to it?",
         "The guide: 'My brother. He climbed it, in S2. The wall was not there then. It is now.'"),
        ("the_sewers", "Ask about the sewers. Why stay down here?",
         "The guide: 'Down here, the city cannot rewrite me. The water remembers what the streets forget.'"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): the crowd's voice.
    # A real choice — hold the line, or tell her the plan. The present
    # remembers what you told her (ending lens "the_plan" on the plan).
    "J14.1a": [
        ("hold_line", "Tell her to hold the line. 'Stay with the crowd. I will be back.'",
         "The marcher nods and turns back to the crowd. 'We will hold it. Go.' (Flag: told_marcher_hold)"),
        ("tell_plan", "Tell her the plan. 'We are going under. The lab. The portal.'",
         "The marcher goes quiet, then squeezes your arm. 'Then go. We will carry it up here.' (Flag: told_marcher_plan)"),
    ],
    "J17.1": [
        ("the_bodega", "Show him the bodega. Your dad, alive, because of what he did — and the war, because of what he did.",
         "Rivers: 'I... I remember the bodega. I remember all of it.'"),
        ("isabella", "Show him Isabella. The wife he saved, and the world he broke to do it.",
         "Rivers: 'Isabella... I did this for her. Look what I did for her.'"),
    ],
    "J17.1a": [
        ("the_cough", "Show him the cough. She was sick, and he loved her anyway.",
         "Rivers: 'She coughed. I told her it was nothing. It was never nothing.'"),
        ("the_speech", "Show him the speech. 'I could tell' — she wrote it herself.",
         "Rivers: 'She wrote it. I just said it. I never told her it was hers.'"),
    ],
    # Sprint 8 (Josh deepening 2): Ava's last call played back above
    # the spider, Charlie humming in the elevator, Rivers' apology.
    # Three real choices — the present remembers the echo, the song,
    # and what Josh said back to the apology.
    "J16.1b": [
        ("keep_echo", "Keep the echo. 'Play it again. Once more.'",
         "Charlie: 'She says she loves you. Every time. She says it every time.' (Flag: ava_echo_kept)"),
        ("let_go", "Let it go. 'Once was enough. She said it. That is enough.'",
         "Charlie: 'He stops the playback. The hall is quiet, and that is the answer.' (Flag: ava_echo_let_go)"),
    ],
    "J16.2a": [
        ("hum_along", "Hum along. 'It is terrible music. Hum it anyway.'",
         "Charlie: 'See? Even the elevator cannot stop us now.' (Flag: charlie_hummed)"),
        ("stay_quiet", "Stay quiet. 'Save it. We will need the laugh later.'",
         "Charlie: 'He keeps humming, quietly, for both of you.' (Flag: charlie_silent)"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): the stairwell.
    # A real choice — joke with Charlie, or stay quiet and save the
    # laugh for later. The present remembers whether the crew laughed.
    "J16.3a": [
        ("joke", "Joke. 'Race you to the lab. Loser buys the victory dinner.'",
         "Charlie laughs, out of breath. 'You are on. And I am buying nothing, because I am winning.' (Flag: charlie_stairs_joke)"),
        ("quiet", "Stay quiet. 'Save it. Breathe. The lab is one floor up.'",
         "Charlie nods and saves it, breathing hard. The laugh waits for later. (Flag: charlie_stairs_quiet)"),
    ],
    "J17.1b": [
        ("accept", "Accept it. 'I hear you. That is all I can give you.'",
         "Rivers: 'Thank you. I did not expect that, and I needed it.' (Flag: accepted_rivers_apology)"),
        ("refuse", "Refuse it. 'Sorry does not bring anyone back.'",
         "Rivers: 'No. It does not. I know.' (Flag: refused_rivers_apology)"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): Charlie hesitates
    # at the portal. A real choice — wait for him, or push him in,
    # gently. The present remembers how he went in.
    "J17.3a": [
        ("wait_for_him", "Wait for him. 'He will come. Give him a second.'",
         "Charlie looks at the portal, then at you, then steps forward. 'Okay. Okay. Let us go.' (Flag: waited_charlie_portal)"),
        ("push_him_in", "Push him in, gently. 'In you go. I will be right behind you.'",
         "Charlie yelps as you push him through, then laughs on the other side. 'You pushed me!' (Flag: pushed_charlie_portal)"),
    ],
    "J15.3a": [
        ("love_you_too", "'I love you too.'",
         "Ava: 'Violet and mint. Remember that. Remember me like that.'"),
        ("stay_on_the_line", "'Stay on the line. Just stay on the line.'",
         "Ava: 'I am here. I am right here.'"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): Ava counts the
    # guards. A real choice — east hall, or west hall. The present
    # remembers which way you went.
    "J15.2a": [
        ("east_hall", "Take the east hall. 'Two guards. We can pass them.'",
         "Ava, on comms. 'East it is. Walk when I say walk.' (Flag: chose_east_hall)"),
        ("west_hall", "Take the west hall. 'One guard, one camera. Quieter.'",
         "Ava, on comms. 'West it is. One camera, and I own it.' (Flag: chose_west_hall)"),
    ],
    "J18.2a": [
        ("listen", "Just listen. Do not interrupt him.",
         "Dylan: 'They died in the first year. I never said it out loud until now.'"),
        ("stay", "Stay with him. 'I am here. Take your time.'",
         "Dylan: 'You said after. This is after.' He tells you everything."),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): the cashier's
    # answer. A real choice — ask her what she told him, or leave her
    # be. The present remembers whether you asked.
    "J18.3a": [
        ("ask_her", "Ask her what she told him. 'What did you say to the man in the coat?'",
         "The cashier looks at you for a long time. 'I told him three boys bought clothes. That is all I know.' (Flag: asked_cashier)"),
        ("leave_her", "Leave her be. 'She has seen enough today.'",
         "You walk out and let her keep her shop, and her quiet. She watches you go. (Flag: left_cashier)"),
    ],
    "J19.3a": [
        ("laugh", "Laugh. It is the bravest thing you have done all game.",
         "Charlie: 'See? Still funny. Even now. Especially now.'"),
        ("not_yet", "'Not yet, Charlie. We are not done yet.'",
         "Charlie: 'I know. But if we are — it was a good run, huh?'"),
    ],
    # Sprint 6 of the second 10 (Josh deepening 3): Dylan's doubt. A
    # real choice — leave it standing, or answer it. The present
    # remembers what you said (ending lens "the_doubt" on the answer).
    "J19.2a": [
        ("leave_doubt", "Leave the doubt standing. 'We decide in the library. Not here.'",
         "Dylan nods, unsatisfied, and follows you down the hall. The doubt walks with him. (Flag: dylan_doubt_unanswered)"),
        ("answer_doubt", "Answer it. 'We are not them. We never were. That is the whole point.'",
         "Dylan exhales, and the doubt leaves him. 'Right. We are not them. Let us go.' (Flag: dylan_doubt_answered)"),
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
    # Sprint 5 of the third 10 (Josh deepening 4): ten more real
    # choices. Every option sets a flag the present remembers, via
    # CHOICE_EFFECTS in dialogue.py. The three ending lenses sit on
    # the SECOND option of their beats (deepening-3 safeguard, kept).
    "J07.4a": [
        ("tell_truth", "Tell him the truth. 'The bombs are still falling. Stay inside.'",
         "The man nods, and stays in the doorway. He believes you, because you did not lie to him. (Flag: told_survivor_truth)"),
        ("lie", "Lie. 'It is over. Go home, it is safe now.'",
         "The man thanks you and steps out into the street. You watch him go, and hope the lie holds. (Flag: lied_survivor)"),
    ],
    "J09.4a": [
        ("tell_history", "Tell her the old history. 'Yesterday it said fifty colonies. Today it says something else.'",
         "Ava stares at the page, then at you. 'Then the book is wrong, or the world is.' (Flag: told_ava_old_history)"),
        ("keep_it", "Keep it to yourself. 'It is just a textbook, Ava. Forget it.'",
         "Ava closes the book, unconvinced. She will ask again. She always does. (Flag: kept_old_history)"),
    ],
    "J9B.3a": [
        ("take_letter", "Take the letter. 'I will carry it across the district.'",
         "The survivor presses the folded letter into your hand. 'She will know the handwriting.' (Flag: took_survivor_letter)"),
        ("leave_letter", "Leave it. 'I cannot carry it. I am sorry.'",
         "The survivor folds the letter away again. Some letters are better lost than carried. (Flag: left_survivor_letter)"),
    ],
    "J10.8a": [
        ("help_medic", "Help the medic. 'Tell me what to hold.'",
         "The medic puts your hands where they need to be. 'Hold his head. Keep it still.' (Flag: helped_medic_driver)"),
        ("stay_rivers", "Stay with Rivers. 'The driver can wait. Rivers cannot.'",
         "The medic nods, tired. 'Rivers first. The driver is strong.' (Flag: stayed_with_rivers)"),
    ],
    "J12.3b": [
        ("swear_plan", "Swear on the plan. 'The plan is real. I stake everything on it.'",
         "The leader studies you. 'The plan is all we have. If you lie about it, we all pay.' (Flag: swore_on_plan)"),
        ("swear_ava", "Swear on Ava's name. 'On Ava. On the girl who built the rig.'",
         "The leader goes quiet. 'You swore on a person, not a plan. That counts for more.' (Flag: swore_on_ava)"),
    ],
    "J13B.2a": [
        ("dont_wait", "Say 'do not wait up.' 'If I am not back by dark, go without me.'",
         "Ava laughs, and it does not quite land. 'Do not wait up. As if we would.' (Flag: said_dont_wait)"),
        ("promise_return", "Promise to come back. 'I will come back. I swear it.'",
         "Ava holds your arm. 'You promise, and I hold you to it. Come back, Josh.' (Flag: promised_to_return)"),
    ],
    "J14.4a": [
        ("go_now", "Go now. 'The patrol turns in a minute. Move.'",
         "Dylan is already moving. 'A minute is all we need if we move like we mean it.' (Flag: went_now)"),
        ("wait_patrol", "Wait for the patrol to pass. 'Patience. Walk in like we belong.'",
         "Dylan puts a hand on your shoulder. 'Patience, Josh. Then we walk in.' (Flag: waited_patrol)"),
    ],
    "J18.3b": [
        ("keep_cash", "Keep the cash. 'We need it for the library. She will never miss it.'",
         "The cashier turns back to the counter. Three boys bought clothes, and the jar was empty. (Flag: kept_tip_cash)"),
        ("return_cash", "Put it back. 'It was never ours. Put it in the jar.'",
         "The cashier watches you, surprised. 'Maybe you three are not the trouble I thought.' (Flag: returned_tip_cash)"),
    ],
    "J19.1a": [
        ("ask_lockers", "Ask the kid by the lockers. 'He knows everybody.'",
         "Dylan nods toward the lockers. 'He talks to anybody. Start there.' (Flag: asked_locker_kid)"),
        ("ask_teacher", "Ask the teacher at the desk. 'She has taught him since he was eleven.'",
         "Dylan lowers his voice. 'She will know where he hides. Ask her.' (Flag: asked_teacher)"),
    ],
    "JE.1b": [
        ("tell_truth", "Tell her the truth. 'I was gone for years, Mom. I was in another world.'",
         "Mom holds your face. 'Tell me, Josh. I can take it. I have taken worse.' (Flag: told_mom_truth)"),
        ("say_school", "Say 'school.' 'I was at school, Mom. Just school.'",
         "Mom smiles, a little sad. 'School. That is what you always say.' (Flag: told_mom_school)"),
    ],
    # Sprint 5 of the fourth 10 (Josh deepening 5): ten more real
    # choices. Every option sets a flag the present remembers, via
    # CHOICE_EFFECTS in dialogue.py. The three ending lenses sit on
    # the SECOND option of their beats (deepening-3 safeguard, kept).
    "J07.5a": [
        ("knock", "Knock back. 'In here. He is not here, but I will look with you.'",
         "The neighbour presses her hand to the door. 'Thank you. Thank you for answering.' (Flag: knocked_neighbour_door)"),
        ("pass_by", "Let her pass. Say nothing, and let the knock fade.",
         "The knock fades down the street. She will keep looking alone. (Flag: passed_neighbour_door)"),
    ],
    "J08.6a": [
        ("ask_hands", "Ask. 'What did his hands do in there?'",
         "The leader does not look at you. 'What hands do. What they have always done.' (Flag: asked_rivers_hands)"),
        ("stay_silent", "Stay silent. Let the question sit unasked.",
         "The leader nods, once. Silence is an answer too, in this unit. (Flag: stayed_silent_rivers)"),
    ],
    "J09.4b": [
        ("tell_radio", "Tell them. 'It is the old anthem. The world that had fifty colonies.'",
         "Charlie stares at the radio. 'Then the radio is wrong, or the world is.' (Flag: told_radio_broadcast)"),
        ("keep_radio", "Keep it to yourself. Turn the dial until it is only static.",
         "Charlie watches you turn the dial. 'You heard something, Josh. I saw your face.' (Flag: kept_radio_quiet)"),
    ],
    "J9B.3b": [
        ("carry_list", "Carry it. 'I am going that way. I will carry the names.'",
         "The survivor presses the list into your hand. 'They will know the handwriting.' (Flag: carried_shelter_list)"),
        ("leave_list", "Leave it. 'I cannot carry it. I am sorry.'",
         "The survivor folds the list away again. Some lists are better carried by the people who wrote them. (Flag: left_shelter_list)"),
    ],
    "J10.8b": [
        ("ask_name", "Ask. 'What is his name? Tell me his name.'",
         "The medic does not look up. 'Vic. His name is Vic. Remember it.' (Flag: asked_driver_name)"),
        ("let_stranger", "Let him stay a stranger. 'Names make it worse. Keep working.'",
         "The medic nods. 'Then he is just the driver. That is easier, and it is not.' (Flag: let_driver_stranger)"),
    ],
    "J11.2c": [
        ("name_spot", "Name it. 'The junction. If the patrol turns there, we are caught.'",
         "Ava nods. 'Then we plan for it. A named weak spot is a strong spot.' (Flag: named_weak_spot)"),
        ("trust_plan", "Trust the plan. 'It will hold. We have rehearsed it twice.'",
         "Ava folds the map. 'Then it holds. I trust you more than the map.' (Flag: trusted_plan_blind)"),
    ],
    "J12.3c": [
        ("leave_light", "Leave it on. 'Let them see us. We are not hiding tonight.'",
         "The leader smiles, tired. 'Then we are a lighthouse. Let them come.' (Flag: left_warehouse_light)"),
        ("kill_light", "Kill it. 'Dark is safer. We work in the dark.'",
         "The leader pulls the chain. 'Dark it is. The snow will hide the rest.' (Flag: killed_warehouse_light)"),
    ],
    "J13.3c": [
        ("share_coffee", "Share it. 'Two cups. We watch together, warm.'",
         "Charlie pours, careful. 'To the wall, then. And to not freezing.' (Flag: shared_guard_coffee)"),
        ("keep_watch", "Keep watch. 'Drink it yourself. I will watch the gate.'",
         "Charlie nods, and drinks alone. 'Then I owe you a warm night, Josh.' (Flag: kept_watch_coffee)"),
    ],
    "J14.4b": [
        ("go_first", "Go first. 'I know the route. Follow my light.'",
         "Dylan grips your shoulder. 'Then go. We are right behind you.' (Flag: went_first_manhole)"),
        ("send_charlie", "Send Charlie first. 'He is quieter. He goes, then we follow.'",
         "Charlie grins, and drops in. 'Quieter. Remember you said that.' (Flag: sent_charlie_first)"),
    ],
    "J17.2b": [
        ("tell_date", "Tell him. 'The date is wrong. 1992 on the dial, 1989 on the wall. I do not know which one is real.'",
         "Dylan stares at the dial. 'Then we jump into the wrong year together. That is the plan now.' (Flag: told_dylan_date_wrong)"),
        ("keep_date", "Say nothing. 'It is the date we have. We jump.'",
         "Dylan watches you, and says nothing back. The portal hums, and waits. (Flag: kept_date_quiet)"),
    ],
    "J09.4c": [
        ("trust_river", "Trust the river. 'If it is not on their map, it is ours.'",
         "Charlie nods at the water. 'Then the river is ours. I will remember you said that.' (Flag: trusted_river)"),
        ("fear_river", "Call it a trap. 'A river with no map is a river with no way back.'",
         "Charlie looks at the water differently. 'Then we do not trust it. We watch it.' (Flag: feared_river_trap)"),
    ],
    "J12.3d": [
        ("wind_clock", "Wind it. 'The ferry leaves on time. That matters.'",
         "The leader winds the key. 'Then the river runs on time, and the people know when to come.' (Flag: wound_clock_forward)"),
        ("let_stop", "Let it stop. 'A stopped clock tells no one the time.'",
         "The leader pockets the key. 'Then the ferry leaves when it leaves. No one will know.' (Flag: let_clock_stop)"),
    ],
    "J13B.2b": [
        ("for_her", "For her. 'We saved it for your mom's voice.'",
         "Ava goes quiet. 'Then it was worth it. Whatever else it is, it was worth it.' (Flag: saved_bell_for_her)"),
        ("for_war", "For the war. 'The Squad would have used the silence.'",
         "Ava nods, slowly. 'Then we saved a weapon, not a voice. I will live with that.' (Flag: saved_bell_for_war)"),
    ],
    "J13B.2c": [
        ("light_point", "The light is the point. 'A bulb that stays lit is a promise.'",
         "Dylan smiles at the lamp. 'Then we saved a promise. I can live with that.' (Flag: told_dylan_light)"),
        ("light_dark", "The light just makes the dark easier to see.",
         "Dylan looks at the dark beyond the lamp. 'Then we saved a lamp, not the light.' (Flag: kept_light_dark)"),
    ],
    "J13B.2d": [
        ("sky_everyone", "The sky belongs to everyone. 'Even them — it has to.'",
         "Charlie looks up. 'Then we saved the sky for everyone. That is a bigger thing than I thought.' (Flag: told_charlie_sky)"),
        ("squad_flies", "Admit it. 'The Squad will fly too. We know that.'",
         "Charlie stops sketching. 'Then we gave them wings. I hope we also gave them a reason not to use them.' (Flag: admitted_squad_flies)"),
    ],
    "J13B.2e": [
        ("promise_count", "Promise it. 'The dead will be counted. I swear it.'",
         "Charlie breathes out. 'Then the ledger is safe, and so are the names in it.' (Flag: promised_count_dead)"),
        ("let_keep", "Let them keep it. 'A ledger is not worth a life.'",
         "Charlie looks away. 'Then the dead stay uncounted. I hope the ledger was worth it.' (Flag: let_squad_keep_ledger)"),
    ],
    "J13C.3a": [
        ("fly_with", "Fly with her. 'No one should cross an ocean alone.'",
         "Ava smiles. 'Then we fly with her. That is the whole point of a crew.' (Flag: would_fly_with_her)"),
        ("fly_alone", "Let her fly alone. 'Some crossings are meant to be alone.'",
         "Ava looks at the sky. 'Then she crossed it alone, and we only watched. I hope that was enough.' (Flag: let_her_fly_alone)"),
    ],
    "J13C.3b": [
        ("step_point", "The step was the point. 'One small step, and everything after it.'",
         "Dylan grins. 'Then the step was everything. I like that version.' (Flag: told_dylan_step)"),
        ("no_need", "It never needed us. 'The landing would have happened anyway.'",
         "Dylan looks down. 'Then we saved nothing, and only watched. I will think about that.' (Flag: told_dylan_no_need)"),
    ],
    "J13C.3c": [
        ("take_scrip", "Take it. 'Bandages and food. We need both.'",
         "The leader presses it into your hand. 'Then it is yours. Spend it on staying alive.' (Flag: took_scrip)"),
        ("refuse_scrip", "Refuse it. 'I did not save the telephone for money.'",
         "The leader pockets it again. 'Then you work for free, and the safe house eats anyway.' (Flag: refused_scrip)"),
    ],
    "J13C.3d": [
        ("set_far", "Set FAR's type. 'Let them read ours for once.'",
         "Dylan folds the proof. 'Then the town reads ours. I hope they believe it.' (Flag: set_far_type)"),
        ("set_squad", "Set the Squad's. 'Stay hidden. Live to print another day.'",
         "Dylan nods, slowly. 'Then we hide in their words. I hope no one reads them twice.' (Flag: set_squad_type)"),
    ],
    "J13C.3e": [
        ("leave_ice", "Leave it with the keeper. 'The cold is his. It stays his.'",
         "Charlie nods. 'Then the keeper keeps the cold, and the Squad goes without.' (Flag: left_ice_keeper)"),
        ("take_ice", "Take it for the safe house. 'We need it more than he does.'",
         "Charlie looks at his hands. 'Then the keeper is short, and we are cold in a warmer room.' (Flag: took_ice_short_keeper)"),
    ],
    "J18.3c": [
        ("lamp_lit", "It was lit. 'Every night. The log proves it.'",
         "Charlie smiles. 'Then the lamp was lit, and someone was watching. That is enough.' (Flag: told_daughter_lamp_lit)"),
        ("lamp_dark", "It was never lit. 'The log is a story, not a light.'",
         "Charlie goes quiet. 'Then the log is a lie, and she kept it anyway. I will not tell her.' (Flag: told_daughter_lamp_dark)"),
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
    "J11.2a": [("TRG_J11A_Rehearse1", "the manhole, with the distraction in"),
               ("TRG_J11A_Rehearse2", "the junction, with the distraction in"),
               ("TRG_J11A_Rehearse3", "the campus door, with the distraction in")],
    "J11B.3": [("TRG_J11B_Jump1", "car 1: the outside rail"),
               ("TRG_J11B_Jump2", "car 2: the roof edge"),
               ("TRG_J11B_Jump3", "car 3: the coupling")],
    "J11B.5": [("TRG_J11B_Climb1", "climb 1: the outside rail"),
               ("TRG_J11B_Climb2", "climb 2: the roof edge"),
               ("TRG_J11B_Climb3", "climb 3: the coupling")],
    "J11B.6": [("TRG_J11B_Girder1", "girder 1: the start of the beam"),
               ("TRG_J11B_Girder2", "girder 2: the cable grab"),
               ("TRG_J11B_Girder3", "girder 3: the gap jump")],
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
    "J16.1a": [("TRG_J16A_Climb1", "climb 1: the scaffold base"),
               ("TRG_J16A_Climb2", "climb 2: the first plank"),
               ("TRG_J16A_Climb3", "climb 3: the gap to the rail")],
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
    "TRG_J07_Textbook": ("puzzle", (-1500, 1000, GROUND), (300, 300, 240), "J07.1a", "", {"puzzle": "J07.1a"}),
    "TRG_J07_Photos": ("sight", (-1500, 1000, GROUND), (300, 300, 240), "J07.2", "Timeline Sight: the photos", {"hold": 3.0}),
    "TRG_J07A_Chair": ("sight", (-1250, 1000, GROUND), (300, 300, 240), "J07.2a", "Timeline Sight: Dad's chair", {"hold": 3.0}),
    "TRG_J07_Billboard": ("objective", (-500, 2000, GROUND), (300, 300, 240), "J07.3", "", {}),
    "TRG_J07A_Neighbour": ("dialogue", (-500, 2000, GROUND), (300, 300, 240), "J07.3a", "", {}),
    "TRG_J07_Run1": ("objective", (-1000, 1500, GROUND), (240, 240, 240), "J07.4", "", {}),
    "TRG_J07_Run2": ("objective", (0, 1500, GROUND), (240, 240, 240), "J07.4", "", {}),
    "TRG_J07_Run3": ("objective", (1500, 1500, GROUND), (300, 300, 240), "J07.4", "", {}),
    "TRG_J07_Ripple": ("shift", (1500, 1500, GROUND), (300, 300, 240), "J07.5", "", {"to": (1500, 1500, GROUND), "ripple": ("S1", "S2")}),
    "TRG_J08_Breach": ("combat", (2500, -2500, GROUND), (400, 400, 240), "J08.1", "", {"waves": [2], "shooter": "squad"}),
    "TRG_J08_Capone": ("objective", (2500, -2500, GROUND), (300, 300, 240), "J08.2", "", {}),
    "TRG_J08_RobberyNight": ("stealth", (-2500, -1500, GROUND), (400, 400, 240), "J08.3", "Watch from the side of the house", {}),
    "TRG_J08_Khan": ("sight", (2500, -2500, GROUND), (300, 300, 240), "J08.4", "Timeline Sight: the Khan flash — shown, not played", {"hold": 3.0}),
    "TRG_J08_Debrief": ("dialogue", (2500, -2500, GROUND), (300, 300, 240), "J08.5", "", {}),
    "TRG_J08A_Saw": ("dialogue", (2500, -2500, GROUND), (300, 300, 240), "J08.5a", "", {}),
    "TRG_J08_RiversWaits": ("hold", (-2500, -1500, GROUND), (400, 400, 240), "J08.6", "Rivers waits in the dark", {"hold": 4.0}),
    "TRG_J08_Ambush": ("combat", (-2500, -1500, GROUND), (400, 400, 240), "J08.7", "", {"waves": [2], "shooter": "rivers"}),
    "TRG_J08_IsabellaLives": ("objective", (-2500, -1500, GROUND), (300, 300, 240), "J08.8", "", {}),
    "TRG_J08_Collapse": ("hold", (-2500, -1500, GROUND), (300, 300, 240), "J08.9", "Crossing back", {"hold": 3.0}),
    "TRG_J08A_Other": ("sight", (-2500, -1500, GROUND), (300, 300, 240), "J08.9a", "Timeline Sight: the other version of the night", {"hold": 3.0}),
    "TRG_J09_Persuade": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.1", "", {}),
    "TRG_J09A_Joke": ("dialogue", (1250, 1500, GROUND), (300, 300, 240), "J09.1a", "", {}),
    "TRG_J09_Chalk": ("puzzle", (1500, 1500, GROUND), (300, 300, 240), "J09.2", "", {"puzzle": "J09.2"}),
    "TRG_J09_Ava": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.3", "", {}),
    "TRG_J09A_Headache": ("sight", (1500, 1250, GROUND), (300, 300, 240), "J09.3a", "Timeline Sight: Ava's headache", {"hold": 3.0}),
    "TRG_J09_Textbook": ("sight", (1500, 1500, GROUND), (300, 300, 240), "J09.4", "Timeline Sight: the textbook", {"hold": 3.0}),
    "TRG_J9B_Survivor1": ("objective", (-1000, 1000, GROUND), (240, 240, 240), "J9B.1", "", {}),
    "TRG_J9B_Survivor2": ("objective", (0, 0, GROUND), (240, 240, 240), "J9B.1", "", {}),
    "TRG_J9B_Survivor3": ("objective", (1000, 1000, GROUND), (240, 240, 240), "J9B.1", "", {}),
    "TRG_J9B_Market": ("stealth", (-1000, 1000, GROUND), (400, 400, 240), "J9B.1a", "Stay out of the foot patrol's sight", {}),
    "TRG_J9B_Guide": ("objective", (-1000, -1000, GROUND), (300, 300, 240), "J9B.2", "", {}),
    "TRG_J9BA_Price": ("dialogue", (-1000, -1000, GROUND), (300, 300, 240), "J9B.2a", "", {}),
    "TRG_J9B_Echo1": ("sight", (-2000, 2000, GROUND), (160, 160, 200), "J9B.3", "Echo 1", {"hold": 2.0}),
    "TRG_J9B_Echo2": ("sight", (1000, -1000, GROUND), (160, 160, 200), "J9B.3", "Echo 2", {"hold": 2.0}),
    "TRG_J9B_Echo3": ("sight", (2000, 2000, GROUND), (160, 160, 200), "J9B.3", "Echo 3", {"hold": 2.0}),
    "TRG_J10_Wheel": ("vehicle", (0, -1000, GROUND), (400, 400, 240), "J10.1", "", {"route": "convoy"}),
    "TRG_J10_Ram": ("combat", (500, -1000, GROUND), (400, 400, 240), "J10.2", "", {"waves": [2], "shooter": "squad"}),
    "TRG_J10_Gates": ("objective", (1500, -1000, GROUND), (300, 300, 240), "J10.3", "", {}),
    "TRG_J10A_Hand": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J10.3a", "", {}),
    "TRG_J10_PIT": ("combat", (750, -1000, GROUND), (400, 400, 240), "J10.4", "", {"waves": [1], "shooter": "squad"}),
    "TRG_J10_Defib": ("hold", (1000, -1000, GROUND), (400, 400, 240), "J10.5", "Defib — Rivers' blurry first-person view", {"hold": 5.0}),
    "TRG_J10_Ram2": ("combat", (1250, -1000, GROUND), (400, 400, 240), "J10.6", "", {"waves": [2], "shooter": "squad"}),
    "TRG_J10_Heli": ("objective", (1750, -1000, GROUND), (300, 300, 240), "J10.7", "", {}),
    "TRG_J10A_Gates": ("objective", (1750, -1000, GROUND), (300, 300, 240), "J10.7a", "", {}),
    "TRG_J10_Revived": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J10.8", "", {}),
    "TRG_J11_Map": ("puzzle", (-1500, 0, GROUND), (300, 300, 240), "J11.1", "", {"puzzle": "J11.1"}),
    "TRG_J11A_Exits": ("puzzle", (-1250, 0, GROUND), (300, 300, 240), "J11.1a", "", {"puzzle": "J11.1a"}),
    "TRG_J11_Rehearse1": ("objective", (-1500, 0, GROUND), (240, 240, 240), "J11.2", "", {}),
    "TRG_J11_Rehearse2": ("objective", (0, 0, GROUND), (240, 240, 240), "J11.2", "", {}),
    "TRG_J11_Rehearse3": ("objective", (1500, 0, GROUND), (240, 240, 240), "J11.2", "", {}),
    "TRG_J11A_Rehearse1": ("objective", (-1500, 0, GROUND), (240, 240, 240), "J11.2a", "", {}),
    "TRG_J11A_Rehearse2": ("objective", (0, 0, GROUND), (240, 240, 240), "J11.2a", "", {}),
    "TRG_J11A_Rehearse3": ("objective", (1500, 0, GROUND), (240, 240, 240), "J11.2a", "", {}),
    "TRG_J11_Choose": ("dialogue", (-1500, 0, GROUND), (300, 300, 240), "J11.3", "", {}),
    "TRG_J11A_Map": ("dialogue", (-1250, 0, GROUND), (300, 300, 240), "J11.2b", "", {}),
    "TRG_J11A_Names": ("dialogue", (-1500, 0, GROUND), (300, 300, 240), "J11.3a", "", {}),
    "TRG_J11A_Route": ("dialogue", (-1500, 0, GROUND), (300, 300, 240), "J11.3b", "", {}),
    "TRG_J11B_Train": ("objective", (0, -2000, GROUND), (300, 300, 240), "J11B.1", "", {}),
    "TRG_J11B_Ripple": ("shift", (0, -2000, GROUND), (300, 300, 240), "J11B.2", "", {"to": (0, -2000, GROUND), "ripple": ("S2", "S2a")}),
    "TRG_J11B_Jump1": ("objective", (250, -2000, GROUND), (200, 200, 240), "J11B.3", "", {}),
    "TRG_J11B_Jump2": ("objective", (500, -2000, GROUND), (200, 200, 240), "J11B.3", "", {}),
    "TRG_J11B_Jump3": ("objective", (750, -2000, GROUND), (200, 200, 240), "J11B.3", "", {}),
    "TRG_J11B_Leap": ("objective", (1000, -2000, GROUND), (300, 300, 240), "J11B.4", "", {}),
    "TRG_J11B_Climb1": ("objective", (250, -1900, GROUND), (200, 200, 240), "J11B.5", "", {}),
    "TRG_J11B_Climb2": ("objective", (500, -1900, GROUND), (200, 200, 240), "J11B.5", "", {}),
    "TRG_J11B_Climb3": ("objective", (750, -1900, GROUND), (200, 200, 240), "J11B.5", "", {}),
    "TRG_J11B_Girder1": ("objective", (1250, -2000, GROUND), (200, 200, 240), "J11B.6", "", {}),
    "TRG_J11B_Girder2": ("objective", (1500, -2000, GROUND), (200, 200, 240), "J11B.6", "", {}),
    "TRG_J11B_Girder3": ("objective", (1750, -2000, GROUND), (200, 200, 240), "J11B.6", "", {}),
    "TRG_J11B_Collapse": ("hold", (2000, -2000, GROUND), (400, 400, 240), "J11B.7", "The station erases behind you", {"hold": 4.0}),
    "TRG_J12_Bridge": ("stealth", (-1500, -1000, GROUND), (400, 400, 240), "J12.1", "Stay out of the patrol's sight", {}),
    "TRG_J12A_Whisper": ("dialogue", (-1250, -1000, GROUND), (300, 300, 240), "J12.1a", "", {}),
    "TRG_J12_Bagged": ("hold", (0, 0, GROUND), (300, 300, 240), "J12.2", "Bagged", {"hold": 3.0}),
    "TRG_J12_DNA": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J12.3", "", {}),
    "TRG_J12A_After": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J12.3a", "", {}),
    "TRG_J13_Breach": ("combat", (0, 0, GROUND), (500, 500, 240), "J13.1", "", {"waves": [3], "shooter": "josh"}),
    "TRG_J13A_Stand": ("combat", (250, 0, GROUND), (400, 400, 240), "J13.1a", "", {"waves": [1], "shooter": "josh"}),
    "TRG_J13A_Name": ("dialogue", (250, 0, GROUND), (300, 300, 240), "J13.1b", "", {}),
    "TRG_J13_Smoke1": ("objective", (0, 0, GROUND), (240, 240, 240), "J13.2", "", {}),
    "TRG_J13_Smoke2": ("objective", (250, 250, GROUND), (240, 240, 240), "J13.2", "", {}),
    "TRG_J13_Smoke3": ("objective", (500, 500, GROUND), (240, 240, 240), "J13.2", "", {}),
    "TRG_J13_Knife": ("dialogue", (500, 500, GROUND), (300, 300, 240), "J13.3", "", {"timed": 10.0}),
    "TRG_J13A_Trust": ("dialogue", (500, 500, GROUND), (300, 300, 240), "J13.3a", "", {}),
    "TRG_J13A_Smoke": ("dialogue", (500, 500, GROUND), (300, 300, 240), "J13.2a", "", {}),
    "TRG_J13A_Leader": ("dialogue", (500, 500, GROUND), (300, 300, 240), "J13.3b", "", {}),
    "TRG_J13B_Yard1": ("objective", (1000, -1000, GROUND), (240, 240, 240), "J13B.1", "", {}),
    "TRG_J13B_Yard2": ("objective", (1250, -1000, GROUND), (240, 240, 240), "J13B.1", "", {}),
    "TRG_J13B_Yard3": ("objective", (1500, -1000, GROUND), (240, 240, 240), "J13B.1", "", {}),
    "TRG_J13B_Hands": ("hold", (1500, -1000, GROUND), (300, 300, 240), "J13B.1a", "Steadying her hands", {"hold": 3.0}),
    "TRG_J13BA_Wires": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J13B.1b", "", {}),
    "TRG_J13B_Rig": ("hold", (1500, -1000, GROUND), (300, 300, 240), "J13B.2", "Calibrating the rig", {"hold": 5.0}),
    "TRG_J13C_Home": ("objective", (-2500, -1500, GROUND), (300, 300, 240), "J13C.1", "", {}),
    "TRG_J13CA_Porch": ("sight", (-2500, -1500, GROUND), (300, 300, 240), "J13C.1a", "Timeline Sight: the porch light, still on", {"hold": 3.0}),
    "TRG_J13C_Ripple": ("shift", (-2500, -1500, GROUND), (300, 300, 240), "J13C.2", "", {"to": (-2500, -1500, GROUND), "ripple": ("S3", "S3a")}),
    "TRG_J13C_Roof1": ("objective", (-2500, -1500, GROUND), (200, 200, 240), "J13C.3", "", {}),
    "TRG_J13C_Roof2": ("objective", (-2250, -1250, GROUND), (200, 200, 240), "J13C.3", "", {}),
    "TRG_J13C_Roof3": ("objective", (-2000, -1000, GROUND), (200, 200, 240), "J13C.3", "", {}),
    "TRG_J14_March": ("hold", (-1500, 0, GROUND), (400, 400, 240), "J14.1", "Holding the line with the crowd", {"hold": 10.0}),
    "TRG_J14A_Crowd": ("dialogue", (-1500, 0, GROUND), (300, 300, 240), "J14.1a", "", {}),
    "TRG_J14_Manhole": ("objective", (1500, 0, GROUND), (300, 300, 240), "J14.2", "", {}),
    "TRG_J14A_Guide": ("dialogue", (1500, 0, GROUND), (300, 300, 240), "J14.2a", "", {}),
    "TRG_J14_Sewer1": ("objective", (0, 0, GROUND), (240, 240, 240), "J14.3", "", {}),
    "TRG_J14_Sewer2": ("objective", (750, 0, GROUND), (240, 240, 240), "J14.3", "", {}),
    "TRG_J14_Sewer3": ("objective", (1500, 0, GROUND), (240, 240, 240), "J14.3", "", {}),
    "TRG_J14_Peek": ("sight", (1500, 0, GROUND), (300, 300, 240), "J14.4", "Timeline Sight: the manhole peek", {"hold": 3.0}),
    "TRG_J15_Tail1": ("objective", (-1500, 500, GROUND), (240, 240, 240), "J15.1", "", {}),
    "TRG_J15_Tail2": ("objective", (-1000, 500, GROUND), (240, 240, 240), "J15.1", "", {}),
    "TRG_J15_Keycard": ("collectible", (-1000, 500, GROUND), (160, 160, 200), "J15.2", "The keycard.", {"mesh": "J_Keycard"}),
    "TRG_J15A_Counts": ("dialogue", (-1000, 500, GROUND), (300, 300, 240), "J15.2a", "", {}),
    "TRG_J15_Camera": ("stealth", (-1000, -1000, GROUND), (400, 400, 240), "J15.3", "Move only when Ava says the hall is clear", {}),
    "TRG_J15A_LastCall": ("dialogue", (-1000, -1000, GROUND), (300, 300, 240), "J15.3a", "", {}),
    "TRG_J15_Ava": ("objective", (-1000, -1000, GROUND), (300, 300, 240), "J15.4", "", {}),
    "TRG_J16_Spider": ("spider", (0, 0, GROUND), (600, 600, 240), "J16.1", "", {"hold": 5.0}),
    "TRG_J16A_Climb1": ("objective", (500, -200, GROUND), (200, 200, 240), "J16.1a", "", {}),
    "TRG_J16A_Echo": ("dialogue", (500, -200, GROUND), (300, 300, 240), "J16.1b", "", {}),
    "TRG_J16A_Climb2": ("objective", (750, -200, GROUND), (200, 200, 240), "J16.1a", "", {}),
    "TRG_J16A_Climb3": ("objective", (1000, 0, GROUND), (200, 200, 240), "J16.1a", "", {}),
    "TRG_J16_Elevator": ("elevator", (1000, 0, GROUND), (400, 400, 240), "J16.2", "", {}),
    "TRG_J16A_Song": ("dialogue", (1000, 0, GROUND), (300, 300, 240), "J16.2a", "", {}),
    "TRG_J16_Stairs1": ("objective", (1500, 0, GROUND), (240, 240, 240), "J16.3", "", {}),
    "TRG_J16_Stairs2": ("objective", (2000, 0, GROUND), (240, 240, 240), "J16.3", "", {}),
    "TRG_J16A_Stairs": ("dialogue", (2000, 0, GROUND), (300, 300, 240), "J16.3a", "", {}),
    "TRG_J17_Confront": ("dialogue", (2500, 0, GROUND), (300, 300, 240), "J17.1", "", {}),
    "TRG_J17A_Isabella": ("dialogue", (2500, 0, GROUND), (300, 300, 240), "J17.1a", "", {}),
    "TRG_J17A_Apology": ("dialogue", (2500, 0, GROUND), (300, 300, 240), "J17.1b", "", {}),
    "TRG_J17A_Lab": ("objective", (2500, 0, GROUND), (300, 300, 240), "J17.2a", "", {}),
    "TRG_J17_Suicide": ("objective", (2500, 0, GROUND), (300, 300, 240), "J17.2", "", {}),
    "TRG_J17_Portal": ("puzzle", (2500, 0, GROUND), (300, 300, 240), "J17.3", "", {"puzzle": "J17.3"}),
    "TRG_J17A_Hesitates": ("dialogue", (2500, 0, GROUND), (300, 300, 240), "J17.3a", "", {}),
    "TRG_J17_Jump": ("shift", (2500, 0, GROUND), (300, 300, 240), "J17.4", "", {"to": (-2000, 0, GROUND), "ripple": ("S4", "S5")}),
    "TRG_J18_Street": ("objective", (-2000, 0, GROUND), (300, 300, 240), "J18.1", "", {}),
    "TRG_J18_Outfits": ("puzzle", (-2000, 0, GROUND), (300, 300, 240), "J18.1a", "", {"puzzle": "J18.1a"}),
    "TRG_J18_Shop1": ("objective", (-500, 500, GROUND), (200, 200, 240), "J18.2", "", {}),
    "TRG_J18_Shop2": ("objective", (-250, 500, GROUND), (200, 200, 240), "J18.2", "", {}),
    "TRG_J18A_Dylan": ("dialogue", (0, 500, GROUND), (300, 300, 240), "J18.2a", "", {}),
    "TRG_J18_Commander": ("stealth", (-500, 500, GROUND), (400, 400, 240), "J18.3", "The Commander questions the cashier", {}),
    "TRG_J18A_Cashier": ("dialogue", (-500, 500, GROUND), (300, 300, 240), "J18.3a", "", {}),
    "TRG_J19_Ask1": ("objective", (1500, 0, GROUND), (240, 240, 240), "J19.1", "", {}),
    "TRG_J19_Ask2": ("objective", (2000, 0, GROUND), (240, 240, 240), "J19.1", "", {}),
    "TRG_J19_Argue": ("dialogue", (2000, 0, GROUND), (300, 300, 240), "J19.2", "", {}),
    "TRG_J19A_Doubt": ("dialogue", (2000, 0, GROUND), (300, 300, 240), "J19.2a", "", {}),
    "TRG_J19_Escape1": ("objective", (2250, -250, GROUND), (240, 240, 240), "J19.3", "", {}),
    "TRG_J19_Escape2": ("objective", (2500, -500, GROUND), (240, 240, 240), "J19.3", "", {}),
    "TRG_J19A_Joke": ("dialogue", (2500, -500, GROUND), (300, 300, 240), "J19.3a", "", {}),
    "TRG_J19_Library": ("shift", (2500, -500, GROUND), (300, 300, 240), "J19.4", "", {"to": (2500, -500, GROUND)}),
    "TRG_JE_Home": ("objective", (-2000, 0, GROUND), (300, 300, 240), "JE.1", "", {}),
    "TRG_JEA_Cooking": ("objective", (-1750, 0, GROUND), (300, 300, 240), "JE.1a", "", {}),
    "TRG_JE_Speech": ("dialogue", (5000, 0, GROUND), (300, 300, 240), "JE.2", "", {"timed": 10.0}),
    "TRG_JE_Ava": ("dialogue", (5000, 0, GROUND), (300, 300, 240), "JE.3", "", {}),
    # Sprint 5 of the third 10 (Josh deepening 4): one trigger per new
    # beat. Centres sit on the beat's checkpoint, inside the map bounds
    # (Riverside/FAR/Sewers/Campus/Miami/Gala all checked).
    "TRG_J07A_Survivor": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J07.4a", "", {}),
    "TRG_J09A_Page": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.4a", "", {}),
    "TRG_J9BA_Letter": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J9B.3a", "", {}),
    "TRG_J10A_Driver": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J10.8a", "", {}),
    "TRG_J11BA_Ground": ("objective", (2000, -2000, GROUND), (300, 300, 240), "J11B.7a", "", {}),
    "TRG_J12A_Test": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J12.3b", "", {}),
    "TRG_J13BA_Jump": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J13B.2a", "", {}),
    "TRG_J14A_Door": ("dialogue", (1500, 0, GROUND), (300, 300, 240), "J14.4a", "", {}),
    "TRG_J15A_Hall": ("objective", (-1000, -1000, GROUND), (300, 300, 240), "J15.4a", "", {}),
    "TRG_J18A_Tip": ("dialogue", (-500, 500, GROUND), (300, 300, 240), "J18.3b", "", {}),
    "TRG_J19A_Ask": ("dialogue", (2000, 0, GROUND), (300, 300, 240), "J19.1a", "", {}),
    "TRG_JEA_Mom": ("dialogue", (-1750, 0, GROUND), (300, 300, 240), "JE.1b", "", {}),
    # Josh deepening 5: one trigger per new beat, centre = the
    # anchor beat's checkpoint, same shape as deepening 4.
    "TRG_J07B_Neighbour": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J07.5a", "", {}),
    "TRG_J08B_Hands": ("dialogue", (-2500, -1500, GROUND), (300, 300, 240), "J08.6a", "", {}),
    "TRG_J09B_Radio": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.4b", "", {}),
    "TRG_J9BB_Shelter": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J9B.3b", "", {}),
    "TRG_J10B_Name": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J10.8b", "", {}),
    "TRG_J11B_Weak": ("dialogue", (-1250, 0, GROUND), (300, 300, 240), "J11.2c", "", {}),
    "TRG_J12B_Light": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J12.3c", "", {}),
    "TRG_J13B_Coffee": ("dialogue", (500, 500, GROUND), (300, 300, 240), "J13.3c", "", {}),
    "TRG_J13CB_Street": ("objective", (-2500, -1500, GROUND), (300, 300, 240), "J13C.2a", "", {}),
    "TRG_J14B_First": ("dialogue", (1500, 0, GROUND), (300, 300, 240), "J14.4b", "", {}),
    "TRG_J16B_Key": ("objective", (2000, 0, GROUND), (300, 300, 240), "J16.3b", "", {}),
    "TRG_J17B_Date": ("dialogue", (2500, 0, GROUND), (300, 300, 240), "J17.2b", "", {}),
    "TRG_J09C_Captain": ("dialogue", (1500, 1500, GROUND), (300, 300, 240), "J09.4c", "", {}),
    "TRG_J12C_Clock": ("dialogue", (0, 0, GROUND), (300, 300, 240), "J12.3d", "", {}),
    "TRG_J13B_Bell": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J13B.2b", "", {}),
    "TRG_J13B_Edison": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J13B.2c", "", {}),
    "TRG_J13B_Wright": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J13B.2d", "", {}),
    "TRG_J13B_Ledger": ("dialogue", (1500, -1000, GROUND), (300, 300, 240), "J13B.2e", "", {}),
    "TRG_J13C_Earhart": ("dialogue", (-2000, -1000, GROUND), (300, 300, 240), "J13C.3a", "", {}),
    "TRG_J13C_Armstrong": ("dialogue", (-2000, -1000, GROUND), (300, 300, 240), "J13C.3b", "", {}),
    "TRG_J13C_Scrip": ("dialogue", (-2000, -1000, GROUND), (300, 300, 240), "J13C.3c", "", {}),
    "TRG_J13C_Type": ("dialogue", (-2000, -1000, GROUND), (300, 300, 240), "J13C.3d", "", {}),
    "TRG_J13C_Ice": ("dialogue", (-2000, -1000, GROUND), (300, 300, 240), "J13C.3e", "", {}),
    "TRG_J18C_Daughter": ("dialogue", (-500, 500, GROUND), (300, 300, 240), "J18.3c", "", {}),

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
