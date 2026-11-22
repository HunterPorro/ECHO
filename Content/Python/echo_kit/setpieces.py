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
    "lab_portal_cam": {
        "map": "L_Intro_Lab",
        "note": "Ch. 5: holds on the lab ring, then pushes in as the "
                "portal charges and the paper tears.",
        "waypoints": [(0, 0, 300), (1000, 0, 300), (2000, 0, 300)],
    },
    "far_bridge_cam": {
        "map": "L_Josh_FAR",
        "note": "Ch. 12: holds on the snowy bridge, then pushes in as "
                "the van stops and the doors open.",
        "waypoints": [(-1800, -1200, 300), (-1500, -1000, 300),
                      (-1200, -800, 300)],
    },
    "campus_lab_cam": {
        "map": "L_Josh_Campus",
        "note": "Ch. 17: holds on the lab door, then pushes in as the "
                "guards breach and the portal spins up.",
        "waypoints": [(2000, -500, 300), (2300, -200, 300), (2500, 0, 300)],
    },
    "gombe_mound_cam": {
        "map": "L_Historic_Gombe1960",
        "note": "H24: tracks the clearing from the south side while "
                "Jane watches the chimpanzee fish for termites.",
        "waypoints": [(0, -1500, 400), (1000, -1500, 400), (2000, -1500, 400)],
    },
    "courthouse_swap_cam": {
        "map": "L_Trial5_Courthouse1980s",
        "note": "T5: holds on the archive shelves, then pushes in on "
                "the desk while Rivers swaps the ruling.",
        "waypoints": [(0, -1200, 300), (500, -1200, 300), (1000, -1200, 300)],
    },
    "ledger_hold_cam": {
        "map": "L_Rivers_Office",
        "note": "RV7: holds on the office door, then pushes in on the "
                "desk while Rivers picks the file that must not survive.",
        "waypoints": [(-1800, 0, 300), (-1000, 0, 300), (0, 0, 300)],
    },
    "trial1_lock_cam": {
        "map": "L_Trial1_Riverside2008",
        "note": "Trial 1: holds on the bodega door, then pushes in on "
                "the lock while Rivers picks it and Tyler and John screen him.",
        "waypoints": [(1800, -700, 300), (2010, -700, 300)],
    },
    "hub_window_cam": {
        "map": "L_Hub_Lakemont",
        "note": "S4: holds on the ruined window, then pushes in while "
                "Josh looks through it at the before.",
        "waypoints": [(-2000, 2000, 300), (-1800, 2200, 300)],
    },
    "alexandria_proof_cam": {
        "map": "L_Historic_Alexandria300",
        "note": "H26: tracks the library from the scroll shelves while "
                "Euclid lays out the axioms and the Squad's agent closes in.",
        "waypoints": [(0, 300, 400), (1000, 300, 400)],
    },
    "wright_liftoff_cam": {
        "map": "L_Historic_KittyHawk1903",
        "note": "H33: tracks the rail from the dunes while the Flyer rolls and lifts.",
        "waypoints": [(0, 300, 300), (500, 300, 300), (1000, 300, 300)],
    },
    "moon_step_cam": {
        "map": "L_Historic_Moon1969",
        "note": "H35: holds on the Eagle's leg, then pushes in on the ladder while Armstrong descends.",
        "waypoints": [(0, 300, 300), (500, 300, 300), (1000, 300, 300)],
    },
    "press_run_cam": {
        "map": "L_Hub_Lakemont",
        "note": "S3: holds on the print shop door, then pushes in on the press while the night run prints.",
        "waypoints": [(0, 2200, 300), (300, 2200, 300), (500, 2200, 300)],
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
    "lab_portal": {
        "map": "L_Intro_Lab",
        "beat": "S01",
        "note": "Ch. 5: the lab ring charges, the paper tears, the "
                "portal opens for the first time. The surge is a state "
                "machine (PortalSurge): charge, surge, stabilise — an "
                "overload resets to the S01 checkpoint, never a death.",
        "fail": ("surge overload", "reset to the S01 checkpoint, the ring cools"),
        "events": [
            (0.0, "hold on the lab ring", "camera", "lab_portal_cam"),
            (1.0, "the ring charges", "sound", "portal hum rising, cables buzzing"),
            (2.0, "paper tears around the ring", "destruction",
             "the air tears like paper around the ring (RIPPLE_LOOK)"),
            (3.0, "slow motion as the portal opens", "slowmo", (0.3, 2.0)),
            (5.0, "light: portal core up", "light", ("PortalCore", 2.0)),
            (6.0, "shake", "shake", 0.5),
            (7.0, "Rivers: 'Time is like paper.'", "dialogue",
             "The portal holds. For the first time, it holds."),
        ],
    },
    "bridge_van": {
        "map": "L_Josh_FAR",
        "beat": "J12.1",
        "note": "Ch. 12: under the snowy bridge, the van comes. "
                "Headlights in the snow, the doors open, the F.A.R. "
                "pickup. Spotted by the patrol and the piece resets to "
                "the J12.1 checkpoint, never a death.",
        "fail": ("spotted by the patrol", "reset to the J12.1 checkpoint, back under the bridge"),
        "events": [
            (0.0, "hold on the snowy bridge", "camera", "far_bridge_cam"),
            (1.0, "headlights in the snow", "light", ("VanHeadlights", 1.5)),
            (2.0, "the van stops", "sound", "brakes in the snow, engine idle"),
            (3.0, "slow motion on the doors", "slowmo", (0.4, 1.5)),
            (4.5, "the doors open", "destruction",
             "snow falls off the van doors as they slide open"),
            (5.5, "Dylan: 'Get in. Now.'", "dialogue",
             "The van is warm. The bridge is not."),
        ],
    },
    "campus_siege": {
        "map": "L_Josh_Campus",
        "beat": "J17.1",
        "note": "Ch. 17: the guards breach the lab while Rivers "
                "remembers. A BreachRun state machine: approach, "
                "breach, hold, escape — caught in the open and the "
                "piece resets to the J17.1 checkpoint, never a death.",
        "fail": ("caught in the open", "reset to the J17.1 checkpoint, back behind the bench"),
        "events": [
            (0.0, "hold on the lab door", "camera", "campus_lab_cam"),
            (1.0, "the door comes down", "destruction",
             "lab door panel breaks, glass, dust"),
            (2.0, "slow motion on the breach", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.6),
            (4.5, "light: lab glow up", "light", ("LabGlow", 1.6)),
            (5.5, "Rivers: 'I caused all of this.'", "dialogue",
             "He remembers. Finally, he remembers."),
        ],
    },
    "gombe_mound": {
        "map": "L_Historic_Gombe1960",
        "beat": "H24B.4",
        "note": "H24: the termite mound, in the clearing. Jane watches "
                "the chimpanzee fish with a blade of grass while the "
                "Squad's agent closes in. A TermiteWatch state machine: "
                "watch, hold, move — spotted and the watch resets to "
                "the H24B.4 checkpoint, never a death.",
        "fail": ("spotted by the Squad's agent", "reset to the H24B.4 checkpoint, back behind the trees"),
        "events": [
            (0.0, "hold on the clearing", "camera", "gombe_mound_cam"),
            (1.0, "termites in the mound", "sound",
             "termites, leaves, a chimpanzee fishing with a blade of grass"),
            (2.0, "slow motion on the tool", "slowmo", (0.4, 1.5)),
            (3.5, "the agent moves", "shake", 0.5),
            (4.5, "light: forest dusk up", "light", ("ForestDusk", 1.4)),
            (5.5, "Jane: 'He made a tool.'", "dialogue",
             "The tool is the reason the Squad is here — and the reason Josh stays hidden."),
        ],
    },
    "courthouse_swap": {
        "map": "L_Trial5_Courthouse1980s",
        "beat": "T5B.3",
        "note": "T5: the archive, at night. Rivers swaps the ruling for "
                "a blank while the clerk walks the hall. The clerk turns "
                "and the piece resets to the T5B.3 checkpoint, never a death.",
        "fail": ("the clerk turns", "reset to the T5B.3 checkpoint, back behind the archive shelf"),
        "events": [
            (0.0, "hold on the archive", "camera", "courthouse_swap_cam"),
            (1.0, "the ruling, on the desk", "sound",
             "paper, a pen, the clerk's footsteps in the hall"),
            (2.0, "slow motion on the swap", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.4),
            (4.5, "light: desk lamp up", "light", ("CourthouseLamp", 1.5)),
            (5.5, "Rivers: 'Both copies. Or it does not work.'", "dialogue",
             "The decree will go through, and no one will know why it did not stop."),
        ],
    },
    "ledger_hold": {
        "map": "L_Rivers_Office",
        "beat": "RV7B.4",
        "note": "RV7: the office, the last night. Rivers picks the file "
                "that must not survive. The burn itself is never staged — "
                "it is a signature, never a scene. The phone rings and "
                "the piece resets to the RV7B.4 checkpoint, never a death.",
        "fail": ("the phone rings", "reset to the RV7B.4 checkpoint, back at the desk"),
        "events": [
            (0.0, "hold on the desk", "camera", "ledger_hold_cam"),
            (1.0, "the files, in a stack", "sound",
             "paper, rain on the window, the city below"),
            (2.0, "slow motion on the roster", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.3),
            (4.5, "light: desk lamp up", "light", ("OfficeNight", 1.5)),
            (5.5, "Rivers: 'The names are the file that matters.'", "dialogue",
             "The roster is set aside. Burned, or kept — either way, he said it out loud."),
        ],
    },
    "trial1_lock": {
        "map": "L_Trial1_Riverside2008",
        "beat": "B06",
        "note": "Trial 1: the bodega door, at night. Rivers picks the "
                "lock while Tyler and John screen him. A LockHold state "
                "machine: approach, pick, turn, open — the lock jams "
                "and the piece resets to the B06 checkpoint, never a death.",
        "fail": ("the lock jams", "reset to the B06 checkpoint, the door stays shut"),
        "events": [
            (0.0, "hold on the door", "camera", "trial1_lock_cam"),
            (1.0, "the pick, in the lock", "sound",
             "a pick, a tumbler, Tyler and John breathing behind you"),
            (2.0, "slow motion on the click", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.3),
            (4.5, "light: bare bulb up", "light", ("AlleyMoon", 1.4)),
            (5.5, "Rivers: 'Click. We are in.'", "dialogue",
             "The door opens. The bodega is dark, and the stairs are down."),
        ],
    },
    "hub_window": {
        "map": "L_Hub_Lakemont",
        "beat": "Q_S4_WINDOW.B3",
        "note": "S4: the ruined window. Josh looks through it at the "
                "before — Timeline Sight only, looking, never a rescue, "
                "never a fixed point. The light goes out and the piece "
                "resets to the Q_S4_WINDOW.B3 checkpoint, never a death.",
        "fail": ("the light goes out", "reset to the Q_S4_WINDOW.B3 checkpoint, back at the ruined window"),
        "events": [
            (0.0, "hold on the window", "camera", "hub_window_cam"),
            (1.0, "the window, before", "sound",
             "a woman, a letter, a meal — the before, through the glass"),
            (2.0, "slow motion on the sight", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.3),
            (4.5, "light: window lamp up", "light", ("WindowLamp", 1.5)),
            (5.5, "Josh: 'She is still there. In the before, she is still there.'", "dialogue",
             "Looking only. Nobody is rescued, nothing is saved — the window shows, it does not give."),
        ],
    },
    "alexandria_proof": {
        "map": "L_Historic_Alexandria300",
        "beat": "H26B.4",
        "note": "H26: the library, c. 300 BCE. Euclid lays out the "
                "axioms while the Squad's agent closes in. Spotted and "
                "the piece resets to the H26B.4 checkpoint, back behind "
                "the scroll shelf, never a death.",
        "fail": ("spotted by the Squad's agent", "reset to the H26B.4 checkpoint, back behind the scroll shelf"),
        "events": [
            (0.0, "hold on the proof", "camera", "alexandria_proof_cam"),
            (1.0, "the axioms, in order", "sound",
             "a stylus, a scroll, the agent's footsteps between the shelves"),
            (2.0, "slow motion on the proof", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.4),
            (4.5, "light: library lamp up", "light", ("LibraryLamp", 1.4)),
            (5.5, "Euclid: 'A proof, once written, cannot be unwritten.'", "dialogue",
             "The proof is the reason the Squad is here — and the reason Josh stays hidden."),
        ],
    },
    "wright_liftoff": {
        "map": "L_Historic_KittyHawk1903",
        "beat": "H33B.7",
        "note": "H33: the dunes, 1903. The Flyer rolls down the rail and "
                "lifts — twelve seconds. The liftoff is the hold itself "
                "(H33B.7): the propeller is bolted on, the rail runs, the "
                "machine leaves the ground. The wind dropping resets to "
                "the H33B.7 checkpoint, never a death.",
        "fail": ("the wind drops", "reset to the H33B.7 checkpoint, back on the dunes"),
        "events": [
            (0.0, "hold on the rail", "camera", "wright_liftoff_cam"),
            (1.0, "the Flyer rolls", "sound",
             "the rail, the wind, the propeller turning"),
            (2.0, "slow motion on the liftoff", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.5),
            (4.5, "light: dune sun up", "light", ("DuneSun", 1.4)),
            (5.5, "Wilbur: 'She flies. She actually flies.'", "dialogue",
             "Twelve seconds, and the photograph will say so."),
        ],
    },
    "moon_step": {
        "map": "L_Historic_Moon1969",
        "beat": "H35B.7",
        "note": "H35: the surface, 1969. The ladder, the boot, the dust. "
                "The step is the hold itself (H35B.7): the flight plan is "
                "read, the ladder is descended, the foot touches. Spotted "
                "and the piece resets to the H35B.7 checkpoint, back "
                "behind the Eagle leg, never a death. The step is lit by "
                "the sun only — no atmosphere, shadows black (graphics "
                "pass 10).",
        "fail": ("spotted by the Squad's agent", "reset to the H35B.7 checkpoint, back behind the Eagle leg"),
        "events": [
            (0.0, "hold on the ladder", "camera", "moon_step_cam"),
            (1.0, "the boot, on the rung", "sound",
             "a boot on a ladder, radio static, Houston in his ear"),
            (2.0, "slow motion on the step", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.3),
            (4.5, "light: moon sun up", "light", ("MoonSun", 1.4)),
            (5.5, "Armstrong: 'One small step for man.'", "dialogue",
             "The dust holds the print. The world is watching."),
        ],
    },
    "press_run": {
        "map": "L_Hub_Lakemont",
        "beat": "Q_S3_APPRENTICE.B3",
        "note": "S3: the print shop, at night. The press runs while the "
                "Squad van is out — the type is set, the sheet is printed, "
                "the van passes and the run stops. The van's search is "
                "never staged; the piece resets to the "
                "Q_S3_APPRENTICE.B3 checkpoint, back at the type case, "
                "never a death.",
        "fail": ("the Squad van passes", "reset to the Q_S3_APPRENTICE.B3 checkpoint, back at the type case"),
        "events": [
            (0.0, "hold on the press", "camera", "press_run_cam"),
            (1.0, "the type, set", "sound",
             "type in the case, ink on the rollers, the press turning"),
            (2.0, "slow motion on the first sheet", "slowmo", (0.4, 1.5)),
            (3.5, "shake", "shake", 0.3),
            (4.5, "light: press lamp up", "light", ("PressLamp", 1.5)),
            (5.5, "Apprentice: 'Squad posters by day. Ours by night.'", "dialogue",
             "The sheet comes off the press. FAR's words, in Squad ink."),
        ],
    },
}

