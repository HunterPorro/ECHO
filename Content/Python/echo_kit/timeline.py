"""World-state system: how Lakemont changes as Rivers edits time.

Pure data + a tiny state machine. No `unreal` import, so the design doc,
the offline tools and the intro/Trial 1 directors can all read it.
The runtime half (applying a state to a level) lives in intro_runtime /
trial1_runtime and in the level builders, which swap actor groups per state
exactly like the Ripple demo swaps State A / State B (riverside.py).

States (design doc ch. 5, 10 states). Each state lists what changes in the
world vs. the previous state, so a level builder can implement a state as a
diff, not a whole new map:
    - districts: which Lakemont districts are open / changed
    - tone: lighting / weather / crowd mood for the hub
    - ripples: small visible changes (the micro-ripples from ch. 5)
    - fixed_points: events that CANNOT change in this state (the rule that
      makes the story hold together - Isabella's death is a fixed point
      until the player earns the right to touch it, late game)

A state's `requires` is the story beat that must be finished before the
world may move to it. `erased_quests` are side quests that expire when the
state changes - the "Erased" log entry from the design doc.
"""
STATES = {
    "S0": {"name": "Origin", "era": "2026",
           "summary": "The world as it was. Gala night, before the murder.",
           "districts": ["Riverside", "Downtown", "Harbor"],
           "tone": "warm, gold, alive", "weather": "clear evening",
           "ripples": [], "fixed_points": ["Isabella lives (for now)"],
           "requires": None, "erased_quests": []},
    "S1": {"name": "Ripple", "era": "2026, after Trial 1",
           "summary": "Cortaz dies in 2008 instead of killing in 2010. The bodega lives.",
           "districts": ["Riverside (Bodega Alive)", "Downtown", "Harbor"],
           "tone": "same streets, one shop different", "weather": "clear evening",
           "ripples": ["Lucky Star Deli is open, owner alive, son behind the counter",
                       "the 2010 robbery never happened - no memorial on Delancey"],
           "fixed_points": ["Isabella still dies in 2026"],
           "requires": "Trial 1 complete", "erased_quests": []},
    "S1a": {"name": "Saved Block", "era": "2026",
            "summary": "One block saved. The neighbours notice something is off.",
            "districts": ["Riverside (Saved Block)"],
            "tone": "hopeful, uneasy", "weather": "clear evening",
            "ripples": ["a boy who would have died in 2010 is now a teenager on the corner"],
            "fixed_points": ["Isabella still dies in 2026"],
            "requires": "Trial 2 complete", "erased_quests": []},
    "S1b": {"name": "Rivers' City", "era": "2026",
            "summary": "Rivers starts editing for power, not grief. His name is on everything.",
            "districts": ["Riverside", "Downtown (Rivers Plaza)", "Harbor"],
            "tone": "sleek, branded, watched", "weather": "clear evening",
            "ripples": ["Rivers Industries billboards replace local ads",
                        "the Echo is on every street"],
            "fixed_points": ["Isabella still dies in 2026"],
            "requires": "Trial 3 complete", "erased_quests": ["Q_FAR_POSTERS"]},
    "S2": {"name": "Fracture", "era": "2027",
           "summary": "The edits pile up. The city starts to contradict itself.",
           "districts": ["Riverside (Fractured)", "Downtown", "Harbor (closed)"],
           "tone": "cold, contradictory", "weather": "rain, off and on",
           "ripples": ["a street that exists in the morning is gone by night",
                       "people remember two versions of the same day"],
           "fixed_points": ["the Death Squad exists now"],
           "requires": "Trial 3 complete + ch. 7 ripple", "erased_quests": ["Q_FAR_POSTERS"]},
    "S2a": {"name": "The Severed Line", "era": "2027",
            "summary": "Josh's family line is cut. He remembers a home that never was.",
            "districts": ["Riverside (Severed)"],
            "tone": "empty houses, unanswered phones", "weather": "rain",
            "ripples": ["Josh's childhood home is a vacant lot"],
            "fixed_points": ["Josh remembers the original timeline"],
            "requires": "Trial 4 complete", "erased_quests": ["Q_FAR_POSTERS", "Q_LAB_COURIER"]},
    "S3": {"name": "Martial Law", "era": "2028",
           "summary": "Rivers' City under the Death Squad. Checkpoints, curfews, convoys.",
           "districts": ["Riverside (Occupied)", "Downtown (Walled)", "Harbor (closed)"],
           "tone": "grey, loudspeakers, fear", "weather": "smoke, dust",
           "ripples": ["Death Squad convoys patrol the avenues (Hunter's mockup)",
                       "the FAR protest at the Rivers Industries wall"],
           "fixed_points": ["the wall stands", "Josh is hunted"],
           "requires": "Trial 5 complete",
           "erased_quests": ["Q_FAR_POSTERS", "Q_LAB_COURIER", "Q_LAB_MEDIC"]},
    "S3a": {"name": "No Home", "era": "2028",
            "summary": "The FAR is underground. Safe houses, coded messages.",
            "districts": ["Riverside (Underground)"],
            "tone": "whispers, candles, hidden doors", "weather": "rain at night",
            "ripples": ["FAR safe houses appear in basements"],
           "fixed_points": ["the FAR survives"],
           "requires": "Trial 6 complete + FAR trust >= 3 (quests.py)", "erased_quests": []},
    "S4": {"name": "Lockdown", "era": "2029",
           "summary": "WW3 / the war timeline. Lakemont is a front line.",
           "districts": ["Riverside (Ruins)", "Downtown (Ruins)"],
           "tone": "burning, sirens", "weather": "smoke, ash",
           "ripples": ["jets over the river, jets over the ruins"],
           "fixed_points": ["the war is happening"],
           "requires": "Trial 7 complete", "erased_quests": ["Q_FAR_POSTERS", "Q_LAB_COURIER", "Q_LAB_MEDIC", "Q_LAB_POWER"]},
    "S5": {"name": "Restored", "era": "1989 / 2026",
           "summary": "The fix. Miami High, 1989 - young Rivers, and a choice.",
           "districts": ["Miami High 1989", "Riverside (Restored)"],
           "tone": "golden hour, 1989 Miami", "weather": "clear, humid",
           "ripples": ["the world is whole again - or is it?"],
           "fixed_points": ["Josh must choose"],
           "requires": "J17.4 portal jump (ch. 17)", "erased_quests": []},
}

