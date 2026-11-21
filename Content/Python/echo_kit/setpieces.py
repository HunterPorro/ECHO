"""Set pieces — scripted destruction, chase cameras, slow motion, and
the Code Red Convoy chase (ch. 10) + the Severed Line (ch. 11b).

Pure Python director logic, no `unreal` import. A SetPiece is a timed
list of staged events; the runtime plays them in order while the beat
runs. The convoy is a state machine (ConvoyChase) that the director
drives with D.ram() / D.defib() and the chase camera rails.

Event kinds:
    destruction   a prop / track / building is torn, shredded or erased
                  (the paper-tear ripple look — visual_design.RIPPLE_LOOK)
    camera        cut to a chase-camera rail (CAMERA_RAILS) for the shot
    slowmo        time scale drops to `factor` for `seconds`
    shake         camera shake, strength 0..1
    light         a lighting cue (label + multiplier, lighting.py)
    sound         a sound cue name — no audio asset is bundled; the
                  laptop wires these to MetaSounds / Sound Cues
    dialogue      a line the director prints on screen

SLOW MOTION is a director time scale, not a player power: it fires on
scripted beats (the PIT flip, the track tear) and ends on its own.

LAPTOP STEPS: the destruction needs Chaos destruction geometry (or
the paper-tear ripple material on the props), the chase cameras need
CineCameraActors on the rails, the helicopter needs a mesh + rotor
Niagara, and the ambulance / ram cars need BP_Convoy / BP_RamCar
(vehicles.py DriveSession is the scaffold until then — the chase
plays as a walk objective in PIE and the director says so).
"""

# Chase-camera rails: rail id -> [(x, y, z), ...] waypoints, all inside
# L_Josh_Riverside bounds (-3000..3000, -3000..3000). The camera
# dollies along the rail while the set piece runs.
CAMERA_RAILS = {
    "convoy_chase_cam": {
        "map": "L_Josh_Riverside",
        "note": "Ch. 10: tracks the ambulance down the convoy road, "
                "y -1400, looking north at the road.",
        "waypoints": [(0, -1400, 300), (500, -1400, 300),
                      (1000, -1400, 300), (1500, -1400, 300)],
    },
    "severed_line_cam": {
        "map": "L_Josh_Riverside",
        "note": "Ch. 11b: tracks the train from the south side while "
                "the track tears ahead of it.",
        "waypoints": [(0, -2400, 400), (1000, -2400, 400), (2000, -2400, 400)],
    },
    "chicago_raid_cam": {
        "map": "L_Josh_Riverside",
        "note": "Ch. 8: holds on the Chicago flat door, then pushes in "
                "on the breach.",
        "waypoints": [(2200, -2800, 300), (2500, -2800, 300)],
    },
    "robbery_ambush_cam": {
        "map": "L_Josh_Riverside",
        "note": "Ch. 8: holds on the dark house, then cuts to the porch "
                "when Rivers moves.",
        "waypoints": [(-2800, -1800, 300), (-2500, -1800, 250)],
    },
}

EVENT_KINDS = ("destruction", "camera", "slowmo", "shake", "light", "sound", "dialogue")

