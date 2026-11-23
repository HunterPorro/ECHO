"""Generate the C++ quest data table from the Python directors.

    python3 Kit/tools/gen_quest_data.py

The Python directors are the source of truth for quests
(quests.py QUESTS — 57 hub quests plus the 40 historic quests
appended from historic_beats.HISTORIC_QUESTS — quest_beats.py
BEATS for the hub beat chains, historic_beats.py BEATS for the
historic beat chains, and hub_economy.py PAYOUTS for the scrip
paid on completion). This script mirrors them into
Source/ECHO/Public/EchoQuestData.h and
Source/ECHO/Private/EchoQuestData.cpp, so the C++ quest
director (code sprint 24) reads the same 97 quests and 634
quest beats the offline validators check — no hand
transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any quest director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every quest field-for-field against the Python tables
(chain, name, giver, summary, available_in, objectives, reward,
expires note, scrip payout, historic chapter, and every stage
beat's id / objective / mechanic).

The historic quest -> chapter map lives in exactly one place in
Python — echo_validate.py _quests (the validator's per-quest
historic lookup). It is copied here, with that citation, because
historic_beats.HISTORIC_QUESTS carries no chapter field and
historic_beats.BEATS carries no quest field; the two are joined
only by that map. If a historic quest is added, add it to the map
here AND in echo_validate.py, or the generator fails loudly.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import quests as Q
from echo_kit import quest_beats as QB
from echo_kit import historic_beats as HB
from echo_kit import hub_economy as HE

# Quest id -> historic chapter (H1..H40). The ONLY place in
# Python that joins a historic quest id to its beat chapter is
# echo_validate.py _quests; this is a copy of that map. The
# order is the registry order (H1 first), so index i of
# HISTORIC_QUESTS is chapter H(i+1) — the generator asserts the
# pairing below instead of trusting it.
HISTORIC_QUEST_CHAPTERS = {
    "Q_HIST_CHINA": "H1", "Q_HIST_FLORENCE": "H2",
    "Q_HIST_KYOTO": "H3", "Q_HIST_EGYPT": "H4",
    "Q_HIST_SYRACUSE": "H5", "Q_HIST_ALEXANDRIA": "H6",
    "Q_HIST_FLORENCE1503": "H7", "Q_HIST_LONDON": "H8",
    "Q_HIST_PARIS": "H9", "Q_HIST_CAMBRIDGE": "H10",
    "Q_HIST_MAINZ": "H11", "Q_HIST_ROME": "H12",
    "Q_HIST_SCUTARI": "H13", "Q_HIST_MONTGOMERY": "H14",
    "Q_HIST_LANGLEY": "H15", "Q_HIST_PRAGUE": "H16",
    "Q_HIST_LYME": "H17", "Q_HIST_DOWNE": "H18",
    "Q_HIST_CAMBRIDGE1687": "H19", "Q_HIST_COMBAHEE": "H20",
    "Q_HIST_FROMBORK": "H21", "Q_HIST_BRNO": "H22",
    "Q_HIST_PARIS1885": "H23", "Q_HIST_GOMBE": "H24",
    "Q_HIST_SILVERSPRING": "H25",
    "Q_HIST_ALEXANDRIA300": "H26", "Q_HIST_CROTON": "H27",
    "Q_HIST_LONDON1928": "H28", "Q_HIST_PITTSBURGH": "H29",
    "Q_HIST_LONDON1953": "H30",
    "Q_HIST_BOSTON1876": "H31", "Q_HIST_MENLOPARK1879": "H32",
    "Q_HIST_KITTYHAWK1903": "H33", "Q_HIST_HARBOURGRACE1932": "H34",
    "Q_HIST_MOON1969": "H35",
    "Q_HIST_NEWYORK1888": "H36", "Q_HIST_LONDON1837": "H37",
    "Q_HIST_PHILADELPHIA1952": "H38", "Q_HIST_PARIS1829": "H39",
    "Q_HIST_CANAVERAL1983": "H40",
}

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a quest or a quest beat — the generator
# fails loudly instead of silently writing a short table.
EXPECTED_QUESTS = 97
EXPECTED_HUB_BEATS = 302
EXPECTED_HISTORIC_BEATS = 332
EXPECTED_TOTAL_BEATS = 634
EXPECTED_SCRIP_TOTAL = 200


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII character in the quest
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
    quests = {}  # quest id -> {chain, name, giver, summary, states, objectives, reward, expires, scrip, chapter, beats}
    for q in Q.QUESTS:
        qid = q["id"]
        if qid in quests:
            raise AssertionError("quest %s is listed twice" % qid)
        if qid.startswith("Q_HIST_"):
            chapter = HISTORIC_QUEST_CHAPTERS.get(qid)
            assert chapter, "historic quest %s has no chapter in HISTORIC_QUEST_CHAPTERS" % qid
            beats = HB.beats_for(chapter)
            # Registry order check: HISTORIC_QUESTS is H1..H40 in
            # order, so the (i+1)th entry must map to H(i+1).
            idx = HB.HISTORIC_QUESTS.index(q)
            assert chapter == "H%d" % (idx + 1), \
                "historic quest %s maps to %s but sits at registry index %d" % (qid, chapter, idx)
        else:
            chapter = ""
            beats = QB.quest_beats(qid)
        assert len(beats) >= 1, "quest %s has no playable beats" % qid
        assert QB.next_beat(qid, set()) == beats[0] if not qid.startswith("Q_HIST_") else True, \
            "quest %s first beat mismatch" % qid
        quests[qid] = {
            "chain": q["chain"],
            "name": q["name"],
            "giver": q["giver"],
            "summary": q["summary"],
            "states": list(q["available_in"]),
            "objectives": list(q["objectives"]),
            "reward": q["reward"],
            "expires": q["expires_note"],
            "scrip": int(HE.PAYOUTS.get(qid, 0)),
            "chapter": chapter,
            "beats": [{"id": b["id"], "objective": b["objective"],
                       "mechanic": b["mechanic"]} for b in beats],
        }
    total_beats = sum(len(spec["beats"]) for spec in quests.values())
    hub_beats = sum(len(spec["beats"]) for qid, spec in quests.items()
                    if not qid.startswith("Q_HIST_"))
    historic_beats = total_beats - hub_beats
    assert len(quests) == EXPECTED_QUESTS, \
        "expected %d quests, found %d — bump EXPECTED_QUESTS if the Python directors added one" % (EXPECTED_QUESTS, len(quests))
    assert hub_beats == EXPECTED_HUB_BEATS, \
        "expected %d hub quest beats, found %d" % (EXPECTED_HUB_BEATS, hub_beats)
    assert historic_beats == EXPECTED_HISTORIC_BEATS, \
        "expected %d historic quest beats, found %d" % (EXPECTED_HISTORIC_BEATS, historic_beats)
    assert total_beats == EXPECTED_TOTAL_BEATS, \
        "expected %d total quest beats, found %d" % (EXPECTED_TOTAL_BEATS, total_beats)
    assert sum(spec["scrip"] for spec in quests.values()) == EXPECTED_SCRIP_TOTAL, \
        "scrip payouts total %d, expected %d" % (
            sum(spec["scrip"] for spec in quests.values()), EXPECTED_SCRIP_TOTAL)
    for qid, spec in quests.items():
        assert spec["beats"][0]["id"], "quest %s has an empty first beat id" % qid
        assert len({b["id"] for b in spec["beats"]}) == len(spec["beats"]), \
            "quest %s has duplicate beat ids" % qid
        for state in spec["states"]:
            assert state in ("S0", "S1", "S1a", "S1b", "S2", "S2a",
                             "S3", "S3a", "S4", "S5"), \
                "quest %s names unknown state %s" % (qid, state)

    header = """// Quest data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_quest_data.py
