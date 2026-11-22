"""Combat + stealth systems for the Josh arc (chapters 7-19) — pure logic,
no `unreal` import, so the offline validator can run every fight without
the editor.

What is in here, and what is NOT:
    Detection   sight cones + suspicion + alert levels + noise. This is
                the stealth the directors already used zone-by-zone
                (Trial 1 suspicion 45%/s, intro robber patrols) made
                into one reusable system, with a guard's facing, a sight
                range, and a line-of-sight flag the director sets.
    Cover       low / high cover points (the trial1.py MARKERS["cover"]
                shape, reused here as data): in cover you are hidden
                unless the guard is flanking or you fire.
    Firefight   staged waves, ammo, and the friends' shaky aim. Josh,
                Dylan and Charlie are untrained civilians: their spread
                is 3x a Death Squad operative's and their ammo is scarce.
                A Firefight never decides the story — the beats that
                matter (Ava's death, Rivers' suicide, the final library
                shot) are scripted fixed points, and this module says so.
    SpiderScan  the mech spider in ch. 16: a sweeping laser, hide spots,
                and a hold-breath hold. Seen in the beam = the spider
                converges; the beat is a hide, never a kill.
    Elevator    the glass-elevator shootout in ch. 16: timed waves while
                the car moves, duck (hit the deck) to avoid a wave, pick
                a floor to exit. Elevator music is a laptop audio step.

What still needs the laptop (Blueprint / asset), stated plainly:
    - a weapon Blueprint + firing animation + muzzle / tracer / impact
      effects. Firefight.fire() returns hit/miss numbers; nothing here
      spawns a projectile or plays a sound.
    - enemy AI perception (State Trees / senses). Detection.step() takes
      a `seen` boolean the director computes from distance + facing;
      the director, not this module, decides line of sight.
    - the spider mesh + laser Niagara + the elevator car itself.
      SpiderScan / Elevator are the timing and state logic for those
      set pieces, not the art.
"""
import math

# --- detection ------------------------------------------------------------
SUSPICION_RATE = 45.0      # %/s while seen, as in Trial 1 (settings T1_*)
SUSPICION_DECAY = 6.0      # %/s while hidden
ALERT_DECAY = 6.0
NOISE_GLASS = 40.0         # stepping on glass (Trial 1 B08)
NOISE_TRIP = 25.0          # Charlie trips, ch. 15
NOISE_GUNSHOT = 100.0      # a shot is heard by everyone in the room
DETECTION_RANGE = 2000.0   # cm — a guard's sight range in the open
DETECTION_HALF_ANGLE = 55.0  # degrees off the guard's facing

ALERT_LEVELS = ("calm", "suspicious", "alerted", "hunting")


