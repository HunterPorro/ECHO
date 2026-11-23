"""Epilogue + New Game+ — pure data + pure logic, no `unreal` import.

The epilogue is chapter "E", after JE.1–JE.3 (the Miami finale, which
ends on black — design-doc Q1 is still unresolved, and nothing here
decides it). JE.1–JE.3 are the reset world's reveal; the beats in this
module are the walk through it: restored Lakemont, S5, on
L_Josh_Riverside, played after JE.3.

Two rules, both enforced by the validator:
1. The epilogue walk never changes the ending — it READS the save.
   Every beat's text that depends on the campaign is a variant keyed
   on a flag the campaign already produced (historic saves,
   squad_knows_josh / squad_blind, saved_child_1978, FAR trust, the
   Erased log, the caravan / convoy branches). No new branch is
   invented here and no fixed point is touched.
2. New Game+ is a replay mode, not a new story. A NG+ run keeps
   everything the player FOUND (Echoes, Ledger pages, journals,
   field notes, conversations) and everything the player DID that
   the world remembers (historic saves, the Squad knowing Josh's
   face, the caravan / convoy choices) — and resets everything the
   player must DO again (chapter, timeline, beats, quests, Erased
   log, headache, dialogue log). Chapters reached in an earlier
   cycle stay unlocked in chapter select.

The epilogue walk is data + a small pure state machine
(EpilogueWalk); the josh director does not drive it yet — that is a
laptop step (drive JE.4–JE.9 from the josh director after JE.3, on
L_Josh_Riverside in S5). The endings and NG+ are live today:
ending_for(gs) and new_game_plus(gs) are pure functions.
"""

from . import game_state as GS
from . import josh_beats as JB

MAP_EPILOGUE = JB.MAP_RIVERSIDE
STATE_EPILOGUE = "S5"
GROUND = JB.GROUND

# Historic figures Josh saved, in quest order. The flag names are the
# micro-ripple receipt flags from time_travel.MICRO_RIPPLES.
HISTORIC_SAVE_FLAGS = ("saved_cai_lun", "saved_lorenzo", "saved_ryoma",
                       "saved_imhotep", "saved_archimedes", "saved_hypatia",
                       "saved_leonardo", "saved_ada", "saved_curie",
                       "saved_turing", "saved_gutenberg", "saved_galileo",
                       "saved_nightingale", "saved_parks", "saved_johnson",
                       "saved_kepler", "saved_anning", "saved_darwin",
                       "saved_newton", "saved_tubman",
                       "saved_copernicus", "saved_mendel", "saved_pasteur",
                       "saved_goodall", "saved_carson",
                       "saved_euclid", "saved_pythagoras", "saved_fleming",
                       "saved_salk", "saved_franklin",
                       "saved_bell", "saved_edison", "saved_wrights",
                       "saved_earhart", "saved_armstrong",
                       "saved_tesla", "saved_babbage", "saved_hopper",
                       "saved_braille", "saved_ride")
HISTORIC_SAVE_NAMES = {"saved_cai_lun": "Cai Lun (paper, 105 CE)",
                       "saved_lorenzo": "Lorenzo de' Medici (Florence, 1478)",
                       "saved_ryoma": "Sakamoto Ryoma (Kyoto, 1867)",
                       "saved_imhotep": "Imhotep (Saqqara, c. 2650 BCE)",
                       "saved_archimedes": "Archimedes (Syracuse, 212 BCE)",
                      "saved_hypatia": "Hypatia (Alexandria, 415 CE)",
                      "saved_leonardo": "Leonardo da Vinci (Florence, 1503)",
                      "saved_ada": "Ada Lovelace (London, 1843)",
                      "saved_curie": "Marie Curie (Paris, 1898)",
                      "saved_turing": "Alan Turing (Cambridge, 1936)",
                      "saved_gutenberg": "Johannes Gutenberg (Mainz, 1455)",
                      "saved_galileo": "Galileo Galilei (Rome, 1633)",
                      "saved_nightingale": "Florence Nightingale (Scutari, 1854)",
                      "saved_parks": "Rosa Parks (Montgomery, 1955)",
                      "saved_johnson": "Katherine Johnson (Langley, 1962)",
                      "saved_kepler": "Johannes Kepler (Prague, 1609)",
                      "saved_anning": "Mary Anning (Lyme Regis, 1823)",
                      "saved_darwin": "Charles Darwin (Down House, 1859)",
                      "saved_newton": "Isaac Newton (Cambridge, 1687)",
                      "saved_tubman": "Harriet Tubman (Combahee River, 1863)",
                      "saved_copernicus": "Nicolaus Copernicus (Frombork, 1543)",
                      "saved_mendel": "Gregor Mendel (Brno, 1865)",
                      "saved_pasteur": "Louis Pasteur (Paris, 1885)",
                      "saved_goodall": "Jane Goodall (Gombe, 1960)",
                      "saved_carson": "Rachel Carson (Silver Spring, 1962)",
                      "saved_euclid": "Euclid (Alexandria, c. 300 BCE)",
                      "saved_pythagoras": "Pythagoras (Croton, c. 530 BCE)",
                      "saved_fleming": "Alexander Fleming (London, 1928)",
                      "saved_salk": "Jonas Salk (Pittsburgh, 1955)",
                      "saved_franklin": "Rosalind Franklin (London, 1953)",
                      "saved_bell": "Alexander Graham Bell (Boston, 1876)",
                      "saved_edison": "Thomas Edison (Menlo Park, 1879)",
                      "saved_wrights": "Wilbur and Orville Wright (Kitty Hawk, 1903)",
                      "saved_earhart": "Amelia Earhart (Harbour Grace, 1932)",
                      "saved_armstrong": "Neil Armstrong (the Moon, 1969)",
                      "saved_tesla": "Nikola Tesla (New York, 1888)",
                      "saved_babbage": "Charles Babbage (London, 1837)",
                      "saved_hopper": "Grace Hopper (Philadelphia, 1952)",
                      "saved_braille": "Louis Braille (Paris, 1829)",
                      "saved_ride": "Sally Ride (Cape Canaveral, 1983)"}


