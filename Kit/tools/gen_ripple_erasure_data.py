"""Generate the C++ ripple-erasure data table from the Python directors.

    python3 Kit/tools/gen_ripple_erasure_data.py

The Python directors are the source of truth for what a timeline
shift erases (hub_life.py hub_erased_on_ripple — the hub
conversations a ripple kills: available in the state the move
leaves, not available in the state it lands in, not yet talked —
called by game_state.py advance_timeline, which writes the killed
conversations into the same Erased log as the erased quests, with
the same (id, from_state, to_state) entry shape and the same
dedupe-by-id rule). This script mirrors that function into
Source/ECHO/Public/EchoRippleErasureData.h and
Source/ECHO/Private/EchoRippleErasureData.cpp, so the C++
time-travel manager (code sprint 40) writes the same
conversation ids into the save's ErasedLog on a shift — no hand
transcription, no drift.

The table is keyed by the ripple itself — (from_state, to_state)
— because hub_erased_on_ripple takes both: a conversation is
erased when it is available in the state left and not in the
state landed in. Only forward moves erase anything (the manager
refuses a backward shift before this table is ever consulted),
and only the 12 HUB_CONVERSATIONS are ever erased — the other
70 conversations (the base list, the deepen / hub2-hub6 /
josh2-josh5 lists) expire by the conversations_for rule but are
never written to the Erased log by the Python directors, so
they are never written by C++ either. The generator calls
hub_erased_on_ripple for every forward (from, to) pair in
TL.ORDER and emits exactly what it returns: 19 non-empty pairs
today, 11 erasable conversations (hl_conv_far_restored, the
S5-only walk, is never erased — there is no forward move out
of S5). Pairs that share an identical erased list share one
static array in the emitted code; the validator parses the
table back and checks every pair field-for-field against
hub_erased_on_ripple, so a Python change that splits a shared
list regenerates into a new array and the check still passes.

The deepening register()s (deepen / deepen3 / deepen4 /
systems_deep) are called first, before any table is read:
they merge data at import time, and a table read before
them would silently miss merged entries (the sprint-23/25/26
lesson). None of the four touches the hub conversations today
— the call is insurance, and the pinned counts below fail
loudly if a merge ever does add one.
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

from echo_kit import collectibles as CX
from echo_kit import hub_life as HL
from echo_kit import timeline as TL

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a hub conversation or change a ripple —
# the generator fails loudly instead of silently writing a short
# table.
EXPECTED_HUB_CONVERSATIONS = 12
EXPECTED_NONEMPTY_PAIRS = 19
EXPECTED_ERASABLE = 11
EXPECTED_NEVER_ERASED = ["hl_conv_far_restored"]
# The erased list per state left (every forward destination out
# of that state erases the same conversations today — each hub
# conversation is available in exactly one state, so leaving
# that state kills it wherever the ripple lands).
EXPECTED_ERASED_BY_FROM = {
    "S1": ["hl_conv_dylan_seam", "hl_conv_ava_bodega"],
    "S2": ["hl_conv_dylan_fracture", "hl_conv_ava_harbor",
           "hl_conv_far_basement"],
    "S3": ["hl_conv_charlie_protest", "hl_conv_ava_wall",
           "hl_conv_far_roof"],
    "S3a": ["hl_conv_dylan_safehouse", "hl_conv_charlie_checkpoint"],
    "S4": ["hl_conv_charlie_south"],
}


def main():
    # -- Cross-checks against the Python directors ------------------
    assert len(HL.HUB_CONVERSATIONS) == EXPECTED_HUB_CONVERSATIONS, \
        "hub conversations are %d, expected %d" % (
            len(HL.HUB_CONVERSATIONS), EXPECTED_HUB_CONVERSATIONS)
    # Every hub conversation is a Conversation row of the merged
    # collectibles table (the session reads that table) — the
    # erasure table must never name an id the journal does not
    # know.
    merged_ids = {c[0] for c in CX.CONVERSATIONS}
    for conv in HL.HUB_CONVERSATIONS:
        assert conv[0] in merged_ids, \
            "hub conversation %s is not in collectibles.CONVERSATIONS" \
            % conv[0]
    # Every hub conversation is available in exactly one state
    # (its states list has one entry) — that is why the erased
    # list depends only on the state left, not the destination.
    for conv in HL.HUB_CONVERSATIONS:
        assert len(conv[4]) == 1, \
            "hub conversation %s is available in %d states, expected 1" \
            % (conv[0], len(conv[4]))

    # -- The ripple map, straight from hub_erased_on_ripple --------
    # (from_state, to_state) -> [conversation ids], forward pairs
    # only; same-state and backward pairs erase nothing (the
    # Python function returns [] for a no-op move, and the
    # manager refuses a backward shift before consulting the
    # table at all).
    ripple_map = {}
    for from_sid in TL.ORDER:
        for to_sid in TL.ORDER:
            if TL.ORDER.index(to_sid) <= TL.ORDER.index(from_sid):
                continue
            erased = HL.hub_erased_on_ripple(from_sid, to_sid)
            if erased:
                ripple_map[(from_sid, to_sid)] = list(erased)
    assert len(ripple_map) == EXPECTED_NONEMPTY_PAIRS, \
        "non-empty ripple pairs are %d, expected %d" % (
            len(ripple_map), EXPECTED_NONEMPTY_PAIRS)
    by_from = {}
    for (from_sid, _to_sid), erased in ripple_map.items():
        by_from.setdefault(from_sid, set()).add(tuple(erased))
    for from_sid, erased_sets in by_from.items():
        assert len(erased_sets) == 1, \
            "ripples out of %s erase different lists by destination: %r" \
            % (from_sid, erased_sets)
    for from_sid, expected in EXPECTED_ERASED_BY_FROM.items():
        assert list(next(iter(by_from[from_sid]))) == expected, \
            "ripples out of %s erase %r, expected %r" % (
                from_sid, next(iter(by_from[from_sid])), expected)
    assert set(by_from) == set(EXPECTED_ERASED_BY_FROM), \
        "states that erase conversations are %r, expected %r" % (
            sorted(by_from), sorted(EXPECTED_ERASED_BY_FROM))
    erasable = sorted({cid for erased in ripple_map.values()
                       for cid in erased})
    assert len(erasable) == EXPECTED_ERASABLE, \
        "erasable conversations are %d, expected %d" % (
            len(erasable), EXPECTED_ERASABLE)
    for cid in EXPECTED_NEVER_ERASED:
        assert cid not in erasable, \
            "conversation %s must never be erased" % cid
    # A talked conversation is never erased (the hub_erased_
    # on_ripple talked filter, applied by the manager in C++
    # against the save's talked_<id> flags): the function must
    # drop it from every pair.
    talked = frozenset("talked_%s" % cid for cid in erasable)
    for (from_sid, to_sid) in ripple_map:
        assert HL.hub_erased_on_ripple(from_sid, to_sid, talked) == [], \
            "ripple %s -> %s must erase nothing once all talked" % (
                from_sid, to_sid)

    # -- Emit the table ----------------------------------------------
    # Pairs sharing an identical erased list share one static
    # array, named after the state left (the list depends only
    # on it today); the switch below still consults the pair,
    # so a future Python change that splits a shared list
    # regenerates into a second array and the pair keeps its
    # own entry.
    distinct_lists = {}
    for erased in ripple_map.values():
        distinct_lists.setdefault(tuple(erased), None)
    array_names = {}
    for erased_tuple in sorted(distinct_lists,
                               key=lambda t: TL.ORDER.index(
                                   next(f for f, e in
                                        EXPECTED_ERASED_BY_FROM.items()
                                        if e == list(t)))):
        from_sid = next(f for f, e in EXPECTED_ERASED_BY_FROM.items()
                        if e == list(erased_tuple))
        array_names[erased_tuple] = "%sErased" % from_sid

    header = """// Ripple-erasure data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_ripple_erasure_data.py