// The Python directors are the source of truth (quests.py QUESTS
// — 57 hub quests plus the 40 historic quests appended from
// historic_beats.HISTORIC_QUESTS — quest_beats.py BEATS for the
// hub beat chains, historic_beats.py BEATS for the historic beat
// chains, and hub_economy.py PAYOUTS for the scrip paid on
// completion — 97 quests, 634 quest beats). This file mirrors
// every quest, so the C++ quest director (code sprint 24) reads
// the same chains the offline validators check. Plain member
// assignment is used throughout, not aggregate initialisation,
// so nothing here depends on USTRUCT aggregate rules.
//
// A quest's stages ARE its beats, in order: the Python directors
// have no separate stage list (quest_beats.next_beat returns the
// first beat not in completed_beats; historic_beats.next_beat
// does the same per chapter). The director derives the current
// stage from the save's CompletedBeats, so no new save field is
// needed to remember where a quest stands — a reload resumes at
// the first uncompleted beat of the chain.

#pragma once

#include "CoreMinimal.h"
#include "EchoQuestData.generated.h"

// One stage of a quest chain (quest_beats.py / historic_beats.py
// BEATS entry). A USTRUCT, so the HUD quest tracker can read the
// current stage's objective straight off the director.
USTRUCT(BlueprintType)
struct FEchoQuestStageBeat
{
\tGENERATED_BODY()

\t// Stage beat id, e.g. "Q_LAB_COURIER.B3" or "H1B.8" — the
\t// last beat of a chain is the quest's completion beat.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFName BeatId;

\t// The objective text, as printed on screen ("Photograph the
\t// lab door."). The HUD quest tracker shows this for the
\t// current stage.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString Objective;

\t// The beat kind the Python directors run for this stage
\t// ("walk", "hold (2 s): ...", "dialogue: ...", "sight", ...).
\t// Level code reads it to decide what completes the stage;
\t// the director itself only checks the beat id.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString Mechanic;
};

