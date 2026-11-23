"""Save converter: Python JSON save (save v6) <-> UEchoSaveGame JSON.

Code sprint 4 (ECHO-CODE-4), Nov 22, 2026. The Python directors save
the campaign as JSON in the Saved dir (game_state.py, SAVE_VERSION 6);
the C++ game saves as a USaveGame through UGameplayStatics. They
describe the SAME campaign with the same field and slot names on
purpose — this module is the bridge between them, in both directions.

The two formats:

  Python save (game_state.GameState.to_dict):
    save_version, chapter, timeline_sid, completed_beats, choices,
    quests_done, erased_log, flags, headache, playtime_seconds,
    dialogue_log, scrip_purchases, ngplus, ngplus_cycles,
    ngplus_chapters, label,
    checksum (SHA-256, first 16 hex, over the canonical JSON of the
    payload without the checksum field).

  UE JSON (what UEchoSaveGame / UEchoSaveLoader read and write):
    the same keys, plus slot_name, plus four fields the Python save
    does NOT store — they are DERIVED on the Python side, so the
    converter computes them going Python -> UE and drops them going
    UE -> Python (the Python directors re-derive them on demand):
      ending_lenses_earned — epilogue.ending_for(gs)["earned"]
      trial_progress       — completed beats counted per trial
                            (T1 = B01..B12, T2..T7 = T2B..T7B)
      anchor_progress      — completed beats counted per anchor
                            (A2 = A2B.., A3 = A3B.., A4 = A4B..)
      scrip                — the scrip BALANCE: hub_economy.PAYOUTS
                            summed over the completed quests in
                            quests_done, MINUS hub_economy.spent_scrip
                            over the save's scrip_purchases, never
                            below zero (derive_scrip, code sprint 43).
                            Before sprint 43 this was scrip EARNED
                            only — the Python save recorded no
                            spending, so a converted save started the
                            C++ balance at everything the quests ever
                            paid and a re-import refunded spends.
    scrip_purchases is NOT derived: it is a stored field that
    travels in both formats (game_state.py to_dict /
    UEchoSaveGame.ScripPurchases), so a Python export and re-import
    keeps the purchase record and the balance.

Rules both directions share (the tolerant-load contract):
  - A save NEWER than version 6 is REFUSED, never a crash — the same
    rule as AEchoGameMode::LoadSaveFromSlot. The caller gets a
    ValueError saying so.
  - A bad checksum on the Python side is refused the same way
    (game_state.from_dict raises). The UE side does NOT verify the
    checksum: SHA-256 is not in UE's public crypto API, so the C++
    loader validates structure instead (version, chapter, state,
    ranges, types) and trusts that the converter already checked the
    checksum before writing the UE JSON. The checksum still travels
    in the UE JSON, recomputed over the UE payload, so the Python
    side can verify a converted file again.
  - Unknown chapters / states fall back to the prologue (P / S0),
    headache is clamped 0..100, missing fields get their defaults —
    the same tolerant load as game_state.from_dict.
  - The slot label is a DERIVED field, not round-tripped: the Python
    label reads "Chapter 12 — S3 — 6h 12m", the C++ label reads
    "Ch. 12 — S3 — 6h 12m". Each direction recomputes its own format.

Run as a module from Content/Python:
    python3 -m echo_kit.save_convert --to-ue in.json out.json --slot slot_1
    python3 -m echo_kit.save_convert --to-python in.json out.json
    python3 -m echo_kit.save_convert --round-trip in.json
    python3 -m echo_kit.save_convert --sample out.json
"""

import argparse
import hashlib
import json
import math
import re
import sys

from . import epilogue as EP
from . import game_state as GS
from . import hub_economy as HE

SAVE_VERSION = GS.SAVE_VERSION

