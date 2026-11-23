"""Generate the C++ anchor data table from the Python directors.

    python3 Kit/tools/gen_anchor_data.py

The Python directors are the source of truth for anchors
(time_travel.py ANCHORS + FIXED_POINTS — 54 anchors, 6 fixed
points). This script mirrors them into
Source/ECHO/Public/EchoAnchorData.h and
Source/ECHO/Private/EchoAnchorData.cpp, so the C++ time-travel
manager (code sprint 9) reads the same 54 anchors the offline
validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any time-travel director change and re-run
cpp_validate.py; the validator counts the generated entries
(54 anchors, 6 fixed points) and checks every anchor id against
the Python table.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import time_travel as TT


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def main():
    anchors = TT.ANCHORS
    fixed_points = TT.FIXED_POINTS
    assert len(anchors) == 54, \
        "expected 54 anchors, found %d" % len(anchors)
    assert len(fixed_points) == 6, \
        "expected 6 fixed points, found %d" % len(fixed_points)
    for aid, spec in anchors.items():
        for key in ("name", "date", "map", "chapter", "unlocked_by"):
            assert key in spec, "anchor %s is missing %r" % (aid, key)
        assert spec["map"], "anchor %s has an empty map" % aid

    header = """// Anchor data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_data.py
// The Python directors are the source of truth (time_travel.py
// ANCHORS + FIXED_POINTS — 54 anchors, 6 fixed points). This file
// mirrors all 54 anchors, so the C++ time-travel manager (code
// sprint 9) reads the same anchors the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// One anchor era (time_travel.py ANCHORS entry). A plain struct,
// not a USTRUCT: the time-travel manager exposes the anchor's
// fields as its own properties and takes the spec by const
// reference.
struct FEchoAnchorSpec
{
\t// Anchor id, e.g. "A2", "R1", "H36".
\tFName AnchorId;

\t// Display name, e.g. "2010, the bodega robbery day".
\tFString Name;

\t// Display date, e.g. "Jan 22, 2010" ("year unstated" for A3).
\tFString Date;

\t// Level the anchor plays on, e.g. "L_Anchor_Bodega2010".
\tFName MapName;

\t// Chapter the anchor belongs to, e.g. "6", "13b+", "18", "T4+".
\t// A trailing "+" means "this chapter and after" (the Python
\t// chapter field); the manager strips it before looking the
\t// chapter up in the chapter map.
\tFName Chapter;

\t// Chapter that opens the anchor, e.g. "13b" (most anchors),
\t// "6" (A1), "17" (A5, 1989 Miami — which in practice also
\t// needs the J17.4 beat, see the manager).
\tFName UnlockedBy;
};

// Static access to the generated anchor + fixed-point tables.
struct FEchoAnchorData
{
\t// All 54 anchors, keyed by anchor id.
\tstatic const TMap<FName, FEchoAnchorSpec>& GetAnchors();

\t// One anchor spec, or nullptr when the id is unknown.
\tstatic const FEchoAnchorSpec* FindAnchor(FName AnchorId);

\t// All 6 fixed points (time_travel.py FIXED_POINTS).
\tstatic const TArray<FName>& GetFixedPoints();

\t// True when the name is one of the 6 fixed points.
\tstatic bool IsFixedPoint(FName Point);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoAnchorSpec> BuildAnchors();
\tstatic TArray<FName> BuildFixedPoints();
};
"""

    lines = []
    lines.append("// Anchor data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_anchor_data.py")
    lines.append("// Mirrors the Python directors: %d anchors + %d fixed points"
                 % (len(anchors), len(fixed_points)))
    lines.append("// (time_travel.py ANCHORS + FIXED_POINTS).")
    lines.append("")
    lines.append('#include "EchoAnchorData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoAnchorSpec>& FEchoAnchorData::GetAnchors()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoAnchorSpec> Anchors = BuildAnchors();")
    lines.append("\treturn Anchors;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoAnchorSpec* FEchoAnchorData::FindAnchor(FName AnchorId)")
    lines.append("{")
    lines.append("\treturn GetAnchors().Find(AnchorId);")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoAnchorData::GetFixedPoints()")
    lines.append("{")
    lines.append("\tstatic TArray<FName> FixedPoints = BuildFixedPoints();")
    lines.append("\treturn FixedPoints;")
    lines.append("}")
    lines.append("")
    lines.append("bool FEchoAnchorData::IsFixedPoint(FName Point)")
    lines.append("{")
    lines.append("\treturn GetFixedPoints().Contains(Point);")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoAnchorSpec> FEchoAnchorData::BuildAnchors()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoAnchorSpec> Anchors;")
    for aid in sorted(anchors):
        spec = anchors[aid]
        lines.append("\t{")
        lines.append("\t\tFEchoAnchorSpec Anchor;")
        lines.append('\t\tAnchor.AnchorId = FName(TEXT("%s"));' % aid)
        lines.append('\t\tAnchor.Name = FString(TEXT("%s"));'
                     % cpp_escape(spec["name"]))
        lines.append('\t\tAnchor.Date = FString(TEXT("%s"));'
                     % cpp_escape(spec["date"]))
        lines.append('\t\tAnchor.MapName = FName(TEXT("%s"));' % spec["map"])
        lines.append('\t\tAnchor.Chapter = FName(TEXT("%s"));'
                     % cpp_escape(spec["chapter"]))
        lines.append('\t\tAnchor.UnlockedBy = FName(TEXT("%s"));'
                     % cpp_escape(spec["unlocked_by"]))
        lines.append("\t\tAnchors.Add(Anchor.AnchorId, Anchor);")
        lines.append("\t}")
    lines.append("\treturn Anchors;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoAnchorData::BuildFixedPoints()")
    lines.append("{")
    lines.append("\tTArray<FName> FixedPoints;")
    for point in fixed_points:
        lines.append('\tFixedPoints.Add(FName(TEXT("%s")));' % point)
    lines.append("\treturn FixedPoints;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoAnchorData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoAnchorData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_anchor_data: wrote %s and %s (%d anchors, %d fixed points)"
          % (header_path, source_path, len(anchors), len(fixed_points)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
