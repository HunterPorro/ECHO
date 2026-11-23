// Epilogue data for ECHO (Unreal 5.8).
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
	// Beat id, e.g. "JE.4" / "JE.9" — in EPILOGUE_BEATS order.
	FName BeatId;

	// Beat name, e.g. "The Bodega, Restored" / "The Unveiling,
	// Again".
	FString Name;

	// The objective text, as printed on screen. The HUD
	// epilogue-progress panel shows this for the current beat.
	FString Objective;

	// Trigger name, e.g. "TRG_EP_Bodega" — level code uses it
	// to find the trigger volume that completes the beat.
	FName Trigger;

	// The beat kind the Python directors run for this beat
	// ("objective" for JE.4–JE.7 and JE.9, "dialogue" for
	// JE.8). Level code reads it to decide what completes the
	// beat; the director itself only checks the beat id.
	FString Mechanic;

	// The beat's map — L_Josh_Riverside for all six (the walk
	// plays on Riverside; ch. E files under the gala in
	// game_state.py CHAPTER_MAP, where JE.1–JE.3 play).
	FName Map;

	// The line printed when the beat opens (on_start), and the
	// line printed when it completes (on_done). The HUD shows
	// these with the objective; the director never prints
	// them itself.
	FString OnStart;
	FString OnDone;

	// Where a failed beat restarts the player (the beat's
	// "checkpoint" tuple: x, y, z, yaw). The fail-state
	// listener replays the checkpoint beat; level code
	// teleports the player here.
	FVector CheckpointLocation;
	float CheckpointYaw = 0.0f;

	// Flags this beat reads — set by an earlier beat's choice
	// or a historic save (epilogue.py "reads_flags": JE.5
	// reads all 40 historic-save flags, JE.8 reads
	// squad_knows_josh). The objective text changes with
	// them; the ending never does.
	TArray<FName> ReadsFlags;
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
	// Choice beat id — "JE.8" for both options.
	FName BeatId;

	// Choice tag, e.g. "say_hello" / "keep_walking".
	FName Tag;

	// The option line, as presented to the player.
	FString Line;

	// The line printed after the pick.
	FString Response;
};

// One JE.8 face variant (epilogue.py FACE_VARIANTS): the line
// the director prints for the stranger, keyed on the save
// flag. The "squad_knows_josh" line prints when the Squad saw
// Josh intervene in a historic quest; the default line prints
// when they never did.
struct FEchoEpilogueFaceVariant
{
	// The save flag this variant keys on
	// ("squad_knows_josh"), or NAME_None for the default line.
	FName Flag;

	// The variant line.
	FString Line;
};

// One JE.5 library line (epilogue.py LIBRARY_LINES /
// ANCHOR_LIBRARY_LINES): the line printed for a figure Josh
// saved (or an anchor choice he made), keyed on the save
// flag. A figure Josh did not save has no line — the shelf is
// empty where their artefact would have been.
struct FEchoEpilogueLibraryLine
{
	// The save flag this line keys on (a historic-save flag
	// like "saved_cai_lun", or an anchor choice flag like
	// "a2f_told_boy").
	FName Flag;

	// The library line.
	FString Line;
};

// Static access to the generated epilogue table.
struct FEchoEpilogueData
{
	// The walk's chapter id ("E").
	static FName GetWalkChapterId();

	// The walk's map (L_Josh_Riverside — the beat map; ch. E
	// files under the gala in game_state.py CHAPTER_MAP).
	static FName GetWalkMap();

	// The timeline state the walk is set in (S5).
	static ETimelineState GetWalkEntryState();

	// The beat that gates the walk (JE.3 — the gala finale,
	// which ends on black). The walk unlocks when the save is
	// at chapter E with JE.3 complete.
	static FName GetGateBeatId();

	// The walk's last beat (JE.9 — the campaign's last beat).
	static FName GetFinalBeatId();

	// The final ripple's beat (J19.4 — handoff_miami_to_
	// epilogue), which the walk does NOT play: it is
	// UNRESOLVED (design doc Q1) and belongs to the
	// time-travel manager / campaign director.
	static FName GetFinalRippleBeatId();

	// The final ripple's flag (final_ripple_unresolved).
	static FName GetFinalRippleFlag();

	// All 6 epilogue beats, in EPILOGUE_BEATS order.
	static const TArray<FEchoEpilogueBeatSpec>& GetBeats();

	// Beat ids in walk order (JE.4–JE.9). The director's
	// resume walk uses this order, never alphabetical.
	static const TArray<FName>& GetBeatOrder();

	// One beat spec, or nullptr when the id is not in the
	// walk (a hub / trial / historic / quest beat).
	static const FEchoEpilogueBeatSpec* FindBeat(FName BeatId);

	// The 0-based index of a beat in the walk, or -1 when the
	// id is not in the walk.
	static int32 GetBeatIndex(FName BeatId);

	// True when the beat is in the epilogue walk.
	static bool IsEpilogueBeat(FName BeatId);

	// All 2 JE.8 dialogue options, in table order
	// (say_hello, keep_walking).
	static const TArray<FEchoEpilogueDialogueOption>& GetDialogueOptions();

	// One dialogue option, or nullptr when the (beat, tag)
	// pair has none (an unknown tag, or any beat but JE.8).
	static const FEchoEpilogueDialogueOption* FindDialogueOption(FName BeatId, FName Tag);

	// The choice tags for a beat, in table order
	// ("say_hello", "keep_walking" for JE.8). Empty for a
	// beat with no choices.
	static TArray<FName> GetDialogueTags(FName BeatId);

	// Both JE.8 face variants, in table order (the
	// squad_knows_josh line, then the default line).
	static const TArray<FEchoEpilogueFaceVariant>& GetFaceVariants();

	// One face variant, or nullptr when no variant keys on
	// that flag (only "squad_knows_josh" has one — the
	// default line is NAME_None).
	static const FEchoEpilogueFaceVariant* FindFaceVariant(FName Flag);

	// The default face variant (the NAME_None line), or
	// nullptr (never for the generated table).
	static const FEchoEpilogueFaceVariant* GetDefaultFaceVariant();

	// All 40 JE.5 library lines, in quest order (the
	// HISTORIC_SAVE_FLAGS order).
	static const TArray<FEchoEpilogueLibraryLine>& GetLibraryLines();

	// All 6 JE.5 anchor lines, in anchor order.
	static const TArray<FEchoEpilogueLibraryLine>& GetAnchorLibraryLines();

	// The 40 historic-save flags, in quest order (the same
	// list the hub director counts for the "remembered"
	// lens).
	static const TArray<FName>& GetHistoricSaveFlags();

private:
	// Builders for the tables above (plain member assignment).
	static TArray<FEchoEpilogueBeatSpec> BuildBeats();
	static TArray<FEchoEpilogueDialogueOption> BuildDialogueOptions();
	static TArray<FEchoEpilogueFaceVariant> BuildFaceVariants();
	static TArray<FEchoEpilogueLibraryLine> BuildLibraryLines();
	static TArray<FEchoEpilogueLibraryLine> BuildAnchorLibraryLines();
};
