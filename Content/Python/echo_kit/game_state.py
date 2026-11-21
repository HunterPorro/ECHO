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
            "9b", "10", "11", "T4", "11b", "T5", "12", "13", "13b", "T6",
            "13c", "14", "T7", "15", "16", "17", "18", "19", "E"]


def chapter_reached(current, target):
    """Has the player reached `target`? True when the current chapter's
    index in CHAPTERS is >= the target's. Unknown chapters: False.
    Used by the Rivers interlude unlock gate (rivers_runtime.py):
    an interlude unlocks once Josh has reached its unlock chapter."""
    if current not in CHAPTERS or target not in CHAPTERS:
        return False
    return CHAPTERS.index(current) >= CHAPTERS.index(target)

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
    "6b": ("L_Trial2_Riverside1978", "S1"),
    "6c": ("L_Trial3_Midtown1990s", "S1a"),
    "7": ("L_Josh_Riverside", "S1"),  # entry state is S1b if Trials 2-3 were played
    "8": ("L_Josh_Riverside", "S2"),
    "9": ("L_Josh_Riverside", "S2"),
    "9b": ("L_Josh_Riverside", "S2"),
    "10": ("L_Josh_Riverside", "S2"),
    "11": ("L_Josh_Sewers", "S2"),
    "T4": ("L_Trial4_Elevated1960s", "S2"),
    "11b": ("L_Josh_Riverside", "S2"),
    "T5": ("L_Trial5_Courthouse1980s", "S2a"),
    "12": ("L_Josh_FAR", "S3"),
    "13": ("L_Josh_FAR", "S3"),
    "13b": ("L_Josh_FAR", "S3"),
    "T6": ("L_Trial6_Family1990s", "S3"),
    "13c": ("L_Josh_Riverside", "S3"),
    "14": ("L_Josh_Sewers", "S3a"),
    "T7": ("L_Trial7_CityHall", "S3a"),
    "15": ("L_Josh_Campus", "S3a"),  # entry state on the direct path; the Trials 7 path arrives already in S4
    "16": ("L_Josh_Campus", "S4"),
    "17": ("L_Josh_Campus", "S4"),
    "18": ("L_Miami1989", "S5"),
    "19": ("L_Miami1989", "S5"),
    "E": ("L_Prologue_Gala", "S5"),
}

# Chapter entry states vs detour arrivals (audit N-13–N-17). CHAPTER_MAP
# states are the NO-DETOUR entry states. A save that reached a chapter
# via a Trials detour arrives in a different state, because the trial
# itself moved the timeline: ch. 7 via Trials 2/3 arrives in S1b,
# ch. 11b via Trial 4 in S2a, ch. 13c via Trial 6 in S3a, ch. 15 via
# Trial 7 in S4. chapter_entry_state() below returns the detour state
# when the save carries the trial's final beat, else the map state.
# The T4 row is deliberately NOT here: the bare handoff chain enters
# T4 in S1b only because the S1b -> S2 live ripple happens during
# ch. 7–8 play, which the chain skips — chapter select for T4 keeps
# the map's S2, and the save's timeline_sid is the arbiter at load.
DETOUR_ARRIVALS = {"7": ("T3B.12", "S1b"), "11b": ("T4B.7", "S2a"),
                   "13c": ("T6B.7", "S3a"), "15": ("T7B.7", "S4")}


def chapter_entry_state(chapter, gs):
    """The timeline state a chapter-select load of `chapter` should
    start in for this save: the detour arrival state when the save
    reached the chapter via a Trials detour, else the CHAPTER_MAP
    entry state. The save's own timeline_sid is still the arbiter
    for a Continue load — this is only for chapter select."""
    if chapter in DETOUR_ARRIVALS:
        beat, detour_sid = DETOUR_ARRIVALS[chapter]
        if beat in gs.completed_beats:
            return detour_sid
    return CHAPTER_MAP[chapter][1]
INTRO_TO_TRIAL1 = {"from_chapter": "5", "to_chapter": "6",
                   "from_beat": "S04", "to_map": "L_Trial1_Riverside2008"}
