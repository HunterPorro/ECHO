"""Rescue anchors — Hunter's Nov 21, 2026 instruction: make ECHO longer
than the ~8-12 hour estimate with more time-travel side quests in the past
where the main character can save historic figures the Death Squad is
trying to kill (e.g. ancient China), with ripples back in the present.

Pure data + a pure director, no `unreal` import. Three rescue side
quests, each 3-4 beats, unlocked after ch. 13b (the field rig), played on
anchor maps, returning to ch. 13b when done. Josh stays on 13b throughout
— rescue quests never set `gs.chapter`, exactly like the observation
anchors in anchors_beats.py.

The rule that makes these safe (design doc ch. 5, bent once, on purpose):
    - The main-story fixed points (Isabella's death, Cortaz's death,
      Ava's death, the Capone erasure, Rivers' suicide) stay fixed and
      are still enforced by time_travel.touch_fixed_point.
    - The Khan erasure is the ONE exception Hunter approved on Nov 21:
      the Death Squad is trying to kill young Temujin (Genghis Khan as a
      child) and Josh can save him. The rescue is warn / hide / misdirect
      ONLY. No child is ever harmed, no killing is playable, no combat
      against a child exists anywhere in this module — the validator
      enforces that. A 1939 Germany rescue was deliberately NOT built
      (sensitive territory, Hunter did not ask for that one specifically;
      it needs his explicit call on who and where).
    - A rescue always succeeds as a rescue (the figure lives). Whether
      the present REMEMBERS it is a separate micro-ripple, and only
      sticks if Josh warned the figure first (the warn choice sets a
      flag via dialogue.CHOICE_EFFECTS; the final beat applies the
      ripple only when the flag is set). R3 (the Chicago boy) has no
      warn gate — the boy is hidden and walked to the streetcar directly.

Maps: R1 Chang'an (new greybox map L_Anchor_Changan), R2 Steppe (new
greybox map L_Anchor_Steppe), R3 Chicago (existing L_Anchor_Chicago1900s,
the A4 map). The greybox geometry for the two new maps lives in
anchors_levels.py, keyed by the same map names; the anchors validator
checks their districts / props / lights / NPCs.
"""
from . import anchors_beats as AB
from . import game_state as GS
from . import time_travel as TT

MAP_R1 = "L_Anchor_Changan"
MAP_R2 = "L_Anchor_Steppe"
# R3 reuses the early-1900s Chicago map (anchors_beats.MAP_A4).

QUESTS = {
    "RQ_CHINA": {"name": "The Scholar of Chang'an", "anchor": "R1", "map": MAP_R1,
                 "era": "Tang dynasty Chang'an, 8th century",
                 "summary": "The Death Squad is hunting the court astronomer. Warn him, hide him, misdirect the squad, walk him to the gate.",
                 "ripple": ("R1", "save_scholar"), "warn_flag": "warned_scholar"},
    "RQ_KHAN": {"name": "The Boy on the Steppe", "anchor": "R2", "map": MAP_R2,
                "era": "Mongolia, 1100s",
                "summary": "The Death Squad is hunting young Temujin. Warn the camp, hide the boy in the felt tents, lead the squad away. No child is harmed; no killing is playable.",
                "ripple": ("R2", "save_temujin"), "warn_flag": "warned_camp"},
    "RQ_CHICAGO": {"name": "The Neighbour Boy", "anchor": "R3", "map": AB.MAP_A4,
                   "era": "early-1900s Chicago",
                   "summary": "The Death Squad raided the block. Find the neighbour boy, hide him in the alley, get him to the streetcar.",
                   "ripple": ("R3", "save_boy"), "warn_flag": None},
}

