// Hub data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_hub_data.py
// Mirrors the Python directors: 25 chapters (18 Josh + 7 Rivers), 207 beats, 129 choice effects, 8 beat effects, 4 beat notes, 24 ending lenses
// (josh_beats.py CHAPTERS / BEATS / TRIGGERS /
// DIALOGUE / CHECKLIST, rivers_beats.py CHAPTERS /
// BEATS / TRIGGERS / DIALOGUE / BEAT_EFFECTS /
// UNLOCKS / RETURN_TO / RETURN_MAP, dialogue.py
// CHOICE_EFFECTS after deepen/deepen3/deepen4.
// register(), epilogue.py ENDING_LENSES /
// HISTORIC_SAVE_FLAGS / ending_for, josh_runtime.py
// _complete for the Josh specials and notes).

#include "EchoHubData.h"

const TMap<FName, FEchoHubChapterSpec>& FEchoHubData::GetChapters()
{
	static TMap<FName, FEchoHubChapterSpec> Chapters = BuildChapters();
	return Chapters;
}

const TArray<FName>& FEchoHubData::GetChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("7")),
		FName(TEXT("8")),
		FName(TEXT("9")),
		FName(TEXT("9b")),
		FName(TEXT("10")),
		FName(TEXT("11")),
		FName(TEXT("11b")),
		FName(TEXT("12")),
		FName(TEXT("13")),
		FName(TEXT("13b")),
		FName(TEXT("13c")),
		FName(TEXT("14")),
		FName(TEXT("15")),
		FName(TEXT("16")),
		FName(TEXT("17")),
		FName(TEXT("18")),
		FName(TEXT("19")),
		FName(TEXT("E")),
		FName(TEXT("RV1")),
		FName(TEXT("RV2")),
		FName(TEXT("RV3")),
		FName(TEXT("RV4")),
		FName(TEXT("RV5")),
		FName(TEXT("RV6")),
		FName(TEXT("RV7")),
	};
	return Order;
}

const TArray<FName>& FEchoHubData::GetJoshChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("7")),
		FName(TEXT("8")),
		FName(TEXT("9")),
		FName(TEXT("9b")),
		FName(TEXT("10")),
		FName(TEXT("11")),
		FName(TEXT("11b")),
		FName(TEXT("12")),
		FName(TEXT("13")),
		FName(TEXT("13b")),
		FName(TEXT("13c")),
		FName(TEXT("14")),
		FName(TEXT("15")),
		FName(TEXT("16")),
		FName(TEXT("17")),
		FName(TEXT("18")),
		FName(TEXT("19")),
		FName(TEXT("E")),
	};
	return Order;
}

const TArray<FName>& FEchoHubData::GetRiversChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("RV1")),
		FName(TEXT("RV2")),
		FName(TEXT("RV3")),
		FName(TEXT("RV4")),
		FName(TEXT("RV5")),
		FName(TEXT("RV6")),
		FName(TEXT("RV7")),
	};
	return Order;
}

const FEchoHubChapterSpec* FEchoHubData::FindChapter(FName ChapterId)
{
	return GetChapters().Find(ChapterId);
}

const FEchoHubChapterSpec* FEchoHubData::FindChapterForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoHubChapterSpec>& Pair : GetChapters())
	{
		if (Pair.Value.FindBeat(BeatId))
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

const TArray<FEchoHubChoiceEffect>& FEchoHubData::GetChoiceEffects()
{
	static TArray<FEchoHubChoiceEffect> Effects = BuildChoiceEffects();
	return Effects;
}

const FEchoHubChoiceEffect* FEchoHubData::FindChoiceEffect(FName BeatId, FName Tag)
{
	for (const FEchoHubChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId && Effect.Tag == Tag)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TArray<FName> FEchoHubData::GetChoiceTags(FName BeatId)
{
	TArray<FName> Tags;
	for (const FEchoHubChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			Tags.Add(Effect.Tag);
		}
	}
	return Tags;
}

const TArray<FEchoHubBeatEffect>& FEchoHubData::GetBeatEffects()
{
	static TArray<FEchoHubBeatEffect> Effects = BuildBeatEffects();
	return Effects;
}

const FEchoHubBeatEffect* FEchoHubData::FindBeatEffect(FName BeatId)
{
	for (const FEchoHubBeatEffect& Effect : GetBeatEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			return &Effect;
		}
	}
	return nullptr;
}

const TArray<FEchoHubBeatNote>& FEchoHubData::GetBeatNotes()
{
	static TArray<FEchoHubBeatNote> Notes = BuildBeatNotes();
	return Notes;
}

const FEchoHubBeatNote* FEchoHubData::FindBeatNote(FName BeatId)
{
	for (const FEchoHubBeatNote& Note : GetBeatNotes())
	{
		if (Note.BeatId == BeatId)
		{
			return &Note;
		}
	}
	return nullptr;
}

const TArray<FEchoEndingLensSpec>& FEchoHubData::GetEndingLenses()
{
	static TArray<FEchoEndingLensSpec> Lenses = BuildEndingLenses();
	return Lenses;
}

const FEchoEndingLensSpec* FEchoHubData::FindEndingLens(FName LensId)
{
	for (const FEchoEndingLensSpec& Lens : GetEndingLenses())
	{
		if (Lens.LensId == LensId)
		{
			return &Lens;
		}
	}
	return nullptr;
}

const TArray<FName>& FEchoHubData::GetHistoricSaveFlags()
{
	static TArray<FName> Flags = BuildHistoricSaveFlags();
	return Flags;
}