// The Python directors are the source of truth
// (hub_life.py hub_erased_on_ripple, called by
// game_state.py advance_timeline — the hub conversations a
// ripple kills: available in the state the move leaves, not
// available in the state it lands in, not yet talked — 19
// non-empty forward pairs, 11 erasable conversations out of
// the 12 hub conversations; hl_conv_far_restored, the S5-only
// walk, is never erased). This file mirrors every pair, so
// the C++ time-travel manager (code sprint 40) writes the
// same conversation ids into the save's ErasedLog on a shift
// that the Python directors write. Plain member assignment
// is not needed here — the table is static arrays returned
// by a switch, the same shape as
// FEchoTimelineData::GetErasedQuestsForState — so nothing
// here depends on USTRUCT aggregate rules.
//
// Only the 12 HUB_CONVERSATIONS are ever erased. The other
// 70 conversations expire by the conversations_for rule but
// are never written to the Erased log by the Python
// directors, so they are never written by C++ either. A
// conversation that was already talked is never erased
// (the hub_erased_on_ripple talked filter — the manager
// applies it against the save's talked_<id> flags before
// writing), and an id already in the ErasedLog is never
// written twice (the game_state.py dedupe-by-id rule — the
// manager applies it too). The entry written is the same
// FEchoErasedEntry the quest erasures use (id, from state,
// to state) — the Python erased_log entry is an untyped
// (id, from, to) tuple, and the C++ save loader writes the
// entry's id as the first element of the triple either way,
// so a conversation id round-trips exactly like a quest id.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"
#include "EchoRippleErasureData.generated.h"

