"""Generate the C++ encounter data table from the Python directors.

    python3 Kit/tools/gen_encounter_data.py

The Python directors are the source of truth for combat (combat.py
COVER_POINTS, the eight ENCOUNTERS tables, combat_fairness.py
FAIRNESS). This script mirrors them into
Source/ECHO/Public/EchoEncounterData.h and
Source/ECHO/Private/EchoEncounterData.cpp, so the C++ encounter
director (code sprint 2) reads the same 72 encounters the
validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any combat director change and re-run
cpp_validate.py; the validator counts the generated entries
(72 specs, 72 cover points, 28 maps).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import combat as CB
from echo_kit import combat_deep as CD1
from echo_kit import combat_deep2 as CD2
from echo_kit import combat_deep3 as CD3
from echo_kit import combat_deep4 as CD4
from echo_kit import combat_deep5 as CD5
from echo_kit import combat_deep6 as CD6
from echo_kit import combat_deep7 as CD7
from echo_kit import combat_fairness as CF
from echo_kit import systems_deep as SD5

KIND_MAP = {
    "stealth": "EEchoEncounterKind::Stealth",
    "stealth_to_firefight": "EEchoEncounterKind::StealthToFirefight",
    "firefight": "EEchoEncounterKind::Firefight",
    "spider": "EEchoEncounterKind::Spider",
    "elevator": "EEchoEncounterKind::Elevator",
}

# Non-ASCII that may appear in the directors' prose, mapped to plain
# ASCII for the C++ string literals. Anything else non-ASCII fails
# loudly instead of silently shipping a mojibake string.
ASCII_MAP = {
    "\u2014": "--", "\u2013": "-", "\u2018": "'", "\u2019": "'",
    "\u201c": '"', "\u201d": '"', "\u2026": "...", "\u00e9": "e",
    "\u00e8": "e", "\u00e0": "a", "\u00fc": "u", "\u00f6": "o",
}


def cpp_str(text):
    """A Python string as a C++ TEXT() literal, ASCII-safe."""
    out = []
    for ch in text:
        if ch in ASCII_MAP:
            out.append(ASCII_MAP[ch])
        elif ord(ch) < 32 or ord(ch) > 126:
            raise ValueError("unmapped non-ASCII character %r in %r"
                             % (ch, text[:60]))
        elif ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        else:
            out.append(ch)
    return 'TEXT("%s")' % "".join(out)


def fname(value):
    return "FName(%s)" % cpp_str("" if value is None else str(value))


def waves_literal(waves):
    return "{%s}" % ", ".join(str(int(w)) for w in waves)


def main():
    all_encounters = {}
    for mod in (SD5, CD1, CD2, CD3, CD4, CD5, CD6, CD7):
        all_encounters.update(mod.ENCOUNTERS)
    assert len(all_encounters) == 72, \
        "expected 72 encounters, found %d" % len(all_encounters)
    assert set(all_encounters) == set(CF.FAIRNESS), \
        "fairness does not cover exactly the 72 encounters"
    total_cover = sum(len(v) for v in CB.COVER_POINTS.values())
    assert total_cover == 72, \
        "expected 72 cover points, found %d" % total_cover

    header = """// Encounter data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_encounter_data.py
// The Python directors are the source of truth (combat.py
// COVER_POINTS, the eight ENCOUNTERS tables, combat_fairness.py
// FAIRNESS). This file mirrors all 72 encounters, their fairness
// entries, and all 72 cover points, so the C++ encounter director
// (code sprint 2) reads the same data the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"
#include "EchoCombatTypes.h"

