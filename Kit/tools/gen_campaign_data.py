"""Generate the C++ campaign data table from the Python directors.

    python3 Kit/tools/gen_campaign_data.py

The Python directors are the source of truth for the campaign
(campaign_walk.py CAMPAIGN_BEATS / CAMPAIGN_CHAPTERS — the 214-beat
direct-path walk, P -> E; game_state.py CHAPTERS / CHAPTER_MAP /
DETOUR_ARRIVALS / the handoff methods + constants — the 31-chapter
full order with the six Trials detours; intro_beats.py BEATS /
TRIGGERS for chapters P, 1-5; trial1_beats.py BEATS / TRIGGERS for
chapter 6; trials_beats.py BEATS / TRIGGERS for chapters 6b, 6c,
T4-T7; josh_beats.py CHAPTERS / BEATS / TRIGGERS for chapters 7-19
+ E; epilogue.py EPILOGUE_BEATS for the ch. E walk JE.4-JE.9;
timeline.py ORDER; state_diffs.py FULL_LADDER). This script mirrors
them into Source/ECHO/Public/EchoCampaignData.h and
Source/ECHO/Private/EchoCampaignData.cpp, so the C++ campaign
director (code sprint 31) strings the chapter directors together
into the full campaign — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any campaign director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every chapter / order beat field-for-field against the
Python tables.

Chapter display names: the intro names ("The Unveiling", "The Ride
Home", "Rain", "The Algorithm", "Paper", "Project Isabella") come
from the Docs/intro-plan.md beat map; the trial names ("Trial 1",
"The Fire of '78", "The Councilman", "The Elevated Extension",
"The Judge", "The Family", "The Mayor") are the trials director's
names (gen_trials_data.py TRIAL_NAMES — T4's is the descriptive
label from Docs/trials-plan.md, "erase the 1960s Elevated
extension", not a Hunter-approved title); the Josh names come from
the Docs/josh-arc-plan.md beat map (the hub generator's
JOSH_CHAPTER_NAMES). All 31 are descriptive labels from those
files, not Hunter-approved titles, and are flagged as such in
Docs/cpp-campaign-director.md.

What the table carries, per chapter (31 chapters, game_state.py
CHAPTERS order):
  - the owner: Intro (P, 1-5 — no C++ director walks them yet),
    Trials (6, 6b, 6c, T4-T7 — the trials director), Hub (7-19 + E
    — the hub director). The campaign director never walks a beat
    itself; it names the owner so level code knows who to call.
  - the beat list (363 beats in all: intro 33 + Trial 1 20 +
    Trials 2-7 149 + Josh 155 + epilogue 6), the campaign order
    (214 beats: the direct path, no detours), and the first / last
    beat of each chapter.
  - the transitions: NextChapter (full CHAPTERS order, via the
    detour) and NextDirectChapter (CAMPAIGN_CHAPTERS order, the
    direct path), the map each transition lands on, and the
    game_state.py handoff method that performs it ("" when the
    transition is a plain chapter activation). Chapter 6 has two
    exits: the detour (handoff_trial1_to_trials2, to 6b) and the
    direct one (handoff_trial1_to_s1, to 7 via L_Hub_Lakemont —
    the hub map — then handoff_hub_to_josh to ch. 7).
  - the timeline-state progression: the chapter's entry state
    (CHAPTER_MAP), the state the direct path arrives in before
    the entry move (ArriveState), the silent entry move when the
    entry state is ahead of the arrive state (GAP-6: ch. 12
    S2a->S3, ch. 16 S3a->S4 — no ripple wave, no headache), the
    chapter's shift beat and its ripple (from the beat's trigger
    — S04 and J19.4 are shift triggers with NO ripple: S04 is
    the portal into Trial 1, J19.4 is the UNRESOLVED final
    ripple), and the detour arrival state (DETOUR_ARRIVALS) for
    chapters reached through a trial (7: S1b, 11b: S2a, 13c:
    S3a, 15: S4).
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import campaign_walk as CW
from echo_kit import epilogue as EP
from echo_kit import game_state as GS
from echo_kit import intro_beats as IB
from echo_kit import josh_beats as JB
from echo_kit import state_diffs as SD
from echo_kit import timeline as TL
from echo_kit import trial1_beats as T1B
from echo_kit import trials_beats as TB
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Chapter id -> display name. Intro names are from the
# Docs/intro-plan.md beat map; trial names are the trials
# director's (gen_trials_data.py TRIAL_NAMES); Josh names are
# from the Docs/josh-arc-plan.md beat map (the hub generator's
# JOSH_CHAPTER_NAMES). All are descriptive labels, not
# Hunter-approved titles — flagged in
# Docs/cpp-campaign-director.md.
INTRO_CHAPTER_NAMES = {
    "P": "The Unveiling",
    "1": "The Ride Home",
    "2": "Rain",
    "3": "The Algorithm",
    "4": "Paper",
    "5": "Project Isabella",
}

TRIAL_CHAPTER_NAMES = {
    "6": "Trial 1",
    "6b": "The Fire of '78",
    "6c": "The Councilman",
    "T4": "The Elevated Extension",
    "T5": "The Judge",
    "T6": "The Family",
    "T7": "The Mayor",
}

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

# Chapter id -> owner. Intro chapters (P, 1-5) have no C++ chapter
# director yet — the campaign director names the owner so level
# code knows that; it never walks the beats itself.
CHAPTER_OWNERS = {}
for _ch in ("P", "1", "2", "3", "4", "5"):
    CHAPTER_OWNERS[_ch] = "Intro"
for _ch in ("6", "6b", "6c", "T4", "T5", "T6", "T7"):
    CHAPTER_OWNERS[_ch] = "Trials"
for _ch in ("7", "8", "9", "9b", "10", "11", "11b", "12", "13",
            "13b", "13c", "14", "15", "16", "17", "18", "19", "E"):
    CHAPTER_OWNERS[_ch] = "Hub"

# Chapter id -> trial id, for the Trials chapters
# (trials_difficulty.CHAPTER_FOR_TRIAL, inverted).
CHAPTER_FOR_TRIAL = {"T1": "6", "T2": "6b", "T3": "6c", "T4": "T4",
                     "T5": "T5", "T6": "T6", "T7": "T7"}
TRIAL_FOR_CHAPTER = {v: k for k, v in CHAPTER_FOR_TRIAL.items()}

# Chapters reached only through a Trials detour (not on the direct
# path). The campaign order (214 beats) never walks them; the
# chapter table still carries them so the transitions know both
# paths.
DETOUR_CHAPTERS = {"6b", "6c", "T4", "T5", "T6", "T7"}

# Full-order transitions performed by a named game_state.py
# handoff method: chapter -> (method, to chapter, to map, to
# state or None when the handoff does not move the timeline).
# Every other transition is a plain chapter activation (the
# intro / Josh / trials runtime's _advance_chapter) and lands
# on the next chapter's CHAPTER_MAP map. The to-state column is
# the state AFTER the handoff: the entry handoffs (11->T4,
# 11b->T5, 13b->T6, 14->T7) leave the live state where it was —
# the trial itself moves it at its shift beat — and 5->6 / 19->E
# leave S0 / S5, the states they are already in.
FULL_HANDOFFS = {
    "5": ("handoff_intro_to_trial1", "6", "L_Trial1_Riverside2008", None),
    "6": ("handoff_trial1_to_trials2", "6b", "L_Trial2_Riverside1978", "S1"),
    "6b": ("handoff_trials2_to_trials3", "6c", "L_Trial3_Midtown1990s", "S1a"),
    "6c": ("handoff_trials3_to_josh", "7", "L_Josh_Riverside", "S1b"),
    "11": ("handoff_josh_to_trial4", "T4", "L_Trial4_Elevated1960s", None),
    "T4": ("handoff_trial4_to_11b", "11b", "L_Josh_Riverside", "S2a"),
    "11b": ("handoff_11b_to_trial5", "T5", "L_Trial5_Courthouse1980s", None),
    "T5": ("handoff_trial5_to_12", "12", "L_Josh_FAR", "S3"),
    "13b": ("handoff_13b_to_trial6", "T6", "L_Trial6_Family1990s", None),
    "T6": ("handoff_trial6_to_13c", "13c", "L_Josh_Riverside", "S3a"),
    "14": ("handoff_14_to_trial7", "T7", "L_Trial7_CityHall", None),
    "T7": ("handoff_trial7_to_15", "15", "L_Josh_Campus", "S4"),
    "17": ("handoff_campus_to_miami", "18", "L_Miami1989", "S5"),
    "19": ("handoff_miami_to_epilogue", "E", "L_Prologue_Gala", None),
}

# Direct-path transitions that differ from the full-order ones.
# Only chapter 6: the direct path skips Trials 2-3 via
# handoff_trial1_to_s1 (B11 snap-back, to 7 via L_Hub_Lakemont —
# the hub map — then handoff_hub_to_josh to ch. 7). Every other
# direct transition is either the same handoff as the full order
# (5->6, 6b is not on the direct path, 17->18, 19->E) or a plain
# chapter activation (11->11b, 11b->12, 13b->13c, 14->15).
DIRECT_HANDOFFS = {
    "6": ("handoff_trial1_to_s1", "7", "L_Hub_Lakemont", "S1"),
}

# game_state.py handoff constants, by the chapter they leave
# (the constants carry from_beat / to_chapter / to_state /
# to_map — the generator asserts them against FULL_HANDOFFS /
# DIRECT_HANDOFFS above).
HANDOFF_CONSTANTS = {
    "5": "INTRO_TO_TRIAL1",
    "6": "TRIAL1_TO_TRIALS2",
    "6b": "TRIALS2_TO_TRIALS3",
    "6c": "TRIALS3_TO_JOSH",
    "T4": "TRIAL4_TO_11B",
    "T5": "TRIAL5_TO_12",
    "T6": "TRIAL6_TO_13C",
    "T7": "TRIAL7_TO_15",
}
DIRECT_HANDOFF_CONSTANT = {"6": "TRIAL1_TO_S1"}

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a campaign chapter or beat — the
# generator fails loudly instead of silently writing a short
# table.
EXPECTED_CHAPTERS = 31
EXPECTED_CAMPAIGN_CHAPTERS = 25
EXPECTED_CAMPAIGN_BEATS = 214
EXPECTED_TOTAL_BEATS = 363
EXPECTED_SHIFT_BEATS = 13
EXPECTED_RIPPLES = 11
EXPECTED_SILENT_ENTRY_MOVES = 2

# The chapter's shift beats (trigger kind "shift"): the live
# ripples, the portal, and the final ripple. S04 (ch. 5) and
# J19.4 (ch. 19) are shift triggers with NO ripple — S04 is the
# portal into Trial 1 (the state stays S0 until B11), J19.4 is
# the UNRESOLVED final ripple (design doc Q1, no state move).
# B11's ripple (S0->S1) is not on its trigger — it comes from
# the handoff_trial1_to_s1 constant (to_state S1).
SHIFT_BEATS_BY_CHAPTER = {
    "5": "S04", "6": "B11", "6b": "T2B.11", "6c": "T3B.10",
    "7": "J07.5", "T4": "T4B.6", "11b": "J11B.2", "T5": "T5B.6",
    "13c": "J13C.2", "T6": "T6B.6", "T7": "T7B.6", "17": "J17.4",
    "19": "J19.4",
}
RIPPLES_BY_CHAPTER = {
    "6": ("S0", "S1"), "6b": ("S1", "S1a"), "6c": ("S1a", "S1b"),
    "7": ("S1", "S2"), "T4": ("S2", "S2a"), "11b": ("S2", "S2a"),
    "T5": ("S2a", "S3"), "13c": ("S3", "S3a"), "T6": ("S3", "S3a"),
    "T7": ("S3a", "S4"), "17": ("S4", "S5"),
}
# The silent entry moves on the direct path (GAP-6): the chapter
# activation moves the world forward with no ripple wave and no
# headache. Keyed by chapter, value is the state moved FROM.
SILENT_ENTRY_MOVES_BY_CHAPTER = {"12": "S2a", "16": "S3a"}


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the campaign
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


def _parse_runtime_order(source, name):
    """CHAPTER_ORDER = [...] parsed out of a runtime's source
    (the runtimes import unreal, so they are never imported here
    — the source text is the authority, the same way the
    validator reads it)."""
    m = re.search(name + r"\s*=\s*\[([^\]]*)\]", source, re.S)
    assert m, "could not find %s in the runtime source" % name
    return re.findall(r'"([^"]+)"', m.group(1))


def _handoff_body(source, method):
    """The body of a game_state.py handoff method, as source text
    (from its def line to the next def at the same indent)."""
    m = re.search(r"    def %s\(self[^)]*\):\n(.*?)(?=\n    def |\Z)"
                  % re.escape(method), source, re.S)
    assert m, "could not find handoff method %s in game_state.py" % method
    return m.group(1)


def _state_literal(sid):
    """A timeline sid ("S0".."S5", or "") as a C++ ETimelineState
    literal."""
    if not sid:
        return "ETimelineState::Invalid"
    return "ETimelineState::%s" % sid


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen3 / deepen4 merge the deepening
    # choice effects into dialogue.CHOICE_EFFECTS. Call the
    # register()s FIRST, then read the tables. The campaign
    # tables themselves carry no choice effects, but the walk
    # module imports the dialogue tables, so the rule stands.
    _D1.register()
    _D3.register()
    _D4.register()

    _josh_rt = open(os.path.join(KIT, "echo_kit", "josh_runtime.py"),
                    encoding="utf-8").read()
    _gs_src = open(os.path.join(KIT, "echo_kit", "game_state.py"),
                   encoding="utf-8").read()
    _tb_src = open(os.path.join(KIT, "echo_kit", "trials_beats.py"),
                   encoding="utf-8").read()
    _intro_plan = open(os.path.join(REPO, "Docs", "intro-plan.md"),
                       encoding="utf-8").read()
    _josh_plan = open(os.path.join(REPO, "Docs", "josh-arc-plan.md"),
                      encoding="utf-8").read()
    _trials_plan = open(os.path.join(REPO, "Docs", "trials-plan.md"),
                        encoding="utf-8").read()
    _josh_order = _parse_runtime_order(_josh_rt, "CHAPTER_ORDER")
    assert _josh_order == list(JB.CHAPTERS), \
        "josh_runtime CHAPTER_ORDER drifted from josh_beats CHAPTERS: %r" % _josh_order
    for _name in INTRO_CHAPTER_NAMES.values():
        assert _name in _intro_plan, \
            "intro chapter name %r is not in Docs/intro-plan.md" % _name
    for _name in JOSH_CHAPTER_NAMES.values():
        assert _name in _josh_plan, \
            "Josh chapter name %r is not in Docs/josh-arc-plan.md" % _name
    for _name in ("The Fire of '78", "The Councilman", "The Judge",
                  "The Family", "The Mayor"):
        assert _name in _tb_src, \
            "trial chapter name %r is not a trials_beats.py section header" % _name
    assert "erase the 1960s Elevated extension" in _trials_plan, \
        "T4's descriptive label is not in Docs/trials-plan.md"

    # The chapter order: game_state.CHAPTERS is the full order
    # (31, detours included); campaign_walk.CAMPAIGN_CHAPTERS is
    # the direct order (25). The direct order must be the full
    # order minus the six detour chapters, in order.
    assert len(GS.CHAPTERS) == EXPECTED_CHAPTERS, \
        "expected %d chapters, found %d" % (EXPECTED_CHAPTERS, len(GS.CHAPTERS))
    assert list(CW.CAMPAIGN_CHAPTERS) == \
        [c for c in GS.CHAPTERS if c not in DETOUR_CHAPTERS], \
        "CAMPAIGN_CHAPTERS is not CHAPTERS minus the detours: %r" % list(CW.CAMPAIGN_CHAPTERS)
    assert len(CW.CAMPAIGN_CHAPTERS) == EXPECTED_CAMPAIGN_CHAPTERS, \
        "expected %d direct chapters, found %d" \
        % (EXPECTED_CAMPAIGN_CHAPTERS, len(CW.CAMPAIGN_CHAPTERS))
    assert set(CHAPTER_OWNERS) == set(GS.CHAPTERS), \
        "CHAPTER_OWNERS does not cover exactly the 31 chapters"
    assert set(TRIAL_FOR_CHAPTER) == \
        {c for c in GS.CHAPTERS if CHAPTER_OWNERS[c] == "Trials"}, \
        "TRIAL_FOR_CHAPTER does not cover exactly the Trials chapters"

    # The beat lists, per chapter, from the beat tables. Ch. E is
    # the Josh E beats (JE.1-JE.3) plus the epilogue walk
    # (JE.4-JE.9) — the hub director's ch. E table ends at JE.3,
    # the campaign's does not.
    beats_by_chapter = {}
    for b in IB.BEATS:
        beats_by_chapter.setdefault(b["chapter"], []).append(b)
    for b in T1B.BEATS:
        beats_by_chapter.setdefault("6", []).append(b)
    for b in TB.BEATS:
        beats_by_chapter.setdefault(b["chapter"], []).append(b)
    for b in JB.BEATS:
        beats_by_chapter.setdefault(b["chapter"], []).append(b)
    for b in EP.EPILOGUE_BEATS:
        beats_by_chapter.setdefault("E", []).append(b)
    assert set(beats_by_chapter) == set(GS.CHAPTERS), \
        "beat tables do not cover exactly the 31 chapters: %r" \
        % sorted(set(beats_by_chapter) ^ set(GS.CHAPTERS))
    total_beats = sum(len(v) for v in beats_by_chapter.values())
    assert total_beats == EXPECTED_TOTAL_BEATS, \
        "expected %d beats across the 31 chapters, found %d" \
        % (EXPECTED_TOTAL_BEATS, total_beats)
    _all_ids = [b["id"] for v in beats_by_chapter.values() for b in v]
    assert len(set(_all_ids)) == len(_all_ids), \
        "chapter beat lists have duplicate ids"

    # The campaign order: exactly campaign_walk.CAMPAIGN_BEATS,
    # grouped by chapter in CAMPAIGN_CHAPTERS order, with every
    # beat's chapter matching its source table.
    assert len(CW.CAMPAIGN_BEATS) == EXPECTED_CAMPAIGN_BEATS, \
        "expected %d campaign beats, found %d" \
        % (EXPECTED_CAMPAIGN_BEATS, len(CW.CAMPAIGN_BEATS))
    assert len(set(CW.CAMPAIGN_BEATS)) == len(CW.CAMPAIGN_BEATS), \
        "campaign order has duplicate beat ids"
    _beat_chapter = {}
    for _ch, _beats in beats_by_chapter.items():
        for _b in _beats:
            _beat_chapter[_b["id"]] = _ch
    order = []
    _seen_chapter = None
    _chapter_sequence = []
    for _bid in CW.CAMPAIGN_BEATS:
        assert _bid in _beat_chapter, \
            "campaign beat %s has no chapter in the beat tables" % _bid
        _ch = _beat_chapter[_bid]
        assert _ch not in DETOUR_CHAPTERS, \
            "campaign beat %s is in detour chapter %s" % (_bid, _ch)
        if _ch != _seen_chapter:
            _chapter_sequence.append(_ch)
            _seen_chapter = _ch
        _src = next(b for b in beats_by_chapter[_ch] if b["id"] == _bid)
        order.append({"id": _bid, "chapter": _ch,
                      "name": _src["name"], "objective": _src["objective"]})
    assert _chapter_sequence == list(CW.CAMPAIGN_CHAPTERS), \
        "campaign order walks chapters %r, expected %r" \
        % (_chapter_sequence, list(CW.CAMPAIGN_CHAPTERS))
    for _ch in CW.CAMPAIGN_CHAPTERS:
        _in_order = [e for e in order if e["chapter"] == _ch]
        _in_table = beats_by_chapter[_ch]
        assert [e["id"] for e in _in_order] == [b["id"] for b in _in_table], \
            "campaign chapter %s order beats do not match its beat table" % _ch

    # The handoffs, run live on one GameState in audit6's
    # canonical chain order: every FULL_HANDOFFS /
    # DIRECT_HANDOFFS method exists, lands on the right chapter
    # / map, and ends in the right state — the to_state when the
    # handoff moves the timeline (the snap-back handoffs), else
    # the state it started in (the entry handoffs 11->T4,
    # 11b->T5, 13b->T6, 14->T7 leave the live state where it was
    # — the trial itself moves it at its shift beat — and 5->6 /
    # 19->E leave S0 / S5, the states they are already in). The
    # constants agree where they carry a to_state. The C++
    # table carries no handoff to-state: the state effect of a
    # transition is the chapter's ripple / silent move / entry
    # state, not the handoff's.
    _constants = {name: getattr(GS, name)
                  for name in set(HANDOFF_CONSTANTS.values())
                  | set(DIRECT_HANDOFF_CONSTANT.values())}
    _chain = [
        ("handoff_intro_to_trial1", "6", "S0", "L_Trial1_Riverside2008"),
        ("handoff_trial1_to_s1", "7", "S1", "L_Hub_Lakemont"),
        ("handoff_trial1_to_trials2", "6b", "S1", "L_Trial2_Riverside1978"),
        ("handoff_trials2_to_trials3", "6c", "S1a", "L_Trial3_Midtown1990s"),
        ("handoff_trials3_to_josh", "7", "S1b", "L_Josh_Riverside"),
        ("handoff_josh_to_trial4", "T4", "S1b", "L_Trial4_Elevated1960s"),
        ("handoff_trial4_to_11b", "11b", "S2a", "L_Josh_Riverside"),
        ("handoff_11b_to_trial5", "T5", "S2a", "L_Trial5_Courthouse1980s"),
        ("handoff_trial5_to_12", "12", "S3", "L_Josh_FAR"),
        ("handoff_13b_to_trial6", "T6", "S3", "L_Trial6_Family1990s"),
        ("handoff_trial6_to_13c", "13c", "S3a", "L_Josh_Riverside"),
        ("handoff_14_to_trial7", "T7", "S3a", "L_Trial7_CityHall"),
        ("handoff_trial7_to_15", "15", "S4", "L_Josh_Campus"),
        ("handoff_campus_to_miami", "18", "S5", "L_Miami1989"),
        ("handoff_miami_to_epilogue", "E", "S5", "L_Prologue_Gala"),
    ]
    _gs = GS.GameState()
    _handoff_by_method = {}
    for _table in (FULL_HANDOFFS, DIRECT_HANDOFFS):
        for _ch, (_method, _to_ch, _to_map, _to_state) in _table.items():
            _handoff_by_method[_method] = (_ch, _to_ch, _to_map, _to_state)
    for _method, _want_ch, _want_state, _want_map in _chain:
        assert _method in _handoff_by_method, \
            "canonical chain handoff %s is not in the handoff tables" % _method
        _ch, _to_ch, _to_map, _to_state = _handoff_by_method[_method]
        assert hasattr(GS.GameState, _method), \
            "handoff %s (out of ch. %s) is not a GameState method" % (_method, _ch)
        _pre_state = _gs.timeline_sid
        _ret = getattr(_gs, _method)()
        assert _gs.chapter == _want_ch, \
            "handoff %s landed on ch. %s, expected %s" % (_method, _gs.chapter, _want_ch)
        assert _to_ch == _want_ch, \
            "handoff table for %s lands on %s, but the live handoff lands on %s" \
            % (_method, _to_ch, _want_ch)
        assert _ret == _want_map, \
            "handoff %s returned map %s, expected %s" % (_method, _ret, _want_map)
        assert _to_map == _want_map, \
            "handoff table for %s returns map %s, but the live handoff returns %s" \
            % (_method, _to_map, _want_map)
        if _to_state is None:
            assert _gs.timeline_sid == _pre_state, \
                "handoff %s moved the timeline to %s but the table says it leaves it at %s" \
                % (_method, _gs.timeline_sid, _pre_state)
        else:
            assert _gs.timeline_sid == _to_state, \
                "handoff %s ended in %s, expected %s" % (_method, _gs.timeline_sid, _to_state)
        assert _gs.timeline_sid == _want_state, \
            "handoff %s ended in %s, expected %s" % (_method, _gs.timeline_sid, _want_state)
    # The constants agree with the tables where they carry a
    # to_state (INTRO_TO_TRIAL1 carries none — its handoff
    # leaves S0).
    for _ch, _const_name in HANDOFF_CONSTANTS.items():
        _const = _constants[_const_name]
        _method, _to_ch, _to_map, _to_state = FULL_HANDOFFS[_ch]
        assert _const["to_chapter"] == _to_ch and _const["to_map"] == _to_map, \
            "handoff constant %s disagrees with FULL_HANDOFFS[%s]" % (_const_name, _ch)
        if _to_state is None:
            assert "to_state" not in _const, \
                "handoff constant %s carries a to_state the table says it lacks" % _const_name
        else:
            assert _const.get("to_state") == _to_state, \
                "handoff constant %s to_state disagrees with FULL_HANDOFFS[%s]" \
                % (_const_name, _ch)
    _const = _constants[DIRECT_HANDOFF_CONSTANT["6"]]
    _method, _to_ch, _to_map, _to_state = DIRECT_HANDOFFS["6"]
    assert _const["to_chapter"] == _to_ch and _const["to_map"] == _to_map \
        and _const.get("to_state") == _to_state, \
        "handoff constant TRIAL1_TO_S1 disagrees with DIRECT_HANDOFFS[6]"
    # The map literals of the handoffs with no constant appear
    # in their method source (the entry handoffs and the two
    # Miami handoffs return the map directly).
    for _ch in ("11", "11b", "13b", "14", "17", "19"):
        _method, _to_ch, _to_map, _to_state = FULL_HANDOFFS[_ch]
        _body = _handoff_body(_gs_src, _method)
        assert '"%s"' % _to_map in _body, \
            "handoff %s does not return map %s" % (_method, _to_map)

    # The shift beats: exactly one trigger-kind-"shift" beat per
    # chapter in SHIFT_BEATS_BY_CHAPTER, none anywhere else; the
    # ripple (when the trigger carries one) matches
    # RIPPLES_BY_CHAPTER; B11's ripple comes from the
    # handoff_trial1_to_s1 constant (its trigger carries no
    # ripple — the S0->S1 move is the handoff's, not the
    # trigger's).
    _trigger_tables = {}
    for _ch in ("P", "1", "2", "3", "4", "5"):
        _trigger_tables[_ch] = IB.TRIGGERS
    _trigger_tables["6"] = T1B.TRIGGERS
    for _ch in ("6b", "6c", "T4", "T5", "T6", "T7"):
        _trigger_tables[_ch] = TB.TRIGGERS
    for _ch in JB.CHAPTERS:
        _trigger_tables[_ch] = JB.TRIGGERS
    # Ch. E's epilogue beats (JE.4-JE.9) carry their triggers in
    # epilogue.TRIGGERS, not josh_beats.TRIGGERS — merge them
    # for the chapter (the two tables share no trigger id).
    assert not (set(JB.TRIGGERS) & set(EP.TRIGGERS)), \
        "josh_beats.TRIGGERS and epilogue.TRIGGERS share trigger ids"
    _trigger_tables["E"] = dict(JB.TRIGGERS)
    _trigger_tables["E"].update(EP.TRIGGERS)
    _shift = {}
    for _ch, _beats in beats_by_chapter.items():
        _trigs = _trigger_tables[_ch]
        for _b in _beats:
            _t = _trigs.get(_b["trigger"])
            assert _t is not None, \
                "chapter %s beat %s names unknown trigger %s" \
                % (_ch, _b["id"], _b["trigger"])
            if _t[0] == "shift":
                assert _ch not in _shift, \
                    "chapter %s has two shift beats (%s, %s)" \
                    % (_ch, _shift[_ch]["beat"], _b["id"])
                _extra = _t[5] if len(_t) > 5 else {}
                _shift[_ch] = {"beat": _b["id"],
                               "ripple": tuple(_extra.get("ripple", ())) or None}
    assert {c: s["beat"] for c, s in _shift.items()} == SHIFT_BEATS_BY_CHAPTER, \
        "shift beats drifted: %s" % sorted(_shift)
    assert len(_shift) == EXPECTED_SHIFT_BEATS, \
        "expected %d shift beats, found %d" % (EXPECTED_SHIFT_BEATS, len(_shift))
    _ripples = {}
    for _ch, _s in _shift.items():
        if _s["ripple"] is not None:
            _ripples[_ch] = _s["ripple"]
    assert _ripples == {c: r for c, r in RIPPLES_BY_CHAPTER.items() if c != "6"}, \
        "trigger ripples drifted: %s" % _ripples
    assert _shift["6"]["ripple"] is None, \
        "B11's trigger gained a ripple — the S0->S1 move is the handoff's"
    assert _constants["TRIAL1_TO_S1"].get("to_state") == "S1", \
        "TRIAL1_TO_S1 to_state is not S1"
    _ripples["6"] = ("S0", "S1")
    assert _ripples == RIPPLES_BY_CHAPTER, \
        "ripples drifted: %s" % _ripples
    assert len(_ripples) == EXPECTED_RIPPLES, \
        "expected %d ripples, found %d" % (EXPECTED_RIPPLES, len(_ripples))
    _ladder_pairs = {(a, b) for a, b, _c, _d in SD.FULL_LADDER}
    for _ch, (_frm, _to) in _ripples.items():
        assert TL.ORDER.index(_to) > TL.ORDER.index(_frm), \
            "ripple %s %s->%s does not move forward" % (_ch, _frm, _to)
        assert (_frm, _to) in _ladder_pairs or (_frm, _to) == ("S1", "S2"), \
            "ripple %s %s->%s is not a FULL_LADDER step (S1->S2 is the direct-path ch. 7 ripple, which skips the detour states)" \
            % (_ch, _frm, _to)
    for _ch in ("5", "19"):
        assert _shift[_ch]["ripple"] is None, \
            "shift beat %s in ch. %s gained a ripple — S04 is the portal (no state move), J19.4 is the UNRESOLVED final ripple" \
            % (_shift[_ch]["beat"], _ch)

    # The detour arrivals: DETOUR_ARRIVALS' beat is in the detour
    # trial's beat list, and its state is the handoff constant's
    # to_state for the trial that lands there.
    for _ch, (_beat, _sid) in GS.DETOUR_ARRIVALS.items():
        assert _ch in ("7", "11b", "13c", "15"), \
            "DETOUR_ARRIVALS gained chapter %s" % _ch
        assert _beat in _beat_chapter, \
            "detour arrival beat %s is not in any beat table" % _beat
        assert _beat_chapter[_beat] != _ch, \
            "detour arrival beat %s is in the chapter it arrives at" % _beat
    assert GS.DETOUR_ARRIVALS["7"] == ("T3B.12", "S1b"), \
        "ch. 7 detour arrival is not T3B.12 / S1b"
    assert GS.DETOUR_ARRIVALS["11b"] == ("T4B.7", "S2a"), \
        "ch. 11b detour arrival is not T4B.7 / S2a"
    assert GS.DETOUR_ARRIVALS["13c"] == ("T6B.7", "S3a"), \
        "ch. 13c detour arrival is not T6B.7 / S3a"
    assert GS.DETOUR_ARRIVALS["15"] == ("T7B.7", "S4"), \
        "ch. 15 detour arrival is not T7B.7 / S4"
    assert _constants["TRIALS3_TO_JOSH"].get("to_state") == "S1b" \
        and _constants["TRIAL4_TO_11B"].get("to_state") == "S2a" \
        and _constants["TRIAL6_TO_13C"].get("to_state") == "S3a" \
        and _constants["TRIAL7_TO_15"].get("to_state") == "S4", \
        "a detour handoff constant's to_state disagrees with DETOUR_ARRIVALS"

    # The state walk on the direct path: arrive state, silent
    # entry move (GAP-6), then the chapter's ripple. Asserted
    # against campaign_walk's own ripples / entry moves, so the
    # generated table and the walk can never disagree about
    # where the timeline is.
    chapters = {}
    _state = "S0"
    _walk_ripples = []
    _walk_moves = {}
    for _ch in GS.CHAPTERS:
        _map, _entry = GS.CHAPTER_MAP[_ch]
        chapters[_ch] = {
            "name": (INTRO_CHAPTER_NAMES.get(_ch)
                     or TRIAL_CHAPTER_NAMES.get(_ch)
                     or JOSH_CHAPTER_NAMES[_ch]),
            "owner": CHAPTER_OWNERS[_ch],
            "trial": TRIAL_FOR_CHAPTER.get(_ch, ""),
            "map": _map, "entry": _entry,
            "detour_entry": "", "detour_beat": "",
            "beats": [b["id"] for b in beats_by_chapter[_ch]],
            "is_detour": _ch in DETOUR_CHAPTERS,
            "arrive": "", "silent_from": "",
            "shift_beat": _shift.get(_ch, {}).get("beat", ""),
            "ripple_from": "", "ripple_to": "",
        }
        if _ch in GS.DETOUR_ARRIVALS:
            _beat, _sid = GS.DETOUR_ARRIVALS[_ch]
            chapters[_ch]["detour_entry"] = _sid
            chapters[_ch]["detour_beat"] = _beat
        if _ch in _ripples:
            chapters[_ch]["ripple_from"], chapters[_ch]["ripple_to"] = _ripples[_ch]
    for _ch in CW.CAMPAIGN_CHAPTERS:
        _spec = chapters[_ch]
        _spec["arrive"] = _state
        if TL.ORDER.index(_spec["entry"]) > TL.ORDER.index(_state):
            _spec["silent_from"] = _state
            _walk_moves[_ch] = _state
            _state = _spec["entry"]
        if _spec["ripple_to"]:
            _walk_ripples.append("%s->%s" % (_spec["ripple_from"], _spec["ripple_to"]))
            _state = _spec["ripple_to"]
    assert _state == "S5", \
        "direct-path state walk ends at %s, expected S5" % _state
    assert _walk_ripples == ["S0->S1", "S1->S2", "S2->S2a", "S3->S3a", "S4->S5"], \
        "direct-path ripples are %s, expected the campaign walk's five" % _walk_ripples
    assert _walk_moves == SILENT_ENTRY_MOVES_BY_CHAPTER, \
        "silent entry moves are %s, expected %s" % (_walk_moves, SILENT_ENTRY_MOVES_BY_CHAPTER)
    assert len(_walk_moves) == EXPECTED_SILENT_ENTRY_MOVES, \
        "expected %d silent entry moves, found %d" \
        % (EXPECTED_SILENT_ENTRY_MOVES, len(_walk_moves))
    # The chapter map: the CHAPTER_MAP map must be one of the
    # chapter's beat maps. (Ch. 2 spans two maps — R01 plays at
    # home, R02/R03 at the funeral — and ch. E's epilogue beats
    # play on Riverside while the chapter files under the gala.)
    for _ch in GS.CHAPTERS:
        # Trial 1 beats carry no map field (the map lives in
        # CHAPTER_MAP and the trials director's table) — when a
        # chapter's beats carry no map at all, the CHAPTER_MAP
        # map must be on the campaign play path instead.
        _maps = {b.get("map") for b in beats_by_chapter[_ch] if b.get("map")}
        if _maps:
            assert GS.CHAPTER_MAP[_ch][0] in _maps, \
                "chapter %s CHAPTER_MAP map %s is not among its beat maps %s" \
                % (_ch, GS.CHAPTER_MAP[_ch][0], sorted(_maps))
        else:
            assert GS.CHAPTER_MAP[_ch][0] in CW.PLAY_MAPS, \
                "chapter %s CHAPTER_MAP map %s is not on the campaign play path" \
                % (_ch, GS.CHAPTER_MAP[_ch][0])
        assert GS.CHAPTER_MAP[_ch][1] == chapters[_ch]["entry"], \
            "chapter %s entry state drifted" % _ch
        # The entry state must match the beat tables' own chapter
        # data where one exists (Josh CHAPTERS, trials TRIALS
        # rows, intro beats are all S0).
        if _ch in JB.CHAPTERS:
            assert JB.CHAPTERS[_ch][1] == chapters[_ch]["entry"], \
                "chapter %s entry state disagrees with josh_beats CHAPTERS" % _ch
    for _ch in ("P", "1", "2", "3", "4", "5"):
        assert chapters[_ch]["entry"] == "S0", \
            "intro chapter %s entry state is not S0" % _ch

    # The transitions, per chapter, in both orders.
    _full = list(GS.CHAPTERS)
    _direct = list(CW.CAMPAIGN_CHAPTERS)
    for _idx, _ch in enumerate(_full):
        _spec = chapters[_ch]
        _next = _full[_idx + 1] if _idx + 1 < len(_full) else ""
        _spec["next"] = _next
        _after = [c for c in _full[_idx + 1:] if c in _direct]
        _spec["next_direct"] = _after[0] if _after else ""
        if _ch in FULL_HANDOFFS:
            _method, _to_ch, _to_map, _to_state = FULL_HANDOFFS[_ch]
            assert _to_ch == _next, \
                "FULL_HANDOFFS[%s] lands on %s, but CHAPTERS order says %s" % (_ch, _to_ch, _next)
            _spec["next_map"] = _to_map
            _spec["handoff"] = _method
        elif _next:
            _spec["next_map"] = GS.CHAPTER_MAP[_next][0]
            _spec["handoff"] = ""
        else:
            _spec["next_map"] = ""
            _spec["handoff"] = ""
        if _ch in DIRECT_HANDOFFS:
            _method, _to_ch, _to_map, _to_state = DIRECT_HANDOFFS[_ch]
            assert _to_ch == _spec["next_direct"], \
                "DIRECT_HANDOFFS[%s] lands on %s, but the direct order says %s" \
                % (_ch, _to_ch, _spec["next_direct"])
            _spec["direct_next_map"] = _to_map
            _spec["direct_handoff"] = _method
        elif _ch in FULL_HANDOFFS and FULL_HANDOFFS[_ch][1] == _spec["next_direct"]:
            _spec["direct_next_map"] = _spec["next_map"]
            _spec["direct_handoff"] = _spec["handoff"]
        elif _spec["next_direct"]:
            _spec["direct_next_map"] = GS.CHAPTER_MAP[_spec["next_direct"]][0]
            _spec["direct_handoff"] = ""
        else:
            _spec["direct_next_map"] = ""
            _spec["direct_handoff"] = ""
    # Chapter 6's two exits, pinned: the detour lands on the
    # Trial 2 map, the direct path on the hub map (then
    # handoff_hub_to_josh to ch. 7).
    assert chapters["6"]["next"] == "6b" and chapters["6"]["next_direct"] == "7", \
        "chapter 6 exits are not 6b (detour) / 7 (direct)"
    assert chapters["6"]["next_map"] == "L_Trial2_Riverside1978" \
        and chapters["6"]["direct_next_map"] == "L_Hub_Lakemont", \
        "chapter 6 exit maps are not the Trial 2 map / the hub map"
    assert hasattr(GS.GameState, "handoff_hub_to_josh"), \
        "GameState has no handoff_hub_to_josh (the hub -> ch. 7 step after the B11 snap-back)"
    assert '"L_Josh_Riverside"' in _handoff_body(_gs_src, "handoff_hub_to_josh"), \
        "handoff_hub_to_josh does not return L_Josh_Riverside"

    header = """// Campaign data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_campaign_data.py
