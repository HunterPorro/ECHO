// Rescue-director data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_rescue_data.py
// Mirrors the Python directors: 3 quests, 11 beats,
// 13 triggers, 4 checklist entries, 4 dialogue options
// (rescue_anchors.py QUESTS / BEATS / TRIGGERS /
// CHECKLIST / DIALOGUE).

#include "EchoRescueData.h"

const TArray<FEchoRescueQuestSpec>& FEchoRescueData::GetQuests()
{
	static TArray<FEchoRescueQuestSpec> Quests = BuildQuests();
	return Quests;
}

const FEchoRescueQuestSpec* FEchoRescueData::FindQuest(FName QuestId)
{
	for (const FEchoRescueQuestSpec& Quest : GetQuests())
	{
		if (Quest.QuestId == QuestId)
		{
			return &Quest;
		}
	}
	return nullptr;
}

const TArray<FEchoRescueBeatSpec>& FEchoRescueData::GetBeats()
{
	static TArray<FEchoRescueBeatSpec> Beats = BuildBeats();
	return Beats;
}

TArray<FEchoRescueBeatSpec> FEchoRescueData::BeatsForQuest(FName QuestId)
{
	TArray<FEchoRescueBeatSpec> Out;
	for (const FEchoRescueBeatSpec& Beat : GetBeats())
	{
		if (Beat.QuestId == QuestId)
		{
			Out.Add(Beat);
		}
	}
	return Out;
}

const FEchoRescueBeatSpec* FEchoRescueData::FindBeat(FName BeatId)
{
	for (const FEchoRescueBeatSpec& Beat : GetBeats())
	{
		if (Beat.BeatId == BeatId)
		{
			return &Beat;
		}
	}
	return nullptr;
}

const TArray<FEchoRescueTriggerSpec>& FEchoRescueData::GetTriggers()
{
	static TArray<FEchoRescueTriggerSpec> Triggers = BuildTriggers();
	return Triggers;
}

const FEchoRescueTriggerSpec* FEchoRescueData::FindTrigger(FName TriggerId)
{
	for (const FEchoRescueTriggerSpec& Trigger : GetTriggers())
	{
		if (Trigger.TriggerId == TriggerId)
		{
			return &Trigger;
		}
	}
	return nullptr;
}

TArray<FEchoRescueChecklistEntry> FEchoRescueData::ChecklistForBeat(FName BeatId)
{
	TArray<FEchoRescueChecklistEntry> Out;
	for (const FEchoRescueChecklistEntry& Entry : BuildChecklist())
	{
		if (Entry.BeatId == BeatId)
		{
			Out.Add(Entry);
		}
	}
	return Out;
}

TArray<FEchoRescueDialogueOption> FEchoRescueData::DialogueForBeat(FName BeatId)
{
	TArray<FEchoRescueDialogueOption> Out;
	for (const FEchoRescueDialogueOption& Option : BuildDialogue())
	{
		if (Option.BeatId == BeatId)
		{
			Out.Add(Option);
		}
	}
	return Out;
}

