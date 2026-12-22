"""Chapter 2 'Rain' (script pp. 4-6), the funeral - beats, layout and lines as DATA.

No `unreal` import: the level (ch2_funeral.py), the Play-In-Editor director (ch2f_runtime.py), the offline
tests and the maps read this file. Design doc, chapter 2: "the rainy funeral (eulogy choices), the friend's
conversation". It plays between Rivers coming home (L_Ch1_LakeHouse, beat C08) and the garage board
(L_Ch2_Garage), which it opens when it ends.

You play Rivers. Rain, a cemetery on the lake, black umbrellas. Walk to the grave, give the eulogy (three
choices, keys 1 / 2), and it breaks on the script's own line: "I let some stupid car unveiling kill my wife."
Then a friend waits for you under a tree on the way out.

The script names neither the friend nor what they say; their lines and the eulogy choices are (new).

Coordinates (cm): the cemetery gate at x 0, the gravel path east along y = 0, rows of headstones either side,
the grave under a canopy at x ~5000, the lake beyond x 6000. Flat ground (z 0).
"""
CAPSULE_Z = 97.0
MAP_X = (-300.0, 6600.0)                 # map view extents (level_maps)
MAP_Y = (-2600.0, 2600.0)
PATH = (0.0, 4300.0, -150.0, 150.0)      # x0, x1, y0, y1 of the gravel path
GRAVE = (5000.0, 0.0)                    # the casket's centre
TENT = (4500.0, 5450.0, -420.0, 420.0)   # x0, x1, y0, y1 of the canopy
TENT_H = 290.0
CHAIR_ROWS_X = (4560.0, 4680.0)
CHAIR_YS = (-330.0, -250.0, -170.0, 170.0, 250.0, 330.0)
HEADSTONE_ROWS_X = [700.0 + i * 320.0 for i in range(10)]
HEADSTONE_COLS_Y = [s * (520.0 + j * 280.0) for s in (-1, 1) for j in range(6)]

MARKS = {   # name: (x, y, yaw)
    "Gate": (150.0, 0.0, 0.0),
    "Lectern": (5260.0, -240.0, 180.0),
    "Friend": (3500.0, 560.0, -150.0),
}

# id: (kind, centre (x, y, z), size (x, y, z), beat id or None, text, extra)
Z = CAPSULE_Z
TRIGGERS = {
    "F_Grave": ("objective", (4380.0, 0.0, Z), (240.0, 700.0, 240.0), "F01", "", {}),
    "F_Lectern": ("eulogy", (5260.0, -240.0, Z), (220.0, 220.0, 240.0), "F02", "", {}),
    "F_Friend": ("talk", (3500.0, 470.0, Z), (300.0, 300.0, 240.0), "F03", "", {}),
}

BEATS = [
    {"id": "F01", "name": "The Rain", "trigger": "F_Grave",
     "objective": "Walk to the grave.",
     "on_start": "Lakeshore Cemetery. Four days later. It hasn't stopped raining.",
     "checkpoint": (150.0, 0.0, 0.0, 0.0)},
    {"id": "F02", "name": "Eulogy", "trigger": "F_Lectern",
     "objective": "Speak. (The lectern, by the casket)",
     "on_start": "",
     "checkpoint": (4400.0, -200.0, 0.0, 0.0)},
    {"id": "F03", "name": "The Friend", "trigger": "F_Friend",
     "objective": "Someone is waiting for you under the oak by the path.",
     "on_start": "The mourners leave in twos and threes. Nobody stays near you for long.",
     "checkpoint": (4200.0, 0.0, 0.0, 180.0)},
]

# The eulogy: (prompt, [(Rivers' line, what it does to the mourners)], default). Then the break.
EULOGY = [
    ("Begin", [
        ("Isabella was the only person who ever told me I was wrong and made me glad she did.",
         "A few quiet laughs under the umbrellas."),
        ("We met in a hospital corridor. She was lost. So was I. She found the way out.",
         "Someone in the second row starts to cry."),
    ], 0),
    ("Her", [
        ("She asked me to stay at the gala. She said it was my night.", "The rain gets louder on the canopy."),
        ("She hated cars. She said she'd only ever trust one that drove itself.", "Nobody laughs."),
    ], 0),
    ("Then", [
        ("I should have been there.", "He stops. He grips the lectern."),
        ("They took her for a necklace and a television.", "A murmur. Someone looks at the ground."),
    ], 0),
]
EULOGY_BREAK = [
    "Rivers: \"I let some stupid car unveiling kill my wife.\"",
    "The priest steps in and finishes the prayer. Rivers doesn't hear it.",
]
LINE_SECONDS = 4.5

FRIEND = {
    "opening": [
        "Friend: \"Hey. ...I'm not going to say I'm sorry again. You've heard it a hundred times.\"",
        "Friend: \"The police called me. They've got nothing. No prints, no plate.\"",
    ],
    "choice": [
        ("I'm fine.", "Friend: \"No, you're not. And that's allowed.\""),
        ("Somebody did this. Somebody's walking around today because of it.",
         "Friend: \"I know. Let the police do their job. Please.\""),
    ],
    "default": 0,
    "closing": [
        "Friend: \"Call me. Don't sit in that garage alone every night.\"",
        "He watches the friend walk to the cars. He doesn't call.",
    ],
}
END_LINES = [(0.0, "Three weeks later."), (4.0, "")]
END_SECONDS = 6.0          # then the garage (L_Ch2_Garage) opens, if it's built
CHOICE_SECONDS = 9.0

# the critical path for the offline walk check (round the chairs and the grave to the lectern, then the friend)
ROUTE = [(150, 0), (2000, 0), (4380, 0), (4760, -60), (4820, -200), (5000, -330), (5260, -330), (5260, -240),
         (5260, -330), (5000, -330), (4820, -200), (4760, -60), (4380, 0), (3600, 120), (3500, 380)]


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def eulogy_script(picks):
    """Every line of the eulogy for the choices made, the break included."""
    lines = []
    for (_prompt, options, _d), pick in zip(EULOGY, picks):
        lines.append("Rivers: \"%s\"" % options[pick][0])
        lines.append(options[pick][1])
    return lines + list(EULOGY_BREAK)


def friend_script(pick):
    said, reply = FRIEND["choice"][pick]
    return list(FRIEND["opening"]) + ["Rivers: \"%s\"" % said, reply] + list(FRIEND["closing"])