// One quest (quests.py QUESTS entry + its beat chain).
USTRUCT(BlueprintType)
struct FEchoQuestSpec
{
\tGENERATED_BODY()

\t// Quest id, e.g. "Q_LAB_COURIER" or "Q_HIST_CHINA".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFName QuestId;

\t// Chain: "Side Labs", "FAR", "World", or "Historic"
\t// (quests.py QUESTS). Only "FAR" and "Side Labs" count
\t// toward FAR trust (quests.py far_trust — the save's
\t// GetFarTrust already computes it from QuestsDone).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFName Chain;

\t// Display name, e.g. "The Courier".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString Name;

\t// Who gives the quest, e.g. "FAR contact, Riverside".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString Giver;

\t// The quest summary, as printed when it is accepted.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString Summary;

\t// Timeline states the quest is available in
\t// (quests.py available_in). When the world moves to a state
\t// not in this list, the quest is EXPIRED by the design rule
\t// (quests.py header) — but the LIVE path
\t// (game_state.advance_timeline via timeline.py STATES[].erased_quests)
\t// only erases the four quests those lists name, so the
\t// director expires from the timeline lists (see
\t// HandleTimelineStateChanged), not from this list. This list
\t// is still load-bearing: it is the accept gate
\t// (quest_runtime._activate refuses a quest whose state is
\t// not in it) and the available-quests list.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tTArray<FName> AvailableIn;

\t// The quest's objectives (quests.py objectives) — the short
\t// list the journal shows, one line per objective. The
\t// per-stage objective text lives on StageBeats instead.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tTArray<FString> Objectives;

\t// The reward line, as printed on completion ("FAR trust +1,
\t// lab location unlocked (Q_LAB_MEDIC)").
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString Reward;

\t// The expiry note ("Erased when the world hits S2a — ...",
\t// or "Never erased ..."). Informational only — the expiry
\t// itself is computed from AvailableIn, never from this text.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFString ExpiresNote;

\t// Scrip paid on completion (hub_economy.py PAYOUTS — only
\t// the six hub-deepening-6 quests pay; every other quest
\t// pays 0, story only). Total across all quests: 200.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tint32 ScripPayout = 0;

\t// Historic chapter ("H1".."H40") for a Historic-chain
\t// quest, or NAME_None for a hub quest. The historic quest
\t// -> chapter map lives in exactly one place in Python —
\t// echo_validate.py _quests — and is copied into the
\t// generator (Kit/tools/gen_quest_data.py); this field is
\t// how the director tells the two kinds apart at runtime.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tFName HistoricChapter;

\t// The stage chain, in order (quest_beats.py BEATS for a hub
\t// quest, historic_beats.py BEATS for a historic quest).
\t// The last beat is the completion beat: when it is marked
\t// complete, the quest is done.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Quest")
\tTArray<FEchoQuestStageBeat> StageBeats;

\t// True for a Historic-chain quest (HistoricChapter set).
\t// A historic quest never lands in QuestsDone on the save —
\t// historic_runtime._advance_chapter records the flag
\t// "historic_<chapter>_complete" instead — so the director
\t// must ask this before deciding how to record a completion.
\tbool IsHistoric() const { return !HistoricChapter.IsNone(); }

\t// The completion flag a historic quest records on the save
\t// (historic_runtime._advance_chapter): "historic_h1_complete"
\t// for chapter H1, lower-cased. NAME_None for a hub quest.
\tFName GetHistoricCompleteFlag() const
\t{
\t\tif (HistoricChapter.IsNone())
\t\t{
\t\t\treturn NAME_None;
\t\t}
\t\treturn FName(*FString::Printf(TEXT("historic_%s_complete"),
\t\t\t*HistoricChapter.ToString().ToLower()));
\t}
};

