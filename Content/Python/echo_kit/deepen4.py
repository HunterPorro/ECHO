"""Sprint 4 deepening registrations — anchors A2/A3/A4 + historic quests H1-H5.

Why this file exists instead of editing the shared systems directly:
the parent agent is reconciling sibling tranches in the same working
tree, so this sprint does NOT edit dialogue.py, puzzles.py, patrols.py,
lighting.py or time_travel.py. The beat / trigger / dialogue tables
themselves live where they belong — `anchors_beats.py` (9 new beats,
33 total) and `historic_beats.py` (10 new beats, 50 total) — but the
registrations those tables need in the shared systems live here, and
`register()` merges them into the shared module globals:

    dialogue.CHOICE_EFFECTS   the 20 real choice effects (A2B.7c take/
                              leave; H1B.7b give/keep; H3B.7b copy/leave;
                              H5B.7b rub/leave; deepening 2: A2B.7d tell/
                              lie, A3B.6d warn/stay silent, A4B.7d tell/
                              say nothing; deepening 3: A2B.7f tell/lie,
                              A3B.6f warn/stay silent, A4B.7f tell/say
                              nothing)
    puzzles.PUZZLES / LINK_DATASETS
                              the 1 new deduction puzzle (A2B.7b, the
                              closing routine)
    patrols.PATROLS           the 6 new patrols (regular, medic,
                              landlady, courtier, search, guard)
    lighting.BEAT_LIGHTS      the 19 new beat-light entries (9 anchor,
                              10 historic)
    time_travel.MICRO_RIPPLES the 8 new micro-ripples (2 anchor, 6
                              historic — all facts in the present, never
                              a macro state move)

The directors call `register()` at import time (anchors_runtime.py,
historic_runtime.py), so by the time a beat opens a ChoiceSession or a
PuzzleSession the registration is in place. The merge is idempotent
(dict.update with the same keys), so re-importing is safe. Once the
sibling tranches land and the shared files are stable, these entries
should be moved into dialogue.py / puzzles.py / patrols.py /
lighting.py / time_travel.py proper and this module deleted — the
validator (`deepen4_validate.py`) checks that every entry here has a
matching beat / dialogue / light / ripple, so the move can be verified
mechanically.

The collectibles for this sprint (6 Echoes, 3 anchor field notes, 6
conversations) live in collectibles.py as separate lists, like
HISTORIC_ECHOES / HISTORIC_NOTES — not here — because that module owns
the layer and its accessors (find_deepen4_echo / read_anchor_note /
conversations_for). The base counts (12 Echoes / 8 journals / 10
Ledger pages) do not move.

Nothing in this file is a decision for Hunter: no fixed outcome
changes, no new targets, no new fixed points, T1_LOOK untouched,
design-doc Q1-Q10 open. Anchors stay observation-only: the new anchor
beats add observation, flickers and two micro-ripple flags — no macro
ripple, no chapter move, no timeline move (the validator enforces it:
every anchor shift is still a return).
"""
# ---------------------------------------------------------------------------
# Choice effects — one per new dialogue pick. Each flag is read by a
# later beat's `reads_flags` (anchors_beats: A2B.8 reads the A2B.7c
# pick); the validator checks the producer comes before the reader.
# ---------------------------------------------------------------------------
CHOICE_EFFECTS = {
    # A2B.7c The Spare Key: take it, and the 2010 key is in Josh's bag
    # in the present (a micro-ripple flag); leave it, and it stays
    # under the mat in 2010.
    ("A2B.7c", "take"): {
        "flag": "spare_key_2010",
        "followup": "The key is in your pocket. In the present, it is still there.",
    },
    ("A2B.7c", "leave"): {
        "flag": "left_spare_key",
        "followup": "The key stays under the mat, in 2010. Some things stay where he left them.",
    },
    # H1B.7b The Inkstone: give it, and Cai Lun signs with it (the
    # inkstone ends up in the Lakemont library); keep it, and history
    # never touches it.
    ("H1B.7b", "give"): {
        "flag": "inkstone_library",
        "followup": "He signs with your inkstone. In the present, it sits in the Lakemont library.",
    },
    ("H1B.7b", "keep"): {
        "flag": "kept_inkstone",
        "followup": "He signs with his own brush. The inkstone stays yours — and stays out of history.",
    },
    # H3B.7b The Letter: copy it, and the archive holds two letters
    # from Ryoma; leave it, and the one letter stays his.
    ("H3B.7b", "copy"): {
        "flag": "ryoma_letter_copy",
        "followup": "The copy is in your pocket. In the present, the archive has two letters from Ryoma.",
    },
    ("H3B.7b", "leave"): {
        "flag": "left_ryoma_letter",
        "followup": "The letter stays on the table. Some futures you carry, and some you leave where they were written.",
    },
    # H5B.7b The Rubbing: take a rubbing, and the library holds the
    # circles drawn twice; leave them, and they stay in the sand.
    ("H5B.7b", "rub"): {
        "flag": "circle_rubbing_library",
        "followup": "The rubbing is in your pocket. In the present, the library has Archimedes' circles, drawn twice.",
    },
    ("H5B.7b", "leave"): {
        "flag": "left_circles",
        "followup": "The circles stay in the sand. The tide of history will take them — but not today, and not by you.",
    },
    # Anchors deepening 2 (Nov 21): one real choice per anchor, before
    # the return — the flag is read by the anchor's Sight close (.e).
    # Verbatim matches dialogue.py (register() collides otherwise).
    ("A2B.7d", "tell_him"): {
        "flag": "a2b_told_neighbour",
        "followup": "He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop.",
    },
    ("A2B.7d", "lie_to_him"): {
        "flag": "a2b_lied_neighbour",
        "followup": "He believes the shop is fine. The present remembers the lie, not the shop.",
    },
    ("A3B.6d", "warn_her"): {
        "flag": "a3b_warned_neighbour",
        "followup": "She is already inside. The night does not change — the fixed point holds, and the warning is only words.",
    },
    ("A3B.6d", "stay_silent"): {
        "flag": "a3b_silent_neighbour",
        "followup": "Silence. The night goes on exactly as it always did — it never could have gone another way.",
    },
    ("A4B.7d", "tell_him"): {
        "flag": "a4b_told_boy",
        "followup": "He knows his father's name is on the page. In the present, the boy has a name for his father.",
    },
    ("A4B.7d", "say_nothing"): {
        "flag": "a4b_silent_boy",
        "followup": "Silence. In the present, the name stays on the page — and the boy keeps the father he remembers.",
    },
    # Anchors deepening 3 (Nov 21): one real choice per anchor, before
    # the return — the flag is read by the anchor's Sight close (.g).
    # Verbatim matches dialogue.py (register() collides otherwise).
    ("A2B.7f", "tell_him"): {
        "flag": "a2c_told_regular",
        "followup": "He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop.",
    },
    ("A2B.7f", "lie_to_him"): {
        "flag": "a2c_lied_regular",
        "followup": "He believes the shop is fine. The present remembers the lie, and the bread, and the regular who kept coming back.",
    },
    ("A3B.6f", "warn_her"): {
        "flag": "a3c_warned_again",
        "followup": "She is already inside, and the light stays on. The night does not change — the fixed point holds, and the warning is only words, twice over.",
    },
    ("A3B.6f", "stay_silent"): {
        "flag": "a3c_silent_again",
        "followup": "Silence. The night goes on exactly as it always did — it never could have gone another way, and now it never will.",
    },
    ("A4B.7f", "tell_her"): {
        "flag": "a4c_told_landlady",
        "followup": "She knows the names are what the squad wanted. In the present, the landlady sweeps a hallway that remembers.",
    },
    ("A4B.7f", "say_nothing"): {
        "flag": "a4c_silent_landlady",
        "followup": "Silence. In the present, the name stays on the page, and the boy keeps the father he remembers.",
    },
    ("A2B.7h", "tell_him"): {
        "flag": "a2d_told_shutter",
        "followup": "The shutter has never gone back up.",
    },
    ("A2B.7h", "lie_to_him"): {
        "flag": "a2d_lied_shutter",
        "followup": "The shutter has been half-down since the night it happened.",
    },
    ("A3B.6h", "warn_her"): {
        "flag": "a3d_warned_third",
        "followup": "She thanks you, and the night does not change. The warning never sticks.",
    },
    ("A3B.6h", "stay_silent"): {
        "flag": "a3d_silent_third",
        "followup": "The porch light stays on.",
    },
    ("A4B.7h", "tell_him"): {
        "flag": "a4d_told_home",
        "followup": "The page keeps his father safe, and the boy keeps the father he remembers.",
    },
    ("A4B.7h", "say_nothing"): {
        "flag": "a4d_silent_home",
        "followup": "The boy keeps waiting at the door.",
    },
    # Trials / anchors deepening 5 (Nov 22): the six anchor flags,
    # mirroring dialogue.py — register() merges them idempotently.
    ("A2B.7j", "tell_him"): {
        "flag": "a2e_told_loaf",
        "followup": "The bread is the last loaf, and the regular remembers it.",
    },
    ("A2B.7j", "lie_to_him"): {
        "flag": "a2e_lied_loaf",
        "followup": "The bread has smelled warm since the morning it happened.",
    },
    ("A3B.6j", "warn_her"): {
        "flag": "a3e_warned_fourth",
        "followup": "She thanks you, and the night does not change. The warning never sticks.",
    },
    ("A3B.6j", "stay_silent"): {
        "flag": "a3e_silent_fourth",
        "followup": "The porch light stays on.",
    },
    ("A4B.7j", "tell_him"): {
        "flag": "a4e_told_page",
        "followup": "The page will bring his father home, and the boy keeps the father he remembers.",
    },
    ("A4B.7j", "say_nothing"): {
        "flag": "a4e_silent_page",
        "followup": "The boy keeps waiting at the door.",
    },
    # Trials / anchors deepening 6 (Nov 22): the six anchor flags,
    # mirroring dialogue.py — register() merges them idempotently.
    ("A2B.7l", "tell_him"): {
        "flag": "a2f_told_boy",
        "followup": "The boy believes the shop will still be here tomorrow, and the counter keeps the question.",
    },
    ("A2B.7l", "say_nothing"): {
        "flag": "a2f_silent_boy",
        "followup": "The question stays on the counter, and the boy goes back to stacking shelves.",
    },
    ("A3B.6l", "warn_her"): {
        "flag": "a3f_warned_fifth",
        "followup": "She locks the door a fifth time, and the warning does not stick, and the night does not change.",
    },
    ("A3B.6l", "stay_silent"): {
        "flag": "a3f_silent_fifth",
        "followup": "The porch light stays on, and the night does not change.",
    },
    ("A4B.7l", "tell_her"): {
        "flag": "a4f_told_safe",
        "followup": "The name keeps him safe, and the landlady keeps sweeping.",
    },
    ("A4B.7l", "say_nothing"): {
        "flag": "a4f_silent_safe",
        "followup": "The question stays in the hallway, and the page stays in your bag.",
    },
}