BEATS = [
    # ---- RQ_CHINA: the scholar of Chang'an (4 beats) ----
    {"id": "R1B.1", "quest": "RQ_CHINA", "name": "The Scholar of Chang'an",
     "objective": "Reach the observatory.",
     "trigger": "TRG_R1_Observatory", "mechanic": "walk",
     "on_start": "Chang'an, 8th century. The court astronomer is at the observatory — and the Death Squad is already in the city.",
     "on_done": "The observatory. He is inside, charting the stars, and he has no idea what is coming.",
     "checkpoint": (-2000, 0, AB.GROUND, 0)},
    {"id": "R1B.2", "quest": "RQ_CHINA", "name": "The Scholar of Chang'an",
     "objective": "Warn the scholar — or stay silent.",
     "trigger": "TRG_R1_Warn", "mechanic": "dialogue: warn him, or stay silent",
     "on_start": "The scholar looks up from his charts. Say something, or don't.",
     "on_done": "Choice made. The present only remembers this rescue if you warned him.",
     "checkpoint": (-1000, 500, AB.GROUND, 0)},
    {"id": "R1B.3", "quest": "RQ_CHINA", "name": "The Scholar of Chang'an",
     "objective": "Leave 2 false trails for the squad.",
     "trigger": "TRG_R1_Trail1", "mechanic": "checklist: 2 false trails",
     "on_start": "False trails: a dropped scroll here, a lantern left burning there. The squad follows the wrong road.",
     "on_done": "Two false trails. The squad is on the wrong road.",
     "checkpoint": (0, 0, AB.GROUND, 0)},
    {"id": "R1B.4", "quest": "RQ_CHINA", "name": "The Scholar of Chang'an",
     "objective": "Walk the scholar to the city gate.",
     "trigger": "TRG_R1_Gate", "mechanic": "walk",
     "on_start": "Walk him to the gate. Quiet. The squad is behind you, not ahead of you.",
     "on_done": "He is through the gate. The scholar lives — and if you warned him, the present will remember.",
     "checkpoint": (2000, 0, AB.GROUND, 180)},
    # ---- RQ_KHAN: the boy on the steppe (4 beats) ----
    {"id": "R2B.1", "quest": "RQ_KHAN", "name": "The Boy on the Steppe",
     "objective": "Reach the camp.",
     "trigger": "TRG_R2_Camp", "mechanic": "walk",
     "on_start": "Mongolia, 1100s. The Death Squad is hunting a boy in this camp. You know who he becomes. They do too.",
     "on_done": "The camp. Felt tents, smoke, horses — and a boy who does not know he is the target.",
     "checkpoint": (-2000, 0, AB.GROUND, 0)},
    {"id": "R2B.2", "quest": "RQ_KHAN", "name": "The Boy on the Steppe",
     "objective": "Warn the camp — or stay silent.",
     "trigger": "TRG_R2_Warn", "mechanic": "dialogue: warn the camp, or stay silent",
     "on_start": "The camp is asleep. Say something, or don't.",
     "on_done": "Choice made. The present only remembers this rescue if you warned them.",
     "checkpoint": (-1500, 0, AB.GROUND, 0)},
    {"id": "R2B.3", "quest": "RQ_KHAN", "name": "The Boy on the Steppe",
     "objective": "Hide the boy in the felt tents.",
     "trigger": "TRG_R2_Hide", "mechanic": "hold (3 s): hiding the boy",
     "on_start": "Hide him in the felt tents. Hold still. The squad is coming through the camp.",
     "on_done": "He is hidden. The squad passes the tents and keeps walking.",
     "checkpoint": (-1000, 500, AB.GROUND, 0)},
    {"id": "R2B.4", "quest": "RQ_KHAN", "name": "The Boy on the Steppe",
     "objective": "Lead the squad away. Two false trails.",
     "trigger": "TRG_R2_Trail1", "mechanic": "checklist: 2 false trails",
     "on_start": "Lead them away from the camp. Two false trails, then the ridge. The boy stays hidden.",
     "on_done": "The squad is on the wrong trail, heading for the ridge. The boy is safe. Nobody in the camp was touched.",
     "checkpoint": (1500, -1000, AB.GROUND, 0)},
    # ---- RQ_CHICAGO: the neighbour boy (3 beats, on the A4 map) ----
    {"id": "R3B.1", "quest": "RQ_CHICAGO", "name": "The Neighbour Boy",
     "objective": "Find the neighbour boy.",
     "trigger": "TRG_R3_Find", "mechanic": "walk",
     "on_start": "Early-1900s Chicago, after the raid. The neighbour boy is still on the block. Find him before the squad comes back.",
     "on_done": "Found him — in the alley, hiding behind the crates.",
     "checkpoint": (-2000, -1000, AB.GROUND, 0)},
    {"id": "R3B.2", "quest": "RQ_CHICAGO", "name": "The Neighbour Boy",
     "objective": "Hide him in the alley.",
     "trigger": "TRG_R3_Hide", "mechanic": "hold (3 s): hiding the boy",
     "on_start": "Hide him. Hold still. The squad is on the street.",
     "on_done": "He is hidden. The squad passes the alley and keeps walking.",
     "checkpoint": (-1800, -800, AB.GROUND, 0)},
    {"id": "R3B.3", "quest": "RQ_CHICAGO", "name": "The Neighbour Boy",
     "objective": "Get him to the streetcar.",
     "trigger": "TRG_R3_Streetcar", "mechanic": "walk",
     "on_start": "The streetcar is at the end of the block. Walk him there, quiet.",
     "on_done": "He is on the streetcar. The boy lives — and the present will remember.",
     "checkpoint": (-1500, 0, AB.GROUND, 0)},
]

