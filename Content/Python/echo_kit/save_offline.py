"""Offline save/load coverage (code sprint 47, ECHO-CODE-47).

    cd Content/Python && python3 -m echo_kit.save_offline

Runs the 14 save/load QA flows offline (SV-01..04, SV2-01..04,
SV3-01..06 in Docs/qa-playtest.md) against the Python save system
(game_state.py) in throwaway temp dirs — no editor, no PIE, no
Saved dir. validate_save_offline() returns a list of error strings
(empty = every flow passes); it is the validator the QA triage
(Kit/qa/gen_qa_triage.py) names for those 14 cases.

What each check drives, and what it deliberately does NOT prove:
  - The slot files, the backup rotation, the checksum guard, the
    integrity report, the slot labels, chapter select, NG+
    carry-over, and the autosave checkpoint RULES all run here,
    end to end, on real files.
  - The autosave FIRING path is split in two by design: the
    directors arm a pending autosave by completing a checkpoint
    beat (GameState.complete_beat -> _autosave_pending), and
    save_shared() fires it into the autosave slot on the next
    save. save_shared() itself needs the editor's Saved dir
    (saved_path() is None offline), so these checks drive the
    two halves it delegates to — the arm (complete_beat) and
    the write (save_to_slot "autosave") — instead of the
    editor-only wrapper. The C++ half (game mode
    OnBeatCompleted -> TriggerAutosaveForBeat -> SaveToSlot
    "autosave") is table-checked by cpp_validate.py's
    director-hooks section, not executed here.
  - The in-engine half (the game mode firing the autosave in
    PIE, the save menu listing the slots) still needs the
    laptop — these cases move to offline-covered on the
    strength of the Python run + the C++ table agreement,
    and the doc (Docs/cpp-offline-coverage.md) says so.
"""

import json
import os
import sys
import tempfile

from . import game_state as GS

# The 14 cases this module covers, in QA-doc order.
CASES = ("SV-01", "SV-02", "SV-03", "SV-04",
         "SV2-01", "SV2-02", "SV2-03", "SV2-04",
         "SV3-01", "SV3-02", "SV3-03", "SV3-04", "SV3-05", "SV3-06")


def _flags_of(path):
    """The flag set a save file on disk carries (read raw, no load)."""
    with open(path, encoding="utf-8") as fh:
        return set(json.load(fh).get("flags", []))


def _tamper(path):
    """Break a save file's checksum without breaking its JSON: flip
    one flag value in place and leave the old checksum standing, so
    the file fails validation exactly the way a tampered file does."""
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    flags = payload.get("flags", [])
    payload["flags"] = flags + ["tampered_probe"]
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)


def _fresh_gs(chapter="12", state="S3"):
    """A mid-campaign save to exercise: chapter 12 / S3, one beat,
    one flag, ten minutes of playtime."""
    gs = GS.GameState(chapter, state)
    gs.complete_beat("B12")
    gs.flags.add("warned_shopkeeper")
    gs.record_playtime(600.0)
    return gs