# SetPiece spec: name -> {map, beat, note, events}
# An event is (t_seconds, label, kind, detail). slowmo detail is
# (factor, seconds); camera detail is a rail id; light detail is
# (label, multiplier); everything else is free text.
PIECES = {
    "severed_line": {
        "map": "L_Josh_Riverside",
        "beat": "J11B.7",
        "note": "Ch. 11b: the station erases behind Josh as he lands. "
                "The paper-tear wave (12 s in J11B.2) reaches the "
                "station and takes it — track, platform, roof, in order.",
        "events": [
            (0.0, "the tear reaches the station", "destruction",
             "track tears ahead of the platform, paper-tear ripple"),
            (1.0, "chase camera on the rail", "camera", "severed_line_cam"),
            (2.0, "the platform shreds", "destruction",
             "StationPlatform prop shreds into 40 pieces (RIPPLE_LOOK)"),
            (3.0, "slow motion as the roof goes", "slowmo", (0.25, 2.0)),
            (5.0, "the roof collapses", "destruction",
             "station roof folds, dust, no fire"),
            (6.0, "shake", "shake", 0.6),
            (7.0, "the line is gone", "destruction",
             "ElevatedTrack behind the station dissolves"),
            (8.0, "light drops", "light", ("TrainSparks", 0.3)),
            (9.0, "Josh: 'It is gone. All of it.'", "dialogue",
             "Josh, on solid ground that was not there a minute ago"),
        ],
    },
    "chicago_raid": {
        "map": "L_Josh_Riverside",
        "beat": "J08.1",
        "note": "Ch. 8: the squad stacks on the Chicago flat door. The "
                "breach is staged — the player is Unit 14, the door "
                "coming down is scripted, not a choice.",
        "events": [
            (0.0, "stack on the door", "camera", "chicago_raid_cam"),
            (1.0, "the door comes down", "destruction",
             "ChicagoFlatWall door panel breaks, dust"),
            (2.0, "slow motion on the entry", "slowmo", (0.4, 1.5)),
            (3.0, "shake", "shake", 0.5),
            (4.0, "squad leader: 'Clear.'", "dialogue",
             "The apartment is quiet. Too quiet."),
        ],
    },
    "robbery_ambush": {
        "map": "L_Josh_Riverside",
        "beat": "J08.7",
        "note": "Ch. 8: Rivers waits in the dark of his own house and "
                "takes the burglars. Staged — the ambush is the fixed "
                "point that saves Isabella, not a player choice.",
        "events": [
            (0.0, "hold on the dark house", "camera", "robbery_ambush_cam"),
            (1.0, "a floorboard", "sound", "floorboard creak, then nothing"),
            (2.0, "Rivers moves", "slowmo", (0.4, 1.5)),
            (3.0, "light: porch lamp on", "light", ("HousePorchLamp", 1.6)),
            (4.0, "Isabella's car in the drive", "dialogue",
             "She comes home. She takes her medicine. She lives."),
        ],
    },
    "convoy_ram": {
        "map": "L_Josh_Riverside",
        "beat": "J10.2",
        "note": "Ch. 10: the first ram. The German car hits the "
                "ambulance, Josh PITs it, slow motion on the flip.",
        "events": [
            (0.0, "the ram car closes", "camera", "convoy_chase_cam"),
            (1.0, "impact", "shake", 0.8),
            (1.5, "PIT — slow motion", "slowmo", (0.2, 2.0)),
            (3.5, "the escort flips", "destruction",
             "RamCar flips, slow motion, convoy keeps moving"),
            (5.0, "helicopter overhead", "sound", "rotor wash, then the radio"),
        ],
    },
}


class SetPiece:
    """One staged set piece, played as a timed event list."""

    def __init__(self, name):
        if name not in PIECES:
            raise ValueError("unknown set piece %s" % name)
        self.name = name
        self.spec = PIECES[name]
        self.events = sorted(self.spec["events"], key=lambda e: e[0])
        self.played = 0
        self.done = False

    def play(self, t):
        """Events due by time t (seconds since the beat started).
        Returns the newly due events, in order."""
        due = [e for e in self.events[self.played:] if e[0] <= t]
        self.played += len(due)
        if self.played >= len(self.events):
            self.done = True
        return due

    def play_all(self):
        """The whole event list, in order (offline / validator)."""
        self.played = len(self.events)
        self.done = True
        return list(self.events)

    def status(self):
        return "%s: %d/%d events played%s" % (
            self.name, self.played, len(self.events),
            ", DONE" if self.done else "")


def piece_for_beat(beat_id):
    """The SetPiece for a beat, or None if the beat has none."""
    for name, spec in PIECES.items():
        if spec["beat"] == beat_id:
            return SetPiece(name)
    return None


