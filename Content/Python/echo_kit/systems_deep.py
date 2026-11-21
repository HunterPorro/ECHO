"""Systems deepening — Sprint 5: combat, traversal, set pieces, audio,
menus / UI depth (chapter select, journal, accessibility).

Pure Python data + logic, no `unreal` import. This module does NOT edit
any existing file: it builds ONLY on what is already there, and the
`register()` function at the bottom merges the new tables into the
shared systems (traversal routes, set pieces, audio cues) the same way
deepen4.py registers its entries. The merge is idempotent
(dict.update with the same keys), so re-importing is safe.

What is new here, and what it is NOT:
    Combat      10 new encounters / loadouts / wave compositions
                (CE_*), tied to existing combat / stealth / spider /
                elevator beats. They are VARIANTS of fights that
                already exist in the beat charts — a second patrol lane,
                a holdout wave, a longer elevator ride — not new
                chapters and not new story outcomes. Difficulty tuning
                is computed from accessibility.DIFFICULTY, the same
                multipliers the rest of the game uses, so a difficulty
                change never edits a tunable: suspicion 27/45/63 %/s,
                ammo 2x/1x/0.75x (floored at 1), spider sweep 12/8/6 s,
                detection range 0.8x/1x/1.1x. Waves are stored per
                difficulty and are non-decreasing Story <= Standard
                <= Hard.
    Traversal   7 new routes (RT_*), same shape as traversal.ROUTES:
                climb / slide / balance / squeeze. "squeeze" is the one
                new node kind — a low gap you crawl through, a shimmy
                variant — and register() extends traversal.KINDS with
                it. One route (the Trial 2 stairwell) has a "smoke"
                hazard: +1 grip/s drain, distinct from the girder's
                under-fire drain (traversal.py reserves under_fire for
                the girder only, and this module respects that).
    Set pieces  5 new scripted events (SP_*) in the setpieces.py shape
                (timed [t, label, kind, detail] lists, kinds from
                setpieces.EVENT_KINDS) + 2 new camera rails, tied to
                existing beats. Slow motion is a director time scale,
                not a player power, as before.
    Audio       5 new music cues, 5 new SFX events, 3 ambience
                variations (13 new entries), all referencing existing
                beats / beds, with mix-ducking notes in the
                audio.MIX_DUCKING shape (dialogue ducks music -12 dB
                while a choice is open, -6 dB while a line plays).
                VO placeholders for the 7 new bark lines (5 beats) —
                status "placeholder — no recording yet", as in
                audio.vo_lines(). No recording exists.
    Menus / UI  Chapter-select unlock rules for the new encounters
                (replayable once their chapter is unlocked AND their
                unlock beat is in the save — no new chapters, the
                chapter list in game_state.CHAPTER_MAP does not move),
                6 new journal "field note" entries (a new tab, not a
                change to the 12 Echoes / 10 Ledger / 8 journals),
                and accessibility notes (subtitles for the barks, 2 new
                flash events with reduced versions, difficulty notes)
                for the new encounters.

Nothing here decides anything for Hunter: no fixed outcome changes,
no new targets, no new fixed points, T1_LOOK untouched ("night"),
design-doc Q1-Q10 open, Miami High name untouched, save-Ava/Isabella
branching untouched. No child killing is playable anywhere (the Khan
rule from setpieces-plan.md is untouched), and no school gunfight is
added — the Miami beats used here are the existing stealth / chase
beats, not a classroom shootout.

Laptop steps (not done here, not claimed): weapon / spider / elevator
assets, climb / balance / slide / squeeze animations + ledge volumes
on the new route props, the 2 new camera rails as Level Sequences,
importing the new cues into the 6 audio Blueprints, building the
journal "field notes" tab in WBP_Journal, recording the 7 bark lines.
"""
import math

from . import accessibility as ACC
from . import combat as CB
from . import hud as HUD
from . import setpieces as SP
from . import traversal as TRV

# ---------------------------------------------------------------------------
# Beat + map registry (read-only — built from the existing beat tables so
# every reference in this module can be checked against a real beat).
# Rescue beats carry no per-beat map; their chapter maps are the anchor
# maps in anchors_beats.MAP_BOUNDS.
# ---------------------------------------------------------------------------
from . import anchors_beats as AB
from . import historic_beats as HB
from . import intro_beats as IB
from . import josh_beats as JB
from . import quest_beats as QB
from . import rescue_anchors as RB
from . import trial1_beats as T1B
from . import trials_beats as TRB

RESCUE_MAPS = {
    "R1": "L_Anchor_Changan",
    "R2": "L_Anchor_Steppe",
    "R3": "L_Anchor_Chicago1900s",
}

# map -> bounds, merged from every owner module. Intro bounds are
# 5-tuples (x0, x1, y0, y1, z0); the rest are 6-tuples with a z max.
# The hub has no MAP_BOUNDS dict (hub_levels.py needs `unreal`); its
# districts span -3000..3000 in x and y (hub_levels.DISTRICTS).
MAP_BOUNDS = {}
for _src in (JB.MAP_BOUNDS, IB.MAP_BOUNDS, AB.MAP_BOUNDS,
             HB.MAP_BOUNDS, TRB.MAP_BOUNDS):
    MAP_BOUNDS.update(_src)
MAP_BOUNDS["L_Hub_Lakemont"] = (-3000.0, 3000.0, -3000.0, 3000.0, 0.0, 900.0)

_ALL_BEATS = {}
for _mod in (IB, T1B, TRB, JB, AB, HB, QB):
    for _b in _mod.BEATS:
        _ALL_BEATS[_b["id"]] = _b
for _b in RB.BEATS:
    _b2 = dict(_b)
    _b2["map"] = RESCUE_MAPS[_b["id"][:2]]
    _ALL_BEATS[_b["id"]] = _b2

DIFFICULTIES = ("story", "standard", "hard")


def beat_map(beat_id):
    """Map a beat id plays on, or None if the beat does not exist."""
    b = _ALL_BEATS.get(beat_id)
    return b["map"] if b else None


