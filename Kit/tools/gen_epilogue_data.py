"""Generate the C++ epilogue data table from the Python directors.

    python3 Kit/tools/gen_epilogue_data.py

The Python directors are the source of truth for the epilogue
(epilogue.py EPILOGUE_BEATS / TRIGGERS / DIALOGUE /
FACE_VARIANTS / LIBRARY_LINES / ANCHOR_LIBRARY_LINES /
HISTORIC_SAVE_FLAGS for the walk JE.4-JE.9; dialogue.py
normalize_choices for the JE.8 options; time_travel.py
MICRO_RIPPLES for the flags the walk reads; game_state.py
CHAPTER_MAP for ch. E; josh_beats.py MAP_BOUNDS for the walk's
map). This script mirrors them into
Source/ECHO/Public/EchoEpilogueData.h and
Source/ECHO/Private/EchoEpilogueData.cpp, so the C++ epilogue
director (code sprint 35) walks the same six beats the offline
validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any epilogue director change and re-run
cpp_validate.py; the validator parses the generated entries back
and checks every beat field-for-field against the Python tables.

What the table carries (the walk JE.4-JE.9, chapter "E", S5, on
L_Josh_Riverside — restored Lakemont, played after JE.3):
  - the beat chain (6 beats, in epilogue.py EPILOGUE_BEATS order
    — the same order epilogue_runtime.py EpilogueWalk walks them
    in, and the last six beats of campaign_walk.py CAMPAIGN_BEATS).
  - per beat: the trigger name and kind, the beat's map (all six
    on L_Josh_Riverside), the on-start / on-done lines, the
    checkpoint, and the flags it reads (reads_flags — JE.5 reads
    all 40 historic-save flags, JE.8 reads squad_knows_josh).
  - the JE.8 dialogue options (2: say_hello / keep_walking —
    tone-only, no choice effect anywhere: the variant is in the
    line the director prints, not in a flag).
  - the JE.8 face variants (2: the squad_knows_josh line, and
    the default line).
  - the JE.5 library lines (40: one per historic-save flag, in
    quest order — a figure Josh did not save has no line) and
    the JE.5 anchor lines (6: one per anchor choice flag, in
    anchor order — memories, not ripples: no flag here moves a
    timeline state).
  - the 40 historic-save flags, in quest order (the same list
    the hub director counts for the "remembered" lens).

What the table deliberately does NOT carry:
  - the ending lenses (id / title / summary): the hub director
    owns the lens table (EchoHubData) and the derivation
    (epilogue.py ending_for, mirrored there) — the epilogue
    director consults the placed hub director for the earned
    set, the primary, and the titles / summaries, and never
    re-derives or re-lists them. The ending-lens gating question
    stays open and undecided.
  - the New Game+ carry-over list (KEPT_FLAG_PREFIXES /
    KEPT_FLAGS_EXACT): game_state.py owns it (start_new_game_plus)
    — the epilogue director never starts a NG+ run; level code
    does, through the save.
  - any beat effect: the walk has no BEAT_EFFECTS table. No
    epilogue beat sets a flag, adds headache, touches a fixed
    point, or plays a ripple — the walk READS the save, it never
    changes the ending.
  - the final ripple itself (J19.4, handoff_miami_to_epilogue):
    it is UNRESOLVED (design doc Q1) and belongs to the
    time-travel manager / campaign director, not this walk. The
    director exposes its beat id, its flag
    (final_ripple_unresolved), and that it is unresolved — it
    never plays it.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import dialogue as DLG
from echo_kit import epilogue as EP
from echo_kit import game_state as GS
from echo_kit import josh_beats as JB
from echo_kit import time_travel as TT
from echo_kit import deepen as _D1
from echo_kit import deepen3 as _D3
from echo_kit import deepen4 as _D4

# Pinned counts (measured Nov 22, 2026). Bump them when the Python
# directors add or remove an epilogue beat or line — the generator
# fails loudly instead of silently writing a short table.
EXPECTED_BEATS = 6
EXPECTED_TRIGGERS = 6
EXPECTED_DIALOGUE_OPTIONS = 2
EXPECTED_FACE_VARIANTS = 2
EXPECTED_LIBRARY_LINES = 40
EXPECTED_ANCHOR_LIBRARY_LINES = 6
EXPECTED_HISTORIC_SAVE_FLAGS = 40

# The walk's chapter, map, and entry state (epilogue.py
# MAP_EPILOGUE / STATE_EPILOGUE — the walk plays on Riverside in
# S5, after JE.3). The chapter files under the gala in
# game_state.py CHAPTER_MAP (ch. E's CHAPTER_MAP map is
# L_Prologue_Gala — JE.1-JE.3 play there), but the walk's beats
# all carry MAP_EPILOGUE, and the walk's map is the beat map.
WALK_CHAPTER = "E"
WALK_MAP = EP.MAP_EPILOGUE
WALK_ENTRY_STATE = EP.STATE_EPILOGUE
GATE_BEAT = "JE.3"
FINAL_BEAT = "JE.9"
FINAL_RIPPLE_BEAT = "J19.4"
FINAL_RIPPLE_FLAG = "final_ripple_unresolved"


def cpp_escape(text):
    """Escape a string for a C++ TEXT() literal. The generated file
    stays pure ASCII: the only non-ASCII characters in the epilogue
    tables are em dashes (U+2014) and curly quotes / apostrophes,
    which become \\u escapes — valid in a TEXT() literal on every
    platform UE 5.8 targets (wide on Windows, UTF-8 elsewhere)."""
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


def cpp_num(value):
    """A Python number as a C++ literal (repr keeps 120.0 a float
    and -2000 an int — both convert cleanly into FVector)."""
    return repr(float(value))


def main():
    # The register() merges add data at import time (sprint
    # 23/25 lesson): deepen3 / deepen4 merge the deepening
    # choice effects into dialogue.CHOICE_EFFECTS. Call the
    # register()s FIRST, then read the tables. The epilogue
    # tables themselves carry no choice effects, but the JE.8
    # dialogue normalises through dialogue.py, so the rule
    # stands.
    _D1.register()
    _D3.register()
    _D4.register()

    # The walk: 6 beats, JE.4-JE.9 in order, chapter E, all on
    # the walk's map, each with a trigger that resolves.
    assert len(EP.EPILOGUE_BEATS) == EXPECTED_BEATS, \
        "expected %d epilogue beats, found %d" \
        % (EXPECTED_BEATS, len(EP.EPILOGUE_BEATS))
    _ids = [b["id"] for b in EP.EPILOGUE_BEATS]
    assert _ids == ["JE.4", "JE.5", "JE.6", "JE.7", "JE.8", "JE.9"], \
        "epilogue beats are %s, expected JE.4-JE.9" % _ids
    assert len(set(_ids)) == len(_ids), \
        "epilogue beat ids are not unique"
    assert len(EP.TRIGGERS) == EXPECTED_TRIGGERS, \
        "expected %d epilogue triggers, found %d" \
        % (EXPECTED_TRIGGERS, len(EP.TRIGGERS))
    _bounds = JB.MAP_BOUNDS[WALK_MAP]
    for b in EP.EPILOGUE_BEATS:
        assert b["chapter"] == WALK_CHAPTER, \
            "epilogue beat %s is not chapter %s" % (b["id"], WALK_CHAPTER)
        assert b["map"] == WALK_MAP, \
            "epilogue beat %s is not on %s" % (b["id"], WALK_MAP)
        assert b["trigger"] in EP.TRIGGERS, \
            "epilogue beat %s names unknown trigger %s" \
            % (b["id"], b["trigger"])
        assert b["name"] and b["objective"] and b["on_start"] and b["on_done"], \
            "epilogue beat %s has an empty field" % b["id"]
        _t = EP.TRIGGERS[b["trigger"]]
        assert _t[3] == b["id"], \
            "epilogue trigger %s names beat %s, used by %s" \
            % (b["trigger"], _t[3], b["id"])
        assert _t[0] in ("objective", "dialogue"), \
            "epilogue beat %s trigger kind %s is not one the " \
            "director walks" % (b["id"], _t[0])
        assert _t[0] == b["mechanic"], \
            "epilogue beat %s mechanic %s disagrees with its " \
            "trigger kind %s" % (b["id"], b["mechanic"], _t[0])
        _c = b["checkpoint"]
        assert _bounds[0] <= _c[0] <= _bounds[1] \
            and _bounds[2] <= _c[1] <= _bounds[3], \
            "epilogue beat %s checkpoint %s outside %s" \
            % (b["id"], _c, WALK_MAP)
        # reads_flags must be flags some earlier beat produces:
        # the historic save flags are MICRO_RIPPLES receipt
        # flags, and the Squad-knowledge flags are dialogue
        # choice effects.
        _produced = {v[0] for v in TT.MICRO_RIPPLES.values()}
        _produced |= {"squad_knows_josh", "squad_blind"}
        for _f in b.get("reads_flags", ()):
            assert _f in _produced, \
                "epilogue beat %s reads flag %s, never produced" \
                % (b["id"], _f)
    assert [b["mechanic"] for b in EP.EPILOGUE_BEATS] == \
        ["objective", "objective", "objective", "objective",
         "dialogue", "objective"], \
        "epilogue mechanics drifted: %s" \
        % [b["mechanic"] for b in EP.EPILOGUE_BEATS]
    assert EP.EPILOGUE_BEATS[4]["id"] == "JE.8" and \
        EP.EPILOGUE_BEATS[4]["mechanic"] == "dialogue", \
        "JE.8 is not the walk's dialogue beat"
    # The walk's chapter files under the gala in CHAPTER_MAP
    # (JE.1-JE.3 play there) — but the walk's entry state is S5
    # either way, and the walk's map is the beat map.
    assert GS.CHAPTER_MAP[WALK_CHAPTER][1] == WALK_ENTRY_STATE, \
        "chapter E entry state is %s, expected %s" \
        % (GS.CHAPTER_MAP[WALK_CHAPTER][1], WALK_ENTRY_STATE)
    assert WALK_MAP == JB.MAP_RIVERSIDE, \
        "the walk's map is not L_Josh_Riverside"

    # JE.8 dialogue: 2 options, tone-only — no choice effect
    # anywhere (dialogue.py CHOICE_EFFECTS must not hold JE.8).
    _choices = DLG.normalize_choices("JE.8", EP.DIALOGUE["JE.8"],
                                     "tag_text_response")
    assert len(_choices) == EXPECTED_DIALOGUE_OPTIONS, \
        "epilogue dialogue JE.8 has %d options, expected %d" \
        % (len(_choices), EXPECTED_DIALOGUE_OPTIONS)
    assert [(c["tag"], c["text"], c["response"]) for c in _choices] == \
        [(t, l, r) for (t, l, r) in EP.DIALOGUE["JE.8"]], \
        "JE.8 normalised choices drifted from DIALOGUE"
    assert "JE.8" not in DLG.CHOICE_EFFECTS, \
        "JE.8 gained a CHOICE_EFFECTS entry — it is tone-only"
    assert set(EP.DIALOGUE) == {"JE.8"}, \
        "epilogue dialogue covers %s, expected only JE.8" \
        % sorted(EP.DIALOGUE)

    # Face variants: exactly the squad_knows_josh line and the
    # default line.
    assert set(EP.FACE_VARIANTS) == {"squad_knows_josh", "default"}, \
        "face variants are %s" % sorted(EP.FACE_VARIANTS)
    assert len(EP.FACE_VARIANTS) == EXPECTED_FACE_VARIANTS, \
        "expected %d face variants, found %d" \
        % (EXPECTED_FACE_VARIANTS, len(EP.FACE_VARIANTS))

    # Library lines: one per historic-save flag, in quest order;
    # anchor lines: one per anchor choice flag, in anchor order.
    assert len(EP.HISTORIC_SAVE_FLAGS) == EXPECTED_HISTORIC_SAVE_FLAGS, \
        "expected %d historic save flags, found %d" \
        % (EXPECTED_HISTORIC_SAVE_FLAGS, len(EP.HISTORIC_SAVE_FLAGS))
    assert set(EP.LIBRARY_LINES) == set(EP.HISTORIC_SAVE_FLAGS), \
        "library lines cover %s, expected the %d historic save flags" \
        % (sorted(EP.LIBRARY_LINES), EXPECTED_HISTORIC_SAVE_FLAGS)
    assert len(EP.LIBRARY_LINES) == EXPECTED_LIBRARY_LINES, \
        "expected %d library lines, found %d" \
        % (EXPECTED_LIBRARY_LINES, len(EP.LIBRARY_LINES))
    assert list(EP.LIBRARY_LINES) == list(EP.HISTORIC_SAVE_FLAGS), \
        "library lines are not in historic-save-flag (quest) order"
    _anchor_order = ("a2f_told_boy", "a2f_silent_boy",
                     "a3f_warned_fifth", "a3f_silent_fifth",
                     "a4f_told_safe", "a4f_silent_safe")
    assert list(EP.ANCHOR_LIBRARY_LINES) == list(_anchor_order), \
        "anchor library lines are not in anchor order: %s" \
        % list(EP.ANCHOR_LIBRARY_LINES)
    assert len(EP.ANCHOR_LIBRARY_LINES) == EXPECTED_ANCHOR_LIBRARY_LINES, \
        "expected %d anchor library lines, found %d" \
        % (EXPECTED_ANCHOR_LIBRARY_LINES, len(EP.ANCHOR_LIBRARY_LINES))
    # The face-variant selector and the library-line selector
    # agree with the tables on a synthetic save.
    _gs = GS.GameState("E", "S5")
    assert EP.face_variant(_gs) == EP.FACE_VARIANTS["default"], \
        "face_variant on a flag-free save is not the default line"
    _gs.flags.add("squad_knows_josh")
    assert EP.face_variant(_gs) == EP.FACE_VARIANTS["squad_knows_josh"], \
        "face_variant on a squad-knows save is not the known-face line"
    _gs.flags.update({"saved_cai_lun", "saved_ryoma"})
    assert EP.library_lines(_gs) == [EP.LIBRARY_LINES["saved_cai_lun"],
                                     EP.LIBRARY_LINES["saved_ryoma"]], \
        "library_lines on a 2-save save is not those two lines in order"
    _gs.flags.add("a3f_warned_fifth")
    assert EP.anchor_lines(_gs) == [EP.ANCHOR_LIBRARY_LINES["a3f_warned_fifth"]], \
        "anchor_lines on a warned-fifth save is not that one line"

    # The walk itself: in order only, finishes, records the beats
    # — and JE.9 is the campaign's last beat, so finishing the
    # walk IS finishing the campaign (campaign_walk.py).
    from echo_kit import campaign_walk as CW
    assert CW.CAMPAIGN_BEATS[-1] == FINAL_BEAT, \
        "the campaign's last beat is %s, expected %s" \
        % (CW.CAMPAIGN_BEATS[-1], FINAL_BEAT)
    assert CW.CAMPAIGN_BEATS[-6:] == _ids, \
        "the campaign's last six beats are not the epilogue walk"
    _wgs = GS.GameState(chapter="E", timeline_sid="S5")
    for _bid in ("JE.1", "JE.1a", "JE.2", "JE.3"):
        _wgs.complete_beat(_bid)
    _walk = EP.EpilogueWalk(_wgs)
    _ok, _msg = _walk.advance("TRG_EP_Library")
    assert not _ok, "EpilogueWalk accepted an out-of-order trigger"
    for _b in EP.EPILOGUE_BEATS:
        _ok, _msg = _walk.advance(_b["trigger"])
        assert _ok, "EpilogueWalk refused %s" % _b["trigger"]
    assert _walk.current is None and len(_walk.done) == 6, \
        "EpilogueWalk did not finish after 6 beats"
    assert all(_wgs.did_beat(b["id"]) for b in EP.EPILOGUE_BEATS), \
        "EpilogueWalk did not record its beats in the save"

    header = """// Epilogue data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_epilogue_data.py