// The Python directors are the source of truth
// (campaign_walk.py CAMPAIGN_BEATS / CAMPAIGN_CHAPTERS — the
// 214-beat direct-path walk, P -> E; game_state.py CHAPTERS /
// CHAPTER_MAP / DETOUR_ARRIVALS / the handoff methods +
// constants — the 31-chapter full order with the six Trials
// detours; intro_beats.py / trial1_beats.py / trials_beats.py /
// josh_beats.py / epilogue.py for the beat tables; timeline.py
// ORDER; state_diffs.py FULL_LADDER — 31 chapters, 363 beats,
// 214 campaign beats, 13 shift beats, 11 ripples, 2 silent
// entry moves). This file mirrors every campaign chapter, so
// the C++ campaign director (code sprint 31) strings the
// chapter directors together into the full campaign. Plain
// member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate
// rules.
//
// A chapter's beats ARE its stages, in order — the same rule
// every chapter director uses (the current beat is the first
// uncompleted beat of the chain, derived from the save's
// CompletedBeats). The campaign director never walks a beat
// itself: it owns the ORDER (the 214-beat direct path) and the
// TRANSITIONS (which director owns each chapter, and the
// handoff between them), and the chapter directors own the
// walking. A reload resumes at the first unfinished campaign
// beat, and a beat completed by another director is picked up
// the next time the order is read.
//
// The two chapter orders: CHAPTERS (game_state.py, 31 — the
// full order, detours included: P, 1-5, 6, 6b, 6c, 7-11, T4,
// 11b, T5, 12-13b, T6, 13c, 14, T7, 15-19, E) and the campaign
// order (campaign_walk.py, 25 — the direct path, no detours).
// NextChapter follows the full order (chapter 6 -> 6b, chapter
// 11 -> T4); NextDirectChapter follows the direct path
// (chapter 6 -> 7, chapter 11 -> 11b). The handoff method is
// the game_state.py method that performs the transition, or
// NAME_None when it is a plain chapter activation. Chapter 6
// has two exits: the detour (handoff_trial1_to_trials2, to 6b
// on L_Trial2_Riverside1978) and the direct one
// (handoff_trial1_to_s1, to 7 via L_Hub_Lakemont — the hub map
// — then handoff_hub_to_josh to ch. 7 on L_Josh_Riverside).
//
// The timeline-state progression: EntryState is the
// CHAPTER_MAP state (the state the chapter is SET in);
// ArriveState is the state the direct path arrives in before
// the entry move; SilentEntryMoveFrom is set only when the
// entry state is ahead of the arrive state (GAP-6: ch. 12
// S2a->S3, ch. 16 S3a->S4 — the chapter activation moves the
// world forward with no ripple wave and no headache, and the
// Trials detours T5 / T7 DO play those moves as ripples);
// ShiftBeat is the chapter's shift-trigger beat and RippleFrom
// / RippleTo its timeline move (S04 and J19.4 carry NO ripple:
// S04 is the portal into Trial 1, J19.4 is the UNRESOLVED
// final ripple — design doc Q1; B11's S0->S1 ripple is the
// handoff's, not its trigger's). DetourEntryState / DetourBeat
// are the DETOUR_ARRIVALS for chapters reached through a
// trial (7: S1b via T3B.12, 11b: S2a via T4B.7, 13c: S3a via
// T6B.7, 15: S4 via T7B.7) — the live state is AHEAD of the
// entry state there, and is kept, never reset backwards.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// Which chapter director owns a campaign chapter.
UENUM(BlueprintType)
enum class ECampaignChapterOwner : uint8
{
\t// The intro chapters (P, 1-5): no C++ chapter director
\t// walks them yet. The campaign director names the owner
\t// so level code knows that; it never walks the beats
\t// itself, and the intro beats complete through the game
\t// mode's OnBeatCompleted (dialogue beats through the
\t// dialogue director).
\tIntro UMETA(DisplayName = "Intro (no C++ director)"),
\t// The trials chapters (6, 6b, 6c, T4-T7): the trials
\t// director (AEchoTrialsDirector), TrialId T1..T7.
\tTrials UMETA(DisplayName = "Trials director"),
\t// The hub chapters (7-19 + E): the hub director
\t// (AEchoHubDirector) — the Josh arc, Rivers interludes
\t// excluded (RV1-RV7 are not campaign chapters).
\tHub UMETA(DisplayName = "Hub director")
};

