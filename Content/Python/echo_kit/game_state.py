"""Shared campaign state for ECHO — the save file the directors share.

Pure data, no `unreal` import, so the intro director, the Trial 1
director, the quest director and the offline validator can all read and
write it. This is what makes the intro → Trial 1 handoff a real handoff
instead of a printed line: the intro writes "chapter 6, portal crossed",
Trial 1 reads it on start and knows where the player came from, and
completing Trial 1 advances the timeline S0 -> S1 and expires the quests
that only existed in S0.

What it holds:
    chapter        current story chapter (P, 1..5, 6, 6b, 6c, 7, ...)
    timeline_sid   current world state (timeline.py ORDER, S0..S5)
    completed_beats  beat ids finished, across all directors ("P01", "B09", ...)
    choices        dialogue picks, beat id -> tone tag
    quests_done    completed quest ids (quests.py)
    far_trust      derived from quests_done (quests.far_trust)
    erased_log     (quest id, from_state, to_state) — the "Erased" page
    flags          micro-ripple flags ("warned_shopkeeper", ...)
    headache       0..100, shared by Timeline Sight and time travel

Persistence: in-memory always; `save()` / `load()` write JSON to a path
the caller supplies. In the editor the directors pass
`unreal.Paths.project_saved_dir() + "ECHO_game_state.json"`. Offline the
file is simply never written — nothing crashes.
"""
import json
import os

from . import quests as Q
from . import timeline as TL

CHAPTERS = ["P", "1", "2", "3", "4", "5", "6", "6b", "6c", "7", "8", "9",
            "9b", "10", "11", "11b", "12", "13", "13b", "13c", "14", "15",
            "16", "17", "18", "19", "E"]

# chapter -> (map, timeline state on entry). Only the built chapters are
# playable today; the rest are the design-doc roadmap, kept here so a
# director never has to invent the next step.
CHAPTER_MAP = {
    "P": ("L_Prologue_Gala", "S0"),
    "1": ("L_Intro_RiversHome", "S0"),
    "2": ("L_Intro_Funeral", "S0"),
    "3": ("L_Intro_KillersHouse", "S0"),
    "4": ("L_Intro_RiversHome", "S0"),
    "5": ("L_Intro_Lab", "S0"),
    "6": ("L_Trial1_Riverside2008", "S0"),
    "7": ("L_Josh_Riverside", "S1"),
    "8": ("L_Josh_Riverside", "S2"),
    "9": ("L_Josh_Riverside", "S2"),
    "9b": ("L_Josh_Riverside", "S2"),
    "10": ("L_Josh_Riverside", "S2"),
    "11": ("L_Josh_Sewers", "S2"),
    "11b": ("L_Josh_Riverside", "S2"),
    "12": ("L_Josh_FAR", "S3"),
    "13": ("L_Josh_FAR", "S3"),
    "13b": ("L_Josh_FAR", "S3"),
    "13c": ("L_Josh_Riverside", "S3"),
    "14": ("L_Josh_Sewers", "S3a"),
    "15": ("L_Josh_Campus", "S3a"),
    "16": ("L_Josh_Campus", "S4"),
    "17": ("L_Josh_Campus", "S4"),
    "18": ("L_Miami1989", "S5"),
    "19": ("L_Miami1989", "S5"),
    "E": ("L_Prologue_Gala", "S5"),
}

# The two handoffs this pass wires up for real.
INTRO_TO_TRIAL1 = {"from_chapter": "5", "to_chapter": "6",
                   "from_beat": "S04", "to_map": "L_Trial1_Riverside2008"}
TRIAL1_TO_S1 = {"from_beat": "B11", "to_chapter": "7",
                "to_state": "S1", "to_map": "L_Hub_Lakemont"}