# ---------------------------------------------------------------------------
# Deduction puzzles — the dataset for the one new puzzle. Shape matches
# puzzles.py exactly: link items are {id: (label, correct option id)}.
# ---------------------------------------------------------------------------
# A2B.7b The Closing Routine: link 3 things Dad does at closing to what
# they prove. The robbers knew his routine — that is the point.
CLOSING_ITEMS = {
    "close_shutter": ("Thing 1 — he pulls the shutter halfway down, every night at six", "knew_hours"),
    "count_till": ("Thing 2 — he counts the till twice, out loud, at the counter", "knew_money"),
    "mat_key": ("Thing 3 — he leaves the spare key under the mat, every night", "knew_key"),
}
CLOSING_PROOFS = {
    "knew_hours": "Proof — the robbers knew his hours",
    "knew_money": "Proof — the robbers knew when the money was out",
    "knew_key": "Proof — the robbers knew where the key was",
    "coincidence": "Proof — a coincidence (a decoy: nothing here was coincidence)",
}

PUZZLES = {
    "A2B.7b": {"type": "link", "beat": "A2B.7b",
               "prompt": "Link each thing he does at closing to what it proves (3 links, any order)."},
}
LINK_DATASETS = {"A2B.7b": (CLOSING_ITEMS, CLOSING_PROOFS)}
PICK_DATASETS = {}

