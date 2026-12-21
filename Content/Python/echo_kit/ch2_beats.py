"""Chapter 2 'Rain' (script pp. 4-6), the garage - the investigation board as DATA.

No `unreal` import: the level (ch2_garage.py), the Play-In-Editor director (ch2_runtime.py), the offline tests
and the docs read this file. The design doc's row: "Mostly non-interactive: finding her, the rainy funeral
(eulogy choices), the friend's conversation. The garage investigation board (link CCTV stills and suspects),
and the news broadcast." Finding her is the end of L_Ch1_LakeHouse (beat C08). This level is the board.

You play Rivers, weeks later, in his garage at night. Rain on the roll-up door. The board on the east wall:
three CCTV stills, two suspect cards, a map. Each deduction asks which card answers a question (keys 1-3);
a wrong card "doesn't fit" and the question stays. Three deductions, then the TV on the bench carries the
news (the CCTV airs), then his algorithm finds them, and the chapter ends.

Everything on the board is (new): the script has the board, the CCTV on the news and "his algorithm finds
their location"; the stills, the van, the tattoo and the pawn shop are our clues for play. The robbers stay
unnamed, as in the script.

Coordinates (cm): garage x 0..900, y 0..700, z 0..320. Roll-up door on the west wall (x 0), the board on the
east wall (x 900, facing -X), the workbench and TV along the north wall (y 700), his car in the middle.
"""
GARAGE = (0.0, 900.0, 0.0, 700.0)              # x0, x1, y0, y1 (inner faces)
HEIGHT = 320.0
WALL = 20.0
CAPSULE_Z = 97.0
BOARD_X = 900.0
BOARD = (150.0, 590.0, 90.0, 270.0)            # y0, y1, z0, z1 of the cork panel on the east wall
CAR = (180.0, 660.0, 110.0, 300.0)             # x0, x1, y0, y1 of Rivers' car (parked, under a work light)
BENCH = (420.0, 860.0, 600.0, 690.0)           # x0, x1, y0, y1 of the workbench
TV = (560.0, 160.0)                            # x of the TV centre on the bench, screen width

# ------------------------------------------------------------------------------------------ the board
# card id: (y, z on the board, title, body). Cards face into the garage (-X).
CARDS = {
    "still_gate": (230.0, 225.0, "CCTV 1  -  LAKESHORE GATE  9:51 PM",
                   "A white van, lights off. Two men.\nPlate: partial, 7-K-?-?-4"),
    "still_gas": (370.0, 225.0, "CCTV 2  -  GAS STATION, LAKESHORE DR  9:20 PM",
                  "Same van at pump 4. One man pays cash.\nA tattoo on his right hand: a crown."),
    "still_pawn": (510.0, 225.0, "CCTV 3  -  RIVERSIDE PAWN  3 DAYS LATER",
                   "A man in a hood sells a necklace.\nHer necklace."),
    "suspect_van": (230.0, 135.0, "VAN  -  7-K-R-L-4",
                    "White panel van. Reported stolen\nfrom a Riverside lot in March."),
    "suspect_crown": (370.0, 135.0, "THE CROWN TATTOO",
                      "Riverside crew mark. Two members\nout on parole since spring."),
    "map_riverside": (510.0, 135.0, "MAP  -  RIVERSIDE",
                      "The pawn shop, the van lot and\nthe parole office: four blocks apart."),
}

# A deduction: (question, [card id options], index of the card that fits, string from -> to when solved, line)
DEDUCTIONS = [
    ("Which card puts the van at the house?",
     ["still_gas", "still_gate", "still_pawn"], 1, ("still_gate", "suspect_van"),
     "Rivers: \"Same van. Lights off at the gate. They knew the house.\""),
    ("Who paid for the gas?",
     ["suspect_crown", "suspect_van", "map_riverside"], 0, ("still_gas", "suspect_crown"),
     "Rivers: \"A crown on his hand. Riverside.\""),
    ("Where do they go back to?",
     ["still_gate", "map_riverside", "suspect_van"], 1, ("still_pawn", "map_riverside"),
     "Rivers: \"The van lot, the pawn shop, the parole office. Four blocks. They live there.\""),
]
CHOICE_KEYS = 3

# ------------------------------------------------------------------------------------------ beats
BEATS = [
    {"id": "G01", "name": "The Board", "kind": "reach",
     "objective": "Go to the board.",
     "on_start": "Three weeks later. The garage. Rain on the door.",
     "checkpoint": (300.0, 420.0, 0.0, 0.0)},
    {"id": "G02", "name": "Links", "kind": "deduce",
     "objective": "Link the clues. (Keys 1, 2, 3)",
     "on_start": "",
     "checkpoint": (760.0, 370.0, 0.0, 0.0)},
    {"id": "G03", "name": "The News", "kind": "broadcast",
     "objective": "",
     "on_start": "The TV on the bench comes on by itself. Channel 6.",
     "checkpoint": (600.0, 520.0, 0.0, 90.0)},
]
BOARD_ZONE = ((680.0, 890.0), (140.0, 600.0))    # x range, y range where the board can be read

NEWS_LINES = [
    (0.0, "Channel 6: \"...new footage tonight in the Lakeshore Heights killing of Isabella Rivers.\""),
    (5.0, "Channel 6: \"Police released these images of two men seen near the home.\""),
    (10.0, "On screen: the gate still. The van. Two men, faces turned away."),
    (15.0, "Channel 6: \"Anyone with information is asked to call...\""),
    (20.0, "Rivers turns the TV off. He opens the laptop."),
    (24.0, "His algorithm runs the van, the tattoo and the parole records against each other."),
    (30.0, "One address. Riverside."),
    (35.0, "CHAPTER 2 - RAIN."),
]
NEWS_SECONDS = 40.0


def beat(bid):
    for b in BEATS:
        if b["id"] == bid:
            return b
    return None


def answer_ok(deduction_index, pick):
    return DEDUCTIONS[deduction_index][2] == pick


def at_board(x, y):
    (x0, x1), (y0, y1) = BOARD_ZONE
    return x0 <= x <= x1 and y0 <= y <= y1


def line_at(schedule, t):
    got = None
    for t0, text in schedule:
        if t >= t0:
            got = text
    return got


def card_world(card_id):
    """World position of a card's centre on the board (x just off the wall, y, z)."""
    y, z, _t, _b = CARDS[card_id]
    return (BOARD_X - 6.0, y, z)