# The UE JSON schema: the Python keys, plus slot_name, plus the four
# derived fields. Nothing else belongs in a UE save file.
# scrip_purchases is a Python key too (stored, not derived — code
# sprint 43), so it sits in UE_KEYS but NOT in DERIVED_FIELDS.
UE_KEYS = ("save_version", "slot_name", "label", "chapter", "timeline_sid",
           "completed_beats", "choices", "quests_done", "erased_log",
           "flags", "headache", "playtime_seconds", "dialogue_log",
           "scrip_purchases",
           "ngplus", "ngplus_cycles", "ngplus_chapters",
           "ending_lenses_earned", "trial_progress", "anchor_progress",
           "scrip", "checksum")
DERIVED_FIELDS = ("ending_lenses_earned", "trial_progress",
                  "anchor_progress", "scrip")

# Trial beat prefixes. Trial 1 beats are B01..B12 (the "B" prefix with
# exactly two digits — no other beat id looks like that); Trials 2-7
# are T2B.1..T7B.12; anchors are A2B.1..A4B.8.
TRIAL_PREFIXES = {"T1": re.compile(r"^B\d{2}$"),
                  "T2": re.compile(r"^T2B\."),
                  "T3": re.compile(r"^T3B\."),
                  "T4": re.compile(r"^T4B\."),
                  "T5": re.compile(r"^T5B\."),
                  "T6": re.compile(r"^T6B\."),
                  "T7": re.compile(r"^T7B\.")}
ANCHOR_PREFIXES = {"A2": re.compile(r"^A2B\."),
                   "A3": re.compile(r"^A3B\."),
                   "A4": re.compile(r"^A4B\.")}


def _count_by_prefix(completed_beats, prefixes):
    """Count completed beats per id prefix (trials or anchors)."""
    counts = {key: 0 for key in prefixes}
    for beat in (completed_beats or []):
        for key, pattern in prefixes.items():
            if pattern.match(str(beat)):
                counts[key] += 1
                break
    return counts


def derive_trial_progress(completed_beats):
    """Trial id ("T1".."T7") -> beats completed, counted live."""
    return _count_by_prefix(completed_beats, TRIAL_PREFIXES)


def derive_anchor_progress(completed_beats):
    """Anchor id ("A2".."A4") -> beats completed, counted live."""
    return _count_by_prefix(completed_beats, ANCHOR_PREFIXES)


def derive_lenses(gs):
    """Ending lenses a save earns, derived from its flags / quests /
    erased log (epilogue.ending_for — deterministic, same save same
    lenses). "quiet_return" is always earned, so this is never empty.
    """
    return list(EP.ending_for(gs)["earned"])


def derive_scrip(quests_done, scrip_purchases=None):
    """Scrip BALANCE for a save: scrip earned by the completed quests
    (hub_economy payouts) minus scrip spent on shop purchases
    (hub_economy.spent_scrip), never below zero. The second argument
    is optional — a caller with no purchase record (a legacy save,
    or a pre-sprint-43 call site) gets the earned total, exactly
    what the old one-argument derive_scrip returned. A spend can
    never drive the balance negative: overspending clamps at 0,
    the same rule as UEchoSaveGame::SpendScrip's Max(0, ...) belt
    and the C++ loader's derive-when-absent (EchoSaveLoader.cpp).
    See the module docstring: before code sprint 43 this returned
    earned only, so a Python re-import refunded spends."""
    earned = sum(HE.PAYOUTS.get(qid, 0) for qid in (quests_done or []))
    spent = HE.spent_scrip(scrip_purchases)
    return max(0, earned - spent)


