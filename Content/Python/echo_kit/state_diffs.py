"""Timeline states S1b-S5 as playable diffs on the hub (design doc ch. 4).

timeline.py is the data (what each state IS); timeline_runtime.py plays
a ripple. This module is the middle: for each state from S1b on, what
actually changes in the hub's districts, what the player sees, which
quests die, and what the FAR trust does. A state is a DIFF on
Riverside / Downtown / Harbor / South, not a new map — the level builders
implement it as state-tagged props (hub_levels.py) and the directors
apply it with timeline_runtime.apply_state().

Notes, kept honest:
    - S1a / S1b / S2a / S3a are PARTIAL states (design doc ch. 4.1):
      1-2 districts each. S3 / S4 reuse S2 with overlays, per the doc's
      scope mitigation. Only the changed content is listed here.
    - Quest expiry here is derived from quests.py (available_in), not
      restated by hand: `quests_erased()` is the arbiter. The
      `erased_quests` lists in timeline.py STATES are the same facts in
      a different shape, and the validator checks the two agree where
      they overlap.
    - The Death Squad / war escalation is a per-state ladder:
      S2 = fracture (jets, ruined school), S3 = martial law (wall,
      checkpoints, protest), S4 = lockdown (spiders, alarms, sealed
      campus). S5 is the reset, not a war state.
    - FAR trust progression: the trust you earned in S1-S2 (side labs
      + FAR quests) is what gates S3a (needs >= 3) and what decides how
      big the ch. 14 protest crowd is. Trust is never reset by a ripple.
"""
from . import game_state as GS
from . import quests as Q
from . import timeline as TL

# state -> {district: {lighting, crowd, props_added, props_removed, open}}
# props_* name hub_levels PROPS labels (or, for the Josh maps, the
# josh_levels PROPS labels with the map in brackets). "open" is False
# when the district is closed off in that state.
STATE_DIFFS = {
    "S1a": {"name": "Saved Block",
            "diffs": {
                "Riverside": {"lighting": "warm sodium, one new streetlamp",
                              "crowd": "new families on the rebuilt block",
                              "props_added": ["SavedBlockHouses", "ParkBench"],
                              "props_removed": ["BurnedLot"],
                              "open": True}},
            "escalation": "none — a heroic edit, and the block notices",
            "far_trust": "unchanged"},
    "S1b": {"name": "Rivers' City",
            "diffs": {
                "Downtown": {"lighting": "Rivers branding, billboards lit",
                             "crowd": "crowds under the billboards, cameras on every corner",
                             "props_added": ["RiversPlaza", "SurveillanceCamera"],
                             "props_removed": ["LocalAds"],
                             "open": True},
                "Riverside": {"lighting": "Echo cars on every street",
                              "crowd": "same streets, watched",
                              "props_added": ["EchoCar"],
                              "props_removed": [],
                              "open": True}},
            "escalation": "surveillance — utopian on the surface, controlled underneath",
            "far_trust": "unchanged"},
    "S2": {"name": "Fracture",
           "diffs": {
               "Riverside": {"lighting": "flickering lamps, one street dark",
                             "crowd": "fewer people, faster steps; soldiers at the school",
                             "props_added": ["RuinedSchool", "Sandbags", "CheckpointBooth"],
                             "props_removed": ["BodegaShelves"],
                             "open": True},
               "Downtown": {"lighting": "half-ruined skyline, propaganda screens",
                            "crowd": "evacuation, armored traffic",
                            "props_added": ["PropagandaScreen", "FortressWall"],
                            "props_removed": [],
                            "open": True},
               "Harbor": {"lighting": "dark",
                          "crowd": "closed",
                          "props_added": ["HarborClosedBarrier"],
                          "props_removed": ["Pier"],
                          "open": False}},
           "escalation": "WW3 arrives: jets, tanks, the school is a ruined shelter",
           "far_trust": "unchanged"},
    "S2a": {"name": "The Severed Line",
            "diffs": {
                "Riverside": {"lighting": "empty houses, unanswered phones",
                              "crowd": "nobody home on Josh's street",
                              "props_added": ["VacantLot"],
                              "props_removed": ["JoshsHouse"],
                              "open": True}},
            "escalation": "the Elevated extension is erased mid-ride (ch. 11b set piece)",
            "far_trust": "unchanged"},
    "S3": {"name": "Martial Law",
           "diffs": {
               "Riverside": {"lighting": "checkpoint floodlights, curfew",
                             "crowd": "streets empty by 9 PM, ration lines",
                             "props_added": ["CheckpointBooth", "RationLine", "CurfewPoster"],
                             "props_removed": [],
                             "open": True},
               "Downtown": {"lighting": "wall floodlights, searchlights",
                            "crowd": "protest at the wall, National Guard staging",
                            "props_added": ["Wall", "WallGate", "ProtestBarrier1", "ProtestBarrier2"],
                            "props_removed": [],
                            "open": True},
               "Harbor": {"lighting": "dark",
                          "crowd": "closed",
                          "props_added": ["HarborClosedBarrier"],
                          "props_removed": ["Pier"],
                          "open": False}},
           "escalation": "curfews, checkpoints, propaganda screens, Death Squad patrols, snow",
           "far_trust": "unchanged"},
    "S3a": {"name": "No Home",
            "diffs": {
                "Riverside": {"lighting": "whispers, candles, hidden doors",
                              "crowd": "FAR safe houses in basements; Josh's mom is a stranger",
                              "props_added": ["SafeHouseDoor", "FARBasementStairs"],
                              "props_removed": ["JoshsHouse"],
                              "open": True}},
            "escalation": "personal: Josh's own family history is edited (ch. 13c)",
            "far_trust": "gate: FAR trust >= 3 to enter (quests.py)"},
    "S4": {"name": "Lockdown",
           "diffs": {
               "Riverside": {"lighting": "fires, no streetlights",
                             "crowd": "no one on the streets; patrols sweep through",
                             "props_added": ["BurnedLot", "SpiderPatrol"],
                             "props_removed": ["BodegaCounter", "CheckpointBooth"],
                             "open": True},
               "Downtown": {"lighting": "burning towers, alarms",
                            "crowd": "evacuation; the campus is sealed",
                            "props_added": ["SealedCampus", "AlarmTower"],
                            "props_removed": ["WallGate"],
                            "open": True}},
           "escalation": "riot aftermath: the campus sealed, mech spiders patrol, alarms run",
           "far_trust": "unchanged"},
    "S5": {"name": "Restored",
           "diffs": {
               "Riverside": {"lighting": "golden hour",
                             "crowd": "kids on bikes, the bodega busy",
                             "props_added": ["BodegaCounter"],
                             "props_removed": ["RuinedSchool", "Sandbags", "CheckpointBooth"],
                             "open": True},
               "Downtown": {"lighting": "gala gold, Joshua Industries billboards",
                            "crowd": "the Joshua Industries gala",
                            "props_added": ["JoshuaIndustriesHQ"],
                            "props_removed": ["FortressWall", "PropagandaScreen"],
                            "open": True}},
           "escalation": "none — the reset world, 10 years on",
           "far_trust": "unchanged"},
}

