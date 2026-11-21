"""NPC AI / behaviour — pure logic, no `unreal` import.

Before this pass the NPCs had movement (patrols.py: Patrol / Follow /
Escort) and the player had stealth (combat.py: Detection, sight cones,
noise), but nothing decided what an NPC *does* when it sees, hears, or
loses the player. This module is that decision layer, as pure data +
state machines the directors can run offline and the validator can
simulate end to end.

    GuardBrain     a guard / operative / officer: patrol -> suspicious
                   -> alerted -> hunting -> searching -> returning.
                   Built on combat.Detection (suspicion 45%/s base);
                   the brain owns the state, the director owns the
                   line of sight (it passes `seen` in, as combat does).
    CompanionBrain Dylan / Charlie / Ava / the F.A.R. leader: follow,
                   wait, hide, cover, and the scripted context actions
                   (Dylan's foot in the door, Charlie's distraction,
                   Ava on the cameras).
    CivilianBrain  everyone else in Lakemont: what a crowd does when
                   the world changes — flee gunfire, hide from a raid,
                   march in a protest, queue at a ration line, shelter
                   from a ripple. Plus Crowd, the group version.
    SquadTactics   a Death Squad fireteam (3-4): point / flank /
                   suppress / cover roles, flank when the player sits
                   in cover, suppress to pin (not to kill), retreat
                   when out of ammo or outnumbered, breach-and-clear
                   as a fixed sequence (ch. 8, ch. 13).

What still needs the laptop (Blueprint / asset), stated plainly:
    - State Trees / AI perception (AISense_Sight + AISense_Hearing)
      per archetype — NPC_AI_BLUEPRINTS lists them. GuardBrain.step()
      takes a `seen` boolean the perception system computes; this
      module does the state, not the sensing.
    - a weapon Blueprint + firing animation for the squad's suppress
      orders (combat.py already owns the numbers).
    - Mass AI crowd profiles per timeline state (design doc ch. 11.2)
      — Crowd is the behaviour spec for them, not the crowd itself.
    - dynamic NavMesh / nav invokers so routes update when walls
      appear (design doc ch. 11.2). The brains move in straight lines
      toward waypoints; the editor's nav system owns the path.
"""
import math

from . import combat as CB
from . import patrols as PT

# --- archetype profiles -----------------------------------------------------
# speed cm/s, sight range cm, sight half-angle deg, hearing radius cm,
# suspicion rate %/s (multiplies combat.SUSPICION_RATE via the difficulty
# multipliers in accessibility.py — the base here is the Standard value),
# search_seconds: how long a guard searches after losing the player.
# used_by: patrol specs in patrols.PATROLS that play this archetype.
ARCHETYPES = {
    "officer": {"label": "Beat cop (Trial 1)", "speed": 120.0, "sight_range": 2000.0,
                "sight_half_angle": 55.0, "hearing_radius": 1200.0,
                "suspicion_rate": 45.0, "search_seconds": 20.0,
                "used_by": ["hub_wall_patrol"]},
    "guard": {"label": "Rivers Industries guard", "speed": 150.0, "sight_range": 1800.0,
              "sight_half_angle": 55.0, "hearing_radius": 1500.0,
              "suspicion_rate": 45.0, "search_seconds": 25.0,
              "used_by": ["josh_guard_campus"]},
    "squad": {"label": "Death Squad operative", "speed": 220.0, "sight_range": 2500.0,
              "sight_half_angle": 60.0, "hearing_radius": 2000.0,
              "suspicion_rate": 60.0, "search_seconds": 30.0,
              "used_by": ["squad_chicago", "squad_robbery", "convoy_escort",
                          "josh_squad_riverside"]},
    "civilian": {"label": "Lakemont civilian", "speed": 140.0, "sight_range": 1200.0,
                 "sight_half_angle": 90.0, "hearing_radius": 1500.0,
                 "suspicion_rate": 0.0, "search_seconds": 0.0,
                 "used_by": ["hub_protester1", "hub_far_contact"]},
    "companion": {"label": "Companion (Dylan / Charlie / Ava / F.A.R. leader)",
                  "speed": 220.0, "sight_range": 1500.0, "sight_half_angle": 90.0,
                  "hearing_radius": 1500.0, "suspicion_rate": 0.0,
                  "search_seconds": 0.0,
                  "used_by": ["josh_dylan", "josh_charlie", "josh_ava", "josh_far_leader"]},
}

