"""A01 night drive — vehicle scaffolding, pure data + a drive session.

Status, stated plainly: SCAFFOLDING, not a playable vehicle yet.
ChaosVehiclesPlugin is enabled in ECHO.uproject and there is no vehicle
system at all (no WheeledVehicle Blueprint, no car mesh, no vehicle
input mapping). A real drive needs those assets, which cannot be authored
as text — that is a laptop step, listed in Docs/game-systems.md.

What this module DOES build, so that step is mechanical:
  - VEHICLE: the spec for Rivers' car on A01 — route, speeds, headlights,
    park point — in the same data shape as the beat/trigger data
  - DriveSession: a pure state machine (idle -> driving -> parked) that
    moves a position along the route at a capped speed, with throttle /
    brake / steer inputs, a park check, and a "too fast in the rain"
    warning. The offline validator runs a whole drive through it.
  - director hooks: `drive_available(w)` (is there an actor tagged
    ECHO.Vehicle.A01 in the world?) and `possess_note()` — the intro
    director uses the DriveSession when the vehicle exists and falls
    back to the current walk objective when it does not, so A01 stays
    playable today and becomes a drive the moment the Blueprint lands.

The route: Rivers leaves the house (PlayerStart, -400, 0), drives the
street to the killers' house, and parks down the street at (200, 0) —
the A01 trigger centre in intro_beats.py. The street is the killers'
map (X -600..2400, Y -1000..1000); every waypoint is inside it.
"""
try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

import math

MAP_KILLERS = "L_Intro_KillersHouse"
VEHICLE_TAG = "ECHO.Vehicle.A01"
# The Blueprint the laptop step creates (Chaos WheeledVehicle, template
# car mesh until the Echo car mesh lands — see Kit/ASSETS.md).
VEHICLE_BLUEPRINT = "/Game/ECHO/Vehicles/BP_RiversCar.BP_RiversCar"

# Route: (x, y, z) waypoints, street level. Park point is the last one.
ROUTE = [(-400, 0, 0), (-200, 0, 0), (0, 0, 0), (200, 0, 0)]
PARK_POINT = (200, 0, 0)
PARK_RADIUS = 150.0       # cm — inside this of the park point, you are parked
MAX_SPEED = 600.0         # cm/s (~21 km/h, a quiet residential street in the rain)
RAIN_SPEED = 350.0        # cm/s — above this in the rain, the director warns
ACCEL = 400.0             # cm/s^2
BRAKE = 900.0             # cm/s^2

VEHICLE = {
    "map": MAP_KILLERS, "blueprint": VEHICLE_BLUEPRINT, "tag": VEHICLE_TAG,
    "route": ROUTE, "park_point": PARK_POINT, "park_radius": PARK_RADIUS,
    "max_speed": MAX_SPEED, "rain_speed": RAIN_SPEED,
    "headlights": {"label": "CarHeadlights", "kelvin": 4500, "cd": 800, "radius": 2500},
    "note": "SCAFFOLDING: no WheeledVehicle asset exists yet. Build BP_RiversCar "
            "from the Chaos vehicle template on the laptop, tag it ECHO.Vehicle.A01, "
            "and the intro director's A01 beat will drive it.",
}


def _dist(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


class DriveSession:
    """A drive along ROUTE. Pure. `update(dt, throttle, brake, steer)`
    returns (pos, speed, status) where status is 'driving' | 'parked' |
    'too_fast' (a warning, not a fail — the rain, not a wall)."""

    def __init__(self, route=None):
        self.route = [tuple(w) for w in (route or ROUTE)]
        self.pos = self.route[0]
        self.idx = 1
        self.speed = 0.0
        self.parked = False
        self.warned_fast = False

    def update(self, dt, throttle=1.0, brake=False, steer=0.0):
        """throttle 0..1, brake bool, steer -1..1 (steer is recorded, the
        route is a street so the car follows it — a full steering model
        needs the Chaos vehicle, not this session)."""
        if self.parked:
            return self.pos, 0.0, "parked"
        if brake:
            self.speed = max(0.0, self.speed - BRAKE * dt)
        else:
            self.speed = min(MAX_SPEED, self.speed + ACCEL * float(throttle) * dt)
        remaining = self.speed * dt
        while remaining > 0 and self.idx < len(self.route):
            target = self.route[self.idx]
            d = _dist(self.pos, target)
            if d <= remaining:
                self.pos = target
                remaining -= d
                self.idx += 1
            else:
                k = remaining / d
                self.pos = (self.pos[0] + (target[0] - self.pos[0]) * k,
                            self.pos[1] + (target[1] - self.pos[1]) * k,
                            self.pos[2] + (target[2] - self.pos[2]) * k)
                remaining = 0
        status = "driving"
        if self.speed > RAIN_SPEED and not self.warned_fast:
            self.warned_fast = True
            status = "too_fast"
        if _dist(self.pos, PARK_POINT) <= PARK_RADIUS and self.idx >= len(self.route):
            self.parked = True
            self.speed = 0.0
            status = "parked"
        return self.pos, self.speed, status


def drive_available(w):
    """Editor: is there a vehicle actor tagged ECHO.Vehicle.A01?"""
    if unreal is None or w is None:
        return False
    try:
        actors = unreal.GameplayStatics.get_all_actors_with_tag(w, unreal.Name(VEHICLE_TAG)) or []
        return len(actors) > 0
    except Exception:
        return False


def possess_note():
    """What the director tells the player when the vehicle is missing."""
    return "No vehicle yet (BP_RiversCar is a laptop step) — walking the route. The drive is scaffolded in vehicles.py."


def validate_vehicles():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    if ROUTE[0] != (-400, 0, 0):
        errors.append("vehicle route does not start at the A01 PlayerStart")
    if ROUTE[-1] != PARK_POINT:
        errors.append("vehicle route does not end at the park point")
    for i, (x, y, _z) in enumerate(ROUTE):
        if not (-600 <= x <= 2400 and -1000 <= y <= 1000):
            errors.append("vehicle route waypoint %d (%s, %s) is outside the killers map" % (i, x, y))
    if not (0 < RAIN_SPEED < MAX_SPEED):
        errors.append("rain speed %s is not below max speed %s" % (RAIN_SPEED, MAX_SPEED))
    # a full-throttle drive parks in a sane time and warns about the rain
    d = DriveSession()
    saw_fast = False
    for _ in range(600):
        _pos, _speed, status = d.update(0.1, throttle=1.0)
        if status == "too_fast":
            saw_fast = True
        if status == "parked":
            break
    else:
        errors.append("drive session did not park in 60 s at full throttle")
    if not d.parked:
        errors.append("drive session did not end parked")
    if not saw_fast:
        errors.append("drive session never warned about rain speed")
    # braking stops the car
    d = DriveSession()
    d.update(0.5, throttle=1.0)
    _pos, speed, _s = d.update(1.0, throttle=0.0, brake=True)
    if speed != 0.0:
        errors.append("braking did not stop the car (speed %.0f)" % speed)
    return errors