# ---------------------------------------------------------------------------
# The epilogue walk: JE.4–JE.9, chapter "E", S5 Riverside.
# Same beat shape as josh_beats._b (id, chapter, name, objective,
# trigger, mechanic, on_start, on_done, checkpoint, reads_flags).
# ---------------------------------------------------------------------------
def _b(bid, name, objective, trigger, mechanic, on_start, on_done,
       checkpoint, reads_flags=()):
    d = {"id": bid, "chapter": "E", "map": MAP_EPILOGUE,
         "name": name, "objective": objective, "trigger": trigger,
         "mechanic": mechanic, "on_start": on_start, "on_done": on_done,
         "checkpoint": checkpoint}
    if reads_flags:
        d["reads_flags"] = list(reads_flags)
    return d


EPILOGUE_BEATS = [
    _b("JE.4", "The Bodega, Restored",
       "Walk to the bodega. The bell over the door still rings.",
       "TRG_EP_Bodega", "objective",
       "The bodega stands. The same bell. The same smell of coffee and bread.",
       "Dad is behind the counter. He looks up. 'You look like you have been gone for years.'",
       (-2000, 0, GROUND, 0)),
    _b("JE.5", "The Library Remembers",
       "Walk to the library. What you saved is on the shelves now.",
       "TRG_EP_Library", "objective",
       "The library's oldest paper is dated 105 CE. A circle diagram hangs by the door.",
       "What you saved is not a secret here. It is a shelf. It is a room. It is a wing.",
       (-1000, 800, GROUND, 0),
       reads_flags=HISTORIC_SAVE_FLAGS),
    _b("JE.6", "The Wall Comes Down",
       "Walk to where the Rivers Industries wall stood.",
       "TRG_EP_Wall", "objective",
       "The wall is coming down, piece by piece. People are taking the pieces home.",
       "No floodlights. No checkpoints. Just a street, and people walking down it.",
       (0, -1500, GROUND, 0)),
    _b("JE.7", "The Memorial",
       "Walk to the FAR memorial. Read the names.",
       "TRG_EP_Memorial", "objective",
       "The memorial lists the names of the people the war took — and the worlds it erased.",
       "Some names you know. Some you only know from the Erased page. All of them are here.",
       (1000, 1000, GROUND, 0)),
    _b("JE.8", "The Known Face",
       "A stranger stops you on the street. Do they know your face?",
       "TRG_EP_Face", "dialogue",
       "A stranger stops you. They look at you for a long time.",
       "It depends on what you did in the past — and whether the Squad saw you do it.",
       (1500, 0, GROUND, 0),
       reads_flags=("squad_knows_josh",)),
    _b("JE.9", "The Unveiling, Again",
       "Ten years later: the Joshua Industries gala. The same speech.",
       "TRG_EP_Gala", "objective",
       "The gala hall, again. The same podium. The same words. Yours now.",
       "Three million orders. The Echo, unveiled — at Joshua Industries. THE END.",
       (2500, 0, GROUND, 0)),
]

# trigger id -> (kind, centre, half-extents, beat id, checklist label, extra)
TRIGGERS = {
    "TRG_EP_Bodega": ("objective", (-2000, 0, GROUND), (300, 300, 240), "JE.4", "", {}),
    "TRG_EP_Library": ("objective", (-1000, 800, GROUND), (300, 300, 240), "JE.5", "", {}),
    "TRG_EP_Wall": ("objective", (0, -1500, GROUND), (300, 300, 240), "JE.6", "", {}),
    "TRG_EP_Memorial": ("objective", (1000, 1000, GROUND), (300, 300, 240), "JE.7", "", {}),
    "TRG_EP_Face": ("dialogue", (1500, 0, GROUND), (300, 300, 240), "JE.8", "", {}),
    "TRG_EP_Gala": ("objective", (2500, 0, GROUND), (300, 300, 240), "JE.9", "", {}),
}

# JE.8 dialogue: tone-only, no choice effect (the variant is in the
# line the director prints, not in a flag). Format (tag, line, response).
DIALOGUE = {
    "JE.8": [
        ("say_hello", "Say hello. You are not hiding anymore.",
         "'I know you,' they say. 'You were there. In the past. I remember the face.'"),
        ("keep_walking", "Keep walking. Some faces are better left unknown.",
         "You keep walking. The stranger watches you go, and says nothing."),
    ],
}

# JE.8 variant lines, keyed on the save flag. The director prints the
# "squad_knows_josh" line when the Squad saw Josh intervene in a
# historic quest, and the default line when they never did.
FACE_VARIANTS = {
    "squad_knows_josh": "The stranger's eyes widen. 'I saw you. In Luoyang. In Florence. You were there.'",
    "default": "The stranger squints, then shakes their head. 'Sorry. You just look familiar.'",
}

