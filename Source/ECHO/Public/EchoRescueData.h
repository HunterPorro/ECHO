// Rescue-director data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_rescue_data.py
// The Python directors are the source of truth
// (rescue_anchors.py QUESTS / BEATS / TRIGGERS / CHECKLIST /
// DIALOGUE). This file mirrors all 3 quests, 11 beats,
// 13 triggers, 4 checklist entries, and 4 dialogue options,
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
	// Quest id, e.g. "RQ_KHAN".
	FName QuestId;

	// Display name, e.g. "The Boy on the Steppe".
	FString Name;

	// Anchor the quest plays on, e.g. "R2".
	FName AnchorId;

	// Map the quest plays on, e.g. "L_Anchor_Steppe".
	FName Map;

	// Era line, e.g. "Mongolia, 1100s".
	FString Era;

	// One-line summary of the rescue.
	FString Summary;

	// Micro-ripple the finished quest applies, e.g. "R2" /
	// "save_temujin" — only when the warn flag is set (R3 has
	// no warn gate, so its ripple always applies).
	FName RippleAnchor;
	FName RippleAct;

	// Save flag the warn dialogue pick sets, e.g.
	// "warned_camp" — or NAME_None for R3, which has no warn
	// choice and always ripples.
	FName WarnFlag;
};

// One rescue beat (rescue_anchors.py BEATS entry).
struct FEchoRescueBeatSpec
{
	// Beat id, e.g. "R2B.3".
	FName BeatId;

	// Quest the beat belongs to, e.g. "RQ_KHAN".
	FName QuestId;

	// Beat name (the quest name, repeated per beat).
	FString Name;

	// Objective line shown on the HUD.
	FString Objective;

	// Trigger that fires the beat, e.g. "TRG_R2_Hide".
	FName Trigger;

	// Mechanic, e.g. "walk", "dialogue: warn him, or stay
	// silent", "checklist: 2 false trails", "hold (3 s):
	// hiding the boy".
	FString Mechanic;

	// Lines shown on start / on completion.
	FString OnStart;
	FString OnDone;

	// Checkpoint the beat reports the player to (map frame,
	// the same frame the patrol routes use).
	FVector Checkpoint;

	// Yaw at the checkpoint, degrees.
	float CheckpointYaw = 0.0f;
};

// One rescue trigger (rescue_anchors.py TRIGGERS entry).
struct FEchoRescueTriggerSpec
{
	// Trigger id, e.g. "TRG_R2_Hide".
	FName TriggerId;

	// Kind: "objective" / "dialogue" / "hold".
	FName Kind;

	// Trigger centre + extents (map frame).
	FVector Centre;
	FVector Extents;

	// Beat the trigger fires.
	FName BeatId;

	// Note (usually empty; the hold text for hold triggers).
	FString Note;

	// Hold seconds for a hold trigger, 0 otherwise.
	float HoldSeconds = 0.0f;
};

// One rescue checklist entry (rescue_anchors.py CHECKLIST):
// a false-trail trigger a beat needs the player to visit.
struct FEchoRescueChecklistEntry
{
	// Beat the entry belongs to, e.g. "R1B.3".
	FName BeatId;

	// Trigger the player must visit, e.g. "TRG_R1_Trail1".
	FName TriggerId;

	// Label, e.g. "false trail 1: a dropped scroll".
	FString Label;
};

// One rescue dialogue option (rescue_anchors.py DIALOGUE):
// the warn / stay-silent pick on a dialogue beat.
struct FEchoRescueDialogueOption
{
	// Beat the option belongs to, e.g. "R1B.2".
	FName BeatId;

	// Option tag: "warn" / "silent".
	FName Tag;

	// Option text + the line shown back after the pick.
	FString Text;
	FString Response;
};

// Static access to the generated rescue tables.
struct FEchoRescueData
{
	// All 3 rescue quests, in rescue_anchors.py QUESTS order.
	static const TArray<FEchoRescueQuestSpec>& GetQuests();

	// One rescue quest, or nullptr when the id is unknown.
	static const FEchoRescueQuestSpec* FindQuest(FName QuestId);

	// All 11 rescue beats, in rescue_anchors.py BEATS order.
	static const TArray<FEchoRescueBeatSpec>& GetBeats();

	// The beats of one quest, in order.
	static TArray<FEchoRescueBeatSpec> BeatsForQuest(FName QuestId);

	// One rescue beat, or nullptr when the id is unknown.
	static const FEchoRescueBeatSpec* FindBeat(FName BeatId);

	// All 13 rescue triggers, in rescue_anchors.py TRIGGERS order.
	static const TArray<FEchoRescueTriggerSpec>& GetTriggers();

	// One rescue trigger, or nullptr when the id is unknown.
	static const FEchoRescueTriggerSpec* FindTrigger(FName TriggerId);

	// The checklist entries of one beat, in order (empty when
	// the beat has no checklist).
	static TArray<FEchoRescueChecklistEntry> ChecklistForBeat(FName BeatId);

	// The dialogue options of one beat, in order (empty when
	// the beat has no dialogue).
	static TArray<FEchoRescueDialogueOption> DialogueForBeat(FName BeatId);

private:
	// Builders for the tables above (plain member assignment).
	static TArray<FEchoRescueQuestSpec> BuildQuests();
	static TArray<FEchoRescueBeatSpec> BuildBeats();
	static TArray<FEchoRescueTriggerSpec> BuildTriggers();
	static TArray<FEchoRescueChecklistEntry> BuildChecklist();
	static TArray<FEchoRescueDialogueOption> BuildDialogue();
};