# ---------------------------------------------------------------------------
# Patrols — one per new beat that needs a walker. Waypoints reuse trigger
# centres, so patrols and beats cannot drift. (Historic H1 reuses the
# existing CourtOfficial mannequin; H2/H3/H4/H5 get one new mannequin
# each in historic_levels.NPCS, A2/A3/A4 one each in anchors_levels.NPCS.)
# ---------------------------------------------------------------------------
PATROLS = {
    # A2B.7a: a regular, browsing the shelves while the shop is alive.
    "anchors_regular": {"mode": "loop", "speed": 60.0, "pause": 3.0,
                        "waypoints": [(-600, 400, 120), (-800, 0, 120), (-1000, 300, 120)]},
    # A3B.6c: the medic, from the ambulance to the door.
    "anchors_medic": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                      "waypoints": [(-1200, -1200, 120), (500, 0, 120)]},
    # A4B.7b: the landlady, pacing the hallway with her broom.
    "anchors_landlady": {"mode": "pingpong", "speed": 70.0, "pause": 2.0,
                         "waypoints": [(0, 400, 120), (0, -400, 120)]},
    # H1B.7a: a court official, watching the presentation from the side.
    "historic_h1_courtier": {"mode": "loop", "speed": 60.0, "pause": 3.0,
                             "waypoints": [(1200, -200, 120), (800, 0, 120), (1000, 300, 120)]},
    # H3B.7a: the Squad's men, searching the street in the snow.
    "historic_h3_search": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                           "waypoints": [(-200, 0, 120), (800, 0, 120)]},
    # H5B.7a: a Roman guard, walking the street after the failure.
    "historic_h5_guard": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                          "waypoints": [(800, -300, 120), (-200, 0, 120)]},
}