# JE.5 variant lines: one per saved figure, printed for each flag the
# save carries. A figure Josh did not save has no line — the shelf is
# empty where their artefact would have been.
LIBRARY_LINES = {
    "saved_cai_lun": "The oldest paper in the library is dated 105 CE. It is damp, and it is real.",
    "saved_lorenzo": "The Medici wing is full of paintings that were never burned.",
    "saved_ryoma": "A letter in the archive, half-written, in Ryoma's hand — finished, this time.",
    "saved_imhotep": "The pyramid plan is in the museum. Four thousand years old, and it starts with a step.",
    "saved_archimedes": "A circle diagram hangs by the door. The sand never got disturbed.",
    "saved_hypatia": "A commentary on Euclid sits on the shelf — a book that was burned, twice, and is here anyway.",
    "saved_leonardo": "A sketchbook page hangs in the museum — a flying machine, drawn in mirror writing.",
    "saved_ada": "The Notes are on the shelf — the first algorithm, printed and shelved, a hundred years early.",
    "saved_curie": "A copy of a notebook page is in the museum. The originals are sealed away, and always were.",
    "saved_turing": "The 1936 paper is on the shelf — the machine that can be any machine.",
    "saved_gutenberg": "A Gutenberg page is on the shelf — printed, not copied by hand.",
    "saved_galileo": "The Dialogue is on the shelf — banned, and read anyway.",
    "saved_nightingale": "A rose diagram hangs by the door — the deaths, counted honestly.",
    "saved_parks": "A bus seat stands in the corner, roped off — the seat she would not give up.",
    "saved_johnson": "A trajectory sheet is on the shelf — checked by hand, flown around the Earth.",
    "saved_kepler": "The Astronomia Nova is on the shelf — Mars moves in an ellipse, and the book says so.",
    "saved_anning": "A plesiosaur skeleton stands in the museum — long neck, four flippers, dug out of a cliff.",
    "saved_darwin": "The Origin is on the shelf — first printing, 1,250 copies, sold out on the day.",
    "saved_newton": "The Principia is on the shelf — one law, for the apple and the Moon alike.",
    "saved_tubman": "A lantern from the Combahee hangs by the door — the night the river carried more than seven hundred people to freedom.",
    "saved_copernicus": "The De revolutionibus is on the shelf — the Earth moves, and the book says so.",
    "saved_mendel": "Mendel's paper is on the shelf — three to one, and the hidden trait, counted by hand.",
    "saved_pasteur": "Pasteur's vaccine is on the shelf — the first rabies vaccine, and the boy lived.",
    "saved_goodall": "Goodall's field notes are on the shelf — the chimps make tools, and the notes say so.",
    "saved_carson": "Silent Spring is on the shelf — the birds came back, and the book says so.",
    "saved_euclid": "The Elements is on the shelf — thirteen books, and the world proved by hand.",
    "saved_pythagoras": "The theorem is on the shelf — three, four, five, and the squares add up.",
    "saved_fleming": "The penicillin plate is in the museum — the mould, and the ring where nothing grows.",
    "saved_salk": "The polio vaccine is on the shelf — grown, killed, tested, and the trial said so.",
    "saved_franklin": "Photo 51 is on the shelf — the X, and the helix it proves.",
    "saved_bell": "Bell's notebook is on the shelf — 'Mr. Watson, come here, I want you' — the first call, written down.",
    "saved_edison": "Edison's bulb is in the museum — a cotton thread, carbonized, that burned thirteen and a half hours.",
    "saved_wrights": "The Wrights' photograph is on the shelf — twelve seconds in the air, and the world after it.",
    "saved_earhart": "Earhart's logbook is on the shelf — 2,026 miles, alone, and the field at Culmore.",
    "saved_armstrong": "Armstrong's flight plan is on the shelf — one small step, and the Moon, and the world watching.",
    "saved_tesla": "Tesla's patent is on the shelf — 381,968, the motor that turns with no commutator.",
    "saved_babbage": "Babbage's plans are on the shelf — the Store, the Mill, and the cards that tell them what to do.",
    "saved_hopper": "Hopper's tape is on the shelf — A-0, the first compiler, and the call numbers that run it.",
    "saved_braille": "Braille's book is on the shelf — six dots, and sixty-three characters, and a fingertip that reads.",
    "saved_ride": "Ride's checklist is on the shelf — June 18, 1983, and the first American woman in space.",
}


def face_variant(gs):
    """Which JE.8 line the director prints for this save."""
    if "squad_knows_josh" in gs.flags:
        return FACE_VARIANTS["squad_knows_josh"]
    return FACE_VARIANTS["default"]


def library_lines(gs):
    """JE.5 lines for the figures this save actually saved, in quest order."""
    return [LIBRARY_LINES[f] for f in HISTORIC_SAVE_FLAGS if f in gs.flags]

# Anchor library lines (deepening 6): one line per anchor choice flag,
# read by anchor_lines() for the JE.5 walk. Anchors change what the
# present remembers, never the trial outcome — so these lines are
# memories, not ripples: no flag here moves a timeline state.
ANCHOR_LIBRARY_LINES = {
    "a2f_told_boy": "A boy at the counter, asking if the shop would still be here tomorrow. Someone told him yes.",
    "a2f_silent_boy": "A boy at the counter, asking if the shop would still be here tomorrow. No one answered.",
    "a3f_warned_fifth": "A door, locked a fifth time. The warning never stuck, but the lock did.",
    "a3f_silent_fifth": "A door, and a porch light left on. The night did not change, and neither did the lock.",
    "a4f_told_safe": "A name on a ledger page, and a landlady who believes it keeps her boy safe.",
    "a4f_silent_safe": "A name on a ledger page, and a hallway where the question was never answered.",
}


def anchor_lines(gs):
    """JE.5 lines for the anchor choices this save actually made, in anchor order."""
    return [ANCHOR_LIBRARY_LINES[f] for f in
            ("a2f_told_boy", "a2f_silent_boy", "a3f_warned_fifth", "a3f_silent_fifth",
             "a4f_told_safe", "a4f_silent_safe") if f in gs.flags]


