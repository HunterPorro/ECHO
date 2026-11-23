"""Menus / UI layer — pure data + state machine, no `unreal` import.

What this is: every screen in the game as data a UMG widget (built on
the laptop — see WIDGETS) reads, plus a pure-Python state machine that
mirrors the widget flow exactly, so the flow can be tested offline
before any Blueprint exists. The directors never touch menus directly;
the PlayerController (packaging.py: BP_ECHO_PlayerController) owns the
menu stack, pauses the director (time dilation 0), and resumes it.

Screens:
    main_menu     Continue / New Game / New Game+ / Chapter Select /
                  Settings / Journal / How to Play / Quit
    pause         Resume / Settings / Save & Quit to Main Menu
    chapter_select  every chapter in game_state.CHAPTERS; a chapter is
                  unlocked once the player has reached it (its index
                  <= the current chapter's index) or in an earlier
                  New Game+ cycle (epilogue.py: ngplus_chapters).
                  Locked chapters show their number only — no name,
                  no spoiler. A chapter reached via a Trials detour
                  starts in its detour state (game_state.
                  chapter_entry_state), not the CHAPTER_MAP state.
    settings      audio buses, subtitles, difficulty, colour-blind
                  mode, photosensitivity, camera shake, head bob
                  (PlayerSettings — saved separately from the campaign
                  save, so a settings change never touches a save file)
    journal       Echoes found / Ledger pages / Rivers journals /
                  Sprint 5 field notes / companion conversations /
                  the Erased page, all read from the shared GameState
                  via collectibles.py and hud.erased_page
    save_slots    3 slots + autosave (at every handoff)
    how_to_play   the controls, Timeline Sight, headache, ripples
    credits       the team, the script credit, the open-font + CC0
                  attributions (audio catalogue, Poly Haven assets)

The dialogue widget: game-systems.md named WBP_DialogueChoice as a
laptop step with a one-paragraph spec. WIDGETS below turns that into a
concrete build checklist — canvas, every element, its anchor, its
binding to the director's D.choose(n) — and DialogueWidgetState is
the pure-Python mirror of it: it opens on a ChoiceSession, prints the
same lines the console path prints, and closes on pick / timeout.
Until the widget exists, the console path (dialogue.py) is the usable
PIE path; the widget must not change what a pick does, only how the
player makes it.
"""
import json
import os

from . import collectibles as CX
from . import dialogue as DLG
from . import game_state as GS
from . import hud as HUD

# ---------------------------------------------------------------------------
# Screens and navigation.
# ---------------------------------------------------------------------------
SCREENS = {
    "main_menu": {"title": "ECHO", "subtitle": "A story about time, and what it costs.",
                  "entries": ["continue", "new_game", "new_game_plus", "chapter_select",
                              "settings", "journal", "how_to_play", "credits", "quit"],
                  "note": "Continue is greyed out when no save exists. New Game+ is greyed out until a save has finished ch. E."},
    "pause": {"title": "Paused", "subtitle": "",
              "entries": ["resume", "settings", "save_and_quit"],
              "note": "Pausing sets time dilation 0; the director's tick stops."},
    "chapter_select": {"title": "Chapters", "subtitle": "Locked chapters show their number only.",
                       "entries": ["chapter_list", "back"],
                       "note": "Unlocked = reached. A chapter unlocks when the player arrives there."},
    "settings": {"title": "Settings", "subtitle": "",
                 "entries": ["audio", "subtitles", "difficulty", "accessibility",
                             "controls", "back"],
                 "note": "Settings save to ECHO_settings.json, never into the campaign save."},
    "journal": {"title": "Journal", "subtitle": "What Josh remembers. Only he can.",
                "entries": ["echoes", "ledger", "rivers_journals", "conversations",
                            "erased", "back"],
                "note": "The Erased page is the only place lost quests are remembered."},
    "save_slots": {"title": "Save", "subtitle": "",
                   "entries": ["slot_1", "slot_2", "slot_3", "autosave", "back"],
                   "note": "3 slots + autosave. Autosave fires at every handoff."},
    "how_to_play": {"title": "How to Play", "subtitle": "",
                    "entries": ["back"],
                    "note": "Controls, Timeline Sight, headache, ripples, expiring quests."},
    "credits": {"title": "Credits", "subtitle": "",
                "entries": ["back"],
                "note": "Script: Hunter Porro. Open fonts + CC0 attributions listed here."},
}

# (from_screen, entry) -> to_screen. "back" pops the stack.
NAVIGATION = {
    ("main_menu", "continue"): "in_game",
    ("main_menu", "new_game"): "in_game",
    ("main_menu", "new_game_plus"): "in_game",
    ("main_menu", "chapter_select"): "chapter_select",
    ("main_menu", "settings"): "settings",
    ("main_menu", "journal"): "journal",
    ("main_menu", "how_to_play"): "how_to_play",
    ("main_menu", "credits"): "credits",
    ("main_menu", "quit"): "quit",
    ("pause", "resume"): "in_game",
    ("pause", "settings"): "settings",
    ("pause", "save_and_quit"): "main_menu",
    ("chapter_select", "chapter_list"): "in_game",
    ("chapter_select", "back"): "main_menu",
    ("settings", "back"): "main_menu",
    ("journal", "back"): "main_menu",
    ("save_slots", "back"): "pause",
    ("how_to_play", "back"): "main_menu",
    ("credits", "back"): "main_menu",
}

# ---------------------------------------------------------------------------
# Player settings — saved separately from the campaign save.
# ---------------------------------------------------------------------------
SETTINGS_VERSION = 1
SETTINGS_FILENAME = "ECHO_settings.json"

