"""Generate the C++ MRQ preset data table from the Python directors.

    python3 Kit/tools/gen_mrq_data.py

The Python directors are the source of truth for Movie Render Queue
presets (cinematics.py MRQ_PRESET_SPECS — one per sequence in
SEQUENCES: preset "MRQ_<name>_1080p_Draft", 1920x1080, 24 fps, EXR,
burn-in on, built by copying MRQ_Gala_1080p_Draft and pointing it at
/Game/ECHO/Cinematics/<name>). This script mirrors them into
Source/ECHO/Public/EchoMRQData.h and
Source/ECHO/Private/EchoMRQData.cpp, so the C++ cinematic director
(code sprint 16) applies the same preset spec the offline
validators check — no hand transcription, no drift.

MRQ presets are EDITOR assets (UMoviePipelineMasterConfig): the
C++ side holds the spec and hands it to the render pipeline — it
does not create the asset. The preset asset itself (one per
sequence, copied from MRQ_Gala_1080p_Draft) is still a laptop
step; see Docs/cpp-mrq-montage-niagara.md.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any cinematic / MRQ director change and re-run
cpp_validate.py; the validator counts the generated entries
(29 presets) and checks every preset name, resolution, fps,
format, and sequence path against the Python table.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import cinematics as CIN


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def main():
    specs = CIN.MRQ_PRESET_SPECS
    assert len(specs) == 29, \
        "expected 29 MRQ preset specs, found %d" % len(specs)
    assert set(specs) == set(CIN.SEQUENCES), \
        "MRQ preset specs do not cover exactly the 29 sequences"
    for name, spec in sorted(specs.items()):
        assert spec["preset"] == "MRQ_%s_1080p_Draft" % name, \
            "MRQ preset for %s is %r, expected MRQ_%s_1080p_Draft" % (
                name, spec["preset"], name)
        assert spec["resolution"] == (1920, 1080), \
            "MRQ preset for %s is not 1920x1080: %r" % (name, spec["resolution"])
        assert spec["fps"] == CIN.FPS, \
            "MRQ preset for %s is not %d fps: %r" % (name, CIN.FPS, spec["fps"])
        assert spec["format"] == "EXR", \
            "MRQ preset for %s is not EXR: %r" % (name, spec["format"])
        assert spec["burn_in"] is True, \
            "MRQ preset for %s has burn-in off" % name
        assert spec["note"].endswith("/Game/ECHO/Cinematics/" + name), \
            "MRQ preset for %s points at the wrong sequence path: %r" % (
                name, spec["note"])

    header = """// MRQ preset data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_mrq_data.py
// The Python directors are the source of truth
// (cinematics.py MRQ_PRESET_SPECS — one per sequence in
// SEQUENCES: preset "MRQ_<name>_1080p_Draft", 1920x1080,
// 24 fps, EXR, burn-in on, copied from MRQ_Gala_1080p_Draft
// and pointed at /Game/ECHO/Cinematics/<name>). This file
// mirrors all 29 preset specs, so the C++ cinematic director
// (code sprint 16) applies the same preset the offline
// validators check. Plain member assignment is used
// throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.
//
// An MRQ preset is an EDITOR asset (UMoviePipelineMasterConfig):
// the C++ side holds the spec and hands it to the render
// pipeline — it does not create the asset. The preset asset
// itself (one per sequence, copied from MRQ_Gala_1080p_Draft)
// is still a laptop step; see
// Docs/cpp-mrq-montage-niagara.md.

#pragma once

#include "CoreMinimal.h"
#include "EchoMRQData.generated.h"

// One sequence's Movie Render Queue preset spec, mirrored from
// cinematics.py MRQ_PRESET_SPECS. The preset asset is named
// MRQ_<SequenceId>_1080p_Draft and lives at
// /Game/ECHO/Cinematics/MRQ_<SequenceId>_1080p_Draft (copied
// from MRQ_Gala_1080p_Draft, pointed at
// /Game/ECHO/Cinematics/<SequenceId>).
USTRUCT(BlueprintType)
struct FEchoMRQPreset
{
	GENERATED_BODY()

	// The sequence this preset renders, e.g. LS_Intro_Funeral.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FName SequenceId = NAME_None;

	// The preset asset name, e.g. MRQ_LS_Intro_Funeral_1080p_Draft.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FName PresetName = NAME_None;

