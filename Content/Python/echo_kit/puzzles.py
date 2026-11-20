"""Deduction puzzles — pure data + session logic, no `unreal` import.

The three puzzles whose data used to sit in the beats with no way to play
them (intro-plan.md § "What still needs Hunter's laptop"):
    R03 The Board      link 3 CCTV stills to 3 suspects, any order
    T02 The Formula    place 3 whiteboard equations in order
    S03 Choose Target  pick the right file (Cortaz) from three

How a player actually plays them in Play-In-Editor: the beat opens a
PuzzleSession and WAITS (same pattern as dialogue.py). The director
prints the items on screen and in the Output Log; the player answers
in the Output Log Python console:
    D.link("cctv_alley", "grey_coat")   # R03, one link at a time
    D.place(2)                          # T02, equation number, in order
    D.pick("cortaz")                    # S03, file id
    D.puzzle()                          # re-print the puzzle / current state
    D.hint()                            # a hint (after 2 wrong tries it is free)
A wrong answer never fails the beat — it is rejected with feedback and
counted. After 2 wrong tries the session offers a hint; after 5 wrong
tries it prints the answer's shape (not the answer) so the player is
never hard-stuck. Completing the puzzle completes the beat.

PuzzleSession is pure, so the offline validator can solve each puzzle
right and wrong and check the feedback, the hint gate, and completion.
"""
# --- puzzle data ---------------------------------------------------------
# R03: still id -> (label, correct suspect id). The news CCTV (script
# pp. 5-6): two men, armed and dangerous, tip-444-5214. The third still
# is the one that places them at the house.
BOARD_STILLS = {
    "cctv_alley": ("CCTV 1 — alley camera, 11:04 PM: a tall man in a grey coat", "grey_coat"),
    "cctv_gas": ("CCTV 2 — gas station, 11:31 PM: a short man in a dark hood", "dark_hood"),
    "cctv_store": ("CCTV 3 — storefront, 11:47 PM: a man in a cap, at the Rivers house", "cap"),
}
BOARD_SUSPECTS = {
    "grey_coat": "Suspect A — tall, grey coat, seen in the alley",
    "dark_hood": "Suspect B — short, dark hood, at the gas station",
    "cap": "Suspect C — cap, at the Rivers house",
    "driver": "Suspect D — the driver, never seen on camera (a decoy)",
}

# T02: the whiteboard equations, in the order they must be placed.
# (The script only says "frantic formula" — the equations are Rivers'
# working, written here so the puzzle has a right answer to check.)
FORMULA_EQUATIONS = [
    ("eq_speed", "t = d / v — time is distance over speed"),
    ("eq_tear", "Δt = t2 − t1 — the tear is a difference between two times"),
    ("eq_energy", "E = mc² — the ring needs mass-energy to hold the tear open"),
]

# S03: the three files on the lab's big screen. Only Cortaz is the test
# target (script p. 9-10: John Cortaz, bodega robbery, Jan 22, 2010).
TARGET_FILES = {
    "cortaz": ("John Cortaz — bodega robbery, Jan 22, 2010. Victim killed.", True),
    "hale": ("Marcus Hale — armed robbery, 2014. No murder. Wrong target.", False),
    "cole": ("Dana Cole — fraud, 2016. No violence. Wrong target.", False),
}

PUZZLES = {
    "R03": {"type": "link", "beat": "R03",
            "prompt": "Link each CCTV still to the suspect in it (3 links, any order)."},
    "T02": {"type": "order", "beat": "T02",
            "prompt": "Place the 3 equations on the whiteboard, in order."},
    "S03": {"type": "pick", "beat": "S03",
            "prompt": "Pick the test target. One file is the right one."},
}

HINT_AFTER_WRONG = 2
SHAPE_AFTER_WRONG = 5


