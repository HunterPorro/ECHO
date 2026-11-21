"""Sprint 1 deepening registrations — intro (ch. P, 1-5) + Trial 1 (ch. 6).

Why this file exists instead of editing the shared systems directly:
the historic-quests tranche running in parallel owns the working-tree
copies of `dialogue.py`, `puzzles.py` and `lighting.py` right now, so
this sprint does NOT edit them. The beat / trigger / dialogue tables
themselves live where they belong — `intro_beats.py` (11 new beats,
33 total) and `trial1_beats.py` (8 new beats, 20 total) — but the
registrations those tables need in the shared systems live here, and
`register()` merges them into the shared module globals:

    dialogue.CHOICE_EFFECTS   the 12 real choice effects (10 intro + B03a)
    puzzles.PUZZLES / LINK_DATASETS / PICK_DATASETS
                              the 3 new deduction puzzles (R03a, T02a, B08a)
    lighting.BEAT_LIGHTS      the 9 new intro beat-light entries

The directors call `register()` at import time (intro_runtime.py,
trial1_runtime.py), so by the time a beat opens a ChoiceSession or a
PuzzleSession the registration is in place. The merge is idempotent
(dict.update with the same keys), so re-importing is safe. Once the
sibling tranche lands and the shared files are stable, these entries
should be moved into dialogue.py / puzzles.py / lighting.py proper
and this module deleted — the validator (`deepen_validate.py`)
checks that every entry here has a matching beat / dialogue / light,
so the move can be verified mechanically.

Nothing in this file is a decision for Hunter: no fixed outcome
changes, no new targets, T1_LOOK untouched, design-doc Q1-Q10 open.
"""
# ---------------------------------------------------------------------------
# Choice effects — one per new dialogue pick. Each flag is read by a
# later beat's `reads_flags` (intro_beats / trial1_beats); the validator
# checks the producer comes before the reader.
# ---------------------------------------------------------------------------
CHOICE_EFFECTS = {
    # P02a The Board Table (gala): announce now, or hold for review.
    ("P02a", "announce"): {
        "flag": "board_announce_now",
        "followup": "Marlow: \"Tomorrow. The board will hold you to that.\"",
    },
    ("P02a", "hold"): {
        "flag": "board_hold_release",
        "followup": "Marlow: \"A review. The board will not forget you asked for one.\"",
    },
    # I01a The Driver's Warning (limo): pass Eddie's warning on, or dismiss it.
    ("I01a", "warn"): {
        "flag": "driver_warned",
        "followup": "Eddie will tell Rivers first thing. The grey sedan is on the board now.",
    },
    ("I01a", "dismiss"): {
        "flag": "driver_dismissed",
        "followup": "Eddie lets it go. The grey sedan stays off the board.",
    },
    # R01a The Call (home, 11 PM): tell Okafor everything, or just the basics.
    ("R01a", "open"): {
        "flag": "police_told",
        "followup": "Okafor sends a car. It will pass the killers' house tonight.",
    },
    ("R01a", "guarded"): {
        "flag": "police_held_back",
        "followup": "Okafor waits. No car tonight.",
    },
    # R02a The Mourners (funeral): promise justice, or promise to remember her.
    ("R02a", "vow"): {
        "flag": "promise_justice",
        "followup": "Celia: \"Then find them. But come back to us.\"",
    },
    ("R02a", "remember"): {
        "flag": "promise_remember",
        "followup": "Celia: \"She would want you to live. Remember that too.\"",
    },
    # S01a The Crew (lab): tell the crew the truth, or give them a cover story.
    ("S01a", "honest"): {
        "flag": "crew_told_truth",
        "followup": "Priya: \"Then we build it right. No shortcuts.\"",
    },
    ("S01a", "cover"): {
        "flag": "crew_told_cover",
        "followup": "Owen: \"...A propulsion test. Sure.\" The crew is not fooled, but they work.",
    },
    # B03a The Beat Cop (Trial 1, 2008): nod, or look away.
    ("B03a", "nod"): {
        "flag": "cop_nodded",
        "followup": "The officer nods back. He does not stop you.",
    },
    ("B03a", "look_away"): {
        "flag": "cop_wary",
        "followup": "His eyes stay on you a beat too long. The owner will notice.",
    },
}

# ---------------------------------------------------------------------------
# Deduction puzzles — the datasets for the three new puzzles. Shapes match
# puzzles.py exactly: link items are {id: (label, correct option id)},
# pick items are {id: (label, correct?)}.
# ---------------------------------------------------------------------------
# R03a The Tip Line: link 3 callers to what they saw. The news tip line
# (script pp. 5-6, tip-444-5214) rang all night; the three callers are
# invented witnesses, the pattern (cased, not random) is the point.
TIP_CALLS = {
    "tip_woman": ("Caller 1 — a woman: a grey sedan idling by the house at 10 PM", "sedan"),
    "tip_clerk": ("Caller 2 — a night clerk: two men bought gloves and a crowbar at 9 PM", "supplies"),
    "tip_neighbour": ("Caller 3 — a neighbour: the back gate was propped open that afternoon", "cased"),
}
TIP_PROOFS = {
    "sedan": "Proof — they watched the house before they entered it",
    "supplies": "Proof — they came prepared, not on impulse",
    "cased": "Proof — the house was cased that afternoon",
    "coincidence": "Proof — a coincidence (a decoy: nothing here was coincidence)",
}

