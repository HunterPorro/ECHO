"""Side quests as playable beats (data, no `unreal` import).

quests.py says WHAT each quest is; this module says HOW you play it:
every quest is a short chain of beats in the same shape as
trial1_beats.BEATS / intro_beats.BEATS, so quest_runtime.py can run them
with the same trigger kinds the other directors use.

Maps: everything runs on L_Hub_Lakemont (hub_levels.py), the wide-linear
hub between chapters. Rooftop beats sit at z 420 (the hub's roof line);
everything else is at ground z 120.

Beat kinds (quest_runtime.py implements each):
    objective    walk into the trigger
    hold         stand in the trigger for `hold` seconds (see TRIGGERS extra)
    checklist    enter each listed trigger once (posters, convoy scouts, echoes)
    dialogue     prints the choices, records the FIRST option as the v0.1
                 pick (same placeholder as intro_runtime.py) — a real
                 choice widget is a laptop task
    sight        Timeline Sight: hold 3 s, +3 headache (game_state), the
                 world shows you what is not there
    collectible  pick up the object (the prototype, an echo)

A beat's `quest` field is its quest id in quests.py, and `order` is its
position in that quest's chain. The runtime only offers a quest's next
beat, in order, while the current timeline state is in that quest's
`available_in` — otherwise the quest is expired (see quests.py) and the
director says so plainly.
"""
from . import quests as Q

MAP_HUB = "L_Hub_Lakemont"
GROUND = 120.0
ROOF = 420.0

# (x0, x1, y0, y1, z0, z1) — the hub greybox. The validator checks every
# quest trigger against these bounds.
MAP_BOUNDS = {MAP_HUB: (-3000.0, 3000.0, -3000.0, 3000.0, 0.0, 900.0)}

MARKS = {
    "PlayerStart": (-1500, 500, GROUND, 0),
    "Bodega": (-1500, 1000, GROUND, 0),            # Lucky Star, Riverside
    "FARBasement": (-2000, -500, GROUND, 90),      # FAR printer / contact
    "LabDoor": (-2200, 1500, GROUND, 180),         # Riverside lab, service door
    "Substation": (2000, 2000, GROUND, 0),         # Downtown lab power
    "Wall": (2500, 0, GROUND, -90),                # Rivers Industries wall
    "Protest": (2200, 500, GROUND, -90),
    "SafeHouse": (1500, -2000, GROUND, 180),
    "SeamAlley": (-1500, 500, GROUND, 0),          # the ghost-lab seam
    "GhostLab": (-2800, -2500, GROUND, 45),        # the lab that is not there
    "Checkpoint": (1500, 500, GROUND, -90),        # Death Squad checkpoint
    "RadioRoof": (2500, -300, ROOF, -90),          # the jammer, on the wall
    "Triage": (1800, -1000, GROUND, 180),
}