# Difficulty multipliers on the suspicion rate, mirroring
# accessibility.py (story 0.6 / standard 1.0 / hard 1.4) — the values
# live here so this module stays importable on its own.
DIFFICULTY_SUSPICION = {"story": 0.6, "standard": 1.0, "hard": 1.4}

GUARD_STATES = ("patrol", "suspicious", "alerted", "hunting", "searching", "returning")
# Legal transitions (the validator walks them all in simulation).
GUARD_TRANSITIONS = {
    # "hunting" is reachable from every state: 100% suspicion (a
    # gunshot next to the guard, a noise spike) is an emergency, not
    # a gradual climb.
    "patrol": ("suspicious", "alerted", "hunting"),
    "suspicious": ("patrol", "alerted", "hunting"),
    "alerted": ("hunting", "searching", "patrol"),
    "hunting": ("searching", "alerted"),
    "searching": ("hunting", "returning"),
    "returning": ("patrol", "suspicious", "alerted", "hunting"),
}


def _dist(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def _toward(pos, target, step):
    d = _dist(pos, target)
    if d <= step or d == 0:
        return tuple(target), True
    k = step / d
    return (pos[0] + (target[0] - pos[0]) * k,
            pos[1] + (target[1] - pos[1]) * k,
            pos[2] + (target[2] - pos[2]) * k), False


# --- GuardBrain --------------------------------------------------------------
class GuardBrain:
    """One guard's behaviour. Pure.

    `post` is where the guard returns to; `waypoints` is the patrol
    route (a patrols.Patrol under the hood). The director calls
    step(dt, seen, noise, player_pos) every tick:
        seen   the perception system says the player is visible
        noise  a noise event this tick (0-100, combat.NOISE_* values)
        player_pos  (x, y, z) — only used once the guard is hunting
    Returns (state, action, pos). The guard never kills the player
    outright: 100% suspicion starts a hunt, and a hunt that catches
    the player resets the beat to its checkpoint (combat.py's rule).
    """

    def __init__(self, archetype, post, waypoints=None, difficulty="standard"):
        if archetype not in ARCHETYPES:
            raise ValueError("unknown NPC archetype %r" % archetype)
        if difficulty not in DIFFICULTY_SUSPICION:
            raise ValueError("unknown difficulty %r" % difficulty)
        self.archetype = archetype
        self.profile = ARCHETYPES[archetype]
        self.post = tuple(post)
        self.pos = tuple(post)
        self.patrol = PT.Patrol(waypoints or [post, (post[0] + 200, post[1], post[2])],
                                mode="loop", speed=self.profile["speed"], pause=1.0)
        self.patrol.pos = tuple(post)
        self.detection = CB.Detection()
        self.detection_rate = self.profile["suspicion_rate"] / CB.SUSPICION_RATE \
            * DIFFICULTY_SUSPICION[difficulty]
        self.state = "patrol"
        self.last_known = None
        self.search_t = 0.0
        self.search_points = []
        self.search_idx = 0

    def _set(self, state):
        if state != self.state:
            if state not in GUARD_TRANSITIONS.get(self.state, ()):
                raise ValueError("illegal guard transition %s -> %s"
                                 % (self.state, state))
            self.state = state
        return self.state

    def step(self, dt, seen, noise=0.0, player_pos=None):
        dt = max(0.0, float(dt))
        # Suspicion runs on the brain's own rate (the Detection object
        # runs at 45%/s, so scale the time it sees).
        if seen:
            self.detection.step(dt * self.detection_rate, True)
        else:
            self.detection.step(dt, False)
        if noise:
            self.detection.noise(float(noise))
            if player_pos is not None and self.state in ("patrol", "returning"):
                self.last_known = tuple(player_pos)
                self._set("suspicious")
        sus = self.detection.suspicion
        if sus >= 100.0:
            self._set("hunting")
            if player_pos is not None:
                self.last_known = tuple(player_pos)
        elif sus >= 60.0 and self.state in ("patrol", "suspicious", "returning"):
            self._set("alerted")
        elif sus >= 30.0 and self.state == "patrol":
            self._set("suspicious")
        elif sus < 30.0 and self.state == "suspicious":
            self._set("patrol")

        if self.state == "patrol":
            self.pos, _s = self.patrol.step(dt)
            return self.state, "patrolling", self.pos
        if self.state in ("suspicious", "alerted"):
            # Walk toward the last known position (or the noise) and look.
            target = self.last_known or self.pos
            self.pos, _a = _toward(self.pos, target, self.profile["speed"] * dt)
            if seen:
                return self.state, "investigating — eyes on you", self.pos
            return self.state, "investigating", self.pos
        if self.state == "hunting":
            if seen and player_pos is not None:
                self.last_known = tuple(player_pos)
                self.pos, _a = _toward(self.pos, player_pos,
                                       self.profile["speed"] * 1.2 * dt)
                return self.state, "chasing", self.pos
            # Lost sight mid-hunt: search where you last saw them.
            self.search_t = self.profile["search_seconds"]
            centre = self.last_known or self.pos
            self.search_points = [(centre[0] + dx, centre[1] + dy, centre[2])
                                  for dx, dy in ((300, 0), (0, 300), (-300, 0), (0, -300))]
            self.search_idx = 0
            self._set("searching")
            return self.state, "lost you — searching", self.pos
        if self.state == "searching":
            if seen:
                self._set("hunting")
                return self.state, "found you again", self.pos
            self.search_t -= dt
            if self.search_t <= 0:
                self._set("returning")
                return self.state, "giving up — returning to post", self.pos
            target = self.search_points[self.search_idx]
            self.pos, arrived = _toward(self.pos, target, self.profile["speed"] * dt)
            if arrived:
                self.search_idx = (self.search_idx + 1) % len(self.search_points)
            return self.state, "searching (%.0fs left)" % max(0.0, self.search_t), self.pos
        # returning
        self.pos, arrived = _toward(self.pos, self.post, self.profile["speed"] * dt)
        if arrived:
            self.detection.reset()
            self.patrol.pos = self.pos
            self._set("patrol")
            return self.state, "back on patrol", self.pos
        return self.state, "returning to post", self.pos


# --- CompanionBrain ------------------------------------------------------------
# Context actions, from the script / design doc ch. 7: Dylan's foot in
# the door (ch. 14/15), Charlie's distraction (ch. 18, the cashier),
# Ava on the cameras (ch. 15, overwatch).
CONTEXT_ACTIONS = {
    "dylan_door": {"who": "Dylan", "seconds": 10.0,
                   "line": "Dylan wedges his foot in the door. It holds."},
    "charlie_distract": {"who": "Charlie", "seconds": 15.0,
                         "line": "Charlie talks. Everybody looks at Charlie. Nobody looks at you."},
    "ava_overwatch": {"who": "Ava", "seconds": 0.0,
                      "line": "Ava on comms: two guards, left hall. Now."},
    "far_cover": {"who": "F.A.R. leader", "seconds": 0.0,
                  "line": "The F.A.R. leader covers the door. Go."},
}
COMPANION_ORDERS = ("follow", "wait", "hide", "distract", "door")


class CompanionBrain:
    """A companion's behaviour. Pure.

    Orders: follow (walk to the player, stop inside stop_dist),
    wait (stay), hide (stay + crouch — the director hides the actor),
    distract (play a context action for its seconds), door (Dylan's
    foot in the door). `update(dt, npc_pos, player_pos, order)` returns
    (pos, status). A companion never fights alone: if the player is
    down / the beat resets, the companion resets with them.
    """

    def __init__(self, who, speed=220.0, stop_dist=300.0):
        if who not in ("Dylan", "Charlie", "Ava", "F.A.R. leader"):
            raise ValueError("unknown companion %r" % who)
        self.who = who
        self.follow = PT.Follow(speed=speed, stop_dist=stop_dist)
        self.action_t = 0.0
        self.action = None

    def update(self, dt, npc_pos, player_pos, order="follow"):
        dt = max(0.0, float(dt))
        if order not in COMPANION_ORDERS:
            raise ValueError("unknown companion order %r" % order)
        if self.action is not None:
            self.action_t -= dt
            if self.action_t <= 0:
                done = self.action
                self.action = None
                return tuple(npc_pos), "%s done" % done
            return tuple(npc_pos), "doing %s (%.0fs)" % (self.action, max(0.0, self.action_t))
        if order == "wait":
            return tuple(npc_pos), "waiting"
        if order == "hide":
            return tuple(npc_pos), "hidden"
        if order == "distract":
            key = {"Charlie": "charlie_distract", "Dylan": "dylan_door",
                   "Ava": "ava_overwatch", "F.A.R. leader": "far_cover"}[self.who]
            self.action = key
            self.action_t = CONTEXT_ACTIONS[key]["seconds"]
            if self.action_t <= 0:
                self.action = None
                return tuple(npc_pos), CONTEXT_ACTIONS[key]["line"]
            return tuple(npc_pos), CONTEXT_ACTIONS[key]["line"]
        if order == "door":
            self.action = "dylan_door"
            self.action_t = CONTEXT_ACTIONS["dylan_door"]["seconds"]
            return tuple(npc_pos), CONTEXT_ACTIONS["dylan_door"]["line"]
        pos, status = self.follow.update(dt, npc_pos, player_pos)
        return pos, status


# --- CivilianBrain + Crowd ------------------------------------------------------
# What a civilian does when the world changes. The event is the story;
# the action is the behaviour. A civilian never attacks the player.
CIVILIAN_REACTIONS = {
    ("gunfire", "S2"): "flee", ("gunfire", "S3"): "flee", ("gunfire", "S4"): "flee",
    ("gunfire", "S0"): "hide", ("gunfire", "S1"): "hide", ("gunfire", "S5"): "hide",
    ("alarm", "S3"): "hide", ("alarm", "S4"): "hide", ("alarm", "S2"): "flee",
    ("ripple", "S2"): "shelter", ("ripple", "S3a"): "shelter", ("ripple", "S2a"): "shelter",
    ("protest", "S3"): "march", ("protest", "S3a"): "march",
    ("curfew", "S3"): "queue", ("curfew", "S4"): "queue",
    ("celebration", "S5"): "cheer", ("celebration", "S1"): "cheer",
}
CROWD_MOODS = ("calm", "scared", "marching", "queuing", "sheltering", "cheering")


class CivilianBrain:
    """One civilian's reaction. Pure: react(event, state) -> action."""

    def react(self, event, state_sid):
        return CIVILIAN_REACTIONS.get((event, state_sid), "carry_on")


class Crowd:
    """A group of civilians with one mood. Pure.

    `flee_from(pos)` moves the crowd's centre away from the threat;
    `disperse()` scatters it (the crowd is gone — used after a
    crackdown); `set_mood()` is the director's call when the story
    changes the street. A crowd of 0 is gone.
    """

    def __init__(self, size, centre, mood="calm"):
        if mood not in CROWD_MOODS:
            raise ValueError("unknown crowd mood %r" % mood)
        self.size = int(size)
        self.centre = tuple(centre)
        self.mood = mood

    def set_mood(self, mood):
        if mood not in CROWD_MOODS:
            raise ValueError("unknown crowd mood %r" % mood)
        self.mood = mood
        return self.mood

    def flee_from(self, threat_pos, distance=600.0):
        dx = self.centre[0] - threat_pos[0]
        dy = self.centre[1] - threat_pos[1]
        d = math.sqrt(dx * dx + dy * dy)
        if d == 0.0:
            # the threat is on top of the crowd: run in a fixed
            # direction (+x) rather than standing still.
            dx, dy, d = 1.0, 0.0, 1.0
        self.centre = (self.centre[0] + dx / d * distance,
                       self.centre[1] + dy / d * distance, self.centre[2])
        self.mood = "scared"
        return self.centre

    def disperse(self):
        self.size = 0
        self.mood = "calm"
        return 0


# --- SquadTactics ---------------------------------------------------------------
SQUAD_ROLES = ("point", "flank", "suppress", "cover")
# Breach-and-clear, ch. 8 (Chicago) and ch. 13 (the warehouse): a fixed
# sequence, never improvised — the squad does the same drill every time.
BREACH_STEPS = ["stack on the door", "breach (flash)", "clear left",
                "clear right", "room clear", "hold the exit"]


class SquadTactics:
    """A Death Squad fireteam's orders. Pure.

    `update(player_in_cover_s, player_visible, ammo, outnumbered)`:
    the flank order fires when the player has sat in cover for 5 s;
    suppress fires while the player is visible and the squad has ammo;
    retreat fires when the squad is out of ammo or outnumbered and
    hurt. Suppression pins — it does not aim to kill (combat.py's
    hit_chance with target_in_cover=True is the number the editor
    rolls). `breach()` walks the fixed breach sequence.
    """

    def __init__(self, size=4):
        if size not in (3, 4):
            raise ValueError("a fireteam is 3 or 4, got %d" % size)
        self.size = size
        self.roles = (["point", "flank", "suppress", "cover"] if size == 4
                      else ["point", "flank", "suppress"])
        self.breach_idx = 0
        self.orders = {r: "hold" for r in self.roles}

    def update(self, player_in_cover_s, player_visible, ammo, outnumbered=False,
               squad_hurt=False):
        if ammo <= 0 or (outnumbered and squad_hurt):
            self.orders = {r: "retreat" for r in self.roles}
            return dict(self.orders), "retreat — out of ammo or outnumbered"
        if player_in_cover_s >= 5.0:
            self.orders = {"point": "hold", "flank": "flank",
                           "suppress": "suppress", "cover": "cover"}
            if self.size == 3:
                self.orders.pop("cover", None)
            return dict(self.orders), "flank — you sat in cover too long"
        if player_visible:
            self.orders = {r: ("suppress" if r == "suppress" else "advance")
                           for r in self.roles}
            return dict(self.orders), "suppress — pin them down"
        self.orders = {r: "advance" for r in self.roles}
        return dict(self.orders), "advance — sweep the room"

    def breach(self):
        """Next step of the fixed breach sequence, or None when done."""
        if self.breach_idx >= len(BREACH_STEPS):
            return None
        step = BREACH_STEPS[self.breach_idx]
        self.breach_idx += 1
        return step

    def reset_breach(self):
        self.breach_idx = 0


# --- laptop Blueprint list -------------------------------------------------------
NPC_AI_BLUEPRINTS = [
    {"name": "BP_NPC_Guard", "kind": "AI Controller + State Tree",
     "tree": "ST_NPC_Guard", "senses": "AISense_Sight + AISense_Hearing",
     "brain": "GuardBrain (guard / officer)", "laptop": "Build from GuardBrain states; perception feeds `seen`."},
    {"name": "BP_NPC_Squad", "kind": "AI Controller + State Tree",
     "tree": "ST_NPC_Squad", "senses": "AISense_Sight + AISense_Hearing",
     "brain": "SquadTactics + GuardBrain (squad)", "laptop": "Roles are the squad's blackboard keys."},
    {"name": "BP_NPC_Civilian", "kind": "AI Controller + State Tree",
     "tree": "ST_NPC_Civilian", "senses": "AISense_Hearing",
     "brain": "CivilianBrain + Crowd", "laptop": "Mass AI crowd profiles per state (design doc ch. 11.2)."},
    {"name": "BP_NPC_Companion", "kind": "AI Controller + Behaviour Tree",
     "tree": "BT_Companion", "senses": "AISense_Sight",
     "brain": "CompanionBrain", "laptop": "Follow / wait / hide orders are blackboard keys; context actions are tasks."},
]


def validate_npc_ai():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # profiles: positive numbers, used_by names real patrols.
    for name, p in ARCHETYPES.items():
        for key in ("speed", "sight_range", "sight_half_angle", "hearing_radius",
                    "search_seconds"):
            if p[key] < 0:
                errors.append("archetype %s has negative %s" % (name, key))
        if p["speed"] <= 0 and name != "civilian":
            errors.append("archetype %s cannot move" % name)
        for patrol in p["used_by"]:
            if patrol not in PT.PATROLS:
                errors.append("archetype %s used_by unknown patrol %s" % (name, patrol))
    for d, m in DIFFICULTY_SUSPICION.items():
        if not (0 < m <= 2.0):
            errors.append("difficulty %s suspicion multiplier %s out of range" % (d, m))
    if not (DIFFICULTY_SUSPICION["story"] < DIFFICULTY_SUSPICION["standard"]
            < DIFFICULTY_SUSPICION["hard"]):
        errors.append("difficulty suspicion multipliers do not order story < standard < hard")
    # transitions: every state has at least one way out, every listed
    # transition is between known states.
    for state, outs in GUARD_TRANSITIONS.items():
        if state not in GUARD_STATES:
            errors.append("transition table names unknown state %s" % state)
        if not outs:
            errors.append("guard state %s has no way out" % state)
        for o in outs:
            if o not in GUARD_STATES:
                errors.append("transition %s -> %s names an unknown state" % (state, o))
    # full guard simulation: patrol -> seen -> hunting -> lost ->
    # searching -> returning -> patrol. The brain must walk the whole
    # loop without an illegal transition.
    g = GuardBrain("guard", (0, 0, 120), waypoints=[(0, 0, 120), (500, 0, 120)])
    seen_states = []
    for _ in range(30):  # 3 s seen at 45%/s -> 100% -> hunting
        state, _a, _p = g.step(0.1, True, player_pos=(200, 0, 120))
        seen_states.append(state)
    if "hunting" not in seen_states:
        errors.append("guard never hunted after 3 s seen (states: %s)" % seen_states[-3:])
    if g.state != "hunting":
        errors.append("guard state after 3 s seen is %s, expected hunting" % g.state)
    for _ in range(400):  # 40 s unseen: search (25 s) expires -> returning -> patrol
        state, _a, _p = g.step(0.1, False)
        if state == "patrol":
            break
    else:
        errors.append("guard never returned to patrol (state %s)" % g.state)
    if g.state != "patrol":
        errors.append("guard did not end on patrol after the full loop")
    # a noise event makes a patrolling guard suspicious.
    g2 = GuardBrain("officer", (0, 0, 120))
    state, _a, _p = g2.step(0.1, False, noise=CB.NOISE_GLASS, player_pos=(300, 0, 120))
    if state not in ("suspicious", "alerted"):
        errors.append("glass noise did not make the officer suspicious (state %s)" % state)
    # companions: follow reaches the player, wait stays, hide stays,
    # distract plays the right action for the right person.
    c = CompanionBrain("Dylan")
    pos = (0, 0, 0)
    for _ in range(200):
        pos, status = c.update(0.1, pos, (1000, 0, 0), "follow")
        if status == "waiting":
            break
    else:
        errors.append("companion follow never reached the player")
    _p, status = c.update(0.1, pos, (1000, 0, 0), "wait")
    if status != "waiting":
        errors.append("companion wait did not wait")
    _p, status = c.update(0.1, pos, (1000, 0, 0), "hide")
    if status != "hidden":
        errors.append("companion hide did not hide")
    c2 = CompanionBrain("Charlie")
    _p, status = c2.update(0.1, (0, 0, 0), (1000, 0, 0), "distract")
    if "Charlie talks" not in status:
        errors.append("Charlie distract played the wrong line: %s" % status)
    c3 = CompanionBrain("Dylan")
    _p, status = c3.update(0.1, (0, 0, 0), (1000, 0, 0), "door")
    if "foot in the door" not in status:
        errors.append("Dylan door action played the wrong line: %s" % status)
    for who in ("Dylan", "Charlie", "Ava", "F.A.R. leader"):
        CompanionBrain(who)
    try:
        CompanionBrain("Rivers")
        errors.append("CompanionBrain accepted an unknown companion")
    except ValueError:
        pass
    # civilians: gunfire in S2 flees, a protest in S3 marches, a
    # celebration in S5 cheers, nothing in S0 does anything.
    civ = CivilianBrain()
    if civ.react("gunfire", "S2") != "flee":
        errors.append("civilian did not flee gunfire in S2")
    if civ.react("protest", "S3") != "march":
        errors.append("civilian did not march at the S3 protest")
    if civ.react("celebration", "S5") != "cheer":
        errors.append("civilian did not cheer in S5")
    if civ.react("gunfire", "S0") != "hide":
        errors.append("civilian did not hide from gunfire in S0")
    if civ.react("nothing", "S0") != "carry_on":
        errors.append("civilian reacted to nothing")
    crowd = Crowd(2000, (2200, 500, 120), "marching")
    crowd.flee_from((2200, 500, 120))
    if crowd.mood != "scared" or crowd.centre == (2200, 500, 120):
        errors.append("crowd did not flee the threat")
    crowd.disperse()
    if crowd.size != 0:
        errors.append("crowd did not disperse")
    try:
        Crowd(10, (0, 0, 0), "rioting")
        errors.append("Crowd accepted an unknown mood")
    except ValueError:
        pass
    # squad: cover 5 s -> flank, visible -> suppress, no ammo -> retreat,
    # breach walks the fixed sequence and ends.
    sq = SquadTactics(4)
    orders, msg = sq.update(6.0, False, 30)
    if orders.get("flank") != "flank":
        errors.append("squad did not flank after 6 s in cover: %s" % orders)
    orders, msg = sq.update(0.0, True, 30)
    if orders.get("suppress") != "suppress":
        errors.append("squad did not suppress a visible player: %s" % orders)
    orders, msg = sq.update(0.0, True, 0)
    if not all(o == "retreat" for o in orders.values()):
        errors.append("squad did not retreat out of ammo: %s" % orders)
    sq2 = SquadTactics(3)
    steps = [sq2.breach() for _ in range(len(BREACH_STEPS) + 1)]
    if steps[-1] is not None or steps[0] != "stack on the door":
        errors.append("breach sequence wrong: %s" % steps)
    try:
        SquadTactics(2)
        errors.append("SquadTactics accepted a 2-person fireteam")
    except ValueError:
        pass
    # Blueprints: one per brain, all named, all with a laptop step.
    if len(NPC_AI_BLUEPRINTS) != 4:
        errors.append("NPC AI blueprints are %d, expected 4" % len(NPC_AI_BLUEPRINTS))
    for bp in NPC_AI_BLUEPRINTS:
        if not bp.get("laptop"):
            errors.append("blueprint %s has no laptop step" % bp.get("name"))
    return errors