def cpp_slot_label(chapter, timeline_sid, playtime_seconds):
    """The C++ slot-label format (UEchoSaveGame::BuildSlotLabel):
    "Ch. 12 — S3 — 6h 12m". Same numbers as the Python label, the
    "Ch." prefix and em-dash layout are the C++ side's."""
    try:
        seconds = float(playtime_seconds or 0.0)
    except (TypeError, ValueError):
        seconds = 0.0
    hours, remainder = divmod(int(max(0.0, seconds)), 3600)
    return "Ch. %s — %s — %dh %02dm" % (chapter, timeline_sid, hours,
                                        remainder // 60)


def validate_ue_dict(d):
    """Validate a parsed UE save dict without loading it. Returns a
    list of error strings (empty = well-formed). Mirrors
    game_state.validate_save_dict, plus the UE-only keys: a valid
    slot_name, and the four derived fields present and well-typed.
    A newer save_version is an error here — python_to_ue / the C++
    loader still refuse it outright, so the game never starts on a
    save it cannot honour."""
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
    if "slot_name" in d and d["slot_name"] not in GS.SAVE_SLOTS:
        errors.append("unknown slot %r" % (d["slot_name"],))
    chapter = d.get("chapter", "P")
    if chapter not in GS.CHAPTERS:
        errors.append("unknown chapter %s" % (chapter,))
    sid = d.get("timeline_sid", "S0")
    if sid not in GS.TL.STATES:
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
    for entry in (d.get("dialogue_log", []) or []):
        if not isinstance(entry, dict) or "beat" not in entry or "tag" not in entry:
            errors.append("dialogue_log entry %r is missing beat/tag" % (entry,))
            break
    for entry in (d.get("erased_log", []) or []):
        if (not isinstance(entry, (list, tuple)) or len(entry) != 3
                or entry[1] not in GS.TL.STATES or entry[2] not in GS.TL.STATES):
            errors.append("erased_log entry %r is not [quest, from_state, to_state]"
                          % (entry,))
            break
    if not isinstance(d.get("ending_lenses_earned", []), list):
        errors.append("ending_lenses_earned is not a list")
    for key in ("trial_progress", "anchor_progress", "scrip_purchases"):
        progress = d.get(key, {})
        if not isinstance(progress, dict):
            errors.append("%s is not an object" % key)
            continue
        for trial, count in progress.items():
            if (isinstance(count, bool) or not isinstance(count, int)
                    or count < 0):
                errors.append("%s[%r] is %r, expected a non-negative integer"
                              % (key, trial, count))
                break
    if "scrip" in d:
        try:
            scrip = int(d["scrip"])
        except (TypeError, ValueError):
            errors.append("scrip %r is not an integer" % (d["scrip"],))
        else:
            if scrip < 0:
                errors.append("scrip %s is negative" % (scrip,))
    if "checksum" in d:
        expect = GS._save_checksum({k: v for k, v in d.items() if k != "checksum"})
        if d["checksum"] != expect:
            errors.append("checksum mismatch — file may be corrupt or tampered with")
    return errors


def python_to_ue(d, slot="slot_1"):
    """Convert a Python save dict (game_state.to_dict format) to a UE
    save dict. Raises ValueError on a newer-than-v6 save or a bad
    checksum — refused, never a crash. Unknown chapters / states
    fall back to the prologue and headache is clamped, via
    GameState.from_dict's tolerant load."""
    if not isinstance(d, dict):
        raise ValueError("save is not a JSON object")
    if slot not in GS.SAVE_SLOTS:
        raise ValueError("unknown save slot %s" % slot)
    version = d.get("save_version", SAVE_VERSION)
    if isinstance(version, int) and version > SAVE_VERSION:
        raise ValueError("save_version %s is newer than this build (%s)"
                         % (version, SAVE_VERSION))
    # from_dict does the tolerant load AND the checksum check: a
    # present-but-wrong checksum raises here, before anything converts.
    gs = GS.GameState.from_dict(d)
    payload = {"save_version": SAVE_VERSION,
               "slot_name": slot,
               "chapter": gs.chapter,
               "timeline_sid": gs.timeline_sid,
               "completed_beats": sorted(gs.completed_beats),
               "choices": dict(gs.choices),
               "quests_done": sorted(gs.quests_done),
               "erased_log": [list(e) for e in gs.erased_log],
               "flags": sorted(gs.flags),
               "headache": gs.headache,
               "playtime_seconds": round(gs.playtime_seconds, 1),
               "dialogue_log": [dict(e) for e in gs.dialogue_log],
               "ngplus": gs.ngplus,
               "ngplus_cycles": gs.ngplus_cycles,
               "ngplus_chapters": sorted(gs.ngplus_chapters),
               "scrip_purchases": dict(gs.scrip_purchases),
               "ending_lenses_earned": derive_lenses(gs),
               "trial_progress": derive_trial_progress(gs.completed_beats),
               "anchor_progress": derive_anchor_progress(gs.completed_beats),
               "scrip": derive_scrip(gs.quests_done, gs.scrip_purchases)}
    payload["label"] = cpp_slot_label(payload["chapter"],
                                      payload["timeline_sid"],
                                      payload["playtime_seconds"])
    payload["checksum"] = GS._save_checksum(payload)
    return payload


def ue_to_python(d):
    """Convert a UE save dict back to a Python save dict
    (game_state.to_dict format). The four derived fields are dropped
    — the Python directors re-derive them on demand — and the label
    and checksum are recomputed in the Python format. The UE checksum
    is stripped first: it was computed over the UE payload, so it
    would fail the Python check (from_dict would refuse the file).
    Raises ValueError on a newer-than-v6 save."""
    if not isinstance(d, dict):
        raise ValueError("save is not a JSON object")
    version = d.get("save_version", SAVE_VERSION)
    if isinstance(version, int) and version > SAVE_VERSION:
        raise ValueError("save_version %s is newer than this build (%s)"
                         % (version, SAVE_VERSION))
    stripped = {k: v for k, v in d.items()
                if k not in ("checksum", "slot_name") + DERIVED_FIELDS}
    # from_dict ignores unknown fields and loads tolerantly (unknown
    # chapter / state -> prologue, headache clamped, defaults for
    # anything missing); to_dict then writes a clean Python save.
    gs = GS.GameState.from_dict(stripped)
    return gs.to_dict()


def round_trip(d):
    """Python -> UE -> Python. Returns (ue_dict, py_dict, diffs):
    the UE dict, the round-tripped Python dict, and the list of core
    fields that did NOT survive the trip. The label and checksum are
    expected to differ (each format recomputes its own), and the
    slot_name has no Python counterpart — those are not diffs. The
    derived fields are expected to be absent from the Python side
    (they are re-derived on demand). Everything else must match."""
    ue = python_to_ue(d)
    back = ue_to_python(ue)
    orig = GS.GameState.from_dict(d).to_dict()
    diffs = []
    for key in ("chapter", "timeline_sid", "completed_beats", "choices",
                "quests_done", "erased_log", "flags", "headache",
                "playtime_seconds", "dialogue_log", "scrip_purchases",
                "ngplus", "ngplus_cycles", "ngplus_chapters"):
        if back.get(key) != orig.get(key):
            diffs.append("%s: %r -> %r" % (key, orig.get(key), back.get(key)))
    return ue, back, diffs


def build_sample_save():
    """A mid-campaign sample save for the round-trip test: ch. 12,
    S3, Trial 1 done, Trial 2 half done, Anchor 2 part done, two
    scrip-paying hub quests done, enough flags to earn seven lenses.
    Built through GameState so to_dict() (label + checksum) is the
    real format, not a hand-written dict."""
    gs = GS.GameState("12", "S3")
    for beat in ("P01", "B01", "B02", "B03", "B04", "B05", "B06", "B07",
                 "B08", "B09", "B10", "B11", "B12",
                 "T2B.1", "T2B.2", "T2B.3", "T2B.4", "T2B.5",
                 "A2B.1", "A2B.2", "A2B.3", "J07.1", "J08.1"):
        gs.complete_beat(beat)
    gs.record_choice("P05", "tender")
    gs.record_choice("J08.5", "witness")
    gs.quests_done = {"Q_S0_UNDERTAKER", "Q_S1A_CLOCKMAKER", "Q_FAR_POSTERS"}
    # Scrip purchases (code sprint 43): two bandages (15 each, 30
    # spent) against 70 earned, so the derived balance is 40 — the
    # round-trip pin below checks the purchases survive and the
    # balance is earned minus spent, not earned.
    gs.scrip_purchases = {"item_bandage": 2}
    gs.flags = {"squad_knows_josh", "told_squad_flash", "saved_cai_lun",
                "saved_lorenzo", "saved_ryoma", "saved_child_1978",
                "soldier_named", "ava_echo_kept", "guide_promised_medicine"}
    gs.erased_log = [("Q_FAR_POSTERS", "S1", "S2")]
    gs.headache = 35.0
    gs.playtime_seconds = 22345.6
    return gs.to_dict()


def convert_file(src, dst, direction, slot="slot_1"):
    """Convert a save file. direction is "to-ue" or "to-python".
    Returns the converted dict. Raises ValueError on a refused save,
    OSError on a missing / unreadable file."""
    with open(src, encoding="utf-8") as fh:
        d = json.load(fh)
    out = python_to_ue(d, slot) if direction == "to-ue" else ue_to_python(d)
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
    return out


def validate_round_trip(sample=None):
    """Run the round-trip test on a sample save. Returns a list of
    error strings (empty = the trip is clean). cpp_validate.py calls
    this as its round-trip hook."""
    errors = []
    sample = sample if sample is not None else build_sample_save()
    try:
        ue, _back, diffs = round_trip(sample)
    except Exception as exc:
        return ["round-trip raised %s: %s" % (type(exc).__name__, exc)]
    errors.extend("round-trip lost %s" % diff for diff in diffs)
    ue_errors = validate_ue_dict(ue)
    errors.extend("UE dict invalid: %s" % e for e in ue_errors)
    # The sample's derived fields, checked against the live sources
    # (not hand-written numbers): 12 Trial 1 beats, 5 of Trial 2,
    # 3 of Anchor 2, 70 earned minus 30 spent (two bandages) = 40
    # scrip, the purchases themselves round-tripped, seven lenses
    # incl. quiet_return.
    if ue.get("trial_progress", {}).get("T1") != 12:
        errors.append("trial_progress T1 is %r, expected 12"
                      % (ue.get("trial_progress", {}).get("T1"),))
    if ue.get("trial_progress", {}).get("T2") != 5:
        errors.append("trial_progress T2 is %r, expected 5"
                      % (ue.get("trial_progress", {}).get("T2"),))
    if ue.get("anchor_progress", {}).get("A2") != 3:
        errors.append("anchor_progress A2 is %r, expected 3"
                      % (ue.get("anchor_progress", {}).get("A2"),))
    if ue.get("scrip") != 40:
        errors.append("scrip is %r, expected 40 (70 earned - 30 spent)"
                      % (ue.get("scrip"),))
    if ue.get("scrip_purchases") != {"item_bandage": 2}:
        errors.append("scrip_purchases is %r, expected "
                      "{'item_bandage': 2}"
                      % (ue.get("scrip_purchases"),))
    lenses = set(ue.get("ending_lenses_earned", []))
    for lens in ("known_face", "witness", "remembered", "family",
                 "named", "echo", "price", "quiet_return"):
        if lens not in lenses:
            errors.append("ending_lenses_earned is missing %s" % lens)
    if ue.get("slot_name") != "slot_1":
        errors.append("slot_name is %r, expected 'slot_1'"
                      % (ue.get("slot_name"),))
    return errors


def cpp_float_repr(value):
    """Python mirror of the C++ FormatPythonFloat (EchoSaveLoader.cpp):
    the shortest digit string that round-trips, laid out the way
    Python's repr(float) lays it out (fixed notation when the
    decimal exponent is -4..15, scientific otherwise). The digits
    come from %.*e at precisions 1..17 — first precision that
    round-trips wins — exactly like the C++. validate_cpp_writer_mirror
    checks this against repr() for a battery of values."""
    if value == 0.0:
        return "-0.0" if math.copysign(1.0, value) < 0 else "0.0"
    neg = value < 0.0
    aval = -value if neg else value
    digits = None
    exp = 0
    for precision in range(1, 18):
        text = "%.*e" % (precision - 1, aval)
        if float(text) != aval:
            continue
        mant, _, exp_text = text.partition("e")
        exp = int(exp_text)
        digits = mant.replace(".", "")
        break
    if digits is None:
        raise ValueError("no shortest repr for %r" % (value,))
    out = "-" if neg else ""
    if -4 <= exp < 16:
        if exp >= 0:
            int_len = exp + 1
            if len(digits) <= int_len:
                out += digits + "0" * (int_len - len(digits)) + ".0"
            else:
                out += digits[:int_len] + "." + digits[int_len:]
        else:
            out += "0." + "0" * (-exp - 1) + digits
    else:
        out += digits[0]
        if len(digits) > 1:
            out += "." + digits[1:]
        out += "e%s%02d" % ("+" if exp >= 0 else "-", abs(exp))
    return out


def cpp_escape_string(s):
    """Python mirror of the C++ EscapePythonString
    (EchoSaveLoader.cpp): escape exactly the way json.dumps with
    ensure_ascii=True does — \" and \\, the five short control
    escapes, other control chars as \\u00XX, every non-ASCII code
    point as \\uXXXX (surrogate pairs above
    U+FFFF). / is NOT escaped. (CPython's ASCII escape regex is
    [^ -~], so 0x7F becomes \\u007f — the first draft of the C++
    comment said otherwise, and this battery caught it.)"""
    out = ['"']
    for ch in s:
        cp = ord(ch)
        if ch == '"':
            out.append('\\"')
        elif ch == "\\":
            out.append("\\\\")
        elif ch == "\b":
            out.append("\\b")
        elif ch == "\f":
            out.append("\\f")
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        elif cp < 0x20 or cp >= 0x7F:
            if cp > 0xFFFF:
                v = cp - 0x10000
                out.append("\\u%04x\\u%04x" % (0xD800 + (v >> 10),
                                               0xDC00 + (v & 0x3FF)))
            else:
                out.append("\\u%04x" % cp)
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def _cpp_json_scalar(value):
    """One scalar in the C++ writer's JSON: bool, null, int, or a
    float through cpp_float_repr (never Python's default float
    formatting — the point is to prove the C++ rules match)."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return cpp_float_repr(value)
    raise ValueError("not a JSON scalar: %r" % (value,))


def cpp_canonical_json(value):
    """Python mirror of the C++ canonical serializer
    (EchoSaveLoader.cpp AppendCanonicalObject): compact, sorted
    keys, no whitespace — json.dumps(sort_keys=True,
    separators=(",", ":"))."""
    if isinstance(value, dict):
        return "{" + ",".join(cpp_escape_string(k) + ":"
                              + cpp_canonical_json(value[k])
                              for k in sorted(value)) + "}"
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(cpp_canonical_json(v) for v in value) + "]"
    if isinstance(value, str):
        return cpp_escape_string(value)
    return _cpp_json_scalar(value)


def cpp_pretty_json(value, indent=0):
    """Python mirror of the C++ pretty serializer
    (EchoSaveLoader.cpp AppendPrettyObject): json.dump(indent=2,
    sort_keys=True) — 2 spaces per level, ": " after keys, ",\\n"
    between items, empty containers as [] / {}."""
    pad = " " * indent
    child = " " * (indent + 2)
    if isinstance(value, dict):
        if not value:
            return "{}"
        items = [child + cpp_escape_string(k) + ": "
                 + cpp_pretty_json(value[k], indent + 2)
                 for k in sorted(value)]
        return "{\n" + ",\n".join(items) + "\n" + pad + "}"
    if isinstance(value, (list, tuple)):
        if not value:
            return "[]"
        items = [child + cpp_pretty_json(v, indent + 2) for v in value]
        return "[\n" + ",\n".join(items) + "\n" + pad + "]"
    if isinstance(value, str):
        return cpp_escape_string(value)
    return _cpp_json_scalar(value)


def write_python_save_mirror(ue):
    """Mirror of UEchoSaveLoader::WritePythonSave, in Python: build
    the Python save payload from a UE save dict using the C++
    writer's rules (cpp_canonical_json / cpp_pretty_json), then
    checksum it. Returns (payload, canonical, file_text): the
    payload dict WITH its checksum, the canonical JSON the
    checksum covers, and the file text the C++ writer would write.
    Raises ValueError on a refused save (same rules as
    ue_to_python)."""
    if not isinstance(ue, dict):
        raise ValueError("save is not a JSON object")
    version = ue.get("save_version", SAVE_VERSION)
    if isinstance(version, int) and version > SAVE_VERSION:
        raise ValueError("save_version %s is newer than this build (%s)"
                         % (version, SAVE_VERSION))
    stripped = {k: v for k, v in ue.items()
                if k not in ("checksum", "slot_name") + DERIVED_FIELDS}
    gs = GS.GameState.from_dict(stripped)
    payload = {"save_version": SAVE_VERSION,
               "chapter": gs.chapter, "timeline_sid": gs.timeline_sid,
               "completed_beats": sorted(gs.completed_beats),
               "choices": dict(gs.choices),
               "quests_done": sorted(gs.quests_done),
               "erased_log": [list(e) for e in gs.erased_log],
               "flags": sorted(gs.flags), "headache": gs.headache,
               "playtime_seconds": round(gs.playtime_seconds, 1),
               "dialogue_log": [dict(e) for e in gs.dialogue_log],
               "scrip_purchases": dict(gs.scrip_purchases),
               "ngplus": gs.ngplus, "ngplus_cycles": gs.ngplus_cycles,
               "ngplus_chapters": sorted(gs.ngplus_chapters)}
    payload["label"] = GS.slot_label_for_dict(payload)
    canonical = cpp_canonical_json(payload)
    payload["checksum"] = GS._save_checksum(payload)
    file_text = cpp_pretty_json(payload)
    return payload, canonical, file_text


def validate_cpp_writer_mirror(sample=None):
    """Test the C++ writer's rules (the mirror above) against the
    live Python behaviour. Returns a list of error strings (empty
    = the writer's spec is right). cpp_validate.py calls this as
    its writer hook. Checks, in order:
      (a) cpp_float_repr == repr() for a battery of floats;
      (b) cpp_escape_string == json.dumps(ensure_ascii=True) for a
          battery of strings (em dashes, emoji, control chars);
      (c) the mirror's canonical JSON == json.dumps(sort_keys,
          compact separators) byte-for-byte on a sample save;
      (d) the mirror's file text == json.dumps(indent=2,
          sort_keys=True) byte-for-byte;
      (e) the mirror-written save passes validate_save_dict with
          zero errors (the acceptance test for WritePythonSave);
      (f) the mirror's checksum == the checksum Python's own
          to_dict produces for the same payload;
      (g) the mirror-written file loads back through from_dict.
      (h) the purchase counts are bare integers in the canonical
          JSON ("item_bandage":2, never 2.0): the C++ writer
          stores them as FJsonValueNumber doubles, so its
          int-object rule (EchoSaveLoader.cpp
          PythonIntObjectFields, code sprint 43) must write them
          as integers, or the checksum would cover a different
          canonical form than Python's.
    """
    errors = []
    for v in (0.0, -0.0, 35.0, 22345.6, 0.1, 0.5, 1000000.0,
              1234567890123456.0, 1e16, 1e15, 0.0001, 0.00001,
              1.5e-07, 2.5, -35.0, 6.0, 100.0, 3.14159265358979,
              1e20, 123.456, 1e-10, 9999999999999998.0):
        got = cpp_float_repr(v)
        if got != repr(v):
            errors.append("cpp_float_repr(%r) is %r, expected %r"
                          % (v, got, repr(v)))
    for s in ("", "hello", 'say "hi"', "back\\slash", "line\nbreak",
              "tab\there", "ctrl\x01x", "Chapter 12 — S3 — 6h 12m",
              "emoji \U0001F600", "d\u00e9lire", "a/b", "del\x7f",
              "bell\x07", "form\x0cfeed"):
        got = cpp_escape_string(s)
        want = json.dumps(s, ensure_ascii=True)
        if got != want:
            errors.append("cpp_escape_string(%r) is %r, expected %r"
                          % (s, got, want))
    sample = sample if sample is not None else build_sample_save()
    try:
        ue = python_to_ue(sample)
        payload, canonical, file_text = write_python_save_mirror(ue)
    except Exception as exc:
        return errors + ["mirror write raised %s: %s"
                         % (type(exc).__name__, exc)]
    no_checksum = {k: v for k, v in payload.items() if k != "checksum"}
    want_canonical = json.dumps(no_checksum, sort_keys=True,
                                separators=(",", ":"))
    if canonical != want_canonical:
        errors.append("canonical JSON differs from json.dumps "
                      "(first 200 chars): %r vs %r"
                      % (canonical[:200], want_canonical[:200]))
    want_file = json.dumps(payload, indent=2, sort_keys=True)
    if file_text != want_file:
        errors.append("file JSON differs from json.dumps(indent=2, "
                      "sort_keys=True)")
    if '"item_bandage":2' not in canonical:
        errors.append("canonical JSON does not write the purchase "
                      "count as a bare integer (want "
                      '"item_bandage":2, got %r)'
                      % (canonical[canonical.find("scrip_purchases"):][:80],))
    for e in GS.validate_save_dict(payload):
        errors.append("mirror-written save invalid: %s" % e)
    back = ue_to_python(ue)
    if back.get("checksum") != payload.get("checksum"):
        errors.append("mirror checksum %r != Python checksum %r"
                      % (payload.get("checksum"), back.get("checksum")))
    try:
        GS.GameState.from_dict(json.loads(file_text))
    except Exception as exc:
        errors.append("mirror-written file does not load: %s" % exc)
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Convert an ECHO save between the Python JSON format "
                    "and the UEchoSaveGame JSON format.")
    parser.add_argument("src", nargs="?", help="input save file")
    parser.add_argument("dst", nargs="?", help="output save file")
    parser.add_argument("--to-ue", action="store_true",
                        help="convert a Python save to UE JSON")
    parser.add_argument("--to-python", action="store_true",
                        help="convert a UE save back to a Python save")
    parser.add_argument("--round-trip", action="store_true",
                        help="convert src Python -> UE -> Python and report diffs")
    parser.add_argument("--sample", action="store_true",
                        help="write a mid-campaign sample Python save to dst")
    parser.add_argument("--slot", default="slot_1",
                        help="slot name for the UE save (default slot_1)")
    args = parser.parse_args(argv)

    if args.sample:
        if not args.src:
            parser.error("--sample needs an output file")
        with open(args.src, "w", encoding="utf-8") as fh:
            json.dump(build_sample_save(), fh, indent=2, sort_keys=True)
        print("sample save written to %s" % args.src)
        return 0

    if not args.src:
        parser.error("needs an input save file")

    if args.round_trip:
        with open(args.src, encoding="utf-8") as fh:
            d = json.load(fh)
        _ue, _back, diffs = round_trip(d)
        if diffs:
            print("round-trip: FAILED (%d diff(s))" % len(diffs))
            for diff in diffs:
                print("  - %s" % diff)
            return 1
        print("round-trip: PASSED")
        return 0

    if not args.dst or (not args.to_ue and not args.to_python):
        parser.error("needs an output file and --to-ue or --to-python")
    direction = "to-ue" if args.to_ue else "to-python"
    try:
        convert_file(args.src, args.dst, direction, args.slot)
    except ValueError as exc:
        print("refused: %s" % exc)
        return 1
    print("converted %s -> %s (%s)" % (args.src, args.dst, direction))
    return 0


if __name__ == "__main__":
    sys.exit(main())
