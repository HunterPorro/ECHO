"""NPC patrols / follow / escort — pure movement logic, no `unreal` import
except for the one actor-moving helper at the bottom.

Before this pass the courier "follow" and the medic "escort" were
waypoint checklists and the NPCs were static mannequins (game-systems.md
"Known gaps"). Now the NPCs actually move:

    Patrol      a looping / ping-pong / one-way route of waypoints, with a
                pause at each stop (hub ambient NPCs, the robbers in the
                killers' house, the wall patrol)
    Follow      an NPC walks toward a moving leader (the player, or the
                courier the player is tailing) at a capped speed and stops
                inside `stop_dist` — used for Trial 1 companions Tyler/John
                (they walk to their beat marks instead of warping) and for
                the courier, who walks his route and WAITS at the next
                waypoint if the player falls too far behind
    Escort      like Follow, but the NPC is the one being led: the medic
                follows the player, and if the player gets further than
                `max_dist` she stops and waits (the director warns the
                player) instead of teleporting after them

All distances are cm, all speeds cm/s, matching the beat data (template
walk 165 cm/s, run 500 cm/s — settings.py T1_WALK_SPEED / T1_RUN_SPEED).
A Patrol/Follow/Escort is pure: `step(dt, ...)` returns the new position
and a status string, so the offline validator can run a whole patrol
without Unreal. The directors call `move_actor()` to apply the position
to a real actor each tick.
"""
import math

