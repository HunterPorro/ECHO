"""Generate the C++ flicker data table from the Python directors.

    python3 Kit/tools/gen_flicker_data.py

The Python directors are the source of truth for Timeline Sight
flickers (anchors_beats.py + historic_beats.py TRIGGERS /
CHECKLIST — the "Three Flickers" checklist beats: A2B.3, A3B.6b,
and every historic quest's H<n>B.3). This script mirrors them
into Source/ECHO/Public/EchoFlickerData.h and
Source/ECHO/Private/EchoFlickerData.cpp, so the C++ Timeline
Sight effect (code sprint 15) highlights the same flicker points
the offline validators check — no hand transcription, no drift.

Each flicker is one checklist objective trigger: its trigger id,
the anchor it belongs to (the beat id's prefix: A2, A3, H1..H40),
the beat id, its location in the anchor map's frame, and its
checklist label. The locations are in the SAME map frame the
patrol routes already use (patrols.py PATROLS coordinates are
fed straight to MoveToLocation as world locations) — a level
built to the Python frame puts the flickers where the directors
say they are. A level built to a different origin will show
them offset by exactly that origin; that is a level-authoring
rule, not a data error.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any flicker-beat director change and re-run
cpp_validate.py; the validator counts the generated entries
(125 flickers: 5 anchor + 120 historic) and checks every
trigger id against the Python tables.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import anchors_beats as AB
from echo_kit import historic_beats as HB


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def anchor_id_for_beat(beat_id):
    """The anchor a beat belongs to: the beat id up to the 'B'.

    "A2B.3" -> "A2", "A3B.6b" -> "A3", "H12B.3" -> "H12".
    """
    return beat_id.split("B", 1)[0]


def collect(module):
    """All (trigger id, anchor id, beat id, location, label)
    flicker points in one module's TRIGGERS + CHECKLIST."""
    labels = {}
    for beat_id, entries in module.CHECKLIST.items():
        for trigger_id, label in entries:
            labels[trigger_id] = label
    points = []
    for trigger_id, spec in module.TRIGGERS.items():
        if "Flicker" not in trigger_id:
            continue
        kind, location, _size, beat_id, _extra, _flags = spec
        assert kind == "objective", \
            "flicker %s is %r, expected 'objective'" % (trigger_id, kind)
        assert trigger_id in labels, \
            "flicker %s has no checklist label" % trigger_id
        points.append((trigger_id, anchor_id_for_beat(beat_id),
                       beat_id, location, labels[trigger_id]))
    return points