// Static access to the generated ripple-erasure table.
struct FEchoRippleErasureData
{
\t// The hub conversations a ripple kills: available in
\t// FromState, not available in ToState
\t// (hub_life.py hub_erased_on_ripple). Empty for a
\t// same-state or backward pair (the manager refuses a
\t// backward shift before consulting this table), for a
\t// state no conversation is left behind in (S0, S1a, S1b,
\t// S2a, S5), and for Invalid. The list is the raw table
\t// list — the talked filter and the ErasedLog dedupe are
\t// the caller's job (ATimeTravelManager::
\t// ErasedConversationsForShift applies both), because the
\t// table cannot see the save.
\tstatic const TArray<FName>& GetErasedConversationsForRipple(ETimelineState FromState, ETimelineState ToState);
};
"""

    lines = []
    lines.append("// Ripple-erasure data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_ripple_erasure_data.py")
    lines.append("// Mirrors hub_life.py hub_erased_on_ripple: %d "
                 "non-empty forward pairs, %d erasable hub "
                 "conversations (of %d)."
                 % (len(ripple_map), len(erasable),
                    EXPECTED_HUB_CONVERSATIONS))
    lines.append("")
    lines.append('#include "EchoRippleErasureData.h"')
    lines.append("")
    lines.append("const TArray<FName>& FEchoRippleErasureData::GetErasedConversationsForRipple(ETimelineState FromState, ETimelineState ToState)")
    lines.append("{")
    lines.append("\t// hub_life.py hub_erased_on_ripple, called for")
    lines.append("\t// every forward (from, to) pair in TL.ORDER.")
    lines.append("\t// Pairs sharing a list share one array (each hub")
    lines.append("\t// conversation is available in exactly one state,")
    lines.append("\t// so the list depends only on the state left).")
    lines.append("\tstatic const TArray<FName> None;")
    for erased_tuple, name in sorted(
            array_names.items(),
            key=lambda kv: TL.ORDER.index(
                next(f for f, e in EXPECTED_ERASED_BY_FROM.items()
                     if e == list(kv[0])))):
        ids = ", ".join('TEXT("%s")' % cid for cid in erased_tuple)
        lines.append("\tstatic const TArray<FName> %s = { %s };"
                     % (name, ids))
    lines.append("")
    lines.append("\tswitch (FromState)")
    lines.append("\t{")
    for from_sid in TL.ORDER:
        if from_sid not in by_from:
            continue
        lines.append("\tcase ETimelineState::%s:" % from_sid)
        lines.append("\t\tswitch (ToState)")
        lines.append("\t\t{")
        for to_sid in TL.ORDER:
            if TL.ORDER.index(to_sid) <= TL.ORDER.index(from_sid):
                continue
            erased = ripple_map.get((from_sid, to_sid))
            if not erased:
                continue
            lines.append("\t\tcase ETimelineState::%s: return %s;"
                         % (to_sid, array_names[tuple(erased)]))
        lines.append("\t\tdefault: break;")
        lines.append("\t\t}")
        lines.append("\t\tbreak;")
    lines.append("\tdefault: break;")
    lines.append("\t}")
    lines.append("\treturn None;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public",
                               "EchoRippleErasureData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private",
                               "EchoRippleErasureData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_ripple_erasure_data: wrote %s and %s (%d non-empty "
          "pairs, %d erasable conversations)"
          % (header_path, source_path, len(ripple_map), len(erasable)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