DIFFICULTIES = ("story", "standard", "hard")
COLOURBLIND_MODES = ("none", "protan", "deutan", "tritan")


class PlayerSettings:
    """Settings, with tolerant load (missing fields get defaults, bad
    values clamp). The campaign save (game_state.SAVE_VERSION) never
    carries settings — they live in their own file."""

    def __init__(self):
        self.master_volume = 80
        self.music_volume = 70
        self.sfx_volume = 80
        self.vo_volume = 90
        self.ambience_volume = 70
        self.subtitles = True
        self.subtitle_size = 100          # percent, 75..150
        self.subtitle_background = True   # dark backing behind captions
        self.difficulty = "standard"
        self.colourblind_mode = "none"
        self.photosensitivity = False     # reduce flashes (accessibility.py)
        self.photosensitivity_mode = "reduce"  # off / reduce / strict (accessibility.PHOTOSENSITIVITY_MODES)
        self.high_contrast = False        # opaque subtitles, 2 px outline, filled icons
        self.tts_enabled = False          # read captions aloud (accessibility.tts_queue)
        self.tts_rate = 1.0               # 0.5..2.0
        self.camera_shake = 100           # percent, 0..100
        self.head_bob = True
        self.headache_vignette = 100      # percent of the vignette strength
        self.reduce_motion = False        # camera shake off, head bob off

    def to_dict(self):
        return {"settings_version": SETTINGS_VERSION,
                "master_volume": self.master_volume, "music_volume": self.music_volume,
                "sfx_volume": self.sfx_volume, "vo_volume": self.vo_volume,
                "ambience_volume": self.ambience_volume, "subtitles": self.subtitles,
                "subtitle_size": self.subtitle_size,
                "subtitle_background": self.subtitle_background,
                "difficulty": self.difficulty, "colourblind_mode": self.colourblind_mode,
                "photosensitivity": self.photosensitivity, "camera_shake": self.camera_shake,
                "photosensitivity_mode": self.photosensitivity_mode,
                "high_contrast": self.high_contrast, "tts_enabled": self.tts_enabled,
                "tts_rate": self.tts_rate,
                "head_bob": self.head_bob, "headache_vignette": self.headache_vignette,
                "reduce_motion": self.reduce_motion}

    @classmethod
    def from_dict(cls, d):
        s = cls()
        if not isinstance(d, dict):
            return s
        for key in ("master_volume", "music_volume", "sfx_volume", "vo_volume",
                    "ambience_volume"):
            try:
                setattr(s, key, max(0, min(100, int(d.get(key, getattr(s, key))))))
            except (TypeError, ValueError):
                pass
        s.subtitles = bool(d.get("subtitles", s.subtitles))
        try:
            s.subtitle_size = max(75, min(150, int(d.get("subtitle_size", s.subtitle_size))))
        except (TypeError, ValueError):
            pass
        s.subtitle_background = bool(d.get("subtitle_background", s.subtitle_background))
        if d.get("difficulty") in DIFFICULTIES:
            s.difficulty = d["difficulty"]
        if d.get("colourblind_mode") in COLOURBLIND_MODES:
            s.colourblind_mode = d["colourblind_mode"]
        s.photosensitivity = bool(d.get("photosensitivity", s.photosensitivity))
        if d.get("photosensitivity_mode") in ("off", "reduce", "strict"):
            s.photosensitivity_mode = d["photosensitivity_mode"]
        s.high_contrast = bool(d.get("high_contrast", s.high_contrast))
        s.tts_enabled = bool(d.get("tts_enabled", s.tts_enabled))
        try:
            s.tts_rate = max(0.5, min(2.0, float(d.get("tts_rate", s.tts_rate))))
        except (TypeError, ValueError):
            pass
        try:
            s.camera_shake = max(0, min(100, int(d.get("camera_shake", s.camera_shake))))
        except (TypeError, ValueError):
            pass
        s.head_bob = bool(d.get("head_bob", s.head_bob))
        try:
            s.headache_vignette = max(0, min(100, int(d.get("headache_vignette", s.headache_vignette))))
        except (TypeError, ValueError):
            pass
        s.reduce_motion = bool(d.get("reduce_motion", s.reduce_motion))
        if s.reduce_motion:
            s.camera_shake = 0
            s.head_bob = False
        return s

    def save(self, path):
        if not path:
            return False
        try:
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self.to_dict(), fh, indent=2, sort_keys=True)
            os.replace(tmp, path)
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

    def volumes_for_audio(self):
        """Volumes for audio.AudioSession."""
        return {"master": self.master_volume, "music": self.music_volume,
                "sfx": self.sfx_volume, "vo": self.vo_volume,
                "ambience": self.ambience_volume}


# ---------------------------------------------------------------------------
# Menu state machine — mirrors the UMG flow exactly, testable offline.
# ---------------------------------------------------------------------------
class MenuState:
    """A screen stack. open() pushes, back() pops, select() follows
    NAVIGATION. 'in_game' and 'quit' are terminal states of the stack:
    in_game empties it (the director resumes), quit ends the session."""

    def __init__(self, start="main_menu"):
        self.stack = [start]
        self.quit = False

    @property
    def current(self):
        return self.stack[-1] if self.stack else "in_game"

    def open(self, screen):
        if screen not in SCREENS and screen not in ("in_game",):
            raise ValueError("unknown screen %s" % screen)
        if screen == "in_game":
            self.stack = []
            return self.current
        self.stack.append(screen)
        return self.current

    def select(self, entry):
        """Pick an entry on the current screen. Returns the new screen."""
        cur = self.current
        if entry == "back":
            return self.back()
        target = NAVIGATION.get((cur, entry))
        if target is None:
            raise ValueError("no navigation from %s via %s" % (cur, entry))
        if target == "quit":
            self.quit = True
            return "quit"
        if target == "in_game":
            self.stack = []
            return "in_game"
        self.stack.append(target)
        return target

    def back(self):
        if len(self.stack) <= 1:
            return self.current
        self.stack.pop()
        return self.current


