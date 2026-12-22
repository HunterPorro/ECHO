"""Prologue 'The Unveiling' (script pp. 1-3) as a playable chapter - the beats, marks and dialogue as DATA.

No `unreal` import: the gala level (gala.py), the Play-In-Editor director (prologue_runtime.py), the offline
tests and the docs read this file. The design doc's row: "Tutorial for walking and talking: the speech
(timed dialogue prompts that move the crowd), red-carpet photos, the assistant's walk-and-talk, the
conversation with Isabella (dialogue choices; she still insists he stay)".

You play Dr. Rivers. Out of the car onto the red carpet, photos, your assistant walks you in, you find
Isabella (sick, coughing; she tells you to stay), you take the stage, the speech, the Echo is revealed,
three million orders. Isabella slips out to the limo - and Chapter 1 begins.

Coordinates (cm), from gala.py: street x < -2800, plaza and red carpet -2800..0 along y = 0, glass
facade + doors at x = 0, hall 0..6000 (y -2000..2000), stage x 4700..6000 at +110 cm (steps at
x 4550..4700, y -500..500), lectern at (5050, -500), Rivers' mark (5135, -500).

Lines marked (new) in the comments are design additions for play: the script has the speech, the
orders and Isabella's "stay"; the assistant's walk-and-talk lines and the choice wording are ours.
"""
STAGE_H = 110.0
CAPSULE_Z = 97.0

# ------------------------------------------------------------------------------------------ beats
BEATS = [
    {"id": "P01", "name": "Red Carpet", "trigger": "P_Photos",
     "objective": "Walk the red carpet. Stop for the photographers.",
     "on_start": "Rivers Industries Gala. Lakemont. 8:40 PM.",
     "on_done": "Photographers: \"Dr. Rivers! One more! Over here!\"",
     "checkpoint": (-2200, 0, 0, 0)},
    {"id": "P02", "name": "Walk and Talk", "trigger": "P_WalkTalk",
     "objective": "Walk in with your assistant.",
     "on_start": "Your assistant: \"There you are. Walk with me.\"",
     "on_done": "",
     "checkpoint": (-300, 0, 0, 0)},
    {"id": "P03", "name": "Isabella", "trigger": "P_Isabella",
     "objective": "Find Isabella. (Front of the hall, stage left)",
     "on_start": "",
     "on_done": "",
     "checkpoint": (3600, -500, 0, 0)},
    {"id": "P04", "name": "The Speech", "trigger": "P_Lectern",
     "objective": "Take the stage.",
     "on_start": "The house lights dim. Three hundred people turn toward the stage.",
     "on_done": "",
     "checkpoint": (4400, -300, 0, 0)},
    {"id": "P05", "name": "The Reveal", "trigger": "P_Reveal",
     "objective": "",
     "on_start": "",
     "on_done": "",
     "checkpoint": (5135, -500, STAGE_H, 180)},
]

# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
TRIGGERS = {
    "P_Photos": ("hold", (-1300, 0, 120), (260, 300, 240), "P01", "Posing for the cameras", {"hold": 1.5}),
    "P_WalkTalk": ("follow", (0, 0, -9000), (1, 1, 1), "P02", "", {}),
    "P_Isabella": ("talk", (4200, -1180, 120), (440, 440, 240), "P03", "", {"conversation": "isabella"}),
    "P_Lectern": ("speech", (5135, -500, STAGE_H + 100), (220, 220, 240), "P04", "", {}),
    "P_Reveal": ("reveal", (0, 0, -9000), (1, 1, 1), "P05", "", {}),
}

# ------------------------------------------------------------------------------------------ the walk and talk
# The assistant's path (she is unnamed in the script; design doc open question 8) from the doors to Isabella: (x, y). She walks on while you're within FOLLOW_NEAR, waits otherwise.
ASSISTANT_START = (-400.0, 260.0)
ASSISTANT_PATH = [(-400, 260), (250, 300), (1100, 320), (2000, 300), (2900, 250), (3500, 120), (3900, -450),
                  (4000, -760)]
FOLLOW_NEAR = 450.0
ASSISTANT_SPEED = 135.0
# (path index reached, line) (new)
ASSISTANT_LINES = [
    (1, "Assistant: \"Three networks are carrying it live. Pre-orders open the second the cover comes off.\""),
    (3, "Assistant: \"The board's in the second row. Smile at them, they paid for the battery lab.\""),
    (5, "Assistant: \"And Isabella's here. She didn't look well. She's asking for you.\""),
    (7, "Assistant: \"Five minutes, Doctor. Then the stage is yours.\""),
]

# ------------------------------------------------------------------------------------------ dialogue
# A choice: (prompt, [(key label, line Rivers says, reply)], default index). Keys 1 and 2; if no key is
# pressed within CHOICE_SECONDS the default is taken (the director can't always read keys in the editor).
CHOICE_SECONDS = 9.0
CONVERSATIONS = {
    "isabella": {
        "opening": [
            "Isabella: \"*cough* ...There he is. The man of the hour.\"",
            "She's pale. Her hand is cold when she takes yours.",
        ],
        "choice": ("Isabella", [
            ("Let me take you home.",
             "Isabella: \"And miss the best night of your life? No. Absolutely not.\""),
            ("You're burning up. Sit with me a minute.",
             "Isabella: \"If I sit down I won't get up. *cough* I'm fine, love.\""),
        ], 0),
        "closing": [
            "Isabella: \"Stay. This is your night. I'll take the car home and watch you on TV.\"",
            "Isabella: \"Go on. They're waiting for you.\"",
        ],
    },
}