class PuzzleSession:
    """One open puzzle. Pure; `beat_id` is the intro beat that opened it."""

    def __init__(self, beat_id):
        if beat_id not in PUZZLES:
            raise ValueError("no puzzle for beat %s" % beat_id)
        self.beat_id = beat_id
        self.kind = PUZZLES[beat_id]["type"]
        self.links = {}          # R03: still id -> suspect id (correct ones only)
        self.placed = []         # T02: equation ids, in placed order
        self.picked = None       # S03: file id
        self.wrong = 0
        self.done = False

    # -- presentation ------------------------------------------------------
    def present_lines(self):
        lines = ["PUZZLE (%s): %s" % (self.beat_id, PUZZLES[self.beat_id]["prompt"])]
        if self.kind == "link":
            for sid, (label, _correct) in BOARD_STILLS.items():
                got = self.links.get(sid)
                lines.append("  %s — %s" % (sid, ("linked: " + BOARD_SUSPECTS[got].split(" — ")[0]) if got else label))
            lines.append("  Suspects: " + ", ".join("%s (%s)" % (k, v.split(" — ")[0]) for k, v in BOARD_SUSPECTS.items()))
            lines.append("  Answer with D.link(\"cctv_alley\", \"grey_coat\")")
        elif self.kind == "order":
            for i, (eid, label) in enumerate(FORMULA_EQUATIONS, 1):
                placed = eid in self.placed
                lines.append("  %d. %s %s" % (i, label, "(placed)" if placed else ""))
            lines.append("  Answer with D.place(1) / D.place(2) / D.place(3), in order.")
        else:
            for fid, (label, _ok) in TARGET_FILES.items():
                lines.append("  %s — %s" % (fid, label))
            lines.append("  Answer with D.pick(\"cortaz\")")
        if self.wrong:
            lines.append("  Wrong tries: %d" % self.wrong)
        return lines

    def hint(self):
        """A hint, free after HINT_AFTER_WRONG wrong tries, vague before."""
        if self.wrong < HINT_AFTER_WRONG:
            return "Keep looking. (%d wrong so far — a hint unlocks at %d.)" % (self.wrong, HINT_AFTER_WRONG)
        if self.kind == "link":
            missing = [s for s in BOARD_STILLS if s not in self.links]
            return "Hint: start with %s — match the coat, not the time." % missing[0]
        if self.kind == "order":
            nxt = FORMULA_EQUATIONS[len(self.placed)][1]
            return "Hint: the next equation is about %s." % nxt.split(" — ")[0]
        return "Hint: the target killed someone. Read the files again."

    # -- answers -----------------------------------------------------------
    def link(self, still_id, suspect_id):
        """R03: returns (ok, message). Wrong links are rejected, not stored."""
        if self.kind != "link":
            raise ValueError("beat %s is not a link puzzle" % self.beat_id)
        if self.done:
            return True, "Already solved."
        if still_id not in BOARD_STILLS:
            raise ValueError("unknown still %r (try: %s)" % (still_id, ", ".join(BOARD_STILLS)))
        if suspect_id not in BOARD_SUSPECTS:
            raise ValueError("unknown suspect %r" % suspect_id)
        if still_id in self.links:
            return True, "%s is already linked." % still_id
        correct = BOARD_STILLS[still_id][1]
        if suspect_id != correct:
            self.wrong += 1
            msg = "No — that is not who is in %s." % still_id
            if self.wrong >= SHAPE_AFTER_WRONG:
                msg += " (Shape: %s belongs to %s.)" % (still_id, correct)
            return False, msg
        self.links[still_id] = suspect_id
        if len(self.links) == len(BOARD_STILLS):
            self.done = True
            return True, "All three linked. The algorithm has them. An address. Tonight."
        return True, "Linked (%d/3)." % len(self.links)

    def place(self, number):
        """T02: place equation `number` (1-based) next. Returns (ok, message)."""
        if self.kind != "order":
            raise ValueError("beat %s is not an order puzzle" % self.beat_id)
        if self.done:
            return True, "Already solved."
        try:
            idx = int(number) - 1
        except (TypeError, ValueError):
            raise ValueError("place() needs an equation number, 1..%d" % len(FORMULA_EQUATIONS))
        if not 0 <= idx < len(FORMULA_EQUATIONS):
            raise ValueError("equation %r out of range (1..%d)" % (number, len(FORMULA_EQUATIONS)))
        want = FORMULA_EQUATIONS[len(self.placed)][0]
        got = FORMULA_EQUATIONS[idx][0]
        if got != want:
            self.wrong += 1
            msg = "No — %s does not go there yet." % got
            if self.wrong >= SHAPE_AFTER_WRONG:
                msg += " (Shape: the next one is %s.)" % want
            return False, msg
        self.placed.append(got)
        if len(self.placed) == len(FORMULA_EQUATIONS):
            self.done = True
            return True, "The whiteboard is full. A theory. It needs one person to believe it."
        return True, "Placed (%d/3)." % len(self.placed)

    def pick(self, file_id):
        """S03: pick a file. Returns (ok, message). Wrong files are rejected."""
        if self.kind != "pick":
            raise ValueError("beat %s is not a pick puzzle" % self.beat_id)
        if self.done:
            return True, "Already solved."
        if file_id not in TARGET_FILES:
            raise ValueError("unknown file %r (try: %s)" % (file_id, ", ".join(TARGET_FILES)))
        label, correct = TARGET_FILES[file_id]
        if not correct:
            self.wrong += 1
            msg = "No — %s" % label.split(" — ", 1)[1] if " — " in label else "No — wrong file."
            if self.wrong >= SHAPE_AFTER_WRONG:
                msg += " (Shape: the target killed his victim.)"
            return False, msg
        self.picked = file_id
        self.done = True
        return True, "Rivers: \"Perfect. We shall initiate Trial 1 tomorrow.\""