DIALOGUE = {
    "R1B.2": [
        ("warn", "Warn him — the Death Squad is coming for him.",
         "The scholar believes you. He packs his charts and follows you."),
        ("silent", "Say nothing. Let him finish his charts.",
         "You say nothing. The rescue still works — but nobody will remember it."),
    ],
    "R2B.2": [
        ("warn", "Warn the camp — the Death Squad is hunting the boy.",
         "The camp believes you. They hide the boy and keep him quiet."),
        ("silent", "Say nothing. Let the camp sleep.",
         "You say nothing. The rescue still works — but nobody will remember it."),
    ],
}

CHECKLIST = {
    "R1B.3": [("TRG_R1_Trail1", "false trail 1: a dropped scroll"),
              ("TRG_R1_Trail2", "false trail 2: a lantern left burning")],
    "R2B.4": [("TRG_R2_Trail1", "false trail 1: hoofprints toward the ridge"),
              ("TRG_R2_Trail2", "false trail 2: a dropped saddle blanket")],
}

# trigger -> (kind, centre, extents, beat, note, extra). Kinds match
# anchors_beats.TRIGGERS: objective / dialogue / hold.
TRIGGERS = {
    "TRG_R1_Observatory": ("objective", (-1000, 500, AB.GROUND), (300, 300, 240), "R1B.1", "", {}),
    "TRG_R1_Warn": ("dialogue", (-1000, 500, AB.GROUND), (240, 240, 240), "R1B.2", "", {}),
    "TRG_R1_Trail1": ("objective", (-500, 1000, AB.GROUND), (200, 200, 240), "R1B.3", "", {}),
    "TRG_R1_Trail2": ("objective", (500, -500, AB.GROUND), (200, 200, 240), "R1B.3", "", {}),
    "TRG_R1_Gate": ("objective", (2000, 0, AB.GROUND), (300, 300, 240), "R1B.4", "", {}),
    "TRG_R2_Camp": ("objective", (-1500, 0, AB.GROUND), (300, 300, 240), "R2B.1", "", {}),
    "TRG_R2_Warn": ("dialogue", (-1500, 0, AB.GROUND), (240, 240, 240), "R2B.2", "", {}),
    "TRG_R2_Hide": ("hold", (-1000, 500, AB.GROUND), (240, 240, 240), "R2B.3", "Hiding the boy", {"hold": 3.0}),
    "TRG_R2_Trail1": ("objective", (1000, 1000, AB.GROUND), (200, 200, 240), "R2B.4", "", {}),
    "TRG_R2_Trail2": ("objective", (1500, -1000, AB.GROUND), (200, 200, 240), "R2B.4", "", {}),
    "TRG_R3_Find": ("objective", (-1800, -800, AB.GROUND), (300, 300, 240), "R3B.1", "", {}),
    "TRG_R3_Hide": ("hold", (-1800, -800, AB.GROUND), (240, 240, 240), "R3B.2", "Hiding the boy", {"hold": 3.0}),
    "TRG_R3_Streetcar": ("objective", (-1500, 0, AB.GROUND), (300, 300, 240), "R3B.3", "", {}),
}

MAPS = (MAP_R1, MAP_R2)


def beat(beat_id):
    for b in BEATS:
        if b["id"] == beat_id:
            return b
    return None


def beats_for(quest_id):
    return [b for b in BEATS if b["quest"] == quest_id]