def main():
    points = collect(AB) + collect(HB)
    points.sort(key=lambda p: (p[1], p[0]))
    anchor_points = [p for p in points if p[1] in ("A2", "A3")]
    historic_points = [p for p in points if p[1].startswith("H")]
    assert len(anchor_points) == 5, \
        "expected 5 anchor flickers, found %d" % len(anchor_points)
    assert len(historic_points) == 120, \
        "expected 120 historic flickers, found %d" % len(historic_points)
    assert len(points) == 125, \
        "expected 125 flickers, found %d" % len(points)
    for trigger_id, anchor_id, beat_id, location, _label in points:
        assert len(location) == 3, \
            "flicker %s location %r is not (x, y, z)" % (trigger_id, location)
        assert anchor_id in ("A2", "A3") or (
            anchor_id.startswith("H") and anchor_id[1:].isdigit()
            and 1 <= int(anchor_id[1:]) <= 40), \
            "flicker %s beat %s gives unknown anchor %s" % (
                trigger_id, beat_id, anchor_id)

    header = """// Flicker data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_flicker_data.py
// The Python directors are the source of truth
// (anchors_beats.py + historic_beats.py TRIGGERS / CHECKLIST —
// the "Three Flickers" checklist beats: A2B.3, A3B.6b, and every
// historic quest's H<n>B.3). This file mirrors all 125 flicker
// points (5 anchor + 120 historic), so the C++ Timeline Sight
// effect (code sprint 15) highlights the same points the
// offline validators check. Plain member assignment is used
// throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.
//
// A flicker is a point in its anchor map's frame — the same
// frame the patrol routes use, so a level built to the Python
// frame puts it where the directors say it is.

#pragma once

#include "CoreMinimal.h"
#include "EchoFlickerData.generated.h"

// One Timeline Sight flicker: a moment leaking backwards,
// found as a checklist objective (anchors_beats.py /
// historic_beats.py TRIGGERS, kind "objective"). The sight
// effect highlights the flickers of the anchor the player is
// in, in range, up to its highlight budget — the HUD draws
// them from GetVisibleSightPoints, since a point has no actor
// to stencil.
USTRUCT(BlueprintType)
struct FEchoFlickerPoint
{
	GENERATED_BODY()

	// The trigger id, e.g. TRG_A2_Flicker1 / TRG_H1_Flicker1.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName TriggerId = NAME_None;

	// The anchor this flicker belongs to: A2, A3, H1..H40
	// (the beat id's prefix — A2B.3 -> A2, H12B.3 -> H12).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName AnchorId = NAME_None;

	// The checklist beat that owns it, e.g. A2B.3 / H1B.3.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FName BeatId = NAME_None;

	// Location in the anchor map's frame (x, y, z) — the same
	// frame the patrol routes use.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FVector Location = FVector::ZeroVector;

	// The checklist label, e.g. "The door, later tonight".
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|TimelineSight")
	FString Label;
};

// The generated flicker table: every flicker point in the
// directors, in (anchor, trigger) order.
USTRUCT(BlueprintType)
struct FEchoFlickerData
{
	GENERATED_BODY()

	// All 125 flicker points (5 anchor + 120 historic).
	static const TArray<FEchoFlickerPoint>& GetAllFlickers();

	// The flickers of one anchor, in trigger order — or an
	// empty array for an unknown anchor (NAME_None included:
	// the present has no flickers).
	static TArray<FEchoFlickerPoint> FindFlickersForAnchor(FName AnchorId);

	// One flicker by trigger id, or nullptr.
	static const FEchoFlickerPoint* FindFlicker(FName TriggerId);
};
"""

    lines = []
    lines.append("// Flicker data — implementation (generated).")
    lines.append("")
    lines.append('#include "EchoFlickerData.h"')
    lines.append("")
    lines.append("const TArray<FEchoFlickerPoint>& FEchoFlickerData::GetAllFlickers()")
    lines.append("{")
    lines.append("\tstatic const TArray<FEchoFlickerPoint> Flickers = []")
    lines.append("\t{")
    lines.append("\t\tTArray<FEchoFlickerPoint> Points;")
    lines.append("\t\tPoints.Reserve(%d);" % len(points))
    for trigger_id, anchor_id, beat_id, location, label in points:
        lines.append("\t\t{")
        lines.append("\t\t\tFEchoFlickerPoint Point;")
        lines.append('\t\t\tPoint.TriggerId = FName(TEXT("%s"));' % trigger_id)
        lines.append('\t\t\tPoint.AnchorId = FName(TEXT("%s"));' % anchor_id)
        lines.append('\t\t\tPoint.BeatId = FName(TEXT("%s"));' % beat_id)
        lines.append("\t\t\tPoint.Location = FVector(%s, %s, %s);" % (
            location[0], location[1], location[2]))
        lines.append('\t\t\tPoint.Label = TEXT("%s");' % cpp_escape(label))
        lines.append("\t\t\tPoints.Add(Point);")
        lines.append("\t\t}")
    lines.append("\t\treturn Points;")
    lines.append("\t}();")
    lines.append("\treturn Flickers;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoFlickerPoint> FEchoFlickerData::FindFlickersForAnchor(FName AnchorId)")
    lines.append("{")
    lines.append("\tTArray<FEchoFlickerPoint> Found;")
    lines.append("\tfor (const FEchoFlickerPoint& Point : GetAllFlickers())")
    lines.append("\t{")
    lines.append("\t\tif (Point.AnchorId == AnchorId)")
    lines.append("\t\t{")
    lines.append("\t\t\tFound.Add(Point);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Found;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoFlickerPoint* FEchoFlickerData::FindFlicker(FName TriggerId)")
    lines.append("{")
    lines.append("\tfor (const FEchoFlickerPoint& Point : GetAllFlickers())")
    lines.append("\t{")
    lines.append("\t\tif (Point.TriggerId == TriggerId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Point;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    out_h = os.path.join(REPO, "Source", "ECHO", "Public", "EchoFlickerData.h")
    out_cpp = os.path.join(REPO, "Source", "ECHO", "Private", "EchoFlickerData.cpp")
    with open(out_h, "w", encoding="utf-8") as f:
        f.write(header)
    with open(out_cpp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("gen_flicker_data: wrote %d flickers (%d anchor, %d historic)"
          % (len(points), len(anchor_points), len(historic_points)))


if __name__ == "__main__":
    main()