# Set pieces added in the cinematics tranche (Nov 21): each carries a
# "fail" field — the condition and the checkpoint reset — which the
# validator requires. The four original pieces predate the field.
NEW_PIECES = ("lab_portal", "bridge_van", "campus_siege",
              "gombe_mound", "courthouse_swap", "ledger_hold",
              "trial1_lock", "hub_window", "alexandria_proof",
              "wright_liftoff", "moon_step", "press_run")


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


# ------------------------------------------------------- state machines
# The two new set pieces are state machines, not just event lists —
# the same shape as ConvoyChase. A fail never kills the player: it
# resets to the piece's beat checkpoint (the "fail" field on the spec)
# and the piece can be run again.
class PortalSurge:
    """The ch. 5 lab portal: charge the ring, ride the surge,
    stabilise it. An overload resets to the S01 checkpoint."""

    PHASES = ["idle", "charging", "surge", "stable"]

    def __init__(self):
        self.charge = 0.0
        self.phase = "idle"
        self.resets = 0

    def charge_ring(self, amount):
        """Add charge (0..100). Returns (ok, message)."""
        if self.phase == "stable":
            return False, "portal already stable"
        self.charge = min(100.0, self.charge + amount)
        self.phase = "charging"
        return True, "ring charging: %.0f%%" % self.charge

    def surge(self):
        """The paper tears and the portal opens — only at full charge."""
        if self.charge < 100.0:
            return False, "ring is only at %.0f%% — keep charging" % self.charge
        self.phase = "surge"
        return True, "SURGE — the paper tears, the portal opens"

    def stabilise(self):
        """Hold the portal open. Only from the surge."""
        if self.phase != "surge":
            return False, "no surge to stabilise"
        self.phase = "stable"
        return True, "portal stable — time is like paper, and it holds"

    def overload(self):
        """Surge overload: reset to the S01 checkpoint, never a death."""
        self.charge = 0.0
        self.phase = "idle"
        self.resets += 1
        return True, "OVERLOAD — reset to the S01 checkpoint, the ring cools"

    def status(self):
        return "portal surge: %s, charge %.0f%%, resets %d" % (
            self.phase, self.charge, self.resets)