# --- route data ------------------------------------------------------------
# Waypoints are (x, y, z) in the map's own grid. They reuse the trigger
# centres in quest_beats / intro_beats so patrols and beats can never
# drift apart: the validator checks every waypoint against the same
# CHECKLIST trigger centres.
PATROLS = {
    # Hub ambient NPCs (L_Hub_Lakemont): small loops around their post.
    "hub_far_contact": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                        "waypoints": [(-2000, -500, 120), (-1900, -600, 120), (-2100, -600, 120)]},
    "hub_printer": {"mode": "loop", "speed": 60.0, "pause": 3.0,
                    "waypoints": [(-2100, -600, 120), (-2000, -600, 120)]},
    "hub_commander": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                      "waypoints": [(1500, -2000, 120), (1600, -1900, 120), (1400, -1900, 120)]},
    # Hub ambient patrols (ambient.py): the hub's everyday life, one
    # small loop each around the NPC's post. The ambient module owns
    # their encounters; patrols.py owns only the route.
    "hub_tip_caller": {"mode": "loop", "speed": 110.0, "pause": 3.0,
                       "waypoints": [(-1000, 2500, 120), (-900, 2400, 120),
                                     (-1100, 2600, 120), (-1000, 2500, 120)]},
    "hub_guide": {"mode": "loop", "speed": 110.0, "pause": 3.0,
                  "waypoints": [(2000, 2500, 120), (2100, 2400, 120),
                                (1900, 2600, 120), (2000, 2500, 120)]},
    "hub_vendor": {"mode": "loop", "speed": 100.0, "pause": 6.0,
                   "waypoints": [(-1500, 900, 120), (-1400, 800, 120),
                                 (-1600, 1000, 120), (-1500, 900, 120)]},
    "hub_busker": {"mode": "loop", "speed": 90.0, "pause": 10.0,
                   "waypoints": [(1500, -2000, 120), (1600, -1900, 120),
                                 (1400, -2100, 120), (1500, -2000, 120)]},
    "hub_protester1": {"mode": "pingpong", "speed": 70.0, "pause": 1.0,
                       "waypoints": [(2150, 450, 120), (2250, 550, 120)]},
    "hub_protester2": {"mode": "pingpong", "speed": 70.0, "pause": 1.0,
                       "waypoints": [(2250, 550, 120), (2200, 650, 120)]},
    "hub_protester3": {"mode": "pingpong", "speed": 70.0, "pause": 1.0,
                       "waypoints": [(2200, 650, 120), (2150, 450, 120)]},
    "hub_wall_patrol": {"mode": "loop", "speed": 120.0, "pause": 1.0,
                        "waypoints": [(2500, -300, 120), (2500, 300, 120), (1500, 500, 120), (1500, -300, 120)]},
    # Intro robbers (L_Intro_KillersHouse, A02): they patrol the living
    # room while Rivers sneaks in — the stealth beat is about their route.
    "killers_robber1": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                        "waypoints": [(1700, 300, 0), (1600, 0, 0), (1700, -300, 0)]},
    "killers_robber2": {"mode": "pingpong", "speed": 100.0, "pause": 2.0,
                        "waypoints": [(1700, -300, 0), (1600, 0, 0), (1700, 300, 0)]},
    # Home robbers (L_Intro_RiversHome, I03): torch beams sweep the hall.
    "home_robber1": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                     "waypoints": [(1200, 300, 0), (900, 0, 0)]},
    "home_robber2": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                     "waypoints": [(1200, -300, 0), (900, 0, 0)]},
    # Lab assistant (L_Intro_Lab, S01): works the control desks.
    "lab_assistant": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                      "waypoints": [(800, 900, 0), (500, 900, 0), (800, 700, 0)]},
    # Intro deepening (Sprint 1, Nov 21): ambient life for the new beats.
    # Waypoints reuse the new beats' trigger centres, so patrols and
    # beats cannot drift (the validator checks this).
    # Gala press pit (L_Prologue_Gala, P01a): the photographers work the pit.
    "gala_press": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                   "waypoints": [(1200, 1200, 0), (1400, 1200, 0), (1200, 1400, 0)]},
    # Gala guests (L_Prologue_Gala, P01/P04): two board guests drift
    # along the hall while Rivers walks the carpet and backstage.
    "gala_guest1": {"mode": "pingpong", "speed": 70.0, "pause": 3.0,
                    "waypoints": [(3000, 1500, 0), (3500, 1500, 0)]},
    "gala_guest2": {"mode": "pingpong", "speed": 70.0, "pause": 3.0,
                    "waypoints": [(3500, -1500, 0), (3000, -1500, 0)]},
    # Limo driver (L_Intro_RiversHome, I01a): Eddie waits by the limo.
    "home_driver": {"mode": "loop", "speed": 60.0, "pause": 4.0,
                    "waypoints": [(-200, 200, 0), (-200, 0, 0), (-300, 100, 0)]},
    # Funeral mourner (L_Intro_Funeral, R02a): Aunt Celia waits on the path.
    "funeral_mourner": {"mode": "pingpong", "speed": 60.0, "pause": 3.0,
                        "waypoints": [(600, 600, 0), (600, 400, 0)]},
    # Lab crew (L_Intro_Lab, S01a): Priya and Owen work the desks.
    "lab_crew_priya": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                       "waypoints": [(800, 900, 0), (500, 900, 0), (800, 700, 0)]},
    "lab_crew_owen": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                      "waypoints": [(800, 900, 0), (500, 900, 0), (800, 1100, 0)]},
    # Trial 1 deepening (L_Trial1_Riverside2008): the beat cop works the
    # crossing (B03a), the owner and his son work the produce stand (B04a).
    "t1_officer": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                   "waypoints": [(-900, -620, 15), (-1150, 640, 15), (-900, 640, 15)]},
    "t1_owner": {"mode": "loop", "speed": 70.0, "pause": 3.0,
                 "waypoints": [(1065, 1000, 15), (980, 760, 15), (1100, 900, 15)]},
    "t1_son": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
               "waypoints": [(1090, 905, 15), (1100, 900, 15)]},
    # Josh arc companions (L_Josh_Riverside, ch. 9/9b): Dylan, Charlie
    # and Ava walk with Josh around the ruined school.
    "josh_dylan": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                   "waypoints": [(1400, 1400, 120), (1500, 1500, 120), (1600, 1400, 120)]},
    "josh_charlie": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                     "waypoints": [(1600, 1400, 120), (1500, 1500, 120), (1400, 1400, 120)]},
    "josh_ava": {"mode": "pingpong", "speed": 80.0, "pause": 3.0,
                 "waypoints": [(1500, 1600, 120), (1500, 1500, 120)]},
    # Death Squad patrol on the Riverside convoy road (ch. 10).
    "josh_squad_riverside": {"mode": "pingpong", "speed": 120.0, "pause": 1.0,
                             "waypoints": [(0, -2000, 120), (500, -2000, 120)]},
    # Death Squad interludes (ch. 8, Unit 14): the Chicago flat, the
    # robbery-night house, and the convoy escort (ch. 10).
    "squad_chicago": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                      "waypoints": [(2300, -2500, 120), (2500, -2500, 120), (2700, -2500, 120)]},
    "squad_robbery": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                      "waypoints": [(-2700, -1500, 120), (-2500, -1500, 120), (-2300, -1500, 120)]},
    "convoy_escort": {"mode": "loop", "speed": 150.0, "pause": 1.0,
                      "waypoints": [(0, -1200, 120), (750, -1200, 120), (1500, -1200, 120)]},
    # Campus guards (L_Josh_Campus, ch. 15/16): the guard room + hall.
    "josh_guard_campus": {"mode": "loop", "speed": 120.0, "pause": 1.0,
                          "waypoints": [(-1000, 500, 120), (0, 0, 120), (1000, 0, 120)]},
    # F.A.R. leader (L_Josh_FAR, ch. 12/13): the warehouse floor.
    "josh_far_leader": {"mode": "pingpong", "speed": 90.0, "pause": 2.0,
                        "waypoints": [(0, 0, 120), (500, 500, 120)]},
    # Trials 2-3 (L_Trial2_Riverside1978 / L_Trial3_Midtown1990s): the
    # arsonist's route, the fundraiser staff, the getaway.
    "trials_tyler": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                     "waypoints": [(-1900, 100, 120), (-1800, 200, 120), (-1900, 0, 120)]},
    "trials_john": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                    "waypoints": [(-1900, -100, 120), (-1800, -200, 120), (-1900, 0, 120)]},
    "trials_assistant": {"mode": "pingpong", "speed": 90.0, "pause": 2.0,
                         "waypoints": [(-1500, -1000, 120), (-1500, -500, 120)]},
    "trials_aide": {"mode": "pingpong", "speed": 100.0, "pause": 1.0,
                    "waypoints": [(0, 500, 120), (500, 500, 120)]},
    # Trials / anchors deepening 2 (Nov 21): the saved block's evening
    # patrol (T2 map, around the rebuilt block) and the plaza guard
    # (T7 map, around the empty podium). Waypoints stay inside their
    # trial maps' bounds.
    "trials_saved_block": {"mode": "loop", "speed": 80.0, "pause": 2.0,
                           "waypoints": [(1500, 0, 120), (1000, 0, 120), (1500, 500, 120)]},
    # Trials / anchors deepening 3 (Nov 21): the watchman on the
    # saved block's rooftops (T2 map) and the Chicago beat cop on the
    # street after the raid (A4 map). Both loop their waypoints and
    # stay inside their maps.
    "trials_rooftop_watch": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                             "waypoints": [(-500, 0, 120), (0, 0, 120), (500, 0, 120)]},
    "anchors_street_cop": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                           "waypoints": [(-1500, 0, 120), (-1800, -800, 120), (-2200, 0, 120)]},
    "trials_plaza_guard": {"mode": "loop", "speed": 100.0, "pause": 1.5,
                           "waypoints": [(-1500, 0, 120), (-1000, 0, 120), (-1500, 500, 120)]},    # Trials / anchors deepening 4 (Nov 22): one plaza night patrol
    # (T3 map, inside its -2500..2500 / -2000..2000 bounds), one garden
    # watch (A3 map, inside its -2000..2000 / -1500..1500 bounds).
    "trials_plaza_night": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                           "waypoints": [(2000, 1000, 120), (2000, 500, 120), (1500, 1000, 120)]},
    "anchors_garden_watch": {"mode": "loop", "speed": 80.0, "pause": 2.0,
                             "waypoints": [(-1500, -600, 120), (-1200, -600, 120), (-1500, 0, 120)]},
    # Trials / anchors deepening 5 (Nov 22): one rooftop watch on the
    # saved block (T2 map, inside its -2500..2500 / -2000..2000 bounds),
    # one hallway watch after the raid (A4 map, inside its
    # -2500..2500 / -2000..2000 bounds).
    "trials_tenement_roof": {"mode": "loop", "speed": 85.0, "pause": 2.0,
                             "waypoints": [(1500, 500, 120), (1000, 500, 120), (1500, 0, 120)]},
    "anchors_hallway_watch": {"mode": "loop", "speed": 80.0, "pause": 2.0,
                             "waypoints": [(0, 400, 120), (-200, 400, 120), (-600, -400, 120)]},
    # Trials / anchors deepening 6 (Nov 22): 8 new trial-map patrols.
    # Each starts on its beat's trigger centre (the deepening-3
    # convention): the roof watch on T2B.10d's rooftop, the alley watch
    # on T2B.10c's arsonist, the plaza tail on T3B.10a's first turn, the
    # garage watch on T3B.9's garage, the night foreman on T4B.5c's
    # track, the court steps on T5B.7a's checkpoint, the street watch on
    # T6B.5b's first turn, the garage guard on T7B.5b's garage.
    "trials_roof_watch": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                          "waypoints": [(-500, 0, 120), (-500, 500, 120), (-1000, 0, 120)]},
    "trials_alley_watch": {"mode": "pingpong", "speed": 90.0, "pause": 2.0,
                           "waypoints": [(0, 0, 120), (500, 0, 120)]},
    "trials_plaza_tail": {"mode": "loop", "speed": 110.0, "pause": 1.0,
                          "waypoints": [(1500, 1000, 120), (500, 1000, 120), (1500, 500, 120)]},
    "trials_garage_watch": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                            "waypoints": [(-500, -1000, 120), (0, -1000, 120)]},
    "trials_site_night": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                          "waypoints": [(0, -1000, 120), (0, -500, 120), (500, -1000, 120)]},
    "trials_court_steps": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                           "waypoints": [(-1000, 500, 120), (-500, 500, 120)]},
    "trials_street_watch": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                            "waypoints": [(500, 500, 120), (0, 500, 120), (1000, 500, 120)]},
    "trials_garage_guard": {"mode": "pingpong", "speed": 90.0, "pause": 2.0,
                            "waypoints": [(1500, -1000, 120), (1000, -1000, 120)]},

    # Anchors (L_Anchor_Bodega2010 / L_Anchor_RobberyNight /
    # L_Anchor_Chicago1900s): the people Josh watches, moving through
    # the moments he is not supposed to touch.
    "anchors_dad": {"mode": "loop", "speed": 70.0, "pause": 3.0,
                    "waypoints": [(-800, 100, 120), (-600, 400, 120), (-800, -100, 120)]},
    "anchors_young_josh": {"mode": "pingpong", "speed": 90.0, "pause": 2.0,
                           "waypoints": [(-600, -200, 120), (-600, 200, 120)]},
    "anchors_robber1": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                        "waypoints": [(-1200, 100, 120), (-1200, -100, 120)]},
    "anchors_robber2": {"mode": "pingpong", "speed": 110.0, "pause": 1.5,
                        "waypoints": [(-1200, -100, 120), (-1200, 100, 120)]},
    "anchors_squad": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                      "waypoints": [(-600, -400, 120), (-600, -200, 120), (-800, -400, 120)]},
    "anchors_boy": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                    "waypoints": [(0, 100, 120), (0, -100, 120)]},
    "anchors_agent": {"mode": "loop", "speed": 100.0, "pause": 2.0,
                      "waypoints": [(800, -300, 120), (1000, 300, 120), (800, 0, 120)]},
    # Rivers' office (L_Rivers_Office): the aide who takes the order,
    # the guard on the boardroom door, the assistant on the terrace.
    # Waypoints stay inside the office bounds (-2000..2000, -1500..1500).
    "rivers_aide": {"mode": "loop", "speed": 70.0, "pause": 3.0,
                    "waypoints": [(-600, 100, 120), (-400, 300, 120), (-800, 300, 120)]},
    "rivers_guard": {"mode": "loop", "speed": 90.0, "pause": 2.0,
                     "waypoints": [(-1700, -400, 120), (-1700, 400, 120), (-1900, 0, 120)]},
    "rivers_assistant": {"mode": "loop", "speed": 80.0, "pause": 3.0,
                         "waypoints": [(1700, 300, 120), (1700, -300, 120), (1900, 0, 120)]},
}

