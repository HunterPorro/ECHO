"""Generate the C++ cinematic + set-piece data tables from the Python directors.

    python3 Kit/tools/gen_cinematic_data.py

The Python directors are the source of truth for cinematics
(cinematics.py SEQUENCES + EXISTING + CINE_META — 29 sequences with
121 shots, 4 referenced sequences built by other modules) and for
set pieces (setpieces.py PIECES + CAMERA_RAILS + the convoy chase —
16 pieces with 97 events, 16 camera rails). This script mirrors
them into:

    Source/ECHO/Public/EchoCinematicData.h
    Source/ECHO/Private/EchoCinematicData.cpp
    Source/ECHO/Public/EchoSetPieceData.h
    Source/ECHO/Private/EchoSetPieceData.cpp

so the C++ cinematic director and set-piece director (code sprint
10) read the same data the offline validators check — no hand
transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any cinematic / set-piece director change and re-run
cpp_validate.py; the validator counts the generated entries
(29 sequences, 121 shots, 4 existing, 16 pieces, 97 events,
16 rails) and checks every Python id is present.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import cinematics as CIN
from echo_kit import setpieces as SP


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def vec3(point):
    """A (x, y, z) tuple as a C++ FVector literal."""
    return "FVector(%s, %s, %s)" % (point[0], point[1], point[2])


def main():
    sequences = CIN.SEQUENCES
    existing = CIN.EXISTING
    meta = CIN.CINE_META
    pieces = SP.PIECES
    rails = SP.CAMERA_RAILS
    assert len(sequences) == 29, \
        "expected 29 cinematic sequences, found %d" % len(sequences)
    assert len(existing) == 4, \
        "expected 4 referenced sequences, found %d" % len(existing)
    assert len(meta) == 29, \
        "expected 29 CINE_META entries, found %d" % len(meta)
    assert len(pieces) == 16, \
        "expected 16 set pieces, found %d" % len(pieces)
    assert len(rails) == 16, \
        "expected 16 camera rails, found %d" % len(rails)
    total_shots = sum(len(s["shots"]) for s in sequences.values())
    total_events = sum(len(p["events"]) for p in pieces.values())
    assert total_shots == 121, \
        "expected 121 shots, found %d" % total_shots
    assert total_events == 97, \
        "expected 97 set-piece events, found %d" % total_events
    for name, spec in sequences.items():
        assert name in meta, "cinematic %s has no CINE_META entry" % name
        assert spec["shots"], "cinematic %s has no shots" % name
        for shot in spec["shots"]:
            assert len(shot) == 11, "cinematic %s shot %s is malformed" % (name, shot[0])
    for name, spec in pieces.items():
        assert spec["events"], "set piece %s has no events" % name
        for event in spec["events"]:
            assert event[2] in SP.EVENT_KINDS, \
                "set piece %s event %s kind %s unknown" % (name, event[1], event[2])
            if event[2] == "camera":
                assert event[3] in rails, \
                    "set piece %s event %s names unknown rail %s" % (name, event[1], event[3])

    cine_header = """// Cinematic data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_cinematic_data.py
// The Python directors are the source of truth (cinematics.py
// SEQUENCES + EXISTING + CINE_META — 29 sequences with 121 shots,
// 4 referenced sequences built by other modules). This file mirrors
// all 29 sequences, so the C++ cinematic director (code sprint 10)
// reads the same data the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// Frames per second of every cinematic (cinematics.py FPS). Shot
// durations are (EndFrame - StartFrame) / CinematicFPS seconds.
constexpr float EchoCinematicFPS = 24.0f;