ORDER = ["S0", "S1", "S1a", "S1b", "S2", "S2a", "S3", "S3a", "S4", "S5"]

# Per-state district presentation: what a level builder swaps.
# district -> state -> (lighting note, crowd note, key prop)
DISTRICT_NOTES = {
    "Riverside": {
        "S0": ("warm sodium lamps, bodega neon", "families on the stoops", "Lucky Star Deli, open"),
        "S1": ("warm sodium lamps, bodega neon", "families on the stoops", "Lucky Star Deli, open - owner alive"),
        "S2": ("flickering lamps, one street dark", "fewer people, faster steps", "Lucky Star Deli, boarded on one side"),
        "S3": ("checkpoint floodlights", "curfew - streets empty by 9 PM", "Death Squad checkpoint on Delancey"),
        "S4": ("fires, no streetlights", "no one on the streets", "Lucky Star Deli, a ruin"),
        "S5": ("golden hour", "kids on bikes", "Lucky Star Deli, open again"),
    },
    "Downtown": {
        "S0": ("glass towers, warm lobby light", "commuters, tourists", "Rivers Industries HQ, lit"),
        "S1b": ("Rivers branding everywhere", "crowds under the billboards", "Rivers Plaza, new"),
        "S3": ("wall floodlights, searchlights", "protest at the wall", "the wall around Rivers Industries"),
        "S4": ("burning towers", "evacuation", "Rivers Industries HQ, burning"),
    },
}


def state(sid):
    return STATES.get(sid)


def next_state(sid):
    i = ORDER.index(sid) if sid in ORDER else -1
    return ORDER[i + 1] if 0 <= i < len(ORDER) - 1 else None


def ripples_between(a, b):
    """What visibly changes going from state a to state b (for the shift cutscene)."""
    sa, sb = STATES.get(a, {}), STATES.get(b, {})
    return {"tone": (sa.get("tone"), sb.get("tone")),
            "weather": (sa.get("weather"), sb.get("weather")),
            "new_ripples": sb.get("ripples", []),
            "erased_quests": sb.get("erased_quests", [])}


class WorldState:
    """Tiny state machine the directors can share. No Unreal dependency."""

    def __init__(self, sid="S0"):
        self.sid = sid
        self.flags = set()
        self.erased_log = []

    def advance(self, to):
        if to not in STATES:
            raise ValueError("unknown timeline state %s" % to)
        diff = ripples_between(self.sid, to)
        for q in diff["erased_quests"]:
            self.erased_log.append((q, self.sid, to))
        self.sid = to
        return diff

    def flag(self, name):
        self.flags.add(name)

    def has(self, name):
        return name in self.flags
