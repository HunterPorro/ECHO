"""Generate the C++ beat -> collectible award mapping from the Python
directors.

    python3 Kit/tools/gen_collectible_awards.py

The Python directors are the source of truth for which beats award
a journal collectible (collectibles.py — the 273 entries and their
six found-flag rules — plus anchors_beats.py / historic_beats.py /
rivers_beats.py BEAT_EFFECTS, the only beat tables that set a flag
on completion). This script mirrors the mapping into
Source/ECHO/Public/EchoCollectibleAwardData.h and
Source/ECHO/Private/EchoCollectibleAwardData.cpp, so the C++
collection path (code sprint 38, UEchoCollectibleAward) checks the
same beats the offline validators check — no hand transcription,
no drift.

The mapping today is EMPTY, and that is the honest result, not a
generator failure. No Python beat awards a journal collectible:

  - The beat "collectible" triggers (the keycard A2B.7, the
    prototype Q_LAB_GHOST.B3, the Capone photograph A4B.4, the
    Rivers recordings RV*B.6/.7, the quest pickups) complete the
    beat and hide the pickup actor — the Python runtimes never
    call find_echo / read_ledger / read_journal /
    read_historic_note / read_anchor_note / ConversationSession
    .finish on them. Journal collectibles are awarded only
    through those six read functions, which the C++ award path
    mirrors directly (UEchoCollectibleAward::AwardCollectible).
  - The three BEAT_EFFECTS flags that LOOK like Echo awards are
    plain story flags, not journal awards, and none of them
    matches a journal FoundFlag:
        A4B.4  "echo_chicago_photo"      (no collectible id
                                          "chicago_photo" exists)
        H2B.7  "echo_medici_coin"        (no collectible id
                                          "medici_coin" exists)
        H5B.7  "echo_archimedes_mirror"  (no collectible id
                                          "archimedes_mirror" exists)
    Worse, even if the journal entries existed, the flag strings
    would not match: find_echo records "echo_<id>", so an entry
    id "chicago_photo" would record "echo_echo_chicago_photo",
    not "echo_chicago_photo". The beat flags and the journal
    flags are two different namespaces that happen to share a
    prefix. The generator pins the three orphans below and fails
    loudly if Python ever adds a journal entry for one of them,
    or adds a new echo-looking beat flag, so a human decides
    whether the beat or the journal owns the award.
  - The Q_WORLD_ECHO / Q_WORLD_ECHO2 quest echoes are Timeline
    Sight visions (hold 2.0 s "sight" triggers), not journal
    entries — completing their stage beat sets no flag.
  - The systems_deep JOURNAL_DEEP field notes unlock on a beat
    (unlock_beat in CompletedBeats) but are awarded by being
    read, not by the beat completing — the beat UNLOCKS, the
    award path AWARDS. No mapping entry for them either.

So the generated table has zero rows today. The table still
exists, and the game mode still consults it on every beat
completion, because the day Python adds a real beat -> journal
link (a BEAT_EFFECTS "flag" that IS a journal FoundFlag), the
regeneration picks it up and the award fires with no C++ edit.
EXPECTED_BEAT_AWARDS is pinned at 0 for the same reason the
collectibles generator pins its counts: a drift fails loudly
instead of silently writing a short table.

The deepening register()s (deepen / deepen3 / deepen4 /
systems_deep) are called first, before any table is read:
they merge data at import time, and a table read before
them would silently miss merged entries (the sprint-23/25/26
lesson). None of the four touches the collectibles lists or
BEAT_EFFECTS today — the call is insurance, and the pinned
counts below fail loudly if a merge ever does add one.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import deepen as _DP
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4
from echo_kit import systems_deep as _SD5

_DP.register()
_D3.register()
_D4.register()
_SD5.register()

from echo_kit import anchors_beats as AB
from echo_kit import collectibles as CX
from echo_kit import historic_beats as HB
from echo_kit import hub_life as HL
from echo_kit import rivers_beats as RB

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add a beat that awards a journal collectible — the
# generator fails loudly instead of silently writing a short table.
EXPECTED_BEAT_AWARDS = 0
EXPECTED_BEAT_FLAG_EFFECTS = 10

# Beat -> flag pairs that look like Echo awards but are NOT journal
# awards (see the module docstring): the flag is a plain story flag,
# no collectible id matches it, and its string does not follow the
# find_echo "echo_<id>" rule. Pinned so a Python change to any of
# them fails loudly instead of silently changing what the award
# path does with the beat.
KNOWN_ORPHAN_FLAGS = {
    "A4B.4": "echo_chicago_photo",
    "H2B.7": "echo_medici_coin",
    "H5B.7": "echo_archimedes_mirror",
}

# A BEAT_EFFECTS flag with one of these prefixes is a journal
# FoundFlag by shape. Any such flag that is neither mapped nor a
# known orphan is a drift the generator refuses to guess at.
COLLECTIBLE_FLAG_PREFIXES = ("echo_", "ledger_", "journal_", "note_",
                             "fieldnote_", "talked_")


def _found_flags():
    """The journal FoundFlag set, by the same six rules
    gen_collectibles_data.py uses (collectibles.py find_echo /
    read_ledger / read_journal / read_historic_note /
    read_anchor_note / ConversationSession.finish, systems_deep
    JOURNAL_DEEP). Returns flag -> collectible id."""
    found = {}
    echo_lists = [CX.ECHOES, HL.HUB_ECHOES, CX.HUB2_ECHOES,
                  CX.HUB3_ECHOES, CX.HUB4_ECHOES, CX.HUB5_ECHOES,
                  CX.HUB6_ECHOES, CX.DEEPEN4_ECHOES,
                  CX.HISTORIC_ECHOES, CX.DETAIL4_ECHOES]
    for echo_list in echo_lists:
        for entry in echo_list:
            found["echo_%s" % entry[0]] = entry[0]
    for state in CX.LEDGER_PAGES:
        found["ledger_%s" % state] = state
    journal_lists = [CX.JOURNALS, HL.HUB_JOURNALS, CX.HUB2_JOURNALS,
                     CX.HUB3_JOURNALS, CX.HUB4_JOURNALS,
                     CX.HUB5_JOURNALS, CX.HUB6_JOURNALS,
                     CX.JOSH6_JOURNALS, CX.DETAIL4_JOURNALS]
    for journal_list in journal_lists:
        for entry in journal_list:
            found["journal_%s" % entry[0]] = entry[0]
    for note_list in (CX.ANCHOR_NOTES, CX.HISTORIC_NOTES):
        for entry in note_list:
            found["note_%s" % entry[0]] = entry[0]
    for note in _SD5.JOURNAL_DEEP:
        found[note["flag"]] = note["id"]
    for conv in CX.CONVERSATIONS:
        found["talked_%s" % conv[0]] = conv[0]
    return found


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal (copied from
    gen_collectibles_data.py so the two generators escape
    identically)."""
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