class BreachRun:
    """The ch. 17 lab breach: approach, breach, hold, escape. Caught
    in the open and the run resets to the J17.1 checkpoint."""

    PHASES = ["approach", "breach", "hold", "escape"]

    def __init__(self):
        self.phase = "approach"
        self.resets = 0
        self.done = False

    def breach(self):
        """The guards come through the door."""
        if self.phase != "approach":
            return False, "breach already happened"
        self.phase = "breach"
        return True, "BREACH — the lab door comes down"

    def hold(self):
        """Hold behind the bench while Rivers remembers."""
        if self.phase != "breach":
            return False, "nothing to hold against yet"
        self.phase = "hold"
        return True, "HOLD — Rivers remembers, the guards hesitate"

    def escape(self):
        """Slip out to the portal while they hesitate."""
        if self.phase != "hold":
            return False, "cannot escape before the hold"
        self.phase = "escape"
        self.done = True
        return True, "ESCAPE — out to the portal, the breach is behind you"

    def caught(self):
        """Caught in the open: reset to the J17.1 checkpoint."""
        self.phase = "approach"
        self.resets += 1
        return True, "CAUGHT — reset to the J17.1 checkpoint, back behind the bench"

    def status(self):
        return "breach run: %s, resets %d%s" % (
            self.phase, self.resets, ", DONE" if self.done else "")