# ---------------------------------------------------------------------------
# 1. Combat variety — 10 new encounters.
#
# Fields: id, beat (real), map (the beat's map), chapter, kind, shooter
# (firefights only — a key of combat.SHOOTERS), waves per difficulty
# (enemy counts per wave), base suspicion (always combat.SUSPICION_RATE
# 45 %/s — the per-difficulty value comes from tuned()), spider sweep
# base (spider kind only, combat.SPIDER_SWEEP_SECONDS), note, barks
# (short lines spoken during the encounter; VO placeholders in §4).
# ---------------------------------------------------------------------------
ENCOUNTERS = {
    # J9B.1a — the market crossing, ch. 9b. The beat has one foot
    # patrol; this variant adds a second patrol lane (a market guard
    # walking the stalls the other way) and a crate the player can
    # drop as a noise distraction (trip-level noise, +25).
    "CE_market_crossing": {
        "beat": "J9B.1a", "map": "L_Josh_Riverside", "chapter": "9b",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "note": "Stealth variant: a second patrol lane (market guard, "
                "stalls, opposite direction) + a droppable crate "
                "(noise +25, same as a trip) to pull the foot patrol.",
        "barks": [("Dylan", "Patrol's coming back. Crate — drop it on my mark.")],
    },
    # J13.1 — the FAR yard, ch. 13. The beat is one wave of 3; this
    # variant is a holdout: hold the yard door while the FAR contact
    # burns the papers, waves per difficulty, smoke cover.
    "CE_far_yard_holdout": {
        "beat": "J13.1", "map": "L_Josh_FAR", "chapter": "13",
        "kind": "firefight", "shooter": "josh",
        "waves": {"story": [2], "standard": [3], "hard": [3, 2]},
        "spider_sweep": None,
        "note": "Holdout variant: hold the yard door for the burn "
                "(60 s, smoke cover). Josh, untrained — ammo is the "
                "constraint, ducking is the defence.",
        "barks": [("Dylan", "On your left — two of them."),
                  ("Josh", "Hold the door. Hold the door.")],
    },
    # J15.3 — the campus hall, ch. 15. The beat moves only when Ava
    # says the hall is clear; this variant is the timed version: Ava's
    # calls come in windows (8 s clear / 4 s hold on Standard), and a
    # second guard walks the far end on Hard.
    "CE_campus_hall_clear": {
        "beat": "J15.3", "map": "L_Josh_Campus", "chapter": "15",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "note": "Timed stealth variant: Ava's clear-calls come in "
                "windows (Story 12 s / Standard 8 s / Hard 6 s clear, "
                "4 s hold); a second guard walks the far end on Hard.",
        "barks": [("Ava", "Hall's clear — go. Now."),
                  ("Ava", "Wait. Footsteps. Hold.")],
    },
    # J16.1a — the spider hall scaffold, ch. 16. The beat is one laser
    # sweep; this variant adds a second, cross-sweeping beam on Hard
    # (the two beams cross mid-room) and a ceiling drop (a panel falls
    # at the halfway mark, noise +25, the spider looks at it).
    "CE_spider_upper_sweep": {
        "beat": "J16.1a", "map": "L_Josh_Campus", "chapter": "16",
        "kind": "spider", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": CB.SPIDER_SWEEP_SECONDS,
        "note": "Spider variant: a second cross-sweeping beam on Hard "
                "(beams cross mid-room); a ceiling panel drops halfway "
                "(noise +25) and the spider looks at it, not at you.",
        "barks": [("Charlie", "It's looking at the floor. Stay up high.")],
    },
    # J16.2 — the glass elevator, ch. 16. The beat is 3 waves; this
    # variant is the long ride: a fourth wave on Hard, and the car
    # stops between floors on Standard+ (2 s, doors closed, no cover).
    "CE_elevator_long_ride": {
        "beat": "J16.2", "map": "L_Josh_Campus", "chapter": "16",
        "kind": "elevator", "shooter": None,
        "waves": {"story": [2, 2], "standard": [2, 3, 2], "hard": [2, 3, 3, 2]},
        "spider_sweep": None,
        "note": "Elevator variant: the long ride — 2 waves on Story, "
                "3 on Standard, 4 on Hard; the car stalls between "
                "floors on Standard+ (2 s, doors closed, no cover).",
        "barks": [],
    },
    # J18.3 — the Miami alley, ch. 18. The beat has the Commander
    # questioning the cashier; this variant adds a second guard at the
    # alley mouth and a rain-noise cover (rain masks footsteps, -10
    # suspicion while it pours — the same rain bed as audio.py).
    "CE_miami_alley_watch": {
        "beat": "J18.3", "map": "L_Miami1989", "chapter": "18",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "note": "Stealth variant: a second guard at the alley mouth; "
                "rain masks footsteps (-10 suspicion while it pours). "
                "The Commander never looks up from the cashier.",
        "barks": [],
    },
    # T2B.10 — the burning tenement, Trial 2, ch. 6b. The beat is one
    # wave, 1 enemy (the arsonist, armed); this variant adds a second,
    # smoke-blinded accomplice on Hard who fires at sound, not sight.
    "CE_trial2_smoke_hall": {
        "beat": "T2B.10", "map": "L_Trial2_Riverside1978", "chapter": "6b",
        "kind": "firefight", "shooter": "rivers",
        "waves": {"story": [1], "standard": [1], "hard": [1, 1]},
        "spider_sweep": None,
        "note": "Firefight variant: the arsonist, armed, in smoke — "
                "plus a smoke-blinded accomplice on Hard who fires at "
                "sound, not sight (move quietly or he finds you).",
        "barks": [("Tyler", "Smoke's thick — I can't see him. Listen for him.")],
    },
    # T3B.9 — the garage, Trial 3, ch. 6c. The beat is a stealth exit;
    # this variant is the loud version: if seen, it becomes a
    # firefight (waves per difficulty) instead of a reset — the
    # garage door is the only way out, so there is no hiding after.
    "CE_trial3_garage_escape": {
        "beat": "T3B.9", "map": "L_Trial3_Midtown1990s", "chapter": "6c",
        "kind": "stealth_to_firefight", "shooter": "rivers",
        "waves": {"story": [1], "standard": [2], "hard": [2, 1]},
        "spider_sweep": None,
        "note": "Stealth-to-firefight variant: if seen, the garage "
                "door is the only way out — no hiding after, so the "
                "exit becomes a firefight (waves per difficulty).",
        "barks": [],
    },
    # H3B.6 — the inn corridor, Kyoto 1867, H3. The beat is a stealth
    # pass; this variant adds a second guard at the stair and
    # paper-door noise (a door slid too fast is glass-level noise,
    # +40) — the inn is quiet, and quiet is the difficulty.
    "CE_kyoto_inn_corridor": {
        "beat": "H3B.6", "map": "L_Historic_Kyoto1867", "chapter": "H3",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "note": "Stealth variant: a second guard at the stair; a "
                "paper door slid too fast is glass-level noise (+40). "
                "The inn is quiet, and quiet is the difficulty.",
        "barks": [],
    },
    # A4B.2 — the raid aftermath, Capone's Chicago, A4. The beat is a
    # stealth pass through the raided flat; this variant adds a
    # beat-cop patrol on the street outside (sight cone through the
    # broken window) and a floorboard creak (trip-level noise, +25).
    "CE_chicago_raid_aftermath": {
        "beat": "A4B.2", "map": "L_Anchor_Chicago1900s", "chapter": "A4",
        "kind": "stealth", "shooter": None,
        "waves": {"story": [], "standard": [], "hard": []},
        "spider_sweep": None,
        "note": "Stealth variant: a beat cop patrols the street "
                "outside (sight cone through the broken window); a "
                "floorboard creaks at trip-level noise (+25).",
        "barks": [],
    },
}

ENCOUNTER_KINDS = ("firefight", "stealth", "spider", "elevator",
                   "stealth_to_firefight")