def _dist(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def _angle_deg(facing_deg, src, dst):
    """Angle between the guard's facing and the direction to the player."""
    dx, dy = dst[0] - src[0], dst[1] - src[1]
    if dx == 0 and dy == 0:
        return 0.0
    want = math.degrees(math.atan2(dy, dx))
    diff = abs((want - facing_deg + 180.0) % 360.0 - 180.0)
    return diff


def can_see(guard_pos, guard_facing_deg, player_pos, in_cover=False,
            los_blocked=False, range_cm=DETECTION_RANGE):
    """Pure sight-cone check. The director supplies los_blocked (a wall /
    a desk between them); this module does the range + angle + cover."""
    if los_blocked or in_cover:
        return False
    if _dist(guard_pos, player_pos) > range_cm:
        return False
    return _angle_deg(guard_facing_deg, guard_pos, player_pos) <= DETECTION_HALF_ANGLE


class Detection:
    """One guard's (or one zone's) suspicion. Pure."""

    def __init__(self):
        self.suspicion = 0.0
        self.alert = 0.0
        self.level = "calm"
        self.seen_total = 0.0

    def step(self, dt, seen):
        dt = max(0.0, float(dt))
        if seen:
            self.suspicion = min(100.0, self.suspicion + SUSPICION_RATE * dt)
            self.seen_total += dt
        else:
            self.suspicion = max(0.0, self.suspicion - SUSPICION_DECAY * dt)
        if self.suspicion >= 100.0:
            self.alert = 100.0
            self.level = "hunting"
        elif self.suspicion >= 60.0:
            self.alert = max(self.alert, 60.0)
            self.level = "alerted"
        elif self.suspicion >= 30.0:
            self.level = "suspicious"
        else:
            self.level = "calm"
            self.alert = max(0.0, self.alert - ALERT_DECAY * dt)
        return self.level

    def noise(self, amount):
        """A noise event (glass, trip, shot). Returns the new level."""
        self.suspicion = min(100.0, self.suspicion + float(amount))
        return self.step(0.0, False)

    def reset(self):
        self.suspicion = 0.0
        self.alert = 0.0
        self.level = "calm"


# --- cover -----------------------------------------------------------------
# cover point: (label, centre (x, y, z), kind) — kind "low" (crouch) or
# "high" (stand). Same shape as trial1.MARKERS["cover"].
COVER_POINTS = {
    "L_Josh_Campus": [
        ("Cover_Desk", (800, 400, 120), "low"),
        ("Cover_Cabinet", (1200, 400, 120), "high"),
        ("Cover_Pillar", (1600, 0, 120), "high"),
        ("Cover_Crate", (400, -800, 120), "low"),
    ],
    "L_Josh_FAR": [
        ("Cover_Crate", (-800, 200, 120), "low"),
        ("Cover_Shelf", (-1200, -200, 120), "high"),
        ("Cover_Barrel", (0, 600, 120), "low"),
    ],
    "L_Josh_Riverside": [
        ("Cover_Car", (-1000, 800, 120), "low"),
        ("Cover_Wall", (1500, -500, 120), "high"),
        ("Cover_Dumpster", (-2000, 1500, 120), "low"),
    ],
    # Sewers cover (combat deepening, Nov 21): the rehearsal guard
    # encounter (CE_ch11_sewer_guard) hides behind a pipe and the
    # junction wall. Inside the Sewers bounds (-2000..2000, -1500..1500).
    "L_Josh_Sewers": [
        ("Cover_Pipe", (-800, 400, 120), "low"),
        ("Cover_Junction", (0, -600, 120), "high"),
        ("Cover_Grate", (1200, 800, 120), "low"),
    ],
    # Miami cover (combat deepening 2, Nov 21): the 1989 hallway —
    # locker row, bench and column, for the social-stealth and
    # hallway-run encounters (CE2_ch19_social_stealth,
    # CE2_ch19_hallway_run). Inside the Miami bounds
    # (-3000..3000, -2000..2000).
    "L_Miami1989": [
        ("Cover_Locker", (1200, 300, 120), "low"),
        ("Cover_Bench", (1800, -300, 120), "low"),
        ("Cover_Column", (1500, 600, 120), "high"),
    ],
    # Rivers home cover (combat deepening 3, Nov 21): the dark house
    # in ch. 2 — the sofa, the doorframe and the kitchen counter,
    # for the home-dark and the-call encounters (CE3_ch2_home_dark,
    # CE3_ch2_the_call). Inside the RiversHome bounds
    # (-400..2000, -1000..1000).
    "L_Intro_RiversHome": [
        ("Cover_Sofa", (200, 300, 120), "low"),
        ("Cover_Doorframe", (1200, 0, 120), "high"),
        ("Cover_KitchenCounter", (1600, -600, 120), "low"),
    ],
    # Trial 2 tenement cover (combat deepening 3, Nov 21): rooftop
    # points at z=600 (roof height, inside the 0..900 bounds) for
    # the rooftop chase (CE3_ch6b_rooftop_chase), and ground-hall
    # points for the second can (CE3_ch6b_second_can). Inside the
    # Trial 2 bounds (-2500..2500, -2000..2000).
    "L_Trial2_Riverside1978": [
        ("Cover_Chimney", (800, 400, 600), "low"),
        ("Cover_WaterTank", (1500, -800, 600), "high"),
        ("Cover_Parapet", (-1200, 600, 600), "low"),
        ("Cover_Stairwell", (0, 0, 120), "high"),
        ("Cover_TenantDoor", (-800, -400, 120), "low"),
    ],
    # Trial 3 fundraiser cover (combat deepening 4, Nov 21): the
    # banquette by the file table and the podium, for the ledger
    # encounter (CE4_ch6c_ledger). Inside the Trial 3 bounds
    # (-2500..2500, -2000..2000).
    "L_Trial3_Midtown1990s": [
        ("Cover_Banquette", (1500, -500, 120), "low"),
        ("Cover_Podium", (1200, 0, 120), "high"),
    ],
    # Trial 4 drafting-room cover (combat deepening 4, Nov 21): the
    # girder and the scaffold, for the plans encounter
    # (CE4_chT4_plans). Inside the Trial 4 bounds
    # (-2000..2000, -1500..1500).
    "L_Trial4_Elevated1960s": [
        ("Cover_Girder", (1000, 0, 120), "low"),
        ("Cover_Scaffold", (1400, 300, 120), "high"),
    ],
    # Trial 7 city-hall cover (combat deepening 4, Nov 21): the
    # mayor's desk and a column, for the deal encounter
    # (CE4_chT7_deal). Inside the Trial 7 bounds
    # (-2500..2500, -2000..2000).
    "L_Trial7_CityHall": [
        ("Cover_Desk", (0, 500, 120), "low"),
        ("Cover_Column", (600, -200, 120), "high"),
    ],
    # Historic Frombork cover (combat deepening 5, Nov 22): the
    # study desk and the tower parapet, for the observations
    # encounter (CE5_h21_frombork). Inside the Frombork bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Frombork1543": [
        ("Cover_StudyDesk", (700, 500, 120), "low"),
        ("Cover_TowerParapet", (1300, 100, 120), "high"),
    ],
    # Historic Brno cover (combat deepening 5, Nov 22): the garden
    # wall and the potting bench, for the order-of-work encounter
    # (CE5_h22_brno). Inside the Brno bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Brno1865": [
        ("Cover_GardenWall", (700, 500, 120), "high"),
        ("Cover_PottingBench", (1300, 100, 120), "low"),
    ],
    # Historic Paris cover (combat deepening 5, Nov 22): the lab
    # bench and the cabinet, for the vial encounter
    # (CE5_h23_paris). Inside the Paris bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Paris1885": [
        ("Cover_LabBench", (700, 500, 120), "low"),
        ("Cover_Cabinet", (1300, 100, 120), "high"),
    ],
    # Historic Gombe cover (combat deepening 5, Nov 22): the fallen
    # log and the thicket, for the chimps encounter
    # (CE5_h24_gombe). Inside the Gombe bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Gombe1960": [
        ("Cover_FallenLog", (700, 500, 120), "low"),
        ("Cover_Thicket", (1300, 100, 120), "high"),
    ],
    # Historic Silver Spring cover (combat deepening 5, Nov 22):
    # the study desk and the bookshelf, for the order-of-work
    # encounter (CE5_h25_silver). Inside the Silver Spring bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_SilverSpring1962": [
        ("Cover_StudyDesk", (700, 500, 120), "low"),
        ("Cover_Bookshelf", (1300, 100, 120), "high"),
    ],
    # Trial 5 courthouse cover (combat deepening 5, Nov 22): the
    # archive shelf and the court bench, for the ruling encounter
    # (CE5_t5_ruling). Inside the Trial 5 bounds
    # (-2000..2000, -1500..1500).
    "L_Trial5_Courthouse1980s": [
        ("Cover_ArchiveShelf", (700, -300, 120), "high"),
        ("Cover_CourtBench", (1300, -700, 120), "low"),
    ],
    # Trial 6 family-home cover (combat deepening 5, Nov 22): the
    # moving van and the porch rail, for the letter encounter
    # (CE5_t6_letter). Inside the Trial 6 bounds
    # (-2000..2000, -1500..1500).
    "L_Trial6_Family1990s": [
        ("Cover_MovingVan", (-300, -700, 120), "low"),
        ("Cover_PorchRail", (300, -1200, 120), "high"),
    ],
    # Historic Alexandria cover (combat deepening 6, Nov 22): the
    # scroll shelf and a column, for the axioms encounter
    # (CE6_h26_alexandria). Inside the Alexandria bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Alexandria300": [
        ("Cover_ScrollShelf", (700, 500, 120), "low"),
        ("Cover_Column", (1300, 100, 120), "high"),
    ],
    # Historic Croton cover (combat deepening 6, Nov 22): the sand
    # table and the colonnade, for the numbers encounter
    # (CE6_h27_croton). Inside the Croton bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Croton530": [
        ("Cover_SandTable", (700, 500, 120), "low"),
        ("Cover_Colonnade", (1300, 100, 120), "high"),
    ],
    # Historic London 1928 cover (combat deepening 6, Nov 22): the
    # lab bench and the cabinet, for the plate encounter
    # (CE6_h28_london). Inside the London 1928 bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_London1928": [
        ("Cover_LabBench", (700, 500, 120), "low"),
        ("Cover_Cabinet", (1300, 100, 120), "high"),
    ],
    # Historic Pittsburgh cover (combat deepening 6, Nov 22): the
    # trial bench and the vial rack, for the order-of-work
    # encounter (CE6_h29_pittsburgh). Inside the Pittsburgh bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Pittsburgh1955": [
        ("Cover_TrialBench", (700, 500, 120), "low"),
        ("Cover_VialRack", (1300, 100, 120), "high"),
    ],
    # Historic London 1953 cover (combat deepening 6, Nov 22): the
    # darkroom tray and a shelf, for the photograph encounter
    # (CE6_h30_darkroom). Inside the London 1953 bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_London1953": [
        ("Cover_DarkroomTray", (700, 500, 120), "low"),
        ("Cover_Shelf", (1300, 100, 120), "high"),
    ],
    # Historic Boston 1876 cover (combat deepening 7, Nov 22): the
    # workbench and the telephone box, for the parts encounter
    # (CE7_h31_boston). Inside the Boston bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_Boston1876": [
        ("Cover_Workbench", (700, 500, 120), "low"),
        ("Cover_TelephoneBox", (1300, 100, 120), "high"),
    ],
    # Historic Menlo Park cover (combat deepening 7, Nov 22): the
    # lab bench and the dynamo, for the filaments encounter
    # (CE7_h32_menlo). Inside the Menlo Park bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_MenloPark1879": [
        ("Cover_LabBench", (700, 500, 120), "low"),
        ("Cover_Dynamo", (1300, 100, 120), "high"),
    ],
    # Historic Kitty Hawk cover (combat deepening 7, Nov 22): the
    # dune and the hangar, for the steps encounter
    # (CE7_h33_kittyhawk). Inside the Kitty Hawk bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_KittyHawk1903": [
        ("Cover_Dune", (700, 500, 120), "low"),
        ("Cover_Hangar", (1300, 100, 120), "high"),
    ],
    # Historic Harbour Grace cover (combat deepening 7, Nov 22):
    # the crate and the fuel drum, for the parts encounter
    # (CE7_h34_harbour). Inside the Harbour Grace bounds
    # (-2500..2500, -2000..2000).
    "L_Historic_HarbourGrace1932": [
        ("Cover_Crate", (700, 500, 120), "low"),
        ("Cover_FuelDrum", (1300, 100, 120), "high"),
    ],
    # Historic Moon cover (combat deepening 7, Nov 22): the lander
    # leg and a rock, for the steps encounter (CE7_h35_moon).
    # Inside the Moon bounds (-2500..2500, -2000..2000).
    "L_Historic_Moon1969": [
        ("Cover_LanderLeg", (700, 500, 120), "low"),
        ("Cover_Rock", (1300, 100, 120), "high"),
    ],
    # Hub cover (combat deepening 7, Nov 22): two points per hub
    # encounter, placed next to each quest beat's own checkpoint
    # inside the hub bounds (-3000..3000, -3000..3000). Downtown
    # (parlour counter / headstone, press table / type case),
    # Harbor (landing crate / pier post), and the yard by the
    # river (ice block / icehouse door).
    "L_Hub_Lakemont": [
        ("Cover_ParlourCounter", (1500, 2200, 120), "low"),
        ("Cover_Headstone", (2000, 2600, 120), "high"),
        ("Cover_LandingCrate", (-2000, -1600, 120), "low"),
        ("Cover_PierPost", (-2400, -2000, 120), "high"),
        ("Cover_PressTable", (700, 2000, 120), "low"),
        ("Cover_TypeCase", (300, 2400, 120), "high"),
        ("Cover_IceBlock", (-700, -2400, 120), "low"),
        ("Cover_IcehouseDoor", (-300, -2800, 120), "high"),
    ],
}


