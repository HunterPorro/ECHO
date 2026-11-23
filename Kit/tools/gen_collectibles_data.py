"""Generate the C++ collectibles data table from the Python directors.

    python3 Kit/tools/gen_collectibles_data.py

The Python directors are the source of truth for collectibles
(collectibles.py — the Echoes, the Ledger pages, the Rivers
journals and Josh's field notes, the historic / anchor notes,
and the companion walk-and-talks — plus systems_deep.py
JOURNAL_DEEP, the sixth field-note section, and hub_life.py,
whose HUB_ECHOES / HUB_JOURNALS / HUB_CONVERSATIONS are merged
into collectibles.py at import time). This script mirrors them
into Source/ECHO/Public/EchoCollectiblesData.h and
Source/ECHO/Private/EchoCollectiblesData.cpp, so the C++
collectibles journal (code sprint 37) reads the same 273
collectibles the offline validators check — no hand
transcription, no drift.

The table order is menus.py journal_pages order: the Echoes
tab, then the Ledger tab (sorted by state), then the journals
tab (Rivers' journals, then Josh's field notes, then the
anchor notes, then the historic notes), then the systems_deep
field notes, then the conversations tab. The journal viewer
filters that order per type; it never re-sorts.

The found flag for each entry is stored on the spec itself
(FoundFlag), because the Python flag rule is NOT one rule:
an Echo records "echo_<id>" (the id already starts with
"echo_", so the flag is "echo_echo_bodega_menu" — see
collectibles.find_echo), a Ledger page records
"ledger_<state>", a Rivers journal or a hub / Josh field note
records "journal_<id>", an anchor or historic note records
"note_<id>", a systems_deep field note records its own
"fieldnote_<id>" flag, and a conversation records
"talked_<id>". Storing the flag per entry means the journal
never re-derives it and can never get one of the six rules
wrong. If Python changes a flag rule, regenerate — the
validator parses this table back and checks every entry's
flag against the Python directors.

The deepening register()s (deepen / deepen3 / deepen4 /
systems_deep) are called first, before any table is read:
they merge data at import time, and a table read before
them would silently miss merged entries (the sprint-23/25/26
lesson). None of the four touches the collectibles lists
today — the call is insurance, and the pinned counts below
fail loudly if a merge ever does add one.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import deepen as _DP
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4
from echo_kit import systems_deep as _SD5

_DP.register()
_D3.register()
_D4.register()
_SD5.register()

from echo_kit import collectibles as CX
from echo_kit import hub_life as HL
from echo_kit import timeline as TL

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove a collectible — the generator fails
# loudly instead of silently writing a short table.
EXPECTED_ECHOES = 87
EXPECTED_ECHOES_BASE = 12
EXPECTED_ECHOES_HUB = 5
EXPECTED_ECHOES_HUB2 = 4
EXPECTED_ECHOES_HUB3 = 4
EXPECTED_ECHOES_HUB4 = 4
EXPECTED_ECHOES_HUB5 = 4
EXPECTED_ECHOES_HUB6 = 4
EXPECTED_ECHOES_DEEPEN4 = 6
EXPECTED_ECHOES_HISTORIC = 40
EXPECTED_ECHOES_DETAIL4 = 4
EXPECTED_LEDGER = 10
EXPECTED_JOURNALS = 88
EXPECTED_JOURNALS_RIVERS = 8
EXPECTED_JOURNALS_HUB = 3
EXPECTED_JOURNALS_HUB2 = 4
EXPECTED_JOURNALS_HUB3 = 4
EXPECTED_JOURNALS_HUB4 = 4
EXPECTED_JOURNALS_HUB5 = 4
EXPECTED_JOURNALS_HUB6 = 4
EXPECTED_JOURNALS_JOSH6 = 12
EXPECTED_JOURNALS_DETAIL4 = 2
EXPECTED_JOURNALS_ANCHOR = 3
EXPECTED_JOURNALS_HISTORIC = 40
EXPECTED_FIELD_NOTES = 6
EXPECTED_CONVERSATIONS = 82
EXPECTED_CONV_BY_COMPANION = {"Dylan": 26, "Charlie": 22,
                               "Ava": 20, "FAR leader": 14}
EXPECTED_TOTAL = 273


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: any non-ASCII character becomes a \\u escape
    — valid in a TEXT() literal on every platform UE 5.8 targets
    (wide on Windows, UTF-8 elsewhere). Copied from
    gen_quest_data.py so the two generators escape identically."""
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
    entries = []  # one dict per collectible, in menus.py tab order

    # -- Echoes (menus.py journal_pages "echoes" order) -------------
    echo_lists = [
        ("base", CX.ECHOES, EXPECTED_ECHOES_BASE),
        ("hub", HL.HUB_ECHOES, EXPECTED_ECHOES_HUB),
        ("hub2", CX.HUB2_ECHOES, EXPECTED_ECHOES_HUB2),
        ("hub3", CX.HUB3_ECHOES, EXPECTED_ECHOES_HUB3),
        ("hub4", CX.HUB4_ECHOES, EXPECTED_ECHOES_HUB4),
        ("hub5", CX.HUB5_ECHOES, EXPECTED_ECHOES_HUB5),
        ("hub6", CX.HUB6_ECHOES, EXPECTED_ECHOES_HUB6),
        ("deepen4", CX.DEEPEN4_ECHOES, EXPECTED_ECHOES_DEEPEN4),
        ("historic", CX.HISTORIC_ECHOES, EXPECTED_ECHOES_HISTORIC),
        ("detail4", CX.DETAIL4_ECHOES, EXPECTED_ECHOES_DETAIL4),
    ]
    echo_total = 0
    for label, echo_list, expected in echo_lists:
        assert len(echo_list) == expected, \
            "%s echoes are %d, expected %d" % (label, len(echo_list), expected)
        echo_total += len(echo_list)
        for eid, name, map_name, _centre, states, text in echo_list:
            entries.append({
                "id": eid, "type": "Echo", "title": name,
                "text": text, "flag": "echo_%s" % eid,
                "map": map_name, "states": list(states),
                "unlock": "", "unlock_beat": "", "companion": "",
                "expires": "", "lines": [],
            })
    assert echo_total == EXPECTED_ECHOES, \
        "echoes are %d, expected %d" % (echo_total, EXPECTED_ECHOES)

    # -- Ledger pages (sorted by state, menus.py order) --------------
    assert len(CX.LEDGER_PAGES) == EXPECTED_LEDGER, \
        "ledger pages are %d, expected %d" % (len(CX.LEDGER_PAGES),
                                              EXPECTED_LEDGER)
    assert set(CX.LEDGER_PAGES) == set(TL.STATES), \
        "ledger pages do not cover all 10 timeline states"
    for sid in sorted(CX.LEDGER_PAGES):
        headline, text, map_name, _centre = CX.LEDGER_PAGES[sid]
        entries.append({
            "id": sid, "type": "Ledger", "title": headline,
            "text": text, "flag": "ledger_%s" % sid,
            "map": map_name, "states": [], "unlock": "",
            "unlock_beat": "", "companion": "", "expires": "",
            "lines": [],
        })

    # -- Journals / field notes (menus.py "rivers_journals" order) ---
    # (list, title format, flag prefix, expected count)
    journal_lists = [
        (CX.JOURNALS, "Rivers' journal — %s", "journal_",
         EXPECTED_JOURNALS_RIVERS),
        (HL.HUB_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_HUB),
        (CX.HUB2_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_HUB2),
        (CX.HUB3_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_HUB3),
        (CX.HUB4_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_HUB4),
        (CX.HUB5_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_HUB5),
        (CX.HUB6_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_HUB6),
        (CX.JOSH6_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_JOSH6),
        (CX.DETAIL4_JOURNALS, "Josh's field note — ch. %s", "journal_",
         EXPECTED_JOURNALS_DETAIL4),
        (CX.ANCHOR_NOTES, "Josh's field note — anchor %s", "note_",
         EXPECTED_JOURNALS_ANCHOR),
        (CX.HISTORIC_NOTES, "Josh's field note — historic %s", "note_",
         EXPECTED_JOURNALS_HISTORIC),
    ]
    journal_total = 0
    for journal_list, title_fmt, flag_prefix, expected in journal_lists:
        assert len(journal_list) == expected, \
            "journal list %s is %d, expected %d" % (
                journal_list[0][0] if journal_list else "?",
                len(journal_list), expected)
        journal_total += len(journal_list)
        for jid, unlock, map_name, _centre, text in journal_list:
            entries.append({
                "id": jid, "type": "Journal",
                "title": title_fmt % unlock, "text": text,
                "flag": "%s%s" % (flag_prefix, jid),
                "map": map_name, "states": [], "unlock": unlock,
                "unlock_beat": "", "companion": "", "expires": "",
                "lines": [],
            })
    assert journal_total == EXPECTED_JOURNALS, \
        "journals are %d, expected %d" % (journal_total, EXPECTED_JOURNALS)

    # -- systems_deep field notes (menus.py "field_notes" tab) -------
    assert len(_SD5.JOURNAL_DEEP) == EXPECTED_FIELD_NOTES, \
        "field notes are %d, expected %d" % (len(_SD5.JOURNAL_DEEP),
                                             EXPECTED_FIELD_NOTES)
    for note in _SD5.JOURNAL_DEEP:
        entries.append({
            "id": note["id"], "type": "FieldNote",
            "title": note["title"], "text": note["text"],
            "flag": note["flag"], "map": "", "states": [],
            "unlock": "", "unlock_beat": note["unlock_beat"],
            "companion": "", "expires": "", "lines": [],
        })

    # -- Conversations (menus.py "conversations" order) --------------
    assert len(CX.CONVERSATIONS) == EXPECTED_CONVERSATIONS, \
        "conversations are %d, expected %d" % (len(CX.CONVERSATIONS),
                                               EXPECTED_CONVERSATIONS)
    conv_by_companion = {}
    for conv in CX.CONVERSATIONS:
        cid, comp, map_name, _centre, states, expires, prompt, lines = conv
        conv_by_companion[comp] = conv_by_companion.get(comp, 0) + 1
        entries.append({
            "id": cid, "type": "Conversation",
            "title": "%s — %s" % (comp, prompt),
            "text": "", "flag": "talked_%s" % cid,
            "map": map_name, "states": list(states), "unlock": "",
            "unlock_beat": "", "companion": comp,
            "expires": expires,
            "lines": [{"speaker": s, "text": t} for s, t in lines],
        })
    assert conv_by_companion == EXPECTED_CONV_BY_COMPANION, \
        "conversations by companion are %r, expected %r" % (
            conv_by_companion, EXPECTED_CONV_BY_COMPANION)

    # -- Cross-checks --------------------------------------------------
    assert len(entries) == EXPECTED_TOTAL, \
        "collectibles are %d, expected %d" % (len(entries), EXPECTED_TOTAL)
    seen = set()
    for entry in entries:
        assert entry["id"] not in seen, \
            "collectible %s is listed twice" % entry["id"]
        seen.add(entry["id"])
        assert entry["id"].isascii() and entry["flag"].isascii(), \
            "collectible %s has a non-ASCII id/flag" % entry["id"]
        assert "\n" not in entry["title"] and "\n" not in entry["text"], \
            "collectible %s has a newline in its title/text" % entry["id"]
        for state in entry["states"]:
            assert state in TL.STATES, \
                "collectible %s names unknown state %s" % (entry["id"], state)
        if entry["expires"]:
            assert entry["expires"] in TL.STATES, \
                "conversation %s expires on unknown state %s" % (
                    entry["id"], entry["expires"])
            assert all(TL.ORDER.index(s) <= TL.ORDER.index(entry["expires"])
                       for s in entry["states"]), \
                "conversation %s is available after its expiry %s" % (
                    entry["id"], entry["expires"])
        for line in entry["lines"]:
            assert "\n" not in line["text"], \
                "conversation %s has a newline in a line" % entry["id"]
    # The conversation Text is the joined lines (menus.py joins
    # the line texts with " / ") — filled in here, in the
    # generator, so the C++ journal copies one display string
    # per entry and never re-implements the join.
    for entry in entries:
        if entry["type"] == "Conversation":
            entry["text"] = " / ".join(
                line["text"] for line in entry["lines"])

    header = """// Collectibles data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_collectibles_data.py
// The Python directors are the source of truth
// (collectibles.py — the Echoes, the Ledger pages, the Rivers
// journals and Josh's field notes, the historic / anchor notes,
// and the companion walk-and-talks — plus systems_deep.py
// JOURNAL_DEEP, the sixth field-note section, and hub_life.py,
// whose lists are merged into collectibles.py at import time —
// 87 Echoes, 10 Ledger pages, 88 journals / notes, 6 field
// notes, 82 conversations: 273 collectibles). This file mirrors
// every collectible, so the C++ collectibles journal (code
// sprint 37) reads the same entries the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on USTRUCT
// aggregate rules.
//
// The table order is menus.py journal_pages order: the Echoes
// tab, then the Ledger tab (sorted by state), then the journals
// tab (Rivers' journals, then Josh's field notes, then the
// anchor notes, then the historic notes), then the systems_deep
// field notes, then the conversations tab. The journal viewer
// filters that order per type; it never re-sorts.
//
// FoundFlag is stored per entry because the Python flag rule
// is NOT one rule: an Echo records "echo_<id>" (the id already
// starts with "echo_", so the flag is "echo_echo_bodega_menu"),
// a Ledger page records "ledger_<state>", a Rivers journal or
// a hub / Josh field note records "journal_<id>", an anchor or
// historic note records "note_<id>", a systems_deep field note
// records its own "fieldnote_<id>" flag, and a conversation
// records "talked_<id>". The journal reads FoundFlag straight
// off the spec — it never re-derives a flag, so it can never
// get one of the six rules wrong.

#pragma once

#include "CoreMinimal.h"
#include "EchoCollectiblesData.generated.h"

// The five collectible kinds (menus.py journal_pages tabs).
// FieldNote is the systems_deep JOURNAL_DEEP section — the
// sixth tab — kept apart from Journal (the Rivers journals +
// Josh's field notes + anchor / historic notes) because its
// found flag ("fieldnote_<id>") and its unlock (a beat id, not
// an anchor / chapter) follow different rules.
UENUM(BlueprintType)
enum class EEchoCollectibleType : uint8
{
\t// Objects from erased timelines, visible only with
\t// Timeline Sight (collectibles.py ECHOES + the hub /
\t// deepen4 / historic / detail4 lists).
\tEcho,
\t// The Lakemont Ledger front page for one timeline state
\t// (collectibles.py LEDGER_PAGES).
\tLedger,
\t// Rivers' journals, Josh's field notes, the anchor notes
\t// and the historic notes (collectibles.py JOURNALS +
\t// HUB_JOURNALS + HUB2–HUB6_JOURNALS + JOSH6_JOURNALS +
\t// DETAIL4_JOURNALS + ANCHOR_NOTES + HISTORIC_NOTES).
\tJournal,
\t// The systems_deep JOURNAL_DEEP field notes (unlock on a
\t// beat, flag "fieldnote_<id>").
\tFieldNote,
\t// Companion walk-and-talks (collectibles.py
\t// CONVERSATIONS, merged at import time).
\tConversation
};

// One line of a conversation (collectibles.py CONVERSATIONS
// entries carry lines as (speaker, text) pairs). The journal
// row carries the lines in order, plus the joined Text on the
// spec (menus.py joins the line texts with " / ").
USTRUCT(BlueprintType)
struct FEchoCollectibleLine
{
\tGENERATED_BODY()

\t// Who says it ("Dylan", "Charlie", "Ava", "FAR leader",
\t// or "Josh").
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFString Speaker;

\t// The line itself.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFString Text;
};

// One collectible (one entry of one menus.py journal tab).
USTRUCT(BlueprintType)
struct FEchoCollectibleSpec
{
\tGENERATED_BODY()

\t// Collectible id, e.g. "echo_bodega_menu", "S1" (a Ledger
\t// page is keyed by its state), "rivers_journal_1",
\t// "fieldnote_market", "dylan_bodega".
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName CollectibleId;

\t// Which tab this entry sits on.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tEEchoCollectibleType Type = EEchoCollectibleType::Echo;

\t// Display title (menus.py journal_pages builds it: an
\t// Echo's name, a Ledger headline, "Rivers' journal —
\t// <unlock>" / "Josh's field note — ch. <unlock>" /
\t// "Josh's field note — anchor <a>" / "Josh's field note
\t// — historic <chapter>", a field note's own title, or
\t// "<companion> — <prompt>" for a conversation).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFString Title;

\t// Display text: an Echo's description, a Ledger page's
\t// body, a journal / note's text, a field note's text, or
\t// a conversation's lines joined with " / " (menus.py).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFString Text;

\t// The exact save flag that records this collectible as
\t// found (collectibles.py find_echo / read_ledger /
\t// read_journal / read_historic_note / read_anchor_note /
\t// ConversationSession.finish, systems_deep JOURNAL_DEEP):
\t// "echo_<id>" for an Echo, "ledger_<state>" for a Ledger
\t// page, "journal_<id>" for a Rivers journal or a hub /
\t// Josh field note, "note_<id>" for an anchor or historic
\t// note, "fieldnote_<id>" for a field note, "talked_<id>"
\t// for a conversation. The journal reads this flag — it
\t// never re-derives one.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName FoundFlag;

\t// Map the collectible sits on (collectibles.py centre
\t// maps), or NAME_None for a field note (JOURNAL_DEEP
\t// carries no map).
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName Map;

\t// Timeline states the collectible is visible / available
\t// in (Echoes: the states it is visible in, Timeline Sight
\t// only; conversations: the states it can be started in).
\t// Empty for a Ledger page (keyed by its own state), a
\t// journal, or a field note.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tTArray<FName> VisibleStates;

\t// What unlocks a journal: the anchor / chapter id
\t// ("A1", "A2", "13b", "E", "7", "H1" for a historic
\t// note's chapter). Empty for every other type — a
\t// Ledger page is keyed by its state, a field note
\t// unlocks on UnlockBeat, an Echo / conversation is
\t// gated by VisibleStates instead.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName Unlock;

\t// The beat that unlocks a field note (systems_deep
\t// JOURNAL_DEEP "unlock_beat", e.g. "J9B.1a"). Empty for
\t// every other type.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName UnlockBeat;

\t// The companion a conversation walks with ("Dylan",
\t// "Charlie", "Ava", "FAR leader"). Empty for every other
\t// type.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName Companion;

\t// The state a conversation expires after
\t// (collectibles.py conversations_for: a conversation is
\t// gone once the world moves past this state). Empty for
\t// every other type.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tFName ExpiresState;

\t// A conversation's lines, in order (speaker + text).
\t// Empty for every other type — the display Text on the
\t// spec already carries the joined lines.
\tUPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Collectible")
\tTArray<FEchoCollectibleLine> Lines;
};

// Static access to the generated collectibles table.
struct FEchoCollectiblesData
{
\t// All 273 collectibles, keyed by collectible id.
\tstatic const TMap<FName, FEchoCollectibleSpec>& GetCollectibles();

\t// Collectible ids in menus.py journal_pages order (the
\t// Echoes tab, then the Ledger tab sorted by state, then
\t// the journals tab, then the field notes, then the
\t// conversations tab). The journal viewer walks this order
\t// — it never re-sorts — so the C++ tabs read in exactly
\t// the order the Python journal shows them.
\tstatic const TArray<FName>& GetCollectibleOrder();

\t// One collectible spec, or nullptr when the id is unknown.
\tstatic const FEchoCollectibleSpec* FindCollectible(FName CollectibleId);

private:
\t// Builder for the table above (plain member assignment).
\tstatic TMap<FName, FEchoCollectibleSpec> BuildCollectibles();
};
"""

    lines = []
    lines.append("// Collectibles data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_collectibles_data.py")
    lines.append("// Mirrors the Python directors: %d collectibles "
                 "(%d Echoes, %d Ledger pages, %d journals / notes, "
                 "%d field notes, %d conversations)"
                 % (len(entries), EXPECTED_ECHOES, EXPECTED_LEDGER,
                    EXPECTED_JOURNALS, EXPECTED_FIELD_NOTES,
                    EXPECTED_CONVERSATIONS))
    lines.append("// (collectibles.py + hub_life.py + systems_deep.py).")
    lines.append("")
    lines.append('#include "EchoCollectiblesData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoCollectibleSpec>& FEchoCollectiblesData::GetCollectibles()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoCollectibleSpec> Collectibles = BuildCollectibles();")
    lines.append("\treturn Collectibles;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoCollectiblesData::GetCollectibleOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for entry in entries:
        lines.append('\t\tFName(TEXT("%s")),' % entry["id"])
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoCollectibleSpec* FEchoCollectiblesData::FindCollectible(FName CollectibleId)")
    lines.append("{")
    lines.append("\treturn GetCollectibles().Find(CollectibleId);")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoCollectibleSpec> FEchoCollectiblesData::BuildCollectibles()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoCollectibleSpec> Collectibles;")
    # menus.py journal_pages order, never sorted: the journal
    # viewer walks this order, tab by tab.
    for entry in entries:
        lines.append("\t{")
        lines.append("\t\tFEchoCollectibleSpec Spec;")
        lines.append('\t\tSpec.CollectibleId = FName(TEXT("%s"));' % cpp_escape(entry["id"]))
        lines.append('\t\tSpec.Type = EEchoCollectibleType::%s;' % entry["type"])
        lines.append('\t\tSpec.Title = FString(TEXT("%s"));' % cpp_escape(entry["title"]))
        lines.append('\t\tSpec.Text = FString(TEXT("%s"));' % cpp_escape(entry["text"]))
        lines.append('\t\tSpec.FoundFlag = FName(TEXT("%s"));' % cpp_escape(entry["flag"]))
        if entry["map"]:
            lines.append('\t\tSpec.Map = FName(TEXT("%s"));' % cpp_escape(entry["map"]))
        else:
            lines.append("\t\tSpec.Map = NAME_None;")
        for state in entry["states"]:
            lines.append('\t\tSpec.VisibleStates.Add(FName(TEXT("%s")));' % state)
        if entry["unlock"]:
            lines.append('\t\tSpec.Unlock = FName(TEXT("%s"));' % cpp_escape(entry["unlock"]))
        else:
            lines.append("\t\tSpec.Unlock = NAME_None;")
        if entry["unlock_beat"]:
            lines.append('\t\tSpec.UnlockBeat = FName(TEXT("%s"));' % cpp_escape(entry["unlock_beat"]))
        else:
            lines.append("\t\tSpec.UnlockBeat = NAME_None;")
        if entry["companion"]:
            lines.append('\t\tSpec.Companion = FName(TEXT("%s"));' % cpp_escape(entry["companion"]))
        else:
            lines.append("\t\tSpec.Companion = NAME_None;")
        if entry["expires"]:
            lines.append('\t\tSpec.ExpiresState = FName(TEXT("%s"));' % entry["expires"])
        else:
            lines.append("\t\tSpec.ExpiresState = NAME_None;")
        for line in entry["lines"]:
            lines.append("\t\t{")
            lines.append("\t\t\tFEchoCollectibleLine Line;")
            lines.append('\t\t\tLine.Speaker = FString(TEXT("%s"));' % cpp_escape(line["speaker"]))
            lines.append('\t\t\tLine.Text = FString(TEXT("%s"));' % cpp_escape(line["text"]))
            lines.append("\t\t\tSpec.Lines.Add(Line);")
            lines.append("\t\t}")
        lines.append("\t\tCollectibles.Add(Spec.CollectibleId, Spec);")
        lines.append("\t}")
    lines.append("\treturn Collectibles;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoCollectiblesData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoCollectiblesData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_collectibles_data: wrote %s and %s (%d collectibles: "
          "%d Echoes, %d Ledger, %d journals, %d field notes, "
          "%d conversations)"
          % (header_path, source_path, len(entries), EXPECTED_ECHOES,
             EXPECTED_LEDGER, EXPECTED_JOURNALS, EXPECTED_FIELD_NOTES,
             EXPECTED_CONVERSATIONS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