TArray<FEchoRescueQuestSpec> FEchoRescueData::BuildQuests()
{
	TArray<FEchoRescueQuestSpec> Out;
	{
		FEchoRescueQuestSpec Spec;
		Spec.QuestId = FName(TEXT("RQ_CHINA"));
		Spec.Name = TEXT("The Scholar of Chang'an");
		Spec.AnchorId = FName(TEXT("R1"));
		Spec.Map = FName(TEXT("L_Anchor_Changan"));
		Spec.Era = TEXT("Tang dynasty Chang'an, 8th century");
		Spec.Summary = TEXT("The Death Squad is hunting the court astronomer. Warn him, hide him, misdirect the squad, walk him to the gate.");
		Spec.RippleAnchor = FName(TEXT("R1"));
		Spec.RippleAct = FName(TEXT("save_scholar"));
		Spec.WarnFlag = FName(TEXT("warned_scholar"));
		Out.Add(Spec);
	}
	{
		FEchoRescueQuestSpec Spec;
		Spec.QuestId = FName(TEXT("RQ_KHAN"));
		Spec.Name = TEXT("The Boy on the Steppe");
		Spec.AnchorId = FName(TEXT("R2"));
		Spec.Map = FName(TEXT("L_Anchor_Steppe"));
		Spec.Era = TEXT("Mongolia, 1100s");
		Spec.Summary = TEXT("The Death Squad is hunting young Temujin. Warn the camp, hide the boy in the felt tents, lead the squad away. No child is harmed; no killing is playable.");
		Spec.RippleAnchor = FName(TEXT("R2"));
		Spec.RippleAct = FName(TEXT("save_temujin"));
		Spec.WarnFlag = FName(TEXT("warned_camp"));
		Out.Add(Spec);
	}
	{
		FEchoRescueQuestSpec Spec;
		Spec.QuestId = FName(TEXT("RQ_CHICAGO"));
		Spec.Name = TEXT("The Neighbour Boy");
		Spec.AnchorId = FName(TEXT("R3"));
		Spec.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.Era = TEXT("early-1900s Chicago");
		Spec.Summary = TEXT("The Death Squad raided the block. Find the neighbour boy, hide him in the alley, get him to the streetcar.");
		Spec.RippleAnchor = FName(TEXT("R3"));
		Spec.RippleAct = FName(TEXT("save_boy"));
		Spec.WarnFlag = NAME_None;
		Out.Add(Spec);
	}
	return Out;
}