def nearest_cover(map_name, pos, max_dist=600.0):
    """Closest cover point within max_dist, or None."""
    best = None
    for label, centre, kind in COVER_POINTS.get(map_name, []):
        d = _dist(pos, centre)
        if d <= max_dist and (best is None or d < best[0]):
            best = (d, label, centre, kind)
    return best


def in_cover(map_name, pos, radius=150.0):
    """Is the player tucked behind a cover point (within radius of one)?"""
    return nearest_cover(map_name, pos, max_dist=radius) is not None


# --- firefights -------------------------------------------------------------
# Shooter profiles: spread is the miss radius in cm at 10 m; untrained
# civilians are 3x a Death Squad operative, and they carry little ammo.
SHOOTERS = {
    "josh": {"spread": 90.0, "ammo": 6, "damage": 34.0, "label": "Josh (untrained)"},
    "dylan": {"spread": 110.0, "ammo": 4, "damage": 25.0, "label": "Dylan (untrained)"},
    "charlie": {"spread": 110.0, "ammo": 4, "damage": 25.0, "label": "Charlie (untrained)"},
    "squad": {"spread": 30.0, "ammo": 30, "damage": 50.0, "label": "Death Squad operative"},
    "rivers": {"spread": 40.0, "ammo": 6, "damage": 50.0, "label": "Rivers (the ambush, ch. 8)"},
    "guard": {"spread": 45.0, "ammo": 12, "damage": 40.0, "label": "Rivers Industries guard"},
}
ENEMY_HEALTH = 100.0