# ---------------------------------------------------------------------------
# Endings — lenses over the save, not new branches.
# ---------------------------------------------------------------------------
# Each lens: (id, title, summary line). ending_for() decides which
# lenses a save earns; the primary is the first earned lens in this
# order. "The Quiet Return" is always earned, so every save has a
# primary. No lens changes JE.2 / JE.3 — those beats are the ending
# as written (Q1 unresolved); the lenses are what the epilogue walk
# and the ending screen say about how the player got there.
ENDING_LENSES = [
    {"id": "known_face",
     "title": "The Known Face",
     "summary": "The Death Squad saw your face in the past, and the past remembers you."},
    {"id": "witness",
     "title": "The Witness",
     "summary": "You told the squad leader what the flash showed — a child — and the war never let you take it back."},
    {"id": "remembered",
     "title": "The Remembered",
     "summary": "You saved three or more of history's dead — and history kept the receipt."},
    {"id": "family",
     "title": "The Family Saved",
     "summary": "A child lived in 1978 because you chose the child over the building."},
    {"id": "named",
     "title": "The Named",
     "summary": "You learned a dying soldier's name in the warehouse, and the memorial lists it first."},
    {"id": "trusted",
     "title": "The Trusted",
     "summary": "The FAR trusted you with everything — and you were worth it."},
    {"id": "ally",
     "title": "The Ally",
     "summary": "You did enough for the FAR that the wall came down with your name on it."},
    {"id": "erased",
     "title": "The Erased",
     "summary": "Five or more worlds were erased on your way here. You carry their names."},
    {"id": "caravan",
     "title": "The Supplies",
     "summary": "You took the caravan's supplies — or you let them pass. Either way, someone ate."},
    {"id": "convoy",
     "title": "The Ambush",
     "summary": "The convoy went your way — ambush or sabotage, the Squad never saw it coming."},
    {"id": "echo",
     "title": "The Echo",
     "summary": "You kept Ava's last words on the line, and the reset world still hears them."},
    # Sprint 6 of the second 10 (Josh deepening 3): three more lenses,
    # each from a second option of a new Josh dialogue beat — the
    # guide's medicine promise, the marcher's plan, Dylan's answered
    # doubt. They sit after "echo" and before "quiet_return" in
    # LENS_ORDER, so neither the full-campaign walk (first options)
    # nor the slice-3 cold walk changes its ending.
    {"id": "price",
     "title": "The Price",
     "summary": "You paid the sewer guide's price in medicine, not in promises — and the reset world kept the receipt."},
    {"id": "plan",
     "title": "The Plan",
     "summary": "You told the marcher the plan, and the crowd carried it up top while you carried it under."},
    {"id": "doubt",
     "title": "The Doubt",
     "summary": "You answered Dylan's doubt in the library, and he went in knowing why."},
    # Sprint 5 of the third 10 (Josh deepening 4): three more lenses,
    # each from a second option of a new Josh dialogue beat — swearing
    # on Ava's name, putting the tip-jar cash back, telling mom
    # "school". Same safeguard: the walk takes first options, so it
    # earns none of them and still ends The Witness. Whether these
    # lenses should need side-quest flags instead is Hunter's call;
    # nothing is re-ordered or gated here.
    {"id": "sworn",
     "title": "The Sworn",
     "summary": "You swore on Ava's name, not on the plan — and the reset world kept the promise."},
    {"id": "returned",
     "title": "The Returned",
     "summary": "You put the tip-jar cash back. The shop kept its quiet, and you kept yours."},
    {"id": "kept",
     "title": "The Kept",
     "summary": "You told your mother school, and kept the truth. She believed you, and she knew."},
    # Sprint 5 of the fourth 10 (Josh deepening 5): three more
    # lenses, each from a second option of a new Josh dialogue beat —
    # staying silent about Rivers' hands, leaving the shelter list,
    # trusting the plan blind. Same safeguard: the walk takes first
    # options, so it earns none of them and still ends The Witness.
    # Whether these lenses should need side-quest flags instead is
    # Hunter's call; nothing is re-ordered or gated here.
    {"id": "silence",
     "title": "The Silence",
     "summary": "You stayed silent about what Rivers' hands had done. The squad filed your silence with the rest."},
    {"id": "list",
     "title": "The List",
     "summary": "You left the shelter list with the survivors. Someone else carried it home."},
    {"id": "blind",
     "title": "The Blind Trust",
     "summary": "You trusted the plan without naming its weak spot. The plan held. This time."},
    {"id": "uncounted",
     "title": "The Uncounted",
     "summary": "You let the Squad keep the undertaker's ledger. The dead stayed uncounted."},
    {"id": "cold",
     "title": "The Cold",
     "summary": "You took the ice for the safe house and left the keeper short. The safe house stayed cold, and so did the keeper's door."},
    {"id": "dark_lamp",
     "title": "The Dark Lamp",
     "summary": "You told the keeper's daughter the lamp was never lit. She stopped keeping the log."},
    {"id": "quiet_return",
     "title": "The Quiet Return",
     "summary": "You came home. The world is whole. That is the whole story."},
]


