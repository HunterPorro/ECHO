"""Sprint 3 deepening registrations — Trials 2-7 (ch. 6b, 6c, T4-T7) +
the Josh arc (ch. 7-19 + E).

Why this file exists instead of editing the shared systems directly:
dialogue.py, puzzles.py, patrols.py and lighting.py are owned by the
parallel Sprint 1 / historic-quests work right now, so this sprint does
NOT edit them. The beat / trigger / dialogue tables themselves live
where they belong — `trials_beats.py` (20 new beats, 72 total) and
`josh_beats.py` (17 new beats, 92 total) plus the new `spider_scaffold`
route in `traversal.py` — but the registrations those tables need in
the shared systems live here, and `register()` merges them into the
shared module globals:

    dialogue.CHOICE_EFFECTS   the 8 real choice effects (T2B.3a, T3B.2a,
                              J09.1a, J12.1a — two picks each)
    puzzles.PUZZLES / LINK_DATASETS / PICK_DATASETS
                              the 3 new deduction puzzles (T2B.5a pick,
                              T3B.4a link, J11.1a link)
    patrols.PATROLS           the 7 new patrols for the new stealth /
                              dialogue beats
    lighting.BEAT_LIGHTS      the 37 new beat-light entries (every new
                              beat except JE.1a — the gala owns its own
                              lights, same as the Sprint 1 gala beats)

The directors call `register()` at import time (trials_runtime.py,
josh_runtime.py), so by the time a beat opens a ChoiceSession or a
PuzzleSession the registration is in place. The merge is idempotent
(dict.update with the same keys), so re-importing is safe. Once the
sibling tranches land and the shared files are stable, these entries
should be moved into dialogue.py / puzzles.py / patrols.py /
lighting.py proper and this module deleted — the validator
(`deepen3_validate.py`) checks that every entry here has a matching
beat / dialogue / puzzle / patrol / light, so the move can be verified
mechanically.

Nothing in this file is a decision for Hunter: no fixed outcome
changes (J15.3a has NO choice effect on purpose — Ava's death stays a
fixed point, J15.4; J19.2 is untouched), no new targets (all new
figures are fictional Lakemont residents), T1_LOOK untouched,
design-doc Q1-Q10 open.
"""
# ---------------------------------------------------------------------------
# Choice effects — one per real dialogue pick. Each flag is read by a
# later beat's `reads_flags` (trials_beats / josh_beats); the validator
# checks the producer comes before the reader.
# ---------------------------------------------------------------------------
CHOICE_EFFECTS = {
    # T2B.3a The Tenant on the Roof (Trial 2): ask about the man, or
    # warn her to leave. Read by T2B.12a (the boy on the corner).
    ("T2B.3a", "ask_about_him"): {
        "flag": "tenant_named_landlord",
        "followup": "The tenant names the landlord's man. In S1a, someone on that block remembers a stranger who asked.",
    },
    ("T2B.3a", "warn_her"): {
        "flag": "tenant_warned",
        "followup": "The tenant runs for the stairs. In S1a, she is the one who warns the others.",
    },
    # T3B.2a The Waiter (Trial 3): pump him for the councilman's night,
    # or deflect. Read by T3B.5a (the service corridor).
    ("T3B.2a", "pump_him"): {
        "flag": "waiter_schedule",
        "followup": "The waiter gives you the schedule: the service corridor, eleven sharp.",
    },
    ("T3B.2a", "deflect"): {
        "flag": "waiter_deflected",
        "followup": "The waiter moves on. You will have to watch the corridor yourself.",
    },
    # J09.1a Charlie's Joke Falls Flat (ch. 9): side with Dylan, or back
    # Charlie's joke. Read by J11.2a (the rehearsal, again).
    ("J09.1a", "side_dylan"): {
        "flag": "sided_dylan_ch9",
        "followup": "Dylan remembers you stood with him. Charlie remembers it too.",
    },
    ("J09.1a", "back_charlie"): {
        "flag": "backed_charlie_ch9",
        "followup": "Charlie remembers you laughed. Dylan remembers it too.",
    },
    # J12.1a Dylan's Whisper (ch. 12): ask him to tell you now, or tell
    # him to save it for after. Read by J18.2a (Dylan tells it, Miami).
    ("J12.1a", "ask_more"): {
        "flag": "dylan_opened_up",
        "followup": "Dylan almost told you. In Miami, he will finish the sentence.",
    },
    ("J12.1a", "save_it"): {
        "flag": "dylan_saved_it",
        "followup": "Dylan holds onto the word 'after'. In Miami, after arrives.",
    },
}

