// Anchor-chapter data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_chapter_data.py
// Mirrors the Python directors: 3 chapters, 64 beats, 34 choice effects, 6 beat effects
// (anchors_beats.py CHAPTERS / BEATS / TRIGGERS /
// DIALOGUE / CHECKLIST / BEAT_EFFECTS / RETURN_TO /
// RETURN_MAP, dialogue.py CHOICE_EFFECTS after
// deepen/deepen3/deepen4.register(), time_travel.py
// MICRO_RIPPLES / FIXED_POINTS, game_state.py
// handoff_to_anchor / handoff_anchor_to_present).

#include "EchoAnchorChapterData.h"

const TMap<FName, FEchoAnchorChapterSpec>& FEchoAnchorChapterData::GetChapters()
{
	static TMap<FName, FEchoAnchorChapterSpec> Chapters = BuildChapters();
	return Chapters;
}

const TArray<FName>& FEchoAnchorChapterData::GetChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("A2")),
		FName(TEXT("A3")),
		FName(TEXT("A4")),
	};
	return Order;
}

const FEchoAnchorChapterSpec* FEchoAnchorChapterData::FindChapter(FName ChapterId)
{
	return GetChapters().Find(ChapterId);
}

const FEchoAnchorChapterSpec* FEchoAnchorChapterData::FindChapterForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoAnchorChapterSpec>& Pair : GetChapters())
	{
		if (Pair.Value.FindBeat(BeatId))
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

FName FEchoAnchorChapterData::GetReturnChapter()
{
	return FName(TEXT("13b"));
}

FName FEchoAnchorChapterData::GetReturnMap()
{
	return FName(TEXT("L_Josh_FAR"));
}

const TArray<FEchoAnchorChapterChoiceEffect>& FEchoAnchorChapterData::GetChoiceEffects()
{
	static TArray<FEchoAnchorChapterChoiceEffect> Effects = BuildChoiceEffects();
	return Effects;
}

const FEchoAnchorChapterChoiceEffect* FEchoAnchorChapterData::FindChoiceEffect(FName BeatId, FName Tag)
{
	for (const FEchoAnchorChapterChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId && Effect.Tag == Tag)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TArray<FName> FEchoAnchorChapterData::GetChoiceTags(FName BeatId)
{
	TArray<FName> Tags;
	for (const FEchoAnchorChapterChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			Tags.Add(Effect.Tag);
		}
	}
	return Tags;
}

const TArray<FEchoAnchorChapterBeatEffect>& FEchoAnchorChapterData::GetBeatEffects()
{
	static TArray<FEchoAnchorChapterBeatEffect> Effects = BuildBeatEffects();
	return Effects;
}

const FEchoAnchorChapterBeatEffect* FEchoAnchorChapterData::FindBeatEffect(FName BeatId)
{
	for (const FEchoAnchorChapterBeatEffect& Effect : GetBeatEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TMap<FName, FEchoAnchorChapterSpec> FEchoAnchorChapterData::BuildChapters()
{
	TMap<FName, FEchoAnchorChapterSpec> Chapters;
	{
		FEchoAnchorChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("A2"));
		Chapter.Name = FString(TEXT("The Robbery Day"));
		Chapter.Map = FName(TEXT("L_Anchor_Bodega2010"));
		Chapter.EntryState = ETimelineState::S1;
		Chapter.PlayAs = FString(TEXT("Josh (observer)"));
		Chapter.ReturnChapter = FName(TEXT("13b"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		Chapter.OpenFlag = FName(TEXT("anchor_a2_open"));
		Chapter.CompleteFlag = FName(TEXT("anchor_a2_complete"));
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.1"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("Arrival, 2010"));
			Beat.Objective = FString(TEXT("2010. The bodega, alive. Walk to the shop."));
			Beat.Trigger = FName(TEXT("TRG_A2_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("2010. Delancey Street. The bodega is open \u2014 your dad is behind the counter."));
			Beat.OnDone = FString(TEXT("You are standing where you stood as a kid. He cannot see you."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.2"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Bodega, Alive"));
			Beat.Objective = FString(TEXT("Watch your dad open the shop. Do not be seen by your younger self."));
			Beat.Trigger = FName(TEXT("TRG_A2_Shop"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The shop, before the night it ends."));
			Beat.OnDone = FString(TEXT("He stacks the shelves the same way he always did."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.3"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the robbery, later tonight. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_A2_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the corners of the shop. The night, leaking backwards."));
			Beat.OnDone = FString(TEXT("Three moments. A door, a shelf, a counter. The robbery, in pieces."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_A2_Flicker1")));
			Beat.ChecklistLabels.Add(FString(TEXT("The door, later tonight")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_A2_Flicker2")));
			Beat.ChecklistLabels.Add(FString(TEXT("The shelf, emptied")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_A2_Flicker3")));
			Beat.ChecklistLabels.Add(FString(TEXT("The counter, where he stood")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.4"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Moments"));
			Beat.Objective = FString(TEXT("Work out what the flickers prove. Link the moments."));
			Beat.Trigger = FName(TEXT("TRG_A2_Moments"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link 3 moments to what they prove (D.link)."));
			Beat.OnDone = FString(TEXT("The robbery was planned. Someone cased the shop that afternoon."));
			Beat.CheckpointLocation = FVector(-800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.5"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("Warn the Shopkeeper"));
			Beat.Objective = FString(TEXT("Your dad is right there. Warn him, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_A2_Warn"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("He looks up \u2014 straight through you. Say something, or don't."));
			Beat.OnDone = FString(TEXT("The words are out. Whether they stick is another question."));
			Beat.CheckpointLocation = FVector(-800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.6"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("Leave a Note"));
			Beat.Objective = FString(TEXT("Leave a note in the wall. Something only you would find."));
			Beat.Trigger = FName(TEXT("TRG_A2_Note"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the note, in the wall behind the counter."));
			Beat.OnDone = FString(TEXT("The note is in the wall. In the present, the wall is still standing."));
			Beat.CheckpointLocation = FVector(-700.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Keycard"));
			Beat.Objective = FString(TEXT("Take the 2010 keycard from the counter. A shop that no longer exists."));
			Beat.Trigger = FName(TEXT("TRG_A2_Keycard"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("The keycard, on the counter. Take it \u2014 it is a treasure now."));
			Beat.OnDone = FString(TEXT("Keycard in your pocket. It should not exist in the present."));
			Beat.CheckpointLocation = FVector(-800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7a"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Afternoon, Again"));
			Beat.Objective = FString(TEXT("Timeline Sight: the afternoon, again \u2014 the shutter, the light, the shop alive."));
			Beat.Trigger = FName(TEXT("TRG_A2_Afternoon"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The afternoon, again \u2014 the shutter half-down, the light going gold."));
			Beat.OnDone = FString(TEXT("He pulls the shutter down halfway. The shop closes the way it always did \u2014 before the night."));
			Beat.CheckpointLocation = FVector(-600.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7b"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Closing Routine"));
			Beat.Objective = FString(TEXT("Work out what his closing routine proves. Link the moments."));
			Beat.Trigger = FName(TEXT("TRG_A2_Closing"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each thing he does at closing to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("He did the same three things every night. The robbers knew his routine \u2014 they watched him close."));
			Beat.CheckpointLocation = FVector(-800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7c"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Spare Key"));
			Beat.Objective = FString(TEXT("The spare key is under the mat. Take it, or leave it where he left it."));
			Beat.Trigger = FName(TEXT("TRG_A2_SpareKey"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The mat, by the door. The key is under it, where it always is."));
			Beat.OnDone = FString(TEXT("The key is decided. In the present, the shop is a ruin \u2014 and the key is still a key."));
			Beat.CheckpointLocation = FVector(-800.0, -300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7d"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Neighbour at the Counter"));
			Beat.Objective = FString(TEXT("A regular asks where your dad went. Tell him the truth, or lie to him."));
			Beat.Trigger = FName(TEXT("TRG_A2_Neighbour"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("A regular, at the counter. 'Where is your dad? He is always here.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He believes you, or he does not \u2014 and the shop is still standing, for now."));
			Beat.CheckpointLocation = FVector(-800.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7e"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Shop, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the shop as it is now \u2014 a ruin, with the counter still standing."));
			Beat.Trigger = FName(TEXT("TRG_A2_Present"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The shop, in the present \u2014 a ruin, and the counter, still standing."));
			Beat.OnDone = FString(TEXT("The shop is a ruin in the present. The regular knows, or he does not \u2014 and the key is still a key."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a2b_told_neighbour")));
			Beat.ReadsFlags.Add(FName(TEXT("a2b_lied_neighbour")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7f"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Regular, Again"));
			Beat.Objective = FString(TEXT("The regular is back at the counter. Tell him the truth about your dad, or lie to him again."));
			Beat.Trigger = FName(TEXT("TRG_A2_Regular"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The regular, back at the counter. He wants the bread, and he wants to know where your dad went."));
			Beat.OnDone = FString(TEXT("Choice recorded. He will come back tomorrow, or he will believe the shop is fine, and the key is still a key."));
			Beat.CheckpointLocation = FVector(-800.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7g"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Counter, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the counter as it is now \u2014 a ruin, and the bread, long gone."));
			Beat.Trigger = FName(TEXT("TRG_A2_CounterPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The counter, in the present \u2014 a ruin, and the bread, long gone."));
			Beat.OnDone = FString(TEXT("The counter is still standing, in the present. He knows, or he does not, and the shop is still a ruin either way."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a2c_told_regular")));
			Beat.ReadsFlags.Add(FName(TEXT("a2c_lied_regular")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7h"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Shutter, Down"));
			Beat.Objective = FString(TEXT("The regular asks about the shutter, half-down."));
			Beat.Trigger = FName(TEXT("TRG_A2_ShutterDown"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The regular, at the counter, looking at the shutter. He wants to know why it never went back up."));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows your dad pulled it down for the last time, or he keeps asking."));
			Beat.CheckpointLocation = FVector(-800.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7i"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Bodega, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the bodega as it is now \u2014 a ruin, and the shutter, still half-down."));
			Beat.Trigger = FName(TEXT("TRG_A2_BodegaPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The bodega, in the present \u2014 a ruin, and the shutter, still half-down."));
			Beat.OnDone = FString(TEXT("The bodega is still standing, in the present. He knows, or he does not, and the shop is still a ruin either way."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a2d_told_shutter")));
			Beat.ReadsFlags.Add(FName(TEXT("a2d_lied_shutter")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7j"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Bread, Still Warm"));
			Beat.Objective = FString(TEXT("The regular asks if the bread is still warm."));
			Beat.Trigger = FName(TEXT("TRG_A2_LastLoaf"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The regular, at the counter, smelling the bread. It smells like the morning it happened."));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows it is the last loaf, or he keeps asking for warm bread."));
			Beat.CheckpointLocation = FVector(-800.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7k"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Shop, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the shop as it is now \u2014 a ruin, and the bread, long gone."));
			Beat.Trigger = FName(TEXT("TRG_A2_ShopPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The shop, in the present \u2014 a ruin, and the shutter, still half-down."));
			Beat.OnDone = FString(TEXT("The shop is still standing, in the present. He knows, or he does not, and the bread is long gone either way."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a2e_told_loaf")));
			Beat.ReadsFlags.Add(FName(TEXT("a2e_lied_loaf")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7l"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Boy at the Counter"));
			Beat.Objective = FString(TEXT("The boy at the counter asks his dad if the shop will still be here tomorrow."));
			Beat.Trigger = FName(TEXT("TRG_A2_BoyCounter"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The boy, at the counter, stacking shelves. He wants to know if the shop will still be here tomorrow."));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows the shop will still be here tomorrow, or the question stays on the counter."));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.7m"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("The Question, on the Counter"));
			Beat.Objective = FString(TEXT("Timeline Sight: the counter as it is now \u2014 the shop is gone, and the question, still on it."));
			Beat.Trigger = FName(TEXT("TRG_A2_CounterGone"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The counter, in the present \u2014 the shop is gone, and the question is still on it."));
			Beat.OnDone = FString(TEXT("The counter goes on, in the present. He knows, or he does not, and the shop is gone either way."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a2f_told_boy")));
			Beat.ReadsFlags.Add(FName(TEXT("a2f_silent_boy")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A2B.8"));
			Beat.ChapterId = FName(TEXT("A2"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. No ripple \u2014 this was only watching."));
			Beat.Trigger = FName(TEXT("TRG_A2_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The bodega is a ruin again \u2014 but you saw it alive."));
			Beat.CheckpointLocation = FVector(-1800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("spare_key_2010")));
			Beat.ReadsFlags.Add(FName(TEXT("left_spare_key")));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoAnchorChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("A3"));
		Chapter.Name = FString(TEXT("The Crowded Night"));
		Chapter.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Josh (observer)"));
		Chapter.ReturnChapter = FName(TEXT("13b"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		Chapter.OpenFlag = FName(TEXT("anchor_a3_open"));
		Chapter.CompleteFlag = FName(TEXT("anchor_a3_complete"));
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.1"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("Arrival, the Night"));
			Beat.Objective = FString(TEXT("The night Isabella died. Walk to the house."));
			Beat.Trigger = FName(TEXT("TRG_A3_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("The night. The house, lit. Two robbers, and a squad that should not be here."));
			Beat.OnDone = FString(TEXT("You know how this ends. Walk in anyway."));
			Beat.CheckpointLocation = FVector(-1800.0, 600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.2"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("Two Robbers"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the robbers go."));
			Beat.Trigger = FName(TEXT("TRG_A3_Robbers"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The robbers check the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("They go in the back door. You already knew that."));
			Beat.CheckpointLocation = FVector(-1200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.3"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Death Squad"));
			Beat.Objective = FString(TEXT("Timeline Sight: Rivers' squad arrives the same night."));
			Beat.Trigger = FName(TEXT("TRG_A3_Squad"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The squad, arriving while the robbery is still happening."));
			Beat.OnDone = FString(TEXT("Rivers was here. That night. Watching his own wife die."));
			Beat.CheckpointLocation = FVector(-600.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.4"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("Three Timelines"));
			Beat.Objective = FString(TEXT("You, the robbers, the squad \u2014 three timelines in one garden."));
			Beat.Trigger = FName(TEXT("TRG_A3_Garden"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("Say it out loud, to no one. What did he see that night?"));
			Beat.OnDone = FString(TEXT("Three timelines, one garden. None of them can touch the others."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.4a"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Night, In Order"));
			Beat.Objective = FString(TEXT("Three sounds in the garden \u2014 a door, a gate latch, a siren. Place them in the order they happened."));
			Beat.Trigger = FName(TEXT("TRG_A3_Sounds"));
			Beat.Mechanic = FString(TEXT("puzzle: place the 3 sounds in order (D.place)"));
			Beat.OnStart = FString(TEXT("Listen. The night happened in an order, and the order is the proof."));
			Beat.OnDone = FString(TEXT("Three sounds, in order. The robbers first, the Squad watching, the world after."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.5"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Door"));
			Beat.Objective = FString(TEXT("The robbers are at the door. Hold, and watch."));
			Beat.Trigger = FName(TEXT("TRG_A3_Door"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the door \u2014 the moment before it opens."));
			Beat.OnDone = FString(TEXT("The door opens. You have seen this in the script a hundred times."));
			Beat.CheckpointLocation = FVector(500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Shot"));
			Beat.Objective = FString(TEXT("Timeline Sight: the shot. Do not look away."));
			Beat.Trigger = FName(TEXT("TRG_A3_Window"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The window, the shot. Do not look away."));
			Beat.OnDone = FString(TEXT("You saw it. Now you know why he built the machine."));
			Beat.CheckpointLocation = FVector(800.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.7"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("Try to Warn Her"));
			Beat.Objective = FString(TEXT("Try to warn her anyway. The machine will not let you."));
			Beat.Trigger = FName(TEXT("TRG_A3_Warn"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. Reach for her \u2014 the fixed point pushes back."));
			Beat.OnDone = FString(TEXT("SNAP-BACK. The fixed point threw you out. +25 headache. Some moments cannot be edited."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6a"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Garden, After"));
			Beat.Objective = FString(TEXT("Timeline Sight: Rivers, leaving the garden after the shot."));
			Beat.Trigger = FName(TEXT("TRG_A3_GardenAfter"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. Rivers, leaving the garden \u2014 he does not look back at the house."));
			Beat.OnDone = FString(TEXT("He walks to the squad car. He does not run. He has somewhere to be, and it is not here."));
			Beat.CheckpointLocation = FVector(-600.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6b"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("Two More Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows two more flickers \u2014 the squad's radio, the getaway car. Find both."));
			Beat.Trigger = FName(TEXT("TRG_A3_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Two more flickers, in the garden and the street. The night, in pieces."));
			Beat.OnDone = FString(TEXT("Two more pieces. The squad talked on an open channel, and someone left a car running."));
			Beat.CheckpointLocation = FVector(-600.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_A3_Flicker1")));
			Beat.ChecklistLabels.Add(FString(TEXT("The squad's radio, crackling")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_A3_Flicker2")));
			Beat.ChecklistLabels.Add(FString(TEXT("The getaway car, idling")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6c"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Ambulance"));
			Beat.Objective = FString(TEXT("The ambulance is coming. Hold, and watch it arrive too late."));
			Beat.Trigger = FName(TEXT("TRG_A3_Ambulance"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the ambulance, arriving too late."));
			Beat.OnDone = FString(TEXT("The ambulance arrives. The street is already empty. It was always going to be too late."));
			Beat.CheckpointLocation = FVector(-1200.0, -1200.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6d"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Neighbour at the Fence"));
			Beat.Objective = FString(TEXT("A neighbour at the fence asks what the noise is. Warn her to stay inside, or stay silent."));
			Beat.Trigger = FName(TEXT("TRG_A3_Fence"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("A neighbour, at the fence. 'What is that noise? Is everything all right over there?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She is already inside, and the night does not change \u2014 it never could."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6e"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Street, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the street as it is now \u2014 quiet, and the house, still lit."));
			Beat.Trigger = FName(TEXT("TRG_A3_Present"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The street, in the present \u2014 quiet, and the house, still lit."));
			Beat.OnDone = FString(TEXT("The street is quiet now. She was warned, or she was not \u2014 and the night is still the night."));
			Beat.CheckpointLocation = FVector(-1200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a3b_warned_neighbour")));
			Beat.ReadsFlags.Add(FName(TEXT("a3b_silent_neighbour")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6f"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Neighbour's Light"));
			Beat.Objective = FString(TEXT("The neighbour's window is lit. Warn her again to stay inside, or stay silent."));
			Beat.Trigger = FName(TEXT("TRG_A3_Light"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The neighbour's window is lit. She is already inside, and the night is already happening."));
			Beat.OnDone = FString(TEXT("Choice recorded. She stays inside, or she is already inside, and the night does not change either way."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6g"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The House, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the house as it is now \u2014 quiet, and lit, and the street, empty."));
			Beat.Trigger = FName(TEXT("TRG_A3_HousePresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The house, in the present \u2014 quiet, and lit, and the street, empty."));
			Beat.OnDone = FString(TEXT("The house is still lit, in the present. She was warned, or she was not, and the night is still the night."));
			Beat.CheckpointLocation = FVector(800.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a3c_warned_again")));
			Beat.ReadsFlags.Add(FName(TEXT("a3c_silent_again")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6h"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Neighbour's Porch Light"));
			Beat.Objective = FString(TEXT("Her porch light is on. Warn her a third time, or stay silent."));
			Beat.Trigger = FName(TEXT("TRG_A3_PorchLight"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The neighbour's porch light is on. She is already inside, and the night is already happening."));
			Beat.OnDone = FString(TEXT("Choice recorded. She stays inside, or she is already inside, and the night does not change either way."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6i"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Garden, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the garden as it is now \u2014 quiet, and the porch light, still on."));
			Beat.Trigger = FName(TEXT("TRG_A3_GardenPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The garden, in the present \u2014 quiet, and the porch light, still on."));
			Beat.OnDone = FString(TEXT("The garden is still quiet, in the present. She was warned, or she was not, and the night is still the night."));
			Beat.CheckpointLocation = FVector(-600.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a3d_warned_third")));
			Beat.ReadsFlags.Add(FName(TEXT("a3d_silent_third")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6j"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Fourth Warning"));
			Beat.Objective = FString(TEXT("Warn her a fourth time, or stay silent."));
			Beat.Trigger = FName(TEXT("TRG_A3_FourthWarning"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The neighbour, at the door, holding the light. She has heard the warning three times already."));
			Beat.OnDone = FString(TEXT("Choice recorded. She locks the door, or she is already inside, and the night does not change either way."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6k"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Street, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the street as it is now \u2014 quiet, and the porch light, still on."));
			Beat.Trigger = FName(TEXT("TRG_A3_StreetPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The street, in the present \u2014 quiet, and the porch light, still on."));
			Beat.OnDone = FString(TEXT("The street is still quiet, in the present. She was warned, or she was not, and the night is still the night."));
			Beat.CheckpointLocation = FVector(-600.0, -400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a3e_warned_fourth")));
			Beat.ReadsFlags.Add(FName(TEXT("a3e_silent_fourth")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6l"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Fifth Warning"));
			Beat.Objective = FString(TEXT("The neighbour asks if tonight is the night. Warn her a fifth time, or stay silent."));
			Beat.Trigger = FName(TEXT("TRG_A3_FifthWarning"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The neighbour, at the door, holding it. She wants to know if tonight is the night it finally happens."));
			Beat.OnDone = FString(TEXT("Choice recorded. She locks the door a fifth time, or the porch light stays on, and the night does not change."));
			Beat.CheckpointLocation = FVector(-1500.0, -600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.6m"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("The Door, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the door as it is now \u2014 the night is gone, and the lock, still on it."));
			Beat.Trigger = FName(TEXT("TRG_A3_DoorPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The door, in the present \u2014 the night it happened is gone, and the lock is still on it."));
			Beat.OnDone = FString(TEXT("The door goes on, in the present. She locked it, or she did not, and the night did not change either way."));
			Beat.CheckpointLocation = FVector(-1200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a3f_warned_fifth")));
			Beat.ReadsFlags.Add(FName(TEXT("a3f_silent_fifth")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A3B.8"));
			Beat.ChapterId = FName(TEXT("A3"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Nothing here sticks \u2014 it never could."));
			Beat.Trigger = FName(TEXT("TRG_A3_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The night is still the night. That is the point."));
			Beat.CheckpointLocation = FVector(-1800.0, 600.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoAnchorChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("A4"));
		Chapter.Name = FString(TEXT("Capone's Chicago"));
		Chapter.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Chapter.EntryState = ETimelineState::S1;
		Chapter.PlayAs = FString(TEXT("Josh (observer)"));
		Chapter.ReturnChapter = FName(TEXT("13b"));
		Chapter.ReturnMap = FName(TEXT("L_Josh_FAR"));
		Chapter.OpenFlag = FName(TEXT("anchor_a4_open"));
		Chapter.CompleteFlag = FName(TEXT("anchor_a4_complete"));
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.1"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("Arrival, 1900s Chicago"));
			Beat.Objective = FString(TEXT("Early-1900s Chicago. The raid is over. Walk to the apartment."));
			Beat.Trigger = FName(TEXT("TRG_A4_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Chicago, early 1900s. Coal smoke, gaslight. The Death Squad has already been here."));
			Beat.OnDone = FString(TEXT("The street is quiet after the raid. Too quiet."));
			Beat.CheckpointLocation = FVector(-2200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.2"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Apartment"));
			Beat.Objective = FString(TEXT("Do not be seen by the neighbours. Slip in through the hallway."));
			Beat.Trigger = FName(TEXT("TRG_A4_Hallway"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The neighbours are watching the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("Inside. The apartment is wrecked, but no one is dead here. This time."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.3"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Raid, After"));
			Beat.Objective = FString(TEXT("Timeline Sight: the raid, as it happened an hour ago."));
			Beat.Trigger = FName(TEXT("TRG_A4_Raid"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The raid \u2014 the squad, the door, the shouting."));
			Beat.OnDone = FString(TEXT("The squad took the ledger and left the apartment standing. They were careful."));
			Beat.CheckpointLocation = FVector(800.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.4"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Photograph"));
			Beat.Objective = FString(TEXT("Take the photograph from the desk. An Echo \u2014 an object from an erased timeline."));
			Beat.Trigger = FName(TEXT("TRG_A4_Photo"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("The photograph, on the desk. Take it \u2014 it is an Echo now."));
			Beat.OnDone = FString(TEXT("Photograph in your pocket. A family that the timeline forgot."));
			Beat.CheckpointLocation = FVector(1000.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.5"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The File"));
			Beat.Objective = FString(TEXT("Work out which file the squad was after. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_A4_File"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right file (D.pick)."));
			Beat.OnDone = FString(TEXT("The Capone file. Not the money \u2014 the names. Rivers was collecting names even then."));
			Beat.CheckpointLocation = FVector(1000.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.6"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Boy"));
			Beat.Objective = FString(TEXT("A neighbour boy asks what happened. Answer him, or don't."));
			Beat.Trigger = FName(TEXT("TRG_A4_Boy"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The boy is ten. He wants to know what the men in black took."));
			Beat.OnDone = FString(TEXT("He nods, like that explains it. It doesn't."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Ledger"));
			Beat.Objective = FString(TEXT("Copy the ledger page before you leave. It ends up in your bag, in the present."));
			Beat.Trigger = FName(TEXT("TRG_A4_Ledger"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the ledger page \u2014 copy it, fast."));
			Beat.OnDone = FString(TEXT("Ledger page copied. In the present, it is in your bag. A micro-ripple."));
			Beat.CheckpointLocation = FVector(1000.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7a"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Street, After the Raid"));
			Beat.Objective = FString(TEXT("Timeline Sight: the street, coming back to life after the raid."));
			Beat.Trigger = FName(TEXT("TRG_A4_StreetAfter"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The street, coming back to life after the raid \u2014 shutters lifting, one by one."));
			Beat.OnDone = FString(TEXT("Chicago goes on. It always goes on. That is the part the squad never understands."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7b"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Landlady"));
			Beat.Objective = FString(TEXT("The landlady asks what happened. Answer her, or don't."));
			Beat.Trigger = FName(TEXT("TRG_A4_Landlady"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The landlady is in the hallway, holding a broom like a weapon. She wants an answer."));
			Beat.OnDone = FString(TEXT("She lets you pass. That is all the permission this street ever gives."));
			Beat.CheckpointLocation = FVector(0.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7c"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Name That Glows"));
			Beat.Objective = FString(TEXT("Timeline Sight: on the copied ledger page, one name glows."));
			Beat.Trigger = FName(TEXT("TRG_A4_GlowingName"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. On the copied page, one name glows \u2014 the neighbour boy's father."));
			Beat.OnDone = FString(TEXT("The name is on the page now, in the present. The boy from the hallway has a father with a name."));
			Beat.CheckpointLocation = FVector(1000.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7d"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Boy's Father"));
			Beat.Objective = FString(TEXT("The boy asks about his father. Tell him his father's name is on the page you copied, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_A4_Father"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The boy, in the hallway. 'My father. Do you know my father?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He keeps the father he remembers \u2014 and the name stays on the page, in your bag."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7e"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Page, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the copied page, in the present \u2014 and the name on it, glowing still."));
			Beat.Trigger = FName(TEXT("TRG_A4_Present"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The copied page, in the present \u2014 and the name, glowing still."));
			Beat.OnDone = FString(TEXT("The page is in your bag, in the present. The boy knows, or he does not \u2014 and the name is still there."));
			Beat.CheckpointLocation = FVector(1000.0, 300.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a4b_told_boy")));
			Beat.ReadsFlags.Add(FName(TEXT("a4b_silent_boy")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7f"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Landlady, Again"));
			Beat.Objective = FString(TEXT("The landlady is back in the hallway. Tell her about the boy's father, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_A4_Landlady2"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The landlady, back in the hallway, broom in hand. She wants to know about the boy's father."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the names are what they wanted, or she keeps sweeping, and the page stays in your bag."));
			Beat.CheckpointLocation = FVector(0.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7g"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Street, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the street as it is now \u2014 a hundred years gone, and the shutters, still lifting."));
			Beat.Trigger = FName(TEXT("TRG_A4_StreetPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The street, in the present \u2014 a hundred years gone, and the shutters, still lifting."));
			Beat.OnDone = FString(TEXT("The street goes on, in the present. She knows, or she does not, and the name is still on the page."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a4c_told_landlady")));
			Beat.ReadsFlags.Add(FName(TEXT("a4c_silent_landlady")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7h"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Boy, Again"));
			Beat.Objective = FString(TEXT("The boy asks if his father is coming home."));
			Beat.Trigger = FName(TEXT("TRG_A4_BoyAgain"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The boy, in the hallway. He wants to know if his father is coming home."));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows the name is on the page, or he keeps waiting at the door."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7i"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Hallway, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the hallway as it is now \u2014 a hundred years gone, and the boy, still waiting."));
			Beat.Trigger = FName(TEXT("TRG_A4_HallwayPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The hallway, in the present \u2014 a hundred years gone, and the boy, still waiting."));
			Beat.OnDone = FString(TEXT("The hallway goes on, in the present. He knows, or he does not, and the name is still on the page."));
			Beat.CheckpointLocation = FVector(0.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a4d_told_home")));
			Beat.ReadsFlags.Add(FName(TEXT("a4d_silent_home")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7j"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Page, in the Present"));
			Beat.Objective = FString(TEXT("The boy asks if the page will bring his father home."));
			Beat.Trigger = FName(TEXT("TRG_A4_PagePresent"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The boy, in the hallway, holding the page. He wants to know if it will bring his father home."));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows the page keeps his father safe, or he keeps waiting at the door."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7k"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Ledger, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the ledger as it is now \u2014 a hundred years gone, and the name, still on the page."));
			Beat.Trigger = FName(TEXT("TRG_A4_LedgerPresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The ledger, in the present \u2014 a hundred years gone, and the name, still on the page."));
			Beat.OnDone = FString(TEXT("The ledger goes on, in the present. He knows, or he does not, and the name is still on the page."));
			Beat.CheckpointLocation = FVector(0.0, 400.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a4e_told_page")));
			Beat.ReadsFlags.Add(FName(TEXT("a4e_silent_page")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7l"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Ledger's Last Page"));
			Beat.Objective = FString(TEXT("The landlady asks if the name on the page will keep her boy safe."));
			Beat.Trigger = FName(TEXT("TRG_A4_LastPage"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The landlady, back in the hallway. She wants to know if the name on the page will keep her boy safe."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the name keeps him safe, or she keeps sweeping, and the page stays in your bag."));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.7m"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("The Name, in the Present"));
			Beat.Objective = FString(TEXT("Timeline Sight: the name as it is now \u2014 a hundred years gone, and the name, still on the page."));
			Beat.Trigger = FName(TEXT("TRG_A4_NamePresent"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The name, in the present \u2014 a hundred years gone, and the name, still on the page."));
			Beat.OnDone = FString(TEXT("The name goes on, in the present. She knows, or she does not, and the page is still in your bag."));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("a4f_told_safe")));
			Beat.ReadsFlags.Add(FName(TEXT("a4f_silent_safe")));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoAnchorChapterBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A4B.8"));
			Beat.ChapterId = FName(TEXT("A4"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. No ripple \u2014 this was only watching."));
			Beat.Trigger = FName(TEXT("TRG_A4_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Chicago is a hundred years gone \u2014 the page is still in your bag."));
			Beat.CheckpointLocation = FVector(-2200.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	return Chapters;
}

TArray<FEchoAnchorChapterChoiceEffect> FEchoAnchorChapterData::BuildChoiceEffects()
{
	TArray<FEchoAnchorChapterChoiceEffect> Effects;
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.5"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = NAME_None;
		Choice.Followup = FString(TEXT("Some things you only get to watch."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.5"));
		Choice.Tag = FName(TEXT("warn"));
		Choice.Flag = FName(TEXT("warned_shopkeeper"));
		Choice.Followup = FString(TEXT("In the present, the shopkeeper's store is open. Something stuck."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7c"));
		Choice.Tag = FName(TEXT("leave"));
		Choice.Flag = FName(TEXT("left_spare_key"));
		Choice.Followup = FString(TEXT("The key stays under the mat, in 2010. Some things stay where he left them."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7c"));
		Choice.Tag = FName(TEXT("take"));
		Choice.Flag = FName(TEXT("spare_key_2010"));
		Choice.Followup = FString(TEXT("The key is in your pocket. In the present, it is still there."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7d"));
		Choice.Tag = FName(TEXT("lie_to_him"));
		Choice.Flag = FName(TEXT("a2b_lied_neighbour"));
		Choice.Followup = FString(TEXT("He believes the shop is fine. The present remembers the lie, not the shop."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7d"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a2b_told_neighbour"));
		Choice.Followup = FString(TEXT("He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7f"));
		Choice.Tag = FName(TEXT("lie_to_him"));
		Choice.Flag = FName(TEXT("a2c_lied_regular"));
		Choice.Followup = FString(TEXT("He believes the shop is fine. The present remembers the lie, and the bread, and the regular who kept coming back."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7f"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a2c_told_regular"));
		Choice.Followup = FString(TEXT("He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7h"));
		Choice.Tag = FName(TEXT("lie_to_him"));
		Choice.Flag = FName(TEXT("a2d_lied_shutter"));
		Choice.Followup = FString(TEXT("The shutter has been half-down since the night it happened."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7h"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a2d_told_shutter"));
		Choice.Followup = FString(TEXT("The shutter has never gone back up."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7j"));
		Choice.Tag = FName(TEXT("lie_to_him"));
		Choice.Flag = FName(TEXT("a2e_lied_loaf"));
		Choice.Followup = FString(TEXT("The bread has smelled warm since the morning it happened."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7j"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a2e_told_loaf"));
		Choice.Followup = FString(TEXT("The bread is the last loaf, and the regular remembers it."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7l"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("a2f_silent_boy"));
		Choice.Followup = FString(TEXT("The question stays on the counter, and the boy goes back to stacking shelves."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A2B.7l"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a2f_told_boy"));
		Choice.Followup = FString(TEXT("The boy believes the shop will still be here tomorrow, and the counter keeps the question."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6d"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = FName(TEXT("a3b_silent_neighbour"));
		Choice.Followup = FString(TEXT("Silence. The night goes on exactly as it always did \u2014 it never could have gone another way."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6d"));
		Choice.Tag = FName(TEXT("warn_her"));
		Choice.Flag = FName(TEXT("a3b_warned_neighbour"));
		Choice.Followup = FString(TEXT("She is already inside. The night does not change \u2014 the fixed point holds, and the warning is only words."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6f"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = FName(TEXT("a3c_silent_again"));
		Choice.Followup = FString(TEXT("Silence. The night goes on exactly as it always did \u2014 it never could have gone another way, and now it never will."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6f"));
		Choice.Tag = FName(TEXT("warn_her"));
		Choice.Flag = FName(TEXT("a3c_warned_again"));
		Choice.Followup = FString(TEXT("She is already inside, and the light stays on. The night does not change \u2014 the fixed point holds, and the warning is only words, twice over."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6h"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = FName(TEXT("a3d_silent_third"));
		Choice.Followup = FString(TEXT("The porch light stays on."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6h"));
		Choice.Tag = FName(TEXT("warn_her"));
		Choice.Flag = FName(TEXT("a3d_warned_third"));
		Choice.Followup = FString(TEXT("She thanks you, and the night does not change. The warning never sticks."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6j"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = FName(TEXT("a3e_silent_fourth"));
		Choice.Followup = FString(TEXT("The porch light stays on."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6j"));
		Choice.Tag = FName(TEXT("warn_her"));
		Choice.Flag = FName(TEXT("a3e_warned_fourth"));
		Choice.Followup = FString(TEXT("She thanks you, and the night does not change. The warning never sticks."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6l"));
		Choice.Tag = FName(TEXT("stay_silent"));
		Choice.Flag = FName(TEXT("a3f_silent_fifth"));
		Choice.Followup = FString(TEXT("The porch light stays on, and the night does not change."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A3B.6l"));
		Choice.Tag = FName(TEXT("warn_her"));
		Choice.Flag = FName(TEXT("a3f_warned_fifth"));
		Choice.Followup = FString(TEXT("She locks the door a fifth time, and the warning does not stick, and the night does not change."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7d"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("a4b_silent_boy"));
		Choice.Followup = FString(TEXT("Silence. In the present, the name stays on the page \u2014 and the boy keeps the father he remembers."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7d"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a4b_told_boy"));
		Choice.Followup = FString(TEXT("He knows his father's name is on the page. In the present, the boy has a name for his father."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7f"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("a4c_silent_landlady"));
		Choice.Followup = FString(TEXT("Silence. In the present, the name stays on the page, and the boy keeps the father he remembers."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7f"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("a4c_told_landlady"));
		Choice.Followup = FString(TEXT("She knows the names are what the squad wanted. In the present, the landlady sweeps a hallway that remembers."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7h"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("a4d_silent_home"));
		Choice.Followup = FString(TEXT("The boy keeps waiting at the door."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7h"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a4d_told_home"));
		Choice.Followup = FString(TEXT("The page keeps his father safe, and the boy keeps the father he remembers."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7j"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("a4e_silent_page"));
		Choice.Followup = FString(TEXT("The boy keeps waiting at the door."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7j"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("a4e_told_page"));
		Choice.Followup = FString(TEXT("The page will bring his father home, and the boy keeps the father he remembers."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7l"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("a4f_silent_safe"));
		Choice.Followup = FString(TEXT("The question stays in the hallway, and the page stays in your bag."));
		Effects.Add(Choice);
	}
	{
		FEchoAnchorChapterChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("A4B.7l"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("a4f_told_safe"));
		Choice.Followup = FString(TEXT("The name keeps him safe, and the landlady keeps sweeping."));
		Effects.Add(Choice);
	}
	return Effects;
}

TArray<FEchoAnchorChapterBeatEffect> FEchoAnchorChapterData::BuildBeatEffects()
{
	TArray<FEchoAnchorChapterBeatEffect> Effects;
	{
		FEchoAnchorChapterBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A2B.6"));
		Effect.MicroRippleAnchor = FName(TEXT("A2"));
		Effect.MicroRippleAct = FName(TEXT("leave_note"));
		Effect.Flag = NAME_None;
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorChapterBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A2B.7"));
		Effect.MicroRippleAnchor = FName(TEXT("A2"));
		Effect.MicroRippleAct = FName(TEXT("take_keycard"));
		Effect.Flag = FName(TEXT("keycard_2010"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorChapterBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A3B.7"));
		Effect.MicroRippleAnchor = NAME_None;
		Effect.MicroRippleAct = NAME_None;
		Effect.Flag = NAME_None;
		Effect.FixedPoint = FName(TEXT("isabella_death"));
		Effects.Add(Effect);
	}
	{
		FEchoAnchorChapterBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A4B.4"));
		Effect.MicroRippleAnchor = NAME_None;
		Effect.MicroRippleAct = NAME_None;
		Effect.Flag = FName(TEXT("echo_chicago_photo"));
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorChapterBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A4B.7"));
		Effect.MicroRippleAnchor = FName(TEXT("A4"));
		Effect.MicroRippleAct = FName(TEXT("copy_ledger"));
		Effect.Flag = NAME_None;
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoAnchorChapterBeatEffect Effect;
		Effect.BeatId = FName(TEXT("A4B.7c"));
		Effect.MicroRippleAnchor = FName(TEXT("A4"));
		Effect.MicroRippleAct = FName(TEXT("read_name"));
		Effect.Flag = NAME_None;
		Effect.FixedPoint = NAME_None;
		Effects.Add(Effect);
	}
	return Effects;
}