# T02a The Drawer: pick the item that proves the tear worked. Only the
# torn photo edge changed when Rivers tore the killer's photo (T01).
DRAWER_ITEMS = {
    "torn_edge": ("The torn photo edge — it glows, faintly, along the tear. Correct.", True),
    "newspaper": ("Yesterday's Ledger — the headline hasn't changed. Wrong drawer.", False),
    "glass": ("A shard of unbroken glass — nothing about it is different. Wrong.", False),
}

# B08a The Photograph: link 3 things Cortaz kept to what they prove.
# (Trial 1, the living room search — the objects are invented for the
# beat; the pattern they prove, that the 2010 robbery was planned, is
# the same pattern R03a finds in the present.)
PHOTO_ITEMS = {
    "photo_cortaz": ("Object 1 — a photo: Cortaz with the bodega owner, 2006", "knew_victim"),
    "photo_keys": ("Object 2 — a key ring: the bodega's back-door key", "planned"),
    "photo_cash": ("Object 3 — a roll of cash, banded, from the bodega till", "motive"),
}
PHOTO_PROOFS = {
    "knew_victim": "Proof — Cortaz knew the man he would kill",
    "planned": "Proof — he had the key before the night",
    "motive": "Proof — the till money was the point",
    "stranger": "Proof — a stranger's things (a decoy: nothing here is a stranger's)",
}

PUZZLES = {
    "R03a": {"type": "link", "beat": "R03a",
             "prompt": "Link each tip-line caller to what they saw (3 links, any order)."},
    "T02a": {"type": "pick", "beat": "T02a",
             "prompt": "Pick the thing that proves the tear worked. One item is the proof."},
    "B08a": {"type": "link", "beat": "B08a",
             "prompt": "Link each thing Cortaz kept to what it proves (3 links, any order)."},
}
LINK_DATASETS = {"R03a": (TIP_CALLS, TIP_PROOFS),
                 "B08a": (PHOTO_ITEMS, PHOTO_PROOFS)}
PICK_DATASETS = {"T02a": DRAWER_ITEMS}

# ---------------------------------------------------------------------------
# Beat lighting — intro beats only. Trial 1 has no beat-light hook: its
# lights are actor-based (trial1.py LIGHTS) and sequence-driven, so its
# new beats carry their cue in `light_guide` instead. Gala beats
# (P01a/P02a) are skipped too: gala.py owns the gala lights, and
# intro_levels.LIGHTS has no gala entry for validate_lighting to check
# the label against. Labels here must exist in intro_levels.LIGHTS.
# ---------------------------------------------------------------------------
BEAT_LIGHTS = {
    "I01a": {"HallLamp": 1.2},
    "I02a": {"HallLamp": 0.6, "LivingWindow": 0.8},
    "R01a": {"HallLamp": 1.3},
    "R02a": {"ChapelGlow": 1.2, "Overcast": 1.0},
    "R03a": {"GarageWorkLamp": 1.7, "HallLamp": 0.3},
    "A02a": {"TVGlow": 1.2, "StreetLamp": 0.7},
    "T02a": {"GarageWorkLamp": 1.8, "HallLamp": 0.3},
    "T03a": {"HarvardLamp": 1.5},
    "S01a": {"ControlRoom": 1.3, "PortalCore": 1.0},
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
    from . import puzzles as PZ
    for key, val in CHOICE_EFFECTS.items():
        if key in DLG.CHOICE_EFFECTS and DLG.CHOICE_EFFECTS[key] != val:
            raise ValueError("deepen CHOICE_EFFECTS %s collides with dialogue.py" % (key,))
        DLG.CHOICE_EFFECTS[key] = val
    for key, val in PUZZLES.items():
        if key in PZ.PUZZLES and PZ.PUZZLES[key] != val:
            raise ValueError("deepen PUZZLES %s collides with puzzles.py" % key)
        PZ.PUZZLES[key] = val
    for key, val in LINK_DATASETS.items():
        if key in PZ.LINK_DATASETS and PZ.LINK_DATASETS[key] != val:
            raise ValueError("deepen LINK_DATASETS %s collides with puzzles.py" % key)
        PZ.LINK_DATASETS[key] = val
    for key, val in PICK_DATASETS.items():
        if key in PZ.PICK_DATASETS and PZ.PICK_DATASETS[key] != val:
            raise ValueError("deepen PICK_DATASETS %s collides with puzzles.py" % key)
        PZ.PICK_DATASETS[key] = val
    for bid, mults in BEAT_LIGHTS.items():
        if bid in LT.BEAT_LIGHTS and LT.BEAT_LIGHTS[bid] != mults:
            raise ValueError("deepen BEAT_LIGHTS %s collides with lighting.py" % bid)
        LT.BEAT_LIGHTS[bid] = mults
    return {"choice_effects": len(CHOICE_EFFECTS), "puzzles": len(PUZZLES),
            "beat_lights": len(BEAT_LIGHTS)}