# The full state ladder, in order, with the chapter that causes each move.
# The built path goes S1 -> S2 directly in ch. 7 (the script's live
# ripple). S1a / S1b are OPTIONAL detours — Trials 2 and 3 (ch. 6b/6c),
# new chapters that need Hunter's sign-off and are not built yet, so
# they are not ladder steps here; their diffs above stay as design.
STATE_LADDER = [
    ("S0", "S1", "6", "Trial 1: Cortaz dies in 2008"),
    ("S1", "S2", "7", "The Death Squad's Capone / Khan edits + the Hitler flash — the live S1->S2 ripple"),
    ("S2", "S2a", "11b", "The Severed Line: the Elevated extension is erased"),
    ("S2a", "S3", "12", "Martial law declared; the F.A.R. rises"),
    ("S3", "S3a", "13c", "No Place Like Home: Josh's family history is edited"),
    ("S3a", "S4", "15", "The protest crackdown: the National Guard boxes the crowd in"),
    ("S4", "S5", "19", "The Miami 1989 finale — the final ripple"),
]
# Optional, unbuilt detours (design doc ch. 4.1): S1 -> S1a -> S1b -> S2.
OPTIONAL_LADDER = [
    ("S1", "S1a", "6b", "Trial 2: the 1978 tenement fire (new chapter, needs Hunter's sign-off)"),
    ("S1a", "S1b", "6c", "Trial 3: the 1990s councilman (new chapter, needs Hunter's sign-off)"),
    ("S1b", "S2", "7", "Rejoin the main ladder at the ch. 7 ripple"),
]
# FULL_LADDER: every state in ORDER, the complete campaign ladder with
# the Trials 2-7 detours BUILT (trials_beats.py / trials_runtime.py).
# This is the walkable end-to-end path: P -> Trial 1 -> hub -> Trials
# 2-7 -> Josh arc -> S5 finale. STATE_LADDER above stays the Josh main
# path (S1 -> S2 direct) for code that reads the script's live ripple;
# FULL_LADDER is the one the validator simulates end to end. The
# Trial 2/3 targets are inventions from the timeline ladder steps, NOT
# Hunter-approved — see Docs/trials-plan.md.
FULL_LADDER = [
    ("S0", "S1", "6", "Trial 1: Cortaz dies in 2008"),
    ("S1", "S1a", "6b", "Trial 2: the 1978 tenement fire — BUILT"),
    ("S1a", "S1b", "6c", "Trial 3: the 1990s councilman — BUILT"),
    ("S1b", "S2", "7", "The Death Squad's Capone / Khan edits + the Hitler flash — the live S1b->S2 ripple"),
    ("S2", "S2a", "T4", "Trial 4: the Elevated extension is erased — BUILT"),
    ("S2a", "S3", "T5", "Trial 5: the ruling is swapped; martial law declared — BUILT"),
    ("S3", "S3a", "T6", "Trial 6: the family edit — BUILT"),
    ("S3a", "S4", "T7", "Trial 7: the peace deal burns; the crackdown — BUILT"),
    ("S4", "S5", "19", "The Miami 1989 finale — the final ripple"),
]


