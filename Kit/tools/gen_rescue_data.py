"""Generate the C++ rescue-director data table from the Python directors.

    python3 Kit/tools/gen_rescue_data.py

The Python directors are the source of truth for the rescue side
quests (rescue_anchors.py QUESTS / BEATS / TRIGGERS / CHECKLIST /
DIALOGUE). This script mirrors them into
Source/ECHO/Public/EchoRescueData.h and
Source/ECHO/Private/EchoRescueData.cpp, so the C++ rescue
director (code sprint 47) reads the same quests, beats, triggers,
checklist entries, and dialogue options the offline validators
check — no hand transcription, no drift.

The live set is 3 quests, 11 beats, 13 triggers, 4 checklist
entries, 4 dialogue options. If Python adds a rescue quest, a
beat, a trigger, or a dialogue option, the pins below fail loudly
— bump them, the way the quest generator pins 97 / 302 / 332 / 634.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any rescue_anchors.py change and re-run
cpp_validate.py; the validator parses the generated .cpp back and
compares every field against the Python tables.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import rescue_anchors as RA
from echo_kit import time_travel as TT
from echo_kit import deepen4 as _D4

# deepen4.register() merges its 8 micro-ripples into
# TT.MICRO_RIPPLES (see gen_anchor_director_data.py). Call it
# first, the way the directors do — the rescue ripples are base
# entries, but the merged table is the arbiter either way.
_D4.register()

EXPECTED_QUESTS = 3
EXPECTED_BEATS = 11
EXPECTED_TRIGGERS = 13
EXPECTED_CHECKLIST = 4
EXPECTED_DIALOGUE_OPTIONS = 4


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: non-ASCII characters (the em dash U+2014 in
    the beat text) become \\u escapes — valid in a TEXT()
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


def _fname(value):
    """A C++ FName literal for a short id, or NAME_None."""
    if value is None:
        return "NAME_None"
    return 'FName(TEXT("%s"))' % value


def main():
    quests = RA.QUESTS
    assert len(quests) == EXPECTED_QUESTS, \
        "expected %d rescue quests, found %d — bump EXPECTED_QUESTS if the Python directors added one" % (EXPECTED_QUESTS, len(quests))
    for qid, q in quests.items():
        assert q["ripple"] in TT.MICRO_RIPPLES, \
            "rescue quest %s names unknown micro-ripple %s" % (qid, q["ripple"])
        assert q["anchor"] in TT.ANCHORS, \
            "rescue quest %s names unknown anchor %s" % (qid, q["anchor"])
        assert len(RA.beats_for(qid)) in (3, 4), \
            "rescue quest %s has %d beats (want 3 or 4)" % (qid, len(RA.beats_for(qid)))

    beats = RA.BEATS
    assert len(beats) == EXPECTED_BEATS, \
        "expected %d rescue beats, found %d — bump EXPECTED_BEATS if the Python directors added one" % (EXPECTED_BEATS, len(beats))
    for b in beats:
        assert b["quest"] in quests, \
            "rescue beat %s names unknown quest %s" % (b["id"], b["quest"])
        assert b["trigger"] in RA.TRIGGERS, \
            "rescue beat %s names unknown trigger %s" % (b["id"], b["trigger"])
        assert b["mechanic"].split(":")[0].split("(")[0].strip() in (
            "walk", "dialogue", "checklist", "hold"), \
            "rescue beat %s has unknown mechanic %r" % (b["id"], b["mechanic"])

    triggers = RA.TRIGGERS
    assert len(triggers) == EXPECTED_TRIGGERS, \
        "expected %d rescue triggers, found %d — bump EXPECTED_TRIGGERS if the Python directors added one" % (EXPECTED_TRIGGERS, len(triggers))
    for tid, trig in triggers.items():
        kind, _centre, _ext, bid, _note, _extra = trig
        assert kind in ("objective", "dialogue", "hold"), \
            "rescue trigger %s has unknown kind %r" % (tid, kind)
        assert RA.beat(bid) is not None, \
            "rescue trigger %s names unknown beat %s" % (tid, bid)

    checklist = [(bid, tid, label)
                 for bid, entries in RA.CHECKLIST.items()
                 for tid, label in entries]
    assert len(checklist) == EXPECTED_CHECKLIST, \
        "expected %d rescue checklist entries, found %d" % (EXPECTED_CHECKLIST, len(checklist))
    for bid, tid, _label in checklist:
        assert RA.beat(bid) is not None, \
            "rescue checklist names unknown beat %s" % bid
        assert tid in triggers, \
            "rescue checklist %s names unknown trigger %s" % (bid, tid)

    dialogue = [(bid, tag, text, response)
                for bid, lines in RA.DIALOGUE.items()
                for tag, text, response in lines]
    assert len(dialogue) == EXPECTED_DIALOGUE_OPTIONS, \
        "expected %d rescue dialogue options, found %d" % (EXPECTED_DIALOGUE_OPTIONS, len(dialogue))
    for bid, _tag, _text, _response in dialogue:
        assert RA.beat(bid) is not None, \
            "rescue dialogue names unknown beat %s" % bid

    # The Khan safety rule, restated for the generated table: no
    # beat, dialogue line, or trigger note may stage, choose, or
    # describe harm to a child (validate_rescue_anchors enforces
    # the same list on the Python side).
    banned = ("kill the boy", "shoot the boy", "harm the boy",
              "kill temujin", "shoot temujin", "kill the child",
              "harm the child")
    for b in beats:
        text = " ".join([b["objective"], b["on_start"], b["on_done"]]).lower()
        for phrase in banned:
            assert phrase not in text, \
                "rescue beat %s contains banned phrase %r" % (b["id"], phrase)
    for _bid, _tag, text, response in dialogue:
        for phrase in banned:
            assert phrase not in (text + " " + response).lower(), \
                "rescue dialogue contains banned phrase %r" % phrase

    header = """// Rescue-director data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_rescue_data.py