# ---------------------------------------------------------------------------
# Chapter select — unlocked once reached, locked chapters show no name.
# ---------------------------------------------------------------------------
def chapter_unlocked(chapter, gs):
    """A chapter is unlocked when the player has reached it: its index
    in CHAPTERS is <= the current chapter's index, or the chapter was
    reached in an earlier New Game+ cycle (gs.ngplus_chapters). The
    prologue is always unlocked."""
    if chapter == "P":
        return True
    if chapter in getattr(gs, "ngplus_chapters", set()):
        return True
    if chapter not in GS.CHAPTERS or gs.chapter not in GS.CHAPTERS:
        return False
    return GS.CHAPTERS.index(chapter) <= GS.CHAPTERS.index(gs.chapter)


def chapter_replay_encounters(chapter, gs):
    """Sprint 5 encounters replayable from this chapter (systems_deep
    CHAPTER_SELECT_DEEP): the chapter must be unlocked AND the rule's
    unlock beat must be in the save's finished beats. The H3 / A4 rules
    are not here — historic quests and anchors are not in CHAPTER_MAP,
    so those encounters unlock in their own directors, not chapter
    select. Returns [{encounter, note}]."""
    from .systems_deep import CHAPTER_SELECT_DEEP
    out = []
    for rule in CHAPTER_SELECT_DEEP:
        if rule["chapter"] != chapter:
            continue
        if rule["chapter"] not in GS.CHAPTER_MAP:
            continue
        if not chapter_unlocked(chapter, gs):
            continue
        if rule["unlock_beat"] not in gs.completed_beats:
            continue
        out.append({"encounter": rule["encounter"], "note": rule["note"]})
    return out


def chapter_select_entries(gs):
    """One entry per chapter: (chapter, unlocked, label). Locked
    chapters show their number only — no name, no spoiler. Each entry
    also lists its replayable Sprint 5 encounters (see
    chapter_replay_encounters)."""
    out = []
    for ch in GS.CHAPTERS:
        map_name, sid = GS.CHAPTER_MAP[ch]
        unlocked = chapter_unlocked(ch, gs)
        # A chapter reached via a Trials detour starts in its detour
        # state (game_state.chapter_entry_state), not the map state.
        entry_sid = GS.chapter_entry_state(ch, gs) if unlocked else ""
        label = ("ch. %s — %s (%s)" % (ch, map_name, entry_sid)) if unlocked else "ch. %s — ???" % ch
        out.append({"chapter": ch, "unlocked": unlocked, "label": label,
                    "map": map_name if unlocked else "", "state": entry_sid,
                    "replays": chapter_replay_encounters(ch, gs) if unlocked else []})
    return out


# ---------------------------------------------------------------------------
# Save slots — 3 slots + autosave, each a campaign save file.
# The slot contract lives in game_state (the arbiter); these delegate
# so the menu and the save system can never drift.
# ---------------------------------------------------------------------------
SAVE_SLOTS = GS.SAVE_SLOTS
SLOT_FILENAMES = GS.SLOT_FILENAMES


def slot_summary(gs):
    """What a save slot shows on the menu: chapter, state, progress,
    and the human-readable slot label (save deepening 3)."""
    return {"chapter": gs.chapter, "timeline_sid": gs.timeline_sid,
            "beats_done": len(gs.completed_beats),
            "quests_done": len(gs.quests_done),
            "erased": len(gs.erased_log),
            "headache": round(gs.headache, 1),
            "playtime_seconds": round(gs.playtime_seconds, 1),
            "label": GS.slot_label_for_state(gs)}


def save_to_slot(gs, slot, directory):
    """Write the campaign save into a slot. Returns the path or None."""
    return GS.save_to_slot(gs, slot, directory)


def load_from_slot(slot, directory):
    """Load a campaign save from a slot. Missing / corrupt -> a fresh game."""
    return GS.load_from_slot(slot, directory)


def delete_slot(slot, directory, loaded_slot=None):
    """Delete a save slot: the slot file and its backup chain
    (game_state is the arbiter)."""
    return GS.delete_slot(slot, directory, loaded_slot)


def quick_save(gs, directory):
    """Quick-save to the dedicated quick slot (game_state is the arbiter)."""
    return GS.quick_save(gs, directory)


def quick_load(directory):
    """Quick-load from the dedicated quick slot. Missing / corrupt -> a fresh game."""
    return GS.quick_load(directory)


def autosave(gs, directory):
    """Autosave fires at every handoff (the directors call this)."""
    return save_to_slot(gs, "autosave", directory)