class RescueDirector:
    """Pure director for one rescue quest. No `unreal` import.

    Usage (offline, or from a thin Unreal wrapper on Hunter's laptop):
        d = RescueDirector(gs)
        d.start("RQ_KHAN")          # needs the field rig (ch. 13b)
        d.complete_beat("R2B.1")    # in order; out-of-order raises
        ...
        d.complete_beat("R2B.4")    # final beat: applies the micro-ripple
                                    # (only if the warn flag was set, or
                                    # always for R3) and hands back to 13b.
    The director never sets gs.chapter — Josh stays on 13b. It records
    completed beats in the shared GameState (gs.complete_beat) and sets
    a `rescued_<quest>` flag plus the micro-ripple flag on completion.
    """

    def __init__(self, gs):
        self.gs = gs
        self.quest = None
        self.done = []

    def start(self, quest_id):
        if quest_id not in QUESTS:
            raise ValueError("unknown rescue quest %r" % quest_id)
        if not TT.travel_unlocked(self.gs):
            raise ValueError("rescue quests need the field rig (ch. 13b)")
        if "rescued_" + quest_id in self.gs.flags:
            raise ValueError("rescue quest %s already done" % quest_id)
        self.quest = quest_id
        self.done = []
        return QUESTS[quest_id]

    def next_beat(self):
        if self.quest is None:
            return None
        beats = beats_for(self.quest)
        if len(self.done) >= len(beats):
            return None
        return beats[len(self.done)]

    def complete_beat(self, beat_id):
        nxt = self.next_beat()
        if nxt is None:
            raise ValueError("rescue quest %s is already finished" % self.quest)
        if beat_id != nxt["id"]:
            raise ValueError("expected %s next, got %s" % (nxt["id"], beat_id))
        self.gs.complete_beat(beat_id)
        self.done.append(beat_id)
        beats = beats_for(self.quest)
        if len(self.done) == len(beats):
            return self._finish()
        return "Beat done: %s" % nxt["on_done"]

    def _finish(self):
        q = QUESTS[self.quest]
        anchor, act = q["ripple"]
        warned = q["warn_flag"] is None or q["warn_flag"] in self.gs.flags
        msg = "Rescue complete: %s. " % q["name"]
        if warned:
            _ok, ripple_msg = TT.micro_ripple(self.gs, anchor, act)
            msg += ripple_msg + " "
        else:
            msg += ("The figure lives, but nobody remembers — you never "
                    "warned them, so no ripple reaches the present. ")
        self.gs.flags.add("rescued_" + self.quest)
        msg += "Back to ch. 13b."
        self.quest = None
        return msg


