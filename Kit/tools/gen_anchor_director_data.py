"""Generate the C++ anchor-director data table from the Python directors.

    python3 Kit/tools/gen_anchor_director_data.py

The Python directors are the source of truth for anchor state
(time_travel.py MICRO_RIPPLES, anchors_beats.py /
historic_beats.py BEAT_EFFECTS, and the anchor arrival beats).
This script mirrors them into
Source/ECHO/Public/EchoAnchorDirectorData.h and
Source/ECHO/Private/EchoAnchorDirectorData.cpp, so the C++
anchor director (code sprint 25) reads the same ripples, beat
effects, arrival beats, and anchor order the offline validators
check — no hand transcription, no drift.

The live micro-ripple set is 57, not 49: time_travel.py
MICRO_RIPPLES holds 49, and deepen4.py holds 8 more
(take_spare_key, read_name, and six historic ones), merged into
the shared table by deepen4.register() — which the directors
call at import time (anchors_runtime.py, historic_runtime.py).
The generator calls register() first, the way the dialogue
generator does (sprint 23 lesson: effect flags live in the
deepen/deepen3/deepen4 register() merges), and asserts the
merged total. If Python adds a ripple, a beat effect, an anchor,
or an arrival beat, the pins below fail loudly — bump them,
the way the quest generator pins 97 / 302 / 332 / 634.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any time-travel / anchors / historic director change
and re-run cpp_validate.py; the validator parses the generated
.cpp back and compares every field against the Python tables.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import time_travel as TT
from echo_kit import anchors_beats as AB
from echo_kit import historic_beats as HB
from echo_kit import trials_beats as TB
from echo_kit import trial1_beats as T1
from echo_kit import josh_beats as JB
from echo_kit import rescue_anchors as RA
from echo_kit import deepen4 as _D4

# deepen4.register() merges its 8 micro-ripples into
# TT.MICRO_RIPPLES (see the module docstring). Call it first,
# the way the directors do — otherwise the table is 8 short
# and the A4B.7c read_name ripple is missing.
_D4.register()

EXPECTED_RIPPLES = 57
EXPECTED_BEAT_EFFECTS = 48
EXPECTED_ARRIVAL_BEATS = 54

# Anchor id -> arrival beat id. The arrival beat is the anchor
# chapter's first beat: the "Arrival" beat on the anchor's map.
# Two exceptions to the "<anchor>B.1" rule: A1 revisits Trial 1,
# whose arrival beat is "B01", and A5 is 1989 Miami, whose
# arrival beat is the ch. 18 opener "J18.1" (josh_beats.py).
ARRIVAL_BEATS = {
    "A1": "B01",
    "A2": "A2B.1", "A3": "A3B.1", "A4": "A4B.1", "A5": "J18.1",
    "A6": "T2B.1", "A7": "T3B.1", "A8": "T4B.1", "A9": "T5B.1",
    "A10": "T6B.1", "A11": "T7B.1",
    "R1": "R1B.1", "R2": "R2B.1", "R3": "R3B.1",
}
for _n in range(1, 41):
    ARRIVAL_BEATS["H%d" % _n] = "H%dB.1" % _n

# Anchor id -> the Python BEATS list its arrival beat lives in
# (for the existence + map check below).
_ARRIVAL_SOURCES = {
    "A1": T1.BEATS,
    "A2": AB.BEATS, "A3": AB.BEATS, "A4": AB.BEATS,
    "A5": JB.BEATS,
    "A6": TB.BEATS, "A7": TB.BEATS, "A8": TB.BEATS,
    "A9": TB.BEATS, "A10": TB.BEATS, "A11": TB.BEATS,
    "R1": RA.BEATS, "R2": RA.BEATS, "R3": RA.BEATS,
}
for _n in range(1, 41):
    _ARRIVAL_SOURCES["H%d" % _n] = HB.BEATS


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: non-ASCII characters (the em dash U+2014 in
    the ripple effects) become \\u escapes — valid in a TEXT()
    literal on every platform UE 5.8 targets (wide on Windows,
    UTF-8 elsewhere)."""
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
    ripples = TT.MICRO_RIPPLES
    assert len(ripples) == EXPECTED_RIPPLES, \
        "expected %d micro-ripples (time_travel + deepen4.register()), found %d — bump EXPECTED_RIPPLES if the Python directors added one" % (EXPECTED_RIPPLES, len(ripples))
    for (aid, act), (flag, effect) in ripples.items():
        assert aid in TT.ANCHORS, "micro-ripple %r names unknown anchor %s" % (act, aid)
        assert flag and effect, "micro-ripple (%s, %s) has an empty flag or effect" % (aid, act)

    # Beat effects: every anchors_beats / historic_beats
    # BEAT_EFFECTS entry that carries a micro_ripple or a
    # fixed_point (flag-only entries — A4B.4 echo_chicago_photo,
    # H2B.7 echo_medici_coin — are collectible flags, not
    # ripples, and stay with the chapter directors). Each
    # ripple key must exist in the merged MICRO_RIPPLES — this
    # is the check that catches a BEAT_EFFECTS entry pointing
    # at a ripple nobody registered.
    beat_effects = []
    for source in (AB.BEAT_EFFECTS, HB.BEAT_EFFECTS):
        for bid, fx in source.items():
            if "micro_ripple" not in fx and "fixed_point" not in fx:
                continue
            aid, act = fx.get("micro_ripple", (None, None))
            point = fx.get("fixed_point")
            if aid is not None:
                assert (aid, act) in ripples, \
                    "beat %s names unregistered micro-ripple (%s, %s)" % (bid, aid, act)
            if point is not None:
                assert point in TT.FIXED_POINTS, \
                    "beat %s names unknown fixed point %s" % (bid, point)
            beat_effects.append((bid, aid, act, point))
    beat_effects.sort()
    assert len(beat_effects) == EXPECTED_BEAT_EFFECTS, \
        "expected %d beat effects, found %d — bump EXPECTED_BEAT_EFFECTS if the Python directors added one" % (EXPECTED_BEAT_EFFECTS, len(beat_effects))

    # Arrival beats: one per anchor, and each must exist in its
    # Python BEATS list — on the anchor's own map, where the
    # beat dict carries one (Trial 1's B01 and the rescue beats
    # carry no map field; the map is implicit there).
    assert len(ARRIVAL_BEATS) == EXPECTED_ARRIVAL_BEATS, \
        "expected %d arrival beats, found %d" % (EXPECTED_ARRIVAL_BEATS, len(ARRIVAL_BEATS))
    assert set(ARRIVAL_BEATS) == set(TT.ANCHORS), \
        "arrival beats must cover exactly the 54 anchors (missing %s, extra %s)" % (
            sorted(set(TT.ANCHORS) - set(ARRIVAL_BEATS)),
            sorted(set(ARRIVAL_BEATS) - set(TT.ANCHORS)))
    for aid, bid in ARRIVAL_BEATS.items():
        beats = _ARRIVAL_SOURCES[aid]
        found = [b for b in beats if b["id"] == bid]
        assert len(found) == 1, \
            "arrival beat %s for anchor %s not found exactly once in its Python BEATS list" % (bid, aid)
        if "map" in found[0]:
            assert found[0]["map"] == TT.ANCHORS[aid]["map"], \
                "arrival beat %s is on map %s, anchor %s is on %s" % (
                    bid, found[0]["map"], aid, TT.ANCHORS[aid]["map"])

    anchor_order = list(TT.ANCHORS)
    assert len(anchor_order) == 54, \
        "expected 54 anchors in ANCHORS order, found %d" % len(anchor_order)

    header = """// Anchor-director data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_director_data.py
// The Python directors are the source of truth
// (time_travel.py MICRO_RIPPLES after deepen4.register(),
// anchors_beats.py / historic_beats.py BEAT_EFFECTS, and the
// anchor arrival beats). This file mirrors all %d micro-ripples,
// %d beat effects, and %d arrival beats, so the C++ anchor
// director (code sprint 25) reads the same anchor state the
// offline validators check. Plain member assignment is used
// throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// One micro-ripple (time_travel.py MICRO_RIPPLES entry, after
// deepen4.register() merges its 8): a small act in an anchor
// that changes a FACT in the present, never the macro state.
// A plain struct, not a USTRUCT: the anchor director exposes
// the ripple's fields as its own properties and takes the spec
// by const reference.
struct FEchoMicroRippleSpec
{
\t// Anchor id, e.g. "A2", "H36".
\tFName AnchorId;

\t// Act id, e.g. "warn_shopkeeper", "save_tesla".
\tFName Act;

\t// Save flag set when the act is done, e.g.
\t// "warned_shopkeeper", "saved_tesla".
\tFName Flag;

\t// Present-state effect text, e.g. "The shopkeeper's store
\t// is open in the present." Shown by the HUD when the ripple
\t// lands.
\tFString Effect;
};

// One beat effect (anchors_beats.py / historic_beats.py
// BEAT_EFFECTS entry that carries a micro_ripple or a
// fixed_point): which beat applies which ripple, or which
// fixed point it touches. Flag-only entries (A4B.4
// echo_chicago_photo, H2B.7 echo_medici_coin) are collectible
// flags, not ripples, and are NOT here — they stay with the
// chapter directors.
struct FEchoAnchorBeatEffect
{
\t// Beat id, e.g. "A2B.6", "H1B.8", "A3B.7".
\tFName BeatId;

\t// The micro-ripple this beat applies, or NAME_None when
\t// the beat applies no ripple (A3B.7).
\tFName MicroRippleAnchor;

\t// The act this beat applies, or NAME_None.
\tFName MicroRippleAct;

\t// The fixed point this beat touches, or NAME_None when
\t// the beat touches none (every beat but A3B.7).
\tFName FixedPoint;
};

// Static access to the generated anchor-director tables.
struct FEchoAnchorDirectorData
{
\t// All %d micro-ripples, in time_travel.py insertion order
\t// (deepen4's 8 appended by register()).
\tstatic const TArray<FEchoMicroRippleSpec>& GetMicroRipples();

\t// One micro-ripple spec, or nullptr when the (anchor, act)
\t// pair is unknown.
\tstatic const FEchoMicroRippleSpec* FindMicroRipple(FName AnchorId, FName Act);

\t// The ripples of one anchor, in table order.
\tstatic TArray<FEchoMicroRippleSpec> GetRipplesForAnchor(FName AnchorId);

\t// All %d beat effects, sorted by beat id.
\tstatic const TArray<FEchoAnchorBeatEffect>& GetBeatEffects();

\t// One beat's effect, or nullptr when the beat applies no
\t// ripple and touches no fixed point.
\tstatic const FEchoAnchorBeatEffect* FindBeatEffect(FName BeatId);

\t// Anchor id -> arrival beat id (54 entries: the anchor
\t// chapter's first beat, on the anchor's map).
\tstatic const TMap<FName, FName>& GetArrivalBeats();

\t// One anchor's arrival beat id, or NAME_None when the
\t// anchor is unknown (never for the 54 — every anchor has
\t// one in the data).
\tstatic FName FindArrivalBeat(FName AnchorId);

\t// All 54 anchor ids, in time_travel.py ANCHORS order
\t// (A1..A11, R1..R3, H1..H40) — the order the HUD anchor
\t// list shows them in. A TMap's iteration order is not the
\t// Python order, so the list lives here, not in
\t// FEchoAnchorData.
\tstatic const TArray<FName>& GetAnchorOrder();

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TArray<FEchoMicroRippleSpec> BuildMicroRipples();
\tstatic TArray<FEchoAnchorBeatEffect> BuildBeatEffects();
\tstatic TMap<FName, FName> BuildArrivalBeats();
\tstatic TArray<FName> BuildAnchorOrder();
};
""" % (len(ripples), len(beat_effects), len(ARRIVAL_BEATS),
       len(ripples), len(beat_effects))

    lines = []
    lines.append("// Anchor-director data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_anchor_director_data.py")
    lines.append("// Mirrors the Python directors: %d micro-ripples, %d beat effects,"
                 % (len(ripples), len(beat_effects)))
    lines.append("// %d arrival beats, 54 anchors in ANCHORS order"
                 % len(ARRIVAL_BEATS))
    lines.append("// (time_travel.py MICRO_RIPPLES after deepen4.register(),")
    lines.append("// anchors_beats.py / historic_beats.py BEAT_EFFECTS).")
    lines.append("")
    lines.append('#include "EchoAnchorDirectorData.h"')
    lines.append("")
    lines.append("const TArray<FEchoMicroRippleSpec>& FEchoAnchorDirectorData::GetMicroRipples()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoMicroRippleSpec> Ripples = BuildMicroRipples();")
    lines.append("\treturn Ripples;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoMicroRippleSpec* FEchoAnchorDirectorData::FindMicroRipple(FName AnchorId, FName Act)")
    lines.append("{")
    lines.append("\tfor (const FEchoMicroRippleSpec& Ripple : GetMicroRipples())")
    lines.append("\t{")
    lines.append("\t\tif (Ripple.AnchorId == AnchorId && Ripple.Act == Act)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Ripple;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoMicroRippleSpec> FEchoAnchorDirectorData::GetRipplesForAnchor(FName AnchorId)")
    lines.append("{")
    lines.append("\tTArray<FEchoMicroRippleSpec> Out;")
    lines.append("\tfor (const FEchoMicroRippleSpec& Ripple : GetMicroRipples())")
    lines.append("\t{")
    lines.append("\t\tif (Ripple.AnchorId == AnchorId)")
    lines.append("\t\t{")
    lines.append("\t\t\tOut.Add(Ripple);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Out;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoAnchorBeatEffect>& FEchoAnchorDirectorData::GetBeatEffects()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoAnchorBeatEffect> Effects = BuildBeatEffects();")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAnchorBeatEffect* FEchoAnchorDirectorData::FindBeatEffect(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoAnchorBeatEffect& Effect : GetBeatEffects())")
    lines.append("\t{")
    lines.append("\t\tif (Effect.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Effect;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TMap<FName, FName>& FEchoAnchorDirectorData::GetArrivalBeats()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FName> ArrivalBeats = BuildArrivalBeats();")
    lines.append("\treturn ArrivalBeats;")
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoAnchorDirectorData::FindArrivalBeat(FName AnchorId)")
    lines.append("{")
    lines.append("\tconst FName* Found = GetArrivalBeats().Find(AnchorId);")
    lines.append("\treturn Found ? *Found : NAME_None;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoAnchorDirectorData::GetAnchorOrder()")
    lines.append("{")
    lines.append("\tstatic TArray<FName> Order = BuildAnchorOrder();")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoMicroRippleSpec> FEchoAnchorDirectorData::BuildMicroRipples()")
    lines.append("{")
    lines.append("\tTArray<FEchoMicroRippleSpec> Ripples;")
    for (aid, act), (flag, effect) in ripples.items():
        lines.append("\t{")
        lines.append("\t\tFEchoMicroRippleSpec Ripple;")
        lines.append('\t\tRipple.AnchorId = FName(TEXT("%s"));' % aid)
        lines.append('\t\tRipple.Act = FName(TEXT("%s"));' % act)
        lines.append('\t\tRipple.Flag = FName(TEXT("%s"));' % flag)
        lines.append('\t\tRipple.Effect = FString(TEXT("%s"));' % cpp_escape(effect))
        lines.append("\t\tRipples.Add(Ripple);")
        lines.append("\t}")
    lines.append("\treturn Ripples;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoAnchorBeatEffect> FEchoAnchorDirectorData::BuildBeatEffects()")
    lines.append("{")
    lines.append("\tTArray<FEchoAnchorBeatEffect> Effects;")
    for bid, aid, act, point in beat_effects:
        lines.append("\t{")
        lines.append("\t\tFEchoAnchorBeatEffect Effect;")
        lines.append('\t\tEffect.BeatId = FName(TEXT("%s"));' % bid)
        if aid is None:
            lines.append("\t\tEffect.MicroRippleAnchor = NAME_None;")
            lines.append("\t\tEffect.MicroRippleAct = NAME_None;")
        else:
            lines.append('\t\tEffect.MicroRippleAnchor = FName(TEXT("%s"));' % aid)
            lines.append('\t\tEffect.MicroRippleAct = FName(TEXT("%s"));' % act)
        if point is None:
            lines.append("\t\tEffect.FixedPoint = NAME_None;")
        else:
            lines.append('\t\tEffect.FixedPoint = FName(TEXT("%s"));' % point)
        lines.append("\t\tEffects.Add(Effect);")
        lines.append("\t}")
    lines.append("\treturn Effects;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FName> FEchoAnchorDirectorData::BuildArrivalBeats()")
    lines.append("{")
    lines.append("\tTMap<FName, FName> ArrivalBeats;")
    for aid in anchor_order:
        lines.append('\tArrivalBeats.Add(FName(TEXT("%s")), FName(TEXT("%s")));'
                     % (aid, ARRIVAL_BEATS[aid]))
    lines.append("\treturn ArrivalBeats;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoAnchorDirectorData::BuildAnchorOrder()")
    lines.append("{")
    lines.append("\tTArray<FName> Order;")
    for aid in anchor_order:
        lines.append('\tOrder.Add(FName(TEXT("%s")));' % aid)
    lines.append("\treturn Order;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoAnchorDirectorData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoAnchorDirectorData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_anchor_director_data: wrote %s and %s (%d micro-ripples, %d beat effects, %d arrival beats)"
          % (header_path, source_path, len(ripples), len(beat_effects), len(ARRIVAL_BEATS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