# ---------------------------------------------------------------------------
# Journal viewer — what the Journal screen shows, from the shared save.
# ---------------------------------------------------------------------------
def journal_pages(gs):
    """The Journal's tabs, each a list of {id, title, text, found}."""
    echoes = [{"id": e[0], "title": e[1], "text": e[5], "found": ("echo_%s" % e[0]) in gs.flags}
              for e in CX.ECHOES + CX.HUB_ECHOES + CX.HUB2_ECHOES + CX.HUB3_ECHOES + CX.HUB4_ECHOES + CX.HUB5_ECHOES + CX.HUB6_ECHOES + CX.DEEPEN4_ECHOES + CX.HISTORIC_ECHOES + CX.DETAIL4_ECHOES]
    # A Ledger page is "found" when it has been read (flag ledger_<state>,
    # set by CX.read_ledger); the current state's page is always readable.
    ledger = [{"id": sid, "title": page[0], "text": page[1],
               "found": ("ledger_%s" % sid) in gs.flags or sid == gs.timeline_sid}
              for sid, page in sorted(CX.LEDGER_PAGES.items())]
    journals = ([{"id": j[0], "title": "Rivers' journal — %s" % j[1], "text": j[4],
                 "found": ("journal_%s" % j[0]) in gs.flags}
                for j in CX.JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.HUB_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.HUB2_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.HUB3_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.HUB4_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.HUB5_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.HUB6_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.JOSH6_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — ch. %s" % j[1], "text": j[4],
                  "found": ("journal_%s" % j[0]) in gs.flags}
                 for j in CX.DETAIL4_JOURNALS]
              + [{"id": j[0], "title": "Josh's field note — anchor %s" % j[1], "text": j[4],
                  "found": ("note_%s" % j[0]) in gs.flags}
                 for j in CX.ANCHOR_NOTES]
              + [{"id": n[0], "title": "Josh's field note — historic %s" % n[1], "text": n[4],
                  "found": ("note_%s" % n[0]) in gs.flags}
                 for n in CX.HISTORIC_NOTES])
    # Sprint 5 field notes (systems_deep.JOURNAL_DEEP): a sixth Journal
    # section. Found = flag fieldnote_<id> in the save; unfound shows
    # "???" like the rest of the Journal. Lazy import: systems_deep
    # imports the shared systems, so a top-level import would be circular.
    from .systems_deep import JOURNAL_DEEP
    field_notes = [{"id": n["id"], "title": n["title"], "text": n["text"],
                    "found": n["flag"] in gs.flags}
                   for n in JOURNAL_DEEP]
    convs = [{"id": c[0], "title": "%s — %s" % (c[1], c[6]), "text": " / ".join(l[1] for l in c[7]),
              "found": ("talked_%s" % c[0]) in gs.flags}
             for c in CX.CONVERSATIONS]
    erased = [{"id": qid, "title": "Erased: %s" % qid,
               "text": "Lost when the world moved %s -> %s." % (frm, to), "found": True}
              for qid, frm, to in HUD.erased_page(gs)]
    return {"echoes": echoes, "ledger": ledger, "rivers_journals": journals,
            "field_notes": field_notes,
            "conversations": convs, "erased": erased}


# ---------------------------------------------------------------------------
# New Game+ display, journal filter, audio mix wiring, subtitle preview.
# (Audio / menus sprint.) Each is pure and console-verifiable, so the
# laptop widgets read the same functions the validator runs.
# ---------------------------------------------------------------------------
def ngplus_display(gs):
    """What the main menu shows about New Game+. Returns {available,
    cycles, chapters, reason}: available only once a save has finished
    ch. E (epilogue.new_game_plus sets gs.ngplus); chapters are the
    chapters unlocked in earlier cycles, in campaign order."""
    cycles = getattr(gs, "ngplus_cycles", 0)
    chapters = [c for c in GS.CHAPTERS if c in getattr(gs, "ngplus_chapters", set())]
    available = bool(getattr(gs, "ngplus", False))
    reason = ("New Game+ unlocked — %d earlier cycle(s), %d chapter(s) carried over."
              % (cycles, len(chapters))) if available else \
        "Finish ch. E (the epilogue) to unlock New Game+."
    return {"available": available, "cycles": cycles, "chapters": chapters,
            "reason": reason}


def journal_filter(gs, state=None):
    """Journal pages filtered by timeline state. The filter applies to
    the state-bound tabs: Ledger (one page per state) and Erased (a
    lost quest's from -> to move). Echoes, journals, field notes and
    conversations are not bound to one state, so they are returned
    whole. state=None returns the full journal."""
    pages = journal_pages(gs)
    if state is None:
        return pages
    from . import timeline as TL
    if state not in TL.STATES:
        raise ValueError("unknown timeline state %s" % state)
    pages["ledger"] = [p for p in pages["ledger"] if p["id"] == state]
    pages["erased"] = [e for e in pages["erased"]
                       if state in e["text"]]
    return pages


def apply_settings_to_audio(settings):
    """Wire PlayerSettings volumes into a fresh AudioSession. The
    settings file owns the numbers; the session owns the mix. Returns
    the session (volumes 0..100, already clamped by from_dict)."""
    from . import audio as AU
    vols = settings.volumes_for_audio()
    return AU.AudioSession(master=vols["master"], music=vols["music"],
                           sfx=vols["sfx"], vo=vols["vo"],
                           ambience=vols["ambience"])


def preview_mix(settings, context=None):
    """What the mix sounds like with these settings: {bus: volume}
    plus, when a ducking context is given, the dB map the session
    applies (audio.MIX_DUCKING). No audio plays offline — this is the
    record the Settings screen's preview row shows."""
    from . import audio as AU
    out = dict(settings.volumes_for_audio())
    if context is not None:
        if context not in AU.MIX_DUCKING:
            raise ValueError("unknown ducking context %s" % context)
        out["ducking_db"] = dict(AU.MIX_DUCKING[context])
    return out


def subtitle_preview(settings, beat_id):
    """The subtitle the player would see for a beat, with the settings
    applied: [] when subtitles are off, else [{speaker, text, size_pct,
    background, colour}]. Colour is decoration — the speaker NAME is
    always in the caption (accessibility.SUBTITLE_STYLE)."""
    from . import accessibility as AC
    if not settings.subtitles:
        return []
    out = []
    for cap in AC.subtitle_for(beat_id):
        colour = AC.SUBTITLE_STYLE["speaker_colours"].get(cap["speaker"], "#FFFFFF")
        out.append({"speaker": cap["speaker"], "text": cap["text"],
                    "response": cap["response"], "choice_id": cap["choice_id"],
                    "size_pct": settings.subtitle_size,
                    "background": settings.subtitle_background,
                    "colour": colour})
    narration = AC.narration_for(beat_id)
    if narration and not out:
        out.append({"speaker": "narrator", "text": narration, "response": "",
                    "choice_id": "", "size_pct": settings.subtitle_size,
                    "background": settings.subtitle_background,
                    "colour": "#FFFFFF"})
    return out