# ---------------------------------------------------------------------------
# Beat lighting — anchor beats use anchors_levels.LIGHTS labels, historic
# beats use historic_levels.LIGHTS labels. All multipliers in (0, 2.5].
# ---------------------------------------------------------------------------
BEAT_LIGHTS = {
    # A2: the afternoon goes gold (7a), the shelf lamp is the brightest
    # thing for the puzzle (7b), the bodega dims for the key (7c).
    "A2B.7a": {"BodegaLamp": 1.1, "ShelfLamp": 1.2},
    "A2B.7b": {"ShelfLamp": 1.5, "BodegaLamp": 0.8},
    "A2B.7c": {"BodegaLamp": 0.7, "ShelfLamp": 1.0},
    # A3: the garden lamp for Rivers leaving (6a), the moon for the
    # flickers (6b), the house lamp up for the ambulance (6c).
    "A3B.6a": {"GardenLamp": 1.4, "StreetMoon": 1.0},
    "A3B.6b": {"StreetMoon": 1.3, "HouseLamp": 0.5},
    "A3B.6c": {"HouseLamp": 1.5, "StreetMoon": 0.8},
    # A4: the street lamp for the street coming back (7a), the hall lamp
    # for the landlady (7b), the desk lamp for the glowing name (7c).
    "A4B.7a": {"StreetLamp1900": 1.3, "ApartmentLamp": 0.8},
    "A4B.7b": {"HallLamp": 1.4},
    "A4B.7c": {"ApartmentLamp": 1.7},
    # H1: the workshop lamp for the sample (7a) and the signing (7b).
    "H1B.7a": {"WorkshopLamp": 1.3},
    "H1B.7b": {"WorkshopLamp": 1.1, "CourtyardSun": 0.9},
    # H2: the piazza sun after (7a), the candles for the bells (7b).
    "H2B.7a": {"PiazzaSun": 1.2},
    "H2B.7b": {"DuomoCandle": 1.6},
    # H3: the moon for the snow search (7a), the lantern for the letter (7b).
    "H3B.7a": {"AlleyMoon": 1.2, "InnLantern": 0.8},
    "H3B.7b": {"InnLantern": 1.4},
    # H4: the sun and the torch for the workers (7a), the ramp lamp for
    # the chisel (7b).
    "H4B.7a": {"SiteSun": 1.1, "CampTorch": 1.2},
    "H4B.7b": {"RampLamp": 1.5},
    # H5: the street lamp for the city after (7a), the sun for the
    # rubbing (7b).
    "H5B.7a": {"CourtyardSun": 1.0, "StreetLamp212": 1.2},
    "H5B.7b": {"CourtyardSun": 1.3},
}