def hit_chance(shooter, distance_cm, target_in_cover=False, target_moving=False):
    """Deterministic hit chance (0..1) — no RNG here, so the validator can
    check it. A real shot in the editor rolls against this number."""
    prof = SHOOTERS[shooter]
    base = 0.85
    base -= min(0.45, distance_cm / 2000.0 * 0.45)   # range falloff
    base -= min(0.30, prof["spread"] / 300.0)       # shaky aim
    if target_in_cover:
        base -= 0.35
    if target_moving:
        base -= 0.15
    return max(0.05, min(0.95, base))


class Firefight:
    """A staged firefight: waves of enemies, ammo, ducking. Pure.

    `waves` is a list of enemy counts per wave. fire() spends one round
    and returns (hit, message); the director rolls hit_chance() in the
    editor and calls fire(hit=True/False) with the result — offline the
    caller passes the outcome it wants to test. An enemy dies at 0 hp;
    the wave ends when every enemy in it is dead; the fight ends when
    every wave is clear. Ammo 0 = the fight is unwinnable by shooting:
    the director must offer the duck / run / hide path instead.
    """

    def __init__(self, shooter, waves):
        if shooter not in SHOOTERS:
            raise ValueError("unknown shooter %r" % shooter)
        if not waves or any(w < 1 for w in waves):
            raise ValueError("waves must be a non-empty list of enemy counts >= 1")
        self.shooter = shooter
        self.waves = list(waves)
        self.wave = 0
        self.ammo = SHOOTERS[shooter]["ammo"]
        self.enemies = [ENEMY_HEALTH] * self.waves[0]
        self.shots = 0
        self.hits = 0
        self.ducked = False

    @property
    def done(self):
        return self.wave >= len(self.waves)

    @property
    def wave_enemies_left(self):
        return sum(1 for hp in self.enemies if hp > 0)

    def duck(self):
        """Hit the deck: no shot this tick, incoming fire cannot hit.
        The elevator shootout (ch. 16) is won by ducking, not by aiming."""
        self.ducked = True
        return "Down. The glass holds — for now."

    def fire(self, hit, target_in_cover=False):
        """Spend one round. `hit` is the rolled outcome (the director
        rolls hit_chance() in the editor). Returns (ok, message)."""
        if self.done:
            return False, "The fight is over."
        if self.ammo <= 0:
            return False, "No ammo. Duck, run, or hide — shooting is done."
        self.ammo -= 1
        self.shots += 1
        self.ducked = False
        if not hit:
            return True, "Miss. (%d rounds left)" % self.ammo
        self.hits += 1
        # Hit the first living enemy in this wave.
        for i, hp in enumerate(self.enemies):
            if hp > 0:
                self.enemies[i] = max(0.0, hp - SHOOTERS[self.shooter]["damage"])
                break
        if self.wave_enemies_left == 0:
            self.wave += 1
            if self.done:
                return True, "Wave clear. The fight is over. (%d rounds left)" % self.ammo
            self.enemies = [ENEMY_HEALTH] * self.waves[self.wave]
            return True, "Wave clear. Next wave: %d. (%d rounds left)" % (
                self.waves[self.wave], self.ammo)
        return True, "Hit. (%d rounds left)" % self.ammo