// The Python directors are the source of truth
// (epilogue.py EPILOGUE_BEATS / TRIGGERS / DIALOGUE /
// FACE_VARIANTS / LIBRARY_LINES / ANCHOR_LIBRARY_LINES /
// HISTORIC_SAVE_FLAGS — 6 beats, 6 triggers, 2 dialogue
// options, 2 face variants, 40 library lines, 6 anchor lines,
// 40 historic-save flags; dialogue.py normalize_choices for
// the JE.8 options; time_travel.py MICRO_RIPPLES for the flags
// the walk reads; game_state.py CHAPTER_MAP for ch. E;
// josh_beats.py MAP_BOUNDS for the walk's map). This file
// mirrors every epilogue beat, so the C++ epilogue director
// (code sprint 35) walks the same walk the offline validators
// check. Plain member assignment is used throughout, not
// aggregate initialisation, so nothing here depends on USTRUCT
// aggregate rules.
//
// The walk is chapter "E", S5, on L_Josh_Riverside — restored
// Lakemont, played after JE.3. JE.1–JE.3 are the Miami finale,
// which ends on black (design-doc Q1 is still unresolved, and
// nothing here decides it); the beats in this file are the walk
// through the reset world. The walk never changes the ending —
// it READS the save. Every beat's text that depends on the
// campaign is a variant keyed on a flag the campaign already
// produced (historic saves, squad_knows_josh / squad_blind,
// saved_child_1978, FAR trust, the Erased log, the caravan /
// convoy branches). No new branch is invented here and no fixed
// point is touched.
//
// JE.8 is the walk's one dialogue beat, and it is tone-only:
// its two options (say_hello / keep_walking) set no flag — the
// variant is in the line the director prints (the face variant),
// not in a flag. JE.5's library lines are one per saved figure,
// printed for each flag the save carries, in quest order; a
// figure Josh did not save has no line. The anchor lines are
// memories, not ripples: no flag here moves a timeline state.
//
// The ending lenses are NOT here: the hub director owns the
// lens table (EchoHubData) and the derivation (epilogue.py
// ending_for, mirrored there) — the epilogue director consults
// the placed hub director for the earned set, the primary, and
// the titles / summaries, and never re-derives or re-lists
// them. The ending-lens gating question stays open and
// undecided. The final ripple (J19.4,
// handoff_miami_to_epilogue) is NOT here either: it is
// UNRESOLVED (design doc Q1) and belongs to the time-travel
// manager / campaign director — the director exposes its beat
// id, its flag (final_ripple_unresolved), and that it is
// unresolved, and never plays it.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"