TMap<FName, FEchoHubChapterSpec> FEchoHubData::BuildChapters()
{
	TMap<FName, FEchoHubChapterSpec> Chapters;
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("7"));
		Chapter.Name = FString(TEXT("Two Worlds"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S1;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("8"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.1"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("Wake Up"));
			Beat.Objective = FString(TEXT("Wake up. First person. The room is wrong."));
			Beat.Trigger = FName(TEXT("TRG_J07_Wake"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight, first time"));
			Beat.OnStart = FString(TEXT("You wake up. Your room. Your photos. One of them has no dad in it."));
			Beat.OnDone = FString(TEXT("The photos flicker. Dad is there. Dad is not there."));
			Beat.CheckpointLocation = FVector(-1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.1a"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("The Textbook"));
			Beat.Objective = FString(TEXT("Three things changed overnight \u2014 a photo, a textbook, a newspaper. Link each to what it proves."));
			Beat.Trigger = FName(TEXT("TRG_J07_Textbook"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 changed things to what they prove (D.link)"));
			Beat.OnStart = FString(TEXT("The room is wrong in three ways. Name each one."));
			Beat.OnDone = FString(TEXT("Three links. Home changed, school changed, the day itself changed. You are not imagining it."));
			Beat.CheckpointLocation = FVector(-1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.2"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("Two Photos"));
			Beat.Objective = FString(TEXT("Look at the photos. Both versions are true."));
			Beat.Trigger = FName(TEXT("TRG_J07_Photos"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("You remember a dad who died. You remember a dad who lived."));
			Beat.CheckpointLocation = FVector(-1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.2a"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("Dad's Chair"));
			Beat.Objective = FString(TEXT("Dad's chair. Empty, in one version. Occupied, in the other."));
			Beat.Trigger = FName(TEXT("TRG_J07A_Chair"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: Dad's chair, in both versions"));
			Beat.OnStart = FString(TEXT("Dad's chair. Empty, in one version. Occupied, in the other."));
			Beat.OnDone = FString(TEXT("You remember him alive. You remember him dead. Both are true, and neither helps."));
			Beat.CheckpointLocation = FVector(-1250.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.3"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("The Billboard"));
			Beat.Objective = FString(TEXT("Run to the corner. The billboard is Rivers."));
			Beat.Trigger = FName(TEXT("TRG_J07_Billboard"));
			Beat.Mechanic = FString(TEXT("walk: the street flickers between peace and war"));
			Beat.OnStart = FString(TEXT("Outside: a billboard of Dr. Rivers. Then a vision of him in the bodega, years ago."));
			Beat.OnDone = FString(TEXT("The city is wrong. You can feel it in your teeth."));
			Beat.CheckpointLocation = FVector(-500.0, 2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.3a"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("The Neighbour"));
			Beat.Objective = FString(TEXT("A neighbour on her step asks if you are all right. What do you tell her?"));
			Beat.Trigger = FName(TEXT("TRG_J07A_Neighbour"));
			Beat.Mechanic = FString(TEXT("dialogue: the neighbour \u2014 lie, or tell her the truth"));
			Beat.OnStart = FString(TEXT("A neighbour, on her step. 'You look like you have seen a ghost, honey.'"));
			Beat.OnDone = FString(TEXT("She goes back inside. The street flickers behind her. You told her something, and the world kept it."));
			Beat.CheckpointLocation = FVector(-500.0, 2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.4"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("Run"));
			Beat.Objective = FString(TEXT("Run to the ruined school. Bombs are falling."));
			Beat.Trigger = FName(TEXT("TRG_J07_Run1"));
			Beat.Mechanic = FString(TEXT("checklist: sprint the alley as the street flickers"));
			Beat.OnStart = FString(TEXT("Bombs. Tanks. Run."));
			Beat.OnDone = FString(TEXT("The school is a ruin. You pass out inside."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J07_Run1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the alley mouth")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J07_Run2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the corner, under the El")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J07_Run3")));
			Beat.ChecklistLabels.Add(FString(TEXT("the ruined school doors")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.4a"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("The Survivor"));
			Beat.Objective = FString(TEXT("A man hides in the ruined school doorway. The bombs are still falling. What do you tell him?"));
			Beat.Trigger = FName(TEXT("TRG_J07A_Survivor"));
			Beat.Mechanic = FString(TEXT("dialogue: the survivor in the doorway \u2014 tell him the truth, or lie"));
			Beat.OnStart = FString(TEXT("A man, hiding in the school doorway. 'Are the bombs over? Tell me they are over.'"));
			Beat.OnDone = FString(TEXT("He stays, or he goes. Whatever you told him, he believes it."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.5"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("The Ripple"));
			Beat.Objective = FString(TEXT("The world changes around you. S1 -> S2, live."));
			Beat.Trigger = FName(TEXT("TRG_J07_Ripple"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. The city rewrites itself while you watch."));
			Beat.OnDone = FString(TEXT("S2 Fracture. The war is real now."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J07.5a"));
			Beat.ChapterId = FName(TEXT("7"));
			Beat.Name = FString(TEXT("The Neighbour's Door"));
			Beat.Objective = FString(TEXT("A neighbour knocks on the ruined school door, looking for her son. Knock back, or let her pass?"));
			Beat.Trigger = FName(TEXT("TRG_J07B_Neighbour"));
			Beat.Mechanic = FString(TEXT("dialogue: the neighbour at the door \u2014 knock back, or let her pass"));
			Beat.OnStart = FString(TEXT("A knock. A woman's voice, through the door. 'Is anyone in there? My boy ran this way.'"));
			Beat.OnDone = FString(TEXT("She goes on, or she stays. Whatever you said, she heard it."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("8"));
		Chapter.Name = FString(TEXT("Interlude: The Squad"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Death Squad operative (Unit 14)"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("9"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.1"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Breach"));
			Beat.Objective = FString(TEXT("Breach the apartment. Early-1900s Chicago."));
			Beat.Trigger = FName(TEXT("TRG_J08_Breach"));
			Beat.Mechanic = FString(TEXT("combat: breach-and-clear, staged (Unit 14)"));
			Beat.OnStart = FString(TEXT("Chicago, early 1900s. The squad stacks on the door."));
			Beat.OnDone = FString(TEXT("The door is down. The apartment is quiet."));
			Beat.CheckpointLocation = FVector(2500.0, -2500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.2"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Capone"));
			Beat.Objective = FString(TEXT("A young Al Capone. The squad does what it came to do."));
			Beat.Trigger = FName(TEXT("TRG_J08_Capone"));
			Beat.Mechanic = FString(TEXT("combat: staged \u2014 a fixed point, not a choice"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("It is done. History just changed, and nobody in 1900 knows it yet."));
			Beat.CheckpointLocation = FVector(2500.0, -2500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.3"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("The Robbery Night"));
			Beat.Objective = FString(TEXT("Rivers ambushes the burglars at his own house. Isabella lives."));
			Beat.Trigger = FName(TEXT("TRG_J08_RobberyNight"));
			Beat.Mechanic = FString(TEXT("stealth: watch from the side of the house"));
			Beat.OnStart = FString(TEXT("The same night, from the other side. Rivers is waiting in the dark."));
			Beat.OnDone = FString(TEXT("Isabella comes home, takes her medicine, and lives."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.4"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Khan"));
			Beat.Objective = FString(TEXT("A flash. Another flat, another child. You did not choose this."));
			Beat.Trigger = FName(TEXT("TRG_J08_Khan"));
			Beat.Mechanic = FString(TEXT("flash: Timeline Sight vision only \u2014 NON-PLAYABLE. The squad's worst act is shown, never played. No kill input, no choice."));
			Beat.OnStart = FString(TEXT("A flash, not a memory you chose. The squad, another flat, another child."));
			Beat.OnDone = FString(TEXT("You did not do that. You watched it happen in a vision. It still happened."));
			Beat.CheckpointLocation = FVector(2500.0, -2500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.5"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Debrief"));
			Beat.Objective = FString(TEXT("The squad leader asks what you saw in the flash."));
			Beat.Trigger = FName(TEXT("TRG_J08_Debrief"));
			Beat.Mechanic = FString(TEXT("dialogue: what do you tell the squad leader"));
			Beat.OnStart = FString(TEXT("The leader watches you. 'You went pale. What did you see?'"));
			Beat.OnDone = FString(TEXT("You answer. The squad moves on. The war does not wait for what you saw."));
			Beat.CheckpointLocation = FVector(2500.0, -2500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.5a"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("What You Saw, Again"));
			Beat.Objective = FString(TEXT("Alone with the leader: he asks again what the flash showed."));
			Beat.Trigger = FName(TEXT("TRG_J08A_Saw"));
			Beat.Mechanic = FString(TEXT("dialogue: the leader presses again \u2014 tell him about the child, or stay cold"));
			Beat.OnStart = FString(TEXT("The leader waits until the others are gone. 'Tell me what you saw. The real version.'"));
			Beat.OnDone = FString(TEXT("You answer. He does not argue. He just files it away, the way soldiers file things."));
			Beat.CheckpointLocation = FVector(2500.0, -2500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.6"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Rivers Waits"));
			Beat.Objective = FString(TEXT("Rivers is in the dark of his own house, waiting for the burglars."));
			Beat.Trigger = FName(TEXT("TRG_J08_RiversWaits"));
			Beat.Mechanic = FString(TEXT("hold: Rivers waits in the dark (4 s)"));
			Beat.OnStart = FString(TEXT("The same night, from the other side. Rivers is waiting in the dark."));
			Beat.OnDone = FString(TEXT("Footsteps. The door. He does not move yet."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.6a"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Rivers' Hands"));
			Beat.Objective = FString(TEXT("Rivers waits in the dark. The leader watches him. Ask what his hands did, or stay silent?"));
			Beat.Trigger = FName(TEXT("TRG_J08B_Hands"));
			Beat.Mechanic = FString(TEXT("dialogue: the leader, watching Rivers wait \u2014 ask what his hands did, or stay silent"));
			Beat.OnStart = FString(TEXT("The leader nods toward the dark house. 'He is in there, waiting. Ask me what his hands did.'"));
			Beat.OnDone = FString(TEXT("The leader files your answer away, the way soldiers file things."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.7"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("The Ambush"));
			Beat.Objective = FString(TEXT("Rivers takes the burglars. Isabella lives."));
			Beat.Trigger = FName(TEXT("TRG_J08_Ambush"));
			Beat.Mechanic = FString(TEXT("combat: staged ambush \u2014 Rivers takes the burglars; Isabella lives. A fixed point, not a choice"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("It is over in seconds. The house is quiet. The timeline holds her this time."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.8"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Isabella Lives"));
			Beat.Objective = FString(TEXT("Isabella comes home, takes her medicine, and lives."));
			Beat.Trigger = FName(TEXT("TRG_J08_IsabellaLives"));
			Beat.Mechanic = FString(TEXT("objective: Isabella comes home, takes her medicine, and lives"));
			Beat.OnStart = FString(TEXT("Headlights in the drive. She comes in, tired, alive."));
			Beat.OnDone = FString(TEXT("She is alive. The timeline holds her this time."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.9"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("Collapse"));
			Beat.Objective = FString(TEXT("Crossing back costs you. The vision ends."));
			Beat.Trigger = FName(TEXT("TRG_J08_Collapse"));
			Beat.Mechanic = FString(TEXT("hold: crossing back costs you \u2014 headache +25, you collapse (3 s)"));
			Beat.OnStart = FString(TEXT("The flat is gone. The house is gone. Your head is splitting."));
			Beat.OnDone = FString(TEXT("You wake up in the school. The interlude is over. The war is still real."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J08.9a"));
			Beat.ChapterId = FName(TEXT("8"));
			Beat.Name = FString(TEXT("The Other Timeline"));
			Beat.Objective = FString(TEXT("One last sight as the vision ends: the house, whole, Dad alive."));
			Beat.Trigger = FName(TEXT("TRG_J08A_Other"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 the other version of the night, shown not played"));
			Beat.OnStart = FString(TEXT("The house, whole. Dad, alive, reading in the chair. The other version of the night."));
			Beat.OnDone = FString(TEXT("Then it is gone. The school is a ruin again. You remember both versions, and that is the cost."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("9"));
		Chapter.Name = FString(TEXT("Strangers"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("9b"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.1"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("Strangers"));
			Beat.Objective = FString(TEXT("They do not know you. Prove you know them."));
			Beat.Trigger = FName(TEXT("TRG_J09_Persuade"));
			Beat.Mechanic = FString(TEXT("dialogue: memory persuasion \u2014 pick the right personal fact"));
			Beat.OnStart = FString(TEXT("Dylan, Charlie and Ava. None of them know you. In this timeline Ava is not your girlfriend."));
			Beat.OnDone = FString(TEXT("They believe you. Or they believe you enough to listen."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.1a"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("Charlie's Joke Falls Flat"));
			Beat.Objective = FString(TEXT("Charlie jokes. Dylan snaps. Whose side are you on?"));
			Beat.Trigger = FName(TEXT("TRG_J09A_Joke"));
			Beat.Mechanic = FString(TEXT("dialogue: Charlie jokes, Dylan snaps \u2014 whose side are you on"));
			Beat.OnStart = FString(TEXT("Charlie tries a joke. It falls flat. Dylan snaps at him."));
			Beat.OnDone = FString(TEXT("The three of them look at you differently now. You picked a side, and they noticed."));
			Beat.CheckpointLocation = FVector(1250.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.2"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("The Chalkboard"));
			Beat.Objective = FString(TEXT("Work it out on the chalkboard. Link the bodega, the fire, and Rivers."));
			Beat.Trigger = FName(TEXT("TRG_J09_Chalk"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 pieces of evidence (D.link)"));
			Beat.OnStart = FString(TEXT("The textbook flickers: '50 colonies' becomes 'History of America'."));
			Beat.OnDone = FString(TEXT("Rivers caused this. The chalkboard says so, in your handwriting."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.3"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("Ava Remembers"));
			Beat.Objective = FString(TEXT("Ava half-remembers you. She passes out."));
			Beat.Trigger = FName(TEXT("TRG_J09_Ava"));
			Beat.Mechanic = FString(TEXT("dialogue: tone only \u2014 she remembers, and it hurts"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("She saw it too. Whatever it was, she saw it."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.3a"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("Ava's Headache"));
			Beat.Objective = FString(TEXT("Ava's half-memory gives her a headache. Hold her hand through it."));
			Beat.Trigger = FName(TEXT("TRG_J09A_Headache"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Ava's half-memory, and the headache it brings"));
			Beat.OnStart = FString(TEXT("Ava's head splits. She half-remembers you, and it hurts her."));
			Beat.OnDone = FString(TEXT("You hold her hand until it passes. She does not remember you yet. But her hand remembers yours."));
			Beat.CheckpointLocation = FVector(1500.0, 1250.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.4"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("The Textbook"));
			Beat.Objective = FString(TEXT("The textbook changes in your hands. Timeline Sight, again."));
			Beat.Trigger = FName(TEXT("TRG_J09_Textbook"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Two histories, one book. You are the only one who can see both."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.4a"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("The Changed Page"));
			Beat.Objective = FString(TEXT("Ava asks what the book said before it changed. Tell her, or keep it to yourself."));
			Beat.Trigger = FName(TEXT("TRG_J09A_Page"));
			Beat.Mechanic = FString(TEXT("dialogue: Ava and the changed page \u2014 tell her the old history, or keep it"));
			Beat.OnStart = FString(TEXT("Ava, holding the textbook. 'What did it say before? You saw it. Tell me.'"));
			Beat.OnDone = FString(TEXT("The book is closed. The old history is yours now, or it is shared."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.4b"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("The Radio"));
			Beat.Objective = FString(TEXT("Charlie finds a radio that still plays the old world. Tell them what it says, or keep it to yourself?"));
			Beat.Trigger = FName(TEXT("TRG_J09B_Radio"));
			Beat.Mechanic = FString(TEXT("dialogue: the radio still plays the old world \u2014 tell them, or keep it"));
			Beat.OnStart = FString(TEXT("Charlie turns the dial. Static, then a voice, then the old anthem, wrong and familiar."));
			Beat.OnDone = FString(TEXT("The radio stays on, or goes quiet. Either way, they heard it."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J09.4c"));
			Beat.ChapterId = FName(TEXT("9"));
			Beat.Name = FString(TEXT("The Captain's Crossing"));
			Beat.Objective = FString(TEXT("The ferry captain's river is not on the Squad's map. Trust the river, or fear it?"));
			Beat.Trigger = FName(TEXT("TRG_J09C_Captain"));
			Beat.Mechanic = FString(TEXT("dialogue: the captain's river \u2014 trust the river, or call it a trap"));
			Beat.OnStart = FString(TEXT("Charlie, by the river. 'The captain says the river is not on their map. Is that a way out, or a trap with better views?'"));
			Beat.OnDone = FString(TEXT("The river keeps moving. You have decided what it is to you."));
			Beat.CheckpointLocation = FVector(1500.0, 1500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("9b"));
		Chapter.Name = FString(TEXT("Ruins of Riverside"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Josh (+Dylan, Charlie, Ava)"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("10"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.1"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("Cross Riverside"));
			Beat.Objective = FString(TEXT("Cross war-torn Riverside to find Charlie's sewer guide."));
			Beat.Trigger = FName(TEXT("TRG_J9B_Survivor1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 survivors / optional buildings"));
			Beat.OnStart = FString(TEXT("The district is wide open. Patrols can be avoided or fought."));
			Beat.OnDone = FString(TEXT("Three survivors. The guide is close."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J9B_Survivor1")));
			Beat.ChecklistLabels.Add(FString(TEXT("survivor 1: the market")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J9B_Survivor2")));
			Beat.ChecklistLabels.Add(FString(TEXT("survivor 2: the shelter")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J9B_Survivor3")));
			Beat.ChecklistLabels.Add(FString(TEXT("survivor 3: the school steps")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.1a"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("The Market Stall"));
			Beat.Objective = FString(TEXT("A Death Squad foot patrol works the market. Cross it without being seen."));
			Beat.Trigger = FName(TEXT("TRG_J9B_Market"));
			Beat.Mechanic = FString(TEXT("stealth: cross the market \u2014 stay out of the foot patrol's sight cone"));
			Beat.OnStart = FString(TEXT("A foot patrol, working the market. Stay out of the sight cone."));
			Beat.OnDone = FString(TEXT("Past them. The guide is close."));
			Beat.CheckpointLocation = FVector(-1000.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.2"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("The Guide"));
			Beat.Objective = FString(TEXT("Find Charlie's friend, the sewer guide."));
			Beat.Trigger = FName(TEXT("TRG_J9B_Guide"));
			Beat.Mechanic = FString(TEXT("objective: the guide knows the way under the campus"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("He knows the sewers. He has been down there since the war started."));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.2a"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("The Guide's Price"));
			Beat.Objective = FString(TEXT("The guide names his price before he names the way."));
			Beat.Trigger = FName(TEXT("TRG_J9BA_Price"));
			Beat.Mechanic = FString(TEXT("dialogue: the guide's price \u2014 promise him passage, or promise him medicine"));
			Beat.OnStart = FString(TEXT("The guide: 'Everybody wants the sewers. Nobody pays for them. What are you paying with?'"));
			Beat.OnDone = FString(TEXT("He takes the promise. The sewers are yours \u2014 and the promise is his."));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.3"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("Echoes of War"));
			Beat.Objective = FString(TEXT("Find 3 echoes in the ruins (Timeline Sight)."));
			Beat.Trigger = FName(TEXT("TRG_J9B_Echo1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 echoes, Sight on entry"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Three moments from the timeline that was, frozen in the rubble."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J9B_Echo1")));
			Beat.ChecklistLabels.Add(FString(TEXT("echo 1: a wedding that never happened")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J9B_Echo2")));
			Beat.ChecklistLabels.Add(FString(TEXT("echo 2: a shopkeeper opening a shop that burned")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J9B_Echo3")));
			Beat.ChecklistLabels.Add(FString(TEXT("echo 3: a child learning to ride a bike")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.3a"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("The Letter"));
			Beat.Objective = FString(TEXT("A survivor asks you to carry a letter across the district. Take it, or leave it."));
			Beat.Trigger = FName(TEXT("TRG_J9BA_Letter"));
			Beat.Mechanic = FString(TEXT("dialogue: the survivor's letter \u2014 carry it, or leave it"));
			Beat.OnStart = FString(TEXT("A survivor, holding a folded letter. 'My sister. Across the district. Will you carry it?'"));
			Beat.OnDone = FString(TEXT("The letter is in your pocket, or it is not. The district is still ahead."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J9B.3b"));
			Beat.ChapterId = FName(TEXT("9b"));
			Beat.Name = FString(TEXT("The Shelter List"));
			Beat.Objective = FString(TEXT("A survivor hands Dylan a list of names at the shelter. Carry it across the district, or leave it with them?"));
			Beat.Trigger = FName(TEXT("TRG_J9BB_Shelter"));
			Beat.Mechanic = FString(TEXT("dialogue: the shelter list \u2014 carry it across the district, or leave it"));
			Beat.OnStart = FString(TEXT("A folded list, shelter names in pencil. 'If you are going that way, carry it. If not, leave it.'"));
			Beat.OnDone = FString(TEXT("The list travels, or it stays. Either way, the names are real."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("10"));
		Chapter.Name = FString(TEXT("Code Red Convoy"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Death Squad driver (Unit 14)"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("11"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Sewers"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.1"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Take the Wheel"));
			Beat.Objective = FString(TEXT("The driver is hit. Take the wheel of the armored ambulance."));
			Beat.Trigger = FName(TEXT("TRG_J10_Wheel"));
			Beat.Mechanic = FString(TEXT("vehicle: convoy chase \u2014 drive, or walk the route until BP_Convoy exists"));
			Beat.OnStart = FString(TEXT("Rivers is in the back, seizing. The convoy is under fire from Germans."));
			Beat.OnDone = FString(TEXT("You are driving. The ambulance is armored. The road is not."));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.2"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Rammed"));
			Beat.Objective = FString(TEXT("A German car rams you. PIT it \u2014 slow motion."));
			Beat.Trigger = FName(TEXT("TRG_J10_Ram"));
			Beat.Mechanic = FString(TEXT("combat: staged ram, then a firefight wave (2 enemies)"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The car flips, slow motion. The convoy keeps moving."));
			Beat.CheckpointLocation = FVector(500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.3"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("The Gates"));
			Beat.Objective = FString(TEXT("Helicopter cover to the Rivers Industries gates. Defib beats."));
			Beat.Trigger = FName(TEXT("TRG_J10_Gates"));
			Beat.Mechanic = FString(TEXT("objective: reach the gates under helicopter cover"));
			Beat.OnStart = FString(TEXT("Helicopters overhead. The gates are open. Rivers is still breathing."));
			Beat.OnDone = FString(TEXT("He is alive. The defibrillator says so. For now."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.3a"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Rivers' Hand"));
			Beat.Objective = FString(TEXT("In the ambulance, Rivers grabs your wrist. What do you promise him?"));
			Beat.Trigger = FName(TEXT("TRG_J10A_Hand"));
			Beat.Mechanic = FString(TEXT("dialogue: Rivers grabs your wrist \u2014 promise him the car, or promise him"));
			Beat.OnStart = FString(TEXT("Rivers grabs your wrist. His grip is stronger than a dying man's should be."));
			Beat.OnDone = FString(TEXT("His hand falls away. The defib keeps beating."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.4"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("PIT Flip"));
			Beat.Objective = FString(TEXT("The escort car tries the same move. PIT it \u2014 slow motion."));
			Beat.Trigger = FName(TEXT("TRG_J10_PIT"));
			Beat.Mechanic = FString(TEXT("combat: the escort's gunner fires \u2014 clear him, then PIT, slow motion"));
			Beat.OnStart = FString(TEXT("The escort pulls alongside, gunner up. You have one move."));
			Beat.OnDone = FString(TEXT("The car flips, slow motion. The convoy keeps moving."));
			Beat.CheckpointLocation = FVector(750.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.5"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Defib"));
			Beat.Objective = FString(TEXT("Rivers' eyes open. The ceiling of the ambulance is blurred."));
			Beat.Trigger = FName(TEXT("TRG_J10_Defib"));
			Beat.Mechanic = FString(TEXT("hold: Rivers' blurry first-person view \u2014 defib beats, vision 0.2 to 1.0 (5 s)"));
			Beat.OnStart = FString(TEXT("Rivers' eyes open. The ceiling of the ambulance is blurred. The defib charges."));
			Beat.OnDone = FString(TEXT("Clear. His vision steadies. He is still here."));
			Beat.CheckpointLocation = FVector(1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.6"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Second Ram"));
			Beat.Objective = FString(TEXT("A second German car tries the same move. Clear the wave."));
			Beat.Trigger = FName(TEXT("TRG_J10_Ram2"));
			Beat.Mechanic = FString(TEXT("combat: a second German car tries the same move \u2014 clear the wave (2 enemies)"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The second car backs off. The road is open again."));
			Beat.CheckpointLocation = FVector(1250.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.7"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Helicopter Cover"));
			Beat.Objective = FString(TEXT("The helicopter walks fire ahead of you to the gates."));
			Beat.Trigger = FName(TEXT("TRG_J10_Heli"));
			Beat.Mechanic = FString(TEXT("objective: the helicopter walks fire ahead of you to the gates"));
			Beat.OnStart = FString(TEXT("The helicopter drops low and walks fire up the road ahead."));
			Beat.OnDone = FString(TEXT("The road to the gates is open."));
			Beat.CheckpointLocation = FVector(1750.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.7a"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Through the Gates"));
			Beat.Objective = FString(TEXT("The helicopter lifts off. The convoy rolls through the gates."));
			Beat.Trigger = FName(TEXT("TRG_J10A_Gates"));
			Beat.Mechanic = FString(TEXT("objective: drive through the gates, under the smoke"));
			Beat.OnStart = FString(TEXT("The helicopter lifts off. The smoke clears. The gates are open."));
			Beat.OnDone = FString(TEXT("You are through. Rivers is alive, for now. The gates close behind the convoy."));
			Beat.CheckpointLocation = FVector(1750.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.8"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("Revived"));
			Beat.Objective = FString(TEXT("Rivers wakes. What do you tell him?"));
			Beat.Trigger = FName(TEXT("TRG_J10_Revived"));
			Beat.Mechanic = FString(TEXT("dialogue: Rivers wakes \u2014 what do you tell him"));
			Beat.OnStart = FString(TEXT("His eyes open. He looks at you. 'Did we make it?'"));
			Beat.OnDone = FString(TEXT("He is alive. For now, that is the whole plan."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.8a"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("The Driver"));
			Beat.Objective = FString(TEXT("The hit driver is in the back, and the medic is working on him. Help, or stay with Rivers."));
			Beat.Trigger = FName(TEXT("TRG_J10A_Driver"));
			Beat.Mechanic = FString(TEXT("dialogue: the hit driver \u2014 help the medic, or stay with Rivers"));
			Beat.OnStart = FString(TEXT("The driver, in the back, bleeding. The medic is working on him, fast."));
			Beat.OnDone = FString(TEXT("The driver is still breathing. Rivers is awake. The convoy rolls on."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J10.8b"));
			Beat.ChapterId = FName(TEXT("10"));
			Beat.Name = FString(TEXT("The Driver's Name"));
			Beat.Objective = FString(TEXT("The driver is still breathing, barely. The medic works on him. Ask his name, or let him stay a stranger?"));
			Beat.Trigger = FName(TEXT("TRG_J10B_Name"));
			Beat.Mechanic = FString(TEXT("dialogue: the driver, barely breathing \u2014 ask his name, or let him stay a stranger"));
			Beat.OnStart = FString(TEXT("The medic's hands are steady. 'He has a name, kid. Everyone in this truck has a name.'"));
			Beat.OnDone = FString(TEXT("The driver lives, or he does not. The name stays either way."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("11"));
		Chapter.Name = FString(TEXT("The Plan"));
		Chapter.Map = FName(TEXT("L_Josh_Sewers"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Josh & friends"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("11b"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.1"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Map"));
			Beat.Objective = FString(TEXT("Plan the heist on the school map. Order the sewer steps."));
			Beat.Trigger = FName(TEXT("TRG_J11_Map"));
			Beat.Mechanic = FString(TEXT("puzzle: place the 3 sewer steps in order (D.place)"));
			Beat.OnStart = FString(TEXT("75+ guards, tanks, anti-air. One way in: the sewers."));
			Beat.OnDone = FString(TEXT("The plan is on the map. It looks possible. It is not."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.1a"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Second Map"));
			Beat.Objective = FString(TEXT("The plan needs a way out, not just a way in. Link each sewer landmark to its exit."));
			Beat.Trigger = FName(TEXT("TRG_J11A_Exits"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 sewer landmarks to their exits (D.link)"));
			Beat.OnStart = FString(TEXT("Three landmarks. Three exits. The plan has no way out yet."));
			Beat.OnDone = FString(TEXT("Three landmarks, three exits. The plan has a way out now, not just a way in."));
			Beat.CheckpointLocation = FVector(-1250.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.2"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Rehearsal"));
			Beat.Objective = FString(TEXT("Run the sewer plan as a what-if. It ends when Dylan says it."));
			Beat.Trigger = FName(TEXT("TRG_J11_Rehearse1"));
			Beat.Mechanic = FString(TEXT("checklist: the simulated sewer run, 3 waypoints"));
			Beat.OnStart = FString(TEXT("A playable rehearsal \u2014 the plan, as you imagine it."));
			Beat.OnDone = FString(TEXT("\"We forgot the guns.\" The rehearsal ends. The plan needs a distraction."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11_Rehearse1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the manhole, in the plan")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11_Rehearse2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the junction, in the plan")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11_Rehearse3")));
			Beat.ChecklistLabels.Add(FString(TEXT("the campus door, in the plan")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.2a"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Rehearsal, Again"));
			Beat.Objective = FString(TEXT("Run it again, with the distraction in. Dylan and Charlie remember what you said on the roof."));
			Beat.Trigger = FName(TEXT("TRG_J11A_Rehearse1"));
			Beat.Mechanic = FString(TEXT("checklist: the rehearsal, again \u2014 the distraction, the route, the trust"));
			Beat.OnStart = FString(TEXT("Again. This time with the distraction. Dylan and Charlie remember what you said on the roof."));
			Beat.OnDone = FString(TEXT("It works, this time. Mostly. The plan has a distraction, a route, and three people who trust each other \u2014 mostly."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("sided_dylan_ch9")));
			Beat.ReadsFlags.Add(FName(TEXT("backed_charlie_ch9")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11A_Rehearse1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the manhole, with the distraction in")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11A_Rehearse2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the junction, with the distraction in")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11A_Rehearse3")));
			Beat.ChecklistLabels.Add(FString(TEXT("the campus door, with the distraction in")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.2b"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("Ava's Map"));
			Beat.Objective = FString(TEXT("Ava takes the pencil. The plan is hers to mark now."));
			Beat.Trigger = FName(TEXT("TRG_J11A_Map"));
			Beat.Mechanic = FString(TEXT("dialogue: Ava marks the map \u2014 let her, or mark it yourself"));
			Beat.OnStart = FString(TEXT("Ava takes the pencil from you. 'Move. I know this building better than you do.'"));
			Beat.OnDone = FString(TEXT("The map is marked. Whose hand held the pencil, the plan remembers."));
			Beat.CheckpointLocation = FVector(-1250.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.2c"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Plan's Weak Spot"));
			Beat.Objective = FString(TEXT("Ava studies the sewer map. There is a weak spot in the plan, and she knows it. Name it, or trust the plan?"));
			Beat.Trigger = FName(TEXT("TRG_J11B_Weak"));
			Beat.Mechanic = FString(TEXT("dialogue: the weak spot in the sewer plan \u2014 name it, or trust the plan"));
			Beat.OnStart = FString(TEXT("Ava taps the map, one junction. 'This is where it breaks. Say it, or do not.'"));
			Beat.OnDone = FString(TEXT("The plan holds, or it bends. Either way, the map remembers what you said."));
			Beat.CheckpointLocation = FVector(-1250.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.3"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Distraction"));
			Beat.Objective = FString(TEXT("Choose the distraction. A protest needs the F.A.R."));
			Beat.Trigger = FName(TEXT("TRG_J11_Choose"));
			Beat.Mechanic = FString(TEXT("dialogue: protest now, or go to the F.A.R. first"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Choice made. The F.A.R. is the way in."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.3a"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("The Protesters' Names"));
			Beat.Objective = FString(TEXT("The march needs a list of names. Who carries it into the crowd?"));
			Beat.Trigger = FName(TEXT("TRG_J11A_Names"));
			Beat.Mechanic = FString(TEXT("dialogue: who carries the list \u2014 Ava, or Charlie"));
			Beat.OnStart = FString(TEXT("A list of names. Every name on it is a person the Squad could take."));
			Beat.OnDone = FString(TEXT("The list is in someone's pocket now. The march has its names, and its keeper."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11.3b"));
			Beat.ChapterId = FName(TEXT("11"));
			Beat.Name = FString(TEXT("Charlie's Route"));
			Beat.Objective = FString(TEXT("Charlie has a second way in: over the roofs, not through the sewers."));
			Beat.Trigger = FName(TEXT("TRG_J11A_Route"));
			Beat.Mechanic = FString(TEXT("dialogue: Charlie's roof route, or the sewer plan"));
			Beat.OnStart = FString(TEXT("Charlie: 'The sewers flood. The roofs do not. Just saying.'"));
			Beat.OnDone = FString(TEXT("The route is chosen. The plan has a way in, and a second way it did not take."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("11b"));
		Chapter.Name = FString(TEXT("The Severed Line"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Josh (+Dylan)"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("12"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.1"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("The Elevated"));
			Beat.Objective = FString(TEXT("Ride the Elevated to the F.A.R. contact."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Train"));
			Beat.Mechanic = FString(TEXT("objective: board the train, ride with Dylan"));
			Beat.OnStart = FString(TEXT("The L train, full of people who do not know it is about to be erased."));
			Beat.OnDone = FString(TEXT("The track ahead starts to tear."));
			Beat.CheckpointLocation = FVector(0.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.2"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("The Track Dissolves"));
			Beat.Objective = FString(TEXT("The Death Squad erases the line under you. S2 -> S2a, live."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Ripple"));
			Beat.Mechanic = FString(TEXT("shift: the paper-tear wave runs ahead of the train, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The line is gone behind you. The city has one less way through."));
			Beat.CheckpointLocation = FVector(0.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.3"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("Jump Cars"));
			Beat.Objective = FString(TEXT("Jump cars. Climb along the outside of the train."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Jump1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 cars, outside, while the line collapses"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Three cars. Your hands are on the outside of a moving train."));
			Beat.CheckpointLocation = FVector(500.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Jump1")));
			Beat.ChecklistLabels.Add(FString(TEXT("car 1: the outside rail")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Jump2")));
			Beat.ChecklistLabels.Add(FString(TEXT("car 2: the roof edge")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Jump3")));
			Beat.ChecklistLabels.Add(FString(TEXT("car 3: the coupling")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.4"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("Leap to the Station"));
			Beat.Objective = FString(TEXT("Leap to the collapsing station as the L line is erased behind you."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Leap"));
			Beat.Mechanic = FString(TEXT("objective: the jump \u2014 miss it and you fall with the line"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("You land on a station that is falling apart. You are alive. The line is not."));
			Beat.CheckpointLocation = FVector(1000.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.5"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("Climb Outside"));
			Beat.Objective = FString(TEXT("Climb along the outside of the car while the line collapses."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Climb1"));
			Beat.Mechanic = FString(TEXT("traversal: climb the outside of the car \u2014 route train_outside"));
			Beat.OnStart = FString(TEXT("The train is moving. Your hands are on the outside of it."));
			Beat.OnDone = FString(TEXT("Three cars climbed. The station is ahead."));
			Beat.CheckpointLocation = FVector(500.0, -1900.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Climb1")));
			Beat.ChecklistLabels.Add(FString(TEXT("climb 1: the outside rail")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Climb2")));
			Beat.ChecklistLabels.Add(FString(TEXT("climb 2: the roof edge")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Climb3")));
			Beat.ChecklistLabels.Add(FString(TEXT("climb 3: the coupling")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.6"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("Girder Walk"));
			Beat.Objective = FString(TEXT("The L-train girder. Balance, no handrail, under fire."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Girder1"));
			Beat.Mechanic = FString(TEXT("traversal: the L-train girder \u2014 balance, no handrail, under fire \u2014 route girder_severed_line"));
			Beat.OnStart = FString(TEXT("The girder is all that is left of the line. The squad is shooting at it."));
			Beat.OnDone = FString(TEXT("You are across. The girder holds. For now."));
			Beat.CheckpointLocation = FVector(1500.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Girder1")));
			Beat.ChecklistLabels.Add(FString(TEXT("girder 1: the start of the beam")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Girder2")));
			Beat.ChecklistLabels.Add(FString(TEXT("girder 2: the cable grab")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J11B_Girder3")));
			Beat.ChecklistLabels.Add(FString(TEXT("girder 3: the gap jump")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.7"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("Station Collapse"));
			Beat.Objective = FString(TEXT("The station erases behind you. Scripted destruction, chase camera."));
			Beat.Trigger = FName(TEXT("TRG_J11B_Collapse"));
			Beat.Mechanic = FString(TEXT("setpiece: the station erases behind you \u2014 scripted destruction, chase camera (4 s)"));
			Beat.OnStart = FString(TEXT("You land. Behind you, the station starts to tear."));
			Beat.OnDone = FString(TEXT("The station is gone. You are on solid ground that was not there a minute ago. S2a."));
			Beat.CheckpointLocation = FVector(2000.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J11B.7a"));
			Beat.ChapterId = FName(TEXT("11b"));
			Beat.Name = FString(TEXT("The Line Behind You"));
			Beat.Objective = FString(TEXT("Cross the line. The station is gone behind you."));
			Beat.Trigger = FName(TEXT("TRG_J11BA_Ground"));
			Beat.Mechanic = FString(TEXT("objective: cross the line, after the station erases"));
			Beat.OnStart = FString(TEXT("The station is gone behind you. The line is ahead, on the ground."));
			Beat.OnDone = FString(TEXT("You cross the line. The station is behind you. S2a is ahead."));
			Beat.CheckpointLocation = FVector(2000.0, -2000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("12"));
		Chapter.Name = FString(TEXT("Recruited"));
		Chapter.Map = FName(TEXT("L_Josh_FAR"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("13"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.1"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("The Snowy Bridge"));
			Beat.Objective = FString(TEXT("Under the snowy bridge, with comms. The van is coming."));
			Beat.Trigger = FName(TEXT("TRG_J12_Bridge"));
			Beat.Mechanic = FString(TEXT("stealth: stay out of the patrol's sight cone"));
			Beat.OnStart = FString(TEXT("Snow. A bridge. Comms crackle. Dylan whispers to Ava."));
			Beat.OnDone = FString(TEXT("The van stops. The doors open."));
			Beat.CheckpointLocation = FVector(-1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.1a"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("Dylan's Whisper"));
			Beat.Objective = FString(TEXT("Under the bridge, Dylan whispers about his parents. Ask him to tell you, or tell him to save it."));
			Beat.Trigger = FName(TEXT("TRG_J12A_Whisper"));
			Beat.Mechanic = FString(TEXT("dialogue: Dylan whispers about his parents \u2014 ask now, or save it for after"));
			Beat.OnStart = FString(TEXT("Under the bridge. Dylan whispers. About his parents. About the war."));
			Beat.OnDone = FString(TEXT("The van stops. The doors open. Whatever he was going to say, it waits."));
			Beat.CheckpointLocation = FVector(-1250.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.2"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("Bagged"));
			Beat.Objective = FString(TEXT("Bagged and zip-tied. Josh loses his comms."));
			Beat.Trigger = FName(TEXT("TRG_J12_Bagged"));
			Beat.Mechanic = FString(TEXT("hold (3 s): the abduction \u2014 scripted, you cannot fight it"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("A bag over your head. Zip ties. You lose your comms."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.3"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("The DNA Test"));
			Beat.Objective = FString(TEXT("The F.A.R. warehouse. The DNA test \u2014 and the truth about Dylan's parents."));
			Beat.Trigger = FName(TEXT("TRG_J12_DNA"));
			Beat.Mechanic = FString(TEXT("dialogue: the F.A.R. leader, the test, the reveal"));
			Beat.OnStart = FString(TEXT("The warehouse. The test. They know who you are before you do."));
			Beat.OnDone = FString(TEXT("Dylan's parents. Now you know what the war cost him."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.3a"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("The Warehouse, After"));
			Beat.Objective = FString(TEXT("The test is done. The leader is watching you. What do you tell her?"));
			Beat.Trigger = FName(TEXT("TRG_J12A_After"));
			Beat.Mechanic = FString(TEXT("dialogue: after the test \u2014 tell the leader about the rig, or keep it quiet"));
			Beat.OnStart = FString(TEXT("The warehouse, after. The test is done. The leader is watching you."));
			Beat.OnDone = FString(TEXT("Whatever you told her, she files it away. The plan is on, and she knows more than she did."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.3b"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("The Leader's Question"));
			Beat.Objective = FString(TEXT("The leader tests your story. Swear on the plan, or swear on Ava's name."));
			Beat.Trigger = FName(TEXT("TRG_J12A_Test"));
			Beat.Mechanic = FString(TEXT("dialogue: the leader's test \u2014 swear on the plan, or on Ava's name"));
			Beat.OnStart = FString(TEXT("The leader: 'You ask me to trust you. Swear on something, kid. Something real.'"));
			Beat.OnDone = FString(TEXT("You swore. On the plan, or on a person. The leader lets it stand."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.3c"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("The Warehouse Light"));
			Beat.Objective = FString(TEXT("The warehouse lamp is on, and the snow makes it visible for a mile. Leave it on, or kill it?"));
			Beat.Trigger = FName(TEXT("TRG_J12B_Light"));
			Beat.Mechanic = FString(TEXT("dialogue: the warehouse light, visible for a mile \u2014 leave it on, or kill it"));
			Beat.OnStart = FString(TEXT("The leader looks at the lamp. 'Light is a signal, Josh. Ours, or theirs.'"));
			Beat.OnDone = FString(TEXT("The lamp burns, or it goes dark. The snow keeps the secret either way."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J12.3d"));
			Beat.ChapterId = FName(TEXT("12"));
			Beat.Name = FString(TEXT("The Harbour Clock"));
			Beat.Objective = FString(TEXT("The clockmaker sent his key. The harbour clock is the ferry's clock \u2014 wind it, or let it stop."));
			Beat.Trigger = FName(TEXT("TRG_J12C_Clock"));
			Beat.Mechanic = FString(TEXT("dialogue: the harbour clock \u2014 wind it, or let it stop"));
			Beat.OnStart = FString(TEXT("The leader holds up a brass key. 'From the harbour clockmaker. His clock is the ferry's clock. Wind it, and the river runs on time.'"));
			Beat.OnDone = FString(TEXT("The key is wound, or it is pocketed. The ferry leaves either way."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("13"));
		Chapter.Name = FString(TEXT("Breach"));
		Chapter.Map = FName(TEXT("L_Josh_FAR"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("13b"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.1"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("Doors Blow"));
			Beat.Objective = FString(TEXT("The Death Squad blows the doors. Survive and escape."));
			Beat.Trigger = FName(TEXT("TRG_J13_Breach"));
			Beat.Mechanic = FString(TEXT("combat: cover + a firefight wave (3 enemies), smoke"));
			Beat.OnStart = FString(TEXT("The doors blow in. Smoke. Gunfire. The warehouse is a shooting gallery."));
			Beat.OnDone = FString(TEXT("You are through the smoke. The hatch is ahead."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.1a"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("The Last Stand"));
			Beat.Objective = FString(TEXT("A F.A.R. soldier holds the door so you can run. Cover him."));
			Beat.Trigger = FName(TEXT("TRG_J13A_Stand"));
			Beat.Mechanic = FString(TEXT("combat: the soldier's last stand \u2014 covering fire, one wave (combat.py Firefight)"));
			Beat.OnStart = FString(TEXT("A soldier, behind a crate, holding the door. 'Go. I will hold them.'"));
			Beat.OnDone = FString(TEXT("He holds them. You go. The hatch is ahead \u2014 and you do not look back."));
			Beat.CheckpointLocation = FVector(250.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.1b"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("The Soldier's Name"));
			Beat.Objective = FString(TEXT("A wounded soldier, behind the crate. Dylan asks his name."));
			Beat.Trigger = FName(TEXT("TRG_J13A_Name"));
			Beat.Mechanic = FString(TEXT("dialogue: ask the wounded soldier his name, or tell him to save his breath"));
			Beat.OnStart = FString(TEXT("A soldier, behind a crate, bleeding. Dylan kneels beside him. 'What is your name?'"));
			Beat.OnDone = FString(TEXT("He tells you, or he does not. Either way, somebody in this warehouse knows he was here."));
			Beat.CheckpointLocation = FVector(250.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.2"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("Smoke Escape"));
			Beat.Objective = FString(TEXT("Follow the leader through the smoke to the hatch."));
			Beat.Trigger = FName(TEXT("TRG_J13_Smoke1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 waypoints through the smoke, patrols moving"));
			Beat.OnStart = FString(TEXT("A soldier makes a last stand behind you. Keep moving."));
			Beat.OnDone = FString(TEXT("The hatch. The leader is waiting."));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13_Smoke1")));
			Beat.ChecklistLabels.Add(FString(TEXT("through the smoke, waypoint 1")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13_Smoke2")));
			Beat.ChecklistLabels.Add(FString(TEXT("through the smoke, waypoint 2")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13_Smoke3")));
			Beat.ChecklistLabels.Add(FString(TEXT("the hatch")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.2a"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("Smoke Talk"));
			Beat.Objective = FString(TEXT("In the smoke, Dylan walks beside you. What do you tell him?"));
			Beat.Trigger = FName(TEXT("TRG_J13A_Smoke"));
			Beat.Mechanic = FString(TEXT("dialogue: in the smoke with Dylan \u2014 confide, or keep it for after"));
			Beat.OnStart = FString(TEXT("Smoke, and Dylan beside you. He remembers what you said on the roof."));
			Beat.OnDone = FString(TEXT("The hatch is ahead. Whatever you said in the smoke, he carries it."));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("sided_dylan_ch9")));
			Beat.ReadsFlags.Add(FName(TEXT("backed_charlie_ch9")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.3"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("The Knife"));
			Beat.Objective = FString(TEXT("The F.A.R. leader holds a knife to your throat. Talk."));
			Beat.Trigger = FName(TEXT("TRG_J13_Knife"));
			Beat.Mechanic = FString(TEXT("dialogue: TIMED 10 s \u2014 a wrong answer means failure (retry, not death)"));
			Beat.OnStart = FString(TEXT("A knife at your throat. One wrong answer and the plan dies here."));
			Beat.OnDone = FString(TEXT("He agrees. The plan is on."));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.3a"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("The Knife Lowers"));
			Beat.Objective = FString(TEXT("The leader asks why he should trust a kid who remembers a world that never was."));
			Beat.Trigger = FName(TEXT("TRG_J13A_Trust"));
			Beat.Mechanic = FString(TEXT("dialogue: the leader \u2014 proof, or the crew's trust"));
			Beat.OnStart = FString(TEXT("The knife is away. The leader watches you. 'Why should I trust a kid who remembers a world that never was?'"));
			Beat.OnDone = FString(TEXT("The knife is away. The plan is on \u2014 and the leader is watching you like a question he has not answered yet."));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.3b"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("The Leader's Name"));
			Beat.Objective = FString(TEXT("The leader gives his name. He asks for yours."));
			Beat.Trigger = FName(TEXT("TRG_J13A_Leader"));
			Beat.Mechanic = FString(TEXT("dialogue: the leader's name \u2014 give yours first, or take his"));
			Beat.OnStart = FString(TEXT("The leader: 'You know my name now. Fair is fair. What is yours?'"));
			Beat.OnDone = FString(TEXT("Names, exchanged. The plan has two people in it now, not a kid and a knife."));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13.3c"));
			Beat.ChapterId = FName(TEXT("13"));
			Beat.Name = FString(TEXT("The Guard's Coffee"));
			Beat.Objective = FString(TEXT("Charlie has a stolen thermos of the guards' coffee. Share it on the wall, or keep watch instead?"));
			Beat.Trigger = FName(TEXT("TRG_J13B_Coffee"));
			Beat.Mechanic = FString(TEXT("dialogue: the guards' coffee \u2014 share it on the wall, or keep watch"));
			Beat.OnStart = FString(TEXT("Charlie holds up the thermos. 'Stolen from the guard room. Hot. Share it, or keep watch?'"));
			Beat.OnDone = FString(TEXT("The coffee warms two people, or one person watches. Either way, the night is cold."));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("13b"));
		Chapter.Name = FString(TEXT("The Tether"));
		Chapter.Map = FName(TEXT("L_Josh_FAR"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("13c"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.1"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("Steal the Rig"));
			Beat.Objective = FString(TEXT("Steal the field portal rig back from the scavenger yard."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Yard1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 waypoints, stealth \u2014 the yard is watched"));
			Beat.OnStart = FString(TEXT("The overturned Death Squad car from the ch. 10 convoy. Inside it: a field portal rig."));
			Beat.OnDone = FString(TEXT("The rig is in your hands. It hums."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13B_Yard1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the yard gate")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13B_Yard2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the overturned car")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13B_Yard3")));
			Beat.ChecklistLabels.Add(FString(TEXT("the rig, in the car")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.1a"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("Ava's Hands"));
			Beat.Objective = FString(TEXT("Ava's hands shake on the rig. Steady them."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Hands"));
			Beat.Mechanic = FString(TEXT("hold (3 s): Ava's hands shake on the rig \u2014 steady them"));
			Beat.OnStart = FString(TEXT("Ava's hands shake on the rig. The wires are small, and her hands will not stop shaking."));
			Beat.OnDone = FString(TEXT("You steady her hands. The rig hums. She does not say thank you. She does not have to."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.1b"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("Charlie's Wires"));
			Beat.Objective = FString(TEXT("The rig hums, but the wires cross. Charlie and Ava disagree about whose way holds."));
			Beat.Trigger = FName(TEXT("TRG_J13BA_Wires"));
			Beat.Mechanic = FString(TEXT("dialogue: the crossed wires \u2014 trust Charlie's wiring, or trust Ava's rewire"));
			Beat.OnStart = FString(TEXT("Charlie: 'My wires hold. They always hold.' Ava, already reaching for them: 'They cross. Let me fix it.'"));
			Beat.OnDone = FString(TEXT("The wires are settled. The rig hums, steady now. Whose hands fixed it, the crew remembers."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.2"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("Get It Working"));
			Beat.Objective = FString(TEXT("Ava and Charlie get the rig working. Player time travel unlocks."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Rig"));
			Beat.Mechanic = FString(TEXT("hold (5 s): calibrate the rig \u2014 time travel unlocks on completion"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("TIME TRAVEL UNLOCKED. Anchors A1-A4, A6-A7 are open. A5 (1989 Miami) stays locked until ch. 17."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.2a"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("The First Jump"));
			Beat.Objective = FString(TEXT("Before the first anchor jump: Ava and Charlie ask if you are sure. Promise to come back, or do not wait up."));
			Beat.Trigger = FName(TEXT("TRG_J13BA_Jump"));
			Beat.Mechanic = FString(TEXT("dialogue: before the first jump \u2014 promise to come back, or say do not wait up"));
			Beat.OnStart = FString(TEXT("Ava and Charlie, by the rig. 'Are you sure? Once you jump, there is no calling back.'"));
			Beat.OnDone = FString(TEXT("The rig hums. The past is open. You go, or you go with a promise."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.2b"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("The Voice in the Wire"));
			Beat.Objective = FString(TEXT("Ava asks what saving Bell's telephone was for \u2014 her mother's voice, or the war's."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Bell"));
			Beat.Mechanic = FString(TEXT("dialogue: Bell's telephone \u2014 save it for her mother's voice, or for the war"));
			Beat.OnStart = FString(TEXT("Ava, by the rig. 'We saved the telephone. My mom used to call me on one, in the world I remember. Did we save it for her, or for the war?'"));
			Beat.OnDone = FString(TEXT("The wire hums. Whatever you saved it for, it is saved."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.2c"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("The Light That Stayed"));
			Beat.Objective = FString(TEXT("Dylan asks if Edison's bulb matters when the Squad keeps the lights out anyway."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Edison"));
			Beat.Mechanic = FString(TEXT("dialogue: Edison's bulb \u2014 the light is the point, or it only shows the dark"));
			Beat.OnStart = FString(TEXT("Dylan, watching the rig's lamp. 'We saved the light bulb. The Squad still keeps the lights out. What did we actually save?'"));
			Beat.OnDone = FString(TEXT("The lamp stays on. The dark is still out there, but so is the light."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.2d"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("The First Flight"));
			Beat.Objective = FString(TEXT("Charlie asks whether saving the Wright brothers' Flyer means the Squad gets planes sooner."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Wright"));
			Beat.Mechanic = FString(TEXT("dialogue: the Wright Flyer \u2014 the sky belongs to everyone, or the Squad will fly too"));
			Beat.OnStart = FString(TEXT("Charlie, sketching wings in the dust. 'We saved the first flight. The Squad will fly too, will they not? The sky is not ours alone.'"));
			Beat.OnDone = FString(TEXT("The sketch stays in the dust. The sky belongs to whoever gets up there first."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13B.2e"));
			Beat.ChapterId = FName(TEXT("13b"));
			Beat.Name = FString(TEXT("The Ledger of the Dead"));
			Beat.Objective = FString(TEXT("Charlie brings word from Downtown: the undertaker keeps a ledger, and the Squad wants it."));
			Beat.Trigger = FName(TEXT("TRG_J13B_Ledger"));
			Beat.Mechanic = FString(TEXT("dialogue: the undertaker's ledger \u2014 promise the dead will be counted, or let the Squad keep it"));
			Beat.OnStart = FString(TEXT("Charlie, quiet. 'Word from Downtown. The undertaker keeps a ledger \u2014 every name, every death. The Squad wants it, so the dead can be uncounted.'"));
			Beat.OnDone = FString(TEXT("The ledger is counted, or it is not. The dead do not get a vote."));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("13c"));
		Chapter.Name = FString(TEXT("No Place Like Home"));
		Chapter.Map = FName(TEXT("L_Josh_Riverside"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("14"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Sewers"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.1"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("Home"));
			Beat.Objective = FString(TEXT("Go home with the new portal rig."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Home"));
			Beat.Mechanic = FString(TEXT("objective: your street, your house, your mom"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Home. It looks the same. It is not going to stay that way."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.1a"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Porch Light"));
			Beat.Objective = FString(TEXT("The porch light is still on. Your house, for three more seconds."));
			Beat.Trigger = FName(TEXT("TRG_J13CA_Porch"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 the porch light, still on, before the rewrite"));
			Beat.OnStart = FString(TEXT("The porch light, still on. Your house, still yours, for three more seconds."));
			Beat.OnDone = FString(TEXT("Then the wave comes. The light stays on, but the house belongs to someone else now."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.2"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Rewrite"));
			Beat.Objective = FString(TEXT("Watch your street, your house and your mother rewrite themselves. S3 -> S3a."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Ripple"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache \u2014 your mom becomes a stranger"));
			Beat.OnStart = FString(TEXT("The wave comes down your street. Your house belongs to someone else now."));
			Beat.OnDone = FString(TEXT("S3a No Home. Your room belongs to someone else. The collectibles from your life are Erased."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.2a"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Street, After"));
			Beat.Objective = FString(TEXT("Walk the street after the rewrite. Your mom is a stranger now. Keep walking."));
			Beat.Trigger = FName(TEXT("TRG_J13CB_Street"));
			Beat.Mechanic = FString(TEXT("objective: walk the street after the rewrite \u2014 your mom is a stranger, keep walking"));
			Beat.OnStart = FString(TEXT("The street is the same street. The porch light is the same light. Your mom does not know you."));
			Beat.OnDone = FString(TEXT("You keep walking. The rewrite holds, and so do you."));
			Beat.CheckpointLocation = FVector(-2500.0, -1500.0, 120.0);
			Beat.CheckpointYaw = 90.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.3"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("Rooftop Escape"));
			Beat.Objective = FString(TEXT("A Death Squad team homing in on the anomaly ambushes you. Escape over the rooftops."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Roof1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 rooftops, patrols below, while the block changes"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Over the roofs, across the changing block. They are still behind you."));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13C_Roof1")));
			Beat.ChecklistLabels.Add(FString(TEXT("roof 1: your house")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13C_Roof2")));
			Beat.ChecklistLabels.Add(FString(TEXT("roof 2: the neighbour's")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J13C_Roof3")));
			Beat.ChecklistLabels.Add(FString(TEXT("roof 3: the alley end")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.3a"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Solo Crossing"));
			Beat.Objective = FString(TEXT("Ava asks if you would have let Earhart fly alone across the Atlantic."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Earhart"));
			Beat.Mechanic = FString(TEXT("dialogue: Earhart's crossing \u2014 fly with her, or let her fly alone"));
			Beat.OnStart = FString(TEXT("Ava, on the roof, after the escape. 'Earhart flew alone across the Atlantic. We saved her. Would you have flown with her, or let her go alone?'"));
			Beat.OnDone = FString(TEXT("The Atlantic is behind her now. Alone or not, she crossed it."));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.3b"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Small Step"));
			Beat.Objective = FString(TEXT("Dylan asks what Armstrong's moon landing was, if one small step was all it took."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Armstrong"));
			Beat.Mechanic = FString(TEXT("dialogue: Armstrong's step \u2014 the step was the point, or the landing never needed you"));
			Beat.OnStart = FString(TEXT("Dylan, looking up from the rooftops. 'We saved the moon landing. One small step. Was that step the whole point, or did it never need us at all?'"));
			Beat.OnDone = FString(TEXT("The moon is still up there. Whatever the step meant, it was taken."));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.3c"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Scrip"));
			Beat.Objective = FString(TEXT("FAR pays in scrip now. Take it, or refuse it."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Scrip"));
			Beat.Mechanic = FString(TEXT("dialogue: the scrip \u2014 take FAR's pay, or refuse it"));
			Beat.OnStart = FString(TEXT("The leader holds out a fold of scrip. 'FAR pays in scrip now. It buys bandages, food, a cot that is not the floor. Take it, or refuse it \u2014 no one here will judge you.'"));
			Beat.OnDone = FString(TEXT("The scrip is taken, or refused. The safe house eats either way."));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.3d"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Type"));
			Beat.Objective = FString(TEXT("The print-shop apprentice sets Squad posters by day and FAR's by night. Which type would you set?"));
			Beat.Trigger = FName(TEXT("TRG_J13C_Type"));
			Beat.Mechanic = FString(TEXT("dialogue: the apprentice's type \u2014 set FAR's, or set the Squad's and stay hidden"));
			Beat.OnStart = FString(TEXT("Dylan, with a smudged proof sheet. 'The apprentice sets the Squad's posters by day and ours by night. If it were your hands on the type \u2014 which would you set?'"));
			Beat.OnDone = FString(TEXT("The type is set. Someone, somewhere, will read what you chose."));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J13C.3e"));
			Beat.ChapterId = FName(TEXT("13c"));
			Beat.Name = FString(TEXT("The Cold That Holds"));
			Beat.Objective = FString(TEXT("Charlie tells you about the icehouse keeper \u2014 ice is the only cold the Squad cannot ration."));
			Beat.Trigger = FName(TEXT("TRG_J13C_Ice"));
			Beat.Mechanic = FString(TEXT("dialogue: the icehouse keeper \u2014 leave the ice with him, or take it for the safe house"));
			Beat.OnStart = FString(TEXT("Charlie, rubbing his hands. 'There is a man in Riverside who keeps the cold. Ice \u2014 the only cold the Squad cannot ration. He keeps it, and they want it.'"));
			Beat.OnDone = FString(TEXT("The ice stays with the keeper, or it goes to the safe house. The cold does not care who holds it."));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("14"));
		Chapter.Name = FString(TEXT("March on Rivers"));
		Chapter.Map = FName(TEXT("L_Josh_Sewers"));
		Chapter.EntryState = ETimelineState::S3a;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("15"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Campus"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.1"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("The March"));
			Beat.Objective = FString(TEXT("The protest builds. 2,000 to 5,000 people, unarmed."));
			Beat.Trigger = FName(TEXT("TRG_J14_March"));
			Beat.Mechanic = FString(TEXT("hold (10 s): hold the line with the crowd"));
			Beat.OnStart = FString(TEXT("Huge crowds. News choppers. Rivers' lab, watching on CT scans."));
			Beat.OnDone = FString(TEXT("The crowd is ready. Now go under."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.1a"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("The Crowd's Voice"));
			Beat.Objective = FString(TEXT("A marcher grabs your sleeve. She wants to know what comes next."));
			Beat.Trigger = FName(TEXT("TRG_J14A_Crowd"));
			Beat.Mechanic = FString(TEXT("dialogue: the marcher \u2014 tell her to hold the line, or tell her the plan"));
			Beat.OnStart = FString(TEXT("A marcher, grabbing your sleeve. 'What comes next? Tell me what comes next.'"));
			Beat.OnDone = FString(TEXT("She turns back to the crowd. Whatever you told her, she carries it."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.2"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("Down the Manhole"));
			Beat.Objective = FString(TEXT("Through the sewers, guided by Charlie's friend."));
			Beat.Trigger = FName(TEXT("TRG_J14_Manhole"));
			Beat.Mechanic = FString(TEXT("objective: the manhole, the sewer, the guide"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Down. The crowd is above you. The water is rising."));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.2a"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("The Guide's Story"));
			Beat.Objective = FString(TEXT("The sewer guide tells you why he stays under the city."));
			Beat.Trigger = FName(TEXT("TRG_J14A_Guide"));
			Beat.Mechanic = FString(TEXT("dialogue: the guide \u2014 the wall, or the sewers"));
			Beat.OnStart = FString(TEXT("The guide stops, in the dark. 'You want to know why I stay down here?'"));
			Beat.OnDone = FString(TEXT("He goes quiet, and leads on. The water is rising, and the guide knows the way."));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.3"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("Sewer Infiltration"));
			Beat.Objective = FString(TEXT("The sewer infiltration for real. Flooding, patrols, the guide."));
			Beat.Trigger = FName(TEXT("TRG_J14_Sewer1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 sewer waypoints, stealth, rising water"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The sewers are flooding. The guide knows the way. Trust him."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J14_Sewer1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the junction")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J14_Sewer2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the flooded stretch")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J14_Sewer3")));
			Beat.ChecklistLabels.Add(FString(TEXT("the campus grate")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.4"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("Peek"));
			Beat.Objective = FString(TEXT("Peek out of the manhole. First person. The campus is right there."));
			Beat.Trigger = FName(TEXT("TRG_J14_Peek"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 first-person manhole peek"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The campus. 75+ guards, tanks, anti-air. And a door, with Dylan's foot in it."));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.4a"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("The Door"));
			Beat.Objective = FString(TEXT("Dylan asks if the door is really the way in. Go now, or wait for the patrol."));
			Beat.Trigger = FName(TEXT("TRG_J14A_Door"));
			Beat.Mechanic = FString(TEXT("dialogue: the door \u2014 go now, or wait for the patrol to pass"));
			Beat.OnStart = FString(TEXT("Dylan, at the manhole. 'That door. Is it really the way in, or are we guessing?'"));
			Beat.OnDone = FString(TEXT("The door is ahead. Now, or after the patrol. Either way, you go through it."));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J14.4b"));
			Beat.ChapterId = FName(TEXT("14"));
			Beat.Name = FString(TEXT("The Manhole, Again"));
			Beat.Objective = FString(TEXT("The manhole again, the patrol turning. Go first, or send Charlie first?"));
			Beat.Trigger = FName(TEXT("TRG_J14B_First"));
			Beat.Mechanic = FString(TEXT("dialogue: the manhole, the patrol turning \u2014 go first, or send Charlie first"));
			Beat.OnStart = FString(TEXT("Dylan checks the patrol. 'One minute, then it turns. Who goes first?'"));
			Beat.OnDone = FString(TEXT("Someone goes first. The rest follow, the way they always do."));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("15"));
		Chapter.Name = FString(TEXT("Eyes in the Sky"));
		Chapter.Map = FName(TEXT("L_Josh_Campus"));
		Chapter.EntryState = ETimelineState::S3a;
		Chapter.PlayAs = FString(TEXT("Josh (+Ava on comms)"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("16"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Campus"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.1"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("Tail the Guard"));
			Beat.Objective = FString(TEXT("Tail a guard. Block the door with Dylan's foot."));
			Beat.Trigger = FName(TEXT("TRG_J15_Tail1"));
			Beat.Mechanic = FString(TEXT("checklist: follow the guard, 2 waypoints, do not be seen"));
			Beat.OnStart = FString(TEXT("Ava is on the cameras now. She sees everything you cannot."));
			Beat.OnDone = FString(TEXT("The guard is tailed. The door is blocked."));
			Beat.CheckpointLocation = FVector(-1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J15_Tail1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the guard crosses the hall")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J15_Tail2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the guard reaches the door")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.2"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("The Keycard"));
			Beat.Objective = FString(TEXT("Guard room: grab the keycard. Ava guides you on comms."));
			Beat.Trigger = FName(TEXT("TRG_J15_Keycard"));
			Beat.Mechanic = FString(TEXT("collectible: the keycard \u2014 Ava calls 'now'"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Keycard in hand. Ava is guiding you through the halls."));
			Beat.CheckpointLocation = FVector(-1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.2a"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("Ava Counts"));
			Beat.Objective = FString(TEXT("Keycard in hand. Two halls ahead. Ava counts the guards on the cameras."));
			Beat.Trigger = FName(TEXT("TRG_J15A_Counts"));
			Beat.Mechanic = FString(TEXT("dialogue: Ava counts the guards \u2014 east hall, or west hall"));
			Beat.OnStart = FString(TEXT("Ava, on comms. 'Two halls. East: two guards. West: one guard, one camera. Pick.'"));
			Beat.OnDone = FString(TEXT("The hall is chosen. Ava walks you through it, one word at a time."));
			Beat.CheckpointLocation = FVector(-1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.3"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("Overwatch"));
			Beat.Objective = FString(TEXT("Overwatch stealth: Ava spots on camera, the boys move."));
			Beat.Trigger = FName(TEXT("TRG_J15_Camera"));
			Beat.Mechanic = FString(TEXT("stealth: move only when Ava says the hall is clear"));
			Beat.OnStart = FString(TEXT("On the monitors: the National Guard shooting. Charlie trips."));
			Beat.OnDone = FString(TEXT("You are through. Ava is still on comms. She is still guiding you."));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.3a"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("Ava's Last Call"));
			Beat.Objective = FString(TEXT("Ava, on comms: 'Josh. Listen. If this goes quiet \u2014'"));
			Beat.Trigger = FName(TEXT("TRG_J15A_LastCall"));
			Beat.Mechanic = FString(TEXT("dialogue: Ava's last call \u2014 what do you say back (no save branch: the fixed point stands, J15.4)"));
			Beat.OnStart = FString(TEXT("Ava, on comms: 'Josh. Listen. If this goes quiet \u2014'"));
			Beat.OnDone = FString(TEXT("She is still on the line. For now. The hall is ahead."));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.4"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("Ava's Death"));
			Beat.Objective = FString(TEXT("Ava is found on comms. FIXED POINT \u2014 scripted. She cannot be saved."));
			Beat.Trigger = FName(TEXT("TRG_J15_Ava"));
			Beat.Mechanic = FString(TEXT("objective: walk the hall as her voice goes quiet \u2014 'I love you'"));
			Beat.OnStart = FString(TEXT("Ava, on comms: 'I love you.' Then the line goes quiet."));
			Beat.OnDone = FString(TEXT("Alarms. Ava is gone. The fixed point holds \u2014 no branch is built for this."));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J15.4a"));
			Beat.ChapterId = FName(TEXT("15"));
			Beat.Name = FString(TEXT("The Hall, After"));
			Beat.Objective = FString(TEXT("Walk the hall as the alarms rise. Ava's voice is gone. The fixed point stands."));
			Beat.Trigger = FName(TEXT("TRG_J15A_Hall"));
			Beat.Mechanic = FString(TEXT("objective: walk the hall after Ava's death \u2014 the fixed point stands, no branch"));
			Beat.OnStart = FString(TEXT("The hall, after. The alarms are rising. Her voice is gone from the comms."));
			Beat.OnDone = FString(TEXT("You walk the hall. She is gone. The fixed point holds, and the lab is ahead."));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("16"));
		Chapter.Name = FString(TEXT("The Spider + the glass elevator"));
		Chapter.Map = FName(TEXT("L_Josh_Campus"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("17"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Campus"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.1"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("The Spider"));
			Beat.Objective = FString(TEXT("Hide from the mech spider. Its lasers sweep the rooms."));
			Beat.Trigger = FName(TEXT("TRG_J16_Spider"));
			Beat.Mechanic = FString(TEXT("spider: hide under a desk or in a closet \u2014 hold your breath (D.breath)"));
			Beat.OnStart = FString(TEXT("A giant mechanical spider, searching the rooms with laser scanners."));
			Beat.OnDone = FString(TEXT("The spider moves on. You are still breathing."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.1a"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("Above the Spider"));
			Beat.Objective = FString(TEXT("The spider sweeps the floor. Above it, the scaffold. Climb, and stay out of the beam."));
			Beat.Trigger = FName(TEXT("TRG_J16A_Climb1"));
			Beat.Mechanic = FString(TEXT("traversal: climb the scaffold above the spider's sweep \u2014 route spider_scaffold"));
			Beat.OnStart = FString(TEXT("The spider sweeps the floor. Above it, the scaffold. Climb."));
			Beat.OnDone = FString(TEXT("Above the sweep. The spider passes under you, blind to the ceiling."));
			Beat.CheckpointLocation = FVector(500.0, -200.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J16A_Climb1")));
			Beat.ChecklistLabels.Add(FString(TEXT("climb 1: the scaffold base")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J16A_Climb2")));
			Beat.ChecklistLabels.Add(FString(TEXT("climb 2: the first plank")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J16A_Climb3")));
			Beat.ChecklistLabels.Add(FString(TEXT("climb 3: the gap to the rail")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.1b"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("Ava on Comms"));
			Beat.Objective = FString(TEXT("Above the spider, Charlie plays Ava's last call back."));
			Beat.Trigger = FName(TEXT("TRG_J16A_Echo"));
			Beat.Mechanic = FString(TEXT("dialogue: Ava's last call, played back \u2014 keep the echo, or let it go"));
			Beat.OnStart = FString(TEXT("Charlie, quiet: 'I saved it. Her last call. Do you want to hear it again?'"));
			Beat.OnDone = FString(TEXT("Her voice, in the dark, one more time. Then the spider passes, and the hall is quiet."));
			Beat.CheckpointLocation = FVector(500.0, -200.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.2"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("The Glass Elevator"));
			Beat.Objective = FString(TEXT("Ride the glass elevator under fire. Elevator music. Hit the deck."));
			Beat.Trigger = FName(TEXT("TRG_J16_Elevator"));
			Beat.Mechanic = FString(TEXT("elevator: duck the waves (D.duck), then pick a floor"));
			Beat.OnStart = FString(TEXT("Under fire, in silence, except for the elevator music."));
			Beat.OnDone = FString(TEXT("The car stops. The doors open. The lab is one floor up."));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.2a"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("The Elevator Song"));
			Beat.Objective = FString(TEXT("Between waves, Charlie hums the elevator music."));
			Beat.Trigger = FName(TEXT("TRG_J16A_Song"));
			Beat.Mechanic = FString(TEXT("dialogue: Charlie hums the elevator music \u2014 hum along, or stay quiet"));
			Beat.OnStart = FString(TEXT("Charlie, humming, between the waves. The music is terrible. That is the point."));
			Beat.OnDone = FString(TEXT("The car stops. The doors open. The lab is one floor up, and the crew is still laughing."));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.3"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("Stairwell Breach"));
			Beat.Objective = FString(TEXT("Take the stairs. Flank the guards. Breach the lab."));
			Beat.Trigger = FName(TEXT("TRG_J16_Stairs1"));
			Beat.Mechanic = FString(TEXT("checklist: 2 stairwell waypoints, then a firefight wave (2 enemies)"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The lab doors are ahead. Rivers is inside."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J16_Stairs1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the stairwell, floor 2")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J16_Stairs2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the stairwell, floor 4")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.3a"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("The Stairwell"));
			Beat.Objective = FString(TEXT("On the stairs, Charlie is out of breath. The lab is one floor up."));
			Beat.Trigger = FName(TEXT("TRG_J16A_Stairs"));
			Beat.Mechanic = FString(TEXT("dialogue: Charlie, on the stairs \u2014 joke with him, or stay quiet"));
			Beat.OnStart = FString(TEXT("Charlie, out of breath, on the stairs. 'Race you to the lab. Loser buys the victory dinner.'"));
			Beat.OnDone = FString(TEXT("The stairs are climbed. The lab doors are ahead, and the crew is still breathing."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J16.3b"));
			Beat.ChapterId = FName(TEXT("16"));
			Beat.Name = FString(TEXT("The Keycard on the Stair"));
			Beat.Objective = FString(TEXT("A guard's keycard lies on the stair. You leave it where it fell, and open the door your own way."));
			Beat.Trigger = FName(TEXT("TRG_J16B_Key"));
			Beat.Mechanic = FString(TEXT("objective: the guard's keycard on the stair \u2014 leave it, open the door your own way"));
			Beat.OnStart = FString(TEXT("Charlie points at the floor. 'A keycard. One swipe, and the door opens. Or we leave it.'"));
			Beat.OnDone = FString(TEXT("The keycard stays on the stair. The door opens your own way, slower, and cleaner."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("17"));
		Chapter.Name = FString(TEXT("Remember"));
		Chapter.Map = FName(TEXT("L_Josh_Campus"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("18"));
		Chapter.ReturnMap = FName(TEXT("L_Miami1989"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.1"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Confrontation"));
			Beat.Objective = FString(TEXT("Confront Rivers. Timeline Sight forces his memories."));
			Beat.Trigger = FName(TEXT("TRG_J17_Confront"));
			Beat.Mechanic = FString(TEXT("dialogue: the confrontation \u2014 he remembers, finally"));
			Beat.OnStart = FString(TEXT("Rivers, in his lab. Timeline Sight shows him what he did."));
			Beat.OnDone = FString(TEXT("He remembers. 'I caused all of this.'"));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.1a"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Rivers Remembers Isabella"));
			Beat.Objective = FString(TEXT("He remembers. Not the war, not the machine. Her."));
			Beat.Trigger = FName(TEXT("TRG_J17A_Isabella"));
			Beat.Mechanic = FString(TEXT("dialogue: Rivers remembers Isabella \u2014 the cough, or the speech she wrote"));
			Beat.OnStart = FString(TEXT("He remembers. Not the war, not the machine. Her."));
			Beat.OnDone = FString(TEXT("He is crying. The man who broke the world is crying, in his own lab, about a cough."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.1b"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Rivers' Apology"));
			Beat.Objective = FString(TEXT("Rivers apologises. To you, to the crew, to the world he broke."));
			Beat.Trigger = FName(TEXT("TRG_J17A_Apology"));
			Beat.Mechanic = FString(TEXT("dialogue: Rivers apologises \u2014 accept it, or refuse it"));
			Beat.OnStart = FString(TEXT("Rivers: 'I am sorry. I know it does not fix anything. I am sorry anyway.'"));
			Beat.OnDone = FString(TEXT("He waits for your answer. The lab is quiet. The guards are coming."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.2"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Rivers' Choice"));
			Beat.Objective = FString(TEXT("Rivers shoots himself. A cutscene beat \u2014 the player does not kill him."));
			Beat.Trigger = FName(TEXT("TRG_J17_Suicide"));
			Beat.Mechanic = FString(TEXT("objective: watch \u2014 scripted, no player action, no branch"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("A gunshot. Rivers falls. The lab is quiet, and the guards are coming."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.2a"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("The Lab, After"));
			Beat.Objective = FString(TEXT("After the shot: the lab, and what stays in it."));
			Beat.Trigger = FName(TEXT("TRG_J17A_Lab"));
			Beat.Mechanic = FString(TEXT("objective: look at the lab after the shot \u2014 what stays, what you take"));
			Beat.OnStart = FString(TEXT("The lab, after. The portal, still humming. His coat, on the chair."));
			Beat.OnDone = FString(TEXT("You take nothing but the date. The guards are coming. The portal is the way out."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.2b"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("The Date Is Wrong"));
			Beat.Objective = FString(TEXT("The portal is set, and the date is wrong. Tell Dylan, or say nothing and let him jump anyway?"));
			Beat.Trigger = FName(TEXT("TRG_J17B_Date"));
			Beat.Mechanic = FString(TEXT("dialogue: the portal date is wrong \u2014 tell Dylan, or say nothing"));
			Beat.OnStart = FString(TEXT("Dylan reads the dial. '1992. You set it to 1992, and the dial says 1989. Which is it, Josh?'"));
			Beat.OnDone = FString(TEXT("The date stays wrong, whatever you said. The portal does not care what you know."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.3"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Set the Portal"));
			Beat.Objective = FString(TEXT("Set the portal. The screen says 1992 Jan 1. (The script's dates do not reconcile \u2014 flagged, not fixed.)"));
			Beat.Trigger = FName(TEXT("TRG_J17_Portal"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the portal date (D.pick) \u2014 1992 Jan 1, as written"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The portal spins up. 1992 Jan 1. That is what the screen says."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.3a"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Charlie Hesitates"));
			Beat.Objective = FString(TEXT("The portal is set. Charlie hesitates at the edge of it."));
			Beat.Trigger = FName(TEXT("TRG_J17A_Hesitates"));
			Beat.Mechanic = FString(TEXT("dialogue: Charlie hesitates \u2014 wait for him, or push him in"));
			Beat.OnStart = FString(TEXT("Charlie, at the edge of the portal. 'There is no way back from this, is there?'"));
			Beat.OnDone = FString(TEXT("He goes through. The portal takes him, and you are right behind him."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J17.4"));
			Beat.ChapterId = FName(TEXT("17"));
			Beat.Name = FString(TEXT("Push Them In"));
			Beat.Objective = FString(TEXT("Push Dylan in. Charlie hesitates. Jump."));
			Beat.Trigger = FName(TEXT("TRG_J17_Jump"));
			Beat.Mechanic = FString(TEXT("shift: the portal \u2014 S4 -> S5, to 1989 Miami"));
			Beat.OnStart = FString(TEXT("The guards are coming. Push Dylan in. Charlie hesitates. Jump."));
			Beat.OnDone = FString(TEXT("Miami, 1989. The final ripple. A5 is unlocked."));
			Beat.CheckpointLocation = FVector(2500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("18"));
		Chapter.Name = FString(TEXT("Miami, 1989"));
		Chapter.Map = FName(TEXT("L_Miami1989"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.PlayAs = FString(TEXT("Josh, Charlie, Dylan"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("19"));
		Chapter.ReturnMap = FName(TEXT("L_Miami1989"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.1"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("Dirty Miami"));
			Beat.Objective = FString(TEXT("A dirty 1989 Miami. Golden hour, pastels, litter."));
			Beat.Trigger = FName(TEXT("TRG_J18_Street"));
			Beat.Mechanic = FString(TEXT("objective: walk the street \u2014 the trio, in 80s clothes they do not own yet"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Miami, 1989. It smells like salt and gasoline."));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.1a"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("The Outfits"));
			Beat.Objective = FString(TEXT("Three outfits on the rack \u2014 a pastel shirt, a leather jacket, a suit. Pick the one that does not stand out."));
			Beat.Trigger = FName(TEXT("TRG_J18_Outfits"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the outfit that does not stand out (D.pick)"));
			Beat.OnStart = FString(TEXT("The rack, in the shop window. Three outfits. One of them is invisible here."));
			Beat.OnDone = FString(TEXT("Pastels. In 1989 Miami, at golden hour, nobody looks twice."));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.2"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("Shoplifting"));
			Beat.Objective = FString(TEXT("Shoplift 80s clothes. Charlie distracts the cashier."));
			Beat.Trigger = FName(TEXT("TRG_J18_Shop1"));
			Beat.Mechanic = FString(TEXT("checklist: 2 grabs while Charlie distracts the cashier \u2014 light stealth"));
			Beat.OnStart = FString(TEXT("Charlie distracts the cashier. You and Dylan grab the clothes and the tip-jar cash."));
			Beat.OnDone = FString(TEXT("Dressed like 1989. Charlie's mirror flashback: he has done this before, somewhere else."));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J18_Shop1")));
			Beat.ChecklistLabels.Add(FString(TEXT("grab the clothes")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J18_Shop2")));
			Beat.ChecklistLabels.Add(FString(TEXT("grab the tip-jar cash")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.2a"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("Dylan Tells It"));
			Beat.Objective = FString(TEXT("Miami, 1989. No war, no patrols. Dylan finally tells you about his parents."));
			Beat.Trigger = FName(TEXT("TRG_J18A_Dylan"));
			Beat.Mechanic = FString(TEXT("dialogue: Dylan tells it \u2014 just listen, or stay with him (reads the bridge choice)"));
			Beat.OnStart = FString(TEXT("Miami, 1989. No war, no patrols. Dylan looks at the ocean, and starts talking."));
			Beat.OnDone = FString(TEXT("He told you. Whatever he said under the bridge \u2014 'after' \u2014 this is after."));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("dylan_opened_up")));
			Beat.ReadsFlags.Add(FName(TEXT("dylan_saved_it")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.3"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("The Commander Arrives"));
			Beat.Objective = FString(TEXT("The Death Squad Commander follows you through a portal. Hide."));
			Beat.Trigger = FName(TEXT("TRG_J18_Commander"));
			Beat.Mechanic = FString(TEXT("stealth: the Commander questions the cashier \u2014 do not be seen"));
			Beat.OnStart = FString(TEXT("A cutaway: the Commander, questioning the cashier about three boys."));
			Beat.OnDone = FString(TEXT("He knows you were here. He does not know where you went."));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.3a"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("The Cashier's Answer"));
			Beat.Objective = FString(TEXT("After the Commander leaves, the cashier is alone with what she saw."));
			Beat.Trigger = FName(TEXT("TRG_J18A_Cashier"));
			Beat.Mechanic = FString(TEXT("dialogue: the cashier \u2014 ask her what she told him, or leave her be"));
			Beat.OnStart = FString(TEXT("The cashier, alone, after the Commander leaves. She is still behind the counter."));
			Beat.OnDone = FString(TEXT("She keeps her shop, and her quiet. Whatever you asked, she answered \u2014 or you let her keep it."));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.3b"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("The Tip Jar"));
			Beat.Objective = FString(TEXT("The tip-jar cash you stole in the shop. Keep it, or put it back."));
			Beat.Trigger = FName(TEXT("TRG_J18A_Tip"));
			Beat.Mechanic = FString(TEXT("dialogue: the tip jar \u2014 keep the cash, or put it back"));
			Beat.OnStart = FString(TEXT("The tip jar, on the counter. The cash you took is still in your pocket."));
			Beat.OnDone = FString(TEXT("The jar is full, or it is not. The shop keeps its quiet either way."));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J18.3c"));
			Beat.ChapterId = FName(TEXT("18"));
			Beat.Name = FString(TEXT("The Lamp Was Lit"));
			Beat.Objective = FString(TEXT("Charlie tells you about the lighthouse keeper's daughter, and her log that proves the lamp was lit."));
			Beat.Trigger = FName(TEXT("TRG_J18C_Daughter"));
			Beat.Mechanic = FString(TEXT("dialogue: the keeper's daughter's log \u2014 say the lamp was lit, or say it never was"));
			Beat.OnStart = FString(TEXT("Charlie, on the Miami street. 'The lighthouse keeper's daughter keeps a log. It proves the lamp was lit, every night, even when no one was watching. Was it?'"));
			Beat.OnDone = FString(TEXT("The log says the lamp was lit. Whether you believe it is another matter."));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("19"));
		Chapter.Name = FString(TEXT("Miami High"));
		Chapter.Map = FName(TEXT("L_Miami1989"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.PlayAs = FString(TEXT("Josh"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = FName(TEXT("E"));
		Chapter.ReturnMap = FName(TEXT("L_Prologue_Gala"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.1"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("Blend In"));
			Beat.Objective = FString(TEXT("Blend in at school. Ask students where Rivers is."));
			Beat.Trigger = FName(TEXT("TRG_J19_Ask1"));
			Beat.Mechanic = FString(TEXT("checklist: ask 2 students \u2014 social stealth, do not stand out"));
			Beat.OnStart = FString(TEXT("Miami High. A teenage, 'nerd' Rivers is in the library."));
			Beat.OnDone = FString(TEXT("The library. He is in there, reading. He has no idea."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J19_Ask1")));
			Beat.ChecklistLabels.Add(FString(TEXT("ask a student in the hall")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J19_Ask2")));
			Beat.ChecklistLabels.Add(FString(TEXT("ask a student by the lockers")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.1a"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("Ask Dylan"));
			Beat.Objective = FString(TEXT("Dylan knows this school. Who do you ask about Rivers first?"));
			Beat.Trigger = FName(TEXT("TRG_J19A_Ask"));
			Beat.Mechanic = FString(TEXT("dialogue: ask Dylan who to ask \u2014 the kid by the lockers, or the teacher"));
			Beat.OnStart = FString(TEXT("Dylan, in the hall. 'I know this school. Tell me who you want to ask first.'"));
			Beat.OnDone = FString(TEXT("The library is ahead. Someone in this school knows where Rivers hides."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.2"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("The Argument"));
			Beat.Objective = FString(TEXT("Argue over what to do with young Rivers. Recorded only \u2014 Hunter has not decided the outcome."));
			Beat.Trigger = FName(TEXT("TRG_J19_Argue"));
			Beat.Mechanic = FString(TEXT("dialogue: kill him, spare him, or talk to him \u2014 the pick is recorded, it changes nothing yet"));
			Beat.OnStart = FString(TEXT("Kill him? Spare him? Talk to him? The three of you cannot agree."));
			Beat.OnDone = FString(TEXT("Choice recorded. What it does is Hunter's decision (design doc Q1) \u2014 it is not resolved here."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.2a"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("Dylan's Doubt"));
			Beat.Objective = FString(TEXT("After the argument, Dylan doubts. Not the plan \u2014 the crew."));
			Beat.Trigger = FName(TEXT("TRG_J19A_Doubt"));
			Beat.Mechanic = FString(TEXT("dialogue: Dylan's doubt \u2014 leave it standing, or answer it"));
			Beat.OnStart = FString(TEXT("Dylan, quiet, after the argument. 'Are we the good guys? Or just the other side of the war?'"));
			Beat.OnDone = FString(TEXT("The library is ahead. Whatever you said, Dylan carries it in."));
			Beat.CheckpointLocation = FVector(2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.3"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("The Storming"));
			Beat.Objective = FString(TEXT("The Death Squad storms the school. Hallway escape to the library."));
			Beat.Trigger = FName(TEXT("TRG_J19_Escape1"));
			Beat.Mechanic = FString(TEXT("checklist: 2 hallway waypoints, firing behind you \u2014 run, do not fight"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The school is a war zone. The library doors are ahead."));
			Beat.CheckpointLocation = FVector(2500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J19_Escape1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the hallway, running")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_J19_Escape2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the library doors")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.3a"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("Charlie's Last Joke"));
			Beat.Objective = FString(TEXT("The squad is in the hall. Charlie grins. 'If this is the end \u2014'"));
			Beat.Trigger = FName(TEXT("TRG_J19A_Joke"));
			Beat.Mechanic = FString(TEXT("dialogue: Charlie's last joke \u2014 laugh, or 'not yet'"));
			Beat.OnStart = FString(TEXT("The squad is in the hall. Charlie grins. 'If this is the end \u2014'"));
			Beat.OnDone = FString(TEXT("The library doors are ahead. Charlie is still grinning. Hope, not fear."));
			Beat.CheckpointLocation = FVector(2500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("J19.4"));
			Beat.ChapterId = FName(TEXT("19"));
			Beat.Name = FString(TEXT("The Final Ripple"));
			Beat.Objective = FString(TEXT("Slow motion: bullets fly toward Josh. One gunshot. Black."));
			Beat.Trigger = FName(TEXT("TRG_J19_Library"));
			Beat.Mechanic = FString(TEXT("shift: the final ripple \u2014 UNRESOLVED who fires (design doc Q1)"));
			Beat.OnStart = FString(TEXT("Slow motion. Bullets in the air. One gunshot. Black."));
			Beat.OnDone = FString(TEXT("Black. Hunter has not decided who fires, or whether young Rivers is killed. The beat ends here, on purpose."));
			Beat.CheckpointLocation = FVector(2500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 180.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("E"));
		Chapter.Name = FString(TEXT("Echo"));
		Chapter.Map = FName(TEXT("L_Prologue_Gala"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.PlayAs = FString(TEXT("Josh (Dr. Joshua)"));
		Chapter.bIsRivers = false;
		Chapter.UnlockChapter = NAME_None;
		Chapter.OpenFlag = NAME_None;
		Chapter.CompleteFlag = NAME_None;
		Chapter.ReturnChapter = NAME_None;
		Chapter.ReturnMap = NAME_None;
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("JE.1"));
			Beat.ChapterId = FName(TEXT("E"));
			Beat.Name = FString(TEXT("Wake Up Home"));
			Beat.Objective = FString(TEXT("Wake up in your normal life. Hug your mom."));
			Beat.Trigger = FName(TEXT("TRG_JE_Home"));
			Beat.Mechanic = FString(TEXT("objective: home, mom, the same line \u2014 'I am going to pick you up'"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Mom. Home. Normal. You hug her like you mean it."));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("JE.1a"));
			Beat.ChapterId = FName(TEXT("E"));
			Beat.Name = FString(TEXT("Mom's Cooking"));
			Beat.Objective = FString(TEXT("Mom cooks. The smell is the same as before the war."));
			Beat.Trigger = FName(TEXT("TRG_JEA_Cooking"));
			Beat.Mechanic = FString(TEXT("objective: mom cooks \u2014 the smell is the same as before the war"));
			Beat.OnStart = FString(TEXT("Mom, cooking. The smell is the same as before the war. The same as always."));
			Beat.OnDone = FString(TEXT("You eat like a kid who has been gone for years. Because you have."));
			Beat.CheckpointLocation = FVector(-1750.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("JE.1b"));
			Beat.ChapterId = FName(TEXT("E"));
			Beat.Name = FString(TEXT("Mom's Question"));
			Beat.Objective = FString(TEXT("Mom asks where you have been all these years. Tell her the truth, or say school."));
			Beat.Trigger = FName(TEXT("TRG_JEA_Mom"));
			Beat.Mechanic = FString(TEXT("dialogue: mom's question \u2014 tell her the truth, or say school"));
			Beat.OnStart = FString(TEXT("Mom, looking at you. 'Where have you been, Josh? All these years. Where?'"));
			Beat.OnDone = FString(TEXT("She believes you, or she believes school. Either way, she holds your hand."));
			Beat.CheckpointLocation = FVector(-1750.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("JE.2"));
			Beat.ChapterId = FName(TEXT("E"));
			Beat.Name = FString(TEXT("Ten Years Later"));
			Beat.Objective = FString(TEXT("Ten years later: the Joshua Industries gala. The same speech."));
			Beat.Trigger = FName(TEXT("TRG_JE_Speech"));
			Beat.Mechanic = FString(TEXT("dialogue: TIMED 10 s \u2014 Rivers' exact gala speech, as Dr. Joshua"));
			Beat.OnStart = FString(TEXT("The gala hall, again. The same podium. The same words. Yours now."));
			Beat.OnDone = FString(TEXT("Three million orders. The Echo, unveiled \u2014 at Joshua Industries."));
			Beat.CheckpointLocation = FVector(5000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("JE.3"));
			Beat.ChapterId = FName(TEXT("E"));
			Beat.Name = FString(TEXT("Ava"));
			Beat.Objective = FString(TEXT("Your wife is revealed to be Ava. 'I could tell.'"));
			Beat.Trigger = FName(TEXT("TRG_JE_Ava"));
			Beat.Mechanic = FString(TEXT("dialogue: the epilogue \u2014 the reset world, whole"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Ava. Your wife. The reset kept what mattered. THE END."));
			Beat.CheckpointLocation = FVector(5000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV1"));
		Chapter.Name = FString(TEXT("The Founder"));
		Chapter.Map = FName(TEXT("L_Rivers_Office"));
		Chapter.EntryState = ETimelineState::S2;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("8"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv1_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv1_complete"));
		Chapter.ReturnChapter = FName(TEXT("8"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.1"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("The Office, After"));
			Beat.Objective = FString(TEXT("The office, after Trial 1. Walk to the desk."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("S2. The city outside is already not the city you left."));
			Beat.OnDone = FString(TEXT("The desk. The wall map. The first order, waiting to be given."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.2"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("The Wall Map"));
			Beat.Objective = FString(TEXT("Timeline Sight: the wall map of Lakemont, marked up."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Wall"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. Lakemont, marked in red \u2014 every place the timeline tore."));
			Beat.OnDone = FString(TEXT("The map is a list of what you broke. And a list of what you still could fix."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.3"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("Give the Order"));
			Beat.Objective = FString(TEXT("The first unit is waiting downstairs. Give the order \u2014 or hold it."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Order"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("One unit. One order. The Death Squad starts with a sentence."));
			Beat.OnDone = FString(TEXT("The order is given, or it is not. Either way, you said it out loud."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.4"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("Three Units"));
			Beat.Objective = FString(TEXT("Match each unit to its task. Link them."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Units"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each unit to its task (D.link)."));
			Beat.OnDone = FString(TEXT("Three units, three tasks. The Squad has a shape now."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.5"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("The First Briefing"));
			Beat.Objective = FString(TEXT("Hold the briefing in the boardroom. Three seconds of quiet first."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Briefing"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("The briefing. Three seconds of quiet first."));
			Beat.OnDone = FString(TEXT("They know what they are now. You do not say the word 'squad'. You don't have to."));
			Beat.CheckpointLocation = FVector(-1700.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.6"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("Recording One"));
			Beat.Objective = FString(TEXT("A recording, left on the desk. Take it."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Recording"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("A recording, left on the desk. Your own voice, from a night you don't remember."));
			Beat.OnDone = FString(TEXT("Recording one is in your pocket. In the present, Josh will find it."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV1B.7"));
			Beat.ChapterId = FName(TEXT("RV1"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 8."));
			Beat.Trigger = FName(TEXT("TRG_RV1_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 8."));
			Beat.OnDone = FString(TEXT("RV1 complete. Back to chapter 8 on L_Josh_Riverside."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV2"));
		Chapter.Name = FString(TEXT("The City"));
		Chapter.Map = FName(TEXT("L_Rivers_Office"));
		Chapter.EntryState = ETimelineState::S3;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("12"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv2_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv2_complete"));
		Chapter.ReturnChapter = FName(TEXT("12"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.1"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("The City, Ruled"));
			Beat.Objective = FString(TEXT("The office, in S3. Walk to the desk."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("S3. The wall is up. The city is yours \u2014 and it is not a city anymore."));
			Beat.OnDone = FString(TEXT("The desk. The ruling, waiting to be signed."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.2"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("The Ruling"));
			Beat.Objective = FString(TEXT("Sign the ruling \u2014 or refuse to sign it."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Ruling"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The ruling. One signature, and the wall becomes law."));
			Beat.OnDone = FString(TEXT("Signed, or refused. The wall stands either way \u2014 but you know which one you did."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("rivers_order_given")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.3"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("Past the Protest"));
			Beat.Objective = FString(TEXT("Cross the terrace without being seen. The protest is watching the windows."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Protest"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The protest is watching the windows. Cross the terrace quietly."));
			Beat.OnDone = FString(TEXT("Past them, unseen. They are shouting your name, and they do not know your face."));
			Beat.CheckpointLocation = FVector(1700.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.4"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("The Broadcast"));
			Beat.Objective = FString(TEXT("Hold the broadcast in the boardroom. Three seconds of quiet first."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Broadcast"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("The broadcast. Three seconds of quiet first."));
			Beat.OnDone = FString(TEXT("The city heard you. Whether it believed you is another question."));
			Beat.CheckpointLocation = FVector(-1700.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.5"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("The Wall, From Inside"));
			Beat.Objective = FString(TEXT("Timeline Sight: the wall, from the office side."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Wall"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The wall, from the inside \u2014 a line you drew yourself."));
			Beat.OnDone = FString(TEXT("From this side it looks like protection. From the other side, it looks like a cage."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.6"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("Recording Two"));
			Beat.Objective = FString(TEXT("A recording, left on the desk. Take it."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Recording"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("A recording, left on the desk. Your voice, tired in a way the first one wasn't."));
			Beat.OnDone = FString(TEXT("Recording two is in your pocket. In the present, Josh will find it."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV2B.7"));
			Beat.ChapterId = FName(TEXT("RV2"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 12."));
			Beat.Trigger = FName(TEXT("TRG_RV2_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 12."));
			Beat.OnDone = FString(TEXT("RV2 complete. Back to chapter 12 on L_Josh_FAR."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV3"));
		Chapter.Name = FString(TEXT("The Ambush"));
		Chapter.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("15"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv3_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv3_complete"));
		Chapter.ReturnChapter = FName(TEXT("15"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Campus"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.1"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("The Garden, That Night"));
			Beat.Objective = FString(TEXT("The robbery night, from your side. Walk to the garden."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("The night Isabella died \u2014 from your side of it. The garden, the house, the wait."));
			Beat.OnDone = FString(TEXT("The garden. The squad is in place. The robbers have not arrived yet."));
			Beat.CheckpointLocation = FVector(-1800.0, 600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.2"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("The Robbers Check the Street"));
			Beat.Objective = FString(TEXT("Stay low while the robbers check the street."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Robbers"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The robbers check the street. Stay low, stay still."));
			Beat.OnDone = FString(TEXT("They pass. They do not see the squad. They do not see you."));
			Beat.CheckpointLocation = FVector(-1200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.3"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("The Squad, Arriving"));
			Beat.Objective = FString(TEXT("Timeline Sight: the squad, arriving in the garden."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Squad"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The squad, arriving \u2014 your people, in your garden, on your order."));
			Beat.OnDone = FString(TEXT("They are here because you told them to be. That is the whole of it."));
			Beat.CheckpointLocation = FVector(-600.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.4"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("Wait, or Go In"));
			Beat.Objective = FString(TEXT("The door is about to open. Wait in the garden \u2014 or go in now."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Wait"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The door. Wait, and the ambush happens as planned. Go in, and it happens with you in it."));
			Beat.OnDone = FString(TEXT("Waited, or went in. The night went on either way."));
			Beat.CheckpointLocation = FVector(500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.5"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("The Signal"));
			Beat.Objective = FString(TEXT("Pick the signal the squad is waiting for."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Signal"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the signal (D.pick). One of them is the one the squad knows."));
			Beat.OnDone = FString(TEXT("The signal is set. The squad knows it. The robbers do not."));
			Beat.CheckpointLocation = FVector(500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.6"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("The Shot, Heard"));
			Beat.Objective = FString(TEXT("Hold at the window. The shot happens \u2014 heard, never shown."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Shot"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold at the window. The shot happens on the other side of the glass."));
			Beat.OnDone = FString(TEXT("The shot, heard through the window. That is all this memory shows of it \u2014 and all it ever will."));
			Beat.CheckpointLocation = FVector(800.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV3B.7"));
			Beat.ChapterId = FName(TEXT("RV3"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 15."));
			Beat.Trigger = FName(TEXT("TRG_RV3_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 15."));
			Beat.OnDone = FString(TEXT("RV3 complete. Back to chapter 15 on L_Josh_Campus."));
			Beat.CheckpointLocation = FVector(-1800.0, 600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV4"));
		Chapter.Name = FString(TEXT("The Letter"));
		Chapter.Map = FName(TEXT("L_Intro_Lab"));
		Chapter.EntryState = ETimelineState::S5;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("19"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv4_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv4_complete"));
		Chapter.ReturnChapter = FName(TEXT("19"));
		Chapter.ReturnMap = FName(TEXT("L_Miami1989"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.1"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("The Lab, Before the End"));
			Beat.Objective = FString(TEXT("The lab, before the finale. Walk to the portal."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("S5. The lab, before the end. The portal is cold. The notes are everywhere."));
			Beat.OnDone = FString(TEXT("The portal. The letter. The last thing you will ever write to her."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.2"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("The Portal, Cold"));
			Beat.Objective = FString(TEXT("Timeline Sight: the portal, cold and dark."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Portal"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The portal, cold \u2014 a machine that has done everything it can do."));
			Beat.OnDone = FString(TEXT("It brought you here. It will not bring her back."));
			Beat.CheckpointLocation = FVector(1200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.3"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("Record, or Burn"));
			Beat.Objective = FString(TEXT("Record the message for whoever finds this \u2014 or burn the letter."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Letter"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The letter to Isabella. Record it, so someone hears it. Or burn it, so no one does."));
			Beat.OnDone = FString(TEXT("Recorded, or burned. Either way, you wrote it."));
			Beat.CheckpointLocation = FVector(500.0, 900.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.4"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("Three Steps, Last Time"));
			Beat.Objective = FString(TEXT("Place the three lab steps in order, one last time."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Steps"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 lab steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("Portal, anchor, return. You could do it in your sleep by now."));
			Beat.CheckpointLocation = FVector(500.0, 900.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.5"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("The Last Check"));
			Beat.Objective = FString(TEXT("Hold the last check at the glass cage. Three seconds of quiet first."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Check"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("The last check. Three seconds of quiet first."));
			Beat.OnDone = FString(TEXT("Everything is as it should be. That is the worst part."));
			Beat.CheckpointLocation = FVector(1900.0, 900.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.6"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("Recording Three"));
			Beat.Objective = FString(TEXT("A recording, left by the portal. Take it."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Recording"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("A recording, left by the portal. Your voice, calm \u2014 the calmest it has ever been."));
			Beat.OnDone = FString(TEXT("Recording three is in your pocket. In the present, Josh will find it."));
			Beat.CheckpointLocation = FVector(1200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV4B.7"));
			Beat.ChapterId = FName(TEXT("RV4"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 19."));
			Beat.Trigger = FName(TEXT("TRG_RV4_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 19."));
			Beat.OnDone = FString(TEXT("RV4 complete. Back to chapter 19 on L_Miami1989."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV5"));
		Chapter.Name = FString(TEXT("The Crackdown"));
		Chapter.Map = FName(TEXT("L_Rivers_Office"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("16"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv5_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv5_complete"));
		Chapter.ReturnChapter = FName(TEXT("16"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Campus"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.1"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("The Office, Under Curfew"));
			Beat.Objective = FString(TEXT("The office, in S4. Walk to the desk."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("S4. The curfew is in force. The city is quiet in the wrong way."));
			Beat.OnDone = FString(TEXT("The desk. The crackdown orders, waiting to be signed."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.2"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("The Wall Map, Again"));
			Beat.Objective = FString(TEXT("Timeline Sight: the wall map of Lakemont, marked up again."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Wall"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The wall map, marked up again \u2014 the crackdown districts, circled in red."));
			Beat.OnDone = FString(TEXT("The map is a list of what you are about to do. It does not argue with you."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.3"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("Sign the Crackdown"));
			Beat.Objective = FString(TEXT("Sign the crackdown orders \u2014 or delay them one more night."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Crackdown"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The crackdown orders. One signature, and the curfew becomes a sweep."));
			Beat.OnDone = FString(TEXT("Signed, or delayed. The orders are still on the desk \u2014 but you know which one you did."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.4"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("The Order It Needs"));
			Beat.Objective = FString(TEXT("Pick the order the crackdown runs on."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Order"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the order (D.pick). One of them is the one the crackdown runs on."));
			Beat.OnDone = FString(TEXT("The order is set. The units know it. The city does not."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.5"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("The Broadcast, Again"));
			Beat.Objective = FString(TEXT("Hold the broadcast in the boardroom. Three seconds of quiet first."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Broadcast"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("The broadcast. Three seconds of quiet first."));
			Beat.OnDone = FString(TEXT("Curfew, sweep, silence. You said it like a weather report."));
			Beat.CheckpointLocation = FVector(-1700.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.6"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("The Orders, On the Wall"));
			Beat.Objective = FString(TEXT("Timeline Sight: the ruling, on the wall \u2014 signed, or refused."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Ruling"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The ruling, on the wall \u2014 the one you signed, or refused to sign."));
			Beat.OnDone = FString(TEXT("Signed or not, it is up there now. The wall remembers what you did with it."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("rivers_signed_ruling")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.7"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("Recording Four"));
			Beat.Objective = FString(TEXT("A recording, left on the desk. Take it."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Recording"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("A recording, left on the desk. Your voice, flat \u2014 the flattest it has ever been."));
			Beat.OnDone = FString(TEXT("Recording four is in your pocket. In the present, Josh will find it."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV5B.8"));
			Beat.ChapterId = FName(TEXT("RV5"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 16."));
			Beat.Trigger = FName(TEXT("TRG_RV5_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 16."));
			Beat.OnDone = FString(TEXT("RV5 complete. Back to chapter 16 on L_Josh_Campus."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV6"));
		Chapter.Name = FString(TEXT("The Last Order"));
		Chapter.Map = FName(TEXT("L_Rivers_Office"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("17"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv6_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv6_complete"));
		Chapter.ReturnChapter = FName(TEXT("17"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_Campus"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.1"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("The Office, After the Jump"));
			Beat.Objective = FString(TEXT("The office, in S4. Walk to the desk."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("S4. The portal jump happened. The lab is empty, and the city is still yours."));
			Beat.OnDone = FString(TEXT("The desk. The Squad's orders, waiting for a last decision."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.2"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("The Wall Map, One More Time"));
			Beat.Objective = FString(TEXT("Timeline Sight: the wall map of Lakemont, marked up one more time."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Wall"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The wall map, marked up one more time \u2014 the crackdown districts, circled in red."));
			Beat.OnDone = FString(TEXT("The map is a list of what you already did. It does not argue with you."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.3"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("Disband the Squad"));
			Beat.Objective = FString(TEXT("Disband the Squad \u2014 or keep them on the streets."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Disband"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The Squad. Disband them, and they go home. Keep them, and the streets stay quiet."));
			Beat.OnDone = FString(TEXT("Disbanded, or kept. Either way, you said it out loud."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.4"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("The Posts"));
			Beat.Objective = FString(TEXT("Match each remaining unit to its post. Link them."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Posts"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each unit to its post (D.link)."));
			Beat.OnDone = FString(TEXT("Three units, three posts. The Squad has a shape, even now."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.5"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("Tell Them the Truth"));
			Beat.Objective = FString(TEXT("Tell the city the truth about the wall \u2014 or keep the lie."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Truth"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The broadcast. Tell them the truth, and the city hears it. Keep the lie, and it believes what it always believed."));
			Beat.OnDone = FString(TEXT("Told, or kept. The broadcast went out either way."));
			Beat.CheckpointLocation = FVector(-1700.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.6"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("The Crackdown, On the Wall"));
			Beat.Objective = FString(TEXT("Timeline Sight: the crackdown order, on the wall \u2014 signed, or delayed."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Crackdown"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The crackdown order, on the wall \u2014 the one you signed, or delayed."));
			Beat.OnDone = FString(TEXT("Signed or not, it is up there now. The wall remembers what you did with it."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("rivers_signed_crackdown")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.7"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("Recording Five"));
			Beat.Objective = FString(TEXT("A recording, left on the desk. Take it."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Recording"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("A recording, left on the desk. Your voice, quiet \u2014 the quietest it has ever been."));
			Beat.OnDone = FString(TEXT("Recording five is in your pocket. In the present, Josh will find it."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV6B.8"));
			Beat.ChapterId = FName(TEXT("RV6"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 17."));
			Beat.Trigger = FName(TEXT("TRG_RV6_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 17."));
			Beat.OnDone = FString(TEXT("RV6 complete. Back to chapter 17 on L_Josh_Campus."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHubChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("RV7"));
		Chapter.Name = FString(TEXT("The Ledger"));
		Chapter.Map = FName(TEXT("L_Rivers_Office"));
		Chapter.EntryState = ETimelineState::S4;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.bIsRivers = true;
		Chapter.UnlockChapter = FName(TEXT("18"));
		Chapter.OpenFlag = FName(TEXT("rivers_rv7_open"));
		Chapter.CompleteFlag = FName(TEXT("rivers_rv7_complete"));
		Chapter.ReturnChapter = FName(TEXT("18"));
		Chapter.ReturnMap = FName(TEXT("L_Miami1989"));
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.1"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("The Office, Before Miami"));
			Beat.Objective = FString(TEXT("The office, in S4. Walk to the desk."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("S4. Miami is next. The ledger is still on the desk, and the city is still yours."));
			Beat.OnDone = FString(TEXT("The desk. The ledger, waiting for a last decision."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.2"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("The Wall Map, Last Time"));
			Beat.Objective = FString(TEXT("Timeline Sight: the wall map of Lakemont, marked up one last time."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Wall"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The wall map, marked up one last time \u2014 the crackdown districts, circled in red."));
			Beat.OnDone = FString(TEXT("The map is a list of what you already did. It does not argue with you."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.3"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("Burn the Files"));
			Beat.Objective = FString(TEXT("Burn the files \u2014 or keep the ledger."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Files"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The files. Burn them, and the names are ash. Keep the ledger, and the names stay on paper."));
			Beat.OnDone = FString(TEXT("Burned, or kept. Either way, you said it out loud."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.4"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("The Names"));
			Beat.Objective = FString(TEXT("Pick the file that must not survive."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Names"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the file (D.pick). One of them is the one that must not survive."));
			Beat.OnDone = FString(TEXT("The roster is set aside. The names are the file that matters."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.5"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("The Window, One Last Time"));
			Beat.Objective = FString(TEXT("Hold at the window. Three seconds of quiet first."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Window"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("The window. Three seconds of quiet first."));
			Beat.OnDone = FString(TEXT("The city below, quiet in the wrong way. You look at it like a man seeing his own house for the last time."));
			Beat.CheckpointLocation = FVector(-1000.0, 600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.6"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("The Squad, On the Wall"));
			Beat.Objective = FString(TEXT("Timeline Sight: the Squad, on the wall \u2014 disbanded, or kept."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Squad"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The Squad, on the wall \u2014 the ones you disbanded, or kept."));
			Beat.OnDone = FString(TEXT("Disbanded or not, they are up there now. The wall remembers what you did with them."));
			Beat.CheckpointLocation = FVector(1200.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("rivers_disbanded_squad")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.7"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("Recording Six"));
			Beat.Objective = FString(TEXT("A recording, left on the desk. Take it."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Recording"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("A recording, left on the desk. Your voice, steady \u2014 the steadiest it has ever been."));
			Beat.OnDone = FString(TEXT("Recording six is in your pocket. In the present, Josh will find it."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHubBeatSpec Beat;
			Beat.BeatId = FName(TEXT("RV7B.8"));
			Beat.ChapterId = FName(TEXT("RV7"));
			Beat.Name = FString(TEXT("Back to Josh"));
			Beat.Objective = FString(TEXT("Return to the present \u2014 chapter 18."));
			Beat.Trigger = FName(TEXT("TRG_RV7_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The memory ends here. Back to Josh, chapter 18."));
			Beat.OnDone = FString(TEXT("RV7 complete. Back to chapter 18 on L_Miami1989."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	return Chapters;
}

TArray<FEchoHubChoiceEffect> FEchoHubData::BuildChoiceEffects()
{
	TArray<FEchoHubChoiceEffect> Effects;
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J07.3a"));
		Choice.Tag = FName(TEXT("lie_neighbour"));
		Choice.Flag = FName(TEXT("lied_neighbour"));
		Choice.Followup = FString(TEXT("The neighbour goes back inside. The street flickers behind her."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J07.3a"));
		Choice.Tag = FName(TEXT("tell_neighbour"));
		Choice.Flag = FName(TEXT("told_neighbour_truth"));
		Choice.Followup = FString(TEXT("She thinks you need sleep. The world changed anyway."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J07.4a"));
		Choice.Tag = FName(TEXT("lie"));
		Choice.Flag = FName(TEXT("lied_survivor"));
		Choice.Followup = FString(TEXT("The man steps out into the street. You hope the lie holds."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J07.4a"));
		Choice.Tag = FName(TEXT("tell_truth"));
		Choice.Flag = FName(TEXT("told_survivor_truth"));
		Choice.Followup = FString(TEXT("The man stays in the doorway. He believes you, because you did not lie to him."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J07.5a"));
		Choice.Tag = FName(TEXT("knock"));
		Choice.Flag = FName(TEXT("knocked_neighbour_door"));
		Choice.Followup = FString(TEXT("The neighbour presses her hand to the door. She believes you, because you answered."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J07.5a"));
		Choice.Tag = FName(TEXT("pass_by"));
		Choice.Flag = FName(TEXT("passed_neighbour_door"));
		Choice.Followup = FString(TEXT("The knock fades down the street. She keeps looking alone."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J08.5a"));
		Choice.Tag = FName(TEXT("stay_cold"));
		Choice.Flag = FName(TEXT("stayed_cold_squad"));
		Choice.Followup = FString(TEXT("Silence. The leader files it away, and the flash stays yours alone."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J08.5a"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("told_squad_flash"));
		Choice.Followup = FString(TEXT("The leader carries it. The Squad never forgets what one of its own said."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J08.6a"));
		Choice.Tag = FName(TEXT("ask_hands"));
		Choice.Flag = FName(TEXT("asked_rivers_hands"));
		Choice.Followup = FString(TEXT("The leader does not look at you. What hands do. What they have always done."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J08.6a"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = FName(TEXT("stayed_silent_rivers"));
		Choice.Followup = FString(TEXT("The leader nods, once. Silence is an answer too, in this unit."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.1a"));
		Choice.Tag = FName(TEXT("back_charlie"));
		Choice.Flag = FName(TEXT("backed_charlie_ch9"));
		Choice.Followup = FString(TEXT("Charlie remembers you laughed. Dylan remembers it too."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.1a"));
		Choice.Tag = FName(TEXT("side_dylan"));
		Choice.Flag = FName(TEXT("sided_dylan_ch9"));
		Choice.Followup = FString(TEXT("Dylan remembers you stood with him. Charlie remembers it too."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.4a"));
		Choice.Tag = FName(TEXT("keep_it"));
		Choice.Flag = FName(TEXT("kept_old_history"));
		Choice.Followup = FString(TEXT("Ava closes the book, unconvinced. She will ask again."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.4a"));
		Choice.Tag = FName(TEXT("tell_history"));
		Choice.Flag = FName(TEXT("told_ava_old_history"));
		Choice.Followup = FString(TEXT("Ava stares at the page. The book is wrong, or the world is."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.4b"));
		Choice.Tag = FName(TEXT("keep_radio"));
		Choice.Flag = FName(TEXT("kept_radio_quiet"));
		Choice.Followup = FString(TEXT("Charlie watches you turn the dial. You heard something, and he saw your face."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.4b"));
		Choice.Tag = FName(TEXT("tell_radio"));
		Choice.Flag = FName(TEXT("told_radio_broadcast"));
		Choice.Followup = FString(TEXT("Charlie stares at the radio. The radio is wrong, or the world is."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.4c"));
		Choice.Tag = FName(TEXT("fear_river"));
		Choice.Flag = FName(TEXT("feared_river_trap"));
		Choice.Followup = FString(TEXT("Charlie watches the river, and does not trust it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J09.4c"));
		Choice.Tag = FName(TEXT("trust_river"));
		Choice.Flag = FName(TEXT("trusted_river"));
		Choice.Followup = FString(TEXT("Charlie nods at the water. The river is ours now."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J10.8a"));
		Choice.Tag = FName(TEXT("help_medic"));
		Choice.Flag = FName(TEXT("helped_medic_driver"));
		Choice.Followup = FString(TEXT("Your hands are where the medic put them. The driver is still breathing."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J10.8a"));
		Choice.Tag = FName(TEXT("stay_rivers"));
		Choice.Flag = FName(TEXT("stayed_with_rivers"));
		Choice.Followup = FString(TEXT("Rivers first. The driver is strong, and the medic knows it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J10.8b"));
		Choice.Tag = FName(TEXT("ask_name"));
		Choice.Flag = FName(TEXT("asked_driver_name"));
		Choice.Followup = FString(TEXT("The medic does not look up. Vic. His name is Vic. Remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J10.8b"));
		Choice.Tag = FName(TEXT("let_stranger"));
		Choice.Flag = FName(TEXT("let_driver_stranger"));
		Choice.Followup = FString(TEXT("The medic nods. Then he is just the driver. That is easier, and it is not."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.2b"));
		Choice.Tag = FName(TEXT("let_ava_mark"));
		Choice.Flag = FName(TEXT("ava_marked_map"));
		Choice.Followup = FString(TEXT("Ava's marks are on the plan now. The map remembers her hand."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.2b"));
		Choice.Tag = FName(TEXT("mark_it_yourself"));
		Choice.Flag = FName(TEXT("josh_marked_map"));
		Choice.Followup = FString(TEXT("Your marks are on the plan. Ava lets you have this one."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.2c"));
		Choice.Tag = FName(TEXT("name_spot"));
		Choice.Flag = FName(TEXT("named_weak_spot"));
		Choice.Followup = FString(TEXT("Ava nods. A named weak spot is a strong spot."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.2c"));
		Choice.Tag = FName(TEXT("trust_plan"));
		Choice.Flag = FName(TEXT("trusted_plan_blind"));
		Choice.Followup = FString(TEXT("Ava folds the map. She trusts you more than the map."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.3"));
		Choice.Tag = FName(TEXT("far_first"));
		Choice.Flag = FName(TEXT("distraction_far_first"));
		Choice.Followup = FString(TEXT("The F.A.R. backs the march. The crowd will be thousands."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.3"));
		Choice.Tag = FName(TEXT("protest_now"));
		Choice.Flag = FName(TEXT("distraction_protest_now"));
		Choice.Followup = FString(TEXT("The protest is the distraction. Small, but loud."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.3a"));
		Choice.Tag = FName(TEXT("ava_carries"));
		Choice.Flag = FName(TEXT("carried_list_ava"));
		Choice.Followup = FString(TEXT("The list is in Ava's pocket. She never loses anything."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.3a"));
		Choice.Tag = FName(TEXT("charlie_carries"));
		Choice.Flag = FName(TEXT("carried_list_charlie"));
		Choice.Followup = FString(TEXT("The list is in Charlie's pocket. Jokes are how he carries things."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.3b"));
		Choice.Tag = FName(TEXT("roof_route"));
		Choice.Flag = FName(TEXT("chose_roof_route"));
		Choice.Followup = FString(TEXT("The roofs it is. Charlie grins. The plan goes over, not under."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J11.3b"));
		Choice.Tag = FName(TEXT("sewer_route"));
		Choice.Flag = FName(TEXT("chose_sewer_route"));
		Choice.Followup = FString(TEXT("The sewers it is. Charlie notes, for the record, that he warned you."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.1a"));
		Choice.Tag = FName(TEXT("ask_more"));
		Choice.Flag = FName(TEXT("dylan_opened_up"));
		Choice.Followup = FString(TEXT("Dylan almost told you. In Miami, he will finish the sentence."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.1a"));
		Choice.Tag = FName(TEXT("save_it"));
		Choice.Flag = FName(TEXT("dylan_saved_it"));
		Choice.Followup = FString(TEXT("Dylan holds onto the word 'after'. In Miami, after arrives."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3a"));
		Choice.Tag = FName(TEXT("keep_quiet"));
		Choice.Flag = FName(TEXT("kept_rig_quiet"));
		Choice.Followup = FString(TEXT("The rig stays your secret. For now."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3a"));
		Choice.Tag = FName(TEXT("tell_rig"));
		Choice.Flag = FName(TEXT("told_leader_rig"));
		Choice.Followup = FString(TEXT("The leader knows about the rig now. The war changed shape."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3b"));
		Choice.Tag = FName(TEXT("swear_ava"));
		Choice.Flag = FName(TEXT("swore_on_ava"));
		Choice.Followup = FString(TEXT("You swore on a person, not a plan. That counts for more."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3b"));
		Choice.Tag = FName(TEXT("swear_plan"));
		Choice.Flag = FName(TEXT("swore_on_plan"));
		Choice.Followup = FString(TEXT("The plan is all we have. The leader lets it stand."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3c"));
		Choice.Tag = FName(TEXT("kill_light"));
		Choice.Flag = FName(TEXT("killed_warehouse_light"));
		Choice.Followup = FString(TEXT("The leader pulls the chain. Dark it is. The snow will hide the rest."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3c"));
		Choice.Tag = FName(TEXT("leave_light"));
		Choice.Flag = FName(TEXT("left_warehouse_light"));
		Choice.Followup = FString(TEXT("The leader smiles, tired. Then we are a lighthouse. Let them come."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3d"));
		Choice.Tag = FName(TEXT("let_stop"));
		Choice.Flag = FName(TEXT("let_clock_stop"));
		Choice.Followup = FString(TEXT("The ferry leaves when it leaves. No one will know."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J12.3d"));
		Choice.Tag = FName(TEXT("wind_clock"));
		Choice.Flag = FName(TEXT("wound_clock_forward"));
		Choice.Followup = FString(TEXT("The ferry leaves on time. The people know when to come."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.1b"));
		Choice.Tag = FName(TEXT("ask_name"));
		Choice.Flag = FName(TEXT("soldier_named"));
		Choice.Followup = FString(TEXT("Marek. The memorial will need it, and now it has it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.1b"));
		Choice.Tag = FName(TEXT("save_breath"));
		Choice.Flag = FName(TEXT("soldier_unnamed"));
		Choice.Followup = FString(TEXT("He rests. Somebody will remember anyway \u2014 that is what the crew is for."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.2a"));
		Choice.Tag = FName(TEXT("confide"));
		Choice.Flag = FName(TEXT("dylan_smoke_confided"));
		Choice.Followup = FString(TEXT("Dylan carries what you said in the smoke. It is his now too."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.2a"));
		Choice.Tag = FName(TEXT("stay_quiet"));
		Choice.Flag = FName(TEXT("dylan_smoke_silent"));
		Choice.Followup = FString(TEXT("After. Dylan holds onto the word, and the smoke, and the plan."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3"));
		Choice.Tag = FName(TEXT("dylan"));
		Choice.Flag = FName(TEXT("knife_standoff_survived"));
		Choice.Followup = FString(TEXT("Dylan vouches for you. The knife lowers."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3"));
		Choice.Tag = FName(TEXT("the_plan"));
		Choice.Flag = FName(TEXT("knife_standoff_survived"));
		Choice.Followup = FString(TEXT("The knife lowers. The plan is on."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3"));
		Choice.Tag = FName(TEXT("the_truth"));
		Choice.Flag = FName(TEXT("knife_standoff_survived"));
		Choice.Followup = FString(TEXT("The knife lowers. He believes you \u2014 for now."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3b"));
		Choice.Tag = FName(TEXT("give_yours"));
		Choice.Flag = FName(TEXT("josh_named_first"));
		Choice.Followup = FString(TEXT("Josh. The leader has your name now, and the plan has two people in it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3b"));
		Choice.Tag = FName(TEXT("hold_back"));
		Choice.Flag = FName(TEXT("josh_held_name"));
		Choice.Followup = FString(TEXT("Names are earned here. Yours stays yours, for now."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3c"));
		Choice.Tag = FName(TEXT("keep_watch"));
		Choice.Flag = FName(TEXT("kept_watch_coffee"));
		Choice.Followup = FString(TEXT("Charlie nods, and drinks alone. Then I owe you a warm night, Josh."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13.3c"));
		Choice.Tag = FName(TEXT("share_coffee"));
		Choice.Flag = FName(TEXT("shared_guard_coffee"));
		Choice.Followup = FString(TEXT("Charlie pours, careful. To the wall, then. And to not freezing."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.1b"));
		Choice.Tag = FName(TEXT("trust_ava"));
		Choice.Flag = FName(TEXT("trusted_ava_wires"));
		Choice.Followup = FString(TEXT("Ava rewired it in half the time. Now it holds."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.1b"));
		Choice.Tag = FName(TEXT("trust_charlie"));
		Choice.Flag = FName(TEXT("trusted_charlie_wires"));
		Choice.Followup = FString(TEXT("Charlie's wires hold. Mostly."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2a"));
		Choice.Tag = FName(TEXT("dont_wait"));
		Choice.Flag = FName(TEXT("said_dont_wait"));
		Choice.Followup = FString(TEXT("Do not wait up. The rig hums, and the past waits."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2a"));
		Choice.Tag = FName(TEXT("promise_return"));
		Choice.Flag = FName(TEXT("promised_to_return"));
		Choice.Followup = FString(TEXT("You promised. Ava holds you to it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2b"));
		Choice.Tag = FName(TEXT("for_her"));
		Choice.Flag = FName(TEXT("saved_bell_for_her"));
		Choice.Followup = FString(TEXT("Ava holds the wire a moment longer. It was worth it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2b"));
		Choice.Tag = FName(TEXT("for_war"));
		Choice.Flag = FName(TEXT("saved_bell_for_war"));
		Choice.Followup = FString(TEXT("Ava nods, slowly. A weapon, not a voice."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2c"));
		Choice.Tag = FName(TEXT("light_dark"));
		Choice.Flag = FName(TEXT("kept_light_dark"));
		Choice.Followup = FString(TEXT("Dylan looks at the dark beyond the lamp."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2c"));
		Choice.Tag = FName(TEXT("light_point"));
		Choice.Flag = FName(TEXT("told_dylan_light"));
		Choice.Followup = FString(TEXT("Dylan smiles at the lamp. A promise, kept lit."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2d"));
		Choice.Tag = FName(TEXT("sky_everyone"));
		Choice.Flag = FName(TEXT("told_charlie_sky"));
		Choice.Followup = FString(TEXT("Charlie looks up. The sky, for everyone."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2d"));
		Choice.Tag = FName(TEXT("squad_flies"));
		Choice.Flag = FName(TEXT("admitted_squad_flies"));
		Choice.Followup = FString(TEXT("Charlie stops sketching. Wings, for both sides."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2e"));
		Choice.Tag = FName(TEXT("let_keep"));
		Choice.Flag = FName(TEXT("let_squad_keep_ledger"));
		Choice.Followup = FString(TEXT("Charlie looks away. The dead stay uncounted."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13B.2e"));
		Choice.Tag = FName(TEXT("promise_count"));
		Choice.Flag = FName(TEXT("promised_count_dead"));
		Choice.Followup = FString(TEXT("Charlie breathes out. The names stay counted."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3a"));
		Choice.Tag = FName(TEXT("fly_alone"));
		Choice.Flag = FName(TEXT("let_her_fly_alone"));
		Choice.Followup = FString(TEXT("Ava looks at the sky. Alone, and crossed."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3a"));
		Choice.Tag = FName(TEXT("fly_with"));
		Choice.Flag = FName(TEXT("would_fly_with_her"));
		Choice.Followup = FString(TEXT("Ava smiles. A crew crosses together."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3b"));
		Choice.Tag = FName(TEXT("no_need"));
		Choice.Flag = FName(TEXT("told_dylan_no_need"));
		Choice.Followup = FString(TEXT("Dylan looks down. Saved nothing, only watched."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3b"));
		Choice.Tag = FName(TEXT("step_point"));
		Choice.Flag = FName(TEXT("told_dylan_step"));
		Choice.Followup = FString(TEXT("Dylan grins. The step was everything."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3c"));
		Choice.Tag = FName(TEXT("refuse_scrip"));
		Choice.Flag = FName(TEXT("refused_scrip"));
		Choice.Followup = FString(TEXT("The leader pockets it again. The safe house eats anyway."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3c"));
		Choice.Tag = FName(TEXT("take_scrip"));
		Choice.Flag = FName(TEXT("took_scrip"));
		Choice.Followup = FString(TEXT("The leader presses it into your hand. Spend it on staying alive."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3d"));
		Choice.Tag = FName(TEXT("set_far"));
		Choice.Flag = FName(TEXT("set_far_type"));
		Choice.Followup = FString(TEXT("Dylan folds the proof. The town reads ours."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3d"));
		Choice.Tag = FName(TEXT("set_squad"));
		Choice.Flag = FName(TEXT("set_squad_type"));
		Choice.Followup = FString(TEXT("Dylan nods, slowly. Hidden in their words."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3e"));
		Choice.Tag = FName(TEXT("leave_ice"));
		Choice.Flag = FName(TEXT("left_ice_keeper"));
		Choice.Followup = FString(TEXT("Charlie nods. The keeper keeps the cold."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J13C.3e"));
		Choice.Tag = FName(TEXT("take_ice"));
		Choice.Flag = FName(TEXT("took_ice_short_keeper"));
		Choice.Followup = FString(TEXT("Charlie looks at his hands. The keeper is short."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J14.1a"));
		Choice.Tag = FName(TEXT("hold_line"));
		Choice.Flag = FName(TEXT("told_marcher_hold"));
		Choice.Followup = FString(TEXT("The crowd holds the line. You go under."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J14.1a"));
		Choice.Tag = FName(TEXT("tell_plan"));
		Choice.Flag = FName(TEXT("told_marcher_plan"));
		Choice.Followup = FString(TEXT("The marcher carries the plan up top. You carry it under."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J14.4a"));
		Choice.Tag = FName(TEXT("go_now"));
		Choice.Flag = FName(TEXT("went_now"));
		Choice.Followup = FString(TEXT("A minute is all you need, if you move like you mean it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J14.4a"));
		Choice.Tag = FName(TEXT("wait_patrol"));
		Choice.Flag = FName(TEXT("waited_patrol"));
		Choice.Followup = FString(TEXT("The patrol passes. Then you walk in like you belong."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J14.4b"));
		Choice.Tag = FName(TEXT("go_first"));
		Choice.Flag = FName(TEXT("went_first_manhole"));
		Choice.Followup = FString(TEXT("Dylan grips your shoulder. Then go. We are right behind you."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J14.4b"));
		Choice.Tag = FName(TEXT("send_charlie"));
		Choice.Flag = FName(TEXT("sent_charlie_first"));
		Choice.Followup = FString(TEXT("Charlie grins, and drops in. Quieter. Remember you said that."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J15.2a"));
		Choice.Tag = FName(TEXT("east_hall"));
		Choice.Flag = FName(TEXT("chose_east_hall"));
		Choice.Followup = FString(TEXT("East hall. Two guards. Ava walks you through."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J15.2a"));
		Choice.Tag = FName(TEXT("west_hall"));
		Choice.Flag = FName(TEXT("chose_west_hall"));
		Choice.Followup = FString(TEXT("West hall. One camera, and Ava owns it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J16.1b"));
		Choice.Tag = FName(TEXT("keep_echo"));
		Choice.Flag = FName(TEXT("ava_echo_kept"));
		Choice.Followup = FString(TEXT("Her voice, kept. The reset world still hears it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J16.1b"));
		Choice.Tag = FName(TEXT("let_go"));
		Choice.Flag = FName(TEXT("ava_echo_let_go"));
		Choice.Followup = FString(TEXT("Once was enough. The hall is quiet, and that is the answer."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J16.2a"));
		Choice.Tag = FName(TEXT("hum_along"));
		Choice.Flag = FName(TEXT("charlie_hummed"));
		Choice.Followup = FString(TEXT("The elevator music, hummed by two. The crew is still laughing."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J16.2a"));
		Choice.Tag = FName(TEXT("stay_quiet"));
		Choice.Flag = FName(TEXT("charlie_silent"));
		Choice.Followup = FString(TEXT("Charlie hums for both of you. Quietly. That counts."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J16.3a"));
		Choice.Tag = FName(TEXT("joke"));
		Choice.Flag = FName(TEXT("charlie_stairs_joke"));
		Choice.Followup = FString(TEXT("The laugh is saved for later. The stairs are climbed now."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J16.3a"));
		Choice.Tag = FName(TEXT("quiet"));
		Choice.Flag = FName(TEXT("charlie_stairs_quiet"));
		Choice.Followup = FString(TEXT("Breathe. The lab is one floor up."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J17.1b"));
		Choice.Tag = FName(TEXT("accept"));
		Choice.Flag = FName(TEXT("accepted_rivers_apology"));
		Choice.Followup = FString(TEXT("He heard you. The apology landed, and the lab is quieter for it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J17.1b"));
		Choice.Tag = FName(TEXT("refuse"));
		Choice.Flag = FName(TEXT("refused_rivers_apology"));
		Choice.Followup = FString(TEXT("He nods. Sorry does not bring anyone back, and he knows it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J17.2b"));
		Choice.Tag = FName(TEXT("keep_date"));
		Choice.Flag = FName(TEXT("kept_date_quiet"));
		Choice.Followup = FString(TEXT("Dylan watches you, and says nothing back. The portal hums, and waits."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J17.2b"));
		Choice.Tag = FName(TEXT("tell_date"));
		Choice.Flag = FName(TEXT("told_dylan_date_wrong"));
		Choice.Followup = FString(TEXT("Dylan stares at the dial. Then we jump into the wrong year together."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J17.3a"));
		Choice.Tag = FName(TEXT("push_him_in"));
		Choice.Flag = FName(TEXT("pushed_charlie_portal"));
		Choice.Followup = FString(TEXT("Charlie goes through laughing. You are right behind him."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J17.3a"));
		Choice.Tag = FName(TEXT("wait_for_him"));
		Choice.Flag = FName(TEXT("waited_charlie_portal"));
		Choice.Followup = FString(TEXT("Charlie steps through on his own. That matters."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J18.3a"));
		Choice.Tag = FName(TEXT("ask_her"));
		Choice.Flag = FName(TEXT("asked_cashier"));
		Choice.Followup = FString(TEXT("Three boys bought clothes. That is all she knows."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J18.3a"));
		Choice.Tag = FName(TEXT("leave_her"));
		Choice.Flag = FName(TEXT("left_cashier"));
		Choice.Followup = FString(TEXT("Her shop, her quiet. You leave both alone."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J18.3b"));
		Choice.Tag = FName(TEXT("keep_cash"));
		Choice.Flag = FName(TEXT("kept_tip_cash"));
		Choice.Followup = FString(TEXT("The jar was empty when she looked. That is all she knows."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J18.3b"));
		Choice.Tag = FName(TEXT("return_cash"));
		Choice.Flag = FName(TEXT("returned_tip_cash"));
		Choice.Followup = FString(TEXT("You put it back. Maybe you three are not the trouble she thought."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J18.3c"));
		Choice.Tag = FName(TEXT("lamp_dark"));
		Choice.Flag = FName(TEXT("told_daughter_lamp_dark"));
		Choice.Followup = FString(TEXT("Charlie goes quiet. The log is a lie she kept anyway."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J18.3c"));
		Choice.Tag = FName(TEXT("lamp_lit"));
		Choice.Flag = FName(TEXT("told_daughter_lamp_lit"));
		Choice.Followup = FString(TEXT("Charlie smiles. The lamp was lit."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J19.1a"));
		Choice.Tag = FName(TEXT("ask_lockers"));
		Choice.Flag = FName(TEXT("asked_locker_kid"));
		Choice.Followup = FString(TEXT("The kid by the lockers knows everybody. Start there."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J19.1a"));
		Choice.Tag = FName(TEXT("ask_teacher"));
		Choice.Flag = FName(TEXT("asked_teacher"));
		Choice.Followup = FString(TEXT("The teacher has taught Rivers since he was eleven. She will know."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J19.2a"));
		Choice.Tag = FName(TEXT("answer_doubt"));
		Choice.Flag = FName(TEXT("dylan_doubt_answered"));
		Choice.Followup = FString(TEXT("We are not them. Dylan goes into the library knowing why."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J19.2a"));
		Choice.Tag = FName(TEXT("leave_doubt"));
		Choice.Flag = FName(TEXT("dylan_doubt_unanswered"));
		Choice.Followup = FString(TEXT("The doubt walks with him down the hall."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J9B.2a"));
		Choice.Tag = FName(TEXT("promise_medicine"));
		Choice.Flag = FName(TEXT("guide_promised_medicine"));
		Choice.Followup = FString(TEXT("Medicine, not promises. The guide remembers what you offered."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J9B.2a"));
		Choice.Tag = FName(TEXT("promise_passage"));
		Choice.Flag = FName(TEXT("guide_promised_passage"));
		Choice.Followup = FString(TEXT("Passage. The guide will hold you to it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J9B.3a"));
		Choice.Tag = FName(TEXT("leave_letter"));
		Choice.Flag = FName(TEXT("left_survivor_letter"));
		Choice.Followup = FString(TEXT("The letter stays with its writer. Some letters are better lost."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J9B.3a"));
		Choice.Tag = FName(TEXT("take_letter"));
		Choice.Flag = FName(TEXT("took_survivor_letter"));
		Choice.Followup = FString(TEXT("The letter is in your pocket. Across the district, someone is waiting for it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J9B.3b"));
		Choice.Tag = FName(TEXT("carry_list"));
		Choice.Flag = FName(TEXT("carried_shelter_list"));
		Choice.Followup = FString(TEXT("The survivor presses the list into your hand. They will know the handwriting."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("J9B.3b"));
		Choice.Tag = FName(TEXT("leave_list"));
		Choice.Flag = FName(TEXT("left_shelter_list"));
		Choice.Followup = FString(TEXT("The survivor folds the list away again. Some lists are better carried by the people who wrote them."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("JE.1b"));
		Choice.Tag = FName(TEXT("say_school"));
		Choice.Flag = FName(TEXT("told_mom_school"));
		Choice.Followup = FString(TEXT("School. That is what you always say, and it is what she believes."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("JE.1b"));
		Choice.Tag = FName(TEXT("tell_truth"));
		Choice.Flag = FName(TEXT("told_mom_truth"));
		Choice.Followup = FString(TEXT("Mom holds your face. She can take it. She has taken worse."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV1B.3"));
		Choice.Tag = FName(TEXT("give_order"));
		Choice.Flag = FName(TEXT("rivers_order_given"));
		Choice.Followup = FString(TEXT("The Squad is founded. In chapter 12, you will sign what it becomes."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV1B.3"));
		Choice.Tag = FName(TEXT("hold_order"));
		Choice.Flag = FName(TEXT("rivers_order_held"));
		Choice.Followup = FString(TEXT("The order stays unsaid \u2014 for tonight. The Squad is not founded yet."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV2B.2"));
		Choice.Tag = FName(TEXT("refuse"));
		Choice.Flag = FName(TEXT("rivers_refused_ruling"));
		Choice.Followup = FString(TEXT("The ruling waits, unsigned. The wall stands anyway."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV2B.2"));
		Choice.Tag = FName(TEXT("sign"));
		Choice.Flag = FName(TEXT("rivers_signed_ruling"));
		Choice.Followup = FString(TEXT("The wall is law now. You tell yourself it is protection."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV3B.4"));
		Choice.Tag = FName(TEXT("go_in"));
		Choice.Flag = FName(TEXT("rivers_went_in"));
		Choice.Followup = FString(TEXT("You are in the house when it happens. The door is about to open."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV3B.4"));
		Choice.Tag = FName(TEXT("wait"));
		Choice.Flag = FName(TEXT("rivers_waited"));
		Choice.Followup = FString(TEXT("You wait in the garden. The ambush happens as planned."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV4B.3"));
		Choice.Tag = FName(TEXT("burn"));
		Choice.Flag = FName(TEXT("rivers_burned_letter"));
		Choice.Followup = FString(TEXT("The paper curls, and the words are gone. Some things are only for her."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV4B.3"));
		Choice.Tag = FName(TEXT("record"));
		Choice.Flag = FName(TEXT("rivers_recorded_message"));
		Choice.Followup = FString(TEXT("Your voice, calm. Whoever finds this will know what you were trying to do."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV5B.3"));
		Choice.Tag = FName(TEXT("delay_crackdown"));
		Choice.Flag = FName(TEXT("rivers_delayed_crackdown"));
		Choice.Followup = FString(TEXT("The crackdown waits one more night. The orders stay on the desk, unsigned."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV5B.3"));
		Choice.Tag = FName(TEXT("sign_crackdown"));
		Choice.Flag = FName(TEXT("rivers_signed_crackdown"));
		Choice.Followup = FString(TEXT("The crackdown is signed. In the epilogue, the city will remember who signed it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV6B.3"));
		Choice.Tag = FName(TEXT("disband"));
		Choice.Flag = FName(TEXT("rivers_disbanded_squad"));
		Choice.Followup = FString(TEXT("The Squad stops being a squad, and starts being people again."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV6B.3"));
		Choice.Tag = FName(TEXT("keep_squad"));
		Choice.Flag = FName(TEXT("rivers_kept_squad"));
		Choice.Followup = FString(TEXT("The streets stay quiet, because the Squad is on them."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV6B.5"));
		Choice.Tag = FName(TEXT("keep_lie"));
		Choice.Flag = FName(TEXT("rivers_kept_lie"));
		Choice.Followup = FString(TEXT("The broadcast says what it always says, and the city believes what it always believed."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV6B.5"));
		Choice.Tag = FName(TEXT("tell_truth"));
		Choice.Flag = FName(TEXT("rivers_told_truth"));
		Choice.Followup = FString(TEXT("The broadcast is honest, for once, and the city hears it."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV7B.3"));
		Choice.Tag = FName(TEXT("burn_files"));
		Choice.Flag = FName(TEXT("rivers_burned_files"));
		Choice.Followup = FString(TEXT("The files are ash. The names are gone, and so is the paper that held them."));
		Effects.Add(Choice);
	}
	{
		FEchoHubChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("RV7B.3"));
		Choice.Tag = FName(TEXT("keep_ledger"));
		Choice.Flag = FName(TEXT("rivers_kept_ledger"));
		Choice.Followup = FString(TEXT("The ledger stays on the desk. The names stay on paper, where you can find them."));
		Effects.Add(Choice);
	}
	return Effects;
}

TArray<FEchoHubBeatEffect> FEchoHubData::BuildBeatEffects()
{
	TArray<FEchoHubBeatEffect> Effects;
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("J08.9"));
		Effect.Flag = NAME_None;
		Effect.HeadacheCost = 25.0f;
		Effect.Note = FString(TEXT("The crossing costs you: headache +25. You collapse."));
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("J13B.2"));
		Effect.Flag = FName(TEXT("field_rig"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString(TEXT("TIME TRAVEL UNLOCKED: the field portal rig. Anchors A1-A4, A6-A11 open (D.jump in time_travel)."));
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("RV1B.6"));
		Effect.Flag = FName(TEXT("rivers_recording_1"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString();
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("RV2B.6"));
		Effect.Flag = FName(TEXT("rivers_recording_2"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString();
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("RV4B.6"));
		Effect.Flag = FName(TEXT("rivers_recording_3"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString();
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("RV5B.7"));
		Effect.Flag = FName(TEXT("rivers_recording_4"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString();
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("RV6B.7"));
		Effect.Flag = FName(TEXT("rivers_recording_5"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString();
		Effects.Add(Effect);
	}
	{
		FEchoHubBeatEffect Effect;
		Effect.BeatId = FName(TEXT("RV7B.7"));
		Effect.Flag = FName(TEXT("rivers_recording_6"));
		Effect.HeadacheCost = 0.0f;
		Effect.Note = FString();
		Effects.Add(Effect);
	}
	return Effects;
}

TArray<FEchoHubBeatNote> FEchoHubData::BuildBeatNotes()
{
	TArray<FEchoHubBeatNote> Notes;
	{
		FEchoHubBeatNote BeatNote;
		BeatNote.BeatId = FName(TEXT("J08.4"));
		BeatNote.Note = FString(TEXT("FLASH: shown, not played. The Khan scene is a Timeline Sight vision \u2014 there is no kill input, no choice, and it is never playable."));
		Notes.Add(BeatNote);
	}
	{
		FEchoHubBeatNote BeatNote;
		BeatNote.BeatId = FName(TEXT("J08.8"));
		BeatNote.Note = FString(TEXT("FIXED POINT: Isabella lives in this timeline now. The ambush is the point that saves her."));
		Notes.Add(BeatNote);
	}
	{
		FEchoHubBeatNote BeatNote;
		BeatNote.BeatId = FName(TEXT("J15.4"));
		BeatNote.Note = FString(TEXT("FIXED POINT: Ava's death is in the timeline now. It cannot be undone in this playthrough."));
		Notes.Add(BeatNote);
	}
	{
		FEchoHubBeatNote BeatNote;
		BeatNote.BeatId = FName(TEXT("J19.4"));
		BeatNote.Note = FString(TEXT("UNRESOLVED (design doc Q1): Hunter has not decided who fires the final shot. The beat ends on black."));
		Notes.Add(BeatNote);
	}
	return Notes;
}

TArray<FEchoEndingLensSpec> FEchoHubData::BuildEndingLenses()
{
	TArray<FEchoEndingLensSpec> Lenses;
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("known_face"));
		Lens.Title = FString(TEXT("The Known Face"));
		Lens.Summary = FString(TEXT("The Death Squad saw your face in the past, and the past remembers you."));
		Lens.Flag = FName(TEXT("squad_knows_josh"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("witness"));
		Lens.Title = FString(TEXT("The Witness"));
		Lens.Summary = FString(TEXT("You told the squad leader what the flash showed \u2014 a child \u2014 and the war never let you take it back."));
		Lens.Flag = FName(TEXT("told_squad_flash"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("remembered"));
		Lens.Title = FString(TEXT("The Remembered"));
		Lens.Summary = FString(TEXT("You saved three or more of history's dead \u2014 and history kept the receipt."));
		Lens.Flag = NAME_None;
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 3;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("family"));
		Lens.Title = FString(TEXT("The Family Saved"));
		Lens.Summary = FString(TEXT("A child lived in 1978 because you chose the child over the building."));
		Lens.Flag = FName(TEXT("saved_child_1978"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("named"));
		Lens.Title = FString(TEXT("The Named"));
		Lens.Summary = FString(TEXT("You learned a dying soldier's name in the warehouse, and the memorial lists it first."));
		Lens.Flag = FName(TEXT("soldier_named"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("trusted"));
		Lens.Title = FString(TEXT("The Trusted"));
		Lens.Summary = FString(TEXT("The FAR trusted you with everything \u2014 and you were worth it."));
		Lens.Flag = NAME_None;
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 6;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("ally"));
		Lens.Title = FString(TEXT("The Ally"));
		Lens.Summary = FString(TEXT("You did enough for the FAR that the wall came down with your name on it."));
		Lens.Flag = NAME_None;
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 3;
		Lens.MaxFarTrust = 5;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("erased"));
		Lens.Title = FString(TEXT("The Erased"));
		Lens.Summary = FString(TEXT("Five or more worlds were erased on your way here. You carry their names."));
		Lens.Flag = NAME_None;
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 5;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("caravan"));
		Lens.Title = FString(TEXT("The Supplies"));
		Lens.Summary = FString(TEXT("You took the caravan's supplies \u2014 or you let them pass. Either way, someone ate."));
		Lens.Flag = FName(TEXT("caravan_took_supplies"));
		Lens.AltFlag = FName(TEXT("caravan_let_pass"));
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("convoy"));
		Lens.Title = FString(TEXT("The Ambush"));
		Lens.Summary = FString(TEXT("The convoy went your way \u2014 ambush or sabotage, the Squad never saw it coming."));
		Lens.Flag = FName(TEXT("convoy_ambush"));
		Lens.AltFlag = FName(TEXT("convoy_sabotage"));
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("echo"));
		Lens.Title = FString(TEXT("The Echo"));
		Lens.Summary = FString(TEXT("You kept Ava's last words on the line, and the reset world still hears them."));
		Lens.Flag = FName(TEXT("ava_echo_kept"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("price"));
		Lens.Title = FString(TEXT("The Price"));
		Lens.Summary = FString(TEXT("You paid the sewer guide's price in medicine, not in promises \u2014 and the reset world kept the receipt."));
		Lens.Flag = FName(TEXT("guide_promised_medicine"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("plan"));
		Lens.Title = FString(TEXT("The Plan"));
		Lens.Summary = FString(TEXT("You told the marcher the plan, and the crowd carried it up top while you carried it under."));
		Lens.Flag = FName(TEXT("told_marcher_plan"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("doubt"));
		Lens.Title = FString(TEXT("The Doubt"));
		Lens.Summary = FString(TEXT("You answered Dylan's doubt in the library, and he went in knowing why."));
		Lens.Flag = FName(TEXT("dylan_doubt_answered"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("sworn"));
		Lens.Title = FString(TEXT("The Sworn"));
		Lens.Summary = FString(TEXT("You swore on Ava's name, not on the plan \u2014 and the reset world kept the promise."));
		Lens.Flag = FName(TEXT("swore_on_ava"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("returned"));
		Lens.Title = FString(TEXT("The Returned"));
		Lens.Summary = FString(TEXT("You put the tip-jar cash back. The shop kept its quiet, and you kept yours."));
		Lens.Flag = FName(TEXT("returned_tip_cash"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("kept"));
		Lens.Title = FString(TEXT("The Kept"));
		Lens.Summary = FString(TEXT("You told your mother school, and kept the truth. She believed you, and she knew."));
		Lens.Flag = FName(TEXT("told_mom_school"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("silence"));
		Lens.Title = FString(TEXT("The Silence"));
		Lens.Summary = FString(TEXT("You stayed silent about what Rivers' hands had done. The squad filed your silence with the rest."));
		Lens.Flag = FName(TEXT("stayed_silent_rivers"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("list"));
		Lens.Title = FString(TEXT("The List"));
		Lens.Summary = FString(TEXT("You left the shelter list with the survivors. Someone else carried it home."));
		Lens.Flag = FName(TEXT("left_shelter_list"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("blind"));
		Lens.Title = FString(TEXT("The Blind Trust"));
		Lens.Summary = FString(TEXT("You trusted the plan without naming its weak spot. The plan held. This time."));
		Lens.Flag = FName(TEXT("trusted_plan_blind"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("uncounted"));
		Lens.Title = FString(TEXT("The Uncounted"));
		Lens.Summary = FString(TEXT("You let the Squad keep the undertaker's ledger. The dead stayed uncounted."));
		Lens.Flag = FName(TEXT("let_squad_keep_ledger"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("cold"));
		Lens.Title = FString(TEXT("The Cold"));
		Lens.Summary = FString(TEXT("You took the ice for the safe house and left the keeper short. The safe house stayed cold, and so did the keeper's door."));
		Lens.Flag = FName(TEXT("took_ice_short_keeper"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("dark_lamp"));
		Lens.Title = FString(TEXT("The Dark Lamp"));
		Lens.Summary = FString(TEXT("You told the keeper's daughter the lamp was never lit. She stopped keeping the log."));
		Lens.Flag = FName(TEXT("told_daughter_lamp_dark"));
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = false;
		Lenses.Add(Lens);
	}
	{
		FEchoEndingLensSpec Lens;
		Lens.LensId = FName(TEXT("quiet_return"));
		Lens.Title = FString(TEXT("The Quiet Return"));
		Lens.Summary = FString(TEXT("You came home. The world is whole. That is the whole story."));
		Lens.Flag = NAME_None;
		Lens.AltFlag = NAME_None;
		Lens.MinFarTrust = 0;
		Lens.MaxFarTrust = -1;
		Lens.MinErased = 0;
		Lens.MinSavedCount = 0;
		Lens.bAlways = true;
		Lenses.Add(Lens);
	}
	return Lenses;
}

TArray<FName> FEchoHubData::BuildHistoricSaveFlags()
{
	TArray<FName> Flags;
	Flags.Add(FName(TEXT("saved_cai_lun")));
	Flags.Add(FName(TEXT("saved_lorenzo")));
	Flags.Add(FName(TEXT("saved_ryoma")));
	Flags.Add(FName(TEXT("saved_imhotep")));
	Flags.Add(FName(TEXT("saved_archimedes")));
	Flags.Add(FName(TEXT("saved_hypatia")));
	Flags.Add(FName(TEXT("saved_leonardo")));
	Flags.Add(FName(TEXT("saved_ada")));
	Flags.Add(FName(TEXT("saved_curie")));
	Flags.Add(FName(TEXT("saved_turing")));
	Flags.Add(FName(TEXT("saved_gutenberg")));
	Flags.Add(FName(TEXT("saved_galileo")));
	Flags.Add(FName(TEXT("saved_nightingale")));
	Flags.Add(FName(TEXT("saved_parks")));
	Flags.Add(FName(TEXT("saved_johnson")));
	Flags.Add(FName(TEXT("saved_kepler")));
	Flags.Add(FName(TEXT("saved_anning")));
	Flags.Add(FName(TEXT("saved_darwin")));
	Flags.Add(FName(TEXT("saved_newton")));
	Flags.Add(FName(TEXT("saved_tubman")));
	Flags.Add(FName(TEXT("saved_copernicus")));
	Flags.Add(FName(TEXT("saved_mendel")));
	Flags.Add(FName(TEXT("saved_pasteur")));
	Flags.Add(FName(TEXT("saved_goodall")));
	Flags.Add(FName(TEXT("saved_carson")));
	Flags.Add(FName(TEXT("saved_euclid")));
	Flags.Add(FName(TEXT("saved_pythagoras")));
	Flags.Add(FName(TEXT("saved_fleming")));
	Flags.Add(FName(TEXT("saved_salk")));
	Flags.Add(FName(TEXT("saved_franklin")));
	Flags.Add(FName(TEXT("saved_bell")));
	Flags.Add(FName(TEXT("saved_edison")));
	Flags.Add(FName(TEXT("saved_wrights")));
	Flags.Add(FName(TEXT("saved_earhart")));
	Flags.Add(FName(TEXT("saved_armstrong")));
	Flags.Add(FName(TEXT("saved_tesla")));
	Flags.Add(FName(TEXT("saved_babbage")));
	Flags.Add(FName(TEXT("saved_hopper")));
	Flags.Add(FName(TEXT("saved_braille")));
	Flags.Add(FName(TEXT("saved_ride")));
	return Flags;
}
