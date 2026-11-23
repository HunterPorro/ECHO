// Historic data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_historic_data.py
// Mirrors the Python directors: 40 chapters, 332 beats, 90 choice effects, 45 beat effects
// (historic_beats.py BEATS / CHAPTERS / FIGURES /
// BEAT_EFFECTS / HISTORIC_QUESTS + dialogue.py
// CHOICE_EFFECTS after deepen/deepen3/deepen4.register()).

#include "EchoHistoricData.h"

const TMap<FName, FEchoHistoricChapterSpec>& FEchoHistoricData::GetChapters()
{
	static TMap<FName, FEchoHistoricChapterSpec> Chapters = BuildChapters();
	return Chapters;
}

const TArray<FName>& FEchoHistoricData::GetChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("H1")),
		FName(TEXT("H2")),
		FName(TEXT("H3")),
		FName(TEXT("H4")),
		FName(TEXT("H5")),
		FName(TEXT("H6")),
		FName(TEXT("H7")),
		FName(TEXT("H8")),
		FName(TEXT("H9")),
		FName(TEXT("H10")),
		FName(TEXT("H11")),
		FName(TEXT("H12")),
		FName(TEXT("H13")),
		FName(TEXT("H14")),
		FName(TEXT("H15")),
		FName(TEXT("H16")),
		FName(TEXT("H17")),
		FName(TEXT("H18")),
		FName(TEXT("H19")),
		FName(TEXT("H20")),
		FName(TEXT("H21")),
		FName(TEXT("H22")),
		FName(TEXT("H23")),
		FName(TEXT("H24")),
		FName(TEXT("H25")),
		FName(TEXT("H26")),
		FName(TEXT("H27")),
		FName(TEXT("H28")),
		FName(TEXT("H29")),
		FName(TEXT("H30")),
		FName(TEXT("H31")),
		FName(TEXT("H32")),
		FName(TEXT("H33")),
		FName(TEXT("H34")),
		FName(TEXT("H35")),
		FName(TEXT("H36")),
		FName(TEXT("H37")),
		FName(TEXT("H38")),
		FName(TEXT("H39")),
		FName(TEXT("H40")),
	};
	return Order;
}

const FEchoHistoricChapterSpec* FEchoHistoricData::FindChapter(FName ChapterId)
{
	return GetChapters().Find(ChapterId);
}