# Optional guest conversations (all lines new): stand beside a guest on the way through the hall.
# face = yaw the guest stands at; the choice shape is the same as CONVERSATIONS.
SIDE_RADIUS = 190.0
SIDE_HOLD = 1.0
SIDE_BEATS = ("P02", "P03")
SIDE_TALKS = [
    {"id": "colleague", "name": "Your old lab partner", "pos": (950.0, -500.0), "face": 150.0, "female": False,
     "opening": ["Old lab partner: \"Look at you. You used to sleep on the floor next to the centrifuge.\""],
     "choice": ("Lab partner", [
         ("I'd give a lot to be back there tonight.",
          "Old lab partner: \"No you wouldn't. You'd be bored by Tuesday.\""),
         ("We did all right, didn't we?",
          "Old lab partner: \"You did. Some of us still check the incubators.\""),
     ], 0),
     "closing": ["Old lab partner: \"I saw Isabella come in. Get her to someone about that cough.\""]},
    {"id": "reporter", "name": "News 11 reporter", "pos": (1800.0, -420.0), "face": 165.0, "female": True,
     "opening": ["Reporter: \"Doctor Rivers, News 11. Why does a man who cures diseases build a car?\""],
     "choice": ("Reporter", [
         ("Crashes take more people than most things I've cured.",
          "Reporter: \"So the car is the treatment. Can I quote that?\""),
         ("Ask me after the cover comes off.",
          "Reporter: \"I will. I'll be the one in your way.\""),
     ], 0),
     "closing": ["Rivers: \"Enjoy the evening.\""]},
    {"id": "investor", "name": "Investor", "pos": (3050.0, 520.0), "face": 205.0, "female": False,
     "opening": ["Investor: \"Rivers. My fund has a great deal riding on what's under that sheet.\""],
     "choice": ("Investor", [
         ("It'll be worth the wait.",
          "Investor: \"It had better be. Then we talk about what you owe us.\""),
         ("This was never about your fund.",
          "Investor: \"Everything is about a fund eventually, Doctor.\""),
     ], 0),
     "closing": ["He raises his glass and lets you pass."]},
]

# The speech: three timed prompts. Each option moves the crowd ('crowd' points); the reveal plays either way.
SPEECH = [
    ("Open", [
        ("I'm a doctor. I never meant to build cars.", "A ripple of laughter. They lean in.", 1),
        ("Ten years ago I cured my first disease. Tonight I want to cure another.", "Applause, a beat early.", 2),
    ], 0),
    ("Why", [
        ("Every crash is a diagnosis we missed. A tired driver. A split second.", "The hall goes quiet.", 2),
        ("We've accepted those deaths for a century. I don't.", "Someone at the back says 'yes'.", 1),
    ], 0),
    ("Reveal", [
        ("So tonight, nobody has to drive home tired again.", "Isabella smiles at you from the front row.", 2),
        ("Ladies and gentlemen... the Echo.", "The crowd is on its feet before the cover moves.", 2),
    ], 1),
]
SPEECH_LINE_SECONDS = 4.5
CROWD_REACTIONS = [(0, "Polite applause."), (3, "Real applause."), (5, "A standing ovation.")]

# The reveal: LSA_Prologue_Unveiling from its 'reveal' shot to the end, then the orders and her exit.
REVEAL_FROM_FRAME = 552
AFTER_REVEAL = [
    (0.5, "Your assistant, at your shoulder: \"Pre-orders are live.\""),
    (4.0, "100,000."),
    (6.5, "1,000,000."),
    (9.5, "3,000,000 orders in the first hour."),
    (14.0, "Across the hall, Isabella slips out to the limo. She doesn't want to pull you away."),
    (20.0, "PROLOGUE - THE UNVEILING."),
]
END_SECONDS = 24.0          # then Chapter 1 (L_Ch1_LakeHouse) opens, if it's built


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def crowd_reaction(score):
    """The crowd's mood for a speech score (sum of the chosen options' points)."""
    text = CROWD_REACTIONS[0][1]
    for need, t in CROWD_REACTIONS:
        if score >= need:
            text = t
    return text


def line_at(schedule, t):
    """The newest (seconds, line) entry at or before t, or None."""
    got = None
    for t0, text in schedule:
        if t >= t0:
            got = text
    return got


def path_length(points):
    return sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in zip(points, points[1:]))


def walk_along(points, dist):
    """(x, y, index of the last point passed, finished) after walking dist cm along points."""
    if dist <= 0:
        return points[0][0], points[0][1], 0, len(points) == 1
    for i in range(len(points) - 1):
        a, b = points[i], points[i + 1]
        seg = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
        if dist < seg:
            k = dist / seg
            return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, i, False
        dist -= seg
    return points[-1][0], points[-1][1], len(points) - 1, True