def tuned(encounter_id, difficulty):
    """Difficulty-tuned values for one encounter, computed from
    accessibility.DIFFICULTY — the same multipliers the rest of the
    game uses, so the base tunables in combat.py never move.

    suspicion_rate  45 %/s * mult  -> 27 / 45 / 63
    ammo            base * mult, floored at 1 -> 12 / 6 / 4 (base 6)
    spider_sweep    8 s * mult     -> 12 / 8 / 6
    detection_range 2000 cm * mult -> 1600 / 2000 / 2200
    grip_drain      the traversal multiplier, for reference
    """
    if encounter_id not in ENCOUNTERS:
        raise ValueError("unknown encounter %s" % encounter_id)
    if difficulty not in DIFFICULTIES:
        raise ValueError("unknown difficulty %s" % difficulty)
    enc = ENCOUNTERS[encounter_id]
    mult = ACC.DIFFICULTY[difficulty]
    out = {
        "suspicion_rate": round(CB.SUSPICION_RATE * mult["suspicion_rate_mult"], 1),
        "detection_range_cm": round(CB.DETECTION_RANGE * mult["detection_range_mult"]),
        "grip_drain_mult": mult["grip_drain_mult"],
        "waves": list(enc["waves"][difficulty]),
        "enemies": sum(enc["waves"][difficulty]),
    }
    if enc["shooter"] is not None:
        base_ammo = CB.SHOOTERS[enc["shooter"]]["ammo"]
        out["ammo"] = max(1, int(base_ammo * mult["ammo_mult"]))
    else:
        out["ammo"] = None
    if enc["spider_sweep"] is not None:
        out["spider_sweep_seconds"] = round(
            enc["spider_sweep"] * mult["spider_sweep_mult"], 1)
    else:
        out["spider_sweep_seconds"] = None
    return out


def encounter_for_beat(beat_id):
    """Encounter ids tied to one beat (usually one, never more than two)."""
    return [eid for eid, enc in ENCOUNTERS.items() if enc["beat"] == beat_id]


# ---------------------------------------------------------------------------
# 2. Traversal variety — 7 new routes, same shape as traversal.ROUTES.
# A node is (label, (x, y, z), kind, grip_cost, height_delta_cm).
# "squeeze" is the one new kind (a low gap, crawled through — a shimmy
# variant); register() extends traversal.KINDS with it. "smoke" is a
# route hazard: +1 grip/s drain, distinct from the girder's under-fire
# drain (traversal.py reserves under_fire for the girder only).
# ---------------------------------------------------------------------------
NEW_KINDS = ("squeeze",)
SMOKE_DRAIN_PER_SEC = 1.0