TRIAL1_TO_S1 = {"from_beat": "B11", "to_chapter": "7",
                "to_state": "S1", "to_map": "L_Hub_Lakemont"}
# Trials 2-7 handoffs (trials_runtime.py calls these; the full campaign
# ladder is P -> 6 -> 6b -> 6c -> 7 -> ... -> T4 -> 11b -> T5 -> 12 ->
# ... -> T6 -> 13c -> 14 -> T7 -> 15 -> ... -> E).
TRIAL1_TO_TRIALS2 = {"from_beat": "B12", "to_chapter": "6b",
                     "to_state": "S1", "to_map": "L_Trial2_Riverside1978"}
TRIALS2_TO_TRIALS3 = {"from_beat": "T2B.12", "to_chapter": "6c",
                      "to_state": "S1a", "to_map": "L_Trial3_Midtown1990s"}
TRIALS3_TO_JOSH = {"from_beat": "T3B.12", "to_chapter": "7",
                   "to_state": "S1b", "to_map": "L_Josh_Riverside"}
TRIAL4_TO_11B = {"from_beat": "T4B.7", "to_chapter": "11b",
                 "to_state": "S2a", "to_map": "L_Josh_Riverside"}
TRIAL5_TO_12 = {"from_beat": "T5B.7", "to_chapter": "12",
                "to_state": "S3", "to_map": "L_Josh_FAR"}
TRIAL6_TO_13C = {"from_beat": "T6B.7", "to_chapter": "13c",
                 "to_state": "S3a", "to_map": "L_Josh_Riverside"}
TRIAL7_TO_15 = {"from_beat": "T7B.7", "to_chapter": "15",
                "to_state": "S4", "to_map": "L_Josh_Campus"}

