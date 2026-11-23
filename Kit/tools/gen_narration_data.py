"""Generate the C++ narration-caption data table from the Python directors.

    python3 Kit/tools/gen_narration_data.py

The Python directors are the source of truth for the narration
captions (accessibility.py NARRATION: 47 captions for beats with
no dialogue — the scripted losses, the flashes, the ripples).
This script mirrors them into
Source/ECHO/Public/EchoNarrationData.h and
Source/ECHO/Private/EchoNarrationData.cpp, so the C++ TTS engine
(code sprint 48) can enqueue a narration caption for a beat, and
the HUD can resolve a subtitle beat to its caption text, without
hand transcription and without drift.

The live set is 47 captions. If Python adds a narration caption,
the pins below fail loudly — bump them, the way the rescue
generator pins 3 / 11 / 13 / 4 / 4.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any accessibility.py NARRATION change and re-run
cpp_validate.py; the validator parses the generated .cpp back and
compares every caption against the Python table, field for field.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import accessibility as AC

EXPECTED_CAPTIONS = 47


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: non-ASCII characters (the em dash U+2014 and
    the right single quote U+2019 in the captions) become \\u
    escapes — valid in a TEXT() literal on every platform UE 5.8
    targets (wide on Windows, UTF-8 elsewhere)."""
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
    narration = AC.NARRATION
    assert len(narration) == EXPECTED_CAPTIONS, \
        "expected %d narration captions, found %d — bump " \
        "EXPECTED_CAPTIONS if accessibility.py added one" \
        % (EXPECTED_CAPTIONS, len(narration))
    # Every caption names a real beat in the beat tables — the
    # same set validate_accessibility() checks (intro, quest,
    # josh, trials, anchors, trial1, rivers, historic, rescue,
    # epilogue).
    from echo_kit import anchors_beats as AB
    from echo_kit import epilogue as EP
    from echo_kit import historic_beats as HB
    from echo_kit import intro_beats as IB
    from echo_kit import josh_beats as JB
    from echo_kit import quest_beats as QB
    from echo_kit import rescue_anchors as RB
    from echo_kit import rivers_beats as RVB
    from echo_kit import trial1_beats as TB
    from echo_kit import trials_beats as TRB
    all_beats = set()
    for mod in (IB, QB, JB, TRB, AB, TB, RVB, HB, RB, EP):
        beats = getattr(mod, "BEATS", None)
        if beats:
            all_beats |= {b["id"] for b in beats}
    for bid in narration:
        assert bid in all_beats, \
            "narration names unknown beat %s" % bid
    # Captions are bracketed stage directions, never empty, and
    # never carry a "(Flag: ...)" metadata suffix (the TTS
    # engine strips that suffix from dialogue lines, but a
    # narration caption must not need it).
    for bid, caption in narration.items():
        assert caption.startswith("[") and caption.endswith("]"), \
            "narration caption for %s is not a bracketed stage direction" % bid
        assert len(caption) > 2, \
            "narration caption for %s is empty" % bid
        assert " (Flag:" not in caption, \
            "narration caption for %s carries a Flag suffix" % bid

    header = """// Narration-caption data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_narration_data.py
// The Python directors are the source of truth
// (accessibility.py NARRATION). This file mirrors all %d
// captions, so the C++ TTS engine (code sprint 48) can enqueue
// a narration caption for a beat and the HUD can resolve a
// subtitle beat to its caption text. Plain member assignment is
// used throughout, not aggregate initialisation, so nothing here
// depends on USTRUCT aggregate rules.
//
// A caption is a bracketed stage direction, e.g. "[Rain on the
// roof. Black umbrellas. The chapel, in fog.]" — the caption
// text itself, brackets included. The TTS engine strips the
// brackets before speaking (accessibility.py tts_queue calls
// n.strip("[]")); the HUD shows the caption as written.

#pragma once

#include "CoreMinimal.h"

// One narration caption (accessibility.py NARRATION entry):
// the caption for a beat with no dialogue.
struct FEchoNarrationCaption
{
\t// Beat id, e.g. "I03" / "J08.4" / "H21B.1".
\tFName BeatId;

\t// Caption text, brackets included, e.g. "[Isabella hides.
\t// The robbers find her. She cannot be saved — not yet.]".
\tFString Caption;
};

// Static access to the generated narration table.
struct FEchoNarrationData
{
\t// All %d narration captions, in accessibility.py NARRATION
\t// order.
\tstatic const TArray<FEchoNarrationCaption>& GetCaptions();

\t// One caption's text, or nullptr when the beat has no
\t// narration caption.
\tstatic const FString* FindCaption(FName BeatId);

\t// True when the beat has a narration caption.
\tstatic bool HasCaption(FName BeatId);

private:
\t// Builder for the table above (plain member assignment).
\tstatic TArray<FEchoNarrationCaption> BuildCaptions();
};
""" % (len(narration), len(narration))

    lines = []
    lines.append("// Narration-caption data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_narration_data.py")
    lines.append("// Mirrors the Python directors: %d captions"
                 % len(narration))
    lines.append("// (accessibility.py NARRATION).")
    lines.append("")
    lines.append('#include "EchoNarrationData.h"')
    lines.append("")
    lines.append("const TArray<FEchoNarrationCaption>& FEchoNarrationData::GetCaptions()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoNarrationCaption> Captions = BuildCaptions();")
    lines.append("\treturn Captions;")
    lines.append("}")
    lines.append("")
    lines.append("const FString* FEchoNarrationData::FindCaption(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoNarrationCaption& Caption : GetCaptions())")
    lines.append("\t{")
    lines.append("\t\tif (Caption.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Caption.Caption;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("bool FEchoNarrationData::HasCaption(FName BeatId)")
    lines.append("{")
    lines.append("\treturn FindCaption(BeatId) != nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoNarrationCaption> FEchoNarrationData::BuildCaptions()")
    lines.append("{")
    lines.append("\tTArray<FEchoNarrationCaption> Out;")
    for bid, caption in narration.items():
        lines.append("\t{")
        lines.append("\t\tFEchoNarrationCaption Spec;")
        lines.append('\t\tSpec.BeatId = FName(TEXT("%s"));' % bid)
        lines.append('\t\tSpec.Caption = TEXT("%s");' % cpp_escape(caption))
        lines.append("\t\tOut.Add(Spec);")
        lines.append("\t}")
    lines.append("\treturn Out;")
    lines.append("}")
    lines.append("")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoNarrationData.h")
    cpp_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoNarrationData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(cpp_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("gen_narration_data: wrote %s and %s" % (header_path, cpp_path))
    print("  %d narration captions" % len(narration))
    return 0


if __name__ == "__main__":
    sys.exit(main())
