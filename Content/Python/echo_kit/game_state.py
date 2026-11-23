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
    scrip_purchases  shop purchases (item id -> times bought); the
                   scrip BALANCE is derived, not stored — earned
                   (hub_economy PAYOUTS over quests_done) minus
                   spent (hub_economy.spent_scrip over
                   scrip_purchases), never below zero
                   (save_convert.derive_scrip, code sprint 43)

Persistence: in-memory always; `save()` / `load()` write JSON to a path
the caller supplies. In the editor the directors pass
`unreal.Paths.project_saved_dir() + "ECHO_game_state.json"`. Offline the
file is simply never written — nothing crashes.
"""
import hashlib
import json
import os
import time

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


# ---------------------------------------------------------------------------
# Save system deepening (Nov 21, 2026, sprint 9 of 10): chapter select,
# New Game+ carry-over, autosave checkpoints, and a checksum guard.
# These are the rules the menus mirror (menus.chapter_unlocked /
# chapter_select_entries / ngplus_display read the same state); this
# module is the arbiter, and echo_validate._save_deep checks the two
# agree instead of trusting either one alone.
# ---------------------------------------------------------------------------

def chapter_unlocked(chapter, gs):
    """A chapter is unlocked for chapter select when the player has
    reached it: its index in CHAPTERS is <= the current chapter's
    index, or it was reached in an earlier New Game+ cycle
    (gs.ngplus_chapters). The prologue is always unlocked. Rivers
    interludes, anchors and historic quests are not campaign chapters
    and are never unlocked here — they unlock in their own directors."""
    if chapter == "P":
        return True
    if chapter in getattr(gs, "ngplus_chapters", set()):
        return True
    if chapter not in CHAPTERS or gs.chapter not in CHAPTERS:
        return False
    return CHAPTERS.index(chapter) <= CHAPTERS.index(gs.chapter)


def chapter_select_load(gs, chapter):
    """Load a chapter from chapter select: set the chapter and the
    timeline state it should start in (chapter_entry_state, so a
    Trials detour still arrives in its detour state). Returns the
    map. Raises ValueError on an unknown or locked chapter — the menu
    never silently loads a chapter the save has not reached."""
    if chapter not in CHAPTERS:
        raise ValueError("unknown chapter %s" % chapter)
    if not chapter_unlocked(chapter, gs):
        raise ValueError("chapter %s is locked — finish the story to there first" % chapter)
    gs.set_chapter(chapter)
    gs.timeline_sid = chapter_entry_state(chapter, gs)
    return CHAPTER_MAP[chapter][0]


# New Game+ carry-over: the flags a NG+ run keeps. Everything the
# player FOUND (collectibles) and everything the world remembers the
# player DOING (historic saves, Rivers' orders and rulings, the
# Squad knowing Josh, the caravan / convoy choices, the 1978 choice,
# the three lens flags). Everything else resets. This is the same
# list epilogue.kept_flags() uses (prefix match + exact list) —
# epilogue.new_game_plus() delegates to start_new_game_plus() below,
# so the two can never drift.
NGPLUS_CARRY_PREFIXES = ("echo_", "journal_", "ledger_", "note_",
                         "fieldnote_", "talked_", "rivers_", "saved_")
NGPLUS_CARRY_FLAGS_EXACT = frozenset(
    ("squad_knows_josh", "squad_blind",
     "caravan_took_supplies", "caravan_let_pass",
     "convoy_ambush", "convoy_sabotage",
     "told_squad_flash", "soldier_named", "ava_echo_kept",
     # Sprint 6 of the second 10 (Josh deepening 3): the three new
     # lens flags — the guide's medicine promise, the marcher's plan,
     # Dylan's answered doubt — are things the world remembers the
     # player doing, so NG+ keeps them too.
     "guide_promised_medicine", "told_marcher_plan",
     "dylan_doubt_answered",
     # Sprint 5 of the third 10 (Josh deepening 4): the three new
     # lens flags — swearing on Ava, returning the tip-jar cash,
     # telling mom "school" — are things the world remembers the
     # player doing, so NG+ keeps them too.
     "swore_on_ava", "returned_tip_cash",
     "told_mom_school",
     # Sprint 5 of the fourth 10 (Josh deepening 5): the three new
     # lens flags — staying silent about Rivers, leaving the shelter
     # list, trusting the plan blind.
     "stayed_silent_rivers", "left_shelter_list",
     "trusted_plan_blind",
     # Sprint 3 of the seventh 10 (Josh deepening 6): the three new
     # lens flags — letting the Squad keep the undertaker's ledger,
     # taking the ice and leaving the keeper short, telling the
     # keeper's daughter the lamp was never lit.
     "let_squad_keep_ledger", "took_ice_short_keeper",
     "told_daughter_lamp_dark"))


def ngplus_carry_flags(gs):
    """The flags a New Game+ run carries over from this save."""
    return {f for f in gs.flags
            if f.startswith(NGPLUS_CARRY_PREFIXES) or f in NGPLUS_CARRY_FLAGS_EXACT}


def start_new_game_plus(gs):
    """Start a New Game+ run from a finished save. Returns a fresh
    GameState at the prologue, S0, with the carried flags, the
    chapters this save reached still unlocked in chapter select, and
    the cycle count +1. The old save is not modified."""
    ngs = GameState("P", "S0")
    ngs.ngplus = True
    ngs.ngplus_cycles = gs.ngplus_cycles + 1
    reached = {ch for ch in CHAPTERS
               if CHAPTERS.index(ch) <= CHAPTERS.index(gs.chapter)}
    ngs.ngplus_chapters = set(gs.ngplus_chapters) | reached
    ngs.flags = ngplus_carry_flags(gs)
    ngs.flags.add("new_game_plus_cycle_%d" % ngs.ngplus_cycles)
    return ngs


# Autosave checkpoints: one per handoff, keyed by the chapter the
# beat completes. The directors autosave when the beat completes;
# autosave_points() lists the checkpoints a save has already passed,
# autosave_due() is the per-beat check. A checkpoint is a beat id, so
# a renamed beat fails validation instead of silently never firing.
# The gap the handoff checkpoints leave: Trials 4-7 are long
# sequences, and the only checkpoint in each was its snap-back beat
# (T4B.7 .. T7B.7), so a player who quit mid-trial resumed at ch. 6c
# (T3B.12). AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY (below) adds one
# checkpoint per trial at its ENTRY beat, so each trial resumes at
# its own front door instead of three chapters back. Neither dict
# changes any beat content or story — only where autosaves fire.
AUTOSAVE_CHECKPOINTS = {
    "5": ("S04", "intro complete — portal crossed"),
    "6": ("B12", "Trial 1 aftermath"),
    "6b": ("T2B.12", "Trial 2 snap-back"),
    "6c": ("T3B.12", "Trial 3 snap-back"),
    "T4": ("T4B.7", "Trial 4 snap-back"),
    "T5": ("T5B.7", "Trial 5 snap-back"),
    "T6": ("T6B.7", "Trial 6 snap-back"),
    "T7": ("T7B.7", "Trial 7 snap-back"),
    "17": ("J17.4", "portal jump to Miami"),
    "19": ("J19.4", "final ripple"),
}


# Autosave checkpoints for the Trials 4-7 ENTRY beats: one per trial,
# on its arrival beat (T4B.1 .. T7B.1 — "Arrival", the hold that hides
# the suits). A separate dict because the entry beat and the snap-back
# beat complete in the SAME chapter (T4 .. T7), and
# AUTOSAVE_CHECKPOINTS holds one beat per chapter key. Same shape,
# same contract: autosave_due() checks this dict too, and
# autosave_points() lists the entry checkpoints after the handoff
# ones. The C++ game mode mirrors the union of all three checkpoint
# dicts (see Docs/cpp-director-hooks.md).
AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY = {
    "T4": ("T4B.1", "Trial 4 arrival"),
    "T5": ("T5B.1", "Trial 5 arrival"),
    "T6": ("T6B.1", "Trial 6 arrival"),
    "T7": ("T7B.1", "Trial 7 arrival"),
}


# Autosave checkpoints for the Rivers interludes: one per interlude,
# on its return beat. They are a separate dict because interlude
# chapters ("RV1".."RV7") are not campaign chapters and must never
# appear in CHAPTER_MAP or chapter select. autosave_due() checks both
# dicts; autosave_points() lists the campaign checkpoints first, then
# the interludes, in interlude order.
AUTOSAVE_CHECKPOINTS_RIVERS = {
    "RV1": ("RV1B.7", "interlude complete — back to chapter 8"),
    "RV2": ("RV2B.7", "interlude complete — back to chapter 12"),
    "RV3": ("RV3B.7", "interlude complete — back to chapter 15"),
    "RV4": ("RV4B.7", "interlude complete — back to chapter 19"),
    "RV5": ("RV5B.8", "interlude complete — back to chapter 16"),
    "RV6": ("RV6B.8", "interlude complete — back to chapter 17"),
    "RV7": ("RV7B.8", "interlude complete — back to chapter 18"),
}


def autosave_points(gs):
    """[(chapter, beat, label)] for the autosave checkpoints this save
    has already passed, in campaign order, then trial-entry order,
    then interlude order."""
    points = [(ch, beat, label)
              for ch, (beat, label) in AUTOSAVE_CHECKPOINTS.items()
              if beat in gs.completed_beats]
    points += [(ch, beat, label)
               for ch, (beat, label) in AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY.items()
               if beat in gs.completed_beats]
    points += [(ch, beat, label)
               for ch, (beat, label) in AUTOSAVE_CHECKPOINTS_RIVERS.items()
               if beat in gs.completed_beats]
    return points


def autosave_due(gs, beat_id):
    """Is `beat_id` an autosave checkpoint (whether or not this save
    has reached it yet)? The directors call this on beat completion."""
    return beat_id in ({beat for beat, _label in AUTOSAVE_CHECKPOINTS.values()} |
                       {beat for beat, _label in AUTOSAVE_CHECKPOINTS_TRIAL_ENTRY.values()} |
                       {beat for beat, _label in AUTOSAVE_CHECKPOINTS_RIVERS.values()})


# ---------------------------------------------------------------------------
# Save system deepening 2 (Nov 21, 2026, sprint 9 of the second 10):
# named save slots, backup rotation, playtime tracking. The menus
# mirror these (menus.save_to_slot / load_from_slot delegate here);
# this module is the arbiter, and echo_validate._save_deep2 checks the
# two agree instead of trusting either one alone.
# ---------------------------------------------------------------------------

# Named save slots: 3 manual slots + autosave, each a campaign save
# file in the Saved dir. The slot filenames are the contract — the
# menus show the same four slots, and a slot file is a plain save
# (same format, same checksum), so any slot loads like the main save.
SAVE_SLOTS = ("slot_1", "slot_2", "slot_3", "autosave", "quick")
SLOT_FILENAMES = {"slot_1": "ECHO_save_slot1.json",
                  "slot_2": "ECHO_save_slot2.json",
                  "slot_3": "ECHO_save_slot3.json",
                  "autosave": "ECHO_save_autosave.json",
                  "quick": "ECHO_save_quick.json"}


def slot_path(slot, directory):
    """The file for a slot. Raises ValueError on an unknown slot —
    the menu never silently writes a save to a made-up slot."""
    if slot not in SAVE_SLOTS:
        raise ValueError("unknown save slot %s" % slot)
    if not directory:
        return None
    return os.path.join(directory, SLOT_FILENAMES[slot])


def save_to_slot(gs, slot, directory):
    """Write the campaign save into a slot. Returns the path or None."""
    path = slot_path(slot, directory)
    if path is None:
        return None
    return path if gs.save(path) else None


def load_from_slot(slot, directory):
    """Load a campaign save from a slot. Missing / corrupt -> a fresh game."""
    path = slot_path(slot, directory)
    if path is None:
        return GameState()
    return GameState.load(path)


def delete_slot(slot, directory, loaded_slot=None):
    """Delete a save slot: the slot file and its backup chain
    (.bak / .bak1 / .bak2, game_state.rotate_backups).

    Returns (ok, message): (True, ...) when the slot is gone
    afterwards — a slot that never existed counts as gone, so
    deleting an empty slot succeeds. (False, ...) when the slot
    is the one currently loaded (loaded_slot) — deleting the save
    the session is playing on would strand the game with no file
    to autosave back to — or when there is no save directory.
    Raises ValueError on an unknown slot, like slot_path.
    The C++ mirror is AEchoGameMode::DeleteSaveSlot, which
    deletes the USaveGame slot too; this deletes only the JSON
    side (the Python directors own no .sav file)."""
    path = slot_path(slot, directory)
    if path is None:
        return (False, "no save directory")
    if loaded_slot is not None and slot == loaded_slot:
        return (False, "slot '%s' is currently loaded" % slot)
    removed = []
    for candidate in (path, path + ".bak", path + ".bak1", path + ".bak2"):
        if os.path.exists(candidate):
            try:
                os.remove(candidate)
                removed.append(candidate)
            except OSError:
                return (False, "could not delete '%s'" % candidate)
    return (True, "deleted slot '%s' (%d file(s))" % (slot, len(removed)))


def quick_save(gs, directory):
    """Quick-save to the dedicated quick slot, with its own backup chain.

    Save deepening 3: the quick slot is separate from slot_1/2/3, so
    a quick-save never overwrites a named save the player cares
    about. It is a plain slot — same format, same checksum, same
    .bak/.bak1/.bak2 rotation — so it loads like any other slot.
    """
    return save_to_slot(gs, "quick", directory)


def quick_load(directory):
    """Quick-load from the dedicated quick slot. Missing / corrupt -> a fresh game."""
    return load_from_slot("quick", directory)


def slot_summary_file(slot, directory):
    """What a save slot shows on the menu, read from the slot file:
    chapter, state, progress, playtime, and whether the file is a
    well-formed save. None when the slot is empty; valid False when
    the file exists but fails validation (the menu shows it as
    corrupt, it never loads it)."""
    path = slot_path(slot, directory)
    if path is None or not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh)
    except Exception:
        return {"slot": slot, "valid": False, "chapter": "?", "timeline_sid": "?"}
    errors = validate_save_dict(d)
    if errors:
        return {"slot": slot, "valid": False, "chapter": d.get("chapter", "?"),
                "timeline_sid": d.get("timeline_sid", "?"), "errors": errors}
    return {"slot": slot, "valid": True, "chapter": d.get("chapter", "P"),
            "timeline_sid": d.get("timeline_sid", "S0"),
            "beats_done": len(d.get("completed_beats", [])),
            "quests_done": len(d.get("quests_done", [])),
            "erased": len(d.get("erased_log", [])),
            "headache": round(float(d.get("headache", 0.0)), 1),
            "playtime_seconds": round(float(d.get("playtime_seconds", 0.0) or 0.0), 1),
            "save_version": d.get("save_version", SAVE_VERSION),
            "label": d.get("label") or slot_label_for_dict(d)}


# Backup rotation: how many backup files a save keeps. save() rotates
# .bak -> .bak1 -> .bak2 (dropping the oldest) before writing, so a
# save that was good three writes ago is still there. load() tries
# them in order after the main file and .bak.
BACKUP_KEEP = 3


def rotate_backups(path):
    """Rotate the backups of `path`: .bak1 -> .bak2 (the old .bak2 is
    dropped), .bak -> .bak1, path -> .bak. Missing files are skipped;
    a failed rotation never raises — the save still writes."""
    if not path or not os.path.exists(path):
        return
    try:
        if os.path.exists(path + ".bak1"):
            os.replace(path + ".bak1", path + ".bak2")
        if os.path.exists(path + ".bak"):
            os.replace(path + ".bak", path + ".bak1")
        os.replace(path, path + ".bak")
    except Exception:
        pass


def _save_checksum(payload):
    """Short checksum of a save payload (without its own checksum
    field): the canonical JSON of the payload, SHA-256, first 16 hex
    chars. A tampered or half-written file fails the check."""
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]


def validate_save_dict(d):
    """Validate a parsed save dict without loading it. Returns a list
    of error strings (empty = the save is well-formed). A missing
    checksum means a legacy (pre-v4) save, not a corrupt one; a
    present-but-wrong checksum is an error. A newer save_version is
    an error here — from_dict() still loads it tolerantly, so the
    game never refuses to start, it just says so."""
    errors = []
    if not isinstance(d, dict):
        return ["save is not a JSON object"]
    if "save_version" not in d:
        errors.append("save has no save_version")
    elif not isinstance(d["save_version"], int):
        errors.append("save_version %r is not an integer" % (d["save_version"],))
    elif d["save_version"] > SAVE_VERSION:
        errors.append("save_version %s is newer than this build (%s)"
                      % (d["save_version"], SAVE_VERSION))
    chapter = d.get("chapter", "P")
    if chapter not in CHAPTERS:
        errors.append("unknown chapter %s" % (chapter,))
    sid = d.get("timeline_sid", "S0")
    if sid not in TL.STATES:
        errors.append("unknown timeline state %s" % (sid,))
    try:
        headache = float(d.get("headache", 0.0))
    except (TypeError, ValueError):
        errors.append("headache %r is not a number" % (d.get("headache"),))
    else:
        if not 0.0 <= headache <= 100.0:
            errors.append("headache %s is out of range 0..100" % (headache,))
    if "playtime_seconds" in d:
        try:
            playtime = float(d["playtime_seconds"])
        except (TypeError, ValueError):
            errors.append("playtime_seconds %r is not a number" % (d["playtime_seconds"],))
        else:
            if playtime < 0:
                errors.append("playtime_seconds %s is negative" % (playtime,))
    if not isinstance(d.get("completed_beats", []), list):
        errors.append("completed_beats is not a list")
    if not isinstance(d.get("flags", []), list):
        errors.append("flags is not a list")
    if not isinstance(d.get("quests_done", []), list):
        errors.append("quests_done is not a list")
    # Scrip purchases (code sprint 43): item id -> times bought.
    # A missing field is a legacy (pre-sprint-43) save, not
    # corruption — it loads as zero purchases. A present field
    # must be an object of non-negative integers (the same rule
    # as save_convert.validate_ue_dict's trial_progress /
    # anchor_progress / scrip_purchases check); unknown item ids
    # are tolerated — the shop refuses them as UnknownItem — so
    # only the counts are validated here.
    if "scrip_purchases" in d:
        purchases = d["scrip_purchases"]
        if not isinstance(purchases, dict):
            errors.append("scrip_purchases is not an object")
        else:
            for item_id, count in purchases.items():
                if (isinstance(count, bool) or not isinstance(count, int)
                        or count < 0):
                    errors.append(
                        "scrip_purchases[%r] is %r, expected a "
                        "non-negative integer" % (item_id, count))
                    break
    for entry in (d.get("dialogue_log", []) or []):
        if not isinstance(entry, dict) or "beat" not in entry or "tag" not in entry:
            errors.append("dialogue_log entry %r is missing beat/tag" % (entry,))
            break
    if "checksum" in d:
        expect = _save_checksum({k: v for k, v in d.items() if k != "checksum"})
        if d["checksum"] != expect:
            errors.append("checksum mismatch — file may be corrupt or tampered with")
    return errors


def save_integrity_report(d):
    """Return a structured integrity report for a parsed save dict.

    Save deepening 3: the caller gets the whole report — not just a
    pass/fail — so a menu can say *what* is wrong with a save (an
    unknown chapter, a version the game cannot read, a bad checksum,
    a negative playtime) instead of only that it failed. The report
    is always a dict with the same seven keys::

        {"valid": bool, "version": int|None, "chapter": str|None,
         "state": str|None, "checksum": str|None,
         "playtime": float|None, "missing_fields": [str, ...]}

    ``missing_fields`` is validate_save_dict()'s error list (empty
    when the save is valid); a missing checksum is a legacy save,
    not corruption, and the report says so. validate_save_dict()
    still returns the plain error list — its old callers (the
    validators, from_dict, slot_summary_file) keep working.
    """
    errors = validate_save_dict(d)
    report = {"valid": not errors, "version": None, "chapter": None,
              "state": None, "checksum": None, "playtime": None,
              "missing_fields": list(errors)}
    if isinstance(d, dict):
        report["version"] = d.get("save_version")
        report["chapter"] = d.get("chapter")
        report["state"] = d.get("timeline_sid")
        report["checksum"] = d.get("checksum")
        try:
            report["playtime"] = float(d.get("playtime_seconds"))
        except (TypeError, ValueError):
            report["playtime"] = None
        if "checksum" not in d:
            report["missing_fields"] = report["missing_fields"] + [
                "no checksum (legacy save, still loadable)"]
    return report


# The integrity report of the last load() call (None before any load).
# load() sets it to the report of the file actually loaded — or, when
# nothing loaded, to the report of the first candidate it tried.
LAST_INTEGRITY_REPORT = None


def slot_label_for_dict(d):
    """Human-readable label for a saved dict: 'Chapter 12 — S3 — 6h 12m'.

    Save deepening 3: the save menu shows one line per slot instead
    of a bare slot id, so the player can tell their saves apart
    without loading them. A dict with no playtime reads as 0h 00m
    ("unknown", never corrupt).
    """
    chapter = d.get("chapter", "?")
    state = d.get("timeline_sid", "?")
    try:
        seconds = float(d.get("playtime_seconds", 0.0) or 0.0)
    except (TypeError, ValueError):
        seconds = 0.0
    hours, remainder = divmod(int(seconds), 3600)
    minutes = remainder // 60
    return "Chapter %s — %s — %dh %02dm" % (chapter, state, hours, minutes)


def slot_label_for_state(gs):
    """The same label, derived from a live GameState instead of a dict."""
    return slot_label_for_dict({"chapter": gs.chapter,
                                "timeline_sid": gs.timeline_sid,
                                "playtime_seconds": gs.playtime_seconds})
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
# v4 (Nov 21, 2026): a checksum guard on every save (a tampered or
# half-written file fails validation and load() falls back to the
# .bak, like a corrupt file); the chapter-select and NG+ carry-over
# rules below are code now, not menu-only. A v3 save loads fine —
# a missing checksum means "legacy", never "corrupt".
# v5 (Nov 21, 2026): playtime_seconds in every save, named save slots
# (slot_1/2/3 + autosave) with a slot contract in this module, and
# backup rotation (.bak, .bak1, .bak2) on every save. A v4 save loads
# fine — a missing playtime means "unknown", never corrupt.
# v6 (Nov 22, 2026): every save stores a human-readable slot label
# (chapter + state + playtime), a dedicated quick slot, and load()
# records a structured integrity report. A v5 save loads fine — a
# missing label is derived from chapter / state / playtime.
# v6, scrip_purchases (Nov 23, 2026, code sprint 43): every save
# stores the shop purchases (item id -> times bought) and the scrip
# balance is derived as earned minus spent, never below zero
# (save_convert.derive_scrip) — a Python export and re-import no
# longer refunds spends. The save version does NOT bump: a v6 save
# without the field loads as zero purchases (tolerant load, the
# same contract as the rest of save v6).
SAVE_VERSION = 6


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
        # Scrip shop purchases (item id -> times bought, code sprint
        # 43): written by the C++ shop's BuyItem path through the
        # save (UEchoScripShop / UEchoSaveGame.ScripPurchases) and
        # round-tripped here. A save without the field loads as
        # zero purchases — the tolerant-load contract, same as the
        # rest of save v6. The balance is NOT stored: scrip_balance
        # below derives it (earned minus spent, never below zero).
        self.scrip_purchases = {}
        # Playtime (seconds, all sessions on this save). Tracked by the
        # directors, which call record_playtime() on save; the menus
        # show it in the slot summary. 0.0 means "unknown" on a v4 save.
        self.playtime_seconds = 0.0
        # Session clock (not saved): the monotonic time this session
        # started, or was last recorded. record_session_playtime()
        # accrues the elapsed time into playtime_seconds on save and
        # restarts the clock, so a save written after a play session
        # carries the real playtime. A loaded save starts a fresh
        # session clock (from_dict builds through __init__).
        self._session_started = time.monotonic()
        # True when a checkpoint beat completed since the last shared
        # save: the next save_shared() writes the autosave slot too.
        self._autosave_pending = False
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
        # An autosave checkpoint beat arms the autosave: the next
        # save_shared() writes the autosave slot as well as the
        # shared save, then disarms it. Arm here, not in the
        # directors, so every director gets the checkpoint for free
        # and a renamed checkpoint beat fails validation instead of
        # silently never firing (autosave_due names real beats).
        if autosave_due(self, beat_id):
            self._autosave_pending = True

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
                       "H11", "H12", "H13", "H14", "H15",
                       "H16", "H17", "H18", "H19", "H20",
                       "H21", "H22", "H23", "H24", "H25",
                       "H26", "H27", "H28", "H29", "H30",
                       "H31", "H32", "H33", "H34", "H35",
                       "H36", "H37", "H38", "H39", "H40"):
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
                "H15": "L_Historic_Langley1962",
                "H16": "L_Historic_Prague1609",
                "H17": "L_Historic_Lyme1823",
                "H18": "L_Historic_Downe1859",
                "H19": "L_Historic_Cambridge1687",
                "H20": "L_Historic_Combahee1863",
                "H21": "L_Historic_Frombork1543",
                "H22": "L_Historic_Brno1865",
                "H23": "L_Historic_Paris1885",
                "H24": "L_Historic_Gombe1960",
                "H25": "L_Historic_SilverSpring1962",
                "H26": "L_Historic_Alexandria300",
                "H27": "L_Historic_Croton530",
                "H28": "L_Historic_London1928",
                "H29": "L_Historic_Pittsburgh1955",
                "H30": "L_Historic_London1953",
                "H31": "L_Historic_Boston1876",
                "H32": "L_Historic_MenloPark1879",
                "H33": "L_Historic_KittyHawk1903",
                "H34": "L_Historic_HarbourGrace1932",
                "H35": "L_Historic_Moon1969",
                "H36": "L_Historic_NewYork1888",
                "H37": "L_Historic_London1837",
                "H38": "L_Historic_Philadelphia1952",
                "H39": "L_Historic_Paris1829",
                "H40": "L_Historic_Canaveral1983"}[aid]

    def handoff_anchor_to_present(self, aid):
        """An anchor's / historic quest's return shift: back to ch. 13b
        on L_Josh_FAR. No timeline move — the anchor changed nothing
        (a historic save is a micro-ripple flag, applied by the quest
        itself). Returns the map."""
        if aid not in ("A2", "A3", "A4", "H1", "H2", "H3", "H4", "H5",
                       "H6", "H7", "H8", "H9", "H10",
                       "H11", "H12", "H13", "H14", "H15",
                       "H16", "H17", "H18", "H19", "H20",
                       "H21", "H22", "H23", "H24", "H25",
                       "H26", "H27", "H28", "H29", "H30",
                       "H31", "H32", "H33", "H34", "H35",
                       "H36", "H37", "H38", "H39", "H40"):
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

    @property
    def scrip_balance(self):
        """Current FAR scrip balance: earned (hub_economy PAYOUTS
        over quests_done) minus spent (hub_economy.spent_scrip
        over scrip_purchases), never below zero
        (save_convert.derive_scrip, code sprint 43). The Python
        directors have no shop, so nothing here spends — the
        balance is derived, not stored, and a re-import keeps it
        instead of refunding spends. Lazy import: save_convert
        imports this module, so a top-level import would be
        circular."""
        from . import save_convert as _SC
        return _SC.derive_scrip(self.quests_done, self.scrip_purchases)

    def can_enter_s3a(self):
        return self.far_trust >= Q.FAR_TRUST_FOR_S3A

    # -- headache (Timeline Sight + time travel share one meter) ------------
    def add_headache(self, amount):
        self.headache = max(0.0, min(100.0, self.headache + amount))
        return self.headache

    # -- playtime ------------------------------------------------------------
    def record_playtime(self, seconds):
        """Add `seconds` of playtime to the save (a session's length,
        reported by the director on save). Negative or non-numeric
        input is ignored; the total never goes backwards."""
        try:
            seconds = float(seconds)
        except (TypeError, ValueError):
            return self.playtime_seconds
        if seconds > 0:
            self.playtime_seconds += seconds
        return self.playtime_seconds

    def record_session_playtime(self):
        """Accrue this session's elapsed time into playtime_seconds
        (via record_playtime, so the same rules apply: negative
        input ignored, total never goes backwards) and restart the
        session clock. The directors' save path — save_shared() —
        calls this on every save, so a saved slot's label reflects
        real playtime. Returns the new total. A second call at once
        accrues ~0: the clock restarts on every call, so no session
        minute is ever counted twice."""
        elapsed = time.monotonic() - self._session_started
        total = self.record_playtime(elapsed)
        self._session_started = time.monotonic()
        return total

    # -- serialisation ---------------------------------------------------------
    def to_dict(self):
        payload = {"save_version": SAVE_VERSION,
                   "chapter": self.chapter, "timeline_sid": self.timeline_sid,
                   "completed_beats": sorted(self.completed_beats),
                   "choices": dict(self.choices),
                   "quests_done": sorted(self.quests_done),
                   "erased_log": [list(e) for e in self.erased_log],
                   "flags": sorted(self.flags), "headache": self.headache,
                   "playtime_seconds": round(self.playtime_seconds, 1),
                   "dialogue_log": [dict(e) for e in self.dialogue_log],
                   "scrip_purchases": dict(self.scrip_purchases),
                   "ngplus": self.ngplus, "ngplus_cycles": self.ngplus_cycles,
                   "ngplus_chapters": sorted(self.ngplus_chapters)}
        # Save deepening 3: the human-readable slot label travels with
        # the save, so a slot summary can show it without re-deriving
        # it from the raw fields. A v5 save has no label; the summary
        # derives one from chapter / state / playtime instead.
        payload["label"] = slot_label_for_dict(payload)
        payload["checksum"] = _save_checksum(payload)
        return payload

    @classmethod
    def from_dict(cls, d):
        """Tolerant load: unknown fields are ignored (a newer save can
        be read by an older build), missing fields get defaults, an
        unknown chapter / state falls back to the prologue instead of
        crashing, and the headache meter is clamped to 0..100. The
        one hard failure is a present-but-wrong checksum: the file
        was tampered with or half-written, so load() falls back to
        the .bak instead of trusting it. A missing checksum is a
        legacy (pre-v4) save and loads fine."""
        if not isinstance(d, dict):
            return cls()
        if "checksum" in d:
            expect = _save_checksum({k: v for k, v in d.items() if k != "checksum"})
            if d["checksum"] != expect:
                raise ValueError("save checksum mismatch — file may be corrupt")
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
        try:
            gs.playtime_seconds = max(0.0, float(d.get("playtime_seconds", 0.0) or 0.0))
        except (TypeError, ValueError):
            gs.playtime_seconds = 0.0
        gs.dialogue_log = [dict(e) for e in (d.get("dialogue_log", []) or [])]
        # Scrip purchases (code sprint 43): a missing field is a
        # legacy save and loads as zero purchases. A present field
        # is read tolerantly, like the C++ loader's GetIntMap:
        # integer / float counts are kept (coerced to int, clamped
        # at 0), non-numeric counts are dropped; unknown item ids
        # are kept — the shop refuses them as UnknownItem — so a
        # round-trip never loses a record this build does not
        # recognise.
        purchases = d.get("scrip_purchases", {}) or {}
        if isinstance(purchases, dict):
            kept = {}
            for item_id, count in purchases.items():
                if (isinstance(count, bool)
                        or not isinstance(count, (int, float))):
                    continue
                try:
                    kept[str(item_id)] = max(0, int(count))
                except (TypeError, ValueError, OverflowError):
                    continue
            gs.scrip_purchases = kept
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
        file. The previous saves are kept as <path>.bak, .bak1, .bak2
        (rotate_backups, above)."""
        if not path:
            return False
        try:
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self.to_dict(), fh, indent=2, sort_keys=True)
            rotate_backups(path)
            os.replace(tmp, path)
            return True
        except Exception:
            return False

    @classmethod
    def load(cls, path):
        """Load a save; if the main file is corrupt or unreadable, fall
        back to the .bak, then .bak1, then .bak2, and if they all fail,
        start fresh (never crash the game on a bad save).

        Save deepening 3: every load records its integrity report as
        LAST_INTEGRITY_REPORT — the report of the file actually
        loaded, or, when nothing loaded, the report of the first
        candidate it tried — so the menu can say what was wrong
        instead of only that the load failed. A candidate whose
        report is invalid is skipped (the backup chain still works),
        never trusted.
        """
        global LAST_INTEGRITY_REPORT
        first_report = None
        for candidate in (path, (path + ".bak") if path else None,
                          (path + ".bak1") if path else None,
                          (path + ".bak2") if path else None):
            try:
                if candidate and os.path.exists(candidate):
                    with open(candidate, encoding="utf-8") as fh:
                        payload = json.load(fh)
                    report = save_integrity_report(payload)
                    if first_report is None:
                        first_report = report
                    if not report["valid"]:
                        continue
                    LAST_INTEGRITY_REPORT = report
                    return cls.from_dict(payload)
            except Exception:
                continue
        LAST_INTEGRITY_REPORT = first_report or {
            "valid": False, "version": None, "chapter": None, "state": None,
            "checksum": None, "playtime": None,
            "missing_fields": ["no readable save in the backup chain"],
        }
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
    """Persist the shared state to the Saved dir (editor only).

    The directors' save path: every director calls this after a beat
    completes, so it is the one place that accrues session playtime
    (record_session_playtime, before the write, so the saved label
    reflects real playtime) and fires a pending autosave (a
    checkpoint beat completed since the last save writes the
    autosave slot too, from the same state). The autosave fires at
    most once per checkpoint: the flag clears when it fires, and a
    failed shared save leaves it armed for the next save."""
    path = saved_path()
    if not path:
        return False
    STATE.record_session_playtime()
    ok = STATE.save(path)
    if ok and STATE._autosave_pending:
        STATE._autosave_pending = False
        save_to_slot(STATE, "autosave", os.path.dirname(path))
    return ok


def load_shared():
    """Load the shared state from the Saved dir if it exists."""
    global STATE
    path = saved_path()
    if path:
        STATE = GameState.load(path)
    return STATE
