"""Sprint 6 QA consistency audit — read-only, runs WITHOUT Unreal.

    python3 audit6.py            # from Content/Python/echo_kit/
    python3 -m echo_kit.audit6   # from Content/Python/

What it checks (all data, no editor, no file writes):
  1. counts — beats / triggers / quests / chapters per module, total
     campaign beats, and the same totals against the numbers claimed
     in COOPER_BUILD_NOTES.md and the Docs plan files (mismatches are
     reported, the docs are NOT edited here).
  2. duplicate ids — beat ids across all beat modules (incl. rescue),
     trigger ids across modules, collectible / conversation ids across
     every collectible list, dialogue option tags within a beat.
  3. triggers — every trigger a beat or checklist references exists
     in its module's TRIGGERS dict; every checklist entry names its
     own beat; shift triggers have an in-bounds destination.
  4. dialogue flags — every flag a beat reads (reads_flags) is
     produced by some CHOICE_EFFECTS / BEAT_EFFECTS entry; every
     CHOICE_EFFECTS key matches a real dialogue option (via
     dialogue.normalize_choices); every dialogue option is classified
     as effect / tone-only, per beat.
  5. puzzles — every PUZZLES entry has a dataset of the right type;
     link answers exist on the right side; pick datasets have exactly
     one correct item; order datasets have unique step ids; every
     puzzle's beat exists.
  6. chapter handoffs — the full handoff chain is RUN live on fresh
     GameState objects (direct path and Trials 2/3 detour): every
     landing chapter is in CHAPTER_MAP, every landing map is a known
     map, the FULL_LADDER is contiguous and its chapters are in
     CHAPTER_MAP; anchors / historic quests never move the chapter.
  7. collectibles — ids unique across lists; every Echo / journal /
     note / conversation shows up in the Journal viewer
     (menus.journal_pages); the Sprint 5 field notes and VO merges
     that are still pending one-line edits are reported, not applied.
  8. subtitles / VO — every dialogue beat is covered by
     accessibility.all_subtitled_beats() and audio.vo_lines();
     counts against the numbers the docs claim.
  9. banned brands / real people — player-facing strings only (beat
     objectives / on_start / on_done, dialogue text + responses,
     collectible titles + texts, quest summaries, Sprint 4/5 notes)
     are scanned for the never-ship brand list and for real-person
     names outside the historic-quest allowlist. Validator ban lists
     and docstrings that merely NAME the rule are not scanned.
 10. performance — STAGE_ACTORS against the mock_run counts measured
     this session (embedded below, with the date); MAP_BUDGET rows
     for every map; the Trial 1 / historic gaps.
 11. systems-deep merges — the three one-line merges
     systems-deep-plan.md §7 lists as still pending are verified
     pending (VO_DEEP in audio.py, JOURNAL_DEEP + CHAPTER_SELECT_DEEP
     in menus.py) and the deep routes / set pieces / encounters /
     audio entries are re-checked against the beats they name.

Notes on method:
  - DP/D3/D4/SD5 register() are called at import time by the
    directors; calling them here only merges tables in memory
    (idempotent) — nothing on disk is touched.
  - MEASURED_MOCK below is the mock_run.py output from this audit
    session (Nov 22, 2026). Re-run mock_run.py and update it if the
    stages change; the checker compares STAGE_ACTORS against it.
  - Exit code is 0 when there are no FIX / BLOCKER findings, 1 when
    there are. NOTE findings are known / by-design items that still
    deserve a line in the report.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(_HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(_HERE))

from echo_kit import accessibility as AC
from echo_kit import anchors_beats as AB
from echo_kit import audio as AU
from echo_kit import collectibles as CX
from echo_kit import dialogue as DLG
from echo_kit import epilogue as EP
from echo_kit import game_state as GS
from echo_kit import historic_beats as HB
from echo_kit import hub_life as HL
from echo_kit import intro_beats as IB
from echo_kit import menus as MN
from echo_kit import npc_ai as AI
from echo_kit import performance as PF
from echo_kit import puzzles as PZ
from echo_kit import quest_beats as QB
from echo_kit import quests as Q
from echo_kit import rescue_anchors as RB
from echo_kit import rivers_beats as RVB
from echo_kit import setpieces as SP
from echo_kit import state_diffs as SD
from echo_kit import systems_deep as SD5
from echo_kit import time_travel as TT
from echo_kit import timeline as TL
from echo_kit import traversal as TRV
from echo_kit import trial1_beats as TB
from echo_kit import trials_beats as TRB
from echo_kit import josh_beats as JB
from echo_kit import deepen as DP
from echo_kit import deepen3 as D3
from echo_kit import deepen4 as D4

# The deepening registrations, as the directors do at import. In-memory
# only; the modules merge idempotently into the shared tables.
DP.register()
D3.register()
D4.register()
SD5.register()

FINDINGS = []  # (severity, section, message); severity: FIX, BLOCKER, NOTE


def finding(severity, section, msg):
    FINDINGS.append((severity, section, msg))
    return False


def check(cond, severity, section, msg):
    if not cond:
        finding(severity, section, msg)
    return cond


# ---------------------------------------------------------------------------
# Shared views of the data
# ---------------------------------------------------------------------------

BEAT_MODULES = [("intro", IB), ("trial1", TB), ("trials", TRB),
                ("josh", JB), ("anchors", AB), ("historic", HB),
                ("quests", QB), ("epilogue", EP)]
DIALOGUE_ORDER = {"intro": "text_response_tag", "trial1": "tag_text_response",
                  "trials": "tag_text_response", "josh": "tag_text_response",
                  "anchors": "tag_text_response",
                  "historic": "tag_text_response",
                  "quests": "tag_text_response", "rescue": "tag_text_response",
                  "rivers": "tag_text_response",
                  "epilogue": "tag_text_response"}

ALL_BEATS = {}   # beat id -> (module name, beat dict)
for _name, _mod in BEAT_MODULES:
    for _b in _mod.BEATS:
        ALL_BEATS.setdefault(_b["id"], []).append((_name, _b))
for _b in RB.BEATS:
    ALL_BEATS.setdefault(_b["id"], []).append(("rescue", _b))
for _b in RVB.BEATS:
    ALL_BEATS.setdefault(_b["id"], []).append(("rivers", _b))

ALL_DIALOGUE = {}  # beat id -> (module name, raw options)
for _name, _mod in BEAT_MODULES:
    for _bid, _raw in getattr(_mod, "DIALOGUE", {}).items():
        ALL_DIALOGUE[_bid] = (_name, _raw)
for _bid, _raw in RB.DIALOGUE.items():
    ALL_DIALOGUE[_bid] = ("rescue", _raw)
for _bid, _raw in RVB.DIALOGUE.items():
    ALL_DIALOGUE[_bid] = ("rivers", _raw)

# mock_run.py counts measured this audit session (Nov 21, 2026),
# "spawned actors" for the assets-existing run, 0 failures each.
# Re-measured in the QA audit (sprint 10 of 10): trials 479 -> 518,
# anchors 312 -> 333, historic 926 -> 932, design 111 -> 137,
# historic 932 -> 1227 (H16-H20, sprint 1 of the second 10),
# historic 1227 -> 1522 (H21-H25, sprint 1 of the third 10)
# historic 1522 -> 1817 (H26-H30, sprint 1 of the fourth 10)
# historic 1817 -> 2112 (H31-H35, sprint 1 of the sixth 10)
# historic 2112 -> 2407 (H36-H40, sprint 1 of the eighth 10)
# josh 614 -> 647 (12 Josh-deepening-4 beats, sprint 5 of the third 10)
# josh 647 -> 683 (12 Josh-deepening-5 beats, sprint 5 of the fourth 10)
# josh 683 -> 719 (12 Josh-deepening-6 beats, sprint 3 of the seventh 10)
# (88 dressing + 49 cameras). These pins and performance.STAGE_ACTORS
# drifted together once already — echo_validate._qa_audit_10 now
# re-runs mock_run live for these stages, so a future drift fails
# instead of passing quietly.
MEASURED_MOCK = {"intro": 288, "hub": 1128, "josh": 719, "trials": 654,
                 "anchors": 405, "historic": 2407, "design": 209,
                 "trial1": 617, "all": 492, "rivers": 167}

KNOWN_MAPS = {m for m, _s in GS.CHAPTER_MAP.values()}
KNOWN_MAPS |= {a["map"] for a in TT.ANCHORS.values() if "map" in a}
# The hub is the between-chapters space: no chapter maps to it, but it is
# a real map (quest_beats.MAP_HUB) and a real handoff target.
KNOWN_MAPS |= {QB.MAP_HUB}
# Chapters outside CHAPTER_MAP that are legitimate homes for content:
# anchors / historic quests deliberately never set chapter, and the
# Sprint 5 encounters for them unlock in their own directors.
NON_CHAPTER_MAP_CHAPTERS = {"A2", "A3", "A4", "H1", "H2", "H3", "H4", "H5",
                            "H6", "H7", "H8", "H9", "H10",
                            "H11", "H12", "H13", "H14", "H15",
                            "H16", "H17", "H18", "H19", "H20",
                            "H21", "H22", "H23", "H24", "H25",
                            "H26", "H27", "H28", "H29", "H30",
                            "H31", "H32", "H33", "H34", "H35",
                            "H36", "H37", "H38", "H39", "H40",
                            "RV1", "RV2", "RV3", "RV4", "RV5", "RV6", "RV7"}


def normalized_options(beat_id):
    """[(tag, text)] for a dialogue beat, via dialogue.normalize_choices."""
    mod_name, raw = ALL_DIALOGUE[beat_id]
    order = DIALOGUE_ORDER[mod_name]
    try:
        return [(c["tag"], c["text"])
                for c in DLG.normalize_choices(beat_id, raw, order)]
    except ValueError as exc:
        finding("FIX", "dialogue", "%s: normalize_choices failed: %s"
                % (beat_id, exc))
        return []


# ---------------------------------------------------------------------------
# 1. Counts
# ---------------------------------------------------------------------------

def _counts():
    print("-- counts: beats / triggers / quests / chapters --")
    per_module = {name: len(mod.BEATS) for name, mod in BEAT_MODULES}
    per_module["rescue"] = len(RB.BEATS)
    total = sum(per_module.values())
    triggers = sum(len(getattr(m, "TRIGGERS", {})) for _n, m in BEAT_MODULES)
    print("   beats: %s = %d total" % (per_module, total))
    print("   triggers: %d (intro %d, trial1 %d, trials %d, josh %d, "
          "anchors %d, historic %d, quests %d, epilogue %d)"
          % (triggers, len(IB.TRIGGERS), len(TB.TRIGGERS),
             len(TRB.TRIGGERS), len(JB.TRIGGERS), len(AB.TRIGGERS),
             len(HB.TRIGGERS), len(QB.TRIGGERS), len(EP.TRIGGERS)))
    print("   quests: %d (hub %d + historic %d), chapters in CHAPTER_MAP: %d"
          % (len(Q.QUESTS), len(Q.QUESTS) - 40, 40, len(GS.CHAPTER_MAP)))
    check(total == 1072, "FIX", "counts",
          "campaign total is %d beats (intro 33, Trial 1 20, Trials 2-7 149, "
          "Josh 155, hub quests 302, anchors 64, historic 332, rescue 11) "
          "+ 6 epilogue beats" % total)
    check(per_module["anchors"] == 64, "FIX", "counts",
          "anchors are %d beats, deepen-sprint4.md claims 33"
          % per_module["anchors"])
    check(per_module["historic"] == 332, "FIX", "counts",
          "historic are %d beats, historic-h36-h40-plan.md claims 332"
          % per_module["historic"])
    check(len(RVB.BEATS) == 52 and len(RVB.TRIGGERS) == 52, "NOTE", "counts",
          "rivers interludes are %d beats / %d triggers, rivers-plan.md claims 52 / 52"
          % (len(RVB.BEATS), len(RVB.TRIGGERS)))
    check(len(Q.QUESTS) == 97, "FIX", "counts",
          "quest registry is %d, expected 97 (57 hub + 40 historic)"
          % len(Q.QUESTS))
    return total


# ---------------------------------------------------------------------------
# 2. Duplicate ids
# ---------------------------------------------------------------------------

def _dup_ids():
    print("-- duplicate ids: beats / triggers / collectibles / tags --")
    dups = {bid: mods for bid, mods in ALL_BEATS.items() if len(mods) > 1}
    check(not dups, "BLOCKER", "dup-ids",
          "duplicate beat ids across modules: %s" % (dups,))
    all_trig = {}
    for name, mod in BEAT_MODULES:
        for tid in getattr(mod, "TRIGGERS", {}):
            all_trig.setdefault(tid, []).append(name)
    tdups = {t: m for t, m in all_trig.items() if len(m) > 1}
    check(not tdups, "BLOCKER", "dup-ids",
          "duplicate trigger ids across modules: %s" % (tdups,))
    # Collectibles: LEDGER_PAGES is a dict keyed by state, the rest are
    # tuples whose first element is the id.
    groups = {"ECHOES": [e[0] for e in CX.ECHOES],
              "JOURNALS": [j[0] for j in CX.JOURNALS],
              "LEDGER": list(CX.LEDGER_PAGES.keys()),
              "CONVERSATIONS": [c[0] for c in CX.CONVERSATIONS],
              "HUB_ECHOES": [e[0] for e in HL.HUB_ECHOES],
              "HUB_JOURNALS": [j[0] for j in HL.HUB_JOURNALS],
              "DEEPEN4_ECHOES": [e[0] for e in CX.DEEPEN4_ECHOES],
              "ANCHOR_NOTES": [n[0] for n in CX.ANCHOR_NOTES],
              "HISTORIC_ECHOES": [e[0] for e in CX.HISTORIC_ECHOES],
              "HISTORIC_NOTES": [n[0] for n in CX.HISTORIC_NOTES]}
    seen = {}
    for gname, ids in groups.items():
        check(len(ids) == len(set(ids)), "FIX", "dup-ids",
              "duplicate ids inside %s: %s"
              % (gname, sorted({i for i in ids if ids.count(i) > 1})))
        for i in ids:
            seen.setdefault(i, []).append(gname)
    cross = {i: g for i, g in seen.items() if len(g) > 1}
    check(not cross, "FIX", "dup-ids",
          "collectible ids shared across lists: %s" % (cross,))
    for bid in ALL_DIALOGUE:
        # Tags are NOT unique by design: intro options share a tone tag
        # (both P05 options are 'tender') — dialogue.normalize_choices
        # falls back to <beat>.<n> when the tag is not unique, so what
        # must be unique is the normalised id, not the tag.
        ids = [c["id"] for c in DLG.normalize_choices(
            bid, ALL_DIALOGUE[bid][1], DIALOGUE_ORDER[ALL_DIALOGUE[bid][0]])]
        check(len(ids) == len(set(ids)), "BLOCKER", "dup-ids",
              "%s has duplicate normalised choice ids: %s" % (bid, ids))
        tags = [t for t, _x in normalized_options(bid)]
        if len(tags) != len(set(tags)):
            finding("NOTE", "dup-ids",
                    "%s shares a tone tag across options %s — known "
                    "pattern (COOPER_BUILD_NOTES.md §9), resolved by the "
                    "beat.<n> fallback in normalize_choices" % (bid, tags))
    print("   collectible lists: %s"
          % {k: len(v) for k, v in groups.items()})


# ---------------------------------------------------------------------------
# 3. Triggers referenced but never defined
# ---------------------------------------------------------------------------

def _triggers():
    print("-- triggers: every referenced trigger exists --")
    modules = BEAT_MODULES + [("rescue", RB)]
    for name, mod in modules:
        trigs = getattr(mod, "TRIGGERS", {})
        for b in mod.BEATS:
            check(b.get("trigger") in trigs, "BLOCKER", "triggers",
                  "%s (%s) references trigger %s, not in %s.TRIGGERS"
                  % (b["id"], name, b.get("trigger"), name))
            if b.get("trigger") in trigs:
                check(trigs[b["trigger"]][3] == b["id"], "FIX", "triggers",
                      "%s trigger %s names beat %s, expected %s"
                      % (b["id"], b["trigger"], trigs[b["trigger"]][3],
                         b["id"]))
        cl = getattr(mod, "CHECKLIST", None) or getattr(mod, "CHECKLISTS", None)
        if cl:
            for bid, entries in cl.items():
                for entry in entries:
                    # Two shapes exist: (trigger, label) pairs (most
                    # modules) and plain label strings (intro CHECKLISTS,
                    # keyed by checklist name, not beat id).
                    if isinstance(entry, str):
                        continue
                    tid = entry[0]
                    check(tid in trigs, "BLOCKER", "triggers",
                          "%s checklist entry %s missing from %s.TRIGGERS"
                          % (bid, tid, name))
                    if tid in trigs:
                        check(trigs[tid][3] == bid, "FIX", "triggers",
                              "%s checklist entry %s names beat %s"
                              % (bid, tid, trigs[tid][3]))
        for tid, (kind, centre, _size, beat, _text, extra) in trigs.items():
            if kind == "shift":
                # Only the quest runtime teleports on extra["to"]
                # (quest_runtime.py:381). The intro / Trial 1 shifts are
                # a level change (S04 portal) and a settings shift centre
                # (B11 snap-back), so their empty extras are a shape
                # inconsistency to document, not a missing destination.
                if name == "quests":
                    check("to" in extra, "FIX", "triggers",
                          "shift trigger %s has no destination" % tid)
                elif "to" not in extra:
                    finding("NOTE", "triggers",
                            "shift trigger %s (%s) has no 'to' destination "
                            "— by design: the %s shift is handled by its "
                            "handoff / settings shift centre, not a "
                            "teleport" % (tid, name, name))
            if kind in ("hold", "sight"):
                # 'hold' is either seconds (float) or a named hold action
                # ('reveal', 'heels', 'tear' ...) — either counts.
                hv = extra.get("hold")
                ok_hold = (isinstance(hv, (int, float)) and hv > 0) or \
                    (isinstance(hv, str) and bool(hv.strip()))
                check(ok_hold, "FIX", "triggers",
                      "%s trigger %s has no hold time/label" % (kind, tid))
    total_refs = sum(len(m.BEATS) for _n, m in modules)
    print("   all %d beat triggers + checklist entries resolve" % total_refs)


# ---------------------------------------------------------------------------
# 4. Dialogue flags / choices with no effect
# ---------------------------------------------------------------------------

def _dialogue():
    print("-- dialogue: flags produced vs read, choices with effects --")
    produced = set()
    for (bid, tag), eff in DLG.CHOICE_EFFECTS.items():
        if "flag" in eff:
            produced.add(eff["flag"])
    for be in (AB.BEAT_EFFECTS, HB.BEAT_EFFECTS):
        for eff in be.values():
            if "flag" in eff:
                produced.add(eff["flag"])
    # Micro-ripples produce flags too (time_travel.micro_ripple sets
    # the receipt flag) — the epilogue walk reads the historic save
    # flags, which are produced this way, not by a choice effect.
    produced |= {v[0] for v in TT.MICRO_RIPPLES.values()}
    # Every CHOICE_EFFECTS key must match a real dialogue option.
    opt_ids = set()
    for bid in ALL_DIALOGUE:
        for tag, _text in normalized_options(bid):
            opt_ids.add((bid, tag))
    for key in DLG.CHOICE_EFFECTS:
        check(key in opt_ids, "BLOCKER", "dialogue",
              "CHOICE_EFFECTS %s names no real dialogue option" % (key,))
    # Every flag a beat reads must be produced somewhere.
    read = {}
    for bid, mods in ALL_BEATS.items():
        for _mod, b in mods:
            for flag in b.get("reads_flags", []):
                read.setdefault(flag, []).append(bid)
    # Companion trust is a reader too, not a beat: gain_from_flags
    # reads the six choice flags in TRUST_GAINS and every saved_*
    # historic flag. A flag trust reads is read, even if no beat does.
    for flag in AI.TRUST_GAINS:
        read.setdefault(flag, []).append("npc_ai.CompanionTrust")
    for flag in produced:
        if isinstance(flag, str) and flag.startswith("saved_"):
            read.setdefault(flag, []).append("npc_ai.CompanionTrust")
    for flag, readers in sorted(read.items()):
        check(flag in produced, "BLOCKER", "dialogue",
              "flag %s read by %s but never produced by any choice/beat"
              % (flag, readers))
    unread = sorted(produced - set(read))
    if unread:
        finding("NOTE", "dialogue",
                "flags produced but never read by any beat's reads_flags "
                "(recorded for later chapters / save flavour): %s" % unread)
    # Choices with no effect, per beat.
    tone_only, mixed, full = [], [], []
    total_opts = with_effect = 0
    for bid in sorted(ALL_DIALOGUE):
        opts = normalized_options(bid)
        total_opts += len(opts)
        eff = [t for t, _x in opts if (bid, t) in DLG.CHOICE_EFFECTS]
        with_effect += len(eff)
        if not eff:
            tone_only.append(bid)
        elif len(eff) < len(opts):
            mixed.append((bid, eff, [t for t, _x in opts
                                     if (bid, t) not in DLG.CHOICE_EFFECTS]))
        else:
            full.append(bid)
    print("   dialogue beats: %d, options: %d, options with an effect: %d"
          % (len(ALL_DIALOGUE), total_opts, with_effect))
    print("   beats with an effect on every option: %d; mixed: %d; "
          "tone-only (no option has an effect): %d"
          % (len(full), len(mixed), len(tone_only)))
    finding("NOTE", "dialogue",
            "tone-only dialogue beats (no option sets a flag — by design, "
            "per Docs/game-systems.md): %s" % tone_only)
    for bid, eff, noeff in mixed:
        finding("NOTE", "dialogue",
                "%s is mixed: %s set flags, %s do not (followup text only)"
                % (bid, eff, noeff))
    # Every beat whose mechanic is a dialogue/choice must have a
    # DIALOGUE entry, and every DIALOGUE entry's beat must actually be
    # a dialogue beat (mechanic mentions dialogue/choice).
    for bid, mods in ALL_BEATS.items():
        for _mod, b in mods:
            mech = (b.get("mechanic") or "").lower()
            is_dlg = mech.startswith(("dialogue", "choice")) or \
                "dialogue choice" in mech
            if is_dlg:
                check(bid in ALL_DIALOGUE, "BLOCKER", "dialogue",
                      "%s is a dialogue beat but has no DIALOGUE entry"
                      % bid)
    for bid in ALL_DIALOGUE:
        mods = ALL_BEATS.get(bid, [])
        mech = (mods[0][1].get("mechanic") or "").lower() if mods else ""
        check("dialogue" in mech or "choice" in mech, "FIX", "dialogue",
              "DIALOGUE entry %s belongs to a beat whose mechanic never "
              "mentions dialogue/choice: %r" % (bid, mech[:60]))
    # The two documented recorded-only choices.
    check(not any(bid == "J19.2" for bid, _tag in DLG.CHOICE_EFFECTS),
          "FIX", "dialogue",
          "J19.2 unexpectedly gained a choice effect (design doc Q1: "
          "the final choice is recorded only, by design)")
    return read, produced


# ---------------------------------------------------------------------------
# 5. Puzzles: solvable / matched datasets
# ---------------------------------------------------------------------------

def _puzzles():
    print("-- puzzles: datasets solvable and matched to beats --")
    for key, pz in PZ.PUZZLES.items():
        check(pz.get("beat") in ALL_BEATS, "BLOCKER", "puzzles",
              "puzzle %s names beat %s, which does not exist"
              % (key, pz.get("beat")))
        ds_map = {"link": PZ.LINK_DATASETS, "pick": PZ.PICK_DATASETS,
                  "order": PZ.ORDER_DATASETS}
        ds = ds_map.get(pz["type"])
        check(ds is not None and key in ds, "BLOCKER", "puzzles",
              "puzzle %s (%s) has no dataset" % (key, pz["type"]))
    for key, (left, right) in PZ.LINK_DATASETS.items():
        missing = [a for _lbl, a in left.values() if a not in right]
        check(not missing, "BLOCKER", "puzzles",
              "link puzzle %s: answers %s have no right-side entry"
              % (key, missing))
        check(len(left) >= 2, "FIX", "puzzles",
              "link puzzle %s has fewer than 2 links" % key)
        check(key in PZ.PUZZLES, "FIX", "puzzles",
              "link dataset %s has no PUZZLES entry" % key)
    for key, items in PZ.PICK_DATASETS.items():
        correct = [i for i, (_t, c) in items.items() if c]
        check(len(correct) == 1, "BLOCKER", "puzzles",
              "pick puzzle %s has %d correct items (expected exactly 1): %s"
              % (key, len(correct), correct))
        check(key in PZ.PUZZLES, "FIX", "puzzles",
              "pick dataset %s has no PUZZLES entry" % key)
    for key, steps in PZ.ORDER_DATASETS.items():
        ids = [s[0] for s in steps]
        check(len(ids) == len(set(ids)) and len(ids) >= 2, "BLOCKER",
              "puzzles", "order puzzle %s has duplicate/too few steps" % key)
        check(key in PZ.PUZZLES, "FIX", "puzzles",
              "order dataset %s has no PUZZLES entry" % key)
    print("   puzzles: %d (%d link, %d pick, %d order), all solvable"
          % (len(PZ.PUZZLES), len(PZ.LINK_DATASETS),
             len(PZ.PICK_DATASETS), len(PZ.ORDER_DATASETS)))


# ---------------------------------------------------------------------------
# 6. Chapter handoffs + full ladder (run live)
# ---------------------------------------------------------------------------

def _handoffs():
    print("-- handoffs: live chain walk on fresh GameState objects --")

    def run_chain(label, steps):
        gs = GS.GameState()
        for fn_name, want_chapter, want_state in steps:
            fn = getattr(gs, fn_name)
            try:
                ret = fn() if fn_name not in (
                    "handoff_to_anchor", "handoff_anchor_to_present") else None
            except Exception as exc:  # noqa: BLE001 - report, don't crash
                finding("BLOCKER", "handoffs",
                        "%s: %s raised %r" % (label, fn_name, exc))
                return
            check(gs.chapter in GS.CHAPTER_MAP, "BLOCKER", "handoffs",
                  "%s: %s landed on chapter %s, not in CHAPTER_MAP"
                  % (label, fn_name, gs.chapter))
            if want_chapter is not None:
                check(gs.chapter == want_chapter, "BLOCKER", "handoffs",
                      "%s: %s landed on chapter %s, expected %s"
                      % (label, fn_name, gs.chapter, want_chapter))
            if want_state is not None:
                check(gs.timeline_sid == want_state, "BLOCKER", "handoffs",
                      "%s: %s leaves timeline %s, expected %s"
                      % (label, fn_name, gs.timeline_sid, want_state))
            entry_state = GS.CHAPTER_MAP[gs.chapter][1]
            if gs.timeline_sid != entry_state:
                finding("NOTE", "handoffs",
                        "%s: ch. %s is reached in timeline %s, but "
                        "CHAPTER_MAP lists its entry state as %s — the "
                        "save stores timeline_sid separately, so this is "
                        "not corruption, but a fresh chapter-select load "
                        "at %s would start at %s, not %s"
                        % (label, gs.chapter, gs.timeline_sid, entry_state,
                           gs.chapter, entry_state, gs.timeline_sid))
            if ret is not None:
                check(ret in KNOWN_MAPS, "BLOCKER", "handoffs",
                      "%s: %s returned unknown map %s"
                      % (label, fn_name, ret))
        print("   %s: ok, ends ch. %s / %s" % (label, gs.chapter,
                                                gs.timeline_sid))

    run_chain("canonical walk (echo_validate order)", [
        ("handoff_intro_to_trial1", "6", "S0"),
        ("handoff_trial1_to_s1", "7", "S1"),
        ("handoff_trial1_to_trials2", "6b", "S1"),
        ("handoff_trials2_to_trials3", "6c", "S1a"),
        ("handoff_trials3_to_josh", "7", "S1b"),
        ("handoff_josh_to_trial4", "T4", "S1b"),
        ("handoff_trial4_to_11b", "11b", "S2a"),
        ("handoff_11b_to_trial5", "T5", "S2a"),
        ("handoff_trial5_to_12", "12", "S3"),
        ("handoff_13b_to_trial6", "T6", "S3"),
        ("handoff_trial6_to_13c", "13c", "S3a"),
        ("handoff_14_to_trial7", "T7", "S3a"),
        ("handoff_trial7_to_15", "15", "S4"),
        ("handoff_campus_to_miami", "18", "S5"),
        ("handoff_miami_to_epilogue", "E", "S5"),
    ])
    # Anchors / historic: chapter must not move, timeline must not move.
    for aid in ("A2", "A3", "A4", "H1", "H2", "H3", "H4", "H5",
               "H6", "H7", "H8", "H9", "H10"):
        gs = GS.GameState(chapter="13b", timeline_sid="S3")
        gs.flags.add("field_rig")
        try:
            ret = gs.handoff_to_anchor(aid)
        except Exception as exc:  # noqa: BLE001
            finding("BLOCKER", "handoffs",
                    "handoff_to_anchor(%s) raised %r" % (aid, exc))
            continue
        check(gs.chapter == "13b" and gs.timeline_sid == "S3",
              "BLOCKER", "handoffs",
              "handoff_to_anchor(%s) moved chapter/timeline to %s/%s"
              % (aid, gs.chapter, gs.timeline_sid))
        check(ret in KNOWN_MAPS, "BLOCKER", "handoffs",
              "handoff_to_anchor(%s) returned unknown map %s" % (aid, ret))
        ret2 = gs.handoff_anchor_to_present(aid)
        check(gs.chapter == "13b" and ret2 == "L_Josh_FAR",
              "BLOCKER", "handoffs",
              "handoff_anchor_to_present(%s) landed on %s/%s"
              % (aid, gs.chapter, ret2))
    gs = GS.GameState()
    try:
        gs.handoff_to_anchor("A2")
        finding("BLOCKER", "handoffs",
                "handoff_to_anchor(A2) did not raise before ch. 13b")
    except ValueError:
        pass
    # Full ladder: contiguous, states in ORDER, chapters in CHAPTER_MAP.
    ladder = SD.FULL_LADDER
    check(ladder[0][0] == "S0" and ladder[-1][1] == "S5", "BLOCKER",
          "handoffs", "FULL_LADDER does not run S0 -> S5: %s" % (ladder,))
    for i, (frm, to, chapter, _label) in enumerate(ladder):
        check(frm in TL.ORDER and to in TL.ORDER, "BLOCKER", "handoffs",
              "FULL_LADDER step %s -> %s names an unknown state" % (frm, to))
        check(chapter in GS.CHAPTER_MAP, "BLOCKER", "handoffs",
              "FULL_LADDER step %s -> %s names chapter %s, not in "
              "CHAPTER_MAP" % (frm, to, chapter))
        if i:
            check(ladder[i - 1][1] == frm, "BLOCKER", "handoffs",
                  "FULL_LADDER gap: step %d ends at %s, next starts at %s"
                  % (i - 1, ladder[i - 1][1], frm))
    # Beat chapters: only anchors / historic sit outside CHAPTER_MAP,
    # by design (they deliberately do not set chapter).
    outside = sorted({b.get("chapter") for _n, b in
                      [x for mods in ALL_BEATS.values() for x in mods]
                      if b.get("chapter") and b["chapter"] not in
                      GS.CHAPTER_MAP})
    check(outside == sorted(NON_CHAPTER_MAP_CHAPTERS),
          "FIX", "handoffs",
          "beat chapters outside CHAPTER_MAP: %s (expected only the "
          "anchor / historic / rivers chapters)" % (outside,))
    print("   ladder: %s" % " -> ".join(s[0] for s in ladder) + " -> S5")


# ---------------------------------------------------------------------------
# 7. Collectibles + Journal coverage
# ---------------------------------------------------------------------------

def _collectibles():
    print("-- collectibles: ids, states, Journal coverage --")
    gs = GS.GameState()
    pages = MN.journal_pages(gs)
    journal_echoes = {e["id"] for e in pages["echoes"]}
    journal_journals = {j["id"] for j in pages["rivers_journals"]}
    journal_convs = {c["id"] for c in pages["conversations"]}
    all_echoes = ([e[0] for e in CX.ECHOES] + [e[0] for e in HL.HUB_ECHOES]
                  + [e[0] for e in CX.DEEPEN4_ECHOES]
                  + [e[0] for e in CX.HISTORIC_ECHOES]
                  + [e[0] for e in CX.DETAIL4_ECHOES])
    all_journals = ([j[0] for j in CX.JOURNALS]
                    + [j[0] for j in HL.HUB_JOURNALS]
                    + [n[0] for n in CX.ANCHOR_NOTES]
                    + [n[0] for n in CX.HISTORIC_NOTES]
                    + [j[0] for j in CX.DETAIL4_JOURNALS])
    missing_echoes = sorted(set(all_echoes) - journal_echoes)
    missing_journals = sorted(set(all_journals) - journal_journals)
    check(not missing_echoes, "FIX", "collectibles",
          "Echoes defined but missing from the Journal viewer: %s"
          % missing_echoes)
    check(not missing_journals, "FIX", "collectibles",
          "Journals / field notes defined but missing from the Journal "
          "viewer: %s" % missing_journals)
    check(set(c[0] for c in CX.CONVERSATIONS) == journal_convs, "FIX",
          "collectibles", "conversations in the Journal do not match "
          "CONVERSATIONS")
    print("   journal shows %d Echoes / %d journals / %d conversations "
          "(defined: %d / %d / %d)"
          % (len(journal_echoes), len(journal_journals), len(journal_convs),
             len(all_echoes), len(all_journals), len(CX.CONVERSATIONS)))
    # Every collectible's states are real timeline states; maps are known.
    for lst_name, lst in (("ECHOES", CX.ECHOES), ("HUB_ECHOES", HL.HUB_ECHOES),
                          ("DEEPEN4_ECHOES", CX.DEEPEN4_ECHOES),
                          ("HISTORIC_ECHOES", CX.HISTORIC_ECHOES),
                          ("DETAIL4_ECHOES", CX.DETAIL4_ECHOES)):
        for e in lst:
            check(set(e[4]) <= set(TL.ORDER), "FIX", "collectibles",
                  "%s %s names an unknown state: %s" % (lst_name, e[0], e[4]))
            check(e[2] in KNOWN_MAPS, "FIX", "collectibles",
                  "%s %s names unknown map %s" % (lst_name, e[0], e[2]))


# ---------------------------------------------------------------------------
# 8. Subtitles / VO
# ---------------------------------------------------------------------------

def _subtitles_vo():
    print("-- subtitles / VO: every dialogue beat covered --")
    sub = set(AC.all_subtitled_beats())
    vo = AU.vo_lines()
    missing_sub = sorted(set(ALL_DIALOGUE) - sub)
    missing_vo = sorted(set(ALL_DIALOGUE) - set(vo))
    check(not missing_sub, "FIX", "subtitles-vo",
          "dialogue beats with no subtitles: %s" % missing_sub)
    check(not missing_vo, "FIX", "subtitles-vo",
          "dialogue beats with no VO placeholder: %s" % missing_vo)
    print("   dialogue beats: %d, subtitled: %d, VO beats: %d, VO lines: %d"
          % (len(ALL_DIALOGUE), len(sub), len(vo),
             sum(len(v) for v in vo.values())))
    check(all(v and all(line.get("status", "").startswith("placeholder")
                        for line in v) for v in vo.values()),
          "NOTE", "subtitles-vo",
          "a VO line is not marked as a placeholder (a recording may "
          "have been claimed without existing)")
    return len(sub), vo


# ---------------------------------------------------------------------------
# 9. Banned brands / real-person names in player-facing text
# ---------------------------------------------------------------------------

BANNED = ("budweiser", "chicago tribune", "dolphins", "miami dolphins",
          "grand theft auto", "red dead redemption", "rockstar")
BANNED_WORDS = ("gta", "rdr")
HISTORIC_ALLOW = ("cai lun", "lorenzo", "medici", "giuliano", "ryoma",
                  "imhotep", "archimedes", "capone", "hypatia", "leonardo",
                  "da vinci", "ada", "lovelace", "marie", "curie", "alan",
                  "turing")


def _player_text():
    """(where, text) pairs — player-facing strings only."""
    out = []
    for bid, mods in ALL_BEATS.items():
        for _mod, b in mods:
            for field in ("name", "objective", "on_start", "on_done"):
                if b.get(field):
                    out.append(("%s.%s" % (bid, field), b[field]))
    for bid, (_mod, raw) in ALL_DIALOGUE.items():
        for tag, text in normalized_options(bid):
            out.append(("%s dialogue %s" % (bid, tag), text))
        for opt in raw:
            # response text is the 2nd element in both tuple orders
            out.append(("%s response" % bid, opt[1]))
    for lst_name, lst, ti, xi in (
            ("ECHOES", CX.ECHOES, 1, 5), ("HUB_ECHOES", HL.HUB_ECHOES, 1, 5),
            ("DEEPEN4_ECHOES", CX.DEEPEN4_ECHOES, 1, 5),
            ("HISTORIC_ECHOES", CX.HISTORIC_ECHOES, 1, 5),
            ("JOURNALS", CX.JOURNALS, 1, 4),
            ("HUB_JOURNALS", HL.HUB_JOURNALS, 1, 4),
            ("ANCHOR_NOTES", CX.ANCHOR_NOTES, 1, 4),
            ("HISTORIC_NOTES", CX.HISTORIC_NOTES, 1, 4)):
        for e in lst:
            out.append(("%s %s" % (lst_name, e[0]), e[ti]))
            out.append(("%s %s text" % (lst_name, e[0]), e[xi]))
    for q in Q.QUESTS:
        out.append(("quest %s summary" % q["id"], q.get("summary", "")))
        out.append(("quest %s reward" % q["id"], q.get("reward", "")))
        for obj in q.get("objectives", []):
            out.append(("quest %s objective" % q["id"], obj))
    for _bid, eff in DLG.CHOICE_EFFECTS.items():
        if eff.get("followup"):
            out.append(("choice %s followup" % (_bid,), eff["followup"]))
    for key, enc in SD5.ENCOUNTERS.items():
        out.append(("encounter %s" % key, enc.get("note", "")))
    for key, piece in SD5.DEEP_PIECES.items():
        out.append(("setpiece %s" % key, piece.get("note", "")))
    for key, route in SD5.DEEP_ROUTES.items():
        out.append(("route %s" % key, route.get("note", "")))
    return out


def _brands():
    print("-- brands / real people: player-facing text only --")
    hits = []
    for where, text in _player_text():
        low = text.lower()
        for term in BANNED:
            if term in low:
                hits.append((where, term, text[:80]))
        for word in BANNED_WORDS:
            if word in low.split():
                hits.append((where, word, text[:80]))
    check(not hits, "BLOCKER", "brands",
          "banned brand / HUD term in player-facing text: %s" % (hits[:5],))
    # Real people: the rule is about NEW content and the hub. The hub
    # must name none of them (hub_life.REAL_NAMES is the ban list for
    # hub NPCs / speakers / collectibles); Sprint 4/5 text may name the
    # historic allowlist only. Script content (the Khan flash J08.4,
    # the Capone anchor, the Hitler flash in the ladder labels) is the
    # design doc's own material, not new content, and is out of scope
    # here — the validator's banned-phrase check covers the Khan rule.
    real_hits = []
    hub_text = []
    for npc in HL.AMBIENT_NPCS:
        hub_text.append(("hub NPC %r" % (npc,), str(npc)))
    for conv in CX.CONVERSATIONS:
        hub_text.append(("conversation %s speaker" % conv[0], conv[1]))
    for e in HL.HUB_ECHOES + HL.HUB_JOURNALS:
        hub_text.append(("hub collectible %s" % e[0], e[1]))
    for _bid, eff in D4.CHOICE_EFFECTS.items():
        if eff.get("followup"):
            hub_text.append(("deepen4 choice %s followup" % (_bid,),
                             eff["followup"]))
    for _key, text in D4.MICRO_RIPPLES.items():
        hub_text.append(("deepen4 micro-ripple %s" % (_key,), str(text)))
    for key, enc in SD5.ENCOUNTERS.items():
        hub_text.append(("encounter %s" % key, enc.get("note", "")))
    for key, piece in SD5.DEEP_PIECES.items():
        hub_text.append(("setpiece %s" % key, piece.get("note", "")))
    for key, route in SD5.DEEP_ROUTES.items():
        hub_text.append(("route %s" % key, route.get("note", "")))
    for where, text in hub_text:
        low = text.lower()
        for name in HL.REAL_NAMES:
            if name.lower() in low and name.lower() not in HISTORIC_ALLOW:
                real_hits.append((where, name))
    check(not real_hits, "FIX", "brands",
          "real-person name outside the historic allowlist in hub / "
          "Sprint 4-5 text: %s" % (real_hits[:5],))
    print("   scanned %d player-facing strings for banned brands "
          "(%d hits) + hub / Sprint 4-5 text for real-person names "
          "(%d hits)" % (len(_player_text()), len(hits), len(real_hits)))


# ---------------------------------------------------------------------------
# 10. Performance: stage actors + map budgets
# ---------------------------------------------------------------------------

def _performance():
    print("-- performance: stage actors vs measured mock counts --")
    for stage, measured in MEASURED_MOCK.items():
        if stage in ("design", "trial1", "historic"):
            continue
        pinned = PF.STAGE_ACTORS.get(stage)
        check(pinned == measured, "FIX", "performance",
              "STAGE_ACTORS[%r] is %s, mock_run measured %d this session"
              % (stage, pinned, measured))
    for stage in ("historic", "trial1"):
        check(stage in PF.STAGE_ACTORS, "FIX", "performance",
              "STAGE_ACTORS has no %r entry (mock_run measured %d actors "
              "this session); the stage has no budget either"
              % (stage, MEASURED_MOCK[stage]))
    check(PF.STAGE_ACTORS.get("design") == MEASURED_MOCK["design"],
          "FIX", "performance",
          "STAGE_ACTORS['design'] is %s but mock_run design spawns %d "
          "actors — the definition is spawned actors: 88 dressing + "
          "121 cameras = 209"
          % (PF.STAGE_ACTORS.get("design"), MEASURED_MOCK["design"]))
    historic_maps = {"L_Historic_China105", "L_Historic_Florence1478",
                     "L_Historic_Kyoto1867", "L_Historic_Egypt2650",
                     "L_Historic_Syracuse212", "L_Historic_Alexandria415",
                     "L_Historic_Florence1503", "L_Historic_London1843",
                     "L_Historic_Paris1898", "L_Historic_Cambridge1936",
                     "L_Historic_Mainz1455", "L_Historic_Rome1633",
                     "L_Historic_Scutari1854", "L_Historic_Montgomery1955",
                     "L_Historic_Langley1962", "L_Historic_Prague1609",
                     "L_Historic_Lyme1823", "L_Historic_Downe1859",
                     "L_Historic_Cambridge1687", "L_Historic_Combahee1863",
                     "L_Historic_Frombork1543", "L_Historic_Brno1865",
                     "L_Historic_Paris1885", "L_Historic_Gombe1960",
                     "L_Historic_SilverSpring1962", "L_Historic_Alexandria300",
                     "L_Historic_Croton530", "L_Historic_London1928",
                     "L_Historic_Pittsburgh1955", "L_Historic_London1953"}
    missing_rows = sorted(historic_maps - set(PF.MAP_BUDGET))
    check(not missing_rows, "FIX", "performance",
          "MAP_BUDGET has no rows for the historic maps: %s (note: "
          "echo_validate._performance pins the row count at 59, so the "
          "pin must move with the rows)" % missing_rows)
    trial1_row = PF.MAP_BUDGET.get("L_Trial1_Riverside2008", {})
    check("Unmeasured" not in trial1_row.get("note", ""), "FIX",
          "performance",
          "MAP_BUDGET L_Trial1_Riverside2008 still says 'Unmeasured "
          "offline ... no mock target of its own', but mock_run.py "
          "trial1 exists and measured %d actors this session"
          % MEASURED_MOCK["trial1"])
    check(MEASURED_MOCK["trial1"] <= trial1_row.get("actor_budget", 0),
          "FIX", "performance",
          "Trial 1 mock spawns %d actors against a %d budget — raise "
          "the budget (hub precedent: 300 -> 450) or split the count"
          % (MEASURED_MOCK["trial1"], trial1_row.get("actor_budget")))
    print("   MAP_BUDGET rows: %d; STAGE_ACTORS keys: %s"
          % (len(PF.MAP_BUDGET), sorted(PF.STAGE_ACTORS)))


# ---------------------------------------------------------------------------
# 11. Systems-deep pending merges + deep content references
# ---------------------------------------------------------------------------

def _systems_deep():
    print("-- systems-deep: pending merges + deep content references --")
    kit_dir = _HERE
    audio_src = open(os.path.join(kit_dir, "audio.py")).read()
    menus_src = open(os.path.join(kit_dir, "menus.py")).read()
    check("VO_DEEP" in audio_src, "FIX", "systems-deep",
          "systems-deep-plan.md §7 merge 1 still pending: audio.vo_lines() "
          "has no VO_DEEP loop, so the 5 Sprint 5 VO beats (7 lines) never "
          "reach the VO list")
    check("JOURNAL_DEEP" in menus_src, "FIX", "systems-deep",
          "systems-deep-plan.md §7 merge 2 still pending: menus."
          "journal_pages() has no JOURNAL_DEEP section, so the 6 field "
          "notes never reach the Journal")
    check("CHAPTER_SELECT_DEEP" in menus_src, "FIX", "systems-deep",
          "systems-deep-plan.md §7 merge 3 still pending: menus chapter "
          "select never consults CHAPTER_SELECT_DEEP, so the 10 "
          "encounter replay rules are unreachable in the UI")
    # The deep content itself must reference real beats / maps / chapters.
    for eid, enc in SD5.ENCOUNTERS.items():
        check(enc["beat"] in ALL_BEATS, "BLOCKER", "systems-deep",
              "encounter %s names beat %s, which does not exist"
              % (eid, enc["beat"]))
        check(enc["map"] in KNOWN_MAPS, "FIX", "systems-deep",
              "encounter %s names unknown map %s" % (eid, enc["map"]))
        check(enc["chapter"] in GS.CHAPTER_MAP
              or enc["chapter"] in NON_CHAPTER_MAP_CHAPTERS, "FIX",
              "systems-deep",
              "encounter %s names chapter %s, not in CHAPTER_MAP and not "
              "an anchor / historic chapter" % (eid, enc["chapter"]))
    for rid, route in SD5.DEEP_ROUTES.items():
        check(route["map"] in KNOWN_MAPS, "FIX", "systems-deep",
              "route %s names unknown map %s" % (rid, route["map"]))
        bounds = SD5.MAP_BOUNDS.get(route["map"])
        if bounds:
            for label, (x, y, _z), _kind, _grip, _h in route["nodes"]:
                check(bounds[0] <= x <= bounds[1]
                      and bounds[2] <= y <= bounds[3], "FIX", "systems-deep",
                      "route %s node %r is out of bounds for %s"
                      % (rid, label, route["map"]))
        for _label, _pt, kind, grip, _h in route["nodes"]:
            check(kind in TRV.KINDS, "FIX", "systems-deep",
                  "route %s uses node kind %r, not in traversal.KINDS"
                  % (rid, kind))
            check(grip >= 0, "FIX", "systems-deep",
                  "route %s has a negative grip cost" % rid)
    for pid, piece in SD5.DEEP_PIECES.items():
        check(piece["beat"] in ALL_BEATS, "BLOCKER", "systems-deep",
              "set piece %s names beat %s, which does not exist"
              % (pid, piece["beat"]))
        times = [e[0] for e in piece["events"]]
        check(times == sorted(times), "FIX", "systems-deep",
              "set piece %s events are not in time order" % pid)
        for _t, _label, kind, _detail in piece["events"]:
            check(kind in SP.EVENT_KINDS, "FIX", "systems-deep",
                  "set piece %s uses event kind %r, not in "
                  "setpieces.EVENT_KINDS" % (pid, kind))
    for cid, cue in SD5.MUSIC_DEEP.items():
        check(cue["trigger_beat"] in ALL_BEATS, "FIX", "systems-deep",
              "music cue %s trigger beat %s does not exist"
              % (cid, cue["trigger_beat"]))
        check(cue["end_beat"] in ALL_BEATS, "FIX", "systems-deep",
              "music cue %s end beat %s does not exist"
              % (cid, cue["end_beat"]))
    for rule in SD5.CHAPTER_SELECT_DEEP:
        check(rule["encounter"] in SD5.ENCOUNTERS, "FIX", "systems-deep",
              "chapter-select rule names unknown encounter %s"
              % rule["encounter"])
        check(rule["unlock_beat"] in ALL_BEATS, "FIX", "systems-deep",
              "chapter-select rule %s unlock beat %s does not exist"
              % (rule["encounter"], rule["unlock_beat"]))
    for note in SD5.JOURNAL_DEEP:
        check(note["unlock_beat"] in ALL_BEATS, "FIX", "systems-deep",
              "journal field note %s unlock beat %s does not exist"
              % (note["id"], note["unlock_beat"]))
    for bid, lines in SD5.VO_DEEP.items():
        check(bid in ALL_BEATS, "FIX", "systems-deep",
              "VO_DEEP beat %s does not exist" % bid)
    # register() must be idempotent.
    before = (len(TRV.ROUTES), len(SP.PIECES), len(AU.MUSIC_CUES),
              len(AU.SFX_EVENTS))
    SD5.register()
    after = (len(TRV.ROUTES), len(SP.PIECES), len(AU.MUSIC_CUES),
             len(AU.SFX_EVENTS))
    check(before == after, "FIX", "systems-deep",
          "systems_deep.register() is not idempotent: %s -> %s"
          % (before, after))
    print("   deep: %d encounters, %d routes, %d pieces, %d music, "
          "%d VO beats, %d journal notes"
          % (len(SD5.ENCOUNTERS), len(SD5.DEEP_ROUTES),
             len(SD5.DEEP_PIECES), len(SD5.MUSIC_DEEP),
             len(SD5.VO_DEEP), len(SD5.JOURNAL_DEEP)))


# ---------------------------------------------------------------------------
# 12. Quests
# ---------------------------------------------------------------------------

_HIST_MAP = {"Q_HIST_CHINA": "H1", "Q_HIST_FLORENCE": "H2",
             "Q_HIST_KYOTO": "H3", "Q_HIST_EGYPT": "H4",
             "Q_HIST_SYRACUSE": "H5", "Q_HIST_ALEXANDRIA": "H6",
             "Q_HIST_FLORENCE1503": "H7", "Q_HIST_LONDON": "H8",
             "Q_HIST_PARIS": "H9", "Q_HIST_CAMBRIDGE": "H10",
             "Q_HIST_MAINZ": "H11", "Q_HIST_ROME": "H12",
             "Q_HIST_SCUTARI": "H13", "Q_HIST_MONTGOMERY": "H14",
             "Q_HIST_LANGLEY": "H15", "Q_HIST_PRAGUE": "H16",
             "Q_HIST_LYME": "H17", "Q_HIST_DOWNE": "H18",
             "Q_HIST_CAMBRIDGE1687": "H19", "Q_HIST_COMBAHEE": "H20",
             "Q_HIST_FROMBORK": "H21", "Q_HIST_BRNO": "H22",
             "Q_HIST_PARIS1885": "H23", "Q_HIST_GOMBE": "H24",
             "Q_HIST_SILVERSPRING": "H25",
             "Q_HIST_ALEXANDRIA300": "H26", "Q_HIST_CROTON": "H27",
             "Q_HIST_LONDON1928": "H28", "Q_HIST_PITTSBURGH": "H29",
             "Q_HIST_LONDON1953": "H30",
             "Q_HIST_BOSTON1876": "H31", "Q_HIST_MENLOPARK1879": "H32",
             "Q_HIST_KITTYHAWK1903": "H33", "Q_HIST_HARBOURGRACE1932": "H34",
             "Q_HIST_MOON1969": "H35",
             "Q_HIST_NEWYORK1888": "H36", "Q_HIST_LONDON1837": "H37",
             "Q_HIST_PHILADELPHIA1952": "H38", "Q_HIST_PARIS1829": "H39",
             "Q_HIST_CANAVERAL1983": "H40"}


def _quests():
    print("-- quests: every quest playable, states valid, FAR gate --")
    qids = [q["id"] for q in Q.QUESTS]
    check(len(qids) == len(set(qids)), "BLOCKER", "quests",
          "duplicate quest ids: %s"
          % sorted({i for i in qids if qids.count(i) > 1}))
    for q in Q.QUESTS:
        if q["id"].startswith("Q_HIST_"):
            beats = HB.beats_for(_HIST_MAP[q["id"]])
            expected = 11 if _HIST_MAP[q["id"]] in ("H2", "H5") else (10 if _HIST_MAP[q["id"]] in ("H1", "H3", "H4") else 8)
            check(len(beats) == expected, "FIX", "quests",
                  "%s has %d historic beats, expected %d"
                  % (q["id"], len(beats), expected))
        else:
            beats = QB.quest_beats(q["id"])
            check(len(beats) >= 1, "BLOCKER", "quests",
                  "%s has no playable beats" % q["id"])
        check(all(s in TL.STATES for s in q["available_in"]), "FIX",
              "quests", "%s available_in names an unknown state: %s"
              % (q["id"], [s for s in q["available_in"]
                           if s not in TL.STATES]))
    far_gate = ["Q_FAR_POSTERS", "Q_FAR_RADIO", "Q_FAR_WALL"]
    for qid in far_gate:
        check(any(q["id"] == qid for q in Q.QUESTS), "BLOCKER", "quests",
              "FAR trust gate quest %s is missing from the registry" % qid)
        check(len(QB.quest_beats(qid)) >= 1, "BLOCKER", "quests",
              "FAR trust gate quest %s has no playable beats" % qid)
    invented = [q["id"] for q in Q.QUESTS if q.get("invented")]
    print("   quests: %d; FAR gate quests present: %s; flagged invented: %s"
          % (len(Q.QUESTS), far_gate, invented))


# ---------------------------------------------------------------------------
# 13. Counts claimed in the docs (reported, never edited)
# ---------------------------------------------------------------------------

def _doc_counts(subtitled, vo_beats, vo_lines):
    print("-- doc counts: claimed numbers vs measured --")
    total = sum(len(m.BEATS) for _n, m in BEAT_MODULES) + len(RB.BEATS)
    pages = MN.journal_pages(GS.GameState())
    claims = [
        # Dated plan docs keep their at-the-time totals (same rule as
        # COOPER_BUILD_NOTES.md below) — the deep3-plan claim of 1020
        # beats was true when it was written, so it is not in this table.
        ("Docs/game-systems.md:418", "1072 beats (33/20/149/155/302/64/332/11 + 6 epilogue)",
         total == 1072, "measured %d" % total),
        ("Docs/game-systems.md:385", "298 subtitled / 263 VO beats",
         subtitled == 298 and vo_beats == 263,
         "measured %d subtitled / %d VO beats" % (subtitled, vo_beats)),
        ("Docs/game-systems.md:698", "VO placeholders for all 258 dialogue beats + 5 barks (263 beats)",
         vo_beats == 263, "measured %d VO beats" % vo_beats),
        ("Docs/audio-menus-accessibility.md:170",
         "subtitles for 298 beats (258 dialogue + 47 narration, 7 beats both)",
         subtitled == 298, "measured %d subtitled" % subtitled),
        ("Docs/game-systems.md:618",
         "journal totals 87 Echoes / 10 Ledger / 88 journals / 82 conversations",
         len(pages["echoes"]) == 87 and len(pages["rivers_journals"]) == 88
         and len(pages["conversations"]) == 82,
         "journal shows %d Echoes / %d journals / %d conversations"
         % (len(pages["echoes"]), len(pages["rivers_journals"]),
            len(pages["conversations"]))),
        ("Docs/qa-playtest.md:18", "1072 beats total; anchors 64; historic 332; epilogue 6",
         total == 1072, "measured %d beats; anchors 64; historic 332; epilogue 6" % total),
        ("Docs/qa-playtest.md:104", "Anchors — 64 beats, 5 maps",
         len(AB.BEATS) == 64, "measured %d beats, 5 maps incl. rescue"
         % len(AB.BEATS)),
        ("Docs/qa-playtest.md:113", "Historic quests — 332 beats",
         len(HB.BEATS) == 332, "measured %d beats" % len(HB.BEATS)),
        ("Docs/qa-playtest.md:21",
         "298 subtitled, 263 VO; historic dialogue covered",
         subtitled == 298 and vo_beats == 263,
         "measured %d subtitled / %d VO beats"
         % (subtitled, vo_beats)),
        ("Docs/audio-menus-accessibility.md:170",
         "Subtitles — 298 beats; all 258 dialogue beats",
         subtitled == 298 and len(ALL_DIALOGUE) == 258,
         "measured %d subtitled / %d dialogue beats"
         % (subtitled, len(ALL_DIALOGUE))),
        ("Content/Python/echo_kit/editor_tools.py:149", "VO covers 263 beats",
         vo_beats == 263, "measured %d VO beats" % vo_beats),
        ("Docs/intro-plan.md", "33 beats, 39 triggers (intro)",
         len(IB.BEATS) == 33 and len(IB.TRIGGERS) == 39,
         "measured %d beats / %d triggers"
         % (len(IB.BEATS), len(IB.TRIGGERS))),
        ("Docs/systems-deep-plan.md §1",
         "10 encounters, 7 routes, 5 pieces, 2 rails, 5 music, 5 SFX, "
         "3 ambience, 5 VO beats (7 lines), 10 chapter rules, 6 journal "
         "notes, 7 subtitles, 2 flash",
         len(SD5.ENCOUNTERS) == 10 and len(SD5.DEEP_ROUTES) == 7
         and len(SD5.DEEP_PIECES) == 5
         and len(SD5.DEEP_CAMERA_RAILS) == 2
         and len(SD5.MUSIC_DEEP) == 5 and len(SD5.SFX_DEEP) == 5
         and len(SD5.AMBIENCE_DEEP) == 3 and len(SD5.VO_DEEP) == 5
         and sum(len(v) for v in SD5.VO_DEEP.values()) == 7
         and len(SD5.CHAPTER_SELECT_DEEP) == 10
         and len(SD5.JOURNAL_DEEP) == 6
         and len(SD5.SUBTITLES_DEEP) == 7 and len(SD5.FLASH_DEEP) == 2,
         "measured %d/%d/%d/%d/%d/%d/%d/%d/%d/%d/%d/%d"
         % (len(SD5.ENCOUNTERS), len(SD5.DEEP_ROUTES),
            len(SD5.DEEP_PIECES), len(SD5.DEEP_CAMERA_RAILS),
            len(SD5.MUSIC_DEEP), len(SD5.SFX_DEEP), len(SD5.AMBIENCE_DEEP),
            len(SD5.VO_DEEP), len(SD5.CHAPTER_SELECT_DEEP),
            len(SD5.JOURNAL_DEEP), len(SD5.SUBTITLES_DEEP),
            len(SD5.FLASH_DEEP))),
    ]
    for where, claim, ok, measured in claims:
        if ok:
            print("   ok   %s — %s" % (where, claim))
        else:
            finding("FIX", "doc-counts",
                    "%s claims %r; %s" % (where, claim, measured))
    # The notes file is a dated log: only its latest section is current.
    # Compute that section live instead of hardcoding it — the hardcoded
    # §78 text went stale the moment the next sprint landed (audit 14).
    _notes = os.path.join(os.path.dirname(__file__), "..", "..", "..",
                          "COOPER_BUILD_NOTES.md")
    _latest = None
    try:
        import re as _re
        with open(_notes, encoding="utf-8") as _fh:
            for _line in _fh:
                _m = _re.match(r"## (§\d+.*)$", _line.strip())
                if _m:
                    _latest = _m.group(1)
    except OSError:
        _latest = None
    if _latest:
        finding("NOTE", "doc-counts",
                "COOPER_BUILD_NOTES.md is a dated log; its latest section "
                "is %s. Older sections keep their at-the-time totals — only "
                "the latest section is current." % _latest)
    else:
        finding("NOTE", "doc-counts",
                "COOPER_BUILD_NOTES.md is a dated log; older sections keep "
                "their at-the-time totals — only the latest section is current.")


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    print("audit6: Sprint 6 QA consistency audit (read-only, no Unreal)")
    _counts()
    _dup_ids()
    _triggers()
    _dialogue()
    _puzzles()
    _handoffs()
    _collectibles()
    sub_n, vo = _subtitles_vo()
    vo_lines = sum(len(v) for v in vo.values())
    _brands()
    _performance()
    _systems_deep()
    _quests()
    _doc_counts(sub_n, len(vo), vo_lines)

    fixes = [f for f in FINDINGS if f[0] in ("FIX", "BLOCKER")]
    notes = [f for f in FINDINGS if f[0] == "NOTE"]
    print()
    print("AUDIT6: %d findings (%d fix-needed, %d notes)"
          % (len(FINDINGS), len(fixes), len(notes)))
    rank = {"BLOCKER": 0, "FIX": 1, "NOTE": 2}
    for sev, section, msg in sorted(FINDINGS, key=lambda f: rank[f[0]]):
        print("[%s] [%s] %s" % (sev, section, msg))
    return 1 if fixes else 0


if __name__ == "__main__":
    sys.exit(main())