# ---------------------------------------------------------------------------
# Deduction puzzles — the datasets for the three new puzzles. Shapes match
# puzzles.py exactly: link items are {id: (label, correct option id)},
# pick items are {id: (label, correct?)}.
# ---------------------------------------------------------------------------
# T2B.5a The Matchbook: pick the matchbook from the landlord's bar.
# Only the Golden Lantern one proves who paid the arsonist; the others
# are real-looking period decoys from the same coat.
MATCHBOOKS = {
    "golden_lantern": ("The Golden Lantern matchbook — the landlord's bar, on the river. Correct.", True),
    "diner": ("A diner matchbook — the all-night place on Delancey. Wrong bar.", False),
    "hotel": ("A hotel matchbook — the lobby, two blocks over. Wrong bar.", False),
}

# T3B.4a The Ledger's Second Page: link 3 ledger entries to what they
# prove. The donor, the amount and the date — three entries, one man.
LEDGER_ENTRIES = {
    "entry_donor": ("Entry 1 — a donor: the same name, on every page", "kickback"),
    "entry_amount": ("Entry 2 — an amount: exactly what Rivers asked for, and never got", "blocked"),
    "entry_date": ("Entry 3 — a date: the night before the funding vote", "the_vote"),
}
LEDGER_PROOFS = {
    "kickback": "Proof — the donor paid for the vote, and the vote was bought",
    "blocked": "Proof — Rivers' funding was blocked for a price, not a reason",
    "the_vote": "Proof — the money moved the night before the vote",
    "coincidence": "Proof — a coincidence (a decoy: nothing here was coincidence)",
}

# J11.1a The Second Map: link 3 sewer landmarks to their exits. The
# plan needs a way out, not just a way in.
SEWER_LANDMARKS = {
    "mark_junction": ("Landmark 1 — the junction, where the tunnels meet", "campus_grate"),
    "mark_flooded": ("Landmark 2 — the flooded stretch, where the water rises", "manhole"),
    "mark_planning": ("Landmark 3 — the planning room, where the map is", "the_street"),
}
SEWER_EXITS = {
    "campus_grate": "Exit — the grate under the campus door",
    "manhole": "Exit — the manhole, back to the street",
    "the_street": "Exit — the street, through the planning room",
    "the_river": "Exit — the river (a decoy: the river is not an exit, it is a dead end)",
}

PUZZLES = {
    "T2B.5a": {"type": "pick", "beat": "T2B.5a",
               "prompt": "Pick the matchbook from the landlord's bar. One matchbook is the proof."},
    "T3B.4a": {"type": "link", "beat": "T3B.4a",
               "prompt": "Link each ledger entry to what it proves (3 links, any order)."},
    "J11.1a": {"type": "link", "beat": "J11.1a",
               "prompt": "Link each sewer landmark to its exit (3 links, any order)."},
}
LINK_DATASETS = {"T3B.4a": (LEDGER_ENTRIES, LEDGER_PROOFS),
                 "J11.1a": (SEWER_LANDMARKS, SEWER_EXITS)}
PICK_DATASETS = {"T2B.5a": MATCHBOOKS}

# ---------------------------------------------------------------------------
# Patrols — one route each for the new stealth / dialogue beats. Shapes
# match patrols.py exactly: waypoints reuse the new beats' trigger
# centres so patrols and beats can never drift apart.
# ---------------------------------------------------------------------------
PATROLS = {
    # Trial 2: the arsonist's route through the tenement hall (T2B.6a).
    # First waypoint is the T2B.6a trigger centre, so the patrol and
    # the beat can never drift apart.
    "t2_arsonist": {"mode": "pingpong", "speed": 90.0, "pause": 2.0,
                    "waypoints": [(-1500, 0, 120), (-1500, 500, 120)]},
    # Trial 3: the corridor guard outside the service corridor (T3B.5a).
    "t3_corridor_guard": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                          "waypoints": [(1000, 0, 120), (1000, 500, 120)]},
    # Trial 4: the night watchman on his round (T4B.2a).
    "t4_watchman": {"mode": "pingpong", "speed": 80.0, "pause": 3.0,
                    "waypoints": [(1500, 500, 120), (1500, -500, 120)]},
    # Trial 5: the chambers clerk, between the archive and the chambers (T5B.3a).
    "t5_chambers_clerk": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                          "waypoints": [(1000, -1000, 120), (1250, -1000, 120),
                                        (1000, -750, 120)]},
    # Trial 7: the mayor's aide, between City Hall and the plaza (T7B.4a).
    "t7_aide": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                "waypoints": [(0, 500, 120), (250, 500, 120), (0, 750, 120)]},
    # Josh ch. 9b: the Death Squad foot patrol working the market (J9B.1a).
    "j9b_market_patrol": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                          "waypoints": [(-1000, 1000, 120), (-1000, 1200, 120)]},
    # Josh ch. 16: a guard under the spider hall, below the scaffold (J16.1a).
    "j16_spider_guard": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                         "waypoints": [(500, -200, 120), (0, -500, 120),
                                       (500, 500, 120)]},
}