# ---------------------------------------------------------------------------
# Dialogue widget — the concrete Blueprint build checklist.
# ---------------------------------------------------------------------------
WIDGETS = [
    {"name": "WBP_MainMenu", "parent": "UserWidget",
     "canvas": "Full screen, black. Title ECHO (Playfair Display, 96pt, centred, top third).",
     "elements": [
         {"name": "Title", "type": "TextBlock", "anchor": "top centre",
          "text": "ECHO", "binding": "none"},
         {"name": "Subtitle", "type": "TextBlock", "anchor": "top centre, below Title",
          "text": "A story about time, and what it costs.", "binding": "none"},
         {"name": "MenuList", "type": "VerticalBox", "anchor": "centre",
          "text": "Continue / New Game / New Game+ / Chapter Select / Settings / Journal / How to Play / Credits / Quit",
          "binding": "each button -> MenuState.select(entry); Continue disabled when no save exists"},
         {"name": "Version", "type": "TextBlock", "anchor": "bottom right",
          "text": "ECHO v0.1 — prototype build", "binding": "none"}],
     "laptop_steps": ["Create the widget in Content/ECHO/UI/", "bind the buttons to MenuState via the Python bridge (packaging.py BP_ECHO_PlayerController)", "grey out Continue when no slot file exists"]},
    {"name": "WBP_PauseMenu", "parent": "UserWidget",
     "canvas": "Full screen, translucent black over the frozen game.",
     "elements": [
         {"name": "Title", "type": "TextBlock", "anchor": "centre top", "text": "Paused", "binding": "none"},
         {"name": "MenuList", "type": "VerticalBox", "anchor": "centre",
          "text": "Resume / Settings / Save & Quit to Main Menu",
          "binding": "Resume -> time dilation 1, pop the stack; Save & Quit -> autosave, main menu"}],
     "laptop_steps": ["Pause sets time dilation 0 on the Director; Resume sets it back to 1", "Save & Quit calls autosave() before leaving"]},
    {"name": "WBP_ChapterSelect", "parent": "UserWidget",
     "canvas": "Full screen. A scrollable list, one row per chapter.",
     "elements": [
         {"name": "ChapterList", "type": "ScrollBox + VerticalBox", "anchor": "centre",
          "text": "One row per chapter (menus.chapter_select_entries)",
          "binding": "unlocked rows -> load that chapter's map; locked rows show '???' and do nothing"},
         {"name": "Back", "type": "Button", "anchor": "bottom centre",
          "text": "Back", "binding": "MenuState.back()"}],
     "laptop_steps": ["Build the list from chapter_select_entries(gs) at open time", "loading a chapter sets the GameState chapter and opens its map (game_state.CHAPTER_MAP)"]},
    {"name": "WBP_Settings", "parent": "UserWidget",
     "canvas": "Full screen. Sections: Audio / Subtitles / Difficulty / Accessibility / Controls.",
     "elements": [
         {"name": "AudioSliders", "type": "Slider x5", "anchor": "top",
          "text": "Master / Music / SFX / VO / Ambience (0..100)",
          "binding": "PlayerSettings volumes -> audio.AudioSession.set_volume"},
         {"name": "SubtitleToggle", "type": "CheckBox", "anchor": "left",
          "text": "Subtitles on/off, size 75..150%, background on/off",
          "binding": "PlayerSettings.subtitles / subtitle_size / subtitle_background"},
         {"name": "DifficultyList", "type": "ComboBox", "anchor": "left",
          "text": "Story / Standard / Hard",
          "binding": "PlayerSettings.difficulty -> accessibility.DIFFICULTY"},
         {"name": "AccessibilityList", "type": "ComboBox + CheckBoxes", "anchor": "left",
          "text": "Colour-blind mode / Photosensitivity / Reduce motion / Camera shake / Head bob",
          "binding": "PlayerSettings -> accessibility colour-blind + photosensitivity tables"}],
     "laptop_steps": ["Settings save to ECHO_settings.json on change (PlayerSettings.save)", "apply immediately: volumes to the AudioSession, difficulty to the next beat"]},
    {"name": "WBP_Journal", "parent": "UserWidget",
     "canvas": "Full screen, paper background. Five tabs.",
     "elements": [
         {"name": "Tabs", "type": "HorizontalBox", "anchor": "top",
          "text": "Echoes / Ledger / Rivers' Journals / Conversations / Erased",
          "binding": "each tab -> menus.journal_pages(gs)[tab]"},
         {"name": "PageList", "type": "ScrollBox", "anchor": "centre",
          "text": "One torn-paper card per found item; unfound items show '???'",
          "binding": "found = the item's flag in gs.flags (see journal_pages)"}],
     "laptop_steps": ["Open from the main menu or the pause menu", "the Erased tab reads hud.erased_page(gs)"]},
    {"name": "WBP_DialogueChoice", "parent": "UserWidget",
     "canvas": "Bottom third of the screen, torn-paper panel. Speaker name above the line.",
     "elements": [
         {"name": "SpeakerName", "type": "TextBlock", "anchor": "bottom, above the panel",
          "text": "<speaker>", "binding": "dialogue.ChoiceSession.beat_id -> accessibility speaker map"},
         {"name": "ChoiceList", "type": "VerticalBox", "anchor": "bottom centre",
          "text": "One button per choice, in the order ChoiceSession.present_lines prints them",
          "binding": "button n -> the active director's D.choose(n); keyboard 1..4 works too"},
         {"name": "TimerBar", "type": "ProgressBar", "anchor": "bottom, under the panel",
          "text": "Timed beats only (P02 10 s, T03 15 s, T3B.7 / J13.3 / JE.2 10 s)",
          "binding": "ChoiceSession.seconds_left() / timed_seconds; on 0 the widget closes and the director auto-picks 1"},
         {"name": "SubtitleLine", "type": "TextBlock", "anchor": "bottom, above ChoiceList",
          "text": "<the line being answered>", "binding": "accessibility.subtitle_for(beat_id)"}],
     "laptop_steps": ["Create the widget in Content/ECHO/UI/", "the director opens it when a ChoiceSession opens and hides it on pick / timeout — the widget must NOT change what a pick does, only how the player makes it", "the console path (D.choose) stays working alongside the widget", "test with P02 (timed, 10 s) first: the timer bar must drain and the default must fire"]},
    {"name": "WBP_HUD", "parent": "UserWidget",
     "canvas": "Full screen, no background. Torn-paper objective top-left; vignette overlay; state indicator centre-top (Sight only).",
     "elements": [
         {"name": "ObjectiveNote", "type": "TextBlock", "anchor": "top left",
          "text": "OBJECTIVE — <name>", "binding": "hud.objective_note(beat)"},
         {"name": "HeadacheVignette", "type": "Image (radial gradient)", "anchor": "full screen",
          "text": "", "binding": "hud.headache_vignette(headache) — opacity 0..0.35, never a bar"},
         {"name": "StateIndicator", "type": "TextBlock", "anchor": "top centre",
          "text": "<state> — <era>", "binding": "hud.state_indicator(state, sight_on) — hidden unless Sight is on"},
         {"name": "SubtitleLine", "type": "TextBlock", "anchor": "bottom centre",
          "text": "<caption>", "binding": "accessibility.subtitle_for(beat_id) when subtitles are on"},
         {"name": "SuspicionText", "type": "TextBlock", "anchor": "centre, under the crosshair",
          "text": "<suspicion %>", "binding": "combat suspicion as a number + word (calm / suspicious / alerted), never colour-only"}],
     "laptop_steps": ["No minimap, no health bar, no armor bar — the validator rejects them (hud.validate_hud)", "the suspicion readout is a number AND a word, so colour-blind players get the same information", "test the vignette at headache 0 / 50 / 90"]},
]