// The Python directors are the source of truth
// (rescue_anchors.py QUESTS / BEATS / TRIGGERS / CHECKLIST /
// DIALOGUE). This file mirrors all %d quests, %d beats,
// %d triggers, %d checklist entries, and %d dialogue options,
// so the C++ rescue director (code sprint 47) reads the same
// rescue quests the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// The Khan safety rule (rescue_anchors.py): the rescue is warn /
// hide / misdirect ONLY. No child is ever harmed, no killing is
// playable, no combat against a child exists anywhere in this
// table — the generator asserts the banned phrases, the same
// list validate_rescue_anchors() enforces on the Python side.

#pragma once

#include "CoreMinimal.h"

// One rescue side quest (rescue_anchors.py QUESTS entry): a
// historic figure the Death Squad is trying to kill, saved by
// warn / hide / misdirect. A plain struct, not a USTRUCT: the
// rescue director exposes the quest's fields as its own
// properties and takes the spec by const reference.
struct FEchoRescueQuestSpec
{
\t// Quest id, e.g. "RQ_KHAN".
\tFName QuestId;

\t// Display name, e.g. "The Boy on the Steppe".
\tFString Name;

\t// Anchor the quest plays on, e.g. "R2".
\tFName AnchorId;

\t// Map the quest plays on, e.g. "L_Anchor_Steppe".
\tFName Map;

\t// Era line, e.g. "Mongolia, 1100s".
\tFString Era;

\t// One-line summary of the rescue.
\tFString Summary;

\t// Micro-ripple the finished quest applies, e.g. "R2" /
\t// "save_temujin" — only when the warn flag is set (R3 has
\t// no warn gate, so its ripple always applies).
\tFName RippleAnchor;
\tFName RippleAct;

\t// Save flag the warn dialogue pick sets, e.g.
\t// "warned_camp" — or NAME_None for R3, which has no warn
\t// choice and always ripples.
\tFName WarnFlag;
};

// One rescue beat (rescue_anchors.py BEATS entry).
struct FEchoRescueBeatSpec
{
\t// Beat id, e.g. "R2B.3".
\tFName BeatId;

\t// Quest the beat belongs to, e.g. "RQ_KHAN".
\tFName QuestId;

\t// Beat name (the quest name, repeated per beat).
\tFString Name;

\t// Objective line shown on the HUD.
\tFString Objective;

\t// Trigger that fires the beat, e.g. "TRG_R2_Hide".
\tFName Trigger;

\t// Mechanic, e.g. "walk", "dialogue: warn him, or stay
\t// silent", "checklist: 2 false trails", "hold (3 s):
\t// hiding the boy".
\tFString Mechanic;

\t// Lines shown on start / on completion.
\tFString OnStart;
\tFString OnDone;

\t// Checkpoint the beat reports the player to (map frame,
\t// the same frame the patrol routes use).
\tFVector Checkpoint;

\t// Yaw at the checkpoint, degrees.
\tfloat CheckpointYaw = 0.0f;
};