# ---------------------------------------------------------------- convoy
# The Code Red Convoy chase (ch. 10): the armored ambulance runs the
# convoy road (South district, y -1000) from the wheel (x 0) to the
# gates (x 1500), under fire, with a helicopter overhead and Rivers
# seizing in the back. The chase is a state machine: the director
# advances it with ram() (PIT), defib() (Rivers' blurry first-person
# view, vision 0.2 -> 1.0 over 5 beats) and the beat triggers move it
# down the road. No vehicle asset exists yet (BP_Convoy is a laptop
# step), so in PIE the chase is a walk objective and the director says
# so — the state machine is the chase, the asset is the art.
CONVOY_ROUTE = [(0, -1000, 120), (500, -1000, 120),
                (1000, -1000, 120), (1500, -1000, 120)]
CONVOY_PHASES = ["approach", "ram", "pit", "heli", "defib", "gates"]
CONVOY_SPEED_START = 1500.0   # cm/s — ~54 km/h, an armored ambulance in a chase
CONVOY_SPEED_MIN = 600.0      # cm/s — it never stops, it never crawls
DEFIB_BEATS = 5               # defib charges: vision 0.2 -> 1.0


class ConvoyChase:
    """The ch. 10 convoy chase: route, speed, rams, PIT, defib."""

    def __init__(self):
        self.pos = 0            # index into CONVOY_ROUTE
        self.speed = CONVOY_SPEED_START
        self.phase = "approach"
        self.rams = 0
        self.pits = 0
        self.defib_beats = 0
        self.vision = 1.0       # Rivers' first-person view clarity (1.0 = clear)
        self.done = False

    def location(self):
        return CONVOY_ROUTE[self.pos]

    def advance(self):
        """Move one waypoint down the road. Returns (ok, message)."""
        if self.done:
            return False, "convoy already at the gates"
        if self.pos + 1 >= len(CONVOY_ROUTE):
            self.phase = "gates"
            self.done = True
            return True, "THE GATES — helicopter cover, Rivers is still breathing"
        self.pos += 1
        self.phase = CONVOY_PHASES[min(self.pos, len(CONVOY_PHASES) - 1)]
        return True, "convoy waypoint %d/%d (%s), speed %.0f cm/s" % (
            self.pos + 1, len(CONVOY_ROUTE), self.phase, self.speed)

    def ram(self):
        """A ram car hits the ambulance: speed drops, slow motion fires."""
        if self.done:
            return False, "convoy already at the gates"
        self.rams += 1
        self.speed = max(CONVOY_SPEED_MIN, self.speed - 300.0)
        if self.phase in ("approach", "ram"):
            self.phase = "ram"
        return True, "RAMMED (%d) — slow motion, speed now %.0f cm/s" % (self.rams, self.speed)

    def pit(self):
        """PIT the escort car: it flips, slow motion, convoy keeps moving."""
        if self.done:
            return False, "convoy already at the gates"
        self.pits += 1
        self.phase = "pit"
        return True, "PIT — the escort flips, slow motion, convoy keeps moving"

    def defib(self):
        """One defib beat on Rivers: his blurry first-person view clears
        a little. Vision 0.2 -> 1.0 over DEFIB_BEATS beats."""
        if self.defib_beats >= DEFIB_BEATS:
            return False, "defib done — Rivers' vision is clear"
        self.defib_beats += 1
        self.phase = "defib"
        self.vision = 0.2 + 0.8 * (self.defib_beats / float(DEFIB_BEATS))
        return True, "DEFIB %d/%d — Rivers' vision %.1f (blurry first-person)" % (
            self.defib_beats, DEFIB_BEATS, self.vision)

    def heli(self):
        """Helicopter support walks fire ahead of the convoy."""
        if self.done:
            return False, "convoy already at the gates"
        self.phase = "heli"
        return True, "HELICOPTER — cover fire ahead, the road to the gates is open"

    def status(self):
        return "convoy: %s, waypoint %d/%d, speed %.0f cm/s, rams %d, pits %d, defib %d/%d, vision %.1f%s" % (
            self.phase, self.pos + 1, len(CONVOY_ROUTE), self.speed,
            self.rams, self.pits, self.defib_beats, DEFIB_BEATS, self.vision,
            ", AT THE GATES" if self.done else "")


