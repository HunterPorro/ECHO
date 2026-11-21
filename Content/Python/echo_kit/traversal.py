"""Traversal — Uncharted-style climb / jump / slide / balance routes.

Pure Python director logic, no `unreal` import. The routes are waypoint
data; the runtime (josh_runtime.py) creates a TraversalRun when a
"traversal:" beat starts, and entering the beat's checklist triggers
advances the run one node at a time. D.climb() in the console does the
same thing for a playtester standing at the route.

Design rules (from the design doc's traversal ask):
    - Every route is a list of nodes: (label, (x, y, z), kind, grip_cost,
      height_delta_cm). kind is one of climb / grab / jump / slide /
      balance / shimmy / vault / drop.
    - Grip is a meter, not a death: falling costs grip, and at 0 grip
      the player slips and is reset to the last checkpoint — a retry,
      never a death. Same rule as combat/stealth elsewhere in ECHO.
    - Checkpoints are node indices. Node 0 is always a checkpoint.
    - "Climbing under fire" is a route flag (under_fire): the girder
      on the Severed Line is shot at while Josh crosses it. It drains
      grip faster and the director says so; it does not add a health
      bar or a fail state beyond the slip-and-reset.
    - Routes reuse the Josh maps' bounds (josh_beats.MAP_BOUNDS), so
      the validator can check every node sits inside its map.

LAPTOP STEPS (Blueprint / animation assets this data needs, not
provided here): a climbable-surface tag + mantling animation set for
BP_ThirdPersonCharacter, a ledge-grab Animation Montage, a balance
walk (girder) animation, a slide animation, and ledge/grab volumes
placed on the greybox props (FireEscape, Scaffold, GirderWalk,
StationPlatform in josh_levels.py). Until those exist the routes play
as checklist walks in PIE and the director says so.
"""
import math

KINDS = ("climb", "grab", "jump", "slide", "balance", "shimmy", "vault", "drop")

# map name -> bounds are taken from josh_beats.MAP_BOUNDS at validation
# time, so this module does not duplicate them.