// One rescue trigger (rescue_anchors.py TRIGGERS entry).
struct FEchoRescueTriggerSpec
{
\t// Trigger id, e.g. "TRG_R2_Hide".
\tFName TriggerId;

\t// Kind: "objective" / "dialogue" / "hold".
\tFName Kind;

\t// Trigger centre + extents (map frame).
\tFVector Centre;
\tFVector Extents;

\t// Beat the trigger fires.
\tFName BeatId;

\t// Note (usually empty; the hold text for hold triggers).
\tFString Note;

\t// Hold seconds for a hold trigger, 0 otherwise.
\tfloat HoldSeconds = 0.0f;
};

// One rescue checklist entry (rescue_anchors.py CHECKLIST):
// a false-trail trigger a beat needs the player to visit.
struct FEchoRescueChecklistEntry
{
\t// Beat the entry belongs to, e.g. "R1B.3".
\tFName BeatId;

\t// Trigger the player must visit, e.g. "TRG_R1_Trail1".
\tFName TriggerId;

\t// Label, e.g. "false trail 1: a dropped scroll".
\tFString Label;
};

// One rescue dialogue option (rescue_anchors.py DIALOGUE):
// the warn / stay-silent pick on a dialogue beat.
struct FEchoRescueDialogueOption
{
\t// Beat the option belongs to, e.g. "R1B.2".
\tFName BeatId;

\t// Option tag: "warn" / "silent".
\tFName Tag;

\t// Option text + the line shown back after the pick.
\tFString Text;
\tFString Response;
};