// One beat of the epilogue walk (epilogue.py EPILOGUE_BEATS
// entry). A plain struct, not a USTRUCT: the epilogue
// director exposes the beat's fields as its own properties
// and takes the spec by const reference.
struct FEchoEpilogueBeatSpec
{
\t// Beat id, e.g. "JE.4" / "JE.9" — in EPILOGUE_BEATS order.
\tFName BeatId;

\t// Beat name, e.g. "The Bodega, Restored" / "The Unveiling,
\t// Again".
\tFString Name;

\t// The objective text, as printed on screen. The HUD
\t// epilogue-progress panel shows this for the current beat.
\tFString Objective;

\t// Trigger name, e.g. "TRG_EP_Bodega" — level code uses it
\t// to find the trigger volume that completes the beat.
\tFName Trigger;

\t// The beat kind the Python directors run for this beat
\t// ("objective" for JE.4–JE.7 and JE.9, "dialogue" for
\t// JE.8). Level code reads it to decide what completes the
\t// beat; the director itself only checks the beat id.
\tFString Mechanic;

\t// The beat's map — L_Josh_Riverside for all six (the walk
\t// plays on Riverside; ch. E files under the gala in
\t// game_state.py CHAPTER_MAP, where JE.1–JE.3 play).
\tFName Map;

\t// The line printed when the beat opens (on_start), and the
\t// line printed when it completes (on_done). The HUD shows
\t// these with the objective; the director never prints
\t// them itself.
\tFString OnStart;
\tFString OnDone;

\t// Where a failed beat restarts the player (the beat's
\t// "checkpoint" tuple: x, y, z, yaw). The fail-state
\t// listener replays the checkpoint beat; level code
\t// teleports the player here.
\tFVector CheckpointLocation;
\tfloat CheckpointYaw = 0.0f;

\t// Flags this beat reads — set by an earlier beat's choice
\t// or a historic save (epilogue.py "reads_flags": JE.5
\t// reads all 40 historic-save flags, JE.8 reads
\t// squad_knows_josh). The objective text changes with
\t// them; the ending never does.
\tTArray<FName> ReadsFlags;
};

