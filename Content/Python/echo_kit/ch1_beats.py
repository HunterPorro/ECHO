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

Before you take control, C00 plays the ride home (LS_Ch1_Ride): the limo along Lakeshore Drive, the
seawall, the city across the water, a text from Rivers. RIDE below is the limo's path in frames.

Trigger kinds (same vocabulary as trial1_beats, plus two):
    ride        C00: plays the ride cinematic, then hands control over at the limo door
    objective   enter -> completes the current beat
    hold        stand inside for HOLD seconds -> completes the beat
    hide        hiding spot: robbers can't see you while you keep still in it
    hide_any    the beat completes the moment you are inside any hide trigger
    timer       the beat completes after CH1_HIDE_SECONDS hidden (robbers search around you)
    ambush      hold inside while Robber 2 is close -> the heel strike
    homecoming  C08 (Rivers, 11 PM): entering the foyer fades to black and ends on the Chapter 2 card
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
    {"id": "C00", "name": "The Ride Home", "script": "p.3 'she takes a limo home alone'",
     "objective": "", "trigger": "RIDE_C00", "light_guide": "", "on_start": "", "on_done": "",
     "checkpoint": (0, -600, 0, 90), "robbers": {"Robber1": None, "Robber2": None}},
    {"id": "C01", "name": "Home", "script": "p.3 'the limo pulls up to the house'",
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
    # after the chapter card: Chapter 2 opens in the same house (CH1_PLAY_HOMECOMING). You play Rivers.
    {"id": "C08", "name": "Eleven O'Clock", "script": "p.4 'Rivers comes home at 11 PM and finds her'",
     "objective": "Go inside.", "trigger": "TRG_C08_Foyer",
     "light_guide": "the open front door",
     "on_start": "11:04 PM. The house is dark. The front door is open.",
     "on_done": "",
     "checkpoint": (0, -600, 0, 90), "robbers": {"Robber1": None, "Robber2": None}},
]
# What plays once Rivers is in the foyer: (seconds, line). It never shows her; the screen is black. (new wording)
HOMECOMING_LINES = [
    (0.0, "Rivers: \"Bella?\""),
    (3.0, "Her shoe is on the floor by the door."),
    (7.0, "He finds her."),
    (12.0, "He doesn't call anyone for a long time."),
    (18.0, "CHAPTER 2 - RAIN"),
]
HOMECOMING_SECONDS = 24.0

# ------------------------------------------------------------------------------------------ triggers
# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
Z = FLOOR + 100.0
TRIGGERS = {
    "RIDE_C00": ("ride", (0, 0, -9000), (1, 1, 1), "C00", "", {}),
    "TRG_C01_Door": ("objective", (0, 140, Z), (360, 220, 220), "C01", "", {}),
    "TRG_C02_Medicine": ("hold", (820, 110, Z), (300, 160, 220), "C02", "Taking the pills", {"hold": "medicine"}),
    "TRG_C03_HideAny": ("hide_any", (0, 0, -9000), (1, 1, 1), "C03", "", {}),
    "TIMER_C04": ("timer", (0, 0, -9000), (1, 1, 1), "C04", "", {}),
    "TRG_C05_Foyer": ("objective", (0, 380, Z), (420, 260, 220), "C05", "", {}),
    "TRG_C06_Heel": ("ambush", (-120, 330, Z), (420, 360, 220), "C06", "Fighting back", {"hold": "heel"}),
    "TRG_C07_End": ("objective", (0, 150, Z), (420, 320, 220), "C07", "", {"end": True}),
    "TRG_C08_Foyer": ("homecoming", (0, 300, Z), (420, 300, 220), "C08", "", {}),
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
# ------------------------------------------------------------------------------------------ the ride (C00)
# The limo's path along Lakeshore Drive: (frame @ 24 fps, x, y). The drive runs east along the shore
# (y 1900..2400, the seawall at 2400, the lake beyond), turns south at the Rivers property, then east
# along the road in and stops at LIMO_PARK - where the level builds it, so a stopped sequence leaves
# it in place. Frame-parameterised Catmull-Rom between these points; dense keys go to Sequencer.
LIMO_PARK = (150.0, -880.0, 0.0)               # x, y, yaw
RIDE = [
    (0, -26000.0, 2150.0), (184, -19200.0, 2150.0), (368, -12400.0, 2150.0), (552, -5600.0, 2150.0),
    (600, -3900.0, 2050.0), (636, -3050.0, 1350.0), (666, -2950.0, 500.0), (696, -2800.0, -550.0),
    (726, -2100.0, -950.0), (762, -1100.0, -920.0), (804, -250.0, -890.0), (840, 90.0, -882.0),
    (864, 150.0, -880.0),
]
# subtitles while it plays: (seconds, line). (new): the driver and the phone call.
RIDE_LINES = [
    (1.0, "Lakeshore Drive. 10:04 PM."),
    (5.5, "Driver: \"Rough night for it, Mrs. Rivers. Want the heat up?\""),
    (9.5, "Isabella: \"*cough* ...I'm fine. Thank you.\""),
    (13.0, "Her phone lights up: DR. RIVERS."),
    (15.0, "Rivers: \"Three million orders. I keep looking for you in the room.\""),
    (32.0, "Driver: \"Here we are. Goodnight, ma'am.\""),
]
# (new) your one choice on the call (keys 1 / 2; the default is taken when the window closes).
# The lines after it have to be over before the driver's goodnight.
RIDE_CALL = {
    "at": 17.0, "window": 5.0, "spacing": 3.0, "default": 0,
    "options": [
        ("I'm so proud of you.", "Rivers: \"Say that again when I'm home. I'll want to hear it.\""),
        ("*cough* Don't stay out too late.", "Rivers: \"An hour. I'll bring the good cough syrup.\""),
    ],
    "closing": "Rivers: \"Call me when you're home.\"",
}


def _tangent(i, k):
    """d(coord k)/d(frame) at RIDE point i: a finite difference over its neighbours' frames. It is already
    cruising at the first point and comes to rest at the last."""
    if i == len(RIDE) - 1:
        return 0.0
    if i == 0:
        return (RIDE[1][k] - RIDE[0][k]) / float(RIDE[1][0] - RIDE[0][0])
    a, b = RIDE[i - 1], RIDE[i + 1]
    return (b[k] - a[k]) / float(b[0] - a[0])


def _ride_xy(f):
    """Cubic Hermite through RIDE in frame time (continuous position and speed)."""
    i = 0
    while i < len(RIDE) - 2 and f >= RIDE[i + 1][0]:
        i += 1
    a, b = RIDE[i], RIDE[i + 1]
    d = float(b[0] - a[0])
    t = max(0.0, min(1.0, (f - a[0]) / d))
    h00, h10 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t
    h01, h11 = -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
    return tuple(h00 * a[k] + h10 * d * _tangent(i, k) + h01 * b[k] + h11 * d * _tangent(i + 1, k) for k in (1, 2))


def limo_at(frame):
    """(x, y, yaw) of the limo at a ride frame (clamped to the path's ends; yaw from the direction of travel)."""
    f = max(float(RIDE[0][0]), min(float(frame), float(RIDE[-1][0])))
    if f >= RIDE[-1][0]:
        return LIMO_PARK
    x, y = _ride_xy(f)
    # heading from a look ahead, or behind near the end (where the car is all but stopped)
    f2 = min(f + 2.0, RIDE[-1][0])
    x2, y2 = _ride_xy(f2)
    if math.hypot(x2 - x, y2 - y) < 0.5:
        return x, y, LIMO_PARK[2]
    return x, y, math.degrees(math.atan2(y2 - y, x2 - x))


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