	// Render resolution (1920 x 1080 for every sequence).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	int32 ResolutionX = 1920;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	int32 ResolutionY = 1080;

	// Frames per second (24 — EchoCinematicFPS).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	int32 FrameRate = 24;

	// Output format ("EXR" for every sequence).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FString OutputFormat = TEXT("EXR");

	// Burn-in on (true for every sequence).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	bool bBurnIn = true;

	// The preset this one is copied from (MRQ_Gala_1080p_Draft).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FName SourcePreset = NAME_None;

	// The sequence asset path the preset points at, e.g.
	// /Game/ECHO/Cinematics/LS_Intro_Funeral.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|MRQ")
	FString SequencePath;
};

// The generated MRQ preset table: one preset spec per sequence
// in the directors, in sequence order.
USTRUCT(BlueprintType)
struct FEchoMRQData
{
	GENERATED_BODY()

	// All 29 preset specs.
	static const TArray<FEchoMRQPreset>& GetAllPresets();

	// One sequence's preset spec, or nullptr for an unknown
	// sequence (the 4 referenced sequences have no preset —
	// they are LevelSequence assets, not director-played).
	static const FEchoMRQPreset* FindPresetForSequence(FName SequenceId);

	// One preset by asset name, or nullptr.
	static const FEchoMRQPreset* FindPreset(FName PresetName);
};
"""

    lines = []
    lines.append("// MRQ preset data — implementation (generated).")
    lines.append("")
    lines.append('#include "EchoMRQData.h"')
    lines.append("")
    lines.append("const TArray<FEchoMRQPreset>& FEchoMRQData::GetAllPresets()")
    lines.append("{")
    lines.append("\tstatic const TArray<FEchoMRQPreset> Presets = []")
    lines.append("\t{")
    lines.append("\t\tTArray<FEchoMRQPreset> Out;")
    lines.append("\t\tOut.Reserve(%d);" % len(specs))
    for name in sorted(specs):
        spec = specs[name]
        res_x, res_y = spec["resolution"]
        lines.append("\t\t{")
        lines.append("\t\t\tFEchoMRQPreset Preset;")
        lines.append('\t\t\tPreset.SequenceId = FName(TEXT("%s"));' % name)
        lines.append('\t\t\tPreset.PresetName = FName(TEXT("%s"));' % spec["preset"])
        lines.append("\t\t\tPreset.ResolutionX = %d;" % res_x)
        lines.append("\t\t\tPreset.ResolutionY = %d;" % res_y)
        lines.append("\t\t\tPreset.FrameRate = %d;" % spec["fps"])
        lines.append('\t\t\tPreset.OutputFormat = TEXT("%s");' % spec["format"])
        lines.append("\t\t\tPreset.bBurnIn = %s;" % ("true" if spec["burn_in"] else "false"))
        lines.append('\t\t\tPreset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));')
        lines.append('\t\t\tPreset.SequencePath = TEXT("/Game/ECHO/Cinematics/%s");' % name)
        lines.append("\t\t\tOut.Add(Preset);")
        lines.append("\t\t}")
    lines.append("\t\treturn Out;")
    lines.append("\t}();")
    lines.append("\treturn Presets;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoMRQPreset* FEchoMRQData::FindPresetForSequence(FName SequenceId)")
    lines.append("{")
    lines.append("\tfor (const FEchoMRQPreset& Preset : GetAllPresets())")
    lines.append("\t{")
    lines.append("\t\tif (Preset.SequenceId == SequenceId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Preset;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoMRQPreset* FEchoMRQData::FindPreset(FName PresetName)")
    lines.append("{")
    lines.append("\tfor (const FEchoMRQPreset& Preset : GetAllPresets())")
    lines.append("\t{")
    lines.append("\t\tif (Preset.PresetName == PresetName)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Preset;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")

    out_h = os.path.join(REPO, "Source", "ECHO", "Public", "EchoMRQData.h")
    out_cpp = os.path.join(REPO, "Source", "ECHO", "Private", "EchoMRQData.cpp")
    with open(out_h, "w", encoding="utf-8") as f:
        f.write(header)
    with open(out_cpp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("gen_mrq_data: wrote %d MRQ preset specs" % len(specs))


if __name__ == "__main__":
    main()
