// Dialogue data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_dialogue_data.py
// Mirrors the Python directors: 258 beats, 520 choices
// (dialogue.py DIALOGUE + accessibility.py SPEAKERS +
// TIMED_SECONDS + CHOICE_EFFECTS).

#include "EchoDialogueData.h"

const TMap<FName, FEchoDialogueSpec>& FEchoDialogueData::GetDialogues()
{
	static TMap<FName, FEchoDialogueSpec> Dialogues = BuildDialogues();
	return Dialogues;
}

const FEchoDialogueSpec* FEchoDialogueData::FindDialogue(FName BeatId)
{
	return GetDialogues().Find(BeatId);
}

const FEchoDialogueChoice* FEchoDialogueData::FindChoice(FName BeatId, FName ChoiceId)
{
	const FEchoDialogueSpec* Spec = FindDialogue(BeatId);
	if (!Spec)
	{
		return nullptr;
	}
	for (const FEchoDialogueChoice& Choice : Spec->Choices)
	{
		if (Choice.ChoiceId == ChoiceId)
		{
			return &Choice;
		}
	}
	return nullptr;
}

TMap<FName, FEchoDialogueSpec> FEchoDialogueData::BuildDialogues()
{
	TMap<FName, FEchoDialogueSpec> Dialogues;
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn him \u2014 tell him about tonight."));
			Choice.Response = FString(TEXT("You say it. He looks up, straight through you \u2014 and keeps stacking shelves."));
			Choice.Flag = FName(TEXT("warned_shopkeeper"));
			Choice.Followup = FString(TEXT("In the present, the shopkeeper's store is open. Something stuck."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Say nothing. Watch him work."));
			Choice.Response = FString(TEXT("You say nothing. He hums, the same tune he always hummed."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT("Some things you only get to watch."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.7c"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("take"));
			Choice.Tag = FName(TEXT("take"));
			Choice.Text = FString(TEXT("Take the spare key from under the mat."));
			Choice.Response = FString(TEXT("The key is in your pocket. In the present, it is still there \u2014 a shop that no longer exists, and a key that still opens it."));
			Choice.Flag = FName(TEXT("spare_key_2010"));
			Choice.Followup = FString(TEXT("The key is in your pocket. In the present, it is still there."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave"));
			Choice.Tag = FName(TEXT("leave"));
			Choice.Text = FString(TEXT("Leave the key where it is."));
			Choice.Response = FString(TEXT("The key stays under the mat. Some things are better left where he left them."));
			Choice.Flag = FName(TEXT("left_spare_key"));
			Choice.Followup = FString(TEXT("The key stays under the mat, in 2010. Some things stay where he left them."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.7d"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him the truth: your dad closes the shop tonight, and he does not come back."));
			Choice.Response = FString(TEXT("The neighbour: 'Then I will come back tomorrow, and he will be here. He is always here.' (Flag: a2b_told_neighbour)"));
			Choice.Flag = FName(TEXT("a2b_told_neighbour"));
			Choice.Followup = FString(TEXT("He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_him"));
			Choice.Tag = FName(TEXT("lie_to_him"));
			Choice.Text = FString(TEXT("Lie to him. Say your dad is out back, and the shop is fine."));
			Choice.Response = FString(TEXT("He believes you. He buys his bread and leaves, and the shop is still standing \u2014 for now. (Flag: a2b_lied_neighbour)"));
			Choice.Flag = FName(TEXT("a2b_lied_neighbour"));
			Choice.Followup = FString(TEXT("He believes the shop is fine. The present remembers the lie, not the shop."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.7f"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him the truth: your dad closes the shop tonight, and the key in your pocket is the last thing he ever locked."));
			Choice.Response = FString(TEXT("The regular: 'Then I will keep the bread, and come back tomorrow anyway. He is always here.' (Flag: a2c_told_regular)"));
			Choice.Flag = FName(TEXT("a2c_told_regular"));
			Choice.Followup = FString(TEXT("He will come back tomorrow, and the shop will be a ruin. The present remembers the warning, not the shop."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_him"));
			Choice.Tag = FName(TEXT("lie_to_him"));
			Choice.Text = FString(TEXT("Lie to him. Say your dad is out back, and the shop is fine, and the bread is fresh."));
			Choice.Response = FString(TEXT("He believes you, buys his bread, and leaves, and the shop is still standing, for now. (Flag: a2c_lied_regular)"));
			Choice.Flag = FName(TEXT("a2c_lied_regular"));
			Choice.Followup = FString(TEXT("He believes the shop is fine. The present remembers the lie, and the bread, and the regular who kept coming back."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.7h"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him your dad pulled it down for the last time."));
			Choice.Response = FString(TEXT("The regular: 'Then it never went back up. I will remember that.' (Flag: a2d_told_shutter)"));
			Choice.Flag = FName(TEXT("a2d_told_shutter"));
			Choice.Followup = FString(TEXT("The shutter has never gone back up."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_him"));
			Choice.Tag = FName(TEXT("lie_to_him"));
			Choice.Text = FString(TEXT("Lie to him."));
			Choice.Response = FString(TEXT("You lie, and the regular says the shutter has been half-down since the night it happened. (Flag: a2d_lied_shutter)"));
			Choice.Flag = FName(TEXT("a2d_lied_shutter"));
			Choice.Followup = FString(TEXT("The shutter has been half-down since the night it happened."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.7j"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him it is the last loaf."));
			Choice.Response = FString(TEXT("The regular: 'Then the bread is the last loaf, and I will remember it.' (Flag: a2e_told_loaf)"));
			Choice.Flag = FName(TEXT("a2e_told_loaf"));
			Choice.Followup = FString(TEXT("The bread is the last loaf, and the regular remembers it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_him"));
			Choice.Tag = FName(TEXT("lie_to_him"));
			Choice.Text = FString(TEXT("Lie to him."));
			Choice.Response = FString(TEXT("You lie, and the regular says the bread has smelled warm since the morning it happened. (Flag: a2e_lied_loaf)"));
			Choice.Flag = FName(TEXT("a2e_lied_loaf"));
			Choice.Followup = FString(TEXT("The bread has smelled warm since the morning it happened."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A2B.7l"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him yes, the shop will still be here tomorrow."));
			Choice.Response = FString(TEXT("The boy: 'Then it will still be here tomorrow. Good.' (Flag: a2f_told_boy)"));
			Choice.Flag = FName(TEXT("a2f_told_boy"));
			Choice.Followup = FString(TEXT("The boy believes the shop will still be here tomorrow, and the counter keeps the question."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the boy goes back to stacking the shelves, the question still on the counter. (Flag: a2f_silent_boy)"));
			Choice.Flag = FName(TEXT("a2f_silent_boy"));
			Choice.Followup = FString(TEXT("The question stays on the counter, and the boy goes back to stacking shelves."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A3B.4"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("watch"));
			Choice.Tag = FName(TEXT("watch"));
			Choice.Text = FString(TEXT("Just watch. Nothing here can be changed."));
			Choice.Response = FString(TEXT("You watch. The squad does not enter. Rivers is waiting \u2014 for what?"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave"));
			Choice.Tag = FName(TEXT("leave"));
			Choice.Text = FString(TEXT("Step back. There is nothing for you here."));
			Choice.Response = FString(TEXT("You step back into the garden. The night goes on without you."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A3B.6d"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_her"));
			Choice.Tag = FName(TEXT("warn_her"));
			Choice.Text = FString(TEXT("Warn her: stay inside tonight. Do not open the door."));
			Choice.Response = FString(TEXT("The neighbour: 'Inside? It is a quiet street. Nothing ever happens here.' (Flag: a3b_warned_neighbour)"));
			Choice.Flag = FName(TEXT("a3b_warned_neighbour"));
			Choice.Followup = FString(TEXT("She is already inside. The night does not change \u2014 the fixed point holds, and the warning is only words."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Stay silent. She is already inside, and the night does not change."));
			Choice.Response = FString(TEXT("She goes back inside. The night goes on exactly as it always did. (Flag: a3b_silent_neighbour)"));
			Choice.Flag = FName(TEXT("a3b_silent_neighbour"));
			Choice.Followup = FString(TEXT("Silence. The night goes on exactly as it always did \u2014 it never could have gone another way."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A3B.6f"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_her"));
			Choice.Tag = FName(TEXT("warn_her"));
			Choice.Text = FString(TEXT("Warn her again: stay inside tonight, and do not open the door to anyone."));
			Choice.Response = FString(TEXT("The neighbour: 'Inside? It is a quiet street. Nothing ever happens here.' (Flag: a3c_warned_again)"));
			Choice.Flag = FName(TEXT("a3c_warned_again"));
			Choice.Followup = FString(TEXT("She is already inside, and the light stays on. The night does not change \u2014 the fixed point holds, and the warning is only words, twice over."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Stay silent. The light is on, and the night does not change, whatever you say."));
			Choice.Response = FString(TEXT("She goes back inside, and the light stays on, and the night goes on exactly as it always did. (Flag: a3c_silent_again)"));
			Choice.Flag = FName(TEXT("a3c_silent_again"));
			Choice.Followup = FString(TEXT("Silence. The night goes on exactly as it always did \u2014 it never could have gone another way, and now it never will."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A3B.6h"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_her"));
			Choice.Tag = FName(TEXT("warn_her"));
			Choice.Text = FString(TEXT("Warn her a third time."));
			Choice.Response = FString(TEXT("The neighbour: 'Then I will lock the door, and keep the light on.' (Flag: a3d_warned_third)"));
			Choice.Flag = FName(TEXT("a3d_warned_third"));
			Choice.Followup = FString(TEXT("She thanks you, and the night does not change. The warning never sticks."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Stay silent."));
			Choice.Response = FString(TEXT("You stay silent, and the porch light stays on. (Flag: a3d_silent_third)"));
			Choice.Flag = FName(TEXT("a3d_silent_third"));
			Choice.Followup = FString(TEXT("The porch light stays on."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A3B.6j"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_her"));
			Choice.Tag = FName(TEXT("warn_her"));
			Choice.Text = FString(TEXT("Warn her a fourth time."));
			Choice.Response = FString(TEXT("The neighbour: 'Then I will lock the door a fourth time, and keep the light on.' (Flag: a3e_warned_fourth)"));
			Choice.Flag = FName(TEXT("a3e_warned_fourth"));
			Choice.Followup = FString(TEXT("She thanks you, and the night does not change. The warning never sticks."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Stay silent."));
			Choice.Response = FString(TEXT("You stay silent, and the porch light stays on. (Flag: a3e_silent_fourth)"));
			Choice.Flag = FName(TEXT("a3e_silent_fourth"));
			Choice.Followup = FString(TEXT("The porch light stays on."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A3B.6l"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_her"));
			Choice.Tag = FName(TEXT("warn_her"));
			Choice.Text = FString(TEXT("Warn her a fifth time."));
			Choice.Response = FString(TEXT("The neighbour: 'Then I will lock the door a fifth time, and keep the light on.' (Flag: a3f_warned_fifth)"));
			Choice.Flag = FName(TEXT("a3f_warned_fifth"));
			Choice.Followup = FString(TEXT("She locks the door a fifth time, and the warning does not stick, and the night does not change."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Stay silent."));
			Choice.Response = FString(TEXT("You stay silent, and the porch light stays on. (Flag: a3f_silent_fifth)"));
			Choice.Flag = FName(TEXT("a3f_silent_fifth"));
			Choice.Followup = FString(TEXT("The porch light stays on, and the night does not change."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.6"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Tell him the truth \u2014 they took the ledger."));
			Choice.Response = FString(TEXT("He nods, like that explains it. It doesn't. He goes back inside."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("comfort"));
			Choice.Tag = FName(TEXT("comfort"));
			Choice.Text = FString(TEXT("Tell him it will be all right."));
			Choice.Response = FString(TEXT("He does not believe you. But he goes back inside anyway."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.7b"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Tell her the truth \u2014 the squad took the ledger."));
			Choice.Response = FString(TEXT("She nods, slowly. 'They take the paper. They always take the paper.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("reassure"));
			Choice.Tag = FName(TEXT("reassure"));
			Choice.Text = FString(TEXT("Tell her the family will be all right."));
			Choice.Response = FString(TEXT("She does not believe you. But she lets you pass, which is the same thing, tonight."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.7d"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him: his father's name is on the page you copied."));
			Choice.Response = FString(TEXT("He nods, like that explains it. It does not. He goes back inside. (Flag: a4b_told_boy)"));
			Choice.Flag = FName(TEXT("a4b_told_boy"));
			Choice.Followup = FString(TEXT("He knows his father's name is on the page. In the present, the boy has a name for his father."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let him keep the father he remembers."));
			Choice.Response = FString(TEXT("He goes back inside, and the name stays on the page, in your bag. (Flag: a4b_silent_boy)"));
			Choice.Flag = FName(TEXT("a4b_silent_boy"));
			Choice.Followup = FString(TEXT("Silence. In the present, the name stays on the page \u2014 and the boy keeps the father he remembers."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.7f"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her: the boy's father is on the page you copied, and the squad took the ledger for the names."));
			Choice.Response = FString(TEXT("The landlady: 'Then the names are what they wanted. They always want the names.' (Flag: a4c_told_landlady)"));
			Choice.Flag = FName(TEXT("a4c_told_landlady"));
			Choice.Followup = FString(TEXT("She knows the names are what the squad wanted. In the present, the landlady sweeps a hallway that remembers."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let her sweep the hallway, and the boy keep the father he remembers."));
			Choice.Response = FString(TEXT("She sweeps the hallway, and the boy goes back inside, and the name stays on the page, in your bag. (Flag: a4c_silent_landlady)"));
			Choice.Flag = FName(TEXT("a4c_silent_landlady"));
			Choice.Followup = FString(TEXT("Silence. In the present, the name stays on the page, and the boy keeps the father he remembers."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.7h"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him the name is on the page."));
			Choice.Response = FString(TEXT("The boy: 'Then the page keeps my father safe. He is coming home.' (Flag: a4d_told_home)"));
			Choice.Flag = FName(TEXT("a4d_told_home"));
			Choice.Followup = FString(TEXT("The page keeps his father safe, and the boy keeps the father he remembers."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the boy keeps waiting at the door. (Flag: a4d_silent_home)"));
			Choice.Flag = FName(TEXT("a4d_silent_home"));
			Choice.Followup = FString(TEXT("The boy keeps waiting at the door."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.7j"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him yes, the page will bring his father home."));
			Choice.Response = FString(TEXT("The boy: 'Then the page will bring my father home.' (Flag: a4e_told_page)"));
			Choice.Flag = FName(TEXT("a4e_told_page"));
			Choice.Followup = FString(TEXT("The page will bring his father home, and the boy keeps the father he remembers."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the boy keeps waiting at the door. (Flag: a4e_silent_page)"));
			Choice.Flag = FName(TEXT("a4e_silent_page"));
			Choice.Followup = FString(TEXT("The boy keeps waiting at the door."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("A4B.7l"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her yes, the name will keep him safe."));
			Choice.Response = FString(TEXT("The landlady: 'Then the name keeps him safe, and I will keep sweeping.' (Flag: a4f_told_safe)"));
			Choice.Flag = FName(TEXT("a4f_told_safe"));
			Choice.Followup = FString(TEXT("The name keeps him safe, and the landlady keeps sweeping."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the landlady goes back to her broom, the question still in the hallway. (Flag: a4f_silent_safe)"));
			Choice.Flag = FName(TEXT("a4f_silent_safe"));
			Choice.Followup = FString(TEXT("The question stays in the hallway, and the page stays in your bag."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("B03a"));
		Dialogue.Speaker = FString(TEXT("Officer"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("nod"));
			Choice.Tag = FName(TEXT("nod"));
			Choice.Text = FString(TEXT("\"Evening, officer.\""));
			Choice.Response = FString(TEXT("The officer nods back. He does not stop you."));
			Choice.Flag = FName(TEXT("cop_nodded"));
			Choice.Followup = FString(TEXT("The officer nods back. He does not stop you."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("look_away"));
			Choice.Tag = FName(TEXT("look_away"));
			Choice.Text = FString(TEXT("\"...\""));
			Choice.Response = FString(TEXT("You look away. His eyes stay on you a beat too long."));
			Choice.Flag = FName(TEXT("cop_wary"));
			Choice.Followup = FString(TEXT("His eyes stay on you a beat too long. The owner will notice."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H10B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Turing and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the papers \u2014 the college quad, covered in numbers."));
			Choice.Response = FString(TEXT("Papers everywhere. Turing gathers the right ones and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Papers everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H11B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Gutenberg and the agent."));
			Choice.Response = FString(TEXT("You step in. The agent sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Tip the ink bottle \u2014 the press room, black."));
			Choice.Response = FString(TEXT("Ink everywhere. Gutenberg gathers the type and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Ink everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H12B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Galileo and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the candle \u2014 the corridor, dark."));
			Choice.Response = FString(TEXT("Darkness fills the corridor. Galileo is led away, safe, in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Darkness everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H13B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Florence and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Spill the wash water \u2014 the ward, ankle-deep."));
			Choice.Response = FString(TEXT("Water everywhere. Florence takes her lamp and walks on in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Water everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H14B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Rosa and the agent."));
			Choice.Response = FString(TEXT("You step in. The agent sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Drop the shopping bag \u2014 groceries, everywhere."));
			Choice.Response = FString(TEXT("Groceries everywhere. The agent looks away, and Rosa stays in her seat."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Groceries everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H15B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Katherine and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the calculation sheets \u2014 the office, covered in numbers."));
			Choice.Response = FString(TEXT("Numbers everywhere. Katherine gathers the right sheets and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Numbers everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H16B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Kepler and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the inkwell \u2014 the study, black."));
			Choice.Response = FString(TEXT("Ink everywhere. Kepler gathers his tables and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Ink everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H17B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Mary and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Kick sand over the fossil bed \u2014 the cliff, a dust cloud."));
			Choice.Response = FString(TEXT("Sand everywhere. Mary covers the fossil and walks on in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Sand everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H18B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Darwin and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the pigeon feed \u2014 the garden, a flurry of wings."));
			Choice.Response = FString(TEXT("Wings everywhere. Darwin gathers his manuscript and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Wings everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H19B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Newton and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Tip the candle \u2014 the college, dark."));
			Choice.Response = FString(TEXT("Darkness fills the college. Newton is led away, safe, in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Darkness everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H1B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step in front of Cai Lun \u2014 face the Squad's man."));
			Choice.Response = FString(TEXT("You step between them. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("The Squad's man sees your face. The Squad will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the ink and the vats \u2014 make a mess, not a fight."));
			Choice.Response = FString(TEXT("Ink everywhere. The court is shouting. Cai Lun slips away in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Ink everywhere. The Squad's man never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H1B.7b"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("give"));
			Choice.Tag = FName(TEXT("give"));
			Choice.Text = FString(TEXT("Give Cai Lun your inkstone \u2014 he signs the presentation with it."));
			Choice.Response = FString(TEXT("He signs with your inkstone. In the present, it sits in the Lakemont library."));
			Choice.Flag = FName(TEXT("inkstone_library"));
			Choice.Followup = FString(TEXT("He signs with your inkstone. In the present, it sits in the Lakemont library."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep"));
			Choice.Tag = FName(TEXT("keep"));
			Choice.Text = FString(TEXT("Keep the inkstone. He has his own."));
			Choice.Response = FString(TEXT("He signs with his own brush. The inkstone stays yours \u2014 and stays out of history."));
			Choice.Flag = FName(TEXT("kept_inkstone"));
			Choice.Followup = FString(TEXT("He signs with his own brush. The inkstone stays yours \u2014 and stays out of history."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H20B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Harriet and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Splash the river water \u2014 the bank, mud and noise."));
			Choice.Response = FString(TEXT("Water everywhere. The agent looks away, and Harriet keeps her lantern."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Water everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H21B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Copernicus and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the star charts \u2014 the study, covered in paper."));
			Choice.Response = FString(TEXT("Charts everywhere. Copernicus gathers his manuscript and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Charts everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H22B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Mendel and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Tip the watering can \u2014 the garden, mud."));
			Choice.Response = FString(TEXT("Mud everywhere. Mendel gathers his notebook and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Mud everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H23B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Pasteur and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the glassware \u2014 the laboratory, a crash of glass."));
			Choice.Response = FString(TEXT("Glass everywhere. Pasteur gathers the vials and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Glass everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H24B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Jane and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the field notes \u2014 the clearing, covered in paper."));
			Choice.Response = FString(TEXT("Paper everywhere. Jane gathers her notebook and walks on in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H25B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Rachel and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the bird counts \u2014 the study, covered in paper."));
			Choice.Response = FString(TEXT("Paper everywhere. Rachel gathers her manuscript and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H26B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Euclid and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the scrolls \u2014 the library, covered in paper."));
			Choice.Response = FString(TEXT("Scrolls everywhere. Euclid gathers his Elements and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Scrolls everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H27B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Pythagoras and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the sand drawings \u2014 the courtyard, covered in sand."));
			Choice.Response = FString(TEXT("Sand everywhere. Pythagoras gathers his tablet and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Sand everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H28B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Fleming and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the culture rack \u2014 the laboratory, covered in glass."));
			Choice.Response = FString(TEXT("Glass everywhere. Fleming gathers his plate and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Glass everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H29B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Salk and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the trial ledgers \u2014 the laboratory, covered in paper."));
			Choice.Response = FString(TEXT("Paper everywhere. Salk gathers his vials and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H2B.4"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_lorenzo"));
			Choice.Tag = FName(TEXT("warn_lorenzo"));
			Choice.Text = FString(TEXT("Warn Lorenzo \u2014 he is the one the Squad wants."));
			Choice.Response = FString(TEXT("You warn him. He listens \u2014 and he lives. That was the job."));
			Choice.Flag = FName(TEXT("warned_lorenzo"));
			Choice.Followup = FString(TEXT("Lorenzo listens \u2014 and he lives. That was the job."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_giuliano"));
			Choice.Tag = FName(TEXT("warn_giuliano"));
			Choice.Text = FString(TEXT("Warn Giuliano \u2014 he is standing closer."));
			Choice.Response = FString(TEXT("You warn him. He nods \u2014 and history takes him anyway. That was never the Squad's doing."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT("Giuliano dies anyway \u2014 history, not the Squad, takes him."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H2B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Lorenzo and the daggers."));
			Choice.Response = FString(TEXT("You step in. A dagger grazes you \u2014 and the assassins see your face."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("A dagger grazes you \u2014 and the assassins see your face."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Shout fire and pull the bell rope \u2014 scatter the crowd."));
			Choice.Response = FString(TEXT("The bell rings. The crowd surges. Lorenzo is pulled into the sacristy."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("The bell rings. The assassins never see you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H30B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Franklin and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Spill the developer trays \u2014 the darkroom, covered in chemicals."));
			Choice.Response = FString(TEXT("Chemicals everywhere. Franklin gathers her film and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Chemicals everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H31B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Bell and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the battery jars \u2014 the workshop, covered in acid and glass."));
			Choice.Response = FString(TEXT("Acid and glass everywhere. Bell gathers his receiver and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Acid and glass everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H32B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Edison and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the chemical jars \u2014 the laboratory, covered in glass."));
			Choice.Response = FString(TEXT("Glass everywhere. Edison gathers his bulb and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Glass everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H33B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between the Wrights and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Kick sand over the rail \u2014 the dunes, covered in sand."));
			Choice.Response = FString(TEXT("Sand everywhere. The Wrights gather their Flyer and walk out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Sand everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H34B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Earhart and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the tool cart \u2014 the field, covered in tools."));
			Choice.Response = FString(TEXT("Tools everywhere. Earhart gathers her logbook and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Tools everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H35B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Armstrong and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the sample bags \u2014 the surface, covered in grey dust."));
			Choice.Response = FString(TEXT("Grey dust everywhere. Armstrong gathers his flight plan and climbs the ladder in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Grey dust everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H36B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Tesla and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the coil spools \u2014 the workshop, covered in copper wire."));
			Choice.Response = FString(TEXT("Copper wire everywhere. Tesla gathers his motor and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Copper wire everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H37B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Babbage and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Scatter the punched cards \u2014 the study, covered in cards."));
			Choice.Response = FString(TEXT("Cards everywhere. Babbage gathers his plans and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Cards everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H38B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Hopper and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Spill the tape reels \u2014 the laboratory, covered in tape."));
			Choice.Response = FString(TEXT("Tape everywhere. Hopper gathers her compiler and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Tape everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H39B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Braille and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the slate frames \u2014 the institute, covered in dots and paper."));
			Choice.Response = FString(TEXT("Paper everywhere. Braille gathers his book and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H3B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Block the stairs \u2014 face the assassins."));
			Choice.Response = FString(TEXT("You block the stairs. They see your face \u2014 and they will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("You block the stairs. They see your face \u2014 and they will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the lanterns \u2014 smoke and shouting, not a fight."));
			Choice.Response = FString(TEXT("Smoke fills the inn. Ryoma slips out the back in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Smoke fills the inn. The assassins never see you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H3B.7b"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("copy"));
			Choice.Tag = FName(TEXT("copy"));
			Choice.Text = FString(TEXT("Copy Ryoma's letter \u2014 take the copy with you."));
			Choice.Response = FString(TEXT("The copy is in your pocket. In the present, the archive has two letters from Ryoma, not one."));
			Choice.Flag = FName(TEXT("ryoma_letter_copy"));
			Choice.Followup = FString(TEXT("The copy is in your pocket. In the present, the archive has two letters from Ryoma."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave"));
			Choice.Tag = FName(TEXT("leave"));
			Choice.Text = FString(TEXT("Leave the letter where it is. It is his, not yours."));
			Choice.Response = FString(TEXT("The letter stays on the table. Some futures you carry, and some you leave where they were written."));
			Choice.Flag = FName(TEXT("left_ryoma_letter"));
			Choice.Followup = FString(TEXT("The letter stays on the table. Some futures you carry, and some you leave where they were written."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H40B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Ride and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Trip the cable reels \u2014 the pad, covered in cable."));
			Choice.Response = FString(TEXT("Cable everywhere. Ride gathers her checklist and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Cable everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H4B.4"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("speak_imhotep"));
			Choice.Tag = FName(TEXT("speak_imhotep"));
			Choice.Text = FString(TEXT("Speak to Imhotep \u2014 tell him someone wants him dead."));
			Choice.Response = FString(TEXT("He looks up from his plan, once. 'Then the plan must outlive me,' he says."));
			Choice.Flag = FName(TEXT("met_imhotep"));
			Choice.Followup = FString(TEXT("'Then the plan must outlive me,' he says. It will."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_overseer"));
			Choice.Tag = FName(TEXT("warn_overseer"));
			Choice.Text = FString(TEXT("Warn the overseer \u2014 double the guard at the gate."));
			Choice.Response = FString(TEXT("The overseer doubles the guard. Imhotep does not look up. The guard is enough."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT("The overseer doubles the guard. Imhotep does not look up."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H4B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Imhotep and the blade."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Tip the limestone block \u2014 a crash, a dust cloud, no fight."));
			Choice.Response = FString(TEXT("Stone crashes. Dust fills the site. Imhotep walks away in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Stone crashes. Dust fills the site. The Squad's man never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H5B.4"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("talk_circles"));
			Choice.Tag = FName(TEXT("talk_circles"));
			Choice.Text = FString(TEXT("Speak to him \u2014 tell him the soldier is coming."));
			Choice.Response = FString(TEXT("'Do not disturb my circles,' he says. Then, quieter: 'Thank you.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_him"));
			Choice.Tag = FName(TEXT("leave_him"));
			Choice.Text = FString(TEXT("Say nothing. Let him finish his circles."));
			Choice.Response = FString(TEXT("You say nothing. He draws, and the sand holds his circles a little longer."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H5B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Archimedes and the sword."));
			Choice.Response = FString(TEXT("You step in. The soldier sees your face \u2014 and he hesitates."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("The soldier sees your face \u2014 and he hesitates."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Throw the mirror \u2014 catch the sun in the soldier's eyes."));
			Choice.Response = FString(TEXT("The sun flashes off the bronze. The soldier blinks \u2014 and the moment passes."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("The sun flashes off the bronze. The soldier never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H5B.7b"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("rub"));
			Choice.Tag = FName(TEXT("rub"));
			Choice.Text = FString(TEXT("Take a rubbing of the circles \u2014 press paper to the sand."));
			Choice.Response = FString(TEXT("The rubbing is in your pocket. In the present, the library has Archimedes' circles, drawn twice."));
			Choice.Flag = FName(TEXT("circle_rubbing_library"));
			Choice.Followup = FString(TEXT("The rubbing is in your pocket. In the present, the library has Archimedes' circles, drawn twice."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave"));
			Choice.Tag = FName(TEXT("leave"));
			Choice.Text = FString(TEXT("Leave the circles untouched. They are his."));
			Choice.Response = FString(TEXT("The circles stay in the sand. The tide of history will take them \u2014 but not today, and not by you."));
			Choice.Flag = FName(TEXT("left_circles"));
			Choice.Followup = FString(TEXT("The circles stay in the sand. The tide of history will take them \u2014 but not today, and not by you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H6B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Hypatia and the mob."));
			Choice.Response = FString(TEXT("You step in. The mob sees your face \u2014 and the Squad's man sees it too."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("The mob sees your face \u2014 and the Squad's man sees it too."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the scroll cart \u2014 paper everywhere, not a fight."));
			Choice.Response = FString(TEXT("Scrolls everywhere. The crowd stops to pick them up. Hypatia slips inside."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Scrolls everywhere. The Squad's man never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H7B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Leonardo and the patron's man."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Tip the easel \u2014 paint and turpentine, everywhere."));
			Choice.Response = FString(TEXT("The workshop is a mess. Leonardo walks out in the confusion, sketches under his arm."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Paint everywhere. The patron's man never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H8B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Ada and the agent."));
			Choice.Response = FString(TEXT("You step in. The agent sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("The agent sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Knock over the inkwell \u2014 the notes are safe, the desk is not."));
			Choice.Response = FString(TEXT("Ink everywhere. Ada gathers her Notes and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Ink everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("H9B.5"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("intervene"));
			Choice.Tag = FName(TEXT("intervene"));
			Choice.Text = FString(TEXT("Step between Marie and the agent."));
			Choice.Response = FString(TEXT("You step in. He sees your face \u2014 and he will remember it."));
			Choice.Flag = FName(TEXT("squad_knows_josh"));
			Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("distract"));
			Choice.Tag = FName(TEXT("distract"));
			Choice.Text = FString(TEXT("Drop the crucible \u2014 a crash, a cloud of steam, no fight."));
			Choice.Response = FString(TEXT("Steam fills the shed. Marie takes the samples and walks out in the confusion."));
			Choice.Flag = FName(TEXT("squad_blind"));
			Choice.Followup = FString(TEXT("Steam everywhere. The agent never sees you."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("I01a"));
		Dialogue.Speaker = FString(TEXT("Eddie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("\"Tell my husband. Tell him someone followed us.\""));
			Choice.Response = FString(TEXT("Eddie: \"I'll tell him myself. First thing.\""));
			Choice.Flag = FName(TEXT("driver_warned"));
			Choice.Followup = FString(TEXT("Eddie will tell Rivers first thing. The grey sedan is on the board now."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("dismiss"));
			Choice.Tag = FName(TEXT("dismiss"));
			Choice.Text = FString(TEXT("\"It's nothing. Just drive.\""));
			Choice.Response = FString(TEXT("Eddie: \"...If you say so, ma'am.\""));
			Choice.Flag = FName(TEXT("driver_dismissed"));
			Choice.Followup = FString(TEXT("Eddie lets it go. The grey sedan stays off the board."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J07.3a"));
		Dialogue.Speaker = FString(TEXT("Neighbour"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_neighbour"));
			Choice.Tag = FName(TEXT("lie_neighbour"));
			Choice.Text = FString(TEXT("Lie. 'I am fine. Just tired. Long day.'"));
			Choice.Response = FString(TEXT("The neighbour nods, unconvinced, and goes back inside. The street flickers behind her. (Flag: lied_neighbour)"));
			Choice.Flag = FName(TEXT("lied_neighbour"));
			Choice.Followup = FString(TEXT("The neighbour goes back inside. The street flickers behind her."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_neighbour"));
			Choice.Tag = FName(TEXT("tell_neighbour"));
			Choice.Text = FString(TEXT("Tell her the truth. 'The world changed. Can't you see it?'"));
			Choice.Response = FString(TEXT("The neighbour stares at you, then at the billboard, then back at you. 'You need sleep, honey.' (Flag: told_neighbour_truth)"));
			Choice.Flag = FName(TEXT("told_neighbour_truth"));
			Choice.Followup = FString(TEXT("She thinks you need sleep. The world changed anyway."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J07.4a"));
		Dialogue.Speaker = FString(TEXT("Survivor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_truth"));
			Choice.Tag = FName(TEXT("tell_truth"));
			Choice.Text = FString(TEXT("Tell him the truth. 'The bombs are still falling. Stay inside.'"));
			Choice.Response = FString(TEXT("The man nods, and stays in the doorway. He believes you, because you did not lie to him. (Flag: told_survivor_truth)"));
			Choice.Flag = FName(TEXT("told_survivor_truth"));
			Choice.Followup = FString(TEXT("The man stays in the doorway. He believes you, because you did not lie to him."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie"));
			Choice.Tag = FName(TEXT("lie"));
			Choice.Text = FString(TEXT("Lie. 'It is over. Go home, it is safe now.'"));
			Choice.Response = FString(TEXT("The man thanks you and steps out into the street. You watch him go, and hope the lie holds. (Flag: lied_survivor)"));
			Choice.Flag = FName(TEXT("lied_survivor"));
			Choice.Followup = FString(TEXT("The man steps out into the street. You hope the lie holds."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J07.5a"));
		Dialogue.Speaker = FString(TEXT("Neighbour"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("knock"));
			Choice.Tag = FName(TEXT("knock"));
			Choice.Text = FString(TEXT("Knock back. 'In here. He is not here, but I will look with you.'"));
			Choice.Response = FString(TEXT("The neighbour presses her hand to the door. 'Thank you. Thank you for answering.' (Flag: knocked_neighbour_door)"));
			Choice.Flag = FName(TEXT("knocked_neighbour_door"));
			Choice.Followup = FString(TEXT("The neighbour presses her hand to the door. She believes you, because you answered."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pass_by"));
			Choice.Tag = FName(TEXT("pass_by"));
			Choice.Text = FString(TEXT("Let her pass. Say nothing, and let the knock fade."));
			Choice.Response = FString(TEXT("The knock fades down the street. She will keep looking alone. (Flag: passed_neighbour_door)"));
			Choice.Flag = FName(TEXT("passed_neighbour_door"));
			Choice.Followup = FString(TEXT("The knock fades down the street. She keeps looking alone."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J08.5"));
		Dialogue.Speaker = FString(TEXT("Squad Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. You are Unit 14. You do what you are told."));
			Choice.Response = FString(TEXT("The leader nods. 'Good. Stay cold.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_what_you_saw"));
			Choice.Tag = FName(TEXT("say_what_you_saw"));
			Choice.Text = FString(TEXT("Say what you saw: a child, in the flash. It was wrong."));
			Choice.Response = FString(TEXT("The leader looks at you for a long time. 'It is war. Remember that.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J08.5a"));
		Dialogue.Speaker = FString(TEXT("Squad Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him: a child, in the flash. It was wrong."));
			Choice.Response = FString(TEXT("The leader listens, then nods once. 'Then we carry it. Together, or not at all.' (Flag: told_squad_flash)"));
			Choice.Flag = FName(TEXT("told_squad_flash"));
			Choice.Followup = FString(TEXT("The leader carries it. The Squad never forgets what one of its own said."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_cold"));
			Choice.Tag = FName(TEXT("stay_cold"));
			Choice.Text = FString(TEXT("Stay cold. 'I saw what I needed to see. Nothing more.'"));
			Choice.Response = FString(TEXT("The leader nods. 'Good. Stay cold. That is the job.' (Flag: stayed_cold_squad)"));
			Choice.Flag = FName(TEXT("stayed_cold_squad"));
			Choice.Followup = FString(TEXT("Silence. The leader files it away, and the flash stays yours alone."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J08.6a"));
		Dialogue.Speaker = FString(TEXT("Squad Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_hands"));
			Choice.Tag = FName(TEXT("ask_hands"));
			Choice.Text = FString(TEXT("Ask. 'What did his hands do in there?'"));
			Choice.Response = FString(TEXT("The leader does not look at you. 'What hands do. What they have always done.' (Flag: asked_rivers_hands)"));
			Choice.Flag = FName(TEXT("asked_rivers_hands"));
			Choice.Followup = FString(TEXT("The leader does not look at you. What hands do. What they have always done."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_silent"));
			Choice.Tag = FName(TEXT("stay_silent"));
			Choice.Text = FString(TEXT("Stay silent. Let the question sit unasked."));
			Choice.Response = FString(TEXT("The leader nods, once. Silence is an answer too, in this unit. (Flag: stayed_silent_rivers)"));
			Choice.Flag = FName(TEXT("stayed_silent_rivers"));
			Choice.Followup = FString(TEXT("The leader nods, once. Silence is an answer too, in this unit."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J09.1"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("dylan_birthday"));
			Choice.Tag = FName(TEXT("dylan_birthday"));
			Choice.Text = FString(TEXT("Dylan \u2014 your birthday is the day the bodega burned in the other timeline."));
			Choice.Response = FString(TEXT("Dylan: 'How do you know that? Nobody knows that.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ava_ice_cream"));
			Choice.Tag = FName(TEXT("ava_ice_cream"));
			Choice.Text = FString(TEXT("Ava \u2014 violet and mint ice cream. Our first date."));
			Choice.Response = FString(TEXT("Ava: 'I never told anyone about that. I never told ANYONE.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("charlie_joke"));
			Choice.Tag = FName(TEXT("charlie_joke"));
			Choice.Text = FString(TEXT("Charlie \u2014 you are the only one of us who would joke right now."));
			Choice.Response = FString(TEXT("Charlie: 'Okay. That is actually funny. Who are you?'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 3;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J09.1a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("side_dylan"));
			Choice.Tag = FName(TEXT("side_dylan"));
			Choice.Text = FString(TEXT("Side with Dylan. 'Not now, Charlie. We are not okay yet.'"));
			Choice.Response = FString(TEXT("Dylan exhales. 'Thank you.' Charlie goes quiet \u2014 and remembers you said it. (Flag: sided_dylan_ch9)"));
			Choice.Flag = FName(TEXT("sided_dylan_ch9"));
			Choice.Followup = FString(TEXT("Dylan remembers you stood with him. Charlie remembers it too."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("back_charlie"));
			Choice.Tag = FName(TEXT("back_charlie"));
			Choice.Text = FString(TEXT("Back Charlie's joke. 'Let him joke. It is the only normal thing left.'"));
			Choice.Response = FString(TEXT("Charlie grins, relieved. Dylan rolls his eyes \u2014 and remembers you said it. (Flag: backed_charlie_ch9)"));
			Choice.Flag = FName(TEXT("backed_charlie_ch9"));
			Choice.Followup = FString(TEXT("Charlie remembers you laughed. Dylan remembers it too."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J09.3"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("she_remembers"));
			Choice.Tag = FName(TEXT("she_remembers"));
			Choice.Text = FString(TEXT("Ava \u2014 you half-remember me. Say what you remember."));
			Choice.Response = FString(TEXT("Ava: 'A boy. A bodega. I do not know why I know that.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_it_go"));
			Choice.Tag = FName(TEXT("let_it_go"));
			Choice.Text = FString(TEXT("Let it go. She will remember when she is ready."));
			Choice.Response = FString(TEXT("Ava looks at you for a long time. Then she passes out."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J09.4a"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_history"));
			Choice.Tag = FName(TEXT("tell_history"));
			Choice.Text = FString(TEXT("Tell her the old history. 'Yesterday it said fifty colonies. Today it says something else.'"));
			Choice.Response = FString(TEXT("Ava stares at the page, then at you. 'Then the book is wrong, or the world is.' (Flag: told_ava_old_history)"));
			Choice.Flag = FName(TEXT("told_ava_old_history"));
			Choice.Followup = FString(TEXT("Ava stares at the page. The book is wrong, or the world is."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_it"));
			Choice.Tag = FName(TEXT("keep_it"));
			Choice.Text = FString(TEXT("Keep it to yourself. 'It is just a textbook, Ava. Forget it.'"));
			Choice.Response = FString(TEXT("Ava closes the book, unconvinced. She will ask again. She always does. (Flag: kept_old_history)"));
			Choice.Flag = FName(TEXT("kept_old_history"));
			Choice.Followup = FString(TEXT("Ava closes the book, unconvinced. She will ask again."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J09.4b"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_radio"));
			Choice.Tag = FName(TEXT("tell_radio"));
			Choice.Text = FString(TEXT("Tell them. 'It is the old anthem. The world that had fifty colonies.'"));
			Choice.Response = FString(TEXT("Charlie stares at the radio. 'Then the radio is wrong, or the world is.' (Flag: told_radio_broadcast)"));
			Choice.Flag = FName(TEXT("told_radio_broadcast"));
			Choice.Followup = FString(TEXT("Charlie stares at the radio. The radio is wrong, or the world is."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_radio"));
			Choice.Tag = FName(TEXT("keep_radio"));
			Choice.Text = FString(TEXT("Keep it to yourself. Turn the dial until it is only static."));
			Choice.Response = FString(TEXT("Charlie watches you turn the dial. 'You heard something, Josh. I saw your face.' (Flag: kept_radio_quiet)"));
			Choice.Flag = FName(TEXT("kept_radio_quiet"));
			Choice.Followup = FString(TEXT("Charlie watches you turn the dial. You heard something, and he saw your face."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J09.4c"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("trust_river"));
			Choice.Tag = FName(TEXT("trust_river"));
			Choice.Text = FString(TEXT("Trust the river. 'If it is not on their map, it is ours.'"));
			Choice.Response = FString(TEXT("Charlie nods at the water. 'Then the river is ours. I will remember you said that.' (Flag: trusted_river)"));
			Choice.Flag = FName(TEXT("trusted_river"));
			Choice.Followup = FString(TEXT("Charlie nods at the water. The river is ours now."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("fear_river"));
			Choice.Tag = FName(TEXT("fear_river"));
			Choice.Text = FString(TEXT("Call it a trap. 'A river with no map is a river with no way back.'"));
			Choice.Response = FString(TEXT("Charlie looks at the water differently. 'Then we do not trust it. We watch it.' (Flag: feared_river_trap)"));
			Choice.Flag = FName(TEXT("feared_river_trap"));
			Choice.Followup = FString(TEXT("Charlie watches the river, and does not trust it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J10.3a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_car"));
			Choice.Tag = FName(TEXT("the_car"));
			Choice.Text = FString(TEXT("Promise him the car: 'The Echo is safe. Nobody takes it.'"));
			Choice.Response = FString(TEXT("Rivers: 'Good. The car matters. The car is the whole plan.' His grip loosens."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("him"));
			Choice.Tag = FName(TEXT("him"));
			Choice.Text = FString(TEXT("Promise him: 'You are safe. We are getting you out.'"));
			Choice.Response = FString(TEXT("Rivers: 'Then drive. Drive like the war depends on it.' His grip loosens."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J10.8"));
		Dialogue.Speaker = FString(TEXT("Squad Medic"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_truth"));
			Choice.Tag = FName(TEXT("the_truth"));
			Choice.Text = FString(TEXT("Tell him the truth: you drove, he seized, the convoy held."));
			Choice.Response = FString(TEXT("Rivers: 'Then we are still in this. Good. Drive.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("not_yet"));
			Choice.Tag = FName(TEXT("not_yet"));
			Choice.Text = FString(TEXT("Tell him to rest. The gates are ahead, the helicopter is over us."));
			Choice.Response = FString(TEXT("Rivers closes his eyes. 'Wake me at the gates.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J10.8a"));
		Dialogue.Speaker = FString(TEXT("Squad Medic"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("help_medic"));
			Choice.Tag = FName(TEXT("help_medic"));
			Choice.Text = FString(TEXT("Help the medic. 'Tell me what to hold.'"));
			Choice.Response = FString(TEXT("The medic puts your hands where they need to be. 'Hold his head. Keep it still.' (Flag: helped_medic_driver)"));
			Choice.Flag = FName(TEXT("helped_medic_driver"));
			Choice.Followup = FString(TEXT("Your hands are where the medic put them. The driver is still breathing."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_rivers"));
			Choice.Tag = FName(TEXT("stay_rivers"));
			Choice.Text = FString(TEXT("Stay with Rivers. 'The driver can wait. Rivers cannot.'"));
			Choice.Response = FString(TEXT("The medic nods, tired. 'Rivers first. The driver is strong.' (Flag: stayed_with_rivers)"));
			Choice.Flag = FName(TEXT("stayed_with_rivers"));
			Choice.Followup = FString(TEXT("Rivers first. The driver is strong, and the medic knows it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J10.8b"));
		Dialogue.Speaker = FString(TEXT("Squad Medic"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_name"));
			Choice.Tag = FName(TEXT("ask_name"));
			Choice.Text = FString(TEXT("Ask. 'What is his name? Tell me his name.'"));
			Choice.Response = FString(TEXT("The medic does not look up. 'Vic. His name is Vic. Remember it.' (Flag: asked_driver_name)"));
			Choice.Flag = FName(TEXT("asked_driver_name"));
			Choice.Followup = FString(TEXT("The medic does not look up. Vic. His name is Vic. Remember it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_stranger"));
			Choice.Tag = FName(TEXT("let_stranger"));
			Choice.Text = FString(TEXT("Let him stay a stranger. 'Names make it worse. Keep working.'"));
			Choice.Response = FString(TEXT("The medic nods. 'Then he is just the driver. That is easier, and it is not.' (Flag: let_driver_stranger)"));
			Choice.Flag = FName(TEXT("let_driver_stranger"));
			Choice.Followup = FString(TEXT("The medic nods. Then he is just the driver. That is easier, and it is not."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J11.2b"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_ava_mark"));
			Choice.Tag = FName(TEXT("let_ava_mark"));
			Choice.Text = FString(TEXT("Let Ava mark it. 'Your map. Your pencil.'"));
			Choice.Response = FString(TEXT("Ava: 'Good. Now it is a plan, not a guess.' (Flag: ava_marked_map)"));
			Choice.Flag = FName(TEXT("ava_marked_map"));
			Choice.Followup = FString(TEXT("Ava's marks are on the plan now. The map remembers her hand."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("mark_it_yourself"));
			Choice.Tag = FName(TEXT("mark_it_yourself"));
			Choice.Text = FString(TEXT("Mark it yourself. 'I have stared at this building for years.'"));
			Choice.Response = FString(TEXT("Ava: 'Fine. But my mark was better.' (Flag: josh_marked_map)"));
			Choice.Flag = FName(TEXT("josh_marked_map"));
			Choice.Followup = FString(TEXT("Your marks are on the plan. Ava lets you have this one."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J11.2c"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("name_spot"));
			Choice.Tag = FName(TEXT("name_spot"));
			Choice.Text = FString(TEXT("Name it. 'The junction. If the patrol turns there, we are caught.'"));
			Choice.Response = FString(TEXT("Ava nods. 'Then we plan for it. A named weak spot is a strong spot.' (Flag: named_weak_spot)"));
			Choice.Flag = FName(TEXT("named_weak_spot"));
			Choice.Followup = FString(TEXT("Ava nods. A named weak spot is a strong spot."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("trust_plan"));
			Choice.Tag = FName(TEXT("trust_plan"));
			Choice.Text = FString(TEXT("Trust the plan. 'It will hold. We have rehearsed it twice.'"));
			Choice.Response = FString(TEXT("Ava folds the map. 'Then it holds. I trust you more than the map.' (Flag: trusted_plan_blind)"));
			Choice.Flag = FName(TEXT("trusted_plan_blind"));
			Choice.Followup = FString(TEXT("Ava folds the map. She trusts you more than the map."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J11.3"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("protest_now"));
			Choice.Tag = FName(TEXT("protest_now"));
			Choice.Text = FString(TEXT("March now, with whoever we have."));
			Choice.Response = FString(TEXT("Dylan: 'Two hundred people against a fortress? We need the F.A.R.'"));
			Choice.Flag = FName(TEXT("distraction_protest_now"));
			Choice.Followup = FString(TEXT("The protest is the distraction. Small, but loud."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("far_first"));
			Choice.Tag = FName(TEXT("far_first"));
			Choice.Text = FString(TEXT("Go to the F.A.R. first. We need the protest to be thousands."));
			Choice.Response = FString(TEXT("Charlie: 'The F.A.R. it is. They have the numbers.'"));
			Choice.Flag = FName(TEXT("distraction_far_first"));
			Choice.Followup = FString(TEXT("The F.A.R. backs the march. The crowd will be thousands."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J11.3a"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ava_carries"));
			Choice.Tag = FName(TEXT("ava_carries"));
			Choice.Text = FString(TEXT("Ava carries the list. 'She does not lose things.'"));
			Choice.Response = FString(TEXT("Dylan: 'She never loses anything. That is why it is hers.' (Flag: carried_list_ava)"));
			Choice.Flag = FName(TEXT("carried_list_ava"));
			Choice.Followup = FString(TEXT("The list is in Ava's pocket. She never loses anything."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("charlie_carries"));
			Choice.Tag = FName(TEXT("charlie_carries"));
			Choice.Text = FString(TEXT("Charlie carries the list. 'He will make it a joke, and keep it safe anyway.'"));
			Choice.Response = FString(TEXT("Dylan: 'He will keep it safe. Jokes are how he carries things.' (Flag: carried_list_charlie)"));
			Choice.Flag = FName(TEXT("carried_list_charlie"));
			Choice.Followup = FString(TEXT("The list is in Charlie's pocket. Jokes are how he carries things."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J11.3b"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("sewer_route"));
			Choice.Tag = FName(TEXT("sewer_route"));
			Choice.Text = FString(TEXT("Keep the sewer plan. 'The roofs are exposed. The sewers are ours.'"));
			Choice.Response = FString(TEXT("Charlie: 'Fine. But when it floods, I get to say I told you so.' (Flag: chose_sewer_route)"));
			Choice.Flag = FName(TEXT("chose_sewer_route"));
			Choice.Followup = FString(TEXT("The sewers it is. Charlie notes, for the record, that he warned you."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("roof_route"));
			Choice.Tag = FName(TEXT("roof_route"));
			Choice.Text = FString(TEXT("Take Charlie's roof route. 'He is right. The sewers flood.'"));
			Choice.Response = FString(TEXT("Charlie: 'Yes! Roofs. I knew you would come around.' (Flag: chose_roof_route)"));
			Choice.Flag = FName(TEXT("chose_roof_route"));
			Choice.Followup = FString(TEXT("The roofs it is. Charlie grins. The plan goes over, not under."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J12.1a"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_more"));
			Choice.Tag = FName(TEXT("ask_more"));
			Choice.Text = FString(TEXT("Ask him to tell you. 'I want to know. Before the van comes.'"));
			Choice.Response = FString(TEXT("Dylan: 'After. If there is an after.' He does not tell you \u2014 but he almost did. (Flag: dylan_opened_up)"));
			Choice.Flag = FName(TEXT("dylan_opened_up"));
			Choice.Followup = FString(TEXT("Dylan almost told you. In Miami, he will finish the sentence."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("save_it"));
			Choice.Tag = FName(TEXT("save_it"));
			Choice.Text = FString(TEXT("Tell him to save it. 'After. Tell me after, when we are out.'"));
			Choice.Response = FString(TEXT("Dylan nods. 'After.' He holds onto that word like a rope. (Flag: dylan_saved_it)"));
			Choice.Flag = FName(TEXT("dylan_saved_it"));
			Choice.Followup = FString(TEXT("Dylan holds onto the word 'after'. In Miami, after arrives."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J12.3"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("dylan_parents"));
			Choice.Tag = FName(TEXT("dylan_parents"));
			Choice.Text = FString(TEXT("Ask about Dylan's parents."));
			Choice.Response = FString(TEXT("F.A.R. leader: 'The war took them. Dylan does not talk about it. Now you know why he fights.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_plan"));
			Choice.Tag = FName(TEXT("the_plan"));
			Choice.Text = FString(TEXT("Ask about the plan, not the past."));
			Choice.Response = FString(TEXT("F.A.R. leader: 'The plan is the protest. The protest is the plan.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J12.3a"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_rig"));
			Choice.Tag = FName(TEXT("tell_rig"));
			Choice.Text = FString(TEXT("Tell her about the rig. 'In the car. In the yard. It hums.'"));
			Choice.Response = FString(TEXT("The leader goes very still. 'Then the war just changed shape. Keep it close.' (Flag: told_leader_rig)"));
			Choice.Flag = FName(TEXT("told_leader_rig"));
			Choice.Followup = FString(TEXT("The leader knows about the rig now. The war changed shape."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_quiet"));
			Choice.Tag = FName(TEXT("keep_quiet"));
			Choice.Text = FString(TEXT("Keep it quiet. 'Nothing you need to know yet.'"));
			Choice.Response = FString(TEXT("The leader watches you for a long moment, then lets it go. 'Secrets keep, kid. For now.' (Flag: kept_rig_quiet)"));
			Choice.Flag = FName(TEXT("kept_rig_quiet"));
			Choice.Followup = FString(TEXT("The rig stays your secret. For now."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J12.3b"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("swear_plan"));
			Choice.Tag = FName(TEXT("swear_plan"));
			Choice.Text = FString(TEXT("Swear on the plan. 'The plan is real. I stake everything on it.'"));
			Choice.Response = FString(TEXT("The leader studies you. 'The plan is all we have. If you lie about it, we all pay.' (Flag: swore_on_plan)"));
			Choice.Flag = FName(TEXT("swore_on_plan"));
			Choice.Followup = FString(TEXT("The plan is all we have. The leader lets it stand."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("swear_ava"));
			Choice.Tag = FName(TEXT("swear_ava"));
			Choice.Text = FString(TEXT("Swear on Ava's name. 'On Ava. On the girl who built the rig.'"));
			Choice.Response = FString(TEXT("The leader goes quiet. 'You swore on a person, not a plan. That counts for more.' (Flag: swore_on_ava)"));
			Choice.Flag = FName(TEXT("swore_on_ava"));
			Choice.Followup = FString(TEXT("You swore on a person, not a plan. That counts for more."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J12.3c"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_light"));
			Choice.Tag = FName(TEXT("leave_light"));
			Choice.Text = FString(TEXT("Leave it on. 'Let them see us. We are not hiding tonight.'"));
			Choice.Response = FString(TEXT("The leader smiles, tired. 'Then we are a lighthouse. Let them come.' (Flag: left_warehouse_light)"));
			Choice.Flag = FName(TEXT("left_warehouse_light"));
			Choice.Followup = FString(TEXT("The leader smiles, tired. Then we are a lighthouse. Let them come."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("kill_light"));
			Choice.Tag = FName(TEXT("kill_light"));
			Choice.Text = FString(TEXT("Kill it. 'Dark is safer. We work in the dark.'"));
			Choice.Response = FString(TEXT("The leader pulls the chain. 'Dark it is. The snow will hide the rest.' (Flag: killed_warehouse_light)"));
			Choice.Flag = FName(TEXT("killed_warehouse_light"));
			Choice.Followup = FString(TEXT("The leader pulls the chain. Dark it is. The snow will hide the rest."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J12.3d"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wind_clock"));
			Choice.Tag = FName(TEXT("wind_clock"));
			Choice.Text = FString(TEXT("Wind it. 'The ferry leaves on time. That matters.'"));
			Choice.Response = FString(TEXT("The leader winds the key. 'Then the river runs on time, and the people know when to come.' (Flag: wound_clock_forward)"));
			Choice.Flag = FName(TEXT("wound_clock_forward"));
			Choice.Followup = FString(TEXT("The ferry leaves on time. The people know when to come."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_stop"));
			Choice.Tag = FName(TEXT("let_stop"));
			Choice.Text = FString(TEXT("Let it stop. 'A stopped clock tells no one the time.'"));
			Choice.Response = FString(TEXT("The leader pockets the key. 'Then the ferry leaves when it leaves. No one will know.' (Flag: let_clock_stop)"));
			Choice.Flag = FName(TEXT("let_clock_stop"));
			Choice.Followup = FString(TEXT("The ferry leaves when it leaves. No one will know."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13.1b"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_name"));
			Choice.Tag = FName(TEXT("ask_name"));
			Choice.Text = FString(TEXT("Ask his name. 'Tell us. So somebody remembers.'"));
			Choice.Response = FString(TEXT("Dylan: 'His name is Marek. Remember it. The memorial will need it.' (Flag: soldier_named)"));
			Choice.Flag = FName(TEXT("soldier_named"));
			Choice.Followup = FString(TEXT("Marek. The memorial will need it, and now it has it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("save_breath"));
			Choice.Tag = FName(TEXT("save_breath"));
			Choice.Text = FString(TEXT("Tell him to save his breath. 'Rest. We will do the remembering.'"));
			Choice.Response = FString(TEXT("Dylan: 'He nods. Somebody will remember anyway. That is what we are for.' (Flag: soldier_unnamed)"));
			Choice.Flag = FName(TEXT("soldier_unnamed"));
			Choice.Followup = FString(TEXT("He rests. Somebody will remember anyway \u2014 that is what the crew is for."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13.2a"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("confide"));
			Choice.Tag = FName(TEXT("confide"));
			Choice.Text = FString(TEXT("Confide in him. 'I am scared. There. I said it.'"));
			Choice.Response = FString(TEXT("Dylan: 'Good. Scared is honest. Now we go.' (Flag: dylan_smoke_confided)"));
			Choice.Flag = FName(TEXT("dylan_smoke_confided"));
			Choice.Followup = FString(TEXT("Dylan carries what you said in the smoke. It is his now too."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_quiet"));
			Choice.Tag = FName(TEXT("stay_quiet"));
			Choice.Text = FString(TEXT("Keep it for after. 'After. Tell me after, when we are out.'"));
			Choice.Response = FString(TEXT("Dylan: 'After. He holds onto that word like a rope.' (Flag: dylan_smoke_silent)"));
			Choice.Flag = FName(TEXT("dylan_smoke_silent"));
			Choice.Followup = FString(TEXT("After. Dylan holds onto the word, and the smoke, and the plan."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13.3"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 10.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_truth"));
			Choice.Tag = FName(TEXT("the_truth"));
			Choice.Text = FString(TEXT("Tell him the truth: Rivers caused the war, and you can prove it."));
			Choice.Response = FString(TEXT("The knife lowers, a fraction. 'Prove it. One fact. Now.'"));
			Choice.Flag = FName(TEXT("knife_standoff_survived"));
			Choice.Followup = FString(TEXT("The knife lowers. He believes you \u2014 for now."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_plan"));
			Choice.Tag = FName(TEXT("the_plan"));
			Choice.Text = FString(TEXT("Tell him the plan: the protest, the sewers, the lab."));
			Choice.Response = FString(TEXT("The knife lowers, a fraction. 'A protest? Against THAT? You are either brave or stupid.'"));
			Choice.Flag = FName(TEXT("knife_standoff_survived"));
			Choice.Followup = FString(TEXT("The knife lowers. The plan is on."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("dylan"));
			Choice.Tag = FName(TEXT("dylan"));
			Choice.Text = FString(TEXT("Say Dylan's name. He vouches for you."));
			Choice.Response = FString(TEXT("Dylan: 'He is with me.' The knife lowers."));
			Choice.Flag = FName(TEXT("knife_standoff_survived"));
			Choice.Followup = FString(TEXT("Dylan vouches for you. The knife lowers."));
			Choice.ChoiceIndex = 3;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13.3a"));
		Dialogue.Speaker = FString(TEXT("Squad Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_proof"));
			Choice.Tag = FName(TEXT("the_proof"));
			Choice.Text = FString(TEXT("Give him proof: the bodega, the fire, the date the war started."));
			Choice.Response = FString(TEXT("The leader: 'Nobody knows that date. Nobody alive.' The knife is away."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_crew"));
			Choice.Tag = FName(TEXT("the_crew"));
			Choice.Text = FString(TEXT("Point at the crew: 'They trust me. That is the proof.'"));
			Choice.Response = FString(TEXT("The leader looks at Dylan, at Charlie, at Ava. 'They do. That is strange.' The knife is away."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13.3b"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("give_yours"));
			Choice.Tag = FName(TEXT("give_yours"));
			Choice.Text = FString(TEXT("Give yours first. 'Josh. My name is Josh.'"));
			Choice.Response = FString(TEXT("FAR Leader: 'Josh. Good. A name is a start.' (Flag: josh_named_first)"));
			Choice.Flag = FName(TEXT("josh_named_first"));
			Choice.Followup = FString(TEXT("Josh. The leader has your name now, and the plan has two people in it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("hold_back"));
			Choice.Tag = FName(TEXT("hold_back"));
			Choice.Text = FString(TEXT("Hold yours back. 'Names are earned here. I will keep mine for now.'"));
			Choice.Response = FString(TEXT("FAR Leader: 'Fair. Names are earned here. Keep yours until you have earned mine.' (Flag: josh_held_name)"));
			Choice.Flag = FName(TEXT("josh_held_name"));
			Choice.Followup = FString(TEXT("Names are earned here. Yours stays yours, for now."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13.3c"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("share_coffee"));
			Choice.Tag = FName(TEXT("share_coffee"));
			Choice.Text = FString(TEXT("Share it. 'Two cups. We watch together, warm.'"));
			Choice.Response = FString(TEXT("Charlie pours, careful. 'To the wall, then. And to not freezing.' (Flag: shared_guard_coffee)"));
			Choice.Flag = FName(TEXT("shared_guard_coffee"));
			Choice.Followup = FString(TEXT("Charlie pours, careful. To the wall, then. And to not freezing."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_watch"));
			Choice.Tag = FName(TEXT("keep_watch"));
			Choice.Text = FString(TEXT("Keep watch. 'Drink it yourself. I will watch the gate.'"));
			Choice.Response = FString(TEXT("Charlie nods, and drinks alone. 'Then I owe you a warm night, Josh.' (Flag: kept_watch_coffee)"));
			Choice.Flag = FName(TEXT("kept_watch_coffee"));
			Choice.Followup = FString(TEXT("Charlie nods, and drinks alone. Then I owe you a warm night, Josh."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13B.1b"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("trust_charlie"));
			Choice.Tag = FName(TEXT("trust_charlie"));
			Choice.Text = FString(TEXT("Trust Charlie. 'He wired it. It holds.'"));
			Choice.Response = FString(TEXT("Charlie grins. 'See? I told you. My wires never fail. Except that once.' (Flag: trusted_charlie_wires)"));
			Choice.Flag = FName(TEXT("trusted_charlie_wires"));
			Choice.Followup = FString(TEXT("Charlie's wires hold. Mostly."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("trust_ava"));
			Choice.Tag = FName(TEXT("trust_ava"));
			Choice.Text = FString(TEXT("Trust Ava. 'Rewire it her way. She caught the cross.'"));
			Choice.Response = FString(TEXT("Ava takes the wires without a word and redoes them in half the time. 'There. Now it holds.' (Flag: trusted_ava_wires)"));
			Choice.Flag = FName(TEXT("trusted_ava_wires"));
			Choice.Followup = FString(TEXT("Ava rewired it in half the time. Now it holds."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13B.2a"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("dont_wait"));
			Choice.Tag = FName(TEXT("dont_wait"));
			Choice.Text = FString(TEXT("Say 'do not wait up.' 'If I am not back by dark, go without me.'"));
			Choice.Response = FString(TEXT("Ava laughs, and it does not quite land. 'Do not wait up. As if we would.' (Flag: said_dont_wait)"));
			Choice.Flag = FName(TEXT("said_dont_wait"));
			Choice.Followup = FString(TEXT("Do not wait up. The rig hums, and the past waits."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("promise_return"));
			Choice.Tag = FName(TEXT("promise_return"));
			Choice.Text = FString(TEXT("Promise to come back. 'I will come back. I swear it.'"));
			Choice.Response = FString(TEXT("Ava holds your arm. 'You promise, and I hold you to it. Come back, Josh.' (Flag: promised_to_return)"));
			Choice.Flag = FName(TEXT("promised_to_return"));
			Choice.Followup = FString(TEXT("You promised. Ava holds you to it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13B.2b"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("for_her"));
			Choice.Tag = FName(TEXT("for_her"));
			Choice.Text = FString(TEXT("For her. 'We saved it for your mom's voice.'"));
			Choice.Response = FString(TEXT("Ava goes quiet. 'Then it was worth it. Whatever else it is, it was worth it.' (Flag: saved_bell_for_her)"));
			Choice.Flag = FName(TEXT("saved_bell_for_her"));
			Choice.Followup = FString(TEXT("Ava holds the wire a moment longer. It was worth it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("for_war"));
			Choice.Tag = FName(TEXT("for_war"));
			Choice.Text = FString(TEXT("For the war. 'The Squad would have used the silence.'"));
			Choice.Response = FString(TEXT("Ava nods, slowly. 'Then we saved a weapon, not a voice. I will live with that.' (Flag: saved_bell_for_war)"));
			Choice.Flag = FName(TEXT("saved_bell_for_war"));
			Choice.Followup = FString(TEXT("Ava nods, slowly. A weapon, not a voice."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13B.2c"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("light_point"));
			Choice.Tag = FName(TEXT("light_point"));
			Choice.Text = FString(TEXT("The light is the point. 'A bulb that stays lit is a promise.'"));
			Choice.Response = FString(TEXT("Dylan smiles at the lamp. 'Then we saved a promise. I can live with that.' (Flag: told_dylan_light)"));
			Choice.Flag = FName(TEXT("told_dylan_light"));
			Choice.Followup = FString(TEXT("Dylan smiles at the lamp. A promise, kept lit."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("light_dark"));
			Choice.Tag = FName(TEXT("light_dark"));
			Choice.Text = FString(TEXT("The light just makes the dark easier to see."));
			Choice.Response = FString(TEXT("Dylan looks at the dark beyond the lamp. 'Then we saved a lamp, not the light.' (Flag: kept_light_dark)"));
			Choice.Flag = FName(TEXT("kept_light_dark"));
			Choice.Followup = FString(TEXT("Dylan looks at the dark beyond the lamp."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13B.2d"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("sky_everyone"));
			Choice.Tag = FName(TEXT("sky_everyone"));
			Choice.Text = FString(TEXT("The sky belongs to everyone. 'Even them \u2014 it has to.'"));
			Choice.Response = FString(TEXT("Charlie looks up. 'Then we saved the sky for everyone. That is a bigger thing than I thought.' (Flag: told_charlie_sky)"));
			Choice.Flag = FName(TEXT("told_charlie_sky"));
			Choice.Followup = FString(TEXT("Charlie looks up. The sky, for everyone."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("squad_flies"));
			Choice.Tag = FName(TEXT("squad_flies"));
			Choice.Text = FString(TEXT("Admit it. 'The Squad will fly too. We know that.'"));
			Choice.Response = FString(TEXT("Charlie stops sketching. 'Then we gave them wings. I hope we also gave them a reason not to use them.' (Flag: admitted_squad_flies)"));
			Choice.Flag = FName(TEXT("admitted_squad_flies"));
			Choice.Followup = FString(TEXT("Charlie stops sketching. Wings, for both sides."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13B.2e"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("promise_count"));
			Choice.Tag = FName(TEXT("promise_count"));
			Choice.Text = FString(TEXT("Promise it. 'The dead will be counted. I swear it.'"));
			Choice.Response = FString(TEXT("Charlie breathes out. 'Then the ledger is safe, and so are the names in it.' (Flag: promised_count_dead)"));
			Choice.Flag = FName(TEXT("promised_count_dead"));
			Choice.Followup = FString(TEXT("Charlie breathes out. The names stay counted."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_keep"));
			Choice.Tag = FName(TEXT("let_keep"));
			Choice.Text = FString(TEXT("Let them keep it. 'A ledger is not worth a life.'"));
			Choice.Response = FString(TEXT("Charlie looks away. 'Then the dead stay uncounted. I hope the ledger was worth it.' (Flag: let_squad_keep_ledger)"));
			Choice.Flag = FName(TEXT("let_squad_keep_ledger"));
			Choice.Followup = FString(TEXT("Charlie looks away. The dead stay uncounted."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13C.3a"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("fly_with"));
			Choice.Tag = FName(TEXT("fly_with"));
			Choice.Text = FString(TEXT("Fly with her. 'No one should cross an ocean alone.'"));
			Choice.Response = FString(TEXT("Ava smiles. 'Then we fly with her. That is the whole point of a crew.' (Flag: would_fly_with_her)"));
			Choice.Flag = FName(TEXT("would_fly_with_her"));
			Choice.Followup = FString(TEXT("Ava smiles. A crew crosses together."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("fly_alone"));
			Choice.Tag = FName(TEXT("fly_alone"));
			Choice.Text = FString(TEXT("Let her fly alone. 'Some crossings are meant to be alone.'"));
			Choice.Response = FString(TEXT("Ava looks at the sky. 'Then she crossed it alone, and we only watched. I hope that was enough.' (Flag: let_her_fly_alone)"));
			Choice.Flag = FName(TEXT("let_her_fly_alone"));
			Choice.Followup = FString(TEXT("Ava looks at the sky. Alone, and crossed."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13C.3b"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("step_point"));
			Choice.Tag = FName(TEXT("step_point"));
			Choice.Text = FString(TEXT("The step was the point. 'One small step, and everything after it.'"));
			Choice.Response = FString(TEXT("Dylan grins. 'Then the step was everything. I like that version.' (Flag: told_dylan_step)"));
			Choice.Flag = FName(TEXT("told_dylan_step"));
			Choice.Followup = FString(TEXT("Dylan grins. The step was everything."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("no_need"));
			Choice.Tag = FName(TEXT("no_need"));
			Choice.Text = FString(TEXT("It never needed us. 'The landing would have happened anyway.'"));
			Choice.Response = FString(TEXT("Dylan looks down. 'Then we saved nothing, and only watched. I will think about that.' (Flag: told_dylan_no_need)"));
			Choice.Flag = FName(TEXT("told_dylan_no_need"));
			Choice.Followup = FString(TEXT("Dylan looks down. Saved nothing, only watched."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13C.3c"));
		Dialogue.Speaker = FString(TEXT("FAR Leader"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("take_scrip"));
			Choice.Tag = FName(TEXT("take_scrip"));
			Choice.Text = FString(TEXT("Take it. 'Bandages and food. We need both.'"));
			Choice.Response = FString(TEXT("The leader presses it into your hand. 'Then it is yours. Spend it on staying alive.' (Flag: took_scrip)"));
			Choice.Flag = FName(TEXT("took_scrip"));
			Choice.Followup = FString(TEXT("The leader presses it into your hand. Spend it on staying alive."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("refuse_scrip"));
			Choice.Tag = FName(TEXT("refuse_scrip"));
			Choice.Text = FString(TEXT("Refuse it. 'I did not save the telephone for money.'"));
			Choice.Response = FString(TEXT("The leader pockets it again. 'Then you work for free, and the safe house eats anyway.' (Flag: refused_scrip)"));
			Choice.Flag = FName(TEXT("refused_scrip"));
			Choice.Followup = FString(TEXT("The leader pockets it again. The safe house eats anyway."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13C.3d"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("set_far"));
			Choice.Tag = FName(TEXT("set_far"));
			Choice.Text = FString(TEXT("Set FAR's type. 'Let them read ours for once.'"));
			Choice.Response = FString(TEXT("Dylan folds the proof. 'Then the town reads ours. I hope they believe it.' (Flag: set_far_type)"));
			Choice.Flag = FName(TEXT("set_far_type"));
			Choice.Followup = FString(TEXT("Dylan folds the proof. The town reads ours."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("set_squad"));
			Choice.Tag = FName(TEXT("set_squad"));
			Choice.Text = FString(TEXT("Set the Squad's. 'Stay hidden. Live to print another day.'"));
			Choice.Response = FString(TEXT("Dylan nods, slowly. 'Then we hide in their words. I hope no one reads them twice.' (Flag: set_squad_type)"));
			Choice.Flag = FName(TEXT("set_squad_type"));
			Choice.Followup = FString(TEXT("Dylan nods, slowly. Hidden in their words."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J13C.3e"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_ice"));
			Choice.Tag = FName(TEXT("leave_ice"));
			Choice.Text = FString(TEXT("Leave it with the keeper. 'The cold is his. It stays his.'"));
			Choice.Response = FString(TEXT("Charlie nods. 'Then the keeper keeps the cold, and the Squad goes without.' (Flag: left_ice_keeper)"));
			Choice.Flag = FName(TEXT("left_ice_keeper"));
			Choice.Followup = FString(TEXT("Charlie nods. The keeper keeps the cold."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("take_ice"));
			Choice.Tag = FName(TEXT("take_ice"));
			Choice.Text = FString(TEXT("Take it for the safe house. 'We need it more than he does.'"));
			Choice.Response = FString(TEXT("Charlie looks at his hands. 'Then the keeper is short, and we are cold in a warmer room.' (Flag: took_ice_short_keeper)"));
			Choice.Flag = FName(TEXT("took_ice_short_keeper"));
			Choice.Followup = FString(TEXT("Charlie looks at his hands. The keeper is short."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J14.1a"));
		Dialogue.Speaker = FString(TEXT("Marcher"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("hold_line"));
			Choice.Tag = FName(TEXT("hold_line"));
			Choice.Text = FString(TEXT("Tell her to hold the line. 'Stay with the crowd. I will be back.'"));
			Choice.Response = FString(TEXT("The marcher nods and turns back to the crowd. 'We will hold it. Go.' (Flag: told_marcher_hold)"));
			Choice.Flag = FName(TEXT("told_marcher_hold"));
			Choice.Followup = FString(TEXT("The crowd holds the line. You go under."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_plan"));
			Choice.Tag = FName(TEXT("tell_plan"));
			Choice.Text = FString(TEXT("Tell her the plan. 'We are going under. The lab. The portal.'"));
			Choice.Response = FString(TEXT("The marcher goes quiet, then squeezes your arm. 'Then go. We will carry it up here.' (Flag: told_marcher_plan)"));
			Choice.Flag = FName(TEXT("told_marcher_plan"));
			Choice.Followup = FString(TEXT("The marcher carries the plan up top. You carry it under."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J14.2a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_wall"));
			Choice.Tag = FName(TEXT("the_wall"));
			Choice.Text = FString(TEXT("Ask about the wall. Who did he lose to it?"));
			Choice.Response = FString(TEXT("The guide: 'My brother. He climbed it, in S2. The wall was not there then. It is now.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_sewers"));
			Choice.Tag = FName(TEXT("the_sewers"));
			Choice.Text = FString(TEXT("Ask about the sewers. Why stay down here?"));
			Choice.Response = FString(TEXT("The guide: 'Down here, the city cannot rewrite me. The water remembers what the streets forget.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J14.4a"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("go_now"));
			Choice.Tag = FName(TEXT("go_now"));
			Choice.Text = FString(TEXT("Go now. 'The patrol turns in a minute. Move.'"));
			Choice.Response = FString(TEXT("Dylan is already moving. 'A minute is all we need if we move like we mean it.' (Flag: went_now)"));
			Choice.Flag = FName(TEXT("went_now"));
			Choice.Followup = FString(TEXT("A minute is all you need, if you move like you mean it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wait_patrol"));
			Choice.Tag = FName(TEXT("wait_patrol"));
			Choice.Text = FString(TEXT("Wait for the patrol to pass. 'Patience. Walk in like we belong.'"));
			Choice.Response = FString(TEXT("Dylan puts a hand on your shoulder. 'Patience, Josh. Then we walk in.' (Flag: waited_patrol)"));
			Choice.Flag = FName(TEXT("waited_patrol"));
			Choice.Followup = FString(TEXT("The patrol passes. Then you walk in like you belong."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J14.4b"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("go_first"));
			Choice.Tag = FName(TEXT("go_first"));
			Choice.Text = FString(TEXT("Go first. 'I know the route. Follow my light.'"));
			Choice.Response = FString(TEXT("Dylan grips your shoulder. 'Then go. We are right behind you.' (Flag: went_first_manhole)"));
			Choice.Flag = FName(TEXT("went_first_manhole"));
			Choice.Followup = FString(TEXT("Dylan grips your shoulder. Then go. We are right behind you."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("send_charlie"));
			Choice.Tag = FName(TEXT("send_charlie"));
			Choice.Text = FString(TEXT("Send Charlie first. 'He is quieter. He goes, then we follow.'"));
			Choice.Response = FString(TEXT("Charlie grins, and drops in. 'Quieter. Remember you said that.' (Flag: sent_charlie_first)"));
			Choice.Flag = FName(TEXT("sent_charlie_first"));
			Choice.Followup = FString(TEXT("Charlie grins, and drops in. Quieter. Remember you said that."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J15.2a"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("east_hall"));
			Choice.Tag = FName(TEXT("east_hall"));
			Choice.Text = FString(TEXT("Take the east hall. 'Two guards. We can pass them.'"));
			Choice.Response = FString(TEXT("Ava, on comms. 'East it is. Walk when I say walk.' (Flag: chose_east_hall)"));
			Choice.Flag = FName(TEXT("chose_east_hall"));
			Choice.Followup = FString(TEXT("East hall. Two guards. Ava walks you through."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("west_hall"));
			Choice.Tag = FName(TEXT("west_hall"));
			Choice.Text = FString(TEXT("Take the west hall. 'One guard, one camera. Quieter.'"));
			Choice.Response = FString(TEXT("Ava, on comms. 'West it is. One camera, and I own it.' (Flag: chose_west_hall)"));
			Choice.Flag = FName(TEXT("chose_west_hall"));
			Choice.Followup = FString(TEXT("West hall. One camera, and Ava owns it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J15.3a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("love_you_too"));
			Choice.Tag = FName(TEXT("love_you_too"));
			Choice.Text = FString(TEXT("'I love you too.'"));
			Choice.Response = FString(TEXT("Ava: 'Violet and mint. Remember that. Remember me like that.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_on_the_line"));
			Choice.Tag = FName(TEXT("stay_on_the_line"));
			Choice.Text = FString(TEXT("'Stay on the line. Just stay on the line.'"));
			Choice.Response = FString(TEXT("Ava: 'I am here. I am right here.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J16.1b"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_echo"));
			Choice.Tag = FName(TEXT("keep_echo"));
			Choice.Text = FString(TEXT("Keep the echo. 'Play it again. Once more.'"));
			Choice.Response = FString(TEXT("Charlie: 'She says she loves you. Every time. She says it every time.' (Flag: ava_echo_kept)"));
			Choice.Flag = FName(TEXT("ava_echo_kept"));
			Choice.Followup = FString(TEXT("Her voice, kept. The reset world still hears it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_go"));
			Choice.Tag = FName(TEXT("let_go"));
			Choice.Text = FString(TEXT("Let it go. 'Once was enough. She said it. That is enough.'"));
			Choice.Response = FString(TEXT("Charlie: 'He stops the playback. The hall is quiet, and that is the answer.' (Flag: ava_echo_let_go)"));
			Choice.Flag = FName(TEXT("ava_echo_let_go"));
			Choice.Followup = FString(TEXT("Once was enough. The hall is quiet, and that is the answer."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J16.2a"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("hum_along"));
			Choice.Tag = FName(TEXT("hum_along"));
			Choice.Text = FString(TEXT("Hum along. 'It is terrible music. Hum it anyway.'"));
			Choice.Response = FString(TEXT("Charlie: 'See? Even the elevator cannot stop us now.' (Flag: charlie_hummed)"));
			Choice.Flag = FName(TEXT("charlie_hummed"));
			Choice.Followup = FString(TEXT("The elevator music, hummed by two. The crew is still laughing."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay_quiet"));
			Choice.Tag = FName(TEXT("stay_quiet"));
			Choice.Text = FString(TEXT("Stay quiet. 'Save it. We will need the laugh later.'"));
			Choice.Response = FString(TEXT("Charlie: 'He keeps humming, quietly, for both of you.' (Flag: charlie_silent)"));
			Choice.Flag = FName(TEXT("charlie_silent"));
			Choice.Followup = FString(TEXT("Charlie hums for both of you. Quietly. That counts."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J16.3a"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("joke"));
			Choice.Tag = FName(TEXT("joke"));
			Choice.Text = FString(TEXT("Joke. 'Race you to the lab. Loser buys the victory dinner.'"));
			Choice.Response = FString(TEXT("Charlie laughs, out of breath. 'You are on. And I am buying nothing, because I am winning.' (Flag: charlie_stairs_joke)"));
			Choice.Flag = FName(TEXT("charlie_stairs_joke"));
			Choice.Followup = FString(TEXT("The laugh is saved for later. The stairs are climbed now."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("quiet"));
			Choice.Tag = FName(TEXT("quiet"));
			Choice.Text = FString(TEXT("Stay quiet. 'Save it. Breathe. The lab is one floor up.'"));
			Choice.Response = FString(TEXT("Charlie nods and saves it, breathing hard. The laugh waits for later. (Flag: charlie_stairs_quiet)"));
			Choice.Flag = FName(TEXT("charlie_stairs_quiet"));
			Choice.Followup = FString(TEXT("Breathe. The lab is one floor up."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J17.1"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_bodega"));
			Choice.Tag = FName(TEXT("the_bodega"));
			Choice.Text = FString(TEXT("Show him the bodega. Your dad, alive, because of what he did \u2014 and the war, because of what he did."));
			Choice.Response = FString(TEXT("Rivers: 'I... I remember the bodega. I remember all of it.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("isabella"));
			Choice.Tag = FName(TEXT("isabella"));
			Choice.Text = FString(TEXT("Show him Isabella. The wife he saved, and the world he broke to do it."));
			Choice.Response = FString(TEXT("Rivers: 'Isabella... I did this for her. Look what I did for her.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J17.1a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_cough"));
			Choice.Tag = FName(TEXT("the_cough"));
			Choice.Text = FString(TEXT("Show him the cough. She was sick, and he loved her anyway."));
			Choice.Response = FString(TEXT("Rivers: 'She coughed. I told her it was nothing. It was never nothing.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_speech"));
			Choice.Tag = FName(TEXT("the_speech"));
			Choice.Text = FString(TEXT("Show him the speech. 'I could tell' \u2014 she wrote it herself."));
			Choice.Response = FString(TEXT("Rivers: 'She wrote it. I just said it. I never told her it was hers.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J17.1b"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("accept"));
			Choice.Tag = FName(TEXT("accept"));
			Choice.Text = FString(TEXT("Accept it. 'I hear you. That is all I can give you.'"));
			Choice.Response = FString(TEXT("Rivers: 'Thank you. I did not expect that, and I needed it.' (Flag: accepted_rivers_apology)"));
			Choice.Flag = FName(TEXT("accepted_rivers_apology"));
			Choice.Followup = FString(TEXT("He heard you. The apology landed, and the lab is quieter for it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("refuse"));
			Choice.Tag = FName(TEXT("refuse"));
			Choice.Text = FString(TEXT("Refuse it. 'Sorry does not bring anyone back.'"));
			Choice.Response = FString(TEXT("Rivers: 'No. It does not. I know.' (Flag: refused_rivers_apology)"));
			Choice.Flag = FName(TEXT("refused_rivers_apology"));
			Choice.Followup = FString(TEXT("He nods. Sorry does not bring anyone back, and he knows it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J17.2b"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_date"));
			Choice.Tag = FName(TEXT("tell_date"));
			Choice.Text = FString(TEXT("Tell him. 'The date is wrong. 1992 on the dial, 1989 on the wall. I do not know which one is real.'"));
			Choice.Response = FString(TEXT("Dylan stares at the dial. 'Then we jump into the wrong year together. That is the plan now.' (Flag: told_dylan_date_wrong)"));
			Choice.Flag = FName(TEXT("told_dylan_date_wrong"));
			Choice.Followup = FString(TEXT("Dylan stares at the dial. Then we jump into the wrong year together."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_date"));
			Choice.Tag = FName(TEXT("keep_date"));
			Choice.Text = FString(TEXT("Say nothing. 'It is the date we have. We jump.'"));
			Choice.Response = FString(TEXT("Dylan watches you, and says nothing back. The portal hums, and waits. (Flag: kept_date_quiet)"));
			Choice.Flag = FName(TEXT("kept_date_quiet"));
			Choice.Followup = FString(TEXT("Dylan watches you, and says nothing back. The portal hums, and waits."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J17.3a"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wait_for_him"));
			Choice.Tag = FName(TEXT("wait_for_him"));
			Choice.Text = FString(TEXT("Wait for him. 'He will come. Give him a second.'"));
			Choice.Response = FString(TEXT("Charlie looks at the portal, then at you, then steps forward. 'Okay. Okay. Let us go.' (Flag: waited_charlie_portal)"));
			Choice.Flag = FName(TEXT("waited_charlie_portal"));
			Choice.Followup = FString(TEXT("Charlie steps through on his own. That matters."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("push_him_in"));
			Choice.Tag = FName(TEXT("push_him_in"));
			Choice.Text = FString(TEXT("Push him in, gently. 'In you go. I will be right behind you.'"));
			Choice.Response = FString(TEXT("Charlie yelps as you push him through, then laughs on the other side. 'You pushed me!' (Flag: pushed_charlie_portal)"));
			Choice.Flag = FName(TEXT("pushed_charlie_portal"));
			Choice.Followup = FString(TEXT("Charlie goes through laughing. You are right behind him."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J18.2a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("listen"));
			Choice.Tag = FName(TEXT("listen"));
			Choice.Text = FString(TEXT("Just listen. Do not interrupt him."));
			Choice.Response = FString(TEXT("Dylan: 'They died in the first year. I never said it out loud until now.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay"));
			Choice.Tag = FName(TEXT("stay"));
			Choice.Text = FString(TEXT("Stay with him. 'I am here. Take your time.'"));
			Choice.Response = FString(TEXT("Dylan: 'You said after. This is after.' He tells you everything."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J18.3a"));
		Dialogue.Speaker = FString(TEXT("Cashier"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_her"));
			Choice.Tag = FName(TEXT("ask_her"));
			Choice.Text = FString(TEXT("Ask her what she told him. 'What did you say to the man in the coat?'"));
			Choice.Response = FString(TEXT("The cashier looks at you for a long time. 'I told him three boys bought clothes. That is all I know.' (Flag: asked_cashier)"));
			Choice.Flag = FName(TEXT("asked_cashier"));
			Choice.Followup = FString(TEXT("Three boys bought clothes. That is all she knows."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_her"));
			Choice.Tag = FName(TEXT("leave_her"));
			Choice.Text = FString(TEXT("Leave her be. 'She has seen enough today.'"));
			Choice.Response = FString(TEXT("You walk out and let her keep her shop, and her quiet. She watches you go. (Flag: left_cashier)"));
			Choice.Flag = FName(TEXT("left_cashier"));
			Choice.Followup = FString(TEXT("Her shop, her quiet. You leave both alone."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J18.3b"));
		Dialogue.Speaker = FString(TEXT("Cashier"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_cash"));
			Choice.Tag = FName(TEXT("keep_cash"));
			Choice.Text = FString(TEXT("Keep the cash. 'We need it for the library. She will never miss it.'"));
			Choice.Response = FString(TEXT("The cashier turns back to the counter. Three boys bought clothes, and the jar was empty. (Flag: kept_tip_cash)"));
			Choice.Flag = FName(TEXT("kept_tip_cash"));
			Choice.Followup = FString(TEXT("The jar was empty when she looked. That is all she knows."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("return_cash"));
			Choice.Tag = FName(TEXT("return_cash"));
			Choice.Text = FString(TEXT("Put it back. 'It was never ours. Put it in the jar.'"));
			Choice.Response = FString(TEXT("The cashier watches you, surprised. 'Maybe you three are not the trouble I thought.' (Flag: returned_tip_cash)"));
			Choice.Flag = FName(TEXT("returned_tip_cash"));
			Choice.Followup = FString(TEXT("You put it back. Maybe you three are not the trouble she thought."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J18.3c"));
		Dialogue.Speaker = FString(TEXT("Charlie"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lamp_lit"));
			Choice.Tag = FName(TEXT("lamp_lit"));
			Choice.Text = FString(TEXT("It was lit. 'Every night. The log proves it.'"));
			Choice.Response = FString(TEXT("Charlie smiles. 'Then the lamp was lit, and someone was watching. That is enough.' (Flag: told_daughter_lamp_lit)"));
			Choice.Flag = FName(TEXT("told_daughter_lamp_lit"));
			Choice.Followup = FString(TEXT("Charlie smiles. The lamp was lit."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lamp_dark"));
			Choice.Tag = FName(TEXT("lamp_dark"));
			Choice.Text = FString(TEXT("It was never lit. 'The log is a story, not a light.'"));
			Choice.Response = FString(TEXT("Charlie goes quiet. 'Then the log is a lie, and she kept it anyway. I will not tell her.' (Flag: told_daughter_lamp_dark)"));
			Choice.Flag = FName(TEXT("told_daughter_lamp_dark"));
			Choice.Followup = FString(TEXT("Charlie goes quiet. The log is a lie she kept anyway."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J19.1a"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_lockers"));
			Choice.Tag = FName(TEXT("ask_lockers"));
			Choice.Text = FString(TEXT("Ask the kid by the lockers. 'He knows everybody.'"));
			Choice.Response = FString(TEXT("Dylan nods toward the lockers. 'He talks to anybody. Start there.' (Flag: asked_locker_kid)"));
			Choice.Flag = FName(TEXT("asked_locker_kid"));
			Choice.Followup = FString(TEXT("The kid by the lockers knows everybody. Start there."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_teacher"));
			Choice.Tag = FName(TEXT("ask_teacher"));
			Choice.Text = FString(TEXT("Ask the teacher at the desk. 'She has taught him since he was eleven.'"));
			Choice.Response = FString(TEXT("Dylan lowers his voice. 'She will know where he hides. Ask her.' (Flag: asked_teacher)"));
			Choice.Flag = FName(TEXT("asked_teacher"));
			Choice.Followup = FString(TEXT("The teacher has taught Rivers since he was eleven. She will know."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J19.2"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("kill_him"));
			Choice.Tag = FName(TEXT("kill_him"));
			Choice.Text = FString(TEXT("Kill him. He becomes the man who breaks the world."));
			Choice.Response = FString(TEXT("Dylan: 'Do it, then. If that is what we came for.' (Recorded \u2014 outcome not decided.)"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("spare_him"));
			Choice.Tag = FName(TEXT("spare_him"));
			Choice.Text = FString(TEXT("Spare him. Killing a kid makes us the Death Squad."));
			Choice.Response = FString(TEXT("Charlie: 'We are not them. We never were.' (Recorded \u2014 outcome not decided.)"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("talk_to_him"));
			Choice.Tag = FName(TEXT("talk_to_him"));
			Choice.Text = FString(TEXT("Talk to him. He is a nerd in a library, not a monster yet."));
			Choice.Response = FString(TEXT("Ava would have said: talk to him. (Recorded \u2014 outcome not decided.)"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 3;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J19.2a"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_doubt"));
			Choice.Tag = FName(TEXT("leave_doubt"));
			Choice.Text = FString(TEXT("Leave the doubt standing. 'We decide in the library. Not here.'"));
			Choice.Response = FString(TEXT("Dylan nods, unsatisfied, and follows you down the hall. The doubt walks with him. (Flag: dylan_doubt_unanswered)"));
			Choice.Flag = FName(TEXT("dylan_doubt_unanswered"));
			Choice.Followup = FString(TEXT("The doubt walks with him down the hall."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("answer_doubt"));
			Choice.Tag = FName(TEXT("answer_doubt"));
			Choice.Text = FString(TEXT("Answer it. 'We are not them. We never were. That is the whole point.'"));
			Choice.Response = FString(TEXT("Dylan exhales, and the doubt leaves him. 'Right. We are not them. Let us go.' (Flag: dylan_doubt_answered)"));
			Choice.Flag = FName(TEXT("dylan_doubt_answered"));
			Choice.Followup = FString(TEXT("We are not them. Dylan goes into the library knowing why."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J19.3a"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("laugh"));
			Choice.Tag = FName(TEXT("laugh"));
			Choice.Text = FString(TEXT("Laugh. It is the bravest thing you have done all game."));
			Choice.Response = FString(TEXT("Charlie: 'See? Still funny. Even now. Especially now.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("not_yet"));
			Choice.Tag = FName(TEXT("not_yet"));
			Choice.Text = FString(TEXT("'Not yet, Charlie. We are not done yet.'"));
			Choice.Response = FString(TEXT("Charlie: 'I know. But if we are \u2014 it was a good run, huh?'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J9B.2a"));
		Dialogue.Speaker = FString(TEXT("Sewer Guide"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("promise_passage"));
			Choice.Tag = FName(TEXT("promise_passage"));
			Choice.Text = FString(TEXT("Promise him passage. 'When this is over, you are out of the city. My word.'"));
			Choice.Response = FString(TEXT("The guide studies you for a long moment, then nods. 'Passage. I will hold you to it.' (Flag: guide_promised_passage)"));
			Choice.Flag = FName(TEXT("guide_promised_passage"));
			Choice.Followup = FString(TEXT("Passage. The guide will hold you to it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("promise_medicine"));
			Choice.Tag = FName(TEXT("promise_medicine"));
			Choice.Text = FString(TEXT("Promise him medicine. 'My crew has a clinic. Your people get seen first.'"));
			Choice.Response = FString(TEXT("The guide's shoulders drop. 'Medicine. Not promises. You are the first person to offer something real.' (Flag: guide_promised_medicine)"));
			Choice.Flag = FName(TEXT("guide_promised_medicine"));
			Choice.Followup = FString(TEXT("Medicine, not promises. The guide remembers what you offered."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J9B.3a"));
		Dialogue.Speaker = FString(TEXT("Survivor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("take_letter"));
			Choice.Tag = FName(TEXT("take_letter"));
			Choice.Text = FString(TEXT("Take the letter. 'I will carry it across the district.'"));
			Choice.Response = FString(TEXT("The survivor presses the folded letter into your hand. 'She will know the handwriting.' (Flag: took_survivor_letter)"));
			Choice.Flag = FName(TEXT("took_survivor_letter"));
			Choice.Followup = FString(TEXT("The letter is in your pocket. Across the district, someone is waiting for it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_letter"));
			Choice.Tag = FName(TEXT("leave_letter"));
			Choice.Text = FString(TEXT("Leave it. 'I cannot carry it. I am sorry.'"));
			Choice.Response = FString(TEXT("The survivor folds the letter away again. Some letters are better lost than carried. (Flag: left_survivor_letter)"));
			Choice.Flag = FName(TEXT("left_survivor_letter"));
			Choice.Followup = FString(TEXT("The letter stays with its writer. Some letters are better lost."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("J9B.3b"));
		Dialogue.Speaker = FString(TEXT("Dylan"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("carry_list"));
			Choice.Tag = FName(TEXT("carry_list"));
			Choice.Text = FString(TEXT("Carry it. 'I am going that way. I will carry the names.'"));
			Choice.Response = FString(TEXT("The survivor presses the list into your hand. 'They will know the handwriting.' (Flag: carried_shelter_list)"));
			Choice.Flag = FName(TEXT("carried_shelter_list"));
			Choice.Followup = FString(TEXT("The survivor presses the list into your hand. They will know the handwriting."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_list"));
			Choice.Tag = FName(TEXT("leave_list"));
			Choice.Text = FString(TEXT("Leave it. 'I cannot carry it. I am sorry.'"));
			Choice.Response = FString(TEXT("The survivor folds the list away again. Some lists are better carried by the people who wrote them. (Flag: left_shelter_list)"));
			Choice.Flag = FName(TEXT("left_shelter_list"));
			Choice.Followup = FString(TEXT("The survivor folds the list away again. Some lists are better carried by the people who wrote them."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("JE.1b"));
		Dialogue.Speaker = FString(TEXT("Mom"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_truth"));
			Choice.Tag = FName(TEXT("tell_truth"));
			Choice.Text = FString(TEXT("Tell her the truth. 'I was gone for years, Mom. I was in another world.'"));
			Choice.Response = FString(TEXT("Mom holds your face. 'Tell me, Josh. I can take it. I have taken worse.' (Flag: told_mom_truth)"));
			Choice.Flag = FName(TEXT("told_mom_truth"));
			Choice.Followup = FString(TEXT("Mom holds your face. She can take it. She has taken worse."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_school"));
			Choice.Tag = FName(TEXT("say_school"));
			Choice.Text = FString(TEXT("Say 'school.' 'I was at school, Mom. Just school.'"));
			Choice.Response = FString(TEXT("Mom smiles, a little sad. 'School. That is what you always say.' (Flag: told_mom_school)"));
			Choice.Flag = FName(TEXT("told_mom_school"));
			Choice.Followup = FString(TEXT("School. That is what you always say, and it is what she believes."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("JE.2"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 10.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_speech"));
			Choice.Tag = FName(TEXT("the_speech"));
			Choice.Text = FString(TEXT("Give the speech. Word for word, as Rivers gave it."));
			Choice.Response = FString(TEXT("'We are here to save 1.35 million lives.' The crowd rises."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("your_own"));
			Choice.Tag = FName(TEXT("your_own"));
			Choice.Text = FString(TEXT("Give your own speech. The same car, a different reason."));
			Choice.Response = FString(TEXT("'We are here because someone remembered.' The crowd rises."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("JE.3"));
		Dialogue.Speaker = FString(TEXT("Ava"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("i_could_tell"));
			Choice.Tag = FName(TEXT("i_could_tell"));
			Choice.Text = FString(TEXT("'I could tell.'"));
			Choice.Response = FString(TEXT("Ava smiles. The credits roll."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Just hold her hand."));
			Choice.Response = FString(TEXT("The credits roll."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("JE.8"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_hello"));
			Choice.Tag = FName(TEXT("say_hello"));
			Choice.Text = FString(TEXT("Say hello. You are not hiding anymore."));
			Choice.Response = FString(TEXT("'I know you,' they say. 'You were there. In the past. I remember the face.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_walking"));
			Choice.Tag = FName(TEXT("keep_walking"));
			Choice.Text = FString(TEXT("Keep walking. Some faces are better left unknown."));
			Choice.Response = FString(TEXT("You keep walking. The stranger watches you go, and says nothing."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("P02"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 10.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("P02.1"));
			Choice.Tag = FName(TEXT("hopeful"));
			Choice.Text = FString(TEXT("Lead with the lives saved"));
			Choice.Response = FString(TEXT("Rivers: \"...saving 1.35 million lives.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("P02.2"));
			Choice.Tag = FName(TEXT("hopeful"));
			Choice.Text = FString(TEXT("Lead with the future"));
			Choice.Response = FString(TEXT("Rivers: \"...a safer future for our children.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("P02a"));
		Dialogue.Speaker = FString(TEXT("Marlow"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("announce"));
			Choice.Tag = FName(TEXT("announce"));
			Choice.Text = FString(TEXT("Announce the full release tomorrow"));
			Choice.Response = FString(TEXT("Marlow: \"Tomorrow. The orders won't wait.\""));
			Choice.Flag = FName(TEXT("board_announce_now"));
			Choice.Followup = FString(TEXT("Marlow: \"Tomorrow. The board will hold you to that.\""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("hold"));
			Choice.Tag = FName(TEXT("hold"));
			Choice.Text = FString(TEXT("Hold for a safety review first"));
			Choice.Response = FString(TEXT("Marlow: \"A review? The market will eat us alive. But \u2014 noted.\""));
			Choice.Flag = FName(TEXT("board_hold_release"));
			Choice.Followup = FString(TEXT("Marlow: \"A review. The board will not forget you asked for one.\""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("P04"));
		Dialogue.Speaker = FString(TEXT("Assistant"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("P04.1"));
			Choice.Tag = FName(TEXT("driven"));
			Choice.Text = FString(TEXT("Announce the board meeting tomorrow"));
			Choice.Response = FString(TEXT("Assistant: \"Tomorrow, then. Full release.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("P04.2"));
			Choice.Tag = FName(TEXT("driven"));
			Choice.Text = FString(TEXT("Wait a week"));
			Choice.Response = FString(TEXT("Assistant: \"A week? The orders won't wait. Tomorrow.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("P05"));
		Dialogue.Speaker = FString(TEXT("Isabella"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("P05.1"));
			Choice.Tag = FName(TEXT("tender"));
			Choice.Text = FString(TEXT("\"You look beautiful tonight.\""));
			Choice.Response = FString(TEXT("Isabella: \"Flattery. I could tell you wrote it yourself.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("P05.2"));
			Choice.Tag = FName(TEXT("tender"));
			Choice.Text = FString(TEXT("\"Are you feeling okay? We can leave early.\""));
			Choice.Response = FString(TEXT("Isabella: \"Stay. Go show them the man I fell in love with.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_FAR_CONVOY.B2"));
		Dialogue.Speaker = FString(TEXT("FAR Commander"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ambush"));
			Choice.Tag = FName(TEXT("ambush"));
			Choice.Text = FString(TEXT("Ambush the convoy."));
			Choice.Response = FString(TEXT("You take the supplies. The Squad will come looking."));
			Choice.Flag = FName(TEXT("convoy_ambush"));
			Choice.Followup = FString(TEXT("FAR: the supplies are ours. The Squad will come looking \u2014 be ready."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("sabotage"));
			Choice.Tag = FName(TEXT("sabotage"));
			Choice.Text = FString(TEXT("Sabotage the road and walk away."));
			Choice.Response = FString(TEXT("The convoy never arrives. Nobody knows why."));
			Choice.Flag = FName(TEXT("convoy_sabotage"));
			Choice.Followup = FString(TEXT("FAR: the convoy never arrived. Nobody knows why. That is the point."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_FAR_POSTERS.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Tell him the truth \u2014 the posters worked, the city saw."));
			Choice.Response = FString(TEXT("He grins. 'Then I will print more.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_printing"));
			Choice.Tag = FName(TEXT("keep_printing"));
			Choice.Text = FString(TEXT("Tell him to keep printing \u2014 the wall comes down one poster at a time."));
			Choice.Response = FString(TEXT("He nods. The press is already warm."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_FAR_WALL.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Tell them the truth \u2014 the wall is not the city."));
			Choice.Response = FString(TEXT("The crowd cheers. The truth, said plainly, is the whole speech."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("calm"));
			Choice.Tag = FName(TEXT("calm"));
			Choice.Text = FString(TEXT("Tell them to hold \u2014 no charge, no run, just hold."));
			Choice.Response = FString(TEXT("The crowd holds. Calm, said plainly, is also the whole speech."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_HUB_RECRUIT.B2"));
		Dialogue.Speaker = FString(TEXT("FAR Recruiter"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Tell them the truth \u2014 the city is theirs, and the wall is not."));
			Choice.Response = FString(TEXT("The crowd cheers. The truth, said plainly, is the whole speech."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("hope"));
			Choice.Tag = FName(TEXT("hope"));
			Choice.Text = FString(TEXT("Tell them what comes after \u2014 a city without the wall."));
			Choice.Response = FString(TEXT("The crowd cheers. Hope, said plainly, is also the whole speech."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_HUB_RECRUIT.B5"));
		Dialogue.Speaker = FString(TEXT("FAR Commander"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("carry"));
			Choice.Tag = FName(TEXT("carry"));
			Choice.Text = FString(TEXT("Carry the banner \u2014 walk at the front, and say nothing."));
			Choice.Response = FString(TEXT("The commander nods. The banner is yours. The march follows it."));
			Choice.Flag = FName(TEXT("recruit_carried_banner"));
			Choice.Followup = FString(TEXT("The banner is yours. The march follows it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("speak"));
			Choice.Tag = FName(TEXT("speak"));
			Choice.Text = FString(TEXT("Speak for the march \u2014 the wall is not the city."));
			Choice.Response = FString(TEXT("The commander hands you the megaphone. 'Then speak,' she says. 'They are listening.'"));
			Choice.Flag = FName(TEXT("recruit_spoke_for_march"));
			Choice.Followup = FString(TEXT("The megaphone is yours. The march has a voice now."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_HUB_RESCUE.B5"));
		Dialogue.Speaker = FString(TEXT("FAR Medic"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("stay"));
			Choice.Tag = FName(TEXT("stay"));
			Choice.Text = FString(TEXT("Stay with the medic \u2014 carry, and keep carrying."));
			Choice.Response = FString(TEXT("The medic nods. 'Then we carry together,' she says. 'That is the whole job.'"));
			Choice.Flag = FName(TEXT("rescue_stayed_with_medic"));
			Choice.Followup = FString(TEXT("You carry together. That is the whole job."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lead"));
			Choice.Tag = FName(TEXT("lead"));
			Choice.Text = FString(TEXT("Lead the line \u2014 stand where the Squad can see you."));
			Choice.Response = FString(TEXT("The medic looks at you a long moment. 'Then you lead,' she says. 'I will follow.'"));
			Choice.Flag = FName(TEXT("rescue_led_the_line"));
			Choice.Followup = FString(TEXT("You lead the line. The Squad sees you \u2014 and the line holds anyway."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_HUB_SURVIVORS.B2"));
		Dialogue.Speaker = FString(TEXT("Survivor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Ask her straight \u2014 what happened to Dylan's parents?"));
			Choice.Response = FString(TEXT("She tells you straight. They stayed, and they hid three families in their basement."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("gentle"));
			Choice.Tag = FName(TEXT("gentle"));
			Choice.Text = FString(TEXT("Ask her gently \u2014 she has been through enough."));
			Choice.Response = FString(TEXT("She tells you anyway. Some stories need telling, even when they hurt."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_LAB_CAMPUS.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask her what the records were for."));
			Choice.Response = FString(TEXT("'They tested on us,' she says. 'The names are the proof.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("plead"));
			Choice.Tag = FName(TEXT("plead"));
			Choice.Text = FString(TEXT("Ask her to leave with you \u2014 the Squad will come for the archive."));
			Choice.Response = FString(TEXT("'I know,' she says. 'I am already gone, on paper.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_LAB_COURIER.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pay"));
			Choice.Tag = FName(TEXT("pay"));
			Choice.Text = FString(TEXT("Pay the doorman. He saw the flash \u2014 buy his silence."));
			Choice.Response = FString(TEXT("He takes the money. He forgets the lab door exists."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn him \u2014 the Squad is coming for the lab next."));
			Choice.Response = FString(TEXT("He nods. He will not be at the door tonight."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_LAB_GHOST.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell"));
			Choice.Tag = FName(TEXT("tell"));
			Choice.Text = FString(TEXT("Tell him what it is \u2014 a prototype Echo engine."));
			Choice.Response = FString(TEXT("Witmore, quiet: \"Then it is real. Bring it to me.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn him \u2014 it hums like the substation, and it should not."));
			Choice.Response = FString(TEXT("Witmore: \"Then do not switch it on. Bring it to me, off.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_LAB_HARBOR.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pay"));
			Choice.Tag = FName(TEXT("pay"));
			Choice.Text = FString(TEXT("Pay the dockworker. He saw you \u2014 buy his silence."));
			Choice.Response = FString(TEXT("He takes the money. He forgets the pier lab exists."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn him \u2014 the Squad is coming for the pier next."));
			Choice.Response = FString(TEXT("He nods. He will not be on the pier tonight."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_LAB_MEDIC.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("thank"));
			Choice.Tag = FName(TEXT("thank"));
			Choice.Text = FString(TEXT("Thank her \u2014 she let the medic out, and that took more courage than the escape."));
			Choice.Response = FString(TEXT("'Somebody had to,' she says. 'The records are the lab's own words.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn her \u2014 the Squad will come for the ward next."));
			Choice.Response = FString(TEXT("She nods. 'I am already gone, on paper.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_LAB_SEWER.B3"));
		Dialogue.Speaker = FString(TEXT("Chemist"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask him what the lab makes down here."));
			Choice.Response = FString(TEXT("'The same thing they make upstairs,' he says. 'Only wetter.'"));
			Choice.Flag = FName(TEXT("sewer_chemist_told"));
			Choice.Followup = FString(TEXT("He tells you what the lab makes. It is worse than the smell."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn him \u2014 the Squad will come for the sewer lab next."));
			Choice.Response = FString(TEXT("He nods. 'Then I will not be here,' he says. 'Neither will the sample.'"));
			Choice.Flag = FName(TEXT("sewer_chemist_warned"));
			Choice.Followup = FString(TEXT("He nods. He will not be here \u2014 and neither will the sample."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_BANNERS.B5"));
		Dialogue.Speaker = FString(TEXT("Sign Painter"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_colour"));
			Choice.Tag = FName(TEXT("ask_colour"));
			Choice.Text = FString(TEXT("Ask him why the banners are gold."));
			Choice.Response = FString(TEXT("'Because gold is the colour of a city that believes,' he says. 'Paint it any other colour and it is just cloth.'"));
			Choice.Flag = FName(TEXT("banners_asked_colour"));
			Choice.Followup = FString(TEXT("He tells you why the banners are gold: a city that believes."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("thank"));
			Choice.Tag = FName(TEXT("thank"));
			Choice.Text = FString(TEXT("Thank him \u2014 the city will see his work tonight."));
			Choice.Response = FString(TEXT("'Thank you,' he says. 'Nobody thanks the man who paints the banners.'"));
			Choice.Flag = FName(TEXT("banners_thanked_painter"));
			Choice.Followup = FString(TEXT("He nods. Nobody thanks the man who paints the banners."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_FLOWERS.B5"));
		Dialogue.Speaker = FString(TEXT("Florist"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_lilies"));
			Choice.Tag = FName(TEXT("ask_lilies"));
			Choice.Text = FString(TEXT("Ask her why the lilies matter."));
			Choice.Response = FString(TEXT("'The lilies were Isabella's,' she says. 'She bought them every Friday. I kept growing them after she was gone, because somebody had to.'"));
			Choice.Flag = FName(TEXT("flowers_asked_lilies"));
			Choice.Followup = FString(TEXT("She tells you the lilies were Isabella's, and she kept growing them after she was gone."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_roses"));
			Choice.Tag = FName(TEXT("ask_roses"));
			Choice.Text = FString(TEXT("Ask her about the roses."));
			Choice.Response = FString(TEXT("'The roses are for the hall,' she says. 'A gala needs roses. Even a gala that ends the way this one does.'"));
			Choice.Flag = FName(TEXT("flowers_asked_roses"));
			Choice.Followup = FString(TEXT("She tells you the roses are for the hall \u2014 a gala needs roses, even one that ends the way this one does."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_GALA.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask her what the night was like, from the inside."));
			Choice.Response = FString(TEXT("'The best night of his life,' she says. 'I ran it. I was proud of it.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("thank"));
			Choice.Tag = FName(TEXT("thank"));
			Choice.Text = FString(TEXT("Thank her \u2014 the gala was perfect, and she knows it."));
			Choice.Response = FString(TEXT("'Thank you,' she says. 'Nobody says that to the person who ran it.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_INVESTOR.B2"));
		Dialogue.Speaker = FString(TEXT("Investor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("call"));
			Choice.Tag = FName(TEXT("call"));
			Choice.Text = FString(TEXT("Call the investor."));
			Choice.Response = FString(TEXT("Investor: \"Three million orders. I want in.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wait"));
			Choice.Tag = FName(TEXT("wait"));
			Choice.Text = FString(TEXT("Let the call go to voicemail."));
			Choice.Response = FString(TEXT("The investor calls back within the hour. They always do."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_POSTMAN.B5"));
		Dialogue.Speaker = FString(TEXT("Postman"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_letters"));
			Choice.Tag = FName(TEXT("ask_letters"));
			Choice.Text = FString(TEXT("Ask him about the letters."));
			Choice.Response = FString(TEXT("'The letters go to every door in Downtown,' he says. 'I have walked this round for twenty years, and the wall did not change the doors, only the hands that open them.'"));
			Choice.Flag = FName(TEXT("postman_asked_letters"));
			Choice.Followup = FString(TEXT("He tells you the letters go to every door in Downtown, and he has walked the round for twenty years."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_route"));
			Choice.Tag = FName(TEXT("ask_route"));
			Choice.Text = FString(TEXT("Ask him about the route."));
			Choice.Response = FString(TEXT("'The route is the same route,' he says. 'North street, the square, the post office steps. A city is its route, and the route is still mine.'"));
			Choice.Flag = FName(TEXT("postman_asked_route"));
			Choice.Followup = FString(TEXT("He tells you the route is the same route \u2014 north street, the square, the post office steps."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_TIPLINE.B1"));
		Dialogue.Speaker = FString(TEXT("Tip Caller"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("call"));
			Choice.Tag = FName(TEXT("call"));
			Choice.Text = FString(TEXT("Call the tip line. Tip 444-5214."));
			Choice.Response = FString(TEXT("A voice on the line: \"News 11 tip line. Talk.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wait"));
			Choice.Tag = FName(TEXT("wait"));
			Choice.Text = FString(TEXT("Wait. Listen to the news first."));
			Choice.Response = FString(TEXT("The news repeats the same two faces. You already know them."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B5"));
		Dialogue.Speaker = FString(TEXT("Undertaker"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_dead"));
			Choice.Tag = FName(TEXT("ask_dead"));
			Choice.Text = FString(TEXT("Ask him about the dead."));
			Choice.Response = FString(TEXT("'The dead are still the dead,' he says. 'The Squad can burn the names, but they cannot burn the ground they are buried in.'"));
			Choice.Flag = FName(TEXT("undertaker_asked_dead"));
			Choice.Followup = FString(TEXT("He tells you the dead are still the dead, and the ground they are buried in cannot be burned."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_ledger"));
			Choice.Tag = FName(TEXT("ask_ledger"));
			Choice.Text = FString(TEXT("Ask him about the ledger."));
			Choice.Response = FString(TEXT("'The ledger is the names,' he says. 'Every burial, every name, in my hand. While it is written, the dead are still counted.'"));
			Choice.Flag = FName(TEXT("undertaker_asked_ledger"));
			Choice.Followup = FString(TEXT("He tells you the ledger is the names, and while it is written the dead are still counted."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S0_WITMORE.B3"));
		Dialogue.Speaker = FString(TEXT("Witmore"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("papers"));
			Choice.Tag = FName(TEXT("papers"));
			Choice.Text = FString(TEXT("Tell him the papers are in."));
			Choice.Response = FString(TEXT("Witmore: \"Good. Bring them to Harvard when you can.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("theory"));
			Choice.Tag = FName(TEXT("theory"));
			Choice.Text = FString(TEXT("Ask him about the theory."));
			Choice.Response = FString(TEXT("Witmore: \"Time is like paper, Rivers. Do not tear it lightly.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B5"));
		Dialogue.Speaker = FString(TEXT("Harbour Clockmaker"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_clock"));
			Choice.Tag = FName(TEXT("ask_clock"));
			Choice.Text = FString(TEXT("Ask him about the clock."));
			Choice.Response = FString(TEXT("'The clock stopped the night they took the river,' he says. 'A ferry that leaves on no clock leaves whenever they say, and that is no ferry at all.'"));
			Choice.Flag = FName(TEXT("clockmaker_asked_clock"));
			Choice.Followup = FString(TEXT("He tells you the clock stopped the night they took the river, and a ferry with no clock is no ferry at all."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_ferry"));
			Choice.Tag = FName(TEXT("ask_ferry"));
			Choice.Text = FString(TEXT("Ask him about the ferry."));
			Choice.Response = FString(TEXT("'The ferry leaves on the clock,' he says. 'When the clock ticks, the people know when to come, and the Squad cannot keep them guessing.'"));
			Choice.Flag = FName(TEXT("clockmaker_asked_ferry"));
			Choice.Followup = FString(TEXT("He tells you the ferry leaves on the clock, and when the clock ticks the people know when to come."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S1A_FAMILIES.B2"));
		Dialogue.Speaker = FString(TEXT("Survivor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("listen"));
			Choice.Tag = FName(TEXT("listen"));
			Choice.Text = FString(TEXT("Listen to her story."));
			Choice.Response = FString(TEXT("She tells you about the fire, and the stranger in the smoke."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask her about the community center."));
			Choice.Response = FString(TEXT("She says it never existed. In this timeline, it never had to."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S1_FERRY.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask him what the river remembers."));
			Choice.Response = FString(TEXT("'Every boat,' he says. 'Even the ones that never sailed.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pay"));
			Choice.Tag = FName(TEXT("pay"));
			Choice.Text = FString(TEXT("Pay him double \u2014 the crossing is worth it."));
			Choice.Response = FString(TEXT("He takes it, and counts the tide twice. 'The river charges the same either way.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S1_MARKET.B5"));
		Dialogue.Speaker = FString(TEXT("Stallholder"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("haggle"));
			Choice.Tag = FName(TEXT("haggle"));
			Choice.Text = FString(TEXT("Haggle \u2014 the bread is yesterday's, and you both know it."));
			Choice.Response = FString(TEXT("She laughs. 'Yesterday's bread, today's price,' she says. 'That is the haggle.'"));
			Choice.Flag = FName(TEXT("market_haggled"));
			Choice.Followup = FString(TEXT("She laughs. Yesterday's bread, today's price \u2014 that is the haggle."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pay_full"));
			Choice.Tag = FName(TEXT("pay_full"));
			Choice.Text = FString(TEXT("Pay full price \u2014 the market is worth keeping open."));
			Choice.Response = FString(TEXT("'Then the market stays open,' she says. 'That is the whole deal.'"));
			Choice.Flag = FName(TEXT("market_paid_full"));
			Choice.Followup = FString(TEXT("She nods. Then the market stays open \u2014 that is the whole deal."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S1_PHOTOS.B5"));
		Dialogue.Speaker = FString(TEXT("Photographer"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_gala"));
			Choice.Tag = FName(TEXT("ask_gala"));
			Choice.Text = FString(TEXT("Ask him what the gala photo is for."));
			Choice.Response = FString(TEXT("'The gala photo is the last picture of the city before the wall,' he says. 'I print it because somebody has to remember what it looked like.'"));
			Choice.Flag = FName(TEXT("photos_asked_gala"));
			Choice.Followup = FString(TEXT("He tells you the gala photo is the last picture of the city before the wall."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_march"));
			Choice.Tag = FName(TEXT("ask_march"));
			Choice.Text = FString(TEXT("Ask him about the march negative."));
			Choice.Response = FString(TEXT("'The march negative is the first picture of the city after,' he says. 'I keep it in the drawer. Some pictures you do not print until the city is ready for them.'"));
			Choice.Flag = FName(TEXT("photos_asked_march"));
			Choice.Followup = FString(TEXT("He tells you the march negative stays in the drawer until the city is ready for it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B5"));
		Dialogue.Speaker = FString(TEXT("Seamstress"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_dress"));
			Choice.Tag = FName(TEXT("ask_dress"));
			Choice.Text = FString(TEXT("Ask her about the dress."));
			Choice.Response = FString(TEXT("'The dress was for a wedding that never happened,' she says. 'I keep it anyway. Somebody will marry in this city again, and the dress will be ready.'"));
			Choice.Flag = FName(TEXT("seamstress_asked_dress"));
			Choice.Followup = FString(TEXT("She tells you the dress was for a wedding that never happened, and she keeps it ready anyway."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_thread"));
			Choice.Tag = FName(TEXT("ask_thread"));
			Choice.Text = FString(TEXT("Ask her about the thread."));
			Choice.Response = FString(TEXT("'Thread is thread,' she says. 'You pull it through, and the cloth holds. That is the whole of it, and the whole of the city too.'"));
			Choice.Flag = FName(TEXT("seamstress_asked_thread"));
			Choice.Followup = FString(TEXT("She tells you thread is thread \u2014 you pull it through, and the cloth holds."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S2_BRIDGE.B5"));
		Dialogue.Speaker = FString(TEXT("Bridge Keeper"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_lamp"));
			Choice.Tag = FName(TEXT("ask_lamp"));
			Choice.Text = FString(TEXT("Ask him who the lamp is for."));
			Choice.Response = FString(TEXT("'For the river,' he says. 'And for anyone crossing it after dark. That is everybody, some nights.'"));
			Choice.Flag = FName(TEXT("bridge_asked_lamp"));
			Choice.Followup = FString(TEXT("He tells you who the lamp is for: the river, and anyone crossing it after dark."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("help"));
			Choice.Tag = FName(TEXT("help"));
			Choice.Text = FString(TEXT("Offer to carry the oil up the steps."));
			Choice.Response = FString(TEXT("He hands you the can. 'Careful,' he says. 'The steps are older than both of us.'"));
			Choice.Flag = FName(TEXT("bridge_carried_oil"));
			Choice.Followup = FString(TEXT("He hands you the can. Careful \u2014 the steps are older than both of us."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S2_CAPTAIN.B5"));
		Dialogue.Speaker = FString(TEXT("Ferry Captain"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_river"));
			Choice.Tag = FName(TEXT("ask_river"));
			Choice.Text = FString(TEXT("Ask him about the river."));
			Choice.Response = FString(TEXT("'The river is the same river,' he says. 'It does not ask who is on the throne. It asks whether you can row.'"));
			Choice.Flag = FName(TEXT("captain_asked_river"));
			Choice.Followup = FString(TEXT("He tells you the river is the same river, and it asks only whether you can row."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_curfew"));
			Choice.Tag = FName(TEXT("ask_curfew"));
			Choice.Text = FString(TEXT("Ask him about the curfew."));
			Choice.Response = FString(TEXT("'The curfew is a line on a map,' he says. 'The river is not on their map. That is why it still carries people.'"));
			Choice.Flag = FName(TEXT("captain_asked_curfew"));
			Choice.Followup = FString(TEXT("He tells you the curfew is a line on a map, and the river is not on their map."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S2_DOCTOR.B5"));
		Dialogue.Speaker = FString(TEXT("Doctor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_stay"));
			Choice.Tag = FName(TEXT("ask_stay"));
			Choice.Text = FString(TEXT("Ask her why she stays."));
			Choice.Response = FString(TEXT("'I stay because nobody else will,' she says. 'The harbour has no hospital. It has me. That is not enough, but it is what there is.'"));
			Choice.Flag = FName(TEXT("doctor_asked_stay"));
			Choice.Followup = FString(TEXT("She tells you she stays because nobody else will."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_supplies"));
			Choice.Tag = FName(TEXT("ask_supplies"));
			Choice.Text = FString(TEXT("Ask her about the supplies."));
			Choice.Response = FString(TEXT("'The supplies come from the market,' she says. 'From people who give a little and pretend it is nothing. It is not nothing. It is everything.'"));
			Choice.Flag = FName(TEXT("doctor_asked_supplies"));
			Choice.Followup = FString(TEXT("She tells you the supplies come from people who give a little and pretend it is nothing."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B5"));
		Dialogue.Speaker = FString(TEXT("Lighthouse Keeper"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_lamp"));
			Choice.Tag = FName(TEXT("ask_lamp"));
			Choice.Text = FString(TEXT("Ask him about the lamp."));
			Choice.Response = FString(TEXT("'The lamp burns because somebody has to keep it burning,' he says. 'The ships do not care who is on the throne. They care about the light.'"));
			Choice.Flag = FName(TEXT("lighthouse_asked_lamp"));
			Choice.Followup = FString(TEXT("He tells you the lamp burns because somebody has to keep it burning."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_sea"));
			Choice.Tag = FName(TEXT("ask_sea"));
			Choice.Text = FString(TEXT("Ask him about the sea."));
			Choice.Response = FString(TEXT("'The sea is the same sea,' he says. 'It does not change its mind. The light is the only promise the harbour ever kept.'"));
			Choice.Flag = FName(TEXT("lighthouse_asked_sea"));
			Choice.Followup = FString(TEXT("He tells you the sea is the same sea, and the light is the only promise the harbour ever kept."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S2_SHELTER.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask him how he keeps going."));
			Choice.Response = FString(TEXT("'Somebody has to bury the dead,' he says. 'The names change. The work does not.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("thank"));
			Choice.Tag = FName(TEXT("thank"));
			Choice.Text = FString(TEXT("Thank him \u2014 the shelter is the only warm room in Lakemont."));
			Choice.Response = FString(TEXT("'Then keep it warm,' he says. 'That is the whole job.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_APPRENTICE.B5"));
		Dialogue.Speaker = FString(TEXT("Print Apprentice"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_type"));
			Choice.Tag = FName(TEXT("ask_type"));
			Choice.Text = FString(TEXT("Ask him about the type."));
			Choice.Response = FString(TEXT("'The type is the letters,' he says. 'Take the letters and the paper is blank. Hide the letters and the paper can say anything.'"));
			Choice.Flag = FName(TEXT("apprentice_asked_type"));
			Choice.Followup = FString(TEXT("He tells you the type is the letters, and hidden letters can still say anything."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_paper"));
			Choice.Tag = FName(TEXT("ask_paper"));
			Choice.Text = FString(TEXT("Ask him about the paper."));
			Choice.Response = FString(TEXT("'The paper goes out after dark,' he says. 'By morning it is on every door in Downtown, and the Squad cannot collect the morning.'"));
			Choice.Flag = FName(TEXT("apprentice_asked_paper"));
			Choice.Followup = FString(TEXT("He tells you the paper goes out after dark, and by morning it is on every door in Downtown."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_BAKER.B5"));
		Dialogue.Speaker = FString(TEXT("Baker"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_bread"));
			Choice.Tag = FName(TEXT("ask_bread"));
			Choice.Text = FString(TEXT("Ask him who the bread is for."));
			Choice.Response = FString(TEXT("'The bread is for the people hiding upstairs,' he says. 'They cannot go to the market. So the market comes to them, one loaf at a time.'"));
			Choice.Flag = FName(TEXT("baker_asked_bread"));
			Choice.Followup = FString(TEXT("He tells you the bread is for the people hiding upstairs."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_oven"));
			Choice.Tag = FName(TEXT("ask_oven"));
			Choice.Text = FString(TEXT("Ask him about the oven."));
			Choice.Response = FString(TEXT("'The oven has been lit since before the wall,' he says. 'I keep it lit because a dark bakery is a bakery that has given up. This one has not.'"));
			Choice.Flag = FName(TEXT("baker_asked_oven"));
			Choice.Followup = FString(TEXT("He tells you the oven has been lit since before the wall, and he keeps it lit because a dark bakery has given up."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_CARAVAN.B2"));
		Dialogue.Speaker = FString(TEXT("FAR Commander"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("take"));
			Choice.Tag = FName(TEXT("take"));
			Choice.Text = FString(TEXT("Take the supplies."));
			Choice.Response = FString(TEXT("FAR: the supplies are ours. The caravan will be missed."));
			Choice.Flag = FName(TEXT("caravan_took_supplies"));
			Choice.Followup = FString(TEXT("FAR: the supplies are ours. The caravan will be missed."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_pass"));
			Choice.Tag = FName(TEXT("let_pass"));
			Choice.Text = FString(TEXT("Let the caravan pass."));
			Choice.Response = FString(TEXT("FAR: the caravan goes through. Nobody knows you were there."));
			Choice.Flag = FName(TEXT("caravan_let_pass"));
			Choice.Followup = FString(TEXT("FAR: the caravan goes through. Nobody knows you were there."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_CARAVAN.B5"));
		Dialogue.Speaker = FString(TEXT("FAR Quartermaster"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("second_run"));
			Choice.Tag = FName(TEXT("second_run"));
			Choice.Text = FString(TEXT("Take the second run \u2014 the caravan will be missed twice."));
			Choice.Response = FString(TEXT("The quartermaster counts it twice. 'Then it is ours,' she says. 'Twice.'"));
			Choice.Flag = FName(TEXT("caravan_second_run"));
			Choice.Followup = FString(TEXT("The second run is ours. The caravan will be missed twice."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("report_route"));
			Choice.Tag = FName(TEXT("report_route"));
			Choice.Text = FString(TEXT("Report the route instead \u2014 the FAR can use the road without the risk."));
			Choice.Response = FString(TEXT("The quartermaster writes the route down. 'The road is worth more than the run,' she says."));
			Choice.Flag = FName(TEXT("caravan_route_reported"));
			Choice.Followup = FString(TEXT("The route is written down. The road is worth more than the run."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B5"));
		Dialogue.Speaker = FString(TEXT("Checkpoint Guard"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("bribe"));
			Choice.Tag = FName(TEXT("bribe"));
			Choice.Text = FString(TEXT("Pay the guard. He is tired, and tired men take money."));
			Choice.Response = FString(TEXT("He takes it, and looks away. The checkpoint is open, for tonight."));
			Choice.Flag = FName(TEXT("checkpoint_bribed"));
			Choice.Followup = FString(TEXT("He takes it, and looks away. The checkpoint is open, for tonight."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("talk"));
			Choice.Tag = FName(TEXT("talk"));
			Choice.Text = FString(TEXT("Talk to him \u2014 the checkpoint is a job to him, not a cause."));
			Choice.Response = FString(TEXT("He talks. By the end of it, he is waving you through like an old friend."));
			Choice.Flag = FName(TEXT("checkpoint_talked_through"));
			Choice.Followup = FString(TEXT("He talks, and waves you through like an old friend."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_PRINT.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask him why he keeps printing when the Squad burns the pages."));
			Choice.Response = FString(TEXT("'Because the wall comes down one page at a time,' he says. 'Somebody has to print them.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("help"));
			Choice.Tag = FName(TEXT("help"));
			Choice.Text = FString(TEXT("Offer to run the press with him."));
			Choice.Response = FString(TEXT("He hands you the lever. 'Slow,' he says. 'The ink is patient. Be patient too.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_RUNNER.B5"));
		Dialogue.Speaker = FString(TEXT("Runner"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_route"));
			Choice.Tag = FName(TEXT("ask_route"));
			Choice.Text = FString(TEXT("Ask him about the route."));
			Choice.Response = FString(TEXT("'The route is the wall, the alley, the safe house door,' he says. 'I run it twice a day, and the patrol has never once looked at my shoes.'"));
			Choice.Flag = FName(TEXT("runner_asked_route"));
			Choice.Followup = FString(TEXT("He tells you the route is the wall, the alley, the safe house door \u2014 twice a day."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_codes"));
			Choice.Tag = FName(TEXT("ask_codes"));
			Choice.Text = FString(TEXT("Ask him about the codes."));
			Choice.Response = FString(TEXT("'The codes are in my head,' he says. 'Paper burns. Heads do not \u2014 not unless they catch you, and they have not caught me yet.'"));
			Choice.Flag = FName(TEXT("runner_asked_codes"));
			Choice.Followup = FString(TEXT("He tells you the codes are in his head, because paper burns."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S3_WIRE.B5"));
		Dialogue.Speaker = FString(TEXT("Wire-Runner"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("run_it"));
			Choice.Tag = FName(TEXT("run_it"));
			Choice.Text = FString(TEXT("Run the wire yourself \u2014 the roof is yours tonight."));
			Choice.Response = FString(TEXT("'Then it is yours,' she says. 'Quiet feet. The sweep hears everything.'"));
			Choice.Flag = FName(TEXT("wire_ran_it"));
			Choice.Followup = FString(TEXT("She hands you the wire. Quiet feet \u2014 the sweep hears everything."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("watch"));
			Choice.Tag = FName(TEXT("watch"));
			Choice.Text = FString(TEXT("Watch the street while she runs it."));
			Choice.Response = FString(TEXT("She nods. 'Then watch,' she says. 'A wire is only as safe as its watcher.'"));
			Choice.Flag = FName(TEXT("wire_watched_street"));
			Choice.Followup = FString(TEXT("She nods. A wire is only as safe as its watcher."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B5"));
		Dialogue.Speaker = FString(TEXT("Bookseller"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_books"));
			Choice.Tag = FName(TEXT("ask_books"));
			Choice.Text = FString(TEXT("Ask him about the books."));
			Choice.Response = FString(TEXT("'The books are still here,' he says. 'The Squad burned the ones they could find, but they never found the shelf behind the shelf.'"));
			Choice.Flag = FName(TEXT("bookseller_asked_books"));
			Choice.Followup = FString(TEXT("He tells you the books are still here \u2014 the Squad never found the shelf behind the shelf."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_burned"));
			Choice.Tag = FName(TEXT("ask_burned"));
			Choice.Text = FString(TEXT("Ask him about the burned books."));
			Choice.Response = FString(TEXT("'They burned the poetry first,' he says. 'They always burn the poetry first. That is how you know what they are afraid of.'"));
			Choice.Flag = FName(TEXT("bookseller_asked_burned"));
			Choice.Followup = FString(TEXT("He tells you they burned the poetry first, and that is how you know what they are afraid of."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S4_GARDENER.B5"));
		Dialogue.Speaker = FString(TEXT("Gardener"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_plant"));
			Choice.Tag = FName(TEXT("ask_plant"));
			Choice.Text = FString(TEXT("Ask him why he keeps planting."));
			Choice.Response = FString(TEXT("'I plant because the city will need a garden when it comes back,' he says. 'Somebody has to keep the ground ready. That somebody is me.'"));
			Choice.Flag = FName(TEXT("gardener_asked_plant"));
			Choice.Followup = FString(TEXT("He tells you he plants because the city will need a garden when it comes back."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_boy"));
			Choice.Tag = FName(TEXT("ask_boy"));
			Choice.Text = FString(TEXT("Ask him about the boy in the garden, before."));
			Choice.Response = FString(TEXT("'The boy was my son,' he says. 'He watered the rows every morning. I plant them still, because the rows remember him even when the city does not.'"));
			Choice.Flag = FName(TEXT("gardener_asked_boy"));
			Choice.Followup = FString(TEXT("He tells you the boy was his son, and he plants the rows still because they remember him."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B5"));
		Dialogue.Speaker = FString(TEXT("Icehouse Keeper"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_ice"));
			Choice.Tag = FName(TEXT("ask_ice"));
			Choice.Text = FString(TEXT("Ask him about the ice."));
			Choice.Response = FString(TEXT("'Ice is time,' he says. 'Cut it in winter and it keeps the summer. The clinic's medicine rides on it, and so does the safe house supper.'"));
			Choice.Flag = FName(TEXT("icehouse_asked_ice"));
			Choice.Followup = FString(TEXT("He tells you ice is time, and the clinic's medicine rides on it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_cold"));
			Choice.Tag = FName(TEXT("ask_cold"));
			Choice.Text = FString(TEXT("Ask him about the cold."));
			Choice.Response = FString(TEXT("'The cold is the only thing they cannot tax,' he says. 'They took the deliveries. They did not take the river, and the river freezes.'"));
			Choice.Flag = FName(TEXT("icehouse_asked_cold"));
			Choice.Followup = FString(TEXT("He tells you the cold is the only thing they cannot tax."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S4_SHOP.B5"));
		Dialogue.Speaker = FString(TEXT("Shopkeeper"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("buy"));
			Choice.Tag = FName(TEXT("buy"));
			Choice.Text = FString(TEXT("Buy the candles \u2014 the shop stays open one more night."));
			Choice.Response = FString(TEXT("'Then it stays open,' she says. 'One more night is everything, some weeks.'"));
			Choice.Flag = FName(TEXT("shop_bought_candles"));
			Choice.Followup = FString(TEXT("She rings it up. Then the shop stays open one more night."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("promise"));
			Choice.Tag = FName(TEXT("promise"));
			Choice.Text = FString(TEXT("Promise her you will be back when the city is whole."));
			Choice.Response = FString(TEXT("'Then I will hold you to it,' she says. 'Come back whole, and I will still be here.'"));
			Choice.Flag = FName(TEXT("shop_promised_return"));
			Choice.Followup = FString(TEXT("She holds you to it: come back whole, and she will still be here."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S4_WINDOW.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask her what she is waiting for."));
			Choice.Response = FString(TEXT("'My husband,' she says. 'He has been in the basement for three days.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("promise"));
			Choice.Tag = FName(TEXT("promise"));
			Choice.Text = FString(TEXT("Promise her the food will keep coming."));
			Choice.Response = FString(TEXT("'Then I will keep watching,' she says. 'Somebody has to watch.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S5_ARCHIVE.B5"));
		Dialogue.Speaker = FString(TEXT("Archivist"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_ledger"));
			Choice.Tag = FName(TEXT("ask_ledger"));
			Choice.Text = FString(TEXT("Ask him about the 1900 ledger."));
			Choice.Response = FString(TEXT("'The ledger remembers the city before the wall,' he says. 'Nobody else does. That is why it is here.'"));
			Choice.Flag = FName(TEXT("archive_asked_ledger"));
			Choice.Followup = FString(TEXT("He tells you the ledger remembers the city before the wall."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_file"));
			Choice.Tag = FName(TEXT("ask_file"));
			Choice.Text = FString(TEXT("Ask him about the 1978 file."));
			Choice.Response = FString(TEXT("'The file remembers a fire,' he says. 'And a boy who was saved from it. That is all it says. That is enough.'"));
			Choice.Flag = FName(TEXT("archive_asked_file"));
			Choice.Followup = FString(TEXT("He tells you the file remembers a fire, and a boy saved from it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B5"));
		Dialogue.Speaker = FString(TEXT("Beekeeper"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_bees"));
			Choice.Tag = FName(TEXT("ask_bees"));
			Choice.Text = FString(TEXT("Ask her about the bees."));
			Choice.Response = FString(TEXT("'The bees came back before the people did,' she says. 'That is how I knew the city was coming back too.'"));
			Choice.Flag = FName(TEXT("beekeeper_asked_bees"));
			Choice.Followup = FString(TEXT("She tells you the bees came back before the people did."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_honey"));
			Choice.Tag = FName(TEXT("ask_honey"));
			Choice.Text = FString(TEXT("Ask her about the honey."));
			Choice.Response = FString(TEXT("'Honey is the city, kept in a jar,' she says. 'Sweet, and made by something small that never stopped working.'"));
			Choice.Flag = FName(TEXT("beekeeper_asked_honey"));
			Choice.Followup = FString(TEXT("She tells you honey is the city, kept in a jar."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S5_CLOCK.B5"));
		Dialogue.Speaker = FString(TEXT("Clockmaker"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_clock"));
			Choice.Tag = FName(TEXT("ask_clock"));
			Choice.Text = FString(TEXT("Ask him why the clock matters."));
			Choice.Response = FString(TEXT("'The clock is the city's memory,' he says. 'It stopped the night the wall went up, and it starts again today. A city that keeps its time is a city that is alive.'"));
			Choice.Flag = FName(TEXT("clock_asked_clock"));
			Choice.Followup = FString(TEXT("He tells you the clock is the city's memory \u2014 it stopped the night the wall went up, and it starts again today."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_hands"));
			Choice.Tag = FName(TEXT("ask_hands"));
			Choice.Text = FString(TEXT("Ask him about the hands."));
			Choice.Response = FString(TEXT("'The hands were bent,' he says. 'I straightened them myself. They point to the hour now, and the hour is the one we are living in.'"));
			Choice.Flag = FName(TEXT("clock_asked_hands"));
			Choice.Followup = FString(TEXT("He tells you he straightened the hands himself, and they point to the hour now."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S5_DAUGHTER.B5"));
		Dialogue.Speaker = FString(TEXT("Keeper's Daughter"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_lamp"));
			Choice.Tag = FName(TEXT("ask_lamp"));
			Choice.Text = FString(TEXT("Ask her about the lamp."));
			Choice.Response = FString(TEXT("'The lamp is my father's promise,' she says. 'He kept it burning, and I keep the log. The light and the record, together.'"));
			Choice.Flag = FName(TEXT("daughter_asked_lamp"));
			Choice.Followup = FString(TEXT("She tells you the lamp is her father's promise, and she keeps the log beside it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_father"));
			Choice.Tag = FName(TEXT("ask_father"));
			Choice.Text = FString(TEXT("Ask her about her father."));
			Choice.Response = FString(TEXT("'My father kept the oil ready,' she says. 'I keep the log ready. Somebody has to write down that the light was lit.'"));
			Choice.Flag = FName(TEXT("daughter_asked_father"));
			Choice.Followup = FString(TEXT("She tells you her father kept the oil ready, and she keeps the log ready."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("Q_S5_LIBRARY.B5"));
		Dialogue.Speaker = FString(TEXT("FAR"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask"));
			Choice.Tag = FName(TEXT("ask"));
			Choice.Text = FString(TEXT("Ask her where the impossible pages come from."));
			Choice.Response = FString(TEXT("'I file them,' she says. 'I do not ask. The shelves keep growing backwards.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("thank"));
			Choice.Tag = FName(TEXT("thank"));
			Choice.Text = FString(TEXT("Thank her \u2014 the library is whole again."));
			Choice.Response = FString(TEXT("'Then read something,' she says. 'A whole library is no good unread.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("R01a"));
		Dialogue.Speaker = FString(TEXT("Okafor"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("open"));
			Choice.Tag = FName(TEXT("open"));
			Choice.Text = FString(TEXT("\"Tell them everything. The glass, the heel, all of it.\""));
			Choice.Response = FString(TEXT("Detective Okafor: \"We'll need a statement. Come in tomorrow.\""));
			Choice.Flag = FName(TEXT("police_told"));
			Choice.Followup = FString(TEXT("Okafor sends a car. It will pass the killers' house tonight."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("guarded"));
			Choice.Tag = FName(TEXT("guarded"));
			Choice.Text = FString(TEXT("\"Just the basics. I need to think.\""));
			Choice.Response = FString(TEXT("Okafor: \"The basics, then. Call me when you're ready.\""));
			Choice.Flag = FName(TEXT("police_held_back"));
			Choice.Followup = FString(TEXT("Okafor waits. No car tonight."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("R02"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("R02.1"));
			Choice.Tag = FName(TEXT("grief"));
			Choice.Text = FString(TEXT("\"She was my world.\""));
			Choice.Response = FString(TEXT("Rivers: \"She was, and always will be, my inspiration.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("R02.2"));
			Choice.Tag = FName(TEXT("grief"));
			Choice.Text = FString(TEXT("\"She had such a bright future.\""));
			Choice.Response = FString(TEXT("Rivers: \"...stripped away from me in an instant.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("R02a"));
		Dialogue.Speaker = FString(TEXT("Celia"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("vow"));
			Choice.Tag = FName(TEXT("vow"));
			Choice.Text = FString(TEXT("\"I will find who did this.\""));
			Choice.Response = FString(TEXT("Celia: \"Then find them. But don't lose yourself doing it.\""));
			Choice.Flag = FName(TEXT("promise_justice"));
			Choice.Followup = FString(TEXT("Celia: \"Then find them. But come back to us.\""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("remember"));
			Choice.Tag = FName(TEXT("remember"));
			Choice.Text = FString(TEXT("\"She would want me to remember her, not chase this.\""));
			Choice.Response = FString(TEXT("Celia: \"She would want you to live. Remember that too.\""));
			Choice.Flag = FName(TEXT("promise_remember"));
			Choice.Followup = FString(TEXT("Celia: \"She would want you to live. Remember that too.\""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("R1B.2"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn him \u2014 the Death Squad is coming for him."));
			Choice.Response = FString(TEXT("The scholar believes you. He packs his charts and follows you."));
			Choice.Flag = FName(TEXT("warned_scholar"));
			Choice.Followup = FString(TEXT("The scholar believes you. The present will remember him."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("silent"));
			Choice.Tag = FName(TEXT("silent"));
			Choice.Text = FString(TEXT("Say nothing. Let him finish his charts."));
			Choice.Response = FString(TEXT("You say nothing. The rescue still works \u2014 but nobody will remember it."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("R2B.2"));
		Dialogue.Speaker = FString(TEXT("Josh"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn"));
			Choice.Tag = FName(TEXT("warn"));
			Choice.Text = FString(TEXT("Warn the camp \u2014 the Death Squad is hunting the boy."));
			Choice.Response = FString(TEXT("The camp believes you. They hide the boy and keep him quiet."));
			Choice.Flag = FName(TEXT("warned_camp"));
			Choice.Followup = FString(TEXT("The camp believes you. The present will remember the boy."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("silent"));
			Choice.Tag = FName(TEXT("silent"));
			Choice.Text = FString(TEXT("Say nothing. Let the camp sleep."));
			Choice.Response = FString(TEXT("You say nothing. The rescue still works \u2014 but nobody will remember it."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV1B.3"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("give_order"));
			Choice.Tag = FName(TEXT("give_order"));
			Choice.Text = FString(TEXT("Give the order \u2014 the Squad goes out tonight."));
			Choice.Response = FString(TEXT("You say it. The aide writes it down. The Death Squad exists now, because you said so."));
			Choice.Flag = FName(TEXT("rivers_order_given"));
			Choice.Followup = FString(TEXT("The Squad is founded. In chapter 12, you will sign what it becomes."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("hold_order"));
			Choice.Tag = FName(TEXT("hold_order"));
			Choice.Text = FString(TEXT("Hold the order \u2014 not yet, not tonight."));
			Choice.Response = FString(TEXT("You hold it. The aide waits. The order stays in your mouth, unsaid \u2014 for tonight."));
			Choice.Flag = FName(TEXT("rivers_order_held"));
			Choice.Followup = FString(TEXT("The order stays unsaid \u2014 for tonight. The Squad is not founded yet."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV2B.2"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("sign"));
			Choice.Tag = FName(TEXT("sign"));
			Choice.Text = FString(TEXT("Sign the ruling \u2014 the wall becomes law."));
			Choice.Response = FString(TEXT("You sign it. The wall is law now. You tell yourself it is protection."));
			Choice.Flag = FName(TEXT("rivers_signed_ruling"));
			Choice.Followup = FString(TEXT("The wall is law now. You tell yourself it is protection."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("refuse"));
			Choice.Tag = FName(TEXT("refuse"));
			Choice.Text = FString(TEXT("Refuse to sign \u2014 let the ruling wait."));
			Choice.Response = FString(TEXT("You refuse. The ruling waits on the desk, unsigned. The wall stands anyway."));
			Choice.Flag = FName(TEXT("rivers_refused_ruling"));
			Choice.Followup = FString(TEXT("The ruling waits, unsigned. The wall stands anyway."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV3B.4"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wait"));
			Choice.Tag = FName(TEXT("wait"));
			Choice.Text = FString(TEXT("Wait in the garden \u2014 let the ambush happen as planned."));
			Choice.Response = FString(TEXT("You wait. The garden is quiet. The door is about to open."));
			Choice.Flag = FName(TEXT("rivers_waited"));
			Choice.Followup = FString(TEXT("You wait in the garden. The ambush happens as planned."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("go_in"));
			Choice.Tag = FName(TEXT("go_in"));
			Choice.Text = FString(TEXT("Go in now \u2014 be in the house when it happens."));
			Choice.Response = FString(TEXT("You go in. The house is dark, and you are in it. The door is about to open."));
			Choice.Flag = FName(TEXT("rivers_went_in"));
			Choice.Followup = FString(TEXT("You are in the house when it happens. The door is about to open."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV4B.3"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("record"));
			Choice.Tag = FName(TEXT("record"));
			Choice.Text = FString(TEXT("Record the message \u2014 let whoever finds this hear it."));
			Choice.Response = FString(TEXT("You record it. Your voice, calm. Whoever finds this will know what you were trying to do."));
			Choice.Flag = FName(TEXT("rivers_recorded_message"));
			Choice.Followup = FString(TEXT("Your voice, calm. Whoever finds this will know what you were trying to do."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("burn"));
			Choice.Tag = FName(TEXT("burn"));
			Choice.Text = FString(TEXT("Burn the letter \u2014 let no one read it."));
			Choice.Response = FString(TEXT("You burn it. The paper curls, and the words are gone. Some things are only for her."));
			Choice.Flag = FName(TEXT("rivers_burned_letter"));
			Choice.Followup = FString(TEXT("The paper curls, and the words are gone. Some things are only for her."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV5B.3"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("sign_crackdown"));
			Choice.Tag = FName(TEXT("sign_crackdown"));
			Choice.Text = FString(TEXT("Sign the crackdown \u2014 the curfew becomes a sweep."));
			Choice.Response = FString(TEXT("You sign it. The sweep starts at dawn. You tell yourself it is order."));
			Choice.Flag = FName(TEXT("rivers_signed_crackdown"));
			Choice.Followup = FString(TEXT("The crackdown is signed. In the epilogue, the city will remember who signed it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("delay_crackdown"));
			Choice.Tag = FName(TEXT("delay_crackdown"));
			Choice.Text = FString(TEXT("Delay the crackdown \u2014 hold the orders for one more night."));
			Choice.Response = FString(TEXT("You delay it. The orders wait on the desk, unsigned. The city gets one more quiet night."));
			Choice.Flag = FName(TEXT("rivers_delayed_crackdown"));
			Choice.Followup = FString(TEXT("The crackdown waits one more night. The orders stay on the desk, unsigned."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV6B.3"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("disband"));
			Choice.Tag = FName(TEXT("disband"));
			Choice.Text = FString(TEXT("Disband the Squad \u2014 send them home, tonight."));
			Choice.Response = FString(TEXT("You disband them. The Squad stops being a squad, and starts being people again."));
			Choice.Flag = FName(TEXT("rivers_disbanded_squad"));
			Choice.Followup = FString(TEXT("The Squad stops being a squad, and starts being people again."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_squad"));
			Choice.Tag = FName(TEXT("keep_squad"));
			Choice.Text = FString(TEXT("Keep them on the streets \u2014 the city still needs order."));
			Choice.Response = FString(TEXT("You keep them out. The streets stay quiet, because the Squad is on them."));
			Choice.Flag = FName(TEXT("rivers_kept_squad"));
			Choice.Followup = FString(TEXT("The streets stay quiet, because the Squad is on them."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV6B.5"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_truth"));
			Choice.Tag = FName(TEXT("tell_truth"));
			Choice.Text = FString(TEXT("Tell the city the truth \u2014 about the wall, and what it cost."));
			Choice.Response = FString(TEXT("You tell them. The broadcast is honest, for once, and the city hears it."));
			Choice.Flag = FName(TEXT("rivers_told_truth"));
			Choice.Followup = FString(TEXT("The broadcast is honest, for once, and the city hears it."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_lie"));
			Choice.Tag = FName(TEXT("keep_lie"));
			Choice.Text = FString(TEXT("Keep the lie \u2014 the city is not ready for the truth."));
			Choice.Response = FString(TEXT("You keep it. The broadcast says what it always says, and the city believes what it always believed."));
			Choice.Flag = FName(TEXT("rivers_kept_lie"));
			Choice.Followup = FString(TEXT("The broadcast says what it always says, and the city believes what it always believed."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("RV7B.3"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("burn_files"));
			Choice.Tag = FName(TEXT("burn_files"));
			Choice.Text = FString(TEXT("Burn the files \u2014 the names go up in smoke, tonight."));
			Choice.Response = FString(TEXT("You burn them. The paper curls, and the names are gone. Some things are only ash."));
			Choice.Flag = FName(TEXT("rivers_burned_files"));
			Choice.Followup = FString(TEXT("The files are ash. The names are gone, and so is the paper that held them."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_ledger"));
			Choice.Tag = FName(TEXT("keep_ledger"));
			Choice.Text = FString(TEXT("Keep the ledger \u2014 the names stay on paper, where you can find them."));
			Choice.Response = FString(TEXT("You keep it. The ledger stays on the desk, and the names stay in it."));
			Choice.Flag = FName(TEXT("rivers_kept_ledger"));
			Choice.Followup = FString(TEXT("The ledger stays on the desk. The names stay on paper, where you can find them."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("S01a"));
		Dialogue.Speaker = FString(TEXT("Priya"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("honest"));
			Choice.Tag = FName(TEXT("honest"));
			Choice.Text = FString(TEXT("\"We are bringing her back. All of you need to know that.\""));
			Choice.Response = FString(TEXT("Priya: \"Then we build it right. No shortcuts.\""));
			Choice.Flag = FName(TEXT("crew_told_truth"));
			Choice.Followup = FString(TEXT("Priya: \"Then we build it right. No shortcuts.\""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("cover"));
			Choice.Tag = FName(TEXT("cover"));
			Choice.Text = FString(TEXT("\"This is a propulsion test. Nothing more.\""));
			Choice.Response = FString(TEXT("Owen: \"...A propulsion test. Sure.\""));
			Choice.Flag = FName(TEXT("crew_told_cover"));
			Choice.Followup = FString(TEXT("Owen: \"...A propulsion test. Sure.\" The crew is not fooled, but they work."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("S02"));
		Dialogue.Speaker = FString(TEXT("Assistant"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("S02.1"));
			Choice.Tag = FName(TEXT("cold"));
			Choice.Text = FString(TEXT("Hear her out"));
			Choice.Response = FString(TEXT("Assistant: \"Your wife wouldn't want this.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("S02.2"));
			Choice.Tag = FName(TEXT("cold"));
			Choice.Text = FString(TEXT("Cut her off"));
			Choice.Response = FString(TEXT("Rivers: \"You have NO idea what Isabella wants.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T03"));
		Dialogue.Speaker = FString(TEXT("Witmore"));
		Dialogue.TimedSeconds = 15.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("T03.1"));
			Choice.Tag = FName(TEXT("hope"));
			Choice.Text = FString(TEXT("Show him the formula"));
			Choice.Response = FString(TEXT("Witmore: \"This might work... tread carefully.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("T03.2"));
			Choice.Tag = FName(TEXT("hope"));
			Choice.Text = FString(TEXT("Tell him about Isabella"));
			Choice.Response = FString(TEXT("Witmore: \"Go home and rest? No. Show me.\""));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.10a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_them"));
			Choice.Tag = FName(TEXT("tell_them"));
			Choice.Text = FString(TEXT("Tell the police everything: the landlord, the money, the Golden Lantern."));
			Choice.Response = FString(TEXT("Tyler: 'They will not believe all of it. They will believe enough.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let them find him tied up, and wonder."));
			Choice.Response = FString(TEXT("John: 'Let them wonder. The landlord will wonder more.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.10b"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("press_him"));
			Choice.Tag = FName(TEXT("press_him"));
			Choice.Text = FString(TEXT("Press him: say the landlord's name, or you walk out of here with the police anyway."));
			Choice.Response = FString(TEXT("The arsonist: 'The landlord. He paid me at the Golden Lantern.' (Flag: t2_pressed_name)"));
			Choice.Flag = FName(TEXT("t2_pressed_name"));
			Choice.Followup = FString(TEXT("The landlord's name, in your pocket. In S1a, someone on that block remembers a stranger who asked."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_him_go"));
			Choice.Tag = FName(TEXT("let_him_go"));
			Choice.Text = FString(TEXT("Let him go quiet. The name does not change what happens next."));
			Choice.Response = FString(TEXT("He says nothing. The landlord will hire another man. (Flag: t2_let_quiet)"));
			Choice.Flag = FName(TEXT("t2_let_quiet"));
			Choice.Followup = FString(TEXT("Silence. The landlord will hire another man, and the block will never know his name."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.12c"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her the truth: the landlord paid him, and the police have him now."));
			Choice.Response = FString(TEXT("The tenant: 'Then he will pay. Good. The block will remember you asked.' (Flag: t2b_told_tenant)"));
			Choice.Flag = FName(TEXT("t2b_told_tenant"));
			Choice.Followup = FString(TEXT("The tenant knows. In S1a, the block remembers a stranger who told the truth."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_quiet"));
			Choice.Tag = FName(TEXT("keep_quiet"));
			Choice.Text = FString(TEXT("Keep it to yourself. Some names are safer unspoken."));
			Choice.Response = FString(TEXT("She nods, and goes back inside. The block will never know his name. (Flag: t2b_kept_quiet)"));
			Choice.Flag = FName(TEXT("t2b_kept_quiet"));
			Choice.Followup = FString(TEXT("Silence. In S1a, the block never learns the landlord's name."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.12e"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her the truth: Rivers pulled her son out of the fire, and the landlord paid to burn the block."));
			Choice.Response = FString(TEXT("The mother: 'Then I owe a stranger my son. Tell him I said thank you.' (Flag: t2c_told_mother)"));
			Choice.Flag = FName(TEXT("t2c_told_mother"));
			Choice.Followup = FString(TEXT("She knows. In S1a, a mother on the saved block knows a stranger's name."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_quiet"));
			Choice.Tag = FName(TEXT("keep_quiet"));
			Choice.Text = FString(TEXT("Keep it to yourself. Some rescues are better anonymous."));
			Choice.Response = FString(TEXT("She goes back to the corner, watching her son, and never learns the stranger's name. (Flag: t2c_kept_quiet)"));
			Choice.Flag = FName(TEXT("t2c_kept_quiet"));
			Choice.Followup = FString(TEXT("Silence. In S1a, the rescue stays anonymous, and the block never learns who pulled the boy out."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.12g"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her who the tenant was."));
			Choice.Response = FString(TEXT("The mother: 'Then the block will remember the name the right way. I will read it aloud.' (Flag: t2d_told_mother2)"));
			Choice.Flag = FName(TEXT("t2d_told_mother2"));
			Choice.Followup = FString(TEXT("The mother says the block will remember the name the right way, and the cornerstone reads it aloud."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_stone"));
			Choice.Tag = FName(TEXT("let_stone"));
			Choice.Text = FString(TEXT("Let the stone speak for itself."));
			Choice.Response = FString(TEXT("You say nothing, and the mother reads the name aloud again, slower. (Flag: t2d_let_stone)"));
			Choice.Flag = FName(TEXT("t2d_let_stone"));
			Choice.Followup = FString(TEXT("The stone says the name, and the mother reads it aloud again, slower."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.12i"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her: your grandmother warned the block, and the block lived."));
			Choice.Response = FString(TEXT("The granddaughter: 'Then Grandma warned the block, and the block lived. I will tell my children.' (Flag: t2e_told_granddaughter)"));
			Choice.Flag = FName(TEXT("t2e_told_granddaughter"));
			Choice.Followup = FString(TEXT("The granddaughter says she will tell her children, and the block keeps the name."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("let_family"));
			Choice.Tag = FName(TEXT("let_family"));
			Choice.Text = FString(TEXT("Let the family tell it their way."));
			Choice.Response = FString(TEXT("You say nothing, and the granddaughter goes home to ask her grandmother herself. (Flag: t2e_let_family)"));
			Choice.Flag = FName(TEXT("t2e_let_family"));
			Choice.Followup = FString(TEXT("The family tells it their way, and the block keeps the name anyway."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.3a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("ask_about_him"));
			Choice.Tag = FName(TEXT("ask_about_him"));
			Choice.Text = FString(TEXT("Ask about the man. Who was he, and who sent him?"));
			Choice.Response = FString(TEXT("The tenant: 'The landlord's man. He comes when the rent is late.' (Flag: tenant_named_landlord)"));
			Choice.Flag = FName(TEXT("tenant_named_landlord"));
			Choice.Followup = FString(TEXT("The tenant names the landlord's man. In S1a, someone on that block remembers a stranger who asked."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_her"));
			Choice.Tag = FName(TEXT("warn_her"));
			Choice.Text = FString(TEXT("Warn her: get off the roof, get out of the building. Tonight it burns."));
			Choice.Response = FString(TEXT("The tenant: 'Tonight? You know?' She runs for the stairs. (Flag: tenant_warned)"));
			Choice.Flag = FName(TEXT("tenant_warned"));
			Choice.Followup = FString(TEXT("The tenant runs for the stairs. In S1a, she is the one who warns the others."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T2B.6"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("save_child"));
			Choice.Tag = FName(TEXT("save_child"));
			Choice.Text = FString(TEXT("Save the child first. The building can burn."));
			Choice.Response = FString(TEXT("Tyler: 'The child, then. Go.' (Flag: saved_child_1978 \u2014 the micro-ripple.)"));
			Choice.Flag = FName(TEXT("saved_child_1978"));
			Choice.Followup = FString(TEXT("The child lives. In S1a, someone on that block remembers a stranger in the smoke."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("save_building"));
			Choice.Tag = FName(TEXT("save_building"));
			Choice.Text = FString(TEXT("Stop the fire first. Thirty people live here."));
			Choice.Response = FString(TEXT("John: 'The can, then. Fast.' (The child is carried out after \u2014 the fire is partial either way.)"));
			Choice.Flag = FName(TEXT("saved_building_1978"));
			Choice.Followup = FString(TEXT("The can is stopped. The child is carried out after \u2014 the fire is partial either way."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.12"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("for_isabella"));
			Choice.Tag = FName(TEXT("for_isabella"));
			Choice.Text = FString(TEXT("It was for Isabella. It was always for Isabella."));
			Choice.Response = FString(TEXT("You say it again. It sounds thinner, this time."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("for_the_city"));
			Choice.Tag = FName(TEXT("for_the_city"));
			Choice.Text = FString(TEXT("It was for the city. The city needed it."));
			Choice.Response = FString(TEXT("You say it. The city did not ask."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.12c"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("raise_glass"));
			Choice.Tag = FName(TEXT("raise_glass"));
			Choice.Text = FString(TEXT("Raise a glass with him. The plaza is yours now \u2014 own it."));
			Choice.Response = FString(TEXT("The donor: 'To Rivers Plaza. To the man who made it.' (Flag: t3b_raised_glass)"));
			Choice.Flag = FName(TEXT("t3b_raised_glass"));
			Choice.Followup = FString(TEXT("The toast is yours. In S1b, the plaza remembers its name being celebrated."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("walk_away"));
			Choice.Tag = FName(TEXT("walk_away"));
			Choice.Text = FString(TEXT("Walk away from the toast. The plaza is not a celebration."));
			Choice.Response = FString(TEXT("You walk away. The toast goes on without you. (Flag: t3b_walked_away)"));
			Choice.Flag = FName(TEXT("t3b_walked_away"));
			Choice.Followup = FString(TEXT("You walk away. In S1b, the toast goes on without the man it is for."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.12e"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her: the plaza cost a man's life, and Rivers paid it."));
			Choice.Response = FString(TEXT("The daughter: 'Then the name in brass is a price, not a prize. I will remember that.' (Flag: t3c_told_daughter)"));
			Choice.Flag = FName(TEXT("t3c_told_daughter"));
			Choice.Followup = FString(TEXT("She knows. In S1b, a donor's daughter knows the plaza was bought with a life."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("deflect"));
			Choice.Tag = FName(TEXT("deflect"));
			Choice.Text = FString(TEXT("Deflect: smile, and say the plaza cost whatever the city was willing to pay."));
			Choice.Response = FString(TEXT("She nods, and drinks to the plaza, and never asks what it cost again. (Flag: t3c_deflected)"));
			Choice.Flag = FName(TEXT("t3c_deflected"));
			Choice.Followup = FString(TEXT("Deflected. In S1b, the toast goes on, and nobody asks what the brass cost."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.12g"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him the truth."));
			Choice.Response = FString(TEXT("The son: 'Then my father paid with a life, not with money. I will remember that.' (Flag: t3d_told_son)"));
			Choice.Flag = FName(TEXT("t3d_told_son"));
			Choice.Followup = FString(TEXT("The son does not look away. The plaza was bought with a life, and the plaque says so."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("deflect"));
			Choice.Tag = FName(TEXT("deflect"));
			Choice.Text = FString(TEXT("Deflect."));
			Choice.Response = FString(TEXT("You say the plaza was bought with a gift, and he looks at the plaque like it owes him an answer. (Flag: t3d_deflected)"));
			Choice.Flag = FName(TEXT("t3d_deflected"));
			Choice.Followup = FString(TEXT("The plaque owes him an answer, and the plaza keeps it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.12i"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_name"));
			Choice.Tag = FName(TEXT("keep_name"));
			Choice.Text = FString(TEXT("Tell him the name stays."));
			Choice.Response = FString(TEXT("The son: 'Then the name stays. I will tell the city what the plaza cost.' (Flag: t3e_kept_name)"));
			Choice.Flag = FName(TEXT("t3e_kept_name"));
			Choice.Followup = FString(TEXT("The name stays on the plaque, and the son tells the city what the plaza cost."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("rename"));
			Choice.Tag = FName(TEXT("rename"));
			Choice.Text = FString(TEXT("Say the city can rename it."));
			Choice.Response = FString(TEXT("You say the city can rename it, and he looks at the plaque like it already has. (Flag: t3e_renamed)"));
			Choice.Flag = FName(TEXT("t3e_renamed"));
			Choice.Followup = FString(TEXT("The city renames the plaza, and the plaque keeps the receipt."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.2a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pump_him"));
			Choice.Tag = FName(TEXT("pump_him"));
			Choice.Text = FString(TEXT("Pump him: where does the councilman go when the speeches end?"));
			Choice.Response = FString(TEXT("The waiter: 'The service corridor, eleven sharp. Every year.' (Flag: waiter_schedule)"));
			Choice.Flag = FName(TEXT("waiter_schedule"));
			Choice.Followup = FString(TEXT("The waiter gives you the schedule: the service corridor, eleven sharp."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("deflect"));
			Choice.Tag = FName(TEXT("deflect"));
			Choice.Text = FString(TEXT("Deflect: smile, take the champagne, say nothing useful."));
			Choice.Response = FString(TEXT("The waiter moves on. You will have to watch the corridor yourself. (Flag: waiter_deflected)"));
			Choice.Flag = FName(TEXT("waiter_deflected"));
			Choice.Followup = FString(TEXT("The waiter moves on. You will have to watch the corridor yourself."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.3"));
		Dialogue.Speaker = FString(TEXT("Councilman"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_kickback"));
			Choice.Tag = FName(TEXT("the_kickback"));
			Choice.Text = FString(TEXT("Ask about the kickback. Let him brag."));
			Choice.Response = FString(TEXT("The donor: 'He blocked Rivers for a kickback. He will do it again next year.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_funding"));
			Choice.Tag = FName(TEXT("the_funding"));
			Choice.Text = FString(TEXT("Ask about the funding. What did Rivers lose?"));
			Choice.Response = FString(TEXT("The donor: 'Years. Rivers lost years because of that man.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.7"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 10.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("still_isabella"));
			Choice.Tag = FName(TEXT("still_isabella"));
			Choice.Text = FString(TEXT("It is still about Isabella. It has always been about Isabella."));
			Choice.Response = FString(TEXT("The assistant: 'Then why does it feel like it is about you now?'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_city"));
			Choice.Tag = FName(TEXT("the_city"));
			Choice.Text = FString(TEXT("It is about the city now. Someone has to fix it."));
			Choice.Response = FString(TEXT("The assistant: 'Fix it? Or own it?'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.7a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("apologise"));
			Choice.Tag = FName(TEXT("apologise"));
			Choice.Text = FString(TEXT("Apologise. 'I know what it looked like. It was still the right call.'"));
			Choice.Response = FString(TEXT("The assistant: 'Was it? Or was it the easy one?' She does not look at you."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("double_down"));
			Choice.Tag = FName(TEXT("double_down"));
			Choice.Text = FString(TEXT("Double down. 'He blocked the research. The research saves lives.'"));
			Choice.Response = FString(TEXT("The assistant: 'So does a city that trusts you. You are spending that, too.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.7b"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("fund_research"));
			Choice.Tag = FName(TEXT("fund_research"));
			Choice.Text = FString(TEXT("Fund the research. That is what the money was always for."));
			Choice.Response = FString(TEXT("The assistant: 'The research, then. It had better be worth him.' (Flag: t3_fund_research)"));
			Choice.Flag = FName(TEXT("t3_fund_research"));
			Choice.Followup = FString(TEXT("The money funds the research. In S1b, the lab remembers where its funding came from."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("keep_city"));
			Choice.Tag = FName(TEXT("keep_city"));
			Choice.Text = FString(TEXT("Keep it for the city. The plaza, the cameras, the name on the brass."));
			Choice.Response = FString(TEXT("The assistant: 'The city, then. You are buying it, one dead man at a time.' (Flag: t3_keep_city)"));
			Choice.Flag = FName(TEXT("t3_keep_city"));
			Choice.Followup = FString(TEXT("The money buys the city. In S1b, the plaza carries your name in brass."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T3B.9a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_donor"));
			Choice.Tag = FName(TEXT("the_donor"));
			Choice.Text = FString(TEXT("You are a donor. The car is a loaner. Tip him, and walk out."));
			Choice.Response = FString(TEXT("The attendant pockets the tip. 'Nice car, sir.' He forgets the plates."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_lost"));
			Choice.Tag = FName(TEXT("the_lost"));
			Choice.Text = FString(TEXT("You are lost. Ask him the way to the plaza, and walk out the other way."));
			Choice.Response = FString(TEXT("The attendant points. 'Plaza is that way, sir.' You walk out the other way."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.2a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("cigarettes"));
			Choice.Tag = FName(TEXT("cigarettes"));
			Choice.Text = FString(TEXT("Offer him cigarettes. Men on night rounds always take them."));
			Choice.Response = FString(TEXT("The watchman takes two. 'You are a surveyor, then. Survey away.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_truth"));
			Choice.Tag = FName(TEXT("the_truth"));
			Choice.Text = FString(TEXT("Tell him the truth: the extension will be condemned, and his round will end with it."));
			Choice.Response = FString(TEXT("The watchman: 'Then I will find another round. But not tonight.' He walks on."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.4"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("bribe"));
			Choice.Tag = FName(TEXT("bribe"));
			Choice.Text = FString(TEXT("Bribe him. Money is quiet."));
			Choice.Response = FString(TEXT("The foreman takes it. He forgets your face."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("threat"));
			Choice.Tag = FName(TEXT("threat"));
			Choice.Text = FString(TEXT("Threaten him. He has a family."));
			Choice.Response = FString(TEXT("The foreman goes pale. He will not talk. He will not sleep, either."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("truth"));
			Choice.Tag = FName(TEXT("truth"));
			Choice.Text = FString(TEXT("Tell him the truth: the extension will kill people one day."));
			Choice.Response = FString(TEXT("The foreman: 'Then why are you here?' You have no good answer."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 3;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.4a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("warn_him"));
			Choice.Tag = FName(TEXT("warn_him"));
			Choice.Text = FString(TEXT("Warn him: the line is condemned, and his round ends with it. Get off the crane."));
			Choice.Response = FString(TEXT("The operator climbs down. 'Then I will find another line.' (Flag: t4_warned_operator)"));
			Choice.Flag = FName(TEXT("t4_warned_operator"));
			Choice.Followup = FString(TEXT("The operator climbs down. In S2a, a man on that site remembers being warned."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. He is a surveyor's problem, not yours."));
			Choice.Response = FString(TEXT("The operator goes back to the crane. He will be on it when the line is condemned. (Flag: t4_silent_operator)"));
			Choice.Flag = FName(TEXT("t4_silent_operator"));
			Choice.Followup = FString(TEXT("Silence. In S2a, the crane stands empty \u2014 and nobody knows why."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.7b"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("pay_him"));
			Choice.Tag = FName(TEXT("pay_him"));
			Choice.Text = FString(TEXT("Pay him for the survey work. He earned it, even if the line is gone."));
			Choice.Response = FString(TEXT("The foreman: 'Paid, then. I will tell the men the line was condemned, not cursed.' (Flag: t4b_paid_foreman)"));
			Choice.Flag = FName(TEXT("t4b_paid_foreman"));
			Choice.Followup = FString(TEXT("The men are paid. In S2a, the site remembers a surveyor who paid."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_him"));
			Choice.Tag = FName(TEXT("leave_him"));
			Choice.Text = FString(TEXT("Leave him unpaid. The Squad does not pay witnesses."));
			Choice.Response = FString(TEXT("He watches you go. The men will hear about the surveyor who did not pay. (Flag: t4b_left_foreman)"));
			Choice.Flag = FName(TEXT("t4b_left_foreman"));
			Choice.Followup = FString(TEXT("Unpaid. In S2a, the men tell the story of the surveyor who did not pay."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.7d"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him: the line is condemned for good, and no train will ever run it."));
			Choice.Response = FString(TEXT("The operator: 'Then I will find another line, and another crane. A man needs a line to work.' (Flag: t4c_told_operator)"));
			Choice.Flag = FName(TEXT("t4c_told_operator"));
			Choice.Followup = FString(TEXT("He knows. In S2a, a crane operator stops waiting for a train that will never come."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let him wait for a train that will never come."));
			Choice.Response = FString(TEXT("He watches the empty sky, and waits, and the cranes stand still. (Flag: t4c_silent_operator)"));
			Choice.Flag = FName(TEXT("t4c_silent_operator"));
			Choice.Followup = FString(TEXT("Silence. In S2a, a man waits on an empty site for a line that is gone."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.7f"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him the line is gone for good."));
			Choice.Response = FString(TEXT("The son: 'Then the line is really gone. What will my father do now?' (Flag: t4d_told_son)"));
			Choice.Flag = FName(TEXT("t4d_told_son"));
			Choice.Followup = FString(TEXT("The line is gone for good, and the boy asks what his father will do now."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the boy keeps watching the yard, waiting for the work to come back. (Flag: t4d_silent_son)"));
			Choice.Flag = FName(TEXT("t4d_silent_son"));
			Choice.Followup = FString(TEXT("The yard stays quiet, and the boy keeps watching for the work to come back."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T4B.7h"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her no, the line is gone for good."));
			Choice.Response = FString(TEXT("The daughter: 'Then my father walks to an empty yard. I will walk with him.' (Flag: t4e_told_daughter)"));
			Choice.Flag = FName(TEXT("t4e_told_daughter"));
			Choice.Followup = FString(TEXT("The line is gone for good, and the girl walks to the yard with her father."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the girl keeps watching the gate, waiting for the cranes to move. (Flag: t4e_silent_daughter)"));
			Choice.Flag = FName(TEXT("t4e_silent_daughter"));
			Choice.Followup = FString(TEXT("The yard stays quiet, and the girl keeps watching the gate."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.2a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("help_her"));
			Choice.Tag = FName(TEXT("help_her"));
			Choice.Text = FString(TEXT("Help her find it. You are a clerk, and clerks help."));
			Choice.Response = FString(TEXT("The judge: 'Thank you. The ruling matters more than you know.' It does. That is the problem."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_shelf"));
			Choice.Tag = FName(TEXT("the_shelf"));
			Choice.Text = FString(TEXT("Point her at the wrong shelf. She will look there for an hour."));
			Choice.Response = FString(TEXT("The judge thanks you and walks to the wrong shelf. An hour, bought with a lie."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.4"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("fellow_clerk"));
			Choice.Tag = FName(TEXT("fellow_clerk"));
			Choice.Text = FString(TEXT("You are a clerk too. She believes you."));
			Choice.Response = FString(TEXT("The clerk: 'Oh. Sorry. The red box, then.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_judge"));
			Choice.Tag = FName(TEXT("the_judge"));
			Choice.Text = FString(TEXT("The judge sent you. She nods, and lets you pass."));
			Choice.Response = FString(TEXT("The clerk: 'Of course. Sorry, sir.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.5a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("take_it"));
			Choice.Tag = FName(TEXT("take_it"));
			Choice.Text = FString(TEXT("Take the note. It is the only thing in the city that says what she meant."));
			Choice.Response = FString(TEXT("The note, in your pocket. 'The decree must not pass.' (Flag: t5_took_note)"));
			Choice.Flag = FName(TEXT("t5_took_note"));
			Choice.Followup = FString(TEXT("The note, in your pocket. In S3, the judge's words are the only thing that says what she meant."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("leave_it"));
			Choice.Tag = FName(TEXT("leave_it"));
			Choice.Text = FString(TEXT("Leave it on her desk. She will find it, and wonder who read it."));
			Choice.Response = FString(TEXT("The note stays. She will find it, and wonder. (Flag: t5_left_note)"));
			Choice.Flag = FName(TEXT("t5_left_note"));
			Choice.Followup = FString(TEXT("The note stays on her desk. In S3, she finds it and wonders who read it."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.7b"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her the truth: the ruling was swapped, and the decree is coming."));
			Choice.Response = FString(TEXT("The clerk: 'Then the decree is already here, and I helped file it.' (Flag: t5b_told_clerk)"));
			Choice.Flag = FName(TEXT("t5b_told_clerk"));
			Choice.Followup = FString(TEXT("She knows. In S3, one clerk in the courthouse knows the decree was made, not passed."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_her"));
			Choice.Tag = FName(TEXT("lie_to_her"));
			Choice.Text = FString(TEXT("Lie to her. Say the ruling is safe in the archive."));
			Choice.Response = FString(TEXT("She believes you. She files the blank copy and goes home. (Flag: t5b_lied_clerk)"));
			Choice.Flag = FName(TEXT("t5b_lied_clerk"));
			Choice.Followup = FString(TEXT("She believes the lie. In S3, the blank copy is filed as if it were real."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.7d"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her the truth: the ruling was swapped, and the decree was made, not passed."));
			Choice.Response = FString(TEXT("The judge: 'Then the law is a forgery, and I am its clerk. I will write an injunction.' (Flag: t5c_told_judge)"));
			Choice.Flag = FName(TEXT("t5c_told_judge"));
			Choice.Followup = FString(TEXT("She knows. In S3, a judge writes an injunction against a decree that was made, not passed."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_her"));
			Choice.Tag = FName(TEXT("lie_to_her"));
			Choice.Text = FString(TEXT("Lie to her. Say the ruling is safe in the archive, and the law still holds."));
			Choice.Response = FString(TEXT("She believes you, and goes back to her desk, and the decree goes through as if it were law. (Flag: t5c_lied_judge)"));
			Choice.Flag = FName(TEXT("t5c_lied_judge"));
			Choice.Followup = FString(TEXT("She believes the lie. In S3, the decree stands as law, and the judge goes back to her desk."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.7f"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her the truth."));
			Choice.Response = FString(TEXT("The daughter: 'Then my mother knew what it cost. I want to know what she did next.' (Flag: t5d_told_daughter)"));
			Choice.Flag = FName(TEXT("t5d_told_daughter"));
			Choice.Followup = FString(TEXT("The file is the truth, and the daughter asks what her mother did next."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_her"));
			Choice.Tag = FName(TEXT("lie_to_her"));
			Choice.Text = FString(TEXT("Lie to her."));
			Choice.Response = FString(TEXT("You lie to her, and she nods like she already knows it is not true. (Flag: t5d_lied_daughter)"));
			Choice.Flag = FName(TEXT("t5d_lied_daughter"));
			Choice.Followup = FString(TEXT("She nods like she already knows it is not true."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T5B.7h"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her it came through."));
			Choice.Response = FString(TEXT("The marcher: 'Then the march worked, and the permit is on the docket.' (Flag: t5e_told_marcher)"));
			Choice.Flag = FName(TEXT("t5e_told_marcher"));
			Choice.Followup = FString(TEXT("The permit is on the docket, and the marcher knows the march worked."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_her"));
			Choice.Tag = FName(TEXT("lie_to_her"));
			Choice.Text = FString(TEXT("Lie to her."));
			Choice.Response = FString(TEXT("You lie to her, and she nods like she already knows the decree never lifted. (Flag: t5e_lied_marcher)"));
			Choice.Flag = FName(TEXT("t5e_lied_marcher"));
			Choice.Followup = FString(TEXT("She nods like she already knows the decree never lifted."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.2a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_round"));
			Choice.Tag = FName(TEXT("the_round"));
			Choice.Text = FString(TEXT("Ask about his round. Thirty years, and he knows every house."));
			Choice.Response = FString(TEXT("The postman: 'Thirty years. I know every house on it.' He does not know you just took one."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_weather"));
			Choice.Tag = FName(TEXT("the_weather"));
			Choice.Text = FString(TEXT("Talk about the weather. It is the safest lie in the world."));
			Choice.Response = FString(TEXT("The postman: 'Rain by noon, I reckon.' You agree. The letter is in your pocket."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.4"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("wrong_address"));
			Choice.Tag = FName(TEXT("wrong_address"));
			Choice.Text = FString(TEXT("Give him a wrong address. Riverside does not exist, today."));
			Choice.Response = FString(TEXT("The driver: 'Riverside? I have never heard of it.' He turns around."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("better_job"));
			Choice.Tag = FName(TEXT("better_job"));
			Choice.Text = FString(TEXT("Offer him a better job, elsewhere. He takes it."));
			Choice.Response = FString(TEXT("The driver: 'A better job? Where do I sign?' He turns around."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.4b"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her: they changed their minds. They are not coming."));
			Choice.Response = FString(TEXT("The neighbour: 'Oh. I made a pie.' She takes it back inside. (Flag: t6_told_neighbour)"));
			Choice.Flag = FName(TEXT("t6_told_neighbour"));
			Choice.Followup = FString(TEXT("The neighbour knows. In S3a, a pie goes back inside, uneaten."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let her wait with the pie."));
			Choice.Response = FString(TEXT("She waits, with the pie, for people who will never arrive. (Flag: t6_silent_neighbour)"));
			Choice.Flag = FName(TEXT("t6_silent_neighbour"));
			Choice.Followup = FString(TEXT("Silence. In S3a, a neighbour waits with a pie for people who never arrive."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.7b"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("reassure"));
			Choice.Tag = FName(TEXT("reassure"));
			Choice.Text = FString(TEXT("Reassure her: the family is happy where they are. The pie was not wasted."));
			Choice.Response = FString(TEXT("The neighbour: 'Then I will eat it myself, and think of them.' (Flag: t6b_reassured)"));
			Choice.Flag = FName(TEXT("t6b_reassured"));
			Choice.Followup = FString(TEXT("She eats the pie herself. In S3a, a neighbour remembers a kind lie about a family."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let her wait with the pie."));
			Choice.Response = FString(TEXT("She waits, with the pie, for people who will never arrive. (Flag: t6b_silent2)"));
			Choice.Flag = FName(TEXT("t6b_silent2"));
			Choice.Followup = FString(TEXT("Silence. In S3a, a neighbour waits with a pie for people who never arrive \u2014 twice over."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.7d"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him: a family almost lived here, and the house was almost theirs."));
			Choice.Response = FString(TEXT("The boy: 'Almost? Then where did they go? Did they not want the house?' (Flag: t6c_told_boy)"));
			Choice.Flag = FName(TEXT("t6c_told_boy"));
			Choice.Followup = FString(TEXT("He knows. In S3a, a boy in Josh's yard knows a family almost lived in his house."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let him play in a yard whose story he will never hear."));
			Choice.Response = FString(TEXT("He keeps playing, and the house stays a stranger's house, and the porch light comes on for him. (Flag: t6c_silent_boy)"));
			Choice.Flag = FName(TEXT("t6c_silent_boy"));
			Choice.Followup = FString(TEXT("Silence. In S3a, the house stays a stranger's house, and the boy never hears its story."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.7f"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him."));
			Choice.Response = FString(TEXT("The boy: 'Then a family lived here before us. Does the house remember them?' (Flag: t6d_told_grown)"));
			Choice.Flag = FName(TEXT("t6d_told_grown"));
			Choice.Followup = FString(TEXT("The house remembers the people who lived there, and the boy asks if it remembers him."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the boy keeps asking the walls. (Flag: t6d_silent_grown)"));
			Choice.Flag = FName(TEXT("t6d_silent_grown"));
			Choice.Followup = FString(TEXT("The boy keeps asking the walls."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T6B.7h"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her a family lived here before them."));
			Choice.Response = FString(TEXT("The daughter: 'Then the house remembers them, the way it will remember us.' (Flag: t6e_told_daughter)"));
			Choice.Flag = FName(TEXT("t6e_told_daughter"));
			Choice.Followup = FString(TEXT("The house remembers the people who lived there, and the girl asks if it remembers her."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing."));
			Choice.Response = FString(TEXT("You say nothing, and the girl keeps asking the walls. (Flag: t6e_silent_daughter)"));
			Choice.Flag = FName(TEXT("t6e_silent_daughter"));
			Choice.Followup = FString(TEXT("The girl keeps asking the walls."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.2a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_deal"));
			Choice.Tag = FName(TEXT("the_deal"));
			Choice.Text = FString(TEXT("Tell her the mayor will offer a deal. It is what she wants to hear."));
			Choice.Response = FString(TEXT("The protester: 'Then we wait. We can wait.' She will wait for a deal that no longer exists."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_truth"));
			Choice.Tag = FName(TEXT("the_truth"));
			Choice.Text = FString(TEXT("Tell her the truth: the mayor is afraid, and afraid men do not offer."));
			Choice.Response = FString(TEXT("The protester: 'Then we march anyway.' She will march into a crackdown you made."));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.3"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_deal"));
			Choice.Tag = FName(TEXT("the_deal"));
			Choice.Text = FString(TEXT("Ask about the deal. What would it have given them?"));
			Choice.Response = FString(TEXT("The aide: 'Peace, for a price. It would have worked.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("the_mayor"));
			Choice.Tag = FName(TEXT("the_mayor"));
			Choice.Text = FString(TEXT("Ask about the mayor. Is he afraid?"));
			Choice.Response = FString(TEXT("The aide: 'He is afraid. That is why he is offering.'"));
			Choice.Flag = NAME_None;
			Choice.Followup = FString(TEXT(""));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.5a"));
		Dialogue.Speaker = FString(TEXT("Rivers"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("comfort_her"));
			Choice.Tag = FName(TEXT("comfort_her"));
			Choice.Text = FString(TEXT("Comfort her: the deal was real, and someone saw it."));
			Choice.Response = FString(TEXT("The aide: 'You saw it too? Then it was real.' (Flag: t7_comforted_aide)"));
			Choice.Flag = FName(TEXT("t7_comforted_aide"));
			Choice.Followup = FString(TEXT("She believes someone saw the deal. In S4, one person in City Hall knows it was real."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("walk_past"));
			Choice.Tag = FName(TEXT("walk_past"));
			Choice.Text = FString(TEXT("Walk past. She is an aide's problem, not yours."));
			Choice.Response = FString(TEXT("You walk past. She cries alone, in City Hall. (Flag: t7_walked_past)"));
			Choice.Flag = FName(TEXT("t7_walked_past"));
			Choice.Followup = FString(TEXT("You walk past. In S4, the aide cries alone \u2014 and the deal is forgotten by everyone but her."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.7b"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("comfort_again"));
			Choice.Tag = FName(TEXT("comfort_again"));
			Choice.Text = FString(TEXT("Comfort her again: the deal was real, and someone saw it."));
			Choice.Response = FString(TEXT("The aide: 'You saw it too? Then it was real.' (Flag: t7b_comforted_again)"));
			Choice.Flag = FName(TEXT("t7b_comforted_again"));
			Choice.Followup = FString(TEXT("She believes it again. In S4, one person in City Hall still knows the deal was real."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("walk_past_again"));
			Choice.Tag = FName(TEXT("walk_past_again"));
			Choice.Text = FString(TEXT("Walk past again. She is an aide's problem, not yours."));
			Choice.Response = FString(TEXT("You walk past. She cries alone, in City Hall. (Flag: t7b_walked_again)"));
			Choice.Flag = FName(TEXT("t7b_walked_again"));
			Choice.Followup = FString(TEXT("You walk past again. In S4, the aide stops asking anyone if it was real."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.7d"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_him"));
			Choice.Tag = FName(TEXT("tell_him"));
			Choice.Text = FString(TEXT("Tell him: the deal was burned, and the crackdown happened instead."));
			Choice.Response = FString(TEXT("The mayor: 'Burned? Then I had nothing to offer, and the Guard did the rest.' (Flag: t7c_told_mayor)"));
			Choice.Flag = FName(TEXT("t7c_told_mayor"));
			Choice.Followup = FString(TEXT("He knows. In S4, a mayor knows his deal was burned, and the crackdown was the plan all along."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("say_nothing"));
			Choice.Tag = FName(TEXT("say_nothing"));
			Choice.Text = FString(TEXT("Say nothing. Let him look for a paper that no longer exists."));
			Choice.Response = FString(TEXT("He searches his desk, and the podium stays empty, and the city locks down without him. (Flag: t7c_silent_mayor)"));
			Choice.Flag = FName(TEXT("t7c_silent_mayor"));
			Choice.Followup = FString(TEXT("Silence. In S4, the mayor keeps looking for a paper that no longer exists."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.7f"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her the truth."));
			Choice.Response = FString(TEXT("The protester: 'Then the city paid it anyway. I will stay on the plaza.' (Flag: t7d_told_protester)"));
			Choice.Flag = FName(TEXT("t7d_told_protester"));
			Choice.Followup = FString(TEXT("The city paid it anyway, and the protester stays on the plaza."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_her"));
			Choice.Tag = FName(TEXT("lie_to_her"));
			Choice.Text = FString(TEXT("Lie to her."));
			Choice.Response = FString(TEXT("You lie to her, and she smiles like she has heard the lie before. (Flag: t7d_lied_protester)"));
			Choice.Flag = FName(TEXT("t7d_lied_protester"));
			Choice.Followup = FString(TEXT("She smiles like she has heard the lie before."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	{
		FEchoDialogueSpec Dialogue;
		Dialogue.BeatId = FName(TEXT("T7B.7h"));
		Dialogue.Speaker = FString(TEXT("Unit 14"));
		Dialogue.TimedSeconds = 0.0f;
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("tell_her"));
			Choice.Tag = FName(TEXT("tell_her"));
			Choice.Text = FString(TEXT("Tell her it was never signed."));
			Choice.Response = FString(TEXT("The aide: 'Then the deal was never signed, and I carried papers for nothing.' (Flag: t7e_told_aide)"));
			Choice.Flag = FName(TEXT("t7e_told_aide"));
			Choice.Followup = FString(TEXT("The deal was never signed, and the aide knows she carried papers for nothing."));
			Choice.ChoiceIndex = 1;
			Dialogue.Choices.Add(Choice);
		}
		{
			FEchoDialogueChoice Choice;
			Choice.ChoiceId = FName(TEXT("lie_to_her"));
			Choice.Tag = FName(TEXT("lie_to_her"));
			Choice.Text = FString(TEXT("Lie to her."));
			Choice.Response = FString(TEXT("You lie to her, and she smiles like she has heard the lie before. (Flag: t7e_lied_aide)"));
			Choice.Flag = FName(TEXT("t7e_lied_aide"));
			Choice.Followup = FString(TEXT("She smiles like she has heard the lie before."));
			Choice.ChoiceIndex = 2;
			Dialogue.Choices.Add(Choice);
		}
		Dialogues.Add(Dialogue.BeatId, Dialogue);
	}
	return Dialogues;
}