# --- the spider (ch. 16) ------------------------------------------------------
SPIDER_SWEEP_SECONDS = 8.0    # one full laser sweep
SPIDER_BEAM_HALF_ANGLE = 12.0  # degrees — the beam is narrow, the room is not
HOLD_BREATH_SECONDS = 5.0      # hold your breath while the beam passes


class SpiderScan:
    """Hide-and-seek from the mech spider's laser. Pure.

    The beam sweeps back and forth across the room; `beam_angle(now)`
    is where it points. If the player is in the beam and not hidden,
    the spider converges (spotted). Holding your breath while the beam
    is on you buys time; a hide spot (desk / closet) is safe at any
    angle. This is a hide, never a kill — the spider cannot be shot.
    """

    def __init__(self, sweep_seconds=SPIDER_SWEEP_SECONDS):
        self.sweep = float(sweep_seconds)
        self.spotted = False
        self.breath_held = 0.0
        self.converging = False

    def beam_angle(self, t):
        """Beam angle in degrees, sweeping -70..+70 and back."""
        phase = (t % (2 * self.sweep)) / self.sweep  # 0..2
        if phase <= 1.0:
            return -70.0 + 140.0 * phase
        return 70.0 - 140.0 * (phase - 1.0)

    def step(self, t, player_angle, hidden=False, holding_breath=False, dt=0.1):
        """player_angle is the player's angle from the spider, in the
        same -70..+70 frame as beam_angle. Returns a status string."""
        if self.spotted:
            return "spotted"
        beam = self.beam_angle(t)
        in_beam = abs(beam - player_angle) <= SPIDER_BEAM_HALF_ANGLE
        if hidden:
            return "hidden"
        if not in_beam:
            self.breath_held = 0.0
            self.converging = False
            return "clear"
        if holding_breath:
            self.breath_held += dt
            if self.breath_held >= HOLD_BREATH_SECONDS:
                return "held — the beam passes"
            return "holding breath (%.1fs)" % self.breath_held
        self.converging = True
        return "in the beam — hold your breath or hide"


