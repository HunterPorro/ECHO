"""Generate the C++ dialogue data table from the Python directors.

    python3 Kit/tools/gen_dialogue_data.py

The Python directors are the source of truth for dialogue
(dialogue.py DIALOGUE tables across the ten beat modules, the
speaker map in accessibility.py, TIMED_SECONDS + CHOICE_EFFECTS
in dialogue.py — plus the extra CHOICE_EFFECTS the deepen /
deepen3 / deepen4 modules merge into dialogue.py through
register(), which the generator calls first, the way the
directors do — and the VO line ids in audio.py vo_lines()).
This script mirrors them into
Source/ECHO/Public/EchoDialogueData.h and
Source/ECHO/Private/EchoDialogueData.cpp, so the C++ dialogue
director (code sprint 23) reads the same 258 beats and 520
choices the offline validators check — no hand transcription,
no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any dialogue director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every beat field-for-field against the Python tables
(speaker, timed seconds, and every choice's id / tag / text /
response / effect flag / followup).

The choice ids follow dialogue.py normalize_choices exactly: the
tag when the tags are unique, "<beat>.<n>" when they are not
(both P05 options are "tender"). The speaker follows
accessibility.py subtitle_for (the per-beat SPEAKERS entry, else
the per-module default). The VO line id for a choice is
"<beat>.<index>" (audio.py vo_lines), 1-based — it is not stored
in the table, the spec computes it, so the id can never drift
from the choice index.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import accessibility as ACC
from echo_kit import dialogue as DLG

# The deepen modules merge extra CHOICE_EFFECTS into dialogue.py
# at import time, through register() — the directors call it
# (anchors_runtime calls D4.register(); audit6 calls all four).
# The generator must do the same BEFORE reading the effects, or
# it writes a table missing those effects (the validator caught
# exactly that: 16 choices across 8 beats whose flags live only
# in deepen/deepen3/deepen4). register() is idempotent, so
# calling it here is safe even when the directors already did.
from echo_kit import deepen as _DP
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4
_DP.register()
_D3.register()
_D4.register()

# (module, order) — the same sources accessibility.subtitle_for
# and audio.vo_lines read, in the same order. The order only
# matters for the generated file's layout; beat ids are unique
# across the ten tables (checked below), so no beat is ever
# overwritten.
SOURCES = (
    ("intro_beats", "text_response_tag"),
    ("quest_beats", "tag_text_response"),
    ("josh_beats", "tag_text_response"),
    ("trials_beats", "tag_text_response"),
    ("anchors_beats", "tag_text_response"),
    ("historic_beats", "tag_text_response"),
    ("rivers_beats", "tag_text_response"),
    ("rescue_anchors", "tag_text_response"),
    ("epilogue", "tag_text_response"),
    ("trial1_beats", "tag_text_response"),
)

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a dialogue beat — the generator fails
# loudly instead of silently writing a short table.
EXPECTED_BEATS = 258
EXPECTED_CHOICES = 520


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII character in the dialogue
    tables is the em dash (U+2014), which becomes a \\u escape —
    valid in a TEXT() literal on every platform UE 5.8 targets
    (wide on Windows, UTF-8 elsewhere)."""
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
    beats = {}  # beat id -> {speaker, timed, choices: [{id, tag, text, response, flag, followup, index}]}
    for module_name, order in SOURCES:
        module = __import__("echo_kit.%s" % module_name, fromlist=["DIALOGUE"])
        for beat_id in sorted(module.DIALOGUE):
            if beat_id in beats:
                raise AssertionError("dialogue beat %s is in two tables" % beat_id)
            raw = module.DIALOGUE[beat_id]
            choices = DLG.normalize_choices(beat_id, raw, order)
            caps = ACC.subtitle_for(beat_id)
            assert len(caps) == len(choices), \
                "subtitle_for(%s) returned %d captions for %d choices" % (beat_id, len(caps), len(choices))
            speaker = caps[0]["speaker"] if caps else ""
            assert speaker, "dialogue beat %s has no speaker" % beat_id
            norm = []
            for cap, choice in zip(caps, choices):
                assert cap["choice_id"] == choice["id"], \
                    "%s choice %d: subtitle id %s != normalised id %s" % (beat_id, choice["index"], cap["choice_id"], choice["id"])
                assert cap["text"] == choice["text"] and cap["response"] == choice["response"], \
                    "%s choice %d: subtitle text drifted from the normalised choice" % (beat_id, choice["index"])
                effect = DLG.effect_for(beat_id, choice["tag"])
                norm.append({
                    "id": choice["id"],
                    "tag": choice["tag"],
                    "text": choice["text"],
                    "response": choice["response"],
                    "flag": effect.get("flag", ""),
                    "followup": effect.get("followup", ""),
                    "index": choice["index"],
                })
            beats[beat_id] = {
                "speaker": speaker,
                "timed": float(DLG.TIMED_SECONDS.get(beat_id, 0.0)),
                "choices": norm,
            }
    total_choices = sum(len(b["choices"]) for b in beats.values())
    assert len(beats) == EXPECTED_BEATS, \
        "expected %d dialogue beats, found %d — bump EXPECTED_BEATS if the Python directors added one" % (EXPECTED_BEATS, len(beats))
    assert total_choices == EXPECTED_CHOICES, \
        "expected %d dialogue choices, found %d — bump EXPECTED_CHOICES if the Python directors added one" % (EXPECTED_CHOICES, total_choices)
    for beat_id, spec in beats.items():
        assert len(spec["choices"]) >= 2, "dialogue beat %s has fewer than 2 choices" % beat_id
        assert spec["choices"][0]["index"] == 1, "dialogue beat %s choices do not start at 1" % beat_id
    # The trust-gated options are never first (dialogue.py
    # available_choices: a low-trust player must still get a real
    # choice) — the generator pins it, the validator re-checks it.
    for (beat_id, tag), _need in sorted(DLG.TRUST_GATED_CHOICES.items()):
        tags = [c["tag"] for c in beats[beat_id]["choices"]]
        assert tag in tags, "TRUST_GATED_CHOICES names unknown option %s/%s" % (beat_id, tag)
        assert tags.index(tag) != 0, "TRUST_GATED_CHOICES %s/%s is the first option" % (beat_id, tag)

    header = """// Dialogue data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_dialogue_data.py
// The Python directors are the source of truth (dialogue.py
// DIALOGUE tables across the ten beat modules, the speaker map
// in accessibility.py, TIMED_SECONDS + CHOICE_EFFECTS in
// dialogue.py, and the VO line ids in audio.py vo_lines() —
// 258 beats, 520 choices). This file mirrors every dialogue
// beat, so the C++ dialogue director (code sprint 23) reads the
// same choices the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// The choice ids follow dialogue.py normalize_choices: the tag
// when the tags are unique, "<beat>.<n>" when they are not
// (both P05 options are "tender"). The VO line id for a choice
// is "<beat>.<index>" (audio.py vo_lines), 1-based — it is not
// stored here, the spec computes it, so the id can never drift
// from the choice index.

#pragma once

#include "CoreMinimal.h"
#include "EchoDialogueData.generated.h"

// One dialogue option (dialogue.py normalize_choices + the
// effect for it, dialogue.py CHOICE_EFFECTS). A USTRUCT, so
// the HUD and the WBP_DialogueChoice widget can read the
// offered list straight off the director.
USTRUCT(BlueprintType)
struct FEchoDialogueChoice
{
\tGENERATED_BODY()

\t// Choice id — the tag when the beat's tags are unique,
\t// "<beat>.<n>" when they are not. This is what the save
\t// records (dialogue.py record_choice records the id).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFName ChoiceId;

\t// Option tag, e.g. "ambush" / "sabotage" (the convoy
\t// branch) or "tender" (a tone-only intro pick). The
\t// effect lookup is by tag, not by id.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFName Tag;

\t// The line as printed on screen (the option text).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFString Text;

\t// The line the game shows back after the pick.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFString Response;

\t// The flag the pick sets (dialogue.py CHOICE_EFFECTS),
\t// or NAME_None for a tone-only pick with no effect.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFName Flag;

\t// The followup line the director prints with the effect
\t// ("FAR: the supplies are ours. ..."), or empty when
\t// the pick has no effect entry.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFString Followup;

\t// 1-based position in the beat's list, as printed
\t// ("1. ...", "2. ..."). The VO line id for this choice
\t// is "<beat>.<index>" (audio.py vo_lines).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tint32 ChoiceIndex = 0;
};

// One dialogue beat: the speaker, the timer, and the options
// (dialogue.py DIALOGUE entry + accessibility.py SPEAKERS).
USTRUCT(BlueprintType)
struct FEchoDialogueSpec
{
\tGENERATED_BODY()

\t// Beat id, e.g. "P02", "Q_FAR_CONVOY.B2", "J13.3".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFName BeatId;

\t// Who is speaking (accessibility.py SPEAKERS, else the
\t// per-module default: Rivers for intro / trials / rivers,
\t// FAR for quests, Josh for josh / anchors / historic /
\t// epilogue). The name is always printed with the line —
\t// colour is never the only way to tell who is speaking.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tFString Speaker;

\t// Seconds to pick before the default fires
\t// (dialogue.py TIMED_SECONDS), or 0 when the beat is
\t// untimed — the player gets as long as they need. The
\t// five timed beats are P02 (10 s), T03 (15 s), T3B.7,
\t// J13.3, and JE.2 (10 s each). The director scales this
\t// by difficulty (accessibility.py effective_timed_seconds:
\t// Story 1.5x, Hard 0.75x, never below 5 s).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tfloat TimedSeconds = 0.0f;

\t// The options, in the order the director prints them.
\t// The full list — the director filters the trust-gated
\t// ones out at open time (available_choices), so this
\t// table never hides an option on its own.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Dialogue")
\tTArray<FEchoDialogueChoice> Choices;

\t// The VO line id for a 1-based choice index
\t// (audio.py vo_lines: "<beat>.<index>"). NAME_None
\t// when the index is out of range. The line id is the
\t// hook, not the audio: no VO has been recorded yet, so
\t// the audio director broadcasts the id and plays the
\t// sound only once one is assigned.
\tFName GetVoLineId(int32 InChoiceIndex) const
\t{
\t\tif (InChoiceIndex < 1 || InChoiceIndex > Choices.Num())
\t\t{
\t\t\treturn NAME_None;
\t\t}
\t\treturn FName(*FString::Printf(TEXT("%s.%d"), *BeatId.ToString(), InChoiceIndex));
\t}
};

// Static access to the generated dialogue table.
struct FEchoDialogueData
{
\t// All 258 dialogue beats, keyed by beat id.
\tstatic const TMap<FName, FEchoDialogueSpec>& GetDialogues();

\t// One dialogue spec, or nullptr when the beat has no dialogue.
\tstatic const FEchoDialogueSpec* FindDialogue(FName BeatId);

\t// One choice of one beat, or nullptr when the beat or the
\t// choice id is unknown. The id is the normalised choice
\t// id (tag, or "<beat>.<n>").
\tstatic const FEchoDialogueChoice* FindChoice(FName BeatId, FName ChoiceId);

private:
\t// Builder for the table above (plain member assignment).
\tstatic TMap<FName, FEchoDialogueSpec> BuildDialogues();
};
"""

    lines = []
    lines.append("// Dialogue data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_dialogue_data.py")
    lines.append("// Mirrors the Python directors: %d beats, %d choices"
                 % (len(beats), total_choices))
    lines.append("// (dialogue.py DIALOGUE + accessibility.py SPEAKERS +")
    lines.append("// TIMED_SECONDS + CHOICE_EFFECTS).")
    lines.append("")
    lines.append('#include "EchoDialogueData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoDialogueSpec>& FEchoDialogueData::GetDialogues()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoDialogueSpec> Dialogues = BuildDialogues();")
    lines.append("\treturn Dialogues;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoDialogueSpec* FEchoDialogueData::FindDialogue(FName BeatId)")
    lines.append("{")
    lines.append("\treturn GetDialogues().Find(BeatId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoDialogueChoice* FEchoDialogueData::FindChoice(FName BeatId, FName ChoiceId)")
    lines.append("{")
    lines.append("\tconst FEchoDialogueSpec* Spec = FindDialogue(BeatId);")
    lines.append("\tif (!Spec)")
    lines.append("\t{")
    lines.append("\t\treturn nullptr;")
    lines.append("\t}")
    lines.append("\tfor (const FEchoDialogueChoice& Choice : Spec->Choices)")
    lines.append("\t{")
    lines.append("\t\tif (Choice.ChoiceId == ChoiceId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Choice;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoDialogueSpec> FEchoDialogueData::BuildDialogues()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoDialogueSpec> Dialogues;")
    for beat_id in sorted(beats):
        spec = beats[beat_id]
        lines.append("\t{")
        lines.append("\t\tFEchoDialogueSpec Dialogue;")
        lines.append('\t\tDialogue.BeatId = FName(TEXT("%s"));' % beat_id)
        lines.append('\t\tDialogue.Speaker = FString(TEXT("%s"));'
                     % cpp_escape(spec["speaker"]))
        lines.append("\t\tDialogue.TimedSeconds = %.1ff;" % spec["timed"])
        for choice in spec["choices"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoDialogueChoice Choice;")
            lines.append('\t\t\tChoice.ChoiceId = FName(TEXT("%s"));' % cpp_escape(choice["id"]))
            lines.append('\t\t\tChoice.Tag = FName(TEXT("%s"));' % cpp_escape(choice["tag"]))
            lines.append('\t\t\tChoice.Text = FString(TEXT("%s"));' % cpp_escape(choice["text"]))
            lines.append('\t\t\tChoice.Response = FString(TEXT("%s"));' % cpp_escape(choice["response"]))
            if choice["flag"]:
                lines.append('\t\t\tChoice.Flag = FName(TEXT("%s"));' % cpp_escape(choice["flag"]))
            else:
                lines.append("\t\t\tChoice.Flag = NAME_None;")
            lines.append('\t\t\tChoice.Followup = FString(TEXT("%s"));' % cpp_escape(choice["followup"]))
            lines.append("\t\t\tChoice.ChoiceIndex = %d;" % choice["index"])
            lines.append("\t\t\tDialogue.Choices.Add(Choice);")
            lines.append("\t\t}")
        lines.append("\t\tDialogues.Add(Dialogue.BeatId, Dialogue);")
        lines.append("\t}")
    lines.append("\treturn Dialogues;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoDialogueData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoDialogueData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_dialogue_data: wrote %s and %s (%d beats, %d choices)"
          % (header_path, source_path, len(beats), total_choices))
    return 0


if __name__ == "__main__":
    sys.exit(main())