# Beat dicts: id, quest, name, objective, trigger, mechanic, on_start,
# on_done, checkpoint. `trigger` is a TRIGGERS key (or, for checklist
# beats, the first entry's key — the runtime reads CHECKLIST[beat id]).
BEATS = [
    # ---- Q_LAB_COURIER: follow, photograph, deliver ----
    {"id": "Q_LAB_COURIER.B1", "quest": "Q_LAB_COURIER", "name": "The Courier",
     "objective": "Follow the courier from the bodega. Do not be seen.",
     "trigger": "TRG_QC_Follow1", "mechanic": "follow (checklist): reach each waypoint the courier passes",
     "on_start": "There he is. Samples case, grey coat. Keep your distance.",
     "on_done": "He went in the service door. You know where the lab is now.",
     "checkpoint": (-1500, 1000, GROUND, 0)},
    {"id": "Q_LAB_COURIER.B2", "quest": "Q_LAB_COURIER", "name": "The Door",
     "objective": "Photograph the lab door.", "trigger": "TRG_QC_Photo",
     "mechanic": "hold (2 s): frame the door, hold still",
     "on_start": "", "on_done": "Got it. Door, signage, the delivery slot.",
     "checkpoint": (-2200, 1500, GROUND, 180)},
    {"id": "Q_LAB_COURIER.B3", "quest": "Q_LAB_COURIER", "name": "Deliver",
     "objective": "Get the photos to the FAR contact.", "trigger": "TRG_QC_Deliver",
     "mechanic": "walk", "on_start": "",
     "on_done": "FAR trust +1. The lab location is unlocked.",
     "checkpoint": (-2000, -500, GROUND, 90)},
    # ---- Q_LAB_MEDIC: reach, escort, deliver ----
    {"id": "Q_LAB_MEDIC.B1", "quest": "Q_LAB_MEDIC", "name": "The Service Door",
     "objective": "Reach the lab service entrance at night.", "trigger": "TRG_QM_Entrance",
     "mechanic": "stealth: hold (3 s) at the door, no alarms",
     "on_start": "Night. The lab hums. The service door is unguarded — for now.",
     "on_done": "She is waiting inside. Hood up, bag packed.",
     "checkpoint": (-2200, 1500, GROUND, 180)},
    {"id": "Q_LAB_MEDIC.B2", "quest": "Q_LAB_MEDIC", "name": "The Escort",
     "objective": "Escort the medic out. No alarms.", "trigger": "TRG_QM_Escort1",
     "mechanic": "escort (checklist): she follows you — reach each waypoint",
     "on_start": "She is behind you. Walk like you belong here.",
     "on_done": "Out. She is shaking, but she is out.",
     "checkpoint": (-2000, -500, GROUND, 90)},
    {"id": "Q_LAB_MEDIC.B3", "quest": "Q_LAB_MEDIC", "name": "The Records",
     "objective": "Deliver the trial records to the FAR.", "trigger": "TRG_QM_Deliver",
     "mechanic": "walk", "on_start": "",
     "on_done": "FAR trust +1. The trial records are the lab's own words.",
     "checkpoint": (-2000, -500, GROUND, 90)},
    # ---- Q_LAB_POWER: rooftops, cut, raid ----
    {"id": "Q_LAB_POWER.B1", "quest": "Q_LAB_POWER", "name": "The Roofs",
     "objective": "Reach the substation. Rooftops — no street route.",
     "trigger": "TRG_QP_Substation", "mechanic": "climb: reach the roof trigger",
     "on_start": "The substation is under the plaza. The street is watched.",
     "on_done": "You are above it. The hum is in your teeth.",
     "checkpoint": (2000, 2000, GROUND, 0)},
    {"id": "Q_LAB_POWER.B2", "quest": "Q_LAB_POWER", "name": "Cut the Power",
     "objective": "Cut the power. Sixty seconds before the backup kicks in.",
     "trigger": "TRG_QP_Cut", "mechanic": "hold (10 s): the cut, while the backup counts down",
     "on_start": "Sixty seconds. Then the lab wakes up.",
     "on_done": "Dark. The whole block went dark. Go.",
     "checkpoint": (2000, 2000, GROUND, 0)},
    {"id": "Q_LAB_POWER.B3", "quest": "Q_LAB_POWER", "name": "The Raid",
     "objective": "Raid the lab while it is dark.", "trigger": "TRG_QP_Raid",
     "mechanic": "walk", "on_start": "",
     "on_done": "FAR trust +1. The Downtown lab is gone.",
     "checkpoint": (-2200, 1500, GROUND, 180)},
    # ---- Q_LAB_GHOST: the seam, the lab that is not there ----
    {"id": "Q_LAB_GHOST.B1", "quest": "Q_LAB_GHOST", "name": "The Seam",
     "objective": "Find the seam. Timeline Sight, in the alley behind the bodega.",
     "trigger": "TRG_QG_Seam", "mechanic": "sight: hold (3 s), +3 headache",
     "on_start": "Witmore said: look where the timeline is thin.",
     "on_done": "There. A door that is not a door.",
     "checkpoint": (-1500, 500, GROUND, 0)},
    {"id": "Q_LAB_GHOST.B2", "quest": "Q_LAB_GHOST", "name": "Step Through",
     "objective": "Step through. The lab is there, and it is not.",
     "trigger": "TRG_QG_Step", "mechanic": "shift: the seam opens; you are teleported to the ghost lab",
     "on_start": "", "on_done": "White rooms. No windows. Nobody here — and everybody.",
     "checkpoint": (-2800, -2500, GROUND, 45)},
    {"id": "Q_LAB_GHOST.B3", "quest": "Q_LAB_GHOST", "name": "The Prototype",
     "objective": "Take the prototype. Leave no trace.", "trigger": "TRG_QG_Prototype",
     "mechanic": "collectible", "on_start": "",
     "on_done": "The prototype is in your bag. It hums like the substation.",
     "checkpoint": (-2800, -2500, GROUND, 45)},
    {"id": "Q_LAB_GHOST.B4", "quest": "Q_LAB_GHOST", "name": "Out",
     "objective": "Get out the way you came in.", "trigger": "TRG_QG_Out",
     "mechanic": "walk", "on_start": "",
     "on_done": "FAR trust +1. Witmore will want to see that.",
     "checkpoint": (-1500, 500, GROUND, 0)},
    # ---- Q_FAR_POSTERS: five posters, three districts ----
    {"id": "Q_FAR_POSTERS.B1", "quest": "Q_FAR_POSTERS", "name": "The Stack",
     "objective": "Collect the posters from the basement.", "trigger": "TRG_QF_Collect",
     "mechanic": "walk", "on_start": "The printer hands you the stack. Five. Do not get caught.",
     "on_done": "Five posters. Wet glue, fresh ink.",
     "checkpoint": (-2000, -500, GROUND, 90)},
    {"id": "Q_FAR_POSTERS.B2", "quest": "Q_FAR_POSTERS", "name": "Paper Walls",
     "objective": "Put up 5 posters (Downtown, Riverside, Harbor).",
     "trigger": "TRG_QF_Poster1", "mechanic": "checklist: one poster per spot",
     "on_start": "", "on_done": "Five up. The city will see it before the wall does.",
     "checkpoint": (-2000, -500, GROUND, 90)},
    {"id": "Q_FAR_POSTERS.B3", "quest": "Q_FAR_POSTERS", "name": "Back to the Basement",
     "objective": "Meet the printer back at the basement.", "trigger": "TRG_QF_Return",
     "mechanic": "walk", "on_start": "",
     "on_done": "FAR trust +1. The protest crowd at the wall will be bigger.",
     "checkpoint": (-2000, -500, GROUND, 90)},
    # ---- Q_FAR_RADIO: climb, jam, broadcast ----
    {"id": "Q_FAR_RADIO.B1", "quest": "Q_FAR_RADIO", "name": "The Wall, at Night",
     "objective": "Climb the wall. Rooftops, at night.", "trigger": "TRG_QR_Climb",
     "mechanic": "climb: reach the roof trigger", "on_start": "The jammer is on the wall roof.",
     "on_done": "You are up. The city is below you, lit and quiet.",
     "checkpoint": (2500, -300, ROOF, -90)},
    {"id": "Q_FAR_RADIO.B2", "quest": "Q_FAR_RADIO", "name": "The Jammer",
     "objective": "Disable the jammer. Hold, while the patrol passes.",
     "trigger": "TRG_QR_Jammer", "mechanic": "hold (10 s)",
     "on_start": "The patrol is below. Do not move.", "on_done": "The jammer is dead. The air is open.",
     "checkpoint": (2500, -300, ROOF, -90)},
    {"id": "Q_FAR_RADIO.B3", "quest": "Q_FAR_RADIO", "name": "Sixty Seconds",
     "objective": "Broadcast for 60 s.", "trigger": "TRG_QR_Broadcast",
     "mechanic": "hold (10 s, standing in for the 60 s broadcast)",
     "on_start": "You are live. Sixty seconds. Say it plain.",
     "on_done": "FAR trust +2. The city heard the FAR.",
     "checkpoint": (2500, -300, ROOF, -90)},
    # ---- Q_FAR_CONVOY: scout, choose, deliver ----
    {"id": "Q_FAR_CONVOY.B1", "quest": "Q_FAR_CONVOY", "name": "The Route",
     "objective": "Scout the convoy route. Three checkpoints.",
     "trigger": "TRG_QV_Scout1", "mechanic": "checklist: reach all three checkpoints",
     "on_start": "Every night, same road. Learn it before you touch it.",
     "on_done": "Three checkpoints. You know the road better than they do.",
     "checkpoint": (-1000, -1500, GROUND, 0)},
    {"id": "Q_FAR_CONVOY.B2", "quest": "Q_FAR_CONVOY", "name": "Ambush or Sabotage",
     "objective": "Choose: ambush, or sabotage the road and walk away.",
     "trigger": "TRG_QV_Choose", "mechanic": "dialogue: the choice is the beat",
     "on_start": "", "on_done": "Choice made. No going back on it.",
     "checkpoint": (1000, -1500, GROUND, 0)},
    {"id": "Q_FAR_CONVOY.B3", "quest": "Q_FAR_CONVOY", "name": "The Supplies",
     "objective": "Get the supplies (or the intel) to the safe house.",
     "trigger": "TRG_QV_Deliver", "mechanic": "walk", "on_start": "",
     "on_done": "FAR trust +2. Convoy supplies — or convoy intel.",
     "checkpoint": (1500, -2000, GROUND, 180)},
    # ---- Q_FAR_WALL: the protest ----
    {"id": "Q_FAR_WALL.B1", "quest": "Q_FAR_WALL", "name": "Through the Checkpoint",
     "objective": "Reach the protest. Through the checkpoint, without a fight.",
     "trigger": "TRG_QW_Protest", "mechanic": "walk (the checkpoint watches)",
     "on_start": "The crowd is unarmed. The Death Squad is on the wall.",
     "on_done": "You are in the crowd. They are singing.",
     "checkpoint": (2200, 500, GROUND, -90)},
    {"id": "Q_FAR_WALL.B2", "quest": "Q_FAR_WALL", "name": "Hold the Line",
     "objective": "Hold the line. Keep the crowd from charging the wall.",
     "trigger": "TRG_QW_Hold", "mechanic": "hold (10 s): stand with the crowd",
     "on_start": "Do not let them charge. Not yet.",
     "on_done": "They held. Nobody charged. Nobody died — yet.",
     "checkpoint": (2200, 500, GROUND, -90)},
    {"id": "Q_FAR_WALL.B3", "quest": "Q_FAR_WALL", "name": "The Injured",
     "objective": "Get the injured out when the Squad opens fire.",
     "trigger": "TRG_QW_Triage", "mechanic": "walk",
     "on_start": "Shots. Move.", "on_done": "FAR trust +2. The protest survives.",
     "checkpoint": (1800, -1000, GROUND, 180)},
    # ---- Q_WORLD_ECHO: ten echoes ----
    {"id": "Q_WORLD_ECHO.B1", "quest": "Q_WORLD_ECHO", "name": "The Echoes",
     "objective": "Find 10 echoes across Lakemont (Timeline Sight).",
     "trigger": "TRG_QE_Echo1", "mechanic": "checklist: one echo per spot (Timeline Sight shows it on entry)",
     "on_start": "Timeline Sight shows you moments from the other timeline, frozen in place.",
     "on_done": "Ten echoes. Ten pieces of the timeline that was.",
     "checkpoint": (-1500, 500, GROUND, 0)},
    # ---- Q_HUB_TWODADS: an afternoon with Dad (S1) ----
    {"id": "Q_HUB_TWODADS.B1", "quest": "Q_HUB_TWODADS", "name": "Two Dads",
     "objective": "Sit with Dad at the counter.",
     "trigger": "TRG_QD_Sit", "mechanic": "hold (3 s): sit with Dad",
     "on_start": "He is behind the counter, stacking shelves. He does not know you — yet he pours you a coffee anyway.",
     "on_done": "He asks if you are new in the neighbourhood. You say yes. It is the truest lie you have ever told.",
     "checkpoint": (-1500, 900, GROUND, 0)},
    {"id": "Q_HUB_TWODADS.B2", "quest": "Q_HUB_TWODADS", "name": "Two Dads",
     "objective": "Help him restock two shelves.",
     "trigger": "TRG_QD_Shelf1", "mechanic": "checklist: restock 2 shelves",
     "on_start": "He hands you a box. 'You look like you know where things go.' You do. You have done this a thousand times.",
     "on_done": "Shelves stocked. He nods, like a boss who has decided to keep you.",
     "checkpoint": (-1500, 900, GROUND, 0)},
    {"id": "Q_HUB_TWODADS.B3", "quest": "Q_HUB_TWODADS", "name": "Two Dads",
     "objective": "Take a photo together at the door.",
     "trigger": "TRG_QD_Photo", "mechanic": "hold (2 s): the photo",
     "on_start": "You ask him to stand by the door. He laughs, then stands still, like a man who is used to being photographed by his son.",
     "on_done": "Photo taken. Two dads in one frame — the one who raised you, and the one you saved.",
     "checkpoint": (-1500, 500, GROUND, 0)},
    # ---- Q_HUB_SURVIVORS: the living, after the Fracture (S2) ----
    {"id": "Q_HUB_SURVIVORS.B1", "quest": "Q_HUB_SURVIVORS", "name": "Survivors",
     "objective": "Find 3 survivors in the ruins.",
     "trigger": "TRG_QS_Surv1", "mechanic": "checklist: find 3 survivors",
     "on_start": "The ruins are not empty. People are hiding in them — three, that the FAR knows of.",
     "on_done": "Three survivors. Alive, cold, and angry. The FAR will take them in.",
     "checkpoint": (-2000, 2000, GROUND, 0)},
    {"id": "Q_HUB_SURVIVORS.B2", "quest": "Q_HUB_SURVIVORS", "name": "Survivors",
     "objective": "Ask about Dylan's parents.",
     "trigger": "TRG_QS_Ask", "mechanic": "dialogue: ask about Dylan's parents",
     "on_start": "One of the survivors knew Dylan's parents. Ask her what happened to them.",
     "on_done": "She tells you. Dylan's parents did not run. They stayed, and they hid three families in their basement.",
     "checkpoint": (0, 2500, GROUND, 0)},
    {"id": "Q_HUB_SURVIVORS.B3", "quest": "Q_HUB_SURVIVORS", "name": "Survivors",
     "objective": "Bring supplies back to the basement.",
     "trigger": "TRG_QS_Deliver", "mechanic": "walk",
     "on_start": "Supplies in hand. The basement is waiting.",
     "on_done": "Supplies delivered. The FAR contact writes down the names of the living.",
     "checkpoint": (-2000, -500, GROUND, 0)},
    # ---- Q_HUB_RECRUIT: the march (S3) ----
    {"id": "Q_HUB_RECRUIT.B1", "quest": "Q_HUB_RECRUIT", "name": "Recruit the March",
     "objective": "Recruit 3 marchers from the streets.",
     "trigger": "TRG_QR_March1", "mechanic": "checklist: recruit 3 marchers",
     "on_start": "The protest needs bodies. Three people, on the streets, who are ready to walk.",
     "on_done": "Three marchers. They will be at the plaza. They will bring friends.",
     "checkpoint": (1000, 2500, GROUND, 0)},
    {"id": "Q_HUB_RECRUIT.B2", "quest": "Q_HUB_RECRUIT", "name": "Recruit the March",
     "objective": "Give the speech at the plaza.",
     "trigger": "TRG_QR_Speech", "mechanic": "dialogue: the speech",
     "on_start": "The crowd is waiting. Say what the march is for.",
     "on_done": "The speech lands. The crowd is bigger than it was this morning.",
     "checkpoint": (1000, 2500, GROUND, 0)},
    {"id": "Q_HUB_RECRUIT.B3", "quest": "Q_HUB_RECRUIT", "name": "Recruit the March",
     "objective": "Meet the crowd at the wall.",
     "trigger": "TRG_QR_Wall", "mechanic": "walk",
     "on_start": "The march is moving. Meet it at the wall.",
     "on_done": "The crowd is at the wall. Thousands, the FAR commander says. She is counting.",
     "checkpoint": (2470, 300, GROUND, 0)},
    # ---- Q_HUB_RESCUE: the boxed-in (S4) ----
    {"id": "Q_HUB_RESCUE.B1", "quest": "Q_HUB_RESCUE", "name": "The Boxed-In",
     "objective": "Reach the boxed-in protesters at the plaza.",
     "trigger": "TRG_QX_Reach", "mechanic": "walk",
     "on_start": "Protesters are boxed in by the Death Squad at the plaza. Get to them — quiet, from the side street.",
     "on_done": "You are in. The protesters see you and do not panic. That is the hardest part, done.",
     "checkpoint": (1000, 2500, GROUND, 0)},
    {"id": "Q_HUB_RESCUE.B2", "quest": "Q_HUB_RESCUE", "name": "The Boxed-In",
     "objective": "Get 2 injured protesters out.",
     "trigger": "TRG_QX_Inj1", "mechanic": "checklist: get 2 injured protesters out",
     "on_start": "Two injured. Carry them out, one at a time, through the side street.",
     "on_done": "Both out. The medic takes them. The FAR will remember who carried them.",
     "checkpoint": (1000, 2500, GROUND, 0)},
    {"id": "Q_HUB_RESCUE.B3", "quest": "Q_HUB_RESCUE", "name": "The Boxed-In",
     "objective": "Hold the line at the plaza.",
     "trigger": "TRG_QX_Hold", "mechanic": "hold (5 s): hold the line",
     "on_start": "Stand with the rest. Do not run. Hold the line.",
     "on_done": "The line holds. The squad pulls back. The rescue is the reason S5 exists.",
     "checkpoint": (1000, 2500, GROUND, 0)},
]