# Follow / escort routes, as waypoint lists the NPC walks in order.
# The courier route IS the Q_LAB_COURIER.B1 checklist (bodega -> yard ->
# service door); the medic route IS the Q_LAB_MEDIC.B2 checklist.
COURIER_ROUTE = [(-1800, 1200, 120), (-2000, 1400, 120), (-2200, 1500, 120)]
MEDIC_ROUTE = [(-2200, 1500, 120), (-2000, 1400, 120), (-2000, -500, 120)]
COURIER_SPEED = 120.0     # cm/s — the player walks at 165, so they can keep up
MEDIC_SPEED = 180.0       # she follows the player; faster than walk, slower than run
FOLLOW_SPEED = 220.0      # Trial 1 companions walking to a beat mark
FOLLOW_STOP_DIST = 300.0  # stop this far from the leader
ESCORT_MAX_DIST = 1200.0  # further than this, the escort waits
COURIER_WAIT_DIST = 1500.0  # further than this behind, the courier waits at the next waypoint


def _dist(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def _toward(pos, target, step):
    """Move `pos` toward `target` by at most `step` cm. Returns (new pos, arrived)."""
    d = _dist(pos, target)
    if d <= step or d == 0:
        return tuple(target), True
    k = step / d
    return (pos[0] + (target[0] - pos[0]) * k,
            pos[1] + (target[1] - pos[1]) * k,
            pos[2] + (target[2] - pos[2]) * k), False


class Patrol:
    """A waypoint route. mode: loop | pingpong | once."""

    def __init__(self, waypoints, mode="loop", speed=100.0, pause=0.0):
        if len(waypoints) < 2:
            raise ValueError("a patrol needs at least 2 waypoints")
        if mode not in ("loop", "pingpong", "once"):
            raise ValueError("unknown patrol mode %r" % mode)
        self.waypoints = [tuple(w) for w in waypoints]
        self.mode = mode
        self.speed = float(speed)
        self.pause = float(pause)
        self.pos = self.waypoints[0]
        self.idx = 1
        self.direction = 1
        self.pause_t = 0.0
        self.done = False

    def step(self, dt):
        """Advance by dt seconds. Returns (pos, status) where status is
        'moving' | 'paused' | 'arrived' (a waypoint) | 'done' (once route)."""
        if self.done:
            return self.pos, "done"
        if self.pause_t > 0:
            self.pause_t = max(0.0, self.pause_t - dt)
            return self.pos, "paused"
        target = self.waypoints[self.idx]
        self.pos, arrived = _toward(self.pos, target, self.speed * dt)
        if not arrived:
            return self.pos, "moving"
        self.pause_t = self.pause
        status = "arrived"
        if self.mode == "loop":
            self.idx = (self.idx + 1) % len(self.waypoints)
        elif self.mode == "pingpong":
            if self.idx + self.direction >= len(self.waypoints) or self.idx + self.direction < 0:
                self.direction *= -1
            self.idx += self.direction
        else:  # once
            if self.idx >= len(self.waypoints) - 1:
                self.done = True
                status = "done"
            else:
                self.idx += 1
        return self.pos, status


class Follow:
    """Walk toward a moving leader, stop inside stop_dist. `update(dt,
    npc_pos, leader_pos)` returns (new pos, status)."""

    def __init__(self, speed=FOLLOW_SPEED, stop_dist=FOLLOW_STOP_DIST):
        self.speed = float(speed)
        self.stop_dist = float(stop_dist)

    def update(self, dt, npc_pos, leader_pos):
        if _dist(npc_pos, leader_pos) <= self.stop_dist:
            return tuple(npc_pos), "waiting"
        pos, _arrived = _toward(npc_pos, leader_pos, self.speed * dt)
        return pos, "following"


class Escort:
    """An NPC following the player. If the player gets further than
    max_dist away, the NPC stops and waits (status 'waiting') instead of
    teleporting after them. Returns (new pos, status)."""

    def __init__(self, speed=MEDIC_SPEED, stop_dist=250.0, max_dist=ESCORT_MAX_DIST):
        self.speed = float(speed)
        self.stop_dist = float(stop_dist)
        self.max_dist = float(max_dist)

    def update(self, dt, npc_pos, leader_pos):
        d = _dist(npc_pos, leader_pos)
        if d > self.max_dist:
            return tuple(npc_pos), "waiting"
        if d <= self.stop_dist:
            return tuple(npc_pos), "with_you"
        pos, _arrived = _toward(npc_pos, leader_pos, self.speed * dt)
        return pos, "following"


class CourierWalk:
    """The courier walks his route (COURIER_ROUTE) at COURIER_SPEED and
    WAITS at the next waypoint if the player is further than
    COURIER_WAIT_DIST behind him — he will not outrun the player and
    vanish. `update(dt, npc_pos, player_pos)` returns (pos, status)."""

    def __init__(self, waypoints=None, speed=COURIER_SPEED):
        self.patrol = Patrol(waypoints or COURIER_ROUTE, mode="once",
                             speed=speed, pause=0.0)
        self.waiting = False

    def update(self, dt, npc_pos, player_pos):
        self.patrol.pos = tuple(npc_pos)
        if _dist(npc_pos, player_pos) > COURIER_WAIT_DIST:
            self.waiting = True
            return tuple(npc_pos), "waiting_for_player"
        self.waiting = False
        pos, status = self.patrol.step(dt)
        return pos, status


# --- Unreal application ----------------------------------------------------
try:
    import unreal
except ImportError:  # offline / validator
    unreal = None


def move_actor(actor, target, dt, speed):
    """Move a real actor toward (x, y, z) at `speed` cm/s for `dt` seconds.
    Returns True when it arrived. No-op (False) offline."""
    if unreal is None or actor is None:
        return False
    try:
        v = actor.get_actor_location()
        pos = (v.x, v.y, v.z)
        new_pos, arrived = _toward(pos, tuple(target), float(speed) * float(dt))
        actor.set_actor_location(unreal.Vector(*new_pos), False, True)
        return arrived
    except Exception:
        return False


def validate_patrols():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    for name, spec in PATROLS.items():
        try:
            p = Patrol(spec["waypoints"], spec["mode"], spec["speed"], spec["pause"])
            # a full loop must return to the start (loop) or the far end (pingpong)
            for _ in range(2000):
                _pos, status = p.step(0.1)
                if p.mode == "loop" and p.idx == 0 and status in ("arrived", "paused"):
                    break
                if p.mode == "pingpong" and p.idx == 0:
                    break
            else:
                errors.append("patrol %s never completed a loop in 200 s" % name)
        except ValueError as exc:
            errors.append("patrol %s: %s" % (name, exc))
    # courier: walks the whole route in ~40 s at 120 cm/s, waits if the player lags
    c = CourierWalk()
    pos = COURIER_ROUTE[0]
    far_player = (0, 0, 120)
    _pos, status = c.update(0.1, pos, far_player)
    if status != "waiting_for_player":
        errors.append("courier did not wait for a far-behind player")
    pos = COURIER_ROUTE[0]
    for _ in range(600):
        pos, status = c.update(0.1, pos, pos)
        if status == "done":
            break
    else:
        errors.append("courier did not finish his route in 60 s")
    # escort: waits past max_dist, follows inside it, stops close by
    e = Escort()
    _pos, status = e.update(0.1, (0, 0, 0), (5000, 0, 0))
    if status != "waiting":
        errors.append("escort did not wait for a far-away player")
    _pos, status = e.update(0.1, (0, 0, 0), (500, 0, 0))
    if status != "following":
        errors.append("escort did not follow a nearby player")
    _pos, status = e.update(0.1, (0, 0, 0), (100, 0, 0))
    if status != "with_you":
        errors.append("escort did not stop close to the player")
    # follow: walks to the leader, stops inside stop_dist
    f = Follow(speed=220.0, stop_dist=300.0)
    pos = (0, 0, 0)
    for _ in range(200):
        pos, status = f.update(0.1, pos, (1000, 0, 0))
        if status == "waiting":
            break
    else:
        errors.append("follow never reached its leader")
    if _dist(pos, (1000, 0, 0)) > 300.0 + 25.0:
        errors.append("follow stopped %.0f cm from its leader" % _dist(pos, (1000, 0, 0)))
    return errors

# Hub-life patrols (hub_life.py, merged Nov 21): one route each for
# the 20 multi-waypoint ambient NPCs. hub_hl_ prefix so they can
# never collide with the ambient.py hub_<name> patrols.
PATROLS.update({
    "hub_hl_vendor": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-1500, 1300, 120.0), (-1400, 1400, 120.0)]},
    "hub_hl_newsboy": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-1000, 2500, 120.0), (-900, 2400, 120.0)]},
    "hub_hl_bodega_son": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-1450, 1100, 120.0), (-1500, 900, 120.0)]},
    "hub_hl_curfew_mother": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-1200, 800, 120.0), (-1100, 900, 120.0)]},
    "hub_hl_stray_dog": {"mode": "loop", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(500, 1000, 120.0), (600, 1100, 120.0), (400, 900, 120.0)]},
    "hub_hl_lab_driver": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-2200, 1500, 120.0), (-2100, 1400, 120.0)]},
    "hub_hl_busker": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(1000, 2500, 120.0), (1100, 2400, 120.0)]},
    "hub_hl_protester_old": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(2150, 450, 120.0), (2150, 550, 120.0)]},
    "hub_hl_protester_young": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(2250, 550, 120.0), (2200, 650, 120.0)]},
    "hub_hl_protester_mother": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(2200, 650, 120.0), (2200, 550, 120.0)]},
    "hub_hl_checkpoint_guard": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(1600, 600, 120.0), (1500, 500, 120.0)]},
    "hub_hl_squad_patrol": {"mode": "loop", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(2000, 2000, 120.0), (2100, 2100, 120.0), (1900, 1900, 120.0)]},
    "hub_hl_tired_guard": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(2000, 2500, 120.0), (2100, 2500, 120.0)]},
    "hub_hl_far_contact": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-2000, -500, 120.0), (-2100, -600, 120.0)]},
    "hub_hl_chaplain": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-1000, -2000, 120.0), (-900, -1900, 120.0)]},
    "hub_hl_fisherman": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-500, -2500, 120.0), (-400, -2400, 120.0)]},
    "hub_hl_harbor_guard": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(-200, -2500, 120.0), (-300, -2400, 120.0)]},
    "hub_hl_convoy_driver": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(1500, -1500, 120.0), (1600, -1400, 120.0)]},
    "hub_hl_triage_medic": {"mode": "pingpong", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(1800, -1000, 120.0), (1700, -1100, 120.0)]},
    "hub_hl_south_kid": {"mode": "loop", "speed": 80.0, "pause": 2.0,
                      "waypoints": [(1000, -1500, 120.0), (1100, -1400, 120.0), (900, -1600, 120.0)]},
})