# Save format version. Bump it if a future pass changes the shape of
# to_dict(); from_dict() tolerates older and newer files (unknown
# fields are ignored, missing fields get defaults).
# v3 (Nov 21, 2026): New Game+ fields (ngplus, ngplus_cycles,
# ngplus_chapters) — a v2 save loads fine, with NG+ off.
SAVE_VERSION = 3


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
        # New Game+ (epilogue.py): a NG+ run keeps found flags and the
        # chapters reached in earlier cycles, and replays from the
        # prologue. A fresh save has all three at their defaults.
        self.ngplus = False
        self.ngplus_cycles = 0
        self.ngplus_chapters = set()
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

    def handoff_trial1_to_trials2(self):
        """Trial 1 B12 aftermath: Rivers chooses the next edit — 1978."""
        self.complete_beat("B12")
        self.set_chapter("6b")
        self.flags.add("trials_2_3_open")
        return TRIAL1_TO_TRIALS2["to_map"]

    def handoff_trials2_to_trials3(self):
        """Trial 2 T2B.12 snap-back: the tenement stands. S1 -> S1a."""
        self.complete_beat("T2B.12")
        self.set_chapter("6c")
        self.advance_timeline("S1a")
        self.flags.add("trial2_complete")
        return TRIALS2_TO_TRIALS3["to_map"]

    def handoff_trials3_to_josh(self):
        """Trial 3 T3B.12 snap-back: the councilman falls. S1a -> S1b."""
        self.complete_beat("T3B.12")
        self.set_chapter("7")
        self.advance_timeline("S1b")
        self.flags.add("trial3_complete")
        self.flags.add("trials_2_3_complete")
        return TRIALS3_TO_JOSH["to_map"]

    def handoff_josh_to_trial4(self):
        """Ch. 11: the Severed Line — Rivers erases the Elevated extension."""
        self.set_chapter("T4")
        self.flags.add("trial4_open")
        return "L_Trial4_Elevated1960s"

    def handoff_trial4_to_11b(self):
        """Trial 4 T4B.7 snap-back: the extension is gone. S2 -> S2a."""
        self.complete_beat("T4B.7")
        self.set_chapter("11b")
        self.advance_timeline("S2a")
        self.flags.add("trial4_complete")
        return TRIAL4_TO_11B["to_map"]

    def handoff_11b_to_trial5(self):
        """Ch. 11b: martial law needs a judge who will not block it."""
        self.set_chapter("T5")
        self.flags.add("trial5_open")
        return "L_Trial5_Courthouse1980s"

    def handoff_trial5_to_12(self):
        """Trial 5 T5B.7 snap-back: the ruling is swapped. S2a -> S3."""
        self.complete_beat("T5B.7")
        self.set_chapter("12")
        self.advance_timeline("S3")
        self.flags.add("trial5_complete")
        return TRIAL5_TO_12["to_map"]

    def handoff_13b_to_trial6(self):
        """Ch. 13b: the family edit — intercept the job letter."""
        self.set_chapter("T6")
        self.flags.add("trial6_open")
        return "L_Trial6_Family1990s"

    def handoff_trial6_to_13c(self):
        """Trial 6 T6B.7 snap-back: the van never leaves. S3 -> S3a."""
        self.complete_beat("T6B.7")
        self.set_chapter("13c")
        self.advance_timeline("S3a")
        self.flags.add("trial6_complete")
        return TRIAL6_TO_13C["to_map"]

    def handoff_14_to_trial7(self):
        """Ch. 14: the peace deal must burn before the crackdown."""
        self.set_chapter("T7")
        self.flags.add("trial7_open")
        return "L_Trial7_CityHall"

    def handoff_trial7_to_15(self):
        """Trial 7 T7B.7 snap-back: the deal is ash. S3a -> S4."""
        self.complete_beat("T7B.7")
        self.set_chapter("15")
        self.advance_timeline("S4")
        self.flags.add("trial7_complete")
        return TRIAL7_TO_15["to_map"]

    def handoff_to_anchor(self, aid):
        """Ch. 13b: Josh walks an optional anchor (A2, A3 or A4) or a
        historic quest (H1-H10) with the field rig. Anchors / historic
        quests are observation / micro-ripples, not edits: the chapter
        stays 13b and the timeline state does not move. Returns the
        anchor map. Raises ValueError on an unknown anchor, or if the
        field rig is not built yet (ch. 13b not reached)."""
        if aid not in ("A2", "A3", "A4", "H1", "H2", "H3", "H4", "H5",
                       "H6", "H7", "H8", "H9", "H10",
                       "H11", "H12", "H13", "H14", "H15"):
            raise ValueError("unknown anchor %s" % aid)
        if self.chapter not in ("13b", "13c", "14", "15", "16", "17", "18", "19", "E") and \
           "field_rig" not in self.flags:
            raise ValueError("anchors need the field rig (ch. 13b)")
        if aid.startswith("H"):
            self.flags.add("historic_%s_open" % aid.lower())
        else:
            self.flags.add("anchor_%s_open" % aid.lower())
        return {"A2": "L_Anchor_Bodega2010",
                "A3": "L_Anchor_RobberyNight",
                "A4": "L_Anchor_Chicago1900s",
                "H1": "L_Historic_China105",
                "H2": "L_Historic_Florence1478",
                "H3": "L_Historic_Kyoto1867",
                "H4": "L_Historic_Egypt2650",
                "H5": "L_Historic_Syracuse212",
                "H6": "L_Historic_Alexandria415",
                "H7": "L_Historic_Florence1503",
                "H8": "L_Historic_London1843",
                "H9": "L_Historic_Paris1898",
                "H10": "L_Historic_Cambridge1936",
                "H11": "L_Historic_Mainz1455",
                "H12": "L_Historic_Rome1633",
                "H13": "L_Historic_Scutari1854",
                "H14": "L_Historic_Montgomery1955",
                "H15": "L_Historic_Langley1962"}[aid]

    def handoff_anchor_to_present(self, aid):
        """An anchor's / historic quest's return shift: back to ch. 13b
        on L_Josh_FAR. No timeline move — the anchor changed nothing
        (a historic save is a micro-ripple flag, applied by the quest
        itself). Returns the map."""
        if aid not in ("A2", "A3", "A4", "H1", "H2", "H3", "H4", "H5",
                       "H6", "H7", "H8", "H9", "H10",
                       "H11", "H12", "H13", "H14", "H15"):
            raise ValueError("unknown anchor %s" % aid)
        if aid.startswith("H"):
            self.flags.add("historic_%s_complete" % aid.lower())
        else:
            self.flags.add("anchor_%s_complete" % aid.lower())
        self.set_chapter("13b")
        return "L_Josh_FAR"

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
        # Hub-life conversations expire the same way (hub_life.py, merged
        # Nov 21): a ripple kills the walk-and-talks it leaves behind,
        # and they land in the same Erased log. Lazy import: hub_life
        # imports game_state, so a top-level import would be circular.
        try:
            from . import hub_life as _HL
        except ImportError:
            import hub_life as _HL
        _talked = frozenset(f for f in self.flags if f.startswith("talked_"))
        for cid in _HL.hub_erased_on_ripple(self.timeline_sid, to_sid, _talked):
            if cid not in self.erased_quests():
                self.erased_log.append((cid, self.timeline_sid, to_sid))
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
        return {"save_version": SAVE_VERSION,
                "chapter": self.chapter, "timeline_sid": self.timeline_sid,
                "completed_beats": sorted(self.completed_beats),
                "choices": dict(self.choices),
                "quests_done": sorted(self.quests_done),
                "erased_log": [list(e) for e in self.erased_log],
                "flags": sorted(self.flags), "headache": self.headache,
                "dialogue_log": [dict(e) for e in self.dialogue_log],
                "ngplus": self.ngplus, "ngplus_cycles": self.ngplus_cycles,
                "ngplus_chapters": sorted(self.ngplus_chapters)}

    @classmethod
    def from_dict(cls, d):
        """Tolerant load: unknown fields are ignored (a newer save can
        be read by an older build), missing fields get defaults, an
        unknown chapter / state falls back to the prologue instead of
        crashing, and the headache meter is clamped to 0..100."""
        if not isinstance(d, dict):
            return cls()
        chapter = d.get("chapter", "P")
        if chapter not in CHAPTERS:
            chapter = "P"
        sid = d.get("timeline_sid", "S0")
        if sid not in TL.STATES:
            sid = "S0"
        gs = cls(chapter, sid)
        gs.completed_beats = set(d.get("completed_beats", []) or [])
        gs.choices = dict(d.get("choices", {}) or {})
        gs.quests_done = set(d.get("quests_done", []) or [])
        gs.erased_log = [tuple(e) for e in (d.get("erased_log", []) or [])]
        gs.flags = set(d.get("flags", []) or [])
        try:
            gs.headache = max(0.0, min(100.0, float(d.get("headache", 0.0))))
        except (TypeError, ValueError):
            gs.headache = 0.0
        gs.dialogue_log = [dict(e) for e in (d.get("dialogue_log", []) or [])]
        gs.ngplus = bool(d.get("ngplus", False))
        try:
            gs.ngplus_cycles = int(d.get("ngplus_cycles", 0) or 0)
        except (TypeError, ValueError):
            gs.ngplus_cycles = 0
        gs.ngplus_chapters = {c for c in (d.get("ngplus_chapters", []) or [])
                              if c in CHAPTERS}
        return gs

    def save(self, path):
        """Atomic save: write a temp file, then os.replace() it over the
        old save, so a crash mid-write never leaves a half-written
        file. The previous save is kept as <path>.bak."""
        if not path:
            return False
        try:
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self.to_dict(), fh, indent=2, sort_keys=True)
            try:
                if os.path.exists(path):
                    os.replace(path, path + ".bak")
            except Exception:
                pass
            os.replace(tmp, path)
            return True
        except Exception:
            return False

    @classmethod
    def load(cls, path):
        """Load a save; if the main file is corrupt or unreadable, fall
        back to the .bak, and if that fails too, start fresh (never crash
        the game on a bad save)."""
        for candidate in (path, (path + ".bak") if path else None):
            try:
                if candidate and os.path.exists(candidate):
                    with open(candidate, encoding="utf-8") as fh:
                        return cls.from_dict(json.load(fh))
            except Exception:
                continue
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