def ending_for(gs):
    """The ending lenses a save earns. Returns {primary, earned,
    saved_count, summary}. Deterministic: same save, same ending."""
    earned = []
    if "squad_knows_josh" in gs.flags:
        earned.append("known_face")
    # Sprint 8 (Josh deepening 2): the new lenses read the flags the
    # new Josh dialogue choices set — telling the leader about the
    # flash, learning the soldier's name, keeping Ava's last call.
    if "told_squad_flash" in gs.flags:
        earned.append("witness")
    saved_count = len([f for f in HISTORIC_SAVE_FLAGS if f in gs.flags])
    if saved_count >= 3:
        earned.append("remembered")
    if "saved_child_1978" in gs.flags:
        earned.append("family")
    if "soldier_named" in gs.flags:
        earned.append("named")
    trust = gs.far_trust
    if trust >= 6:
        earned.append("trusted")
    elif trust >= 3:
        earned.append("ally")
    if len(gs.erased_log) >= 5:
        earned.append("erased")
    if "caravan_took_supplies" in gs.flags or "caravan_let_pass" in gs.flags:
        earned.append("caravan")
    if "convoy_ambush" in gs.flags or "convoy_sabotage" in gs.flags:
        earned.append("convoy")
    if "ava_echo_kept" in gs.flags:
        earned.append("echo")
    # Sprint 6 of the second 10 (Josh deepening 3): the new lenses read
    # the flags the new Josh dialogue choices set — the guide's
    # medicine promise, the marcher's plan, Dylan's answered doubt.
    if "guide_promised_medicine" in gs.flags:
        earned.append("price")
    if "told_marcher_plan" in gs.flags:
        earned.append("plan")
    if "dylan_doubt_answered" in gs.flags:
        earned.append("doubt")
    # Sprint 5 of the third 10 (Josh deepening 4): the three new
    # lenses read the flags the new Josh dialogue choices set.
    if "swore_on_ava" in gs.flags:
        earned.append("sworn")
    if "returned_tip_cash" in gs.flags:
        earned.append("returned")
    if "told_mom_school" in gs.flags:
        earned.append("kept")
    # Sprint 5 of the fourth 10 (Josh deepening 5): the three new
    # lenses read the flags the new Josh dialogue choices set.
    if "stayed_silent_rivers" in gs.flags:
        earned.append("silence")
    if "left_shelter_list" in gs.flags:
        earned.append("list")
    if "trusted_plan_blind" in gs.flags:
        earned.append("blind")
    # Sprint 3 of the seventh 10 (Josh deepening 6): the three new
    # lenses read the flags the new Josh dialogue choices set.
    if "let_squad_keep_ledger" in gs.flags:
        earned.append("uncounted")
    if "took_ice_short_keeper" in gs.flags:
        earned.append("cold")
    if "told_daughter_lamp_dark" in gs.flags:
        earned.append("dark_lamp")
    earned.append("quiet_return")
    by_id = {lens["id"]: lens for lens in ENDING_LENSES}
    primary = by_id[earned[0]]
    summary = " / ".join(by_id[e]["summary"] for e in earned)
    return {"primary": primary, "earned": earned,
            "saved_count": saved_count, "summary": summary}


# ---------------------------------------------------------------------------
# New Game+.
# ---------------------------------------------------------------------------
# Flags a NG+ run keeps: everything the player FOUND (collectibles)
# and everything the world remembers the player DOING (historic saves,
# the Squad knowing Josh, the caravan / convoy choices, the 1978
# choice). Everything else resets. The kept flags are a prefix match
# (collectibles) plus an exact list (choices the world remembers).
KEPT_FLAG_PREFIXES = ("echo_", "journal_", "ledger_", "note_",
                      "fieldnote_", "talked_", "rivers_", "saved_")
KEPT_FLAGS_EXACT = frozenset(
    HISTORIC_SAVE_FLAGS
    + ("squad_knows_josh", "squad_blind",
       "caravan_took_supplies", "caravan_let_pass",
       "convoy_ambush", "convoy_sabotage",
       "saved_child_1978", "saved_building_1978",
       # Sprint 8 (Josh deepening 2): the three lens flags are things
       # the world remembers the player doing, so NG+ keeps them.
       "told_squad_flash", "soldier_named", "ava_echo_kept",
       # Sprint 6 of the second 10 (Josh deepening 3): the three new
       # lens flags are things the world remembers the player doing,
       # so NG+ keeps them too.
       "guide_promised_medicine", "told_marcher_plan",
       "dylan_doubt_answered",
       # Sprint 5 of the third 10 (Josh deepening 4): the three new
       # lens flags — swearing on Ava, returning the tip-jar cash,
       # telling mom "school" — are things the world remembers the
       # player doing, so NG+ keeps them too.
       "swore_on_ava", "returned_tip_cash",
       "told_mom_school",
       # Sprint 5 of the fourth 10 (Josh deepening 5): the three new
       # lens flags — staying silent about Rivers, leaving the
       # shelter list, trusting the plan blind — are things the world
       # remembers the player doing, so NG+ keeps them too.
       "stayed_silent_rivers", "left_shelter_list",
       "trusted_plan_blind",
       # Sprint 3 of the seventh 10 (Josh deepening 6): the three new
       # lens flags — letting the Squad keep the undertaker's ledger,
       # taking the ice and leaving the keeper short, telling the
       # keeper's daughter the lamp was never lit — are things the
       # world remembers the player doing, so NG+ keeps them too.
       "let_squad_keep_ledger", "took_ice_short_keeper",
       "told_daughter_lamp_dark"))


def kept_flags(gs):
    """The flags a New Game+ run carries over from this save."""
    return {f for f in gs.flags
            if f.startswith(KEPT_FLAG_PREFIXES) or f in KEPT_FLAGS_EXACT}


def new_game_plus(gs):
    """Start a New Game+ run from a finished save. Returns a fresh
    GameState at the prologue, S0, with the kept flags, the chapters
    this save reached still unlocked in chapter select, and the cycle
    count +1. The old save is not modified. Delegates to
    game_state.start_new_game_plus() — the carry-over list lives
    there, so the two can never drift."""
    return GS.start_new_game_plus(gs)


def ngplus_summary(gs):
    """What the New Game+ screen shows for a finished save."""
    kept = kept_flags(gs)
    return {"cycles_completed": gs.ngplus_cycles,
            "kept_flags": len(kept),
            "kept_echoes": len([f for f in kept if f.startswith("echo_")]),
            "kept_journals": len([f for f in kept
                                  if f.startswith(("journal_", "note_", "fieldnote_"))]),
            "saved_figures": [HISTORIC_SAVE_NAMES[f] for f in HISTORIC_SAVE_FLAGS
                              if f in kept],
            "chapters_unlocked": sorted(gs.ngplus_chapters
                                        or {ch for ch in GS.CHAPTERS
                                            if GS.CHAPTERS.index(ch)
                                            <= GS.CHAPTERS.index(gs.chapter)},
                                        key=GS.CHAPTERS.index)}