DEEP_ROUTES = {
    "RT_hub_fire_escape": {
        "map": "L_Hub_Lakemont",
        "under_fire": False, "hazard": None,
        "note": "Hub, Riverside district: the fire escape up the back "
                "of the bodega block — the hub's own climb, taught "
                "where the courier walks. No enemies, it teaches the "
                "grip meter between chapters.",
        "nodes": [
            ("escape base", (-1500, 1000, 120), "climb", 5, 0),
            ("first landing", (-1500, 1000, 300), "grab", 5, 180),
            ("across the gap", (-1300, 1000, 300), "jump", 10, 0),
            ("shimmy the rail", (-1300, 1200, 300), "shimmy", 10, 0),
            ("second flight", (-1100, 1200, 480), "climb", 15, 180),
            ("roof vault", (-1100, 1400, 480), "vault", 5, 0),
        ],
        "checkpoints": [0, 3],
    },
    "RT_campus_roof_run": {
        "map": "L_Josh_Campus",
        "under_fire": False, "hazard": None,
        "note": "Ch. 15: the campus roofs on the way to the guard room "
                "— the fast way in when the hall is watched. Balance "
                "beam over the courtyard, then a slide down the tarp.",
        "nodes": [
            ("roof base", (800, 400, 120), "climb", 5, 0),
            ("grab the ledge", (800, 400, 300), "grab", 5, 180),
            ("jump the gap", (1000, 400, 300), "jump", 10, 0),
            ("balance the beam", (1250, 400, 300), "balance", 15, 0),
            ("slide the tarp", (1500, 400, 120), "slide", 5, -180),
            ("drop to the hall", (1500, 600, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 3],
    },
    "RT_sewer_pipe_low": {
        "map": "L_Josh_Sewers",
        "under_fire": False, "hazard": None,
        "note": "Ch. 14: the low sewer pipe over the flooded stretch — "
                "a squeeze, not a climb. Low ceiling, wet hands, slow. "
                "The squeeze kind debuts here.",
        "nodes": [
            ("pipe mouth", (0, 0, 120), "squeeze", 10, 0),
            ("hand over hand", (500, 0, 120), "grab", 10, 0),
            ("squeeze the join", (1000, 0, 120), "squeeze", 15, 0),
            ("climb the grate", (1500, 0, 150), "climb", 10, 30),
        ],
        "checkpoints": [0, 2],
    },
    "RT_miami_rooftops": {
        "map": "L_Miami1989",
        "under_fire": False, "hazard": None,
        "note": "Ch. 18: the Miami rooftops, the fast way across the "
                "street while the Commander questions the cashier "
                "below. Jumps and a slide down a billboard back.",
        "nodes": [
            ("street roof", (0, 0, 300), "climb", 5, 0),
            ("jump the alley", (200, 0, 300), "jump", 10, 0),
            ("climb the billboard", (400, 0, 480), "climb", 15, 180),
            ("slide the back", (600, 0, 120), "slide", 5, -360),
            ("drop to the street", (800, 0, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 2],
    },
    "RT_historic_wall_luoyang": {
        "map": "L_Historic_China105",
        "under_fire": False, "hazard": None,
        "note": "H1, Luoyang 105 CE: the city wall on the way to the "
                "paper workshop — climb the parapet, balance it, jump "
                "the tower gap. The wall is the long way around the "
                "gate guards.",
        "nodes": [
            ("wall base", (-1000, -1000, 120), "climb", 5, 0),
            ("grab the ledge", (-1000, -1000, 300), "grab", 5, 180),
            ("balance the parapet", (-800, -1000, 300), "balance", 15, 0),
            ("jump the tower gap", (-600, -1000, 300), "jump", 10, 0),
            ("drop to the courtyard", (-600, -800, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "RT_trial2_stairwell": {
        "map": "L_Trial2_Riverside1978",
        "under_fire": False, "hazard": "smoke",
        "note": "Trial 2, ch. 6b: the burning stairwell — climb through "
                "the smoke to the roof. Smoke drains +1 grip/s (the "
                "hazard, not under-fire: nobody is shooting, the fire "
                "is). Checkpoints are the landings.",
        "nodes": [
            ("stair base", (0, 0, 120), "climb", 10, 0),
            ("grab the rail", (0, 0, 300), "grab", 10, 180),
            ("jump the landing", (200, 0, 300), "jump", 10, 0),
            ("climb through smoke", (200, 0, 480), "climb", 15, 180),
            ("vault to the roof", (400, 0, 480), "vault", 5, 0),
        ],
        "checkpoints": [0, 2],
    },
    "RT_chicago_alley_gap": {
        "map": "L_Anchor_Chicago1900s",
        "under_fire": False, "hazard": None,
        "note": "A4, early-1900s Chicago: the alley gap behind the "
                "raided flat — squeeze through the boarded gap, climb "
                "the crates, balance the beam to the yard. The way out "
                "that the raid missed.",
        "nodes": [
            ("alley mouth", (-1500, 500, 120), "squeeze", 10, 0),
            ("climb the crates", (-1300, 500, 300), "climb", 10, 180),
            ("grab the sill", (-1300, 700, 300), "grab", 5, 0),
            ("balance the beam", (-1100, 700, 300), "balance", 15, 0),
            ("drop to the yard", (-1100, 900, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
}


class DeepTraversalRun(TRV.TraversalRun):
    """A TraversalRun over a DEEP_ROUTES route, with the smoke hazard.

    TraversalRun.__init__ looks its route up in traversal.ROUTES, so
    this subclass sets self.route from DEEP_ROUTES instead — the rest
    (advance / slip / status) is inherited unchanged. tick() adds the
    smoke drain (+1 grip/s, the hazard) on top of the inherited
    under-fire drain (which no deep route uses).
    """

    def __init__(self, route_id):
        if route_id not in DEEP_ROUTES:
            raise ValueError("unknown deep traversal route %s" % route_id)
        self.route_id = route_id
        self.route = DEEP_ROUTES[route_id]
        self.node = 0
        self.grip = TRV.MAX_GRIP
        self.slips = 0
        self.done = False

    def tick(self, dt):
        super().tick(dt)
        if self.done or self.route.get("hazard") != "smoke":
            return
        self.grip -= SMOKE_DRAIN_PER_SEC * float(dt)
        if self.grip <= 0:
            self.slip()


def deep_route_length(route_id):
    """Total horizontal length of a deep route, in cm (pacing note)."""
    nodes = DEEP_ROUTES[route_id]["nodes"]
    total = 0.0
    for a, b in zip(nodes, nodes[1:]):
        total += math.sqrt((b[1][0] - a[1][0]) ** 2 + (b[1][1] - a[1][1]) ** 2)
    return total


# ---------------------------------------------------------------------------
# 3. Set-piece variety — 5 new scripted events + 2 camera rails.
# Same shape as setpieces.PIECES: {map, beat, note, events}, events are
# [time_s, label, kind, detail], kinds from setpieces.EVENT_KINDS
# (destruction / camera / slowmo / shake / light / sound / dialogue).
# ---------------------------------------------------------------------------
DEEP_PIECES = {
    # J9B.2 — the market, ch. 9b. The patrol passes and a stall
    # collapses behind Josh — the market hides him, then it doesn't.
    "SP_market_collapse": {
        "map": "L_Josh_Riverside", "beat": "J9B.2",
        "note": "Ch. 9b: the market stall collapses as the patrol "
                "passes — destruction, chase camera on the new rail, "
                "then the crowd noise swallows the sound.",
        "events": [
            [0.0, "the patrol passes the stall", "camera", "market_collapse_cam"],
            [1.0, "the stall leg gives", "destruction", "Stall collapses, 12 pieces, awning falls"],
            [1.5, "the crash", "shake", 0.6],
            [2.0, "the crowd turns", "sound", "crowd murmur rises, then swallows the crash"],
            [3.0, "the patrol walks on", "light", "market lamps flicker, then steady"],
        ],
    },
    # J13.1 — the FAR yard, ch. 13. The breach: the door goes, slow
    # motion on the first shot, then the yard lights die.
    "SP_far_yard_breach": {
        "map": "L_Josh_FAR", "beat": "J13.1",
        "note": "Ch. 13: the yard breach — the door goes in slow "
                "motion, muzzle light, then the yard floods die and "
                "the holdout starts in the dark.",
        "events": [
            [0.0, "the door shudders", "sound", "door creak, then the breach charge"],
            [0.5, "the door goes", "destruction", "Yard door breaks in, 8 pieces"],
            [1.0, "slow motion on the first shot", "slowmo", [0.2, 2.0]],
            [3.0, "muzzle light", "light", "yard floods flare, then die"],
            [4.0, "the holdout starts", "dialogue", "Dylan: 'Hold the door. Hold the door.'"],
        ],
    },
    # J16.1a — the spider hall, ch. 16. The ceiling panel drops, the
    # spider looks at it, slow motion on the fall.
    "SP_spider_ceiling_drop": {
        "map": "L_Josh_Campus", "beat": "J16.1a",
        "note": "Ch. 16: the ceiling panel drops mid-sweep — the spider "
                "turns to look at it, and the room holds its breath. "
                "Slow motion on the fall, then the sweep resumes.",
        "events": [
            [0.0, "the panel creaks", "sound", "ceiling creak, dust falls"],
            [1.0, "the panel drops", "destruction", "Ceiling panel falls, 6 pieces"],
            [1.2, "slow motion on the fall", "slowmo", [0.25, 1.5]],
            [2.5, "the spider turns", "light", "laser beam swings to the fallen panel"],
            [4.0, "the sweep resumes", "sound", "spider scan hum returns"],
        ],
    },
    # J18.2 — Miami, ch. 18. A rain chase down the street: chase
    # camera on the new rail, thunder light, the rain bed loud.
    "SP_miami_rain_chase": {
        "map": "L_Miami1989", "beat": "J18.2",
        "note": "Ch. 18: the rain chase — chase camera on the new rail, "
                "thunder light, the rain bed loud over the footsteps. "
                "The street is empty except for the rain.",
        "events": [
            [0.0, "the chase starts", "camera", "miami_rain_cam"],
            [1.0, "thunder", "light", "lightning flash over the street"],
            [1.5, "the rain gets louder", "sound", "rain bed up, footsteps masked"],
            [3.0, "the alley mouth", "shake", 0.4],
            [4.0, "the street empties", "dialogue", "Charlie: 'Keep moving. Don't stop in the open.'"],
        ],
    },
    # T2B.6a — the burning tenement hall, Trial 2, ch. 6b. Flashover:
    # the hall fills with fire, slow motion as the ceiling goes, then
    # the smoke swallows the light.
    "SP_trial2_fire_flashover": {
        "map": "L_Trial2_Riverside1978", "beat": "T2B.6a",
        "note": "Trial 2, ch. 6b: flashover in the hall — the fire "
                "takes the ceiling in slow motion, then the smoke "
                "swallows the light. The firelight pulse is a flash "
                "event (see ACCESSIBILITY_DEEP) with a reduced version.",
        "events": [
            [0.0, "the hall fills with smoke", "sound", "fire roar, low"],
            [1.0, "flashover", "light", "firelight pulse, ceiling ignites"],
            [1.5, "slow motion as the ceiling goes", "slowmo", [0.25, 2.0]],
            [3.5, "the ceiling collapses", "destruction", "Hall ceiling collapses, 20 pieces"],
            [5.0, "the smoke swallows the light", "light", "hall lights die, smoke only"],
        ],
    },
}

DEEP_CAMERA_RAILS = {
    "market_collapse_cam": {
        "map": "L_Josh_Riverside",
        "note": "Ch. 9b: tracks the market stall from the patrol's side, "
                "looking down the stall row.",
        "waypoints": [(-1600, 900, 300), (-1400, 1100, 300),
                      (-1200, 1300, 300), (-1000, 1500, 300)],
    },
    "miami_rain_cam": {
        "map": "L_Miami1989",
        "note": "Ch. 18: tracks the rain chase down the street, looking "
                "north at the runners.",
        "waypoints": [(0, -200, 300), (200, -100, 300),
                      (400, 0, 300), (600, 100, 300)],
    },
}


# ---------------------------------------------------------------------------
# 4. Audio variety — 5 music cues, 5 SFX events, 3 ambience variations
# (13 new entries), + VO placeholders for the 7 bark lines.
#
# Music cue shape mirrors audio.MUSIC_CUES: {mood, tempo_bpm,
# trigger_beat, end_beat, note} + ducking (dialogue ducks music -12 dB
# while a choice is open, -6 dB while a line plays — audio.MIX_DUCKING).
# SFX shape mirrors audio.SFX_EVENTS: {bus, priority, source, note}.
# Ambience variations reference an existing audio.AMBIENCE bed as the
# base and say what changes on top of it.
# ---------------------------------------------------------------------------
MUSIC_DEEP = {
    "market_tension": {
        "mood": "tense, low strings, market murmur underneath",
        "tempo_bpm": 96, "trigger_beat": "J9B.1a", "end_beat": "J9B.2",
        "duck_choice_db": -12, "duck_line_db": -6,
        "note": "Ch. 9b market crossing: low strings under the crowd; "
                "the music stops, not swells, when the crate drops.",
    },
    "holdout": {
        "mood": "driving, percussion, smoke and shouting",
        "tempo_bpm": 132, "trigger_beat": "J13.1", "end_beat": "J13.1a",
        "duck_choice_db": -12, "duck_line_db": -6,
        "note": "Ch. 13 yard holdout: percussion over the burn; the "
                "beat drops out when the door holds.",
    },
    "spider_upper": {
        "mood": "silence + one note per sweep, higher than the hall cue",
        "tempo_bpm": 40, "trigger_beat": "J16.1a", "end_beat": "J16.2",
        "duck_choice_db": -12, "duck_line_db": -6,
        "note": "Ch. 16 spider scaffold: silence with one note per "
                "sweep, a semitone higher than the hall cue — the "
                "ceiling is closer to the beam.",
    },
    "miami_rain": {
        "mood": "warm, humid, rain on the rooftops, distant radio",
        "tempo_bpm": 84, "trigger_beat": "J18.2", "end_beat": "J18.2a",
        "duck_choice_db": -12, "duck_line_db": -6,
        "note": "Ch. 18 rain chase: warm over the rain bed; the radio "
                "in the distance is the only other sound.",
    },
    "historic_wall": {
        "mood": "spare, plucked strings, dawn over Luoyang",
        "tempo_bpm": 60, "trigger_beat": "H3B.6", "end_beat": "H3B.7",
        "duck_choice_db": -12, "duck_line_db": -6,
        "note": "H3 inn corridor: spare, plucked strings — the inn is "
                "quiet, and the music is quieter than it.",
    },
}

SFX_DEEP = {
    "crate_drop": {
        "bus": "sfx", "priority": 2, "source": "diegetic",
        "note": "Noise +25 (combat.NOISE_TRIP). A crate dropped as a "
                "distraction in the market — the patrol turns to it.",
    },
    "smoke_cough": {
        "bus": "sfx", "priority": 2, "source": "diegetic",
        "note": "A cough in the smoke (Trial 2 stairwell). Coughing "
                "twice in a row is noise +25 — the accomplice hears it.",
    },
    "slide_scrape": {
        "bus": "sfx", "priority": 3, "source": "diegetic",
        "note": "Slide scrape (tarp, billboard, roof). Louder on "
                "metal than on canvas — the billboard slide is the loudest.",
    },
    "balance_wobble": {
        "bus": "sfx", "priority": 3, "source": "diegetic",
        "note": "Balance wobble (beam, parapet, girder): a creak when "
                "the grip meter drops below 30 — the warning before a slip.",
    },
    "squeeze_scrape": {
        "bus": "sfx", "priority": 3, "source": "diegetic",
        "note": "Squeeze scrape (pipe, alley gap): stone and cloth. "
                "Quiet by design — a squeeze is never the loud move.",
    },
}

AMBIENCE_DEEP = {
    # Variation on the S2 bed: the same torn Riverside, heard from
    # inside the market crowd instead of the street.
    "S2_market": {
        "base": "S2",
        "variation": "market crowd murmur + stall awnings in the wind, "
                     "no patrol boots",
        "note": "Ch. 9b market: the S2 bed, heard from inside the crowd.",
    },
    # No historic bed exists for 105 CE; the base is S0 (bright, warm,
    # clean) with the modern layer stripped out.
    "H1_wall_dawn": {
        "base": "S0",
        "variation": "dawn birds + distant market, no engines, no radio, "
                     "no modern layer at all",
        "note": "H1 Luoyang wall at dawn: the S0 bed with everything "
                "modern taken out.",
    },
    # Variation on the A1900 bed: the same early-1900s Chicago, heard
    # from the alley behind the raided flat.
    "A1900_alley": {
        "base": "A1900",
        "variation": "alley drips + a dog + the street heard through a "
                     "wall, no raid noise",
        "note": "A4 alley gap: the A1900 bed, heard from behind the flat.",
    },
}

# VO placeholders for the bark lines in ENCOUNTERS, keyed by beat —
# the same shape as audio.vo_lines(): {beat_id: [{line_id, speaker,
# text, status}]}. Status on every line: placeholder, no recording yet.
VO_DEEP = {
    "J9B.1a": [
        {"line_id": "CE_market_crossing_1", "speaker": "Dylan",
         "text": "Patrol's coming back. Crate — drop it on my mark.",
         "status": "placeholder — no recording yet"},
    ],
    "J13.1": [
        {"line_id": "CE_far_yard_holdout_1", "speaker": "Dylan",
         "text": "On your left — two of them.",
         "status": "placeholder — no recording yet"},
        {"line_id": "CE_far_yard_holdout_2", "speaker": "Josh",
         "text": "Hold the door. Hold the door.",
         "status": "placeholder — no recording yet"},
    ],
    "J15.3": [
        {"line_id": "CE_campus_hall_clear_1", "speaker": "Ava",
         "text": "Hall's clear — go. Now.",
         "status": "placeholder — no recording yet"},
        {"line_id": "CE_campus_hall_clear_2", "speaker": "Ava",
         "text": "Wait. Footsteps. Hold.",
         "status": "placeholder — no recording yet"},
    ],
    "J16.1a": [
        {"line_id": "CE_spider_upper_sweep_1", "speaker": "Charlie",
         "text": "It's looking at the floor. Stay up high.",
         "status": "placeholder — no recording yet"},
    ],
    "T2B.10": [
        {"line_id": "CE_trial2_smoke_hall_1", "speaker": "Tyler",
         "text": "Smoke's thick — I can't see him. Listen for him.",
         "status": "placeholder — no recording yet"},
    ],
}


# ---------------------------------------------------------------------------
# 5. Menu / UI depth.
#
# Chapter select: no new chapters — the chapter list in
# game_state.CHAPTER_MAP does not move. These rules say when each new
# encounter is REPLAYABLE from chapter select: its chapter must be
# unlocked (menus.chapter_unlocked) AND its unlock beat must be in the
# save's finished beats. A locked chapter still shows its number only.
# Journal: 6 new "field note" entries — a NEW tab in the journal viewer
# (WBP_Journal), not a change to the 12 Echoes / 10 Ledger pages / 8
# Rivers journals. Flags are fieldnote_<id>; an unfound note shows "???".
# Accessibility: subtitles for the bark lines, 2 new flash events with
# reduced versions, and difficulty notes for the new encounters.
# ---------------------------------------------------------------------------
CHAPTER_SELECT_DEEP = [
    {"encounter": "CE_market_crossing", "chapter": "9b",
     "unlock_beat": "J9B.1a",
     "note": "Replayable from ch. 9b once J9B.1a is finished."},
    {"encounter": "CE_far_yard_holdout", "chapter": "13",
     "unlock_beat": "J13.1",
     "note": "Replayable from ch. 13 once J13.1 is finished."},
    {"encounter": "CE_campus_hall_clear", "chapter": "15",
     "unlock_beat": "J15.3",
     "note": "Replayable from ch. 15 once J15.3 is finished."},
    {"encounter": "CE_spider_upper_sweep", "chapter": "16",
     "unlock_beat": "J16.1a",
     "note": "Replayable from ch. 16 once J16.1a is finished."},
    {"encounter": "CE_elevator_long_ride", "chapter": "16",
     "unlock_beat": "J16.2",
     "note": "Replayable from ch. 16 once J16.2 is finished."},
    {"encounter": "CE_miami_alley_watch", "chapter": "18",
     "unlock_beat": "J18.3",
     "note": "Replayable from ch. 18 once J18.3 is finished."},
    {"encounter": "CE_trial2_smoke_hall", "chapter": "6b",
     "unlock_beat": "T2B.10",
     "note": "Replayable from ch. 6b once T2B.10 is finished."},
    {"encounter": "CE_trial3_garage_escape", "chapter": "6c",
     "unlock_beat": "T3B.9",
     "note": "Replayable from ch. 6c once T3B.9 is finished."},
    {"encounter": "CE_kyoto_inn_corridor", "chapter": "H3",
     "unlock_beat": "H3B.6",
     "note": "Replayable from the H3 quest once H3B.6 is finished — "
             "historic quests are not in game_state.CHAPTER_MAP, so "
             "this unlocks in the historic director, not chapter select."},
    {"encounter": "CE_chicago_raid_aftermath", "chapter": "A4",
     "unlock_beat": "A4B.2",
     "note": "Replayable from the A4 anchor once A4B.2 is finished — "
             "anchors are not in game_state.CHAPTER_MAP, so this "
             "unlocks in the anchors director, not chapter select."},
]

JOURNAL_DEEP = [
    {"id": "fieldnote_market", "flag": "fieldnote_market",
     "title": "Field note — the market",
     "text": "The market hides you until it doesn't. A crate dropped at "
             "the right second is worth more than a gun.",
     "unlock_beat": "J9B.1a"},
    {"id": "fieldnote_holdout", "flag": "fieldnote_holdout",
     "title": "Field note — holding a door",
     "text": "Sixty seconds is a long time when someone is burning "
             "papers behind you. Ducking is not cowardice. It is the plan.",
     "unlock_beat": "J13.1"},
    {"id": "fieldnote_hall", "flag": "fieldnote_hall",
     "title": "Field note — Ava's calls",
     "text": "Ava says when the hall is clear. You move when she says, "
             "not when you feel brave. That is the whole lesson.",
     "unlock_beat": "J15.3"},
    {"id": "fieldnote_spider", "flag": "fieldnote_spider",
     "title": "Field note — above the beam",
     "text": "The spider searches the floor, never the ceiling. Stay up "
             "high. Hold your breath when the beam comes around.",
     "unlock_beat": "J16.1a"},
    {"id": "fieldnote_smoke", "flag": "fieldnote_smoke",
     "title": "Field note — fire and smoke",
     "text": "In smoke you listen, you don't look. The man you can't see "
             "is the one firing at the sound of you.",
     "unlock_beat": "T2B.10"},
    {"id": "fieldnote_alley", "flag": "fieldnote_alley",
     "title": "Field note — the way out",
     "text": "Every raid misses a way out. The alley gap, the boarded "
             "window, the roof nobody looks at. Find it before you need it.",
     "unlock_beat": "A4B.2"},
]

# Subtitles for the bark lines (speaker name always printed — colour is
# decoration, never information, per accessibility.py).
SUBTITLES_DEEP = [
    {"beat": beat, "speaker": line["speaker"], "text": line["text"]}
    for beat, lines in VO_DEEP.items() for line in lines
]

# Two new flash events, each with a reduced version. Nothing strobes:
# the firelight pulses at 1/s and the beam sweeps slowly; the reduced
# versions remove the pulse / sweep entirely.
FLASH_DEEP = {
    "firelight_pulse": {
        "flash": "flashover firelight pulses at 1 per second (Trial 2 hall)",
        "reduced": "steady warm light, no pulse",
        "max_per_3s": 1,
    },
    "spider_beam_sweep": {
        "flash": "spider laser beam sweeps the hall (ch. 16)",
        "reduced": "a static dim line, no sweep",
        "max_per_3s": 1,
    },
}

# Difficulty notes for the new encounters — what each difficulty changes,
# in the player's words, for the how-to-play / settings screen.
DIFFICULTY_NOTES_DEEP = {
    "CE_market_crossing": {
        "story": "One patrol, slow. The crate always works.",
        "hard": "Two patrols, fast. The crate works once.",
    },
    "CE_far_yard_holdout": {
        "story": "One wave of two, plenty of ammo. Hold the door.",
        "hard": "Two waves, five in total, four rounds in the gun.",
    },
    "CE_spider_upper_sweep": {
        "story": "One beam, 12 seconds a sweep. Breathe easy.",
        "hard": "Two beams crossing, 6 seconds a sweep. Stay high.",
    },
    "CE_elevator_long_ride": {
        "story": "Two short waves. Duck, pick Lab 5, done.",
        "hard": "Four waves and a stall between floors. Duck everything.",
    },
    "CE_trial2_smoke_hall": {
        "story": "One man in the smoke, plenty of ammo.",
        "hard": "Two men, one firing at sound. Move quietly.",
    },
}


# ---------------------------------------------------------------------------
# register() — merge the new tables into the shared systems. Idempotent.
# What it merges (safe dict updates, same keys on re-import):
#     traversal.ROUTES + KINDS   the 7 deep routes + the "squeeze" kind
#     setpieces.PIECES / CAMERA_RAILS   the 5 pieces + 2 rails
#     audio.MUSIC_CUES / SFX_EVENTS / AMBIENCE   the 13 new audio entries
# What it does NOT merge (exact instructions in Docs/systems-deep-plan.md):
#     audio.vo_lines()   is a function, not a dict — it needs a 9th
#                        source loop over VO_DEEP (one line, given in
#                        the plan doc).
#     menus journal      the "field notes" tab is a new tab in
#                        WBP_Journal; menus.journal_pages() needs a
#                        6th section reading JOURNAL_DEEP flags.
#     chapter select     chapter_select_entries() already reads
#                        game_state.CHAPTERS; the encounter rules live
#                        here and are consulted by the replay entry
#                        point (one call, given in the plan doc).
# ---------------------------------------------------------------------------
def register():
    """Merge the Sprint 5 tables into the shared systems. Idempotent."""
    if "squeeze" not in TRV.KINDS:
        TRV.KINDS = TRV.KINDS + NEW_KINDS
    TRV.ROUTES.update(DEEP_ROUTES)
    SP.PIECES.update(DEEP_PIECES)
    SP.CAMERA_RAILS.update(DEEP_CAMERA_RAILS)
    from . import audio as AU
    AU.MUSIC_CUES.update(MUSIC_DEEP)
    AU.SFX_EVENTS.update(SFX_DEEP)
    AU.AMBIENCE.update(AMBIENCE_DEEP)
    AU.VO_DEEP = VO_DEEP
    return {
        "routes": len(DEEP_ROUTES),
        "pieces": len(DEEP_PIECES),
        "rails": len(DEEP_CAMERA_RAILS),
        "music": len(MUSIC_DEEP),
        "sfx": len(SFX_DEEP),
        "ambience": len(AMBIENCE_DEEP),
        "vo_beats": len(VO_DEEP),
    }


# ---------------------------------------------------------------------------
# Validation (offline, no Unreal). validate_systems_deep() returns a list
# of error strings; empty = ok. The standalone validator
# (systems_deep_validate.py) calls it and prints the counts.
# ---------------------------------------------------------------------------
def _in_bounds(pt, bounds):
    mnx, mxx, mny, mxy = bounds[0], bounds[1], bounds[2], bounds[3]
    zmax = bounds[5] if len(bounds) > 5 else 900.0
    return (mnx <= pt[0] <= mxx and mny <= pt[1] <= mxy
            and 0 <= pt[2] <= zmax)


def validate_systems_deep():
    """Offline checks for everything in this module."""
    errors = []
    all_kinds = set(TRV.KINDS) | set(NEW_KINDS)

    # --- no duplicate ids, anywhere in this module ----------------------
    seen = {}
    for table_name, ids in (
            ("encounters", ENCOUNTERS),
            ("routes", DEEP_ROUTES),
            ("pieces", DEEP_PIECES),
            ("rails", DEEP_CAMERA_RAILS),
            ("music", MUSIC_DEEP),
            ("sfx", SFX_DEEP),
            ("ambience", AMBIENCE_DEEP),
            ("journal", {e["id"]: e for e in JOURNAL_DEEP})):
        for i in ids:
            if i in seen:
                errors.append("duplicate id %s in %s and %s" % (i, seen[i], table_name))
            seen[i] = table_name

    # --- no banned brands, anywhere --------------------------------------
    def _check_text(where, text):
        for banned in HUD.BANNED_BRANDS:
            if banned.lower() in text.lower():
                errors.append("%s mentions banned brand %r" % (where, banned))

    def _walk(where, obj):
        if isinstance(obj, str):
            _check_text(where, obj)
        elif isinstance(obj, dict):
            for k, v in obj.items():
                _walk("%s.%s" % (where, k), v)
        elif isinstance(obj, (list, tuple)):
            for i, v in enumerate(obj):
                _walk("%s[%d]" % (where, i), v)

    for name, table in (("ENCOUNTERS", ENCOUNTERS), ("DEEP_ROUTES", DEEP_ROUTES),
                        ("DEEP_PIECES", DEEP_PIECES),
                        ("MUSIC_DEEP", MUSIC_DEEP), ("SFX_DEEP", SFX_DEEP),
                        ("AMBIENCE_DEEP", AMBIENCE_DEEP),
                        ("VO_DEEP", VO_DEEP),
                        ("JOURNAL_DEEP", JOURNAL_DEEP),
                        ("CHAPTER_SELECT_DEEP", CHAPTER_SELECT_DEEP)):
        _walk(name, table)

    # --- combat: every encounter references a real beat on its own map --
    for eid, enc in ENCOUNTERS.items():
        beat = _ALL_BEATS.get(enc["beat"])
        if beat is None:
            errors.append("encounter %s names unknown beat %s" % (eid, enc["beat"]))
            continue
        if beat["map"] != enc["map"]:
            errors.append("encounter %s map %s, beat %s is on %s"
                          % (eid, enc["map"], enc["beat"], beat["map"]))
        if enc["kind"] not in ENCOUNTER_KINDS:
            errors.append("encounter %s kind %s unknown" % (eid, enc["kind"]))
        if enc["shooter"] is not None and enc["shooter"] not in CB.SHOOTERS:
            errors.append("encounter %s shooter %s unknown" % (eid, enc["shooter"]))
        if enc["kind"] in ("firefight", "stealth_to_firefight", "elevator"):
            if not any(enc["waves"][d] for d in DIFFICULTIES):
                errors.append("encounter %s (%s) has no waves" % (eid, enc["kind"]))
        if enc["kind"] == "spider" and enc["spider_sweep"] is None:
            errors.append("encounter %s (spider) has no sweep base" % eid)
        # difficulty monotonicity on the tuned values
        vals = {d: tuned(eid, d) for d in DIFFICULTIES}
        s, m, h = (vals["story"], vals["standard"], vals["hard"])
        if not (s["suspicion_rate"] < m["suspicion_rate"] < h["suspicion_rate"]):
            errors.append("encounter %s suspicion not monotonic: %s"
                          % (eid, [v["suspicion_rate"] for v in (s, m, h)]))
        if not (0 < s["suspicion_rate"] <= 100 and 0 < h["suspicion_rate"] <= 100):
            errors.append("encounter %s suspicion out of range" % eid)
        if not (s["detection_range_cm"] < m["detection_range_cm"]
                < h["detection_range_cm"]):
            errors.append("encounter %s detection range not monotonic" % eid)
        if s["ammo"] is not None and not (s["ammo"] > m["ammo"] > h["ammo"]):
            errors.append("encounter %s ammo not monotonic (story>std>hard): %s"
                          % (eid, [v["ammo"] for v in (s, m, h)]))
        if s["ammo"] is not None and h["ammo"] < 1:
            errors.append("encounter %s hard ammo below 1" % eid)
        if not (s["enemies"] <= m["enemies"] <= h["enemies"]):
            errors.append("encounter %s wave sizes not non-decreasing: %s"
                          % (eid, [v["enemies"] for v in (s, m, h)]))
        if s["spider_sweep_seconds"] is not None and not (
                s["spider_sweep_seconds"] > m["spider_sweep_seconds"]
                > h["spider_sweep_seconds"]):
            errors.append("encounter %s spider sweep not monotonic" % eid)
        # barks must match the VO placeholders for the same beat
        vo_lines = VO_DEEP.get(enc["beat"], [])
        for speaker, text in enc["barks"]:
            if not any(v["speaker"] == speaker and v["text"] == text
                       for v in vo_lines):
                errors.append("encounter %s bark %r has no VO placeholder"
                              % (eid, text))

    # --- traversal: routes in bounds, kinds known, checkpoints sane -----
    for rid, spec in DEEP_ROUTES.items():
        if spec["map"] not in MAP_BOUNDS:
            errors.append("route %s names unknown map %s" % (rid, spec["map"]))
            continue
        bounds = MAP_BOUNDS[spec["map"]]
        nodes = spec["nodes"]
        if len(nodes) < 4:
            errors.append("route %s has only %d nodes" % (rid, len(nodes)))
        if 0 not in spec["checkpoints"]:
            errors.append("route %s has no checkpoint at node 0" % rid)
        for idx in spec["checkpoints"]:
            if not (0 <= idx < len(nodes)):
                errors.append("route %s checkpoint %d out of range" % (rid, idx))
        if spec.get("under_fire"):
            errors.append("route %s sets under_fire — reserved for the girder" % rid)
        if spec.get("hazard") not in (None, "smoke"):
            errors.append("route %s hazard %s unknown" % (rid, spec.get("hazard")))
        for i, (label, pos, kind, cost, dz) in enumerate(nodes):
            if kind not in all_kinds:
                errors.append("route %s node %d kind %s unknown" % (rid, i, kind))
            if not _in_bounds(pos, bounds):
                errors.append("route %s node %d %s outside %s bounds"
                              % (rid, i, label, spec["map"]))
            if not (0 <= cost <= 40):
                errors.append("route %s node %d grip cost %s out of range" % (rid, i, cost))
            if abs(dz) > 600:
                errors.append("route %s node %d height delta %s cm too steep" % (rid, i, dz))
            if i == 0 and dz != 0:
                errors.append("route %s node 0 has a nonzero height delta" % rid)
        # a run completes, and a slip resets to a checkpoint
        run = DeepTraversalRun(rid)
        for _ in range(12):
            _ok, _msg = run.advance()
            if run.done:
                break
        if not run.done:
            errors.append("route %s did not complete in 12 advances" % rid)
        run = DeepTraversalRun(rid)
        run.grip = 1.0
        ok, _msg = run.advance()
        if ok or run.node != 0 or run.grip != TRV.MAX_GRIP:
            errors.append("route %s slip did not reset to checkpoint 0" % rid)
        if spec.get("hazard") == "smoke":
            run = DeepTraversalRun(rid)
            run.tick(60.0)
            if run.grip >= TRV.MAX_GRIP:
                errors.append("route %s smoke hazard did not drain grip" % rid)

    # --- set pieces: real beat + map, valid event kinds, rails in bounds -
    for pid, piece in DEEP_PIECES.items():
        beat = _ALL_BEATS.get(piece["beat"])
        if beat is None:
            errors.append("set piece %s names unknown beat %s" % (pid, piece["beat"]))
            continue
        if beat["map"] != piece["map"]:
            errors.append("set piece %s map %s, beat %s is on %s"
                          % (pid, piece["map"], piece["beat"], beat["map"]))
        prev_t = -1.0
        for ev in piece["events"]:
            t, _label, kind, _detail = ev
            if kind not in SP.EVENT_KINDS:
                errors.append("set piece %s event kind %s unknown" % (pid, kind))
            if t < prev_t:
                errors.append("set piece %s events out of time order" % pid)
            prev_t = t
            if kind == "slowmo":
                factor, seconds = _detail
                if not (0.05 <= factor <= 0.9 and 0 < seconds <= 5.0):
                    errors.append("set piece %s slowmo %s out of range" % (pid, _detail))
            if kind == "camera" and _detail not in set(SP.CAMERA_RAILS) | set(DEEP_CAMERA_RAILS):
                errors.append("set piece %s camera rail %s unknown" % (pid, _detail))
        if len(piece["events"]) < 4:
            errors.append("set piece %s has only %d events" % (pid, len(piece["events"])))
    for rail_id, rail in DEEP_CAMERA_RAILS.items():
        if rail["map"] not in MAP_BOUNDS:
            errors.append("rail %s names unknown map %s" % (rail_id, rail["map"]))
            continue
        bounds = MAP_BOUNDS[rail["map"]]
        for wp in rail["waypoints"]:
            if not _in_bounds(wp, bounds):
                errors.append("rail %s waypoint %s outside %s bounds"
                              % (rail_id, wp, rail["map"]))
        if len(rail["waypoints"]) < 2:
            errors.append("rail %s has fewer than 2 waypoints" % rail_id)

    # --- audio: cues reference real beats, ducking in range, beds real ---
    for cid, cue in MUSIC_DEEP.items():
        for key in ("trigger_beat", "end_beat"):
            if cue[key] not in _ALL_BEATS:
                errors.append("music cue %s %s names unknown beat %s"
                              % (cid, key, cue[key]))
        if cue["trigger_beat"] == cue["end_beat"]:
            errors.append("music cue %s starts and ends on the same beat" % cid)
        for key in ("duck_choice_db", "duck_line_db"):
            if not (-20 <= cue[key] <= 0):
                errors.append("music cue %s %s %s dB out of range" % (cid, key, cue[key]))
        if cue["tempo_bpm"] <= 0 or cue["tempo_bpm"] > 200:
            errors.append("music cue %s tempo %s out of range" % (cid, cue["tempo_bpm"]))
    for sid, sfx in SFX_DEEP.items():
        if sfx["bus"] not in ("sfx", "music", "ambience", "vo"):
            errors.append("sfx %s bus %s unknown" % (sid, sfx["bus"]))
        if not (1 <= sfx["priority"] <= 3):
            errors.append("sfx %s priority %s out of range" % (sid, sfx["priority"]))
    for aid, amb in AMBIENCE_DEEP.items():
        if amb["base"] not in _AMBIENCE_KEYS:
            errors.append("ambience %s base bed %s unknown" % (aid, amb["base"]))

    # --- VO: every placeholder line is a real bark on a real beat -------
    for beat, lines in VO_DEEP.items():
        if beat not in _ALL_BEATS:
            errors.append("VO beat %s does not exist" % beat)
        for line in lines:
            if line["status"] != "placeholder — no recording yet":
                errors.append("VO line %s status is not a placeholder" % line["line_id"])
            if not line["text"]:
                errors.append("VO line %s has no text" % line["line_id"])

    # --- menus: chapter rules reference real chapters / beats ------------
    from . import game_state as GS
    for rule in CHAPTER_SELECT_DEEP:
        if rule["encounter"] not in ENCOUNTERS:
            errors.append("chapter rule names unknown encounter %s" % rule["encounter"])
        if rule["unlock_beat"] not in _ALL_BEATS:
            errors.append("chapter rule names unknown beat %s" % rule["unlock_beat"])
        if rule["chapter"] not in GS.CHAPTER_MAP and rule["chapter"] not in ("H3", "A4"):
            errors.append("chapter rule names unknown chapter %s" % rule["chapter"])
        enc = ENCOUNTERS.get(rule["encounter"])
        if enc and enc["beat"] != rule["unlock_beat"]:
            errors.append("chapter rule for %s unlocks on %s, encounter beat is %s"
                          % (rule["encounter"], rule["unlock_beat"], enc["beat"]))
    flags = [e["flag"] for e in JOURNAL_DEEP]
    if len(flags) != len(set(flags)):
        errors.append("duplicate journal flags")
    for entry in JOURNAL_DEEP:
        if entry["unlock_beat"] not in _ALL_BEATS:
            errors.append("journal %s names unknown beat %s"
                          % (entry["id"], entry["unlock_beat"]))
        if not entry["flag"].startswith("fieldnote_"):
            errors.append("journal %s flag %s does not start with fieldnote_"
                          % (entry["id"], entry["flag"]))

    # --- accessibility: subtitles match VO, flash reduced versions ------
    vo_texts = {(b, l["speaker"], l["text"]) for b, ls in VO_DEEP.items() for l in ls}
    for sub in SUBTITLES_DEEP:
        if (sub["beat"], sub["speaker"], sub["text"]) not in vo_texts:
            errors.append("subtitle for %s has no VO line" % sub["beat"])
    for fid, flash in FLASH_DEEP.items():
        if "no " not in flash["reduced"] and "flash" in flash["reduced"].lower():
            errors.append("flash %s reduced version still describes a flash" % fid)
        if not (1 <= flash["max_per_3s"] <= 3):
            errors.append("flash %s max_per_3s %s out of range" % (fid, flash["max_per_3s"]))
    return errors


# Ambience bed keys, read at import (audio.AMBIENCE is a plain dict).
from . import audio as _AU
_AMBIENCE_KEYS = set(_AU.AMBIENCE.keys())