def quests_erased(from_sid, to_sid):
    """Quests that die on this move, from quests.py (the arbiter)."""
    return Q.quests_erased_when_moving(from_sid, to_sid)


def apply_diff(gs, to_sid):
    """Move the shared GameState to a new state via the diff.
    Returns the ripple diff (timeline.ripples_between) plus the erased
    quest ids and the state-diff entry, so a director can print it.
    FAR trust is never reset by a ripple."""
    if to_sid not in TL.STATES:
        raise ValueError("unknown timeline state %s" % to_sid)
    before_trust = gs.far_trust
    erased = quests_erased(gs.timeline_sid, to_sid)
    diff = gs.advance_timeline(to_sid)
    entry = STATE_DIFFS.get(to_sid, {})
    return {"diff": diff, "erased": [q["id"] for q in erased],
            "state_diff": entry, "far_trust_before": before_trust,
            "far_trust_after": gs.far_trust}


def protest_crowd_size(gs):
    """How big the ch. 14 protest crowd is: the posters quest and the
    convoy choice feed it (design doc ch. 6.3)."""
    size = 2000  # the script's floor: 2,000 people
    if "Q_FAR_POSTERS" in gs.quests_done:
        size += 1500
    if "convoy_ambush" in gs.flags:
        size += 500
    if "convoy_sabotage" in gs.flags:
        size += 500
    return min(5000, size)  # the script's ceiling: 5,000


def validate_state_diffs():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Every state in the ladder exists, and the ladder is in ORDER.
    order = TL.ORDER
    prev = None
    for frm, to, _ch, _why in STATE_LADDER:
        if frm not in TL.STATES or to not in TL.STATES:
            errors.append("ladder step %s->%s names an unknown state" % (frm, to))
        if prev is not None and frm != prev:
            errors.append("ladder is not continuous: %s follows %s" % (frm, prev))
        if order.index(frm) >= order.index(to):
            errors.append("ladder step %s->%s goes backwards in ORDER" % (frm, to))
        prev = to
    # Every diff state (except S1a/S1b, which are partial) lists districts
    # that exist in timeline.py, and every diff's props are strings.
    for sid, entry in STATE_DIFFS.items():
        if sid not in TL.STATES:
            errors.append("state diff for unknown state %s" % sid)
        for district, d in entry["diffs"].items():
            if district not in ("Riverside", "Downtown", "Harbor", "South"):
                errors.append("state %s diff names unknown district %s" % (sid, district))
            for key in ("props_added", "props_removed"):
                if not all(isinstance(p, str) and p for p in d.get(key, [])):
                    errors.append("state %s %s %s has a bad prop list" % (sid, district, key))
            if "open" not in d or "lighting" not in d or "crowd" not in d:
                errors.append("state %s %s diff is missing open/lighting/crowd" % (sid, district))
    # apply_diff: S1->S2 erases the posters (quests.py), keeps
    # FAR trust, and lands the state in the shared save. (timeline.py
    # used to list the courier as erased in S2 too, but quests.py has
    # the courier available in S2 — quests.py is the arbiter, and the
    # timeline entry was fixed to match.)
    gs = GS.GameState(chapter="7", timeline_sid="S1")
    gs.complete_quest("Q_FAR_POSTERS")
    gs.complete_quest("Q_LAB_COURIER")
    trust_before = gs.far_trust
    out = apply_diff(gs, "S2")
    if gs.timeline_sid != "S2":
        errors.append("apply_diff did not move the state to S2")
    if "Q_FAR_POSTERS" not in out["erased"]:
        errors.append("S1->S2 did not erase the posters quest: %s" % out["erased"])
    if "Q_LAB_COURIER" in out["erased"]:
        errors.append("S1->S2 erased the courier, but quests.py has it available in S2")
    if out["far_trust_after"] != trust_before:
        errors.append("a ripple reset FAR trust (%d -> %d)" % (trust_before, out["far_trust_after"]))
    if "Q_FAR_POSTERS" not in gs.erased_quests():
        errors.append("erased quests did not land in the Erased log")
    # protest crowd: base 2000, +1500 posters, +500 convoy, capped 5000.
    gs2 = GS.GameState(chapter="14", timeline_sid="S3")
    if protest_crowd_size(gs2) != 2000:
        errors.append("protest crowd base is %d, expected 2000" % protest_crowd_size(gs2))
    gs2.complete_quest("Q_FAR_POSTERS")
    gs2.flags.add("convoy_ambush")
    if protest_crowd_size(gs2) != 4000:
        errors.append("protest crowd with posters+ambush is %d, expected 4000" % protest_crowd_size(gs2))
    return errors