# --- the glass elevator (ch. 16) ----------------------------------------------
# Waves while the car moves: (wave, enemies, seconds). The car is glass;
# ducking is the defence. Picking a floor ends the set piece.
ELEVATOR_WAVES = [(1, 2, 6.0), (2, 3, 8.0), (3, 2, 6.0)]
ELEVATOR_FLOORS = ["Lobby", "Lab 2", "Lab 5 (the lab)"]


class ElevatorShootout:
    """The glass elevator under fire. Pure timing + state.

    The car moves floor to floor; each wave lasts its seconds, and a
    wave you are not ducked for costs you (the director tracks health /
    the retry). Ducking through a whole wave clears it. Picking a floor
    ends the ride — Lab 5 is the lab, and the only floor that advances
    the story; the others are a retry, not a death.
    """

    def __init__(self, waves=None):
        self.waves = list(waves or ELEVATOR_WAVES)
        self.wave = 0
        self.wave_t = 0.0
        self.ducked_this_wave = False
        self.done = False
        self.floor = None

    def step(self, dt, ducked):
        if self.done:
            return "done"
        self.wave_t += dt
        if ducked:
            self.ducked_this_wave = True
        _n, _enemies, seconds = self.waves[self.wave]
        if self.wave_t >= seconds:
            cleared = self.ducked_this_wave
            self.wave += 1
            self.wave_t = 0.0
            self.ducked_this_wave = False
            if self.wave >= len(self.waves):
                self.done = True
                return "waves over — pick a floor"
            return "wave %d %s" % (self.wave + 1, "ducked through" if cleared else "survived")
        return "wave %d, %.0fs left — duck" % (self.wave + 1, seconds - self.wave_t)

    def pick_floor(self, floor):
        if floor not in ELEVATOR_FLOORS:
            raise ValueError("unknown floor %r (try: %s)" % (floor, ", ".join(ELEVATOR_FLOORS)))
        if not self.done:
            return False, "The car is still under fire. Duck through the waves first."
        self.floor = floor
        if floor == "Lab 5 (the lab)":
            return True, "Lab 5. The doors open on the lab."
        return False, "%s — wrong floor. The car waits. Pick again." % floor


