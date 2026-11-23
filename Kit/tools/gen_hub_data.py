"""Generate the C++ hub data table from the Python directors.

    python3 Kit/tools/gen_hub_data.py

The Python directors are the source of truth for the hub chapters
(josh_beats.py CHAPTERS / BEATS / TRIGGERS / DIALOGUE / CHECKLIST
for chapters 7-19 + E; rivers_beats.py CHAPTERS / BEATS / TRIGGERS /
DIALOGUE / BEAT_EFFECTS / UNLOCKS / RETURN_TO / RETURN_MAP for
RV1-RV7; dialogue.py CHOICE_EFFECTS for the hub choice beats —
after deepen.py / deepen3.py / deepen4.py register(), which merge
the deepening choice effects; epilogue.py ENDING_LENSES /
HISTORIC_SAVE_FLAGS / ending_for for the ending lenses;
josh_runtime.py _complete for the two hardcoded Josh beat effects
and the four story-beat notes). This script mirrors them into
Source/ECHO/Public/EchoHubData.h and
Source/ECHO/Private/EchoHubData.cpp, so the C++ hub director (code
sprint 30) walks the same 25 chapters and 207 beats the offline
validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any hub director change and re-run cpp_validate.py;
the validator parses the generated entries back and checks every
chapter / beat / choice / beat effect / beat note / ending lens
field-for-field against the Python tables.

Chapter display names: the Josh names ("Two Worlds", "Interlude:
The Squad", "Strangers", "Ruins of Riverside", "Code Red Convoy",
"The Plan", "The Severed Line", "Recruited", "Breach", "The
Tether", "No Place Like Home", "March on Rivers", "Eyes in the
Sky", "The Spider + the glass elevator", "Remember", "Miami,
1989", "Miami High", "Echo") come from the Docs/josh-arc-plan.md
beat map; the Rivers names ("The Founder", "The City", "The
Ambush", "The Letter", "The Crackdown", "The Last Order", "The
Ledger") come from rivers_runtime.py CHAPTER_NAMES. All 25 are
descriptive labels from those files, not Hunter-approved titles,
and are flagged as such in Docs/cpp-hub-director.md.

The Josh chapters have NO open / complete flags in Python
(josh_runtime._activate_chapter / _advance_chapter move
gs.chapter, they never set a flag); the Rivers chapters have
rivers_<id>_open (set on entry) and rivers_<id>_complete (set on
return), written directly by rivers_runtime.py — the C++ hub
director writes those two flags itself, the way the Python does.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import josh_beats as JB
from echo_kit import rivers_beats as RB
from echo_kit import dialogue as DLG
from echo_kit import epilogue as EP
from echo_kit import quest_beats as QB
from echo_kit import historic_beats as HB
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Chapter id -> display name. Josh names are from the
# Docs/josh-arc-plan.md beat map; Rivers names are from
# rivers_runtime.py CHAPTER_NAMES (asserted equal below). All are
# descriptive labels, not Hunter-approved titles — flagged in
# Docs/cpp-hub-director.md.
JOSH_CHAPTER_NAMES = {
    "7": "Two Worlds",
    "8": "Interlude: The Squad",
    "9": "Strangers",
    "9b": "Ruins of Riverside",
    "10": "Code Red Convoy",
    "11": "The Plan",
    "11b": "The Severed Line",
    "12": "Recruited",
    "13": "Breach",
    "13b": "The Tether",
    "13c": "No Place Like Home",
    "14": "March on Rivers",
    "15": "Eyes in the Sky",
    "16": "The Spider + the glass elevator",
    "17": "Remember",
    "18": "Miami, 1989",
    "19": "Miami High",
    "E": "Echo",
}

RIVERS_CHAPTER_NAMES = {
    "RV1": "The Founder",
    "RV2": "The City",
    "RV3": "The Ambush",
    "RV4": "The Letter",
    "RV5": "The Crackdown",
    "RV6": "The Last Order",
    "RV7": "The Ledger",
}

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a hub chapter, beat, choice, beat effect,
# beat note, ending lens, or checklist item — the generator fails
# loudly instead of silently writing a short table.
EXPECTED_JOSH_CHAPTERS = 18
EXPECTED_RIVERS_CHAPTERS = 7
EXPECTED_BEATS = 207
EXPECTED_CHOICE_EFFECTS = 129
EXPECTED_BEAT_EFFECTS = 8
EXPECTED_BEAT_NOTES = 4
EXPECTED_LENSES = 24
EXPECTED_HISTORIC_SAVE_FLAGS = 40
EXPECTED_CHECKLIST_BEATS = 18
EXPECTED_CHECKLIST_ITEMS = 49

# Dialogue beats with NO choice effect (tone-only picks, recorded
# but with no flag). All 16 are Josh beats; every Rivers dialogue
# beat has a choice effect. The generator asserts this exact set.
TONE_ONLY_BEATS = {"J08.5", "J09.1", "J09.3", "J10.3a", "J10.8",
                   "J12.3", "J13.3a", "J14.2a", "J15.3a", "J17.1",
                   "J17.1a", "J18.2a", "J19.2", "J19.3a", "JE.2",
                   "JE.3"}

# Dialogue beats offering three options instead of two (josh_beats
# DIALOGUE). J13.3 is the only three-option beat WITH choice
# effects (three tags, all setting knife_standoff_survived); J09.1
# and J19.2 are tone-only. The generator asserts this exact set.
THREE_OPTION_BEATS = {"J09.1", "J13.3", "J19.2"}

# Josh shift beats (mechanic "shift..."): the live ripples
# (J07.5 S1->S2, J11B.2 S2->S2a, J13C.2 S3->S3a), the portal jump
# (J17.4, S4->S5) and the final ripple (J19.4, UNRESOLVED Q1).
# Every Rivers chapter's last beat is its return shift. The
# generator asserts this exact Josh set.
JOSH_SHIFT_BEATS = {"J07.5", "J11B.2", "J13C.2", "J17.4", "J19.4"}

# The two hardcoded Josh beat effects (josh_runtime.py _complete —
# Josh has no BEAT_EFFECTS table, unlike Rivers). J13B.2 unlocks
# the field rig (flag); J08.9 collapses after the crossing (+25
# headache, the ripple cost). Each carries the _say line _complete
# prints for it, as its Note. The generator asserts the note
# strings and the flag / headache lines appear in
# josh_runtime.py.
SPECIAL_BEAT_EFFECTS = {
    "J13B.2": {"flag": "field_rig", "headache": 0.0,
               "note": "TIME TRAVEL UNLOCKED: the field portal rig. "
                       "Anchors A1-A4, A6-A11 open (D.jump in time_travel)."},
    "J08.9": {"flag": "", "headache": 25.0,
              "note": "The crossing costs you: headache +25. You collapse."},
}

# The four story-beat notes (josh_runtime.py _complete — messages
# with no state change). J08.4 is the Khan flash (shown, never
# played); J08.8 is the Isabella-lives fixed point; J15.4 is Ava's
# scripted death (a fixed point, but _complete does NOT call
# touch_fixed_point for it — no +25, no teleport, just the line);
# J19.4 is the UNRESOLVED final shot (design doc Q1). The
# generator asserts each note's key lines appear in
# josh_runtime.py.
BEAT_NOTES = {
    "J08.4": "FLASH: shown, not played. The Khan scene is a Timeline "
             "Sight vision — there is no kill input, no choice, and it "
             "is never playable.",
    "J08.8": "FIXED POINT: Isabella lives in this timeline now. The "
             "ambush is the point that saves her.",
    "J15.4": "FIXED POINT: Ava's death is in the timeline now. It "
             "cannot be undone in this playthrough.",
    "J19.4": "UNRESOLVED (design doc Q1): Hunter has not decided who "
             "fires the final shot. The beat ends on black.",
}

# Ending-lens rules (epilogue.py ending_for, in ENDING_LENSES
# order). Each lens: (flag, alt flag, min FAR trust, max FAR trust,
# min erased quests, min historic saves, always earned). A lens is
# earned when its rule holds; the primary is the first earned lens
# in this order. "quiet_return" is always earned, so every save
# earns at least one. The generator asserts every rule flag is set
# by some merged CHOICE_EFFECTS entry, and the validator re-derives
# the earned set in Python and checks the C++ director evaluates
# the same rules in the same order.
LENS_RULES = {
    "known_face": ("squad_knows_josh", "", 0, -1, 0, 0, False),
    "witness": ("told_squad_flash", "", 0, -1, 0, 0, False),
    "remembered": ("", "", 0, -1, 0, 3, False),
    "family": ("saved_child_1978", "", 0, -1, 0, 0, False),
    "named": ("soldier_named", "", 0, -1, 0, 0, False),
    "trusted": ("", "", 6, -1, 0, 0, False),
    "ally": ("", "", 3, 5, 0, 0, False),
    "erased": ("", "", 0, -1, 5, 0, False),
    "caravan": ("caravan_took_supplies", "caravan_let_pass",
                0, -1, 0, 0, False),
    "convoy": ("convoy_ambush", "convoy_sabotage",
               0, -1, 0, 0, False),
    "echo": ("ava_echo_kept", "", 0, -1, 0, 0, False),
    "price": ("guide_promised_medicine", "", 0, -1, 0, 0, False),
    "plan": ("told_marcher_plan", "", 0, -1, 0, 0, False),
    "doubt": ("dylan_doubt_answered", "", 0, -1, 0, 0, False),
    "sworn": ("swore_on_ava", "", 0, -1, 0, 0, False),
    "returned": ("returned_tip_cash", "", 0, -1, 0, 0, False),
    "kept": ("told_mom_school", "", 0, -1, 0, 0, False),
    "silence": ("stayed_silent_rivers", "", 0, -1, 0, 0, False),
    "list": ("left_shelter_list", "", 0, -1, 0, 0, False),
    "blind": ("trusted_plan_blind", "", 0, -1, 0, 0, False),
    "uncounted": ("let_squad_keep_ledger", "", 0, -1, 0, 0, False),
    "cold": ("took_ice_short_keeper", "", 0, -1, 0, 0, False),
    "dark_lamp": ("told_daughter_lamp_dark", "", 0, -1, 0, 0, False),
    "quiet_return": ("", "", 0, -1, 0, 0, True),
}


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the hub
    tables are em dashes (U+2014) and curly quotes / apostrophes,
    which become \\u escapes — valid in a TEXT() literal on every
    platform UE 5.8 targets (wide on Windows, UTF-8 elsewhere)."""
    out = []
    for ch in text:
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ord(ch) > 127:
            out.append("\\u%04x" % ord(ch))
        else:
            out.append(ch)
    return "".join(out)