class TermiteWatch:
    """The H24 termite-mound watch: watch, hold, move. Spotted by the
    Squad's agent and the watch resets to the H24B.4 checkpoint."""

    PHASES = ["watch", "hold", "move"]

    def __init__(self):
        self.phase = "watch"
        self.resets = 0
        self.done = False

    def hold(self):
        """Hold behind the trees while the chimpanzee fishes."""
        if self.phase != "watch":
            return False, "nothing to hold against yet"
        self.phase = "hold"
        return True, "HOLD — the chimpanzee fishes, the agent waits"

    def move(self):
        """Slip to the next cover while the agent looks away."""
        if self.phase != "hold":
            return False, "cannot move before the hold"
        self.phase = "move"
        self.done = True
        return True, "MOVE — to the next cover, the mound behind you"

    def spotted(self):
        """Spotted by the Squad's agent: reset to the H24B.4 checkpoint."""
        self.phase = "watch"
        self.resets += 1
        return True, "SPOTTED — reset to the H24B.4 checkpoint, back behind the trees"

    def status(self):
        return "termite watch: %s, resets %d%s" % (
            self.phase, self.resets, ", DONE" if self.done else "")


class LockHold:
    """The Trial 1 lock pick: approach, pick, turn, open. The lock
    jams and the hold resets to the B06 checkpoint."""

    PHASES = ["approach", "picking", "turning", "open"]

    def __init__(self):
        self.phase = "approach"
        self.resets = 0
        self.done = False

    def pick(self):
        """Work the pick in the lock."""
        if self.phase != "approach":
            return False, "the pick is already in the lock"
        self.phase = "picking"
        return True, "PICK — the tumbler gives a little"

    def turn(self):
        """Turn the cylinder."""
        if self.phase != "picking":
            return False, "nothing to turn yet"
        self.phase = "turning"
        return True, "TURN — the cylinder moves"

    def open(self):
        """Open the door."""
        if self.phase != "turning":
            return False, "cannot open before the turn"
        self.phase = "open"
        self.done = True
        return True, "OPEN — click, the door opens"

    def jam(self):
        """The lock jams: reset to the B06 checkpoint."""
        self.phase = "approach"
        self.resets += 1
        return True, "JAMMED — reset to the B06 checkpoint, the door stays shut"

    def status(self):
        return "lock hold: %s, resets %d%s" % (
            self.phase, self.resets, ", DONE" if self.done else "")


