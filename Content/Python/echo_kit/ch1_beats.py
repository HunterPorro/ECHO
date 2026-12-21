"""Chapter 1 'The Ride Home' (script pp. 3-4) - the beat chart, floor plan and patrols as DATA.

No `unreal` import: the level (chapter1.py), the Play-In-Editor director (ch1_runtime.py), the offline
tools (tools/mock_run.py, tools/route_check.py) and the docs all read this file.

You play Isabella Rivers. She leaves the gala early, sick, and the limo drops her at the lake house in
Lakeshore Heights. Two robbers break in through the patio. She hides, slips along the wall, fights
back with her heel, and is shot on Robber 2's order ("She saw us. KILL HER."). A scripted loss: the
chapter ends on black and a single shot, and Rivers comes home at 11 PM (chapter 2).

Coordinates (cm). The house sits on a 45 cm plinth (FLOOR) facing the lake to the north (+Y):
    drive / limo  y < 0           foyer     x -400..400,   y 0..700
    kitchen       x 400..1200, y 0..700   (pantry x 1000..1200, y 0..220)
    great room    x -400..1200, y 700..1600 (glass wall + patio door to the terrace at y 1600)
    west wing     hall y 700..900, bedroom y 900..1600, study y 0..700, foyer closet x -620..-400
    terrace       y 1600..2600, the lake beyond, the Lakemont skyline across the water

Trigger kinds (same vocabulary as trial1_beats, plus two):
    objective   enter -> completes the current beat
    hold        stand inside for HOLD seconds -> completes the beat
    hide        hiding spot: robbers can't see you while you keep still in it
    hide_any    the beat completes the moment you are inside any hide trigger
    timer       the beat completes after CH1_HIDE_SECONDS hidden (robbers search around you)
    ambush      hold inside while Robber 2 is close -> the heel strike
    lore        optional read
"""
import math

FLOOR = 45.0
WALL_H = 330.0
CEIL = FLOOR + WALL_H
CAPSULE_Z = 97.0
WALL = 20.0

HOUSE = (-1200.0, 1200.0, 0.0, 1600.0)       # x0, x1, y0, y1 (outer faces)
ROOMS = {   # name: (x0, x1, y0, y1) - smallest containing rectangle wins (robber sight is per room)
    "pantry": (1000.0, 1200.0, 0.0, 220.0),
    "closet": (-620.0, -400.0, 100.0, 600.0),
    "foyer": (-400.0, 400.0, 0.0, 700.0),
    "kitchen": (400.0, 1200.0, 0.0, 700.0),
    "great": (-400.0, 1200.0, 700.0, 1600.0),
    "hall": (-1200.0, -400.0, 700.0, 900.0),
    "bedroom": (-1200.0, -400.0, 900.0, 1600.0),
    "study": (-1200.0, -620.0, 0.0, 700.0),
    "terrace": (-1400.0, 1400.0, 1600.0, 2600.0),
    "drive": (-1600.0, 1600.0, -2800.0, 0.0),
}

# openings: (axis-wall id, a0, a1) - see chapter1.build_house for the wall list
DOOR_FRONT = (-90.0, 90.0)          # x span on the y=0 facade
PATIO_DOOR = (700.0, 1000.0)        # x span on the y=1600 glass wall (the break-in)
GREAT_OPEN = (-220.0, 220.0)        # foyer -> great room (x span on y=700)
KITCHEN_OPEN = (500.0, 1100.0)      # kitchen -> great room (x span on y=700)
PANTRY_DOOR = (1030.0, 1130.0)      # x span on the pantry's y=220 wall
HALL_OPEN = (720.0, 880.0)          # y span on the x=-400 wall (great room -> hall)
CLOSET_DOOR = (240.0, 420.0)        # y span on the x=-400 wall (foyer -> closet)
BED_DOOR = (-820.0, -660.0)         # x span on the y=900 wall (hall -> bedroom)
STUDY_DOOR = (-1020.0, -860.0)      # x span on the y=700 wall (hall -> study)

ISLAND = (650.0, 950.0, 380.0, 470.0)          # kitchen island (x0, x1, y0, y1), 95 cm high
SOFA = (180.0, 620.0, 930.0, 1020.0)           # great-room sofa facing the lake, back to the south
COFFEE_TABLE = (250.0, 550.0, 1060.0, 1140.0)