def validate_rescue_anchors():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # every beat has a trigger, a valid mechanic, a checkpoint in bounds.
    # Mechanic strings carry their parameters ("hold (3 s): hiding the
    # boy"), so only the first word counts.
    for b in BEATS:
        if b["trigger"] not in TRIGGERS:
            errors.append("rescue beat %s names unknown trigger %s" % (b["id"], b["trigger"]))
        if b["mechanic"].split(":")[0].split("(")[0].strip() not in ("walk", "dialogue", "checklist", "hold"):
            errors.append("rescue beat %s has unknown mechanic %r" % (b["id"], b["mechanic"]))
        q = QUESTS[b["quest"]]
        bounds = AB.MAP_BOUNDS[q["map"]]
        x, y, _z, _yaw = b["checkpoint"]
        if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
            errors.append("rescue beat %s checkpoint is outside %s bounds" % (b["id"], q["map"]))
    # every trigger belongs to exactly one beat, kind matches the mechanic
    for tid, trig in TRIGGERS.items():
        kind, centre, _ext, bid, _note, _extra = trig
        b = beat(bid)
        if b is None:
            errors.append("rescue trigger %s names unknown beat %s" % (tid, bid))
            continue
        if b["trigger"] != tid and tid not in [t for t, _l in CHECKLIST.get(b["id"], [])]:
            errors.append("rescue trigger %s is not its beat's trigger or checklist entry" % tid)
        if kind == "dialogue" and not b["mechanic"].startswith("dialogue"):
            errors.append("rescue trigger %s is dialogue but beat %s is not" % (tid, bid))
        if kind == "hold" and not b["mechanic"].startswith("hold"):
            errors.append("rescue trigger %s is hold but beat %s is not" % (tid, bid))
        q = QUESTS[b["quest"]]
        bounds = AB.MAP_BOUNDS[q["map"]]
        if not (bounds[0] <= centre[0] <= bounds[1] and bounds[2] <= centre[1] <= bounds[3]):
            errors.append("rescue trigger %s is outside %s bounds" % (tid, q["map"]))
    # checklist entries are all real triggers, dialogue beats have dialogue
    for bid, entries in CHECKLIST.items():
        if beat(bid) is None:
            errors.append("rescue checklist names unknown beat %s" % bid)
        for tid, _label in entries:
            if tid not in TRIGGERS:
                errors.append("rescue checklist %s names unknown trigger %s" % (bid, tid))
    for b in BEATS:
        if b["mechanic"].startswith("dialogue") and b["id"] not in DIALOGUE:
            errors.append("rescue dialogue beat %s has no dialogue" % b["id"])
    # every quest's ripple is a real micro-ripple, and the warn flag (if
    # any) is the one its dialogue warn option sets
    for qid, q in QUESTS.items():
        if q["ripple"] not in TT.MICRO_RIPPLES:
            errors.append("rescue quest %s names unknown micro-ripple %s" % (qid, q["ripple"]))
        if len(beats_for(qid)) not in (3, 4):
            errors.append("rescue quest %s has %d beats (want 3 or 4)" % (qid, len(beats_for(qid))))
    # Khan safety: no beat, dialogue line, or trigger note may stage,
    # choose, or describe harm to a child. The rescue is warn / hide /
    # misdirect only — the squad never reaches the boy.
    banned = ("kill the boy", "shoot the boy", "harm the boy", "kill temujin",
              "shoot temujin", "kill the child", "harm the child")
    for b in BEATS:
        text = " ".join([b["objective"], b["on_start"], b["on_done"]]).lower()
        for phrase in banned:
            if phrase in text:
                errors.append("rescue beat %s contains banned phrase %r" % (b["id"], phrase))
    for lines in DIALOGUE.values():
        for _tag, text, response in lines:
            for phrase in banned:
                if phrase in (text + " " + response).lower():
                    errors.append("rescue dialogue contains banned phrase %r" % phrase)
    # pure simulation: run all three quests end to end, in order, with
    # the warn choice on R1/R2 (simulated by setting the warn flags the
    # dialogue choice would set) and silence never chosen; check the
    # ripple flags land and the chapter never moves off 13b.
    gs = GS.GameState()
    gs.flags.add("field_rig")
    gs.chapter = "13b"
    d = RescueDirector(gs)
    try:
        d.start("RQ_CHINA")
        gs.flags.add("warned_scholar")  # the R1B.2 "warn" dialogue pick
        for b in beats_for("RQ_CHINA"):
            d.complete_beat(b["id"])
        if "saved_scholar_changan" not in gs.flags:
            errors.append("RQ_CHINA finished without setting its ripple flag")
    except ValueError as exc:
        errors.append("RQ_CHINA simulation failed: %s" % exc)
    if gs.chapter != "13b":
        errors.append("rescue quest moved the chapter off 13b (%s)" % gs.chapter)
    try:
        d.start("RQ_KHAN")
        gs.flags.add("warned_camp")  # the R2B.2 "warn" dialogue pick
        for b in beats_for("RQ_KHAN"):
            d.complete_beat(b["id"])
        if "saved_temujin" not in gs.flags:
            errors.append("RQ_KHAN finished without setting its ripple flag")
    except ValueError as exc:
        errors.append("RQ_KHAN simulation failed: %s" % exc)
    try:
        d.start("RQ_CHICAGO")
        for b in beats_for("RQ_CHICAGO"):
            d.complete_beat(b["id"])
        if "saved_chicago_boy" not in gs.flags:
            errors.append("RQ_CHICAGO finished without setting its ripple flag")
    except ValueError as exc:
        errors.append("RQ_CHICAGO simulation failed: %s" % exc)
    # silent path: the rescue still works, but the present does not
    # remember it — no ripple flag, only the rescued flag.
    gs3 = GS.GameState()
    gs3.flags.add("field_rig")
    gs3.chapter = "13b"
    d3 = RescueDirector(gs3)
    try:
        d3.start("RQ_KHAN")
        for b in beats_for("RQ_KHAN"):
            d3.complete_beat(b["id"])
        if "saved_temujin" in gs3.flags:
            errors.append("silent RQ_KHAN set a ripple flag it should not have")
        if "rescued_RQ_KHAN" not in gs3.flags:
            errors.append("silent RQ_KHAN did not set its rescued flag")
    except ValueError as exc:
        errors.append("silent RQ_KHAN simulation failed: %s" % exc)
    # out-of-order completion and pre-rig start must both fail
    d2 = RescueDirector(gs)
    try:
        d2.start("RQ_CHINA")
        d2.complete_beat("R1B.2")
        errors.append("rescue director accepted an out-of-order beat")
    except ValueError:
        pass
    gs2 = GS.GameState()
    try:
        RescueDirector(gs2).start("RQ_CHINA")
        errors.append("rescue quest started before the field rig")
    except ValueError:
        pass
    return errors