def main():
    found = _found_flags()
    assert len(found) == 273, \
        "found flags are %d, expected 273" % len(found)

    # -- Beat -> flag pairs out of the three BEAT_EFFECTS tables --
    beat_flags = []  # (module label, beat id, flag)
    for label, module in (("anchors", AB), ("historic", HB),
                          ("rivers", RB)):
        beat_ids = {b["id"] for b in module.BEATS}
        for beat_id, fx in module.BEAT_EFFECTS.items():
            assert beat_id in beat_ids, \
                "%s BEAT_EFFECTS names unknown beat %s" % (label, beat_id)
            if "flag" in fx:
                beat_flags.append((label, beat_id, fx["flag"]))
    assert len(beat_flags) == EXPECTED_BEAT_FLAG_EFFECTS, \
        "beat flag effects are %d, expected %d" % (
            len(beat_flags), EXPECTED_BEAT_FLAG_EFFECTS)

    # -- The award mapping: a beat awards a journal collectible
    #    exactly when its flag IS that collectible's FoundFlag. --
    mapping = []  # (beat id, collectible id), in table order
    for label, beat_id, flag in beat_flags:
        if flag in found:
            mapping.append((beat_id, found[flag]))
    assert len(mapping) == EXPECTED_BEAT_AWARDS, \
        "beat awards are %d, expected %d" % (
            len(mapping), EXPECTED_BEAT_AWARDS)

    # -- The orphans: present in BEAT_EFFECTS, absent from the
    #    journal, and never silently mapped. --
    by_beat = {beat_id: flag for _label, beat_id, flag in beat_flags}
    for beat_id, flag in KNOWN_ORPHAN_FLAGS.items():
        assert by_beat.get(beat_id) == flag, \
            "orphan beat %s no longer sets flag %s (now %r)" % (
                beat_id, flag, by_beat.get(beat_id))
        assert flag not in found, \
            "orphan flag %s is now a journal FoundFlag — decide " \
            "whether the beat or the journal owns the award" % flag

    # -- Any other collectible-looking beat flag is a drift. --
    for _label, beat_id, flag in beat_flags:
        if not flag.startswith(COLLECTIBLE_FLAG_PREFIXES):
            continue
        if (beat_id, found.get(flag)) in mapping:
            continue
        assert KNOWN_ORPHAN_FLAGS.get(beat_id) == flag, \
            "beat %s sets collectible-looking flag %s, which is " \
            "neither mapped nor a known orphan" % (beat_id, flag)

    header = """// Beat -> collectible award mapping for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_collectible_awards.py
// The Python directors are the source of truth
// (anchors_beats.py / historic_beats.py / rivers_beats.py
// BEAT_EFFECTS, checked against the journal FoundFlags from
// collectibles.py + hub_life.py + systems_deep.py). A beat
// awards a journal collectible exactly when its BEAT_EFFECTS
// "flag" IS that collectible's FoundFlag.
//
// The mapping is EMPTY today, and that is the honest result:
// no Python beat awards a journal collectible. The beat
// "collectible" triggers complete the beat and hide the pickup
// actor; the journal collectibles are awarded only through the
// six read functions (find_echo / read_ledger / read_journal /
// read_historic_note / read_anchor_note /
// ConversationSession.finish), which UEchoCollectibleAward
// mirrors directly. The three BEAT_EFFECTS flags that look
// like Echo awards are plain story flags, not journal awards:
//   A4B.4  "echo_chicago_photo"
//   H2B.7  "echo_medici_coin"
//   H5B.7  "echo_archimedes_mirror"
// None of them matches a journal FoundFlag (no collectible id
// "chicago_photo", "medici_coin" or "archimedes_mirror"
// exists, and find_echo would record "echo_<id>", not the
// bare flag). The generator pins them as known orphans and
// fails loudly if Python ever adds a journal entry for one,
// or adds a new collectible-looking beat flag — so a human
// decides whether the beat or the journal owns the award.
// The day Python adds a real beat -> journal link, the
// regeneration picks it up and the award fires with no C++
// edit; the game mode consults this table on every beat
// completion (AEchoGameMode::OnBeatCompleted, before the
// autosave, so a checkpoint autosave captures the award).

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectibleAwardData.generated.h"

// Static access to the generated beat -> collectible award
// mapping.
struct FEchoCollectibleAwardData
{
\t// Beat id -> collectible id, for every beat that awards a
\t// journal collectible. Empty today (see the file header):
\t// no Python beat awards one.
\tstatic const TMap<FName, FName>& GetBeatAwards();

\t// The collectible a beat awards, or nullptr when the beat
\t// awards none (every beat today).
\tstatic const FName* FindAwardedCollectible(FName BeatId);

\t// How many beats award a collectible (0 today).
\tstatic int32 GetBeatAwardCount();

private:
\t// Builder for the table above.
\tstatic TMap<FName, FName> BuildBeatAwards();
};
"""

    lines = []
    lines.append("// Beat -> collectible award mapping for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_collectible_awards.py")
    lines.append("// Mirrors the Python directors: %d beat(s) award a "
                 "journal collectible." % len(mapping))
    lines.append("")
    lines.append('#include "EchoCollectibleAwardData.h"')
    lines.append("")
    lines.append("const TMap<FName, FName>& FEchoCollectibleAwardData::GetBeatAwards()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FName> BeatAwards = BuildBeatAwards();")
    lines.append("\treturn BeatAwards;")
    lines.append("}")
    lines.append("")
    lines.append("const FName* FEchoCollectibleAwardData::FindAwardedCollectible(FName BeatId)")
    lines.append("{")
    lines.append("\treturn GetBeatAwards().Find(BeatId);")
    lines.append("}")
    lines.append("")
    lines.append("int32 FEchoCollectibleAwardData::GetBeatAwardCount()")
    lines.append("{")
    lines.append("\treturn GetBeatAwards().Num();")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FName> FEchoCollectibleAwardData::BuildBeatAwards()")
    lines.append("{")
    lines.append("\tTMap<FName, FName> BeatAwards;")
    for beat_id, collectible_id in mapping:
        lines.append('\tBeatAwards.Add(FName(TEXT("%s")), FName(TEXT("%s")));'
                     % (cpp_escape(beat_id), cpp_escape(collectible_id)))
    lines.append("\treturn BeatAwards;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public",
                               "EchoCollectibleAwardData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private",
                               "EchoCollectibleAwardData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_collectible_awards: wrote %s and %s "
          "(%d beat award(s), %d beat flag effect(s) checked, "
          "%d known orphan flag(s))"
          % (header_path, source_path, len(mapping),
             len(beat_flags), len(KNOWN_ORPHAN_FLAGS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