// Static access to the generated rescue tables.
struct FEchoRescueData
{
\t// All %d rescue quests, in rescue_anchors.py QUESTS order.
\tstatic const TArray<FEchoRescueQuestSpec>& GetQuests();

\t// One rescue quest, or nullptr when the id is unknown.
\tstatic const FEchoRescueQuestSpec* FindQuest(FName QuestId);

\t// All %d rescue beats, in rescue_anchors.py BEATS order.
\tstatic const TArray<FEchoRescueBeatSpec>& GetBeats();

\t// The beats of one quest, in order.
\tstatic TArray<FEchoRescueBeatSpec> BeatsForQuest(FName QuestId);

\t// One rescue beat, or nullptr when the id is unknown.
\tstatic const FEchoRescueBeatSpec* FindBeat(FName BeatId);

\t// All %d rescue triggers, in rescue_anchors.py TRIGGERS order.
\tstatic const TArray<FEchoRescueTriggerSpec>& GetTriggers();

\t// One rescue trigger, or nullptr when the id is unknown.
\tstatic const FEchoRescueTriggerSpec* FindTrigger(FName TriggerId);

\t// The checklist entries of one beat, in order (empty when
\t// the beat has no checklist).
\tstatic TArray<FEchoRescueChecklistEntry> ChecklistForBeat(FName BeatId);

\t// The dialogue options of one beat, in order (empty when
\t// the beat has no dialogue).
\tstatic TArray<FEchoRescueDialogueOption> DialogueForBeat(FName BeatId);

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TArray<FEchoRescueQuestSpec> BuildQuests();
\tstatic TArray<FEchoRescueBeatSpec> BuildBeats();
\tstatic TArray<FEchoRescueTriggerSpec> BuildTriggers();
\tstatic TArray<FEchoRescueChecklistEntry> BuildChecklist();
\tstatic TArray<FEchoRescueDialogueOption> BuildDialogue();
};
""" % (len(quests), len(beats), len(triggers), len(checklist),
       len(dialogue), len(quests), len(beats), len(triggers))

    lines = []
    lines.append("// Rescue-director data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_rescue_data.py")
    lines.append("// Mirrors the Python directors: %d quests, %d beats,"
                 % (len(quests), len(beats)))
    lines.append("// %d triggers, %d checklist entries, %d dialogue options"
                 % (len(triggers), len(checklist), len(dialogue)))
    lines.append("// (rescue_anchors.py QUESTS / BEATS / TRIGGERS /")
    lines.append("// CHECKLIST / DIALOGUE).")
    lines.append("")
    lines.append('#include "EchoRescueData.h"')
    lines.append("")
    lines.append("const TArray<FEchoRescueQuestSpec>& FEchoRescueData::GetQuests()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoRescueQuestSpec> Quests = BuildQuests();")
    lines.append("\treturn Quests;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoRescueQuestSpec* FEchoRescueData::FindQuest(FName QuestId)")
    lines.append("{")
    lines.append("\tfor (const FEchoRescueQuestSpec& Quest : GetQuests())")
    lines.append("\t{")
    lines.append("\t\tif (Quest.QuestId == QuestId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Quest;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoRescueBeatSpec>& FEchoRescueData::GetBeats()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoRescueBeatSpec> Beats = BuildBeats();")
    lines.append("\treturn Beats;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoRescueBeatSpec> FEchoRescueData::BeatsForQuest(FName QuestId)")
    lines.append("{")
    lines.append("\tTArray<FEchoRescueBeatSpec> Out;")
    lines.append("\tfor (const FEchoRescueBeatSpec& Beat : GetBeats())")
    lines.append("\t{")
    lines.append("\t\tif (Beat.QuestId == QuestId)")
    lines.append("\t\t{")
    lines.append("\t\t\tOut.Add(Beat);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Out;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoRescueBeatSpec* FEchoRescueData::FindBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoRescueBeatSpec& Beat : GetBeats())")
    lines.append("\t{")
    lines.append("\t\tif (Beat.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Beat;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoRescueTriggerSpec>& FEchoRescueData::GetTriggers()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoRescueTriggerSpec> Triggers = BuildTriggers();")
    lines.append("\treturn Triggers;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoRescueTriggerSpec* FEchoRescueData::FindTrigger(FName TriggerId)")
    lines.append("{")
    lines.append("\tfor (const FEchoRescueTriggerSpec& Trigger : GetTriggers())")
    lines.append("\t{")
    lines.append("\t\tif (Trigger.TriggerId == TriggerId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Trigger;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoRescueChecklistEntry> FEchoRescueData::ChecklistForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FEchoRescueChecklistEntry> Out;")
    lines.append("\tfor (const FEchoRescueChecklistEntry& Entry : BuildChecklist())")
    lines.append("\t{")
    lines.append("\t\tif (Entry.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tOut.Add(Entry);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Out;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoRescueDialogueOption> FEchoRescueData::DialogueForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FEchoRescueDialogueOption> Out;")
    lines.append("\tfor (const FEchoRescueDialogueOption& Option : BuildDialogue())")
    lines.append("\t{")
    lines.append("\t\tif (Option.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tOut.Add(Option);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Out;")
    lines.append("}")
    lines.append("")

    def emit_quests():
        lines.append("TArray<FEchoRescueQuestSpec> FEchoRescueData::BuildQuests()")
        lines.append("{")
        lines.append("\tTArray<FEchoRescueQuestSpec> Out;")
        for qid, q in quests.items():
            lines.append("\t{")
            lines.append("\t\tFEchoRescueQuestSpec Spec;")
            lines.append('\t\tSpec.QuestId = FName(TEXT("%s"));' % qid)
            lines.append('\t\tSpec.Name = TEXT("%s");' % cpp_escape(q["name"]))
            lines.append('\t\tSpec.AnchorId = FName(TEXT("%s"));' % q["anchor"])
            lines.append('\t\tSpec.Map = FName(TEXT("%s"));' % q["map"])
            lines.append('\t\tSpec.Era = TEXT("%s");' % cpp_escape(q["era"]))
            lines.append('\t\tSpec.Summary = TEXT("%s");' % cpp_escape(q["summary"]))
            lines.append('\t\tSpec.RippleAnchor = FName(TEXT("%s"));' % q["ripple"][0])
            lines.append('\t\tSpec.RippleAct = FName(TEXT("%s"));' % q["ripple"][1])
            lines.append("\t\tSpec.WarnFlag = %s;" % _fname(q["warn_flag"]))
            lines.append("\t\tOut.Add(Spec);")
            lines.append("\t}")
        lines.append("\treturn Out;")
        lines.append("}")
        lines.append("")

    def emit_beats():
        lines.append("TArray<FEchoRescueBeatSpec> FEchoRescueData::BuildBeats()")
        lines.append("{")
        lines.append("\tTArray<FEchoRescueBeatSpec> Out;")
        for b in beats:
            x, y, z, yaw = b["checkpoint"]
            lines.append("\t{")
            lines.append("\t\tFEchoRescueBeatSpec Spec;")
            lines.append('\t\tSpec.BeatId = FName(TEXT("%s"));' % b["id"])
            lines.append('\t\tSpec.QuestId = FName(TEXT("%s"));' % b["quest"])
            lines.append('\t\tSpec.Name = TEXT("%s");' % cpp_escape(b["name"]))
            lines.append('\t\tSpec.Objective = TEXT("%s");' % cpp_escape(b["objective"]))
            lines.append('\t\tSpec.Trigger = FName(TEXT("%s"));' % b["trigger"])
            lines.append('\t\tSpec.Mechanic = TEXT("%s");' % cpp_escape(b["mechanic"]))
            lines.append('\t\tSpec.OnStart = TEXT("%s");' % cpp_escape(b["on_start"]))
            lines.append('\t\tSpec.OnDone = TEXT("%s");' % cpp_escape(b["on_done"]))
            lines.append("\t\tSpec.Checkpoint = FVector(%s, %s, %s);"
                         % (x, y, z))
            lines.append("\t\tSpec.CheckpointYaw = %sf;" % yaw)
            lines.append("\t\tOut.Add(Spec);")
            lines.append("\t}")
        lines.append("\treturn Out;")
        lines.append("}")
        lines.append("")

    def emit_triggers():
        lines.append("TArray<FEchoRescueTriggerSpec> FEchoRescueData::BuildTriggers()")
        lines.append("{")
        lines.append("\tTArray<FEchoRescueTriggerSpec> Out;")
        for tid, trig in triggers.items():
            kind, centre, ext, bid, note, extra = trig
            hold = float(extra.get("hold", 0.0)) if isinstance(extra, dict) else 0.0
            lines.append("\t{")
            lines.append("\t\tFEchoRescueTriggerSpec Spec;")
            lines.append('\t\tSpec.TriggerId = FName(TEXT("%s"));' % tid)
            lines.append('\t\tSpec.Kind = FName(TEXT("%s"));' % kind)
            lines.append("\t\tSpec.Centre = FVector(%s, %s, %s);"
                         % (centre[0], centre[1], centre[2]))
            lines.append("\t\tSpec.Extents = FVector(%s, %s, %s);"
                         % (ext[0], ext[1], ext[2]))
            lines.append('\t\tSpec.BeatId = FName(TEXT("%s"));' % bid)
            lines.append('\t\tSpec.Note = TEXT("%s");' % cpp_escape(note))
            lines.append("\t\tSpec.HoldSeconds = %sf;" % hold)
            lines.append("\t\tOut.Add(Spec);")
            lines.append("\t}")
        lines.append("\treturn Out;")
        lines.append("}")
        lines.append("")

    def emit_checklist():
        lines.append("TArray<FEchoRescueChecklistEntry> FEchoRescueData::BuildChecklist()")
        lines.append("{")
        lines.append("\tTArray<FEchoRescueChecklistEntry> Out;")
        for bid, tid, label in checklist:
            lines.append("\t{")
            lines.append("\t\tFEchoRescueChecklistEntry Entry;")
            lines.append('\t\tEntry.BeatId = FName(TEXT("%s"));' % bid)
            lines.append('\t\tEntry.TriggerId = FName(TEXT("%s"));' % tid)
            lines.append('\t\tEntry.Label = TEXT("%s");' % cpp_escape(label))
            lines.append("\t\tOut.Add(Entry);")
            lines.append("\t}")
        lines.append("\treturn Out;")
        lines.append("}")
        lines.append("")

    def emit_dialogue():
        lines.append("TArray<FEchoRescueDialogueOption> FEchoRescueData::BuildDialogue()")
        lines.append("{")
        lines.append("\tTArray<FEchoRescueDialogueOption> Out;")
        for bid, tag, text, response in dialogue:
            lines.append("\t{")
            lines.append("\t\tFEchoRescueDialogueOption Option;")
            lines.append('\t\tOption.BeatId = FName(TEXT("%s"));' % bid)
            lines.append('\t\tOption.Tag = FName(TEXT("%s"));' % tag)
            lines.append('\t\tOption.Text = TEXT("%s");' % cpp_escape(text))
            lines.append('\t\tOption.Response = TEXT("%s");' % cpp_escape(response))
            lines.append("\t\tOut.Add(Option);")
            lines.append("\t}")
        lines.append("\treturn Out;")
        lines.append("}")
        lines.append("")

    emit_quests()
    emit_beats()
    emit_triggers()
    emit_checklist()
    emit_dialogue()

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoRescueData.h")
    cpp_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoRescueData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(cpp_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("gen_rescue_data: wrote %s and %s" % (header_path, cpp_path))
    print("  %d quests, %d beats, %d triggers, %d checklist entries, "
          "%d dialogue options"
          % (len(quests), len(beats), len(triggers),
             len(checklist), len(dialogue)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