// One beat of the campaign order (campaign_walk.py
// CAMPAIGN_BEATS). The order entry carries the beat's name
// and objective so the HUD campaign-progress line can show
// them without asking another director; the trigger,
// mechanic, checkpoint and choice data stay with the owning
// director's table.
struct FEchoCampaignBeatSpec
{
\t// Beat id, e.g. "P01" / "B11" / "J13C.2" / "JE.9" — in
\t// campaign order, P -> E.
\tFName BeatId;

\t// Chapter id, e.g. "P" / "6" / "13c" / "E".
\tFName ChapterId;

\t// Beat name, e.g. "The Final Ripple".
\tFString Name;

\t// The objective text, as printed on screen.
\tFString Objective;
};

// One campaign chapter (game_state.py CHAPTERS + CHAPTER_MAP +
// DETOUR_ARRIVALS + the handoff methods). The 31 chapters in
// full order; the 25 direct-path chapters are the campaign
// order, the 6 detour chapters (6b, 6c, T4-T7) are the Trials
// detours the direct path skips.
struct FEchoCampaignChapterSpec
{
\t// Chapter id, e.g. "P" / "6b" / "13c" / "E".
\tFName ChapterId;

\t// Display name, e.g. "The Unveiling" (P) / "The Fire of
\t// '78" (6b) / "The Tether" (13b) — from the
\t// Docs/intro-plan.md beat map (intro), the trials
\t// director's names (trials), or the Docs/josh-arc-plan.md
\t// beat map (Josh). A descriptive label from those files,
\t// not a Hunter-approved title; flagged as such in
\t// Docs/cpp-campaign-director.md.
\tFString Name;

\t// Which chapter director owns this chapter's beats.
\tECampaignChapterOwner Owner = ECampaignChapterOwner::Intro;

\t// The trial id ("T1".."T7") for a Trials chapter, or
\t// NAME_None for an Intro / Hub chapter.
\tFName TrialId;

\t// The chapter's map (game_state.py CHAPTER_MAP), e.g.
\t// "L_Prologue_Gala" for P and E, "L_Josh_Riverside" for
\t// ch. 7. Ch. 2 spans two maps (R01 plays at home, R02/R03
\t// at the funeral) and ch. E's epilogue beats play on
\t// Riverside — the map here is the CHAPTER_MAP map, the one
\t// the chapter files under.
\tFName Map;

\t// The timeline state the chapter is SET in (CHAPTER_MAP),
\t// e.g. S0 for P, 1-6, S1 for ch. 7, S5 for ch. 18-19 + E.
\tETimelineState EntryState = ETimelineState::Invalid;

\t// The timeline state a Trials detour arrives in
\t// (DETOUR_ARRIVALS): S1b for ch. 7 (via T3B.12), S2a for
\t// ch. 11b (via T4B.7), S3a for ch. 13c (via T6B.7), S4
\t// for ch. 15 (via T7B.7). Invalid for every other chapter
\t// — the live state is the entry state there, never ahead.
\tETimelineState DetourEntryState = ETimelineState::Invalid;

\t// The beat whose completion marks the detour arrival
\t// (T3B.12 for ch. 7, T4B.7 for ch. 11b, T6B.7 for ch.
\t// 13c, T7B.7 for ch. 15), or NAME_None.
\tFName DetourBeat;

\t// The chapter's beats, in order (363 across the 31
\t// chapters: intro 33 + Trial 1 20 + Trials 2-7 149 +
\t// Josh 155 + epilogue 6). Ch. E is the Josh E beats
\t// (JE.1-JE.3) plus the epilogue walk (JE.4-JE.9) — the
\t// hub director's ch. E table ends at JE.3, this one does
\t// not.
\tTArray<FName> Beats;

\t// True for a detour chapter (6b, 6c, T4-T7): it is in the
\t// full CHAPTERS order but NOT in the campaign order.
\tbool bIsDetour = false;

\t// The next chapter in the full CHAPTERS order (via the
\t// detour: 6 -> 6b, 11 -> T4, 11b -> T5, 13b -> T6, 14 ->
\t// T7), or NAME_None for ch. E, where the campaign ends.
\tFName NextChapter;

\t// The next chapter on the direct path (campaign_walk.py
\t// CAMPAIGN_CHAPTERS order: 6 -> 7, 11 -> 11b, 11b -> 12,
\t// 13b -> 13c, 14 -> 15), or NAME_None for ch. E.
\tFName NextDirectChapter;

\t// The map the full-order transition lands on (the
\t// handoff's return map, or the next chapter's CHAPTER_MAP
\t// map for a plain activation). Ch. 6's is
\t// L_Trial2_Riverside1978 (the detour); its direct map is
\t// L_Hub_Lakemont.
\tFName NextMap;

\t// The map the direct-path transition lands on (the direct
\t// handoff's return map, or the next direct chapter's
\t// CHAPTER_MAP map for a plain activation).
\tFName DirectNextMap;

\t// The game_state.py handoff method that performs the
\t// full-order transition out of this chapter (e.g.
\t// "handoff_josh_to_trial4" for ch. 11), or NAME_None
\t// when the transition is a plain chapter activation (the
\t// intro / Josh / trials runtime's _advance_chapter).
\tFName HandoffMethod;

\t// The game_state.py handoff method for the direct-path
\t// transition (e.g. "handoff_trial1_to_s1" for ch. 6), or
\t// NAME_None when it is a plain chapter activation — or
\t// the same method as HandoffMethod when the two paths
\t// share the transition (5->6, 17->18, 19->E).
\tFName DirectHandoffMethod;

\t// The chapter's shift-trigger beat (e.g. "J07.5" for ch.
\t// 7, "B11" for ch. 6, "S04" for ch. 5, "J19.4" for ch.
\t// 19), or NAME_None for a chapter with no shift beat.
\tFName ShiftBeat;

\t// The shift beat's timeline move (from its trigger's
\t// ripple, or the handoff's to_state for B11): e.g.
\t// S1->S2 for J07.5. Invalid / Invalid when the shift
\t// beat carries no ripple (S04: the portal into Trial 1,
\t// the state stays S0 until B11; J19.4: the UNRESOLVED
\t// final ripple, design doc Q1 — no state move).
\tETimelineState RippleFrom = ETimelineState::Invalid;
\tETimelineState RippleTo = ETimelineState::Invalid;

\t// The state a direct-path chapter activation silently
\t// moves FROM (GAP-6): S2a for ch. 12 (entry S3), S3a for
\t// ch. 16 (entry S4). Invalid for every other chapter —
\t// the activation moves nothing there. The move has no
\t// ripple wave and no headache; the Trials detours T5 / T7
\t// DO play those moves as ripples.
\tETimelineState SilentEntryMoveFrom = ETimelineState::Invalid;

\t// The state the direct path arrives in before the entry
\t// move (S2a for ch. 12, S3a for ch. 16 — the arrive state
\t// of every other chapter is its entry state).
\tETimelineState ArriveState = ETimelineState::Invalid;

\t// The chapter's first beat ("P01" / "B01" / "J07.1" /
\t// "JE.1"), or NAME_None when the chapter has no beats
\t// (never for the 31).
\tFName GetArrivalBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats[0] : NAME_None;
\t}