def cpp_num(value):
    """A Python number as a C++ literal (repr keeps 120.0 a float
    and -2000 an int — both convert cleanly into FVector)."""
    return repr(float(value))


def _parse_runtime_order(source, name):
    """CHAPTER_ORDER = [...] parsed out of a runtime's source
    (the runtimes import unreal, so they are never imported here
    — the source text is the authority, the same way the
    validator reads it)."""
    m = re.search(name + r"\s*=\s*\[([^\]]*)\]", source, re.S)
    assert m, "could not find %s in the runtime source" % name
    return re.findall(r'"([^"]+)"', m.group(1))


def _parse_runtime_names(source):
    """CHAPTER_NAMES = {...} parsed out of rivers_runtime.py."""
    m = re.search(r"CHAPTER_NAMES\s*=\s*\{([^}]*)\}", source, re.S)
    assert m, "could not find CHAPTER_NAMES in rivers_runtime.py"
    return dict(re.findall(r'"([^"]+)":\s*"([^"]+)"', m.group(1)))


def is_hub_beat(beat_id):
    return (re.match(r"^J\d", beat_id) is not None
            or beat_id.startswith("JE.")
            or re.match(r"^RV\dB\.", beat_id) is not None)


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen3 / deepen4 merge the deepening hub
    # choice effects into dialogue.CHOICE_EFFECTS. Call the
    # register()s FIRST, then read the tables.
    _D1.register()
    _D3.register()
    _D4.register()

    _josh_rt = open(os.path.join(KIT, "echo_kit", "josh_runtime.py"),
                    encoding="utf-8").read()
    _rivers_rt = open(os.path.join(KIT, "echo_kit", "rivers_runtime.py"),
                      encoding="utf-8").read()
    _plan = open(os.path.join(REPO, "Docs", "josh-arc-plan.md"),
                 encoding="utf-8").read()
    _josh_order = _parse_runtime_order(_josh_rt, "CHAPTER_ORDER")
    _rivers_order = _parse_runtime_order(_rivers_rt, "CHAPTER_ORDER")
    assert _josh_order == list(JB.CHAPTERS), \
        "josh_runtime CHAPTER_ORDER drifted from josh_beats CHAPTERS: %r" % _josh_order
    assert _rivers_order == list(RB.CHAPTERS), \
        "rivers_runtime CHAPTER_ORDER drifted from rivers_beats CHAPTERS: %r" % _rivers_order
    assert _parse_runtime_names(_rivers_rt) == RIVERS_CHAPTER_NAMES, \
        "rivers_runtime CHAPTER_NAMES drifted from the generator copy"
    for _name in JOSH_CHAPTER_NAMES.values():
        assert _name in _plan, \
            "Josh chapter name %r is not in Docs/josh-arc-plan.md" % _name
    for _fmt in ('"rivers_%s_open"', '"rivers_%s_complete"'):
        assert _fmt in _rivers_rt, \
            "Rivers flag format %s is not in rivers_runtime.py" % _fmt
    # The hardcoded Josh specials live in josh_runtime._complete,
    # not in a BEAT_EFFECTS table — assert the lines are there.
    assert 'gs.flags.add("field_rig")' in _josh_rt, \
        "josh_runtime._complete no longer sets field_rig on J13B.2"
    assert "gs.add_headache(TR.RIPPLE_HEADACHE)" in _josh_rt, \
        "josh_runtime._complete no longer adds the ripple headache on J08.9"
    assert not hasattr(JB, "BEAT_EFFECTS") or not JB.BEAT_EFFECTS, \
        "josh_beats.py gained a BEAT_EFFECTS table — the generator's hardcoded specials are stale"
    for _bid, _spec in SPECIAL_BEAT_EFFECTS.items():
        assert _spec["note"] in _josh_rt, \
            "special beat effect %s note is not in josh_runtime.py: %r" % (_bid, _spec["note"])
    for _bid, _note in BEAT_NOTES.items():
        # J08.4's and J08.8's lines are split across string
        # literals in the source, so their pieces are checked
        # separately.
        if _bid == "J08.4":
            assert "FLASH: shown, not played" in _josh_rt \
                and "vision — there is no kill input, no choice, and it is never " in _josh_rt \
                and '"playable."' in _josh_rt, \
                "beat note J08.4 is not in josh_runtime.py"
        elif _bid == "J08.8":
            assert "FIXED POINT: Isabella lives in this timeline now. The ambush " in _josh_rt \
                and '"is the point that saves her."' in _josh_rt, \
                "beat note J08.8 is not in josh_runtime.py"
        else:
            assert _note in _josh_rt, \
                "beat note %s is not in josh_runtime.py: %r" % (_bid, _note)
    assert RB.RETURN_TO == dict(RB.UNLOCKS), \
        "rivers_beats.RETURN_TO drifted from UNLOCKS: %r" % RB.RETURN_TO

    chapters = {}  # chapter id -> spec dict, Josh order then Rivers order
    for chapter in _josh_order:
        _map, _entry, _who = JB.CHAPTERS[chapter]
        _beats_src = JB.chapter_beats(chapter)
        beats = []
        for b in _beats_src:
            _bid = b["id"]
            assert b["trigger"] in JB.TRIGGERS, \
                "Josh chapter %s beat %s names unknown trigger %s" % (chapter, _bid, b["trigger"])
            _cp = b.get("checkpoint", (0.0, 0.0, 0.0, 0))
            assert len(_cp) == 4, \
                "Josh beat %s checkpoint is not (x, y, z, yaw)" % _bid
            _reads = list(b.get("reads_flags", ()))
            _checklist = JB.CHECKLIST.get(_bid, [])
            for _tid, _label in _checklist:
                assert _tid in JB.TRIGGERS, \
                    "Josh beat %s checklist trigger %s does not exist" % (_bid, _tid)
            beats.append({"id": _bid,
                          "name": b["name"],
                          "objective": b["objective"],
                          "trigger": b["trigger"],
                          "mechanic": b["mechanic"],
                          "on_start": b.get("on_start", ""),
                          "on_done": b.get("on_done", ""),
                          "checkpoint": _cp,
                          "reads_flags": _reads,
                          "checklist": _checklist})
        _idx = _josh_order.index(chapter)
        _next = _josh_order[_idx + 1] if _idx + 1 < len(_josh_order) else ""
        _next_map = JB.CHAPTERS[_next][0] if _next else ""
        chapters[chapter] = {
            "name": JOSH_CHAPTER_NAMES[chapter],
            "map": _map, "entry": _entry, "who": _who,
            "is_rivers": False, "unlock": "",
            "open_flag": "", "complete_flag": "",
            "return_chapter": _next, "return_map": _next_map,
            "beats": beats,
        }
    for chapter in _rivers_order:
        _map, _entry, _who = RB.CHAPTERS[chapter]
        _beats_src = RB.beats_for(chapter)
        beats = []
        for b in _beats_src:
            _bid = b["id"]
            assert b["trigger"] in RB.TRIGGERS, \
                "Rivers chapter %s beat %s names unknown trigger %s" % (chapter, _bid, b["trigger"])
            _cp = b.get("checkpoint", (0.0, 0.0, 0.0, 0))
            assert len(_cp) == 4, \
                "Rivers beat %s checkpoint is not (x, y, z, yaw)" % _bid
            _reads = list(b.get("reads_flags", ()))
            assert not RB.CHECKLIST.get(_bid), \
                "Rivers beat %s has a checklist — the generator carries none" % _bid
            beats.append({"id": _bid,
                          "name": b["name"],
                          "objective": b["objective"],
                          "trigger": b["trigger"],
                          "mechanic": b["mechanic"],
                          "on_start": b.get("on_start", ""),
                          "on_done": b.get("on_done", ""),
                          "checkpoint": _cp,
                          "reads_flags": _reads,
                          "checklist": []})
        assert beats[-1]["mechanic"] == "shift", \
            "Rivers chapter %s last beat must be the return shift (got %s)" % (chapter, beats[-1]["mechanic"])
        _unlock = RB.UNLOCKS[chapter]
        chapters[chapter] = {
            "name": RIVERS_CHAPTER_NAMES[chapter],
            "map": _map, "entry": _entry, "who": _who,
            "is_rivers": True, "unlock": _unlock,
            "open_flag": "rivers_%s_open" % chapter.lower(),
            "complete_flag": "rivers_%s_complete" % chapter.lower(),
            "return_chapter": RB.RETURN_TO[chapter],
            "return_map": RB.RETURN_MAP[chapter],
            "beats": beats,
        }

    total_beats = sum(len(spec["beats"]) for spec in chapters.values())
    all_beat_ids = [b["id"] for spec in chapters.values() for b in spec["beats"]]
    assert len(set(all_beat_ids)) == len(all_beat_ids), "hub beats have duplicate ids"
    _josh_shift = {b["id"] for spec in chapters.values() for b in spec["beats"]
                   if b["mechanic"].startswith("shift") and not spec["is_rivers"]}
    assert _josh_shift == JOSH_SHIFT_BEATS, \
        "Josh shift beats drifted: %s" % sorted(_josh_shift)

    # Choice effects: the hub entries of the MERGED
    # dialogue.CHOICE_EFFECTS (dialogue.py + deepen/deepen3/
    # deepen4.register()). Every choice beat must be a
    # dialogue-mechanic hub beat, and every entry's beat must
    # exist in the hub tables. Every hub choice effect sets
    # exactly one flag (no no-flag entries, unlike the anchor
    # chapters' A2B.5 stay_silent).
    choice_effects = []
    for (bid, tag), fx in sorted(DLG.CHOICE_EFFECTS.items()):
        if not is_hub_beat(bid):
            continue
        assert bid in all_beat_ids, \
            "hub choice effect names unknown beat %s" % bid
        assert fx.get("flag"), \
            "hub choice effect (%s, %s) sets no flag" % (bid, tag)
        choice_effects.append({"beat": bid, "tag": tag,
                               "flag": fx.get("flag", ""),
                               "followup": fx.get("followup", "")})
    _dialogue_beats = sorted(b["id"] for spec in chapters.values()
                             for b in spec["beats"] if b["mechanic"].startswith("dialogue"))
    _choice_beats = sorted({e["beat"] for e in choice_effects})
    assert sorted(set(_dialogue_beats) - set(_choice_beats)) == sorted(TONE_ONLY_BEATS), \
        "dialogue beats without choice entries changed: %s" % sorted(set(_dialogue_beats) - set(_choice_beats))
    for _bid in _choice_beats:
        _n = len([e for e in choice_effects if e["beat"] == _bid])
        if _bid == "J13.3":
            assert _n == 3, \
                "J13.3 must have exactly 3 tags (got %d)" % _n
            _flags = {e["flag"] for e in choice_effects if e["beat"] == _bid}
            assert _flags == {"knife_standoff_survived"}, \
                "J13.3's three tags must all set knife_standoff_survived (got %r)" % _flags
        else:
            assert _n == 2, \
                "hub choice beat %s must have exactly 2 tags (got %d)" % (_bid, _n)
    for _bid in _dialogue_beats:
        _dlg = JB.DIALOGUE.get(_bid) or RB.DIALOGUE.get(_bid)
        assert _dlg is not None, \
            "hub dialogue beat %s has no DIALOGUE entry" % _bid
        if _bid in THREE_OPTION_BEATS:
            assert len(_dlg) == 3, \
                "hub dialogue beat %s must offer exactly 3 options (got %d)" % (_bid, len(_dlg))
        else:
            assert len(_dlg) == 2, \
                "hub dialogue beat %s must offer exactly 2 options (got %d)" % (_bid, len(_dlg))
    assert sorted(THREE_OPTION_BEATS) == sorted(
        k for k, v in list(JB.DIALOGUE.items())
        if len(v) == 3), \
        "the three-option Josh dialogue beats changed"
    # Every reads_flags flag must be a flag some choice sets.
    _all_flags = {fx.get("flag", "") for fx in DLG.CHOICE_EFFECTS.values()} - {""}
    for _spec in chapters.values():
        for _b in _spec["beats"]:
            for _flag in _b["reads_flags"]:
                assert _flag in _all_flags, \
                    "hub beat %s reads flag %s, which no choice sets" % (_b["id"], _flag)

    # Beat effects: the six Rivers recording flags
    # (rivers_beats.BEAT_EFFECTS, flag-only — no micro-ripples, no
    # fixed points; memories are not edits) plus the two hardcoded
    # Josh specials from josh_runtime._complete.
    beat_effects = []
    for bid, fx in sorted(RB.BEAT_EFFECTS.items()):
        assert bid in all_beat_ids, \
            "Rivers beat effect names unknown beat %s" % bid
        assert fx.get("flag") and not fx.get("micro_ripple") \
            and not fx.get("fixed_point"), \
            "Rivers beat effect %s must be flag-only (got %r)" % (bid, fx)
        assert fx["flag"].startswith("rivers_recording_"), \
            "Rivers beat effect %s flag must be a recording flag (got %r)" % (bid, fx["flag"])
        beat_effects.append({"beat": bid, "flag": fx["flag"],
                             "headache": 0.0, "note": ""})
    for bid, fx in sorted(SPECIAL_BEAT_EFFECTS.items()):
        assert bid in all_beat_ids, \
            "special beat effect names unknown beat %s" % bid
        beat_effects.append({"beat": bid, "flag": fx["flag"],
                             "headache": fx["headache"], "note": fx["note"]})
    beat_effects.sort(key=lambda e: e["beat"])
    assert len([e for e in beat_effects if e["beat"] in SPECIAL_BEAT_EFFECTS]) == 2, \
        "expected 2 hardcoded Josh beat effects"
    assert len([e for e in beat_effects if e["beat"] not in SPECIAL_BEAT_EFFECTS]) == 6, \
        "expected 6 Rivers recording beat effects"

    # Beat notes: the four _complete messages (no state change).
    beat_notes = [{"beat": bid, "note": note}
                  for bid, note in sorted(BEAT_NOTES.items())]
    assert all(n["beat"] in all_beat_ids for n in beat_notes), \
        "a beat note names an unknown beat"

    # Ending lenses: epilogue.ENDING_LENSES order, with the
    # ending_for rule for each. Every rule flag must be a flag
    # some merged choice sets (the historic save flags are
    # choice flags too — the historic .5 beats set them).
    lenses = []
    for lens in EP.ENDING_LENSES:
        _lid = lens["id"]
        assert _lid in LENS_RULES, \
            "ending lens %s has no rule in LENS_RULES" % _lid
        _flag, _alt, _min_trust, _max_trust, _min_erased, _min_saved, _always = LENS_RULES[_lid]
        for _f in (_flag, _alt):
            if _f:
                assert _f in _all_flags, \
                    "ending lens %s rule flag %s is set by no choice" % (_lid, _f)
        lenses.append({"id": _lid, "title": lens["title"],
                       "summary": lens["summary"], "flag": _flag,
                       "alt_flag": _alt, "min_trust": _min_trust,
                       "max_trust": _max_trust, "min_erased": _min_erased,
                       "min_saved": _min_saved, "always": _always})
    assert set(LENS_RULES) == {lens["id"] for lens in EP.ENDING_LENSES}, \
        "LENS_RULES does not cover exactly the live ending lenses"
    historic_save_flags = list(EP.HISTORIC_SAVE_FLAGS)
    assert all(f.startswith("saved_") for f in historic_save_flags), \
        "a historic save flag does not start with saved_: %r" % historic_save_flags

    # No quest link: zero overlap between the hub beats and the
    # quest / historic stage beats (the quest director's 302 hub
    # quest beats + the 332 historic beats). The hub director
    # never calls StartQuest and never touches QuestsDone.
    _stage_ids = {b["id"] for b in QB.BEATS} | {b["id"] for b in HB.BEATS}
    assert not (set(all_beat_ids) & _stage_ids), \
        "hub beats overlap the quest / historic stage beats: %s" % sorted(set(all_beat_ids) & _stage_ids)

    checklist_beats = sum(1 for spec in chapters.values() for b in spec["beats"] if b["checklist"])
    checklist_items = sum(len(b["checklist"]) for spec in chapters.values() for b in spec["beats"])

    assert len(_josh_order) == EXPECTED_JOSH_CHAPTERS, \
        "expected %d Josh chapters, found %d — bump EXPECTED_JOSH_CHAPTERS if the Python directors added one" % (EXPECTED_JOSH_CHAPTERS, len(_josh_order))
    assert len(_rivers_order) == EXPECTED_RIVERS_CHAPTERS, \
        "expected %d Rivers chapters, found %d" % (EXPECTED_RIVERS_CHAPTERS, len(_rivers_order))
    assert total_beats == EXPECTED_BEATS, \
        "expected %d hub beats, found %d" % (EXPECTED_BEATS, total_beats)
    assert len(choice_effects) == EXPECTED_CHOICE_EFFECTS, \
        "expected %d hub choice effects, found %d" % (EXPECTED_CHOICE_EFFECTS, len(choice_effects))
    assert len(beat_effects) == EXPECTED_BEAT_EFFECTS, \
        "expected %d hub beat effects, found %d" % (EXPECTED_BEAT_EFFECTS, len(beat_effects))
    assert len(beat_notes) == EXPECTED_BEAT_NOTES, \
        "expected %d hub beat notes, found %d" % (EXPECTED_BEAT_NOTES, len(beat_notes))
    assert len(lenses) == EXPECTED_LENSES, \
        "expected %d ending lenses, found %d" % (EXPECTED_LENSES, len(lenses))
    assert len(historic_save_flags) == EXPECTED_HISTORIC_SAVE_FLAGS, \
        "expected %d historic save flags, found %d" % (EXPECTED_HISTORIC_SAVE_FLAGS, len(historic_save_flags))
    assert checklist_beats == EXPECTED_CHECKLIST_BEATS, \
        "expected %d checklist beats, found %d" % (EXPECTED_CHECKLIST_BEATS, checklist_beats)
    assert checklist_items == EXPECTED_CHECKLIST_ITEMS, \
        "expected %d checklist items, found %d" % (EXPECTED_CHECKLIST_ITEMS, checklist_items)

    header = """// Hub data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_hub_data.py
// The Python directors are the source of truth
// (josh_beats.py CHAPTERS / BEATS / TRIGGERS / DIALOGUE /
// CHECKLIST for chapters 7-19 + E, rivers_beats.py CHAPTERS /
// BEATS / TRIGGERS / DIALOGUE / BEAT_EFFECTS / UNLOCKS /
// RETURN_TO / RETURN_MAP for RV1-RV7, dialogue.py
// CHOICE_EFFECTS after deepen/deepen3/deepen4.register(),
// epilogue.py ENDING_LENSES / HISTORIC_SAVE_FLAGS / ending_for,
// josh_runtime.py _complete for the two hardcoded Josh beat
// effects and the four story-beat notes — 25 chapters, 207
// beats, 129 choice effects, 8 beat effects, 4 beat notes, 24
// ending lenses). This file mirrors every hub chapter, so the
// C++ hub director (code sprint 30) walks the same chapters
// the offline validators check. Plain member assignment is
// used throughout, not aggregate initialisation, so nothing
// here depends on USTRUCT aggregate rules.
//
// A chapter's beats ARE its stages, in order: the Python
// directors have no separate stage list (josh_beats.next_beat
// / rivers_beats.next_beat return the first beat not in
// completed_beats). The director derives the current beat from
// the save's CompletedBeats, so no new save field is needed to
// remember where a chapter stands — a reload resumes at the
// first uncompleted beat of the chapter.
//
// The Josh chapters (7-19 + E) are the main path: entering one
// sets the save's CurrentChapter (josh_runtime._activate_chapter
// calls gs.set_chapter), and finishing one hands to the next
// Josh chapter in CHAPTER_ORDER — except after 11, 11b, 13b and
// 14, where the live game detours into Trials 4-7 (the trials
// director's returns land on 11b, 12, 13c and 15). The table
// carries the next Josh chapter as ReturnChapter / ReturnMap;
// level code checks the trials director first at those four
// joints. The Rivers chapters (RV1-RV7) are memory interludes:
// they never set the chapter and never move the timeline state
// (rivers_runtime.py says so plainly), they unlock once Josh
// has reached their unlock chapter AND the field rig exists,
// and they return to that unlock chapter on its map. The
// Rivers open / complete flags (rivers_<id>_open /
// rivers_<id>_complete) are written by the hub director
// itself, the way rivers_runtime.py writes them directly —
// unlike the anchor chapters, whose flags the anchor director
// owns.
//
// The entry state in CHAPTERS (S1 for ch. 7, S2 for ch. 8-11b,
// S3 for ch. 12-13b, S3a for ch. 14-15, S4 for ch. 16-17, S5
// for ch. 18-19 + E; S2/S3/S0/S5/S4/S4/S4 for RV1-RV7) is the
// state the chapter is SET in. The director refuses a Josh
// chapter when the live state is BEHIND its entry state (the
// trials director's rule, ECHO-CODE-27: arrive through the
// handoff) and keeps the live state when it is ahead (the
// Trials 2-3 detour arrives at ch. 7 in S1b, ahead of S1).
// A Rivers chapter is gated on its unlock, never on its entry
// state: RV3 is set in S0 and is entered from ch. 15 in S3a.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// One beat of a hub chapter (josh_beats.py / rivers_beats.py
// BEATS entry). A plain struct, not a USTRUCT: the hub
// director exposes the beat's fields as its own properties
// and takes the spec by const reference.
struct FEchoHubBeatSpec
{
\t// Beat id, e.g. "J07.3a" / "RV1B.3" / "JE.2" — the suffixed
\t// beats (J07.1a, J13B.2a, RV-style none) sort after the beat
\t// they deepen, in BEATS order.
\tFName BeatId;

\t// Chapter id, e.g. "7" / "RV1" / "E".
\tFName ChapterId;

\t// Beat name, e.g. "The Neighbour".
\tFString Name;

\t// The objective text, as printed on screen. The HUD
\t// hub-progress panel shows this for the current beat.
\tFString Objective;

\t// Trigger name, e.g. "TRG_J07_Wake" — level code uses it
\t// to find the trigger volume that completes the beat.
\tFName Trigger;

\t// The beat kind the Python directors run for this beat
\t// ("objective", "sight", "checklist", "puzzle",
\t// "dialogue", "stealth", "combat", "hold", "collectible",
\t// "shift", "spider", "elevator", "vehicle", "traversal",
\t// "setpiece", "flash", "walk"). Level code reads it to
\t// decide what completes the beat; the director itself
\t// only checks the beat id. The "shift" beat is a live
\t// ripple (J07.5, J11B.2, J13C.2), the portal jump
\t// (J17.4), the final ripple (J19.4, UNRESOLVED Q1), or a
\t// Rivers return home (RVnB.7 / RVnB.8) — the timeline
\t// move for a Josh shift is the time-travel manager's
\t// job, never this director's, and a Rivers shift moves
\t// nothing at all.
\tFString Mechanic;

\t// The line printed when the beat opens (on_start), and the
\t// line printed when it completes (on_done). The HUD shows
\t// these with the objective; the director never prints
\t// them itself.
\tFString OnStart;
\tFString OnDone;

\t// Where a failed beat restarts the player (the beat's
\t// "checkpoint" tuple: x, y, z, yaw). The fail-state
\t// listener replays the checkpoint beat; level code
\t// teleports the player here. A fail is a retry, never a
\t// death (100% suspicion resets the stealth beats to
\t// their checkpoint).
\tFVector CheckpointLocation;
\tfloat CheckpointYaw = 0.0f;

\t// Flags this beat reads — set by an earlier beat's
\t// dialogue choice (josh_beats.py / rivers_beats.py
\t// "reads_flags", e.g. J11.2a reads sided_dylan_ch9 /
\t// backed_charlie_ch9, RV2B.2 reads rivers_order_given).
\t// The objective text changes with them; the chapter
\t// outcome never does.
\tTArray<FName> ReadsFlags;

\t// Checklist items for a checklist beat
\t// (josh_beats.py CHECKLIST): the trigger ids, in order,
\t// and their labels. Empty for every other beat — no
\t// Rivers beat has a checklist. Level code advances the
\t// checklist as the triggers fire; the director completes
\t// the beat when level code calls AdvanceBeat.
\tTArray<FName> ChecklistTriggers;
\tTArray<FString> ChecklistLabels;
};

// One hub chapter (josh_beats.py / rivers_beats.py CHAPTERS
// + its beat chain). The Josh chapters and the Rivers
// chapters share this spec; IsRivers tells them apart.
struct FEchoHubChapterSpec
{
\t// Chapter id, e.g. "7" / "13b" / "E" / "RV1".
\tFName ChapterId;

\t// Display name, e.g. "Two Worlds" (ch. 7) / "The Founder"
\t// (RV1) — from the Docs/josh-arc-plan.md beat map (Josh)
\t// or rivers_runtime.py CHAPTER_NAMES (Rivers). A
\t// descriptive label from those files, not a
\t// Hunter-approved title; flagged as such in
\t// Docs/cpp-hub-director.md.
\tFString Name;

\t// The chapter's map, e.g. "L_Josh_Riverside".
\tFName Map;

\t// The timeline state the chapter is SET in
\t// (CHAPTERS), e.g. S1 for ch. 7, S2 for ch. 8, S5 for
\t// ch. 18-19 + E. The era, and for a Josh chapter also
\t// the enter gate (the live state must be at or ahead of
\t// it — see the header note). For a Rivers chapter it is
\t// data for the HUD only: the unlock gate, never the
\t// entry state, decides entry.
\tETimelineState EntryState = ETimelineState::Invalid;

\t// Who the player plays as — "Josh" for most Josh
\t// chapters ("Death Squad operative (Unit 14)" for ch. 8
\t// and "Death Squad driver (Unit 14)" for ch. 10,
\t// "Josh (Dr. Joshua)" for ch. E), "Rivers" for all
\t// seven Rivers chapters.
\tFString PlayAs;

\t// True for a Rivers interlude (RV1-RV7), false for a
\t// Josh chapter (7-19 + E). The two families differ in
\t// exactly the ways this spec records: a Rivers chapter
\t// has an unlock chapter and open / complete flags, and
\t// never sets the save's chapter; a Josh chapter has
\t// neither flag and sets the chapter on entry.
\tbool bIsRivers = false;

\t// The Josh chapter that unlocks a Rivers interlude
\t// (rivers_beats.py UNLOCKS: RV1 -> "8", RV2 -> "12",
\t// RV3 -> "15", RV4 -> "19", RV5 -> "16", RV6 -> "17",
\t// RV7 -> "18") — or NAME_None for a Josh chapter. The
\t// interlude returns to this chapter (ReturnChapter).
\tFName UnlockChapter;

\t// The open flag (rivers_runtime.py _activate_chapter),
\t// e.g. "rivers_rv1_open" — written by the hub director
\t// itself on entry. NAME_None for a Josh chapter: Josh
\t// chapters have no open flag in Python.
\tFName OpenFlag;

\t// The completion flag (rivers_runtime.py _advance_chapter),
\t// e.g. "rivers_rv1_complete" — written by the hub director
\t// itself on completion. NAME_None for a Josh chapter: Josh
\t// chapters have no completion flag in Python, and there is
\t// NO quest link — zero overlap between the hub beats and
\t// the quest / historic stage beats — so the quest director
\t// never touches a hub chapter.
\tFName CompleteFlag;

\t// Where the chapter hands back. For a Josh chapter: the
\t// next Josh chapter in CHAPTER_ORDER (ch. 7 -> "8", ...,
\t// ch. 19 -> "E") on its map — or NAME_None for ch. E,
\t// where the campaign is complete. For a Rivers chapter:
\t// the unlock chapter (rivers_beats.py RETURN_TO) on its
\t// map (RETURN_MAP). Level code drives the move (game mode
\t// SetChapter + the loader); the director never loads a
\t// map and never sets the chapter on completion — it only
\t// sets it on ENTRY, for a Josh chapter.
\tFName ReturnChapter;
\tFName ReturnMap;

\t// The beat chain, in order (BEATS). The last beat of a
\t// Rivers chapter is the return shift (RVnB.7 / RVnB.8);
\t// a Josh chapter's last beat is its final beat (J19.4
\t// is the shift home for ch. 19, JE.3 ends ch. E).
\tTArray<FEchoHubBeatSpec> Beats;

\t// The chapter's first beat ("J07.1" / "RV1B.1" / "JE.1"),
\t// or NAME_None when the chapter has no beats (never for
\t// the 25).
\tFName GetArrivalBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats[0].BeatId : NAME_None;
\t}

\t// The chapter's last beat, or NAME_None.
\tFName GetCompletionBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats.Last().BeatId : NAME_None;
\t}

\t// One beat of this chapter, or nullptr when the id is not
\t// in this chapter's chain.
\tconst FEchoHubBeatSpec* FindBeat(FName BeatId) const
\t{
\t\tfor (const FEchoHubBeatSpec& Beat : Beats)
\t\t{
\t\t\tif (Beat.BeatId == BeatId)
\t\t\t{
\t\t\t\treturn &Beat;
\t\t\t}
\t\t}
\t\treturn nullptr;
\t}

\t// The open flag rivers_runtime._activate_chapter sets on
\t// entry: "rivers_rv1_open" for chapter RV1, lower-cased.
\t// A READ helper only for a Rivers chapter (the hub
\t// director writes it); NAME_None for a Josh chapter.
\tFName GetRiversOpenFlag() const
\t{
\t\treturn FName(*FString::Printf(TEXT("rivers_%s_open"),
\t\t\t*ChapterId.ToString().ToLower()));
\t}

\t// The completion flag rivers_runtime._advance_chapter
\t// records: "rivers_rv1_complete" for chapter RV1,
\t// lower-cased. A READ helper only for a Rivers chapter
\t// (the hub director writes it); NAME_None for a Josh
\t// chapter.
\tFName GetRiversCompleteFlag() const
\t{
\t\treturn FName(*FString::Printf(TEXT("rivers_%s_complete"),
\t\t\t*ChapterId.ToString().ToLower()));
\t}
};

// One hub choice effect (dialogue.py CHOICE_EFFECTS entry for
// a hub beat, after deepen/deepen3/deepen4.register()). A
// choice sets a flag the present remembers; it never changes
// the chapter outcome — the Josh arc's fixed points stay
// fixed (J15.4 takes Ava whatever is picked; J19.2 is
// recorded only, design doc Q1, and has NO entries here).
// The sixteen tone-only dialogue beats (J08.5, J09.1, J09.3,
// J10.3a, J10.8, J12.3, J13.3a, J14.2a, J15.3a, J17.1,
// J17.1a, J18.2a, J19.2, J19.3a, JE.2, JE.3) have NO entries:
// any tag for them refuses in RecordHubChoice, and level
// code completes them with AdvanceBeat instead. J13.3 is the
// one three-tag beat — the_truth / the_plan / dylan, all
// setting knife_standoff_survived.
struct FEchoHubChoiceEffect
{
\t// Choice beat id, e.g. "J09.1a".
\tFName BeatId;

\t// Choice tag, e.g. "sided_dylan" / "backed_charlie".
\tFName Tag;

\t// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
\t// e.g. "sided_dylan_ch9" — every hub choice effect sets
\t// exactly one flag (no no-flag entries, unlike the anchor
\t// chapters' A2B.5 stay_silent).
\tFName Flag;

\t// The follow-up line printed after the pick.
\tFString Followup;
};

// One hub beat effect: the flag and / or headache a beat
// applies on completion, and the line the Python director
// prints for it. The six Rivers entries are the recording
// flags (rivers_beats.py BEAT_EFFECTS — flag-only, no
// micro-ripple, no fixed point: memories are not edits).
// The two Josh entries are the hardcoded specials from
// josh_runtime.py _complete (Josh has no BEAT_EFFECTS table):
// J13B.2 sets field_rig (the field portal rig unlock), J08.9
// adds +25 headache (the ripple cost — the crossing).
struct FEchoHubBeatEffect
{
\t// Beat id, e.g. "RV1B.6" / "J13B.2" / "J08.9".
\tFName BeatId;

\t// A shared-state flag to set, e.g. "rivers_recording_1"
\t// (RV1B.6) or "field_rig" (J13B.2) — or NAME_None when
\t// the beat sets no flag (J08.9).
\tFName Flag;

\t// Headache to add on completion (25.0 for J08.9 — the
\t// ripple cost, timeline_runtime.RIPPLE_HEADACHE), or 0.0.
\t// The shift beats' ripple headache is NOT here: the
\t// time-travel manager charges it when it plays the
\t// ripple (and skips it when the live state already is
\t// the target — the GAP-7 rule), so it is never applied
\t// twice.
\tfloat HeadacheCost = 0.0f;

\t// The line the Python director prints for this beat
\t// (josh_runtime._complete), or empty for a Rivers
\t// recording (the director builds "Recording kept: <flag>"
\t// itself). The hub director broadcasts it with the beat
\t// effect; it never prints it itself.
\tFString Note;
};

// One hub story-beat note (josh_runtime.py _complete): a
// message with NO state change. J08.4 is the Khan flash
// (shown, never played — no kill input, no choice); J08.8
// is the Isabella-lives fixed point; J15.4 is Ava's scripted
// death (a fixed point in FIXED_POINTS, but _complete does
// NOT call touch_fixed_point for it — no +25, no teleport,
// just the line); J19.4 is the UNRESOLVED final shot
// (design doc Q1). The hub director broadcasts the note on
// OnHubStoryBeatNoted when the beat completes; level code
// and the widget show it.
struct FEchoHubBeatNote
{
\t// Beat id, e.g. "J08.4".
\tFName BeatId;

\t// The note line, e.g. "FLASH: shown, not played. ...".
\tFString Note;
};

// One ending lens (epilogue.py ENDING_LENSES + ending_for).
// A lens is what the epilogue walk and the ending screen say
// about how the player got there — a lens over the save, not
// a new branch: no lens changes JE.2 / JE.3 (Q1 unresolved).
// The rule fields below ARE ending_for, in table form: a lens
// is earned when its rule holds, and the primary is the first
// earned lens in ENDING_LENSES order. "quiet_return" is always
// earned, so every save earns at least one lens. Whether the
// lenses should need side-quest flags instead is Hunter's
// call — nothing here re-orders or re-gates them.
struct FEchoEndingLensSpec
{
\t// Lens id, e.g. "known_face" / "quiet_return".
\tFName LensId;

\t// Title, e.g. "The Known Face".
\tFString Title;

\t// Summary line, e.g. "The Death Squad saw your face ...".
\tFString Summary;

\t// The flag that earns the lens (epilogue.py ending_for),
\t// e.g. "squad_knows_josh" — or NAME_None when the lens
\t// is earned by a count / trust rule instead (remembered,
\t// trusted, ally, erased) or always (quiet_return).
\tFName Flag;

\t// A second flag that also earns the lens (caravan:
\t// caravan_took_supplies OR caravan_let_pass; convoy:
\t// convoy_ambush OR convoy_sabotage) — or NAME_None.
\tFName AltFlag;

\t// Minimum FAR trust that earns the lens (trusted: 6,
\t// ally: 3), or 0 when trust is not the rule.
\tint32 MinFarTrust = 0;

\t// Maximum FAR trust for the lens (ally: 5 — ending_for
\t// is an if / elif, so trust >= 6 earns "trusted" and
\t// NOT "ally"), or -1 for no maximum.
\tint32 MaxFarTrust = -1;

\t// Minimum erased quests that earns the lens (erased: 5),
\t// or 0 when the Erased log is not the rule. The count is
\t// DISTINCT quest ids (game_state.py dedupes the Erased
\t// log per quest id).
\tint32 MinErased = 0;

\t// Minimum historic figures saved that earns the lens
\t// (remembered: 3 — the count of HISTORIC_SAVE_FLAGS on
\t// the save), or 0 when the saved count is not the rule.
\tint32 MinSavedCount = 0;

\t// True only for "quiet_return": always earned.
\tbool bAlways = false;
};

// Static access to the generated hub table.
struct FEchoHubData
{
\t// All 25 chapters, keyed by chapter id.
\tstatic const TMap<FName, FEchoHubChapterSpec>& GetChapters();

\t// Chapter ids in runtime order: the Josh chapters first
\t// (7..E, josh_runtime.py CHAPTER_ORDER), then the Rivers
\t// chapters (RV1..RV7, rivers_runtime.py CHAPTER_ORDER).
\t// The director's resume walk uses this order, never
\t// alphabetical.
\tstatic const TArray<FName>& GetChapterOrder();

\t// The 18 Josh chapter ids, in josh_runtime.py
\t// CHAPTER_ORDER (7..E).
\tstatic const TArray<FName>& GetJoshChapterOrder();

\t// The 7 Rivers chapter ids, in rivers_runtime.py
\t// CHAPTER_ORDER (RV1..RV7).
\tstatic const TArray<FName>& GetRiversChapterOrder();

\t// One chapter spec, or nullptr when the id is unknown.
\tstatic const FEchoHubChapterSpec* FindChapter(FName ChapterId);

\t// The chapter a beat belongs to, or nullptr when no
\t// chapter's chain holds that beat id.
\tstatic const FEchoHubChapterSpec* FindChapterForBeat(FName BeatId);

\t// All 129 hub choice effects, in (beat, tag) order.
\tstatic const TArray<FEchoHubChoiceEffect>& GetChoiceEffects();

\t// One choice effect, or nullptr when the (beat, tag) pair
\t// has none (an unknown tag, or a tone-only beat like
\t// J19.2, which has no CHOICE_EFFECTS entries at all).
\tstatic const FEchoHubChoiceEffect* FindChoiceEffect(FName BeatId, FName Tag);

\t// The choice tags for a beat, in table order ("the_truth",
\t// "the_plan", "dylan" for J13.3). Empty for a beat with no
\t// choices.
\tstatic TArray<FName> GetChoiceTags(FName BeatId);

\t// All 8 hub beat effects, in beat-id order.
\tstatic const TArray<FEchoHubBeatEffect>& GetBeatEffects();

\t// One beat effect, or nullptr when the beat applies none.
\tstatic const FEchoHubBeatEffect* FindBeatEffect(FName BeatId);

\t// All 4 hub story-beat notes, in beat-id order.
\tstatic const TArray<FEchoHubBeatNote>& GetBeatNotes();

\t// One story-beat note, or nullptr when the beat has none.
\tstatic const FEchoHubBeatNote* FindBeatNote(FName BeatId);

\t// All 24 ending lenses, in epilogue.py ENDING_LENSES
\t// order — the primary is the first earned lens in this
\t// order.
\tstatic const TArray<FEchoEndingLensSpec>& GetEndingLenses();

\t// One ending lens, or nullptr for an unknown lens id.
\tstatic const FEchoEndingLensSpec* FindEndingLens(FName LensId);

\t// The 40 historic-save flags (epilogue.py
\t// HISTORIC_SAVE_FLAGS: saved_cai_lun .. saved_ride),
\t// used to count how many historic figures the save
\t// saved ("remembered" needs 3).
\tstatic const TArray<FName>& GetHistoricSaveFlags();

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoHubChapterSpec> BuildChapters();
\tstatic TArray<FEchoHubChoiceEffect> BuildChoiceEffects();
\tstatic TArray<FEchoHubBeatEffect> BuildBeatEffects();
\tstatic TArray<FEchoHubBeatNote> BuildBeatNotes();
\tstatic TArray<FEchoEndingLensSpec> BuildEndingLenses();
\tstatic TArray<FName> BuildHistoricSaveFlags();
};
"""

    lines = []
    lines.append("// Hub data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_hub_data.py")
    lines.append("// Mirrors the Python directors: %d chapters (%d Josh + %d Rivers), %d beats, %d choice effects, %d beat effects, %d beat notes, %d ending lenses"
                 % (len(chapters), len(_josh_order), len(_rivers_order), total_beats,
                    len(choice_effects), len(beat_effects), len(beat_notes), len(lenses)))
    lines.append("// (josh_beats.py CHAPTERS / BEATS / TRIGGERS /")
    lines.append("// DIALOGUE / CHECKLIST, rivers_beats.py CHAPTERS /")
    lines.append("// BEATS / TRIGGERS / DIALOGUE / BEAT_EFFECTS /")
    lines.append("// UNLOCKS / RETURN_TO / RETURN_MAP, dialogue.py")
    lines.append("// CHOICE_EFFECTS after deepen/deepen3/deepen4.")
    lines.append("// register(), epilogue.py ENDING_LENSES /")
    lines.append("// HISTORIC_SAVE_FLAGS / ending_for, josh_runtime.py")
    lines.append("// _complete for the Josh specials and notes).")
    lines.append("")
    lines.append('#include "EchoHubData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoHubChapterSpec>& FEchoHubData::GetChapters()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoHubChapterSpec> Chapters = BuildChapters();")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoHubData::GetChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in list(_josh_order) + list(_rivers_order):
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoHubData::GetJoshChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in _josh_order:
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoHubData::GetRiversChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in _rivers_order:
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHubChapterSpec* FEchoHubData::FindChapter(FName ChapterId)")
    lines.append("{")
    lines.append("\treturn GetChapters().Find(ChapterId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHubChapterSpec* FEchoHubData::FindChapterForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoHubChapterSpec>& Pair : GetChapters())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.FindBeat(BeatId))")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Pair.Value;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoHubChoiceEffect>& FEchoHubData::GetChoiceEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoHubChoiceEffect> Effects = BuildChoiceEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHubChoiceEffect* FEchoHubData::FindChoiceEffect(FName BeatId, FName Tag)")
    lines.append("{")
    lines.append("\tfor (const FEchoHubChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId && Effect.Tag == Tag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoHubData::GetChoiceTags(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FName> Tags;")
    lines.append("\tfor (const FEchoHubChoiceEffect& Effect : GetChoiceEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tTags.Add(Effect.Tag);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Tags;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoHubBeatEffect>& FEchoHubData::GetBeatEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoHubBeatEffect> Effects = BuildBeatEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHubBeatEffect* FEchoHubData::FindBeatEffect(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoHubBeatEffect& Effect : GetBeatEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoHubBeatNote>& FEchoHubData::GetBeatNotes()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoHubBeatNote> Notes = BuildBeatNotes();")
    lines.append("\treturn Notes;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoHubBeatNote* FEchoHubData::FindBeatNote(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoHubBeatNote& Note : GetBeatNotes())")
    lines.append("\t{")
    lines.append("\t\tif (Note.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Note;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoEndingLensSpec>& FEchoHubData::GetEndingLenses()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoEndingLensSpec> Lenses = BuildEndingLenses();")
    lines.append("\treturn Lenses;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoEndingLensSpec* FEchoHubData::FindEndingLens(FName LensId)")
    lines.append("{")
    lines.append("\tfor (const FEchoEndingLensSpec& Lens : GetEndingLenses())")
    lines.append("\t{")
    lines.append("\t\tif (Lens.LensId == LensId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Lens;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoHubData::GetHistoricSaveFlags()")
    lines.append("{")
    lines.append("\tstatic TArray<FName> Flags = BuildHistoricSaveFlags();")
    lines.append("\treturn Flags;")
    lines.append("}")
    lines.append("")

    def state_enum(state):
        return "ETimelineState::%s" % state

    lines.append("TMap<FName, FEchoHubChapterSpec> FEchoHubData::BuildChapters()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoHubChapterSpec> Chapters;")
    for chapter in list(_josh_order) + list(_rivers_order):
        spec = chapters[chapter]
        lines.append("\t{")
        lines.append("\t\tFEchoHubChapterSpec Chapter;")
        lines.append('\t\tChapter.ChapterId = FName(TEXT("%s"));' % chapter)
        lines.append('\t\tChapter.Name = FString(TEXT("%s"));' % cpp_escape(spec["name"]))
        lines.append('\t\tChapter.Map = FName(TEXT("%s"));' % spec["map"])
        lines.append('\t\tChapter.EntryState = %s;' % state_enum(spec["entry"]))
        lines.append('\t\tChapter.PlayAs = FString(TEXT("%s"));' % cpp_escape(spec["who"]))
        lines.append('\t\tChapter.bIsRivers = %s;' % ("true" if spec["is_rivers"] else "false"))
        if spec["unlock"]:
            lines.append('\t\tChapter.UnlockChapter = FName(TEXT("%s"));' % spec["unlock"])
        else:
            lines.append("\t\tChapter.UnlockChapter = NAME_None;")
        if spec["open_flag"]:
            lines.append('\t\tChapter.OpenFlag = FName(TEXT("%s"));' % spec["open_flag"])
        else:
            lines.append("\t\tChapter.OpenFlag = NAME_None;")
        if spec["complete_flag"]:
            lines.append('\t\tChapter.CompleteFlag = FName(TEXT("%s"));' % spec["complete_flag"])
        else:
            lines.append("\t\tChapter.CompleteFlag = NAME_None;")
        if spec["return_chapter"]:
            lines.append('\t\tChapter.ReturnChapter = FName(TEXT("%s"));' % spec["return_chapter"])
        else:
            lines.append("\t\tChapter.ReturnChapter = NAME_None;")
        if spec["return_map"]:
            lines.append('\t\tChapter.ReturnMap = FName(TEXT("%s"));' % spec["return_map"])
        else:
            lines.append("\t\tChapter.ReturnMap = NAME_None;")
        for beat in spec["beats"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoHubBeatSpec Beat;")
            lines.append('\t\t\tBeat.BeatId = FName(TEXT("%s"));' % cpp_escape(beat["id"]))
            lines.append('\t\t\tBeat.ChapterId = FName(TEXT("%s"));' % chapter)
            lines.append('\t\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(beat["name"]))
            lines.append('\t\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
            lines.append('\t\t\tBeat.Trigger = FName(TEXT("%s"));' % cpp_escape(beat["trigger"]))
            lines.append('\t\t\tBeat.Mechanic = FString(TEXT("%s"));' % cpp_escape(beat["mechanic"]))
            lines.append('\t\t\tBeat.OnStart = FString(TEXT("%s"));' % cpp_escape(beat["on_start"]))
            lines.append('\t\t\tBeat.OnDone = FString(TEXT("%s"));' % cpp_escape(beat["on_done"]))
            _x, _y, _z, _yaw = beat["checkpoint"]
            lines.append('\t\t\tBeat.CheckpointLocation = FVector(%s, %s, %s);'
                         % (cpp_num(_x), cpp_num(_y), cpp_num(_z)))
            lines.append('\t\t\tBeat.CheckpointYaw = %sf;' % cpp_num(_yaw))
            for _flag in beat["reads_flags"]:
                lines.append('\t\t\tBeat.ReadsFlags.Add(FName(TEXT("%s")));' % _flag)
            for _tid, _label in beat["checklist"]:
                lines.append('\t\t\tBeat.ChecklistTriggers.Add(FName(TEXT("%s")));' % _tid)
                lines.append('\t\t\tBeat.ChecklistLabels.Add(FString(TEXT("%s")));' % cpp_escape(_label))
            lines.append("\t\t\tChapter.Beats.Add(Beat);")
            lines.append("\t\t}")
        lines.append("\t\tChapters.Add(Chapter.ChapterId, Chapter);")
        lines.append("\t}")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoHubChoiceEffect> FEchoHubData::BuildChoiceEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoHubChoiceEffect> Effects;")
    for fx in choice_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoHubChoiceEffect Choice;")
        lines.append('\t\tChoice.BeatId = FName(TEXT("%s"));' % fx["beat"])
        lines.append('\t\tChoice.Tag = FName(TEXT("%s"));' % fx["tag"])
        lines.append('\t\tChoice.Flag = FName(TEXT("%s"));' % fx["flag"])
        lines.append('\t\tChoice.Followup = FString(TEXT("%s"));' % cpp_escape(fx["followup"]))
        lines.append("\t\tEffects.Add(Choice);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoHubBeatEffect> FEchoHubData::BuildBeatEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoHubBeatEffect> Effects;")
    for fx in beat_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoHubBeatEffect Effect;")
        lines.append('\t\tEffect.BeatId = FName(TEXT("%s"));' % fx["beat"])
        if fx["flag"]:
            lines.append('\t\tEffect.Flag = FName(TEXT("%s"));' % fx["flag"])
        else:
            lines.append("\t\tEffect.Flag = NAME_None;")
        lines.append('\t\tEffect.HeadacheCost = %sf;' % cpp_num(fx["headache"]))
        if fx["note"]:
            lines.append('\t\tEffect.Note = FString(TEXT("%s"));' % cpp_escape(fx["note"]))
        else:
            lines.append('\t\tEffect.Note = FString();')
        lines.append("\t\tEffects.Add(Effect);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoHubBeatNote> FEchoHubData::BuildBeatNotes()")
    lines.append("{")
    lines.append("\tTArray<FEchoHubBeatNote> Notes;")
    for note in beat_notes:
        lines.append("\t{")
        lines.append("\t\tFEchoHubBeatNote BeatNote;")
        lines.append('\t\tBeatNote.BeatId = FName(TEXT("%s"));' % note["beat"])
        lines.append('\t\tBeatNote.Note = FString(TEXT("%s"));' % cpp_escape(note["note"]))
        lines.append("\t\tNotes.Add(BeatNote);")
        lines.append("\t}")
    lines.append("\treturn Notes;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoEndingLensSpec> FEchoHubData::BuildEndingLenses()")
    lines.append("{")
    lines.append("\tTArray<FEchoEndingLensSpec> Lenses;")
    for lens in lenses:
        lines.append("\t{")
        lines.append("\t\tFEchoEndingLensSpec Lens;")
        lines.append('\t\tLens.LensId = FName(TEXT("%s"));' % lens["id"])
        lines.append('\t\tLens.Title = FString(TEXT("%s"));' % cpp_escape(lens["title"]))
        lines.append('\t\tLens.Summary = FString(TEXT("%s"));' % cpp_escape(lens["summary"]))
        if lens["flag"]:
            lines.append('\t\tLens.Flag = FName(TEXT("%s"));' % lens["flag"])
        else:
            lines.append("\t\tLens.Flag = NAME_None;")
        if lens["alt_flag"]:
            lines.append('\t\tLens.AltFlag = FName(TEXT("%s"));' % lens["alt_flag"])
        else:
            lines.append("\t\tLens.AltFlag = NAME_None;")
        lines.append('\t\tLens.MinFarTrust = %d;' % lens["min_trust"])
        lines.append('\t\tLens.MaxFarTrust = %d;' % lens["max_trust"])
        lines.append('\t\tLens.MinErased = %d;' % lens["min_erased"])
        lines.append('\t\tLens.MinSavedCount = %d;' % lens["min_saved"])
        lines.append('\t\tLens.bAlways = %s;' % ("true" if lens["always"] else "false"))
        lines.append("\t\tLenses.Add(Lens);")
        lines.append("\t}")
    lines.append("\treturn Lenses;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoHubData::BuildHistoricSaveFlags()")
    lines.append("{")
    lines.append("\tTArray<FName> Flags;")
    for _flag in historic_save_flags:
        lines.append('\tFlags.Add(FName(TEXT("%s")));' % _flag)
    lines.append("\treturn Flags;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoHubData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoHubData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_hub_data: wrote %s and %s (%d chapters, %d beats, %d choice effects, %d beat effects, %d beat notes, %d ending lenses)"
          % (header_path, source_path, len(chapters), total_beats,
             len(choice_effects), len(beat_effects), len(beat_notes),
             len(lenses)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