# ---------------------------------------------------------------------------
# Beat lighting — every new beat except JE.1a (the gala owns its own
# lights, same as the Sprint 1 gala beats). Labels must exist in the
# map's LIGHTS (trials_levels.py / josh_levels.py).
# ---------------------------------------------------------------------------
BEAT_LIGHTS = {
    # Trial 2: the rooftop moon on the tenant (T2B.3a), the tenement lamp
    # on the matchbook (T2B.5a), the fire in the hall (T2B.6a), the moon
    # on the plea (T2B.10a), the saved block lamp on the boy (T2B.12a).
    "T2B.3a": {"RooftopMoon": 1.2, "TenementLamp": 0.8},
    "T2B.5a": {"TenementLamp": 1.5, "FireGlow": 0.6},
    "T2B.6a": {"FireGlow": 1.6, "TenementLamp": 0.4},
    "T2B.10a": {"RooftopMoon": 1.0, "FireGlow": 0.8},
    "T2B.12a": {"SavedBlockLamp": 1.5, "FireGlow": 0.2},
    # Trial 3: the chandelier on the waiter (T3B.2a), the street lamp on
    # the ledger (T3B.4a), the corridor dark for the wait (T3B.5a), the
    # street lamp on the silence (T3B.7a), the garage lamp on the
    # attendant (T3B.9a).
    "T3B.2a": {"HallChandelier": 1.3, "PlazaGlow": 0.7},
    "T3B.4a": {"HallChandelier": 0.5, "StreetLamp1990s": 1.3},
    "T3B.5a": {"HallChandelier": 0.4, "GarageLamp": 1.2},
    "T3B.7a": {"StreetLamp1990s": 1.4, "HallChandelier": 0.5},
    "T3B.9a": {"GarageLamp": 1.5, "PlazaGlow": 0.6},
    # Trial 4: the office lamp on the watchman (T4B.2a), the site floods
    # on the fault line (T4B.3a), the track moon on the report (T4B.6a).
    "T4B.2a": {"OfficeLamp": 1.4, "SiteFlood": 0.7},
    "T4B.3a": {"SiteFlood": 1.5, "TrackMoon": 0.8},
    "T4B.6a": {"TrackMoon": 1.4, "SiteFlood": 0.4},
    # Trial 5: the archive lamp on the judge (T5B.2a), the chambers lamp
    # on the second copy (T5B.3a), the courthouse lamp on the decree (T5B.6a).
    "T5B.2a": {"ArchiveLamp": 1.4, "CourthouseLamp": 0.7},
    "T5B.3a": {"ChambersLamp": 1.5, "ArchiveLamp": 0.6},
    "T5B.6a": {"CourthouseLamp": 1.6, "ChambersLamp": 0.5},
    # Trial 6: the post office lamp on the postman (T6B.2a), the street
    # lamp on the van's cargo (T6B.4a), the house lamp on the porch light (T6B.6a).
    "T6B.2a": {"PostOfficeLamp": 1.5, "StreetLamp": 0.7},
    "T6B.4a": {"StreetLamp": 1.3, "PostOfficeLamp": 0.6},
    "T6B.6a": {"HouseLamp": 1.6, "StreetLamp": 0.6},
    # Trial 7: the plaza lamp on the protester (T7B.2a), the city hall
    # lamp dark on the aide's copy (T7B.4a), the plaza lamp on the boxed-in crowd (T7B.6a).
    "T7B.2a": {"PlazaLamp": 1.4, "CityHallLamp": 0.7},
    "T7B.4a": {"CityHallLamp": 0.5, "PlazaLamp": 1.2},
    "T7B.6a": {"CityHallLamp": 0.4, "PlazaLamp": 1.6},
    # Josh arc: the bodega neon on Dad's chair (J07.2a), the school
    # flicker on the joke (J09.1a) and Ava's headache (J09.3a), the
    # street moon on the market (J9B.1a), the convoy headlights on
    # Rivers' hand (J10.3a), the planning lamp on the second map (J11.1a)
    # and the rehearsal again (J11.2a), the bridge moon on Dylan's whisper
    # (J12.1a), the warehouse lamp on the last stand (J13.1a) and the
    # knife lowering (J13.3a), the yard flood on Ava's hands (J13B.1a),
    # the sewer lamp on the guide's story (J14.2a), the guard room lamp
    # on Ava's last call (J15.3a), the spider laser above the scaffold
    # (J16.1a), the lab glow on Rivers remembering Isabella (J17.1a),
    # the store neon on Dylan telling it (J18.2a), the library lamp on
    # Charlie's last joke (J19.3a).
    "J07.2a": {"BodegaNeon": 1.4, "SchoolFlicker": 0.8},
    "J09.1a": {"SchoolFlicker": 1.3},
    "J09.3a": {"SchoolFlicker": 1.6, "BodegaNeon": 0.5},
    "J9B.1a": {"StreetMoon": 1.2, "BodegaNeon": 0.8},
    "J10.3a": {"ConvoyHeadlights": 1.2, "HelicopterSpot": 1.0},
    "J11.1a": {"PlanningLamp": 1.5},
    "J11.2a": {"PlanningLamp": 1.3, "SewerLamp": 0.8},
    "J12.1a": {"BridgeMoon": 1.4},
    "J13.1a": {"WarehouseLamp": 1.5, "BridgeMoon": 0.6},
    "J13.3a": {"WarehouseLamp": 1.2},
    "J13B.1a": {"YardFlood": 1.5},
    "J14.2a": {"SewerLamp": 1.4, "ManholeLight": 0.8},
    "J15.3a": {"GuardRoomLamp": 1.5},
    "J16.1a": {"SpiderLaser": 1.5, "LabGlow": 0.6},
    "J17.1a": {"LabGlow": 1.6, "PortalCore": 1.0},
    "J18.2a": {"StoreNeon": 1.4, "MiamiSun": 1.1},
    "J19.3a": {"LibraryLamp": 1.3, "MiamiSun": 0.8},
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
    for key, val in CHOICE_EFFECTS.items():
        if key in DLG.CHOICE_EFFECTS and DLG.CHOICE_EFFECTS[key] != val:
            raise ValueError("deepen3 CHOICE_EFFECTS %s collides with dialogue.py" % (key,))
        DLG.CHOICE_EFFECTS[key] = val
    for key, val in PUZZLES.items():
        if key in PZ.PUZZLES and PZ.PUZZLES[key] != val:
            raise ValueError("deepen3 PUZZLES %s collides with puzzles.py" % key)
        PZ.PUZZLES[key] = val
    for key, val in LINK_DATASETS.items():
        if key in PZ.LINK_DATASETS and PZ.LINK_DATASETS[key] != val:
            raise ValueError("deepen3 LINK_DATASETS %s collides with puzzles.py" % key)
        PZ.LINK_DATASETS[key] = val
    for key, val in PICK_DATASETS.items():
        if key in PZ.PICK_DATASETS and PZ.PICK_DATASETS[key] != val:
            raise ValueError("deepen3 PICK_DATASETS %s collides with puzzles.py" % key)
        PZ.PICK_DATASETS[key] = val
    for key, val in PATROLS.items():
        if key in PT.PATROLS and PT.PATROLS[key] != val:
            raise ValueError("deepen3 PATROLS %s collides with patrols.py" % (key,))
        PT.PATROLS[key] = val
    for bid, mults in BEAT_LIGHTS.items():
        if bid in LT.BEAT_LIGHTS and LT.BEAT_LIGHTS[bid] != mults:
            raise ValueError("deepen3 BEAT_LIGHTS %s collides with lighting.py" % bid)
        LT.BEAT_LIGHTS[bid] = mults
    return {"choice_effects": len(CHOICE_EFFECTS), "puzzles": len(PUZZLES),
            "patrols": len(PATROLS), "beat_lights": len(BEAT_LIGHTS)}