def validate_setpieces():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    from . import josh_beats as JB
    errors = []
    for rid, rail in CAMERA_RAILS.items():
        if rail["map"] not in JB.MAP_BOUNDS:
            errors.append("camera rail %s names unknown map %s" % (rid, rail["map"]))
            continue
        bounds = JB.MAP_BOUNDS[rail["map"]][:4]
        if len(rail["waypoints"]) < 2:
            errors.append("camera rail %s has < 2 waypoints" % rid)
        for i, pt in enumerate(rail["waypoints"]):
            if not (bounds[0] <= pt[0] <= bounds[1] and bounds[2] <= pt[1] <= bounds[3]):
                errors.append("camera rail %s waypoint %d outside bounds" % (rid, i))
    for name, spec in PIECES.items():
        if spec["map"] not in JB.MAP_BOUNDS:
            errors.append("set piece %s names unknown map %s" % (name, spec["map"]))
        if JB.beat(spec["beat"]) is None:
            errors.append("set piece %s names unknown beat %s" % (name, spec["beat"]))
        prev_t = -1.0
        for t, label, kind, detail in spec["events"]:
            if kind not in EVENT_KINDS:
                errors.append("set piece %s event %s kind %s unknown" % (name, label, kind))
            if t < prev_t:
                errors.append("set piece %s events out of order at %s" % (name, label))
            prev_t = t
            if kind == "camera" and detail not in CAMERA_RAILS:
                errors.append("set piece %s event %s names unknown rail %s" % (name, label, detail))
            if kind == "slowmo":
                factor, seconds = detail
                if not (0.05 <= factor <= 0.9) or seconds <= 0:
                    errors.append("set piece %s event %s slowmo %s out of range" % (name, label, detail))
            if kind == "shake" and not (0 < detail <= 1.0):
                errors.append("set piece %s event %s shake %s out of range" % (name, label, detail))
        if not spec["events"]:
            errors.append("set piece %s has no events" % name)
    # the convoy route runs the road, in order, inside the map
    bounds = JB.MAP_BOUNDS["L_Josh_Riverside"][:4]
    for i, pt in enumerate(CONVOY_ROUTE):
        if not (bounds[0] <= pt[0] <= bounds[1] and bounds[2] <= pt[1] <= bounds[3]):
            errors.append("convoy route waypoint %d outside Riverside bounds" % i)
    xs = [pt[0] for pt in CONVOY_ROUTE]
    if xs != sorted(xs):
        errors.append("convoy route does not run west to east")
    if CONVOY_ROUTE[0][0] != 0 or CONVOY_ROUTE[-1][0] != 1500:
        errors.append("convoy route does not run from the wheel (x 0) to the gates (x 1500)")
    if len(CONVOY_PHASES) != 6:
        errors.append("convoy has %d phases, expected 6" % len(CONVOY_PHASES))
    # a full chase, played offline: ram, PIT, defib to clear vision, gates
    chase = ConvoyChase()
    ok, _msg = chase.ram()
    if not ok or chase.speed != CONVOY_SPEED_START - 300.0:
        errors.append("convoy ram did not drop the speed by 300")
    ok, _msg = chase.pit()
    if not ok or chase.pits != 1:
        errors.append("convoy PIT did not register")
    for _ in range(DEFIB_BEATS):
        ok, _msg = chase.defib()
        if not ok:
            errors.append("convoy defib stopped early")
            break
    if chase.vision != 1.0:
        errors.append("convoy defib did not clear Rivers' vision to 1.0")
    ok, _msg = chase.defib()
    if ok:
        errors.append("convoy defib allowed a 6th beat")
    while not chase.done:
        ok, _msg = chase.advance()
        if not ok and not chase.done:
            errors.append("convoy advance stalled before the gates")
            break
    if not chase.done or chase.phase != "gates":
        errors.append("convoy did not end at the gates")
    # a set piece plays its events in order and finishes
    piece = SetPiece("severed_line")
    played = piece.play_all()
    if len(played) != len(PIECES["severed_line"]["events"]) or not piece.done:
        errors.append("severed_line did not play all its events")
    if piece_for_beat("J11B.7") is None or piece_for_beat("J07.1") is not None:
        errors.append("piece_for_beat is wrong for J11B.7 / J07.1")
    return errors