const FEchoHistoricChapterSpec* FEchoHistoricData::FindChapterForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoHistoricChapterSpec>& Pair : GetChapters())
	{
		if (Pair.Value.FindBeat(BeatId))
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

FName FEchoHistoricData::GetReturnChapter()
{
	return FName(TEXT("13b"));
}

FName FEchoHistoricData::GetReturnMap()
{
	return FName(TEXT("L_Josh_FAR"));
}

const TArray<FEchoHistoricChoiceEffect>& FEchoHistoricData::GetChoiceEffects()
{
	static TArray<FEchoHistoricChoiceEffect> Effects = BuildChoiceEffects();
	return Effects;
}

const FEchoHistoricChoiceEffect* FEchoHistoricData::FindChoiceEffect(FName BeatId, FName Tag)
{
	for (const FEchoHistoricChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId && Effect.Tag == Tag)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TArray<FName> FEchoHistoricData::GetChoiceTags(FName BeatId)
{
	TArray<FName> Tags;
	for (const FEchoHistoricChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			Tags.Add(Effect.Tag);
		}
	}
	return Tags;
}

const TArray<FEchoHistoricBeatEffect>& FEchoHistoricData::GetBeatEffects()
{
	static TArray<FEchoHistoricBeatEffect> Effects = BuildBeatEffects();
	return Effects;
}

const FEchoHistoricBeatEffect* FEchoHistoricData::FindBeatEffect(FName BeatId)
{
	for (const FEchoHistoricBeatEffect& Effect : GetBeatEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TMap<FName, FEchoHistoricChapterSpec> FEchoHistoricData::BuildChapters()
{
	TMap<FName, FEchoHistoricChapterSpec> Chapters;
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H1"));
		Chapter.QuestId = FName(TEXT("Q_HIST_CHINA"));
		Chapter.Figure = FString(TEXT("Cai Lun"));
		Chapter.Year = FString(TEXT("105 CE"));
		Chapter.Place = FString(TEXT("Luoyang, Han China"));
		Chapter.Threat = FString(TEXT("paper \u2014 the Squad wants the presentation to Emperor He to never happen"));
		Chapter.Map = FName(TEXT("L_Historic_China105"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.1"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("Arrival, Luoyang 105"));
			Beat.Objective = FString(TEXT("105 CE. Luoyang. Walk to the paper workshop."));
			Beat.Trigger = FName(TEXT("TRG_H1_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Luoyang, 105 CE. Paper does not exist yet \u2014 not in this city, not anywhere."));
			Beat.OnDone = FString(TEXT("The workshop is ahead. Cai Lun is inside, and so is the Squad's man."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.2"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("The Workshop"));
			Beat.Objective = FString(TEXT("Timeline Sight: the paper, drying on the frames."));
			Beat.Trigger = FName(TEXT("TRG_H1_Workshop"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. Bark, hemp, rags \u2014 turned into something that holds words."));
			Beat.OnDone = FString(TEXT("He is about to show it to an emperor. The Squad wants that to never happen."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.3"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("Three Steps"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the steps of making paper. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H1_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the corners of the workshop. The recipe, leaking backwards."));
			Beat.OnDone = FString(TEXT("Three steps. Bark, hemp, rag. Paper is a recipe, and recipes can be stolen."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.4"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("The Recipe"));
			Beat.Objective = FString(TEXT("Work out which material goes to which step. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H1_Recipe"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each material to its step (D.link)."));
			Beat.OnDone = FString(TEXT("The recipe is real. The Squad's man does not know it \u2014 that is his weakness."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.5"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The Squad's man moves toward Cai Lun. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H1_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("He has a knife under his sleeve. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Cai Lun is alive \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.6"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("The Assassin"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the Squad's man goes."));
			Beat.Trigger = FName(TEXT("TRG_H1_Assassin"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The Squad's man checks the courtyard \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves through the gate, empty-handed. He will report that the job failed."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.7"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("The Presentation"));
			Beat.Objective = FString(TEXT("Hold the paper up as Cai Lun presents it. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H1_Presentation"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the paper, in the light, while the court watches."));
			Beat.OnDone = FString(TEXT("The paper holds. An emperor nods. Somewhere, a library gains a century."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.7a"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("The Sample Sheet"));
			Beat.Objective = FString(TEXT("Take a sample sheet from the drying frame, while the Squad's man is led away."));
			Beat.Trigger = FName(TEXT("TRG_H1_Sample"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): a sample sheet, from the drying frame \u2014 while the Squad's man is led away."));
			Beat.OnDone = FString(TEXT("The sheet is in your pocket. In the present, the library has a sample of the first paper."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.7b"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("The Inkstone"));
			Beat.Objective = FString(TEXT("Cai Lun signs the presentation. Give him your inkstone, or keep it."));
			Beat.Trigger = FName(TEXT("TRG_H1_Inkstone"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("He reaches for a brush. Your inkstone is in your pocket \u2014 worn smooth on one side."));
			Beat.OnDone = FString(TEXT("The presentation is signed. What you gave, or kept, is in the present now."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H1B.8"));
			Beat.ChapterId = FName(TEXT("H1"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Paper survives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H1_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Lakemont library's oldest paper is dated 105 CE."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H2"));
		Chapter.QuestId = FName(TEXT("Q_HIST_FLORENCE"));
		Chapter.Figure = FString(TEXT("Lorenzo de' Medici"));
		Chapter.Year = FString(TEXT("1478"));
		Chapter.Place = FString(TEXT("Florence"));
		Chapter.Threat = FString(TEXT("the Medici \u2014 the Squad is backing the Pazzi assassins in the Duomo"));
		Chapter.Map = FName(TEXT("L_Historic_Florence1478"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.1"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("Arrival, Florence 1478"));
			Beat.Objective = FString(TEXT("1478. Florence. Walk to the Duomo."));
			Beat.Trigger = FName(TEXT("TRG_H2_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Florence, 1478. Easter Sunday. The Duomo is full, and the Pazzi are inside it."));
			Beat.OnDone = FString(TEXT("The Duomo is ahead. Lorenzo is inside \u2014 and so are the assassins."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.2"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Duomo"));
			Beat.Objective = FString(TEXT("Timeline Sight: the Mass, and the daggers under the cloaks."));
			Beat.Trigger = FName(TEXT("TRG_H2_Duomo"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A Mass, a bell, and men who are not praying."));
			Beat.OnDone = FString(TEXT("The Squad is not here to pray. They are here to make sure the daggers land."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.3"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Conspirators"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the conspiracy, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H2_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the Duomo. A dagger, a letter, a bell."));
			Beat.OnDone = FString(TEXT("Three pieces. The conspiracy was planned for months \u2014 and the Squad joined it late."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.4"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("Two Brothers"));
			Beat.Objective = FString(TEXT("Lorenzo and Giuliano are both here. Warn one of them \u2014 you cannot warn both."));
			Beat.Trigger = FName(TEXT("TRG_H2_Warn"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("Two brothers, one warning. Choose who hears it."));
			Beat.OnDone = FString(TEXT("The warning lands. History takes the other one anyway \u2014 that was never the Squad's doing."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.4a"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Conspirators' Parts"));
			Beat.Objective = FString(TEXT("Three pieces from the flickers \u2014 a dagger, a letter, a bell. Link each to what it proves."));
			Beat.Trigger = FName(TEXT("TRG_H2_Parts"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 pieces of the conspiracy (D.link)"));
			Beat.OnStart = FString(TEXT("The flickers, held still: a dagger, a letter, a bell. Each one proves something."));
			Beat.OnDone = FString(TEXT("Three links. The conspiracy was planned for months \u2014 and the Squad joined it late."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.5"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The assassins move. Stop them \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H2_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The daggers are out. You have seconds. How do you stop them?"));
			Beat.OnDone = FString(TEXT("Lorenzo is alive, bleeding but alive, in the sacristy. The crowd is screaming."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.6"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Sacristy"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the assassins go."));
			Beat.Trigger = FName(TEXT("TRG_H2_Assassin"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The assassins check the sacristy door \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("They flee into the piazza. Lorenzo lives. That is the whole job."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.7"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Medici Coin"));
			Beat.Objective = FString(TEXT("Take the coin from the floor. An Echo \u2014 an object from an erased timeline."));
			Beat.Trigger = FName(TEXT("TRG_H2_Coin"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("The coin, on the Duomo floor. Take it \u2014 it is an Echo now."));
			Beat.OnDone = FString(TEXT("Coin in your pocket. A Florence that the timeline forgot."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.7a"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Piazza, After"));
			Beat.Objective = FString(TEXT("Timeline Sight: the piazza, after \u2014 the crowd thinning, the Squad's men melting into it."));
			Beat.Trigger = FName(TEXT("TRG_H2_PiazzaAfter"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The piazza, after \u2014 the crowd thinning, the Squad's men melting into it."));
			Beat.OnDone = FString(TEXT("The assassins are gone. The piazza keeps its dead and its living, and does not know which is which yet."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.7b"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("The Bells"));
			Beat.Objective = FString(TEXT("Ring the Duomo bells \u2014 the signal that Lorenzo lives."));
			Beat.Trigger = FName(TEXT("TRG_H2_Bells"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): ring the Duomo bells \u2014 the signal that Lorenzo lives."));
			Beat.OnDone = FString(TEXT("The bells ring. In the present, the museum rings one on Easter, and nobody knows why."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H2B.8"));
			Beat.ChapterId = FName(TEXT("H2"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Lorenzo lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H2_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Lakemont's art museum has a Medici wing it never had before."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H3"));
		Chapter.QuestId = FName(TEXT("Q_HIST_KYOTO"));
		Chapter.Figure = FString(TEXT("Sakamoto Ryoma"));
		Chapter.Year = FString(TEXT("1867"));
		Chapter.Place = FString(TEXT("Kyoto"));
		Chapter.Threat = FString(TEXT("the restoration \u2014 the Squad is with the assassins at the Omiya inn"));
		Chapter.Map = FName(TEXT("L_Historic_Kyoto1867"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.1"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("Arrival, Kyoto 1867"));
			Beat.Objective = FString(TEXT("1867. Kyoto. Walk to the Omiya inn."));
			Beat.Trigger = FName(TEXT("TRG_H3_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Kyoto, 1867. Snow, lanterns, and an inn where a man is about to die."));
			Beat.OnDone = FString(TEXT("The inn is ahead. Ryoma is inside \u2014 and so are the assassins."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.2"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("The Inn"));
			Beat.Objective = FString(TEXT("Timeline Sight: Ryoma at the table, writing the future."));
			Beat.Trigger = FName(TEXT("TRG_H3_Inn"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. Ryoma, writing letters about a Japan that does not exist yet."));
			Beat.OnDone = FString(TEXT("The letters are the reason the Squad is here. A future, written down, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.3"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the night, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H3_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the inn. A sword, a letter, a lantern."));
			Beat.OnDone = FString(TEXT("Three pieces. The assassins come at night, through the back, when the lanterns are low."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.4"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("The Escape"));
			Beat.Objective = FString(TEXT("Work out Ryoma's escape route. Place the steps in order."));
			Beat.Trigger = FName(TEXT("TRG_H3_Escape"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 escape steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("The route is real: back door, alley, river. The Squad does not know the alley."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.5"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The assassins move toward the stairs. Stop them \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H3_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("Footsteps on the stairs. You have seconds. How do you stop them?"));
			Beat.OnDone = FString(TEXT("It worked. Ryoma is out the back door \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.6"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("The Assassins"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the assassins go."));
			Beat.Trigger = FName(TEXT("TRG_H3_Assassins"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The assassins check the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("They leave through the front, empty-handed. The inn keeps its guest."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.7"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("Hold the Door"));
			Beat.Objective = FString(TEXT("Hold the back door while Ryoma slips out. Do not let go."));
			Beat.Trigger = FName(TEXT("TRG_H3_Door"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the back door \u2014 Ryoma is on the other side of it."));
			Beat.OnDone = FString(TEXT("The door holds. Ryoma is gone into the snow. The letters go with him."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.7a"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("The Snow"));
			Beat.Objective = FString(TEXT("Timeline Sight: the snow street \u2014 the assassins searching house by house, finding nothing."));
			Beat.Trigger = FName(TEXT("TRG_H3_Snow"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The snow street \u2014 the assassins searching house by house, and finding nothing."));
			Beat.OnDone = FString(TEXT("They search the street in the snow. Ryoma is already gone, and the snow covers his tracks."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.7b"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("The Letter"));
			Beat.Objective = FString(TEXT("Ryoma's letter is on the table. Copy it, or leave it where he wrote it."));
			Beat.Trigger = FName(TEXT("TRG_H3_Letter"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The letter, half-written, on the table. The ink is still wet."));
			Beat.OnDone = FString(TEXT("The letter is decided. In the present, the archive holds what you carried \u2014 or what you left."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H3B.8"));
			Beat.ChapterId = FName(TEXT("H3"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Ryoma lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H3_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A letter from Ryoma is in the Lakemont archive."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H4"));
		Chapter.QuestId = FName(TEXT("Q_HIST_EGYPT"));
		Chapter.Figure = FString(TEXT("Imhotep"));
		Chapter.Year = FString(TEXT("c. 2650 BCE"));
		Chapter.Place = FString(TEXT("Saqqara, Egypt"));
		Chapter.Threat = FString(TEXT("the step pyramid \u2014 the Squad wants the architect dead before it rises"));
		Chapter.Map = FName(TEXT("L_Historic_Egypt2650"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.1"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("Arrival, Saqqara"));
			Beat.Objective = FString(TEXT("c. 2650 BCE. Saqqara. Walk to the building site."));
			Beat.Trigger = FName(TEXT("TRG_H4_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Saqqara, before the pyramid. Stone, dust, and a building that has never existed before."));
			Beat.OnDone = FString(TEXT("The site is ahead. Imhotep is there \u2014 and so is the Squad's man."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.2"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("The Site"));
			Beat.Objective = FString(TEXT("Timeline Sight: the pyramid, rising in steps no one has built before."));
			Beat.Trigger = FName(TEXT("TRG_H4_Site"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A pyramid, in steps. Nobody has ever stacked stone like this."));
			Beat.OnDone = FString(TEXT("The Squad wants the architect dead before the first step is finished."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.3"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the build, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H4_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the site. A limestone block, a reed plan, a copper chisel."));
			Beat.OnDone = FString(TEXT("Three pieces. The plan is a reed drawing \u2014 and the Squad wants the man who drew it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.4"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("The Architect"));
			Beat.Objective = FString(TEXT("Imhotep is at the ramp. Speak to him, or warn the overseer instead."));
			Beat.Trigger = FName(TEXT("TRG_H4_Architect"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The architect does not look up from his plan. The overseer is watching the gate."));
			Beat.OnDone = FString(TEXT("He hears you. Or the overseer does. Either way, the guard doubles."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.5"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The Squad's man moves toward the ramp. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H4_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("A copper blade, in the dust. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Imhotep is alive, still drawing \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.6"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("The Blade"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the Squad's man goes."));
			Beat.Trigger = FName(TEXT("TRG_H4_Blade"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The Squad's man checks the camp \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the Nile, empty-handed. The site keeps its architect."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.7"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("The Plan"));
			Beat.Objective = FString(TEXT("Work out which plan the Squad was after. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H4_Plan"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right plan (D.pick)."));
			Beat.OnDone = FString(TEXT("The step plan. Not the tomb, not the temple \u2014 the steps. That is what they wanted to erase."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.7a"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("The Workers"));
			Beat.Objective = FString(TEXT("Timeline Sight: the work gang, at the ramp \u2014 the doubled guard marching the Squad's man off the site."));
			Beat.Trigger = FName(TEXT("TRG_H4_Workers"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The work gang, at the ramp \u2014 the overseer's doubled guard marching the Squad's man off the site."));
			Beat.OnDone = FString(TEXT("The guard marches him to the Nile road. The workers go back to the stone, as if nothing happened. Something did."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.7b"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("The Chisel"));
			Beat.Objective = FString(TEXT("Pick up the copper chisel the Squad's man dropped."));
			Beat.Trigger = FName(TEXT("TRG_H4_Chisel"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the copper chisel, dropped in the dust."));
			Beat.OnDone = FString(TEXT("The chisel is in your pocket. In the present, it is in the Lakemont museum, labelled wrong."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H4B.8"));
			Beat.ChapterId = FName(TEXT("H4"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Imhotep lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H4_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The step-pyramid plan is in the Lakemont museum."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H5"));
		Chapter.QuestId = FName(TEXT("Q_HIST_SYRACUSE"));
		Chapter.Figure = FString(TEXT("Archimedes"));
		Chapter.Year = FString(TEXT("212 BCE"));
		Chapter.Place = FString(TEXT("Syracuse"));
		Chapter.Threat = FString(TEXT("the circles \u2014 a Roman soldier, egged on by a Squad agent, is about to kill him"));
		Chapter.Map = FName(TEXT("L_Historic_Syracuse212"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.1"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("Arrival, Syracuse 212 BCE"));
			Beat.Objective = FString(TEXT("212 BCE. Syracuse. Walk to the courtyard."));
			Beat.Trigger = FName(TEXT("TRG_H5_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Syracuse, 212 BCE. The city has fallen. A soldier is walking toward an old man."));
			Beat.OnDone = FString(TEXT("The courtyard is ahead. Archimedes is in it \u2014 and so is the soldier."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.2"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The Courtyard"));
			Beat.Objective = FString(TEXT("Timeline Sight: Archimedes, drawing circles in the sand."));
			Beat.Trigger = FName(TEXT("TRG_H5_Courtyard"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An old man, drawing circles, while his city burns."));
			Beat.OnDone = FString(TEXT("The Squad's agent is beside the soldier, talking. The soldier is listening."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.3"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the morning, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H5_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the courtyard. A circle, a lever, a mirror."));
			Beat.OnDone = FString(TEXT("Three pieces. The soldier comes at noon, when the sun is high and the mirrors are bright."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.4"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The Circles"));
			Beat.Objective = FString(TEXT("Archimedes does not look up. Speak to him, or leave him to his circles."));
			Beat.Trigger = FName(TEXT("TRG_H5_Circles"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("'Do not disturb my circles.' He says it without looking up. He is right, and he is wrong."));
			Beat.OnDone = FString(TEXT("He nods, once, without looking up. That is all the thanks you get. It is enough."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.4a"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The Machines"));
			Beat.Objective = FString(TEXT("Three machines in the courtyard \u2014 a claw, a mirror, a screw. Link each to what it does."));
			Beat.Trigger = FName(TEXT("TRG_H5_Machines"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 machines to what they do (D.link)"));
			Beat.OnStart = FString(TEXT("The claw, the mirror, the screw. Each one does something the Squad would rather it did not."));
			Beat.OnDone = FString(TEXT("Three links. You know his machines now \u2014 and which one the Squad came for."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.5"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The soldier raises his sword. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H5_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The sword is up. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Archimedes is alive, still drawing \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.6"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The Soldier"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the soldier goes."));
			Beat.Trigger = FName(TEXT("TRG_H5_Soldier"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The soldier checks the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the wall, sword down. The courtyard keeps its old man."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.7"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The Mirror"));
			Beat.Objective = FString(TEXT("Take the bronze mirror from the courtyard. An Echo \u2014 an object from an erased timeline."));
			Beat.Trigger = FName(TEXT("TRG_H5_Mirror"));
			Beat.Mechanic = FString(TEXT("collectible"));
			Beat.OnStart = FString(TEXT("The mirror, on the ground. Take it \u2014 it is an Echo now."));
			Beat.OnDone = FString(TEXT("Mirror in your pocket. A Syracuse that the timeline forgot."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.7a"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The City, After"));
			Beat.Objective = FString(TEXT("Timeline Sight: the street, after \u2014 the soldier reporting to the Squad agent, and the agent shaking his head."));
			Beat.Trigger = FName(TEXT("TRG_H5_CityAfter"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. The street, after \u2014 the soldier reporting to the Squad agent, and the agent shaking his head."));
			Beat.OnDone = FString(TEXT("The soldier reports a failure. The agent does not shout. That is worse \u2014 it means he is already planning the next one."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.7b"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("The Rubbing"));
			Beat.Objective = FString(TEXT("The circles are in the sand. Take a rubbing of them, or leave them untouched."));
			Beat.Trigger = FName(TEXT("TRG_H5_Rubbing"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The circles, in the sand, unbroken. Paper and charcoal, or nothing at all."));
			Beat.OnDone = FString(TEXT("The circles are decided. In the present, the library holds what you carried \u2014 or what you left."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H5B.8"));
			Beat.ChapterId = FName(TEXT("H5"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Archimedes lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H5_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Archimedes' circle diagram is in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H6"));
		Chapter.QuestId = FName(TEXT("Q_HIST_ALEXANDRIA"));
		Chapter.Figure = FString(TEXT("Hypatia"));
		Chapter.Year = FString(TEXT("415 CE"));
		Chapter.Place = FString(TEXT("Alexandria"));
		Chapter.Threat = FString(TEXT("the library \u2014 the Squad is steering the mob that will murder her"));
		Chapter.Map = FName(TEXT("L_Historic_Alexandria415"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.1"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("Arrival, Alexandria 415"));
			Beat.Objective = FString(TEXT("415 CE. Alexandria. Walk to the library."));
			Beat.Trigger = FName(TEXT("TRG_H6_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Alexandria, 415 CE. The library is open, and the mob is already gathering."));
			Beat.OnDone = FString(TEXT("The library is ahead. Hypatia is inside \u2014 and so is the Squad's man."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.2"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("The Library"));
			Beat.Objective = FString(TEXT("Timeline Sight: Hypatia, teaching geometry while the city argues outside."));
			Beat.Trigger = FName(TEXT("TRG_H6_Library"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, drawing circles on a tablet, while a crowd shouts in the street."));
			Beat.OnDone = FString(TEXT("The Squad's man is in the crowd, feeding it. The mob does not know it is being steered."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.3"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 her work, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H6_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the library. A scroll, a star chart, a sum."));
			Beat.OnDone = FString(TEXT("Three pieces. Euclid, Ptolemy, Diophantus \u2014 her commentaries are the reason the Squad is here."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.4"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("The Commentaries"));
			Beat.Objective = FString(TEXT("Work out which commentary goes to which subject. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H6_Commentary"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each work to its subject (D.link)."));
			Beat.OnDone = FString(TEXT("The commentaries are real. The Squad's man cannot read them \u2014 that is his weakness."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.5"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The mob moves toward the library door. Stop them \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H6_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("The crowd is at the door. You have seconds. How do you stop them?"));
			Beat.OnDone = FString(TEXT("It worked. Hypatia is alive, still teaching \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.6"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("The Mob"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the Squad's man goes."));
			Beat.Trigger = FName(TEXT("TRG_H6_Mob"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The Squad's man checks the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the harbor, empty-handed. The crowd thins, confused, and goes home."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.7"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("Hold the Scroll"));
			Beat.Objective = FString(TEXT("Hold the scroll up as Hypatia finishes the lesson. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H6_Scroll"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the scroll, in the light, while the students watch."));
			Beat.OnDone = FString(TEXT("The scroll holds. A student copies the proof. Somewhere, a library gains a book."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H6B.8"));
			Beat.ChapterId = FName(TEXT("H6"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Hypatia lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H6_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Lakemont library holds her commentary on Euclid."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H7"));
		Chapter.QuestId = FName(TEXT("Q_HIST_FLORENCE1503"));
		Chapter.Figure = FString(TEXT("Leonardo da Vinci"));
		Chapter.Year = FString(TEXT("1503"));
		Chapter.Place = FString(TEXT("Florence"));
		Chapter.Threat = FString(TEXT("the workshop \u2014 the Squad's agent poses as a patron's man, come to burn the sketches"));
		Chapter.Map = FName(TEXT("L_Historic_Florence1503"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.1"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("Arrival, Florence 1503"));
			Beat.Objective = FString(TEXT("1503. Florence. Walk to the workshop."));
			Beat.Trigger = FName(TEXT("TRG_H7_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Florence, 1503. A workshop, a half-painted smile, and a man who draws everything."));
			Beat.OnDone = FString(TEXT("The workshop is ahead. Leonardo is inside \u2014 and so is the patron's man."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.2"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("The Workshop"));
			Beat.Objective = FString(TEXT("Timeline Sight: Leonardo, painting a smile no one can quite place."));
			Beat.Trigger = FName(TEXT("TRG_H7_Workshop"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A man, painting a smile, while his sketches pile up around him."));
			Beat.OnDone = FString(TEXT("The Squad's agent is not here for the painting. He is here for the sketches underneath it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.3"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the workshop, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H7_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the workshop. A sketch, a wing, a smile."));
			Beat.OnDone = FString(TEXT("Three pieces. The flying machine, the hand, the portrait \u2014 the Squad wants the machine."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.4"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("The Sketches"));
			Beat.Objective = FString(TEXT("Work out which sketch the Squad wants to burn. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H7_Sketches"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right sketch (D.pick)."));
			Beat.OnDone = FString(TEXT("The flying machine. Not the portrait, not the hand \u2014 the machine. That is what they came for."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.5"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The patron's man moves toward the sketches. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H7_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("A lamp, near the paper. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Leonardo is alive, sketches under his arm \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.6"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("The Patron's Man"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the patron's man goes."));
			Beat.Trigger = FName(TEXT("TRG_H7_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The patron's man checks the courtyard \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves through the street, empty-handed. The workshop keeps its sketches."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.7"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("Hold the Sketch"));
			Beat.Objective = FString(TEXT("Hold the flying-machine sketch up, in the light. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H7_Sketch"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the flying-machine sketch, in the light."));
			Beat.OnDone = FString(TEXT("The sketch holds. Mirror writing, a wing, a machine that has never flown \u2014 yet."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H7B.8"));
			Beat.ChapterId = FName(TEXT("H7"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Leonardo lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H7_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A Leonardo sketchbook page is in the Lakemont museum."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H8"));
		Chapter.QuestId = FName(TEXT("Q_HIST_LONDON"));
		Chapter.Figure = FString(TEXT("Ada Lovelace"));
		Chapter.Year = FString(TEXT("1843"));
		Chapter.Place = FString(TEXT("London"));
		Chapter.Threat = FString(TEXT("the Notes \u2014 the Squad wants the Analytical Engine notes destroyed before they are printed"));
		Chapter.Map = FName(TEXT("L_Historic_London1843"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.1"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("Arrival, London 1843"));
			Beat.Objective = FString(TEXT("1843. London. Walk to the study."));
			Beat.Trigger = FName(TEXT("TRG_H8_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("London, 1843. A study, an engine that does not exist yet, and notes about it."));
			Beat.OnDone = FString(TEXT("The study is ahead. Ada is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.2"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("The Study"));
			Beat.Objective = FString(TEXT("Timeline Sight: Ada, writing numbers that will run a machine that does not exist yet."));
			Beat.Trigger = FName(TEXT("TRG_H8_Study"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, writing numbers in the margin \u2014 numbers that are, themselves, a machine."));
			Beat.OnDone = FString(TEXT("The Notes are the reason the Squad is here. An algorithm, written down, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.3"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H8_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the study. A gear, a card, a number."));
			Beat.OnDone = FString(TEXT("Three pieces. The Engine runs on cards and counts \u2014 and the Squad does not understand either."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.4"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("The Program"));
			Beat.Objective = FString(TEXT("Work out the program's steps. Place them in order."));
			Beat.Trigger = FName(TEXT("TRG_H8_Program"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 program steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("The program is real: set the numbers, loop, print the result. The Squad wants the paper, not the idea."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.5"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward the desk. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H8_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the Notes. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Ada is alive, Notes in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.6"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H8_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the garden, empty-handed. The study keeps its Notes."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.7"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("Hold the Notes"));
			Beat.Objective = FString(TEXT("Hold the Notes up as Ada finishes the page. Do not drop them."));
			Beat.Trigger = FName(TEXT("TRG_H8_Notes"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the Notes, in the light, while she writes the last line."));
			Beat.OnDone = FString(TEXT("The Notes hold. The first algorithm, written down \u2014 and it will be printed."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H8B.8"));
			Beat.ChapterId = FName(TEXT("H8"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Ada lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H8_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Ada Lovelace's Notes are in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H9"));
		Chapter.QuestId = FName(TEXT("Q_HIST_PARIS"));
		Chapter.Figure = FString(TEXT("Marie Curie"));
		Chapter.Year = FString(TEXT("1898"));
		Chapter.Place = FString(TEXT("Paris"));
		Chapter.Threat = FString(TEXT("the shed \u2014 the Squad wants the pitchblende samples, and the woman who reads them, gone"));
		Chapter.Map = FName(TEXT("L_Historic_Paris1898"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.1"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("Arrival, Paris 1898"));
			Beat.Objective = FString(TEXT("1898. Paris. Walk to the shed."));
			Beat.Trigger = FName(TEXT("TRG_H9_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Paris, 1898. A shed behind the school, glowing faintly, and a woman who is not afraid of it."));
			Beat.OnDone = FString(TEXT("The shed is ahead. Marie is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.2"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("The Shed"));
			Beat.Objective = FString(TEXT("Timeline Sight: Marie, stirring a crucible in a shed that glows."));
			Beat.Trigger = FName(TEXT("TRG_H9_Shed"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, stirring pitchblende in a shed. The glow is the work, not the danger \u2014 yet."));
			Beat.OnDone = FString(TEXT("The samples are the reason the Squad is here. A new element, found, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.3"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the shed, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H9_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the shed. A crucible, a sample, a glow."));
			Beat.OnDone = FString(TEXT("Three pieces. The ore, the notebook, the glow \u2014 the Squad wants the ore, and the woman who reads it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.4"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("The Ores"));
			Beat.Objective = FString(TEXT("Work out which ore hides which element. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H9_Ores"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each ore to the element it hides (D.link)."));
			Beat.OnDone = FString(TEXT("The elements are real. The Squad's agent cannot tell them apart \u2014 that is his weakness."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.5"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward the bench. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H9_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the samples. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Marie is alive, samples in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.6"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H9_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the yard \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the street, empty-handed. The shed keeps its samples."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.7"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("Hold the Sample"));
			Beat.Objective = FString(TEXT("Hold the sample up, in the light. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H9_Sample"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the sample, in the light \u2014 it glows, faintly, in your hand."));
			Beat.OnDone = FString(TEXT("The sample holds. A new element, in a jar, in a shed in Paris. It will have a name."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H9B.8"));
			Beat.ChapterId = FName(TEXT("H9"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Marie lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H9_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A copy of a Curie notebook page is in the Lakemont museum."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H10"));
		Chapter.QuestId = FName(TEXT("Q_HIST_CAMBRIDGE"));
		Chapter.Figure = FString(TEXT("Alan Turing"));
		Chapter.Year = FString(TEXT("1936"));
		Chapter.Place = FString(TEXT("Cambridge"));
		Chapter.Threat = FString(TEXT("the paper \u2014 the Squad wants On Computable Numbers destroyed before it is read"));
		Chapter.Map = FName(TEXT("L_Historic_Cambridge1936"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.1"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("Arrival, Cambridge 1936"));
			Beat.Objective = FString(TEXT("1936. Cambridge. Walk to the college."));
			Beat.Trigger = FName(TEXT("TRG_H10_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Cambridge, 1936. A college, a young man, and a paper about a machine that can be any machine."));
			Beat.OnDone = FString(TEXT("The college is ahead. Turing is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.2"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("The College"));
			Beat.Objective = FString(TEXT("Timeline Sight: Turing, writing a paper about a machine that can be any machine."));
			Beat.Trigger = FName(TEXT("TRG_H10_College"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A young man, writing tables of numbers \u2014 a machine, described, that does not exist yet."));
			Beat.OnDone = FString(TEXT("The paper is the reason the Squad is here. An idea, written down, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.3"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the college, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H10_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the college. A table, a tape, a number."));
			Beat.OnDone = FString(TEXT("Three pieces. The table, the tape, the question \u2014 the Squad wants the table."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.4"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("The Machine"));
			Beat.Objective = FString(TEXT("Work out which table the Squad wants to destroy. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H10_Machine"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right table (D.pick)."));
			Beat.OnDone = FString(TEXT("The universal machine. Not the adding table, not the cipher \u2014 the universal one. That is what they came for."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.5"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward the desk. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H10_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the paper. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Turing is alive, paper in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.6"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H10_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the court \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the river, empty-handed. The college keeps its paper."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.7"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("Hold the Paper"));
			Beat.Objective = FString(TEXT("Hold the paper up as Turing finishes the page. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H10_Paper"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the paper, in the light, while he writes the last line."));
			Beat.OnDone = FString(TEXT("The paper holds. A machine that can be any machine \u2014 written down, in 1936."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H10B.8"));
			Beat.ChapterId = FName(TEXT("H10"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Turing lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H10_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Turing's 1936 paper is in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H11"));
		Chapter.QuestId = FName(TEXT("Q_HIST_MAINZ"));
		Chapter.Figure = FString(TEXT("Johannes Gutenberg"));
		Chapter.Year = FString(TEXT("1455"));
		Chapter.Place = FString(TEXT("Mainz"));
		Chapter.Threat = FString(TEXT("the press \u2014 the Squad wants the movable type destroyed before the Bible is printed"));
		Chapter.Map = FName(TEXT("L_Historic_Mainz1455"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.1"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("Arrival, Mainz 1455"));
			Beat.Objective = FString(TEXT("1455. Mainz. Walk to the press."));
			Beat.Trigger = FName(TEXT("TRG_H11_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Mainz, 1455. A workshop, a press, and a book that will change who can read."));
			Beat.OnDone = FString(TEXT("The press is ahead. Gutenberg is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.2"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("The Press"));
			Beat.Objective = FString(TEXT("Timeline Sight: Gutenberg, setting movable type."));
			Beat.Trigger = FName(TEXT("TRG_H11_Press"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A printer, setting small metal letters into a frame \u2014 a book, made by machine."));
			Beat.OnDone = FString(TEXT("The press is the reason the Squad is here. An idea, printed, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.3"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the press room, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H11_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the press room. A type case, a bottle of ink, a half-printed sheet."));
			Beat.OnDone = FString(TEXT("Three pieces. The type, the ink, the sheet \u2014 the Squad wants the type."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.4"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("The Order of Printing"));
			Beat.Objective = FString(TEXT("Work out the order of printing. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H11_Print"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 printing steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("Set, ink, press. That is how a book is made by machine \u2014 and what they came to stop."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.5"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward the type case. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H11_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the type. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Gutenberg is alive, type in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.6"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H11_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the workshop \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the street, empty-handed. The workshop keeps its type."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.7"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("Hold the Sheet"));
			Beat.Objective = FString(TEXT("Hold the first printed sheet up as the ink dries. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H11_Sheet"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the first printed sheet, in the light, while the ink dries."));
			Beat.OnDone = FString(TEXT("The sheet holds. A Bible, printed by machine \u2014 the first of thousands."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H11B.8"));
			Beat.ChapterId = FName(TEXT("H11"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Gutenberg lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H11_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A Gutenberg page is in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H12"));
		Chapter.QuestId = FName(TEXT("Q_HIST_ROME"));
		Chapter.Figure = FString(TEXT("Galileo Galilei"));
		Chapter.Year = FString(TEXT("1633"));
		Chapter.Place = FString(TEXT("Rome"));
		Chapter.Threat = FString(TEXT("the trial \u2014 the Squad wants him dead before the trial ends, so the Dialogue is never read again"));
		Chapter.Map = FName(TEXT("L_Historic_Rome1633"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.1"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("Arrival, Rome 1633"));
			Beat.Objective = FString(TEXT("1633. Rome. Walk to the court."));
			Beat.Trigger = FName(TEXT("TRG_H12_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Rome, 1633. A court, an old man, and a book about the Earth moving."));
			Beat.OnDone = FString(TEXT("The court is ahead. Galileo is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.2"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("The Court"));
			Beat.Objective = FString(TEXT("Timeline Sight: Galileo, answering questions about the Earth moving."));
			Beat.Trigger = FName(TEXT("TRG_H12_Court"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An old man, answering questions \u2014 and a stranger in the corridor, waiting."));
			Beat.OnDone = FString(TEXT("The trial is the reason the Squad is here. A book, read, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.3"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the court, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H12_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the court. A telescope, a page of the Dialogue, a letter from a friend."));
			Beat.OnDone = FString(TEXT("Three pieces. The telescope, the page, the letter \u2014 the Squad wants the page."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.4"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("What He Saw"));
			Beat.Objective = FString(TEXT("Work out what each observation proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H12_Observations"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each observation to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("The Moon's mountains, Venus' phases, the Sun's spots \u2014 the heavens change, and the Earth moves."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.5"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Galileo. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H12_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the old man's shoulder. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Galileo is alive, the Dialogue in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.6"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H12_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the corridor \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the stairs, empty-handed. The court keeps its prisoner \u2014 alive."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.7"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("Hold the Book"));
			Beat.Objective = FString(TEXT("Hold the Dialogue up as he signs the last page. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H12_Book"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the Dialogue, in the light, while he signs the last page."));
			Beat.OnDone = FString(TEXT("The book holds. The Earth moves, whether they say so or not."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H12B.8"));
			Beat.ChapterId = FName(TEXT("H12"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Galileo lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H12_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Galileo's Dialogue is in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H13"));
		Chapter.QuestId = FName(TEXT("Q_HIST_SCUTARI"));
		Chapter.Figure = FString(TEXT("Florence Nightingale"));
		Chapter.Year = FString(TEXT("1854"));
		Chapter.Place = FString(TEXT("Scutari"));
		Chapter.Threat = FString(TEXT("the ward \u2014 the Squad wants the lamp put out, and the counting stopped"));
		Chapter.Map = FName(TEXT("L_Historic_Scutari1854"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.1"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("Arrival, Scutari 1854"));
			Beat.Objective = FString(TEXT("1854. Scutari. Walk to the ward."));
			Beat.Trigger = FName(TEXT("TRG_H13_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Scutari, 1854. A ward, a lamp, and a woman counting the dead honestly."));
			Beat.OnDone = FString(TEXT("The ward is ahead. Florence is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.2"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("The Ward"));
			Beat.Objective = FString(TEXT("Timeline Sight: Florence Nightingale, the Lady with the Lamp, walking the ward."));
			Beat.Trigger = FName(TEXT("TRG_H13_Ward"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman with a lamp, checking bed after bed \u2014 and a stranger in the yard, waiting."));
			Beat.OnDone = FString(TEXT("The lamp is the reason the Squad is here. A light, kept burning, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.3"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the ward, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H13_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the ward. A lamp, burning low; a chart, of the dead; a bandage, clean."));
			Beat.OnDone = FString(TEXT("Three pieces. The lamp, the chart, the bandage \u2014 the Squad wants the lamp."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.4"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("The Diagram"));
			Beat.Objective = FString(TEXT("Work out which diagram the Squad wants to destroy. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H13_Diagram"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right diagram (D.pick)."));
			Beat.OnDone = FString(TEXT("The rose. Deaths by cause, drawn in colour \u2014 the counting that changed how wars are run."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.5"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Florence. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H13_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on her lamp. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Florence is alive, lamp in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.6"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H13_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the yard \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The ward keeps its lamp."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.7"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("Hold the Lamp"));
			Beat.Objective = FString(TEXT("Hold the lamp up in the dark while she checks the last bed. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H13_Lamp"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the lamp, in the dark, while she checks the last bed."));
			Beat.OnDone = FString(TEXT("The lamp holds. She walks the ward, and the ward is counted."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H13B.8"));
			Beat.ChapterId = FName(TEXT("H13"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Florence lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H13_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Nightingale's rose diagram is in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H14"));
		Chapter.QuestId = FName(TEXT("Q_HIST_MONTGOMERY"));
		Chapter.Figure = FString(TEXT("Rosa Parks"));
		Chapter.Year = FString(TEXT("1955"));
		Chapter.Place = FString(TEXT("Montgomery"));
		Chapter.Threat = FString(TEXT("the seat \u2014 the Squad wants her harmed on the bus, before December 1. Her refusal is hers"));
		Chapter.Map = FName(TEXT("L_Historic_Montgomery1955"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.1"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("Arrival, Montgomery 1955"));
			Beat.Objective = FString(TEXT("1955. Montgomery. Walk to the bus."));
			Beat.Trigger = FName(TEXT("TRG_H14_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Montgomery, 1955. A bus, a seat by the window, and a woman on her way home from work."));
			Beat.OnDone = FString(TEXT("The bus is ahead. Rosa is on it \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.2"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("The Bus"));
			Beat.Objective = FString(TEXT("Timeline Sight: Rosa Parks, on the bus home from work, in her seat."));
			Beat.Trigger = FName(TEXT("TRG_H14_Bus"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, tired from work, in her seat \u2014 and a stranger, who is not here to ride."));
			Beat.OnDone = FString(TEXT("She is tired, and she is staying put. The Squad's man is on the bus too \u2014 and he is not here to ride."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.3"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the bus, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H14_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the bus. A seat, by the window; a shopping bag, from the store; a transfer, punched."));
			Beat.OnDone = FString(TEXT("Three pieces. The seat, the bag, the transfer \u2014 the Squad wants the seat empty."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.4"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("What Comes Next"));
			Beat.Objective = FString(TEXT("Work out what each part of December 1 leads to. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H14_Roles"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each part to what it leads to (D.link)."));
			Beat.OnDone = FString(TEXT("The refusal, the boycott, the court \u2014 one seat, and everything that followed it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.5"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Rosa. Stop him \u2014 directly, or by distraction. Her refusal is hers."));
			Beat.Trigger = FName(TEXT("TRG_H14_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is reaching for her. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Rosa stays in her seat \u2014 her choice, her seat \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.6"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H14_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the street \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the depot, empty-handed. The bus keeps its passenger."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.7"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("Hold the Seat"));
			Beat.Objective = FString(TEXT("Stand by the seat while the bus waits. Do not move."));
			Beat.Trigger = FName(TEXT("TRG_H14_Seat"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the bus, at the stop, while she stays seated."));
			Beat.OnDone = FString(TEXT("The bus waits. She stays seated. That is the whole of it \u2014 and it changes everything."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H14B.8"));
			Beat.ChapterId = FName(TEXT("H14"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Rosa lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H14_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A bus seat, roped off, is in the Lakemont museum."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H15"));
		Chapter.QuestId = FName(TEXT("Q_HIST_LANGLEY"));
		Chapter.Figure = FString(TEXT("Katherine Johnson"));
		Chapter.Year = FString(TEXT("1962"));
		Chapter.Place = FString(TEXT("Langley"));
		Chapter.Threat = FString(TEXT("the numbers \u2014 the Squad wants the trajectory figures destroyed before Friendship 7 flies"));
		Chapter.Map = FName(TEXT("L_Historic_Langley1962"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.1"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("Arrival, Langley 1962"));
			Beat.Objective = FString(TEXT("1962. Langley. Walk to the office."));
			Beat.Trigger = FName(TEXT("TRG_H15_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Langley, 1962. An office, a slide rule, and numbers for a flight around the Earth."));
			Beat.OnDone = FString(TEXT("The office is ahead. Katherine is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.2"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("The Office"));
			Beat.Objective = FString(TEXT("Timeline Sight: Katherine Johnson, checking the numbers for a flight around the Earth."));
			Beat.Trigger = FName(TEXT("TRG_H15_Office"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, checking a trajectory by hand \u2014 and a stranger in the corridor, waiting."));
			Beat.OnDone = FString(TEXT("The numbers are the reason the Squad is here. A figure, checked by hand, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.3"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the office, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H15_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the office. A slide rule, worn smooth; a trajectory, in pencil; a coffee pot, cold."));
			Beat.OnDone = FString(TEXT("Three pieces. The slide rule, the trajectory, the coffee \u2014 the Squad wants the trajectory."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.4"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("The Trajectory"));
			Beat.Objective = FString(TEXT("Work out the order of the flight numbers. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H15_Trajectory"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 trajectory steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("Compute, verify, go. The machine agrees with her hand \u2014 and a man flies on it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.5"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Katherine. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H15_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on her figures. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Katherine is alive, figures in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.6"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H15_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the corridor \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the hangar, empty-handed. The office keeps its numbers."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.7"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("Hold the Numbers"));
			Beat.Objective = FString(TEXT("Hold the trajectory sheet up while she checks the last figure. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H15_Numbers"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the trajectory sheet, in the light, while she checks the last figure."));
			Beat.OnDone = FString(TEXT("The numbers hold. Checked by hand, flown by Glenn \u2014 around the Earth, and back."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H15B.8"));
			Beat.ChapterId = FName(TEXT("H15"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Katherine lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H15_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Katherine Johnson's trajectory sheet is in the Lakemont library."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H16"));
		Chapter.QuestId = FName(TEXT("Q_HIST_PRAGUE"));
		Chapter.Figure = FString(TEXT("Johannes Kepler"));
		Chapter.Year = FString(TEXT("1609"));
		Chapter.Place = FString(TEXT("Prague"));
		Chapter.Threat = FString(TEXT("the laws \u2014 the Squad wants the Astronomia Nova manuscript destroyed before it is printed"));
		Chapter.Map = FName(TEXT("L_Historic_Prague1609"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.1"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("Arrival, Prague 1609"));
			Beat.Objective = FString(TEXT("1609. Prague. Walk to the study."));
			Beat.Trigger = FName(TEXT("TRG_H16_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Prague, 1609. A study, a table of Mars, and a book about the heavens moving."));
			Beat.OnDone = FString(TEXT("The study is ahead. Kepler is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.2"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("The Study"));
			Beat.Objective = FString(TEXT("Timeline Sight: Johannes Kepler, working out the orbit of Mars."));
			Beat.Trigger = FName(TEXT("TRG_H16_Study"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A man, bent over a table of Mars \u2014 and a stranger in the courtyard, waiting."));
			Beat.OnDone = FString(TEXT("The laws are the reason the Squad is here. A book, printed, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.3"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H16_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the study. A table of Mars, a quill, an ellipse drawn in chalk."));
			Beat.OnDone = FString(TEXT("Three pieces. The table, the quill, the ellipse \u2014 the Squad wants the table."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.4"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("What Mars Proves"));
			Beat.Objective = FString(TEXT("Work out what each observation of Mars proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H16_Laws"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each observation to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("Mars moves in an ellipse, not a circle \u2014 and the heavens are not perfect, and never were."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.5"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Kepler. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H16_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the Mars table. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Kepler is alive, tables in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.6"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H16_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the courtyard \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The study keeps its tables."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.7"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("Hold the Ellipse"));
			Beat.Objective = FString(TEXT("Hold the chalk ellipse up while he finishes the last figure. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H16_Ellipse"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the ellipse, in the light, while he finishes the last figure."));
			Beat.OnDone = FString(TEXT("The ellipse holds. Mars moves in an ellipse, and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H16B.8"));
			Beat.ChapterId = FName(TEXT("H16"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Kepler lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H16_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Astronomia Nova is in the Lakemont library \u2014 Mars moves in an ellipse, and the book says so."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H17"));
		Chapter.QuestId = FName(TEXT("Q_HIST_LYME"));
		Chapter.Figure = FString(TEXT("Mary Anning"));
		Chapter.Year = FString(TEXT("1823"));
		Chapter.Place = FString(TEXT("Lyme Regis"));
		Chapter.Threat = FString(TEXT("the fossil \u2014 the Squad wants the first complete plesiosaur smashed before it is dug out"));
		Chapter.Map = FName(TEXT("L_Historic_Lyme1823"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.1"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("Arrival, Lyme Regis 1823"));
			Beat.Objective = FString(TEXT("1823. Lyme Regis. Walk to the shore."));
			Beat.Trigger = FName(TEXT("TRG_H17_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Lyme Regis, 1823. A shore, a cliff, and a woman of twenty-four who reads stone like a book."));
			Beat.OnDone = FString(TEXT("The shore is ahead. Mary is there \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.2"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("The Shore"));
			Beat.Objective = FString(TEXT("Timeline Sight: Mary Anning, digging a sea dragon out of the cliff."));
			Beat.Trigger = FName(TEXT("TRG_H17_Shore"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, chipping at the cliff \u2014 and a stranger on the beach, waiting."));
			Beat.OnDone = FString(TEXT("The fossil is the reason the Squad is here. A bone, dug out, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.3"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the shore, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H17_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the shore. A hammer, a long neck in the rock, a basket of ammonites."));
			Beat.OnDone = FString(TEXT("Three pieces. The hammer, the neck, the basket \u2014 the Squad wants the neck."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.4"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("Which Fossil"));
			Beat.Objective = FString(TEXT("Work out which fossil the Squad wants to smash. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H17_Fossil"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right fossil (D.pick)."));
			Beat.OnDone = FString(TEXT("The plesiosaur. A long neck, four flippers \u2014 the first complete one ever found."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.5"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Mary. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H17_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on her hammer. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Mary is alive, hammer in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.6"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H17_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the cliff \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the street, empty-handed. The shore keeps its fossil."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.7"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("Hold the Fossil"));
			Beat.Objective = FString(TEXT("Hold the plesiosaur's neck steady while she frees the last bone. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H17_FossilHold"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the fossil, in the light, while she frees the last bone."));
			Beat.OnDone = FString(TEXT("The fossil holds. A sea dragon, out of the cliff \u2014 the first complete one."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H17B.8"));
			Beat.ChapterId = FName(TEXT("H17"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Mary lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H17_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A plesiosaur skeleton is in the Lakemont museum \u2014 long neck, four flippers, dug out of a cliff."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H18"));
		Chapter.QuestId = FName(TEXT("Q_HIST_DOWNE"));
		Chapter.Figure = FString(TEXT("Charles Darwin"));
		Chapter.Year = FString(TEXT("1859"));
		Chapter.Place = FString(TEXT("Down House, Kent"));
		Chapter.Threat = FString(TEXT("the book \u2014 the Squad wants the Origin manuscript destroyed before it is published"));
		Chapter.Map = FName(TEXT("L_Historic_Downe1859"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.1"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("Arrival, Down House 1859"));
			Beat.Objective = FString(TEXT("1859. Down House, Kent. Walk to the study."));
			Beat.Trigger = FName(TEXT("TRG_H18_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Down House, 1859. A study, a garden, and a book about how living things change."));
			Beat.OnDone = FString(TEXT("The study is ahead. Darwin is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.2"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("The Study"));
			Beat.Objective = FString(TEXT("Timeline Sight: Charles Darwin, finishing the book he waited twenty years to write."));
			Beat.Trigger = FName(TEXT("TRG_H18_Study"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A man, at his desk, with a manuscript \u2014 and a stranger in the garden, waiting."));
			Beat.OnDone = FString(TEXT("The book is the reason the Squad is here. An idea, printed, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.3"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H18_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the study. A finch, stuffed; a pigeon, cooing; a manuscript, in piles."));
			Beat.OnDone = FString(TEXT("Three pieces. The finch, the pigeon, the manuscript \u2014 the Squad wants the manuscript."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.4"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("The Theory"));
			Beat.Objective = FString(TEXT("Work out the order of the theory. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H18_Theory"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 steps of the theory in order (D.place)."));
			Beat.OnDone = FString(TEXT("Observe, select, publish. That is how a theory is made \u2014 and what they came to stop."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.5"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Darwin. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H18_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the manuscript. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Darwin is alive, manuscript in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.6"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H18_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the garden \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The study keeps its manuscript."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.7"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("Hold the Manuscript"));
			Beat.Objective = FString(TEXT("Hold the manuscript up while he checks the last page. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H18_Manuscript"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the manuscript, in the light, while he checks the last page."));
			Beat.OnDone = FString(TEXT("The manuscript holds. The Origin, printed \u2014 a thousand copies, gone in a day."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H18B.8"));
			Beat.ChapterId = FName(TEXT("H18"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Darwin lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H18_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Origin is in the Lakemont library \u2014 first printing, 1,250 copies, sold out on the day."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H19"));
		Chapter.QuestId = FName(TEXT("Q_HIST_CAMBRIDGE1687"));
		Chapter.Figure = FString(TEXT("Isaac Newton"));
		Chapter.Year = FString(TEXT("1687"));
		Chapter.Place = FString(TEXT("Cambridge"));
		Chapter.Threat = FString(TEXT("the proof \u2014 the Squad wants the Principia manuscript destroyed before Halley can print it"));
		Chapter.Map = FName(TEXT("L_Historic_Cambridge1687"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.1"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("Arrival, Cambridge 1687"));
			Beat.Objective = FString(TEXT("1687. Cambridge. Walk to the college."));
			Beat.Trigger = FName(TEXT("TRG_H19_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Cambridge, 1687. A college, a desk, and a book that ties the heavens to the Earth."));
			Beat.OnDone = FString(TEXT("The college is ahead. Newton is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.2"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("The College"));
			Beat.Objective = FString(TEXT("Timeline Sight: Isaac Newton, proving that the heavens and the Earth obey one law."));
			Beat.Trigger = FName(TEXT("TRG_H19_College"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A man, at his desk, with a proof \u2014 and a stranger in the court, waiting."));
			Beat.OnDone = FString(TEXT("The proof is the reason the Squad is here. A law, printed, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.3"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the college, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H19_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the college. An apple, on the desk; a prism, on the sill; a letter, from Halley."));
			Beat.OnDone = FString(TEXT("Three pieces. The apple, the prism, the letter \u2014 the Squad wants the letter."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.4"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("One Law"));
			Beat.Objective = FString(TEXT("Work out what each thing Newton watched proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H19_Laws"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each observation to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("The apple falls, the Moon stays, the comet returns \u2014 one law, for all three."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.5"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Newton. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H19_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the manuscript. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Newton is alive, proof in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.6"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H19_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the court \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the river, empty-handed. The college keeps its proof."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.7"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("Hold the Proof"));
			Beat.Objective = FString(TEXT("Hold the Principia page up while he checks the last figure. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H19_Proof"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the page, in the light, while he checks the last figure."));
			Beat.OnDone = FString(TEXT("The proof holds. One law, for the apple and the Moon alike."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H19B.8"));
			Beat.ChapterId = FName(TEXT("H19"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Newton lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H19_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Principia is in the Lakemont library \u2014 the laws, and the proof that the heavens and the Earth obey the same one."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H20"));
		Chapter.QuestId = FName(TEXT("Q_HIST_COMBAHEE"));
		Chapter.Figure = FString(TEXT("Harriet Tubman"));
		Chapter.Year = FString(TEXT("1863"));
		Chapter.Place = FString(TEXT("Combahee River, South Carolina"));
		Chapter.Threat = FString(TEXT("the raid \u2014 the Squad wants the landing betrayed and the guide killed before the boats move"));
		Chapter.Map = FName(TEXT("L_Historic_Combahee1863"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.1"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("Arrival, Combahee River 1863"));
			Beat.Objective = FString(TEXT("1863. Combahee River, South Carolina. Walk to the river."));
			Beat.Trigger = FName(TEXT("TRG_H20_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Combahee River, 1863. A river, a landing, and a guide who knows every bend of it."));
			Beat.OnDone = FString(TEXT("The river is ahead. Harriet is there \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.2"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("The River"));
			Beat.Objective = FString(TEXT("Timeline Sight: Harriet Tubman, scouting the landing for the boats."));
			Beat.Trigger = FName(TEXT("TRG_H20_River"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, reading the river \u2014 and a stranger in the woods, waiting."));
			Beat.OnDone = FString(TEXT("The raid is the reason the Squad is here. A landing, scouted, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.3"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the river, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H20_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the river. A lantern, shuttered; a tide chart, in pencil; a song, low."));
			Beat.OnDone = FString(TEXT("Three pieces. The lantern, the chart, the song \u2014 the Squad wants the lantern."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.4"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("Which Landing"));
			Beat.Objective = FString(TEXT("Work out which landing the boats can use. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H20_Landing"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right landing (D.pick)."));
			Beat.OnDone = FString(TEXT("The north bend. The river is deep there, and the guns cannot see it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.5"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Harriet. Stop him \u2014 directly, or by distraction. The raid is hers."));
			Beat.Trigger = FName(TEXT("TRG_H20_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the lantern. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Harriet is alive, lantern in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.6"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H20_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the woods \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the dock, empty-handed. The river keeps its guide."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.7"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("Hold the Lantern"));
			Beat.Objective = FString(TEXT("Hold the lantern up while she signals the boats. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H20_Lantern"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the lantern, in the dark, while she signals the boats."));
			Beat.OnDone = FString(TEXT("The lantern holds. The boats come in, and the river carries them out."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H20B.8"));
			Beat.ChapterId = FName(TEXT("H20"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Harriet lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H20_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. A lantern from the Combahee is in the Lakemont museum \u2014 the night the river carried more than seven hundred people to freedom."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H21"));
		Chapter.QuestId = FName(TEXT("Q_HIST_FROMBORK"));
		Chapter.Figure = FString(TEXT("Nicolaus Copernicus"));
		Chapter.Year = FString(TEXT("1543"));
		Chapter.Place = FString(TEXT("Frombork"));
		Chapter.Threat = FString(TEXT("the book \u2014 the Squad wants the De revolutionibus manuscript destroyed before it is printed"));
		Chapter.Map = FName(TEXT("L_Historic_Frombork1543"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.1"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("Arrival, Frombork 1543"));
			Beat.Objective = FString(TEXT("1543. Frombork. Walk to the study."));
			Beat.Trigger = FName(TEXT("TRG_H21_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Frombork, 1543. A tower, a book, and a canon who has moved the Earth."));
			Beat.OnDone = FString(TEXT("The study is ahead. Copernicus is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.2"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("Study"));
			Beat.Objective = FString(TEXT("Timeline Sight: Nicolaus Copernicus, finishing the book that moves the Earth."));
			Beat.Trigger = FName(TEXT("TRG_H21_Study"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A canon, bent over a manuscript \u2014 and a stranger in the courtyard, waiting."));
			Beat.OnDone = FString(TEXT("The book is the reason the Squad is here. A printed book is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.3"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H21_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the study. A manuscript, bound in leather; a brass astrolabe, worn smooth; a diagram, the Sun at the centre."));
			Beat.OnDone = FString(TEXT("Three pieces. The manuscript, the astrolabe, the diagram \u2014 the Squad wants the manuscript."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.4"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("What the Sky Proves"));
			Beat.Objective = FString(TEXT("Work out what each observation of the sky proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H21_Laws"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each observation to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("The Earth moves around the Sun \u2014 and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.5"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Copernicus. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H21_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the manuscript. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Copernicus is alive, manuscript in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.6"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H21_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the cathedral \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The study keeps its manuscript."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.7"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("Hold the Manuscript"));
			Beat.Objective = FString(TEXT("Hold the manuscript up while he finishes the last figure. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H21_Manuscript"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the manuscript, in the light, while he finishes the last figure."));
			Beat.OnDone = FString(TEXT("The manuscript holds. The Earth moves, and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H21B.8"));
			Beat.ChapterId = FName(TEXT("H21"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Copernicus lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H21_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The De revolutionibus is in the Lakemont library \u2014 the Earth moves, and the book says so."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H22"));
		Chapter.QuestId = FName(TEXT("Q_HIST_BRNO"));
		Chapter.Figure = FString(TEXT("Gregor Mendel"));
		Chapter.Year = FString(TEXT("1865"));
		Chapter.Place = FString(TEXT("Brno"));
		Chapter.Threat = FString(TEXT("the ratio \u2014 the Squad wants the pea records burned before he reads them to the Natural History Society"));
		Chapter.Map = FName(TEXT("L_Historic_Brno1865"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.1"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("Arrival, Brno 1865"));
			Beat.Objective = FString(TEXT("1865. Brno. Walk to the garden."));
			Beat.Trigger = FName(TEXT("TRG_H22_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Brno, 1865. A garden, a notebook, and a monk who has counted the world."));
			Beat.OnDone = FString(TEXT("The garden is ahead. Mendel is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.2"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("Garden"));
			Beat.Objective = FString(TEXT("Timeline Sight: Gregor Mendel, counting peas in the monastery garden."));
			Beat.Trigger = FName(TEXT("TRG_H22_Garden"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A monk, bent over a pea bed \u2014 and a stranger at the monastery gate, waiting."));
			Beat.OnDone = FString(TEXT("The ratio is the reason the Squad is here. A notebook, counted by hand, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.3"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the garden, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H22_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the garden. A pea pod, split open; a notebook, full of tallies; a ratio, 3 to 1, in pencil."));
			Beat.OnDone = FString(TEXT("Three pieces. The pod, the notebook, the ratio \u2014 the Squad wants the notebook."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.4"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("The Ratio"));
			Beat.Objective = FString(TEXT("Work out the order of the work \u2014 cross, count, work out the ratio."));
			Beat.Trigger = FName(TEXT("TRG_H22_Ratio"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("Three to one. The hidden trait, counted by hand \u2014 and the paper will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.5"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Mendel. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H22_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the notebook. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Mendel is alive, notebook in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.6"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H22_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the monastery \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The garden keeps its notebook."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.7"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("Hold the Notebook"));
			Beat.Objective = FString(TEXT("Hold the notebook up while he finishes the last tally. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H22_Notebook"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the notebook, in the light, while he finishes the last tally."));
			Beat.OnDone = FString(TEXT("The notebook holds. Three to one, and the paper will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H22B.8"));
			Beat.ChapterId = FName(TEXT("H22"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Mendel lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H22_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Mendel's paper is in the Lakemont library \u2014 three to one, and the hidden trait."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H23"));
		Chapter.QuestId = FName(TEXT("Q_HIST_PARIS1885"));
		Chapter.Figure = FString(TEXT("Louis Pasteur"));
		Chapter.Year = FString(TEXT("1885"));
		Chapter.Place = FString(TEXT("Paris"));
		Chapter.Threat = FString(TEXT("the vaccine \u2014 the Squad wants the rabies vaccine destroyed the night before the first inoculation"));
		Chapter.Map = FName(TEXT("L_Historic_Paris1885"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.1"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("Arrival, Paris 1885"));
			Beat.Objective = FString(TEXT("1885. Paris. Walk to the lab."));
			Beat.Trigger = FName(TEXT("TRG_H23_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Paris, 1885. A laboratory, a vial, and a chemist who has tamed a disease."));
			Beat.OnDone = FString(TEXT("The laboratory is ahead. Pasteur is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.2"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("The Laboratory"));
			Beat.Objective = FString(TEXT("Timeline Sight: Louis Pasteur, holding the vaccine no one has ever tried."));
			Beat.Trigger = FName(TEXT("TRG_H23_Lab"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A chemist, holding a vial \u2014 and a stranger in the courtyard, waiting."));
			Beat.OnDone = FString(TEXT("The vaccine is the reason the Squad is here. A vial, weakened, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.3"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the the laboratory, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H23_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the laboratory. A flask, of weakened rabies; a rabbit, in a cage; a needle, laid out for the morning."));
			Beat.OnDone = FString(TEXT("Three pieces. The flask, the rabbit, the needle \u2014 the Squad wants the flask."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.4"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("Which Vial"));
			Beat.Objective = FString(TEXT("Work out which vial is the vaccine. Pick it."));
			Beat.Trigger = FName(TEXT("TRG_H23_Vial"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the right vial (D.pick)."));
			Beat.OnDone = FString(TEXT("The weakened cord, dried fourteen days. The boy will live \u2014 and millions after him."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.5"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Pasteur. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H23_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the vial. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Pasteur is alive, vial in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.6"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H23_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the courtyard \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The laboratory keeps its vials."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.7"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("Hold the Vial"));
			Beat.Objective = FString(TEXT("Hold the vial up while he labels it for the morning. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H23_Hold"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the vial, in the light, while he labels it for the morning."));
			Beat.OnDone = FString(TEXT("The vial holds. The vaccine is ready, and the morning will come."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H23B.8"));
			Beat.ChapterId = FName(TEXT("H23"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Pasteur lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H23_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Pasteur's vaccine is in the Lakemont clinic \u2014 the boy lived, and millions after him."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H24"));
		Chapter.QuestId = FName(TEXT("Q_HIST_GOMBE"));
		Chapter.Figure = FString(TEXT("Jane Goodall"));
		Chapter.Year = FString(TEXT("1960"));
		Chapter.Place = FString(TEXT("Gombe"));
		Chapter.Threat = FString(TEXT("the tool \u2014 the Squad wants her field notes destroyed before David Greybeard is seen fishing for termites"));
		Chapter.Map = FName(TEXT("L_Historic_Gombe1960"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.1"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("Arrival, Gombe 1960"));
			Beat.Objective = FString(TEXT("1960. Gombe. Walk to the forest."));
			Beat.Trigger = FName(TEXT("TRG_H24_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Gombe, 1960. A forest, a mound, and a woman who watches chimpanzees."));
			Beat.OnDone = FString(TEXT("The clearing is ahead. Jane is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.2"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("The Clearing"));
			Beat.Objective = FString(TEXT("Timeline Sight: Jane Goodall, watching a chimpanzee fish for termites with a blade of grass."));
			Beat.Trigger = FName(TEXT("TRG_H24_Clearing"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, watching a chimpanzee \u2014 and a stranger in the forest, waiting."));
			Beat.OnDone = FString(TEXT("The tool is the reason the Squad is here. A blade of grass, stripped, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.3"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the the clearing, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H24_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the clearing. A blade of grass, stripped; a termite mound, opened; a notebook, of chimpanzee names."));
			Beat.OnDone = FString(TEXT("Three pieces. The grass, the mound, the notebook \u2014 the Squad wants the notebook."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.4"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("What the Chimps Prove"));
			Beat.Objective = FString(TEXT("Work out what each thing the chimps do proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H24_Tools"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each observation to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("The chimps make tools \u2014 and the notes will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.5"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Jane. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H24_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the notebook. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Jane is alive, notebook in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.6"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H24_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the forest \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the camp, empty-handed. The clearing keeps its notes."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.7"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("Hold the Grass Blade"));
			Beat.Objective = FString(TEXT("Hold the grass blade up while David Greybeard fishes for termites. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H24_GrassBlade"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the grass blade, in the light, while David Greybeard fishes for termites."));
			Beat.OnDone = FString(TEXT("The blade holds. The chimpanzee fishes, and the world will have to admit it."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H24B.8"));
			Beat.ChapterId = FName(TEXT("H24"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Jane lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H24_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Goodall's field notes are in the Lakemont library \u2014 the chimps make tools, and the notes say so."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H25"));
		Chapter.QuestId = FName(TEXT("Q_HIST_SILVERSPRING"));
		Chapter.Figure = FString(TEXT("Rachel Carson"));
		Chapter.Year = FString(TEXT("1962"));
		Chapter.Place = FString(TEXT("Silver Spring"));
		Chapter.Threat = FString(TEXT("the silence \u2014 the Squad wants the Silent Spring manuscript destroyed before it is published"));
		Chapter.Map = FName(TEXT("L_Historic_SilverSpring1962"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.1"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("Arrival, Silver Spring 1962"));
			Beat.Objective = FString(TEXT("1962. Silver Spring. Walk to the study."));
			Beat.Trigger = FName(TEXT("TRG_H25_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Silver Spring, 1962. A study, a manuscript, and a woman who has counted the silence."));
			Beat.OnDone = FString(TEXT("The study is ahead. Rachel is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.2"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("The Study"));
			Beat.Objective = FString(TEXT("Timeline Sight: Rachel Carson, writing the book about the silence."));
			Beat.Trigger = FName(TEXT("TRG_H25_Study"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A woman, writing at a desk \u2014 and a stranger in the garden, waiting."));
			Beat.OnDone = FString(TEXT("The book is the reason the Squad is here. A manuscript, about the silence, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.3"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the the study, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H25_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the study. A dead robin, on the lawn; a sprayer, of DDT; a manuscript, of Silent Spring."));
			Beat.OnDone = FString(TEXT("Three pieces. The robin, the sprayer, the manuscript \u2014 the Squad wants the manuscript."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.4"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("The Silence"));
			Beat.Objective = FString(TEXT("Work out the order of the work \u2014 count, trace, write."));
			Beat.Trigger = FName(TEXT("TRG_H25_Silence"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("The birds came back. The book will say why they left."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.5"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Rachel. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H25_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the manuscript. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Rachel is alive, manuscript in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.6"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H25_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the garden \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The study keeps its manuscript."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.7"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("Hold the Manuscript"));
			Beat.Objective = FString(TEXT("Hold the manuscript up while she finishes the last page. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H25_Manuscript"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the manuscript, in the light, while she finishes the last page."));
			Beat.OnDone = FString(TEXT("The manuscript holds. The silence is written down, and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H25B.8"));
			Beat.ChapterId = FName(TEXT("H25"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Rachel lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H25_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Silent Spring is in the Lakemont library \u2014 the birds came back, and the book says so."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H26"));
		Chapter.QuestId = FName(TEXT("Q_HIST_ALEXANDRIA300"));
		Chapter.Figure = FString(TEXT("Euclid"));
		Chapter.Year = FString(TEXT("c. 300 BCE"));
		Chapter.Place = FString(TEXT("Alexandria"));
		Chapter.Threat = FString(TEXT("the book \u2014 the Squad wants the Elements scroll destroyed before it is copied"));
		Chapter.Map = FName(TEXT("L_Historic_Alexandria300"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.1"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("Arrival, Alexandria c. 300 BCE"));
			Beat.Objective = FString(TEXT("c. 300 BCE. Alexandria. Walk to the library."));
			Beat.Trigger = FName(TEXT("TRG_H26_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Alexandria, c. 300 BCE. A library, a scroll, and a scholar who has proved the world."));
			Beat.OnDone = FString(TEXT("The library is ahead. Euclid is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.2"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("Library"));
			Beat.Objective = FString(TEXT("Timeline Sight: Euclid, writing the book that proves the world."));
			Beat.Trigger = FName(TEXT("TRG_H26_Library"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A scholar, bent over a scroll \u2014 and a stranger in the library, waiting."));
			Beat.OnDone = FString(TEXT("The Elements is the reason the Squad is here. A scroll, proved by hand, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.3"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the library, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H26_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the library. A straightedge, of bronze; a compass, of bronze; a scroll, of the Elements."));
			Beat.OnDone = FString(TEXT("Three pieces. The straightedge, the compass, the scroll \u2014 the Squad wants the scroll."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.4"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("What the Axioms Prove"));
			Beat.Objective = FString(TEXT("Work out what each axiom proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H26_Axioms"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each axiom to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("Five postulates, and the whole world follows \u2014 and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.5"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Euclid. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H26_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the scroll. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Euclid is alive, scroll in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.6"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H26_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the library \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The library keeps its scroll."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.7"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("Hold the Scroll"));
			Beat.Objective = FString(TEXT("Hold the scroll up while he finishes the last proposition. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H26_Scroll"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the scroll, in the light, while he finishes the last proposition."));
			Beat.OnDone = FString(TEXT("The scroll holds. The Elements is proved, and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H26B.8"));
			Beat.ChapterId = FName(TEXT("H26"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Euclid lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H26_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Elements is in the Lakemont library \u2014 thirteen books, and the world proved by hand."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H27"));
		Chapter.QuestId = FName(TEXT("Q_HIST_CROTON"));
		Chapter.Figure = FString(TEXT("Pythagoras"));
		Chapter.Year = FString(TEXT("c. 530 BCE"));
		Chapter.Place = FString(TEXT("Croton"));
		Chapter.Threat = FString(TEXT("the theorem \u2014 the Squad wants his tablet destroyed before it is copied"));
		Chapter.Map = FName(TEXT("L_Historic_Croton530"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.1"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("Arrival, Croton c. 530 BCE"));
			Beat.Objective = FString(TEXT("c. 530 BCE. Croton. Walk to the school."));
			Beat.Trigger = FName(TEXT("TRG_H27_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Croton, c. 530 BCE. A school, a tablet, and a teacher who has counted the world."));
			Beat.OnDone = FString(TEXT("The school is ahead. Pythagoras is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.2"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("School"));
			Beat.Objective = FString(TEXT("Timeline Sight: Pythagoras, drawing triangles in the sand."));
			Beat.Trigger = FName(TEXT("TRG_H27_School"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A teacher, bent over a triangle in the sand \u2014 and a stranger in the courtyard, waiting."));
			Beat.OnDone = FString(TEXT("The theorem is the reason the Squad is here. A tablet, drawn in sand, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.3"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the school, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H27_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the school. A right triangle, in the sand; a lyre string, tuned; ten dots, the tetractys."));
			Beat.OnDone = FString(TEXT("Three pieces. The triangle, the string, the dots \u2014 the Squad wants the tablet."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.4"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("What the Numbers Prove"));
			Beat.Objective = FString(TEXT("Work out what each number proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H27_Numbers"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each number to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("Three, four, five \u2014 and the square of the longest side is the sum of the other two."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.5"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Pythagoras. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H27_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the tablet. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Pythagoras is alive, tablet in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.6"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H27_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the school \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The school keeps its tablet."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.7"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("Hold the Tablet"));
			Beat.Objective = FString(TEXT("Hold the tablet up while he finishes the last figure. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H27_Tablet"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the tablet, in the light, while he finishes the last figure."));
			Beat.OnDone = FString(TEXT("The tablet holds. Three, four, five \u2014 and the theorem will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H27B.8"));
			Beat.ChapterId = FName(TEXT("H27"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Pythagoras lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H27_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The theorem is in the Lakemont library \u2014 three, four, five, and the squares add up."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H28"));
		Chapter.QuestId = FName(TEXT("Q_HIST_LONDON1928"));
		Chapter.Figure = FString(TEXT("Alexander Fleming"));
		Chapter.Year = FString(TEXT("1928"));
		Chapter.Place = FString(TEXT("London"));
		Chapter.Threat = FString(TEXT("the plate \u2014 the Squad wants the penicillin plate destroyed before it is photographed"));
		Chapter.Map = FName(TEXT("L_Historic_London1928"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.1"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Arrival, London 1928"));
			Beat.Objective = FString(TEXT("1928. London. Walk to the lab."));
			Beat.Trigger = FName(TEXT("TRG_H28_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("London, 1928. A laboratory, a plate, and a bacteriologist who has found a mould."));
			Beat.OnDone = FString(TEXT("The laboratory is ahead. Fleming is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.2"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Laboratory"));
			Beat.Objective = FString(TEXT("Timeline Sight: Alexander Fleming, staring at a mouldy plate."));
			Beat.Trigger = FName(TEXT("TRG_H28_Lab"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A bacteriologist, bent over a petri dish \u2014 and a stranger in the laboratory, waiting."));
			Beat.OnDone = FString(TEXT("The mould is the reason the Squad is here. A plate, gone green, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.3"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the laboratory, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H28_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the laboratory. A petri dish, of staphylococcus; a blue-green mould, on the plate; a clear ring, where nothing grows."));
			Beat.OnDone = FString(TEXT("Three pieces. The dish, the mould, the ring \u2014 the Squad wants the plate."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.4"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Which Plate"));
			Beat.Objective = FString(TEXT("Pick the plate that is the discovery. One plate is the right one."));
			Beat.Trigger = FName(TEXT("TRG_H28_Plate"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the plate (D.pick)."));
			Beat.OnDone = FString(TEXT("The mould kills the bacteria, and the ring is clear \u2014 the plate will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.5"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Fleming. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H28_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the plate. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Fleming is alive, plate in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.6"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H28_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the laboratory \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The laboratory keeps its plate."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.7"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Hold the Plate"));
			Beat.Objective = FString(TEXT("Hold the plate up while he photographs the clear ring. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H28_PlateHold"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the plate, in the light, while he photographs the clear ring."));
			Beat.OnDone = FString(TEXT("The plate holds. The mould kills the bacteria, and the photograph will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H28B.8"));
			Beat.ChapterId = FName(TEXT("H28"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Fleming lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H28_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The penicillin plate is in the Lakemont museum \u2014 the mould, and the ring where nothing grows."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H29"));
		Chapter.QuestId = FName(TEXT("Q_HIST_PITTSBURGH"));
		Chapter.Figure = FString(TEXT("Jonas Salk"));
		Chapter.Year = FString(TEXT("1955"));
		Chapter.Place = FString(TEXT("Pittsburgh"));
		Chapter.Threat = FString(TEXT("the vaccine \u2014 the Squad wants his polio vaccine vials destroyed before the trial results are announced"));
		Chapter.Map = FName(TEXT("L_Historic_Pittsburgh1955"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.1"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("Arrival, Pittsburgh 1955"));
			Beat.Objective = FString(TEXT("1955. Pittsburgh. Walk to the lab."));
			Beat.Trigger = FName(TEXT("TRG_H29_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Pittsburgh, 1955. A laboratory, three vials, and a doctor who has killed a virus."));
			Beat.OnDone = FString(TEXT("The trial is ahead. Salk is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.2"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("Trial"));
			Beat.Objective = FString(TEXT("Timeline Sight: Jonas Salk, counting the vials that could end polio."));
			Beat.Trigger = FName(TEXT("TRG_H29_Trial"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A doctor, bent over three vials \u2014 and a stranger in the laboratory, waiting."));
			Beat.OnDone = FString(TEXT("The vaccine is the reason the Squad is here. Three vials, killed and tested, are a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.3"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the trial, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H29_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the laboratory. Three vials, of the three types; a field-trial ledger, of 1.8 million children; a needle, and a consent form."));
			Beat.OnDone = FString(TEXT("Three pieces. The vials, the ledger, the needle \u2014 the Squad wants the vials."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.4"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("The Vaccine"));
			Beat.Objective = FString(TEXT("Work out the order of the work \u2014 grow, kill, test."));
			Beat.Trigger = FName(TEXT("TRG_H29_Vaccine"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the steps in order (D.place)."));
			Beat.OnDone = FString(TEXT("Grown, killed, tested \u2014 and the trial will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.5"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Salk. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H29_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the vials. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Salk is alive, vials in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.6"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H29_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the laboratory \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The laboratory keeps its vials."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.7"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("Hold the Vials"));
			Beat.Objective = FString(TEXT("Hold the vials up while he finishes the last label. Do not drop them."));
			Beat.Trigger = FName(TEXT("TRG_H29_Vials"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the vials, in the light, while he finishes the last label."));
			Beat.OnDone = FString(TEXT("The vials hold. Grown, killed, tested \u2014 and the trial will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H29B.8"));
			Beat.ChapterId = FName(TEXT("H29"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Salk lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H29_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The polio vaccine is in the Lakemont library \u2014 grown, killed, tested, and the trial said so."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H30"));
		Chapter.QuestId = FName(TEXT("Q_HIST_LONDON1953"));
		Chapter.Figure = FString(TEXT("Rosalind Franklin"));
		Chapter.Year = FString(TEXT("1953"));
		Chapter.Place = FString(TEXT("London"));
		Chapter.Threat = FString(TEXT("the photograph \u2014 the Squad wants Photo 51 destroyed before it is read"));
		Chapter.Map = FName(TEXT("L_Historic_London1953"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.1"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Arrival, London 1953"));
			Beat.Objective = FString(TEXT("1953. London. Walk to the darkroom."));
			Beat.Trigger = FName(TEXT("TRG_H30_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("London, 1953. A darkroom, a photograph, and a crystallographer who has seen the helix."));
			Beat.OnDone = FString(TEXT("The darkroom is ahead. Franklin is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.2"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Darkroom"));
			Beat.Objective = FString(TEXT("Timeline Sight: Rosalind Franklin, reading the photograph that shows the helix."));
			Beat.Trigger = FName(TEXT("TRG_H30_Darkroom"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A crystallographer, bent over an X-ray film \u2014 and a stranger in the darkroom, waiting."));
			Beat.OnDone = FString(TEXT("The photograph is the reason the Squad is here. A film, with an X on it, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.3"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the darkroom, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H30_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the darkroom. An X-ray film, with an X; a camera, and a fibre of DNA; a notebook, of measurements."));
			Beat.OnDone = FString(TEXT("Three pieces. The film, the camera, the notebook \u2014 the Squad wants the film."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.4"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Which Photograph"));
			Beat.Objective = FString(TEXT("Pick the photograph that is the discovery. One photograph is the right one."));
			Beat.Trigger = FName(TEXT("TRG_H30_Photo"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the photograph (D.pick)."));
			Beat.OnDone = FString(TEXT("The X is the helix \u2014 the photograph will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.5"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Franklin. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H30_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the photograph. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Franklin is alive, photograph in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.6"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H30_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the darkroom \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The darkroom keeps its film."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.7"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Hold the Photograph"));
			Beat.Objective = FString(TEXT("Hold the photograph up while she finishes the last measurement. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H30_PhotoHold"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the photograph, in the light, while she finishes the last measurement."));
			Beat.OnDone = FString(TEXT("The photograph holds. The X is the helix, and the paper will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H30B.8"));
			Beat.ChapterId = FName(TEXT("H30"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Franklin lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H30_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Photo 51 is in the Lakemont library \u2014 the X, and the helix it proves."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H31"));
		Chapter.QuestId = FName(TEXT("Q_HIST_BOSTON1876"));
		Chapter.Figure = FString(TEXT("Alexander Graham Bell"));
		Chapter.Year = FString(TEXT("1876"));
		Chapter.Place = FString(TEXT("Boston"));
		Chapter.Threat = FString(TEXT("the telephone \u2014 the Squad wants the first call to never happen"));
		Chapter.Map = FName(TEXT("L_Historic_Boston1876"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.1"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("Arrival, Boston 1876"));
			Beat.Objective = FString(TEXT("1876. Boston. Walk to the workshop."));
			Beat.Trigger = FName(TEXT("TRG_H31_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Boston, 1876. A workshop, a receiver, and an inventor who has taught a wire to talk."));
			Beat.OnDone = FString(TEXT("The workshop is ahead. Bell is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.2"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("Workshop"));
			Beat.Objective = FString(TEXT("Timeline Sight: Bell, speaking into a box of wire."));
			Beat.Trigger = FName(TEXT("TRG_H31_Workshop"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An inventor, bent over a box of wire \u2014 and a stranger in the workshop, waiting."));
			Beat.OnDone = FString(TEXT("The telephone is the reason the Squad is here. A receiver, pressed to an ear, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.3"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the workshop, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H31_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the workshop. A liquid transmitter, of acid and wire; a receiver, pressed to an ear; a notebook, open to March 10."));
			Beat.OnDone = FString(TEXT("Three pieces. The transmitter, the receiver, the notebook \u2014 the Squad wants the receiver."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.4"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("What the Telephone Proves"));
			Beat.Objective = FString(TEXT("Work out what each part of the telephone proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H31_Telephone"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each part of the telephone to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("A voice, turned into a current, and back into a voice \u2014 and the notebook will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.5"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Bell. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H31_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the receiver. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Bell is alive, receiver in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.6"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H31_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the workshop \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The workshop keeps its receiver."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.7"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("Hold the Receiver"));
			Beat.Objective = FString(TEXT("Hold the receiver up while he finishes the call. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H31_Receiver"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the receiver, in the light, while he finishes the call."));
			Beat.OnDone = FString(TEXT("The receiver holds. The call goes through, and the notebook will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H31B.8"));
			Beat.ChapterId = FName(TEXT("H31"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Bell lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H31_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Bell's notebook is in the Lakemont library \u2014 'Mr. Watson, come here, I want you' \u2014 the first call, written down."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H32"));
		Chapter.QuestId = FName(TEXT("Q_HIST_MENLOPARK1879"));
		Chapter.Figure = FString(TEXT("Thomas Edison"));
		Chapter.Year = FString(TEXT("1879"));
		Chapter.Place = FString(TEXT("Menlo Park"));
		Chapter.Threat = FString(TEXT("the bulb \u2014 the Squad wants the lamp that burned thirteen and a half hours to never light"));
		Chapter.Map = FName(TEXT("L_Historic_MenloPark1879"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.1"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Arrival, Menlo Park 1879"));
			Beat.Objective = FString(TEXT("1879. Menlo Park. Walk to the laboratory."));
			Beat.Trigger = FName(TEXT("TRG_H32_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Menlo Park, 1879. A laboratory, a bulb, and an inventor who has lit a thread of cotton."));
			Beat.OnDone = FString(TEXT("The laboratory is ahead. Edison is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.2"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Lab"));
			Beat.Objective = FString(TEXT("Timeline Sight: Edison, watching a thread of cotton glow."));
			Beat.Trigger = FName(TEXT("TRG_H32_Lab"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An inventor, watching a bulb \u2014 and a stranger in the laboratory, waiting."));
			Beat.OnDone = FString(TEXT("The bulb is the reason the Squad is here. A thread of cotton, glowing, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.3"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the laboratory, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H32_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the laboratory. A glass bulb, sealed; a spool, of cotton thread; a notebook, of two thousand tries."));
			Beat.OnDone = FString(TEXT("Three pieces. The bulb, the thread, the notebook \u2014 the Squad wants the bulb."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.4"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Pick the Filament"));
			Beat.Objective = FString(TEXT("Pick the filament that lasts. One filament is the right one."));
			Beat.Trigger = FName(TEXT("TRG_H32_Filament"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the filament that lasts (D.pick)."));
			Beat.OnDone = FString(TEXT("Thirteen and a half hours, from a piece of sewing thread \u2014 and the notebook will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.5"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Edison. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H32_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the bulb. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Edison is alive, bulb in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.6"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H32_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the laboratory \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The laboratory keeps its bulb."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.7"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Hold the Bulb"));
			Beat.Objective = FString(TEXT("Hold the bulb up while it burns. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H32_Bulb"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the bulb, in the light, while it burns."));
			Beat.OnDone = FString(TEXT("The bulb holds. Thirteen and a half hours, and the notebook will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H32B.8"));
			Beat.ChapterId = FName(TEXT("H32"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Edison lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H32_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Edison's bulb is in the Lakemont museum \u2014 a cotton thread, carbonized, that burned thirteen and a half hours."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H33"));
		Chapter.QuestId = FName(TEXT("Q_HIST_KITTYHAWK1903"));
		Chapter.Figure = FString(TEXT("Wilbur and Orville Wright"));
		Chapter.Year = FString(TEXT("1903"));
		Chapter.Place = FString(TEXT("Kitty Hawk"));
		Chapter.Threat = FString(TEXT("the flight \u2014 the Squad wants the Flyer grounded before twelve seconds in the air"));
		Chapter.Map = FName(TEXT("L_Historic_KittyHawk1903"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.1"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("Arrival, Kitty Hawk 1903"));
			Beat.Objective = FString(TEXT("1903. Kitty Hawk. Walk to the dunes."));
			Beat.Trigger = FName(TEXT("TRG_H33_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Kitty Hawk, 1903. Dunes, a flying machine, and two brothers who have taught a wing to fly."));
			Beat.OnDone = FString(TEXT("The dunes are ahead. The Wrights are there \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.2"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("Dunes"));
			Beat.Objective = FString(TEXT("Timeline Sight: the Wright brothers, running a flying machine down a rail."));
			Beat.Trigger = FName(TEXT("TRG_H33_Dunes"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. Two brothers, bent over a rail \u2014 and a stranger on the dunes, waiting."));
			Beat.OnDone = FString(TEXT("The flight is the reason the Squad is here. A machine, on a rail, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.3"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the dunes, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H33_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the dunes. A launching rail, of wood; a propeller, carved by hand; a camera, on a tripod."));
			Beat.OnDone = FString(TEXT("Three pieces. The rail, the propeller, the camera \u2014 the Squad wants the Flyer."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.4"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("The Order of the Flight"));
			Beat.Objective = FString(TEXT("Work out the order of the flight. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H33_Flight"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 steps of the flight in order (D.order)."));
			Beat.OnDone = FString(TEXT("Twelve seconds, a hundred and twenty feet \u2014 and the photograph will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.5"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward the Wrights. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H33_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("Their hands are on the Flyer. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. The Wrights are alive, Flyer in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.6"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H33_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the dunes \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the beach, empty-handed. The dunes keep their Flyer."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.7"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("Hold the Propeller"));
			Beat.Objective = FString(TEXT("Hold the propeller up while they bolt it on. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H33_Propeller"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the propeller, in the light, while they bolt it on."));
			Beat.OnDone = FString(TEXT("The propeller holds. The Flyer flies, and the photograph will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H33B.8"));
			Beat.ChapterId = FName(TEXT("H33"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. The Wrights live \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H33_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. The Wrights' photograph is in the Lakemont library \u2014 twelve seconds in the air, and the world after it."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H34"));
		Chapter.QuestId = FName(TEXT("Q_HIST_HARBOURGRACE1932"));
		Chapter.Figure = FString(TEXT("Amelia Earhart"));
		Chapter.Year = FString(TEXT("1932"));
		Chapter.Place = FString(TEXT("Harbour Grace"));
		Chapter.Threat = FString(TEXT("the crossing \u2014 the Squad wants the Vega grounded before the Atlantic is crossed alone"));
		Chapter.Map = FName(TEXT("L_Historic_HarbourGrace1932"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.1"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("Arrival, Harbour Grace 1932"));
			Beat.Objective = FString(TEXT("1932. Harbour Grace. Walk to the field."));
			Beat.Trigger = FName(TEXT("TRG_H34_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Harbour Grace, 1932. A field, a red aeroplane, and a pilot who means to cross an ocean alone."));
			Beat.OnDone = FString(TEXT("The field is ahead. Earhart is there \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.2"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("Field"));
			Beat.Objective = FString(TEXT("Timeline Sight: Earhart, climbing into a red aeroplane."));
			Beat.Trigger = FName(TEXT("TRG_H34_Field"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A pilot, climbing into a red Vega \u2014 and a stranger on the field, waiting."));
			Beat.OnDone = FString(TEXT("The crossing is the reason the Squad is here. An aeroplane, on the grass, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.3"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the field, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H34_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the field. A red Vega, on the grass; a fuel tank, leaking; a flight plan, marked Paris."));
			Beat.OnDone = FString(TEXT("Three pieces. The Vega, the tank, the plan \u2014 the Squad wants the Vega."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.4"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("What the Crossing Proves"));
			Beat.Objective = FString(TEXT("Work out what each part of the crossing proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H34_Crossing"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each part of the crossing to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("Two thousand and twenty-six miles, alone \u2014 and the logbook will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.5"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Earhart. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H34_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the Vega. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Earhart is alive, logbook in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.6"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H34_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the field \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the shore, empty-handed. The field keeps its Vega."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.7"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("Hold the Logbook"));
			Beat.Objective = FString(TEXT("Hold the logbook up while she checks the course. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H34_Logbook"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the logbook, in the light, while she checks the course."));
			Beat.OnDone = FString(TEXT("The logbook holds. The crossing is flown, and the logbook will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H34B.8"));
			Beat.ChapterId = FName(TEXT("H34"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Earhart lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H34_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Earhart's logbook is in the Lakemont library \u2014 2,026 miles, alone, and the field at Culmore."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H35"));
		Chapter.QuestId = FName(TEXT("Q_HIST_MOON1969"));
		Chapter.Figure = FString(TEXT("Neil Armstrong"));
		Chapter.Year = FString(TEXT("1969"));
		Chapter.Place = FString(TEXT("the Moon"));
		Chapter.Threat = FString(TEXT("the step \u2014 the Squad wants the Eagle grounded before a foot touches the Moon"));
		Chapter.Map = FName(TEXT("L_Historic_Moon1969"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.1"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("Arrival, the Moon 1969"));
			Beat.Objective = FString(TEXT("1969. The Moon. Walk to the Eagle."));
			Beat.Trigger = FName(TEXT("TRG_H35_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("The Moon, 1969. Grey dust, a ladder, and an astronaut about to take the first step."));
			Beat.OnDone = FString(TEXT("The surface is ahead. Armstrong is there \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.2"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("Surface"));
			Beat.Objective = FString(TEXT("Timeline Sight: Armstrong, standing on the ladder of the Eagle."));
			Beat.Trigger = FName(TEXT("TRG_H35_Surface"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An astronaut, on the ladder of the Eagle \u2014 and a stranger on the surface, waiting."));
			Beat.OnDone = FString(TEXT("The step is the reason the Squad is here. A foot, about to touch the Moon, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.3"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the surface, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H35_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the surface. A ladder, down the leg of the Eagle; a flag, folded, in a pouch; a sample bag, empty, waiting."));
			Beat.OnDone = FString(TEXT("Three pieces. The ladder, the flag, the bag \u2014 the Squad wants the Eagle."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.4"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("The Order of the Landing"));
			Beat.Objective = FString(TEXT("Work out the order of the landing. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H35_Landing"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 steps of the landing in order (D.order)."));
			Beat.OnDone = FString(TEXT("One small step, at 10:56 at night \u2014 and the flight plan will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.5"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Armstrong. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H35_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the flight plan. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Armstrong is alive, flight plan in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.6"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H35_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the surface \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the regolith, empty-handed. The surface keeps its Eagle."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.7"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("Hold the Flight Plan"));
			Beat.Objective = FString(TEXT("Hold the flight plan up while he reads the descent. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H35_FlightPlan"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the flight plan, in the light, while he reads the descent."));
			Beat.OnDone = FString(TEXT("The flight plan holds. The Eagle lands, and the plan will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H35B.8"));
			Beat.ChapterId = FName(TEXT("H35"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Armstrong lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H35_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Armstrong's flight plan is in the Lakemont library \u2014 one small step, and the Moon, and the world watching."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H36"));
		Chapter.QuestId = FName(TEXT("Q_HIST_NEWYORK1888"));
		Chapter.Figure = FString(TEXT("Nikola Tesla"));
		Chapter.Year = FString(TEXT("1888"));
		Chapter.Place = FString(TEXT("New York"));
		Chapter.Threat = FString(TEXT("the motor \u2014 the Squad wants the induction motor smashed before the AIEE lecture, so alternating current never wins"));
		Chapter.Map = FName(TEXT("L_Historic_NewYork1888"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.1"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("Arrival, New York 1888"));
			Beat.Objective = FString(TEXT("1888. New York. Walk to the workshop."));
			Beat.Trigger = FName(TEXT("TRG_H36_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("New York, 1888. A workshop, a motor, and an inventor who has taught a current to turn."));
			Beat.OnDone = FString(TEXT("The workshop is ahead. Tesla is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.2"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("Workshop"));
			Beat.Objective = FString(TEXT("Timeline Sight: Tesla, watching a motor turn with no commutator."));
			Beat.Trigger = FName(TEXT("TRG_H36_Workshop"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An inventor, bent over a motor that turns without brushes \u2014 and a stranger in the workshop, waiting."));
			Beat.OnDone = FString(TEXT("The motor is the reason the Squad is here. A field that turns, with no commutator, is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.3"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the workshop, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H36_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the workshop. A coil, wound for a rotating field; a rotor, that turns with no brushes; a patent, dated May 1."));
			Beat.OnDone = FString(TEXT("Three pieces. The coil, the rotor, the patent \u2014 the Squad wants the motor."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.4"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("What the Motor Proves"));
			Beat.Objective = FString(TEXT("Work out what each part of the motor proves. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H36_Motor"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each part of the motor to what it proves (D.link)."));
			Beat.OnDone = FString(TEXT("A current, turned into a turning field, and back into work \u2014 and the patent will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.5"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Tesla. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H36_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the motor. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Tesla is alive, motor in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.6"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H36_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the workshop \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The workshop keeps its motor."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.7"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("Hold the Motor"));
			Beat.Objective = FString(TEXT("Hold the motor up while he finishes the lecture. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H36_Rotor"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the motor, in the light, while he finishes the lecture."));
			Beat.OnDone = FString(TEXT("The motor holds. The lecture goes through, and the patent will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H36B.8"));
			Beat.ChapterId = FName(TEXT("H36"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Tesla lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H36_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Tesla's patent is in the Lakemont library \u2014 381,968, the motor that turns with no commutator."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H37"));
		Chapter.QuestId = FName(TEXT("Q_HIST_LONDON1837"));
		Chapter.Figure = FString(TEXT("Charles Babbage"));
		Chapter.Year = FString(TEXT("1837"));
		Chapter.Place = FString(TEXT("London"));
		Chapter.Threat = FString(TEXT("the Engine \u2014 the Squad wants the plans burned before the Analytical Engine is ever described"));
		Chapter.Map = FName(TEXT("L_Historic_London1837"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.1"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("Arrival, London 1837"));
			Beat.Objective = FString(TEXT("1837. London. Walk to the study."));
			Beat.Trigger = FName(TEXT("TRG_H37_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("London, 1837. A study, a set of plans, and an inventor who has taught a machine to eat its own tail."));
			Beat.OnDone = FString(TEXT("The study is ahead. Babbage is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.2"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("Study"));
			Beat.Objective = FString(TEXT("Timeline Sight: Babbage, drawing a machine that eats its own tail."));
			Beat.Trigger = FName(TEXT("TRG_H37_Study"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An inventor, bent over plans for a machine of gears \u2014 and a stranger in the study, waiting."));
			Beat.OnDone = FString(TEXT("The Engine is the reason the Squad is here. A machine that can do any sum is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.3"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H37_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the study. A store, of a thousand numbers; a mill, that grinds the numbers; a chain of cards, punched for the loom."));
			Beat.OnDone = FString(TEXT("Three pieces. The store, the mill, the cards \u2014 the Squad wants the Engine."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.4"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("The Order of the Engine"));
			Beat.Objective = FString(TEXT("Work out the order of the Engine. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H37_Engine"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 steps of the Engine in order (D.order)."));
			Beat.OnDone = FString(TEXT("Store, mill, cards \u2014 and the plans will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.5"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Babbage. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H37_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the plans. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Babbage is alive, plans in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.6"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H37_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the study \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The study keeps its plans."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.7"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("Hold the Plans"));
			Beat.Objective = FString(TEXT("Hold the plans up while he finishes the drawing. Do not drop them."));
			Beat.Trigger = FName(TEXT("TRG_H37_Plans"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the plans, in the light, while he finishes the drawing."));
			Beat.OnDone = FString(TEXT("The plans hold. The Engine is described, and the plans will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H37B.8"));
			Beat.ChapterId = FName(TEXT("H37"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Babbage lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H37_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Babbage's plans are in the Lakemont library \u2014 the Store, the Mill, and the cards that tell them what to do."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H38"));
		Chapter.QuestId = FName(TEXT("Q_HIST_PHILADELPHIA1952"));
		Chapter.Figure = FString(TEXT("Grace Hopper"));
		Chapter.Year = FString(TEXT("1952"));
		Chapter.Place = FString(TEXT("Philadelphia"));
		Chapter.Threat = FString(TEXT("the compiler \u2014 the Squad wants the A-0 tapes erased before the first compiler ever runs"));
		Chapter.Map = FName(TEXT("L_Historic_Philadelphia1952"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.1"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("Arrival, Philadelphia 1952"));
			Beat.Objective = FString(TEXT("1952. Philadelphia. Walk to the laboratory."));
			Beat.Trigger = FName(TEXT("TRG_H38_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Philadelphia, 1952. A laboratory, a tape, and a mathematician who has taught a machine to read."));
			Beat.OnDone = FString(TEXT("The laboratory is ahead. Hopper is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.2"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("Laboratory"));
			Beat.Objective = FString(TEXT("Timeline Sight: Hopper, teaching a machine to call its own subroutines."));
			Beat.Trigger = FName(TEXT("TRG_H38_Laboratory"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A mathematician, feeding call numbers to a machine \u2014 and a stranger in the laboratory, waiting."));
			Beat.OnDone = FString(TEXT("The compiler is the reason the Squad is here. A machine that writes its own programs is a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.3"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the laboratory, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H38_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the laboratory. A tape, of call numbers; a subroutine, on the library tape; a notebook, of copied code."));
			Beat.OnDone = FString(TEXT("Three pieces. The tape, the subroutine, the notebook \u2014 the Squad wants the compiler."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.4"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("What the Compiler Does"));
			Beat.Objective = FString(TEXT("Pick the tape that compiles. One tape is the right one."));
			Beat.Trigger = FName(TEXT("TRG_H38_Compiler"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Pick the tape that compiles (D.pick)."));
			Beat.OnDone = FString(TEXT("Call numbers, and the machine does the copying \u2014 and the tape will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.5"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Hopper. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H38_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the tape. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Hopper is alive, tape in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.6"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H38_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the laboratory \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The laboratory keeps its tape."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.7"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("Hold the Tape"));
			Beat.Objective = FString(TEXT("Hold the tape up while she runs the compiler. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H38_Tape"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the tape, in the light, while she runs the compiler."));
			Beat.OnDone = FString(TEXT("The tape holds. The compiler runs, and the tape will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H38B.8"));
			Beat.ChapterId = FName(TEXT("H38"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Hopper lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H38_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Hopper's tape is in the Lakemont library \u2014 A-0, the first compiler, and the call numbers that run it."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H39"));
		Chapter.QuestId = FName(TEXT("Q_HIST_PARIS1829"));
		Chapter.Figure = FString(TEXT("Louis Braille"));
		Chapter.Year = FString(TEXT("1829"));
		Chapter.Place = FString(TEXT("Paris"));
		Chapter.Threat = FString(TEXT("the dots \u2014 the Squad wants the book burned before the six-dot system is ever published"));
		Chapter.Map = FName(TEXT("L_Historic_Paris1829"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.1"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("Arrival, Paris 1829"));
			Beat.Objective = FString(TEXT("1829. Paris. Walk to the institute."));
			Beat.Trigger = FName(TEXT("TRG_H39_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Paris, 1829. An institute, a book, and a boy who has taught fingertips to read."));
			Beat.OnDone = FString(TEXT("The institute is ahead. Braille is inside \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.2"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("Institute"));
			Beat.Objective = FString(TEXT("Timeline Sight: Braille, punching six dots into paper with an awl."));
			Beat.Trigger = FName(TEXT("TRG_H39_Institute"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. A boy, punching dots into paper with an awl \u2014 and a stranger in the institute, waiting."));
			Beat.OnDone = FString(TEXT("The book is the reason the Squad is here. Six dots, under one fingertip, are a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.3"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the institute, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H39_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, in the institute. A cell, of six dots; an awl, blunted for punching; a book, of words by means of dots."));
			Beat.OnDone = FString(TEXT("Three pieces. The cell, the awl, the book \u2014 the Squad wants the dots."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.4"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("What the Dots Mean"));
			Beat.Objective = FString(TEXT("Work out what each dot pattern reads. Link them."));
			Beat.Trigger = FName(TEXT("TRG_H39_Dots"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Link each dot pattern to what it reads (D.link)."));
			Beat.OnDone = FString(TEXT("Six dots, and sixty-three characters \u2014 and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.5"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Braille. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H39_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the book. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Braille is alive, book in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.6"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H39_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the institute \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the gate, empty-handed. The institute keeps its book."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.7"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("Hold the Book"));
			Beat.Objective = FString(TEXT("Hold the book up while he finishes the page. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H39_Book"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the book, in the light, while he finishes the page."));
			Beat.OnDone = FString(TEXT("The book holds. The system is published, and the book will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H39B.8"));
			Beat.ChapterId = FName(TEXT("H39"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Braille lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H39_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Braille's book is in the Lakemont library \u2014 six dots, and sixty-three characters, and a fingertip that reads."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoHistoricChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("H40"));
		Chapter.QuestId = FName(TEXT("Q_HIST_CANAVERAL1983"));
		Chapter.Figure = FString(TEXT("Sally Ride"));
		Chapter.Year = FString(TEXT("1983"));
		Chapter.Place = FString(TEXT("Cape Canaveral"));
		Chapter.Threat = FString(TEXT("the launch \u2014 the Squad wants the checklist lost before Challenger ever leaves the pad"));
		Chapter.Map = FName(TEXT("L_Historic_Canaveral1983"));
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.1"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("Arrival, Cape Canaveral 1983"));
			Beat.Objective = FString(TEXT("1983. Cape Canaveral. Walk to the pad."));
			Beat.Trigger = FName(TEXT("TRG_H40_Arrival"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.OnStart = FString(TEXT("Cape Canaveral, 1983. A pad, a checklist, and an astronaut about to fly."));
			Beat.OnDone = FString(TEXT("The pad is ahead. Ride is there \u2014 and so is the Squad's agent."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.2"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("Pad"));
			Beat.Objective = FString(TEXT("Timeline Sight: Ride, checking a list before the first American woman ever flies."));
			Beat.Trigger = FName(TEXT("TRG_H40_Pad"));
			Beat.Mechanic = FString(TEXT("sight"));
			Beat.OnStart = FString(TEXT("Timeline Sight. An astronaut, checking a list on the pad \u2014 and a stranger at the fence, waiting."));
			Beat.OnDone = FString(TEXT("The launch is the reason the Squad is here. A checklist, and a woman about to fly, are a target."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.3"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("Three Flickers"));
			Beat.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the pad, in pieces. Find all three."));
			Beat.Trigger = FName(TEXT("TRG_H40_Flicker1"));
			Beat.Mechanic = FString(TEXT("checklist"));
			Beat.OnStart = FString(TEXT("Three flickers, on the pad. A checklist, for the launch; a satellite, for Canada; an arm, that reaches for the stars."));
			Beat.OnDone = FString(TEXT("Three pieces. The checklist, the satellite, the arm \u2014 the Squad wants the launch."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.4"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("The Order of the Flight"));
			Beat.Objective = FString(TEXT("Work out the order of the flight. Place the steps."));
			Beat.Trigger = FName(TEXT("TRG_H40_Launch"));
			Beat.Mechanic = FString(TEXT("puzzle"));
			Beat.OnStart = FString(TEXT("Place the 3 steps of the flight in order (D.order)."));
			Beat.OnDone = FString(TEXT("Deploy, retrieve, land \u2014 and the checklist will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.5"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("Intervene or Distract"));
			Beat.Objective = FString(TEXT("The agent moves toward Ride. Stop him \u2014 directly, or by distraction."));
			Beat.Trigger = FName(TEXT("TRG_H40_Choice"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.OnStart = FString(TEXT("His hand is on the checklist. You have seconds. How do you stop him?"));
			Beat.OnDone = FString(TEXT("It worked. Ride is alive, checklist in hand \u2014 and the question is what the Squad saw."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.6"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("The Agent"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Beat.Trigger = FName(TEXT("TRG_H40_Agent"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.OnStart = FString(TEXT("The agent checks the pad \u2014 stay out of sight."));
			Beat.OnDone = FString(TEXT("He leaves toward the beach, empty-handed. The pad keeps its checklist."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.7"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("Hold the Checklist"));
			Beat.Objective = FString(TEXT("Hold the checklist up while she reads the launch. Do not drop it."));
			Beat.Trigger = FName(TEXT("TRG_H40_Checklist"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.OnStart = FString(TEXT("Hold (3 s): the checklist, in the light, while she reads the launch."));
			Beat.OnDone = FString(TEXT("The checklist holds. The launch goes, and the checklist will say so."));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoHistoricBeatSpec Beat;
			Beat.BeatId = FName(TEXT("H40B.8"));
			Beat.ChapterId = FName(TEXT("H40"));
			Beat.Name = FString(TEXT("Return"));
			Beat.Objective = FString(TEXT("The portal pulls you home. Ride lives \u2014 a micro-ripple, not a rewrite."));
			Beat.Trigger = FName(TEXT("TRG_H40_Return"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.OnStart = FString(TEXT("The portal opens. Back to the present."));
			Beat.OnDone = FString(TEXT("Back in the present. Ride's checklist is in the Lakemont library \u2014 June 18, 1983, and the first American woman in space."));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	return Chapters;
}

TArray<FEchoHistoricChoiceEffect> FEchoHistoricData::BuildChoiceEffects()
{
	TArray<FEchoHistoricChoiceEffect> Effects;
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H10B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Papers everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H10B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H11B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Ink everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H11B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H12B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Darkness everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H12B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H13B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Water everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H13B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H14B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Groceries everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H14B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H15B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Numbers everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H15B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H16B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Ink everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H16B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H17B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Sand everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H17B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H18B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Wings everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H18B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H19B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Darkness everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H19B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H1B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Ink everywhere. The Squad's man never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H1B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("The Squad's man sees your face. The Squad will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H1B.7b"));
		Choice.Tag = FName(TEXT("give"));
		Choice.Flag = FName(TEXT("inkstone_library"));
		Choice.Followup = FString(TEXT("He signs with your inkstone. In the present, it sits in the Lakemont library."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H1B.7b"));
		Choice.Tag = FName(TEXT("keep"));
		Choice.Flag = FName(TEXT("kept_inkstone"));
		Choice.Followup = FString(TEXT("He signs with his own brush. The inkstone stays yours \u2014 and stays out of history."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H20B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Water everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H20B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H21B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Charts everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H21B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H22B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Mud everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H22B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H23B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Glass everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H23B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H24B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H24B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H25B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H25B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H26B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Scrolls everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H26B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H27B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Sand everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H27B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H28B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Glass everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H28B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H29B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H29B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H2B.4"));
		Choice.Tag = FName(TEXT("warn_giuliano"));
		Choice.Flag = NAME_None;
		Choice.Followup = FString(TEXT("Giuliano dies anyway \u2014 history, not the Squad, takes him."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H2B.4"));
		Choice.Tag = FName(TEXT("warn_lorenzo"));
		Choice.Flag = FName(TEXT("warned_lorenzo"));
		Choice.Followup = FString(TEXT("Lorenzo listens \u2014 and he lives. That was the job."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H2B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("The bell rings. The assassins never see you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H2B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("A dagger grazes you \u2014 and the assassins see your face."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H30B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Chemicals everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H30B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H31B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Acid and glass everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H31B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H32B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Glass everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H32B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H33B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Sand everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H33B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H34B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Tools everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H34B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H35B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Grey dust everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H35B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H36B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Copper wire everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H36B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H37B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Cards everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H37B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H38B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Tape everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H38B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H39B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Paper everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H39B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H3B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Smoke fills the inn. The assassins never see you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H3B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("You block the stairs. They see your face \u2014 and they will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H3B.7b"));
		Choice.Tag = FName(TEXT("copy"));
		Choice.Flag = FName(TEXT("ryoma_letter_copy"));
		Choice.Followup = FString(TEXT("The copy is in your pocket. In the present, the archive has two letters from Ryoma."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H3B.7b"));
		Choice.Tag = FName(TEXT("leave"));
		Choice.Flag = FName(TEXT("left_ryoma_letter"));
		Choice.Followup = FString(TEXT("The letter stays on the table. Some futures you carry, and some you leave where they were written."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H40B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Cable everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H40B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H4B.4"));
		Choice.Tag = FName(TEXT("speak_imhotep"));
		Choice.Flag = FName(TEXT("met_imhotep"));
		Choice.Followup = FString(TEXT("'Then the plan must outlive me,' he says. It will."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H4B.4"));
		Choice.Tag = FName(TEXT("warn_overseer"));
		Choice.Flag = NAME_None;
		Choice.Followup = FString(TEXT("The overseer doubles the guard. Imhotep does not look up."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H4B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Stone crashes. Dust fills the site. The Squad's man never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H4B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H5B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("The sun flashes off the bronze. The soldier never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H5B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("The soldier sees your face \u2014 and he hesitates."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H5B.7b"));
		Choice.Tag = FName(TEXT("leave"));
		Choice.Flag = FName(TEXT("left_circles"));
		Choice.Followup = FString(TEXT("The circles stay in the sand. The tide of history will take them \u2014 but not today, and not by you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H5B.7b"));
		Choice.Tag = FName(TEXT("rub"));
		Choice.Flag = FName(TEXT("circle_rubbing_library"));
		Choice.Followup = FString(TEXT("The rubbing is in your pocket. In the present, the library has Archimedes' circles, drawn twice."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H6B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Scrolls everywhere. The Squad's man never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H6B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("The mob sees your face \u2014 and the Squad's man sees it too."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H7B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Paint everywhere. The patron's man never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H7B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H8B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Ink everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H8B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("The agent sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H9B.5"));
		Choice.Tag = FName(TEXT("distract"));
		Choice.Flag = FName(TEXT("squad_blind"));
		Choice.Followup = FString(TEXT("Steam everywhere. The agent never sees you."));
		Effects.Add(Choice);
	}
	{
		FEchoHistoricChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("H9B.5"));
		Choice.Tag = FName(TEXT("intervene"));
		Choice.Flag = FName(TEXT("squad_knows_josh"));
		Choice.Followup = FString(TEXT("He sees your face \u2014 and he will remember it."));
		Effects.Add(Choice);
	}
	return Effects;
}

TArray<FEchoHistoricBeatEffect> FEchoHistoricData::BuildBeatEffects()
{
	TArray<FEchoHistoricBeatEffect> Effects;
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H10B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H10"));
		Effect.MicroRippleAct = FName(TEXT("save_turing"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H11B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H11"));
		Effect.MicroRippleAct = FName(TEXT("save_gutenberg"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H12B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H12"));
		Effect.MicroRippleAct = FName(TEXT("save_galileo"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H13B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H13"));
		Effect.MicroRippleAct = FName(TEXT("save_nightingale"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H14B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H14"));
		Effect.MicroRippleAct = FName(TEXT("save_parks"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H15B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H15"));
		Effect.MicroRippleAct = FName(TEXT("save_johnson"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H16B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H16"));
		Effect.MicroRippleAct = FName(TEXT("save_kepler"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H17B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H17"));
		Effect.MicroRippleAct = FName(TEXT("save_anning"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H18B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H18"));
		Effect.MicroRippleAct = FName(TEXT("save_darwin"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H19B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H19"));
		Effect.MicroRippleAct = FName(TEXT("save_newton"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H1B.7a"));
		Effect.MicroRippleAnchor = FName(TEXT("H1"));
		Effect.MicroRippleAct = FName(TEXT("take_sample"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H1B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H1"));
		Effect.MicroRippleAct = FName(TEXT("save_cai_lun"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H20B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H20"));
		Effect.MicroRippleAct = FName(TEXT("save_tubman"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H21B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H21"));
		Effect.MicroRippleAct = FName(TEXT("save_copernicus"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H22B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H22"));
		Effect.MicroRippleAct = FName(TEXT("save_mendel"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H23B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H23"));
		Effect.MicroRippleAct = FName(TEXT("save_pasteur"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H24B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H24"));
		Effect.MicroRippleAct = FName(TEXT("save_goodall"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H25B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H25"));
		Effect.MicroRippleAct = FName(TEXT("save_carson"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H26B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H26"));
		Effect.MicroRippleAct = FName(TEXT("save_euclid"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H27B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H27"));
		Effect.MicroRippleAct = FName(TEXT("save_pythagoras"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H28B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H28"));
		Effect.MicroRippleAct = FName(TEXT("save_fleming"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H29B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H29"));
		Effect.MicroRippleAct = FName(TEXT("save_salk"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H2B.7"));
		Effect.MicroRippleAnchor = NAME_None;
		Effect.MicroRippleAct = NAME_None;
		Effect.Flag = FName(TEXT("echo_medici_coin"));
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H2B.7b"));
		Effect.MicroRippleAnchor = FName(TEXT("H2"));
		Effect.MicroRippleAct = FName(TEXT("ring_bells"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H2B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H2"));
		Effect.MicroRippleAct = FName(TEXT("save_lorenzo"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H30B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H30"));
		Effect.MicroRippleAct = FName(TEXT("save_franklin"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H31B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H31"));
		Effect.MicroRippleAct = FName(TEXT("save_bell"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H32B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H32"));
		Effect.MicroRippleAct = FName(TEXT("save_edison"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H33B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H33"));
		Effect.MicroRippleAct = FName(TEXT("save_wrights"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H34B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H34"));
		Effect.MicroRippleAct = FName(TEXT("save_earhart"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H35B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H35"));
		Effect.MicroRippleAct = FName(TEXT("save_armstrong"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H36B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H36"));
		Effect.MicroRippleAct = FName(TEXT("save_tesla"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H37B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H37"));
		Effect.MicroRippleAct = FName(TEXT("save_babbage"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H38B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H38"));
		Effect.MicroRippleAct = FName(TEXT("save_hopper"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H39B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H39"));
		Effect.MicroRippleAct = FName(TEXT("save_braille"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H3B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H3"));
		Effect.MicroRippleAct = FName(TEXT("save_ryoma"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H40B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H40"));
		Effect.MicroRippleAct = FName(TEXT("save_ride"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H4B.7b"));
		Effect.MicroRippleAnchor = FName(TEXT("H4"));
		Effect.MicroRippleAct = FName(TEXT("keep_chisel"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H4B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H4"));
		Effect.MicroRippleAct = FName(TEXT("save_imhotep"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H5B.7"));
		Effect.MicroRippleAnchor = NAME_None;
		Effect.MicroRippleAct = NAME_None;
		Effect.Flag = FName(TEXT("echo_archimedes_mirror"));
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H5B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H5"));
		Effect.MicroRippleAct = FName(TEXT("save_archimedes"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H6B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H6"));
		Effect.MicroRippleAct = FName(TEXT("save_hypatia"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H7B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H7"));
		Effect.MicroRippleAct = FName(TEXT("save_leonardo"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H8B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H8"));
		Effect.MicroRippleAct = FName(TEXT("save_ada"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	{
		FEchoHistoricBeatEffect Effect;
		Effect.BeatId = FName(TEXT("H9B.8"));
		Effect.MicroRippleAnchor = FName(TEXT("H9"));
		Effect.MicroRippleAct = FName(TEXT("save_curie"));
		Effect.Flag = NAME_None;
		Effects.Add(Effect);
	}
	return Effects;
}