# Dialogue choices for the dialogue beats (first option is the v0.1 pick,
# same placeholder as intro_runtime.py). Format: (tag, line, response).
DIALOGUE = {
    "Q_FAR_CONVOY.B2": [
        ("ambush", "Ambush the convoy.", "You take the supplies. The Squad will come looking."),
        ("sabotage", "Sabotage the road and walk away.", "The convoy never arrives. Nobody knows why."),
    ],
    "Q_HUB_SURVIVORS.B2": [
        ("truth", "Ask her straight — what happened to Dylan's parents?",
         "She tells you straight. They stayed, and they hid three families in their basement."),
        ("gentle", "Ask her gently — she has been through enough.",
         "She tells you anyway. Some stories need telling, even when they hurt."),
    ],
    "Q_HUB_RECRUIT.B2": [
        ("truth", "Tell them the truth — the city is theirs, and the wall is not.",
         "The crowd cheers. The truth, said plainly, is the whole speech."),
        ("hope", "Tell them what comes after — a city without the wall.",
         "The crowd cheers. Hope, said plainly, is also the whole speech."),
    ],
}

# Checklist beats: beat id -> [(trigger id, label), ...] in order.
CHECKLIST = {
    "Q_LAB_COURIER.B1": [("TRG_QC_Follow1", "the courier leaves the bodega"),
                         ("TRG_QC_Follow2", "the courier crosses the yard"),
                         ("TRG_QC_Follow3", "the courier reaches the service door")],
    "Q_LAB_MEDIC.B2": [("TRG_QM_Escort1", "the medic follows you out the door"),
                       ("TRG_QM_Escort2", "the medic follows you across the yard"),
                       ("TRG_QM_Escort3", "the medic reaches the basement")],
    "Q_FAR_POSTERS.B2": [("TRG_QF_Poster1", "Riverside: the bodega wall"),
                         ("TRG_QF_Poster2", "Riverside: the alley"),
                         ("TRG_QF_Poster3", "Downtown: the plaza"),
                         ("TRG_QF_Poster4", "Downtown: the wall"),
                         ("TRG_QF_Poster5", "Harbor: the pier")],
    "Q_FAR_CONVOY.B1": [("TRG_QV_Scout1", "checkpoint 1: the north road"),
                        ("TRG_QV_Scout2", "checkpoint 2: the bend"),
                        ("TRG_QV_Scout3", "checkpoint 3: the south road")],
    "Q_WORLD_ECHO.B1": [("TRG_QE_Echo%d" % i, "echo %d" % i) for i in range(1, 11)],
    "Q_HUB_TWODADS.B2": [("TRG_QD_Shelf1", "the first shelf"),
                         ("TRG_QD_Shelf2", "the second shelf")],
    "Q_HUB_SURVIVORS.B1": [("TRG_QS_Surv1", "survivor 1: the ruined school"),
                           ("TRG_QS_Surv2", "survivor 2: the plaza"),
                           ("TRG_QS_Surv3", "survivor 3: the harbor")],
    "Q_HUB_RECRUIT.B1": [("TRG_QR_March1", "marcher 1: the plaza"),
                         ("TRG_QR_March2", "marcher 2: the street"),
                         ("TRG_QR_March3", "marcher 3: the harbor")],
    "Q_HUB_RESCUE.B2": [("TRG_QX_Inj1", "injured protester 1"),
                        ("TRG_QX_Inj2", "injured protester 2")],
}

# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
TRIGGERS = {
    "TRG_QC_Follow1": ("objective", (-1800, 1200, GROUND), (200, 200, 240), "Q_LAB_COURIER.B1", "", {}),
    "TRG_QC_Follow2": ("objective", (-2000, 1400, GROUND), (200, 200, 240), "Q_LAB_COURIER.B1", "", {}),
    "TRG_QC_Follow3": ("objective", (-2200, 1500, GROUND), (200, 200, 240), "Q_LAB_COURIER.B1", "", {}),
    "TRG_QC_Photo": ("hold", (-2200, 1500, GROUND), (240, 240, 240), "Q_LAB_COURIER.B2", "Photographing the door", {"hold": 2.0}),
    "TRG_QC_Deliver": ("objective", (-2000, -500, GROUND), (300, 300, 240), "Q_LAB_COURIER.B3", "", {}),
    "TRG_QM_Entrance": ("hold", (-2200, 1500, GROUND), (240, 240, 240), "Q_LAB_MEDIC.B1", "At the service door", {"hold": 3.0}),
    "TRG_QM_Escort1": ("objective", (-2200, 1500, GROUND), (200, 200, 240), "Q_LAB_MEDIC.B2", "", {}),
    "TRG_QM_Escort2": ("objective", (-2000, 1400, GROUND), (200, 200, 240), "Q_LAB_MEDIC.B2", "", {}),
    "TRG_QM_Escort3": ("objective", (-2000, -500, GROUND), (300, 300, 240), "Q_LAB_MEDIC.B2", "", {}),
    "TRG_QM_Deliver": ("objective", (-2000, -500, GROUND), (300, 300, 240), "Q_LAB_MEDIC.B3", "", {}),
    "TRG_QP_Substation": ("objective", (2000, 2000, GROUND), (300, 300, 240), "Q_LAB_POWER.B1", "", {}),
    "TRG_QP_Cut": ("hold", (2000, 2000, GROUND), (240, 240, 240), "Q_LAB_POWER.B2", "Cutting the power", {"hold": 10.0}),
    "TRG_QP_Raid": ("objective", (-2200, 1500, GROUND), (300, 300, 240), "Q_LAB_POWER.B3", "", {}),
    "TRG_QG_Seam": ("sight", (-1500, 500, GROUND), (300, 300, 240), "Q_LAB_GHOST.B1", "Timeline Sight: the seam", {"hold": 3.0}),
    "TRG_QG_Step": ("shift", (-1500, 500, GROUND), (300, 300, 240), "Q_LAB_GHOST.B2", "", {"to": (-2800, -2500, GROUND)}),
    "TRG_QG_Prototype": ("collectible", (-2800, -2500, GROUND), (160, 160, 200), "Q_LAB_GHOST.B3", "The prototype.", {"mesh": "Q_GhostPrototype"}),
    "TRG_QG_Out": ("shift", (-2650, -2350, GROUND), (200, 200, 240), "Q_LAB_GHOST.B4", "",
                  {"to": (-1500, 500, GROUND)}),
    "TRG_QF_Collect": ("objective", (-2000, -500, GROUND), (300, 300, 240), "Q_FAR_POSTERS.B1", "", {}),
    "TRG_QF_Poster1": ("objective", (-2500, 500, GROUND), (160, 160, 200), "Q_FAR_POSTERS.B2", "", {}),
    "TRG_QF_Poster2": ("objective", (-1000, 2500, GROUND), (160, 160, 200), "Q_FAR_POSTERS.B2", "", {}),
    "TRG_QF_Poster3": ("objective", (1000, 2500, GROUND), (160, 160, 200), "Q_FAR_POSTERS.B2", "", {}),
    "TRG_QF_Poster4": ("objective", (2500, 1500, GROUND), (160, 160, 200), "Q_FAR_POSTERS.B2", "", {}),
    "TRG_QF_Poster5": ("objective", (0, -2500, GROUND), (160, 160, 200), "Q_FAR_POSTERS.B2", "", {}),
    "TRG_QF_Return": ("objective", (-2000, -500, GROUND), (300, 300, 240), "Q_FAR_POSTERS.B3", "", {}),
    "TRG_QR_Climb": ("objective", (2500, -300, ROOF), (300, 300, 240), "Q_FAR_RADIO.B1", "", {}),
    "TRG_QR_Jammer": ("hold", (2500, -300, ROOF), (240, 240, 240), "Q_FAR_RADIO.B2", "Disabling the jammer", {"hold": 10.0}),
    "TRG_QR_Broadcast": ("hold", (2500, -300, ROOF), (240, 240, 240), "Q_FAR_RADIO.B3", "Broadcasting", {"hold": 10.0}),
    "TRG_QV_Scout1": ("objective", (-1000, -1500, GROUND), (240, 240, 240), "Q_FAR_CONVOY.B1", "", {}),
    "TRG_QV_Scout2": ("objective", (0, -1800, GROUND), (240, 240, 240), "Q_FAR_CONVOY.B1", "", {}),
    "TRG_QV_Scout3": ("objective", (1000, -1500, GROUND), (240, 240, 240), "Q_FAR_CONVOY.B1", "", {}),
    "TRG_QV_Choose": ("dialogue", (1000, -1500, GROUND), (240, 240, 240), "Q_FAR_CONVOY.B2", "", {}),
    "TRG_QV_Deliver": ("objective", (1500, -2000, GROUND), (300, 300, 240), "Q_FAR_CONVOY.B3", "", {}),
    "TRG_QW_Protest": ("objective", (2200, 500, GROUND), (300, 300, 240), "Q_FAR_WALL.B1", "", {}),
    "TRG_QW_Hold": ("hold", (2200, 500, GROUND), (300, 300, 240), "Q_FAR_WALL.B2", "Holding the line", {"hold": 10.0}),
    "TRG_QW_Triage": ("objective", (1800, -1000, GROUND), (300, 300, 240), "Q_FAR_WALL.B3", "", {}),
    # Ten echoes, spread across the hub (Timeline Sight, 2 s each).
    "TRG_QE_Echo1": ("sight", (-2500, 2000, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 1: a wedding that never happened.", {"hold": 2.0}),
    "TRG_QE_Echo2": ("sight", (-500, 2500, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 2: a shopkeeper opening a shop that burned.", {"hold": 2.0}),
    "TRG_QE_Echo3": ("sight", (1500, 2500, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 3: a child learning to ride a bike.", {"hold": 2.0}),
    "TRG_QE_Echo4": ("sight", (2800, 1000, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 4: a protest that ended in applause.", {"hold": 2.0}),
    "TRG_QE_Echo5": ("sight", (2800, -1500, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 5: a train that never left the station.", {"hold": 2.0}),
    "TRG_QE_Echo6": ("sight", (1000, -2500, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 6: a first date, twice.", {"hold": 2.0}),
    "TRG_QE_Echo7": ("sight", (-1000, -2000, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 7: a funeral where nobody cried.", {"hold": 2.0}),
    "TRG_QE_Echo8": ("sight", (-2800, -1500, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 8: a laboratory, empty, lights on.", {"hold": 2.0}),
    "TRG_QE_Echo9": ("sight", (0, 0, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 9: Rivers, young, laughing.", {"hold": 2.0}),
    "TRG_QE_Echo10": ("sight", (500, 1000, GROUND), (160, 160, 200), "Q_WORLD_ECHO.B1", "Echo 10: Isabella, waving from a doorway.", {"hold": 2.0}),
    # ---- Q_HUB_TWODADS ----
    "TRG_QD_Sit": ("hold", (-1500, 900, GROUND), (300, 300, 240), "Q_HUB_TWODADS.B1", "Sitting with Dad", {"hold": 3.0}),
    "TRG_QD_Shelf1": ("objective", (-1400, 700, GROUND), (200, 200, 240), "Q_HUB_TWODADS.B2", "", {}),
    "TRG_QD_Shelf2": ("objective", (-1600, 1100, GROUND), (200, 200, 240), "Q_HUB_TWODADS.B2", "", {}),
    "TRG_QD_Photo": ("hold", (-1500, 500, GROUND), (300, 300, 240), "Q_HUB_TWODADS.B3", "Taking the photo", {"hold": 2.0}),
    # ---- Q_HUB_SURVIVORS ----
    "TRG_QS_Surv1": ("objective", (-2000, 2000, GROUND), (200, 200, 240), "Q_HUB_SURVIVORS.B1", "", {}),
    "TRG_QS_Surv2": ("objective", (0, 2500, GROUND), (200, 200, 240), "Q_HUB_SURVIVORS.B1", "", {}),
    "TRG_QS_Surv3": ("objective", (2000, 1500, GROUND), (200, 200, 240), "Q_HUB_SURVIVORS.B1", "", {}),
    "TRG_QS_Ask": ("dialogue", (0, 2500, GROUND), (300, 300, 240), "Q_HUB_SURVIVORS.B2", "", {}),
    "TRG_QS_Deliver": ("objective", (-2000, -500, GROUND), (300, 300, 240), "Q_HUB_SURVIVORS.B3", "", {}),
    # ---- Q_HUB_RECRUIT ----
    "TRG_QR_March1": ("objective", (1000, 2500, GROUND), (200, 200, 240), "Q_HUB_RECRUIT.B1", "", {}),
    "TRG_QR_March2": ("objective", (1500, 2000, GROUND), (200, 200, 240), "Q_HUB_RECRUIT.B1", "", {}),
    "TRG_QR_March3": ("objective", (2000, 2500, GROUND), (200, 200, 240), "Q_HUB_RECRUIT.B1", "", {}),
    "TRG_QR_Speech": ("dialogue", (1000, 2500, GROUND), (300, 300, 240), "Q_HUB_RECRUIT.B2", "", {}),
    "TRG_QR_Wall": ("objective", (2470, 300, GROUND), (300, 300, 240), "Q_HUB_RECRUIT.B3", "", {}),
    # ---- Q_HUB_RESCUE ----
    "TRG_QX_Reach": ("objective", (1000, 2500, GROUND), (300, 300, 240), "Q_HUB_RESCUE.B1", "", {}),
    "TRG_QX_Inj1": ("objective", (900, 2400, GROUND), (200, 200, 240), "Q_HUB_RESCUE.B2", "", {}),
    "TRG_QX_Inj2": ("objective", (1100, 2600, GROUND), (200, 200, 240), "Q_HUB_RESCUE.B2", "", {}),
    "TRG_QX_Hold": ("hold", (1000, 2500, GROUND), (300, 300, 240), "Q_HUB_RESCUE.B3", "Holding the line", {"hold": 5.0}),
}


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def quest_beats(qid):
    return [b for b in BEATS if b["quest"] == qid]


def beats_available_in(sid):
    """Quest beats whose quest is available in this timeline state."""
    avail = {q["id"] for q in Q.quests_available_in(sid)}
    return [b for b in BEATS if b["quest"] in avail]


def next_beat(qid, done_ids):
    """First beat of the quest not in done_ids, or None if the chain is done."""
    for b in quest_beats(qid):
        if b["id"] not in done_ids:
            return b
    return None