\t// The chapter's last beat, or NAME_None.
\tFName GetCompletionBeatId() const
\t{
\t\treturn Beats.Num() > 0 ? Beats.Last() : NAME_None;
\t}

\t// True when the beat is in this chapter's chain.
\tbool HasBeat(FName BeatId) const
\t{
\t\treturn Beats.Contains(BeatId);
\t}
};

// Static access to the generated campaign table.
struct FEchoCampaignData
{
\t// All 31 chapters, keyed by chapter id.
\tstatic const TMap<FName, FEchoCampaignChapterSpec>& GetChapters();

\t// Chapter ids in full order (game_state.py CHAPTERS, 31 —
\t// detours included). The director's resume walk uses this
\t// order for the detour chapters and the campaign order for
\t// the direct path, never alphabetical.
\tstatic const TArray<FName>& GetChapterOrder();

\t// Chapter ids on the direct path (campaign_walk.py
\t// CAMPAIGN_CHAPTERS, 25 — P, 1-5, 6, 7-19, E, no detours).
\tstatic const TArray<FName>& GetCampaignChapterOrder();

\t// The 6 detour chapter ids (6b, 6c, T4-T7), in full order.
\tstatic const TArray<FName>& GetDetourChapterOrder();

\t// The 214-beat campaign order (campaign_walk.py
\t// CAMPAIGN_BEATS, P -> E), in order.
\tstatic const TArray<FEchoCampaignBeatSpec>& GetCampaignBeats();

\t// One chapter spec, or nullptr when the id is unknown.
\tstatic const FEchoCampaignChapterSpec* FindChapter(FName ChapterId);

\t// The chapter a beat belongs to, or nullptr when no
\t// chapter's chain holds that beat id.
\tstatic const FEchoCampaignChapterSpec* FindChapterForBeat(FName BeatId);

\t// One campaign-order beat, or nullptr when the id is not
\t// in the 214-beat order (a detour beat, a Rivers beat, an
\t// anchor / historic / quest beat).
\tstatic const FEchoCampaignBeatSpec* FindCampaignBeat(FName BeatId);

\t// The 0-based index of a beat in the 214-beat order, or -1
\t// when the id is not in the order.
\tstatic int32 GetCampaignBeatIndex(FName BeatId);

\t// True when the beat is in the 214-beat campaign order.
\tstatic bool IsCampaignBeat(FName BeatId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoCampaignChapterSpec> BuildChapters();
\tstatic TArray<FEchoCampaignBeatSpec> BuildCampaignBeats();
};
"""

    lines = []
    lines.append("// Campaign data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_campaign_data.py")
    lines.append("// Mirrors the Python directors: %d chapters, %d beats, %d campaign beats, %d shift beats, %d ripples, %d silent entry moves"
                 % (len(chapters), total_beats, len(order), len(_shift), len(_ripples), len(_walk_moves)))
    lines.append("// (campaign_walk.py CAMPAIGN_BEATS / CAMPAIGN_CHAPTERS,")
    lines.append("// game_state.py CHAPTERS / CHAPTER_MAP / DETOUR_ARRIVALS /")
    lines.append("// the handoff methods + constants, intro_beats.py /")
    lines.append("// trial1_beats.py / trials_beats.py / josh_beats.py /")
    lines.append("// epilogue.py for the beat tables, timeline.py ORDER,")
    lines.append("// state_diffs.py FULL_LADDER).")
    lines.append("")
    lines.append('#include "EchoCampaignData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoCampaignChapterSpec>& FEchoCampaignData::GetChapters()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoCampaignChapterSpec> Chapters = BuildChapters();")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoCampaignData::GetChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in GS.CHAPTERS:
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoCampaignData::GetCampaignChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in CW.CAMPAIGN_CHAPTERS:
        lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoCampaignData::GetDetourChapterOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for chapter in GS.CHAPTERS:
        if chapter in DETOUR_CHAPTERS:
            lines.append('\t\tFName(TEXT("%s")),' % chapter)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoCampaignBeatSpec>& FEchoCampaignData::GetCampaignBeats()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoCampaignBeatSpec> Beats = BuildCampaignBeats();")
    lines.append("\treturn Beats;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoCampaignChapterSpec* FEchoCampaignData::FindChapter(FName ChapterId)")
    lines.append("{")
    lines.append("\treturn GetChapters().Find(ChapterId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoCampaignChapterSpec* FEchoCampaignData::FindChapterForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoCampaignChapterSpec>& Pair : GetChapters())")
    lines.append("\t{")
    lines.append("\t\tif (Pair.Value.HasBeat(BeatId))")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Pair.Value;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoCampaignBeatSpec* FEchoCampaignData::FindCampaignBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoCampaignBeatSpec& Beat : GetCampaignBeats())")
    lines.append("\t{")
    lines.append("\t\tif (Beat.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Beat;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("int32 FEchoCampaignData::GetCampaignBeatIndex(FName BeatId)")
    lines.append("{")
    lines.append("\tconst TArray<FEchoCampaignBeatSpec>& Beats = GetCampaignBeats();")
    lines.append("\tfor (int32 Index = 0; Index < Beats.Num(); ++Index)")
    lines.append("\t{")
    lines.append("\t\tif (Beats[Index].BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn Index;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn -1;")
    lines.append("}")
    lines.append("")
    lines.append("bool FEchoCampaignData::IsCampaignBeat(FName BeatId)")
    lines.append("{")
    lines.append("\treturn GetCampaignBeatIndex(BeatId) >= 0;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoCampaignChapterSpec> FEchoCampaignData::BuildChapters()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoCampaignChapterSpec> Chapters;")
    for chapter in GS.CHAPTERS:
        spec = chapters[chapter]
        lines.append("\t{")
        lines.append("\t\tFEchoCampaignChapterSpec Chapter;")
        lines.append('\t\tChapter.ChapterId = FName(TEXT("%s"));' % chapter)
        lines.append('\t\tChapter.Name = FString(TEXT("%s"));' % cpp_escape(spec["name"]))
        lines.append("\t\tChapter.Owner = ECampaignChapterOwner::%s;" % spec["owner"])
        if spec["trial"]:
            lines.append('\t\tChapter.TrialId = FName(TEXT("%s"));' % spec["trial"])
        else:
            lines.append("\t\tChapter.TrialId = NAME_None;")
        lines.append('\t\tChapter.Map = FName(TEXT("%s"));' % spec["map"])
        lines.append("\t\tChapter.EntryState = %s;" % _state_literal(spec["entry"]))
        lines.append("\t\tChapter.DetourEntryState = %s;" % _state_literal(spec["detour_entry"]))
        if spec["detour_beat"]:
            lines.append('\t\tChapter.DetourBeat = FName(TEXT("%s"));' % spec["detour_beat"])
        else:
            lines.append("\t\tChapter.DetourBeat = NAME_None;")
        for _bid in spec["beats"]:
            lines.append('\t\tChapter.Beats.Add(FName(TEXT("%s")));' % _bid)
        lines.append("\t\tChapter.bIsDetour = %s;" % ("true" if spec["is_detour"] else "false"))
        if spec["next"]:
            lines.append('\t\tChapter.NextChapter = FName(TEXT("%s"));' % spec["next"])
        else:
            lines.append("\t\tChapter.NextChapter = NAME_None;")
        if spec["next_direct"]:
            lines.append('\t\tChapter.NextDirectChapter = FName(TEXT("%s"));' % spec["next_direct"])
        else:
            lines.append("\t\tChapter.NextDirectChapter = NAME_None;")
        if spec["next_map"]:
            lines.append('\t\tChapter.NextMap = FName(TEXT("%s"));' % spec["next_map"])
        else:
            lines.append("\t\tChapter.NextMap = NAME_None;")
        if spec["direct_next_map"]:
            lines.append('\t\tChapter.DirectNextMap = FName(TEXT("%s"));' % spec["direct_next_map"])
        else:
            lines.append("\t\tChapter.DirectNextMap = NAME_None;")
        if spec["handoff"]:
            lines.append('\t\tChapter.HandoffMethod = FName(TEXT("%s"));' % spec["handoff"])
        else:
            lines.append("\t\tChapter.HandoffMethod = NAME_None;")
        if spec["direct_handoff"]:
            lines.append('\t\tChapter.DirectHandoffMethod = FName(TEXT("%s"));' % spec["direct_handoff"])
        else:
            lines.append("\t\tChapter.DirectHandoffMethod = NAME_None;")
        if spec["shift_beat"]:
            lines.append('\t\tChapter.ShiftBeat = FName(TEXT("%s"));' % spec["shift_beat"])
        else:
            lines.append("\t\tChapter.ShiftBeat = NAME_None;")
        lines.append("\t\tChapter.RippleFrom = %s;" % _state_literal(spec["ripple_from"]))
        lines.append("\t\tChapter.RippleTo = %s;" % _state_literal(spec["ripple_to"]))
        lines.append("\t\tChapter.SilentEntryMoveFrom = %s;" % _state_literal(spec["silent_from"]))
        lines.append("\t\tChapter.ArriveState = %s;" % _state_literal(spec["arrive"]))
        lines.append('\t\tChapters.Add(Chapter.ChapterId, Chapter);')
        lines.append("\t}")
    lines.append("\treturn Chapters;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoCampaignBeatSpec> FEchoCampaignData::BuildCampaignBeats()")
    lines.append("{")
    lines.append("\tTArray<FEchoCampaignBeatSpec> Beats;")
    for entry in order:
        lines.append("\t{")
        lines.append("\t\tFEchoCampaignBeatSpec Beat;")
        lines.append('\t\tBeat.BeatId = FName(TEXT("%s"));' % entry["id"])
        lines.append('\t\tBeat.ChapterId = FName(TEXT("%s"));' % entry["chapter"])
        lines.append('\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(entry["name"]))
        lines.append('\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(entry["objective"]))
        lines.append("\t\tBeats.Add(Beat);")
        lines.append("\t}")
    lines.append("\treturn Beats;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoCampaignData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoCampaignData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_campaign_data: wrote %s and %s (%d chapters, %d beats, %d campaign beats, %d shift beats, %d ripples, %d silent entry moves)"
          % (header_path, source_path, len(chapters), total_beats,
             len(order), len(_shift), len(_ripples), len(_walk_moves)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