# route id -> {map, under_fire, nodes, checkpoints}
# A node is (label, (x, y, z), kind, grip_cost, height_delta_cm).
# height_delta is the vertical change INTO this node from the previous
# one (0 for the first node). grip_cost is what the move costs out of
# 100 grip. under_fire routes drain +2 grip per second while on them.
ROUTES = {
    "fire_escape_riverside": {
        "map": "L_Josh_Riverside",
        "under_fire": False,
        "note": "Ch. 9b: the fire escape up the back of the ruined school. "
                "The first climb Josh does in S2 — slow, no enemies, it "
                "teaches the grip meter.",
        "nodes": [
            ("base", (-1000, 1500, 120), "climb", 5, 0),
            ("first landing", (-1000, 1500, 300), "grab", 5, 180),
            ("across the gap", (-800, 1500, 300), "jump", 10, 0),
            ("shimmy the rail", (-800, 1700, 300), "shimmy", 10, 0),
            ("second flight", (-600, 1700, 480), "climb", 15, 180),
            ("roof vault", (-600, 1900, 480), "vault", 5, 0),
        ],
        "checkpoints": [0, 3],
    },
    "scaffold_campus": {
        "map": "L_Josh_Campus",
        "under_fire": False,
        "note": "Ch. 13c: the scaffolding on the campus wall, the way "
                "around the guard room without the keycard. Poles and "
                "planks, not a ladder — balance matters.",
        "nodes": [
            ("scaffold base", (750, -200, 120), "climb", 5, 0),
            ("first plank", (750, -200, 300), "grab", 5, 180),
            ("gap to the pole", (1000, -200, 300), "jump", 10, 0),
            ("pole balance", (1250, 0, 300), "balance", 15, 0),
            ("slide the tarp", (1500, 200, 120), "slide", 5, -180),
            ("drop to the hall", (1500, 400, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 3],
    },
    "train_outside": {
        "map": "L_Josh_Riverside",
        "under_fire": False,
        "note": "Ch. 11b (J11B.5): the outside of the moving L-train car "
                "while the line collapses. Hands on the rail, feet on "
                "the coupling — the climb that gets Josh to the girder.",
        "nodes": [
            ("outside rail", (250, -1900, 300), "climb", 5, 0),
            ("grab the roof edge", (500, -1900, 300), "grab", 10, 0),
            ("jump the coupling", (750, -1900, 300), "jump", 10, 0),
            ("drop to the car end", (1000, -1900, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "girder_severed_line": {
        "map": "L_Josh_Riverside",
        "under_fire": True,
        "note": "Ch. 11b (J11B.6): the L-train girder while the line is "
                "being erased. Climbing under fire — the squad shoots "
                "at the girder, grip drains faster, and a slip puts Josh "
                "back at the last checkpoint, not on the street below.",
        "nodes": [
            ("girder start", (1250, -2000, 300), "balance", 10, 0),
            ("grab the cable", (1500, -2000, 300), "grab", 10, 0),
            ("jump the gap", (1750, -2000, 300), "jump", 15, 0),
            ("balance the beam", (2000, -2000, 300), "balance", 15, 0),
            ("drop to the platform", (2000, -2000, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "sewer_pipe": {
        "map": "L_Josh_Sewers",
        "under_fire": False,
        "note": "Ch. 14: the sewer pipe over the flooded stretch. A "
                "shimmy, not a climb — low ceiling, wet hands, slow.",
        "nodes": [
            ("pipe mouth", (0, 0, 120), "shimmy", 5, 0),
            ("hand over hand", (500, 0, 120), "grab", 10, 0),
            ("jump the join", (1000, 0, 120), "jump", 10, 0),
            ("climb the grate", (1500, 0, 150), "climb", 10, 30),
        ],
        "checkpoints": [0, 2],
    },
    "spider_scaffold": {
        "map": "L_Josh_Campus",
        "under_fire": False,
        "note": "Ch. 16 (J16.1a, Sprint 3): the scaffold above the mech "
                "spider's laser sweep in the spider hall. Climb out of "
                "the beam and stay above it — the spider searches the "
                "floor, never the ceiling. Not under fire: the spider "
                "cannot aim up.",
        "nodes": [
            ("scaffold base", (500, -200, 120), "climb", 5, 0),
            ("first plank", (500, -200, 300), "grab", 5, 180),
            ("gap to the rail", (750, -200, 300), "jump", 10, 0),
            ("balance the beam", (1000, 0, 300), "balance", 15, 0),
            ("drop above the spider", (1000, 200, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "rooftop_downtown": {
        "map": "L_Josh_Riverside",
        "under_fire": False,
        "note": "Ch. 13c: the Downtown rooftops, the fast way across the "
                "district when the streets are patrolled. Jumps and a "
                "slide down a billboard back.",
        "nodes": [
            ("school roof", (1500, 1500, 300), "climb", 5, 0),
            ("jump the alley", (1700, 1500, 300), "jump", 10, 0),
            ("climb the billboard", (1900, 1500, 480), "climb", 15, 180),
            ("slide the back", (2100, 1500, 120), "slide", 5, -360),
            ("drop to the street", (2300, 1500, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 2],
    },
    "far_yard_wall": {
        "map": "L_Josh_FAR",
        "under_fire": False,
        "note": "Ch. 12 (combat deepening 2): the FAR yard wall, the "
                "way in before the abduction — over the wall instead "
                "of through the gate, while the yard patrol walks "
                "the fence line.",
        "nodes": [
            ("yard gate", (-1500, -1000, 120), "climb", 5, 0),
            ("first ledge", (-1500, -1000, 300), "grab", 5, 180),
            ("wall top", (-1200, -1000, 300), "jump", 10, 0),
            ("balance the wall", (-900, -800, 300), "balance", 15, 0),
            ("drop to the yard", (-600, -800, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "miami_roof_run": {
        "map": "L_Miami1989",
        "under_fire": False,
        "note": "Ch. 19 (combat deepening 2): the Miami High rooftops "
                "above the hallway run — over the gym roof and down "
                "the awning to the court, the way out that does not "
                "cross the hall.",
        "nodes": [
            ("gym roof", (1500, 500, 300), "climb", 5, 0),
            ("jump the gap", (1750, 500, 300), "jump", 10, 0),
            ("shimmy the ledge", (1750, 750, 300), "shimmy", 10, 0),
            ("slide the awning", (2000, 1000, 120), "slide", 5, -180),
            ("drop to the court", (2250, 1000, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 2],
    },
    "campus_roof_escape": {
        "map": "L_Josh_Campus",
        "under_fire": False,
        "note": "Ch. 17 (combat deepening 2): the campus roof escape "
                "after the confrontation — over the hall roof and "
                "down to the quad, while the guard patrol sweeps the "
                "hall below.",
        "nodes": [
            ("hall roof", (2000, 500, 300), "climb", 5, 0),
            ("grab the gutter", (2000, 750, 300), "grab", 5, 0),
            ("jump the stairwell", (2250, 750, 300), "jump", 10, 0),
            ("balance the beam", (2500, 1000, 300), "balance", 15, 0),
            ("drop to the quad", (2500, 1250, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    # ---- Sprint 5 (traversal + puzzles deepening): 6 new routes ----
    "school_fire_escape": {
        "map": "L_Josh_Riverside",
        "under_fire": False,
        "note": "Ch. 7 (J07.1a area): the ruined school's fire escape "
                "on arrival — the first climb of the Josh arc, before "
                "the bombs start falling. Teaches the grip meter early, "
                "with no enemies and no fire.",
        "nodes": [
            ("school base", (1500, 1200, 120), "climb", 5, 0),
            ("first landing", (1500, 1200, 300), "grab", 5, 180),
            ("jump the gap", (1700, 1200, 300), "jump", 10, 0),
            ("shimmy the rail", (1700, 1400, 300), "shimmy", 10, 0),
            ("second flight", (1900, 1400, 480), "climb", 15, 180),
            ("roof vault", (1900, 1600, 480), "vault", 5, 0),
        ],
        "checkpoints": [0, 3],
    },
    "hub_alley_climb": {
        "map": "L_Josh_Riverside",
        "under_fire": False,
        "note": "Ch. 9b: the alley behind the bodega, the hub's "
                "everyday climb — over the back wall and down into "
                "the yard, the way the kids take when the street is "
                "watched. No enemies; the patrol walks the front.",
        "nodes": [
            ("alley base", (-1800, 800, 120), "climb", 5, 0),
            ("first ledge", (-1800, 800, 300), "grab", 5, 180),
            ("jump the gap", (-1600, 800, 300), "jump", 10, 0),
            ("balance the beam", (-1400, 1000, 300), "balance", 15, 0),
            ("drop to the yard", (-1200, 1000, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "campus_lab_ducts": {
        "map": "L_Josh_Campus",
        "under_fire": False,
        "note": "Ch. 15: the campus lab's vent ducts, above the guard "
                "room — the way to the keycard roof without crossing "
                "the hall Ava is watching. A shimmy, not a climb: low "
                "ceiling, dusty hands, slow.",
        "nodes": [
            ("duct mouth", (0, 0, 120), "shimmy", 5, 0),
            ("climb the vent", (0, 200, 300), "climb", 10, 180),
            ("grab the rail", (200, 200, 300), "grab", 5, 0),
            ("balance the duct", (400, 400, 300), "balance", 15, 0),
            ("drop to the roof", (600, 400, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
    "far_barn_loft": {
        "map": "L_Josh_FAR",
        "under_fire": False,
        "note": "Ch. 13: the FAR barn loft, the lookout over the yard "
                "— up the barn wall and across the beam, the quiet way "
                "to see the whole yard before the recruitment talk.",
        "nodes": [
            ("barn door", (-1000, -500, 120), "climb", 5, 0),
            ("loft ledge", (-1000, -500, 300), "grab", 5, 180),
            ("jump the beam", (-800, -500, 300), "jump", 10, 0),
            ("balance the beam", (-600, -300, 300), "balance", 15, 0),
            ("slide the hay", (-400, -300, 120), "slide", 5, -180),
            ("drop to the floor", (-400, -100, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 3],
    },
    "miami_bleacher_run": {
        "map": "L_Miami1989",
        "under_fire": False,
        "note": "Ch. 18: the Miami High bleachers and the scoreboard — "
                "over the top row and down to the court, the way across "
                "the gym that does not cross the hall or the cashier.",
        "nodes": [
            ("bleacher base", (1000, 500, 120), "climb", 5, 0),
            ("first row", (1000, 500, 300), "grab", 5, 180),
            ("jump the aisle", (1200, 500, 300), "jump", 10, 0),
            ("balance the top row", (1400, 700, 300), "balance", 15, 0),
            ("slide the scoreboard", (1600, 900, 120), "slide", 5, -180),
            ("drop to the court", (1800, 900, 120), "drop", 0, 0),
        ],
        "checkpoints": [0, 2],
    },
    "gala_catwalk": {
        "map": "L_Prologue_Gala",
        "under_fire": False,
        "note": "Ch. E: the gala catwalk above the stage — up the stage "
                "wing and across the lights, the way to see the whole "
                "room from above before the speech, ten years later.",
        "nodes": [
            ("stage wing", (0, 0, 120), "climb", 5, 0),
            ("catwalk ladder", (0, 0, 300), "grab", 5, 180),
            ("balance the catwalk", (500, 0, 300), "balance", 15, 0),
            ("shimmy the light bar", (500, 300, 300), "shimmy", 10, 0),
            ("drop to the balcony", (1000, 300, 120), "drop", 0, -180),
        ],
        "checkpoints": [0, 2],
    },
}

MAX_GRIP = 100.0
UNDER_FIRE_DRAIN_PER_SEC = 2.0


def route_for_beat(beat_id):
    """Traversal route id named in a beat's mechanic, or None."""
    # The mechanic strings live in josh_beats.py, e.g.
    # "traversal: climb the outside of the car — route girder_severed_line".
    from . import josh_beats as JB
    b = JB.beat(beat_id)
    if b is None:
        return None
    mech = b.get("mechanic", "")
    if not mech.startswith("traversal:"):
        return None
    for rid in ROUTES:
        if rid in mech:
            return rid
    return None


class TraversalRun:
    """One attempt at one route. Pure: advance / slip / status."""

    def __init__(self, route_id):
        if route_id not in ROUTES:
            raise ValueError("unknown traversal route %s" % route_id)
        self.route_id = route_id
        self.route = ROUTES[route_id]
        self.node = 0
        self.grip = MAX_GRIP
        self.slips = 0
        self.done = False

    def current(self):
        return self.route["nodes"][self.node]

    def last_checkpoint(self):
        done = [c for c in self.route["checkpoints"] if c <= self.node]
        return max(done) if done else 0

    def advance(self):
        """Move to the next node. Returns (ok, message)."""
        if self.done:
            return False, "route already complete"
        nxt = self.node + 1
        if nxt >= len(self.route["nodes"]):
            self.done = True
            return True, "route complete: %s" % self.route_id
        _label, _pos, _kind, cost, _dz = self.route["nodes"][nxt]
        self.grip -= cost
        if self.grip <= 0:
            return self.slip()
        self.node = nxt
        return True, "node %d/%d: %s (%s, grip %.0f)" % (
            self.node + 1, len(self.route["nodes"]),
            self.route["nodes"][self.node][0],
            self.route["nodes"][self.node][2], self.grip)

    def tick(self, dt):
        """Grip drain while climbing under fire. Returns nothing."""
        if self.done or not self.route["under_fire"]:
            return
        self.grip -= UNDER_FIRE_DRAIN_PER_SEC * float(dt)
        if self.grip <= 0:
            self.slip()

    def slip(self):
        """Grip ran out: reset to the last checkpoint, grip refilled."""
        self.slips += 1
        self.node = self.last_checkpoint()
        self.grip = MAX_GRIP
        return False, "SLIPPED — back to checkpoint %d (%s), grip refilled" % (
            self.node + 1, self.route["nodes"][self.node][0])

    def status(self):
        label, _pos, kind, _c, _dz = self.current()
        return "%s: node %d/%d (%s, %s), grip %.0f, slips %d%s" % (
            self.route_id, self.node + 1, len(self.route["nodes"]),
            label, kind, self.grip, self.slips,
            ", UNDER FIRE" if self.route["under_fire"] else "")


def route_length(route_id):
    """Total horizontal length of a route, in cm (for pacing notes)."""
    nodes = ROUTES[route_id]["nodes"]
    total = 0.0
    for a, b in zip(nodes, nodes[1:]):
        total += math.sqrt((b[1][0] - a[1][0]) ** 2 + (b[1][1] - a[1][1]) ** 2)
    return total


def validate_traversal():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    from . import josh_beats as JB
    errors = []
    for rid, spec in ROUTES.items():
        if spec["map"] not in JB.MAP_BOUNDS:
            errors.append("traversal route %s names unknown map %s" % (rid, spec["map"]))
            continue
        bounds = JB.MAP_BOUNDS[spec["map"]][:4]
        nodes = spec["nodes"]
        if len(nodes) < 4:
            errors.append("traversal route %s has only %d nodes" % (rid, len(nodes)))
        if 0 not in spec["checkpoints"]:
            errors.append("traversal route %s has no checkpoint at node 0" % rid)
        for idx in spec["checkpoints"]:
            if not (0 <= idx < len(nodes)):
                errors.append("traversal route %s checkpoint %d out of range" % (rid, idx))
        for i, (label, pos, kind, cost, dz) in enumerate(nodes):
            if kind not in KINDS:
                errors.append("traversal %s node %d kind %s unknown" % (rid, i, kind))
            if not (bounds[0] <= pos[0] <= bounds[1] and bounds[2] <= pos[1] <= bounds[3]):
                errors.append("traversal %s node %d %s outside %s bounds" % (rid, i, label, spec["map"]))
            if not (0 <= pos[2] <= 900):
                errors.append("traversal %s node %d z %.0f out of range" % (rid, i, pos[2]))
            if not (0 <= cost <= 40):
                errors.append("traversal %s node %d grip cost %s out of range" % (rid, i, cost))
            if abs(dz) > 600:
                errors.append("traversal %s node %d height delta %s cm too steep" % (rid, i, dz))
            if i == 0 and dz != 0:
                errors.append("traversal %s node 0 has a nonzero height delta" % rid)
        if spec["under_fire"] and rid != "girder_severed_line":
            errors.append("traversal route %s is under fire but is not the girder" % rid)
    # every "traversal:" beat in josh_beats names a real route
    for b in JB.BEATS:
        if b["mechanic"].startswith("traversal:"):
            rid = route_for_beat(b["id"])
            if rid is None:
                errors.append("beat %s names no traversal route" % b["id"])
            elif ROUTES[rid]["map"] != b["map"]:
                errors.append("beat %s route %s is on %s, beat is on %s"
                              % (b["id"], rid, ROUTES[rid]["map"], b["map"]))
    # a run completes, and a slip resets to a checkpoint
    run = TraversalRun("girder_severed_line")
    for _ in range(10):
        ok, _msg = run.advance()
        if run.done:
            break
    if not run.done:
        errors.append("girder run did not complete in 10 advances")
    run = TraversalRun("fire_escape_riverside")
    run.grip = 1.0
    ok, msg = run.advance()
    if ok or run.node != 0 or run.grip != MAX_GRIP:
        errors.append("slip did not reset to checkpoint 0 with full grip: %s" % msg)
    if run.slips != 1:
        errors.append("slip was not counted")
    return errors