// One JE.8 dialogue option (epilogue.py DIALOGUE["JE.8"]).
// Tone-only: the pick sets no flag — the variant is in the
// line the director prints (the face variant), not in a flag.
// The dialogue director records the pick in its own save
// record when the session runs through it; this director's
// RecordEpilogueChoice is the level-code path without the
// dialogue director, and it records nothing on the save
// except completing the beat.
struct FEchoEpilogueDialogueOption
{
\t// Choice beat id — "JE.8" for both options.
\tFName BeatId;

\t// Choice tag, e.g. "say_hello" / "keep_walking".
\tFName Tag;

\t// The option line, as presented to the player.
\tFString Line;

\t// The line printed after the pick.
\tFString Response;
};

// One JE.8 face variant (epilogue.py FACE_VARIANTS): the line
// the director prints for the stranger, keyed on the save
// flag. The "squad_knows_josh" line prints when the Squad saw
// Josh intervene in a historic quest; the default line prints
// when they never did.
struct FEchoEpilogueFaceVariant
{
\t// The save flag this variant keys on
\t// ("squad_knows_josh"), or NAME_None for the default line.
\tFName Flag;

\t// The variant line.
\tFString Line;
};

// One JE.5 library line (epilogue.py LIBRARY_LINES /
// ANCHOR_LIBRARY_LINES): the line printed for a figure Josh
// saved (or an anchor choice he made), keyed on the save
// flag. A figure Josh did not save has no line — the shelf is
// empty where their artefact would have been.
struct FEchoEpilogueLibraryLine
{
\t// The save flag this line keys on (a historic-save flag
\t// like "saved_cai_lun", or an anchor choice flag like
\t// "a2f_told_boy").
\tFName Flag;

\t// The library line.
\tFString Line;
};