class GameState:
    """One campaign, shared by every director."""

    def __init__(self, chapter="P", timeline_sid="S0"):
        self.chapter = chapter
        self.timeline_sid = timeline_sid
        self.completed_beats = set()
        self.choices = {}
        self.quests_done = set()
        self.erased_log = []
        self.flags = set()
        self.headache = 0.0
        self.dialogue_log = []   # [{beat, tag, timed_out}] — the picks, in order
        self._world = TL.WorldState(timeline_sid)

    # -- beats / choices -------------------------------------------------
    def complete_beat(self, beat_id, choice=None):
        self.completed_beats.add(beat_id)
        if choice is not None:
            self.choices[beat_id] = choice

    def record_choice(self, beat_id, tag, timed_out=False):
        """A dialogue pick, with whether it was a timed-out default."""
        self.choices[beat_id] = tag
        self.dialogue_log.append({"beat": beat_id, "tag": tag, "timed_out": bool(timed_out)})

    def did_beat(self, beat_id):
        return beat_id in self.completed_beats

    # -- chapters / handoffs ----------------------------------------------
    def set_chapter(self, chapter):
        if chapter not in CHAPTERS:
            raise ValueError("unknown chapter %s" % chapter)
        self.chapter = chapter

    def handoff_intro_to_trial1(self):
        """Intro S04: suit up, walk into the portal. Returns the next map."""
        self.complete_beat("S04")
        self.set_chapter("6")
        self.flags.add("intro_complete")
        return INTRO_TO_TRIAL1["to_map"]

    def handoff_trial1_to_s1(self):
        """Trial 1 B11 snap-back: history edited, the bodega lives."""
        self.complete_beat("B11")
        self.set_chapter("7")
        self.advance_timeline("S1")
        self.flags.add("trial1_complete")
        return TRIAL1_TO_S1["to_map"]

    def handoff_hub_to_josh(self):
        """Hub ch. 7: Josh wakes in the ripple — the Josh arc starts."""
        self.set_chapter("7")
        self.flags.add("josh_arc_start")
        return "L_Josh_Riverside"

    def handoff_campus_to_miami(self):
        """Ch. 17 J17.4: the portal jump — S4 -> S5, 1989 Miami."""
        self.complete_beat("J17.4")
        self.set_chapter("18")
        self.advance_timeline("S5")
        self.flags.add("miami_unlocked")
        return "L_Miami1989"

    def handoff_miami_to_epilogue(self):
        """Ch. 19 J19.4: the final ripple — black, then the epilogue.
        The final shot itself is UNRESOLVED (design doc Q1); this
        handoff moves the chapter, it does not decide who fired."""
        self.complete_beat("J19.4")
        self.set_chapter("E")
        self.flags.add("final_ripple_unresolved")
        return "L_Prologue_Gala"

    # -- timeline ----------------------------------------------------------
    def advance_timeline(self, to_sid):
        """Move the world state; expire quests that don't survive the move.

        Returns the ripple diff (timeline.ripples_between) so a director can
        print it and play the wave. Expired quests go into erased_log and
        are removed from any in-progress list the caller tracks.
        """
        diff = self._world.advance(to_sid)
        # Dedupe by quest id, not by (quest, from, to): timeline.py's
        # per-state erased_quests lists overlap (a quest can be listed
        # as erased by two states in a row), and the Erased log is a
        # list of quests, not of moves. quests.py (available_in) is
        # the arbiter of whether a quest survives a move.
        for qid, _frm, _to in self._world.erased_log:
            if qid not in self.erased_quests():
                self.erased_log.append((qid, _frm, _to))
        self.timeline_sid = to_sid
        return diff

    def erased_quests(self):
        return [q for q, _f, _t in self.erased_log]

    # -- quests / trust ------------------------------------------------------
    def complete_quest(self, quest_id):
        if quest_id not in {q["id"] for q in Q.QUESTS}:
            raise ValueError("unknown quest %s" % quest_id)
        self.quests_done.add(quest_id)

    @property
    def far_trust(self):
        return Q.far_trust(sorted(self.quests_done))

    def can_enter_s3a(self):
        return self.far_trust >= Q.FAR_TRUST_FOR_S3A

    # -- headache (Timeline Sight + time travel share one meter) ------------
    def add_headache(self, amount):
        self.headache = max(0.0, min(100.0, self.headache + amount))
        return self.headache

    # -- serialisation ---------------------------------------------------------
    def to_dict(self):
        return {"chapter": self.chapter, "timeline_sid": self.timeline_sid,
                "completed_beats": sorted(self.completed_beats),
                "choices": dict(self.choices),
                "quests_done": sorted(self.quests_done),
                "erased_log": [list(e) for e in self.erased_log],
                "flags": sorted(self.flags), "headache": self.headache,
                "dialogue_log": [dict(e) for e in self.dialogue_log]}

    @classmethod
    def from_dict(cls, d):
        gs = cls(d.get("chapter", "P"), d.get("timeline_sid", "S0"))
        gs.completed_beats = set(d.get("completed_beats", []))
        gs.choices = dict(d.get("choices", {}))
        gs.quests_done = set(d.get("quests_done", []))
        gs.erased_log = [tuple(e) for e in d.get("erased_log", [])]
        gs.flags = set(d.get("flags", []))
        gs.headache = float(d.get("headache", 0.0))
        gs.dialogue_log = [dict(e) for e in d.get("dialogue_log", [])]
        return gs

    def save(self, path):
        try:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(self.to_dict(), fh, indent=2, sort_keys=True)
            return True
        except Exception:
            return False

    @classmethod
    def load(cls, path):
        try:
            if path and os.path.exists(path):
                with open(path, encoding="utf-8") as fh:
                    return cls.from_dict(json.load(fh))
        except Exception:
            pass
        return cls()


# Module-level singleton: the directors share one instance per editor
# session, so a player who plays the intro and then loads Trial 1 in the
# same session carries their choices with them.
STATE = GameState()


def get_state():
    return STATE


def reset_state():
    global STATE
    STATE = GameState()
    return STATE


def saved_path():
    """Saved/ECHO_game_state.json in the editor, None offline."""
    try:
        import unreal
        return unreal.Paths.project_saved_dir() + "ECHO_game_state.json"
    except Exception:
        return None


def save_shared():
    """Persist the shared state to the Saved dir (editor only)."""
    path = saved_path()
    return STATE.save(path) if path else False


def load_shared():
    """Load the shared state from the Saved dir if it exists."""
    global STATE
    path = saved_path()
    if path:
        STATE = GameState.load(path)
    return STATE