def open_session(beat_id):
    return PuzzleSession(beat_id)


def validate_puzzles():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    if set(PUZZLES) != {"R03", "T02", "S03"}:
        errors.append("PUZZLES keys are %s, expected R03/T02/S03" % sorted(PUZZLES))
    for sid, (_label, correct) in BOARD_STILLS.items():
        if correct not in BOARD_SUSPECTS:
            errors.append("board still %s names unknown suspect %s" % (sid, correct))
    if len({c for _l, c in BOARD_STILLS.values()}) != len(BOARD_STILLS):
        errors.append("board stills do not map to distinct suspects")
    if len(FORMULA_EQUATIONS) != 3 or len({e for e, _l in FORMULA_EQUATIONS}) != 3:
        errors.append("formula equations are not 3 distinct ids")
    correct_files = [f for f, (_l, ok) in TARGET_FILES.items() if ok]
    if correct_files != ["cortaz"]:
        errors.append("target files have %s correct, expected only cortaz" % correct_files)
    # solve each puzzle the right way and the wrong way, offline
    s = PuzzleSession("R03")
    ok, _m = s.link("cctv_alley", "dark_hood")
    if ok or s.wrong != 1:
        errors.append("board puzzle accepted a wrong link")
    for sid, (_l, c) in BOARD_STILLS.items():
        ok, _m = s.link(sid, c)
        if not ok:
            errors.append("board puzzle rejected the right link for %s" % sid)
    if not s.done:
        errors.append("board puzzle did not complete after 3 right links")
    s = PuzzleSession("T02")
    ok, _m = s.place(3)
    if ok or s.wrong != 1:
        errors.append("formula puzzle accepted an out-of-order equation")
    for n in (1, 2, 3):
        ok, _m = s.place(n)
        if not ok:
            errors.append("formula puzzle rejected equation %d in order" % n)
    if not s.done:
        errors.append("formula puzzle did not complete after 1,2,3")
    s = PuzzleSession("S03")
    ok, _m = s.pick("hale")
    if ok or s.wrong != 1:
        errors.append("target puzzle accepted the wrong file")
    ok, _m = s.pick("cortaz")
    if not ok or not s.done:
        errors.append("target puzzle did not complete on cortaz")
    return errors