def _check_sv01(errors):
    """SV-01: checksum guard — a tampered main file is rejected and
    the .bak loads instead."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        gs.flags.add("save_v1")
        GS.save_to_slot(gs, "slot_1", tmp)
        gs.flags.add("save_v2")
        GS.save_to_slot(gs, "slot_1", tmp)
        path = GS.slot_path("slot_1", tmp)
        _tamper(path)
        loaded = GS.load_from_slot("slot_1", tmp)
        if "save_v2" in loaded.flags:
            errors.append("SV-01: tampered slot_1 loaded instead of falling back")
        if "save_v1" not in loaded.flags:
            errors.append("SV-01: load did not fall back to the .bak (v1 flags missing)")
        if not GS.LAST_INTEGRITY_REPORT or not GS.LAST_INTEGRITY_REPORT["valid"]:
            errors.append("SV-01: the load that fell back did not record a valid report")


def _check_sv02(errors):
    """SV-02: chapter select — a locked chapter refuses, a detour
    state applies."""
    gs = GS.GameState("12", "S3")
    try:
        GS.chapter_select_load(gs, "19")
        errors.append("SV-02: chapter_select_load accepted locked chapter 19")
    except ValueError:
        pass
    if GS.chapter_select_load(gs, "7") != "L_Josh_Riverside" or gs.timeline_sid != "S1":
        errors.append("SV-02: chapter 7 select did not land on L_Josh_Riverside / S1")
    gs2 = GS.GameState("12", "S3")
    gs2.complete_beat("T3B.12")
    GS.chapter_select_load(gs2, "7")
    if gs2.timeline_sid != "S1b":
        errors.append("SV-02: chapter 7 select with T3B.12 done did not land in S1b "
                      "(got %s)" % gs2.timeline_sid)
    try:
        GS.chapter_select_load(gs, "ZZ")
        errors.append("SV-02: chapter_select_load accepted unknown chapter ZZ")
    except ValueError:
        pass


def _check_sv03(errors):
    """SV-03: NG+ carry-over — Rivers + historic flags kept,
    progress flags dropped."""
    gs = GS.GameState("E", "S5")
    gs.flags.update(("rivers_order_given", "saved_cai_lun", "trial2_complete"))
    ngs = GS.start_new_game_plus(gs)
    if "rivers_order_given" not in ngs.flags:
        errors.append("SV-03: NG+ dropped rivers_order_given")
    if "saved_cai_lun" not in ngs.flags:
        errors.append("SV-03: NG+ dropped saved_cai_lun")
    if "trial2_complete" in ngs.flags:
        errors.append("SV-03: NG+ carried trial2_complete (a progress flag)")
    if ngs.chapter != "P" or ngs.timeline_sid != "S0":
        errors.append("SV-03: NG+ did not start at the prologue / S0")
    if "trial2_complete" not in gs.flags:
        errors.append("SV-03: start_new_game_plus modified the old save")


def _check_autosave_beats(errors, case_id, beats):
    """Shared half of SV-04 / SV2-04 / SV3-06: completing each
    checkpoint beat arms the autosave, and the armed write lands
    in the autosave slot carrying the beat."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        for beat in beats:
            if not GS.autosave_due(gs, beat):
                errors.append("%s: %s is not an autosave checkpoint" % (case_id, beat))
        for beat in beats:
            gs.complete_beat(beat)
            if not gs._autosave_pending:
                errors.append("%s: completing %s did not arm the autosave"
                              % (case_id, beat))
            GS.save_to_slot(gs, "autosave", tmp)
            loaded = GS.load_from_slot("autosave", tmp)
            if beat not in loaded.completed_beats:
                errors.append("%s: autosave slot does not carry %s"
                              % (case_id, beat))
        gs2 = GS.GameState()
        gs2.complete_beat("J12.1")
        if gs2._autosave_pending:
            errors.append("%s: a non-checkpoint beat armed the autosave" % case_id)


def _check_sv2_01(errors):
    """SV2-01: named slots — the same game into slot_1/2/3 +
    autosave loads back identical; slot_9 refuses."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        for slot in ("slot_1", "slot_2", "slot_3", "autosave"):
            if GS.save_to_slot(gs, slot, tmp) is None:
                errors.append("SV2-01: save_to_slot %s returned None" % slot)
            loaded = GS.load_from_slot(slot, tmp)
            if (loaded.chapter != gs.chapter
                    or loaded.timeline_sid != gs.timeline_sid
                    or loaded.flags != gs.flags
                    or abs(loaded.playtime_seconds - gs.playtime_seconds) > 0.05):
                errors.append("SV2-01: %s did not load back identical "
                              "(chapter/state/flags/playtime)" % slot)
        try:
            GS.slot_path("slot_9", tmp)
            errors.append("SV2-01: slot_path accepted unknown slot slot_9")
        except ValueError:
            pass


def _check_sv2_02(errors):
    """SV2-02: backup rotation — four saves keep .bak/.bak1/.bak2
    holding the 3rd/2nd/1st; corrupting the main file falls to the
    .bak, corrupting that too falls to .bak1."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        for version in (1, 2, 3, 4):
            gs.flags = {"save_v%d" % version}
            GS.save_to_slot(gs, "slot_1", tmp)
        path = GS.slot_path("slot_1", tmp)
        for suffix, want in ((".bak", "save_v3"), (".bak1", "save_v2"),
                             (".bak2", "save_v1")):
            if not os.path.exists(path + suffix):
                errors.append("SV2-02: %s missing after four saves" % suffix)
            elif want not in _flags_of(path + suffix):
                errors.append("SV2-02: %s holds the wrong save (want %s)"
                              % (suffix, want))
        _tamper(path)
        if "save_v3" not in GS.load_from_slot("slot_1", tmp).flags:
            errors.append("SV2-02: corrupting the main file did not fall to the .bak")
        _tamper(path + ".bak")
        if "save_v2" not in GS.load_from_slot("slot_1", tmp).flags:
            errors.append("SV2-02: corrupting the .bak too did not fall to .bak1")