// One shot inside a cinematic sequence (cinematics.py shot tuple).
// A plain struct, not a USTRUCT: the cinematic director reads the
// spec by const reference and exposes its own properties.
struct FEchoCinematicShot
{
\t// Shot label, e.g. "wide", "casket", "black".
\tFName Label;

\t// Frame range inside the sequence (contiguous from 0, no gaps
\t// or overlaps — the Python validator enforces this).
\tint32 StartFrame = 0;
\tint32 EndFrame = 0;

\t// Camera start / end positions (map coordinates, cm).
\tFVector CamStart = FVector::ZeroVector;
\tFVector CamEnd = FVector::ZeroVector;

\t// Look target start / end positions (map coordinates, cm).
\tFVector TargetStart = FVector::ZeroVector;
\tFVector TargetEnd = FVector::ZeroVector;

\t// Focal length in mm (14-200) and f-stop (1.2-16).
\tfloat FocalMm = 35.0f;
\tfloat FStop = 2.8f;

\t// Move type: static / dolly / crane / arc / handheld.
\tFName Move;

\t// Focus actor by tag (e.g. "Rivers", "Josh", "Ava"), or
\t// NAME_None when the shot holds on a place, not a person.
\tFName FocusActor;

\t// Lighting cue, e.g. "Overcast 1.0", "PortalCore 2.0".
\tFString LightingCue;
};

// One cinematic sequence (cinematics.py SEQUENCES entry).
struct FEchoCinematicSpec
{
\t// Sequence id, e.g. "LS_Intro_Funeral".
\tFName SequenceId;

\t// Level the sequence plays on, e.g. "L_Intro_Funeral".
\tFName MapName;

\t// Chapter the sequence belongs to, e.g. "2", "13b", "19 + E".
\tFString Chapter;

\t// Beat the sequence is tied to, e.g. "R02", "J17.4".
\tFName Beat;

\t// Mockup the sequence points at, e.g. "01-rainy-funeral.png".
\tFString Mockup;

\t// Music cue (audio.MUSIC_CUES), e.g. "funeral", "ripple".
\tFName MusicCue;

\t// Narration subtitle beat (accessibility.NARRATION), e.g. "R02".
\t// The director broadcasts this id; the HUD looks up the caption.
\tFName SubtitleBeat;

\t// Total frames of the sequence (last shot's end).
\tint32 TotalFrames = 0;

\t// The shot list, in frame order.
\tTArray<FEchoCinematicShot> Shots;
};

// A sequence the Python references but does NOT rebuild here
// (cinematics.py EXISTING). It is built by another module as a
// LevelSequence asset; the C++ director refuses to play it and
// says so — playing a LevelSequence needs ULevelSequencePlayer
// wiring on the laptop.
struct FEchoExistingSequence
{
\t// Sequence id, e.g. "LS_Prologue_Unveiling".
\tFName SequenceId;

\t// Level the sequence plays on.
\tFName MapName;

\t// Module that builds it, e.g. "sequence.py".
\tFString BuiltBy;

\t// Total frames.
\tint32 Frames = 0;

\t// What it is, e.g. "Gala reveal, 6 shots".
\tFString Note;
};