# ------------------------------------------------------------------------------------------ beats
# robbers: which patrol (PATROLS key) each robber walks while the beat is current; None = parked.
BEATS = [
    {"id": "C01", "name": "The Ride Home", "script": "p.3 'the limo pulls up to the house'",
     "objective": "Go inside.", "trigger": "TRG_C01_Door",
     "light_guide": "the warm entry sconces and the foyer pendant through the glass door",
     "on_start": "Lakeshore Heights. 10:12 PM. The gala is still going without you.",
     "on_done": "Isabella: \"*cough* ...home.\"",
     "checkpoint": (0, -600, 0, 90), "robbers": {"Robber1": None, "Robber2": None}},
    {"id": "C02", "name": "Medicine", "script": "p.3 'she is sick, coughing'",
     "objective": "Take your medicine. (Kitchen)", "trigger": "TRG_C02_Medicine",
     "light_guide": "the under-cabinet strip in the kitchen",
     "on_start": "", "on_done": "",
     "checkpoint": (0, 250, FLOOR, 90), "robbers": {"Robber1": None, "Robber2": None}},
    {"id": "C03", "name": "Glass", "script": "p.4 'glass shatters'",
     "objective": "Hide.", "trigger": "TRG_C03_HideAny",
     "light_guide": "two flashlights sweeping in from the terrace",
     "on_start": "*CRASH* - the patio door. Two men. Flashlights.",
     "on_done": "Don't breathe.",
     "checkpoint": (820, 200, FLOOR, 90), "robbers": {"Robber1": "enter_r1", "Robber2": "enter_r2"}},
    {"id": "C04", "name": "Don't Breathe", "script": "p.4 'she hides'",
     "objective": "Stay hidden. Don't move.", "trigger": "TIMER_C04",
     "light_guide": "", "on_start": "",
     "on_done": "Robber 2: \"Check the bedroom. The safe's in the bedroom.\"",
     "checkpoint": (1100, 110, FLOOR, 90), "robbers": {"Robber1": "search_r1", "Robber2": "search_r2"}},
    {"id": "C05", "name": "Along the Wall", "script": "p.4 'she moves along the wall'",
     "objective": "Get to the front door. Stay out of the light.", "trigger": "TRG_C05_Foyer",
     "light_guide": "the foyer pendant; keep to the dark south wall of the great room",
     "on_start": "", "on_done": "",
     "checkpoint": (1100, 110, FLOOR, 90), "robbers": {"Robber1": "sweep_r1", "Robber2": "sweep_r2"}},
    {"id": "C06", "name": "The Heel", "script": "p.4 'she fights back with her heel'",
     "objective": "Fight back!", "trigger": "TRG_C06_Heel",
     "light_guide": "", "on_start": "He comes out of the closet. He has her arm.",
     "on_done": "The heel. He staggers back, swearing.",
     "checkpoint": (0, 450, FLOOR, -90), "robbers": {"Robber1": "close_r1", "Robber2": "grab_r2"}},
    {"id": "C07", "name": "She Saw Us", "script": "p.4 'She saw us. KILL HER.'",
     "objective": "Run.", "trigger": "TRG_C07_End",
     "light_guide": "the front door",
     "on_start": "Robber 2: \"She saw us. KILL HER.\"",
     "on_done": "CHAPTER 1 - THE RIDE HOME.     Rivers comes home at 11 PM.",
     "checkpoint": (0, 250, FLOOR, -90), "robbers": {"Robber1": "shoot_r1", "Robber2": None}},
]

# ------------------------------------------------------------------------------------------ triggers
# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
Z = FLOOR + 100.0
TRIGGERS = {
    "TRG_C01_Door": ("objective", (0, 140, Z), (360, 220, 220), "C01", "", {}),
    "TRG_C02_Medicine": ("hold", (820, 110, Z), (300, 160, 220), "C02", "Taking the pills", {"hold": "medicine"}),
    "TRG_C03_HideAny": ("hide_any", (0, 0, -9000), (1, 1, 1), "C03", "", {}),
    "TIMER_C04": ("timer", (0, 0, -9000), (1, 1, 1), "C04", "", {}),
    "TRG_C05_Foyer": ("objective", (0, 380, Z), (420, 260, 220), "C05", "", {}),
    "TRG_C06_Heel": ("ambush", (-120, 330, Z), (420, 360, 220), "C06", "Fighting back", {"hold": "heel"}),
    "TRG_C07_End": ("objective", (0, 150, Z), (420, 320, 220), "C07", "", {"end": True}),
    "TRG_H_Pantry": ("hide", (1100, 105, Z - 10), (170, 190, 180), None, "Hidden (pantry).", {}),
    "TRG_H_Island": ("hide", (800, 330, Z - 10), (300, 90, 140), None, "Hidden (behind the island).", {}),
    "TRG_H_Sofa": ("hide", (400, 880, Z - 10), (420, 90, 140), None, "Hidden (behind the sofa).", {}),
    "TRG_H_Closet": ("hide", (-510, 350, Z - 10), (190, 460, 180), None, "Hidden (coat closet).", {}),
    "TRG_L_Invite": ("lore", (-300, 560, Z), (160, 160, 200), None,
                     "On the console: the gala invitation. 'Rivers Industries presents ECHO.' "
                     "Isabella has written 'proud of you' on the back.", {}),
    "TRG_L_Pills": ("lore", (1000, 90, Z), (140, 120, 200), None,
                    "Her prescription. The label says twice a day. She missed this morning.", {}),
}
HIDE_IDS = [k for k, v in TRIGGERS.items() if v[0] == "hide"]