def _check_sv2_03(errors):
    """SV2-03: playtime — shown in the slot summary, survives a
    save/load, and reads 0.0 on a v4 save (unknown, not corrupt)."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        gs.record_playtime(600.0)
        GS.save_to_slot(gs, "slot_1", tmp)
        summary = GS.slot_summary_file("slot_1", tmp)
        if not summary or not summary["valid"]:
            errors.append("SV2-03: slot summary is not valid")
        elif abs(summary["playtime_seconds"] - 1200.0) > 0.05:
            errors.append("SV2-03: slot summary playtime is %s, expected ~1200"
                          % summary["playtime_seconds"])
        loaded = GS.load_from_slot("slot_1", tmp)
        if abs(loaded.playtime_seconds - 1200.0) > 0.05:
            errors.append("SV2-03: playtime did not survive the save/load")
        v4 = gs.to_dict()
        for key in ("playtime_seconds", "checksum", "label"):
            v4.pop(key, None)
        if GS.GameState.from_dict(v4).playtime_seconds != 0.0:
            errors.append("SV2-03: a v4 save (no playtime) did not read 0.0")


def _check_sv3_01(errors):
    """SV3-01: slot labels — chapter + state + playtime, stored in
    the save; a v5 save (no label) still shows a derived one."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = GS.GameState("12", "S3")
        gs.record_playtime(6 * 3600 + 15 * 60)
        GS.save_to_slot(gs, "slot_1", tmp)
        summary = GS.slot_summary_file("slot_1", tmp)
        if not summary or summary.get("label") != "Chapter 12 \u2014 S3 \u2014 6h 15m":
            errors.append("SV3-01: slot label is %r, expected "
                          "'Chapter 12 \u2014 S3 \u2014 6h 15m'"
                          % (summary.get("label") if summary else None,))
        v5 = gs.to_dict()
        del v5["label"]
        v5["checksum"] = GS._save_checksum(
            {k: v for k, v in v5.items() if k != "checksum"})
        path = GS.slot_path("slot_1", tmp)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(v5, fh, indent=2, sort_keys=True)
        summary = GS.slot_summary_file("slot_1", tmp)
        if not summary or summary.get("label") != "Chapter 12 \u2014 S3 \u2014 6h 15m":
            errors.append("SV3-01: a v5 save (no stored label) did not show "
                          "a derived label")


def _check_sv3_02(errors):
    """SV3-02: quick slot — its own file, its own backup chain,
    never slot_1."""
    with tempfile.TemporaryDirectory() as tmp:
        gs1 = _fresh_gs()
        gs1.flags.add("slot1_save")
        GS.save_to_slot(gs1, "slot_1", tmp)
        slot1_before = open(GS.slot_path("slot_1", tmp), encoding="utf-8").read()
        gs2 = _fresh_gs()
        gs2.flags.add("quick_save")
        GS.quick_save(gs2, tmp)
        if open(GS.slot_path("slot_1", tmp), encoding="utf-8").read() != slot1_before:
            errors.append("SV3-02: quick-save changed slot_1")
        quick = GS.quick_load(tmp)
        if "quick_save" not in quick.flags or "slot1_save" in quick.flags:
            errors.append("SV3-02: the quick slot does not hold the quick save")
        GS.quick_save(gs2, tmp)
        if not os.path.exists(GS.slot_path("quick", tmp) + ".bak"):
            errors.append("SV3-02: a second quick-save left no quick .bak")


def _check_sv3_03(errors):
    """SV3-03: integrity report — names the problem (checksum,
    newer version, unknown chapter, negative playtime)."""
    base = _fresh_gs().to_dict()
    tampered = dict(base)
    tampered["flags"] = base["flags"] + ["tampered_probe"]
    report = GS.save_integrity_report(tampered)
    if "checksum mismatch" not in " ".join(report["missing_fields"]):
        errors.append("SV3-03: a tampered checksum was not named 'checksum mismatch'")
    newer = dict(base)
    newer["save_version"] = 99
    newer["checksum"] = GS._save_checksum(
        {k: v for k, v in newer.items() if k != "checksum"})
    report = GS.save_integrity_report(newer)
    if "newer" not in " ".join(report["missing_fields"]):
        errors.append("SV3-03: a v99 save was not named 'newer'")
    unknown = dict(base)
    unknown["chapter"] = "ZZ"
    unknown["checksum"] = GS._save_checksum(
        {k: v for k, v in unknown.items() if k != "checksum"})
    report = GS.save_integrity_report(unknown)
    if "unknown chapter ZZ" not in " ".join(report["missing_fields"]):
        errors.append("SV3-03: an unknown chapter was not named")
    negative = dict(base)
    negative["playtime_seconds"] = -5
    negative["checksum"] = GS._save_checksum(
        {k: v for k, v in negative.items() if k != "checksum"})
    report = GS.save_integrity_report(negative)
    if "negative" not in " ".join(report["missing_fields"]):
        errors.append("SV3-03: a negative playtime was not named")