TArray<FEchoRescueBeatSpec> FEchoRescueData::BuildBeats()
{
	TArray<FEchoRescueBeatSpec> Out;
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R1B.1"));
		Spec.QuestId = FName(TEXT("RQ_CHINA"));
		Spec.Name = TEXT("The Scholar of Chang'an");
		Spec.Objective = TEXT("Reach the observatory.");
		Spec.Trigger = FName(TEXT("TRG_R1_Observatory"));
		Spec.Mechanic = TEXT("walk");
		Spec.OnStart = TEXT("Chang'an, 8th century. The court astronomer is at the observatory \u2014 and the Death Squad is already in the city.");
		Spec.OnDone = TEXT("The observatory. He is inside, charting the stars, and he has no idea what is coming.");
		Spec.Checkpoint = FVector(-2000, 0, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R1B.2"));
		Spec.QuestId = FName(TEXT("RQ_CHINA"));
		Spec.Name = TEXT("The Scholar of Chang'an");
		Spec.Objective = TEXT("Warn the scholar \u2014 or stay silent.");
		Spec.Trigger = FName(TEXT("TRG_R1_Warn"));
		Spec.Mechanic = TEXT("dialogue: warn him, or stay silent");
		Spec.OnStart = TEXT("The scholar looks up from his charts. Say something, or don't.");
		Spec.OnDone = TEXT("Choice made. The present only remembers this rescue if you warned him.");
		Spec.Checkpoint = FVector(-1000, 500, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R1B.3"));
		Spec.QuestId = FName(TEXT("RQ_CHINA"));
		Spec.Name = TEXT("The Scholar of Chang'an");
		Spec.Objective = TEXT("Leave 2 false trails for the squad.");
		Spec.Trigger = FName(TEXT("TRG_R1_Trail1"));
		Spec.Mechanic = TEXT("checklist: 2 false trails");
		Spec.OnStart = TEXT("False trails: a dropped scroll here, a lantern left burning there. The squad follows the wrong road.");
		Spec.OnDone = TEXT("Two false trails. The squad is on the wrong road.");
		Spec.Checkpoint = FVector(0, 0, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R1B.4"));
		Spec.QuestId = FName(TEXT("RQ_CHINA"));
		Spec.Name = TEXT("The Scholar of Chang'an");
		Spec.Objective = TEXT("Walk the scholar to the city gate.");
		Spec.Trigger = FName(TEXT("TRG_R1_Gate"));
		Spec.Mechanic = TEXT("walk");
		Spec.OnStart = TEXT("Walk him to the gate. Quiet. The squad is behind you, not ahead of you.");
		Spec.OnDone = TEXT("He is through the gate. The scholar lives \u2014 and if you warned him, the present will remember.");
		Spec.Checkpoint = FVector(2000, 0, 120.0);
		Spec.CheckpointYaw = 180f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R2B.1"));
		Spec.QuestId = FName(TEXT("RQ_KHAN"));
		Spec.Name = TEXT("The Boy on the Steppe");
		Spec.Objective = TEXT("Reach the camp.");
		Spec.Trigger = FName(TEXT("TRG_R2_Camp"));
		Spec.Mechanic = TEXT("walk");
		Spec.OnStart = TEXT("Mongolia, 1100s. The Death Squad is hunting a boy in this camp. You know who he becomes. They do too.");
		Spec.OnDone = TEXT("The camp. Felt tents, smoke, horses \u2014 and a boy who does not know he is the target.");
		Spec.Checkpoint = FVector(-2000, 0, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R2B.2"));
		Spec.QuestId = FName(TEXT("RQ_KHAN"));
		Spec.Name = TEXT("The Boy on the Steppe");
		Spec.Objective = TEXT("Warn the camp \u2014 or stay silent.");
		Spec.Trigger = FName(TEXT("TRG_R2_Warn"));
		Spec.Mechanic = TEXT("dialogue: warn the camp, or stay silent");
		Spec.OnStart = TEXT("The camp is asleep. Say something, or don't.");
		Spec.OnDone = TEXT("Choice made. The present only remembers this rescue if you warned them.");
		Spec.Checkpoint = FVector(-1500, 0, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R2B.3"));
		Spec.QuestId = FName(TEXT("RQ_KHAN"));
		Spec.Name = TEXT("The Boy on the Steppe");
		Spec.Objective = TEXT("Hide the boy in the felt tents.");
		Spec.Trigger = FName(TEXT("TRG_R2_Hide"));
		Spec.Mechanic = TEXT("hold (3 s): hiding the boy");
		Spec.OnStart = TEXT("Hide him in the felt tents. Hold still. The squad is coming through the camp.");
		Spec.OnDone = TEXT("He is hidden. The squad passes the tents and keeps walking.");
		Spec.Checkpoint = FVector(-1000, 500, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R2B.4"));
		Spec.QuestId = FName(TEXT("RQ_KHAN"));
		Spec.Name = TEXT("The Boy on the Steppe");
		Spec.Objective = TEXT("Lead the squad away. Two false trails.");
		Spec.Trigger = FName(TEXT("TRG_R2_Trail1"));
		Spec.Mechanic = TEXT("checklist: 2 false trails");
		Spec.OnStart = TEXT("Lead them away from the camp. Two false trails, then the ridge. The boy stays hidden.");
		Spec.OnDone = TEXT("The squad is on the wrong trail, heading for the ridge. The boy is safe. Nobody in the camp was touched.");
		Spec.Checkpoint = FVector(1500, -1000, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R3B.1"));
		Spec.QuestId = FName(TEXT("RQ_CHICAGO"));
		Spec.Name = TEXT("The Neighbour Boy");
		Spec.Objective = TEXT("Find the neighbour boy.");
		Spec.Trigger = FName(TEXT("TRG_R3_Find"));
		Spec.Mechanic = TEXT("walk");
		Spec.OnStart = TEXT("Early-1900s Chicago, after the raid. The neighbour boy is still on the block. Find him before the squad comes back.");
		Spec.OnDone = TEXT("Found him \u2014 in the alley, hiding behind the crates.");
		Spec.Checkpoint = FVector(-2000, -1000, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R3B.2"));
		Spec.QuestId = FName(TEXT("RQ_CHICAGO"));
		Spec.Name = TEXT("The Neighbour Boy");
		Spec.Objective = TEXT("Hide him in the alley.");
		Spec.Trigger = FName(TEXT("TRG_R3_Hide"));
		Spec.Mechanic = TEXT("hold (3 s): hiding the boy");
		Spec.OnStart = TEXT("Hide him. Hold still. The squad is on the street.");
		Spec.OnDone = TEXT("He is hidden. The squad passes the alley and keeps walking.");
		Spec.Checkpoint = FVector(-1800, -800, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueBeatSpec Spec;
		Spec.BeatId = FName(TEXT("R3B.3"));
		Spec.QuestId = FName(TEXT("RQ_CHICAGO"));
		Spec.Name = TEXT("The Neighbour Boy");
		Spec.Objective = TEXT("Get him to the streetcar.");
		Spec.Trigger = FName(TEXT("TRG_R3_Streetcar"));
		Spec.Mechanic = TEXT("walk");
		Spec.OnStart = TEXT("The streetcar is at the end of the block. Walk him there, quiet.");
		Spec.OnDone = TEXT("He is on the streetcar. The boy lives \u2014 and the present will remember.");
		Spec.Checkpoint = FVector(-1500, 0, 120.0);
		Spec.CheckpointYaw = 0f;
		Out.Add(Spec);
	}
	return Out;
}

TArray<FEchoRescueTriggerSpec> FEchoRescueData::BuildTriggers()
{
	TArray<FEchoRescueTriggerSpec> Out;
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R1_Observatory"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(-1000, 500, 120.0);
		Spec.Extents = FVector(300, 300, 240);
		Spec.BeatId = FName(TEXT("R1B.1"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R1_Warn"));
		Spec.Kind = FName(TEXT("dialogue"));
		Spec.Centre = FVector(-1000, 500, 120.0);
		Spec.Extents = FVector(240, 240, 240);
		Spec.BeatId = FName(TEXT("R1B.2"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R1_Trail1"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(-500, 1000, 120.0);
		Spec.Extents = FVector(200, 200, 240);
		Spec.BeatId = FName(TEXT("R1B.3"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R1_Trail2"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(500, -500, 120.0);
		Spec.Extents = FVector(200, 200, 240);
		Spec.BeatId = FName(TEXT("R1B.3"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R1_Gate"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(2000, 0, 120.0);
		Spec.Extents = FVector(300, 300, 240);
		Spec.BeatId = FName(TEXT("R1B.4"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R2_Camp"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(-1500, 0, 120.0);
		Spec.Extents = FVector(300, 300, 240);
		Spec.BeatId = FName(TEXT("R2B.1"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R2_Warn"));
		Spec.Kind = FName(TEXT("dialogue"));
		Spec.Centre = FVector(-1500, 0, 120.0);
		Spec.Extents = FVector(240, 240, 240);
		Spec.BeatId = FName(TEXT("R2B.2"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R2_Hide"));
		Spec.Kind = FName(TEXT("hold"));
		Spec.Centre = FVector(-1000, 500, 120.0);
		Spec.Extents = FVector(240, 240, 240);
		Spec.BeatId = FName(TEXT("R2B.3"));
		Spec.Note = TEXT("Hiding the boy");
		Spec.HoldSeconds = 3.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R2_Trail1"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(1000, 1000, 120.0);
		Spec.Extents = FVector(200, 200, 240);
		Spec.BeatId = FName(TEXT("R2B.4"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R2_Trail2"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(1500, -1000, 120.0);
		Spec.Extents = FVector(200, 200, 240);
		Spec.BeatId = FName(TEXT("R2B.4"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R3_Find"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(-1800, -800, 120.0);
		Spec.Extents = FVector(300, 300, 240);
		Spec.BeatId = FName(TEXT("R3B.1"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R3_Hide"));
		Spec.Kind = FName(TEXT("hold"));
		Spec.Centre = FVector(-1800, -800, 120.0);
		Spec.Extents = FVector(240, 240, 240);
		Spec.BeatId = FName(TEXT("R3B.2"));
		Spec.Note = TEXT("Hiding the boy");
		Spec.HoldSeconds = 3.0f;
		Out.Add(Spec);
	}
	{
		FEchoRescueTriggerSpec Spec;
		Spec.TriggerId = FName(TEXT("TRG_R3_Streetcar"));
		Spec.Kind = FName(TEXT("objective"));
		Spec.Centre = FVector(-1500, 0, 120.0);
		Spec.Extents = FVector(300, 300, 240);
		Spec.BeatId = FName(TEXT("R3B.3"));
		Spec.Note = TEXT("");
		Spec.HoldSeconds = 0.0f;
		Out.Add(Spec);
	}
	return Out;
}

TArray<FEchoRescueChecklistEntry> FEchoRescueData::BuildChecklist()
{
	TArray<FEchoRescueChecklistEntry> Out;
	{
		FEchoRescueChecklistEntry Entry;
		Entry.BeatId = FName(TEXT("R1B.3"));
		Entry.TriggerId = FName(TEXT("TRG_R1_Trail1"));
		Entry.Label = TEXT("false trail 1: a dropped scroll");
		Out.Add(Entry);
	}
	{
		FEchoRescueChecklistEntry Entry;
		Entry.BeatId = FName(TEXT("R1B.3"));
		Entry.TriggerId = FName(TEXT("TRG_R1_Trail2"));
		Entry.Label = TEXT("false trail 2: a lantern left burning");
		Out.Add(Entry);
	}
	{
		FEchoRescueChecklistEntry Entry;
		Entry.BeatId = FName(TEXT("R2B.4"));
		Entry.TriggerId = FName(TEXT("TRG_R2_Trail1"));
		Entry.Label = TEXT("false trail 1: hoofprints toward the ridge");
		Out.Add(Entry);
	}
	{
		FEchoRescueChecklistEntry Entry;
		Entry.BeatId = FName(TEXT("R2B.4"));
		Entry.TriggerId = FName(TEXT("TRG_R2_Trail2"));
		Entry.Label = TEXT("false trail 2: a dropped saddle blanket");
		Out.Add(Entry);
	}
	return Out;
}

TArray<FEchoRescueDialogueOption> FEchoRescueData::BuildDialogue()
{
	TArray<FEchoRescueDialogueOption> Out;
	{
		FEchoRescueDialogueOption Option;
		Option.BeatId = FName(TEXT("R1B.2"));
		Option.Tag = FName(TEXT("warn"));
		Option.Text = TEXT("Warn him \u2014 the Death Squad is coming for him.");
		Option.Response = TEXT("The scholar believes you. He packs his charts and follows you.");
		Out.Add(Option);
	}
	{
		FEchoRescueDialogueOption Option;
		Option.BeatId = FName(TEXT("R1B.2"));
		Option.Tag = FName(TEXT("silent"));
		Option.Text = TEXT("Say nothing. Let him finish his charts.");
		Option.Response = TEXT("You say nothing. The rescue still works \u2014 but nobody will remember it.");
		Out.Add(Option);
	}
	{
		FEchoRescueDialogueOption Option;
		Option.BeatId = FName(TEXT("R2B.2"));
		Option.Tag = FName(TEXT("warn"));
		Option.Text = TEXT("Warn the camp \u2014 the Death Squad is hunting the boy.");
		Option.Response = TEXT("The camp believes you. They hide the boy and keep him quiet.");
		Out.Add(Option);
	}
	{
		FEchoRescueDialogueOption Option;
		Option.BeatId = FName(TEXT("R2B.2"));
		Option.Tag = FName(TEXT("silent"));
		Option.Text = TEXT("Say nothing. Let the camp sleep.");
		Option.Response = TEXT("You say nothing. The rescue still works \u2014 but nobody will remember it.");
		Out.Add(Option);
	}
	return Out;
}