def validate_combat():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # sight cone: in front + close = seen; behind = not; in cover = not.
    if not can_see((0, 0, 0), 0.0, (500, 0, 0)):
        errors.append("can_see missed a player dead ahead at 500 cm")
    if can_see((0, 0, 0), 0.0, (-500, 0, 0)):
        errors.append("can_see saw a player behind the guard")
    if can_see((0, 0, 0), 0.0, (500, 0, 0), in_cover=True):
        errors.append("can_see saw a player in cover")
    if can_see((0, 0, 0), 0.0, (5000, 0, 0)):
        errors.append("can_see saw a player past sight range")
    d = Detection()
    d.step(1.0, True)
    if not (40.0 <= d.suspicion <= 50.0):
        errors.append("suspicion after 1 s seen is %s, expected ~45" % d.suspicion)
    d.noise(NOISE_GLASS)
    if d.suspicion < 80.0:
        errors.append("glass noise did not raise suspicion enough: %s" % d.suspicion)
    d.step(10.0, False)
    if d.suspicion >= 100.0:
        errors.append("suspicion did not decay while hidden")
    # cover: the campus desk is cover at its centre, not 1 km away.
    if nearest_cover("L_Josh_Campus", (800, 400, 120)) is None:
        errors.append("nearest_cover missed the campus desk")
    if nearest_cover("L_Josh_Campus", (0, 0, 120), max_dist=100.0) is not None:
        errors.append("nearest_cover found cover 800 cm away")
    # firefight: Josh, 6 rounds, waves [2, 1] — 3 hits kill 1 enemy each
    # (34 dmg x 3 = 102 > 100), so 9 hits would be needed; with 6 rounds
    # the fight is unwinnable by shooting alone, which is the point:
    # the director must offer duck/run. Check the ammo-out path instead.
    f = Firefight("josh", [1])
    for _ in range(3):
        ok, _m = f.fire(True)
        if not ok:
            errors.append("firefight rejected a hit with ammo left")
    if not f.done:
        errors.append("firefight did not end after 3 hits on 1 enemy (34x3=102)")
    if f.ammo != 3:
        errors.append("firefight ammo is %d after 3 shots, expected 3" % f.ammo)
    f = Firefight("josh", [1])
    for _ in range(6):
        f.fire(False)
    ok, _m = f.fire(True)
    if ok:
        errors.append("firefight let Josh shoot with 0 ammo")
    # spider: beam sweeps, holding breath 5 s passes, hidden is safe.
    sp = SpiderScan()
    if abs(sp.beam_angle(0.0) - (-70.0)) > 0.01:
        errors.append("spider beam does not start at -70 deg")
    if sp.step(0.0, 0.0, hidden=True) != "hidden":
        errors.append("spider spotted a hidden player")
    # elevator: duck through all waves, pick Lab 5.
    el = ElevatorShootout()
    for _ in range(3):
        el.step(6.0, True)
        el.step(2.0, True)
    if not el.done:
        errors.append("elevator did not finish after ducking all waves")
    ok, _m = el.pick_floor("Lobby")
    if ok:
        errors.append("elevator accepted the wrong floor")
    ok, _m = el.pick_floor("Lab 5 (the lab)")
    if not ok:
        errors.append("elevator rejected Lab 5 after the waves")
    return errors