// Static access to the generated cinematic tables.
struct FEchoCinematicData
{
\t// All 29 sequences, keyed by sequence id.
\tstatic const TMap<FName, FEchoCinematicSpec>& GetSequences();

\t// One sequence spec, or nullptr when the id is unknown.
\tstatic const FEchoCinematicSpec* FindSequence(FName SequenceId);

\t// All 4 referenced sequences, keyed by sequence id.
\tstatic const TMap<FName, FEchoExistingSequence>& GetExisting();

\t// One referenced sequence, or nullptr when the id is unknown.
\tstatic const FEchoExistingSequence* FindExisting(FName SequenceId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoCinematicSpec> BuildSequences();
\tstatic TMap<FName, FEchoExistingSequence> BuildExisting();
};
"""

    cine_lines = []
    cine_lines.append("// Cinematic data for ECHO (Unreal 5.8).")
    cine_lines.append("//")
    cine_lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    cine_lines.append("//   python3 Kit/tools/gen_cinematic_data.py")
    cine_lines.append("// Mirrors the Python directors: %d sequences (%d shots) + %d referenced"
                 % (len(sequences), total_shots, len(existing)))
    cine_lines.append("// (cinematics.py SEQUENCES + EXISTING + CINE_META).")
    cine_lines.append("")
    cine_lines.append('#include "EchoCinematicData.h"')
    cine_lines.append("")
    cine_lines.append("const TMap<FName, FEchoCinematicSpec>& FEchoCinematicData::GetSequences()")
    cine_lines.append("{")
    cine_lines.append("\tstatic TMap<FName, FEchoCinematicSpec> Sequences = BuildSequences();")
    cine_lines.append("\treturn Sequences;")
    cine_lines.append("}")
    cine_lines.append("")
    cine_lines.append("const FEchoCinematicSpec* FEchoCinematicData::FindSequence(FName SequenceId)")
    cine_lines.append("{")
    cine_lines.append("\treturn GetSequences().Find(SequenceId);")
    cine_lines.append("}")
    cine_lines.append("")
    cine_lines.append("const TMap<FName, FEchoExistingSequence>& FEchoCinematicData::GetExisting()")
    cine_lines.append("{")
    cine_lines.append("\tstatic TMap<FName, FEchoExistingSequence> Existing = BuildExisting();")
    cine_lines.append("\treturn Existing;")
    cine_lines.append("}")
    cine_lines.append("")
    cine_lines.append("const FEchoExistingSequence* FEchoCinematicData::FindExisting(FName SequenceId)")
    cine_lines.append("{")
    cine_lines.append("\treturn GetExisting().Find(SequenceId);")
    cine_lines.append("}")
    cine_lines.append("")
    cine_lines.append("TMap<FName, FEchoCinematicSpec> FEchoCinematicData::BuildSequences()")
    cine_lines.append("{")
    cine_lines.append("\tTMap<FName, FEchoCinematicSpec> Sequences;")
    for name in sorted(sequences):
        spec = sequences[name]
        cine_lines.append("\t{")
        cine_lines.append("\t\tFEchoCinematicSpec Sequence;")
        cine_lines.append('\t\tSequence.SequenceId = FName(TEXT("%s"));' % name)
        cine_lines.append('\t\tSequence.MapName = FName(TEXT("%s"));' % spec["map"])
        cine_lines.append('\t\tSequence.Chapter = FString(TEXT("%s"));'
                         % cpp_escape(spec["chapter"]))
        cine_lines.append('\t\tSequence.Beat = FName(TEXT("%s"));' % spec["beat"])
        cine_lines.append('\t\tSequence.Mockup = FString(TEXT("%s"));'
                         % cpp_escape(spec["mockup"]))
        cine_lines.append('\t\tSequence.MusicCue = FName(TEXT("%s"));' % meta[name]["music_cue"])
        cine_lines.append('\t\tSequence.SubtitleBeat = FName(TEXT("%s"));'
                         % meta[name]["subtitle_beat"])
        cine_lines.append("\t\tSequence.TotalFrames = %d;"
                         % CIN.sequence_frames(name))
        for shot in spec["shots"]:
            label, (f0, f1), cs, ce, ts, te, focal, fstop, move, focus, light = shot
            cine_lines.append("\t\t{")
            cine_lines.append("\t\t\tFEchoCinematicShot Shot;")
            cine_lines.append('\t\t\tShot.Label = FName(TEXT("%s"));' % label)
            cine_lines.append("\t\t\tShot.StartFrame = %d;" % f0)
            cine_lines.append("\t\t\tShot.EndFrame = %d;" % f1)
            cine_lines.append("\t\t\tShot.CamStart = %s;" % vec3(cs))
            cine_lines.append("\t\t\tShot.CamEnd = %s;" % vec3(ce))
            cine_lines.append("\t\t\tShot.TargetStart = %s;" % vec3(ts))
            cine_lines.append("\t\t\tShot.TargetEnd = %s;" % vec3(te))
            cine_lines.append("\t\t\tShot.FocalMm = %.1ff;" % focal)
            cine_lines.append("\t\t\tShot.FStop = %.1ff;" % fstop)
            cine_lines.append('\t\t\tShot.Move = FName(TEXT("%s"));' % move)
            if focus is None:
                cine_lines.append("\t\t\tShot.FocusActor = NAME_None;")
            else:
                cine_lines.append('\t\t\tShot.FocusActor = FName(TEXT("%s"));' % focus)
            cine_lines.append('\t\t\tShot.LightingCue = FString(TEXT("%s"));'
                             % cpp_escape(light))
            cine_lines.append("\t\t\tSequence.Shots.Add(Shot);")
            cine_lines.append("\t\t}")
        cine_lines.append("\t\tSequences.Add(Sequence.SequenceId, Sequence);")
        cine_lines.append("\t}")
    cine_lines.append("\treturn Sequences;")
    cine_lines.append("}")
    cine_lines.append("")
    cine_lines.append("TMap<FName, FEchoExistingSequence> FEchoCinematicData::BuildExisting()")
    cine_lines.append("{")
    cine_lines.append("\tTMap<FName, FEchoExistingSequence> Existing;")
    for name in sorted(existing):
        spec = existing[name]
        cine_lines.append("\t{")
        cine_lines.append("\t\tFEchoExistingSequence ExistingSeq;")
        cine_lines.append('\t\tExistingSeq.SequenceId = FName(TEXT("%s"));' % name)
        cine_lines.append('\t\tExistingSeq.MapName = FName(TEXT("%s"));' % spec["map"])
        cine_lines.append('\t\tExistingSeq.BuiltBy = FString(TEXT("%s"));'
                         % cpp_escape(spec["built_by"]))
        cine_lines.append("\t\tExistingSeq.Frames = %d;" % spec["frames"])
        cine_lines.append('\t\tExistingSeq.Note = FString(TEXT("%s"));'
                         % cpp_escape(spec["note"]))
        cine_lines.append("\t\tExisting.Add(ExistingSeq.SequenceId, ExistingSeq);")
        cine_lines.append("\t}")
    cine_lines.append("\treturn Existing;")
    cine_lines.append("}")

    piece_header = """// Set-piece data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_cinematic_data.py
// The Python directors are the source of truth (setpieces.py
// PIECES + CAMERA_RAILS + the convoy chase — 16 pieces with 97
// events, 16 camera rails). This file mirrors all 16 pieces, so
// the C++ set-piece director (code sprint 10) reads the same data
// the offline validators check.
// Plain member assignment is used throughout, not aggregate
// initialisation, so nothing here depends on USTRUCT aggregate rules.

#pragma once

#include "CoreMinimal.h"

// One staged event inside a set piece (setpieces.py event tuple:
// (t_seconds, label, kind, detail)). Kind is one of destruction /
// camera / slowmo / shake / light / sound / dialogue.
struct FEchoSetPieceEvent
{
\t// Seconds since the piece started (events are in time order).
\tfloat TimeSeconds = 0.0f;

\t// Event label, e.g. "the platform shreds".
\tFString Label;

\t// Event kind, e.g. "destruction", "camera", "slowmo".
\tFName Kind;

\t// Detail: a rail id (camera), a sound / dialogue line, a
\t// destruction description, or a light label. Slowmo and shake
\t// also carry their numbers in the fields below; the detail
\t// string holds the Python repr for traceability.
\tFString Detail;

\t// Slowmo factor (0.05-0.9) and duration in seconds; only
\t// meaningful when Kind is "slowmo".
\tfloat SlowmoFactor = 1.0f;
\tfloat SlowmoSeconds = 0.0f;

\t// Light multiplier; only meaningful when Kind is "light".
\tfloat LightMultiplier = 1.0f;

\t// Shake strength (0-1); only meaningful when Kind is "shake".
\tfloat ShakeStrength = 0.0f;
};

// One set piece (setpieces.py PIECES entry).
struct FEchoSetPieceSpec
{
\t// Piece id, e.g. "severed_line", "convoy_ram".
\tFName PieceId;

\t// Level the piece plays on, e.g. "L_Josh_Riverside".
\tFName MapName;

\t// Beat the piece is tied to, e.g. "J11B.7".
\tFName Beat;

\t// Fail condition, e.g. "spotted by the patrol" — empty for the
\t// four original pieces, which predate the fail field.
\tFString FailCondition;

\t// Checkpoint reset text, e.g. "reset to the J12.1 checkpoint,
\t// back under the bridge" — empty for the four original pieces.
\t// A fail never kills the player: the piece resets to this
\t// checkpoint and can be run again.
\tFString FailReset;

\t// The staged events, in time order.
\tTArray<FEchoSetPieceEvent> Events;
};

// One chase-camera rail (setpieces.py CAMERA_RAILS entry).
struct FEchoCameraRail
{
\t// Rail id, e.g. "convoy_chase_cam".
\tFName RailId;

\t// Level the rail sits on.
\tFName MapName;

\t// Waypoints along the rail (map coordinates, cm).
\tTArray<FVector> Waypoints;
};

// Static access to the generated set-piece tables, plus the
// convoy chase constants (setpieces.py CONVOY_*).
struct FEchoSetPieceData
{
\t// All 16 pieces, keyed by piece id.
\tstatic const TMap<FName, FEchoSetPieceSpec>& GetPieces();

\t// One piece spec, or nullptr when the id is unknown.
\tstatic const FEchoSetPieceSpec* FindPiece(FName PieceId);

\t// The piece tied to a beat, or nullptr when no piece is
\t// staged for that beat (mirrors piece_for_beat).
\tstatic const FEchoSetPieceSpec* FindPieceForBeat(FName BeatId);

\t// All 16 camera rails, keyed by rail id.
\tstatic const TMap<FName, FEchoCameraRail>& GetRails();

\t// One camera rail, or nullptr when the id is unknown.
\tstatic const FEchoCameraRail* FindRail(FName RailId);

\t// The Code Red Convoy chase route (setpieces.py CONVOY_ROUTE):
\t// the ambulance runs west to east, x 0 (the wheel) to x 1500
\t// (the gates), on the convoy road (y -1000).
\tstatic const TArray<FVector>& GetConvoyRoute();

\t// The convoy phases in order: approach / ram / pit / heli /
\t// defib / gates.
\tstatic const TArray<FName>& GetConvoyPhases();

\t// Convoy chase constants (setpieces.py): start speed 1500 cm/s
\t// (~54 km/h), never below 600 cm/s, 5 defib beats to clear
\t// Rivers' vision from 0.2 to 1.0.
\tstatic constexpr float ConvoySpeedStart = 1500.0f;
\tstatic constexpr float ConvoySpeedMin = 600.0f;
\tstatic constexpr int32 ConvoyDefibBeats = 5;

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TMap<FName, FEchoSetPieceSpec> BuildPieces();
\tstatic TMap<FName, FEchoCameraRail> BuildRails();
\tstatic TArray<FVector> BuildConvoyRoute();
\tstatic TArray<FName> BuildConvoyPhases();
};
"""

    piece_lines = []
    piece_lines.append("// Set-piece data for ECHO (Unreal 5.8).")
    piece_lines.append("//")
    piece_lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    piece_lines.append("//   python3 Kit/tools/gen_cinematic_data.py")
    piece_lines.append("// Mirrors the Python directors: %d pieces (%d events) + %d rails"
                 % (len(pieces), total_events, len(rails)))
    piece_lines.append("// (setpieces.py PIECES + CAMERA_RAILS + convoy chase).")
    piece_lines.append("")
    piece_lines.append('#include "EchoSetPieceData.h"')
    piece_lines.append("")
    piece_lines.append("const TMap<FName, FEchoSetPieceSpec>& FEchoSetPieceData::GetPieces()")
    piece_lines.append("{")
    piece_lines.append("\tstatic TMap<FName, FEchoSetPieceSpec> Pieces = BuildPieces();")
    piece_lines.append("\treturn Pieces;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("const FEchoSetPieceSpec* FEchoSetPieceData::FindPiece(FName PieceId)")
    piece_lines.append("{")
    piece_lines.append("\treturn GetPieces().Find(PieceId);")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("const FEchoSetPieceSpec* FEchoSetPieceData::FindPieceForBeat(FName BeatId)")
    piece_lines.append("{")
    piece_lines.append("\tfor (const auto& Pair : GetPieces())")
    piece_lines.append("\t{")
    piece_lines.append("\t\tif (Pair.Value.Beat == BeatId)")
    piece_lines.append("\t\t{")
    piece_lines.append("\t\t\treturn &Pair.Value;")
    piece_lines.append("\t\t}")
    piece_lines.append("\t}")
    piece_lines.append("\treturn nullptr;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("const TMap<FName, FEchoCameraRail>& FEchoSetPieceData::GetRails()")
    piece_lines.append("{")
    piece_lines.append("\tstatic TMap<FName, FEchoCameraRail> Rails = BuildRails();")
    piece_lines.append("\treturn Rails;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("const FEchoCameraRail* FEchoSetPieceData::FindRail(FName RailId)")
    piece_lines.append("{")
    piece_lines.append("\treturn GetRails().Find(RailId);")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("const TArray<FVector>& FEchoSetPieceData::GetConvoyRoute()")
    piece_lines.append("{")
    piece_lines.append("\tstatic TArray<FVector> Route = BuildConvoyRoute();")
    piece_lines.append("\treturn Route;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("const TArray<FName>& FEchoSetPieceData::GetConvoyPhases()")
    piece_lines.append("{")
    piece_lines.append("\tstatic TArray<FName> Phases = BuildConvoyPhases();")
    piece_lines.append("\treturn Phases;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("TMap<FName, FEchoSetPieceSpec> FEchoSetPieceData::BuildPieces()")
    piece_lines.append("{")
    piece_lines.append("\tTMap<FName, FEchoSetPieceSpec> Pieces;")
    for name in sorted(pieces):
        spec = pieces[name]
        fail = spec.get("fail", ("", ""))
        piece_lines.append("\t{")
        piece_lines.append("\t\tFEchoSetPieceSpec Piece;")
        piece_lines.append('\t\tPiece.PieceId = FName(TEXT("%s"));' % name)
        piece_lines.append('\t\tPiece.MapName = FName(TEXT("%s"));' % spec["map"])
        piece_lines.append('\t\tPiece.Beat = FName(TEXT("%s"));' % spec["beat"])
        piece_lines.append('\t\tPiece.FailCondition = FString(TEXT("%s"));'
                         % cpp_escape(fail[0]))
        piece_lines.append('\t\tPiece.FailReset = FString(TEXT("%s"));'
                         % cpp_escape(fail[1]))
        for event in spec["events"]:
            t, label, kind, detail = event
            piece_lines.append("\t\t{")
            piece_lines.append("\t\t\tFEchoSetPieceEvent Event;")
            piece_lines.append("\t\t\tEvent.TimeSeconds = %.1ff;" % t)
            piece_lines.append('\t\t\tEvent.Label = FString(TEXT("%s"));'
                             % cpp_escape(label))
            piece_lines.append('\t\t\tEvent.Kind = FName(TEXT("%s"));' % kind)
            if kind == "slowmo":
                factor, seconds = detail
                piece_lines.append('\t\t\tEvent.Detail = FString(TEXT("(%s, %s)"));'
                                 % (factor, seconds))
                piece_lines.append("\t\t\tEvent.SlowmoFactor = %.2ff;" % factor)
                piece_lines.append("\t\t\tEvent.SlowmoSeconds = %.1ff;" % seconds)
            elif kind == "light":
                light_label, multiplier = detail
                piece_lines.append('\t\t\tEvent.Detail = FString(TEXT("%s"));'
                                 % cpp_escape(light_label))
                piece_lines.append("\t\t\tEvent.LightMultiplier = %.1ff;" % multiplier)
            elif kind == "shake":
                piece_lines.append('\t\t\tEvent.Detail = FString(TEXT("%s"));' % detail)
                piece_lines.append("\t\t\tEvent.ShakeStrength = %.1ff;" % detail)
            else:
                piece_lines.append('\t\t\tEvent.Detail = FString(TEXT("%s"));'
                                 % cpp_escape(detail))
            piece_lines.append("\t\t\tPiece.Events.Add(Event);")
            piece_lines.append("\t\t}")
        piece_lines.append("\t\tPieces.Add(Piece.PieceId, Piece);")
        piece_lines.append("\t}")
    piece_lines.append("\treturn Pieces;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("TMap<FName, FEchoCameraRail> FEchoSetPieceData::BuildRails()")
    piece_lines.append("{")
    piece_lines.append("\tTMap<FName, FEchoCameraRail> Rails;")
    for rid in sorted(rails):
        rail = rails[rid]
        piece_lines.append("\t{")
        piece_lines.append("\t\tFEchoCameraRail Rail;")
        piece_lines.append('\t\tRail.RailId = FName(TEXT("%s"));' % rid)
        piece_lines.append('\t\tRail.MapName = FName(TEXT("%s"));' % rail["map"])
        for point in rail["waypoints"]:
            piece_lines.append("\t\tRail.Waypoints.Add(%s);" % vec3(point))
        piece_lines.append("\t\tRails.Add(Rail.RailId, Rail);")
        piece_lines.append("\t}")
    piece_lines.append("\treturn Rails;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("TArray<FVector> FEchoSetPieceData::BuildConvoyRoute()")
    piece_lines.append("{")
    piece_lines.append("\tTArray<FVector> Route;")
    for point in SP.CONVOY_ROUTE:
        piece_lines.append("\tRoute.Add(%s);" % vec3(point))
    piece_lines.append("\treturn Route;")
    piece_lines.append("}")
    piece_lines.append("")
    piece_lines.append("TArray<FName> FEchoSetPieceData::BuildConvoyPhases()")
    piece_lines.append("{")
    piece_lines.append("\tTArray<FName> Phases;")
    for phase in SP.CONVOY_PHASES:
        piece_lines.append('\tPhases.Add(FName(TEXT("%s")));' % phase)
    piece_lines.append("\treturn Phases;")
    piece_lines.append("}")

    cine_h = os.path.join(REPO, "Source", "ECHO", "Public", "EchoCinematicData.h")
    cine_cpp = os.path.join(REPO, "Source", "ECHO", "Private", "EchoCinematicData.cpp")
    piece_h = os.path.join(REPO, "Source", "ECHO", "Public", "EchoSetPieceData.h")
    piece_cpp = os.path.join(REPO, "Source", "ECHO", "Private", "EchoSetPieceData.cpp")
    with open(cine_h, "w", encoding="utf-8") as fh:
        fh.write(cine_header)
    with open(cine_cpp, "w", encoding="utf-8") as fh:
        fh.write("\n".join(cine_lines) + "\n")
    with open(piece_h, "w", encoding="utf-8") as fh:
        fh.write(piece_header)
    with open(piece_cpp, "w", encoding="utf-8") as fh:
        fh.write("\n".join(piece_lines) + "\n")
    print("gen_cinematic_data: wrote %s, %s, %s, %s "
          "(%d sequences, %d shots, %d referenced, %d pieces, %d events, %d rails)"
          % (cine_h, cine_cpp, piece_h, piece_cpp,
             len(sequences), total_shots, len(existing),
             len(pieces), total_events, len(rails)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