# ---------------------------------------------------------------------------
# Epilogue walk state machine (pure; the josh director drives it on the
# laptop after JE.3). JE.4–JE.9 in order; a beat completes when its
# trigger fires. No Unreal import — this is the offline mirror.
# ---------------------------------------------------------------------------
class EpilogueWalk:
    """The epilogue walk, JE.4–JE.9, in order."""

    def __init__(self, gs):
        self.gs = gs
        self.index = 0
        self.done = []

    @property
    def current(self):
        if self.index >= len(EPILOGUE_BEATS):
            return None
        return EPILOGUE_BEATS[self.index]

    def advance(self, trigger_id):
        """Fire a trigger. Returns (ok, message). Out-of-order triggers
        are refused — the walk is a walk, not a checklist."""
        beat = self.current
        if beat is None:
            return False, "The epilogue walk is finished."
        if trigger_id != beat["trigger"]:
            return False, "Expected %s (%s), not %s." % (
                beat["trigger"], beat["id"], trigger_id)
        self.gs.complete_beat(beat["id"])
        self.done.append(beat["id"])
        self.index += 1
        return True, beat["on_done"]

    def status(self):
        beat = self.current
        return {"current": beat["id"] if beat else None,
                "done": list(self.done),
                "ending": ending_for(self.gs)["primary"]["title"]}