// Static access to the generated quest table.
struct FEchoQuestData
{
\t// All 97 quests, keyed by quest id.
\tstatic const TMap<FName, FEchoQuestSpec>& GetQuests();

\t// Quest ids in quests.py QUESTS order (the hub quests in
\t// file order, then the 40 historic quests in registry
\t// order). The director's auto-activation walks this order
\t// — quest_runtime._auto_activate takes the first available
\t// quest in QUESTS order, not alphabetical order — so the
\t// table itself is built in this order too (the generator
\t// emits BuildQuests in QUESTS order, never sorted).
\tstatic const TArray<FName>& GetQuestOrder();

\t// One quest spec, or nullptr when the id is unknown.
\tstatic const FEchoQuestSpec* FindQuest(FName QuestId);

\t// The quest a beat belongs to, or nullptr when no quest
\t// chain holds that beat id.
\tstatic const FEchoQuestSpec* FindQuestForBeat(FName BeatId);

private:
\t// Builder for the table above (plain member assignment).
\tstatic TMap<FName, FEchoQuestSpec> BuildQuests();
};
"""

    lines = []
    lines.append("// Quest data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_quest_data.py")
    lines.append("// Mirrors the Python directors: %d quests, %d quest beats"
                 % (len(quests), total_beats))
    lines.append("// (quests.py QUESTS + quest_beats.py BEATS +")
    lines.append("// historic_beats.py BEATS + hub_economy.py PAYOUTS).")
    lines.append("")
    lines.append('#include "EchoQuestData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoQuestSpec>& FEchoQuestData::GetQuests()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoQuestSpec> Quests = BuildQuests();")
    lines.append("\treturn Quests;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoQuestData::GetQuestOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for qid in quests:
        lines.append('\t\tFName(TEXT("%s")),' % qid)
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoQuestSpec* FEchoQuestData::FindQuest(FName QuestId)")
    lines.append("{")
    lines.append("\treturn GetQuests().Find(QuestId);")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoQuestSpec* FEchoQuestData::FindQuestForBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const TPair<FName, FEchoQuestSpec>& Pair : GetQuests())")
    lines.append("\t{")
    lines.append("\t\tfor (const FEchoQuestStageBeat& Stage : Pair.Value.StageBeats)")
    lines.append("\t\t{")
    lines.append("\t\t\tif (Stage.BeatId == BeatId)")
    lines.append("\t\t\t{")
    lines.append("\t\t\t\treturn &Pair.Value;")
    lines.append("\t\t\t}")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoQuestSpec> FEchoQuestData::BuildQuests()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoQuestSpec> Quests;")
    # QUESTS order, never sorted: the director's auto-activation
    # walks this order (quest_runtime._auto_activate takes the
    # first available quest in QUESTS order).
    for qid in quests:
        spec = quests[qid]
        lines.append("\t{")
        lines.append("\t\tFEchoQuestSpec Quest;")
        lines.append('\t\tQuest.QuestId = FName(TEXT("%s"));' % qid)
        lines.append('\t\tQuest.Chain = FName(TEXT("%s"));' % cpp_escape(spec["chain"]))
        lines.append('\t\tQuest.Name = FString(TEXT("%s"));' % cpp_escape(spec["name"]))
        lines.append('\t\tQuest.Giver = FString(TEXT("%s"));' % cpp_escape(spec["giver"]))
        lines.append('\t\tQuest.Summary = FString(TEXT("%s"));' % cpp_escape(spec["summary"]))
        for state in spec["states"]:
            lines.append('\t\tQuest.AvailableIn.Add(FName(TEXT("%s")));' % state)
        for objective in spec["objectives"]:
            lines.append('\t\tQuest.Objectives.Add(FString(TEXT("%s")));' % cpp_escape(objective))
        lines.append('\t\tQuest.Reward = FString(TEXT("%s"));' % cpp_escape(spec["reward"]))
        lines.append('\t\tQuest.ExpiresNote = FString(TEXT("%s"));' % cpp_escape(spec["expires"]))
        lines.append("\t\tQuest.ScripPayout = %d;" % spec["scrip"])
        if spec["chapter"]:
            lines.append('\t\tQuest.HistoricChapter = FName(TEXT("%s"));' % spec["chapter"])
        else:
            lines.append("\t\tQuest.HistoricChapter = NAME_None;")
        for beat in spec["beats"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoQuestStageBeat Stage;")
            lines.append('\t\t\tStage.BeatId = FName(TEXT("%s"));' % cpp_escape(beat["id"]))
            lines.append('\t\t\tStage.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
            lines.append('\t\t\tStage.Mechanic = FString(TEXT("%s"));' % cpp_escape(beat["mechanic"]))
            lines.append("\t\t\tQuest.StageBeats.Add(Stage);")
            lines.append("\t\t}")
        lines.append("\t\tQuests.Add(Quest.QuestId, Quest);")
        lines.append("\t}")
    lines.append("\treturn Quests;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoQuestData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoQuestData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_quest_data: wrote %s and %s (%d quests, %d quest beats)"
          % (header_path, source_path, len(quests), total_beats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