def _check_sv3_04(errors):
    """SV3-04: integrity report — a legacy (pre-v4, no checksum)
    save is not corruption."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        legacy = gs.to_dict()
        for key in ("checksum", "label", "playtime_seconds"):
            legacy.pop(key, None)
        path = GS.slot_path("slot_1", tmp)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(legacy, fh, indent=2, sort_keys=True)
        report = GS.save_integrity_report(legacy)
        if not report["valid"]:
            errors.append("SV3-04: a legacy save reported invalid: %s"
                          % report["missing_fields"])
        if "legacy save, still loadable" not in " ".join(report["missing_fields"]):
            errors.append("SV3-04: the legacy report did not say 'legacy save, "
                          "still loadable'")
        loaded = GS.load_from_slot("slot_1", tmp)
        if loaded.chapter != gs.chapter or loaded.timeline_sid != gs.timeline_sid:
            errors.append("SV3-04: a legacy save did not load")


def _check_sv3_05(errors):
    """SV3-05: the load logs its report, including the backup
    fallback — corrupt the main file with a valid .bak present
    and it loads from the .bak; corrupt every backup and it
    starts fresh with an invalid report."""
    with tempfile.TemporaryDirectory() as tmp:
        gs = _fresh_gs()
        gs.flags.add("save_v1")
        GS.save_to_slot(gs, "slot_1", tmp)
        gs.flags.add("save_v2")
        GS.save_to_slot(gs, "slot_1", tmp)
        path = GS.slot_path("slot_1", tmp)
        _tamper(path)
        loaded = GS.load_from_slot("slot_1", tmp)
        report = GS.LAST_INTEGRITY_REPORT
        if "save_v1" not in loaded.flags or "save_v2" in loaded.flags:
            errors.append("SV3-05: corrupting the main file did not load the .bak")
        if not report or not report["valid"]:
            errors.append("SV3-05: the fallback load did not log a valid report")
        elif report["chapter"] != gs.chapter or report["state"] != gs.timeline_sid:
            errors.append("SV3-05: the logged report does not describe the "
                          "backup that loaded")
        for suffix in ("", ".bak", ".bak1", ".bak2"):
            if os.path.exists(path + suffix):
                _tamper(path + suffix)
        loaded = GS.load_from_slot("slot_1", tmp)
        report = GS.LAST_INTEGRITY_REPORT
        if loaded.chapter != "P":
            errors.append("SV3-05: corrupting every backup did not start fresh")
        if not report or report["valid"]:
            errors.append("SV3-05: corrupting every backup logged a valid report")


def validate_save_offline():
    """Run all 14 save/load QA flows offline. Returns a list of
    error strings (empty = every flow passes)."""
    errors = []
    _check_sv01(errors)
    _check_sv02(errors)
    _check_sv03(errors)
    _check_autosave_beats(errors, "SV-04", ("B12", "T2B.12", "J17.4"))
    _check_sv2_01(errors)
    _check_sv2_02(errors)
    _check_sv2_03(errors)
    _check_autosave_beats(errors, "SV2-04", ("RV1B.7", "RV5B.8", "RV6B.8"))
    _check_sv3_01(errors)
    _check_sv3_02(errors)
    _check_sv3_03(errors)
    _check_sv3_04(errors)
    _check_sv3_05(errors)
    _check_autosave_beats(errors, "SV3-06", ("RV7B.8",))
    return errors


def main():
    errors = validate_save_offline()
    if errors:
        print("save_offline: FAILED (%d error(s))" % len(errors))
        for error in errors:
            print("  - %s" % error)
        return 1
    print("save_offline: PASSED (14 save/load flows: "
          "SV-01..04, SV2-01..04, SV3-01..06)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