# ------------------------------------------------------------------------------------------ patrols
# name: list of (x, y, pause seconds). Robbers walk CH1_ROBBER_SPEED between points, loop at the end
# unless the name starts with 'enter_', 'grab_', 'close_' or 'shoot_' (those stop at the last point).
P = FLOOR
PATROLS = {
    "enter_r1": [(850, 1900, 0.0), (850, 1450, 1.2), (960, 1180, 0.0), (850, 1050, 0.6)],   # round the armchair
    "enter_r2": [(760, 1950, 0.0), (700, 1450, 0.8), (300, 1250, 0.8)],
    "search_r1": [(850, 1050, 1.0), (1050, 620, 0.6), (1050, 300, 2.2), (560, 250, 1.4), (560, 560, 0.8),
                  (850, 1050, 1.0)],
    "search_r2": [(300, 1250, 1.0), (-200, 1150, 1.2), (150, 1300, 0.8), (700, 1200, 1.0)],
    "sweep_r1": [(950, 1250, 1.6), (-150, 1250, 1.6)],
    "sweep_r2": [(-100, 1150, 0.3), (-250, 830, 0.4), (-800, 830, 0.6), (-740, 1250, 3.0), (-800, 1480, 0.0),
                 (-1000, 1480, 2.0), (-800, 1480, 0.0),
                 (-740, 1250, 0.0), (-800, 830, 0.0), (-250, 830, 0.0)],   # back out the way it came
    "grab_r2": [(-520, 330, 0.0), (-260, 330, 0.0)],
    "close_r1": [(-150, 1250, 0.0), (0, 900, 0.0), (0, 760, 0.0)],
    "shoot_r1": [(0, 760, 0.0), (0, 640, 0.0)],
}
ROBBER_START = {"Robber1": (850, 1900, FLOOR, -90), "Robber2": (760, 1950, FLOOR, -90)}

MARKS = {
    "LimoDoor": (0, -600, 0, 90),
    "IsabellaCine": (0, 420, FLOOR, -90),
    "ShotView": (0, 120, FLOOR, 90),
}

# the critical path for the offline walk test (x, y). Floors: drive 0, plinth/house FLOOR.
ROUTE = [
    (0, -600), (0, -400), (0, -230), (0, -60), (0, 120), (0, 420), (0, 800),       # into the house
    (450, 800), (800, 800), (1010, 560), (1010, 300), (820, 160),                   # great room -> kitchen
    (1060, 420), (1070, 110),                                                       # -> pantry (hide)
    (1060, 420), (1010, 560), (800, 620), (800, 820), (0, 820), (-150, 760), (0, 620), (0, 380), (0, 150),
]
STEPS = [(-230.0, 15.0), (-145.0, 30.0), (-60.0, 45.0)]   # front steps: (y of the riser's outer edge, top z)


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


def room_at(x, y):
    """Smallest room rectangle containing (x, y) - the robbers only see within their own room
    (plus anything closer than CH1_SIGHT_NEAR)."""
    best, area = None, None
    for name, (x0, x1, y0, y1) in ROOMS.items():
        if x0 <= x <= x1 and y0 <= y <= y1:
            a = (x1 - x0) * (y1 - y0)
            if area is None or a < area:
                best, area = name, a
    return best


def path_point(points, t, speed):
    """Where a robber is t seconds into a patrol (walk at speed cm/s, pause at each point).
    Returns (x, y, yaw, moving, finished); the caller wraps t for looping patrols."""
    if not points:
        return 0.0, 0.0, 0.0, False, True
    if len(points) == 1:
        return points[0][0], points[0][1], -90.0, False, True
    for i in range(len(points) - 1):
        (x0, y0, _), (x1, y1, pause) = points[i], points[i + 1]
        dt = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / max(1.0, speed)
        yaw = math.degrees(math.atan2(y1 - y0, x1 - x0))
        if t < dt:
            k = t / dt if dt > 0 else 1.0
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, yaw, True, False
        t -= dt
        if t < pause:
            return x1, y1, yaw + 35.0 * math.sin(t * 2.2), False, False      # look around while paused
        t -= pause
    (x0, y0, _), (x1, y1, _) = points[-2], points[-1]
    return x1, y1, math.degrees(math.atan2(y1 - y0, x1 - x0)), False, True


def loops(name):
    return not name.startswith(("enter_", "grab_", "close_", "shoot_"))


def patrol_duration(points, speed):
    tot = 0.0
    for i in range(len(points) - 1):
        (x0, y0, _), (x1, y1, p1) = points[i], points[i + 1]
        tot += ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / max(1.0, speed) + p1
    return tot