// Static access to the generated epilogue table.
struct FEchoEpilogueData
{
\t// The walk's chapter id ("E").
\tstatic FName GetWalkChapterId();

\t// The walk's map (L_Josh_Riverside — the beat map; ch. E
\t// files under the gala in game_state.py CHAPTER_MAP).
\tstatic FName GetWalkMap();

\t// The timeline state the walk is set in (S5).
\tstatic ETimelineState GetWalkEntryState();

\t// The beat that gates the walk (JE.3 — the gala finale,
\t// which ends on black). The walk unlocks when the save is
\t// at chapter E with JE.3 complete.
\tstatic FName GetGateBeatId();

\t// The walk's last beat (JE.9 — the campaign's last beat).
\tstatic FName GetFinalBeatId();

\t// The final ripple's beat (J19.4 — handoff_miami_to_
\t// epilogue), which the walk does NOT play: it is
\t// UNRESOLVED (design doc Q1) and belongs to the
\t// time-travel manager / campaign director.
\tstatic FName GetFinalRippleBeatId();

\t// The final ripple's flag (final_ripple_unresolved).
\tstatic FName GetFinalRippleFlag();

\t// All 6 epilogue beats, in EPILOGUE_BEATS order.
\tstatic const TArray<FEchoEpilogueBeatSpec>& GetBeats();

\t// Beat ids in walk order (JE.4–JE.9). The director's
\t// resume walk uses this order, never alphabetical.
\tstatic const TArray<FName>& GetBeatOrder();

\t// One beat spec, or nullptr when the id is not in the
\t// walk (a hub / trial / historic / quest beat).
\tstatic const FEchoEpilogueBeatSpec* FindBeat(FName BeatId);

\t// The 0-based index of a beat in the walk, or -1 when the
\t// id is not in the walk.
\tstatic int32 GetBeatIndex(FName BeatId);

\t// True when the beat is in the epilogue walk.
\tstatic bool IsEpilogueBeat(FName BeatId);

\t// All 2 JE.8 dialogue options, in table order
\t// (say_hello, keep_walking).
\tstatic const TArray<FEchoEpilogueDialogueOption>& GetDialogueOptions();

\t// One dialogue option, or nullptr when the (beat, tag)
\t// pair has none (an unknown tag, or any beat but JE.8).
\tstatic const FEchoEpilogueDialogueOption* FindDialogueOption(FName BeatId, FName Tag);

\t// The choice tags for a beat, in table order
\t// ("say_hello", "keep_walking" for JE.8). Empty for a
\t// beat with no choices.
\tstatic TArray<FName> GetDialogueTags(FName BeatId);

\t// Both JE.8 face variants, in table order (the
\t// squad_knows_josh line, then the default line).
\tstatic const TArray<FEchoEpilogueFaceVariant>& GetFaceVariants();

\t// One face variant, or nullptr when no variant keys on
\t// that flag (only "squad_knows_josh" has one — the
\t// default line is NAME_None).
\tstatic const FEchoEpilogueFaceVariant* FindFaceVariant(FName Flag);

\t// The default face variant (the NAME_None line), or
\t// nullptr (never for the generated table).
\tstatic const FEchoEpilogueFaceVariant* GetDefaultFaceVariant();

\t// All 40 JE.5 library lines, in quest order (the
\t// HISTORIC_SAVE_FLAGS order).
\tstatic const TArray<FEchoEpilogueLibraryLine>& GetLibraryLines();

\t// All 6 JE.5 anchor lines, in anchor order.
\tstatic const TArray<FEchoEpilogueLibraryLine>& GetAnchorLibraryLines();

\t// The 40 historic-save flags, in quest order (the same
\t// list the hub director counts for the "remembered"
\t// lens).
\tstatic const TArray<FName>& GetHistoricSaveFlags();

private:
\t// Builders for the tables above (plain member assignment).
\tstatic TArray<FEchoEpilogueBeatSpec> BuildBeats();
\tstatic TArray<FEchoEpilogueDialogueOption> BuildDialogueOptions();
\tstatic TArray<FEchoEpilogueFaceVariant> BuildFaceVariants();
\tstatic TArray<FEchoEpilogueLibraryLine> BuildLibraryLines();
\tstatic TArray<FEchoEpilogueLibraryLine> BuildAnchorLibraryLines();
};
"""

    lines = []
    lines.append("// Epilogue data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE - do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_epilogue_data.py")
    lines.append("// Mirrors the Python directors: %d beats, %d triggers, %d dialogue options, %d face variants, %d library lines, %d anchor lines, %d historic-save flags"
                 % (len(EP.EPILOGUE_BEATS), len(EP.TRIGGERS),
                    len(_choices), len(EP.FACE_VARIANTS),
                    len(EP.LIBRARY_LINES), len(EP.ANCHOR_LIBRARY_LINES),
                    len(EP.HISTORIC_SAVE_FLAGS)))
    lines.append("// (epilogue.py EPILOGUE_BEATS / TRIGGERS / DIALOGUE /")
    lines.append("// FACE_VARIANTS / LIBRARY_LINES / ANCHOR_LIBRARY_LINES /")
    lines.append("// HISTORIC_SAVE_FLAGS, dialogue.py normalize_choices,")
    lines.append("// time_travel.py MICRO_RIPPLES, game_state.py")
    lines.append("// CHAPTER_MAP, josh_beats.py MAP_BOUNDS).")
    lines.append("")
    lines.append('#include "EchoEpilogueData.h"')
    lines.append("")
    lines.append("FName FEchoEpilogueData::GetWalkChapterId()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("%s"));' % WALK_CHAPTER)
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoEpilogueData::GetWalkMap()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("%s"));' % WALK_MAP)
    lines.append("}")
    lines.append("")
    lines.append("ETimelineState FEchoEpilogueData::GetWalkEntryState()")
    lines.append("{")
    lines.append("\treturn ETimelineState::%s;" % WALK_ENTRY_STATE)
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoEpilogueData::GetGateBeatId()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("%s"));' % GATE_BEAT)
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoEpilogueData::GetFinalBeatId()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("%s"));' % FINAL_BEAT)
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoEpilogueData::GetFinalRippleBeatId()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("%s"));' % FINAL_RIPPLE_BEAT)
    lines.append("}")
    lines.append("")
    lines.append("FName FEchoEpilogueData::GetFinalRippleFlag()")
    lines.append("{")
    lines.append('\treturn FName(TEXT("%s"));' % FINAL_RIPPLE_FLAG)
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoEpilogueBeatSpec>& FEchoEpilogueData::GetBeats()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoEpilogueBeatSpec> Beats = BuildBeats();")
    lines.append("\treturn Beats;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoEpilogueData::GetBeatOrder()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Order = {")
    for beat in EP.EPILOGUE_BEATS:
        lines.append('\t\tFName(TEXT("%s")),' % beat["id"])
    lines.append("\t};")
    lines.append("\treturn Order;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoEpilogueBeatSpec* FEchoEpilogueData::FindBeat(FName BeatId)")
    lines.append("{")
    lines.append("\tfor (const FEchoEpilogueBeatSpec& Beat : GetBeats())")
    lines.append("\t{")
    lines.append("\t\tif (Beat.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Beat;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("int32 FEchoEpilogueData::GetBeatIndex(FName BeatId)")
    lines.append("{")
    lines.append("\treturn GetBeatOrder().Find(BeatId);")
    lines.append("}")
    lines.append("")
    lines.append("bool FEchoEpilogueData::IsEpilogueBeat(FName BeatId)")
    lines.append("{")
    lines.append("\treturn FindBeat(BeatId) != nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoEpilogueDialogueOption>& FEchoEpilogueData::GetDialogueOptions()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoEpilogueDialogueOption> Options = BuildDialogueOptions();")
    lines.append("\treturn Options;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoEpilogueDialogueOption* FEchoEpilogueData::FindDialogueOption(FName BeatId, FName Tag)")
    lines.append("{")
    lines.append("\tfor (const FEchoEpilogueDialogueOption& Option : GetDialogueOptions())")
    lines.append("\t{")
    lines.append("\t\tif (Option.BeatId == BeatId && Option.Tag == Tag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Option;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FName> FEchoEpilogueData::GetDialogueTags(FName BeatId)")
    lines.append("{")
    lines.append("\tTArray<FName> Tags;")
    lines.append("\tfor (const FEchoEpilogueDialogueOption& Option : GetDialogueOptions())")
    lines.append("\t{")
    lines.append("\t\tif (Option.BeatId == BeatId)")
    lines.append("\t\t{")
    lines.append("\t\t\tTags.Add(Option.Tag);")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn Tags;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoEpilogueFaceVariant>& FEchoEpilogueData::GetFaceVariants()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoEpilogueFaceVariant> Variants = BuildFaceVariants();")
    lines.append("\treturn Variants;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoEpilogueFaceVariant* FEchoEpilogueData::FindFaceVariant(FName Flag)")
    lines.append("{")
    lines.append("\tfor (const FEchoEpilogueFaceVariant& Variant : GetFaceVariants())")
    lines.append("\t{")
    lines.append("\t\tif (Variant.Flag == Flag)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn &Variant;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn nullptr;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoEpilogueFaceVariant* FEchoEpilogueData::GetDefaultFaceVariant()")
    lines.append("{")
    lines.append("\treturn FindFaceVariant(NAME_None);")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoEpilogueLibraryLine>& FEchoEpilogueData::GetLibraryLines()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoEpilogueLibraryLine> Lines = BuildLibraryLines();")
    lines.append("\treturn Lines;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FEchoEpilogueLibraryLine>& FEchoEpilogueData::GetAnchorLibraryLines()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoEpilogueLibraryLine> Lines = BuildAnchorLibraryLines();")
    lines.append("\treturn Lines;")
    lines.append("}")
    lines.append("")
    lines.append("const TArray<FName>& FEchoEpilogueData::GetHistoricSaveFlags()")
    lines.append("{")
    lines.append("\tstatic const TArray<FName> Flags = {")
    for flag in EP.HISTORIC_SAVE_FLAGS:
        lines.append('\t\tFName(TEXT("%s")),' % flag)
    lines.append("\t};")
    lines.append("\treturn Flags;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoEpilogueBeatSpec> FEchoEpilogueData::BuildBeats()")
    lines.append("{")
    lines.append("\tTArray<FEchoEpilogueBeatSpec> Beats;")
    for beat in EP.EPILOGUE_BEATS:
        lines.append("\t{")
        lines.append("\t\tFEchoEpilogueBeatSpec Beat;")
        lines.append('\t\tBeat.BeatId = FName(TEXT("%s"));' % beat["id"])
        lines.append('\t\tBeat.Name = FString(TEXT("%s"));' % cpp_escape(beat["name"]))
        lines.append('\t\tBeat.Objective = FString(TEXT("%s"));' % cpp_escape(beat["objective"]))
        lines.append('\t\tBeat.Trigger = FName(TEXT("%s"));' % beat["trigger"])
        lines.append('\t\tBeat.Mechanic = FString(TEXT("%s"));' % beat["mechanic"])
        lines.append('\t\tBeat.Map = FName(TEXT("%s"));' % beat["map"])
        lines.append('\t\tBeat.OnStart = FString(TEXT("%s"));' % cpp_escape(beat["on_start"]))
        lines.append('\t\tBeat.OnDone = FString(TEXT("%s"));' % cpp_escape(beat["on_done"]))
        _x, _y, _z, _yaw = beat["checkpoint"]
        lines.append('\t\tBeat.CheckpointLocation = FVector(%s, %s, %s);'
                     % (cpp_num(_x), cpp_num(_y), cpp_num(_z)))
        lines.append('\t\tBeat.CheckpointYaw = %sf;' % cpp_num(_yaw))
        for _flag in beat.get("reads_flags", []):
            lines.append('\t\tBeat.ReadsFlags.Add(FName(TEXT("%s")));' % _flag)
        lines.append("\t\tBeats.Add(Beat);")
        lines.append("\t}")
    lines.append("\treturn Beats;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoEpilogueDialogueOption> FEchoEpilogueData::BuildDialogueOptions()")
    lines.append("{")
    lines.append("\tTArray<FEchoEpilogueDialogueOption> Options;")
    for choice in _choices:
        lines.append("\t{")
        lines.append("\t\tFEchoEpilogueDialogueOption Option;")
        lines.append('\t\tOption.BeatId = FName(TEXT("JE.8"));')
        lines.append('\t\tOption.Tag = FName(TEXT("%s"));' % choice["tag"])
        lines.append('\t\tOption.Line = FString(TEXT("%s"));' % cpp_escape(choice["text"]))
        lines.append('\t\tOption.Response = FString(TEXT("%s"));' % cpp_escape(choice["response"]))
        lines.append("\t\tOptions.Add(Option);")
        lines.append("\t}")
    lines.append("\treturn Options;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoEpilogueFaceVariant> FEchoEpilogueData::BuildFaceVariants()")
    lines.append("{")
    lines.append("\tTArray<FEchoEpilogueFaceVariant> Variants;")
    # The squad_knows_josh line first, then the default — the
    # same order as epilogue.py FACE_VARIANTS.
    for flag in ("squad_knows_josh", "default"):
        lines.append("\t{")
        lines.append("\t\tFEchoEpilogueFaceVariant Variant;")
        if flag == "default":
            lines.append("\t\tVariant.Flag = NAME_None;")
        else:
            lines.append('\t\tVariant.Flag = FName(TEXT("%s"));' % flag)
        lines.append('\t\tVariant.Line = FString(TEXT("%s"));' % cpp_escape(EP.FACE_VARIANTS[flag]))
        lines.append("\t\tVariants.Add(Variant);")
        lines.append("\t}")
    lines.append("\treturn Variants;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoEpilogueLibraryLine> FEchoEpilogueData::BuildLibraryLines()")
    lines.append("{")
    lines.append("\tTArray<FEchoEpilogueLibraryLine> Lines;")
    for flag in EP.HISTORIC_SAVE_FLAGS:
        lines.append("\t{")
        lines.append("\t\tFEchoEpilogueLibraryLine Line;")
        lines.append('\t\tLine.Flag = FName(TEXT("%s"));' % flag)
        lines.append('\t\tLine.Line = FString(TEXT("%s"));' % cpp_escape(EP.LIBRARY_LINES[flag]))
        lines.append("\t\tLines.Add(Line);")
        lines.append("\t}")
    lines.append("\treturn Lines;")
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoEpilogueLibraryLine> FEchoEpilogueData::BuildAnchorLibraryLines()")
    lines.append("{")
    lines.append("\tTArray<FEchoEpilogueLibraryLine> Lines;")
    for flag in _anchor_order:
        lines.append("\t{")
        lines.append("\t\tFEchoEpilogueLibraryLine Line;")
        lines.append('\t\tLine.Flag = FName(TEXT("%s"));' % flag)
        lines.append('\t\tLine.Line = FString(TEXT("%s"));' % cpp_escape(EP.ANCHOR_LIBRARY_LINES[flag]))
        lines.append("\t\tLines.Add(Line);")
        lines.append("\t}")
    lines.append("\treturn Lines;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoEpilogueData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoEpilogueData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_epilogue_data: wrote %s and %s (%d beats, %d triggers, %d dialogue options, %d face variants, %d library lines, %d anchor lines, %d historic-save flags)"
          % (header_path, source_path, len(EP.EPILOGUE_BEATS),
             len(EP.TRIGGERS), len(_choices), len(EP.FACE_VARIANTS),
             len(EP.LIBRARY_LINES), len(EP.ANCHOR_LIBRARY_LINES),
             len(EP.HISTORIC_SAVE_FLAGS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