# ---------------------------------------------------------------------------
# Micro-ripples — small acts that change a FACT in the present, never a
# macro state move. (anchor, act) -> (flag, present-state effect).
# Two anchor ripples (the spare key, the glowing name) and six historic
# ones, one per new save-tied beat. No figure is a fixed point; no
# entry here touches FIXED_POINTS.
# ---------------------------------------------------------------------------
MICRO_RIPPLES = {
    ("A2", "take_spare_key"): ("spare_key_2010",
                               "A spare bodega key from 2010 is in your bag in the present."),
    ("A4", "read_name"): ("ledger_father_name",
                          "The copied ledger page now names the neighbour boy's father."),
    ("H1", "give_inkstone"): ("inkstone_library",
                              "In the present, Cai Lun's inkstone is in the Lakemont library."),
    ("H1", "take_sample"): ("paper_sample_library",
                            "In the present, a sample sheet from the presentation is in the Lakemont library."),
    ("H2", "ring_bells"): ("duomo_bells",
                           "In the present, the Lakemont museum rings a Duomo bell every Easter."),
    ("H3", "copy_letter"): ("ryoma_letter_copy",
                            "In the present, the Lakemont archive holds two letters from Ryoma, not one."),
    ("H4", "keep_chisel"): ("imhotep_chisel",
                            "In the present, a copper chisel from Saqqara is in the Lakemont museum."),
    ("H5", "take_rubbing"): ("circle_rubbing_library",
                             "In the present, Archimedes' circle diagram is in the Lakemont library — drawn twice."),
}


def register():
    """Merge this sprint's registrations into the shared systems.

    Idempotent: dict.update with the same keys. The directors call this
    at import time; the validator calls it before checking. Raises
    ValueError if a key here already exists in the shared system with a
    different value (a real collision with the sibling tranche, not a
    re-register).
    """
    from . import dialogue as DLG
    from . import lighting as LT
    from . import patrols as PT
    from . import puzzles as PZ
    from . import time_travel as TT
    for key, val in CHOICE_EFFECTS.items():
        if key in DLG.CHOICE_EFFECTS and DLG.CHOICE_EFFECTS[key] != val:
            raise ValueError("deepen4 CHOICE_EFFECTS %s collides with dialogue.py" % (key,))
        DLG.CHOICE_EFFECTS[key] = val
    for key, val in PUZZLES.items():
        if key in PZ.PUZZLES and PZ.PUZZLES[key] != val:
            raise ValueError("deepen4 PUZZLES %s collides with puzzles.py" % key)
        PZ.PUZZLES[key] = val
    for key, val in LINK_DATASETS.items():
        if key in PZ.LINK_DATASETS and PZ.LINK_DATASETS[key] != val:
            raise ValueError("deepen4 LINK_DATASETS %s collides with puzzles.py" % key)
        PZ.LINK_DATASETS[key] = val
    for key, val in PICK_DATASETS.items():
        if key in PZ.PICK_DATASETS and PZ.PICK_DATASETS[key] != val:
            raise ValueError("deepen4 PICK_DATASETS %s collides with puzzles.py" % key)
        PZ.PICK_DATASETS[key] = val
    for key, val in PATROLS.items():
        if key in PT.PATROLS and PT.PATROLS[key] != val:
            raise ValueError("deepen4 PATROLS %s collides with patrols.py" % (key,))
        PT.PATROLS[key] = val
    for bid, mults in BEAT_LIGHTS.items():
        if bid in LT.BEAT_LIGHTS and LT.BEAT_LIGHTS[bid] != mults:
            raise ValueError("deepen4 BEAT_LIGHTS %s collides with lighting.py" % bid)
        LT.BEAT_LIGHTS[bid] = mults
    for key, val in MICRO_RIPPLES.items():
        if key in TT.MICRO_RIPPLES and TT.MICRO_RIPPLES[key] != val:
            raise ValueError("deepen4 MICRO_RIPPLES %s collides with time_travel.py" % (key,))
        TT.MICRO_RIPPLES[key] = val
    return {"choice_effects": len(CHOICE_EFFECTS), "puzzles": len(PUZZLES),
            "patrols": len(PATROLS), "beat_lights": len(BEAT_LIGHTS),
            "micro_ripples": len(MICRO_RIPPLES)}