# Alias so the audit's BEAT_MODULES table (and any other whole-
# campaign count) can treat the epilogue walk like any other beat
# module: BEATS is the walk, TRIGGERS its triggers, DIALOGUE its
# dialogue table.
BEATS = EPILOGUE_BEATS
def validate_epilogue():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    from . import dialogue as DLG
    from . import time_travel as TT
    # Beats: 6, unique ids, chapter E, map + state, triggers resolve.
    ids = [b["id"] for b in EPILOGUE_BEATS]
    if len(ids) != len(set(ids)):
        errors.append("epilogue beat ids are not unique")
    if ids != ["JE.4", "JE.5", "JE.6", "JE.7", "JE.8", "JE.9"]:
        errors.append("epilogue beats are %s, expected JE.4–JE.9" % ids)
    for b in EPILOGUE_BEATS:
        if b["chapter"] != "E" or b["map"] != MAP_EPILOGUE:
            errors.append("epilogue beat %s is not ch. E on %s" % (b["id"], MAP_EPILOGUE))
        if b["trigger"] not in TRIGGERS:
            errors.append("epilogue beat %s names unknown trigger %s" % (b["id"], b["trigger"]))
        if not b["name"] or not b["objective"] or not b["on_start"] or not b["on_done"]:
            errors.append("epilogue beat %s has an empty field" % b["id"])
        c = b["checkpoint"]
        bounds = JB.MAP_BOUNDS[MAP_EPILOGUE]
        if not (bounds[0] <= c[0] <= bounds[1] and bounds[2] <= c[1] <= bounds[3]):
            errors.append("epilogue beat %s checkpoint %s outside %s" % (b["id"], c, MAP_EPILOGUE))
        # reads_flags must be flags some earlier beat produces: the
        # historic save flags are MICRO_RIPPLES receipt flags, and the
        # Squad-knowledge flags are dialogue choice effects.
        produced = {v[0] for v in TT.MICRO_RIPPLES.values()}
        produced |= {"squad_knows_josh", "squad_blind"}
        for f in b.get("reads_flags", ()):
            if f not in produced:
                errors.append("epilogue beat %s reads flag %s, never produced"
                              % (b["id"], f))
    for tid, (kind, centre, _ext, bid, _label, _extra) in TRIGGERS.items():
        if bid not in ids:
            errors.append("epilogue trigger %s names unknown beat %s" % (tid, bid))
        bounds = JB.MAP_BOUNDS[MAP_EPILOGUE]
        if not (bounds[0] <= centre[0] <= bounds[1]
                and bounds[2] <= centre[1] <= bounds[3]):
            errors.append("epilogue trigger %s centre %s outside %s" % (tid, centre, MAP_EPILOGUE))
    # Dialogue: JE.8 normalises, tone-only (no choice effect anywhere).
    try:
        choices = DLG.normalize_choices("JE.8", DIALOGUE["JE.8"], "tag_text_response")
    except ValueError as exc:
        errors.append("epilogue dialogue JE.8 does not normalise: %s" % exc)
        choices = []
    if len(choices) != 2:
        errors.append("epilogue dialogue JE.8 has %d options, expected 2" % len(choices))
    for bid in DIALOGUE:
        if bid not in ids:
            errors.append("epilogue dialogue %s is not an epilogue beat" % bid)
    # Face variants: both keys exist, and the known-face line names the
    # flag the historic quests set.
    if set(FACE_VARIANTS) != {"squad_knows_josh", "default"}:
        errors.append("face variants are %s" % sorted(FACE_VARIANTS))
    if set(LIBRARY_LINES) != set(HISTORIC_SAVE_FLAGS):
        errors.append("library lines cover %s, expected the 5 historic save flags"
                      % sorted(LIBRARY_LINES))
    # Endings: deterministic, every save earns the default, the primary
    # is always the first earned lens.
    gs0 = GS.GameState("E", "S5")
    e0 = ending_for(gs0)
    if e0["primary"]["id"] != "quiet_return" or e0["earned"] != ["quiet_return"]:
        errors.append("empty save does not earn only the quiet return: %s" % e0["earned"])
    if ending_for(gs0) != e0:
        errors.append("ending_for is not deterministic")
    gs1 = GS.GameState("E", "S5")
    gs1.flags.update({"squad_knows_josh", "saved_cai_lun", "saved_lorenzo",
                      "saved_ryoma", "saved_child_1978"})
    gs1.erased_log = [("Q%d" % i, "S2", "S3") for i in range(6)]
    e1 = ending_for(gs1)
    if e1["primary"]["id"] != "known_face":
        errors.append("known-face save primary is %s, expected known_face" % e1["primary"]["id"])
    if e1["saved_count"] != 3 or "remembered" not in e1["earned"]:
        errors.append("3-save ending missing 'remembered': %s" % e1["earned"])
    if "family" not in e1["earned"] or "erased" not in e1["earned"]:
        errors.append("known-face save missing family/erased lenses: %s" % e1["earned"])
    # Sprint 8 (Josh deepening 2): the three new lenses, each from its
    # own Josh choice flag — and NG+ keeps all three flags. The count
    # moved with every later deepening (18 -> 21 -> 24); this pin is
    # the live total, not the Sprint 8 total.
    if len(ENDING_LENSES) != 24:
        errors.append("ending lenses are %d, expected 24" % len(ENDING_LENSES))
    gs1b = GS.GameState("E", "S5")
    gs1b.flags.update({"told_squad_flash", "soldier_named", "ava_echo_kept"})
    e1b = ending_for(gs1b)
    for lens in ("witness", "named", "echo"):
        if lens not in e1b["earned"]:
            errors.append("Sprint 8 save missing lens %s: %s" % (lens, e1b["earned"]))
    if e1b["primary"]["id"] != "witness":
        errors.append("Sprint 8 save primary is %s, expected witness" % e1b["primary"]["id"])
    ngs1b = new_game_plus(gs1b)
    for f in ("told_squad_flash", "soldier_named", "ava_echo_kept"):
        if f not in ngs1b.flags:
            errors.append("NG+ dropped Sprint 8 lens flag %s" % f)
    # Sprint 6 of the second 10 (Josh deepening 3): the three new
    # lenses, each from its own Josh choice flag — and NG+ keeps all
    # three flags. The three flags are the SECOND option of their
    # beats, so a first-option walk does not earn them.
    gs1c = GS.GameState("E", "S5")
    gs1c.flags.update({"guide_promised_medicine", "told_marcher_plan",
                       "dylan_doubt_answered"})
    e1c = ending_for(gs1c)
    for lens in ("price", "plan", "doubt"):
        if lens not in e1c["earned"]:
            errors.append("Sprint 16 save missing lens %s: %s" % (lens, e1c["earned"]))
    if e1c["primary"]["id"] != "price":
        errors.append("Sprint 16 save primary is %s, expected price" % e1c["primary"]["id"])
    if e1c["earned"] != ["price", "plan", "doubt", "quiet_return"]:
        errors.append("Sprint 16 save earned %s, expected [price, plan, doubt, quiet_return]"
                      % e1c["earned"])
    ngs1c = new_game_plus(gs1c)
    for f in ("guide_promised_medicine", "told_marcher_plan", "dylan_doubt_answered"):
        if f not in ngs1c.flags:
            errors.append("NG+ dropped Sprint 16 lens flag %s" % f)
    # Sprint 5 of the third 10 (Josh deepening 4): the three new
    # lenses, each from its own Josh choice flag — and NG+ keeps all
    # three flags. The three flags are the SECOND option of their
    # beats, so a first-option walk does not earn them.
    gs1d = GS.GameState("E", "S5")
    gs1d.flags.update({"swore_on_ava", "returned_tip_cash",
                       "told_mom_school"})
    e1d = ending_for(gs1d)
    for lens in ("sworn", "returned", "kept"):
        if lens not in e1d["earned"]:
            errors.append("Sprint 25 save missing lens %s: %s" % (lens, e1d["earned"]))
    if e1d["primary"]["id"] != "sworn":
        errors.append("Sprint 25 save primary is %s, expected sworn" % e1d["primary"]["id"])
    if e1d["earned"] != ["sworn", "returned", "kept", "quiet_return"]:
        errors.append("Sprint 25 save earned %s, expected [sworn, returned, kept, quiet_return]"
                      % e1d["earned"])
    ngs1d = new_game_plus(gs1d)
    for f in ("swore_on_ava", "returned_tip_cash", "told_mom_school"):
        if f not in ngs1d.flags:
            errors.append("NG+ dropped Sprint 25 lens flag %s" % f)
    # Sprint 5 of the fourth 10 (Josh deepening 5): the three new
    # lenses, each from its own Josh choice flag — and NG+ keeps all
    # three flags. The three flags are the SECOND option of their
    # beats, so a first-option walk does not earn them.
    gs1e = GS.GameState("E", "S5")
    gs1e.flags.update({"stayed_silent_rivers", "left_shelter_list",
                       "trusted_plan_blind"})
    e1e = ending_for(gs1e)
    for lens in ("silence", "list", "blind"):
        if lens not in e1e["earned"]:
            errors.append("Sprint 35 save missing lens %s: %s" % (lens, e1e["earned"]))
    if e1e["primary"]["id"] != "silence":
        errors.append("Sprint 35 save primary is %s, expected silence" % e1e["primary"]["id"])
    if e1e["earned"] != ["silence", "list", "blind", "quiet_return"]:
        errors.append("Sprint 35 save earned %s, expected [silence, list, blind, quiet_return]"
                      % e1e["earned"])
    ngs1e = new_game_plus(gs1e)
    for f in ("stayed_silent_rivers", "left_shelter_list", "trusted_plan_blind"):
        if f not in ngs1e.flags:
            errors.append("NG+ dropped Sprint 35 lens flag %s" % f)
    # Sprint 3 of the seventh 10 (Josh deepening 6): the three new
    # lenses, each from its own Josh choice flag — and NG+ keeps all
    # three flags. The three flags are the SECOND option of their
    # beats, so a first-option walk does not earn them.
    gs1f = GS.GameState("E", "S5")
    gs1f.flags.update({"let_squad_keep_ledger", "took_ice_short_keeper",
                       "told_daughter_lamp_dark"})
    e1f = ending_for(gs1f)
    for lens in ("uncounted", "cold", "dark_lamp"):
        if lens not in e1f["earned"]:
            errors.append("Sprint 3/7 save missing lens %s: %s" % (lens, e1f["earned"]))
    if e1f["primary"]["id"] != "uncounted":
        errors.append("Sprint 3/7 save primary is %s, expected uncounted" % e1f["primary"]["id"])
    if e1f["earned"] != ["uncounted", "cold", "dark_lamp", "quiet_return"]:
        errors.append("Sprint 3/7 save earned %s, expected [uncounted, cold, dark_lamp, quiet_return]"
                      % e1f["earned"])
    ngs1f = new_game_plus(gs1f)
    for f in ("let_squad_keep_ledger", "took_ice_short_keeper", "told_daughter_lamp_dark"):
        if f not in ngs1f.flags:
            errors.append("NG+ dropped Sprint 3/7 lens flag %s" % f)
    # The walk: in order only, finishes, records the beats.
    w = EpilogueWalk(GS.GameState("E", "S5"))
    ok, _msg = w.advance("TRG_EP_Library")
    if ok:
        errors.append("epilogue walk accepted an out-of-order trigger")
    for b in EPILOGUE_BEATS:
        ok, _msg = w.advance(b["trigger"])
        if not ok:
            errors.append("epilogue walk refused %s" % b["trigger"])
    if w.current is not None or len(w.done) != 6:
        errors.append("epilogue walk did not finish after 6 beats")
    if not all(w.gs.did_beat(b["id"]) for b in EPILOGUE_BEATS):
        errors.append("epilogue walk did not record its beats in the save")
    # New Game+: keeps found/done flags, resets the run, cycles +1,
    # chapters stay unlocked, save/load round-trips.
    gs2 = GS.GameState("E", "S5")
    gs2.flags.update({"echo_paper_sheet", "journal_rivers_journal_1",
                      "ledger_S3", "note_historic_note_1",
                      "fieldnote_market", "talked_hl_conv_dylan_seam",
                      "saved_cai_lun", "squad_knows_josh",
                      "caravan_took_supplies", "convoy_ambush",
                      "warned_lorenzo", "some_random_flag"})
    gs2.completed_beats.update({"P01", "JE.3"})
    gs2.quests_done.update({"Q_HIST_CHINA"})
    gs2.erased_log = [("Q_S0_TIPLINE", "S0", "S1")]
    gs2.headache = 55.0
    ngs = new_game_plus(gs2)
    if ngs.chapter != "P" or ngs.timeline_sid != "S0":
        errors.append("NG+ did not reset to the prologue / S0")
    if not ngs.ngplus or ngs.ngplus_cycles != 1:
        errors.append("NG+ flag / cycle wrong: %s / %s" % (ngs.ngplus, ngs.ngplus_cycles))
    if "some_random_flag" in ngs.flags or "warned_lorenzo" in ngs.flags:
        errors.append("NG+ kept a flag it should not have")
    for f in ("echo_paper_sheet", "journal_rivers_journal_1", "ledger_S3",
              "note_historic_note_1", "fieldnote_market",
              "talked_hl_conv_dylan_seam", "saved_cai_lun",
              "squad_knows_josh", "caravan_took_supplies", "convoy_ambush"):
        if f not in ngs.flags:
            errors.append("NG+ dropped kept flag %s" % f)
    if ngs.completed_beats or ngs.quests_done or ngs.erased_log or ngs.headache:
        errors.append("NG+ did not reset beats / quests / Erased log / headache")
    if "19" not in ngs.ngplus_chapters or "E" not in ngs.ngplus_chapters:
        errors.append("NG+ did not keep the chapters this save reached")
    rt = GS.GameState.from_dict(ngs.to_dict())
    if not rt.ngplus or rt.ngplus_cycles != 1 or rt.flags != ngs.flags:
        errors.append("NG+ save did not round-trip")
    if "P" not in rt.ngplus_chapters or rt.ngplus_chapters != ngs.ngplus_chapters:
        errors.append("NG+ chapters did not round-trip")
    # Detour entry states (audit N-13–N-17): a save that reached ch. 7
    # via Trials 2/3 enters in S1b, not the CHAPTER_MAP S1 — and the
    # same for 11b / 13c / 15. The no-detour save keeps the map state.
    gs3 = GS.GameState("7", "S1b")
    gs3.completed_beats.add("T3B.12")
    if GS.chapter_entry_state("7", gs3) != "S1b":
        errors.append("detour save ch. 7 did not enter in S1b")
    if GS.chapter_entry_state("7", GS.GameState("7", "S1")) != "S1":
        errors.append("no-detour save ch. 7 did not enter in S1")
    gs4 = GS.GameState("15", "S4")
    gs4.completed_beats.add("T7B.7")
    if GS.chapter_entry_state("15", gs4) != "S4":
        errors.append("detour save ch. 15 did not enter in S4")
    return errors


if __name__ == "__main__":
    errs = validate_epilogue()
    print("epilogue beats: %d, triggers: %d, ending lenses: %d"
          % (len(EPILOGUE_BEATS), len(TRIGGERS), len(ENDING_LENSES)))
    if errs:
        print("FAILED (%d):" % len(errs))
        for e in errs:
            print("  - " + e)
        raise SystemExit(1)
    print("OK - all epilogue checks pass")