HOW_TO_PLAY = [
    ("Move / look", "WASD + mouse. Third-person, over-the-shoulder."),
    ("Timeline Sight", "Hold the Sight button to see the other timeline. It costs headache (+1/s)."),
    ("Headache", "Ripples +25, time jumps +30, fixed points +25. At 80+ the screen pulses and the game suggests resting."),
    ("Dialogue", "Pick with the buttons (or keys 1-4). Timed beats default to option 1 — a rushed pick is recorded as timed_out."),
    ("Deduction", "Link evidence on the board (D.link), place equations in order (D.place), pick the file (D.pick). Wrong answers never fail you."),
    ("Ripples", "A ripple rewrites the city. Quests tied to the old state expire — the Journal's Erased page remembers them."),
    ("No rollback", "Travel can't restore a previous state. Expired quests stay lost. That is the point."),
    ("Pause", "Esc: pause menu. Settings, save & quit, journal."),
]


def validate_menus():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    # Every screen's entries are navigable or are the back button.
    for screen, spec in SCREENS.items():
        if not spec["entries"]:
            errors.append("screen %s has no entries" % screen)
        for entry in spec["entries"]:
            if entry == "back":
                continue
            if (screen, entry) not in NAVIGATION and entry not in (
                    "resume", "continue", "new_game", "chapter_list", "slot_1",
                    "slot_2", "slot_3", "autosave", "audio", "subtitles",
                    "difficulty", "accessibility", "controls", "echoes",
                    "ledger", "rivers_journals", "conversations", "erased"):
                errors.append("screen %s entry %s has no navigation" % (screen, entry))
    # The state machine: main menu -> settings -> back lands on main menu.
    m = MenuState()
    check_screen = m.select("settings")
    if check_screen != "settings":
        errors.append("main menu -> settings did not open settings")
    if m.back() != "main_menu":
        errors.append("settings back did not return to the main menu")
    m2 = MenuState()
    m2.select("chapter_select")
    if m2.select("back") != "main_menu":
        errors.append("chapter select back did not return to the main menu")
    m3 = MenuState()
    try:
        m3.select("no_such_entry")
        errors.append("MenuState accepted an unknown entry")
    except ValueError:
        pass
    try:
        MenuState().open("no_such_screen")
        errors.append("MenuState opened an unknown screen")
    except ValueError:
        pass
    # Chapter select: every chapter in the game is listed, exactly once,
    # and the prologue is always unlocked.
    gs = GS.GameState()
    entries = chapter_select_entries(gs)
    if [e["chapter"] for e in entries] != list(GS.CHAPTERS):
        errors.append("chapter select does not list every chapter once")
    if not entries[0]["unlocked"] or entries[0]["chapter"] != "P":
        errors.append("prologue is not unlocked in chapter select")
    if any(e["unlocked"] for e in entries[1:]):
        errors.append("a fresh save unlocks chapters past the prologue")
    gs2 = GS.GameState("13b", "S3")
    unlocked = [e["chapter"] for e in chapter_select_entries(gs2) if e["unlocked"]]
    if "13b" not in unlocked or "19" in unlocked:
        errors.append("chapter select unlocks are wrong at ch. 13b: %s" % unlocked)
    locked = [e for e in chapter_select_entries(gs2) if not e["unlocked"]]
    if any(e["label"] != "ch. %s — ???" % e["chapter"] for e in locked):
        errors.append("a locked chapter shows more than its number")
    # Save slots: 3 + autosave, filenames distinct, slot round-trip.
    if len(SAVE_SLOTS) != 5 or set(SAVE_SLOTS) != {"slot_1", "slot_2", "slot_3", "autosave", "quick"}:
        errors.append("save slots are not 3 + autosave + quick")
    if len(set(SLOT_FILENAMES.values())) != 5:
        errors.append("save slot filenames are not distinct")
    if "label" not in slot_summary(GS.GameState()):
        errors.append("menus.slot_summary does not carry the slot label")
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        gs3 = GS.GameState("7", "S1")
        gs3.complete_beat("B12")
        path = save_to_slot(gs3, "slot_1", tmp)
        if not path or not os.path.exists(path):
            errors.append("save_to_slot did not write a file")
        back = load_from_slot("slot_1", tmp)
        if back.chapter != "7" or not back.did_beat("B12"):
            errors.append("save slot round-trip lost the chapter / beat")
        if autosave(gs3, tmp) is None:
            errors.append("autosave returned nothing")
        try:
            save_to_slot(gs3, "slot_9", tmp)
            errors.append("save_to_slot accepted an unknown slot")
        except ValueError:
            pass
        missing = load_from_slot("slot_2", tmp)
        if missing.chapter != "P":
            errors.append("loading a missing slot did not start fresh")
    # Settings: defaults sane, bad values clamp, reduce_motion kills shake.
    s = PlayerSettings()
    if s.difficulty != "standard" or not s.subtitles or s.master_volume != 80:
        errors.append("settings defaults are wrong")
    bad = PlayerSettings.from_dict({"master_volume": 999, "subtitle_size": 10,
                                    "difficulty": "impossible", "colourblind_mode": "x",
                                    "reduce_motion": True})
    if bad.master_volume != 100 or bad.subtitle_size != 75:
        errors.append("settings did not clamp bad values")
    if bad.difficulty != "standard" or bad.colourblind_mode != "none":
        errors.append("settings accepted an unknown difficulty / colour-blind mode")
    if bad.camera_shake != 0 or bad.head_bob:
        errors.append("reduce_motion did not kill camera shake / head bob")
    if s.volumes_for_audio() != {"master": 80, "music": 70, "sfx": 80, "vo": 90, "ambience": 70}:
        errors.append("settings volumes for audio are wrong")
    # Journal: six tabs, Echoes / Ledger / journals / field notes /
    # conversations / Erased, counts match the collectibles tables.
    pages = journal_pages(GS.GameState())
    if set(pages) != {"echoes", "ledger", "rivers_journals", "field_notes", "conversations", "erased"}:
        errors.append("journal tabs are %s" % sorted(pages))
    if len(pages["echoes"]) != len(CX.ECHOES) + len(CX.HUB_ECHOES) + len(CX.HUB2_ECHOES) + len(CX.HUB3_ECHOES) + len(CX.HUB4_ECHOES) + len(CX.HUB5_ECHOES) + len(CX.HUB6_ECHOES) + len(CX.DEEPEN4_ECHOES) + len(CX.HISTORIC_ECHOES) + len(CX.DETAIL4_ECHOES):
        errors.append("journal echoes are %d, expected %d" % (len(pages["echoes"]), len(CX.ECHOES) + len(CX.HUB_ECHOES) + len(CX.HUB2_ECHOES) + len(CX.HUB3_ECHOES) + len(CX.HUB4_ECHOES) + len(CX.HUB5_ECHOES) + len(CX.HUB6_ECHOES) + len(CX.DEEPEN4_ECHOES) + len(CX.HISTORIC_ECHOES) + len(CX.DETAIL4_ECHOES)))
    if len(pages["ledger"]) != len(CX.LEDGER_PAGES):
        errors.append("journal ledger pages are %d, expected %d" % (len(pages["ledger"]), len(CX.LEDGER_PAGES)))
    if len(pages["rivers_journals"]) != len(CX.JOURNALS) + len(CX.HUB_JOURNALS) + len(CX.HUB2_JOURNALS) + len(CX.HUB3_JOURNALS) + len(CX.HUB4_JOURNALS) + len(CX.HUB5_JOURNALS) + len(CX.HUB6_JOURNALS) + len(CX.JOSH6_JOURNALS) + len(CX.ANCHOR_NOTES) + len(CX.HISTORIC_NOTES) + len(CX.DETAIL4_JOURNALS):
        errors.append("journal rivers journals are %d, expected %d" % (len(pages["rivers_journals"]), len(CX.JOURNALS) + len(CX.HUB_JOURNALS) + len(CX.HUB2_JOURNALS) + len(CX.HUB3_JOURNALS) + len(CX.HUB4_JOURNALS) + len(CX.HUB5_JOURNALS) + len(CX.HUB6_JOURNALS) + len(CX.JOSH6_JOURNALS) + len(CX.ANCHOR_NOTES) + len(CX.HISTORIC_NOTES) + len(CX.DETAIL4_JOURNALS)))
    from .systems_deep import JOURNAL_DEEP
    if len(pages["field_notes"]) != len(JOURNAL_DEEP):
        errors.append("journal field notes are %d, expected %d" % (len(pages["field_notes"]), len(JOURNAL_DEEP)))
    if len(pages["conversations"]) != len(CX.CONVERSATIONS):
        errors.append("journal conversations are %d, expected %d" % (len(pages["conversations"]), len(CX.CONVERSATIONS)))
    # Widgets: 7, including the dialogue widget and the HUD; the
    # dialogue widget binds to D.choose(n) and the timed beats.
    if len(WIDGETS) != 7:
        errors.append("widgets are %d, expected 7" % len(WIDGETS))
    names = [w["name"] for w in WIDGETS]
    for needed in ("WBP_MainMenu", "WBP_PauseMenu", "WBP_ChapterSelect",
                   "WBP_Settings", "WBP_Journal", "WBP_DialogueChoice", "WBP_HUD"):
        if needed not in names:
            errors.append("widget %s is missing" % needed)
    dlg = next(w for w in WIDGETS if w["name"] == "WBP_DialogueChoice")
    dlg_text = " ".join(e["text"] + " " + e["binding"] for e in dlg["elements"])
    if "D.choose" not in dlg_text or "TimerBar" not in [e["name"] for e in dlg["elements"]]:
        errors.append("dialogue widget does not bind to D.choose / has no timer bar")
    for w in WIDGETS:
        if not w["elements"] or not w["laptop_steps"]:
            errors.append("widget %s has no elements / laptop steps" % w["name"])
    # How to play: covers the mechanics a new player needs.
    how = " ".join(t + " " + d for t, d in HOW_TO_PLAY)
    for word in ("Timeline Sight", "headache", "Dialogue", "Deduction", "Ripples", "Pause"):
        if word not in how:
            errors.append("how-to-play does not cover %s" % word)
    # New Game+ display: a fresh save has no NG+, a finished save does.
    fresh = ngplus_display(GS.GameState())
    if fresh["available"] or fresh["cycles"] != 0 or fresh["chapters"]:
        errors.append("a fresh save shows New Game+ as available")
    if "ch. E" not in fresh["reason"]:
        errors.append("the NG+ lock reason does not name ch. E")
    gs_ng = GS.GameState("E", "S5")
    gs_ng.ngplus = True
    gs_ng.ngplus_cycles = 1
    gs_ng.ngplus_chapters = {"7", "8"}
    done = ngplus_display(gs_ng)
    if not done["available"] or done["cycles"] != 1 or done["chapters"] != ["7", "8"]:
        errors.append("a finished save does not show its NG+ cycles / chapters")
    # Journal filter: state S1 shows only the S1 Ledger page.
    filt = journal_filter(GS.GameState(), "S1")
    if [p["id"] for p in filt["ledger"]] != ["S1"]:
        errors.append("journal filter for S1 did not show only the S1 Ledger page")
    if len(filt["echoes"]) != len(journal_pages(GS.GameState())["echoes"]):
        errors.append("journal filter dropped the state-free Echoes tab")
    try:
        journal_filter(GS.GameState(), "S9")
        errors.append("journal filter accepted an unknown state")
    except ValueError:
        pass
    # Audio mix wiring: settings volumes land in the session, and the
    # preview shows the ducking the player will hear.
    s2 = PlayerSettings()
    s2.master_volume = 50
    s2.music_volume = 40
    session = apply_settings_to_audio(s2)
    if session.volumes["master"] != 50 or session.volumes["music"] != 40:
        errors.append("settings volumes did not reach the AudioSession")
    if session.duck("dialogue_choice_open")["music_db"] != -12:
        errors.append("the wired session does not duck music -12 dB on a choice")
    mix = preview_mix(s2, "dialogue_choice_open")
    if mix["master"] != 50 or mix["ducking_db"]["music_db"] != -12:
        errors.append("mix preview does not show the settings volumes / ducking")
    try:
        preview_mix(s2, "no_such_context")
        errors.append("mix preview accepted an unknown ducking context")
    except ValueError:
        pass
    # Subtitle preview: off means no captions; size and background
    # come from the settings; the speaker colour is decoration.
    s3 = PlayerSettings()
    s3.subtitles = False
    if subtitle_preview(s3, "P02"):
        errors.append("subtitle preview showed captions with subtitles off")
    s3.subtitles = True
    s3.subtitle_size = 150
    prev = subtitle_preview(s3, "P02")
    if not prev or prev[0]["speaker"] != "Rivers" or prev[0]["size_pct"] != 150:
        errors.append("subtitle preview did not show P02 as Rivers at 150%")
    if prev[0]["colour"] != "#E8C86A":
        errors.append("subtitle preview Rivers colour is not the gold from the style table")
    return errors


class DialogueWidgetState:
    """Pure-Python mirror of WBP_DialogueChoice. It opens on a
    ChoiceSession, presents the same lines the console path prints,
    and closes on pick / timeout. The widget must not change what a
    pick does — record_choice still does the work."""

    def __init__(self, session):
        self.session = session
        self.open = True

    def present(self):
        """The lines the widget shows: speaker, the line, the options,
        and the timer (timed beats only)."""
        lines = ["SPEAKER: %s" % self.session.beat_id]
        lines.extend(self.session.present_lines())
        if self.session.timed_seconds is not None:
            lines.append("TIME LEFT: %.1fs" % (self.session.seconds_left() or 0.0))
        return lines

    def choose(self, which, gs):
        """Pick by number / tag, record it, close the widget."""
        choice = self.session.pick(which)
        effect = DLG.record_choice(gs, self.session.beat_id, choice,
                                   timed_out=self.session.timed_out)
        self.open = False
        return choice, effect

    def tick(self, gs):
        """Advance the timer; on timeout, auto-pick and close."""
        auto = self.session.tick()
        if auto is None:
            return None
        effect = DLG.record_choice(gs, self.session.beat_id, auto, timed_out=True)
        self.open = False
        return auto, effect