// Static access to the generated encounter + cover tables.
struct FEchoEncounterData
{
\t// All 72 encounter specs, keyed by encounter id.
\tstatic const TMap<FName, FEchoEncounterSpec>& GetEncounterSpecs();

\t// One encounter spec, or nullptr when the id is unknown.
\tstatic const FEchoEncounterSpec* FindEncounterSpec(FName EncounterId);

\t// All 72 cover points, grouped by map name.
\tstatic const TMap<FName, TArray<FEchoCoverPoint>>& GetCoverPoints();

\t// Cover points for one map, or nullptr when the map is unknown.
\tstatic const TArray<FEchoCoverPoint>* FindCoverPoints(FName MapName);

private:
\t// Builders for the two tables above (plain member assignment).
\tstatic TMap<FName, FEchoEncounterSpec> BuildEncounterSpecs();
\tstatic TMap<FName, TArray<FEchoCoverPoint>> BuildCoverPoints();
};
"""

    lines = []
    lines.append("// Encounter data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_encounter_data.py")
    lines.append("// Mirrors the Python directors: %d encounter specs, %d cover"
                 % (len(all_encounters), total_cover))
    lines.append("// points across %d maps, one fairness entry per encounter."
                 % len(CB.COVER_POINTS))
    lines.append("")
    lines.append('#include "EchoEncounterData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoEncounterSpec>& FEchoEncounterData::GetEncounterSpecs()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoEncounterSpec> Specs = BuildEncounterSpecs();")
    lines.append("\treturn Specs;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoEncounterSpec* FEchoEncounterData::FindEncounterSpec(FName EncounterId)")
    lines.append("{")
    lines.append("\treturn GetEncounterSpecs().Find(EncounterId);")
    lines.append("}")
    lines.append("")
    lines.append("const TMap<FName, TArray<FEchoCoverPoint>>& FEchoEncounterData::GetCoverPoints()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, TArray<FEchoCoverPoint>> Cover = BuildCoverPoints();")
    lines.append("\treturn Cover;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoCoverPoint>* FEchoEncounterData::FindCoverPoints(FName MapName)")
    lines.append("{")
    lines.append("\treturn GetCoverPoints().Find(MapName);")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoEncounterSpec> FEchoEncounterData::BuildEncounterSpecs()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoEncounterSpec> Specs;")
    for eid in sorted(all_encounters):
        enc = all_encounters[eid]
        fair = CF.FAIRNESS[eid]
        lines.append("\t{")
        lines.append("\t\tFEchoEncounterSpec Spec;")
        lines.append("\t\tSpec.EncounterId = %s;" % fname(eid))
        lines.append("\t\tSpec.BeatId = %s;" % fname(enc["beat"]))
        lines.append("\t\tSpec.MapName = %s;" % fname(enc["map"]))
        lines.append("\t\tSpec.Chapter = %s;" % fname(enc["chapter"]))
        lines.append("\t\tSpec.Kind = %s;" % KIND_MAP[enc["kind"]])
        lines.append("\t\tSpec.ShooterProfile = %s;" % fname(enc.get("shooter")))
        lines.append("\t\tSpec.WeaponId = %s;" % fname(enc.get("weapon")))
        waves = enc["waves"]
        # Older modules key the middle mode "standard"; difficulty.py
        # keeps "standard" as an alias for "normal" only.
        normal_waves = waves.get("normal", waves.get("standard"))
        lines.append("\t\tSpec.StoryWaves = %s;" % waves_literal(waves["story"]))
        lines.append("\t\tSpec.NormalWaves = %s;" % waves_literal(normal_waves))
        lines.append("\t\tSpec.HardWaves = %s;" % waves_literal(waves["hard"]))
        cover = ", ".join(fname(c) for c in enc.get("cover") or [])
        lines.append("\t\tSpec.CoverPoints = {%s};" % cover)
        # The 10 oldest encounters (systems_deep) predate per-encounter
        # detection data: detection None means the combat.py globals
        # (range 2000 cm, half-angle 55 deg). A missing checkpoint or
        # cover list means the same — NAME_None / empty, and the
        # director treats those enemies as position-unknown
        # (see Docs/cpp-combat.md).
        det = enc.get("detection") or {}
        lines.append("\t\tSpec.DetectionRangeCm = %.1ff;"
                     % float(det.get("range_cm", CB.DETECTION_RANGE)))
        lines.append("\t\tSpec.DetectionConeDeg = %.1ff;"
                     % float(det.get("cone_deg", CB.DETECTION_HALF_ANGLE)))
        lines.append("\t\tSpec.CheckpointBeat = %s;" % fname(enc.get("checkpoint")))
        lines.append("\t\tSpec.Fairness.VisibleCue = %s;" % cpp_str(fair["visible_cue"]))
        lines.append("\t\tSpec.Fairness.WarningSeconds = %.1ff;"
                     % float(fair["warning_seconds"]))
        lines.append("\t\tSpec.Fairness.EscapeRoute = %s;" % cpp_str(fair["escape_route"]))
        lines.append("\t\tSpecs.Add(Spec.EncounterId, Spec);")
        lines.append("\t}")
    lines.append("\treturn Specs;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, TArray<FEchoCoverPoint>> FEchoEncounterData::BuildCoverPoints()")
    lines.append("{")
    lines.append("\tTMap<FName, TArray<FEchoCoverPoint>> Cover;")
    for map_name in sorted(CB.COVER_POINTS):
        lines.append("\t{")
        lines.append("\t\tTArray<FEchoCoverPoint> Points;")
        for label, centre, kind in CB.COVER_POINTS[map_name]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoCoverPoint Point;")
            lines.append("\t\t\tPoint.Label = %s;" % fname(label))
            lines.append("\t\t\tPoint.Location = FVector(%.1ff, %.1ff, %.1ff);"
                         % (float(centre[0]), float(centre[1]), float(centre[2])))
            lines.append("\t\t\tPoint.bHigh = %s;" % ("true" if kind == "high" else "false"))
            lines.append("\t\t\tPoints.Add(Point);")
            lines.append("\t\t}")
        lines.append("\t\tCover.Add(%s, Points);" % fname(map_name))
        lines.append("\t}")
    lines.append("\treturn Cover;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoEncounterData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoEncounterData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_encounter_data: wrote %s (%d specs) and %s (%d cover points, %d maps)"
          % (header_path, len(all_encounters), source_path,
             total_cover, len(CB.COVER_POINTS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