def validate_setpieces():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    from . import historic_beats as HB
    from . import intro_beats as IB
    from . import josh_beats as JB
    from . import quest_beats as QB
    from . import rivers_beats as RVB
    from . import trial1_beats as T1B
    from . import trials_beats as TRB
    errors = []
    bounds_by_map = {}
    bounds_by_map.update(HB.MAP_BOUNDS)
    bounds_by_map.update(IB.MAP_BOUNDS)
    bounds_by_map.update(JB.MAP_BOUNDS)
    bounds_by_map.update(QB.MAP_BOUNDS)
    bounds_by_map.update(RVB.MAP_BOUNDS)
    bounds_by_map.update(TRB.MAP_BOUNDS)
    # Trial 1 has no MAP_BOUNDS table of its own: the measured extent
    # of its triggers/checkpoints (x -2640..2150, y -1440..3650).
    bounds_by_map["L_Trial1_Riverside2008"] = (-2700, 2200, -1500, 3700)

    def _beat(beat_id):
        return (IB.beat(beat_id) or JB.beat(beat_id) or TRB.beat(beat_id)
                or HB.beat(beat_id) or RVB.beat(beat_id)
                or QB.beat(beat_id) or T1B.beat(beat_id))

    for rid, rail in CAMERA_RAILS.items():
        if rail["map"] not in bounds_by_map:
            errors.append("camera rail %s names unknown map %s" % (rid, rail["map"]))
            continue
        bounds = bounds_by_map[rail["map"]][:4]
        if len(rail["waypoints"]) < 2:
            errors.append("camera rail %s has < 2 waypoints" % rid)
        for i, pt in enumerate(rail["waypoints"]):
            if not (bounds[0] <= pt[0] <= bounds[1] and bounds[2] <= pt[1] <= bounds[3]):
                errors.append("camera rail %s waypoint %d outside bounds" % (rid, i))
    for name, spec in PIECES.items():
        if spec["map"] not in bounds_by_map:
            errors.append("set piece %s names unknown map %s" % (name, spec["map"]))
        if _beat(spec["beat"]) is None:
            errors.append("set piece %s names unknown beat %s" % (name, spec["beat"]))
        if name in NEW_PIECES:
            fail = spec.get("fail")
            if not fail or len(fail) != 2 or "checkpoint" not in fail[1]:
                errors.append("set piece %s has no checkpoint fail state" % name)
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
    # the three new pieces play their events in order and finish
    for pname in NEW_PIECES:
        piece = SetPiece(pname)
        events = piece.play_all()
        if len(events) != len(PIECES[pname]["events"]) or not piece.done:
            errors.append("%s did not play all its events" % pname)
        if piece_for_beat(PIECES[pname]["beat"]) is None:
            errors.append("piece_for_beat is wrong for %s" % PIECES[pname]["beat"])
    # PortalSurge, played offline: charge, surge, stabilise; overload resets
    surge = PortalSurge()
    ok, _msg = surge.surge()
    if ok:
        errors.append("portal surge fired below full charge")
    ok, _msg = surge.charge_ring(60.0)
    if not ok or surge.charge != 60.0:
        errors.append("portal charge did not reach 60%%")
    ok, _msg = surge.charge_ring(40.0)
    if not ok:
        errors.append("portal charge did not reach 100%%")
    ok, _msg = surge.surge()
    if not ok or surge.phase != "surge":
        errors.append("portal surge did not fire at full charge")
    ok, _msg = surge.stabilise()
    if not ok or surge.phase != "stable":
        errors.append("portal did not stabilise after the surge")
    surge2 = PortalSurge()
    surge2.charge_ring(100.0)
    surge2.surge()
    ok, _msg = surge2.overload()
    if not ok or surge2.phase != "idle" or surge2.charge != 0.0 or surge2.resets != 1:
        errors.append("portal overload did not reset to the S01 checkpoint")
    # BreachRun, played offline: breach, hold, escape; caught resets
    run = BreachRun()
    ok, _msg = run.hold()
    if ok:
        errors.append("breach run held before the breach")
    ok, _msg = run.breach()
    if not ok or run.phase != "breach":
        errors.append("breach run did not breach")
    ok, _msg = run.escape()
    if ok:
        errors.append("breach run escaped before the hold")
    ok, _msg = run.hold()
    if not ok or run.phase != "hold":
        errors.append("breach run did not hold")
    ok, _msg = run.escape()
    if not ok or not run.done:
        errors.append("breach run did not escape")
    run2 = BreachRun()
    run2.breach()
    ok, _msg = run2.caught()
    if not ok or run2.phase != "approach" or run2.resets != 1:
        errors.append("breach run caught did not reset to the J17.1 checkpoint")
    # TermiteWatch, played offline: watch, hold, move; spotted resets
    watch = TermiteWatch()
    ok, _msg = watch.move()
    if ok:
        errors.append("termite watch moved before the hold")
    ok, _msg = watch.hold()
    if not ok or watch.phase != "hold":
        errors.append("termite watch did not hold")
    ok, _msg = watch.move()
    if not ok or not watch.done:
        errors.append("termite watch did not move")
    watch2 = TermiteWatch()
    watch2.hold()
    ok, _msg = watch2.spotted()
    if not ok or watch2.phase != "watch" or watch2.resets != 1:
        errors.append("termite watch spotted did not reset to the H24B.4 checkpoint")
    # LockHold, played offline: pick, turn, open; jam resets
    lock = LockHold()
    ok, _msg = lock.turn()
    if ok:
        errors.append("lock hold turned before the pick")
    ok, _msg = lock.pick()
    if not ok or lock.phase != "picking":
        errors.append("lock hold did not pick")
    ok, _msg = lock.open()
    if ok:
        errors.append("lock hold opened before the turn")
    ok, _msg = lock.turn()
    if not ok or lock.phase != "turning":
        errors.append("lock hold did not turn")
    ok, _msg = lock.open()
    if not ok or not lock.done:
        errors.append("lock hold did not open")
    lock2 = LockHold()
    lock2.pick()
    ok, _msg = lock2.jam()
    if not ok or lock2.phase != "approach" or lock2.resets != 1:
        errors.append("lock hold jam did not reset to the B06 checkpoint")
    return errors
